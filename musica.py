# musica.py — Ultron v7.3.3 (base v7.2.8)
# v7.3.3 (esclarecimento do Carlos): mini navegador e
# pro YouTube DENTRO da Musica (paginas Tocando |
# YouTube), nao aba Navegador separada. Busca existente
# abre os resultados aqui dentro com o motor embutido
# quando disponivel; sem motor, fallback honesto pro
# navegador externo. Sem login aqui dentro. Tocar
# (yt-dlp+mpv) continua igual.
# v7.2.8 (print do Carlos: Bob Dylan no YouTube,
# play/pause ok, volume e proxima/anterior nao):
# playerctl sem -p pegava o player errado e o MPRIS
# do navegador nao aceita volume/next. Agora: escolhe
# o player TOCANDO (-p), volume tenta no player e
# confere a leitura, senao cai pro volume do sistema
# (pactl/wpctl) conferindo tambem; proxima/anterior
# confere se a faixa trocou e confessa quando a fonte
# nao suporta, sem fingir.
# v6.8.9: conteudo centralizado na vertical (print do
# Carlos: metade de baixo vazia) -- stretch igual em
# cima/embaixo e capa maior (128 px), sem funcao nova.
# Musica sem chave de API: usa o playerctl do Linux, se ele existir.
# Se nao existir, abre o Spotify no navegador ou no app.
# Nunca pede login nem chave do Spotify.
# v5.3 (parte B): mostra a capa (mpris:artUrl, baixada; senao, um
# quadrado com a inicial do artista/titulo), nome da musica e artista,
# e controle de volume (slider + botoes +/-). Sem playerctl, tudo
# degrada sem quebrar: capa vira "♪", volume fica desativado.
import os
import re
import shutil
import subprocess
import urllib.parse
import urllib.request

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QSlider, QLineEdit,
                             QStackedWidget)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QPixmap

_CAMINHO_CAPA = "/tmp/ultron_capa.jpg"

try:
    # Mini navegador do YouTube embutido (v7.3.3).
    import mini_navegador as _mini
except Exception:
    _mini = None


def _rodar(args, timeout=3):
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:
        return ""


def tem_playerctl():
    return shutil.which("playerctl") is not None


def tem_ytdlp():
    # yt-dlp: resolve o primeiro resultado da busca do YouTube.
    return shutil.which("yt-dlp") is not None


def tem_mpv():
    # mpv: toca o audio (sem video) do que o yt-dlp resolveu.
    return shutil.which("mpv") is not None


def _players():
    """Players MPRIS vivos, na ordem do playerctl -l."""
    if not tem_playerctl():
        return []
    saida = _rodar(["playerctl", "-l"])
    return [l.strip() for l in saida.splitlines() if l.strip()]


def _player_ativo():
    """Player que esta TOCANDO; senao pausado; senao o
    primeiro. Sem -p o playerctl acerta no errado."""
    players = _players()
    if not players:
        return ""
    for status in ("Playing", "Paused"):
        for player in players:
            if _rodar(["playerctl", "-p", player,
                       "status"]) == status:
                return player
    return players[0]


def _args(player, *comando):
    base = ["playerctl"]
    if player:
        base += ["-p", player]
    return base + list(comando)


def _volume_player(player):
    try:
        return float(_rodar(_args(player, "volume")))
    except Exception:
        return None


def _volume_sistema():
    """Volume do sistema 0.0-1.0 via pactl/wpctl, ou None."""
    if shutil.which("pactl"):
        saida = _rodar(["pactl", "get-sink-volume",
                        "@DEFAULT_SINK@"])
        m = re.search(r"(\d+)\s*%", saida)
        if m:
            return int(m.group(1)) / 100.0
    if shutil.which("wpctl"):
        saida = _rodar(["wpctl", "get-volume",
                        "@DEFAULT_AUDIO_SINK@"])
        m = re.search(r"([0-9.]+)", saida)
        if m:
            try:
                return float(m.group(1))
            except Exception:
                pass
    return None


def _definir_volume_sistema(valor):
    valor = max(0.0, min(1.0, float(valor)))
    if shutil.which("pactl"):
        _rodar(["pactl", "set-sink-volume", "@DEFAULT_SINK@",
                "%d%%" % round(valor * 100)])
        lido = _volume_sistema()
        return lido is not None and abs(lido - valor) < 0.03
    if shutil.which("wpctl"):
        _rodar(["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@",
                "%.2f" % valor])
        lido = _volume_sistema()
        return lido is not None and abs(lido - valor) < 0.03
    return False


def definir_volume_verificado(valor):
    """(ok, onde, lido). Tenta o player tocando e CONFERE
    a leitura; navegador/YouTube costuma ignorar volume
    MPRIS — ai cai pro volume do sistema, conferindo
    tambem. Nunca diz que mudou sem ler de volta."""
    valor = max(0.0, min(1.0, float(valor)))
    player = _player_ativo()
    if player:
        _rodar(_args(player, "volume", "%.2f" % valor))
        lido = _volume_player(player)
        if lido is not None and abs(lido - valor) < 0.03:
            return True, "player", lido
    if _definir_volume_sistema(valor):
        return True, "sistema", _volume_sistema()
    return False, "", None


def volume_atual_verificado():
    """Volume que vale de verdade: sistema se der pra ler
    (e o que o ouvido ouve), senao o do player."""
    sistema = _volume_sistema()
    if sistema is not None:
        return sistema
    player = _player_ativo()
    return _volume_player(player) if player else None


def _identidade_faixa(player):
    return (_rodar(_args(player, "metadata", "mpris:trackid"))
            or _rodar(_args(player, "metadata", "title")))


def trocar_faixa(direcao, esperar=0.6, dormir=None):
    """Proxima/anterior no player tocando, conferindo se
    a faixa trocou. (ok, mensagem). Fonte que nao suporta
    (YouTube no navegador, video unico) = confessa."""
    import time as _time
    dormir = dormir or _time.sleep
    player = _player_ativo()
    if not player:
        return False, ("Nenhum player tocando pra trocar de "
                       "faixa, Senhor.")
    antes = _identidade_faixa(player)
    comando = "next" if direcao == "proxima" else "previous"
    _rodar(_args(player, comando))
    if esperar:
        dormir(esperar)
    depois = _identidade_faixa(player)
    rotulo = "Próxima" if direcao == "proxima" else "Anterior"
    if depois and depois != antes:
        titulo = _rodar(_args(player, "metadata", "title"))
        return True, "%s: %s" % (rotulo, titulo or depois)
    return False, (
        "%s não trocou, Senhor — essa fonte (%s) não "
        "suporta trocar de faixa por aqui (YouTube no "
        "navegador costuma ser assim). Não fingi que "
        "trocou; troca na própria aba/playlist."
        % (rotulo, player))


def obter_faixa_atual():
    # Le o playerctl e devolve {"titulo", "artista", "status", "arte"}
    # ou None quando nao ha playerctl ou nao ha musica. Reutilizado
    # pela pilula (entalho.py) para mostrar o que esta tocando.
    if not tem_playerctl():
        return None
    player = _player_ativo()
    titulo = _rodar(_args(player, "metadata", "title"))
    if not titulo:
        return None
    return {
        "titulo": titulo,
        "artista": _rodar(_args(player, "metadata", "artist")),
        "status": _rodar(_args(player, "status")),
        "arte": _rodar(_args(player, "metadata", "mpris:artUrl")),
        "player": player,
    }


def pausar():
    """Pausa via playerctl (aula/chamada). Sem gravar
    audio. True se mandou."""
    if not tem_playerctl():
        return False
    _rodar(_args(_player_ativo(), "pause"))
    return True


class TelaMusica(QWidget):
    _troca_pronta = pyqtSignal(bool, str)
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self._atualizando_volume = False
        self._troca_pronta.connect(self._ao_trocar)

        # v7.12.1: Musica escura como o resto —
        # nenhum botao branco destoando.
        self.setStyleSheet(
            "QPushButton { background-color: #1d1f24;"
            " color: #f4f4f5; border: 1px solid "
            "#2e3238; border-radius: 8px; "
            "padding: 2px 10px; font-size: 12px; }"
            "QPushButton:hover { background-color: "
            "#26292f; border-color: #3f454e; }"
            "QPushButton:disabled { color: #6b7280; "
            "background-color: #15161a; }")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 12, 18, 12)
        layout.setSpacing(10)
        # Paginas Tocando | YouTube (v7.3.3): botoes de
        # 28 px, sem rolagem; YouTube e o mini navegador
        # embutido, motor so acorda ao abrir pagina.
        linha_paginas = QHBoxLayout()
        linha_paginas.setSpacing(6)
        self.btn_pagina_tocando = QPushButton("Tocando")
        self.btn_pagina_youtube = QPushButton("YouTube")
        for _b, _i in ((self.btn_pagina_tocando, 0),
                       (self.btn_pagina_youtube, 1)):
            _b.setCursor(Qt.PointingHandCursor)
            _b.setFixedHeight(28)
            _b.clicked.connect(
                lambda _c=False, i=_i:
                self._mostrar_pagina_musica(i))
            linha_paginas.addWidget(_b)
        linha_paginas.addStretch()
        layout.addLayout(linha_paginas)
        self.paginas_musica = QStackedWidget()
        layout.addWidget(self.paginas_musica, stretch=1)
        pagina_tocando = QWidget()
        layout_tocando = QVBoxLayout(pagina_tocando)
        layout_tocando.setContentsMargins(0, 0, 0, 0)
        layout_tocando.setSpacing(10)
        self.paginas_musica.addWidget(pagina_tocando)
        # Pagina YouTube: mini navegador embutido.
        if _mini is not None:
            self.mini_youtube = _mini.TelaMiniNavegador(
                self, self.tamanho_atual,
                titulo_texto="YouTube",
                dica=("YouTube aqui dentro da Música, "
                      "sem login nem senha: perfil "
                      "descartável, nada fica guardado. "
                      "Precisou entrar na conta, abre "
                      "fora pelo botão."),
                placeholder="buscar no YouTube ou colar link")
        else:
            self.mini_youtube = None
        pagina_youtube = (self.mini_youtube
                          if self.mini_youtube is not None
                          else QWidget())
        self.paginas_musica.addWidget(pagina_youtube)
        self._mostrar_pagina_musica(0)
        layout_tocando.addStretch(1)
        titulo = QLabel("Música")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout_tocando.addWidget(titulo)

        # --- Capa + titulo/artista ---
        linha_faixa = QHBoxLayout()
        linha_faixa.setSpacing(10)
        self.lbl_capa = QLabel("♪")
        self.lbl_capa.setFixedSize(128, 128)
        self.lbl_capa.setAlignment(Qt.AlignCenter)
        self.lbl_capa.setStyleSheet(
            "background-color: #27272a; color: #a3e635; font-size: 40px; border-radius: 10px;")
        linha_faixa.addWidget(self.lbl_capa)

        coluna_faixa = QVBoxLayout()
        coluna_faixa.setSpacing(4)
        self.lbl_faixa = QLabel("Nenhuma música tocando (ou playerctl não instalado).")
        self.lbl_faixa.setWordWrap(True)
        self.lbl_faixa.setStyleSheet(
            f"background-color: #18191d; padding: 8px 12px; border-radius: 10px; font-weight: bold; font-size: {self.tamanho_atual}px;")
        coluna_faixa.addWidget(self.lbl_faixa)
        self.lbl_artista = QLabel("")
        self.lbl_artista.setWordWrap(True)
        self.lbl_artista.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 1}px; padding: 0px 4px;")
        coluna_faixa.addWidget(self.lbl_artista)
        self.lbl_status = QLabel("")
        self.lbl_status.setStyleSheet(f"color: #71717a; font-size: {self.tamanho_atual - 2}px; padding: 0px 4px;")
        coluna_faixa.addWidget(self.lbl_status)
        coluna_faixa.addStretch()
        linha_faixa.addLayout(coluna_faixa, stretch=1)
        layout_tocando.addLayout(linha_faixa)

        linha = QHBoxLayout()
        for nome, metodo in (("⏮ Anterior", self.anterior), ("▶ / ⏸ Tocar/Pausar", self.tocar_pausar),
                             ("Próxima ⏭", self.proxima), ("Atualizar", self.atualizar_faixa)):
            b = QPushButton(nome)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(metodo)
            linha.addWidget(b)
        layout_tocando.addLayout(linha)

        # --- Volume: botoes - / + e slider (0-100) ---
        linha_vol = QHBoxLayout()
        linha_vol.setSpacing(6)
        lbl_vol_titulo = QLabel("Volume:")
        lbl_vol_titulo.setStyleSheet(f"font-size: {self.tamanho_atual - 1}px;")
        linha_vol.addWidget(lbl_vol_titulo)
        self.btn_vol_menos = QPushButton("−")
        self.btn_vol_menos.setCursor(Qt.PointingHandCursor)
        self.btn_vol_menos.setFixedHeight(28)
        self.btn_vol_menos.setFixedWidth(40)
        self.btn_vol_menos.clicked.connect(lambda: self._mudar_volume(-0.1))
        linha_vol.addWidget(self.btn_vol_menos)
        self.slider_volume = QSlider(Qt.Horizontal)
        self.slider_volume.setRange(0, 100)
        self.slider_volume.setValue(50)
        self.slider_volume.setFixedHeight(28)
        self.slider_volume.valueChanged.connect(self._volume_slider_alterado)
        linha_vol.addWidget(self.slider_volume, stretch=1)
        self.btn_vol_mais = QPushButton("+")
        self.btn_vol_mais.setCursor(Qt.PointingHandCursor)
        self.btn_vol_mais.setFixedHeight(28)
        self.btn_vol_mais.setFixedWidth(40)
        self.btn_vol_mais.clicked.connect(lambda: self._mudar_volume(+0.1))
        linha_vol.addWidget(self.btn_vol_mais)
        self.lbl_volume = QLabel("—")
        self.lbl_volume.setFixedWidth(42)
        self.lbl_volume.setAlignment(Qt.AlignCenter)
        self.lbl_volume.setStyleSheet(f"font-size: {self.tamanho_atual - 1}px;")
        linha_vol.addWidget(self.lbl_volume)
        layout_tocando.addLayout(linha_vol)

        linha2 = QHBoxLayout()
        b_spot = QPushButton("Abrir Spotify no navegador")
        b_spot.setCursor(Qt.PointingHandCursor)
        b_spot.setFixedHeight(28)
        b_spot.clicked.connect(lambda: os.system("xdg-open https://open.spotify.com >/dev/null 2>&1 &"))
        linha2.addWidget(b_spot)
        b_app = QPushButton("Abrir app Spotify")
        b_app.setCursor(Qt.PointingHandCursor)
        b_app.setFixedHeight(28)
        b_app.clicked.connect(lambda: os.system("spotify >/dev/null 2>&1 &"))
        linha2.addWidget(b_app)
        layout_tocando.addLayout(linha2)

        # --- YouTube (v6.3): busca sem chave de API, toca com
        # yt-dlp + mpv quando instalados; sem eles, abre no navegador.
        # Nada obrigatorio: sem yt-dlp ou sem mpv, so avisa e abre
        # os resultados no navegador em vez de quebrar.
        self._proc_yt = None
        lbl_yt_titulo = QLabel("YouTube")
        lbl_yt_titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 2}px; font-weight: bold;")
        layout_tocando.addWidget(lbl_yt_titulo)
        linha_yt = QHBoxLayout()
        linha_yt.setSpacing(6)
        self.input_yt = QLineEdit()
        self.input_yt.setPlaceholderText("Buscar no YouTube...")
        self.input_yt.setFixedHeight(28)
        self.input_yt.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; padding: 2px 8px;")
        self.input_yt.returnPressed.connect(self._buscar_youtube)
        linha_yt.addWidget(self.input_yt, stretch=1)
        b_buscar_yt = QPushButton("Buscar no YouTube")
        b_buscar_yt.setCursor(Qt.PointingHandCursor)
        b_buscar_yt.setFixedHeight(28)
        b_buscar_yt.clicked.connect(self._buscar_youtube)
        linha_yt.addWidget(b_buscar_yt)
        b_tocar_yt = QPushButton("▶ Tocar")
        b_tocar_yt.setCursor(Qt.PointingHandCursor)
        b_tocar_yt.setFixedHeight(28)
        b_tocar_yt.clicked.connect(self._tocar_youtube)
        linha_yt.addWidget(b_tocar_yt)
        b_parar_yt = QPushButton("■ Parar")
        b_parar_yt.setCursor(Qt.PointingHandCursor)
        b_parar_yt.setFixedHeight(28)
        b_parar_yt.clicked.connect(self._parar_youtube)
        linha_yt.addWidget(b_parar_yt)
        layout_tocando.addLayout(linha_yt)
        self.lbl_yt_status = QLabel("")
        self.lbl_yt_status.setWordWrap(True)
        self.lbl_yt_status.setStyleSheet(f"color: #71717a; font-size: {self.tamanho_atual - 2}px; padding: 0px 4px;")
        self.lbl_yt_status.setFixedHeight(16)
        layout_tocando.addWidget(self.lbl_yt_status)
        layout_tocando.addStretch(1)
        self.atualizar_faixa()

    # ---------- capa ----------

    def _mostrar_inicial(self, faixa=None):
        # Quadrado com a inicial do artista (ou do titulo) quando nao
        # ha capa — ou quando o download falhar.
        inicial = "♪"
        if faixa:
            for campo in ("artista", "titulo"):
                valor = (faixa.get(campo) or "").strip()
                if valor:
                    inicial = valor[0].upper()
                    break
        self.lbl_capa.setPixmap(QPixmap())
        self.lbl_capa.setText(inicial)

    def _atualizar_capa(self, faixa=None):
        url = (faixa or {}).get("arte") or ""
        if not url:
            self._mostrar_inicial(faixa)
            return
        try:
            if url.startswith("file://"):
                caminho = url[len("file://"):]
                pix = QPixmap(caminho)
            else:
                req = urllib.request.Request(url, headers={"User-Agent": "Ultron/7.10.5"})
                with urllib.request.urlopen(req, timeout=5) as resp:
                    dados = resp.read()
                if not dados:
                    raise ValueError("capa vazia")
                with open(_CAMINHO_CAPA, "wb") as f:
                    f.write(dados)
                pix = QPixmap(_CAMINHO_CAPA)
            if pix.isNull():
                raise ValueError("imagem invalida")
            self.lbl_capa.setText("")
            self.lbl_capa.setPixmap(
                pix.scaled(128, 128, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        except Exception:
            self._mostrar_inicial(faixa)

    # ---------- volume ----------

    def _volume_atual(self):
        return volume_atual_verificado()

    def _definir_volume(self, valor):
        # Verificado: player tocando primeiro, sistema
        # depois (YouTube no navegador ignora volume
        # MPRIS). Slider so reflete o que leu de volta.
        ok, onde, lido = definir_volume_verificado(valor)
        if ok and lido is not None:
            self._refletir_volume(lido)
            self.lbl_status.setText(
                "Volume %d%% (%s, conferido)."
                % (round(lido * 100),
                   "do sistema" if onde == "sistema"
                   else "do player"))
            return True
        self.lbl_status.setText(
            "Não consegui mudar o volume daqui, Senhor — "
            "nem player nem sistema aceitaram. Não fingi "
            "que mudou.")
        atual = self._volume_atual()
        if atual is not None:
            self._refletir_volume(atual)
        return False

    def _mudar_volume(self, delta):
        atual = self._volume_atual()
        if atual is None:
            atual = 0.5
        return self._definir_volume(atual + delta)

    def _refletir_volume(self, valor):
        # Atualiza slider e rotulo sem disparar valueChanged.
        self._atualizando_volume = True
        try:
            self.slider_volume.setValue(int(round(valor * 100)))
        finally:
            self._atualizando_volume = False
        self.lbl_volume.setText(f"{int(round(valor * 100))}%")

    def _volume_slider_alterado(self, valor):
        if self._atualizando_volume:
            return
        self._definir_volume(valor / 100.0)

    # ---------- faixa ----------

    def tem_playerctl(self):
        return tem_playerctl()

    def atualizar_faixa(self):
        if not tem_playerctl():
            self.lbl_faixa.setText("Sem playerctl neste PC, Senhor — por isso não enxergo a faixa. Diz \u2018instala o playerctl\u2019 que eu instalo do repositório oficial com seu sim; ou usa Spotify/YouTube aqui embaixo.")
            self.lbl_artista.setText("")
            self.lbl_status.setText("")
            self._mostrar_inicial(None)
            self.slider_volume.setEnabled(False)
            self.btn_vol_menos.setEnabled(False)
            self.btn_vol_mais.setEnabled(False)
            self.lbl_volume.setText("—")
            return ""
        self.slider_volume.setEnabled(True)
        self.btn_vol_menos.setEnabled(True)
        self.btn_vol_mais.setEnabled(True)
        faixa = obter_faixa_atual()
        if not faixa:
            self.lbl_faixa.setText("Nenhuma música tocando no momento.")
            self.lbl_artista.setText("")
            self.lbl_status.setText("")
            self._mostrar_inicial(None)
            volume = self._volume_atual()
            if volume is not None:
                self._refletir_volume(volume)
            return ""
        titulo = faixa["titulo"]
        artista = faixa.get("artista") or ""
        status = faixa.get("status") or ""
        self.lbl_faixa.setText(titulo)
        self.lbl_artista.setText(artista)
        self.lbl_status.setText(f"({status})" if status else "")
        self._atualizar_capa(faixa)
        volume = self._volume_atual()
        if volume is not None:
            self._refletir_volume(volume)
        texto = f"{titulo} — {artista}" if artista else titulo
        if status:
            texto += f"  ({status})"
        return texto

    def tocar_pausar(self):
        if tem_playerctl():
            _rodar(_args(_player_ativo(), "play-pause"))
            self.atualizar_faixa()
            return True
        return False

    def proxima(self):
        return self._trocar("proxima")

    def anterior(self):
        return self._trocar("anterior")

    def _trocar(self, direcao):
        # Em thread: conferir a troca espera um instante
        # e a tela nao pode congelar.
        import threading

        def _rodar_troca():
            ok, mensagem = trocar_faixa(direcao)
            self._troca_pronta.emit(ok, mensagem)

        threading.Thread(target=_rodar_troca,
                         daemon=True).start()
        return True

    def _ao_trocar(self, ok, mensagem):
        self.atualizar_faixa()
        self.lbl_status.setText(mensagem)

    # ---------- YouTube (v6.3) ----------

    def _url_busca_youtube(self, busca):
        return ("https://www.youtube.com/results?search_query="
                + urllib.parse.quote(busca))

    def _mostrar_pagina_musica(self, indice):
        self.paginas_musica.setCurrentIndex(int(indice))
        ativo = ("background-color: #263318; color: #a3e635; "
                 "border: 1px solid #365314; border-radius: 6px; "
                 "font-weight: bold; font-size: 11px; "
                 "padding: 2px 8px;")
        normal = ("background-color: #18191d; color: #f4f4f5; "
                  "border: 1px solid #27272a; border-radius: 6px; "
                  "font-size: 11px; padding: 2px 8px;")
        self.btn_pagina_tocando.setStyleSheet(
            ativo if indice == 0 else normal)
        self.btn_pagina_youtube.setStyleSheet(
            ativo if indice == 1 else normal)

    def abrir_youtube(self, busca=""):
        """Abre a pagina YouTube da Musica (chat/menu
        antigo). Com busca, ja mostra os resultados."""
        self._mostrar_pagina_musica(1)
        busca = str(busca or "").strip()
        if busca:
            self.input_yt.setText(busca)
            self._buscar_youtube()
        return True

    def _buscar_youtube(self):
        # Resultados DENTRO da Musica com o motor embutido
        # (v7.3.3); sem motor, fallback honesto externo.
        busca = self.input_yt.text().strip()
        if not busca:
            self.lbl_yt_status.setText("Digite o que quer buscar no YouTube.")
            return
        url = self._url_busca_youtube(busca)
        if self.mini_youtube is not None and _mini is not None \
                and _mini.motor_disponivel():
            self._mostrar_pagina_musica(1)
            if self.mini_youtube.abrir(url):
                self.lbl_yt_status.setText(
                    f"Resultados de '{busca}' aqui dentro, "
                    "na página YouTube.")
                return
        # Sem motor: nao finge — abre fora e conta.
        os.system(f"xdg-open {url} >/dev/null 2>&1 &")
        self.lbl_yt_status.setText(
            f"Sem motor embutido neste PC, abri '{busca}' "
            "no navegador externo. Pra abrir aqui dentro, "
            "diz na Conversa: preciso instalar o "
            "navegador embutido.")

    def _tocar_youtube(self):
        # Toca o audio do primeiro resultado via yt-dlp + mpv
        # (o mpv resolve o "ytdl://ytsearch1:..." com o yt-dlp do
        # PATH). Sem yt-dlp ou sem mpv, avisa e abre no navegador.
        busca = self.input_yt.text().strip()
        if not busca:
            self.lbl_yt_status.setText("Digite o que quer tocar no YouTube.")
            return
        if not tem_ytdlp() or not tem_mpv():
            faltando = []
            if not tem_ytdlp():
                faltando.append("yt-dlp")
            if not tem_mpv():
                faltando.append("mpv")
            self.lbl_yt_status.setText(
                "Falta instalar: " + " e ".join(faltando)
                + ". Instale com: sudo apt install mpv | pip install yt-dlp — abri os resultados no navegador.")
            os.system(f"xdg-open {self._url_busca_youtube(busca)} >/dev/null 2>&1 &")
            return
        self._parar_youtube()
        try:
            self._proc_yt = subprocess.Popen(
                ["mpv", "--no-video", "--title=Ultron YouTube",
                 f"ytdl://ytsearch1:{busca}"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            self.lbl_yt_status.setText(f"Tocando no YouTube: {busca}")
        except Exception:
            self.lbl_yt_status.setText(
                "Não consegui tocar aqui — abri os resultados no navegador.")
            os.system(f"xdg-open {self._url_busca_youtube(busca)} >/dev/null 2>&1 &")

    def _parar_youtube(self):
        # Para o mpv do YouTube, se estiver tocando.
        proc = getattr(self, "_proc_yt", None)
        if proc is not None:
            try:
                proc.terminate()
            except Exception:
                pass
            self._proc_yt = None
            self.lbl_yt_status.setText("YouTube parado.")
