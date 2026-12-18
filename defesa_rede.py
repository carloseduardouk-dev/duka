# defesa_rede.py — Ultron v7.11.9
# Defesa etapa 1: leitura AO VIVO da rede dele
# (nmcli/iw/ip/ARP/mDNS/SSDP), gateway conhecido,
# dedup, nome aprendido com o dono, alerta imediato
# de aparelho novo, portas desnecessarias so na
# rede dele, cameras prioridade e backup fora da
# rede (pendrive guiado + restauracao testada).
# Nunca invade/testa aparelho de outra pessoa,
# nunca senha de fabrica tentada, segredo fora.
import hashlib
import json
import os
import re
import socket
import subprocess
import unicodedata
import zipfile
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
VERSAO = "v7.16.1"
ARQUIVO_ESTADO = "defesa_rede_estado.json"
PORTAS_CONFERIR = (21, 23, 80, 443, 554, 1900,
                   7547, 8080, 8443, 8554)
PORTAS_RISCO = {
    21: "FTP aberto (sem criptografia)",
    23: "Telnet aberto (sem criptografia)",
    1900: "UPnP respondendo (pode abrir porta "
          "no roteador sozinho)",
    7547: "TR-069/CWMP aberto",
    554: "RTSP de camera aberto na rede",
    8554: "RTSP de camera aberto na rede",
}


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c)
                   ).lower()


def _rodar(comando, timeout=8):
    try:
        saida = subprocess.run(
            comando, capture_output=True, text=True,
            timeout=timeout)
        return saida.returncode, saida.stdout or ""
    except Exception:
        return 1, ""


def _exec(executor, comando, timeout=8):
    try:
        return (executor or _rodar)(comando,
                                    timeout=timeout)
    except TypeError:
        return (executor or _rodar)(comando)
    except Exception:
        return 1, ""


# ---------------- comandos ----------------
def reconhecer(texto):
    t = " " + _sem_acento(texto).strip() + " "
    if not t.strip():
        return None
    if re.search(r"\b(nao|nunca)\b.{0,16}\b("
                 r"backup|vigia|audita|camera)\b", t):
        return {"tipo": "defesa_negado"}
    # v7.16.1 (Prova Real): pergunta de familia/
    # identidade NUNCA e ensinar nome de aparelho
    # ('como chama minha mae e meu pai?' virou
    # varredura). Pergunta com 'como/qual/quem'
    # tambem nao ensina nome.
    if re.search(r"\b(mae|pai|filha|filhas|filho|"
                 r"irmao|irma|esposa|marido|familia|"
                 r"cachorro|vizinho)\b", t):
        return None
    if re.match(r"\s*(como|qual|quem|que)\b", t) \
            and not re.search(
                r"\b(aparelho|dispositivo|ip|final\s+\d|"
                r"\d{1,3}(?:\.\d{1,3}){3})\b", t):
        return None
    m = re.search(
        r"(\d{1,3}(?:\.\d{1,3}){3}|\bfinal\s+\d{1,3})?"
        r".{0,40}?\b(?:chama(?:-se)?|nomeia(?: ele)? de|"
        r"o nome (?:dele|dela) e|conhecido como)\s+"
        r"(.+)", t)
    if m and ("meu" in t or "minha" in t
              or "chama" in t or "nomeia" in t
              or "aparelho" in t):
        alvo_ip = re.search(
            r"\d{1,3}(?:\.\d{1,3}){3}", t)
        alvo_final = re.search(
            r"\bfinal\s+(\d{1,3})\b", t)
        alvo = (alvo_ip.group(0) if alvo_ip else
                alvo_final.group(1) if alvo_final
                else "")
        nome = re.sub(r"[.!?]+$", "",
                      m.group(2).strip())[:60]
        if nome:
            return {"tipo": "defesa_ensinar_nome",
                    "alvo": alvo, "nome": nome}
    if re.search(r"\b(backup|copia)\b.{0,24}\b("
                 r"pendrive|fora da rede|offline)\b", t) \
            or re.search(r"\b(faz|prepara|cria)\b"
                         r".{0,16}\bbackup\b", t):
        return {"tipo": "defesa_backup_pendrive"}
    if re.search(r"\b(testa|testar|confere|"
                 r"verifica)\b.{0,20}\b("
                 r"restauracao|backup)\b", t):
        return {"tipo": "defesa_backup_testar"}
    if re.search(r"\b(confere|verifica|como esta|"
                 r"status)\b.{0,20}\bgithub\b", t):
        return {"tipo": "defesa_github"}
    if re.search(r"\b(vigia|defende|protege|"
                 r"audita|confere)\b.{0,24}\b("
                 r"cameras?|camera)\b", t) or \
            re.search(r"\bcameras?\b.{0,20}\b("
                      r"segura|defesa|senha|porta)\b",
                      t):
        return {"tipo": "defesa_cameras"}
    # v7.12.2: audita wifi/rede/casa e SEMPRE
    # defesa_rede (LAN pelo cabo confessando o
    # adaptador), nunca auditoria salva/genérica.
    if re.search(r"\b(audita|auditar|auditoria|"
                 r"confere|verifica)\b.{0,28}\b("
                 r"wifi|wi-fi|rede|casa)\b", t):
        return {"tipo": "defesa_rede_agora"}
    if re.search(r"\b(pin|trava de tentativas|"
                 r"tentativas e espera|"
                 r"forca bruta)\b", t):
        return {"tipo": "defesa_pin"}
    try:
        import catalogo_kali as _kali
        pedido_kali = _kali.reconhecer(texto)
        if pedido_kali:
            return pedido_kali
    except Exception:
        pass
    if re.search(r"\b(quem (ta|esta)|aparelhos|"
                 r"conhecidos|vigia (a )?rede|"
                 r"rede agora)\b", t):
        return {"tipo": "defesa_rede_agora"}
    return None


# ---------------- estado vigia ----------------
def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    try:
        with open(_caminho_estado(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("vistos", {})
            dados.setdefault("alertados", {})
            return dados
    except Exception:
        pass
    return {"vistos": {}, "alertados": {}}


def salvar_estado(estado, pasta=None):
    try:
        import persistencia as _p
        return _p.gravar_json(
            _caminho_estado(pasta), estado, indent=2)
    except Exception:
        try:
            with open(_caminho_estado(pasta), "w",
                      encoding="utf-8") as f:
                json.dump(estado, f,
                          ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False


# ---------------- leitura ao vivo ----------------
def dedup(aparelhos):
    """Um aparelho = uma linha. Chave MAC; sem MAC,
    IP. Nome dado > nome anunciado > tipo."""
    por_chave = {}
    for ap in aparelhos or []:
        if not isinstance(ap, dict):
            continue
        mac = str(ap.get("mac") or "").lower()
        ip = str(ap.get("ip") or "").strip()
        chave = mac or ip
        if not chave:
            continue
        atual = por_chave.get(chave)
        if atual is None:
            por_chave[chave] = dict(ap)
            continue
        for campo in ("nome_dado", "nome", "tipo",
                      "fabricante", "modelo", "ip",
                      "mac", "interface"):
            if not atual.get(campo) and ap.get(campo):
                atual[campo] = ap[campo]
        atual["conhecido"] = bool(
            atual.get("conhecido")
            or ap.get("conhecido"))
        atual["proprio"] = bool(
            atual.get("proprio") or ap.get("proprio"))
        atual["gateway"] = bool(
            atual.get("gateway") or ap.get("gateway"))
    # Mesmo IP, um com MAC e outro sem (mDNS):
    # e o mesmo aparelho, funde no que tem MAC.
    por_ip = {}
    for chave, ap in list(por_chave.items()):
        ip = str(ap.get("ip") or "")
        if not ip:
            continue
        outro = por_ip.get(ip)
        if outro is None:
            por_ip[ip] = chave
            continue
        fica, sai = (outro, chave) if ":" in outro \
            else (chave, outro)
        base, extra = por_chave[fica], por_chave[sai]
        for campo in ("nome_dado", "nome", "tipo",
                      "fabricante", "modelo", "mac"):
            if not base.get(campo) and extra.get(campo):
                base[campo] = extra[campo]
        base["conhecido"] = bool(
            base.get("conhecido")
            or extra.get("conhecido"))
        del por_chave[sai]
        por_ip[ip] = fica
    lista = list(por_chave.values())
    lista.sort(key=lambda a: (
        not a.get("gateway"), not a.get("proprio"),
        not a.get("conhecido"),
        str(a.get("ip") or "")))
    return lista


def parse_nmcli_dev_status(texto):
    """nmcli -t DEVICE,TYPE,STATE,CONNECTION ->
    [{dispositivo, tipo, estado, conexao}]."""
    try:
        import auditoria_wifi as _aw
        dividir = _aw._dividir_nmcli
    except Exception:
        dividir = lambda linha: linha.split(":")
    lista = []
    for linha in (texto or "").splitlines():
        campos = dividir(linha)
        if len(campos) < 3 or not campos[0].strip():
            continue
        lista.append({
            "dispositivo": campos[0].strip(),
            "tipo": campos[1].strip(),
            "estado": campos[2].strip(),
            "conexao": (campos[3].strip()
                        if len(campos) > 3 else "")})
    return lista


def detectar_conexao(executor=None, rota_dev="",
                     wifi_atual=None):
    """Como este PC esta na rede da casa agora:
    cabo, Wi-Fi ou sem rede — e o estado do
    adaptador sem fio (ausente/desligado/
    desconectado/conectado). PC no cabo audita a
    casa pela LAN; a parte sem fio confessa o
    adaptador, sem fingir leitura de WPA/WPS."""
    _cod, saida = _exec(
        executor,
        ["nmcli", "-t", "-f",
         "DEVICE,TYPE,STATE,CONNECTION",
         "dev", "status"])
    dispositivos = parse_nmcli_dev_status(saida)
    _cod, radio = _exec(executor,
                        ["nmcli", "radio", "wifi"])
    radio = (radio or "").strip().lower()
    ethernet = [d for d in dispositivos
                if d["tipo"] == "ethernet"]
    wifis = [d for d in dispositivos
             if d["tipo"] == "wifi"]
    eth_conectada = next(
        (d for d in ethernet
         if d["estado"].startswith("connected")),
        None)
    wifi_conectada = next(
        (d for d in wifis
         if d["estado"].startswith("connected")),
        None)
    if not wifis:
        adaptador = "ausente"
    elif radio.startswith("disabled") or \
            radio.startswith("desativado"):
        adaptador = "desligado"
    elif wifi_conectada or wifi_atual:
        adaptador = "conectado"
    else:
        adaptador = "desconectado"
    if wifi_conectada or wifi_atual:
        tipo = "wifi"
        interface = (wifi_conectada or {}).get(
            "dispositivo") or rota_dev
    elif eth_conectada:
        tipo = "cabo"
        interface = eth_conectada["dispositivo"]
    elif rota_dev:
        # Rota padrao existe mas nmcli nao leu:
        # nome de interface de cabo e o comum.
        tipo = "cabo" if re.match(
            r"^(en|eth)", rota_dev) else "desconhecida"
        interface = rota_dev
    else:
        tipo, interface = "sem_rede", ""
    return {
        "tipo": tipo,
        "interface": interface,
        "rota_dev": rota_dev,
        "wifi_adaptador": adaptador,
        "wifi_interface": (wifis[0]["dispositivo"]
                           if wifis else ""),
        "dispositivos": dispositivos,
    }


def ler_agora(executor=None, descoberta=None,
              pasta=None, registro=None,
              ha_estados=None):
    """Leitura atual, nao auditoria salva. Fontes:
    LAN pelo cabo ou Wi-Fi (nmcli/iw), ip route/
    neigh/addr (gateway, ARP, proprios), mDNS/SSDP
    (descoberta), registro de conhecidos e HA.
    PC no cabo audita a casa pela LAN do mesmo
    jeito; so a parte sem fio (WPA/WPS/canal)
    depende do adaptador Wi-Fi e confessa o
    estado dele. Falha de fonte = confessa na
    lista fontes_falhas, sem chute."""
    fontes_ok, falhas = [], []
    wifi = {}
    wifi_atual = None
    try:
        import auditoria_wifi as _aw
        atual, _redes, fonte = _aw.rede_atual(executor)
        wifi_atual = atual
        if atual:
            wifi = {"ssid": atual.get("ssid") or "",
                    "seguranca":
                        atual.get("seguranca") or "",
                    "canal": atual.get("canal") or 0,
                    "sinal": atual.get("sinal") or 0,
                    "fonte": fonte, "ao_vivo": True}
            interface = _aw._interface_wifi(executor)
            if interface:
                _c, dump = _exec(
                    executor, ["iw", "dev", interface,
                               "scan", "dump"])
                mapa = _aw.parse_iw_scan_dump(dump)
                detalhe = mapa.get(
                    atual.get("bssid")) or {}
                if detalhe.get("wps") is not None:
                    wifi["wps"] = detalhe["wps"]
            fontes_ok.append("nmcli/iw")
        # Sem Wi-Fi conectado nao e falha da
        # auditoria: a LAN pelo cabo le a casa
        # igual; detectar_conexao confessa o
        # adaptador sem fio mais abaixo.
    except Exception:
        falhas.append("nmcli/iw nao respondeu")
    gateway = ""
    rota_dev = ""
    aparelhos = []
    try:
        _c, rota = _exec(executor, ["ip", "route",
                                    "show", "default"])
        m = re.search(r"default via "
                      r"(\d+\.\d+\.\d+\.\d+)"
                      r"(?: dev (\S+))?", rota or "")
        gateway = m.group(1) if m else ""
        rota_dev = (m.group(2) or "") if m else ""
        _c, neigh = _exec(executor, ["ip", "neigh",
                                     "show"])
        import rede_vigia as _rv
        for ap in _rv.parse_ip_neigh(neigh):
            aparelhos.append({
                "ip": ap["ip"], "mac": ap["mac"],
                "interface": ap.get("interface", ""),
                "nome": "", "conhecido": False})
        fontes_ok.append("ip/ARP")
    except Exception:
        falhas.append("ip/ARP nao respondeu")
    proprios = []
    try:
        import rede_vigia as _rv
        proprios = _rv.ips_proprios(executor)
        for item in proprios:
            aparelhos.append({
                "ip": item.get("ip", ""),
                "mac": item.get("mac", ""),
                "nome": _rv.nome_computador()
                or "este computador",
                "tipo": "computador",
                "conhecido": True, "proprio": True})
    except Exception:
        pass
    # mDNS/SSDP: nome/tipo de quem se anuncia.
    try:
        if descoberta is None:
            import descoberta_rede as _desc
            descoberta = _desc.descobrir
        anuncios = list(descoberta() or [])
        for anuncio in anuncios:
            if not isinstance(anuncio, dict):
                continue
            aparelhos.append({
                "ip": anuncio.get("ip", ""),
                "mac": anuncio.get("mac", ""),
                "nome": anuncio.get("nome", ""),
                "tipo": anuncio.get("tipo", ""),
                "fabricante":
                    anuncio.get("fabricante", ""),
                "modelo": anuncio.get("modelo", ""),
                "conhecido": bool(
                    anuncio.get("tipo")
                    and anuncio.get("tipo") != "outro")})
        if anuncios:
            fontes_ok.append("mDNS/SSDP")
    except Exception:
        falhas.append("mDNS/SSDP nao respondeu")
    # Registro: nome dado pelo dono manda.
    try:
        if registro is None:
            import rede_vigia as _rv
            caminho = (os.path.join(
                pasta, _rv.ARQUIVO_REDE)
                if pasta else None)
            registro = _rv.RegistroRede(caminho)
        for ap in registro.aparelhos():
            aparelhos.append({
                "ip": ap.get("ip", ""),
                "mac": ap.get("mac", "")
                if ":" in str(ap.get("mac") or "")
                else "",
                "nome": ap.get("nome", ""),
                "nome_dado": ap.get("nome_dado", ""),
                "tipo": ap.get("tipo", ""),
                "fabricante": ap.get("fabricante", ""),
                "modelo": ap.get("modelo", ""),
                "conhecido": bool(
                    ap.get("conhecido")
                    or ap.get("nome_dado")),
                "proprio": bool(ap.get("proprio")),
                "presente_registro":
                    bool(ap.get("presente"))})
    except Exception:
        pass
    # HA: entidade conhecida por IP/nome ajuda, sem
    # inventar aparelho que nao esta na rede.
    cameras_ha = []
    for estado in ha_estados or []:
        if not isinstance(estado, dict):
            continue
        eid = str(estado.get("entity_id") or "")
        if eid.startswith("camera."):
            attrs = estado.get("attributes") or {}
            cameras_ha.append({
                "entity_id": eid,
                "nome": attrs.get("friendly_name")
                or eid,
                "estado": estado.get("state", ""),
                "tem_token_acesso": bool(
                    attrs.get("access_token")),
                "nuvem": bool(
                    attrs.get("cloud")
                    or "cloud" in _sem_acento(
                        attrs.get("brand") or ""))})
    aparelhos = dedup(aparelhos)
    # Gateway = roteador conhecido, uma vez so.
    for ap in aparelhos:
        if gateway and ap.get("ip") == gateway:
            ap["gateway"] = True
            ap["conhecido"] = True
            ap["tipo"] = ap.get("tipo") or "roteador"
            if not (ap.get("nome_dado")
                    or ap.get("nome")):
                ap["nome"] = "roteador (gateway)"
    if gateway and not any(
            a.get("ip") == gateway for a in aparelhos):
        aparelhos.insert(0, {
            "ip": gateway, "mac": "",
            "nome": "roteador (gateway)",
            "tipo": "roteador", "conhecido": True,
            "gateway": True})
    try:
        conexao = detectar_conexao(
            executor, rota_dev=rota_dev,
            wifi_atual=wifi_atual)
    except Exception:
        conexao = {"tipo": "desconhecida",
                   "interface": rota_dev,
                   "wifi_adaptador": "desconhecido"}
    if conexao.get("tipo") == "cabo":
        fontes_ok.append("LAN/cabo")
    elif conexao.get("tipo") == "sem_rede":
        falhas.append("sem rede local lida "
                      "(nem cabo, nem Wi-Fi)")
    return {"wifi": wifi, "gateway": gateway,
            "conexao": conexao,
            "aparelhos": aparelhos,
            "cameras_ha": cameras_ha,
            "fontes_ok": fontes_ok,
            "fontes_falhas": falhas,
            "quando": datetime.now().isoformat(
                timespec="seconds")}


def _rotulo(ap):
    nome = (ap.get("nome_dado") or ap.get("nome")
            or "sem nome")
    return "%s (%s)" % (nome, ap.get("ip") or "?")


AUSENCIA_REAVISAR_S = 6 * 3600
LEMBRETE_PRESENTE_S = 24 * 3600


def _aliases_vigia(ap):
    aliases = []
    mac = str(ap.get("mac") or "").strip().lower()
    if re.fullmatch(r"(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}",
                    mac):
        aliases.append("mac:" + mac.replace("-", ":"))
    ip = str(ap.get("ip") or "").strip()
    nome = _sem_acento(
        ap.get("nome_dado") or ap.get("nome") or ""
    ).strip()
    nome = re.sub(r"\s+", " ", nome)
    if ip:
        aliases.append("ip:" + ip)
    if nome and nome not in (
            "sem nome", "aparelho sem nome", "android"):
        aliases.append("nome:" + nome)
        if ip:
            aliases.append("nomeip:%s|%s" % (nome, ip))
    return [hashlib.sha256(
        alias.encode("utf-8")).hexdigest()[:24]
        for alias in aliases]


def _ts(valor):
    if isinstance(valor, (int, float)):
        return float(valor)
    try:
        return datetime.fromisoformat(
            str(valor)).timestamp()
    except Exception:
        return 0.0


def vigiar_novos(leitura, pasta=None, alertar=None,
                 agora=None):
    """Etapa 1: aparelho novo/desconhecido alerta
    na hora, 1x por episodio. Gateway/proprio/
    conhecido nunca alerta.

    v7.12.4: episodio por alias (MAC/IP/nome, so
    hash no estado). Sumir numa varredura nao fecha
    o episodio: so retorno apos 6 h de ausencia,
    aparelho diferente ou lembrete apos 24 h
    presente realerta. Antes, chave instavel e
    ausencia de uma varredura repetiam o alerta.
    """
    estado = carregar_estado(pasta)
    vistos = estado.setdefault("vistos", {})
    alertados = estado.setdefault("alertados", {})
    episodios = estado.setdefault(
        "episodios_desconhecidos", {})
    agora_dt = agora or datetime.now()
    quando = agora_dt.isoformat(timespec="seconds")
    agora_ts = agora_dt.timestamp()
    novos = []
    for ap in leitura.get("aparelhos") or []:
        chave = (str(ap.get("mac") or "").lower()
                 or str(ap.get("ip") or ""))
        if not chave:
            continue
        vistos[chave] = quando
        aliases = _aliases_vigia(ap)
        episodio_chave = None
        episodio = None
        for candidata, dados in list(
                episodios.items()):
            if isinstance(dados, dict) and set(
                    dados.get("aliases") or []
            ).intersection(aliases):
                episodio_chave = candidata
                episodio = dados
                break
        if ap.get("conhecido") or ap.get("gateway") \
                or ap.get("proprio"):
            alertados.pop(chave, None)
            if episodio_chave:
                del episodios[episodio_chave]
            continue
        if episodio is None:
            # Migracao: estado antigo ja alertou esta
            # chave; nao realerta so por atualizar.
            ja_alertado = chave in alertados
            episodio = {
                "aliases": aliases,
                "ultima_vez": agora_ts,
                "alertado_em": (
                    _ts(alertados.get(chave))
                    if ja_alertado else agora_ts),
            }
            episodios[aliases[0] if aliases else chave] = \
                episodio
            if not ja_alertado:
                novos.append(ap)
                alertados[chave] = quando
            continue
        ultima = float(episodio.get("ultima_vez") or 0)
        alertado = float(
            episodio.get("alertado_em") or 0)
        deve = bool(
            (ultima and agora_ts - ultima
             >= AUSENCIA_REAVISAR_S)
            or (alertado and agora_ts - alertado
                >= LEMBRETE_PRESENTE_S))
        episodio["aliases"] = list(dict.fromkeys(
            list(episodio.get("aliases") or [])
            + aliases))
        episodio["ultima_vez"] = agora_ts
        if deve:
            episodio["alertado_em"] = agora_ts
            novos.append(ap)
            alertados[chave] = quando
    for chave in list(episodios):
        dados = episodios.get(chave) or {}
        if agora_ts - float(
                dados.get("ultima_vez") or 0) > 7 * 86400:
            del episodios[chave]
    salvar_estado(estado, pasta)
    if novos and alertar:
        try:
            alertar(
                "Aparelho novo na sua rede, Senhor: "
                + "; ".join(_rotulo(a)
                            for a in novos[:3])
                + ". Não invadi nada. Se é seu, diz "
                  "“esse aparelho é meu, chama X” "
                  "que eu aprendo o nome.")
        except Exception:
            pass
    return novos

def conferir_portas(aparelhos, conector=None,
                    portas=None):
    """Porta aberta so em aparelho conhecido da
    rede dele (gateway/camera/conhecido). Estranho
    nao e tocado. Devolve achados texto."""
    if conector is None:
        def conector(host, porta):
            try:
                with socket.create_connection(
                        (host, porta), timeout=0.6):
                    return True
            except Exception:
                return False
    achados = []
    for ap in aparelhos or []:
        if not (ap.get("conhecido")
                or ap.get("gateway")):
            continue
        ip = ap.get("ip") or ""
        if not re.match(r"^(10\.|192\.168\.|"
                        r"172\.(1[6-9]|2\d|3[01])\.)",
                        ip):
            continue
        for porta in (portas or PORTAS_CONFERIR):
            try:
                aberta = bool(conector(ip, porta))
            except Exception:
                aberta = False
            if aberta and porta in PORTAS_RISCO:
                achados.append(
                    "%s: porta %d — %s. Se não usa, "
                    "fecha no aparelho/roteador, "
                    "Senhor."
                    % (_rotulo(ap), porta,
                       PORTAS_RISCO[porta]))
    return achados


def texto_auditoria_agora(leitura, portas=None,
                          novos=None):
    wifi = leitura.get("wifi") or {}
    aparelhos = leitura.get("aparelhos") or []
    conhecidos = [a for a in aparelhos
                  if a.get("conhecido")]
    estranhos = [a for a in aparelhos
                 if not a.get("conhecido")]
    linhas = ["Auditei agora, Senhor — leitura "
              "ao vivo (%s), não auditoria salva."
              % (", ".join(leitura.get("fontes_ok")
                           or []) or "fontes locais")]
    if wifi.get("ssid"):
        linhas.append(
            "• Wi-Fi \"%s\": %s, canal %s, sinal %s."
            % (wifi["ssid"],
               wifi.get("seguranca") or "não lida",
               wifi.get("canal") or "?",
               wifi.get("sinal") or "?"))
        if wifi.get("wps") is True:
            linhas.append("• WPS LIGADO — desliga "
                          "no roteador, Senhor.")
    conexao = leitura.get("conexao") or {}
    if conexao.get("tipo") == "cabo":
        linhas.append(
            "• Este PC tá no cabo%s — auditei a "
            "rede da casa pela LAN (ARP, mDNS/SSDP "
            "e gateway), igualzinho."
            % ((" (%s)" % conexao["interface"])
               if conexao.get("interface") else ""))
        adaptador = conexao.get("wifi_adaptador")
        if adaptador == "ausente":
            linhas.append(
                "• Parte sem fio: adaptador Wi-Fi "
                "ausente neste PC, então WPA/WPS/"
                "canal não li daqui — sem chute. "
                "Isso confiro no roteador/"
                "repetidor do senhor.")
        elif adaptador in ("desconectado",
                           "desligado"):
            linhas.append(
                "• Parte sem fio: adaptador Wi-Fi "
                "%s neste PC%s, então WPA/WPS/"
                "canal não li daqui — sem chute."
                % (adaptador,
                   (" (%s)"
                    % conexao["wifi_interface"])
                   if conexao.get("wifi_interface")
                   else ""))
    elif conexao.get("tipo") == "sem_rede":
        linhas.append(
            "• Sem rede local lida agora, Senhor "
            "(nem cabo, nem Wi-Fi) — auditoria "
            "limitada ao que já conheço.")
    if leitura.get("gateway"):
        linhas.append(
            "• Roteador/gateway %s: conhecido, "
            "contado uma vez só."
            % leitura["gateway"])
    linhas.append(
        "• %d aparelho(s) sem repetir: %d "
        "conhecido(s), %d estranho(s)."
        % (len(aparelhos), len(conhecidos),
           len(estranhos)))
    for ap in conhecidos[:10]:
        linhas.append("  - %s%s" % (
            _rotulo(ap),
            " — roteador" if ap.get("gateway")
            else " — este PC" if ap.get("proprio")
            else ""))
    for ap in estranhos[:6]:
        linhas.append(
            "  - estranho: %s. Se é seu, diz "
            "“esse aparelho é meu, chama X”."
            % _rotulo(ap))
    for achado in portas or []:
        linhas.append("• " + achado)
    for falha in leitura.get("fontes_falhas") or []:
        linhas.append("• Não li: %s — sem chute."
                      % falha)
    return "\n".join(linhas)


def texto_cameras(leitura, portas=None):
    linhas = ["Defesa das câmeras, Senhor "
              "(prioridade):"]
    cameras = leitura.get("cameras_ha") or []
    if cameras:
        for cam in cameras:
            linhas.append(
                "• No assistente da casa: %s (%s)."
                % (cam["nome"], cam["estado"]
                   or "sem estado"))
            if cam.get("nuvem"):
                linhas.append(
                    "  - parece depender de nuvem; "
                    "se der, prefere acesso local "
                    "sem nuvem.")
    else:
        linhas.append(
            "• Nenhuma câmera anunciada no "
            "assistente da casa agora — não "
            "invento câmera que não vi.")
    for ap in leitura.get("aparelhos") or []:
        texto = _sem_acento(
            "%s %s %s" % (ap.get("nome_dado"),
                          ap.get("nome"),
                          ap.get("tipo")))
        if "camera" in texto or "cam" in texto:
            linhas.append(
                "• Na rede: %s. Confere se a senha "
                "não é a de fábrica — eu não tento "
                "senha nenhuma; troca por uma forte "
                "e única no app/painel dela."
                % _rotulo(ap))
    for achado in portas or []:
        linhas.append("• " + achado)
    linhas.append(
        "• Porta aberta no roteador pra fora eu "
        "não enxergo de dentro com certeza; "
        "UPnP ligado é o sinal pra conferir "
        "redirecionamento no painel do roteador "
        "e fechar o que não usa.")
    linhas.append(
        "• Sem nuvem quando der: câmera só na "
        "rede local + assistente da casa é o "
        "caminho mais seguro.")
    return "\n".join(linhas)


def ensinar_nome(nome, alvo="", pasta=None,
                 registro=None):
    nome = str(nome or "").strip()[:60]
    alvo = str(alvo or "").strip()
    if not nome:
        return {"ok": False, "texto":
                "Me diz o nome dele, Senhor."}
    try:
        if registro is None:
            import rede_vigia as _rv
            caminho = (os.path.join(
                pasta, _rv.ARQUIVO_REDE)
                if pasta else None)
            registro = _rv.RegistroRede(caminho)
        if "." in alvo:
            nomeados = registro.nomear_alvo(
                nome, ip=alvo)
        elif alvo.isdigit():
            nomeados = registro.nomear_alvo(
                nome, final=alvo)
        else:
            # Sem alvo: o estranho presente mais
            # recente e o candidato; se houver
            # varios, pergunta em vez de chutar.
            estranhos = [
                a for a in registro.aparelhos()
                if a.get("presente")
                and not a.get("conhecido")
                and not a.get("proprio")]
            if len(estranhos) != 1:
                return {"ok": False, "texto":
                        "Tem %d estranho(s) na rede, "
                        "Senhor — me diz o IP ou o "
                        "final dele pra eu nomear o "
                        "certo, sem chutar."
                        % len(estranhos)}
            nomeados = registro.nomear_alvo(
                nome, ip=estranhos[0].get("ip"))
    except Exception:
        nomeados = []
    if not nomeados:
        return {"ok": False, "texto":
                "Não achei esse aparelho no "
                "registro agora, Senhor — chama "
                "“audita wifi” que eu leio a rede "
                "ao vivo e tento de novo."}
    return {"ok": True, "texto":
            "Aprendi, Senhor: %s agora é conhecido "
            "como “%s”. Não alerto mais por ele."
            % (nomeados[0].get("ip") or "aparelho",
               nome)}


# ---------------- backup fora da rede ----------------
_EXCLUIR_BACKUP = (
    "cofre", "senha", "token", "chave", "secret",
    ".env", "credencial", "backups-atualizacao",
    "__pycache__", "recording", "gravac")


def _arquivos_backup(pasta=None):
    base = pasta or PASTA
    lista = []
    for raiz, dirs, arquivos in os.walk(base):
        dirs[:] = [d for d in dirs
                   if not any(x in d.lower()
                              for x in
                              _EXCLUIR_BACKUP)]
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            rel = os.path.relpath(caminho, base)
            baixo = rel.lower()
            if any(x in baixo
                   for x in _EXCLUIR_BACKUP):
                continue
            if nome.endswith((".pyc", ".tmp",
                              ".log")):
                continue
            lista.append((caminho, rel))
    return sorted(lista, key=lambda x: x[1])


def detectar_pendrives(montagens=None, executor=None):
    """Pontos de montagem removiveis provaveis.
    montagens injetavel pra teste."""
    if montagens is not None:
        return [m for m in montagens
                if os.path.isdir(m)]
    candidatos = []
    usuario = os.environ.get("USER") or ""
    for base in ("/media/" + usuario,
                 "/run/media/" + usuario, "/media"):
        try:
            for nome in sorted(os.listdir(base)):
                caminho = os.path.join(base, nome)
                if os.path.isdir(caminho) \
                        and os.access(caminho,
                                      os.W_OK):
                    candidatos.append(caminho)
        except Exception:
            continue
    return candidatos


def plano_backup(pendrives=None):
    drives = (pendrives if pendrives is not None
              else detectar_pendrives())
    if not drives:
        return {"ok": False, "texto":
                "Não vi pendrive plugado, Senhor. "
                "Pluga um, espera montar e diz "
                "“backup no pendrive” de novo — "
                "cópia fora da rede é a que salva "
                "se a casa cair."}
    return {"ok": True, "pendrive": drives[0],
            "texto":
            "Plano do backup fora da rede, Senhor: "
            "copio meu código, memória e config "
            "pro pendrive em %s (sem cofre, senha "
            "nem token — segredo não vai pra "
            "pendrive), com manifesto e hash pra "
            "conferir. Depois testo a restauração "
            "numa pasta temporária. Diz “sim” "
            "que eu faço." % drives[0]}


def fazer_backup_pendrive(pendrive, pasta=None,
                          agora=None):
    if not pendrive or not os.path.isdir(pendrive):
        return {"ok": False, "texto":
                "Pendrive não tá montado, Senhor — "
                "não copiei nada."}
    quando = (agora or datetime.now()).strftime(
        "%Y%m%d-%H%M%S")
    destino = os.path.join(
        pendrive, "ultron-backup-%s.zip" % quando)
    manifesto = {}
    try:
        with zipfile.ZipFile(
                destino, "w",
                zipfile.ZIP_DEFLATED) as z:
            for caminho, rel in _arquivos_backup(pasta):
                with open(caminho, "rb") as f:
                    dados = f.read()
                manifesto[rel] = hashlib.sha256(
                    dados).hexdigest()
                z.writestr(rel, dados)
            z.writestr(
                "MANIFESTO-backup.json",
                json.dumps(
                    {"versao": VERSAO,
                     "quando": quando,
                     "arquivos": manifesto},
                    ensure_ascii=False, indent=2))
    except Exception as exc:
        return {"ok": False, "texto":
                "Backup no pendrive falhou, Senhor "
                "(%s) — não juro cópia que não "
                "conferi." % type(exc).__name__}
    teste = testar_restauracao(destino)
    return {"ok": bool(teste.get("ok")),
            "caminho": destino,
            "arquivos": len(manifesto),
            "texto":
            "Backup fora da rede pronto, Senhor: "
            "%d arquivo(s) em %s, sem segredo. %s"
            % (len(manifesto), destino,
               teste.get("texto") or "")}


def testar_restauracao(caminho_zip):
    """Restauracao testada: abre, confere hash de
    cada arquivo do manifesto e compila o nucleo
    em memoria. Nao sobrescreve nada."""
    if not caminho_zip or not os.path.isfile(
            caminho_zip):
        return {"ok": False, "texto":
                "Não achei esse backup pra testar, "
                "Senhor."}
    try:
        with zipfile.ZipFile(caminho_zip) as z:
            if z.testzip() is not None:
                return {"ok": False, "texto":
                        "Backup corrompido, Senhor — "
                        "restauração NÃO provada."}
            manifesto = json.loads(z.read(
                "MANIFESTO-backup.json").decode(
                    "utf-8"))
            arquivos = manifesto.get("arquivos") or {}
            for rel, esperado in arquivos.items():
                dados = z.read(rel)
                if hashlib.sha256(dados).hexdigest() \
                        != esperado:
                    return {"ok": False, "texto":
                            "Hash não bate em %s, "
                            "Senhor — restauração "
                            "NÃO provada." % rel}
            nucleo = z.read("entalho.py")
            compile(nucleo, "entalho.py", "exec")
    except Exception as exc:
        return {"ok": False, "texto":
                "Teste de restauração falhou, "
                "Senhor (%s) — não juro backup "
                "que não abre." % type(exc).__name__}
    return {"ok": True, "arquivos": len(arquivos),
            "texto":
            "Restauração testada: %d arquivo(s) "
            "com hash conferido e núcleo "
            "compilando. Backup presta."
            % len(arquivos)}


def conferir_github(pasta=None, transporte=None):
    """Repo privado conferido sem expor token."""
    try:
        import upload_github as _gh
        estado = _gh.carregar_estado(pasta)
        repo = (estado.get("repo") or "").strip()
        ultimo = estado.get("ultimo_upload") or ""
        if not repo:
            return {"ok": False, "texto":
                    "GitHub ainda não configurado, "
                    "Senhor — backup fora da rede "
                    "hoje é o pendrive."}
        if transporte is None:
            transporte = _gh._transporte_real
        token = ""
        try:
            import senha_cofre as _cofre
            token = _cofre.obter(
                "github_token", pasta) or ""
        except Exception:
            token = ""
        status, dados = transporte(
            "GET",
            "https://api.github.com/repos/" + repo,
            {"Authorization": "Bearer " + token}
            if token else {}, None)
        if status != 200 or not isinstance(dados,
                                            dict):
            return {"ok": False, "texto":
                    "Não confirmei o GitHub agora, "
                    "Senhor (resposta %s) — não "
                    "juro backup que não vi."
                    % status}
        privado = bool(dados.get("private"))
        return {"ok": privado, "privado": privado,
                "texto":
                "GitHub conferido, Senhor: repo "
                "%s %s%s. Código lá é cópia fora "
                "da rede; segredo continua fora."
                % (repo,
                   "PRIVADO" if privado
                   else "PÚBLICO — atenção, "
                        "deixa privado",
                   ("; último upload %s" % ultimo)
                   if ultimo else "")}
    except Exception:
        return {"ok": False, "texto":
                "Não consegui conferir o GitHub, "
                "Senhor — sem chute."}
