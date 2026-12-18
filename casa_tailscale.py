# casa_tailscale.py — Ultron v7.17.8
# v7.17.8: real v7.17.7 esperou so 12s (log
# estavel declarou livre com job vivo), Abrir
# link nao abriu nada (link fora da cauda de 80
# linhas / formato nao reconhecido). Agora:
# espera minutos com progresso ao dono, so livre
# sem job na casa (GET /jobs) ou estabilidade
# longa, diagnostico travado estado+cauda
# sanitizada, link procurado no log INTEIRO em
# qualquer formato, Abrir link gera se preciso
# e abre no navegador (xdg-open de reserva).
# Link so dono/navegador, apaga ao conectar/
# expirar. Casa nunca reinicia nisso.
# v7.17.7: erro real 'Another job running app
# tailscale': ja havia trabalho do app rodando na
# casa e ele empilhava restart/stop/start. Agora
# espera SO lendo estado+log (limitado), le o link
# enquanto inicia, so age depois que o trabalho
# termina; estourou a espera, confessa o erro
# exato sanitizado. Casa nunca reinicia nisso.
# v7.17.6: falha real v7.17.4 'manda link' ->
# restart recusado. Causa provavel: app parado/
# erro nao aceita /restart no Supervisor (o
# quiosque ja tratava; aqui faltava). Agora:
# redescobre slug, le estado, parado=inicia,
# restart recusado=para+inicia, confere estado,
# erro exato sanitizado na resposta. Casa nunca.
# v7.17.4: bug real 00:04 'reinicia o tailscale
# na casa' caia no reinicio COMPLETO da casa
# (reconhecer nao tinha o verbo). Agora reinicia/
# inicia/para + tailscale = SO o app. E 'manda o
# link' sem link no log: ele reinicia o app
# sozinho pra gerar link novo e manda (fazer tudo).
# Ordem do Senhor (17/12 22:07): "Faz o ultron
# instalar" o Tailscale (acesso remoto gratis,
# escolha corrigida dele; Nabu Casa foi clique
# errado). App comunitario oficial da loja do
# Home Assistant (hassio-addons), slug lido da loja
# em tempo real, nunca chutado. Instala, liga
# iniciar no boot + watchdog, inicia, le o log e
# mostra o link de autorizacao SO na tela do PC
# (janelinha local): nunca Telegram/chat/log/
# Diario/print. Senha da conta Tailscale: nunca
# peço, nunca vejo — ele aprova na conta dele.
# Chave de autenticacao so se ele escolher, colada
# mascarada na tela local (fluxo de segredo dele).
# Desfazer: "para o tailscale" (para, reversivel)
# e "desinstala o tailscale" (remove o app).
# v7.16.9: consulta e SOMENTE leitura (estado +
# cauda do log), nunca inicia/reinicia app nem
# grava estado/Diario, e sempre devolve resposta
# final: conectado, esperando autorizacao ou
# parado com a causa. Link so no dialogo local.
# v7.17.0: ordem do Senhor 23:29 "Faz ele clicar
# no link": achou link de autorizacao, ele abre
# sozinho no navegador padrao do PC (uma vez por
# episodio) e avisa "aprove na sua conta".
# "abre o link do tailscale" reabre. Nunca digita
# senha/codigo, nunca aprova a conta por ele.
# v7.17.2: ordem do Senhor 23:46 (na rua):
# "manda o link pro meu Telegram que aprovo da
# rua". Padrao continua navegador do PC; SO no
# comando explicito "manda o link do tailscale
# no telegram" o link vai pro Telegram DO DONO,
# com aviso que expira, e a mensagem e apagada
# quando conectar (ou ao expirar a espera).
# Link nunca em log/Diario/relato.
import json
import os
import re
import time

REPOSITORIO = "https://github.com/hassio-addons/repository"
ARQUIVO_ESTADO = "casa_tailscale_estado.json"
_RE_AUTH = re.compile(
    r"https://login\.tailscale\.com/"
    r"[A-Za-z0-9._~%+\-/]+")
# Qualquer formato no log: sem esquema, http,
# escapado (https:\/\/), quebrado em linhas,
# pontuacao colada no fim.
_RE_AUTH_SOLTO = re.compile(
    r"(?:https?\s*:\s*/\s*/\s*)?"
    r"login\s*\.\s*tailscale\s*\.\s*com"
    r"(?:\s*/\s*[A-Za-z0-9._~%+\-]+)+", re.I)
_RE_IP_TAILNET = re.compile(
    r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])"
    r"\.\d{1,3}\.\d{1,3}\b")
_RE_HOST_TAILNET = re.compile(
    r"\b[a-z0-9][a-z0-9\-]*\.[a-z0-9\-]+\.ts\.net\b",
    re.I)
_DIALOGOS_AUTH_ABERTOS = []
# Hashes (nunca o link) ja abertos neste episodio:
# nao reabre o navegador a cada consulta.
_LINKS_AUTH_ABERTOS = set()
# Mensagem do link no Telegram do dono aguardando
# aprovacao: so message_id + hash, nunca o link.
_LINK_TELEGRAM_PENDENTE = {}


def _norm(texto):
    import casa_ha as _casa
    return _casa._sem_acento(
        str(texto or "").lower()).strip()


def reconhecer(texto):
    """'instala o tailscale na casa'/'acesso remoto
    gratis'/consulta/parar/desinstalar, ou None.
    Pergunta nao instala; negacao nao executa."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    t = _norm(bruto)
    alvo = ("tailscale" in t or "tail scale" in t
            or re.search(r"\bacesso remoto\b", t))
    if not alvo:
        return None
    if re.search(r"\b(nao|nunca|nem)\b.*\b(instala|"
                 r"instalar|coloca|colocar|liga|"
                 r"ligar|ativa|ativar|reinicia|"
                 r"reiniciar|inicia|iniciar|para|"
                 r"parar)\b", t):
        return {"tipo": "tailscale_casa",
                "acao": "negado"}
    if re.search(r"\b(desinstala|desinstalar|"
                 r"remove|remover|tira|tirar)\b.*"
                 r"\btailscale\b", t):
        return {"tipo": "tailscale_casa",
                "acao": "desinstalar"}
    if re.search(r"\b(reinicia|reiniciar|reinicio|"
                 r"reboot|restart)\b", t):
        # SO o app Tailscale, nunca a casa/servidor:
        # 'reinicia o tailscale na casa' e 'reinicia
        # so o tailscale na casa' (foto 00:04).
        return {"tipo": "tailscale_casa",
                "acao": "reiniciar"}
    if re.search(r"\b(inicia|iniciar|comeca|"
                 r"comecar)\b", t):
        return {"tipo": "tailscale_casa",
                "acao": "iniciar"}
    if re.search(r"\b(para|parar|desliga|desligar|"
                 r"desativa|desativar)\b.*"
                 r"\btailscale\b", t):
        return {"tipo": "tailscale_casa",
                "acao": "parar"}
    if re.search(r"\b(manda|mandar|envia|enviar|"
                 r"passa|passar)\b.*\blink\b.*"
                 r"\btelegram\b", t) or re.search(
            r"\blink\b.*\btelegram\b", t):
        if re.search(r"\b(nao|nunca|nem)\b.*"
                     r"\b(manda|envia|passa)\b", t):
            return {"tipo": "tailscale_casa",
                    "acao": "negado"}
        return {"tipo": "tailscale_casa",
                "acao": "enviar_link_telegram"}
    if re.search(r"\b(abre|abrir|clica|clicar|"
                 r"mostra|mostrar)\b.*\blink\b", t) \
            or re.search(
                r"\blink\b.*\b(abre|abrir|clica|"
                r"clicar)\b", t):
        return {"tipo": "tailscale_casa",
                "acao": "abrir_link"}
    if re.search(r"\b(ta|esta|tah)\b.*\b(rodando|"
                 r"ligado|conectado|funcionando)\b",
                 t) or re.search(
            r"\b(qual|como)\b.*\b(estado|status|"
            r"endereco|ip)\b.*\btailscale\b", t) or \
            re.search(r"\btailscale\b.*\b(estado|"
                      r"status|conectado)\b", t):
        return {"tipo": "tailscale_casa",
                "acao": "consulta"}
    if re.search(r"\b(instala|instalar|coloca|"
                 r"colocar|poe|configura|configurar|"
                 r"ativa|ativar|liga|ligar|quero)\b",
                 t) or t in ("acesso remoto gratis",
                             "tailscale na casa"):
        return {"tipo": "tailscale_casa",
                "acao": "instalar"}
    return None


# Instalar/iniciar app na casa fraca demora bem
# mais que o timeout padrao do cliente (3s): a
# instalacao real estourou 22:46. Operacao lenta
# ganha timeout longo e, se mesmo assim estourar,
# confere o estado real antes de confessar falha
# (o Supervisor pode ter terminado por tras).
TIMEOUT_LENTO_S = 300


def _sup(cliente, transporte_ws, id_pedido, endpoint,
         metodo="get", dados=None, timeout=None):
    import casa_painel as _painel
    return _painel._supervisor(
        cliente, transporte_ws, id_pedido, endpoint,
        metodo, dados, timeout=timeout)


def _eh_timeout(codigo, erro):
    blob = (str(codigo or "") + " "
            + str(erro or "")).lower()
    return any(x in blob for x in (
        "timeout", "timed out", "sem_resposta",
        "sem resposta", "estourou"))


def _lista(dados, chave):
    if isinstance(dados, dict):
        valor = dados.get(chave)
        return valor if isinstance(valor, list) else []
    return dados if isinstance(dados, list) else []


def _achar_instalado(cliente, transporte_ws):
    dados, codigo, erro = _sup(
        cliente, transporte_ws, 71, "/addons")
    if dados is None:
        return None, codigo, erro
    candidatos = [app for app in _lista(dados, "addons")
                  if isinstance(app, dict)
                  and "tailscale" in (
                      str(app.get("name") or "") + " "
                      + str(app.get("slug") or "")
                      ).lower()
                  and str(app.get("slug") or "")]
    if not candidatos:
        return None, "", ""
    # Slug real redescoberto a cada vez (nunca
    # guardado/chutado); prefere o comunitario
    # *_tailscale / nome exato Tailscale.
    for app in candidatos:
        if str(app.get("slug") or "").endswith(
                "_tailscale") or str(
                app.get("name") or "").strip(
                ).lower() == "tailscale":
            return app, "", ""
    return candidatos[0], "", ""


def _achar_na_loja(cliente, transporte_ws):
    dados, codigo, erro = _sup(
        cliente, transporte_ws, 72, "/store/addons")
    if dados is None:
        return None, codigo, erro
    candidatos = []
    for app in _lista(dados, "addons"):
        if not isinstance(app, dict):
            continue
        blob = (str(app.get("name") or "") + " "
                + str(app.get("slug") or "")).lower()
        if "tailscale" in blob:
            candidatos.append(app)
    if not candidatos:
        return None, "", ""
    # Prefere o comunitario hassio-addons.
    for app in candidatos:
        if "hassio" in str(
                app.get("repository") or "").lower() \
                or str(app.get("slug") or "").endswith(
                    "_tailscale"):
            return app, "", ""
    return candidatos[0], "", ""


def _garantir_repositorio(cliente, transporte_ws):
    """(ok, detalhe): repositorio comunitario na
    loja; adiciona so se faltar."""
    dados, codigo, erro = _sup(
        cliente, transporte_ws, 73,
        "/store/repositories")
    if dados is not None:
        for repo in _lista(dados, "repositories"):
            url = str((repo or {}).get("url")
                      or (repo or {}).get("source")
                      or "").rstrip("/")
            if url.lower() == REPOSITORIO.lower():
                return True, "ja_estava"
    _d, codigo, erro = _sup(
        cliente, transporte_ws, 74,
        "/store/repositories", "post",
        {"repository": REPOSITORIO})
    if codigo:
        return False, (erro or codigo)[:100]
    _sup(cliente, transporte_ws, 75,
         "/store/reload", "post")
    return True, "adicionado"


def _info(cliente, transporte_ws, slug, id_pedido=76):
    dados, codigo, erro = _sup(
        cliente, transporte_ws, id_pedido,
        "/addons/%s/info" % slug)
    if dados is None or not isinstance(dados, dict):
        return None, codigo or "sem_resposta", erro
    return dados, "", ""


def _logs(cliente, transporte_ws, slug, id_pedido=77):
    dados, codigo, erro = _sup(
        cliente, transporte_ws, id_pedido,
        "/addons/%s/logs" % slug)
    if dados is None:
        return "", codigo, erro
    if isinstance(dados, dict):
        texto = dados.get("logs") or dados.get("log") \
            or ""
        if isinstance(texto, list):
            texto = "\n".join(str(x) for x in texto)
        return str(texto), "", ""
    return str(dados), "", ""


def _esperar_instalado(cliente, transporte_ws,
                       dormir, tentativas, espera,
                       progresso=None):
    """Poll pos-timeout: (app_ou_None). O
    Supervisor continua instalando mesmo se a
    nossa espera estourou."""
    for i in range(max(1, int(tentativas))):
        app, codigo, _e = _achar_instalado(
            cliente, transporte_ws)
        if app:
            return app
        if progresso is not None and i % 5 == 4:
            try:
                progresso(
                    "Ainda instalando o Tailscale na "
                    "casa, Senhor — conferindo…")
            except Exception:
                pass
        dormir(espera)
    return None


def _esperar_estado(cliente, transporte_ws, slug,
                    dormir, tentativas, espera,
                    estados=("started", "running")):
    for _i in range(max(1, int(tentativas))):
        info, _c, _e = _info(
            cliente, transporte_ws, slug, 140)
        if str((info or {}).get("state") or "") \
                in estados:
            return info
        dormir(espera)
    return None


def _extrair_auth_url(logs):
    """Ultimo link de autorizacao do log INTEIRO,
    em qualquer formato, normalizado pra https
    oficial. Se a conexao nasceu DEPOIS do link,
    o link velho nao conta mais."""
    texto = str(logs or "")
    texto = texto.replace("\\/", "/").replace(
        "&amp;", "&").replace("\u200b", "")
    achados = []
    for m in _RE_AUTH_SOLTO.finditer(texto):
        bruto = re.sub(r"\s+", "", m.group(0))
        bruto = bruto.rstrip(").,;]}>\"'")
        if "://" in bruto:
            bruto = re.sub(r"^https?://",
                           "https://", bruto,
                           flags=re.I)
        else:
            bruto = "https://" + bruto
        bruto = re.sub(r"(?i)login\.tailscale\.com",
                       "login.tailscale.com", bruto)
        if _RE_AUTH.fullmatch(bruto):
            achados.append((m.end(), bruto))
    if not achados:
        return ""
    fim, url = achados[-1]
    sucesso = None
    for m in re.finditer(
            r"(?i)(success\.|logged in|"
            r"tailscale.*\bup\b|health.*ok|"
            r"connected to tailnet)", texto):
        sucesso = m
    if sucesso and sucesso.start() > fim:
        return ""
    return url


def _extrair_tailnet(logs):
    texto = str(logs or "")
    ip = _RE_IP_TAILNET.search(texto)
    host = _RE_HOST_TAILNET.search(texto)
    conectado = bool(re.search(
        r"(?i)(success|connected|logged in|"
        r"tailscale.*up|health.*ok)", texto)) \
        and not _extrair_auth_url(texto)
    return {"ip": ip.group(0) if ip else "",
            "host": host.group(0) if host else "",
            "conectado": conectado or bool(ip or host)}


def _resumo_log_seguro(logs, limite=160):
    """Ultima linha de erro do log, sem link/
    segredo: pra ele contar a causa exata sem
    pedir foto do que ele mesmo pode ler."""
    linhas = [x.strip() for x in
              str(logs or "").splitlines() if x.strip()]
    candidatas = [x for x in linhas if re.search(
        r"(?i)(error|erro|fail|fatal|denied|"
        r"not permitted|invalid|refused|panic)", x)]
    escolhida = (candidatas[-1] if candidatas
                 else (linhas[-1] if linhas else ""))
    escolhida = _RE_AUTH_SOLTO.sub(
        "[link so na tela]", escolhida)
    escolhida = re.sub(
        r"(?i)(tskey-[a-z0-9\-]+|"
        r"(password|senha|token|secret)\S*)",
        "[segredo]", escolhida)
    escolhida = re.sub(r"https?://\S+", "[link]",
                       escolhida)
    return escolhida[:limite]


def diagnosticar_log(logs, erro_start="",
                     opcoes=None):
    """Causa provavel da recusa de iniciar, lida
    do log do app via Supervisor. Devolve dict:
    causa, detalhe (PT, pro Senhor), correcao
    (opcoes seguras pra aplicar ou None), auth_url.
    Nunca pede foto: log ele le sozinho."""
    texto = str(logs or "")
    blob = (texto + " " + str(erro_start or "")).lower()
    opcoes = opcoes if isinstance(opcoes, dict) else {}
    auth_url = _extrair_auth_url(texto)
    if auth_url or re.search(
            r"needslogin|not logged in|"
            r"login required|auth.*(expired|invalid)|"
            r"key.*expired|machine key", blob):
        return {"causa": "autorizacao",
                "detalhe": "ele instalou mas ainda "
                           "nao foi autorizado na "
                           "sua conta Tailscale",
                "correcao": None,
                "auth_url": auth_url}
    if re.search(
            r"/dev/net/tun|tun device|"
            r"create.*tun|tun.*(denied|permitted|"
            r"missing|no such)|net_admin|"
            r"operation not permitted.*(tun|"
            r"interface|wireguard)", blob):
        correcao = {}
        if "userspace_networking" in opcoes:
            correcao["userspace_networking"] = True
        return {"causa": "tun",
                "detalhe": "a casa nao deixou ele "
                           "criar a interface TUN "
                           "(permissao de rede do "
                           "servidor)",
                "correcao": correcao or None,
                "auth_url": ""}
    if re.search(
            r"userspace.*(not supported|failed|"
            r"error)|exit node.*userspace|"
            r"advertise.*exit.*userspace", blob):
        correcao = {}
        if "advertise_exit_node" in opcoes:
            correcao["advertise_exit_node"] = False
        return {"causa": "userspace",
                "detalhe": "conflito entre rede em "
                           "modo usuario (userspace) "
                           "e anunciar saida (exit "
                           "node)",
                "correcao": correcao or None,
                "auth_url": ""}
    if re.search(
            r"magicdns|accept_dns|dns.*(loop|"
            r"conflict|servfail)|adguard", blob) \
            and re.search(r"error|fail|loop|"
                          r"conflict", blob):
        correcao = {}
        if "accept_dns" in opcoes:
            correcao["accept_dns"] = False
        return {"causa": "dns",
                "detalhe": "o DNS dele brigou com "
                           "o AdGuard da casa "
                           "(MagicDNS em conflito)",
                "correcao": correcao or None,
                "auth_url": ""}
    if re.search(
            r"invalid (option|config)|unknown "
            r"option|validation|schema|"
            r"exit_node.*advertise|"
            r"advertise.*exit_node", blob):
        correcao = {}
        if opcoes.get("exit_node") and opcoes.get(
                "advertise_exit_node"):
            correcao["advertise_exit_node"] = False
        if str(opcoes.get("log_level") or "") not in (
                "", "trace", "debug", "info",
                "notice", "warning", "error",
                "fatal"):
            correcao["log_level"] = "info"
        return {"causa": "configuracao",
                "detalhe": "a configuracao do app "
                           "tava invalida/conflitante",
                "correcao": correcao or None,
                "auth_url": ""}
    if re.search(r"address already in use|"
                 r"bind.*41641|port.*in use", blob):
        return {"causa": "porta",
                "detalhe": "a porta de rede dele "
                           "(41641) ja tava ocupada "
                           "na casa",
                "correcao": None, "auth_url": ""}
    if re.search(r"no space|disk full|"
                 r"insufficient.*(space|storage)",
                 blob):
        return {"causa": "espaco",
                "detalhe": "faltou espaco no "
                           "servidor da casa",
                "correcao": None, "auth_url": ""}
    return {"causa": "desconhecida",
            "detalhe": _resumo_log_seguro(texto)
                       or str(erro_start or "")[:160],
            "correcao": None, "auth_url": auth_url}


def _opcoes_app(cliente, transporte_ws, slug):
    info, _c, _e = _info(
        cliente, transporte_ws, slug, 150)
    opcoes = (info or {}).get("options")
    return opcoes if isinstance(opcoes, dict) else {}


def _aplicar_correcao(cliente, transporte_ws, slug,
                      correcao):
    """Aplica opcoes seguras preservando o resto
    (segredo so em memoria, nunca texto/log).
    (ok, erro_curto)"""
    if not correcao:
        return False, "sem_correcao"
    opcoes = _opcoes_app(cliente, transporte_ws, slug)
    novas = dict(opcoes)
    novas.update(correcao)
    ok_post, erro_post, _espera = \
        _post_esperando_job(
            cliente, transporte_ws, slug,
            "/addons/%s/options" % slug, 151,
            dados={"options": novas})
    if not ok_post:
        return False, erro_post[:220]
    relidas = _opcoes_app(cliente, transporte_ws, slug)
    ok = all(relidas.get(k) == v
             for k, v in correcao.items())
    return ok, "" if ok else "releitura nao conferiu"


def _dialogo_auth_qt(url):
    """Janelinha SO na tela do PC com o link de
    autorizacao + abrir no navegador. O link nao
    vai pra conversa/log/Diario."""
    from PyQt5.QtWidgets import (
        QApplication, QDialog, QHBoxLayout, QLabel,
        QLineEdit, QPushButton, QVBoxLayout)
    caixa = QDialog()
    caixa.setWindowTitle(
        "Tailscale — autorizar só neste PC")
    caixa.setMinimumWidth(560)
    leiaute = QVBoxLayout(caixa)
    leiaute.addWidget(QLabel(
        "Abre o link, entra na sua conta Tailscale "
        "(Google/Microsoft/GitHub/Apple) e aprova "
        "a casa. Eu não vejo sua senha."))
    linha = QHBoxLayout()
    campo = QLineEdit(url)
    campo.setReadOnly(True)
    copiar = QPushButton("Copiar")
    copiar.clicked.connect(
        lambda _=False:
        QApplication.clipboard().setText(url))
    linha.addWidget(campo)
    linha.addWidget(copiar)
    leiaute.addLayout(linha)
    abrir = QPushButton("Abrir no navegador")
    abrir.clicked.connect(
        lambda _=False: __import__(
            "webbrowser").open(url))
    leiaute.addWidget(abrir)
    fechar = QPushButton("Já aprovei / Fechar")
    fechar.clicked.connect(caixa.accept)
    leiaute.addWidget(fechar)
    # Nao modal: a resposta final nao fica presa
    # esperando fechar a janelinha (v7.16.9).
    _DIALOGOS_AUTH_ABERTOS.append(caixa)
    caixa.finished.connect(
        lambda _r=0: (
            campo.clear(),
            _DIALOGOS_AUTH_ABERTOS.remove(caixa)
            if caixa in _DIALOGOS_AUTH_ABERTOS
            else None))
    caixa.show()
    caixa.raise_()
    return True


def _diario(pasta, resultado):
    """Diario sem link/segredo: so o fato."""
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
        novo_id = max([int(e.get("id") or 0)
                       for e in diario
                       if isinstance(e, dict)],
                      default=0) + 1
        diario.append({
            "id": novo_id,
            "quando": _dt.datetime.now(
            ).isoformat(timespec="seconds"),
            "acao": "tailscale_casa",
            "titulo": "Tailscale na casa",
            "motivo": "Ordem do Senhor: acesso "
                      "remoto gratis pra casa",
            "resultado": _RE_AUTH.sub(
                "[link so na tela]",
                str(resultado))[:500],
            "detalhes": "", "origem": "regra",
            "desfazer": "para o tailscale",
            "desfeito": False,
            "importante": False, "bytes": 0})
        _painel._gravar("diario_ultron.json",
                        diario[-2000:], pasta)
    except Exception:
        pass


def _gravar_estado(pasta, estado):
    try:
        import casa_painel as _painel
        seguro = {k: v for k, v in estado.items()
                  if k not in ("auth_url", "url",
                               "senha", "token")}
        _painel._gravar(ARQUIVO_ESTADO, seguro, pasta)
    except Exception:
        pass


def _texto_guia_celular(tailnet):
    endereco = tailnet.get("host") or tailnet.get("ip")
    if endereco:
        url = "http://%s:8123" % endereco \
            if tailnet.get("ip") == endereco \
            else "https://%s" % endereco
        return (
            "No celular: instala o app Tailscale, "
            "entra na MESMA conta e liga ele. Depois "
            "no app Home Assistant: Configurações → "
            "App Companion → servidor → URL externa: "
            "%s. Testa com o Wi-Fi desligado, nos "
            "dados móveis — se abrir, tá pronto."
            % url)
    return (
        "No celular: instala o app Tailscale, entra "
        "na MESMA conta e liga ele; a casa aparece "
        "na lista com endereço 100.x. Esse endereço "
        "vai na URL externa do app Home Assistant "
        "(Configurações → App Companion).")


def _cauda_log(logs, linhas=80):
    """So o fim do log: estado antigo nao conta
    como conexao/autorizacao de agora."""
    return "\n".join(
        str(logs or "").splitlines()[-max(1, linhas):])


def _abrir_auth_navegador(auth_url, abridor=None):
    """Abre o link de autorizacao no navegador
    padrao do PC. So aceita o dominio oficial de
    login do Tailscale; nunca digita senha/codigo
    nem aprova a conta — isso e do Senhor."""
    url = str(auth_url or "").strip()
    if not _RE_AUTH.fullmatch(url):
        return False
    if abridor is not None:
        try:
            return bool(abridor(url))
        except Exception:
            return False
    # De verdade: webbrowser as vezes diz True sem
    # janela nenhuma; reserva xdg-open/gio/sensible.
    import subprocess as _sp
    for cmd in (["xdg-open", url],
                ["gio", "open", url],
                ["sensible-browser", url]):
        try:
            r = _sp.run(cmd, timeout=15,
                        stdout=_sp.DEVNULL,
                        stderr=_sp.DEVNULL)
            if r.returncode == 0:
                return True
        except Exception:
            continue
    try:
        import webbrowser as _wb
        return bool(_wb.open(url, new=2))
    except Exception:
        return False


def _mostrar_auth_local(auth_url, dialogo=None,
                        abridor=None, forcar=False):
    """Abre o link sozinho no navegador (uma vez
    por episodio; forcar=True reabre a pedido).
    Devolve 'navegador', 'ja_aberto', 'dialogo'
    (reserva) ou '' se nao conseguiu. O link nunca
    vai pra texto/Telegram/log/Diario."""
    if not auth_url:
        return ""
    import hashlib as _hl
    marca = _hl.sha256(
        str(auth_url).encode()).hexdigest()
    if marca in _LINKS_AUTH_ABERTOS and not forcar:
        return "ja_aberto"
    if _abrir_auth_navegador(auth_url, abridor):
        _LINKS_AUTH_ABERTOS.add(marca)
        return "navegador"
    mostrar = dialogo or _dialogo_auth_qt
    try:
        if mostrar(auth_url):
            _LINKS_AUTH_ABERTOS.add(marca)
            return "dialogo"
    except Exception:
        pass
    return ""


def _apagar_link_telegram_pendente(apagar_telegram):
    """Apaga a mensagem do link ja enviada ao dono
    (conectou/expirou). True se apagou ou nao havia
    pendente; nunca registra link."""
    pendente = dict(_LINK_TELEGRAM_PENDENTE)
    if not pendente.get("message_id"):
        return True
    apagou = False
    if apagar_telegram is not None:
        try:
            apagou = bool(apagar_telegram(
                pendente["message_id"]))
        except Exception:
            apagou = False
    if apagou:
        _LINK_TELEGRAM_PENDENTE.clear()
    return apagou


def _vigiar_link_telegram(cliente, transporte_ws,
                          apagar_telegram,
                          dormir=None,
                          tentativas=120, espera=15):
    """Espera conectar e apaga a mensagem do link;
    se expirar a espera, apaga tambem (link velho
    nao fica no chat). So leitura da casa."""
    dormir = dormir or time.sleep
    for _i in range(max(1, int(tentativas))):
        if not _LINK_TELEGRAM_PENDENTE.get(
                "message_id"):
            return True
        dormir(espera)
        try:
            instalado, codigo, _e = _achar_instalado(
                cliente, transporte_ws)
            slug = str((instalado or {}).get(
                "slug") or "")
            if codigo or not slug:
                continue
            logs, _c, _e = _logs(
                cliente, transporte_ws, slug, 180)
            cauda = _cauda_log(logs)
            if _extrair_tailnet(logs)["conectado"] \
                    and not _extrair_auth_url(logs):
                return _apagar_link_telegram_pendente(
                    apagar_telegram)
        except Exception:
            continue
    return _apagar_link_telegram_pendente(
        apagar_telegram)


def _erro_sanitizado(codigo, erro, limite=160):
    """Erro exato da casa, sem segredo/link/IP."""
    texto = " ".join(x for x in (
        str(codigo or "").strip(),
        str(erro or "").strip()) if x)
    texto = _RE_AUTH_SOLTO.sub("[link]", texto)
    texto = re.sub(r"https?://\S+", "[link]", texto)
    texto = re.sub(
        r"(?i)(tskey-[a-z0-9\-]+|"
        r"(password|senha|token|secret|"
        r"authorization)\S*)", "[segredo]", texto)
    texto = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}"
                   r"(?::\d+)?\b", "[endereco]", texto)
    return texto[:limite] or "sem detalhe"


def _acao_app(cliente, transporte_ws, slug, acao,
              id_pedido):
    """POST start/stop/restart SO do app.
    (ok, erro_sanitizado). Timeout = pode ter
    feito por tras; quem chama confere estado."""
    _d, codigo, erro = _sup(
        cliente, transporte_ws, id_pedido,
        "/addons/%s/%s" % (slug, acao), "post",
        timeout=TIMEOUT_LENTO_S)
    if not codigo:
        return True, ""
    if _eh_timeout(codigo, erro):
        return True, ""
    return False, _erro_sanitizado(codigo, erro)


def _estado_app(cliente, transporte_ws, slug):
    info, _c, _e = _info(
        cliente, transporte_ws, slug, 185)
    return str((info or {}).get("state") or "")


# v7.17.7: 'Another job running app tailscale' —
# ja havia trabalho do app rodando na casa. Nunca
# empilhar restart/stop/start em cima: espera SO
# lendo (lista/info/log), limitada, e so age
# depois que o trabalho termina.
ESPERA_JOB_TENTATIVAS = 75  # 75x4s = 5 min
ESPERA_JOB_S = 4
ESPERA_MINIMA_LIVRE_S = 60
_ESTADOS_TRANSICAO = ("starting", "stopping",
                      "restarting", "installing",
                      "updating", "startup")
_ESTADOS_FINAIS = ("started", "running",
                   "stopped", "error")


def _eh_job_rodando(codigo, erro):
    blob = (str(codigo or "") + " "
            + str(erro or "")).lower()
    return bool(re.search(
        r"another job|job (?:is )?(?:already )?"
        r"running|job.*in progress|"
        r"already.*\bjob\b|"
        r"outr[oa] (?:trabalho|tarefa).*"
        r"(?:rodando|andamento)", blob))


def _job_tailscale_rodando(cliente, transporte_ws,
                           slug):
    """GET /jobs do Supervisor (so leitura):
    True/False se da pra saber, None se a casa
    nao expoe. Nunca POST, nunca casa inteira."""
    try:
        dados, codigo, _e = _sup(
            cliente, transporte_ws, 192, "/jobs")
    except Exception:
        return None
    if codigo or dados is None:
        return None
    lista = dados.get("jobs") if isinstance(
        dados, dict) else dados
    if not isinstance(lista, list):
        return None
    for job in lista:
        if not isinstance(job, dict):
            continue
        blob = json.dumps(job).lower()
        if "tailscale" not in blob and \
                str(slug or "").lower() not in blob:
            continue
        if job.get("done") is True:
            continue
        prog = job.get("progress")
        if isinstance(prog, (int, float)) \
                and prog >= 100:
            continue
        return True
    return False


def _aguardar_job(cliente, transporte_ws, slug,
                  dormir=None, tentativas=None,
                  espera=None, progresso=None,
                  aceitar_pronto=False):
    """Espera limitada SO com leitura (GET lista/
    info/log): nenhum POST enquanto o trabalho do
    app roda. Le o link/conexao do log enquanto
    ele inicia. Termina quando estado final +
    cauda do log ficam estaveis 2 leituras, ou
    (aceitar_pronto) quando link/conexao aparece.
    Devolve dict: livre, pronto, auth_url, cauda,
    conectado, estado, segundos."""
    dormir = dormir or time.sleep
    tentativas = max(1, int(
        tentativas or ESPERA_JOB_TENTATIVAS))
    espera = float(espera or ESPERA_JOB_S)
    if progresso is not None:
        try:
            progresso(
                "Outro trabalho do Tailscale já tá "
                "rodando na casa, Senhor — "
                "esperando ele terminar sem "
                "empilhar comando…")
        except Exception:
            pass
    anterior = None
    estavel = 0
    estado = ""
    cauda = ""
    for i in range(tentativas):
        instalado, _c, _e = _achar_instalado(
            cliente, transporte_ws)
        info, _ci, _ei = _info(
            cliente, transporte_ws, slug, 190)
        estado = str((info or {}).get("state")
                     or (instalado or {}).get(
                         "state") or "")
        logs, _cl, _el = _logs(
            cliente, transporte_ws, slug, 191)
        cauda = _cauda_log(logs)
        auth = _extrair_auth_url(logs)
        conectado = bool(
            _extrair_tailnet(logs)["conectado"]
            and not auth)
        if progresso is not None and i and \
                i % 8 == 0:
            try:
                progresso(
                    "Ainda esperando o trabalho do "
                    "Tailscale terminar, Senhor — "
                    "%ds, estado %s, sem empilhar "
                    "comando…" % (
                        int(i * espera),
                        estado or "sem estado"))
            except Exception:
                pass
        if aceitar_pronto and (auth or conectado):
            return {"livre": True, "pronto": True,
                    "auth_url": auth,
                    "cauda": cauda,
                    "conectado": conectado,
                    "estado": estado,
                    "segundos": int(i * espera)}
        import hashlib as _hl
        assinatura = (estado, _hl.sha256(
            cauda.encode()).hexdigest())
        if estado in _ESTADOS_FINAIS \
                and assinatura == anterior:
            estavel += 1
        else:
            estavel = 0
        anterior = assinatura
        # Livre de verdade: sem job na casa, ou
        # estabilidade longa (nunca os 12s reais
        # da v7.17.7 com job ainda vivo).
        job_vivo = _job_tailscale_rodando(
            cliente, transporte_ws, slug) \
            if estavel >= 1 else None
        livre = estavel >= 1 and (
            job_vivo is False or (
                job_vivo is None
                and i * espera
                >= ESPERA_MINIMA_LIVRE_S
                and estavel >= 8))
        if livre:
            return {"livre": True, "pronto": False,
                    "auth_url": auth,
                    "cauda": cauda,
                    "conectado": conectado,
                    "estado": estado,
                    "segundos": int(i * espera)}
        if i + 1 < tentativas:
            dormir(espera)
    auth = _extrair_auth_url(logs)
    return {"livre": False, "pronto": False,
            "auth_url": auth, "cauda": cauda,
            "conectado": bool(
                _extrair_tailnet(logs)["conectado"]
                and not auth),
            "estado": estado,
            "segundos": int(tentativas * espera)}


def _confissao_job(espera_job, erro_exato=""):
    """Timeout da espera: confessa exato e
    sanitizado, sem empilhar comando."""
    estado = {
        "starting": "iniciando",
        "stopping": "parando",
        "restarting": "reiniciando",
        "installing": "instalando",
        "updating": "atualizando",
        "started": "rodando",
        "running": "rodando",
        "stopped": "parado",
        "error": "com erro",
    }.get(str((espera_job or {}).get("estado")
              or ""), "sem estado")
    segundos = int((espera_job or {}).get(
        "segundos") or 0)
    texto = ("esperei %ds e outro trabalho do "
             "Tailscale ainda não tinha terminado "
             "na casa — estado dele: %s"
             % (segundos, estado))
    if erro_exato:
        texto += ("; erro exato da casa: %s"
                   % erro_exato)
    cauda = str((espera_job or {}).get("cauda")
                or "")
    if cauda:
        texto += ("; última linha do registro: %s"
                   % _resumo_log_seguro(cauda, 120))
    texto += ("; não empilhei outro comando e a "
              "casa não foi reiniciada")
    return texto[:480]


def _post_esperando_job(cliente, transporte_ws,
                        slug, endpoint, id_pedido,
                        dados=None, dormir=None,
                        progresso=None,
                        aceitar_pronto=False,
                        tentativas_job=None,
                        espera_job_s=None):
    """POST SO do app; se a casa disser que ja ha
    trabalho rodando, espera lendo estado/log e
    so repete depois que ele termina (no maximo
    3 esperas limitadas). Se o link/conexao nascer
    na espera e aceitar_pronto, nao age de novo.
    (ok, erro_sanitizado, espera_job_ou_None);
    espera_job['timeout_job'] marca estourou."""
    dormir = dormir or time.sleep
    ultimo_erro = ""
    total_espera = 0
    for _ciclo in range(3):
        _d, codigo, erro = _sup(
            cliente, transporte_ws, id_pedido,
            endpoint, "post", dados,
            timeout=TIMEOUT_LENTO_S)
        if not codigo or _eh_timeout(codigo, erro):
            return True, "", None
        ultimo_erro = _erro_sanitizado(codigo, erro)
        if not _eh_job_rodando(codigo, erro):
            return False, ultimo_erro, None
        espera_job = _aguardar_job(
            cliente, transporte_ws, slug,
            dormir=dormir,
            tentativas=tentativas_job,
            espera=espera_job_s,
            progresso=progresso,
            aceitar_pronto=aceitar_pronto)
        total_espera += int(
            espera_job.get("segundos") or 0)
        espera_job["segundos"] = total_espera
        if espera_job.get("pronto"):
            return True, "", espera_job
        if not espera_job.get("livre"):
            espera_job["timeout_job"] = True
            return False, _confissao_job(
                espera_job, ultimo_erro), espera_job
        # Trabalho terminou: agora sim, uma acao.
    espera_job = {"estado": _estado_app(
        cliente, transporte_ws, slug),
        "segundos": total_espera,
        "timeout_job": True}
    return False, _confissao_job(
        espera_job, ultimo_erro), espera_job


def _acao_esperando_job(cliente, transporte_ws,
                        slug, acao, id_pedido,
                        dormir=None, progresso=None,
                        tentativas_job=None,
                        espera_job_s=None):
    return _post_esperando_job(
        cliente, transporte_ws, slug,
        "/addons/%s/%s" % (slug, acao), id_pedido,
        dormir=dormir, progresso=progresso,
        aceitar_pronto=acao in ("start", "restart"),
        tentativas_job=tentativas_job,
        espera_job_s=espera_job_s)


def _reiniciar_app(cliente, transporte_ws, slug,
                   dormir=None, so_iniciar=False,
                   progresso=None,
                   tentativas_job=None,
                   espera_job_s=None):
    """Auto-reparo SO do app Tailscale, nunca a
    casa. (ok, erro_sanitizado, acao_feita).
    Parado/erro nao aceita /restart no Supervisor
    (falha real v7.17.4): inicia. Rodando:
    restart; recusado: para, confere, inicia.
    Trabalho ja rodando (v7.17.7): espera lendo
    estado/log, nunca empilha comando; estourou,
    confessa exato sem stop/start em cima.
    Slug redescoberto na lista antes de mexer."""
    dormir = dormir or time.sleep
    instalado, codigo, erro = _achar_instalado(
        cliente, transporte_ws)
    if codigo:
        return False, _erro_sanitizado(
            codigo, erro), ""
    slug_real = str((instalado or {}).get(
        "slug") or "")
    if not slug_real:
        return False, "app nao encontrado na lista", ""
    slug = slug_real
    estado = _estado_app(cliente, transporte_ws, slug)
    if estado in _ESTADOS_TRANSICAO:
        espera_job = _aguardar_job(
            cliente, transporte_ws, slug,
            dormir=dormir,
            tentativas=tentativas_job,
            espera=espera_job_s,
            progresso=progresso,
            aceitar_pronto=True)
        if espera_job.get("pronto"):
            return True, "", "ja estava iniciando"
        if not espera_job.get("livre"):
            return False, _confissao_job(
                espera_job), ""
        estado = str(espera_job.get("estado") or "")
        if so_iniciar and estado in (
                "started", "running"):
            return True, "", "ja estava rodando"
    if so_iniciar and estado in ("started", "running"):
        return True, "", "ja estava rodando"
    if estado not in ("started", "running"):
        ok, erro_a, espera_job = _acao_esperando_job(
            cliente, transporte_ws, slug, "start",
            186, dormir=dormir, progresso=progresso,
            tentativas_job=tentativas_job,
            espera_job_s=espera_job_s)
        if ok:
            if espera_job and espera_job.get("pronto"):
                return True, "", "ja estava iniciando"
            _esperar_estado(cliente, transporte_ws,
                            slug, dormir, 10, 2)
            return True, "", "iniciei"
        return False, erro_a, ""
    ok, erro_r, espera_job = _acao_esperando_job(
        cliente, transporte_ws, slug, "restart",
        182, dormir=dormir, progresso=progresso,
        tentativas_job=tentativas_job,
        espera_job_s=espera_job_s)
    if ok:
        if espera_job and espera_job.get("pronto"):
            return True, "", "ja estava iniciando"
        return True, "", "reiniciei"
    if espera_job and espera_job.get("timeout_job"):
        # Nunca stop/start em cima de trabalho vivo.
        return False, erro_r, ""
    # Restart recusado: para + inicia (so o app).
    ok_p, erro_p, espera_p = _acao_esperando_job(
        cliente, transporte_ws, slug, "stop", 187,
        dormir=dormir, progresso=progresso,
        tentativas_job=tentativas_job,
        espera_job_s=espera_job_s)
    if not ok_p and espera_p and espera_p.get(
            "timeout_job"):
        return False, erro_p, ""
    if ok_p:
        _esperar_estado(
            cliente, transporte_ws, slug, dormir,
            10, 2, estados=("stopped", "error", ""))
    ok_i, erro_i, espera_i = _acao_esperando_job(
        cliente, transporte_ws, slug, "start", 188,
        dormir=dormir, progresso=progresso,
        tentativas_job=tentativas_job,
        espera_job_s=espera_job_s)
    if ok_i:
        if espera_i and espera_i.get("pronto"):
            return True, "", "ja estava iniciando"
        _esperar_estado(cliente, transporte_ws, slug,
                        dormir, 10, 2)
        return True, "", "parei e iniciei"
    if espera_i and espera_i.get("timeout_job"):
        return False, erro_i, ""
    return False, ("restart recusado (%s); "
                   "parar+iniciar tambem (%s)"
                   % (erro_r, erro_i or erro_p))[:220], ""


def _esperar_link(cliente, transporte_ws, slug,
                  dormir, tentativas=45, espera=4,
                  progresso=None):
    """Poll do log INTEIRO apos reiniciar (ate
    ~3 min): (auth_url, cauda). Para cedo se
    conectar; progresso ao dono no caminho."""
    dormir = dormir or time.sleep
    cauda = ""
    for _i in range(max(1, int(tentativas))):
        logs, _c, _e = _logs(
            cliente, transporte_ws, slug, 183)
        cauda = _cauda_log(logs)
        auth = _extrair_auth_url(logs)
        if auth or _extrair_tailnet(logs)["conectado"]:
            return auth, cauda
        if progresso is not None and _i and \
                _i % 8 == 0:
            try:
                progresso(
                    "Esperando o link novo nascer no "
                    "registro, Senhor — %ds…"
                    % int(_i * espera))
            except Exception:
                pass
        dormir(espera)
    return "", cauda


def enviar_link_telegram(cliente, transporte_ws=None,
                         enviar_telegram=None,
                         apagar_telegram=None,
                         dormir=None, vigiar=True,
                         iniciar_vigia=None,
                         progresso=None):
    """Comando explicito do Senhor na rua: manda o
    link de autorizacao SO pro Telegram dele (o
    callback ja e dono-only), avisa que expira e
    apaga a mensagem ao conectar/expirar. Padrao
    sem este comando continua navegador do PC.
    Resposta final nunca contem o link."""
    if enviar_telegram is None:
        return False, (
            "Não consegui mandar pro seu Telegram, "
            "Senhor — o Telegram daqui não tá "
            "ligado/pareado. O link continua no "
            "navegador do PC.")
    try:
        instalado, codigo, erro = _achar_instalado(
            cliente, transporte_ws)
    except Exception as exc:
        return False, (
            "Não consegui conferir o Tailscale, "
            "Senhor (%s) — nada mandei."
            % type(exc).__name__)
    if codigo:
        return False, (
            "Não consegui ler os aplicativos da "
            "casa, Senhor (%s) — nada mandei."
            % str(erro or codigo)[:80])
    slug = str((instalado or {}).get("slug") or "")
    if not slug:
        return True, (
            "O Tailscale ainda não tá instalado na "
            "casa, Senhor — sem link pra mandar. "
            "Diz 'instala o tailscale na casa'.")
    logs, _c, _e = _logs(
        cliente, transporte_ws, slug, 181)
    cauda = _cauda_log(logs)
    auth_url = _extrair_auth_url(logs)
    if _extrair_tailnet(logs)["conectado"] \
            and not auth_url:
        _apagar_link_telegram_pendente(
            apagar_telegram)
        return True, (
            "Já tá conectado, Senhor — não precisa "
            "link. Se tinha mensagem do link aqui, "
            "já apaguei.")
    if not auth_url or not _RE_AUTH.fullmatch(
            auth_url):
        # Fazer tudo sozinho: reinicia SO o app pra
        # gerar link novo, espera e manda.
        if progresso is not None:
            try:
                progresso(
                    "Sem link no registro, Senhor — "
                    "reiniciando só o Tailscale pra "
                    "gerar um novo…")
            except Exception:
                pass
        ok_r, erro_r, _acao_r = _reiniciar_app(
            cliente, transporte_ws, slug,
            dormir=dormir, progresso=progresso)
        if not ok_r:
            if "outro trabalho do Tailscale" \
                    in erro_r:
                return False, (
                    "Não mandei link ainda, "
                    "Senhor: %s. Nada mandei."
                    % erro_r[:320])
            return False, (
                "Não consegui reiniciar só o "
                "Tailscale pra gerar link novo, "
                "Senhor — a casa recusou: %s. "
                "Nada mandei e a casa não foi "
                "reiniciada." % erro_r[:220])
        auth_url, cauda = _esperar_link(
            cliente, transporte_ws, slug, dormir,
            progresso=progresso)
        if _extrair_tailnet(cauda)["conectado"] \
                and not auth_url:
            _apagar_link_telegram_pendente(
                apagar_telegram)
            return True, (
                "Reiniciando só o Tailscale ele já "
                "conectou, Senhor — nem precisou "
                "link.")
        if not auth_url or not _RE_AUTH.fullmatch(
                auth_url):
            return True, (
                "Reiniciei só o Tailscale, Senhor, "
                "mas o link novo ainda não apareceu "
                "no registro — nada mandei. Diz "
                "'manda o link do tailscale no "
                "telegram' daqui a pouco que tento "
                "de novo sozinho.")
    # Link anterior pendente sai antes do novo.
    _apagar_link_telegram_pendente(apagar_telegram)
    texto = (
        "Senhor, link pra aprovar a casa no "
        "Tailscale — abre e aprova na sua conta:\n"
        + auth_url +
        "\nEle expira: usa logo. Quando conectar, "
        "eu apago esta mensagem sozinho.")
    try:
        message_id = enviar_telegram(texto)
    except Exception:
        message_id = None
    if not message_id:
        return False, (
            "Não consegui mandar o link pro seu "
            "Telegram, Senhor — ele continua no "
            "navegador do PC.")
    import hashlib as _hl
    _LINK_TELEGRAM_PENDENTE.clear()
    _LINK_TELEGRAM_PENDENTE.update({
        "message_id": message_id,
        "hash": _hl.sha256(
            auth_url.encode()).hexdigest()})
    if vigiar:
        def _rodar():
            _vigiar_link_telegram(
                cliente, transporte_ws,
                apagar_telegram, dormir=dormir)
        if iniciar_vigia is not None:
            iniciar_vigia(_rodar)
        else:
            import threading as _th
            _th.Thread(target=_rodar, daemon=True,
                       name="ultron-tailscale-link"
                       ).start()
    return True, (
        "Mandei o link pro seu Telegram, Senhor — "
        "aprova aí da rua mesmo. Ele expira, usa "
        "logo; quando conectar eu apago a "
        "mensagem sozinho.")

def estado_resumido(cliente, transporte_ws=None):
    """Estado curto pro cartao das telas Celular/
    Casa (v7.17.7, foto do Senhor: nao via o
    Tailscale em lugar nenhum). SOMENTE leitura;
    devolve {estado, titulo, detalhe} SEM link,
    endereco ou segredo — link so no navegador
    do PC ou no Telegram do dono, a pedido."""
    def _r(estado, titulo, detalhe):
        return {"estado": estado, "titulo": titulo,
                "detalhe": detalhe}
    try:
        instalado, codigo, _erro = _achar_instalado(
            cliente, transporte_ws)
    except Exception:
        return _r("desconhecido", "◐ Não consegui conferir",
                  "A casa não respondeu agora, Senhor.")
    if codigo:
        return _r("desconhecido", "◐ Não consegui conferir",
                  "Não li os aplicativos da casa agora, "
                  "Senhor.")
    slug = str((instalado or {}).get("slug") or "")
    if not slug:
        return _r("nao_instalado", "○ Não instalado",
                  "Diga 'instala o tailscale na casa' "
                  "que eu instalo, Senhor.")
    estado_app = str((instalado or {}).get(
        "state") or "")
    try:
        info, _ci, _ei = _info(
            cliente, transporte_ws, slug, 190)
        if info:
            estado_app = str(info.get("state")
                             or estado_app)
        logs, _cl, _el = _logs(
            cliente, transporte_ws, slug, 191)
    except Exception:
        logs = ""
    cauda = _cauda_log(logs)
    rodando = estado_app in ("started", "running")
    if rodando and _extrair_tailnet(logs)["conectado"] \
            and not _extrair_auth_url(logs):
        return _r("conectado", "● Conectado",
                  "A casa tá na sua rede Tailscale, "
                  "Senhor — acesso de fora pronto.")
    if _extrair_auth_url(logs) or rodando:
        return _r("aguardando",
                  "◐ Aguardando sua autorização",
                  "Abre o link e aprova na sua conta, "
                  "Senhor — eu não digito senha nem "
                  "aprovo por você.")
    return _r("parado", "○ Parado",
              "O aplicativo tá parado na casa, Senhor. "
              "Mandar o link acorda só ele, sem "
              "reiniciar a casa.")



def consultar(cliente, transporte_ws=None,
              dialogo=None, abridor=None,
              forcar_abrir=False, dormir=None,
              progresso=None):
    """Consulta SOMENTE leitura: lista de apps,
    info/estado e cauda do log, todos GET. Nunca
    instala/inicia/para/reinicia, nunca grava
    estado/Diario. Sempre (ok, resposta final):
    conectado, esperando autorizacao ou parado
    com a causa; link so no dialogo local."""
    try:
        instalado, codigo, erro = _achar_instalado(
            cliente, transporte_ws)
    except Exception as exc:
        return False, (
            "Não consegui conferir o Tailscale "
            "agora, Senhor (%s) — não mexi em "
            "nada." % type(exc).__name__)
    if codigo:
        return False, (
            "Não consegui ler os aplicativos da "
            "casa, Senhor (%s) — consulta só de "
            "leitura, não mexi em nada."
            % str(erro or codigo)[:80])
    slug = str((instalado or {}).get("slug") or "")
    if not slug:
        return True, (
            "O Tailscale ainda não tá instalado "
            "na casa, Senhor. Diga 'instala o "
            "tailscale na casa' que eu instalo.")
    try:
        info, codigo_info, erro_info = _info(
            cliente, transporte_ws, slug, 170)
        logs, codigo_log, erro_log = _logs(
            cliente, transporte_ws, slug, 171)
    except Exception as exc:
        return False, (
            "Não consegui conferir o Tailscale "
            "agora, Senhor (%s) — não mexi em "
            "nada." % type(exc).__name__)
    estado = str((info or {}).get("state") or "")
    cauda = _cauda_log(logs)
    auth_url = _extrair_auth_url(logs)
    tailnet = _extrair_tailnet(logs)
    diag = diagnosticar_log(
        cauda, erro_info or codigo_info,
        (info or {}).get("options")
        if isinstance((info or {}).get("options"),
                      dict) else {})
    rodando = estado in ("started", "running")
    if rodando and tailnet["conectado"] \
            and not auth_url:
        endereco = tailnet["host"] or tailnet["ip"]
        return True, (
            "Tá conectado, Senhor: o Tailscale da "
            "casa tá rodando%s. Só conferi, não "
            "reiniciei nada."
            % ((" — endereço %s" % endereco)
               if endereco else ""))
    if forcar_abrir and not auth_url and not (
            rodando and tailnet["conectado"]):
        # Abrir link NUNCA e nada (real v7.17.7):
        # sem link no log inteiro, acorda SO o app
        # pra gerar, espera minutos e abre.
        if progresso is not None:
            try:
                progresso(
                    "Sem link no registro, Senhor — "
                    "acordando só o Tailscale pra "
                    "gerar um novo e abrir…")
            except Exception:
                pass
        ok_r, erro_r, _a = _reiniciar_app(
            cliente, transporte_ws, slug,
            dormir=dormir, progresso=progresso)
        if not ok_r:
            return False, (
                "Não abri link nenhum, Senhor: %s. "
                "Estado do app: %s; última linha "
                "do registro: %s. A casa não foi "
                "reiniciada." % (
                    erro_r[:320],
                    estado or "sem estado",
                    _resumo_log_seguro(cauda, 120)))
        auth_url, cauda = _esperar_link(
            cliente, transporte_ws, slug, dormir,
            progresso=progresso)
        if not auth_url:
            if _extrair_tailnet(cauda)["conectado"]:
                return True, (
                    "Acordando só o Tailscale ele já "
                    "conectou, Senhor — nem precisou "
                    "link.")
            return False, (
                "Acordei só o Tailscale e esperei, "
                "Senhor, mas o link não nasceu no "
                "registro. Estado do app: %s; "
                "última linha do registro: %s. "
                "A casa não foi reiniciada." % (
                    estado or "sem estado",
                    _resumo_log_seguro(cauda, 120)))
    if auth_url or diag["causa"] == "autorizacao":
        como = _mostrar_auth_local(
            auth_url, dialogo, abridor,
            forcar=forcar_abrir) if auth_url else ""
        if como == "navegador":
            return True, (
                "Abri o link no navegador do PC, "
                "Senhor — aprove na sua conta "
                "Tailscale. Não digito senha nem "
                "aprovo por você, e não reiniciei "
                "nada.")
        if como == "ja_aberto":
            return True, (
                "Ainda não tá conectado, Senhor: "
                "tá esperando sua autorização — o "
                "link já tá aberto no navegador do "
                "PC, aprove na sua conta. Se "
                "fechou, diga 'abre o link do "
                "tailscale' que eu reabro.")
        if como == "dialogo":
            return True, (
                "Ainda não tá conectado, Senhor: "
                "tá esperando sua autorização. "
                "O link abriu na tela do PC — "
                "aprove lá. Pelo Telegram só mando "
                "se o Senhor pedir, e não reiniciei "

                "nada.")
        return True, (
            "Ainda não tá conectado, Senhor: tá "
            "esperando sua autorização na conta "
            "Tailscale. O link tá no Log do app "
            "(Configurações → Apps → Tailscale "
            "→ Log), pra abrir no PC — ou diz "
            "'manda o link do tailscale no "
            "telegram' que mando pro seu. Não "
            "reiniciei nada.")
    if not rodando:
        causa = diag["detalhe"]
        if diag["causa"] == "desconhecida" \
                and not causa:
            causa = (
                "o registro não mostrou o motivo"
                if not codigo_log else
                "não consegui ler o registro (%s)"
                % str(erro_log or codigo_log)[:60])
        return True, (
            "Não tá conectado, Senhor: o "
            "Tailscale está parado. Motivo lido "
            "no registro: %s. Só conferi, não "
            "reiniciei nada." % causa)
    causa = _resumo_log_seguro(cauda)
    return True, (
        "O Tailscale tá rodando, Senhor, mas "
        "ainda não confirmou conexão no log — "
        "está esperando autorização. %s"
        "Só conferi, não reiniciei nada."
        % (("Última linha do registro: %s. " % causa)
           if causa else ""))


def instalar(cliente, pedido=None, pasta=None,
             transporte_ws=None, dormir=None,
             tentativas=30, espera=4, dialogo=None,
             origem="pc", progresso=None,
             abridor=None, enviar_telegram=None,
             apagar_telegram=None):
    """Instala/inicia Tailscale na casa e guia a
    autorizacao. (ok, texto_curto) sem link no
    texto. Confessa a etapa exata que falhar."""
    dormir = dormir or time.sleep
    def _prog(texto):
        if progresso is not None:
            try:
                progresso(texto)
            except Exception:
                pass
    pedido = pedido or {}
    acao = pedido.get("acao") or "instalar"
    if acao == "negado":
        return True, ("Beleza, Senhor. Não instalo "
                      "o Tailscale agora.")
    if acao == "enviar_link_telegram":
        return enviar_link_telegram(
            cliente, transporte_ws=transporte_ws,
            enviar_telegram=enviar_telegram,
            apagar_telegram=apagar_telegram,
            dormir=dormir, progresso=_prog)
    if acao in ("consulta", "abrir_link"):
        # v7.16.9: nunca cair no fluxo de instalar/
        # iniciar (era isso que reiniciava o app e
        # segurava a resposta por 2 min).
        # v7.17.0: abrir_link reabre no navegador.
        return consultar(
            cliente, transporte_ws=transporte_ws,
            dialogo=dialogo, abridor=abridor,
            forcar_abrir=(acao == "abrir_link"),
            dormir=dormir, progresso=_prog)
    _prog("Conferindo os aplicativos da casa, Senhor…")
    instalado, codigo, erro = _achar_instalado(
        cliente, transporte_ws)
    if codigo:
        import casa_painel as _painel
        if _painel._eh_permissao(codigo, erro):
            return False, (
                "Não mexi no Tailscale, Senhor: o "
                "token que eu guardo não é de "
                "administrador, então a casa não me "
                "deixa instalar aplicativos.")
        return False, (
            "Não consegui ler os aplicativos da "
            "casa, Senhor (%s) — nada instalei."
            % str(erro or codigo)[:80])
    slug = str((instalado or {}).get("slug") or "")
    if acao in ("parar", "desinstalar",
                "reiniciar", "iniciar") \
            and not slug:
        return True, (
            "O Tailscale não tá instalado na casa, "
            "Senhor — nada pra mexer. Diz 'instala "
            "o tailscale na casa'.")
    if acao in ("reiniciar", "iniciar"):
        # SO o app, nunca servidor/casa inteira.
        if acao == "reiniciar":
            _prog("Reiniciando só o Tailscale na "
                  "casa, Senhor — a casa fica de pé…")
            ok_r, erro_r, _acao_r = _reiniciar_app(
                cliente, transporte_ws, slug,
                dormir=dormir, progresso=_prog)
        else:
            _prog("Iniciando só o Tailscale na "
                  "casa, Senhor…")
            ok_r, erro_r, _acao_r = _reiniciar_app(
                cliente, transporte_ws, slug,
                dormir=dormir, so_iniciar=True,
                progresso=_prog)
        if not ok_r:
            return False, (
                "Não consegui %s só o Tailscale, "
                "Senhor — a casa recusou: %s. "
                "A casa não foi mexida."
                % ("reiniciar" if acao == "reiniciar"
                   else "iniciar", erro_r[:220]))
        auth_url, cauda = _esperar_link(
            cliente, transporte_ws, slug, dormir,
            tentativas=8)
        if _extrair_tailnet(cauda)["conectado"] \
                and not auth_url:
            texto = ("Pronto, Senhor: %s só o "
                     "Tailscale e ele tá conectado. "
                     "A casa não reiniciou."
                     % ("reiniciei" if acao ==
                        "reiniciar" else "iniciei"))
        elif auth_url:
            texto = ("Pronto, Senhor: %s só o "
                     "Tailscale. Ele tá esperando "
                     "autorização — diz 'manda o link "
                     "do tailscale no telegram' que "
                     "mando pro seu, ou 'abre o link "
                     "do tailscale' que abro no PC. "
                     "A casa não reiniciou."
                     % ("reiniciei" if acao ==
                        "reiniciar" else "iniciei"))
        else:
            texto = ("Pronto, Senhor: %s só o "
                     "Tailscale. Ainda não confirmou "
                     "conexão no registro — diz 'o "
                     "tailscale tá conectado?' daqui "
                     "a pouco. A casa não reiniciou."
                     % ("reiniciei" if acao ==
                        "reiniciar" else "iniciei"))
        _diario(pasta, texto)
        return True, texto
    if acao in ("parar", "desinstalar") \
            and not slug:
        return True, (
            "O Tailscale não tá instalado na casa, "
            "Senhor — nada pra %s."
            % ("parar" if acao == "parar"
               else "desinstalar"))
    if acao == "parar":
        ok_p, erro_p, _espera = \
            _acao_esperando_job(
                cliente, transporte_ws, slug,
                "stop", 78, dormir=dormir,
                progresso=_prog)
        if not ok_p:
            return False, (
                "Não consegui parar o Tailscale, "
                "Senhor — %s. A casa não foi "
                "mexida." % erro_p[:320])
        texto = ("Parei o Tailscale da casa, "
                 "Senhor — acesso remoto desligado, "
                 "reversível: 'instala o tailscale "
                 "na casa' liga de novo.")
        _diario(pasta, texto)
        return True, texto
    if acao == "desinstalar":
        ok_d, erro_d, _espera = \
            _acao_esperando_job(
                cliente, transporte_ws, slug,
                "uninstall", 79, dormir=dormir,
                progresso=_prog)
        if not ok_d:
            return False, (
                "Não consegui desinstalar o "
                "Tailscale, Senhor — %s. A casa "
                "não foi mexida." % erro_d[:320])
        texto = ("Desinstalei o Tailscale da casa, "
                 "Senhor. A casa continua normal "
                 "aqui dentro; acesso remoto só "
                 "instalando de novo.")
        _diario(pasta, texto)
        _gravar_estado(pasta, {"instalado": False})
        return True, texto
    # Instalar (se faltar) a partir da loja.
    if not slug:
        _prog("Buscando o Tailscale na loja da "
              "casa, Senhor…")
        na_loja, codigo, erro = _achar_na_loja(
            cliente, transporte_ws)
        if na_loja is None and not codigo:
            ok_repo, detalhe = _garantir_repositorio(
                cliente, transporte_ws)
            if not ok_repo:
                return False, (
                    "Não achei o Tailscale na loja "
                    "da casa e não consegui adicionar "
                    "o repositório comunitário, "
                    "Senhor (%s) — nada instalei. "
                    "Caminho manual: Configurações → "
                    "Apps → Loja → ⋮ → Repositórios "
                    "→ %s."
                    % (detalhe, REPOSITORIO))
            na_loja, codigo, erro = _achar_na_loja(
                cliente, transporte_ws)
        if not na_loja:
            return False, (
                "O Tailscale não apareceu na loja "
                "da casa, Senhor (%s) — nada "
                "instalei, não vou fingir."
                % str(erro or codigo or
                      "loja sem ele")[:80])
        slug = str(na_loja.get("slug") or "")
        if not slug:
            return False, (
                "A loja anunciou o Tailscale sem "
                "identificação, Senhor — não "
                "instalo no chute.")
        _prog("Instalando o Tailscale na casa, "
              "Senhor — pode demorar um pouco…")
        for tentativa in (1, 2):
            _d, codigo, erro = _sup(
                cliente, transporte_ws, 80,
                "/store/addons/%s/install" % slug,
                "post", timeout=TIMEOUT_LENTO_S)
            if not codigo:
                break
            if _eh_job_rodando(codigo, erro):
                espera_job = _aguardar_job(
                    cliente, transporte_ws, slug,
                    dormir=dormir, progresso=_prog)
                if not espera_job.get("livre"):
                    return False, (
                        "Não instalei de novo, "
                        "Senhor: %s."
                        % _confissao_job(
                            espera_job,
                            _erro_sanitizado(
                                codigo, erro)))
                app, _c2, _e2 = _achar_instalado(
                    cliente, transporte_ws)
                if app:
                    slug = str(app.get("slug")
                               or slug)
                    codigo = ""
                    break
                if tentativa == 1:
                    continue
                return False, (
                    "A casa recusou instalar o "
                    "Tailscale, Senhor — erro exato: "
                    "%s. Não empilhei comando e a "
                    "casa não foi reiniciada."
                    % _erro_sanitizado(codigo, erro))
            if _eh_timeout(codigo, erro):
                _prog("A instalação demorou mais que "
                      "o esperado, Senhor — "
                      "conferindo se ela terminou "
                      "por trás…")
                app = _esperar_instalado(
                    cliente, transporte_ws, dormir,
                    tentativas, espera,
                    progresso=_prog)
                if app:
                    slug = str(app.get("slug")
                               or slug)
                    codigo = ""
                    break
                if tentativa == 1:
                    _prog("Não apareceu instalado, "
                          "Senhor — tentando uma "
                          "vez mais…")
                    continue
            return False, (
                "A casa recusou instalar o "
                "Tailscale, Senhor (%s) — pode ser "
                "espaço ou rede; conferi e ele não "
                "ficou instalado."
                % str(erro or codigo)[:80])
    _prog("Ligando o Tailscale na casa, Senhor…")
    # Boot + watchdog (opcoes do Supervisor).
    ok_op, erro_op, espera_op = \
        _post_esperando_job(
            cliente, transporte_ws, slug,
            "/addons/%s/options" % slug, 81,
            dados={"boot": "auto",
                   "watchdog": True},
            dormir=dormir, progresso=_prog)
    if not ok_op and espera_op and espera_op.get(
            "timeout_job"):
        return False, (
            "Não mexi mais no Tailscale, Senhor: "
            "%s." % erro_op[:320])
    info, codigo, erro = _info(
        cliente, transporte_ws, slug, 82)
    estado = str((info or {}).get("state") or "")
    if estado in _ESTADOS_TRANSICAO:
        espera_job = _aguardar_job(
            cliente, transporte_ws, slug,
            dormir=dormir, progresso=_prog,
            aceitar_pronto=True)
        if not espera_job.get("livre"):
            return False, (
                "Não mexi mais no Tailscale, "
                "Senhor: %s."
                % _confissao_job(espera_job))
        estado = str(espera_job.get("estado")
                     or estado)
        if espera_job.get("pronto"):
            estado = "started"
    if estado not in ("started", "running"):
        ok_s, erro_s, espera_s = \
            _acao_esperando_job(
                cliente, transporte_ws, slug,
                "start", 83, dormir=dormir,
                progresso=_prog)
        if ok_s:
            codigo, erro = "", ""
        elif espera_s and espera_s.get(
                "timeout_job"):
            return False, (
                "Não iniciei de novo o Tailscale, "
                "Senhor: %s." % erro_s[:320])
        else:
            codigo, erro = "recusado", erro_s
        if codigo:
            # Le o log sozinho e diagnostica; foto
            # do log ele nunca pede (22:55).
            _prog("Ele não quis iniciar, Senhor — "
                  "vou ler o registro dele mesmo pra "
                  "achar a causa…")
            logs, _c, _e = _logs(
                cliente, transporte_ws, slug, 160)
            opcoes = _opcoes_app(
                cliente, transporte_ws, slug)
            diag = diagnosticar_log(
                logs, erro or codigo, opcoes)
            if diag["causa"] == "autorizacao" and \
                    diag["auth_url"]:
                codigo = ""  # segue pro fluxo auth
            elif diag["correcao"]:
                _prog("Causa achada, Senhor: %s. "
                      "Corrigindo a configuracao e "
                      "reiniciando…" % diag["detalhe"])
                ok_fix, erro_fix = _aplicar_correcao(
                    cliente, transporte_ws, slug,
                    diag["correcao"])
                if ok_fix:
                    ok_p, erro_p, espera_p = \
                        _acao_esperando_job(
                            cliente, transporte_ws,
                            slug, "stop", 161,
                            dormir=dormir,
                            progresso=_prog)
                    if not ok_p and espera_p and \
                            espera_p.get(
                                "timeout_job"):
                        return False, (
                            "Corrigi a "
                            "configuração, Senhor, "
                            "mas não empilhei "
                            "comando: %s."
                            % erro_p[:320])
                    ok_i, erro_i, espera_i = \
                        _acao_esperando_job(
                            cliente, transporte_ws,
                            slug, "start", 162,
                            dormir=dormir,
                            progresso=_prog)
                    if ok_i:
                        codigo, erro = "", ""
                    elif espera_i and espera_i.get(
                            "timeout_job"):
                        return False, (
                            "Corrigi a "
                            "configuração, Senhor, "
                            "mas não empilhei "
                            "comando: %s."
                            % erro_i[:320])
                    else:
                        codigo, erro = \
                            "recusado", erro_i
                    if not codigo:
                        _diario(pasta,
                                "Tailscale nao "
                                "iniciava: %s. "
                                "Corrigi %s e "
                                "reiniciei."
                                % (diag["detalhe"],
                                   ", ".join(
                                       diag["correcao"])))
                    else:
                        logs2, _c, _e = _logs(
                            cliente, transporte_ws,
                            slug, 163)
                        diag2 = diagnosticar_log(
                            logs2, erro or codigo,
                            _opcoes_app(
                                cliente,
                                transporte_ws, slug))
                        return False, (
                            "Instalei o Tailscale, "
                            "Senhor. Ele nao "
                            "iniciava porque %s; "
                            "corrigi a configuracao "
                            "(%s) e reiniciei, mas "
                            "ainda recusou: %s. Li o "
                            "log eu mesmo, nao "
                            "precisa foto."
                            % (diag["detalhe"],
                               ", ".join(
                                   diag["correcao"]),
                               diag2["detalhe"]))
                else:
                    return False, (
                        "Instalei o Tailscale, "
                        "Senhor, mas ele nao "
                        "iniciou. Li o log eu "
                        "mesmo: a causa e %s. "
                        "Tentei corrigir a "
                        "configuracao e a casa "
                        "recusou (%s)."
                        % (diag["detalhe"], erro_fix))
            else:
                return False, (
                    "Instalei o Tailscale, Senhor, "
                    "mas ele nao iniciou. Li o log "
                    "eu mesmo: %s%s. Nao precisa "
                    "foto do log."
                    % (diag["detalhe"],
                       (" (%s)" % str(
                           erro or codigo)[:60])
                       if diag["causa"] ==
                       "desconhecida" else ""))
    # Espera log: link de autorizacao ou conectado.
    auth_url = ""
    tailnet = {"ip": "", "host": "",
               "conectado": False}
    _prog("Aguardando o Tailscale pedir autorização "
          "ou conectar, Senhor…")
    # Espera curta e resposta final mesmo se ele
    # ainda estiver esperando autorizacao/conexao:
    # nada de segurar o Senhor por 2 min.
    for i in range(max(1, min(int(tentativas), 15))):
        logs, _c, _e = _logs(
            cliente, transporte_ws, slug, 84 + i)
        auth_url = _extrair_auth_url(logs)
        tailnet = _extrair_tailnet(logs)
        if auth_url or tailnet["conectado"]:
            break
        dormir(min(float(espera), 3))
    info, _c, _e = _info(
        cliente, transporte_ws, slug, 130)
    estado = str((info or {}).get("state") or estado)
    boot = str((info or {}).get("boot") or "")
    watchdog = bool((info or {}).get("watchdog"))
    _gravar_estado(pasta, {
        "instalado": True, "slug": slug,
        "estado": estado, "boot": boot,
        "watchdog": watchdog,
        "tailnet_ip": tailnet["ip"],
        "tailnet_host": tailnet["host"],
        "conectado": tailnet["conectado"]})
    if tailnet["conectado"] and not auth_url:
        texto = (
            "Tailscale rodando e conectado na casa, "
            "Senhor%s. %s"
            % ((" — endereço %s" % (
                tailnet["host"] or tailnet["ip"]))
               if (tailnet["host"] or tailnet["ip"])
               else "",
               _texto_guia_celular(tailnet)))
        _diario(pasta, texto)
        return True, texto
    if auth_url:
        como = _mostrar_auth_local(
            auth_url, dialogo, abridor)
        if como in ("navegador", "ja_aberto"):
            texto = (
                "Abri o link no navegador do PC, "
                "Senhor — aprove na sua conta "
                "Tailscale. Instalei e iniciei ele "
                "na casa (inicia no boot%s); não "
                "digito senha nem aprovo por você. "
                "Depois diga 'o tailscale tá "
                "conectado?' que eu confiro e passo "
                "o passo do celular."
                % (", watchdog ligado" if watchdog
                   else ""))
        elif como == "dialogo":
            texto = (
                "O link abriu na tela do PC, Senhor — aprove "
                "lá. Instalei e iniciei o Tailscale "
                "na casa (inicia no boot%s); o link "
                "de autorização abriu só na tela do "
                "PC, sua senha eu não vejo. Depois "
                "diga 'o tailscale tá conectado?' que "
                "eu confiro e passo o passo do "
                "celular."
                % (", watchdog ligado" if watchdog
                   else ""))
        else:
            texto = (
                "Instalei e iniciei o Tailscale na "
                "casa, Senhor, mas não consegui "
                "abrir o link no navegador aqui no "
                "PC. O link tá no Log do app "
                "(Configurações → Apps → Tailscale "
                "→ Log) — abra ele no PC e aprove a "
                "casa — ou diga 'manda o link do "
                "tailscale no telegram' que mando "
                "pro seu Telegram.")
        _diario(pasta, texto)
        return True, texto
    texto = (
        "Instalei e iniciei o Tailscale na casa, "
        "Senhor. Ele ainda está esperando "
        "autorização, e o registro não mostrou "
        "link nem conexão por enquanto — não vou "
        "inventar. Diga 'o tailscale tá "
        "conectado?' daqui a pouco que eu "
        "confiro só lendo, sem reiniciar.")
    _diario(pasta, texto)
    return True, texto
