# diagnostico_cerebros.py — Ultron v7.10.6 (base v7.10.5)
# v7.10.6: 'conta erros' curto (sem alvo) tambem e
# leitura local dos erros de hoje — com alvo da
# casa ('conta todos os erros do home assist')
# segue na contagem do HA (casa_pagina), sem roubo.
#
# Diagnostico LOCAL e honesto dos cerebros, sem
# depender de nenhum cerebro (pedido do Carlos,
# 2026-12-16: Llama lento, Groq chave recusada,
# Gemini tropecou, Nemotron "sem internet" — e
# 'MUSE: quais erros hoje' caiu sem cerebro).
#
# 1) "quais erros hoje": le o Diario do dia +
#    relatorios de erro locais do correio e resume
#    hora + causa curta. Sem erro anotado, confessa.
#    Nunca inventa.
# 2) "diagnostico dos cerebros": Ollama respondendo?
#    modelo/tamanho/tempo medido, modelo leve JA
#    instalado sugerido (descobre antes, nunca
#    promete baixar); Groq chave recusada aponta o
#    fluxo de key nova; Gemini com codigo/motivo
#    real; Nemotron distingue DNS x timeout x sem
#    rota x provedor fora — teste curto de DNS/TCP
#    no dominio oficial, confessando o que mostrou.
#    "Sem internet" so quando o teste prova.
#
# Sem Qt aqui: funcoes puras/injetaveis pro teste
# com fakes, sem rede real. Segredo nunca entra:
# qualquer linha passa por mascara antes de sair.

import os
import re
import socket
import time
import unicodedata
from datetime import datetime

# Dominios OFICIAIS de API por provedor (teste de
# rede curto; nenhum outro dominio e consultado).
DOMINIOS_API = {
    "groq": "api.groq.com",
    "gemini": "generativelanguage.googleapis.com",
    "nvidia": "integrate.api.nvidia.com",
    "openrouter": "openrouter.ai",
    "grok": "api.x.ai",
}

NOMES = {
    "ollama": "Llama (local)",
    "groq": "Groq",
    "gemini": "Gemini",
    "nvidia": "Nemotron",
    "openrouter": "OpenRouter",
    "grok": "Grok (só grátis)",
}

# Modelos leves conhecidos, do mais leve pro mais
# pesado. So sugere os que EXISTIREM no PC dele
# (descobertos via /api/tags); baixar continua
# sendo decisao dele, com sim.
MODELOS_LEVES = (
    "qwen2.5:0.5b", "llama3.2:1b", "qwen2.5:1.5b",
    "llama3.2:3b", "qwen2.5:3b", "phi3:mini",
)

_SEGREDO_RE = re.compile(
    r"\b(gsk_|org_|sk-|AIza|nvapi-|xai-|gh[pousr]_|"
    r"github_pat_)[A-Za-z0-9_\-]{6,}"
    r"|\b\d{6,}:[A-Za-z0-9_\-]{20,}\b"
    r"|\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{6,}"
    r"\.[A-Za-z0-9_\-]{6,}\b")


def _sem_acento(texto):
    base = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in base
        if not unicodedata.combining(c)).lower()


def _norm(texto):
    limpo = re.sub(
        r"[^a-z0-9 ]+", " ", _sem_acento(texto))
    return re.sub(r"\s+", " ", limpo).strip()


def mascarar(texto):
    return _SEGREDO_RE.sub("••••••••", str(texto or ""))


# ------------------------------------------- reconhecimento --
_NEGACAO_RE = re.compile(
    r"^\s*(nao|nunca|nem)\b.{0,24}"
    r"\b(erros?|diagnostico|testa|testar|cerebros?)\b")

_ERROS_HOJE_RE = re.compile(
    r"\b(quais|que|mostra|mostrar|lista|listar|"
    r"me fala|fala|diz|conta|resumo|resumir)?\s*"
    r"(os\s+)?(erros?|falhas?|problemas?|tropecos?)\s+"
    r"(de\s+)?hoje\b"
    r"|\bo que deu errado( hoje| agora)?\b"
    r"|\bo que (falhou|quebrou|travou) hoje\b"
    r"|\bdeu (algum )?erro hoje\b"
    r"|\berros? do dia\b"
    r"|^(conta|contar|quantos|quais) (todos )?"
    r"(os )?erros?$")

_DIAGNOSTICO_RE = re.compile(
    r"\bdiagnostico (dos? |das? )?"
    r"(cerebros?|llama|ollama|groq|gemini|"
    r"nemotron|nvidia|openrouter|grok|internet|rede)\b"
    r"|\btesta(r)? (os? )?(cerebros?|a internet|"
    r"a rede|o ollama|o llama)\b"
    r"|\bcomo (ta|esta|tao|estao) "
    r"((os? |teus |seus |os teus |os seus )?"
    r"(cerebros?|ollama|llama|internet))\b"
    r"|\bestado (dos? |de )?(teus |seus )?"
    r"cerebros?\b"
    r"|\bcerebros? um por um\b"
    r"|\bpor ?que (o |a )?(cerebro|llama|ollama|"
    r"groq|gemini|nemotron) (nao responde|falhou|"
    r"travou|caiu)\b")


def reconhecer_erros_hoje(texto):
    """'quais erros hoje' e parafrases/typos leves.
    Nao rouba 'erros de ontem', 'o que deu errado
    no jogo' nem negacao."""
    norm = _norm(texto)
    if not norm or _NEGACAO_RE.search(norm):
        return False
    if re.search(r"\b(ontem|amanha|semana|mes)\b",
                 norm) and "hoje" not in norm:
        return False
    if re.search(
            r"\b(no jogo|na partida|no filme|na prova|"
            r"no trabalho|na escola)\b", norm):
        return False
    # Typos comuns: 'eros', 'eror', 'hj'.
    norm = re.sub(r"\b(eros|eror|errros)\b", "erros",
                  norm)
    norm = re.sub(r"\bhj\b", "hoje", norm)
    return bool(_ERROS_HOJE_RE.search(norm))


def reconhecer_diagnostico(texto):
    """'diagnostico dos cerebros' e parafrases.
    Nao rouba conversa comum ('como ta o jogo')."""
    norm = _norm(texto)
    if not norm or _NEGACAO_RE.search(norm):
        return False
    norm = re.sub(
        r"\b(diagnostico|diagnostica|diagnosticar|"
        r"diagnostco|diagnstico)\b",
        "diagnostico", norm)
    norm = re.sub(r"\bcerebro(s)?\b", r"cerebro\1",
                  norm)
    if _DIAGNOSTICO_RE.search(norm):
        return True
    try:
        import cerebros_eficientes as _ef
        if _ef.reconhecer(texto):
            return True
    except Exception:
        pass
    try:
        import inventario_cerebros as _inv
        return _inv.reconhecer(texto)
    except Exception:
        return False


# ------------------------------------------- erros de hoje --
def _hora(quando):
    try:
        return quando.strftime("%H:%M")
    except Exception:
        return "--:--"


def _causa_curta(texto, limite=110):
    limpo = mascarar(
        re.sub(r"\s+", " ", str(texto or ""))).strip()
    limpo = limpo.strip(" .;")
    if len(limpo) > limite:
        limpo = limpo[:limite - 1].rstrip() + "…"
    return limpo


def erros_do_diario(entradas, agora=None):
    """Entradas de erro/falha de HOJE do Diario.
    Devolve [{quando, titulo, causa}] ordenado."""
    agora = agora or datetime.now()
    hoje = agora.date()
    achados = []
    for entrada in entradas or []:
        if not isinstance(entrada, dict):
            continue
        try:
            quando = datetime.fromisoformat(
                str(entrada.get("quando") or ""))
        except Exception:
            continue
        if quando.date() != hoje:
            continue
        acao = str(entrada.get("acao") or "").lower()
        titulo = str(entrada.get("titulo") or "")
        resultado = str(entrada.get("resultado") or "")
        motivo = str(entrada.get("motivo") or "")
        texto_titulo = _sem_acento(titulo)
        eh_erro = (
            acao.startswith("erro")
            or acao in ("falha", "recusa_cerebro")
            or re.search(
                r"\b(erro|falha|falhou|recusad|"
                r"nao consegui|tropec)\w*",
                texto_titulo))
        if not eh_erro:
            continue
        causa = _causa_curta(
            resultado or motivo or titulo)
        achados.append({
            "quando": quando,
            "titulo": _causa_curta(titulo, 90),
            "causa": causa,
            "fonte": "diario"})
    return sorted(achados, key=lambda e: e["quando"])


def erros_do_correio(pasta_correio, agora=None):
    """Relatorios erro-ultron-AAAAMMDD-*.md de hoje
    na pasta local do correio (so leitura)."""
    agora = agora or datetime.now()
    prefixo = "erro-ultron-%s-" % agora.strftime(
        "%Y%m%d")
    achados = []
    try:
        nomes = sorted(os.listdir(pasta_correio))
    except Exception:
        return achados
    for nome in nomes:
        if not (nome.startswith(prefixo)
                and nome.endswith(".md")):
            continue
        caminho = os.path.join(pasta_correio, nome)
        try:
            with open(caminho, encoding="utf-8") as f:
                texto = f.read(4000)
        except Exception:
            continue
        quando = agora
        m = re.search(
            r"Quando:\s*\d{2}/\d{2}/\d{4}\s+"
            r"(\d{2}):(\d{2})", texto)
        if m:
            quando = agora.replace(
                hour=int(m.group(1)),
                minute=int(m.group(2)),
                second=0, microsecond=0)
        area = ""
        m = re.search(r"Área:\s*(.+)", texto)
        if m:
            area = m.group(1).strip()
        aconteceu = ""
        m = re.search(r"Aconteceu:\s*(.+)", texto)
        if m:
            aconteceu = m.group(1).strip()
        achados.append({
            "quando": quando,
            "titulo": _causa_curta(
                "Erro relatado (%s)" % (area or "geral"),
                90),
            "causa": _causa_curta(aconteceu or area),
            "fonte": "correio"})
    return sorted(achados, key=lambda e: e["quando"])


def erros_de_hoje(entradas=None, pasta_correio=None,
                  agora=None):
    """Diario + correio, sem duplicar o mesmo erro
    relatado nos dois (mesma hora + causa parecida
    conta uma vez, fica a do Diario)."""
    agora = agora or datetime.now()
    lista = erros_do_diario(entradas, agora)
    for erro in erros_do_correio(pasta_correio, agora):
        duplicado = False
        for outro in lista:
            if abs((erro["quando"]
                    - outro["quando"]).total_seconds()) \
                    <= 300 and (
                    erro["causa"][:40]
                    and erro["causa"][:40] in (
                        outro["causa"]
                        + outro["titulo"])):
                duplicado = True
                break
        if not duplicado:
            lista.append(erro)
    return sorted(lista, key=lambda e: e["quando"])


def frase_erros_hoje(erros, senhor=True):
    """Resumo curto com hora e causa. Sem erro
    anotado, confessa — nunca inventa. senhor=False
    pra troca Muse<->Ultron (sem vocativo)."""
    erros = list(erros or [])
    vocativo = ", Senhor" if senhor else ""
    if not erros:
        return ("Nenhum erro anotado hoje%s. "
                "Diário e relatórios limpos até aqui."
                % vocativo)
    linhas = ["Erros de hoje%s (%d):"
              % (vocativo, len(erros))]
    for erro in erros[:8]:
        causa = erro.get("causa") or erro.get("titulo")
        linhas.append("- %s %s"
                      % (_hora(erro.get("quando")),
                         causa))
    if len(erros) > 8:
        linhas.append("- e mais %d no Diário."
                      % (len(erros) - 8))
    return "\n".join(linhas)


# ------------------------------------------- rede / DNS --
def classificar_erro_rede(exc=None, texto=""):
    """Tipo honesto da falha de rede: dns, timeout,
    sem_rota, recusado, ssl, http_NNN, chave,
    limite, modelo, erro. Nunca 'sem internet'
    generico: quem afirma e o teste."""
    codigo = getattr(exc, "code", None)
    if isinstance(codigo, int):
        if codigo in (401, 403):
            return "chave"
        if codigo == 429:
            return "limite"
        if codigo in (400, 404):
            return "modelo"
        return "http_%d" % codigo
    junto = _sem_acento(
        "%s %s %s" % (exc or "", texto or "",
                      getattr(exc, "reason", "") or ""))
    errno = getattr(exc, "errno", None)
    if isinstance(exc, socket.gaierror) or any(
            trecho in junto for trecho in (
                "name or service not known",
                "temporary failure in name resolution",
                "nodename nor servname",
                "getaddrinfo failed",
                "name resolution", "dns")):
        return "dns"
    if isinstance(exc, (TimeoutError, socket.timeout)) \
            or "timed out" in junto \
            or "timeout" in junto:
        return "timeout"
    if errno in (101, 10051) or any(
            trecho in junto for trecho in (
                "network is unreachable",
                "no route to host", "sem rota")):
        return "sem_rota"
    if isinstance(exc, ConnectionRefusedError) \
            or errno in (111, 10061) \
            or "connection refused" in junto:
        return "recusado"
    if "ssl" in junto or "certificate" in junto:
        return "ssl"
    m = re.search(r"\berro (?:http )?(\d{3})\b", junto)
    if m:
        return "http_%s" % m.group(1)
    if "chave invalida" in junto \
            or "sem permissao" in junto:
        return "chave"
    if "limite" in junto or "429" in junto:
        return "limite"
    return "erro"


FRASES_REDE = {
    "dns": "DNS não resolveu o domínio do provedor",
    "timeout": "o provedor demorou demais (timeout)",
    "sem_rota": "sem rota de rede (rede local fora?)",
    "recusado": "o provedor recusou a conexão",
    "ssl": "falha de certificado/SSL",
    "chave": "chave recusada pelo provedor",
    "limite": "limite do provedor atingido",
    "modelo": "modelo/pedido rejeitado pelo provedor",
    "erro": "erro não identificado na chamada",
}


def frase_tipo_rede(tipo):
    if str(tipo or "").startswith("http_"):
        return ("o provedor respondeu erro %s"
                % str(tipo)[5:])
    return FRASES_REDE.get(tipo, FRASES_REDE["erro"])


def testar_rede_provedor(dominio, resolver=None,
                         conectar=None, timeout=3.0):
    """Teste curto e honesto: resolve o dominio
    oficial (DNS) e abre TCP 443. Devolve
    {dominio, dns_ok, tcp_ok, tipo, frase, tempo_s}.
    DNS falhando NAO vira 'sem internet': confessa
    que foi o DNS. resolver/conectar injetaveis."""
    inicio = time.time()
    resultado = {"dominio": dominio, "dns_ok": False,
                 "tcp_ok": False, "tipo": "erro",
                 "frase": "", "tempo_s": 0.0}
    resolver = resolver or socket.getaddrinfo
    try:
        infos = resolver(dominio, 443,
                         proto=socket.IPPROTO_TCP)
        if not infos:
            raise socket.gaierror("sem resposta DNS")
        resultado["dns_ok"] = True
    except Exception as exc:
        resultado["tipo"] = classificar_erro_rede(exc)
        if resultado["tipo"] == "erro":
            resultado["tipo"] = "dns"
        resultado["frase"] = (
            "DNS falhou pra %s — não afirmo que é "
            "sem internet; pode ser o DNS da rede."
            % dominio)
        resultado["tempo_s"] = time.time() - inicio
        return resultado
    conectar = conectar or socket.create_connection
    try:
        ligacao = conectar((dominio, 443),
                           timeout=timeout)
        try:
            ligacao.close()
        except Exception:
            pass
        resultado["tcp_ok"] = True
        resultado["tipo"] = "ok"
        resultado["frase"] = (
            "rede ok até %s (DNS + conexão "
            "responderam)." % dominio)
    except Exception as exc:
        resultado["tipo"] = classificar_erro_rede(exc)
        resultado["frase"] = (
            "DNS ok pra %s, mas %s — rede existe, "
            "o problema é nesse caminho/provedor."
            % (dominio,
               frase_tipo_rede(resultado["tipo"])))
    resultado["tempo_s"] = time.time() - inicio
    return resultado


# ------------------------------------------- Ollama --
def detalhes_modelos_ollama(dados_tags):
    """[{nome, tamanho_gb, parametros}] do
    /api/tags, sem inventar o que nao veio."""
    modelos = []
    for item in (dados_tags or {}).get("models") or []:
        if not isinstance(item, dict):
            continue
        nome = str(item.get("name") or "").strip()
        if not nome:
            continue
        tamanho = item.get("size") or 0
        try:
            gb = round(float(tamanho) / 1e9, 1)
        except Exception:
            gb = 0.0
        detalhes = item.get("details") or {}
        modelos.append({
            "nome": nome, "tamanho_gb": gb,
            "parametros": str(
                detalhes.get("parameter_size")
                or "").strip()})
    return modelos


def leves_instalados(instalados):
    """Modelos leves conhecidos QUE EXISTEM no PC,
    do mais leve pro mais pesado."""
    nomes = [str(m).strip() for m in instalados or []]
    achados = []
    for leve in MODELOS_LEVES:
        for nome in nomes:
            if nome == leve or nome == leve + ":latest":
                achados.append(nome)
                break
    return achados


def sugerir_modelo_leve(modelo_atual, instalados,
                        tempo_s=None):
    """Sugestao honesta: so modelo leve JA
    instalado, e so se o atual demorou (>8 s no
    teste) ou nao e leve. None = nada a sugerir."""
    leves = leves_instalados(instalados)
    if not leves:
        return None
    atual = str(modelo_atual or "").strip()
    if atual in leves and (
            tempo_s is None or tempo_s <= 8):
        return None
    if tempo_s is not None and tempo_s <= 8 \
            and atual:
        return None
    for leve in leves:
        if leve != atual:
            return leve
    return None


def frase_ollama(rodando, modelo, instalados,
                 tempo_s=None, carregado="",
                 tamanho_gb=0.0):
    if not rodando:
        return ("Llama (local): Ollama não "
                "respondeu aqui no PC (parado ou "
                "não instalado).")
    partes = ["Llama (local): Ollama respondendo, "
              "modelo %s" % (modelo or "?")]
    if tamanho_gb:
        partes.append("%.1f GB" % tamanho_gb)
    if carregado:
        partes.append("carregado na memória: %s"
                      % carregado)
    if tempo_s is not None:
        partes.append("teste respondeu em %s s"
                      % ("%.1f" % tempo_s).replace(
                          ".", ","))
    frase = ", ".join(partes) + "."
    leve = sugerir_modelo_leve(
        modelo, instalados, tempo_s)
    if leve:
        frase += (" Tem modelo leve já instalado "
                  "aqui: %s — testa ele, responde "
                  "bem mais rápido nesse PC." % leve)
    elif instalados:
        frase += (" Modelos instalados: %s."
                  % ", ".join(
                      str(m) for m in instalados[:5]))
    return frase


def marcador_rede(nome, exc):
    """Marcador interno com a causa REAL da falha
    de rede (v7.9.4): 'Erro X: rede:dns (...)'. O
    classificador do cerebro le o tipo; a tela
    nunca mostra cru. Nunca 'sem internet'
    generico sem prova."""
    tipo = classificar_erro_rede(exc)
    return "Erro %s: rede:%s (%s)." % (
        nome, tipo, frase_tipo_rede(tipo))
