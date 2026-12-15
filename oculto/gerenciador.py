# gerenciador.py
# Tela "Gerenciador" de verdade: lista os processos do sistema, mostra
# CPU/memoria por processo e permite finalizar com confirmacao.
# - psutil, se estiver instalado (process_iter, cpu_percent, memory_info);
# - senao, /proc (comm/status Name, VmRSS, Uid, cmdline).
# Protecao obrigatoria: nunca finaliza o proprio Ultron (o pid atual e o
# processo pai python do entalho.py), nunca o PID 1, nunca processos de
# kernel (pid < 100, sem linha de comando ou nome entre colchetes) e
# nunca o systemd. Antes de matar, confirma que o pid existe e que o
# nome bate com o esperado. SIGTERM primeiro; SIGKILL so se, apos 3 s,
# o processo ainda existir.
# Nunca guarda documento (CPF/RG) em memoria.
import os
import pwd
import shutil
import signal
import time

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QLineEdit, QMessageBox, QCheckBox,
                             QFrame)
from PyQt5.QtCore import Qt

try:
    from meupc import ler_stats_sistema
except Exception:  # noqa: BLE001 - roda sozinha sem o resto do Ultron
    ler_stats_sistema = None

try:
    import psutil
    _TEM_PSUTIL = True
except ImportError:
    psutil = None
    _TEM_PSUTIL = False

_GB = 2 ** 30
_MB = 1024.0 * 1024.0
_POR_PAGINA = 8
# Apps que rodam em segundo plano e ganham o selo "em 2o plano" na lista.
_APPS_SEGUNDO_PLANO = ("ollama", "chrome", "chromium", "firefox", "brave")
_MSG_SEM_PSUTIL = ("psutil não encontrado — instale com: pip install psutil "
                   "(o /proc está sendo usado como fallback)")


# --- Leitura de processos: psutil ---
def _processos_psutil():
    # Primeira passada so para o cpu_percent ter uma referencia; na
    # segunda, os valores de CPU ja sao reais.
    try:
        for proc in psutil.process_iter(["cpu_percent"]):
            try:
                proc.cpu_percent(interval=None)
            except Exception:  # noqa: BLE001
                pass
    except Exception:  # noqa: BLE001
        pass
    time.sleep(0.1)
    lista = []
    for proc in psutil.process_iter(["pid", "name", "cpu_percent",
                                     "memory_info", "memory_percent",
                                     "username", "cmdline"]):
        try:
            info = proc.info
            nome = info.get("name") or "?"
            cmdline = info.get("cmdline") or []
            cmd = " ".join(cmdline) if cmdline else nome
            mem = info.get("memory_info")
            mem_mb = mem.rss / _MB if mem else 0.0
            lista.append({
                "pid": int(info["pid"]),
                "nome": nome,
                "cpu": float(info.get("cpu_percent") or 0.0),
                "mem_mb": round(mem_mb, 1),
                "mem_pct": round(float(info.get("memory_percent") or 0.0), 1),
                "usuario": info.get("username") or "?",
                "cmd": cmd,
                "protegido": _eh_protegido(int(info["pid"]), nome, cmd),
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied,
                psutil.ZombieProcess):
            continue
        except Exception:  # noqa: BLE001 - um processo estranho nao derruba a lista
            continue
    return lista


# --- Leitura de processos: /proc (fallback sem psutil) ---
def _total_mem_mb_proc():
    try:
        with open("/proc/meminfo", encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    return int(linha.split()[1]) / 1024.0
    except Exception:  # noqa: BLE001
        pass
    return 0.0


def _processos_proc():
    total_mb = _total_mem_mb_proc()
    lista = []
    try:
        pids = [nome for nome in os.listdir("/proc") if nome.isdigit()]
    except Exception:  # noqa: BLE001
        return lista
    for nome_pid in pids:
        pid = int(nome_pid)
        nome = None
        rss_kb = 0
        uid = None
        try:
            with open(f"/proc/{pid}/status", encoding="utf-8",
                      errors="replace") as f:
                for linha in f:
                    if linha.startswith("Name:"):
                        nome = linha.split(":", 1)[1].strip()
                    elif linha.startswith("VmRSS:"):
                        rss_kb = int(linha.split()[1])
                    elif linha.startswith("Uid:"):
                        uid = int(linha.split()[1])
        except Exception:  # noqa: BLE001 - processo sumiu ou sem acesso
            continue
        if nome is None:
            try:
                with open(f"/proc/{pid}/comm", encoding="utf-8") as f:
                    nome = f.read().strip()
            except Exception:  # noqa: BLE001
                continue
        cmd = nome
        try:
            with open(f"/proc/{pid}/cmdline", "rb") as f:
                bruto = f.read().replace(b"\x00", b" ").decode(
                    "utf-8", errors="replace").strip()
            if bruto:
                cmd = bruto
        except Exception:  # noqa: BLE001
            pass
        usuario = "?"
        if uid is not None:
            try:
                usuario = pwd.getpwuid(uid).pw_name
            except Exception:  # noqa: BLE001
                usuario = str(uid)
        mem_mb = rss_kb / 1024.0
        mem_pct = (100.0 * mem_mb / total_mb) if total_mb else 0.0
        lista.append({
            "pid": pid,
            "nome": nome,
            "cpu": 0.0,  # sem psutil, a CPU por processo nao e medida
            "mem_mb": round(mem_mb, 1),
            "mem_pct": round(mem_pct, 1),
            "usuario": usuario,
            "cmd": cmd,
            "protegido": _eh_protegido(pid, nome, cmd),
        })
    return lista


def listar_processos():
    # Lista de dicts {pid, nome, cpu, mem_mb, mem_pct, usuario, cmd,
    # protegido}, ordenada por memoria (maior primeiro). psutil quando
    # disponivel; senao, /proc.
    if _TEM_PSUTIL:
        try:
            lista = _processos_psutil()
        except Exception:  # noqa: BLE001 - cai para /proc
            lista = _processos_proc()
    else:
        lista = _processos_proc()
    lista.sort(key=lambda p: p["mem_mb"], reverse=True)
    return lista


# --- Protecao e finalizacao ---
def _eh_protegido(pid, nome, cmd=""):
    # O proprio Ultron (pid atual e o python pai do entalho.py).
    if pid == os.getpid() or pid == os.getppid():
        return True
    # PID 1 (init) e systemd, sempre.
    if pid <= 1 or nome == "systemd":
        return True
    # Processos de kernel: pid baixo, nome entre colchetes ou sem
    # linha de comando (threads do kernel nao tem cmdline).
    if pid < 100 and (nome.startswith("[") or not cmd
                      or cmd == nome):
        return True
    return False


def _nome_do_pid(pid):
    # Nome atual do processo, ou None se nao existir mais (zumbi conta
    # como encerrado). psutil quando houver; senao, /proc.
    if _TEM_PSUTIL:
        try:
            return psutil.Process(pid).name()
        except (psutil.NoSuchProcess, psutil.ZombieProcess):
            return None
        except Exception:  # noqa: BLE001
            return None
    try:
        with open(f"/proc/{pid}/status", encoding="utf-8",
                  errors="replace") as f:
            estado = None
            nome = None
            for linha in f:
                if linha.startswith("Name:"):
                    nome = linha.split(":", 1)[1].strip()
                elif linha.startswith("State:"):
                    estado = linha.split(":", 1)[1].strip()
            if estado and estado.startswith("Z"):
                return None
            return nome
    except Exception:  # noqa: BLE001
        return None


def _esperar_sumir(pid, segundos):
    fim = time.time() + segundos
    while time.time() < fim:
        if _nome_do_pid(pid) is None:
            return True
        time.sleep(0.1)
    return _nome_do_pid(pid) is None


def finalizar_processo(pid, nome_esperado=None):
    # Devolve (ok, mensagem). Nunca mata processo protegido e nunca
    # mata sem antes confirmar que o pid existe e que o nome bate com
    # o esperado (quando informado). SIGTERM primeiro; SIGKILL so se,
    # apos 3 s, o processo ainda existir.
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False, "PID inválido."
    nome_atual = _nome_do_pid(pid)
    if nome_atual is None:
        return False, f"Processo {pid} não existe mais."
    if _eh_protegido(pid, nome_atual):
        return False, (f"Processo {pid} ({nome_atual}) é protegido e "
                       "não pode ser finalizado.")
    if nome_esperado is not None and nome_esperado != nome_atual:
        return False, (f"O processo {pid} mudou de nome (esperado "
                       f"'{nome_esperado}', agora é '{nome_atual}'). "
                       "Nada foi finalizado.")
    try:
        os.kill(pid, signal.SIGTERM)
    except ProcessLookupError:
        return False, f"Processo {pid} não existe mais."
    except PermissionError:
        return False, (f"Sem permissão para finalizar o processo {pid} "
                       f"({nome_atual}).")
    except OSError as erro:
        return False, f"Não consegui finalizar o processo {pid}: {erro}"
    if _esperar_sumir(pid, 3.0):
        return True, f"Processo {pid} ({nome_atual}) finalizado."
    try:
        os.kill(pid, signal.SIGKILL)
    except ProcessLookupError:
        return True, f"Processo {pid} ({nome_atual}) finalizado."
    except PermissionError:
        return False, (f"Sem permissão para finalizar o processo {pid} "
                       f"({nome_atual}).")
    except OSError as erro:
        return False, f"Não consegui finalizar o processo {pid}: {erro}"
    if _esperar_sumir(pid, 2.0):
        return True, f"Processo {pid} ({nome_atual}) finalizado."
    return False, (f"O processo {pid} ({nome_atual}) não respondeu nem "
                   "ao encerramento forçado.")


# --- Estatisticas do sistema (fallback quando meupc nao importa) ---
def _ler_stats_proc():
    # CPU de /proc/stat (duas leituras com 0,2 s) e memoria de
    # /proc/meminfo. Devolve (cpu %, memoria %, usada GB, total GB).
    def _tempos():
        with open("/proc/stat", encoding="utf-8") as f:
            partes = f.readline().split()
        valores = [int(x) for x in partes[1:]]
        total = sum(valores)
        ocioso = valores[3] + (valores[4] if len(valores) > 4 else 0)
        return total, ocioso

    try:
        total1, ocioso1 = _tempos()
        time.sleep(0.2)
        total2, ocioso2 = _tempos()
        delta_total = total2 - total1
        delta_ocioso = ocioso2 - ocioso1
        cpu = (100.0 * (1.0 - delta_ocioso / delta_total)
               if delta_total > 0 else 0.0)
        cpu = max(0.0, min(100.0, cpu))
    except Exception:  # noqa: BLE001
        cpu = 0.0
    try:
        total_mb = _total_mem_mb_proc()
        disponivel_kb = None
        with open("/proc/meminfo", encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("MemAvailable:"):
                    disponivel_kb = int(linha.split()[1])
                    break
        usado_gb = ((total_mb * 1024.0 - (disponivel_kb or 0))
                    / (1024.0 * 1024.0))
        total_gb = total_mb / 1024.0
        mem_pct = (100.0 * usado_gb / total_gb) if total_gb else 0.0
    except Exception:  # noqa: BLE001
        mem_pct, usado_gb, total_gb = 0.0, 0.0, 0.0
    return cpu, mem_pct, usado_gb, total_gb


def _eh_segundo_plano(nome):
    # ollama e navegadores ganham o selo "em 2o plano" na lista.
    base = (nome or "").lower()
    return any(base == app or base.startswith(app)
               for app in _APPS_SEGUNDO_PLANO)


class TelaGerenciador(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self._processos = []
        self._filtrados = []
        self._mostrando = _POR_PAGINA
        self._selecionados = set()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        titulo = QLabel("Gerenciador")
        titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        self.lbl_resumo = QLabel("Lendo processos...")
        self.lbl_resumo.setWordWrap(True)
        self.lbl_resumo.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(self.lbl_resumo)

        if not _TEM_PSUTIL:
            lbl_aviso = QLabel(_MSG_SEM_PSUTIL)
            lbl_aviso.setWordWrap(True)
            lbl_aviso.setStyleSheet(
                "background-color: #3f2d06; color: #fbbf24; padding: 8px 10px;"
                f"border-radius: 8px; font-size: {self.tamanho_atual - 3}px;")
            layout.addWidget(lbl_aviso)

        # --- Busca e acoes ---
        linha_busca = QHBoxLayout()
        self.campo_busca = QLineEdit()
        self.campo_busca.setPlaceholderText("Buscar por nome ou PID...")
        self.campo_busca.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a;"
            f"border-radius: 8px; padding: 7px 10px; font-size: {self.tamanho_atual - 3}px;")
        self.campo_busca.textChanged.connect(self._aplicar_filtro)
        linha_busca.addWidget(self.campo_busca)
        btn_atualizar = QPushButton("Atualizar")
        btn_atualizar.setCursor(Qt.PointingHandCursor)
        btn_atualizar.setFixedHeight(30)
        btn_atualizar.clicked.connect(self.atualizar)
        linha_busca.addWidget(btn_atualizar)
        btn_finalizar_sel = QPushButton("Finalizar selecionados")
        btn_finalizar_sel.setCursor(Qt.PointingHandCursor)
        btn_finalizar_sel.setFixedHeight(30)
        btn_finalizar_sel.clicked.connect(self._finalizar_selecionados)
        linha_busca.addWidget(btn_finalizar_sel)
        layout.addLayout(linha_busca)

        # --- Cabecalho da lista ---
        cabecalho = QLabel("Processo      •      PID      •      CPU      •      Memória      •      Usuário")
        cabecalho.setStyleSheet(
            f"color: #71717a; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(cabecalho)

        # --- Lista paginada (8 por pagina) ---
        self._area_lista = QVBoxLayout()
        self._area_lista.setSpacing(4)
        layout.addLayout(self._area_lista)

        # --- Paginacao ---
        linha_paginas = QHBoxLayout()
        self.btn_mostrar_mais = QPushButton("Mostrar mais")
        self.btn_mostrar_mais.setCursor(Qt.PointingHandCursor)
        self.btn_mostrar_mais.setFixedHeight(30)
        self.btn_mostrar_mais.clicked.connect(self._mostrar_mais)
        linha_paginas.addWidget(self.btn_mostrar_mais)
        self.btn_mostrar_menos = QPushButton("Mostrar menos")
        self.btn_mostrar_menos.setCursor(Qt.PointingHandCursor)
        self.btn_mostrar_menos.setFixedHeight(30)
        self.btn_mostrar_menos.clicked.connect(self._mostrar_menos)
        linha_paginas.addWidget(self.btn_mostrar_menos)
        self.lbl_contagem = QLabel("")
        self.lbl_contagem.setStyleSheet(
            f"color: #71717a; font-size: {self.tamanho_atual - 3}px;")
        linha_paginas.addWidget(self.lbl_contagem)
        linha_paginas.addStretch()
        layout.addLayout(linha_paginas)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "background-color: #18191d; padding: 10px 12px; border-radius: 10px;")
        layout.addWidget(self.lbl_status)
        layout.addStretch()

        self.atualizar()

    # --- Dados ---
    def atualizar(self):
        # Rele a lista de processos e o resumo do sistema.
        self._processos = listar_processos()
        self._aplicar_filtro()
        if ler_stats_sistema is not None:
            try:
                cpu, mem_pct, mem_usada, mem_total = ler_stats_sistema()
            except Exception:  # noqa: BLE001
                cpu, mem_pct, mem_usada, mem_total = _ler_stats_proc()
        else:
            cpu, mem_pct, mem_usada, mem_total = _ler_stats_proc()
        try:
            _, _, livre = shutil.disk_usage("/")
            livre_gb = livre // _GB
        except Exception:  # noqa: BLE001
            livre_gb = 0
        self.lbl_resumo.setText(
            f"CPU {cpu:.0f}%  •  RAM {mem_usada:.1f} de {mem_total:.1f} GB "
            f"({mem_pct:.0f}%)  •  Disco: {livre_gb} GB livres  •  "
            f"{len(self._processos)} processo(s)")
        return self._processos

    def _aplicar_filtro(self):
        # Filtra por nome (ou PID) e volta para a primeira pagina.
        texto = self.campo_busca.text().strip().lower()
        if not texto:
            self._filtrados = list(self._processos)
        else:
            self._filtrados = [p for p in self._processos
                               if texto in p["nome"].lower()
                               or texto in str(p["pid"])]
        self._mostrando = _POR_PAGINA
        self._mostrar_lista()

    # --- Lista paginada ---
    def _limpar_lista(self):
        while self._area_lista.count():
            item = self._area_lista.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def _mostrar_lista(self):
        self._limpar_lista()
        visiveis = self._filtrados[:self._mostrando]
        for proc in visiveis:
            self._area_lista.addWidget(self._linha_processo(proc))
        total = len(self._filtrados)
        self.lbl_contagem.setText(
            f"Mostrando {len(visiveis)} de {total} processo(s)")
        self.btn_mostrar_mais.setEnabled(len(visiveis) < total)
        self.btn_mostrar_menos.setEnabled(self._mostrando > _POR_PAGINA
                                           and total > _POR_PAGINA)

    def _linha_processo(self, proc):
        linha = QFrame()
        linha.setStyleSheet("background-color: #18191d; border-radius: 8px;"
                            "border: 1px solid #27272a;")
        layout = QHBoxLayout(linha)
        layout.setContentsMargins(8, 4, 8, 4)
        layout.setSpacing(8)

        caixa = QCheckBox()
        caixa.setChecked(proc["pid"] in self._selecionados)
        caixa.setEnabled(not proc["protegido"])
        caixa.stateChanged.connect(
            lambda estado, pid=proc["pid"]: self._alternar_selecao(pid, estado))
        layout.addWidget(caixa)

        lbl_nome = QLabel(proc["nome"])
        lbl_nome.setStyleSheet(
            f"color: #f4f4f5; font-size: {self.tamanho_atual - 3}px;")
        lbl_nome.setMinimumWidth(150)
        layout.addWidget(lbl_nome)

        if _eh_segundo_plano(proc["nome"]):
            selo = QLabel("em 2º plano")
            selo.setStyleSheet(
                "color: #22c55e; border: 1px solid #22c55e; border-radius: 6px;"
                f"padding: 1px 6px; font-size: {self.tamanho_atual - 4}px;")
            layout.addWidget(selo)

        lbl_pid = QLabel(f"PID {proc['pid']}")
        lbl_pid.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(lbl_pid)

        lbl_cpu = QLabel(f"{proc['cpu']:.1f}% CPU")
        lbl_cpu.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(lbl_cpu)

        lbl_mem = QLabel(f"{proc['mem_mb']:.1f} MB")
        lbl_mem.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(lbl_mem)

        lbl_usuario = QLabel(proc["usuario"])
        lbl_usuario.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(lbl_usuario)
        layout.addStretch()

        btn_finalizar = QPushButton(
            "protegido" if proc["protegido"] else "Finalizar")
        btn_finalizar.setCursor(Qt.PointingHandCursor)
        btn_finalizar.setFixedHeight(28)
        btn_finalizar.setEnabled(not proc["protegido"])
        btn_finalizar.setStyleSheet(
            "background-color: #3f1518; color: #fca5a5; border: 1px solid #7f1d1d;"
            f"border-radius: 6px; padding: 2px 10px; font-size: {self.tamanho_atual - 3}px;")
        if not proc["protegido"]:
            btn_finalizar.clicked.connect(
                lambda _checked=False, pid=proc["pid"],
                nome=proc["nome"]: self._finalizar_um(pid, nome))
        layout.addWidget(btn_finalizar)
        return linha

    def _mostrar_mais(self):
        self._mostrando += _POR_PAGINA
        self._mostrar_lista()

    def _mostrar_menos(self):
        self._mostrando = max(_POR_PAGINA, self._mostrando - _POR_PAGINA)
        self._mostrar_lista()

    def _alternar_selecao(self, pid, estado):
        if estado == Qt.Checked:
            self._selecionados.add(pid)
        else:
            self._selecionados.discard(pid)

    # --- Finalizacao com confirmacao ---
    def _confirmar(self, texto):
        resposta = QMessageBox.question(
            self, "Finalizar processo", texto,
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        return resposta == QMessageBox.Yes

    def _finalizar_um(self, pid, nome):
        if not self._confirmar(f"Finalizar {nome} (PID {pid})? "
                               "Isso fecha o programa."):
            return False, "Cancelado."
        ok, msg = finalizar_processo(pid, nome_esperado=nome)
        self.lbl_status.setText(msg)
        self._selecionados.discard(pid)
        self.atualizar()
        return ok, msg

    def _finalizar_selecionados(self):
        alvos = [p for p in self._processos
                 if p["pid"] in self._selecionados and not p["protegido"]]
        if not alvos:
            self.lbl_status.setText(
                "Nenhum processo selecionado (processos protegidos não "
                "podem ser finalizados).")
            return 0, "Nenhum processo selecionado."
        nomes = ", ".join(f"{p['nome']} (PID {p['pid']})" for p in alvos)
        if not self._confirmar(
                f"Finalizar {len(alvos)} processo(s) selecionado(s)? "
                f"Isso fecha o(s) programa(s): {nomes}."):
            return 0, "Cancelado."
        feitos = 0
        mensagens = []
        for proc in alvos:
            ok, msg = finalizar_processo(proc["pid"],
                                         nome_esperado=proc["nome"])
            mensagens.append(msg)
            if ok:
                feitos += 1
                self._selecionados.discard(proc["pid"])
        self.lbl_status.setText(" | ".join(mensagens))
        self.atualizar()
        return feitos, "; ".join(mensagens)
