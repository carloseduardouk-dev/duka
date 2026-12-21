# casa_roku.py — Ultron v7.10.9 (base v7.10.8)
# v7.10.9 (erro real 09:15/09:17): entidade Roku
# idle alias tv da sala, source_list VAZIA mesmo
# relendo/update_entity, YouTube nao abria. Docs
# HA Roku: apps buscados a cada 15 min,
# select_source aceita nome ou ID do app. Agora:
# HA primeiro pelo nome canonico dos 8 da foto;
# recusou/sem evidencia = reserva ECP local
# CONFESSADA (igual ADB quarto): so IP Roku
# conhecido/descoberto, GET query/apps (nomes/IDs
# reais), POST launch/<id>, confere
# query/active-app; sem senha, timeout curto,
# nunca outra rede/IP, serial/MAC nao guardados.
# ECP recusou = guia Acesso a rede Permissivo.
# v7.10.8: Senhor adicionou manual no HA, Roku
# 3960BR idle apareceu, apelido tv da sala
# guardado; abrir YouTube falhou sem caminho
# anunciado. Agora select_source pelo nome EXATO
# da source_list real (servico anunciado basta),
# lista vazia relê/atualiza entidade 1x e
# confessa a lista real; remote so anunciado;
# efeito conferido estado/source; sem evidencia
# pede 'abriu'; falha final ajuda Muse 1x +
# correio sanitizado. Serial completo nunca
# gravado (so modelo 3960BR). Apps da foto
# pagina 1/8 com alias pt-BR/typos.
# v7.10.7: Roku DESPAUSADO pelo Senhor ('vamos
# conectar o roku', 2026-12-16) — rede_inventario
# nao intercepta mais; este fluxo (v7.9.9) volta a
# mandar: descoberta HA + SSDP/mDNS so sob pedido,
# IP so descoberto, integracao oficial so com sim
# (so host/IP; pediu alem disso, paro e guio o
# clique dele, nunca senha/codigo), conectado so
# com media_player/remote Roku na releitura,
# apelido 'tv da sala'/'roku sala', teste so
# servico/app anunciado conferindo efeito e, sem
# evidencia do app, confesso e peco 'abriu'.
# Roku da sala pelo assistente da casa (pedido do
# Senhor): o Roku e aparelho SEPARADO na sala (na
# Samsung LED43 velha) e ainda NAO esta conectado
# no Home Assistant — o HA so viu a Samsung normal/
# DLNA, que NAO e o Roku. A Philips e a TV do
# quarto, outra coisa. Aqui ensino/ajudo a adicionar
# a integracao OFICIAL Roku do HA pelo IP descoberto
# (manual), sem inventar IP/entidade/app:
# - descobrir: HA primeiro (entidades media_player/
#   remote Roku x Samsung DLNA x Philips quarto,
#   integracoes/fluxos de descoberta se a API
#   mostrar) + rede local so no pedido explicito
#   (anuncio SSDP/mDNS curto, so leitura);
# - adicionar/configurar SO com "sim" explicito dele
#   pra aquela acao (pendente suave): API preferida
#   (fluxo de configuracao do HA, handler roku, so
#   o host/IP descoberto), navegador de reserva com
#   foco conferido guiando Configuracoes >
#   Dispositivos e servicos > Adicionar integracao
#   > Roku > IP. NUNCA senha/token/codigo: se o
#   fluxo pedir outra coisa, paro e guio;
# - testar a media_player da sala (ligar/volume/
#   abrir YouTube/Netflix/desligar) SO com sim, so
#   servico/feature/app ANUNCIADO naquela entidade,
#   conferindo o efeito relendo o estado;
# - apelido "tv da sala"/"roku sala" guardado quando
#   a entidade Roku aparece de verdade;
# - erro = causa curta + proximo passo, sem fingir.
# Comando LOCAL deterministico (Conversa/Telegram
# so dono; aprovado barrado, estranho silencio,
# grupo nunca — trava no entalho/telegram_privado;
# "MUSE:" -> "DUKA:" sem Senhor). Sem Qt:
# transporte/descoberta/abridor/runner injetaveis.
import ipaddress
import re
import urllib.request
import time
import unicodedata
import xml.etree.ElementTree as _ET

VERSAO = "v7.11.9"
# Pista do Senhor (foto 2026-12-16): Roku ligado no
# Wi-Fi 5G em 192.168.2.110 (era um dos sem nome no
# inventario). PISTA, nao verdade eterna: IP pode
# mudar (DHCP). So uso se SSDP/mDNS nao achar E esse
# IP responder como Roku na sonda de leitura; sem
# confirmar, nao proponho nem assumo. MAC/serial
# nunca lidos/guardados aqui.
PISTA_IP_ROKU = "192.168.2.110"

_ROKU = r"(?:roku|rocu|rokku)"
_SALA = r"(?:tv da sala|televisao da sala|" + _ROKU + \
    r"(?: da sala)?|sala)"
_HA = (r"(?:home ?(?:assistant|assistent|asistent|"
       r"assistente|assist|asist)|assistente da casa|"
       r"cerebro da casa|servidor da casa)")
_NEG = re.compile(
    r"^(?:nao|nunca|nem|jamais)\b"
    r"|\bnao\s+(?:quero\s+que\s+)?"
    r"(?:conecta|conectar|adiciona|adicionar|"
    r"configura|configurar|procura|procurar|testa|"
    r"testar|mexe|mexer)\b")
# Outro assunto/aparelho: nao roubo conversa comum.
_OUTRO = re.compile(
    r"\b(?:celular|wifi|wi fi|fone|moto|carro|"
    r"notebook|geladeira|loja|escola|prova|ingles|"
    r"compras|mercado|vizinho|comprar|compra|"
    r"preco|quanto custa|bonito|bonita)\b")


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9./ ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi |ola )?(?:(?:duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|ai|agora|viu)$",
               "", t).strip()
    return t


def reconhecer(texto):
    """Pedido Roku da sala ou None.

    {acao: roku_descobrir|roku_conectar|roku_guia|
    roku_testar|roku_estado, ...}, {'negado': True}
    na negacao citando Roku/sala, ou None (abrir app
    no Roku, ligar/desligar/volume da sala e conversa
    comum seguem nos fluxos de sempre, nao roubo).
    """
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 300:
        return None
    t = _norm(bruto)
    if not t or len(t.split()) > 18:
        return None
    cita = bool(re.search(_ROKU + r"|\btv da sala\b", t))
    if _NEG.search(t):
        return {"negado": True} if cita else None
    if not cita:
        return None
    if _OUTRO.search(t) and not re.search(_HA, t):
        return None
    # Apelido ensinado e do casa_inventario
    # ('chama a tv da sala de roku'): nao roubo.
    if re.match(r"^(?:chama|chamar|apelida|apelidar|"
                r"apelido)\b", t):
        return None
    # App/controle direto e do fluxo da TV (ja
    # funciona pelo HA quando conectado): nao roubo
    # 'abre o youtube no roku', 'liga o roku',
    # 'aumenta o volume da tv da sala'.
    if re.search(r"^(?:abre|abrir|abra|coloca|poe|"
                 r"bota|inicia|liga|ligar|ligue|"
                 r"desliga|desligar|desligue|apaga|"
                 r"pausa|pausar|toca|tocar|aumenta|"
                 r"abaixa|baixa|sobe|diminui)\b", t) \
            and not re.search(
                r"\b(?:testa|testar|conecta|conectar|"
                r"adiciona|adicionar|configura|"
                r"configurar)\b", t) \
            and not re.search(
                r"^coloca\s+(?:o\s+|a\s+)?"
                r"(?:roku|rocu|tv da sala)\b", t):
        return None

    def pedido(acao, **extra):
        base = {"acao": acao, "alvo": "roku_sala",
                "quer_print": False, "quer_ler": False,
                "lembrar": False, "inventario_ha": True,
                "rota_roku": True}
        base.update(extra)
        return base

    app = ""
    if re.search(r"\byoutube\b", t):
        app = "YouTube"
    elif re.search(r"\bnetflix\b", t):
        app = "Netflix"

    # Guia (como faz): leitura, nao executa nem arma.
    if re.search(r"^(?:como|onde|qual o passo|"
                 r"me ensina|ensina|ensinar)\b", t) \
            and re.search(
                r"\b(?:conect\w*|adicion\w*|configur\w*|"
                r"instal\w*|coloc\w*|poe|por)\b", t):
        return pedido("roku_guia")
    # Testar (sensivel: plano + sim no executor).
    if re.search(r"\b(?:testa|testar|teste|confere|"
                 r"conferir)\b", t) and re.search(
            _ROKU + r"|\btv da sala\b", t) \
            and not re.search(
                r"\b(?:conexao|conectado)\b.*"
                + _HA, t):
        return pedido("roku_testar", app=app)
    # Conectar/adicionar/configurar no HA (sensivel:
    # descobre, mostra plano, so adiciona com sim).
    if re.search(
            r"\b(?:conecta|conectar|conecte|coneta|"
            r"adiciona|adicionar|adicione|configura|"
            r"configurar|configure|instala|instalar|"
            r"cadastra|cadastrar|coloca|colocar|"
            r"pareia|parear|pareie|integra|"
            r"integrar)\b",
            t) and re.search(
            _ROKU + r"|\btv da sala\b", t):
        return pedido("roku_conectar")
    # Descobrir/procurar (leitura): rede e/ou HA.
    if re.search(
            r"\b(?:procura|procurar|procure|acha|"
            r"achar|descobre|descobrir|encontra|"
            r"encontrar|varre|varrer|ve|ver|olha|"
            r"olhar|confere|conferir)\b", t) \
            and re.search(_ROKU + r"|\btv da sala\b",
                          t):
        return pedido("roku_descobrir")
    if re.search(_ROKU + r"\b.*\b(?:ta|esta|tah)\s+"
                 r"(?:no|na|conectad\w*|aparecendo|"
                 r"ligad\w*)\b", t) or \
            re.search(r"\btem\b.*" + _ROKU + r"\b.*"
                      r"\b(?:casa|home|assistente)\b",
                      t) or \
            re.fullmatch(_ROKU + r"(?: da sala)?", t):
        return pedido("roku_estado")
    return None


# ------------------------------------------------- descoberta --
def _ip_privado_valido(ip):
    try:
        endereco = ipaddress.ip_address(str(ip or ""))
    except Exception:
        return False
    return bool(endereco.is_private
                and not endereco.is_loopback
                and not endereco.is_link_local)


def _blob_entidade(ent):
    return _sem_acento(" ".join((
        str(ent.get("entity_id") or ""),
        str(ent.get("nome") or ""),
        str(ent.get("area") or ""),
        str(ent.get("device_class") or "")))).lower()


def _classificar_entidades(estados, locais=None):
    """Separa Roku (sala) x Samsung DLNA (nao e Roku)
    x Philips (quarto) nas media_player/remote que o
    HA anunciou. So o anunciado, sem chute."""
    import casa_ha as _casa
    resumidas = _casa.resumir_entidades(
        estados, locais or {})
    roku, samsung, philips = [], [], []
    for ent in resumidas:
        if ent["dominio"] not in ("media_player",
                                  "remote"):
            continue
        blob = _blob_entidade(ent)
        if "roku" in blob:
            roku.append(ent)
        elif re.search(r"samsung|tizen|dlna|led ?43",
                       blob):
            samsung.append(ent)
        elif "philips" in blob or "quarto" in blob:
            philips.append(ent)
    return {"roku": roku, "samsung": samsung,
            "philips": philips, "todas": resumidas}


def _entidade_roku_principal(classificadas, cfg=None,
                             pasta=None):
    """media_player Roku preferida (ensinada > ligada
    > disponivel); remote so se nao houver player."""
    import casa_ha as _casa
    candidatas = classificadas.get("roku") or []
    if not candidatas:
        return None
    ensinada = _casa._entidade_ensinada(
        "sala", cfg, pasta)
    players = [e for e in candidatas
               if e["dominio"] == "media_player"]
    pool = players or candidatas

    def nota(ent):
        estado = str(ent.get("estado") or "")
        return (
            0 if ensinada
            and ent["entity_id"] == ensinada else 1,
            0 if estado in _casa._ESTADOS_TV_LIGADA
            else 1 if estado in
            _casa._ESTADOS_TV_DESLIGADA else 2,
            ent["entity_id"])
    return sorted(pool, key=nota)[0]


def _ler_ha(cfg=None, pasta=None, transporte=None):
    """(cliente, classificadas, causa). API primeiro:
    estados + integracoes/fluxos se a API mostrar."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    vazio = {"roku": [], "samsung": [],
             "philips": [], "todas": [],
             "integracao_roku": None,
             "fluxo_descoberta_roku": None,
             "entidades_total": 0}
    if cliente.erro_url:
        return cliente, vazio, "endereco_invalido"
    if not cliente.token:
        return cliente, vazio, "sem_token"
    conectado, _texto = cliente.testar()
    if not conectado:
        return cliente, vazio, (
            cliente.ultima_causa or "nao_respondeu")
    ok, estados = cliente.estados()
    if not ok or not isinstance(estados, list):
        return cliente, vazio, (
            cliente.ultima_causa or "nao_respondeu")
    locais = _casa.carregar_entidades_locais(pasta)
    classificadas = _classificar_entidades(
        estados, locais)
    classificadas["entidades_total"] = len(estados)
    classificadas["integracao_roku"] = \
        _integracao_roku(cliente)
    classificadas["fluxo_descoberta_roku"] = \
        _fluxo_descoberta_roku(cliente)
    return cliente, classificadas, ""


def _integracao_roku(cliente):
    """True/False/None: integracao roku nas entradas
    de configuracao SE a API mostrar; None = a API
    nao mostrou (confesso, nao invento)."""
    try:
        status, dados, erro = cliente._chamar(
            "GET", "/api/config/config_entries/entry")
    except Exception:
        return None
    if erro or status != 200 \
            or not isinstance(dados, list):
        return None
    return any(isinstance(e, dict)
               and str(e.get("domain") or "") == "roku"
               for e in dados)


def _fluxo_descoberta_roku(cliente):
    """Fluxo de descoberta Roku esperando no HA, se
    a API mostrar; None = nao mostrou/nao tem."""
    try:
        status, dados, erro = cliente._chamar(
            "GET", "/api/config/config_entries/flow")
    except Exception:
        return None
    if erro or status != 200 \
            or not isinstance(dados, list):
        return None
    for fluxo in dados:
        if isinstance(fluxo, dict) and str(
                fluxo.get("handler") or "") == "roku":
            return fluxo
    return None


def _descobrir_rede(descoberta=None):
    """Roku anunciado na rede local (SSDP/mDNS curto,
    so leitura, so no pedido explicito dele).
    Devolve [{ip, nome}] so com IP privado valido e
    anuncio dizendo Roku — Samsung/Philips fora."""
    if descoberta is None:
        try:
            import descoberta_rede as _rede
            descoberta = _rede.descobrir
        except Exception:
            return []
    try:
        aparelhos = descoberta() or []
    except Exception:
        return []
    achados = []
    vistos = set()
    for aparelho in aparelhos:
        if not isinstance(aparelho, dict):
            continue
        blob = _sem_acento(" ".join(str(
            aparelho.get(chave) or "") for chave in (
                "nome", "fabricante", "modelo",
                "servico", "server", "device_type",
                "tipo"))).lower()
        if "roku" not in blob:
            continue
        ip = str(aparelho.get("ip") or "").strip()
        if not _ip_privado_valido(ip) or ip in vistos:
            continue
        vistos.add(ip)
        nome = str(aparelho.get("nome") or "").strip()
        achados.append({"ip": ip,
                        "nome": nome[:60]})
    return achados


def _confirmar_roku_no_ip(ip, sonda=None):
    """True so se o IP responder COMO Roku (leitura
    curta do device-info local dele, porta do Roku).
    Nao controla nada, nao guarda MAC/serial/resposta.
    sonda injetavel: sonda(ip) -> texto/bool."""
    if not _ip_privado_valido(ip):
        return False
    try:
        if sonda is not None:
            resposta = sonda(ip)
        else:
            pedido = urllib.request.Request(
                "http://%s:8060/query/device-info" % ip,
                headers={"User-Agent": "Ultron"})
            with urllib.request.urlopen(
                    pedido, timeout=1.5) as resp:
                resposta = resp.read(8192).decode(
                    "utf-8", "ignore")
    except Exception:
        return False
    if resposta is True:
        return True
    texto = _sem_acento(str(resposta or "")).lower()
    return "roku" in texto and (
        "device-info" in texto or "model-name" in texto
        or "vendor-name" in texto
        or "friendly-device-name" in texto
        or "roku" in texto.split("<")[0])


def _causa_texto(causa, host=""):
    return {
        "sem_token": (
            "falta o token do assistente da casa — "
            "cola na Conversa do PC que eu guardo "
            "mascarado, nunca no Telegram"),
        "token_recusado": (
            "o assistente da casa recusou o token — "
            "gera um novo no perfil dele e cola na "
            "Conversa do PC"),
        "fora_da_rede": (
            "o assistente da casa não respondeu em "
            "%s — confere o servidor da casa: ligado? "
            "cabo/wifi ok? o IP mudou?" % (host or "?")),
        "porta_fechada": (
            "o servidor da casa respondeu, mas o Home "
            "Assistant parece parado — confere ele lá "
            "e me pede de novo"),
        "outro_servico": (
            "algo respondeu em %s, mas não foi o Home "
            "Assistant — não fingi conexão"
            % (host or "?")),
        "endereco_invalido": (
            "o endereço guardado do assistente da "
            "casa não serve — confere o IP na tela "
            "Casa"),
    }.get(causa or "", "o assistente da casa não "
                       "respondeu agora — confere o "
                       "servidor da casa e me pede "
                       "de novo")


def _linhas_diferenca(classificadas):
    """Samsung DLNA x Philips quarto, curto: nenhuma
    das duas e o Roku da sala."""
    linhas = []
    samsung = classificadas.get("samsung") or []
    if samsung:
        ent = samsung[0]
        linhas.append(
            "A Samsung da sala que o HA viu (%s, %s) "
            "é a TV normal/DLNA — não é o Roku, não "
            "uso ela como Roku."
            % (ent["nome"], ent["estado"] or "?"))
    philips = classificadas.get("philips") or []
    if philips:
        ent = philips[0]
        linhas.append(
            "A Philips do quarto (%s, %s) é outra TV "
            "— não mexo nela nisso."
            % (ent["nome"], ent["estado"] or "?"))
    return linhas


def _guia_texto(ip=""):
    onde_ip = ("o IP descoberto %s" % ip) if ip else \
        "o IP do Roku que eu descobrir na rede"
    return (
        "Guia, Senhor: no assistente da casa, "
        "Configurações → Dispositivos e serviços → "
        "Adicionar integração → Roku → digita %s → "
        "Enviar. É a integração oficial Roku, manual "
        "pelo IP. Sem senha: se pedir senha/código, "
        "para e me mostra — nunca digito segredo. "
        "Depois diz 'procura o roku' que eu confiro "
        "a entidade e guardo o apelido 'tv da sala'."
        % onde_ip)


def _guardar_apelido(entity_id, cfg=None, pasta=None):
    """Apelido tv da sala/roku sala -> entidade Roku
    real, persistido fora do zip. cfg fake sem pasta
    nao escreve no config real (teste)."""
    if not entity_id:
        return False
    if pasta is None and cfg is not None:
        return False
    try:
        import casa_ha as _casa
        destino = _casa.definir_entidade_destino(
            "tv da sala", entity_id, pasta=pasta)
        if destino != "sala":
            return False
        try:
            import casa_inventario as _inv
            _inv.ensinar_apelido(
                "tv da sala", entity_id, pasta=pasta)
            _inv.ensinar_apelido(
                "roku sala", entity_id, pasta=pasta)
        except Exception:
            pass
        return True
    except Exception:
        return False


def _resultado_base():
    return {"ok": False, "texto": "", "pendente": None,
            "diario": "", "relatorio_erro": None,
            "enviado": False, "postado": False,
            "foco_conferido": False, "url": "",
            "mensagem_muse": "", "tentativas": []}


def executar(pedido, cfg=None, pasta=None,
             transporte=None, descoberta=None,
             dormir=None, abridor=None, runner=None,
             which=None, origem="conversa",
             agora=None, sonda=None):
    """Descobrir/guia/estado = leitura. Conectar e
    testar = plano + pendente; ZERO POST sem o sim
    dele pra aquela acao. Sempre responde curto."""
    pedido = dict(pedido or {})
    acao = pedido.get("acao") or "roku_descobrir"
    resultado = _resultado_base()
    try:
        cliente, classificadas, causa = _ler_ha(
            cfg=cfg, pasta=pasta,
            transporte=transporte)
        host = cliente.host or ""
        if causa:
            resultado["texto"] = (
                "Não mexi no Roku, Senhor: %s. "
                "Quando o assistente da casa voltar, "
                "diz 'conecta o roku da sala' que eu "
                "descubro o IP e mostro o plano."
                % _causa_texto(causa, host))
            resultado["diario"] = (
                "Roku sala: HA fora (%s); nada feito."
                % causa)
            resultado["relatorio_erro"] = {
                "area": "casa_roku",
                "tentou": "descobrir/conectar Roku "
                          "da sala pelo HA",
                "aconteceu": "HA nao respondeu: %s "
                             "em %s" % (causa, host),
                "causa_possivel": "servidor da casa "
                                  "fora/token"}
            return resultado
        ent_roku = _entidade_roku_principal(
            classificadas, cfg=cfg, pasta=pasta)
        diferenca = _linhas_diferenca(classificadas)

        if ent_roku is not None:
            # Ja conectado de verdade: apelido +
            # estado, sem adicionar de novo.
            _guardar_apelido(ent_roku["entity_id"],
                             cfg=cfg, pasta=pasta)
            linhas = [
                "O Roku da sala já tá no assistente "
                "da casa, Senhor: %s (%s, estado %s). "
                "Apelido guardado: 'tv da sala' / "
                "'roku sala'."
                % (ent_roku["nome"],
                   ent_roku["entity_id"],
                   ent_roku["estado"] or "?")]
            linhas.extend(diferenca)
            if acao == "roku_testar":
                app = pedido.get("app") or ""
                linhas.append(
                    "Plano do teste, Senhor: ligar, "
                    "volume, abrir %s só se ele "
                    "anunciar, e desligar — conferindo "
                    "cada passo no estado. Diz 'sim' "
                    "pra ESSE teste que eu faço. Sem "
                    "seu sim, não mexo em nada."
                    % (app or "YouTube/Netflix"))
                resultado["pendente"] = {
                    "tipo": "ha_roku_testar",
                    "entity_id": ent_roku["entity_id"],
                    "app": app, "suave": True}
            elif acao in ("roku_conectar",
                          "roku_guia"):
                linhas.append(
                    "Não adiciono de novo. Diz 'testa "
                    "o roku da sala' que eu mostro o "
                    "plano do teste e peço seu sim.")
            resultado["texto"] = "\n".join(linhas)
            resultado["ok"] = True
            resultado["diario"] = (
                "Roku sala ja no HA: %s."
                % ent_roku["entity_id"])
            return resultado

        # Sem entidade Roku: integracao/fluxo que a
        # API mostrou (ou confessou que nao mostra).
        integracao = classificadas.get(
            "integracao_roku")
        fluxo = classificadas.get(
            "fluxo_descoberta_roku")
        rede = _descobrir_rede(descoberta)
        pista_confirmada = False
        if not rede and _confirmar_roku_no_ip(
                PISTA_IP_ROKU, sonda=sonda):
            # SSDP/mDNS nao achou, mas o IP da pista
            # respondeu como Roku: proponho esse IP
            # (conectar segue so com o sim dele).
            rede = [{"ip": PISTA_IP_ROKU,
                     "nome": "Roku (pista confirmada)"}]
            pista_confirmada = True
        ip = rede[0]["ip"] if rede else ""
        linhas = [
            "O Roku da sala ainda não tá no "
            "assistente da casa, Senhor — nenhuma "
            "entidade media_player/remote Roku nas "
            "%d que ele anunciou."
            % classificadas.get("entidades_total", 0)]
        linhas.extend(diferenca)
        if integracao is True:
            linhas.append(
                "A integração Roku existe no HA, mas "
                "sem entidade anunciada — pode estar "
                "sem aparelho configurado ou o Roku "
                "fora da rede.")
        elif integracao is None:
            linhas.append(
                "A API não mostra a lista de "
                "integrações aqui — não invento; "
                "confiro pela entidade, que não veio.")
        if fluxo is not None:
            linhas.append(
                "O HA tem um fluxo de descoberta Roku "
                "esperando — dá pra concluir em "
                "Dispositivos e serviços.")
        if rede and pista_confirmada:
            linhas.append(
                "Na rede, nenhum Roku anunciou por "
                "SSDP/mDNS agora, Senhor — mas "
                "conferi a pista e o IP %s respondeu "
                "como Roku. Não assumi: confirmei "
                "antes de propor. (IP pode mudar: "
                "confere na tela do Roku, "
                "Configurações → Rede, se um dia "
                "não responder.)" % ip)
        elif rede:
            nomes = ", ".join(
                "%s (%s)" % (r["nome"] or "Roku",
                             r["ip"]) for r in rede)
            linhas.append(
                "Na rede de casa ele anunciou: %s. "
                "IP descoberto de verdade, sem chute."
                % nomes)
        else:
            linhas.append(
                "Na rede, nenhum Roku anunciou agora "
                "e a pista de IP não respondeu como "
                "Roku — não invento IP. Confere o "
                "Roku ligado na Samsung da sala, no "
                "mesmo wifi/cabo, o IP na tela dele "
                "(Configurações → Rede) e diz "
                "'procura o roku' de novo.")
        if acao == "roku_guia":
            linhas.append(_guia_texto(ip))
            resultado["ok"] = True
        elif acao == "roku_testar":
            linhas.append(
                "Sem entidade Roku no HA não testo "
                "nada, Senhor — primeiro conecta: "
                "diz 'conecta o roku da sala'.")
        elif acao == "roku_conectar" and ip:
            linhas.append(
                "Plano, Senhor: adicionar a "
                "integração oficial Roku no "
                "assistente da casa com o IP %s "
                "(manual), conferir a entidade "
                "media_player/remote que aparecer e "
                "guardar 'tv da sala'. API primeiro; "
                "se ela não deixar, abro a página "
                "com foco conferido e guio seu "
                "clique. Sem senha. Diz 'sim' pra "
                "ESSA adição que eu faço — sem seu "
                "sim, não adiciono nada." % ip)
            resultado["pendente"] = {
                "tipo": "ha_roku_adicionar", "ip": ip,
                "nome": rede[0].get("nome") or "",
                "suave": True}
            resultado["ok"] = True
        elif acao == "roku_conectar":
            linhas.append(_guia_texto(""))
        else:  # descobrir/estado
            if ip:
                linhas.append(
                    "Diz 'conecta o roku da sala' que "
                    "eu mostro o plano e peço seu sim "
                    "pra adicionar pelo IP %s." % ip)
            resultado["ok"] = True
        resultado["texto"] = "\n".join(linhas)
        resultado["diario"] = (
            "Roku sala: sem entidade no HA; rede %s."
            % (ip or "sem anuncio"))
        return resultado
    except Exception as exc:
        resultado["texto"] = (
            "Tropecei procurando o Roku da sala, "
            "Senhor (%s) — nada foi adicionado nem "
            "mexido. Diz 'procura o roku' de novo."
            % type(exc).__name__)
        resultado["diario"] = "Roku sala tropecou."
        return resultado


# ------------------------------------------------- com o sim --
def _schema_so_host(dados):
    """True se o formulario do fluxo so pede host
    (ou nao mostra schema). Senha/outro campo =
    False: paro, nunca digito segredo."""
    schema = (dados or {}).get("data_schema")
    if schema is None:
        return True
    if not isinstance(schema, list):
        return False
    for campo in schema:
        if not isinstance(campo, dict):
            continue
        nome = str(campo.get("name") or "").lower()
        if nome not in ("host",):
            return False
    return True


def _guia_navegador(resultado, cliente, ip, causa,
                   abridor=None, runner=None,
                   which=None, dormir=None):
    """Reserva: abre Dispositivos e servicos no
    navegador (allowlist HA) conferindo o foco e
    guia o clique dele. Nao clica as cegas, nao
    digita senha/IP por ele."""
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
    resultado["texto"] = (
        "Com seu sim, Senhor, mas não adicionei "
        "pela API: %s. %s Agora é com o senhor: "
        "Configurações → Dispositivos e serviços → "
        "Adicionar integração → Roku → digita o IP "
        "%s → Enviar. Eu não cliquei nem digitei "
        "nada — sem localizador seguro não clico às "
        "cegas, e senha nunca. Depois diz 'procura "
        "o roku' que eu confiro a entidade e guardo "
        "'tv da sala'."
        % (causa,
           "Abri a página do assistente da casa, "
           "título conferido."
           if abertura.get("conferido") else
           "Abri a página, mas o título não "
           "conferiu — confere se é o assistente "
           "da casa antes de clicar."
           if abertura.get("abriu") else
           "Não consegui abrir a página no "
           "navegador — abre o assistente da casa "
           "aí.", ip))
    resultado["diario"] = (
        "Roku sala com sim: API nao adicionou (%s); "
        "guiei no navegador, nada adicionado por "
        "mim." % causa)
    return resultado


def _adicionar_com_sim(pendente, resultado, cfg=None,
                       pasta=None, transporte=None,
                       abridor=None, runner=None,
                       which=None, dormir=None):
    ip = str(pendente.get("ip") or "").strip()
    if not _ip_privado_valido(ip):
        resultado["texto"] = (
            "Com seu sim, mas o IP guardado não "
            "serve, Senhor — não adicionei nada. "
            "Diz 'conecta o roku da sala' que eu "
            "descubro de novo.")
        resultado["diario"] = "Roku sim: IP invalido."
        return resultado
    cliente, classificadas, causa = _ler_ha(
        cfg=cfg, pasta=pasta, transporte=transporte)
    if causa:
        resultado["texto"] = (
            "Com seu sim, mas não adicionei, "
            "Senhor: %s. Nada foi mexido."
            % _causa_texto(causa, cliente.host or ""))
        resultado["diario"] = (
            "Roku sim: HA fora (%s)." % causa)
        return resultado
    ent = _entidade_roku_principal(
        classificadas, cfg=cfg, pasta=pasta)
    if ent is not None:
        _guardar_apelido(ent["entity_id"], cfg=cfg,
                         pasta=pasta)
        resultado["texto"] = (
            "Conferi de novo, Senhor: o Roku da "
            "sala já tá no assistente da casa (%s, "
            "%s, estado %s). Não adicionei de novo; "
            "apelido 'tv da sala' guardado."
            % (ent["nome"], ent["entity_id"],
               ent["estado"] or "?"))
        resultado["ok"] = True
        resultado["diario"] = "Roku sim: ja existia."
        return resultado
    # API preferida: fluxo de configuracao oficial.
    try:
        status, dados, erro = cliente._chamar(
            "POST", "/api/config/config_entries/flow",
            {"handler": "roku",
             "show_advanced_options": False})
    except Exception:
        status, dados, erro = 0, None, "sem resposta"
    if erro or status not in (200, 201) \
            or not isinstance(dados, dict):
        return _guia_navegador(
            resultado, cliente, ip,
            "o fluxo de configuração respondeu %s"
            % (status or "sem resposta"),
            abridor=abridor, runner=runner,
            which=which, dormir=dormir)
    tipo_fluxo = str(dados.get("type") or "")
    if tipo_fluxo == "create_entry":
        return _conferir_apos_adicionar(
            resultado, cfg, pasta, transporte, ip)
    flow_id = str(dados.get("flow_id") or "")
    if tipo_fluxo != "form" or not flow_id:
        return _guia_navegador(
            resultado, cliente, ip,
            "o fluxo veio '%s', sem formulário do IP"
            % (tipo_fluxo or "?"),
            abridor=abridor, runner=runner,
            which=which, dormir=dormir)
    if not _schema_so_host(dados):
        return _guia_navegador(
            resultado, cliente, ip,
            "o formulário pediu campo além do IP "
            "(não digito senha/código)",
            abridor=abridor, runner=runner,
            which=which, dormir=dormir)
    try:
        status, dados, erro = cliente._chamar(
            "POST",
            "/api/config/config_entries/flow/"
            + flow_id, {"host": ip})
    except Exception:
        status, dados, erro = 0, None, "sem resposta"
    if erro or status not in (200, 201) \
            or not isinstance(dados, dict):
        return _guia_navegador(
            resultado, cliente, ip,
            "enviar o IP respondeu %s"
            % (status or "sem resposta"),
            abridor=abridor, runner=runner,
            which=which, dormir=dormir)
    tipo_fluxo = str(dados.get("type") or "")
    if tipo_fluxo == "create_entry":
        return _conferir_apos_adicionar(
            resultado, cfg, pasta, transporte, ip)
    erros = dados.get("errors") or {}
    detalhe = ""
    if isinstance(erros, dict) and erros:
        detalhe = " (%s)" % ", ".join(
            "%s: %s" % (k, v)
            for k, v in list(erros.items())[:2])
    return _guia_navegador(
        resultado, cliente, ip,
        "o HA não concluiu a adição%s" % detalhe,
        abridor=abridor, runner=runner, which=which,
        dormir=dormir)


def _conferir_apos_adicionar(resultado, cfg, pasta,
                             transporte, ip):
    """Efeito conferido: relê as entidades e só diz
    conectado se a media_player/remote Roku veio."""
    _cliente, classificadas, causa = _ler_ha(
        cfg=cfg, pasta=pasta, transporte=transporte)
    ent = None
    if not causa:
        ent = _entidade_roku_principal(
            classificadas, cfg=cfg, pasta=pasta)
    if ent is None:
        resultado["texto"] = (
            "Com seu sim, adicionei a integração "
            "Roku pelo IP %s, Senhor, mas a entidade "
            "ainda não apareceu na releitura — não "
            "finjo que conectou. Confere em "
            "Configurações → Dispositivos e "
            "serviços → Roku e diz 'procura o roku' "
            "que eu confiro de novo." % ip)
        resultado["diario"] = (
            "Roku sim: integracao criada, entidade "
            "nao apareceu na releitura.")
        return resultado
    _guardar_apelido(ent["entity_id"], cfg=cfg,
                     pasta=pasta)
    linhas = [
        "Pronto, Senhor: adicionei o Roku da sala "
        "no assistente da casa pelo IP %s e conferi "
        "— %s (%s, estado %s). Apelido guardado: "
        "'tv da sala' / 'roku sala'. Fiz direto, "
        "sem navegador."
        % (ip, ent["nome"], ent["entity_id"],
           ent["estado"] or "?")]
    linhas.extend(_linhas_diferenca(classificadas))
    linhas.append(
        "Diz 'testa o roku da sala' que eu mostro "
        "o plano (ligar/volume/app anunciado/"
        "desligar) e peço seu sim.")
    resultado["texto"] = "\n".join(linhas)
    resultado["ok"] = True
    resultado["diario"] = (
        "Roku sala adicionado e conferido: %s."
        % ent["entity_id"])
    return resultado


def _testar_com_sim(pendente, resultado, cfg=None,
                    pasta=None, transporte=None,
                    dormir=None):
    import casa_ha as _casa
    dormir = dormir or time.sleep
    entity_id = str(pendente.get("entity_id") or "")
    app_pedido = str(pendente.get("app") or "")
    cliente, classificadas, causa = _ler_ha(
        cfg=cfg, pasta=pasta, transporte=transporte)
    if causa:
        resultado["texto"] = (
            "Com seu sim, mas não testei, Senhor: "
            "%s. Nada foi mexido."
            % _causa_texto(causa, cliente.host or ""))
        resultado["diario"] = "Roku teste: HA fora."
        return resultado
    ent = _entidade_roku_principal(
        classificadas, cfg=cfg, pasta=pasta)
    if ent is None or ent["entity_id"] != entity_id \
            or ent["dominio"] != "media_player":
        resultado["texto"] = (
            "Com seu sim, mas não testei, Senhor: "
            "a media_player Roku da sala não veio "
            "na releitura (Samsung DLNA e Philips "
            "do quarto eu não testo como Roku). "
            "Diz 'procura o roku' que eu confiro.")
        resultado["diario"] = (
            "Roku teste: entidade nao conferiu.")
        return resultado
    anunciados = _casa.servicos_anunciados(cliente)
    if anunciados is None:
        resultado["texto"] = (
            "Com seu sim, mas não testei, Senhor: "
            "não consegui ler os serviços "
            "anunciados pelo HA — não chamo às "
            "cegas. Diz 'testa o roku da sala' de "
            "novo daqui a pouco.")
        resultado["diario"] = (
            "Roku teste: servicos nao lidos.")
        return resultado

    def reler():
        return cliente.estado_entidade(entity_id)

    def chamar(servico, dados=None):
        if "media_player.%s" % servico \
                not in anunciados:
            return False, "serviço não anunciado"
        corpo = {"entity_id": entity_id}
        corpo.update(dados or {})
        ok, _erro = cliente.servico(
            "media_player", servico, corpo)
        return ok, ("" if ok else "HA recusou "
                    "(HTTP %s)" % (
                        cliente.ultimo_status
                        or "sem resposta"))

    linhas = ["Teste do Roku da sala, Senhor (%s):"
              % ent["nome"]]
    tudo_ok = True

    # 1) Ligar (ou ja ligada), conferindo estado.
    bruto = reler() or {}
    estado = str(bruto.get("state") or "")
    if estado in _casa._ESTADOS_TV_LIGADA:
        linhas.append("✓ Ligar: já tava ligada "
                      "(%s), conferi." % estado)
    else:
        ok, motivo = chamar("turn_on")
        confirmado = False
        if ok:
            for i in range(6):
                dormir(0.8 if i else 0.4)
                bruto = reler() or {}
                if str(bruto.get("state") or "") in \
                        _casa._ESTADOS_TV_LIGADA:
                    confirmado = True
                    break
        if confirmado:
            linhas.append("✓ Ligar: ligou e "
                          "conferi no estado.")
        else:
            tudo_ok = False
            linhas.append(
                "✗ Ligar: %s. Confere o Roku na "
                "tomada/wifi da sala."
                % (motivo or "não confirmou ligada "
                   "na releitura"))

    # 2) Volume: feature + servico anunciados,
    # efeito = volume_level mudou na releitura.
    bruto = reler() or {}
    attrs = bruto.get("attributes") or {}
    if not _casa._tem_feature(
            attrs, _casa._FEATURE_VOLUME_STEP):
        linhas.append(
            "– Volume: ela não anuncia volume_step "
            "— não chamei nada.")
    else:
        antes = attrs.get("volume_level")
        ok, motivo = chamar("volume_up")
        mudou = False
        if ok:
            dormir(0.6)
            depois = (reler() or {}).get(
                "attributes") or {}
            nivel = depois.get("volume_level")
            mudou = isinstance(antes, (int, float)) \
                and isinstance(nivel, (int, float)) \
                and nivel > antes
        if mudou:
            linhas.append(
                "✓ Volume: subiu e conferi "
                "(%s → %s)." % (antes, nivel))
        else:
            tudo_ok = False
            linhas.append(
                "✗ Volume: %s. Confere na tela da "
                "sala se mexeu."
                % (motivo or "mandei, mas o nível "
                   "não confirmou na releitura"))

    # 3) App: so o anunciado nesta entidade.
    bruto = reler() or {}
    attrs = bruto.get("attributes") or {}
    apps_anunciados = [a["nome"] for a in
                       _casa._apps_anunciados(attrs)]
    candidatos = ([app_pedido] if app_pedido
                  else ["YouTube", "Netflix"])
    app_escolhido = ""
    caminho = None
    for candidato in candidatos:
        caminho = _casa._caminho_app_anunciado(
            attrs, candidato, servicos=anunciados)
        if caminho is not None:
            app_escolhido = candidato
            break
    if caminho is None:
        linhas.append(
            "– App: %s não anunciado nela%s — não "
            "chutei source nem abri no outro "
            "destino."
            % (" / ".join(candidatos),
               " (anuncia: %s)" % ", ".join(
                   apps_anunciados[:8])
               if apps_anunciados else
               " (nenhum app anunciado)"))
    else:
        if caminho["via"] == "select_source":
            ok, motivo = chamar(
                "select_source",
                {"source": caminho["source"]})
        else:
            ok, motivo = chamar(
                "play_media",
                {"media_content_id":
                 caminho["content_id"],
                 "media_content_type":
                 caminho["content_type"]})
        confirmado = False
        if ok:
            for i in range(6):
                dormir(0.8 if i else 0.4)
                bruto = reler() or {}
                if _casa._app_em_foco_ha(
                        bruto.get("attributes") or {},
                        app_escolhido):
                    confirmado = True
                    break
        if confirmado:
            linhas.append(
                "✓ App: abri %s (anunciado) e "
                "conferi no estado." % app_escolhido)
        else:
            tudo_ok = False
            linhas.append(
                "✗ App: %s. Não confirmo sem "
                "evidência, Senhor — se abriu aí "
                "na sala, diz 'abriu' que eu "
                "registro; se não abriu, diz "
                "'não abriu'."
                % (motivo or
                   "mandei abrir %s, mas não "
                   "confirmou no estado"
                   % app_escolhido))

    # 4) Desligar, conferindo estado.
    ok, motivo = chamar("turn_off")
    confirmado = False
    if ok:
        for i in range(6):
            dormir(0.8 if i else 0.4)
            bruto = reler() or {}
            if str(bruto.get("state") or "") in \
                    _casa._ESTADOS_TV_DESLIGADA:
                confirmado = True
                break
    if confirmado:
        linhas.append("✓ Desligar: desligou e "
                      "conferi no estado.")
    else:
        tudo_ok = False
        linhas.append(
            "✗ Desligar: %s. Confere ela na sala."
            % (motivo or "não confirmou desligada "
               "na releitura"))
    linhas.extend(_linhas_diferenca(classificadas))
    resultado["texto"] = "\n".join(linhas)
    resultado["ok"] = tudo_ok
    resultado["diario"] = (
        "Roku sala teste com sim: %s."
        % ("tudo conferido" if tudo_ok
           else "algum passo nao confirmou"))
    if not tudo_ok:
        resultado["relatorio_erro"] = {
            "area": "casa_roku",
            "tentou": "testar Roku da sala "
                      "(ligar/volume/app/desligar)",
            "aconteceu": "algum passo nao confirmou "
                         "na releitura do estado",
            "causa_possivel": "Roku fora do wifi, "
                              "feature/app nao "
                              "anunciado ou HA "
                              "recusou servico"}
    return resultado


def executar_confirmado(pendente, cfg=None, pasta=None,
                        transporte=None, descoberta=None,
                        dormir=None, abridor=None,
                        runner=None, which=None,
                        origem="conversa", agora=None):
    """So chega com o 'sim' explicito dele pra
    aquela acao. Executa SO ela e confere."""
    pendente = dict(pendente or {})
    resultado = _resultado_base()
    tipo = pendente.get("tipo")
    try:
        if tipo == "ha_roku_adicionar":
            return _adicionar_com_sim(
                pendente, resultado, cfg=cfg,
                pasta=pasta, transporte=transporte,
                abridor=abridor, runner=runner,
                which=which, dormir=dormir)
        if tipo == "ha_roku_testar":
            return _testar_com_sim(
                pendente, resultado, cfg=cfg,
                pasta=pasta, transporte=transporte,
                dormir=dormir)
    except Exception as exc:
        resultado["texto"] = (
            "Com seu sim, tropecei no Roku da sala, "
            "Senhor (%s) — não confirmo nada. Diz "
            "'procura o roku' que eu confiro o "
            "estado de verdade." % type(exc).__name__)
        resultado["diario"] = "Roku sim tropecou."
        return resultado
    resultado["texto"] = (
        "Não reconheci essa confirmação do Roku, "
        "Senhor — não fiz nada.")
    return resultado


# ------------------------------------------------- ECP reserva --
# Nomes canonicos dos 8 apps da foto do Senhor
# (pagina 1 de 8 do Roku da sala). select_source
# do HA Roku aceita nome ou ID (docs HA); com a
# source_list vazia (apps so a cada 15 min), o
# nome documentado + foto dele nao e chute cego.
APPS_SALA_CANONICOS = {
    "guiaaovivo": "Guia de TV ao vivo",
    "netflix": "Netflix",
    "primevideo": "Prime Video",
    "paramountplus": "Paramount+",
    "adrenalinapura": "Adrenalina Pura+",
    "crunchyroll": "Crunchyroll",
    "wifidisplaysink": "Espelhamento de tela",
    "youtube": "YouTube",
}

GUIA_PERMISSIVO = (
    "No Roku: Configurações → Sistema → "
    "Configurações avançadas do sistema → "
    "Controle por aplicativos móveis → Acesso "
    "à rede → Permissivo. Depois diz de novo "
    "que eu tento.")


def _ecp_pedido(ip, metodo, caminho,
                transporte=None, timeout=2.0):
    """(status, texto) do ECP local do Roku.
    So IP privado conhecido/descoberto e caminho
    da allowlist; sem senha. transporte
    injetavel: (metodo, url, timeout) ->
    (status, texto) ou texto."""
    if not _ip_privado_valido(ip):
        return 0, ""
    if not re.fullmatch(
            r"(?:query/apps|query/active-app|"
            r"launch/[A-Za-z0-9_-]+)", caminho or ""):
        return 0, ""
    url = "http://%s:8060/%s" % (ip, caminho)
    try:
        if transporte is not None:
            resp = transporte(metodo, url, timeout)
            if isinstance(resp, tuple):
                return int(resp[0] or 0), str(
                    resp[1] or "")
            return 200, str(resp or "")
        pedido = urllib.request.Request(
            url, method=metodo,
            headers={"User-Agent": "Ultron"})
        with urllib.request.urlopen(
                pedido, timeout=timeout) as resp:
            return int(resp.status or 200), \
                resp.read(262144).decode(
                    "utf-8", "ignore")
    except Exception as exc:
        codigo = getattr(exc, "code", 0)
        return int(codigo or 0), ""


def _parse_apps_ecp(xml_texto):
    """[{id, nome}] do query/apps real. Serial/
    MAC nao existem aqui e nunca sao guardados."""
    apps = []
    try:
        raiz = _ET.fromstring(str(xml_texto or ""))
    except Exception:
        return apps
    for el in raiz.iter("app"):
        ident = str(el.get("id") or "").strip()
        nome = str(el.text or "").strip()
        if ident and nome:
            apps.append({"id": ident,
                         "nome": nome[:80]})
    return apps


def _parse_active_app_ecp(xml_texto):
    """{id, nome} do query/active-app ou {}."""
    try:
        raiz = _ET.fromstring(str(xml_texto or ""))
    except Exception:
        return {}
    for el in raiz.iter("app"):
        return {"id": str(el.get("id") or ""),
                "nome": str(el.text or "").strip()}
    return {}


def _casar_app_ecp(apps, app_nome):
    """App real da lista ECP pelo nome falado/
    alias conhecido, ou None."""
    try:
        import tv_apps as _ta
        chave = _ta.chave_do_nome(app_nome)
    except Exception:
        _ta, chave = None, ""
    alvo = _norm(app_nome)
    for app in apps or []:
        if _norm(app["nome"]) == alvo:
            return app
        if chave and _ta is not None and \
                _ta.chave_do_nome(app["nome"]) == chave:
            return app
    return None


def inventario_apps_ecp(ip=None, transporte=None):
    """Lista REAL de apps do Roku via ECP
    (query/apps). {ok, apps, categoria, detalhe}"""
    ip = str(ip or PISTA_IP_ROKU).strip()
    status, texto = _ecp_pedido(
        ip, "GET", "query/apps", transporte)
    apps = _parse_apps_ecp(texto) \
        if status == 200 else []
    if apps:
        return {"ok": True, "apps": apps,
                "categoria": "ok", "ip": ip,
                "detalhe": ""}
    return {"ok": False, "apps": [], "ip": ip,
            "categoria": ("recusou" if status
                          else "sem_resposta"),
            "detalhe": (
                "ECP respondeu HTTP %s" % status
                if status else
                "ECP não respondeu em %s:8060" % ip)}


def abrir_app_ecp(app_nome, ip=None,
                  transporte=None, dormir=None):
    """Reserva ECP confessada da sala: query/apps
    real -> launch/<id> casado -> confere
    query/active-app. Sucesso so com evidencia."""
    dormir = dormir or time.sleep
    ip = str(ip or PISTA_IP_ROKU).strip()
    inv = inventario_apps_ecp(ip, transporte)
    if not inv["ok"]:
        return {"ok": False, "aceito": False,
                "categoria": inv["categoria"],
                "texto": (
                    "reserva ECP não listou os apps "
                    "(%s). %s"
                    % (inv["detalhe"],
                       GUIA_PERMISSIVO)),
                "apps": []}
    app = _casar_app_ecp(inv["apps"], app_nome)
    if app is None:
        nomes = ", ".join(a["nome"]
                          for a in inv["apps"][:12])
        return {"ok": False, "aceito": False,
                "categoria": "nao_instalado",
                "texto": (
                    "reserva ECP listou de verdade "
                    "e %s não tá instalado no Roku "
                    "(tem: %s)" % (app_nome, nomes)),
                "apps": inv["apps"]}
    status, _t = _ecp_pedido(
        ip, "POST", "launch/" + app["id"],
        transporte)
    if status not in (200, 201, 204):
        return {"ok": False, "aceito": False,
                "categoria": ("recusou" if status
                              else "sem_resposta"),
                "texto": (
                    "reserva ECP achou %s (id %s), "
                    "mas o launch %s. %s"
                    % (app["nome"], app["id"],
                       "respondeu HTTP %s" % status
                       if status else
                       "não respondeu",
                       GUIA_PERMISSIVO)),
                "apps": inv["apps"]}
    for i in range(7):
        dormir(0.6 if i else 0.4)
        st, texto = _ecp_pedido(
            ip, "GET", "query/active-app",
            transporte)
        ativo = _parse_active_app_ecp(texto) \
            if st == 200 else {}
        if ativo and (ativo.get("id") == app["id"]
                      or _casar_app_ecp(
                          [ativo], app_nome)):
            return {"ok": True, "aceito": True,
                    "categoria": "ok",
                    "texto": (
                        "foi reserva ECP local, não "
                        "foi o assistente da casa: "
                        "abri %s no Roku (id %s, "
                        "conferi no active-app)"
                        % (app["nome"], app["id"])),
                    "apps": inv["apps"]}
    return {"ok": False, "aceito": True,
            "categoria": "mandou_sem_confirmar",
            "texto": (
                "reserva ECP mandou abrir %s (id "
                "%s), mas o active-app não "
                "confirmou" % (app["nome"],
                               app["id"])),
            "apps": inv["apps"]}
