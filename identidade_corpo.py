# identidade_corpo.py — Ultron v7.19.0
# Reconhecer o Senhor de costas sem inventar nome:
# 1) corpo (proporcao/altura/ombros na caixa fixa);
# 2) jeito de andar (ritmo, velocidade e balanco da
#    caixa ao longo de leituras seguidas);
# 3) continuidade (rosto confirmado vira a mesma
#    pessoa ao virar de costas, no mesmo episodio);
# 4) celular dele presente na rede como confirmacao.
# Nome so com certeza alta: continuidade fresca de
# rosto confirmado OU corpo+andar fortes com celular
# junto. Sinal sozinho = pessoa sem nome, como sempre.
# v7.19.0 confirmacao por foto: sem certeza, foto so
# pro Telegram pareado perguntando "e voce, Senhor?";
# sim do dono ensina corpo/andar, nao guarda negado e
# nao pergunta de novo pra corpo parecido por horas.
# Negou: estranho nao registra; conhecido com nome
# guarda perfil proprio, nome so com repeticao forte.
import math

JANELA_CONTINUIDADE_S = 20.0
AMOSTRAS_MINIMAS = 12
LEITURAS_ANDAR_MINIMAS = 4
TEMPO_ANDAR_MINIMO_S = 3.0
SCORE_CORPO_MINIMO = 0.88
SCORE_ANDAR_MINIMO = 0.82


def _num(valor, padrao=0.0):
    try:
        return float(valor)
    except Exception:
        return float(padrao)


def assinatura(entrada):
    """Medidas normalizadas da caixa do corpo, ou None.
    Camera fixa: altura/largura relativas e proporcao
    (ombros proxy) sao comparaveis entre leituras."""
    if not isinstance(entrada, dict):
        return None
    caixa = entrada.get("caixa")
    tamanho = entrada.get("quadro_tamanho")
    if not caixa or not tamanho:
        return None
    try:
        x, y, w, h = [float(v) for v in caixa[:4]]
        largura_q, altura_q = [float(v) for v in tamanho[:2]]
    except Exception:
        return None
    if min(w, h, largura_q, altura_q) <= 0:
        return None
    return {
        "altura_rel": h / altura_q,
        "largura_rel": w / largura_q,
        "proporcao": w / h,
        "centro_x": (x + w / 2.0) / largura_q,
        "centro_y": (y + h / 2.0) / altura_q,
        "topo_rel": y / altura_q,
    }


def _score_medida(atual, media, tolerancia):
    if media is None:
        return None
    erro = abs(float(atual) - float(media))
    return max(0.0, 1.0 - erro / float(tolerancia))


def score_corpo(assin, perfil):
    if not assin or not isinstance(perfil, dict):
        return 0.0
    partes = []
    for chave, tol, peso in (
            ("proporcao", 0.16, 0.45),
            ("altura_rel", 0.22, 0.30),
            ("largura_rel", 0.16, 0.25)):
        score = _score_medida(
            assin.get(chave), perfil.get(chave), tol)
        if score is None:
            return 0.0
        partes.append(score * peso)
    return round(sum(partes), 4)


def caracteristicas_andar(historico):
    """Ritmo do andar a partir de assinaturas com ts:
    velocidade do centro, balanco vertical (bob) e
    cadencia aproximada pelos picos do topo da caixa."""
    pontos = [p for p in (historico or [])
              if isinstance(p, dict) and p.get("assin")]
    if len(pontos) < 2:
        return None
    duracao = _num(pontos[-1].get("ts")) - \
        _num(pontos[0].get("ts"))
    if duracao <= 0:
        return None
    distancia = 0.0
    topos = []
    for anterior, atual in zip(pontos, pontos[1:]):
        a, b = anterior["assin"], atual["assin"]
        distancia += math.hypot(
            b["centro_x"] - a["centro_x"],
            b["centro_y"] - a["centro_y"])
        topos.append(b["topo_rel"])
    media_topo = sum(topos) / len(topos)
    balanco = math.sqrt(
        sum((v - media_topo) ** 2 for v in topos)
        / len(topos))
    picos = 0
    for i in range(1, len(topos) - 1):
        if topos[i] < topos[i - 1] and \
                topos[i] <= topos[i + 1]:
            picos += 1
    return {
        "velocidade": distancia / duracao,
        "balanco": balanco,
        "cadencia": (picos / duracao) if picos else 0.0,
        "duracao_s": duracao,
        "leituras": len(pontos),
    }


def score_andar(atual, perfil):
    if not atual or not isinstance(perfil, dict):
        return 0.0
    if int(atual.get("leituras") or 0) < \
            LEITURAS_ANDAR_MINIMAS or \
            _num(atual.get("duracao_s")) < \
            TEMPO_ANDAR_MINIMO_S:
        return 0.0
    partes = []
    for chave, tol, peso in (
            ("velocidade", 0.10, 0.40),
            ("balanco", 0.025, 0.35),
            ("cadencia", 0.8, 0.25)):
        score = _score_medida(
            atual.get(chave), perfil.get(chave), tol)
        if score is None:
            return 0.0
        partes.append(score * peso)
    return round(sum(partes), 4)


def _aprender(perfil, assin, andar):
    perfil = dict(perfil or {})
    amostras = int(perfil.get("amostras") or 0)
    peso = min(amostras, 60)
    for chave in ("altura_rel", "largura_rel", "proporcao"):
        media = perfil.get(chave)
        perfil[chave] = (
            float(assin[chave]) if media is None else
            (float(media) * peso + float(assin[chave]))
            / (peso + 1))
    perfil["amostras"] = amostras + 1
    if andar and int(andar.get("leituras") or 0) >= \
            LEITURAS_ANDAR_MINIMAS:
        amostras_andar = int(
            perfil.get("amostras_andar") or 0)
        peso_andar = min(amostras_andar, 40)
        for chave in ("velocidade", "balanco", "cadencia"):
            media = perfil.get(chave)
            perfil[chave] = (
                float(andar[chave]) if media is None else
                (float(media) * peso_andar
                 + float(andar[chave]))
                / (peso_andar + 1))
        perfil["amostras_andar"] = amostras_andar + 1
    return perfil


def _rosto_certeza_alta(entrada, agora_ts):
    if not entrada.get("reconhecido") or \
            not str(entrada.get("nome") or "").strip():
        return False
    if entrada.get("confianca") is None:
        return False
    try:
        import rosto as _rosto
        return not _rosto.nome_barrado(
            entrada.get("nome"), entrada.get("confianca"),
            agora=agora_ts,
            brilho=entrada.get("brilho_rosto"),
            qualidade_boa=entrada.get("qualidade_boa"))
    except Exception:
        return False


def _pessoas(entradas):
    return [e for e in entradas if isinstance(e, dict)
            and (e.get("rosto") or e.get("corpo")
                 or e.get("pessoa")
                 or e.get("reconhecido"))
            and e.get("confirmado") is not False
            and not e.get("parcial")]


def fundir(cfg, entradas, agora_ts, celular_presente=None):
    """Transforma corpo sem nome em Carlos somente com
    certeza alta. Muta cfg (perfil/trilha) pra persistir
    no config dos olhos. Devolve (entradas, estado)."""
    entradas = [dict(e) if isinstance(e, dict) else e
                for e in (entradas or [])]
    estado = {"nome": "", "certeza_alta": False,
              "fontes": [], "score_corpo": 0.0,
              "score_andar": 0.0,
              "celular_presente": celular_presente,
              "amostras": 0}
    pessoas = _pessoas(entradas)
    corpos = [e for e in pessoas if e.get("corpo")
              and assinatura(e)]
    nomeados = [e for e in pessoas
                if _rosto_certeza_alta(e, agora_ts)]
    perfil = dict(cfg.get("identidade_corpo") or {})
    estado["amostras"] = int(perfil.get("amostras") or 0)
    historico = [p for p in
                 (cfg.get("trilha_corpo_historico") or [])
                 if isinstance(p, dict)
                 and agora_ts - _num(p.get("ts")) <= 30]
    # Aprende somente com rosto confirmado (nunca com
    # palpite do proprio corpo: isso se auto-confirmaria).
    if len(pessoas) == 1 and nomeados and corpos:
        dono = next((e for e in nomeados
                     if str(e.get("nome")).strip().lower()
                     == "carlos"), None)
        if dono is not None:
            assin = assinatura(corpos[0])
            historico.append({"ts": agora_ts,
                              "assin": assin})
            historico = historico[-16:]
            andar = caracteristicas_andar(historico)
            perfil = _aprender(perfil, assin, andar)
            cfg["identidade_corpo"] = perfil
            cfg["trilha_corpo_historico"] = historico
            cfg["trilha_identidade"] = {
                "nome": "Carlos", "ultima_ts": agora_ts,
                "assin": assin, "fonte": "rosto"}
            estado.update(nome="Carlos",
                          certeza_alta=True,
                          fontes=["rosto", "corpo"],
                          amostras=perfil["amostras"])
            return entradas, estado
    if nomeados:
        # Outra pessoa confirmada quebra a continuidade.
        cfg.pop("trilha_identidade", None)
        return entradas, estado
    if len(pessoas) != 1 or len(corpos) != 1:
        if len(pessoas) != 1:
            cfg.pop("trilha_identidade", None)
            cfg["trilha_corpo_historico"] = []
        return entradas, estado
    corpo = corpos[0]
    assin = assinatura(corpo)
    historico.append({"ts": agora_ts, "assin": assin})
    historico = historico[-16:]
    cfg["trilha_corpo_historico"] = historico
    andar = caracteristicas_andar(historico)
    s_corpo = score_corpo(assin, perfil)
    s_andar = score_andar(andar, perfil)
    estado.update(score_corpo=s_corpo,
                  score_andar=s_andar)
    trilha = cfg.get("trilha_identidade") or {}
    fontes = []
    if trilha.get("nome") == "Carlos" and \
            0 <= agora_ts - _num(trilha.get("ultima_ts")) \
            <= JANELA_CONTINUIDADE_S:
        anterior = trilha.get("assin") or {}
        distancia = math.hypot(
            assin["centro_x"] - _num(anterior.get("centro_x")),
            assin["centro_y"] - _num(anterior.get("centro_y")))
        dt = agora_ts - _num(trilha.get("ultima_ts"))
        if distancia <= 0.35 + 0.08 * dt:
            fontes = ["continuidade"]
    if not fontes:
        conhecido = reconhecer_conhecido(cfg, assin, andar)
        if conhecido:
            corpo.update({
                "nome": conhecido["nome"],
                "reconhecido": True,
                "identidade_corpo_certeza_alta": True,
                "fontes_identidade": ["corpo_conhecido"],
                "score_corpo": conhecido["score_corpo"],
                "score_andar": conhecido["score_andar"],
            })
            cfg["trilha_identidade"] = {
                "nome": conhecido["nome"],
                "ultima_ts": agora_ts,
                "assin": assin,
                "fonte": "corpo_conhecido"}
            estado.update(
                nome=conhecido["nome"], certeza_alta=True,
                fontes=["corpo_conhecido"],
                score_corpo=conhecido["score_corpo"],
                score_andar=conhecido["score_andar"])
            return entradas, estado
    if not fontes and semelhante_negado(cfg, assin, agora_ts):
        estado["negado_recente"] = True
        return entradas, estado
    if not fontes and celular_presente is True and \
            int(perfil.get("amostras") or 0) >= \
            AMOSTRAS_MINIMAS and \
            int(perfil.get("amostras_andar") or 0) >= 3 and \
            s_corpo >= SCORE_CORPO_MINIMO and \
            s_andar >= SCORE_ANDAR_MINIMO:
        fontes = ["corpo", "andar", "celular"]
    if not fontes:
        return entradas, estado
    corpo.update({
        "nome": "Carlos", "reconhecido": True,
        "identidade_corpo_certeza_alta": True,
        "fontes_identidade": fontes,
        "score_corpo": s_corpo,
        "score_andar": s_andar,
    })
    cfg["trilha_identidade"] = {
        "nome": "Carlos", "ultima_ts": agora_ts,
        "assin": assin, "fonte": fontes[0]}
    estado.update(nome="Carlos", certeza_alta=True,
                  fontes=fontes)
    return entradas, estado


def resumo(cfg):
    perfil = (cfg or {}).get("identidade_corpo") or {}
    amostras = int(perfil.get("amostras") or 0)
    andar = int(perfil.get("amostras_andar") or 0)
    if amostras >= AMOSTRAS_MINIMAS and andar >= 3:
        return ("Já aprendi seu corpo e seu jeito de "
                "andar, Senhor. De costas, só digo que é "
                "você com continuidade do rosto ou corpo, "
                "andar e celular juntos.")
    return ("Tô aprendendo seu corpo e seu jeito de "
            "andar quando vejo seu rosto confirmado, "
            "Senhor (%d amostras). Enquanto isso, de "
            "costas só confirmo pela continuidade; sem "
            "certeza, é pessoa sem nome." % amostras)


def _assinatura_valida(assin):
    if not isinstance(assin, dict):
        return None
    saida = {}
    for chave in ("altura_rel", "largura_rel",
                  "proporcao", "centro_x", "centro_y",
                  "topo_rel"):
        try:
            valor = float(assin.get(chave))
        except Exception:
            return None
        if not (0 < valor < 3):
            return None
        saida[chave] = round(valor, 6)
    return saida


def aprender_confirmado(cfg, assin, andar=None,
                        agora_ts=None):
    """Dono confirmou pela foto: ensina corpo/andar sem
    precisar do rosto. So assinatura numerica fica."""
    assin = _assinatura_valida(assin)
    if not assin:
        return {"aprendido": False, "amostras": int(
            (cfg.get("identidade_corpo") or {}).get(
                "amostras") or 0)}
    perfil = _aprender(
        dict(cfg.get("identidade_corpo") or {}),
        assin, andar if isinstance(andar, dict) else None)
    cfg["identidade_corpo"] = perfil
    if agora_ts:
        cfg["trilha_identidade"] = {
            "nome": "Carlos", "ultima_ts": float(agora_ts),
            "assin": assin, "fonte": "confirmacao_foto"}
    return {"aprendido": True,
            "amostras": int(perfil.get("amostras") or 0),
            "amostras_andar": int(
                perfil.get("amostras_andar") or 0)}


def registrar_conhecido(cfg, nome, assin, andar=None,
                        agora_ts=None):
    """Senhor negou ser ele e registrou um conhecido:
    guarda perfil numerico de corpo/andar com o nome
    dito. Nao ensina o perfil do dono nem guarda foto."""
    nome = " ".join(str(nome or "").split()).strip()
    assin = _assinatura_valida(assin)
    if not nome or nome.lower() in ("carlos", "duda", "senhor"):
        return {"registrado": False, "nome": nome,
                "amostras": 0}
    conhecidos = cfg.get("pessoas_conhecidas_corpo")
    if not isinstance(conhecidos, dict):
        conhecidos = {}
    chave = nome.lower()
    perfil = dict(conhecidos.get(chave) or {})
    if assin:
        perfil = _aprender(
            perfil, assin,
            andar if isinstance(andar, dict) else None)
    perfil["nome"] = nome
    if agora_ts:
        perfil.setdefault("registrado_em", float(agora_ts))
        perfil["atualizado_em"] = float(agora_ts)
    conhecidos[chave] = perfil
    cfg["pessoas_conhecidas_corpo"] = conhecidos
    return {"registrado": True, "nome": nome,
            "amostras": int(perfil.get("amostras") or 0),
            "amostras_andar": int(
                perfil.get("amostras_andar") or 0)}


def reconhecer_conhecido(cfg, assin, andar=None):
    """Conhecido registrado so ganha nome com corpo
    quase igual e andar forte (ou varias amostras e
    corpo praticamente identico), sem empate."""
    assin = _assinatura_valida(assin)
    conhecidos = (cfg or {}).get(
        "pessoas_conhecidas_corpo") or {}
    if not assin or not isinstance(conhecidos, dict):
        return None
    candidatos = []
    for perfil in conhecidos.values():
        if not isinstance(perfil, dict):
            continue
        nome = str(perfil.get("nome") or "").strip()
        if not nome:
            continue
        s_corpo = score_corpo(assin, perfil)
        s_andar = score_andar(andar, perfil)
        amostras = int(perfil.get("amostras") or 0)
        forte = (
            amostras >= 2 and s_corpo >= 0.96
            and s_andar >= 0.90)
        repetido = (
            amostras >= 3 and s_corpo >= 0.985)
        if forte or repetido:
            candidatos.append({
                "nome": nome,
                "score_corpo": s_corpo,
                "score_andar": s_andar,
                "amostras": amostras})
    candidatos.sort(
        key=lambda c: (c["score_corpo"]
                       + c["score_andar"]),
        reverse=True)
    if not candidatos:
        return None
    if len(candidatos) > 1:
        primeiro = (candidatos[0]["score_corpo"]
                    + candidatos[0]["score_andar"])
        segundo = (candidatos[1]["score_corpo"]
                   + candidatos[1]["score_andar"])
        if primeiro - segundo < 0.03:
            return None
    return candidatos[0]


def registrar_negado(cfg, assin, agora_ts):
    """Dono negou pela foto: guarda so a assinatura
    numerica pra nao nomear/perguntar de novo igual."""
    assin = _assinatura_valida(assin)
    if not assin:
        return False
    negados = [n for n in
               (cfg.get("identidade_corpo_negados") or [])
               if isinstance(n, dict)
               and _assinatura_valida(n.get("assin"))]
    negados.append({"ts": float(agora_ts), "assin": assin})
    cfg["identidade_corpo_negados"] = negados[-20:]
    trilha = cfg.get("trilha_identidade") or {}
    if trilha.get("fonte") == "confirmacao_foto":
        cfg.pop("trilha_identidade", None)
    return True


def semelhante_negado(cfg, assin, agora_ts,
                      janela_s=6 * 3600):
    assin = _assinatura_valida(assin)
    if not assin:
        return False
    for negado in cfg.get("identidade_corpo_negados") or []:
        if not isinstance(negado, dict):
            continue
        if not (0 <= float(agora_ts)
                - _num(negado.get("ts")) <= janela_s):
            continue
        outra = _assinatura_valida(negado.get("assin"))
        if outra and score_corpo(assin, outra) >= 0.92:
            return True
    return False
