# reiniciar.py — Ultron v7.2.3 (base v7.2.2)
# v7.2.3 (pergunta do Carlos: "cliquei em reiniciar e
# ele nao parece ter reiniciado; as vezes algumas
# coisas so mudam quando eu reinicio ele ou ele ja
# mexe no visual dele sem precisar reiniciar?"):
# o reinicio mecanico ja funcionava, mas era INVISIVEL
# — travava a tela esperando a filha subir, nao avisava
# nada antes nem depois, e a instancia nova abria na
# pilula igualzinha (parecia stand-by). Agora o
# entalho lanca em thread avisando antes, e este
# modulo guarda o marcador reinicio_aviso.json
# (origem/expandido/tela) pra instancia nova consumir
# UMA vez, voltar como estava e avisar na Conversa +
# Telegram que reiniciou de verdade, com a versao.
# Visual muda na hora (config_aparencia/personalizar/
# entalho); reiniciar e so processo novo.
# v7.1.7: saida forcada do pai com codigo 74
# (reiniciando) — o vigia dele nao reabre por cima
# da instancia nova. Ambiente da filha sem as marcas
# do vigia (FILHO/TENTATIVA/CODIGO/MOTIVO): a
# instancia reiniciada ganha o proprio vigia e nao
# repete aviso de volta antiga.
# Reinicio robusto e a prova da contaminacao do OpenCV (cv2).
#
# Causa raiz do codigo -6 (SIGABRT) no Mint do Carlos, lida no
# ultron-reinicio.log dele:
#   qt.qpa.plugin: Could not load the Qt platform plugin 'xcb'
#   in '/home/duda/.local/lib/python3.10/site-packages/cv2/qt/plugins'
# O opencv-contrib-python do pip aponta QT_PLUGIN_PATH /
# QT_QPA_PLATFORM_PLUGIN_PATH pra dentro do cv2 ao ser
# importado. O pai sobrevivia (importou cv2 depois do
# QApplication), mas a filha herdava o ambiente contaminado e
# abortava criando o QApplication dela.
#
# Defesas (v6.7.8):
#   1. A filha SEMPRE sobe com ambiente saneado (ambiente_qt):
#      nenhum caminho dentro de cv2 nas variaveis de plugin do
#      Qt; DISPLAY/XAUTHORITY/DBUS/XDG_RUNTIME_DIR/HOME/PATH e
#      idioma preservados (e completados se o icone .desktop
#      entregar ambiente magro). Caminho absoluto do entalho.py,
#      pasta do Ultron como cwd, PYTHONDONTWRITEBYTECODE=1.
#   2. Prova de subida de verdade: a filha sinaliza "pronta"
#      (arquivo com token unico) depois de criar o QApplication,
#      montar a janela, mostrar e processar eventos. O pai so
#      fecha depois do sinal. Filha antiga (rollback, sem
#      handshake) viva apos a carencia nao e morta por isso.
#   3. Filha morreu/travou na subida: tenta UMA vez mais com
#      ambiente limpo (sem plugin herdado, sem LD_PRELOAD/
#      LD_LIBRARY_PATH, sem cv2 no PYTHONPATH). Persistindo,
#      ErroReinicio com resumo em portugues + ultimas linhas
#      do log — o pai continua aberto e mostra na Conversa.
#   4. "mostra o erro do reinicio" no chat exibe o trecho
#      relevante do ultron-reinicio.log (texto_erro_reinicio).
#   5. A filha recebe ULTRON_REINICIO_PAI_PID e espera o pai
#      sair antes de ligar servicos (camera/vigia/Modo Vivo):
#      sem briga pela camera, sem duas instancias vivas.
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import unicodedata
import uuid
from datetime import datetime

try:
    import ambiente_qt
except Exception:                      # copia incompleta
    ambiente_qt = None

ENV_PAI_PID = "ULTRON_REINICIO_PAI_PID"
ENV_TOKEN = "ULTRON_REINICIO_TOKEN"
ENV_PRONTO = "ULTRON_REINICIO_PRONTO"
ENV_ORIGEM = "ULTRON_REINICIO_ORIGEM"
# Marcador do aviso pos-reinicio (v7.2.3): a instancia
# velha grava antes de lancar a nova; a nova le, APAGA
# e avisa uma vez so. Velho demais = sobra de um
# reinicio que nao completou: ignora e apaga, nunca
# anuncia reinicio que nao aconteceu agora.
ARQ_AVISO = "reinicio_aviso.json"
AVISO_VALIDADE_S = 180.0
NOME_SCRIPT = "entalho.py"
NOME_LOG = "ultron-reinicio.log"
ESPERA_PRONTO_S = 20.0        # filha nova sinalizar pronta
CARENCIA_FILHA_ANTIGA_S = 4.0  # viva sem sinal = versao antiga
_LOG_MAX_BYTES = 256 * 1024


class ErroReinicio(Exception):
    """Lancamento falhou: o Ultron atual deve continuar aberto."""


def pasta_ultron():
    return os.path.dirname(os.path.abspath(__file__))


def caminho_entalho(pasta=None):
    return os.path.join(pasta or pasta_ultron(), NOME_SCRIPT)


def _script_absoluto(script=None):
    if not script:
        return caminho_entalho()
    if os.path.isabs(script):
        return script
    return os.path.join(pasta_ultron(), script)


def comando_reinicio(executavel=None, script=None, argv=None):
    exe = executavel or sys.executable or shutil.which("python3")
    if not exe:
        raise ErroReinicio(
            "não achei o Python pra abrir a nova instância")
    if not (os.path.isfile(exe) and os.access(exe, os.X_OK)):
        raise ErroReinicio(
            "o Python %s não existe ou não é executável" % exe)
    caminho = _script_absoluto(script)
    if not os.path.isfile(caminho):
        raise ErroReinicio(
            "não achei o %s em %s" % (NOME_SCRIPT, caminho))
    if argv is None:
        argv = list(sys.argv[1:])
    return [exe, caminho] + [str(a) for a in argv]


# ------------------------------------------------------------ log --

def caminho_log(pasta=None):
    return os.path.join(pasta or pasta_ultron(), NOME_LOG)


def _abrir_log(pasta, rotulo):
    caminho = caminho_log(pasta)
    try:
        if os.path.isfile(caminho) \
                and os.path.getsize(caminho) > _LOG_MAX_BYTES:
            os.remove(caminho)
        arq = open(caminho, "a", encoding="utf-8", errors="replace")
        arq.write("\n--- reinicio %s (pai pid %d, %s) ---\n"
                  % (datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                     os.getpid(), rotulo))
        arq.flush()
        return arq
    except Exception:
        return None


def ultimas_linhas_log(pasta=None, max_linhas=12):
    """Trecho relevante: linhas de erro (sem os cabecalhos de
    tentativa, que empurrariam o erro pra fora do recorte)."""
    try:
        with open(caminho_log(pasta), encoding="utf-8",
                  errors="replace") as f:
            linhas = [l.rstrip() for l in f.readlines()]
    except Exception:
        return []
    linhas = [l for l in linhas if l.strip()
              and not l.startswith("--- reinicio")]
    return linhas[-max_linhas:]


def _diagnostico(linhas):
    texto = "\n".join(linhas).lower()
    if "cv2" in texto and "qt" in texto and "plugin" in texto:
        return ("A causa é o OpenCV instalado pelo pip (cv2): "
                "ele aponta os plugins do Qt pra dentro dele e "
                "a janela nova aborta ao abrir. Eu já limpo "
                "isso do ambiente antes de reiniciar — se ainda "
                "falhar, me manda esse trecho.")
    if "could not load the qt platform plugin" in texto:
        return ("O Qt não conseguiu carregar o plugin da "
                "janela (xcb) na instância nova.")
    if "modulenotfound" in texto or "importerror" in texto:
        return ("Falta um módulo/arquivo na pasta do Ultron "
                "(cópia incompleta da atualização?).")
    if "syntaxerror" in texto:
        return "Um arquivo .py novo tem erro de sintaxe."
    if "permission" in texto or "permiss" in texto:
        return "Parece falta de permissão em algum arquivo."
    return ""


def resumo_erro_log(pasta=None, max_linhas=8):
    """Resumo simples + trecho do log, pra Conversa."""
    linhas = ultimas_linhas_log(pasta, max_linhas=max_linhas)
    if not linhas:
        return ("Não achei registro de erro de reinício em %s "
                "— ou nunca falhou, ou o log foi apagado."
                % NOME_LOG)
    partes = []
    diagnostico = _diagnostico(linhas)
    if diagnostico:
        partes.append(diagnostico)
    partes.append("Últimas linhas do %s:\n%s"
                  % (NOME_LOG, "\n".join(linhas)))
    return "\n".join(partes)


def _sem_acento(texto):
    bruto = unicodedata.normalize("NFD", str(texto or "").lower())
    return "".join(c for c in bruto
                   if unicodedata.category(c) != "Mn")


def eh_pedido_erro_reinicio(texto):
    t = _sem_acento(texto).strip(" .!?")
    t = re.sub(r"^(ei|oi|ola|hey|ultron)[, ]+", "", t)
    if "reinicio" not in t and "reiniciar" not in t:
        return False
    return bool(re.search(
        r"(mostra|mostrar|exibe|ve|ver|qual|quero|manda|"
        r"erro|log|falhou|falha|problema|motivo|aconteceu)", t))


def texto_erro_reinicio(pasta=None):
    linhas = ultimas_linhas_log(pasta, max_linhas=20)
    # Sem cabecalho de tentativa e sem erro: nada registrado.
    uteis = [l for l in linhas
             if not l.startswith("--- reinicio")]
    if not uteis:
        return ("Não tenho erro de reinício registrado, "
                "Carlos — o %s não guarda nenhuma falha. Se o "
                "reinício falhar um dia, eu mostro o motivo "
                "aqui mesmo." % NOME_LOG)
    return "Erro do reinício, Carlos:\n" + resumo_erro_log(
        pasta, max_linhas=12)


# ------------------------------------------- aviso pos-reinicio --

def versao_instalada(pasta=None):
    """Versao de verdade desta copia: versao_atual.txt
    local manda; sem ele, o cabecalho do entalho.py.
    '' se nao der pra ler (nunca inventa numero)."""
    pasta = pasta or pasta_ultron()
    try:
        with open(os.path.join(pasta, "versao_atual.txt"),
                  encoding="utf-8", errors="replace") as f:
            bruto = f.read(100)
        m = re.search(r"v?(\d+)\.(\d+)(?:\.(\d+))?", bruto)
        if m:
            return "v%s.%s.%s" % (m.group(1), m.group(2),
                                   m.group(3) or "0")
    except Exception:
        pass
    try:
        with open(caminho_entalho(pasta), encoding="utf-8",
                  errors="replace") as f:
            cabecalho = f.read(600)
        m = re.search(r"Ultron\s+(v\d+\.\d+(?:\.\d+)?)",
                      cabecalho)
        if m:
            return m.group(1)
    except Exception:
        pass
    return ""


def gravar_aviso_reinicio(origem="botao", expandido=False,
                          tela=None, pasta=None, agora=None):
    """Instancia velha: deixa o recado pra nova avisar
    que reiniciou (e voltar expandida/na tela, se
    estava). Sem segredo nenhum aqui dentro."""
    pasta = pasta or pasta_ultron()
    dados = {
        "quando": float(time.time() if agora is None
                        else agora),
        "origem": str(origem or "botao"),
        "expandido": bool(expandido),
        "tela": tela,
        "pid_pai": os.getpid(),
    }
    try:
        caminho = os.path.join(pasta, ARQ_AVISO)
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def apagar_aviso_reinicio(pasta=None):
    try:
        os.remove(os.path.join(pasta or pasta_ultron(),
                               ARQ_AVISO))
        return True
    except Exception:
        return False


def consumir_aviso_reinicio(pasta=None, agora=None):
    """Instancia nova: le e APAGA o marcador (uma vez
    so — queda/reabertura depois nao repete o aviso).
    Marcador velho ou quebrado: apaga e devolve None."""
    pasta = pasta or pasta_ultron()
    caminho = os.path.join(pasta, ARQ_AVISO)
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    apagar_aviso_reinicio(pasta)
    if not isinstance(dados, dict):
        return None
    try:
        idade = float(time.time() if agora is None
                      else agora) - float(dados.get("quando")
                                          or 0)
    except Exception:
        return None
    if idade < -10 or idade > AVISO_VALIDADE_S:
        return None
    return dados


def texto_reiniciou(versao=None):
    """Aviso da instancia nova, em portugues simples."""
    versao = versao if versao is not None \
        else versao_instalada()
    onde = (" na %s" % versao) if versao else ""
    return "Voltei, Senhor%s." % onde


def texto_antes_reiniciar():
    return "Estou reiniciando, Senhor."


def eh_duvida_reinicio_visual(texto):
    """A pergunta do Carlos (e variacoes) sobre
    reiniciar x visual: responde local, sem cerebro,
    e NUNCA vira ordem de reiniciar por engano."""
    t = _sem_acento(texto).strip(" .!?")
    t = re.sub(r"^(ei|oi|ola|hey|ultron)[, ]+", "", t)
    if not t:
        return False
    # "voce reiniciou?" / "parece que nao reiniciou"
    if re.search(r"\b(reiniciou|reiniciado)\b", t) and \
            re.search(r"(voce|vc|parece|nao|de verdade|"
                      r"mesmo|aconteceu)", t):
        return True
    if "reinici" not in t:
        return False
    # Precisa reiniciar pra mudar o visual?
    if re.search(r"(precisa|preciso|tem que|so muda|"
                 r"so troca|so aplica|quando eu reinicio|"
                 r"sem reiniciar|sem precisar)", t) and \
            re.search(r"(visual|aparencia|cor|carinha|"
                       r"robozinho|fonte|tamanho|posicao|"
                       r"muda|mudar|troca|trocar|aplica|"
                       r"aplicar|mexe|mexer)", t):
        return True
    return False


def texto_duvida_reinicio_visual(versao=None):
    versao = versao if versao is not None \
        else versao_instalada()
    onde = (" (estou na %s)" % versao) if versao else ""
    return ("Boa pergunta, Carlos%s: o visual muda na "
            "hora, sem reiniciar — cor do entalho, "
            "Aurora, carinha Robozinho, cores do "
            "Personalizar, fonte, tamanho, posição, "
            "tempos e modo de abrir valem no clique e já "
            "ficam salvos. O botão Salvar virou só "
            "confirmação. Reiniciar é outra coisa: fecha "
            "este processo e abre um novinho — e agora, "
            "quando eu volto, aviso aqui na Conversa que "
            "reiniciei de verdade, pra não parecer que "
            "nada aconteceu." % onde)


# --------------------------------------------------------- ambiente --

def ambiente_filha(limpo=False, base=None):
    """Ambiente da instancia filha: saneado sempre.

    limpo=True = segunda tentativa, ambiente minimo seguro.
    Sem ambiente_qt (copia incompleta), limpa na mao o basico:
    fora variavel de plugin com cv2 dentro.
    """
    if ambiente_qt is not None:
        if limpo:
            env = ambiente_qt.ambiente_limpo(base)
        else:
            env = dict(os.environ if base is None else base)
            ambiente_qt.sanear_ambiente_qt(env)
            ambiente_qt.completar_ambiente_sessao(env)
    else:
        env = dict(os.environ if base is None else base)
        for variavel in ("QT_QPA_PLATFORM_PLUGIN_PATH",
                         "QT_PLUGIN_PATH"):
            valor = env.get(variavel) or ""
            if "cv2" in valor.replace("\\", "/").split("/"):
                env.pop(variavel, None)
        if limpo:
            env.pop("LD_PRELOAD", None)
            env.pop("LD_LIBRARY_PATH", None)
    # Handshake velho nunca vaza pra filha nova.
    for variavel in (ENV_PAI_PID, ENV_TOKEN, ENV_PRONTO,
                     ENV_ORIGEM):
        env.pop(variavel, None)
    # Vigia de queda (v7.1.4): a filha reiniciada ganha
    # o proprio vigia (bootstrap do entalho) e nao
    # repete aviso de queda antiga. ULTRON_SEM_VIGIA,
    # se o Carlos ligou, continua valendo.
    for variavel in ("ULTRON_VIGIA_FILHO",
                     "ULTRON_VIGIA_TENTATIVA",
                     "ULTRON_VIGIA_CODIGO",
                     "ULTRON_VIGIA_MOTIVO"):
        env.pop(variavel, None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONUNBUFFERED"] = "1"
    return env


def sinalizar_pronto(env=None):
    """Filha: avisa o pai que a janela subiu de verdade.

    Chamado pelo entalho depois de QApplication + janela
    montada + show() + eventos processados. Sem token no
    ambiente (abertura normal), nao faz nada.
    """
    env = os.environ if env is None else env
    token = env.get(ENV_TOKEN)
    caminho = env.get(ENV_PRONTO)
    if not token or not caminho:
        return False
    try:
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            f.write(token)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def _pronto(caminho, token):
    try:
        with open(caminho, encoding="utf-8") as f:
            return f.read().strip() == token
    except Exception:
        return False


def _tentativa(comando, pasta, limpo, espera_s, carencia_s,
               popen_factory, usar_log, rotulo, origem=None):
    """Uma tentativa de lancamento. (filho, erro_texto)."""
    token = uuid.uuid4().hex
    caminho_pronto = os.path.join(
        pasta, ".ultron-pronto-%s" % token[:12])
    env = ambiente_filha(limpo=limpo)
    env[ENV_PAI_PID] = str(os.getpid())
    env[ENV_TOKEN] = token
    env[ENV_PRONTO] = caminho_pronto
    if origem:
        env[ENV_ORIGEM] = str(origem)
    log = _abrir_log(pasta, rotulo) if usar_log else None
    fabrica = popen_factory or subprocess.Popen
    try:
        filho = fabrica(
            comando, cwd=pasta, env=env,
            stdin=subprocess.DEVNULL,
            stdout=log if log is not None else subprocess.DEVNULL,
            stderr=subprocess.STDOUT if log is not None
            else subprocess.DEVNULL,
            start_new_session=True, close_fds=True)
    except Exception as exc:
        return None, "não consegui lançar a nova instância (%s)" % exc
    finally:
        if log is not None:
            try:
                log.close()
            except Exception:
                pass
    inicio = time.monotonic()
    limite = inicio + max(0.1, float(espera_s))
    try:
        while time.monotonic() < limite:
            if _pronto(caminho_pronto, token):
                return filho, ""
            codigo = filho.poll()
            if codigo is not None:
                return None, ("a nova instância morreu na subida "
                              "(código %s)" % codigo)
            # Filha viva ha tempo sem sinalizar: versao antiga
            # (rollback) nao conhece o handshake. Nao mata quem
            # provavelmente subiu bem.
            if time.monotonic() - inicio >= carencia_s \
                    and filho.poll() is None:
                # So aceita sem sinal se o script nao sabe
                # sinalizar; quem sabe, sinaliza em segundos.
                try:
                    with open(comando[1], encoding="utf-8",
                              errors="replace") as f:
                        fonte = f.read()
                except Exception:
                    fonte = ""
                if "sinalizar_pronto" not in fonte:
                    return filho, ""
            time.sleep(0.05)
        # Estourou esperando pronta: mata a filha travada (o
        # pai continua aberto) e reporta.
        try:
            filho.terminate()
            filho.wait(timeout=3)
        except Exception:
            try:
                filho.kill()
            except Exception:
                pass
        return None, ("a nova instância não sinalizou que "
                      "subiu em %d s" % int(espera_s))
    finally:
        try:
            os.remove(caminho_pronto)
        except Exception:
            pass


def lancar_nova_instancia(executavel=None, script=None, argv=None,
                          espera_s=ESPERA_PRONTO_S,
                          carencia_s=CARENCIA_FILHA_ANTIGA_S,
                          popen_factory=None, usar_log=True,
                          tentar_limpo=True, origem=None):
    """Lanca o Ultron novo e prova que ele subiu.

    1a tentativa com ambiente saneado; se a filha morrer ou
    travar, 2a com ambiente limpo. Persistindo, ErroReinicio
    com o resumo do log — quem chamou NAO fecha.
    """
    comando = comando_reinicio(executavel=executavel,
                               script=script, argv=argv)
    pasta = os.path.dirname(comando[1]) or pasta_ultron()
    filho, erro = _tentativa(
        comando, pasta, limpo=False, espera_s=espera_s,
        carencia_s=carencia_s, popen_factory=popen_factory,
        usar_log=usar_log, rotulo="ambiente saneado",
        origem=origem)
    if filho is not None:
        return filho
    if tentar_limpo:
        filho, erro_limpo = _tentativa(
            comando, pasta, limpo=True, espera_s=espera_s,
            carencia_s=carencia_s, popen_factory=popen_factory,
            usar_log=usar_log, rotulo="ambiente limpo (2a tentativa)",
            origem=origem)
        if filho is not None:
            return filho
        erro = erro_limpo or erro
    raise ErroReinicio(
        "%s, mesmo tentando de novo com o ambiente limpo. %s"
        % (erro, resumo_erro_log(pasta)))


def pid_pai_do_reinicio(env=None):
    bruto = (env if env is not None else os.environ).get(ENV_PAI_PID)
    try:
        pid = int(bruto)
    except Exception:
        return None
    if pid <= 0 or pid == os.getpid():
        return None
    return pid


def processo_vivo(pid):
    if not pid:
        return False
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False
    return True


def aguardar_pai_sair(timeout_s=15.0, intervalo_s=0.1, env=None):
    pid = pid_pai_do_reinicio(env=env)
    if pid is None:
        return True
    limite = time.monotonic() + max(0.0, float(timeout_s))
    while processo_vivo(pid):
        if time.monotonic() >= limite:
            return False
        time.sleep(max(0.01, float(intervalo_s)))
    return True


def armar_saida_forcada(prazo_s=1.5, codigo=0):
    timer = threading.Timer(
        max(0.1, float(prazo_s)),
        lambda: os._exit(int(codigo)))
    timer.daemon = False
    timer.start()
    return timer
