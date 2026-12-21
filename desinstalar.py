# desinstalar.py — Ultron v7.15.17
# Comando "desinstalar" (pedido do Senhor 2026-12-17):
# ele pergunta "Devo me auto destruir, Senhor?" — so o
# "sim" explicito apaga o sistema dele inteiro (pasta de
# instalacao com memoria/cofre/vozes, autostart, icone,
# comando ultron). "nao" -> "Obrigado, Senhor." e volta
# ao normal, sem apagar nada. A pergunta expira em 2 min
# e qualquer outro comando cancela. Freios: so a pasta
# dele dentro da home, nunca arquivo do sistema nem
# arquivo do Senhor fora da instalacao; symlink que
# escapa e recusado/nao seguido. Sem quarentena: a
# confirmacao e o freio (ordem explicita dele).
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata

EXPIRA_S = 120

PERGUNTA = (
    "Devo me auto destruir, Senhor? Se disser 'sim', "
    "apago meu sistema inteiro: minha pasta com "
    "memória, cofre e vozes, o início automático, o "
    "ícone e o comando ultron — e não volto. Seus "
    "outros arquivos, o painel e as câmeras da casa "
    "ficam. Diz 'sim' ou 'não'.")

OBRIGADO = "Obrigado, Senhor. Sigo aqui com o senhor — não apaguei nada."

DESPEDIDA = ("Entendido, Senhor. Foi uma honra servir "
             "o senhor. Me auto destruindo agora.")


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip()


def reconhecer(texto):
    """'desinstalar' dele mesmo -> True; resto -> False.

    Negacao/pergunta/outro alvo (voz, programa) nunca
    viram ordem. t normalizado sem acento."""
    bruto = str(texto or "").strip()
    if "?" in bruto:
        return False
    t = _norm(bruto).strip(" .!")
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip(" .!")
    if not t:
        return False
    if re.search(r"\b(nao|nunca|jamais|como|onde|"
                 r"quando|porque|por que|sera)\b", t):
        return False
    padroes = (
        r"^(por favor )?(desinstalar|desinstala|"
        r"desinstale)( (o |a )?(ultron|voce|vc))?"
        r"( agora)?( por favor)?$",
        r"^se (desinstala|desinstalar|desinstale)"
        r"( agora)?$",
        r"^(pode|manda|quero que voce|quero que vc|"
        r"vai) (se )?(desinstalar|desinstala|"
        r"desinstale)( (o |a )?(ultron|voce|vc))?"
        r"( agora)?$",
        r"^(desinstala|desinstalar) voce mesmo$",
        r"^auto ?destruir$",
        r"^se auto ?destroi$",
    )
    return any(re.match(p, t) for p in padroes)


def eh_sim(texto):
    """So o sim explicito destroi. 'pode'/'vai' nao."""
    t = _norm(texto).strip(" .!")
    return t in ("sim", "sim senhor", "sim, senhor",
                 "sim desinstala", "sim, desinstala",
                 "sim se desinstala",
                 "sim, se desinstala",
                 "sim auto destroi",
                 "sim, auto destroi")


def eh_nao(texto):
    t = _norm(texto).strip(" .!")
    return t in ("nao", "n", "cancela", "cancelar",
                 "nao senhor", "nao, senhor",
                 "nao desinstala", "deixa", "esquece")


def responder_pendencia(texto, pendente, agora=None):
    """Resposta a pergunta pendente.

    Devolve 'sim' | 'nao' | 'cancelado' | 'expirado'.
    Outro comando cancela (nunca destroi sem sim)."""
    agora = time.time() if agora is None else agora
    expira = float((pendente or {}).get("expira_em")
                   or 0)
    if expira and agora > expira:
        return "expirado"
    if eh_sim(texto):
        return "sim"
    if eh_nao(texto):
        return "nao"
    return "cancelado"


def nova_pendencia(agora=None):
    agora = time.time() if agora is None else agora
    return {"tipo": "desinstalar_ultron",
            "precisa_confirmar": True, "suave": True,
            "expira_em": agora + EXPIRA_S}


def _dentro(caminho, base):
    caminho = os.path.realpath(caminho)
    base = os.path.realpath(base)
    return caminho != base and caminho.startswith(
        base + os.sep)


def validar_pasta(pasta, home):
    """(ok, motivo): pasta dele, dentro da home, com
    entalho.py. Symlink escapando e recusado."""
    if not pasta or not home:
        return False, "sem pasta"
    if os.path.islink(pasta):
        return False, "pasta e symlink"
    real = os.path.realpath(pasta)
    if not _dentro(real, home):
        return False, "fora da home"
    if not os.path.isfile(os.path.join(
            real, "entalho.py")):
        return False, "sem entalho.py"
    return True, ""


def _entradas(home):
    return [
        os.path.join(home, ".config", "autostart",
                     "ultron.desktop"),
        os.path.join(home, ".local", "share",
                     "applications", "ultron.desktop"),
        os.path.join(home, "Desktop", "ultron.desktop"),
        os.path.join(home, "Área de Trabalho",
                     "ultron.desktop"),
        os.path.join(home, ".local", "bin", "ultron"),
    ]


def _entrada_e_dele(caminho, pasta):
    """So apaga entrada que aponta pra instalacao."""
    try:
        if os.path.islink(caminho):
            return _dentro(os.path.realpath(caminho),
                           pasta) or \
                os.path.realpath(caminho) == \
                os.path.realpath(pasta)
        with open(caminho, "r", encoding="utf-8",
                  errors="ignore") as f:
            conteudo = f.read(8192)
    except Exception:
        return False
    return (os.path.realpath(pasta) in conteudo
            or "entalho.py" in conteudo)


def apagar_tudo(pasta, home):
    """Apaga entradas + pasta inteira. Devolve dict
    com o que sumiu; fora da instalacao intocado.
    Symlink dentro da pasta: some o link, o alvo
    fora fica (rmtree nao segue)."""
    ok, motivo = validar_pasta(pasta, home)
    if not ok:
        return {"ok": False, "motivo": motivo,
                "apagados": []}
    apagados = []
    for entrada in _entradas(home):
        try:
            if os.path.lexists(entrada) and \
                    _entrada_e_dele(entrada, pasta):
                os.remove(entrada)
                apagados.append(entrada)
        except Exception:
            pass
    shutil.rmtree(pasta)
    apagados.append(pasta)
    try:
        with open(os.path.join(
                home, "ultron-desinstalado.txt"),
                "w", encoding="utf-8") as f:
            f.write("Ultron desinstalado a pedido do "
                    "Senhor em %s.\n" % time.strftime(
                        "%Y-%m-%d %H:%M:%S"))
    except Exception:
        pass
    return {"ok": True, "motivo": "",
            "apagados": apagados}


_DELETOR = r'''
import os, shutil, sys, time
pasta, home, pid = sys.argv[1], sys.argv[2], int(sys.argv[3])
for _ in range(300):
    try:
        os.kill(pid, 0)
    except Exception:
        break
    time.sleep(0.1)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# copia minima inline (o modulo some junto com a pasta)
def dentro(c, b):
    c, b = os.path.realpath(c), os.path.realpath(b)
    return c != b and c.startswith(b + os.sep)
if dentro(pasta, home) and not os.path.islink(pasta):
    for entrada in [
            os.path.join(home, ".config", "autostart", "ultron.desktop"),
            os.path.join(home, ".local", "share", "applications", "ultron.desktop"),
            os.path.join(home, "Desktop", "ultron.desktop"),
            os.path.join(home, "Área de Trabalho", "ultron.desktop"),
            os.path.join(home, ".local", "bin", "ultron")]:
        try:
            if os.path.lexists(entrada):
                if os.path.islink(entrada):
                    dele = dentro(os.path.realpath(entrada), pasta)
                else:
                    with open(entrada, encoding="utf-8", errors="ignore") as f:
                        dele = os.path.realpath(pasta) in f.read(8192) or "entalho.py" in open(entrada, encoding="utf-8", errors="ignore").read(8192)
                if dele:
                    os.remove(entrada)
        except Exception:
            pass
    shutil.rmtree(pasta, ignore_errors=True)
    try:
        with open(os.path.join(home, "ultron-desinstalado.txt"), "w", encoding="utf-8") as f:
            f.write("Ultron desinstalado a pedido do Senhor em %s.\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
    except Exception:
        pass
try:
    os.remove(os.path.abspath(__file__))
except Exception:
    pass
'''


def agendar_autodestruicao(pasta=None, home=None,
                           pid=None):
    """Deletor destacado fora da pasta: espera o
    processo sair e apaga tudo. Devolve (ok, texto)."""
    pasta = pasta or os.path.dirname(
        os.path.abspath(__file__))
    home = home or os.path.expanduser("~")
    ok, motivo = validar_pasta(pasta, home)
    if not ok:
        return False, motivo
    fd, caminho = tempfile.mkstemp(
        prefix="ultron-desinstalar-", suffix=".py")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(_DELETOR)
    subprocess.Popen(
        [sys.executable, caminho, pasta, home,
         str(pid or os.getpid())],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,
        start_new_session=True)
    return True, ""
