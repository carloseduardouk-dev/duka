# caderno_tela.py — Ultron v7.2.5
# Tela Caderno: o que ele aprendeu hoje, fonte, o que
# ainda nao sabe e quiz curto opcional. Limpa, sem
# rolagem (1 QScrollArea no app, so na Conversa), sem
# QComboBox, botoes de 28 px. Sem estudo no dia, diz que
# nao estudou e por que — nada inventado (caderno.py).
# Estudar agora roda em thread; a tela nunca trava.
import threading

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
)
from PyQt5.QtCore import Qt, pyqtSignal

ESTILO_NORMAL = ("background-color: #18191d; color: #f4f4f5; "
                 "border: 1px solid #27272a; border-radius: 6px; "
                 "font-size: 11px; padding: 2px 6px;")


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_NORMAL)
    return b


class TelaCaderno(QWidget):
    estudo_pronto = pyqtSignal(str)

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.tamanho_atual = int(tamanho_padrao or 13)
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        self._pagina = {}
        self._estudando = False
        self.estudo_pronto.connect(self._ao_estudar)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 4, 6, 4)
        layout.setSpacing(6)
        titulo = QLabel("Caderno de aprendizado")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold;"
            % (self.tamanho_atual + 3))
        layout.addWidget(titulo)

        self.lbl_hoje = QLabel("")
        self.lbl_hoje.setWordWrap(True)
        self.lbl_hoje.setStyleSheet(
            "color: #e4e4e7; font-size: %dpx;"
            % (self.tamanho_atual - 1))
        layout.addWidget(self.lbl_hoje)

        self.lbl_fonte = QLabel("")
        self.lbl_fonte.setWordWrap(True)
        self.lbl_fonte.setStyleSheet(
            "color: #a1a1aa; font-size: %dpx;"
            % (self.tamanho_atual - 2))
        layout.addWidget(self.lbl_fonte)

        self.lbl_lacuna = QLabel("")
        self.lbl_lacuna.setWordWrap(True)
        self.lbl_lacuna.setStyleSheet(
            "color: #fbbf24; font-size: %dpx;"
            % (self.tamanho_atual - 2))
        layout.addWidget(self.lbl_lacuna)

        self.lbl_quiz = QLabel("")
        self.lbl_quiz.setWordWrap(True)
        self.lbl_quiz.setStyleSheet(
            "color: #a3e635; font-size: %dpx;"
            % (self.tamanho_atual - 2))
        layout.addWidget(self.lbl_quiz)

        self.botoes_quiz = []
        for indice in range(3):
            btn = _botao("")
            btn.setVisible(False)
            btn.clicked.connect(
                lambda _c=False, i=indice:
                self._responder_quiz(i))
            layout.addWidget(btn)
            self.botoes_quiz.append(btn)

        self.lbl_resultado_quiz = QLabel("")
        self.lbl_resultado_quiz.setWordWrap(True)
        self.lbl_resultado_quiz.setStyleSheet(
            "color: #e4e4e7; font-size: %dpx;"
            % (self.tamanho_atual - 2))
        layout.addWidget(self.lbl_resultado_quiz)

        linha = QHBoxLayout()
        linha.setSpacing(4)
        self.btn_estudar = _botao("Estudar agora")
        self.btn_estudar.clicked.connect(self._estudar)
        linha.addWidget(self.btn_estudar)
        self.btn_atualizar = _botao("Atualizar caderno")
        self.btn_atualizar.clicked.connect(self.ao_entrar)
        linha.addWidget(self.btn_atualizar)
        linha.addStretch()
        layout.addLayout(linha)
        layout.addStretch()
        self.ao_entrar()

    def _contexto(self):
        """Intensidade/silencio/sede reais do Modo Vivo;
        sem ele, padrao honesto."""
        intensidade, silencio, sede = "normal", False, True
        try:
            import modo_vivo as _mv
            servico = getattr(_mv, "_servico", None)
            if servico is not None:
                intensidade = servico.estado.get(
                    "intensidade") or "normal"
                sede = bool(servico.estado.get(
                    "sede_sabedoria", True))
                silencio = bool(
                    servico.motor.em_silencio())
        except Exception:
            pass
        return intensidade, silencio, sede

    def ao_entrar(self):
        try:
            import caderno
            intensidade, silencio, sede = self._contexto()
            self._pagina = caderno.montar_caderno(
                intensidade=intensidade, silencio=silencio,
                sede_ligada=sede)
        except Exception:
            self.lbl_hoje.setText(
                "Tropecei abrindo meu caderno, Carlos — "
                "não invento estudo. Tenta de novo.")
            return
        pagina = self._pagina
        if pagina.get("estudou_hoje"):
            self.lbl_hoje.setText(
                "Hoje estudei %s.\n%s"
                % (pagina["assunto"], pagina["resumo"]))
            self.lbl_fonte.setText(
                "Fonte: %s%s"
                % (pagina["fonte"],
                   " · meu cérebro local organizou esta "
                   "página aqui dentro"
                   if pagina.get("revisao_local") else ""))
            self.lbl_lacuna.setText(
                "O que ainda não sei: %s"
                % pagina["lacuna"])
        else:
            self.lbl_hoje.setText(
                "Hoje ainda não estudei, Carlos: %s."
                % pagina.get("motivo_sem_estudo", ""))
            ultimos = pagina.get("ultimos") or []
            self.lbl_fonte.setText(
                ("Último estudo: %s — %s (fonte: %s)"
                 % (ultimos[0]["data"],
                    ultimos[0]["assunto"],
                    ultimos[0]["fonte"]))
                if ultimos else
                "Nenhum estudo guardado ainda.")
            lacunas = pagina.get("lacunas_gerais") or []
            self.lbl_lacuna.setText(
                "Ainda não sei: %s" % " ".join(lacunas)
                if lacunas else "")
        quiz = pagina.get("quiz") or {}
        opcoes = quiz.get("opcoes") or []
        self.lbl_quiz.setText(quiz.get("pergunta") or "")
        for indice, btn in enumerate(self.botoes_quiz):
            if indice < len(opcoes):
                btn.setText("%d) %s" % (indice + 1,
                                        opcoes[indice][:90]))
                btn.setVisible(True)
            else:
                btn.setVisible(False)
        self.lbl_resultado_quiz.setText("")

    def _responder_quiz(self, indice):
        try:
            import caderno
            _acertou, texto = caderno.conferir_quiz(
                self._pagina, indice)
        except Exception:
            texto = "Tropecei conferindo o quiz, Carlos."
        self.lbl_resultado_quiz.setText(texto)

    def _estudar(self):
        if self._estudando:
            self.lbl_resultado_quiz.setText(
                "Já tô estudando, Carlos — um instante.")
            return
        self._estudando = True
        self.lbl_resultado_quiz.setText(
            "Sede de sabedoria, Carlos: escolhendo um "
            "assunto e pesquisando...")

        def _rodar():
            try:
                import modo_vivo as _mv
                resultado = _mv.obter_modo_vivo(
                    janela=self.janela_principal
                ).aprender_agora(origem="manual")
                texto = resultado.get("texto", "")
            except Exception:
                texto = ("Tropecei estudando agora, "
                         "Carlos — não guardei nada pela "
                         "metade. Tenta de novo.")
            self.estudo_pronto.emit(texto)

        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_estudar(self, texto):
        self._estudando = False
        self.ao_entrar()
        self.lbl_resultado_quiz.setText(str(texto or ""))
