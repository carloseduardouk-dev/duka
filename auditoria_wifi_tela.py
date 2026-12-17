# auditoria_wifi_tela.py — Ultron v7.2.1
# Secao "Auditoria Wi-Fi" dentro da tela Casa: auditor
# defensivo da rede do Carlos, integrado a vigia Wi-Fi.
# Trava de escopo NA TELA: so audita rede marcada "minha
# rede" + confirmacao tocada aqui. Sem rolagem (resultado
# paginado por botoes), sem QComboBox, botoes de 28 px.
# Ataque nao mora aqui; wifit3 so o externo oficial que ele
# instalou, com aviso, sem alvo passado por nos.
import threading

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy,
)
from PyQt5.QtCore import Qt, pyqtSignal

import auditoria_wifi

ESTILO_ATIVO = ("background-color: #263318; color: #a3e635; "
                "border: 1px solid #365314; border-radius: 6px; "
                "font-weight: bold; font-size: 11px; "
                "padding: 2px 6px;")
ESTILO_NORMAL = ("background-color: #18191d; color: #f4f4f5; "
                 "border: 1px solid #27272a; border-radius: 6px; "
                 "font-size: 11px; padding: 2px 6px;")
LINHAS_POR_PAGINA = 11


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_NORMAL)
    return b


def _rotulo(texto, estilo="color: #a1a1aa; font-size: 11px;"):
    lbl = QLabel(texto)
    lbl.setWordWrap(True)
    lbl.setSizePolicy(QSizePolicy.Ignored,
                      QSizePolicy.Preferred)
    lbl.setMinimumWidth(0)
    lbl.setStyleSheet(estilo)
    return lbl


class SecaoAuditoriaWifi(QWidget):
    resultado_pronto = pyqtSignal(str)
    estado_pronto = pyqtSignal(str)

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.tamanho_atual = int(tamanho_padrao or 13)
        self.confirmado = False
        self.paginas = []
        self.pagina_atual = 0
        self._ocupado = False
        self.resultado_pronto.connect(self._mostrar_resultado)
        self.estado_pronto.connect(self._mostrar_estado)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)

        self.lbl_trava = _rotulo(
            auditoria_wifi.TRAVA_ESCOPO,
            "color: #fbbf24; font-size: 11px;")
        layout.addWidget(self.lbl_trava)
        self.lbl_estado = _rotulo(
            "", "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_estado)

        linha1 = QHBoxLayout()
        linha1.setSpacing(4)
        self.btn_marcar = _botao("Marcar esta como minha rede")
        self.btn_marcar.clicked.connect(self._marcar)
        self.btn_confirmar = _botao("Confirmo: é minha rede")
        self.btn_confirmar.clicked.connect(
            self._alternar_confirmacao)
        self.btn_auditar = _botao("Auditar minha rede")
        self.btn_auditar.clicked.connect(self._auditar)
        for b in (self.btn_marcar, self.btn_confirmar,
                  self.btn_auditar):
            linha1.addWidget(b)
        layout.addLayout(linha1)

        linha2 = QHBoxLayout()
        linha2.setSpacing(4)
        self.btn_adaptador = _botao("Adaptador USB")
        self.btn_adaptador.clicked.connect(self._adaptador)
        self.btn_wifit3 = _botao("wifit3 externo (estudo)")
        self.btn_wifit3.clicked.connect(self._wifit3)
        self.btn_carta = _botao("Mandar resumo pra Muse")
        self.btn_carta.clicked.connect(self._carta)
        for b in (self.btn_adaptador, self.btn_wifit3,
                  self.btn_carta):
            linha2.addWidget(b)
        layout.addLayout(linha2)

        self.lbl_resultado = _rotulo(
            "Marca sua rede, confirma e aperta \"Auditar "
            "minha rede\" — eu leio o que o sistema já "
            "enxerga (WPA2/WPA3, WPS, PMF, canal, sinal, "
            "roteador) e te passo nota + correções em "
            "ordem. Senha eu nunca peço nem leio.",
            "color: #f4f4f5; font-size: 11px;")
        self.lbl_resultado.setAlignment(
            Qt.AlignTop | Qt.AlignLeft)
        self.lbl_resultado.setFixedHeight(168)
        layout.addWidget(self.lbl_resultado)

        linha_paginas = QHBoxLayout()
        linha_paginas.setSpacing(4)
        self.btn_anterior = _botao("Anterior")
        self.btn_anterior.clicked.connect(
            lambda: self._paginar(-1))
        self.lbl_pagina = _rotulo("")
        self.lbl_pagina.setAlignment(Qt.AlignCenter)
        self.btn_proxima = _botao("Próxima")
        self.btn_proxima.clicked.connect(
            lambda: self._paginar(1))
        linha_paginas.addWidget(self.btn_anterior)
        linha_paginas.addWidget(self.lbl_pagina, stretch=1)
        linha_paginas.addWidget(self.btn_proxima)
        layout.addLayout(linha_paginas)
        layout.addStretch()
        self._atualizar_estado_local()

    # ------------------------------------------------ estado --
    def _atualizar_estado_local(self):
        # Sem rede ao abrir: so config local + vigia local.
        cfg = auditoria_wifi.carregar_config()
        if cfg["ssid"]:
            texto = ("Rede marcada como sua: \"%s\". %s"
                     % (cfg["ssid"],
                        "Confirmação ligada — pode auditar."
                        if self.confirmado else
                        "Toca em \"Confirmo: é minha "
                        "rede\" antes de auditar."))
        else:
            texto = ("Nenhuma rede marcada como sua ainda "
                     "— conecta no seu Wi-Fi e toca em "
                     "\"Marcar esta como minha rede\".")
        vigia = auditoria_wifi._resumo_vigia()
        if vigia:
            texto += " " + vigia
        self.lbl_estado.setText(texto)

    def ao_entrar(self):
        self._atualizar_estado_local()

    def _mostrar_estado(self, texto):
        self._ocupado = False
        self.lbl_estado.setText(texto)
        self._pintar_confirmacao()

    def _mostrar_resultado(self, texto):
        self._ocupado = False
        linhas = []
        for linha in (texto or "").splitlines():
            # Linha longa quebra em pedacos pra pagina nao
            # vazar da caixinha sem rolagem.
            while len(linha) > 92:
                corte = linha.rfind(" ", 0, 92)
                if corte <= 0:
                    corte = 92
                linhas.append(linha[:corte])
                linha = "   " + linha[corte:].strip()
            linhas.append(linha)
        self.paginas = [
            "\n".join(linhas[i:i + LINHAS_POR_PAGINA])
            for i in range(0, len(linhas),
                           LINHAS_POR_PAGINA)] or [""]
        self.pagina_atual = 0
        self._pintar_pagina()

    def _pintar_pagina(self):
        if not self.paginas:
            return
        self.lbl_resultado.setText(
            self.paginas[self.pagina_atual])
        self.lbl_pagina.setText(
            "Página %d de %d" % (self.pagina_atual + 1,
                                 len(self.paginas))
            if len(self.paginas) > 1 else "")

    def _paginar(self, delta):
        if not self.paginas:
            return
        self.pagina_atual = max(
            0, min(len(self.paginas) - 1,
                   self.pagina_atual + delta))
        self._pintar_pagina()

    def _pintar_confirmacao(self):
        self.btn_confirmar.setStyleSheet(
            ESTILO_ATIVO if self.confirmado
            else ESTILO_NORMAL)

    def _alternar_confirmacao(self):
        self.confirmado = not self.confirmado
        self._pintar_confirmacao()
        self._atualizar_estado_local()

    # ------------------------------------------------- acoes --
    def _rodar_em_thread(self, funcao, destino):
        if self._ocupado:
            return
        self._ocupado = True

        def _rodar():
            try:
                texto = funcao()
            except Exception:
                texto = ("Tropecei aqui dentro, Senhor — "
                         "nada foi auditado nem mandado. "
                         "Tenta de novo.")
            destino.emit(texto)

        threading.Thread(target=_rodar, daemon=True).start()

    def _marcar(self):
        self.lbl_estado.setText(
            "Olhando em qual rede este PC tá conectado...")

        def _fazer():
            resultado = auditoria_wifi.marcar_minha_rede()
            return resultado["texto"]

        self._rodar_em_thread(_fazer, self.estado_pronto)

    def _auditar(self):
        if not self.confirmado:
            # Trava na tela: sem confirmacao, nem chama o
            # motor — a recusa e visivel aqui mesmo.
            cfg = auditoria_wifi.carregar_config()
            self._mostrar_resultado(
                "Trava de escopo, Senhor: %s Toca em "
                "\"Confirmo: é minha rede\" primeiro — sem "
                "confirmação eu não audito rede nenhuma."
                % ("sua rede marcada é \"%s\"." % cfg["ssid"]
                   if cfg["ssid"] else
                   "nenhuma rede marcada como sua ainda; "
                   "marca a sua primeiro."))
            return
        self.lbl_estado.setText(
            "Auditando sua rede (leitura passiva do que o "
            "sistema já enxerga)...")
        confirmado = self.confirmado

        def _fazer():
            resultado = auditoria_wifi.auditar(
                confirmado=confirmado)
            return resultado["texto"]

        self._rodar_em_thread(_fazer,
                              self.resultado_pronto)

    def _adaptador(self):
        self.lbl_estado.setText(
            "Conferindo adaptadores que o sistema "
            "reconhece...")

        def _fazer():
            return auditoria_wifi.texto_adaptador()

        self._rodar_em_thread(_fazer,
                              self.resultado_pronto)

    def _wifit3(self):
        # Primeiro toque: aviso + estado. Com confirmacao
        # ligada, abre o externo (sem alvo nosso).
        confirmado = self.confirmado

        def _fazer():
            resultado = auditoria_wifi.abrir_wifit3_externo(
                confirmado=confirmado)
            return resultado["texto"]

        self._rodar_em_thread(_fazer,
                              self.resultado_pronto)

    def _carta(self):
        self.lbl_estado.setText(
            "Escrevendo o resumo pra Muse (sem senha, sem "
            "nome de vizinha)...")

        def _fazer():
            return auditoria_wifi.mandar_carta()

        self._rodar_em_thread(_fazer,
                              self.resultado_pronto)
