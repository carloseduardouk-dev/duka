# gemini.py — Ultron v7.9.2
# v7.9.2: headers/usage reais pro failover_leve
# (limite/custo honestos); chave nunca ecoada.
# Chama o Gemini gratis do Google AI Studio, sem precisar de Ollama.
# A chave fica num arquivo separado (gemini_config.json), e nao na
# memoria do Ultron, porque a memoria vai junto no texto enviado a IA.
# Se a chave estivesse la, ela vazaria em todo prompt.
import base64
import json
import os
import urllib.request
import urllib.error

ARQUIVO_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gemini_config.json")

# Modelos gratis oferecidos na aba Cerebro.
MODELOS_GEMINI = [
    ("Gemini 2.5 Flash (equilibrado)", "gemini-2.5-flash"),
    ("Gemini 2.5 Flash-Lite (mais leve e rapido)", "gemini-2.5-flash-lite"),
    ("Gemini 2.5 Pro (mais forte, limite menor)", "gemini-2.5-pro"),
]

MODELO_PADRAO = "gemini-2.5-flash"


def _caminho_config(pasta=None):
    if pasta:
        return os.path.join(pasta, os.path.basename(ARQUIVO_CONFIG))
    return ARQUIVO_CONFIG


def carregar_gemini_config(pasta=None):
    # Devolve {"chave": "", "modelo": "gemini-2.5-flash"} se nao houver nada salvo.
    try:
        with open(_caminho_config(pasta), "r", encoding="utf-8") as f:
            dados = json.load(f)
        return {
            "chave": (dados.get("chave") or "").strip(),
            "modelo": dados.get("modelo") or MODELO_PADRAO,
        }
    except Exception:
        return {"chave": "", "modelo": MODELO_PADRAO}


def salvar_gemini_config(chave, modelo, pasta=None):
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
        # usageMetadata do Gemini vira usage generico
        # (so tokens informados; custo nao inventado).
        if isinstance(dados, dict) and isinstance(
                dados.get("usageMetadata"), dict):
            um = dados["usageMetadata"]
            dados = dict(dados, usage={
                "prompt_tokens": um.get("promptTokenCount"),
                "completion_tokens": um.get(
                    "candidatesTokenCount"),
                "total_tokens": um.get("totalTokenCount")})
        info = _fo.extrair_info_limite_custo(
            dict(cabecalhos or {}), dados)
        if info:
            _fo.registrar_info("gemini", info)
    except Exception:
        pass


def chamar_gemini(prompt, chave, modelo="gemini-2.5-flash", timeout=30, url_base=None):
    # Chama a API REST do Gemini. So usa a biblioteca padrao do Python.
    # Nunca joga erro para fora: qualquer problema vira uma frase
    # comecando com "Erro Gemini: " para mostrar no chat.
    # A chave nunca aparece no texto devolvido.
    if not chave:
        return "Erro Gemini: falta a chave. Crie uma gratis no Google AI Studio e cole na aba Cerebro."
    modelo = modelo or MODELO_PADRAO
    if url_base:
        url = url_base
    else:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
    corpo = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(corpo).encode("utf-8"),
            headers={"Content-Type": "application/json", "x-goog-api-key": chave},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
            _registrar_info(resp.headers, dados)
    except urllib.error.HTTPError as e:
        _registrar_info(getattr(e, "headers", None), None)
        # v7.9.4: codigo/motivo REAL do Google
        # (error.status), sanitizado e curto — o
        # tropeco nao fica generico. Chave nunca.
        _detalhe = ""
        try:
            _corpo_erro = json.loads(
                e.read().decode("utf-8", "replace"))
            _erro_g = (_corpo_erro or {}).get(
                "error") or {}
            _status_g = str(
                _erro_g.get("status") or "")[:40]
            if _status_g:
                _detalhe = " (%s)" % _status_g
            if _status_g == "API_KEY_INVALID" or \
                    "api key" in str(
                        _erro_g.get("message")
                        or "").lower():
                return ("Erro Gemini: chave invalida "
                        "ou sem permissao%s. Crie uma "
                        "chave nova no Google AI "
                        "Studio e cole de novo."
                        % _detalhe)
        except Exception:
            pass
        if e.code == 400:
            return ("Erro Gemini: chave ou modelo "
                    "invalido%s. Confira a chave "
                    "colada na aba Cerebro e o "
                    "modelo escolhido." % _detalhe)
        if e.code in (401, 403):
            return "Erro Gemini: chave invalida ou sem permissao. Crie uma chave nova no Google AI Studio e cole de novo."
        if e.code == 429:
            return "Erro Gemini: limite gratis atingido por agora. Espera um pouco e tenta de novo."
        return ("Erro Gemini: o Google respondeu "
                "com erro %d%s. Tenta de novo em "
                "um minuto." % (e.code, _detalhe))
    except Exception as exc:
        # v7.9.4: causa real (dns/timeout/sem rota/
        # recusado), nunca "sem internet" generico.
        try:
            import diagnostico_cerebros as _diag
            return _diag.marcador_rede("Gemini", exc)
        except Exception:
            return "Erro Gemini: rede:erro (erro nao identificado na chamada)."

    try:
        partes = []
        for cand in dados.get("candidates", []):
            conteudo = cand.get("content") or {}
            for parte in conteudo.get("parts", []):
                if parte.get("text"):
                    partes.append(parte["text"])
        texto = "".join(partes).strip()
        if texto:
            return texto
        return "Erro Gemini: o Gemini respondeu vazio. Tenta reformular a pergunta."
    except Exception:
        return "Erro Gemini: nao consegui ler a resposta do Google. Tenta de novo."


def corpo_visao(prompt, imagem_bytes, mime="image/jpeg"):
    """Corpo da chamada com imagem (inline_data). Separado
    pra testar sem rede: a imagem vai em base64 no pedido
    e nao fica guardada em lugar nenhum aqui."""
    return {"contents": [{"parts": [
        {"text": prompt},
        {"inline_data": {
            "mime_type": mime,
            "data": base64.b64encode(
                imagem_bytes).decode("ascii")}},
    ]}]}


def chamar_gemini_visao(prompt, caminho_imagem, chave,
                        modelo="gemini-2.5-flash",
                        timeout=45, url_base=None):
    # Visao do Gemini (v6.9.1): descreve a captura que o
    # Carlos pediu pra olhar. Le o arquivo temporario,
    # manda inline e devolve texto; quem chama apaga o
    # temporario depois, sempre. A chave nunca aparece no
    # retorno; erro vira frase "Erro Gemini: ..." como no
    # chamar_gemini de texto.
    if not chave:
        return ("Erro Gemini: falta a chave. Crie uma "
                "gratis no Google AI Studio e cole na aba "
                "Cerebro.")
    try:
        with open(caminho_imagem, "rb") as f:
            imagem = f.read()
    except Exception:
        return "Erro Gemini: nao consegui ler a captura."
    if not imagem:
        return "Erro Gemini: captura vazia."
    mime = ("image/png" if str(caminho_imagem).lower()
            .endswith(".png") else "image/jpeg")
    modelo = modelo or MODELO_PADRAO
    url = url_base or (
        "https://generativelanguage.googleapis.com/v1beta/"
        "models/%s:generateContent" % modelo)
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(corpo_visao(
                prompt, imagem, mime)).encode("utf-8"),
            headers={"Content-Type": "application/json",
                     "x-goog-api-key": chave},
            method="POST")
        with urllib.request.urlopen(req,
                                    timeout=timeout) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return ("Erro Gemini: o Google respondeu com erro "
                "%d ao olhar a imagem. Tenta de novo em um "
                "minuto." % e.code)
    except Exception as exc:
        try:
            import diagnostico_cerebros as _diag
            return _diag.marcador_rede("Gemini", exc)
        except Exception:
            return ("Erro Gemini: rede:erro (erro nao "
                    "identificado na chamada).")
    try:
        partes = []
        for cand in dados.get("candidates", []):
            conteudo = cand.get("content") or {}
            for parte in conteudo.get("parts", []):
                if parte.get("text"):
                    partes.append(parte["text"])
        texto = "".join(partes).strip()
        return texto or ("Erro Gemini: o Gemini respondeu "
                         "vazio olhando a imagem.")
    except Exception:
        return ("Erro Gemini: nao consegui ler a resposta "
                "do Google.")
