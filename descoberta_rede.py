# descoberta_rede.py — Ultron v6.9.9 (base v6.8.4)
# v6.9.9 (TV do Carlos): DIAL entra na identificacao —
# ST urn:dial-multiscreen-org e o cabecalho Application-URL
# da descricao sao o caminho aberto e educado pra abrir o
# YouTube na TV (tv.py), pedindo permissao na tela dela.
# TV nova: identifica marca/modelo, nomeia, conta e oferece
# configurar. Cast anunciado (_googlecast) tambem e sinal.
# v6.9.9 (exemplo do Carlos): sede de sabedoria na rede e
# identificar AGRESSIVAMENTE pelo que o aparelho anuncia
# de si — nome, IP, MAC, fabricante, modelo, tipo, servicos
# abertos (mDNS/SSDP/descricao UPnP aberta). Analogia dele:
# saber de uma pessoa o que e visivel, nunca invadir a
# privacidade. REGRA DURA: nunca entrar em conta, banco,
# arquivo, foto, conversa ou dado pessoal de ninguem;
# nunca tentar senha nem explorar falha. So o anunciado/
# aberto na rede de casa; o resto ele conta honesto que
# nao sabe. O que descobre, nomeia, guarda e conta.
# Descoberta de aparelhos na rede local do Carlos, alem da
# varredura IP/MAC (rede_vigia.py): ele escuta anuncios
# mDNS/SSDP com stdlib pura (socket multicast, parsing leve
# de SSDP LOCATION e de mDNS PTR/SRV/TXT/A), identifica
# tipo e modelo (ar-condicionado, TV, celular, PC...),
# nomeia sozinho pelo nome amigavel do anuncio e tenta o
# caminho aberto conhecido (descricao UPnP no LOCATION,
# servico mDNS anunciado).
#
# Honestidade: identificar nao e controlar. Ar-condicionado
# inteligente quase sempre pede aplicativo/conta do
# fabricante (nuvem, token): nesse caso ele diz isso na
# Conversa e pede ajuda a Muse pelo correio, em vez de
# fingir que conectou. TV/PC com caminho aberto (UPnP/DLNA,
# SSH, SMB, ADB) ele enxerga e identifica; pareamento e
# credencial continuam sendo do Carlos, nunca pelo chat.
#
# Leve: escuta curta e espacada (quem chama e o Modo Vivo,
# respeitando silencio da madrugada), cache em arquivo
# local, aviso uma vez por aparelho identificado (repetir
# anuncio nao vira spam). So rede local privada: descricao
# UPnP so e buscada em IP privado, sem credencial na URL.
# Sem Qt, sem dependencia nova.
import hashlib
import ipaddress
import json
import os
import re
import socket
import struct
import threading
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "descoberta_estado.json"
ENDERECO_SSDP = ("239.255.255.250", 1900)
ENDERECO_MDNS = ("224.0.0.251", 5353)
MAX_PACOTES = 200
MAX_BYTES_DESCRICAO = 256 * 1024

# Servicos mDNS que contam a historia da casa dele.
SERVICOS_MDNS = (
    "_services._dns-sd._udp.local",
    "_airplay._tcp.local", "_raop._tcp.local",
    "_googlecast._tcp.local", "_androidtvremote2._tcp.local",
    "_adb-tls-connect._tcp.local", "_adb-tls-pairing._tcp.local",
    "_adb._tcp.local",  # v7.10.4: redescobrir porta ADB da TV
    "_kdeconnect._udp.local", "_hap._tcp.local",
    "_homekit._tcp.local", "_miio._udp.local",
    "_shelly._tcp.local", "_esphomelib._tcp.local",
    "_ssh._tcp.local", "_smb._tcp.local",
    "_workstation._tcp.local", "_http._tcp.local",
    "_ipp._tcp.local", "_printer._tcp.local",
    "_spotify-connect._tcp.local", "_daap._tcp.local",
)

_MARCAS = (
    "Midea", "Gree", "Daikin", "Fujitsu", "Carrier",
    "Springer", "Consul", "Electrolux", "Brastemp",
    "Samsung", "LG", "Philips", "Sony", "TCL", "Hisense",
    "Panasonic", "Toshiba", "Hitachi", "Xiaomi", "Roku",
    "Amazon", "Google", "Apple", "Tuya", "SmartLife",
    "Positivo", "Multilaser", "Agratto", "Elgin", "Komeco",
    "York", "Trane", "Lennox", "Bosch", "Siemens",
)
_DOCUMENTO_RE = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")
_TXT_PROIBIDO = ("token", "password", "senha", "secret",
                 "serial", "mac", "uuid", "key", "auth")


from texto_comum import sem_acento as _sem_acento


def _limpo(texto):
    return re.sub(r"\s+", " ",
                  _sem_acento(texto).lower()).strip()


def _sanitizar(texto, limite=80):
    texto = re.sub(r"[\x00-\x1f\x7f<>]", " ",
                   str(texto or ""))
    texto = _DOCUMENTO_RE.sub("[documento removido]", texto)
    return re.sub(r"\s+", " ", texto).strip()[:limite]


def _hash_curto(texto):
    return hashlib.sha256(
        str(texto or "").encode("utf-8", "replace")
    ).hexdigest()[:16]


# ------------------------------------------------------------- SSDP --
def montar_msearch_ssdp():
    return (
        "M-SEARCH * HTTP/1.1\r\n"
        "HOST: 239.255.255.250:1900\r\n"
        "MAN: \"ssdp:discover\"\r\n"
        "MX: 2\r\n"
        "ST: ssdp:all\r\n"
        "\r\n").encode("ascii")


def parse_ssdp(dados, ip_origem=""):
    """Resposta/NOTIFY SSDP -> aparelho ou None. So os
    cabecalhos que identificam (LOCATION, ST, USN, SERVER);
    USN vira hash (identificador nao fica guardado)."""
    if isinstance(dados, bytes):
        texto = dados.decode("utf-8", "replace")
    else:
        texto = str(dados or "")
    linhas = texto.splitlines()
    if not linhas or not re.match(
            r"(HTTP/1\.[01] 200|NOTIFY \* HTTP)", linhas[0]):
        return None
    cabecalhos = {}
    for linha in linhas[1:]:
        if ":" not in linha:
            continue
        nome, valor = linha.split(":", 1)
        cabecalhos[nome.strip().lower()] = valor.strip()
    location = cabecalhos.get("location", "")
    st = cabecalhos.get("st") or cabecalhos.get("nt") or ""
    usn = cabecalhos.get("usn", "")
    server = cabecalhos.get("server", "")
    if not (location or st or usn):
        return None
    ip = _sanitizar(ip_origem, 45)
    if not ip and location:
        m = re.search(r"https?://(\d+\.\d+\.\d+\.\d+)",
                      location)
        ip = m.group(1) if m else ""
    application_url = cabecalhos.get("application-url", "")
    if application_url and not _url_local_segura(
            application_url.rstrip("/") + "/"):
        application_url = ""
    aparelho = {
        "nome": "", "tipo": "outro", "fabricante": "",
        "modelo": "", "ip": ip, "fonte": "ssdp",
        "application_url": application_url[:300],
        "servico": _sanitizar(st, 120),
        "location": location[:300],
        "server": _sanitizar(server, 120),
        "usn_hash": _hash_curto(usn) if usn else "",
        "txt": {}, "porta": 0, "host": "",
        "servicos": [_sanitizar(st, 120)] if st else [],
        "exige_app": False, "caminho_aberto": "",
        "descricao_ok": False,
    }
    return classificar(aparelho)


# ------------------------------------------------------------- mDNS --
def _codificar_nome_dns(nome):
    partes = []
    for rotulo in nome.rstrip(".").split("."):
        bruto = rotulo.encode("utf-8")[:63]
        partes.append(bytes([len(bruto)]) + bruto)
    return b"".join(partes) + b"\x00"


def montar_consulta_mdns(servicos=SERVICOS_MDNS):
    """Consulta PTR pros servicos da casa (resposta unicast
    preferida: nao precisa brigar pela porta 5353)."""
    corpo = []
    for servico in servicos:
        corpo.append(_codificar_nome_dns(servico)
                     + struct.pack(">HH", 12, 0x8001))
    cabecalho = struct.pack(">HHHHHH", 0, 0, len(corpo),
                            0, 0, 0)
    return cabecalho + b"".join(corpo)


def _ler_nome_dns(dados, posicao, profundidade=0):
    """Nome DNS com compressao. (nome, posicao_seguinte)."""
    rotulos = []
    seguinte = None
    saltos = 0
    while posicao < len(dados):
        tamanho = dados[posicao]
        if tamanho == 0:
            posicao += 1
            break
        if tamanho & 0xC0 == 0xC0:
            if posicao + 1 >= len(dados) or saltos > 10:
                break
            ponteiro = ((tamanho & 0x3F) << 8) \
                | dados[posicao + 1]
            if seguinte is None:
                seguinte = posicao + 2
            posicao = ponteiro
            saltos += 1
            continue
        posicao += 1
        rotulo = dados[posicao:posicao + tamanho]
        rotulos.append(rotulo.decode("utf-8", "replace"))
        posicao += tamanho
    return ".".join(rotulos), (seguinte
                               if seguinte is not None
                               else posicao)


def parse_mdns(dados, ip_origem=""):
    """Pacote mDNS -> [aparelho]. PTR/SRV/TXT/A agrupados
    pela instancia; TXT sensivel (token/serial/mac) fora."""
    if not isinstance(dados, (bytes, bytearray)) \
            or len(dados) < 12:
        return []
    dados = bytes(dados)
    try:
        _id, _flags, qd, an, ns, ar = struct.unpack(
            ">HHHHHH", dados[:12])
    except Exception:
        return []
    posicao = 12
    for _ in range(qd):
        _nome, posicao = _ler_nome_dns(dados, posicao)
        posicao += 4
    registros = []
    for _ in range(an + ns + ar):
        if posicao >= len(dados):
            break
        nome, posicao = _ler_nome_dns(dados, posicao)
        if posicao + 10 > len(dados):
            break
        tipo, _classe, _ttl, rdlen = struct.unpack(
            ">HHIH", dados[posicao:posicao + 10])
        posicao += 10
        rdata_inicio = posicao
        rdata = dados[posicao:posicao + rdlen]
        posicao += rdlen
        registros.append((nome, tipo, rdata, rdata_inicio))
    instancias = {}
    enderecos = {}
    for nome, tipo, rdata, inicio in registros:
        if tipo == 1 and len(rdata) == 4:  # A
            enderecos[nome.lower()] = socket.inet_ntoa(rdata)
    for nome, tipo, rdata, inicio in registros:
        if tipo == 12:  # PTR: servico -> instancia
            instancia, _p = _ler_nome_dns(dados, inicio)
            if instancia:
                reg = instancias.setdefault(
                    instancia.lower(),
                    {"instancia": instancia,
                     "servico": nome, "txt": {},
                     "porta": 0, "host": ""})
                reg["servico"] = nome
        elif tipo == 33 and len(rdata) >= 7:  # SRV
            porta = struct.unpack(">H", rdata[4:6])[0]
            host, _p = _ler_nome_dns(dados, inicio + 6)
            reg = instancias.setdefault(
                nome.lower(),
                {"instancia": nome, "servico": "",
                 "txt": {}, "porta": 0, "host": ""})
            reg["porta"] = int(porta)
            reg["host"] = host
            if not reg["servico"]:
                m = re.search(r"(\._[^.]+\._(?:tcp|udp)\.local)$",
                              nome.lower())
                reg["servico"] = m.group(1)[1:] if m else ""
        elif tipo == 16:  # TXT
            txt = {}
            i = 0
            while i < len(rdata):
                tamanho = rdata[i]
                i += 1
                pedaco = rdata[i:i + tamanho].decode(
                    "utf-8", "replace")
                i += tamanho
                if "=" in pedaco:
                    chave, valor = pedaco.split("=", 1)
                    chave = chave.strip().lower()
                    if chave == "id" or any(
                            p in chave
                            for p in _TXT_PROIBIDO):
                        continue
                    txt[chave] = _sanitizar(valor, 80)
            reg = instancias.setdefault(
                nome.lower(),
                {"instancia": nome, "servico": "",
                 "txt": {}, "porta": 0, "host": ""})
            reg["txt"].update(txt)
            if not reg["servico"]:
                m = re.search(r"(\._[^.]+\._(?:tcp|udp)\.local)$",
                              nome.lower())
                reg["servico"] = m.group(1)[1:] if m else ""
    aparelhos = []
    for reg in instancias.values():
        instancia = reg["instancia"]
        servico = reg["servico"].lower()
        if servico.startswith("_services."):
            continue
        rotulo = instancia
        if servico and instancia.lower().endswith(
                "." + servico):
            rotulo = instancia[:-(len(servico) + 1)]
        txt = reg["txt"]
        nome = txt.get("fn") or txt.get("name") \
            or rotulo.replace("\\032", " ")
        ip = enderecos.get(reg["host"].lower(), "") \
            or _sanitizar(ip_origem, 45)
        aparelho = {
            "nome": _sanitizar(nome, 60), "tipo": "outro",
            "fabricante": _sanitizar(
                txt.get("manufacturer") or txt.get("mf")
                or txt.get("brand") or "", 60),
            "modelo": _sanitizar(
                txt.get("model") or txt.get("md")
                or txt.get("modelo") or txt.get("ty")
                or "", 80),
            "ip": ip, "fonte": "mdns",
            "servico": _sanitizar(servico, 120),
            "location": "", "server": "",
            "usn_hash": _hash_curto(instancia.lower()),
            "txt": txt, "porta": int(reg["porta"] or 0),
            "servicos": [_sanitizar(servico, 120)]
            if servico else [],
            "host": _sanitizar(reg["host"], 80),
            "exige_app": False, "caminho_aberto": "",
            "descricao_ok": False,
        }
        aparelhos.append(classificar(aparelho))
    return aparelhos


# ------------------------------------------------- descricao UPnP --
def _url_local_segura(url):
    m = re.match(r"^http://(\d+\.\d+\.\d+\.\d+)"
                 r"(?::(\d{1,5}))?(/[^?\s]*)?(?:\?\S*)?$",
                 str(url or "").strip())
    if not m:
        return False
    try:
        endereco = ipaddress.ip_address(m.group(1))
    except Exception:
        return False
    if not endereco.is_private or endereco.is_loopback \
            or endereco.is_link_local \
            or endereco.is_multicast:
        return False
    if m.group(2) and not (1 <= int(m.group(2)) <= 65535):
        return False
    return True


class _RedirecionamentoLocal(
        urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers,
                         newurl):
        if not _url_local_segura(newurl):
            return None
        return super().redirect_request(
            req, fp, code, msg, headers, newurl)


def _baixar_descricao(url, timeout=3):
    abertura = urllib.request.build_opener(
        _RedirecionamentoLocal())
    pedido = urllib.request.Request(
        url, headers={"User-Agent": "Ultron/7.10.5"})
    with abertura.open(pedido, timeout=timeout) as resp:
        cabecalhos = {str(k).lower(): str(v)
                      for k, v in resp.headers.items()}
        return resp.read(MAX_BYTES_DESCRICAO + 1), cabecalhos


def parse_descricao_upnp(dados):
    """XML de descricao UPnP -> campos que identificam.
    Sem DOCTYPE/entidade externa; serial/UDN nao guardados
    (UDN vira hash pra deduplicar)."""
    if isinstance(dados, str):
        dados = dados.encode("utf-8", "replace")
    if not dados or len(dados) > MAX_BYTES_DESCRICAO:
        return {}
    if b"<!DOCTYPE" in dados or b"<!ENTITY" in dados:
        return {}
    try:
        raiz = ET.fromstring(dados)
    except Exception:
        return {}
    campos = {}
    for elemento in raiz.iter():
        nome = elemento.tag.rsplit("}", 1)[-1].lower()
        valor = _sanitizar(elemento.text or "", 100)
        if not valor:
            continue
        if nome == "friendlyname" and "nome" not in campos:
            campos["nome"] = valor
        elif nome == "manufacturer" \
                and "fabricante" not in campos:
            campos["fabricante"] = valor
        elif nome == "modelname" and "modelo" not in campos:
            campos["modelo"] = valor
        elif nome == "modelnumber":
            campos["modelo_numero"] = valor
        elif nome == "devicetype" \
                and "device_type" not in campos:
            campos["device_type"] = valor
        elif nome == "udn" and "udn_hash" not in campos:
            campos["udn_hash"] = _hash_curto(valor)
    if campos.get("modelo_numero") and campos.get("modelo") \
            and campos["modelo_numero"] not in campos["modelo"]:
        campos["modelo"] = "%s %s" % (
            campos["modelo"], campos["modelo_numero"])
    campos.pop("modelo_numero", None)
    return campos


def buscar_descricao_upnp(location, fetcher=None, timeout=3):
    """Busca a descricao SO em IP privado local, curta e
    com teto de tamanho. {} se nao der (honesto, sem travar)."""
    if not _url_local_segura(location):
        return {}
    try:
        dados = (fetcher or _baixar_descricao)(
            location, timeout=timeout)
    except TypeError:
        try:
            dados = fetcher(location)
        except Exception:
            return {}
    except Exception:
        return {}
    cabecalhos = {}
    if isinstance(dados, tuple) and len(dados) == 2:
        dados, cabecalhos = dados
    campos = parse_descricao_upnp(dados)
    # DIAL: Application-URL vem no cabecalho da descricao.
    application_url = str(
        (cabecalhos or {}).get("application-url") or "")
    if application_url and _url_local_segura(
            application_url.rstrip("/") + "/"):
        campos["application_url"] = application_url[:300]
    return campos


# ------------------------------------------------------ classificar --
def classificar(aparelho):
    """Tipo/fabricante/modelo/exige_app pelo anuncio."""
    txt = aparelho.get("txt") or {}
    blob = _limpo(" ".join(str(v) for v in (
        aparelho.get("nome"), aparelho.get("servico"),
        aparelho.get("server"), aparelho.get("fabricante"),
        aparelho.get("modelo"),
        aparelho.get("device_type", ""),
        " ".join(txt.values())) if v))
    servico = _limpo(aparelho.get("servico"))
    if not aparelho.get("fabricante"):
        for marca in _MARCAS:
            if re.search(r"\b%s\b" % re.escape(_limpo(marca)),
                         blob):
                aparelho["fabricante"] = marca
                break
    tipo = "outro"
    if re.search(r"air.?condition|ar-condicionado|hvac|"
                 r"climate|thermostat|termostato|split|"
                 r"miio|tuya|smartlife", blob) or (
                     aparelho.get("fabricante") in (
                         "Midea", "Gree", "Daikin", "Carrier",
                         "Springer", "Agratto", "Komeco")
                     and re.search(r"air|clima|split|inverter",
                                   blob)):
        tipo = "ar-condicionado"
    elif re.search(r"xbox|aurora|freestyle|fsd",
                   blob):
        # Xbox (o do Carlos tem desbloqueio RGH): so o
        # anunciado; FTP do Aurora/FSD so oferecido com
        # permissao, jogo/save nunca sem ele pedir.
        tipo = "xbox"
        if not aparelho.get("fabricante"):
            aparelho["fabricante"] = "Microsoft"
    elif re.search(r"mediarenderer|media renderer|"
                   r"television|\btv\b|bravia|webos|tizen|"
                   r"androidtv|googlecast|chromecast|roku|"
                   r"ambilight|appletv|apple tv|dlna|"
                   r"dial-multiscreen|\bdial\b", blob) or \
            aparelho.get("application_url"):
        tipo = "tv"
    elif "_kdeconnect" in servico or re.search(
            r"iphone|galaxy|smartphone|celular", blob):
        tipo = "celular"
    elif re.search(r"_ipp|_printer|impressora|printer",
                   blob):
        tipo = "impressora"
    elif re.search(r"_workstation|_ssh|_smb|macbook|imac|"
                   r"desktop|notebook|windows|linux|"
                   r"computador", blob):
        tipo = "pc"
    elif "_adb-tls" in servico:
        tipo = "android"
    elif re.search(r"_raop|spotify-connect|sonos|echo|"
                   r"alexa|homepod|soundbar|caixa de som",
                   blob):
        tipo = "som"
    elif re.search(r"internetgateway|router|roteador|"
                   r"gateway", blob):
        tipo = "roteador"
    elif re.search(r"_hap|homekit|shelly|esphome", blob):
        tipo = "casa-inteligente"
    aparelho["tipo"] = tipo

    caminho = ""
    exige_app = False
    if tipo == "ar-condicionado":
        # Quase sempre app/conta/nuvem/token do fabricante.
        exige_app = True
        caminho = ("descricao UPnP/anuncio local"
                   if aparelho.get("descricao_ok")
                   or aparelho.get("location")
                   else "anuncio na rede local")
    elif tipo == "xbox":
        servicos_blob = " ".join(
            aparelho.get("servicos") or []).lower()
        caminho = ("FTP do Aurora/FSD anunciado (só com "
                   "a sua permissão; jogo/save eu não "
                   "mexo sem você pedir)"
                   if ("ftp" in blob or "ftp" in servicos_blob
                       or "21" in servicos_blob)
                   else "")
    elif tipo == "tv":
        # v7.7.4: TV so pelo assistente da casa.
        caminho = ("assistente da casa (integracao "
                   "da TV/Roku nele)")
    elif tipo == "celular":
        caminho = "KDE Connect"
    elif tipo == "pc":
        caminho = "SSH/SMB anunciado na rede"
    elif tipo == "android":
        caminho = "ADB por rede (pareamento na tela)"
    elif tipo == "casa-inteligente":
        exige_app = True
        caminho = "anuncio local (HomeKit/app do fabricante)"
    modelo = aparelho.get("modelo") or ""
    fabricante = aparelho.get("fabricante") or ""
    if fabricante and modelo.lower().startswith(
            fabricante.lower() + " "):
        aparelho["modelo"] = modelo[len(fabricante) + 1:]
    aparelho["caminho_aberto"] = caminho
    aparelho["exige_app"] = exige_app
    if not aparelho.get("nome"):
        partes = [tipo if tipo != "outro" else "aparelho",
                  aparelho.get("fabricante") or "",
                  aparelho.get("modelo") or ""]
        aparelho["nome"] = _sanitizar(
            " ".join(p for p in partes if p), 60)
    return aparelho


def identificado(aparelho):
    return aparelho.get("tipo") not in ("", "outro") or bool(
        aparelho.get("fabricante")
        and aparelho.get("modelo"))


def chave_aparelho(aparelho):
    if aparelho.get("usn_hash"):
        return "u:" + aparelho["usn_hash"]
    base = "%s|%s|%s" % (
        aparelho.get("ip", ""),
        _limpo(aparelho.get("nome")),
        _limpo(aparelho.get("servico")))
    return "h:" + _hash_curto(base)


# ---------------------------------------------------------- escuta --
def _escutar_ativo(endereco, pacote, timeout, fabrica=None):
    """Manda a consulta multicast e coleta respostas
    unicast por uma janela curta. [(bytes, ip)]."""
    fabrica = fabrica or (
        lambda: socket.socket(socket.AF_INET,
                              socket.SOCK_DGRAM))
    sock = fabrica()
    respostas = []
    try:
        sock.settimeout(0.5)
        try:
            sock.setsockopt(socket.IPPROTO_IP,
                            socket.IP_MULTICAST_TTL, 2)
        except Exception:
            pass
        sock.sendto(pacote, endereco)
        fim = time.time() + max(0.5, float(timeout))
        while time.time() < fim \
                and len(respostas) < MAX_PACOTES:
            try:
                dados, origem = sock.recvfrom(8192)
            except socket.timeout:
                continue
            except Exception:
                break
            respostas.append((dados, origem[0]))
    except Exception:
        pass
    finally:
        try:
            sock.close()
        except Exception:
            pass
    return respostas


def _escutar_passivo(endereco, timeout, destino):
    """Anuncios espontaneos (NOTIFY/mDNS) na mesma janela
    curta, se der pra entrar no grupo multicast."""
    sock = None
    try:
        sock = socket.socket(socket.AF_INET,
                             socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET,
                        socket.SO_REUSEADDR, 1)
        sock.bind(("", endereco[1]))
        grupo = socket.inet_aton(endereco[0])
        sock.setsockopt(
            socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP,
            struct.pack("4sL", grupo, socket.INADDR_ANY))
        sock.settimeout(0.5)
        fim = time.time() + max(0.5, float(timeout))
        while time.time() < fim and len(destino) < MAX_PACOTES:
            try:
                dados, origem = sock.recvfrom(8192)
            except socket.timeout:
                continue
            except Exception:
                break
            destino.append((dados, origem[0]))
    except Exception:
        pass
    finally:
        if sock is not None:
            try:
                sock.close()
            except Exception:
                pass


def escutar_ssdp(timeout=2.5, fabrica_socket=None,
                 passivo=True):
    respostas = []
    fio = None
    if passivo and fabrica_socket is None:
        fio = threading.Thread(
            target=_escutar_passivo,
            args=(ENDERECO_SSDP, timeout, respostas),
            daemon=True)
        fio.start()
    respostas.extend(_escutar_ativo(
        ENDERECO_SSDP, montar_msearch_ssdp(), timeout,
        fabrica_socket))
    if fio is not None:
        fio.join(timeout=1)
    return respostas[:MAX_PACOTES]


def escutar_mdns(timeout=2.5, fabrica_socket=None,
                 passivo=True, servicos=None):
    respostas = []
    fio = None
    if passivo and fabrica_socket is None:
        fio = threading.Thread(
            target=_escutar_passivo,
            args=(ENDERECO_MDNS, timeout, respostas),
            daemon=True)
        fio.start()
    respostas.extend(_escutar_ativo(
        ENDERECO_MDNS,
        montar_consulta_mdns(servicos or SERVICOS_MDNS),
        timeout, fabrica_socket))
    if fio is not None:
        fio.join(timeout=1)
    return respostas[:MAX_PACOTES]


def _fundir(aparelhos):
    """Mesmo aparelho por SSDP+mDNS vira um so (por IP+tipo
    ou hash), juntando o que cada anuncio contou."""
    fundidos = {}
    for aparelho in aparelhos:
        chave = chave_aparelho(aparelho)
        for existente_chave, existente in list(
                fundidos.items()):
            if existente_chave == chave or (
                    aparelho.get("ip")
                    and existente.get("ip")
                    == aparelho.get("ip")
                    and existente.get("tipo")
                    == aparelho.get("tipo")
                    and aparelho.get("tipo") != "outro"):
                chave = existente_chave
                break
        if chave not in fundidos:
            fundidos[chave] = dict(aparelho)
            continue
        atual = fundidos[chave]
        for campo in ("nome", "fabricante", "modelo", "ip",
                      "location", "server", "host",
                      "application_url", "caminho_aberto"):
            if not atual.get(campo) and aparelho.get(campo):
                atual[campo] = aparelho[campo]
        if aparelho.get("descricao_ok"):
            atual["descricao_ok"] = True
        atual["exige_app"] = bool(
            atual.get("exige_app")
            or aparelho.get("exige_app"))
        servicos = list(atual.get("servicos") or [])
        for servico in aparelho.get("servicos") or []:
            if servico and servico not in servicos:
                servicos.append(servico)
        atual["servicos"] = servicos[:8]
        fontes = set(str(atual.get("fonte", "")).split("+"))
        fontes.add(aparelho.get("fonte", ""))
        atual["fonte"] = "+".join(sorted(f for f in fontes if f))
        classificar(atual)
    return list(fundidos.values())


def descobrir(timeout_ssdp=2.5, timeout_mdns=2.5,
              transporte_ssdp=None, transporte_mdns=None,
              fetcher=None, buscar_descricao=True):
    """Uma rodada curta de descoberta. Transportes
    injetaveis (teste): callable(timeout)->[(bytes, ip)]."""
    aparelhos = []
    try:
        respostas = (transporte_ssdp(timeout_ssdp)
                     if transporte_ssdp
                     else escutar_ssdp(timeout_ssdp))
    except Exception:
        respostas = []
    for dados, ip in respostas or []:
        aparelho = parse_ssdp(dados, ip)
        if aparelho:
            aparelhos.append(aparelho)
    try:
        respostas = (transporte_mdns(timeout_mdns)
                     if transporte_mdns
                     else escutar_mdns(timeout_mdns))
    except Exception:
        respostas = []
    for dados, ip in respostas or []:
        aparelhos.extend(parse_mdns(dados, ip))
    # Caminho aberto: descricao UPnP do LOCATION (so IP
    # privado, curta). Identifica fabricante/modelo.
    if buscar_descricao:
        for aparelho in aparelhos:
            if aparelho.get("location"):
                descricao = buscar_descricao_upnp(
                    aparelho["location"], fetcher=fetcher)
                if descricao:
                    aparelho["descricao_ok"] = True
                    for campo in ("nome", "fabricante",
                                  "modelo", "device_type"):
                        if descricao.get(campo):
                            aparelho[campo] = descricao[campo]
                    if descricao.get("udn_hash"):
                        aparelho["usn_hash"] = \
                            descricao["udn_hash"]
                    if descricao.get("application_url"):
                        aparelho["application_url"] = \
                            descricao["application_url"]
                    classificar(aparelho)
    return _fundir(aparelhos)


# ------------------------------------------------- registro/cache --
def caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_DESCOBERTA_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


class RegistroDescoberta(object):
    """Cache local dos aparelhos identificados. Aviso uma
    vez por aparelho: anuncio repetido atualiza a ultima
    vez, sem spam."""

    def __init__(self, caminho=None, pasta_dados=None):
        self.caminho = caminho or caminho_estado(pasta_dados)
        self._lock = threading.RLock()
        self.dados = self._carregar()

    def _carregar(self):
        try:
            with open(self.caminho, encoding="utf-8") as f:
                dados = json.load(f)
            if isinstance(dados, dict) and isinstance(
                    dados.get("aparelhos"), dict):
                return dados
        except Exception:
            pass
        return {"aparelhos": {}}

    def salvar(self):
        with self._lock:
            try:
                os.makedirs(
                    os.path.dirname(self.caminho) or ".",
                    exist_ok=True)
                with open(self.caminho, "w",
                          encoding="utf-8") as f:
                    json.dump(self.dados, f,
                              ensure_ascii=False, indent=2)
                return True
            except Exception:
                return False

    def aparelhos(self):
        with self._lock:
            return [dict(a) for a in
                    self.dados["aparelhos"].values()]

    def marcar_pedido_muse(self, chave, agora=None):
        agora = agora or datetime.now()
        with self._lock:
            registro = self.dados["aparelhos"].get(chave)
            if registro is None:
                return False
            registro["pedido_muse_em"] = agora.isoformat(
                timespec="seconds")
            return self.salvar()

    def processar(self, aparelhos, agora=None):
        """Atualiza o cache e devolve eventos de aparelho
        novo IDENTIFICADO (uma vez so por aparelho)."""
        agora = agora or datetime.now()
        agora_iso = agora.isoformat(timespec="seconds")
        eventos = []
        with self._lock:
            for aparelho in aparelhos or []:
                chave = chave_aparelho(aparelho)
                registro = self.dados["aparelhos"].get(chave)
                if registro is None:
                    registro = {
                        "chave": chave, "nome": "",
                        "tipo": "outro", "fabricante": "",
                        "modelo": "", "ip": "",
                        "mac": "", "fonte": "",
                        "servico": "", "servicos": [],
                        "application_url": "",
                        "exige_app": False,
                        "caminho_aberto": "",
                        "descricao_ok": False,
                        "primeira_vez": agora_iso,
                        "ultima_vez": agora_iso,
                        "avisado_em": "",
                        "pedido_muse_em": "",
                    }
                    self.dados["aparelhos"][chave] = registro
                for campo in ("nome", "tipo", "fabricante",
                              "modelo", "ip", "mac", "fonte",
                              "servico", "application_url",
                              "caminho_aberto"):
                    if aparelho.get(campo) and (
                            campo != "tipo"
                            or aparelho[campo] != "outro"
                            or registro[campo] == "outro"):
                        registro[campo] = aparelho[campo]
                servicos = list(registro.get("servicos") or [])
                for servico in aparelho.get("servicos") or []:
                    if servico and servico not in servicos:
                        servicos.append(servico)
                registro["servicos"] = servicos[:8]
                registro["exige_app"] = bool(
                    registro.get("exige_app")
                    or aparelho.get("exige_app"))
                registro["descricao_ok"] = bool(
                    registro.get("descricao_ok")
                    or aparelho.get("descricao_ok"))
                registro["ultima_vez"] = agora_iso
                if identificado(registro) \
                        and not registro.get("avisado_em"):
                    registro["avisado_em"] = agora_iso
                    eventos.append(dict(registro))
            self.salvar()
        return eventos


# ------------------------------------------------------ textos --
_ROTULOS_TIPO = {
    "ar-condicionado": "ar-condicionado",
    "tv": "TV", "celular": "celular", "pc": "PC",
    "android": "aparelho Android",
    "impressora": "impressora", "som": "aparelho de som",
    "roteador": "roteador", "xbox": "Xbox",
    "casa-inteligente": "aparelho de casa inteligente",
    "outro": "aparelho",
}


def _descricao_curta(registro):
    partes = [_ROTULOS_TIPO.get(registro.get("tipo"),
                                "aparelho")]
    if registro.get("fabricante"):
        partes.append(registro["fabricante"])
    if registro.get("modelo"):
        partes.append("modelo %s" % registro["modelo"])
    return " ".join(partes)


def texto_evento(registro, pedido_muse=False):
    """Aviso na Conversa, mordomo e honesto."""
    nome = registro.get("nome") or _descricao_curta(registro)
    visivel = []
    if registro.get("ip"):
        visivel.append("IP %s" % registro["ip"])
    if registro.get("mac"):
        visivel.append("MAC %s" % registro["mac"])
    servicos = [s for s in registro.get("servicos") or []
                if s][:4]
    if servicos:
        visivel.append("serviços abertos: %s"
                       % ", ".join(servicos))
    base = (
        "Forcei a identificação do aparelho desconhecido, "
        "Senhor, só pelo que ele anuncia de si na rede: "
        "%s, nome '%s'%s. Nomeei ele aqui, registrei no "
        "Diário e na memória. É o visível dele — conta, "
        "arquivo, foto e conversa de ninguém eu não "
        "invado, e senha eu nunca tento."
        % (_descricao_curta(registro), nome,
           (", " + ", ".join(visivel)) if visivel else ""))
    if registro.get("exige_app"):
        base += (
            " Tentei o caminho aberto (%s) e identifiquei "
            "o aparelho, mas controlar ele pede aplicativo/"
            "conta do fabricante (nuvem/token) — não vou "
            "fingir que conectei."
            % (registro.get("caminho_aberto")
               or "anuncio local"))
        if pedido_muse:
            base += (
                " Deixei um pedido pra Muse no correio pra "
                "ela te ensinar o passo a passo e ver se "
                "tem caminho local.")
    elif registro.get("caminho_aberto"):
        base += (
            " O caminho aberto dele (%s) respondeu, então "
            "consigo enxergar e identificar de verdade. "
            "Pra controlar, pode pedir pareamento ou "
            "credencial na tela do aparelho — isso é com "
            "você, nunca pelo chat."
            % registro["caminho_aberto"])
    if registro.get("tipo") == "xbox":
        if registro.get("caminho_aberto"):
            base += (
                " É o seu Xbox: o caminho aberto dele "
                "(FTP do Aurora/FSD) está anunciado. "
                "Quer que eu use, com a sua permissão? "
                "Jogo e save eu nunca mexo sem você "
                "pedir.")
        else:
            base += (
                " É o seu Xbox: reconheci e contei, sem "
                "caminho aberto anunciado agora — não "
                "invado nada e jogo/save ficam intocados "
                "sem você pedir.")
    if registro.get("tipo") == "tv":
        base += (
            " Quer que eu configure ela? Diz 'configura a "
            "TV' — ou já pede 'toca <música> no YouTube da "
            "TV' que eu abro pelo caminho que ela anuncia, "
            "pedindo permissão na tela dela se ela exigir.")
    return base


def texto_pedido_muse(registro):
    return (
        "Muse, achei um aparelho novo na rede do Carlos e "
        "preciso de ajuda: %s, nome '%s'%s. Identifiquei "
        "pelo anuncio local (mDNS/SSDP%s), mas controlar "
        "parece pedir aplicativo/conta do fabricante "
        "(nuvem/token). Ensina o Carlos no passo a passo "
        "a conectar pelo aplicativo e, se houver caminho "
        "local aberto pra eu controlar daqui sem conta, "
        "me conta numa carta. Nao inventei conexao: so "
        "identifiquei e registrei no Diario e na memoria."
        % (_descricao_curta(registro),
           registro.get("nome") or "",
           (", IP %s" % registro["ip"])
           if registro.get("ip") else "",
           " + descricao UPnP"
           if registro.get("descricao_ok") else ""))


def reconhecer_pedido_descoberta(texto):
    """'procura aparelhos na rede', 'acha o ar', 'descobre
    o modelo da tv' -> True."""
    t = _limpo(texto)
    if re.search(r"\b(procura|procurar|descobre|descobrir|"
                 r"acha|achar|encontra|encontrar|varre|"
                 r"varrer|escuta|escutar)\b", t) and re.search(
                     r"\b(rede|aparelho|aparelhos|ar-"
                     r"condicionado|ar condicionado|tv|"
                     r"celular|tablet|dispositivo)\b", t):
        return True
    if re.search(r"\b(modelo|marca)\b", t) and re.search(
            r"\b(ar-condicionado|ar condicionado|tv|"
            r"aparelho)\b", t):
        return True
    # Identificacao forcada do desconhecido (v6.9.9): so o
    # anunciado/aberto, nunca invasao.
    if re.search(r"\b(identifica|identificar|descobre|"
                 r"descobrir)\b", t) and re.search(
                     r"\b(aparelho|desconhecido|final|rede|"
                     r"esse|este|aquele)\b", t):
        return True
    if re.search(r"\bo que e (esse|este|aquele)\b", t) \
            and re.search(r"\b(aparelho|final|rede)\b", t):
        return True
    return False
