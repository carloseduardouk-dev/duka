# limpeza.py
# Tela "Limpeza" de verdade: varre temporarios, cache, lixeira, cache
# de pacotes apt, logs grandes e processos pesados, e limpa de verdade
# so o que e seguro. Nunca apaga nada fora dos alvos abaixo e nunca
# toca na pasta do Ultron (~/jarvis).
# - psutil, se estiver instalado (top de processos por memoria);
# - senao, /proc/[pid]/status (VmRSS) e /proc/[pid]/comm.
# Regras duras: PyQt5; 1 QScrollArea no app, so na Conversa (v6.7.6); ZERO QComboBox; nenhum HTML
# <font> em QPushButton (no Linux Mint ele mostra o codigo literal -
# use QLabel para cor); sem guardar documento; sem ativar voz.
import os
import shutil
import subprocess
import time

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QFrame, QMessageBox)
from PyQt5.QtCore import Qt

try:
    import psutil
    _TEM_PSUTIL = True
except ImportError:
    psutil = None
    _TEM_PSUTIL = False

_GB = 2 ** 30
_MB = 2 ** 20
_KB = 2 ** 10
_MAX_ARQUIVOS = 2000
_MAX_SEGUNDOS = 5.0
_UM_DIA = 24 * 3600
_LOG_MINIMO = 50 * _MB

# Caminhos que a limpeza pode tocar. Nada fora desta lista e apagado.
_CAMINHO_TMP = "/tmp"
_CAMINHO_CACHE = os.path.expanduser("~/.cache")
_CAMINHO_LIXEIRA = os.path.expanduser("~/.local/share/Trash")
_CAMINHO_APT = "/var/cache/apt/archives"
_CAMINHO_LOG = "/var/log"

# Pasta do DUKA (antes jarvis): nunca entrar aqui.
# Relativa a este arquivo (oculto/ mora dentro dela),
# com os nomes antigos de reserva.
_PASTA_ULTRON = os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))
_PASTAS_PROTEGIDAS = (
    _PASTA_ULTRON,
    os.path.expanduser("~/DUKA"),
    os.path.expanduser("~/jarvis"))

# Servicos que podem ser desligados sem quebrar o sistema, e so se
# estiverem de fato rodando. Qualquer outro e tratado como essencial.
_SERVICOS_SEGUROS = {
    "bluetooth", "cups", "cups-browsed", "avahi-daemon", "ModemManager",
}
# Nunca marcar como seguro, nem que apareca na lista.
_SERVICOS_ESSENCIAIS = {
    "NetworkManager", "cron", "ssh", "sshd", "dbus",
    "lightdm", "gdm", "gdm3", "sddm", "udev",
}


def _dentro_da_pasta_ultron(caminho):
    try:
        real = os.path.realpath(caminho)
        return any(real == p or real.startswith(p + os.sep)
                   for p in _PASTAS_PROTEGIDAS)
    except Exception:  # noqa: BLE001
        return False


def formatar_tamanho(bytes_total):
    # Tamanho legivel em pt-BR: "1,2 GB", "345 MB", "12 KB" ou "800 B".
    if bytes_total >= _GB:
        return f"{bytes_total / _GB:.1f} GB".replace(".", ",")
    if bytes_total >= _MB:
        return f"{bytes_total / _MB:.1f} MB".replace(".", ",")
    if bytes_total >= _KB:
        return f"{bytes_total / _KB:.0f} KB"
    return f"{bytes_total} B"


def tamanho_pasta(caminho):
    # Soma recursiva dos tamanhos em bytes. Ignora erros de permissao
    # e para se passar de ~2000 arquivos ou 5 s, para nao travar a tela.
    if not caminho or _dentro_da_pasta_ultron(caminho):
        return 0
    total = 0
    contados = 0
    inicio = time.monotonic()
    pilha = [caminho]
    while pilha:
        atual = pilha.pop()
        try:
            entradas = list(os.scandir(atual))
        except Exception:  # noqa: BLE001 - sem permissao ou sumiu
            continue
        for entrada in entradas:
            if contados >= _MAX_ARQUIVOS:
                return total
            if time.monotonic() - inicio > _MAX_SEGUNDOS:
                return total
            try:
                if entrada.is_symlink():
                    continue
                if entrada.is_dir(follow_symlinks=False):
                    pilha.append(entrada.path)
                elif entrada.is_file(follow_symlinks=False):
                    total += entrada.stat(follow_symlinks=False).st_size
                    contados += 1
            except Exception:  # noqa: BLE001
                continue
    return total


def _tamanho_arquivo_ou_pasta(caminho):
    try:
        if os.path.isdir(caminho) and not os.path.islink(caminho):
            return tamanho_pasta(caminho)
        return os.path.getsize(caminho)
    except Exception:  # noqa: BLE001
        return 0


def _espaco_livre_disco():
    try:
        total, _usado, livre = shutil.disk_usage("/")
        return total, livre
    except Exception:  # noqa: BLE001
        return 0, 0


def _logs_grandes():
    # Logs de /var/log maiores que 50 MB. So lista, nunca apaga.
    achados = []
    inicio = time.monotonic()
    pilha = [_CAMINHO_LOG]
    while pilha and len(achados) < 5:
        atual = pilha.pop()
        try:
            entradas = list(os.scandir(atual))
        except Exception:  # noqa: BLE001
            continue
        for entrada in entradas:
            if time.monotonic() - inicio > _MAX_SEGUNDOS:
                return achados
            try:
                if entrada.is_symlink():
                    continue
                if entrada.is_dir(follow_symlinks=False):
                    pilha.append(entrada.path)
                elif entrada.is_file(follow_symlinks=False):
                    tamanho = entrada.stat(follow_symlinks=False).st_size
                    if tamanho >= _LOG_MINIMO:
                        achados.append((entrada.path, tamanho))
            except Exception:  # noqa: BLE001
                continue
    achados.sort(key=lambda item: item[1], reverse=True)
    return achados[:5]


def _processos_pesados():
    # Top 3 processos por memoria (RSS). So informativo.
    processos = []
    if _TEM_PSUTIL:
        try:
            for proc in psutil.process_iter(["pid", "name", "memory_info"]):
                try:
                    info = proc.info
                    rss = info["memory_info"].rss if info.get("memory_info") else 0
                    processos.append((info.get("name") or "?", info.get("pid"), rss))
                except Exception:  # noqa: BLE001
                    continue
        except Exception:  # noqa: BLE001
            processos = []
    if not processos:
        # Sem psutil: le /proc/[pid]/status (VmRSS) e /proc/[pid]/comm.
        try:
            for nome in os.listdir("/proc"):
                if not nome.isdigit():
                    continue
                pid = int(nome)
                if pid == os.getpid():
                    continue
                try:
                    with open(f"/proc/{pid}/comm", encoding="utf-8") as f:
                        nome_proc = f.read().strip() or "?"
                    rss = 0
                    with open(f"/proc/{pid}/status", encoding="utf-8") as f:
                        for linha in f:
                            if linha.startswith("VmRSS:"):
                                rss = int(linha.split()[1]) * 1024
                                break
                    processos.append((nome_proc, pid, rss))
                except Exception:  # noqa: BLE001
                    continue
        except Exception:  # noqa: BLE001
            pass
    processos.sort(key=lambda item: item[2], reverse=True)
    return processos[:3]


def varrer():
    # Varre o sistema e devolve a lista de itens de limpeza. Cada item:
    # {id, titulo, detalhe, tamanho_bytes, categoria, acao, seguro}.
    # "seguro" = pode entrar no "Limpar tudo seguro". Nunca inclui
    # nada da pasta do Ultron nem da home fora de /tmp, ~/.cache e
    # da lixeira.
    itens = []

    tmp_bytes = tamanho_pasta(_CAMINHO_TMP)
    itens.append({
        "id": "tmp",
        "titulo": "Arquivos temporários (/tmp)",
        "detalhe": ("Arquivos temporários do sistema. A limpeza apaga só "
                    "os com mais de 1 dia; nada em uso é tocado."),
        "tamanho_bytes": tmp_bytes,
        "categoria": "temporarios",
        "acao": "limpar",
        "seguro": True,
    })

    cache_bytes = tamanho_pasta(_CAMINHO_CACHE)
    itens.append({
        "id": "cache",
        "titulo": "Cache de aplicativos (~/.cache)",
        "detalhe": ("Cache de navegadores e aplicativos. Apagar é seguro: "
                    "os programas recriam o cache quando precisam."),
        "tamanho_bytes": cache_bytes,
        "categoria": "cache",
        "acao": "limpar",
        "seguro": True,
    })

    lixeira_bytes = tamanho_pasta(_CAMINHO_LIXEIRA)
    itens.append({
        "id": "lixeira",
        "titulo": "Lixeira",
        "detalhe": "Arquivos que já estão na lixeira. Esvaziar apaga tudo de vez.",
        "tamanho_bytes": lixeira_bytes,
        "categoria": "lixeira",
        "acao": "limpar",
        "seguro": True,
    })

    apt_bytes = tamanho_pasta(_CAMINHO_APT)
    itens.append({
        "id": "apt",
        "titulo": "Cache de pacotes apt",
        "detalhe": ("Pacotes .deb baixados pelo apt. A limpeza roda "
                    "'sudo apt clean' e pode pedir a senha de administrador."),
        "tamanho_bytes": apt_bytes,
        "categoria": "pacotes",
        "acao": "limpar_apt",
        "seguro": False,
    })

    for caminho_log, tamanho in _logs_grandes():
        itens.append({
            "id": f"log:{caminho_log}",
            "titulo": f"Log grande: {os.path.basename(caminho_log)}",
            "detalhe": (f"Arquivo de log em {caminho_log}. Logs não são "
                        "apagados por aqui — apague só se souber o que faz."),
            "tamanho_bytes": tamanho,
            "categoria": "logs",
            "acao": "info",
            "seguro": False,
        })

    for nome_proc, pid, rss in _processos_pesados():
        itens.append({
            "id": f"proc:{pid}",
            "titulo": f"Processo pesado: {nome_proc} (PID {pid})",
            "detalhe": (f"Está usando {formatar_tamanho(rss)} de memória. "
                        "Não fechamos processos por aqui — abra o Gerenciador "
                        "de Tarefas para decidir."),
            "tamanho_bytes": rss,
            "categoria": "processos",
            "acao": "abrir_gerenciador",
            "seguro": False,
        })

    _total, livre = _espaco_livre_disco()
    itens.append({
        "id": "disco",
        "titulo": "Espaço livre em disco",
        "detalhe": ("Espaço livre no disco do sistema. Só informativo — "
                    "não há nada para limpar aqui."),
        "tamanho_bytes": livre,
        "categoria": "disco",
        "acao": "info",
        "seguro": False,
    })
    return itens


def _limpar_tmp():
    # Apaga de /tmp só arquivos e pastas com mais de 1 dia. Nunca o
    # /tmp em si, nunca arquivos do Ultron, nunca nada em uso recente.
    liberados = 0
    removidos = 0
    agora = time.time()
    try:
        entradas = list(os.scandir(_CAMINHO_TMP))
    except Exception as erro:  # noqa: BLE001
        return False, f"Não consegui ler /tmp: {erro}", 0
    for entrada in entradas:
        try:
            caminho = entrada.path
            if _dentro_da_pasta_ultron(caminho):
                continue
            try:
                idade = agora - entrada.stat(follow_symlinks=False).st_mtime
            except Exception:  # noqa: BLE001
                continue
            if idade < _UM_DIA:
                continue
            tamanho = _tamanho_arquivo_ou_pasta(caminho)
            if entrada.is_dir(follow_symlinks=False):
                shutil.rmtree(caminho, ignore_errors=True)
            else:
                os.remove(caminho)
            if not os.path.lexists(caminho):
                liberados += tamanho
                removidos += 1
        except Exception:  # noqa: BLE001 - ignora e segue para o proximo
            continue
    return True, f"Temporários limpos: {removidos} item(ns), {formatar_tamanho(liberados)} liberados.", liberados


def _limpar_conteudo_pasta(caminho, rotulo):
    # Apaga o conteudo de uma pasta (files/info), sem apagar a pasta.
    if not os.path.isdir(caminho):
        return True, f"{rotulo}: nada para limpar.", 0
    if _dentro_da_pasta_ultron(caminho):
        return False, f"{rotulo}: pasta protegida, não vou tocar.", 0
    liberados = 0
    removidos = 0
    try:
        entradas = list(os.scandir(caminho))
    except Exception as erro:  # noqa: BLE001
        return False, f"Não consegui ler {rotulo}: {erro}", 0
    for entrada in entradas:
        try:
            tamanho = _tamanho_arquivo_ou_pasta(entrada.path)
            if entrada.is_dir(follow_symlinks=False):
                shutil.rmtree(entrada.path, ignore_errors=True)
            else:
                os.remove(entrada.path)
            if not os.path.lexists(entrada.path):
                liberados += tamanho
                removidos += 1
        except Exception:  # noqa: BLE001
            continue
    return True, f"{rotulo}: {removidos} item(ns), {formatar_tamanho(liberados)} liberados.", liberados


def _limpar_apt():
    # Cache de pacotes: 'pkexec apt clean'. Sem pkexec, explica o sudo.
    if not os.path.isdir(_CAMINHO_APT):
        return True, "Cache do apt: nada para limpar.", 0
    if not shutil.which("pkexec"):
        return (False,
                "Precisa de permissão de administrador: rode 'sudo apt clean' no terminal.",
                0)
    antes = tamanho_pasta(_CAMINHO_APT)
    try:
        resultado = subprocess.run(
            ["pkexec", "apt", "clean"],
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
            timeout=120, text=True)
    except subprocess.TimeoutExpired:
        return False, "O 'apt clean' demorou demais e foi cancelado.", 0
    except Exception as erro:  # noqa: BLE001
        return False, f"Não consegui rodar o apt clean: {erro}", 0
    if resultado.returncode != 0:
        detalhe = (resultado.stderr or "").strip().split("\n")[0]
        return False, f"O apt clean falhou: {detalhe or 'erro desconhecido'}", 0
    depois = tamanho_pasta(_CAMINHO_APT)
    return True, f"Cache do apt limpo: {formatar_tamanho(max(0, antes - depois))} liberados.", max(0, antes - depois)


def limpar_item(item_id):
    # Limpa de verdade um item da varredura. Devolve
    # (ok, mensagem, bytes_liberados). Itens informativos devolvem
    # (False, "só informativo", 0). Nunca apaga fora dos alvos.
    if item_id == "tmp":
        return _limpar_tmp()
    if item_id == "cache":
        return _limpar_conteudo_pasta(_CAMINHO_CACHE, "Cache de aplicativos")
    if item_id == "lixeira":
        total = 0
        msgs = []
        ok_geral = True
        for sub in ("files", "info"):
            ok, msg, liberados = _limpar_conteudo_pasta(
                os.path.join(_CAMINHO_LIXEIRA, sub), f"Lixeira ({sub})")
            ok_geral = ok_geral and ok
            msgs.append(msg)
            total += liberados
        return ok_geral, " ".join(msgs), total
    if item_id == "apt":
        return _limpar_apt()
    if item_id.startswith("log:"):
        caminho = item_id[4:]
        tamanho = _tamanho_arquivo_ou_pasta(caminho)
        return (False,
                f"Log não apagado: {caminho} ({formatar_tamanho(tamanho)}). "
                "Logs só são informados, nunca apagados por aqui.",
                0)
    if item_id.startswith("proc:") or item_id == "disco":
        return False, "Só informativo: não há nada para limpar aqui.", 0
    return False, "Item desconhecido.", 0


def limpar_tudo_seguro():
    # Limpa só os itens com seguro=True (tmp, cache, lixeira).
    # A UI pede confirmacao antes de chamar. Devolve
    # (itens_limpos, bytes_liberados, msgs).
    limpos = 0
    liberados = 0
    msgs = []
    for item in varrer():
        if not item.get("seguro"):
            continue
        ok, msg, bytes_item = limpar_item(item["id"])
        msgs.append(msg)
        if ok:
            limpos += 1
            liberados += bytes_item
    return limpos, liberados, msgs


def _nome_servico_seguro(nome):
    # True só para serviços claramente não essenciais e comuns.
    base = nome[:-8] if nome.endswith(".service") else nome
    if base.startswith("systemd-") or base in _SERVICOS_ESSENCIAIS:
        return False
    if base in ("dbus", "dbus-daemon"):
        return False
    return base in _SERVICOS_SEGUROS


def listar_servicos():
    # Serviços em execução, via systemctl. Devolve lista de dicts
    # {nome, estado, seguro_desligar, descricao}. Sem systemctl,
    # devolve lista vazia. Essenciais nunca são marcados como seguros.
    if not shutil.which("systemctl"):
        return []
    try:
        resultado = subprocess.run(
            ["systemctl", "list-units", "--type=service", "--state=running",
             "--no-legend", "--no-pager"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=15, text=True)
    except Exception:  # noqa: BLE001
        return []
    servicos = []
    for linha in (resultado.stdout or "").splitlines():
        partes = linha.split()
        if not partes:
            continue
        nome = partes[0]
        if not nome.endswith(".service"):
            continue
        estado = partes[2] if len(partes) > 2 else "running"
        descricao = " ".join(partes[4:]) if len(partes) > 4 else ""
        servicos.append({
            "nome": nome,
            "estado": estado,
            "seguro_desligar": _nome_servico_seguro(nome),
            "descricao": descricao or nome,
        })
    return servicos


def desligar_servico(nome):
    # Desliga um serviço, só se ele estiver na lista real e marcado
    # como seguro_desligar. Usa 'systemctl stop' e tenta pkexec se
    # precisar de sudo. Serviço essencial ou desconhecido: recusa.
    servicos = listar_servicos()
    alvo = None
    for servico in servicos:
        if servico["nome"] == nome or servico["nome"] == nome + ".service":
            alvo = servico
            break
    if alvo is None:
        return False, f"Serviço '{nome}' não está rodando ou não foi encontrado."
    if not alvo.get("seguro_desligar"):
        return False, f"Serviço '{nome}' é essencial ou não é seguro desligar. Recusado."
    nome_completo = alvo["nome"]
    for comando in (["systemctl", "stop", nome_completo],
                    ["pkexec", "systemctl", "stop", nome_completo]):
        try:
            resultado = subprocess.run(
                comando, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                timeout=30, text=True)
        except Exception:  # noqa: BLE001
            continue
        if resultado.returncode == 0:
            return True, f"Serviço '{nome_completo}' desligado."
        if comando[0] == "systemctl":
            continue
        detalhe = (resultado.stderr or "").strip().split("\n")[0]
        return False, f"Não consegui desligar '{nome_completo}': {detalhe or 'erro desconhecido'}"
    return False, f"Não consegui desligar '{nome_completo}': sem permissão (precisa de sudo)."


def _abrir_gerenciador_tarefas():
    # Abre o gerenciador de tarefas do Mint, sem travar a tela.
    for comando in (["gnome-system-monitor"], ["mate-system-monitor"],
                    ["xfce4-taskmanager"]):
        if shutil.which(comando[0]):
            try:
                subprocess.Popen(comando, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL,
                                 start_new_session=True)
                return True
            except Exception:  # noqa: BLE001
                continue
    return False


class TelaLimpeza(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.itens = []
        self.servicos = []
        self.mostrando_itens = 6
        self.mostrando_servicos = 6
        self._POR_PAGINA = 6

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        titulo = QLabel("Limpeza")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        self.lbl_resumo = QLabel("Aperte Verificar para medir o que pode ser liberado.")
        self.lbl_resumo.setWordWrap(True)
        self.lbl_resumo.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(self.lbl_resumo)

        linha_acoes = QHBoxLayout()
        btn_verificar = QPushButton("Verificar")
        btn_verificar.setFixedHeight(28)
        btn_verificar.setCursor(Qt.PointingHandCursor)
        btn_verificar.clicked.connect(self.verificar)
        linha_acoes.addWidget(btn_verificar)
        self.btn_limpar_tudo = QPushButton("Limpar tudo seguro")
        self.btn_limpar_tudo.setFixedHeight(28)
        self.btn_limpar_tudo.setCursor(Qt.PointingHandCursor)
        self.btn_limpar_tudo.setStyleSheet(
            "background-color: #22c55e; color: #09090b; border: none;"
            "border-radius: 8px; padding: 4px 10px; font-weight: bold;")
        self.btn_limpar_tudo.clicked.connect(self.limpar_tudo)
        linha_acoes.addWidget(self.btn_limpar_tudo)
        linha_acoes.addStretch()
        layout.addLayout(linha_acoes)

        self.lbl_resultado = QLabel("")
        self.lbl_resultado.setWordWrap(True)
        self.lbl_resultado.setStyleSheet(
            "background-color: #18191d; padding: 10px 12px; border-radius: 10px;")
        layout.addWidget(self.lbl_resultado)

        # --- Lista paginada de itens (sem rolagem; 1 QScrollArea no app, so na Conversa (v6.7.6)) ---
        self.area_itens = QVBoxLayout()
        self.area_itens.setSpacing(6)
        layout.addLayout(self.area_itens)

        linha_paginas = QHBoxLayout()
        self.btn_mais_itens = QPushButton("Mostrar mais")
        self.btn_mais_itens.setFixedHeight(28)
        self.btn_mais_itens.setCursor(Qt.PointingHandCursor)
        self.btn_mais_itens.clicked.connect(self._mostrar_mais_itens)
        linha_paginas.addWidget(self.btn_mais_itens)
        self.btn_menos_itens = QPushButton("Mostrar menos")
        self.btn_menos_itens.setFixedHeight(28)
        self.btn_menos_itens.setCursor(Qt.PointingHandCursor)
        self.btn_menos_itens.clicked.connect(self._mostrar_menos_itens)
        linha_paginas.addWidget(self.btn_menos_itens)
        linha_paginas.addStretch()
        layout.addLayout(linha_paginas)

        # --- Servicos em execucao ---
        titulo_servicos = QLabel("Serviços em execução")
        titulo_servicos.setStyleSheet(f"font-size: {self.tamanho_atual + 2}px; font-weight: bold;")
        layout.addWidget(titulo_servicos)

        self.area_servicos = QVBoxLayout()
        self.area_servicos.setSpacing(6)
        layout.addLayout(self.area_servicos)

        linha_paginas_servicos = QHBoxLayout()
        self.btn_mais_servicos = QPushButton("Mostrar mais serviços")
        self.btn_mais_servicos.setFixedHeight(28)
        self.btn_mais_servicos.setCursor(Qt.PointingHandCursor)
        self.btn_mais_servicos.clicked.connect(self._mostrar_mais_servicos)
        linha_paginas_servicos.addWidget(self.btn_mais_servicos)
        self.btn_menos_servicos = QPushButton("Mostrar menos serviços")
        self.btn_menos_servicos.setFixedHeight(28)
        self.btn_menos_servicos.setCursor(Qt.PointingHandCursor)
        self.btn_menos_servicos.clicked.connect(self._mostrar_menos_servicos)
        linha_paginas_servicos.addWidget(self.btn_menos_servicos)
        linha_paginas_servicos.addStretch()
        layout.addLayout(linha_paginas_servicos)
        layout.addStretch()

        self.verificar()

    # --- Varredura e resumo ---
    def verificar(self):
        self.itens = varrer()
        self.servicos = listar_servicos()
        self.mostrando_itens = self._POR_PAGINA
        self.mostrando_servicos = self._POR_PAGINA
        liberavel = sum(item["tamanho_bytes"] for item in self.itens
                        if item.get("seguro"))
        _total, livre = _espaco_livre_disco()
        self.lbl_resumo.setText(
            f"Você pode liberar {formatar_tamanho(liberavel)} com segurança. "
            f"Disco: {formatar_tamanho(livre)} livres.")
        self._desenhar_itens()
        self._desenhar_servicos()
        return self.itens

    def _mostrar(self, texto):
        self.lbl_resultado.setText(texto)
        pai = self.janela_principal
        if pai is not None and hasattr(pai, "enviar_resposta_sistema"):
            try:
                pai.enviar_resposta_sistema(texto)
            except Exception:  # noqa: BLE001
                pass

    def _limpar_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    # --- Itens paginados ---
    def _desenhar_itens(self):
        self._limpar_layout(self.area_itens)
        for item in self.itens[:self.mostrando_itens]:
            self.area_itens.addWidget(self._cartao_item(item))
        self.btn_mais_itens.setEnabled(len(self.itens) > self.mostrando_itens)
        self.btn_menos_itens.setEnabled(self.mostrando_itens > self._POR_PAGINA)

    def _cartao_item(self, item):
        card = QFrame()
        card.setStyleSheet("background-color: #18191d; border-radius: 10px; border: 1px solid #27272a;")
        layout_card = QVBoxLayout(card)
        layout_card.setContentsMargins(12, 8, 12, 8)
        layout_card.setSpacing(4)

        linha_topo = QHBoxLayout()
        lbl_titulo = QLabel(item["titulo"])
        lbl_titulo.setStyleSheet(f"font-size: {self.tamanho_atual - 1}px; font-weight: bold;")
        linha_topo.addWidget(lbl_titulo)
        linha_topo.addStretch()
        lbl_tamanho = QLabel(formatar_tamanho(item["tamanho_bytes"]))
        lbl_tamanho.setStyleSheet(f"color: #22c55e; font-size: {self.tamanho_atual - 1}px; font-weight: bold;")
        linha_topo.addWidget(lbl_tamanho)
        layout_card.addLayout(linha_topo)

        lbl_detalhe = QLabel(item["detalhe"])
        lbl_detalhe.setWordWrap(True)
        lbl_detalhe.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout_card.addWidget(lbl_detalhe)

        acao = item.get("acao")
        if acao in ("limpar", "limpar_apt"):
            texto_botao = "Limpar" if acao == "limpar" else "Limpar (sudo)"
            botao = QPushButton(texto_botao)
            botao.setFixedHeight(28)
            botao.setCursor(Qt.PointingHandCursor)
            botao.clicked.connect(lambda _checked=False, item_id=item["id"]: self.limpar_um(item_id))
            layout_card.addWidget(botao)
        elif acao == "abrir_gerenciador":
            botao = QPushButton("Abrir gerenciador")
            botao.setFixedHeight(28)
            botao.setCursor(Qt.PointingHandCursor)
            botao.clicked.connect(self._abrir_gerenciador)
            layout_card.addWidget(botao)
        else:
            botao = QPushButton("Informativo")
            botao.setFixedHeight(28)
            botao.setEnabled(False)
            layout_card.addWidget(botao)
        return card

    def _mostrar_mais_itens(self):
        self.mostrando_itens += self._POR_PAGINA
        self._desenhar_itens()

    def _mostrar_menos_itens(self):
        self.mostrando_itens = max(self._POR_PAGINA,
                                   self.mostrando_itens - self._POR_PAGINA)
        self._desenhar_itens()

    # --- Servicos paginados ---
    def _desenhar_servicos(self):
        self._limpar_layout(self.area_servicos)
        if not self.servicos:
            lbl = QLabel("Não consegui listar os serviços (systemctl indisponível).")
            lbl.setWordWrap(True)
            lbl.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
            self.area_servicos.addWidget(lbl)
        for servico in self.servicos[:self.mostrando_servicos]:
            self.area_servicos.addWidget(self._cartao_servico(servico))
        self.btn_mais_servicos.setEnabled(len(self.servicos) > self.mostrando_servicos)
        self.btn_menos_servicos.setEnabled(self.mostrando_servicos > self._POR_PAGINA)

    def _cartao_servico(self, servico):
        card = QFrame()
        card.setStyleSheet("background-color: #18191d; border-radius: 10px; border: 1px solid #27272a;")
        layout_card = QVBoxLayout(card)
        layout_card.setContentsMargins(12, 8, 12, 8)
        layout_card.setSpacing(4)

        linha_topo = QHBoxLayout()
        lbl_nome = QLabel(servico["nome"])
        lbl_nome.setStyleSheet(f"font-size: {self.tamanho_atual - 1}px; font-weight: bold;")
        linha_topo.addWidget(lbl_nome)
        linha_topo.addStretch()
        lbl_estado = QLabel(servico["estado"])
        cor_estado = "#22c55e" if servico["estado"] == "running" else "#a1a1aa"
        lbl_estado.setStyleSheet(f"color: {cor_estado}; font-size: {self.tamanho_atual - 3}px;")
        linha_topo.addWidget(lbl_estado)
        layout_card.addLayout(linha_topo)

        lbl_desc = QLabel(servico["descricao"])
        lbl_desc.setWordWrap(True)
        lbl_desc.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout_card.addWidget(lbl_desc)

        botao = QPushButton("Desligar")
        botao.setFixedHeight(28)
        botao.setCursor(Qt.PointingHandCursor)
        botao.setEnabled(bool(servico.get("seguro_desligar")))
        if not servico.get("seguro_desligar"):
            botao.setToolTip("Serviço essencial ou não seguro desligar.")
        botao.clicked.connect(lambda _checked=False, nome=servico["nome"]: self.desligar_um(nome))
        layout_card.addWidget(botao)
        return card

    def _mostrar_mais_servicos(self):
        self.mostrando_servicos += self._POR_PAGINA
        self._desenhar_servicos()

    def _mostrar_menos_servicos(self):
        self.mostrando_servicos = max(self._POR_PAGINA,
                                      self.mostrando_servicos - self._POR_PAGINA)
        self._desenhar_servicos()

    # --- Acoes ---
    def limpar_um(self, item_id):
        ok, msg, _liberados = limpar_item(item_id)
        self._mostrar(msg)
        self.verificar()
        return ok, msg

    def limpar_tudo(self):
        resposta = QMessageBox.question(
            self, "Limpar tudo seguro",
            "Apagar arquivos temporários, cache e lixeira? "
            "Só o que é seguro será removido.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta != QMessageBox.Yes:
            self._mostrar("Limpeza cancelada, nada foi apagado.")
            return 0, 0
        limpos, liberados, msgs = limpar_tudo_seguro()
        texto = (f"Limpeza feita: {limpos} item(ns), "
                 f"{formatar_tamanho(liberados)} liberados. " + " ".join(msgs))
        self._mostrar(texto)
        self.verificar()
        return limpos, liberados

    def desligar_um(self, nome):
        ok, msg = desligar_servico(nome)
        self._mostrar(msg)
        self.verificar()
        return ok, msg

    def _abrir_gerenciador(self):
        if _abrir_gerenciador_tarefas():
            self._mostrar("Gerenciador de tarefas aberto.")
        else:
            self._mostrar("Gerenciador de tarefas não encontrado neste sistema.")
