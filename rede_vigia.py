# rede_vigia.py — Ultron v6.9.9 (base v6.8.4, vigia Wi-Fi)
# v6.9.9 (prints do Carlos): ele se reconhece na rede. O PC
# dele estava em 192.168.2.116 (cabo, enp2s0) e o Ultron dizia
# "nao vi nenhum aparelho com IP final 116" — a varredura
# (ip neigh/nmap) nunca enxerga o proprio PC, que nao e
# vizinho de si mesmo. Agora ips_proprios() le TODAS as
# interfaces locais e garantir_proprio() mantem o proprio PC
# no registro como presente/conhecido ("este computador, onde
# eu moro"), com o nome que o Carlos der. Ele nunca some da
# lista nem vira "desconhecido".
# v6.8.4: atualizar_identificacao — aparelho identificado
# pela descoberta mDNS/SSDP (descoberta_rede.py) ganha
# nome/tipo/fabricante/modelo aqui, sem apagar o nome que
# o Carlos deu na mao (nome_dado manda).
# O Ultron de olho na rede local do Carlos: varre a sub-rede
# dele (tabela ARP/vizinhos via `ip neigh` + ping sweep; nmap
# so se ja estiver instalado, nunca obrigatorio), lista quem
# esta conectado (IP, MAC, nome quando der) e avisa na Conversa
# quando aparece aparelho novo/desconhecido.
#
# Honestidade: ele ENXERGA quem esta na rede local, mas nao
# expulsa ninguem — isso e no roteador. Celular com MAC
# aleatorio pode parecer aparelho novo de vez em quando. A
# vigia so roda com o Ultron aberto e o PC na rede. So a rede
# local dele: sub-rede publica e recusada, nada de varrer a
# rede dos outros.
#
# Sem Qt: o servico do Modo Vivo chama a varredura na thread
# dele. Executor e resolvedor de nome sao injetaveis pra testar
# com dados falsos, sem varrer rede real nenhuma.
import ipaddress
import json
import os
import re
import shutil
import socket
import subprocess
import threading
import time
from datetime import datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_REDE = "rede_conhecidos.json"
# Desconhecido que some e volta depois disso avisa de novo;
# presente direto, avisa uma vez so.
AUSENCIA_PARA_REAVISAR_S = 6 * 3600

_PADRAO_MAC = re.compile(
    r"^([0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}$")


def caminho_rede_padrao():
    return (os.environ.get("ULTRON_REDE_CONHECIDOS")
            or os.path.join(PASTA_ULTRON, ARQUIVO_REDE))


def normalizar_mac(mac):
    texto = str(mac or "").strip().lower().replace("-", ":")
    return texto if _PADRAO_MAC.match(texto) else ""


def parse_ip_neigh(texto):
    """Saida de `ip neigh` -> [{ip, mac, estado, interface}]."""
    aparelhos = []
    for linha in (texto or "").splitlines():
        partes = linha.split()
        if len(partes) < 4:
            continue
        ip = partes[0]
        try:
            endereco = ipaddress.ip_address(ip)
        except Exception:
            continue
        if endereco.version != 4:
            continue
        mac = ""
        interface = ""
        estado = partes[-1].upper()
        for i, parte in enumerate(partes):
            if parte == "lladdr" and i + 1 < len(partes):
                mac = normalizar_mac(partes[i + 1])
            if parte == "dev" and i + 1 < len(partes):
                interface = partes[i + 1]
        if not mac or estado in ("FAILED", "INCOMPLETE"):
            continue
        aparelhos.append({"ip": ip, "mac": mac,
                          "estado": estado,
                          "interface": interface})
    return aparelhos


def parse_nmap_grepable(texto):
    """Saida de `nmap -sn -oG -` -> aparelhos com MAC/nome."""
    aparelhos = []
    for linha in (texto or "").splitlines():
        achado = re.search(
            r"Host:\s+(\d+\.\d+\.\d+\.\d+)\s+\(([^)]*)\)", linha)
        if not achado or "Status: Up" not in linha \
                and "MAC Address" not in linha:
            if not achado:
                continue
        mac_achado = re.search(
            r"MAC Address:\s+([0-9A-Fa-f:]{17})", linha)
        if not mac_achado:
            continue
        aparelhos.append({
            "ip": achado.group(1),
            "mac": normalizar_mac(mac_achado.group(1)),
            "nome": achado.group(2).strip(),
            "estado": "REACHABLE", "interface": ""})
    return [a for a in aparelhos if a["mac"]]


def subrede_privada_valida(texto):
    """So rede local privada, no maximo /24 (256 enderecos)."""
    try:
        rede = ipaddress.ip_network(texto, strict=False)
    except Exception:
        return None
    if rede.version != 4 or not rede.is_private \
            or rede.prefixlen < 24:
        return None
    return rede


def _rodar(comando, timeout=10):
    try:
        saida = subprocess.run(comando, capture_output=True,
                               text=True, timeout=timeout)
        return saida.returncode, saida.stdout or ""
    except Exception:
        return 1, ""


def descobrir_subrede(executor=None):
    """Sub-rede local privada (/24) via `ip route`/`ip addr`,
    com reserva pelo IP local do socket. None se nao der."""
    executor = executor or _rodar
    codigo, saida = executor(["ip", "-4", "route", "show",
                              "default"])
    interface = ""
    if codigo == 0:
        achado = re.search(r"\bdev\s+(\S+)", saida)
        if achado:
            interface = achado.group(1)
    codigo, saida = executor(["ip", "-4", "-o", "addr", "show"]
                             + ([interface] if interface else []))
    if codigo == 0:
        for achado in re.finditer(
                r"inet\s+(\d+\.\d+\.\d+\.\d+)/(\d+)", saida):
            ip, prefixo = achado.group(1), int(achado.group(2))
            if ip.startswith("127."):
                continue
            rede = subrede_privada_valida(
                "%s/%d" % (ip, max(prefixo, 24)))
            if rede is not None:
                return str(rede)
    # Reserva: IP local pelo socket UDP (nao envia pacote).
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(1)
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]
        sock.close()
        rede = subrede_privada_valida(ip + "/24")
        return str(rede) if rede else None
    except Exception:
        return None


# ------------------------------------------------- o proprio PC --
# v6.9.9: o Ultron sabe os IPs da casa onde mora. Leitura
# local e leve (ip addr/link, com reserva pelo socket), cache
# curto pra nao chamar processo a toa em todo prompt.
# ULTRON_IPS_PROPRIOS="192.168.2.116@enp2s0,192.168.2.50@wlan0"
# forca a lista (teste com rede falsa; no uso normal nao existe).
_cache_proprios = {"quando": 0.0, "lista": []}
_CACHE_PROPRIOS_S = 30.0


def _ip_local_valido(ip):
    try:
        endereco = ipaddress.ip_address(str(ip or "").strip())
    except Exception:
        return False
    return endereco.version == 4 and not endereco.is_loopback \
        and not endereco.is_unspecified \
        and not endereco.is_multicast


def parse_ip_addr(texto):
    """Saida de `ip -4 -o addr show` -> [{ip, interface}]."""
    achados = []
    for linha in (texto or "").splitlines():
        m = re.search(
            r"^\d+:\s+(\S+)\s+inet\s+(\d+\.\d+\.\d+\.\d+)/\d+",
            linha.strip())
        if not m:
            continue
        interface = m.group(1).split("@")[0]
        ip = m.group(2)
        if interface == "lo" or not _ip_local_valido(ip):
            continue
        achados.append({"ip": ip, "interface": interface})
    return achados


def parse_ip_link(texto):
    """Saida de `ip -o link show` -> {interface: mac}."""
    macs = {}
    for linha in (texto or "").splitlines():
        m = re.search(r"^\d+:\s+([^:@\s]+)(?:@\S+)?:", linha.strip())
        mac = re.search(r"link/ether\s+([0-9a-fA-F:]{17})", linha)
        if m and mac:
            macs[m.group(1)] = normalizar_mac(mac.group(1))
    return macs


def _ips_proprios_env():
    bruto = os.environ.get("ULTRON_IPS_PROPRIOS") or ""
    lista = []
    for parte in bruto.split(","):
        parte = parte.strip()
        if not parte:
            continue
        ip, _, interface = parte.partition("@")
        ip = ip.strip()
        if _ip_local_valido(ip):
            lista.append({"ip": ip,
                          "interface": interface.strip(),
                          "mac": ""})
    return lista


def ips_proprios(executor=None, forcar=False):
    """IPs IPv4 de TODAS as interfaces deste PC (cabo, Wi-Fi,
    o que houver), [{ip, interface, mac}]. Nunca levanta."""
    do_env = _ips_proprios_env()
    if do_env:
        return do_env
    agora = time.time()
    if executor is None and not forcar \
            and agora - _cache_proprios["quando"] \
            < _CACHE_PROPRIOS_S:
        return [dict(a) for a in _cache_proprios["lista"]]
    rodar = executor or _rodar
    lista = []
    try:
        codigo, saida = rodar(["ip", "-4", "-o", "addr", "show"],
                              timeout=5)
        if codigo == 0:
            lista = parse_ip_addr(saida)
        if lista:
            codigo, saida = rodar(["ip", "-o", "link", "show"],
                                  timeout=5)
            macs = parse_ip_link(saida) if codigo == 0 else {}
            for item in lista:
                item["mac"] = macs.get(item["interface"], "")
    except Exception:
        lista = []
    if not lista:
        # Reserva sem `ip`: hostname + socket UDP (nao envia
        # pacote). Interface/MAC ficam vazios, o IP basta pra
        # ele se reconhecer.
        ips = []
        try:
            ips += [ip for ip in socket.gethostbyname_ex(
                socket.gethostname())[2] if _ip_local_valido(ip)]
        except Exception:
            pass
        try:
            sock = socket.socket(socket.AF_INET,
                                 socket.SOCK_DGRAM)
            sock.settimeout(1)
            sock.connect(("8.8.8.8", 80))
            ip = sock.getsockname()[0]
            sock.close()
            if _ip_local_valido(ip):
                ips.append(ip)
        except Exception:
            pass
        vistos = set()
        for ip in ips:
            if ip not in vistos:
                vistos.add(ip)
                lista.append({"ip": ip, "interface": "",
                              "mac": ""})
    if executor is None:
        _cache_proprios["quando"] = agora
        _cache_proprios["lista"] = [dict(a) for a in lista]
    return lista


def eh_ip_proprio(ip, proprios=None):
    ip = str(ip or "").strip()
    if not ip:
        return False
    return any(a.get("ip") == ip
               for a in (proprios if proprios is not None
                         else ips_proprios()))


def nome_computador():
    try:
        return (socket.gethostname() or "").strip()[:60]
    except Exception:
        return ""


def resolver_nome(ip, executor=None):
    """Hostname via mDNS (avahi-resolve, se houver) ou DNS
    reverso, sem travar: no maximo ~1 s por aparelho."""
    executor = executor or _rodar
    if shutil.which("avahi-resolve"):
        codigo, saida = executor(
            ["avahi-resolve", "-a", ip], timeout=2)
        if codigo == 0 and saida.strip():
            partes = saida.strip().split()
            if len(partes) >= 2:
                return partes[1].rstrip(".")[:60]
    resultado = {}

    def _buscar():
        try:
            resultado["nome"] = socket.gethostbyaddr(ip)[0]
        except Exception:
            resultado["nome"] = ""

    thread = threading.Thread(target=_buscar, daemon=True)
    thread.start()
    thread.join(timeout=1)
    nome = (resultado.get("nome") or "").strip()
    if nome == ip:
        return ""
    return nome[:60]


def varrer_rede(executor=None, subrede=None,
                resolver=resolver_nome, usar_nmap=None):
    """Varre SO a sub-rede local privada. Devolve
    [{ip, mac, nome, estado, interface}].

    executor(comando, timeout=) -> (codigo, saida): teste
    injeta dados falsos de `ip neigh`/ping/nmap.
    """
    executor = executor or _rodar
    subrede = subrede or descobrir_subrede(executor)
    rede = subrede_privada_valida(subrede or "")
    if rede is None:
        return []
    if usar_nmap is None:
        usar_nmap = bool(shutil.which("nmap"))
    aparelhos = {}
    if usar_nmap:
        codigo, saida = executor(
            ["nmap", "-sn", str(rede), "-oG", "-"], timeout=60)
        if codigo == 0:
            for aparelho in parse_nmap_grepable(saida):
                aparelhos[aparelho["mac"]] = aparelho
    if not aparelhos:
        # Ping sweep da sub-rede local (paralelo, curto) pra
        # povoar a tabela ARP, depois le os vizinhos.
        hosts = [str(ip) for ip in rede.hosts()]

        def _ping(ip):
            executor(["ping", "-c", "1", "-W", "1", ip],
                     timeout=2)

        threads = []
        for ip in hosts:
            thread = threading.Thread(target=_ping, args=(ip,),
                                      daemon=True)
            thread.start()
            threads.append(thread)
            if len(threads) >= 32:
                for t in threads:
                    t.join(timeout=3)
                threads = []
        for t in threads:
            t.join(timeout=3)
        codigo, saida = executor(["ip", "neigh", "show"],
                                 timeout=5)
        if codigo == 0:
            for aparelho in parse_ip_neigh(saida):
                try:
                    if ipaddress.ip_address(aparelho["ip"]) \
                            in rede:
                        aparelhos[aparelho["mac"]] = aparelho
                except Exception:
                    pass
    resultado = []
    for aparelho in aparelhos.values():
        if not aparelho.get("nome") and resolver is not None:
            try:
                aparelho["nome"] = resolver(aparelho["ip"]) or ""
            except Exception:
                aparelho["nome"] = ""
        resultado.append(aparelho)
    resultado.sort(key=lambda a: ipaddress.ip_address(a["ip"]))
    return resultado


class RegistroRede(object):
    """Aparelhos conhecidos/ignorados + historico, em arquivo
    local (rede_conhecidos.json)."""

    def __init__(self, caminho=None):
        self.caminho = caminho or caminho_rede_padrao()
        self._lock = threading.RLock()
        self._mtime = None
        self.dados = self._carregar()

    def _carregar(self):
        try:
            with open(self.caminho, encoding="utf-8") as f:
                dados = json.load(f)
            if isinstance(dados, dict) \
                    and isinstance(dados.get("aparelhos"), dict):
                try:
                    self._mtime = os.path.getmtime(self.caminho)
                except Exception:
                    self._mtime = None
                return dados
        except Exception:
            pass
        return {"aparelhos": {}}

    def _recarregar_se_mudou(self):
        """Outra instancia (chat nomeando, tela Diario) pode
        ter gravado depois desta nascer: reler antes de mexer
        pra nao sobrescrever nome dado pelo Carlos (v6.9.9)."""
        try:
            mtime = os.path.getmtime(self.caminho)
        except Exception:
            return
        if self._mtime is None or mtime != self._mtime:
            self.dados = self._carregar()

    def salvar(self):
        with self._lock:
            try:
                with open(self.caminho, "w",
                          encoding="utf-8") as f:
                    json.dump(self.dados, f, ensure_ascii=False,
                              indent=2)
                try:
                    self._mtime = os.path.getmtime(self.caminho)
                except Exception:
                    self._mtime = None
                return True
            except Exception:
                return False

    def garantir_proprio(self, agora=None, proprios=None):
        """O proprio PC no registro (v6.9.9): presente e
        conhecido sempre, um registro por interface/IP, nome
        dado pelo Carlos preservado. IP trocou (DHCP): o
        registro do mesmo MAC/interface acompanha. Devolve a
        lista dos registros proprios (dicts)."""
        agora = agora or datetime.now()
        agora_iso = agora.isoformat(timespec="seconds")
        if proprios is None:
            proprios = ips_proprios()
        with self._lock:
            self._recarregar_se_mudou()
            aparelhos = self.dados.setdefault("aparelhos", {})
            resultado = []
            chaves_vivas = set()
            for item in proprios or []:
                ip = str(item.get("ip") or "").strip()
                if not _ip_local_valido(ip):
                    continue
                interface = str(item.get("interface")
                                or "").strip()
                mac = normalizar_mac(item.get("mac"))
                # Chave: MAC real quando ha; senao a interface
                # (estavel); senao o proprio IP.
                chave = mac or ("proprio-%s" % interface
                                if interface else "proprio-%s" % ip)
                aparelho = aparelhos.get(chave)
                if aparelho is None:
                    # Registro antigo do proprio PC com outra
                    # chave (sem MAC antes, com MAC agora, ou
                    # IP novo): adota pra nao duplicar nem
                    # perder o nome dado.
                    for outra_chave, outro in list(
                            aparelhos.items()):
                        if not outro.get("proprio"):
                            continue
                        if outro.get("ip") == ip or (
                                interface and outro.get(
                                    "interface") == interface):
                            aparelho = outro
                            if outra_chave != chave:
                                del aparelhos[outra_chave]
                                aparelhos[chave] = aparelho
                            break
                if aparelho is None:
                    aparelho = {
                        "mac": chave, "ip": ip, "nome": "",
                        "nome_dado": "", "conhecido": True,
                        "ignorado": False,
                        "primeira_vez": agora_iso,
                        "ultima_vez": agora_iso,
                        "avisado_em": "", "presente": True,
                        "ausente_desde": ""}
                    aparelhos[chave] = aparelho
                aparelho["mac"] = chave
                aparelho["ip"] = ip
                aparelho["interface"] = interface
                aparelho["proprio"] = True
                aparelho["tipo"] = "computador"
                if not aparelho.get("nome"):
                    aparelho["nome"] = nome_computador() \
                        or "este computador"
                aparelho["conhecido"] = True
                aparelho["ignorado"] = False
                aparelho["presente"] = True
                aparelho["ausente_desde"] = ""
                aparelho["ultima_vez"] = agora_iso
                chaves_vivas.add(chave)
                resultado.append(dict(aparelho))
            # Interface que sumiu (cabo tirado): o registro
            # proprio dela sai da lista de presentes, mas o
            # nome dado fica guardado se ela voltar.
            for chave, aparelho in aparelhos.items():
                if aparelho.get("proprio") \
                        and chave not in chaves_vivas:
                    aparelho["presente"] = False
                    aparelho["ausente_desde"] = agora_iso
            if resultado or any(
                    a.get("proprio") for a in aparelhos.values()):
                self.salvar()
            return resultado

    def aparelhos(self):
        with self._lock:
            self._recarregar_se_mudou()
            lista = [dict(a) for a in
                     self.dados["aparelhos"].values()]
        # O proprio PC primeiro entre os presentes (v6.9.9):
        # ele e a casa, nao um vizinho a mais.
        lista.sort(key=lambda a: (
            not a.get("presente"), not a.get("proprio"),
            a.get("nome_dado") or a.get("nome")
            or a.get("ip") or ""))
        return lista

    def _obter(self, mac):
        return self.dados["aparelhos"].get(mac)

    def _chave(self, mac):
        """MAC normalizado ou chave existente (o proprio PC
        sem MAC lido vive numa chave 'proprio-...')."""
        chave = normalizar_mac(mac) or str(mac or "").strip()
        return chave if chave in self.dados["aparelhos"] else ""

    def nomear(self, mac, nome):
        nome = str(nome or "").strip()[:60]
        if not nome:
            return False
        with self._lock:
            self._recarregar_se_mudou()
            aparelho = self._obter(self._chave(mac))
            if aparelho is None:
                return False
            aparelho["nome_dado"] = nome
            aparelho["conhecido"] = True
            aparelho["ignorado"] = False
            return self.salvar()

    def nomear_alvo(self, nome, ip="", final="",
                    proprio=False, agora=None):
        """Nomeia pelo IP completo, pelo final do IP ou o
        proprio PC (v6.9.9, comando do chat). Devolve a lista
        de aparelhos nomeados (vazia se o alvo nao esta no
        registro — quem chama conta honesto, sem inventar)."""
        nome = str(nome or "").strip()[:60]
        if not nome:
            return []
        with self._lock:
            self.garantir_proprio(agora=agora)
            self._recarregar_se_mudou()
            aparelhos = list(
                self.dados["aparelhos"].values())
            if proprio:
                alvos = [a for a in aparelhos
                         if a.get("proprio")
                         and a.get("presente")]
                if not alvos:
                    alvos = [a for a in aparelhos
                             if a.get("proprio")]
            elif ip:
                alvos = [a for a in aparelhos
                         if a.get("ip") == str(ip).strip()]
            elif str(final) != "":
                alvos = [a for a in aparelhos
                         if str(a.get("ip") or "").rsplit(
                             ".", 1)[-1] == str(final)]
                # Final que e do proprio PC nomeia a casa,
                # mesmo se outro aparelho dividir o final.
                proprios = [a for a in alvos if a.get("proprio")]
                if proprios:
                    alvos = proprios
            else:
                alvos = []
            # Presente primeiro; nomeia um so (o proprio PC
            # nomeia todas as interfaces dele de uma vez).
            alvos.sort(key=lambda a: not a.get("presente"))
            if alvos and not all(a.get("proprio")
                                 for a in alvos):
                alvos = alvos[:1]
            for aparelho in alvos:
                aparelho["nome_dado"] = nome
                aparelho["conhecido"] = True
                aparelho["ignorado"] = False
            if alvos:
                self.salvar()
            return [dict(a) for a in alvos]

    def marcar_conhecido(self, mac, nome=""):
        with self._lock:
            self._recarregar_se_mudou()
            aparelho = self._obter(self._chave(mac))
            if aparelho is None:
                return False
            aparelho["conhecido"] = True
            aparelho["ignorado"] = False
            if str(nome or "").strip():
                aparelho["nome_dado"] = str(nome).strip()[:60]
            return self.salvar()

    def ignorar(self, mac):
        with self._lock:
            self._recarregar_se_mudou()
            aparelho = self._obter(self._chave(mac))
            # Ele nao ignora a propria casa (v6.9.9).
            if aparelho is None or aparelho.get("proprio"):
                return False
            aparelho["ignorado"] = True
            aparelho["conhecido"] = False
            return self.salvar()

    def esquecer(self, mac):
        with self._lock:
            self._recarregar_se_mudou()
            chave = self._chave(mac)
            aparelho = self._obter(chave)
            if aparelho is not None \
                    and not aparelho.get("proprio"):
                del self.dados["aparelhos"][chave]
                return self.salvar()
        return False

    def atualizar_identificacao(self, ip, nome="", tipo="",
                                fabricante="", modelo=""):
        """Descoberta mDNS/SSDP identificou quem e o IP:
        nomeia sozinho (nome_dado manual continua mandando)
        e marca conhecido. Devolve o MAC ou ''."""
        ip = str(ip or "").strip()
        if not ip:
            return ""
        with self._lock:
            self._recarregar_se_mudou()
            for mac, aparelho in self.dados["aparelhos"].items():
                if aparelho.get("ip") != ip:
                    continue
                if aparelho.get("proprio"):
                    # Anuncio do proprio PC (avahi dele mesmo):
                    # ja e conhecido, nome dado manda (v6.9.9).
                    return mac
                if nome:
                    aparelho["nome"] = str(nome).strip()[:60]
                for campo, valor in (
                        ("tipo", tipo),
                        ("fabricante", fabricante),
                        ("modelo", modelo)):
                    if valor:
                        aparelho[campo] = str(valor).strip()[:80]
                if tipo and tipo != "outro":
                    aparelho["conhecido"] = True
                    aparelho["ignorado"] = False
                self.salvar()
                return mac
        return ""

    def processar_varredura(self, vistos, agora=None,
                            proprios=None):
        """Atualiza historico e devolve eventos de aviso:
        [{tipo, aparelho, mensagem}] — so aparelho novo/
        desconhecido (ou que voltou apos ausencia longa)
        gera aviso; conhecido/ignorado nunca avisa."""
        agora = agora or datetime.now()
        agora_iso = agora.isoformat(timespec="seconds")
        eventos = []
        macs_vistos = set()
        with self._lock:
            # A casa entra antes da varredura (v6.9.9): o
            # proprio PC nunca e "aparelho novo" nem some.
            self.garantir_proprio(agora=agora,
                                  proprios=proprios)
            self._recarregar_se_mudou()
            ips_casa = {a.get("ip") for a in
                        self.dados["aparelhos"].values()
                        if a.get("proprio")}
            macs_casa = {chave for chave, a in
                         self.dados["aparelhos"].items()
                         if a.get("proprio")}
            for visto in vistos or []:
                mac = normalizar_mac(visto.get("mac"))
                if not mac:
                    continue
                if mac in macs_casa or visto.get("ip") in ips_casa:
                    macs_vistos.add(mac)
                    continue
                macs_vistos.add(mac)
                aparelho = self._obter(mac)
                if aparelho is None:
                    aparelho = {
                        "mac": mac, "ip": visto.get("ip", ""),
                        "nome": visto.get("nome", ""),
                        "nome_dado": "", "conhecido": False,
                        "ignorado": False,
                        "primeira_vez": agora_iso,
                        "ultima_vez": agora_iso,
                        "avisado_em": "", "presente": True,
                        "ausente_desde": ""}
                    self.dados["aparelhos"][mac] = aparelho
                    eventos.append(self._evento_novo(aparelho))
                    aparelho["avisado_em"] = agora_iso
                    continue
                voltou = not aparelho.get("presente")
                ausente_desde = aparelho.get("ausente_desde") or ""
                ultima_antes = aparelho.get("ultima_vez") or ""
                avisado_antes = aparelho.get("avisado_em") or ""
                aparelho["ip"] = visto.get("ip") \
                    or aparelho.get("ip", "")
                if visto.get("nome"):
                    aparelho["nome"] = visto["nome"]
                aparelho["ultima_vez"] = agora_iso
                aparelho["presente"] = True
                aparelho["ausente_desde"] = ""
                if voltou and not aparelho.get("conhecido") \
                        and not aparelho.get("ignorado"):
                    # v7.12.4: sumir numa varredura e
                    # voltar na seguinte nao realerta.
                    # So ausencia longa (6 h) reavisa;
                    # sem data confiavel, vale o ultimo
                    # aviso (nunca avisado = avisa).
                    reavisar = not avisado_antes
                    for referencia in (ausente_desde,
                                       ultima_antes,
                                       avisado_antes):
                        if not referencia:
                            continue
                        try:
                            ausencia = agora - \
                                datetime.fromisoformat(
                                    referencia)
                        except Exception:
                            continue
                        reavisar = ausencia >= timedelta(
                            seconds=AUSENCIA_PARA_REAVISAR_S)
                        break
                    if reavisar:
                        eventos.append(
                            self._evento_novo(aparelho,
                                              voltou=True))
                        aparelho["avisado_em"] = agora_iso
            for mac, aparelho in self.dados["aparelhos"].items():
                if mac not in macs_vistos \
                        and aparelho.get("presente") \
                        and not aparelho.get("proprio"):
                    aparelho["presente"] = False
                    aparelho["ausente_desde"] = agora_iso
            self.salvar()
        # v7.16.1 (Prova Real): varios desconhecidos
        # na mesma varredura = UM aviso so, listando
        # todos. Nada de 3 alertas seguidos no meio
        # da conversa.
        if len(eventos) > 1:
            rotulos = []
            for evento in eventos:
                aparelho = evento.get("aparelho") or {}
                nome = aparelho.get("nome_dado") \
                    or aparelho.get("nome") or ""
                rotulos.append(
                    "%s (%s)" % (nome, aparelho.get("ip"))
                    if nome else str(aparelho.get("ip")))
            eventos = [{
                "tipo": "aparelhos_desconhecidos",
                "aparelhos": [e.get("aparelho")
                              for e in eventos],
                "aparelho": eventos[0].get("aparelho"),
                "mensagem": (
                    "%d aparelhos desconhecidos na sua "
                    "rede, Senhor: %s. Conhece algum? "
                    "Dá pra nomear ou ignorar em "
                    "Configurações → Diário, aba Rede "
                    "Wi-Fi." % (len(rotulos),
                                ", ".join(rotulos))),
                "importante": True}]
        return eventos

    def _evento_novo(self, aparelho, voltou=False):
        nome = aparelho.get("nome_dado") \
            or aparelho.get("nome") or ""
        rotulo = ("%s (%s)" % (nome, aparelho["ip"])) if nome \
            else aparelho["ip"]
        if voltou:
            mensagem = ("Aquele aparelho desconhecido voltou pra "
                        "sua rede: %s — você conhece?"
                        % rotulo)
        else:
            mensagem = ("Aparelho novo na sua rede: %s "
                        "— você conhece? Dá pra nomear ou "
                        "ignorar em Configurações -> Diário, aba "
                        "Rede Wi-Fi." % rotulo)
        return {"tipo": "aparelho_desconhecido",
                "aparelho": dict(aparelho), "mensagem": mensagem,
                "importante": True}

    def resumo_presentes(self):
        # A casa sempre na lista (v6.9.9).
        try:
            self.garantir_proprio()
        except Exception:
            pass
        presentes = [a for a in self.aparelhos()
                     if a.get("presente")]
        if not presentes:
            return ("Não vi nenhum aparelho na rede na última "
                    "varredura (a vigia roda com o Ultron "
                    "aberto e o PC na rede).")
        linhas = ["Aparelhos na sua rede agora (%d):"
                  % len(presentes)]
        for aparelho in presentes[:12]:
            nome = aparelho.get("nome_dado") \
                or aparelho.get("nome") or "sem nome"
            if aparelho.get("proprio"):
                nome += " — este computador, onde eu moro"
            estado = ("conhecido" if aparelho.get("conhecido")
                      else "ignorado" if aparelho.get("ignorado")
                      else "desconhecido")
            detalhe = " ".join(p for p in (
                aparelho.get("tipo") or "",
                aparelho.get("fabricante") or "",
                aparelho.get("modelo") or "") if p)
            linhas.append("• %s%s — %s, MAC %s (%s)" % (
                nome,
                (" (%s)" % detalhe) if detalhe else "",
                aparelho.get("ip", ""), aparelho["mac"],
                estado))
        return "\n".join(linhas)
