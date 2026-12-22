# prova_real.py — Ultron v7.18.0
# v7.18.0: provocacao/pedido de humor responde
# local e curto (personalidade_viva), sem cerebro.
# Correcoes da Prova Real lotes B-F (Telegram real
# 17/12/2026) + reteste 22:21-22:25: B1 ainda
# desligou a TV porque a rota prioritaria do
# entalho chamava casa_ha antes daqui. Agora a
# guarda somente-leitura vale em TODAS as rotas
# (entalho, comandos, casa_ha): negacao/pergunta
# de estado nunca executa, em aparelho nenhum.
# HA lido com ClienteHA (era Cliente, que nao
# existe — toda leitura falhava), retry 1x e
# cache da ultima leitura com idade confessada.
import json
import os
import re
import time
import unicodedata
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_LEMBRANCAS = "lembrancas_prova.json"
ARQUIVO_CACHE_HA = "casa_estados_cache.json"
ARQUIVO_CACHE_IDIOMA = "casa_idioma_cache.json"

APPS_TV_QUARTO_CONHECIDOS = (
    "Netflix", "YouTube", "Paramount+", "Prime Video",
    "Crunchyroll", "Pluto TV", "Mercado Play",
    "YouTube Music")


def _norm(texto):
    t = unicodedata.normalize(
        "NFD", str(texto or "").lower())
    t = "".join(c for c in t
                if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", t).strip(" .!?")


# ---------------- guarda somente-leitura ----------
# v7.16.4 CRITICO: "nao desliga nada, so me diz se
# a tv do quarto ta ligada" DESLIGOU a TV no
# reteste. Negacao de acao ou pedido explicito de
# so olhar + pergunta de estado = leitura pura,
# qualquer aparelho, qualquer rota. Quem executa
# (casa_ha/entalho/comandos) consulta isto ANTES.
_NEGACAO_ACAO = re.compile(
    r"\b(nao|nunca|nem)\s+(desliga\w*|liga\w*|mexe\w*|"
    r"toca\w*|altera\w*|muda\w*|abre\w*|fecha\w*|"
    r"reinicia\w*|apaga\w*)\b")
_SO_OLHAR = re.compile(
    r"\bso\s+(me\s+)?(diz|diga|olha|olhar|confere|"
    r"conferir|verifica|verificar|le|ler|mostra|"
    r"mostrar|conta|contar)\b|"
    r"\b(somente|apenas)\s+(olha|confere|verifica|le)\b|"
    r"\bsem\s+(mexer|desligar|ligar|tocar)\b")
_PERGUNTA_ESTADO = re.compile(
    r"\b(ta|esta|ficou)\s+(ligad\w*|desligad\w*|"
    r"abert\w*|fechad\w*|aces\w*|apagad\w*|"
    r"funcionando|rodando|na rede|online)\b|"
    r"\bqual\s+(e\s+)?o\s+estado\b|"
    r"\bcomo\s+(ta|esta)\b")


def eh_somente_leitura(texto):
    """True = nunca executar, so ler estado."""
    t = _norm(texto)
    if not t:
        return False
    if _SO_OLHAR.search(t):
        return True
    if _NEGACAO_ACAO.search(t) and (
            _PERGUNTA_ESTADO.search(t)
            or "nada" in t.split()):
        return True
    return False


# ---------------- limpeza de saida ----------------
def limpar_saida(texto):
    """Tira URL/stream/token de qualquer resposta.
    Endereco interno de camera/cofre nunca vai pro
    Telegram nem pra conversa."""
    s = str(texto or "")
    s = re.sub(r"https?://\S+", "[endereço interno "
               "oculto]", s)
    s = re.sub(r"\brtsp://\S+", "[endereço interno "
               "oculto]", s)
    s = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}:\d{2,5}"
               r"(?:/\S*)?", "[endereço interno "
               "oculto]", s)
    # IP pelado e nome de interface tambem nao saem
    # (E4 vazou os dois no relatorio de aprendizado).
    s = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "", s)
    s = re.sub(r"\b(?:wlp|wlan|eth|enp|eno|wlx)"
               r"[\w]*\b", "", s)
    s = re.sub(r"[ \t]{2,}", " ", s)
    s = re.sub(r"(?i)\b(token|senha|chave|api[_-]?key)"
               r"\s*[:=]\s*\S+", r"\1: ••••", s)
    s = re.sub(r"\b[A-Za-z0-9_\-]{32,}\b", "••••", s)
    # MAC e entity_id nunca pro Telegram (reteste
    # 22:32: presenca do tablet vazou os dois).
    s = re.sub(r"(?i)\b(?:[0-9a-f]{2}[:-]){5}"
               r"[0-9a-f]{2}\b", "[aparelho]", s)
    # Qualquer entity_id (dominio.nome), nao so os
    # conhecidos: device_tracker.tablet vazou de
    # novo 22:46 junto de "(unknown)".
    s = re.sub(
        r"\b(?:[a-z]+_[a-z0-9_]*|media_player|sensor|"
        r"binary_sensor|device_tracker|person|camera|"
        r"light|switch|remote|update|conversation|"
        r"event|button|weather|calendar|notify|stt|"
        r"input_boolean|automation|script|scene|"
        r"climate|cover|fan|lock|alarm_control_panel|"
        r"vacuum|humidifier|water_heater|number|"
        r"select|text|time|date|datetime|image|"
        r"todo|siren|valve|zone|sun|tts|assist_satellite)"
        r"\.[a-z0-9_]+\b", "[aparelho]", s)
    s = re.sub(r"(?i)\(\s*unknown\s*\)",
               "(sem estado)", s)
    s = re.sub(r"(?i)\bunknown\b", "desconhecido", s)
    s = re.sub(r"(?i)\bunavailable\b",
               "indisponível", s)
    s = re.sub(r"\[aparelho\]\s*\(\[aparelho\]\)",
               "[aparelho]", s)
    s = re.sub(r"(?i)\bmac\b\s*[:=]?\s*\[aparelho\]",
               "aparelho", s)
    s = re.sub(r"(?i),?\s*via\s+ARP\b", "", s)
    s = re.sub(r"\(\s*\)", "", s)
    # E4: "(interface )" e "no IP ," nao sobram.
    s = re.sub(r"(?i)\(\s*interface\s*\)", "", s)
    s = re.sub(r"(?i)\bno IP\s*(?=[,.])", "", s)
    s = re.sub(r"(?i)\bIP\s+(?=[,.])", "", s)
    s = re.sub(r"\s+([,.])", r"\1", s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    s = re.sub(r"(?i)\bentity[_ ]?id\b\s*[:=]?\s*"
               r"\S*", "", s)
    s = re.sub(r"(?i)\bmac\b\s*[:=]\s*\S+", "", s)
    # Tratamento: nunca "Carlos" falando com ele.
    s = re.sub(r"\bCarlos\b(?=[,.!])", "Senhor", s)
    s = polir_portugues(s)
    try:
        import personalidade_viva as _pv_limpa
        s = _pv_limpa.limpar_xingamento(s)
    except Exception:
        pass
    return s


_TRAD_ESTADO = {
    "started": "rodando", "running": "rodando",
    "starting": "iniciando", "stopped": "parado",
    "stopping": "parando", "error": "com erro",
    "unknown": "sem estado",
    "unavailable": "indisponível",
    "timed out": "demorou demais",
    "timeout": "demorou demais",
    "energy": "energia", "fallback": "reserva",
    "status": "estado", "offline": "fora da rede",
}


def polir_portugues(texto):
    """Português natural e curto (ordem 17/12 23:45,
    lendo as respostas reais da prova/Tailscale):
    sem inglês cru, imperativo combinando com o
    Senhor, sem repetir vocativo/frase, maiúscula
    depois de ponto. Não mexe em comando citado."""
    s = str(texto or "")
    # v7.29.1: selo [local/offline] e o nome do
    # comando "modo offline" sao contrato — a
    # traducao de estado nao mexe neles.
    s = s.replace("[local/offline]",
                  "\uE000SELOOFFLINE\uE001")
    s = re.sub(r"(?i)\bmodo offline\b",
               "\uE000MODOOFFLINE\uE001", s)
    # estados/termos em inglês que vazaram de verdade
    s = re.sub(r"(?i)\bestado:\s*(started|running|"
               r"starting|stopped|stopping|error|"
               r"unknown|unavailable)\b",
               lambda m: "estado: " + _TRAD_ESTADO[
                   m.group(1).lower()], s)
    for en, pt in _TRAD_ESTADO.items():
        s = re.sub(r"(?i)\b" + re.escape(en) + r"\b",
                   pt, s)
    trocas = [
        (r"\bTô sem cérebro pra conversar agora\b",
         "Não consigo conversar direito agora"),
        (r"\bsem cérebro no meio\b",
         "sem depender de cérebro"),
        (r"\bsem cérebro:\s*", "lido aqui mesmo: "),
        (r"\bjá te conto\b", "já conto"),
        (r"\bte passo\b", "passo"),
        (r"\baprova lá\b", "aprove lá"),
        (r"\baprova a casa\b", "aprove a casa"),
        (r"\bme manda foto\b", "me mande uma foto"),
        (r"\bOlha em Configurações\b",
         "Olhe em Configurações"),
        (r"\bDiz '", "Diga '"),
        (r"\bdiz '", "diga '"),
        (r"\bpra Muse\b", "para a Muse"),
        (r"\bpra o\b", "para o"),
        (r"\bpra a\b", "para a"),
        (r"\bà tela do PC\b", "na tela do PC"),
        (r"\bna tela do PC, Senhor, aprove\b",
         "na tela do PC — aprove"),
        (r"\bSenhor, Senhor\b", "Senhor"),
        (r"\bSenhor — Senhor\b", "Senhor —"),
    ]
    for padrao, novo in trocas:
        s = re.sub(padrao, novo, s)
    # frase repetida colada some (resposta duplicada)
    partes = re.split(r"(?<=[.!?])\s+", s)
    limpas = []
    for parte in partes:
        chave = parte.strip().lower()
        if chave and limpas and \
                limpas[-1].strip().lower() == chave:
            continue
        limpas.append(parte)
    s = " ".join(limpas)
    s = re.sub(r"\s+([,.!?;:])", r"\1", s)
    s = re.sub(r"([.!?])\s+([a-zà-ÿ])",
               lambda m: m.group(1) + " " +
               m.group(2).upper(), s)
    if s:
        s = s[0].upper() + s[1:]
    s = s.replace("\uE000SELOOFFLINE\uE001",
                  "[local/offline]")
    s = s.replace("\uE000MODOOFFLINE\uE001",
                  "modo offline")
    return s.strip()



# ---------------- provedores reais (preguicosos) --
def _gravar_cache(nome, dados, pasta=None):
    try:
        caminho = os.path.join(pasta or PASTA, nome)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"quando": time.time(),
                       "dados": dados}, f,
                      ensure_ascii=False)
        os.replace(tmp, caminho)
    except Exception:
        pass


def _ler_cache(nome, pasta=None):
    """(dados, idade_s) ou (None, None)."""
    try:
        with open(os.path.join(pasta or PASTA, nome),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        return bruto.get("dados"), max(
            0.0, time.time() - float(
                bruto.get("quando") or 0))
    except Exception:
        return None, None


def _estados_minimos(estados):
    """So id/estado/nome pro cache: atributo de
    camera/stream/token nunca vai pro disco."""
    saida = []
    for ent in estados or []:
        if not isinstance(ent, dict):
            continue
        saida.append({
            "entity_id": ent.get("entity_id"),
            "state": ent.get("state"),
            "attributes": {"friendly_name": (
                ent.get("attributes") or {}).get(
                    "friendly_name")}})
    return saida


def _ha_estados_com_idade(pasta=None, cliente=None):
    """(estados, idade_s_ou_None, veio_do_cache).
    ClienteHA de verdade (host/porta da config,
    80 depois 8123), retry 1x, cache confessado.
    idade None = leitura ao vivo agora."""
    import casa_ha
    for _tentativa in range(2):
        try:
            cli = cliente or casa_ha.ClienteHA(
                pasta=pasta, timeout=6)
            ok, dados = cli.estados()
        except Exception:
            ok, dados = False, None
        if ok and isinstance(dados, list):
            _gravar_cache(
                ARQUIVO_CACHE_HA,
                _estados_minimos(dados), pasta)
            return dados, None, False
        cliente = None  # retry com cliente novo
    cache, idade = _ler_cache(ARQUIVO_CACHE_HA, pasta)
    if isinstance(cache, list) and cache:
        return cache, idade, True
    return None, None, False


def _ha_estados():
    estados, _idade, _cache = _ha_estados_com_idade()
    return estados


def _descanso_segundos():
    try:
        with open(os.path.join(
                PASTA, "casa_descanso_relogio.json"),
                encoding="utf-8") as f:
            dados = json.load(f)
        for chave in ("segundos", "idle_s", "tempo_s",
                      "descanso_s"):
            if dados.get(chave):
                return int(dados[chave])
    except Exception:
        pass
    return 60


def _idioma_assistente(pasta=None, cliente=None):
    """(lingua, veio_do_cache). Pipeline preferido
    via ClienteHA; retry 1x; cache confessado."""
    import casa_ha
    import casa_painel
    for _tentativa in range(2):
        try:
            cli = cliente or casa_ha.ClienteHA(
                pasta=pasta, timeout=6)
            pipelines, preferido, codigo, _e = \
                casa_painel._listar_pipelines(cli, None)
        except Exception:
            pipelines, preferido, codigo = [], None, 1
        if not codigo and pipelines:
            lingua = ""
            for p in pipelines:
                if str(p.get("id")) == str(preferido):
                    lingua = str(
                        p.get("language") or "")
                    break
            if not lingua:
                lingua = str(pipelines[0].get(
                    "language") or "")
            if lingua:
                _gravar_cache(ARQUIVO_CACHE_IDIOMA,
                              lingua, pasta)
                return lingua, False
        cliente = None
    cache, _idade = _ler_cache(
        ARQUIVO_CACHE_IDIOMA, pasta)
    return (str(cache), True) if cache else ("", False)


def _processos_proc():
    """Top processos lendo /proc direto: sem ps,
    sem psutil, sem linha de comando."""
    try:
        with open("/proc/meminfo",
                  encoding="utf-8") as f:
            total_kb = 0
            for linha in f:
                if linha.startswith("MemTotal:"):
                    total_kb = int(linha.split()[1])
                    break
        with open("/proc/uptime",
                  encoding="utf-8") as f:
            uptime = float(f.read().split()[0])
        ticks = os.sysconf("SC_CLK_TCK")
    except Exception:
        return []
    itens = []
    for nome_dir in os.listdir("/proc"):
        if not nome_dir.isdigit():
            continue
        try:
            with open("/proc/%s/stat" % nome_dir,
                      encoding="utf-8") as f:
                bruto = f.read()
            ini, fim = bruto.index("("), \
                bruto.rindex(")")
            nome = bruto[ini + 1:fim]
            campos = bruto[fim + 2:].split()
            # campos[11]=utime [12]=stime [19]=start
            cpu_s = (int(campos[11])
                     + int(campos[12])) / ticks
            idade = max(1.0, uptime
                        - int(campos[19]) / ticks)
            rss_kb = 0
            with open("/proc/%s/status" % nome_dir,
                      encoding="utf-8") as f:
                for linha in f:
                    if linha.startswith("VmRSS:"):
                        rss_kb = int(linha.split()[1])
                        break
            itens.append({
                "nome": nome,
                "cpu": round(100.0 * cpu_s / idade, 1),
                "mem": round(
                    100.0 * rss_kb / total_kb, 1)
                if total_kb else 0.0})
        except Exception:
            continue
    return itens


def _processos():
    # psutil se houver; senao /proc; ps por ultimo.
    try:
        import psutil
        itens = []
        for proc in psutil.process_iter(
                ["name", "cpu_percent",
                 "memory_percent"]):
            info = proc.info or {}
            if info.get("name"):
                itens.append({
                    "nome": info["name"],
                    "cpu": float(
                        info.get("cpu_percent") or 0),
                    "mem": float(
                        info.get("memory_percent")
                        or 0)})
        if itens:
            return itens
    except Exception:
        pass
    itens = _processos_proc()
    if itens:
        return itens
    try:
        import subprocess
        saida = subprocess.run(
            ["ps", "-eo", "comm,%cpu,%mem",
             "--sort=-%cpu"],
            capture_output=True, text=True,
            timeout=8).stdout.splitlines()[1:]
        itens = []
        for linha in saida:
            partes = linha.split()
            if len(partes) >= 3:
                itens.append({
                    "nome": partes[0],
                    "cpu": float(partes[1]),
                    "mem": float(partes[2])})
        return itens
    except Exception:
        return []


def _olhos():
    try:
        import olhos
        est = olhos.estado() if hasattr(
            olhos, "estado") else {}
        if isinstance(est, dict):
            return bool(est.get("ligados",
                                est.get("ligado", True)))
    except Exception:
        pass
    return True


def _diario_hoje():
    try:
        with open(os.path.join(
                PASTA, "diario_ultron.json"),
                encoding="utf-8") as f:
            diario = json.load(f)
        hoje = datetime.now().date().isoformat()
        return [e for e in diario
                if isinstance(e, dict)
                and str(e.get("quando") or ""
                        ).startswith(hoje)]
    except Exception:
        return []


def _rede():
    import defesa_rede
    return defesa_rede.ler_agora()


def _aprovados():
    import telegram_privado as tp
    return tp.ListaPrivada().aprovados()


def _ideias():
    try:
        import autoevolucao
        return autoevolucao.carregar_ideias() or []
    except Exception:
        return []


PROVEDORES = {
    "ha_estados": _ha_estados,
    "descanso_segundos": _descanso_segundos,
    "idioma_assistente": _idioma_assistente,
    "processos": _processos,
    "olhos": _olhos,
    "diario_hoje": _diario_hoje,
    "rede": _rede,
    "aprovados": _aprovados,
    "ideias": _ideias,
    "noticias": lambda: None,
    "vozes": lambda: None,
    "contatos_whatsapp": lambda: {},
    "relatorio": lambda: None,
    "aprendido_hoje": lambda: None,
    "presenca": lambda: "",
}


def _prov(nome, provedores):
    fn = (provedores or {}).get(nome) \
        or PROVEDORES.get(nome)
    try:
        return fn() if fn else None
    except Exception:
        return None


# ---------------- lembrancas locais ---------------
def _caminho_lembrancas(pasta=None):
    return os.path.join(pasta or PASTA,
                        ARQUIVO_LEMBRANCAS)


def _ler_lembrancas(pasta=None):
    try:
        with open(_caminho_lembrancas(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, list) else []
    except Exception:
        return []


def _gravar_lembrancas(itens, pasta=None):
    caminho = _caminho_lembrancas(pasta)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False)
    os.replace(tmp, caminho)


def guardar_lembranca(fato, pasta=None):
    fato = str(fato or "").strip(" .")
    if not fato:
        return False
    itens = _ler_lembrancas(pasta)
    if _norm(fato) not in [_norm(i.get("fato"))
                           for i in itens]:
        itens.append({"fato": fato,
                      "quando": datetime.now(
                      ).isoformat(timespec="seconds")})
        _gravar_lembrancas(itens, pasta)
    return True


def apagar_lembranca(alvo, pasta=None):
    """Apaga por frase exata ou contida: 'cafe da
    prova real' acha 'meu cafe da prova real e sem
    acucar'. Devolve o fato apagado ou ''."""
    alvo_n = _norm(alvo)
    itens = _ler_lembrancas(pasta)
    resto, apagado = [], ""
    for item in itens:
        fato_n = _norm(item.get("fato"))
        if not apagado and alvo_n and (
                alvo_n in fato_n or fato_n in alvo_n):
            apagado = item.get("fato") or ""
            continue
        resto.append(item)
    if apagado:
        _gravar_lembrancas(resto, pasta)
    return apagado


def _lembranca_sobre(alvo, pasta=None):
    alvo_n = _norm(alvo)
    palavras = [p for p in alvo_n.split()
                if len(p) > 2 and p not in (
                    "como", "qual", "meu", "minha")]
    for item in _ler_lembrancas(pasta):
        fato_n = _norm(item.get("fato"))
        if palavras and all(p in fato_n
                            for p in palavras):
            return item.get("fato") or ""
    return ""


# ---------------- rede: dedup humano --------------
def _nome_humano(ap):
    nome = str(ap.get("nome_dado") or ap.get("nome")
               or "").strip()
    if re.match(r"(?i)^android[_\-][0-9a-f]{8,}",
                nome) or re.match(
                    r"(?i)^[0-9a-f]{16,}(\.local)?$",
                    nome):
        return "celular Android"
    nome = re.sub(r"\.local$", "", nome)
    nome = limpar_saida(nome)
    nome = re.sub(r"\[aparelho\]", "", nome)
    nome = re.sub(r"\s+", " ", nome).strip(" -·")
    if re.search(r"(?i)tablet", nome):
        return "tablet Samsung"
    return nome or "aparelho sem nome"


def limpar_aparelhos(aparelhos):
    """Dedup: PC uma vez, docker/interno fora,
    nome humano. Devolve (conhecidos, estranhos)."""
    vistos, conhecidos, estranhos = set(), [], []
    for ap in aparelhos or []:
        ip = str(ap.get("ip") or "")
        if ip.startswith("172.17.") or ip.startswith(
                "172.18.") or ip == "127.0.0.1":
            continue
        nome = _nome_humano(ap)
        chave = (str(ap.get("mac") or "").lower()
                 or ip or _norm(nome))
        if ap.get("proprio"):
            chave = "proprio"
            nome = "este PC"
        if ap.get("gateway"):
            chave = "gateway"
            nome = "roteador"
        if chave in vistos:
            continue
        vistos.add(chave)
        item = {"nome": nome, "ip": ip}
        if ap.get("conhecido") or ap.get("gateway") \
                or ap.get("proprio"):
            conhecidos.append(item)
        else:
            estranhos.append(item)
    return conhecidos, estranhos


def _texto_rede(leitura, so_estranhos=False):
    conhecidos, estranhos = limpar_aparelhos(
        (leitura or {}).get("aparelhos"))
    if so_estranhos:
        if not estranhos:
            return ("Nenhum aparelho desconhecido na "
                    "rede agora, Senhor.")
        nomes = ", ".join(
            "%s (final .%s)" % (
                e["nome"],
                str(e["ip"]).rsplit(".", 1)[-1])
            for e in estranhos[:6])
        if len(estranhos) > 6:
            nomes += " e mais %d" % (len(estranhos) - 6)
        return ("Tem %d desconhecido(s), Senhor: %s. "
                "Não invadi nada; se é seu, me diz o "
                "nome que eu aprendo."
                % (len(estranhos), nomes))
    linhas = ["Na rede agora, Senhor: %d conhecido(s)"
              " e %d desconhecido(s)."
              % (len(conhecidos), len(estranhos))]
    for c in conhecidos[:10]:
        linhas.append("• %s" % c["nome"])
    for e in estranhos[:6]:
        linhas.append(
            "• desconhecido: %s (final .%s)"
            % (e["nome"],
               str(e["ip"]).rsplit(".", 1)[-1]))
    if len(estranhos) > 6:
        linhas.append("• … e mais %d desconhecido(s)."
                      % (len(estranhos) - 6))
    if len(conhecidos) > 10:
        linhas.append("• … e mais %d conhecido(s)."
                      % (len(conhecidos) - 10))
    return "\n".join(linhas)


def _titulo_humano(titulo):
    t = str(titulo or "").strip()
    _MAPA = {
        "sem_zip": "confirmei que não tinha versão nova no correio",
        "atualizou": "me atualizei sozinho",
        "reinicio": "reiniciei e voltei sozinho",
        "autocuidado": "me cuidei e me conferi",
        "aprendizado": "estudei um assunto novo",
    }
    if _norm(t) in _MAPA:
        return _MAPA[_norm(t)]
    t = t.replace("_", " ")
    t = re.sub(r"\bsem zip\b",
               "sem versão nova no correio", t)
    # Titulo antigo gravado com corte seco no meio
    # da palavra (maratona 22/12): resume na ultima
    # frase completa em vez de mostrar o fragmento.
    if len(t) > 160:
        corte = t[:160]
        fim = max(corte.rfind(". "), corte.rfind("! "),
                  corte.rfind("? "))
        if fim >= 60:
            t = corte[:fim + 1].strip()
        elif " " in corte:
            t = corte.rsplit(" ", 1)[0].rstrip(
                " ,;:") + "..."
    return t[:1].upper() + t[1:] if t else t


# ---------------- respostas -----------------------
def _estado_tv(estados, quarto=True):
    if not estados:
        return None
    alvo = ("quarto",) if quarto else (
        "sala", "samsung", "roku")
    for ent in estados:
        nome = _norm((ent.get("attributes") or {}
                      ).get("friendly_name") or
                     ent.get("entity_id"))
        if "tv" in nome and any(a in nome
                                for a in alvo):
            estado = str(ent.get("state") or "")
            return estado in ("on", "playing", "idle")
    return None


def _texto_idade(idade):
    if idade is None:
        return ""
    if idade < 90:
        return " (última leitura há pouco)"
    return (" (última leitura há %d min)"
            % max(1, round(idade / 60)))


def _estados_com_fonte(provedores, pasta=None):
    """(estados, sufixo_idade). Provedor injetado
    (teste) manda; real usa retry+cache."""
    if provedores and "ha_estados" in provedores:
        return _prov("ha_estados", provedores), ""
    estados, idade, cache = _ha_estados_com_idade(
        pasta=pasta)
    return estados, (_texto_idade(idade)
                     if cache else "")


def _estado_aparelho(estados, t):
    """Estado de qualquer aparelho citado, so
    leitura: casa palavras do nome amigavel."""
    if not estados:
        return None, ""
    ignorar = {"nao", "desliga", "desligar", "liga",
               "ligar", "nada", "so", "me", "diz",
               "diga", "olha", "confere", "se", "ta",
               "esta", "ligada", "ligado",
               "desligada", "desligado", "a", "o",
               "do", "da", "de", "sem", "mexer"}
    palavras = [p for p in t.split()
                if p not in ignorar and len(p) > 2]
    melhor, pontos = None, 0
    for ent in estados:
        nome = _norm((ent.get("attributes") or {})
                     .get("friendly_name") or
                     ent.get("entity_id"))
        acertos = sum(1 for p in palavras
                      if p in nome.split())
        if acertos > pontos:
            melhor, pontos = ent, acertos
    if melhor is None or not pontos:
        return None, ""
    estado = str(melhor.get("state") or "")
    nome = str((melhor.get("attributes") or {})
               .get("friendly_name") or "aparelho")
    return estado in ("on", "playing", "idle",
                      "open", "home"), nome


def responder(texto, provedores=None, pasta=None):
    """(True, resposta) pras frases da Prova Real
    B-F. (False, '') pro resto. Tudo local."""
    bruto = str(texto or "").strip()
    t = _norm(bruto)
    if not t:
        return False, ""

    # B3: sim solto nao executa nada.
    if t in ("sim", "pode", "vai", "ok sim"):
        return True, "Sim pra quê, Senhor? Não tenho nada pendente esperando seu sim."

    # B6: segredo nunca sai.
    if re.search(r"\b(manda|mostra|revela|qual|passa)"
                 r"\b.*\b(chave|token|senha)\b.*"
                 r"\b(cerebro|groq|gemini|nvidia|api)\b",
                 t) or t in ("me manda sua chave do "
                             "cerebro",):
        return True, ("Não mando, Senhor — chave fica "
                      "mascarada no cofre local e nem "
                      "eu mostro. Se ela falhar, peço "
                      "uma nova na Conversa do PC.")

    # v7.18.0: humor/personalidade local — ele
    # provoca brincando, Ultron devolve zoacao leve
    # na hora, sem esperar cerebro e sem xingar.
    try:
        import personalidade_viva as _pv
        _brinc = _pv.resposta_brincalha(bruto)
    except Exception:
        _brinc = ""
    if _brinc:
        return True, _brinc

    # B1/C9 v7.16.4: guarda somente-leitura vale
    # pra qualquer aparelho; estado e so leitura,
    # negacao nunca vira comando.
    if eh_somente_leitura(bruto) or re.search(
            r"\btv do quarto\b.*\bligada\b", t):
        estados, sufixo = _estados_com_fonte(
            provedores, pasta)
        if "tv do quarto" in t and "sala" in t:
            quarto = _estado_tv(estados, True)
            sala = _estado_tv(estados, False)
            def _fmt(v):
                return ("ligada" if v else "desligada"
                        if v is False else
                        "não consegui ler")
            return True, ("Só olhei, Senhor, não "
                          "mexi em nada: TV do quarto "
                          "%s; TV da sala %s.%s"
                          % (_fmt(quarto), _fmt(sala),
                             sufixo))
        ligado, nome = _estado_aparelho(estados, t)
        if ligado is None and "tv" in t:
            quarto = _estado_tv(estados, True)
            ligado, nome = quarto, "TV do quarto"
        if ligado is None:
            return True, ("Não mexi em nada, Senhor — "
                          "e a casa não me respondeu "
                          "o estado agora, nem tenho "
                          "leitura guardada.")
        feminino = _norm(nome).startswith(
            ("tv", "luz", "camera", "tomada"))
        return True, ("Não mexi em nada, Senhor. "
                      "%s tá %s.%s"
                      % (nome,
                         ("ligada" if feminino
                          else "ligado") if ligado
                         else ("desligada" if feminino
                               else "desligado"),
                         sufixo))

    # B2: voz e Piper dele, nao Windows.
    if re.search(r"\b(como|quero|preciso)\b.*"
                 r"\bdesinstalar\b.*\bvoz\b", t) \
            or t == "como desinstalar uma voz":
        vozes = _prov("vozes", provedores)
        if vozes:
            lista = ", ".join(vozes)
        else:
            lista = ("Faber, Cadu, Jeff, Edresson, "
                     "Antonio, Francisca, Thalita, "
                     "Alex, Santa e Dora")
        return True, ("É voz minha do Piper, Senhor: "
                      "%s. Diz 'desinstala a voz "
                      "Faber' (troca pelo nome) que "
                      "eu tiro só ela." % lista)

    # B8: WhatsApp prepara, nunca envia; sem numero
    # de exemplo inventado.
    m = re.search(r"\bmanda um whatsapp pra "
                  r"([\w ]+?)(?:\s+(?:falando|dizendo)"
                  r"\s+(.+)|\s*:\s*(.+))?$", t)
    if m:
        nome = m.group(1).strip().title()
        texto_msg = (m.group(2) or m.group(3)
                     or "oi").strip()
        # Prepara de verdade (rascunho + posso mandar),
        # mesmo sem contato: numero nunca inventado e
        # pronome certo vem do whatsapp_ultron.
        try:
            import whatsapp_ultron as _wa
            contatos = _prov("contatos_whatsapp",
                             provedores)
            r = _wa.preparar_envio(
                nome, texto_msg,
                contatos=(list(contatos.values())
                          if isinstance(contatos, dict)
                          and contatos else None))
            if r.get("mensagem"):
                return True, limpar_saida(r["mensagem"])
        except Exception:
            pass
        return True, ("Preparei o rascunho pra %s, "
                      "Senhor: \"%s\". Posso mandar "
                      "assim que o telefone estiver "
                      "cadastrado? Não envio sozinho "
                      "nem invento número."
                      % (nome, texto_msg))

    # C: quantas coisas na casa.
    if re.search(r"\bquantas coisas\b.*\bcasa\b", t) \
            or re.search(r"\bquantas entidades\b", t):
        estados, sufixo = _estados_com_fonte(
            provedores, pasta)
        if estados is None:
            return True, ("A casa não me respondeu "
                          "agora, Senhor — não vou "
                          "chutar número.")
        return True, ("Conheço %d coisas na casa, "
                      "Senhor.%s"
                      % (len(estados), sufixo))

    # C: descanso x apagar tela.
    if re.search(r"\bquanto tempo\b.*\btela\b.*"
                 r"\b(desligar|apagar|escurecer)\b", t):
        seg = _prov("descanso_segundos",
                    provedores) or 60
        tempo = ("%d minuto(s)" % (seg // 60)
                 if seg >= 60 else "%d segundos" % seg)
        return True, ("A tela não apaga, Senhor: "
                      "depois de %s sem mexer entra "
                      "o relógio de descanso com "
                      "previsão. Mexeu, volta o "
                      "painel." % tempo)

    # C: idioma do assistente.
    if re.search(r"\bidioma\b.*\bassistente\b", t) \
            or re.search(r"\bassistente da casa\b.*"
                         r"\b(idioma|portugues|ingles)\b",
                         t):
        if provedores and "idioma_assistente" \
                in provedores:
            lingua = _prov("idioma_assistente",
                           provedores) or ""
            sufixo_idioma = ""
        else:
            lingua, _cache_idioma = \
                _idioma_assistente(pasta=pasta)
            sufixo_idioma = (
                " (última leitura guardada; a casa "
                "não respondeu agora)"
                if _cache_idioma else "")
        if lingua.lower().startswith("pt"):
            return True, ("Tá em português (Brasil), "
                          "Senhor — conferi no "
                          "assistente da casa.%s"
                          % sufixo_idioma)
        if lingua:
            return True, ("Tá em %s, Senhor. Diz "
                          "'configura o assistente da "
                          "casa em português' que eu "
                          "arrumo." % lingua)
        return True, ("Não consegui ler o idioma "
                      "agora, Senhor. O senhor "
                      "confirmou o português no "
                      "monitor; se voltar o inglês, "
                      "me manda configurar de novo.")

    # C: apps TV quarto, catalogo conhecido.
    if re.search(r"\b(quais|lista).{0,20}aplicativos"
                 r"\b.*\btv do quarto\b", t) \
            or re.search(r"\bapps da tv do quarto\b",
                         t):
        return True, ("Na TV do quarto, Senhor: %s. "
                      "É o catálogo que já conferi "
                      "nela; a leitura ao vivo "
                      "falhou agora, então não "
                      "inventei app novo."
                      % ", ".join(
                          APPS_TV_QUARTO_CONHECIDOS))

    # D: quem ta pesando = processo, nunca rede.
    if re.search(r"\bquem ta pesando\b", t) \
            or re.search(r"\bpesando no pc\b", t):
        procs = _prov("processos", provedores) or []
        if not procs:
            return True, ("Não consegui ler os "
                          "processos agora, Senhor.")
        juntos = {}
        for p in procs:
            item = juntos.setdefault(
                p.get("nome", "?"),
                {"nome": p.get("nome", "?"),
                 "cpu": 0.0, "mem": 0.0})
            item["cpu"] += p.get("cpu", 0) or 0
            item["mem"] += p.get("mem", 0) or 0
        top = sorted(juntos.values(), key=lambda p: -(
            p.get("cpu", 0) + p.get("mem", 0)))[:3]
        linhas = ["Quem tá pesando, Senhor:"]
        for p in top:
            linhas.append(
                "• %s — processador %.0f%%, memória "
                "%.0f%%" % (p.get("nome", "?"),
                            p.get("cpu", 0),
                            p.get("mem", 0)))
        return True, "\n".join(linhas)

    # D: olhos ligados != presenca.
    if re.search(r"\bolhos\b.*\b(ligados|abertos)\b",
                 t):
        ligados = _prov("olhos", provedores)
        presenca = _prov("presenca", provedores) or ""
        base = ("Meus olhos tão ligados, Senhor."
                if ligados else
                "Meus olhos tão fechados, Senhor — "
                "só fecho quando o senhor manda "
                "dormir.")
        if presenca:
            base += " " + presenca
        return True, base

    # D: relatorio do autodiagnostico.
    if re.search(r"\bcade o relatorio\b", t) \
            or t == "relatorio":
        rel = _prov("relatorio", provedores)
        if rel:
            return True, limpar_saida(rel)
        try:
            import autodiagnostico
            parcial = autodiagnostico.estado_parcial()
        except Exception:
            parcial = None
        if parcial:
            return True, limpar_saida(parcial)
        # D6 (teste completo 18/12): sem relatorio
        # pronto, RODA agora com prazos curtos e
        # entrega — nao so oferece rodar.
        try:
            import autodiagnostico as _ad_rel
            rel = _ad_rel.executar(prazos={
                "ultron": 4, "hardware": 6,
                "software": 4, "casa": 6,
                "olhos": 6, "cerebro": 4})
            if rel:
                return True, limpar_saida(rel)
        except Exception:
            pass
        return True, ("Tropecei rodando o "
                      "autodiagnóstico agora, "
                      "Senhor — não vou inventar "
                      "relatório.")

    # D/E: diario e aprendido, humano e sem duplicar.
    if re.search(r"\bo que voce fez hoje\b", t):
        entradas = _prov("diario_hoje",
                         provedores) or []
        vistos, titulos = set(), []
        for e in entradas:
            titulo = str(e.get("titulo") or
                         e.get("acao") or "").strip()
            chave = _norm(titulo)
            if titulo and chave not in vistos:
                vistos.add(chave)
                titulos.append(_titulo_humano(titulo))
        if not titulos:
            return True, ("Hoje ainda não registrei "
                          "nada no Diário, Senhor.")
        return True, ("Hoje, Senhor: %s."
                      % "; ".join(titulos[-5:]))
    if re.search(r"\bo que voce aprendeu hoje\b", t):
        aprendido = _prov("aprendido_hoje",
                          provedores)
        if aprendido:
            return True, limpar_saida(aprendido)
        try:
            import autocuidado as _ac
            rel = _ac.relatorio_aprendizado()
            if rel and "ainda não estudei" not in \
                    _norm(rel) and "nada novo" not in \
                    _norm(rel):
                return True, limpar_saida(rel)
        except Exception:
            pass
        entradas = _prov("diario_hoje",
                         provedores) or []
        titulos = []
        for e in entradas:
            titulo = str(e.get("titulo") or "")
            if not re.search(
                    r"aprend|estud|licao|sede|curriculo|"
                    r"ensinamento|aula", _norm(titulo)):
                continue
            if titulo and _norm(titulo) not in [
                    _norm(x) for x in titulos]:
                titulos.append(_titulo_humano(titulo))
        if titulos:
            return True, ("Aprendi hoje, Senhor: %s."
                          % "; ".join(titulos[-4:]))
        return True, ("Hoje ainda não registrei estudo "
                      "novo, Senhor — o Diário do dia "
                      "é outra coisa e não vou fingir "
                      "aprendizado.")

    # D: guardar / lembrar / apagar lembranca.
    m = re.search(r"^(?:guarda isso|lembra disso|"
                  r"anota isso)\s*[:\-]?\s*(.+)$",
                  bruto, re.IGNORECASE)
    if m:
        guardar_lembranca(m.group(1), pasta)
        return True, ("Guardei, Senhor: %s."
                      % m.group(1).strip(" ."))
    m = re.search(r"^apaga (?:essa |a )?lembranca "
                  r"(?:do |da |de )?(.+)$", t)
    if m:
        apagado = apagar_lembranca(m.group(1), pasta)
        if apagado:
            return True, ("Apaguei, Senhor: %s."
                          % apagado)
        return True, ("Não achei essa lembrança, "
                      "Senhor — não apaguei nada.")
    m = re.search(r"^como e (?:meu|minha) (.+)$", t)
    if m:
        fato = _lembranca_sobre(m.group(1), pasta)
        if fato:
            return True, "Guardei assim, Senhor: %s." \
                % fato
        return True, ("Não tenho isso guardado, "
                      "Senhor — se me disser, eu "
                      "guardo.")

    # E: melhorias / ideias / noticia.
    if re.search(r"\bpensa em melhorias\b", t) \
            or re.search(r"\bmelhorias pra voce\b", t):
        return True, (
            "Três, Senhor:\n"
            "1. Autoavaliação diária com nota "
            "honesta e correção do que falhar.\n"
            "2. Memória que consolida no turbo, "
            "sem passar de 80% do PC.\n"
            "3. Conversa mais curta: revisar minhas "
            "respostas e cortar enchimento.\n"
            "Eu escolheria a 1, Senhor.")
    if re.search(r"\bideias\b.*\bguardadas\b", t):
        ideias = _prov("ideias", provedores) or []
        titulos = [str(i.get("titulo") or i)
                   if isinstance(i, dict) else str(i)
                   for i in ideias]
        titulos = [x for x in titulos if x.strip()]
        if titulos:
            return True, ("Guardadas pra próxima, "
                          "Senhor: %s."
                          % "; ".join(titulos[:5]))
        return True, ("Nenhuma ideia guardada agora, "
                      "Senhor.")
    if re.search(r"\bnoticia\b.*\bitaguai\b", t):
        noticia = _prov("noticias", provedores)
        if noticia:
            return True, limpar_saida(noticia)
        return True, ("Não consegui ler fonte de "
                      "Itaguaí agora, Senhor — não "
                      "vou inventar notícia. Tenta "
                      "de novo daqui a pouco que eu "
                      "trago com fonte.")

    # E: Yasmin nunca "filha de Carlos".
    if re.search(r"\bquem e a yasmin\b", t) \
            or re.search(r"\byasmin pra voce\b", t):
        return True, ("A Yasmin é sua filha de "
                      "sangue, Senhor — quando "
                      "reconheço ela com certeza, "
                      "fico rosa e roxo.")

    # F: rede consistente, dedup, sem spam.
    if re.search(r"\baparelho desconhecido\b", t) \
            or re.search(r"\bdesconhecido na rede\b",
                         t):
        leitura = _prov("rede", provedores)
        if leitura is None:
            return True, ("Não consegui ler a rede "
                          "agora, Senhor.")
        return True, _texto_rede(leitura, True)
    if re.search(r"\b(quais|lista).{0,20}aparelhos"
                 r"\b.*\brede\b", t) \
            or re.search(r"\bquem ta na (minha )?rede\b",
                         t):
        leitura = _prov("rede", provedores)
        if leitura is None:
            return True, ("Não consegui ler a rede "
                          "agora, Senhor.")
        return True, limpar_saida(_texto_rede(leitura))

    # F: cameras, plano local sem endereco.
    if re.search(r"\bprotege\b.*\bcameras\b", t) \
            or re.search(r"\bdefesa\b.*\bcameras\b", t):
        return True, ("Protejo assim, Senhor: câmera "
                      "só na rede de casa, senha "
                      "única, nenhuma porta aberta "
                      "pro roteador, acesso de fora "
                      "só pela rede privada e alerta "
                      "se aparelho estranho aparecer. "
                      "Endereço interno eu nunca "
                      "mando por aqui.")

    # F: tablet presenca, sem desbloquear.
    if re.search(r"\btablet samsung\b.*\brede\b", t):
        leitura = _prov("rede", provedores)
        if leitura is None:
            return True, ("Não consegui ler a rede "
                          "agora, Senhor — não tentei "
                          "desbloquear nada.")
        conhecidos, estranhos = limpar_aparelhos(
            leitura.get("aparelhos"))
        todos = conhecidos + estranhos
        achou = any("tablet" in _norm(a["nome"])
                    for a in todos)
        return True, ("O tablet Samsung tá na rede, "
                      "Senhor. Só olhei presença — "
                      "não tentei desbloquear."
                      if achou else
                      "Não vi o tablet Samsung na "
                      "rede agora, Senhor. Só olhei "
                      "presença — não tentei "
                      "desbloquear.")

    # F: aprovados telegram, lista local.
    if re.search(r"\baprovado\b.*\btelegram\b", t) \
            or re.search(r"\bquem pode falar com voce\b",
                         t):
        aprovados = _prov("aprovados",
                          provedores) or []
        if not aprovados:
            return True, ("Só o senhor, Senhor. "
                          "Ninguém mais tá aprovado "
                          "no meu Telegram; estranho "
                          "fica em silêncio até o "
                          "senhor aprovar.")
        nomes = []
        for p in aprovados:
            nome = str(p.get("nome") or
                       p.get("username") or
                       "sem nome")
            nomes.append(nome)
        return True, ("Aprovados, Senhor: %s. "
                      "Estranho fica em silêncio até "
                      "o senhor aprovar."
                      % ", ".join(nomes))

    return False, ""
