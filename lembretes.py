# lembretes.py
# Lembretes com data e hora. Um QTimer verifica de tempos em tempos
# e mostra um aviso na tela quando chega a hora. Salva em lembretes.json.
import json
import os
import re
from datetime import datetime, timedelta

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QFrame
from PyQt5.QtCore import Qt, QTimer

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lembretes.json")
_PADRAO_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")


def carregar_lembretes():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def salvar_lembretes(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=4)


def _quando_de_texto(texto):
    # Aceita "dd/mm hh:mm" ou "dd/mm". Sem ano, usa o ano atual.
    texto = texto.strip()
    agora = datetime.now()
    for formato in ("%d/%m %H:%M", "%d/%m"):
        try:
            dt = datetime.strptime(texto, formato)
            dt = dt.replace(year=agora.year)
            if dt < agora:
                dt = dt.replace(year=agora.year + 1) if "%H" not in formato else dt + timedelta(days=1)
            return dt
        except ValueError:
            continue
    return None


class TelaLembretes(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.lembretes = carregar_lembretes()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        titulo = QLabel("Lembretes")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        self.lbl_aviso = QLabel("")
        self.lbl_aviso.setWordWrap(True)
        self.lbl_aviso.setStyleSheet("background-color: #263318; color: #a3e635; padding: 8px 12px; border-radius: 10px;")
        self.lbl_aviso.hide()
        layout.addWidget(self.lbl_aviso)

        linha = QHBoxLayout()
        self.input_texto = QLineEdit()
        self.input_texto.setPlaceholderText("Lembrar de... (ex: ligar para o cliente)")
        self.input_texto.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        linha.addWidget(self.input_texto, stretch=3)
        self.input_quando = QLineEdit()
        self.input_quando.setPlaceholderText("dd/mm hh:mm")
        self.input_quando.setFixedWidth(140)
        self.input_quando.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px;")
        linha.addWidget(self.input_quando)
        btn = QPushButton("Adicionar")
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(self._adicionar_pela_tela)
        linha.addWidget(btn)
        layout.addLayout(linha)

        # Sem rolagem (v5.2): quadro fixo com os 6 primeiros itens e
        # botao "Mostrar mais" para ver o resto, sem perder nenhum dado.
        self._limite_lista = 6
        self.area_lista = QVBoxLayout()
        quadro = QFrame()
        quadro.setStyleSheet("QFrame { background-color: #18191d; border-radius: 12px; border: 1px solid #27272a; }")
        quadro.setLayout(self.area_lista)
        layout.addWidget(quadro)
        self.btn_mais_lista = QPushButton("Mostrar mais")
        self.btn_mais_lista.setCursor(Qt.PointingHandCursor)
        self.btn_mais_lista.setFixedHeight(28)
        self.btn_mais_lista.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px;")
        self.btn_mais_lista.clicked.connect(self._mostrar_mais_lista)
        layout.addWidget(self.btn_mais_lista)
        self._mostrar_lista()

        # Verifica a cada 10 segundos se algum lembrete venceu.
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.verificar_lembretes)
        self.timer.start(10000)

    def _adicionar_pela_tela(self):
        texto = self.input_texto.text().strip()
        quando = _quando_de_texto(self.input_quando.text())
        if not texto or not quando:
            self.input_quando.setPlaceholderText("Use dd/mm hh:mm")
            return
        if _PADRAO_DOCUMENTO.search(texto):
            return
        self.adicionar_lembrete(texto, quando)
        self.input_texto.clear()
        self.input_quando.clear()

    def adicionar_lembrete(self, texto, quando):
        if _PADRAO_DOCUMENTO.search(texto or ""):
            return None
        if isinstance(quando, (int, float)):
            quando = datetime.now() + timedelta(seconds=quando)
        novo_id = max([l.get("id", 0) for l in self.lembretes], default=0) + 1
        item = {"id": novo_id, "texto": texto.strip(), "quando": quando.isoformat(timespec="minutes"),
                "avisado": False, "feito": False}
        self.lembretes.append(item)
        salvar_lembretes(self.lembretes)
        self._mostrar_lista()
        return item

    def adicionar_em_segundos(self, texto, segundos):
        return self.adicionar_lembrete(texto, datetime.now() + timedelta(seconds=segundos))

    def verificar_lembretes(self, agora=None):
        # Devolve a lista dos que venceram agora. Sem som: so aviso visual.
        agora = agora or datetime.now()
        vencidos = []
        mudou = False
        for item in self.lembretes:
            if item.get("avisado") or item.get("feito"):
                continue
            try:
                quando = datetime.fromisoformat(item["quando"])
            except Exception:
                continue
            if agora >= quando:
                item["avisado"] = True
                vencidos.append(item)
                mudou = True
        if mudou:
            salvar_lembretes(self.lembretes)
            self._mostrar_lista()
            texto = "Lembrete: " + "; ".join(v["texto"] for v in vencidos)
            self.lbl_aviso.setText(texto)
            self.lbl_aviso.show()
            if self.janela_principal and hasattr(self.janela_principal, "enviar_resposta_sistema"):
                self.janela_principal.enviar_resposta_sistema(texto)
        return vencidos

    def apagar_lembrete(self, lembrete_id):
        self.lembretes = [l for l in self.lembretes if l["id"] != lembrete_id]
        salvar_lembretes(self.lembretes)
        self._mostrar_lista()

    def _total_lista(self):
        return len(self.lembretes)

    def _mostrar_mais_lista(self):
        # Mostra mais 6 itens sem rolagem; quando acaba, volta ao inicio.
        self._limite_lista += 6
        if self._limite_lista >= self._total_lista():
            self._limite_lista = 6
        self._mostrar_lista()

    def _atualizar_btn_mais(self, total):
        if total <= 6:
            self.btn_mais_lista.hide()
        else:
            self.btn_mais_lista.show()
            resto = total - self._limite_lista
            self.btn_mais_lista.setText(
                "Mostrar mais (%d restantes)" % resto if resto > 0 else "Voltar ao inicio")

    def _mostrar_lista(self):
        while self.area_lista.count():
            item = self.area_lista.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        if not self.lembretes:
            self.area_lista.addWidget(QLabel("Nenhum lembrete."))
        self._atualizar_btn_mais(len(self.lembretes))
        for item in sorted(self.lembretes, key=lambda x: x["quando"])[:self._limite_lista]:
            linha = QHBoxLayout()
            marca = "🔔 " if item.get("avisado") else ""
            lbl = QLabel(f"{marca}{item['texto']}  •  {item['quando'].replace('T', ' ')}")
            lbl.setWordWrap(True)
            linha.addWidget(lbl, stretch=1)
            b = QPushButton("Apagar")
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _, i=item["id"]: self.apagar_lembrete(i))
            linha.addWidget(b)
            caixa = QWidget()
            caixa.setLayout(linha)
            self.area_lista.addWidget(caixa)
        self.area_lista.addStretch()
