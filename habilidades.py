# habilidades.py — Ultron v7.2.4
# v7.2.4 (desenho do Carlos: skill e habilidades JUNTAS):
# sub-aba "Skills aprendidas" aqui dentro (skills_tela.py +
# skills_importador.py) — importar zip/GitHub com previa e
# sim, script em quarentena, ligar/desligar/remover. Sem
# tela separada, sem item novo de menu.
# Tela Habilidades (v5.3, aba nas Configuracoes na v5.5): grade 3x7
# com tudo que o Ultron ja faz de verdade. Cada cartao tem o nome, um
# exemplo de comando clicavel (que executa no chat) e o selo "Ativa".
# So entram habilidades que existem em comandos.py (ou no multi-pedido
# do entalho.py) — nada inventado. Sem rolagem, botoes de 28 px.
# Na v5.5, uma fileira de cartoes de Dispositivos no topo: Som (saida),
# Audio (microfone/entrada) e Webcam. O estado e lido NA HORA, de
# verdade (pactl / /dev/video0), nunca fixo, e atualizado a cada
# clique. Sem pactl, mostra "pactl não encontrado" em vez de quebrar.
# A webcam tenta via modulo uvcvideo (modprobe); se pedir permissao
# de administrador, avisa claro e nao finge que funcionou.
# Na v6.6 a secao reflete a mesma configuracao da tela Protecao
# com rosto: pasta das gravacoes (com Escolher pasta), estado do
# envio pro Drive e o modo do agendamento (continua ou vigia).
# Na v6.5 a sub-aba Dispositivos ganhou a gravacao da webcam
# (webcam_gravacao.py): botoes Gravar/Parar com indicador e tempo,
# agendamento unico ou recorrente (dias Seg-Dom, atalhos Todo dia e
# Dias uteis, QTimeEdit de inicio/termino) e lista de agendamentos
# com cancelar. So video, arquivos de 1h na pasta Videos, e so
# dispara com o Ultron aberto — avisado na propria tela.
# Na v5.8 a Configuracao voltou para dentro do painel (840x540, ~605
# px de largura util e ~486 px de altura util) e os 21 cartoes +
# Dispositivos nao cabiam numa pagina so (~620 px). Em vez de
# rolagem, a aba ganhou 3 sub-abas internas: Dispositivos |
# Habilidades 1 (11) | Habilidades 2 (10).
import os
import re
import shutil
import subprocess
from datetime import datetime, timedelta

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QFrame, QStackedWidget, QTimeEdit,
    QAbstractSpinBox, QFileDialog
)
from PyQt5.QtCore import Qt, QTime, QTimer, pyqtSignal

try:
    import webcam_gravacao
except Exception:
    webcam_gravacao = None
try:
    from skills_tela import SecaoSkillsAprendidas
except Exception:
    SecaoSkillsAprendidas = None


# (nome, exemplo de comando que funciona de verdade no chat)
HABILIDADES = [
    ("Horas", "Que horas são"),
    ("Data de hoje", "Que dia é hoje"),
    ("Natal", "Quantos dias faltam pro Natal"),
    ("Cara ou coroa", "Cara ou coroa"),
    ("Piada", "Me conta uma piada"),
    ("Gerar senha", "Gera senha de 20"),
    ("Porcentagem", "Quanto é 10% de 200"),
    ("Clima em Itaguaí", "Como está o tempo?"),
    ("Dólar", "Quanto está o dólar"),
    # Timer DESATIVADO na v6.3 (o código ficou em oculto/timers.py):
    # a habilidade saiu da lista — clicar nela só diria que está
    # desativada, então nem aparece mais aqui.
    ("Lembrete rápido", "Me lembra em 5 minutos de ligar"),
    ("Lembrete às 15h", "Me lembra de ligar às 15h"),
    ("Mostrar lembretes", "Mostra meus lembretes"),
    ("Tocar música", "Toca Spotify"),
    ("Verificar PC", "Como está meu PC?"),
    ("Desfazer organização", "Desfaz a organização"),
    ("Abrir app", "Abre a calculadora"),
    ("Abrir YouTube", "Abre o YouTube"),
    ("Desligar PC", "Desliga o PC em 30 minutos"),
    ("Organizar área de trabalho", "Organiza a área de trabalho"),
    ("Multi-pedido", "Toca Spotify e verifica meu PC"),
    ("Gravar webcam", "Grava minha webcam"),
    ("Parar gravação", "Para de gravar"),
    ("Modo vigia", "Liga o modo vigia"),
]

DISPOSITIVO_VIDEO = "/dev/video0"
_TEMPO_COMANDO_S = 4

ESTILO_CARTAO = "QFrame { background-color: #18191d; border: 1px solid #27272a; border-radius: 10px; }"
ESTILO_BOTAO_EXEMPLO = (
    "background-color: #27272a; color: #f4f4f5; border-radius: 6px;"
    " font-size: 10px; padding: 2px 4px; text-align: left;"
)
ESTILO_BOTAO_DISPOSITIVO = (
    "background-color: #27272a; color: #f4f4f5; border-radius: 6px; font-size: 11px;"
)


def _rodar(args):
    # Roda um comando curto e devolve (codigo, saida, erro).
    # codigo None = nao rodou (comando ausente, tempo esgotado, erro).
    try:
        proc = subprocess.run(
            args, capture_output=True, text=True, timeout=_TEMPO_COMANDO_S)
        return proc.returncode, proc.stdout or "", proc.stderr or ""
    except FileNotFoundError:
        return None, "", "comando não encontrado"
    except subprocess.TimeoutExpired:
        return None, "", "tempo esgotado"
    except Exception as exc:
        return None, "", str(exc)


def _tem_pactl():
    return shutil.which("pactl") is not None


def ler_estado_som():
    # Saida: mudo ou nao + volume atual. {"ok": False, "erro": ...}
    # quando nao da para ler (ex: sem pactl).
    if not _tem_pactl():
        return {"ok": False, "erro": "pactl não encontrado"}
    rc, out, err = _rodar(["pactl", "get-sink-mute", "@DEFAULT_SINK@"])
    if rc != 0:
        return {"ok": False, "erro": (err or out).strip() or "não consegui ler o som"}
    mudo = "yes" in (out or "").lower()
    volume = None
    rc2, out2, _ = _rodar(["pactl", "get-sink-volume", "@DEFAULT_SINK@"])
    if rc2 == 0:
        achado = re.search(r"(\d+)%", out2 or "")
        if achado:
            volume = int(achado.group(1))
    return {"ok": True, "mudo": mudo, "volume": volume}


def ler_estado_microfone():
    # Entrada: microfone mudo ou nao.
    if not _tem_pactl():
        return {"ok": False, "erro": "pactl não encontrado"}
    rc, out, err = _rodar(["pactl", "get-source-mute", "@DEFAULT_SOURCE@"])
    if rc != 0:
        return {"ok": False, "erro": (err or out).strip() or "não consegui ler o microfone"}
    return {"ok": True, "mudo": "yes" in (out or "").lower()}


def ler_estado_webcam():
    # Presente = o dispositivo /dev/video0 existe agora.
    return {"ok": True, "presente": os.path.exists(DISPOSITIVO_VIDEO)}


def alternar_som():
    # Liga/desliga o som de saida. Devolve (True, "") ou (False, motivo).
    if not _tem_pactl():
        return False, "pactl não encontrado"
    rc, out, err = _rodar(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "toggle"])
    if rc != 0:
        return False, (err or out).strip() or "não consegui mudar o som"
    return True, ""


def alternar_microfone():
    # Liga/desliga o microfone.
    if not _tem_pactl():
        return False, "pactl não encontrado"
    rc, out, err = _rodar(["pactl", "set-source-mute", "@DEFAULT_SOURCE@", "toggle"])
    if rc != 0:
        return False, (err or out).strip() or "não consegui mudar o microfone"
    return True, ""


def alternar_webcam(ligar):
    # Liga (modprobe uvcvideo) ou desliga (modprobe -r uvcvideo) a
    # webcam. Precisa de permissao de administrador; sem ela, avisa
    # claro e NAO finge que funcionou. Confere o estado real depois.
    if shutil.which("modprobe") is None:
        return False, "modprobe não encontrado"
    args = ["modprobe", "uvcvideo"] if ligar else ["modprobe", "-r", "uvcvideo"]
    rc, out, err = _rodar(args)
    if rc != 0:
        detalhe = (err or out).strip()
        if "permi" in detalhe.lower():
            return False, ("Precisa de senha de administrador — rode no terminal: "
                           "sudo " + " ".join(args))
        return False, detalhe or "não consegui mudar a câmera"
    presente = os.path.exists(DISPOSITIVO_VIDEO)
    if ligar and not presente:
        return False, "O módulo carregou, mas a câmera não apareceu em /dev/video0."
    if not ligar and presente:
        return False, "A câmera continua presente — o módulo pode estar em uso."
    return True, ""


class TelaHabilidades(QWidget):
    # Avisos do gravador/agendador chegam de outra thread: o sinal
    # traz para a thread da tela antes de mexer em qualquer widget.
    evento_webcam = pyqtSignal(object)

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.gravador = None
        self.agendador = None
        self._dias_marcados = set()
        self._modo_agendamento = "continua"   # ou "vigia" (v6.6)
        self._assinatura_agendamentos = None
        if webcam_gravacao is not None:
            try:
                self.gravador = webcam_gravacao.obter_gravador()
                self.agendador = webcam_gravacao.obter_agendador()
                self.gravador.adicionar_ouvinte(
                    lambda ev: self.evento_webcam.emit(ev))
                self.agendador.adicionar_ouvinte(
                    lambda ev: self.evento_webcam.emit(ev))
            except Exception:
                self.gravador = None
                self.agendador = None
        self.evento_webcam.connect(self._ao_evento_webcam)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(8)

        linha_titulo = QHBoxLayout()
        titulo = QLabel("Habilidades")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        linha_titulo.addWidget(titulo)
        dica = QLabel("Toque num exemplo para executar no chat. Desligar e organizar pedem \"sim\" antes.")
        dica.setStyleSheet("color: #71717a; font-size: 11px;")
        linha_titulo.addWidget(dica)
        linha_titulo.addStretch()
        layout.addLayout(linha_titulo)

        # ----- Sub-abas internas (v5.8): Dispositivos | Habilidades 1 | Habilidades 2 -----
        # Sem elas, Dispositivos + 21 cartoes somavam ~620 px de altura
        # e nao cabiam nos ~486 px uteis da tela de Configuracoes
        # dentro do painel. Cada sub-aba cabe sozinha, sem rolagem.
        linha_subabas = QHBoxLayout()
        linha_subabas.setSpacing(6)
        self.botoes_subaba = {}
        self.subaba_atual = 0
        for rotulo_sub, indice_sub in [
            ("Dispositivos", 0),
            ("Habilidades 1", 1),
            ("Habilidades 2", 2),
            ("Skills aprendidas", 3),
        ]:
            b = QPushButton(rotulo_sub)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(
                lambda _, i=indice_sub: self.trocar_subaba(i))
            linha_subabas.addWidget(b)
            self.botoes_subaba[indice_sub] = b
        linha_subabas.addStretch()
        layout.addLayout(linha_subabas)

        self.paginas_habilidades = QStackedWidget()
        layout.addWidget(self.paginas_habilidades, stretch=1)

        # ----- Sub-aba 0: Dispositivos (estado real, lido na hora) -----
        pagina_disp = QWidget()
        lay_disp = QVBoxLayout(pagina_disp)
        lay_disp.setContentsMargins(0, 0, 0, 0)
        lay_disp.setSpacing(8)
        lbl_disp = QLabel("Dispositivos")
        lbl_disp.setStyleSheet(f"font-size: {self.tamanho_atual + 1}px; font-weight: bold;")
        lay_disp.addWidget(lbl_disp)

        grade_disp = QGridLayout()
        grade_disp.setSpacing(6)
        self._dispositivos = {}
        for col, (chave, titulo_cartao) in enumerate([
            ("som", "Som (saída)"),
            ("microfone", "Áudio (microfone)"),
            ("webcam", "Webcam"),
        ]):
            cartao, lbl_status, btn = self._criar_cartao_dispositivo(titulo_cartao)
            if chave == "som":
                btn.clicked.connect(self._alternar_som)
            elif chave == "microfone":
                btn.clicked.connect(self._alternar_microfone)
            else:
                btn.clicked.connect(self._alternar_webcam)
            self._dispositivos[chave] = {"status": lbl_status, "botao": btn}
            grade_disp.addWidget(cartao, 0, col)
        lay_disp.addLayout(grade_disp)
        lay_disp.addWidget(self._criar_secao_gravacao())
        lay_disp.addStretch()
        self.paginas_habilidades.addWidget(pagina_disp)

        # ----- Sub-abas 1 e 2: grade de habilidades (igual a v5.3) -----
        # 12 cartoes na primeira (4 linhas) e 11 na segunda (4 linhas):
        # cada pagina tem ~330 px e cabe nos ~486 px uteis.
        for indice_pagina, (titulo_hab, lista_hab) in enumerate([
            ("O que o Ultron já faz", HABILIDADES[:12]),
            ("O que o Ultron já faz (continuação)", HABILIDADES[12:]),
        ]):
            pagina = QWidget()
            lay_pag = QVBoxLayout(pagina)
            lay_pag.setContentsMargins(0, 0, 0, 0)
            lay_pag.setSpacing(8)
            lbl_hab = QLabel(titulo_hab)
            lbl_hab.setStyleSheet(f"font-size: {self.tamanho_atual + 1}px; font-weight: bold;")
            lay_pag.addWidget(lbl_hab)
            grade = QGridLayout()
            grade.setSpacing(6)
            for i, (nome, exemplo) in enumerate(lista_hab):
                grade.addWidget(
                    self._criar_cartao_habilidade(nome, exemplo),
                    i // 3, i % 3)
            lay_pag.addLayout(grade)
            lay_pag.addStretch()
            self.paginas_habilidades.addWidget(pagina)

        # ----- Sub-aba 3: Skills aprendidas (v7.2.4) -----
        # Junto das habilidades, como o Carlos pediu: importar
        # (zip/GitHub, previa + sim), ligar/desligar/remover.
        if SecaoSkillsAprendidas is not None:
            try:
                self.secao_skills = SecaoSkillsAprendidas(
                    self, self.tamanho_atual)
            except Exception:
                self.secao_skills = None
        else:
            self.secao_skills = None
        if self.secao_skills is None:
            pagina_skills = QWidget()
            lay_skills = QVBoxLayout(pagina_skills)
            lbl_skills = QLabel(
                "Skills aprendidas não carregou nesta "
                "instalação (skills_tela.py).")
            lbl_skills.setAlignment(Qt.AlignCenter)
            lbl_skills.setStyleSheet("color: #71717a; font-size: 13px;")
            lay_skills.addWidget(lbl_skills)
            lay_skills.addStretch()
            self.secao_skills = pagina_skills
        self.paginas_habilidades.addWidget(self.secao_skills)

        self.paginas_habilidades.setCurrentIndex(0)
        self._atualizar_botoes_subaba()

        self._atualizar_dispositivos()
        self._atualizar_gravacao()
        self._atualizar_agendamentos()
        if self.agendador is not None and self.agendador.avisos_ao_abrir:
            self.lbl_gravacao_msg.setText(
                self.agendador.avisos_ao_abrir[0])
        # Tempo decorrido + estado, sem travar: so atualiza texto.
        self._timer_gravacao = QTimer(self)
        self._timer_gravacao.timeout.connect(self._atualizar_gravacao)
        self._timer_gravacao.start(500)

    def abrir_skills(self):
        # Chat "quais skills voce tem" cai direto na secao
        # Skills aprendidas, dentro de Habilidades (v7.2.4).
        self.trocar_subaba(3)
        try:
            if hasattr(self.secao_skills, "atualizar"):
                self.secao_skills.atualizar()
        except Exception:
            pass

    def trocar_subaba(self, indice):
        self.subaba_atual = indice
        self.paginas_habilidades.setCurrentIndex(indice)
        self._atualizar_botoes_subaba()

    def _atualizar_botoes_subaba(self):
        for indice, b in getattr(self, "botoes_subaba", {}).items():
            if indice == getattr(self, "subaba_atual", 0):
                b.setStyleSheet(
                    "background-color: #263318; color: #a3e635; border: 1px solid #365314; "
                    "border-radius: 6px; font-weight: bold; font-size: 12px;"
                )
            else:
                b.setStyleSheet(
                    "background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
                    "border-radius: 6px; font-size: 12px;"
                )

    def _criar_cartao_habilidade(self, nome, exemplo):
        cartao = QFrame()
        cartao.setStyleSheet(ESTILO_CARTAO)
        lay_cartao = QVBoxLayout(cartao)
        lay_cartao.setContentsMargins(6, 5, 6, 5)
        lay_cartao.setSpacing(2)
        linha_nome = QHBoxLayout()
        linha_nome.setSpacing(4)
        lbl_nome = QLabel(nome)
        lbl_nome.setStyleSheet("font-weight: bold; font-size: 12px; border: none;")
        linha_nome.addWidget(lbl_nome)
        linha_nome.addStretch()
        lbl_ativa = QLabel("● Ativa")
        lbl_ativa.setStyleSheet("color: #a3e635; font-size: 10px; border: none;")
        linha_nome.addWidget(lbl_ativa)
        lay_cartao.addLayout(linha_nome)
        btn = QPushButton(exemplo)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedHeight(28)
        btn.setStyleSheet(ESTILO_BOTAO_EXEMPLO)
        btn.clicked.connect(lambda _, c=exemplo: self._executar(c))
        lay_cartao.addWidget(btn)
        return cartao

    def showEvent(self, event):
        # A aba pode ficar aberta um tempo: relê o estado real toda
        # vez que ela aparece, para nunca mostrar valor velho.
        super().showEvent(event)
        try:
            self._atualizar_dispositivos()
        except Exception:
            pass
        try:
            if getattr(self, "secao_skills", None) is not None \
                    and hasattr(self.secao_skills, "atualizar"):
                self.secao_skills.atualizar()
        except Exception:
            pass

    def _criar_cartao_dispositivo(self, titulo_cartao):
        cartao = QFrame()
        cartao.setStyleSheet(ESTILO_CARTAO)
        lay = QVBoxLayout(cartao)
        lay.setContentsMargins(6, 5, 6, 5)
        lay.setSpacing(2)
        lbl_nome = QLabel(titulo_cartao)
        lbl_nome.setStyleSheet("font-weight: bold; font-size: 12px; border: none;")
        lay.addWidget(lbl_nome)
        lbl_status = QLabel("Lendo…")
        lbl_status.setWordWrap(True)
        lbl_status.setStyleSheet("color: #a1a1aa; font-size: 11px; border: none;")
        lay.addWidget(lbl_status)
        btn = QPushButton("…")
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedHeight(28)
        btn.setStyleSheet(ESTILO_BOTAO_DISPOSITIVO)
        lay.addWidget(btn)
        return cartao, lbl_status, btn

    def _atualizar_dispositivos(self):
        # --- Som (saída) ---
        info = self._dispositivos["som"]
        estado = ler_estado_som()
        if not estado.get("ok"):
            info["status"].setText(estado.get("erro", "não consegui ler o som"))
            info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")
            info["botao"].setText("Sem pactl")
            info["botao"].setEnabled(False)
        else:
            vol = estado.get("volume")
            texto_vol = f" · {vol}%" if vol is not None else ""
            if estado["mudo"]:
                info["status"].setText(f"Mudo{texto_vol}")
                info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")
                info["botao"].setText("Ligar som")
            else:
                info["status"].setText(f"Com som{texto_vol}")
                info["status"].setStyleSheet("color: #a3e635; font-size: 11px; border: none;")
                info["botao"].setText("Desligar som")
            info["botao"].setEnabled(True)

        # --- Áudio (microfone) ---
        info = self._dispositivos["microfone"]
        estado = ler_estado_microfone()
        if not estado.get("ok"):
            info["status"].setText(estado.get("erro", "não consegui ler o microfone"))
            info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")
            info["botao"].setText("Sem pactl")
            info["botao"].setEnabled(False)
        else:
            if estado["mudo"]:
                info["status"].setText("Microfone mudo")
                info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")
                info["botao"].setText("Ligar microfone")
            else:
                info["status"].setText("Microfone ativo")
                info["status"].setStyleSheet("color: #a3e635; font-size: 11px; border: none;")
                info["botao"].setText("Desligar microfone")
            info["botao"].setEnabled(True)

        # --- Webcam ---
        info = self._dispositivos["webcam"]
        estado = ler_estado_webcam()
        if estado.get("presente"):
            info["status"].setText("Câmera presente")
            info["status"].setStyleSheet("color: #a3e635; font-size: 11px; border: none;")
            info["botao"].setText("Desligar câmera")
        else:
            info["status"].setText("Câmera não encontrada")
            info["status"].setStyleSheet("color: #a1a1aa; font-size: 11px; border: none;")
            info["botao"].setText("Ligar câmera")
        info["botao"].setEnabled(True)

    def _alternar_som(self):
        ok, msg = alternar_som()
        self._atualizar_dispositivos()
        if not ok:
            info = self._dispositivos["som"]
            info["status"].setText(msg)
            info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")

    def _alternar_microfone(self):
        ok, msg = alternar_microfone()
        self._atualizar_dispositivos()
        if not ok:
            info = self._dispositivos["microfone"]
            info["status"].setText(msg)
            info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")

    def _alternar_webcam(self):
        info = self._dispositivos["webcam"]
        if self.gravador is not None and self.gravador.ocupado:
            self.lbl_gravacao_msg.setText(
                "Pare a gravação antes de ligar/desligar a câmera.")
            return
        ligar = not ler_estado_webcam().get("presente", False)
        ok, msg = alternar_webcam(ligar)
        self._atualizar_dispositivos()
        if not ok:
            info["status"].setText(msg)
            info["status"].setStyleSheet("color: #f87171; font-size: 11px; border: none;")

    # ---------- Gravacao da webcam (v6.5) ----------
    def _botao_pequeno(self, texto):
        b = QPushButton(texto)
        b.setCursor(Qt.PointingHandCursor)
        b.setFixedHeight(28)
        b.setStyleSheet(ESTILO_BOTAO_DISPOSITIVO)
        return b

    def _criar_secao_gravacao(self):
        secao = QFrame()
        secao.setStyleSheet(ESTILO_CARTAO)
        lay = QVBoxLayout(secao)
        lay.setContentsMargins(8, 6, 8, 6)
        lay.setSpacing(4)

        # Linha 1: titulo + indicador/tempo + Gravar/Parar
        linha = QHBoxLayout()
        linha.setSpacing(6)
        lbl_titulo = QLabel("Gravação da webcam (só vídeo, sem áudio)")
        lbl_titulo.setStyleSheet(
            "font-weight: bold; font-size: 12px; border: none;")
        linha.addWidget(lbl_titulo)
        self.lbl_gravacao_estado = QLabel("○ Parado")
        self.lbl_gravacao_estado.setStyleSheet(
            "color: #a1a1aa; font-size: 11px; border: none;")
        linha.addWidget(self.lbl_gravacao_estado)
        linha.addStretch()
        self.btn_gravar = self._botao_pequeno("Gravar")
        self.btn_gravar.clicked.connect(self._gravar_webcam)
        linha.addWidget(self.btn_gravar)
        self.btn_parar_gravacao = self._botao_pequeno("Parar")
        self.btn_parar_gravacao.clicked.connect(self._parar_webcam)
        linha.addWidget(self.btn_parar_gravacao)
        lay.addLayout(linha)

        self.lbl_gravacao_msg = QLabel(
            "Arquivos de 1h na pasta Vídeos (640x480, "
            "~0,1–0,6 GB/hora).")
        self.lbl_gravacao_msg.setWordWrap(True)
        self.lbl_gravacao_msg.setStyleSheet(
            "color: #a1a1aa; font-size: 11px; border: none;")
        lay.addWidget(self.lbl_gravacao_msg)

        # Linha 2: agendamento — inicio, termino, Agendar
        linha_ag = QHBoxLayout()
        linha_ag.setSpacing(6)
        lbl_ag = QLabel("Agendar:")
        lbl_ag.setStyleSheet(
            "font-weight: bold; font-size: 12px; border: none;")
        linha_ag.addWidget(lbl_ag)
        agora = datetime.now()
        proxima_hora = (agora + timedelta(hours=1)).replace(
            minute=0, second=0, microsecond=0)
        estilo_hora = (
            "background-color: #27272a; color: #f4f4f5; "
            "border: 1px solid #3f3f46; border-radius: 6px; "
            "font-size: 12px; padding: 2px 6px;")
        self.hora_inicio = QTimeEdit()
        self.hora_inicio.setDisplayFormat("HH:mm")
        self.hora_inicio.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.hora_inicio.setFixedHeight(28)
        self.hora_inicio.setFixedWidth(72)
        self.hora_inicio.setStyleSheet(estilo_hora)
        self.hora_inicio.setTime(QTime(proxima_hora.hour, 0))
        linha_ag.addWidget(self.hora_inicio)
        lbl_ate = QLabel("às")
        lbl_ate.setStyleSheet("color: #a1a1aa; font-size: 11px; "
                              "border: none;")
        linha_ag.addWidget(lbl_ate)
        self.hora_fim = QTimeEdit()
        self.hora_fim.setDisplayFormat("HH:mm")
        self.hora_fim.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.hora_fim.setFixedHeight(28)
        self.hora_fim.setFixedWidth(72)
        self.hora_fim.setStyleSheet(estilo_hora)
        fim_padrao = proxima_hora + timedelta(hours=1)
        self.hora_fim.setTime(QTime(fim_padrao.hour, 0))
        linha_ag.addWidget(self.hora_fim)
        self.btn_agendar = self._botao_pequeno("Agendar")
        self.btn_agendar.clicked.connect(self._agendar_webcam)
        linha_ag.addWidget(self.btn_agendar)
        self.btn_modo_agendamento = self._botao_pequeno(
            "Modo: Contínua")
        self.btn_modo_agendamento.clicked.connect(
            self._alternar_modo_agendamento)
        linha_ag.addWidget(self.btn_modo_agendamento)
        self.btn_escolher_pasta = self._botao_pequeno(
            "Escolher pasta")
        self.btn_escolher_pasta.clicked.connect(self._escolher_pasta)
        linha_ag.addWidget(self.btn_escolher_pasta)
        linha_ag.addStretch()
        lay.addLayout(linha_ag)

        # Linha 3: dias da semana (liga/desliga) + atalhos
        linha_dias = QHBoxLayout()
        linha_dias.setSpacing(4)
        self.botoes_dia = {}
        for dia, nome in enumerate(
                ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]):
            b = self._botao_pequeno(nome)
            b.clicked.connect(lambda _, d=dia: self._alternar_dia(d))
            linha_dias.addWidget(b)
            self.botoes_dia[dia] = b
        btn_todo_dia = self._botao_pequeno("Todo dia")
        btn_todo_dia.clicked.connect(
            lambda: self._marcar_dias(set(range(7))))
        linha_dias.addWidget(btn_todo_dia)
        btn_dias_uteis = self._botao_pequeno("Dias úteis")
        btn_dias_uteis.clicked.connect(
            lambda: self._marcar_dias(set(range(5))))
        linha_dias.addWidget(btn_dias_uteis)
        linha_dias.addStretch()
        lay.addLayout(linha_dias)
        self._atualizar_botoes_dia()

        lbl_nota = QLabel(
            "Sem dia = uma vez (hoje/amanhã). Com dias = toda "
            "semana. Só com o Ultron aberto. Modo Vigia grava só "
            "quando tem movimento.")
        lbl_nota.setWordWrap(True)
        lbl_nota.setStyleSheet(
            "color: #71717a; font-size: 11px; border: none;")
        lay.addWidget(lbl_nota)
        # Mesma pasta/Drive da tela Protecao com rosto (v6.6).
        self.lbl_pasta_drive = QLabel("Pasta: … · Nuvem: …")
        self.lbl_pasta_drive.setWordWrap(True)
        self.lbl_pasta_drive.setStyleSheet(
            "color: #71717a; font-size: 11px; border: none;")
        lay.addWidget(self.lbl_pasta_drive)

        # Lista de agendamentos (max. 3 linhas, sem rolagem)
        self.caixa_agendamentos = QWidget()
        self.lay_agendamentos = QVBoxLayout(self.caixa_agendamentos)
        self.lay_agendamentos.setContentsMargins(0, 0, 0, 0)
        self.lay_agendamentos.setSpacing(4)
        lay.addWidget(self.caixa_agendamentos)
        return secao

    def _alternar_dia(self, dia):
        if dia in self._dias_marcados:
            self._dias_marcados.discard(dia)
        else:
            self._dias_marcados.add(dia)
        self._atualizar_botoes_dia()

    def _marcar_dias(self, dias):
        self._dias_marcados = set(dias)
        self._atualizar_botoes_dia()

    def _atualizar_botoes_dia(self):
        for dia, b in getattr(self, "botoes_dia", {}).items():
            if dia in self._dias_marcados:
                b.setStyleSheet(
                    "background-color: #263318; color: #a3e635; "
                    "border: 1px solid #365314; border-radius: 6px; "
                    "font-weight: bold; font-size: 11px;")
            else:
                b.setStyleSheet(ESTILO_BOTAO_DISPOSITIVO)

    def _gravar_webcam(self):
        if self.gravador is None:
            self.lbl_gravacao_msg.setText(
                "Gravador indisponível (webcam_gravacao.py não "
                "carregou).")
            return
        _ok, mensagem = self.gravador.iniciar(rotulo="botão")
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_gravacao()

    def _parar_webcam(self):
        if self.gravador is None:
            return
        _ok, mensagem = self.gravador.parar()
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_gravacao()

    def _agendar_webcam(self):
        if self.agendador is None:
            self.lbl_gravacao_msg.setText(
                "Agendador indisponível (webcam_gravacao.py não "
                "carregou).")
            return
        _ok, mensagem, _ag = self.agendador.adicionar(
            sorted(self._dias_marcados),
            self.hora_inicio.time().toString("HH:mm"),
            self.hora_fim.time().toString("HH:mm"),
            origem="tela", modo=self._modo_agendamento)
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_agendamentos(forcar=True)

    def _alternar_modo_agendamento(self):
        self._modo_agendamento = (
            "vigia" if self._modo_agendamento == "continua"
            else "continua")
        self.btn_modo_agendamento.setText(
            "Modo: Vigia" if self._modo_agendamento == "vigia"
            else "Modo: Contínua")

    def _escolher_pasta(self):
        if webcam_gravacao is None:
            return
        pasta_atual, _aviso = \
            webcam_gravacao.resolver_pasta_gravacoes()
        escolhida = QFileDialog.getExistingDirectory(
            self, "Escolher pasta das gravações", pasta_atual)
        if not escolhida:
            return
        _ok, mensagem = webcam_gravacao.definir_pasta_gravacoes(
            escolhida)
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_pasta_drive()

    def _atualizar_pasta_drive(self):
        if not hasattr(self, "lbl_pasta_drive") \
                or webcam_gravacao is None:
            return
        pasta, aviso = webcam_gravacao.resolver_pasta_gravacoes()
        cfg = webcam_gravacao.carregar_config()
        drive = "ligado" if cfg.get("enviar_nuvem") else "desligado"
        texto = "Pasta: %s · Nuvem: %s" % (pasta, drive)
        if aviso:
            texto += " — " + aviso
        if len(texto) > 110:
            texto = texto[:107] + "…"
        self.lbl_pasta_drive.setText(texto)

    def _cancelar_agendamento(self, agendamento_id):
        if self.agendador is None:
            return
        _ok, mensagem = self.agendador.cancelar(agendamento_id)
        self.lbl_gravacao_msg.setText(mensagem)
        self._atualizar_agendamentos(forcar=True)

    def _ao_evento_webcam(self, evento):
        # Roda na thread da tela (veio pelo sinal).
        try:
            tipo = evento.get("tipo")
            if tipo == "iniciado":
                self.lbl_gravacao_msg.setText(
                    "Gravando… arquivo: %s"
                    % (evento.get("caminho_atual") or ""))
            elif tipo == "segmento":
                self.lbl_gravacao_msg.setText(
                    "Arquivo de 1h fechado; gravando o próximo: %s"
                    % (evento.get("caminho_atual") or ""))
            elif tipo == "parado":
                arquivos = evento.get("arquivos") or []
                if arquivos:
                    nomes = [os.path.basename(a) for a in arquivos]
                    if len(arquivos) == 1:
                        texto = "Gravação salva em %s" % arquivos[0]
                    else:
                        texto = ("Gravação salva: %d arquivos em %s "
                                 "(%s)" % (len(arquivos),
                                           evento.get("pasta", ""),
                                           ", ".join(nomes)))
                    if evento.get("erro"):
                        texto += " — parou por erro: %s" % evento["erro"]
                    self.lbl_gravacao_msg.setText(texto)
                elif evento.get("erro"):
                    self.lbl_gravacao_msg.setText(evento["erro"])
            elif tipo == "erro":
                self.lbl_gravacao_msg.setText(
                    evento.get("erro") or "Erro na gravação.")
            elif tipo and tipo.startswith("agendamento"):
                if evento.get("mensagem"):
                    self.lbl_gravacao_msg.setText(evento["mensagem"])
                self._atualizar_agendamentos(forcar=True)
            self._atualizar_gravacao()
            self._atualizar_dispositivos()
        except Exception:
            pass

    def _atualizar_gravacao(self):
        if not hasattr(self, "lbl_gravacao_estado"):
            return
        gravador = self.gravador
        if gravador is None:
            self.lbl_gravacao_estado.setText("○ Indisponível")
            self.btn_gravar.setEnabled(False)
            self.btn_parar_gravacao.setEnabled(False)
            return
        if gravador.estado == "gravando":
            tempo = webcam_gravacao.formatar_duracao(
                gravador.tempo_decorrido_s())
            n = max(1, len(gravador.arquivos))
            self.lbl_gravacao_estado.setText(
                "● Gravando %s · arquivo %d" % (tempo, n))
            self.lbl_gravacao_estado.setStyleSheet(
                "color: #f87171; font-size: 11px; font-weight: bold; "
                "border: none;")
        elif gravador.estado == "iniciando":
            self.lbl_gravacao_estado.setText("● Abrindo a câmera…")
            self.lbl_gravacao_estado.setStyleSheet(
                "color: #facc15; font-size: 11px; border: none;")
        elif gravador.estado == "parando":
            self.lbl_gravacao_estado.setText("● Parando…")
            self.lbl_gravacao_estado.setStyleSheet(
                "color: #facc15; font-size: 11px; border: none;")
        else:
            self.lbl_gravacao_estado.setText("○ Parado")
            self.lbl_gravacao_estado.setStyleSheet(
                "color: #a1a1aa; font-size: 11px; border: none;")
        self.btn_gravar.setEnabled(not gravador.ocupado)
        self.btn_parar_gravacao.setEnabled(gravador.ocupado)
        self._atualizar_agendamentos()
        self._atualizar_pasta_drive()

    def _atualizar_agendamentos(self, forcar=False):
        if not hasattr(self, "lay_agendamentos"):
            return
        if self.agendador is None:
            lista = []
        else:
            lista = self.agendador.listar()
        assinatura = tuple(
            (ag["id"], ag.get("estado")) for ag in lista)
        if not forcar and assinatura == self._assinatura_agendamentos:
            return
        self._assinatura_agendamentos = assinatura
        while self.lay_agendamentos.count():
            item = self.lay_agendamentos.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        if not lista:
            lbl = QLabel("Nenhum agendamento.")
            lbl.setStyleSheet(
                "color: #71717a; font-size: 11px; border: none;")
            self.lay_agendamentos.addWidget(lbl)
            return
        for ag in lista[:3]:
            linha = QHBoxLayout()
            linha.setSpacing(6)
            texto = self.agendador.descricao(ag)
            if ag.get("estado") == "gravando":
                texto += " · gravando agora"
            elif ag.get("estado") == "vigiando":
                texto += " · vigiando agora"
            else:
                prox = self.agendador.proxima(ag)
                if prox:
                    texto += " · próxima %s %s" % (
                        webcam_gravacao.DIAS_CURTO[prox[0].weekday()],
                        prox[0].strftime("%d/%m %H:%M"))
            lbl = QLabel(texto)
            lbl.setStyleSheet(
                "color: #e4e4e7; font-size: 11px; border: none;")
            linha.addWidget(lbl)
            linha.addStretch()
            btn = self._botao_pequeno("Cancelar")
            btn.clicked.connect(
                lambda _, i=ag["id"]: self._cancelar_agendamento(i))
            linha.addWidget(btn)
            caixa = QWidget()
            caixa.setLayout(linha)
            self.lay_agendamentos.addWidget(caixa)
        if len(lista) > 3:
            lbl = QLabel("+ %d outro(s) — peça no chat: 'mostra os "
                         "agendamentos da webcam'." % (len(lista) - 3))
            lbl.setStyleSheet(
                "color: #71717a; font-size: 11px; border: none;")
            self.lay_agendamentos.addWidget(lbl)

    def _executar(self, comando):
        # Preenche o chat e executa, como os comandos rapidos do Inicio.
        if self.janela_principal and hasattr(self.janela_principal, "enviar_mensagem_texto"):
            self.janela_principal.enviar_mensagem_texto(comando)
