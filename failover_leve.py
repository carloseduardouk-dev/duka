# failover_leve.py — Ultron v7.17.5 (base v7.17.4)
# v7.17.5: selo quem+porque curto.
# Failover leve surrupiado com credito do
# FreeLLMAPI (tashfeenahmed/freellmapi, licenca
# MIT): a IDEIA de pular pro proximo provedor
# quando um bate limite/cai/recusa a chave, com
# cooldown e selo de quem respondeu. Nenhum
# codigo de terceiros foi copiado e NADA do
# FreeLLMAPI e instalado: sem servico separado,
# sem roteador, sem porta nova — tudo dentro do
# proprio Ultron, sobre a escada de cerebro.py.
# Estado local fora do zip
# (cerebro_failover_estado.json): so contagem,
# motivo, cooldown e o que o provedor realmente
# informou de limite/custo. Nunca guarda chave,
# prompt, conversa nem dado sensivel.
import json
import os
import re
import time
import unicodedata

CREDITO = ("Failover leve surrupiado com crédito do "
           "FreeLLMAPI (tashfeenahmed/freellmapi, "
           "MIT) — só a ideia, nenhum código de "
           "terceiros, sem serviço separado nem "
           "porta nova: roda dentro do Ultron.")

PROVEDORES = ("ollama", "groq", "gemini", "nvidia",
              "openrouter", "grok")
# Nuvem aqui e gratis/teste ou Grok travado so-gratis: dado
# sensivel nao vai pra nenhum deles (so local).
GRATUITOS = ("groq", "gemini", "nvidia", "openrouter", "grok")
NOMES = {"ollama": "Llama daqui de casa",
         "groq": "Groq", "gemini": "Gemini",
         "nvidia": "Nemotron", "openrouter": "OpenRouter",
         "grok": "Grok (só grátis)"}

# Descanso base por motivo (segundos); falha seguida
# dobra ate o teto. Retry-After do provedor manda
# quando ele informa (com teto, pra nao dormir dias).
COOLDOWN_BASE_S = {"limite": 300, "chave_invalida": 3600,
                   # v7.28.5: queda 5xx do provedor e
                   # transitoria; descanso curto igual
                   # lento (antes dobrava ate 1 h e o
                   # Gemini sumia da conversa).
                   "caiu": 60, "sem_internet": 180,
                   # v7.27.6: lento nao e morto. 300s
                   # dobrando exilava o local/Gemini por
                   # 40 min e a conversa morria inteira
                   # (treino 21/12: volta 04:48).
                   "lento": 60, "erro": 120,
                   "modelo_invalido": 600,
                   # v7.9.4: rede distinguida de verdade
                   # (diagnostico) — DNS/timeout/sem
                   # rota descansam pouco, nao 1 h.
                   "dns": 180, "timeout": 60,
                   "sem_rota": 180, "recusado": 180,
                   "ssl": 600}
COOLDOWN_TETO_S = 3600

_MOTIVO_CURTO = {
    "limite": "bateu limite",
    "chave_invalida": "chave recusada",
    "caiu": "caiu",
    "sem_internet": "sem internet",
    "lento": "demorou demais",
    "sem_chave": "sem chave",
    "ollama_parado": "local desligado",
    "sem_modelo": "modelo local não baixado",
    "modelo_invalido": "modelo não serviu",
    "vazio": "respondeu vazio",
    "sensivel": "sensível barrado",
    "erro": "tropeçou",
    # v7.9.4: causa real, sem "sem internet"
    # generico quando foi DNS/timeout/provedor.
    "dns": "DNS falhou",
    "timeout": "demorou demais",
    "sem_rota": "sem rota de rede",
    "recusado": "provedor recusou",
    "ssl": "falha de certificado",
}


def nome(provedor):
    return NOMES.get(str(provedor or "").lower(),
                     str(provedor or "cérebro"))


def motivo_curto(motivo):
    motivo = str(motivo or "erro")
    if motivo.startswith("http_"):
        return "respondeu erro %s" % motivo[5:]
    return _MOTIVO_CURTO.get(motivo, "tropeçou")


# ------------------------------------------------ estado --
def caminho_estado(pasta=None):
    env = os.environ.get("ULTRON_CEREBRO_FAILOVER_ESTADO")
    if env and pasta is None:
        return env
    base = pasta or os.path.dirname(
        os.path.abspath(__file__))
    return os.path.join(base,
                        "cerebro_failover_estado.json")


def _dia(agora):
    return time.strftime("%Y-%m-%d",
                         time.localtime(agora))


def _item_vazio(agora):
    return {"dia": _dia(agora), "chamadas_dia": 0,
            "falhas_dia": 0, "falhas_seguidas": 0,
            "ultimo_motivo": "", "ultimo_quando": 0,
            "cooldown_ate": 0, "cooldown_motivo": "",
            "limite_info": None, "custo_info": None}


def carregar_estado(pasta=None, agora=None):
    agora = time.time() if agora is None else agora
    dados = {"provedores": {}, "ultimo_selo": None}
    try:
        with open(caminho_estado(pasta),
                  encoding="utf-8") as f:
            bruto = json.load(f) or {}
        if isinstance(bruto, dict):
            if isinstance(bruto.get("provedores"), dict):
                dados["provedores"] = bruto["provedores"]
            if isinstance(bruto.get("ultimo_selo"), dict):
                dados["ultimo_selo"] = bruto["ultimo_selo"]
            if isinstance(bruto.get("avisos_dia"), dict):
                dados["avisos_dia"] = bruto["avisos_dia"]
    except Exception:
        pass
    # Contagem do dia zera na virada (rotulada local).
    for provedor in list(dados["provedores"]):
        item = dados["provedores"].get(provedor)
        if not isinstance(item, dict) \
                or provedor not in PROVEDORES:
            dados["provedores"].pop(provedor, None)
            continue
        if item.get("dia") != _dia(agora):
            item["dia"] = _dia(agora)
            item["chamadas_dia"] = 0
            item["falhas_dia"] = 0
    return dados


def _salvar_estado(dados, pasta=None):
    try:
        caminho = caminho_estado(pasta)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def _item(dados, provedor, agora):
    item = dados["provedores"].get(provedor)
    if not isinstance(item, dict):
        item = _item_vazio(agora)
        dados["provedores"][provedor] = item
    if item.get("dia") != _dia(agora):
        item["dia"] = _dia(agora)
        item["chamadas_dia"] = 0
        item["falhas_dia"] = 0
    return item


def registrar_info(provedor, info, pasta=None,
                   agora=None):
    """Guarda SO o que o provedor informou de
    limite/custo (texto ja montado de header/
    resposta real). Sem info, nao inventa nada."""
    provedor = str(provedor or "").lower()
    if provedor not in PROVEDORES or not info:
        return False
    agora = time.time() if agora is None else agora
    dados = carregar_estado(pasta, agora)
    item = _item(dados, provedor, agora)
    mudou = False
    for campo in ("limite_info", "custo_info"):
        valor = (info or {}).get(campo)
        if isinstance(valor, dict) and valor.get("texto"):
            item[campo] = {
                "texto": str(valor["texto"])[:200],
                "fonte": str(valor.get("fonte") or "")[:60],
                "quando": int(agora)}
            mudou = True
    if (info or {}).get("retry_after_s"):
        item["retry_after_s"] = float(info["retry_after_s"])
        item["retry_quando"] = int(agora)
        mudou = True
    return _salvar_estado(dados, pasta) if mudou else False


def registrar_tentativa(provedor, ok, motivo=None,
                        info=None, pasta=None,
                        agora=None, duracao_s=None):
    """Contagem local do dia + cooldown/backoff.
    Sucesso limpa descanso; falha marca motivo e
    descansa (Retry-After informado manda, com
    teto). Nunca recebe chave nem prompt."""
    provedor = str(provedor or "").lower()
    if provedor not in PROVEDORES:
        return None
    agora = time.time() if agora is None else agora
    dados = carregar_estado(pasta, agora)
    item = _item(dados, provedor, agora)
    item["chamadas_dia"] = int(
        item.get("chamadas_dia") or 0) + 1
    item["ultimo_quando"] = int(agora)
    # v7.19.7: tempo medido (EWMA) pro roteador
    # inteligente — so numero, sem prompt/chave.
    if duracao_s is not None:
        try:
            duracao = max(0.0, float(duracao_s))
            anterior = item.get("tempo_medio_s")
            item["tempo_medio_s"] = round(
                duracao if anterior is None else
                0.65 * float(anterior) + 0.35 * duracao,
                3)
            item["ultima_duracao_s"] = round(duracao, 3)
            item["medicoes"] = int(
                item.get("medicoes") or 0) + 1
            if ok:
                item["sucessos"] = int(
                    item.get("sucessos") or 0) + 1
        except Exception:
            pass
    if ok:
        item["falhas_seguidas"] = 0
        item["ultimo_motivo"] = ""
        item["cooldown_ate"] = 0
        item["cooldown_motivo"] = ""
    else:
        motivo = str(motivo or "erro")
        item["falhas_dia"] = int(
            item.get("falhas_dia") or 0) + 1
        item["falhas_seguidas"] = int(
            item.get("falhas_seguidas") or 0) + 1
        item["ultimo_motivo"] = motivo
        base = COOLDOWN_BASE_S.get(motivo) or (
            180 if motivo.startswith("http_") else None)
        if base:
            # v7.27.6: lento/timeout tem teto curto
            # proprio; dobrar ate 1 h era exilio.
            teto = (240 if motivo in ("lento",
                                      "timeout",
                                      "caiu")
                    else COOLDOWN_TETO_S)
            espera = min(
                teto,
                base * (2 ** min(
                    3, item["falhas_seguidas"] - 1)))
            retry = (info or {}).get("retry_after_s")
            if not retry and item.get("retry_after_s") \
                    and agora - int(
                        item.get("retry_quando") or 0) < 3600:
                retry = item.get("retry_after_s")
            try:
                retry = float(retry) if retry else 0
            except Exception:
                retry = 0
            if retry > 0:
                espera = min(COOLDOWN_TETO_S,
                             max(10.0, retry))
            item["cooldown_ate"] = int(agora + espera)
            item["cooldown_motivo"] = motivo
    for campo in ("limite_info", "custo_info"):
        valor = (info or {}).get(campo)
        if isinstance(valor, dict) and valor.get("texto"):
            item[campo] = {
                "texto": str(valor["texto"])[:200],
                "fonte": str(valor.get("fonte") or "")[:60],
                "quando": int(agora)}
    _salvar_estado(dados, pasta)
    return dict(item)


def cooldowns(pasta=None, agora=None):
    """{provedor: {motivo, ate, restante_s}} de quem
    esta descansando agora (nao martelar)."""
    agora = time.time() if agora is None else agora
    ativos = {}
    dados = carregar_estado(pasta, agora)
    for provedor, item in dados["provedores"].items():
        ate = int((item or {}).get("cooldown_ate") or 0)
        if ate > agora:
            ativos[provedor] = {
                "motivo": item.get("cooldown_motivo")
                          or item.get("ultimo_motivo")
                          or "limite",
                "ate": ate,
                "restante_s": int(ate - agora)}
    return ativos


def em_cooldown(provedor, pasta=None, agora=None):
    return cooldowns(pasta, agora).get(
        str(provedor or "").lower())


def liberar_cooldown(provedor, pasta=None,
                     agora=None):
    """Key nova testou OK (v7.9.4): o provedor sai
    do descanso na hora e volta ao normal da
    escada, sem esperar o cooldown vencer. True
    se ele estava descansando. Sem contar chamada,
    sem guardar chave."""
    provedor = str(provedor or "").lower()
    if provedor not in PROVEDORES:
        return False
    agora = time.time() if agora is None else agora
    dados = carregar_estado(pasta, agora)
    item = dados["provedores"].get(provedor)
    if not isinstance(item, dict):
        return False
    estava = int(item.get("cooldown_ate") or 0) > agora
    if not estava:
        return False
    item["cooldown_ate"] = 0
    item["cooldown_motivo"] = ""
    item["falhas_seguidas"] = 0
    item["ultimo_motivo"] = ""
    _salvar_estado(dados, pasta)
    return True


def registrar_selo(usado, falhas=None, pasta=None,
                   agora=None, modelo=""):
    """Quem respondeu por ultimo (+ trocas), pra
    'quem respondeu' sem chamar cerebro. So nome
    de provedor e motivo curto."""
    if not usado:
        return None
    agora = time.time() if agora is None else agora
    dados = carregar_estado(pasta, agora)
    trocas = [{"provedor": f.get("provedor"),
               "motivo": f.get("motivo") or "erro"}
              for f in (falhas or [])
              if isinstance(f, dict)
              and not f.get("previa")
              and f.get("provedor")
              and f.get("provedor") != usado]
    dados["ultimo_selo"] = {
        "provedor": str(usado), "trocas": trocas[:4],
        "modelo": str(modelo or ""),
        "quando": int(agora),
        "texto": selo_failover(usado, falhas,
                               modelo=modelo)}
    _salvar_estado(dados, pasta)
    return dict(dados["ultimo_selo"])


def ultimo_selo(pasta=None):
    return carregar_estado(pasta).get("ultimo_selo")


# --------------------------------------- limite/custo real --
def _num(valor):
    try:
        numero = float(str(valor).strip())
    except Exception:
        return None
    return numero


def _fmt_num(numero):
    if numero is None:
        return ""
    if float(numero) == int(numero):
        return str(int(numero))
    return ("%.4f" % numero).rstrip("0").rstrip(".")


def extrair_info_limite_custo(cabecalhos=None, dados=None,
                              status=None):
    """Le SO o que o provedor informou de verdade:
    headers x-ratelimit-*/retry-after e usage/cost
    do corpo. Nada informado = dict sem limite/
    custo (a tela mostra 'nao informado'). Nunca
    estima preco nem quota."""
    cab = {}
    for chave, valor in (cabecalhos or {}).items():
        cab[str(chave).lower()] = str(valor)
    dados = dados if isinstance(dados, dict) else {}
    info = {}
    retry = _num(cab.get("retry-after"))
    if retry is not None and retry > 0:
        info["retry_after_s"] = retry
    partes = []
    rotulos = (
        ("x-ratelimit-limit-requests", "pedidos"),
        ("x-ratelimit-remaining-requests",
         "pedidos restantes"),
        ("x-ratelimit-limit-tokens", "tokens"),
        ("x-ratelimit-remaining-tokens",
         "tokens restantes"),
        ("x-ratelimit-limit", "limite"),
        ("x-ratelimit-remaining", "restante"),
        ("ratelimit-limit", "limite"),
        ("ratelimit-remaining", "restante"),
    )
    vistos = set()
    for chave, rotulo in rotulos:
        numero = _num(cab.get(chave))
        if numero is not None and rotulo not in vistos:
            vistos.add(rotulo)
            partes.append("%s: %s" % (rotulo,
                                      _fmt_num(numero)))
    for chave in ("x-ratelimit-reset-requests",
                  "x-ratelimit-reset-tokens",
                  "x-ratelimit-reset", "ratelimit-reset"):
        if cab.get(chave):
            partes.append("renova em %s"
                          % cab[chave][:30])
            break
    if retry is not None and retry > 0:
        partes.append("esperar %s s (Retry-After)"
                      % _fmt_num(retry))
    if partes:
        info["limite_info"] = {
            "texto": "; ".join(partes),
            "fonte": "header do provedor"}
    uso = dados.get("usage") \
        if isinstance(dados.get("usage"), dict) else {}
    custo = None
    for fonte_dict in (uso, dados):
        for chave in ("cost", "total_cost", "custo"):
            if isinstance(fonte_dict, dict) \
                    and fonte_dict.get(chave) is not None:
                custo = _num(fonte_dict.get(chave))
                if custo is not None:
                    break
        if custo is not None:
            break
    if custo is not None:
        info["custo_info"] = {
            "texto": "US$ %s na última chamada "
                     "(informado pelo provedor)"
                     % _fmt_num(custo),
            "fonte": "resposta do provedor"}
    elif uso:
        tokens = []
        for chave, rotulo in (
                ("prompt_tokens", "entrada"),
                ("completion_tokens", "saída"),
                ("total_tokens", "total"),
                ("input_tokens", "entrada"),
                ("output_tokens", "saída")):
            numero = _num(uso.get(chave))
            if numero is not None:
                tokens.append("%s %s" % (
                    rotulo, _fmt_num(numero)))
        if tokens:
            # Uso informado nao e custo: rotula certo.
            info["custo_info"] = {
                "texto": "custo não informado; uso "
                         "informado: %s tokens"
                         % ", ".join(tokens),
                "fonte": "resposta do provedor"}
    return info


def texto_limite_custo(provedor, item=None):
    item = item or {}
    if provedor == "ollama":
        limite = "não se aplica (local)"
    else:
        limite = ((item.get("limite_info") or {})
                  .get("texto") or "não informado")
    custo = ((item.get("custo_info") or {})
             .get("texto") or "não informado")
    return limite, custo


def linhas_limites(pasta=None, agora=None):
    """Uma linha honesta por provedor pra tela
    Cerebro/comando local. Contagem e LOCAL,
    rotulada; limite/custo so o informado."""
    agora = time.time() if agora is None else agora
    dados = carregar_estado(pasta, agora)
    descansando = cooldowns(pasta, agora)
    linhas = []
    for provedor in PROVEDORES:
        item = dados["provedores"].get(provedor) or {}
        limite, custo = texto_limite_custo(provedor, item)
        curto = {"ollama": "Llama (local)",
                 "groq": "Groq", "gemini": "Gemini",
                 "nvidia": "Nemotron",
                 "openrouter": "OpenRouter"}[provedor]
        linha = ("%s: limite: %s · custo: %s · "
                 "contagem local hoje: %d chamada(s), "
                 "%d falha(s)"
                 % (curto, limite, custo,
                    int(item.get("chamadas_dia") or 0),
                    int(item.get("falhas_dia") or 0)))
        cd = descansando.get(provedor)
        if cd:
            linha += (" · descansando (%s) até %s"
                      % (motivo_curto(cd["motivo"]),
                         time.strftime(
                             "%H:%M",
                             time.localtime(cd["ate"]))))
        linhas.append(linha)
    return linhas


def texto_limites(pasta=None, agora=None):
    selo = ultimo_selo(pasta)
    quem = ""
    if selo and selo.get("provedor"):
        quem = (" Quem respondeu por último: %s."
                % nome(selo["provedor"]))
    return ("Limites dos cérebros, Senhor — "
            "limite/custo só o que o provedor "
            "informou de verdade; o resto é "
            "contagem local daqui.%s\n%s"
            % (quem, "\n".join(
                linhas_limites(pasta, agora))))


def texto_quem_respondeu(usado=None, pasta=None):
    selo = ultimo_selo(pasta)
    if usado:
        return ("Quem respondeu por último foi o "
                "%s, Senhor." % nome(usado))
    if selo and selo.get("texto"):
        return ("Senhor: %s." % selo["texto"].lstrip(
            "☁⬢ ").strip())
    if selo and selo.get("provedor"):
        return ("Quem respondeu por último foi o "
                "%s, Senhor." % nome(selo["provedor"]))
    return ("Ainda ninguém respondeu nesta "
            "sessão, Senhor. Faz uma pergunta que "
            "o selo na Conversa nomeia quem "
            "respondeu.")


# --------------------------------------------- selo/troca --
def pode_avisar(chave, pasta=None, agora=None):
    """v7.16.1 (Prova Real): aviso de chave/falha
    no maximo UMA vez por dia por provedor+motivo,
    persistido. Na primeira vez devolve True e ja
    marca; depois False — sem martelar o Senhor
    a cada resposta. Nunca bloqueia a resposta."""
    dados = carregar_estado(pasta, agora)
    avisos = dados.setdefault("avisos_dia", {})
    if not isinstance(avisos, dict):
        avisos = dados["avisos_dia"] = {}
    dia = _dia(agora or time.time())
    if avisos.get(chave) == dia:
        return False
    avisos[chave] = dia
    _salvar_estado(dados, pasta)
    return True


def _trocas(falhas, usado=None):
    return [f for f in (falhas or [])
            if isinstance(f, dict)
            and not f.get("previa")
            and f.get("provedor")
            and f.get("provedor") != usado]


def selo_failover(usado, falhas=None, modelo=""):
    """Selo visivel CURTO de uma linha: QUEM
    respondeu e POR QUE (v7.17.5, ordem do
    Senhor). Sem troca, so quem; com troca, o
    primeiro que falhou + motivo curto —
    'usei o Gemini · Groq chave recusada'. O
    aviso detalhado continua uma vez por dia;
    o selo e rotulo da tela, nao nag na conversa."""
    if not usado:
        return "⬢ nenhum cérebro respondeu"
    icone = "⬢" if usado in ("ollama", "local") else "☁"
    if usado == "local":
        base = "resolvi aqui no PC"
    elif usado == "ollama":
        base = "pensei com o Llama daqui de casa"
        if modelo:
            base += " (%s)" % modelo
    else:
        base = "usei o %s" % nome(usado)
    trocas = _trocas(falhas, usado)
    if trocas:
        # Por que mais importante primeiro: chave
        # recusada/limite explicam mais que lento.
        _prio = {"chave_invalida": 0, "limite": 1,
                 "modelo_invalido": 2, "sem_chave": 3}
        primeira = min(trocas, key=lambda f: _prio.get(
            f.get("motivo"), 9))
        base += " · %s %s" % (
            nome(primeira.get("provedor")),
            motivo_curto(primeira.get("motivo")))
    return ("%s %s" % (icone, base))[:90]


def aviso_troca(usado, falhas=None, pasta=None,
                agora=None):
    """Aviso detalhado de troca: so na primeira
    vez do dia por provedor+motivo (v7.16.1).
    Depois, silencio — o selo curto basta."""
    trocas = _trocas(falhas, usado)
    if not usado or not trocas:
        return ""
    novas = [f for f in trocas if pode_avisar(
        "%s:%s" % (f.get("provedor"),
                   f.get("motivo")), pasta, agora)]
    if not novas:
        return ""
    partes = ["%s %s" % (nome(f.get("provedor")),
                         motivo_curto(f.get("motivo")))
              for f in novas[:2]]
    # v7.19.3: uma linha curta, sem textao de selo.
    return ("☁ %s; respondeu %s, Senhor."
            % ("; ".join(partes), nome(usado)))[:110]


def confessar_todos_mortos(falhas=None, pasta=None,
                           agora=None):
    """Todos mortos: detalhe so uma vez por dia
    (v7.16.1); depois confissao curta sem repetir
    provedor/chave. Sem fingir resposta."""
    tentadas = [f for f in (falhas or [])
                if isinstance(f, dict)
                and f.get("provedor")]
    reais = [f for f in tentadas if not f.get("previa")]
    usar = reais or tentadas
    if not usar:
        return ("Não consegui pensar agora, Senhor. "
                "Comando local conhecido eu faço.")
    if not any(pode_avisar(
            "mortos:%s:%s" % (f.get("provedor"),
                              f.get("motivo")),
            pasta, agora) for f in usar):
        return ("Não consegui pensar agora, Senhor. "
                "Comando local conhecido eu faço.")
    partes = []
    for falha in usar[:4]:
        parte = "%s %s" % (
            nome(falha.get("provedor")),
            motivo_curto(falha.get("motivo")))
        # v7.9.4: descansando confessa a hora de
        # volta, em vez de so "sem cerebro".
        ate = falha.get("ate") or 0
        if falha.get("descansando") and ate:
            parte += " (volta %s)" % time.strftime(
                "%H:%M", time.localtime(float(ate)))
        if parte not in partes:
            partes.append(parte)
    return ("Não consegui pensar agora, Senhor (%s). "
            "Não executei nada disso; comando local conhecido eu faço."
            % "; ".join(partes))


# ----------------------------------------- nota de contexto --
_SEGREDO_RE = re.compile(
    r"\b(senha|password|token|api[_ ]?key|chave|"
    r"segredo|credencial)\b\s*[:=]\s*\S+"
    r"|\b(sk-|gsk_|AIza|nvapi-|gh[pousr]_|"
    r"github_pat_)[A-Za-z0-9_\-]{8,}"
    r"|\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"
    r"|[\w.+-]+@[\w-]+\.[\w.]+", re.IGNORECASE)


from texto_comum import sem_acento as _sem_acento


def resumo_curto_local(texto, limite=320):
    """Resumo curto local do pedido/conversa:
    linhas limpas, sem segredo nem linha sensivel,
    truncado. Nada disso sai daqui alem do proximo
    provedor da escada (e sensivel nem chega la)."""
    linhas = []
    try:
        import provedor_openai as _po
        linha_sensivel = _po.linha_sensivel
    except Exception:
        linha_sensivel = lambda _l: False
    for linha in str(texto or "").splitlines():
        linha = linha.strip()
        if not linha or _SEGREDO_RE.search(linha):
            continue
        try:
            if linha_sensivel(linha):
                continue
        except Exception:
            pass
        # Persona/memoria longa nao e resumo do pedido.
        if len(linha) > 240:
            linha = linha[:240].rsplit(" ", 1)[0] + "..."
        linhas.append(linha)
        if sum(len(l) for l in linhas) > limite:
            break
    limpo = " ".join(linhas).strip()
    if len(limpo) > limite:
        limpo = limpo[:limite].rsplit(" ", 1)[0] + "..."
    return limpo


def nota_contexto(falhas, pergunta=None,
                  conversa_recente=None):
    """Nota curta que viaja pro proximo provedor
    na troca: o que falhou + resumo curto local
    do pedido/conversa recente, sem segredo e
    sem dado sensivel."""
    trocas = _trocas(falhas)
    quem = "; ".join(
        "%s %s" % (nome(f.get("provedor")),
                   motivo_curto(f.get("motivo")))
        for f in trocas[:3]) or "o anterior falhou"
    resumo = resumo_curto_local(
        conversa_recente or pergunta or "")
    nota = ("[Nota local de troca de cérebro: %s; "
            "segue o mesmo pedido do Senhor, sem "
            "recomeçar do zero." % quem)
    if resumo:
        nota += " Resumo curto local: %s" % resumo
    nota += "]"
    return nota[:700]


def filtrar_sensivel(ordem, decisao=None):
    """Sensivel/privado: so o local. Groq/Gemini/
    Nemotron/OpenRouter sao gratuitos/teste —
    nenhum recebe WhatsApp/e-mail/agenda/segredo/
    arquivo pessoal. Segredo: ordem vazia."""
    decisao = decisao or {}
    ordem = list(ordem or [])
    if decisao.get("destino") == "nenhum":
        return []
    if decisao.get("sensivel") or decisao.get("privado"):
        return [i for i in ordem if i[0] == "ollama"]
    return ordem
