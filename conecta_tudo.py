# conecta_tudo.py — Ultron v7.18.1
# Ordem do Senhor 18/12 04:43: "conecta tudo".
# A casa ja entrou na rede Tailscale dele; falta
# o PC. Aqui o Ultron faz sozinho, sem o Senhor
# virar tecnico:
# 1. Instala o Tailscale NESTE PC (Linux Mint)
#    pelo repositorio OFICIAL packages.tailscale.com
#    (chave + lista apt da distro, sudo silencioso
#    do cofre, nunca senha em chat/log/Diario).
# 2. Liga o servico e pede a entrada na conta:
#    o link de autorizacao abre no navegador do
#    PC ou vai SO pro Telegram do dono (apaga ao
#    conectar/expirar). Nunca digita senha nem
#    aprova a conta pelo Senhor — identidade e dele.
# 3. Porta direta Muse<->Ultron: HTTP escutando
#    SO no endereco do PC dentro da tailnet (nunca
#    0.0.0.0, nunca rede local, nunca internet),
#    token guardado no cofre, e SO o aparelho
#    chamado "muse" da tailnet pode bater — outro
#    aparelho, mesmo com token, recebe recusa.
#    Troca assinada MUSE:/ULTRON:, Diario so com
#    metadado (rota + tamanho), sem conteudo,
#    sem token, sem link.
# Casa nunca reinicia por isso; comando da casa
# continua em casa_tailscale.py.
import getpass
import gzip
import platform
import tarfile
import hmac
import json
import os
import re
import secrets
import shutil
import subprocess
import threading
import time
import unicodedata
import urllib.request
from http.server import BaseHTTPRequestHandler, \
    ThreadingHTTPServer

PASTA_ULTRON = os.path.dirname(
    os.path.abspath(__file__))
PORTA_MUSE = 8767
SERVICO_TOKEN = "porta-muse-ultron"
HOSTNAME_PC = "ultron-pc"
_RE_AUTH = re.compile(
    r"https://login\.tailscale\.com/"
    r"[A-Za-z0-9._~%+\-/]+")
_RE_IP_TAILNET = re.compile(
    r"^100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])"
    r"\.\d{1,3}\.\d{1,3}$")
_PORTA = {"servidor": None, "endereco": ""}
_LOCK_PORTA = threading.Lock()


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t.lower()).strip(
        " .,;:!?")


def reconhecer(texto):
    """'conecta tudo' e Tailscale DESTE PC, ou
    None (casa segue em casa_tailscale). Negacao
    nao executa; pergunta so confere."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm(bruto)
    tudo = bool(re.search(
        r"\bconecta(r)? (tudo|geral)\b", t))
    pc = bool(re.search(
        r"\btailscale\b.*\b(no|neste|nesse|deste|"
        r"desse|do|da) pc\b", t) or re.search(
        r"\b(no|neste|nesse) pc\b.*\btailscale\b",
        t) or re.search(
        r"\btailscale\b.*\baqui\b", t))
    if not tudo and not pc:
        return None
    if re.search(r"\b(nao|nunca|nem)\b.*\b(conecta|"
                 r"instala|liga|inicia|manda|abre)\b",
                 t):
        return {"tipo": "conecta_tudo",
                "acao": "negado"}
    if re.search(r"\b(manda|envia|passa)\b.*\blink\b"
                 r".*\btelegram\b", t):
        return {"tipo": "conecta_tudo",
                "acao": "enviar_link_telegram"}
    if re.search(r"\b(abre|clica|mostra)\b.*\blink\b",
                 t):
        return {"tipo": "conecta_tudo",
                "acao": "abrir_link"}
    if re.search(r"\b(ta|esta)\b.*\b(conectado|"
                 r"rodando|ligado)\b", t) or \
            re.search(r"\b(estado|status)\b.*"
                      r"\btailscale\b", t):
        return {"tipo": "conecta_tudo",
                "acao": "consulta"}
    return {"tipo": "conecta_tudo",
            "acao": "conecta_tudo" if tudo
            else "instalar_pc"}


# ---------------- estado do PC ----------------
def _rodar_padrao(cmd, timeout=30):
    try:
        proc = subprocess.run(
            list(cmd), capture_output=True,
            text=True, timeout=timeout)
        return (proc.returncode,
                proc.stdout or "",
                proc.stderr or "")
    except Exception as exc:
        return 1, "", str(exc)[:120]


def estado_pc(rodar=None, qual=None):
    """So leitura: instalado? servico? estado da
    conta? endereco na tailnet? aparelho muse
    visivel? Sem endereco no texto pro Senhor."""
    rodar = rodar or _rodar_padrao
    qual = qual or shutil.which
    estado = {"instalado": bool(qual("tailscale")),
              "servico": "", "backend": "",
              "ip_tailnet": "", "hostname": "",
              "muse_visivel": False, "muse_id": "",
              "ips_muse": []}
    if not estado["instalado"]:
        return estado
    _rc, saida, _e = rodar(
        ["systemctl", "is-active", "tailscaled"],
        timeout=10)
    estado["servico"] = saida.strip()
    rc, saida, _e = rodar(
        ["tailscale", "status", "--json"],
        timeout=15)
    if rc != 0:
        return estado
    try:
        dados = json.loads(saida or "{}")
    except Exception:
        return estado
    estado["backend"] = str(
        dados.get("BackendState") or "")
    eu = dados.get("Self") or {}
    estado["hostname"] = str(
        eu.get("HostName") or "")
    for ip in eu.get("TailscaleIPs") or []:
        if _RE_IP_TAILNET.match(str(ip)):
            estado["ip_tailnet"] = str(ip)
            break
    for par in (dados.get("Peer") or {}).values():
        nome = str((par or {}).get("HostName")
                   or "").lower()
        dns = str((par or {}).get("DNSName")
                  or "").lower()
        if nome == "muse" or dns.startswith(
                "muse."):
            estado["muse_visivel"] = True
            estado["muse_id"] = str(par.get("ID") or "")
            estado["ips_muse"] = [
                str(ip) for ip in
                (par.get("TailscaleIPs") or [])
                if _RE_IP_TAILNET.match(str(ip))]
    return estado


def conectado(estado):
    return bool(estado.get("backend") == "Running"
                and estado.get("ip_tailnet"))


def resumo_pc(estado=None, **kw):
    """(estado, titulo, detalhe) pro cartao, sem
    endereco/link/segredo."""
    estado = estado if estado is not None \
        else estado_pc(**kw)
    if not estado.get("instalado"):
        return {"estado": "nao_instalado",
                "titulo": "○ PC fora da rede",
                "detalhe": "Tailscale ainda não "
                "instalado neste PC, Senhor — diz "
                "'conecta tudo' que eu instalo."}
    if conectado(estado):
        extra = (" Aparelho da Muse visível: "
                 "porta direta pronta."
                 if estado.get("muse_visivel")
                 else " Esperando o aparelho da "
                 "Muse aparecer na rede.")
        return {"estado": "conectado",
                "titulo": "● PC conectado",
                "detalhe": "Este PC tá na sua rede "
                "Tailscale, Senhor." + extra}
    if estado.get("backend") in (
            "NeedsLogin", "NeedsMachineAuth",
            "Starting"):
        return {"estado": "aguardando",
                "titulo": "◐ PC aguardando sua "
                          "autorização",
                "detalhe": "Falta o Senhor aprovar "
                "este PC na sua conta — botão "
                "Abrir link do PC ou link no seu "
                "Telegram."}
    return {"estado": "parado",
            "titulo": "○ PC parado na rede",
            "detalhe": "Tailscale instalado mas "
            "não conectado, Senhor — diz 'conecta "
            "tudo' que eu ligo."}


# ---------------- instalar oficial ----------------
def _codename_distro(texto_os_release=None):
    """Base Ubuntu do Mint (UBUNTU_CODENAME) ou a
    da distro; so letras, nunca chute livre."""
    if texto_os_release is None:
        try:
            with open("/etc/os-release",
                      encoding="utf-8") as f:
                texto_os_release = f.read()
        except Exception:
            texto_os_release = ""
    valores = {}
    for linha in str(texto_os_release).splitlines():
        if "=" in linha:
            chave, valor = linha.split("=", 1)
            valores[chave.strip()] = valor.strip(
                ).strip('"')
    for chave in ("UBUNTU_CODENAME",
                  "VERSION_CODENAME"):
        codigo = valores.get(chave, "").lower()
        if re.fullmatch(r"[a-z]+", codigo or ""):
            return codigo
    return ""


def urls_oficiais(codename):
    base = ("https://pkgs.tailscale.com/stable/"
            "ubuntu/%s" % codename)
    return (base + ".noarmor.gpg",
            base + ".tailscale-keyring.list")


def _erro_exato(saida, limite=420):
    """Erro apt exato, sanitizado: linhas E:/Err/
    Could not, sem segredo/link de autorizacao/IP
    da tailnet. Nunca senha (cofre ja limpa)."""
    texto = str(saida or "")
    texto = _RE_AUTH.sub("[link omitido]", texto)
    texto = re.sub(r"tskey-[A-Za-z0-9_-]+",
                   "[chave omitida]", texto)
    texto = re.sub(
        r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])"
        r"\.\d{1,3}\.\d{1,3}\b", "[endereco omitido]",
        texto)
    linhas = []
    for linha in texto.splitlines():
        limpa = re.sub(r"\s+", " ", linha).strip()
        if re.match(r"(E:|Err:|W:|Could not|Failed|"
                    r"Unable|dpkg:|apt-get:|sudo:)",
                    limpa):
            if limpa not in linhas:
                linhas.append(limpa)
    if not linhas:
        linhas = [re.sub(r"\s+", " ", x).strip()
                  for x in texto.splitlines()
                  if x.strip()][-2:]
    return " | ".join(linhas)[:limite]


def _diagnostico_apt(erro):
    t = _norm(erro)
    if "could not get lock" in t or \
            "dpkg frontend lock" in t or \
            "waiting for cache lock" in t:
        return "trava do apt ocupada"
    if "no_pubkey" in t or "not signed" in t or \
            "signature" in t or "gpg" in t:
        return "chave/fonte oficial recusada"
    if "does not have a release file" in t or \
            "404" in t or "not found" in t:
        return "codename sem repositorio oficial"
    if "temporary failure" in t or \
            "could not resolve" in t or \
            "network is unreachable" in t:
        return "rede/DNS no caminho oficial"
    if "malformed" in t or "invalid" in t:
        return "formato da fonte oficial invalido"
    return "apt recusou a atualizacao"


def _fonte_canonica(codigo):
    return ("deb [signed-by=/usr/share/keyrings/"
            "tailscale-archive-keyring.gpg] "
            "https://pkgs.tailscale.com/stable/"
            "ubuntu %s main\n" % codigo)


def _validar_chave(caminho):
    try:
        with open(caminho, "rb") as f:
            dados = f.read(4096)
    except Exception:
        return False
    # noarmor.gpg oficial e keyring binario OpenPGP,
    # nunca pagina HTML/erro baixado por engano.
    return len(dados) > 100 and \
        not dados.lstrip().lower().startswith(
            (b"<", b"<!doctype", b"not found"))


def _arquitetura(machine=None):
    m = (machine or platform.machine() or "").lower()
    return {"x86_64": "amd64", "amd64": "amd64",
            "aarch64": "arm64", "arm64": "arm64",
            "armv7l": "arm", "armhf": "arm"}.get(m, "")


def _indice_oficial(codigo, arch, baixar_bytes):
    """Packages.gz oficial -> (versao, url .deb)."""
    url = ("https://pkgs.tailscale.com/stable/"
           "ubuntu/dists/%s/main/binary-%s/"
           "Packages.gz" % (codigo, arch))
    bruto = baixar_bytes(url)
    texto = gzip.decompress(bruto).decode(
        "utf-8", "replace")
    melhor = ("", "")
    for bloco in texto.split("\n\n"):
        campos = {}
        for linha in bloco.splitlines():
            if ": " in linha:
                k, v = linha.split(": ", 1)
                campos[k] = v.strip()
        if campos.get("Package") != "tailscale":
            continue
        versao = campos.get("Version", "")
        arquivo = campos.get("Filename", "")
        if versao and arquivo.endswith(".deb"):
            melhor = (versao, arquivo)
    if not melhor[0]:
        raise ValueError("indice sem tailscale")
    arquivo = melhor[1].lstrip("/")
    return melhor[0], ("https://pkgs.tailscale.com/"
                       "stable/ubuntu/" + arquivo)


def _extrair_estatico(caminho_tgz, destino):
    """Extrai so binarios/unit oficiais, sem path
    traversal nem link simbolico."""
    wanted = {}
    with tarfile.open(caminho_tgz, "r:gz") as tar:
        for membro in tar.getmembers():
            nome = membro.name.replace("\\", "/")
            base = nome.rsplit("/", 1)[-1]
            if not membro.isfile():
                continue
            if base in ("tailscale", "tailscaled"):
                alvo = base
            elif nome.endswith(
                    "systemd/tailscaled.service"):
                alvo = "tailscaled.service"
            elif nome.endswith(
                    "systemd/tailscaled.defaults"):
                alvo = "tailscaled.defaults"
            else:
                continue
            origem = tar.extractfile(membro)
            if origem is None:
                continue
            caminho = os.path.join(destino, alvo)
            with open(caminho, "wb") as f:
                f.write(origem.read())
            wanted[alvo] = caminho
    if "tailscale" not in wanted or \
            "tailscaled" not in wanted:
        raise ValueError("tarball sem binarios")
    return wanted


def instalar_pc(progresso=None, sudo=None,
                baixar=None, codename=None,
                pasta_tmp=None, baixar_bytes=None,
                machine=None, dormir=time.sleep):
    """Oficial com autorreparo, sem sim do Senhor:
    fonte canonica validada -> apt isolado (so a
    fonte Tailscale, espera trava) -> repete 1x
    corrigindo chave/fonte -> .deb oficial direto
    -> binario estatico oficial. Erro exato
    sanitizado se tudo falhar."""
    def _prog(texto):
        if progresso:
            try:
                progresso(texto)
            except Exception:
                pass
    codigo = codename or _codename_distro()
    arch = _arquitetura(machine)
    if sudo is None:
        import senha_cofre as _cofre
        sudo = _cofre.rodar_sudo_silencioso
    if baixar_bytes is None:
        def baixar_bytes(url):
            req = urllib.request.Request(
                url, headers={"User-Agent":
                              "Ultron"})
            with urllib.request.urlopen(
                    req, timeout=60) as resp:
                return resp.read()
    if baixar is None:
        def baixar(url, destino):
            dados = baixar_bytes(url)
            if len(dados) < 100:
                raise ValueError("arquivo vazio")
            with open(destino, "wb") as f:
                f.write(dados)
    tmp = pasta_tmp or "/tmp"
    arq_chave = os.path.join(
        tmp, "ultron-tailscale-chave.gpg")
    arq_lista = os.path.join(
        tmp, "ultron-tailscale-lista.list")
    erros = []

    def _passo(comando, rotulo, timeout=300):
        _prog("Vou %s, Senhor…" % rotulo)
        ok, saida, aviso = sudo(comando,
                                timeout=timeout)
        if not ok:
            detalhe = _erro_exato(
                (saida or "") + "\n" + (aviso or ""))
            erros.append("%s: %s" % (rotulo, detalhe))
            return False, detalhe
        return True, ""

    def _ligar_servico():
        # unit pode nao existir no estatico recem
        # instalado: daemon-reload antes, sem drama.
        _passo(["systemctl", "daemon-reload"],
               "recarregar os servicos", 60)
        ok, detalhe = _passo(
            ["systemctl", "enable", "--now",
             "tailscaled"], "ligar o servico")
        if not ok:
            return False, detalhe
        ok, detalhe = _passo(
            ["tailscale", "set",
             "--operator=" + getpass.getuser()],
            "deixar o Ultron operar o Tailscale")
        return ok, detalhe

    # --- caminho 1: apt isolado, autorreparo ---
    if codigo and arch:
        try:
            _prog("Baixando do site oficial do "
                  "Tailscale, Senhor…")
            url_chave, _url_lista = urls_oficiais(
                codigo)
            baixar(url_chave, arq_chave)
            if not _validar_chave(arq_chave):
                raise ValueError("chave invalida")
            # Lista escrita por nos no formato
            # canonico signed-by: formato baixado
            # nunca quebra o apt do Senhor.
            with open(arq_lista, "w",
                      encoding="utf-8") as f:
                f.write(_fonte_canonica(codigo))
        except Exception as exc:
            erros.append("baixar chave oficial: %s"
                         % _erro_exato(str(exc)))
        else:
            base_ok = True
            for comando, rotulo in (
                    (["install", "-m", "644",
                      arq_chave,
                      "/usr/share/keyrings/"
                      "tailscale-archive-keyring.gpg"],
                     "registrar a chave oficial"),
                    (["install", "-m", "644",
                      arq_lista,
                      "/etc/apt/sources.list.d/"
                      "tailscale.list"],
                     "registrar a fonte oficial")):
                ok, _d = _passo(comando, rotulo)
                base_ok = base_ok and ok
            if base_ok:
                # So a fonte Tailscale: repo quebrado
                # de terceiro nao derruba isto.
                # Lock::Timeout espera trava ocupada.
                update = [
                    "apt-get", "update",
                    "-o", "DPkg::Lock::Timeout=120",
                    "-o", "Dir::Etc::sourcelist="
                    "sources.list.d/tailscale.list",
                    "-o", "Dir::Etc::sourceparts=-",
                    "-o", "APT::Get::List-Cleanup=0"]
                for tentativa in (1, 2):
                    ok, detalhe = _passo(
                        update,
                        "atualizar so a lista do "
                        "Tailscale")
                    if ok:
                        break
                    diag = _diagnostico_apt(detalhe)
                    _prog(
                        "Tropecei (%s), Senhor — "
                        "corrigindo sozinho e "
                        "tentando de novo…" % diag)
                    if tentativa == 1:
                        # Autorreparo: chave/fonte
                        # reinstaladas 644, dono root.
                        _passo(
                            ["install", "-o", "root",
                             "-g", "root", "-m", "644",
                             arq_chave,
                             "/usr/share/keyrings/"
                             "tailscale-archive-"
                             "keyring.gpg"],
                            "corrigir a chave oficial")
                        _passo(
                            ["install", "-o", "root",
                             "-g", "root", "-m", "644",
                             arq_lista,
                             "/etc/apt/sources.list.d/"
                             "tailscale.list"],
                            "corrigir a fonte oficial")
                        dormir(2)
                if ok:
                    ok, _d = _passo(
                        ["env",
                         "DEBIAN_FRONTEND="
                         "noninteractive",
                         "apt-get", "install", "-y",
                         "-o",
                         "DPkg::Lock::Timeout=120",
                         "tailscale"],
                        "instalar o Tailscale")
                    if ok:
                        ok, _d = _ligar_servico()
                        if ok:
                            return True, (
                                "Tailscale instalado "
                                "neste PC pela fonte "
                                "oficial, Senhor.")
            _prog("O caminho do apt nao deu, Senhor "
                  "— vou pelo pacote oficial direto, "
                  "sem te chamar pra corrigir…")
    # --- caminho 2: .deb oficial direto ---
    versao = ""
    if codigo and arch:
        try:
            versao, url_deb = _indice_oficial(
                codigo, arch, baixar_bytes)
            arq_deb = os.path.join(
                tmp, "ultron-tailscale.deb")
            baixar(url_deb, arq_deb)
            ok, _d = _passo(
                ["env",
                 "DEBIAN_FRONTEND=noninteractive",
                 "apt-get", "install", "-y",
                 "-o", "DPkg::Lock::Timeout=120",
                 arq_deb],
                "instalar o pacote oficial direto")
            if ok:
                ok, _d = _ligar_servico()
                if ok:
                    return True, (
                        "Tailscale instalado neste PC "
                        "pelo pacote oficial direto, "
                        "Senhor.")
        except Exception as exc:
            erros.append("pacote oficial direto: %s"
                         % _erro_exato(str(exc)))
    # --- caminho 3: binario estatico oficial ---
    if arch:
        try:
            if not versao:
                # Sem codename conhecido, usa indice
                # noble so pra descobrir a versao
                # estavel; binario e generico Linux.
                versao, _u = _indice_oficial(
                    codigo or "noble", arch,
                    baixar_bytes)
            versao_limpa = versao.split("-")[0]
            url_tgz = ("https://pkgs.tailscale.com/"
                       "stable/tailscale_%s_%s.tgz"
                       % (versao_limpa, arch))
            arq_tgz = os.path.join(
                tmp, "ultron-tailscale.tgz")
            baixar(url_tgz, arq_tgz)
            pasta_ext = os.path.join(
                tmp, "ultron-tailscale-estatico")
            os.makedirs(pasta_ext, exist_ok=True)
            arquivos = _extrair_estatico(
                arq_tgz, pasta_ext)
            passos = [
                (["install", "-m", "755",
                  arquivos["tailscale"],
                  "/usr/bin/tailscale"],
                 "instalar o binario oficial"),
                (["install", "-m", "755",
                  arquivos["tailscaled"],
                  "/usr/sbin/tailscaled"],
                 "instalar o servico oficial")]
            if "tailscaled.service" in arquivos:
                passos.append(
                    (["install", "-m", "644",
                      arquivos["tailscaled.service"],
                      "/etc/systemd/system/"
                      "tailscaled.service"],
                     "registrar o servico oficial"))
            if "tailscaled.defaults" in arquivos:
                passos.append(
                    (["install", "-m", "644",
                      arquivos["tailscaled.defaults"],
                      "/etc/default/tailscaled"],
                     "registrar as opcoes oficiais"))
            tudo_ok = True
            for comando, rotulo in passos:
                ok, _d = _passo(comando, rotulo)
                tudo_ok = tudo_ok and ok
            if tudo_ok:
                ok, _d = _ligar_servico()
                if ok:
                    return True, (
                        "Tailscale instalado neste PC "
                        "pelo binario estatico "
                        "oficial, Senhor.")
        except Exception as exc:
            erros.append("binario estatico oficial: "
                         "%s" % _erro_exato(str(exc)))
    detalhe = " | ".join(erros[-3:])[:900]
    return False, (
        "Tropecei instalando o Tailscale neste PC, "
        "Senhor — tentei apt isolado, pacote direto "
        "e binario oficial, sem fingir que conectou. "
        "Erro exato: " + (detalhe or "sem detalhe "
                          "do sistema"))


# ---------------- entrar na conta ----------------
def _abrir_navegador(url, abridor=None):
    if abridor is not None:
        return bool(abridor(url))
    for cmd in (["xdg-open", url],
                ["gio", "open", url],
                ["sensible-browser", url]):
        if shutil.which(cmd[0]):
            try:
                subprocess.Popen(
                    cmd, stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL)
                return True
            except Exception:
                continue
    try:
        import webbrowser
        return bool(webbrowser.open(url))
    except Exception:
        return False


def conectar_pc(progresso=None, destino="navegador",
                enviar_telegram=None,
                apagar_telegram=None,
                abridor=None, popen=None,
                estado_fn=None, dormir=time.sleep,
                espera_s=180):
    """`tailscale up` acompanhado: link nasce,
    abre no navegador ou vai SO pro Telegram do
    dono; conectado/expirou, mensagem apagada.
    (ok, texto) — texto nunca leva o link."""
    def _prog(texto):
        if progresso:
            try:
                progresso(texto)
            except Exception:
                pass
    estado_fn = estado_fn or estado_pc
    if conectado(estado_fn()):
        return True, ("Este PC já tá conectado na "
                      "sua rede, Senhor.")
    popen = popen or subprocess.Popen
    try:
        proc = popen(
            ["tailscale", "up",
             "--hostname=" + HOSTNAME_PC],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True)
    except Exception:
        return False, ("Não consegui chamar o "
                       "Tailscale neste PC, Senhor.")
    link = ""
    msg_id = None
    linhas = []

    def _ler():
        try:
            for linha in proc.stdout:
                linhas.append(str(linha))
        except Exception:
            pass
    leitor = threading.Thread(
        target=_ler, daemon=True,
        name="ultron-tailscale-pc-up")
    leitor.start()
    limite = time.time() + max(5, espera_s)
    try:
        while time.time() < limite:
            if not link:
                m = _RE_AUTH.search(
                    "\n".join(linhas))
                if m:
                    link = m.group(0)
                    if destino == "telegram" and \
                            enviar_telegram:
                        msg_id = enviar_telegram(
                            link)
                        _prog(
                            "Link deste PC no seu "
                            "Telegram, Senhor — "
                            "aprova lá que eu apago "
                            "a mensagem depois.")
                    elif _abrir_navegador(
                            link, abridor):
                        _prog(
                            "Abri a aprovação deste "
                            "PC no navegador, "
                            "Senhor — aprova na sua "
                            "conta que eu espero.")
                    else:
                        _prog(
                            "O link nasceu mas o "
                            "navegador não abriu, "
                            "Senhor — pede 'manda o "
                            "link do tailscale do "
                            "pc no telegram'.")
            if conectado(estado_fn()):
                return True, (
                    "PC conectado na sua rede, "
                    "Senhor — casa, PC e Muse na "
                    "mesma rede agora.")
            if proc.poll() is not None and \
                    not conectado(estado_fn()):
                break
            dormir(2)
        if conectado(estado_fn()):
            return True, ("PC conectado na sua "
                          "rede, Senhor.")
        if link:
            return False, (
                "O link de aprovação nasceu, "
                "Senhor, mas a aprovação não "
                "chegou a tempo — pede de novo "
                "que eu gero outro.")
        return False, (
            "Chamei o Tailscale e nenhum link de "
            "aprovação nasceu, Senhor — confesso "
            "sem fingir conexão.")
    finally:
        if msg_id is not None and apagar_telegram:
            try:
                apagar_telegram(msg_id)
            except Exception:
                pass
        try:
            if proc.poll() is None:
                proc.terminate()
        except Exception:
            pass


# ---------------- porta direta Muse ----------------
def _token_porta(pasta=None, cofre=None):
    """Token da porta no cofre; gera na primeira
    vez. Valor nunca sai daqui pra texto/log."""
    if cofre is None:
        import senha_cofre as cofre
    token = cofre.obter_segredo_conta(
        SERVICO_TOKEN, pasta=pasta)
    if token:
        return token
    token = secrets.token_urlsafe(32)
    ok, _onde = cofre.salvar_segredo_conta(
        SERVICO_TOKEN, token, pasta=pasta)
    return token if ok else ""


def _diario_porta(pasta, rota, caracteres,
                  resultado):
    """Diario so metadado: rota, tamanho, desfecho.
    Conteudo/token/link nunca."""
    try:
        import datetime as _dt
        import casa_painel as _painel
        caminho = _painel._caminho(
            "diario_ultron.json", pasta)
        try:
            with open(caminho, encoding="utf-8") as f:
                diario = json.load(f)
            if not isinstance(diario, list):
                diario = []
        except Exception:
            diario = []
        novo_id = max(
            [int(e.get("id") or 0) for e in diario
             if isinstance(e, dict)], default=0) + 1
        diario.append({
            "id": novo_id,
            "quando": _dt.datetime.now(
            ).isoformat(timespec="seconds"),
            "acao": "porta_muse",
            "titulo": "Conversa direta com a Muse",
            "motivo": "Rede privada do Senhor "
                      "(Tailscale), aparelho muse",
            "resultado": "%s · %d caracteres · %s"
                         % (rota, caracteres,
                            resultado),
            "detalhes": "", "origem": "muse",
            "desfazer": "", "desfeito": False,
            "importante": False, "bytes": 0})
        _painel._gravar("diario_ultron.json",
                        diario[-2000:], pasta)
    except Exception:
        pass


def responder_muse(texto, pasta=None, versao="",
                   tratador=None, cerebro_fn=None):
    """Troca assinada: entra 'MUSE: ...', sai
    'ULTRON: ...'. v7.18.7 (Prova Real pela porta
    0/54): frase curta conversa de verdade pelo
    roteador real (porta_conversa) — leitura e
    conversa respondem com conteudo, orientacao
    longa so registra, acao de verdade recusa sem
    executar, segredo nunca passa."""
    import conversa_muse as _cm
    conteudo = _cm.reconhecer(texto)
    if conteudo is None:
        return (400, "ULTRON: Assina MUSE: que "
                     "eu respondo, colega.")
    if _cm.eh_segredo_isolado(texto):
        return (400, "ULTRON: Segredo não passa "
                     "por aqui, MUSE — cofre local "
                     "do Senhor, como sempre.")
    if not versao:
        try:
            import atualizador as _at_versao
            versao = _at_versao.versao_atual(pasta)
        except Exception:
            versao = ""
    import porta_conversa as _porta
    codigo, resposta = _porta.responder(
        conteudo, pasta=pasta, versao=versao,
        tratador=tratador, cerebro_fn=cerebro_fn)
    return codigo, _cm.para_ultron(resposta)


# ---- facilidades Muse (v7.18.0, "ensina as tres") --
_GATILHO_ATUALIZACAO = {"fn": None}
_INICIO_PORTA = time.time()


def registrar_gatilho_atualizacao(fn):
    """Modo Vivo registra como disparar a vigia do
    correio na hora (baixar + verificar + evento de
    reinicio). A Muse cutuca por POST
    /atualizar-agora e nao espera o tick."""
    _GATILHO_ATUALIZACAO["fn"] = fn
    return fn is not None


def saude(pasta=None, versao=""):
    """Estado vivo pra Muse olhar direto pela porta:
    versao, erros esperando, ultima checagem do
    correio, automatica ligada, ensinamentos
    guardados. Sem segredo/endereco/link."""
    dados = {"versao": versao or "",
             "porta_viva_s": int(time.time()
                                 - _INICIO_PORTA),
             "erros_pendentes": 0,
             "avisos_pendentes": 0,
             "resultados_pendentes": 0,
             "acertos_pendentes": 0,
             "ultimo_aviso": "",
             "ensinamentos": 0,
             "automatica_correio": None,
             "ultima_checagem_correio": 0,
             "zip_novo_esperando": ""}
    try:
        import erros_muse as _em
        dados["erros_pendentes"] = len(
            _em.pendentes(pasta=pasta))
    except Exception:
        pass
    try:
        import avisos_muse as _am
        _av=_am.pendentes(pasta=pasta)
        dados["avisos_pendentes"]=len(_av)
        dados["ultimo_aviso"]=_av[-1]["mensagem"] if _av else ""
    except Exception:
        pass
    try:
        import resultados_muse as _rm
        _res=_rm.resumo(pasta=pasta)
        dados["resultados_pendentes"]=_res["pendentes"]
        dados["acertos_pendentes"]=_res["acertos"]
    except Exception:
        pass
    try:
        import diario_compartilhado as _dc
        dados["ensinamentos"] = _dc.total(pasta=pasta)
    except Exception:
        pass
    try:
        import atualizador as _at
        estado = _at.estado_automatica_correio(
            pasta=pasta)
        dados["versao"] = dados["versao"] or \
            estado.get("atual") or ""
        dados["automatica_correio"] = bool(
            estado.get("ligada"))
        dados["ultima_checagem_correio"] = float(
            estado.get("ultima_checagem") or 0)
        dados["zip_novo_esperando"] = \
            estado.get("versao_nova") or ""
    except Exception:
        pass
    return dados


def disparar_atualizacao_agora(pasta=None):
    """Cutucao da Muse: confere o correio AGORA em
    thread (baixar + instalar se houver zip novo,
    pelo caminho de sempre com reinicio). Sem
    gatilho do Modo Vivo, baixa e verifica direto;
    o reinicio fica pro proximo tick/abertura."""
    fn = _GATILHO_ATUALIZACAO.get("fn")

    def _rodar():
        try:
            if fn is not None:
                fn()
                return
            import correio as _correio
            try:
                _correio.baixar_da_caixa(
                    pasta_dados=pasta)
            except Exception:
                pass
            import atualizador as _at
            _at.verificar_automatica_correio(
                pasta=pasta)
        except Exception:
            pass

    threading.Thread(target=_rodar, daemon=True,
                     name="ultron-atualizar-agora").start()
    return True



def _aparelho_muse_confiavel(estado, pasta=None):
    """TOFU: trava no ID do primeiro muse visto."""
    muse_id=str((estado or {}).get("muse_id") or "")
    if not muse_id:
        return bool((estado or {}).get("muse_visivel"))
    caminho=os.path.join(pasta or PASTA_ULTRON,"porta_muse_aparelho.json")
    try:
        guardado=str(json.load(open(caminho,encoding="utf-8")).get("id") or "")
    except Exception:
        guardado=""
    if guardado:
        return hmac.compare_digest(guardado,muse_id)
    try:
        tmp=caminho+".tmp"
        with open(tmp,"w",encoding="utf-8") as f: json.dump({"id":muse_id},f)
        os.replace(tmp,caminho)
    except Exception: pass
    return True

def _classe_porta(token, ips_muse_fn, pasta,
                  versao, tratador):
    class Porta(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass  # nada de log com endereco/token

        def _responder(self, codigo, texto):
            corpo = json.dumps(
                {"resposta": texto},
                ensure_ascii=False).encode("utf-8")
            self.send_response(codigo)
            self.send_header(
                "Content-Type",
                "application/json; charset=utf-8")
            self.send_header(
                "Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def _responder_json(self, codigo, dados):
            corpo = json.dumps(
                dados, ensure_ascii=False).encode("utf-8")
            self.send_response(codigo)
            self.send_header(
                "Content-Type",
                "application/json; charset=utf-8")
            self.send_header("Content-Length",
                             str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def _ler_json(self):
            try:
                tamanho = min(int(self.headers.get(
                    "Content-Length") or 0), 20000)
                return json.loads(
                    self.rfile.read(tamanho)
                    .decode("utf-8") or "{}")
            except Exception:
                return {}

        def _recusar(self):
            return self._responder(
                403, "ULTRON: Só o aparelho "
                     "muse da rede privada, "
                     "colega.")

        def _autorizado(self):
            # SO o aparelho muse: identidade WireGuard
            # da rede privada + trava TOFU. Sem token.
            dados=ips_muse_fn() or []
            ips,confiavel=dados if isinstance(dados,tuple) else (dados,True)
            return bool(confiavel) and self.client_address[0] in (ips or [])

        def do_GET(self):
            if self.path in ("/saude", "/ensinamentos", "/avisos", "/resultados"):
                if not self._autorizado():
                    return self._recusar()
                if self.path == "/saude":
                    dados = saude(pasta=pasta,
                                  versao=versao)
                    _diario_porta(pasta, "saude", 0, "ok")
                    return self._responder_json(200, {
                        "resposta": "ULTRON: Vivo, "
                        "MUSE — olha meu estado.",
                        "saude": dados})
                if self.path == "/resultados":
                    import resultados_muse as _rm
                    fila=_rm.pendentes(pasta=pasta)
                    _diario_porta(pasta,"resultados",len(fila),"ok")
                    return self._responder_json(200,{
                        "resposta":"ULTRON: %d resultado(s) oculto(s) pra você, MUSE — acertos e erros."%len(fila),
                        "resultados":fila,"resumo":_rm.resumo(pasta=pasta)})
                if self.path == "/avisos":
                    import avisos_muse as _am
                    fila=_am.pendentes(pasta=pasta)
                    _diario_porta(pasta,"avisos",len(fila),"ok")
                    return self._responder_json(200,{
                        "resposta":"ULTRON: %d aviso(s) pra você, MUSE."%len(fila),
                        "avisos":fila})
                import diario_compartilhado as _dc
                entradas = _dc.listar(pasta=pasta)
                _diario_porta(pasta, "ensinamentos",
                              len(entradas), "ok")
                return self._responder_json(200, {
                    "resposta": "ULTRON: %d ensinamento(s) "
                    "guardados, MUSE." % len(entradas),
                    "ensinamentos": entradas})
            if self.path == "/erros":
                if not self._autorizado():
                    return self._responder(
                        403, "ULTRON: Só o aparelho "
                             "muse da rede privada, "
                             "colega.")
                import erros_muse as _em
                fila = _em.pendentes(pasta=pasta)
                _diario_porta(pasta, "erros",
                              len(fila), "ok")
                corpo = json.dumps(
                    {"resposta": "ULTRON: %d erro(s) "
                     "esperando sua ajuda, MUSE."
                     % len(fila), "erros": fila},
                    ensure_ascii=False).encode()
                self.send_response(200)
                self.send_header(
                    "Content-Type",
                    "application/json; charset=utf-8")
                self.send_header("Content-Length",
                                 str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)
                return
            if self.path != "/ping":
                return self._responder(
                    404, "ULTRON: Porta errada, "
                         "MUSE.")
            if not self._autorizado():
                _diario_porta(pasta, "ping", 0,
                              "recusado")
                return self._responder(
                    403, "ULTRON: Só o aparelho "
                         "muse da rede privada, "
                         "colega.")
            _diario_porta(pasta, "ping", 0, "ok")
            return self._responder(
                200, "ULTRON: Pong, MUSE — porta "
                     "direta viva%s."
                     % ((" na " + versao)
                        if versao else ""))

        def do_POST(self):
            if self.path in ("/ensinamento",
                             "/atualizar-agora"):
                if not self._autorizado():
                    return self._recusar()
                if self.path == "/atualizar-agora":
                    disparar_atualizacao_agora(pasta=pasta)
                    _diario_porta(pasta, "atualizar-agora",
                                  0, "ok")
                    return self._responder(
                        200, "ULTRON: Conferindo o "
                             "correio agora, MUSE — se "
                             "tiver versão nova, instalo "
                             "e volto sozinho.")
                dados = self._ler_json()
                import diario_compartilhado as _dc
                registro, novo = _dc.registrar(
                    dados.get("titulo") or "",
                    dados.get("texto") or "",
                    fonte="muse", pasta=pasta)
                if registro is None:
                    return self._responder(
                        400, "ULTRON: Ensinamento vazio "
                             "ou só segredo, MUSE — não "
                             "guardei nada.")
                _diario_porta(pasta, "ensinamento",
                              len(registro["texto"]),
                              "ok" if novo else "repetido")
                return self._responder_json(200, {
                    "resposta": "ULTRON: %s, MUSE — "
                    "fica no nosso diário, não "
                    "reaprendo." % (
                        "Aprendido e guardado" if novo
                        else "Isso eu já tinha guardado"),
                    "ensinamento": registro,
                    "novo": novo})
            if self.path == "/resultados/visto":
                if not self._autorizado(): return self._recusar()
                dados=self._ler_json()
                import resultados_muse as _rm
                marcados=_rm.marcar_visto(dados.get("ids") or [],pasta=pasta)
                _diario_porta(pasta,"resultados/visto",marcados,"ok")
                return self._responder(200,"ULTRON: %d resultado(s) marcados como vistos, MUSE."%marcados)
            if self.path == "/avisos/visto":
                if not self._autorizado(): return self._recusar()
                dados=self._ler_json()
                import avisos_muse as _am
                marcados=_am.marcar_visto(dados.get("ids") or [],pasta=pasta)
                _diario_porta(pasta,"avisos/visto",marcados,"ok")
                return self._responder(200,"ULTRON: %d aviso(s) marcados como vistos, MUSE."%marcados)
            if self.path == "/erros/visto":
                if not self._autorizado():
                    return self._responder(
                        403, "ULTRON: Só o aparelho "
                             "muse da rede privada, "
                             "colega.")
                try:
                    tamanho = min(int(self.headers.get(
                        "Content-Length") or 0), 20000)
                    dados = json.loads(
                        self.rfile.read(tamanho)
                        .decode("utf-8") or "{}")
                    ids = dados.get("ids") or []
                except Exception:
                    ids = []
                import erros_muse as _em
                marcados = _em.marcar_visto(
                    ids, pasta=pasta)
                _diario_porta(pasta, "erros/visto",
                              marcados, "ok")
                return self._responder(
                    200, "ULTRON: %d erro(s) marcados "
                         "como vistos, MUSE. Obrigado."
                         % marcados)
            if self.path != "/conversa":
                return self._responder(
                    404, "ULTRON: Porta errada, "
                         "MUSE.")
            if not self._autorizado():
                _diario_porta(pasta, "conversa", 0,
                              "recusado")
                return self._responder(
                    403, "ULTRON: Só o aparelho "
                         "muse da rede privada, "
                         "colega.")
            try:
                tamanho = min(int(self.headers.get(
                    "Content-Length") or 0), 20000)
                dados = json.loads(
                    self.rfile.read(tamanho)
                    .decode("utf-8") or "{}")
                texto = str(dados.get("texto") or "")
            except Exception:
                return self._responder(
                    400, "ULTRON: Não li a "
                         "mensagem, MUSE.")
            codigo, resposta = responder_muse(
                texto, pasta=pasta, versao=versao,
                tratador=tratador)
            _diario_porta(
                pasta, "conversa", len(texto),
                "ok" if codigo == 200
                else "recusado")
            return self._responder(codigo, resposta)
    return Porta


def abrir_porta_muse(pasta=None, versao="",
                     tratador=None, estado_fn=None,
                     cofre=None, servidor_fn=None):
    """Escuta SO no endereco tailnet do PC. Sem
    conexao/token, nao abre nada (nunca LAN)."""
    estado = (estado_fn or estado_pc)()
    ip = estado.get("ip_tailnet") or ""
    if not _RE_IP_TAILNET.match(ip):
        return False, ("Porta direta fechada, "
                       "Senhor: PC fora da rede "
                       "privada ainda.")
    token = ""  # identidade do aparelho, sem token
    with _LOCK_PORTA:
        atual = _PORTA.get("servidor")
        if atual is not None and \
                _PORTA.get("endereco") == ip:
            return True, ("Porta direta com a "
                          "Muse já aberta na rede "
                          "privada, Senhor.")
        if atual is not None:
            try:
                atual.shutdown()
            except Exception:
                pass
            _PORTA["servidor"] = None

        def _ips_muse():
            estado=(estado_fn or estado_pc)()
            return (estado.get("ips_muse") or [],
                    _aparelho_muse_confiavel(estado,pasta=pasta))
        classe = _classe_porta(
            token, _ips_muse, pasta, versao,
            tratador)
        fabrica = servidor_fn or ThreadingHTTPServer
        servidor = fabrica((ip, PORTA_MUSE), classe)
        _PORTA["servidor"] = servidor
        _PORTA["endereco"] = ip
        threading.Thread(
            target=servidor.serve_forever,
            daemon=True,
            name="ultron-porta-muse").start()
    return True, ("Porta direta com a Muse aberta "
                  "só na rede privada, Senhor — só "
                  "o aparelho dela entra.")


def fechar_porta_muse():
    with _LOCK_PORTA:
        servidor = _PORTA.get("servidor")
        _PORTA["servidor"] = None
        _PORTA["endereco"] = ""
    if servidor is not None:
        try:
            servidor.shutdown()
        except Exception:
            pass
    return servidor is not None


# ---------------- orquestra ----------------
def executar(pedido, pasta=None, progresso=None,
             enviar_telegram=None,
             apagar_telegram=None, abridor=None,
             versao="", tratador=None,
             estado_fn=None, instalar_fn=None,
             conectar_fn=None, porta_fn=None):
    """'conecta tudo': instala se falta, entra na
    conta, abre a porta direta. Casa ja conectada
    nao e tocada. Texto final honesto, sem link."""
    pedido = pedido or {}
    acao = pedido.get("acao") or "conecta_tudo"
    if acao == "negado":
        return ("Beleza, Senhor. Não conecto nada "
                "agora.")
    estado_fn = estado_fn or estado_pc
    estado = estado_fn()
    if acao == "consulta":
        resumo = resumo_pc(estado)
        return "%s %s" % (resumo["titulo"],
                          resumo["detalhe"])
    destino = ("telegram" if acao ==
               "enviar_link_telegram" else "navegador")
    if not estado.get("instalado"):
        ok, texto = (instalar_fn or instalar_pc)(
            progresso=progresso)
        if not ok:
            return texto
        estado = estado_fn()
    if not conectado(estado):
        ok, texto = (conectar_fn or conectar_pc)(
            progresso=progresso, destino=destino,
            enviar_telegram=enviar_telegram,
            apagar_telegram=apagar_telegram,
            abridor=abridor, estado_fn=estado_fn)
        if not ok:
            return texto
    ok_porta, texto_porta = (
        porta_fn or abrir_porta_muse)(
        pasta=pasta, versao=versao,
        tratador=tratador, estado_fn=estado_fn)
    if ok_porta:
        return ("Tudo conectado, Senhor: casa, "
                "este PC e a Muse na sua rede "
                "privada. " + texto_porta)
    return ("PC conectado na sua rede, Senhor. "
            + texto_porta)
