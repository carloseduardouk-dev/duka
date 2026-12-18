# senha_cofre.py — Ultron v7.3.1 (base v6.9.2)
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


def _colecao_cofre():
    """Colecao padrao do GNOME Keyring, ou None."""
    modulo = _modulo_secretstorage()
    if modulo is None:
        return None
    try:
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


def _salvar_no_cofre(senha, atributos=None, rotulo=None):
    colecao = _colecao_cofre()
    if colecao is None:
        return False
    try:
        if colecao.is_locked():
            colecao.unlock()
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


def _obter_do_cofre(atributos=None):
    colecao = _colecao_cofre()
    if colecao is None:
        return None
    try:
        if colecao.is_locked():
            colecao.unlock()
        for item in _itens_cofre(colecao, atributos):
            segredo = item.get_secret()
            if segredo:
                if isinstance(segredo, bytes):
                    return segredo.decode("utf-8", "replace")
                return str(segredo)
    except Exception:
        return None
    return None


def _apagar_do_cofre(atributos=None):
    colecao = _colecao_cofre()
    if colecao is None:
        return False
    apagou = False
    try:
        if colecao.is_locked():
            colecao.unlock()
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


# ---------------------------------------------------------- API publica --
def salvar_senha(senha, pasta=None):
    """Guarda a senha: cofre do sistema primeiro; sem
    cofre, arquivo 600 cifrado. Devolve (ok, onde,
    mensagem) -- a mensagem nunca contem a senha."""
    senha = str(senha or "")
    if not senha:
        return False, "", (
            "Digita a senha no campo primeiro, Senhor — "
            "campo vazio eu não guardo.")
    if _salvar_no_cofre(senha):
        # Uma copia so: se tinha arquivo antigo, apaga.
        _apagar_arquivo(pasta)
        return True, "cofre", (
            "Senha guardada no cofre do sistema (GNOME "
            "Keyring), Senhor. Instalar pacote e atualizar "
            "o PC agora usam ela sem abrir a janela de "
            "senha. Pra apagar, é só o botão aqui do lado.")
    if _salvar_no_arquivo(senha, pasta):
        return True, "arquivo", (
            "Senha guardada em arquivo local cifrado com "
            "permissão 600 (o cofre do sistema não "
            "respondeu aqui), Senhor. Instalar pacote e "
            "atualizar o PC agora usam ela sem abrir a "
            "janela de senha. Pra apagar, é só o botão "
            "aqui do lado.")
    return False, "", (
        "Não consegui guardar a senha, Senhor — nem o "
        "cofre do sistema nem o arquivo local aceitaram. "
        "Nada ficou guardado; instalar e atualizar "
        "continuam pela janela de senha do sistema.")


def apagar_senha(pasta=None):
    """Apaga dos dois lugares. (ok, mensagem)."""
    do_cofre = _apagar_do_cofre()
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
    """'cofre', 'arquivo' ou '' -- sem tocar no valor."""
    if _tem_no_cofre():
        return "cofre"
    if os.path.exists(_caminho_arquivo(pasta)):
        return "arquivo"
    return ""


def tem_senha_guardada(pasta=None):
    return bool(onde_esta(pasta))


def texto_estado(pasta=None):
    onde = onde_esta(pasta)
    if onde == "cofre":
        return ("Senha guardada: sim, no cofre do sistema "
                "(GNOME Keyring).")
    if onde == "arquivo":
        return ("Senha guardada: sim, em arquivo local "
                "cifrado (permissão 600).")
    return ("Senha guardada: não. Instalar e atualizar "
            "pedem a senha na janela do sistema.")


def obter_senha(pasta=None):
    """Uso interno (sudo -S). Nunca mostrar/registrar."""
    senha = _obter_do_cofre()
    if senha:
        return senha
    return _obter_do_arquivo(pasta)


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
    """(ok, onde, mensagem) — mensagem sem o token."""
    token = str(token or "").strip()
    if not token:
        return False, "", (
            "Cola o token no campo primeiro, Senhor — "
            "campo vazio eu não guardo.")
    if _salvar_no_cofre(token, ATRIBUTOS_COFRE_HA,
                        ROTULO_COFRE_HA):
        _apagar_arquivo(pasta, ARQUIVO_COFRE_HA)
        return True, "cofre", (
            "Token do Home Assistant guardado no cofre "
            "do sistema (GNOME Keyring), Senhor — nunca "
            "no chat, no Diário ou no correio.")
    if _salvar_no_arquivo(token, pasta, ARQUIVO_COFRE_HA):
        return True, "arquivo", (
            "Token do Home Assistant guardado em "
            "arquivo local cifrado com permissão 600 "
            "(o cofre do sistema não respondeu aqui), "
            "Carlos — nunca no chat, no Diário ou no "
            "correio.")
    return False, "", (
        "Não consegui guardar o token, Senhor — nem o "
        "cofre do sistema nem o arquivo local "
        "aceitaram. Nada ficou guardado.")


def obter_token_ha(pasta=None):
    """Uso interno (falar com o HA). Nunca mostrar."""
    token = _obter_do_cofre(ATRIBUTOS_COFRE_HA)
    if token:
        return token
    return _obter_do_arquivo(pasta, ARQUIVO_COFRE_HA) or ""


def apagar_token_ha(pasta=None):
    """Apaga dos dois lugares. (ok, mensagem)."""
    do_cofre = _apagar_do_cofre(ATRIBUTOS_COFRE_HA)
    do_arquivo = _apagar_arquivo(pasta, ARQUIVO_COFRE_HA)
    if do_cofre or do_arquivo:
        return True, (
            "Token do Home Assistant apagado, Senhor. "
            "Pra conectar de novo, gera/cola um token "
            "novo aqui na tela Casa.")
    return True, (
        "Não tinha token do Home Assistant guardado, "
        "Carlos — nada pra apagar.")


def onde_token_ha(pasta=None):
    """'cofre', 'arquivo' ou '' — sem tocar no valor."""
    if _tem_no_cofre(ATRIBUTOS_COFRE_HA):
        return "cofre"
    if os.path.exists(_caminho_arquivo(pasta,
                                       ARQUIVO_COFRE_HA)):
        return "arquivo"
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
    if _salvar_no_cofre(
            valor, atributos,
            "Ultron - conta %s" % servico):
        _apagar_arquivo(pasta, arquivo)
        return True, "cofre"
    if _salvar_no_arquivo(valor, pasta, arquivo):
        return True, "arquivo"
    return False, ""


def obter_segredo_conta(servico, pasta=None):
    """Uso interno. Nunca mostrar."""
    slug = _conta_slug(servico)
    atributos = {"application": "ultron",
                 "tipo": "conta_" + slug}
    valor = _obter_do_cofre(atributos)
    if valor:
        return valor
    return _obter_do_arquivo(
        pasta, "conta_%s.cofre" % slug) or ""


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
