# cerebro_aprendizado.py — Ultron v7.2.6 (base v6.7.3)
# v7.2.6 (inteligencia por watt, ideia do OpenJarvis de
# Stanford, sem copiar codigo): aprende qual cerebro rende
# melhor POR TIPO DE TAREFA (simples/dificil/codigo/resumo/
# conversa/privado), medindo acerto, tempo e peso no PC;
# guarda cooldown de limite/falha (quem bateu no limite sai
# da frente por um tempo e o automatico troca sem travar) e
# a ultima troca com o porque, pra tela Cerebros. Continua
# so numeros/metadado: nunca texto da conversa, documento,
# senha ou chave.
# v6.7.3: ultima_resposta(provedor) pro diagnostico da aba
# Cerebro (tempo/acerto da ultima tentativa de cada cerebro)
# e override ULTRON_CEREBRO_STATS pra teste com arquivo falso.
# O Cerebro aprende com o uso: guarda estatisticas LOCAIS de cada resposta
# (provedor, deu certo?, quantos segundos) em cerebro_stats.json, ao lado
# deste arquivo. Esse arquivo NUNCA e enviado para nenhuma IA: so tem
# numeros, sem texto da conversa, sem documento (CPF etc.) e sem chave de API.
#
# COMO REGISTRAR UMA RESPOSTA DO CHAT (1 linha, de onde o chat responde):
#     from cerebro_aprendizado import registrar_resposta
#     registrar_resposta(provedor, ok, segundos)
# Ex. no chat de entalho.py, logo depois de chamar a IA e medir o tempo:
#     registrar_resposta(provedor, not resposta_texto.startswith("Erro"), time.time() - inicio)
# O teste da aba Cerebro (testar_ia em cerebro.py) ja registra sozinho.
# O modo Automatico (resolver_provedor em cerebro.py) usa melhor_provedor()
# para escolher a IA mais rapida e confiavel, com fallback Groq -> Gemini ->
# Ollama quando ainda nao ha historico.
import json
import os
import time

ARQUIVO_STATS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cerebro_stats.json")


def _arquivo_stats():
    return os.environ.get("ULTRON_CEREBRO_STATS") or ARQUIVO_STATS
MAX_REGISTROS = 200  # guarda so as ultimas 200 respostas, para o arquivo nao crescer sem fim
PROVEDORES = ("groq", "gemini", "nvidia", "openrouter", "grok", "ollama")
ORDEM_FIXA = ("groq", "gemini", "nvidia", "openrouter", "grok", "ollama")


TAREFAS = ("simples", "dificil", "codigo", "resumo",
           "conversa", "privado", "geral")
# Peso no PC (inteligencia por watt): nuvem pesa pouco aqui
# dentro; o local pesa conforme o modelo (quem chama passa
# o peso real; sem passar, vale este padrao honesto).
PESO_PADRAO = {"groq": 1.0, "gemini": 1.0, "nvidia": 1.2,
               "openrouter": 1.2, "grok": 2.5, "ollama": 3.0}
# Quem bateu no limite descansa; chave invalida descansa
# mais (so volta quando ele trocar a chave/testar).
COOLDOWN_S = {"limite": 900, "chave_invalida": 3600,
              "sem_internet": 180, "lento": 300}


def _carregar_dados():
    try:
        with open(_arquivo_stats(), "r", encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            registros = dados.get("respostas", [])
            if not isinstance(registros, list):
                registros = []
            dados["respostas"] = [
                r for r in registros
                if isinstance(r, dict)
                and r.get("provedor") in PROVEDORES]
            if not isinstance(dados.get("cooldowns"), dict):
                dados["cooldowns"] = {}
            if not isinstance(dados.get("ultima_troca"), dict):
                dados["ultima_troca"] = {}
            return dados
    except Exception:
        pass
    return {"respostas": [], "cooldowns": {},
            "ultima_troca": {}}


def _carregar():
    return _carregar_dados()["respostas"]


def _salvar_dados(dados):
    try:
        dados = dict(dados)
        dados["respostas"] = dados.get(
            "respostas", [])[-MAX_REGISTROS:]
        with open(_arquivo_stats(), "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def _salvar(registros):
    dados = _carregar_dados()
    dados["respostas"] = registros
    _salvar_dados(dados)


def registrar_resposta(provedor, ok, segundos, tarefa=None,
                       motivo_falha=None, peso=None):
    """Registra uma resposta do chat para o aprendizado do Cerebro.

    provedor: "groq", "gemini" ou "ollama". ok: True se a IA respondeu,
    False se deu erro. segundos: tempo que a resposta levou (float).
    Nao guarda texto da conversa, documento nem chave de API.
    """
    provedor = (provedor or "").lower()
    if provedor not in PROVEDORES:
        return
    try:
        segundos = float(segundos)
    except Exception:
        segundos = 0.0
    if segundos < 0:
        segundos = 0.0
    dados = _carregar_dados()
    tarefa = tarefa if tarefa in TAREFAS else "geral"
    try:
        peso = float(peso) if peso else PESO_PADRAO[provedor]
    except Exception:
        peso = PESO_PADRAO[provedor]
    dados["respostas"].append({
        "provedor": provedor,
        "ok": bool(ok),
        "segundos": round(segundos, 2),
        "quando": int(time.time()),
        "tarefa": tarefa,
        "peso": round(max(0.2, min(10.0, peso)), 2),
    })
    if not ok and motivo_falha in COOLDOWN_S:
        dados["cooldowns"][provedor] = {
            "motivo": motivo_falha,
            "desde": int(time.time()),
            "ate": int(time.time()) + COOLDOWN_S[motivo_falha],
        }
    elif ok:
        dados["cooldowns"].pop(provedor, None)
    _salvar_dados(dados)


def resumo_aprendizado():
    """Devolve as estatisticas aprendidas, ou None quando ainda nao ha historico.

    Retorno: {"total": int, "por_provedor": {provedor: {"total": int,
    "acertos": int, "taxa_acerto": float (0-1), "tempo_medio": float (s)}},
    "melhor": "groq"|"gemini"|"ollama"|None}
    """
    registros = _carregar()
    if not registros:
        return None
    por_provedor = {}
    for provedor in PROVEDORES:
        amostras = [r for r in registros if r.get("provedor") == provedor]
        if not amostras:
            continue
        acertos = sum(1 for r in amostras if r.get("ok"))
        tempos = [float(r.get("segundos") or 0.0) for r in amostras]
        por_provedor[provedor] = {
            "total": len(amostras),
            "acertos": acertos,
            "taxa_acerto": (acertos / len(amostras)) if amostras else 0.0,
            "tempo_medio": (sum(tempos) / len(tempos)) if tempos else 0.0,
        }
    if not por_provedor:
        return None
    ordem = ordem_aprendida()
    return {
        "total": len(registros),
        "por_provedor": por_provedor,
        "melhor": ordem[0] if ordem else None,
    }


def _estatisticas(registros):
    por_provedor = {}
    for provedor in PROVEDORES:
        amostras = [r for r in registros
                    if r.get("provedor") == provedor]
        if not amostras:
            continue
        acertos = sum(1 for r in amostras if r.get("ok"))
        tempos = [float(r.get("segundos") or 0.0)
                  for r in amostras]
        pesos = [float(r.get("peso")
                       or PESO_PADRAO[provedor])
                 for r in amostras]
        taxa = acertos / len(amostras)
        tempo = sum(tempos) / len(tempos)
        peso = sum(pesos) / len(pesos)
        # Rendimento (por watt): acerto por tempo x peso.
        # Tempo com piso pra resposta instantanea nao
        # explodir a conta.
        rendimento = taxa / (max(tempo, 0.3) * peso)
        por_provedor[provedor] = {
            "total": len(amostras), "acertos": acertos,
            "taxa_acerto": taxa, "tempo_medio": tempo,
            "peso_medio": peso, "rendimento": rendimento,
        }
    return por_provedor


def rendimento_por_tarefa():
    """{tarefa: {provedor: estatisticas}} do que ja foi
    medido de verdade. Sem texto, so numeros."""
    registros = _carregar()
    resultado = {}
    for tarefa in TAREFAS:
        amostras = [r for r in registros
                    if (r.get("tarefa") or "geral") == tarefa]
        if amostras:
            resultado[tarefa] = _estatisticas(amostras)
    return resultado


def ordem_aprendida(tarefa=None):
    """Ordem pelo rendimento aprendido (acerto, tempo e
    peso no PC). Com tarefa e amostras suficientes dela
    (>=2), vale o que rende melhor NAQUELA tarefa; senao,
    o geral. Quem esta em cooldown de limite vai pro fim
    da fila aprendida. Vazia = sem historico."""
    registros = _carregar()
    if tarefa in TAREFAS:
        da_tarefa = [r for r in registros
                     if (r.get("tarefa") or "geral") == tarefa]
        if len(da_tarefa) >= 2:
            registros = da_tarefa
    por_provedor = _estatisticas(registros)
    if not por_provedor:
        return []
    descansando = set(cooldowns_ativos())
    ordenados = sorted(
        por_provedor.items(),
        key=lambda item: (
            item[0] in descansando,
            -item[1]["taxa_acerto"],
            -item[1]["rendimento"],
            item[1]["tempo_medio"]))
    return [provedor for provedor, _estat in ordenados]


def registrar_limite(provedor, motivo):
    """Marca cooldown sem inventar resposta: usado pelo
    failover quando um cerebro bate no limite/cai."""
    provedor = (provedor or "").lower()
    if provedor not in PROVEDORES or motivo not in COOLDOWN_S:
        return False
    dados = _carregar_dados()
    dados["cooldowns"][provedor] = {
        "motivo": motivo, "desde": int(time.time()),
        "ate": int(time.time()) + COOLDOWN_S[motivo]}
    return _salvar_dados(dados)


def cooldowns_ativos(agora=None):
    """{provedor: {motivo, ate, restante_s}} de quem esta
    descansando agora (limite/chave/sem internet)."""
    agora = int(time.time()) if agora is None else int(agora)
    ativos = {}
    for provedor, item in _carregar_dados().get(
            "cooldowns", {}).items():
        if provedor not in PROVEDORES \
                or not isinstance(item, dict):
            continue
        ate = int(item.get("ate") or 0)
        if ate > agora:
            ativos[provedor] = {
                "motivo": item.get("motivo") or "limite",
                "desde": int(item.get("desde") or 0),
                "ate": ate, "restante_s": ate - agora}
    return ativos


def limpar_cooldown(provedor):
    dados = _carregar_dados()
    if dados["cooldowns"].pop(
            (provedor or "").lower(), None) is not None:
        return _salvar_dados(dados)
    return False


def registrar_troca(de, para, motivo):
    """Ultima troca automatica de cerebro, com o porque.
    So nomes de provedor e motivo curto — nunca conteudo."""
    dados = _carregar_dados()
    dados["ultima_troca"] = {
        "de": str(de or "")[:60],
        "para": str(para or "")[:40],
        "motivo": str(motivo or "")[:160],
        "quando": int(time.time())}
    return _salvar_dados(dados)


def ultima_troca():
    troca = _carregar_dados().get("ultima_troca") or {}
    return dict(troca) if troca.get("para") else None


def texto_ultima_troca(nomes=None):
    troca = ultima_troca()
    if not troca:
        return ("Última troca: nenhuma ainda — o "
                "automático ainda não precisou trocar.")
    nomes = nomes or {}
    def _nome(p):
        return nomes.get(p, p or "?")
    quando = ""
    try:
        quando = time.strftime(
            " às %H:%M", time.localtime(
                int(troca.get("quando") or 0)))
    except Exception:
        pass
    de = troca.get("de") or ""
    origem = ("saiu do %s e " % _nome(de)) if de else ""
    return ("Última troca%s: %s%s assumiu — %s."
            % (quando, origem, _nome(troca.get("para")),
               troca.get("motivo") or "troca automática"))


def _resumo_sem_ordem():
    registros = _carregar()
    if not registros:
        return None
    por_provedor = {}
    for provedor in PROVEDORES:
        amostras = [r for r in registros if r.get("provedor") == provedor]
        if not amostras:
            continue
        acertos = sum(1 for r in amostras if r.get("ok"))
        tempos = [float(r.get("segundos") or 0.0) for r in amostras]
        por_provedor[provedor] = {
            "total": len(amostras),
            "acertos": acertos,
            "taxa_acerto": (acertos / len(amostras)) if amostras else 0.0,
            "tempo_medio": (sum(tempos) / len(tempos)) if tempos else 0.0,
        }
    return por_provedor or None


def melhor_provedor():
    """O provedor com a melhor pontuacao aprendida, ou None sem historico."""
    ordem = ordem_aprendida()
    return ordem[0] if ordem else None


def texto_aprendizado():
    """Texto pronto para o rotulo da tela Cerebro, com os numeros reais.

    Ex.: "Aprendendo com o uso: Groq foi a mais rápida nas últimas 12
    respostas (média 1.8s, 92% de acerto)". Sem historico, devolve
    "Ainda aprendendo — use o chat algumas vezes".
    """
    resumo = resumo_aprendizado()
    if resumo is None or not resumo.get("melhor"):
        return "Ainda aprendendo — use o chat algumas vezes"
    melhor = resumo["melhor"]
    estat = resumo["por_provedor"][melhor]
    nome = {"groq": "Groq", "gemini": "Gemini", "nvidia": "NVIDIA", "openrouter": "OpenRouter", "grok": "Grok (só grátis)", "ollama": "Ollama"}.get(melhor, melhor)
    total = resumo["total"]
    media = estat["tempo_medio"]
    acerto = int(round(estat["taxa_acerto"] * 100))
    return (
        f"Aprendendo com o uso: {nome} foi a mais rápida nas últimas "
        f"{total} respostas (média {media:.1f}s, {acerto}% de acerto)"
    )


def ultima_resposta(provedor):
    """Ultima tentativa registrada de um provedor, ou None.

    {"ok": bool, "segundos": float, "quando": int} — e o que o
    diagnostico da aba Cerebro mostra ("ultima resposta: 2,3 s,
    deu certo"). So numeros, como o resto do arquivo."""
    provedor = (provedor or "").lower()
    for registro in reversed(_carregar()):
        if registro.get("provedor") == provedor:
            return {
                "ok": bool(registro.get("ok")),
                "segundos": float(registro.get("segundos") or 0.0),
                "quando": int(registro.get("quando") or 0),
            }
    return None
