# agente_pessoal_tela.py — Ultron v7.6.5
# Aba "Agente" em Configuracoes (v7.6.5): agente
# pessoal com confirmacao — permissao por area com
# interruptor (e-mail, calendario, WhatsApp, globo/
# cameras publicas), estado honesto de cada acesso
# (configurado ou nao, sem fingir) e auto-resposta
# do WhatsApp (padrao desligado, so regra ensinada
# e aprovada pelo Senhor). Ideia surrupiada com
# credito de reel do @wilmacedo.ai — ver
# skills-exemplo/agente-pessoal/SKILL.md.
# Regras: PyQt5, sem rolagem (so Conversa), sem
# QComboBox, botoes de 28 px, tema escuro.
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton,
)
from PyQt5.QtCore import Qt

try:
    import agente_pessoal as _agente
except Exception:  # pragma: no cover
    _agente = None

_ESTILO_LIGADO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")
_ESTILO_DESLIGADO = (
    "background-color: #18191d; color: #a1a1aa; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 11px; padding: 2px 6px;")


class TelaAgenteTab(QWidget):
    """Configurações > Agente (pessoal, com
    confirmação).

    Uso: TelaAgenteTab(janela_principal). Cada área
    tem interruptor Ligado/Desligado e o estado
    honesto do acesso. Desligado bloqueia a área na
    hora; pra fora, só com o sim do Senhor.
    """

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        self.setStyleSheet(
            "background-color: #121316; "
            "color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(4)

        titulo = QLabel(
            "Agente pessoal — só o que é seu, Senhor")
        titulo.setStyleSheet(
            "font-size: 13px; font-weight: bold;")
        layout.addWidget(titulo)
        sub = QLabel(
            "Resolvo por voz e conversa e confirmo "
            "antes de agir pra fora. Resumo: 'resumo "
            "do dia'. WhatsApp: contato e texto "
            "exato, 'posso mandar?'. Câmeras só "
            "públicas e legais. Ideia surrupiada com "
            "crédito do @wilmacedo.ai.")
        sub.setWordWrap(True)
        sub.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(sub)

        self.linhas = {}
        if _agente is not None:
            for item in _agente.listar_areas():
                layout.addLayout(self._linha(item))
        self.lbl_auto = QLabel("")
        self.lbl_auto.setWordWrap(True)
        self.lbl_auto.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(self.lbl_auto)
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        layout.addWidget(self.lbl_status)
        layout.addStretch()
        self._pintar_auto()

    def _linha(self, item):
        linha = QHBoxLayout()
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)
        texto = QLabel()
        texto.setWordWrap(True)
        texto.setStyleSheet("font-size: 11px;")
        linha.addWidget(texto, stretch=1)
        btn = QPushButton()
        btn.setFixedHeight(28)
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(
            lambda _, area=item["id"]:
            self._alternar(area))
        linha.addWidget(btn)
        self.linhas[item["id"]] = {
            "texto": texto, "interruptor": btn}
        self._pintar(item)
        return linha

    def _pintar(self, item):
        partes = self.linhas.get(item["id"])
        if not partes:
            return
        partes["texto"].setText(
            "%s — %s · %s"
            % (item["nome"], item["serve"],
               item["detalhe"]))
        btn = partes["interruptor"]
        if item["ligado"]:
            btn.setText("Ligado")
            btn.setStyleSheet(_ESTILO_LIGADO)
        else:
            btn.setText("Desligado")
            btn.setStyleSheet(_ESTILO_DESLIGADO)

    def _pintar_auto(self):
        texto = ("Auto-resposta do WhatsApp: "
                 "DESLIGADA (padrão seguro). Só liga "
                 "com regra ensinada e aprovada por "
                 "você na Conversa.")
        try:
            import whatsapp_ultron as _wa
            estado = _wa.carregar_estado()
            if estado.get("resposta_automatica"):
                texto = ("Auto-resposta do WhatsApp: "
                         "regra aprovada por você "
                         "guardada (sem conexão real "
                         "ainda, não responde "
                         "ninguém).")
        except Exception:
            pass
        self.lbl_auto.setText(texto)

    def atualizar(self):
        if _agente is None:
            return
        for item in _agente.listar_areas():
            self._pintar(item)
        self._pintar_auto()

    def ao_entrar(self):
        # Estado fresco ao abrir a aba.
        self.atualizar()

    def _registrar_diario(self, texto):
        janela = self.janela_principal
        registrar = getattr(
            janela, "_registrar_diario_tema", None)
        if callable(registrar):
            try:
                registrar(
                    "agente_pessoal", texto[:200],
                    motivo="tela Configuracoes > Agente")
            except Exception:
                pass

    def _alternar(self, area):
        if _agente is None:
            return
        ligado = _agente.area_ligada(area)
        ok, texto = _agente.definir_area(
            area, not ligado)
        self.lbl_status.setText(texto)
        if ok:
            self._registrar_diario(texto)
        self.atualizar()
