# casa_painel.py — Ultron v7.11.3 (base v7.11.2)
# v7.11.3: apos gravar cena, scene.reload + reler
# com espera curta; entidade ausente confessada.
# Ordem do Senhor (16/12): "o Home Assistant bem
# que podia ser assim" (painel tablet, planta,
# cenas Dia/Noite/Cinema) + "sera que o Ultron
# consegue mexer na pagina inicial mesmo que nao
# tenha interacao de toque agora?" SIM: pela API
# websocket do HA (lovelace/dashboards/list|create
# + lovelace/config/save) eu crio/edito o painel
# "Casa do Duda" SEM toque; o toque e so pra usar
# depois no tablet/TV. Cenas Dia/Noite/Cinema sao
# cenas de verdade do HA (POST /api/config/scene/
# config/<id>, admin) montadas SO com entidades
# reais anunciadas — nada de camera/cortina/
# temperatura inventada: so entra o que existe.
# Antes/depois: leio dashboards/config/cenas,
# backup local, nunca apago dashboard dele; painel
# novo direto com aviso, sobrescrever painel que
# nao e meu so com "sim, sobrescreve o painel".
# Token so do cofre (casa_ha), nunca log/chat.
# Se o token nao for de usuario admin, o HA recusa
# salvar lovelace/cena: confesso o limite exato e
# o caminho, sem fingir que criou.
import json
import os
import re
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
URL_PATH = "casa-do-duda"
TITULO = "Casa do Duda"
MARCADOR_VIEW = "casa-duda-ultron"
ARQUIVO_BACKUP = "casa_painel_backup.json"
ARQUIVO_ESTADO = "casa_painel_estado.json"

# Dominios que entram no painel (so se existirem
# de verdade). lock/alarm/person/device_tracker
# ficam fora: seguranca/privacidade nao viram
# cartao tocavel por padrao.
DOMINIOS_PAINEL = ("light", "switch", "media_player",
                   "climate", "fan", "cover", "camera",
                   "binary_sensor", "sensor")
_SENSOR_OK = ("temperature", "humidity", "battery",
              "power", "energy")
_BINARIO_OK = ("door", "window", "motion",
               "occupancy", "presence", "opening",
               "garage_door")
_COMODOS = ("quarto", "sala", "cozinha", "banheiro",
            "varanda", "corredor", "escritorio",
            "lavanderia", "garagem")

CENAS = {
    "dia": {"id": "ultron_dia", "nome": "Dia",
            "icon": "mdi:weather-sunny"},
    "noite": {"id": "ultron_noite", "nome": "Noite",
              "icon": "mdi:weather-night"},
    "cinema": {"id": "ultron_cinema",
               "nome": "Cinema",
               "icon": "mdi:movie-open"},
}


def _sem_acento(texto):
    import casa_ha as _casa
    return _casa._sem_acento(texto)


def _caminho(nome, pasta=None):
    return os.path.join(pasta or PASTA_ULTRON, nome)


def _gravar(nome, dados, pasta=None):
    try:
        import persistencia as _per
        _per.gravar_json(_caminho(nome, pasta), dados)
        return True
    except Exception:
        return False


# --------------------------------------- websocket --
def _ws_real(cliente, pedidos):
    """Cliente websocket minimo (stdlib, mesmo
    padrao do casa_pagina): handshake, auth com o
    token do cofre, pedidos sequenciais por id.
    Devolve {id: mensagem_result}. So HA local
    conhecido; token nunca sai daqui."""
    import base64
    import hashlib
    import socket as _socket
    import struct as _struct
    host, porta = cliente.host, int(
        cliente.porta_atual or 80)
    timeout = cliente.timeout
    if cliente.esquema == "https":
        import ssl as _ssl
        bruto = _socket.create_connection(
            (host, porta), timeout=timeout)
        sock = _ssl.create_default_context(
            ).wrap_socket(bruto, server_hostname=host)
    else:
        sock = _socket.create_connection(
            (host, porta), timeout=timeout)
    sock.settimeout(timeout)
    try:
        chave = base64.b64encode(os.urandom(16)).decode()
        sock.sendall((
            "GET /api/websocket HTTP/1.1\r\n"
            "Host: %s:%d\r\nUpgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            "Sec-WebSocket-Key: %s\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
            % (host, porta, chave)).encode())
        resposta = b""
        while b"\r\n\r\n" not in resposta:
            parte = sock.recv(4096)
            if not parte:
                raise ConnectionError("handshake fechou")
            resposta += parte
            if len(resposta) > 16384:
                raise ConnectionError("handshake grande")
        cabeca, resto = resposta.split(b"\r\n\r\n", 1)
        if b" 101" not in cabeca.split(b"\r\n")[0]:
            raise ConnectionError("handshake recusado")
        esperado = base64.b64encode(hashlib.sha1(
            (chave + "258EAFA5-E914-47DA-95CA-"
             "C5AB0DC85B11").encode()).digest()).decode()
        if esperado.encode() not in cabeca:
            raise ConnectionError("handshake nao conferiu")
        buffer = [resto]

        def _ler(n):
            while len(buffer[0]) < n:
                parte = sock.recv(65536)
                if not parte:
                    raise ConnectionError("fechou")
                buffer[0] += parte
            saida, buffer[0] = buffer[0][:n], buffer[0][n:]
            return saida

        def _enviar(texto):
            dados = texto.encode()
            mascara = os.urandom(4)
            cab = bytearray([0x81])
            if len(dados) < 126:
                cab.append(0x80 | len(dados))
            elif len(dados) < 65536:
                cab.append(0x80 | 126)
                cab += _struct.pack(">H", len(dados))
            else:
                cab.append(0x80 | 127)
                cab += _struct.pack(">Q", len(dados))
            cab += mascara
            sock.sendall(bytes(cab) + bytes(
                b ^ mascara[i % 4]
                for i, b in enumerate(dados)))

        def _receber():
            mensagem = b""
            while True:
                b1, b2 = _ler(2)
                fim = bool(b1 & 0x80)
                opcode = b1 & 0x0F
                tam = b2 & 0x7F
                if tam == 126:
                    tam = _struct.unpack(">H", _ler(2))[0]
                elif tam == 127:
                    tam = _struct.unpack(">Q", _ler(8))[0]
                if tam > 20000000:
                    raise ConnectionError("frame grande")
                carga = _ler(tam) if tam else b""
                if opcode == 9:
                    mascara = os.urandom(4)
                    sock.sendall(
                        bytes([0x8A, 0x80 | len(carga)])
                        + mascara + bytes(
                            b ^ mascara[i % 4] for i, b
                            in enumerate(carga)))
                    continue
                if opcode == 8:
                    raise ConnectionError("ws fechou")
                mensagem += carga
                if fim:
                    return mensagem.decode(
                        "utf-8", "replace")

        for _ in range(4):
            msg = json.loads(_receber())
            if msg.get("type") == "auth_required":
                _enviar(json.dumps(
                    {"type": "auth",
                     "access_token": cliente.token}))
            elif msg.get("type") == "auth_ok":
                break
            elif msg.get("type") == "auth_invalid":
                raise ConnectionError("token recusado")
        else:
            raise ConnectionError("auth nao confirmou")
        resultados = {}
        for pedido in pedidos:
            _enviar(json.dumps(pedido))
            for _ in range(12):
                msg = json.loads(_receber())
                if msg.get("id") == pedido.get("id") \
                        and msg.get("type") == "result":
                    resultados[pedido["id"]] = msg
                    break
            else:
                resultados[pedido["id"]] = {
                    "id": pedido["id"], "success": False,
                    "error": {"code": "sem_resposta",
                              "message": "sem resposta"}}
        return resultados
    finally:
        try:
            sock.close()
        except Exception:
            pass


def _ws(cliente, pedidos, transporte_ws=None):
    """transporte_ws(cliente, pedidos) injetavel
    pros testes; padrao = _ws_real."""
    if transporte_ws is not None:
        return transporte_ws(cliente, pedidos)
    return _ws_real(cliente, pedidos)


def _erro_ws(msg):
    """(codigo, texto) de um result websocket."""
    if not isinstance(msg, dict):
        return "sem_resposta", "sem resposta"
    if msg.get("success"):
        return "", ""
    erro = msg.get("error") or {}
    return (str(erro.get("code") or "erro"),
            str(erro.get("message") or "recusado"))


def _eh_permissao(codigo, texto=""):
    blob = (str(codigo) + " " + str(texto)).lower()
    return any(p in blob for p in (
        "unauthorized", "forbidden", "not_allowed",
        "admin", "permission", "401", "403"))


_TEXTO_PERMISSAO = (
    "o token que eu guardo não é de um usuário "
    "administrador do Home Assistant, Senhor — "
    "salvar painel/cena exige admin. Caminho: no "
    "HA, Configurações → Pessoas → seu usuário "
    "como Administrador (ou gera o token logado "
    "como admin) e cola o token novo aqui na "
    "Conversa do PC que eu guardo mascarado. "
    "Nada foi fingido: o que não salvou, não salvou.")


# -------------------------------------- entidades --
def nome_painel(ent):
    """Nome legivel curto (v7.13.2, foto do tablet:
    nome truncado nao dizia nada). v7.13.6: webcam
    do servidor da casa (motionEye, Camera1) vira
    'Camera da casa', nao o nome generico."""
    blob = _sem_acento(
        (ent.get("nome") or "") + " "
        + (ent.get("entity_id") or "")).lower()
    if ent.get("dominio") == "camera":
        # v7.13.7: webcam do PC (generic camera
        # "Olhos do Ultron") nao vira "Camera da
        # casa" — sao duas cameras distintas.
        if "olhos do ultron" in blob \
                or "olhos_do_ultron" in blob \
                or (ent.get("nome") or "").strip(
                    ).lower() == "olhos" \
                or (ent.get("entity_id") or "") \
                == "camera.olhos" \
                or "8766" in blob \
                or "stream_mjpg" in blob \
                or "stream.mjpg" in blob:
            return "Olhos do Ultron"
        nome = str(ent.get("nome") or "").strip()
        generico = _sem_acento(nome).lower()
        if not nome or re.fullmatch(
                r"(camera|webcam|cam)\s*\d*", generico) \
                or "motioneye" in blob:
            return "Câmera da casa"
        return nome
    if "adguard" in blob:
        return "AdGuard Home"
    if ent.get("dominio") == "media_player":
        if "samsung" in blob:
            return "Samsung sala"
        if "roku" in blob:
            return "Roku sala"
        if "philips" in blob or "quarto" in blob:
            return "TV Quarto"
    nome = str(ent.get("nome") or "").strip()
    return nome or str(ent.get("entity_id") or "")


def _forca_estado(ent):
    estado = str(ent.get("estado") or "")
    return {"playing": 5, "on": 4, "idle": 3,
            "paused": 3, "off": 2,
            "unavailable": 0, "unknown": 0,
            "": 0}.get(estado, 1)


_AUXILIAR_MIDIA = (
    "silenciar", "mudo", "mute", "muted",
    "identificar", "identify", "private listening",
    "fones de ouvido", "headphone", "headphones")


def _auxiliar_de_midia(ent, resumidas):
    """Switch auxiliar do mesmo aparelho de midia
    (v7.13.5, foto 17:32: cartao 'Roku ... Sile...
    Desligado' sobrando). O media_player principal
    ja tem volume/mudo; switch de silenciar e
    afins nao vira cartao. Switch comum (tomada,
    AdGuard) fica."""
    if ent.get("dominio") != "switch":
        return False
    blob = _sem_acento(
        (ent.get("nome") or "") + " "
        + (ent.get("entity_id") or "")).lower()
    if "adguard" in blob:
        return False
    if any(p in blob for p in _AUXILIAR_MIDIA):
        return True
    tronco = str(ent.get("entity_id") or "").split(
        ".", 1)[-1]
    for outra in resumidas or []:
        if outra.get("dominio") != "media_player":
            continue
        tronco_midia = str(
            outra.get("entity_id") or "").split(
                ".", 1)[-1]
        if tronco_midia and tronco.startswith(
                tronco_midia + "_"):
            return True
    return False


_AUXILIAR_CAMERA = (
    "motion detection", "deteccao de movimento",
    "text overlay", "video streaming",
    "transmissao de video", "still image",
    "movie capture", "upload enabled",
    "captura de filme", "captura de imagem")


def _auxiliar_de_camera(ent, resumidas):
    """Switch auxiliar da camera (v7.13.6,
    motionEye: deteccao/streaming/captura do mesmo
    aparelho) nao vira cartao solto — o cartao da
    camera e o principal. Switch comum fica."""
    if ent.get("dominio") != "switch":
        return False
    blob = _sem_acento(
        (ent.get("nome") or "") + " "
        + (ent.get("entity_id") or "")).lower()
    if any(p in blob for p in _AUXILIAR_CAMERA):
        return True
    tronco = str(ent.get("entity_id") or "").split(
        ".", 1)[-1]
    for outra in resumidas or []:
        if outra.get("dominio") != "camera":
            continue
        tronco_cam = str(
            outra.get("entity_id") or "").split(
                ".", 1)[-1]
        if tronco_cam and tronco.startswith(
                tronco_cam + "_"):
            return True
    return False


def entidades_painel(resumidas):
    """So entidade real anunciada, dominio seguro,
    SEM duplicado (v7.13.2): mesma TV/Roku com duas
    entidades vira um cartao so — fica a viva
    (playing/on/idle vence off/unavailable).
    AdGuard vira um cartao so. Switch auxiliar de
    midia (silenciar/mudo do Roku, v7.13.5) fora.
    Camera real (v7.13.6, motionEye) entra uma
    vez por entidade; sem camera anunciada, nenhum
    cartao de camera nasce. Sensor/binario so
    classes uteis, nunca inventado."""
    melhores = {}
    ordem = []
    for ent in resumidas or []:
        dominio = ent.get("dominio") or ""
        if dominio not in DOMINIOS_PAINEL:
            continue
        if _auxiliar_de_midia(ent, resumidas):
            continue
        if _auxiliar_de_camera(ent, resumidas):
            continue
        classe = str(ent.get("device_class") or "")
        if dominio == "sensor" and classe not in _SENSOR_OK:
            continue
        if dominio == "binary_sensor" \
                and classe not in _BINARIO_OK:
            continue
        chave = (dominio, _sem_acento(
            nome_painel(ent)).lower())
        if dominio == "camera":
            # Duas cameras reais distintas nao se
            # apagam pelo mesmo nome legivel; a mesma
            # entidade repetida vira um cartao so.
            chave = ("camera",
                     str(ent.get("entity_id") or ""))
        if "adguard" in chave[1]:
            chave = ("adguard", "adguard home")
        if chave not in melhores:
            melhores[chave] = ent
            ordem.append(chave)
        elif _forca_estado(ent) > \
                _forca_estado(melhores[chave]):
            melhores[chave] = ent
    return [melhores[c] for c in ordem]


def _comodo_de(ent, area_registro=""):
    if ent.get("dominio") == "camera":
        # v7.13.6: camera mora na secao Seguranca,
        # nao some no comodo onde o servidor esta.
        return "Segurança"
    if area_registro:
        return area_registro
    area_local = str(ent.get("area") or "").strip()
    if area_local:
        return area_local
    blob = _sem_acento(
        (ent.get("nome") or "") + " "
        + (ent.get("entity_id") or "")).lower()
    if "roku" in blob or "sala" in blob:
        return "Sala"
    if "philips" in blob or "quarto" in blob:
        return "Quarto"
    for comodo in _COMODOS:
        if comodo in blob:
            return comodo.capitalize()
    return "Casa"


def montar_cenas(resumidas):
    """Cenas Dia/Noite/Cinema SO com entidade real
    disponivel. Cena sem acao real nao nasce."""
    disponiveis = [e for e in entidades_painel(resumidas)
                   if e.get("estado") not in (
                       "unavailable", "unknown", "")]
    luzes = [e for e in disponiveis
             if e["dominio"] == "light"]
    tvs = [e for e in disponiveis
           if e["dominio"] == "media_player"]
    tv_cinema = None
    for ent in tvs:
        blob = _sem_acento(
            ent["nome"] + " " + ent["entity_id"]).lower()
        if "roku" in blob or "sala" in blob:
            tv_cinema = ent
            break
    if tv_cinema is None and tvs:
        tv_cinema = tvs[0]
    definicoes = {
        "dia": [(e, "on") for e in luzes],
        "noite": [(e, "off") for e in luzes + tvs],
        "cinema": [(e, "off") for e in luzes]
                  + ([(tv_cinema, "on")]
                     if tv_cinema else []),
    }
    cenas = {}
    for chave, itens in definicoes.items():
        if not itens:
            continue
        info = CENAS[chave]
        cenas[chave] = {
            "id": info["id"], "nome": info["nome"],
            "icon": info["icon"],
            "entities": {
                e["entity_id"]: {"state": estado}
                for e, estado in itens},
            "acoes": [
                {"entity_id": e["entity_id"],
                 "nome": e["nome"],
                 "acao": "ligar" if estado == "on"
                         else "desligar"}
                for e, estado in itens],
        }
    return cenas


def montar_config(resumidas, areas_por_entidade=None,
                  cenas_criadas=None):
    """Config lovelace: saudacao, cenas tocaveis,
    comodos com cartoes reais. Sem dispositivo
    inventado: cartao so de entidade anunciada."""
    areas_por_entidade = areas_por_entidade or {}
    ents = entidades_painel(resumidas)
    por_comodo = {}
    for ent in ents:
        area = areas_por_entidade.get(
            ent["entity_id"]) or {}
        comodo = _comodo_de(ent, area.get("nome") or "")
        por_comodo.setdefault(comodo, []).append(
            (ent, area))
    secoes = []
    secoes.append({"type": "grid", "cards": [
        {"type": "markdown", "content": (
            "## {% set h = now().hour %}"
            "{% if h < 6 %}Boa madrugada"
            "{% elif h < 12 %}Bom dia"
            "{% elif h < 18 %}Boa tarde"
            "{% else %}Boa noite{% endif %}, Senhor\n"
            "Casa do Duda — painel montado pelo "
            "Ultron, só com o que existe de verdade.")},
    ]})
    # v7.15.2: Cenas fora do painel por enquanto
    # (ordem do Senhor 20:44), sem apagar cenas
    # da casa. Cameras lado a lado seguem.
    ordem = ["Segurança"] + [
        c.capitalize() for c in _COMODOS] + ["Casa"]
    nomes_camera_vistos = {}
    for comodo in sorted(
            por_comodo,
            key=lambda c: (ordem.index(c)
                           if c in ordem else 99, c)):
        itens = por_comodo[comodo]
        cartoes = [{"type": "heading",
                    "heading": comodo}]
        # v7.13.2: sem cartao "area" — ele repetia
        # os mesmos aparelhos dos tiles (foto do
        # tablet: Roku/TV Quarto duplicados).
        cameras=[]
        for ent, _area in itens:
            if ent["dominio"] == "camera":
                nome_cam = nome_painel(ent)
                vistos = nomes_camera_vistos.get(nome_cam,0)+1
                nomes_camera_vistos[nome_cam]=vistos
                if vistos>1: nome_cam="%s %d"%(nome_cam,vistos)
                cameras.append({"type":"picture-entity","entity":ent["entity_id"],"name":nome_cam,"camera_view":"live","show_name":True,"show_state":False,"aspect_ratio":"16:9"})
            else:
                cartoes.append({"type":"tile","entity":ent["entity_id"],"name":nome_painel(ent)})
        # v7.15.1: cameras lado a lado, mesma altura
        for i in range(0,len(cameras),2):
            par=cameras[i:i+2]
            cartoes.insert(1+i//2,{"type":"horizontal-stack","cards":par} if len(par)==2 else par[0])
        secoes.append({"type": "grid",
                       "cards": cartoes})
    return {"title": TITULO, "views": [{
        "title": TITULO, "path": MARCADOR_VIEW,
        "icon": "mdi:home-heart", "type": "sections",
        "sections": secoes}]}


def _entidades_na_config(config):
    achadas = set()
    texto = json.dumps(config or {})
    for eid in re.findall(
            r'"entity"\s*:\s*"([a-z_]+\.[a-z0-9_]+)"',
            texto):
        achadas.add(eid)
    for eid in re.findall(
            r'"entity_id"\s*:\s*"([a-z_]+\.[a-z0-9_]+)"',
            texto):
        achadas.add(eid)
    return achadas


def _config_e_minha(config):
    try:
        views = (config or {}).get("views") or []
        return any(v.get("path") == MARCADOR_VIEW
                   for v in views if isinstance(v, dict))
    except Exception:
        return False


# ------------------------------------------ criar --
def criar_painel(cfg=None, pasta=None, transporte=None,
                 transporte_ws=None,
                 confirmado_sobrescrever=False,
                 dormir=None):
    """Cria/atualiza painel + cenas sem toque.
    Devolve (ok, texto_honesto)."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return False, cliente.erro_url
    if not cliente.token:
        return False, (
            "Sem token do assistente da casa, Senhor "
            "— não consigo mexer na página inicial. "
            "Cola o token aqui na Conversa do PC "
            "(guardo mascarado) que eu crio o painel.")
    if not _casa._host_local(cliente.host):
        return False, (
            "O endereço guardado não é da rede de "
            "casa, Senhor — não mando token nem "
            "config pra fora. Confere na aba Casa.")
    ok, estados = cliente.estados()
    if not ok:
        return False, (
            "O assistente da casa não respondeu, "
            "Senhor — não criei painel nenhum. (%s)"
            % str(estados)[:160])
    resumidas = _casa.resumir_entidades(
        estados, _casa.carregar_entidades_locais(pasta))
    ents_painel = entidades_painel(resumidas)
    if not ents_painel:
        return False, (
            "Enxergo o assistente da casa, Senhor, "
            "mas nenhuma entidade que sirva pra "
            "painel (TV/luz/tomada/sensor real). "
            "Não invento dispositivo: quando tiver "
            "algo conectado, diz 'cria o painel da "
            "casa' de novo.")
    # Antes: dashboards + areas/registros (leitura).
    try:
        res = _ws(cliente, [
            {"id": 1, "type": "lovelace/dashboards/list"},
            {"id": 2, "type": "config/area_registry/list"},
            {"id": 3,
             "type": "config/entity_registry/list"},
            {"id": 4,
             "type": "config/device_registry/list"},
        ], transporte_ws)
    except Exception as exc:
        return False, (
            "Não consegui falar websocket com o "
            "assistente da casa, Senhor (%s) — "
            "painel não criado, nada fingido."
            % type(exc).__name__)
    codigo, erro = _erro_ws(res.get(1))
    if codigo:
        if _eh_permissao(codigo, erro):
            return False, ("Não criei o painel, "
                           "Senhor: " + _TEXTO_PERMISSAO)
        return False, (
            "O assistente da casa recusou listar os "
            "painéis, Senhor (%s) — nada mexi."
            % (erro or codigo)[:120])
    dashboards = (res[1].get("result") or []) \
        if isinstance(res.get(1), dict) else []
    existente = None
    for dash in dashboards:
        if isinstance(dash, dict) and \
                dash.get("url_path") == URL_PATH:
            existente = dash
            break
    config_antes = None
    if existente is not None:
        try:
            res_cfg = _ws(cliente, [{
                "id": 5, "type": "lovelace/config",
                "url_path": URL_PATH}], transporte_ws)
        except Exception:
            res_cfg = {}
        cod_cfg, _e = _erro_ws(res_cfg.get(5))
        if not cod_cfg:
            config_antes = res_cfg[5].get("result")
        if config_antes and not _config_e_minha(
                config_antes) \
                and not confirmado_sobrescrever:
            _gravar(ARQUIVO_BACKUP, {
                "quando": time.time(),
                "dashboard_antes": config_antes,
                "motivo": "sobrescrita recusada sem sim",
            }, pasta)
            return False, (
                "Já existe um painel '%s' no assistente "
                "da casa que não fui eu que montei, "
                "Senhor — não sobrescrevo sem seu sim. "
                "Guardei backup local dele. Diz 'sim, "
                "sobrescreve o painel' que eu troco "
                "pelo painel da casa (o seu continua "
                "no backup)." % URL_PATH)
    # Areas reais por entidade (registro; sem
    # permissao de registro, sigo com nome/local).
    areas = {}
    if not _erro_ws(res.get(2))[0]:
        for area in res[2].get("result") or []:
            if isinstance(area, dict):
                areas[area.get("area_id")] = \
                    area.get("name") or ""
    aparelhos = {}
    if not _erro_ws(res.get(4))[0]:
        for dev in res[4].get("result") or []:
            if isinstance(dev, dict):
                aparelhos[dev.get("id")] = \
                    dev.get("area_id")
    areas_por_entidade = {}
    if not _erro_ws(res.get(3))[0]:
        for reg in res[3].get("result") or []:
            if not isinstance(reg, dict):
                continue
            area_id = reg.get("area_id") or aparelhos.get(
                reg.get("device_id"))
            if area_id and areas.get(area_id):
                areas_por_entidade[reg.get("entity_id")] = {
                    "area_id": area_id,
                    "nome": areas[area_id]}
    # Cenas reais via config REST (admin). Antes:
    # GET de cada uma pro backup.
    cenas = {}  # v7.15.2: sem Cenas por enquanto
    cenas_antes = {}
    cenas_criadas = {}
    falhas_cena = []
    for chave, cena in cenas.items():
        caminho = "/api/config/scene/config/" + cena["id"]
        st, dados, _erro = cliente._chamar("GET", caminho)
        if st == 200 and isinstance(dados, dict):
            cenas_antes[cena["id"]] = dados
        corpo = {"name": cena["nome"],
                 "icon": cena["icon"],
                 "entities": cena["entities"]}
        st, _dados, erro_rest = cliente._chamar(
            "POST", caminho, corpo)
        if st in (200, 201):
            cenas_criadas[chave] = cena
        elif st in (401, 403) or _eh_permissao(st, erro_rest):
            falhas_cena.append(
                "%s (permissão)" % cena["nome"])
        else:
            falhas_cena.append(
                "%s (HA respondeu %s)"
                % (cena["nome"], st or "nada"))
    # v7.11.3: cena gravada via config nem sempre
    # vira entidade na hora (real: Noite/Cinema
    # montadas, entidade nao apareceu na releitura).
    # Recarrega as cenas e espera curto antes de
    # conferir; se nao aparecer, confessa abaixo.
    recarga_cena = None
    if cenas_criadas:
        try:
            st_r, _d_r, _e_r = cliente._chamar(
                "POST", "/api/services/scene/reload",
                {})
            recarga_cena = st_r
        except Exception:
            recarga_cena = None
    _gravar(ARQUIVO_BACKUP, {
        "quando": time.time(),
        "dashboard_antes": config_antes,
        "cenas_antes": cenas_antes,
    }, pasta)
    # v7.13.2: reler estados e achar a entidade
    # REAL de cada cena (o entity_id pode ser
    # scene.noite, nao scene.ultron_noite) ANTES
    # de montar o painel. Sem entidade viva, a
    # cena nao vira cartao quebrado — confesso.
    dormir_fn = dormir or time.sleep
    cenas_vivas = []
    for _tentativa in range(4):
        ok2, estados2 = cliente.estados()
        if ok2:
            por_nome = {}
            ids_vivos = set()
            for e in estados2:
                if not isinstance(e, dict):
                    continue
                eid = str(e.get("entity_id") or "")
                ids_vivos.add(eid)
                if eid.startswith("scene."):
                    amigavel = _sem_acento(str(
                        (e.get("attributes") or {}).get(
                            "friendly_name") or "")
                    ).lower().strip()
                    if amigavel:
                        por_nome[amigavel] = eid
            cenas_vivas = []
            for chave, cena in cenas_criadas.items():
                eid = por_nome.get(_sem_acento(
                    cena["nome"]).lower())
                if not eid and "scene." + cena["id"] \
                        in ids_vivos:
                    eid = "scene." + cena["id"]
                cena["entity_id"] = eid or ""
                if eid:
                    cenas_vivas.append(cena["nome"])
            if len(cenas_vivas) >= len(cenas_criadas):
                break
        if _tentativa < 3 and cenas_criadas:
            try:
                dormir_fn(1.0)
            except Exception:
                break
    # Painel: cria registro se nao existe, salva
    # config, relê e confere entidades/cenas.
    config = montar_config(resumidas, areas_por_entidade,
                           cenas_criadas)
    pedidos = []
    proximo = 10
    if existente is None:
        pedidos.append({
            "id": proximo,
            "type": "lovelace/dashboards/create",
            "url_path": URL_PATH, "title": TITULO,
            "icon": "mdi:home-heart",
            "show_in_sidebar": True,
            "require_admin": False})
        proximo += 1
    pedidos.append({
        "id": proximo, "type": "lovelace/config/save",
        "url_path": URL_PATH, "config": config})
    id_save = proximo
    try:
        res_save = _ws(cliente, pedidos, transporte_ws)
    except Exception as exc:
        return False, (
            "Tropecei salvando o painel, Senhor (%s) "
            "— backup local guardado, nada fingido."
            % type(exc).__name__)
    for pedido in pedidos:
        codigo, erro = _erro_ws(res_save.get(pedido["id"]))
        if codigo:
            if _eh_permissao(codigo, erro):
                return False, (
                    "Não salvei o painel, Senhor: "
                    + _TEXTO_PERMISSAO)
            return False, (
                "O assistente da casa recusou salvar "
                "o painel, Senhor (%s) — backup local "
                "guardado, seu painel antigo intacto."
                % (erro or codigo)[:140])
    # Depois: relê config e estados das cenas.
    conferido = []
    try:
        res_depois = _ws(cliente, [{
            "id": 20, "type": "lovelace/config",
            "url_path": URL_PATH}], transporte_ws)
    except Exception:
        res_depois = {}
    config_depois = None
    if not _erro_ws(res_depois.get(20))[0]:
        config_depois = res_depois[20].get("result")
    if config_depois and _config_e_minha(config_depois):
        na_config = _entidades_na_config(config_depois)
        esperadas = {e["entity_id"] for e in ents_painel}
        conferido.append(
            "%d de %d entidades no painel relido, "
            "sem duplicado"
            % (len(esperadas & na_config),
               len(esperadas)))
        faltando = esperadas - na_config
        if faltando:
            conferido.append(
                "ATENCAO: %d entidade(s) real(is) nao "
                "voltou(ram) no painel relido: %s"
                % (len(faltando),
                   ", ".join(sorted(faltando)[:4])))
        quebradas = na_config - esperadas - {
            c["entity_id"] for c in
            cenas_criadas.values()
            if c.get("entity_id")}
        if quebradas:
            conferido.append(
                "ATENCAO: %d cartao(oes) sem entidade "
                "viva: %s" % (len(quebradas),
                              ", ".join(sorted(
                                  quebradas)[:4])))
    else:
        return False, (
            "Salvei, mas relendo o painel ele não "
            "voltou como o meu, Senhor — não digo "
            "que ficou pronto. Backup local em %s."
            % ARQUIVO_BACKUP)
    _gravar(ARQUIVO_ESTADO, {
        "quando": time.time(), "url_path": URL_PATH,
        "entidades": sorted(
            e["entity_id"] for e in ents_painel),
        "cenas": sorted(cenas_criadas),
        "cenas_vivas": cenas_vivas,
    }, pasta)
    comodos = sorted({_comodo_de(
        e, (areas_por_entidade.get(e["entity_id"])
            or {}).get("nome") or "")
        for e in ents_painel})
    partes = [
        "Consigo sim, Senhor — e já mexi sem toque "
        "nenhum: painel '%s' criado/atualizado no "
        "assistente da casa (/%s), %d dispositivo(s) "
        "real(is) em %s, conferido relendo (%s)."
        % (TITULO, URL_PATH, len(ents_painel),
           ", ".join(comodos), "; ".join(conferido))]
    cameras = [e for e in ents_painel
               if e.get("dominio") == "camera"]
    if cameras:
        sem_imagem = [e for e in cameras
                      if e.get("estado") in (
                          "unavailable", "unknown", "")]
        nomes_cam = []
        for e in cameras:
            n = nome_painel(e)
            if n not in nomes_cam:
                nomes_cam.append(n)
        partes.append(
            "%s entrou no painel, na seção "
            "Segurança, com imagem ao vivo%s."
            % (" e ".join(nomes_cam),
               " — mas entidade voltou sem imagem "
               "agora, Senhor: confere a transmissão "
               "de vídeo (motionEye pra Câmera da "
               "casa; 'ativa meus olhos na casa' "
               "pros Olhos do Ultron)"
               if sem_imagem else ""))
    if cenas_criadas:
        partes.append(
            "Cenas %s montadas só com o que existe%s. "
            "Toca nelas no tablet/TV ou diz 'cena "
            "noite'/'modo cinema' que eu rodo as "
            "mesmas e confiro."
            % (", ".join(c["nome"] for c in
                         cenas_criadas.values()),
               (" — vivas no HA: "
                + ", ".join(cenas_vivas))
               if cenas_vivas else
               " (entidade da cena não apareceu na "
               "releitura, então NÃO pus cartão dela "
               "no painel pra não ficar quebrado; "
               "por voz eu executo as ações e "
               "confiro uma a uma)"))
    partes.append(
        "Cenas fora do painel por enquanto, "
        "Senhor — não apaguei cena nenhuma da casa.")
    if falhas_cena:
        partes.append(
            "Não consegui gravar a cena %s no HA%s."
            % (", ".join(falhas_cena),
               " — " + _TEXTO_PERMISSAO
               if any("permissão" in f
                      for f in falhas_cena) else ""))
    partes.append(
        "Backup do que havia antes guardado local; "
        "nenhum painel seu foi apagado.")
    return True, " ".join(partes)


def executar_cena(nome, cfg=None, pasta=None,
                  transporte=None, dormir=None):
    """Voz roda a MESMA cena do painel: chama a
    cena do HA se ela existir e confere cada alvo
    relendo; alvo que nao confirmou, executo direto
    e confiro (controlar). Sem cena montavel com o
    real de hoje, confessa."""
    import casa_ha as _casa
    chave = _sem_acento(str(nome or "")).lower().strip()
    chave = {"filme": "cinema"}.get(chave, chave)
    if chave not in CENAS:
        return False, ("Cena '%s' não conheço, Senhor "
                       "— tenho Dia, Noite e Cinema."
                       % nome)
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url or not cliente.token:
        return False, (
            "Sem acesso ao assistente da casa, "
            "Senhor — cena %s não rodei."
            % CENAS[chave]["nome"])
    ok, estados = cliente.estados()
    if not ok:
        return False, (
            "O assistente da casa não respondeu, "
            "Senhor — cena %s não rodei nem fingi."
            % CENAS[chave]["nome"])
    resumidas = _casa.resumir_entidades(
        estados, _casa.carregar_entidades_locais(pasta))
    cena = montar_cenas(resumidas).get(chave)
    if not cena:
        return False, (
            "Cena %s sem ação real hoje, Senhor — "
            "não invento dispositivo pra ela."
            % CENAS[chave]["nome"])
    ids = {str(e.get("entity_id") or "")
           for e in estados if isinstance(e, dict)}
    via_cena = "scene." + cena["id"] in ids
    if via_cena:
        cliente.servico("scene", "turn_on",
                        {"entity_id": "scene."
                         + cena["id"]})
        (dormir or time.sleep)(1)
    textos = []
    tudo = True
    for acao in cena["acoes"]:
        alvo_estado = ("on" if acao["acao"] == "ligar"
                       else "off")
        atual = cliente.estado_entidade(
            acao["entity_id"]) or {}
        estado_atual = str(atual.get("state") or "")
        confirmado = (
            estado_atual == alvo_estado or
            (alvo_estado == "on" and estado_atual in
             ("playing", "paused", "idle")))
        if confirmado:
            continue
        ok_um, texto_um = _casa.controlar(
            acao["entity_id"], acao["acao"], cfg=cfg,
            pasta=pasta, transporte=transporte,
            dormir=dormir)
        tudo = tudo and ok_um
        if not ok_um:
            textos.append(texto_um)
    if tudo:
        return True, (
            "Cena %s feita e conferida, Senhor%s."
            % (cena["nome"],
               " pela cena do painel" if via_cena
               else " ação por ação (a cena ainda "
                    "não tá gravada no HA — diz "
                    "'cria o painel da casa')"))
    return False, (
        "Cena %s não confirmou tudo, Senhor: %s"
        % (cena["nome"], " ".join(textos)[:280]))
