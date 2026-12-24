# provedor_openai.py — Ultron v7.9.2 (base v7.1.8)
# v7.9.2: headers de limite/usage/cost reais pro
# failover_leve; sensivel continua fora daqui.
# Provedor generico compativel com OpenAI (POST
# {base}/chat/completions), como reserva gratuita na rotacao
# do Brain: NVIDIA (integrate.api.nvidia.com) e OpenRouter
# (openrouter.ai) e Grok/xAI so com credito gratis confirmado. Chave mascarada na tela, guardada so em
# arquivo local protegido (600), nunca em memoria/Diario/
# correio/log nem no zip. Modelo editavel (botoes + campo).
#
# v7.8.3: a vaga NVIDIA (modelo padrao Nemotron 3
# Ultra) e a RESERVA DE CODIGO da escada (cerebro.py
# decide o papel/roteamento; aqui continua o mesmo
# cofre local e a mesma chamada). Sem chave guardada
# ela confessa nao configurado e nao chama nada.
#
# Regra dura: dado sensivel NUNCA vai pra esses cerebros.
# filtrar_sensivel() tira a linha inteira com documento,
# senha/token/chave com valor, cartao, conta/agencia/pix e
# e-mail antes de enviar; se nao sobrar pergunta, nem chama
# (o failover segue pro Ollama local). A propria chave tambem
# e apagada do texto se aparecer nele.
import json
import os
import re
import unicodedata
import urllib.error
import urllib.request

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "openai_compativel_config.json"

PROVEDORES = {
    "nvidia": {
        "nome": "NVIDIA",
        "base": "https://integrate.api.nvidia.com/v1",
        "modelo_padrao": "nvidia/nemotron-3-ultra-550b-a55b",
        "modelos": [
            ("Nemotron 3 Ultra (reserva de código)",
             "nvidia/nemotron-3-ultra-550b-a55b"),
            ("Llama 3.3 70B", "meta/llama-3.3-70b-instruct"),
        ],
        "site": "build.nvidia.com",
    },
    "grok": {
        "nome": "Grok (xAI)",
        "base": "https://api.x.ai/v1",
        # Mais barato atual; trava gratis abaixo recusa
        # modelo caro e nao chama sem credito gratis
        # confirmado pelo Senhor no console.
        "modelo_padrao": "grok-4.3",
        "modelos": [
            ("Grok 4.3 (só crédito grátis)", "grok-4.3"),
        ],
        "site": "console.x.ai",
    },
    "openrouter": {
        "nome": "OpenRouter",
        "base": "https://openrouter.ai/api/v1",
        # Roteador de modelos gratis do OpenRouter; o campo
        # de modelo e editavel se ele preferir um fixo
        # (modelos com ":free" no fim sao os gratuitos).
        "modelo_padrao": "openrouter/free",
        "modelos": [
            ("Grátis automático (roteador)", "openrouter/free"),
            ("Llama 3.3 70B grátis",
             "meta-llama/llama-3.3-70b-instruct:free"),
        ],
        "site": "openrouter.ai/keys",
    },
}


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_OPENAI_COMPATIVEL_CONFIG")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_CONFIG)


def carregar_config(pasta=None):
    """{provedor: {chave, modelo, base}} com padroes; nunca
    levanta. A chave so sai daqui pra chamada HTTP."""
    dados = {}
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            dados = bruto
    except Exception:
        dados = {}
    resultado = {}
    for provedor, info in PROVEDORES.items():
        salvo = dados.get(provedor) or {}
        if not isinstance(salvo, dict):
            salvo = {}
        resultado[provedor] = {
            "chave": str(salvo.get("chave") or "").strip(),
            "modelo": str(salvo.get("modelo") or "").strip()
            or info["modelo_padrao"],
            "base": str(salvo.get("base") or "").strip()
            or info["base"],
            # Trava do Grok: padrao DESLIGADO. So o Senhor
            # liga depois de ver credito gratis/promocional
            # no console e deixar fatura pos-paga em US$ 0.
            "credito_gratis_confirmado": bool(
                salvo.get("credito_gratis_confirmado")),
            "limite_chamadas_mes": max(1, min(500, int(
                salvo.get("limite_chamadas_mes") or 100))),
            "chamadas_mes": str(
                salvo.get("chamadas_mes") or ""),
            "chamadas_usadas": max(0, int(
                salvo.get("chamadas_usadas") or 0)),
        }
    return resultado


def salvar_config(provedor, chave=None, modelo=None,
                  base=None, pasta=None,
                  credito_gratis_confirmado=None,
                  limite_chamadas_mes=None):
    """Salva so o provedor mexido, arquivo 600. chave=None
    mantem a guardada; chave="" apaga. Nunca devolve a chave."""
    if provedor not in PROVEDORES:
        return False
    atual = carregar_config(pasta)
    item = atual[provedor]
    if chave is not None:
        item["chave"] = str(chave).strip()
    if modelo is not None and str(modelo).strip():
        item["modelo"] = str(modelo).strip()[:120]
    if credito_gratis_confirmado is not None:
        item["credito_gratis_confirmado"] = bool(
            credito_gratis_confirmado)
    if limite_chamadas_mes is not None:
        item["limite_chamadas_mes"] = max(
            1, min(500, int(limite_chamadas_mes)))
    if base is not None and str(base).strip():
        base_limpa = str(base).strip().rstrip("/")[:200]
        # So https: chave nunca viaja em texto puro.
        if base_limpa.startswith("https://"):
            item["base"] = base_limpa
    caminho = _caminho(pasta)
    tmp = caminho + ".tmp"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(atual, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, caminho)
        os.chmod(caminho, 0o600)
        return True
    except Exception:
        try:
            os.remove(tmp)
        except Exception:
            pass
        return False


def tem_chave(provedor, pasta=None):
    return bool(carregar_config(pasta).get(provedor, {})
                .get("chave"))



# Grok/xAI: API nao tem plano gratis garantido. A trava
# e proposital: sem confirmacao explicita de credito
# gratis/promocional + fatura pos-paga em US$ 0, zero
# rede. Teto local mensal e saida curta limitam gasto
# do credito gratis; 402 desliga a trava sozinho.
MODELOS_GROK_GRATIS = ("grok-4.3",)
MAX_TOKENS_GROK = 800

def grok_liberado_gratis(pasta=None):
    cfg = carregar_config(pasta).get("grok") or {}
    return bool(cfg.get("chave") and
                cfg.get("credito_gratis_confirmado"))

def confirmar_credito_gratis_grok(pasta=None):
    return salvar_config(
        "grok", pasta=pasta,
        credito_gratis_confirmado=True)

def reconhecer_grok_gratis(texto):
    """'confirma credito gratis do Grok' / 'trava o
    Grok gratis' / 'como ativa o Grok gratis'.
    Negacao nao destrava."""
    t = _sem_acento(str(texto or "")).lower()
    if "grok" not in t and "xai" not in t:
        return None
    if re.search(r"\b(nao|nunca|nem)\b.{0,30}"
                 r"\b(confirma|confirmo|destrava|libera|ativa)\b", t):
        return None
    if re.search(r"\b(trava|desliga|desativa|para)\b"
                 r".{0,30}\bgrok\b", t):
        return "travar"
    if re.search(r"\b(confirma|confirmo|destrava|libera)\b"
                 r".{0,40}\b(credito|gratis|grok)\b", t) or \
            "credito gratis do grok" in t or \
            "credito gratis confirmado" in t:
        return "confirmar"
    if re.search(r"\b(como|ativa|ativar|coloca|adiciona|"
                 r"usa|usar)\b.{0,30}\bgrok\b", t):
        return "guia"
    return None

def texto_grok_gratis(acao, pasta=None):
    cfg = carregar_config(pasta).get("grok") or {}
    if acao == "travar":
        desligar_grok_gratis(pasta)
        return ("Travei o Grok, Senhor: trava só-grátis "
                "ligada, zero chamada e zero gasto.")
    if acao == "confirmar":
        if not cfg.get("chave"):
            return ("Ainda falta a chave do Grok, Senhor. "
                    "Confere crédito grátis e fatura "
                    "US$ 0 em https://console.x.ai, cria "
                    "a key e cola aqui; depois confirma "
                    "de novo. Não gasto pago.")
        confirmar_credito_gratis_grok(pasta)
        return ("Grok destravado só no grátis, Senhor: "
                "modelo grok-4.3, teto de %d chamadas/"
                "mês, saída curta e última reserva. "
                "Se o crédito acabar, travo sozinho e "
                "não gasto pago."
                % int(cfg.get("limite_chamadas_mes") or 100))
    estado = ("destravado só no grátis" if
              cfg.get("credito_gratis_confirmado")
              else "travado, sem gastar")
    return ("Grok (xAI) tá %s, Senhor. API não tem "
            "grátis garantido: abre https://console.x.ai, "
            "confere em Billing se há crédito grátis/"
            "promocional e deixa fatura pós-paga em "
            "US$ 0. Se tiver, cria a key em API Keys, "
            "cola aqui e diz 'confirma crédito grátis "
            "do Grok'. Sem crédito grátis, não compro "
            "nem gasto pago." % estado)

def desligar_grok_gratis(pasta=None):
    return salvar_config(
        "grok", pasta=pasta,
        credito_gratis_confirmado=False)

def _registrar_chamada_grok(cfg, pasta=None):
    import datetime as _dt
    mes = _dt.date.today().strftime("%Y-%m")
    usadas = int(cfg.get("chamadas_usadas") or 0)
    if cfg.get("chamadas_mes") != mes:
        usadas = 0
    limite = int(cfg.get("limite_chamadas_mes") or 100)
    if usadas >= limite:
        return False
    atual = carregar_config(pasta)
    atual["grok"]["chamadas_mes"] = mes
    atual["grok"]["chamadas_usadas"] = usadas + 1
    caminho = _caminho(pasta); tmp = caminho + ".tmp"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT |
                     os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(atual, f, ensure_ascii=False, indent=2)
        os.replace(tmp, caminho); os.chmod(caminho, 0o600)
        return True
    except Exception:
        try: os.remove(tmp)
        except Exception: pass
        return False

# ------------------------------------------------ filtro sensivel --
from texto_comum import sem_acento as _sem_acento


_SENSIVEL_RE = re.compile(
    r"\d{3}\.\d{3}\.\d{3}-\d{2}"                    # CPF formatado
    r"|\b\d{11}\b"                                  # CPF/telefone cru
    r"|\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}"             # CNPJ
    r"|\b(?:\d[ -]?){13,19}\b"                      # cartao
    r"|\b(senha|password|token|api[_ ]?key|chave de api|"
    r"segredo|credencial|chave pix)\b\s*[:=]\s*\S+"
    r"|\b(sk[-_]org[-_]|org[-_]|sk-|gsk_|AIza|"
    r"gh[pousr]_|github_pat_|xox[bap]-|nvapi-|"
    r"glpat-|AKIA|xai-)[A-Za-z0-9_\-]{8,}"
    r"|\b[A-Fa-f0-9]{40,}\b"
    r"|\b[A-Za-z0-9+/]{48,}={0,2}\b"
    r"|\b(agencia|conta corrente|conta poupanca|conta|"
    r"iban|swift)\b[^\n]{0,20}\d{4,}"
    r"|[\w.+-]+@[\w-]+\.[\w.]+",                    # e-mail
    re.IGNORECASE)


def linha_sensivel(linha):
    return bool(_SENSIVEL_RE.search(_sem_acento(linha)))


def filtrar_sensivel(texto, chave=""):
    """(texto_limpo, linhas_removidas). Linha sensivel sai
    inteira. A chave do provedor, se aparecer no texto, e
    apagada onde estiver."""
    limpo = str(texto or "")
    if chave and len(str(chave)) >= 8:
        limpo = limpo.replace(str(chave), "[removido]")
    linhas, removidas = [], 0
    for linha in limpo.splitlines():
        if linha_sensivel(linha):
            removidas += 1
        else:
            linhas.append(linha)
    return "\n".join(linhas).strip(), removidas


# --------------------------------------------------------- chamada --
def _transporte_real(url, corpo, cabecalhos, timeout):
    req = urllib.request.Request(
        url, data=json.dumps(corpo).encode("utf-8"),
        headers=cabecalhos, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(
                r.read().decode("utf-8", "replace")), \
                dict(r.headers or {})
    except urllib.error.HTTPError as erro:
        try:
            dados = json.loads(
                erro.read().decode("utf-8", "replace"))
        except Exception:
            dados = {}
        return erro.code, dados, dict(
            getattr(erro, "headers", None) or {})


def listar_modelos_reserva(provedor, chave, base,
                           timeout=10, transporte_get=None):
    """Modelos REAIS da conta (GET {base}/models).
    Autonomia 24/12: modelo padrao aposentado
    (Nemotron ultra 410/404) nao mata o cerebro;
    lista, testa e guarda o que responder."""
    chave = str(chave or "").strip()
    if not chave or not str(base).startswith("https://"):
        return []
    url = str(base).rstrip("/") + "/models"
    cab = {"Authorization": "Bearer " + chave,
           "User-Agent": "DUKA/7.36.46"}
    try:
        if transporte_get is not None:
            status, dados = transporte_get(
                url, cab, timeout)
        else:
            req = urllib.request.Request(
                url, headers=cab, method="GET")
            with urllib.request.urlopen(
                    req, timeout=timeout) as r:
                status = r.status
                dados = json.loads(r.read().decode(
                    "utf-8", "replace"))
    except Exception:
        return []
    if status != 200 or not isinstance(dados, dict):
        return []
    ids = []
    for item in dados.get("data") or []:
        mid = str((item or {}).get("id") or "").strip()
        if mid and mid not in ids:
            ids.append(mid)
    return ids


def _candidatos_autocura(provedor, ids, atual):
    def nota(mid):
        m = mid.lower()
        if provedor == "nvidia":
            if "nemotron" in m and "embed" not in m:
                return 0
            if "llama" in m and "instruct" in m:
                return 1
            return 9
        if provedor == "openrouter":
            return 0 if m.endswith(":free") else 9
        return 9
    return [m for m in sorted(ids, key=nota)
            if nota(m) < 9 and m != atual][:2]


def chamar(provedor, prompt, chave, modelo=None, timeout=25,
           transporte=None, pasta=None,
           _fallback_modelo=False,
           _listador_modelos=None):
    """Chama o provedor; devolve o texto ou marcador interno
    'Erro <Nome>: ...' (failover entende, tela nunca mostra
    cru). transporte(url, corpo, cabecalhos, timeout) ->
    (status, dict) e injetavel pro teste com HTTP falso."""
    info = PROVEDORES.get(provedor)
    if info is None:
        return "Erro reserva: provedor desconhecido."
    nome = info["nome"]
    chave = str(chave or "").strip()
    if not chave:
        if provedor == "grok":
            return ("Erro Grok (xAI): falta a chave. "
                    "Só entra com crédito grátis "
                    "confirmado em console.x.ai.")
        return ("Erro %s: falta a chave. Cria gratis em %s e "
                "cola em Configuracoes > Cerebro > Reservas."
                % (nome, info["site"]))
    cfg = carregar_config(pasta)[provedor]
    modelo = (modelo or cfg["modelo"]
              or info["modelo_padrao"]).strip()
    if provedor == "grok":
        if not cfg.get("credito_gratis_confirmado"):
            return ("Erro Grok (xAI): trava só-grátis "
                    "ligada; sem crédito grátis "
                    "confirmado e fatura em US$ 0 eu "
                    "não chamo nem gasto pago.")
        if modelo not in MODELOS_GROK_GRATIS:
            return ("Erro Grok (xAI): modelo fora da "
                    "trava só-grátis; uso só o "
                    "grok-4.3, o mais barato.")
        if not _registrar_chamada_grok(cfg, pasta):
            return ("Erro Grok (xAI): teto local do "
                    "mês atingido; não chamei pra não "
                    "passar do crédito grátis.")
    base = cfg["base"].rstrip("/")
    if not base.startswith("https://"):
        return "Erro %s: endereco sem https, nao mando chave." \
            % nome
    prompt_limpo, _removidas = filtrar_sensivel(prompt, chave)
    if len(prompt_limpo) < 3:
        # So tinha dado sensivel: nao chama nuvem nenhuma; o
        # failover segue pro proximo (Ollama local).
        return ("Erro %s: dado sensivel nao vai pra nuvem "
                "reserva." % nome)
    # v7.27.8: resposta curta primeiro em toda
    # reserva (Grok mantem o teto proprio dele).
    corpo = {"model": modelo, "max_tokens": 240,
             "messages": [{"role": "user",
                           "content": prompt_limpo}]}
    if provedor == "grok":
        corpo["max_tokens"] = MAX_TOKENS_GROK
    cabecalhos = {"Content-Type": "application/json",
                  "Authorization": "Bearer " + (chave or "").strip(),
                  "User-Agent": "DUKA/7.36.19"}
    if provedor == "openrouter":
        cabecalhos["X-Title"] = "Ultron"
    transporte = transporte or _transporte_real
    try:
        resultado = transporte(
            base + "/chat/completions", corpo, cabecalhos,
            timeout)
        # Transporte antigo (teste) devolve 2 itens;
        # o real devolve headers tambem (v7.9.2).
        if len(resultado) == 3:
            status, dados, cab_resp = resultado
        else:
            status, dados = resultado
            cab_resp = {}
        try:
            import failover_leve as _fo
            info = _fo.extrair_info_limite_custo(
                cab_resp, dados if isinstance(
                    dados, dict) else None)
            if info:
                _fo.registrar_info(provedor, info)
        except Exception:
            pass
    except Exception as exc:
        # v7.9.4: Nemotron/reserva distingue DNS x
        # timeout x sem rota x recusado — nunca
        # "sem internet" generico sem prova.
        try:
            import diagnostico_cerebros as _diag
            return _diag.marcador_rede(nome, exc)
        except Exception:
            return ("Erro %s: rede:erro (erro nao "
                    "identificado na chamada)." % nome)
    if status == 402 and provedor == "grok":
        desligar_grok_gratis(pasta)
        return ("Erro Grok (xAI): sem crédito; "
                "desliguei a trava só-grátis e não "
                "gasto pago.")
    if status in (401, 403):
        return ("Erro %s: chave invalida ou sem permissao. "
                "Cria uma nova e cola de novo." % nome)
    if status == 429:
        return ("Erro %s: limite gratis atingido por agora. "
                "Espera um pouco." % nome)
    if status in (400, 404, 410):  # 410=modelo aposentado (Nemotron 22/12)
        # Treino 22/12: Nemotron padrao virou
        # modelo_invalido e a conversa aberta
        # morreu inteira. Modelo recusado tenta
        # UMA vez o proximo do catalogo do
        # provedor (nunca Grok: trava so-gratis).
        if provedor != "grok" and not _fallback_modelo:
            for _rotulo, _alt in PROVEDORES[provedor]["modelos"]:
                if _alt and _alt != modelo:
                    _r = chamar(
                        provedor, prompt, chave,
                        modelo=_alt, timeout=timeout,
                        transporte=transporte,
                        pasta=pasta,
                        _fallback_modelo=True)
                    if not str(_r).startswith("Erro "):
                        return _r
            # Catalogo inteiro recusado: lista os
            # modelos reais da conta, testa ate 2 e
            # guarda o que responder (autocura).
            _ids = listar_modelos_reserva(
                provedor, chave, base,
                transporte_get=_listador_modelos)
            for _alt in _candidatos_autocura(
                    provedor, _ids, modelo):
                _r = chamar(
                    provedor, prompt, chave,
                    modelo=_alt, timeout=timeout,
                    transporte=transporte,
                    pasta=pasta,
                    _fallback_modelo=True)
                if not str(_r).startswith("Erro "):
                    try:
                        salvar_config(
                            provedor, modelo=_alt,
                            pasta=pasta)
                    except Exception:
                        pass
                    return _r
        return ("Erro %s: modelo invalido ou pedido "
                "rejeitado. Confere o modelo nas Reservas."
                % nome)
    if status != 200 or not isinstance(dados, dict):
        return "Erro %s: respondeu com erro %s." % (nome, status)
    try:
        escolhas = dados.get("choices") or []
        texto = ((escolhas[0].get("message") or {})
                 .get("content") or "").strip()
    except Exception:
        texto = ""
    if not texto:
        return "Erro %s: respondeu vazio." % nome
    # A chave nunca volta no texto, nem se o modelo ecoar.
    if chave in texto:
        texto = texto.replace(chave, "[removido]")
    return texto


def chamador(provedor, pasta=None, transporte=None):
    """Adaptador pro failover do Brain: (prompt, chave,
    modelo, timeout) -> texto/marcador."""
    def _chamar(prompt, chave, modelo, timeout=25):
        return chamar(provedor, prompt, chave, modelo,
                      timeout=timeout, transporte=transporte,
                      pasta=pasta)
    return _chamar
