# instalacao_completa.py — Ultron v7.10.5 (base v7.10.4)
# v7.10.4 (bug real): 'lista completa de tudo que
# ta instalado na tv' virava instalar-completo do
# PC (completa+tudo casavam). Frase com tv/apps/
# lista/instalado(s) NUNCA e instalacao do PC: e
# a lista da TV (tv_apps, prioridade absoluta).
# Estagio 2 da instalacao em dois estagios (pedido do
# Senhor): o instalador (terminal Linux / dois cliques
# no .bat do Windows) instala so o LEVE — Python +
# PyQt5, o minimo pra abrir a Inicio — e abre. O resto
# (camera/rosto, voz Piper, audio, Google, cofre...)
# entra por aqui, pelo botao "Instalar completo" da
# Inicio ou pelo comando local "instalar completo",
# com um sim so mostrando o que vai baixar e o tamanho
# estimado, progresso honesto e falha confessada.
#
# Regras:
# - Detecta o que ja existe ANTES de baixar (modulo,
#   binario, Piper/voz ja no PC): so baixa o que falta.
# - Fontes oficiais: apt (Linux, sudo so com o sim e
#   avisando antes), pip no venv do Ultron, Piper/voz
#   pelo caminho oficial que ja existia (voz_piper).
# - Sem Qt aqui: roda em thread no entalho, tela e
#   olhos nao travam. Progresso por etapa (porcentagem
#   das etapas que faltam, rotulada como etapa — nao
#   finjo byte a byte do apt/pip).
# - Falha numa etapa nao esconde as outras: no fim diz
#   o que entrou, o que faltou e que da pra tentar de
#   novo (o que ja entrou nao baixa de novo).
# - Diario so metadado (quem chama registra).
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import unicodedata

PASTA = os.path.dirname(os.path.abspath(__file__))


def sistema_atual():
    return "windows" if os.name == "nt" else "linux"


# Catalogo do completo. mb = estimativa honesta do
# download (rotulada "estimativa" na tela/comando).
# deteccao: modulos que precisam existir e/ou binarios.
_CATALOGO = (
    # --- Linux (apt oficial) ---
    {"id": "camera_linux", "sistema": "linux",
     "rotulo": "Câmera e rosto (OpenCV)",
     "tipo": "apt", "pacotes": ("python3-opencv",),
     "modulos": ("cv2",), "binarios": (), "mb": 120},
    {"id": "base_linux", "sistema": "linux",
     "rotulo": "Números, imagem e PC (numpy/Pillow/psutil)",
     "tipo": "apt",
     "pacotes": ("python3-numpy", "python3-pil",
                 "python3-psutil"),
     "modulos": ("numpy", "PIL", "psutil"),
     "binarios": (), "mb": 30},
    {"id": "cofre_linux", "sistema": "linux",
     "rotulo": "Cofre do sistema (secretstorage)",
     "tipo": "apt", "pacotes": ("python3-secretstorage",),
     "modulos": ("secretstorage",), "binarios": (),
     "mb": 2},
    {"id": "audio_linux", "sistema": "linux",
     "rotulo": "Áudio e vídeo (ffmpeg/pulseaudio/alsa)",
     "tipo": "apt",
     "pacotes": ("ffmpeg", "pulseaudio-utils",
                 "alsa-utils"),
     "modulos": (), "binarios": ("ffmpeg",), "mb": 80},
    {"id": "avisos_linux", "sistema": "linux",
     "rotulo": "Avisos e abrir links (libnotify/xdg)",
     "tipo": "apt",
     "pacotes": ("libnotify-bin", "xdg-utils"),
     "modulos": (), "binarios": ("notify-send",),
     "mb": 2},
    # --- Windows (pip oficial no venv) ---
    {"id": "camera_windows", "sistema": "windows",
     "rotulo": "Câmera e rosto (OpenCV)",
     "tipo": "pip",
     "pacotes": ("opencv-contrib-python-headless",),
     "modulos": ("cv2",), "binarios": (), "mb": 90},
    {"id": "base_windows", "sistema": "windows",
     "rotulo": "Números, imagem e PC (numpy/Pillow/psutil)",
     "tipo": "pip",
     "pacotes": ("numpy", "Pillow", "psutil"),
     "modulos": ("numpy", "PIL", "psutil"),
     "binarios": (), "mb": 25},
    # --- Os dois (pip oficial no venv) ---
    {"id": "google", "sistema": "ambos",
     "rotulo": "Google (Gmail/Drive/Calendar)",
     "tipo": "pip",
     "pacotes": ("google-api-python-client",
                 "google-auth-oauthlib"),
     "modulos": ("googleapiclient", "google_auth_oauthlib"),
     "binarios": (), "mb": 15},
    {"id": "voz_nuvem", "sistema": "ambos",
     "rotulo": "Voz da nuvem (edge-tts)",
     "tipo": "pip", "pacotes": ("edge-tts",),
     "modulos": ("edge_tts",), "binarios": (), "mb": 5},
    {"id": "piper", "sistema": "ambos",
     "rotulo": "Voz local Piper + voz pt-BR",
     "tipo": "piper", "pacotes": (),
     "modulos": (), "binarios": (), "mb": 90},
)


def catalogo(sistema=None):
    sistema = sistema or sistema_atual()
    return [dict(item) for item in _CATALOGO
            if item["sistema"] in (sistema, "ambos")]


def _modulo_existe(nome, achar=None):
    achar = achar or importlib.util.find_spec
    try:
        return achar(nome) is not None
    except Exception:
        return False


def _piper_pronto(pasta=None):
    try:
        import voz_piper as _vp
        pasta_voz = None
        if pasta:
            pasta_voz = os.path.join(pasta, "voz")
        return bool(_vp.estado(pasta_voz).get("pronto"))
    except Exception:
        return False


def detectar(sistema=None, pasta=None, achar=None,
             which=None, piper_pronto=None):
    """Estado real do completo, sem baixar nada.

    Devolve {"sistema", "itens": [{... "presente"}],
    "faltam": [...], "completo": bool, "mb_falta": int}
    """
    sistema = sistema or sistema_atual()
    which = which or shutil.which
    itens = []
    for item in catalogo(sistema):
        if item["tipo"] == "piper":
            pronto = (piper_pronto(pasta)
                      if piper_pronto is not None
                      else _piper_pronto(pasta))
            presente = bool(pronto)
        else:
            presente = all(
                _modulo_existe(m, achar)
                for m in item["modulos"]) and all(
                    which(b) for b in item["binarios"])
        itens.append(dict(item, presente=presente))
    faltam = [i for i in itens if not i["presente"]]
    return {
        "sistema": sistema,
        "itens": itens,
        "faltam": faltam,
        "completo": not faltam,
        "mb_falta": sum(i["mb"] for i in faltam),
    }


def texto_estado(estado):
    if estado["completo"]:
        return "Instalação completa, Senhor."
    faltam = ", ".join(i["rotulo"]
                       for i in estado["faltam"])
    return ("Instalação leve, Senhor. Falta o "
            "completo: %s (~%d MB estimados)."
            % (faltam, estado["mb_falta"]))


def texto_plano(estado):
    """O que o sim aprova: lista + tamanho + fonte."""
    if estado["completo"]:
        return ("Já está completo, Senhor — conferi "
                "item por item e não falta nada. "
                "Nada pra baixar.")
    linhas = ["Instalar o completo, Senhor? "
              "Só o que falta:"]
    for item in estado["faltam"]:
        fonte = {"apt": "apt oficial (pede sua senha "
                        "de administrador uma vez)",
                 "pip": "pip oficial no meu venv",
                 "piper": "fonte oficial do Piper/voz"}
        linhas.append("- %s (~%d MB, %s)"
                      % (item["rotulo"], item["mb"],
                         fonte[item["tipo"]]))
    linhas.append(
        "Total estimado: ~%d MB. O que já existe no "
        "PC eu aproveito e não baixo de novo. Diz "
        "'sim' pra eu instalar, ou 'não' pra ficar "
        "no leve." % estado["mb_falta"])
    return "\n".join(linhas)


def python_do_venv(pasta=None, sistema=None):
    pasta = pasta or PASTA
    sistema = sistema or sistema_atual()
    if sistema == "windows":
        candidato = os.path.join(
            pasta, "venv", "Scripts", "python.exe")
    else:
        candidato = os.path.join(
            pasta, "venv", "bin", "python")
    if os.path.isfile(candidato):
        return candidato
    return sys.executable or "python3"


def _rodar(comando, executor=None):
    """(ok, detalhe curto). Executor injetavel pros
    testes (fake); o de verdade e subprocess."""
    if executor is not None:
        return executor(list(comando))
    try:
        proc = subprocess.run(
            list(comando), stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True,
            errors="replace", timeout=1800)
    except Exception as exc:
        return False, type(exc).__name__
    if proc.returncode == 0:
        return True, ""
    linhas = [l.strip() for l in
              (proc.stdout or "").splitlines()
              if l.strip()]
    return False, (linhas[-1][:160] if linhas
                   else "código %s" % proc.returncode)


def _instalar_item(item, pasta, sistema, executor,
                   progresso_piper=None):
    """Uma etapa. (ok, detalhe)."""
    if item["tipo"] == "apt":
        apt = shutil.which("apt-get") or "apt-get"
        pacotes = [p for p in item["pacotes"]
                   if re.fullmatch(r"[a-z0-9][a-z0-9+.-]*",
                                   p)]
        if len(pacotes) != len(item["pacotes"]):
            return False, "pacote fora do catalogo"
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            prefixo = []
            return _rodar(
                [apt, "install", "-y"] + pacotes,
                executor)
        pkexec = shutil.which("pkexec")
        if pkexec:
            # Da janela do Ultron nao ha terminal pro
            # sudo: pkexec abre a janela grafica do
            # sistema, UM pedido de senha por etapa
            # (update + install juntos). Pacotes sao
            # so do catalogo fixo, conferidos acima.
            return _rodar(
                [pkexec, "bash", "-c",
                 "%s update && %s install -y %s"
                 % (apt, apt, " ".join(pacotes))],
                executor)
        # Sem pkexec (terminal): sudo normal.
        return _rodar(
            ["sudo", apt, "install", "-y"] + pacotes,
            executor)
    if item["tipo"] == "pip":
        py = python_do_venv(pasta, sistema)
        return _rodar(
            [py, "-m", "pip", "install"]
            + list(item["pacotes"]), executor)
    if item["tipo"] == "piper":
        if sistema == "windows":
            # Tar do Piper e so Linux; no Windows o
            # caminho oficial e o pacote pip piper-tts
            # (python -m piper, que a descoberta ja
            # reconhece) + a voz pelo catalogo oficial.
            try:
                import voz_piper as _vp
                est = _vp.estado(
                    os.path.join(pasta, "voz"))
            except Exception:
                est = {"falta": ["piper", "voz"]}
            if "piper" in (est.get("falta") or []):
                py = python_do_venv(pasta, sistema)
                ok, detalhe = _rodar(
                    [py, "-m", "pip", "install",
                     "piper-tts"], executor)
                if not ok:
                    return False, detalhe
            if "voz" in (est.get("falta") or []):
                try:
                    import voz_piper as _vp
                    ok, msg = _vp.baixar_modelo(
                        _vp.NOME_VOZ,
                        pasta_voz=os.path.join(
                            pasta, "voz"),
                        progresso=progresso_piper)
                    return bool(ok), ("" if ok
                                      else msg[:160])
                except Exception as exc:
                    return False, type(exc).__name__
            return True, ""
        try:
            import voz_piper as _vp
            ok, msg = _vp.baixar_e_instalar(
                pasta_voz=os.path.join(pasta, "voz"),
                progresso=progresso_piper)
            return bool(ok), ("" if ok else msg[:160])
        except Exception as exc:
            return False, type(exc).__name__
    return False, "tipo desconhecido"


def instalar(progresso=None, sistema=None, pasta=None,
             executor=None, detectar_fn=None):
    """Instala so o que falta, etapa por etapa.

    progresso(pct, rotulo) a cada etapa (pct das
    etapas). Devolve dict honesto: ok (tudo entrou),
    entraram, faltaram [(rotulo, detalhe)], texto.
    """
    sistema = sistema or sistema_atual()
    pasta = pasta or PASTA
    detectar_fn = detectar_fn or detectar
    estado = detectar_fn(sistema=sistema, pasta=pasta)
    faltam = estado["faltam"]
    if not faltam:
        return {"ok": True, "entraram": [],
                "faltaram": [],
                "texto": texto_estado(estado)}
    entraram, faltaram = [], []
    total = len(faltam)
    for indice, item in enumerate(faltam):
        if progresso:
            progresso(int(indice * 100 / total),
                      "Instalando %s (%d de %d)…"
                      % (item["rotulo"], indice + 1,
                         total))

        def _prog_piper(pct, rotulo="", _i=indice):
            if progresso:
                base = _i * 100 / total
                progresso(int(base + pct / total),
                          rotulo or item["rotulo"])

        ok, detalhe = _instalar_item(
            item, pasta, sistema, executor,
            progresso_piper=_prog_piper)
        if ok:
            entraram.append(item["rotulo"])
        else:
            faltaram.append((item["rotulo"], detalhe))
    if progresso:
        progresso(100, "Conferindo o que entrou…")
    # Confere de verdade: etapa que "passou" mas o
    # item continua faltando nao vira sucesso fingido.
    depois = detectar_fn(sistema=sistema, pasta=pasta)
    ainda = {i["id"]: i["rotulo"]
             for i in depois["faltam"]}
    for item in faltam:
        if item["id"] in ainda and item["rotulo"] \
                in entraram:
            entraram.remove(item["rotulo"])
            faltaram.append((item["rotulo"],
                             "instalei, mas conferindo "
                             "ainda falta"))
    if not faltaram:
        texto = ("Pronto, Senhor: instalação completa "
                 "(%s). Reinicia o Ultron pra tudo "
                 "acordar junto." % ", ".join(entraram)
                 if entraram else texto_estado(depois))
    else:
        texto = ("Instalei o que deu, Senhor. "
                 "Entrou: %s. Faltou: %s. "
                 "Confere a internet e clica em "
                 "'Instalar completo' de novo — o que "
                 "já entrou não baixa outra vez."
                 % (", ".join(entraram) or "nada",
                    "; ".join("%s (%s)" % f
                              for f in faltaram)))
    return {"ok": not faltaram, "entraram": entraram,
            "faltaram": faltaram, "texto": texto}


# --------------------------------------------- comando local --
def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c))


def reconhecer(texto):
    """'instalar completo' e variacoes, sem roubar
    conversa nem o instalador de outro PC.

    {"como": bool, "negacao": bool} ou None."""
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^ultron ", "", t)
    if not t:
        return None
    # v7.10.4: lista/apps/instalado da TV nunca e
    # o completo DESTE PC, mesmo com completa/tudo.
    if re.search(r"\b(tv|tivi|televisao|televisor|"
                 r"philips|quarto|sala|roku|apps?|"
                 r"aplicativos?|lista|listar|"
                 r"instalado|instalados|instalada|"
                 r"instaladas)\b", t):
        return None
    # Outro PC/Windows/Linux = instalador portatil,
    # nao este (esse e o completo DESTE PC).
    if re.search(r"\b(outro|outra|novo|segundo)\s+"
                 r"(pc|computador|notebook)\b", t):
        return None
    if re.search(r"\b(windows|linux|mint|ubuntu|"
                 r"debian)\b", t) and not re.search(
                     r"\b(completo|completa|tudo)\b", t):
        return None
    acao = re.search(
        r"\b(instala|instalar|instale|instalo|baixa|"
        r"baixar|completa|completar|termina|terminar)\b",
        t)
    completo = re.search(
        r"\b(completo|completa|tudo|restante|resto)\b",
        t)
    if not (acao and completo):
        return None
    # Conversa comum: "instalei tudo ontem" (passado)
    # e "o completo ta caro" nao sao ordem.
    if re.search(r"\b(instalei|baixei|completei|"
                 r"terminei)\b", t):
        return None
    como = bool(re.match(
        r"^(como|de que jeito|qual o jeito)\b", t))
    negacao = bool(re.search(
        r"\b(nao|nunca|nem)\s+(instala|instalar|baixa|"
        r"baixar|completa|completar)\b", t))
    return {"como": como, "negacao": negacao}


def executar(pedido, sistema=None, pasta=None,
             detectar_fn=None):
    """(texto, acao) pro roteador local. Com o que
    falta: plano + precisa_confirmar (um sim so)."""
    if pedido.get("negacao"):
        return ("Beleza, Senhor, não instalo o "
                "completo. Fico no leve, sem mexer "
                "em nada."), None
    detectar_fn = detectar_fn or detectar
    estado = detectar_fn(sistema=sistema, pasta=pasta)
    if pedido.get("como"):
        return ("É o estágio 2, Senhor: o instalador "
                "pôs só o leve (Python + PyQt5) e "
                "abriu a Início. O completo entra pelo "
                "botão 'Instalar completo' na Início "
                "ou dizendo 'instalar completo' — eu "
                "mostro o que falta e o tamanho, o "
                "senhor diz um 'sim' só e eu instalo "
                "de fonte oficial, com progresso. "
                + texto_estado(estado)), None
    if estado["completo"]:
        return texto_estado(estado), None
    return texto_plano(estado), {
        "tipo": "instalar_completo",
        "precisa_confirmar": True, "suave": True}
