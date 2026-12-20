# conserto_tokens.py — Ultron v7.20.8
# Ordem do Senhor (18/12 08:30): "faz ele corrigir
# os tokens se necessario" — Groq com chave recusada
# e Gemini caindo como modelo_invalido mesmo ja no
# gemini-2.5-flash.
#
# O que ele conserta SOZINHO, sem inventar token:
# 1) chave colada torta: aspas, "Bearer ", espacos e
#    quebras de linha dentro da chave saem; salva
#    limpa no mesmo cofre (600) e testa de novo.
# 2) modelo aposentado conhecido -> troca do catalogo.
# 3) modelo que nao serve: lista os modelos REAIS da
#    conta com a propria chave (GET oficial), escolhe
#    um que existe, salva, testa falando "ok" — so
#    fica salvo modelo que respondeu de verdade.
# 4) chave recusada de verdade: confessa, NAO apaga a
#    antiga e aponta o passo exato — quem gera token
#    novo e o Senhor na conta dele; ele guarda
#    mascarado e testa na hora que colar.
# Segredo nunca aparece em texto/log/retorno.
import re
import unicodedata

NOMES = {"groq": "Groq", "gemini": "Gemini",
         "nvidia": "Nemotron/NVIDIA",
         "openrouter": "OpenRouter",
         "grok": "Grok (xAI, só grátis)"}
SITES = {"groq": "https://console.groq.com/keys",
         "gemini": "https://aistudio.google.com/apikey",
         "nvidia": "https://build.nvidia.com/",
         "openrouter":
             "https://openrouter.ai/settings/keys",
         "grok": "https://console.x.ai"}
# Preferencia ao escolher da lista REAL da conta:
# rapido/equilibrado primeiro, estavel antes de
# experimental; audio/imagem/embedding fora.
_PREF_GEMINI = ("gemini-2.5-flash",
                "gemini-2.5-flash-lite",
                "gemini-2.5-pro",
                "gemini-2.0-flash")
_PREF_GROQ = ("openai/gpt-oss-120b",
              "llama-3.3-70b-versatile",
              "openai/gpt-oss-20b",
              "llama-3.1-8b-instant")
_FORA = ("embedding", "imagen", "veo", "tts",
         "audio", "live", "whisper", "guard",
         "playai", "compound", "aqa")


def _norm(texto):
    base = unicodedata.normalize(
        "NFKD", str(texto or ""))
    limpo = "".join(c for c in base
                    if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(
        r"[^a-z0-9 ]+", " ", limpo.lower())).strip()


def reconhecer(texto):
    """'corrige os tokens', 'conserta as chaves dos
    cerebros', 'arruma os modelos'. Negacao e
    conversa comum nao disparam."""
    t = _norm(texto)
    if not t or re.search(
            r"\b(nao|nunca|sem)\b.{0,24}\b(tokens?|"
            r"chaves?|cerebros?|modelos?)\b", t):
        return False
    return bool(re.search(
        r"\b(corrige|corrigir|conserta|consertar|"
        r"arruma|arrumar|ajeita|ajeitar)\b.{0,30}"
        r"\b(tokens?|chaves?|keys?|cerebros?|"
        r"modelos?)\b"
        r"|\b(tokens?|chaves?)\b.{0,25}\b(corrige|"
        r"conserta|arruma|se necessario|quebrad\w*)\b",
        t))


def limpar_chave(chave):
    """(chave_limpa, mudou): tira BOM, aspas/crase
    em volta, prefixo Bearer e QUALQUER espaco ou
    quebra dentro — erro classico de colar. Nao
    inventa nem completa chave nenhuma."""
    original = str(chave or "")
    limpa = original.strip().strip("\ufeff")
    limpa = re.sub(r"(?i)^bearer\s+", "", limpa)
    limpa = limpa.strip(" \t\r\n\"'`")
    limpa = re.sub(r"\s+", "", limpa)
    limpa = limpa.strip("\"'`")
    return limpa, limpa != original


def escolher_modelo(provedor, ids, atual=""):
    """Melhor modelo da lista real, diferente do
    atual quando possivel. '' se nada serve."""
    ids = [str(i or "").strip() for i in (ids or [])]
    ids = [i for i in ids if i and not any(
        f in i.lower() for f in _FORA)]
    if not ids:
        return ""
    pref = (_PREF_GEMINI if provedor == "gemini"
            else _PREF_GROQ)
    ordenados = [p for p in pref if p in ids]
    resto = sorted(
        (i for i in ids if i not in ordenados),
        key=lambda i: ("exp" in i or "preview" in i,
                       i))
    for candidato in ordenados + resto:
        if candidato != atual:
            return candidato
    return ordenados[0] if ordenados else (
        resto[0] if resto else "")


def _eh_erro(resposta):
    t = str(resposta or "").strip()
    return (not t) or t.lower().startswith("erro")


def _motivo(resposta):
    try:
        import cerebro as _cb
        return _cb.classificar_falha("", resposta)
    except Exception:
        t = str(resposta or "").lower()
        if "chave invalida" in t or \
                "chave inválida" in t:
            return "chave_invalida"
        if "modelo" in t:
            return "modelo_invalido"
        return "erro"


def _testar(chamar, chave, modelo, timeout=20):
    try:
        resposta = chamar(
            "Responda só com a palavra: ok",
            chave, modelo, timeout=timeout)
    except TypeError:
        try:
            resposta = chamar(
                "Responda só com a palavra: ok",
                chave, modelo)
        except Exception:
            return False, "erro"
    except Exception:
        return False, "erro"
    if _eh_erro(resposta):
        return False, _motivo(resposta)
    return True, "ok"


def _consertar_um(provedor, cfg, chamar, listar,
                  salvar, timeout=20):
    """Um provedor: limpa chave, troca modelo
    aposentado/quebrado pela lista real e so salva
    o que testou vivo. Devolve dict sem segredo."""
    nome = NOMES.get(provedor, provedor)
    chave_bruta = str((cfg or {}).get("chave") or "")
    modelo = str((cfg or {}).get("modelo") or "")
    if provedor == "grok" and chave_bruta.strip() and not (
            cfg or {}).get("credito_gratis_confirmado"):
        return {"provedor": provedor, "vivo": False,
                "motivo": "trava_gratis",
                "texto": "Grok (xAI, só grátis): chave "
                         "guardada, trava só-grátis "
                         "ligada; não testei gerando "
                         "pra não gastar. Confirma "
                         "crédito grátis e fatura US$ 0 "
                         "pra destravar."}
    if not chave_bruta.strip():
        return {"provedor": provedor, "vivo": False,
                "motivo": "sem_chave",
                "texto": (("Grok (xAI, só grátis): sem "
                            "chave e sem grátis "
                            "garantido; só entra com "
                            "crédito grátis em %s e "
                            "fatura US$ 0."
                            % SITES[provedor])
                           if provedor == "grok" else
                           ("%s: sem chave — abre %s, "
                            "entra na sua conta, cria a "
                            "key (Create API Key), copia "
                            "e cola na Conversa ou no meu "
                            "Telegram privado; apago a "
                            "mensagem, guardo mascarada e "
                            "testo na hora."
                            % (nome, SITES[provedor])))}
    chave, limpou = limpar_chave(chave_bruta)
    try:
        import cerebros_eficientes as _ef
        corrigido = _ef.modelo_corrigido(
            provedor, modelo)
    except Exception:
        corrigido = modelo
    trocou_modelo = corrigido != modelo
    modelo = corrigido or modelo
    if limpou or trocou_modelo:
        salvar(chave, modelo)
    ok, motivo = _testar(chamar, chave, modelo,
                         timeout)
    if ok:
        feitos = []
        if limpou:
            feitos.append("limpei a chave colada "
                          "torta")
        if trocou_modelo:
            feitos.append("troquei o modelo "
                          "aposentado por %s" % modelo)
        return {"provedor": provedor, "vivo": True,
                "motivo": "ok", "modelo": modelo,
                "texto": "%s: vivo (modelo %s)%s."
                         % (nome, modelo,
                            (" — " + "; ".join(feitos))
                            if feitos else
                            ", nada pra corrigir")}
    # Falhou: a lista real da conta separa chave
    # recusada de modelo que nao existe/serve.
    if listar is None:
        return {"provedor": provedor, "vivo": False,
                "motivo": motivo,
                "texto": "%s: testei e não respondeu "
                         "(%s); config guardada, sem "
                         "apagar nada." % (nome, motivo)}
    try:
        lista_ok, ids, motivo_lista = listar(
            chave, timeout=10)
    except Exception:
        lista_ok, ids, motivo_lista = False, [], "erro"
    if not lista_ok:
        if motivo_lista == "chave_invalida" or \
                motivo == "chave_invalida":
            return {
                "provedor": provedor, "vivo": False,
                "motivo": "chave_invalida",
                "texto": "%s: a chave guardada foi "
                         "recusada de verdade — já "
                         "deixo o link pronto: %s. "
                         "Entra na sua conta, cria a "
                         "key nova (Create API Key), "
                         "copia e cola na Conversa ou "
                         "no meu Telegram privado que "
                         "apago a mensagem, guardo "
                         "mascarado e testo na hora. "
                         "Não apaguei a antiga."
                         % (nome, SITES[provedor])}
        return {"provedor": provedor, "vivo": False,
                "motivo": motivo_lista or motivo,
                "texto": "%s: não consegui confirmar "
                         "com o provedor agora (%s); "
                         "config guardada."
                         % (nome, motivo_lista or motivo)}
    # Chave aceita (listou): o problema e modelo.
    candidatos = []
    primeiro = escolher_modelo(provedor, ids,
                               atual=modelo)
    if primeiro:
        candidatos.append(primeiro)
    for extra in ids:
        if extra not in candidatos and \
                extra != modelo and len(candidatos) < 3:
            escolhido = escolher_modelo(
                provedor, [extra], atual=modelo)
            if escolhido:
                candidatos.append(escolhido)
    for candidato in candidatos:
        ok2, _m2 = _testar(chamar, chave, candidato,
                           timeout)
        if ok2:
            salvar(chave, candidato)
            return {"provedor": provedor, "vivo": True,
                    "motivo": "ok", "modelo": candidato,
                    "texto": "%s: consertei — modelo "
                             "%s não servia, troquei por "
                             "%s da lista real da conta "
                             "e testei vivo."
                             % (nome, modelo or "atual",
                                candidato)}
    return {"provedor": provedor, "vivo": False,
            "motivo": motivo,
            "texto": "%s: a chave foi aceita pra listar "
                     "modelos, mas nenhum modelo testado "
                     "respondeu (%s) — pode ser limite/"
                     "projeto da conta; config guardada, "
                     "sem trocar no chute."
                     % (nome, motivo)}


def consertar(pasta=None, deps=None, timeout=20):
    """Conserta Groq/Gemini (lista real + modelo) e
    limpa/testa as reservas. deps injeta fakes no
    teste: {provedor: {cfg, chamar, listar, salvar}}.
    Devolve texto honesto, sem segredo nenhum."""
    deps = deps or {}
    resultados = []
    for provedor in ("groq", "gemini", "nvidia",
                     "openrouter", "grok"):
        dep = deps.get(provedor)
        if dep is None:
            dep = _dep_real(provedor, pasta)
        try:
            resultados.append(_consertar_um(
                provedor, dep.get("cfg") or {},
                dep.get("chamar"), dep.get("listar"),
                dep.get("salvar") or (lambda c, m: False),
                timeout=timeout))
        except Exception:
            resultados.append({
                "provedor": provedor, "vivo": False,
                "motivo": "erro",
                "texto": "%s: tropecei no conserto aqui "
                         "dentro; config guardada."
                         % NOMES[provedor]})
    vivos = [r for r in resultados if r["vivo"]]
    linhas = ["Conserto de tokens/modelos: %d de %d "
              "cérebros de nuvem vivos depois do "
              "conserto." % (len(vivos), len(resultados))]
    linhas += ["- " + r["texto"] for r in resultados]
    return "\n".join(linhas)


def _dep_real(provedor, pasta):
    if provedor == "groq":
        import groq as _g
        return {
            "cfg": _g.carregar_groq_config(pasta),
            "chamar": lambda t, c, m, timeout=20:
                _g.chamar_groq(t, c, m, timeout=timeout),
            "listar": lambda c, timeout=10:
                _g.listar_modelos_groq_detalhe(
                    c, timeout=timeout),
            "salvar": lambda c, m:
                _g.salvar_groq_config(c, m, pasta),
        }
    if provedor == "gemini":
        import gemini as _g
        return {
            "cfg": _g.carregar_gemini_config(pasta),
            "chamar": lambda t, c, m, timeout=20:
                _g.chamar_gemini(t, c, m, timeout=timeout),
            "listar": lambda c, timeout=10:
                _g.listar_modelos_gemini(
                    c, timeout=timeout),
            "salvar": lambda c, m:
                _g.salvar_gemini_config(c, m, pasta),
        }
    import provedor_openai as _po
    cfg = (_po.carregar_config(pasta) or {}).get(
        provedor) or {}
    return {
        "cfg": cfg,
        "chamar": lambda t, c, m, timeout=20:
            _po.chamar(provedor, t, c, m,
                       timeout=timeout),
        "listar": None,
        "salvar": lambda c, m:
            _po.salvar_config(provedor, chave=c,
                              modelo=m, pasta=pasta),
    }
