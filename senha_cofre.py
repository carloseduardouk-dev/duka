# senha_cofre.py — DUKA v7.24.4 (base v7.24.3)
# v7.24.4 (ordem do Senhor 20/12 14:13-14:15:
# testar/resolver a camera da sala sozinho, sem
# reiniciar o COMPUTADOR): diagnostico do cofre
# sem valor nenhum (arquivo proprio existe/decifra,
# keyring presente/travado, categoria do destrave,
# token/senha no cofre dele sim/nao) + destrave
# corrigido na causa provavel: senha com newline
# no stdin do daemon, DBUS_SESSION_BUS_ADDRESS/
# XDG_RUNTIME_DIR descobertos da sessao grafica se
# faltarem, prova por is_locked() depois (returncode
# sozinho nao prova nada) e colecao.unlock() com
# prazo em thread se o daemon aceitar mas a colecao
# existente seguir travada. Destravou: migra token
# da casa + senha do PC pro cofre proprio dele.
# Causa raiz provavel do 503: salvar_senha guardava
# SO no keyring e APAGAVA o arquivo proprio — sem
# arquivo nao ha senha legitima pra destravar por
# dentro. Agora o cofre dele e a casa da senha
# (arquivo cifrado 600 primeiro, keyring reserva),
# igual ao token da casa desde a v7.24.1.
# v7.24.1 (ordem do Senhor 20/12 12:27: "o cofre
# e ele entao ele pode usar eu que nao posso usar
# livremente ou quem entrar no PC"): cofre PROPRIO
# do DUKA primeiro — arquivo cifrado 600 amarrado
# a maquina, token so em memoria do processo,
# nunca exibido/logado. Keyring do sistema vira
# reserva: travado, ele tenta destravar POR DENTRO
# com a senha que ja e dele (stdin, nunca argv/
# log/janela), migra o token pro cofre dele sem
# imprimir valor, e registra o uso sem valor.
# Quem sentar no PC continua sem ver/usar livre.
# v7.23.6 (prova real 20/12): cofre do sistema
# travado esperando desbloqueio na tela do PC
# pendurava religacao dos olhos e camera da sala
# pra sempre, sem confissao. Agora toda operacao
# no keyring tem limite de tempo + cooldown: travou,
# cai pro arquivo cifrado/confessa, e a vigia tenta
# de novo depois. Segredo nunca em texto/log.
# v7.3.1: cofre generalizado — token de longa duracao
# do Home Assistant em entrada PROPRIA do chaveiro
# (tipo=token_ha) ou arquivo cifrado 600 separado
# (casa_ha_token.cofre), sem tocar na senha do sistema.
# Mesma regra: so campo mascarado dentro do Ultron,
# nunca chat/Diario/correio/log.
# Senha do sistema guardada a pedido do Carlos, ciente do
# risco (decisao dele na v6.9.2). Do jeito mais seguro que
# da pra fazer neste PC:
# 1) cofre do sistema (GNOME Keyring via secretstorage),
#    se o modulo e o servico estiverem disponiveis;
# 2) sem cofre, arquivo local senha_sistema.cofre com
#    permissao 600 e conteudo cifrado (PBKDF2 + fluxo
#    HMAC-SHA256 + etiqueta de integridade), nunca texto
#    puro legivel. A chave deriva da maquina/usuario, entao
#    o arquivo sozinho nao entrega a senha de bandeja --
#    mas quem pegar o arquivo/cofre desbloqueado pega a
#    chave do PC. Isso esta avisado na tela de Configuracoes.
# A senha so e digitada no campo mascarado de
# Configuracoes > Senha. Nunca no chat, nunca na Conversa,
# no Diario, no correio, em log ou na memoria: este modulo
# nao imprime, nao registra e nao devolve a senha pra tela
# nenhuma -- obter_senha() e so pro uso interno na hora de
# rodar sudo -S (entrada padrao, nunca em argv).
# Sem Qt: testavel sozinho, com pasta temporaria.
import base64
import getpass
import hashlib
import hmac
import json
import os
import re
import secrets
import threading
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_COFRE = "senha_sistema.cofre"
ROTULO_COFRE = "Ultron - senha do sistema"
ATRIBUTOS_COFRE = {"application": "ultron",
                   "tipo": "senha_sistema"}
# v7.3.1: entrada propria pro token do Home Assistant.
ARQUIVO_COFRE_HA = "casa_ha_token.cofre"
ROTULO_COFRE_HA = "Ultron - token Home Assistant"
ATRIBUTOS_COFRE_HA = {"application": "ultron",
                      "tipo": "token_ha"}
_ITERACOES_PBKDF2 = 200000


# ---------------------------------------------------------- cofre do sistema --
def _modulo_secretstorage():
    """Modulo secretstorage, ou None se nao estiver aqui.
    (Testes trocam esta funcao por um cofre falso.)"""
    try:
        import secretstorage
        return secretstorage
    except Exception:
        return None


def _ambiente_sessao(base=None, uid=None,
                     existe=None, proc_dir="/proc"):
    """Ambiente com DBUS/XDG da sessao grafica.

    O DUKA pode subir fora da sessao (autostart/
    supervisor) sem DBUS_SESSION_BUS_ADDRESS nem
    XDG_RUNTIME_DIR — sem eles o secretstorage e o
    gnome-keyring-daemon nao acham o cofre da sessao
    e o destrave falha calado. Descobre so do
    proprio usuario: /run/user/<uid>/bus e, se
    faltar, o ambiente de processo grafico do mesmo
    uid. So essas duas variaveis sao lidas; nenhum
    valor vai pra log/Diario/sala. Devolve (env,
    fontes) com fontes sem valor: presente/
    descoberto/ausente por variavel."""
    existe = existe or os.path.exists
    env = dict(os.environ if base is None else base)
    fontes = {}
    for nome in ("DBUS_SESSION_BUS_ADDRESS",
                 "XDG_RUNTIME_DIR"):
        fontes[nome] = ("presente" if env.get(nome)
                        else "ausente")
    if uid is None:
        try:
            uid = os.getuid()
        except Exception:
            uid = None
    if not env.get("XDG_RUNTIME_DIR") and uid is not None:
        candidato = "/run/user/%d" % uid
        if existe(candidato):
            env["XDG_RUNTIME_DIR"] = candidato
            fontes["XDG_RUNTIME_DIR"] = "descoberto"
    if not env.get("DBUS_SESSION_BUS_ADDRESS"):
        xdg = env.get("XDG_RUNTIME_DIR") or ""
        if xdg and existe(os.path.join(xdg, "bus")):
            env["DBUS_SESSION_BUS_ADDRESS"] = (
                "unix:path=" + os.path.join(xdg, "bus"))
            fontes["DBUS_SESSION_BUS_ADDRESS"] = \
                "descoberto"
    if (not env.get("DBUS_SESSION_BUS_ADDRESS")
            or not env.get("XDG_RUNTIME_DIR")):
        # Ultimo recurso: ambiente de processo grafico
        # do MESMO uid (cinnamon/gnome-session/dbus).
        try:
            pids = [n for n in os.listdir(proc_dir)
                    if n.isdigit()]
        except Exception:
            pids = []
        for pid in pids[:400]:
            if (env.get("DBUS_SESSION_BUS_ADDRESS")
                    and env.get("XDG_RUNTIME_DIR")):
                break
            try:
                if uid is not None and os.stat(
                        os.path.join(proc_dir, pid)
                        ).st_uid != uid:
                    continue
                with open(os.path.join(
                        proc_dir, pid, "comm"),
                        encoding="utf-8",
                        errors="ignore") as f:
                    comm = f.read().strip().lower()
                if not any(m in comm for m in (
                        "cinnamon", "gnome-session",
                        "dbus-daemon", "mate-session",
                        "xfce4-session")):
                    continue
                with open(os.path.join(
                        proc_dir, pid, "environ"),
                        "rb") as f:
                    bruto = f.read(65536)
            except Exception:
                continue
            for parte in bruto.split(b"\0"):
                if b"=" not in parte:
                    continue
                chave, valor = parte.split(b"=", 1)
                chave = chave.decode("utf-8", "ignore")
                if chave in fontes and not env.get(chave):
                    env[chave] = valor.decode(
                        "utf-8", "ignore")
                    fontes[chave] = "descoberto"
    return env, fontes


def _garantir_ambiente_sessao():
    """Preenche no processo so o que faltar (sem
    sobrescrever a sessao real) e devolve o env
    completo pro subprocesso do daemon."""
    env, _fontes = _ambiente_sessao()
    for nome in ("DBUS_SESSION_BUS_ADDRESS",
                 "XDG_RUNTIME_DIR"):
        if env.get(nome) and not os.environ.get(nome):
            os.environ[nome] = env[nome]
    return env


def _colecao_cofre():
    """Colecao padrao do GNOME Keyring, ou None."""
    modulo = _modulo_secretstorage()
    if modulo is None:
        return None
    try:
        _garantir_ambiente_sessao()
        conexao = modulo.dbus_init()
        colecao = modulo.get_default_collection(conexao)
        if colecao is None:
            return None
        return colecao
    except Exception:
        return None


def _itens_cofre(colecao, atributos=None):
    try:
        return list(colecao.search_items(
            atributos or ATRIBUTOS_COFRE))
    except Exception:
        return []


# v7.23.6: keyring travado (unlock esperando na
# tela, sem ninguem no PC) nao pode pendurar quem
# chama. Limite curto + cooldown sem empilhar
# threads travadas.
LIMITE_COFRE_S = 4.0
_COOLDOWN_COFRE_S = 60.0
_cofre_travado_ate = [0.0]


def cofre_travado():
    return time.time() < _cofre_travado_ate[0]


# v7.24.1: destrave interno do keyring, sem janela
# na tela. A senha vem do cofre proprio do DUKA
# (arquivo cifrado) e vai so pelo stdin do
# gnome-keyring-daemon --unlock: nunca argv, log,
# Diario ou tela. Cooldown pra nao martelar.
_COOLDOWN_DESTRAVE_S = 60.0
_ultimo_destrave = [0.0]


def _rodar_destravar(senha, runner=None,
                     ambiente=None):
    """Pede o destrave ao daemon: senha SO pelo
    stdin, COM newline (sem ele o daemon pode ler
    a senha colada no EOF e recusar), nunca argv/
    log/tela. Devolve CATEGORIA, nao prova: quem
    prova e is_locked() depois. Testes trocam."""
    import subprocess
    rodar = runner or subprocess.run
    try:
        proc = rodar(
            ["gnome-keyring-daemon", "--unlock"],
            input=str(senha) + "\n",
            capture_output=True, text=True, timeout=6,
            env=ambiente or _garantir_ambiente_sessao())
        return ("daemon_aceitou"
                if proc.returncode == 0
                else "daemon_recusou")
    except FileNotFoundError:
        return "daemon_ausente"
    except Exception:
        return "daemon_sem_resposta"


def _trava_colecao(colecao, prazo_s=4.0):
    """is_locked() com prazo: True/False, ou None
    se nao respondeu (travado esperando tela)."""
    if colecao is None:
        return None
    caixa = {}

    def _ler():
        try:
            caixa["valor"] = bool(colecao.is_locked())
        except Exception:
            caixa["valor"] = None
    th = threading.Thread(target=_ler, daemon=True,
                          name="duka-cofre-trava")
    th.start()
    th.join(prazo_s)
    if th.is_alive():
        return None
    return caixa.get("valor")


def _tentar_unlock_colecao(colecao, prazo_s=6.0):
    """colecao.unlock() com prazo em thread — so
    chamado quando o daemon ACEITOU a senha mas a
    colecao existente segue travada (daemon novo
    destravado nao destrava a colecao velha). Sem
    prazo viraria janela de senha pendurada na
    tela sem ninguem no PC. Categoria, sem valor."""
    unlock = getattr(colecao, "unlock", None)
    if unlock is None:
        return "unlock_indisponivel"
    caixa = {}

    def _rodar():
        try:
            unlock()
            caixa["ok"] = True
        except Exception:
            caixa["ok"] = False
    th = threading.Thread(target=_rodar, daemon=True,
                          name="duka-cofre-unlock")
    th.start()
    th.join(prazo_s)
    if th.is_alive():
        return "unlock_sem_resposta"
    return ("unlock_ok" if caixa.get("ok")
            else "unlock_recusou")


def _destravar_cofre_interno(pasta=None, forcar=False):
    """Uma tentativa de destrave por dentro, so com
    a senha JA guardada legitimamente no cofre dele
    (arquivo cifrado). Sem arquivo = sem tentativa
    e categoria honesta (nada de chutar senha).
    Devolve dict de categorias/booleanos, sem valor.
    Cooldown no caminho normal; forcar=True so na
    tarefa unica de boot (marcador anti-loop)."""
    resultado = {"tentou": False,
                 "categoria": "nao_tentou",
                 "destravou": False}
    agora = time.time()
    if not forcar and agora - _ultimo_destrave[0] < \
            _COOLDOWN_DESTRAVE_S:
        resultado["categoria"] = "cooldown"
        return resultado
    senha = _obter_do_arquivo(pasta)
    if not senha:
        resultado["categoria"] = (
            "sem_senha_no_cofre_dele")
        return resultado
    _ultimo_destrave[0] = agora
    resultado["tentou"] = True
    categoria = _rodar_destravar(senha)
    if categoria is True:
        categoria = "daemon_aceitou"
    elif categoria is False:
        categoria = "daemon_recusou"
    resultado["categoria"] = str(categoria)
    # Returncode sozinho nao prova: confere a trava
    # da colecao existente numa conexao nova.
    colecao = _colecao_cofre()
    trava = _trava_colecao(colecao)
    if trava is False:
        resultado["destravou"] = True
        resultado["categoria"] = "destravou_daemon"
        _cofre_travado_ate[0] = 0.0
        return resultado
    if categoria == "daemon_aceitou" and colecao is not None:
        categoria_unlock = _tentar_unlock_colecao(colecao)
        resultado["categoria_unlock"] = categoria_unlock
        colecao = _colecao_cofre()
        if _trava_colecao(colecao) is False:
            resultado["destravou"] = True
            resultado["categoria"] = "destravou_unlock"
            _cofre_travado_ate[0] = 0.0
            return resultado
        resultado["categoria"] = (
            "daemon_aceitou_mas_colecao_travada")
    return resultado


def _colecao_destravada(pasta=None):
    """Colecao do keyring pronta pra ler, ou None.
    Travada: tenta o destrave interno do DUKA;
    continua travada = None, SEM abrir janela de
    senha na tela pra quem estiver no PC."""
    colecao = _colecao_cofre()
    if colecao is None:
        return None
    trava = _trava_colecao(colecao)
    if trava is False:
        return colecao
    if trava is None:
        return None
    _destravar_cofre_interno(pasta)
    colecao = _colecao_cofre()
    if colecao is None or \
            _trava_colecao(colecao) is not False:
        return None
    return colecao


def _com_limite_cofre(fn, padrao):
    if cofre_travado():
        return padrao
    resultado = {}

    def _rodar():
        try:
            resultado["valor"] = fn()
        except Exception:
            resultado["valor"] = padrao
    thread = threading.Thread(target=_rodar,
                              daemon=True,
                              name="duka-cofre")
    thread.start()
    thread.join(LIMITE_COFRE_S)
    if thread.is_alive():
        _cofre_travado_ate[0] = \
            time.time() + _COOLDOWN_COFRE_S
        return padrao
    return resultado.get("valor", padrao)


def _salvar_no_cofre(senha, atributos=None, rotulo=None,
                     pasta=None):
    return _com_limite_cofre(
        lambda: _salvar_no_cofre_real(
            senha, atributos, rotulo, pasta), False)


def _salvar_no_cofre_real(senha, atributos=None,
                         rotulo=None, pasta=None):
    colecao = _colecao_destravada(pasta)
    if colecao is None:
        return False
    try:
        for item in _itens_cofre(colecao, atributos):
            try:
                item.delete()
            except Exception:
                pass
        colecao.create_item(
            rotulo or ROTULO_COFRE,
            dict(atributos or ATRIBUTOS_COFRE),
            senha.encode("utf-8"), replace=True)
        return True
    except Exception:
        return False


def _obter_do_cofre(atributos=None, pasta=None):
    return _com_limite_cofre(
        lambda: _obter_do_cofre_real(atributos, pasta),
        None)


def _obter_do_cofre_real(atributos=None, pasta=None):
    colecao = _colecao_destravada(pasta)
    if colecao is None:
        return None
    try:
        for item in _itens_cofre(colecao, atributos):
            segredo = item.get_secret()
            if segredo:
                if isinstance(segredo, bytes):
                    return segredo.decode("utf-8", "replace")
                return str(segredo)
    except Exception:
        return None
    return None


def _apagar_do_cofre(atributos=None, pasta=None):
    return _com_limite_cofre(
        lambda: _apagar_do_cofre_real(atributos, pasta),
        False)


def _apagar_do_cofre_real(atributos=None, pasta=None):
    colecao = _colecao_destravada(pasta)
    if colecao is None:
        return False
    apagou = False
    try:
        for item in _itens_cofre(colecao, atributos):
            try:
                item.delete()
                apagou = True
            except Exception:
                pass
    except Exception:
        return False
    return apagou


def _tem_no_cofre(atributos=None):
    return _com_limite_cofre(
        lambda: _tem_no_cofre_real(atributos), False)


def _tem_no_cofre_real(atributos=None):
    colecao = _colecao_cofre()
    if colecao is None:
        return False
    return bool(_itens_cofre(colecao, atributos))


# ---------------------------------------------------------- arquivo cifrado --
def _caminho_arquivo(pasta=None, arquivo=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        arquivo or ARQUIVO_COFRE)


def _material_maquina():
    """Amarra a cifra a esta maquina e a este usuario.
    Nao e segredo forte (machine-id e legivel no PC), e
    por isso o aviso na tela e honesto; mas o arquivo
    copiado pra outro lugar nao abre sozinho."""
    partes = []
    for caminho in ("/etc/machine-id",
                    "/var/lib/dbus/machine-id"):
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                valor = f.read().strip()
            if valor:
                partes.append(valor)
                break
        except Exception:
            pass
    try:
        partes.append(getpass.getuser())
    except Exception:
        pass
    partes.append(os.path.expanduser("~"))
    return "|".join(partes).encode("utf-8")


def _chave(salt):
    return hashlib.pbkdf2_hmac(
        "sha256", _material_maquina(), salt,
        _ITERACOES_PBKDF2, dklen=32)


def _fluxo(chave, nonce, tamanho):
    saida = b""
    contador = 0
    while len(saida) < tamanho:
        saida += hmac.new(
            chave, nonce + contador.to_bytes(4, "big"),
            hashlib.sha256).digest()
        contador += 1
    return saida[:tamanho]


def _cifrar(senha):
    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(16)
    chave = _chave(salt)
    puro = senha.encode("utf-8")
    fluxo = _fluxo(chave, nonce, len(puro))
    cifrado = bytes(a ^ b for a, b in zip(puro, fluxo))
    etiqueta = hmac.new(
        chave, b"ultron-senha-v1" + nonce + cifrado,
        hashlib.sha256).digest()
    return {
        "v": 1,
        "salt": base64.b64encode(salt).decode("ascii"),
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "dados": base64.b64encode(cifrado).decode("ascii"),
        "tag": base64.b64encode(etiqueta).decode("ascii"),
    }


def _decifrar(registro):
    try:
        salt = base64.b64decode(registro["salt"])
        nonce = base64.b64decode(registro["nonce"])
        cifrado = base64.b64decode(registro["dados"])
        etiqueta = base64.b64decode(registro["tag"])
    except Exception:
        return None
    chave = _chave(salt)
    esperada = hmac.new(
        chave, b"ultron-senha-v1" + nonce + cifrado,
        hashlib.sha256).digest()
    if not hmac.compare_digest(etiqueta, esperada):
        return None
    fluxo = _fluxo(chave, nonce, len(cifrado))
    puro = bytes(a ^ b for a, b in zip(cifrado, fluxo))
    try:
        return puro.decode("utf-8")
    except Exception:
        return None


def _salvar_no_arquivo(senha, pasta=None, arquivo=None):
    caminho = _caminho_arquivo(pasta, arquivo)
    conteudo = json.dumps(_cifrar(senha)).encode("utf-8")
    try:
        fd = os.open(caminho,
                     os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                     0o600)
        try:
            os.fchmod(fd, 0o600)
            os.write(fd, conteudo)
        finally:
            os.close(fd)
        os.chmod(caminho, 0o600)
        return True
    except Exception:
        return False


def _obter_do_arquivo(pasta=None, arquivo=None):
    caminho = _caminho_arquivo(pasta, arquivo)
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            registro = json.load(f)
    except Exception:
        return None
    if not isinstance(registro, dict):
        return None
    return _decifrar(registro)


def _apagar_arquivo(pasta=None, arquivo=None):
    caminho = _caminho_arquivo(pasta, arquivo)
    if not os.path.exists(caminho):
        return False
    try:
        # Sobrescreve antes de apagar (melhor esforco).
        tamanho = os.path.getsize(caminho)
        fd = os.open(caminho, os.O_WRONLY)
        try:
            os.write(fd, b"\x00" * max(tamanho, 1))
            os.fsync(fd)
        finally:
            os.close(fd)
    except Exception:
        pass
    try:
        os.remove(caminho)
        return True
    except Exception:
        return False


# v7.24.1: uso interno registrado SEM valor —
# estado 600 com finalidade/hora (1x/hora por
# finalidade) + linha no Diario compartilhado.
_ARQUIVO_USO = "cofre_uso_interno.json"


def registrar_uso_interno(finalidade, pasta=None):
    finalidade = " ".join(
        str(finalidade or "uso interno").split())[:80]
    caminho = os.path.join(pasta or PASTA_ULTRON,
                           _ARQUIVO_USO)
    agora = time.time()
    estado = {}
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f) or {}
    except Exception:
        estado = {}
    if agora - float(estado.get(finalidade) or 0) \
            < 3600:
        return False
    estado[finalidade] = agora
    try:
        fd = os.open(caminho,
                     os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        try:
            os.fchmod(fd, 0o600)
            os.write(fd, json.dumps(
                estado).encode("utf-8"))
        finally:
            os.close(fd)
    except Exception:
        pass
    try:
        import diario_compartilhado as _dc
        _dc.registrar(
            "Cofre do DUKA",
            "Usei o token da casa por dentro, "
            "Senhor (%s) — valor nunca sai do meu "
            "processo." % finalidade,
            fonte="duka", pasta=pasta)
    except Exception:
        pass
    return True


def estado_cofre(pasta=None):
    """Estado sem valor, pra saude da porta."""
    return {
        "token_casa_cofre_duka": os.path.exists(
            _caminho_arquivo(pasta, ARQUIVO_COFRE_HA)),
        "senha_cofre_duka": os.path.exists(
            _caminho_arquivo(pasta)),
        "keyring_cooldown": cofre_travado(),
        "ultimo_diagnostico": dict(
            _ultimo_diagnostico[0]),
    }


# v7.24.4: ultimo diagnostico (categorias/booleanos,
# nunca valor) pra saude/resumo sem reler o keyring.
_ultimo_diagnostico = [{}]


def _ler_item_colecao(colecao, atributos):
    """Valor de um item da colecao JA destravada,
    uso interno. None se nao tem/nao leu."""
    try:
        for item in _itens_cofre(colecao, atributos):
            segredo = item.get_secret()
            if segredo:
                if isinstance(segredo, bytes):
                    return segredo.decode(
                        "utf-8", "replace")
                return str(segredo)
    except Exception:
        return None
    return None


def _diagnosticar_real(pasta=None, forcar=False):
    diag = {}
    caminho_senha = _caminho_arquivo(pasta)
    caminho_token = _caminho_arquivo(
        pasta, ARQUIVO_COFRE_HA)
    diag["arquivo_senha_existe"] = os.path.exists(
        caminho_senha)
    diag["arquivo_senha_decifra"] = bool(
        _obter_do_arquivo(pasta))
    diag["token_casa_cofre_duka"] = os.path.exists(
        caminho_token)
    diag["token_casa_decifra"] = bool(
        _obter_do_arquivo(pasta, ARQUIVO_COFRE_HA))
    diag["senha_pc_cofre_duka"] = \
        diag["arquivo_senha_existe"]
    _env, fontes = _ambiente_sessao()
    diag["ambiente_dbus"] = fontes[
        "DBUS_SESSION_BUS_ADDRESS"]
    diag["ambiente_xdg"] = fontes["XDG_RUNTIME_DIR"]
    colecao = _colecao_cofre()
    diag["keyring_presente"] = colecao is not None
    trava_antes = _trava_colecao(colecao)
    diag["keyring_travado_antes"] = trava_antes
    diag["destrave_categoria"] = "nao_precisou"
    diag["destravou"] = trava_antes is False
    if trava_antes is True:
        resultado = _destravar_cofre_interno(
            pasta, forcar=forcar)
        diag["destrave_categoria"] = resultado.get(
            "categoria", "")
        if resultado.get("categoria_unlock"):
            diag["destrave_categoria_unlock"] = \
                resultado["categoria_unlock"]
        diag["destravou"] = bool(
            resultado.get("destravou"))
        colecao = _colecao_cofre()
    elif trava_antes is None and colecao is not None:
        diag["destrave_categoria"] = \
            "keyring_sem_resposta"
    trava_depois = _trava_colecao(colecao)
    diag["keyring_travado_depois"] = trava_depois
    diag["migrou_token_casa"] = False
    diag["migrou_senha_pc"] = False
    if trava_depois is False and colecao is not None:
        # Destravado: migra pro cofre dele o que
        # ainda so mora no keyring, sem imprimir.
        if not diag["token_casa_decifra"]:
            token = _ler_item_colecao(
                colecao, ATRIBUTOS_COFRE_HA)
            if token and _salvar_no_arquivo(
                    token, pasta, ARQUIVO_COFRE_HA):
                diag["migrou_token_casa"] = True
        if not diag["arquivo_senha_decifra"]:
            senha = _ler_item_colecao(
                colecao, ATRIBUTOS_COFRE)
            if senha and _salvar_no_arquivo(
                    senha, pasta):
                diag["migrou_senha_pc"] = True
        diag["token_casa_cofre_duka"] = os.path.exists(
            caminho_token)
        diag["token_casa_decifra"] = bool(
            _obter_do_arquivo(pasta, ARQUIVO_COFRE_HA))
        diag["senha_pc_cofre_duka"] = os.path.exists(
            caminho_senha)
        diag["arquivo_senha_decifra"] = bool(
            _obter_do_arquivo(pasta))
        if diag["migrou_token_casa"] or \
                diag["migrou_senha_pc"]:
            registrar_uso_interno(
                "migracao do cofre do sistema", pasta)
    return diag


def diagnosticar_e_destravar(pasta=None, forcar=False,
                             prazo_s=25.0):
    """Diagnostico + destrave + migracao, com prazo
    total e SEM valor de segredo em lugar nenhum:
    so booleanos e categorias. Keyring pendurado
    vira categoria, nunca trava quem chamou."""
    caixa = {}

    def _rodar():
        try:
            caixa["diag"] = _diagnosticar_real(
                pasta, forcar=forcar)
        except Exception:
            caixa["diag"] = {
                "destrave_categoria": "erro_interno",
                "destravou": False}
    th = threading.Thread(target=_rodar, daemon=True,
                          name="duka-cofre-diag")
    th.start()
    th.join(prazo_s)
    if th.is_alive():
        diag = {"destrave_categoria":
                "diagnostico_sem_resposta",
                "destravou": False}
    else:
        diag = caixa.get("diag") or {
            "destrave_categoria": "erro_interno",
            "destravou": False}
    _ultimo_diagnostico[0] = dict(diag)
    return diag


# ---------------------------------------------------------- API publica --
def salvar_senha(senha, pasta=None):
    """Guarda a senha no cofre PROPRIO do DUKA
    primeiro (arquivo cifrado 600); keyring vira
    reserva. Devolve (ok, onde, mensagem) -- a
    mensagem nunca contem a senha.
    v7.24.4: antes guardava SO no keyring e apagava
    o arquivo — ai, com o keyring travado e o
    Senhor longe, nao havia senha legitima pra
    destravar por dentro (camera da sala 503)."""
    senha = str(senha or "")
    if not senha:
        return False, "", (
            "Digita a senha no campo primeiro, Senhor — "
            "campo vazio eu não guardo.")
    if _salvar_no_arquivo(senha, pasta):
        _salvar_no_cofre(senha, pasta=pasta)
        return True, "arquivo", (
            "Senha guardada no meu cofre, Senhor "
            "(arquivo cifrado, só eu uso por dentro). "
            "Instalar pacote, atualizar o PC e "
            "destravar o cofre do sistema agora usam "
            "ela sem abrir a janela de senha. Pra "
            "apagar, é só o botão aqui do lado.")
    if _salvar_no_cofre(senha, pasta=pasta):
        return True, "cofre", (
            "Senha guardada no cofre do sistema (GNOME "
            "Keyring), Senhor — meu arquivo cifrado "
            "não aceitou aqui. Pra apagar, é só o "
            "botão aqui do lado.")
    return False, "", (
        "Não consegui guardar a senha, Senhor — nem o "
        "meu cofre nem o do sistema aceitaram. "
        "Nada ficou guardado; instalar e atualizar "
        "continuam pela janela de senha do sistema.")


def apagar_senha(pasta=None):
    """Apaga dos dois lugares. (ok, mensagem)."""
    do_cofre = _apagar_do_cofre(pasta=pasta)
    do_arquivo = _apagar_arquivo(pasta)
    if do_cofre or do_arquivo:
        return True, (
            "Senha guardada apagada, Senhor. Daqui pra "
            "frente, instalar pacote e atualizar o PC "
            "voltam a pedir a senha na janela do sistema.")
    return True, (
        "Não tinha senha guardada, Senhor — nada pra "
        "apagar. Instalar e atualizar pedem a senha na "
        "janela do sistema, como antes.")


def onde_esta(pasta=None):
    """'arquivo' (cofre do DUKA), 'cofre' ou ''."""
    if os.path.exists(_caminho_arquivo(pasta)):
        return "arquivo"
    if _tem_no_cofre():
        return "cofre"
    return ""


def tem_senha_guardada(pasta=None):
    return bool(onde_esta(pasta))


def texto_estado(pasta=None):
    onde = onde_esta(pasta)
    if onde == "arquivo":
        return ("Senha guardada: sim, no cofre do "
                "DUKA (arquivo cifrado, permissão 600).")
    if onde == "cofre":
        return ("Senha guardada: sim, só no cofre do "
                "sistema (GNOME Keyring) — ainda não "
                "migrou pro meu cofre.")
    return ("Senha guardada: não. Instalar e atualizar "
            "pedem a senha na janela do sistema.")


def obter_senha(pasta=None):
    """Uso interno (sudo -S). Nunca mostrar/registrar.
    v7.24.1: cofre do DUKA primeiro; vindo do
    keyring, migra pra dentro sem imprimir."""
    senha = _obter_do_arquivo(pasta)
    if senha:
        return senha
    senha = _obter_do_cofre(pasta=pasta)
    if senha:
        _salvar_no_arquivo(senha, pasta)
    return senha


def limpar_saida(texto, senha=None):
    """Tira a senha de qualquer saida antes de ela virar
    mensagem/log (defesa em profundidade)."""
    texto = str(texto or "")
    if senha:
        texto = texto.replace(senha, "[senha removida]")
    return texto


_RE_SENHA_ERRADA = re.compile(
    r"(sorry, try again|incorrect password|"
    r"senha incorreta|senha errada|"
    r"authentication failure|falha de autenticacao|"
    r"no password was provided|"
    r"a password is required)",
    re.IGNORECASE)


def parece_senha_errada(saida, erro):
    texto = "%s\n%s" % (erro or "", saida or "")
    # Sem acento pra casar "autenticação" tambem.
    import unicodedata
    texto = "".join(
        c for c in unicodedata.normalize("NFKD", texto)
        if not unicodedata.combining(c))
    return bool(_RE_SENHA_ERRADA.search(texto))


def texto_senha_errada(o_que="fazer isso"):
    return (
        "Não consegui %s sozinho agora, Senhor — "
        "confere Configurações → Senha aqui no PC "
        "quando puder. O resto eu sigo tocando; "
        "nada foi mexido." % o_que)


# ------------------------------------------------- token Home Assistant --
# v7.3.1: mesma protecao da senha, entrada/arquivo
# proprios. O token so entra pelo campo mascarado da
# tela Casa e so sai pra falar com o HA na rede local.
def salvar_token_ha(token, pasta=None):
    """(ok, onde, mensagem) — mensagem sem o token.
    v7.24.1: cofre proprio do DUKA (arquivo cifrado
    600) e a casa do token; keyring e reserva."""
    token = str(token or "").strip()
    if not token:
        return False, "", (
            "Cola o token no campo primeiro, Senhor — "
            "campo vazio eu não guardo.")
    if _salvar_no_arquivo(token, pasta, ARQUIVO_COFRE_HA):
        _salvar_no_cofre(token, ATRIBUTOS_COFRE_HA,
                         ROTULO_COFRE_HA, pasta=pasta)
        return True, "arquivo", (
            "Token do Home Assistant guardado no meu "
            "cofre, Senhor (arquivo cifrado, só eu uso "
            "por dentro) — nunca no chat, no Diário "
            "ou no correio.")
    if _salvar_no_cofre(token, ATRIBUTOS_COFRE_HA,
                        ROTULO_COFRE_HA, pasta=pasta):
        return True, "cofre", (
            "Token do Home Assistant guardado no cofre "
            "do sistema (GNOME Keyring), Senhor — nunca "
            "no chat, no Diário ou no correio.")
    return False, "", (
        "Não consegui guardar o token, Senhor — nem o "
        "meu cofre nem o do sistema aceitaram. "
        "Nada ficou guardado.")


def obter_token_ha(pasta=None,
                   finalidade="camera da casa"):
    """Uso interno (falar com o HA). Nunca mostrar.
    v7.24.1: cofre do DUKA primeiro, sem depender
    de desbloqueio na tela; keyring travado ele
    tenta destravar por dentro e migra o token
    pra dentro sem imprimir valor."""
    token = _obter_do_arquivo(pasta, ARQUIVO_COFRE_HA)
    if not token:
        # Cofre generico da Conversa tambem e dele:
        # token colado la migra pra dentro igual.
        try:
            import segredo_conversa as _seg
            token = _seg.obter_valor_guardado(
                "home_assistant", pasta) or None
        except Exception:
            token = None
    if not token:
        token = _obter_do_cofre(ATRIBUTOS_COFRE_HA,
                                pasta=pasta)
    if token and not os.path.exists(
            _caminho_arquivo(pasta, ARQUIVO_COFRE_HA)):
        _salvar_no_arquivo(token, pasta,
                           ARQUIVO_COFRE_HA)
    if token:
        registrar_uso_interno(finalidade, pasta)
        return token
    return ""


def apagar_token_ha(pasta=None):
    """Apaga dos dois lugares. (ok, mensagem)."""
    do_cofre = _apagar_do_cofre(ATRIBUTOS_COFRE_HA,
                                pasta=pasta)
    do_arquivo = _apagar_arquivo(pasta, ARQUIVO_COFRE_HA)
    if do_cofre or do_arquivo:
        return True, (
            "Token do Home Assistant apagado, Senhor. "
            "Pra conectar de novo, gera/cola um token "
            "novo aqui na tela Casa.")
    return True, (
        "Não tinha token do Home Assistant guardado, "
        "Senhor — nada pra apagar.")


def onde_token_ha(pasta=None):
    """'arquivo' (cofre do DUKA), 'cofre' ou ''."""
    if os.path.exists(_caminho_arquivo(pasta,
                                       ARQUIVO_COFRE_HA)):
        return "arquivo"
    if _tem_no_cofre(ATRIBUTOS_COFRE_HA):
        return "cofre"
    return ""


def tem_token_ha(pasta=None):
    return bool(onde_token_ha(pasta))


# ------------------------------------------------- segredo de conta (generico) --
# v7.12.2: e-mail+senha de conta (Gmail etc.) no
# cofre, entrada propria por servico. So campo
# mascarado no PC; nunca Telegram/print/log.
def _conta_slug(servico):
    slug = re.sub(r"[^a-z0-9]+", "_",
                  str(servico or "conta").lower())
    return slug.strip("_") or "conta"


def salvar_segredo_conta(servico, valor,
                         pasta=None):
    """(ok, onde) sem o valor em texto nenhum."""
    valor = str(valor or "")
    if not valor:
        return False, ""
    slug = _conta_slug(servico)
    atributos = {"application": "ultron",
                 "tipo": "conta_" + slug}
    arquivo = "conta_%s.cofre" % slug
    if _salvar_no_arquivo(valor, pasta, arquivo):
        _salvar_no_cofre(
            valor, atributos,
            "Ultron - conta %s" % servico, pasta=pasta)
        return True, "arquivo"
    if _salvar_no_cofre(
            valor, atributos,
            "Ultron - conta %s" % servico, pasta=pasta):
        return True, "cofre"
    return False, ""


def obter_segredo_conta_keyring(servico, pasta=None):
    """So a reserva do keyring do sistema, sem ler
    nem gravar o arquivo proprio. Uso interno:
    token antigo dos olhos que a casa conhece pode
    morar so aqui se o arquivo se perdeu com o
    cofre travado (v7.24.5). Nunca mostrar."""
    slug = _conta_slug(servico)
    atributos = {"application": "ultron",
                 "tipo": "conta_" + slug}
    return _obter_do_cofre(atributos, pasta=pasta)


def obter_segredo_conta(servico, pasta=None):
    """Uso interno. Nunca mostrar."""
    slug = _conta_slug(servico)
    atributos = {"application": "ultron",
                 "tipo": "conta_" + slug}
    arquivo = "conta_%s.cofre" % slug
    valor = _obter_do_arquivo(pasta, arquivo)
    if valor:
        return valor
    valor = _obter_do_cofre(atributos, pasta=pasta)
    if valor:
        _salvar_no_arquivo(valor, pasta, arquivo)
        return valor
    return ""


# --------------------------------- governo silencioso do PC --
# v7.16.1 (ordem do Senhor 17/12 21:21): "quem
# governa o PC e ele" — Ultron usa a senha do
# cofre em silencio nas rotinas autorizadas
# (sudo/pacote/config dentro dos freios), nunca
# pede pra digitar no chat/Telegram, nunca
# revela/loga. Faltando/errada: UM aviso curto
# so na tela local, e segue o resto.
_ARQUIVO_AVISO_SENHA = "senha_aviso_estado.json"


def _aviso_senha_hoje(pasta=None):
    import json as _json
    import time as _time
    caminho = os.path.join(
        pasta or PASTA_ULTRON, _ARQUIVO_AVISO_SENHA)
    dia = _time.strftime("%Y-%m-%d")
    try:
        with open(caminho, encoding="utf-8") as f:
            if (_json.load(f) or {}).get("dia") == dia:
                return False
    except Exception:
        pass
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            _json.dump({"dia": dia}, f)
    except Exception:
        pass
    return True


def rodar_sudo_silencioso(comando, pasta=None,
                          executor=None, timeout=120):
    """Roda `sudo -S comando` com a senha do cofre
    pela entrada padrao, em silencio. Devolve
    (ok, saida_limpa, aviso_local). aviso_local so
    vem uma vez por dia e e pra TELA LOCAL — quem
    chama nunca manda pro Telegram/chat. Sem
    senha/errada: nao pede nada, nao insiste."""
    senha = obter_senha(pasta)
    if not senha:
        aviso = ("Não consegui fazer isso sozinho "
                 "agora, Senhor — confere "
                 "Configurações → Senha aqui no PC "
                 "quando puder. O resto eu sigo "
                 "tocando.") \
            if _aviso_senha_hoje(pasta) else ""
        return False, "", aviso
    if executor is None:
        def executor(cmd, entrada):
            import subprocess
            proc = subprocess.run(
                ["sudo", "-S", "-p", ""] + list(cmd),
                input=entrada, capture_output=True,
                text=True, timeout=timeout)
            return (proc.returncode, proc.stdout or "",
                    proc.stderr or "")
    try:
        rc, saida, erro = executor(
            list(comando), senha + "\n")
    except Exception as exc:
        return False, "", ""
    saida = limpar_saida(saida, senha)
    erro = limpar_saida(erro, senha)
    if rc == 0:
        return True, saida, ""
    if parece_senha_errada(saida, erro):
        aviso = ("Não consegui fazer isso sozinho "
                 "agora, Senhor — confere "
                 "Configurações → Senha aqui no PC "
                 "quando puder. O resto eu sigo "
                 "tocando.") \
            if _aviso_senha_hoje(pasta) else ""
        return False, saida, aviso
    return False, (saida + "\n" + erro).strip(), ""
