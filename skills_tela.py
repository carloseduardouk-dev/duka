# skills_tela.py — Ultron v7.2.8 (base v7.2.4)
# v7.2.8: botao Testar na areia (caixa de areia leve,
# ideia do AIO Sandbox com credito, sem Docker): copia
# isolada, rede desligada, sem chaves, relatorio antes
# de qualquer aprovacao.
# Secao "Skills aprendidas" DENTRO da tela Habilidades
# (desenho confirmado pelo Carlos: skill e habilidades
# juntas, sem tela separada nem item novo de menu).
# Importar ali mesmo: soltar o .zip na secao, escolher
# arquivo ou colar link do GitHub -> previa (nome,
# descricao, autor, estrelas/atualizacao quando o GitHub
# responde, o que tem dentro, script explicado) -> so
# instala com o sim dele. Script fica em quarentena e so
# roda com aprovacao explicita, um por um.
# Regras: PyQt5, ZERO rolagem nova, sem QComboBox, botoes
# de 28 px, cor em QLabel (nada de HTML <font> em
# QPushButton). Lista paginada por botoes (3 por pagina).
import os
import threading

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QLineEdit, QFileDialog, QMessageBox, QSizePolicy,
)
from PyQt5.QtCore import Qt, pyqtSignal

try:
    import skills_importador as _skills
except Exception:
    _skills = None

ESTILO_BOTAO = (
    "background-color: #27272a; color: #f4f4f5; "
    "border-radius: 6px; font-size: 11px; padding: 2px 8px;")
ESTILO_BOTAO_ATIVO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-weight: bold; font-size: 11px; padding: 2px 8px;")
ESTILO_CARTAO = (
    "QFrame { background-color: #18191d; border: 1px solid "
    "#27272a; border-radius: 10px; }")
POR_PAGINA = 3


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_BOTAO)
    return b


def _rotulo(texto, estilo="color: #a1a1aa; font-size: 11px; "
                          "border: none;"):
    lbl = QLabel(texto)
    lbl.setWordWrap(True)
    lbl.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
    lbl.setMinimumWidth(0)
    lbl.setStyleSheet(estilo)
    return lbl


class SecaoSkillsAprendidas(QWidget):
    """Importador + lista de skills, dentro de Habilidades."""

    _previa_pronta = pyqtSignal(object)
    _script_pronto = pyqtSignal(object)

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self._previa = None
        self._pagina = 0
        self._ocupado = False
        self.setAcceptDrops(True)
        self._previa_pronta.connect(self._ao_previa)
        self._script_pronto.connect(self._ao_script)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)

        titulo = QLabel("Skills aprendidas")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold; border: none;"
            % (int(tamanho_padrao) + 1))
        lay.addWidget(titulo)
        lay.addWidget(_rotulo(
            "Skill é uma pasta com SKILL.md que me ensina um "
            "jeito de trabalhar. Solte o .zip aqui, escolha o "
            "arquivo ou cole um link do GitHub: eu mostro a "
            "prévia e só instalo com o seu sim. Script, se "
            "tiver, fica em quarentena e nunca roda sozinho."))

        linha_importar = QHBoxLayout()
        linha_importar.setSpacing(6)
        self.btn_escolher_zip = _botao("Escolher zip da skill")
        self.btn_escolher_zip.clicked.connect(self._escolher_zip)
        linha_importar.addWidget(self.btn_escolher_zip)
        self.campo_github = QLineEdit()
        self.campo_github.setPlaceholderText(
            "ou cola o link do GitHub da skill")
        self.campo_github.setFixedHeight(28)
        self.campo_github.setStyleSheet(
            "background-color: #27272a; color: #f4f4f5; "
            "border: 1px solid #3f3f46; border-radius: 6px; "
            "font-size: 11px; padding: 2px 6px;")
        self.campo_github.returnPressed.connect(
            self._analisar_github)
        linha_importar.addWidget(self.campo_github, stretch=1)
        self.btn_analisar = _botao("Analisar")
        self.btn_analisar.clicked.connect(self._analisar_github)
        linha_importar.addWidget(self.btn_analisar)
        lay.addLayout(linha_importar)

        # Previa: altura fixa, texto cortado com tooltip cheio.
        self.lbl_previa = _rotulo(
            "Nenhuma skill em análise. Nada instala sem a "
            "prévia e o seu sim.",
            "color: #d4d4d8; font-size: 11px; border: 1px "
            "dashed #3f3f46; border-radius: 8px; padding: 6px;")
        self.lbl_previa.setFixedHeight(104)
        self.lbl_previa.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        lay.addWidget(self.lbl_previa)

        linha_previa = QHBoxLayout()
        linha_previa.setSpacing(6)
        self.btn_instalar = _botao("Instalar (meu sim)")
        self.btn_instalar.setStyleSheet(ESTILO_BOTAO_ATIVO)
        self.btn_instalar.setEnabled(False)
        self.btn_instalar.clicked.connect(self._instalar)
        linha_previa.addWidget(self.btn_instalar)
        self.btn_cancelar = _botao("Cancelar")
        self.btn_cancelar.setEnabled(False)
        self.btn_cancelar.clicked.connect(self._cancelar)
        linha_previa.addWidget(self.btn_cancelar)
        self.lbl_status = _rotulo("")
        linha_previa.addWidget(self.lbl_status, stretch=1)
        lay.addLayout(linha_previa)

        self.caixa_lista = QWidget()
        self.lay_lista = QVBoxLayout(self.caixa_lista)
        self.lay_lista.setContentsMargins(0, 0, 0, 0)
        self.lay_lista.setSpacing(4)
        lay.addWidget(self.caixa_lista)

        linha_pagina = QHBoxLayout()
        linha_pagina.setSpacing(6)
        self.btn_anterior = _botao("Anterior")
        self.btn_anterior.clicked.connect(
            lambda: self._mudar_pagina(-1))
        linha_pagina.addWidget(self.btn_anterior)
        self.lbl_pagina = _rotulo("")
        linha_pagina.addWidget(self.lbl_pagina)
        self.btn_proxima = _botao("Próxima")
        self.btn_proxima.clicked.connect(
            lambda: self._mudar_pagina(1))
        linha_pagina.addWidget(self.btn_proxima)
        linha_pagina.addStretch()
        lay.addLayout(linha_pagina)
        lay.addStretch()
        self.atualizar()

    # ---------- arrastar e soltar ----------
    def dragEnterEvent(self, event):
        try:
            urls = event.mimeData().urls()
            if any(u.toLocalFile().lower().endswith(".zip")
                   for u in urls):
                event.acceptProposedAction()
                self.lbl_status.setText(
                    "Solta o zip que eu analiso — sem instalar "
                    "e sem rodar nada.")
                return
        except Exception:
            pass
        event.ignore()

    def dropEvent(self, event):
        try:
            for url in event.mimeData().urls():
                caminho = url.toLocalFile()
                if caminho.lower().endswith(".zip"):
                    self.analisar_zip(caminho)
                    event.acceptProposedAction()
                    return
        except Exception:
            pass
        event.ignore()

    # ---------- analisar / instalar ----------
    def _ocupar(self, ocupado, texto=""):
        self._ocupado = bool(ocupado)
        for btn in (self.btn_escolher_zip, self.btn_analisar):
            btn.setEnabled(not ocupado)
        if texto:
            self.lbl_status.setText(texto)

    def _escolher_zip(self):
        caminho, _filtro = QFileDialog.getOpenFileName(
            self, "Escolher zip da skill",
            os.path.expanduser("~/Downloads"),
            "Zip da skill (*.zip)")
        if caminho:
            self.analisar_zip(caminho)

    def analisar_zip(self, caminho):
        if _skills is None:
            self.lbl_status.setText(
                "O importador de skills não carregou nesta "
                "instalação.")
            return
        self._ocupar(True, "Analisando o zip (sem rodar nada)…")

        def _rodar():
            try:
                previa = _skills.analisar_zip(caminho)
            except Exception:
                previa = {"ok": False, "erro": (
                    "Tropecei analisando esse zip. Nada foi "
                    "instalado nem rodado.")}
            self._previa_pronta.emit(previa)

        threading.Thread(target=_rodar, daemon=True).start()

    def _analisar_github(self):
        url = self.campo_github.text().strip()
        if not url:
            self.lbl_status.setText(
                "Cola o link do GitHub primeiro, Carlos.")
            return
        if _skills is None:
            self.lbl_status.setText(
                "O importador de skills não carregou nesta "
                "instalação.")
            return
        self._ocupar(True, "Baixando e analisando do GitHub…")

        def _rodar():
            try:
                previa = _skills.analisar_github(url)
            except Exception:
                previa = {"ok": False, "erro": (
                    "Tropecei falando com o GitHub. Nada foi "
                    "instalado; sem dado eu não invento.")}
            self._previa_pronta.emit(previa)

        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_previa(self, previa):
        self._ocupar(False)
        self._previa = previa if previa.get("ok") else None
        if _skills is not None:
            texto = _skills.texto_previa(previa)
        else:
            texto = previa.get("erro") or "Sem prévia."
        self.lbl_previa.setToolTip(texto)
        # Cabe na caixinha sem rolagem: corta com reticências
        # e o texto inteiro fica no tooltip.
        linhas = texto.splitlines()
        if len(linhas) > 7:
            linhas = linhas[:7] + ["… (passa o mouse pra ver tudo)"]
        self.lbl_previa.setText("\n".join(linhas))
        self.btn_instalar.setEnabled(bool(self._previa))
        self.btn_cancelar.setEnabled(True)
        if previa.get("_instalou"):
            self.lbl_status.setText("Instalada e ligada.")
            self.atualizar()
        elif self._previa:
            self.lbl_status.setText(
                "Prévia pronta — instalar é só com o seu sim.")
        else:
            self.lbl_status.setText("Não instalei nada.")

    def _instalar(self):
        if not self._previa or _skills is None:
            return
        previa = self._previa
        self._ocupar(True, "Instalando o texto da skill…")

        def _rodar():
            try:
                ok, mensagem = _skills.instalar(previa)
            except Exception:
                ok, mensagem = False, (
                    "Tropecei instalando. Nada rodou.")
            self._previa_pronta.emit(
                {"ok": False, "erro": mensagem,
                 "_instalou": ok})

        threading.Thread(target=_rodar, daemon=True).start()

    def _cancelar(self):
        self._previa = None
        self.btn_instalar.setEnabled(False)
        self.btn_cancelar.setEnabled(False)
        self.lbl_previa.setText(
            "Análise cancelada. Nada foi instalado.")
        self.lbl_previa.setToolTip("")
        self.lbl_status.setText("")

    # ---------- lista ----------
    def atualizar(self):
        if _skills is None:
            skills = []
        else:
            try:
                skills = _skills.listar_skills()
            except Exception:
                skills = []
        self._skills = skills
        paginas = max(1, (len(skills) + POR_PAGINA - 1)
                      // POR_PAGINA)
        self._pagina = max(0, min(self._pagina, paginas - 1))
        while self.lay_lista.count():
            item = self.lay_lista.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        if not skills:
            self.lay_lista.addWidget(_rotulo(
                "Nenhuma skill aprendida ainda."))
        for skill in skills[self._pagina * POR_PAGINA:
                            (self._pagina + 1) * POR_PAGINA]:
            self.lay_lista.addWidget(self._linha_skill(skill))
        self.lbl_pagina.setText(
            "Página %d de %d · %d skill(s)"
            % (self._pagina + 1, paginas, len(skills)))
        self.btn_anterior.setEnabled(self._pagina > 0)
        self.btn_proxima.setEnabled(self._pagina < paginas - 1)

    def _mudar_pagina(self, delta):
        self._pagina += int(delta)
        self.atualizar()

    def _linha_skill(self, skill):
        cartao = QFrame()
        cartao.setStyleSheet(ESTILO_CARTAO)
        lay = QHBoxLayout(cartao)
        lay.setContentsMargins(8, 4, 8, 4)
        lay.setSpacing(6)
        ligada = bool(skill.get("ligada"))
        nome = skill.get("nome") or skill["slug"]
        scripts = skill.get("scripts") or []
        detalhe = skill.get("descricao") or ""
        if scripts:
            detalhe += (" · %d script(s) em quarentena"
                        % len(scripts))
        teste = skill.get("ultimo_teste_areia") or {}
        if teste.get("quando"):
            detalhe += " · testado na areia em %s" % str(
                teste["quando"])[:10]
        lbl = _rotulo(
            "%s %s — %s" % ("●" if ligada else "○", nome,
                            detalhe),
            "color: %s; font-size: 11px; border: none;"
            % ("#f4f4f5" if ligada else "#71717a"))
        lbl.setToolTip("%s\n%s\nOrigem: %s" % (
            nome, skill.get("descricao") or "",
            skill.get("origem") or "?"))
        lay.addWidget(lbl, stretch=1)
        btn_alternar = _botao("Desligar" if ligada else "Ligar")
        btn_alternar.clicked.connect(
            lambda _, s=skill["slug"], l=not ligada:
            self._alternar(s, l))
        lay.addWidget(btn_alternar)
        if scripts:
            btn_areia = _botao("Testar na areia")
            btn_areia.clicked.connect(
                lambda _, sk=dict(skill): self._testar_areia(sk))
            lay.addWidget(btn_areia)
            btn_rodar = _botao("Rodar script…")
            btn_rodar.clicked.connect(
                lambda _, sk=dict(skill): self._rodar_script(sk))
            lay.addWidget(btn_rodar)
        btn_remover = _botao("Remover")
        btn_remover.clicked.connect(
            lambda _, sk=dict(skill): self._remover(sk))
        lay.addWidget(btn_remover)
        return cartao

    def _alternar(self, slug, ligada):
        if _skills is None:
            return
        _ok, mensagem = _skills.alternar_skill(slug, ligada)
        self.lbl_status.setText(mensagem)
        self.atualizar()

    def _remover(self, skill):
        nome = skill.get("nome") or skill["slug"]
        resposta = QMessageBox.question(
            self, "Remover skill",
            "Remover a skill \"%s\"? Ela vai pra quarentena "
            "de 30 dias — não apago de vez." % nome,
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta != QMessageBox.Yes or _skills is None:
            return
        _ok, mensagem = _skills.remover_skill(skill["slug"])
        self.lbl_status.setText(mensagem)
        self.atualizar()

    def _testar_areia(self, skill):
        # Caixa de areia leve: copia isolada, rede
        # desligada, sem chaves. Testar nao aprova nada.
        if _skills is None:
            return
        scripts = skill.get("scripts") or []
        if not scripts:
            return
        nome_script = scripts[0]
        self._ocupar(
            True, "Testando na caixa de areia (rede "
                  "desligada, sem chaves)…")
        slug = skill["slug"]

        def _rodar():
            try:
                resultado = _skills.testar_na_areia(
                    slug, nome_script)
            except Exception:
                resultado = (False, "Tropecei montando a "
                                    "caixa de areia. Nada "
                                    "rodou de verdade.")
            self._script_pronto.emit(resultado)

        threading.Thread(target=_rodar, daemon=True).start()

    def _rodar_script(self, skill):
        # Aprovacao explicita, um script por vez, com a
        # explicacao da leitura estatica na confirmacao.
        if _skills is None:
            return
        scripts = skill.get("scripts") or []
        if not scripts:
            return
        nome_script = scripts[0]
        explicacao = ""
        try:
            caminho = os.path.join(
                skill["pasta"],
                _skills.PASTA_SCRIPTS_QUARENTENA, nome_script)
            with open(caminho, encoding="utf-8",
                      errors="replace") as f:
                conteudo = f.read(200 * 1024)
            explicacoes, bloqueios = _skills.explicar_script(
                conteudo, nome_script)
            explicacao = "; ".join(explicacoes)
            if bloqueios:
                QMessageBox.warning(
                    self, "Script recusado",
                    "Não rodo \"%s\" nem com aprovação, "
                    "Carlos: ele %s."
                    % (nome_script, "; ".join(bloqueios)))
                return
        except Exception:
            explicacao = "não consegui reler o script"
        extra = ""
        teste = skill.get("ultimo_teste_areia") or {}
        if teste.get("resumo"):
            extra += ("\n\nUltimo teste na caixa de areia "
                      "(%s):\n%s"
                      % (str(teste.get("quando") or "")[:16],
                         str(teste["resumo"])[:400]))
        else:
            extra += ("\n\nDica: o botao Testar na areia "
                      "roda uma copia isolada, sem rede e "
                      "sem chaves, e mostra o relatorio "
                      "antes de voce decidir.")
        if len(scripts) > 1:
            extra = ("\n\nTem %d scripts em quarentena; este "
                     "botão roda só o primeiro (%s), um por "
                     "vez." % (len(scripts), nome_script))
        resposta = QMessageBox.question(
            self, "Rodar script da skill?",
            "Rodar \"%s\" agora, com a sua aprovação?\n\n"
            "Pelo que li (sem rodar), ele %s.\n\nRoda sem "
            "sudo/senha, na pasta da skill, com teto de %d "
            "segundos. Nunca roda sozinho.%s"
            % (nome_script, explicacao,
               _skills.TIMEOUT_SCRIPT_S, extra),
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta != QMessageBox.Yes:
            self.lbl_status.setText(
                "Não rodei nada — sem o seu sim, script "
                "continua em quarentena.")
            return
        self._ocupar(True, "Rodando o script aprovado…")
        slug = skill["slug"]

        def _rodar():
            try:
                resultado = _skills.executar_script(
                    slug, nome_script, aprovado=True)
            except Exception:
                resultado = (False, "Tropecei rodando o script.")
            self._script_pronto.emit(resultado)

        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_script(self, resultado):
        self._ocupar(False)
        _ok, mensagem = resultado
        self.lbl_previa.setToolTip(mensagem)
        linhas = str(mensagem).splitlines()
        self.lbl_previa.setText("\n".join(linhas[:7]))
        self.lbl_status.setText("Script terminou — saída acima.")
        self.atualizar()

    def showEvent(self, event):
        super().showEvent(event)
        try:
            self.atualizar()
        except Exception:
            pass
