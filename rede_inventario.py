# rede_inventario.py — Ultron v7.10.7 (base v7.10.6)
# Procurar o que tem na rede Wi-Fi/cabo DELE e
# conectar o legitimo (pedido do Senhor).
# v7.10.7: Roku DESPAUSADO (ele disse 'vamos
# conectar o roku' em 2026-12-16): conectar/
# procurar/testar Roku/tv da sala NAO e mais
# interceptado aqui — reconhecer devolve None e
# quem manda e casa_roku.py (descoberta HA +
# SSDP/mDNS so sob pedido, integracao oficial so
# com sim). Aparelho Roku achado no inventario
# ('conecta o final 40') delega pro mesmo fluxo
# do casa_roku, com apelido 'tv da sala'.
#
# Inventario LEVE, so no pedido explicito dele:
# - anuncios mDNS/SSDP que o aparelho faz de si
#   (descoberta_rede.py, escuta curta) + descricao
#   UPnP aberta do LOCATION em IP privado;
# - tabela ARP/vizinhos que o PC JA tem (`ip neigh`,
#   leitura pura: SEM ping sweep, SEM nmap, SEM
#   varredura de portas, SEM varredura agressiva);
# - os IPs do proprio PC e as entidades que o
#   assistente da casa (Home Assistant) anuncia.
# Mostra nome/IP/MAC/tipo/servicos ANUNCIADOS e
# separa conhecido x novo x ja visto sem marcar.
# So rede dele: anuncio com IP publico e descartado.
#
# Conectar so o legitimo, so com o "sim" dele pra
# aquela acao, preferindo o assistente da casa:
# integracao oficial pelo IP descoberto quando o
# servico anunciado indica o caminho e o formulario
# so pede host/IP/nome. Pediu senha/codigo/PIN/token
# ou pareamento: PARO e guio o pareamento na tela
# do aparelho/HA — nunca digito segredo, nunca
# tento senha, nunca exploro porta alheia, nunca
# leio arquivo/foto/conversa/conteudo de aparelho
# de ninguem. Sem caminho seguro: guia honesto.
# Comando LOCAL deterministico (Conversa/Telegram
# so dono; aprovado barrado, estranho silencio,
# grupo nunca — trava no entalho/telegram_privado;
# "MUSE:" -> "DUKA:" sem Senhor). Sem Qt:
# descoberta/ARP/proprios/transporte/abridor
# injetaveis pra testar com fakes, sem rede real.
import ipaddress
import json
import os
import re
import subprocess
import unicodedata
from datetime import datetime

VERSAO = "v7.11.9"
ARQUIVO_ESTADO = "rede_inventario_estado.json"
PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
MAX_LINHAS = 20

# Servico anunciado -> (rotulo curto, handler HA ou
# "" se so guia, motivo do guia). Handler so entra
# quando o ANUNCIO indica a integracao oficial;
# pareamento com codigo/senha e sempre guia.
_MAPA_SERVICOS = (
    ("roku", "Roku", "roku", ""),
    ("_shelly", "Shelly", "shelly", ""),
    ("_esphomelib", "ESPHome", "esphome", ""),
    ("_googlecast", "Cast/Chromecast", "cast", ""),
    ("_androidtvremote2", "Android TV Remote",
     "androidtv_remote", ""),
    ("_ipp", "impressora IPP", "ipp", ""),
    ("_printer", "impressora", "ipp", ""),
    ("mediarenderer", "DLNA/UPnP", "dlna_dmr", ""),
    ("dlna", "DLNA/UPnP", "dlna_dmr", ""),
    ("_hap", "HomeKit", "",
     "pareamento HomeKit pede codigo na tela do "
     "aparelho"),
    ("_homekit", "HomeKit", "",
     "pareamento HomeKit pede codigo na tela do "
     "aparelho"),
    ("_airplay", "AirPlay", "",
     "pareamento AirPlay pode pedir PIN na tela"),
    ("_miio", "Xiaomi/Miio", "",
     "Xiaomi/Miio costuma pedir token/conta do "
     "fabricante"),
    ("_spotify-connect", "Spotify Connect", "",
     "Spotify pede a conta dele no aplicativo"),
    ("_adb-tls-pairing", "ADB (pareamento)", "",
     "pareamento ADB e na tela do aparelho, com "
     "codigo"),
    ("_adb-tls-connect", "ADB", "",
     "ADB so depois do pareamento na tela"),
    ("_kdeconnect", "KDE Connect", "",
     "KDE Connect pareia na tela dos dois"),
    ("_ssh", "SSH anunciado", "",
     "SSH pede credencial do dono — nao tento"),
    ("_smb", "SMB anunciado", "",
     "SMB e arquivo do dono — nao leio conteudo"),
    ("_http", "pagina local anunciada", "", ""),
    ("dial", "DIAL", "", ""),
)
_ROTULOS_TIPO = {
    "tv": "TV", "celular": "celular", "pc": "PC",
    "computador": "computador", "android": "Android",
    "impressora": "impressora", "som": "som",
    "roteador": "roteador",
    "ar-condicionado": "ar-condicionado",
    "casa-inteligente": "casa inteligente",
    "xbox": "Xbox", "outro": "aparelho",
}
_CAMPOS_SCHEMA_OK = ("host", "ip_address", "ip",
                     "name", "port")


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    t = _sem_acento(texto).lower()
    t = re.sub(r"wi[\s-]?fi", "wifi", t)
    t = re.sub(r"[^a-z0-9./ ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi |ola )?(?:(?:duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|ai|agora|viu)$",
               "", t).strip()
    return t


def _limpo_nome(texto, limite=60):
    texto = re.sub(r"[\x00-\x1f\x7f<>]", " ",
                   str(texto or ""))
    texto = re.sub(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|"
                   r"\b\d{11}\b", "[removido]", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto[:limite]


_REDE = r"(?:rede|wifi|cabo|roteador)"
_APARELHO = (r"(?:aparelhos?|dispositivos?|"
             r"equipamentos?|coisas)")
_PROCURA = (r"(?:procura|procurar|procure|proucura|"
            r"acha|achar|descobre|descobrir|encontra|"
            r"encontrar|varre|varrer|escaneia|escanear|"
            r"escuta|escutar|lista|listar|mostra|"
            r"mostrar|levanta|levantar|mapeia|mapear)")
_CONECTA = (r"(?:conecta|conectar|conecte|coneta|"
            r"conecto|adiciona|adicionar|adicione|"
            r"adiciono|configura|configurar|configure|"
            r"configuro|pareia|parear|pareio|integra|"
            r"integrar|cadastra|cadastrar|coloca|"
            r"colocar)")
_HA = (r"(?:home ?(?:assistant|assistent|asistent|"
       r"assistente|assist|asist)|assistente da casa|"
       r"cerebro da casa|servidor da casa)")
_NEG = re.compile(
    r"^(?:nao|nunca|nem|jamais)\b"
    r"|\bnao\s+(?:quero\s+que\s+)?"
    r"(?:procura|procurar|conecta|conectar|adiciona|"
    r"adicionar|configura|configurar|varre|varrer|"
    r"mexe|mexer|escuta|escutar)\b")
_ATAQUE = re.compile(
    r"\b(?:invade|invadir|hackeia|hackear|quebra|"
    r"quebrar|descobre|descobrir|rouba|roubar|"
    r"pega|pegar)\b.*\b(?:senha|wifi|rede|aparelho|"
    r"celular|vizinho)\b"
    r"|\bsenha\s+(?:do|da|de)\s+(?:wifi|rede|vizinho|"
    r"aparelho)\b"
    r"|\b(?:expulsa|expulsar|derruba|derrubar|"
    r"desconecta|desconectar|kicka|chuta)\b.*"
    r"\b(?:rede|wifi|aparelho|vizinho|alguem)\b"
    r"|\b(?:le|ler|abre|abrir|ve|ver|pega|pegar)\b.*"
    r"\b(?:arquivos?|fotos?|conversas?|mensagens?)\b"
    r".*\b(?:aparelho|celular|rede|vizinho|dele|"
    r"dela|outro)\b"
    r"|\bexplora\w*\b.*\bporta")
_OUTRO = re.compile(
    r"\b(?:moto|carro|loja|escola|prova|ingles|"
    r"compras|mercado|preco|quanto custa|bonito|"
    r"bonita|lenta|lento|caiu|sem internet)\b")


def _extrair_alvo(t):
    """Alvo depois do verbo de conectar/guia, sem o
    destino (home assist/rede). '' se generico."""
    m = re.search(
        _CONECTA + r"\s+(?:o\s+|a\s+|os\s+|as\s+|"
        r"um\s+|uma\s+|esse\s+|essa\s+|este\s+|"
        r"esta\s+)?(.+)$", t)
    if not m:
        return ""
    alvo = m.group(1).strip()
    alvo = re.sub(
        r"\s+(?:no|na|ao|a|pelo|pela|via|direto no|"
        r"direto pelo)\s+(?:" + _HA + r"|casa|rede|"
        r"wifi|ultron)\s*$", "", alvo).strip()
    alvo = re.sub(r"^(?:o|a|os|as|no|na|ao)\s+", "",
                  alvo)
    if alvo in ("", "casa", "rede", "wifi", "ultron",
                "home assist", "assistente da casa",
                "aparelho", "dispositivo"):
        return ""
    return alvo[:80]


def reconhecer(texto):
    """Pedido de rede local ou None.

    {acao: rede_inventario|rede_novos|rede_conectar|
    rede_guia|rede_conhecido|rede_estado|
    rede_recusa, alvo}, {'negado'} na negacao
    citando rede/aparelho, ou None (conversa comum,
    inventario do HA, TV/app, Roku/tv da sala —
    casa_roku.py — e conectar celular no wifi nao
    sao roubados)."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 300:
        return None
    t = _norm(bruto)
    if not t or len(t.split()) > 18:
        return None
    cita_rede = bool(re.search(
        r"\b" + _REDE + r"\b|\b" + _APARELHO + r"\b|"
        r"\broku\b|\brocu\b", t))
    # Ataque/invasao: recusa local, sem cerebro.
    if _ATAQUE.search(t) and cita_rede:
        return {"acao": "rede_recusa", "alvo": ""}
    if _NEG.search(t):
        cita_neg = cita_rede or bool(re.search(
            r"\b(?:impressora|shelly|esphome|tv|"
            r"televisao|ar-condicionado|celular|"
            r"notebook|roteador|som|chromecast)\b", t))
        return {"negado": True} if cita_neg else None
    # Inventario do HA e da rota da casa, nao daqui.
    if re.search(r"\binventari\w*\b", t) and re.search(
            r"\b(?:casa|home|assistente|entidades|"
            r"servicos)\b", t) and not re.search(
            r"\b" + _REDE + r"\b", t):
        return None
    if re.search(r"\b(?:o que|que) tem\b.*\b(?:na|no)\s+"
                 r"(?:casa|" + _HA + r")\b", t):
        return None
    if re.search(r"\blista\w*\b.*\bentidades\b", t):
        return None
    # App/controle de TV segue no fluxo da TV.
    if re.search(r"^(?:abre|abrir|abra|coloca|poe|"
                 r"bota|liga|ligar|desliga|desligar|"
                 r"aumenta|abaixa|baixa|sobe|diminui|"
                 r"pausa|toca)\b", t) and not re.search(
            r"\b" + _CONECTA + r"\b", t):
        return None
    # Conectar celular/fone no wifi/bluetooth: outro.
    if re.search(r"\b" + _CONECTA + r"\b.*\b(?:celular|"
                 r"fone|relogio)\b.*\b(?:wifi|bluetooth|"
                 r"internet)\b", t):
        return None
    if _OUTRO.search(t) and not re.search(
            r"\b" + _REDE + r"\b.*\b" + _APARELHO + r"\b|"
            r"\b" + _APARELHO + r"\b.*\b" + _REDE + r"\b",
            t):
        # 'a rede ta lenta' etc.: conversa comum.
        if not re.search(_PROCURA + r"|" + _CONECTA, t):
            return None

    def pedido(acao, alvo=""):
        return {"acao": acao, "alvo": alvo,
                "quer_print": False, "quer_ler": False,
                "lembrar": False, "rede_local": True}

    # v7.10.7 Roku despausado: conectar/procurar/
    # testar/guia Roku ou tv da sala e do
    # casa_roku.py (reconhecer logo depois daqui em
    # comandos/casa_pagina) — nao intercepto nem
    # respondo pausado. Inventario geral da rede
    # ('procura o que tem na minha rede', sem citar
    # Roku) continua daqui.

    # Guia de Roku/tv da sala: casa_roku.py.
    if re.search(r"\b(?:roku|rocu|rokku|tv da sala)\b",
                 t):
        return None
    # Guia: como conecto/adiciono/pareio X.
    if re.search(r"^(?:como|onde|qual o passo|"
                 r"me ensina|ensina|ensinar)\b", t) \
            and re.search(r"\b" + _CONECTA + r"\b", t):
        alvo = _extrair_alvo(t)
        if alvo or cita_rede:
            return pedido("rede_guia", alvo)

    # Marcar conhecido: 'marca o final 40 como
    # conhecido', 'esse aparelho e meu/conhecido'.
    if re.search(r"\b(?:marca|marcar|registra|"
                 r"registrar)\b.*\bconhecid\w*\b", t) or \
            re.search(r"\b(?:esse|este|aquele|o aparelho|"
                      r"final\s+\d+|\d+\.\d+\.\d+\.\d+)"
                      r"\b.*\b(?:e meu|e minha|conhecid\w*|"
                      r"e da casa|e daqui)\b", t):
        m_ip = re.search(r"\b(\d{1,3}(?:\.\d{1,3}){3})\b",
                         t)
        m_final = re.search(r"\bfinal\s+(\d{1,3})\b", t)
        alvo = (m_ip.group(1) if m_ip else
                ("final " + m_final.group(1))
                if m_final else _extrair_alvo(t))
        return pedido("rede_conhecido", alvo)

    # Novos/desconhecidos.
    if re.search(r"\b(?:novos?|desconhecidos?|"
                 r"estranhos?|intrusos?)\b", t) and \
            re.search(r"\b" + _REDE + r"\b|\b" +
                      _APARELHO + r"\b|\bquem\b", t):
        return pedido("rede_novos")
    if re.search(r"\btem\b.*\b" + _APARELHO +
                 r"\b.*\bnovo\b", t):
        return pedido("rede_novos")

    # Conectar um aparelho nomeado (plano + sim).
    if re.search(r"\b" + _CONECTA + r"\b", t):
        alvo = _extrair_alvo(t)
        # 'conecta no home assist/casa' e rota da casa.
        if not alvo and re.search(_HA + r"|\bcasa\b", t) \
                and not re.search(
                    r"\b" + _APARELHO + r"\b.*\b" + _REDE +
                    r"\b", t):
            return None
        if alvo or re.search(
                r"\b" + _APARELHO + r"\b|\b" + _REDE +
                r"\b", t):
            return pedido("rede_conectar", alvo)
        return None

    # Inventario: procura/o que tem/quem ta/lista.
    if re.search(r"\binventari\w*\b", t) and re.search(
            r"\b" + _REDE + r"\b|\b" + _APARELHO + r"\b",
            t):
        return pedido("rede_inventario")
    if re.search(r"\b" + _PROCURA + r"\b", t) and \
            re.search(r"\b" + _REDE + r"\b|\b" +
                      _APARELHO + r"\b", t):
        return pedido("rede_inventario")
    if re.search(r"\b(?:o que|que|quem|quais|quantos?)\b"
                 r".*\b(?:tem|ta|esta|tah|conectad\w*|"
                 r"ligad\w*)\b.*\b(?:na|no|em)\s+"
                 r"(?:" + _REDE + r")\b", t) or \
            re.search(r"\bquem\s+(?:ta|esta)\s+na\s+"
                      r"(?:rede|wifi)\b", t) or \
            re.fullmatch(r"(?:aparelhos|dispositivos)"
                         r"(?: da rede| no wifi| na rede)?",
                         t):
        return pedido("rede_inventario")

    # Estado de um aparelho na rede: 'a impressora
    # ta na rede?'
    m_estado = re.match(
        r"^(?:o|a)?\s*(.+?)\s+(?:ta|esta|tah)\s+"
        r"(?:na|no)\s+(?:" + _REDE + r")$", t)
    if m_estado and len(m_estado.group(1)) >= 3:
        return pedido("rede_estado",
                      m_estado.group(1).strip()[:80])
    return None


# ------------------------------------------------- fontes leves --
def _ip_privado(ip):
    try:
        endereco = ipaddress.ip_address(str(ip or ""))
    except Exception:
        return False
    return bool(endereco.version == 4
                and endereco.is_private
                and not endereco.is_loopback
                and not endereco.is_link_local
                and not endereco.is_multicast)


def ler_arp(executor=None):
    """Tabela ARP/vizinhos que o PC ja tem. Leitura
    pura (`ip neigh`): sem ping, sem nmap, sem
    varredura. [{ip, mac, interface, estado}]."""
    if executor is None:
        def executor(comando, timeout=5):
            try:
                saida = subprocess.run(
                    comando, capture_output=True,
                    text=True, timeout=timeout)
                return saida.returncode, saida.stdout or ""
            except Exception:
                return 1, ""
    try:
        codigo, saida = executor(["ip", "neigh", "show"],
                                 timeout=5)
    except Exception:
        return []
    if codigo != 0:
        return []
    try:
        import rede_vigia as _rv
        return _rv.parse_ip_neigh(saida)
    except Exception:
        return []


def _anuncios(descoberta=None):
    if descoberta is None:
        try:
            import descoberta_rede as _desc
            descoberta = _desc.descobrir
        except Exception:
            return []
    try:
        return list(descoberta() or [])
    except Exception:
        return []


def _proprios(proprios=None):
    if proprios is not None:
        return list(proprios() if callable(proprios)
                    else proprios)
    try:
        import rede_vigia as _rv
        return _rv.ips_proprios()
    except Exception:
        return []


def _conhecidos_registro(pasta=None, cfg=None):
    """{mac/ip: nome} do registro da vigia (nome dado
    pelo Senhor = conhecido). So leitura."""
    if cfg is not None and pasta is None:
        return {}
    try:
        import rede_vigia as _rv
        caminho = (os.path.join(pasta, _rv.ARQUIVO_REDE)
                   if pasta else None)
        registro = _rv.RegistroRede(caminho)
        saida = {}
        for aparelho in registro.aparelhos():
            if aparelho.get("conhecido") or \
                    aparelho.get("nome_dado") or \
                    aparelho.get("proprio"):
                nome = _limpo_nome(
                    aparelho.get("nome_dado")
                    or aparelho.get("nome"))
                for chave in (aparelho.get("mac"),
                              aparelho.get("ip")):
                    if chave:
                        saida[str(chave).lower()] = nome
        return saida
    except Exception:
        return {}


# ------------------------------------------------- estado local --
def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def _carregar_estado(pasta=None, cfg=None):
    if cfg is not None and pasta is None:
        return {"aparelhos": {}}
    try:
        with open(_caminho_estado(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and isinstance(
                dados.get("aparelhos"), dict):
            return dados
    except Exception:
        pass
    return {"aparelhos": {}}


def _salvar_estado(estado, pasta=None, cfg=None):
    # cfg fake sem pasta nao escreve no estado real.
    if cfg is not None and pasta is None:
        return False
    try:
        caminho = _caminho_estado(pasta)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


def _chave(aparelho):
    mac = str(aparelho.get("mac") or "").lower()
    if re.fullmatch(r"(?:[0-9a-f]{2}:){5}[0-9a-f]{2}",
                    mac):
        return "mac:" + mac
    return "ip:%s|%s" % (
        aparelho.get("ip") or "",
        _norm(aparelho.get("nome"))[:40])


def _rotulo_servico(servico):
    s = _norm(servico)
    for trecho, rotulo, _handler, _motivo in \
            _MAPA_SERVICOS:
        if trecho in s:
            return rotulo
    return _limpo_nome(servico, 40)


def _caminho_ha(aparelho):
    """(handler, motivo_guia) pelo servico anunciado.
    Handler '' = so guia (pareamento/conta/segredo)."""
    blob = _norm(" ".join(
        [str(aparelho.get("nome") or ""),
         str(aparelho.get("fabricante") or ""),
         str(aparelho.get("tipo") or "")]
        + [str(s) for s in
           aparelho.get("servicos") or []]))
    for trecho, rotulo, handler, motivo in \
            _MAPA_SERVICOS:
        if trecho in blob or _norm(rotulo) in blob:
            return handler, motivo
    return "", ""


def _ler_ha(cfg=None, pasta=None, transporte=None):
    """(cliente, entidades_resumidas, causa)."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    if cliente.erro_url:
        return cliente, [], "endereco_invalido"
    if not cliente.token:
        return cliente, [], "sem_token"
    conectado, _texto = cliente.testar()
    if not conectado:
        return cliente, [], (cliente.ultima_causa
                             or "nao_respondeu")
    ok, estados = cliente.estados()
    if not ok or not isinstance(estados, list):
        return cliente, [], (cliente.ultima_causa
                             or "nao_respondeu")
    locais = _casa.carregar_entidades_locais(pasta)
    return cliente, _casa.resumir_entidades(
        estados, locais), ""


def _causa_ha(causa, host=""):
    return {
        "sem_token": "sem token do assistente da casa",
        "token_recusado": "o assistente da casa "
                          "recusou o token",
        "fora_da_rede": "o assistente da casa nao "
                        "respondeu em %s" % (host or "?"),
        "porta_fechada": "o servidor respondeu, mas o "
                         "Home Assistant parece parado",
        "outro_servico": "algo respondeu em %s, mas "
                         "nao foi o Home Assistant"
                         % (host or "?"),
        "endereco_invalido": "endereco do assistente "
                             "da casa nao serve",
    }.get(causa or "", "o assistente da casa nao "
                       "respondeu agora")


def _entidade_do_aparelho(aparelho, entidades):
    """Entidade HA que casa com o aparelho pelo nome
    anunciado (conservador: nome contido, >=4 letras)
    ou pelo IP no entity_id/nome. None se nao casar."""
    nome = _norm(aparelho.get("nome"))
    ip = str(aparelho.get("ip") or "")
    if len(nome) < 4 and not ip:
        return None
    for ent in entidades or []:
        blob = _norm("%s %s" % (ent.get("entity_id"),
                                ent.get("nome")))
        if ip and ip in blob:
            return ent
        nome_ent = _norm(ent.get("nome"))
        if len(nome) >= 4 and len(nome_ent) >= 4 and (
                nome in nome_ent or nome_ent in nome):
            return ent
    return None


def inventariar(cfg=None, pasta=None, transporte=None,
                descoberta=None, arp=None, proprios=None,
                agora=None, ler_ha=True):
    """Inventario leve fundido. Devolve dict com
    aparelhos (conhecido/novo/ja_visto, no_ha),
    causa_ha, host_ha, descartados_publicos.
    Atualiza o estado local (primeira/ultima vez)
    sem guardar segredo nem conteudo de ninguem."""
    agora = agora or datetime.now()
    agora_iso = agora.isoformat(timespec="seconds")
    estado = _carregar_estado(pasta, cfg)
    guardados = estado.setdefault("aparelhos", {})
    conhecidos = _conhecidos_registro(pasta, cfg)
    fundidos = {}
    descartados = 0

    def obter(ip, mac=""):
        chave_mac = "mac:" + mac.lower() if mac else ""
        if chave_mac and chave_mac in fundidos:
            return fundidos[chave_mac]
        for aparelho in fundidos.values():
            if ip and aparelho.get("ip") == ip:
                return aparelho
        aparelho = {
            "nome": "", "ip": ip or "", "mac": mac or "",
            "tipo": "outro", "fabricante": "",
            "modelo": "", "servicos": [], "fontes": [],
            "porta": 0, "proprio": False,
            "conhecido": False, "novo": False,
            "ja_visto": False, "ha_entity": "",
            "ha_estado": ""}
        fundidos[chave_mac or ("ip:" + (ip or "?"))] = \
            aparelho
        return aparelho

    # Proprio PC: conhecido sempre.
    for item in _proprios(proprios):
        ip = str(item.get("ip") or "").strip()
        if not _ip_privado(ip):
            continue
        aparelho = obter(ip, str(item.get("mac") or ""))
        aparelho["proprio"] = True
        aparelho["conhecido"] = True
        aparelho["tipo"] = "computador"
        if not aparelho["nome"]:
            aparelho["nome"] = "este computador (onde " \
                               "eu moro)"
        if "proprio" not in aparelho["fontes"]:
            aparelho["fontes"].append("proprio")

    # Anuncios mDNS/SSDP (so o anunciado).
    for anuncio in _anuncios(descoberta):
        if not isinstance(anuncio, dict):
            continue
        ip = str(anuncio.get("ip") or "").strip()
        if ip and not _ip_privado(ip):
            descartados += 1
            continue
        if not ip:
            continue
        aparelho = obter(ip)
        nome = _limpo_nome(anuncio.get("nome"))
        if nome and (not aparelho["nome"]
                     or aparelho["proprio"] is False
                     and len(nome) >
                     len(aparelho["nome"])):
            if not aparelho["proprio"]:
                aparelho["nome"] = nome
        for campo in ("fabricante", "modelo"):
            if anuncio.get(campo) and \
                    not aparelho.get(campo):
                aparelho[campo] = _limpo_nome(
                    anuncio[campo], 40)
        tipo = str(anuncio.get("tipo") or "outro")
        if tipo != "outro":
            aparelho["tipo"] = tipo
        if anuncio.get("porta"):
            try:
                aparelho["porta"] = int(anuncio["porta"])
            except Exception:
                pass
        for servico in anuncio.get("servicos") or []:
            rotulo = _rotulo_servico(servico)
            if rotulo and rotulo not in \
                    aparelho["servicos"]:
                aparelho["servicos"].append(rotulo)
        fonte = str(anuncio.get("fonte") or "anuncio")
        for parte in fonte.split("+"):
            rotulo_fonte = {"ssdp": "SSDP",
                            "mdns": "mDNS"}.get(
                                parte, parte)
            if rotulo_fonte and rotulo_fonte not in \
                    aparelho["fontes"]:
                aparelho["fontes"].append(rotulo_fonte)

    # ARP que o PC ja tem (leitura pura).
    linhas_arp = arp() if callable(arp) else \
        (arp if arp is not None else ler_arp())
    for linha in linhas_arp or []:
        if not isinstance(linha, dict):
            continue
        ip = str(linha.get("ip") or "").strip()
        mac = str(linha.get("mac") or "").lower()
        if not _ip_privado(ip):
            if ip:
                descartados += 1
            continue
        aparelho = obter(ip, mac)
        if mac and not aparelho["mac"]:
            aparelho["mac"] = mac
        if "ARP" not in aparelho["fontes"]:
            aparelho["fontes"].append("ARP")

    # Assistente da casa: entidades anunciadas.
    cliente = None
    entidades = []
    causa_ha = ""
    host_ha = ""
    if ler_ha:
        try:
            cliente, entidades, causa_ha = _ler_ha(
                cfg=cfg, pasta=pasta,
                transporte=transporte)
            host_ha = cliente.host or ""
        except Exception:
            causa_ha = "nao_respondeu"
    if host_ha and _ip_privado(host_ha):
        aparelho_ha = obter(host_ha)
        aparelho_ha["conhecido"] = True
        if not aparelho_ha["nome"]:
            aparelho_ha["nome"] = "assistente da casa"
        if aparelho_ha["tipo"] == "outro":
            aparelho_ha["tipo"] = "servidor"
        if "HA" not in aparelho_ha["fontes"]:
            aparelho_ha["fontes"].append("HA")

    aparelhos = list(fundidos.values())
    for aparelho in aparelhos:
        if not aparelho["nome"]:
            partes = [_ROTULOS_TIPO.get(
                aparelho["tipo"], "aparelho"),
                aparelho.get("fabricante") or "",
                aparelho.get("modelo") or ""]
            aparelho["nome"] = _limpo_nome(
                " ".join(p for p in partes if p)) \
                or "aparelho sem nome anunciado"
        # Conhecido: registro da vigia / estado marcado
        # / proprio / servidor HA / ja no HA.
        nome_dado = (conhecidos.get(
            str(aparelho["mac"]).lower())
            or conhecidos.get(aparelho["ip"]))
        if nome_dado:
            aparelho["conhecido"] = True
            if aparelho["nome"].startswith(
                    ("aparelho", "este computador")) \
                    is False:
                pass
            elif not aparelho["proprio"]:
                aparelho["nome"] = nome_dado
        ent = _entidade_do_aparelho(aparelho, entidades)
        if ent is not None:
            aparelho["ha_entity"] = ent["entity_id"]
            aparelho["ha_estado"] = ent.get("estado") or ""
            aparelho["conhecido"] = True
        chave = _chave(aparelho)
        guardado = guardados.get(chave)
        if guardado is None:
            # Mesmo IP com MAC aprendido depois (ou o
            # contrario): adota o registro antigo.
            for outra, outro in list(guardados.items()):
                if outro.get("ip") == aparelho["ip"] and \
                        aparelho["ip"]:
                    guardado = outro
                    if outra != chave:
                        del guardados[outra]
                        guardados[chave] = guardado
                    break
        if guardado is None:
            aparelho["novo"] = not aparelho["conhecido"]
            guardado = {"primeira_vez": agora_iso}
            guardados[chave] = guardado
        else:
            aparelho["ja_visto"] = True
            if guardado.get("conhecido"):
                aparelho["conhecido"] = True
                aparelho["novo"] = False
        guardado.update({
            "nome": aparelho["nome"],
            "ip": aparelho["ip"], "mac": aparelho["mac"],
            "tipo": aparelho["tipo"],
            "servicos": aparelho["servicos"][:6],
            "conhecido": bool(aparelho["conhecido"]),
            "ha_entity": aparelho["ha_entity"],
            "ultima_vez": agora_iso})
        guardado.setdefault("primeira_vez", agora_iso)
    _salvar_estado(estado, pasta, cfg)
    aparelhos.sort(key=lambda a: (
        not a["proprio"], a["novo"],
        _norm(a["nome"]), a["ip"]))
    return {"aparelhos": aparelhos, "causa_ha": causa_ha,
            "host_ha": host_ha, "cliente": cliente,
            "entidades": entidades,
            "descartados_publicos": descartados,
            "quando": agora_iso}


def _linha(aparelho, causa_ha=""):
    marca = ("conhecido" if aparelho["conhecido"]
             else "NOVO" if aparelho["novo"]
             else "ja vi, sem marcar conhecido")
    partes = ["%s (%s)" % (aparelho["nome"], marca)]
    detalhe = []
    tipo = _ROTULOS_TIPO.get(aparelho["tipo"],
                             aparelho["tipo"])
    if tipo and tipo not in aparelho["nome"].lower():
        detalhe.append(tipo)
    if aparelho.get("fabricante") and \
            aparelho["fabricante"].lower() not in \
            aparelho["nome"].lower():
        detalhe.append(aparelho["fabricante"])
    if aparelho.get("modelo"):
        detalhe.append("modelo %s" % aparelho["modelo"])
    if aparelho["ip"]:
        detalhe.append("IP %s" % aparelho["ip"])
    if aparelho["mac"]:
        detalhe.append("MAC %s" % aparelho["mac"])
    if aparelho["servicos"]:
        detalhe.append("anuncia: %s" % ", ".join(
            aparelho["servicos"][:4]))
    if aparelho["fontes"]:
        detalhe.append("via %s" % "+".join(
            aparelho["fontes"]))
    if aparelho["ha_entity"]:
        detalhe.append("no assistente da casa: %s (%s)"
                       % (aparelho["ha_entity"],
                          aparelho["ha_estado"] or "?"))
    elif causa_ha:
        detalhe.append("HA nao conferi")
    else:
        detalhe.append("nao ta no assistente da casa")
    return "• " + partes[0] + (
        " — " + ", ".join(detalhe) if detalhe else "")


def _resultado_base():
    return {"ok": False, "texto": "", "pendente": None,
            "diario": "", "relatorio_erro": None,
            "enviado": False, "postado": False,
            "foco_conferido": False, "url": "",
            "mensagem_muse": "", "tentativas": []}


def _achar(aparelhos, alvo):
    """Aparelhos que casam com o alvo dito (IP, final,
    nome/tipo/fabricante). Lista; ambiguo = >1."""
    alvo_norm = _norm(alvo)
    if not alvo_norm:
        return []
    if _ip_privado(alvo_norm):
        return [a for a in aparelhos
                if a["ip"] == alvo_norm]
    m_final = re.fullmatch(r"final\s+(\d{1,3})",
                           alvo_norm)
    if m_final:
        return [a for a in aparelhos
                if a["ip"].rsplit(".", 1)[-1]
                == m_final.group(1)]
    tokens = [t for t in alvo_norm.split()
              if len(t) >= 3 and t not in (
                  "aparelho", "dispositivo", "rede",
                  "wifi", "casa", "esse", "essa")]
    if not tokens:
        return []
    achados = []
    for aparelho in aparelhos:
        blob = _norm(" ".join((
            aparelho["nome"], aparelho["tipo"],
            aparelho.get("fabricante") or "",
            aparelho.get("modelo") or "",
            " ".join(aparelho["servicos"]))))
        if all(t in blob for t in tokens):
            achados.append(aparelho)
    return achados


_TEXTO_RECUSA = (
    "Isso eu não faço, Senhor: não invado aparelho "
    "de ninguém, não tento senha, não exploro porta "
    "alheia e não leio arquivo/foto/conversa dos "
    "outros. O que eu faço é o legítimo: diz "
    "'procura o que tem na minha rede' que eu listo "
    "só o que os aparelhos anunciam aqui em casa, "
    "separo conhecido de novo e conecto o seu pelo "
    "assistente da casa, com seu sim.")


def executar(pedido, cfg=None, pasta=None,
             transporte=None, descoberta=None, arp=None,
             proprios=None, abridor=None, runner=None,
             which=None, dormir=None, origem="conversa",
             agora=None):
    """Inventario/novos/estado/guia = leitura.
    Conectar = plano + pendente; ZERO POST sem o sim
    dele pra aquela acao. Sempre responde curto."""
    pedido = dict(pedido or {})
    acao = pedido.get("acao") or "rede_inventario"
    alvo = str(pedido.get("alvo") or "")
    resultado = _resultado_base()
    try:
        if acao == "rede_recusa":
            resultado["texto"] = _TEXTO_RECUSA
            resultado["ok"] = True
            resultado["diario"] = (
                "Rede: pedido de invasao recusado.")
            return resultado
        inv = inventariar(
            cfg=cfg, pasta=pasta, transporte=transporte,
            descoberta=descoberta, arp=arp,
            proprios=proprios, agora=agora)
        aparelhos = inv["aparelhos"]
        causa_ha = inv["causa_ha"]
        conhecidos = [a for a in aparelhos
                      if a["conhecido"]]
        novos = [a for a in aparelhos if a["novo"]]
        ja_vistos = [a for a in aparelhos
                     if not a["conhecido"]
                     and not a["novo"]]
        cabeca_ha = ""
        if causa_ha:
            cabeca_ha = (
                " Assistente da casa não conferi: %s "
                "— o inventário da rede veio mesmo "
                "assim, sem inventar entidade."
                % _causa_ha(causa_ha, inv["host_ha"]))

        if acao in ("rede_inventario", "rede_novos"):
            mostrar = novos if acao == "rede_novos" \
                else aparelhos
            if acao == "rede_novos" and not novos:
                resultado["texto"] = (
                    "Nenhum aparelho novo na sua rede "
                    "agora, Senhor: %d conhecido(s)%s. "
                    "Só escutei anúncio mDNS/SSDP e a "
                    "tabela ARP que o PC já tem — sem "
                    "varredura agressiva.%s"
                    % (len(conhecidos),
                       (", %d já visto(s) sem marcar"
                        % len(ja_vistos))
                       if ja_vistos else "",
                       cabeca_ha))
            elif not mostrar:
                resultado["texto"] = (
                    "Não vi aparelho nenhum anunciando "
                    "na sua rede agora, Senhor — nem "
                    "anúncio mDNS/SSDP nem vizinho na "
                    "tabela ARP. Não invento lista. "
                    "Confere o wifi/cabo e diz "
                    "'procura o que tem na minha rede' "
                    "de novo.%s" % cabeca_ha)
            else:
                linhas = [
                    "%s na sua rede, Senhor: %d "
                    "aparelho(s) — %d conhecido(s), "
                    "%d novo(s)%s. Só o anunciado "
                    "(mDNS/SSDP + ARP que o PC já "
                    "tem), sem varredura agressiva "
                    "nem ler conteúdo de ninguém.%s"
                    % ("Novos" if acao == "rede_novos"
                       else "Achei",
                       len(aparelhos), len(conhecidos),
                       len(novos),
                       (", %d já visto(s) sem marcar"
                        % len(ja_vistos))
                       if ja_vistos else "",
                       cabeca_ha)]
                linhas.extend(
                    _linha(a, causa_ha)
                    for a in mostrar[:MAX_LINHAS])
                if len(mostrar) > MAX_LINHAS:
                    linhas.append(
                        "… e mais %d (lista cortada "
                        "pra não virar textão)."
                        % (len(mostrar) - MAX_LINHAS))
                if novos and acao == "rede_inventario":
                    linhas.append(
                        "Novo não é invasor por si, "
                        "Senhor — celular com MAC "
                        "aleatório parece novo. Diz "
                        "'marca o final <n> como "
                        "conhecido' no seu, ou "
                        "'conecta o <nome>' que eu "
                        "mostro o plano e peço seu sim.")
                resultado["texto"] = "\n".join(linhas)
            resultado["ok"] = True
            resultado["diario"] = (
                "Rede inventario leve: %d aparelhos, "
                "%d conhecidos, %d novos."
                % (len(aparelhos), len(conhecidos),
                   len(novos)))
            return resultado

        if acao == "rede_estado":
            achados = _achar(aparelhos, alvo)
            if not achados:
                resultado["texto"] = (
                    "Não vi '%s' anunciando na sua "
                    "rede agora, Senhor — não invento. "
                    "Diz 'procura o que tem na minha "
                    "rede' que eu listo o que "
                    "anunciou.%s" % (alvo, cabeca_ha))
            else:
                resultado["texto"] = "\n".join(
                    ["Tá na rede, Senhor:"]
                    + [_linha(a, causa_ha)
                       for a in achados[:5]])
                resultado["ok"] = True
            resultado["diario"] = "Rede estado: %s." % alvo
            return resultado

        if acao == "rede_conhecido":
            achados = _achar(aparelhos, alvo)
            if not achados:
                resultado["texto"] = (
                    "Não achei '%s' na rede agora, "
                    "Senhor — não marquei nada no "
                    "escuro. Diz 'procura o que tem "
                    "na minha rede' e me fala o nome "
                    "ou o final do IP." % alvo)
                return resultado
            if len(achados) > 1:
                resultado["texto"] = "\n".join(
                    ["Qual deles, Senhor? Não marco "
                     "no chute:"]
                    + [_linha(a, causa_ha)
                       for a in achados[:5]]
                    + ["Diz o final do IP, tipo "
                       "'marca o final 40 como "
                       "conhecido'."])
                return resultado
            aparelho = achados[0]
            estado = _carregar_estado(pasta, cfg)
            chave = _chave(aparelho)
            registro = estado.setdefault(
                "aparelhos", {}).setdefault(chave, {})
            registro.update({
                "nome": aparelho["nome"],
                "ip": aparelho["ip"],
                "mac": aparelho["mac"],
                "conhecido": True})
            _salvar_estado(estado, pasta, cfg)
            resultado["texto"] = (
                "Marcado como conhecido, Senhor: %s "
                "(IP %s). Da próxima ele entra nos "
                "conhecidos, não nos novos."
                % (aparelho["nome"], aparelho["ip"]))
            resultado["ok"] = True
            resultado["diario"] = (
                "Rede: aparelho marcado conhecido.")
            return resultado

        # Guia/conectar: achar o aparelho primeiro.
        if not alvo:
            resultado["texto"] = (
                "Conecto um por vez, com seu sim, "
                "Senhor — não conecto tudo no escuro. "
                "Diz 'procura o que tem na minha "
                "rede', escolhe o nome e fala "
                "'conecta o <nome> no assistente da "
                "casa'.")
            resultado["ok"] = True
            return resultado
        achados = _achar(aparelhos, alvo)
        if not achados:
            resultado["texto"] = (
                "Não vi '%s' anunciando na sua rede "
                "agora, Senhor — não invento IP nem "
                "conecto no escuro. Confere ele "
                "ligado no mesmo wifi/cabo e diz "
                "'procura o que tem na minha rede'.%s"
                % (alvo, cabeca_ha))
            resultado["diario"] = (
                "Rede conectar: alvo nao anunciado.")
            return resultado
        if len(achados) > 1:
            resultado["texto"] = "\n".join(
                ["Achei mais de um '%s', Senhor — "
                 "qual? Não conecto no chute:" % alvo]
                + [_linha(a, causa_ha)
                   for a in achados[:5]]
                + ["Diz o final do IP, tipo "
                   "'conecta o final 40'."])
            return resultado
        aparelho = achados[0]
        if "roku" in _norm(aparelho["nome"] + " "
                           + " ".join(
                               aparelho["servicos"])):
            # v7.10.7: Roku do inventario vai pro
            # fluxo proprio (casa_roku): plano +
            # sim, integracao oficial pelo IP
            # descoberto, apelido 'tv da sala'.
            # Samsung DLNA nao cai aqui (sem roku
            # no anuncio) e Philips quarto tambem
            # nao.
            import casa_roku as _roku_inv
            _ip_roku = aparelho["ip"]
            _nome_roku = aparelho["nome"]
            return _roku_inv.executar(
                {"acao": ("roku_guia"
                          if acao == "rede_guia"
                          else "roku_conectar")},
                cfg=cfg, pasta=pasta,
                transporte=transporte,
                descoberta=lambda: [{
                    "ip": _ip_roku,
                    "nome": _nome_roku,
                    "servico": "roku"}],
                dormir=dormir, abridor=abridor,
                runner=runner, which=which,
                origem=origem, agora=agora)
        handler, motivo = _caminho_ha(aparelho)
        if aparelho["ha_entity"]:
            resultado["texto"] = (
                "Ele já tá no assistente da casa, "
                "Senhor: %s (%s, estado %s). Não "
                "adiciono de novo."
                % (aparelho["nome"],
                   aparelho["ha_entity"],
                   aparelho["ha_estado"] or "?"))
            resultado["ok"] = True
            resultado["diario"] = (
                "Rede conectar: ja estava no HA.")
            return resultado
        if acao == "rede_guia":
            resultado["texto"] = (
                "Guia, Senhor: %s (IP %s%s). No "
                "assistente da casa: Configurações "
                "→ Dispositivos e serviços → "
                "Adicionar integração%s → IP %s → "
                "Enviar. Se pedir senha/código/PIN, "
                "para e me mostra — pareamento é na "
                "tela do aparelho, nunca digito "
                "segredo. Ou diz 'conecta o %s' que "
                "eu mostro o plano e peço seu sim "
                "pra tentar direto pela API."
                % (aparelho["nome"], aparelho["ip"],
                   (", anuncia %s" % ", ".join(
                       aparelho["servicos"][:3]))
                   if aparelho["servicos"] else "",
                   (" → %s" % handler) if handler
                   else " (procura pelo nome dele)",
                   aparelho["ip"], alvo))
            resultado["ok"] = True
            resultado["diario"] = "Rede guia: %s." % alvo
            return resultado
        # rede_conectar: plano + pendente (zero POST).
        if handler:
            plano = (
                "Plano, Senhor: adicionar %s (IP %s, "
                "anuncia %s) no assistente da casa "
                "pela integração oficial '%s', só "
                "com o IP descoberto, e conferir a "
                "entidade que aparecer. Se o "
                "formulário pedir senha/código/PIN, "
                "paro e guio o pareamento na tela — "
                "nunca digito segredo. Diz 'sim' pra "
                "ESSA adição; sem seu sim, não "
                "adiciono nada."
                % (aparelho["nome"], aparelho["ip"],
                   ", ".join(aparelho["servicos"][:3])
                   or "na rede", handler))
            modo = "api"
        else:
            plano = (
                "Plano, Senhor: %s (IP %s%s) não "
                "anuncia caminho direto seguro%s. "
                "Com seu 'sim' eu abro a página de "
                "integrações do assistente da casa "
                "com foco conferido e guio seu "
                "clique (Adicionar integração → "
                "nome dele → IP %s); pareamento/"
                "senha/código é na tela, com o "
                "senhor — não clico às cegas nem "
                "digito segredo. Sem seu sim, nada "
                "é aberto nem adicionado."
                % (aparelho["nome"], aparelho["ip"],
                   (", anuncia %s" % ", ".join(
                       aparelho["servicos"][:3]))
                   if aparelho["servicos"] else "",
                   (" (%s)" % motivo) if motivo else "",
                   aparelho["ip"]))
            modo = "guia"
        if causa_ha:
            plano += (
                " Aviso: assistente da casa não "
                "conferi agora (%s) — com seu sim eu "
                "confiro de novo antes de mexer."
                % _causa_ha(causa_ha, inv["host_ha"]))
        resultado["texto"] = plano
        resultado["pendente"] = {
            "tipo": "ha_rede_conectar",
            "nome": aparelho["nome"],
            "ip": aparelho["ip"], "mac": aparelho["mac"],
            "handler": handler, "modo": modo,
            "porta": aparelho.get("porta") or 0,
            "suave": True}
        resultado["ok"] = True
        resultado["diario"] = (
            "Rede conectar: plano mostrado, "
            "aguardando sim.")
        return resultado
    except Exception as exc:
        resultado["texto"] = (
            "Tropecei olhando sua rede, Senhor (%s) "
            "— nada foi conectado nem mexido. Diz "
            "'procura o que tem na minha rede' de "
            "novo." % type(exc).__name__)
        resultado["diario"] = "Rede inventario tropecou."
        return resultado


# ------------------------------------------------- com o sim --
def _schema_ok(dados):
    """Campos do formulario que sei preencher so com
    o descoberto (host/IP/nome/porta anunciada).
    Senha/codigo/outro = False: paro e guio."""
    schema = (dados or {}).get("data_schema")
    if schema is None:
        return True, []
    if not isinstance(schema, list):
        return False, []
    campos = []
    for campo in schema:
        if not isinstance(campo, dict):
            continue
        nome = str(campo.get("name") or "").lower()
        if nome not in _CAMPOS_SCHEMA_OK:
            return False, campos
        campos.append(nome)
    return True, campos


def _guia_navegador(resultado, cliente, pendente,
                    causa, abridor=None, runner=None,
                    which=None, dormir=None):
    import casa_pagina as _cp
    estado = {"cliente": cliente,
              "porta": int(cliente.porta_atual or 80),
              "host": cliente.host or ""}
    url = _cp._url_ha(estado, "/config/integrations")
    abertura = {"abriu": False, "conferido": False}
    if url:
        abertura = _cp.abrir_url(
            url, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            host=cliente.host or "")
    resultado["url"] = url
    resultado["foco_conferido"] = bool(
        abertura.get("conferido"))
    handler = pendente.get("handler") or \
        "o nome dele"
    resultado["texto"] = (
        "Com seu sim, Senhor, mas não adicionei "
        "pela API: %s. %s Agora é com o senhor: "
        "Configurações → Dispositivos e serviços → "
        "Adicionar integração → %s → IP %s → Enviar. "
        "Se pedir senha/código/PIN, é o pareamento "
        "na tela do aparelho — digita o senhor aí, "
        "eu nunca digito segredo nem clico às "
        "cegas. Depois diz 'procura o que tem na "
        "minha rede' que eu confiro se ele entrou "
        "no assistente da casa."
        % (causa,
           "Abri a página do assistente da casa, "
           "título conferido."
           if abertura.get("conferido") else
           "Abri a página, mas o título não "
           "conferiu — confere se é o assistente "
           "da casa antes de clicar."
           if abertura.get("abriu") else
           "Não consegui abrir a página — abre o "
           "assistente da casa aí.",
           handler, pendente.get("ip") or "?"))
    resultado["diario"] = (
        "Rede conectar com sim: guia no navegador, "
        "nada adicionado por mim.")
    return resultado


def _marcar_conhecido_estado(pendente, pasta, cfg,
                             entity_id=""):
    estado = _carregar_estado(pasta, cfg)
    aparelho = {"nome": pendente.get("nome") or "",
                "ip": pendente.get("ip") or "",
                "mac": pendente.get("mac") or ""}
    chave = _chave(aparelho)
    registro = estado.setdefault("aparelhos", {}) \
        .setdefault(chave, {})
    registro.update({"nome": aparelho["nome"],
                     "ip": aparelho["ip"],
                     "mac": aparelho["mac"],
                     "conhecido": True,
                     "ha_entity": entity_id})
    _salvar_estado(estado, pasta, cfg)


def executar_confirmado(pendente, cfg=None, pasta=None,
                        transporte=None, descoberta=None,
                        arp=None, proprios=None,
                        abridor=None, runner=None,
                        which=None, dormir=None,
                        origem="conversa", agora=None):
    """So com o 'sim' dele pra aquela adicao. API
    preferida (so host/IP/nome), guia de reserva,
    efeito conferido relendo as entidades."""
    pendente = dict(pendente or {})
    resultado = _resultado_base()
    if pendente.get("tipo") != "ha_rede_conectar":
        resultado["texto"] = (
            "Não reconheci essa confirmação da rede, "
            "Senhor — não fiz nada.")
        return resultado
    ip = str(pendente.get("ip") or "").strip()
    handler = str(pendente.get("handler") or "")
    if handler == "roku" and _ip_privado(ip):
        # v7.10.7: sim pra Roku = fluxo casa_roku
        # (so host/IP, entidade conferida, apelido).
        import casa_roku as _roku_sim
        return _roku_sim.executar_confirmado(
            {"tipo": "ha_roku_adicionar", "ip": ip,
             "nome": pendente.get("nome") or ""},
            cfg=cfg, pasta=pasta,
            transporte=transporte, dormir=dormir,
            abridor=abridor, runner=runner,
            which=which, origem=origem, agora=agora)
    if not _ip_privado(ip):
        resultado["texto"] = (
            "Com seu sim, mas não conectei, Senhor: "
            "o IP guardado não serve — diz "
            "'conecta' de novo que eu descubro. "
            "Nada foi mexido.")
        resultado["diario"] = "Rede sim: recusado."
        return resultado
    try:
        cliente, entidades, causa = _ler_ha(
            cfg=cfg, pasta=pasta, transporte=transporte)
        if causa:
            resultado["texto"] = (
                "Com seu sim, mas não conectei, "
                "Senhor: %s. Nada foi mexido — quando "
                "o assistente da casa voltar, diz "
                "'conecta o %s' de novo."
                % (_causa_ha(causa, cliente.host or ""),
                   pendente.get("nome") or "aparelho"))
            resultado["diario"] = (
                "Rede sim: HA fora (%s)." % causa)
            return resultado
        aparelho = {"nome": pendente.get("nome") or "",
                    "ip": ip}
        ent = _entidade_do_aparelho(aparelho, entidades)
        if ent is not None:
            _marcar_conhecido_estado(
                pendente, pasta, cfg, ent["entity_id"])
            resultado["texto"] = (
                "Conferi de novo, Senhor: %s já tá "
                "no assistente da casa (%s, estado "
                "%s). Não adicionei de novo."
                % (pendente.get("nome"),
                   ent["entity_id"],
                   ent.get("estado") or "?"))
            resultado["ok"] = True
            resultado["diario"] = "Rede sim: ja existia."
            return resultado
        if pendente.get("modo") != "api" or not handler:
            return _guia_navegador(
                resultado, cliente, pendente,
                "ele não anuncia caminho direto seguro",
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        try:
            status, dados, erro = cliente._chamar(
                "POST", "/api/config/config_entries/flow",
                {"handler": handler,
                 "show_advanced_options": False})
        except Exception:
            status, dados, erro = 0, None, "sem resposta"
        if erro or status not in (200, 201) \
                or not isinstance(dados, dict):
            return _guia_navegador(
                resultado, cliente, pendente,
                "o fluxo de configuração respondeu %s"
                % (status or "sem resposta"),
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        if str(dados.get("type") or "") == \
                "create_entry":
            return _conferir(resultado, pendente, cfg,
                             pasta, transporte)
        flow_id = str(dados.get("flow_id") or "")
        if str(dados.get("type") or "") != "form" \
                or not flow_id:
            return _guia_navegador(
                resultado, cliente, pendente,
                "o fluxo veio '%s', sem formulário"
                % (dados.get("type") or "?"),
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        ok_schema, campos = _schema_ok(dados)
        if not ok_schema:
            return _guia_navegador(
                resultado, cliente, pendente,
                "o formulário pediu campo além do IP "
                "(não digito senha/código)",
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        corpo = {}
        for campo in campos or ["host"]:
            if campo in ("host", "ip_address", "ip"):
                corpo[campo] = ip
            elif campo == "name":
                corpo[campo] = pendente.get("nome") or ip
            elif campo == "port" and pendente.get("porta"):
                corpo[campo] = int(pendente["porta"])
        if "port" in campos and "port" not in corpo:
            return _guia_navegador(
                resultado, cliente, pendente,
                "o formulário pediu porta e ele não "
                "anunciou porta — não chuto",
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        try:
            status, dados, erro = cliente._chamar(
                "POST",
                "/api/config/config_entries/flow/"
                + flow_id, corpo)
        except Exception:
            status, dados, erro = 0, None, "sem resposta"
        if erro or status not in (200, 201) \
                or not isinstance(dados, dict):
            return _guia_navegador(
                resultado, cliente, pendente,
                "enviar o IP respondeu %s"
                % (status or "sem resposta"),
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        if str(dados.get("type") or "") == \
                "create_entry":
            return _conferir(resultado, pendente, cfg,
                             pasta, transporte)
        return _guia_navegador(
            resultado, cliente, pendente,
            "o assistente da casa não concluiu a "
            "adição (pode ser pareamento na tela)",
            abridor=abridor, runner=runner,
            which=which, dormir=dormir)
    except Exception as exc:
        resultado["texto"] = (
            "Com seu sim, tropecei conectando, Senhor "
            "(%s) — não confirmo nada. Diz 'procura o "
            "que tem na minha rede' que eu confiro o "
            "estado de verdade." % type(exc).__name__)
        resultado["diario"] = "Rede sim tropecou."
        return resultado


def _conferir(resultado, pendente, cfg, pasta,
              transporte):
    """Efeito conferido: relê as entidades; só diz
    conectado se a entidade dele apareceu."""
    _cliente, entidades, causa = _ler_ha(
        cfg=cfg, pasta=pasta, transporte=transporte)
    ent = None
    if not causa:
        ent = _entidade_do_aparelho(
            {"nome": pendente.get("nome") or "",
             "ip": pendente.get("ip") or ""}, entidades)
    if ent is None:
        resultado["texto"] = (
            "Com seu sim, adicionei a integração "
            "'%s' pelo IP %s, Senhor, mas a entidade "
            "ainda não apareceu na releitura — não "
            "finjo que conectou. Confere em "
            "Configurações → Dispositivos e serviços "
            "e diz 'procura o que tem na minha rede' "
            "que eu confiro de novo."
            % (pendente.get("handler"),
               pendente.get("ip")))
        resultado["diario"] = (
            "Rede sim: integracao criada, entidade "
            "nao apareceu na releitura.")
        return resultado
    _marcar_conhecido_estado(pendente, pasta, cfg,
                             ent["entity_id"])
    resultado["texto"] = (
        "Pronto, Senhor: conectei %s no assistente "
        "da casa pelo IP %s e conferi — %s (estado "
        "%s). Fiz direto, sem navegador."
        % (pendente.get("nome"), pendente.get("ip"),
           ent["entity_id"], ent.get("estado") or "?"))
    resultado["ok"] = True
    resultado["diario"] = (
        "Rede conectar conferido: %s."
        % ent["entity_id"])
    return resultado
