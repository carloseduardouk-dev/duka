# casa_rota.py — Ultron v7.9.8 (base v7.9.7)
# Bug real: 'aprende a casa' caia no cerebro lento,
# pedido de inventario podia ficar sem resposta e
# 'conecta no home assist' virava abrir o app
# "Conecta" na TV. Aqui mora a rota LOCAL da casa
# com prioridade absoluta: aprender / inventario /
# conectar / diagnostico do assistente da casa sao
# comando local deterministico, ANTES de app de TV
# e ANTES do cerebro. So abre app na TV quem pede
# TV/app explicitamente ('abre o youtube na tv',
# 'abre o conecta na tv'). Negacao respeitada e
# conversa comum nao e roubada ('a casa ta bonita',
# 'conecta o celular no wifi' -> None).
#
# HA fora do ar: diagnostico de verdade, sem
# inventar — IP configurado, ping/TCP nas portas
# 80 e 8123, distinguindo fora da rede x porta
# fechada x token recusado x outro servico x sem
# token x endereco invalido, com causa curta e
# proximo passo (conferir o servidor da casa:
# ligado? cabo/wifi? IP mudou?). Relatorio de erro
# sanitizado pro correio (sem segredo). Silencio e
# bug: toda execucao devolve texto curto, mesmo
# falhando. Sem Qt: fakes testam tudo.
import re
import socket
import subprocess
import time
import unicodedata

VERSAO = "v7.11.9"

# Backoff espacado da reconexao (segundos): tenta
# de novo sem martelar a rede nem travar os olhos.
BACKOFF_RECONEXAO_S = (30, 60, 120, 300, 600)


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


# Nome do HA como o Senhor fala, com typos. "casa"
# sozinha so entra com verbo de casa (aprender/
# conectar/inventario/diagnostico) — nunca sozinha.
_HA = (r"(?:home ?(?:assistant|assistent|asistent|"
       r"assistente|assitente|assistante|assist|asist)"
       r"|assistente da (?:casa|cada)"
       r"|assistente de casa"
       r"|cerebro da (?:casa|cada)"
       r"|servidor da (?:casa|cada)"
       r"|haos)")
_ALVO = r"(?:" + _HA + r"|casa)"
_NEG = re.compile(
    r"^(?:nao|nunca|nem|jamais)\b"
    r"|\bnao\s+(?:quero\s+que\s+)?"
    r"(?:aprende|aprender|estuda|estudar|conecta|"
    r"conectar|reconecta|faz|fazer|lista|listar|"
    r"mostra|diagnostica|mexe|mexer)\b")
# Outro aparelho/assunto: nao e a casa.
_OUTRO = re.compile(
    r"\b(?:celular|wifi|wi fi|fone|moto|carro|"
    r"notebook|geladeira|loja|escola|prova|ingles|"
    r"compras|mercado|roupa|documento|documentos|"
    r"docs?|documentacao|bluetooth)\b")


def reconhecer(texto):
    """Pedido local da casa ou None.

    Devolve {acao: aprender_casa|inventario|
    conectar_casa|diagnostico_casa, ...} no formato
    do casa_pagina, {'negado': True} na negacao
    citando a casa, ou None (conversa comum, TV
    explicita e outro aparelho nao sao roubados).
    """
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 300:
        return None
    t = _norm(bruto)
    if not t or len(t.split()) > 16:
        return None
    # Docs oficiais e "o que aprendeu" sao do
    # casa_inventario (v7.9.7), nao daqui.
    if re.search(r"\b(?:docs?|documentacao)\b", t):
        return None
    if re.search(r"\baprendeu\b", t):
        return None
    # TV/app explicito manda: 'abre o conecta na tv'
    # e 'abre o youtube na tv' nao sao rota da casa.
    if re.search(r"^(?:abre|abrir|abra|coloca|poe|"
                 r"bota|inicia)\b.*\b(?:tv|televisao|"
                 r"philips|roku)\b", t):
        return None
    cita = bool(re.search(_ALVO + r"|\b(?:inventario|"
                          r"entidades)\b", t))
    if _NEG.search(t):
        return {"negado": True} if cita else None
    if _OUTRO.search(t) and not re.search(_HA, t):
        return None

    def pedido(acao):
        return {"acao": acao, "alvo": "ha",
                "quer_print": False, "quer_ler": False,
                "lembrar": False, "inventario_ha": True,
                "rota_casa": True}

    # --- diagnostico / HA fora do ar ---
    if re.search(r"\b(?:diagnostico|diagnostica|"
                 r"diagnosticar|diagnosticozinho)\b", t) \
            and re.search(_ALVO + r"|\bservidor\b", t) \
            and not re.search(r"\bdiagnostico diario\b",
                              t):
        return pedido("diagnostico_casa")
    if re.search(r"\b(?:por ?que|porque|o que houve|"
                 r"que houve)\b.*\b(?:nao responde|"
                 r"caiu|fora do ar|nao conecta|"
                 r"nao respondeu)\b", t) \
            and re.search(_ALVO, t):
        return pedido("diagnostico_casa")
    if re.search(_HA + r"\b.*\b(?:caiu|fora do ar|"
                 r"nao responde|nao respondeu|"
                 r"nao conecta|sumiu|morreu)\b", t) or \
            re.search(r"\b(?:casa|servidor)\b.*\b"
                      r"(?:caiu|fora do ar|nao responde|"
                      r"sumiu)\b", t):
        return pedido("diagnostico_casa")
    if re.search(r"^(?:confere|conferir|checa|checar|"
                 r"testa|testar|ve|ver)\b.*\b(?:conexao|"
                 r"conectado|responde|vivo)\b.*\b"
                 + _ALVO + r"\b", t) or \
            re.search(r"^(?:confere|checa|testa)\b.*\b"
                      + _HA + r"\b", t):
        return pedido("diagnostico_casa")
    if re.search(_HA + r"\b.*\b(?:ta|esta|tah)\s+"
                 r"(?:vivo|respondendo|conectado|"
                 r"funcionando|ligado)\b", t):
        return pedido("diagnostico_casa")

    # --- conectar / reconectar ---
    _conecta = (r"(?:conecta|conectar|conecte|"
                r"conectando|reconecta|reconectar|"
                r"reconecte|coneta|conetar)")
    if re.search(r"^" + _conecta + r"\b.*\b" + _ALVO
                 + r"\b", t) or \
            re.search(r"^" + _conecta + r"\s+"
                      r"(?:no|na|ao|a|o|com)\s+"
                      + _ALVO + r"\b", t) or \
            re.search(r"\b" + _ALVO + r"\b.*\b"
                      + _conecta + r"\b", t):
        # 'conecta o celular...' ja saiu no _OUTRO;
        # 'conecta na tv' nao cita alvo da casa.
        return pedido("conectar_casa")

    # --- aprender / estudar a casa ---
    _aprende = (r"(?:aprende|aprender|aprenda|"
                r"aprendendo|estuda|estudar|estude|"
                r"conhece|conhecer|mapeia|mapear|"
                r"varre|varrer|escaneia|escanear|"
                r"levanta|levantar|explora|explorar)")
    if re.search(r"^" + _aprende + r"\b.*\b" + _ALVO
                 + r"\b", t) or \
            re.search(r"^" + _aprende + r"\s+"
                      r"(?:tudo|toda|inteira|tudo da|"
                      r"tudo do)\b.*\b" + _ALVO + r"\b",
                      t):
        return pedido("aprender_casa")

    # --- inventario / o que tem / lista entidades ---
    if re.search(r"\binventari\w*\b", t) and \
            re.search(r"\b(?:casa|home|assistente|"
                      r"entidades|servicos|completo|"
                      r"servidor)\b", t):
        return pedido("inventario")
    if re.search(r"^(?:lista|listar|mostra|mostrar|"
                 r"quais|quantas)\b.*\bentidades\b", t) \
            or re.fullmatch(r"entidades(?: da casa|"
                            r" do home ?assist\w*)?", t):
        return pedido("inventario")
    if re.search(r"\b(?:o que|que|oq)\s+tem\b.*\b"
                 r"(?:na|no|em)\s+" + _ALVO + r"\b", t) \
            or re.search(r"\bo que tem\b.*\b"
                         r"(?:entidades|aparelhos|"
                         r"dispositivos)\b.*\b" + _ALVO
                         + r"\b", t):
        return pedido("inventario")
    if re.search(r"^(?:lista|listar|mostra|mostrar|"
                 r"quais)\b.*\b(?:aparelhos|"
                 r"dispositivos)\b.*\b" + _ALVO + r"\b",
                 t):
        return pedido("inventario")
    return None


# --------------------------------------- diagnostico HA fora --
def _ping_real(host, timeout=1.0, runner=None):
    """True/False/None (nao deu pra pingar). Ping de
    verdade, curto, sem shell."""
    runner = runner or subprocess.run
    try:
        resultado = runner(
            ["ping", "-c", "1", "-W",
             str(max(1, int(timeout))), str(host)],
            capture_output=True, timeout=timeout + 2)
        return resultado.returncode == 0
    except Exception:
        return None


def _tcp_real(host, porta, timeout=1.5):
    """'aberta' | 'fechada' (recusou: host existe) |
    'sem_resposta' (timeout/sem rota)."""
    try:
        with socket.create_connection(
                (host, int(porta)), timeout=timeout):
            return "aberta"
    except ConnectionRefusedError:
        return "fechada"
    except Exception:
        return "sem_resposta"


def diagnosticar(cfg=None, pasta=None, transporte=None,
                 ping=None, tcp=None, agora=None):
    """Diagnostico real e honesto do HA.

    Devolve dict {ok, causa, host, porta, entidades,
    ping, tcp:{80,8123}, texto, relatorio} — texto
    SEMPRE preenchido (silencio e bug), causa curta
    distinguida, relatorio sanitizado pro correio
    (sem token/segredo). ping/tcp injetaveis.
    """
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    host = cliente.host or ""
    diag = {"ok": False, "causa": "", "host": host,
            "porta": 0, "entidades": 0, "ping": None,
            "tcp": {}, "texto": "", "relatorio": None,
            "quando": time.time() if agora is None
            else agora}
    if cliente.erro_url or not host:
        diag["causa"] = "endereco_invalido"
        diag["texto"] = (
            "Não conectei, Senhor: o endereço guardado "
            "do assistente da casa não serve. Confere "
            "o IP dele na tela Casa (era 192.168.2.114) "
            "— se mudou, me diz o novo.")
        diag["relatorio"] = _relatorio(diag)
        return diag
    if not cliente.token:
        diag["causa"] = "sem_token"
        diag["ping"] = (ping(host) if ping is not None
                        else _ping_real(host))
        for porta in (80, 8123):
            diag["tcp"][porta] = (
                tcp(host, porta) if tcp is not None
                else _tcp_real(host, porta))
        achou = diag["ping"] is True or \
            "aberta" in diag["tcp"].values()
        diag["texto"] = (
            ("Achei o servidor da casa em %s, Senhor, "
             "mas falta o token do assistente da "
             "casa. " % host if achou else
             "Não achei o servidor da casa em %s e "
             "ainda falta o token, Senhor. "
             "Confere se tá ligado, cabo/wifi e se "
             "o IP mudou. " % host)
            + "Gera um token de longa duração no "
              "perfil dele e cola na Conversa do PC "
              "que eu guardo mascarado — nunca no "
              "Telegram.")
        diag["relatorio"] = _relatorio(diag)
        return diag
    # API primeiro (rapido se ele ta vivo); ping/TCP
    # so na falha, pra distinguir a causa sem
    # inventar e sem atrasar o sucesso.
    conectado, _texto = cliente.testar()
    diag["porta"] = int(cliente.porta_atual or 0)
    if conectado:
        ok, estados = cliente.estados()
        diag["entidades"] = (len(estados)
                             if ok and isinstance(
                                 estados, list) else 0)
        diag["ok"] = True
        diag["causa"] = ""
        diag["texto"] = (
            "Conectei no assistente da casa, Senhor: "
            "%s, porta %d, %d entidades. Fiz direto, "
            "sem navegador."
            % (host, diag["porta"], diag["entidades"]))
        return diag
    diag["ping"] = (ping(host) if ping is not None
                    else _ping_real(host))
    for porta in (80, 8123):
        diag["tcp"][porta] = (
            tcp(host, porta) if tcp is not None
            else _tcp_real(host, porta))
    causa = cliente.ultima_causa or "nao_respondeu"
    # Cruza API x ping/TCP pra nao inventar: TCP
    # recusando nas duas = porta fechada (host vivo,
    # servico fora); nada respondendo = fora da rede.
    tcp_vals = list(diag["tcp"].values())
    if causa in ("fora_da_rede", "nao_respondeu",
                 "porta_fechada"):
        if tcp_vals and all(v == "fechada"
                            for v in tcp_vals):
            causa = "porta_fechada"
        elif "aberta" in tcp_vals:
            causa = "outro_servico"
        elif diag["ping"] is False or all(
                v == "sem_resposta" for v in tcp_vals):
            causa = "fora_da_rede"
    diag["causa"] = causa
    diag["texto"] = _texto_causa(diag)
    diag["relatorio"] = _relatorio(diag)
    return diag


def _texto_causa(diag):
    host = diag.get("host") or "?"
    causa = diag.get("causa") or "nao_respondeu"
    conferir = ("Confere o servidor da casa, Senhor: "
                "tá ligado? cabo/wifi ok? o IP mudou "
                "(era %s)? Sigo tentando espaçado e "
                "aviso quando voltar." % host)
    textos = {
        "fora_da_rede": (
            "O assistente da casa não respondeu em "
            "%s, Senhor — ping e portas 80/8123 sem "
            "resposta: parece fora da rede. %s"
            % (host, conferir)),
        "porta_fechada": (
            "O servidor da casa respondeu em %s, "
            "Senhor, mas as portas 80 e 8123 "
            "recusaram: o Home Assistant parece "
            "parado lá dentro. %s" % (host, conferir)),
        "token_recusado": (
            "Achei o assistente da casa em %s, "
            "Senhor, mas ele recusou o token. Gera "
            "um token novo no perfil dele "
            "(segurança → tokens de longa duração) "
            "e cola na Conversa do PC — nunca no "
            "Telegram." % host),
        "outro_servico": (
            "Algo respondeu em %s, Senhor, mas não "
            "foi o Home Assistant (portas 80/8123). "
            "Não vou fingir que conectou. %s"
            % (host, conferir)),
        "sem_token": (
            "Falta o token do assistente da casa, "
            "Senhor — cola na Conversa do PC que eu "
            "guardo mascarado."),
        "endereco_invalido": (
            "O endereço guardado do assistente da "
            "casa não serve, Senhor — confere o IP "
            "na tela Casa."),
    }
    return textos.get(
        causa,
        "Não conectei no assistente da casa em %s, "
        "Senhor (%s). %s" % (host, causa, conferir))


def _relatorio(diag):
    """Relatorio de erro sanitizado pro correio:
    causa/host/portas/ping, nunca token/segredo."""
    tcp = diag.get("tcp") or {}
    return {
        "area": "casa_ha",
        "tentou": "conectar/diagnosticar o assistente "
                  "da casa",
        "aconteceu": "HA nao conectou: %s em %s "
                     "(ping=%s, tcp80=%s, tcp8123=%s)"
                     % (diag.get("causa") or "?",
                        diag.get("host") or "?",
                        diag.get("ping"),
                        tcp.get(80, "?"),
                        tcp.get(8123, "?")),
        "causa_possivel": {
            "fora_da_rede": "servidor desligado, fora "
                            "do wifi/cabo ou IP mudou",
            "porta_fechada": "host vivo, Home "
                             "Assistant parado",
            "token_recusado": "token revogado/expirado",
            "outro_servico": "outro servico nas "
                             "portas 80/8123",
            "sem_token": "token nao guardado",
            "endereco_invalido": "IP/endereco "
                                 "guardado invalido",
        }.get(diag.get("causa") or "",
              "HA fora do ar, causa a confirmar no "
              "servidor da casa"),
    }


# --------------------------------- episodio caiu/voltou 1x --
class EpisodioHA(object):
    """Aviso 1x por episodio + backoff espacado.

    registrar(ok, entidades, causa, host) devolve o
    texto de aviso ou None: caiu avisa 1x (na 2a
    falha seguida, pra nao gritar num flicker),
    voltou avisa 1x com N entidades, o resto e
    silencio. espera_s() = backoff da proxima
    tentativa.
    """

    def __init__(self):
        self.falhas = 0
        self.fora = False

    def espera_s(self):
        if not self.falhas:
            return 0
        indice = min(self.falhas - 1,
                     len(BACKOFF_RECONEXAO_S) - 1)
        return BACKOFF_RECONEXAO_S[indice]

    def registrar(self, ok, entidades=0, causa="",
                  host=""):
        if ok:
            voltou = self.fora
            self.falhas = 0
            self.fora = False
            if voltou:
                return ("O assistente da casa voltou, "
                        "Senhor — %d entidades. "
                        "Varredura retomada."
                        % int(entidades or 0))
            return None
        self.falhas += 1
        if not self.fora and self.falhas >= 2:
            self.fora = True
            detalhe = {
                "fora_da_rede": "não respondeu na "
                                "rede",
                "porta_fechada": "portas 80/8123 "
                                 "recusaram",
                "token_recusado": "recusou o token",
                "outro_servico": "outro serviço "
                                 "respondeu",
            }.get(causa or "", "não respondeu")
            onde = (" em %s" % host) if host else ""
            return ("O assistente da casa caiu, "
                    "Senhor — %s%s. Sigo tentando "
                    "espaçado e aviso quando voltar. "
                    "Confere o servidor da casa: "
                    "ligado? cabo/wifi? IP mudou?"
                    % (detalhe, onde))
        return None
