# monitor_pc.py — DUKA v7.36.28
# Ordem do Senhor: "desliga o monitor" / "apaga a
# tela" — SO a tela do PC (DPMS via xset), o
# computador e os olhos seguem vivos; mexer o mouse
# ou apertar tecla religa. Nunca desliga/reinicia o
# computador, nunca sudo, sem shell.
import os
import re
import shutil
import subprocess
import unicodedata


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(duka|ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|viu)$", "", t)
    return t


def reconhecer(texto):
    """Comando fechado do monitor do PC ou None.
    Celular/TV/filme nao sao roubados; negacao nao
    executa."""
    t = _norm(texto)
    if not t or len(t) > 60:
        return None
    if re.search(r"\b(celular|tv|televisao|filme|"
                 r"cinema|serie|youtube|jogo)\b", t):
        return None
    if re.search(r"\bnao\b", t):
        return None
    tela = r"(?:o |a |meu |minha )?(?:monitor|tela)"
    if re.match(r"^(?:desliga|desligar|apaga|apagar|"
                r"escurece) " + tela + r"(?: do pc|"
                r" do computador)?$", t):
        return {"tipo": "monitor_desligar"}
    if re.match(r"^(?:liga|ligar|acende|acender|"
                r"religa|religar) " + tela +
                r"(?: do pc| do computador)?$", t):
        return {"tipo": "monitor_ligar"}
    return None


def _rodar_real(argv, timeout=5):
    if not argv or argv[0] == "sudo":
        return False
    if not shutil.which(argv[0]):
        return False
    env = dict(os.environ)
    env.setdefault("DISPLAY", ":0")
    try:
        proc = subprocess.run(
            argv, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=timeout, env=env)
        return proc.returncode == 0
    except Exception:
        return False


def executar(pedido, rodar=None):
    """(ok, texto). DPMS: +dpms garante o recurso,
    force off apaga so a tela; force on religa."""
    rodar = rodar or _rodar_real
    tipo = (pedido or {}).get("tipo")
    if tipo == "monitor_desligar":
        ok = bool(rodar(["xset", "+dpms"])) and \
            bool(rodar(["xset", "dpms", "force", "off"]))
        if ok:
            return True, (
                "Monitor apagado, Senhor — só a tela "
                "do PC. Eu e os olhos seguimos vivos; "
                "mexe o mouse ou aperta uma tecla "
                "que ela religa.")
        return False, (
            "Tentei apagar só o monitor, Senhor, mas "
            "o xset não respondeu — não fingi. O "
            "computador segue ligado do mesmo jeito.")
    if tipo == "monitor_ligar":
        ok = bool(rodar(["xset", "dpms", "force", "on"]))
        if ok:
            return True, "Monitor aceso, Senhor."
        return False, (
            "Tentei acender o monitor, Senhor, mas "
            "o xset não respondeu — mexe o mouse "
            "que a tela volta.")
    return False, "Comando de monitor desconhecido, Senhor."
