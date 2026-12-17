# config_painel.py — Ultron v7.11.7 (base v7.11.5)
# v7.11.7: "Modo defesa [Ligado|Desligado]"
# visível aqui (padrão ligado, autonomia casa).
# v7.11.5: "Abrir pílula [Passando mouse|Clicando]"
# visível aqui em Configurações -> Painel (já
# existia na aba Ultron; padrão mouse). Print de
# todas as abas usa clique temporário e restaura
# a escolha dele.
# v7.10.8: botao 'Desligar' (28 px) DO LADO do
# 'Reiniciar Ultron' nesta aba Painel, a pedido
# do Senhor: desliga so o Ultron (nao o PC), com
# confirmacao; volta abrindo de novo/login.
# v7.2.3: texto do Reiniciar explica a duvida do
# Carlos — visual muda na hora; reiniciar e so
# processo novo, com aviso ao voltar.
# Aba "Painel" da tela de Configurações (config_tela.py na v5.8;
# era a janela separada config_window.py na v5.5-v5.7).
#
# É o dashboard que vivia na aba Painel da tela Configurações do
# entalho (v5.3): saudação por horário, botões "Conversar" e
# "Falar com Ultron", 8 cartões de status com valores reais e chips
# "Experimente dizer" clicáveis. A lógica dos valores é a mesma de
# EntalhoAssistente.atualizar_dashboard() — só mudou de lugar.
#
# Regras seguidas (as mesmas da v5.3/v5.4):
# - PyQt5, 1 QScrollArea no app, so na Conversa (v6.7.6), sem QComboBox
# - sem HTML <font> em QPushButton (no Mint mostra o código literal:
#   a cor vai em QLabel, via stylesheet)
# - botões pequenos de 28 px em grade, sem guardar documento,
#   sem copiar marca/texto de ninguém, sem ativar voz: "Falar com
#   Ultron" só vai para a Conversa e foca o campo de escrita.
import shutil
from datetime import datetime

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
    QPushButton, QFrame, QMessageBox,
)
from PyQt5.QtCore import Qt

try:
    from memoria import saudacao_por_horario
except Exception:
    saudacao_por_horario = None

try:
    from cerebro import resolver_provedor
except Exception:
    resolver_provedor = None

try:
    from tarefas import carregar_tarefas
except Exception:
    carregar_tarefas = None

try:
    from lembretes import carregar_lembretes
except Exception:
    carregar_lembretes = None

try:
    from rotinas import carregar_rotinas, ROTINAS
except Exception:
    carregar_rotinas = None
    ROTINAS = {}

TITULOS_STATUS = {
    "cerebro": "Cérebro",
    "entalho": "Ultron",  # tela renomeada na v6.7.6
    "visual": "Visual",
    "tarefas": "Tarefas",
    "rotinas": "Rotinas",
    "lembretes": "Lembretes",
    "meupc": "Meu PC",
    "celular": "Celular",
}

ORDEM_STATUS = (
    "cerebro", "entalho", "visual", "tarefas",
    "rotinas", "lembretes", "meupc", "celular",
)

CHIPS = (
    "Toca Spotify",
    "Timer de 10 minutos para a pizza",
    "Me lembra de ligar pro cliente às 15h",
    "Mostra meus lembretes",
    "Como está meu PC?",
    "Abre o YouTube",
)

ESTILO_BOTAO_VERDE = (
    "background-color: #365314; color: #ecfccb; border-radius: 6px; "
    "padding: 4px 12px; font-weight: bold; font-size: 12px;"
)
ESTILO_BOTAO_NORMAL = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 8px; text-align: left;"
)


class TelaPainel(QWidget):
    """Aba Painel (dashboard) da tela de Configurações.

    Uso: TelaPainel(janela_principal) — a janela principal é a mesma
    do entalho (dona do chat e dos métodos trocar_tela /
    enviar_mensagem_texto). Sem ela (teste isolado), os botões e os
    cartões que dependem dela caem para o valor seguro ("—") sem
    quebrar. Cabe em ~700x460 sem rolar.
    """

    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        tamanho = int(
            getattr(janela_principal, "tamanho_atual", tamanho_padrao)
            or tamanho_padrao
        )
        self.tamanho_atual = tamanho

        self.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(5)

        # --- Saudação por horário ---
        self.lbl_saudacao = QLabel(self._texto_saudacao())
        self.lbl_saudacao.setStyleSheet(
            f"font-size: {self.tamanho_atual + 2}px; font-weight: bold;"
        )
        layout.addWidget(self.lbl_saudacao)

        # --- Conversar / Falar com Ultron ---
        linha_chat_btns = QHBoxLayout()
        linha_chat_btns.setSpacing(6)
        self.btn_conversar = QPushButton("Conversar")
        self.btn_conversar.setCursor(Qt.PointingHandCursor)
        self.btn_conversar.setFixedHeight(28)
        self.btn_conversar.setStyleSheet(ESTILO_BOTAO_VERDE)
        self.btn_conversar.clicked.connect(self._ir_conversar)
        linha_chat_btns.addWidget(self.btn_conversar)
        self.btn_falar = QPushButton("Falar com Ultron")
        self.btn_falar.setCursor(Qt.PointingHandCursor)
        self.btn_falar.setFixedHeight(28)
        self.btn_falar.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "font-size: 12px; padding: 4px 12px;"
        )
        self.btn_falar.clicked.connect(self._ir_para_chat_focar)
        linha_chat_btns.addWidget(self.btn_falar)
        linha_chat_btns.addStretch()
        layout.addLayout(linha_chat_btns)

        lbl_sem_mic = QLabel(
            "Sem microfone por enquanto — é só digitar. Minha voz de saída fica em Configurações → Voz."
        )
        lbl_sem_mic.setStyleSheet("color: #71717a; font-size: 11px;")
        layout.addWidget(lbl_sem_mic)

        # --- Status: 8 cartões com valores reais ---
        lbl_status_titulo = QLabel("Status")
        lbl_status_titulo.setStyleSheet("font-weight: bold;")
        layout.addWidget(lbl_status_titulo)

        grade_status = QGridLayout()
        grade_status.setSpacing(6)
        self.labels_status = {}
        for i, chave in enumerate(ORDEM_STATUS):
            cartao = QFrame()
            cartao.setStyleSheet(
                "QFrame { background-color: #18191d; border: 1px solid #27272a; "
                "border-radius: 10px; }"
            )
            lay_cartao = QVBoxLayout(cartao)
            lay_cartao.setContentsMargins(8, 3, 8, 3)
            lay_cartao.setSpacing(0)
            lbl_t = QLabel(TITULOS_STATUS[chave])
            lbl_t.setStyleSheet("color: #71717a; font-size: 10px; border: none;")
            lay_cartao.addWidget(lbl_t)
            lbl_v = QLabel("—")
            lbl_v.setStyleSheet("font-weight: bold; font-size: 12px; border: none;")
            lay_cartao.addWidget(lbl_v)
            self.labels_status[chave] = lbl_v
            grade_status.addWidget(cartao, i // 4, i % 4)
        layout.addLayout(grade_status)

        # --- Experimente dizer: chips clicáveis (vão para o chat) ---
        lbl_chips_titulo = QLabel("Experimente dizer")
        lbl_chips_titulo.setStyleSheet("font-weight: bold;")
        layout.addWidget(lbl_chips_titulo)

        grade_chips = QGridLayout()
        grade_chips.setSpacing(6)
        self.botoes_chips = {}
        for i, texto_chip in enumerate(CHIPS):
            _curto_chip = {
                "Me lembra de ligar pro cliente às 15h":
                    "Lembra: ligar cliente 15h",
                "Timer de 10 minutos para a pizza":
                    "Timer de 10 min pra pizza",
            }.get(texto_chip, texto_chip)
            b = QPushButton(_curto_chip)
            b.setToolTip(texto_chip)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.setStyleSheet(ESTILO_BOTAO_NORMAL)
            b.clicked.connect(
                lambda _checked, c=texto_chip: self._enviar_chip(c)
            )
            grade_chips.addWidget(b, i // 3, i % 3)
            self.botoes_chips[texto_chip] = b
        layout.addLayout(grade_chips)

        # --- Atalhos ---
        lbl_atalhos_titulo = QLabel("Atalhos")
        lbl_atalhos_titulo.setStyleSheet("font-weight: bold;")
        layout.addWidget(lbl_atalhos_titulo)
        lbl_atalho = QLabel("PageDown — vai para o chat e foca o campo de escrita.")
        lbl_atalho.setStyleSheet("color: #a1a1aa; font-size: 12px;")
        layout.addWidget(lbl_atalho)

        # --- Reiniciar Ultron (v5.8, a pedido do Carlos) ---
        # O botão tinha sumido quando a Configuração virou janela
        # separada. Volta aqui, na aba Painel: pergunta antes e chama
        # o reiniciar_ultron() robusto do entalho (v6.7.4: processo
        # novo desvinculado; se falhar, continua aberto e avisa).
        linha_reiniciar = QHBoxLayout()
        linha_reiniciar.setSpacing(6)
        self.btn_reiniciar = QPushButton("Reiniciar Ultron")
        self.btn_reiniciar.setCursor(Qt.PointingHandCursor)
        self.btn_reiniciar.setFixedHeight(28)
        self.btn_reiniciar.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; padding: 4px 12px;"
        )
        self.btn_reiniciar.clicked.connect(self._confirmar_reiniciar)
        linha_reiniciar.addWidget(self.btn_reiniciar)
        # Desligar (v7.10.8): do lado do Reiniciar,
        # mesmo tamanho, rotulo exato. So o Ultron.
        self.btn_desligar = QPushButton("Desligar")
        self.btn_desligar.setCursor(Qt.PointingHandCursor)
        self.btn_desligar.setFixedHeight(28)
        self.btn_desligar.setToolTip(
            "Desliga só o Ultron (não o PC). Volta "
            "abrindo de novo ou no próximo login.")
        self.btn_desligar.setStyleSheet(
            "background-color: #450a0a; color: #fecaca; "
            "border: 1px solid #7f1d1d; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; "
            "padding: 4px 12px;")
        self.btn_desligar.clicked.connect(
            self._confirmar_desligar)
        linha_reiniciar.addWidget(self.btn_desligar)
        lbl_reiniciar = QLabel(
            "Reiniciar: processo novo, aviso ao voltar. "
            "Desligar: só o Ultron, não o PC.")
        lbl_reiniciar.setWordWrap(True)
        lbl_reiniciar.setStyleSheet("color: #71717a; font-size: 11px;")
        linha_reiniciar.addWidget(lbl_reiniciar)
        linha_reiniciar.addStretch()
        layout.addLayout(linha_reiniciar)

        # Abrir pílula (v7.11.5): as duas opções que
        # ele lembra, visíveis aqui — passando o
        # mouse (padrão) ou clicando. Mesma escolha
        # da aba Ultron, sincronizada.
        lbl_abrir_pilula = QLabel("Abrir pílula:")
        lbl_abrir_pilula.setStyleSheet(
            "font-weight: bold;")
        layout.addWidget(lbl_abrir_pilula)
        linha_pilula = QHBoxLayout()
        linha_pilula.setSpacing(6)
        self.botoes_modo_pilula = {}
        for modo, rotulo in (
                ("mouse", "Passando mouse"),
                ("clicando", "Clicando")):
            b = QPushButton(rotulo)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(
                lambda _c=False, m=modo:
                self._escolher_modo_pilula(m))
            linha_pilula.addWidget(b)
            self.botoes_modo_pilula[modo] = b
        linha_pilula.addStretch()
        layout.addLayout(linha_pilula)

        # Modo defesa (v7.11.7): ele manda na casa
        # e é a defesa do Senhor. Padrão ligado;
        # desligar aqui para a autonomia/auditoria.
        lbl_defesa = QLabel("Modo defesa:")
        lbl_defesa.setStyleSheet("font-weight: bold;")
        layout.addWidget(lbl_defesa)
        linha_defesa = QHBoxLayout()
        linha_defesa.setSpacing(6)
        self.botoes_defesa = {}
        for ligado, rotulo in ((True, "Ligado"),
                               (False, "Desligado")):
            b = QPushButton(rotulo)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(
                lambda _c=False, v=ligado:
                self._escolher_defesa(v))
            linha_defesa.addWidget(b)
            self.botoes_defesa[ligado] = b
        lbl_defesa_txt = QLabel(
            "Ele vigia e cuida da casa sozinho; "
            "sistema, gasto e mensagem pra outra "
            "pessoa só com seu sim.")
        lbl_defesa_txt.setWordWrap(True)
        lbl_defesa_txt.setStyleSheet(
            "color: #71717a; font-size: 11px;")
        linha_defesa.addWidget(lbl_defesa_txt)
        linha_defesa.addStretch()
        layout.addLayout(linha_defesa)

        # Olho de Deus (v7.13.2): desativado por
        # padrao a pedido do Senhor; reativavel aqui.
        lbl_olho = QLabel("Olho de Deus:")
        lbl_olho.setStyleSheet("font-weight: bold;")
        layout.addWidget(lbl_olho)
        linha_olho = QHBoxLayout()
        linha_olho.setSpacing(6)
        self.botoes_olho = {}
        for ligado, rotulo in ((True, "Ligado"),
                               (False, "Desligado")):
            b = QPushButton(rotulo)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(
                lambda _c=False, v=ligado:
                self._escolher_olho(v))
            linha_olho.addWidget(b)
            self.botoes_olho[ligado] = b
        lbl_olho_txt = QLabel(
            "Desligado: fora do menu e sem buscar "
            "nada. Ligado volta ao menu ao reiniciar.")
        lbl_olho_txt.setWordWrap(True)
        lbl_olho_txt.setStyleSheet(
            "color: #71717a; font-size: 11px;")
        linha_olho.addWidget(lbl_olho_txt)
        linha_olho.addStretch()
        layout.addLayout(linha_olho)

        layout.addStretch()
        self.atualizar()
        self._atualizar_botoes_modo_pilula()
        self._atualizar_botoes_defesa()
        self._atualizar_botoes_olho()

    def _escolher_modo_pilula(self, modo):
        janela = self.janela_principal
        escolher = getattr(
            janela, "_escolher_modo_entalho", None)
        if callable(escolher):
            escolher(modo)
        self._atualizar_botoes_modo_pilula()
        self.atualizar()

    def _atualizar_botoes_modo_pilula(self):
        modo_atual = getattr(
            self.janela_principal, "entalho_modo",
            "mouse")
        for modo, b in getattr(
                self, "botoes_modo_pilula",
                {}).items():
            if modo == modo_atual:
                b.setStyleSheet(
                    "background-color: #263318; "
                    "color: #a3e635; border: 1px "
                    "solid #365314; border-radius: "
                    "6px; font-weight: bold; "
                    "font-size: 12px;")
            else:
                b.setStyleSheet(
                    "background-color: #18191d; "
                    "color: #f4f4f5; border: 1px "
                    "solid #27272a; border-radius: "
                    "6px; font-size: 12px;")

    def _escolher_defesa(self, ligado):
        try:
            import defesa_casa as _defesa
            _defesa.definir_ligado(bool(ligado))
        except Exception:
            pass
        self._atualizar_botoes_defesa()

    def _atualizar_botoes_defesa(self):
        try:
            import defesa_casa as _defesa
            atual = _defesa.esta_ligado()
        except Exception:
            atual = True
        for ligado, b in getattr(
                self, "botoes_defesa", {}).items():
            if ligado == atual:
                b.setStyleSheet(
                    "background-color: #263318; "
                    "color: #a3e635; border: 1px "
                    "solid #365314; border-radius: "
                    "6px; font-weight: bold; "
                    "font-size: 12px;")
            else:
                b.setStyleSheet(
                    "background-color: #18191d; "
                    "color: #f4f4f5; border: 1px "
                    "solid #27272a; border-radius: "
                    "6px; font-size: 12px;")

    def _escolher_olho(self, ligado):
        try:
            import olho_deus as _olho
            _olho.definir_ativado(bool(ligado))
        except Exception:
            pass
        self._atualizar_botoes_olho()

    def _atualizar_botoes_olho(self):
        try:
            import olho_deus as _olho
            atual = _olho.esta_ativado()
        except Exception:
            atual = False
        for ligado, b in getattr(
                self, "botoes_olho", {}).items():
            if ligado == atual:
                b.setStyleSheet(
                    "background-color: #263318; "
                    "color: #a3e635; border: 1px "
                    "solid #365314; border-radius: "
                    "6px; font-weight: bold; "
                    "font-size: 12px;")
            else:
                b.setStyleSheet(
                    "background-color: #18191d; "
                    "color: #f4f4f5; border: 1px "
                    "solid #27272a; border-radius: "
                    "6px; font-size: 12px;")

    def ao_entrar(self):
        self.atualizar()
        self._atualizar_botoes_modo_pilula()
        self._atualizar_botoes_defesa()
        self._atualizar_botoes_olho()

    def _confirmar_reiniciar(self):
        # Confirma antes de reiniciar, pra não ser um clique
        # acidental. O caminho robusto fica no entalho (v6.7.4).
        janela = self.janela_principal
        if janela is None:
            return
        reiniciar = getattr(janela, "reiniciar_ultron", None)
        if not callable(reiniciar):
            return
        resposta = QMessageBox.question(
            self, "Reiniciar Ultron",
            "Reiniciar de verdade? Fecho este processo, "
            "abro um novinho e aviso na Conversa quando "
            "voltar. Visual não precisa disto: muda na "
            "hora.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta == QMessageBox.Yes:
            reiniciar()

    def _confirmar_desligar(self):
        # Confirmacao do entalho (dois cliques no
        # total); sem janela, nao faz nada.
        janela = self.janela_principal
        if janela is None:
            return
        confirmar = getattr(
            janela, "_confirmar_desligar", None)
        if callable(confirmar):
            confirmar()
            return
        desligar = getattr(
            janela, "desligar_ultron", None)
        if callable(desligar):
            desligar(origem="botao")

    # --- navegação para o chat (sem microfone, sem voz) ---
    def _ir_conversar(self):
        janela = self.janela_principal
        if janela is None:
            return
        try:
            trocar = getattr(janela, "trocar_tela", None)
            if callable(trocar):
                trocar(8, "Conversa")
                return
            stack = getattr(janela, "stack", None)
            if stack is not None:
                stack.setCurrentIndex(8)
        except Exception:
            pass

    def _ir_para_chat_focar(self):
        # "Falar com Ultron": só vai para a Conversa e foca o campo.
        # Não liga microfone; voz de saída é a aba Voz (v6.9.7).
        janela = self.janela_principal
        if janela is None:
            return
        try:
            ir_focar = getattr(janela, "_ir_para_chat_focar", None)
            if callable(ir_focar):
                ir_focar()
                return
            self._ir_conversar()
            campo = getattr(janela, "input_cmd", None)
            if campo is not None:
                campo.setFocus()
        except Exception:
            pass

    def _enviar_chip(self, texto):
        janela = self.janela_principal
        if janela is None:
            return
        try:
            enviar = getattr(janela, "enviar_mensagem_texto", None)
            if callable(enviar):
                enviar(texto)
        except Exception:
            pass

    # --- valores reais dos cartões ---
    def _texto_saudacao(self):
        if saudacao_por_horario is None:
            return "Olá, Senhor!"
        try:
            return saudacao_por_horario()
        except Exception:
            return "Olá, Senhor!"

    def _contar_tarefas_pendentes(self):
        try:
            if carregar_tarefas is None:
                return 0
            return len([t for t in carregar_tarefas() if not t.get("feita")])
        except Exception:
            return 0

    def _contar_lembretes_pendentes(self):
        try:
            if carregar_lembretes is None:
                return 0
            return len([l for l in carregar_lembretes() if not l.get("feito")])
        except Exception:
            return 0

    def calcular_valores(self):
        """Devolve {chave: texto} com os valores reais dos cartões."""
        janela = self.janela_principal
        valores = {}
        try:
            if resolver_provedor is not None and janela is not None:
                provedor, _chave, _modelo = resolver_provedor(janela)
                modo = {"auto": "Automático", "escolha": "Escolha", "local": "No PC"}.get(
                    getattr(janela, "modo_cerebro", "auto"), "Automático")
                valores["cerebro"] = f"{modo} • {provedor.capitalize()}"
            else:
                valores["cerebro"] = "Ollama"
        except Exception:
            valores["cerebro"] = "Ollama"
        try:
            if janela is None:
                raise AttributeError("sem janela principal")
            modo_ent = "Mouse" if getattr(janela, "entalho_modo", "mouse") == "mouse" else "Clicando"
            valores["entalho"] = f"{modo_ent} • {getattr(janela, 'tempo_abrir_ms', 120)} ms"
        except Exception:
            valores["entalho"] = "—"
        try:
            if janela is None:
                raise AttributeError("sem janela principal")
            valores["visual"] = (
                f"{getattr(janela, 'cor_entalho', 'Preto')} • "
                f"{getattr(janela, 'visual', 'Clássico')}"
            )
        except Exception:
            valores["visual"] = "—"
        valores["tarefas"] = f"{self._contar_tarefas_pendentes()} pendentes"
        try:
            if carregar_rotinas is None:
                raise AttributeError("sem rotinas")
            dados_rot = carregar_rotinas()
            hoje = dados_rot.get(datetime.now().date().isoformat(), {})
            feitas = sum(len(v) for v in hoje.values())
            total = sum(len(p) for p in ROTINAS.values())
            valores["rotinas"] = f"{feitas}/{total} passos hoje"
        except Exception:
            valores["rotinas"] = "—"
        valores["lembretes"] = f"{self._contar_lembretes_pendentes()} ativos"
        try:
            _total, _usado, livre = shutil.disk_usage("/")
            valores["meupc"] = f"{livre // (2 ** 30)} GB livres"
        except Exception:
            valores["meupc"] = "—"
        # Celular de verdade (v6.9.5): estado do bot.
        try:
            import telegram_bot as _tg
            valores["celular"] = _tg.obter_servico(
            ).texto_estado_curto()
        except Exception:
            valores["celular"] = "Telegram"
        return valores

    def atualizar(self):
        """Atualiza a saudação e os 8 cartões com os valores atuais."""
        try:
            self.lbl_saudacao.setText(self._texto_saudacao())
        except Exception:
            pass
        for chave, texto in self.calcular_valores().items():
            try:
                self.labels_status[chave].setText(texto)
            except Exception:
                pass

    def showEvent(self, event):
        super().showEvent(event)
        self.atualizar()
