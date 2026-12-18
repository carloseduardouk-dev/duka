# config_aparencia.py — Ultron v7.18.2 (base v7.18.1)
# v7.18.2 (Senhor: "Faz as cores mudar na aba
# aparencia"): linha "Cor do Ultron" aqui tambem —
# presets (Verde, Laranja fogo, Rosa, Roxo, Azul,
# Vermelho, Dourado) + Personalizada (seletor de
# cor ou hex digitado), previa ao vivo no Ultron
# de verdade, aplica na hora e persiste
# (tema_cor.salvar_escolha).
# v7.7.7 (Senhor: "quando mudar o tamanho da fonte
# mude separadamente faca duas sessoes uma editavel
# do menu apenas e outra pra fonte e tamanho do
# corpo ou restante"): Aparencia com DUAS secoes
# separadas e independentes — "1) Menu" (modelo +
# Normal/Grande/Dobro, so a lateral) e "2) Corpo /
# restante" (modelo + tamanho px, so o painel).
# Mudar uma nao muda a outra; persistencia separada
# (fonte_menu_modelo/fonte_menu x fonte_corpo/
# tamanho_corpo, com migracao dos valores antigos).
# v7.7.6 (Senhor: "Fonte menu esquerda dobro, opcao
# Aparencia" + "Modelos fonte Aparencia" + "Papel
# desativado padrao"): botoes Normal/Grande/Dobro da
# fonte do menu (Dobro padrao, troca imediata,
# salvo); modelos de fonte SO os que existem no
# sistema (QFontDatabase: padrao do sistema, DejaVu
# Sans, Liberation Sans, Noto Sans, Ubuntu se
# houver...), nome escrito na propria fonte como
# previa, nada baixa de terceiro; fonte salva que
# sumiu volta ao padrao confessando curto.
# v7.6.7: interruptor do papel vivo tambem aqui
# (mesmo estado da aba Ultron > Papel vivo e do
# comando "liga/desliga papel vivo").
# v7.2.3: TODO controle muda NA HORA e ja persiste
# (fonte, tamanho, cor, Aurora, letreiro) — antes
# fonte/tamanho so valiam no "Salvar aparencia",
# e o Carlos achava que so mudava reiniciando.
# Salvar virou confirmacao. Vault aplica no Enter.
# Aba "Aparência" da janela de Configurações (v5.5).
# Conteúdo que era a tela 2 de Configurações/Aparência do entalho.py:
# fonte em grade, tamanho, cor do entalho, visual, vault do Obsidian.
# QWidget compacto (~700x460, sem rolagem): botoes de 28 px, sem
# QComboBox, sem rolagem aqui (1 QScrollArea no app, so na Conversa (v6.7.6)), sem HTML <font> em QPushButton (no Mint
# o QPushButton mostra o codigo literal — cor vai em QLabel).
# Salva em memoria_ultron.json via salvar_memoria e aplica na hora
# chamando os metodos que ja existem na janela principal
# (aplicar_aparencia / salvar_configuracoes_aparencia /
# salvar_vault_obsidian). Os widgets sao espelhados na janela
# principal (spin_tamanho, botoes_fonte, botoes_cor_entalho,
# botoes_visual, input_vault, lbl_vault_status) para esses metodos
# funcionarem sem mudanca no entalho.py. Se a janela principal nao
# tiver algum metodo, ha um caminho local de reserva com a mesma
# logica de salvamento — nada e inventado, nada e duplicado a toa.
import os

from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QLabel, QPushButton, QLineEdit,
    QSpinBox, QColorDialog
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont, QFontDatabase

from memoria import carregar_memoria, salvar_memoria

# Modelos preferidos (v7.7.6): so entram se existirem
# no sistema (QFontDatabase). Nada de baixar fonte.
FONTES_PREFERIDAS = (
    "DejaVu Sans", "Liberation Sans", "Noto Sans",
    "Ubuntu", "Roboto", "Arial", "Segoe UI",
    "Verdana", "Tahoma")
MODOS_FONTE_MENU = (
    ("normal", "Normal"), ("grande", "Grande"),
    ("dobro", "Dobro"))


def modelos_fonte_disponiveis(familias=None, atual=None,
                              padrao_sistema=None):
    """Modelos legiveis que EXISTEM: padrao do sistema
    primeiro, preferidas presentes, atual presente;
    no maximo 6. familias injetavel p/ teste fake."""
    if familias is None:
        try:
            familias = QFontDatabase().families()
        except Exception:
            familias = []
    por_minuscula = {}
    for familia in familias or []:
        por_minuscula.setdefault(
            str(familia).lower(), str(familia))
    if padrao_sistema is None:
        try:
            app = QApplication.instance()
            padrao_sistema = (app.font().family()
                              if app is not None else "")
        except Exception:
            padrao_sistema = ""
    modelos = []
    def _entra(nome):
        real = por_minuscula.get(
            str(nome or "").strip().lower())
        if real and real not in modelos:
            modelos.append(real)
    _entra(padrao_sistema)
    # v7.7.7: atual pode ser (corpo, menu) — os dois
    # modelos em uso entram antes das preferidas.
    if isinstance(atual, (list, tuple)):
        for nome_atual in atual:
            _entra(nome_atual)
    else:
        _entra(atual)
    for nome in FONTES_PREFERIDAS:
        _entra(nome)
    if not modelos:
        # Sistema sem nenhuma conhecida: generica do
        # Qt, que sempre resolve, sem fingir modelo.
        modelos = ["Sans Serif"]
    return modelos[:6]
CORES_ENTALHO = ("Preto", "Branco")
VISUAIS = ("Clássico", "Aurora")

ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a;"
    " border-radius: 6px; font-size: 12px;"
)
ESTILO_BOTAO_ATIVO = (
    "background-color: #263318; color: #a3e635; border: 1px solid #365314;"
    " border-radius: 6px; font-weight: bold; font-size: 12px;"
)
ESTILO_BOTAO_FONTE = ESTILO_BOTAO + " text-align: left; padding-left: 10px;"
ESTILO_BOTAO_FONTE_ATIVO = ESTILO_BOTAO_ATIVO + " text-align: left; padding-left: 10px;"
ESTILO_BOTAO_SALVAR = (
    "background-color: #365314; color: #ecfccb; border-radius: 6px;"
    " padding: 4px; font-weight: bold; font-size: 12px;"
)
ESTILO_SPIN = (
    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a;"
    " border-radius: 6px; padding: 4px;"
)
ESTILO_INPUT = (
    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a;"
    " border-radius: 6px; padding: 4px 8px;"
)


class TelaAparencia(QWidget):
    """Conteudo da aba Aparência. Recebe a janela principal do Ultron
    (ou None / um stub nos testes) e reusa os metodos dela."""

    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__(None)
        self.janela_principal = janela_principal
        janela = janela_principal

        dados = {}
        try:
            dados = carregar_memoria()
        except Exception:
            dados = {}

        # v7.7.7: corpo e menu lidos separados, com
        # migracao (antigo fonte_padrao/tamanho_fonte
        # viram corpo e modelo inicial do menu).
        fonte = (getattr(janela, "fonte_atual", None)
                 or dados.get("fonte_corpo")
                 or dados.get("fonte_padrao", "Segoe UI"))
        tamanho = getattr(janela, "tamanho_atual", None)
        if tamanho is None:
            tamanho = (dados.get("tamanho_corpo")
                       or dados.get("tamanho_fonte",
                                    tamanho_padrao))
        fonte_menu_modelo = (
            getattr(janela, "fonte_menu_modelo", None)
            or dados.get("fonte_menu_modelo")
            or dados.get("fonte_padrao") or fonte)
        cor = getattr(janela, "cor_entalho", None) or dados.get("cor_entalho", "Preto")
        visual = getattr(janela, "visual", None) or dados.get("visual", "Clássico")
        vault = dados.get("vault_obsidian", "") or ""

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 6, 14, 6)
        layout.setSpacing(3)

        titulo = QLabel("Aparência")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (int(tamanho) + 2))
        layout.addWidget(titulo)

        # Modelos que EXISTEM neste PC (nada baixa).
        # Corpo e menu conferidos SEPARADO: modelo
        # salvo que sumiu volta ao padrao so naquela
        # secao, com confissao curta no status.
        self.modelos_fonte = modelos_fonte_disponiveis(
            atual=(fonte, fonte_menu_modelo))
        self._fontes_ausentes_aparencia = []
        _genericas = ("sans-serif", "sans serif",
                      "serif", "monospace")
        if fonte not in self.modelos_fonte and \
                str(fonte).lower() not in _genericas:
            self._fontes_ausentes_aparencia.append(
                ("corpo", str(fonte)))
            fonte = self.modelos_fonte[0]
            if janela is not None and hasattr(
                    janela, "_escolher_fonte"):
                janela._escolher_fonte(fonte)
            else:
                try:
                    dados_f = carregar_memoria()
                    dados_f["fonte_corpo"] = fonte
                    dados_f["fonte_padrao"] = fonte
                    salvar_memoria(dados_f)
                except Exception:
                    pass
                if janela is not None:
                    janela.fonte_atual = fonte
                    janela.fonte_corpo = fonte
        if fonte_menu_modelo not in self.modelos_fonte \
                and str(fonte_menu_modelo).lower() \
                not in _genericas:
            self._fontes_ausentes_aparencia.append(
                ("menu", str(fonte_menu_modelo)))
            fonte_menu_modelo = self.modelos_fonte[0]
            if janela is not None and hasattr(
                    janela, "_escolher_fonte_menu_modelo"):
                janela._escolher_fonte_menu_modelo(
                    fonte_menu_modelo)
            else:
                try:
                    dados_m = carregar_memoria()
                    dados_m["fonte_menu_modelo"] = \
                        fonte_menu_modelo
                    salvar_memoria(dados_m)
                except Exception:
                    pass
                if janela is not None:
                    janela.fonte_menu_modelo = \
                        fonte_menu_modelo
        self._fonte_ausente_aparencia = (
            self._fontes_ausentes_aparencia[0][1]
            if self._fontes_ausentes_aparencia else "")

        def _grade_modelos(destino, ao_escolher, alvo):
            # Botoes 28 px, nome na propria fonte.
            grade = QGridLayout()
            grade.setSpacing(4)
            colunas = 4 if len(self.modelos_fonte) <= 4 \
                else 3
            for i, nome_fonte in enumerate(
                    self.modelos_fonte):
                bf = QPushButton(nome_fonte)
                bf.setCursor(Qt.PointingHandCursor)
                bf.setFixedHeight(28)
                fonte_previa = QFont(nome_fonte)
                fonte_previa.setPixelSize(13)
                bf.setFont(fonte_previa)
                bf.setToolTip(
                    "Usar %s %s" % (nome_fonte, alvo))
                bf.clicked.connect(
                    lambda _, f=nome_fonte:
                    ao_escolher(f))
                grade.addWidget(
                    bf, i // colunas, i % colunas)
                destino[nome_fonte] = bf
            return grade

        estilo_secao = (
            "color: #a3e635; font-weight: bold; "
            "font-size: 13px; border-top: 1px solid "
            "#27272a; padding-top: 4px;")

        # ===== Secao 1: MENU (so a lateral) =====
        linha_secao_menu = QHBoxLayout()
        linha_secao_menu.setSpacing(6)
        self.lbl_secao_menu = QLabel(
            "1) Menu (só esquerda)")
        self.lbl_secao_menu.setStyleSheet(estilo_secao)
        linha_secao_menu.addWidget(self.lbl_secao_menu)
        linha_secao_menu.addStretch()
        linha_secao_menu.addWidget(
            QLabel("Tamanho:"))
        self.botoes_fonte_menu = {}
        for modo_menu, rotulo_menu in MODOS_FONTE_MENU:
            b_menu = QPushButton(rotulo_menu)
            b_menu.setCursor(Qt.PointingHandCursor)
            b_menu.setFixedHeight(28)
            b_menu.setMinimumWidth(70)
            b_menu.setToolTip(
                "Tamanho só do menu: %s" % rotulo_menu)
            b_menu.clicked.connect(
                lambda _, m=modo_menu:
                self._escolher_fonte_menu(m))
            linha_secao_menu.addWidget(b_menu)
            self.botoes_fonte_menu[modo_menu] = b_menu
        layout.addLayout(linha_secao_menu)
        lbl_modelo_menu = QLabel(
            "Modelo da fonte do menu (só as deste PC):")
        lbl_modelo_menu.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(lbl_modelo_menu)
        self.botoes_fonte_menu_modelo = {}
        layout.addLayout(_grade_modelos(
            self.botoes_fonte_menu_modelo,
            self._escolher_fonte_menu_modelo,
            "só no menu da esquerda"))

        # ===== Secao 2: CORPO / restante =====
        linha_secao_corpo = QHBoxLayout()
        linha_secao_corpo.setSpacing(6)
        self.lbl_secao_corpo = QLabel(
            "2) Corpo / restante (só painel)")
        self.lbl_secao_corpo.setStyleSheet(estilo_secao)
        linha_secao_corpo.addWidget(self.lbl_secao_corpo)
        linha_secao_corpo.addStretch()
        linha_secao_corpo.addWidget(
            QLabel("Tamanho (px):"))
        self.spin_tamanho = QSpinBox()
        self.spin_tamanho.setRange(10, 20)
        self.spin_tamanho.setValue(int(tamanho))
        self.spin_tamanho.setFixedWidth(72)
        self.spin_tamanho.setFixedHeight(28)
        self.spin_tamanho.setStyleSheet(
            ESTILO_SPIN + " font-size: %dpx;"
            % int(tamanho))
        self.spin_tamanho.setToolTip(
            "Tamanho só do corpo/restante")
        self.spin_tamanho.valueChanged.connect(
            self._ao_mudar_tamanho)
        linha_secao_corpo.addWidget(self.spin_tamanho)
        self.spin_tamanho_corpo = self.spin_tamanho
        layout.addLayout(linha_secao_corpo)
        lbl_modelo_corpo = QLabel(
            "Modelo da fonte do corpo (só as deste PC):")
        lbl_modelo_corpo.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(lbl_modelo_corpo)
        self.botoes_fonte = {}
        layout.addLayout(_grade_modelos(
            self.botoes_fonte, self._escolher_fonte,
            "só no corpo/restante do painel"))
        self.botoes_fonte_corpo = self.botoes_fonte

        # Cor do entalho + Visual na mesma linha.
        linha_cor_vis = QHBoxLayout()
        linha_cor_vis.setSpacing(6)
        linha_cor_vis.addWidget(QLabel("Cor:"))
        self.botoes_cor_entalho = {}
        for cor_opcao in CORES_ENTALHO:
            b = QPushButton(cor_opcao)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.setMinimumWidth(78)
            b.clicked.connect(
                lambda _, c=cor_opcao:
                self._escolher_cor_entalho(c))
            linha_cor_vis.addWidget(b)
            self.botoes_cor_entalho[cor_opcao] = b
        linha_cor_vis.addWidget(QLabel("Visual:"))
        self.botoes_visual = {}
        for vis_opcao in VISUAIS:
            b = QPushButton(vis_opcao)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.setMinimumWidth(82)
            b.clicked.connect(
                lambda _, v=vis_opcao:
                self._escolher_visual(v))
            linha_cor_vis.addWidget(b)
            self.botoes_visual[vis_opcao] = b
        linha_cor_vis.addStretch()
        layout.addLayout(linha_cor_vis)

        # v7.18.4: cores independentes — robozinho da
        # lateral e avatar de fogo, cada um sua linha
        # com presets + personalizada + hex + previa.
        self._cor_alvos_ui = {}
        for _alvo, _rotulo in (
                ("robo", "Cor do robozinho:"),
                ("fogo", "Cor do fogo:")):
            linha = QHBoxLayout()
            linha.setSpacing(6)
            linha.addWidget(QLabel(_rotulo))
            botoes = {}
            try:
                import tema_cor as _tema_ui
                _ordem = _tema_ui.ORDEM_CORES
                _tons_ui = _tema_ui.CORES_TEMA
            except Exception:
                _ordem = ()
                _tons_ui = {}
            for chave_cor in _ordem:
                tons_cor = _tons_ui.get(chave_cor) or {}
                b_cor = QPushButton("")
                b_cor.setCursor(Qt.PointingHandCursor)
                b_cor.setFixedSize(28, 28)
                b_cor.setToolTip("%s %s" % (
                    _rotulo, tons_cor.get("nome", chave_cor)))
                b_cor.clicked.connect(
                    lambda _, c=chave_cor, a=_alvo:
                    self._escolher_cor_ultron(c, alvo=a))
                linha.addWidget(b_cor)
                botoes[chave_cor] = b_cor
            btn_pers = QPushButton("Personalizada…")
            btn_pers.setCursor(Qt.PointingHandCursor)
            btn_pers.setFixedHeight(28)
            btn_pers.clicked.connect(
                lambda _, a=_alvo:
                self._abrir_seletor_cor_ultron(alvo=a))
            linha.addWidget(btn_pers)
            entrada = QLineEdit()
            entrada.setPlaceholderText("#fb923c")
            entrada.setFixedSize(78, 28)
            entrada.setStyleSheet(ESTILO_INPUT)
            entrada.setToolTip("Hex (Enter aplica)")
            entrada.editingFinished.connect(
                lambda a=_alvo: self._aplicar_hex_ultron(alvo=a))
            linha.addWidget(entrada)
            previa = QLabel("●")
            linha.addWidget(previa)
            linha.addStretch()
            layout.addLayout(linha)
            self._cor_alvos_ui[_alvo] = {
                "botoes": botoes, "btn_pers": btn_pers,
                "input": entrada, "lbl": previa}
        # Legado: attrs antigos apontam pro robo.
        _ui_robo = self._cor_alvos_ui["robo"]
        self.botoes_cor_ultron = _ui_robo["botoes"]
        self.btn_cor_personalizada = _ui_robo["btn_pers"]
        self.input_hex_ultron = _ui_robo["input"]
        self.lbl_previa_cor_ultron = _ui_robo["lbl"]

        # Letreiro de clima e notícias na pílula.
        linha_letreiro = QHBoxLayout()
        linha_letreiro.setSpacing(6)
        linha_letreiro.addWidget(
            QLabel("Letreiro na pílula:"))
        self.botoes_letreiro = {}
        try:
            from letreiro import ROTULOS_MODO as _rotulos_letreiro
        except Exception:
            _rotulos_letreiro = {
                "clima_noticias": "Clima + notícias",
                "so_clima": "Só clima",
                "so_noticias": "Só notícias",
                "desligado": "Desligado",
            }
        for modo_letreiro, rotulo_letreiro in _rotulos_letreiro.items():
            b = QPushButton(rotulo_letreiro)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(
                lambda _, m=modo_letreiro: self._escolher_letreiro(m))
            linha_letreiro.addWidget(b)
            self.botoes_letreiro[modo_letreiro] = b
        linha_letreiro.addStretch()
        layout.addLayout(linha_letreiro)

        # Papel vivo: interruptor aqui tambem.
        linha_papel = QHBoxLayout()
        linha_papel.setSpacing(6)
        linha_papel.addWidget(QLabel("Papel vivo:"))
        self.botoes_papel_vivo = {}
        for valor_papel, rotulo_papel in (
                (True, "Ligado"), (False, "Desligado")):
            b_papel = QPushButton(rotulo_papel)
            b_papel.setCursor(Qt.PointingHandCursor)
            b_papel.setFixedHeight(28)
            b_papel.setMinimumWidth(84)
            b_papel.clicked.connect(
                lambda _, v=valor_papel:
                self._alternar_papel_vivo(v))
            linha_papel.addWidget(b_papel)
            self.botoes_papel_vivo[valor_papel] = b_papel
        lbl_papel = QLabel(
            "botões/cor: aba Ultron > Papel vivo")
        lbl_papel.setStyleSheet(
            "color: #71717a; font-size: 11px;")
        linha_papel.addWidget(lbl_papel)
        linha_papel.addStretch()
        layout.addLayout(linha_papel)

        # Salvar aparência (28 px) + confirmacao.
        linha_salvar = QHBoxLayout()
        linha_salvar.setSpacing(6)
        self.btn_salvar_cfg = QPushButton("Salvar aparência")
        self.btn_salvar_cfg.setCursor(Qt.PointingHandCursor)
        self.btn_salvar_cfg.setFixedHeight(28)
        self.btn_salvar_cfg.setStyleSheet(ESTILO_BOTAO_SALVAR)
        self.btn_salvar_cfg.clicked.connect(self._salvar_aparencia)
        linha_salvar.addWidget(self.btn_salvar_cfg, stretch=1)
        self.lbl_status_aparencia = QLabel("")
        self.lbl_status_aparencia.setStyleSheet("color: #a3e635; font-size: 11px;")
        linha_salvar.addWidget(self.lbl_status_aparencia)
        layout.addLayout(linha_salvar)
        lbl_explica = QLabel(
            "Menu e Corpo mudam na hora, separados, "
            "e já ficam salvos — sem reiniciar.")
        lbl_explica.setWordWrap(True)
        lbl_explica.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(lbl_explica)

        # --- Vault do Obsidian (opcional) ---
        lbl_vault_titulo = QLabel(
            "Vault do Obsidian (opcional) — pasta .md "
            "para o grafo da tela Memória")
        lbl_vault_titulo.setStyleSheet(
            "font-size: 12px; font-weight: bold;")
        layout.addWidget(lbl_vault_titulo)
        linha_vault = QHBoxLayout()
        linha_vault.setSpacing(6)
        self.input_vault = QLineEdit()
        self.input_vault.setPlaceholderText("Ex: /home/duda/Documentos/Obsidian/MeuVault")
        self.input_vault.setText(vault)
        self.input_vault.setFixedHeight(28)
        self.input_vault.setStyleSheet(ESTILO_INPUT + f" font-size: {tamanho}px;")
        self.input_vault.editingFinished.connect(
            self._salvar_vault)
        linha_vault.addWidget(self.input_vault, stretch=1)
        self.btn_salvar_vault = QPushButton("Salvar")
        self.btn_salvar_vault.setCursor(Qt.PointingHandCursor)
        self.btn_salvar_vault.setFixedHeight(28)
        self.btn_salvar_vault.setFixedWidth(70)
        self.btn_salvar_vault.setStyleSheet(ESTILO_BOTAO)
        self.btn_salvar_vault.clicked.connect(self._salvar_vault)
        linha_vault.addWidget(self.btn_salvar_vault)
        layout.addLayout(linha_vault)
        self.lbl_vault_status = QLabel("")
        self.lbl_vault_status.setWordWrap(True)
        self.lbl_vault_status.setStyleSheet("color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_vault_status)

        layout.addStretch()

        # Espelha os widgets na janela principal para os metodos dela
        # (salvar_configuracoes_aparencia, salvar_vault_obsidian,
        # aplicar_aparencia, _atualizar_botoes_*) funcionarem sem
        # mudanca no entalho.py. Esta aba e criada depois da janela
        # principal, entao o espelho vence o da tela antiga.
        if janela is not None:
            janela.botoes_fonte = self.botoes_fonte
            janela.spin_tamanho = self.spin_tamanho
            janela.botoes_cor_entalho = self.botoes_cor_entalho
            janela.botoes_visual = self.botoes_visual
            janela.input_vault = self.input_vault
            janela.lbl_vault_status = self.lbl_vault_status
            janela.btn_salvar_vault = self.btn_salvar_vault
            janela.btn_salvar_cfg = self.btn_salvar_cfg
            janela.botoes_fonte_menu = \
                self.botoes_fonte_menu
            janela.botoes_fonte_menu_modelo = \
                self.botoes_fonte_menu_modelo
            janela.botoes_fonte_corpo = \
                self.botoes_fonte_corpo
            janela.spin_tamanho_corpo = \
                self.spin_tamanho_corpo

        self._atualizar_botoes_fonte()
        self._atualizar_botoes_fonte_menu_modelo()
        self._atualizar_botoes_fonte_menu()
        self._atualizar_botoes_cor_entalho()
        self._atualizar_botoes_cor_ultron()
        self._atualizar_botoes_visual()
        self._atualizar_botoes_letreiro()
        self._atualizar_botoes_papel_vivo()
        if getattr(self,
                   "_fontes_ausentes_aparencia", []):
            partes = [
                "fonte %s %s não existe (voltei pra %s)"
                % ("do menu" if secao == "menu"
                   else "do corpo", nome,
                   self.modelos_fonte[0])
                for secao, nome in
                self._fontes_ausentes_aparencia]
            self.lbl_status_aparencia.setText(
                "Senhor, " + "; ".join(partes) + ".")

    # ----- Fonte do CORPO (secao 2) -----
    def _escolher_fonte_corpo(self, nome_fonte):
        return self._escolher_fonte(nome_fonte)

    def _escolher_fonte(self, nome_fonte):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "_escolher_fonte"):
            janela._escolher_fonte(nome_fonte)
        else:
            if janela is not None:
                janela.fonte_atual = nome_fonte
                janela.fonte_corpo = nome_fonte
            try:
                dados = carregar_memoria()
                dados["fonte_corpo"] = nome_fonte
                dados["fonte_padrao"] = nome_fonte
                salvar_memoria(dados)
            except Exception:
                pass
            self._atualizar_botoes_fonte()
        self._atualizar_botoes_fonte()
        atual = getattr(
            self.janela_principal, "fonte_atual", None) \
            or nome_fonte
        self.lbl_status_aparencia.setText(
            "Corpo: fonte %s — já valendo e salva. "
            "Menu não mexi." % atual)

    def _atualizar_botoes_fonte(self):
        janela = self.janela_principal
        atual = getattr(janela, "fonte_atual", None)
        if atual is None:
            try:
                _dados = carregar_memoria()
                atual = (_dados.get("fonte_corpo")
                         or _dados.get("fonte_padrao", ""))
            except Exception:
                atual = ""
        for nome, btn in self.botoes_fonte.items():
            base = (ESTILO_BOTAO_FONTE_ATIVO
                    if nome == atual
                    else ESTILO_BOTAO_FONTE)
            # Previa: nome na propria fonte.
            btn.setStyleSheet(
                base + " font-family: '%s', sans-serif;"
                " font-size: 13px;"
                % nome.replace("'", ""))
            fonte_previa = QFont(nome)
            fonte_previa.setPixelSize(13)
            btn.setFont(fonte_previa)

    # ----- Fonte do MENU (secao 1) -----
    def _escolher_fonte_menu_modelo(self, nome_fonte):
        janela = self.janela_principal
        if janela is not None and hasattr(
                janela, "_escolher_fonte_menu_modelo"):
            janela._escolher_fonte_menu_modelo(nome_fonte)
        else:
            if janela is not None:
                janela.fonte_menu_modelo = nome_fonte
            try:
                dados = carregar_memoria()
                dados["fonte_menu_modelo"] = nome_fonte
                salvar_memoria(dados)
            except Exception:
                pass
        self._atualizar_botoes_fonte_menu_modelo()
        atual = getattr(
            self.janela_principal,
            "fonte_menu_modelo", None) or nome_fonte
        self.lbl_status_aparencia.setText(
            "Menu: fonte %s — já valendo e salva. "
            "Corpo não mexi." % atual)

    def _atualizar_botoes_fonte_menu_modelo(self):
        janela = self.janela_principal
        atual = getattr(janela, "fonte_menu_modelo",
                        None)
        if atual is None:
            try:
                _dados = carregar_memoria()
                atual = (_dados.get("fonte_menu_modelo")
                         or _dados.get("fonte_padrao", ""))
            except Exception:
                atual = ""
        for nome, btn in getattr(
                self, "botoes_fonte_menu_modelo",
                {}).items():
            base = (ESTILO_BOTAO_FONTE_ATIVO
                    if nome == atual
                    else ESTILO_BOTAO_FONTE)
            btn.setStyleSheet(
                base + " font-family: '%s', sans-serif;"
                " font-size: 13px;"
                % nome.replace("'", ""))
            fonte_previa = QFont(nome)
            fonte_previa.setPixelSize(13)
            btn.setFont(fonte_previa)

    def _escolher_fonte_menu(self, modo):
        janela = self.janela_principal
        if janela is not None and hasattr(
                janela, "_escolher_fonte_menu"):
            janela._escolher_fonte_menu(
                modo, origem="aparencia")
        else:
            try:
                dados = carregar_memoria()
                dados["fonte_menu"] = modo
                salvar_memoria(dados)
            except Exception:
                pass
            if janela is not None:
                janela.fonte_menu = modo
        self._atualizar_botoes_fonte_menu()
        rotulos = dict(MODOS_FONTE_MENU)
        self.lbl_status_aparencia.setText(
            "Menu: tamanho %s — já valendo e salvo. "
            "Corpo não mexi."
            % rotulos.get(modo, modo))

    def _atualizar_botoes_fonte_menu(self):
        janela = self.janela_principal
        atual = getattr(janela, "fonte_menu", None)
        if atual not in ("normal", "grande", "dobro"):
            try:
                atual = carregar_memoria().get(
                    "fonte_menu")
            except Exception:
                atual = None
        if atual not in ("normal", "grande", "dobro"):
            atual = "dobro"  # padrao novo
        for modo, btn in getattr(
                self, "botoes_fonte_menu", {}).items():
            btn.setStyleSheet(
                ESTILO_BOTAO_ATIVO if modo == atual
                else ESTILO_BOTAO)

    # ----- Cor do entalho -----
    def _escolher_cor_entalho(self, cor):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "_escolher_cor_entalho"):
            janela._escolher_cor_entalho(cor)
        else:
            if janela is not None:
                janela.cor_entalho = cor
            self._atualizar_botoes_cor_entalho()

    def _atualizar_botoes_cor_entalho(self):
        janela = self.janela_principal
        atual = getattr(janela, "cor_entalho", None) or "Preto"
        for cor, btn in self.botoes_cor_entalho.items():
            btn.setStyleSheet(
                ESTILO_BOTAO_ATIVO if cor == atual else ESTILO_BOTAO
            )

    # ----- Cor do Ultron (v7.18.2) -----
    def _cor_ultron_atual(self, alvo="robo"):
        # v7.18.4: cor salva de cada alvo.
        try:
            import tema_cor as _tema_alvo
            return _tema_alvo.cor_alvo(None, alvo)
        except Exception:
            pass
        janela = self.janela_principal
        cor = getattr(janela, "_cor_escolhida", None) \
            if janela is not None else None
        hex_cor = getattr(janela, "_hex_escolhido", None) \
            if janela is not None else None
        if not cor:
            try:
                import tema_cor as _tema
                dados = carregar_memoria()
                cor = _tema.cor_escolhida(dados)
                hex_cor = _tema.hex_escolhido(dados)
            except Exception:
                cor, hex_cor = "verde", ""
        return cor, hex_cor or ""

    def _escolher_cor_ultron(self, cor,
                             hex_personalizado=None,
                             alvo="robo"):
        janela = self.janela_principal
        aplicada = ""
        if janela is not None and hasattr(
                janela, "aplicar_cor_alvo"):
            aplicada = janela.aplicar_cor_alvo(
                alvo, cor, persistir=True,
                hex_personalizado=hex_personalizado)
        elif janela is not None and hasattr(
                janela, "aplicar_cor_tema"):
            aplicada = janela.aplicar_cor_tema(
                cor, origem="carlos", persistir=True,
                hex_personalizado=hex_personalizado)
        else:
            try:
                import tema_cor as _tema
                aplicada = _tema.salvar_escolha_alvo(
                    alvo, cor,
                    hex_personalizado=hex_personalizado)
                if janela is not None and aplicada:
                    janela._cor_escolhida = aplicada
                    janela._cor_tema_atual = aplicada
                    janela._hex_escolhido = \
                        _tema.normalizar_hex(
                            hex_personalizado)
                    janela._hex_atual = \
                        janela._hex_escolhido
            except Exception:
                aplicada = ""
        self._atualizar_botoes_cor_ultron()
        if aplicada:
            try:
                import tema_cor as _tema
                nome = _tema.tons(
                    aplicada, hex_personalizado)["nome"]
            except Exception:
                nome = aplicada
            self.lbl_status_aparencia.setText(
                "Cor do %s: %s — já valendo e salva."
                % ("robozinho" if alvo == "robo" else "fogo",
                   nome))
        else:
            self.lbl_status_aparencia.setText(
                "Senhor, essa cor não consegui aplicar.")
        return aplicada

    def _abrir_seletor_cor_ultron(self, alvo="robo"):
        cor_atual, hex_atual = self._cor_ultron_atual(alvo)
        inicial = QColor("#fb923c")
        try:
            import tema_cor as _tema
            inicial = QColor(_tema.tons(
                cor_atual, hex_atual)["principal"])
        except Exception:
            pass
        dialogo = QColorDialog(inicial, self)
        dialogo.setWindowTitle("Cor do %s" % ("robozinho" if alvo == "robo" else "fogo"))
        # Previa ao vivo: arrastando no seletor, o
        # Ultron muda na hora; cancelar volta pra
        # cor que estava, confirmar salva.
        dialogo.currentColorChanged.connect(
            lambda c, a=alvo: self._previa_cor_ultron(c, alvo=a))
        if dialogo.exec_() == QColorDialog.Accepted:
            escolhida = dialogo.selectedColor()
            if escolhida.isValid():
                self._escolher_cor_ultron(
                    "personalizada",
                    hex_personalizado=escolhida.name(),
                    alvo=alvo)
                return
        self._restaurar_cor_ultron(cor_atual, hex_atual, alvo=alvo)

    def _previa_cor_ultron(self, qcor, alvo="robo"):
        janela = self.janela_principal
        if janela is None or not qcor.isValid():
            return
        if hasattr(janela, "aplicar_cor_alvo"):
            try:
                janela.aplicar_cor_alvo(
                    alvo, "personalizada", persistir=False,
                    hex_personalizado=qcor.name())
            except Exception:
                pass
        self._atualizar_botoes_cor_ultron(
            previa_hex=qcor.name(), alvo=alvo)

    def _restaurar_cor_ultron(self, cor, hex_cor, alvo="robo"):
        janela = self.janela_principal
        if janela is not None and hasattr(
                janela, "aplicar_cor_alvo"):
            try:
                janela.aplicar_cor_alvo(
                    alvo, cor, persistir=False,
                    hex_personalizado=hex_cor)
            except Exception:
                pass
        self._atualizar_botoes_cor_ultron()

    def _aplicar_hex_ultron(self, alvo="robo"):
        _ui = getattr(self, "_cor_alvos_ui", {}).get(alvo) or {}
        texto = (_ui.get("input") or self.input_hex_ultron).text().strip()
        if not texto:
            return
        try:
            import tema_cor as _tema
            limpo = _tema.normalizar_hex(texto)
        except Exception:
            limpo = ""
        if not limpo:
            self.lbl_status_aparencia.setText(
                "Senhor, hex inválido — usa tipo "
                "#fb923c.")
            self._atualizar_botoes_cor_ultron()
            return
        self._escolher_cor_ultron(
            "personalizada", hex_personalizado=limpo,
            alvo=alvo)

    def _atualizar_botoes_cor_ultron(self,
                                     previa_hex=None,
                                     alvo=None):
        if alvo is None:
            for _a in ("robo", "fogo"):
                self._atualizar_botoes_cor_ultron(alvo=_a)
            return
        try:
            import tema_cor as _tema
        except Exception:
            return
        cor_atual, hex_atual = self._cor_ultron_atual(alvo)
        if previa_hex:
            cor_atual = "personalizada"
            hex_atual = previa_hex
        _ui = getattr(self, "_cor_alvos_ui", {}).get(alvo) or {}
        for chave, btn in (_ui.get("botoes") or {}).items():
            principal = _tema.tons(chave)["principal"]
            borda = ("3px solid #f4f4f5"
                     if chave == cor_atual
                     else "1px solid #52525b")
            btn.setStyleSheet(
                "background-color: %s; border: %s;"
                " border-radius: 6px;"
                % (principal, borda))
        btn_pers = _ui.get("btn_pers")
        if btn_pers is not None:
            if cor_atual == "personalizada":
                principal = _tema.tons(
                    cor_atual, hex_atual)["principal"]
                btn_pers.setStyleSheet(
                    "background-color: %s; color: #111827;"
                    " border: 2px solid #f4f4f5;"
                    " border-radius: 6px; font-size: 12px;"
                    " font-weight: bold;" % principal)
            else:
                btn_pers.setStyleSheet(ESTILO_BOTAO)
        entrada = _ui.get("input")
        if entrada is not None and \
                not entrada.hasFocus():
            entrada.setText(
                hex_atual if cor_atual ==
                "personalizada" else "")
        previa = _ui.get("lbl")
        if previa is not None:
            tons_atual = _tema.tons(cor_atual, hex_atual)
            previa.setText(
                "● %s" % tons_atual["nome"])
            previa.setStyleSheet(
                "color: %s; font-weight: bold;"
                " font-size: 12px;"
                % tons_atual["principal"])

    # ----- Visual -----
    def _escolher_visual(self, vis):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "_escolher_visual"):
            janela._escolher_visual(vis)
        else:
            if janela is not None:
                janela.visual = vis
            self._atualizar_botoes_visual()

    def _atualizar_botoes_visual(self):
        janela = self.janela_principal
        atual = getattr(janela, "visual", None) or "Clássico"
        for vis, btn in self.botoes_visual.items():
            btn.setStyleSheet(
                ESTILO_BOTAO_ATIVO if vis == atual else ESTILO_BOTAO
            )

    # ----- Letreiro da pílula (v6.9.6) -----
    def _escolher_letreiro(self, modo):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "aplicar_letreiro"):
            janela.aplicar_letreiro(modo)
        else:
            # Reserva sem janela principal: salva direto.
            try:
                dados = carregar_memoria()
                dados["letreiro_modo"] = modo
                salvar_memoria(dados)
            except Exception:
                pass
            if janela is not None:
                janela.letreiro_modo = modo
        self._atualizar_botoes_letreiro()

    def _atualizar_botoes_letreiro(self):
        janela = self.janela_principal
        atual = getattr(janela, "letreiro_modo", None)
        if atual is None:
            try:
                atual = carregar_memoria().get(
                    "letreiro_modo", "clima_noticias")
            except Exception:
                atual = "clima_noticias"
        for modo, btn in getattr(
                self, "botoes_letreiro", {}).items():
            btn.setStyleSheet(
                ESTILO_BOTAO_ATIVO if modo == atual
                else ESTILO_BOTAO)

    # ----- Papel vivo (v7.6.7) -----
    def _alternar_papel_vivo(self, valor):
        janela = self.janela_principal
        aplicar = getattr(janela, "aplicar_papel_vivo",
                          None) if janela else None
        if callable(aplicar):
            aplicar(ligado=bool(valor),
                    origem="configuracoes")
        else:
            try:
                import papel_vivo as _pv
                _pv.definir_ligado(valor)
            except Exception:
                pass
        self._atualizar_botoes_papel_vivo()

    def _atualizar_botoes_papel_vivo(self):
        try:
            import papel_vivo as _pv
            atual = _pv.ligado()
        except Exception:
            atual = False  # padrao desligado (v7.7.6)
        for valor, btn in getattr(
                self, "botoes_papel_vivo", {}).items():
            btn.setStyleSheet(
                ESTILO_BOTAO_ATIVO if valor == atual
                else ESTILO_BOTAO)

    def showEvent(self, event):
        super().showEvent(event)
        self._atualizar_botoes_cor_ultron()
        self._atualizar_botoes_papel_vivo()
        self._atualizar_botoes_fonte()
        self._atualizar_botoes_fonte_menu_modelo()
        self._atualizar_botoes_fonte_menu()

    def _ao_mudar_tamanho(self, valor):
        # Tamanho SO do corpo: vale no clique da
        # setinha e nao mexe no menu.
        janela = self.janela_principal
        if janela is not None and hasattr(
                janela, "_escolher_tamanho_fonte"):
            janela._escolher_tamanho_fonte(int(valor))
        elif janela is not None:
            janela.tamanho_atual = int(valor)
            janela.tamanho_corpo = int(valor)
            try:
                dados = carregar_memoria()
                dados["tamanho_corpo"] = int(valor)
                dados["tamanho_fonte"] = int(valor)
                salvar_memoria(dados)
            except Exception:
                pass
            if hasattr(janela, "aplicar_aparencia"):
                try:
                    janela.aplicar_aparencia()
                except Exception:
                    pass
        self.lbl_status_aparencia.setText(
            "Corpo: tamanho %d px — já valendo e "
            "salvo. Menu não mexi." % int(valor))

    # ----- Salvar -----
    def _salvar_aparencia(self):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "salvar_configuracoes_aparencia"):
            janela.salvar_configuracoes_aparencia()
            # O metodo antigo so salva fonte+tamanho; cor e visual
            # vivem nesta aba, entao persistem aqui, no mesmo arquivo.
            try:
                # v6.9.4: mescla com o arquivo atual, nunca
                # sobrescreve ajuste novo com copia velha.
                dados = carregar_memoria()
                dados["cor_entalho"] = getattr(janela, "cor_entalho", "Preto")
                dados["visual"] = getattr(janela, "visual", "Clássico")
                salvar_memoria(dados)
                janela.dados_memoria = dados
            except Exception:
                pass
        else:
            # Reserva: sem janela principal (ou sem o metodo), salva
            # direto no mesmo lugar e aplica se der.
            try:
                dados = carregar_memoria()
            except Exception:
                dados = {}
            if janela is not None:
                janela.fonte_atual = self._fonte_selecionada()
                janela.fonte_corpo = janela.fonte_atual
                janela.tamanho_atual = self.spin_tamanho.value()
                janela.tamanho_corpo = janela.tamanho_atual
                janela.cor_entalho = self._cor_selecionada()
                janela.visual = self._visual_selecionado()
                dados = getattr(janela, "dados_memoria", dados) or dados
            dados["fonte_corpo"] = self._fonte_selecionada()
            dados["tamanho_corpo"] = self.spin_tamanho.value()
            dados["fonte_padrao"] = self._fonte_selecionada()
            dados["tamanho_fonte"] = self.spin_tamanho.value()
            if janela is not None:
                # Menu gravado como esta: salvar o
                # corpo nunca sobrescreve o menu.
                dados["fonte_menu"] = getattr(
                    janela, "fonte_menu", "dobro")
                dados["fonte_menu_modelo"] = getattr(
                    janela, "fonte_menu_modelo",
                    dados.get("fonte_menu_modelo"))
            dados["cor_entalho"] = self._cor_selecionada()
            dados["visual"] = self._visual_selecionado()
            try:
                salvar_memoria(dados)
            except Exception:
                pass
            if janela is not None:
                janela.dados_memoria = dados
                if hasattr(janela, "aplicar_aparencia"):
                    try:
                        janela.aplicar_aparencia()
                    except Exception:
                        pass
        self.lbl_status_aparencia.setText(
            "Confirmado — já estava valendo.")

    def _fonte_selecionada(self):
        janela = self.janela_principal
        atual = getattr(janela, "fonte_atual", None) if janela is not None else None
        return atual or "Segoe UI"

    def _cor_selecionada(self):
        janela = self.janela_principal
        atual = getattr(janela, "cor_entalho", None) if janela is not None else None
        return atual or "Preto"

    def _visual_selecionado(self):
        janela = self.janela_principal
        atual = getattr(janela, "visual", None) if janela is not None else None
        return atual or "Clássico"

    # ----- Vault do Obsidian -----
    def _salvar_vault(self):
        janela = self.janela_principal
        if janela is not None and hasattr(janela, "salvar_vault_obsidian"):
            janela.salvar_vault_obsidian()
            return
        # Reserva: mesma logica do entalho.py (chave "vault_obsidian").
        caminho = self.input_vault.text().strip()
        try:
            dados = carregar_memoria()
        except Exception:
            dados = {}
        dados["vault_obsidian"] = caminho
        try:
            salvar_memoria(dados)
        except Exception:
            self.lbl_vault_status.setText("Não consegui salvar. Tenta de novo.")
            return
        if janela is not None:
            janela.dados_memoria = dados
        if caminho and not os.path.isdir(caminho):
            self.lbl_vault_status.setText(
                "Pasta não encontrada: o grafo continua só com as lembranças normais.")
        elif caminho:
            self.lbl_vault_status.setText(
                "Vault salvo. O grafo da tela Memória foi atualizado.")
        else:
            self.lbl_vault_status.setText(
                "Vault removido. O grafo usa só as lembranças normais.")
        if janela is not None and hasattr(janela, "_recarregar_grafo_memoria"):
            try:
                janela._recarregar_grafo_memoria()
            except Exception:
                pass
