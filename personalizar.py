# personalizar.py — Ultron v7.3.4 (base v7.2.3)
# v7.3.4: cor do robozinho/tema (Verde padrao, Rosa,
# Roxo, Azul, Vermelho, Dourado) em botoes de 28 px,
# aplicando na hora no Ultron de verdade + interruptor
# "Yasmin rosa/roxo" (padrao ligado) com aviso honesto
# se ela nao estiver cadastrada em Protecao com rosto.
# v7.2.3: cada escolha aplica NA HORA no Ultron de
# verdade (avatares + nome), nao so na previa, e ja
# persiste — antes so valia no Salvar, e parecia
# que so mudava reiniciando. Salvar = confirmacao.
# v7.1.6: opcao de carinha (Classico/Robozinho animado)
# salva em aparencia["estilo"], com previa animando.
# Tela "Personalizar" do Ultron: nome do assistente, cores, formato dos
# olhos, expressao e gorro, com previa ao vivo do RoboAvatar.
# Tudo em botoes — sem QComboBox. Salva em memoria_ultron.json nas chaves
# "aparencia" e "nome_assistente" e avisa o pai, se ele souber aplicar.
#
# v5.2: SEM rolagem — tudo cabe no painel de 840x540. Layout em grade,
# previa de 120 px a esquerda, botoes compactos (28 px, fonte 12 px),
# cores em botoes de 28x28 px so com a cor (nome no tooltip), expressoes
# em grade de 5 colunas. Fundo escuro #121316 em tudo.
# v5.7: a tela Personalizar SAIU do painel/stack — personalizar só
# existe agora como 5ª aba da janela de Configurações
# (TelaPersonalizarTab, no fim deste arquivo), com layout compacto
# em 2 colunas para caber nos 800x720 da janela. A classe
# TelaPersonalizar (layout de painel) fica só como base da aba, com
# toda a lógica (escolhas, prévia, salvar); Aparência
# (fonte/tamanho/cor do entalho) é outra aba, separada — não misturar.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy,
)
from PyQt5.QtCore import Qt, QTimer

from memoria import carregar_memoria, salvar_memoria
import tema_cor
from ultron import (RoboAvatar, APARENCIA_PADRAO, EXPRESSOES,
                    FORMATOS_OLHOS, ESTILOS_AVATAR)

NOME_PADRAO = "DUKA"

FUNDO_ESCURO = "#121316"
COR_TEXTO = "#f4f4f5"
FONTE_BOTAO = 12
ALTURA_BOTAO = 28

CORES_CORPO = [
    ("Branco", "#f4f4f5"),
    ("Creme", "#fef3c7"),
    ("Pessego", "#fed7aa"),
    ("Rosa", "#fbcfe8"),
    ("Amarelo", "#fde047"),
    ("Azul-claro", "#bfdbfe"),
    ("Cinza", "#374151"),
    ("Preto", "#111827"),
]

CORES_VISOR = [
    ("Preto", "#111827"),
    ("Verde-escuro", "#14532d"),
    ("Azul", "#1e3a8a"),
    ("Roxo", "#4c1d95"),
]

CORES_OLHOS = [
    ("Verde", "#a3e635"),
    ("Azul", "#38bdf8"),
    ("Rosa", "#f472b6"),
    ("Amarelo", "#facc15"),
    ("Branco", "#f4f4f5"),
    ("Vermelho", "#ef4444"),
    ("Roxo", "#a78bfa"),
]


def _estilo_cor(hex_cor, selecionado):
    """Botao de cor: so a cor, sem texto dentro. Borda verde se selecionado."""
    borda = "3px solid #a3e635" if selecionado else "1px solid #52525b"
    return (
        f"background-color: {hex_cor}; border: {borda}; border-radius: 6px;"
    )


def _estilo_chip(selecionado):
    """Botao de texto compacto: 28 px de altura, fonte 12 px."""
    if selecionado:
        return (
            "background-color: #263318; color: #a3e635; border: 1px solid #365314;"
            f" border-radius: 6px; padding: 4px 10px; font-size: {FONTE_BOTAO}px;"
        )
    return (
        "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a;"
        f" border-radius: 6px; padding: 4px 10px; font-size: {FONTE_BOTAO}px;"
    )


class TelaPersonalizar(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13, compacto=False):
        super().__init__(parent)
        self._pai = parent
        self.tamanho_padrao = int(tamanho_padrao)
        # compacto=True: layout em 2 colunas da aba Personalizar
        # dentro da janela de Configurações (v5.7). False: layout
        # antigo de painel (só como base — não vai mais ao stack).
        self.compacto = bool(compacto)
        self.setStyleSheet(
            f"background-color: {FUNDO_ESCURO}; color: {COR_TEXTO};")

        # Carrega o que ja foi salvo (ou os padroes).
        dados = carregar_memoria()
        self.aparencia = dict(APARENCIA_PADRAO)
        salva = dados.get("aparencia")
        if isinstance(salva, dict):
            self.aparencia.update(salva)
        try:
            import identidade_nome as _id_nome_pers
            self.nome_assistente = \
                _id_nome_pers.nome_efetivo(dados)[0]
        except Exception:
            self.nome_assistente = NOME_PADRAO
        self.tratamento = dados.get("tratamento", "informal") or "informal"
        self.expressao_previa = (
            self.aparencia.get("expressao")
            if self.aparencia.get("expressao") in EXPRESSOES
            else "Feliz")
        # v7.18.0: esfera viva (Nucleo) nasce como previa.
        # estilo_em_uso = carinha salva de verdade; clicar
        # em Nucleo so mostra na previa, e so o botao
        # "Usar esfera viva" aprova e troca de verdade.
        # v7.18.2: Fogo e o padrao; aparencia antiga sem
        # a marca migra pra ele (Robozinho salvo nao
        # segura mais). Com a marca, escolha respeitada.
        if salva and isinstance(salva, dict) and \
                salva.get("avatar_fogo_v7182") and \
                self.aparencia.get("estilo") in ESTILOS_AVATAR:
            self.estilo_em_uso = self.aparencia.get("estilo")
        else:
            self.estilo_em_uso = "Fogo"
        self.aparencia["estilo"] = self.estilo_em_uso
        self.aparencia["avatar_fogo_v7182"] = True
        self._previa_nucleo = False

        self._botoes_corpo = {}
        self._botoes_visor = {}
        self._botoes_olhos = {}
        self._botoes_formato = {}
        self._botoes_estilo = {}
        self._botoes_expressao = {}
        self._botoes_tratamento = {}
        self._botoes_tema = {}
        # v7.3.4: cor escolhida + interruptor da Yasmin.
        self.cor_tema = tema_cor.cor_escolhida(dados)
        self.yasmin_rosa = tema_cor.yasmin_rosa_ligado(
            dados)
        try:
            import rosto as _rosto
            self._yasmin_cadastrada = bool(
                _rosto.tem_cadastro(nome="Yasmin"))
        except Exception:
            self._yasmin_cadastrada = None

        self._montar_interface()
        self._atualizar_previa()
        self._atualizar_destaques()

    # ---------- interface ----------

    def _montar_interface(self):
        # Aba da janela: layout compacto em 2 colunas.
        if getattr(self, "compacto", False):
            self._montar_interface_compacta()
            return
        # Grade direta no widget, sem rolagem aqui (1 QScrollArea no app, so na Conversa (v6.7.6)): tudo cabe no painel.
        grade = QGridLayout(self)
        grade.setContentsMargins(10, 10, 10, 10)
        grade.setSpacing(6)
        grade.setColumnStretch(0, 0)
        grade.setColumnStretch(1, 1)
        fonte = self.tamanho_padrao

        titulo = QLabel("Personalizar o assistente")
        titulo.setStyleSheet(
            f"font-size: {fonte + 2}px; font-weight: bold; color: {COR_TEXTO};")
        grade.addWidget(titulo, 0, 0, 1, 2)

        # Previa ao vivo, 120x120, a esquerda, ocupando as 3 linhas de cores.
        self.previa = RoboAvatar(120, self.expressao_previa, aparencia=self.aparencia)
        self.previa.setFixedSize(120, 120)
        grade.addWidget(self.previa, 1, 0, 3, 1, Qt.AlignTop | Qt.AlignLeft)

        # Cores a direita da previa, uma linha por grupo: rotulo + botoes.
        grade.addLayout(self._linha_cores("Corpo", CORES_CORPO,
                                          self._botoes_corpo, "cor_corpo"), 1, 1)
        grade.addLayout(self._linha_cores("Visor", CORES_VISOR,
                                          self._botoes_visor, "cor_visor"), 2, 1)
        grade.addLayout(self._linha_cores("Olhos", CORES_OLHOS,
                                          self._botoes_olhos, "cor_olhos"), 3, 1)

        # Nome do assistente (vira o "Ei, ..."): rotulo e campo na mesma linha.
        linha_nome = QHBoxLayout()
        linha_nome.setSpacing(6)
        linha_nome.addWidget(self._rotulo("Nome do assistente:"))
        self.campo_nome = QLineEdit(self.nome_assistente)
        self.campo_nome.setPlaceholderText(NOME_PADRAO)
        self.campo_nome.textChanged.connect(
            self._ao_digitar_nome)
        self.campo_nome.editingFinished.connect(
            self._aplicar_nome)
        self.campo_nome.setFixedHeight(ALTURA_BOTAO)
        self.campo_nome.setStyleSheet(
            f"background-color: #18191d; color: {COR_TEXTO}; border: 1px solid #27272a;"
            f" border-radius: 6px; padding: 4px 10px; font-size: {FONTE_BOTAO}px;"
        )
        linha_nome.addWidget(self.campo_nome, stretch=1)
        grade.addLayout(linha_nome, 4, 0, 1, 2)

        # Formato dos olhos + carinha (v7.1.6: Classico ou
        # Robozinho animado, na mesma linha).
        grade.addWidget(self._rotulo(
            "Formato dos olhos · Carinha"), 5, 0, 1, 2)
        linha_formato = QHBoxLayout()
        linha_formato.setSpacing(6)
        for formato in FORMATOS_OLHOS:
            btn = self._botao_chip(formato)
            btn.clicked.connect(
                lambda _checked=False, f=formato: self._escolher_formato(f))
            self._botoes_formato[formato] = btn
            linha_formato.addWidget(btn)
        for estilo in ESTILOS_AVATAR:
            btn = self._botao_chip(estilo)
            btn.clicked.connect(
                lambda _checked=False, e=estilo: self._escolher_estilo(e))
            self._botoes_estilo[estilo] = btn
            linha_formato.addWidget(btn)
        linha_formato.addWidget(
            self._botao_aprovar_nucleo())
        linha_formato.addStretch()
        grade.addLayout(linha_formato, 6, 0, 1, 2)

        # Expressoes da previa (13 botoes, 5 colunas x 3 linhas).
        grade.addWidget(self._rotulo("Expressao da previa"), 7, 0, 1, 2)
        grade_expressao = QGridLayout()
        grade_expressao.setSpacing(6)
        for i, expressao in enumerate(EXPRESSOES):
            btn = self._botao_chip(expressao)
            btn.clicked.connect(
                lambda _checked=False, e=expressao: self._escolher_expressao(e))
            self._botoes_expressao[expressao] = btn
            grade_expressao.addWidget(btn, i // 5, i % 5)
        grade.addLayout(grade_expressao, 8, 0, 1, 2)

        # Gorro: rotulo e botao na mesma linha.
        linha_gorro = QHBoxLayout()
        linha_gorro.setSpacing(6)
        linha_gorro.addWidget(self._rotulo("Gorro:"))
        self.btn_gorro = self._botao_chip("Gorro: desligado")
        self.btn_gorro.setMinimumWidth(180)
        self.btn_gorro.clicked.connect(self._alternar_gorro)
        linha_gorro.addWidget(self.btn_gorro)
        linha_gorro.addStretch()
        grade.addLayout(linha_gorro, 9, 0, 1, 2)

        # Tratamento: como o Ultron deve se dirigir a voce.
        # Informal (padrao) ou Formal ("senhor"). Salvo na chave
        # "tratamento" de memoria_ultron.json.
        linha_trat = QHBoxLayout()
        linha_trat.setSpacing(6)
        linha_trat.addWidget(self._rotulo("Tratamento:"))
        for valor, rotulo in (("informal", "Informal"),
                             ("formal", "Formal (senhor)")):
            btn = self._botao_chip(rotulo)
            btn.clicked.connect(
                lambda _checked=False, v=valor: self._escolher_tratamento(v))
            self._botoes_tratamento[valor] = btn
            linha_trat.addWidget(btn)
        linha_trat.addStretch()
        grade.addLayout(linha_trat, 10, 0, 1, 2)

        # Salvar.
        self.btn_salvar = QPushButton("Salvar")
        self.btn_salvar.setFixedHeight(ALTURA_BOTAO)
        self.btn_salvar.setCursor(Qt.PointingHandCursor)
        self.btn_salvar.setStyleSheet(
            f"background-color: #365314; color: #ecfccb; border: none;"
            f" border-radius: 6px; padding: 4px; font-size: {FONTE_BOTAO}px; font-weight: bold;"
        )
        self.btn_salvar.clicked.connect(self._salvar)
        grade.addWidget(self.btn_salvar, 11, 0, 1, 2)

        self.lbl_status = QLabel("")
        self.lbl_status.setStyleSheet(f"color: #a3e635; font-size: {fonte - 1}px;")
        self.lbl_status.setAlignment(Qt.AlignCenter)
        grade.addWidget(self.lbl_status, 12, 0, 1, 2)

        grade.addLayout(self._linha_tema(), 13, 0, 1, 2)
        grade.addLayout(self._linha_yasmin(), 14, 0, 1, 2)
        grade.setRowStretch(15, 1)

    def _rotulo(self, texto):
        lbl = QLabel(texto)
        lbl.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_padrao}px; font-weight: bold;")
        return lbl

    def _botao_chip(self, texto):
        """Botao de texto compacto: 28 px de altura, fonte 12 px."""
        btn = QPushButton(texto)
        btn.setMinimumHeight(ALTURA_BOTAO)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        btn.setStyleSheet(_estilo_chip(False))
        return btn

    def _botao_aprovar_nucleo(self):
        """Botao de aprovacao da esfera viva (v7.18.0):
        so ele troca a carinha de verdade; clicar em
        Nucleo antes disso e so previa animando."""
        btn = self._botao_chip("Usar esfera viva")
        btn.setToolTip(
            "Aprova a esfera viva como carinha de verdade")
        btn.clicked.connect(self._aprovar_nucleo)
        self.btn_aprovar_nucleo = btn
        return btn

    def _atualizar_botao_nucleo(self):
        btn = getattr(self, "btn_aprovar_nucleo", None)
        if btn is None:
            return
        if getattr(self, "_previa_nucleo", False):
            btn.setText("Usar esfera viva")
            btn.setEnabled(True)
            btn.setStyleSheet(_estilo_chip(True))
        elif getattr(self, "estilo_em_uso", "") == "Núcleo":
            btn.setText("Esfera viva em uso")
            btn.setEnabled(False)
            btn.setStyleSheet(_estilo_chip(True))
        else:
            btn.setText("Usar esfera viva")
            btn.setEnabled(False)
            btn.setStyleSheet(_estilo_chip(False))

    def _linha_tema(self):
        """v7.3.4: botoes de cor do robozinho/tema, 28x28,
        nome no tooltip; aplica na hora e ja salva."""
        linha = QHBoxLayout()
        linha.setSpacing(6)
        lbl = QLabel("Robozinho")
        lbl.setMinimumWidth(48)
        lbl.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_padrao}px; font-weight: bold;")
        linha.addWidget(lbl)
        for chave in tema_cor.ORDEM_CORES:
            tons = tema_cor.CORES_TEMA[chave]
            btn = QPushButton("")
            btn.setFixedSize(28, 28)
            btn.setToolTip(
                "Cor do robozinho: %s" % tons["nome"])
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(
                _estilo_cor(tons["principal"], False))
            btn.clicked.connect(
                lambda _checked=False, c=chave:
                self._escolher_tema(c))
            self._botoes_tema[chave] = btn
            linha.addWidget(btn)
        self.lbl_tema = QLabel(
            tema_cor.CORES_TEMA[self.cor_tema]["nome"])
        self.lbl_tema.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_padrao}px;")
        linha.addWidget(self.lbl_tema)
        linha.addStretch()
        return linha

    def _linha_yasmin(self):
        """Interruptor Yasmin rosa/roxo + estado do
        cadastro (sem inventar: confere no rosto.py)."""
        caixa = QVBoxLayout()
        caixa.setSpacing(4)
        self.btn_yasmin_rosa = self._botao_chip("")
        self.btn_yasmin_rosa.clicked.connect(
            self._alternar_yasmin_rosa)
        caixa.addWidget(self.btn_yasmin_rosa)
        if self._yasmin_cadastrada is False:
            texto = ("Yasmin ainda nao cadastrada: "
                     "cadastra ela em Protecao com rosto "
                     "pra eu reconhecer e ficar rosa/roxo.")
        elif self._yasmin_cadastrada:
            texto = ("Yasmin cadastrada: quando eu "
                     "reconhecer ela, fico rosa/roxo e "
                     "trato ela pelo nome.")
        else:
            texto = ("Se a Yasmin estiver cadastrada em "
                     "Protecao com rosto, fico rosa/roxo "
                     "quando reconhecer ela.")
        self.lbl_yasmin = QLabel(texto)
        self.lbl_yasmin.setWordWrap(True)
        self.lbl_yasmin.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        caixa.addWidget(self.lbl_yasmin)
        return caixa

    def _escolher_tema(self, cor):
        self.cor_tema = tema_cor.normalizar_cor(cor) \
            or tema_cor.COR_PADRAO
        self.aparencia = tema_cor.aplicar_em_aparencia(
            self.aparencia, self.cor_tema)
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()

    def _alternar_yasmin_rosa(self):
        self.yasmin_rosa = not self.yasmin_rosa
        self._atualizar_destaques()
        self._aplicar_ao_vivo(
            yasmin_rosa=self.yasmin_rosa)

    def _linha_cores(self, rotulo, cores, registro, chave):
        """Uma linha: rotulo fixo + botoes de cor de 28x28 px, so a cor
        (sem texto dentro); o nome da cor vai no tooltip."""
        linha = QHBoxLayout()
        linha.setSpacing(6)
        lbl = QLabel(rotulo)
        lbl.setMinimumWidth(48)
        lbl.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_padrao}px; font-weight: bold;")
        linha.addWidget(lbl)
        for nome, hex_cor in cores:
            btn = QPushButton("")
            btn.setFixedSize(28, 28)
            btn.setToolTip(nome)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(_estilo_cor(hex_cor, False))
            btn.clicked.connect(
                lambda _checked=False, h=hex_cor, c=chave: self._escolher_cor(c, h))
            registro[hex_cor] = btn
            linha.addWidget(btn)
        linha.addStretch()
        return linha

    # ---------- escolhas (atualizam a previa na hora) ----------

    def _aplicar_ao_vivo(self, nome=None, tratamento=None,
                         yasmin_rosa=None):
        """v7.2.3: manda a escolha pro Ultron de verdade
        na hora e ja persiste. Sem pai completo (teste),
        grava direto no mesmo arquivo."""
        self.aparencia["expressao"] = self.expressao_previa
        # Previa da esfera NAO vaza pro Ultron de verdade:
        # enquanto nao aprovar, o estilo enviado/salvo
        # continua o que ja estava em uso.
        aparencia_enviar = dict(self.aparencia)
        if getattr(self, "_previa_nucleo", False):
            aparencia_enviar["estilo"] = \
                self.estilo_em_uso
        aplicar = getattr(self._pai,
                          "aplicar_personalizar_ao_vivo",
                          None)
        if callable(aplicar):
            try:
                aplicar(aparencia=aparencia_enviar,
                        nome=nome, tratamento=tratamento,
                        yasmin_rosa=yasmin_rosa)
            except Exception:
                pass
        else:
            try:
                dados = carregar_memoria()
                dados["aparencia"] = aparencia_enviar
                dados["cor_tema"] = self.cor_tema
                if yasmin_rosa is not None:
                    dados["yasmin_rosa_ligado"] = bool(
                        yasmin_rosa)
                if nome is not None:
                    dados["nome_assistente"] = nome
                if tratamento is not None:
                    dados["tratamento"] = tratamento
                salvar_memoria(dados)
            except Exception:
                pass
        try:
            if getattr(self, "_previa_nucleo", False):
                self.lbl_status.setText(
                    "Prévia da esfera viva — ainda não "
                    "troquei. Aperte “Usar esfera viva” "
                    "pra aprovar.")
            else:
                self.lbl_status.setText(
                    "Já valendo e salvo — sem reiniciar.")
        except Exception:
            pass

    def _escolher_cor(self, chave, hex_cor):
        self.aparencia[chave] = hex_cor
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()

    def _escolher_formato(self, formato):
        self.aparencia["formato_olhos"] = formato
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()

    def _escolher_estilo(self, estilo):
        # Nucleo = previa primeiro (v7.18.0): mostra a
        # esfera viva animando aqui, mas NAO troca a
        # carinha de verdade nem salva como estilo ate o
        # Senhor aprovar em "Usar esfera viva".
        if estilo == "Núcleo" and \
                self.estilo_em_uso != "Núcleo":
            self._previa_nucleo = True
            self.aparencia["estilo"] = "Núcleo"
            self._atualizar_previa()
            self._atualizar_destaques()
            try:
                self.lbl_status.setText(
                    "Prévia da esfera viva — ainda não "
                    "troquei. Veja Falando/Pensando e "
                    "aperte “Usar esfera viva” pra "
                    "aprovar.")
            except Exception:
                pass
            return
        self._previa_nucleo = False
        self.estilo_em_uso = estilo
        self.aparencia["estilo"] = estilo
        self.aparencia["avatar_fogo_v7182"] = True
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()

    def _aprovar_nucleo(self):
        """Aprovacao do Senhor: agora sim a esfera viva
        vira a carinha de verdade e fica salva."""
        if not getattr(self, "_previa_nucleo", False):
            return
        self._previa_nucleo = False
        self.estilo_em_uso = "Núcleo"
        self.aparencia["estilo"] = "Núcleo"
        self.aparencia["avatar_fogo_v7182"] = True
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()
        try:
            self.lbl_status.setText(
                "Esfera viva aprovada e já valendo, "
                "Senhor — pulsando com voz e pensamento.")
        except Exception:
            pass

    def _escolher_expressao(self, expressao):
        # Expressao da previa: mostra na previa e ja
        # guarda a escolha (o humor continua mandando
        # na carinha do dia a dia).
        self.expressao_previa = expressao
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()

    def _alternar_gorro(self):
        self.aparencia["gorro"] = not bool(self.aparencia.get("gorro", False))
        self._atualizar_previa()
        self._atualizar_destaques()
        self._aplicar_ao_vivo()

    def _escolher_tratamento(self, valor):
        self.tratamento = valor
        self._atualizar_destaques()
        self._aplicar_ao_vivo(tratamento=valor)

    def _ao_digitar_nome(self, _texto):
        # Nome vale enquanto digita (rotulos na hora),
        # gravando juntando as teclas (600 ms).
        timer = getattr(self, "_timer_nome", None)
        if timer is None:
            timer = QTimer(self)
            timer.setSingleShot(True)
            timer.timeout.connect(self._aplicar_nome)
            self._timer_nome = timer
        timer.start(600)

    def _aplicar_nome(self):
        nome = self.campo_nome.text().strip() or NOME_PADRAO
        self.nome_assistente = nome
        self._aplicar_ao_vivo(nome=nome)

    def _atualizar_previa(self):
        self.previa.set_aparencia(self.aparencia)
        self.previa.set_expressao(self.expressao_previa)
        self.btn_gorro.setText(
            "Gorro: ligado" if self.aparencia.get("gorro") else "Gorro: desligado")

    def _atualizar_destaques(self):
        # Borda verde no botao selecionado de cada grupo.
        for chave, registro in (
            ("cor_corpo", self._botoes_corpo),
            ("cor_visor", self._botoes_visor),
            ("cor_olhos", self._botoes_olhos),
        ):
            atual = self.aparencia.get(chave)
            for hex_cor, btn in registro.items():
                btn.setStyleSheet(_estilo_cor(hex_cor, hex_cor == atual))
        for formato, btn in self._botoes_formato.items():
            btn.setStyleSheet(_estilo_chip(
                formato == self.aparencia.get("formato_olhos")))
        for estilo, btn in self._botoes_estilo.items():
            btn.setStyleSheet(_estilo_chip(
                estilo == self.aparencia.get(
                    "estilo", "Classico")))
        for expressao, btn in self._botoes_expressao.items():
            btn.setStyleSheet(_estilo_chip(
                expressao == self.expressao_previa))
        self.btn_gorro.setStyleSheet(_estilo_chip(
            bool(self.aparencia.get("gorro"))))
        for valor, btn in self._botoes_tratamento.items():
            btn.setStyleSheet(_estilo_chip(valor == self.tratamento))
        for chave, btn in getattr(
                self, "_botoes_tema", {}).items():
            btn.setStyleSheet(_estilo_cor(
                tema_cor.CORES_TEMA[chave]["principal"],
                chave == self.cor_tema))
        lbl_tema = getattr(self, "lbl_tema", None)
        if lbl_tema is not None:
            lbl_tema.setText(
                tema_cor.CORES_TEMA[self.cor_tema]["nome"])
        btn_yasmin = getattr(self, "btn_yasmin_rosa", None)
        if btn_yasmin is not None:
            btn_yasmin.setText(
                "Yasmin rosa/roxo: ligado"
                if self.yasmin_rosa else
                "Yasmin rosa/roxo: desligado")
            btn_yasmin.setStyleSheet(_estilo_chip(
                bool(self.yasmin_rosa)))
        self._atualizar_botao_nucleo()

    # ---------- salvar ----------

    def _salvar(self):
        nome = self.campo_nome.text().strip() or NOME_PADRAO
        dados = carregar_memoria()
        dados["aparencia"] = dict(self.aparencia)
        # Salvar NAO aprova a esfera sozinho: previa
        # pendente mantem o estilo que ja estava em uso.
        if getattr(self, "_previa_nucleo", False):
            dados["aparencia"]["estilo"] = \
                self.estilo_em_uso
        dados["aparencia"]["expressao"] = self.expressao_previa
        dados["nome_assistente"] = nome
        dados["tratamento"] = self.tratamento
        dados["cor_tema"] = self.cor_tema
        dados["yasmin_rosa_ligado"] = bool(
            self.yasmin_rosa)
        salvar_memoria(dados)
        self.nome_assistente = nome
        aplicar = getattr(self._pai, "aplicar_aparencia_personalizada", None)
        if callable(aplicar):
            try:
                aplicar()
            except Exception:
                pass
        trat_txt = "formal (senhor)" if self.tratamento == "formal" else "informal"
        if getattr(self, "_previa_nucleo", False):
            self.lbl_status.setText(
                "Salvo sem trocar a carinha — a esfera "
                "continua só na prévia até aprovar em "
                "“Usar esfera viva”.")
        else:
            self.lbl_status.setText(f"Confirmado! \"{nome}\" ({trat_txt}) — já estava valendo, sem reiniciar.")
        self._atualizar_previa()
        self._atualizar_destaques()


    def _montar_interface_compacta(self):
        # Layout da aba Personalizar dentro da janela de
        # Configurações (800x720): 2 colunas — à esquerda prévia +
        # nome + gorro + tratamento + Salvar; à direita cores,
        # formato dos olhos e expressões. Mesmas margens (16,12),
        # mesmos botões de 28 px e mesmo tema #121316 das outras
        # abas da janela — parece parte da janela, não uma tela do
        # painel colada lá dentro. Sem rolagem aqui (1 QScrollArea no app, so na Conversa (v6.7.6)): tudo cabe.
        raiz = QVBoxLayout(self)
        raiz.setContentsMargins(16, 12, 16, 12)
        raiz.setSpacing(6)
        fonte = self.tamanho_padrao

        titulo = QLabel("Personalizar o assistente")
        titulo.setStyleSheet(
            f"font-size: {fonte + 2}px; font-weight: bold; color: {COR_TEXTO};")
        raiz.addWidget(titulo)

        principal = QHBoxLayout()
        principal.setSpacing(12)

        # --- Coluna esquerda: prévia + nome + gorro + tratamento ---
        col_esq = QWidget()
        col_esq.setFixedWidth(216)
        lay_esq = QVBoxLayout(col_esq)
        lay_esq.setContentsMargins(0, 0, 0, 0)
        lay_esq.setSpacing(6)

        linha_previa = QHBoxLayout()
        linha_previa.addStretch()
        self.previa = RoboAvatar(120, self.expressao_previa, aparencia=self.aparencia)
        self.previa.setFixedSize(120, 120)
        linha_previa.addWidget(self.previa)
        linha_previa.addStretch()
        lay_esq.addLayout(linha_previa)

        lay_esq.addWidget(self._rotulo("Nome do assistente:"))
        self.campo_nome = QLineEdit(self.nome_assistente)
        self.campo_nome.setPlaceholderText(NOME_PADRAO)
        self.campo_nome.textChanged.connect(
            self._ao_digitar_nome)
        self.campo_nome.editingFinished.connect(
            self._aplicar_nome)
        self.campo_nome.setFixedHeight(ALTURA_BOTAO)
        self.campo_nome.setStyleSheet(
            f"background-color: #18191d; color: {COR_TEXTO}; border: 1px solid #27272a;"
            f" border-radius: 6px; padding: 4px 10px; font-size: {FONTE_BOTAO}px;"
        )
        lay_esq.addWidget(self.campo_nome)

        linha_gorro = QHBoxLayout()
        linha_gorro.setSpacing(6)
        linha_gorro.addWidget(self._rotulo("Gorro:"))
        self.btn_gorro = self._botao_chip("Gorro: desligado")
        self.btn_gorro.clicked.connect(self._alternar_gorro)
        linha_gorro.addWidget(self.btn_gorro)
        linha_gorro.addStretch()
        lay_esq.addLayout(linha_gorro)

        # Carinha (v7.1.6): Classico ou Robozinho animado
        # (olhos em arco, anteninhas mexendo, pisca e olha
        # pros lados). A previa mostra na hora, animando.
        lay_esq.addWidget(self._rotulo("Carinha:"))
        linha_estilo = QHBoxLayout()
        linha_estilo.setSpacing(6)
        for estilo in ESTILOS_AVATAR:
            btn = self._botao_chip(estilo)
            btn.clicked.connect(
                lambda _checked=False, e=estilo: self._escolher_estilo(e))
            self._botoes_estilo[estilo] = btn
            linha_estilo.addWidget(btn)
        lay_esq.addLayout(linha_estilo)
        # Aprovacao da esfera viva: previa primeiro,
        # troca so depois que o Senhor aprovar aqui.
        lay_esq.addWidget(self._botao_aprovar_nucleo())

        lay_esq.addWidget(self._rotulo("Tratamento:"))
        linha_trat = QHBoxLayout()
        linha_trat.setSpacing(6)
        for valor, rotulo in (("informal", "Informal"),
                             ("formal", "Formal (senhor)")):
            btn = self._botao_chip(rotulo)
            btn.clicked.connect(
                lambda _checked=False, v=valor: self._escolher_tratamento(v))
            self._botoes_tratamento[valor] = btn
            linha_trat.addWidget(btn)
        lay_esq.addLayout(linha_trat)
        lay_esq.addLayout(self._linha_yasmin())

        self.btn_salvar = QPushButton("Salvar")
        self.btn_salvar.setFixedHeight(ALTURA_BOTAO)
        self.btn_salvar.setCursor(Qt.PointingHandCursor)
        self.btn_salvar.setStyleSheet(
            f"background-color: #365314; color: #ecfccb; border: none;"
            f" border-radius: 6px; padding: 4px; font-size: {FONTE_BOTAO}px; font-weight: bold;"
        )
        self.btn_salvar.clicked.connect(self._salvar)
        lay_esq.addWidget(self.btn_salvar)

        self.lbl_status = QLabel("")
        self.lbl_status.setStyleSheet(f"color: #a3e635; font-size: {fonte - 1}px;")
        self.lbl_status.setAlignment(Qt.AlignCenter)
        lay_esq.addWidget(self.lbl_status)
        lay_esq.addStretch()
        principal.addWidget(col_esq)

        # --- Coluna direita: cores + formato + expressões ---
        col_dir = QVBoxLayout()
        col_dir.setSpacing(6)
        col_dir.addLayout(self._linha_cores("Corpo", CORES_CORPO,
                                            self._botoes_corpo, "cor_corpo"))
        col_dir.addLayout(self._linha_cores("Visor", CORES_VISOR,
                                            self._botoes_visor, "cor_visor"))
        col_dir.addLayout(self._linha_cores("Olhos", CORES_OLHOS,
                                            self._botoes_olhos, "cor_olhos"))
        col_dir.addLayout(self._linha_tema())

        col_dir.addWidget(self._rotulo("Formato dos olhos"))
        linha_formato = QHBoxLayout()
        linha_formato.setSpacing(6)
        for formato in FORMATOS_OLHOS:
            btn = self._botao_chip(formato)
            btn.clicked.connect(
                lambda _checked=False, f=formato: self._escolher_formato(f))
            self._botoes_formato[formato] = btn
            linha_formato.addWidget(btn)
        linha_formato.addStretch()
        col_dir.addLayout(linha_formato)

        col_dir.addWidget(self._rotulo("Expressão da prévia"))
        grade_expressao = QGridLayout()
        grade_expressao.setSpacing(6)
        for i, expressao in enumerate(EXPRESSOES):
            btn = self._botao_chip(expressao)
            btn.clicked.connect(
                lambda _checked=False, e=expressao: self._escolher_expressao(e))
            self._botoes_expressao[expressao] = btn
            grade_expressao.addWidget(btn, i // 4, i % 4)
        col_dir.addLayout(grade_expressao)
        col_dir.addStretch()
        principal.addLayout(col_dir, stretch=1)

        raiz.addLayout(principal, stretch=1)


class TelaPersonalizarTab(TelaPersonalizar):
    """Aba "Personalizar" da tela de Configurações (v5.7, dentro do
    painel desde a v5.8).

    Mesma lógica da TelaPersonalizar (nome, cores do Corpo/Visor/
    Olhos, formato dos olhos, expressões, gorro, tratamento
    Formal/Informal, Salvar), mas com o layout compacto em 2
    colunas da janela (800x720). A tela Personalizar do painel
    saiu do stack na v5.7: personalizar só existe aqui dentro,
    como 5ª aba das Configurações. Aparência (fonte/tamanho/cor
    do entalho) continua sendo outra aba, separada — não misturar.
    """

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent, tamanho_padrao, compacto=True)
