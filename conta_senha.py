# conta_senha.py — Ultron v7.12.3
# Fluxo do Senhor: se o acesso a uma conta
# (Gmail etc.) falhar porque a senha mudou, o
# Ultron avisa "acho que voce mudou a senha,
# nao tenho mais acesso" e pede e-mail + senha
# NOVOS juntos, SO no PC local (campo
# mascarado), testa, guarda no cofre. Nunca
# pelo Telegram, nunca em print/log/Diario.
# Generico pra qualquer conta/servico.
# v7.12.3: pergunta se tem autenticacao em
# dois fatores; se sim, pergunta qual e (app/
# SMS/chave/senha de app) e o codigo so e
# digitado no PC local no momento do uso --
# nunca guardado, logado, impresso ou
# mandado pelo Telegram. Se nao tem, o Senhor
# fala "nao" e o fluxo segue normal.
import re
import unicodedata

_MARCAS_AUTH = (
    "authentication failed", "invalid credentials",
    "invalid login", "login failed",
    "login recusado", "recusou o login",
    "senha incorreta", "senha invalida",
    "wrong password", "bad credentials",
    "unauthorized", "nao autorizado",
    "auth failed", "535", "401", "403",
    "application-specific password required",
    "invalid_grant", "token expirado",
    "token expired", "session expired",
)


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c)
                   ).lower()


def eh_falha_autenticacao(erro):
    """True se o erro tem cara de senha mudada/
    credencial recusada (nao rede caida)."""
    t = _sem_acento(erro)
    if any(m in ("timeout", "timed out",
                 "connection refused",
                 "name or service not known",
                 "temporary failure")
           for m in [t]) or "timed out" in t \
            or "connection refused" in t:
        return False
    return any(marca in t for marca in _MARCAS_AUTH)


def texto_aviso(servico, onde="Configurações"):
    servico = str(servico or "conta").strip()
    return (
        "Senhor, acho que você mudou a senha do "
        "%s — não tenho mais acesso. Me passa o "
        "e-mail e a senha novos juntos, só aqui "
        "no PC, no campo mascarado de %s. E me "
        "diz: tem autenticação em dois fatores? "
        "Se tiver, qual é — app, SMS, chave ou "
        "senha de app? Se não tiver, é só falar "
        "não. Nunca pelo Telegram: eu testo na "
        "hora e guardo no cofre, sem mostrar pra "
        "ninguém."
        % (servico, onde))


# --- dois fatores (v7.12.3) -------------------
TIPOS_DOIS_FATORES = ("app", "sms", "chave",
                      "senha_app")

_ROTULOS_DOIS_FATORES = {
    "app": "app autenticador",
    "sms": "SMS",
    "chave": "chave de segurança",
    "senha_app": "senha de app",
}


def pergunta_dois_fatores(servico):
    servico = str(servico or "conta").strip()
    return (
        "Senhor, o %s tem autenticação em dois "
        "fatores? Se tiver, qual é — app, SMS, "
        "chave ou senha de app? Se não tiver, é "
        "só falar não que eu sigo." % servico)


def interpretar_dois_fatores(resposta):
    """Resposta do Senhor -> dict ou None se nao
    entendeu (pergunta de novo, sem chutar).
    {"tem": False} ou {"tem": True, "tipo": X}.
    Nunca carrega codigo nenhum."""
    t = " " + _sem_acento(resposta).strip() + " "
    if not t.strip():
        return None
    if re.search(r"\b(senha de app|senha do app|"
                 r"app password)\b", t):
        return {"tem": True, "tipo": "senha_app"}
    if re.search(r"\b(chave|yubikey|token fisico|"
                 r"security key)\b", t):
        return {"tem": True, "tipo": "chave"}
    if re.search(r"\b(sms|mensagem de texto|"
                 r"torpedo)\b", t):
        return {"tem": True, "tipo": "sms"}
    if re.search(r"\b(app|autenticador|"
                 r"authenticator|google "
                 r"authenticator|authy)\b", t):
        return {"tem": True, "tipo": "app"}
    if re.search(r"^\s*(nao|n|nao tem|nao tenho|"
                 r"sem|nenhum|nenhuma)\b", t):
        return {"tem": False}
    if re.search(r"\b(sim|tem|tenho)\b", t):
        # Tem, mas nao disse qual: pergunta qual.
        return {"tem": True, "tipo": None}
    return None


def texto_pede_codigo(tipo):
    rotulo = _ROTULOS_DOIS_FATORES.get(
        tipo, "dois fatores")
    if tipo == "senha_app":
        return (
            "Beleza, Senhor: senha de app entra no "
            "campo de senha, mascarada, e fica no "
            "cofre. Código de uso único eu nunca "
            "guardo.")
    if tipo == "chave":
        return (
            "Beleza, Senhor: com chave de "
            "segurança, quem confirma é você "
            "tocando nela na hora do login — eu "
            "nunca guardo código nenhum.")
    return (
        "Beleza, Senhor: quando o %s pedir, "
        "digita o código só aqui no PC, no campo "
        "mascarado, no momento do uso. Eu uso na "
        "hora e apago — nunca guardo, nunca vai "
        "pra log, print ou Telegram." % rotulo)


def registrar_nova(servico, email, senha,
                   testar=None, guardar=None,
                   dois_fatores=None, codigo=None):
    """E-mail+senha juntos, digitados no PC.
    Testa ANTES de guardar; so guarda no cofre
    se o teste passar. Devolve (ok, texto) sem
    nunca conter e-mail/senha/codigo no texto.
    dois_fatores: dict de interpretar_dois_
    fatores ({"tem": False} segue normal; sim
    sem tipo pede qual). codigo: so do momento
    do uso, digitado no PC local, passado ao
    teste e descartado -- nunca guardado."""
    servico = str(servico or "conta").strip()
    email = str(email or "").strip()
    senha = str(senha or "")
    if not email or "@" not in email:
        return False, (
            "Preciso do e-mail e da senha juntos, "
            "Senhor — o e-mail faltou ou veio "
            "incompleto. Nada foi guardado.")
    if not senha.strip():
        return False, (
            "Preciso do e-mail e da senha juntos, "
            "Senhor — a senha veio vazia. Nada "
            "foi guardado.")
    # Dois fatores: nao = segue; sim sem tipo =
    # pergunta qual antes de testar/guardar.
    if isinstance(dois_fatores, dict) \
            and dois_fatores.get("tem") \
            and not dois_fatores.get("tipo"):
        return False, (
            "Senhor, tem dois fatores mas não me "
            "disse qual é — app, SMS, chave ou "
            "senha de app? Nada foi guardado "
            "ainda.")
    if testar is not None:
        try:
            if codigo:
                try:
                    ok_teste, _detalhe = testar(
                        email, senha, codigo)
                except TypeError:
                    ok_teste, _detalhe = testar(
                        email, senha)
            else:
                ok_teste, _detalhe = testar(
                    email, senha)
        except Exception:
            ok_teste = False
        finally:
            codigo = None  # uso unico: descarta
        if not ok_teste:
            return False, (
                "Testei e o %s recusou, Senhor — "
                "não guardei nada. Confere o "
                "e-mail e a senha (de app, se for "
                "o caso) e digita de novo aqui no "
                "PC." % servico)
    if guardar is not None:
        try:
            ok_guardar = bool(guardar(email, senha))
        except Exception:
            ok_guardar = False
        if not ok_guardar:
            return False, (
                "O teste passou, Senhor, mas não "
                "consegui guardar no cofre — nada "
                "ficou salvo. Tenta de novo aqui "
                "no PC.")
    extra = ""
    if isinstance(dois_fatores, dict):
        if dois_fatores.get("tem"):
            extra = (
                " Dois fatores por %s anotado; "
                "código eu nunca guardo."
                % _ROTULOS_DOIS_FATORES.get(
                    dois_fatores.get("tipo"),
                    "dois fatores"))
        else:
            extra = " Sem dois fatores, anotado."
    return True, (
        "Pronto, Senhor: testei o %s, funcionou "
        "e guardei e-mail e senha no cofre, "
        "mascarados.%s Nunca pelo Telegram, "
        "print ou log." % (servico, extra))


def reconhecer(texto):
    t = " " + _sem_acento(texto).strip() + " "
    if not t.strip():
        return None
    m = re.search(
        r"\b(mudei|troquei|atualiza|atualizar|"
        r"nova)\b.{0,24}\bsenha\b.{0,24}\b("
        r"gmail|google|e-?mail|conta|agenda|"
        r"home assistant|telegram)\b", t) or \
        re.search(
            r"\bsenha\b.{0,16}\b(gmail|google|"
            r"conta)\b.{0,16}\b(mudou|nova|"
            r"atualiza)\b", t)
    if m:
        bruto = m.group(2) if m.lastindex >= 2 \
            else "conta"
        servico = {"gmail": "Gmail",
                   "google": "Google",
                   "email": "e-mail",
                   "e-mail": "e-mail",
                   "agenda": "Agenda",
                   "home assistant":
                       "Home Assistant",
                   "telegram": "Telegram"}.get(
                       bruto, "conta")
        return {"tipo": "conta_senha_nova",
                "servico": servico}
    return None
