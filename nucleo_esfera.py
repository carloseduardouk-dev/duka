# nucleo_esfera.py — Ultron v7.18.0
# Nucleo / esfera viva (opcao nova de carinha): uma
# esfera de energia com bracos de vortice girando e a
# carinha animada dentro. Pulsa conforme o estado:
# falando = pulso forte e rapido (acompanha a voz, com
# nivel opcional 0..1), pensando = giro calmo com
# pontinhos, ouvindo = anel atento, dormindo = brilho
# baixo. Leve de proposito: poucos pontos (3 bracos x
# 6), circulos concentricos e o mesmo QTimer do avatar
# — nada de particula pesada no A10/GT 730.
# IMPORTANTE: nasce como PREVIA. So vira a carinha de
# verdade depois que o Senhor aprovar no Personalizar
# ("Usar esfera viva"); antes disso nada e trocado nem
# salvo como estilo.
import math

ESTILO_NUCLEO = "Núcleo"
ALIASES_NUCLEO = (
    "nucleo", "núcleo", "esfera", "esfera viva",
    "nucleo vivo", "núcleo vivo", "orbe",
)

# Pontos do vortice: 3 bracos x 6 = 18, fixo e leve.
BRACOS_VORTICE = 3
PONTOS_POR_BRACO = 6


def eh_nucleo(estilo):
    return str(estilo or "").strip().lower() in \
        ALIASES_NUCLEO or estilo == ESTILO_NUCLEO


def pulso_esfera(expressao, fase, nivel_voz=0.0):
    """Pulso deterministico por estado (testavel sem Qt).

    Devolve dict com:
    - escala: quanto a esfera cresce neste quadro
      (1.0 = tamanho normal);
    - brilho: alfa 0..255 do halo;
    - giro: avanco angular dos bracos neste quadro;
    - boca: abertura 0..1 da boca.
    Falando pulsa forte (e mais ainda com nivel de voz),
    pensando gira calmo, dormindo quase apaga."""
    expr = str(expressao or "Repouso")
    fase = int(fase or 0)
    try:
        nivel = max(0.0, min(1.0, float(nivel_voz or 0.0)))
    except Exception:
        nivel = 0.0
    onda = math.sin(fase * 0.9)
    if expr in ("Falando", "Rindo", "Conseguindo!"):
        # Voz: pulso vivo, boca abrindo com a fase; o
        # nivel real da voz (quando vier) manda mais.
        boca = 0.35 + 0.65 * abs(math.sin(fase * 1.7))
        if nivel > 0:
            boca = max(boca * 0.5, nivel)
        return {
            "escala": 1.0 + 0.045 * onda + 0.05 * nivel,
            "brilho": int(170 + 60 * abs(onda)
                          + 25 * nivel),
            "giro": 0.16,
            "boca": round(min(1.0, boca), 3),
        }
    if expr == "Pensando":
        return {
            "escala": 1.0 + 0.018 * math.sin(fase * 0.45),
            "brilho": int(120 + 35 * abs(
                math.sin(fase * 0.45))),
            "giro": 0.07,
            "boca": 0.08,
        }
    if expr == "Ouvindo":
        return {
            "escala": 1.0 + 0.03 * onda,
            "brilho": int(150 + 50 * abs(onda)),
            "giro": 0.10,
            "boca": 0.22,
        }
    if expr == "Dormindo":
        return {
            "escala": 1.0 + 0.008 * math.sin(fase * 0.25),
            "brilho": 55,
            "giro": 0.02,
            "boca": 0.0,
        }
    if expr in ("Feliz", "Carinho", "Surpreso"):
        return {
            "escala": 1.0 + 0.03 * abs(onda),
            "brilho": int(160 + 55 * abs(onda)),
            "giro": 0.12,
            "boca": 0.45 if expr == "Surpreso" else 0.3,
        }
    if expr == "Bravo":
        return {
            "escala": 1.0 + 0.015 * math.sin(fase * 2.2),
            "brilho": 150,
            "giro": 0.20,
            "boca": 0.05,
        }
    # Repouso e resto: respiracao calma, nunca parada.
    return {
        "escala": 1.0 + 0.02 * math.sin(fase * 0.5),
        "brilho": int(115 + 35 * abs(math.sin(fase * 0.5))),
        "giro": 0.06,
        "boca": 0.12,
    }


def pontos_vortice(fase, giro=0.06):
    """Pontos normalizados (-1..1) dos bracos do vortice.

    3 bracos em espiral girando com a fase; raio cresce
    do centro pra fora. Puro e leve: 18 pontos."""
    fase = int(fase or 0)
    pontos = []
    for braco in range(BRACOS_VORTICE):
        base = braco * (2.0 * math.pi / BRACOS_VORTICE)
        for i in range(PONTOS_POR_BRACO):
            fracao = (i + 1) / float(PONTOS_POR_BRACO)
            raio = 0.30 + 0.62 * fracao
            angulo = base + fase * float(giro) \
                + fracao * 1.9
            pontos.append((
                round(raio * math.cos(angulo), 4),
                round(raio * math.sin(angulo), 4),
                round(fracao, 3),
            ))
    return pontos


def desenhar_nucleo(p, t, aparencia, cor_olhos,
                    expressao, fase, piscando=False,
                    nivel_voz=0.0):
    """Desenha a esfera viva no QPainter `p` (tamanho t).

    Combina o vortice da memoria (bracos girando) com a
    carinha animada (olhos/boca por expressao), leve:
    so circulos, arcos e os 18 pontos. Tudo int()."""
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QBrush, QColor, QPen

    t = int(t)
    centro = int(t / 2)
    pulso = pulso_esfera(expressao, fase, nivel_voz)
    cor = QColor(cor_olhos)
    cor_corpo = QColor(
        (aparencia or {}).get("cor_corpo") or "#22c55e")
    cor_visor = QColor(
        (aparencia or {}).get("cor_visor") or "#0a1f12")
    raio_base = int(t * 0.34 * pulso["escala"])

    # Halo pulsante atras da esfera.
    halo = QColor(cor)
    halo.setAlpha(max(0, min(255, int(pulso["brilho"]))))
    p.setPen(Qt.NoPen)
    p.setBrush(QBrush(halo))
    raio_halo = int(raio_base * 1.22)
    p.drawEllipse(int(centro - raio_halo),
                  int(centro - raio_halo),
                  int(raio_halo * 2), int(raio_halo * 2))

    # Bracos do vortice girando em volta.
    for (nx, ny, fracao) in pontos_vortice(
            fase, pulso["giro"]):
        px = int(centro + nx * int(t * 0.46))
        py = int(centro + ny * int(t * 0.46))
        raio_ponto = max(
            1, int(t * (0.012 + 0.022 * fracao)))
        cor_ponto = QColor(cor)
        cor_ponto.setAlpha(int(90 + 150 * fracao))
        p.setBrush(QBrush(cor_ponto))
        p.drawEllipse(int(px - raio_ponto),
                      int(py - raio_ponto),
                      int(raio_ponto * 2),
                      int(raio_ponto * 2))

    # Esfera: fundo escuro + aneis concentricos de
    # energia (volume sem gradiente pesado).
    p.setBrush(QBrush(cor_visor))
    p.setPen(QPen(cor_corpo, max(2, int(t * 0.035))))
    p.drawEllipse(int(centro - raio_base),
                  int(centro - raio_base),
                  int(raio_base * 2), int(raio_base * 2))
    for fracao, alfa in ((0.78, 70), (0.56, 95),
                         (0.34, 125)):
        anel = QColor(cor)
        anel.setAlpha(int(alfa))
        p.setPen(QPen(anel, max(1, int(t * 0.018))))
        p.setBrush(Qt.NoBrush)
        raio_anel = int(raio_base * fracao)
        p.drawEllipse(int(centro - raio_anel),
                      int(centro - raio_anel),
                      int(raio_anel * 2),
                      int(raio_anel * 2))
    # Brilho de vidro no canto superior esquerdo.
    brilho = QColor("#ffffff")
    brilho.setAlpha(70)
    p.setPen(Qt.NoPen)
    p.setBrush(QBrush(brilho))
    p.drawEllipse(int(centro - int(raio_base * 0.55)),
                  int(centro - int(raio_base * 0.72)),
                  max(2, int(raio_base * 0.34)),
                  max(2, int(raio_base * 0.20)))

    # Carinha dentro da esfera (mesmas expressoes).
    espessura = max(2, int(t * 0.055))
    olho_y = int(centro - int(raio_base * 0.18))
    if expressao == "Pensando":
        olho_y -= max(1, int(t * 0.03))
    olho_esq = int(centro - int(raio_base * 0.36))
    olho_dir = int(centro + int(raio_base * 0.36))
    olho_w = max(3, int(raio_base * 0.34))
    olho_h = max(3, int(raio_base * 0.30))
    p.setPen(QPen(cor, int(espessura), Qt.SolidLine,
                  Qt.RoundCap))
    p.setBrush(QBrush(cor))
    fechados = bool(piscando) or expressao in (
        "Dormindo", "Rindo")
    if expressao == "Bravo" and not piscando:
        p.drawLine(int(olho_esq - int(olho_w / 2)),
                   int(olho_y - int(olho_h / 2)),
                   int(olho_esq + int(olho_w / 2)),
                   int(olho_y + int(olho_h / 2)))
        p.drawLine(int(olho_dir + int(olho_w / 2)),
                   int(olho_y - int(olho_h / 2)),
                   int(olho_dir - int(olho_w / 2)),
                   int(olho_y + int(olho_h / 2)))
    elif fechados or expressao in (
            "Feliz", "Carinho", "Conseguindo!"):
        sinal = -1 if expressao == "Dormindo" \
            and not piscando else 1
        for olho in (olho_esq, olho_dir):
            p.drawArc(int(olho - int(olho_w / 2)),
                      int(olho_y - int(olho_h / 2)),
                      int(olho_w), int(olho_h),
                      int(0), int(sinal * 180 * 16))
    elif expressao == "Descolado":
        p.setPen(Qt.NoPen)
        p.setBrush(QBrush(QColor("#020617")))
        for olho in (olho_esq, olho_dir):
            p.drawRoundedRect(
                int(olho - int(raio_base * 0.24)),
                int(olho_y - int(raio_base * 0.16)),
                int(raio_base * 0.48),
                int(raio_base * 0.32),
                int(t * 0.03), int(t * 0.03))
    else:
        p.setPen(Qt.NoPen)
        ow = max(3, int(raio_base * 0.20))
        oh = max(3, int(raio_base * 0.30))
        if expressao == "Surpreso":
            ow = max(3, int(raio_base * 0.26))
            oh = max(3, int(raio_base * 0.38))
        for olho in (olho_esq, olho_dir):
            p.drawEllipse(int(olho - int(ow / 2)),
                          int(olho_y - int(oh / 2)),
                          int(ow), int(oh))

    # Pensando: pontinhos pulsando sobre a esfera.
    if expressao == "Pensando":
        p.setPen(Qt.NoPen)
        for i in range(3):
            ativo = int(int(fase) % 3) == int(i)
            raio = max(1, int(t * (0.028 if ativo
                                    else 0.018)))
            cor_ponto = QColor(cor)
            cor_ponto.setAlpha(int(255 if ativo else 110))
            p.setBrush(QBrush(cor_ponto))
            p.drawEllipse(
                int(centro + int(raio_base * 0.45)
                    + int(i * int(t * 0.055)) - raio),
                int(centro - int(raio_base * 0.95)
                    - int(i * int(t * 0.025)) - raio),
                int(raio * 2), int(raio * 2))

    # Boca: falando abre com o pulso da voz.
    boca_y = int(centro + int(raio_base * 0.34))
    p.setPen(QPen(cor, int(espessura), Qt.SolidLine,
                  Qt.RoundCap))
    p.setBrush(QBrush(cor))
    if expressao in ("Falando", "Rindo", "Conseguindo!",
                     "Surpreso", "Ouvindo"):
        altura = max(2, int(raio_base * 0.42
                            * pulso["boca"]))
        largura = max(3, int(raio_base * 0.34))
        p.setPen(Qt.NoPen)
        p.drawEllipse(int(centro - int(largura / 2)),
                      int(boca_y - int(altura / 2)),
                      int(largura), int(altura))
    elif expressao in ("Feliz", "Carinho", "Repouso",
                       "Descolado"):
        largura = int(raio_base * 0.62)
        p.drawArc(int(centro - int(largura / 2)),
                  int(boca_y - int(raio_base * 0.22)),
                  int(largura), int(raio_base * 0.44),
                  int(0), int(-180 * 16))
    elif expressao == "Chorando":
        largura = int(raio_base * 0.55)
        p.drawArc(int(centro - int(largura / 2)),
                  int(boca_y), int(largura),
                  int(raio_base * 0.36),
                  int(0), int(180 * 16))
    elif expressao == "Pensando":
        p.drawLine(int(centro - int(raio_base * 0.18)),
                   int(boca_y),
                   int(centro + int(raio_base * 0.18)),
                   int(boca_y - int(raio_base * 0.08)))
    else:  # Bravo, Dormindo
        p.drawLine(int(centro - int(raio_base * 0.22)),
                   int(boca_y),
                   int(centro + int(raio_base * 0.22)),
                   int(boca_y))
