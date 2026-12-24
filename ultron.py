# ultron.py — Ultron v7.3.4 (base v7.1.6)
# v7.3.4: robozinho verde e o padrao (icone escolhido
# pelo Carlos) e a cor e personalizavel (tema_cor.py):
# aparencia["cor_tema"] manda nos olhos/boca/antenas e o
# humor nao sobrescreve a cor escolhida (expressao muda,
# cor fica). Sem cor_tema salvo, comportamento antigo.
# v7.1.6: carinha "Robozinho" (opcao em Configuracoes >
# Personalizar > Carinha; o Classico continua padrao e
# intacto): rostinho retangular arredondado, fundo escuro
# (cor do visor), dois olhos em arco felizes e anteninhas
# dos lados — desenho nosso em QPainter, sem copiar arte
# de ninguem. ANIMADA, nunca parada nem sem expressao:
# pisca, olha pros lados, anteninhas mexem e a expressao
# muda com humor/estado (feliz, bravo, pensando, ouvindo
# e todas as outras). Leve: 1 QTimer so no avatar
# visivel, repinta so o avatarzinho (nunca a pilula
# inteira) e o ritmo respeita o perfil do governador de
# hardware (leve/pressao = mais devagar, mas nunca para).
# v6.7.11: set_humor(humor, energia) muda expressao e a cor
# dos olhos/boca conforme o humor (sem apagar a aparencia
# que o Carlos escolheu: e uma camada por cima).
# Avatar do Ultron desenhado com QPainter.
# Expressoes (13 nomes exatos): Repouso, Ouvindo, Pensando, Falando, Feliz,
# Rindo, Carinho, Descolado, Surpreso, Bravo, Chorando, Dormindo, Conseguindo!
# Aparencia (dict): cor_corpo (rosto), cor_visor (fundo), cor_olhos
# (olhos/boca/antena), formato_olhos, gorro (retangulo vermelho no topo).
# Pisca sozinho a cada 3 a 6 segundos e dorme depois de 60 segundos
# sem uso. Todo desenho usa int() — float quebra o PyQt5 e fecha o app.
# Se der erro no desenho, ele so nao desenha, nunca fecha o programa.
import random
import time

from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt, QSize, QTimer, QPoint
from PyQt5.QtGui import QPainter, QColor, QPen, QBrush, QFont, QPolygon

APARENCIA_PADRAO = {
    # v7.3.4: robozinho verde escolhido pelo Carlos.
    "cor_corpo": "#22c55e",
    "cor_visor": "#0a1f12",
    "cor_olhos": "#4ade80",
    "formato_olhos": "Redondos",
    "gorro": False,
    # v7.18.2: silhueta de fogo do video e o padrao.
    "estilo": "Fogo",
    "avatar_fogo_v7182": True,
    "cor_tema": "verde",
    "cor_robo": "verde",
    "cor_fogo": "laranja",
}

# Estilos da carinha: v7.18.2 Fogo (silhueta de linhas
# laranja do video) e o PADRAO no Inicio e na pilula —
# ordem do Senhor ("cade o ultron bonito do video?").
# Robozinho/Classico/Nucleo continuam como opcao no
# Personalizar; Nucleo segue previa com aprovacao.
ESTILOS_AVATAR = ["Fogo", "Robozinho", "Classico", "Núcleo", "Macio vivo"]

EXPRESSOES = [
    "Repouso", "Ouvindo", "Pensando", "Falando", "Feliz", "Rindo",
    "Carinho", "Descolado", "Surpreso", "Bravo", "Chorando", "Dormindo",
    "Conseguindo!",
]

FORMATOS_OLHOS = ["Redondos", "Ovais", "Pixel", "Grandoes", "Tracinho"]

# Nomes antigos (v4 e anteriores) continuam funcionando.
_ALIASES_EXPRESSAO = {
    "normal": "Repouso",
    "repouso": "Repouso",
    "ouvindo": "Ouvindo",
    "pensando": "Pensando",
    "falando": "Falando",
    "feliz": "Feliz",
    "rindo": "Rindo",
    "carinho": "Carinho",
    "descolado": "Descolado",
    "surpreso": "Surpreso",
    "bravo": "Bravo",
    "chorando": "Chorando",
    "dormindo": "Dormindo",
    "conseguindo!": "Conseguindo!",
    "conseguindo": "Conseguindo!",
}

_ALIASES_FORMATO = {
    "redondos": "Redondos",
    "ovais": "Ovais",
    "pixel": "Pixel",
    "grandoes": "Grandoes",
    "grandões": "Grandoes",
    "tracinho": "Tracinho",
}


def _normalizar_expressao(expressao):
    if not isinstance(expressao, str):
        return "Repouso"
    texto = expressao.strip()
    if texto in EXPRESSOES:
        return texto
    return _ALIASES_EXPRESSAO.get(texto.lower(), "Repouso")


_ALIASES_ESTILO = {
    "fogo": "Fogo",
    "silhueta": "Fogo",
    "silhueta de fogo": "Fogo",
    "avatar fogo": "Fogo",
    "avatar de fogo": "Fogo",
    "bonito do video": "Fogo",
    "do video": "Fogo",
    "linhas laranja": "Fogo",
    "classico": "Classico",
    "clássico": "Classico",
    "robozinho": "Robozinho",
    "robo": "Robozinho",
    "robô": "Robozinho",
    "nucleo": "Núcleo",
    "núcleo": "Núcleo",
    "esfera": "Núcleo",
    "esfera viva": "Núcleo",
    "nucleo vivo": "Núcleo",
    "núcleo vivo": "Núcleo",
    "orbe": "Núcleo",
    "macio vivo": "Macio vivo",
    "macio": "Macio vivo",
    "avatar vivo": "Macio vivo",
}


def _normalizar_estilo(estilo):
    if not isinstance(estilo, str):
        return "Fogo"
    texto = estilo.strip()
    if texto in ESTILOS_AVATAR:
        return texto
    return _ALIASES_ESTILO.get(texto.lower(), "Fogo")


def _normalizar_formato(formato):
    if not isinstance(formato, str):
        return "Redondos"
    texto = formato.strip()
    if texto in FORMATOS_OLHOS:
        return texto
    return _ALIASES_FORMATO.get(texto.lower(), "Redondos")


def _cor_valida(valor, padrao):
    if isinstance(valor, str) and QColor(valor).isValid():
        return valor
    return padrao


def normalizar_aparencia(aparencia):
    """Mescla um dict de aparencia sobre o padrao, validando tudo."""
    base = dict(APARENCIA_PADRAO)
    if not isinstance(aparencia, dict):
        return base
    base["cor_corpo"] = _cor_valida(aparencia.get("cor_corpo"), base["cor_corpo"])
    base["cor_visor"] = _cor_valida(aparencia.get("cor_visor"), base["cor_visor"])
    base["cor_olhos"] = _cor_valida(aparencia.get("cor_olhos"), base["cor_olhos"])
    base["formato_olhos"] = _normalizar_formato(aparencia.get("formato_olhos"))
    base["gorro"] = bool(aparencia.get("gorro", False))
    # Migracao v7.18.2: aparencia antiga sem a marca
    # vira Fogo (o bonito do video) mesmo com Robozinho
    # salvo — era por isso que nao mudava. Com a marca,
    # a escolha posterior do Senhor e respeitada.
    if aparencia.get("avatar_fogo_v7182"):
        base["estilo"] = _normalizar_estilo(
            aparencia.get("estilo"))
        base["avatar_fogo_v7182"] = True
    else:
        base["estilo"] = "Fogo"
        base["avatar_fogo_v7182"] = True
    # v7.3.4: cor do tema so vale se vier salva valida;
    # aparencia antiga sem cor_tema mantem o humor
    # mandando na cor dos olhos, como sempre.
    try:
        import tema_cor as _tema
        base["cor_tema"] = _tema.normalizar_cor(
            aparencia.get("cor_tema"))
        for _alvo in ("robo", "fogo"):
            _cor, _hex = _tema.cor_alvo({"aparencia": aparencia}, _alvo)
            base["cor_" + _alvo] = _cor
            if _hex:
                base["cor_" + _alvo + "_hex"] = _hex
    except Exception:
        base["cor_tema"] = ""
    return base


class RoboAvatar(QWidget):
    def __init__(self, tamanho=32, expressao="normal", parent=None, aparencia=None,
                 estilo_fixo=None):
        super().__init__(parent)
        self.tamanho = int(tamanho)
        self.expressao = _normalizar_expressao(expressao)
        # v7.18.4 (foto do Senhor 18/12 05:13: "No
        # lado esquerdo poe esse aqui de volta"):
        # avatar com estilo_fixo nao muda com a
        # aparencia global — a lateral fica Robozinho
        # verde, o Fogo continua no Inicio/pilula.
        # Expressao/humor continuam chegando normal.
        self.estilo_fixo = (
            _normalizar_estilo(estilo_fixo)
            if estilo_fixo in ESTILOS_AVATAR or (
                isinstance(estilo_fixo, str)
                and estilo_fixo.strip().lower()
                in _ALIASES_ESTILO)
            else None)
        self.aparencia = normalizar_aparencia(aparencia)
        self._aplicar_estilo_fixo()
        self.piscando = False
        self.ultima_atividade = time.time()
        self.setFixedSize(self.tamanho, self.tamanho)
        # v6.9.8: SEM WA_TranslucentBackground aqui. Ele e
        # widget filho (nao janela): o atributo dizia ao Qt
        # "nao apaga meu fundo", entao cada piscada desenhava
        # por cima do quadro velho na janela translucida e
        # acumulava borrao. Sem o atributo, o Qt pinta o
        # fundo do pai na regiao antes do avatar — cantos
        # fora do robo mostram o fundo da tela, sem quadrado
        # branco e sem acumular.

        # Pisca a cada 3 a 6 segundos.
        self.timer_piscar = QTimer(self)
        self.timer_piscar.timeout.connect(self._piscar)
        self.timer_piscar.start(random.randint(3000, 6000))
        # Verifica o sono a cada 5 segundos.
        self.timer_sono = QTimer(self)
        self.timer_sono.timeout.connect(self._verificar_sono)
        self.timer_sono.start(5000)
        # Animacao da carinha Robozinho (v7.1.6): fase que
        # avanca no timer; olhar/antena/boca derivam dela.
        # So roda com estilo Robozinho E widget visivel, e
        # repinta so este avatar (update() local) — a
        # pilula nao e redesenhada nem trava.
        self._fase = random.randint(0, 40)
        self._ticks_desde_perfil = 0
        self.timer_animacao = QTimer(self)
        self.timer_animacao.timeout.connect(self._animar)
        self._atualizar_animacao()

    # Ritmo da animacao por perfil do governador de
    # hardware (hardware_estado.json, lido com cache de
    # 30 s pelo proprio hardware.py): leve/pressao alta =
    # mais devagar pra nao pesar no A10/GT 730, mas nunca
    # parado. Sem estado legivel, ritmo leve de fabrica.
    _INTERVALOS_ANIMACAO = {
        "leve": 240, "equilibrado": 160, "caprichado": 110,
    }

    def _intervalo_animacao(self):
        # v7.18.4: holograma Fogo a 60 fps (16 ms) so
        # neste widget pequeno; pressao do governador
        # ainda segura (33/50 ms). Outros estilos no
        # ritmo leve de sempre.
        try:
            import hardware as _hardware
            estado = _hardware.ler_estado_hardware() or {}
            pressao = int(estado.get("pressao") or 0)
            if self._eh_fogo():
                if pressao >= 3:
                    return 50
                if pressao == 2:
                    return 33
                return 16
            perfil = str(estado.get("perfil") or "leve")
            intervalo = self._INTERVALOS_ANIMACAO.get(
                perfil, 240)
            if pressao >= 3:
                intervalo = max(intervalo, 450)
            elif pressao == 2:
                intervalo = max(intervalo, 320)
            return int(intervalo)
        except Exception:
            return 16 if self._eh_fogo() else 240

    def _eh_robozinho(self):
        return self.aparencia.get("estilo") == "Robozinho"

    def _eh_nucleo(self):
        return self.aparencia.get("estilo") == "Núcleo"

    def _eh_fogo(self):
        return self.aparencia.get("estilo") == "Fogo"

    def _eh_macio(self):
        return self.aparencia.get("estilo") == "Macio vivo"

    def set_nivel_voz(self, nivel):
        """Nivel da voz 0..1 pra esfera pulsar junto
        (opcional: sem nivel, o pulso segue a expressao).
        Decai sozinho no timer de animacao."""
        try:
            self._nivel_voz = max(
                0.0, min(1.0, float(nivel or 0.0)))
        except Exception:
            self._nivel_voz = 0.0
        self.update()

    def _atualizar_animacao(self):
        try:
            # v7.18.0: falando/rindo anima em qualquer
            # estilo (boca mexe), nao so Robozinho.
            _animando = self._eh_macio() or self._eh_robozinho() or \
                self._eh_nucleo() or self._eh_fogo() or \
                self.expressao in ("Falando", "Rindo",
                                   "Conseguindo!",
                                   "Ouvindo", "Pensando")
            if _animando and self.isVisible():
                self._ultimo_quadro = time.monotonic()
                if not self.timer_animacao.isActive():
                    self.timer_animacao.start(
                        self._intervalo_animacao())
                elif self.timer_animacao.interval() != \
                        self._intervalo_animacao():
                    self.timer_animacao.setInterval(
                        int(self._intervalo_animacao()))
            else:
                self.timer_animacao.stop()
        except Exception:
            pass

    def _animar(self):
        try:
            # Fase continua pelo tempo decorrido (v7.18.4):
            # a 60 fps avanca fracao pequena por quadro =
            # fluido, sem salto; quadro atrasado compensa.
            agora = time.monotonic()
            dt = agora - float(getattr(
                self, "_ultimo_quadro", agora) or agora)
            self._ultimo_quadro = agora
            dt = max(0.0, min(0.25, dt))
            if self._eh_fogo():
                self._fase = float(self._fase) + dt * 4.2
            else:
                self._fase = int(self._fase) + 1
            # Nivel de voz decai pelo tempo, nao por tick.
            nivel = float(getattr(
                self, "_nivel_voz", 0.0) or 0.0)
            if nivel > 0:
                self._nivel_voz = max(
                    0.0, nivel * (0.72 ** (dt / 0.24)))
            self._ticks_desde_perfil += 1
            # Reconfere o perfil de vez em quando (o
            # governador pode baixar pra leve sob pressao).
            if self._ticks_desde_perfil >= (
                    600 if self._eh_fogo() else 50):
                self._ticks_desde_perfil = 0
                novo = self._intervalo_animacao()
                if novo != self.timer_animacao.interval():
                    self.timer_animacao.setInterval(int(novo))
            self.update()
        except Exception:
            pass

    def showEvent(self, event):
        try:
            super().showEvent(event)
        except Exception:
            pass
        self._atualizar_animacao()

    def hideEvent(self, event):
        try:
            self.timer_animacao.stop()
        except Exception:
            pass
        try:
            super().hideEvent(event)
        except Exception:
            pass

    def sizeHint(self):
        return QSize(self.tamanho, self.tamanho)

    def registrar_atividade(self):
        self.ultima_atividade = time.time()
        if self.expressao == "Dormindo":
            self.expressao = "Repouso"
            self.update()

    def set_expressao(self, expressao):
        self.expressao = _normalizar_expressao(expressao)
        self.ultima_atividade = time.time()
        self._atualizar_animacao()
        self.update()

    # Humor -> (expressao, cor dos olhos). Energia baixa
    # apaga a cor (mistura com cinza), sem exagero visual.
    _HUMOR_VISUAL = {
        "animado": ("Feliz", "#a3e635"),
        "acordando": ("Repouso", "#facc15"),
        "focado": ("Pensando", "#38bdf8"),
        "tranquilo": ("Repouso", "#34d399"),
        "sonolento": ("Dormindo", "#818cf8"),
        "cansado": ("Dormindo", "#818cf8"),
        "satisfeito": ("Conseguindo!", "#a3e635"),
        "entediado": ("Descolado", "#f472b6"),
        "preocupado": ("Surpreso", "#fbbf24"),
        "sobrecarregado": ("Bravo", "#f87171"),
    }

    def set_humor(self, humor, energia=None):
        expressao, cor = self._HUMOR_VISUAL.get(
            str(humor or "").strip().lower(),
            (self.expressao, None))
        self.expressao = _normalizar_expressao(expressao)
        self._cor_humor = cor
        try:
            self._energia_humor = max(
                0, min(100, int(energia))) \
                if energia is not None else None
        except Exception:
            self._energia_humor = None
        self.ultima_atividade = time.time()
        self.update()

    def _cor_olhos_atual(self):
        # v7.3.4: com cor do tema escolhida (verde/rosa/
        # roxo...), ela manda — o humor muda a expressao,
        # nao a cor que o Carlos/Yasmin escolheram.
        if self.aparencia.get("cor_tema"):
            cor = QColor(self.aparencia["cor_olhos"])
        else:
            cor = QColor(getattr(self, "_cor_humor", None)
                         or self.aparencia["cor_olhos"])
        energia = getattr(self, "_energia_humor", None)
        if energia is not None and energia < 50:
            # Energia baixa: cor mais apagada (rumo ao cinza).
            fator = 0.45 + 0.55 * (energia / 50.0)
            cinza = int(0.299 * cor.red()
                        + 0.587 * cor.green()
                        + 0.114 * cor.blue())
            cor = QColor(
                int(cinza + (cor.red() - cinza) * fator),
                int(cinza + (cor.green() - cinza) * fator),
                int(cinza + (cor.blue() - cinza) * fator))
        return cor

    def _aplicar_estilo_fixo(self):
        """Estilo travado (lateral): a aparencia
        global nao troca este avatar. Robozinho
        fixo fica verde (o da foto), mesmo se o
        tema global mudar de cor."""
        estilo = getattr(self, "estilo_fixo", None)
        if not estilo:
            return
        self.aparencia["estilo"] = estilo
        if estilo == "Robozinho":
            # v7.18.4: cor propria do robozinho da lateral
            # (Aparencia), independente do fogo.
            try:
                import tema_cor as _tema_robo
                _cor, _hex = _tema_robo.cor_alvo({"aparencia": self.aparencia}, "robo")
                _t = _tema_robo.tons(_cor, _hex)
                self.aparencia["cor_tema"] = _cor
                self.aparencia["cor_corpo"] = _t["corpo"]
                self.aparencia["cor_visor"] = _t["visor"]
                self.aparencia["cor_olhos"] = _t["principal"]
            except Exception:
                self.aparencia["cor_tema"] = "verde"
                self.aparencia["cor_corpo"] = "#22c55e"
                self.aparencia["cor_visor"] = "#0a1f12"
                self.aparencia["cor_olhos"] = "#4ade80"

    def set_aparencia(self, aparencia):
        """Troca a aparencia (dict parcial ou completo) e redesenha."""
        self.aparencia = normalizar_aparencia(aparencia)
        self._aplicar_estilo_fixo()
        self._ultimo_quadro = time.monotonic()
        self._atualizar_animacao()
        try:
            if self.timer_animacao.isActive():
                self.timer_animacao.setInterval(
                    int(self._intervalo_animacao()))
        except Exception:
            pass
        self.update()

    def get_aparencia(self):
        return dict(self.aparencia)

    def _piscar(self):
        self.piscando = True
        self.update()
        QTimer.singleShot(150, self._abrir_olhos)
        self.timer_piscar.start(random.randint(3000, 6000))

    def _abrir_olhos(self):
        self.piscando = False
        self.update()

    def _verificar_sono(self):
        if time.time() - self.ultima_atividade > 60 and self.expressao != "Dormindo":
            self.expressao = "Dormindo"
            self.update()

    def _olhos_fechados(self):
        return self.piscando or self.expressao in ("Dormindo", "Rindo")

    def paintEvent(self, event):
        try:
            self._desenhar()
        except Exception:
            pass

    def _desenhar(self):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        t = self.tamanho
        if self._eh_fogo():
            # Silhueta de fogo (v7.18.2): linhas laranja,
            # nucleo brilhando, anel de ouvindo.
            import avatar_fogo as _fogo
            _fogo.desenhar_fogo(
                p, int(t), self.aparencia,
                self._cor_olhos_atual(), self.expressao,
                float(getattr(self, "_fase", 0.0)),
                piscando=bool(self.piscando),
                nivel_voz=float(getattr(
                    self, "_nivel_voz", 0.0) or 0.0))
            return
        if self._eh_nucleo():
            # Esfera viva (v7.18.0): vortice + carinha,
            # pulsando com voz/pensamento. Desenho leve
            # no nucleo_esfera.py, mesmo timer daqui.
            import nucleo_esfera as _nucleo
            _nucleo.desenhar_nucleo(
                p, int(t), self.aparencia,
                self._cor_olhos_atual(), self.expressao,
                int(getattr(self, "_fase", 0)),
                piscando=bool(self.piscando),
                nivel_voz=float(getattr(
                    self, "_nivel_voz", 0.0) or 0.0))
            return
        if self._eh_macio():
            self._desenhar_macio(p, int(t))
            return
        if self._eh_robozinho():
            self._desenhar_robozinho(p, int(t))
            return
        cor_corpo = QColor(self.aparencia["cor_corpo"])
        cor_visor = QColor(self.aparencia["cor_visor"])
        cor_olhos = self._cor_olhos_atual()
        formato = self.aparencia["formato_olhos"]
        espessura = max(2, int(t * 0.06))

        # Fundo (visor) e rosto (corpo).
        p.setPen(Qt.NoPen)
        p.setBrush(QBrush(cor_visor))
        p.drawRoundedRect(0, 0, t, t, int(t * 0.25), int(t * 0.25))
        p.setBrush(QBrush(cor_corpo))
        p.drawRoundedRect(int(t * 0.12), int(t * 0.18), int(t * 0.76), int(t * 0.64),
                          int(t * 0.12), int(t * 0.12))

        # Gorro vermelho no topo, quando ligado.
        if self.aparencia["gorro"]:
            p.setBrush(QBrush(QColor("#dc2626")))
            p.drawRoundedRect(int(t * 0.18), int(t * 0.02), int(t * 0.64),
                              int(t * 0.14), int(t * 0.05), int(t * 0.05))

        # Antena (sempre na cor dos olhos).
        p.setPen(QPen(cor_olhos, max(2, int(t * 0.05))))
        p.drawLine(int(t * 0.5), int(t * 0.18), int(t * 0.5), int(t * 0.06))
        p.setBrush(QBrush(cor_olhos))
        p.setPen(Qt.NoPen)
        p.drawEllipse(int(t * 0.44), 0, int(t * 0.12), int(t * 0.12))

        # Olhos.
        olho_y = int(t * 0.38)
        if self.expressao == "Pensando":
            olho_y = int(t * 0.32)  # olha para cima
        olho_w, olho_h = int(t * 0.14), int(t * 0.18)
        if self.expressao == "Surpreso":
            olho_w, olho_h = int(t * 0.16), int(t * 0.22)
        if self.expressao == "Conseguindo!":
            olho_w, olho_h = int(t * 0.16), int(t * 0.20)
        olho_esq_x = int(t * 0.28)
        olho_dir_x = int(t * 0.60)

        if self.expressao == "Bravo":
            # Olhos inclinados (linhas grossas, interior para baixo).
            p.setPen(QPen(cor_olhos, espessura, Qt.SolidLine, Qt.RoundCap))
            p.drawLine(olho_esq_x, olho_y, olho_esq_x + olho_w, olho_y + int(olho_h * 0.6))
            p.drawLine(olho_dir_x + olho_w, olho_y, olho_dir_x, olho_y + int(olho_h * 0.6))
        elif self._olhos_fechados():
            p.setPen(QPen(cor_olhos, espessura, Qt.SolidLine, Qt.RoundCap))
            p.drawLine(olho_esq_x, olho_y, olho_esq_x + olho_w, olho_y)
            p.drawLine(olho_dir_x, olho_y, olho_dir_x + olho_w, olho_y)
        elif self.expressao == "Descolado":
            # Oculos de sol: lentes escuras ligadas por uma haste.
            p.setPen(Qt.NoPen)
            p.setBrush(QBrush(QColor("#111827")))
            p.drawRoundedRect(olho_esq_x - int(t * 0.02), olho_y - int(t * 0.02),
                              olho_w + int(t * 0.04), olho_h + int(t * 0.04), 3, 3)
            p.drawRoundedRect(olho_dir_x - int(t * 0.02), olho_y - int(t * 0.02),
                              olho_w + int(t * 0.04), olho_h + int(t * 0.04), 3, 3)
            p.setPen(QPen(QColor("#111827"), max(2, int(t * 0.04))))
            p.drawLine(olho_esq_x + olho_w, olho_y + int(olho_h * 0.4),
                       olho_dir_x, olho_y + int(olho_h * 0.4))
        else:
            p.setPen(Qt.NoPen)
            p.setBrush(QBrush(cor_olhos))
            self._desenhar_olho(p, olho_esq_x, olho_y, olho_w, olho_h, formato)
            self._desenhar_olho(p, olho_dir_x, olho_y, olho_w, olho_h, formato)

        # Boca (sempre na cor dos olhos).
        p.setPen(QPen(cor_olhos, espessura, Qt.SolidLine, Qt.RoundCap))
        p.setBrush(QBrush(cor_olhos))
        boca_y = int(t * 0.64)
        boca_x0, boca_x1 = int(t * 0.38), int(t * 0.62)
        if self.expressao == "Feliz":
            p.drawArc(int(t * 0.32), int(t * 0.55), int(t * 0.36), int(t * 0.22), 0, -180 * 16)
        elif self.expressao == "Rindo":
            p.drawArc(int(t * 0.30), int(t * 0.52), int(t * 0.40), int(t * 0.28), 0, -180 * 16)
        elif self.expressao == "Carinho":
            p.drawArc(int(t * 0.34), int(t * 0.56), int(t * 0.32), int(t * 0.20), 0, -180 * 16)
            self._desenhar_coracao(p, int(t * 0.72), int(t * 0.30), int(t * 0.10), cor_olhos)
        elif self.expressao == "Descolado":
            # Sorrisinho de lado.
            p.drawArc(int(t * 0.36), int(t * 0.56), int(t * 0.28), int(t * 0.18), 0, -180 * 16)
        elif self.expressao == "Surpreso":
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(t * 0.45), int(t * 0.60), int(t * 0.10), int(t * 0.14))
        elif self.expressao == "Bravo":
            p.drawLine(boca_x0, boca_y, boca_x1, boca_y)
        elif self.expressao == "Chorando":
            # Boca para baixo + lagrima no olho esquerdo.
            p.drawArc(int(t * 0.32), int(t * 0.66), int(t * 0.36), int(t * 0.20), 0, 180 * 16)
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(t * 0.30), int(t * 0.48), int(t * 0.08), int(t * 0.12))
        elif self.expressao == "Dormindo":
            p.setPen(QPen(cor_olhos, max(2, int(t * 0.05))))
            p.setFont(QFont("Segoe UI", max(8, int(t * 0.22)), QFont.Bold))
            p.drawText(int(t * 0.68), int(t * 0.30), "Z")
            p.setPen(QPen(cor_olhos, espessura, Qt.SolidLine, Qt.RoundCap))
            p.drawLine(boca_x0, boca_y, boca_x1, boca_y)
        elif self.expressao in ("Falando", "Conseguindo!"):
            # Boca aberta mexendo com a fase (v7.18.0).
            p.setPen(Qt.NoPen)
            _alt = int(t * 0.10) + int(
                (int(getattr(self, "_fase", 0)) % 2)
                * max(1, int(t * 0.06)))
            p.drawEllipse(int(t * 0.43),
                          int(t * 0.66) - int(_alt / 2),
                          int(t * 0.14), int(_alt))
        elif self.expressao == "Ouvindo":
            # Boca pequena aberta.
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(t * 0.44), int(t * 0.60), int(t * 0.12), int(t * 0.12))
        elif self.expressao == "Pensando":
            p.drawLine(int(t * 0.42), boca_y, int(t * 0.58), boca_y)
        else:  # Repouso
            p.drawLine(boca_x0, boca_y, boca_x1, boca_y)

    def _desenhar_macio(self, p, t):
        """Avatar vivo leve (ideia Dola, opcao na
        personalizacao — nao e padrao): icone macio
        respirando (escala pulsa devagar), inclina
        ouvindo, vermelho no erro (Bravo). Leve: um
        pixmap cacheado, sem 3D."""
        import math as _math
        import os as _os
        pm = getattr(self, "_pm_macio", None)
        if pm is None:
            try:
                from PyQt5.QtGui import QPixmap as _QP
                pm = _QP(_os.path.join(
                    _os.path.dirname(_os.path.abspath(__file__)),
                    "icone-ultron.png"))
            except Exception:
                pm = None
            self._pm_macio = pm
        if pm is None or pm.isNull():
            self._desenhar_robozinho(p, t)
            return
        fase = float(getattr(self, "_fase", 0) or 0)
        escala = 0.94 + 0.04 * _math.sin(fase / 3.0)
        if self.expressao in ("Falando", "Rindo"):
            escala += 0.02 * abs(_math.sin(fase))
        lado = max(8, int(t * escala))
        x = int((t - lado) // 2)
        y = int((t - lado) // 2)
        if self.expressao == "Ouvindo":
            x += int(t * 0.04)
        p.drawPixmap(x, y, lado, lado, pm)
        if self.expressao == "Bravo":
            p.setPen(QPen(QColor("#ef4444"), max(2, int(t*0.05))))
            p.setBrush(Qt.NoBrush)
            p.drawEllipse(2, 2, t-4, t-4)


    def _desenhar_robozinho(self, p, t):
        """Carinha Robozinho animada (v7.1.6), desenho
        nosso: cabeca retangular arredondada de fundo
        escuro, olhos em arco e anteninhas dos lados.
        A fase (timer) move olhar, antenas e boca; a
        expressao vem do humor/estado. Tudo int()."""
        cor_corpo = QColor(self.aparencia["cor_corpo"])
        cor_visor = QColor(self.aparencia["cor_visor"])
        cor_olhos = self._cor_olhos_atual()
        fase = int(getattr(self, "_fase", 0))
        expressao = self.expressao
        espessura = max(2, int(t * 0.07))

        # Olhar pros lados: ciclo calmo de ida e volta.
        ciclo_olhar = (0, 0, 1, 1, 1, 0, 0, -1, -1, -1, 0, 0)
        olhar = ciclo_olhar[int(fase // 2) % len(ciclo_olhar)]
        if expressao == "Pensando":
            olhar = 1 if int(fase // 4) % 2 == 0 else -1
        elif expressao in ("Bravo", "Dormindo", "Surpreso"):
            olhar = 0
        dx = int(olhar * max(1, int(t * 0.035)))
        dy = 0
        if expressao == "Pensando":
            dy = -max(1, int(t * 0.04))
        elif expressao == "Dormindo":
            dy = max(1, int(t * 0.02))

        # Anteninhas: balanco alternado (uma sobe, outra
        # desce); bravo = abaixadas e tremendo; ouvindo =
        # pontinhas pulsando.
        balanco = (0, 1, 0, -1)[fase % 4]
        amp = max(1, int(t * 0.025))
        if expressao == "Bravo":
            amp = max(1, int(t * 0.012))
        elif expressao == "Dormindo":
            amp = max(1, int(t * 0.01))
        cabeca_x = int(t * 0.16)
        cabeca_y = int(t * 0.20)
        cabeca_w = int(t * 0.68)
        cabeca_h = int(t * 0.62)
        base_y = int(t * 0.44)
        queda = int(t * 0.06) if expressao == "Bravo" else 0
        pulso = 0
        if expressao in ("Ouvindo", "Carinho", "Feliz",
                         "Conseguindo!"):
            pulso = int((fase % 2) * max(1, int(t * 0.015)))
        raio_ponta = max(2, int(t * 0.055)) + int(pulso)
        ponta_esq = (int(t * 0.07),
                     int(t * 0.30) + queda
                     + int(balanco * amp))
        ponta_dir = (int(t * 0.93),
                     int(t * 0.30) + queda
                     - int(balanco * amp))
        p.setPen(QPen(cor_corpo, max(2, int(t * 0.045)),
                      Qt.SolidLine, Qt.RoundCap))
        p.drawLine(int(cabeca_x), int(base_y),
                   int(ponta_esq[0]), int(ponta_esq[1]))
        p.drawLine(int(cabeca_x + cabeca_w), int(base_y),
                   int(ponta_dir[0]), int(ponta_dir[1]))
        p.setPen(Qt.NoPen)
        p.setBrush(QBrush(cor_olhos))
        for ponta in (ponta_esq, ponta_dir):
            p.drawEllipse(int(ponta[0] - raio_ponta),
                          int(ponta[1] - raio_ponta),
                          int(raio_ponta * 2),
                          int(raio_ponta * 2))

        # Cabeca: retangulo arredondado, fundo escuro
        # (visor), borda na cor do corpo.
        p.setPen(QPen(cor_corpo, max(2, int(t * 0.04))))
        p.setBrush(QBrush(cor_visor))
        p.drawRoundedRect(int(cabeca_x), int(cabeca_y),
                          int(cabeca_w), int(cabeca_h),
                          int(t * 0.18), int(t * 0.18))

        # Gorro vermelho no topo, quando ligado.
        if self.aparencia["gorro"]:
            p.setPen(Qt.NoPen)
            p.setBrush(QBrush(QColor("#dc2626")))
            p.drawRoundedRect(int(t * 0.24), int(t * 0.10),
                              int(t * 0.52), int(t * 0.14),
                              int(t * 0.05), int(t * 0.05))

        # Bochechas suaves nas expressoes fofas.
        if expressao in ("Feliz", "Rindo", "Carinho",
                         "Repouso", "Conseguindo!"):
            bochecha = QColor(cor_olhos)
            bochecha.setAlpha(int(80))
            p.setPen(Qt.NoPen)
            p.setBrush(QBrush(bochecha))
            bw = max(2, int(t * 0.10))
            bh = max(2, int(t * 0.06))
            p.drawEllipse(int(t * 0.22), int(t * 0.58),
                          int(bw), int(bh))
            p.drawEllipse(int(t * 0.68), int(t * 0.58),
                          int(bw), int(bh))

        # Olhos (centros + deslocamento do olhar).
        olho_esq = int(t * 0.37) + int(dx)
        olho_dir = int(t * 0.63) + int(dx)
        olho_y = int(t * 0.46) + int(dy)
        olho_w = int(t * 0.17)
        olho_h = int(t * 0.15)
        fechados = self.piscando or expressao in (
            "Dormindo", "Rindo")
        arco_feliz = expressao in (
            "Feliz", "Rindo", "Carinho", "Conseguindo!")
        p.setPen(QPen(cor_olhos, int(espessura),
                      Qt.SolidLine, Qt.RoundCap))
        p.setBrush(QBrush(cor_olhos))
        if expressao == "Bravo" and not self.piscando:
            # Olhos inclinados pra dentro, cara de bravo.
            p.drawLine(int(olho_esq - int(olho_w / 2)),
                       int(olho_y - int(olho_h / 2)),
                       int(olho_esq + int(olho_w / 2)),
                       int(olho_y + int(olho_h / 2)))
            p.drawLine(int(olho_dir + int(olho_w / 2)),
                       int(olho_y - int(olho_h / 2)),
                       int(olho_dir - int(olho_w / 2)),
                       int(olho_y + int(olho_h / 2)))
        elif fechados:
            # Piscando/dormindo/rindo: arco fechado gentil
            # (rindo vira arco feliz, os outros arco pra
            # baixo) — nunca olho sumido sem expressao.
            sinal = 1 if expressao == "Rindo" else -1
            for centro in (olho_esq, olho_dir):
                p.drawArc(int(centro - int(olho_w / 2)),
                          int(olho_y - int(olho_h / 2)),
                          int(olho_w), int(olho_h),
                          int(0), int(sinal * 180 * 16))
        elif arco_feliz:
            # O arco feliz do pedido: dois ^ ^ fofos.
            for centro in (olho_esq, olho_dir):
                p.drawArc(int(centro - int(olho_w / 2)),
                          int(olho_y - int(olho_h / 2)),
                          int(olho_w), int(olho_h),
                          int(0), int(180 * 16))
        elif expressao == "Descolado":
            p.setPen(Qt.NoPen)
            p.setBrush(QBrush(QColor("#020617")))
            for centro in (olho_esq, olho_dir):
                p.drawRoundedRect(
                    int(centro - int(t * 0.10)),
                    int(olho_y - int(t * 0.07)),
                    int(t * 0.20), int(t * 0.14),
                    int(t * 0.04), int(t * 0.04))
            p.setPen(QPen(QColor("#020617"),
                          max(2, int(t * 0.04))))
            p.drawLine(int(olho_esq + int(t * 0.10)),
                       int(olho_y),
                       int(olho_dir - int(t * 0.10)),
                       int(olho_y))
        elif expressao == "Chorando":
            for centro in (olho_esq, olho_dir):
                p.drawArc(int(centro - int(olho_w / 2)),
                          int(olho_y - int(olho_h / 2)),
                          int(olho_w), int(olho_h),
                          int(0), int(-180 * 16))
            # Lagrima descendo, em ciclo.
            queda_lagrima = int((fase % 4)
                                * max(1, int(t * 0.02)))
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(olho_esq - int(t * 0.03)),
                          int(olho_y + int(t * 0.08)
                              + queda_lagrima),
                          max(2, int(t * 0.06)),
                          max(2, int(t * 0.09)))
        else:
            # Olhinhos redondos (repouso, ouvindo, falando,
            # pensando, surpreso) seguindo o olhar.
            p.setPen(Qt.NoPen)
            ow = int(t * 0.10)
            oh = int(t * 0.15)
            if expressao == "Surpreso":
                ow = int(t * 0.13)
                oh = int(t * 0.19)
            for centro in (olho_esq, olho_dir):
                p.drawEllipse(int(centro - int(ow / 2)),
                              int(olho_y - int(oh / 2)),
                              int(ow), int(oh))

        # Pensando: pontinhos de ideia pulsando no canto.
        if expressao == "Pensando":
            p.setPen(Qt.NoPen)
            for i in range(3):
                ativo = int(fase % 3) == int(i)
                raio = max(1, int(t * (0.03 if ativo
                                        else 0.02)))
                cor_ponto = QColor(cor_olhos)
                cor_ponto.setAlpha(int(255 if ativo else 110))
                p.setBrush(QBrush(cor_ponto))
                p.drawEllipse(
                    int(t * 0.74) + int(i * int(t * 0.06))
                    - int(raio),
                    int(t * 0.16) - int(i * int(t * 0.03))
                    - int(raio),
                    int(raio * 2), int(raio * 2))

        # Boca, sempre com expressao (nunca reta sumida,
        # exceto bravo/dormindo de proposito).
        boca_x = int(t * 0.50) + int(dx / 2)
        boca_y = int(t * 0.67)
        p.setPen(QPen(cor_olhos, int(espessura),
                      Qt.SolidLine, Qt.RoundCap))
        p.setBrush(QBrush(cor_olhos))
        if expressao in ("Feliz", "Carinho", "Repouso",
                         "Ouvindo", "Descolado"):
            largura = int(t * 0.24)
            if expressao == "Repouso":
                largura = int(t * 0.18)
            p.drawArc(int(boca_x - int(largura / 2)),
                      int(boca_y - int(t * 0.08)),
                      int(largura), int(t * 0.16),
                      int(0), int(-180 * 16))
            if expressao == "Carinho":
                tamanho = int(t * 0.11) + int(pulso)
                self._desenhar_coracao(
                    p, int(t * 0.72), int(t * 0.24),
                    int(tamanho), cor_olhos)
        elif expressao in ("Rindo", "Conseguindo!",
                           "Falando"):
            # Boca aberta; falando mexe com a fase.
            altura = int(t * 0.16)
            if expressao == "Falando":
                altura = int(t * 0.10) + int(
                    (fase % 2) * max(1, int(t * 0.05)))
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(boca_x - int(t * 0.08)),
                          int(boca_y - int(altura / 2)),
                          int(t * 0.16), int(altura))
        elif expressao == "Surpreso":
            p.setPen(Qt.NoPen)
            p.drawEllipse(int(boca_x - int(t * 0.05)),
                          int(boca_y - int(t * 0.07)),
                          int(t * 0.10), int(t * 0.14))
        elif expressao == "Chorando":
            p.drawArc(int(boca_x - int(t * 0.11)),
                      int(boca_y - int(t * 0.02)),
                      int(t * 0.22), int(t * 0.14),
                      int(0), int(180 * 16))
        elif expressao == "Pensando":
            # Boquinha torta de quem esta pensando.
            p.drawLine(int(boca_x - int(t * 0.07)),
                       int(boca_y),
                       int(boca_x + int(t * 0.07)),
                       int(boca_y - int(t * 0.03)))
        elif expressao == "Dormindo":
            p.drawLine(int(boca_x - int(t * 0.06)),
                       int(boca_y),
                       int(boca_x + int(t * 0.06)),
                       int(boca_y))
            p.setFont(QFont("Segoe UI",
                            max(8, int(t * 0.20)), QFont.Bold))
            sobe = int((fase % 4) * max(1, int(t * 0.015)))
            p.drawText(int(t * 0.76),
                       int(t * 0.30) - int(sobe), "Z")
        else:  # Bravo
            p.drawLine(int(boca_x - int(t * 0.09)),
                       int(boca_y + int(t * 0.02)),
                       int(boca_x + int(t * 0.09)),
                       int(boca_y + int(t * 0.02)))

    def _desenhar_olho(self, p, x, y, w, h, formato):
        if formato == "Ovais":
            p.drawEllipse(x, y, w, h)
        elif formato == "Pixel":
            lado = max(w, h)
            p.drawRect(x, y, lado, lado)
        elif formato == "Grandoes":
            w2, h2 = int(w * 1.4), int(h * 1.5)
            p.drawRoundedRect(x - int((w2 - w) / 2), y - int((h2 - h) / 2), w2, h2, 4, 4)
        elif formato == "Tracinho":
            p.setPen(QPen(p.brush().color(), max(2, int(self.tamanho * 0.06)),
                          Qt.SolidLine, Qt.RoundCap))
            p.drawLine(x, y + int(h / 2), x + w, y + int(h / 2))
            p.setPen(Qt.NoPen)
        else:  # Redondos
            p.drawRoundedRect(x, y, w, h, 3, 3)

    def _desenhar_coracao(self, p, x, y, tamanho, cor):
        # Coracao pequeno: dois circulos + triangulo.
        p.setPen(Qt.NoPen)
        p.setBrush(QBrush(cor))
        raio = max(2, int(tamanho / 2))
        p.drawEllipse(x, y, raio, raio)
        p.drawEllipse(x + raio, y, raio, raio)
        p.drawPolygon(QPolygon([
            QPoint(x, y + raio),
            QPoint(x + tamanho, y + raio),
            QPoint(x + int(tamanho / 2), y + tamanho),
        ]))
