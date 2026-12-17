# organizar.py — Ultron v6.7.5
# A TELA Organizar saiu do menu/stack na v6.7.5 (Carlos achou
# baguncada), mas este modulo FICA: e onde vivem os dados
# (organizar.json) e as funcoes que o chat ("cria uma tarefa",
# "me lembra", "anota"), os cartoes do Inicio e o Modo Vivo
# usam. A classe TelaOrganizar continua guardada aqui, fora do
# stack, pra voltar um dia se ele pedir.
# Uma tela so para Tarefas, Lembretes e Notas: "Organizar".
# Substitui as 3 telas separadas (tarefas.py, lembretes.py, notas.py).
#
# Regras duras (Linux Mint / PyQt5):
# - 1 QScrollArea no app, so na Conversa (v6.7.6): no maximo 6 itens por vez e
#   botao "Mostrar mais" (mesmo padrao da v5.2).
# - Sem QComboBox, sem float no QPainter (nao ha desenho manual aqui),
#   sem HTML <font> em QPushButton (no Mint mostra o codigo literal:
#   cor vai em QLabel, com stylesheet).
# - Botoes pequenos, 28px de altura.
# - Nao guarda documento (CPF/RG) em item nenhum.
# - Sem copiar marca/texto do Kobi, sem ativar voz.
#
# Dados: um unico organizar.json, lista de itens:
#   {"id": 1, "tipo": "Tarefa"|"Lembrete"|"Nota", "texto": "...",
#    "data": "dd/mm hh:mm" ou ISO (so Lembrete; Tarefa guarda o prazo),
#    "prioridade": "Alta"|"Media"|"Baixa" (so Tarefa),
#    "feito": false, "avisado": false,
#    "criado": "2026-12-06T21:00", "origem": "tarefas"|"lembretes"|"notas"}
# Na primeira abertura, migra tarefas.json, lembretes.json e notas.json
# sem perder nenhum item; os arquivos antigos ficam intactos (backup).
# Depois disso, a tela usa SO organizar.json.
#
# Extras nesta tela:
# - Cartao de previsao do tempo (Open-Meteo, API gratuita sem chave,
#   so urllib/json da biblioteca padrao). Cidade padrao: Itaguai/RJ,
#   trocavel na tela. Sem internet: mostra "sem conexao" sem quebrar.
# - Botao "Ler Gmail": lista e-mails nao lidos e sugere criar item
#   (logica em gmail_organizar.py). Sem configuracao, mostra o passo
#   a passo; sem a biblioteca, explica como instalar.
import json
import os
import re
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime, timedelta

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QLineEdit, QFrame)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "organizar.json")
ARQUIVO_CIDADE = os.path.join(PASTA, "tempo_cidade.json")
CIDADE_PADRAO = "Itaguaí, RJ"
# Nao guarda documento (CPF/RG) em item. Mesmo padrao das telas antigas.
_PADRAO_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")

TIPOS = ("Tarefa", "Lembrete", "Nota")
PRIORIDADES = ("Alta", "Média", "Baixa")
CORES_TIPO = {"Tarefa": "#facc15", "Lembrete": "#fb923c", "Nota": "#fbbf24"}
ORDEM_PRIO = {"Alta": 0, "Média": 1, "Baixa": 2}

# ---------------------------------------------------------------- dados ---

def carregar_itens():
    """Le organizar.json (migrando os dados antigos na primeira vez)."""
    _garantir_migracao()
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, list) else []
    except Exception:
        return []


def salvar_itens(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=4)


def _garantir_migracao():
    """Primeira abertura: junta os 3 arquivos antigos em organizar.json."""
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                if isinstance(json.load(f), list):
                    return  # Ja migrado (ou ja em uso): nao mexe mais.
        except Exception:
            pass
    migrar_dados_antigos()


def migrar_dados_antigos():
    """Le tarefas/lembretes/notas antigos e grava tudo em organizar.json.

    Nao apaga os arquivos antigos. Formato inesperado vira Nota com o
    texto preservado, para nao perder nenhum item.
    """
    itens = []
    proximo_id = 1

    def _novo_id():
        nonlocal proximo_id
        nid = proximo_id
        proximo_id += 1
        return nid

    def _texto_seguro(valor):
        if isinstance(valor, str):
            return valor.strip()
        if isinstance(valor, dict):
            return json.dumps(valor, ensure_ascii=False)
        return str(valor)

    try:
        from tarefas import carregar_tarefas
        for t in carregar_tarefas() or []:
            if not isinstance(t, dict) or not str(t.get("texto") or "").strip():
                # Formato inesperado: preserva o texto como Nota, sem perder nada.
                itens.append({"id": _novo_id(), "tipo": "Nota",
                              "texto": _texto_seguro(t), "data": "",
                              "prioridade": "", "feito": False,
                              "avisado": False,
                              "criado": datetime.now().isoformat(timespec="minutes"),
                              "origem": "tarefas"})
                continue
            texto = str(t.get("texto")).strip()
            itens.append({"id": _novo_id(), "tipo": "Tarefa", "texto": texto,
                          "data": str(t.get("prazo") or ""),
                          "prioridade": t.get("prioridade") or "Média",
                          "feito": bool(t.get("feita")),
                          "avisado": False,
                          "criado": str(t.get("criado") or datetime.now().isoformat(timespec="minutes")),
                          "origem": "tarefas"})
    except Exception:
        pass

    try:
        from lembretes import carregar_lembretes
        for l in carregar_lembretes() or []:
            if not isinstance(l, dict) or not str(l.get("texto") or "").strip():
                # Formato inesperado: preserva o texto como Nota, sem perder nada.
                itens.append({"id": _novo_id(), "tipo": "Nota",
                              "texto": _texto_seguro(l), "data": "",
                              "prioridade": "", "feito": False,
                              "avisado": False,
                              "criado": datetime.now().isoformat(timespec="minutes"),
                              "origem": "lembretes"})
                continue
            texto = str(l.get("texto")).strip()
            quando = str(l.get("quando") or "")
            itens.append({"id": _novo_id(), "tipo": "Lembrete", "texto": texto,
                          "data": quando, "prioridade": "",
                          "feito": bool(l.get("feito")),
                          "avisado": bool(l.get("avisado")),
                          "criado": quando or datetime.now().isoformat(timespec="minutes"),
                          "origem": "lembretes"})
    except Exception:
        pass

    try:
        from notas import carregar_notas
        for n in carregar_notas() or []:
            if not isinstance(n, dict) or not str(n.get("texto") or "").strip():
                # Formato inesperado: preserva o texto como Nota, sem perder nada.
                itens.append({"id": _novo_id(), "tipo": "Nota",
                              "texto": _texto_seguro(n), "data": "",
                              "prioridade": "", "feito": False,
                              "avisado": False,
                              "criado": datetime.now().isoformat(timespec="minutes"),
                              "origem": "notas"})
                continue
            texto = str(n.get("texto")).strip()
            itens.append({"id": _novo_id(), "tipo": "Nota", "texto": texto,
                          "data": "", "prioridade": "",
                          "feito": False, "avisado": False,
                          "criado": str(n.get("criado") or datetime.now().isoformat(timespec="minutes")),
                          "origem": "notas"})
    except Exception:
        pass

    salvar_itens(itens)
    return itens


# ------------------------------------------------------------ contadores ---
# Para o menu/dashboard (Trabalhador A): leem do disco, sem abrir a tela.

def adicionar_item_dados(texto, tipo="Tarefa", data="",
                         prioridade="Média", origem="chat"):
    """Cria item direto nos dados (sem tela): chat, Inicio e
    Modo Vivo usam isto desde que a tela Organizar saiu
    (v6.7.5). Devolve o item ou None (texto vazio/documento —
    nao guarda CPF/RG)."""
    texto = (texto or "").strip()
    if not texto or _PADRAO_DOCUMENTO.search(texto):
        return None
    if tipo not in TIPOS:
        tipo = "Nota"
    itens = carregar_itens()
    novo_id = max([i.get("id", 0) for i in itens
                   if isinstance(i, dict)], default=0) + 1
    item = {"id": novo_id, "tipo": tipo, "texto": texto,
            "data": data or "",
            "prioridade": prioridade if tipo == "Tarefa" else "",
            "feito": False, "avisado": False,
            "criado": datetime.now().isoformat(timespec="minutes"),
            "origem": origem}
    itens.append(item)
    salvar_itens(itens)
    return item


def adicionar_lembrete_em_segundos_dados(texto, segundos):
    """Lembrete 'daqui a N segundos' direto no organizar.json."""
    quando = datetime.now() + timedelta(seconds=int(segundos))
    return adicionar_item_dados(
        texto, "Lembrete",
        data=quando.isoformat(timespec="minutes"))


def contar_tarefas_pendentes():
    return len([i for i in carregar_itens()
                if i.get("tipo") == "Tarefa" and not i.get("feito")])


def contar_lembretes_pendentes():
    return len([i for i in carregar_itens()
                if i.get("tipo") == "Lembrete" and not i.get("feito")])


def contar_lembretes_ativos():
    return contar_lembretes_pendentes()


def contar_notas():
    return len([i for i in carregar_itens() if i.get("tipo") == "Nota"])


def contar_itens(filtro="Todos"):
    itens = carregar_itens()
    if filtro in TIPOS:
        return len([i for i in itens if i.get("tipo") == filtro])
    return len(itens)


# -------------------------------------------------------------- tempo ------
# Open-Meteo: API gratuita, sem chave. So urllib/json (biblioteca padrao).

_CODIGOS_TEMPO = {
    0: "Céu limpo", 1: "Quase limpo", 2: "Parcialmente nublado",
    3: "Nublado", 45: "Nevoeiro", 48: "Nevoeiro com geada",
    51: "Garoa leve", 53: "Garoa", 55: "Garoa forte",
    56: "Garoa congelante", 57: "Garoa congelante forte",
    61: "Chuva leve", 63: "Chuva", 65: "Chuva forte",
    66: "Chuva congelante", 67: "Chuva congelante forte",
    71: "Neve leve", 73: "Neve", 75: "Neve forte", 77: "Granizo",
    80: "Pancadas leves", 81: "Pancadas de chuva", 82: "Pancadas fortes",
    85: "Pancadas de neve", 86: "Pancadas fortes de neve",
    95: "Trovoada", 96: "Trovoada com granizo", 99: "Trovoada com granizo",
}
_DIAS_PT = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def _get_json(url, timeout=6):
    req = urllib.request.Request(url, headers={"User-Agent": "Ultron/7.10.5"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def buscar_previsao(cidade):
    """Previsao para a cidade. Devolve dict ou None (sem internet/cidade).

    Nunca estoura excecao: sem conexao a tela mostra "sem conexao".
    """
    try:
        cidade = (cidade or "").strip()
        if not cidade:
            return None
        geo = _get_json(
            "https://geocoding-api.open-meteo.com/v1/search?name=%s"
            "&count=1&language=pt&format=json" % urllib.parse.quote(cidade))
        resultados = geo.get("results") or []
        if not resultados:
            return None
        lugar = resultados[0]
        lat, lon = lugar["latitude"], lugar["longitude"]
        nome = lugar.get("name", cidade)
        dados = _get_json(
            "https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s"
            "&current=temperature_2m,weather_code"
            "&daily=weather_code,temperature_2m_max,temperature_2m_min"
            "&timezone=auto&forecast_days=4" % (lat, lon))
        atual = dados.get("current") or {}
        diario = dados.get("daily") or {}
        dias = []
        for i, data_iso in enumerate(diario.get("time", [])):
            try:
                dt = datetime.strptime(data_iso, "%Y-%m-%d")
                rotulo = "Hoje" if i == 0 else _DIAS_PT[dt.weekday()]
            except Exception:
                rotulo = data_iso
            codigos = diario.get("weather_code", [])
            maximas = diario.get("temperature_2m_max", [])
            minimas = diario.get("temperature_2m_min", [])
            dias.append({
                "dia": rotulo,
                "condicao": _CODIGOS_TEMPO.get(codigos[i] if i < len(codigos) else -1, ""),
                "max": maximas[i] if i < len(maximas) else None,
                "min": minimas[i] if i < len(minimas) else None,
            })
        temp = atual.get("temperature_2m")
        return {
            "cidade": nome,
            "temperatura": temp,
            "condicao": _CODIGOS_TEMPO.get(atual.get("weather_code"), ""),
            "dias": dias,
        }
    except Exception:
        return None


def carregar_cidade():
    try:
        with open(ARQUIVO_CIDADE, "r", encoding="utf-8") as f:
            cidade = json.load(f).get("cidade", "")
        return cidade.strip() or CIDADE_PADRAO
    except Exception:
        return CIDADE_PADRAO


def salvar_cidade(cidade):
    try:
        with open(ARQUIVO_CIDADE, "w", encoding="utf-8") as f:
            json.dump({"cidade": cidade}, f, ensure_ascii=False, indent=4)
    except Exception:
        pass


def _quando_de_texto(texto):
    # Aceita "dd/mm hh:mm" ou "dd/mm". Sem ano, usa o ano atual.
    # (Mesma regra da tela antiga de lembretes.)
    texto = (texto or "").strip()
    agora = datetime.now()
    for formato in ("%d/%m %H:%M", "%d/%m"):
        try:
            dt = datetime.strptime(texto, formato)
            dt = dt.replace(year=agora.year)
            if dt < agora:
                dt = dt.replace(year=agora.year + 1) if "%H" not in formato else dt + timedelta(days=1)
            return dt
        except ValueError:
            continue
    return None


# ------------------------------------------------------------------ tela ---

class TelaOrganizar(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.itens = carregar_itens()
        self.filtro_atual = "Todos"
        self.tipo_novo = "Tarefa"
        self.prioridade_atual = "Média"
        self._limite_lista = 6

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        titulo = QLabel("Organizar")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        # ---- Cartao de previsao do tempo (topo) ----
        quadro_tempo = QFrame()
        quadro_tempo.setStyleSheet("QFrame { background-color: #18191d; border-radius: 12px; border: 1px solid #27272a; }")
        tempo_layout = QVBoxLayout(quadro_tempo)
        tempo_layout.setContentsMargins(12, 10, 12, 10)
        tempo_layout.setSpacing(6)
        linha_tempo = QHBoxLayout()
        self.lbl_tempo = QLabel("Tempo: carregando...")
        self.lbl_tempo.setStyleSheet("font-size: 13px;")
        linha_tempo.addWidget(self.lbl_tempo, stretch=1)
        self.input_cidade = QLineEdit()
        self.input_cidade.setText(carregar_cidade())
        self.input_cidade.setFixedWidth(150)
        self.input_cidade.setStyleSheet("background-color: #27272a; color: #f4f4f5; border: 1px solid #3f3f46; border-radius: 6px; padding: 4px 8px; font-size: 12px;")
        linha_tempo.addWidget(self.input_cidade)
        self.btn_tempo = QPushButton("Atualizar")
        self.btn_tempo.setCursor(Qt.PointingHandCursor)
        self.btn_tempo.setFixedHeight(28)
        self.btn_tempo.setStyleSheet("background-color: #27272a; color: #f4f4f5; border: 1px solid #3f3f46; border-radius: 6px; font-size: 12px; padding: 0 10px;")
        self.btn_tempo.clicked.connect(self._atualizar_tempo_pelo_botao)
        linha_tempo.addWidget(self.btn_tempo)
        tempo_layout.addLayout(linha_tempo)
        self.lbl_proximos_dias = QLabel("")
        self.lbl_proximos_dias.setStyleSheet("color: #a1a1aa; font-size: 12px;")
        self.lbl_proximos_dias.setWordWrap(True)
        tempo_layout.addWidget(self.lbl_proximos_dias)
        layout.addWidget(quadro_tempo)

        # ---- Gmail: ler e-mails e criar itens a partir deles ----
        linha_gmail = QHBoxLayout()
        self.btn_ler_gmail = QPushButton("Ler Gmail")
        self.btn_ler_gmail.setCursor(Qt.PointingHandCursor)
        self.btn_ler_gmail.setFixedHeight(28)
        self.btn_ler_gmail.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px; padding: 0 10px;")
        self.btn_ler_gmail.clicked.connect(self._ler_gmail)
        linha_gmail.addWidget(self.btn_ler_gmail)
        self.btn_conectar_gmail = QPushButton("Conectar Gmail")
        self.btn_conectar_gmail.setCursor(Qt.PointingHandCursor)
        self.btn_conectar_gmail.setFixedHeight(28)
        self.btn_conectar_gmail.setStyleSheet("background-color: #263318; color: #a3e635; border: 1px solid #3f6212; border-radius: 6px; font-size: 12px; padding: 0 10px;")
        self.btn_conectar_gmail.clicked.connect(self._conectar_gmail)
        self.btn_conectar_gmail.hide()
        linha_gmail.addWidget(self.btn_conectar_gmail)
        self.lbl_gmail_status = QLabel("")
        self.lbl_gmail_status.setStyleSheet("color: #a1a1aa; font-size: 12px;")
        linha_gmail.addWidget(self.lbl_gmail_status, stretch=1)
        layout.addLayout(linha_gmail)

        self.lbl_gmail_info = QLabel("")
        self.lbl_gmail_info.setWordWrap(True)
        self.lbl_gmail_info.setStyleSheet("color: #a1a1aa; font-size: 12px; background-color: #18191d; padding: 8px 12px; border-radius: 10px;")
        self.lbl_gmail_info.hide()
        layout.addWidget(self.lbl_gmail_info)

        self.area_sugestoes = QVBoxLayout()
        self.area_sugestoes.setSpacing(4)
        layout.addLayout(self.area_sugestoes)

        # ---- Formulario compacto para adicionar ----
        linha_nova = QHBoxLayout()
        self.input_texto = QLineEdit()
        self.input_texto.setPlaceholderText("Novo item... (Enter adiciona)")
        self.input_texto.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        self.input_texto.returnPressed.connect(self._adicionar_pela_tela)
        linha_nova.addWidget(self.input_texto, stretch=3)
        self.input_data = QLineEdit()
        self.input_data.setPlaceholderText("dd/mm hh:mm")
        self.input_data.setFixedWidth(140)
        self.input_data.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        self.input_data.hide()  # So vale para Lembrete.
        linha_nova.addWidget(self.input_data)
        self.btn_adicionar = QPushButton("Adicionar")
        self.btn_adicionar.setCursor(Qt.PointingHandCursor)
        self.btn_adicionar.setFixedHeight(28)
        self.btn_adicionar.clicked.connect(self._adicionar_pela_tela)
        linha_nova.addWidget(self.btn_adicionar)
        layout.addLayout(linha_nova)

        linha_tipo = QHBoxLayout()
        linha_tipo.addWidget(QLabel("Tipo:"))
        self.botoes_tipo = {}
        for nome in TIPOS:
            b = QPushButton(nome)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(lambda _, n=nome: self._escolher_tipo(n))
            linha_tipo.addWidget(b)
            self.botoes_tipo[nome] = b
        linha_tipo.addWidget(QLabel("Prioridade:"))
        self.botoes_prio = {}
        for nome in PRIORIDADES:
            b = QPushButton(nome)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(lambda _, n=nome: self._escolher_prioridade(n))
            linha_tipo.addWidget(b)
            self.botoes_prio[nome] = b
        linha_tipo.addStretch()
        layout.addLayout(linha_tipo)
        self._atualizar_botoes_tipo()
        self._atualizar_botoes_prio()
        self._atualizar_campos_por_tipo()

        # ---- Filtros por tipo ----
        linha_filtro = QHBoxLayout()
        self.botoes_filtro = {}
        for nome in ("Todos",) + TIPOS:
            b = QPushButton(nome if nome == "Todos" else nome + "s")
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(lambda _, n=nome: self._escolher_filtro(n))
            linha_filtro.addWidget(b)
            self.botoes_filtro[nome] = b
        linha_filtro.addStretch()
        layout.addLayout(linha_filtro)
        self._atualizar_botoes_filtro()

        # ---- Lista: no maximo 6 por vez, sem rolagem ----
        self.area_lista = QVBoxLayout()
        quadro = QFrame()
        quadro.setStyleSheet("QFrame { background-color: #18191d; border-radius: 12px; border: 1px solid #27272a; }")
        quadro.setLayout(self.area_lista)
        layout.addWidget(quadro)
        self.btn_mais_lista = QPushButton("Mostrar mais")
        self.btn_mais_lista.setCursor(Qt.PointingHandCursor)
        self.btn_mais_lista.setFixedHeight(28)
        self.btn_mais_lista.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px;")
        self.btn_mais_lista.clicked.connect(self._mostrar_mais_lista)
        layout.addWidget(self.btn_mais_lista)
        self._mostrar_lista()

        # Tempo carrega depois da tela aparecer, para nao travar a abertura.
        QTimer.singleShot(100, self._atualizar_tempo)

    # ------------------------------------------------------------ tempo ---
    def _atualizar_tempo_pelo_botao(self):
        cidade = self.input_cidade.text().strip()
        if cidade:
            salvar_cidade(cidade)
        self._atualizar_tempo()

    def _atualizar_tempo(self):
        cidade = self.input_cidade.text().strip() or carregar_cidade()
        previsao = buscar_previsao(cidade)
        if previsao is None:
            self.lbl_tempo.setText("Tempo (%s): sem conexão" % cidade)
            self.lbl_proximos_dias.setText("Sem internet agora — tente atualizar mais tarde.")
            return
        temp = previsao["temperatura"]
        temp_txt = ("%.0f°C" % temp) if temp is not None else "—"
        self.lbl_tempo.setText("Tempo (%s): %s, %s" % (
            previsao["cidade"], temp_txt, previsao["condicao"] or ""))
        partes = []
        for d in previsao["dias"]:
            if d["max"] is None:
                continue
            partes.append("%s: %.0f°/%.0f° %s" % (
                d["dia"], d["max"], d["min"], d["condicao"]))
        self.lbl_proximos_dias.setText("  •  ".join(partes))

    # ------------------------------------------------------------ gmail ---
    def _ler_gmail(self):
        # v6.4: caminho novo primeiro (senha de app, sem OAuth —
        # google_simples.py). O OAuth antigo continua como reserva
        # para quem ja configurou credentials.json + token.
        self._limpar_sugestoes()
        try:
            import google_simples
        except Exception:
            google_simples = None
        if google_simples is not None and google_simples.gmail_configurado():
            self.btn_conectar_gmail.hide()
            self.lbl_gmail_info.hide()
            self.lbl_gmail_status.setText("Gmail: buscando e-mails...")
            emails, erro = google_simples.listar_nao_lidos(10)
            if erro:
                self.lbl_gmail_status.setText("Gmail: erro")
                self.lbl_gmail_info.setText(erro)
                self.lbl_gmail_info.show()
                return
            if not emails:
                self.lbl_gmail_status.setText("Gmail: nenhum e-mail nao lido.")
                return
            importantes = sum(1 for e in emails if e.get("importante"))
            self.lbl_gmail_status.setText(
                "Gmail: %d nao lidos (%d importantes)" % (len(emails), importantes))
            self._mostrar_sugestoes_gmail(emails)
            return
        try:
            import gmail_organizar as gmail
        except Exception as e:
            self.lbl_gmail_info.setText("Nao consegui abrir o leitor de Gmail: %s" % e)
            self.lbl_gmail_info.show()
            return
        estado, mensagem = gmail.status_gmail()
        if estado in ("sem_biblioteca", "sem_credenciais"):
            # Sem OAuth configurado: mostra o caminho novo, mais simples.
            self.lbl_gmail_status.setText("Gmail: nao configurado")
            if google_simples is not None:
                mensagem = google_simples.PASSO_A_PASSO_GMAIL
            self.lbl_gmail_info.setText(mensagem)
            self.lbl_gmail_info.show()
            self.btn_conectar_gmail.hide()
            return
        if estado == "sem_token":
            self.lbl_gmail_status.setText("Gmail: falta autorizar")
            self.lbl_gmail_info.setText(mensagem)
            self.lbl_gmail_info.show()
            self.btn_conectar_gmail.show()
            return
        self.btn_conectar_gmail.hide()
        self.lbl_gmail_info.hide()
        self.lbl_gmail_status.setText("Gmail: buscando e-mails...")
        emails, erro = gmail.listar_nao_lidos(10)
        if erro:
            self.lbl_gmail_status.setText("Gmail: erro")
            self.lbl_gmail_info.setText(erro)
            self.lbl_gmail_info.show()
            return
        if not emails:
            self.lbl_gmail_status.setText("Gmail: nenhum e-mail nao lido.")
            return
        self.lbl_gmail_status.setText("Gmail: %d nao lidos" % len(emails))
        self._mostrar_sugestoes_gmail(emails)

    def _conectar_gmail(self):
        try:
            import gmail_organizar as gmail
        except Exception as e:
            self.lbl_gmail_info.setText("Nao consegui abrir o leitor de Gmail: %s" % e)
            self.lbl_gmail_info.show()
            return
        self.lbl_gmail_status.setText("Gmail: autorize no navegador...")
        _, erro = gmail.obter_servico()
        if erro:
            self.lbl_gmail_info.setText(erro)
            self.lbl_gmail_info.show()
            return
        self.lbl_gmail_info.hide()
        self._ler_gmail()

    def _limpar_sugestoes(self):
        while self.area_sugestoes.count():
            item = self.area_sugestoes.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def _mostrar_sugestoes_gmail(self, emails):
        try:
            import gmail_organizar as gmail
        except Exception:
            return
        self._limpar_sugestoes()
        for email in emails[:5]:
            linha = QHBoxLayout()
            sugestao = gmail.sugerir_tipo(email)
            texto = gmail.texto_para_item(email)
            marca = "! " if email.get("importante") else ""
            lbl = QLabel("%s%s  •  sugestão: %s" % (marca, texto, sugestao))
            lbl.setWordWrap(True)
            linha.addWidget(lbl, stretch=1)
            botoes = {}
            for tipo in TIPOS:
                b = QPushButton("+ " + tipo)
                b.setCursor(Qt.PointingHandCursor)
                b.setFixedHeight(28)
                b.clicked.connect(lambda _, t=tipo, e=email, btns=botoes: self._adicionar_do_gmail(e, t, btns))
                linha.addWidget(b)
                botoes[tipo] = b
            caixa = QWidget()
            caixa.setLayout(linha)
            caixa.setStyleSheet("background-color: #18191d; border-radius: 10px; border: 1px solid #27272a;")
            self.area_sugestoes.addWidget(caixa)

    def _adicionar_do_gmail(self, email, tipo, botoes):
        try:
            import gmail_organizar as gmail
        except Exception:
            return
        texto = gmail.texto_para_item(email)
        data = ""
        if tipo == "Lembrete":
            data = self._data_do_email(email)
        item = self.adicionar_item(texto, tipo, data=data)
        if item is not None:
            for b in botoes.values():
                b.setEnabled(False)
            self.lbl_gmail_status.setText("Adicionado como %s." % tipo)

    @staticmethod
    def _data_do_email(email):
        # Data do e-mail em dd/mm hh:mm, para o Lembrete ja vir com data.
        try:
            from email.utils import parsedate_to_datetime
            dt = parsedate_to_datetime(email.get("data") or "")
            return dt.strftime("%d/%m %H:%M")
        except Exception:
            return ""

    # ----------------------------------------------------- tipo/prioridade -
    def _escolher_tipo(self, nome):
        self.tipo_novo = nome
        self._atualizar_botoes_tipo()
        self._atualizar_campos_por_tipo()

    def _atualizar_botoes_tipo(self):
        for nome, b in self.botoes_tipo.items():
            if nome == self.tipo_novo:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border-radius: 8px; font-weight: bold;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 8px;")

    def _atualizar_campos_por_tipo(self):
        # Data/hora so aparece (e so vale) para Lembrete;
        # prioridade so aparece para Tarefa.
        if self.tipo_novo == "Lembrete":
            self.input_data.show()
        else:
            self.input_data.hide()
        for b in self.botoes_prio.values():
            b.setVisible(self.tipo_novo == "Tarefa")

    def _escolher_prioridade(self, nome):
        self.prioridade_atual = nome
        self._atualizar_botoes_prio()

    def _atualizar_botoes_prio(self):
        for nome, b in self.botoes_prio.items():
            if nome == self.prioridade_atual:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border-radius: 8px; font-weight: bold;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 8px;")

    def _escolher_filtro(self, nome):
        self.filtro_atual = nome
        self._limite_lista = 6
        self._atualizar_botoes_filtro()
        self._mostrar_lista()

    def _atualizar_botoes_filtro(self):
        for nome, b in self.botoes_filtro.items():
            if nome == self.filtro_atual:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border-radius: 8px; font-weight: bold;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 8px;")

    # ------------------------------------------------------------ itens ----
    def _adicionar_pela_tela(self):
        texto = self.input_texto.text().strip()
        if not texto:
            return
        if _PADRAO_DOCUMENTO.search(texto):
            self.input_texto.setPlaceholderText("Nao guardo documento aqui.")
            self.input_texto.clear()
            return
        data = ""
        if self.tipo_novo == "Lembrete":
            quando = _quando_de_texto(self.input_data.text())
            if not quando:
                self.input_data.setPlaceholderText("Use dd/mm hh:mm")
                return
            data = quando.isoformat(timespec="minutes")
        elif self.tipo_novo == "Tarefa":
            data = self.input_data.text().strip()  # prazo antigo, se digitado
        prioridade = self.prioridade_atual if self.tipo_novo == "Tarefa" else ""
        if self.adicionar_item(texto, self.tipo_novo, data=data, prioridade=prioridade) is not None:
            self.input_texto.clear()
            self.input_data.clear()

    def adicionar_item(self, texto, tipo="Tarefa", data="", prioridade="Média",
                       feito=False, avisado=False, criado=None):
        if _PADRAO_DOCUMENTO.search(texto or ""):
            return None
        if tipo not in TIPOS:
            tipo = "Nota"
        novo_id = max([i.get("id", 0) for i in self.itens], default=0) + 1
        item = {"id": novo_id, "tipo": tipo, "texto": texto.strip(),
                "data": data or "",
                "prioridade": prioridade if tipo == "Tarefa" else "",
                "feito": bool(feito), "avisado": bool(avisado),
                "criado": criado or datetime.now().isoformat(timespec="minutes"),
                "origem": "organizar"}
        self.itens.append(item)
        salvar_itens(self.itens)
        self._mostrar_lista()
        return item

    def adicionar_lembrete(self, texto, quando):
        """Compatibilidade: mesma ideia do adicionar_lembrete antigo."""
        if isinstance(quando, datetime):
            data = quando.isoformat(timespec="minutes")
        else:
            data = str(quando or "")
        return self.adicionar_item(texto, "Lembrete", data=data)

    def adicionar_em_segundos(self, texto, segundos):
        return self.adicionar_lembrete(
            texto, datetime.now() + timedelta(seconds=segundos))

    def concluir_item(self, item_id):
        for item in self.itens:
            if item["id"] == item_id and not item.get("feito"):
                item["feito"] = True
                salvar_itens(self.itens)
                self._mostrar_lista()
                self._dar_xp(10)
                return True
        return False

    def apagar_item(self, item_id):
        self.itens = [i for i in self.itens if i["id"] != item_id]
        salvar_itens(self.itens)
        self._mostrar_lista()

    # Alias com os nomes antigos, para quem ja chamava as telas separadas.
    def concluir_tarefa(self, item_id):
        return self.concluir_item(item_id)

    def apagar_tarefa(self, item_id):
        self.apagar_item(item_id)

    def apagar_lembrete(self, item_id):
        self.apagar_item(item_id)

    def apagar_nota(self, item_id):
        self.apagar_item(item_id)

    def _dar_xp(self, pontos):
        try:
            from memoria import ganhar_xp
            ganhar_xp(pontos)
            if self.janela_principal and hasattr(self.janela_principal, "atualizar_nivel"):
                self.janela_principal.atualizar_nivel()
        except Exception:
            pass

    # ------------------------------------------------------------ lista ----
    def _itens_filtrados(self):
        if self.filtro_atual in TIPOS:
            return [i for i in self.itens if i.get("tipo") == self.filtro_atual]
        return list(self.itens)

    def _total_lista(self):
        return len(self._itens_filtrados())

    def _mostrar_mais_lista(self):
        self._limite_lista += 6
        if self._limite_lista >= self._total_lista():
            self._limite_lista = 6
        self._mostrar_lista()

    def _atualizar_btn_mais(self, total):
        if total <= 6:
            self.btn_mais_lista.hide()
        else:
            self.btn_mais_lista.show()
            resto = total - self._limite_lista
            self.btn_mais_lista.setText(
                "Mostrar mais (%d restantes)" % resto if resto > 0 else "Voltar ao inicio")

    def _mostrar_lista(self):
        while self.area_lista.count():
            item = self.area_lista.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        filtrados = self._itens_filtrados()
        if not filtrados:
            self.area_lista.addWidget(QLabel("Nada por aqui. Adicione um item acima."))
        # Feitos vao para o fim; dentro do grupo, o mais recente primeiro.
        # (sort estavel: primeiro por data desc, depois por feito.)
        ordenados = sorted(filtrados, key=lambda x: x.get("criado") or "",
                           reverse=True)
        ordenados = sorted(ordenados, key=lambda x: bool(x.get("feito")))
        self._atualizar_btn_mais(len(filtrados))
        for item in ordenados[:self._limite_lista]:
            linha = QHBoxLayout()
            cor = CORES_TIPO.get(item.get("tipo"), "#f4f4f5")
            bolinha = QLabel("●")
            bolinha.setStyleSheet("color: %s; font-size: 12px;" % cor)
            linha.addWidget(bolinha)
            partes = [item.get("texto", "")]
            if item.get("tipo") == "Tarefa" and item.get("prioridade"):
                partes.append("(%s)" % item["prioridade"])
            if item.get("data"):
                partes.append("• %s" % str(item["data"]).replace("T", " "))
            lbl = QLabel("  ".join(partes))
            lbl.setWordWrap(True)
            if item.get("feito"):
                fonte = QFont(lbl.font())
                fonte.setStrikeOut(True)
                lbl.setFont(fonte)
                lbl.setStyleSheet("color: #71717a;")
            linha.addWidget(lbl, stretch=1)
            if not item.get("feito") and item.get("tipo") in ("Tarefa", "Lembrete"):
                b_ok = QPushButton("Concluir")
                b_ok.setCursor(Qt.PointingHandCursor)
                b_ok.setFixedHeight(28)
                b_ok.clicked.connect(lambda _, i=item["id"]: self.concluir_item(i))
                linha.addWidget(b_ok)
            b_del = QPushButton("Apagar")
            b_del.setCursor(Qt.PointingHandCursor)
            b_del.setFixedHeight(28)
            b_del.clicked.connect(lambda _, i=item["id"]: self.apagar_item(i))
            linha.addWidget(b_del)
            caixa = QWidget()
            caixa.setLayout(linha)
            self.area_lista.addWidget(caixa)
        self.area_lista.addStretch()
