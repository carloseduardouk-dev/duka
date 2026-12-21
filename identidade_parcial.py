# identidade_parcial.py — Ultron v7.19.9
# Ordem do Senhor (18/12 07:34): reconhecer ele
# mesmo so aparecendo a mao, um pedaco do corpo ou
# uma tatuagem; tatuagem nova entra no registro dele.
#
# Honestidade do desenho:
# - Tatuagem NOVA e sozinha no quadro, sem nenhum
#   contexto, nao tem como saber de quem e na
#   primeira vez: vira desconhecido sustentado e a
#   foto pergunta 1x. Confirmou "sou eu", registra.
# - Tatuagem nova aparecendo junto do rosto dele
#   confirmado (ou na continuidade imediata dele)
#   e registrada SOZINHA como dele, sem perguntar.
# - Depois de registrada, mao/tatuagem/pedaco do
#   corpo reconhecidos em leituras sustentadas
#   ganham o nome dele SEM foto e SEM pergunta
#   (regra das 07:25: reconhecido nao pergunta).
# - So descritor numerico local fica guardado
#   (forma, tom de pele, grade da pele e grade da
#   tinta escura). Nenhuma foto nova e guardada
#   aqui; nada sai do PC.
# - Palpite parcial nunca ensina a si mesmo: so
#   aprende com rosto confirmado, confirmacao do
#   Senhor na foto ou comando "registra minha mao/
#   tatuagem". Negado parecido nao vira ele.
import math
import re
import unicodedata

JANELA_TRILHA_S = 10.0
LEITURAS_NOME = 3
TEMPO_NOME_S = 3.0
SCORE_TATUAGEM = 0.90
SCORE_TATUAGEM_UNICA = 0.96
SCORE_MAO_CORPO = 0.93
MARGEM_NOME = 0.04
MAX_AMOSTRAS = 24


def _num(valor, padrao=0.0):
    try:
        return float(valor)
    except Exception:
        return float(padrao)


def _sem_acento(texto):
    texto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in texto
        if not unicodedata.combining(c)).lower()


# ------------------------------------------------ extracao --
def _reduzir(quadro, max_lado=320):
    """Quadro BGR menor pra leitura leve (olhos sempre
    ligados: degrada a analise, nunca os olhos)."""
    try:
        import numpy as np
        arr = np.asarray(quadro)
        if arr.ndim != 3 or arr.shape[2] < 3:
            return None, 1.0
        altura, largura = arr.shape[:2]
        maior = max(altura, largura)
        passo = 1
        while maior // passo > max_lado:
            passo += 1
        if passo > 1:
            arr = arr[::passo, ::passo]
        return arr[:, :, :3].astype("float32"), \
            1.0 / passo
    except Exception:
        return None, 1.0


def _mascara_pele(arr):
    """Pele em BGR por regra RGB + YCrCb aproximado.
    Serve pra achar mao/braco/pedaco; sozinha nao
    nomeia ninguem (madeira tambem pode parecer)."""
    import numpy as np
    b, g, r = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    maior = np.maximum(np.maximum(r, g), b)
    menor = np.minimum(np.minimum(r, g), b)
    y = 0.299 * r + 0.587 * g + 0.114 * b
    cr = (r - y) * 0.713 + 128.0
    cb = (b - y) * 0.564 + 128.0
    regra_rgb = (
        (r > 80) & (g > 35) & (b > 15)
        & (r > g) & (r > b)
        & ((maior - menor) > 14)
        & (np.abs(r - g) > 10))
    regra_ycrcb = (
        (cr >= 132) & (cr <= 176)
        & (cb >= 74) & (cb <= 130)
        & (y > 45))
    return regra_rgb & regra_ycrcb


def _componentes(mascara):
    """Componentes conexos simples na mascara ja
    reduzida. Devolve [(x, y, w, h, pixels), ...]."""
    altura, largura = mascara.shape
    visto = [[False] * largura for _ in range(altura)]
    componentes = []
    for yy in range(altura):
        linha = mascara[yy]
        for xx in range(largura):
            if not linha[xx] or visto[yy][xx]:
                continue
            pilha = [(xx, yy)]
            visto[yy][xx] = True
            x0 = x1 = xx
            y0 = y1 = yy
            pixels = 0
            while pilha:
                cx, cy = pilha.pop()
                pixels += 1
                x0 = min(x0, cx)
                x1 = max(x1, cx)
                y0 = min(y0, cy)
                y1 = max(y1, cy)
                for nx, ny in ((cx + 1, cy),
                               (cx - 1, cy),
                               (cx, cy + 1),
                               (cx, cy - 1)):
                    if 0 <= nx < largura and \
                            0 <= ny < altura and \
                            mascara[ny][nx] and \
                            not visto[ny][nx]:
                        visto[ny][nx] = True
                        pilha.append((nx, ny))
            componentes.append((
                x0, y0, x1 - x0 + 1, y1 - y0 + 1,
                pixels))
    componentes.sort(key=lambda c: c[4], reverse=True)
    return componentes


def _dilatar(mascara, raio=3):
    """Fecha os cortes que a tinta da tatuagem faz
    na pele: sem isso a mao tatuada vira varios
    pedacinhos e o desenho some do descritor."""
    import numpy as np
    saida = mascara.copy()
    for dy in range(-raio, raio + 1):
        for dx in range(-raio, raio + 1):
            if dx * dx + dy * dy > raio * raio:
                continue
            deslocada = np.zeros_like(mascara)
            y0 = max(0, dy)
            y1 = min(mascara.shape[0],
                     mascara.shape[0] + dy)
            x0 = max(0, dx)
            x1 = min(mascara.shape[1],
                     mascara.shape[1] + dx)
            if y1 <= y0 or x1 <= x0:
                continue
            deslocada[y0:y1, x0:x1] = mascara[
                y0 - dy:y1 - dy, x0 - dx:x1 - dx]
            saida |= deslocada
    return saida


def _tinta_fechada(tinta, pele):
    """Escuro cercado pela pele = tatuagem. Escuro
    ligado a borda do recorte e fundo/sombra."""
    altura, largura = tinta.shape
    atravessa = ~pele
    fora = [[False] * largura for _ in range(altura)]
    pilha = []
    for x in range(largura):
        for y in (0, altura - 1):
            if atravessa[y][x] and not fora[y][x]:
                fora[y][x] = True
                pilha.append((x, y))
    for y in range(altura):
        for x in (0, largura - 1):
            if atravessa[y][x] and not fora[y][x]:
                fora[y][x] = True
                pilha.append((x, y))
    while pilha:
        cx, cy = pilha.pop()
        for nx, ny in ((cx + 1, cy), (cx - 1, cy),
                       (cx, cy + 1), (cx, cy - 1)):
            if 0 <= nx < largura and \
                    0 <= ny < altura and \
                    atravessa[ny][nx] \
                    and not fora[ny][nx]:
                fora[ny][nx] = True
                pilha.append((nx, ny))
    import numpy as np
    return tinta & ~np.asarray(fora)


def _grade(mascara, caixa, lado=8):
    """Ocupacao normalizada lado x lado dentro da
    caixa: desenho da pele/tinta sem guardar imagem."""
    x, y, w, h = [int(v) for v in caixa]
    recorte = mascara[y:y + h, x:x + w]
    saida = []
    for gy in range(lado):
        y0 = int(gy * h / lado)
        y1 = max(y0 + 1, int((gy + 1) * h / lado))
        for gx in range(lado):
            x0 = int(gx * w / lado)
            x1 = max(x0 + 1,
                     int((gx + 1) * w / lado))
            celula = recorte[y0:y1, x0:x1]
            saida.append(round(
                float(celula.mean()) if celula.size
                else 0.0, 4))
    return saida


def extrair(quadro, caixa=None, dica=""):
    """Descritor parcial do maior pedaco de pele do
    quadro (mao/braco/corpo cortado/tatuagem), ou
    None. caixa (x,y,w,h) no quadro original limita
    a busca (ex.: caixa YOLO da pessoa)."""
    arr, escala = _reduzir(quadro)
    if arr is None:
        return None
    try:
        import numpy as np
        altura, largura = arr.shape[:2]
        if caixa:
            try:
                cx, cy, cw, ch = [
                    float(v) * escala for v in caixa[:4]]
                x0 = max(0, int(cx))
                y0 = max(0, int(cy))
                x1 = min(largura, int(cx + cw))
                y1 = min(altura, int(cy + ch))
                if x1 - x0 >= 12 and y1 - y0 >= 12:
                    arr = arr[y0:y1, x0:x1]
                    altura, largura = arr.shape[:2]
            except Exception:
                pass
        pele = _mascara_pele(arr)
        fracao_pele = float(pele.mean())
        if fracao_pele < 0.004 or fracao_pele > 0.72:
            return None
        componentes = _componentes(_dilatar(pele))
        if not componentes:
            return None
        x, y, w, h, _pixels_dilatados = componentes[0]
        pixels = int(pele[y:y + h, x:x + w].sum())
        area_quadro = float(largura * altura)
        area_rel = pixels / area_quadro
        if pixels < 90 or w < 10 or h < 10 or \
                area_rel < 0.003 or area_rel > 0.62:
            return None
        # Segundo pedaco quase igual = pode ser outra
        # pessoa/objeto: nao isola sem chutar.
        if len(componentes) > 1 and \
                componentes[1][4] > \
                0.82 * _pixels_dilatados and \
                not caixa:
            return None
        recorte = arr[y:y + h, x:x + w]
        pele_recorte = pele[y:y + h, x:x + w]
        b, g, r = (recorte[:, :, 0], recorte[:, :, 1],
                   recorte[:, :, 2])
        lum = 0.299 * r + 0.587 * g + 0.114 * b
        maior = np.maximum(np.maximum(r, g), b)
        menor = np.minimum(np.minimum(r, g), b)
        # Tinta: escura, pouco saturada e DENTRO/na
        # borda do pedaco de pele (sombra de fundo
        # longe da pele nao vira tatuagem).
        tinta = _tinta_fechada(
            (lum < 92) & ((maior - menor) < 58)
            & _dilatar(pele_recorte, raio=2),
            pele_recorte)
        # Vizinhanca da pele por grade: tinta so conta
        # em celula que tambem tem pele.
        grade_pele = _grade(pele, (x, y, w, h))
        grade_tinta_bruta = _grade(
            tinta, (0, 0, w, h))
        grade_tinta = []
        for gp, gt in zip(grade_pele,
                          grade_tinta_bruta):
            grade_tinta.append(
                round(gt, 4) if gp > 0.25 else 0.0)
        tinta_rel = float(sum(grade_tinta) /
                          len(grade_tinta))
        tem_tatuagem = tinta_rel >= 0.035 and \
            max(grade_tinta or [0]) >= 0.18
        pele_pixels = recorte[pele_recorte]
        if len(pele_pixels) < 60:
            return None
        media_pele = pele_pixels.mean(axis=0)
        desvio_pele = pele_pixels.std(axis=0)
        proporcao = w / float(h)
        toca_borda = bool(
            x <= 2 or y <= 2 or x + w >= largura - 2
            or y + h >= altura - 2)
        dica = _sem_acento(dica)
        if tem_tatuagem:
            tipo = "tatuagem"
        elif "mao" in dica or (
                0.42 <= proporcao <= 1.9
                and area_rel <= 0.30):
            tipo = "mao"
        elif proporcao < 0.42 or proporcao > 1.9:
            tipo = "braco"
        else:
            tipo = "parcial"
        return {
            "tipo": tipo,
            "tatuagem": bool(tem_tatuagem),
            "proporcao": round(proporcao, 4),
            "area_rel": round(area_rel, 4),
            "preenchimento": round(
                pixels / float(w * h), 4),
            "toca_borda": toca_borda,
            "pele_bgr": [round(float(v) / 255.0, 4)
                         for v in media_pele],
            "pele_desvio": [
                round(float(v) / 255.0, 4)
                for v in desvio_pele],
            "grade_pele": grade_pele,
            "grade_tinta": grade_tinta,
            "tinta_rel": round(tinta_rel, 4),
            "caixa_rel": [
                round(x / largura, 4),
                round(y / altura, 4),
                round(w / largura, 4),
                round(h / altura, 4)],
        }
    except Exception:
        return None


def descritor_valido(desc):
    if not isinstance(desc, dict):
        return None
    try:
        grade_pele = [float(v) for v in
                      desc.get("grade_pele") or []]
        grade_tinta = [float(v) for v in
                       desc.get("grade_tinta") or []]
        pele = [float(v) for v in
                desc.get("pele_bgr") or []]
        if len(grade_pele) != 64 or \
                len(grade_tinta) != 64 or \
                len(pele) != 3:
            return None
        if not all(0 <= v <= 1 for v in
                   grade_pele + grade_tinta + pele):
            return None
        return {
            "tipo": str(desc.get("tipo") or "parcial"),
            "tatuagem": bool(desc.get("tatuagem")),
            "proporcao": round(_num(
                desc.get("proporcao")), 4),
            "area_rel": round(_num(
                desc.get("area_rel")), 4),
            "preenchimento": round(_num(
                desc.get("preenchimento")), 4),
            "toca_borda": bool(
                desc.get("toca_borda")),
            "pele_bgr": [round(v, 4) for v in pele],
            "pele_desvio": [
                round(_num(v), 4) for v in
                (desc.get("pele_desvio") or [0, 0, 0])],
            "grade_pele": [round(v, 4)
                           for v in grade_pele],
            "grade_tinta": [round(v, 4)
                            for v in grade_tinta],
            "tinta_rel": round(_num(
                desc.get("tinta_rel")), 4),
            "caixa_rel": [
                round(_num(v), 4) for v in
                (desc.get("caixa_rel")
                 or [0, 0, 0, 0])],
        }
    except Exception:
        return None


def _cosseno(a, b):
    if not a or not b or len(a) != len(b):
        return 0.0
    produto = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na <= 0 or nb <= 0:
        return 0.0
    return max(0.0, min(1.0, produto / (na * nb)))


def _perto(a, b, tolerancia):
    return max(0.0, 1.0 - abs(float(a) - float(b)) /
               float(tolerancia))


def semelhanca(desc, amostra):
    """0..1. Tatuagem manda no desenho da tinta;
    mao/corpo manda forma+pele+grade. Tipo muito
    diferente (mao x braco longo) derruba o score."""
    desc = descritor_valido(desc)
    amostra = descritor_valido(amostra)
    if not desc or not amostra:
        return 0.0
    forma = (
        0.55 * _perto(desc["proporcao"],
                      amostra["proporcao"], 0.55)
        + 0.45 * _perto(desc["preenchimento"],
                        amostra["preenchimento"], 0.45))
    pele = sum(
        _perto(a, b, 0.20) for a, b in zip(
            desc["pele_bgr"], amostra["pele_bgr"])
    ) / 3.0
    grade_pele = _cosseno(desc["grade_pele"],
                          amostra["grade_pele"])
    if desc["tatuagem"] and amostra["tatuagem"]:
        tinta = _cosseno(desc["grade_tinta"],
                         amostra["grade_tinta"])
        quantidade_tinta = _perto(
            desc["tinta_rel"], amostra["tinta_rel"],
            0.16)
        score = (0.42 * tinta
                 + 0.13 * quantidade_tinta
                 + 0.18 * grade_pele
                 + 0.15 * forma
                 + 0.12 * pele)
    elif desc["tatuagem"] != amostra["tatuagem"]:
        # Um tem tinta e o outro nao: pode ser angulo,
        # mas nao prova identidade sozinho.
        score = (0.38 * grade_pele + 0.34 * forma
                 + 0.28 * pele) * 0.82
    else:
        score = (0.40 * grade_pele + 0.35 * forma
                 + 0.25 * pele)
    if desc["tipo"] != amostra["tipo"] and \
            "tatuagem" not in (desc["tipo"],
                               amostra["tipo"]):
        score *= 0.92
    return round(max(0.0, min(1.0, score)), 4)


def movimento_entre(desc_a, desc_b):
    """Movimento real do parcial entre leituras.
    Mobília parada (estante de madeira + objetos
    escuros, print 18/12 07:48) fica no mesmo
    lugar; mão/tatuagem de pessoa mexe, entra ou
    muda de tamanho. Sem caixa comparável, False."""
    a = descritor_valido(desc_a)
    b = descritor_valido(desc_b)
    if not a or not b:
        return False
    ca = a.get("caixa_rel") or []
    cb = b.get("caixa_rel") or []
    if len(ca) < 4 or len(cb) < 4 or \
            not ca[2] or not cb[2]:
        return False
    centro_a = (ca[0] + ca[2] / 2.0,
                ca[1] + ca[3] / 2.0)
    centro_b = (cb[0] + cb[2] / 2.0,
                cb[1] + cb[3] / 2.0)
    desloc = math.hypot(centro_b[0] - centro_a[0],
                        centro_b[1] - centro_a[1])
    area_a = max(0.0001, ca[2] * ca[3])
    area_b = max(0.0001, cb[2] * cb[3])
    mudanca_area = abs(area_b - area_a) / area_a
    return desloc >= 0.012 or mudanca_area >= 0.10


# ------------------------------------------------ perfil --
def _perfil(cfg, nome, criar=False):
    perfis = cfg.get("identidade_parcial")
    if not isinstance(perfis, dict):
        perfis = {}
        if criar:
            cfg["identidade_parcial"] = perfis
    chave = _sem_acento(nome).strip()
    perfil = perfis.get(chave)
    if not isinstance(perfil, dict):
        perfil = {"nome": nome, "amostras": [],
                  "total": 0, "fontes": {}}
        if criar:
            perfis[chave] = perfil
    return perfil


def aprender(cfg, desc, nome="Carlos", fonte="",
             comodo="", agora_ts=None):
    """Guarda amostra numerica. Quem chama garante a
    fonte confiavel (rosto/confirmacao/comando)."""
    desc = descritor_valido(desc)
    nome = " ".join(str(nome or "").split()).strip()
    if not desc or not nome:
        return {"aprendido": False, "amostras": 0}
    perfil = _perfil(cfg, nome, criar=True)
    amostras = [a for a in perfil.get("amostras") or []
                if descritor_valido(a)]
    nova = True
    for amostra in amostras:
        if semelhanca(desc, amostra) >= 0.985:
            nova = False
            break
    if nova:
        amostras.append(desc)
        amostras = amostras[-MAX_AMOSTRAS:]
    perfil["amostras"] = amostras
    perfil["total"] = int(perfil.get("total") or 0) + 1
    fontes = dict(perfil.get("fontes") or {})
    if fonte:
        fontes[str(fonte)] = int(
            fontes.get(str(fonte)) or 0) + 1
    perfil["fontes"] = fontes
    if comodo:
        comodos = dict(perfil.get("comodos") or {})
        comodos[str(comodo)] = int(
            comodos.get(str(comodo)) or 0) + 1
        perfil["comodos"] = comodos
    if agora_ts:
        perfil["atualizado_em"] = float(agora_ts)
    return {"aprendido": True, "novo": nova,
            "nome": nome, "tipo": desc["tipo"],
            "tatuagem": desc["tatuagem"],
            "amostras": len(amostras),
            "total": perfil["total"]}


def registrar_negado(cfg, desc, agora_ts):
    desc = descritor_valido(desc)
    if not desc:
        return False
    negados = [n for n in
               cfg.get("identidade_parcial_negados")
               or [] if isinstance(n, dict)
               and descritor_valido(n.get("desc"))]
    negados.append({"ts": float(agora_ts),
                    "desc": desc})
    cfg["identidade_parcial_negados"] = negados[-20:]
    return True


def semelhante_negado(cfg, desc, agora_ts,
                      janela_s=6 * 3600):
    for negado in cfg.get(
            "identidade_parcial_negados") or []:
        if not isinstance(negado, dict):
            continue
        if not (0 <= float(agora_ts)
                - _num(negado.get("ts")) <= janela_s):
            continue
        if semelhanca(desc, negado.get("desc")) >= 0.90:
            return True
    return False


def _candidatos(cfg, desc):
    desc = descritor_valido(desc)
    perfis = (cfg or {}).get("identidade_parcial") or {}
    if not desc or not isinstance(perfis, dict):
        return []
    candidatos = []
    for perfil in perfis.values():
        if not isinstance(perfil, dict):
            continue
        amostras = [a for a in
                    perfil.get("amostras") or []
                    if descritor_valido(a)]
        if not amostras:
            continue
        scores = sorted(
            (semelhanca(desc, a) for a in amostras),
            reverse=True)
        score = scores[0]
        if len(scores) > 1:
            score = 0.78 * scores[0] + 0.22 * scores[1]
        candidatos.append({
            "nome": str(perfil.get("nome") or ""),
            "score": round(score, 4),
            "melhor": scores[0],
            "amostras": len(amostras),
            "total": int(perfil.get("total") or 0),
            "tipo": desc["tipo"],
            "tatuagem": desc["tatuagem"],
        })
    candidatos = [c for c in candidatos if c["nome"]]
    candidatos.sort(key=lambda c: c["score"],
                    reverse=True)
    return candidatos


def reconhecer(cfg, desc):
    """Melhor dono do parcial, ou None. Uma amostra
    so nomeia tatuagem praticamente igual; mao/
    corpo pede repeticao no perfil ou score altissimo
    sustentado (quem chama conta as leituras)."""
    desc = descritor_valido(desc)
    if not desc:
        return None
    candidatos = _candidatos(cfg, desc)
    if not candidatos:
        return None
    melhor = candidatos[0]
    if len(candidatos) > 1 and \
            melhor["score"] - candidatos[1]["score"] \
            < MARGEM_NOME:
        return None
    if desc["tatuagem"]:
        limiar = SCORE_TATUAGEM if \
            melhor["amostras"] >= 2 else \
            SCORE_TATUAGEM_UNICA
    else:
        limiar = SCORE_MAO_CORPO if \
            melhor["amostras"] >= 2 else 0.96
    if melhor["score"] < limiar:
        return None
    return melhor


def reconhecer_combinado_cortado(
        cfg, descricoes, celular_presente=None,
        movimento=False, pessoa_yolo=False):
    """Pessoa cortada na borda/perto (sala 19/12
    05:27: tronco/braco/tatuagem do Senhor viraram
    desconhecido). Tenta o melhor parcial entre as
    leituras; abaixo do limiar normal so nomeia com
    TODOS os sinais juntos: tatuagem conhecida com
    >=2 amostras e score >=0,86 com margem, celular
    dele na rede, parcial mexendo e YOLO pessoa no
    quadro. Sem um sinal, nao chuta."""
    descricoes = [d for d in (descricoes or [])
                  if descritor_valido(d)]
    for desc in descricoes:
        achado = reconhecer(cfg, desc)
        if achado:
            return dict(achado, combinado=False)
    if not (celular_presente is True and movimento
            and pessoa_yolo):
        return None
    melhor = None
    for desc in descricoes:
        if not desc.get("tatuagem") or not desc.get(
                "toca_borda"):
            continue
        candidatos = _candidatos(cfg, desc)
        if not candidatos:
            continue
        cand = candidatos[0]
        if len(candidatos) > 1 and \
                cand["score"] - candidatos[1]["score"] \
                < MARGEM_NOME:
            continue
        if cand["amostras"] >= 2 and \
                cand["score"] >= 0.86 and (
                melhor is None
                or cand["score"] > melhor["score"]):
            melhor = cand
    if melhor:
        return dict(melhor, combinado=True)
    return None

def resumo(cfg):
    perfil = _perfil(cfg or {}, "Carlos")
    amostras = [a for a in perfil.get("amostras") or []
                if descritor_valido(a)]
    tatuagens = sum(1 for a in amostras
                    if a.get("tatuagem"))
    maos = sum(1 for a in amostras
               if a.get("tipo") == "mao")
    if not amostras:
        return ("Ainda não registrei sua mão nem sua "
                "tatuagem, Senhor. Mostra pra câmera e "
                "diz 'registra minha mão' ou 'registra "
                "minha tatuagem'; ou aparece com o "
                "rosto que eu aprendo sozinho. Depois, "
                "só a mão já me diz que é você.")
    return ("Já conheço você pelo parcial, Senhor: "
            "%d amostra(s) guardada(s), %d de "
            "tatuagem e %d de mão. Reconhecido assim, "
            "não pergunto mais — foto só pra "
            "desconhecido. Tatuagem nova junto do seu "
            "rosto eu registro sozinho."
            % (len(amostras), tatuagens, maos))


# ------------------------------------------------ comandos --
def reconhecer_comando(texto):
    t = " ".join(_sem_acento(texto).split()).strip(
        " .!?")
    if not t or t.startswith(("nao ", "nunca ")):
        return None
    m = re.fullmatch(
        r"(?:registra|registrar|cadastra|cadastrar|"
        r"aprende|aprender|guarda|guardar) "
        r"(?:a |o )?(?:minha |meu )?"
        r"(mao|tatuagem|braco|corpo parcial)", t)
    if m:
        return {"tipo": "registrar_parcial",
                "alvo": m.group(1)}
    if re.search(r"\b(testa|testar|tenta|tentar)\b", t) \
            and re.search(
                r"\b(mao|tatuagem|parcial)\b", t):
        return {"tipo": "teste_parcial"}
    if re.search(r"\b(mao|tatuagem)\b", t) and \
            re.search(
                r"\b(reconhece|sabe|aprendeu|"
                r"aprendendo|registrou|conhece)\b", t):
        return {"tipo": "identidade_parcial"}
    return None


def pedir_registro(cfg, alvo, agora_ts):
    cfg["registrar_parcial_ate"] = float(agora_ts) + 120
    cfg["registrar_parcial_alvo"] = str(alvo or "")
    cfg.pop("trilha_parcial", None)
    return {"ate": cfg["registrar_parcial_ate"],
            "alvo": cfg["registrar_parcial_alvo"]}


def pedir_teste(cfg, agora_ts):
    cfg["teste_parcial_ate"] = float(agora_ts) + 120
    cfg["teste_identidade_ate"] = float(agora_ts) + 120
    cfg.pop("trilha_parcial", None)
    return {"ate": cfg["teste_parcial_ate"]}


# ------------------------------------------------ fusao --
def fundir(cfg, entradas, agora_ts,
           celular_presente=None, comodo="quarto"):
    """Aplica parcial nas leituras do quadro.

    - Rosto do Senhor confirmado + parcial no mesmo
      quadro: aprende sozinho (tatuagem nova inclusa).
    - Comando de registro aberto + parcial
      sustentado: aprende como Senhor.
    - Parcial conhecido sustentado: vira pessoa com
      nome e certeza alta (sem foto/pergunta).
    - Parcial desconhecido sustentado: vira pessoa
      sem nome com descritor na entrada, pra foto
      de confirmacao guardar e a resposta ensinar.
    Devolve (entradas, estado)."""
    entradas = [dict(e) if isinstance(e, dict) else e
                for e in (entradas or [])]
    estado = {"nome": "", "certeza_alta": False,
              "fontes": [], "score": 0.0,
              "tipo": "", "aprendido": False}
    parciais = [e for e in entradas
                if isinstance(e, dict)
                and descritor_valido(
                    e.get("descritor_parcial"))]
    if not parciais:
        # Sem parcial agora, trilha velha nao nomeia
        # depois; registro pedido continua valendo.
        trilha = cfg.get("trilha_parcial") or {}
        if agora_ts - _num(trilha.get("ultima_ts")) \
                > JANELA_TRILHA_S:
            cfg.pop("trilha_parcial", None)
        return entradas, estado
    # Mais de um parcial isolado = ambiguo: nao nomeia
    # nem aprende por cima de outra pessoa.
    if len(parciais) > 1:
        cfg.pop("trilha_parcial", None)
        return entradas, estado
    entrada = parciais[0]
    desc = descritor_valido(
        entrada.get("descritor_parcial"))
    estado["tipo"] = desc["tipo"]
    nomeados = [e for e in entradas
                if isinstance(e, dict)
                and e.get("reconhecido")
                and str(e.get("nome") or "").strip()
                and e.get("confianca") is not None]
    outros_nomeados = [
        e for e in nomeados
        if _sem_acento(e.get("nome")).strip()
        != "carlos"]
    carlos_rosto = any(
        _sem_acento(e.get("nome")).strip() == "carlos"
        for e in nomeados)
    # Trilha sustentada do mesmo parcial.
    trilha = cfg.get("trilha_parcial") or {}
    if trilha.get("desc") and \
            0 <= agora_ts - _num(trilha.get("ultima_ts")) \
            <= JANELA_TRILHA_S and \
            semelhanca(desc, trilha.get("desc")) >= 0.88:
        leituras = int(trilha.get("leituras") or 1) + 1
        primeira = _num(trilha.get("primeira_ts"),
                        agora_ts)
        # Mobília parada não se mexe: movimento em
        # qualquer leitura da trilha prova pessoa.
        mexeu = bool(trilha.get("mexeu")) or \
            movimento_entre(
                trilha.get("primeiro_desc")
                or trilha.get("desc"), desc)
        primeiro_desc = trilha.get(
            "primeiro_desc") or trilha.get("desc")
    else:
        leituras = 1
        primeira = agora_ts
        mexeu = False
        primeiro_desc = desc
    cfg["trilha_parcial"] = {
        "desc": desc, "leituras": leituras,
        "primeira_ts": primeira,
        "ultima_ts": float(agora_ts),
        "comodo": comodo, "mexeu": mexeu,
        "primeiro_desc": primeiro_desc}
    sustentado = leituras >= LEITURAS_NOME and \
        agora_ts - primeira >= TEMPO_NOME_S
    # Aprende sozinho com o rosto dele confirmado e
    # ninguem mais nomeado disputando o parcial.
    if carlos_rosto and not outros_nomeados:
        resultado = aprender(
            cfg, desc, nome="Carlos",
            fonte="rosto_confirmado", comodo=comodo,
            agora_ts=agora_ts)
        estado.update(nome="Carlos",
                      certeza_alta=True,
                      fontes=["rosto", "parcial"],
                      aprendido=bool(
                          resultado.get("aprendido")),
                      score=1.0)
        return entradas, estado
    # Registro pedido por ele: parcial sustentado
    # vira amostra dele, mesmo sem rosto.
    if agora_ts <= _num(cfg.get(
            "registrar_parcial_ate")) and sustentado \
            and not outros_nomeados:
        resultado = aprender(
            cfg, desc, nome="Carlos",
            fonte="comando_registro", comodo=comodo,
            agora_ts=agora_ts)
        cfg.pop("registrar_parcial_ate", None)
        cfg.pop("registrar_parcial_alvo", None)
        entrada.update({
            "nome": "Carlos", "reconhecido": True,
            "pessoa": True, "corpo": True,
            "confirmado": True,
            "identidade_corpo_certeza_alta": True,
            "fontes_identidade": ["parcial_registrado"],
        })
        estado.update(nome="Carlos",
                      certeza_alta=True,
                      fontes=["parcial_registrado"],
                      aprendido=bool(
                          resultado.get("aprendido")),
                      score=1.0)
        return entradas, estado
    if outros_nomeados:
        return entradas, estado
    if semelhante_negado(cfg, desc, agora_ts):
        estado["negado_recente"] = True
        return entradas, estado
    achado = reconhecer(cfg, desc)
    if achado:
        estado["score"] = achado["score"]
    # Nome pelo parcial: sustentado sempre; celular
    # junto encurta pra 2 leituras em tatuagem forte.
    nomeia = bool(achado and (
        sustentado or (
            celular_presente is True
            and desc["tatuagem"]
            and leituras >= 2
            and achado["score"] >= 0.95)))
    if nomeia:
        entrada.update({
            "nome": achado["nome"],
            "reconhecido": True,
            "pessoa": True, "corpo": True,
            "confirmado": True,
            "identidade_corpo_certeza_alta": True,
            "fontes_identidade": [
                "tatuagem" if desc["tatuagem"]
                else "parcial"],
            "score_parcial": achado["score"],
        })
        estado.update(
            nome=achado["nome"], certeza_alta=True,
            fontes=entrada["fontes_identidade"],
            score=achado["score"])
        return entradas, estado
    # Desconhecido: so vira pessoa sem nome quando
    # sustentado E mexendo (ou teste/registro pedido
    # pelo Senhor). Parcial parado sem rosto/YOLO e
    # mobília (estante virou "tatuagem" 07:48): nao
    # conta, nao fotografa, nao pergunta. Conhecido
    # acima nomeia mesmo parado, sem foto.
    pedido = agora_ts <= max(
        _num(cfg.get("teste_parcial_ate")),
        _num(cfg.get("registrar_parcial_ate")))
    if sustentado and (mexeu or pedido):
        entrada.update({
            "nome": "", "reconhecido": False,
            "pessoa": True, "corpo": True,
            "confirmado": True,
            "parcial_desconhecido": True,
        })
    else:
        entrada.update({
            "nome": "", "reconhecido": False,
            "pessoa": True, "corpo": True,
            "confirmado": False,
            "parcial_candidato": True,
        })
    return entradas, estado
