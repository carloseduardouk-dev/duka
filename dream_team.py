# dream_team.py — DUKA v7.29.0
# 3 melhorias surrupiadas do "dream team" de
# agentes (ordem do Senhor 21/12, relatorio em
# proactivity/dream-team-agentes-duka-2026-12-21):
# 1) correcao vira skill com prova (Hermes);
# 2) heartbeat barato com silencio (OpenClaw);
# 3) quadro de responsabilidades (dots).
# Tudo local, leve, sem instalar nada de terceiros,
# sem conta nova. Freio sistema+segredos intacto:
# segredo nunca entra em cartao/log, gastar/mandar/
# apagar de vez vira pedido de sim, nunca executa
# sozinho. Quem escreve o cartao nao valida.
import hashlib
import json
import os
import re
import threading
import unicodedata
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_SKILLS = "skills_aprendidas.json"
ARQ_RESP = "responsabilidades.json"
ARQ_HEART = "heartbeat_estado.json"
MAX_SKILLS = 100
MAX_RESP = 50
INTERVALO_HEARTBEAT_MIN = 15
_LOCK = threading.Lock()

CHECKLIST = (
    "olhos abertos",
    "correio sem zip esperando",
    "erros novos na fila da Muse",
    "responsabilidades vencendo ou pedindo sim",
    "casa viva (ultimo sinal conhecido)",
    "um dia no modelo local 1.5b (pergunta uma "
    "vez se mantem ou volta o leve)",
)

# Padroes de segredo: cartao/responsabilidade com
# isso dentro e recusado sem ecoar o valor.
_SEGREDO = re.compile(
    r"(senha|password|token|api[_ -]?key|chave|"
    r"secret|cookie)\s*[:=]\s*\S+|"
    r"\b(gsk_|sk-|ghp_|github_pat_|xai-)[A-Za-z0-9_\-]{8,}|"
    r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    t = t.strip(" ?!.")
    return re.sub(
        r"^(ei |oi )?(duka|ultron)[ ,]+", "", t)


def _limpo(texto, limite=300):
    return re.sub(r"\s+", " ",
                  str(texto or "")).strip()[:limite]


def tem_segredo(texto):
    return bool(_SEGREDO.search(str(texto or "")))


def _carregar(arquivo, pasta=None):
    caminho = os.path.join(pasta or PASTA, arquivo)
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, list):
            return dados
        if isinstance(dados, dict):
            return dados
    except Exception:
        pass
    return [] if arquivo != ARQ_HEART else {}


def _salvar(arquivo, dados, pasta=None):
    caminho = os.path.join(pasta or PASTA, arquivo)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def _diario(objetivo, desfecho, pasta=None):
    try:
        import autonomia as _aut
        _aut.registrar_diario(
            objetivo, desfecho, pasta_dados=pasta)
    except Exception:
        pass


def _agora(agora=None):
    return agora or datetime.now()


# ---------- 1) correcao vira skill com prova ----------
def _id_cartao(gatilho):
    return hashlib.sha1(
        _norm(gatilho).encode("utf-8")).hexdigest()[:10]


def criar_cartao(gatilho, passos, prova="",
                 origem="correcao do Senhor",
                 pasta=None, validar=True, agora=None):
    """Cartao nasce NAO validado. Quem escreve
    (construtor) nao valida: o eval deterministico
    do validador decide se pode reutilizar."""
    gatilho = _limpo(gatilho, 160)
    if isinstance(passos, str):
        passos = [p.strip(" .") for p in
                  re.split(r";|\n", passos)
                  if p.strip()]
    passos = [_limpo(p, 200) for p in (passos or [])
              if _limpo(p)]
    if not gatilho or not passos:
        return {"ok": False,
                "texto": "Faltou gatilho ou passo, "
                         "Senhor — nao gravei cartao "
                         "pela metade."}
    junto = gatilho + " " + " ".join(passos) + prova
    if tem_segredo(junto):
        return {"ok": False, "segredo": True,
                "texto": "Isso tem segredo no meio, "
                         "Senhor — nao gravei nada e "
                         "nao repito o valor. Tira o "
                         "segredo e me ensina de novo."}
    with _LOCK:
        cartoes = _carregar(ARQ_SKILLS, pasta)
        cid = _id_cartao(gatilho)
        cartao = {
            "id": cid, "gatilho": gatilho,
            "passos": passos,
            "prova": _limpo(prova, 200) or
                     "conferir o efeito de verdade "
                     "antes de dizer que fez",
            "origem": _limpo(origem, 80),
            "quando": _agora(agora).strftime(
                "%Y-%m-%d %H:%M:%S"),
            "validado": False, "status": "novo",
            "usos": 0, "falhas": 0, "remendos": 0,
            "escrito_por": "construtor",
            "validado_por": ""}
        cartoes = [c for c in cartoes
                   if c.get("id") != cid]
        cartoes.append(cartao)
        _salvar(ARQ_SKILLS,
                cartoes[-MAX_SKILLS:], pasta)
    _diario("skill aprendida: " + gatilho,
            "cartao gravado, aguardando prova",
            pasta)
    if validar:
        resultado = validar_cartao(cid, pasta=pasta)
        cartao = resultado.get("cartao") or cartao
    if cartao.get("validado"):
        texto = ("Anotei e provei, Senhor: skill "
                 "'%s' validada pelo validador "
                 "(quem escreveu nao validou). "
                 "Reutilizo quando o gatilho "
                 "aparecer." % gatilho)
    else:
        texto = ("Anotei, Senhor: skill '%s' "
                 "gravada mas ainda NAO validada "
                 "— nao reutilizo ate passar na "
                 "prova." % gatilho)
    return {"ok": True, "cartao": cartao,
            "texto": texto}


def validar_cartao(cid_ou_gatilho, pasta=None):
    """Eval rapido deterministico do VALIDADOR:
    gatilho+passos+prova presentes, sem segredo,
    sem freio sistema/segredos, e passo que pede
    sim (gastar/mandar/apagar de vez) so passa se
    o cartao mandar pedir o sim antes."""
    with _LOCK:
        cartoes = _carregar(ARQ_SKILLS, pasta)
        alvo = None
        for c in cartoes:
            if c.get("id") == cid_ou_gatilho or \
                    _norm(c.get("gatilho")) == \
                    _norm(cid_ou_gatilho):
                alvo = c
                break
        if alvo is None:
            return {"ok": False,
                    "texto": "Nao achei essa skill, "
                             "Senhor."}
        problemas = []
        if not alvo.get("gatilho") or \
                not alvo.get("passos"):
            problemas.append("sem gatilho/passos")
        if not alvo.get("prova"):
            problemas.append("sem prova")
        junto = (alvo.get("gatilho", "") + " " +
                 " ".join(alvo.get("passos") or []))
        if tem_segredo(junto):
            problemas.append("segredo no cartao")
        try:
            import autonomia as _aut
            if _aut.freio(junto):
                problemas.append("freio sistema/segredo")
        except Exception:
            pass
        t = _norm(junto)
        if re.search(r"\b(compra|comprar|paga|pagar|"
                     r"manda|envia|posta|apaga|"
                     r"deleta)\b", t) and not \
                re.search(r"\b(sim|confirm|pergunta|"
                          r"pede)\b", t):
            problemas.append(
                "acao que pede sim sem mandar pedir")
        alvo["validado"] = not problemas
        alvo["status"] = ("validado" if not problemas
                          else "reprovado")
        alvo["validado_por"] = "validador"
        alvo["problemas"] = problemas
        _salvar(ARQ_SKILLS, cartoes, pasta)
    if problemas:
        return {"ok": False, "cartao": alvo,
                "texto": "Skill '%s' nao passou na "
                         "prova, Senhor: %s. Fica "
                         "guardada sem reutilizar."
                         % (alvo.get("gatilho"),
                            "; ".join(problemas))}
    return {"ok": True, "cartao": alvo,
            "texto": "Skill '%s' passou na prova do "
                     "validador, Senhor — pode "
                     "reutilizar." % alvo.get("gatilho")}


def buscar_skill(texto, pasta=None):
    """So cartao VALIDADO volta pra reutilizar."""
    t = _norm(texto)
    melhor = None
    for c in _carregar(ARQ_SKILLS, pasta):
        if not c.get("validado"):
            continue
        palavras = [p for p in re.split(
            r"\W+", _norm(c.get("gatilho")))
            if len(p) > 3]
        if palavras and all(p in t for p in palavras):
            melhor = c
    return melhor


def registrar_uso_skill(cid, ok, pasta=None,
                        remendo=""):
    """Falhou na reutilizacao: marca e remenda,
    nunca repete cego. Volta a nao-validado ate
    passar na prova de novo."""
    with _LOCK:
        cartoes = _carregar(ARQ_SKILLS, pasta)
        for c in cartoes:
            if c.get("id") == cid:
                c["usos"] = int(c.get("usos") or 0) + 1
                if ok:
                    c["status"] = "validado"
                else:
                    c["falhas"] = int(
                        c.get("falhas") or 0) + 1
                    c["validado"] = False
                    c["status"] = "remendar"
                    c["remendos"] = int(
                        c.get("remendos") or 0) + 1
                    if remendo and not \
                            tem_segredo(remendo):
                        c["passos"] = list(
                            c.get("passos") or []) + \
                            [_limpo(remendo, 200)]
                _salvar(ARQ_SKILLS, cartoes, pasta)
                return c
    return None


def listar_skills(pasta=None):
    cartoes = _carregar(ARQ_SKILLS, pasta)
    if not cartoes:
        return ("Ainda nao aprendi skill nenhuma "
                "por correcao, Senhor. Me corrige "
                "ou manda 'aprende: quando X, faz Y' "
                "que eu gravo o cartao e provo "
                "antes de reutilizar.")
    linhas = ["Skills que aprendi, Senhor "
              "(so reutilizo as validadas):"]
    for c in cartoes[-15:]:
        linhas.append(
            "• %s — %s (usos %d, falhas %d, %s)"
            % (c.get("gatilho"),
               "validada" if c.get("validado")
               else "NAO validada",
               int(c.get("usos") or 0),
               int(c.get("falhas") or 0),
               c.get("quando", "")[:10]))
    return "\n".join(linhas)


def mostrar_skill(termo, pasta=None):
    t = _norm(termo)
    for c in _carregar(ARQ_SKILLS, pasta):
        if t and (t in _norm(c.get("gatilho")) or
                  _norm(c.get("gatilho")) in t):
            return ("Skill '%s', Senhor:\n"
                    "Passos: %s\nProva: %s\n"
                    "Estado: %s (escrito por %s, "
                    "validado por %s; usos %d, "
                    "falhas %d, remendos %d)."
                    % (c.get("gatilho"),
                       "; ".join(c.get("passos") or []),
                       c.get("prova"),
                       "validada" if c.get("validado")
                       else "NAO validada",
                       c.get("escrito_por", "construtor"),
                       c.get("validado_por") or "ninguem",
                       int(c.get("usos") or 0),
                       int(c.get("falhas") or 0),
                       int(c.get("remendos") or 0)))
    return ("Nao achei skill de '%s', Senhor. "
            "'Quais skills tu aprendeu' mostra "
            "todas." % _limpo(termo, 60))


def esquecer_skill(termo, pasta=None,
                   confirmado=False):
    t = _norm(termo)
    with _LOCK:
        cartoes = _carregar(ARQ_SKILLS, pasta)
        alvo = None
        for c in cartoes:
            if t and t in _norm(c.get("gatilho")):
                alvo = c
                break
        if alvo is None:
            return {"ok": False,
                    "texto": "Nao achei essa skill, "
                             "Senhor — nada esquecido."}
        if not confirmado:
            return {"ok": False,
                    "precisa_confirmar": True,
                    "texto": "Esquecer a skill '%s' "
                             "de vez, Senhor? Responde "
                             "'sim, esquece' que eu "
                             "apago o cartao."
                             % alvo.get("gatilho")}
        cartoes = [c for c in cartoes
                   if c.get("id") != alvo.get("id")]
        _salvar(ARQ_SKILLS, cartoes, pasta)
    _diario("skill esquecida: " +
            str(alvo.get("gatilho")),
            "cartao apagado com sim do Senhor",
            pasta)
    return {"ok": True,
            "texto": "Esqueci a skill '%s', Senhor "
                     "— cartao apagado."
                     % alvo.get("gatilho")}


# ---------- 3) quadro de responsabilidades ----------
_SIM = (
    ("gastar", r"\b(compra|comprar|paga|pagar|"
     r"assina|contrata)\b"),
    ("mandar pra outra pessoa",
     r"\b(manda|envia|responde|posta|publica)\b"
     r"[^.]{0,40}\b(mensagem|whatsapp|telegram|"
     r"instagram|email|e-mail)\b"),
    ("apagar de vez",
     r"\b(apaga|deleta|exclui|remove)\b[^.]{0,30}"
     r"\b(pra sempre|para sempre|definitivamente|"
     r"tudo)\b"),
    ("segredo", r"\b(senha|token|chave|segredo)\b"),
)


def _precisa_sim(objetivo):
    t = _norm(objetivo)
    return [nome for nome, padrao in _SIM
            if re.search(padrao, t)]


def anotar_responsabilidade(objetivo, pasta=None,
                            agora=None, checkpoint="",
                            proxima="", parada=""):
    objetivo = _limpo(objetivo, 220)
    if not objetivo:
        return {"ok": False,
                "texto": "Responsabilidade vazia "
                         "nao anoto, Senhor."}
    if tem_segredo(objetivo):
        return {"ok": False, "segredo": True,
                "texto": "Isso tem segredo no meio, "
                         "Senhor — nao anotei nada."}
    sims = _precisa_sim(objetivo)
    with _LOCK:
        lista = _carregar(ARQ_RESP, pasta)
        item = {
            "id": max([int(i.get("id") or 0)
                       for i in lista],
                      default=0) + 1,
            "objetivo": objetivo,
            "checkpoint": _limpo(checkpoint, 200) or
                          "anotado, ainda nao comecei",
            "proxima_acao": _limpo(proxima, 200) or
                            "primeiro passo seguro e "
                            "conferir o efeito",
            "regra_parada": _limpo(parada, 200) or
                            "para e confessa se "
                            "travar ou pedir sim",
            "precisa_sim": sims,
            "estado": "ativa",
            "quando": _agora(agora).strftime(
                "%Y-%m-%d %H:%M:%S")}
        lista.append(item)
        _salvar(ARQ_RESP, lista[-MAX_RESP:], pasta)
    _diario("responsabilidade: " + objetivo,
            "anotada" + ("; pede sim: " +
                         ", ".join(sims) if sims
                         else ""), pasta)
    texto = ("Anotei a responsabilidade %d, "
             "Senhor: %s. Sobrevive a reiniciar e "
             "atualizar." % (item["id"], objetivo))
    if sims:
        texto += (" Parte disso pede teu sim (%s) "
                  "— nao executo sozinho, vira "
                  "pedido." % ", ".join(sims))
    return {"ok": True, "item": item, "texto": texto}


def listar_responsabilidades(pasta=None):
    lista = [i for i in _carregar(ARQ_RESP, pasta)
             if i.get("estado") != "concluida"]
    if not lista:
        return ("Nenhuma responsabilidade aberta, "
                "Senhor. 'Anota responsabilidade: "
                "...' que eu cuido e retomo depois "
                "de reiniciar.")
    linhas = ["Minhas responsabilidades, Senhor:"]
    for i in lista:
        linhas.append(
            "%d. [%s] %s\n   checkpoint: %s\n"
            "   proxima: %s\n   parada: %s%s"
            % (int(i.get("id") or 0),
               i.get("estado", "ativa"),
               i.get("objetivo"),
               i.get("checkpoint"),
               i.get("proxima_acao"),
               i.get("regra_parada"),
               ("\n   pede teu sim: " +
                ", ".join(i.get("precisa_sim") or []))
               if i.get("precisa_sim") else ""))
    return "\n".join(linhas)


def _achar_resp(termo, lista):
    t = _norm(termo)
    if t.isdigit():
        for i in lista:
            if int(i.get("id") or 0) == int(t):
                return i
    for i in lista:
        if t and t in _norm(i.get("objetivo")):
            return i
    return None


def mudar_responsabilidade(termo, estado,
                           pasta=None):
    with _LOCK:
        lista = _carregar(ARQ_RESP, pasta)
        item = _achar_resp(termo, lista)
        if item is None:
            return {"ok": False,
                    "texto": "Nao achei essa "
                             "responsabilidade, "
                             "Senhor."}
        item["estado"] = estado
        if estado == "concluida":
            item["checkpoint"] = "concluida com " \
                                 "o Senhor"
        _salvar(ARQ_RESP, lista, pasta)
    _diario("responsabilidade %s: %s"
            % (estado, item.get("objetivo")),
            estado, pasta)
    verbo = {"concluida": "concluida",
             "pausada": "pausada",
             "ativa": "retomada"}[estado]
    return {"ok": True, "item": item,
            "texto": "Responsabilidade %d %s, "
                     "Senhor: %s."
                     % (int(item.get("id") or 0),
                        verbo, item.get("objetivo"))}


def responsabilidades_pedindo_sim(pasta=None):
    return [i for i in _carregar(ARQ_RESP, pasta)
            if i.get("estado") == "ativa"
            and i.get("precisa_sim")]


# ---------- 2) heartbeat barato com silencio ----------
def texto_heartbeat(pasta=None, agora=None):
    estado = _carregar(ARQ_HEART, pasta)
    ultimo = estado.get("ultimo") or "ainda nao rodei"
    # Maratona 22/12 r4: ultima checagem velha de
    # madrugada parecia travamento; diz o porque.
    nota = ""
    try:
        from datetime import datetime as _dt
        agora = agora or _dt.now()
        quando = _dt.fromisoformat(str(ultimo))
        idade_min = (agora - quando).total_seconds() / 60
        if idade_min > 30 and _madrugada(agora):
            nota = (" Parece velha porque agora e "
                    "madrugada: fico em silencio "
                    "23h-6h e volto a conferir as "
                    "6h; nao e travamento.")
        elif idade_min > 30:
            nota = (" Faz %d min — mais que o "
                    "intervalo de %d; se repetir, "
                    "confesso no aviso em vez de "
                    "fingir normal."
                    % (idade_min, INTERVALO_HEARTBEAT_MIN))
    except Exception:
        pass
    return ("Meu heartbeat, Senhor: a cada %d min "
            "confiro sem cerebro — %s. Cerebro so "
            "se algo mudar; nada mudou, silencio "
            "total; um aviso por episodio. "
            "Respeita 'dorme' e o silencio da "
            "madrugada (23h-6h). Ultima checagem: "
            "%s.%s"
            % (INTERVALO_HEARTBEAT_MIN,
               "; ".join(CHECKLIST), ultimo, nota))


def _madrugada(agora):
    return agora.hour >= 23 or agora.hour < 6


def checar_heartbeat(probes=None, pasta=None,
                     agora=None, dormindo=False):
    """Checagem barata deterministica. probes:
    dict item->valor (True/False/numero/None=
    nao sei, nao alerta). Devolve texto de aviso
    UMA vez por episodio ou None (silencio).
    Cerebro nunca e chamado aqui."""
    agora = _agora(agora)
    if dormindo or _madrugada(agora):
        return None
    probes = probes or {}
    problemas = {}
    if probes.get("olhos_abertos") is False:
        problemas["olhos"] = ("meus olhos fecharam "
                              "sem ordem de dormir")
    if probes.get("zip_esperando"):
        problemas["correio"] = ("tem zip novo "
                                "esperando no correio")
    erros = probes.get("erros_novos")
    if isinstance(erros, (int, float)) and erros > 0:
        problemas["erros"] = ("%d erro(s) novo(s) "
                              "na fila da Muse"
                              % int(erros))
    pedindo = probes.get("responsabilidades_sim")
    if pedindo is None:
        pedindo = len(
            responsabilidades_pedindo_sim(pasta))
    if pedindo:
        problemas["responsabilidades"] = (
            "%d responsabilidade(s) pedindo teu sim"
            % int(pedindo))
    if probes.get("casa_viva") is False:
        problemas["casa"] = ("a casa parou de "
                             "responder no ultimo "
                             "sinal conhecido")
    # v7.29.3: um dia no 1.5b — pergunta uma vez
    # se mantem ou volta o leve. Espia sem marcar;
    # marca so quando o aviso sai de verdade
    # (madrugada/dorme acima ja retornou silencio).
    _aviso_15b = probes.get("modelo_15b_24h")
    if _aviso_15b is None:
        try:
            import local_first as _lf_hb
            _aviso_15b = _lf_hb.aviso_24h_pendente(
                pasta=pasta, agora=agora)
        except Exception:
            _aviso_15b = None
    if _aviso_15b:
        problemas["modelo_15b"] = str(_aviso_15b)
    with _LOCK:
        estado = _carregar(ARQ_HEART, pasta)
        if not isinstance(estado, dict):
            estado = {}
        avisados = estado.get("avisados") or {}
        novos = {k: v for k, v in problemas.items()
                 if k not in avisados}
        # Episodio acabou: limpa pra poder avisar
        # de novo se voltar.
        avisados = {k: v for k, v in avisados.items()
                    if k in problemas}
        avisados.update(novos)
        estado["avisados"] = avisados
        estado["ultimo"] = agora.strftime(
            "%Y-%m-%d %H:%M:%S")
        estado["problemas"] = sorted(problemas)
        _salvar(ARQ_HEART, estado, pasta)
    if not novos:
        return None
    if "modelo_15b" in novos:
        try:
            import local_first as _lf_hb2
            _lf_hb2.marcar_aviso_24h(pasta=pasta)
        except Exception:
            pass
    return ("Heartbeat, Senhor: " +
            "; ".join(novos.values()) +
            ". Um aviso so por episodio — se "
            "continuar igual, fico em silencio.")


# ---------- comandos ----------
def reconhecer(texto):
    bruto = str(texto or "").strip()
    t = _norm(bruto)
    if not t:
        return None
    if re.search(r"\b(nao|nunca)\b[^.]{0,25}"
                 r"(skill|heartbeat|"
                 r"responsabilidade)", t):
        return {"tipo": "dream_team_negado"}
    # Maratona 22/12 rodada 3: pergunta combinada
    # heartbeat+responsabilidades caia no cerebro
    # pela porta e inventava (luzes/midia); os dois
    # sao leitura local, responde os dois juntos.
    if "heartbeat" in t and "responsabilidade" in t \
            and len(t.split()) <= 12:
        return {"tipo": "heartbeat_e_resp"}
    # Skills aprendidas (sinonimo provado na
    # maratona: "quais correcoes viraram skill"
    # caia no guard/tela; e a mesma leitura)
    if re.fullmatch(
            r"(quais|que) skills (tu |voce )?"
            r"(aprendeu|aprende|tem|sabe)|"
            r"lista (as )?skills( aprendidas)?|"
            r"tuas skills|suas skills|"
            r"(quais|que) correcoes (ja )?viraram "
            r"skills?|"
            r"correcoes que viraram skills?|"
            r"(quais|que) skills (de|das) correcoes|"
            r"skills (de|das) correcoes", t):
        return {"tipo": "skills_listar"}
    m = re.match(
        r"^(mostra|explica|qual e) (a )?skill "
        r"(de |do |da )?(.+)$", t)
    if m:
        return {"tipo": "skill_mostrar",
                "termo": m.group(4)}
    m = re.match(
        r"^(esquece|apaga|remove) (a )?skill "
        r"(de |do |da )?(.+)$", t)
    if m:
        return {"tipo": "skill_esquecer",
                "termo": m.group(4)}
    if re.fullmatch(r"sim[ ,]+esquece( a skill)?",
                    t):
        return {"tipo": "skill_esquecer_confirmar"}
    m = re.match(
        r"^(aprende|guarda essa correcao|"
        r"corrige isso|anota a licao)[: ]+(.+)$", t)
    if m:
        return {"tipo": "skill_aprender",
                "texto": bruto}
    m = re.match(
        r"^(valida|prova|testa) (a )?skill "
        r"(de |do |da )?(.+)$", t)
    if m:
        return {"tipo": "skill_validar",
                "termo": m.group(4)}
    # Heartbeat
    if re.fullmatch(
            r"como (ta|esta) (teu|seu) heartbeat|"
            r"o que (tu|voce) confere sozinho|"
            r"teu heartbeat|seu heartbeat|"
            r"heartbeat", t):
        return {"tipo": "heartbeat_status"}
    # Responsabilidades
    m = re.match(
        r"^(anota|cria|nova|cuida disso) "
        r"(a )?responsabilidade[: ]+(.+)$", t)
    if m:
        return {"tipo": "resp_anotar",
                "objetivo": m.group(3)}
    m = re.match(r"^responsabilidade[: ]+(.+)$", t)
    if m:
        return {"tipo": "resp_anotar",
                "objetivo": m.group(1)}
    if re.fullmatch(
            r"(quais|que) (sao )?(tuas|suas) "
            r"responsabilidades|"
            r"lista (as )?responsabilidades|"
            r"teu quadro de responsabilidades|"
            r"quadro de responsabilidades", t):
        return {"tipo": "resp_listar"}
    m = re.match(
        r"^(conclui|termina|fecha) (a )?"
        r"responsabilidade (.+)$", t)
    if m:
        return {"tipo": "resp_concluir",
                "termo": m.group(3)}
    m = re.match(
        r"^(pausa|para) (a )?responsabilidade "
        r"(.+)$", t)
    if m:
        return {"tipo": "resp_pausar",
                "termo": m.group(3)}
    m = re.match(
        r"^(retoma|volta) (a )?responsabilidade "
        r"(.+)$", t)
    if m:
        return {"tipo": "resp_retomar",
                "termo": m.group(3)}
    return None


_PENDENTE_ESQUECER = {}


def _aprender_do_texto(bruto, pasta=None):
    """'aprende: quando X, faz Y' / 'corrige: o
    certo e Y' vira cartao gatilho+passos."""
    texto = re.sub(
        r"^(ei |oi )?(duka|ultron)[ ,]+", "",
        str(bruto or "").strip(), flags=re.I)
    texto = re.sub(
        r"^(aprende|guarda essa correcao|"
        r"guarda essa correção|corrige isso|"
        r"anota a licao|anota a lição)[: ]+",
        "", texto, flags=re.I).strip()
    m = re.match(r"quando (.+?)[,;]?\s+"
                 r"(faz|fazer|responde|usa|chama)\s+"
                 r"(.+)$", texto, flags=re.I)
    if m:
        gatilho = "quando " + m.group(1).strip()
        passos = ["%s %s" % (m.group(2), m.group(3))]
    else:
        partes = [p.strip() for p in
                  re.split(r";", texto) if p.strip()]
        gatilho = partes[0][:80] if partes else texto
        passos = partes[1:] or [texto]
    return criar_cartao(
        gatilho, passos,
        prova="repetir o gatilho e conferir a "
              "resposta/efeito antes de dizer "
              "que fez",
        origem="correcao do Senhor", pasta=pasta)


def executar(pedido, pasta=None):
    tipo = (pedido or {}).get("tipo")
    if tipo == "dream_team_negado":
        return ("Beleza, Senhor. Nao mexo em "
                "skill, heartbeat nem "
                "responsabilidade agora.")
    if tipo == "skills_listar":
        return listar_skills(pasta)
    if tipo == "skill_mostrar":
        return mostrar_skill(pedido.get("termo"),
                             pasta)
    if tipo == "skill_validar":
        termo = pedido.get("termo") or ""
        for c in _carregar(ARQ_SKILLS, pasta):
            if _norm(termo) in _norm(
                    c.get("gatilho")):
                return validar_cartao(
                    c.get("id"), pasta)["texto"]
        return validar_cartao(termo, pasta)["texto"]
    if tipo == "skill_esquecer":
        r = esquecer_skill(pedido.get("termo"),
                           pasta)
        if r.get("precisa_confirmar"):
            _PENDENTE_ESQUECER["termo"] = \
                pedido.get("termo")
        return r["texto"]
    if tipo == "skill_esquecer_confirmar":
        termo = _PENDENTE_ESQUECER.pop("termo", "")
        if not termo:
            return ("Nada pendente pra esquecer, "
                    "Senhor.")
        return esquecer_skill(
            termo, pasta, confirmado=True)["texto"]
    if tipo == "skill_aprender":
        return _aprender_do_texto(
            pedido.get("texto"), pasta)["texto"]
    if tipo == "heartbeat_status":
        return texto_heartbeat(pasta)
    if tipo == "heartbeat_e_resp":
        return (texto_heartbeat(pasta) + "\n" +
                listar_responsabilidades(pasta))
    if tipo == "resp_anotar":
        return anotar_responsabilidade(
            pedido.get("objetivo"), pasta)["texto"]
    if tipo == "resp_listar":
        return listar_responsabilidades(pasta)
    if tipo == "resp_concluir":
        return mudar_responsabilidade(
            pedido.get("termo"), "concluida",
            pasta)["texto"]
    if tipo == "resp_pausar":
        return mudar_responsabilidade(
            pedido.get("termo"), "pausada",
            pasta)["texto"]
    if tipo == "resp_retomar":
        return mudar_responsabilidade(
            pedido.get("termo"), "ativa",
            pasta)["texto"]
    return None
