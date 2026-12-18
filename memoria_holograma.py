# memoria_holograma.py — Ultron v7.18.6
# Memória vórtice como holograma fluido (Senhor
# 18/12 05:18: "vamos melhorar isso tbm usando
# holograma fluido", foto da aba Memória): o mesmo
# efeito do avatar do vídeo — scanlines finas
# segmentadas com onda viajante, partículas em
# espiral e anéis wireframe — aplicado ao vórtice,
# ATRÁS dos nós/ligações/rótulos (legível e
# editável como sempre; clique/arrasto/zoom/editor
# não mudam). Geometria pura, sem Qt, pra testar e
# renderizar; fase contínua pelo relógio = 60 fps
# sem salto, com teto de custo por qualidade e
# degradação pelo governador (pressão = menos
# linhas/partículas, nunca olhos/edição).
import math

# 60 fps só no vórtice visível; governador manda.
INTERVALO_HOLOGRAMA_MS = 16

# Qualidade por intervalo do governador
# (grafo_animacao_ms): caprichado 50 -> cheio;
# 80 -> médio; 120/160 -> leve; 0 -> pausado.
_QUALIDADES = {
    "cheio": {"passo_scanline": 7, "segmentos": 7,
              "particulas": 90, "aneis": 5,
              "intervalo_ms": 16},
    "medio": {"passo_scanline": 9, "segmentos": 6,
              "particulas": 60, "aneis": 4,
              "intervalo_ms": 33},
    "leve": {"passo_scanline": 12, "segmentos": 5,
             "particulas": 36, "aneis": 3,
             "intervalo_ms": 50},
    "minimo": {"passo_scanline": 16, "segmentos": 4,
               "particulas": 18, "aneis": 2,
               "intervalo_ms": 100},
}


def qualidade_holograma(intervalo_governador_ms):
    """Nome da qualidade pelo governador. None (sem
    autoajuste) = caprichado, como o padrão 50 ms."""
    if intervalo_governador_ms is None:
        return "cheio"
    try:
        ms = int(intervalo_governador_ms)
    except Exception:
        return "cheio"
    if ms <= 0:
        return "pausado"
    if ms <= 50:
        return "cheio"
    if ms <= 80:
        return "medio"
    if ms <= 120:
        return "leve"
    return "minimo"


def intervalo_holograma_ms(intervalo_governador_ms,
                           estilo="vortice"):
    """Intervalo do timer do canvas: vórtice ganha
    60 fps (16 ms) no caprichado e degrada com o
    governador; outros estilos seguem o intervalo
    de sempre (padrão 50 ms). 0 = pausado."""
    if str(estilo or "") != "vortice":
        if intervalo_governador_ms is None:
            return 50
        try:
            return max(0, min(500,
                              int(intervalo_governador_ms)))
        except Exception:
            return 50
    qualidade = qualidade_holograma(
        intervalo_governador_ms)
    if qualidade == "pausado":
        return 0
    return int(_QUALIDADES[qualidade]["intervalo_ms"])


def _config(qualidade):
    return _QUALIDADES.get(str(qualidade or ""),
                           _QUALIDADES["cheio"])


def scanlines_vortice(largura, altura, fase,
                      qualidade="cheio"):
    """Scanlines horizontais finas dentro da elipse
    do vórtice: [(x0, y, x1, alfa, (r,g,b)), ...].

    Segmentadas com falhas que deslizam (holograma,
    não bloco sólido) e onda de brilho viajante
    descendo. Alfa baixo de propósito: é fundo —
    nó, ligação e rótulo desenham por cima legíveis.
    Determinístico pela fase contínua (float)."""
    largura = max(0, int(largura))
    altura = max(0, int(altura))
    if largura < 80 or altura < 60:
        return []
    cfg = _config(qualidade)
    fase = float(fase or 0.0)
    cx, cy = largura / 2.0, altura / 2.0
    rx = max(30.0, largura / 2.0 - 14)
    ry = max(24.0, altura / 2.0 - 10)
    passo = int(cfg["passo_scanline"])
    n_seg = int(cfg["segmentos"])
    segmentos = []
    y = passo
    indice = 0
    while y < altura - 4:
        dy = (y - cy) / ry
        if abs(dy) < 1.0:
            meia = rx * math.sqrt(max(0.0, 1.0 - dy * dy))
            x_ini, x_fim = cx - meia, cx + meia
            # Onda viajante + respiro perto do núcleo.
            onda = 0.5 + 0.5 * math.sin(
                fase * 2.2 - y * 0.055)
            centro = max(0.0, 1.0 - abs(dy))
            alfa_base = 10 + 24 * onda + 16 * centro
            # Cor gira devagar entre verde-azulado e
            # violeta conforme a altura (fundo vivo).
            mistura = 0.5 + 0.5 * math.sin(
                dy * 2.4 + fase * 0.35)
            cor = (int(45 + 90 * mistura),
                   int(212 - 70 * mistura),
                   int(191 + 55 * mistura))
            largura_linha = x_fim - x_ini
            # Falha desliza por linha e pelo tempo:
            # nunca vira coluna escura parada.
            deslize = ((indice % 4) * 0.19
                       + (fase * 0.045) % 1.0)
            for k in range(n_seg):
                ini_f = (k + deslize) / n_seg
                fim_f = (k + deslize + 0.86) / n_seg
                if ini_f >= 1.0:
                    ini_f -= 1.0
                    fim_f -= 1.0
                if fim_f <= 0.0 or ini_f >= 1.0:
                    continue
                ini_f = max(0.0, ini_f)
                fim_f = min(1.0, fim_f)
                if fim_f - ini_f < 0.02:
                    continue
                segmentos.append((
                    int(x_ini + largura_linha * ini_f),
                    int(y),
                    int(x_ini + largura_linha * fim_f),
                    int(max(8, min(68, alfa_base))),
                    cor))
        y += passo
        indice += 1
    return segmentos


def particulas_vortice(largura, altura, fase,
                       qualidade="cheio"):
    """Partículas em espiral orbitando o núcleo:
    [(x, y, raio, alfa, (r,g,b)), ...]. Nascem
    fora, apertam pro centro girando e apagam nas
    pontas — contínuas pela fase, sem salto."""
    largura = max(0, int(largura))
    altura = max(0, int(altura))
    if largura < 80 or altura < 60:
        return []
    cfg = _config(qualidade)
    fase = float(fase or 0.0)
    cx, cy = largura / 2.0, altura / 2.0
    rx = max(30.0, largura / 2.0 - 18)
    ry = max(24.0, altura / 2.0 - 12)
    cores = ((94, 234, 212), (134, 239, 172),
             (196, 181, 253), (125, 211, 252))
    pontos = []
    for i in range(int(cfg["particulas"])):
        semente = (i * 0.6180339887) % 1.0
        velocidade = 0.028 + 0.030 * ((i * 37) % 10) / 10.0
        progresso = (semente + fase * velocidade) % 1.0
        # Fora -> dentro, girando mais rápido no fim.
        raio_f = 1.0 - 0.92 * progresso
        angulo = (semente * 6.283185307
                  + fase * (0.22 + 0.55 * progresso)
                  + progresso * 3.6)
        x = cx + rx * raio_f * math.cos(angulo)
        y = cy + ry * raio_f * math.sin(angulo)
        fade = math.sin(progresso * math.pi)
        cintila = 0.65 + 0.35 * math.sin(
            fase * 2.6 + i * 1.71)
        alfa = int(26 + 150 * fade * cintila)
        raio = 1 + (1 if (i % 5 == 0 and fade > 0.55)
                    else 0)
        pontos.append((int(x), int(y), int(raio),
                       int(max(10, min(190, alfa))),
                       cores[i % len(cores)]))
    return pontos


def aneis_wireframe(largura, altura, fase,
                    qualidade="cheio"):
    """Anéis elípticos wireframe do holograma:
    [(rx, ry, alfa, desloc_tracejado), ...] do
    centro pra fora, tracejado andando com a fase
    (cada anel num ritmo — profundidade viva)."""
    largura = max(0, int(largura))
    altura = max(0, int(altura))
    if largura < 80 or altura < 60:
        return []
    cfg = _config(qualidade)
    fase = float(fase or 0.0)
    rx_max = max(30.0, largura / 2.0 - 16)
    ry_max = max(24.0, altura / 2.0 - 12)
    aneis = []
    total = int(cfg["aneis"])
    for i in range(total):
        frac = 0.22 + 0.78 * (i + 1) / float(total)
        pulso = 0.5 + 0.5 * math.sin(
            fase * 1.4 - frac * 5.0)
        aneis.append((
            int(rx_max * frac), int(ry_max * frac),
            int(24 + 42 * pulso),
            float(-((fase * (18 + 10 * i)) % 48))))
    return aneis


def custo_holograma(largura, altura, qualidade="cheio"):
    """Teto de primitivas por quadro (prova de leve):
    scanlines + partículas + anéis num canvas dado."""
    return {
        "scanlines": len(scanlines_vortice(
            largura, altura, 0.0, qualidade)),
        "particulas": len(particulas_vortice(
            largura, altura, 0.0, qualidade)),
        "aneis": len(aneis_wireframe(
            largura, altura, 0.0, qualidade)),
    }
