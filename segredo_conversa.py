# segredo_conversa.py — Ultron v7.7.2 (base v7.7.1)
# v7.7.2 (Senhor: "Chave colada avisar conseguiu/
# erro, mascarar org_." + "Testar chave, pedir de
# novo, ok."): prefixos org_/org-/sk-org-/sk_org_
# interceptados e mascarados igual aos outros (sem
# roubar "organizacao"/"orgulho": exige separador
# + 12+ caracteres); colou -> guarda no cofre ->
# TESTA na hora (chamada minima so ao proprio
# servico) -> ok confirma curto; recusada (401/403,
# Gemini 400, Telegram 404) NAO guarda por cima,
# mantem a antiga, avisa e PEDE OUTRA esperando a
# nova; sem resposta (rede/5xx) guarda sem fingir
# ok, confessa que nao testou e oferece "testa a
# chave" depois (com antiga valida, a nova espera
# cifrada no pendente e a antiga segue ativa).
# Fila uma por vez so avanca no ok/sem-teste ou no
# "pula/depois". Frases curtas conseguido/erro, sem
# ecoar pedaco nenhum da chave.
# v7.6.6 (Senhor: ele pede chave nova e o colar nao
# fechava o ciclo): pedir UMA chave por vez (fila:
# pede a primeira, espera colar/testar/confirmar,
# so entao a proxima; "pula/depois" avanca sem
# guardar nem loop), colar na Conversa intercepta/
# mascara/guarda no cofre certo e TESTA na hora com
# chamada leve (Groq/Gemini/OpenRouter/NVIDIA/
# OpenAI/GitHub/Google/HA/Telegram getMe), frase
# curta ok/falhou sem ecoar valor. Chave nova que
# nao passa no teste NAO apaga a antiga (mantem e
# confessa); sem antiga, a guardada fica mesmo se o
# teste falhar. Token do bot colado na Conversa do
# PC guarda no cofre do bot e testa; pelo Telegram
# continua recusado sem ecoar/guardar.
# Pedido do Carlos: ele nao achou a tela Casa e colou o
# token do Home Assistant na propria Conversa; a v7.4.4
# nao reconheceu o JWT puro, exibiu o segredo no balao e
# caiu no cerebro morto. Agora segredo colado na Conversa
# LOCAL e interceptado ANTES de qualquer cerebro (local
# Llama ou nuvem), memoria, diario, historico/contexto ou
# persistencia: guarda no armazenamento que ja existe
# (cofre do HA, configs Groq/Gemini/NVIDIA/OpenRouter,
# cofre da senha do sistema) ou num cofre local generico
# cifrado, mascara o balao e responde curto: "Guardei,
# Senhor." Nunca ecoa valor, prefixo/sufixo nem tamanho.
#
# Telegram (v7.9.4, Senhor insistiu): chave SO do
# dono pareado em chat privado e aceita — mensagem
# apagada na hora (deleteMessage), mascarada,
# guardada so no cofre local e testada uma por vez,
# com aviso de que passou pela nuvem do Telegram
# (chave_telegram.py + telegram_bot.py + entalho).
# Aprovado barrado, estranho em silencio, grupo
# nunca. Token do proprio bot continua excecao:
# pelo Telegram nao guarda nem troca; so campo
# mascarado da tela Celular ou Conversa do PC.
#
# Sem Qt: deteccao/armazenamento testaveis com fakes.
# Nenhuma funcao daqui imprime, registra ou devolve o
# valor em mensagem — so detectar() carrega o valor no
# dict interno, pra guardar() usar e descartar.
import base64
import json
import os
import re
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_COFRE_GENERICO = "segredos_cofre.cofre"
MASCARA = "••••••••"
JANELA_ASSOCIACAO_S = 30 * 60

# Servicos conhecidos: chave interna -> rotulo curto que
# pode aparecer na resposta (nunca o valor).
ROTULOS = {
    "home_assistant": "Home Assistant",
    "groq": "Groq",
    "gemini": "Gemini",
    "nvidia": "NVIDIA",
    "openrouter": "OpenRouter",
    "grok": "Grok (xAI, só grátis)",
    "telegram": "Telegram",
    "senha_sistema": "senha do sistema",
    "openai": "OpenAI",
    "github": "GitHub",
    "google": "Google",
}

# Apelidos/typos razoaveis (texto ja sem acento/minusculo).
_ALIASES = (
    ("home_assistant", re.compile(
        r"\bhome\s*assistant\b|\bhomeassistant\b"
        r"|\btoken da casa\b|\bcasa inteligente\b"
        r"|\bdo ha\b|\bda ha\b|\bpro ha\b|\bpra ha\b"
        r"|\bha\b(?=\s*(?:[:=]|$))")),
    ("groq", re.compile(r"\bgroq{1,2}\b|\bgrog\b")),
    ("gemini", re.compile(
        r"\bgemini\b|\bgeminy\b|\bgemmini\b|\bgemine\b")),
    ("nvidia", re.compile(
        r"\bnvidia\b|\benvidia\b|\bnvidea\b")),
    ("openrouter", re.compile(
        r"\bopen\s*router\b|\bopenrouter\b"
        r"|\bopenruter\b|\bopenroter\b")),
    ("grok", re.compile(r"\bgrok\b|\bx\s*ai\b|\bxai\b")),
    ("telegram", re.compile(r"\btelegram\b")),
    ("openai", re.compile(r"\bopen\s*ai\b|\bopenai\b")),
    ("github", re.compile(r"\bgithub\b|\bgit\s*hub\b")),
    ("google", re.compile(r"\bgoogle\b")),
)

_RE_JWT = re.compile(
    r"\b[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
    r"\.[A-Za-z0-9_-]{4,}\b")
_RE_TELEGRAM = re.compile(
    r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b")
# Prefixo -> servico certo (None = prefixo generico,
# nao classificar com certeza falsa: vai pra pendente).
_PREFIXOS = (
    (re.compile(r"\bgsk_[A-Za-z0-9_-]{16,}\b"), "groq"),
    (re.compile(r"\bsk-or-[A-Za-z0-9_-]{16,}\b"),
     "openrouter"),
    (re.compile(r"\bxai-[A-Za-z0-9_-]{16,}\b"),
     "grok"),
    (re.compile(r"\bnvapi-[A-Za-z0-9_-]{16,}\b"), "nvidia"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
     "github"),
    # v7.7.2: org_/org-/sk-org-/sk_org_ (servico nao
    # da pra afirmar pelo prefixo: contexto/rotulo
    # decide, senao pendente + pergunta). Separador
    # obrigatorio: "organizacao"/"orgulho" nao entram.
    (re.compile(
        r"\bsk[-_]org[-_][A-Za-z0-9_-]{12,}\b"), None),
    (re.compile(r"\borg[-_][A-Za-z0-9_-]{12,}\b"),
     None),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
     "github"),
    (re.compile(r"\bAIza[A-Za-z0-9_-]{20,}\b"), None),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"), None),
    (re.compile(r"\bxox[bap]-[A-Za-z0-9-]{10,}\b"), None),
    (re.compile(r"\bAKIA[A-Z0-9]{16}\b"), None),
    (re.compile(r"\bglpat-[A-Za-z0-9_-]{16,}\b"), None),
)
_RE_BEARER = re.compile(
    r"\bbearer\s+([A-Za-z0-9._-]{16,})", re.IGNORECASE)
_RE_ROTULO = re.compile(
    r"\b(token|chave|api[_ ]?key|apikey|senha|password|"
    r"passwd|segredo|credencial|secret)\b")
_RE_INTENCAO = re.compile(
    r"\b(guarda|guardar|guarde|salva|salvar|anota|"
    r"anotar|lembra|lembrar|usa|usar|use|cola|colar|"
    r"colando|toma|configura|configurar|conecta|"
    r"conectar|ativa|ativar|cadastra|cadastrar|"
    r"registra|registrar|aqui esta|esse e|essa e|"
    r"esta aqui|ta aqui)\b")

_PALAVRAS_COMUNS = {
    "token", "chave", "senha", "segredo", "isso", "isto",
    "aquilo", "nada", "qual", "como", "onde", "quando",
    "porque", "muito", "pouco", "errada", "errado",
    "nova", "novo", "velha", "velho", "minha", "meu",
    "sua", "seu", "dele", "dela", "casa", "sistema",
    "exemplo", "teste", "expirado", "expirou", "venceu",
    # Estado da chave nas frases do proprio Ultron
    # (v7.7.2): "Chave recusada pelo Groq" nao e
    # segredo colado, nao mascara nem intercepta.
    "recusada", "recusado", "invalida", "invalido",
    "expirada", "vencida", "aceita", "aceito",
    "funcionando", "testada", "testado", "guardada",
    "guardado", "mantida", "antiga", "antigo",
    "certa", "certo", "esperando", "resposta",
    "longa", "duracao", "api", "key", "para", "pra",
    "pro", "com", "sem", "que", "nao", "sim", "uma",
    "senhor", "carlos", "duda",
    "um", "o", "a", "e", "eh", "do", "da", "de", "dos",
    "das", "no", "na", "em", "ao", "aos", "por", "pelo",
    "pela", "esse", "essa", "este", "esta", "aquele",
    "aquela", "outro", "outra", "mesmo", "mesma",
    "guardar", "guarda", "salvar", "salva", "anotar",
    "anota", "lembrar", "lembra", "usar", "usa",
    "home", "assistant", "groq", "gemini", "nvidia",
    "openrouter", "grok", "telegram", "openai", "github",
    "google", "wifi", "banco", "email", "gmail",
}
_PLACEHOLDERS = {
    "1234", "12345", "123456", "1234567", "12345678",
    "0000", "000000", "1111", "111111", "abc123",
    "senha123", "password", "changeme", "exemplo",
    "teste123", "xxxx", "xxxxx", "xxxxxxxx",
    "sua_chave", "seu_token", "sua_senha", "seu-token",
    "sua-chave", "token_aqui", "chave_aqui",
}


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    return _sem_acento(texto).lower()


def _limpar_valor(bruto):
    """Tira aspas/pontuacao de volta do valor colado."""
    v = str(bruto or "").strip()
    v = v.strip("`'\"“”‘’")
    v = v.rstrip(".,;:!?)\"]}'")
    v = v.lstrip("([{\"'`")
    return v.strip()


def _eh_placeholder(valor):
    v = _norm(valor).strip()
    if not v or v in _PLACEHOLDERS:
        return True
    if v.startswith(("sua_", "seu_", "sua-", "seu-",
                     "xxx", "<", "exemplo", "fake",
                     "placeholder")):
        return True
    # "org_xxxx...", "sk-exemplo..." nao sao chave.
    resto = re.sub(
        r"^(sk[-_]org[-_]|org[-_]|sk-|gsk_|ghp_|"
        r"github_pat_|nvapi-|glpat-)", "", v)
    if resto != v and (resto.startswith(
            ("xxx", "exemplo", "fake", "placeholder",
             "sua", "seu")) or len(set(resto)) == 1):
        return True
    if len(set(v)) == 1 and len(v) >= 3:
        return True
    return False


def _jwt_valido(candidato):
    """JWT de verdade: header base64url e JSON com alg.
    Versao de arquivo (1.2.3) e nome com ponto nao entram.
    Nao devolve nem registra nada do conteudo."""
    partes = str(candidato or "").split(".")
    if len(partes) != 3:
        return False
    try:
        cab = partes[0] + "=" * (-len(partes[0]) % 4)
        dados = json.loads(base64.urlsafe_b64decode(
            cab.encode("ascii")).decode("utf-8"))
    except Exception:
        return False
    return isinstance(dados, dict) and bool(
        dados.get("alg") or dados.get("typ"))


def _servico_no_texto(norm):
    for servico, padrao in _ALIASES:
        if padrao.search(norm):
            return servico
    return None


def _forca_valor(valor):
    """2 = forte (segredo com cara de segredo),
    1 = medio, 0 = fraco/palavra comum."""
    v = str(valor or "")
    if len(v) < 4 or _eh_placeholder(v):
        return 0
    if _norm(v) in _PALAVRAS_COMUNS:
        return 0
    tem_digito = any(c.isdigit() for c in v)
    tem_letra = any(c.isalpha() for c in v)
    tem_simbolo = any(not c.isalnum() for c in v)
    if len(v) >= 20 and tem_letra:
        return 2
    if len(v) >= 12 and tem_digito and tem_letra:
        return 2
    if len(v) >= 8 and tem_digito and tem_letra \
            and tem_simbolo:
        return 2
    if len(v) >= 8 and tem_digito and tem_letra:
        return 1
    if len(v) >= 6:
        return 1
    return 0


def _palavras(texto):
    return [(m.group(0), m.start(), m.end())
            for m in re.finditer(r"\S+", texto)]


def _extrair_rotulado(texto, norm):
    """'token do HA: X', 'guarda esse token X',
    'senha do wifi e X guarda' -> dict ou None.
    Varre as palavras depois do rotulo pulando servico,
    conectores e intencao; a primeira que sobra e o
    valor candidato."""
    palavras = _palavras(texto)
    if not palavras:
        return None
    normas = [_norm(p[0]).strip(".,;:!?()[]{}\"'`")
              for p in palavras]
    intencao = bool(_RE_INTENCAO.search(norm))
    for i, palavra in enumerate(normas):
        if not _RE_ROTULO.fullmatch(palavra):
            continue
        rotulo = palavra
        servico = _servico_no_texto(norm)
        nome_generico = ""
        separador = False
        valor = ""
        # Palavras entre rotulo e valor: servico/nome.
        meio = []
        for j in range(i + 1, min(len(palavras), i + 10)):
            bruto = palavras[j][0]
            w = normas[j]
            if w in ("api", "key") and rotulo == "chave":
                continue
            if bruto.strip() in (":", "=", "->", "=>") \
                    or w in ("e", "eh"):
                separador = True
                continue
            if ":" in bruto or "=" in bruto:
                # "token:valor" / "chave=valor" colados.
                pedaco = re.split(r"[:=]", bruto, maxsplit=1)
                if len(pedaco) == 2 and pedaco[1].strip():
                    separador = True
                    valor = _limpar_valor(pedaco[1])
                    break
                separador = True
                continue
            if w in ("do", "da", "de", "dos", "das",
                     "para", "pro", "pra", "o", "a", "um",
                     "uma", "esse", "essa", "este",
                     "esta", "meu", "minha", "seu",
                     "sua", "dele", "dela", "longa",
                     "duracao"):
                continue
            if _RE_INTENCAO.fullmatch(w) or w in (
                    "guarda", "guardar", "salva",
                    "salvar", "anota", "anotar"):
                intencao = True
                continue
            if _servico_no_texto(w) or w in (
                    "home", "assistant", "ha", "open",
                    "router", "git", "hub"):
                continue
            # Primeira palavra que sobra: valor ou nome
            # do servico ("senha do wifi e X").
            candidato = _limpar_valor(bruto)
            seguinte = normas[j + 1] \
                if j + 1 < len(normas) else ""
            if seguinte in ("e", "eh") and \
                    _forca_valor(candidato) < 2 and \
                    len(meio) < 2:
                meio.append(w)
                separador = True
                continue
            if _forca_valor(candidato) == 0 and \
                    not separador and not intencao:
                # "senha errada de novo": conversa comum.
                break
            valor = candidato
            break
        if not valor and intencao and i > 0:
            # "casa123 guarda essa senha do wifi"
            anterior = _limpar_valor(palavras[i - 1][0])
            # pula "essa/esse" entre valor e rotulo
            if _norm(anterior) in ("essa", "esse",
                                   "esta", "este") \
                    and i > 1:
                anterior = _limpar_valor(
                    palavras[i - 2][0])
            if _forca_valor(anterior) >= 1:
                valor = anterior
        if not valor or _eh_placeholder(valor):
            continue
        if meio and not servico:
            nome_generico = " ".join(meio)[:40]
        if not nome_generico and not servico:
            # Nome logo depois do rotulo: "senha wifi X"
            # ja foi tratado como valor; sem nome, generico
            # sem nome vai pra pendente se nao houver
            # intencao/separador.
            pass
        forca = _forca_valor(valor)
        if forca == 0:
            # Senha curta so com intencao clara de guardar.
            if not (intencao and rotulo in (
                    "senha", "password", "passwd")
                    and len(valor) >= 4):
                continue
        if forca == 1 and not (intencao or separador
                               or servico):
            continue
        if forca == 1 and not intencao \
                and not separador and valor.isalpha():
            # "testa a chave depois", "chave recusada
            # pelo Groq": palavra comum depois do
            # rotulo e conversa, nao segredo (v7.7.2).
            continue
        if forca == 1 and separador and not intencao \
                and not servico and not nome_generico:
            # "a chave e importante" e conversa; valor
            # de verdade tem digito/simbolo ou posse
            # ("minha senha e ...").
            tem_digito = any(c.isdigit() for c in valor)
            tem_simbolo = any(
                not c.isalnum() for c in valor)
            possessivo = bool(re.search(
                r"\b(minha|meu)\b", norm))
            if not (tem_digito or tem_simbolo
                    or possessivo):
                continue
        return {
            "valor": valor,
            "servico": servico,
            "nome": nome_generico,
            "rotulo": rotulo,
            "intencao": intencao,
            "separador": separador,
            "tipo": "rotulo",
        }
    return None


def servico_do_texto(texto):
    """Servico citado no texto (pra contexto do pedido),
    ou None. Sem valor nenhum envolvido."""
    norm = _norm(texto)
    if re.search(r"\bsenha\b[^.]{0,24}\b(sistema|pc|"
                 r"computador|linux|mint|sudo)\b", norm):
        return "senha_sistema"
    return _servico_no_texto(norm)


def detectar(texto, contexto_servico=None,
             ha_tem_token=None):
    """Segredo colado na mensagem, ou None (conversa
    comum nao e roubada). contexto_servico: servico que
    o Ultron acabou de pedir (ex.: 'home_assistant').
    ha_tem_token: True/False/None (None = nao sei; quem
    chama decide com o estado real).

    Devolve dict interno {valor, servico, nome, tipo,
    ambiguo, alternativas} — valor NUNCA vai pra tela,
    log ou cerebro; so guardar() consome."""
    bruto = str(texto or "").strip()
    if not bruto:
        return None
    norm = _norm(bruto)
    intencao = bool(_RE_INTENCAO.search(norm))
    servico_texto = _servico_no_texto(norm)
    # Senha do sistema/pc tem cofre proprio.
    if re.search(r"\bsenha\b[^.]{0,24}\b(sistema|pc|"
                 r"computador|linux|mint|sudo)\b", norm) \
            or re.search(r"\bsenha do sistema\b", norm):
        servico_texto = "senha_sistema"

    # 1) Token do bot do Telegram: barra, nao guarda.
    m = _RE_TELEGRAM.search(bruto)
    if m:
        return {"valor": m.group(0), "servico": "telegram",
                "nome": "", "tipo": "telegram",
                "ambiguo": False, "alternativas": ()}

    # 2) JWT valido em qualquer posicao.
    for m in _RE_JWT.finditer(bruto):
        candidato = m.group(0)
        if not _jwt_valido(candidato):
            continue
        servico = servico_texto or contexto_servico
        ambiguo = False
        alternativas = ()
        if not servico:
            if ha_tem_token is False:
                # HA ainda sem token: e quase certamente
                # ele; guarda e diz que foi pro HA.
                servico = "home_assistant"
            else:
                ambiguo = True
                alternativas = ("home_assistant",)
        return {"valor": candidato, "servico": servico,
                "nome": "", "tipo": "jwt",
                "ambiguo": ambiguo,
                "alternativas": alternativas}

    # 3) Prefixos conhecidos.
    for padrao, servico_prefixo in _PREFIXOS:
        m = padrao.search(bruto)
        if not m or _eh_placeholder(m.group(0)):
            continue
        servico = servico_texto or contexto_servico
        ambiguo = False
        alternativas = ()
        if servico and not servico_prefixo and \
                m.group(0).startswith("AIza") and \
                servico not in ("gemini", "google"):
            ambiguo = True
            alternativas = (servico, "gemini")
            servico = None
        elif servico and servico_prefixo and \
                servico != servico_prefixo:
            # Rotulo diz um servico, prefixo diz outro:
            # nao classificar errado com certeza falsa.
            ambiguo = True
            alternativas = (servico, servico_prefixo)
            servico = None
        elif not servico:
            servico = servico_prefixo
            if servico is None:
                ambiguo = True
                if m.group(0).startswith("AIza"):
                    alternativas = ("gemini", "google")
        return {"valor": m.group(0), "servico": servico,
                "nome": "", "tipo": "prefixo",
                "ambiguo": ambiguo,
                "alternativas": alternativas}

    # 4) Bearer colado.
    m = _RE_BEARER.search(bruto)
    if m and not _eh_placeholder(m.group(1)):
        servico = servico_texto or contexto_servico
        return {"valor": m.group(1), "servico": servico,
                "nome": "", "tipo": "bearer",
                "ambiguo": not servico,
                "alternativas": ()}

    # 5) Rotulo + valor ("token do HA: X" etc.).
    achado = _extrair_rotulado(bruto, norm)
    if achado:
        servico = achado["servico"] or servico_texto \
            or contexto_servico
        nome = achado["nome"]
        if servico == "senha_sistema":
            nome = ""
        ambiguo = False
        if not servico and not nome:
            # Sem servico nem nome: com intencao/separador
            # guarda generico; sem, pendente + pergunta.
            ambiguo = not (achado["intencao"]
                           or achado["separador"])
            if not ambiguo:
                nome = "geral"
        return {"valor": achado["valor"],
                "servico": servico, "nome": nome,
                "tipo": "rotulo", "ambiguo": ambiguo,
                "alternativas": ()}

    # 6) Token puro colado (uma palavra so, forte).
    limpo = _limpar_valor(bruto)
    if " " not in limpo and "\n" not in limpo:
        if re.fullmatch(r"[A-Fa-f0-9]{32,}", limpo) or \
                (len(limpo) >= 24
                 and re.fullmatch(
                     r"[A-Za-z0-9_+/=-]+", limpo)
                 and any(c.isdigit() for c in limpo)
                 and any(c.isupper() for c in limpo)
                 and any(c.islower() for c in limpo)):
            servico = contexto_servico
            return {"valor": limpo, "servico": servico,
                    "nome": "", "tipo": "puro",
                    "ambiguo": not servico,
                    "alternativas": ()}
    return None


def mascarar_texto(texto):
    """Texto seguro pra exibir/gravar: todo segredo
    detectavel vira [oculto], rotulo fica. Conversa
    comum passa intacta."""
    t = str(texto or "")
    if not t:
        return t
    t = t.replace(MASCARA, MASCARA)
    t = _RE_TELEGRAM.sub(MASCARA, t)
    for m in list(_RE_JWT.finditer(t)):
        if _jwt_valido(m.group(0)):
            t = t.replace(m.group(0), MASCARA)
    for padrao, _servico in _PREFIXOS:
        t = padrao.sub(MASCARA, t)
    t = _RE_BEARER.sub("Bearer " + MASCARA, t)
    # Rotulo com separador e valor: mascara o valor
    # mesmo se for exemplo curto (persistencia segura).
    def _troca_rotulo(m):
        sep, valor = m.group(2), m.group(3)
        if valor == MASCARA:
            return m.group(0)
        if _norm(sep).strip() in ("e", "eh"):
            if _norm(valor) in _PALAVRAS_COMUNS:
                return m.group(0)
            tem_digito = any(c.isdigit() for c in valor)
            tem_simbolo = any(
                not c.isalnum() for c in valor)
            possessivo = bool(re.search(
                r"\b(minha|meu)\b",
                _norm(t[:m.start()])))
            if not (tem_digito or tem_simbolo
                    or possessivo or len(valor) >= 16):
                return m.group(0)
        return m.group(1) + sep + MASCARA
    t = re.sub(
        r"\b(senha|password|passwd|token|api[_ ]?key|"
        r"chave(?:\s+de\s+api|\s+do\s+\w+|\s+da\s+\w+)?|"
        r"segredo|credencial|secret)\b"
        r"(\s*(?:e|é|eh|:|=)\s*)(\S{4,})",
        _troca_rotulo, t, flags=re.IGNORECASE)
    # Rotulado forte sem separador ("guarda esse token X")
    achado = detectar(t)
    if achado and achado.get("valor") and \
            achado["valor"] not in (MASCARA,
                                    "oculto"):
        t = t.replace(achado["valor"], MASCARA)
    return t


# ------------------------------------------------- cofre generico --
def _caminho_cofre(pasta=None):
    env = os.environ.get("ULTRON_SEGREDOS_COFRE")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_COFRE_GENERICO)


def _ler_cofre(pasta=None):
    try:
        with open(_caminho_cofre(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        dados = {}
    if not isinstance(dados, dict):
        dados = {}
    if not isinstance(dados.get("itens"), dict):
        dados["itens"] = {}
    return dados


def _gravar_cofre(dados, pasta=None):
    """Escrita atomica, arquivo 0600. Conteudo cifrado
    item a item (senha_cofre); nunca texto puro."""
    caminho = _caminho_cofre(pasta)
    pasta_dados = os.path.dirname(caminho) or "."
    os.makedirs(pasta_dados, exist_ok=True)
    tmp = caminho + ".tmp"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT
                 | os.O_TRUNC, 0o600)
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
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


def _cifrar_valor(valor):
    import senha_cofre
    return senha_cofre._cifrar(valor)


def _decifrar_valor(registro):
    import senha_cofre
    return senha_cofre._decifrar(registro)


def guardar_generico(nome, valor, pasta=None):
    """Segredo nomeado no cofre generico cifrado.
    Devolve True/False; nunca devolve o valor."""
    nome = _norm(nome).strip()[:60] or "geral"
    try:
        registro = _cifrar_valor(str(valor))
    except Exception:
        return False
    dados = _ler_cofre(pasta)
    dados["itens"][nome] = {
        "registro": registro,
        "quando": int(time.time()),
    }
    return _gravar_cofre(dados, pasta)


def guardar_pendente(valor, pasta=None, tipo=""):
    """Segredo ambiguo: guarda cifrado como pendente
    (nao perde, nao manda pra cerebro) ate ele dizer
    de qual servico e."""
    try:
        registro = _cifrar_valor(str(valor))
    except Exception:
        return False
    dados = _ler_cofre(pasta)
    dados["pendente"] = {
        "registro": registro,
        "quando": int(time.time()),
        "tipo": str(tipo or ""),
    }
    return _gravar_cofre(dados, pasta)


def info_pendente(pasta=None):
    """{quando, tipo} do pendente, ou None. Sem valor."""
    pendente = _ler_cofre(pasta).get("pendente")
    if not isinstance(pendente, dict) \
            or not pendente.get("registro"):
        return None
    return {"quando": int(pendente.get("quando") or 0),
            "tipo": str(pendente.get("tipo") or "")}


def _valor_pendente(pasta=None):
    pendente = _ler_cofre(pasta).get("pendente") or {}
    registro = pendente.get("registro")
    if not registro:
        return ""
    try:
        return _decifrar_valor(registro) or ""
    except Exception:
        return ""


def descartar_pendente(pasta=None):
    dados = _ler_cofre(pasta)
    if "pendente" not in dados:
        return False
    dados.pop("pendente", None)
    return _gravar_cofre(dados, pasta)


def nomes_guardados(pasta=None):
    """Nomes no cofre generico (sem valores)."""
    return sorted(_ler_cofre(pasta)["itens"].keys())


# ------------------------------------------------------ guardar --
def guardar(deteccao, pasta=None):
    """Guarda no armazenamento dono do servico.
    Devolve (ok, servico_ou_nome, ambiguo).
    Telegram nunca guarda por aqui."""
    if not deteccao or not deteccao.get("valor"):
        return False, "", False
    valor = str(deteccao["valor"])
    servico = deteccao.get("servico")
    nome = str(deteccao.get("nome") or "").strip()
    if servico == "telegram":
        # v7.6.6: colado na Conversa do PC (interceptado
        # e mascarado antes de historico/cerebro),
        # guarda no cofre do bot. Pelo Telegram quem
        # chama nem chega aqui (recusa sem guardar).
        try:
            import telegram_bot as _tg
            ok, _msg = _tg.salvar_token(valor, pasta)
            return bool(ok), servico, False
        except Exception:
            return False, servico, False
    if deteccao.get("ambiguo") or (not servico
                                   and not nome):
        ok = guardar_pendente(valor, pasta,
                              deteccao.get("tipo", ""))
        return ok, "", True
    try:
        if servico == "home_assistant":
            import casa_ha
            ok, _onde, _msg = casa_ha.salvar_token(
                valor, pasta)
            if ok:
                try:
                    casa_ha.cache().invalidar()
                except Exception:
                    pass
            return bool(ok), servico, False
        if servico == "groq":
            import groq as _groq
            atual = _groq.carregar_groq_config(pasta)
            ok = _groq.salvar_groq_config(
                valor, atual.get("modelo"), pasta=pasta)
            return bool(ok), servico, False
        if servico == "gemini":
            import gemini as _gemini
            atual = _gemini.carregar_gemini_config(pasta)
            ok = _gemini.salvar_gemini_config(
                valor, atual.get("modelo"), pasta=pasta)
            return bool(ok), servico, False
        if servico in ("nvidia", "openrouter", "grok"):
            import provedor_openai
            ok = provedor_openai.salvar_config(
                servico, chave=valor, pasta=pasta)
            return bool(ok), servico, False
        if servico == "senha_sistema":
            import senha_cofre
            ok, _onde, _msg = senha_cofre.salvar_senha(
                valor, pasta)
            return bool(ok), servico, False
    except Exception:
        return False, servico or nome, False
    # Servico nomeado sem armazenamento proprio
    # (openai, github, wifi, banco...): cofre generico.
    rotulo = nome or servico or "geral"
    ok = guardar_generico(rotulo, valor, pasta)
    return ok, rotulo, False


def associar_pendente(servico_ou_nome, pasta=None):
    """Resposta curta dele ("groq", "home assistant",
    "wifi") associa o pendente ao servico/nome.
    Devolve (ok, servico_ou_nome)."""
    valor = _valor_pendente(pasta)
    if not valor:
        return False, ""
    alvo = _norm(servico_ou_nome).strip()
    servico = _servico_no_texto(alvo)
    if alvo in ("ha", "casa", "home assistant",
                "homeassistant"):
        servico = "home_assistant"
    deteccao = {"valor": valor, "servico": servico,
                "nome": "" if servico else alvo[:60],
                "tipo": "pendente", "ambiguo": False}
    ok, destino, _amb = guardar(deteccao, pasta)
    if ok:
        descartar_pendente(pasta)
    return ok, destino


def reconhecer_associacao(texto, pasta=None, agora=None):
    """Ele respondeu de qual servico e o pendente?
    Devolve ('associar', alvo) | ('descartar', '') |
    None. Nome curto so vale com pendente recente;
    frase explicita ("aquele token e do groq") vale
    sempre que houver pendente."""
    info = info_pendente(pasta)
    if not info:
        return None
    norm = _norm(texto).strip(" .,;:!?")
    if not norm or len(norm) > 80:
        return None
    if re.fullmatch(
            r"(descarta|apaga|esquece|joga fora|"
            r"cancela)( esse| aquele)?( token| segredo|"
            r" chave)?", norm):
        return ("descartar", "")
    explicito = re.search(
        r"\b(?:aquele|esse|o)\s+(?:token|segredo|chave)"
        r"\s+(?:e|eh)\s+(?:do|da|de|pro|pra)\s+(.+)$",
        norm)
    if explicito:
        return ("associar", explicito.group(1).strip())
    agora = agora if agora is not None else time.time()
    recente = (agora - info["quando"]
               <= JANELA_ASSOCIACAO_S)
    if not recente:
        return None
    # Resposta curta: so o nome do servico (com ou sem
    # "e do/da", "do/da" na frente).
    curto = re.sub(r"^(e|eh)\s+", "", norm)
    curto = re.sub(r"^(do|da|de|pro|pra|para)\s+", "",
                   curto)
    if len(curto.split()) > 3:
        return None
    if _servico_no_texto(curto) or curto in (
            "ha", "casa", "wifi", "banco", "email",
            "gmail", "openai", "github", "google"):
        return ("associar", curto)
    return None


# ---------------- testar chave + fila (v7.6.6) -------
# Chamada leve/segura por servico (GET de modelos/
# conta, getMe, /api/ do HA). Transporte injetavel:
# (metodo, url, cabecalhos, timeout) -> (status, dados).
# Valor nunca aparece em frase, retorno ou relatorio.
_TESTES_HTTP = {
    "groq": ("https://api.groq.com/openai/v1/models",
             "bearer"),
    "gemini": ("https://generativelanguage.googleapis"
               ".com/v1beta/models", "x-goog-api-key"),
    "google": ("https://generativelanguage.googleapis"
               ".com/v1beta/models", "x-goog-api-key"),
    "openrouter": ("https://openrouter.ai/api/v1/"
                   "auth/key", "bearer"),
    # GET modelos nao gera texto nem gasta credito.
    "grok": ("https://api.x.ai/v1/models", "bearer"),
    "nvidia": ("https://integrate.api.nvidia.com/v1/"
               "models", "bearer"),
    "openai": ("https://api.openai.com/v1/models",
               "bearer"),
    "github": ("https://api.github.com/user", "bearer"),
}
SERVICOS_TESTAVEIS = tuple(_TESTES_HTTP) + (
    "home_assistant", "telegram")


def _transporte_http_real(metodo, url, cabecalhos,
                          timeout):
    import urllib.error
    import urllib.request
    cab = dict(cabecalhos or {})
    # v7.36.19: sem User-Agent o Cloudflare da
    # Groq devolve 403/1010 e chave boa parecia
    # recusada. UA proprio sempre.
    cab.setdefault("User-Agent", "DUKA/7.36.19")
    req = urllib.request.Request(
        url, headers=cab, method=metodo)
    try:
        with urllib.request.urlopen(
                req, timeout=timeout) as resp:
            return int(resp.status), None
    except urllib.error.HTTPError as exc:
        return int(exc.code), None
    except Exception:
        return 0, None


def _ler_valor_guardado(servico, pasta=None):
    """Valor guardado do servico (uso interno, testar/
    comparar). '' se nao tem. Nunca exibir/logar."""
    try:
        if servico == "home_assistant":
            import casa_ha
            return casa_ha.obter_token(pasta) or ""
        if servico == "groq":
            import groq as _g
            return _g.carregar_groq_config(
                pasta).get("chave") or ""
        if servico == "gemini":
            import gemini as _g
            return _g.carregar_gemini_config(
                pasta).get("chave") or ""
        if servico in ("nvidia", "openrouter", "grok"):
            import provedor_openai as _p
            return _p.carregar_config(pasta).get(
                servico, {}).get("chave") or ""
        if servico == "telegram":
            import telegram_bot as _tg
            return _tg.obter_token(pasta) or ""
        if servico == "senha_sistema":
            import senha_cofre
            return senha_cofre.obter_senha(pasta) or ""
        item = _ler_cofre(pasta)["itens"].get(
            _norm(servico or "").strip()) or {}
        if item.get("registro"):
            return _decifrar_valor(item["registro"]) or ""
    except Exception:
        pass
    return ""


def obter_valor_guardado(servico, pasta=None):
    """Valor guardado pro uso interno do proprio
    servico (ex.: upload GitHub v7.7.8 usa o token
    do cofre na chamada ao GitHub). Nunca exibir,
    logar ou mandar pra outro lugar."""
    return _ler_valor_guardado(servico, pasta)


# Status que significam "chave recusada" por servico
# (v7.7.2): Gemini/Google devolvem 400 pra chave
# invalida; getMe do Telegram, 404. Rede fora/5xx/
# 429 = inconclusivo (nao fingir ok nem recusada).
_STATUS_RECUSA = {
    "gemini": (400, 401, 403),
    "google": (400, 401, 403),
    "telegram": (401, 404),
}


def _estado_do_status(servico, status):
    if status == 200:
        return "ok"
    if status in _STATUS_RECUSA.get(
            servico, (401, 403)):
        return "recusada"
    return "inconclusivo"


def testar_valor(servico, valor, pasta=None,
                 transporte=None, transporte_ha=None,
                 timeout=8):
    """Testa a chave CANDIDATA sem guardar nada
    (chamada minima so ao proprio servico).
    Devolve {estado: ok|recusada|inconclusivo|
    sem_teste, status}. Sem valor em campo nenhum."""
    servico = str(servico or "")
    if servico not in SERVICOS_TESTAVEIS:
        return {"estado": "sem_teste", "status": 0}
    valor = str(valor or "").strip()
    if not valor:
        return {"estado": "recusada", "status": 0}
    if servico == "home_assistant":
        try:
            import casa_ha
            cfg = casa_ha.carregar_config(pasta)
            cfg = dict(cfg or {})
            cfg["token_ha"] = valor
            ok, texto = casa_ha.ha_conectado(
                cfg=cfg, pasta=pasta,
                transporte=transporte_ha)
            if ok:
                return {"estado": "ok", "status": 200}
            m = re.search(r"respondeu\s+(\d{3})",
                          str(texto or ""))
            status = int(m.group(1)) if m else 0
            return {"estado": _estado_do_status(
                        servico, status),
                    "status": status}
        except Exception:
            return {"estado": "inconclusivo",
                    "status": 0}
    if servico == "telegram":
        url = ("https://api.telegram.org/bot%s/getMe"
               % valor)
        cabecalhos = {}
    else:
        url, estilo = _TESTES_HTTP[servico]
        if estilo == "x-goog-api-key":
            cabecalhos = {"x-goog-api-key": valor}
        else:
            cabecalhos = {
                "Authorization": "Bearer " + valor}
        if servico == "github":
            cabecalhos["Accept"] = (
                "application/vnd.github+json")
    chamar = transporte or _transporte_http_real
    try:
        status, _dados = chamar(
            "GET", url, cabecalhos, timeout)
        status = int(status or 0)
    except Exception:
        status = 0
    return {"estado": _estado_do_status(servico,
                                        status),
            "status": status}


def testar_chave(servico, pasta=None, transporte=None,
                 transporte_ha=None, timeout=8):
    """Testa a chave JA guardada do servico."""
    return testar_valor(
        servico, _ler_valor_guardado(servico, pasta),
        pasta=pasta, transporte=transporte,
        transporte_ha=transporte_ha, timeout=timeout)


def pedido_chave_nova(servico, motivo="invalida"):
    """Frase curta pedindo UMA chave: qual servico e
    por que, sem ecoar valor antigo (v7.6.6)."""
    rotulo = ROTULOS.get(servico, servico or "serviço")
    porque = {
        "sem_chave": "tô sem a chave do %s" % rotulo,
        "invalida": "a chave do %s não foi aceita"
                    % rotulo,
        "expirada": "a chave do %s venceu" % rotulo,
    }.get(motivo, "preciso de uma chave nova do %s"
          % rotulo)
    if servico == "grok":
        return ("Senhor, Grok só entra grátis: abre "
                "https://console.x.ai, confere em "
                "Billing se há crédito grátis/"
                "promocional e deixa a fatura "
                "pós-paga em US$ 0. Se tiver, cria "
                "a key em API Keys e cola aqui ou "
                "no meu Telegram privado; guardo "
                "mascarada e testo sem gerar texto. "
                "Depois diz 'confirma crédito grátis "
                "do Grok' pra destravar. Sem crédito "
                "grátis, não compro nem gasto pago.")
    # v7.21.2 (08:41 "nem mandou o link"): o pedido
    # ja vem com link oficial + passo a passo, sem
    # o Senhor precisar pedir "procura uma key".
    try:
        import chave_telegram as _ct_guia
        guia = _ct_guia.guia_proativo_key(
            servico, motivo)
    except Exception:
        guia = ""
    if guia:
        return guia + " Ou diz 'pula'."
    return ("Senhor, %s. Cola uma nova aqui na "
            "Conversa ou no meu Telegram privado que "
            "apago a mensagem, guardo mascarada e "
            "testo na hora. Ou diz 'pula'." % porque)


class FilaPedidosChave(object):
    """Pedir chave UMA POR VEZ (v7.6.6): pede a
    primeira, espera colar/testar/confirmar ou
    pular, so entao pede a proxima. Nunca lista."""

    def __init__(self):
        self._fila = []
        self.atual = None

    def pedir(self, pedidos):
        """pedidos: [(servico, motivo), ...]. Devolve a
        frase do PRIMEIRO pedido ou '' se ja tem um
        ativo (nao despeja lista, nao repete)."""
        for servico, motivo in pedidos or []:
            if not servico:
                continue
            if servico == self.atual or any(
                    s == servico for s, _m in self._fila):
                continue
            self._fila.append((servico, motivo))
        if self.atual is not None or not self._fila:
            return ""
        return self._proximo()

    def _proximo(self):
        if not self._fila:
            self.atual = None
            return ""
        servico, motivo = self._fila.pop(0)
        self.atual = servico
        return pedido_chave_nova(servico, motivo)

    def concluir_atual(self):
        """Colou/testou ok (ou sem teste): pede a
        proxima, se houver. Devolve frase ou ''."""
        self.atual = None
        return self._proximo()

    def pular_atual(self):
        """'pula/depois': avanca sem guardar nada."""
        self.atual = None
        return self._proximo()

    def cancelar_tudo(self):
        self._fila = []
        self.atual = None

    def pendentes(self):
        return ([self.atual] if self.atual else []) + [
            s for s, _m in self._fila]


_RE_PULAR_CHAVE = re.compile(
    r"^(pula|pular|depois|agora nao|cancela|cancelar|"
    r"deixa pra depois|esquece isso|nao quero|"
    r"sem chave mesmo)$")


def eh_pular_pedido_chave(texto):
    return bool(_RE_PULAR_CHAVE.fullmatch(
        _norm(texto).strip(" .,;:!?")))


def _relatar_falha_teste(relatar_erro, servico,
                         status, manteve_antiga):
    if not callable(relatar_erro):
        return
    try:
        relatar_erro({
            "area": "chave",
            "tentou": "testar a chave nova do %s "
                      "colada (Conversa/Telegram do dono)"
                      % ROTULOS.get(servico, servico),
            "aconteceu": "teste falhou (HTTP %s); %s"
                         % (status or "sem resposta",
                            "chave antiga mantida"
                            if manteve_antiga else
                            "nova nao ativada"),
            "causa_possivel": "chave recusada ou "
                              "servico sem resposta",
        })
    except Exception:
        pass


def frase_pendente(ok, alternativas=()):
    """Aviso curto do pendente (sem servico ainda):
    conseguiu guardar no cofre ou erro, sem ecoar."""
    if not ok:
        return ("Não consegui guardar, Senhor: cofre "
                "fechado. Não mandei pra cérebro "
                "nenhum. Cola de novo quando puder.")
    if alternativas:
        return ("Guardei no cofre, Senhor. Não "
                "consegui testar agora. É do %s?"
                % " ou ".join(
                    ROTULOS.get(a, a)
                    for a in list(alternativas)[:3]))
    return ("Guardei no cofre, Senhor. Não consegui "
            "testar agora. De qual serviço é?")


def _frase_erro_cofre(rotulo, antiga, testou_ok=False):
    frase = ""
    if testou_ok:
        frase = ("Testei e a chave do %s funciona, "
                 "Senhor, mas não consegui guardar: "
                 "cofre fechado." % rotulo)
    else:
        frase = ("Não consegui guardar, Senhor: "
                 "cofre fechado.")
    if antiga:
        frase += " Mantive a antiga."
    return frase + " Cola de novo quando puder."


def _frase_recusada(rotulo, antiga, status=0):
    # v7.36.19: motivo junto, sem expor valor:
    # 401 = chave nao aceita; 403 = sem
    # permissao/bloqueio (nao e a chave em si).
    motivo = {401: " (HTTP 401: chave não aceita)",
              403: " (HTTP 403: sem permissão ou "
                   "bloqueio, pode não ser a chave)",
              400: " (HTTP 400: chave não aceita)",
              404: " (HTTP 404: chave não aceita)"
              }.get(int(status or 0), "")
    frase = ("Chave recusada pelo %s, Senhor.%s"
             % (rotulo, motivo))
    if antiga:
        frase += " Mantive a antiga."
    return (frase + " Manda outra chave do %s que "
            "testo na hora." % rotulo)


def _voltar_ao_normal(destino, pasta=None):
    """Key nova OK (v7.9.4): sai do cooldown do
    failover e volta ao normal da escada. Frase
    curta so se ele estava descansando/reserva
    assumindo; senao ''."""
    try:
        import failover_leve as _fo
        if _fo.liberar_cooldown(destino, pasta=pasta):
            return (" Voltou ao normal, Senhor: %s "
                    "de novo na escada."
                    % ROTULOS.get(destino, destino))
    except Exception:
        pass
    return ""


def _resultado(ok, servico, pendente, teste, frase,
               manteve_antiga, outro, avancar):
    return {"ok": bool(ok), "servico": servico,
            "pendente": bool(pendente), "teste": teste,
            "resultado": teste, "frase": frase,
            "manteve_antiga": bool(manteve_antiga),
            "outro_servico": bool(outro),
            "avancar_fila": bool(avancar)}


def guardar_e_testar(deteccao, pasta=None,
                     transporte=None,
                     transporte_ha=None,
                     relatar_erro=None):
    """Colou -> cofre -> testa na hora -> avisa
    (v7.7.2). Testavel: testa a candidata ANTES de
    trocar. Ok guarda e confirma; recusada nao
    guarda por cima, mantem a antiga e pede outra;
    sem resposta guarda sem fingir ok (com antiga
    valida, a nova espera cifrada no pendente e a
    antiga segue ativa) e oferece testar depois.
    Devolve dict sem valor nenhum."""
    det = dict(deteccao or {})
    valor = str(det.get("valor") or "")
    servico = det.get("servico")
    nome = str(det.get("nome") or "").strip()
    esperado = det.get("contexto_esperado")
    outro = bool(esperado and servico
                 and servico != esperado)
    prefixo = ""
    if outro:
        prefixo = ("Essa é do %s, Senhor. "
                   % ROTULOS.get(servico, servico))
    if det.get("ambiguo") or (not servico and not nome):
        ok, _dest, _p = guardar(det, pasta)
        return _resultado(
            ok, "", True,
            "sem_teste" if ok else "erro_cofre",
            prefixo + frase_pendente(
                ok, det.get("alternativas") or []),
            False, outro, False)
    destino = servico or nome
    rotulo = ROTULOS.get(destino, destino)
    antiga = _ler_valor_guardado(destino, pasta)
    testavel = destino in SERVICOS_TESTAVEIS
    if not testavel:
        ok, _d, _p = guardar(det, pasta)
        if not ok:
            return _resultado(
                False, destino, False, "erro_cofre",
                prefixo + _frase_erro_cofre(
                    rotulo, antiga),
                bool(antiga), outro, False)
        registrar_apontador_cofre(destino, "sem_teste")
        if destino == "senha_sistema":
            frase = ("Guardei a senha do sistema no "
                     "cofre, Senhor. Não consegui "
                     "testar agora.")
        else:
            frase = ("Guardei a chave do %s no cofre, "
                     "Senhor. Não consegui testar "
                     "agora." % rotulo)
        return _resultado(True, destino, False,
                          "sem_teste", prefixo + frase,
                          False, outro, True)
    # Testa a candidata antes de guardar/trocar: a
    # chave so vai pro proprio servico, nunca pra
    # cerebro/nuvem alem dele.
    resultado = testar_valor(
        destino, valor, pasta=pasta,
        transporte=transporte,
        transporte_ha=transporte_ha)
    estado = resultado["estado"]
    if estado == "recusada":
        _relatar_falha_teste(
            relatar_erro, destino,
            resultado["status"], bool(antiga))
        return _resultado(
            False, destino, False, "recusada",
            prefixo + _frase_recusada(
                rotulo, antiga,
                resultado.get("status")),
            bool(antiga), outro, False)
    if estado == "inconclusivo":
        _relatar_falha_teste(
            relatar_erro, destino,
            resultado["status"], bool(antiga))
        if antiga and antiga != valor:
            # Antiga valida nao sai por uma nao
            # testada: a nova espera cifrada.
            ok = guardar_pendente(
                valor, pasta,
                tipo="esperando_teste:" + destino)
            if not ok:
                return _resultado(
                    False, destino, False,
                    "erro_cofre",
                    prefixo + _frase_erro_cofre(
                        rotulo, antiga),
                    True, outro, False)
            frase = ("Não consegui testar agora, "
                     "Senhor: %s sem resposta. "
                     "Mantive a antiga e guardei a "
                     "nova no cofre esperando teste. "
                     "Diz 'testa a chave' depois ou "
                     "'pula'." % rotulo)
            return _resultado(
                True, destino, True, "inconclusivo",
                prefixo + frase, True, outro, False)
        ok, _d, _p = guardar(det, pasta)
        if not ok:
            return _resultado(
                False, destino, False, "erro_cofre",
                prefixo + _frase_erro_cofre(
                    rotulo, antiga),
                bool(antiga), outro, False)
        registrar_apontador_cofre(destino,
                                  "inconclusivo")
        frase = ("Guardei no cofre, Senhor, mas não "
                 "consegui testar agora: %s sem "
                 "resposta. Diz 'testa a chave' "
                 "depois ou 'pula'." % rotulo)
        return _resultado(
            True, destino, False, "inconclusivo",
            prefixo + frase, False, outro, False)
    # ok de verdade
    ok, _d, _p = guardar(det, pasta)
    if not ok:
        return _resultado(
            False, destino, False, "erro_cofre",
            prefixo + _frase_erro_cofre(
                rotulo, antiga, testou_ok=True),
            bool(antiga), outro, False)
    registrar_apontador_cofre(destino, "ok")
    frase = ("Guardei e testei, Senhor: chave do %s "
             "testada e funcionando." % rotulo)
    frase += _voltar_ao_normal(destino, pasta)
    return _resultado(True, destino, False, "ok",
                      prefixo + frase, False, outro,
                      True)


_RE_TESTAR_CHAVE = re.compile(
    r"^(testa|testar|confere|conferir|verifica|"
    r"verificar)( a chave de novo| de novo a chave|"
    r" a chave agora| essa chave| a chave| de novo|"
    r" agora| essa| a)?"
    r"( do| da| de)?\s*(.*)$")


def pedido_testar_chave(texto):
    """'testa a chave', 'testa de novo', 'testa a
    chave do groq' -> (True, servico_ou_None) ou
    None (conversa comum nao e roubada)."""
    norm = _norm(texto).strip(" .,;:!?")
    if not norm or len(norm) > 60:
        return None
    if "chave" not in norm and not re.fullmatch(
            r"(testa|testar|confere|verifica)"
            r"( de novo| agora)?", norm):
        return None
    m = _RE_TESTAR_CHAVE.fullmatch(norm)
    if not m:
        return None
    resto = (m.group(4) or "").strip()
    if resto and resto not in ("de novo", "agora"):
        servico = _servico_no_texto(resto)
        if not servico and resto not in (
                "ha", "casa", "home assistant"):
            return None
        if resto in ("ha", "casa", "home assistant"):
            servico = "home_assistant"
        return (True, servico)
    return (True, None)


def pendente_esperando_teste(servico, pasta=None):
    info = info_pendente(pasta)
    return bool(info and info.get("tipo")
                == "esperando_teste:" + str(servico))


def descartar_pendente_esperando(servico, pasta=None):
    if pendente_esperando_teste(servico, pasta):
        return descartar_pendente(pasta)
    return False


def testar_guardada(servico, pasta=None,
                    transporte=None,
                    transporte_ha=None,
                    relatar_erro=None):
    """'testa a chave' depois (v7.7.2): testa a
    nova esperando no pendente (ok ativa e descarta
    o pendente; recusada descarta e pede outra,
    antiga mantida) ou a chave ativa do cofre."""
    servico = str(servico or "")
    rotulo = ROTULOS.get(servico, servico)
    if pendente_esperando_teste(servico, pasta):
        det = {"valor": _valor_pendente(pasta),
               "servico": servico, "nome": "",
               "tipo": "pendente", "ambiguo": False}
        resultado = guardar_e_testar(
            det, pasta=pasta, transporte=transporte,
            transporte_ha=transporte_ha,
            relatar_erro=relatar_erro)
        if resultado["resultado"] in (
                "ok", "recusada"):
            descartar_pendente(pasta)
        return resultado
    valor = _ler_valor_guardado(servico, pasta)
    if not valor:
        return _resultado(
            False, servico, False, "sem_chave",
            "Não achei chave do %s no cofre, Senhor. "
            "Cola uma aqui que testo na hora."
            % rotulo, False, False, False)
    resultado = testar_valor(
        servico, valor, pasta=pasta,
        transporte=transporte,
        transporte_ha=transporte_ha)
    estado = resultado["estado"]
    if estado == "ok":
        registrar_apontador_cofre(servico, "ok")
        return _resultado(
            True, servico, False, "ok",
            "Chave do %s testada e funcionando, "
            "Senhor." % rotulo
            + _voltar_ao_normal(servico, pasta),
            False, False, True)
    if estado == "recusada":
        _relatar_falha_teste(
            relatar_erro, servico,
            resultado["status"], True)
        return _resultado(
            False, servico, False, "recusada",
            _frase_recusada(rotulo, True,
                            resultado.get("status")),
            True, False, False)
    if estado == "sem_teste":
        return _resultado(
            True, servico, False, "sem_teste",
            "A chave do %s tá no cofre, Senhor. Não "
            "consegui testar agora." % rotulo,
            False, False, True)
    _relatar_falha_teste(
        relatar_erro, servico, resultado["status"],
        True)
    return _resultado(
        True, servico, False, "inconclusivo",
        "Não consegui testar agora, Senhor: %s sem "
        "resposta. A chave segue no cofre. Diz "
        "'testa a chave' depois ou 'pula'." % rotulo,
        True, False, False)


def associar_e_testar(alvo, pasta=None, transporte=None,
                      transporte_ha=None,
                      relatar_erro=None):
    """Pendente + resposta dele: guardar_e_testar e
    descartar o pendente quando resolveu (guardou ou
    candidata falhou mantendo a antiga)."""
    valor = _valor_pendente(pasta)
    if not valor:
        return _resultado(
            False, "", False, "sem_teste",
            "Não tinha chave pendente, Senhor.",
            False, False, False)
    alvo_n = _norm(alvo).strip()
    servico = _servico_no_texto(alvo_n)
    if alvo_n in ("ha", "casa", "home assistant",
                  "homeassistant"):
        servico = "home_assistant"
    det = {"valor": valor, "servico": servico,
           "nome": "" if servico else alvo_n[:60],
           "tipo": "pendente", "ambiguo": False}
    resultado = guardar_e_testar(
        det, pasta=pasta, transporte=transporte,
        transporte_ha=transporte_ha,
        relatar_erro=relatar_erro)
    if resultado.get("resultado") in (
            "ok", "sem_teste", "recusada"):
        descartar_pendente(pasta)
    return resultado


# ----- memoria so aponta pro cofre (v7.6.6) -------
# No da galaxia/Diario/historico registram QUE a
# chave esta guardada (servico, onde, quando testou)
# — nunca o valor, nem parcial, nem hash. Ao usar,
# le do cofre na hora (_ler_valor_guardado).
_ONDE_COFRE = {
    "groq": "cofre local (groq_config.json)",
    "gemini": "cofre local (gemini_config.json)",
    "nvidia": "cofre local (openai_compativel_config.json)",
    "openrouter": "cofre local (openai_compativel_config.json)",
    "grok": "cofre local (openai_compativel_config.json)",
    "home_assistant": "cofre local (casa_ha_token.cofre)",
    "telegram": "cofre local (telegram_token.cofre)",
    "senha_sistema": "cofre local (senha_sistema.cofre)",
}


def onde_fica_cofre(servico):
    return _ONDE_COFRE.get(
        servico, "cofre local (segredos_cofre.cofre)")


def registrar_apontador_cofre(servico, teste="",
                              quando=None):
    """No-apontador na memoria (galaxia): servico +
    onde fica + quando guardou/testou. SEM valor.
    Devolve True se registrou; falha nao quebra o
    guardar (cofre manda, memoria so aponta)."""
    servico = str(servico or "").strip()
    if not servico:
        return False
    try:
        import datetime as _dt
        import memoria as _mem
        rotulo = ROTULOS.get(servico, servico)
        quando_txt = quando or _dt.datetime.now(
        ).strftime("%d/%m/%Y %H:%M")
        teste_txt = {
            "ok": "testada ok em %s" % quando_txt,
            "falhou": "guardada em %s; teste falhou, "
                      "conferir" % quando_txt,
            "recusada": "teste recusado em %s; "
                        "pedir outra" % quando_txt,
            "inconclusivo": "guardada em %s sem "
                            "testar (sem resposta); "
                            "testar depois"
                            % quando_txt,
        }.get(teste, "guardada em %s" % quando_txt)
        nota = ("Chave do %s guardada no %s, %s. "
                "Valor nunca fica na memoria: leio do "
                "cofre na hora de usar."
                % (rotulo, onde_fica_cofre(servico),
                   teste_txt))
        dados = _mem.carregar_memoria()
        lem, _criada = _mem.obter_ou_criar_entidade(
            dados, "Chave do %s (cofre)" % rotulo,
            "fato", nota=nota, origem="cofre",
            manual=True, importancia=6)
        lem["nota"] = nota
        lem["detalhe"] = nota
        lem["cofre"] = {
            "servico": servico,
            "onde": onde_fica_cofre(servico),
            "quando": quando_txt,
            "teste": teste or "sem_teste",
        }
        try:
            _mem.adicionar_relacao(
                dados, lem["id"], "Nucleo Ultron",
                "guardada no cofre", origem="cofre",
                manual=True)
        except Exception:
            pass
        _mem.salvar_memoria(dados)
        return True
    except Exception:
        return False
