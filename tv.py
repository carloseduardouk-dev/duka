# tv.py — Ultron v7.7.4 (base v7.7.3)
# v7.7.4 (ordens do Senhor: "TV so HA/casa, sem
# direto" + "Roku HA sala, YouTube quarto/sala" +
# "Pausar descoberta sozinha, usar HA"): aqui so
# RECONHECE o pedido (app + destino quarto/sala/
# roku/philips); quem executa e casa_ha.py pelo
# assistente da casa. ADB/DIAL/Roku direto e
# print da TV aposentados: funcoes antigas
# confessam curto e NAO tocam rede/runner nenhum.
# Dados guardados (nome/IP/apps aprendidos) nao
# sao apagados — so param de ser usados.
# v7.7.1 (bug real do Senhor: pediu pro Home
# Assistant abrir o YouTube e o Ultron abriu a
# Musica no PC): destino TV/Home Assistant/
# assistente da casa/cerebro da casa/Philips em
# qualquer posicao da frase ancorada ('home assist
# abre o youtube', 'pede pro home assistant abrir
# youtube', 'abre o youtube pelo assistente da
# casa', typos) e da TV Philips — nunca Musica/
# YouTube no PC. Sem destino dito, PC igual.
# v7.6.8 (Senhor: YouTube na TV AINDA com erro;
# ordem: ADB pacote direto): abrir app confere os
# pacotes INSTALADOS na TV (pm list packages) e so
# lanca o que a TV anuncia ter — nunca chuta pacote;
# pacote que funcionou fica aprendido no estado da
# TV; app generico pelo nome segue o mesmo caminho.
# v7.6.6 (Senhor: YouTube na TV com erro 400 do
# Home Assistant em select_source): abrir app
# prefere o ADB pareado (YouTube/Spotify/Musica/
# Netflix, pacote em foco confirma); o HA so entra
# validado (casa_ha.abrir_app_tv) e 400/sem source
# cai pro ADB com frase honesta + relatorio no
# correio. "tv philips" tambem reconhece o pedido.
# v7.5.5 (bug real, Telegram): 'Abre o YouTube na
# tv' abria o YouTube dentro da Musica no PC: o
# bloco do PC rodava antes e ignorava o 'na tv'.
# Agora reconhecer_abrir_app_tv (ancorado, apps do
# catalogo APPS_TV) roda ANTES no comandos.py e o
# app abre na TV pelo ADB pareado (reconectar +
# ler o app em foco, v7.5.2); sem 'na tv', o PC
# continua igual. E capturar_print_tv: screencap
# ADB pro /printtv, PNG conferido, falha honesta
# distinta, sem inventar standby.
# v7.5.2 (bug real, Senhor, TV ligada): Vol + dizia
# 'nao confirmou, standby profundo'. Causa: comando
# ADB sem reconectar antes e sem ler o efeito.
# Agora connect IP:porta guardada antes, comando,
# leitura de volta (volume/tela/app); falha distingue
# inalcancavel x nao aceitou x nao confirmou, sem
# inventar standby; falha real gera relatorio curto
# pro correio via relatar_erro (log_reinicio).
# v7.4.7 (bug real, Senhor): a Philips Android mostra
# 'Parear com o dispositivo' com IP:porta e codigo
# Wi-Fi de 6 digitos, mas a Casa > TV Philips nao tinha
# onde por o codigo. parear_adb_codigo(): adb pair
# IP:porta codigo e depois adb connect; codigo nunca
# guardado/logado/ecoado; frases curtas com Senhor.
# v6.9.9 (TV pelo caminho aberto e educado)
# Exemplo do Carlos: ele so via o IP da TV. Agora o Ultron
# forca descobrir marca/modelo pelo que a TV anuncia
# (mDNS/SSDP/UPnP/DIAL, descoberta_rede.py) e, sendo TV,
# controla pelo caminho aberto: "toca Sin Pijama no
# YouTube da TV" abre o YouTube nela via DIAL (o protocolo
# que a propria TV anuncia pra isso; Cast anunciado conta
# como sinal de TV, o lancamento educado e o DIAL).
# Educado sempre: se a TV exigir permissao/pareamento, ele
# pede pra aceitar NA TELA da TV e tenta de novo depois —
# nunca tenta senha, nunca entra em conta/arquivo de
# ninguem. Sem DIAL anunciado, diz honesto e oferece
# configurar (ADB com pareamento na tela, instalador.py).
# Sem Qt; HTTP e resolvedor de video injetaveis pra teste
# com TV falsa, sem rede de verdade.
import json
import os
import re
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
TIMEOUT_TV_S = 6


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


# ------------------------------------------------------ comando --
def reconhecer_pedido_tv(texto):
    """'toca Sin Pijama no YouTube da TV' -> {busca};
    'abre o YouTube na TV' -> {busca: ''};
    'configura a TV' -> {configurar: True}. None se nao e."""
    original = re.sub(r"\s+", " ", str(texto or "")).strip()
    t = _sem_acento(original).lower().strip(" .!?")
    if re.search(r"\b(configura|configurar|pareia|parear|"
                 r"conecta|conectar)\b", t) and re.search(
                     r"\b(tv|televisao)\b", t):
        return {"configurar": True, "busca": ""}
    if not re.search(r"\b(tv|televisao)\b", t):
        return None
    m = re.search(
        r"\b(?:toca|tocar|coloca|colocar|poe|por|passa|"
        r"passar|reproduz|reproduzir)\s+(.+?)\s+"
        r"(?:no|na|pelo|pela)\s+(?:youtube\s+)?"
        r"(?:da\s+|na\s+|no\s+)?(?:tv|televisao)\b",
        original, re.IGNORECASE)
    if m:
        busca = m.group(1).strip(" .!?\"'")
        busca = re.sub(r"^(a musica|o video|musica|video)\s+",
                       "", busca, flags=re.IGNORECASE)
        return {"busca": busca}
    m = re.search(
        r"\b(?:toca|tocar|coloca|colocar)\s+(.+?)\s+"
        r"(?:no|na)\s+youtube\b.*\b(?:tv|televisao)\b",
        original, re.IGNORECASE)
    if m:
        return {"busca": m.group(1).strip(" .!?\"'")}
    if re.search(r"\b(abre|abrir|liga|ligar)\b", t) \
            and "youtube" in t:
        return {"busca": ""}
    if re.search(r"\byoutube\b", t) and re.search(
            r"\b(toca|tocar|coloca|abre|abrir)\b", t):
        return {"busca": ""}
    return None


# -------------------------------------- abrir app na TV (v7.5.5) --
# Catalogo fechado = APPS_TV (youtube/spotify/musica).
# Ancorado na frase inteira: conversa comum ("youtube
# na tv e bom", "vi um video do youtube") nao dispara.
_ALIASES_APP_TV = (
    ("youtube", r"(?:youtube|you tube|youtub|yutube|"
                r"iutube)"),
    ("spotify", r"(?:spotify|spotfy|spotifi|spotifai)"),
    ("musica", r"(?:musica|musicas)"),
    ("netflix", r"(?:netflix|netiflix|netflx)"),
)
NOMES_APPS_TV = {"youtube": "YouTube",
                 "spotify": "Spotify",
                 "musica": "Música",
                 "netflix": "Netflix"}


def _norm_frase_tv(texto):
    t = _sem_acento(str(texto or "")).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi |ola )?(ultron )+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|ai|viu)$", "", t)
    return t.strip()


# Destino dito = TV Philips, mesmo falando pelo
# assistente da casa (v7.7.1): ele e a mao, a TV e
# onde o app abre. "casa" sozinha NAO entra aqui
# ("em casa" pode ser o PC); os nomes dele entram.
_DESTINO_HA = (
    r"(?:home ?(?:assist\w*|asist\w*)"
    r"|assistente da (?:casa|cada)"
    r"|assistente de casa"
    r"|cerebro da (?:casa|cada)"
    r"|servidor da casa)")
_NAO_E_APP_TV = (
    "video", "filme", "musica", "canal", "jogo",
    "site", "navegador", "menu", "configuracoes",
    "ajustes", "casa", "home", "assistente", "tv",
    "televisao", "philips", "luz", "luzes",
    "lampada", "lampadas", "porta", "portao",
    "quarto", "sala", "roku", "rocu", "samsung",
    "janela", "cortina", "tomada", "camera",
    "volume", "ar", "ventilador", "quarto", "sala",
    "youtube", "youtub", "netflix", "spotify")
# Parte do nome generico que denuncia conversa/
# destino, nao app ("youtube e bom na tv").
# "prime video" segue valendo: video sozinho e
# que nao e app.
_PARTE_NAO_E_APP_TV = (
    "youtube", "youtub", "netflix", "spotify",
    "home", "assistente", "casa", "tv", "philips",
    "luz", "porta", "portao", "volume")


def _padroes_abrir_app_tv(app_re):
    """Frases ancoradas de abrir app com destino TV
    ou assistente da casa (v7.7.1). app_re e o alias
    do catalogo ou o grupo de captura generico."""
    tv_re = (r"(?:(?:tv|televisao|televisor|tivi)"
             r"(?: philips)?|philips|quarto|sala|"
             r"roku|rocu)")
    destino = r"(?:" + tv_re + r"|" + _DESTINO_HA + r")"
    lugar = (r"(?:na|no|pra|para|pela|pelo|via|com|pro)"
             r" (?:a |o )?" + destino
             + r"(?: do quarto| da sala)?")
    verbo = (r"(?:abre|abrir|abra|abri|coloca|colocar|"
             r"poe|por|bota|botar|liga|ligar|ligue|"
             r"inicia|iniciar|manda|mandar|quero|queria)")
    pedir = (r"(?:pede|pedir|manda|mandar|fala|falar|"
             r"diz|dizer)")
    # depois do verbo: [ai] [ver/assistir] [o/a]
    # [app/aplicativo] [do/da] <app>
    alvo = (r"(?: ai)? (?:ver |assistir )?"
            r"(?:o |a |os |as )?"
            r"(?:app |aplicativo )?(?:do |da )?"
            + app_re)
    return (
        # abre [ai] [o] youtube [ai] na tv / pelo
        # assistente da casa / no home assistant
        r"^" + verbo + alvo + r"(?: ai)? " + lugar + r"$",
        # abre na tv / pelo home assist o youtube
        r"^" + verbo + r"(?: ai)? " + lugar + alvo + r"$",
        # youtube na tv / pelo home assistant
        r"^" + app_re + r" " + lugar + r"$",
        # na tv abre o youtube
        r"^" + lugar + r" " + verbo + alvo + r"$",
        # home assist / assistente da casa / cerebro
        # da casa / philips abre o youtube
        r"^(?:a |o )?" + destino + r" " + verbo
        + alvo + r"(?: " + lugar + r")?$",
        # pede/manda/fala pro home assistant [pra]
        # abrir o youtube
        r"^" + pedir + r" (?:pro|pra|para|ao|a) "
        r"(?:o |a )?" + destino
        + r"(?: pra| para)? " + verbo + alvo
        + r"(?: " + lugar + r")?$",
        # quero que o home assistant abra o youtube
        r"^quero que (?:o |a )?" + destino + r" "
        + verbo + alvo + r"(?: " + lugar + r")?$",
    )


def _alvo_destino_tv(t):
    """Destino dito na frase normalizada: sala/
    roku, quarto/philips, samsung so pelo nome."""
    if re.search(r"\b(sala|roku|rocu)\b", t):
        return "sala"
    if re.search(r"\b(quarto|philips)\b", t):
        return "quarto"
    if "samsung" in t:
        return "samsung"
    return ""


def reconhecer_abrir_app_tv(texto):
    """'abre o youtube na tv' / 'home assist abre o
    youtube' / 'pede pro assistente da casa abrir
    youtube' -> {app, nome} da TV Philips (v7.7.1).
    Frase de comando ancorada com destino dito (TV,
    Philips ou assistente da casa, typos valem).
    None = nao e (sem destino, PC/conversa seguem o
    caminho de sempre). 'toca X no youtube da tv'
    NAO entra: busca continua no caminho antigo."""
    t = _norm_frase_tv(texto)
    if not t or len(t.split()) > 12:
        return None
    for app, alias in _ALIASES_APP_TV:
        if any(re.match(padrao, t)
               for padrao in
               _padroes_abrir_app_tv(alias)):
            return {"app": app,
                    "nome": NOMES_APPS_TV[app],
                    "alvo": _alvo_destino_tv(t)}
    # v7.6.8: app generico pelo nome ('abre o
    # globoplay na tv', 'home assist abre o
    # globoplay'): ancorado igual; o pacote so e
    # lancado se a TV anunciar ele instalado
    # (abrir_app_adb confere pm list; sem chute).
    for padrao in _padroes_abrir_app_tv(
            r"([a-z0-9][a-z0-9 +]{1,30}?)"):
        m = re.match(padrao, t)
        if not m:
            continue
        nome_gen = m.group(1).strip()
        if nome_gen in _NAO_E_APP_TV \
                or len(nome_gen.split()) > 3 \
                or any(parte in _PARTE_NAO_E_APP_TV
                       for parte in
                       nome_gen.split()):
            continue
        chave = re.sub(r"[^a-z0-9]+", "", nome_gen)
        if chave:
            return {"app": chave,
                    "nome": nome_gen.title(),
                    "alvo": _alvo_destino_tv(t)}
    return None


# --------------------------------------------------- achar a TV --
FRASE_TV_HA = ("TV agora é só pelo assistente da "
               "casa, Senhor.")


def tv_conhecida(pasta_dados=None):
    """Aposentado (v7.7.4): descoberta propria
    pausada, quem conhece a TV e o assistente da
    casa. Nao varre rede nem le registro antigo
    pra controlar nada."""
    return None

def rotulo_tv(tv):
    partes = ["TV"]
    if tv.get("fabricante"):
        partes.append(tv["fabricante"])
    if tv.get("modelo"):
        partes.append("modelo %s" % tv["modelo"])
    nome = tv.get("nome") or ""
    texto = " ".join(partes)
    if nome and _sem_acento(nome).lower() not in \
            _sem_acento(texto).lower():
        texto += " '%s'" % nome
    if tv.get("ip"):
        texto += " (IP %s)" % tv["ip"]
    return texto


# --------------------------------------------------------- DIAL --
def _http_padrao(metodo, url, corpo=None,
                 timeout=TIMEOUT_TV_S):
    """Aposentado: sem HTTP direto pra TV."""
    return 0, ""


def resolver_video_id(busca, runner=None, which=None):
    """Sem busca direta pra TV (v7.7.4)."""
    return ""


def tocar_youtube(tv, busca="", http=None,
                  resolver=None):
    """Aposentado (DIAL direto): confessa e nao
    chama http nenhum. YouTube na TV e pelo
    assistente da casa (casa_ha.abrir_app_tv)."""
    return False, (FRASE_TV_HA + " Diz 'abre o "
                   "youtube no quarto' ou 'na sala' "
                   "que eu abro por ele."), "sem_pedido"


def texto_configurar(tv=None):
    return (FRASE_TV_HA + " Sem pareamento direto "
            "nem código: a Philips do quarto e o "
            "Roku da sala entram como integração "
            "nele (Configurações > Dispositivos), "
            "e eu controlo pelo que ele anuncia.")

# -------------------------------------------------- pareamento --
# Educado e oficial (v6.9.9): nao deixou conectar, ele pede
# o pareamento pelo caminho do aparelho e o Carlos aceita
# NA TELA dele. Estado real guardado: aguardando_aceite,
# pareado ou recusado. Nunca forca entrada, nunca tenta
# senha; recusou, ele conta e para de insistir.
ARQUIVO_PAREAMENTO = "tv_pareamento.json"


def _caminho_pareamento(pasta_dados=None):
    return (os.environ.get("ULTRON_TV_PAREAMENTO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_PAREAMENTO))


def ler_pareamento(pasta_dados=None):
    try:
        with open(_caminho_pareamento(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            return dados
    except Exception:
        pass
    return {"estado": "sem_pedido", "busca": "",
            "tv": "", "tentativas": 0}


def salvar_pareamento(estado, busca="", tv=None,
                      pasta_dados=None, tentativas=None):
    atual = ler_pareamento(pasta_dados)
    dados = {
        "estado": estado,
        "busca": busca if busca is not None
        else atual.get("busca", ""),
        "tv": rotulo_tv(tv) if tv else atual.get("tv", ""),
        "tentativas": tentativas if tentativas is not None
        else atual.get("tentativas", 0),
    }
    try:
        caminho = _caminho_pareamento(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return dados


def texto_estado_pareamento(pasta_dados=None):
    return (FRASE_TV_HA + " Não há pareamento "
            "direto pra conferir, Senhor.")

def reconhecer_aceite_tv(texto):
    """'ja aceitei na tv' / 'aceitei o pareamento' -> True."""
    t = _sem_acento(texto).lower()
    return bool(re.search(
        r"\b(ja aceitei|aceitei|autorizei|permiti)\b", t)
        and re.search(r"\b(tv|televisao|pareamento|tela)\b", t))


# ------------------------------------- caminho oficial (plano B) --
# Se nada funcionar mas ele enxerga a TV/aparelho (v6.9.9):
# pesquisa o modelo, descobre o caminho OFICIAL (app,
# protocolo, ferramenta), instala o necessario no PC pelo
# instalador existente (catalogo fechado) e tenta o
# pareamento educado. Fabricante travou no app/conta:
# conta honesto e pede ajuda a Muse pelo correio. Nunca
# invadir, nunca tentar senha, nunca explorar falha.
def caminho_oficial(tv):
    """Caminho oficial agora e um so: HA."""
    return {"caminho": "assistente da casa "
                       "(Home Assistant)",
            "pacote": "", "exige_app": False,
            "passos": "adicionar a TV/Roku como "
                      "integração no assistente da "
                      "casa e controlar por ele"}


def tocar_roku_ecp(tv, busca="", http=None,
                   resolver=None):
    """Aposentado (Roku direto): Roku da sala so
    pelo assistente da casa."""
    return False, (FRASE_TV_HA + " O Roku da sala "
                   "eu controlo por ele, Senhor."), \
        "sem_pedido"

# ---------------- TV Philips Android (v7.2.6) --
# Descoberta/identificacao na tela Casa, nome editavel,
# estado quando der; pareamento ADB guiado passo a
# passo com ele aceitando o aviso NA TV; pareado:
# ligar/desligar tela, volume, abrir app, tocar
# YouTube/musica COM confirmacao dele. Standby profundo
# sem rede = limite honesto, sem HDMI-CEC (ele recusou
# cabo). Nao fingir confirmado sem teste real.
ARQ_ESTADO_TV = "tv_estado.json"
APPS_TV = {
    "youtube": "com.google.android.youtube.tv",
    "spotify": "com.spotify.tv.android",
    "musica": "com.spotify.tv.android",
    # v7.6.6: Netflix tambem pelo ADB pareado
    # (pacote Android TV padrao; foco confirma).
    "netflix": "com.netflix.ninja",
}
# v7.6.8: candidatos CONHECIDOS por app — so valem
# se a TV anunciar o pacote instalado (pm list).
# A ordem e preferencia, nao chute: ausente na
# lista = nao lanca.
CANDIDATOS_APPS_TV = {
    "youtube": ("com.google.android.youtube.tv",
                "com.google.android.apps.youtube.tv",
                "com.google.android.youtube"),
    "spotify": ("com.spotify.tv.android",
                "com.spotify.music"),
    "musica": ("com.spotify.tv.android",
               "com.spotify.music"),
    "netflix": ("com.netflix.ninja",
                "com.netflix.mediaclient"),
}
KEYEVENTS_TV = {"ligar_tela": 224, "desligar_tela": 223,
                "volume_mais": 24, "volume_menos": 25,
                "mudo": 164}


def _caminho_estado_tv(pasta_dados=None):
    return (os.environ.get("ULTRON_TV_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQ_ESTADO_TV))


def carregar_estado_tv(pasta_dados=None):
    # Historico real (Jarvis antigo, dez/2026): IP
    # antigo pode ter mudado (redescobrir), JointSpace
    # porta 1925 FECHADA (nao insistir), ADB porta
    # 40901 conectou brevemente e ficou offline porque
    # faltou aceitar o aviso de depuracao na TV.
    padrao = {"nome": "TV Philips", "ip": "",
              "porta_adb": 40901, "pareado_adb": False,
              # v7.6.8: pacote que a TV anunciou e
              # abriu de verdade, por app (aprendido).
              "apps_pacotes": {}}
    try:
        with open(_caminho_estado_tv(pasta_dados),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            padrao.update({k: bruto[k] for k in padrao
                           if k in bruto})
    except Exception:
        pass
    return padrao


def adb_pareado(pasta_dados=None):
    """Aposentado: pareamento direto nao e mais
    usado (dado guardado fica guardado)."""
    return None

def salvar_estado_tv(estado, pasta_dados=None):
    atual = carregar_estado_tv(pasta_dados)
    atual.update(estado or {})
    try:
        caminho = _caminho_estado_tv(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        # v7.6.8: atomico + backup da anterior
        # (nunca desaprende pareamento/pacote).
        import persistencia as _per
        _per.gravar_json(caminho, atual)
    except Exception:
        pass
    return atual


def definir_nome_tv(nome, pasta_dados=None):
    nome = str(nome or "").strip()[:40]
    if not nome:
        return "Nome vazio não serve, Senhor."
    salvar_estado_tv({"nome": nome}, pasta_dados)
    return "Pronto: sua TV agora se chama '%s' aqui." % nome


def identificar_tv(tv=None, pasta_dados=None):
    """Estado da TV vem do assistente da casa
    (casa_ha.estado_tv_ha); aqui so a frase."""
    estado = carregar_estado_tv(pasta_dados)
    return {"achada": False, "nome": estado["nome"],
            "texto": (FRASE_TV_HA + " Estado real "
                      "dela eu leio nele, em Casa > "
                      "TVs, Senhor.")}

def passos_pareamento_adb(pasta_dados=None):
    return (FRASE_TV_HA + " Sem código de "
            "pareamento, Senhor: confere a Philips "
            "e o Roku dentro dele (Casa > TVs).")


def parear_adb_codigo(ip=None, porta=None, codigo="",
                      runner=None, which=None,
                      pasta_dados=None):
    """Aposentado: nao pareia, nao guarda nem ecoa
    codigo, nao chama runner nenhum."""
    return False, FRASE_TV_HA


def conectar_adb(ip=None, porta=None, runner=None,
                 which=None, pasta_dados=None):
    """Aposentado: nao conecta direto na TV."""
    return False, FRASE_TV_HA


def _conectar_antes(runner, alvo):
    """Aposentado: nunca chama o runner."""
    return "aposentado", ""


def pacotes_instalados_tv(runner, alvo):
    """Aposentado: apps da TV vem do source list
    do assistente da casa (casa_ha.apps_tv_ha)."""
    return set()


def abrir_app_adb(app, nome_app="", runner=None,
                  which=None, pasta_dados=None,
                  relatar_erro=None, dormir=None):
    """Aposentado: app na TV so pelo assistente
    da casa. Runner nunca chamado."""
    return {"ok": False, "texto": FRASE_TV_HA,
            "pacote": "", "categoria": "aposentado",
            "apps_novos": []}


def controlar_tv(acao, confirmado=False, runner=None,
                 which=None, pasta_dados=None,
                 relatar_erro=None):
    """Aposentado: controle da TV so pelo
    assistente da casa (casa_ha.controlar_tv_ha)."""
    return False, FRASE_TV_HA


def capturar_print_tv(destino, runner=None,
                      runner_binario=None, which=None,
                      pasta_dados=None,
                      relatar_erro=None):
    """Aposentado: print da TV era direto; pelo
    assistente da casa nao ha print da tela dela.
    Confessa sem tocar runner/arquivo."""
    return False, "aposentado", (
        "Print da TV não dá mais, Senhor: TV "
        "agora é só pelo assistente da casa e ele "
        "não me entrega a tela dela. Print do PC "
        "segue normal.")
