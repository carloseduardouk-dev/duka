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
MAPA_PATH = "mapa-casa-ultron"
MAPA_PREFIXO_COMODO = "mapa-"
MAPA_SUFIXO_COMODO = "-ultron"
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


_ICONES_COMODO = {
    "seguranca": "mdi:shield-home",
    "quarto": "mdi:bed",
    "sala": "mdi:sofa",
    "sala de estar": "mdi:sofa",
    "cozinha": "mdi:stove",
    "banheiro": "mdi:shower",
    "varanda": "mdi:balcony",
    "corredor": "mdi:door-open",
    "escritorio": "mdi:desk",
    "lavanderia": "mdi:washing-machine",
    "garagem": "mdi:garage",
    "entrada": "mdi:door",
    "casa": "mdi:home",
}
_DOMINIOS_TOCAR_ALTERNA = (
    "light", "switch", "fan", "media_player",
    "climate", "cover")


def _slug_mapa(texto):
    slug = re.sub(r"[^a-z0-9]+", "-",
                  _sem_acento(str(texto or "")).lower())
    return slug.strip("-") or "casa"


def _path_comodo_mapa(comodo):
    return (MAPA_PREFIXO_COMODO + _slug_mapa(comodo)
            + MAPA_SUFIXO_COMODO)


def _icone_comodo(comodo):
    return _ICONES_COMODO.get(
        _sem_acento(str(comodo or "")).lower(),
        "mdi:floor-plan")


def _ordenar_comodos(por_comodo):
    ordem = ["Segurança"] + [
        c.capitalize() for c in _COMODOS] + ["Casa"]
    return sorted(
        por_comodo,
        key=lambda c: (ordem.index(c)
                       if c in ordem else 99, c))


def _por_comodo(resumidas, areas_por_entidade=None):
    areas_por_entidade = areas_por_entidade or {}
    por_comodo = {}
    for ent in entidades_painel(resumidas):
        area = areas_por_entidade.get(
            ent["entity_id"]) or {}
        comodo = _comodo_de(ent, area.get("nome") or "")
        por_comodo.setdefault(comodo, []).append(
            (ent, area))
    return por_comodo


def _cartao_tocavel(ent, nome=None):
    """Cartao grande de toque: aparelho controlavel
    alterna no toque e abre detalhes segurando;
    sensor/camera abre detalhes. So entidade real
    ja filtrada por entidades_painel."""
    nome = nome or nome_painel(ent)
    if ent.get("dominio") == "camera":
        return {"type": "picture-entity",
                "entity": ent["entity_id"],
                "name": nome,
                "camera_view": "live",
                "show_name": True,
                "show_state": False,
                "aspect_ratio": "16:9",
                "tap_action": {"action": "more-info"},
                "hold_action": {"action": "more-info"}}
    alterna = ent.get("dominio") in _DOMINIOS_TOCAR_ALTERNA
    return {
        "type": "tile",
        "entity": ent["entity_id"],
        "name": nome,
        "vertical": True,
        "tap_action": {
            "action": "toggle" if alterna else "more-info"},
        "hold_action": {"action": "more-info"},
        "grid_options": {"columns": 6, "rows": 2},
    }


def _botao_mapa(nome, icone, destino):
    return {
        "type": "button",
        "name": nome,
        "icon": icone,
        "show_name": True,
        "show_icon": True,
        "show_state": False,
        "tap_action": {
            "action": "navigate",
            "navigation_path": destino},
        "hold_action": {"action": "none"},
        "grid_options": {"columns": 6, "rows": 2},
    }


def montar_views_mapa(por_comodo):
    """Mapa tocavel da casa sem inventar planta:
    a geometria real da casa nao e conhecida, entao
    cada comodo REAL vira um bloco grande tocavel;
    tocar abre a subvista daquele comodo, com os
    aparelhos reais dele tocaveis e voltar pro mapa.
    Nenhum comodo/aparelho nasce sem entidade real."""
    comodos = _ordenar_comodos(por_comodo)
    botoes = []
    views_comodo = []
    nomes_camera_vistos = {}
    for comodo in comodos:
        path = _path_comodo_mapa(comodo)
        botoes.append(_botao_mapa(
            comodo, _icone_comodo(comodo),
            "/%s/%s" % (URL_PATH, path)))
        cartoes = [
            _botao_mapa(
                "Voltar ao mapa", "mdi:floor-plan",
                "/%s/%s" % (URL_PATH, MAPA_PATH)),
            {"type": "heading", "heading": comodo,
             "icon": _icone_comodo(comodo)},
            {"type": "markdown", "content": (
                "Toca num aparelho pra ligar/desligar; "
                "segura pra ver detalhes, Senhor.")},
        ]
        cameras = []
        for ent, _area in por_comodo[comodo]:
            if ent["dominio"] == "camera":
                nome_cam = nome_painel(ent)
                vistos = nomes_camera_vistos.get(
                    nome_cam, 0) + 1
                nomes_camera_vistos[nome_cam] = vistos
                if vistos > 1:
                    nome_cam = "%s %d" % (nome_cam, vistos)
                cameras.append(
                    _cartao_tocavel(ent, nome_cam))
            else:
                cartoes.append(_cartao_tocavel(ent))
        for i in range(0, len(cameras), 2):
            par = cameras[i:i + 2]
            cartoes.insert(
                3 + i // 2,
                {"type": "horizontal-stack",
                 "cards": par}
                if len(par) == 2 else par[0])
        views_comodo.append({
            "title": comodo,
            "path": path,
            "icon": _icone_comodo(comodo),
            "type": "sections",
            "subview": True,
            "sections": [{"type": "grid",
                          "cards": cartoes}],
        })
    mapa = {
        "title": "Mapa da casa",
        "path": MAPA_PATH,
        "icon": "mdi:floor-plan",
        "type": "sections",
        "sections": [{"type": "grid", "cards": [
            {"type": "markdown", "content": (
                "## Mapa da casa\n"
                "Toca num cômodo, Senhor. Só entra "
                "cômodo e aparelho que existe de "
                "verdade na casa.")},
            _botao_mapa(
                "Voltar ao painel", "mdi:home-heart",
                "/%s/%s" % (URL_PATH, MARCADOR_VIEW)),
        ] + botoes}],
    }
    return [mapa] + views_comodo


def _eh_view_mapa(view):
    path = str((view or {}).get("path") or "")
    return path == MAPA_PATH or (
        path.startswith(MAPA_PREFIXO_COMODO)
        and path.endswith(MAPA_SUFIXO_COMODO)
        and path not in (MARCADOR_VIEW,))


def _garantir_botao_mapa(config):
    """Botao grande Mapa da casa na vista principal,
    uma vez so, sem duplicar a cada atualizacao."""
    for view in (config or {}).get("views") or []:
        if not isinstance(view, dict):
            continue
        if view.get("path") not in (MARCADOR_VIEW, None):
            continue
        secoes = view.get("sections")
        if not isinstance(secoes, list) or not secoes:
            return False
        texto = json.dumps(secoes)
        if MAPA_PATH in texto:
            return False
        primeira = secoes[0]
        if isinstance(primeira, dict):
            primeira.setdefault("cards", []).append(
                _botao_mapa(
                    "Mapa da casa", "mdi:floor-plan",
                    "/%s/%s" % (URL_PATH, MAPA_PATH)))
            return True
    return False


def aplicar_mapa_tocavel(config, resumidas,
                         areas_por_entidade=None):
    """(config_nova, comodos) trocando so as vistas
    do mapa; vista principal, wallpanel/descanso e
    vistas do Senhor ficam intactas."""
    import copy as _copy_mapa
    nova = _copy_mapa.deepcopy(config or {})
    views = [v for v in (nova.get("views") or [])
             if isinstance(v, dict)
             and not _eh_view_mapa(v)]
    por_comodo = _por_comodo(
        resumidas, areas_por_entidade)
    nova["views"] = views + montar_views_mapa(
        por_comodo)
    _garantir_botao_mapa(nova)
    return nova, _ordenar_comodos(por_comodo)


def remover_mapa_tocavel(config):
    """(config_nova, tirou) sem apagar aparelho,
    cena, vista principal nem descanso."""
    import copy as _copy_mapa
    nova = _copy_mapa.deepcopy(config or {})
    antes = len(nova.get("views") or [])
    nova["views"] = [
        v for v in (nova.get("views") or [])
        if not (isinstance(v, dict)
                and _eh_view_mapa(v))]
    tirou = len(nova["views"]) != antes
    # Botao que apontava pro mapa sai junto.
    for view in nova["views"]:
        if not isinstance(view, dict):
            continue
        for secao in view.get("sections") or []:
            if not isinstance(secao, dict):
                continue
            cartoes = secao.get("cards") or []
            filtrados = [
                c for c in cartoes
                if MAPA_PATH not in json.dumps(c)]
            if len(filtrados) != len(cartoes):
                tirou = True
                secao["cards"] = filtrados
    return nova, tirou



def montar_config(resumidas, areas_por_entidade=None,
                  cenas_criadas=None):
    """Config lovelace: saudacao, cenas tocaveis,
    comodos com cartoes reais. Sem dispositivo
    inventado: cartao so de entidade anunciada."""
    areas_por_entidade = areas_por_entidade or {}
    por_comodo = _por_comodo(
        resumidas, areas_por_entidade)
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
    nomes_camera_vistos = {}
    for comodo in _ordenar_comodos(por_comodo):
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
    config = {"title": TITULO, "views": [{
        "title": TITULO, "path": MARCADOR_VIEW,
        "icon": "mdi:home-heart", "type": "sections",
        "sections": secoes}]}
    # v7.23.0: mapa tocavel junto do painel novo.
    config["views"] += montar_views_mapa(por_comodo)
    _garantir_botao_mapa(config)
    return config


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
    # Remontar nao apaga o descanso/wallpanel que
    # ja estava configurado no painel dele.
    if isinstance(config_antes, dict) and \
            config_antes.get("wallpanel"):
        config["wallpanel"] = config_antes["wallpanel"]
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
        "Também deixei o mapa da casa tocável: "
        "botão 'Mapa da casa', um bloco grande por "
        "cômodo real e, dentro, aparelho tocável "
        "(toca liga/desliga, segura abre detalhes).")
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


# --------------------------------- v7.15.7: editar painel --
# Ordem do Senhor (17/12 18:30): editar o painel
# por voz/texto, sem toque e sem "sim" (conserto/
# edicao segura ele ja autorizou). + 18:31/18:32:
# camera escolhida em tela cheia no monitor do
# servidor (futura camera da entrada: ver quem ta
# la), "voltar" volta pro painel Casa do Duda.
# Rota local deterministica (casa_ha chama antes
# do cerebro); edicao fina sobre a config REAL
# relida, backup antes de cada salvamento, desfaz
# restaura o backup. So entidade real; tirar
# cartao nunca apaga aparelho/cena. Cameras lado
# a lado e painel sem secao Cenas preservados.
# Tela cheia: dashboard dedicado camera-cheia
# (painel Casa do Duda intacto) + launch_url do
# quiosque via rest_command do HA (o nucleo
# alcanca o 127.0.0.1:8080 do servidor; o
# terminal e container isolado, localhost dele
# nao e o do servidor). REST nunca exposto na
# rede, config/senha do quiosque nunca tocadas.
import copy as _copy

URL_PATH_CAMERA = "camera-cheia"
MARCADOR_CAMERA = "camera-cheia-ultron"
ARQUIVO_TELA = "casa_tela_estado.json"
ARQUIVO_BACKUP_CAMERA = "casa_camera_cheia_backup.json"
_PAINEL = r"(?:painel|paniel|pianel|painell|dashboard)"
_DOMINIOS_EDITAR = DOMINIOS_PAINEL + ("scene",)


def _norm_edicao(texto):
    t = _sem_acento(str(texto or "")).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi )?(?:(?:duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|ai|agora)$",
               "", t).strip()
    return t


def _limpar_alvo(alvo):
    alvo = re.sub(r"\s+", " ", str(alvo or "")).strip()
    alvo = re.sub(r"^(?:o|a|os|as|um|uma)\s+", "", alvo)
    alvo = re.sub(r"\s+(?:por favor|pfv)$", "", alvo)
    return alvo.strip()


def reconhecer_edicao(texto):
    """Comando de editar painel / camera na tela
    do servidor, ou None. Local, typos, sem
    roubar conversa: 'coloca meus olhos no
    painel' segue sendo ativar olhos (casa_ha),
    'cria o painel' segue remontando tudo."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm_edicao(bruto)
    if not t:
        return None
    # Negacao nunca edita.
    if re.search(r"\b(?:nao|nunca|nem)\b.*\b(?:"
                 r"coloca|adiciona|tira|remove|muda|"
                 r"desfaz)\b.*\b" + _PAINEL + r"\b", t):
        return {"tipo": "painel_casa",
                "acao": "negado"}
    # Mapa/planta tocavel da casa (v7.23.0). Nao
    # rouba mapa da familia/localizacao de pessoas.
    if "mapa da familia" not in t and re.search(
            r"\b(?:mapa|planta)\b", t) and re.search(
            r"\b(?:casa|painel|tocavel|comodos?|"
            r"aparelhos?)\b", t):
        if re.search(
                r"\b(?:nao|nunca|nem)\b.*\b(?:cria|"
                r"coloca|monta|atualiza|arruma|poe|"
                r"faz)\b.*\b(?:mapa|planta)\b", t):
            return {"tipo": "painel_casa",
                    "acao": "mapa_negado"}
        if re.search(
                r"\b(?:tira|tirar|remove|remover|"
                r"exclui|excluir|apaga|apagar)\b.*"
                r"\b(?:mapa|planta)\b", t):
            return {"tipo": "painel_casa",
                    "acao": "mapa_tirar"}
        if re.search(
                r"\b(?:cria|criar|coloca|colcar|"
                r"monta|montar|atualiza|atualizar|"
                r"arruma|arrumar|poe|faz|fazer|"
                r"deixa|quero)\b.*\b(?:mapa|planta)"
                r"\b", t) or re.fullmatch(
                r"(?:mapa|planta)(?: tocavel)?"
                r"(?: da casa)?", t):
            return {"tipo": "painel_casa",
                    "acao": "mapa_tocavel"}
    # Desfazer a ultima edicao do painel.
    if re.search(r"\b(?:desfaz|desfazer|desfaca|"
                 r"volta|voltar)\b.*\b(?:ultima|"
                 r"edicao|mudanca|alteracao)\b.*\b"
                 + _PAINEL + r"\b", t) or \
            re.search(r"\bvolta\b.*\b" + _PAINEL
                      + r"\b.*\bcomo (?:estava|era)\b",
                      t):
        return {"tipo": "painel_casa",
                "acao": "desfazer"}
    # Voltar pro painel (tela do servidor).
    # Frase principal do Senhor (17/12 18:32):
    # "voltar casa".
    if re.fullmatch(r"(?:volta|voltar) casa", t):
        return {"tipo": "painel_casa",
                "acao": "voltar_painel"}
    if re.fullmatch(r"(?:volta|voltar)(?: pro| pra|"
                    r" para o| para a)? (?:painel|"
                    r"tela da casa|casa do duda|"
                    r"home)", t) or \
            re.fullmatch(r"(?:volta|voltar) (?:pra|"
                         r"pro) tela", t):
        return {"tipo": "painel_casa",
                "acao": "voltar_painel"}
    # "voltar" pelado: so vale com camera em tela
    # cheia (quem executa confere o estado; sem
    # camera ativa, confessa e nao rouba o uso
    # generico da palavra em outro contexto).
    if t in ("voltar", "volta"):
        # So com camera em tela cheia; senao None
        # (papel de parede e conversa seguem donos
        # da palavra).
        try:
            if _ler_estado_tela(None).get(
                    "modo") != "camera":
                return None
        except Exception:
            return None
        return {"tipo": "painel_casa",
                "acao": "voltar_se_camera"}
    # Qual camera ta na tela?
    if re.search(r"\bqual camera\b.*\b(?:tela|"
                 r"monitor)\b", t) or \
            re.search(r"\bo que (?:ta|esta) na tela"
                      r"(?: do servidor)?\b", t):
        return {"tipo": "painel_casa",
                "acao": "qual_camera"}
    # Saudacao do painel (texto original, com
    # acento/caixa do Senhor).
    m_saud = re.search(
        r"(?i)\b(?:muda|troca|coloca|põe|poe|"
        r"escreve)\s+(?:a\s+)?sauda[cç][aã]o\s+"
        r"(?:do\s+)?painel\s+(?:pra|para|por)\s+"
        r"(.{1,80})$", bruto.strip(" .!?"))
    if m_saud:
        return {"tipo": "painel_casa",
                "acao": "saudacao",
                "texto": m_saud.group(1).strip()}
    # Listar o que tem no painel.
    if re.search(r"\b(?:o que|que|oq)\s+(?:tem|ta|"
                 r"esta)\b.*\b" + _PAINEL + r"\b", t) \
            or re.search(r"^(?:lista|listar|liste|"
                         r"mostra|mostrar|quais)\b.*\b"
                         + _PAINEL + r"\b", t) \
            or re.fullmatch(r"(?:lista|listar) (?:o )?"
                            + _PAINEL
                            + r"(?: da casa)?", t):
        return {"tipo": "painel_casa",
                "acao": "listar"}
    # Camera escolhida em tela cheia no monitor
    # do servidor: "coloca a camera da entrada
    # na tela". Generico: nome/area resolve na
    # execucao contra as cameras reais do HA.
    m_cam = re.match(
        r"^(?:coloca|coloque|colcar|poe|ponha|bota|"
        r"mostra|mostre|mostrar|abre|abra|abrir|"
        r"joga|passa)\s+"
        r"(?:a\s+|o\s+)?(.{2,60}?)\s+"
        r"(?:na|no|em)\s+(?:tela(?: cheia)?|"
        r"monitor|tela do servidor|"
        r"tela cheia do servidor)$", t)
    if m_cam:
        alvo_cam = _limpar_alvo(m_cam.group(1))
        if re.search(r"\b(?:camera|olhos|webcam)\b",
                     alvo_cam):
            return {"tipo": "painel_casa",
                    "acao": "camera_tela",
                    "alvo": alvo_cam}
    # Adicionar cartao: "coloca a tv do quarto no
    # painel". Olhos segue rota propria.
    m_add = re.match(
        r"^(?:coloca|colcar|adiciona|adicionar|"
        r"adisiona|poe|bota|inclui|incluir)\s+"
        r"(.{2,60}?)\s+(?:no|na|ao|a)\s+"
        + _PAINEL + r"(?: da casa)?$", t)
    if m_add:
        alvo = _limpar_alvo(m_add.group(1))
        if alvo and not re.search(
                r"\b(?:olhos|webcam do pc)\b", alvo):
            return {"tipo": "painel_casa",
                    "acao": "adicionar",
                    "alvo": alvo}
    # Remover cartao: "tira o tablet do painel".
    m_rem = re.match(
        r"^(?:tira|tirar|remove|remover|exclui|"
        r"excluir|retira|retirar)\s+"
        r"(.{2,60}?)\s+(?:do|da|de)\s+"
        + _PAINEL + r"(?: da casa)?$", t)
    if m_rem:
        alvo = _limpar_alvo(m_rem.group(1))
        if alvo:
            return {"tipo": "painel_casa",
                    "acao": "remover",
                    "alvo": alvo}
    return None


def _secoes(config):
    views = (config or {}).get("views") or []
    for view in views:
        if isinstance(view, dict) and \
                isinstance(view.get("sections"), list):
            return view["sections"]
    return []


def _cartoes(secao):
    return [c for c in (secao.get("cards") or [])
            if isinstance(c, dict)]


def _titulo_secao(secao):
    for cartao in _cartoes(secao):
        if cartao.get("type") == "heading":
            return str(cartao.get("heading") or "")
    return ""


def _iter_cartoes(config):
    """(secao, cartao, pilha_ou_None) de todo
    cartao com entidade, inclusive dentro de
    horizontal-stack (cameras lado a lado)."""
    for secao in _secoes(config):
        for cartao in _cartoes(secao):
            if cartao.get("type") == \
                    "horizontal-stack":
                for dentro in cartao.get("cards") or []:
                    if isinstance(dentro, dict):
                        yield secao, dentro, cartao
            else:
                yield secao, cartao, None


def _nome_cartao(cartao, por_id):
    nome = str(cartao.get("name") or "").strip()
    if nome:
        return nome
    ent = por_id.get(str(cartao.get("entity") or ""))
    if ent:
        return nome_painel(ent)
    return str(cartao.get("entity") or "")


def _texto_listar(config, resumidas):
    por_id = {e["entity_id"]: e
              for e in resumidas or []}
    partes = []
    total = 0
    for secao in _secoes(config):
        titulo = _titulo_secao(secao)
        nomes = []
        for _s, cartao, _p in _iter_cartoes(
                {"views": [{"sections": [secao]}]}):
            if cartao.get("entity"):
                nomes.append(
                    _nome_cartao(cartao, por_id))
        if nomes:
            total += len(nomes)
            partes.append("%s: %s" % (
                titulo or "Painel",
                ", ".join(nomes)))
    if not partes:
        return ("O painel Casa do Duda tá vazio, "
                "Senhor — nenhum cartão relido. Diz "
                "'cria o painel da casa' que eu monto "
                "com os aparelhos reais.")
    return ("No painel Casa do Duda, Senhor — "
            + "; ".join(partes)
            + " (%d cartões, relido agora)."
            % total)


_PARADAS = {"o", "a", "os", "as", "do", "da",
            "de", "no", "na", "meu", "minha",
            "um", "uma", "camera", "webcam"}


def _tokens(texto):
    return [p for p in _norm_edicao(texto).split()
            if p not in _PARADAS]


def _pontuar(alvo, nomes):
    alvo_norm = _norm_edicao(alvo)
    alvo_tokens = set(_tokens(alvo))
    melhor = 0
    for nome in nomes:
        nome_norm = _norm_edicao(nome)
        if not nome_norm:
            continue
        if nome_norm == alvo_norm:
            melhor = max(melhor, 100)
        elif alvo_norm and alvo_norm in nome_norm:
            melhor = max(melhor, 85)
        elif nome_norm in alvo_norm and \
                len(nome_norm) > 3:
            melhor = max(melhor, 80)
        nome_tokens = set(_tokens(nome))
        if alvo_tokens and nome_tokens:
            comuns = alvo_tokens & nome_tokens
            if comuns:
                nota = 50 + int(40 * len(comuns)
                                / max(len(alvo_tokens),
                                      len(nome_tokens)))
                melhor = max(melhor, nota)
    return melhor


def _resolver(alvo, candidatos):
    """candidatos: [(ent_ou_None, [nomes], ref)].
    Devolve (ref, []) | (None, [refs ambiguos])
    | (None, []). Nunca inventa: so candidato
    real passado por quem chama."""
    pontuados = []
    for ent, nomes, ref in candidatos:
        nota = _pontuar(alvo, nomes)
        if nota >= 60:
            pontuados.append((nota, ref))
    if not pontuados:
        return None, []
    pontuados.sort(key=lambda item: -item[0])
    topo = pontuados[0][0]
    empatados = [ref for nota, ref in pontuados
                 if nota >= topo - 4]
    # Mesmo aparelho repetido nao e ambiguidade.
    unicos = []
    for ref in empatados:
        chave = ref.get("entity_id") \
            if isinstance(ref, dict) else id(ref)
        if chave not in [u.get("entity_id")
                         if isinstance(u, dict)
                         else id(u) for u in unicos]:
            unicos.append(ref)
    if len(unicos) > 1:
        return None, unicos
    return unicos[0], []


def _candidatos_entidades(resumidas, dominios):
    saida = []
    for ent in resumidas or []:
        if ent.get("dominio") not in dominios:
            continue
        nomes = [nome_painel(ent), ent.get("nome"),
                 str(ent.get("entity_id") or "")
                 .replace("_", " ").replace(".", " "),
                 ent.get("area")]
        saida.append((ent, nomes, ent))
    return saida


def _ler_config(cliente, transporte_ws,
                url_path=URL_PATH):
    """(config|None, codigo, erro) relendo o
    dashboard de verdade."""
    try:
        res = _ws(cliente, [{
            "id": 30, "type": "lovelace/config",
            "url_path": url_path}], transporte_ws)
    except Exception as exc:
        return None, "sem_resposta", type(exc).__name__
    codigo, erro = _erro_ws(res.get(30))
    if codigo:
        return None, codigo, erro
    config = res[30].get("result")
    return (config if isinstance(config, dict)
            else None), "", ""


def _salvar_config(cliente, config, transporte_ws,
                   url_path=URL_PATH):
    """(ok, texto_erro) salvando e relendo."""
    try:
        res = _ws(cliente, [{
            "id": 31, "type": "lovelace/config/save",
            "url_path": url_path, "config": config}],
            transporte_ws)
    except Exception as exc:
        return False, type(exc).__name__
    codigo, erro = _erro_ws(res.get(31))
    if codigo:
        if _eh_permissao(codigo, erro):
            return False, "permissao"
        return False, (erro or codigo)[:140]
    return True, ""


def _backup_antes(config, pasta, motivo):
    return _gravar(ARQUIVO_BACKUP, {
        "quando": time.time(),
        "dashboard_antes": config,
        "motivo": motivo,
    }, pasta)


def _ler_backup(pasta):
    try:
        with open(_caminho(ARQUIVO_BACKUP, pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) \
            else {}
    except Exception:
        return {}


def _cliente_pronto(cfg, pasta, transporte):
    """(cliente, texto_erro) com as mesmas travas
    do criar_painel: token do cofre, so rede de
    casa, HA respondendo."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return None, cliente.erro_url
    if not cliente.token:
        return None, (
            "Sem token do assistente da casa, Senhor "
            "— não consigo editar o painel. Cola o "
            "token aqui na Conversa do PC (guardo "
            "mascarado) que eu edito.")
    if not _casa._host_local(cliente.host):
        return None, (
            "O endereço guardado não é da rede de "
            "casa, Senhor — não mando token nem "
            "config pra fora. Confere na aba Casa.")
    ok, estados = cliente.estados()
    if not ok:
        return None, (
            "O assistente da casa não respondeu, "
            "Senhor — painel não mexi. (%s)"
            % str(estados)[:140])
    resumidas = _casa.resumir_entidades(
        estados, _casa.carregar_entidades_locais(pasta))
    return (cliente, resumidas), ""


def _secao_para(config, titulo):
    """Secao existente pelo titulo (Sala casa com
    Sala de estar) ou nova no fim, com heading."""
    alvo = _norm_edicao(titulo)
    for secao in _secoes(config):
        atual = _norm_edicao(_titulo_secao(secao))
        if atual == alvo or \
                (alvo == "sala"
                 and atual == "sala de estar"):
            return secao, _titulo_secao(secao)
    nova = {"type": "grid", "cards": [
        {"type": "heading", "heading": titulo}]}
    secoes = _secoes(config)
    secoes.append(nova)
    return nova, titulo


def _cartao_de(ent):
    if ent.get("dominio") == "camera":
        return {"type": "picture-entity",
                "entity": ent["entity_id"],
                "name": nome_painel(ent),
                "camera_view": "live",
                "show_name": True,
                "show_state": False,
                "aspect_ratio": "16:9"}
    return {"type": "tile",
            "entity": ent["entity_id"],
            "name": nome_painel(ent)}


def _inserir_cartao(config, ent):
    """Insere na secao do comodo; camera entra na
    Seguranca lado a lado (par no horizontal-
    stack, como o Senhor pediu). Devolve titulo."""
    titulo = _comodo_de(ent)
    secao, titulo = _secao_para(config, titulo)
    cartao = _cartao_de(ent)
    if ent.get("dominio") != "camera":
        secao.setdefault("cards", []).append(cartao)
        return titulo
    for existente in _cartoes(secao):
        if existente.get("type") == \
                "horizontal-stack":
            dentro = existente.setdefault("cards", [])
            if len(dentro) < 2:
                dentro.append(cartao)
                return titulo
    for existente in _cartoes(secao):
        if existente.get("type") == \
                "picture-entity":
            indice = secao["cards"].index(existente)
            secao["cards"][indice] = {
                "type": "horizontal-stack",
                "cards": [existente, cartao]}
            return titulo
    secao.setdefault("cards", []).append(cartao)
    return titulo


def _remover_cartao(config, entity_id):
    """Remove so o cartao (pilha de cameras
    desmonta pra cartao unico; secao vazia sai).
    Aparelho/cena no HA intocados. True se tirou."""
    tirou = False
    for secao in list(_secoes(config)):
        cartoes = secao.get("cards") or []
        novos = []
        for cartao in cartoes:
            if not isinstance(cartao, dict):
                novos.append(cartao)
                continue
            if cartao.get("type") == \
                    "horizontal-stack":
                dentro = [c for c in
                          cartao.get("cards") or []
                          if not (isinstance(c, dict)
                                  and c.get("entity")
                                  == entity_id)]
                if len(dentro) != len(
                        cartao.get("cards") or []):
                    tirou = True
                if len(dentro) >= 2:
                    cartao = dict(cartao, cards=dentro)
                    novos.append(cartao)
                elif len(dentro) == 1:
                    novos.append(dentro[0])
                continue
            if cartao.get("entity") == entity_id:
                tirou = True
                continue
            novos.append(cartao)
        secao["cards"] = novos
    secoes = _secoes(config)
    for secao in list(secoes):
        restantes = [c for c in _cartoes(secao)
                     if c.get("type") != "heading"]
        if not restantes and _titulo_secao(secao):
            secoes.remove(secao)
    return tirou


def _salvar_e_conferir(cliente, config, antes,
                       pasta, transporte_ws,
                       motivo, conferir):
    """Backup ANTES, salva, rele e confere com a
    funcao conferir(config_relida)->bool.
    (ok, texto_erro)."""
    _backup_antes(_copy.deepcopy(antes), pasta,
                  motivo)
    ok, erro = _salvar_config(cliente, config,
                              transporte_ws)
    if not ok:
        if erro == "permissao":
            return False, (
                "Não editei o painel, Senhor: "
                + _TEXTO_PERMISSAO)
        return False, (
            "O assistente da casa recusou salvar a "
            "edição, Senhor (%s) — painel como "
            "estava, backup guardado." % erro)
    relida, codigo, _e = _ler_config(
        cliente, transporte_ws)
    if codigo or relida is None or \
            not conferir(relida):
        return False, (
            "Salvei, mas relendo o painel a edição "
            "não conferiu, Senhor — não digo que "
            "ficou. Diz 'desfaz a última mudança "
            "do painel' que eu volto o backup.")
    return True, ""


def editar_painel(pedido, cfg=None, pasta=None,
                  transporte=None,
                  transporte_ws=None,
                  executor_ssh=None):
    """Executa listar/adicionar/remover/saudacao/
    desfazer/camera_tela/voltar/qual_camera.
    (ok, texto_curto). Sem 'sim': edicao segura
    autorizada; backup antes; confere relendo."""
    acao = (pedido or {}).get("acao") or ""
    if acao == "negado":
        return True, ("Não mexi no painel, Senhor "
                      "— como o senhor mandou.")
    if acao == "qual_camera":
        estado = _ler_estado_tela(pasta)
        if estado.get("modo") == "camera":
            return True, (
                "Tá %s em tela cheia no monitor do "
                "servidor, Senhor. Diz 'voltar casa' "
                "que eu volto pro painel."
                % estado.get("camera_nome",
                             "uma câmera"))
        return True, (
            "O monitor do servidor tá no painel "
            "Casa do Duda, Senhor, sem câmera em "
            "tela cheia.")
    if acao == "voltar_se_camera":
        estado = _ler_estado_tela(pasta)
        if estado.get("modo") != "camera":
            return False, (
                "Voltar pra onde, Senhor? O monitor "
                "já tá no painel Casa do Duda. Pra "
                "câmera em tela cheia diz 'coloca a "
                "câmera da casa na tela'.")
        acao = "voltar_painel"
    if acao == "assistente_pt_negado":
        return True, ("Não mexi no assistente da "
                      "casa, Senhor — como o senhor "
                      "mandou.")
    if acao == "tela_timeout_negado":
        return True, ("Não mexi no tempo da tela, "
                      "Senhor — como o senhor "
                      "mandou.")
    if acao == "mapa_negado":
        return True, ("Não mexi no mapa da casa, "
                      "Senhor — como o senhor mandou.")
    if acao == "descanso_negado":
        return True, ("Não mexi no descanso de "
                      "tela, Senhor — como o "
                      "senhor mandou.")
    pronto, erro = _cliente_pronto(
        cfg, pasta, transporte)
    if erro:
        return False, erro
    cliente, resumidas = pronto
    if acao == "app_tela_negado":
        return True, ("Não reiniciei o aplicativo "
                      "da tela, Senhor — como o "
                      "senhor mandou.")
    if acao in ("app_tela_reiniciar",
                "app_tela_consulta"):
        return reiniciar_app_tela(
            cliente, pedido, pasta=pasta,
            transporte_ws=transporte_ws,
            dormir=pedido.get("dormir"))
    if acao == "assistente_pt":
        return configurar_assistente_pt(
            cliente, pasta=pasta,
            transporte_ws=transporte_ws)
    if acao in ("tela_timeout",
                "tela_timeout_consulta"):
        return configurar_tela_timeout(
            cliente, pedido, pasta=pasta,
            transporte_ws=transporte_ws,
            executor_ssh=executor_ssh)
    if acao in ("descanso_relogio",
                "descanso_tirar",
                "descanso_tirar_previsao",
                "descanso_fundo",
                "descanso_yasmin",
                "descanso_clima",
                "descanso_consulta"):
        return configurar_descanso(
            cliente, pedido, resumidas=resumidas,
            pasta=pasta,
            transporte_ws=transporte_ws,
            executor_ssh=executor_ssh,
            baixador=pedido.get("baixador"),
            instalador_js=pedido.get(
                "instalador_js"),
            instalador_fundo=pedido.get(
                "instalador_fundo"))
    if acao in ("camera_tela", "voltar_painel"):
        return _camera_na_tela(
            acao, pedido, cliente, resumidas,
            pasta, transporte_ws, executor_ssh)
    config, codigo, erro_cfg = _ler_config(
        cliente, transporte_ws)
    if codigo or config is None:
        return False, (
            "Não consegui reler o painel Casa do "
            "Duda, Senhor (%s) — nada editei. Se "
            "ele ainda não existe, diz 'cria o "
            "painel da casa'."
            % (erro_cfg or codigo)[:100])
    if acao == "listar":
        return True, _texto_listar(config, resumidas)
    antes = _copy.deepcopy(config)
    if acao in ("mapa_tocavel", "mapa_tirar"):
        if acao == "mapa_tocavel":
            if not entidades_painel(resumidas):
                return False, (
                    "Sem aparelho real anunciado na "
                    "casa, Senhor — mapa vazio eu não "
                    "invento. Quando tiver TV/luz/"
                    "câmera no assistente, pede de novo.")
            config, comodos = aplicar_mapa_tocavel(
                config, resumidas)

            def _confere_mapa(relida):
                paths = [str(v.get("path") or "")
                         for v in relida.get("views")
                         or [] if isinstance(v, dict)]
                return (
                    MAPA_PATH in paths
                    and all(_path_comodo_mapa(c)
                            in paths for c in comodos)
                    and MAPA_PATH in json.dumps(relida))
            ok, erro_s = _salvar_e_conferir(
                cliente, config, antes, pasta,
                transporte_ws,
                "mapa tocavel da casa", _confere_mapa)
            if not ok:
                return False, erro_s
            return True, (
                "Mapa da casa tocável pronto no "
                "painel, Senhor — conferido relendo: "
                "toca em 'Mapa da casa', depois num "
                "cômodo (%s); dentro, tocar no "
                "aparelho liga/desliga e segurar abre "
                "detalhes. Sem planta inventada: só "
                "cômodo e aparelho reais. Desfazer: "
                "'desfaz a última mudança do painel'."
                % ", ".join(comodos))
        config, tirou = remover_mapa_tocavel(config)
        if not tirou:
            return True, (
                "Não tinha mapa tocável no painel, "
                "Senhor — nada tirei.")
        ok, erro_s = _salvar_e_conferir(
            cliente, config, antes, pasta,
            transporte_ws, "tirar mapa tocavel",
            lambda relida: not any(
                _eh_view_mapa(v)
                for v in relida.get("views") or []
                if isinstance(v, dict)))
        if not ok:
            return False, erro_s
        return True, (
            "Tirei o mapa tocável do painel, "
            "Senhor — aparelho e cena nenhum foi "
            "apagado, conferido relendo.")
    if acao == "desfazer":
        backup = _ler_backup(pasta)
        anterior = backup.get("dashboard_antes")
        if not isinstance(anterior, dict) or \
                not anterior:
            return False, (
                "Não tenho edição anterior guardada "
                "pra desfazer, Senhor — painel como "
                "tá.")
        ok, erro_s = _salvar_e_conferir(
            cliente, _copy.deepcopy(anterior), antes,
            pasta, transporte_ws,
            "desfazer edicao do painel",
            lambda relida: _entidades_na_config(
                relida) == _entidades_na_config(
                    anterior))
        if not ok:
            return False, erro_s
        return True, (
            "Desfiz a última mudança do painel, "
            "Senhor — voltei o backup e conferi "
            "relendo.")
    if acao == "saudacao":
        texto = re.sub(r"[{}<>#*_`\[\]]", "",
                       str(pedido.get("texto")
                           or ""))
        texto = re.sub(r"\s+", " ", texto).strip()[:80]
        if not texto:
            return False, (
                "Saudação vazia eu não ponho, Senhor "
                "— diz 'muda a saudação do painel "
                "pra ...' com o texto.")
        achou = False
        for secao in _secoes(config):
            for cartao in _cartoes(secao):
                if cartao.get("type") == "markdown":
                    linhas = str(
                        cartao.get("content")
                        or "").splitlines()
                    resto = linhas[1:] if len(
                        linhas) > 1 else [
                        "Casa do Duda — painel "
                        "montado pelo Ultron, só com "
                        "o que existe de verdade."]
                    cartao["content"] = (
                        "## " + texto + "\n"
                        + "\n".join(resto))
                    achou = True
                    break
            if achou:
                break
        if not achou:
            return False, (
                "Não achei o cartão de saudação no "
                "painel relido, Senhor — nada mudei.")
        ok, erro_s = _salvar_e_conferir(
            cliente, config, antes,
            pasta, transporte_ws,
            "saudacao do painel",
            lambda relida: texto in json.dumps(
                relida, ensure_ascii=False))
        if not ok:
            return False, erro_s
        return True, (
            "Saudação do painel agora é '%s', "
            "Senhor — conferido relendo."
            % texto)
    alvo = str(pedido.get("alvo") or "")
    if acao == "adicionar":
        ent, ambiguos = _resolver(
            alvo, _candidatos_entidades(
                resumidas, _DOMINIOS_EDITAR))
        if ambiguos:
            return False, (
                "Achei mais de um parecido, Senhor: "
                "%s. Qual deles? Diz o nome inteiro "
                "que eu coloco no painel."
                % ", ".join(nome_painel(e)
                            for e in ambiguos[:4]))
        if ent is None:
            return False, (
                "Não achei '%s' entre os aparelhos "
                "reais da casa, Senhor — não "
                "inventei cartão. Diz 'o que tem "
                "no painel?' ou o nome como tá no "
                "assistente da casa." % alvo)
        if ent["entity_id"] in _entidades_na_config(
                config):
            secao_atual = ""
            for secao, cartao, _p in \
                    _iter_cartoes(config):
                if cartao.get("entity") == \
                        ent["entity_id"]:
                    secao_atual = _titulo_secao(secao)
                    break
            return True, (
                "%s já tá no painel, Senhor%s — "
                "não dupliquei."
                % (nome_painel(ent),
                   (", na seção " + secao_atual)
                   if secao_atual else ""))
        titulo = _inserir_cartao(config, ent)
        eid = ent["entity_id"]
        ok, erro_s = _salvar_e_conferir(
            cliente, config, antes,
            pasta, transporte_ws,
            "adicionar %s ao painel" % eid,
            lambda relida: eid in
            _entidades_na_config(relida))
        if not ok:
            return False, erro_s
        return True, (
            "Coloquei %s no painel, na seção %s, "
            "Senhor — conferido relendo. Pra "
            "voltar, 'desfaz a última mudança do "
            "painel'." % (nome_painel(ent), titulo))
    if acao == "remover":
        por_id = {e["entity_id"]: e
                  for e in resumidas}
        candidatos = []
        vistos = set()
        for _secao, cartao, _p in \
                _iter_cartoes(config):
            eid = str(cartao.get("entity") or "")
            if not eid or eid in vistos:
                continue
            vistos.add(eid)
            ent = por_id.get(eid) or {
                "entity_id": eid,
                "dominio": eid.split(".", 1)[0],
                "nome": _nome_cartao(cartao, por_id)}
            candidatos.append((ent, [
                _nome_cartao(cartao, por_id),
                nome_painel(ent), ent.get("nome"),
                eid.replace("_", " ")
                   .replace(".", " ")], ent))
        ent, ambiguos = _resolver(alvo, candidatos)
        if ambiguos:
            return False, (
                "Tem mais de um cartão parecido, "
                "Senhor: %s. Qual tiro? Diz o nome "
                "inteiro."
                % ", ".join(nome_painel(e)
                            for e in ambiguos[:4]))
        if ent is None:
            return False, (
                "Não achei cartão de '%s' no painel, "
                "Senhor — nada tirei. Diz 'o que "
                "tem no painel?' que eu listo."
                % alvo)
        eid = ent["entity_id"]
        if not _remover_cartao(config, eid):
            return False, (
                "Não achei cartão de '%s' no painel, "
                "Senhor — nada tirei."
                % nome_painel(ent))
        ok, erro_s = _salvar_e_conferir(
            cliente, config, antes,
            pasta, transporte_ws,
            "remover %s do painel" % eid,
            lambda relida: eid not in
            _entidades_na_config(relida))
        if not ok:
            return False, erro_s
        return True, (
            "Tirei o cartão de %s do painel, "
            "Senhor — o aparelho continua na casa, "
            "só saiu o cartão. Conferido relendo."
            % nome_painel(ent))
    return False, ("Esse pedido de painel não "
                   "conheço, Senhor.")


# ---------------- v7.15.7: camera em tela cheia --
def _ler_estado_tela(pasta):
    try:
        with open(_caminho(ARQUIVO_TELA, pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) \
            else {}
    except Exception:
        return {}


def _gravar_estado_tela(pasta, modo, ent=None):
    dados = {"quando": time.time(), "modo": modo}
    if ent:
        dados["camera_nome"] = nome_painel(ent)
        dados["entity_id"] = ent.get("entity_id")
    return _gravar(ARQUIVO_TELA, dados, pasta)


def _url_casa(cliente, caminho):
    porta = int(cliente.porta_atual or 80)
    sufixo = "" if porta in (80, 443) \
        else ":%d" % porta
    return "%s://%s%s/%s" % (
        cliente.esquema or "http", cliente.host,
        sufixo, caminho)


def _resolver_camera(alvo, resumidas):
    """(ent, ambiguos, apelido_quarto). Generico:
    qualquer camera real do HA por nome/area
    (entrada futura inclusive). Apelidos de hoje:
    olhos/camera do Ultron e camera do quarto
    (PC no quarto) -> Olhos do Ultron, confessado
    na resposta; camera da casa -> webcam do
    servidor. Entidade real com nome exato vence
    apelido."""
    cameras = [e for e in resumidas or []
               if e.get("dominio") == "camera"]
    if not cameras:
        return None, [], False
    ent, ambiguos = _resolver(
        alvo, _candidatos_entidades(
            cameras, ("camera",)))
    # Nome exato de entidade real vence apelido.
    alvo_norm = _norm_edicao(alvo)
    for cam in cameras:
        if _norm_edicao(nome_painel(cam)) == \
                alvo_norm or _norm_edicao(
                    cam.get("nome")) == alvo_norm:
            return cam, [], False
    olhos = next((c for c in cameras
                  if nome_painel(c)
                  == "Olhos do Ultron"), None)
    if re.search(r"\b(?:olhos|ultron)\b", alvo_norm):
        return olhos, [], False
    if re.search(r"\bquarto\b", alvo_norm) \
            and ent is None:
        return olhos, [], True
    if ent is not None or ambiguos:
        return ent, ambiguos, False
    if re.search(r"\bcasa\b", alvo_norm):
        da_casa = next(
            (c for c in cameras
             if nome_painel(c) == "Câmera da casa"),
            None)
        return da_casa, [], False
    return None, [], False


def _garantir_dashboard_camera(cliente, ent, pasta,
                               transporte_ws):
    """Dashboard camera-cheia com 1 cartao em
    tela cheia; painel Casa do Duda intocado.
    (ok, texto_erro)"""
    try:
        res = _ws(cliente, [{
            "id": 32,
            "type": "lovelace/dashboards/list"}],
            transporte_ws)
    except Exception as exc:
        return False, type(exc).__name__
    codigo, erro = _erro_ws(res.get(32))
    if codigo:
        if _eh_permissao(codigo, erro):
            return False, "permissao"
        return False, (erro or codigo)[:120]
    existe = any(
        isinstance(d, dict)
        and d.get("url_path") == URL_PATH_CAMERA
        for d in (res[32].get("result") or []))
    if existe:
        atual, cod_atual, _e = _ler_config(
            cliente, transporte_ws,
            url_path=URL_PATH_CAMERA)
        if not cod_atual and atual:
            _gravar(ARQUIVO_BACKUP_CAMERA, {
                "quando": time.time(),
                "dashboard_antes": atual}, pasta)
            views = atual.get("views") or []
            minha = any(
                isinstance(v, dict)
                and v.get("path") == MARCADOR_CAMERA
                for v in views)
            if not minha:
                return False, (
                    "ja existe um painel '%s' que nao "
                    "fui eu que montei" % URL_PATH_CAMERA)
    config = {
        "title": "Câmera",
        "views": [{
            "title": "Câmera",
            "path": MARCADOR_CAMERA,
            "icon": "mdi:cctv",
            "type": "panel",
            "cards": [_cartao_de(ent)],
        }],
    }
    pedidos = []
    if not existe:
        pedidos.append({
            "id": 33,
            "type": "lovelace/dashboards/create",
            "url_path": URL_PATH_CAMERA,
            "title": "Câmera",
            "icon": "mdi:cctv",
            "show_in_sidebar": False,
            "require_admin": False})
    pedidos.append({
        "id": 34, "type": "lovelace/config/save",
        "url_path": URL_PATH_CAMERA,
        "config": config})
    try:
        res_save = _ws(cliente, pedidos,
                       transporte_ws)
    except Exception as exc:
        return False, type(exc).__name__
    for pedido in pedidos:
        codigo, erro = _erro_ws(
            res_save.get(pedido["id"]))
        if codigo:
            if _eh_permissao(codigo, erro):
                return False, "permissao"
            return False, (erro or codigo)[:120]
    relida, cod_relida, _e = _ler_config(
        cliente, transporte_ws,
        url_path=URL_PATH_CAMERA)
    if cod_relida or not relida or \
            ent["entity_id"] not in \
            _entidades_na_config(relida):
        return False, "releitura nao conferiu"
    return True, ""


def _chamar_quiosque(cliente, pasta, servico,
                     dados, script, executor_ssh=None):
    """Chama um rest_command do quiosque via HA
    (nucleo alcanca o REST local 127.0.0.1:8080
    do servidor; nada exposto na rede). Primeira
    vez: instala o rest_command pelo catalogo
    fechado do terminal (backup + ha core check
    la dentro), recarrega e tenta.
    (ok, texto_erro)"""
    import casa_ha as _casa
    nome = "rest_command." + servico
    servicos = _casa.servicos_anunciados(cliente)
    if servicos is None or nome in servicos:
        ok, _erro = cliente.servico(
            "rest_command", servico, dados)
        if ok:
            return True, ""
        if servicos is not None and \
                nome in servicos:
            return False, (
                "o assistente da casa chamou o "
                "quiosque e ele nao respondeu "
                "(app do quiosque parado?)")
    # Instala o rest_command uma vez, pelo
    # terminal fechado. A ordem do Senhor autoriza
    # esse passo seguro.
    try:
        import terminal_casa as _term
        texto = _term.executar_escrita(
            script, cliente.host,
            confirmado=True, pasta=pasta,
            executor=executor_ssh)
    except Exception as exc:
        return False, (
            "nao entrei no terminal da casa pra "
            "ligar o quiosque (%s)"
            % type(exc).__name__)
    if "rest-command-existe" in texto:
        return False, (
            "ja existe um rest_command no "
            "configuration.yaml da casa e eu nao "
            "sobrescrevo arquivo seu; falta juntar "
            "o bloco %s nele "
            "(a Muse te guia foto por foto)"
            % servico)
    if "Feito pelo terminal" not in texto:
        return False, (
            "o terminal da casa recusou ligar o "
            "quiosque: %s"
            % (texto.splitlines()
               or ["sem resposta"])[0][:140])
    cliente.servico("rest_command", "reload", {})
    servicos = _casa.servicos_anunciados(cliente)
    if servicos is not None and nome not in servicos:
        return False, (
            "liguei o comando do quiosque na casa, "
            "mas ele so entra depois de um "
            "'reinicio rapido' do assistente da "
            "casa (uma vez so); painel mantido na "
            "tela")
    ok, _erro = cliente.servico(
        "rest_command", servico, dados)
    if ok:
        return True, ""
    return False, (
        "o quiosque nao respondeu ao comando "
        "(app parado?)")


def _lancar_url_quiosque(cliente, pasta, url,
                         executor_ssh=None):
    """Manda o navegador do quiosque pra URL."""
    return _chamar_quiosque(
        cliente, pasta, "ultron_quiosque_url",
        {"url": url}, "quiosque_rest_command",
        executor_ssh)


def _camera_na_tela(acao, pedido, cliente,
                    resumidas, pasta,
                    transporte_ws, executor_ssh):
    if acao == "voltar_painel":
        ok, erro = _lancar_url_quiosque(
            cliente, pasta,
            _url_casa(cliente, URL_PATH),
            executor_ssh)
        if not ok:
            return False, (
                "Não consegui voltar pro painel, "
                "Senhor: %s." % erro)
        _gravar_estado_tela(pasta, "painel")
        return True, (
            "Voltei pro painel Casa do Duda no "
            "monitor do servidor, Senhor.")
    alvo = str(pedido.get("alvo") or "")
    cameras = [e for e in resumidas
               if e.get("dominio") == "camera"]
    ent, ambiguos, apelido_quarto = \
        _resolver_camera(alvo, resumidas)
    if ambiguos:
        return False, (
            "Achei mais de uma câmera parecida, "
            "Senhor: %s. Qual ponho na tela? Diz "
            "o nome inteiro."
            % ", ".join(nome_painel(e)
                        for e in ambiguos[:4]))
    if ent is None:
        nomes = ", ".join(
            nome_painel(e) for e in cameras) \
            or "nenhuma câmera anunciada"
        return False, (
            "Não achei câmera '%s' na casa, "
            "Senhor — não inventei. As que "
            "existem: %s. Quando a da entrada "
            "existir no assistente da casa, "
            "'coloca a câmera da entrada na "
            "tela' funciona direto."
            % (alvo, nomes))
    if ent.get("estado") in ("unavailable",
                             "unknown", ""):
        return False, (
            "%s tá indisponível agora, Senhor — "
            "deixei o painel na tela. Confere a "
            "câmera e pede de novo."
            % nome_painel(ent))
    ok, erro = _garantir_dashboard_camera(
        cliente, ent, pasta, transporte_ws)
    if not ok:
        if erro == "permissao":
            return False, (
                "Não montei a tela da câmera, "
                "Senhor: " + _TEXTO_PERMISSAO)
        return False, (
            "Não montei a tela da câmera, Senhor "
            "(%s) — painel mantido." % erro)
    ok, erro = _lancar_url_quiosque(
        cliente, pasta,
        _url_casa(cliente, URL_PATH_CAMERA),
        executor_ssh)
    if not ok:
        return False, (
            "Montei a tela de %s, Senhor, mas não "
            "troquei o monitor: %s."
            % (nome_painel(ent), erro))
    _gravar_estado_tela(pasta, "camera", ent)
    if apelido_quarto:
        return True, (
            "Pus os Olhos do Ultron em tela cheia "
            "no monitor, Senhor — a câmera do "
            "quarto é a do PC. Diz 'voltar casa' "
            "que eu volto pro painel.")
    return True, (
        "Pus %s em tela cheia no monitor do "
        "servidor, Senhor. Diz 'voltar casa' que "
        "eu volto pro painel." % nome_painel(ent))


# ---------------- v7.15.8: Assist em portugues --
# Ordem do Senhor (17/12 19:14): "Manda o ultron
# configurar isso" — o Assist do HA tava em ingles
# no monitor do servidor ("Sorry, I couldn't
# understand" pro "desliga a tv do quarto").
# Comando local: lista os pipelines pela websocket,
# atualiza o preferido pra pt-BR no lugar (todos os
# campos, sem apagar nada); se a atualizacao for
# recusada, cria "Casa em portugues" clonando os
# motores do preferido e marca preferido. Confere
# relendo: preferido tem que estar pt-BR. Nunca
# apaga pipeline, nunca toca senha de usuario.
_CAMPOS_PIPELINE = (
    "name", "language", "conversation_engine",
    "conversation_language", "prefer_local_intents",
    "stt_engine", "stt_language", "tts_engine",
    "tts_language", "tts_voice", "wake_word_entity",
    "wake_word_id")


def reconhecer_assistente_pt(texto):
    """'configura o assistente da casa em
    portugues' e variantes, ou None. Local,
    typos, sem roubar conversa ('o assistente da
    casa ta em ingles?' e pergunta, nao ordem)."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm_edicao(bruto)
    if not t:
        return None
    if re.search(r"\b(?:nao|nunca|nem)\b.*\b(?:"
                 r"configura|muda|troca|arruma|deixa|"
                 r"poe|coloca)\b.*\b(?:assistente|"
                 r"assist)\b", t):
        return {"tipo": "painel_casa",
                "acao": "assistente_pt_negado"}
    alvo = (r"(?:assistente(?: de voz)? da casa|"
            r"assistente da casa|assist da casa|"
            r"assistente|assist)")
    if re.search(
            r"\b(?:configura|configurar|configue|"
            r"arruma|arrumar|ajeita|ajeitar|corrige|"
            r"corrigir|conserta|deixa|deixar|muda|"
            r"mudar|troca|trocar|poe|coloca|passa)\b"
            r".*\b" + alvo + r"\b.*\b(?:portugues|"
            r"pt br|brasileiro)\b", t) or re.search(
            r"\b(?:idioma|lingua)\b.*\b" + alvo +
            r"\b.*\b(?:portugues|pt br|brasileiro)\b",
            t) or re.search(
            # "arruma o idioma do assistente da
            # casa" (sem dizer portugues: o idioma
            # dele e portugues, sempre)
            r"\b(?:arruma|arrumar|ajeita|configura|"
            r"configurar|corrige|conserta|muda|"
            r"troca)\b.*\b(?:idioma|lingua)\b.*\b"
            + alvo + r"\b", t) or re.search(
            r"\b" + alvo + r"\b.*\b(?:em|pra|para|"
            r"pro)\s+(?:portugues|pt br)\b", t):
        return {"tipo": "painel_casa",
                "acao": "assistente_pt"}
    return None


def _diario_assistente(pasta, resultado):
    """Entrada no Diario (mesmo formato do
    modo_vivo), melhor esforco, sem segredo."""
    try:
        import datetime as _dt
        caminho = _caminho("diario_ultron.json",
                           pasta)
        try:
            with open(caminho, encoding="utf-8") as f:
                diario = json.load(f)
            if not isinstance(diario, list):
                diario = []
        except Exception:
            diario = []
        novo_id = max([int(e.get("id") or 0)
                       for e in diario
                       if isinstance(e, dict)],
                      default=0) + 1
        diario.append({
            "id": novo_id,
            "quando": _dt.datetime.now(
            ).isoformat(timespec="seconds"),
            "acao": "assistente_casa_portugues",
            "titulo": "Assistente da casa em "
                      "português (pt-BR)",
            "motivo": "Ordem do Senhor: Assist "
                      "estava em inglês no monitor "
                      "do servidor",
            "resultado": str(resultado)[:500],
            "detalhes": "", "origem": "regra",
            "desfazer": None, "desfeito": False,
            "importante": False, "bytes": 0})
        _gravar("diario_ultron.json",
                diario[-2000:], pasta)
    except Exception:
        pass


def _listar_pipelines(cliente, transporte_ws,
                      id_pedido=31):
    """(pipelines, preferred_id, codigo, erro)."""
    res = _ws(cliente, [{
        "id": id_pedido,
        "type": "assist_pipeline/pipeline/list"}],
        transporte_ws)
    codigo, erro = _erro_ws(res.get(id_pedido))
    if codigo:
        return None, "", codigo, erro
    dados = res[id_pedido].get("result") or {}
    pipelines = dados.get("pipelines") or []
    return (pipelines,
            str(dados.get("preferred_pipeline")
                or ""), "", "")


def _eh_pt(pipeline):
    lingua = str((pipeline or {}).get("language")
                 or "").lower()
    conversa = str((pipeline or {}).get(
        "conversation_language") or "").lower()
    return lingua.startswith("pt") and (
        not conversa or conversa.startswith("pt"))


def _campos_pt(base, nome=None):
    """Todos os campos do pipeline base com idioma
    pt-BR (update parcial derruba configuracao,
    entao vai o pacote inteiro). Motores de fala
    clonados; idioma de fala so muda junto se ja
    acompanhava o idioma antigo."""
    campos = {}
    for chave in _CAMPOS_PIPELINE:
        campos[chave] = (base or {}).get(chave)
    if nome:
        campos["name"] = nome
    campos["language"] = "pt-BR"
    campos["conversation_language"] = "pt-BR"
    if not campos.get("conversation_engine"):
        campos["conversation_engine"] = \
            "conversation.home_assistant"
    if campos.get("prefer_local_intents") is None:
        campos["prefer_local_intents"] = False
    antiga = str((base or {}).get("language")
                 or "").lower()
    for chave in ("stt_language", "tts_language"):
        atual = str(campos.get(chave) or "").lower()
        if atual and antiga and \
                atual.startswith(antiga[:2]):
            campos[chave] = "pt-BR"
    return campos


def configurar_assistente_pt(cliente, pasta=None,
                             transporte_ws=None):
    """Deixa o Assist preferido em pt-BR e confere
    relendo. (ok, texto_curto). Sem 'sim': config
    segura e reversivel, nada apagado."""
    pipelines, preferido_id, codigo, erro = \
        _listar_pipelines(cliente, transporte_ws)
    if pipelines is None:
        if _eh_permissao(codigo, erro):
            return False, (
                "Não configurei o assistente da "
                "casa, Senhor: " + _TEXTO_PERMISSAO)
        return False, (
            "Não consegui listar os assistentes "
            "da casa, Senhor (%s) — nada mudei."
            % (erro or codigo)[:100])
    if not pipelines:
        return False, (
            "A casa não anunciou nenhum assistente, "
            "Senhor — nada mudei. Confere em "
            "Configurações → Assistentes de voz.")
    preferido = None
    for pipe in pipelines:
        if str(pipe.get("id") or "") == preferido_id:
            preferido = pipe
            break
    if preferido is None:
        preferido = pipelines[0]
        preferido_id = str(preferido.get("id") or "")
    if _eh_pt(preferido):
        return True, (
            "O assistente da casa já tá em "
            "português, Senhor ('%s', pt-BR, "
            "conferido relendo) — nada precisei "
            "mudar." % (preferido.get("name")
                        or "Assist"))
    # Ja existe um em portugues? So marca preferido.
    pt_existente = None
    for pipe in pipelines:
        if _eh_pt(pipe):
            pt_existente = pipe
            break
    mudanca = ""
    if pt_existente is not None:
        alvo_id = str(pt_existente.get("id") or "")
        res = _ws(cliente, [{
            "id": 32,
            "type": "assist_pipeline/pipeline/"
                    "set_preferred",
            "pipeline_id": alvo_id}], transporte_ws)
        codigo, erro = _erro_ws(res.get(32))
        if codigo:
            if _eh_permissao(codigo, erro):
                return False, (
                    "Não configurei o assistente da "
                    "casa, Senhor: "
                    + _TEXTO_PERMISSAO)
            return False, (
                "A casa recusou marcar o assistente "
                "em português como principal, "
                "Senhor (%s) — nada mudei."
                % (erro or codigo)[:100])
        mudanca = ("marquei '%s' (já era pt-BR) "
                   "como principal"
                   % (pt_existente.get("name")
                      or "Assist"))
    else:
        # Atualiza o preferido no lugar, pacote
        # inteiro de campos, sem apagar nada.
        pedido = {"id": 33,
                  "type": "assist_pipeline/pipeline/"
                          "update",
                  "pipeline_id": preferido_id}
        pedido.update(_campos_pt(preferido))
        res = _ws(cliente, [pedido], transporte_ws)
        codigo, erro = _erro_ws(res.get(33))
        if not codigo:
            mudanca = ("passei o assistente "
                       "principal '%s' pra pt-BR"
                       % (preferido.get("name")
                          or "Assist"))
        elif _eh_permissao(codigo, erro):
            return False, (
                "Não configurei o assistente da "
                "casa, Senhor: " + _TEXTO_PERMISSAO)
        else:
            # Atualizar recusado (ex.: motor de fala
            # sem pt-BR): cria um novo clonando os
            # motores e marca principal. O antigo
            # fica intacto.
            pedido = {"id": 34,
                      "type": "assist_pipeline/"
                              "pipeline/create"}
            pedido.update(_campos_pt(
                preferido,
                nome="Casa em português"))
            res = _ws(cliente, [pedido],
                      transporte_ws)
            codigo, erro = _erro_ws(res.get(34))
            if codigo:
                if _eh_permissao(codigo, erro):
                    return False, (
                        "Não configurei o "
                        "assistente da casa, "
                        "Senhor: "
                        + _TEXTO_PERMISSAO)
                return False, (
                    "A casa recusou atualizar e "
                    "também criar o assistente em "
                    "português, Senhor (%s) — "
                    "nada mudei."
                    % (erro or codigo)[:100])
            novo = res[34].get("result") or {}
            novo_id = str(novo.get("id") or "")
            if not novo_id:
                # Sem id na resposta: acha relendo
                # pelo nome/idioma.
                pipes2, _pref2, _c2, _e2 = \
                    _listar_pipelines(
                        cliente, transporte_ws, 35)
                for pipe in (pipes2 or []):
                    if _eh_pt(pipe):
                        novo_id = str(
                            pipe.get("id") or "")
                        break
            if not novo_id:
                return False, (
                    "Criei o assistente em "
                    "português, Senhor, mas não "
                    "achei ele relendo pra marcar "
                    "principal — não digo que "
                    "ficou.")
            res = _ws(cliente, [{
                "id": 36,
                "type": "assist_pipeline/pipeline/"
                        "set_preferred",
                "pipeline_id": novo_id}],
                transporte_ws)
            codigo, erro = _erro_ws(res.get(36))
            if codigo:
                return False, (
                    "Criei 'Casa em português', "
                    "Senhor, mas a casa recusou "
                    "marcar como principal (%s) — "
                    "o antigo continua mandando."
                    % (erro or codigo)[:100])
            mudanca = ("criei 'Casa em português' "
                       "(pt-BR) e marquei como "
                       "principal; o antigo ficou "
                       "intacto")
    # Confere relendo: principal tem que ser pt-BR.
    pipelines, preferido_id, codigo, erro = \
        _listar_pipelines(cliente, transporte_ws, 37)
    if pipelines is None:
        return False, (
            "Mexi no assistente da casa, Senhor "
            "(%s), mas não consegui reler pra "
            "conferir (%s) — não digo que ficou."
            % (mudanca, (erro or codigo)[:80]))
    final = None
    for pipe in pipelines:
        if str(pipe.get("id") or "") == preferido_id:
            final = pipe
            break
    if final is None or not _eh_pt(final):
        return False, (
            "Mexi no assistente da casa, Senhor "
            "(%s), mas relendo o principal ainda "
            "não tá pt-BR — não digo que ficou."
            % mudanca)
    texto = ("Pronto, Senhor: %s. Conferido "
             "relendo — o assistente da casa agora "
             "entende português. Testa digitando "
             "'oi' na janelinha do monitor."
             % mudanca)
    _diario_assistente(pasta, texto)
    return True, texto


# ---------------- v7.15.9: tempo da tela --------
# Ordem do Senhor (17/12 19:19): "coloca a tela
# pra desligar depois de 5 minutos" (monitor do
# servidor, quiosque HAOS Kiosk). Dois caminhos:
# 1) agora: REST do quiosque display_on
#    {"timeout": segundos} via rest_command do
#    HA (127.0.0.1:8080, nada exposto na rede);
# 2) gravado: opcao screen_timeout do app do
#    quiosque via API do Supervisor (websocket
#    supervisor/api, admin), pra valer depois de
#    reiniciar a casa. As opcoes do app contem a
#    senha do usuario do painel: vivem SO em
#    memoria aqui, nunca em texto/log/Diario;
#    so o screen_timeout e lido/contado, o resto
#    e preservado exatamente e conferido relendo
#    (presenca, nunca valor). 0 = sempre ligada.
ARQUIVO_TELA_TIMEOUT = "casa_tela_timeout.json"
_NUMEROS_TELA = {
    "um": 1, "uma": 1, "dois": 2, "duas": 2,
    "tres": 3, "quatro": 4, "cinco": 5, "seis": 6,
    "sete": 7, "oito": 8, "nove": 9, "dez": 10,
    "onze": 11, "doze": 12, "quinze": 15,
    "vinte": 20, "trinta": 30, "quarenta": 40,
    "cinquenta": 50, "sessenta": 60, "noventa": 90}
_UNIDADES_TELA = {
    "segundo": 1, "segundos": 1, "seg": 1,
    "minuto": 60, "minutos": 60, "min": 60,
    "hora": 3600, "horas": 3600}


def _fmt_tempo_tela(segundos):
    segundos = int(segundos)
    if segundos == 0:
        return "sempre ligada"
    if segundos % 3600 == 0:
        n = segundos // 3600
        return "%d hora%s" % (n, "s" if n > 1 else "")
    if segundos % 60 == 0:
        n = segundos // 60
        return "%d minuto%s" % (n, "s" if n > 1 else "")
    if segundos > 60:
        return "%d minutos e %d segundos" % (
            segundos // 60, segundos % 60)
    return "%d segundos" % segundos


def reconhecer_tela_timeout(texto):
    """'coloca a tela pra desligar depois de 5
    minutos' e variantes, ou None. Local, typos,
    sem roubar conversa: 'desliga a tela' pelado
    (desligar agora) e 'desliga a TV' nao sao
    tempo de tela."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm_edicao(bruto)
    if not t or not re.search(
            r"\b(?:tela|monitor)\b", t):
        return None
    if re.search(r"\b(?:nao|nunca|nem)\b.*\b(?:"
                 r"coloca|poe|deixa|faz|escurece|"
                 r"apaga|desliga|configura|muda)\b"
                 r".*\b(?:tela|monitor)\b", t) and \
            not re.search(r"\bnunca\b.*\b(?:desliga|"
                          r"apaga|escurece)\b.*\b"
                          r"(?:tela|monitor)\b", t):
        return {"tipo": "painel_casa",
                "acao": "tela_timeout_negado"}
    # Consulta (so leitura).
    if re.search(r"\bquanto tempo\b.*\b(?:tela|"
                 r"monitor)\b", t) or re.search(
            r"\bem quanto tempo\b.*\b(?:tela|"
            r"monitor)\b", t) or re.search(
            r"\bqual\b.*\btempo\b.*\b(?:tela|"
            r"monitor)\b", t):
        return {"tipo": "painel_casa",
                "acao": "tela_timeout_consulta"}
    # Sempre ligada (= 0 segundos).
    if re.search(r"\b(?:tela|monitor)\b.*\bsempre\b"
                 r".*\b(?:ligada|ligado|acesa|"
                 r"aceso)\b", t) or re.search(
            r"\bsempre\b.*\b(?:tela|monitor)\b.*"
            r"\b(?:ligada|ligado|acesa|aceso)\b",
            t) or re.search(
            r"\bnunca\b.*\b(?:desliga|apaga|"
            r"escurece|dorme)\b.*\b(?:tela|"
            r"monitor)\b", t) or re.search(
            r"\b(?:desliga|tira|remove)\b.*\b"
            r"(?:escurecimento|timeout|tempo)\b.*"
            r"\b(?:tela|monitor)\b", t):
        return {"tipo": "painel_casa",
                "acao": "tela_timeout",
                "segundos": 0}
    # Com numero + unidade.
    m = re.search(
        r"\b(\d{1,4}|" + "|".join(_NUMEROS_TELA)
        + r")\s+(segundos?|seg|minutos?|min|"
        r"horas?)\b", t)
    if not m:
        return None
    if not re.search(
            r"\b(?:desligar|desliga|escurecer|"
            r"escurece|apagar|apaga|dormir|dorme|"
            r"timeout|tempo)\b", t):
        return None
    bruto_n = m.group(1)
    n = int(bruto_n) if bruto_n.isdigit() \
        else _NUMEROS_TELA[bruto_n]
    segundos = n * _UNIDADES_TELA[m.group(2)]
    return {"tipo": "painel_casa",
            "acao": "tela_timeout",
            "segundos": segundos}


def _redigir_segredos(texto, segredos):
    saida = str(texto or "")
    for segredo in segredos or ():
        valor = str(segredo or "")
        if len(valor) >= 4:
            saida = saida.replace(valor, "***")
    return saida


def _supervisor(cliente, transporte_ws, id_pedido,
                endpoint, metodo="get", dados=None,
                timeout=None):
    """(dados, codigo, erro) da API do Supervisor
    pela websocket do HA (admin). timeout maior
    pra operacao lenta (instalar app: o padrao de
    3s do cliente cortava a instalacao real)."""
    if timeout:
        import copy as _copy
        cliente = _copy.copy(cliente)
        cliente.timeout = max(
            float(getattr(cliente, "timeout", 0) or 0),
            float(timeout))
    pedido = {"id": id_pedido,
              "type": "supervisor/api",
              "endpoint": endpoint,
              "method": metodo}
    if dados is not None:
        pedido["data"] = dados
    res = _ws(cliente, [pedido], transporte_ws)
    codigo, erro = _erro_ws(res.get(id_pedido))
    if codigo:
        return None, codigo, erro
    resultado = res[id_pedido].get("result")
    if isinstance(resultado, dict) and \
            isinstance(resultado.get("data"), dict):
        return resultado["data"], "", ""
    return resultado, "", ""


def _achar_app_quiosque(cliente, transporte_ws):
    """(slug, codigo, erro): app do quiosque na
    lista de apps do Supervisor, pelo nome/slug."""
    dados, codigo, erro = _supervisor(
        cliente, transporte_ws, 41, "/addons")
    if dados is None:
        return "", codigo, erro
    apps = []
    if isinstance(dados, dict):
        apps = dados.get("addons") or []
    elif isinstance(dados, list):
        apps = dados
    for app in apps:
        if not isinstance(app, dict):
            continue
        blob = _sem_acento(
            str(app.get("name") or "") + " "
            + str(app.get("slug") or "")).lower()
        if "kiosk" in blob or "quiosque" in blob:
            return str(app.get("slug") or ""), "", ""
    return "", "nao_achei", "app do quiosque nao "\
        "anunciado na lista de apps"



# ---------------- v7.15.14: app da tela -------
# Ordem do Senhor (17/12 19:50): "pede o ultron
# pra reiniciar o app" (HAOS Kiosk 502 no celular,
# casa normal). Reinicia SO o app do quiosque via
# Supervisor; nunca a casa inteira nem o nucleo.
# Opcoes/senha do app nunca lidas aqui: so nome,
# versao e estado do /info.
def reconhecer_app_tela(texto):
    """'reinicia o aplicativo da tela'/'reinicia o
    quiosque'/consulta, ou None. Nao rouba
    'reinicia a casa' (completo) nem 'reinicio
    rapido' (nucleo): exige app/aplicativo/
    quiosque como alvo."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm_edicao(bruto)
    alvo = bool(re.search(
        r"\b(?:quiosque|kiosk)\b", t)) or bool(
        re.search(
            r"\b(?:aplicativo|app)\b.*\b(?:tela|"
            r"monitor|painel|servidor)\b", t)) or bool(
        re.search(
            r"\b(?:tela|monitor)\b.*\b(?:aplicativo|"
            r"app)\b", t)) or bool(
        # Frase do Senhor: "pede o ultron pra
        # reiniciar o app" = o app da tela.
        re.search(
            r"\b(?:reinicia|reiniciar|reinicie)\b"
            r".*\b(?:o|esse|este)\s+"
            r"(?:aplicativo|app)\s*$", t))
    if not alvo:
        return None
    if re.search(r"\b(?:nao|nunca|nem)\b.*\b(?:"
                 r"reinicia|reiniciar|reinicie|"
                 r"restart)\b", t):
        return {"tipo": "painel_casa",
                "acao": "app_tela_negado"}
    if re.search(r"\b(?:ta|esta|tah)\b.*\b(?:"
                 r"rodando|ligado|ligada|ativo|"
                 r"ativa|funcionando|parado|"
                 r"parada)\b", t) or re.search(
            r"\b(?:qual|como)\b.*\b(?:estado|"
            r"status)\b", t):
        return {"tipo": "painel_casa",
                "acao": "app_tela_consulta"}
    if re.search(r"\b(?:reinicia|reiniciar|"
                 r"reinicie|restart|reboot|"
                 r"religa|religar)\b", t):
        return {"tipo": "painel_casa",
                "acao": "app_tela_reiniciar"}
    return None


def _estado_app_quiosque(cliente, transporte_ws,
                         slug, id_pedido=47):
    """(estado, nome, versao, codigo, erro) do
    /info do app. Options (com a senha do painel)
    sao ignoradas de proposito, nunca lidas."""
    dados, codigo, erro = _supervisor(
        cliente, transporte_ws, id_pedido,
        "/addons/%s/info" % slug)
    if dados is None or not isinstance(dados, dict):
        return "", "", "", codigo or "sem_resposta", erro
    return (str(dados.get("state") or ""),
            str(dados.get("name") or ""),
            str(dados.get("version") or ""), "", "")


def _diario_app_tela(pasta, resultado):
    try:
        import datetime as _dt
        caminho = _caminho("diario_ultron.json",
                           pasta)
        try:
            with open(caminho, encoding="utf-8") as f:
                diario = json.load(f)
            if not isinstance(diario, list):
                diario = []
        except Exception:
            diario = []
        novo_id = max([int(e.get("id") or 0)
                       for e in diario
                       if isinstance(e, dict)],
                      default=0) + 1
        diario.append({
            "id": novo_id,
            "quando": _dt.datetime.now(
            ).isoformat(timespec="seconds"),
            "acao": "app_tela_quiosque",
            "titulo": "Aplicativo da tela",
            "motivo": "Ordem do Senhor: reiniciar "
                      "so o aplicativo da tela do "
                      "servidor",
            "resultado": str(resultado)[:500],
            "detalhes": "", "origem": "regra",
            "desfazer": None, "desfeito": False,
            "importante": False, "bytes": 0})
        _gravar("diario_ultron.json",
                diario[-2000:], pasta)
    except Exception:
        pass


def reiniciar_app_tela(cliente, pedido,
                       pasta=None,
                       transporte_ws=None,
                       dormir=None,
                       tentativas=20, espera=3):
    """Reinicia SO o app do quiosque e confere o
    estado relendo o /info. (ok, texto_curto).
    Confessa a etapa exata que falhar; nunca diz
    que voltou sem o estado confirmar."""
    import time as _time
    dormir = dormir or _time.sleep
    slug, codigo, erro = _achar_app_quiosque(
        cliente, transporte_ws)
    if not slug:
        if _eh_permissao(codigo, erro):
            return False, (
                "Não reiniciei o aplicativo da "
                "tela, Senhor: o token que eu "
                "guardo não é de administrador, "
                "então a casa não me deixa mexer "
                "nos aplicativos.")
        return False, (
            "Não achei o aplicativo da tela na "
            "casa, Senhor (%s) — nada reiniciei."
            % _redigir_segredos(
                erro or codigo, ())[:80])
    estado, nome, versao, codigo, erro = \
        _estado_app_quiosque(
            cliente, transporte_ws, slug)
    nome = nome or "HAOS Kiosk Display"
    if (pedido or {}).get("acao") == \
            "app_tela_consulta":
        if codigo:
            return False, (
                "Não consegui ler o estado do "
                "aplicativo da tela, Senhor (%s) "
                "— não vou inventar."
                % _redigir_segredos(
                    erro or codigo, ())[:80])
        rodando = estado in ("started", "running")
        return True, (
            "O aplicativo da tela (%s%s) tá %s, "
            "Senhor — conferido na casa agora.%s"
            % (nome,
               " " + versao if versao else "",
               "rodando" if rodando else
               "parado (estado: %s)" % (estado or "?"),
               "" if rodando else
               " Diz 'reinicia o aplicativo da "
               "tela' que eu ligo ele de novo."))
    # Reiniciar: POST /addons/<slug>/restart.
    _d, codigo, erro = _supervisor(
        cliente, transporte_ws, 48,
        "/addons/%s/restart" % slug, "post")
    acao_feita = "reiniciei"
    if codigo and estado in ("stopped", "error",
                             ""):
        # Parado nao reinicia: liga.
        _d, codigo2, erro2 = _supervisor(
            cliente, transporte_ws, 49,
            "/addons/%s/start" % slug, "post")
        if not codigo2:
            codigo, erro = "", ""
            acao_feita = "liguei"
        else:
            codigo, erro = codigo2, erro2
    if codigo:
        if _eh_permissao(codigo, erro):
            return False, (
                "A casa recusou reiniciar o "
                "aplicativo da tela, Senhor: o "
                "token que eu guardo não é de "
                "administrador.")
        return False, (
            "Não consegui reiniciar o aplicativo "
            "da tela, Senhor: a casa recusou o "
            "pedido (%s). A casa e o painel não "
            "foram mexidos."
            % _redigir_segredos(
                erro or codigo, ())[:80])
    # Confere relendo ate voltar a rodar.
    ultimo = ""
    for i in range(max(1, int(tentativas))):
        dormir(espera)
        ultimo, _n, _v, _c, _e = \
            _estado_app_quiosque(
                cliente, transporte_ws, slug,
                50 + i)
        if ultimo in ("started", "running"):
            texto = (
                "Pronto, Senhor: %s só o "
                "aplicativo da tela (%s) e conferi "
                "relendo — tá rodando de novo. O "
                "painel Casa do Duda deve voltar "
                "na tela do servidor em instantes; "
                "a casa não foi reiniciada."
                % (acao_feita, nome))
            _diario_app_tela(pasta, texto)
            return True, texto
    texto = (
        "Mandei %s o aplicativo da tela (%s), "
        "Senhor, mas relendo o estado ele ainda "
        "não voltou a rodar (estado: %s). Olha a "
        "tela do servidor: se o painel não "
        "voltar em 1 minuto, me manda foto."
        % ("reiniciar" if acao_feita == "reiniciei"
           else "ligar", nome, ultimo or "?"))
    _diario_app_tela(pasta, texto)
    return False, texto


def _opcoes_quiosque(cliente, transporte_ws, slug,
                     id_pedido=42):
    """(opcoes, codigo, erro). ATENCAO: opcoes
    contem a senha do painel — so memoria, nunca
    texto/log/Diario; quem chama so le o
    screen_timeout e a presenca das chaves."""
    dados, codigo, erro = _supervisor(
        cliente, transporte_ws, id_pedido,
        "/addons/%s/info" % slug)
    if dados is None or not isinstance(dados, dict):
        return None, codigo or "sem_resposta", erro
    opcoes = dados.get("options")
    if not isinstance(opcoes, dict):
        return None, "sem_opcoes", \
            "app sem opcoes anunciadas"
    return opcoes, "", ""


def _segredos_das_opcoes(opcoes):
    return [v for k, v in (opcoes or {}).items()
            if any(p in str(k).lower() for p in
                   ("password", "senha", "token",
                    "secret"))]


def _gravar_timeout_persistente(cliente, segundos,
                                transporte_ws):
    """Grava screen_timeout na config do app do
    quiosque. (estado, detalhe): estado em
    gravado/ja_estava/indisponivel/recusado.
    Tenta so a chave (parcial); se a casa recusar
    ou a releitura nao conferir, manda o pacote
    inteiro preservando tudo o resto. Confere
    relendo: timeout certo E usuario/senha ainda
    presentes (presenca, nunca valor)."""
    slug, codigo, erro = _achar_app_quiosque(
        cliente, transporte_ws)
    if not slug:
        if _eh_permissao(codigo, erro):
            return "indisponivel", (
                "o token que eu guardo nao e de "
                "administrador, entao a casa nao me "
                "deixa gravar a configuracao do app")
        return "indisponivel", (
            "nao achei o app do quiosque na casa "
            "(%s)" % _redigir_segredos(
                erro or codigo, ())[:80])
    opcoes, codigo, erro = _opcoes_quiosque(
        cliente, transporte_ws, slug)
    if opcoes is None:
        return "indisponivel", (
            "nao consegui ler a configuracao do "
            "app do quiosque (%s)"
            % _redigir_segredos(
                erro or codigo, ())[:80])
    segredos = _segredos_das_opcoes(opcoes)
    try:
        atual = int(opcoes.get("screen_timeout")
                    or 0)
    except Exception:
        atual = -1
    if atual == int(segundos):
        return "ja_estava", ""
    endpoint = "/addons/%s/options" % slug
    # 1) So a chave: se o Supervisor mistura com o
    # resto, nada alem do timeout e tocado.
    _d, codigo, erro = _supervisor(
        cliente, transporte_ws, 43, endpoint,
        "post", {"options": {
            "screen_timeout": int(segundos)}})
    if not codigo:
        relidas, _c, _e = _opcoes_quiosque(
            cliente, transporte_ws, slug, 44)
        if relidas is not None and \
                int(relidas.get("screen_timeout")
                    or 0) == int(segundos) and \
                relidas.get("ha_username") and \
                relidas.get("ha_password"):
            return "gravado", ""
    # 2) Pacote inteiro, preservando tudo o resto
    # exatamente como estava (so em memoria).
    novas = dict(opcoes)
    novas["screen_timeout"] = int(segundos)
    _d, codigo, erro = _supervisor(
        cliente, transporte_ws, 45, endpoint,
        "post", {"options": novas})
    if codigo:
        return "recusado", (
            "a casa recusou gravar o tempo da tela "
            "na configuracao do app (%s)"
            % _redigir_segredos(
                erro or codigo, segredos)[:80])
    relidas, _c, _e = _opcoes_quiosque(
        cliente, transporte_ws, slug, 46)
    if relidas is None:
        return "recusado", (
            "gravei mas nao consegui reler a "
            "configuracao do app pra conferir")
    resto_igual = all(
        relidas.get(k) == v
        for k, v in opcoes.items()
        if k != "screen_timeout")
    if int(relidas.get("screen_timeout") or 0) \
            != int(segundos) or not resto_igual:
        return "recusado", (
            "relendo a configuracao do app o tempo "
            "da tela nao conferiu")
    return "gravado", ""


def _diario_tela(pasta, resultado):
    """Entrada no Diario, melhor esforco, sem
    segredo (so o tempo da tela)."""
    try:
        import datetime as _dt
        caminho = _caminho("diario_ultron.json",
                           pasta)
        try:
            with open(caminho, encoding="utf-8") as f:
                diario = json.load(f)
            if not isinstance(diario, list):
                diario = []
        except Exception:
            diario = []
        novo_id = max([int(e.get("id") or 0)
                       for e in diario
                       if isinstance(e, dict)],
                      default=0) + 1
        diario.append({
            "id": novo_id,
            "quando": _dt.datetime.now(
            ).isoformat(timespec="seconds"),
            "acao": "tela_servidor_timeout",
            "titulo": "Tempo da tela do servidor",
            "motivo": "Ordem do Senhor: escurecer "
                      "a tela do monitor do servidor "
                      "sem uso",
            "resultado": str(resultado)[:500],
            "detalhes": "", "origem": "regra",
            "desfazer": None, "desfeito": False,
            "importante": False, "bytes": 0})
        _gravar("diario_ultron.json",
                diario[-2000:], pasta)
    except Exception:
        pass


def configurar_tela_timeout(cliente, pedido,
                            pasta=None,
                            transporte_ws=None,
                            executor_ssh=None):
    """Tempo pra tela do servidor escurecer, ou
    consulta. (ok, texto_curto). Sem 'sim': config
    segura e reversivel ('tela sempre ligada'
    desfaz). Aplica agora pelo REST do quiosque
    e grava na config do app pra valer depois de
    reiniciar; confessa o que nao conseguiu."""
    if (pedido or {}).get("acao") == \
            "tela_timeout_consulta":
        slug, _c, _e = _achar_app_quiosque(
            cliente, transporte_ws)
        if slug:
            opcoes, _c2, _e2 = _opcoes_quiosque(
                cliente, transporte_ws, slug)
            if opcoes is not None:
                try:
                    atual = int(opcoes.get(
                        "screen_timeout") or 0)
                except Exception:
                    atual = -1
                if atual == 0:
                    return True, (
                        "A tela do servidor tá "
                        "sempre ligada, Senhor — "
                        "não escurece sozinha "
                        "(conferido na configuração "
                        "do quiosque).")
                if atual > 0:
                    return True, (
                        "A tela do servidor "
                        "escurece depois de %s sem "
                        "uso, Senhor (conferido na "
                        "configuração do quiosque) "
                        "e volta mexendo o mouse ou "
                        "apertando uma tecla."
                        % _fmt_tempo_tela(atual))
        try:
            with open(_caminho(ARQUIVO_TELA_TIMEOUT,
                               pasta),
                      encoding="utf-8") as f:
                guardado = json.load(f)
            seg = int(guardado.get("segundos"))
            if seg == 0:
                return True, (
                    "Da última vez que eu mexi, "
                    "Senhor, deixei a tela sempre "
                    "ligada — mas não consegui "
                    "conferir na casa agora.")
            return True, (
                "Da última vez que eu mexi, "
                "Senhor, pus %s — mas não "
                "consegui conferir na casa agora."
                % _fmt_tempo_tela(seg))
        except Exception:
            return False, (
                "Não consegui ler o tempo da tela "
                "na casa agora, Senhor — não vou "
                "inventar. Pede 'coloca a tela pra "
                "desligar depois de 5 minutos' "
                "que eu ponho e confiro.")
    try:
        segundos = int((pedido or {}).get(
            "segundos"))
    except Exception:
        segundos = -1
    if segundos < 0 or (0 < segundos < 10) or \
            segundos > 4 * 3600:
        return False, (
            "Esse tempo eu não ponho, Senhor: o "
            "mínimo é 10 segundos e o máximo 4 "
            "horas — ou 'tela sempre ligada' pra "
            "nunca escurecer.")
    estado, detalhe = _gravar_timeout_persistente(
        cliente, segundos, transporte_ws)
    gravado = estado in ("gravado", "ja_estava")
    ok_agora, erro_agora = _chamar_quiosque(
        cliente, pasta, "ultron_quiosque_tela",
        {"timeout": segundos},
        "quiosque_tela_rest_command", executor_ssh)
    if segundos == 0:
        base = ("a tela do servidor fica sempre "
                "ligada, sem escurecer sozinha")
    else:
        base = ("a tela do servidor escurece "
                "depois de %s sem uso e volta "
                "mexendo o mouse ou apertando uma "
                "tecla" % _fmt_tempo_tela(segundos))
    if gravado and ok_agora:
        texto = ("Pronto, Senhor: %s. Apliquei "
                 "agora e gravei na configuração "
                 "do quiosque, então vale também "
                 "depois de reiniciar a casa."
                 % base)
        ok = True
    elif ok_agora:
        texto = ("Pronto por agora, Senhor: %s. "
                 "Mas não gravei na configuração "
                 "(%s) — se reiniciar a casa, "
                 "volta ao que estava até pedir "
                 "de novo." % (base, detalhe))
        ok = True
    elif gravado:
        texto = ("Gravei na configuração do "
                 "quiosque, Senhor: %s. Mas o "
                 "quiosque não respondeu agora "
                 "(%s) — vale quando o aplicativo "
                 "da tela reiniciar."
                 % (base, erro_agora))
        ok = True
    else:
        texto = ("Não consegui pôr o tempo da "
                 "tela, Senhor: %s; e o quiosque "
                 "não respondeu (%s). Nada digo "
                 "que ficou."
                 % (detalhe, erro_agora))
        ok = False
    if ok:
        _gravar(ARQUIVO_TELA_TIMEOUT,
                {"segundos": segundos,
                 "persistente": bool(gravado)},
                pasta)
        _diario_tela(pasta, texto)
    return ok, texto


# ---------------- v7.15.13: relogio + previsao --
# v7.15.13: previsao do tempo embaixo do
# relogio (cartao weather-forecast nativo,
# entidade weather.* real do inventario;
# sem entidade confessa e guia o Met.no).
# ---------------- v7.15.12: relogio de descanso --
# Escolha do Senhor (17/12 19:38): em vez de a
# tela do servidor apagar depois de 5 minutos,
# descanso com relogio grande; mexeu mouse/tecla,
# volta o painel. WallPanel (j-a-n/lovelace-
# wallpanel, GPL-3.0): instalacao manual oficial =
# wallpanel.js em config/www + recurso Lovelace
# /local/wallpanel.js (module) + bloco wallpanel:
# no topo da config do dashboard (enabled,
# idle_time em segundos, cards da info box;
# stop_screensaver_on_mouse_move/key_down padrao
# true). Fontes no LEIA-ME. Download SO da release
# oficial fixada abaixo; tamanho+sha256 gravados
# no estado/Diario e conferidos no arquivo ja
# posto na casa. O arquivo entra pelo catalogo
# fechado do terminal (stdin, backup antes).
# screen_timeout do quiosque vai a 0 pra tela nao
# apagar por cima do relogio; o tempo anterior
# fica guardado e volta no "tira o relogio".
ARQUIVO_DESCANSO = "casa_descanso_relogio.json"
WALLPANEL_VERSAO = "v4.69.1"
WALLPANEL_URL = (
    "https://github.com/j-a-n/lovelace-wallpanel"
    "/releases/download/" + WALLPANEL_VERSAO
    + "/wallpanel.js")
WALLPANEL_RECURSO = "/local/wallpanel.js?v=" \
    + WALLPANEL_VERSAO.lstrip("v")
_MARCA_DESCANSO = "ultron-relogio-descanso"


def reconhecer_descanso(texto):
    """'coloca relogio de descanso na tela' e
    variantes, 'tira o relogio de descanso',
    consulta, ou None. Local, typos, sem roubar
    conversa nem o tempo da tela (v7.15.9)."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm_edicao(bruto)
    if not t:
        return None
    tem_relogio = bool(re.search(
        r"\b(?:relogio|relogiu|relojo)\b", t))
    tem_descanso = bool(re.search(
        r"\b(?:descanso|descancar|descansar|"
        r"protecao de tela|screensaver|"
        r"screen saver)\b", t))
    # v7.15.13: previsao do tempo junto do
    # relogio ("coloca relogio e previsao do
    # tempo no descanso", "a tela da casa por
    # relogio e previsao do tempo").
    tem_previsao = bool(re.search(
        r"\bprevisao\b", t)) or (
        bool(re.search(r"\btempo\b", t))
        and (tem_relogio or tem_descanso)
        and not re.search(
            r"\b(?:tempo da tela|quanto tempo)\b",
            t))
    tem_centraliza = bool(re.search(
        r"\b(?:centraliza|centralizar|"
        r"centralizado|no meio)\b", t))
    tem_aumenta = bool(re.search(
        r"\b(?:aumenta|aumentar|aumente|"
        r"maior|grandao)\b", t))
    if not (tem_descanso or tem_relogio
            or tem_previsao or tem_centraliza):
        return None
    # Negacao: nao mexe.
    if re.search(r"\b(?:nao|nunca|nem)\b.*\b(?:"
                 r"coloca|poe|configura|ativa|liga|"
                 r"instala|quero|aumenta|aumente|"
                 r"usa|use|volta|volte|"
                 r"centraliza|centralize)\b", t) and \
            not re.search(r"\b(?:tira|remove|"
                          r"desativa|desliga)\b", t):
        return {"tipo": "painel_casa",
                "acao": "descanso_negado"}
    # v7.15.17: relogio maior + tudo
    # centralizado ("aumenta o relogio do
    # descanso", "relogio do descanso maior",
    # "centraliza tudo"). Reaplica o descanso
    # mantendo idle/previsao/fundo atuais.
    if (tem_aumenta or tem_centraliza) and \
            (tem_relogio or tem_descanso
             or tem_centraliza):
        return {"tipo": "painel_casa",
                "acao": "descanso_relogio",
                "segundos": 300,
                "previsao": None,
                "manter_idle": True}
    # v7.25.6: fotos da Yasmin no descanso /
    # volta pro fundo do clima.
    if (tem_descanso or tem_relogio) and \
            re.search(r"\b(?:yasmin|papel de "
                      r"parede)\b", t):
        return {"tipo": "painel_casa",
                "acao": "descanso_yasmin"}
    if (tem_descanso or tem_relogio) and \
            re.search(r"\bclima\b", t) and \
            re.search(r"\b(?:volta|voltar|poe|"
                      r"coloca|usa|troca)\b", t):
        return {"tipo": "painel_casa",
                "acao": "descanso_clima"}
    # v7.15.17: conjunto de fundos. "volta
    # pros fundos antigos do descanso" forca a
    # reserva desenhada que ja funcionava; "usa
    # minhas fotos no descanso" tenta as fotos
    # do Senhor de novo (com reserva automatica
    # se nao der). Reaplica mantendo o idle.
    if re.search(r"\b(?:fundo|fundos|foto|fotos|"
                 r"imagem|imagens|papel de parede|"
                 r"wallpaper)\b", t) and \
            (tem_descanso or tem_relogio):
        if re.search(r"\b(?:antigo|antigos|"
                     r"anterior|anteriores|velho|"
                     r"velhos|reserva|desenhado|"
                     r"desenhados)\b", t):
            return {"tipo": "painel_casa",
                    "acao": "descanso_relogio",
                    "segundos": 300,
                    "previsao": None,
                    "manter_idle": True,
                    "fundo_conjunto": "reserva"}
        if re.search(r"\b(?:minha|minhas|meu|"
                     r"meus|foto|fotos)\b", t) and \
                re.search(r"\b(?:usa|usar|use|"
                          r"coloca|poe|volta|"
                          r"voltar|troca)\b", t):
            return {"tipo": "painel_casa",
                    "acao": "descanso_relogio",
                    "segundos": 300,
                    "previsao": None,
                    "manter_idle": True,
                    "fundo_conjunto": "fotos"}
    # Fundo que muda com o tempo (v7.15.13):
    # "fundo do descanso muda com o tempo" liga;
    # "desliga o fundo do descanso"/"fundo fixo"
    # desliga (fundo escuro liso).
    if re.search(r"\b(?:fundo|papel de parede|"
                 r"wallpaper)\b", t) and \
            (tem_descanso or tem_relogio
             or tem_previsao):
        desligar = bool(re.search(
            r"\b(?:desliga|desligar|tira|tirar|"
            r"remove|remover|fixo|fixa|sem|"
            r"nao)\b", t))
        return {"tipo": "painel_casa",
                "acao": "descanso_fundo",
                "ligar": not desligar}
    # Tirar so a previsao: relogio fica.
    if re.search(r"\b(?:tira|tirar|remove|remover|"
                 r"desativa|desativar|desliga|"
                 r"desligar|apaga|apagar)\b", t) and \
            tem_previsao and not tem_relogio:
        return {"tipo": "painel_casa",
                "acao": "descanso_tirar_previsao"}
    # Tirar/desativar: volta a apagar a tela.
    if re.search(r"\b(?:tira|tirar|remove|remover|"
                 r"desativa|desativar|desliga|"
                 r"desligar|apaga|apagar)\b", t) and \
            (tem_descanso or tem_relogio):
        return {"tipo": "painel_casa",
                "acao": "descanso_tirar"}
    # Consulta (so leitura).
    if re.search(r"\b(?:ta|esta|tah|tem|qual|como|"
                 r"quanto)\b", t) and \
            re.search(r"\?\s*$", bruto):
        return {"tipo": "painel_casa",
                "acao": "descanso_consulta"}
    if re.search(r"\b(?:ta|esta|tah)\b.*\b(?:"
                 r"ligado|ligada|ativo|ativa|"
                 r"funcionando)\b", t):
        return {"tipo": "painel_casa",
                "acao": "descanso_consulta"}
    # Colocar/configurar, tempo opcional.
    if not re.search(
            r"\b(?:coloca|colocar|poe|por|configura|"
            r"configurar|ativa|ativar|liga|ligar|"
            r"instala|instalar|quero|faz|fazer|"
            r"testa|testar|depois)\b", t):
        return None
    if not tem_descanso and not tem_previsao \
            and not re.search(
                r"\b(?:tela|monitor|painel)\b", t):
        return None
    segundos = 300
    m = re.search(
        r"\b(\d{1,4}|" + "|".join(_NUMEROS_TELA)
        + r")\s+(segundos?|seg|minutos?|min|"
        r"horas?)\b", t)
    if m:
        bruto_n = m.group(1)
        n = int(bruto_n) if bruto_n.isdigit() \
            else _NUMEROS_TELA[bruto_n]
        segundos = n * _UNIDADES_TELA[m.group(2)]
    return {"tipo": "painel_casa",
            "acao": "descanso_relogio",
            "segundos": segundos,
            # True = pediu previsao; None = comando
            # normal (inclui se houver entidade e
            # ele nao tiver tirado a previsao).
            "previsao": True if tem_previsao
            else None}


def _cartao_previsao(entidade):
    """Cartao nativo weather-forecast, compacto:
    agora + proximos dias. Entidade REAL da
    casa, nunca inventada."""
    return {
        "type": "weather-forecast",
        "entity": entidade,
        "forecast_type": "daily",
        "show_current": True,
        "show_forecast": True,
        "wp_style": {
            "width": "70vw",
            "text-align": "center",
            "grid-row": "3",
            "grid-column": "1",
            "justify-self": "center",
            "align-self": "center",
            "margin-left": "auto",
            "margin-right": "auto",
            "margin-top": "2vh"}}


def _achar_entidade_tempo(resumidas, cliente):
    """(entity_id, nome, condicao, leu). Procura weather.*
    REAL no inventario da casa; prefere estado
    vivo (nao unavailable/unknown). Sem leitura
    possivel: leu=False (confessar, nao inventar
    ausencia nem entidade)."""
    candidatas = []
    if resumidas:
        for ent in resumidas:
            if not isinstance(ent, dict):
                continue
            eid = str(ent.get("entity_id") or "")
            if ent.get("dominio") == "weather" \
                    or eid.startswith("weather."):
                candidatas.append((
                    eid, str(ent.get("nome") or eid),
                    str(ent.get("estado") or "")))
        leu = True
    else:
        leu = False
        try:
            ok, estados = cliente.estados()
        except Exception:
            ok, estados = False, None
        if ok and isinstance(estados, list):
            leu = True
            for item in estados:
                if not isinstance(item, dict):
                    continue
                eid = str(item.get("entity_id")
                          or "")
                if eid.startswith("weather."):
                    attrs = item.get(
                        "attributes") or {}
                    candidatas.append((
                        eid,
                        str(attrs.get(
                            "friendly_name") or eid),
                        str(item.get("state")
                            or "")))
    candidatas = [c for c in candidatas
                  if c[0].startswith("weather.")]
    if not candidatas:
        return "", "", "", leu
    vivas = [c for c in candidatas
             if c[2] not in ("unavailable",
                             "unknown", "")]
    escolhida = (vivas or candidatas)[0]
    return (escolhida[0], escolhida[1],
            escolhida[2], leu)


_GRUPOS_FUNDO = {
    "sol": ("sunny", "clear-night"),
    "nublado": ("cloudy", "partlycloudy", "fog",
                "windy", "windy-variant"),
    "chuva": ("rainy", "pouring", "lightning",
              "lightning-rainy", "snowy",
              "snowy-rainy", "hail"),
}
FUNDOS_DESCANSO = ("sol", "nublado", "chuva")


def grupo_fundo(condicao):
    """Condicao real da entidade -> fundo.
    Desconhecida/exceptional: '' (escuro liso,
    nunca chuta imagem)."""
    cond = str(condicao or "").strip().lower()
    for grupo, condicoes in _GRUPOS_FUNDO.items():
        if cond in condicoes:
            return grupo
    return ""


CONJUNTOS_FUNDO = {
    # Fotos do Senhor (v7.15.16).
    "fotos": "descanso-fundos",
    # Fundos desenhados que ja funcionavam
    # (ate v7.15.15): reserva automatica se as
    # fotos nao entrarem (ordem 17/12 19:57).
    "reserva": "descanso-fundos-reserva",
}


def _instalar_fundos(cliente, pasta,
                     executor_ssh=None,
                     instalador_fundo=None,
                     conjunto="fotos"):
    """(ok, detalhe): poe os 3 fundos do
    conjunto (fotos do Senhor ou reserva
    desenhada) em config/www/descanso/ pelo
    catalogo fechado, sobrescrevendo o conjunto
    anterior. Idempotente por hash."""
    import os as _os
    raiz = _os.path.dirname(
        _os.path.abspath(__file__))
    pasta_fundos = CONJUNTOS_FUNDO.get(
        conjunto, "descanso-fundos")
    # v7.25.4: pagina ajudante do fundo. O
    # image_url vira iframe+/local/... (relativo
    # a origem atual: LAN em casa, tailnet fora)
    # e a pagina carrega o jpg vizinho tambem
    # relativo. Antes era URL com IP da LAN:
    # fora de casa o WallPanel nao achava a
    # imagem (print 20/12 18:15).
    itens = [(nome, None)
             for nome in FUNDOS_DESCANSO]
    itens.append(("fundo", _HTML_FUNDO_DESCANSO))
    for nome, dados_prontos in itens:
        if dados_prontos is not None:
            dados = dados_prontos
        else:
            caminho = _os.path.join(
                raiz, pasta_fundos,
                nome + ".jpg")
            try:
                with open(caminho, "rb") as f:
                    dados = f.read()
            except Exception:
                return False, (
                    "nao achei o fundo %s no meu "
                    "pacote" % nome)
        if instalador_fundo is not None:
            ok, detalhe = instalador_fundo(
                cliente, nome, dados, pasta,
                executor_ssh)
        else:
            import terminal_casa as _term
            ok, detalhe = \
                _term.instalar_fundo_descanso(
                    cliente.host, nome, dados,
                    pasta=pasta,
                    executor=executor_ssh)
        if not ok:
            return False, detalhe
    return True, "fundos na casa"



# v7.25.8 + v7.29.7: g=yasmin alterna
# yasmin1..yasmin6 a cada 60 s com crossfade;
# foto/clima que falhar cai pro nublado,
# nublado que falhar some — nunca caixa de
# erro. Igual ao terminal_casa._HTML_FUNDO.
_HTML_FUNDO_DESCANSO = (
    "<!doctype html><html><head>"
    "<meta charset=utf-8><style>"
    "html,body{margin:0;height:100%;"
    "background:#000;overflow:hidden}"
    "img{position:absolute;inset:0;width:100%;"
    "height:100%;object-fit:cover;display:block;"
    "transition:opacity 1.5s ease}"
    "</style></head><body>"
    "<img id=a alt=''><img id=b alt=''>"
    "<script>"
    "var g=new URLSearchParams(location.search)"
    ".get('g');"
    "var A=document.getElementById('a'),"
    "B=document.getElementById('b');"
    "function reserva(img){"
    "img.onerror=function(){"
    "img.onerror=null;img.style.display='none'};"
    "img.src='nublado.jpg'}"
    "if(g=='yasmin'){"
    "var fotos=['yasmin1.jpg','yasmin2.jpg','yasmin3.jpg','yasmin4.jpg','yasmin5.jpg','yasmin6.jpg'],i=0,"
    "frente=A,tras=B;"
    "frente.onerror=function(){reserva(frente)};"
    "frente.src=fotos[0];tras.style.opacity=0;"
    "setInterval(function(){"
    "i=(i+1)%fotos.length;"
    "tras.style.display='block';"
    "tras.onerror=function(){reserva(tras)};"
    "tras.onload=function(){"
    "tras.style.opacity=1;frente.style.opacity=0;"
    "var t=frente;frente=tras;tras=t};"
    "tras.src=fotos[i]},60000);"
    "}else{"
    "if(['sol','nublado','chuva']"
    ".indexOf(g)<0)g='nublado';"
    "B.style.display='none';"
    "A.onerror=function(){reserva(A)};"
    "A.src=g+'.jpg';"
    "}"
    "</script></body></html>").encode("utf-8")


def _base_casa(cliente):
    """Base HTTP da casa (http://host:porta)."""
    url = str(getattr(cliente, "url", "") or "")
    if url.startswith("http"):
        return url.rstrip("/")
    host = str(getattr(cliente, "host", "") or "")
    esquema = str(getattr(cliente, "esquema", "")
                  or "http")
    porta = getattr(cliente, "porta_atual", 0)
    if host and porta:
        return "%s://%s:%d" % (esquema, host, porta)
    return "%s://%s" % (esquema, host) if host else ""


def _url_fundo(cliente, grupo):
    """image_url do descanso (v7.25.4):
    iframe+ caminho RELATIVO a origem atual.
    '/local/...' puro o WallPanel le como
    pasta de midia; URL com IP da LAN quebra
    fora de casa (tailnet). A pagina ajudante
    fundo.html carrega o jpg vizinho relativo,
    entao funciona LAN e tailnet igual."""
    return ("iframe+/local/descanso/"
            "fundo.html?g=%s" % grupo)


def _conferir_fundo_http(cliente, grupo,
                         verificador=None):
    """(status, erro): GET na imagem do fundo,
    so o status conta. Confessa se nao alcancar."""
    url = "%s/local/descanso/%s.jpg" % (
        _base_casa(cliente), grupo)
    try:
        if verificador is not None:
            return int(verificador(url)), ""
        transporte = getattr(cliente, "transporte",
                             None)
        if transporte is None:
            return 0, "sem transporte"
        status, _dados = transporte(
            "GET", url,
            str(getattr(cliente, "token", "") or ""),
            None, 10)
        return int(status or 0), ""
    except Exception as exc:
        return 0, type(exc).__name__


def atualizar_fundo_descanso(cliente, estados,
                             pasta=None,
                             transporte_ws=None):
    """Vigia leve (chamado na varredura da casa,
    ~3 min): se o grupo do tempo mudou, troca
    a imagem do descanso e grava no Diario.
    Sem mudanca = silencio total, sem escrita.
    Retorna texto curto ou ''."""
    try:
        estado = _ler_estado_descanso(pasta)
        if not estado.get("ativo") or \
                estado.get("fundo_ativo") is False:
            return ""
        # v7.25.6: rodizio de fotos da Yasmin
        # manda; clima nao sobrescreve.
        if estado.get("fundo_conjunto") == "yasmin":
            return ""
        alvo = estado.get("previsao_entidade")
        condicao = ""
        for item in estados or []:
            if not isinstance(item, dict):
                continue
            eid = str(item.get("entity_id") or "")
            if eid == alvo or (not alvo and
                               eid.startswith(
                                   "weather.")):
                condicao = str(
                    item.get("state") or "")
                alvo = eid
                break
        if not alvo:
            return ""
        grupo = grupo_fundo(condicao)
        config, codigo, _e = _ler_config(
            cliente, transporte_ws)
        if codigo or config is None:
            return ""
        atual = config.get("wallpanel")
        if not isinstance(atual, dict) or \
                not atual.get("enabled"):
            return ""
        # v7.25.4: mesmo grupo mas image_url no
        # formato velho (IP da LAN) = migra ja,
        # sem esperar o tempo mudar.
        if grupo == (estado.get("fundo_grupo")
                     or "") and \
                (not grupo or atual.get(
                    "image_url") ==
                 _url_fundo(cliente, grupo)):
            return ""
        if grupo:
            # Garante fundos + pagina ajudante na
            # casa antes de apontar pra ela.
            ok_f, _det = _instalar_fundos(
                cliente, pasta,
                conjunto=estado.get(
                    "fundo_conjunto") or "fotos")
            if not ok_f:
                ok_f, _det = _instalar_fundos(
                    cliente, pasta,
                    conjunto="reserva")
            if not ok_f:
                return ""
        antes = _copy.deepcopy(config)
        novo = _copy.deepcopy(config)
        novo["wallpanel"] = dict(novo["wallpanel"])
        if grupo:
            novo["wallpanel"]["show_images"] = True
            novo["wallpanel"]["image_url"] = \
                _url_fundo(cliente, grupo)
            novo["wallpanel"]["media_type"] = "image"
            novo["wallpanel"]["display_time"] = 3600
            novo["wallpanel"][
                "image_fit_landscape"] = "cover"
            novo["wallpanel"][
                "image_fit_portrait"] = "cover"
            novo["wallpanel"].pop("image_fit", None)
        else:
            novo["wallpanel"]["show_images"] = False
            novo["wallpanel"].pop("image_url", None)
        ok, _erro = _salvar_e_conferir(
            cliente, novo, antes, pasta,
            transporte_ws, "fundo do descanso",
            lambda relida: (
                (relida.get("wallpanel") or {}).get(
                    "image_url", "")
                == (_url_fundo(cliente, grupo)
                    if grupo else "")
                and relida.get("views")
                == antes.get("views")))
        if not ok:
            return ""
        estado.update({"fundo_grupo": grupo,
                       "fundo_condicao": condicao,
                       "previsao_entidade": alvo})
        _gravar(ARQUIVO_DESCANSO, estado, pasta)
        texto = (
            "Fundo do descanso trocado pra %s "
            "(tempo: %s), Senhor."
            % (grupo or "escuro liso", condicao))
        _diario_descanso(pasta, texto)
        return texto
    except Exception:
        return ""


def _config_descanso(segundos, entidade_tempo="",
                     grupo="", base_url=""):
    """Bloco wallpanel: relogio grande + data em
    portugues (+ previsao do tempo embaixo, se
    houver entidade real), fundo escuro, sem
    fotos (leve no servidor fraquinho). Cartao
    clock nativo do HA (type: clock, clock_size:
    large) ampliado por wp_style; data por
    markdown com template now() (sem depender de
    sensor.time)."""
    cartoes = [
        {"type": "clock",
         "clock_style": "digital",
         "clock_size": "large",
         "show_seconds": False,
         "time_format": "24",
         "wp_style": {
             "width": "70vw",
             # v7.15.17: relogio ~1,7x maior
             # (2.0->3.4 com previsao,
             # 2.6->4.2 sem), resto igual.
             "transform": "scale(%s)" % (
                 "3.4" if entidade_tempo
                 else "4.2"),
             "transform-origin": "center",
             "text-align": "center",
             "grid-row": "1",
             "grid-column": "1",
             "justify-self": "center",
             "align-self": "center",
             "margin-left": "auto",
             "margin-right": "auto",
             "margin-top": "7vh",
             "margin-bottom": (
                 "11vh" if entidade_tempo
                 else "20vh")}},
        {"type": "markdown",
         "content": (
             "## {{ ['segunda-feira',"
             "'terça-feira','quarta-feira',"
             "'quinta-feira','sexta-feira',"
             "'sábado','domingo']"
             "[now().weekday()] }}, "
             "{{ now().day }} de "
             "{{ ['janeiro','fevereiro',"
             "'março','abril','maio','junho',"
             "'julho','agosto','setembro',"
             "'outubro','novembro','dezembro']"
             "[now().month - 1] }} de "
             "{{ now().year }}"),
         "wp_style": {
             "width": "70vw",
             "text-align": "center",
             "grid-row": "2",
             "grid-column": "1",
             "justify-self": "center",
             "align-self": "center",
             "margin-left": "auto",
             "margin-right": "auto"}}]
    if entidade_tempo:
        cartoes.append(
            _cartao_previsao(entidade_tempo))
    return {
        "enabled": True,
        "idle_time": int(segundos),
        "hide_sidebar": True,
        "hide_toolbar": False,
        "fullscreen": False,
        "show_images": bool(grupo),
        # iframe+ relativo (v7.25.4): LAN e
        # tailnet; ver _url_fundo.
        "image_url": ("iframe+/local/descanso/"
                      "fundo.html?g=%s" % grupo)
        if grupo else "",
        "media_type": "image",
        "display_time": 3600,
        "image_fit_landscape": "cover",
        "image_fit_portrait": "cover",
        "show_progress_bar": False,
        "stop_screensaver_on_mouse_move": True,
        "stop_screensaver_on_mouse_click": True,
        "stop_screensaver_on_key_down": True,
        "screensaver_buttons": [],
        "badges": [],
        "cards": cartoes,
        "style": {
            # v7.15.17: tudo centralizado na
            # tela (horizontal e vertical).
            "wallpanel-screensaver-container": {
                "background-color": "#000000",
                "display": "flex",
                "align-items": "center",
                "justify-content": "center"},
            "wallpanel-screensaver-info-container": {
                "display": "flex",
                "align-items": "center",
                "justify-content": "center",
                "height": "100%",
                "width": "100%"},
            "wallpanel-screensaver-info-box": {
                "--wp-card-width": "80vw",
                "color": "#ffffff",
                "margin": "auto",
                "text-align": "center"},
            "wallpanel-screensaver-info-box-content": {
                "display": "grid",
                "justify-items": "center",
                "align-content": "center",
                "justify-content": "center",
                "text-align": "center",
                "--ha-card-background": "none",
                "--ha-card-box-shadow": "none",
                "--ha-card-border-width": "0px",
                "--primary-text-color": "#ffffff",
                "--secondary-text-color": "#dddddd"}},
        "_ultron": _MARCA_DESCANSO,
    }


def _baixar_wallpanel(baixador=None):
    """(texto_js, tamanho, sha256, erro). So da
    release oficial fixada; confere tamanho e
    marca do WallPanel antes de aceitar."""
    import hashlib as _hashlib
    if baixador is not None:
        dados = baixador(WALLPANEL_URL)
    else:
        import urllib.request as _urlreq
        pedido = _urlreq.Request(
            WALLPANEL_URL,
            headers={"User-Agent": "Ultron"})
        with _urlreq.urlopen(pedido,
                             timeout=30) as resp:
            dados = resp.read(3000000)
    if isinstance(dados, str):
        dados = dados.encode("utf-8")
    tamanho = len(dados or b"")
    if tamanho < 50000 or tamanho > 3000000:
        return "", tamanho, "", (
            "tamanho estranho (%d bytes)" % tamanho)
    texto = dados.decode("utf-8", "replace")
    if "wallpanel" not in texto.lower():
        return "", tamanho, "", (
            "o arquivo baixado nao parece o "
            "WallPanel")
    return texto, tamanho, _hashlib.sha256(
        dados).hexdigest(), ""


def _recurso_wallpanel(cliente, transporte_ws):
    """(estado, detalhe): garante o recurso
    Lovelace /local/wallpanel.js (module), sem
    duplicar (aceita o do HACS se ja existir)."""
    try:
        res = _ws(cliente, [{
            "id": 51, "type": "lovelace/resources"}],
            transporte_ws)
    except Exception as exc:
        return "indisponivel", type(exc).__name__
    codigo, erro = _erro_ws(res.get(51))
    if codigo:
        return "indisponivel", (erro or codigo)[:100]
    recursos = res[51].get("result") or []
    for rec in recursos:
        if not isinstance(rec, dict):
            continue
        url = str(rec.get("url") or "")
        caminho = url.split("?", 1)[0]
        if caminho.endswith("/wallpanel.js"):
            return "ja_estava", url
    try:
        res = _ws(cliente, [{
            "id": 52,
            "type": "lovelace/resources/create",
            "res_type": "module",
            "url": WALLPANEL_RECURSO}],
            transporte_ws)
    except Exception as exc:
        return "indisponivel", type(exc).__name__
    codigo, erro = _erro_ws(res.get(52))
    if codigo:
        if _eh_permissao(codigo, erro):
            return "permissao", ""
        return "indisponivel", (erro or codigo)[:100]
    # Confere relendo: exatamente um wallpanel.js.
    try:
        res = _ws(cliente, [{
            "id": 53, "type": "lovelace/resources"}],
            transporte_ws)
        recursos = res[53].get("result") or []
        achados = [
            r for r in recursos
            if isinstance(r, dict)
            and str(r.get("url") or "").split(
                "?", 1)[0].endswith("/wallpanel.js")]
        if len(achados) == 1 and \
                achados[0].get("type") in (
                    "module", None):
            return "criado", WALLPANEL_RECURSO
        return "indisponivel", (
            "releitura dos recursos nao conferiu")
    except Exception as exc:
        return "indisponivel", type(exc).__name__


def _ler_estado_descanso(pasta):
    try:
        with open(_caminho(ARQUIVO_DESCANSO, pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) \
            else {}
    except Exception:
        return {}


def _diario_descanso(pasta, resultado):
    try:
        import datetime as _dt
        caminho = _caminho("diario_ultron.json",
                           pasta)
        try:
            with open(caminho, encoding="utf-8") as f:
                diario = json.load(f)
            if not isinstance(diario, list):
                diario = []
        except Exception:
            diario = []
        novo_id = max([int(e.get("id") or 0)
                       for e in diario
                       if isinstance(e, dict)],
                      default=0) + 1
        diario.append({
            "id": novo_id,
            "quando": _dt.datetime.now(
            ).isoformat(timespec="seconds"),
            "acao": "descanso_relogio",
            "titulo": "Relógio de descanso da tela",
            "motivo": "Ordem do Senhor: relogio "
                      "grande em vez de apagar a "
                      "tela do servidor",
            "resultado": str(resultado)[:500],
            "detalhes": "", "origem": "regra",
            "desfazer": None, "desfeito": False,
            "importante": False, "bytes": 0})
        _gravar("diario_ultron.json",
                diario[-2000:], pasta)
    except Exception:
        pass


def configurar_descanso(cliente, pedido,
                        resumidas=None, pasta=None,
                        transporte_ws=None,
                        executor_ssh=None,
                        baixador=None,
                        instalador_js=None,
                        instalador_fundo=None):
    """Relogio de descanso no painel Casa do
    Duda, tirar, ou consulta. (ok, texto_curto).
    Confessa parte que falhar; nunca finge."""
    acao = (pedido or {}).get("acao") or ""
    if acao in ("descanso_yasmin",
                "descanso_clima"):
        # v7.25.6: pelo terminal fechado, sem
        # depender do token da casa.
        import terminal_casa as _term_y
        grupo_y = ("yasmin"
                   if acao == "descanso_yasmin"
                   else "nublado")
        ok_y, det_y = _term_y.aplicar_descanso_grupo(
            getattr(cliente, "host", ""),
            grupo_y, pasta=pasta,
            executor=executor_ssh)
        if not ok_y:
            return False, (
                "Não troquei o fundo do descanso, "
                "Senhor (%s) — nada fingi."
                % det_y)
        estado_y = _ler_estado_descanso(pasta)
        estado_y.update({
            "fundo_conjunto": (
                "yasmin" if grupo_y == "yasmin"
                else "fotos"),
            "fundo_ativo": True})
        _gravar(ARQUIVO_DESCANSO, estado_y, pasta)
        texto_y = (
            "Descanso com as fotos da Yasmin, "
            "Senhor — alternando a cada minuto "
            "atrás do relógio. Pra voltar ao "
            "clima: 'volta o fundo do clima no "
            "descanso'."
            if grupo_y == "yasmin" else
            "Descanso de volta ao fundo do "
            "clima, Senhor — sol, nublado ou "
            "chuva conforme o tempo.")
        _diario_descanso(pasta, texto_y)
        return True, texto_y
    config, codigo, erro_cfg = _ler_config(
        cliente, transporte_ws)
    if codigo or config is None:
        return False, (
            "Não consegui reler o painel Casa do "
            "Duda, Senhor (%s) — descanso não "
            "mexi." % (erro_cfg or codigo)[:100])
    atual = config.get("wallpanel")
    if not isinstance(atual, dict):
        atual = {}
    estado = _ler_estado_descanso(pasta)
    if acao == "descanso_consulta":
        if atual.get("enabled"):
            idle = atual.get("idle_time")
            com_prev = any(
                isinstance(c, dict)
                and c.get("type")
                == "weather-forecast"
                for c in (atual.get("cards")
                          or []))
            return True, (
                "O relógio de descanso tá ligado, "
                "Senhor: entra depois de %s sem "
                "mexer na tela do servidor%s e "
                "volta pro painel mexendo o mouse "
                "ou apertando uma tecla (conferido "
                "no painel). Pra tirar: 'tira o "
                "relógio de descanso'."
                % (_fmt_tempo_tela(
                    int(idle or 300)),
                   ", com a previsão do tempo "
                   "embaixo" if com_prev else ""))
        return True, (
            "O relógio de descanso tá desligado, "
            "Senhor. Diz 'coloca relógio de "
            "descanso na tela' que eu ponho "
            "(5 minutos sem mexer).")
    if acao == "descanso_fundo":
        ligar = bool((pedido or {}).get("ligar"))
        if not atual.get("enabled"):
            return False, (
                "O descanso tá desligado, Senhor "
                "— diz 'coloca relógio e previsão "
                "do tempo no descanso' que eu "
                "ponho relógio, previsão e fundo "
                "junto.")
        if not ligar:
            antes = _copy.deepcopy(config)
            novo = _copy.deepcopy(config)
            novo["wallpanel"] = dict(
                novo["wallpanel"])
            novo["wallpanel"]["show_images"] = False
            novo["wallpanel"].pop("image_url", None)
            ok, erro_s = _salvar_e_conferir(
                cliente, novo, antes, pasta,
                transporte_ws,
                "desligar fundo do descanso",
                lambda relida: not (
                    relida.get("wallpanel")
                    or {}).get("show_images")
                and relida.get("views")
                == antes.get("views"))
            if not ok:
                return False, erro_s
            estado.update({"fundo_ativo": False,
                           "fundo_grupo": ""})
            _gravar(ARQUIVO_DESCANSO, estado, pasta)
            texto = (
                "Fundo do descanso desligado, "
                "Senhor — escuro liso atrás do "
                "relógio, conferido relendo.")
            _diario_descanso(pasta, texto)
            return True, texto
        # Ligar: reaplica com fundo (mesmo idle).
        pedido = dict(pedido or {})
        pedido["acao"] = "descanso_relogio"
        pedido["previsao"] = True
        pedido["fundo"] = True
        try:
            pedido["segundos"] = int(
                atual.get("idle_time") or 300)
        except Exception:
            pedido["segundos"] = 300
        return configurar_descanso(
            cliente, pedido, resumidas=resumidas,
            pasta=pasta,
            transporte_ws=transporte_ws,
            executor_ssh=executor_ssh,
            baixador=baixador,
            instalador_js=instalador_js,
            instalador_fundo=instalador_fundo)
    if acao == "descanso_tirar_previsao":
        cartoes = atual.get("cards") or []
        alvo = estado.get("previsao_entidade")
        def _eh_prev(c):
            return isinstance(c, dict) and \
                c.get("type") == \
                "weather-forecast" and \
                (not alvo
                 or c.get("entity") == alvo)
        if not any(_eh_prev(c) for c in cartoes):
            estado.update({"previsao": False})
            _gravar(ARQUIVO_DESCANSO, estado,
                    pasta)
            return True, (
                "O descanso já tá sem previsão "
                "do tempo, Senhor — relógio como "
                "estava.")
        antes = _copy.deepcopy(config)
        novo = _copy.deepcopy(config)
        novo["wallpanel"] = dict(novo["wallpanel"])
        novo["wallpanel"]["cards"] = [
            c for c in cartoes if not _eh_prev(c)]
        ok, erro_s = _salvar_e_conferir(
            cliente, novo, antes, pasta,
            transporte_ws,
            "tirar previsao do descanso",
            lambda relida: not any(
                _eh_prev(c) for c in (
                    (relida.get("wallpanel")
                     or {}).get("cards") or []))
            and (relida.get("wallpanel")
                 or {}).get("enabled")
            == atual.get("enabled")
            and relida.get("views")
            == antes.get("views"))
        if not ok:
            return False, erro_s
        estado.update({"previsao": False,
                       "previsao_entidade": ""})
        _gravar(ARQUIVO_DESCANSO, estado, pasta)
        texto = (
            "Tirei só a previsão do tempo do "
            "descanso, Senhor — relógio e data "
            "ficam, conferido relendo o painel.")
        _diario_descanso(pasta, texto)
        return True, texto
    if acao == "descanso_tirar":
        if not atual.get("enabled") and \
                not estado.get("ativo"):
            return True, (
                "O relógio de descanso já tá "
                "desligado, Senhor — nada tirei.")
        antes = _copy.deepcopy(config)
        novo = _copy.deepcopy(config)
        if isinstance(novo.get("wallpanel"), dict):
            novo["wallpanel"] = dict(
                novo["wallpanel"])
            novo["wallpanel"]["enabled"] = False
            novo["wallpanel"]["idle_time"] = 0
        ok, erro_s = _salvar_e_conferir(
            cliente, novo, antes, pasta,
            transporte_ws, "tirar relogio de "
            "descanso",
            lambda relida: not (
                relida.get("wallpanel") or {}
            ).get("enabled")
            and relida.get("views")
            == antes.get("views"))
        if not ok:
            return False, erro_s
        voltar = estado.get("timeout_anterior")
        try:
            voltar = int(voltar)
        except Exception:
            voltar = 300
        if voltar <= 0:
            voltar = 300
        _ok_t, texto_t = configurar_tela_timeout(
            cliente,
            {"acao": "tela_timeout",
             "segundos": voltar},
            pasta=pasta,
            transporte_ws=transporte_ws,
            executor_ssh=executor_ssh)
        estado.update({"ativo": False})
        _gravar(ARQUIVO_DESCANSO, estado, pasta)
        texto = (
            "Tirei o relógio de descanso, Senhor — "
            "painel conferido relendo. A tela "
            "volta a escurecer depois de %s sem "
            "uso." % _fmt_tempo_tela(voltar))
        if not _ok_t:
            texto += (" Mas o tempo da tela não "
                      "confirmei: " + texto_t)
        _diario_descanso(pasta, texto)
        return True, texto
    # Colocar / configurar.
    if (pedido or {}).get("manter_idle") \
            and atual.get("enabled"):
        # Aumentar/centralizar: mantem o tempo
        # que ja estava (ex.: teste 15 s).
        try:
            pedido = dict(pedido or {})
            pedido["segundos"] = int(
                atual.get("idle_time") or 300)
        except Exception:
            pass
    try:
        segundos = int((pedido or {}).get(
            "segundos") or 300)
    except Exception:
        segundos = 300
    if segundos < 10 or segundos > 4 * 3600:
        return False, (
            "Esse tempo eu não ponho, Senhor: o "
            "mínimo é 10 segundos (bom pra "
            "testar) e o máximo 4 horas. O "
            "normal é 5 minutos.")
    # 1) wallpanel.js na casa (oficial, hash).
    try:
        js, tamanho, sha, erro_dl = \
            _baixar_wallpanel(baixador)
    except Exception as exc:
        js, tamanho, sha, erro_dl = (
            "", 0, "", type(exc).__name__)
    if erro_dl:
        return False, (
            "Não baixei o descanso da fonte "
            "oficial, Senhor (%s) — nada mudei "
            "na casa. Confere a internet do PC "
            "e pede de novo." % erro_dl)
    if instalador_js is not None:
        ok_js, detalhe_js = instalador_js(
            cliente, js, sha, pasta, executor_ssh)
    else:
        import terminal_casa as _term
        ok_js, detalhe_js = \
            _term.instalar_wallpanel_js(
                cliente.host, js, sha,
                pasta=pasta, executor=executor_ssh)
    if not ok_js:
        return False, (
            "Baixei o descanso oficial (%s, %d "
            "bytes), Senhor, mas não consegui "
            "pôr o arquivo na casa: %s. Painel "
            "não mexi."
            % (WALLPANEL_VERSAO, tamanho,
               detalhe_js))
    # 2) Recurso Lovelace (sem duplicar).
    estado_rec, detalhe_rec = _recurso_wallpanel(
        cliente, transporte_ws)
    if estado_rec == "permissao":
        return False, (
            "Pus o arquivo do descanso na casa, "
            "Senhor, mas registrar o recurso "
            "exige admin: " + _TEXTO_PERMISSAO)
    if estado_rec == "indisponivel":
        return False, (
            "Pus o arquivo do descanso na casa, "
            "Senhor, mas não registrei o recurso "
            "no painel (%s) — relógio ainda não "
            "entra. Pede de novo que eu tento "
            "só essa parte." % detalhe_rec)
    # 3) Bloco wallpanel no dashboard, views e
    # cartoes preservados exatamente.
    # Previsao: pedido explicito manda; comando
    # normal inclui se houver entidade real e o
    # Senhor nao tiver tirado a previsao antes.
    quer_previsao = (pedido or {}).get("previsao")
    if quer_previsao is None:
        quer_previsao = estado.get(
            "previsao") is not False
    entidade_tempo, nome_tempo = "", ""
    condicao_tempo, leu_tempo = "", True
    if quer_previsao:
        (entidade_tempo, nome_tempo,
         condicao_tempo, leu_tempo) = \
            _achar_entidade_tempo(
                resumidas, cliente)
    quer_fundo = (pedido or {}).get("fundo")
    if quer_fundo is None:
        quer_fundo = estado.get(
            "fundo_ativo") is not False
    grupo = ""
    erro_fundo = ""
    conjunto = (pedido or {}).get(
        "fundo_conjunto") or estado.get(
        "fundo_conjunto") or "fotos"
    if conjunto not in CONJUNTOS_FUNDO:
        conjunto = "fotos"
    voltou_reserva = ""
    status_fundo = 0
    erro_http_fundo = ""
    if quer_fundo and entidade_tempo:
        grupo = grupo_fundo(condicao_tempo)
        if grupo:
            # Fotos primeiro; se instalar/hash/
            # HTTP falhar, volta pros fundos que
            # ja funcionavam (ordem 17/12 19:57).
            ok_f, detalhe_f = _instalar_fundos(
                cliente, pasta, executor_ssh,
                instalador_fundo,
                conjunto=conjunto)
            if ok_f:
                status_fundo, erro_http_fundo = \
                    _conferir_fundo_http(
                        cliente, grupo,
                        (pedido or {}).get(
                            "verificador_fundo"))
                if status_fundo != 200:
                    ok_f = False
                    detalhe_f = (
                        "imagem nao respondeu "
                        "(status %s%s)"
                        % (status_fundo
                           or "sem resposta",
                           ", " + erro_http_fundo
                           if erro_http_fundo
                           else ""))
            if not ok_f and conjunto == "fotos":
                ok_r, detalhe_r = \
                    _instalar_fundos(
                        cliente, pasta,
                        executor_ssh,
                        instalador_fundo,
                        conjunto="reserva")
                if ok_r:
                    status_fundo, \
                        erro_http_fundo = \
                        _conferir_fundo_http(
                            cliente, grupo,
                            (pedido or {}).get(
                                "verificador_fundo"))
                    ok_r = status_fundo == 200
                    if not ok_r:
                        detalhe_r = (
                            "imagem da reserva "
                            "nao respondeu "
                            "(status %s)"
                            % (status_fundo
                               or "sem resposta"))
                if ok_r:
                    conjunto = "reserva"
                    voltou_reserva = detalhe_f
                else:
                    erro_fundo = (
                        "%s; reserva tambem nao: "
                        "%s" % (detalhe_f,
                                detalhe_r))
                    grupo = ""
            elif not ok_f:
                erro_fundo = detalhe_f
                grupo = ""
    antes = _copy.deepcopy(config)
    novo = _copy.deepcopy(config)
    bloco = _config_descanso(
        segundos, entidade_tempo, grupo,
        base_url=_base_casa(cliente))
    if not grupo:
        bloco.pop("image_url", None)
    if isinstance(novo.get("wallpanel"), dict):
        # Preserva chaves que o Senhor ja tinha
        # (perfis etc.); as do relogio mandam.
        preservado = {
            k: v for k, v in
            novo["wallpanel"].items()
            if k not in bloco
            and k not in ("image_url",
                          "image_fit")}
        preservado.update(bloco)
        bloco = preservado
    novo["wallpanel"] = bloco
    ok, erro_s = _salvar_e_conferir(
        cliente, novo, antes, pasta,
        transporte_ws, "relogio de descanso",
        lambda relida: (
            (relida.get("wallpanel") or {}).get(
                "enabled") is True
            and int((relida.get("wallpanel")
                     or {}).get("idle_time") or 0)
            == segundos
            and (not entidade_tempo or any(
                isinstance(c, dict)
                and c.get("type")
                == "weather-forecast"
                and c.get("entity")
                == entidade_tempo
                for c in ((relida.get(
                    "wallpanel") or {}).get(
                        "cards") or [])))
            and relida.get("views")
            == antes.get("views")))
    if not ok:
        return False, erro_s
    # 4) Tela nao apaga por cima do relogio:
    # screen_timeout 0, guardando o anterior.
    anterior = estado.get("timeout_anterior")
    slug, _c, _e = _achar_app_quiosque(
        cliente, transporte_ws)
    if slug:
        opcoes, _c2, _e2 = _opcoes_quiosque(
            cliente, transporte_ws, slug)
        if opcoes is not None:
            try:
                atual_timeout = int(opcoes.get(
                    "screen_timeout") or 0)
            except Exception:
                atual_timeout = -1
            if atual_timeout > 0:
                anterior = atual_timeout
    if anterior is None:
        anterior = 300
    _ok_t, texto_t = configurar_tela_timeout(
        cliente,
        {"acao": "tela_timeout", "segundos": 0},
        pasta=pasta, transporte_ws=transporte_ws,
        executor_ssh=executor_ssh)
    _gravar(ARQUIVO_DESCANSO, {
        "ativo": True,
        "segundos": segundos,
        "previsao": bool(entidade_tempo)
        if quer_previsao else False,
        "previsao_entidade": entidade_tempo,
        "fundo_ativo": bool(quer_fundo
                            and entidade_tempo),
        "fundo_grupo": grupo,
        "fundo_conjunto": conjunto,
        "fundo_condicao": condicao_tempo,
        "timeout_anterior": int(anterior),
        "wallpanel_versao": WALLPANEL_VERSAO,
        "wallpanel_bytes": tamanho,
        "wallpanel_sha256": sha,
        "recurso": detalhe_rec,
    }, pasta)
    texto = (
        "Pronto, Senhor: relógio grande de "
        "descanso depois de %s sem mexer na "
        "tela do servidor, fundo escuro%s, e "
        "mexendo o mouse ou apertando uma "
        "tecla volta o painel. Conferi "
        "relendo o painel e o recurso; a tela "
        "não apaga mais por cima dele."
        % (_fmt_tempo_tela(segundos),
           ", com a previsão do tempo embaixo "
           "(%s)" % nome_tempo
           if entidade_tempo else ""))
    if grupo:
        texto += (
            " O fundo muda com o tempo: "
            "agora %s (%s), imagem conferida "
            "na casa; sol, nublado ou chuva, "
            "troco sozinho."
            % (grupo, condicao_tempo))
        if voltou_reserva:
            texto += (
                " Suas fotos não entraram "
                "(%s), então voltei pros fundos "
                "que já funcionavam, Senhor — "
                "pra tentar as fotos de novo "
                "diz 'usa minhas fotos no "
                "descanso'." % voltou_reserva)
        elif conjunto == "reserva":
            texto += (
                " Fundos antigos em uso, "
                "Senhor — pra tentar suas "
                "fotos diz 'usa minhas fotos "
                "no descanso'.")
    elif erro_fundo:
        texto += (
            " Só o fundo que muda com o tempo "
            "não entrou: %s — ficou escuro "
            "liso." % erro_fundo)
    if quer_previsao and not entidade_tempo:
        if leu_tempo:
            texto += (
                " Só a previsão não entrou: não "
                "achei entidade de tempo na casa "
                "e não invento. Pra ter, no "
                "celular: Configurações → "
                "Dispositivos e serviços → "
                "Adicionar integração → Met.no "
                "(grátis, sem chave); aí pede "
                "'coloca relógio e previsão do "
                "tempo no descanso' que eu ponho.")
        else:
            texto += (
                " Só a previsão não confirmei: "
                "não consegui ler as entidades "
                "da casa agora — pede de novo "
                "que eu tento só essa parte.")
    if not _ok_t:
        texto += (
            " Só não confirmei desligar o "
            "apagar-da-tela: " + texto_t)
    texto += (
        " Se o relógio não aparecer, me manda "
        "foto da tela que eu confiro — o "
        "navegador do quiosque ainda não foi "
        "provado com ele.")
    _diario_descanso(pasta, texto)
    return True, texto
