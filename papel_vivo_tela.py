# papel_vivo_tela.py — Ultron v7.6.8 (base v7.6.7)
# v7.6.8 (relato real: 'Papel azul sumiu, botoes
# ficaram'): causa provavel — a VISUAL e janela
# tipo desktop + lower(); o Muffin/Nemo (dono do
# wallpaper/icones) pode rebaixa-la atras do
# wallpaper numa troca de workspace/restart do
# Nemo/tela cheia, enquanto os BOTOES (janela
# normal stays-on-bottom) continuam acima. Ninguem
# vigiava: dessincronizou e ficou. Agora e um
# CONJUNTO so: sobem/descem/pausam/voltam juntos;
# vigia leve (2,5 s) detecta visual/botoes sumidos
# ou geometria trocada (monitor/resolucao) e
# reergue os dois com backoff (max 5 tentativas
# por episodio, sem piscar em loop); se nao
# reerguer, esconde os botoes junto e avisa o
# entalho (Diario/Conversa 1x por episodio) —
# nunca botao orfao flutuando. Recarregar recria
# as duas janelas do zero. Stacking real do
# Cinnamon so o Mint do Senhor confirma.
# v7.6.8 (relato real: botoes do papel apareciam
# na barra de tarefas): as duas janelas ganham
# Qt.Tool + _NET_WM_STATE_SKIP_TASKBAR/PAGER no
# X11 (aplicar_hints_x11, reaplicado ao mostrar/
# reerguer/recarregar) — papel e fundo, nunca
# janela listada nem Alt+Tab. Pilula/painel ja
# eram Qt.Tool frameless (auditado, sem mexer).
# v7.6.7 (pedido do Senhor, imagem estilo JARVIS OS):
# papel de parede VIVO com botoes reais, sem roubar a
# area de trabalho. Duas janelas, de proposito:
# 1) VISUAL (o Ultron no fundo, HUD azul, reator
#    triangular, olhos piscando, paineis com dados
#    reais): tipo desktop no X11
#    (WA_X11NetWmWindowTypeDesktop), sempre atras
#    (WindowStaysOnBottomHint), click-through TOTAL
#    (WindowTransparentForInput) e sem foco. Icones
#    do desktop ficam por cima dela.
# 2) BOTOES REAIS: janela transparente, tambem atras
#    dos programas, com MASCARA DE INPUT so sobre os
#    botoes ativos (setMask/QRegion — no X11 isso vira
#    regiao de input). Fora dos botoes o clique passa
#    pro desktop: arrastar icone e clique direito =
#    menu do Cinnamon, como sempre. Botao desativado/
#    indisponivel some e sai da mascara; nenhum ativo
#    = janela de botoes escondida (passa tudo).
# Limite honesto: quem decide a ordem final das
# janelas e o compositor (Muffin/Cinnamon). O desenho
# acima e o caminho certo no X11, mas so o Mint real
# do Senhor confirma icone/clique direito/botao —
# roteiro no LEIA-ME. Desligar esconde as duas, sem
# residuo. Animacao barata (QPainter, fundo em cache,
# ~10 quadros/s, so o centro repinta; governador e
# painel aberto pausam — olhos sempre primeiro).
# Pagina de config: aba Ultron > segunda pagina
# "Papel vivo" (interruptor, botoes um a um, varredura).
import math
import time

from PyQt5.QtCore import Qt, QTimer, QRect, QPoint
from PyQt5.QtGui import (QColor, QFont, QLinearGradient,
                         QPainter, QPen, QPixmap, QPolygon,
                         QRegion)
from PyQt5.QtWidgets import (QApplication, QGridLayout,
                             QHBoxLayout, QLabel,
                             QPushButton, QVBoxLayout,
                             QWidget)

import papel_vivo

def _tons(cor):
    base = papel_vivo.CORES.get(
        cor, papel_vivo.CORES["azul"])
    return {chave: QColor(valor)
            for chave, valor in base.items()
            if chave != "nome"}


def aplicar_hints_x11(widget):
    """Skip-taskbar/pager no X11/Cinnamon (v7.6.8):
    _NET_WM_STATE com SKIP_TASKBAR + SKIP_PAGER,
    gravado antes do map e reaplicado a cada
    mostrar/reerguer/recarregar. Fora do X11 (ou
    offscreen de teste) e no-op silencioso.
    Devolve True se aplicou."""
    try:
        import ctypes
        import os
        if not os.environ.get("DISPLAY"):
            return False
        wid = int(widget.winId())
        if not wid:
            return False
        x11 = ctypes.CDLL("libX11.so.6")
        x11.XOpenDisplay.restype = ctypes.c_void_p
        display = x11.XOpenDisplay(None)
        if not display:
            return False
        try:
            def _atom(nome):
                return x11.XInternAtom(
                    ctypes.c_void_p(display),
                    nome.encode(), False)
            estado = _atom("_NET_WM_STATE")
            valores = (ctypes.c_ulong * 2)(
                _atom("_NET_WM_STATE_SKIP_TASKBAR"),
                _atom("_NET_WM_STATE_SKIP_PAGER"))
            # XA_ATOM=4, formato 32, PropModeReplace=0
            x11.XChangeProperty(
                ctypes.c_void_p(display),
                ctypes.c_ulong(wid),
                ctypes.c_ulong(estado),
                ctypes.c_ulong(4), 32, 0,
                ctypes.cast(valores,
                            ctypes.POINTER(
                                ctypes.c_ubyte)),
                2)
            x11.XFlush(ctypes.c_void_p(display))
            return True
        finally:
            x11.XCloseDisplay(ctypes.c_void_p(display))
    except Exception:
        return False


def _tela_geometria():
    try:
        tela = QApplication.primaryScreen()
        if tela is not None:
            return tela.geometry()
    except Exception:
        pass
    return QRect(0, 0, 1366, 768)


class PapelVivoVisual(QWidget):
    """O fundo vivo: HUD + reator + olhos + paineis.
    Nunca recebe clique nem foco."""

    def __init__(self, provedor_dados=None):
        super().__init__(None)
        self.provedor_dados = provedor_dados
        self.dados = {}
        self.cor_base = "azul"
        self.cor_efetiva = "azul"
        self._brilho_ate = 0.0
        self._angulo = 0.0
        self._inicio = time.time()
        self._cache = None
        self._cache_tamanho = None
        self.setWindowTitle("DUKA — papel vivo")
        self.setWindowFlags(
            Qt.Tool
            | Qt.FramelessWindowHint
            | Qt.WindowStaysOnBottomHint
            | Qt.WindowTransparentForInput
            | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(
            Qt.WA_X11NetWmWindowTypeDesktop, True)
        self.setAttribute(Qt.WA_ShowWithoutActivating,
                          True)
        self.setAttribute(Qt.WA_X11DoNotAcceptFocus,
                          True)
        self.setFocusPolicy(Qt.NoFocus)
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._timer_dados = QTimer(self)
        self._timer_dados.timeout.connect(
            self.atualizar_dados)
        self._intervalo_ms = 100

    # ---------- geometria / ciclo ----------
    def ajustar_tela(self):
        geo = _tela_geometria()
        if self.geometry() != geo:
            self.setGeometry(geo)
            self._cache = None
        return geo

    def mostrar(self, reerguer=False):
        self.ajustar_tela()
        self.atualizar_dados()
        aplicar_hints_x11(self)
        self.show()
        aplicar_hints_x11(self)
        if not reerguer:
            # Atras de tudo (inclusive icones do
            # desktop): lower() depois do show; o
            # Muffin decide o resto e o teste no
            # Mint real confirma.
            try:
                self.lower()
            except Exception:
                pass
        # Reerguer (v7.6.8): SEM lower() — foi o
        # rebaixamento atras do wallpaper do Nemo
        # que fez o azul sumir com os botoes ficando.
        # Remapeia e repinta inteiro.
        self._cache = None
        self.update()
        self._aplicar_timer()

    def esconder(self):
        self._timer.stop()
        self._timer_dados.stop()
        self.hide()

    def definir_intervalo(self, ms):
        """0 = animacao pausada (governador/painel
        aberto); papel continua visivel, parado."""
        self._intervalo_ms = int(ms or 0)
        self._aplicar_timer()

    def _aplicar_timer(self):
        if not self.isVisible():
            return
        if self._intervalo_ms > 0:
            if (not self._timer.isActive()
                    or self._timer.interval()
                    != self._intervalo_ms):
                self._timer.start(self._intervalo_ms)
        else:
            self._timer.stop()
        if not self._timer_dados.isActive():
            self._timer_dados.start(5000)

    def brilho_nucleo(self):
        # Feedback leve ao passar/clicar no nucleo.
        self._brilho_ate = time.time() + 0.7
        self.update(self._retangulo_centro())

    def definir_cor(self, cor):
        if cor in papel_vivo.CORES:
            self.cor_base = cor
            self._aplicar_cor_efetiva()

    def _aplicar_cor_efetiva(self):
        # Yasmin reconhecida: rosa dela sobrepoe a cor
        # escolhida no papel (sinal dela continua
        # valendo); saiu, volta a escolhida.
        efetiva = "rosa" if (self.dados or {}).get(
            "cor_yasmin") else self.cor_base
        if efetiva != self.cor_efetiva:
            self.cor_efetiva = efetiva
            self._cache = None
            self.update()

    def atualizar_dados(self):
        if callable(self.provedor_dados):
            try:
                dados = self.provedor_dados() or {}
                if isinstance(dados, dict):
                    self.dados = dados
            except Exception:
                pass
        self._aplicar_cor_efetiva()
        self.update()

    def _tick(self):
        passo = 1.6 if self._intervalo_ms <= 120 else 3.2
        self._angulo = (self._angulo + passo) % 360.0
        # So o centro repinta por quadro (leve).
        self.update(self._retangulo_centro())

    def _retangulo_centro(self):
        w, h = self.width(), self.height()
        lado = int(min(w, h) * 0.62)
        return QRect(int((w - lado) / 2),
                     int((h - lado) / 2) - 10,
                     lado, lado)

    # ---------- desenho ----------
    def _fundo_cache(self):
        tamanho = (self.width(), self.height())
        if self._cache is not None and \
                self._cache_tamanho == tamanho:
            return self._cache
        w, h = tamanho
        pix = QPixmap(max(1, w), max(1, h))
        p = QPainter(pix)
        tons = _tons(self.cor_efetiva)
        grad = QLinearGradient(0, 0, 0, h)
        grad.setColorAt(0.0, QColor("#020617"))
        grad.setColorAt(0.55, tons["fundo"])
        grad.setColorAt(1.0, QColor("#020617"))
        p.fillRect(0, 0, w, h, grad)
        # Grade fina estilo HUD (estatica, em cache).
        p.setPen(QPen(QColor(tons["principal"].red(), tons["principal"].green(), tons["principal"].blue(), 26), 1))
        passo = 56
        for x in range(0, w, passo):
            p.drawLine(x, 0, x, h)
        for y in range(0, h, passo):
            p.drawLine(0, y, w, y)
        # Paineis laterais (contorno; texto e dinamico).
        for ret in self._paineis():
            p.setPen(QPen(QColor(tons["principal"].red(), tons["principal"].green(), tons["principal"].blue(), 120), 1))
            p.setBrush(QColor(2, 18, 34, 150))
            p.drawRoundedRect(ret, 12, 12)
            p.setPen(QPen(QColor(tons["principal"].red(), tons["principal"].green(), tons["principal"].blue(), 60), 1))
            p.drawLine(ret.x() + 12, ret.y() + 34,
                       ret.x() + ret.width() - 12,
                       ret.y() + 34)
        # Anel externo estatico do reator.
        centro = self._centro()
        raio = self._raio()
        p.setBrush(Qt.NoBrush)
        for mult, alfa in ((1.18, 70), (1.08, 110)):
            p.setPen(QPen(QColor(tons["principal"].red(), tons["principal"].green(), tons["principal"].blue(), alfa), 1))
            r = int(raio * mult)
            p.drawEllipse(centro, r, r)
        p.end()
        self._cache = pix
        self._cache_tamanho = tamanho
        return pix

    def _centro(self):
        return QPoint(int(self.width() / 2),
                      int(self.height() / 2) - 10)

    def _raio(self):
        return int(min(self.width(), self.height())
                   * 0.27)

    def _paineis(self):
        w, h = self.width(), self.height()
        largura = 264 if w >= 1200 else 208
        altura = 216
        y = int(h * 0.30)
        return (QRect(22, y, largura, altura),
                QRect(w - largura - 22, y, largura,
                      altura))

    def paintEvent(self, event):
        try:
            self._pintar(event)
        except Exception:
            pass

    def _pintar(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        ret = event.rect()
        p.drawPixmap(ret, self._fundo_cache(), ret)
        self._pintar_paineis(p)
        self._pintar_reator(p)
        p.end()

    def _texto(self, p, x, y, texto, tamanho=13,
               cor=None, negrito=False):
        if cor is None:
            cor = _tons(self.cor_efetiva)["claro"]
        fonte = QFont()
        fonte.setPixelSize(int(tamanho))
        fonte.setBold(bool(negrito))
        p.setFont(fonte)
        p.setPen(QPen(cor, 1))
        p.drawText(int(x), int(y), str(texto))

    def _pintar_paineis(self, p):
        dados = self.dados or {}
        esq, dir_ = self._paineis()
        self._texto(p, esq.x() + 14, esq.y() + 24,
                    "ULTRON", 13, _tons(self.cor_efetiva)["principal"], True)
        self._texto(p, esq.x() + 14, esq.y() + 78,
                    dados.get("hora") or "--:--", 40,
                    _tons(self.cor_efetiva)["claro"],
                    True)
        linhas = [dados.get("data") or "",
                  dados.get("clima") or ""]
        y = esq.y() + 112
        for linha in linhas:
            if linha:
                self._texto(p, esq.x() + 14, y, linha,
                            14)
                y += 26
        self._texto(p, dir_.x() + 14, dir_.y() + 24,
                    "CASA · CÉREBRO", 13, _tons(self.cor_efetiva)["principal"], True)
        linhas = [dados.get("casa") or "",
                  dados.get("cerebro") or "",
                  dados.get("presenca") or "",
                  dados.get("versao") or ""]
        y = dir_.y() + 62
        for linha in linhas:
            if linha:
                self._texto(p, dir_.x() + 14, y, linha,
                            14)
                y += 28

    def _pintar_reator(self, p):
        centro = self._centro()
        raio = self._raio()
        tons = _tons(self.cor_efetiva)
        agora = time.time() - self._inicio
        pulso = 0.5 + 0.5 * math.sin(agora * 2.2)
        if time.time() < self._brilho_ate:
            pulso = 1.0
        # Aneis girando devagar (arcos).
        p.setBrush(Qt.NoBrush)
        for mult, largura, sentido, alfa in (
                (1.0, 3, 1, 220), (0.86, 2, -1, 170),
                (0.72, 2, 1, 130)):
            r = int(raio * mult)
            p.setPen(QPen(QColor(tons["principal"].red(), tons["principal"].green(), tons["principal"].blue(), alfa),
                          largura))
            base = int(self._angulo * sentido * 16)
            for k in range(3):
                p.drawArc(centro.x() - r, centro.y() - r,
                          2 * r, 2 * r,
                          base + k * 120 * 16, 74 * 16)
        # Olhos do Ultron (piscam; olhar passeia).
        piscar = (agora % 3.4) > 3.24
        olhar_x = int(10 * math.sin(agora * 0.35))
        olhar_y = int(4 * math.sin(agora * 0.23))
        olho_w = int(raio * 0.30)
        olho_h = 3 if piscar else int(raio * 0.11)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(tons["claro"].red(),
                          tons["claro"].green(),
                          tons["claro"].blue(), 235))
        for sinal in (-1, 1):
            cx = centro.x() + sinal * int(raio * 0.34) \
                + olhar_x
            cy = centro.y() - int(raio * 0.34) + olhar_y
            p.drawRoundedRect(
                QRect(cx - olho_w // 2, cy - olho_h // 2,
                      olho_w, max(3, olho_h)), 6, 6)
        # Reator triangular (referencia dele), pulsa.
        rt = int(raio * (0.40 + 0.03 * pulso))
        pontos = []
        for k in range(3):
            ang = math.radians(-90 + k * 120
                               + self._angulo * 0.12)
            pontos.append(QPoint(
                int(centro.x() + rt * math.cos(ang)),
                int(centro.y() + int(raio * 0.16)
                    + rt * math.sin(ang))))
        p.setPen(QPen(tons["principal"], 3))
        p.setBrush(QColor(tons["principal"].red(),
                          tons["principal"].green(),
                          tons["principal"].blue(),
                          int(60 + 70 * pulso)))
        p.drawPolygon(QPolygon(pontos))
        nucleo = int(raio * (0.10 + 0.02 * pulso))
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(tons["claro"].red(),
                          tons["claro"].green(),
                          tons["claro"].blue(), 245))
        cy = centro.y() + int(raio * 0.16)
        p.drawEllipse(QPoint(centro.x(), cy),
                      nucleo, nucleo)


class PapelVivoBotoes(QWidget):
    """Janela transparente so com os botoes reais.
    Mascara de input = uniao dos botoes ativos."""

    def __init__(self, ao_clicar=None):
        super().__init__(None)
        self.ao_clicar = ao_clicar
        self.botoes = {}
        self._ativos = []
        self.setWindowTitle("DUKA — botões do papel")
        self.setWindowFlags(
            Qt.Tool
            | Qt.FramelessWindowHint
            | Qt.WindowStaysOnBottomHint
            | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WA_TranslucentBackground,
                          True)
        self.setAttribute(Qt.WA_ShowWithoutActivating,
                          True)
        self.setAttribute(Qt.WA_X11DoNotAcceptFocus,
                          True)
        self.setFocusPolicy(Qt.NoFocus)
        self.cor = "azul"
        self.nucleo_ativo = True
        self.ao_hover_nucleo = None
        self.btn_nucleo = QPushButton("", self)
        self.btn_nucleo.setFocusPolicy(Qt.NoFocus)
        self.btn_nucleo.setCursor(Qt.PointingHandCursor)
        self.btn_nucleo.setStyleSheet(
            "QPushButton { background: transparent; "
            "border: none; }")
        self.btn_nucleo.setToolTip(
            "Ultron — clique pra abrir")
        self.btn_nucleo.clicked.connect(
            lambda: self._clicou("nucleo"))
        self.btn_nucleo.hide()
        estilo = self._estilo()
        for bid, rotulo in papel_vivo.BOTOES:
            b = QPushButton(rotulo, self)
            b.setFixedHeight(28)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.setStyleSheet(estilo)
            b.clicked.connect(
                lambda _c=False, i=bid: self._clicou(i))
            b.hide()
            self.botoes[bid] = b

    def _estilo(self):
        tons = papel_vivo.CORES.get(
            self.cor, papel_vivo.CORES["azul"])
        return (
            "QPushButton { background-color: "
            "rgba(2, 12, 24, 215); color: %s; "
            "border: 1px solid %s; border-radius: 8px; "
            "font-size: 12px; font-weight: bold; "
            "padding: 2px 6px; }"
            "QPushButton:hover { background-color: "
            "rgba(10, 30, 50, 240); color: #ffffff; }"
            % (tons["claro"], tons["principal"]))

    def definir_cor(self, cor):
        if cor in papel_vivo.CORES and cor != self.cor:
            self.cor = cor
            for botao in self.botoes.values():
                botao.setStyleSheet(self._estilo())

    def _clicou(self, botao_id):
        if botao_id == "nucleo":
            if not self.nucleo_ativo:
                return
        elif botao_id not in self._ativos:
            return
        if callable(self.ao_clicar):
            self.ao_clicar(botao_id)

    def retangulo_nucleo(self):
        geo = _tela_geometria()
        raio = int(min(geo.width(), geo.height())
                   * 0.27 * 0.58)
        cx, cy = geo.width() // 2, geo.height() // 2 - 10
        return QRect(cx - raio, cy - raio,
                     2 * raio, 2 * raio)

    def aplicar(self, ativos, nucleo_ativo=True):
        """Mostra so os ativos, posiciona em fileiras
        embaixo (centro) e mascara o input neles.
        Nenhum ativo = janela escondida (passa tudo)."""
        self._ativos = [b for b in papel_vivo.IDS_BOTOES
                        if b in (ativos or [])]
        self.nucleo_ativo = bool(nucleo_ativo)
        geo = _tela_geometria()
        self.setGeometry(geo)
        for bid, botao in self.botoes.items():
            botao.setVisible(bid in self._ativos)
        self.btn_nucleo.setGeometry(
            self.retangulo_nucleo())
        self.btn_nucleo.setVisible(self.nucleo_ativo)
        if not self._ativos and not self.nucleo_ativo:
            self.hide()
            return []
        largura_btn = 104
        espaco = 6
        por_fileira = max(
            1, int((geo.width() - 80)
                   // (largura_btn + espaco)))
        fileiras = [self._ativos[i:i + por_fileira]
                    for i in range(0, len(self._ativos),
                                   por_fileira)]
        y_base = geo.height() - 64
        for indice, fileira in enumerate(
                reversed(fileiras)):
            total = (len(fileira) * largura_btn
                     + (len(fileira) - 1) * espaco)
            x = int((geo.width() - total) / 2)
            y = y_base - indice * 34
            for bid in fileira:
                self.botoes[bid].setGeometry(
                    x, y, largura_btn, 28)
                x += largura_btn + espaco
        self._aplicar_mascara()
        aplicar_hints_x11(self)
        self.show()
        aplicar_hints_x11(self)
        # Sem raise(): fica atras dos programas
        # (StaysOnBottom) e acima do fundo/icones.
        return list(self._ativos)

    def _aplicar_mascara(self):
        regiao = QRegion()
        for bid in self._ativos:
            regiao = regiao.united(
                QRegion(self.botoes[bid].geometry()))
        if self.nucleo_ativo:
            regiao = regiao.united(QRegion(
                self.btn_nucleo.geometry(),
                QRegion.Ellipse))
        self.setMask(regiao)
        return regiao

    def retangulos_mascara(self):
        return [self.botoes[bid].geometry()
                for bid in self._ativos]

    def esconder(self):
        self._ativos = []
        self.btn_nucleo.hide()
        for botao in self.botoes.values():
            botao.hide()
        self.hide()

    def enterEvent(self, event):
        # Hover no nucleo = brilho curto no visual.
        try:
            pos = event.pos()
            if self.nucleo_ativo and \
                    self.btn_nucleo.geometry().contains(
                        pos) and callable(
                        self.ao_hover_nucleo):
                self.ao_hover_nucleo()
        except Exception:
            pass
        super().enterEvent(event)


class PapelVivoControlador(object):
    """As duas janelas como um conjunto so (v7.6.8):
    sobem, descem, pausam e voltam JUNTAS. Vigia
    leve de sincronia reergue a camada que sumir
    (backoff, sem loop); se nao conseguir, esconde
    os botoes junto e avisa via ao_evento('caiu')
    1x por episodio. Dono: o entalho."""

    MAX_TENTATIVAS = 5
    INTERVALO_VIGIA_MS = 2500

    def __init__(self, provedor_dados=None,
                 ao_clicar=None, ao_evento=None):
        self.provedor_dados = provedor_dados
        self.ao_clicar = ao_clicar
        self.ao_evento = ao_evento
        self.ligado = False
        self.pausado = False
        self.intervalo_ms = 100
        self._estado = None
        self._escondido_pausa = False
        self._tentativas = 0
        self._proxima_tentativa = 0.0
        self._episodio_caiu = False
        self._reerguidas = 0
        self._criar_janelas()
        self._vigia = QTimer()
        self._vigia.setInterval(self.INTERVALO_VIGIA_MS)
        self._vigia.timeout.connect(
            self.verificar_sincronia)
        self._conectar_tela()

    def _criar_janelas(self):
        self.visual = PapelVivoVisual(
            self.provedor_dados)
        self.botoes = PapelVivoBotoes(self.ao_clicar)
        self.botoes.ao_hover_nucleo = \
            self.visual.brilho_nucleo

    def _conectar_tela(self):
        # Monitor/resolucao mudou: geometria das duas
        # acompanha na hora (e o vigia confere).
        try:
            tela = QApplication.primaryScreen()
            if tela is not None:
                tela.geometryChanged.connect(
                    lambda *_a: self.verificar_sincronia())
        except Exception:
            pass

    def _avisar(self, tipo):
        if callable(self.ao_evento):
            try:
                self.ao_evento(tipo)
            except Exception:
                pass

    def _botoes_devem_aparecer(self):
        estado = self._estado or {}
        return bool(papel_vivo.botoes_ativos(estado)
                    or estado.get("nucleo_ativo", True))

    def _mostrar_conjunto(self, reerguer=False):
        if getattr(self, "visual", None) is None or \
                getattr(self, "botoes", None) is None:
            return
        estado = self._estado or papel_vivo.estado_padrao()
        self.visual.definir_cor(estado.get("cor"))
        self.botoes.definir_cor(estado.get("cor"))
        self.visual.mostrar(reerguer=reerguer)
        self.visual.definir_intervalo(
            0 if self.pausado else self.intervalo_ms)
        self.botoes.aplicar(
            papel_vivo.botoes_ativos(estado),
            nucleo_ativo=estado.get(
                "nucleo_ativo", True))

    def _esconder_conjunto(self):
        if getattr(self, "botoes", None) is not None:
            self.botoes.esconder()
        if getattr(self, "visual", None) is not None:
            self.visual.esconder()

    def aplicar(self, estado):
        estado = papel_vivo.sanitizar_estado(estado)
        self._estado = estado
        self.ligado = bool(estado["ligado"])
        if not self.ligado:
            self._vigia.stop()
            self._escondido_pausa = False
            self._tentativas = 0
            self._episodio_caiu = False
            self._esconder_conjunto()
            return estado
        if self._escondido_pausa:
            # Pausa que esconde (discreto/imersivo/
            # governador): as duas fora, juntas.
            self._vigia.stop()
            self._esconder_conjunto()
            return estado
        self._tentativas = 0
        self._episodio_caiu = False
        self._mostrar_conjunto()
        if not self._vigia.isActive():
            self._vigia.start()
        return estado

    def recarregar(self, estado):
        """Recria as duas janelas do zero (botao
        Recarregar / 'recarrega o papel' / 'papel
        sumiu'): caminho de recuperacao manual."""
        try:
            self._esconder_conjunto()
            self.visual.deleteLater()
            self.botoes.deleteLater()
        except Exception:
            pass
        self._criar_janelas()
        self._tentativas = 0
        self._proxima_tentativa = 0.0
        self._episodio_caiu = False
        return self.aplicar(estado)

    def definir_pausado(self, pausado, intervalo_ms=None,
                        esconder=False):
        """Pausa do conjunto: painel aberto pausa a
        animacao (visual parada atras do painel);
        discreto/imersivo/governador ESCONDEM as
        duas juntas e restauram as duas ao voltar.
        Olhos sempre primeiro: papel degrada antes."""
        self.pausado = bool(pausado)
        if intervalo_ms is not None:
            self.intervalo_ms = int(intervalo_ms)
        if not self.ligado:
            return
        if esconder:
            if not self._escondido_pausa:
                self._escondido_pausa = True
                self._vigia.stop()
                self._esconder_conjunto()
            return
        if self._escondido_pausa:
            self._escondido_pausa = False
            self._tentativas = 0
            self._episodio_caiu = False
            self._mostrar_conjunto()
            if not self._vigia.isActive():
                self._vigia.start()
            return
        self.visual.definir_intervalo(
            0 if self.pausado else self.intervalo_ms)

    def verificar_sincronia(self, agora=None):
        """Vigia leve: visual/botoes sumidos ou
        geometria trocada com o papel ligado =
        reergue os dois (backoff, max tentativas);
        nao reergueu = botoes somem junto + aviso
        1x por episodio. Devolve o desfecho."""
        if not self.ligado or self._escondido_pausa:
            return "pausado"
        agora = time.time() if agora is None else agora
        geo = _tela_geometria()
        visual_ok = self.visual.isVisible() and \
            self.visual.geometry() == geo
        botoes_ok = self.botoes.isVisible() == \
            self._botoes_devem_aparecer()
        if visual_ok and botoes_ok:
            if self._tentativas:
                # Voltou: episodio encerrado, 1 aviso.
                self._tentativas = 0
                self._episodio_caiu = False
                self._reerguidas += 1
                self._avisar("reerguido")
                return "reerguido"
            return "ok"
        if self._episodio_caiu:
            return "caiu"
        if agora < self._proxima_tentativa:
            return "aguardando_backoff"
        if self._tentativas >= self.MAX_TENTATIVAS:
            # Nao reergueu: nunca botao orfao.
            self._episodio_caiu = True
            self._esconder_conjunto()
            self._avisar("caiu")
            return "caiu"
        self._tentativas += 1
        espera = min(40.0, 2.5 * (2 ** (
            self._tentativas - 1)))
        self._proxima_tentativa = agora + espera
        try:
            self.visual.hide()
            self._mostrar_conjunto(reerguer=True)
        except Exception:
            pass
        return "reerguendo"

    def fechar(self):
        self._vigia.stop()
        self._esconder_conjunto()
        self.ligado = False


# ---------------- pagina de config (aba Ultron) ------
_ESTILO_ATIVO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-weight: bold; font-size: 12px;")
_ESTILO_NORMAL = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px;")
_ESTILO_INDISPONIVEL = (
    "background-color: #141416; color: #52525b; "
    "border: 1px solid #1f1f22; border-radius: 6px; "
    "font-size: 12px;")


class PaginaPapelVivo(QWidget):
    """Segunda pagina da aba Ultron: interruptor
    Ligado/Desligado, botoes um a um (varredura),
    Varrer de novo, intensidade, estado honesto.
    Sem rolagem, sem combo, botoes de 28 px."""

    def __init__(self, janela_principal=None):
        super().__init__(None)
        self.janela_principal = janela_principal
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(3)

        titulo = QLabel("Papel vivo")
        titulo.setStyleSheet(
            "font-size: 15px; font-weight: bold;")
        layout.addWidget(titulo)
        desc = QLabel(
            "Fundo vivo com botões reais e núcleo "
            "clicável. Ícones, arrastar e clique "
            "direito continuam do sistema.")
        desc.setWordWrap(True)
        desc.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(desc)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        linha.addWidget(QLabel("Papel vivo:"))
        self.botoes_interruptor = {}
        for valor, rotulo in ((True, "Ligado"),
                              (False, "Desligado")):
            b = QPushButton(rotulo)
            b.setFixedHeight(28)
            b.setMinimumWidth(96)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(
                lambda _c=False, v=valor:
                self._alternar_geral(v))
            linha.addWidget(b)
            self.botoes_interruptor[valor] = b
        self.btn_nucleo = QPushButton("Núcleo: ligado")
        self.btn_nucleo.setFixedHeight(28)
        self.btn_nucleo.setMinimumWidth(128)
        self.btn_nucleo.setCursor(Qt.PointingHandCursor)
        self.btn_nucleo.clicked.connect(
            self._alternar_nucleo)
        linha.addWidget(self.btn_nucleo)
        linha.addStretch()
        layout.addLayout(linha)

        layout.addWidget(QLabel(
            "Botões do papel (varredura do PC):"))
        grade = QGridLayout()
        grade.setSpacing(3)
        self.botoes_papel = {}
        for i, (bid, rotulo) in enumerate(
                papel_vivo.BOTOES):
            b = QPushButton(rotulo)
            b.setFixedHeight(28)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(
                lambda _c=False, x=bid:
                self._alternar_botao(x))
            grade.addWidget(b, i // 4, i % 4)
            self.botoes_papel[bid] = b
        layout.addLayout(grade)
        legenda = QLabel(
            "✓ no papel · ○ fora · ✕ indisponível "
            "(motivo abaixo). Fora/indisponível não "
            "recebe clique: passa pro desktop.")
        legenda.setWordWrap(True)
        legenda.setStyleSheet(
            "color: #71717a; font-size: 11px;")
        layout.addWidget(legenda)

        layout.addWidget(QLabel("Cor do papel:"))
        grade_cores = QGridLayout()
        grade_cores.setSpacing(3)
        self.botoes_cor = {}
        for i, cor in enumerate(papel_vivo.ORDEM_CORES):
            b = QPushButton(
                papel_vivo.CORES[cor]["nome"])
            b.setFixedHeight(28)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(
                lambda _c=False, c=cor:
                self._alternar_cor(c))
            grade_cores.addWidget(b, i // 4, i % 4)
            self.botoes_cor[cor] = b
        layout.addLayout(grade_cores)

        linha2 = QHBoxLayout()
        linha2.setSpacing(6)
        linha2.addWidget(QLabel("Ritmo:"))
        self.botoes_intensidade = {}
        for valor, rotulo in (("calma", "Calma"),
                              ("normal", "Normal")):
            b = QPushButton(rotulo)
            b.setFixedHeight(28)
            b.setMinimumWidth(72)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(
                lambda _c=False, v=valor:
                self._alternar_intensidade(v))
            linha2.addWidget(b)
            self.botoes_intensidade[valor] = b
        self.btn_varrer = QPushButton("Varrer de novo")
        self.btn_varrer.setFixedHeight(28)
        self.btn_varrer.setCursor(Qt.PointingHandCursor)
        self.btn_varrer.setStyleSheet(_ESTILO_NORMAL)
        self.btn_varrer.clicked.connect(self._varrer)
        linha2.addWidget(self.btn_varrer)
        self.btn_recarregar = QPushButton(
            "Recarregar papel")
        self.btn_recarregar.setFixedHeight(28)
        self.btn_recarregar.setCursor(
            Qt.PointingHandCursor)
        self.btn_recarregar.setStyleSheet(_ESTILO_NORMAL)
        self.btn_recarregar.clicked.connect(
            self._recarregar)
        linha2.addWidget(self.btn_recarregar)
        linha2.addStretch()
        layout.addLayout(linha2)

        self.lbl_estado = QLabel("")
        self.lbl_estado.setWordWrap(True)
        self.lbl_estado.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_estado)
        self.lbl_detalhe = QLabel("")
        self.lbl_detalhe.setWordWrap(True)
        self.lbl_detalhe.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(self.lbl_detalhe)
        layout.addStretch()
        self.atualizar()

    # ----- acoes: mesmo estado da voz/comando -----
    def _janela(self, nome):
        janela = self.janela_principal
        metodo = getattr(janela, nome, None) \
            if janela is not None else None
        return metodo if callable(metodo) else None

    def _alternar_geral(self, valor):
        metodo = self._janela("aplicar_papel_vivo")
        if metodo is not None:
            metodo(ligado=bool(valor), origem="aba")
        else:
            papel_vivo.definir_ligado(valor)
        self.atualizar()

    def _alternar_botao(self, botao_id):
        estado = papel_vivo.carregar_estado()
        novo = not estado["botoes"].get(botao_id)
        metodo = self._janela("aplicar_papel_vivo")
        if metodo is not None:
            metodo(botao=botao_id, ativo=novo,
                   origem="aba")
        else:
            papel_vivo.definir_botao(botao_id, novo)
        self.atualizar()

    def _alternar_nucleo(self):
        estado = papel_vivo.carregar_estado()
        novo = not estado.get("nucleo_ativo", True)
        metodo = self._janela("aplicar_papel_vivo")
        if metodo is not None:
            metodo(nucleo=novo, origem="aba")
        else:
            papel_vivo.definir_nucleo(novo)
        self.atualizar()

    def _alternar_cor(self, cor):
        metodo = self._janela("aplicar_papel_vivo")
        if metodo is not None:
            metodo(cor=cor, origem="aba")
        else:
            papel_vivo.definir_cor(cor)
        self.atualizar()

    def _alternar_intensidade(self, valor):
        metodo = self._janela("aplicar_papel_vivo")
        if metodo is not None:
            metodo(intensidade=valor, origem="aba")
        else:
            papel_vivo.definir_intensidade(valor)
        self.atualizar()

    def _varrer(self):
        metodo = self._janela("varrer_botoes_papel")
        if metodo is not None:
            metodo(origem="aba")
        self.atualizar()

    def _recarregar(self):
        metodo = self._janela("aplicar_papel_vivo")
        if metodo is not None:
            metodo(recarregar=True, origem="aba")
        self.atualizar()

    def showEvent(self, event):
        super().showEvent(event)
        self.atualizar()

    def atualizar(self, estado=None):
        estado = estado or papel_vivo.carregar_estado()
        estado = papel_vivo.sanitizar_estado(estado)
        for valor, botao in \
                self.botoes_interruptor.items():
            botao.setStyleSheet(
                _ESTILO_ATIVO
                if estado["ligado"] == valor
                else _ESTILO_NORMAL)
        for valor, botao in \
                self.botoes_intensidade.items():
            botao.setStyleSheet(
                _ESTILO_ATIVO
                if estado["intensidade"] == valor
                else _ESTILO_NORMAL)
        nucleo = bool(estado.get("nucleo_ativo", True))
        self.btn_nucleo.setText(
            "Núcleo: ligado" if nucleo
            else "Núcleo: desligado")
        self.btn_nucleo.setStyleSheet(
            _ESTILO_ATIVO if nucleo else _ESTILO_NORMAL)
        for cor, botao in self.botoes_cor.items():
            tons = papel_vivo.CORES[cor]
            if estado.get("cor") == cor:
                botao.setStyleSheet(
                    "background-color: %s; color: %s; "
                    "border: 2px solid %s; "
                    "border-radius: 6px; "
                    "font-weight: bold; font-size: 12px;"
                    % (tons["fundo"], tons["claro"],
                       tons["principal"]))
            else:
                botao.setStyleSheet(
                    "background-color: #18191d; "
                    "color: %s; border: 1px solid %s; "
                    "border-radius: 6px; font-size: 12px;"
                    % (tons["suave"], tons["principal"]))
        varredura = (estado.get("varredura") or {})
        itens = varredura.get("botoes") or {}
        indisponiveis = []
        for bid, rotulo in papel_vivo.BOTOES:
            botao = self.botoes_papel[bid]
            item = itens.get(bid)
            if isinstance(item, dict) and not item.get(
                    "disponivel"):
                botao.setText("✕ %s" % rotulo)
                botao.setEnabled(False)
                botao.setStyleSheet(_ESTILO_INDISPONIVEL)
                botao.setToolTip(
                    item.get("detalhe") or "")
                indisponiveis.append(
                    "%s (%s)" % (rotulo,
                                 item.get("detalhe")
                                 or "indisponível"))
            elif estado["botoes"].get(bid):
                botao.setText("✓ %s" % rotulo)
                botao.setEnabled(True)
                botao.setStyleSheet(_ESTILO_ATIVO)
                botao.setToolTip(
                    (item or {}).get("detalhe") or "")
            else:
                botao.setText("○ %s" % rotulo)
                botao.setEnabled(True)
                botao.setStyleSheet(_ESTILO_NORMAL)
                botao.setToolTip(
                    (item or {}).get("detalhe") or "")
        if estado["ligado"]:
            self.lbl_estado.setText(
                "Ligado: fundo vivo atrás, botões reais "
                "clicáveis, resto passa pro desktop "
                "(clique direito do sistema).")
        else:
            self.lbl_estado.setText(
                "Desligado: área de trabalho 100% normal, "
                "sem resíduo.")
        partes = []
        if varredura.get("quando"):
            partes.append("Varredura: %s."
                          % varredura["quando"][:16]
                          .replace("T", " "))
        else:
            partes.append(
                "Varredura ainda não rodou — aperto "
                "“Varrer de novo” pra descobrir os "
                "botões reais deste PC.")
        if indisponiveis:
            partes.append("Indisponíveis: %s."
                          % "; ".join(indisponiveis))
        self.lbl_detalhe.setText(" ".join(partes))
        return estado
