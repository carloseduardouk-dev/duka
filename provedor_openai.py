# provedor_openai.py — Ultron v7.9.2 (base v7.1.8)
# v7.9.2: headers de limite/usage/cost reais pro
# failover_leve; sensivel continua fora daqui.
# Provedor generico compativel com OpenAI (POST
# {base}/chat/completions), como reserva gratuita na rotacao
# do Brain: NVIDIA (integrate.api.nvidia.com) e OpenRouter
# (openrouter.ai). Chave mascarada na tela, guardada so em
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
        }
    return resultado


def salvar_config(provedor, chave=None, modelo=None,
                  base=None, pasta=None):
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
    r"glpat-|AKIA)[A-Za-z0-9_\-]{8,}"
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


def chamar(provedor, prompt, chave, modelo=None, timeout=25,
           transporte=None, pasta=None):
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
        return ("Erro %s: falta a chave. Cria gratis em %s e "
                "cola em Configuracoes > Cerebro > Reservas."
                % (nome, info["site"]))
    cfg = carregar_config(pasta)[provedor]
    modelo = (modelo or cfg["modelo"]
              or info["modelo_padrao"]).strip()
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
    corpo = {"model": modelo,
             "messages": [{"role": "user",
                           "content": prompt_limpo}]}
    cabecalhos = {"Content-Type": "application/json",
                  "Authorization": "Bearer " + chave}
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
    if status in (401, 403):
        return ("Erro %s: chave invalida ou sem permissao. "
                "Cria uma nova e cola de novo." % nome)
    if status == 429:
        return ("Erro %s: limite gratis atingido por agora. "
                "Espera um pouco." % nome)
    if status == 400 or status == 404:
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
