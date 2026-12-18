# casa_tela.py — Ultron v7.10.5 (base v7.10.4)
# v7.10.5: Casa > TVs pre-preenche IP/porta da
# reserva (192.168.2.113:44245 da foto dele,
# depuracao ativa; 45241 aposentada) e o campo
# mascarado segue limpando ao apertar.
# v7.10.3: Casa > TVs mostra media+remote/apps
# anunciados e ganha pareamento da RESERVA ADB
# do quarto (IP/porta/codigo mascarado, limpa ao
# apertar, nunca guardado); caminho normal segue
# o assistente da casa anunciado, ADB confessado.
# v7.7.4: Casa > TVs = quarto (Philips) e sala
# (Roku) so pelo assistente da casa, estado/apps
# anunciados, botoes 28px; sem campo de codigo/
# IP/porta direto. Interruptor da descoberta
# propria (pausada por padrao; retomar pede 2o
# toque de confirmacao) ao lado da leitura do HA.
# v7.6.8: varredura HA sempre ligada (interruptor),
# 'O que voce aprendeu da casa?' e mao trabalhando
# (ultima acao conferida + conexao com hora).
# v7.6.6: botao Abrir app sem select_source cru
# (erro 400): ADB pareado primeiro, HA validado
# (casa_ha.abrir_app_tv).
# v7.5.2: botoes da TV rodam em thread (reconectar +
# confirmar efeito leva segundos, sem travar a tela),
# IP/porta dos campos valem pro comando, falha real
# manda relatorio pra Muse no correio e a frase
# curta entra no rotulo; vocativo sempre Senhor.
# v7.5.1 (print do Senhor): HA abre sem porta no
# navegador (porta 80) e o Ultron forcava 8123.
# Sem porta digitada, tento 80 e 8123, guardo a
# que responder e mostro aqui a ultima que
# respondeu. Porta digitada continua mandando.
# v7.4.7 (bug real, Senhor): Casa > TV Philips ganhou
# campo do codigo Wi-Fi de 6 digitos (mascarado, limpa
# ao apertar, nunca guardado) + botao Parear com
# codigo (adb pair IP:porta codigo, depois connect,
# em thread). IP/porta editaveis mantidos.
# v7.3.5: secao Mapa da familia (quem eu vejo, vincular
# entidade, lugares salvos/aprendidos, avisos so no
# Telegram, abrir Google Maps no navegador dele, guia
# Companion/OwnTracks). Sem rolagem, botoes 28 px.
# v7.3.1: Home Assistant vivo — endereco pre-preenchido
# 192.168.2.114 editavel (sem porta digitada, tento
# 80 e 8123 ao conectar e guardo a que responder;
# campo dele nao e reescrito), testar conexao, token
# so no cofre, sub-aba Entidades paginada (estado
# real, ligar/desligar/volume/pausar/tocar/abrir app/
# mandar midia com confirmacao, nome/area editaveis),
# rede sempre em thread com cache.
# v7.2.6: secao TV Philips (descoberta, nome editavel,
# pareamento ADB guiado, standby honesto, sem HDMI-CEC).
# v7.2.2: secao "Sensores" (sensores_tela.py) — ESP32 + reed
# switch no portao/porta/geladeira avisando Conversa+Telegram.
# v7.2.1: secao "Auditoria Wi-Fi" (auditoria_wifi_tela.py)
# dentro da Casa, alternando por botoes com o Home
# Assistant — auditor defensivo so da rede marcada e
# confirmada, integrado a vigia Wi-Fi.
# Tela Casa: secao pronta pro Home Assistant (HAOS no
# all-in-one). Cena "Cheguei" configuravel por botoes, token
# so em campo mascarado local, decisao por sinais testavel
# aqui mesmo. Sem HA: texto honesto, nada finge que acendeu.
# Sem rolagem, sem QComboBox, botoes de 28 px.
import threading

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
    QPushButton, QLineEdit, QStackedWidget,
)
from PyQt5.QtCore import Qt, pyqtSignal

import casa_ha
try:
    import mapa_familia
except Exception:
    mapa_familia = None
try:
    from auditoria_wifi_tela import SecaoAuditoriaWifi
except Exception:
    SecaoAuditoriaWifi = None
try:
    from sensores_tela import SecaoSensores
except Exception:
    SecaoSensores = None
try:
    from tailscale_tela import CartaoTailscale
except Exception:
    CartaoTailscale = None

ESTILO_ATIVO = ("background-color: #263318; color: #a3e635; "
                "border: 1px solid #365314; border-radius: 6px; "
                "font-weight: bold; font-size: 12px; "
                "padding: 2px 6px;")
ESTILO_NORMAL = ("background-color: #18191d; color: #f4f4f5; "
                 "border: 1px solid #27272a; border-radius: 6px; "
                 "font-size: 12px; padding: 2px 6px;")
ESTILO_CAMPO = ("background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; border-radius: 8px; "
                "padding: 4px 8px; font-size: 12px;")


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_NORMAL)
    return b


def _campo(placeholder, mascarado=False):
    campo = QLineEdit()
    campo.setPlaceholderText(placeholder)
    campo.setFixedHeight(28)
    campo.setStyleSheet(ESTILO_CAMPO)
    if mascarado:
        campo.setEchoMode(QLineEdit.Password)
    return campo


class TelaCasa(QWidget):
    estado_pronto = pyqtSignal(str)
    entidades_pronta = pyqtSignal(str)
    ent_status_pronto = pyqtSignal(str)
    casa_aviso = pyqtSignal(str)
    mapa_pronto = pyqtSignal(str)
    tv_pronto = pyqtSignal(str)

    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.tamanho_atual = int(tamanho_padrao or 13)
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        self.cfg = casa_ha.carregar_config()
        self.sinais_teste = {"celular_no_wifi": False,
                             "rosto_conhecido": False}
        self.estado_pronto.connect(self._mostrar_estado)
        self.entidades_pronta.connect(
            self._ao_entidades_pronta)
        self.ent_status_pronto.connect(self._ao_ent_status)
        self.casa_aviso.connect(self._ao_casa_aviso)
        self.mapa_pronto.connect(self._ao_mapa_pronto)
        self.tv_pronto.connect(self._ao_tv_pronto)
        self._mapa_candidatos = {}

        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 4, 6, 4)
        layout.setSpacing(8)
        titulo = QLabel("Casa")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 3))
        layout.addWidget(titulo)
        # v7.2.1: duas secoes, botoes pequenos, sem rolagem.
        linha_secoes = QHBoxLayout()
        linha_secoes.setSpacing(6)
        self.btn_secao_ha = _botao("Home Assistant")
        self.btn_secao_ha.clicked.connect(
            lambda: self._mostrar_secao(0))
        self.btn_secao_wifi = _botao("Auditoria Wi-Fi")
        self.btn_secao_wifi.clicked.connect(
            lambda: self._mostrar_secao(1))
        self.btn_secao_sensores = _botao("Sensores")
        self.btn_secao_sensores.clicked.connect(
            lambda: self._mostrar_secao(2))
        self.btn_secao_tv = _botao("TVs")
        self.btn_secao_tv.clicked.connect(
            lambda: self._mostrar_secao(3))
        self.btn_secao_mapa = _botao("Mapa da família")
        self.btn_secao_mapa.clicked.connect(
            lambda: self._mostrar_secao(4))
        self.btn_secao_tailscale = _botao("Tailscale")
        self.btn_secao_tailscale.clicked.connect(
            lambda: self._mostrar_secao(5))
        linha_secoes.addWidget(self.btn_secao_ha)
        linha_secoes.addWidget(self.btn_secao_wifi)
        linha_secoes.addWidget(self.btn_secao_sensores)
        linha_secoes.addWidget(self.btn_secao_tv)
        linha_secoes.addWidget(self.btn_secao_mapa)
        linha_secoes.addWidget(
            self.btn_secao_tailscale)
        layout.addLayout(linha_secoes)
        self.pilhas_secoes = QStackedWidget()
        layout.addWidget(self.pilhas_secoes, stretch=1)
        pagina_ha = QWidget()
        self.pilhas_secoes.addWidget(pagina_ha)
        layout = QVBoxLayout(pagina_ha)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        titulo_ha = QLabel("Home Assistant")
        titulo_ha.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 1))
        layout.addWidget(titulo_ha)
        # v7.3.1: duas sub-abas sem rolagem — conexao/
        # cena e entidades (paginadas, botoes 28 px).
        linha_sub = QHBoxLayout()
        linha_sub.setSpacing(6)
        self.btn_ha_conexao = _botao("Conexão e cena")
        self.btn_ha_conexao.clicked.connect(
            lambda: self._mostrar_ha_sub(0))
        self.btn_ha_entidades = _botao("Entidades")
        self.btn_ha_entidades.clicked.connect(
            lambda: self._mostrar_ha_sub(1))
        linha_sub.addWidget(self.btn_ha_conexao)
        linha_sub.addWidget(self.btn_ha_entidades)
        linha_sub.addStretch()
        layout.addLayout(linha_sub)
        self.pilha_ha = QStackedWidget()
        layout.addWidget(self.pilha_ha, stretch=1)
        pagina_conexao = QWidget()
        self.pilha_ha.addWidget(pagina_conexao)
        layout = QVBoxLayout(pagina_conexao)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        self.lbl_estado = QLabel("")
        self.lbl_estado.setWordWrap(True)
        self.lbl_estado.setStyleSheet(
            "color: #fbbf24; font-size: 12px;")
        layout.addWidget(self.lbl_estado)
        # v7.6.8: varredura sempre ligada + aprendido
        # + mao (ultima acao/conexao com hora).
        linha_varredura = QHBoxLayout()
        linha_varredura.setSpacing(6)
        self.btn_varredura = _botao("")
        self.btn_varredura.clicked.connect(
            self._alternar_varredura)
        linha_varredura.addWidget(self.btn_varredura)
        self.btn_aprendido = _botao(
            "O que você aprendeu da casa?")
        self.btn_aprendido.clicked.connect(
            self._mostrar_aprendido)
        linha_varredura.addWidget(self.btn_aprendido)
        layout.addLayout(linha_varredura)
        linha_descoberta = QHBoxLayout()
        linha_descoberta.setSpacing(6)
        self.btn_descoberta = _botao("")
        self._descoberta_confirmando = False
        self.btn_descoberta.clicked.connect(
            self._alternar_descoberta)
        linha_descoberta.addWidget(
            self.btn_descoberta, stretch=1)
        layout.addLayout(linha_descoberta)
        self.lbl_mao = QLabel("")
        self.lbl_mao.setWordWrap(True)
        self.lbl_mao.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        layout.addWidget(self.lbl_mao)
        self._atualizar_varredura_tela()

        lbl_cena = QLabel("Cena 'Cheguei' faz (toca pra "
                          "ligar/desligar):")
        lbl_cena.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        layout.addWidget(lbl_cena)
        grade = QGridLayout()
        grade.setSpacing(6)
        self.botoes_cena = {}
        _curtos_cena = {
            "luzes": "Acender luzes",
            "ar": "Ar-condicionado",
            "tv": "Ligar TV"}
        for i, (acao, rotulo) in enumerate(
                casa_ha.ACOES_CENA.items()):
            b = _botao(_curtos_cena.get(acao, rotulo))
            b.setToolTip(rotulo)
            b.clicked.connect(
                lambda _c=False, a=acao: self._alternar_cena(a))
            grade.addWidget(b, i // 3, i % 3)
            self.botoes_cena[acao] = b
        layout.addLayout(grade)

        self.input_url = _campo(
            "Endereço do HA (http://192.168.2.114)")
        self.input_url.setText(
            self.cfg.get("url_ha") or casa_ha.URL_PADRAO)
        layout.addWidget(self.input_url)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.input_entidade = _campo("Cena no HA (scene.cheguei)")
        self.input_entidade.setText(
            self.cfg.get("entidade_cena") or "")
        linha.addWidget(self.input_entidade, stretch=1)
        self.input_celular = _campo("Nome do celular no Wi-Fi")
        self.input_celular.setText(
            self.cfg.get("celular_nome") or "")
        linha.addWidget(self.input_celular, stretch=1)
        layout.addLayout(linha)

        linha_token = QHBoxLayout()
        linha_token.setSpacing(6)
        self.input_token = _campo(
            "Token de longa duração (só neste PC)",
            mascarado=True)
        linha_token.addWidget(self.input_token, stretch=1)
        self.btn_salvar = _botao("Salvar")
        self.btn_salvar.clicked.connect(self._salvar)
        linha_token.addWidget(self.btn_salvar)
        self.btn_apagar_token = _botao("Apagar token")
        self.btn_apagar_token.clicked.connect(self._apagar_token)
        linha_token.addWidget(self.btn_apagar_token)
        layout.addLayout(linha_token)
        lbl_token = QLabel(
            "Token: no Home Assistant, teu perfil → "
            "segurança → tokens de longa duração → criar. "
            "Cola aqui ou na Conversa do PC; fica no "
            "cofre, mascarado. Nunca no Telegram.")
        lbl_token.setWordWrap(True)
        lbl_token.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        layout.addWidget(lbl_token)

        lbl_sinais = QLabel(
            "Chegada por sinais (teste aqui): celular no "
            "Wi-Fi + rosto conhecido + horário — um sinal só "
            "não dispara a cena.")
        lbl_sinais.setWordWrap(True)
        lbl_sinais.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        layout.addWidget(lbl_sinais)
        linha_sinais = QHBoxLayout()
        linha_sinais.setSpacing(6)
        self.btn_sinal_celular = _botao("Celular no Wi-Fi")
        self.btn_sinal_celular.clicked.connect(
            lambda: self._alternar_sinal("celular_no_wifi"))
        self.btn_sinal_rosto = _botao("Rosto conhecido")
        self.btn_sinal_rosto.clicked.connect(
            lambda: self._alternar_sinal("rosto_conhecido"))
        self.btn_testar_chegada = _botao("Testar chegada")
        self.btn_testar_chegada.clicked.connect(
            self._testar_chegada)
        self.btn_cena_agora = _botao("Ligar cena agora")
        self.btn_cena_agora.clicked.connect(self._cena_agora)
        self.btn_conferir = _botao("Testar conexão")
        self.btn_conferir.clicked.connect(self._conferir)
        for b in (self.btn_sinal_celular, self.btn_sinal_rosto,
                  self.btn_testar_chegada, self.btn_cena_agora,
                  self.btn_conferir):
            linha_sinais.addWidget(b)
        layout.addLayout(linha_sinais)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #a3e635; font-size: 12px;")
        layout.addWidget(self.lbl_status)
        layout.addStretch()
        self._montar_pagina_entidades()
        # Secao Auditoria Wi-Fi (v7.2.1). Se o modulo
        # tropecar, a Casa continua viva com aviso honesto.
        self.secao_wifi = None
        if SecaoAuditoriaWifi is not None:
            try:
                self.secao_wifi = SecaoAuditoriaWifi(
                    janela_principal, self.tamanho_atual)
            except Exception:
                self.secao_wifi = None
        if self.secao_wifi is None:
            pagina_wifi = QWidget()
            layout_wifi = QVBoxLayout(pagina_wifi)
            aviso = QLabel(
                "Auditoria Wi-Fi tropeçou ao abrir, "
                "Carlos — a Casa continua de pé. Me "
                "manda um print que eu corrijo.")
            aviso.setWordWrap(True)
            layout_wifi.addWidget(aviso)
            layout_wifi.addStretch()
            self.pilhas_secoes.addWidget(pagina_wifi)
        else:
            self.pilhas_secoes.addWidget(self.secao_wifi)
        # Secao Sensores (v7.2.2): ESP32 + reed switch. Se o
        # modulo tropecar, a Casa continua viva com aviso.
        self.secao_sensores = None
        if SecaoSensores is not None:
            try:
                self.secao_sensores = SecaoSensores(
                    janela_principal, self.tamanho_atual)
            except Exception:
                self.secao_sensores = None
        if self.secao_sensores is None:
            pagina_sensores = QWidget()
            layout_sensores = QVBoxLayout(pagina_sensores)
            aviso_s = QLabel(
                "Sensores tropeçaram ao abrir, Senhor — a "
                "Casa continua de pé. Me manda um print que "
                "eu corrijo.")
            aviso_s.setWordWrap(True)
            layout_sensores.addWidget(aviso_s)
            layout_sensores.addStretch()
            self.pilhas_secoes.addWidget(pagina_sensores)
        else:
            self.pilhas_secoes.addWidget(self.secao_sensores)
        self._montar_secao_tv()
        self._montar_secao_mapa()
        self._montar_secao_tailscale()
        self._mostrar_ha_sub(0)
        self._mostrar_secao(0)
        self._pintar_cena()
        self._atualizar_estado_local()

    def _montar_secao_tailscale(self):
        # v7.17.7: Tailscale visivel na Casa tambem
        # (mesmo cartao da aba Celular).
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(8)
        titulo = QLabel("Tailscale")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 1))
        lay.addWidget(titulo)
        explica = QLabel(
            "Acesso à casa de fora, de graça: com o "
            "Tailscale conectado, o celular alcança "
            "o assistente da casa da rua. O link de "
            "aprovação só abre no navegador deste PC "
            "ou vai pro seu Telegram — nunca fica "
            "escrito aqui na tela.")
        explica.setWordWrap(True)
        explica.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        lay.addWidget(explica)
        self.cartao_tailscale = None
        if CartaoTailscale is not None:
            try:
                self.cartao_tailscale = \
                    CartaoTailscale(
                        self.janela_principal)
            except Exception:
                self.cartao_tailscale = None
        if self.cartao_tailscale is None:
            aviso = QLabel(
                "O cartão do Tailscale não carregou "
                "nesta instalação, Senhor — atualizar "
                "o Ultron resolve.")
            aviso.setWordWrap(True)
            lay.addWidget(aviso)
        else:
            lay.addWidget(self.cartao_tailscale)
        lay.addStretch()
        self.pilhas_secoes.addWidget(pagina)

    def _mostrar_secao(self, indice):
        self.pilhas_secoes.setCurrentIndex(int(indice))
        self.btn_secao_ha.setStyleSheet(
            ESTILO_ATIVO if indice == 0 else ESTILO_NORMAL)
        self.btn_secao_wifi.setStyleSheet(
            ESTILO_ATIVO if indice == 1 else ESTILO_NORMAL)
        self.btn_secao_sensores.setStyleSheet(
            ESTILO_ATIVO if indice == 2 else ESTILO_NORMAL)
        self.btn_secao_tv.setStyleSheet(
            ESTILO_ATIVO if indice == 3 else ESTILO_NORMAL)
        self.btn_secao_mapa.setStyleSheet(
            ESTILO_ATIVO if indice == 4 else ESTILO_NORMAL)
        self.btn_secao_tailscale.setStyleSheet(
            ESTILO_ATIVO if indice == 5 else ESTILO_NORMAL)
        if indice == 5 and getattr(
                self, "cartao_tailscale",
                None) is not None:
            try:
                self.cartao_tailscale.ao_entrar()
            except Exception:
                pass
        if indice == 3:
            self._atualizar_tv()
        if indice == 4:
            self._atualizar_mapa_local()
        if indice == 1 and self.secao_wifi is not None:
            try:
                self.secao_wifi.ao_entrar()
            except Exception:
                pass
        if indice == 2 and getattr(
                self, "secao_sensores", None) is not None:
            try:
                self.secao_sensores.ao_entrar()
            except Exception:
                pass

    # -------------------------------------- mapa da familia --
    def _montar_secao_mapa(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        titulo = QLabel("Mapa da família")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 1))
        lay.addWidget(titulo)
        self.lbl_mapa = QLabel("")
        self.lbl_mapa.setWordWrap(True)
        self.lbl_mapa.setStyleSheet(
            "color: #f4f4f5; font-size: 12px;")
        lay.addWidget(self.lbl_mapa)
        self.lbl_mapa_lugares = QLabel("")
        self.lbl_mapa_lugares.setWordWrap(True)
        self.lbl_mapa_lugares.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        lay.addWidget(self.lbl_mapa_lugares)
        # Vincular: um botao por pessoa, gira candidatos.
        self.botoes_mapa_vinculo = {}
        linha_vinculo = QHBoxLayout()
        linha_vinculo.setSpacing(6)
        for chave, rotulo in (("carlos", "Eu"),
                              ("reinaldo", "Pai"),
                              ("leila", "Mãe")):
            b = _botao("Vincular %s" % rotulo)
            b.clicked.connect(
                lambda _c=False, c=chave:
                self._girar_vinculo_mapa(c))
            linha_vinculo.addWidget(b)
            self.botoes_mapa_vinculo[chave] = b
        lay.addLayout(linha_vinculo)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_mapa_atualizar = _botao("Atualizar agora")
        self.btn_mapa_atualizar.clicked.connect(
            self._atualizar_mapa)
        self.btn_mapa_avisos = _botao("Avisos: —")
        self.btn_mapa_avisos.clicked.connect(
            self._alternar_avisos_mapa)
        self.btn_mapa_google = _botao("Abrir Google Maps")
        self.btn_mapa_google.clicked.connect(
            self._abrir_google_maps)
        self.btn_mapa_guia = _botao("Como configurar")
        self.btn_mapa_guia.clicked.connect(
            self._mostrar_guia_mapa)
        for b in (self.btn_mapa_atualizar,
                  self.btn_mapa_avisos,
                  self.btn_mapa_google,
                  self.btn_mapa_guia):
            linha.addWidget(b)
        lay.addLayout(linha)
        self.lbl_mapa_status = QLabel(
            "Avisos de chegada/saída (casa e trabalho) "
            "só no seu Telegram, Senhor — nada de acender "
            "luz/TV sozinho por enquanto. Google Maps eu "
            "abro no seu navegador (login só lá); quem eu "
            "leio é o servidor da casa.")
        self.lbl_mapa_status.setWordWrap(True)
        self.lbl_mapa_status.setStyleSheet(
            "color: #a3e635; font-size: 12px;")
        lay.addWidget(self.lbl_mapa_status)
        lay.addStretch()
        self.pilhas_secoes.addWidget(pagina)

    def _atualizar_mapa_local(self):
        if mapa_familia is None:
            self.lbl_mapa.setText(
                "Mapa da família tropeçou ao abrir, "
                "Carlos — a Casa continua de pé.")
            return
        cfg = mapa_familia.carregar_config()
        self.btn_mapa_avisos.setText(
            "Avisos Telegram: %s"
            % ("ligados" if cfg.get("avisos_ligados")
               else "desligados"))
        lugares = []
        infos = mapa_familia.pessoas(cfg)
        for chave, info in infos.items():
            salvos = mapa_familia.lugares_de(cfg, chave)
            lugares.append("%s: %s" % (
                info["rotulo"],
                ", ".join(
                    "%s (%s)" % (l.get("rotulo"),
                                 l.get("origem") or "salvo")
                    for l in salvos) or "sem lugar salvo"))
        propostas = cfg.get("propostas") or []
        if propostas:
            lugares.append(
                "Proposta esperando seu sim na Conversa: "
                + "; ".join(
                    "%s de %s" % (
                        p.get("tipo"),
                        infos.get(p.get("pessoa"), {})
                        .get("tratamento", p.get("pessoa")))
                    for p in propostas))
        self.lbl_mapa_lugares.setText("\n".join(lugares))
        if not self.lbl_mapa.text():
            self.lbl_mapa.setText(
                "Aperta Atualizar agora que eu leio o "
                "servidor da casa e digo onde cada um tá.")

    def _atualizar_mapa(self):
        if mapa_familia is None:
            return
        self.lbl_mapa.setText("Lendo o servidor da casa…")

        def _rodar():
            try:
                ok, dados = casa_ha.ClienteHA().estados()
                if not ok:
                    texto = str(dados)
                else:
                    registros = mapa_familia \
                        .extrair_rastreadores(dados)
                    cfg = mapa_familia.carregar_config()
                    _vinc, candidatos = mapa_familia \
                        .vincular(cfg, registros)
                    self._mapa_candidatos = candidatos
                    texto = mapa_familia.texto_status(
                        estados=dados)
            except Exception:
                texto = ("Tropecei lendo o mapa, Senhor "
                         "— não invento onde ninguém tá.")
            self.mapa_pronto.emit(texto)

        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_mapa_pronto(self, texto):
        self.lbl_mapa.setText(texto)
        self._atualizar_mapa_local()

    def _girar_vinculo_mapa(self, chave):
        if mapa_familia is None:
            return
        candidatos = self._mapa_candidatos.get(chave) or []
        cfg = mapa_familia.carregar_config()
        atual = ((cfg.get("pessoas") or {}).get(chave)
                 or {}).get("entidade") or ""
        opcoes = [""] + [c["entity_id"] for c in candidatos]
        if len(opcoes) == 1:
            self.lbl_mapa_status.setText(
                "Sem candidato pra vincular ainda, Senhor "
                "— aperta Atualizar agora com o celular "
                "mandando pro servidor da casa.")
            return
        indice = opcoes.index(atual) \
            if atual in opcoes else 0
        novo = opcoes[(indice + 1) % len(opcoes)]
        salvo = cfg.setdefault("pessoas", {}).setdefault(
            chave, {"entidade": "", "avisar": True,
                    "acompanhar": True})
        salvo["entidade"] = novo
        mapa_familia.salvar_config(cfg)
        self.lbl_mapa_status.setText(
            "Vínculo guardado, Senhor: %s"
            % (novo or "automático pelo nome"))
        self._atualizar_mapa()

    def _alternar_avisos_mapa(self):
        if mapa_familia is None:
            return
        cfg = mapa_familia.carregar_config()
        cfg["avisos_ligados"] = not cfg.get(
            "avisos_ligados", True)
        mapa_familia.salvar_config(cfg)
        self._atualizar_mapa_local()
        self.lbl_mapa_status.setText(
            "Avisos do mapa %s, Senhor (só Telegram)."
            % ("ligados" if cfg["avisos_ligados"]
               else "desligados"))

    def _abrir_google_maps(self):
        try:
            import letreiro as _let
            abriu = _let.abrir_link(
                mapa_familia.URL_GOOGLE_MAPS
                if mapa_familia else
                "https://www.google.com/maps")
        except Exception:
            abriu = False
        self.lbl_mapa_status.setText(
            "Google Maps aberto no seu navegador, Senhor "
            "— login só lá dentro."
            if abriu else
            "O navegador não respondeu agora, Senhor — "
            "abre o Maps no celular.")

    def _mostrar_guia_mapa(self):
        if mapa_familia is not None:
            self.lbl_mapa.setText(mapa_familia.guia_texto())

    # -------------------------------------------------- TVs --
    def _montar_secao_tv(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        titulo = QLabel("TVs pelo assistente da casa")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 1))
        lay.addWidget(titulo)
        self.lbl_tv = QLabel(
            "TV pelo assistente da casa primeiro, "
            "Senhor (caminho anunciado, efeito "
            "conferido); ADB pareado só de reserva "
            "no quarto, confessado.")
        self.lbl_tv.setWordWrap(True)
        self.lbl_tv.setStyleSheet(
            "color: #fbbf24; font-size: 12px;")
        lay.addWidget(self.lbl_tv)
        self.lbl_tv_destino = {}
        self.botoes_tv = {}
        for destino, rotulo in (
                ("quarto", "Quarto — Philips"),
                ("sala", "Sala — Roku")):
            lbl = QLabel(rotulo + ": lendo o "
                         "assistente da casa…")
            lbl.setWordWrap(True)
            lbl.setStyleSheet(
                "color: #b8b8c2; font-size: 12px;")
            lay.addWidget(lbl)
            self.lbl_tv_destino[destino] = lbl
            linha = QHBoxLayout()
            linha.setSpacing(6)
            for acao, texto_botao in (
                    ("ligar", "Ligar"),
                    ("desligar", "Desligar"),
                    ("volume_menos", "Vol −"),
                    ("volume_mais", "Vol +"),
                    ("youtube", "YouTube")):
                b = _botao(texto_botao)
                b.clicked.connect(
                    lambda _c=False, d=destino,
                    a=acao: self._controlar_tv(d, a))
                linha.addWidget(b)
                self.botoes_tv[(destino, acao)] = b
            lay.addLayout(linha)
        self.btn_atualizar_tvs = _botao(
            "Atualizar TVs pelo assistente da casa")
        self.btn_atualizar_tvs.clicked.connect(
            self._atualizar_tv)
        lay.addWidget(self.btn_atualizar_tvs)
        # Reserva ADB do quarto (v7.10.3): codigo
        # mascarado, limpa ao apertar, nunca
        # guardado/logado. So reserva confessada.
        lbl_adb = QLabel(
            "Reserva ADB (quarto): depuração "
            "Wi-Fi ativa em 192.168.2.113:44245 "
            "(sua foto) — tento ela primeiro. "
            "Parear: IP/porta de pareamento + "
            "código da tela, campo mascarado, "
            "código nunca guardado.")
        lbl_adb.setWordWrap(True)
        lbl_adb.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        lay.addWidget(lbl_adb)
        linha_adb = QHBoxLayout()
        linha_adb.setSpacing(6)
        self.input_tv_ip = _campo("IP da TV")
        self.input_tv_porta = _campo("porta")
        try:
            import tv as _tv_estado
            _estado_tv = \
                _tv_estado.carregar_estado_tv()
            self.input_tv_ip.setText(
                _estado_tv.get("ip")
                or _tv_estado.IP_TV_QUARTO_CONHECIDO)
            _porta_tv = int(
                _estado_tv.get("porta_adb") or 0)
            if _porta_tv in \
                    _tv_estado.PORTAS_ADB_APOSENTADAS \
                    or not _porta_tv:
                _porta_tv = _tv_estado.\
                    PORTA_ADB_CONHECIDA_QUARTO
            self.input_tv_porta.setText(
                str(_porta_tv))
        except Exception:
            self.input_tv_ip.setText("192.168.2.113")
            self.input_tv_porta.setText("44245")
        self.input_tv_codigo = _campo(
            "código 6 dígitos", mascarado=True)
        self.btn_parear_adb = _botao("Parear ADB")
        self.btn_parear_adb.clicked.connect(
            lambda: self._parear_adb_reserva(True))
        self.btn_conectar_adb = _botao(
            "Conectar ADB")
        self.btn_conectar_adb.clicked.connect(
            lambda: self._parear_adb_reserva(False))
        for widget in (self.input_tv_ip,
                       self.input_tv_porta,
                       self.input_tv_codigo,
                       self.btn_parear_adb,
                       self.btn_conectar_adb):
            linha_adb.addWidget(widget)
        lay.addLayout(linha_adb)
        lay.addStretch()
        self.pilhas_secoes.addWidget(pagina)

    def _atualizar_tv(self):
        self.lbl_tv.setText(
            "Lendo as TVs no assistente da casa, "
            "Senhor…")

        def _rodar():
            try:
                infos = casa_ha.estados_tvs_ha()
                texto = (infos["quarto"]["texto"]
                         + "\n"
                         + infos["sala"]["texto"])
            except Exception:
                texto = ("Tropecei lendo as TVs no "
                         "assistente da casa, Senhor "
                         "— Casa continua de pé.")
            self.tv_pronto.emit(texto)

        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _ao_tv_pronto(self, texto):
        for b in getattr(self, "botoes_tv",
                         {}).values():
            b.setEnabled(True)
        # Estado dos dois destinos nas linhas deles;
        # resultado de comando no rotulo geral.
        linhas = str(texto or "").split("\n")
        if len(linhas) >= 2 and linhas[0].startswith(
                "Quarto"):
            self.lbl_tv_destino["quarto"].setText(
                linhas[0])
            self.lbl_tv_destino["sala"].setText(
                linhas[1])
            self.lbl_tv.setText(
                "TV pelo assistente da casa "
                "primeiro, Senhor; ADB só de "
                "reserva no quarto.")
        else:
            self.lbl_tv.setText(texto)

    def _controlar_tv(self, destino, acao):
        for b in getattr(self, "botoes_tv",
                         {}).values():
            b.setEnabled(False)
        self.lbl_tv.setText(
            "Falando com o assistente da casa, "
            "Senhor…")

        def _rodar():
            relatorios = []
            try:
                if acao == "youtube":
                    _ok, texto = casa_ha.abrir_app_tv(
                        "YouTube", alvo=destino)
                else:
                    _ok, texto = casa_ha.\
                        controlar_tv_ha(
                            acao, alvo=destino,
                            relatar_erro=
                            relatorios.append)
            except Exception:
                texto = ("Tropecei falando com o "
                         "assistente da casa, Senhor "
                         "— nada confirmado.")
                relatorios.append({
                    "area": "tv",
                    "tentou": "TV %s pelo HA (%s)"
                              % (destino, acao),
                    "aconteceu": "excecao nao tratada",
                    "causa_possivel": "erro de codigo "
                                      "no caminho da TV"})
            if relatorios:
                try:
                    import log_reinicio as _log

                    def _ao_relatar(resultado,
                                    texto=texto):
                        frase = (resultado or {}).get(
                            "frase") or ""
                        self.tv_pronto.emit(
                            texto + (" " + frase
                                     if frase else ""))

                    if _log.relatar_erro_async(
                            relatorios[0],
                            ao_terminar=_ao_relatar):
                        return
                except Exception:
                    pass
            self.tv_pronto.emit(texto)

        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _parear_adb_reserva(self, com_codigo):
        ip = self.input_tv_ip.text().strip()
        porta = self.input_tv_porta.text().strip()
        codigo = self.input_tv_codigo.text().strip()
        self.input_tv_codigo.clear()
        self.lbl_tv.setText(
            "Falando com a reserva ADB da Philips, "
            "Senhor…")

        def _rodar():
            try:
                import tv as _tv_adb
                if com_codigo:
                    _ok, texto = \
                        _tv_adb.parear_adb_codigo(
                            ip=ip or None,
                            porta=porta or None,
                            codigo=codigo)
                else:
                    _ok, texto = _tv_adb.conectar_adb(
                        ip=ip or None,
                        porta=porta or None)
            except Exception:
                texto = ("Tropecei na reserva ADB, "
                         "Senhor — nada confirmado.")
            self.tv_pronto.emit(texto)

        threading.Thread(target=_rodar,
                         daemon=True).start()

    # ------------------------------------------------ estado --
    def _atualizar_estado_local(self):
        # Sem rede ao abrir: so o que da pra saber local.
        onde = casa_ha.onde_token()
        if onde == "cofre":
            self.lbl_estado.setText(
                "Token guardado no cofre do sistema. "
                "Aperta 'Testar conexão' pra eu conferir "
                "de verdade, ou abre Entidades.")
        elif onde == "arquivo":
            self.lbl_estado.setText(
                "Token guardado em arquivo local "
                "cifrado (600). Aperta 'Testar conexão' "
                "pra eu conferir de verdade.")
        else:
            self.lbl_estado.setText(
                "Home Assistant ainda sem token — "
                "endereço já preenchido (%s). Gera o "
                "token no perfil dele e cola aqui "
                "embaixo, só neste PC."
                % casa_ha.URL_PADRAO)
        porta = casa_ha._porta_valida(
            self.cfg.get("porta_ha"))
        if porta:
            self.lbl_estado.setText(
                self.lbl_estado.text()
                + " Última porta que respondeu: %d "
                  "(uso ela primeiro; se parar, tento "
                  "a outra)." % porta)

    def ao_entrar(self):
        self.cfg = casa_ha.carregar_config()
        self._pintar_cena()
        self._atualizar_estado_local()
        if casa_ha.tem_token():
            casa_ha.cache().atualizar_async(
                ao_novo=lambda texto:
                self.casa_aviso.emit(texto),
                ao_terminar=lambda ok, texto:
                self.entidades_pronta.emit(texto))
        if getattr(self, "secao_wifi", None) is not None:
            try:
                self.secao_wifi.ao_entrar()
            except Exception:
                pass
        if getattr(self, "secao_sensores", None) is not None:
            try:
                self.secao_sensores.ao_entrar()
            except Exception:
                pass

    def _mostrar_estado(self, texto):
        self.lbl_estado.setText(texto)

    def _atualizar_varredura_tela(self):
        try:
            cfg = casa_ha.carregar_config()
            ligada = bool(cfg.get("varredura_ha", True))
        except Exception:
            ligada = True
        self.btn_varredura.setText(
            "Leitura do HA: ligada" if ligada
            else "Leitura do HA: desligada")
        try:
            pausada = casa_ha.\
                descoberta_propria_pausada()
        except Exception:
            pausada = True
        if getattr(self, "_descoberta_confirmando",
                   False):
            self.btn_descoberta.setText(
                "Retomar descoberta própria? "
                "Toca de novo pra confirmar")
        else:
            self.btn_descoberta.setText(
                "Descoberta própria: pausada "
                "(quem descobre é o HA)" if pausada
                else "Descoberta própria: ligada "
                     "(toque pausa)")
        try:
            import casa_mao as _mao
            ultima = _mao.ultima_acao()
            _estados, idade, erro = \
                casa_ha.cache().obter()
            conexao = ("conexão viva, leitura há "
                       "%ds" % int(idade)) if idade \
                is not None and not erro else \
                "sem leitura recente"
            if ultima:
                self.lbl_mao.setText(
                    "Mão HA: última ação %s em %s "
                    "(%s). %s."
                    % (ultima.get("acao"),
                       ultima.get("nome"),
                       "conferida" if ultima.get(
                           "conferido") else
                       "não confirmada",
                       conexao.capitalize()))
            else:
                self.lbl_mao.setText(
                    "Mão HA pronta. %s."
                    % conexao.capitalize())
        except Exception:
            self.lbl_mao.setText("")

    def _alternar_varredura(self):
        try:
            cfg = casa_ha.carregar_config()
            cfg["varredura_ha"] = not bool(
                cfg.get("varredura_ha", True))
            casa_ha.salvar_config(cfg)
            if cfg["varredura_ha"]:
                casa_ha.cache().forcar_varredura()
                casa_ha.cache().atualizar_async()
            self.lbl_status.setText(
                "Varredura da casa %s, Senhor."
                % ("ligada — sempre ligada "
                   "acordado" if cfg["varredura_ha"]
                   else "desligada (não desaprendi "
                        "nada)"))
        except Exception:
            self.lbl_status.setText(
                "Tropecei no interruptor da "
                "varredura, Senhor.")
        self._atualizar_varredura_tela()

    def _alternar_descoberta(self):
        try:
            pausada = casa_ha.\
                descoberta_propria_pausada()
            if pausada and not self.\
                    _descoberta_confirmando:
                # Retomar pede confirmacao (2o toque).
                self._descoberta_confirmando = True
                self.lbl_status.setText(
                    "Retomar a descoberta própria, "
                    "Senhor? Só escuto o que o "
                    "aparelho anuncia na rede de "
                    "casa. Toca de novo pra "
                    "confirmar.")
            else:
                self._descoberta_confirmando = False
                texto = casa_ha.\
                    definir_descoberta_propria(
                        not pausada)
                self.lbl_status.setText(texto)
        except Exception:
            self.lbl_status.setText(
                "Tropecei no interruptor da "
                "descoberta, Senhor.")
        self._atualizar_varredura_tela()

    def _mostrar_aprendido(self):
        try:
            import casa_aprendizado as _apr
            self.lbl_status.setText(
                _apr.resumo_curto())
        except Exception:
            self.lbl_status.setText(
                "Tropecei lendo o aprendizado da "
                "casa, Senhor.")
        self._atualizar_varredura_tela()

    def _conferir(self):
        self._salvar(silencioso=True)
        self.lbl_estado.setText(
            "Testando a conexão com o Home Assistant…")

        def _rodar():
            try:
                texto = casa_ha.texto_estado()
            except Exception:
                texto = ("Tropecei conferindo o Home "
                         "Assistant, Senhor — sem fingir "
                         "conexão.")
            self.estado_pronto.emit(texto)
            casa_ha.cache().atualizar_async(
                ao_novo=lambda t: self.casa_aviso.emit(t),
                ao_terminar=lambda ok, t:
                self.entidades_pronta.emit(t))

        threading.Thread(target=_rodar, daemon=True).start()

    # ------------------------------------------------- cena --
    def _pintar_cena(self):
        escolhidas = self.cfg.get("cena_acoes") or []
        for acao, b in self.botoes_cena.items():
            b.setStyleSheet(ESTILO_ATIVO if acao in escolhidas
                            else ESTILO_NORMAL)

    def _alternar_cena(self, acao):
        escolhidas = list(self.cfg.get("cena_acoes") or [])
        if acao in escolhidas:
            escolhidas.remove(acao)
        else:
            escolhidas.append(acao)
        self.cfg["cena_acoes"] = escolhidas
        casa_ha.salvar_config(self.cfg)
        self._pintar_cena()
        self.lbl_status.setText(
            "Cena 'Cheguei' atualizada e guardada, Senhor.")

    def _cena_agora(self):
        janela = self.janela_principal
        enviar = getattr(janela, "enviar_mensagem_texto", None)
        if callable(enviar):
            enviar("cena cheguei")
            self.lbl_status.setText(
                "Pedindo a cena na Conversa, Senhor — lá eu "
                "conto o que realmente aconteceu.")

    # ------------------------------------------------ sinais --
    def _alternar_sinal(self, chave):
        self.sinais_teste[chave] = not self.sinais_teste[chave]
        botao = self.btn_sinal_celular if chave == \
            "celular_no_wifi" else self.btn_sinal_rosto
        botao.setStyleSheet(
            ESTILO_ATIVO if self.sinais_teste[chave]
            else ESTILO_NORMAL)

    def _testar_chegada(self):
        sinais = dict(self.sinais_teste)
        sinais["rosto_nome"] = "Carlos" if sinais.get(
            "rosto_conhecido") else ""
        decisao = casa_ha.decidir_chegada(sinais, cfg=self.cfg)
        self.lbl_status.setText(
            "%s (%d pontos: %s)" % (
                "Chegou — eu dispararia a cena 'Cheguei'"
                if decisao["chegou"] else
                "Ainda não é chegada — cena quieta",
                decisao["pontos"],
                "; ".join(decisao["motivos"])))

    # ------------------------------------------ entidades --
    def _montar_pagina_entidades(self):
        self._ent_pagina = 0
        self._ent_selecionada = ""
        self._ent_lista = []
        self._midia_confirmando = None
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.lbl_ent_resumo = QLabel("")
        self.lbl_ent_resumo.setWordWrap(True)
        self.lbl_ent_resumo.setStyleSheet(
            "color: #fbbf24; font-size: 12px;")
        lay.addWidget(self.lbl_ent_resumo)
        self.linhas_ent = []
        for i in range(5):
            linha = QHBoxLayout()
            linha.setSpacing(6)
            b_nome = _botao("—")
            b_nome.clicked.connect(
                lambda _c=False, idx=i:
                self._selecionar_entidade(idx))
            linha.addWidget(b_nome, stretch=1)
            b_ligar = _botao("Ligar")
            b_ligar.clicked.connect(
                lambda _c=False, idx=i:
                self._controlar_linha(idx, "ligar"))
            linha.addWidget(b_ligar)
            b_desligar = _botao("Desligar")
            b_desligar.clicked.connect(
                lambda _c=False, idx=i:
                self._controlar_linha(idx, "desligar"))
            linha.addWidget(b_desligar)
            lay.addLayout(linha)
            self.linhas_ent.append(
                (b_nome, b_ligar, b_desligar))
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_ent_anterior = _botao("Anterior")
        self.btn_ent_anterior.clicked.connect(
            lambda: self._paginar_entidades(-1))
        self.lbl_ent_pagina = QLabel("")
        self.lbl_ent_pagina.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        self.btn_ent_proxima = _botao("Próxima")
        self.btn_ent_proxima.clicked.connect(
            lambda: self._paginar_entidades(1))
        self.btn_ent_atualizar = _botao("Atualizar")
        self.btn_ent_atualizar.clicked.connect(
            self._atualizar_entidades)
        linha_pag.addWidget(self.btn_ent_anterior)
        linha_pag.addWidget(self.lbl_ent_pagina)
        linha_pag.addWidget(self.btn_ent_proxima)
        linha_pag.addStretch()
        linha_pag.addWidget(self.btn_ent_atualizar)
        lay.addLayout(linha_pag)
        self.lbl_ent_sel = QLabel(
            "Toca numa entidade pra controlar ela aqui.")
        self.lbl_ent_sel.setWordWrap(True)
        self.lbl_ent_sel.setStyleSheet(
            "color: #b8b8c2; font-size: 12px;")
        lay.addWidget(self.lbl_ent_sel)
        linha_nome = QHBoxLayout()
        linha_nome.setSpacing(6)
        self.input_nome_ent = _campo("Nome dela (editável)")
        linha_nome.addWidget(self.input_nome_ent, stretch=1)
        self.input_area_ent = _campo("Área da casa (quarto…)")
        linha_nome.addWidget(self.input_area_ent, stretch=1)
        self.btn_salvar_nome_ent = _botao("Salvar nome/área")
        self.btn_salvar_nome_ent.clicked.connect(
            self._salvar_nome_entidade)
        linha_nome.addWidget(self.btn_salvar_nome_ent)
        lay.addLayout(linha_nome)
        linha_ctrl = QHBoxLayout()
        linha_ctrl.setSpacing(6)
        self.botoes_ent_ctrl = {}
        for acao, rotulo in (
                ("volume_menos", "Vol −"),
                ("volume_mais", "Vol +"),
                ("pausar", "Pausar"),
                ("tocar", "Tocar")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _c=False, a=acao:
                self._controlar_selecionada(a))
            linha_ctrl.addWidget(b)
            self.botoes_ent_ctrl[acao] = b
        lay.addLayout(linha_ctrl)
        linha_app = QHBoxLayout()
        linha_app.setSpacing(6)
        self.input_app_ent = _campo(
            "App pra abrir (Netflix, YouTube…)")
        linha_app.addWidget(self.input_app_ent, stretch=1)
        self.btn_abrir_app_ent = _botao("Abrir app")
        self.btn_abrir_app_ent.clicked.connect(
            lambda: self._controlar_selecionada(
                "abrir_app",
                self.input_app_ent.text().strip()))
        linha_app.addWidget(self.btn_abrir_app_ent)
        lay.addLayout(linha_app)
        linha_midia = QHBoxLayout()
        linha_midia.setSpacing(6)
        self.input_midia_ent = _campo(
            "Link da mídia pra mandar pra TV")
        linha_midia.addWidget(self.input_midia_ent,
                              stretch=1)
        self.btn_mandar_midia_ent = _botao("Mandar mídia")
        self.btn_mandar_midia_ent.clicked.connect(
            self._mandar_midia)
        linha_midia.addWidget(self.btn_mandar_midia_ent)
        lay.addLayout(linha_midia)
        self.lbl_ent_status = QLabel("")
        self.lbl_ent_status.setWordWrap(True)
        self.lbl_ent_status.setStyleSheet(
            "color: #a3e635; font-size: 12px;")
        lay.addWidget(self.lbl_ent_status)
        lay.addStretch()
        self.pilha_ha.addWidget(pagina)

    def _mostrar_ha_sub(self, indice):
        self.pilha_ha.setCurrentIndex(int(indice))
        self.btn_ha_conexao.setStyleSheet(
            ESTILO_ATIVO if indice == 0 else ESTILO_NORMAL)
        self.btn_ha_entidades.setStyleSheet(
            ESTILO_ATIVO if indice == 1 else ESTILO_NORMAL)
        if indice == 1:
            self._pintar_entidades()
            self._atualizar_entidades()

    def _atualizar_entidades(self):
        # UI le o cache; rede so em thread, timeout curto.
        self._pintar_entidades()
        if not casa_ha.tem_token():
            self.lbl_ent_resumo.setText(
                "Sem token ainda, Senhor — cola ele na "
                "sub-aba Conexão e cena que eu listo as "
                "entidades de verdade aqui.")
            return
        self.lbl_ent_resumo.setText(
            "Atualizando entidades em segundo plano…")
        casa_ha.cache().atualizar_async(
            ao_novo=lambda texto:
            self.casa_aviso.emit(texto),
            ao_terminar=lambda ok, texto:
            self.entidades_pronta.emit(
                texto if ok else texto))

    def _ao_entidades_pronta(self, _texto):
        self._pintar_entidades()

    def _ao_casa_aviso(self, texto):
        self.lbl_status.setText(texto)
        janela = self.janela_principal
        worker = getattr(janela, "worker", None)
        sinal = getattr(worker, "acao_v718", None)
        if sinal is not None:
            try:
                sinal.emit({"tipo": "texto",
                            "texto": texto})
            except Exception:
                pass

    def _pintar_entidades(self):
        estados, idade, erro = casa_ha.cache().obter()
        locais = casa_ha.carregar_entidades_locais()
        self._ent_lista = casa_ha.resumir_entidades(
            estados, locais)
        total = len(self._ent_lista)
        paginas = max(1, (total + 4) // 5)
        self._ent_pagina = min(self._ent_pagina,
                               paginas - 1)
        if erro and not total:
            self.lbl_ent_resumo.setText(erro)
        elif total:
            self.lbl_ent_resumo.setText(
                "%d entidades no Home Assistant%s. "
                "Estado real, conferido."
                % (total,
                   (" (cache de %d s atrás)"
                    % int(idade)) if idade and idade > 5
                   else ""))
        elif casa_ha.tem_token():
            self.lbl_ent_resumo.setText(
                "Nenhuma entidade lida ainda — aperta "
                "Atualizar.")
        inicio = self._ent_pagina * 5
        for i, (b_nome, b_ligar, b_desligar) in \
                enumerate(self.linhas_ent):
            idx = inicio + i
            if idx < total:
                ent = self._ent_lista[idx]
                b_nome.setText("%s%s — %s" % (
                    ent["nome"],
                    (" [%s]" % ent["area"])
                    if ent["area"] else "",
                    ent["estado"] or "?"))
                b_nome.setStyleSheet(
                    ESTILO_ATIVO
                    if ent["entity_id"]
                    == self._ent_selecionada
                    else ESTILO_NORMAL)
                for b in (b_nome, b_ligar, b_desligar):
                    b.setVisible(True)
            else:
                for b in (b_nome, b_ligar, b_desligar):
                    b.setVisible(False)
        self.lbl_ent_pagina.setText(
            "Página %d de %d"
            % (self._ent_pagina + 1, paginas))

    def _paginar_entidades(self, passo):
        self._ent_pagina = max(0, self._ent_pagina + passo)
        self._pintar_entidades()

    def _entidade_da_linha(self, idx):
        pos = self._ent_pagina * 5 + idx
        if 0 <= pos < len(self._ent_lista):
            return self._ent_lista[pos]
        return None

    def _selecionar_entidade(self, idx):
        ent = self._entidade_da_linha(idx)
        if ent is None:
            return
        self._ent_selecionada = ent["entity_id"]
        self._midia_confirmando = None
        self.btn_mandar_midia_ent.setText("Mandar mídia")
        locais = casa_ha.carregar_entidades_locais()
        local = locais.get(ent["entity_id"]) or {}
        self.input_nome_ent.setText(
            local.get("nome") or ent["nome"])
        self.input_area_ent.setText(ent["area"])
        detalhe = ent["entity_id"]
        if ent["source"]:
            detalhe += " · fonte: " + ent["source"]
        if isinstance(ent["volume"], (int, float)):
            detalhe += " · volume %d%%" % round(
                ent["volume"] * 100)
        apps_ent = list(ent.get("source_list")
                        or []) + list(
                            ent.get("activity_list")
                            or [])
        if apps_ent:
            detalhe += " · apps: " + ", ".join(
                apps_ent[:8])
        if ent.get("current_activity"):
            detalhe += (" · atividade: "
                        + ent["current_activity"])
        if ent.get("app_name") or ent.get("app_id"):
            detalhe += " · app: " + str(
                ent.get("app_name")
                or ent.get("app_id"))
        self.lbl_ent_sel.setText(
            "%s — %s (%s)" % (ent["nome"],
                              ent["estado"] or "?",
                              detalhe))
        self._pintar_entidades()

    def _salvar_nome_entidade(self):
        if not self._ent_selecionada:
            self.lbl_ent_status.setText(
                "Escolhe uma entidade primeiro, Senhor.")
            return
        self.lbl_ent_status.setText(
            casa_ha.definir_nome_area(
                self._ent_selecionada,
                self.input_nome_ent.text(),
                self.input_area_ent.text()))
        self._pintar_entidades()

    def _controlar_linha(self, idx, acao):
        ent = self._entidade_da_linha(idx)
        if ent is not None:
            self._ent_selecionada = ent["entity_id"]
            self._controlar_selecionada(acao)

    def _controlar_selecionada(self, acao, valor=None,
                               confirmado=False):
        if not self._ent_selecionada:
            self.lbl_ent_status.setText(
                "Escolhe uma entidade primeiro, Senhor.")
            return
        eid = self._ent_selecionada
        self.lbl_ent_status.setText(
            "Mandando pra %s e conferindo…" % eid)

        def _rodar():
            try:
                if acao == "abrir_app":
                    # v7.10.3: caminho HA anunciado
                    # primeiro, ADB reserva do
                    # quarto confessada.
                    _ok, texto = casa_ha.abrir_app_tv(
                        valor or "")
                else:
                    _ok, texto = casa_ha.controlar(
                        eid, acao, valor=valor,
                        confirmado=confirmado)
            except Exception:
                texto = ("Tropecei controlando, Senhor "
                         "— nada confirmado.")
            self.ent_status_pronto.emit(texto)

        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_ent_status(self, texto):
        self.lbl_ent_status.setText(texto)
        self._atualizar_entidades()

    def _mandar_midia(self):
        valor = self.input_midia_ent.text().strip()
        if not self._ent_selecionada or not valor:
            self.lbl_ent_status.setText(
                "Escolhe a TV e cola o link da mídia "
                "primeiro, Senhor.")
            return
        chave = (self._ent_selecionada, valor)
        if self._midia_confirmando != chave:
            self._midia_confirmando = chave
            self.btn_mandar_midia_ent.setText(
                "Confirmar envio?")
            self.lbl_ent_status.setText(
                "Posso mandar '%s' pra TV escolhida, "
                "Carlos — aperta de novo pra confirmar."
                % valor[:80])
            return
        self._midia_confirmando = None
        self.btn_mandar_midia_ent.setText("Mandar mídia")
        self._controlar_selecionada(
            "mandar_midia", valor, confirmado=True)

    # ------------------------------------------------ salvar --
    def _salvar(self, silencioso=False):
        # Endereco fica como ele digitou, sem reescrever
        # o campo. Sem porta digitada, tento 80 e 8123
        # ao conectar; endereco novo zera a porta que
        # eu tinha aprendido do endereco antigo.
        url_nova = self.input_url.text().strip() \
            or casa_ha.URL_PADRAO
        if url_nova != str(
                self.cfg.get("url_ha") or "").strip():
            self.cfg["porta_ha"] = 0
        self.cfg["url_ha"] = url_nova
        self.cfg["entidade_cena"] = \
            self.input_entidade.text().strip() or \
            casa_ha.PADRAO["entidade_cena"]
        self.cfg["celular_nome"] = \
            self.input_celular.text().strip()
        token = self.input_token.text().strip()
        mensagem_token = ""
        if token:
            _ok, _onde, mensagem_token = \
                casa_ha.salvar_token(token)
            self.input_token.clear()
        casa_ha.salvar_config(self.cfg)
        self.cfg = casa_ha.carregar_config()
        if not silencioso:
            self.lbl_status.setText(
                mensagem_token or (
                    "Guardado neste PC, Senhor. Aperta "
                    "'Testar conexão' pra conferir."))
        self._atualizar_estado_local()

    def _apagar_token(self):
        self.input_token.clear()
        _ok, texto = casa_ha.apagar_token()
        self.cfg = casa_ha.carregar_config()
        self.lbl_status.setText(texto)
        self._atualizar_estado_local()
        self._pintar_entidades()
