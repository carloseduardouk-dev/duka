# avatar_fogo.py — Ultron v7.18.4
# Holograma do video (Senhor 18/12 05:13: nao tava
# fluido nem parecido): silhueta cabeca+ombros em
# scanlines finas laranja/vermelho/amarelo com onda
# viajante, meridianos wireframe, particulas subindo,
# nucleo com halo em camadas e contorno com glow.
# Fase CONTINUA (float, avanca pelo relogio a 60 fps
# so neste estilo, ver ultron.py) — sem saltos.
# Geometria pura pra testar/renderizar sem Qt.
import colorsys
import math
import re

ESTILO_FOGO = "Fogo"
ALIASES_FOGO = (
    "fogo", "silhueta", "silhueta de fogo", "avatar fogo",
    "avatar de fogo", "bonito do video", "do video",
    "linhas laranja", "laranja fogo",
)
# Marca da migracao: aparencia antiga (Robozinho salvo)
# vira Fogo UMA vez; depois a escolha do Senhor manda.
CHAVE_MIGRACAO = "avatar_fogo_v7182"

# Paleta do fogo: vermelho embaixo, laranja no meio,
# amarelo/branco no nucleo.
_CORES = (
    (0.00, (255, 166, 32)),    # topo: laranja claro
    (0.35, (255, 108, 0)),     # laranja vivo
    (0.70, (255, 69, 0)),      # vermelho-laranja
    (1.00, (220, 38, 38)),     # ombros: vermelho
)


def cor_alvo_fogo(aparencia, cor_olhos=None):
    """Hex pra recolorir a silhueta, ou '' = laranja
    do video. v7.18.2 (Senhor: cores na aba
    Aparencia): preset diferente de verde ou cor
    personalizada recolore o Fogo na hora; verde
    (padrao antigo) mantem o laranja do video —
    verde de verdade vai pelo hex personalizado."""
    aparencia = aparencia or {}
    # v7.18.4: cor do fogo independente da do robo.
    tema = str(aparencia.get("cor_fogo") or "").strip().lower()
    if tema:
        if tema == "laranja":
            return ""
        if tema == "personalizada":
            hex_fogo = str(aparencia.get("cor_fogo_hex") or "").strip().lower()
            return hex_fogo if re.fullmatch(r"#[0-9a-f]{6}", hex_fogo) else ""
        try:
            import tema_cor as _tema_fogo
            return _tema_fogo.tons(tema)["principal"]
        except Exception:
            return ""
    tema = str(aparencia.get("cor_tema") or "").strip().lower()
    if tema in ("", "verde"):
        return ""
    for valor in (aparencia.get("cor_personalizada"),
                  aparencia.get("cor_olhos"), cor_olhos):
        texto = ""
        if isinstance(valor, str):
            texto = valor.strip().lower()
        elif valor is not None and hasattr(valor, "name"):
            try:
                texto = str(valor.name()).strip().lower()
            except Exception:
                texto = ""
        if re.fullmatch(r"#[0-9a-f]{6}", texto):
            return texto
    return ""


def recolorir_rgb(rgb, alvo_hex):
    """Gira o matiz de um RGB do gradiente pro matiz
    da cor alvo, mantendo luz/saturacao da linha
    (o degrade amarelo->vermelho vira claro->escuro
    da cor escolhida). Sem alvo, devolve igual."""
    if not alvo_hex:
        return tuple(int(c) for c in rgb)
    r, g, b = (max(0, min(255, int(c))) / 255.0
               for c in rgb)
    _h, luz, sat = colorsys.rgb_to_hls(r, g, b)
    alvo = alvo_hex.lstrip("#")
    ar = int(alvo[0:2], 16) / 255.0
    ag = int(alvo[2:4], 16) / 255.0
    ab = int(alvo[4:6], 16) / 255.0
    matiz, _luz_alvo, sat_alvo = colorsys.rgb_to_hls(
        ar, ag, ab)
    nr, ng, nb = colorsys.hls_to_rgb(
        matiz, luz, max(sat, sat_alvo, 0.55))
    return (int(round(nr * 255)), int(round(ng * 255)),
            int(round(nb * 255)))


def _hex_rgb(hex_cor):
    texto = str(hex_cor or "").lstrip("#")
    return tuple(int(texto[i:i + 2], 16)
                 for i in (0, 2, 4))


def eh_fogo(estilo):
    return estilo == ESTILO_FOGO or \
        str(estilo or "").strip().lower() in ALIASES_FOGO


def _cor_gradiente(fracao):
    fracao = max(0.0, min(1.0, float(fracao)))
    for i in range(len(_CORES) - 1):
        f0, c0 = _CORES[i]
        f1, c1 = _CORES[i + 1]
        if f0 <= fracao <= f1:
            k = 0.0 if f1 == f0 else (fracao - f0) / (f1 - f0)
            return tuple(int(c0[j] + (c1[j] - c0[j]) * k)
                         for j in range(3))
    return _CORES[-1][1]


def _meia_largura(y):
    """Meia-largura da silhueta (0..0.5) na altura y
    normalizada 0=topo, 1=base: cabeca oval, pescoco
    estreito, ombros largos ate a base."""
    if y < 0.06 or y > 1.0:
        return 0.0
    if y <= 0.50:  # cabeca oval larga, como no video
        k = (y - 0.28) / 0.23
        return 0.215 * math.sqrt(max(0.0, 1.0 - k * k))
    if y <= 0.64:  # pescoco -> ombro (curva suave)
        k = (y - 0.50) / 0.14
        return 0.10 + 0.24 * (k * k * (3 - 2 * k))
    # ombros/torso: arredonda e fecha leve na base
    k = (y - 0.64) / 0.36
    return 0.34 + 0.10 * math.sin(k * math.pi * 0.72)


def estado_fogo(expressao, fase, nivel_voz=0.0):
    """Brilho/onda/anel por estado (puro, testavel)."""
    expr = str(expressao or "Repouso")
    fase = float(fase or 0.0)
    try:
        nivel = max(0.0, min(1.0, float(nivel_voz or 0.0)))
    except Exception:
        nivel = 0.0
    onda = math.sin(fase * 0.9)
    if expr in ("Falando", "Rindo", "Conseguindo!"):
        return {"brilho": int(215 + 40 * abs(onda)
                              + 20 * nivel),
                "onda": 0.012 + 0.02 * nivel,
                "anel": 0, "nucleo": 1.0 + 0.35 * abs(onda)
                + 0.3 * nivel, "faiscas": 26}
    if expr == "Ouvindo":
        # O estado do video: anel atento pulsando.
        return {"brilho": int(205 + 45 * abs(onda)),
                "onda": 0.008, "anel": 1,
                "nucleo": 1.15 + 0.25 * abs(onda),
                "faiscas": 22}
    if expr == "Pensando":
        return {"brilho": int(165 + 35 * abs(
                    math.sin(fase * 0.45))),
                "onda": 0.005, "anel": 0,
                "nucleo": 0.95, "faiscas": 16}
    if expr == "Dormindo":
        return {"brilho": 80, "onda": 0.002, "anel": 0,
                "nucleo": 0.55, "faiscas": 6}
    if expr == "Bravo":
        return {"brilho": 235, "onda": 0.014, "anel": 0,
                "nucleo": 1.25, "faiscas": 28}
    return {"brilho": int(185 + 35 * abs(
                math.sin(fase * 0.5))),
            "onda": 0.006, "anel": 0, "nucleo": 1.0,
            "faiscas": 20}


def linhas_silhueta(expressao="Ouvindo", fase=0,
                    nivel_voz=0.0, n_linhas=52):
    """Segmentos normalizados da silhueta (0..1 x 0..1).

    Cada item: (x0, y, x1, (r,g,b), alfa). A onda faz as
    linhas respirarem/deslocarem com a fase (falando mexe
    mais); o nucleo clareia as linhas do meio da cabeca.
    """
    estado = estado_fogo(expressao, fase, nivel_voz)
    fase = float(fase or 0.0)
    segmentos = []
    for i in range(int(n_linhas)):
        y = 0.07 + 0.91 * i / float(max(1, n_linhas - 1))
        meia = _meia_largura(y)
        if meia <= 0.012:
            continue
        desloc = estado["onda"] * math.sin(
            fase * 0.9 + y * 9.0)
        cor = list(_cor_gradiente(y))
        # Nucleo: linhas perto do centro da cabeca
        # (y~0.30) clareiam rumo ao branco-amarelo.
        perto = max(0.0, 1.0 - abs(y - 0.30) / 0.16)
        for j in range(3):
            cor[j] = int(cor[j] + (255 - cor[j])
                         * 0.38 * perto * estado["nucleo"]
                         / 1.3)
        # Onda viajante: uma faixa de brilho desce a
        # silhueta (scanline viva, nao bloco solido).
        onda_luz = 0.48 + 0.52 * math.sin(
            fase * 1.5 - y * 13.0)
        alfa = max(35, min(255, int(
            estado["brilho"] * onda_luz
            * (0.72 + 0.28 * perto))))
        segmentos.append((
            round(0.5 - meia + desloc, 4), round(y, 4),
            round(0.5 + meia + desloc, 4),
            tuple(max(0, min(255, c)) for c in cor), alfa))
    return segmentos


def faiscas(expressao="Ouvindo", fase=0, nivel_voz=0.0):
    """Particulas subindo em volta da silhueta (o po de
    luz do holograma): (x, y, raio, alfa), deterministicas
    pela fase continua — sobem, balancam e apagam nas
    pontas, sem salto entre quadros."""
    estado = estado_fogo(expressao, fase, nivel_voz)
    fase = float(fase or 0.0)
    pontos = []
    for i in range(int(estado["faiscas"])):
        semente = (i * 0.6180339887) % 1.0
        velocidade = 0.045 + 0.05 * ((i * 37) % 10) / 10.0
        progresso = (semente + fase * velocidade) % 1.0
        y = 0.96 - progresso * 0.94
        # Espalha mais nos ombros, aperta perto da cabeca.
        largura = 0.16 + 0.30 * max(0.0, y - 0.35)
        x = 0.5 + (semente - 0.5) * 2.0 * largura \
            + 0.018 * math.sin(fase * 0.9 + i * 2.1)
        if not (0.03 < x < 0.97):
            continue
        # Nasce e morre apagando (fade nas pontas).
        fade = math.sin(progresso * math.pi)
        alfa = int(40 + 190 * fade * abs(
            math.sin(fase * 0.7 + i * 1.3)))
        pontos.append((round(x, 4), round(y, 4),
                       round(0.005 + 0.007 * ((i * 7) % 3),
                             4),
                       max(0, min(255, alfa))))
    return pontos


def meridianos(expressao="Ouvindo", fase=0,
                nivel_voz=0.0):
    """Curvas verticais wireframe dentro da silhueta:
    lista de polilinhas [(x, y), ...] acompanhando o
    volume da cabeca/ombros, com respiro leve da fase."""
    fase = float(fase or 0.0)
    curvas = []
    for desloc in (-0.82, -0.58, -0.34, -0.14, 0.14,
                   0.34, 0.58, 0.82):
        pontos = []
        for passo in range(41):
            y = 0.06 + 0.92 * passo / 40.0
            meia = _meia_largura(y)
            if meia <= 0.03:
                continue
            respiro = 1.0 + 0.02 * math.sin(
                fase * 0.8 + y * 5.0)
            x = 0.5 + desloc * meia * 0.94 * respiro
            pontos.append((round(x, 4), round(y, 4)))
        if len(pontos) > 4:
            curvas.append(pontos)
    return curvas


def desenhar_fogo(p, t, aparencia, cor_olhos, expressao,
                  fase, piscando=False, nivel_voz=0.0):
    """Holograma scanline/wireframe no QPainter p (lado t).

    Fundo azul-noite em degradê, glow do contorno em
    camadas, scanlines finas segmentadas, meridianos,
    núcleo com halo e partículas subindo. Fase contínua
    (float) = movimento fluido a 60 fps, leve: só este
    widget repinta. int() em toda coordenada."""
    from PyQt5.QtCore import Qt, QPoint
    from PyQt5.QtGui import QBrush, QColor, QPen, QPolygon

    t = int(t)
    fase = float(fase or 0.0)
    estado = estado_fogo(expressao, fase, nivel_voz)
    alvo = cor_alvo_fogo(aparencia, cor_olhos)

    def _cor(hex_original, alfa=None):
        rgb = recolorir_rgb(_hex_rgb(hex_original), alvo)
        cor = QColor("#%02x%02x%02x" % rgb)
        if alfa is not None:
            cor.setAlpha(max(0, min(255, int(alfa))))
        return cor

    # Fundo azul-noite com degradê vertical (tela do
    # vídeo), recortado no canto arredondado.
    p.setPen(Qt.NoPen)
    p.setBrush(QBrush(QColor("#070d1d")))
    p.drawRoundedRect(0, 0, t, t, int(t * 0.22),
                      int(t * 0.22))
    for i in range(8):
        faixa = QColor("#101c38")
        faixa.setAlpha(int(90 * (1.0 - i / 8.0)))
        p.setBrush(QBrush(faixa))
        y0 = int(t * i / 16.0)
        p.drawRect(int(t * 0.04), y0, int(t * 0.92),
                   int(t / 16.0) + 1)

    # Glow ambiente atrás da silhueta (halo largo).
    for raio_f, alfa in ((0.44, 14), (0.34, 22),
                         (0.25, 30)):
        r = int(t * raio_f)
        p.setBrush(QBrush(_cor("#ff6a00", alfa)))
        p.drawEllipse(int(t * 0.5 - r), int(t * 0.42 - r),
                      int(r * 2), int(r * 2))

    # Anel de ouvindo: arco fino pulsando, sem fechar.
    if estado["anel"]:
        pulso = 0.5 + 0.5 * math.sin(fase * 0.9)
        anel = _cor("#38bdf8", 70 + 110 * pulso) \
            if alvo else QColor(56, 189, 248,
                                int(70 + 110 * pulso))
        p.setPen(QPen(anel, max(1, int(t * 0.02)),
                      Qt.SolidLine, Qt.RoundCap))
        p.setBrush(Qt.NoBrush)
        margem = max(2, int(t * (0.03 + 0.015 * pulso)))
        giro = int((fase * 40) % 360)
        p.drawArc(int(margem), int(margem),
                  int(t - 2 * margem),
                  int(t - 2 * margem),
                  int((90 - giro) * 16), int(250 * 16))

    # Scanlines finas segmentadas (holograma): densidade
    # acompanha o tamanho; falhas curtas deslizam.
    n_linhas = max(28, min(56, int(t * 0.62)))
    espessura = 1 if t <= 96 else 2
    for idx, (x0, y, x1, (r, g, b), alfa) in enumerate(
            linhas_silhueta(expressao, fase, nivel_voz,
                            n_linhas)):
        r, g, b = recolorir_rgb((r, g, b), alvo)
        cor = QColor("#%02x%02x%02x" % (int(r), int(g),
                                        int(b)))
        cor.setAlpha(int(alfa))
        p.setPen(QPen(cor, int(espessura), Qt.SolidLine,
                      Qt.RoundCap))
        largura = x1 - x0
        segmentos = 5
        # Falha desloca por linha: nao vira coluna escura.
        desloc_falha = (idx % 4) * largura / segmentos * 0.22
        for k in range(segmentos):
            ini = x0 + desloc_falha + largura * k / segmentos
            fim = min(x1, x0 + desloc_falha
                      + largura * (k + 0.93) / segmentos)
            p.drawLine(int(ini * t), int(y * t),
                       int(fim * t), int(y * t))

    # Meridianos wireframe por cima, bem transparentes.
    p.setBrush(Qt.NoBrush)
    for curva in meridianos(expressao, fase, nivel_voz):
        cor = _cor("#ffb042", 32)
        p.setPen(QPen(cor, 1, Qt.SolidLine, Qt.RoundCap))
        p.drawPolyline(QPolygon([
            QPoint(int(x * t), int(y * t))
            for (x, y) in curva]))

    # Contorno com glow: 3 passadas, larga e apagada
    # por baixo, fina e acesa por cima.
    for largura_f, alfa in ((0.040, 36), (0.024, 80),
                            (0.013, 225)):
        contorno = _cor("#ffb042",
                        alfa * estado["brilho"] / 255.0)
        p.setPen(QPen(contorno,
                      max(1, int(t * largura_f)),
                      Qt.SolidLine, Qt.RoundCap))
        p.drawEllipse(int(t * 0.285), int(t * 0.05),
                      int(t * 0.43), int(t * 0.46))
        p.drawArc(int(t * 0.06), int(t * 0.52),
                  int(t * 0.88), int(t * 0.62),
                  int(15 * 16), int(150 * 16))

    # Núcleo aceso no meio da cabeça, halo em camadas.
    p.setPen(Qt.NoPen)
    base = t * 0.040 * estado["nucleo"]
    for fator, hex_cor, alfa in (
            (2.6, "#ff8800", 40), (1.8, "#ffaa00", 72),
            (1.3, "#ffcc55", 170), (0.75, "#fff3c4", 255)):
        r = max(1, int(base * fator))
        p.setBrush(QBrush(_cor(hex_cor, alfa)))
        p.drawEllipse(int(t * 0.5 - r),
                      int(t * 0.30 - r),
                      int(r * 2), int(r * 2))

    # Partículas subindo.
    for (x, y, raio, alfa) in faiscas(expressao, fase,
                                      nivel_voz):
        p.setBrush(QBrush(_cor("#ff9a3c", alfa)))
        r = max(1, int(raio * t))
        p.drawEllipse(int(x * t - r), int(y * t - r),
                      int(r * 2), int(r * 2))
