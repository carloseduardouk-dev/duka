# instancia_unica.py — Ultron v7.8.7 (base v7.8.6)
# Instancia unica + comando "ultron" (pedido do Senhor):
# se o Ultron ja estiver de pe (pilula ou painel), abrir
# de novo NAO cria segunda copia — acorda a que ja existe
# e mostra a tela Inicio. Vale pro comando `ultron` no
# terminal, pro atalho do menu e pro instalador, que
# termina abrindo a Inicio.
#
# Como funciona (so biblioteca padrao, leve): a janela
# que esta de pe escuta numa portinha local (127.0.0.1,
# porta livre escolhida pelo sistema) e guarda porta +
# pid + um token aleatorio num registro na pasta do
# usuario (Linux: ~/.local/state/ultron/, Windows:
# %LOCALAPPDATA%\Ultron\). Quem abre de novo le o
# registro, fala com a janela ("INICIO <token>") e sai
# com sucesso se ela responder. Registro velho (janela
# morreu sem limpar) nao segura nada: a conversa falha,
# o registro e apagado e a abertura segue normal.
#
# Quem NAO passa por aqui (de proposito):
# - filha do vigia de queda (ULTRON_VIGIA_FILHO): ela E
#   a janela; se ela saisse por "ja existe", o vigia
#   relancaria em loop.
# - filha do reinicio/atualizacao
#   (ULTRON_REINICIO_PAI_PID): o pai ainda esta de pe
#   esperando a filha provar que subiu; barrar a filha
#   quebraria reiniciar/atualizar. A filha nova assume
#   o registro e o pai, ao sair, so apaga o registro
#   se o token ainda for o dele.
# - ULTRON_SEM_INSTANCIA_UNICA=1 (teste/diagnostico).
#
# Autostart com Ultron ja de pe: sai quieto, sem abrir
# a Inicio na cara do Senhor (so confere com "PING").
import json
import os
import secrets
import socket
import sys
import threading
import time

ENV_ARQUIVO = "ULTRON_INSTANCIA_ARQUIVO"
ENV_DESLIGAR = "ULTRON_SEM_INSTANCIA_UNICA"
ARGUMENTOS_INICIO = ("--inicio", "--acordar")


def sistema_atual():
    return "windows" if os.name == "nt" else "linux"


def caminho_registro(env=None, sistema=None):
    """Onde mora o registro da instancia de pe.

    Pasta do usuario (nunca a pasta do codigo: comando
    `ultron`, atalho e instalador acham a mesma janela
    mesmo se o codigo mudou de pasta)."""
    env = os.environ if env is None else env
    forcado = env.get(ENV_ARQUIVO)
    if forcado:
        return forcado
    sistema = sistema or sistema_atual()
    if sistema == "windows":
        base = (env.get("LOCALAPPDATA")
                or os.path.join(
                    os.path.expanduser("~"), "AppData",
                    "Local"))
        return os.path.join(base, "Ultron",
                            "instancia-inicio.json")
    estado = env.get("XDG_STATE_HOME") or os.path.join(
        os.path.expanduser("~"), ".local", "state")
    return os.path.join(estado, "ultron",
                        "instancia-inicio.json")


def ler_registro(env=None, sistema=None, caminho=None):
    caminho = caminho or caminho_registro(env, sistema)
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    if not isinstance(dados, dict):
        return None
    try:
        porta = int(dados.get("porta") or 0)
    except Exception:
        return None
    token = str(dados.get("token") or "")
    if porta <= 0 or porta > 65535 or not token:
        return None
    dados["porta"] = porta
    dados["token"] = token
    return dados


def _apagar_registro(caminho, token=None):
    """Apaga o registro; com token, so se ainda for o
    mesmo (a filha do reinicio ja pode ter assumido)."""
    try:
        if token:
            atual = ler_registro(caminho=caminho)
            if not atual or atual.get("token") != token:
                return False
        os.remove(caminho)
        return True
    except Exception:
        return False


def _falar(registro, comando, timeout=2.0,
           fabrica_socket=None):
    """Fala com a janela de pe. True so com resposta OK
    dela (nunca finge que acordou)."""
    fabrica = fabrica_socket or socket.create_connection
    try:
        conexao = fabrica(
            ("127.0.0.1", int(registro["porta"])),
            timeout=timeout)
    except Exception:
        return False
    try:
        conexao.settimeout(timeout)
        conexao.sendall(("%s %s\n" % (
            comando, registro["token"])).encode("utf-8"))
        resposta = b""
        while b"\n" not in resposta and len(resposta) < 128:
            pedaco = conexao.recv(128)
            if not pedaco:
                break
            resposta += pedaco
        return resposta.decode(
            "utf-8", "replace").strip().startswith("OK")
    except Exception:
        return False
    finally:
        try:
            conexao.close()
        except Exception:
            pass


def _tentar(env, sistema, comando, timeout=2.0,
            fabrica_socket=None):
    caminho = caminho_registro(env, sistema)
    registro = ler_registro(caminho=caminho)
    if not registro:
        return False
    if _falar(registro, comando, timeout=timeout,
              fabrica_socket=fabrica_socket):
        return True
    # Registro velho (janela morreu): limpa pra abertura
    # normal nao tropecar nele de novo.
    _apagar_registro(caminho, token=registro["token"])
    return False


def existente_vivo(env=None, sistema=None, timeout=2.0,
                   fabrica_socket=None):
    """True se ja ha um Ultron de pe respondendo (sem
    acordar/mostrar nada)."""
    return _tentar(env, sistema, "PING", timeout,
                   fabrica_socket)


def acordar_existente(env=None, sistema=None, timeout=2.0,
                      fabrica_socket=None):
    """Pede pra janela de pe mostrar a Inicio. True so
    se ela confirmou."""
    return _tentar(env, sistema, "INICIO", timeout,
                   fabrica_socket)


def quer_inicio(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    return any(str(a) in ARGUMENTOS_INICIO for a in argv)


def deve_checar(argv=None, env=None):
    """Abertura de fora (comando/atalho/instalador) checa
    instancia unica; filha do vigia/reinicio, nao."""
    env = os.environ if env is None else env
    if env.get(ENV_DESLIGAR):
        return False
    if env.get("ULTRON_VIGIA_FILHO"):
        return False
    if env.get("ULTRON_REINICIO_PAI_PID"):
        return False
    return True


def texto_ja_de_pe():
    return ("Já estou de pé, Senhor — abri a Início "
            "na janela que já estava rodando (sem "
            "segunda cópia).")


class ServidorInstancia(object):
    """Escuta local da janela de pe (thread leve).

    ao_acordar: chamado (na thread da escuta) quando
    chega INICIO com o token certo; quem chama decide
    como voltar pra thread da tela (sinal Qt)."""

    def __init__(self, ao_acordar, env=None,
                 sistema=None, pasta=None, trava=None):
        self.ao_acordar = ao_acordar
        self.env = os.environ if env is None else env
        self.sistema = sistema or sistema_atual()
        self.pasta = pasta or os.path.dirname(
            os.path.abspath(__file__))
        self.caminho = caminho_registro(
            self.env, self.sistema)
        self.token = secrets.token_hex(16)
        self.porta = 0
        self._socket = None
        self._thread = None
        self._parar = threading.Event()
        # v7.12.7: trava de arquivo da janela dona.
        # v7.12.8: quem ja segura a trava (portao de
        # desenho da pilula) passa a mesma: flock em
        # outro fd do mesmo processo falharia.
        self.trava = trava or TravaInstancia(
            env=self.env, sistema=self.sistema)
        self.duplicado = False

    def iniciar(self):
        """Sobe a escuta e grava o registro. True/False
        honesto (falhar aqui nunca derruba a janela)."""
        if self.env.get(ENV_DESLIGAR):
            return False
        if not self.trava.tentar():
            # Outro Ultron segura a trava (pai do
            # reinicio ainda saindo, ou duplicado).
            # Nao rouba registro: tenta de novo em
            # segundo plano e assume quando liberar.
            self.duplicado = True
            self._thread = threading.Thread(
                target=self._tentar_assumir, daemon=True,
                name="ultron-instancia-assumir")
            self._thread.start()
            return False
        return self._subir_escuta()

    def _tentar_assumir(self):
        while not self._parar.is_set():
            if self.trava.tentar():
                self.duplicado = False
                self._subir_escuta()
                return
            self._parar.wait(2.0)

    def _subir_escuta(self):
        try:
            escuta = socket.socket(
                socket.AF_INET, socket.SOCK_STREAM)
            escuta.setsockopt(
                socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            escuta.bind(("127.0.0.1", 0))
            escuta.listen(4)
            escuta.settimeout(0.5)
        except Exception:
            return False
        self._socket = escuta
        self.porta = int(escuta.getsockname()[1])
        if not self._gravar_registro():
            self.parar()
            return False
        self._thread = threading.Thread(
            target=self._laco, daemon=True,
            name="ultron-instancia-unica")
        self._thread.start()
        return True

    def _gravar_registro(self):
        dados = {
            "porta": self.porta,
            "pid": os.getpid(),
            "token": self.token,
            "pasta": self.pasta,
            "quando": time.time(),
            "versao_registro": 2,
        }
        try:
            os.makedirs(os.path.dirname(self.caminho),
                        exist_ok=True)
            temporario = self.caminho + ".tmp-%d" % \
                os.getpid()
            with open(temporario, "w",
                      encoding="utf-8") as f:
                json.dump(dados, f, ensure_ascii=False)
            try:
                os.chmod(temporario, 0o600)
            except Exception:
                pass
            os.replace(temporario, self.caminho)
            return True
        except Exception:
            return False

    def _laco(self):
        while not self._parar.is_set():
            try:
                conexao, _endereco = \
                    self._socket.accept()
            except socket.timeout:
                continue
            except Exception:
                break
            try:
                self._atender(conexao)
            except Exception:
                pass
            finally:
                try:
                    conexao.close()
                except Exception:
                    pass

    def _atender(self, conexao):
        conexao.settimeout(2.0)
        bruto = b""
        while b"\n" not in bruto and len(bruto) < 256:
            pedaco = conexao.recv(256)
            if not pedaco:
                break
            bruto += pedaco
        partes = bruto.decode(
            "utf-8", "replace").strip().split()
        comando = partes[0] if partes else ""
        token = partes[1] if len(partes) > 1 else ""
        if token != self.token or comando not in (
                "INICIO", "PING"):
            conexao.sendall(b"ERRO\n")
            return
        if comando == "INICIO":
            try:
                self.ao_acordar()
            except Exception:
                pass
        conexao.sendall(b"OK\n")

    def parar(self):
        self._parar.set()
        self.trava.liberar()
        if self._socket is not None:
            try:
                self._socket.close()
            except Exception:
                pass
            self._socket = None
        _apagar_registro(self.caminho, token=self.token)


# ----- v7.12.7: instancia unica de verdade -----
# Foto real 2026-12-16: 4 processos python3 a
# 94-98% de CPU = Ultron duplicado brigando consigo
# mesmo (vigia/autostart/reinicio sem trava comum).
# Agora: (1) trava de arquivo (flock) segurada pela
# janela dona, sobrevive a update/restart porque o
# arquivo mora na pasta de estado do usuario;
# (2) vigia confere dono vivo antes de lancar filha;
# (3) o dono limpa duplicados comprovados do
# proprio Ultron (cmdline entalho.py/vigia_queda.py
# DESTA pasta, mesmo usuario), mantendo o dono
# legitimo mais novo; incerto = nao mata nada.
import signal as _signal

ENV_TRAVA = "ULTRON_INSTANCIA_TRAVA"


def caminho_trava(env=None, sistema=None):
    env = os.environ if env is None else env
    forcado = env.get(ENV_TRAVA)
    if forcado:
        return forcado
    return caminho_registro(env, sistema) + ".lock"


class TravaInstancia(object):
    """flock nao-bloqueante segurado enquanto a
    janela dona vive. Morre com o processo (o
    sistema libera), entao update/restart nao
    herdam trava fantasma."""

    def __init__(self, env=None, sistema=None,
                 caminho=None):
        self.caminho = caminho or caminho_trava(
            env, sistema)
        self._arquivo = None

    @property
    def segurada(self):
        return self._arquivo is not None

    def tentar(self):
        if self._arquivo is not None:
            return True
        try:
            os.makedirs(os.path.dirname(self.caminho),
                        exist_ok=True)
            arquivo = open(self.caminho, "a+")
        except Exception:
            return False
        try:
            if os.name == "nt":
                import msvcrt
                arquivo.seek(0)
                msvcrt.locking(arquivo.fileno(),
                               msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(arquivo.fileno(),
                            fcntl.LOCK_EX
                            | fcntl.LOCK_NB)
        except Exception:
            try:
                arquivo.close()
            except Exception:
                pass
            return False
        self._arquivo = arquivo
        return True

    def liberar(self):
        arquivo, self._arquivo = self._arquivo, None
        if arquivo is None:
            return
        try:
            if os.name == "nt":
                import msvcrt
                arquivo.seek(0)
                msvcrt.locking(arquivo.fileno(),
                               msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(arquivo.fileno(),
                            fcntl.LOCK_UN)
        except Exception:
            pass
        try:
            arquivo.close()
        except Exception:
            pass


def _cmdline_proc(pid, raiz_proc="/proc"):
    try:
        with open(os.path.join(raiz_proc, str(pid),
                               "cmdline"), "rb") as f:
            return [p.decode("utf-8", "replace")
                    for p in f.read().split(b"\0") if p]
    except Exception:
        return []


def listar_processos_ultron(pasta=None,
                            raiz_proc="/proc",
                            uid=None):
    """[{pid, ppid, tipo, inicio}] so de processos
    comprovadamente do Ultron DESTA pasta: janela
    (entalho.py) ou vigia (vigia_queda.py), mesmo
    usuario. Python generico do Senhor nunca entra.
    Supervisor de troca (reiniciar.py) fica fora."""
    pasta = os.path.realpath(
        pasta or os.path.dirname(
            os.path.abspath(__file__)))
    alvos = {
        os.path.join(pasta, "entalho.py"): "janela",
        os.path.join(pasta, "vigia_queda.py"): "vigia",
    }
    achados = []
    try:
        nomes = os.listdir(raiz_proc)
    except Exception:
        return achados
    for nome in nomes:
        if not nome.isdigit():
            continue
        pid = int(nome)
        if pid <= 1:
            continue
        partes = _cmdline_proc(pid, raiz_proc)
        if not partes:
            continue
        if any("reiniciar.py" in p for p in partes):
            continue
        tipo = None
        for parte in partes:
            caminho = parte if os.path.isabs(parte) \
                else os.path.join(pasta, parte)
            tipo = alvos.get(os.path.realpath(caminho))
            if tipo:
                break
        if not tipo:
            continue
        ppid = 0
        inicio = 0
        try:
            with open(os.path.join(raiz_proc, nome,
                                   "stat"),
                      encoding="utf-8",
                      errors="replace") as f:
                bruto = f.read()
            campos = bruto[bruto.rfind(")") + 2:].split()
            ppid = int(campos[1])       # ppid (campo 4)
            inicio = int(campos[19])    # starttime (22)
        except Exception:
            pass
        try:
            dono = uid if uid is not None else \
                os.stat(os.path.join(
                    raiz_proc, nome)).st_uid
            if hasattr(os, "getuid") and \
                    dono != os.getuid():
                continue
        except Exception:
            pass
        achados.append({"pid": pid, "ppid": ppid,
                        "tipo": tipo, "inicio": inicio})
    return achados


def planejar_limpeza(processos, pid_proprio=None,
                     registro_pid=None):
    """Quem fica e quem sai. Dono legitimo = pid do
    registro vivo; sem registro, a janela mais nova.
    So limpa se EU sou o dono; se o dono e outro ou
    nao da pra provar, nao mata nada (incerto)."""
    pid_proprio = int(pid_proprio or os.getpid())
    janelas = [p for p in processos
               if p.get("tipo") == "janela"]
    plano = {"dono": None, "extras": [],
             "alvos": [], "incerto": False,
             "motivo": ""}
    if len(janelas) <= 1:
        plano["dono"] = janelas[0]["pid"] if janelas \
            else None
        plano["motivo"] = "um Ultron so"
        return plano
    pids = [p["pid"] for p in janelas]
    if registro_pid and int(registro_pid) in pids:
        dono = int(registro_pid)
    else:
        dono = max(janelas,
                   key=lambda p: (p.get("inicio") or 0,
                                  p["pid"]))["pid"]
    plano["dono"] = dono
    if dono != pid_proprio:
        plano["incerto"] = True
        plano["motivo"] = (
            "dono legitimo e outro processo; "
            "nao toco em nada")
        return plano
    por_pid = {p["pid"]: p for p in processos}
    for janela in janelas:
        if janela["pid"] == dono:
            continue
        plano["extras"].append(janela["pid"])
        pai = por_pid.get(janela.get("ppid"))
        if pai and pai.get("tipo") == "vigia" and \
                pai["pid"] != por_pid.get(
                    dono, {}).get("ppid"):
            # Encerra o vigia do duplicado: ele para
            # a filha dele e nao ressuscita nada.
            alvo = pai["pid"]
        else:
            alvo = janela["pid"]
        if alvo not in plano["alvos"] and \
                alvo != dono:
            plano["alvos"].append(alvo)
    plano["motivo"] = "duplicados comprovados"
    return plano


def _vivo(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except Exception:
        return False


def limpar_duplicados(pasta=None, pid_proprio=None,
                      registro_pid=None,
                      processos=None, matar=None,
                      vivo=None, dormir=None,
                      graca_s=5.0):
    """Encerra duplicados do proprio Ultron com
    graca (SIGTERM, espera, SIGKILL so reconferindo
    que o pid continua sendo Ultron desta pasta).
    Devolve o plano + encerrados. Incerto: nada."""
    matar = matar or os.kill
    vivo = vivo or _vivo
    dormir = dormir or time.sleep
    if processos is None:
        processos = listar_processos_ultron(pasta=pasta)
    plano = planejar_limpeza(processos, pid_proprio,
                             registro_pid)
    plano["encerrados"] = []
    if plano["incerto"] or not plano["alvos"]:
        return plano
    for pid in plano["alvos"]:
        try:
            matar(int(pid), _signal.SIGTERM)
        except Exception:
            pass
    limite = time.monotonic() + max(0.1, graca_s)
    while time.monotonic() < limite and \
            any(vivo(p) for p in plano["alvos"]):
        dormir(0.1)
    for pid in plano["alvos"]:
        if vivo(pid):
            # Reconfere: pid reciclado nao morre.
            atuais = {p["pid"] for p in
                      listar_processos_ultron(
                          pasta=pasta)} \
                if processos is not None and \
                matar is os.kill else None
            if atuais is None or pid in atuais:
                try:
                    matar(int(pid), _signal.SIGKILL)
                except Exception:
                    pass
    dormir(0.2)
    plano["encerrados"] = [p for p in plano["alvos"]
                           if not vivo(p)]
    return plano


def texto_limpeza(plano):
    """Aviso curto uma vez, sem segredo."""
    if not plano or not plano.get("encerrados"):
        return ""
    return ("Senhor, achei %d cópia(s) minha "
            "duplicada(s) comendo seu PC e encerrei "
            "as extras — fiquei só eu, um Ultron só."
            % len(plano["encerrados"]))
