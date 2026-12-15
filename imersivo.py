# imersivo.py — Ultron v6.8.9
# v6.8.9: conteudo centralizado na tela TODA (esticada
# igual em cima e embaixo; antes o stretch unico empurrava
# avatar/relogio pro topo e o botao pro fundo, e com o
# fullscreen quebrado o bloco ficava so na metade de
# cima). Botao de sair no padrao do projeto: 28 px.
# O fullscreen de verdade (geometria do monitor, flags,
# conferencia) mora no entalho.py.
# Modo imersivo (v6.7.9: tela cheia de verdade -- o entalho
# poe a janela em fullscreen ao entrar nesta tela e restaura
# tamanho/posicao ao sair; Esc tambem sai): tela escura com
# avatar grande, relogio, data,
# clima de Itaguai, tarefas do dia e musica atual.
# Tudo com fallback: sem internet, sem tarefas ou sem player, a tela
# continua funcionando e avisa, sem quebrar.
import subprocess
from datetime import datetime

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt, QTimer

try:
    from ultron import RoboAvatar
except Exception:  # noqa: BLE001
    RoboAvatar = None

try:
    from comandos import _clima_itaguai, _DIAS_SEMANA, _MESES
except Exception:  # noqa: BLE001 - clima proprio abaixo, sem comandos.py
    _clima_itaguai = None
    _DIAS_SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
                    "sexta-feira", "sábado", "domingo"]
    _MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
              "agosto", "setembro", "outubro", "novembro", "dezembro"]

try:
    from tarefas import carregar_tarefas
except Exception:  # noqa: BLE001
    carregar_tarefas = None

try:
    from memoria import carregar_memoria
except Exception:  # noqa: BLE001
    carregar_memoria = None

_EXPRESSOES_VALIDAS = ("normal", "feliz", "pensando", "ouvindo", "dormindo",
    "Repouso", "Ouvindo", "Pensando", "Falando", "Feliz", "Rindo", "Carinho",
    "Descolado", "Surpreso", "Bravo", "Chorando", "Dormindo", "Conseguindo!")


def _rodar(args, timeout=3):
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:  # noqa: BLE001
        return ""


class TelaImersivo(QWidget):
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.setStyleSheet("background-color: #0a0a0c; color: #f4f4f5;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)
        # Centralizado na tela toda (v6.8.9): stretch igual
        # em cima e embaixo do bloco (avatar..botao).
        layout.addStretch(1)

        # --- Avatar grande (aparencia salva, se houver) ---
        expressao = "normal"
        try:
            if carregar_memoria is not None:
                dados = carregar_memoria() or {}
                aparencia = dados.get("aparencia") or {}
                if isinstance(aparencia, dict) and aparencia.get("expressao") in _EXPRESSOES_VALIDAS:
                    expressao = aparencia["expressao"]
        except Exception:  # noqa: BLE001
            expressao = "normal"
        if RoboAvatar is not None:
            self.avatar = RoboAvatar(160, expressao)
            layout.addWidget(self.avatar, alignment=Qt.AlignCenter)
        else:
            self.avatar = None
            layout.addWidget(QLabel("ULTRON"), alignment=Qt.AlignCenter)

        # --- Relogio grande + data ---
        self.lbl_relogio = QLabel("--:--")
        self.lbl_relogio.setAlignment(Qt.AlignCenter)
        self.lbl_relogio.setStyleSheet("font-size: 72px; font-weight: bold; color: #f4f4f5;")
        layout.addWidget(self.lbl_relogio)

        self.lbl_data = QLabel("")
        self.lbl_data.setAlignment(Qt.AlignCenter)
        self.lbl_data.setStyleSheet("font-size: 18px; color: #a1a1aa;")
        layout.addWidget(self.lbl_data)

        # --- Clima de Itaguai ---
        self.lbl_clima = QLabel("Carregando o clima...")
        self.lbl_clima.setAlignment(Qt.AlignCenter)
        self.lbl_clima.setWordWrap(True)
        self.lbl_clima.setStyleSheet("font-size: 16px; color: #a3e635;")
        layout.addWidget(self.lbl_clima)

        # --- Tarefas do dia ---
        self.lbl_tarefas = QLabel("")
        self.lbl_tarefas.setAlignment(Qt.AlignCenter)
        self.lbl_tarefas.setWordWrap(True)
        self.lbl_tarefas.setStyleSheet(
            "font-size: 15px; color: #f4f4f5; background-color: #18191d;"
            "padding: 12px; border-radius: 12px;")
        layout.addWidget(self.lbl_tarefas)

        # --- Musica atual ---
        self.lbl_musica = QLabel("")
        self.lbl_musica.setAlignment(Qt.AlignCenter)
        self.lbl_musica.setWordWrap(True)
        self.lbl_musica.setStyleSheet("font-size: 15px; color: #a1a1aa;")
        layout.addWidget(self.lbl_musica)

        btn_sair = QPushButton("Sair do modo imersivo (Esc)")
        btn_sair.setCursor(Qt.PointingHandCursor)
        btn_sair.setFixedHeight(28)
        btn_sair.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a;"
            "border-radius: 8px; padding: 2px 18px; font-size: 13px;")
        btn_sair.clicked.connect(self.sair_imersivo)
        self.btn_sair = btn_sair
        layout.addWidget(btn_sair, alignment=Qt.AlignCenter)
        layout.addStretch(1)

        self.atualizar_relogio()
        self.atualizar_clima()
        self.atualizar_tarefas()
        self.atualizar_musica()

        # Relogio a cada 1 s; clima a cada 10 min; tarefas/musica a cada 30 s.
        self.timer_relogio = QTimer(self)
        self.timer_relogio.timeout.connect(self.atualizar_relogio)
        self.timer_relogio.start(1000)
        self.timer_clima = QTimer(self)
        self.timer_clima.timeout.connect(self.atualizar_clima)
        self.timer_clima.start(10 * 60 * 1000)
        self.timer_extra = QTimer(self)
        self.timer_extra.timeout.connect(self._atualizar_tarefas_e_musica)
        self.timer_extra.start(30 * 1000)

    def _atualizar_tarefas_e_musica(self):
        self.atualizar_tarefas()
        self.atualizar_musica()

    def atualizar_relogio(self):
        agora = datetime.now()
        self.lbl_relogio.setText(agora.strftime("%H:%M"))
        dia = _DIAS_SEMANA[agora.weekday()]
        self.lbl_data.setText(
            f"{dia}, {agora.day} de {_MESES[agora.month - 1]} de {agora.year}")
        return agora.strftime("%H:%M")

    def atualizar_clima(self):
        if _clima_itaguai is not None:
            try:
                texto = _clima_itaguai()
            except Exception:  # noqa: BLE001
                texto = "Sem internet agora, não consegui ver o clima."
        else:
            texto = "Sem internet agora, não consegui ver o clima."
        self.lbl_clima.setText(texto)
        return texto

    def atualizar_tarefas(self):
        try:
            tarefas = carregar_tarefas() if carregar_tarefas is not None else []
        except Exception:  # noqa: BLE001
            tarefas = []
        pendentes = [t for t in (tarefas or []) if not t.get("feita")]
        if not pendentes:
            texto = "Nenhuma tarefa pendente hoje. 👏"
        else:
            linhas = []
            for t in pendentes[:3]:
                item = t.get("texto", "")
                if t.get("prazo"):
                    item += f"  •  {t['prazo']}"
                linhas.append(f"• {item}")
            texto = "Hoje:\n" + "\n".join(linhas)
            if len(pendentes) > 3:
                texto += f"\n... e mais {len(pendentes) - 3}."
        self.lbl_tarefas.setText(texto)
        return texto

    def atualizar_musica(self):
        # playerctl direto, igual a TelaMusica; sem player, avisa.
        titulo = _rodar(["playerctl", "metadata", "title"])
        if titulo:
            artista = _rodar(["playerctl", "metadata", "artist"])
            status = _rodar(["playerctl", "status"])
            texto = f"♪ {titulo} — {artista}" if artista else f"♪ {titulo}"
            if status:
                texto += f"  ({status})"
        else:
            texto = "Nenhuma música tocando no momento."
        self.lbl_musica.setText(texto)
        return texto

    def sair_imersivo(self):
        pai = self.janela_principal
        if pai is not None and hasattr(pai, "trocar_tela"):
            try:
                pai.trocar_tela(1)
                return
            except Exception:  # noqa: BLE001
                pass
        self.hide()

    def keyPressEvent(self, event):
        # Esc tambem sai do modo imersivo.
        if event.key() == Qt.Key_Escape:
            self.sair_imersivo()
        else:
            super().keyPressEvent(event)
