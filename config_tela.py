# config_tela.py — Ultron v7.6.9 (base v7.3.3)
# v7.6.9 (ordem do Senhor: 'Voz aba Ultron, limpar
# Configuracoes'; no print as 12 abas numa fileira
# saiam truncadas: 'parenci', 'ibilidad'...): Voz
# saiu daqui e mora na aba Ultron > Voz (terceira
# pagina); aqui ficam 11 abas em 2 fileiras de 6
# botoes iguais, rotulo inteiro e legivel, mais o
# atalho 'Voz -> aba Ultron' na 2a fileira pra
# ninguem se perder. mostrar('voz') redireciona
# pra aba Ultron. Nenhuma funcao sumiu.
# v7.6.5: aba Agente (agente_pessoal_tela.py):
# agente pessoal com confirmacao, permissao por
# area com interruptor (e-mail, calendario,
# WhatsApp, globo/cameras publicas).
# v7.6.4: aba Biblioteca (biblioteca_offline_
# tela.py): biblioteca offline modular com
# interruptor por modulo, tamanho antes de
# baixar, aprovacao dele por pacote.
# v7.3.3 (pedido do Carlos): Rotinas e Diario do Ultron
# sairam do menu principal e viraram abas proprias aqui
# em Configuracoes (mesmas telas, funcoes/switches/
# gatilhos intactos) — menu mais leve, sem duplicar.
# v6.9.7: aba Voz (config_voz.py): voz leve com Piper,
# desligada de fabrica, download so com o clique dele.
# v6.9.2: aba Senha (config_senha.py): campo mascarado
# pra guardar/apagar a senha do sistema, decisao do
# Carlos ciente do risco, com aviso honesto de uma linha.
# Tela de Configurações DENTRO do painel do entalho (reversão da
# janela separada, a pedido do Carlos).
#
# Na v5.5 a Configuração saiu do painel e virou uma janela própria
# (config_window.py, 800x720, fora do entalho). Na v5.8 ela volta a
# ser uma tela do stack do entalho, como era na v5.3/v5.4 — o item
# "Configurações" no rodapé do menu lateral troca para esta tela,
# e as 5 abas (Painel | Aparência | Cérebro | Habilidades |
# Personalizar) vivem aqui dentro. A janela separada
# (config_window.py) saiu do pacote na v7.12.9, na
# auditoria de duplicados pedida pelo Senhor: era
# codigo morto desde a v5.8, duplicando esta tela.
#
# O painel tem 840x540 e o menu lateral ocupa ~185 px, então as
# abas cabem em ~605 px de largura e ~486 px de altura útil (520
# menos a linha de abas). As abas já eram compactas (grade 3
# colunas, botões de 28 px); a única que não cabia era Habilidades
# (~620 px de altura), que ganhou sub-abas internas em
# habilidades.py (Dispositivos | Habilidades 1 | Habilidades 2)
# em vez de rolagem.
#
# Regras seguidas (as mesmas da v5.3/v5.4):
# - PyQt5, 1 QScrollArea no app, so na Conversa (v6.7.6) em qualquer lugar
# - sem QComboBox (botões no lugar, como no resto do Ultron)
# - sem float no QPainter (int() + try/except onde houver desenho)
# - sem HTML <font> em QPushButton (no Mint ele mostra o código
#   literal — a cor vai em QLabel, via stylesheet)
# - botões pequenos de 28 px, tema escuro #121316 em tudo
# - sem guardar documento (CPF etc.), sem copiar marca/texto de
#   ninguém. Voz de saida so na aba Voz, opt-in (v6.9.7);
#   microfone continua sem.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QStackedLayout,
)
from PyQt5.QtCore import Qt


COR_FUNDO = "#121316"
COR_TEXTO = "#f4f4f5"

# v7.12.1: sub-abas legiveis (13 px, respiro).
ESTILO_BOTAO_ABA_ATIVO = (
    "background-color: #263318; color: #a3e635; border: 1px solid #365314; "
    "border-radius: 8px; font-weight: bold; font-size: 13px; "
    "padding: 3px 6px;"
)
ESTILO_BOTAO_ABA = (
    "background-color: #1d1f24; color: #e4e4e7; border: 1px solid #2e3238; "
    "border-radius: 8px; font-size: 13px; padding: 3px 6px;"
)

# (chave, rótulo, módulo, classe) — as mesmas 5 abas da janela
# separada (config_window.py), reaproveitadas sem mudar nada nelas.
ABAS = (
    ("painel", "Painel", "config_painel", "TelaPainel"),
    ("aparencia", "Aparência", "config_aparencia", "TelaAparencia"),
    # v7.6.9: Voz saiu daqui -> aba Ultron > Voz.
    ("cerebro", "Cérebro", "config_cerebro", "TelaCerebroTab"),
    ("habilidades", "Habilidades", "habilidades", "TelaHabilidades"),
    ("personalizar", "Personalizar", "personalizar", "TelaPersonalizarTab"),
    # v6.4: Gmail + Agenda sem OAuth (senha de app + iCal secreto).
    ("google", "Google", "config_google", "TelaGoogleTab"),
    # v6.9.2: senha do sistema guardada (campo mascarado).
    ("senha", "Senha", "config_senha", "TelaSenhaTab"),
    # v7.3.3: rotinas por palavra-gatilho moram aqui.
    ("rotinas", "Rotinas", "rotinas_tela",
     "TelaRotinasGatilho"),
    # v7.3.3: Diario do Ultron (Modo Vivo/autoevolucao/
    # switches) tambem mora aqui.
    ("diario", "Diário", "diario_ultron",
     "TelaDiarioUltron"),
    # v7.6.4: biblioteca offline modular.
    ("biblioteca", "Biblioteca",
     "biblioteca_offline_tela",
     "TelaBibliotecaTab"),
    # v7.6.5: agente pessoal com confirmacao.
    ("agente", "Agente",
     "agente_pessoal_tela",
     "TelaAgenteTab"),
)

# Aceita o nome com ou sem acento, e o rótulo da aba.
NOMES_ABA = {
    "painel": "painel",
    "aparencia": "aparencia",
    "aparência": "aparencia",
    "cerebro": "cerebro",
    "cérebro": "cerebro",
    "habilidades": "habilidades",
    "personalizar": "personalizar",
    "google": "google",
    "gmail": "google",
    "agenda": "google",
    "senha": "senha",
    "voz": "voz",
    "rotinas": "rotinas",
    "rotina": "rotinas",
    "gatilho": "rotinas",
    "gatilhos": "rotinas",
    "diario": "diario",
    "diário": "diario",
    "diario do ultron": "diario",
    "diário do ultron": "diario",
    "modo vivo": "diario",
    "autoevolucao": "diario",
    "autoevolução": "diario",
    "biblioteca": "biblioteca",
    "biblioteca offline": "biblioteca",
    "offline": "biblioteca",
    "modulos": "biblioteca",
    "módulos": "biblioteca",
    "agente": "agente",
    "agente pessoal": "agente",
    "permissoes": "agente",
    "permissões": "agente",
}


class TelaConfiguracoes(QWidget):
    """Tela de Configurações dentro do painel do entalho.

    Uso: TelaConfiguracoes(janela_principal) — a janela principal
    é o entalho (dona do chat e dos métodos trocar_tela /
    enviar_mensagem_texto). mostrar(aba) troca a aba visível.
    """

    def __init__(self, janela_principal=None):
        super().__init__()
        self.janela_principal = janela_principal
        tamanho = 13
        try:
            tamanho = int(getattr(janela_principal, "tamanho_atual", 13) or 13)
        except Exception:
            tamanho = 13
        self.tamanho_atual = tamanho

        self.setStyleSheet(
            f"background-color: {COR_FUNDO}; color: {COR_TEXTO};"
        )
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        # --- Título + botões de abas pequenos (28 px) no topo ---
        linha_abas = QHBoxLayout()
        linha_abas.setContentsMargins(0, 0, 0, 0)
        linha_abas.setSpacing(3)
        # v7.3.3: sem rotulo "Configuracoes" na barra —
        # com Rotinas/Diario sao 10 abas e o titulo
        # espremia os botoes (cortava rotulo). A tela ja
        # e conhecida pelo menu; botoes cabem inteiros.
        lbl_titulo = QLabel("Configurações")
        lbl_titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 2}px; font-weight: bold;"
        )
        lbl_titulo.hide()
        self.lbl_titulo_config = lbl_titulo
        # v7.6.9: 2 fileiras de 6 botoes iguais
        # (rotulo inteiro, sem truncar) em vez de
        # 12 espremidos numa fileira so. A 12a casa
        # e o atalho pra Voz na aba Ultron.
        self.botoes_abas = {}
        fileiras = [ABAS[:6], ABAS[6:]]
        for numero, fileira in enumerate(fileiras):
            linha = linha_abas if numero == 0 \
                else QHBoxLayout()
            if numero:
                linha.setContentsMargins(0, 0, 0, 0)
                linha.setSpacing(3)
            for chave, rotulo, _modulo, _classe in fileira:
                b = QPushButton(rotulo)
                b.setCursor(Qt.PointingHandCursor)
                b.setFixedHeight(28)
                b.clicked.connect(
                    lambda _, c=chave: self.mostrar(c))
                linha.addWidget(b, 1)
                self.botoes_abas[chave] = b
            if numero == 1:
                b_voz = QPushButton("Voz → aba Ultron")
                b_voz.setCursor(Qt.PointingHandCursor)
                b_voz.setFixedHeight(28)
                b_voz.setStyleSheet(ESTILO_BOTAO_ABA)
                b_voz.clicked.connect(self._ir_voz_ultron)
                linha.addWidget(b_voz, 1)
                self.btn_atalho_voz = b_voz
            layout.addLayout(linha)

        # --- Conteúdo das abas ---
        self.area_abas = QWidget()
        self.area_abas.setStyleSheet(
            f"background-color: {COR_FUNDO}; color: {COR_TEXTO};"
        )
        self.stack_abas = QStackedLayout(self.area_abas)
        self.stack_abas.setContentsMargins(0, 0, 0, 0)
        self.abas = {}
        for chave, rotulo, modulo, classe in ABAS:
            widget = self._carregar_aba(chave, rotulo, modulo, classe)
            self.abas[chave] = widget
            self.stack_abas.addWidget(widget)
        layout.addWidget(self.area_abas, stretch=1)

        self.aba_atual = "painel"
        self._atualizar_botoes_abas()

    # --- carregamento defensivo das abas ---
    def _carregar_aba(self, chave, rotulo, modulo, classe):
        # Tenta (janela_principal, tamanho), depois (janela_principal),
        # depois (). Se o módulo ainda não existir ou a aba falhar, vira
        # um aviso "em construção" — a tela abre do mesmo jeito.
        try:
            mod = __import__(modulo, fromlist=[classe])
            cls = getattr(mod, classe)
        except Exception:
            return self._aba_em_construcao(rotulo)
        tamanho = 13
        try:
            tamanho = int(getattr(self.janela_principal, "tamanho_atual", 13) or 13)
        except Exception:
            tamanho = 13
        for args in ((self.janela_principal, tamanho), (self.janela_principal,), ()):
            try:
                return cls(*args)
            except TypeError:
                continue
            except Exception:
                return self._aba_em_construcao(rotulo)
        return self._aba_em_construcao(rotulo)

    def _aba_em_construcao(self, rotulo):
        pagina = QWidget()
        pagina.setStyleSheet(
            f"background-color: {COR_FUNDO}; color: {COR_TEXTO};"
        )
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(16, 14, 16, 14)
        lbl = QLabel(f"{rotulo} em construção")
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("color: #71717a; font-size: 13px;")
        lay.addWidget(lbl)
        lay.addStretch()
        return pagina

    # --- navegação entre abas ---
    def _ir_voz_ultron(self):
        janela = self.janela_principal
        ir = getattr(janela, "mostrar_voz_ultron", None)
        if callable(ir):
            ir()

    def mostrar(self, aba="painel"):
        """Exibe a aba pedida dentro do painel."""
        chave = NOMES_ABA.get(str(aba or "painel").strip().lower(), "painel")
        if chave == "voz":
            # v7.6.9: Voz mora na aba Ultron.
            self._ir_voz_ultron()
            return
        if chave not in self.abas:
            chave = "painel"
        self.aba_atual = chave
        try:
            self.stack_abas.setCurrentWidget(self.abas[chave])
        except Exception:
            pass
        # Abas Senha/Voz: estado sempre fresco ao abrir.
        try:
            ao_entrar = getattr(self.abas[chave],
                                "ao_entrar", None)
            if callable(ao_entrar):
                ao_entrar()
        except Exception:
            pass
        self._atualizar_botoes_abas()

    def _atualizar_botoes_abas(self):
        for chave, b in getattr(self, "botoes_abas", {}).items():
            if chave == getattr(self, "aba_atual", "painel"):
                b.setStyleSheet(ESTILO_BOTAO_ABA_ATIVO)
            else:
                b.setStyleSheet(ESTILO_BOTAO_ABA)
