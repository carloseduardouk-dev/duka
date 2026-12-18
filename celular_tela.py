# celular_tela.py — Ultron v7.5.4 (base v7.5.3)
# v7.5.4: secao BOT PRIVADO na coluna da direita —
# quem pode usar, quem pediu, e os comandos do dono
# (aprova/recusa/revoga), sem rolagem nova.
# v7.2.5: secao WhatsApp (whatsapp_tela.py) ao lado do
# Telegram, alternando por botoes: avisos so de quem
# importa + mandar com confirmacao, estrutura honesta
# sem fingir conexao real (automacao de navegador e
# fragil e pode bloquear o numero dele).
# v7.1.4: showEvent/ao_entrar protegidos — erro nesta
# tela vira aviso na Conversa, nunca fecha o Ultron
# (mesma protecao da tela Noticias, defeito do clique
# em Notificacoes que fechava o programa).
# v7.1.3 (print do Carlos): a tela mostrava "Ultimo
# tropeco: o Telegram respondeu erro 409 Conflict..."
# em ingles cru, pra sempre. Agora o estado e um
# cartao claro (ligado/pareado, com quem, qual bot),
# o tropeco so aparece ENQUANTO esta acontecendo e
# em portugues simples ("outra copia minha tambem
# estava falando com o Telegram — estou esperando ela
# terminar, sem brigar"), e some quando resolve.
# Sem parede de texto: pareado, o passo a passo do
# BotFather sai de cena e entram so dicas curtas.
# Tela Celular de verdade: bot do Telegram pra falar
# com o Ultron pelo celular, escolha do Carlos. O
# token so e digitado no campo mascarado e some da
# tela assim que salva: nunca vai pra Conversa,
# Diario, correio ou log (ver telegram_bot.py).
# Regras: PyQt5, sem rolagem nova (1 QScrollArea no
# app, so na Conversa), sem QComboBox, botoes de
# 28 px, sem HTML <font> em QPushButton.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QFrame, QStackedWidget,
)
from PyQt5.QtCore import Qt, QTimer

try:
    import telegram_bot
except Exception:
    telegram_bot = None
try:
    from whatsapp_tela import SecaoWhatsApp
except Exception:
    SecaoWhatsApp = None
try:
    from tailscale_tela import CartaoTailscale
except Exception:
    CartaoTailscale = None

_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 10px;")
_ESTILO_BOTAO_VERDE = (
    "background-color: #365314; color: #ecfccb; "
    "border: 1px solid #4d7c0f; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; padding: 2px 10px;")
_ESTILO_CARTAO = (
    "background-color: #18191d; border: 1px solid "
    "#27272a; border-radius: 10px;")


def _botao(texto, verde=False):
    btn = QPushButton(texto)
    btn.setCursor(Qt.PointingHandCursor)
    btn.setFixedHeight(28)
    btn.setStyleSheet(
        _ESTILO_BOTAO_VERDE if verde else _ESTILO_BOTAO)
    return btn


def _rotulo_secao(texto):
    lbl = QLabel(texto)
    lbl.setStyleSheet(
        "color: #71717a; font-size: 11px; "
        "font-weight: bold;")
    return lbl


class TelaCelular(QWidget):
    """Tela Celular. Uso: TelaCelular(janela, tamanho)."""

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13, servico=None):
        super().__init__(janela_principal)
        self.janela_principal = janela_principal
        try:
            tamanho = int(getattr(
                janela_principal, "tamanho_atual",
                tamanho_padrao) or tamanho_padrao)
        except Exception:
            tamanho = 13
        self.tamanho_atual = tamanho
        if servico is not None:
            self.servico = servico
        elif janela_principal is not None and getattr(
                janela_principal, "servico_telegram",
                None) is not None:
            self.servico = janela_principal.servico_telegram
        elif telegram_bot is not None:
            self.servico = telegram_bot.obter_servico()
        else:
            self.servico = None

        # v7.2.5: duas secoes (Telegram | WhatsApp) por
        # botoes pequenos, sem rolagem. O conteudo do
        # Telegram continua igual, na pagina 0.
        externo = QVBoxLayout(self)
        externo.setContentsMargins(14, 10, 14, 10)
        externo.setSpacing(7)
        linha_secoes = QHBoxLayout()
        linha_secoes.setSpacing(4)
        self.btn_secao_telegram = _botao("Telegram")
        self.btn_secao_telegram.clicked.connect(
            lambda: self._mostrar_secao_celular(0))
        linha_secoes.addWidget(self.btn_secao_telegram)
        self.btn_secao_whatsapp = _botao("WhatsApp")
        self.btn_secao_whatsapp.clicked.connect(
            lambda: self._mostrar_secao_celular(1))
        linha_secoes.addWidget(self.btn_secao_whatsapp)
        linha_secoes.addStretch()
        externo.addLayout(linha_secoes)
        self.paginas_celular = QStackedWidget(self)
        externo.addWidget(self.paginas_celular, stretch=1)
        pagina_telegram = QWidget()
        self.paginas_celular.addWidget(pagina_telegram)
        if SecaoWhatsApp is not None:
            try:
                self.secao_whatsapp = SecaoWhatsApp(
                    janela_principal, tamanho)
            except Exception:
                self.secao_whatsapp = None
        else:
            self.secao_whatsapp = None
        if self.secao_whatsapp is None:
            self.secao_whatsapp = QLabel(
                "A seção WhatsApp não carregou nesta "
                "instalação, Senhor — não finjo conexão.")
            self.secao_whatsapp.setWordWrap(True)
        self.paginas_celular.addWidget(self.secao_whatsapp)
        self.paginas_celular.setCurrentIndex(0)
        layout = QVBoxLayout(pagina_telegram)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(7)

        lbl_titulo = QLabel("Celular — Ultron no Telegram")
        lbl_titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold; "
            "color: #2dd4bf;" % (self.tamanho_atual + 4))
        layout.addWidget(lbl_titulo)

        lbl_explica = QLabel(
            "Você fala comigo pelo celular igualzinho à "
            "Conversa do PC. Bot privado: só você manda, "
            "e outro só usa se você aprovar.")
        lbl_explica.setWordWrap(True)
        lbl_explica.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        layout.addWidget(lbl_explica)

        colunas = QHBoxLayout()
        colunas.setSpacing(14)
        esquerda = QVBoxLayout()
        esquerda.setSpacing(7)
        direita = QVBoxLayout()
        direita.setSpacing(7)
        colunas.addLayout(esquerda, stretch=3)
        colunas.addLayout(direita, stretch=2)
        layout.addLayout(colunas, stretch=1)

        # ----- esquerda: cartao de estado -----
        cartao = QFrame()
        cartao.setStyleSheet(_ESTILO_CARTAO)
        dentro = QVBoxLayout(cartao)
        dentro.setContentsMargins(12, 10, 12, 10)
        dentro.setSpacing(3)

        self.lbl_estado = QLabel("")
        self.lbl_estado.setWordWrap(True)
        self.lbl_estado.setStyleSheet(
            "color: #a3e635; font-size: 15px; "
            "font-weight: bold; border: none;")
        dentro.addWidget(self.lbl_estado)

        self.lbl_detalhe = QLabel("")
        self.lbl_detalhe.setWordWrap(True)
        self.lbl_detalhe.setStyleSheet(
            "color: #a1a1aa; font-size: 12px; "
            "border: none;")
        dentro.addWidget(self.lbl_detalhe)

        # Tropeco: so enquanto esta acontecendo, em
        # portugues simples. Resolveu, some (v7.1.3).
        self.lbl_tropeco = QLabel("")
        self.lbl_tropeco.setWordWrap(True)
        self.lbl_tropeco.setStyleSheet(
            "color: #fbbf24; font-size: 12px; "
            "border: none;")
        self.lbl_tropeco.hide()
        dentro.addWidget(self.lbl_tropeco)
        esquerda.addWidget(cartao)

        self.lbl_codigo = QLabel("")
        self.lbl_codigo.setWordWrap(True)
        self.lbl_codigo.setAlignment(Qt.AlignCenter)
        self.lbl_codigo.setStyleSheet(
            "color: #f4f4f5; font-size: 15px; "
            "font-weight: bold; background-color: #18191d; "
            "border: 1px dashed #4d7c0f; "
            "border-radius: 10px; padding: 8px;")
        self.lbl_codigo.hide()
        esquerda.addWidget(self.lbl_codigo)

        # ----- esquerda: botoes do bot -----
        esquerda.addWidget(_rotulo_secao("BOT"))
        linha_bot = QHBoxLayout()
        linha_bot.setSpacing(6)
        self.btn_ligar = _botao("Ligar o bot", verde=True)
        self.btn_ligar.clicked.connect(self._alternar_ligado)
        linha_bot.addWidget(self.btn_ligar, stretch=1)
        self.btn_parear = _botao("Gerar novo código")
        self.btn_parear.clicked.connect(self._parear_acao)
        linha_bot.addWidget(self.btn_parear, stretch=1)
        esquerda.addLayout(linha_bot)

        linha_avisos = QHBoxLayout()
        linha_avisos.setSpacing(6)
        self.btn_avisos = _botao("Avisos: ligados")
        self.btn_avisos.clicked.connect(self._alternar_avisos)
        linha_avisos.addWidget(self.btn_avisos, stretch=1)
        self.btn_teste = _botao("Testar aviso")
        self.btn_teste.clicked.connect(self._aviso_teste)
        linha_avisos.addWidget(self.btn_teste, stretch=1)
        esquerda.addLayout(linha_avisos)

        # ----- esquerda: token -----
        esquerda.addWidget(_rotulo_secao(
            "TOKEN (CHAVE DO BOT)"))
        self.campo_token = QLineEdit()
        self.campo_token.setEchoMode(QLineEdit.Password)
        self.campo_token.setPlaceholderText(
            "Token do bot (fica mascarado)")
        self.campo_token.setFixedHeight(28)
        self.campo_token.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; "
            "border-radius: 6px; font-size: 12px; "
            "padding: 2px 8px;")
        self.campo_token.returnPressed.connect(
            self._salvar_token)
        esquerda.addWidget(self.campo_token)

        linha_token = QHBoxLayout()
        linha_token.setSpacing(6)
        self.btn_salvar_token = _botao("Salvar token", verde=True)
        self.btn_salvar_token.clicked.connect(
            self._salvar_token)
        linha_token.addWidget(self.btn_salvar_token, stretch=1)
        self.btn_apagar_token = _botao("Apagar token")
        self.btn_apagar_token.clicked.connect(
            self._apagar_token)
        linha_token.addWidget(self.btn_apagar_token, stretch=1)
        esquerda.addLayout(linha_token)

        self.lbl_resultado = QLabel("")
        self.lbl_resultado.setWordWrap(True)
        self.lbl_resultado.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        esquerda.addWidget(self.lbl_resultado)
        esquerda.addStretch()

        # ----- direita: ajuda curta, conforme o estado -----
        self.lbl_passo_titulo = QLabel("")
        self.lbl_passo_titulo.setStyleSheet(
            "font-weight: bold; font-size: 12px;")
        direita.addWidget(self.lbl_passo_titulo)
        self.lbl_passos = QLabel("")
        self.lbl_passos.setWordWrap(True)
        self.lbl_passos.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        direita.addWidget(self.lbl_passos)
        lbl_aviso = QLabel(
            "⚠ O token é a chave do bot: cola só neste "
            "campo, nunca no chat nem pra ninguém.")
        lbl_aviso.setWordWrap(True)
        lbl_aviso.setStyleSheet(
            "color: #fbbf24; font-size: 12px; "
            "font-weight: bold;")
        direita.addWidget(lbl_aviso)

        # ----- direita: bot privado (v7.5.4) -----
        direita.addWidget(_rotulo_secao("BOT PRIVADO"))
        self.lbl_privado = QLabel("")
        self.lbl_privado.setWordWrap(True)
        self.lbl_privado.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        direita.addWidget(self.lbl_privado)

        # ----- direita: Tailscale (v7.17.7) -----
        # Foto do Senhor: pediu o Tailscale aqui na
        # aba Celular e nao via em lugar nenhum.
        direita.addWidget(_rotulo_secao("TAILSCALE"))
        self.cartao_tailscale = None
        if CartaoTailscale is not None:
            try:
                self.cartao_tailscale = \
                    CartaoTailscale(janela_principal)
            except Exception:
                self.cartao_tailscale = None
        if self.cartao_tailscale is None:
            aviso_ts = QLabel(
                "O cartão do Tailscale não carregou "
                "nesta instalação, Senhor — atualizar "
                "o Ultron resolve.")
            aviso_ts.setWordWrap(True)
            aviso_ts.setStyleSheet(
                "color: #fbbf24; font-size: 12px;")
            direita.addWidget(aviso_ts)
        else:
            direita.addWidget(self.cartao_tailscale)
        direita.addStretch()

        btn_voltar = _botao("← Voltar ao Início")
        btn_voltar.clicked.connect(self._voltar)
        layout.addWidget(btn_voltar)

        # Atualiza o estado enquanto a tela esta aberta
        # (pareamento chega pela thread do bot). Nunca
        # mexe no campo do token.
        self._timer = QTimer(self)
        self._timer.timeout.connect(self.atualizar_estado)
        self.atualizar_estado()

    def _mostrar_secao_celular(self, indice):
        try:
            self.paginas_celular.setCurrentIndex(indice)
            if indice == 1 and hasattr(
                    self.secao_whatsapp, "ao_entrar"):
                self.secao_whatsapp.ao_entrar()
        except Exception:
            pass

    # ----- ciclo de vida -----
    def ao_entrar(self):
        try:
            self.atualizar_estado()
        except Exception:
            pass
        cartao = getattr(
            self, "cartao_tailscale", None)
        if cartao is not None:
            try:
                cartao.ao_entrar()
            except Exception:
                pass
        try:
            self._timer.start(2000)
        except Exception:
            pass

    def showEvent(self, event):
        # Excecao aqui escapava do clique no menu e o
        # PyQt5 abortava o programa (v7.1.4): erro vira
        # aviso na Conversa, nunca fechamento.
        try:
            super().showEvent(event)
            self.ao_entrar()
        except Exception as exc:
            avisar = getattr(
                self.janela_principal,
                "_avisar_erro_tela", None)
            if callable(avisar):
                try:
                    avisar("Celular", 9, exc)
                except Exception:
                    pass

    def hideEvent(self, event):
        try:
            self._timer.stop()
        except Exception:
            pass
        super().hideEvent(event)

    def _voltar(self):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "trocar_tela"):
            try:
                janela.trocar_tela(1, "Início")
            except Exception:
                pass

    # ----- estado -----
    def _mostrar_tropeco(self, texto):
        texto = str(texto or "").strip()
        if texto:
            # Portugues simples, primeira letra maiuscula.
            self.lbl_tropeco.setText(
                "⚠ " + texto[:1].upper() + texto[1:])
            self.lbl_tropeco.show()
        else:
            self.lbl_tropeco.setText("")
            self.lbl_tropeco.hide()

    def atualizar_estado(self):
        if self.servico is None:
            self.lbl_estado.setText("○ Bot indisponível")
            self.lbl_detalhe.setText(
                "O módulo do Telegram não carregou nesta "
                "instalação (cópia incompleta).")
            self._mostrar_tropeco("")
            self.lbl_codigo.hide()
            self._ajuda("sem_modulo")
            return
        try:
            publico = self.servico.estado_publico()
        except Exception:
            self.lbl_estado.setText("○ Bot")
            self.lbl_detalhe.setText(
                "Não consegui conferir o estado agora.")
            return

        esperando = bool(publico.get(
            "aguardando_outra_instancia"))
        if not publico["tem_token"]:
            titulo, cor = "○ Sem token ainda", "#a1a1aa"
            detalhe = ("Cria o bot no @BotFather e cola "
                       "o token aqui embaixo.")
            ajuda = "sem_token"
        elif not publico["ligado"]:
            titulo, cor = "○ Desligado", "#a1a1aa"
            detalhe = ("Token guardado. Aperta Ligar o "
                       "bot pra falar pelo celular.")
            ajuda = "desligado"
        elif esperando:
            titulo, cor = ("◐ Esperando a outra cópia",
                           "#fbbf24")
            detalhe = ("Outra cópia minha está escutando "
                       "o bot. Eu espero ela terminar e "
                       "retomo sozinho, sem brigar.")
            ajuda = "pareado" if publico["pareado"] \
                else "parear"
        elif publico["pareado"]:
            titulo, cor = "● Ligado e pareado", "#a3e635"
            quem = publico["nome_pareado"] or "Carlos"
            if publico["username_pareado"]:
                quem += " (@%s)" % publico["username_pareado"]
            detalhe = "Pareado com %s." % quem
            if publico["bot_username"]:
                detalhe += " Bot: @%s." % (
                    publico["bot_username"])
            detalhe += " Pode me chamar pelo celular."
            ajuda = "pareado"
        else:
            titulo, cor = ("● Ligado, aguardando "
                           "pareamento", "#fbbf24")
            detalhe = ("Manda o código abaixo pro bot "
                       "no Telegram que eu reconheço você.")
            if publico["bot_username"]:
                detalhe += " Bot: @%s." % (
                    publico["bot_username"])
            ajuda = "parear"
        self.lbl_estado.setText(titulo)
        self.lbl_estado.setStyleSheet(
            "color: %s; font-size: 15px; font-weight: "
            "bold; border: none;" % cor)
        self.lbl_detalhe.setText(detalhe)
        # ultimo_erro do servico ja e so o tropeco
        # acontecendo agora, traduzido (v7.1.3).
        self._mostrar_tropeco(publico.get("ultimo_erro"))
        self._ajuda(ajuda)

        if publico["ligado"] and not publico["pareado"] \
                and publico["tem_token"]:
            try:
                codigo = self.servico.codigo_atual()
            except Exception:
                codigo = ""
            if codigo:
                self.lbl_codigo.setText(
                    "Código de pareamento: %s\n"
                    "Manda esse código pro bot no "
                    "Telegram (vale 10 minutos)." % codigo)
                self.lbl_codigo.show()
            else:
                self.lbl_codigo.hide()
        else:
            self.lbl_codigo.hide()

        self.campo_token.setPlaceholderText(
            "Colar token novo (fica mascarado)"
            if publico["tem_token"] else
            "Token do bot (fica mascarado)")
        self.btn_ligar.setText(
            "Desligar o bot" if publico["ligado"]
            else "Ligar o bot")
        self.btn_parear.setText(
            "Desparear / trocar" if publico["pareado"]
            else "Gerar novo código")
        self.btn_avisos.setText(
            "Avisos: %s"
            % ("ligados" if publico["avisos"]
               else "desligados"))
        self._atualizar_privado(publico)

    def _atualizar_privado(self, publico):
        """Quem pode usar / quem pediu (v7.5.4), curto
        e sem rolagem: lista capada, resto no comando."""
        rotulo = getattr(self, "lbl_privado", None)
        if rotulo is None:
            return
        aprovados = publico.get("aprovados") or []
        pendentes = publico.get("pedidos_pendentes") \
            or []
        linhas = []
        if aprovados:
            linhas.append("Podem usar: "
                          + "; ".join(aprovados[:4])
                          + ("…" if len(aprovados) > 4
                             else ""))
        else:
            linhas.append("Só você pode usar por "
                          "enquanto.")
        if pendentes:
            linhas.append("Pediu acesso: "
                          + "; ".join(pendentes[:3])
                          + ("…" if len(pendentes) > 3
                             else ""))
        linhas.append(
            "Estranho fica em silêncio e só gera um "
            "pedido pra você. Na Conversa ou no seu "
            "Telegram: 'aprova <id>', 'recusa <id>', "
            "'revoga <nome/id>', 'quem pode usar o "
            "bot?'. Aprovado só usa comando simples "
            "(hora, clima, luz, TV, volume, música).")
        rotulo.setText("\n".join(linhas))

    def _ajuda(self, estado):
        """Coluna da direita curta e conforme o momento:
        pareado nao precisa do passo a passo de novo."""
        if estado == "pareado":
            titulo = "Tudo certo por aqui ✓"
            texto = (
                "• Fala comigo no bot igual à Conversa: "
                "pede, pergunta, manda comando.\n"
                "• Avisos da casa chegam no celular "
                "(dá pra desligar aqui do lado).\n"
                "• Bot privado: estranho fica em "
                "silêncio e só gera um pedido pra você "
                "aprovar ou recusar.")
        elif estado == "parear":
            titulo = "Pra parear (1 vez só):"
            texto = (
                "1. Abre o seu bot no Telegram do "
                "celular.\n"
                "2. Manda o código de pareamento que "
                "está aqui na tela.\n"
                "3. Pronto: eu reconheço você como dono "
                "deste bot privado.")
        elif estado == "desligado":
            titulo = "Bot desligado"
            texto = (
                "O token continua guardado aqui no PC. "
                "Aperta Ligar o bot que eu volto a "
                "escutar o celular na hora.")
        elif estado == "sem_modulo":
            titulo = "Módulo não carregou"
            texto = (
                "Falta telegram_bot.py ou celular_tela.py "
                "nesta instalação. Atualizar o Ultron "
                "resolve.")
        else:  # sem_token
            titulo = "Pra criar o bot (1 vez só):"
            texto = (
                "1. No Telegram, procura @BotFather.\n"
                "2. Manda /newbot e segue as perguntas.\n"
                "3. Copia o token que ele responder.\n"
                "4. Cola aqui do lado e aperta "
                "Salvar token.\n"
                "5. Liga o bot e manda o código de "
                "pareamento pro bot novo.")
        self.lbl_passo_titulo.setText(titulo)
        self.lbl_passos.setText(texto)

    # ----- acoes -----
    def _resultado(self, texto):
        self.lbl_resultado.setText(texto)
        self.atualizar_estado()

    def _salvar_token(self):
        token = self.campo_token.text()
        # Limpa o campo na hora, tenha dado certo ou
        # nao: o token nao fica morando na tela.
        self.campo_token.clear()
        if telegram_bot is None or self.servico is None:
            self._resultado(
                "Módulo do Telegram não carregou — nada "
                "ficou guardado.")
            return
        try:
            ok, mensagem = telegram_bot.salvar_token(
                token, pasta=self.servico.pasta)
        except Exception:
            ok, mensagem = False, (
                "Tropecei guardando o token, Senhor — "
                "não juro que guardou. Confere o estado "
                "acima.")
        token = ""
        if ok:
            # Cliente novo com o token novo; se o bot
            # estava ligado, volta a escutar ja com ele.
            try:
                self.servico.parar()
                self.servico.recarregar_token()
                self.servico.iniciar_se_ligado()
            except Exception:
                pass
            mensagem += (" Agora aperta Ligar o bot (se "
                         "já estava ligado, ele já voltou "
                         "com o token novo).")
        self._resultado(mensagem)

    def _apagar_token(self):
        self.campo_token.clear()
        if telegram_bot is None or self.servico is None:
            self._resultado(
                "Módulo do Telegram não carregou — não "
                "consegui apagar daqui.")
            return
        try:
            if self.servico.estado_publico()["ligado"]:
                self.servico.definir_ligado(False)
            _ok, mensagem = telegram_bot.apagar_token(
                pasta=self.servico.pasta)
            self.servico.recarregar_token()
        except Exception:
            mensagem = ("Tropecei apagando o token, "
                        "Carlos — confere o estado acima.")
        self._resultado(mensagem)

    def _alternar_ligado(self):
        if self.servico is None:
            self._resultado(
                "Módulo do Telegram não carregou nesta "
                "instalação.")
            return
        try:
            ligado = self.servico.estado_publico()["ligado"]
            _ok, mensagem = self.servico.definir_ligado(
                not ligado)
        except Exception:
            mensagem = ("Tropecei ligando/desligando o "
                        "bot, Senhor — confere o estado "
                        "acima.")
        self._resultado(mensagem)

    def _parear_acao(self):
        if self.servico is None:
            return
        try:
            if self.servico.estado_publico()["pareado"]:
                self.servico.desparear()
                mensagem = (
                    "Despareado, Senhor. Gerei um código "
                    "novo aqui na tela: só quem mandar "
                    "esse código pro bot pareia de novo.")
            else:
                self.servico.gerar_codigo_pareamento()
                mensagem = (
                    "Código novo gerado, Senhor — manda "
                    "ele pro bot no Telegram em até 10 "
                    "minutos.")
        except Exception:
            mensagem = ("Tropecei no pareamento, Senhor "
                        "— confere o estado acima.")
        self._resultado(mensagem)

    def _alternar_avisos(self):
        if self.servico is None:
            return
        try:
            ligados = self.servico.estado_publico()["avisos"]
            self.servico.definir_avisos(not ligados)
            mensagem = (
                "Avisos no celular desligados, Senhor. "
                "Você continua falando comigo pelo bot; "
                "só os avisos da casa param."
                if ligados else
                "Avisos no celular ligados, Senhor: "
                "desconhecido no vigia (urgente) e "
                "atualização do PC pronta chegam no "
                "Telegram. De madrugada, o não urgente "
                "espera a manhã.")
        except Exception:
            mensagem = "Tropecei no interruptor de avisos."
        self._resultado(mensagem)

    def _aviso_teste(self):
        if self.servico is None:
            return
        try:
            publico = self.servico.estado_publico()
            if not publico["ligado"] or not publico["pareado"]:
                mensagem = ("Pra testar, o bot precisa "
                            "estar ligado e pareado, "
                            "Carlos — confere o estado "
                            "acima.")
            elif self.servico.enviar_resposta(
                    "Teste da casa, Senhor: sou eu, o "
                    "Ultron, falando pelo Telegram. "
                    "Funcionando por aqui."):
                mensagem = ("Aviso de teste mandado pro "
                            "seu Telegram, Senhor.")
            else:
                mensagem = ("Não consegui mandar o "
                            "teste agora, Senhor — "
                            "confere a internet e o "
                            "estado acima.")
        except Exception:
            mensagem = "Tropecei mandando o teste, Senhor."
        self._resultado(mensagem)
