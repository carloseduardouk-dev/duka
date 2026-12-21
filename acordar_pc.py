# acordar_pc.py — Ultron v7.3.2
# Acordar com o PC de verdade (defeito: PC reiniciou e o
# Ultron nao acordou sozinho, mesmo com o autostart
# existindo no PC do Carlos).
#
# Diagnostico no codigo da v7.3.1:
# 1) NADA garantia/validava ~/.config/autostart/
#    ultron.desktop — o instalar-lancador.sh nem criava
#    essa entrada (so menu + Area de Trabalho). A que
#    existia foi feita na mao, sem atraso.
# 2) No boot, o Cinnamon dispara o autostart cedo. O
#    entalho vira o vigia (sem Qt, ok) e o vigia lancava
#    a janela NA HORA. Se a sessao grafica ainda nao
#    estava pronta (DISPLAY/XAUTHORITY/socket do X), o
#    QApplication abortava antes da pilula nascer.
# 3) O vigia tratava isso como queda comum: 5 tentativas
#    com esperas 2/5/15/30/60 s (~2 min no total) e
#    DESISTIA pra sempre ate abertura manual. Num A10
#    ligando, a sessao pode demorar mais que isso.
# 4) O erro da janela nao ia pra log nenhum (stderr
#    herdado; no autostart some) — nao havia onde olhar.
#
# Correcao (leve, so biblioteca padrao, sem Qt):
# - garantir_autostart(): valida a entrada dele a cada
#   abertura e repara se faltar/estiver errada, relendo
#   pra conferir o efeito. So mexe no arquivo dele
#   (ultron.desktop no autostart), nunca apaga nada do
#   sistema. Se ele desligar de proposito (botao/chat),
#   a preferencia fica gravada e nada recria sozinho.
# - A entrada leva X-GNOME-Autostart-Delay=8 (o
#   cinnamon-session respeita) E a janela espera ativa
#   pela sessao grafica antes de importar o PyQt
#   (esperar_sessao_grafica, ate 90 s no autostart).
#   Defesa dupla: o delay sozinho e chute de relogio;
#   a espera ativa confere o socket de verdade e so
#   segue quando a tela existe — mais confiavel no
#   Mint/Cinnamon, e a pilula aparece assim que der.
# - Log de abertura persistente e legivel
#   (ultron-abertura.log): quando abriu, origem
#   (autostart/manual/atualizacao/vigia), erro em
#   portugues simples se falhar cedo. Sem segredo.
# - Comando de chat deterministico (antes do cerebro):
#   "voce acorda sozinho quando o PC liga?" responde do
#   estado REAL relido do disco; "liga/desliga o acordar
#   com o pc" grava de verdade e confere relendo.
import json
import os
import re
import time
import unicodedata
from datetime import datetime

ARQ_PREFERENCIA = "acordar_pc.json"
ARQ_LOG_ABERTURA = "ultron-abertura.log"
ARQ_DIARIO = "diario_ultron.json"
NOME_DESKTOP = "duka.desktop"
NOME_DESKTOP_LEGADO = "ultron.desktop"
ATRASO_AUTOSTART_S = 8
ESPERA_SESSAO_AUTOSTART_S = 90
_LOG_MAX_BYTES = 128 * 1024
_MAX_ENTRADAS_DIARIO = 400


def pasta_ultron():
    return os.path.dirname(os.path.abspath(__file__))


def pasta_autostart(home=None, env=None):
    env = os.environ if env is None else env
    base = env.get("XDG_CONFIG_HOME") or ""
    if base and os.path.isabs(base):
        return os.path.join(base, "autostart")
    home = home or env.get("HOME") or os.path.expanduser("~")
    return os.path.join(home, ".config", "autostart")


def caminho_desktop(home=None, env=None):
    return os.path.join(pasta_autostart(home, env),
                        NOME_DESKTOP)


def _python_sistema():
    # O .desktop dele usa /usr/bin/python3; manter esse
    # caminho quando existe (nao depender do PATH da
    # sessao recem-nascida).
    if os.path.isfile("/usr/bin/python3"):
        return "/usr/bin/python3"
    import sys
    return sys.executable or "python3"


def _icone_tema(pasta):
    try:
        import tema_cor as _tema
        caminho = _tema.caminho_icone(
            _tema.cor_escolhida(), pasta)
        if os.path.isfile(caminho):
            return caminho
    except Exception:
        pass
    return os.path.join(pasta, "icone-ultron.png")


def conteudo_desktop(pasta=None, python=None):
    pasta = os.path.abspath(pasta or pasta_ultron())
    python = python or _python_sistema()
    linhas = [
        "[Desktop Entry]",
        "Version=1.0",
        "Type=Application",
        "Name=DUKA",
        "GenericName=Assistente Pessoal Inteligente",
        "Comment=Acorda com o PC e mora no topo da tela",
        "Exec=%s %s --autostart" % (
            python, os.path.join(pasta, "entalho.py")),
        "Path=%s" % pasta,
        # v7.3.4: robozinho na cor escolhida, se a
        # variante ja foi gerada; senao o verde original.
        "Icon=%s" % _icone_tema(pasta),
        "Terminal=false",
        "Categories=Utility;Office;",
        "Keywords=assistente;ia;duka;jarvis;ultron;",
        "StartupNotify=false",
        "X-GNOME-Autostart-enabled=true",
        "X-GNOME-Autostart-Delay=%d" % ATRASO_AUTOSTART_S,
        "",
    ]
    return "\n".join(linhas)


def _ler_desktop(caminho):
    dados = {}
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            for linha in f:
                linha = linha.strip()
                if not linha or linha.startswith(("#", "[")):
                    continue
                if "=" in linha:
                    chave, valor = linha.split("=", 1)
                    dados[chave.strip()] = valor.strip()
    except Exception:
        return None
    return dados


def estado_autostart(home=None, env=None, pasta=None):
    """Estado REAL relido do disco (nunca de memoria)."""
    pasta = os.path.abspath(pasta or pasta_ultron())
    caminho = caminho_desktop(home, env)
    estado = {
        "caminho": caminho,
        "existe": os.path.isfile(caminho),
        "ligado": False,
        "correto": False,
        "problemas": [],
        "exec": "",
        "path": "",
        "delay": None,
    }
    if not estado["existe"]:
        estado["problemas"].append(
            "a entrada de autostart nao existe")
        return estado
    dados = _ler_desktop(caminho)
    if dados is None:
        estado["problemas"].append(
            "nao consegui ler a entrada de autostart")
        return estado
    estado["exec"] = dados.get("Exec", "")
    estado["path"] = dados.get("Path", "")
    try:
        estado["delay"] = int(
            dados.get("X-GNOME-Autostart-Delay") or 0)
    except Exception:
        estado["delay"] = None
    desligado = (
        dados.get("Hidden", "").lower() == "true"
        or dados.get("X-GNOME-Autostart-enabled", "")
        .lower() == "false")
    if desligado:
        estado["problemas"].append(
            "a entrada existe mas esta desligada "
            "(Hidden/autostart-enabled=false)")
        return estado
    estado["ligado"] = True
    entalho = os.path.join(pasta, "entalho.py")
    if entalho not in estado["exec"]:
        estado["problemas"].append(
            "o Exec nao aponta pro entalho.py da pasta "
            "atual (%s)" % entalho)
    if "--autostart" not in estado["exec"]:
        estado["problemas"].append(
            "o Exec nao tem --autostart (sem ele eu nao "
            "espero a sessao grafica ficar pronta)")
    if estado["path"] != pasta:
        estado["problemas"].append(
            "o Path nao e a pasta atual do Ultron (%s)"
            % pasta)
    if not estado["delay"]:
        estado["problemas"].append(
            "sem atraso de autostart (posso nascer antes "
            "da tela ficar pronta)")
    estado["correto"] = not estado["problemas"]
    return estado


# ----- preferencia (ligado/desligado de proposito) -----

def _caminho_preferencia(pasta=None):
    return os.path.join(pasta or pasta_ultron(),
                        ARQ_PREFERENCIA)


def preferencia_ligada(pasta=None):
    """Padrao LIGADO (ele quer acordar com o PC). So
    desliga se ele desligou de proposito no botao/chat."""
    try:
        with open(_caminho_preferencia(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and "ligado" in dados:
            return bool(dados["ligado"])
    except Exception:
        pass
    return True


def _gravar_preferencia(ligado, pasta=None):
    caminho = _caminho_preferencia(pasta)
    try:
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump({"ligado": bool(ligado)}, f,
                      ensure_ascii=False)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def _escrever_desktop(home=None, env=None, pasta=None):
    caminho = caminho_desktop(home, env)
    try:
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            f.write(conteudo_desktop(pasta))
        os.replace(temporario, caminho)
        try:
            os.chmod(caminho, 0o644)
        except Exception:
            pass
        return True
    except Exception:
        return False


def _remover_autostart_legado(home=None, env=None):
    """v7.23.2: a entrada antiga ultron.desktop sai
    quando a duka.desktop ja esta certa (senao abre
    duas vezes no boot). So remove se for a dele
    (Exec com entalho.py)."""
    legado = os.path.join(pasta_autostart(home, env),
                          NOME_DESKTOP_LEGADO)
    try:
        dados = _ler_desktop(legado) or {}
        if "entalho.py" in dados.get("Exec", ""):
            os.remove(legado)
            return True
    except Exception:
        pass
    return False


def garantir_autostart(home=None, env=None, pasta=None):
    """Valida e repara a entrada dele; confere relendo.

    Respeita o desligado de proposito. Devolve dict com
    o que fez (nada/criou/reparou/desligado/erro) e o
    estado final relido do disco.
    """
    if not preferencia_ligada(pasta):
        return {"feito": "desligado",
                "estado": estado_autostart(home, env, pasta)}
    antes = estado_autostart(home, env, pasta)
    if antes["correto"]:
        _remover_autostart_legado(home, env)
        return {"feito": "nada", "estado": antes}
    if not _escrever_desktop(home, env, pasta):
        return {"feito": "erro", "estado": antes}
    depois = estado_autostart(home, env, pasta)
    if depois["correto"]:
        _remover_autostart_legado(home, env)
    feito = "criou" if not antes["existe"] else "reparou"
    if not depois["correto"]:
        feito = "erro"
    return {"feito": feito, "antes": antes,
            "estado": depois}


def definir_autostart(ligado, home=None, env=None,
                      pasta=None):
    """Botao/chat: liga ou desliga DE VERDADE e confere
    relendo. Desligar remove so o ultron.desktop dele do
    autostart (nada do sistema, nenhum outro arquivo)."""
    ligado = bool(ligado)
    _gravar_preferencia(ligado, pasta)
    caminho = caminho_desktop(home, env)
    if ligado:
        ok = _escrever_desktop(home, env, pasta)
    else:
        ok = True
        try:
            if os.path.isfile(caminho):
                os.remove(caminho)
            _remover_autostart_legado(home, env)
        except Exception:
            ok = False
    estado = estado_autostart(home, env, pasta)
    if ligado:
        ok = ok and estado["correto"]
    else:
        ok = ok and not estado["ligado"]
    return {"ok": bool(ok), "ligado": ligado,
            "estado": estado}


# ----- log de abertura (persistente, legivel) -----

def registrar_log_abertura(texto, pasta=None, agora=None):
    pasta = pasta or pasta_ultron()
    try:
        caminho = os.path.join(pasta, ARQ_LOG_ABERTURA)
        if os.path.isfile(caminho) and \
                os.path.getsize(caminho) > _LOG_MAX_BYTES:
            # Rotacao simples: guarda a metade final.
            with open(caminho, encoding="utf-8",
                      errors="replace") as f:
                linhas = f.readlines()
            with open(caminho, "w", encoding="utf-8") as f:
                f.writelines(linhas[len(linhas) // 2:])
        quando = (agora or datetime.now()).strftime(
            "%Y-%m-%d %H:%M:%S")
        limpo = re.sub(r"\s+", " ", str(texto or "")).strip()
        with open(caminho, "a", encoding="utf-8",
                  errors="replace") as f:
            f.write("%s %s\n" % (quando, limpo[:500]))
        return True
    except Exception:
        return False


def origem_da_abertura(argv=None, env=None):
    argv = list(argv or [])
    env = os.environ if env is None else env
    if "--autostart" in argv or \
            env.get("ULTRON_ORIGEM_ABERTURA") == "autostart":
        return "autostart (PC ligou)"
    if env.get("ULTRON_VIGIA_MOTIVO"):
        return "vigia me reabriu (%s)" % \
            env.get("ULTRON_VIGIA_MOTIVO")
    if env.get("ULTRON_ORIGEM_ABERTURA"):
        return str(env.get("ULTRON_ORIGEM_ABERTURA"))
    return "manual (voce me abriu)"


# ----- espera ativa pela sessao grafica -----

def _socket_x(env, existe):
    display = str(env.get("DISPLAY") or "")
    m = re.match(r"^(?:[^:]*):(\d+)", display)
    if m:
        return existe("/tmp/.X11-unix/X%s" % m.group(1))
    # Sem DISPLAY: se o X0 ja existe, a tela nasceu.
    return existe("/tmp/.X11-unix/X0")


def sessao_grafica_pronta(env=None, existe=None):
    env = os.environ if env is None else env
    existe = existe or os.path.exists
    if str(env.get("QT_QPA_PLATFORM") or "") == "offscreen":
        return True
    wayland = str(env.get("WAYLAND_DISPLAY") or "")
    if wayland:
        runtime = str(env.get("XDG_RUNTIME_DIR") or "")
        if runtime and existe(os.path.join(runtime, wayland)):
            return True
        if os.path.isabs(wayland) and existe(wayland):
            return True
    return _socket_x(env, existe)


def esperar_sessao_grafica(env=None, timeout_s=None,
                           dormir=None, relogio=None,
                           existe=None):
    """Espera a tela existir antes de importar o PyQt.

    Devolve (pronto, esperou_s, motivo). Completa
    DISPLAY=:0 se o socket X0 nasceu e a variavel nao
    veio. Nunca espera alem do teto: se nao ficar
    pronta, segue mesmo assim e o erro vai pro log
    (o vigia reabre com backoff).
    """
    env = os.environ if env is None else env
    dormir = dormir or time.sleep
    relogio = relogio or time.monotonic
    existe = existe or os.path.exists
    if timeout_s is None:
        timeout_s = ESPERA_SESSAO_AUTOSTART_S
    inicio = relogio()
    while True:
        if sessao_grafica_pronta(env, existe):
            if not env.get("DISPLAY") and \
                    str(env.get("QT_QPA_PLATFORM") or "") \
                    != "offscreen" and \
                    existe("/tmp/.X11-unix/X0"):
                env["DISPLAY"] = ":0"
            return True, relogio() - inicio, "sessao pronta"
        if relogio() - inicio >= float(timeout_s):
            return False, relogio() - inicio, (
                "a sessao grafica nao ficou pronta em "
                "%ds" % int(timeout_s))
        dormir(0.5)


# ----- diario honesto (mesmo formato do modo_vivo) -----

def registrar_diario(titulo, resultado="", pasta=None,
                     agora=None):
    pasta = pasta or pasta_ultron()
    caminho = os.path.join(pasta, ARQ_DIARIO)
    try:
        with open(caminho, encoding="utf-8") as f:
            diario = json.load(f)
        if not isinstance(diario, list):
            diario = []
    except Exception:
        diario = []
    novo_id = max([int(e.get("id") or 0) for e in diario
                   if isinstance(e, dict)], default=0) + 1
    diario.append({
        "id": novo_id,
        "quando": (agora or datetime.now()).isoformat(
            timespec="seconds"),
        "acao": "acordar_pc",
        "titulo": str(titulo or "")[:200],
        "motivo": "",
        "resultado": str(resultado or "")[:500],
        "detalhes": "",
        "origem": "vigia",
        "desfazer": None,
        "desfeito": False,
        "importante": False,
        "bytes": 0,
    })
    diario = diario[-_MAX_ENTRADAS_DIARIO:]
    try:
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(diario, f, ensure_ascii=False,
                      indent=2)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


# ----- comando de chat (antes do cerebro) -----

def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFD", str(texto or "").lower())
    return "".join(c for c in bruto
                   if unicodedata.category(c) != "Mn")


# Contexto obrigatorio: acordar/iniciar JUNTO do PC.
# "liga a tv", "acorda" solto, "inicia a musica" nunca
# entram aqui.
_RE_CONTEXTO = re.compile(
    r"\b(acord\w*|inici\w*|abr\w*|lig\w*|sub\w*|"
    r"autostart|inicializacao)\b.*"
    r"\b(pc|computador|sozinho|sozinha|quando|liga|"
    r"ligar|inicializacao|autostart|boot)\b|"
    r"\b(pc|computador)\b.*"
    r"\b(acord\w*|inici\w*|abr\w*|sozinho|liga)\b|"
    r"\bautostart\b|\binicializacao do (pc|computador)\b")
_RE_DESLIGAR = re.compile(
    r"\b(desliga\w*|desativ\w*|para de|nao acorda|"
    r"nao inicia|nao abre|tira|remove|desliga o acordar)\b")
_RE_LIGAR = re.compile(
    r"\b(liga\w*|ativ\w*|quero que|pode acordar|"
    r"acorda com|inicia com|abre com|coloca pra|"
    r"poe pra|faz voce|faz vc)\b")
# v7.21.4 (print 18/12 08:47): "que programas estao
# no autostart?" NAO e pergunta sobre ele acordar —
# e pedido da LISTA. Antes caia em "pergunta" e ele
# respondia so da propria entrada, sem nomear os
# outros programas que ele mesmo contou (3).
_RE_LISTA_AUTOSTART = re.compile(
    r"\b(que|quais|lista\w*|mostra\w*|quem|o que)\b.*"
    r"\b(programas?|apps?|aplicativos?|coisas?)\b.*"
    r"\b(autostart|inicializacao)\b|"
    r"\b(programas?|apps?|aplicativos?)\b.*"
    r"\b(do|no|da|na)\b.*"
    r"\b(autostart|inicializacao)\b|"
    r"\b(lista\w*|mostra\w*)\b.*\bautostart\b|"
    r"\bo que (tem|ha|esta)\b.*\bautostart\b|"
    r"\bquem (esta|ta|acorda|inicia)\b.*"
    r"\b(autostart|inicializacao|com o pc)\b|"
    r"\b(que|quais)\b.*"
    r"\b(programas?|apps?|aplicativos?)\b.*"
    r"\b(inici\w*|acord\w*|abr\w*|lig\w*)\b.*"
    r"\b(com o pc|quando o pc|no boot|sozinhos?)\b")


def reconhecer_comando_acordar(texto):
    """'pergunta' | 'ligar' | 'desligar' | None.

    Variacoes e typos leves: acorda/acordar, sozinho,
    quando o pc liga, inicia com o pc, autostart.
    """
    t = re.sub(r"\s+", " ", _sem_acento(texto)).strip(" .!?")
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip(" .!?")
    if not t or len(t) > 120:
        return None
    # v7.7.1: abrir APP com destino dito ("abre o
    # youtube no pc", "abre o youtube na tv") nao e
    # acordar com o PC — o roteador de app decide
    # TV x PC. Sem isso, "abre ... pc" caia aqui.
    if re.search(r"\b(abre|abrir|abra|coloca|poe)\b",
                 t) and re.search(
                     r"\b(youtube|netflix|spotify|"
                     r"globoplay|musica)\b", t):
        return None
    if not _RE_CONTEXTO.search(t):
        return None
    # Lista ganha de pergunta de estado: nomear TODOS
    # os programas, nao so ele. Negacao nao lista.
    if _RE_LISTA_AUTOSTART.search(t):
        if re.search(r"\b(nao|nunca|nem)\b.*"
                     r"\b(lista|mostra|fala|diz)\b", t):
            return None
        return "lista"
    # Pergunta de estado ganha de ligar/desligar soltos:
    # "voce acorda sozinho quando o pc liga?" e pergunta.
    if re.search(r"^(voce|vc|tu)\b", t) or \
            re.search(r"\b(ta|esta|ficou|vai|consegue)\b.*"
                      r"\b(acord|inici|ligad|ativ)", t) or \
            t.endswith("?") or "?" in str(texto or ""):
        if not re.search(r"\b(desliga|desativa|tira|"
                         r"remove)\b", t):
            return "pergunta"
    if _RE_DESLIGAR.search(t):
        return "desligar"
    if _RE_LIGAR.search(t):
        return "ligar"
    return "pergunta"


def _entradas_autostart(pasta):
    """Entradas .desktop de uma pasta, lidas do disco."""
    entradas = []
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return entradas
    for nome_arquivo in nomes:
        if not nome_arquivo.endswith(".desktop"):
            continue
        dados = _ler_desktop(
            os.path.join(pasta, nome_arquivo)) or {}
        nome = (dados.get("Name") or "").strip() or \
            nome_arquivo[:-len(".desktop")]
        ligado = not (
            str(dados.get("Hidden", "")).lower() == "true"
            or str(dados.get(
                "X-GNOME-Autostart-enabled", "")
            ).lower() == "false")
        try:
            atraso = int(float(dados.get(
                "X-GNOME-Autostart-Delay") or 0))
        except Exception:
            atraso = 0
        entradas.append({
            "arquivo": nome_arquivo,
            "nome": nome,
            "ligado": ligado,
            "atraso": atraso,
            "sou_eu": nome_arquivo == NOME_DESKTOP,
        })
    entradas.sort(key=lambda e: (
        not e["sou_eu"], e["nome"].lower()))
    return entradas


def listar_autostart(home=None, env=None,
                     pasta_sistema="/etc/xdg/autostart"):
    """Lista REAL do autostart do Senhor + contagem do
    sistema (so leitura; nao desliga nada)."""
    return {
        "meus": _entradas_autostart(
            pasta_autostart(home, env)),
        "sistema": _entradas_autostart(pasta_sistema)
        if pasta_sistema else [],
    }


def texto_lista_autostart(home=None, env=None,
                          pasta_sistema="/etc/xdg/autostart"):
    lista = listar_autostart(home, env, pasta_sistema)
    meus = lista["meus"]
    if not meus:
        texto = (
            "Nenhum programa no seu autostart, Senhor — "
            "conferi agora na pasta. Nem eu estou lá.")
    else:
        partes = []
        for e in meus:
            detalhe = e["nome"]
            if e["sou_eu"]:
                detalhe += " (sou eu)"
            if not e["ligado"]:
                detalhe += " — desligado"
            elif e["atraso"]:
                detalhe += " — atraso de %ds" % e["atraso"]
            partes.append(detalhe)
        texto = (
            "No seu autostart são %d, Senhor: %s. "
            "Não desliguei nenhum."
            % (len(meus), "; ".join(partes)))
    if lista["sistema"]:
        texto += (
            " Fora esses, o sistema tem mais %d "
            "entradas próprias na inicialização."
            % len(lista["sistema"]))
    return texto


def texto_estado(estado=None, home=None, env=None,
                 pasta=None):
    estado = estado or estado_autostart(home, env, pasta)
    if estado["correto"]:
        return (
            "Acordo sim, Senhor — conferi agora no disco: "
            "minha entrada de autostart esta certinha "
            "(%s, atraso de %ds pra tela ficar pronta e "
            "eu ainda espero a sessao grafica antes de "
            "nascer). PC ligou, eu apareco na pilula "
            "sozinho. Se um dia eu nao aparecer, o "
            "registro fica em ultron-abertura.log na "
            "minha pasta."
            % (estado["caminho"], int(estado["delay"] or 0)))
    if not preferencia_ligada(pasta):
        return (
            "Hoje nao, Senhor — o \"acordar com o PC\" "
            "esta desligado porque voce desligou (eu "
            "respeito e nao recrio sozinho). Quer que eu "
            "ligue? Diz \"liga o acordar com o pc\" ou "
            "aperta o botao na tela Ultron.")
    problemas = "; ".join(estado["problemas"]) or \
        "algo esta fora do lugar"
    return (
        "Era pra acordar, Senhor, mas conferi agora e "
        "achei problema: %s. Eu mesmo reparo isso na "
        "proxima abertura — ou diz \"liga o acordar com "
        "o pc\" que eu arrumo e confiro na hora."
        % problemas)


def executar_comando_acordar(pedido, home=None, env=None,
                             pasta=None):
    """Executa e responde do efeito conferido relendo."""
    if pedido == "lista":
        return texto_lista_autostart(home=home, env=env)
    if pedido == "pergunta":
        return texto_estado(home=home, env=env, pasta=pasta)
    if pedido in ("ligar", "desligar"):
        ligado = pedido == "ligar"
        resultado = definir_autostart(
            ligado, home=home, env=env, pasta=pasta)
        estado = resultado["estado"]
        if ligado and resultado["ok"]:
            registrar_log_abertura(
                "acordar com o PC LIGADO pelo chat e "
                "conferido relendo %s" % estado["caminho"],
                pasta=pasta)
            registrar_diario(
                "Acordar com o PC ligado",
                "Entrada de autostart gravada e conferida "
                "relendo o arquivo.", pasta=pasta)
            return (
                "Ligado e conferido, Senhor: gravei minha "
                "entrada em %s (atraso de %ds) e reli do "
                "disco pra confirmar. No proximo boot eu "
                "acordo sozinho na pilula."
                % (estado["caminho"],
                   int(estado["delay"] or 0)))
        if not ligado and resultado["ok"]:
            registrar_log_abertura(
                "acordar com o PC DESLIGADO pelo chat "
                "(entrada removida e conferida)",
                pasta=pasta)
            registrar_diario(
                "Acordar com o PC desligado",
                "Entrada de autostart removida a pedido; "
                "nao recrio sozinho.", pasta=pasta)
            return (
                "Desligado, Senhor: removi minha entrada "
                "de autostart e conferi que sumiu. Nao "
                "recrio sozinho — quando quiser de volta, "
                "diz \"liga o acordar com o pc\".")
        return (
            "Tentei %s o acordar com o PC, Senhor, mas "
            "nao consegui confirmar no disco (%s). Nao "
            "vou fingir que deu certo — me manda um "
            "print se repetir."
            % ("ligar" if ligado else "desligar",
               "; ".join(estado["problemas"])
               or "estado nao conferiu"))
    return None
