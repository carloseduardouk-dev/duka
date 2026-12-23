# groq.py — DUKA v7.36.19
# v7.36.19: User-Agent proprio em toda chamada.
# Sem ele o Cloudflare da Groq devolve 403/1010
# e o teste lia como "chave recusada" — chave
# boa recusada 2x em 23/12. 401 de verdade =
# chave invalida; 403/1010 = bloqueio de robo.
# v7.9.2: headers de limite/usage reais vao pro
# failover_leve (limite/custo honestos, sem
# inventar); chave nunca no retorno/estado.
# Chama a Groq gratis (console.groq.com), sem precisar de Ollama.
# A chave fica num arquivo separado (groq_config.json), e nao na
# memoria do Ultron, porque a memoria vai junto no texto enviado a IA.
# Se a chave estivesse la, ela vazaria em todo prompt.
import json
import os
import urllib.request
import urllib.error

ARQUIVO_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "groq_config.json")

URL_API = "https://api.groq.com/openai/v1/chat/completions"
URL_MODELOS = "https://api.groq.com/openai/v1/models"
UA_DUKA = "DUKA/7.36.19"

# Modelos gratis oferecidos na aba Cerebro.
MODELOS_GROQ = [
    ("GPT-OSS 120B (padrao, forte e gratis)", "openai/gpt-oss-120b"),
    ("Llama 3.3 70B (rapido e versatil)", "llama-3.3-70b-versatile"),
]

MODELO_PADRAO = "openai/gpt-oss-120b"

# Ids que nao sao chat de texto (audio, moderacao): fora da lista.
MODELOS_IGNORADOS = ("whisper", "tts", "guard", "playai", "compound")
MAX_MODELOS_LISTA = 12


def nome_amigavel_modelo(id_modelo):
    # Nome legivel para um id vindo da API, ex.: "llama-3.1-8b-instant"
    # vira "Llama 3.1 8b Instant". So formata o texto, sem rede.
    partes = (id_modelo or "").replace("_", "-").split("/")
    base = partes[-1] if partes else id_modelo
    nome = " ".join(p.strip().capitalize() for p in base.split("-") if p.strip())
    return nome or id_modelo


def listar_modelos_groq_detalhe(chave, timeout=8):
    # Como listar_modelos_groq, mas com o MOTIVO:
    # (True, ids, "ok") / (False, [], motivo) —
    # 401/403 = chave recusada de verdade, separa
    # de modelo que nao serve (v7.20.8).
    if not (chave or "").strip():
        return False, [], "sem_chave"
    try:
        req = urllib.request.Request(
            URL_MODELOS,
            headers={"Authorization":
                     f"Bearer {chave.strip()}",
                     "User-Agent": UA_DUKA},
            method="GET")
        with urllib.request.urlopen(
                req, timeout=timeout) as resp:
            dados = json.loads(
                resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code in (401, 403):
            return False, [], "chave_invalida"
        if e.code == 429:
            return False, [], "limite"
        return False, [], "http_%d" % e.code
    except Exception:
        return False, [], "rede"
    ids = []
    for item in (dados or {}).get("data", []) or []:
        mid = (item or {}).get("id", "")
        if not mid:
            continue
        if any(palavra in mid.lower()
               for palavra in MODELOS_IGNORADOS):
            continue
        if mid not in ids:
            ids.append(mid)
    return True, ids, "ok"


def listar_modelos_groq(chave, timeout=8):
    # Lista os modelos pela API da Groq (GET /openai/v1/models).
    # Devolve (True, [ids]) ou (False, []) quando nao ha chave, sem
    # internet ou a Groq responde erro. Nunca levanta excecao e nunca
    # devolve a chave no retorno.
    if not (chave or "").strip():
        return False, []
    try:
        req = urllib.request.Request(
            URL_MODELOS,
            headers={"Authorization": f"Bearer {chave.strip()}",
                     "User-Agent": UA_DUKA},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
    except Exception:
        return False, []
    try:
        ids = []
        for item in dados.get("data", []) or []:
            mid = (item or {}).get("id", "")
            if not mid:
                continue
            baixo = mid.lower()
            if any(palavra in baixo for palavra in MODELOS_IGNORADOS):
                continue
            if mid not in ids:
                ids.append(mid)
        return True, ids
    except Exception:
        return False, []


def _caminho_config(pasta=None):
    if pasta:
        return os.path.join(pasta, os.path.basename(ARQUIVO_CONFIG))
    return ARQUIVO_CONFIG


def carregar_groq_config(pasta=None):
    # Devolve {"chave": "", "modelo": "openai/gpt-oss-120b"} se nao houver nada salvo.
    try:
        with open(_caminho_config(pasta), "r", encoding="utf-8") as f:
            dados = json.load(f)
        modelo = dados.get("modelo") or MODELO_PADRAO
        try:
            import cerebros_eficientes as _ef
            modelo = _ef.modelo_corrigido(
                "groq", modelo)
        except Exception:
            pass
        return {
            "chave": (dados.get("chave") or "").strip(),
            "modelo": modelo,
        }
    except Exception:
        return {"chave": "", "modelo": MODELO_PADRAO}


def salvar_groq_config(chave, modelo, pasta=None):
    # Salva so a chave e o modelo (v7.4.5: escrita
    # atomica, arquivo 600 — chave colada na Conversa
    # cai aqui). Nunca imprime nem devolve a chave.
    dados = {"chave": (chave or "").strip(), "modelo": modelo or MODELO_PADRAO}
    caminho = _caminho_config(pasta)
    tmp = caminho + ".tmp"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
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


def _registrar_info(cabecalhos, dados):
    try:
        import failover_leve as _fo
        info = _fo.extrair_info_limite_custo(
            dict(cabecalhos or {}), dados)
        if info:
            _fo.registrar_info("groq", info)
    except Exception:
        pass


def chamar_groq(prompt, chave, modelo="openai/gpt-oss-120b", timeout=30):
    # Chama a API da Groq (formato compativel com OpenAI).
    # So usa a biblioteca padrao do Python.
    # Nunca joga erro para fora: qualquer problema vira uma frase
    # comecando com "Erro Groq: " para mostrar no chat.
    # A chave nunca aparece no texto devolvido.
    if not chave:
        return "Erro Groq: falta a chave. Crie uma gratis no console da Groq e cole na aba Cerebro."
    modelo = modelo or MODELO_PADRAO
    # v7.27.8: resposta curta primeiro (teto de
    # saida; sem ele a tentativa estourava o tempo).
    corpo = {"model": modelo, "max_tokens": 240,
             "messages": [{"role": "user", "content": prompt}]}
    try:
        req = urllib.request.Request(
            URL_API,
            data=json.dumps(corpo).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + (chave or "").strip(), "User-Agent": UA_DUKA},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
            _registrar_info(resp.headers, dados)
    except urllib.error.HTTPError as e:
        _registrar_info(getattr(e, "headers", None), None)
        if e.code == 400:
            return "Erro Groq: modelo invalido ou pedido rejeitado. Confira o modelo escolhido na aba Cerebro."
        if e.code in (401, 403):
            return "Erro Groq: chave invalida ou sem permissao. Crie uma chave nova no console da Groq e cole de novo."
        if e.code == 429:
            return "Erro Groq: limite gratis atingido por agora. Espera um pouco e tenta de novo."
        return f"Erro Groq: a Groq respondeu com erro {e.code}. Tenta de novo em um minuto."
    except Exception as exc:
        # v7.9.4: causa real (dns/timeout/sem rota/
        # recusado), nunca "sem internet" generico.
        try:
            import diagnostico_cerebros as _diag
            return _diag.marcador_rede("Groq", exc)
        except Exception:
            return "Erro Groq: rede:erro (erro nao identificado na chamada)."

    try:
        escolhas = dados.get("choices", [])
        if not escolhas:
            return "Erro Groq: a Groq respondeu vazio. Tenta reformular a pergunta."
        texto = ((escolhas[0].get("message") or {}).get("content") or "").strip()
        if texto:
            return texto
        return "Erro Groq: a Groq respondeu vazio. Tenta reformular a pergunta."
    except Exception:
        return "Erro Groq: nao consegui ler a resposta da Groq. Tenta de novo."
