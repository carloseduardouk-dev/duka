# olho_deus_tela.py — Ultron v7.7.8
# Tela "Olho de Deus" leve: mapa 2D esquematico
# desenhado com QPainter (nada de globo 3D
# pesado) + camadas publicas ligaveis por
# interruptor, paginadas (sem rolagem nova).
# Ideia surrupiada com credito do reel do
# @lucasvictor.ai; nenhum codigo de terceiros.
# Busca so ao abrir a tela/ligar camada ou no
# Atualizar manual, em thread, timeout curto e
# cache com idade (olho_deus.py). Governador no
# perfil leve: nao busca sozinho ao abrir (so
# cache/manual) — o Olho degrada antes dos
# olhos/camera, que nunca pausam.
# Regras: PyQt5, botoes 28 px, sem QComboBox,
# sem rolagem (so Conversa), QPainter inteiro.
import os
import threading

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor, QPainter, QPen
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
    QWidget,
)

try:
    import olho_deus as _olho
except Exception:  # pragma: no cover
    _olho = None

_PASTA = os.path.dirname(os.path.abspath(__file__))
_POR_PAGINA = 4
_ESTILO_LIGADO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")
_ESTILO_DESLIGADO = (
    "background-color: #18191d; color: #a1a1aa; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")
_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 11px; padding: 2px 8px;")

_CORES_PONTO = {
    "clima": "#4ade80", "queimadas": "#f97316",
    "mares": "#38bdf8", "satelites": "#e879f9",
    "cameras": "#facc15", "radar": "#60a5fa",
}


class MapaEsquematico(QWidget):
    """Mapa 2D esquematico (grade lat/lon +
    pontos das camadas). Nao e foto de satelite
    nem video ao vivo — e desenho leve."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(132)
        self.pontos = []  # (camada, lat, lon, rotulo)

    def definir_pontos(self, pontos):
        self.pontos = list(pontos or [])
        self.update()

    def _xy(self, lat, lon, largura, altura):
        # Equiretangular simples: lon -180..180,
        # lat 75..-60.
        x = int((float(lon) + 180.0) / 360.0
                 * largura)
        y = int((75.0 - float(lat)) / 135.0
                * altura)
        return (max(2, min(largura - 3, x)),
                max(2, min(altura - 3, y)))

    def paintEvent(self, evento):
        try:
            pintor = QPainter(self)
            largura = int(self.width())
            altura = int(self.height())
            pintor.fillRect(
                0, 0, largura, altura,
                QColor("#0b1220"))
            pintor.setPen(QPen(QColor("#1e3a5f"), 1))
            for lon in range(-180, 181, 30):
                x, _y = self._xy(0, lon, largura,
                                 altura)
                pintor.drawLine(x, 0, x, altura)
            for lat in range(-60, 76, 30):
                _x, y = self._xy(lat, 0, largura,
                                 altura)
                pintor.drawLine(0, y, largura, y)
            # America do Sul esquematica (retangulo
            # honesto, sem fingir contorno exato).
            x1, y1 = self._xy(12, -82, largura, altura)
            x2, y2 = self._xy(-56, -34, largura,
                              altura)
            pintor.setPen(QPen(QColor("#365314"), 1))
            pintor.drawRect(x1, y1, int(x2 - x1),
                            int(y2 - y1))
            for camada_id, lat, lon, rotulo \
                    in self.pontos:
                x, y = self._xy(lat, lon, largura,
                                altura)
                cor = QColor(_CORES_PONTO.get(
                    camada_id, "#f4f4f5"))
                pintor.setPen(QPen(cor, 2))
                pintor.setBrush(cor)
                pintor.drawEllipse(
                    int(x - 3), int(y - 3), 6, 6)
                if rotulo:
                    pintor.setPen(QPen(cor, 1))
                    pintor.drawText(
                        int(min(x + 5,
                                largura - 52)),
                        int(max(10, y - 4)),
                        str(rotulo)[:12])
            pintor.setPen(QPen(QColor("#71717a"), 1))
            pintor.drawText(
                6, int(altura - 6),
                "Mapa esquemático 2D — não é foto "
                "ao vivo")
            pintor.end()
        except Exception:
            pass


class TelaOlhoDeDeus(QWidget):
    """Tela do Olho de Deus leve (indice 18)."""

    _resultado = pyqtSignal(dict)

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self._pagina = 0
        self._resultados = {}
        self._buscando = False
        self.setStyleSheet(
            "background-color: #121316; "
            "color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(4)

        titulo = QLabel(
            "Olho de Deus leve — camadas públicas, "
            "Senhor")
        titulo.setStyleSheet(
            "font-size: 13px; font-weight: bold;")
        layout.addWidget(titulo)
        sub = QLabel(
            "Mapa 2D leve (sem globo 3D pesado), só "
            "fonte pública e legal, com fonte e "
            "horário. Ideia surrupiada com crédito "
            "do @lucasvictor.ai.")
        sub.setWordWrap(True)
        sub.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(sub)

        self.mapa = MapaEsquematico(self)
        layout.addWidget(self.mapa)

        self._area_linhas = QVBoxLayout()
        self._area_linhas.setSpacing(3)
        layout.addLayout(self._area_linhas)
        self.linhas = {}
        self._montar_linhas()

        rodape = QHBoxLayout()
        rodape.setSpacing(6)
        self.btn_anterior = QPushButton("Anterior")
        self.btn_proxima = QPushButton("Próxima")
        self.btn_atualizar = QPushButton("Atualizar")
        for botao in (self.btn_anterior,
                      self.btn_proxima,
                      self.btn_atualizar):
            botao.setFixedHeight(28)
            botao.setCursor(Qt.PointingHandCursor)
            botao.setStyleSheet(_ESTILO_BOTAO)
            rodape.addWidget(botao)
        self.btn_anterior.clicked.connect(
            lambda: self._trocar_pagina(-1))
        self.btn_proxima.clicked.connect(
            lambda: self._trocar_pagina(1))
        self.btn_atualizar.clicked.connect(
            lambda: self.atualizar(forcar=True))
        self.lbl_pagina = QLabel("")
        self.lbl_pagina.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        rodape.addWidget(self.lbl_pagina)
        rodape.addStretch()
        layout.addLayout(rodape)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_status)
        layout.addStretch()
        self._resultado.connect(self._ao_resultado)
        self._aplicar_pagina()

    # -- linhas das camadas --
    def _montar_linhas(self):
        if _olho is None:
            aviso = QLabel(
                "Olho de Deus não carregou nesta "
                "instalação, Senhor.")
            aviso.setWordWrap(True)
            self._area_linhas.addWidget(aviso)
            return
        for item in _olho.listar_camadas():
            linha = QHBoxLayout()
            linha.setContentsMargins(0, 0, 0, 0)
            linha.setSpacing(6)
            texto = QLabel()
            texto.setWordWrap(True)
            texto.setStyleSheet("font-size: 11px;")
            linha.addWidget(texto, stretch=1)
            botao = QPushButton()
            botao.setFixedHeight(28)
            botao.setCursor(Qt.PointingHandCursor)
            botao.clicked.connect(
                lambda _, cid=item["id"]:
                self._alternar(cid))
            linha.addWidget(botao)
            caixa = QWidget()
            caixa.setLayout(linha)
            self._area_linhas.addWidget(caixa)
            self.linhas[item["id"]] = {
                "caixa": caixa, "texto": texto,
                "botao": botao, "item": item}
        self._refrescar_linhas()

    def _refrescar_linhas(self):
        if _olho is None:
            return
        for item in _olho.listar_camadas():
            registro = self.linhas.get(item["id"])
            if registro is None:
                continue
            registro["item"] = item
            resultado = self._resultados.get(
                item["id"]) or {}
            detalhe = resultado.get("texto") or (
                "ligada — buscando ao abrir/"
                "Atualizar" if item["ligada"]
                else "desligada")
            quando = resultado.get("quando")
            registro["texto"].setText(
                "%s — fonte: %s%s\n%s"
                % (item["nome"], item["fonte"],
                   (" · atualizado às %s" % quando)
                   if quando else "",
                   detalhe))
            registro["botao"].setText(
                "Ligada" if item["ligada"]
                else "Desligada")
            registro["botao"].setStyleSheet(
                _ESTILO_LIGADO if item["ligada"]
                else _ESTILO_DESLIGADO)

    def _aplicar_pagina(self):
        ids = [c["id"] for c in _olho.CAMADAS] \
            if _olho is not None else []
        paginas = max(
            1, (len(ids) + _POR_PAGINA - 1)
            // _POR_PAGINA)
        self._pagina = max(
            0, min(self._pagina, paginas - 1))
        visiveis = set(ids[
            self._pagina * _POR_PAGINA:
            (self._pagina + 1) * _POR_PAGINA])
        for camada_id, registro in \
                self.linhas.items():
            registro["caixa"].setVisible(
                camada_id in visiveis)
        self.lbl_pagina.setText(
            "Página %d de %d"
            % (self._pagina + 1, paginas))
        self.btn_anterior.setEnabled(
            self._pagina > 0)
        self.btn_proxima.setEnabled(
            self._pagina < paginas - 1)

    def _trocar_pagina(self, delta):
        self._pagina += int(delta)
        self._aplicar_pagina()

    def _alternar(self, camada_id):
        if _olho is None:
            return
        atual = next(
            (c for c in _olho.listar_camadas()
             if c["id"] == camada_id), None)
        if atual is None:
            return
        ok, texto = _olho.definir_camada(
            camada_id, not atual["ligada"])
        self.lbl_status.setText(texto)
        self._refrescar_linhas()
        janela = self.janela_principal
        if ok and janela is not None and hasattr(
                janela, "_registrar_diario_tema"):
            try:
                janela._registrar_diario_tema(
                    "olho_de_deus", texto,
                    motivo="interruptor na tela "
                           "Olho de Deus")
            except Exception:
                pass
        if ok and not atual["ligada"]:
            self.atualizar(forcar=False,
                           so_camada=camada_id)

    # -- busca (thread, cache, governador) --
    def _governador_leve(self):
        try:
            import desempenho
            import json as _json

            def _ler():
                with open(os.path.join(
                        _PASTA, "modo_vivo.json"),
                        encoding="utf-8") as f:
                    estado = _json.load(f)
                return (estado.get("autoajustes")
                        or {}).get(
                            "radar_qualidade") \
                    == "leve"
            return bool(desempenho.cache_obter(
                "radar_leve", 60, _ler))
        except Exception:
            return False

    def ao_entrar(self):
        # v7.13.2: desativado nao busca nada.
        if _olho is not None and not \
                _olho.esta_ativado():
            self.lbl_status.setText(
                _olho._TEXTO_DESATIVADO)
            return
        self._refrescar_linhas()
        if self._governador_leve():
            self.lbl_status.setText(
                "PC em perfil leve, Senhor: o Olho "
                "não busca sozinho (seus olhos/"
                "câmera seguem sempre). Aperta "
                "Atualizar quando quiser.")
            self.atualizar(forcar=False,
                           so_cache=True)
            return
        self.atualizar(forcar=False)

    def atualizar(self, forcar=False,
                  so_camada=None, so_cache=False):
        if _olho is None or self._buscando:
            return
        if not _olho.esta_ativado():
            self.lbl_status.setText(
                _olho._TEXTO_DESATIVADO)
            return
        ligadas = [c["id"] for c in
                   _olho.listar_camadas()
                   if c["ligada"]]
        if so_camada:
            ligadas = [so_camada] \
                if so_camada in ligadas else []
        if not ligadas:
            self.lbl_status.setText(
                "Nenhuma camada ligada, Senhor.")
            return
        self._buscando = True
        self.lbl_status.setText(
            "Buscando camadas ligadas, Senhor…")

        def _trabalho():
            for camada_id in ligadas:
                try:
                    if so_cache:
                        # So cache: abridor que falha
                        # cai no guardado/confessa.
                        def _sem_rede(url, timeout):
                            raise OSError("cache")
                        resultado = _olho.buscar_camada(
                            camada_id,
                            abridor=_sem_rede)
                    else:
                        resultado = _olho.buscar_camada(
                            camada_id, forcar=forcar)
                except Exception:
                    resultado = {
                        "id": camada_id, "ok": False,
                        "texto": "Tropecei buscando, "
                                 "Senhor.",
                        "quando": "", "pontos": []}
                self._resultado.emit(resultado)
            self._resultado.emit({"id": "_fim"})

        threading.Thread(
            target=_trabalho, daemon=True,
            name="ultron-olho-deus").start()

    def _ao_resultado(self, resultado):
        if resultado.get("id") == "_fim":
            self._buscando = False
            # Nao sobrescreve recado mais novo
            # (interruptor clicado no meio).
            if self.lbl_status.text().startswith(
                    "Buscando"):
                self.lbl_status.setText(
                    "Pronto, Senhor — fonte e "
                    "horário em cada camada.")
            return
        self._resultados[resultado["id"]] = resultado
        pontos = [("clima", _olho.LAT, _olho.LON,
                   "Itaguaí")]
        for camada_id, res in \
                self._resultados.items():
            for ponto in res.get("pontos") or []:
                if camada_id == "clima":
                    continue
                pontos.append((
                    camada_id, ponto["lat"],
                    ponto["lon"],
                    ponto.get("rotulo", "")))
        self.mapa.definir_pontos(pontos)
        self._refrescar_linhas()
