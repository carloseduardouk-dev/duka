# memoria_grafo.py — Ultron v7.18.6
# v7.18.6 (Senhor 18/12 05:18: "vamos melhorar
# isso tbm usando holograma fluido", foto da aba
# Memoria): vortice vira holograma fluido igual ao
# avatar do video — scanlines finas segmentadas com
# onda viajante, particulas em espiral apertando pro
# nucleo e aneis wireframe, tudo ATRAS de nos/
# ligacoes/rotulos (legivel e editavel como sempre:
# clique, arrasto, zoom, editor e relacoes intactos).
# 60 fps so no vortice visivel, fase continua pelo
# relogio (sem salto) e tempo virtual escalado pra
# orbita nao acelerar; governador degrada qualidade/
# intervalo (medio 33 ms, leve 50, minimo 100,
# pressao critica pausa) — efeito degrada, olhos e
# edicao nunca. Geometria pura em
# memoria_holograma.py (testavel sem Qt).
# v7.8.9 (Senhor escolheu 'Memoria vortice vivo',
# ideia surrupiada com credito do reel VORTEX do
# @misael.systems; nenhum codigo de terceiros):
# novo estilo Vortice — nucleo Carlos brilhante no
# centro, aneis orbitais girando, bracos do vortice,
# nos orbitando, ligacao acesa/pulsando quando a
# memoria foi usada ha pouco, legenda na tela.
# Padrao novo so sem escolha explicita salva (estado
# antigo sem marca migra); escolha explicita de
# qualquer estilo manda e sobrevive restart/update.
# Ciclo de conferencia honesto reaproveita a sede
# total (sabedoria.py): regra pendente vira no com
# anel amarelo tracejado pulsando, aprovada/recusada
# muda o anel; fato com fonte guarda direto como ja
# era, regra so vale com APROVO SAB-... da Muse no
# correio. Fundir agora pede confirmacao (apagar ja
# pedia). Leve: mesmo timer/governador, pausa com a
# tela fechada/pilula/dorme, teto de nos com '+N'.
# v7.7.3 (Senhor: 'Grafo galaxia nao mudou'): causa era
# visual sutil demais -- mesmo layout da Rede, so com
# estrelinhas fracas e orbita quase invisivel, sem
# espiral. Agora galaxia inconfundivel: fundo radial
# profundo, nebulosas, 2 bracos espirais girando devagar,
# orbitas elipticas tracejadas, nos-estrela com brilho
# em cruz, nucleo Carlos radiante com anel inclinado,
# rotulo de relacao so no destaque (sem poluir). Estilo
# antigo salvo sem escolha explicita volta pra Galaxia
# uma vez; escolher Rede/Cerebro agora marca escolha e
# e respeitado no update. Leve: governador degrada.
# v7.6.6 (galaxia leve): maximo de nos desenhados
# (nucleo/selecionado/hover/busca/mais conectados
# primeiro, resto vira '+N nos'), animacao pausa
# com a tela fechada/stand-by (olhos nunca pagam),
# orbitas elipticas suaves, brilho/raio por
# importancia, degradacao pelo governador (menos
# estrelas/glow). Edicao/relacoes/merge/delete e
# no de chave so apontando cofre: intactos.
# v6.8.9: galaxia espalhada de verdade (print do Carlos:
# KITT/JARVIS/WALL-E/HAL/Skynet embolados no centro).
# Causa: o raio crescia linear com a ordem BFS (primeiros
# nos todos a ~64-90 px do nucleo, rotulo de 70+ px em
# cima do vizinho). Agora: orbitas ELIPTICAS (usa a
# largura do canvas, nao so o menor lado) em ANEIS com
# capacidade proporcional ao perimetro, angulos
# escalonados entre aneis e mesma velocidade por anel
# (o espacamento se mantem girando). Rotulo com
# anti-sobreposicao: prioridade nucleo > selecionado >
# hover > busca > mais conectado; rotulo que bateria em
# outro ja desenhado fica oculto ate o no girar pra um
# espaco livre (hover/selecionar sempre mostra), e o
# rotulo tenta o lado de fora da orbita antes de sumir.
# Rotulo de relacao so entra se nao bater em rotulo de
# no e longe do centro (ou se a ponta esta selecionada/
# em hover). Galaxia continua se movendo sozinha.
# v6.7.14: animacao da galaxia segue o governador de hardware
# (grafo_animacao_ms: leve 120 ms, caprichado 50 ms, pressao
# critica pausa) — degradavel, volta sozinha com folego.
# v6.7.10: nucleo de verdade no grafo -- busca 'nucleo'/
# 'ultron' acha e seleciona o centro, nome 'Nucleo Ultron'
# inteiro sem corte (metrica da fonte bold + rotulo com
# fundo, preso dentro do canvas), familia conectada ao
# centro (Carlos ligado ao nucleo, Yasmin filha de Carlos)
# com rotulos legiveis e nos ordenados por conexao (grupo
# junto na orbita). Juntar/ligar com 'nucleo' no editor
# liga no centro, nao funde nem some com o no.
# v6.7.9: botao "Apagar" no editor do no, com confirmacao
# simples -- mesmo efeito do comando de chat "apagar <nome>":
# no arquivado com registro, relacoes limpas, grafo redesenha
# na hora.
# v6.7.7: botao "Juntar com outro no" no editor (Filha+Yasmin
# viram um no so, na hora, grafo redesenhado sem sair da tela)
# e recarregar() forcando layout+redesenho.
# v6.7.6: grafo editavel de verdade. Clicar num no abre o
# editor embaixo do canvas: nome, nota livre ("minha filha"),
# tipo (pessoa/lugar/coisa/fato, botoes -- sem QComboBox) e
# relacoes nomeadas com outros nos ("Yasmin --filha de-->
# Carlos": criar, renomear o rotulo, remover). Salva na hora
# no memoria_ultron.json (campos novos opcionais, JSON antigo
# migra sem perda) e o grafo recarrega sem perder nada. No
# core/vault nao e editavel. Relacao nomeada aparece como
# linha colorida com o rotulo desenhado; cor do no e por tipo.
# Busca sem acento: casou, destaca e seleciona o no (editor
# abre nele). Botao "Organizar memoria" consolida duplicadas
# sem apagar o original. Busca de contexto pro cerebro mora
# em memoria.buscar_contexto (BM25 + grafo); aqui fica so o
# atalho com o nome antigo.
#
# Grafo de memoria estilo GALAXIA animada (v5.2): fundo escuro
# com estrelas fixas, nos como estrelas brilhantes com glow,
# linhas finas como constelacoes. Os nos orbitam sozinhos ao
# redor do nucleo (QTimer de 50 ms redesenhando SO o canvas),
# com leve flutuacao senoidal. Arrastar um no (ao soltar, volta
# a orbitar da posicao solta) e zoom com a roda (0,5-2,0x).
#
# Regra de rolagem (v6.7.6): 1 QScrollArea no app inteiro, so
# na Conversa. Aqui nada rola: o editor rouba altura do canvas
# e cabe no painel de 840x540 (mini: 500x220 fixos, sem editor).
# - sem QComboBox, sem float no QPainter (tudo int() +
#   try/except no paintEvent), botoes de 28 px
# - sem guardar documento (a recusa vive em memoria.py)
import math
import random
import time
from datetime import date, datetime

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QLabel,
    QPushButton, QToolTip, QMessageBox,
)
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import (QPainter, QPen, QBrush, QColor,
    QFont, QFontMetrics, QPainterPath,
    QRadialGradient)

from memoria_holograma import (
    aneis_wireframe, intervalo_holograma_ms,
    particulas_vortice, qualidade_holograma,
    scanlines_vortice,
)
from memoria import (
    carregar_memoria, salvar_memoria, adicionar_lembranca,
    atualizar_entidade,
    adicionar_relacao, remover_relacao, editar_relacao_rotulo,
    consolidar_memoria, buscar_contexto, normalizar_texto,
    juntar_entidades, eh_nome_generico, TIPOS_ENTIDADE,
    apagar_lembranca_memoria, eh_nome_nucleo,
    eh_entidade_nucleo, NOME_NUCLEO,
)

# --- Estilo galaxia: cores por tipo de entidade -------------------
COR_FUNDO = "#0b0e14"    # ceu escuro da galaxia
COR_NUCLEO = "#22c55e"   # verde
COR_PESSOAS = "#ec4899"  # rosa
COR_LUGARES = "#a855f7"  # roxo
COR_OUTRAS = "#eab308"   # amarelo
COR_VAULT = "#22d3ee"    # ciano
COR_PADRAO = "#38bdf8"   # azul

CORES_TIPO = {
    "pessoa": COR_PESSOAS,
    "lugar": COR_LUGARES,
    "coisa": COR_OUTRAS,
    "fato": COR_PADRAO,
}
CORES_CATEGORIA = {
    "Pessoas": COR_PESSOAS,
    "Local": COR_LUGARES,
    "Lugares": COR_LUGARES,
    "Outras coisas": COR_OUTRAS,
}
ROTULOS_TIPO = {"pessoa": "Pessoa", "lugar": "Lugar",
                "coisa": "Coisa", "fato": "Fato"}
MAX_RELACOES_VISIVEIS = 2  # sem rolagem: o resto vira "+N relacoes"

RAIO_NUCLEO = 16
RAIO_NO = 12
MARGEM_BORDA = 20        # px: nenhum no pode ficar mais perto da borda
ZOOM_MIN, ZOOM_MAX = 0.5, 2.0
INTERVALO_ANIMACAO_MS = 50   # estilos comuns; vortice holograma = 16 ms (60 fps)


def _governador_animacao_ms():
    """Valor cru do governador (autoajustes), cache
    30 s. None = sem autoajuste (caprichado);
    0 = pressao critica, animacao pausada."""
    try:
        import json as _json
        import os as _os
        import desempenho

        def _ler():
            caminho = _os.environ.get(
                "ULTRON_MODO_VIVO_ESTADO") or _os.path.join(
                    _os.path.dirname(_os.path.abspath(__file__)),
                    "modo_vivo.json")
            with open(caminho, encoding="utf-8") as f:
                estado = _json.load(f)
            valor = (estado.get("autoajustes") or {}).get(
                "grafo_animacao_ms")
            return None if valor is None else int(valor)

        valor = desempenho.cache_obter(
            "grafo_animacao_ms", 30, _ler)
        if valor is None:
            return None
        return max(0, min(500, int(valor)))
    except Exception:
        return None


def _intervalo_animacao_ms(estilo="vortice"):
    """Intervalo do timer: vortice holograma a
    60 fps no caprichado, degradando pelo
    governador; outros estilos como sempre."""
    return intervalo_holograma_ms(
        _governador_animacao_ms(), estilo)
SEMENTE_ESTRELAS = 20261206  # fixa: o ceu de fundo e sempre o mesmo
NUM_ESTRELAS_FUNDO = 110
MAX_NOS_DESENHADOS = 120  # v7.6.6: teto leve
MAX_ORBITAS_DESENHADAS = 6
ESTILOS_GRAFO = ("vortice", "galaxia", "rede", "cerebro")
ROTULOS_ESTILO = {"vortice": "Vórtice", "galaxia": "Galáxia",
                  "rede": "Rede", "cerebro": "Cérebro"}
ESTILO_PADRAO = "vortice"
MAX_NOS_CONFERENCIA = 12
DIAS_USO_RECENTE = 7
LEGENDA_VORTICE = (
    "Vórtice holograma — Carlos no centro, memórias orbitando",
    "anel amarelo tracejado = conferindo (espera a Muse)",
    "anel verde ✓ = aprovada · anel vermelho = recusada",
    "linha acesa/pulsando = memória usada há pouco",
    "cores: rosa pessoa · roxo lugar · amarelo coisa · azul fato",
)


def estilo_grafo_de_dados(dados):
    """Estilo que vale pro estado salvo (v7.8.9):
    escolha explicita (marca grafo_estilo_escolhido)
    manda, qualquer estilo; sem marca — inclusive
    o padrao antigo Galaxia — migra pro Vortice."""
    dados = dados or {}
    estilo = str(dados.get("grafo_estilo") or "")
    if estilo in ESTILOS_GRAFO and dados.get(
            "grafo_estilo_escolhido"):
        return estilo
    return ESTILO_PADRAO


def _data_do_no(valor):
    texto = str(valor or "").strip()
    if not texto:
        return None
    try:
        return datetime.fromisoformat(
            texto.replace("Z", "")).date()
    except Exception:
        try:
            return date.fromisoformat(texto[:10])
        except Exception:
            return None


def uso_recente_no(no, hoje=None):
    """Memoria usada ha pouco: ultimo_acesso (busca
    do cerebro registra) ou atualizacao recente."""
    hoje = hoje or date.today()
    for campo in ("ultimo_acesso", "atualizado_em"):
        quando = _data_do_no((no or {}).get(campo))
        if quando is not None:
            return 0 <= (hoje - quando).days \
                <= DIAS_USO_RECENTE
    return False


def estado_conferencia_no(no):
    estado = str((no or {}).get("conferencia") or "")
    return estado if estado in (
        "pendente", "aprovada", "recusada") else ""


def nos_conferencia_sabedoria():
    """Regras da sede total como nos de conferencia
    (v7.8.9): pendentes primeiro, depois aprovadas/
    recusadas recentes. So leitura do estado que a
    sabedoria.py ja guarda; aprovacao continua sendo
    so o APROVO SAB-... da Muse no correio."""
    try:
        import sabedoria
        estado = sabedoria.carregar_estado()
    except Exception:
        return []
    itens = [i for i in (estado.get("pendentes") or [])
             if isinstance(i, dict)
             and i.get("status") in (
                 "pendente", "aprovada", "recusada")]
    itens.sort(key=lambda i: (
        0 if i.get("status") == "pendente" else 1,
        str(i.get("criado_em") or "")), reverse=False)
    # Pendentes todos; resolvidas so as mais novas.
    pendentes = [i for i in itens
                 if i.get("status") == "pendente"]
    resolvidas = [i for i in itens
                  if i.get("status") != "pendente"]
    resolvidas.sort(
        key=lambda i: str(i.get("criado_em") or ""),
        reverse=True)
    return (pendentes + resolvidas)[:MAX_NOS_CONFERENCIA]


def estilo_grafo_salvo():
    try:
        return estilo_grafo_de_dados(carregar_memoria())
    except Exception:
        return ESTILO_PADRAO


def salvar_estilo_grafo(estilo):
    # Persiste na memoria (preservada no update).
    if estilo not in ESTILOS_GRAFO:
        return False
    try:
        dados = carregar_memoria()
        dados["grafo_estilo"] = estilo
        dados["grafo_estilo_escolhido"] = True
        salvar_memoria(dados)
        return True
    except Exception:
        return False
AMPLITUDE_FLUTUACAO = 3     # px da flutuacao senoidal (v6.8.9: menor, nao re-embola)

_ESTILO_INPUT = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 8px; "
    "padding: 4px 10px; font-size: 12px;")
_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 8px;")
_ESTILO_BOTAO_ATIVO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; padding: 2px 8px;")


def _cor_do_no(lem):
    tipo = (lem or {}).get("tipo_entidade", "")
    if tipo in CORES_TIPO:
        return QColor(CORES_TIPO[tipo])
    return QColor(CORES_CATEGORIA.get(
        (lem or {}).get("categoria", ""), COR_PADRAO))


def _velocidade_para_raio(raio):
    """Velocidade angular (radianos por tick de 50 ms): orbitas
    internas giram mais rapido que as externas, como galaxia."""
    return max(0.0006, min(0.0028, 0.16 / max(int(raio), 40)))


def _posicao_orbital(no, cx, cy, tempo):
    """Posicao do no no instante `tempo`: orbita circular ao
    redor do centro + leve flutuacao senoidal. Tudo int."""
    angulo = float(no.get("angulo", 0.0))
    # Orbita eliptica (v6.8.9): raio_x/raio_y quando o
    # layout calculou; sem eles, circulo de raio_orbital.
    raio = float(no.get("raio_orbital", 120))
    raio_x = float(no.get("raio_x", raio))
    raio_y = float(no.get("raio_y", raio))
    fase = float(no.get("fase", 0.0))
    bx = AMPLITUDE_FLUTUACAO * math.sin(tempo * 0.02 + fase)
    by = AMPLITUDE_FLUTUACAO * math.cos(tempo * 0.017 + fase * 1.3)
    x = int(cx + raio_x * math.cos(angulo) + bx)
    y = int(cy + raio_y * math.sin(angulo) + by)
    return x, y


def buscar_lembrancas_relacionadas(pergunta, limite=5):
    """Atalho com o nome antigo (o cerebro chama assim): a busca
    de verdade e memoria.buscar_contexto -- BM25 sem acento,
    stopwords PT-BR, entidade exata, vizinho no grafo,
    importancia e recencia. "filha" traz a Yasmin com a relacao
    dela, nao so quem tem a palavra no detalhe."""
    try:
        return buscar_contexto(pergunta, limite=limite)
    except Exception:
        return []


class TelaMemoriaGrafo(QWidget):
    """Tela cheia do grafo-galaxia com editor de no. Reutilizavel
    como mini-grafo: TelaMemoriaGrafo(parent, tamanho, mini=True)
    usa canvas fixo de 500x220, sem editor nem campo novo."""

    def showEvent(self, event):
        # Aba Memoria aberta: galaxia anima (v7.6.6).
        try:
            super().showEvent(event)
        except Exception:
            pass
        # v7.7.3: ao abrir a Memoria, estilo salvo manda
        # e o canvas sincroniza + repinta na hora.
        try:
            self.recarregar()
        except Exception:
            pass
        try:
            self.aplicar_estilo_grafo(
                estilo_grafo_salvo(), salvar=False)
        except Exception:
            pass
        canvas = getattr(self, "widget_canvas", None)
        if canvas is not None:
            canvas._intervalo_atual_ms = None
            QTimer.singleShot(
                0, canvas.aplicar_intervalo_animacao)
            canvas.update()
            canvas.repaint()

    def hideEvent(self, event):
        # Aba fechada/stand-by: pausa a galaxia.
        canvas = getattr(self, "widget_canvas", None)
        if canvas is not None:
            try:
                canvas._timer_animacao.stop()
            except Exception:
                pass
        try:
            super().hideEvent(event)
        except Exception:
            pass

    def __init__(self, parent=None, tamanho_padrao=13, mini=False):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.mini = bool(mini)
        self.setMouseTracking(True)
        self.termo_busca = ""
        self.no_selecionado = None
        self.nos = []
        self.conexoes = []
        self._tipo_editor = "fato"

        self._carregar_nos_memoria()

        layout_principal = QVBoxLayout(self)
        if self.mini:
            layout_principal.setContentsMargins(10, 8, 10, 8)
            layout_principal.setSpacing(8)
        else:
            layout_principal.setContentsMargins(16, 10, 16, 10)
            layout_principal.setSpacing(6)

        topo_layout = QHBoxLayout()
        topo_layout.setSpacing(6)
        lbl_titulo = QLabel("🌌 Memória")
        lbl_titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 4}px; "
            "font-weight: bold; color: #ffffff;")
        topo_layout.addWidget(lbl_titulo)
        topo_layout.addStretch()
        # Seletor de estilo (v7.6.6): botoes 28px, sem
        # combo/rolagem; escolha persiste na memoria.
        self.estilo_grafo = estilo_grafo_salvo()
        self.botoes_estilo = {}
        if not self.mini:
            for estilo in ESTILOS_GRAFO:
                b = QPushButton(ROTULOS_ESTILO[estilo])
                b.setFixedHeight(28)
                b.setCheckable(True)
                b.setCursor(Qt.PointingHandCursor)
                b.clicked.connect(
                    lambda _, e=estilo:
                    self.aplicar_estilo_grafo(e))
                topo_layout.addWidget(b)
                self.botoes_estilo[estilo] = b
            self._atualizar_botoes_estilo()
        layout_principal.addLayout(topo_layout)
        # Segunda fileira (v7.8.9): com 4 estilos, titulo
        # + estilos + Organizar + busca nao cabem numa
        # fileira so no painel — Organizar e busca descem,
        # nada fica cortado. Mini segue numa fileira.
        if self.mini:
            topo_layout = QHBoxLayout()
            topo_layout.setSpacing(6)
        else:
            topo_layout = QHBoxLayout()
            topo_layout.setSpacing(6)
            layout_principal.addLayout(topo_layout)
        self.btn_organizar = None
        if not self.mini:
            self.btn_organizar = QPushButton("Organizar memória")
            self.btn_organizar.setFixedHeight(28)
            self.btn_organizar.setCursor(Qt.PointingHandCursor)
            self.btn_organizar.setStyleSheet(_ESTILO_BOTAO)
            self.btn_organizar.setToolTip(
                "Agrupa lembranças duplicadas/repetidas sem "
                "apagar o original (fica arquivado no arquivo).")
            self.btn_organizar.clicked.connect(self._organizar)
            topo_layout.addWidget(self.btn_organizar)
        self.input_busca = QLineEdit()
        self.input_busca.setPlaceholderText("🔍 Procurar...")
        if self.mini:
            self.input_busca.setFixedWidth(200)
        else:
            self.input_busca.setMinimumWidth(160)
        self.input_busca.setFixedHeight(28)
        self.input_busca.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; border-radius: 14px; "
            f"padding: 4px 12px; font-size: {self.tamanho_atual - 1}px;")
        self.input_busca.textChanged.connect(self.filtrar_busca)
        if self.mini:
            topo_layout.addWidget(self.input_busca)
            layout_principal.addLayout(topo_layout)
        else:
            topo_layout.addWidget(self.input_busca, stretch=1)

        self.widget_canvas = CanvasGrafo(self)
        self.widget_canvas.estilo = getattr(
            self, "estilo_grafo", "vortice")
        if self.mini:
            self.widget_canvas.setFixedSize(500, 220)
        else:
            self.widget_canvas.setMinimumHeight(170)
        layout_principal.addWidget(self.widget_canvas, stretch=1)

        # Detalhe (sem selecao / core / vault / mini).
        self.lbl_detalhe = QLabel(
            "Clique num nó pra editar nome, nota, tipo e relações.")
        self.lbl_detalhe.setWordWrap(True)
        self.lbl_detalhe.setStyleSheet(
            "background-color: #18191d; color: #d4d4d8; "
            "border: 1px solid #27272a; border-radius: 10px; "
            f"padding: 8px 12px; font-size: {self.tamanho_atual - 1}px;")
        layout_principal.addWidget(self.lbl_detalhe)

        # Editor do no (so tela cheia, so no filho).
        self.editor = None
        self.input_nova_memoria = None
        if not self.mini:
            self.editor = self._criar_editor()
            self.editor.setVisible(False)
            layout_principal.addWidget(self.editor)

            self.input_nova_memoria = QLineEdit()
            self.input_nova_memoria.setFixedHeight(36)
            self.input_nova_memoria.setPlaceholderText(
                "Novo nó ou lembrança (ex: Yasmin) — Enter guarda "
                "e já abre pra editar...")
            self.input_nova_memoria.setStyleSheet(
                "background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; border-radius: 10px; "
                f"padding: 6px 14px; font-size: {self.tamanho_atual}px;")
            self.input_nova_memoria.returnPressed.connect(
                self.salvar_nova_memoria)
            layout_principal.addWidget(self.input_nova_memoria)

    def _atualizar_botoes_estilo(self):
        for estilo, b in (getattr(
                self, "botoes_estilo", {}) or {}).items():
            ativo = estilo == getattr(
                self, "estilo_grafo", "vortice")
            b.setChecked(ativo)
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO if ativo
                else _ESTILO_BOTAO)

    def aplicar_estilo_grafo(self, estilo, salvar=True):
        """Troca na hora, sem perder nos/edicao/
        relacoes; persiste pra voltar igual."""
        if estilo not in ESTILOS_GRAFO:
            return False
        self.estilo_grafo = estilo
        canvas = getattr(self, "widget_canvas", None)
        if canvas is not None:
            canvas.estilo = estilo
            canvas._intervalo_atual_ms = None
            canvas.aplicar_intervalo_animacao()
            canvas.update()
            canvas.repaint()
        self._atualizar_botoes_estilo()
        if salvar:
            salvar_estilo_grafo(estilo)
        return True

    # --- editor do no --------------------------------------------------
    def _criar_editor(self):
        editor = QWidget()
        editor.setStyleSheet(
            "background-color: #18191d; border: 1px solid #27272a; "
            "border-radius: 10px;")
        lay = QVBoxLayout(editor)
        lay.setContentsMargins(10, 8, 10, 8)
        lay.setSpacing(4)

        linha_nome = QHBoxLayout()
        linha_nome.setSpacing(6)
        linha_nome.addWidget(QLabel("Nome:"))
        self.input_nome_no = QLineEdit()
        self.input_nome_no.setFixedHeight(28)
        self.input_nome_no.setFixedWidth(170)
        self.input_nome_no.setStyleSheet(_ESTILO_INPUT)
        self.input_nome_no.editingFinished.connect(
            self._salvar_editor)
        linha_nome.addWidget(self.input_nome_no)
        linha_nome.addWidget(QLabel("Nota:"))
        self.input_nota_no = QLineEdit()
        self.input_nota_no.setFixedHeight(28)
        self.input_nota_no.setPlaceholderText(
            "nota livre (ex: minha filha)")
        self.input_nota_no.setStyleSheet(_ESTILO_INPUT)
        self.input_nota_no.editingFinished.connect(
            self._salvar_editor)
        linha_nome.addWidget(self.input_nota_no, stretch=1)
        self.btn_salvar_no = QPushButton("Salvar")
        self.btn_salvar_no.setFixedHeight(28)
        self.btn_salvar_no.setCursor(Qt.PointingHandCursor)
        self.btn_salvar_no.setStyleSheet(_ESTILO_BOTAO_ATIVO)
        self.btn_salvar_no.clicked.connect(self._salvar_editor)
        linha_nome.addWidget(self.btn_salvar_no)
        lay.addLayout(linha_nome)

        linha_tipo = QHBoxLayout()
        linha_tipo.setSpacing(6)
        linha_tipo.addWidget(QLabel("Tipo:"))
        self.botoes_tipo = {}
        for tipo in TIPOS_ENTIDADE:
            b = QPushButton(ROTULOS_TIPO[tipo])
            b.setFixedHeight(28)
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(
                lambda _, t=tipo: self._escolher_tipo(t))
            linha_tipo.addWidget(b)
            self.botoes_tipo[tipo] = b
        linha_tipo.addStretch()
        self.lbl_status_editor = QLabel("")
        self.lbl_status_editor.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        linha_tipo.addWidget(self.lbl_status_editor)
        lay.addLayout(linha_tipo)

        # Relacoes existentes (ate MAX_RELACOES_VISIVEIS linhas;
        # sem rolagem aqui -- a Conversa e a unica que rola).
        self.layout_relacoes = QVBoxLayout()
        self.layout_relacoes.setSpacing(4)
        lay.addLayout(self.layout_relacoes)
        self.lbl_mais_relacoes = QLabel("")
        self.lbl_mais_relacoes.setStyleSheet(
            "color: #71717a; font-size: 11px;")
        lay.addWidget(self.lbl_mais_relacoes)

        linha_add = QHBoxLayout()
        linha_add.setSpacing(6)
        self.input_rel_nome = QLineEdit()
        self.input_rel_nome.setFixedHeight(28)
        self.input_rel_nome.setPlaceholderText(
            "Ligar com (nome do outro nó, ex: Carlos ou núcleo)")
        self.input_rel_nome.setStyleSheet(_ESTILO_INPUT)
        linha_add.addWidget(self.input_rel_nome, stretch=1)
        self.input_rel_rotulo = QLineEdit()
        self.input_rel_rotulo.setFixedHeight(28)
        self.input_rel_rotulo.setFixedWidth(150)
        self.input_rel_rotulo.setPlaceholderText(
            "rótulo (ex: filha de)")
        self.input_rel_rotulo.setStyleSheet(_ESTILO_INPUT)
        self.input_rel_rotulo.returnPressed.connect(
            self._adicionar_relacao_editor)
        linha_add.addWidget(self.input_rel_rotulo)
        self.btn_add_rel = QPushButton("+ Ligar")
        self.btn_add_rel.setFixedHeight(28)
        self.btn_add_rel.setCursor(Qt.PointingHandCursor)
        self.btn_add_rel.setStyleSheet(_ESTILO_BOTAO)
        self.btn_add_rel.clicked.connect(
            self._adicionar_relacao_editor)
        linha_add.addWidget(self.btn_add_rel)
        lay.addLayout(linha_add)

        # Juntar com outro no (v6.7.7): duplicado/generico some
        # do grafo na hora e tudo dele (nota, aliases, relacoes)
        # vai pro no que fica -- nome proprio vence generico.
        linha_juntar = QHBoxLayout()
        linha_juntar.setSpacing(6)
        self.input_juntar_nome = QLineEdit()
        self.input_juntar_nome.setFixedHeight(28)
        self.input_juntar_nome.setPlaceholderText(
            "Juntar com outro nó (ex: Yasmin; núcleo só liga)")
        self.input_juntar_nome.setStyleSheet(_ESTILO_INPUT)
        self.input_juntar_nome.returnPressed.connect(
            self._juntar_editor)
        linha_juntar.addWidget(self.input_juntar_nome, stretch=1)
        self.btn_juntar_no = QPushButton("Juntar com outro nó")
        self.btn_juntar_no.setFixedHeight(28)
        self.btn_juntar_no.setCursor(Qt.PointingHandCursor)
        self.btn_juntar_no.setToolTip(
            "Mescla este nó com o outro num nó só: nome próprio "
            "fica, o outro vira apelido e sai do grafo.")
        self.btn_juntar_no.setStyleSheet(_ESTILO_BOTAO)
        self.btn_juntar_no.clicked.connect(self._juntar_editor)
        linha_juntar.addWidget(self.btn_juntar_no)
        # Apagar o no (v6.7.9): mesmo efeito do chat "apagar
        # <nome>", com confirmacao simples antes.
        self.btn_apagar_no = QPushButton("Apagar")
        self.btn_apagar_no.setFixedHeight(28)
        self.btn_apagar_no.setCursor(Qt.PointingHandCursor)
        self.btn_apagar_no.setToolTip(
            "Tira este nó do grafo (fica arquivado no arquivo, "
            "com registro; as relações pra ele são limpas).")
        self.btn_apagar_no.setStyleSheet(
            "background-color: #2a1416; color: #fda4af; "
            "border: 1px solid #4c1d24; border-radius: 6px; "
            "font-size: 12px; padding: 2px 8px;")
        self.btn_apagar_no.clicked.connect(self._apagar_editor)
        linha_juntar.addWidget(self.btn_apagar_no)
        lay.addLayout(linha_juntar)
        return editor

    def _atualizar_botoes_tipo(self):
        for tipo, b in getattr(self, "botoes_tipo", {}).items():
            ativo = tipo == self._tipo_editor
            b.setChecked(ativo)
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO if ativo else _ESTILO_BOTAO)

    def _escolher_tipo(self, tipo):
        self._tipo_editor = tipo
        self._atualizar_botoes_tipo()
        self._salvar_editor()  # salva na hora, sem esperar o Salvar

    def _no_editavel(self):
        no = self.no_selecionado
        if no and no.get("tipo") == "filho" \
                and no.get("lembranca_id"):
            return no
        return None

    def _salvar_editor(self):
        no = self._no_editavel()
        if no is None:
            return
        nome = self.input_nome_no.text().strip()
        nota = self.input_nota_no.text().strip()
        if not nome:
            self.lbl_status_editor.setText("Nome vazio não salva.")
            return
        if eh_nome_generico(nome):
            self.lbl_status_editor.setText(
                "'%s' é relação, não nome — anota na Nota "
                "(ex: minha filha)." % nome)
            return
        if eh_nome_nucleo(nome):
            self.lbl_status_editor.setText(
                "'%s' já é o Núcleo Ultron — pra ligar nele, "
                "usa 'Ligar com: núcleo'." % nome)
            return
        lem = atualizar_entidade(
            no["lembranca_id"], nome=nome, nota=nota,
            tipo_entidade=self._tipo_editor)
        if lem is None:
            self.lbl_status_editor.setText(
                "Não salvei: documento não entra na memória.")
            return
        self.recarregar(selecionar_id=no["lembranca_id"])
        self.lbl_status_editor.setText("Salvo ✓")

    def _juntar_editor(self):
        no = self._no_editavel()
        if no is None:
            return
        outro = self.input_juntar_nome.text().strip()
        if not outro:
            self.lbl_status_editor.setText(
                "Escreve o nome do outro nó pra juntar.")
            return
        # Fundir pede confirmacao (v7.8.9), igual apagar:
        # sem o sim, nada se mexe. Nucleo so liga.
        if eh_nome_nucleo(outro):
            pergunta = ("Ligar '%s' ao Núcleo Ultron? "
                        "O nó continua no grafo."
                        % no.get("texto", ""))
        else:
            pergunta = ("Juntar '%s' com '%s' num nó só? "
                        "Nota, apelidos e relações vão pro "
                        "nó que fica; o outro sai do grafo "
                        "(arquivado, com registro)."
                        % (no.get("texto", ""), outro))
        resposta = QMessageBox.question(
            self, "Juntar nós da memória", pergunta,
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta != QMessageBox.Yes:
            self.lbl_status_editor.setText("Não juntei.")
            return
        resultado = juntar_entidades(no["lembranca_id"], outro)
        if not resultado.get("ok"):
            self.lbl_status_editor.setText(
                resultado.get("resposta", "Não juntei."))
            return
        self.input_juntar_nome.clear()
        # Grafo redesenha na hora, ja no no que ficou.
        self.recarregar(
            selecionar_id=resultado.get("principal_id"))
        if resultado.get("ligado_nucleo"):
            self.lbl_status_editor.setText(
                "Liguei ao Núcleo Ultron ✓ (o nó continua)")
        else:
            self.lbl_status_editor.setText(
                "Juntei ✓ ficou um nó só: %s"
                % resultado.get("principal", ""))

    def _apagar_editor(self):
        no = self._no_editavel()
        if no is None:
            return
        nome = no.get("texto", "")
        resposta = QMessageBox.question(
            self, "Apagar nó da memória",
            "Apagar '%s' da memória? Ele sai do grafo e as "
            "relações pra ele são limpas (fica arquivado no "
            "arquivo, com registro)." % nome,
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta != QMessageBox.Yes:
            self.lbl_status_editor.setText("Não apaguei.")
            return
        resultado = apagar_lembranca_memoria(no["lembranca_id"])
        if not resultado.get("ok"):
            self.lbl_status_editor.setText(
                resultado.get("resposta", "Não apaguei."))
            return
        # Grafo redesenha na hora, ja sem o no apagado.
        self.recarregar()
        if self.editor is not None:
            self.editor.setVisible(False)
        if self.input_nova_memoria is not None:
            self.input_nova_memoria.setVisible(True)
        self.lbl_detalhe.setText(resultado.get("resposta", ""))
        self.lbl_detalhe.setVisible(True)

    def _adicionar_relacao_editor(self):
        no = self._no_editavel()
        if no is None:
            return
        nome = self.input_rel_nome.text().strip()
        rotulo = self.input_rel_rotulo.text().strip()
        if nome and eh_nome_nucleo(nome) and not rotulo:
            rotulo = "ligado ao"
        if not nome or not rotulo:
            self.lbl_status_editor.setText(
                "Preenche o nome e o rótulo da relação.")
            return
        if eh_nome_generico(nome):
            self.lbl_status_editor.setText(
                "'%s' é relação, não nó — liga com a pessoa "
                "(ex: Carlos) e usa o rótulo 'filha de'." % nome)
            return
        dados = carregar_memoria()
        antes = {l["id"] for l in dados.get("lembrancas", [])}
        rel, efeito = adicionar_relacao(
            dados, no["lembranca_id"], nome, rotulo,
            origem="manual", manual=True)
        if rel is None:
            self.lbl_status_editor.setText(
                "Não liguei: confere nome/rótulo (sem documento).")
            return
        from memoria import salvar_memoria
        salvar_memoria(dados)
        criou = rel["para_id"] not in antes
        self.input_rel_nome.clear()
        self.input_rel_rotulo.clear()
        self.recarregar(selecionar_id=no["lembranca_id"])
        if eh_nome_nucleo(nome):
            self.lbl_status_editor.setText(
                "Liguei ao Núcleo Ultron ✓")
        else:
            self.lbl_status_editor.setText(
                "Liguei ✓%s" % (" (criei o nó %s)" % nome
                                 if criou else ""))

    def _remover_relacao_editor(self, para_id, rotulo):
        no = self._no_editavel()
        if no is None:
            return
        dados = carregar_memoria()
        if remover_relacao(dados, no["lembranca_id"],
                           para_id, rotulo):
            from memoria import salvar_memoria
            salvar_memoria(dados)
        self.recarregar(selecionar_id=no["lembranca_id"])
        # Ninguem desconectado: se era a ponte pro nucleo, a
        # ligacao automatica volta -- avisa em vez de fingir.
        voltou = False
        atual = self._no_editavel()
        if atual is not None:
            voltou = any(
                r.get("status", "ativa") == "ativa"
                and r.get("para_id") == para_id
                and normalizar_texto(r.get("rotulo", ""))
                == normalizar_texto(rotulo)
                for r in (atual.get("relacoes") or []))
        self.lbl_status_editor.setText(
            "Essa é a ponte pro núcleo — religuei pra ninguém "
            "ficar solto ✓" if voltou
            else "Relação removida ✓")

    def _renomear_relacao_editor(self, para_id, rotulo_antigo,
                                 campo):
        no = self._no_editavel()
        if no is None:
            return
        novo = campo.text().strip()
        if not novo or novo == rotulo_antigo:
            return
        dados = carregar_memoria()
        if editar_relacao_rotulo(dados, no["lembranca_id"],
                                 para_id, rotulo_antigo, novo):
            from memoria import salvar_memoria
            salvar_memoria(dados)
            self.recarregar(selecionar_id=no["lembranca_id"])
            self.lbl_status_editor.setText("Rótulo salvo ✓")

    def _organizar(self):
        try:
            relatorio = consolidar_memoria()
        except Exception:
            relatorio = {"arquivadas": 0, "relacoes_dedup": 0}
        self.recarregar()
        if relatorio.get("arquivadas") \
                or relatorio.get("relacoes_dedup") \
                or relatorio.get("religados"):
            texto = ("Memória organizada: %d duplicada(s)/"
                     "genérico(s) agrupado(s) (original "
                     "arquivado, não apagado), %d relação(ões) "
                     "repetida(s) juntada(s), %d nó(s) "
                     "religado(s) ao Núcleo Ultron."
                     % (relatorio["arquivadas"],
                        relatorio["relacoes_dedup"],
                        relatorio.get("religados", 0)))
            if relatorio.get("genericas_pendentes"):
                texto += (" Nó genérico %s ficou separado: "
                          "junta pelo botão 'Juntar com outro "
                          "nó'." % ", ".join(
                              "'%s'" % n for n in relatorio[
                                  "genericas_pendentes"]))
        else:
            texto = ("Memória já tá organizada, Senhor — "
                     "nenhuma duplicada pra agrupar e todo "
                     "mundo ligado ao Núcleo Ultron.")
        self.lbl_detalhe.setText(texto)
        self.lbl_detalhe.setVisible(True)
        if self.editor is not None:
            self.editor.setVisible(False)
        if self.input_nova_memoria is not None:
            self.input_nova_memoria.setVisible(True)

    def _preencher_editor(self, no):
        self.input_nome_no.setText(no.get("texto", ""))
        self.input_nota_no.setText(no.get("nota", ""))
        if not no.get("nota") and no.get("detalhe") \
                and no["detalhe"] != no.get("texto"):
            self.input_nota_no.setPlaceholderText(
                "nota livre (detalhe atual: %s)"
                % str(no["detalhe"])[:48])
        self._tipo_editor = no.get("tipo_entidade") or "fato"
        self._atualizar_botoes_tipo()
        self.lbl_status_editor.setText("")
        # Limpa as linhas de relacao antigas.
        while self.layout_relacoes.count():
            item = self.layout_relacoes.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                sub = item.layout()
                while sub.count():
                    sub_item = sub.takeAt(0)
                    if sub_item.widget():
                        sub_item.widget().deleteLater()
        relacoes = [r for r in (no.get("relacoes") or [])
                    if r.get("status", "ativa") == "ativa"]
        for rel in relacoes[:MAX_RELACOES_VISIVEIS]:
            linha = QHBoxLayout()
            linha.setSpacing(6)
            linha.addWidget(QLabel("—"))
            campo = QLineEdit(rel.get("rotulo", ""))
            campo.setFixedHeight(28)
            campo.setFixedWidth(140)
            campo.setStyleSheet(_ESTILO_INPUT)
            campo.editingFinished.connect(
                lambda pid=rel.get("para_id"),
                antigo=rel.get("rotulo", ""), c=campo:
                self._renomear_relacao_editor(pid, antigo, c))
            linha.addWidget(campo)
            linha.addWidget(QLabel(
                "→ %s" % rel.get("para_nome", "")))
            linha.addStretch()
            btn = QPushButton("✕")
            btn.setFixedHeight(28)
            btn.setFixedWidth(34)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(_ESTILO_BOTAO)
            btn.setToolTip("Remover esta relação")
            btn.clicked.connect(
                lambda _, pid=rel.get("para_id"),
                rot=rel.get("rotulo", ""):
                self._remover_relacao_editor(pid, rot))
            linha.addWidget(btn)
            self.layout_relacoes.addLayout(linha)
        resto = len(relacoes) - MAX_RELACOES_VISIVEIS
        self.lbl_mais_relacoes.setText(
            "+ %d relação(ões) — clica no outro nó pra ver o "
            "resto." % resto if resto > 0 else "")
        self.lbl_mais_relacoes.setVisible(resto > 0)

    # --- carregamento --------------------------------------------------
    def recarregar(self, selecionar_id=None):
        """Recarrega os nos do JSON (chat aprendeu algo, editor
        salvou...) preservando a selecao pelo id da lembranca."""
        if selecionar_id is None and self.no_selecionado:
            selecionar_id = self.no_selecionado.get("lembranca_id")
        self._carregar_nos_memoria()
        alvo = None
        for no in self.nos:
            if selecionar_id and no.get("lembranca_id") == selecionar_id:
                alvo = no
                break
        if alvo is None and selecionar_id:
            # O no selecionado foi juntado em outro: seleciona
            # o principal (fundida_em), nao perde o Carlos.
            try:
                dados = carregar_memoria()
                for lem in dados.get("lembrancas", []):
                    if lem.get("id") == selecionar_id \
                            and lem.get("fundida_em"):
                        for no in self.nos:
                            if no.get("lembranca_id") == \
                                    lem["fundida_em"]:
                                alvo = no
                                break
            except Exception:
                pass
        self.selecionar_no(alvo)
        # Redesenha NA HORA (v6.7.7): layout recalculado com o
        # tamanho atual + repaint, sem sair e voltar da tela.
        self._recalcular_layout()
        self.widget_canvas.update()
        self.widget_canvas.repaint()

    def _carregar_nos_memoria(self):
        dados = carregar_memoria()
        lembrancas = [l for l in dados.get("lembrancas", [])
                      if isinstance(l, dict)
                      and l.get("status", "ativa") == "ativa"]

        # v6.7.10: o centro e a entidade real Núcleo Ultron
        # da memoria (achavel por 'nucleo'/'ultron'), desenhado
        # no meio -- nao duplica como filho orbitando.
        nucleo_lem = next(
            (l for l in lembrancas if eh_entidade_nucleo(l)),
            None)
        # v7.6.6: nucleo = Carlos, sempre no CENTRO;
        # nos orbitam ao redor. O no Carlos da
        # memoria funde visualmente no centro (sem
        # duplicar orbitando) e relacoes pra ele
        # reapontam pro centro.
        carlos_lem = next(
            (l for l in lembrancas
             if l.get("dono") or str(
                 l.get("titulo", "")).strip().lower()
             == "carlos"), None)
        self.nos = [
            {"id": 0, "texto": "Carlos",
             "lembranca_id": (nucleo_lem or {}).get("id"),
             "detalhe": "Você, Senhor — centro da "
                        "memória do Ultron.",
             "categoria": "Núcleo", "cor": QColor(COR_NUCLEO),
             "tipo": "core", "tipo_entidade": "fato",
             "nota": str((nucleo_lem or {}).get("nota", "")),
             "aliases": list((nucleo_lem or {}).get(
                 "aliases") or ["núcleo", "ultron"])
             + ["Carlos", "núcleo", "ultron"],
             "relacoes": list((nucleo_lem or {}).get(
                 "relacoes") or []),
             "angulo": 0.0, "raio_orbital": 0, "velocidade": 0.0,
             "fase": 0.0, "x": 0, "y": 0, "dx": 0, "dy": 0}
        ]
        self.conexoes = []
        indice_por_lembranca = {}
        if nucleo_lem is not None:
            indice_por_lembranca[nucleo_lem.get("id")] = 0
        if carlos_lem is not None:
            indice_por_lembranca[carlos_lem.get("id")] = 0
        filhos_lem = [l for l in lembrancas
                      if not eh_entidade_nucleo(l)
                      and l is not carlos_lem]
        for idx, lem in enumerate(filhos_lem):
            no_id = idx + 1
            indice_por_lembranca[lem.get("id")] = no_id
            self.nos.append({
                "id": no_id,
                "lembranca_id": lem.get("id"),
                "texto": str(lem.get("titulo", "")),
                "detalhe": str(lem.get("detalhe", "")),
                "nota": str(lem.get("nota", "")),
                "aliases": list(lem.get("aliases") or []),
                "relacoes": list(lem.get("relacoes") or []),
                "manual": bool(lem.get("manual")),
                "ultimo_acesso": str(
                    lem.get("ultimo_acesso") or ""),
                "atualizado_em": str(
                    lem.get("atualizado_em") or ""),
                "conferencia": str(
                    lem.get("conferencia") or ""),
                "importancia": int(
                    lem.get("importancia") or 5),
                "categoria": str(lem.get("categoria",
                                         "Outras coisas")),
                "tipo_entidade": lem.get("tipo_entidade", "fato"),
                "cor": _cor_do_no(lem),
                "tipo": "filho",
                "angulo": 0.0, "raio_orbital": 120,
                "velocidade": _velocidade_para_raio(120),
                "fase": float(idx) * 2.399,
                "x": 0, "y": 0, "dx": 0, "dy": 0,
            })
        # Relacoes nomeadas: linha com rotulo e cor por tipo.
        com_relacao = set()
        for lem in lembrancas:
            de = indice_por_lembranca.get(lem.get("id"))
            for rel in lem.get("relacoes") or []:
                if rel.get("status", "ativa") != "ativa":
                    continue
                para = indice_por_lembranca.get(rel.get("para_id"))
                if de is None or para is None or de == para:
                    continue
                self.conexoes.append({
                    "de": de, "para": para,
                    "rotulo": str(rel.get("rotulo", "")),
                    "manual": bool(rel.get("manual")),
                })
                com_relacao.add(de)
                com_relacao.add(para)
        # Rede de seguranca visual: no sem linha desenhada
        # (relacao pra arquivado etc.) liga no nucleo. Na
        # memoria a religacao de verdade ja aconteceu.
        for no in self.nos[1:]:
            if no["id"] not in com_relacao:
                self.conexoes.append((0, no["id"]))

        self._carregar_nos_conferencia()
        self._carregar_nos_vault(dados, len(self.nos))
        self.no_selecionado = None
        self._recalcular_layout()

    def _carregar_nos_conferencia(self):
        # Ciclo de conferencia (v7.8.9): regra da sede
        # total esperando a Muse aparece no grafo com
        # anel tracejado; aprovada/recusada muda de
        # estado. Nao editavel aqui: quem decide e a
        # carta da Muse (APROVO/RECUSO SAB-...).
        rotulos = {"pendente": "conferindo",
                   "aprovada": "aprovada",
                   "recusada": "recusada"}
        for item in nos_conferencia_sabedoria():
            estado = str(item.get("status") or "pendente")
            no_id = len(self.nos)
            assunto = str(item.get("assunto") or "").strip()
            regra = str(item.get("regra") or "").strip()
            codigo = str(item.get("id") or "")
            detalhe = regra
            if estado == "pendente":
                detalhe += ("\nConferindo: ainda não vale. "
                            "Só vale se a Muse aprovar no "
                            "correio (APROVO %s)." % codigo)
            elif estado == "aprovada":
                detalhe += ("\nAprovada pela Muse no "
                            "correio: já vale.")
            else:
                detalhe += ("\nRecusada pela Muse no "
                            "correio: não vale.")
            self.nos.append({
                "id": no_id, "lembranca_id": None,
                "texto": assunto or codigo or "Conferência",
                "detalhe": detalhe, "nota": "",
                "aliases": [codigo, "conferencia",
                            "conferência"],
                "relacoes": [], "categoria": "Conferência",
                "tipo_entidade": "fato",
                "cor": QColor("#facc15"),
                "tipo": "conferencia",
                "conferencia": estado,
                "codigo_conferencia": codigo,
                "ultimo_acesso": str(
                    item.get("criado_em") or ""),
                "atualizado_em": str(
                    item.get("criado_em") or ""),
                "importancia": 8,
                "angulo": 0.0, "raio_orbital": 120,
                "velocidade": _velocidade_para_raio(120),
                "fase": float(no_id) * 2.399,
                "x": 0, "y": 0, "dx": 0, "dy": 0,
            })
            self.conexoes.append({
                "de": no_id, "para": 0,
                "rotulo": rotulos.get(estado, "conferindo"),
                "manual": False})

    def _carregar_nos_vault(self, dados, proximo_id):
        caminho_vault = dados.get("vault_obsidian", "") or ""
        if not caminho_vault:
            return
        try:
            import importlib
            modulo = importlib.import_module("obsidian_vault")
            ler_vault = getattr(modulo, "ler_vault", None)
            if not callable(ler_vault):
                return
            resultado = ler_vault(caminho_vault)
            if isinstance(resultado, tuple) and len(resultado) == 2:
                notas, conexoes_vault = resultado
            elif isinstance(resultado, list):
                notas, conexoes_vault = resultado, []
            else:
                return
            notas = notas or []
            conexoes_vault = conexoes_vault or []
        except Exception:
            return
        ids_por_titulo = {}
        for nota in notas:
            if isinstance(nota, dict):
                titulo = str(nota.get("titulo", nota.get("nome", "")))
                detalhe = str(nota.get("detalhe",
                                       nota.get("conteudo", "")))
            else:
                titulo, detalhe = str(nota), ""
            if not titulo:
                continue
            self.nos.append({
                "id": proximo_id, "texto": titulo,
                "detalhe": detalhe, "nota": "", "aliases": [],
                "relacoes": [], "categoria": "Vault",
                "tipo_entidade": "fato",
                "cor": QColor(COR_VAULT), "tipo": "vault",
                "angulo": 0.0, "raio_orbital": 120,
                "velocidade": _velocidade_para_raio(120),
                "fase": float(proximo_id) * 2.399,
                "x": 0, "y": 0, "dx": 0, "dy": 0,
            })
            self.conexoes.append((0, proximo_id))
            ids_por_titulo[titulo] = proximo_id
            proximo_id += 1
        for origem, destino in conexoes_vault:
            id_origem = ids_por_titulo.get(str(origem))
            id_destino = ids_por_titulo.get(str(destino))
            if id_origem is not None and id_destino is not None \
                    and id_origem != id_destino:
                par = (id_origem, id_destino)
                if par not in self.conexoes \
                        and (id_destino, id_origem) not in self.conexoes:
                    self.conexoes.append(par)

    # --- layout em orbita (espiral galactica) ---------------------------
    def _recalcular_layout(self):
        canvas = getattr(self, "widget_canvas", None)
        if canvas is None:
            return
        largura = int(canvas.width())
        altura = int(canvas.height())
        if largura < 60 or altura < 60 or not self.nos:
            return
        cx, cy = largura // 2, altura // 2
        filhos = [n for n in self.nos if n.get("tipo") != "core"]
        # Grupo conectado junto na orbita (familia perto do
        # Carlos, Senhor perto do nucleo): ordem BFS a partir
        # do centro pelas conexoes desenhadas.
        vizinhos = {}
        for conexao in self.conexoes:
            if isinstance(conexao, dict):
                de, para = conexao.get("de"), conexao.get("para")
            else:
                de, para = conexao
            vizinhos.setdefault(de, []).append(para)
            vizinhos.setdefault(para, []).append(de)
        ordem, fila, vistos = [], [0], {0}
        while fila:
            atual = fila.pop(0)
            for vizinho in vizinhos.get(atual, []):
                if vizinho not in vistos:
                    vistos.add(vizinho)
                    ordem.append(vizinho)
                    fila.append(vizinho)
        posicao = {no_id: i for i, no_id in enumerate(ordem)}
        filhos.sort(key=lambda n: posicao.get(n["id"], 9999))
        n_filhos = len(filhos)
        # Aneis elipticos (v6.8.9): usa a largura toda do
        # canvas (rotulo cabe dos lados) e espalha os nos
        # por aneis com capacidade proporcional ao tamanho
        # do anel -- nada de embolar os primeiros BFS no
        # centro como na espiral linear antiga.
        rx_max = max(60, largura // 2 - 78)
        ry_max = max(44, altura // 2 - 30)
        if n_filhos <= 6:
            escalas = [0.78]
        elif n_filhos <= 12:
            escalas = [0.55, 0.92]
        elif n_filhos <= 24:
            escalas = [0.48, 0.74, 1.0]
        else:
            escalas = [0.40, 0.62, 0.83, 1.0]
        soma = sum(escalas)
        capacidades = []
        restos = []
        for esc in escalas:
            bruto = n_filhos * esc / soma
            capacidades.append(int(bruto))
            restos.append(bruto - int(bruto))
        faltam = n_filhos - sum(capacidades)
        for idx in sorted(range(len(escalas)),
                          key=lambda i: -restos[i]):
            if faltam <= 0:
                break
            capacidades[idx] += 1
            faltam -= 1
        nucleo = self.nos[0]
        nucleo["x"], nucleo["y"] = cx, cy
        nucleo["angulo"] = 0.0
        nucleo["raio_orbital"] = 0
        nucleo["raio_x"], nucleo["raio_y"] = 0, 0
        nucleo["dx"], nucleo["dy"] = 0, 0
        tempo = int(canvas._tempo) if hasattr(canvas, "_tempo") else 0
        aspecto = rx_max / float(ry_max)
        pos = 0
        for anel, esc in enumerate(escalas):
            quantos = capacidades[anel]
            if quantos <= 0:
                continue
            raio_x = int(rx_max * esc)
            raio_y = int(ry_max * esc)
            # Escalonamento entre aneis: no de fora nao fica
            # alinhado com o de dentro no mesmo angulo.
            desloca = anel * 0.85
            for k in range(quantos):
                if pos >= n_filhos:
                    break
                no = filhos[pos]
                angulo = -math.pi / 2 + desloca \
                    + (2 * math.pi * k) / max(quantos, 1)
                no["angulo"] = float(angulo)
                no["raio_x"] = int(raio_x)
                no["raio_y"] = int(raio_y)
                no["raio_orbital"] = int(raio_y)
                no["aspecto_x"] = float(aspecto)
                # Mesma velocidade no anel inteiro: o
                # espacamento angular se mantem girando.
                no["velocidade"] = float(
                    _velocidade_para_raio(raio_y))
                no["fase"] = float(pos) * 2.399
                no["dx"], no["dy"] = 0, 0
                no["x"], no["y"] = _posicao_orbital(
                    no, cx, cy, tempo)
                pos += 1
        canvas.update()

    # --- busca / selecao -------------------------------------------------
    def filtrar_busca(self, texto):
        self.termo_busca = normalizar_texto(texto)
        self.widget_canvas.update()
        if len(self.termo_busca) < 2:
            return
        # Casou: destaca (os outros apagam) e seleciona o melhor
        # casamento -- o editor abre nele. Sem acento dos dois lados.
        melhor, melhor_pontos = None, -1
        for no in self.nos:
            if not self._visivel(no):
                continue
            # 'nucleo'/'ultron' acham o centro (v6.7.10):
            # texto + aliases, core incluido na busca.
            nomes = [normalizar_texto(no.get("texto", ""))]
            nomes += [normalizar_texto(a) for a in
                      (no.get("aliases") or [])]
            pontos = 0
            for nome in nomes:
                if nome == self.termo_busca:
                    pontos = max(pontos, 3)
                elif nome.startswith(self.termo_busca):
                    pontos = max(pontos, 2)
                elif self.termo_busca in nome:
                    pontos = max(pontos, 1)
            if no.get("tipo") == "core" and pontos:
                pontos += 1  # centro ganha empate pelo nome dele
            if pontos > melhor_pontos:
                melhor, melhor_pontos = no, pontos
        if melhor is not None and melhor is not self.no_selecionado:
            self.selecionar_no(melhor)

    def _visivel(self, no):
        if not self.termo_busca:
            return True
        termo = self.termo_busca
        campos = [no.get("texto", ""), no.get("nota", ""),
                  no.get("detalhe", ""), no.get("categoria", ""),
                  no.get("tipo_entidade", "")]
        campos += list(no.get("aliases") or [])
        campos += [r.get("rotulo", "")
                   for r in (no.get("relacoes") or [])]
        return any(termo in normalizar_texto(c) for c in campos)

    def selecionar_no(self, no):
        self.no_selecionado = no
        editavel = no is not None and no.get("tipo") == "filho" \
            and not self.mini
        if self.editor is not None:
            self.editor.setVisible(bool(editavel))
        if self.input_nova_memoria is not None:
            # Editor aberto rouba a altura do campo de novo no:
            # tudo continua cabendo sem rolagem.
            self.input_nova_memoria.setVisible(not editavel)
        self.lbl_detalhe.setVisible(not editavel)
        if editavel:
            self._preencher_editor(no)
        elif no is None:
            self.lbl_detalhe.setText(
                "Clique num nó pra editar nome, nota, tipo e "
                "relações.")
        else:
            categoria = no.get("categoria", "")
            detalhe = no.get("nota") or no.get("detalhe") \
                or "Sem detalhe."
            aviso = ""
            if no.get("tipo") == "conferencia":
                aviso = ("\n(Conferência da sede total: "
                         "quem aprova é a Muse no "
                         "correio.)")
            elif no.get("tipo") == "vault":
                aviso = "\n(Nó do Obsidian: edita lá no vault.)"
            elif no.get("tipo") == "core":
                aviso = "\n(O núcleo não se edita.)"
            self.lbl_detalhe.setText(
                f"{no['texto']}  •  {categoria}\n{detalhe}{aviso}")
        self.widget_canvas.update()

    def salvar_nova_memoria(self):
        if getattr(self, "input_nova_memoria", None) is None:
            return
        texto = self.input_nova_memoria.text().strip()
        if not texto:
            return
        ok = adicionar_lembranca(texto)
        if not ok:
            if eh_nome_generico(texto):
                self.input_nova_memoria.setPlaceholderText(
                    "'%s' é relação, não nó — cria com o nome "
                    "da pessoa (ex: Yasmin)." % texto)
            else:
                self.input_nova_memoria.setPlaceholderText(
                    "Por seguranca, nao guardo documento "
                    "(CPF etc). Tente sem o numero.")
            self.input_nova_memoria.clear()
            return
        self.input_nova_memoria.clear()
        # Recarrega e ja abre o editor no no criado/achado.
        dados = carregar_memoria()
        alvo_id = None
        for lem in dados.get("lembrancas", []):
            if eh_nome_nucleo(texto) \
                    and eh_entidade_nucleo(lem):
                alvo_id = lem.get("id")
                break
            if normalizar_texto(lem.get("titulo", "")) \
                    == normalizar_texto(texto[:30]) \
                    or normalizar_texto(lem.get("detalhe", "")) \
                    == normalizar_texto(texto):
                alvo_id = lem.get("id")
        self.recarregar(selecionar_id=alvo_id)


class CanvasGrafo(QWidget):
    """Canvas da galaxia: zoom, arrastar, animacao (QTimer de
    50 ms, update() so no canvas) e rotulo das relacoes nomeadas
    desenhado no meio da linha, na cor do tipo do destino."""

    def __init__(self, parent=None, altura_compacta=None):
        super().__init__(parent)
        self.pai = parent
        self.setMouseTracking(True)
        self.zoom = 1.0
        self.estilo = "vortice"
        self.no_arrastando = None
        self.no_hover = None
        self._pos_press = None
        self._arrastou = False
        self._tempo = 0.0
        self._ticks = 0
        self._fase_inicio = time.monotonic()
        self._qualidade_holograma = "cheio"
        if altura_compacta is not None:
            self.setFixedHeight(int(altura_compacta))
        rng = random.Random(SEMENTE_ESTRELAS)
        self._estrelas = []
        for _ in range(NUM_ESTRELAS_FUNDO):
            self._estrelas.append((
                float(rng.random()), float(rng.random()),
                int(rng.choice([1, 1, 1, 2])),
                float(rng.uniform(0.25, 1.0)),
            ))
        self._timer_animacao = QTimer(self)
        self._timer_animacao.timeout.connect(self._tick)
        self._intervalo_atual_ms = None
        self.aplicar_intervalo_animacao()
        # Vigia lento pra despausar quando o folego voltar
        # (com a animacao pausada, o _tick nao roda).
        self._timer_governador = QTimer(self)
        self._timer_governador.timeout.connect(
            self.aplicar_intervalo_animacao)
        self._timer_governador.start(30000)

    def _fase_holograma(self):
        """Fase continua pelo relogio (segundos):
        quadro atrasado compensa, sem salto."""
        return max(0.0, time.monotonic()
                   - float(getattr(
                       self, "_fase_inicio", 0.0)
                       or time.monotonic()))

    def aplicar_intervalo_animacao(self):
        """Segue o governador: vortice 60 fps no
        caprichado, degradando sob pressao; 0 pausa."""
        try:
            governador = _governador_animacao_ms()
            self._qualidade_holograma = \
                qualidade_holograma(governador)
            intervalo = int(intervalo_holograma_ms(
                governador,
                getattr(self, "estilo", "vortice")))
            if intervalo == self._intervalo_atual_ms \
                    and (intervalo <= 0
                         or self._timer_animacao.isActive()
                         or not self.isVisible()):
                return
            self._intervalo_atual_ms = intervalo
            if intervalo <= 0 or not self.isVisible():
                # Oculta: sem animacao/pintura; governador
                # recheca em 2 s pra religar ao abrir
                # (corrida show/tick nao mata a galaxia).
                self._timer_animacao.stop()
                self._timer_governador.start(2000)
            else:
                self._timer_animacao.start(int(intervalo))
                self._timer_governador.start(30000)
        except Exception:
            pass

    # --- orbita ----------------------------------------------------------
    def _garantir_orbita(self, no, cx, cy):
        if "raio_orbital" in no and "angulo" in no \
                and "velocidade" in no:
            return
        wx = int(no.get("x", cx)) + int(no.get("dx", 0))
        wy = int(no.get("y", cy)) + int(no.get("dy", 0))
        dx, dy = wx - cx, wy - cy
        raio = int(max(40, min(math.hypot(dx, dy), 400)))
        no["raio_orbital"] = raio
        no.setdefault("raio_x", raio)
        no.setdefault("raio_y", raio)
        no["angulo"] = float(math.atan2(dy, dx))
        no["velocidade"] = float(_velocidade_para_raio(raio))
        no["fase"] = float(no.get("id", 0)) * 2.399
        no["dx"] = int(no.get("dx", 0))
        no["dy"] = int(no.get("dy", 0))

    def showEvent(self, event):
        # Volta a animar so com a tela aberta.
        try:
            super().showEvent(event)
        except Exception:
            pass
        self._intervalo_atual_ms = None
        QTimer.singleShot(0, self.aplicar_intervalo_animacao)
        self.update()

    def hideEvent(self, event):
        # Aba fechada/stand-by: galaxia pausa, olhos
        # seguem ligados (degrada efeito, nunca olho).
        try:
            self._timer_animacao.stop()
        except Exception:
            pass
        try:
            super().hideEvent(event)
        except Exception:
            pass

    def _tick(self):
        try:
            if not self.isVisible():
                self._timer_animacao.stop()
                return
            self._ticks = int(getattr(
                self, "_ticks", 0)) + 1
            # Tempo virtual em ticks de 50 ms: a 60 fps
            # avanca 0,32 por quadro — orbita/pulso na
            # mesma velocidade de sempre, so mais liso.
            passo_tempo = max(0.05, min(2.0, float(
                self._intervalo_atual_ms or 50) / 50.0))
            self._tempo = float(self._tempo) + passo_tempo
            # Reconfere o governador de vez em quando (cache
            # de 30 s por baixo: leitura barata).
            if self._ticks % 100 == 0:
                self.aplicar_intervalo_animacao()
            pai = self.pai
            if pai is None:
                return
            cx, cy = self._centro()
            for no in list(getattr(pai, "nos", []) or []):
                if no.get("tipo") == "core":
                    no["x"], no["y"] = int(cx), int(cy)
                    no["dx"], no["dy"] = 0, 0
                    continue
                if self.no_arrastando is not None \
                        and no is self.no_arrastando:
                    continue
                self._garantir_orbita(no, cx, cy)
                fator = 1.6 if getattr(
                    self, "estilo", "") == "vortice" else 1.0
                no["angulo"] = float(no.get("angulo", 0.0)) \
                    + float(no.get("velocidade", 0.001)) \
                    * fator * passo_tempo
                no["x"], no["y"] = _posicao_orbital(
                    no, cx, cy, self._tempo)
            self.update()
        except Exception:
            pass

    def _recolocar_em_orbita(self, no):
        cx, cy = self._centro()
        wx = int(no.get("x", cx)) + int(no.get("dx", 0))
        wy = int(no.get("y", cy)) + int(no.get("dy", 0))
        dx, dy = wx - cx, wy - cy
        # Volta pra orbita eliptica onde foi solto (v6.8.9):
        # desfaz o aspecto pra achar angulo/raio_y certos.
        aspecto = float(no.get("aspecto_x", 1.0)) or 1.0
        ry_max = max(44, int(self.height()) // 2 - 30)
        raio_y = int(max(36, min(
            math.hypot(dx / aspecto, dy), ry_max)))
        raio = raio_y
        no["raio_orbital"] = raio
        no["raio_y"] = int(raio_y)
        no["raio_x"] = int(raio_y * aspecto)
        no["angulo"] = float(math.atan2(dy, dx / aspecto))
        no["velocidade"] = float(_velocidade_para_raio(raio))
        no["x"], no["y"] = int(wx), int(wy)
        no["dx"], no["dy"] = 0, 0

    # --- coordenadas ------------------------------------------------------
    def _centro(self):
        return int(self.width()) // 2, int(self.height()) // 2

    def _tela(self, no):
        cx, cy = self._centro()
        sx = int(cx + (int(no.get("x", cx))
                       + int(no.get("dx", 0)) - cx) * self.zoom)
        sy = int(cy + (int(no.get("y", cy))
                       + int(no.get("dy", 0)) - cy) * self.zoom)
        # Nenhum no sai da tela (v7.6.6), nem arrastando.
        margem = 22
        sx = max(margem, min(int(self.width()) - margem, sx))
        sy = max(margem, min(int(self.height()) - margem, sy))
        if no.get("tipo") == "core":
            sx, sy = cx, cy
        return sx, sy

    def _raio_tela(self, no):
        raio = RAIO_NUCLEO if no.get("tipo") == "core" else RAIO_NO
        return max(4, int(raio * self.zoom))

    def _no_em(self, pos):
        pai = self.pai
        if pai is None:
            return None
        for no in reversed(list(getattr(pai, "nos", []) or [])):
            sx, sy = self._tela(no)
            raio = self._raio_tela(no) + 4
            if (int(pos.x()) - sx) ** 2 \
                    + (int(pos.y()) - sy) ** 2 <= raio * raio:
                return no
        return None

    def _visivel(self, no):
        visivel = getattr(self.pai, "_visivel", None)
        if callable(visivel):
            try:
                return bool(visivel(no))
            except Exception:
                return True
        return True

    # --- desenho ------------------------------------------------------------
    def paintEvent(self, event):
        try:
            self._desenhar()
        except Exception:
            try:
                painter = QPainter(self)
                painter.fillRect(self.rect(), QColor(COR_FUNDO))
                painter.end()
            except Exception:
                pass

    def _desenhar(self):
        ocultos_galaxia = 0
        estilo = getattr(self, "estilo", "vortice")
        altura = int(self.height())
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        try:
            estilo = getattr(self, "estilo", "vortice")
            largura = int(self.width())
            altura = int(self.height())
            cx, cy = self._centro()
            qualidade_holo = getattr(
                self, "_qualidade_holograma", "cheio")
            leve = qualidade_holo in ("leve", "minimo")
            if estilo == "vortice":
                # Vortice vivo (v7.8.9): fundo profundo
                # verde-azulado, bracos em espiral
                # girando pro nucleo Carlos no centro.
                grad = QRadialGradient(
                    float(cx), float(cy),
                    float(max(largura, altura) * 0.72))
                grad.setColorAt(0.0, QColor("#134e4a"))
                grad.setColorAt(0.4, QColor("#0b2530"))
                grad.setColorAt(1.0, QColor("#030712"))
                painter.fillRect(self.rect(), QBrush(grad))
                if not leve:
                    for nx, ny, nr, cor_neb in (
                            (0.22, 0.28, 0.32, (45, 212, 191)),
                            (0.80, 0.26, 0.28, (168, 85, 247)),
                            (0.72, 0.82, 0.34, (34, 197, 94))):
                        ng = QRadialGradient(
                            float(largura * nx),
                            float(altura * ny),
                            float(max(largura, altura) * nr))
                        ng.setColorAt(0.0, QColor(
                            cor_neb[0], cor_neb[1],
                            cor_neb[2], 64))
                        ng.setColorAt(1.0, QColor(
                            cor_neb[0], cor_neb[1],
                            cor_neb[2], 0))
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(QBrush(ng))
                        painter.drawEllipse(
                            int(largura * nx
                                - max(largura, altura) * nr),
                            int(altura * ny
                                - max(largura, altura) * nr),
                            int(max(largura, altura) * nr * 2),
                            int(max(largura, altura) * nr * 2))
                # 3 bracos do vortice: pontinhos em
                # espiral apertando pro centro, girando.
                # Leve (governador): metade dos pontos.
                rx_max = max(60.0, largura / 2.0 - 26)
                ry_max = max(40.0, altura / 2.0 - 18)
                giro = self._tempo * 0.004
                passo_braco = {
                    "cheio": 2, "medio": 3,
                    "leve": 4, "minimo": 6}.get(
                        qualidade_holo, 2)
                painter.setPen(Qt.NoPen)
                cores_braco = ((94, 234, 212),
                               (134, 239, 172),
                               (196, 181, 253))
                for braco in range(3):
                    base = braco * 2.094 + giro
                    cor_b = cores_braco[braco]
                    for i in range(0, 130, passo_braco):
                        frac = i / 130.0
                        ang = base + frac * 5.2
                        raio_f = 0.04 + 0.96 * frac
                        espalha = math.sin(
                            i * 12.9898 + braco) * 0.04
                        x = cx + rx_max * raio_f * math.cos(
                            ang + espalha)
                        y = cy + ry_max * raio_f * math.sin(
                            ang + espalha)
                        tam = 2 + int(3.0 * frac)
                        alfa = int(70 + 170 * (1.0 - frac))
                        painter.setBrush(QBrush(QColor(
                            cor_b[0], cor_b[1], cor_b[2],
                            alfa)))
                        painter.drawEllipse(
                            int(x - tam / 2), int(y - tam / 2),
                            int(tam), int(tam))
                # Holograma fluido (v7.18.6): scanlines
                # finas segmentadas + aneis wireframe +
                # particulas em espiral, ATRAS de tudo
                # que importa (nos/ligacoes/rotulos vem
                # depois, legiveis; clique intacto).
                fase_holo = self._fase_holograma()
                painter.setBrush(QBrush(Qt.NoBrush))
                for (x0, y_linha, x1, alfa, cor_s) in \
                        scanlines_vortice(
                            largura, altura, fase_holo,
                            qualidade_holo):
                    painter.setPen(QPen(QColor(
                        int(cor_s[0]), int(cor_s[1]),
                        int(cor_s[2]), int(alfa)), 1,
                        Qt.SolidLine, Qt.RoundCap))
                    painter.drawLine(
                        int(x0), int(y_linha),
                        int(x1), int(y_linha))
                for (rx_anel, ry_anel, alfa,
                     deslize) in aneis_wireframe(
                         largura, altura, fase_holo,
                         qualidade_holo):
                    caneta_anel = QPen(QColor(
                        94, 234, 212, int(alfa)), 1)
                    caneta_anel.setStyle(Qt.DashLine)
                    caneta_anel.setDashOffset(
                        float(deslize))
                    painter.setPen(caneta_anel)
                    painter.setBrush(QBrush(Qt.NoBrush))
                    painter.drawEllipse(
                        int(cx - rx_anel),
                        int(cy - ry_anel),
                        int(rx_anel * 2),
                        int(ry_anel * 2))
                painter.setPen(Qt.NoPen)
                for (x_p, y_p, raio_p, alfa,
                     cor_p) in particulas_vortice(
                         largura, altura, fase_holo,
                         qualidade_holo):
                    painter.setBrush(QBrush(QColor(
                        int(cor_p[0]), int(cor_p[1]),
                        int(cor_p[2]), int(alfa))))
                    painter.drawEllipse(
                        int(x_p - raio_p),
                        int(y_p - raio_p),
                        int(raio_p * 2),
                        int(raio_p * 2))
            elif estilo == "galaxia":
                # Ceu profundo radial (v7.7.3): centro
                # azulado onde mora o nucleo, borda quase
                # preta. Inconfundivel com a Rede.
                grad = QRadialGradient(
                    float(cx), float(cy),
                    float(max(largura, altura) * 0.72))
                grad.setColorAt(0.0, QColor("#273d68"))
                grad.setColorAt(0.45, QColor("#111c33"))
                grad.setColorAt(1.0, QColor("#04060b"))
                painter.fillRect(self.rect(), QBrush(grad))
                # Nebulosas suaves (poucas, baratas).
                if not leve:
                    for nx, ny, nr, cor_neb in (
                            (0.24, 0.30, 0.34, (168, 85, 247)),
                            (0.78, 0.24, 0.30, (56, 189, 248)),
                            (0.70, 0.80, 0.36, (236, 72, 153)),
                            (0.28, 0.82, 0.28, (34, 197, 94))):
                        ng = QRadialGradient(
                            float(largura * nx),
                            float(altura * ny),
                            float(max(largura, altura) * nr))
                        ng.setColorAt(0.0, QColor(
                            cor_neb[0], cor_neb[1],
                            cor_neb[2], 72))
                        ng.setColorAt(1.0, QColor(
                            cor_neb[0], cor_neb[1],
                            cor_neb[2], 0))
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(QBrush(ng))
                        painter.drawEllipse(
                            int(largura * nx
                                - max(largura, altura) * nr),
                            int(altura * ny
                                - max(largura, altura) * nr),
                            int(max(largura, altura) * nr * 2),
                            int(max(largura, altura) * nr * 2))
                # Bracos espirais: 2 bracos de pontinhos
                # girando devagar, elipse do canvas.
                # Leve: metade dos pontos.
                rx_max = max(60.0, largura / 2.0 - 26)
                ry_max = max(40.0, altura / 2.0 - 18)
                giro = self._tempo * 0.0016
                passo_braco = 2 if leve else 1
                painter.setPen(Qt.NoPen)
                for braco in (0.0, math.pi):
                    for i in range(0, 110, passo_braco):
                        frac = i / 110.0
                        ang = braco + giro + frac * 4.4
                        raio_f = 0.06 + 0.94 * frac
                        espalha = math.sin(i * 12.9898) * 0.05
                        x = cx + rx_max * raio_f * math.cos(
                            ang + espalha)
                        y = cy + ry_max * raio_f * math.sin(
                            ang + espalha)
                        tam = 2 + int(3.2 * frac)
                        alfa = int(60 + 170 * (1.0 - frac))
                        painter.setBrush(QBrush(QColor(
                            191, 219, 254, alfa)))
                        painter.drawEllipse(
                            int(x - tam / 2), int(y - tam / 2),
                            int(tam), int(tam))
            else:
                fundo = {"rede": "#101014",
                         "cerebro": "#120d16"}.get(estilo)
                painter.fillRect(
                    self.rect(), QColor(fundo))
            if estilo == "vortice":
                estrelas = self._estrelas[::3]
            elif estilo == "galaxia":
                estrelas = (self._estrelas[::2] if leve
                            else self._estrelas)
            else:
                estrelas = []
            cores_estrela = ("#ffffff", "#bfdbfe",
                             "#fde68a", "#fbcfe8")
            for i, (fx, fy, tamanho, brilho) in enumerate(estrelas):
                x = int(fx * largura)
                y = int(fy * altura)
                cintilar = 0.65 + 0.35 * math.sin(
                    self._tempo * 0.05 + i * 1.7)
                painter.setOpacity(
                    max(0.05, min(1.0, brilho * cintilar)))
                painter.setPen(Qt.NoPen)
                painter.setBrush(QBrush(QColor(
                    cores_estrela[i % len(cores_estrela)])))
                tam = int(tamanho) + (1 if brilho > 0.8
                                      else 0)
                painter.drawEllipse(int(x), int(y),
                                    int(tam), int(tam))
                if brilho > 0.88 and not leve:
                    painter.setPen(QPen(QColor(
                        255, 255, 255, 110), 1))
                    painter.drawLine(x - 4, y + 1, x + 5, y + 1)
                    painter.drawLine(x + 1, y - 4, x + 1, y + 5)
            painter.setOpacity(1.0)

            pai = self.pai
            if pai is None:
                return
            nos_todos = list(getattr(pai, "nos", []) or [])
            nos = nos_todos
            nos_por_id = {n["id"]: n for n in nos if "id" in n}
            no_selecionado = getattr(pai, "no_selecionado", None)
            mini = bool(getattr(pai, "mini", False))
            id_sel = (no_selecionado or {}).get("id") \
                if no_selecionado is not None else None
            id_hover = (self.no_hover or {}).get("id") \
                if self.no_hover is not None else None

            # Grau de cada no (prioridade de rotulo, v6.8.9).
            graus = {}
            for conexao in list(getattr(pai, "conexoes", []) or []):
                if isinstance(conexao, dict):
                    de, para = conexao.get("de"), conexao.get("para")
                else:
                    de, para = conexao
                graus[de] = graus.get(de, 0) + 1
                graus[para] = graus.get(para, 0) + 1

            # Teto leve (v7.6.6): desenha os mais
            # importantes; o resto conta no canto.
            ocultos_galaxia = 0
            if len(nos) > MAX_NOS_DESENHADOS:
                def _prioridade_no(no):
                    if no.get("tipo") == "core":
                        return (0, 0)
                    if estado_conferencia_no(no) == \
                            "pendente":
                        return (1, 0)
                    imp = int(no.get("importancia") or 5)
                    bonus = 50 if uso_recente_no(no) else 0
                    return (2, -(graus.get(no.get("id"), 0)
                                 * 10 + imp + bonus))
                ordenados = sorted(nos, key=_prioridade_no)
                nos = ordenados[:MAX_NOS_DESENHADOS]
                ocultos_galaxia = len(nos_todos) - len(nos)
                nos_por_id = {n["id"]: n for n in nos
                              if "id" in n}
            # Orbitas elipticas suaves (so Galaxia).
            try:
                if estilo not in ("galaxia", "vortice"):
                    raise RuntimeError("sem orbitas")
                raios = sorted({
                    int(n.get("raio_y") or 0) for n in nos
                    if n.get("tipo") != "core"
                    and int(n.get("raio_y") or 0) > 30})
                passo = max(1, len(raios)
                            // MAX_ORBITAS_DESENHADAS)
                cor_orbita = QColor(94, 234, 212, 130) \
                    if estilo == "vortice" else QColor(
                        147, 197, 253, 82)
                caneta_orbita = QPen(
                    cor_orbita, 2 if estilo == "vortice"
                    else 1)
                caneta_orbita.setStyle(Qt.DashLine)
                if estilo == "vortice":
                    # Anel girando: o tracejado anda.
                    caneta_orbita.setDashOffset(
                        float(-(self._tempo % 40)))
                painter.setPen(caneta_orbita)
                painter.setBrush(QBrush(Qt.NoBrush))
                for ry in raios[::passo][
                        :MAX_ORBITAS_DESENHADAS]:
                    aspecto = 1.35
                    painter.drawEllipse(
                        int(cx - ry * aspecto),
                        int(cy - ry),
                        int(ry * aspecto * 2), int(ry * 2))
            except Exception:
                pass

            # Linhas: relacao nomeada (dict) ganha cor do tipo do
            # destino; o rotulo dela e desenhado DEPOIS dos
            # rotulos dos nos, so se nao bater em nenhum
            # (v6.8.9 -- antes todos os "admira"/"ligado ao"
            # embolavam no centro).
            fonte_rel = QFont("Segoe UI", 10, QFont.Bold)
            metricas_rel = QFontMetrics(fonte_rel)
            rotulos_relacao = []
            for conexao in list(getattr(pai, "conexoes", []) or []):
                if isinstance(conexao, dict):
                    origem_id = conexao.get("de")
                    destino_id = conexao.get("para")
                    rotulo = str(conexao.get("rotulo", ""))
                else:
                    origem_id, destino_id = conexao
                    rotulo = ""
                origem = nos_por_id.get(origem_id)
                destino = nos_por_id.get(destino_id)
                if not origem or not destino:
                    continue
                apagada = not (self._visivel(origem)
                               and self._visivel(destino))
                recente = (uso_recente_no(origem)
                           or uso_recente_no(destino))
                x1, y1 = self._tela(origem)
                x2, y2 = self._tela(destino)
                if rotulo:
                    cor = destino.get("cor") or QColor(COR_PADRAO)
                    pulso_linha = 0.5 + 0.5 * math.sin(
                        self._tempo * 0.15
                        + float(origem_id or 0))
                    if apagada:
                        opacidade_linha = 0.10
                    elif recente and estilo == "vortice":
                        opacidade_linha = 0.55 + 0.4 * pulso_linha
                    elif estilo in ("galaxia", "vortice"):
                        opacidade_linha = 0.42
                    else:
                        opacidade_linha = 0.75
                    painter.setOpacity(opacidade_linha)
                    painter.setPen(QPen(
                        cor, 2 if (recente and estilo
                                   == "vortice") else (
                            1 if estilo in ("galaxia",
                                            "vortice")
                            else 2)))
                    if estilo == "cerebro":
                        # Sinapse curva leve (quadratica).
                        mx = (x1 + x2) / 2.0
                        my = (y1 + y2) / 2.0
                        dx, dy = x2 - x1, y2 - y1
                        curva = QPainterPath(
                            QPointF(float(x1), float(y1)))
                        curva.quadTo(
                            QPointF(mx - dy * 0.18,
                                    my + dx * 0.18),
                            QPointF(float(x2), float(y2)))
                        painter.setBrush(QBrush(Qt.NoBrush))
                        painter.drawPath(curva)
                        # Ponto de sinapse pulsante.
                        pulso = 2 + int(
                            1.5 + 1.5 * math.sin(
                                self._tempo * 0.12
                                + (origem_id or 0)))
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(QBrush(cor))
                        painter.drawEllipse(
                            int(mx - pulso), int(my - pulso),
                            int(pulso * 2), int(pulso * 2))
                    else:
                        painter.drawLine(int(x1), int(y1),
                                         int(x2), int(y2))
                    if (recente and not apagada
                            and estilo == "vortice"):
                        frac_pulso = (self._tempo % 40) / 40.0
                        px = int(x1 + (x2 - x1) * frac_pulso)
                        py = int(y1 + (y2 - y1) * frac_pulso)
                        painter.setOpacity(0.95)
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(QBrush(QColor(
                            255, 255, 255, 230)))
                        painter.drawEllipse(
                            int(px - 3), int(py - 3), 6, 6)
                    if not apagada and not mini:
                        destaque = origem_id in (id_sel, id_hover) \
                            or destino_id in (id_sel, id_hover)
                        # Galaxia limpa (v7.7.3): rotulo de
                        # relacao so no destaque/hover.
                        if estilo not in ("galaxia",
                                          "vortice") \
                                or destaque:
                            rotulos_relacao.append(
                                (0 if destaque else 1,
                                 int((x1 + x2) // 2),
                                 int((y1 + y2) // 2), rotulo,
                                 cor, bool(destaque)))
                else:
                    if apagada:
                        painter.setOpacity(0.08)
                    elif recente and estilo == "vortice":
                        painter.setOpacity(0.85)
                    else:
                        painter.setOpacity(0.45)
                    painter.setPen(QPen(
                        QColor("#5eead4") if (
                            recente and estilo == "vortice")
                        else QColor("#64748b"),
                        2 if (recente and estilo
                              == "vortice") else 1))
                    if estilo == "cerebro":
                        mx = (x1 + x2) / 2.0
                        my = (y1 + y2) / 2.0
                        dx, dy = x2 - x1, y2 - y1
                        curva = QPainterPath(
                            QPointF(float(x1), float(y1)))
                        curva.quadTo(
                            QPointF(mx - dy * 0.18,
                                    my + dx * 0.18),
                            QPointF(float(x2), float(y2)))
                        painter.setBrush(QBrush(Qt.NoBrush))
                        painter.drawPath(curva)
                    else:
                        painter.drawLine(int(x1), int(y1),
                                         int(x2), int(y2))
                    if (recente and not apagada
                            and estilo == "vortice"):
                        frac_pulso = (self._tempo % 40) / 40.0
                        px = int(x1 + (x2 - x1) * frac_pulso)
                        py = int(y1 + (y2 - y1) * frac_pulso)
                        painter.setOpacity(0.95)
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(QBrush(QColor(
                            255, 255, 255, 230)))
                        painter.drawEllipse(
                            int(px - 3), int(py - 3), 6, 6)
            painter.setOpacity(1.0)

            fonte_no = QFont("Segoe UI", 11)
            fonte_nucleo = QFont("Segoe UI", 11, QFont.Bold)
            metricas = QFontMetrics(fonte_no)
            metricas_nucleo = QFontMetrics(fonte_nucleo)
            largura_max_rotulo = 90 if mini else 110

            # 1) Circulos de todos os nos (rotulo depois, com
            # prioridade e anti-sobreposicao).
            candidatos = []
            for no in nos:
                sx, sy = self._tela(no)
                raio = self._raio_tela(no)
                visivel = self._visivel(no)
                painter.setOpacity(0.25 if not visivel else 1.0)
                cor = no.get("cor") or QColor(COR_PADRAO)
                # Brilho/raio por importancia (teto
                # leve): conectado/importante brilha
                # mais, sem custo extra de desenho.
                imp = int(no.get("importancia") or 5)
                grau_no = int(graus.get(no.get("id"), 0))
                escala = 1.0 + min(0.45, max(
                    0.0, (imp - 5) * 0.05
                    + grau_no * 0.03))
                if no.get("tipo") != "core":
                    raio = max(4, int(raio * escala))
                if estilo == "rede":
                    camadas = ()
                elif estilo == "vortice":
                    camadas = ((1.7, 0.13),) if leve else (
                        (2.4, 0.08), (1.6, 0.16))
                elif estilo == "cerebro":
                    camadas = ((1.6, 0.14),)
                elif leve:
                    camadas = ((1.7, 0.13),)
                else:
                    camadas = ((2.6, 0.07), (1.8, 0.13),
                               (1.3, 0.24))
                if estilo == "cerebro" and visivel:
                    # Dendritos curtos deterministicos.
                    painter.setPen(QPen(cor, 1))
                    base = float(no.get("fase") or 0)
                    for k in range(5):
                        ang = base + k * 1.256
                        painter.drawLine(
                            int(sx), int(sy),
                            int(sx + (raio + 7)
                                * math.cos(ang)),
                            int(sy + (raio + 7)
                                * math.sin(ang)))
                for mult, alfa in camadas:
                    r_glow = int(raio * mult)
                    painter.setPen(Qt.NoPen)
                    painter.setBrush(QBrush(QColor(
                        int(cor.red()), int(cor.green()),
                        int(cor.blue()), int(255 * alfa))))
                    painter.drawEllipse(
                        int(sx - r_glow), int(sy - r_glow),
                        int(r_glow * 2), int(r_glow * 2))
                raio_desenho = raio
                if no.get("tipo") == "core":
                    raio_desenho = int(
                        raio + 2 * math.sin(self._tempo * 0.08))
                    if estilo == "vortice":
                        # Nucleo Carlos brilhante no
                        # centro do vortice: halo + 2
                        # arcos girando ao redor.
                        raio_desenho += 7
                        halo = QRadialGradient(
                            float(sx), float(sy),
                            float(raio_desenho * 2.6))
                        halo.setColorAt(0.0, QColor(
                            134, 239, 172, 170))
                        halo.setColorAt(1.0, QColor(
                            45, 212, 191, 0))
                        painter.setPen(Qt.NoPen)
                        painter.setBrush(QBrush(halo))
                        r_halo = int(raio_desenho * 2.6)
                        painter.drawEllipse(
                            int(sx - r_halo),
                            int(sy - r_halo),
                            int(r_halo * 2), int(r_halo * 2))
                        for desloca_arco, cor_arco in (
                                (0, QColor(94, 234, 212, 220)),
                                (180, QColor(134, 239, 172,
                                             200))):
                            painter.setPen(QPen(cor_arco, 3))
                            painter.setBrush(
                                QBrush(Qt.NoBrush))
                            r_arco = int(raio_desenho + 13)
                            inicio = int(
                                (self._tempo * 3
                                 + desloca_arco) % 360) * 16
                            painter.drawArc(
                                int(sx - r_arco),
                                int(sy - r_arco),
                                int(r_arco * 2),
                                int(r_arco * 2),
                                int(inicio), int(110 * 16))
                    if estilo == "galaxia":
                        # Nucleo radiante (v7.7.3): maior,
                        # com anel inclinado tipo galaxia.
                        raio_desenho += 5
                        painter.setPen(QPen(QColor(
                            134, 239, 172, 150), 2))
                        painter.setBrush(QBrush(Qt.NoBrush))
                        painter.drawEllipse(
                            int(sx - raio_desenho - 16),
                            int(sy - (raio_desenho + 16) // 3),
                            int((raio_desenho + 16) * 2),
                            int((raio_desenho + 16) * 2 // 3))
                if estilo in ("galaxia", "vortice") \
                        and no.get("tipo") != "core":
                    # No-estrela: disco menor e quente no
                    # meio do glow, cruz de brilho por
                    # importancia. Rede/Cerebro intactos.
                    raio_desenho = max(
                        4, int(raio_desenho * 0.58))
                    if visivel and (imp >= 7 or grau_no >= 3):
                        alcance = int(raio * 1.7)
                        painter.setPen(QPen(QColor(
                            int(cor.red()), int(cor.green()),
                            int(cor.blue()), 120), 1))
                        painter.drawLine(
                            int(sx - alcance), int(sy),
                            int(sx + alcance), int(sy))
                        painter.drawLine(
                            int(sx), int(sy - alcance),
                            int(sx), int(sy + alcance))
                painter.setPen(QPen(cor, 2))
                painter.setBrush(QBrush(cor))
                painter.drawEllipse(
                    int(sx - raio_desenho), int(sy - raio_desenho),
                    int(raio_desenho * 2), int(raio_desenho * 2))
                r_brilho = max(2, int(raio_desenho / 2.2)) \
                    if estilo in ("galaxia", "vortice") \
                    else max(
                        2, int(raio_desenho / 3))
                painter.setPen(Qt.NoPen)
                painter.setBrush(QBrush(QColor(255, 255, 255, 235)))
                painter.drawEllipse(
                    int(sx - r_brilho), int(sy - r_brilho),
                    int(r_brilho * 2), int(r_brilho * 2))
                selecionado = id_sel is not None \
                    and id_sel == no.get("id")
                if selecionado:
                    painter.setPen(QPen(QColor(COR_NUCLEO), 2))
                    painter.setBrush(QBrush(Qt.NoBrush))
                    painter.drawEllipse(
                        int(sx - raio - 5), int(sy - raio - 5),
                        int((raio + 5) * 2), int((raio + 5) * 2))
                    painter.setPen(QPen(QColor(COR_NUCLEO), 1))
                    painter.drawEllipse(
                        int(sx - raio - 9), int(sy - raio - 9),
                        int((raio + 9) * 2), int((raio + 9) * 2))
                elif id_hover is not None \
                        and id_hover == no.get("id"):
                    painter.setPen(QPen(cor, 1))
                    painter.setBrush(QBrush(Qt.NoBrush))
                    painter.drawEllipse(
                        int(sx - raio - 3), int(sy - raio - 3),
                        int((raio + 3) * 2), int((raio + 3) * 2))
                # Conferencia (v7.8.9): pendente = anel
                # amarelo tracejado pulsando; aprovada =
                # verde com check; recusada = vermelho.
                conf = estado_conferencia_no(no)
                if conf and visivel:
                    if conf == "pendente":
                        r_conf = int(raio + 7 + 2 * math.sin(
                            self._tempo * 0.18))
                        caneta_conf = QPen(
                            QColor("#facc15"), 2)
                        caneta_conf.setStyle(Qt.DashLine)
                        caneta_conf.setDashOffset(
                            float(-(self._tempo % 24)))
                    elif conf == "aprovada":
                        r_conf = int(raio + 6)
                        caneta_conf = QPen(
                            QColor("#22c55e"), 2)
                    else:
                        r_conf = int(raio + 6)
                        caneta_conf = QPen(
                            QColor("#f87171"), 2)
                        caneta_conf.setStyle(Qt.DashLine)
                    painter.setOpacity(1.0)
                    painter.setPen(caneta_conf)
                    painter.setBrush(QBrush(Qt.NoBrush))
                    painter.drawEllipse(
                        int(sx - r_conf), int(sy - r_conf),
                        int(r_conf * 2), int(r_conf * 2))
                    if conf == "aprovada":
                        painter.setFont(QFont(
                            "Segoe UI", 10, QFont.Bold))
                        painter.setPen(QPen(QColor("#22c55e")))
                        painter.drawText(
                            int(sx + raio - 2),
                            int(sy - raio - 12), 16, 14,
                            int(Qt.AlignCenter), "✓")
                    elif conf == "recusada":
                        painter.setPen(QPen(
                            QColor("#f87171"), 2))
                        painter.drawLine(
                            int(sx - 4), int(sy - 4),
                            int(sx + 4), int(sy + 4))
                        painter.drawLine(
                            int(sx + 4), int(sy - 4),
                            int(sx - 4), int(sy + 4))
                elif (estilo == "vortice" and visivel
                        and no.get("tipo") != "core"
                        and uso_recente_no(no)):
                    r_uso = int(raio + 5 + 2 * math.sin(
                        self._tempo * 0.15
                        + float(no.get("fase") or 0)))
                    painter.setPen(QPen(QColor(
                        94, 234, 212, 170), 1))
                    painter.setBrush(QBrush(Qt.NoBrush))
                    painter.drawEllipse(
                        int(sx - r_uso), int(sy - r_uso),
                        int(r_uso * 2), int(r_uso * 2))
                eh_core = no.get("tipo") == "core"
                metricas_no = (metricas_nucleo if eh_core
                               else metricas)
                if eh_core:
                    # Nome do centro INTEIRO, sem corte.
                    rotulo = str(no.get("texto", ""))
                else:
                    rotulo = metricas_no.elidedText(
                        str(no.get("texto", "")), Qt.ElideRight,
                        largura_max_rotulo)
                largura_rotulo = int(
                    metricas_no.horizontalAdvance(rotulo))
                altura_texto = 18 if eh_core else 16
                # Prioridade: nucleo > selecionado > hover >
                # casou na busca > mais conectado.
                if eh_core:
                    prioridade = 0
                elif selecionado:
                    prioridade = 1
                elif id_hover is not None \
                        and id_hover == no.get("id"):
                    prioridade = 2
                elif getattr(pai, "termo_busca", "") and visivel:
                    prioridade = 3
                else:
                    prioridade = 4
                candidatos.append({
                    "no": no, "sx": int(sx), "sy": int(sy),
                    "raio": int(raio), "rotulo": rotulo,
                    "largura": int(largura_rotulo),
                    "altura": int(altura_texto),
                    "core": bool(eh_core),
                    "visivel": bool(visivel),
                    "prioridade": int(prioridade),
                    "grau": int(graus.get(no.get("id"), 0)),
                })
            painter.setOpacity(1.0)

            # 2) Rotulos dos nos sem sobreposicao (v6.8.9).
            def _bate(ret, ocupados):
                x, y, w, h = ret
                for (ox, oy, ow, oh) in ocupados:
                    if x < ox + ow + 6 and ox < x + w + 6 \
                            and y < oy + oh + 4 \
                            and oy < y + h + 4:
                        return True
                return False

            ocupados = []
            # v7.12.1: legenda do vortice reserva o
            # canto — rotulo nao nasce embaixo dela.
            if estilo == "vortice" and not mini \
                    and largura >= 420 and altura >= 240:
                ocupados.append(
                    (8, int(altura - 112), 470, 104))
            desenhados = 0
            ocultos = 0
            candidatos.sort(key=lambda c: (
                c["prioridade"], -c["grau"],
                int(c["no"].get("raio_orbital", 0))))
            for cand in candidatos:
                # Fora da busca: sem rotulo (so o circulo
                # apagado), a nao ser selecionado/hover/core.
                if not cand["visivel"] \
                        and cand["prioridade"] > 2:
                    ocultos += 1
                    continue
                sx, sy = cand["sx"], cand["sy"]
                raio = cand["raio"]
                lw, lh = cand["largura"], cand["altura"]
                ly = int(max(2, min(sy - lh // 2,
                                    altura - lh - 2)))
                # v7.12.1: 4 posicoes tentadas (fora,
                # dentro, embaixo, em cima) antes de
                # ocultar — rotulo legivel sem bater.
                lx_dir = int(sx + raio + 7)
                lx_esq = int(sx - raio - 7 - lw)
                lx_meio = int(sx - lw // 2)
                ly_baixo = int(sy + raio + 5)
                ly_cima = int(sy - raio - 5 - lh)
                lados_xy = (
                    [(lx_dir, ly), (lx_esq, ly),
                     (lx_meio, ly_baixo),
                     (lx_meio, ly_cima)]
                    if sx >= cx else
                    [(lx_esq, ly), (lx_dir, ly),
                     (lx_meio, ly_baixo),
                     (lx_meio, ly_cima)])
                escolhido = None
                for lx, ly_t in lados_xy:
                    lx = int(max(4, min(lx, largura - lw - 6)))
                    ly_t = int(max(2, min(
                        ly_t, altura - lh - 2)))
                    ret = (int(lx - 4), int(ly_t - 1),
                           int(lw + 10), int(lh + 2))
                    if not _bate(ret, ocupados):
                        escolhido = (lx, ly_t, ret)
                        break
                obrigatorio = cand["prioridade"] <= 2
                if escolhido is None and not obrigatorio:
                    ocultos += 1
                    continue
                if escolhido is None:
                    lx = int(max(4, min(lados_xy[0][0],
                                        largura - lw - 6)))
                    ret = (int(lx - 4), int(ly - 1),
                           int(lw + 10), int(lh + 2))
                    escolhido = (lx, ly, ret)
                lx, ly, ret = escolhido
                ocupados.append(ret)
                desenhados += 1
                # Rotulo legivel sobre o holograma:
                # fundo quase opaco + fio de luz.
                painter.setPen(QPen(QColor(
                    94, 234, 212, 72), 1))
                painter.setBrush(QBrush(QColor(5, 10, 16, 234)))
                painter.drawRoundedRect(
                    int(ret[0]), int(ret[1]), int(ret[2]),
                    int(ret[3]), 5, 5)
                painter.setFont(
                    fonte_nucleo if cand["core"] else fonte_no)
                painter.setPen(QPen(QColor("#f4f4f5")))
                painter.drawText(
                    int(lx), int(ly), int(lw + 4), int(lh),
                    int(Qt.AlignLeft | Qt.AlignVCenter),
                    cand["rotulo"])

            # 3) Rotulos de relacao: so onde couber sem bater
            # em rotulo de no/outra relacao; perto do centro
            # so se a ponta esta selecionada/em hover.
            rotulos_relacao.sort(key=lambda r: r[0])
            for _prio, mx, my, rotulo, cor, destaque \
                    in rotulos_relacao:
                if not destaque and math.hypot(
                        mx - cx, my - cy) < 58:
                    ocultos += 1
                    continue
                texto = metricas_rel.elidedText(
                    rotulo, Qt.ElideRight, 110)
                largura_texto = int(
                    metricas_rel.horizontalAdvance(texto))
                mx = int(max(largura_texto // 2 + 6,
                             min(mx, largura
                                 - largura_texto // 2 - 6)))
                my = int(max(12, min(my, altura - 12)))
                ret = (int(mx - largura_texto // 2 - 4),
                       int(my - 9), int(largura_texto + 8),
                       int(18))
                if _bate(ret, ocupados) and not destaque:
                    ocultos += 1
                    continue
                ocupados.append(ret)
                desenhados += 1
                painter.setPen(Qt.NoPen)
                painter.setBrush(QBrush(QColor(11, 14, 20, 210)))
                painter.drawRoundedRect(
                    int(ret[0]), int(ret[1]), int(ret[2]),
                    int(ret[3]), 4, 4)
                painter.setFont(fonte_rel)
                painter.setPen(QPen(cor))
                painter.drawText(
                    int(mx - largura_texto // 2), int(my - 9),
                    int(largura_texto + 2), int(18),
                    int(Qt.AlignCenter | Qt.AlignVCenter), texto)
            # Legenda do vortice (v7.8.9): explica cores
            # e estados na propria tela. So tela cheia
            # com espaco; mini nao polui.
            if estilo == "vortice" and not mini \
                    and largura >= 420 and altura >= 240:
                fonte_leg = QFont("Segoe UI", 10)
                met_leg = QFontMetrics(fonte_leg)
                larg_leg = max(
                    int(met_leg.horizontalAdvance(linha))
                    for linha in LEGENDA_VORTICE) + 20
                alt_leg = int(len(LEGENDA_VORTICE) * 16 + 14)
                x_leg = 10
                y_leg = int(altura - alt_leg - 10)
                painter.setOpacity(1.0)
                painter.setPen(QPen(QColor(
                    94, 234, 212, 120), 1))
                painter.setBrush(QBrush(QColor(3, 10, 16, 215)))
                painter.drawRoundedRect(
                    int(x_leg), int(y_leg), int(larg_leg),
                    int(alt_leg), 8, 8)
                painter.setFont(fonte_leg)
                for i_leg, linha_leg in enumerate(
                        LEGENDA_VORTICE):
                    painter.setPen(QPen(QColor(
                        "#a7f3d0" if i_leg == 0
                        else "#d4d4d8")))
                    painter.drawText(
                        int(x_leg + 10),
                        int(y_leg + 8 + i_leg * 16),
                        int(larg_leg - 16), 16,
                        int(Qt.AlignLeft | Qt.AlignVCenter),
                        linha_leg)
                self._legenda_vortice_visivel = True
            else:
                self._legenda_vortice_visivel = False
            # Contadores pro teste/registro (leve, sem custo).
            self._ultimos_rotulos = (int(desenhados),
                                     int(ocultos))
            self._ultimos_retangulos_rotulo = list(ocupados)
            painter.setOpacity(1.0)
        finally:
            if ocultos_galaxia:
                painter.setOpacity(0.9)
                painter.setPen(QPen(QColor("#cbd5e1"), 1))
                painter.setFont(QFont("Segoe UI", 10))
                nome_estilo = ROTULOS_ESTILO.get(
                    estilo, "grafo").lower()
                y_ocultos = int(altura - 10)
                if estilo == "vortice" and getattr(
                        self, "_legenda_vortice_visivel",
                        False):
                    y_ocultos = int(altura - 104)
                painter.drawText(
                    10, int(y_ocultos),
                    "+%d nós fora do desenho no %s "
                    "(busca acha; mais usados primeiro)"
                    % (ocultos_galaxia, nome_estilo))
                painter.setOpacity(1.0)
            painter.end()


    # --- eventos -------------------------------------------------------------
    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.pai is not None \
                and hasattr(self.pai, "_recalcular_layout"):
            self.pai._recalcular_layout()

    def wheelEvent(self, event):
        delta = int(event.angleDelta().y())
        if delta > 0:
            self.zoom = min(ZOOM_MAX, self.zoom * 1.1)
        elif delta < 0:
            self.zoom = max(ZOOM_MIN, self.zoom * 0.9)
        self.update()

    def mousePressEvent(self, event):
        if int(event.button()) != int(Qt.LeftButton):
            return
        self._pos_press = event.pos()
        self._arrastou = False
        self.no_arrastando = self._no_em(event.pos())

    def mouseMoveEvent(self, event):
        pos = event.pos()
        if self.no_arrastando is not None:
            no = self.no_arrastando
            cx, cy = self._centro()
            alvo_x = int(cx + (int(pos.x()) - cx) / self.zoom)
            alvo_y = int(cy + (int(pos.y()) - cy) / self.zoom)
            no["dx"] = int(alvo_x - int(no.get("x", cx)))
            no["dy"] = int(alvo_y - int(no.get("y", cy)))
            if self._pos_press is not None:
                dx = int(pos.x()) - int(self._pos_press.x())
                dy = int(pos.y()) - int(self._pos_press.y())
                if dx * dx + dy * dy > 25:
                    self._arrastou = True
            self.update()
            return
        no = self._no_em(pos)
        if no is not self.no_hover:
            self.no_hover = no
            self.update()
        if no is not None:
            detalhe = no.get("nota") or no.get("detalhe") \
                or "Sem detalhe."
            tipo = ROTULOS_TIPO.get(no.get("tipo_entidade", ""),
                                    no.get("categoria", ""))
            QToolTip.showText(
                event.globalPos(),
                f"{no.get('texto', '')}  •  {tipo}\n{detalhe}",
                self)
        else:
            QToolTip.hideText()

    def mouseReleaseEvent(self, event):
        if int(event.button()) != int(Qt.LeftButton):
            return
        selecionar = getattr(self.pai, "selecionar_no", None)
        if self.no_arrastando is not None:
            if self._arrastou:
                try:
                    self._recolocar_em_orbita(self.no_arrastando)
                except Exception:
                    pass
            elif callable(selecionar):
                selecionar(self.no_arrastando)
        elif not self._arrastou and callable(selecionar):
            selecionar(None)
        self.no_arrastando = None
        self._pos_press = None
        self.update()
