# sensores_tela.py — Ultron v7.2.2
# Secao "Sensores" dentro da tela Casa: ESP32 + reed switch
# (portao/porta/geladeira) falando com o Ultron na rede local.
# Paginada por botoes, sem rolagem, sem QComboBox, botoes 28 px.
# Token mascarado; so aparece no toque explicito em "Mostrar"
# (pra ele copiar pro config.h do ESP32) e some ao sair da
# pagina. Token nunca em chat/Diario/correio/zip.
import threading

from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QLineEdit, QPushButton, QSizePolicy,
    QStackedWidget, QVBoxLayout, QWidget,
)

import sensores_casa
import sensores_firmware

ESTILO_ATIVO = ("background-color: #263318; color: #a3e635; "
                "border: 1px solid #365314; border-radius: 6px; "
                "font-weight: bold; font-size: 11px; "
                "padding: 2px 6px;")
ESTILO_NORMAL = ("background-color: #18191d; color: #f4f4f5; "
                 "border: 1px solid #27272a; border-radius: 6px; "
                 "font-size: 11px; padding: 2px 6px;")
ESTILO_CAMPO = ("background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; border-radius: 8px; "
                "padding: 4px 8px; font-size: 12px;")
NOMES_PAGINAS = ("Sensores", "Ajustes", "Como ligar")


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_NORMAL)
    return b


def _rotulo(texto, estilo="color: #a1a1aa; font-size: 11px;"):
    lbl = QLabel(texto)
    lbl.setWordWrap(True)
    lbl.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
    lbl.setMinimumWidth(0)
    lbl.setStyleSheet(estilo)
    return lbl


class SecaoSensores(QWidget):
    firmware_pronto = pyqtSignal(str)

    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.tamanho_atual = int(tamanho_padrao or 13)
        self.pagina_atual = 0
        self.selecionado = "portao"
        self._confirmar_regenerar = False
        self._token_visivel = False
        self.firmware_pronto.connect(self._mostrar_status)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)

        self.lbl_estado = _rotulo(
            "", "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_estado)

        self.pilhas = QStackedWidget()
        layout.addWidget(self.pilhas, stretch=1)
        self.pilhas.addWidget(self._pagina_lista())
        self.pilhas.addWidget(self._pagina_ajustes())
        self.pilhas.addWidget(self._pagina_como_ligar())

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

        self.lbl_status = _rotulo(
            "", "color: #f4f4f5; font-size: 11px;")
        layout.addWidget(self.lbl_status)

        # Atualiza a lista sem apagar o que ele esta digitando
        # (so rotulos; campo de nome nunca e reescrito aqui).
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._atualizar_lista)
        self._timer.start(5000)
        self._paginar(0)
        self.ao_entrar()

    # -------------------------------------------------- servico --
    def _servico(self):
        return sensores_casa.obter_servico()

    def _cfg(self):
        return self._servico().motor.cfg

    def ao_entrar(self):
        self._confirmar_regenerar = False
        self._esconder_token()
        self._atualizar_lista()
        self._pintar_ajustes()

    def _mostrar_status(self, texto):
        self.lbl_status.setText(texto)

    def _paginar(self, delta):
        self.pagina_atual = max(
            0, min(len(NOMES_PAGINAS) - 1,
                   self.pagina_atual + int(delta)))
        self.pilhas.setCurrentIndex(self.pagina_atual)
        self.lbl_pagina.setText(
            "%s — página %d de %d" % (
                NOMES_PAGINAS[self.pagina_atual],
                self.pagina_atual + 1, len(NOMES_PAGINAS)))
        if self.pagina_atual != 1:
            self._esconder_token()
            self._confirmar_regenerar = False
        self._atualizar_lista()
        self._pintar_ajustes()

    # ---------------------------------------------- pagina lista --
    def _pagina_lista(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        self.lbl_lista = _rotulo(
            "", "color: #f4f4f5; font-size: 12px;")
        self.lbl_lista.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.lbl_lista.setFixedHeight(118)
        layout.addWidget(self.lbl_lista)

        self.linha_sensores = QHBoxLayout()
        self.linha_sensores.setSpacing(4)
        layout.addLayout(self.linha_sensores)
        self.botoes_sensor = {}

        linha_nome = QHBoxLayout()
        linha_nome.setSpacing(4)
        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText(
            "Nome do sensor selecionado (ex.: Portão da frente)")
        self.input_nome.setFixedHeight(28)
        self.input_nome.setStyleSheet(ESTILO_CAMPO)
        linha_nome.addWidget(self.input_nome, stretch=1)
        self.btn_renomear = _botao("Renomear")
        self.btn_renomear.clicked.connect(self._renomear)
        linha_nome.addWidget(self.btn_renomear)
        self.btn_critico = _botao("Crítico: não")
        self.btn_critico.clicked.connect(self._alternar_critico)
        linha_nome.addWidget(self.btn_critico)
        layout.addLayout(linha_nome)

        linha_limite = QHBoxLayout()
        linha_limite.setSpacing(4)
        self.lbl_limite = _rotulo("")
        linha_limite.addWidget(self.lbl_limite, stretch=1)
        self.btn_limite_menos = _botao("−1 min")
        self.btn_limite_menos.clicked.connect(
            lambda: self._mudar_limite(-1))
        self.btn_limite_mais = _botao("+1 min")
        self.btn_limite_mais.clicked.connect(
            lambda: self._mudar_limite(1))
        self.btn_silenciar = _botao("Silenciar 1 h")
        self.btn_silenciar.clicked.connect(self._silenciar)
        for b in (self.btn_limite_menos, self.btn_limite_mais,
                  self.btn_silenciar):
            linha_limite.addWidget(b)
        layout.addLayout(linha_limite)
        layout.addStretch()
        return pagina

    def _atualizar_lista(self):
        try:
            servico = self._servico()
            motor = servico.motor
            cfg = motor.cfg
            if servico.ouvindo:
                estado = ("Ouvindo os sensores na rede local "
                          "(porta %s). Abriu, eu aviso na "
                          "Conversa e no Telegram."
                          % cfg.get("porta"))
            elif not cfg.get("ligado"):
                estado = ("Sensores desligados aqui — liga na "
                          "página Ajustes pra eu ouvir o ESP32.")
            else:
                estado = ("Não estou ouvindo agora: %s."
                          % (servico.erro or "serviço parado"))
            if motor.ultimo_ha_texto:
                estado += " " + motor.ultimo_ha_texto
            self.lbl_estado.setText(estado)

            itens = motor.lista()
            linhas = []
            for item in itens:
                if not item["estado"]:
                    linhas.append(
                        "• %s: ainda sem sinal (ESP32 não "
                        "falou comigo)." % item["nome"])
                else:
                    linhas.append(
                        "• %s: %s há %s — último sinal de "
                        "vida há %s%s%s." % (
                            item["nome"],
                            item["estado"].upper(),
                            sensores_casa._fmt_duracao(
                                item["desde_s"]),
                            sensores_casa._fmt_duracao(
                                item["ultimo_sinal_s"] or 0),
                            " ⚠️ sem responder" if item["sumiu"]
                            else "",
                            " (silenciado)" if item["silenciado"]
                            else ""))
            self.lbl_lista.setText("\n".join(linhas))

            # Botoes de selecao (reconstruidos se a lista mudar).
            ids = [i["id"] for i in itens]
            if ids != list(self.botoes_sensor.keys()):
                for botao in self.botoes_sensor.values():
                    self.linha_sensores.removeWidget(botao)
                    botao.deleteLater()
                self.botoes_sensor = {}
                for item in itens:
                    b = _botao(item["nome"])
                    b.clicked.connect(
                        lambda _c=False, sid=item["id"]:
                        self._selecionar(sid))
                    self.linha_sensores.addWidget(b)
                    self.botoes_sensor[item["id"]] = b
            if self.selecionado not in ids and ids:
                self.selecionado = ids[0]
            for sid, botao in self.botoes_sensor.items():
                botao.setStyleSheet(
                    ESTILO_ATIVO if sid == self.selecionado
                    else ESTILO_NORMAL)
            escolhido = next(
                (i for i in itens if i["id"] == self.selecionado),
                None)
            if escolhido:
                self.btn_critico.setText(
                    "Crítico: %s" % ("sim" if escolhido["critico"]
                                     else "não"))
                self.btn_critico.setStyleSheet(
                    ESTILO_ATIVO if escolhido["critico"]
                    else ESTILO_NORMAL)
                self.lbl_limite.setText(
                    "Repetir aviso se %s ficar aberto além de "
                    "%d min:" % (escolhido["nome"].lower(),
                                 escolhido["limite_min"]))
        except Exception:
            self.lbl_estado.setText(
                "Tropecei lendo os sensores, Senhor — a Casa "
                "continua de pé. Me manda um print.")

    def _selecionar(self, sid):
        self.selecionado = sid
        self.input_nome.clear()
        self._atualizar_lista()

    def _definicao_selecionada(self):
        for sensor in self._cfg().get("sensores") or []:
            if sensor["id"] == self.selecionado:
                return sensor
        return None

    def _salvar_cfg(self, texto):
        sensores_casa.salvar_config(self._cfg())
        self._servico().recarregar_config()
        self.lbl_status.setText(texto)
        self._atualizar_lista()
        self._pintar_ajustes()

    def _renomear(self):
        nome = self.input_nome.text().strip()
        definicao = self._definicao_selecionada()
        if not nome or definicao is None:
            self.lbl_status.setText(
                "Escreve o nome novo e aperta Renomear, Senhor.")
            return
        definicao["nome"] = nome[:40]
        self.input_nome.clear()
        self._salvar_cfg("Sensor renomeado pra '%s', Senhor."
                         % definicao["nome"])

    def _alternar_critico(self):
        definicao = self._definicao_selecionada()
        if definicao is None:
            return
        definicao["critico"] = not definicao.get("critico")
        self._salvar_cfg(
            "%s %s crítico — %s." % (
                definicao["nome"],
                "agora é" if definicao["critico"] else
                "não é mais",
                "fura o silêncio ao abrir" if
                definicao["critico"] else
                "respeita o horário de silêncio"))

    def _mudar_limite(self, delta):
        definicao = self._definicao_selecionada()
        if definicao is None:
            return
        atual = int(definicao.get("limite_min") or
                    self._cfg().get("limite_aberto_min") or 5)
        definicao["limite_min"] = max(1, min(240, atual + delta))
        self._salvar_cfg(
            "Se %s ficar aberto além de %d min, repito o "
            "aviso, Senhor." % (definicao["nome"].lower(),
                                definicao["limite_min"]))

    def _silenciar(self):
        _ok, texto = self._servico().motor.silenciar(
            self.selecionado, minutos=60)
        self.lbl_status.setText(texto)
        self._atualizar_lista()

    # -------------------------------------------- pagina ajustes --
    def _pagina_ajustes(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)

        linha_servidor = QHBoxLayout()
        linha_servidor.setSpacing(4)
        self.btn_ligado = _botao("Ouvir sensores: ligado")
        self.btn_ligado.clicked.connect(self._alternar_ligado)
        self.lbl_porta = _rotulo("")
        self.btn_porta_menos = _botao("Porta −1")
        self.btn_porta_menos.clicked.connect(
            lambda: self._mudar_porta(-1))
        self.btn_porta_mais = _botao("Porta +1")
        self.btn_porta_mais.clicked.connect(
            lambda: self._mudar_porta(1))
        for b in (self.btn_ligado, self.btn_porta_menos,
                  self.btn_porta_mais):
            linha_servidor.addWidget(b)
        linha_servidor.addWidget(self.lbl_porta, stretch=1)
        layout.addLayout(linha_servidor)

        linha_silencio = QHBoxLayout()
        linha_silencio.setSpacing(4)
        self.btn_silencio = _botao("Silêncio: ligado")
        self.btn_silencio.clicked.connect(
            self._alternar_silencio)
        self.lbl_silencio = _rotulo("")
        self.btn_sil_inicio = _botao("Início +1h")
        self.btn_sil_inicio.clicked.connect(
            lambda: self._mudar_silencio("silencio_inicio"))
        self.btn_sil_fim = _botao("Fim +1h")
        self.btn_sil_fim.clicked.connect(
            lambda: self._mudar_silencio("silencio_fim"))
        for b in (self.btn_silencio, self.btn_sil_inicio,
                  self.btn_sil_fim):
            linha_silencio.addWidget(b)
        linha_silencio.addWidget(self.lbl_silencio, stretch=1)
        layout.addLayout(linha_silencio)

        self.lbl_token = _rotulo(
            "", "color: #fbbf24; font-size: 11px;")
        layout.addWidget(self.lbl_token)
        linha_token = QHBoxLayout()
        linha_token.setSpacing(4)
        self.input_token = QLineEdit()
        self.input_token.setReadOnly(True)
        self.input_token.setFixedHeight(28)
        self.input_token.setStyleSheet(ESTILO_CAMPO)
        self.input_token.setEchoMode(QLineEdit.Password)
        linha_token.addWidget(self.input_token, stretch=1)
        self.btn_mostrar_token = _botao("Mostrar")
        self.btn_mostrar_token.clicked.connect(
            self._alternar_token_visivel)
        linha_token.addWidget(self.btn_mostrar_token)
        self.btn_regenerar = _botao("Regenerar token")
        self.btn_regenerar.clicked.connect(self._regenerar)
        linha_token.addWidget(self.btn_regenerar)
        layout.addLayout(linha_token)

        self.lbl_ha = _rotulo("")
        layout.addWidget(self.lbl_ha)
        linha_ha = QHBoxLayout()
        linha_ha.setSpacing(4)
        self.btn_ha = _botao("Publicar no HA: ligado")
        self.btn_ha.clicked.connect(self._alternar_ha)
        linha_ha.addWidget(self.btn_ha)
        linha_ha.addStretch()
        layout.addLayout(linha_ha)
        layout.addStretch()
        return pagina

    def _pintar_ajustes(self):
        try:
            cfg = self._cfg()
            self.btn_ligado.setText(
                "Ouvir sensores: %s" % (
                    "ligado" if cfg.get("ligado") else "desligado"))
            self.btn_ligado.setStyleSheet(
                ESTILO_ATIVO if cfg.get("ligado") else ESTILO_NORMAL)
            self.lbl_porta.setText(
                "Porta %s (rede local, com token)"
                % cfg.get("porta"))
            self.btn_silencio.setText(
                "Silêncio: %s" % (
                    "ligado" if cfg.get("silencio_ligado")
                    else "desligado"))
            self.btn_silencio.setStyleSheet(
                ESTILO_ATIVO if cfg.get("silencio_ligado")
                else ESTILO_NORMAL)
            self.lbl_silencio.setText(
                "das %dh às %dh (crítico fura)" % (
                    int(cfg.get("silencio_inicio") or 22),
                    int(cfg.get("silencio_fim") or 7)))
            self.lbl_token.setText(
                "Token dos sensores (só neste PC; copia pro "
                "config.h do ESP32, nunca no chat):")
            if not self._token_visivel:
                self.input_token.setText(
                    sensores_casa.token_mascarado())
                self.input_token.setEchoMode(QLineEdit.Password)
            self.btn_regenerar.setText(
                "Confirmar regenerar?" if
                self._confirmar_regenerar else "Regenerar token")
            self.btn_ha.setText(
                "Publicar no HA: %s" % (
                    "ligado" if cfg.get("publicar_ha")
                    else "desligado"))
            self.btn_ha.setStyleSheet(
                ESTILO_ATIVO if cfg.get("publicar_ha")
                else ESTILO_NORMAL)
            self.lbl_ha.setText(
                "Home Assistant: %s" % (
                    self._servico().motor.ultimo_ha_texto or
                    "publico o estado lá se o HA estiver "
                    "configurado na página Home Assistant; "
                    "sem HA, fica só aqui, sem fingir."))
        except Exception:
            pass

    def _alternar_ligado(self):
        cfg = self._cfg()
        cfg["ligado"] = not cfg.get("ligado")
        sensores_casa.salvar_config(cfg)
        servico = self._servico()
        if cfg["ligado"]:
            ok = servico.reiniciar()
            texto = ("Ouvindo os sensores na porta %s, Senhor."
                     % cfg.get("porta")) if ok else (
                "Não consegui ouvir: %s." % servico.erro)
        else:
            servico.parar()
            servico.recarregar_config()
            texto = ("Parei de ouvir os sensores, Senhor — "
                     "nenhum aviso sai até religar aqui.")
        self.lbl_status.setText(texto)
        self._atualizar_lista()
        self._pintar_ajustes()

    def _mudar_porta(self, delta):
        cfg = self._cfg()
        cfg["porta"] = max(1024, min(
            65535, int(cfg.get("porta") or 8770) + delta))
        sensores_casa.salvar_config(cfg)
        servico = self._servico()
        ok = servico.reiniciar() if cfg.get("ligado") else True
        self.lbl_status.setText(
            "Porta agora é %s, Carlos%s — lembra de ajustar "
            "ULTRON_PORTA no config.h do ESP32." % (
                cfg["porta"],
                "" if ok else " (mas não consegui abrir: %s)"
                % servico.erro))
        self._atualizar_lista()
        self._pintar_ajustes()

    def _alternar_silencio(self):
        cfg = self._cfg()
        cfg["silencio_ligado"] = not cfg.get("silencio_ligado")
        self._salvar_cfg(
            "Silêncio %s, Senhor." % (
                "ligado das %dh às %dh" % (
                    int(cfg.get("silencio_inicio") or 22),
                    int(cfg.get("silencio_fim") or 7))
                if cfg["silencio_ligado"] else "desligado"))

    def _mudar_silencio(self, chave):
        cfg = self._cfg()
        cfg[chave] = (int(cfg.get(chave) or 0) + 1) % 24
        self._salvar_cfg(
            "Silêncio das %dh às %dh, Senhor (crítico fura)."
            % (int(cfg.get("silencio_inicio") or 22),
               int(cfg.get("silencio_fim") or 7)))

    def _esconder_token(self):
        self._token_visivel = False
        if hasattr(self, "input_token"):
            self.input_token.setEchoMode(QLineEdit.Password)
            self.input_token.setText(
                sensores_casa.token_mascarado())
            self.btn_mostrar_token.setText("Mostrar")

    def _alternar_token_visivel(self):
        if self._token_visivel:
            self._esconder_token()
            return
        # Revela so aqui, no toque dele, pra copiar pro
        # config.h. Some ao trocar de pagina/sair da secao.
        token = str(self._cfg().get("token") or "")
        self._token_visivel = True
        self.input_token.setEchoMode(QLineEdit.Normal)
        self.input_token.setText(token)
        self.input_token.selectAll()
        self.btn_mostrar_token.setText("Ocultar")
        self.lbl_status.setText(
            "Token à mostra só aqui, Senhor — copia pro "
            "config.h do ESP32 e aperta Ocultar. Nunca no chat.")

    def _regenerar(self):
        if not self._confirmar_regenerar:
            self._confirmar_regenerar = True
            self._pintar_ajustes()
            self.lbl_status.setText(
                "Regenerar troca o token e os ESP32 param de "
                "ser aceitos até você atualizar o config.h "
                "deles. Aperta de novo pra confirmar.")
            return
        self._confirmar_regenerar = False
        sensores_casa.regenerar_token()
        self._esconder_token()
        self.lbl_status.setText(
            "Token novo gerado e guardado só aqui, Senhor — "
            "o velho não vale mais. Atualiza o config.h de "
            "cada ESP32.")
        self._pintar_ajustes()

    def _alternar_ha(self):
        cfg = self._cfg()
        cfg["publicar_ha"] = not cfg.get("publicar_ha")
        self._salvar_cfg(
            "Publicar no Home Assistant: %s, Senhor." % (
                "ligado (só se ele estiver configurado)"
                if cfg["publicar_ha"] else "desligado"))

    # ------------------------------------------ pagina como ligar --
    def _pagina_como_ligar(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        texto = _rotulo(
            "Peças: ESP32 DevKit, reed switch magnético com "
            "ímã, cabos jumper, fonte/cabo USB 5V e caixinha "
            "(opcional). Ligação: reed no GPIO 27 + GND "
            "(pull-up interno), ímã na parte que move. Só USB "
            "5V — nada de motor nem rede elétrica.\n"
            "Gravar: Arduino IDE → placa ESP32 Dev Module → "
            "copia config.exemplo.h pra config.h, preenche "
            "Wi-Fi, IP deste PC, porta e o token (página "
            "Ajustes) só lá → Carregar. Passo a passo completo "
            "no LEIA-ME-SENSORES.md do firmware.\n"
            "No chat: 'o portão tá aberto?', 'como estão os "
            "sensores?', 'silencia sensor portão'.",
            "color: #f4f4f5; font-size: 11px;")
        texto.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        layout.addWidget(texto)
        linha = QHBoxLayout()
        linha.setSpacing(4)
        self.btn_firmware = _botao("Salvar firmware na minha pasta")
        self.btn_firmware.clicked.connect(self._salvar_firmware)
        linha.addWidget(self.btn_firmware)
        linha.addStretch()
        layout.addLayout(linha)
        layout.addStretch()
        return pagina

    def _salvar_firmware(self):
        def _rodar():
            _ok, texto = sensores_firmware.salvar_firmware()
            self.firmware_pronto.emit(texto)
        threading.Thread(target=_rodar, daemon=True).start()
