# config_google.py — Ultron v6.4
# Aba "Google" da tela de Configurações: Gmail + Agenda SEM OAuth
# (google_simples.py). Três campos e pronto:
# - e-mail do Gmail + senha de app (16 caracteres)
# - URL secreta da Agenda no formato iCal
# Salva em google_config.json (só o dono lê). Botões Testar leem de
# verdade (só leitura) e mostram o resultado aqui mesmo.
#
# Regras seguidas (as mesmas do resto do Ultron):
# - PyQt5, 1 QScrollArea no app, so na Conversa (v6.7.6), sem QComboBox
# - sem HTML <font> em QPushButton (no Mint mostra o código literal)
# - botões pequenos de 28 px, tema escuro #121316
# - a senha de app aparece escondida (bolinhas) e nunca vai para
#   prompt de IA nenhum; fica só no google_config.json
import threading

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget,
)

try:
    import google_simples
except Exception:
    google_simples = None

ESTILO_CAMPO = (
    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
    "border-radius: 6px; font-size: 12px; padding: 4px 8px;"
)
ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
    "border-radius: 6px; font-size: 12px; padding: 0 10px;"
)
ESTILO_BOTAO_VERDE = (
    "background-color: #263318; color: #a3e635; border: 1px solid #3f6212; "
    "border-radius: 6px; font-size: 12px; padding: 0 10px;"
)
ESTILO_ROTULO = "color: #a1a1aa; font-size: 12px;"


class TelaGoogleTab(QWidget):
    """Aba Google (Gmail + Agenda sem OAuth) das Configurações."""

    _resultado = pyqtSignal(str)

    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 10, 16, 10)
        layout.setSpacing(6)

        titulo = QLabel("Gmail e Agenda — sem OAuth, só leitura")
        titulo.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(titulo)

        ajuda = QLabel(
            "Senha de app: myaccount.google.com > Segurança > Senhas de app "
            "(precisa da verificação em duas etapas ligada). "
            "Agenda: Google Agenda > Configurações > sua agenda > "
            "\"Endereço secreto no formato iCal\".")
        ajuda.setWordWrap(True)
        ajuda.setStyleSheet(ESTILO_ROTULO)
        layout.addWidget(ajuda)

        layout.addWidget(self._rotulo("E-mail do Gmail"))
        self.campo_email = self._campo("seuemail@gmail.com")
        layout.addWidget(self.campo_email)

        layout.addWidget(self._rotulo("Senha de app (16 caracteres)"))
        self.campo_senha = self._campo("xxxx xxxx xxxx xxxx")
        self.campo_senha.setEchoMode(QLineEdit.Password)
        # v7.12.2: e-mail e URL iCal tambem
        # mascarados na exibicao (print nao vaza).
        self.campo_email.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.campo_senha)

        # v7.12.3: dois fatores — pergunta se tem;
        # se sim, qual e; se nao, clica Nao e segue.
        # Codigo so no PC local, no momento do uso,
        # mascarado e apagado depois: nunca
        # guardado/log/print/Telegram.
        self.dois_fatores = None
        layout.addWidget(self._rotulo(
            "Tem autenticação em dois fatores? "
            "Se não tiver, clica Não."))
        linha_2fa = QHBoxLayout()
        linha_2fa.setSpacing(6)
        self.botoes_2fa = {}
        for chave, rotulo in (
                ("nao", "Não"), ("app", "App"),
                ("sms", "SMS"), ("chave", "Chave"),
                ("senha_app", "Senha de app")):
            b = self._botao(
                rotulo, ESTILO_BOTAO,
                lambda _c=False, k=chave:
                self._escolher_2fa(k))
            self.botoes_2fa[chave] = b
            linha_2fa.addWidget(b)
        linha_2fa.addStretch()
        layout.addLayout(linha_2fa)
        self.campo_codigo = self._campo(
            "código de dois fatores (só no "
            "momento do uso, não fica guardado)")
        self.campo_codigo.setEchoMode(
            QLineEdit.Password)
        layout.addWidget(self.campo_codigo)

        layout.addWidget(self._rotulo("URL secreta da Agenda (iCal, termina em .ics)"))
        self.campo_ical = self._campo("https://calendar.google.com/calendar/ical/.../basic.ics")
        self.campo_ical.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.campo_ical)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_salvar = self._botao("Salvar", ESTILO_BOTAO_VERDE, self._salvar)
        self.btn_testar_gmail = self._botao("Testar Gmail", ESTILO_BOTAO,
                                            self._testar_gmail)
        self.btn_testar_agenda = self._botao("Testar Agenda", ESTILO_BOTAO,
                                             self._testar_agenda)
        linha.addWidget(self.btn_salvar)
        linha.addWidget(self.btn_testar_gmail)
        linha.addWidget(self.btn_testar_agenda)
        linha.addStretch()
        layout.addLayout(linha)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #a1a1aa; font-size: 12px; background-color: #18191d; "
            "padding: 8px 12px; border-radius: 10px;")
        layout.addWidget(self.lbl_status)
        layout.addStretch()

        self._resultado.connect(self._mostrar_resultado)
        self._carregar()

    # ------------------------------------------------------ pecinhas ---
    def _rotulo(self, texto):
        lbl = QLabel(texto)
        lbl.setStyleSheet(ESTILO_ROTULO)
        return lbl

    def _campo(self, exemplo):
        campo = QLineEdit()
        campo.setPlaceholderText(exemplo)
        campo.setFixedHeight(28)
        campo.setStyleSheet(ESTILO_CAMPO)
        return campo

    def _botao(self, texto, estilo, acao):
        b = QPushButton(texto)
        b.setCursor(Qt.PointingHandCursor)
        b.setFixedHeight(28)
        b.setStyleSheet(estilo)
        b.clicked.connect(acao)
        return b

    def _escolher_2fa(self, chave):
        if chave == "nao":
            self.dois_fatores = {"tem": False}
            texto = ("Sem dois fatores, anotado, "
                     "Senhor. É só salvar.")
        else:
            self.dois_fatores = {"tem": True,
                                 "tipo": chave}
            try:
                import conta_senha as _conta
                texto = _conta.texto_pede_codigo(
                    chave)
            except Exception:
                texto = "Dois fatores anotado, Senhor."
        for k, b in self.botoes_2fa.items():
            b.setStyleSheet(
                ESTILO_BOTAO_VERDE if k == chave
                else ESTILO_BOTAO)
        self.lbl_status.setText(texto)

    # --------------------------------------------------------- acoes ---
    def _carregar(self):
        if google_simples is None:
            self.lbl_status.setText("google_simples.py não encontrado.")
            return
        config = google_simples.carregar_config()
        self.campo_email.setText(config.get("gmail_endereco", ""))
        self.campo_senha.setText(config.get("gmail_senha_app", ""))
        self.campo_ical.setText(config.get("agenda_ical_url", ""))
        partes = []
        partes.append("Gmail: configurado." if google_simples.gmail_configurado(config)
                      else "Gmail: falta preencher.")
        partes.append("Agenda: configurada." if google_simples.agenda_configurada(config)
                      else "Agenda: falta preencher.")
        self.lbl_status.setText(" ".join(partes) +
                                " Os dois são segredo: não compartilhe.")

    def _salvar(self):
        if google_simples is None:
            return False
        # v7.12.2: e-mail+senha juntos, mascarados,
        # testa antes de guardar no cofre. Nunca
        # Telegram/print/log.
        email = self.campo_email.text().strip()
        senha = self.campo_senha.text()
        ical = self.campo_ical.text().strip()
        if email and senha.strip() \
                and self.dois_fatores is None:
            # v7.12.3: pergunta antes de guardar.
            try:
                import conta_senha as _conta
                self.lbl_status.setText(
                    _conta.pergunta_dois_fatores(
                        "Gmail"))
            except Exception:
                self.lbl_status.setText(
                    "Senhor, tem autenticação em "
                    "dois fatores? Se não tiver, "
                    "clica Não.")
            return False
        if email and senha.strip():
            def _testar(e, s):
                _emails, erro = google_simples.listar_nao_lidos(
                    1, config={"gmail_endereco": e,
                               "gmail_senha_app": s.replace(" ", ""),
                               "agenda_ical_url": ical})
                return (not erro), erro
            def _guardar(e, s):
                google_simples.salvar_config(e, s, ical)
                return True
            codigo = self.campo_codigo.text().strip() \
                or None
            try:
                import conta_senha as _conta
                _ok, texto = _conta.registrar_nova(
                    "Gmail", email, senha,
                    testar=_testar, guardar=_guardar,
                    dois_fatores=self.dois_fatores,
                    codigo=codigo)
            except Exception:
                _ok, texto = False, (
                    "Tropecei testando/guardando, "
                    "Senhor — nada foi guardado.")
            finally:
                # Codigo e de uso unico: apaga da
                # tela na hora, nunca fica guardado.
                self.campo_codigo.clear()
            self.lbl_status.setText(texto)
            if _ok:
                self._carregar()
                self.lbl_status.setText(texto)
            return _ok
        try:
            google_simples.salvar_config(email, senha, ical)
            self._carregar()
            self.lbl_status.setText(
                "Guardado no cofre, mascarado. Pra "
                "valer, e-mail e senha juntos, Senhor.")
        except Exception:
            self.lbl_status.setText(
                "Não consegui guardar, Senhor — "
                "nada ficou salvo.")
            return False
        return True

    def _mostrar_resultado(self, texto):
        self.lbl_status.setText(texto)
        self.btn_testar_gmail.setEnabled(True)
        self.btn_testar_agenda.setEnabled(True)

    def _testar_gmail(self):
        if not self._salvar():
            return
        self.btn_testar_gmail.setEnabled(False)
        self.lbl_status.setText("Testando o Gmail (só leitura)...")

        def trabalho():
            emails, erro = google_simples.listar_nao_lidos(10)
            if erro:
                self._resultado.emit(erro)
            elif not emails:
                self._resultado.emit("Gmail ok: nenhum e-mail não lido.")
            else:
                importantes = sum(1 for e in emails if e.get("importante"))
                self._resultado.emit(
                    "Gmail ok: %d não lidos (%d importantes). "
                    "Pede no chat: \"meus e-mails\"." % (len(emails), importantes))

        threading.Thread(target=trabalho, daemon=True).start()

    def _testar_agenda(self):
        if not self._salvar():
            return
        self.btn_testar_agenda.setEnabled(False)
        self.lbl_status.setText("Testando a Agenda (só leitura)...")

        def trabalho():
            eventos, erro = google_simples.listar_eventos_hoje(8)
            if erro:
                self._resultado.emit(erro)
            elif not eventos:
                self._resultado.emit("Agenda ok: nada marcado para hoje.")
            else:
                primeiro = eventos[0]
                self._resultado.emit(
                    "Agenda ok: %d compromisso(s) hoje. Primeiro: %s %s. "
                    "Pede no chat: \"agenda de hoje\"."
                    % (len(eventos), primeiro["hora"], primeiro["titulo"]))

        threading.Thread(target=trabalho, daemon=True).start()
