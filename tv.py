# tv.py — Ultron v7.10.5 (base v7.10.4)
# v7.10.5 (foto real do Senhor, 16/12 madrugada):
# depuracao Wi-Fi ATIVA na Philips do quarto,
# 192.168.2.113:44245, ja com dispositivo pareado.
# 44245 e a porta candidata conhecida: primeira a
# tentar, antes de qualquer sondagem; a velha
# 45241 esta aposentada (nao e principal, nao
# insisto nela) e o endpoint guardado vira 44245
# quando conectar. Se 44245 nao responder, a
# descoberta segue nesta ordem, SO no IP
# autorizado do dono (guardado/HA/mDNS
# androidtvremote2 so pro IP): adb mdns services,
# anuncio mDNS (_adb-tls-connect/_adb._tcp) e por
# ultimo sondagem leve das portas efemeras da
# depuracao sem fio NESSE IP (TCP connect curto +
# handshake ADB, concorrencia limitada, prazo;
# nunca outro IP/rede, nunca senha/codigo na
# forca bruta). Achou porta ADB: adb connect e
# guarda o endpoint. Pediu pareamento/codigo:
# paro e guio (tela da TV + campo mascarado
# Casa > TVs > Parear ADB ou 'codigo da tv' na
# Conversa; codigo nunca ecoado/guardado, nunca
# digito por ele). Com ADB conectado, pm list
# -3/-s manda: os 11 da foto pelo package REAL.
# v7.10.4 (bugs reais): Prime Video tem na TV mas
# nao abria (monkey categoria LAUNCHER nao acha app
# de TV, que e LEANBACK_LAUNCHER; candidatos so
# tinham 1 package) e a porta ADB guardada velha
# (45241) nao alcancava mais a TV. Agora: package
# vem do inventario real primeiro (candidatos
# conhecidos so como candidatos, variantes do
# Prime incluidas), lancamento resolve a activity
# leanback (cmd package resolve-activity / monkey
# LEANBACK_LAUNCHER) em vez de activity fixa, e a
# porta e redescoberta via mDNS (_adb-tls-connect,
# _adb._tcp; androidtvremote2 so confirma o IP)
# no IP conhecido, sem varredura agressiva —
# endpoint novo conectado fica guardado; se pedir
# pareamento/codigo na tela, para e guia o Senhor
# (nunca digita codigo por ele). Foto da TV dele:
# os 11 apps abrem pelo nome (aliases pt-BR/typos
# em tv_apps.APPS_CONHECIDOS).
# v7.10.3 (bug real: 'abre o YouTube na TV do
# quarto' nao abriu; HA nao anuncia app/source na
# Philips Android TV): reconhecimento ganha os
# apps conhecidos (Globoplay/Prime/Disney+/Max/
# Pluto/YouTube Music) e o ADB JA PAREADO volta
# SO como reserva do quarto, depois dos caminhos
# anunciados do HA (casa_ha.abrir_app_tv orquestra
# e confessa 'reserva ADB, nao foi o HA'). Reserva:
# reconecta no IP:porta guardados, confere pacote
# instalado (pm list), lanca so o conferido e so
# diz que abriu com o pacote em foco (dumpsys
# window/activity). Sem pareamento guardado, nao
# inventa IP/porta nem toca runner. Sala/Roku:
# ADB da Philips nunca entra.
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
import ipaddress
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
TIMEOUT_TV_S = 6


from texto_comum import sem_acento as _sem_acento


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
    ("youtubemusic",
     r"(?:youtube music|you tube music|"
     r"yutube music|musica do youtube|"
     r"youtube musica)"),
    ("crunchyroll",
     r"(?:crunchyroll|crunchy roll|crunchroll|"
     r"cranchiroll)"),
    ("paramountplus",
     r"(?:paramount plus|paramount mais|"
     r"paramountplus|paramount)"),
    ("mercadoplay",
     r"(?:mercado play|mercadoplay|"
     r"mercado livre play)"),
    ("multimediaplayer",
     r"(?:multimediaplayer|multi media player|"
     r"multimedia player|midia player|"
     r"media player|player de midia)"),
    ("wifidisplaysink",
     r"(?:wi fi display sink|wifi display sink|"
     r"wi fi display|wifi display|espelhar tela|"
     r"espelhamento de tela|espelhar a tela|"
     r"espelhamento|screen mirroring|miracast)"),
    # v7.10.8: apps da foto do Roku (pagina 1/8)
    ("guiaaovivo",
     r"(?:guia de tv ao vivo|guia tv ao vivo|"
     r"guia ao vivo|roku live tv guide|"
     r"live tv guide|guia de canais)"),
    ("adrenalinapura",
     r"(?:adrenalina pura mais|adrenalina pura|"
     r"adrenalinapura|adrenalina)"),
    ("livetv",
     r"(?:live tv|tv ao vivo|canais ao vivo|"
     r"laive tv)"),
    ("youtube", r"(?:youtube|you tube|youtub|yutube|"
                r"iutube)"),
    ("spotify", r"(?:spotify|spotfy|spotifi|spotifai)"),
    ("musica", r"(?:musica|musicas)"),
    ("netflix", r"(?:netflix|netiflix|netflx|"
                r"netflixs)"),
    ("globoplay", r"(?:globoplay|globo play|"
                  r"globoplei)"),
    ("primevideo",
     r"(?:prime video|amazon prime video|"
     r"amazon prime|primevideo|prime|"
     r"praime video)"),
    ("disneyplus",
     r"(?:disney plus|disney mais|disneyplus|"
     r"disney)"),
    ("max", r"(?:hbo max|max)"),
    ("pluto", r"(?:pluto tv|pluto)"),
)
NOMES_APPS_TV = {"youtube": "YouTube",
                 "youtubemusic": "YouTube Music",
                 "spotify": "Spotify",
                 "musica": "Música",
                 "netflix": "Netflix",
                 "globoplay": "Globoplay",
                 "primevideo": "Prime Video",
                 "disneyplus": "Disney+",
                 "max": "Max",
                 "pluto": "Pluto TV",
                 "crunchyroll": "Crunchyroll",
                 "paramountplus": "Paramount+",
                 "mercadoplay": "Mercado Play",
                 "multimediaplayer": "MultiMediaPlayer",
                 "livetv": "Live TV",
                 "guiaaovivo": "Guia de TV ao vivo",
                 "adrenalinapura": "Adrenalina Pura+",
                 "wifidisplaysink": "Wi-Fi Display Sink"}


def _norm_frase_tv(texto):
    t = _sem_acento(str(texto or "")).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi |ola )?((duka|ultron|jarvis) )+", "", t)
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
    "youtube", "youtub", "netflix", "spotify",
    # v7.9.8: verbo de casa nao e app ('conecta no
    # home assist' virava o app "Conecta" na TV).
    "aprende", "aprender", "estuda",
    "estudar", "inventario", "diagnostico",
    "diagnostica", "lista", "listar")
# Parte do nome generico que denuncia conversa/
# destino, nao app ("youtube e bom na tv").
# "prime video" segue valendo: video sozinho e
# que nao e app.
_PARTE_NAO_E_APP_TV = (
    "youtube", "youtub", "netflix", "spotify",
    "home", "assistente", "casa", "tv", "philips",
    "luz", "porta", "portao", "volume",
    "aprende", "aprender", "estuda", "inventario",
    "diagnostico")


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
    for indice, padrao in enumerate(
            _padroes_abrir_app_tv(
                r"([a-z0-9][a-z0-9 +]{1,30}?)")):
        m = re.match(padrao, t)
        if not m:
            continue
        nome_gen = m.group(1).strip()
        # v7.9.8: '<verbo> no home assist' sem verbo
        # de abrir (padrao app+lugar) e comando da
        # casa, nao app: 'conecta no home assist'
        # nunca vira o app "Conecta". Com 'abre o
        # conecta na tv' explicito, pode abrir.
        if indice == 2 and any(
                parte in (
                    "conecta", "conectar", "conecte",
                    "reconecta", "reconectar",
                    "aprende", "aprender", "estuda",
                    "estudar", "inventario",
                    "diagnostico", "diagnostica",
                    "lista", "listar", "que", "tem",
                    "confere", "conferir", "conexao",
                    "como", "qual", "quais", "onde",
                    "quando", "porque", "entidades")
                for parte in nome_gen.split()):
            continue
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
FRASE_TV_HA = ("TV pelo assistente da casa "
               "primeiro, Senhor; ADB pareado só "
               "como reserva no quarto.")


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
    return (FRASE_TV_HA + " A Philips do quarto e "
            "o Roku da sala entram como integração "
            "nele (Configurações > Dispositivos) e "
            "eu controlo pelo que ele anuncia; o "
            "ADB pareado da Philips só entra de "
            "reserva no quarto, confessado.")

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
# v7.10.5 (foto do Senhor): Philips do quarto com
# depuracao Wi-Fi ativa em 192.168.2.113:44245 e
# dispositivo ja pareado. 44245 tenta PRIMEIRO
# (antes de mDNS/sondagem); 45241 aposentada.
IP_TV_QUARTO_CONHECIDO = "192.168.2.113"
PORTA_ADB_CONHECIDA_QUARTO = 44245
PORTAS_ADB_APOSENTADAS = frozenset((45241,))
# Portas efemeras tipicas da depuracao sem fio do
# Android TV (a dele ja apareceu em 40901/44245).
FAIXA_PORTAS_ADB_SEM_FIO = (30000, 65535)
def _catalogo_apps_tv():
    """APPS_TV/CANDIDATOS da fonte unica
    (tv_apps.APPS_CONHECIDOS): candidato conhecido
    so vale presente no inventario real da TV."""
    try:
        import tv_apps as _ta
        candidatos = {
            chave: tuple(info["pacotes"])
            for chave, info in
            _ta.APPS_CONHECIDOS.items()}
    except Exception:
        candidatos = {
            "youtube": ("com.google.android.youtube.tv",),
            "primevideo": (
                "com.amazon.amazonvideo.livingroom",),
            "netflix": ("com.netflix.ninja",)}
    apps = {chave: pacotes[0]
            for chave, pacotes in candidatos.items()
            if pacotes}
    return apps, candidatos


APPS_TV, CANDIDATOS_APPS_TV = _catalogo_apps_tv()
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
              "porta_adb": 44245, "pareado_adb": False,
              # v7.10.5: porta de PAREAMENTO e outra
              # (tela Parear com o dispositivo), nao
              # confundir com a de conexao.
              "porta_pareamento": 0,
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
    """Estado guardado se o ADB da Philips esta
    pareado (ip + pareado_adb), senao None. So a
    reserva do quarto usa isto (v7.10.3), depois
    dos caminhos anunciados do HA."""
    estado = carregar_estado_tv(pasta_dados)
    if estado.get("pareado_adb") and estado.get("ip"):
        return estado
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
                      "TVs, Senhor. ADB de reserva: "
                      + ("pareado guardado, tento "
                         "%s:%d primeiro."
                         % (estado.get("ip")
                            or IP_TV_QUARTO_CONHECIDO,
                            PORTA_ADB_CONHECIDA_QUARTO)
                         if adb_pareado(pasta_dados)
                         else "tento %s:%d (depuracao "
                              "ativa na sua foto) e "
                              "guio o pareamento se "
                              "ela pedir."
                              % (estado.get("ip")
                                 or IP_TV_QUARTO_CONHECIDO,
                                 PORTA_ADB_CONHECIDA_QUARTO)))}

def passos_pareamento_adb(pasta_dados=None):
    estado = carregar_estado_tv(pasta_dados)
    ip = estado.get("ip") or IP_TV_QUARTO_CONHECIDO
    return (
        "Parear a reserva ADB da Philips, Senhor:\n"
        "1) TV ligada, mesmo Wi-Fi do PC, e "
        "Depuração sem fio ATIVADA nela (na sua "
        "foto ela já tava ativa em %s:%d, com "
        "dispositivo pareado — tento essa porta "
        "primeiro).\n"
        "2) Se ela pedir pareamento: na TV, "
        "Opções do desenvolvedor → Depuração sem "
        "fio → Parear com o dispositivo.\n"
        "3) Ela mostra IP:porta de pareamento e "
        "código de 6 dígitos. Põe IP, porta e "
        "código no campo mascarado em Casa > TVs "
        "> Parear ADB (reserva), ou diz 'código "
        "da tv' + os 6 dígitos aqui na Conversa "
        "do PC — o código nunca é ecoado nem "
        "guardado, e eu nunca digito por você.\n"
        "O caminho normal segue sendo o "
        "assistente da casa; o ADB só entra de "
        "reserva no quarto, confessado."
        % (ip, PORTA_ADB_CONHECIDA_QUARTO))


def reconhecer_parear_tv(texto):
    """'parear tv'/'código da tv' e parafases/typos
    -> {tipo: parear_tv} (guia, sem codigo) ou
    {tipo: parear_tv_codigo, codigo} quando ele
    mesmo forneceu os 6 digitos. O codigo vai so
    na memoria pro executor: nunca ecoar/guardar/
    logar. Negacao e conversa nao disparam."""
    bruto = str(texto or "").strip()
    t = _sem_acento(bruto).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi |ola )?((duka|ultron|jarvis) )+", "", t)
    if not t or re.search(
            r"\b(nao|nunca|nem|cancela|esquece)\b", t):
        return None
    t = re.sub(r"^(?:quero|queria|preciso|como|"
               r"me ajuda a|ajuda a) ", "", t)
    m = re.match(
        r"^(?:pareia|parear|pareando|"
        r"conecta|conectar|reconecta|reconectar|"
        r"configura|configurar|arruma|arrumar) "
        r"(?:a |o )?(?:tv|televisao|televisor|"
        r"philips|adb)(?: do quarto)?"
        r"(?: com (?:o )?codigo)?"
        r"(?: (\d{6}))?$", t)
    if not m:
        m = re.match(
            r"^pareamento (?:da|de|do) "
            r"(?:tv|televisao|philips|adb)"
            r"(?: do quarto)?$", t)
        if m:
            return {"tipo": "parear_tv"}
    if m:
        if m.group(1):
            return {"tipo": "parear_tv_codigo",
                    "codigo": m.group(1)}
        return {"tipo": "parear_tv"}
    m = re.match(
        r"^(?:o )?codigo (?:da|de|do) "
        r"(?:tv|televisao|philips|adb)"
        r"(?: e| eh)?(?: (\d{6}))?$", t)
    if m:
        if m.group(1):
            return {"tipo": "parear_tv_codigo",
                    "codigo": m.group(1)}
        return {"tipo": "parear_tv"}
    m = re.match(
        r"^(?:pareia|parear) com (?:o )?codigo "
        r"(\d{6})$", t)
    if m:
        return {"tipo": "parear_tv_codigo",
                "codigo": m.group(1)}
    return None


def _adb_runner_padrao(argv, timeout=10):
    try:
        saida = subprocess.run(
            argv, capture_output=True, text=True,
            timeout=timeout)
        return saida.returncode, (
            (saida.stdout or "") + (saida.stderr or ""))
    except Exception:
        return 1, ""


def parear_adb_codigo(ip=None, porta=None, codigo="",
                      runner=None, which=None,
                      pasta_dados=None,
                      transporte_mdns=None,
                      sondar_fn=None):
    """Reserva ADB (v7.10.5): adb pair IP:porta_de_
    pareamento codigo (6 digitos da tela, ele
    forneceu) e depois descobre a porta de CONEXAO
    (44245 conhecida primeiro, adb mdns services,
    mDNS, sondagem so no IP autorizado) e conecta.
    Codigo nunca guardado/logado/ecoado. So marca
    pareado com pair confirmado; conectado so com
    get-state=device."""
    estado = carregar_estado_tv(pasta_dados)
    ip = str(ip or estado.get("ip")
             or IP_TV_QUARTO_CONHECIDO).strip()
    m = re.match(r"^(\d+\.\d+\.\d+\.\d+):(\d+)$", ip)
    if m:
        ip, porta = m.group(1), int(m.group(2))
    if porta in (None, ""):
        porta = estado.get("porta_pareamento") or 0
    try:
        porta = int(porta)
    except (TypeError, ValueError):
        porta = 0
    codigo = re.sub(r"[\s\-]", "", str(codigo or ""))
    if not re.match(r"^\d{6}$", codigo):
        return False, ("Código inválido, Senhor: "
                       "são 6 dígitos da tela da TV.")
    if not _ip_autorizado_valido(ip) \
            or not 1 <= porta <= 65535:
        return False, ("IP ou porta de pareamento "
                       "inválidos, Senhor — confere "
                       "na tela da TV (Parear com o "
                       "dispositivo mostra os dois).")
    which = which or shutil.which
    if not which("adb"):
        return False, ("ADB não instalado, Senhor. "
                       "Diz 'instala o adb'.")
    runner = runner or _adb_runner_padrao
    alvo_par = "%s:%d" % (ip, porta)
    try:
        rc, saida = runner(
            ["adb", "pair", alvo_par, codigo])
    except Exception:
        rc, saida = 1, ""
    texto = (saida or "").lower()
    if rc != 0 or "paired" not in texto \
            or "failed" in texto or "unable" in texto:
        return False, ("Não pareou, Senhor. Confere "
                       "código, IP e porta de "
                       "pareamento na TV e tenta de "
                       "novo — código novo a cada "
                       "tela de pareamento.")
    salvar_estado_tv(
        {"ip": ip, "porta_pareamento": porta,
         "pareado_adb": True}, pasta_dados)
    estado = carregar_estado_tv(pasta_dados)
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            transporte_mdns=transporte_mdns,
            sondar_fn=sondar_fn, ip_autorizado=ip)
    if ligacao == "conectado":
        return True, ("Pareado e conectado com a "
                      "TV, Senhor (%s) — reserva "
                      "ADB pronta pro quarto. Diz "
                      "'lista completa de tudo que "
                      "tá instalado na tv' que eu "
                      "leio os packages reais."
                      % alvo)
    return False, ("Pareou, Senhor, mas ainda não "
                   "conectei na porta de conexão "
                   "(%s). Confere a Depuração sem "
                   "fio ativada na TV e diz 'lista "
                   "completa de tudo que tá "
                   "instalado na tv' que eu procuro "
                   "a porta só no IP dela."
                   % (detalhe or alvo))

def conectar_adb(ip=None, porta=None, runner=None,
                 which=None, pasta_dados=None,
                 transporte_mdns=None, sondar_fn=None):
    """Conecta a reserva ADB do quarto (v7.10.5):
    44245 conhecida primeiro no IP autorizado,
    depois adb mdns services/mDNS/sondagem so
    nesse IP. Aceite/pareamento e na TV. So marca
    pareado com get-state=device confirmado."""
    estado = carregar_estado_tv(pasta_dados)
    ip = str(ip or estado.get("ip")
             or IP_TV_QUARTO_CONHECIDO).strip()
    if not _ip_autorizado_valido(ip):
        return False, ("Sem IP válido da TV do "
                       "quarto, Senhor — confere na "
                       "tela dela (Depuração sem "
                       "fio mostra IP e porta).")
    which = which or shutil.which
    if not which("adb"):
        return False, ("ADB ainda não instalado no "
                       "PC, Senhor — diz 'instala o "
                       "adb' que eu instalo pelo "
                       "catálogo fechado.")
    runner = runner or _adb_runner_padrao
    if porta not in (None, ""):
        try:
            porta = int(porta)
        except (TypeError, ValueError):
            porta = 0
        if porta in PORTAS_ADB_APOSENTADAS:
            porta = PORTA_ADB_CONHECIDA_QUARTO
        if 1 <= porta <= 65535:
            estado = dict(estado)
            estado["ip"] = ip
            estado["porta_adb"] = porta
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            transporte_mdns=transporte_mdns,
            sondar_fn=sondar_fn, ip_autorizado=ip)
    if ligacao == "conectado":
        return True, ("Reserva ADB conectada na %s "
                      "(%s), Senhor — caminho "
                      "normal segue o assistente "
                      "da casa."
                      % (estado["nome"], alvo))
    if ligacao == "precisa_parear":
        return False, FRASE_PAREAR_ADB
    return False, ("Não conectou no ADB da %s "
                   "agora, Senhor (%s) — confere "
                   "TV ligada, Depuração sem fio "
                   "ATIVADA e mesmo Wi-Fi. Diz "
                   "'parear tv' que eu guio."
                   % (estado["nome"],
                      detalhe or alvo))

def _rodar_adb(runner, argv):
    try:
        codigo, saida = runner(argv)
    except Exception:
        return 1, ""
    return codigo, saida or ""


def _conectar_antes(runner, alvo):
    """adb connect + get-state. ('conectado' |
    'nao_aceitou' | 'inalcancavel', saida)."""
    _codigo, saida = _rodar_adb(
        runner, ["adb", "connect", alvo])
    texto = saida.lower()
    if "offline" in texto or "unauthorized" in texto:
        return "nao_aceitou", saida
    if "connected" in texto and "failed" not in texto \
            and "cannot" not in texto \
            and "unable" not in texto:
        _c, estado_saida = _rodar_adb(
            runner, ["adb", "-s", alvo, "get-state"])
        estado_txt = (estado_saida or "").strip().lower()
        if estado_txt == "device":
            return "conectado", saida
        if "unauthorized" in estado_txt \
                or "offline" in estado_txt:
            return "nao_aceitou", estado_saida
        return "inalcancavel", estado_saida
    return "inalcancavel", saida


SERVICOS_MDNS_ADB = (
    "_adb-tls-connect._tcp.local",
    "_adb._tcp.local",
    "_adb-tls-pairing._tcp.local",
    "_androidtvremote2._tcp.local")


def _ip_autorizado_valido(ip):
    """IP da TV do dono: IPv4 privado/de rede local.
    Publico/invalido nunca e sondado (v7.10.5)."""
    try:
        endereco = ipaddress.ip_address(
            str(ip or "").strip())
    except Exception:
        return False
    return endereco.version == 4 and bool(
        endereco.is_private or endereco.is_loopback
        or endereco.is_link_local)


def _coletar_mdns_adb(ip_conhecido="",
                      transporte_mdns=None,
                      timeout=2.5):
    """Anuncios mDNS da TV: {conexao: [...],
    pareamento: [...], ips_remote: set}. A porta
    do androidtvremote2 NAO e ADB (so confirma o
    IP); _adb-tls-pairing e a porta de pareamento
    (tela aberta), nao a de conexao."""
    resultado = {"conexao": [], "pareamento": [],
                 "ips_remote": set()}
    try:
        import descoberta_rede as _desc
        if transporte_mdns is not None:
            respostas = transporte_mdns(timeout)
        else:
            respostas = _desc.escutar_mdns(
                timeout, servicos=SERVICOS_MDNS_ADB)
    except Exception:
        return resultado
    for dados, ip_origem in respostas or []:
        try:
            aparelhos = _desc.parse_mdns(dados,
                                         ip_origem)
        except Exception:
            aparelhos = []
        for ap in aparelhos:
            servico = str(ap.get("servico")
                          or "").lower()
            ip = str(ap.get("ip") or "").strip()
            try:
                porta = int(ap.get("porta") or 0)
            except (TypeError, ValueError):
                porta = 0
            if "androidtvremote" in servico:
                if ip:
                    resultado["ips_remote"].add(ip)
                continue
            if not ip or not 1 <= porta <= 65535:
                continue
            item = {"ip": ip, "porta": porta,
                    "fonte": "mdns",
                    "servico": servico}
            if "adb-tls-pairing" in servico:
                resultado["pareamento"].append(item)
            elif "adb" in servico:
                resultado["conexao"].append(item)
    return resultado


def _ordenar_candidatos(candidatos, ip_conhecido,
                        ips_remote=()):
    def nota(cand):
        return (
            0 if ip_conhecido
            and cand["ip"] == ip_conhecido else 1,
            0 if cand["ip"] in ips_remote else 1,
            cand["ip"], cand["porta"])
    # So o IP autorizado entra: candidato de outro
    # IP (outro aparelho) nunca e tentado.
    if ip_conhecido:
        candidatos = [c for c in candidatos
                      if c["ip"] == ip_conhecido]
    return sorted(candidatos, key=nota)


def descobrir_endpoint_adb(ip_conhecido="",
                            transporte_mdns=None,
                            timeout=2.5):
    """Porta ADB anunciada via mDNS no IP conhecido
    (v7.10.5) ou None — sem anuncio, nao invento
    IP/porta nem tento aparelho de outro IP."""
    ip_conhecido = str(ip_conhecido or "").strip()
    coleta = _coletar_mdns_adb(
        ip_conhecido, transporte_mdns, timeout)
    candidatos = _ordenar_candidatos(
        coleta["conexao"], ip_conhecido,
        coleta["ips_remote"])
    return candidatos[0] if candidatos else None


def descobrir_ip_tv_mdns(transporte_mdns=None,
                         timeout=2.5):
    """IP da Android TV pelo _androidtvremote2
    (so o IP, a porta dele nao e ADB). Ambiguo
    (mais de um) = '' — nao chuto aparelho."""
    coleta = _coletar_mdns_adb(
        "", transporte_mdns, timeout)
    ips = sorted(ip for ip in coleta["ips_remote"]
                 if _ip_autorizado_valido(ip))
    return ips[0] if len(ips) == 1 else ""


def endpoint_adb_via_adb_mdns(runner, ip_conhecido):
    """`adb mdns services` (legitimo, do proprio
    adb): endpoint de CONEXAO anunciado no IP
    autorizado, ou None. Pareamento anunciado
    volta em 'pareamento' pra guiar, nao conecta
    nele como se fosse conexao."""
    ip_conhecido = str(ip_conhecido or "").strip()
    if not _ip_autorizado_valido(ip_conhecido):
        return None
    _rc, saida = _rodar_adb(
        runner, ["adb", "mdns", "services"])
    conexao, pareamento = [], []
    for linha in (saida or "").splitlines():
        m = re.search(
            r"(_adb(?:-tls-connect|-tls-pairing)?"
            r"\._tcp)\s+"
            r"(\d+\.\d+\.\d+\.\d+):(\d+)", linha)
        if not m:
            continue
        servico, ip, porta = (m.group(1),
                              m.group(2),
                              int(m.group(3)))
        if ip != ip_conhecido \
                or not 1 <= porta <= 65535:
            continue
        item = {"ip": ip, "porta": porta,
                "fonte": "adb_mdns",
                "servico": servico}
        if "pairing" in servico:
            pareamento.append(item)
        else:
            conexao.append(item)
    if conexao:
        return conexao[0]
    if pareamento:
        item = dict(pareamento[0])
        item["precisa_parear"] = True
        return item
    return None


# Handshake ADB (protocolo publico do adb): CNXN
# com host:: ; TV pareada responde CNXN, nao
# pareada responde AUTH (precisa parear/aceitar
# na tela). So depois do TCP connect abrir.
_ADB_CNXN = 0x4E584E43
_ADB_AUTH = 0x48545541


def _sondar_porta_adb(ip, porta, timeout=0.35,
                      fabrica_socket=None):
    """'adb' | 'precisa_parear' | '' numa porta do
    IP autorizado: TCP connect curto + handshake
    ADB. Porta aberta que nao fala ADB = ''."""
    fabrica = fabrica_socket or socket.socket
    soquete = None
    try:
        soquete = fabrica(socket.AF_INET,
                          socket.SOCK_STREAM)
        soquete.settimeout(timeout)
        soquete.connect((ip, int(porta)))
        carga = b"host::\x00"
        cabecalho = struct.pack(
            "<IIIIII", _ADB_CNXN, 0x01000000,
            256 * 1024, len(carga),
            sum(carga) & 0xFFFFFFFF,
            _ADB_CNXN ^ 0xFFFFFFFF)
        soquete.sendall(cabecalho + carga)
        resposta = b""
        while len(resposta) < 24:
            pedaco = soquete.recv(24 - len(resposta))
            if not pedaco:
                break
            resposta += pedaco
        if len(resposta) < 24:
            return ""
        comando = struct.unpack(
            "<I", resposta[:4])[0]
        if comando == _ADB_CNXN:
            return "adb"
        if comando == _ADB_AUTH:
            return "precisa_parear"
        return ""
    except Exception:
        return ""
    finally:
        if soquete is not None:
            try:
                soquete.close()
            except Exception:
                pass


def procurar_porta_adb(ip_autorizado, portas=None,
                       sondar=None, concorrencia=32,
                       timeout=0.35, prazo_s=60,
                       relogio=None):
    """Procura a porta ADB SOMENTE no IP autorizado
    do dono (v7.10.5): faixa efemera da depuracao
    sem fio, sondagem leve (connect curto +
    handshake), concorrencia limitada e prazo.
    Nunca outro IP, nunca rede alheia, nunca
    senha/codigo. Dict {ip, porta, fonte, estado,
    sondadas} ou None."""
    ip = str(ip_autorizado or "").strip()
    if not _ip_autorizado_valido(ip):
        return None
    sondar = sondar or _sondar_porta_adb
    relogio = relogio or time.monotonic
    if portas is None:
        inicio, fim = FAIXA_PORTAS_ADB_SEM_FIO
        portas = range(inicio, fim + 1)
    portas = [int(p) for p in portas
              if 1 <= int(p) <= 65535
              and int(p) not in
              PORTAS_ADB_APOSENTADAS]
    trabalhadores = max(1, min(int(concorrencia or 1),
                               32))
    limite = relogio() + max(1, prazo_s)
    sondadas = 0
    achado_parear = None
    passo = trabalhadores * 4
    for i in range(0, len(portas), passo):
        if relogio() > limite:
            break
        lote = portas[i:i + passo]
        with ThreadPoolExecutor(
                max_workers=trabalhadores) as pool:
            resultados = list(pool.map(
                lambda porta: (
                    porta,
                    sondar(ip, porta, timeout)),
                lote))
        sondadas += len(lote)
        for porta, estado_sonda in resultados:
            if estado_sonda == "adb":
                return {"ip": ip, "porta": porta,
                        "fonte": "sondagem_ip_"
                                 "autorizado",
                        "estado": "adb",
                        "sondadas": sondadas}
            if estado_sonda == "precisa_parear" \
                    and achado_parear is None:
                achado_parear = {
                    "ip": ip, "porta": porta,
                    "fonte": "sondagem_ip_autorizado",
                    "estado": "precisa_parear",
                    "sondadas": sondadas}
        if achado_parear is not None:
            # AUTH ja e a porta de conexao pedindo
            # pareamento/aceite: nao sigo sondando.
            return achado_parear
    return achado_parear


def _tentar_endpoint(runner, ip, porta, fonte,
                     pasta_dados):
    """adb connect + get-state num endpoint do IP
    autorizado. (ligacao, alvo, detalhe)."""
    alvo = "%s:%d" % (ip, int(porta))
    ligacao, saida = _conectar_antes(runner, alvo)
    if ligacao == "conectado":
        salvar_estado_tv(
            {"ip": ip, "porta_adb": int(porta),
             "pareado_adb": True}, pasta_dados)
        return "conectado", alvo, (
            "endpoint ADB %s (%s)" % (alvo, fonte))
    if ligacao == "nao_aceitou":
        salvar_estado_tv(
            {"ip": ip, "porta_adb": int(porta)},
            pasta_dados)
        return "precisa_parear", alvo, saida
    return "inalcancavel", alvo, saida


def _conectar_com_redescoberta(runner, estado,
                               pasta_dados=None,
                               transporte_mdns=None,
                               descobrir_fn=None,
                               ip_autorizado="",
                               sondar_fn=None):
    """Conecta a reserva ADB do quarto (v7.10.5),
    nesta ordem, SO no IP autorizado do dono
    (guardado/HA/mDNS androidtvremote2):
    1) 44245 conhecida (foto dele, depuracao
       ativa) — antes de qualquer sondagem; a
       velha 45241 aposentada, nao insisto nela;
    2) porta guardada (se nao for a aposentada);
    3) `adb mdns services`; 4) anuncio mDNS;
    5) sondagem leve das efemeras nesse IP.
    Achou: adb connect + guarda endpoint (45241
    vira a nova). Pareamento/codigo: para e guia,
    nunca digita codigo por ele.
    (ligacao, alvo, detalhe)."""
    ip = str(ip_autorizado or estado.get("ip")
             or "").strip()
    if not _ip_autorizado_valido(ip):
        # Sem IP guardado/HA: androidtvremote2 so
        # confirma o IP da Android TV dele.
        ip_mdns = descobrir_ip_tv_mdns(
            transporte_mdns=transporte_mdns)
        if _ip_autorizado_valido(ip_mdns):
            ip = ip_mdns
        elif not ip:
            ip = IP_TV_QUARTO_CONHECIDO
    if not _ip_autorizado_valido(ip):
        return "inalcancavel", ip or "?", (
            "sem IP autorizado da TV do quarto "
            "pra procurar a porta ADB")
    tentados = []
    detalhe_ultimo = ""

    def tentar(porta, fonte):
        nonlocal detalhe_ultimo
        porta = int(porta or 0)
        if not 1 <= porta <= 65535 \
                or porta in tentados \
                or porta in PORTAS_ADB_APOSENTADAS:
            return None
        tentados.append(porta)
        ligacao, alvo, detalhe = _tentar_endpoint(
            runner, ip, porta, fonte, pasta_dados)
        if ligacao == "conectado":
            return ligacao, alvo, detalhe
        if ligacao == "precisa_parear":
            return ligacao, alvo, detalhe
        detalhe_ultimo = detalhe or detalhe_ultimo
        return None

    # 1) Porta candidata conhecida da foto dele.
    resultado = tentar(
        PORTA_ADB_CONHECIDA_QUARTO,
        "porta conhecida da foto (depuracao "
        "Wi-Fi ativa)")
    if resultado:
        return resultado
    # 2) Porta guardada (aposentada fora).
    resultado = tentar(estado.get("porta_adb") or 0,
                       "porta guardada")
    if resultado:
        return resultado
    # 3) adb mdns services.
    try:
        via_adb = endpoint_adb_via_adb_mdns(runner, ip)
    except Exception:
        via_adb = None
    if via_adb and via_adb.get("precisa_parear"):
        salvar_estado_tv(
            {"ip": ip,
             "porta_pareamento": via_adb["porta"]},
            pasta_dados)
        return "precisa_parear", "%s:%d" % (
            ip, via_adb["porta"]), (
            "adb mdns services anunciou a tela de "
            "pareamento em %s:%d" % (ip,
                                     via_adb["porta"]))
    if via_adb:
        resultado = tentar(via_adb["porta"],
                           "adb mdns services")
        if resultado:
            return resultado
    # 4) Anuncio mDNS (descobrir_fn injetado vale).
    descobrir = descobrir_fn or (
        lambda ip_conhecido: descobrir_endpoint_adb(
            ip_conhecido,
            transporte_mdns=transporte_mdns))
    try:
        novo = descobrir(ip)
    except Exception:
        novo = None
    if novo and str(novo.get("ip") or ip) == ip:
        resultado = tentar(novo.get("porta") or 0,
                           "anuncio mDNS")
        if resultado:
            return resultado
    # 5) Sondagem leve so neste IP autorizado.
    try:
        achado = procurar_porta_adb(
            ip, sondar=sondar_fn)
    except Exception:
        achado = None
    if achado:
        if achado.get("estado") == "precisa_parear":
            salvar_estado_tv(
                {"ip": ip,
                 "porta_adb": achado["porta"]},
                pasta_dados)
            return "precisa_parear", "%s:%d" % (
                ip, achado["porta"]), (
                "porta ADB %s:%d respondeu pedindo "
                "pareamento/aceite na tela"
                % (ip, achado["porta"]))
        resultado = tentar(
            achado["porta"],
            "sondagem leve no IP autorizado")
        if resultado:
            return resultado
    return "inalcancavel", "%s:%d" % (
        ip, PORTA_ADB_CONHECIDA_QUARTO), (
        "44245 conhecida nao respondeu ADB em %s, "
        "adb mdns services/mDNS nao anunciaram "
        "porta nova e a sondagem leve das portas "
        "efemeras nesse IP nao achou ADB (TV "
        "desligada, fora do Wi-Fi ou Depuracao "
        "sem fio desligada). A velha 45241 ta "
        "aposentada, nao insisti nela" % ip)


FRASE_PAREAR_ADB = (
    "a TV tá pedindo pareamento na tela, Senhor: "
    "confere a Depuração sem fio ATIVADA nela e, "
    "se pedir, Opções do desenvolvedor > "
    "Depuração sem fio > Parear com o "
    "dispositivo — põe IP, porta de pareamento e "
    "o código de 6 dígitos no campo mascarado "
    "em Casa > TVs > Parear ADB (reserva), ou "
    "diz 'código da tv' + os 6 dígitos na "
    "Conversa do PC. Eu não digito código por "
    "você e nunca guardo/eco o código")


def _ler_tela_tv(runner, alvo):
    """True acordada, False dormindo, None sem
    leitura (dumpsys power)."""
    _c, saida = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "dumpsys", "power"])
    texto = saida or ""
    m = re.search(r"mWakefulness=(\w+)", texto)
    if m:
        return m.group(1).lower() in (
            "awake", "dreaming")
    m = re.search(r"Display Power: state=(ON|OFF)",
                  texto)
    if m:
        return m.group(1) == "ON"
    return None


def _ler_app_foco_tv(runner, alvo):
    """Pacote em foco: dumpsys window (mCurrentFocus/
    mFocusedApp) e, se nao der, dumpsys activity
    (topResumedActivity/mResumedActivity). '' sem
    leitura — nunca inventa foco."""
    _c, saida = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "dumpsys",
        "window", "windows"])
    m = re.search(r"mCurrentFocus=Window\{[^}]*\s"
                  r"([\w.]+)/", saida or "")
    if m:
        return m.group(1)
    m = re.search(r"mFocusedApp=.*?([\w.]+)/",
                  saida or "")
    if m:
        return m.group(1)
    _c, saida = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "dumpsys",
        "activity", "activities"])
    m = re.search(
        r"(?:topResumedActivity|mResumedActivity|"
        r"ResumedActivity)[^\n]*?\s([\w.]+)/",
        saida or "")
    return m.group(1) if m else ""


def _acordar_tv_adb(runner, alvo, dormir):
    """Acorda a Philips pela reserva ADB (v7.25.2):
    tela dormindo (dumpsys power) -> WAKEUP (224),
    confere; segue dormindo -> POWER (26) 1x, confere.
    Tela ja acordada nao recebe tecla nenhuma (POWER
    alterna e desligaria). Sem leitura: so WAKEUP
    (nunca desliga), sem POWER cego.
    (acordada True/False/None, mandou_tecla)."""
    tela = _ler_tela_tv(runner, alvo)
    if tela is True:
        return True, False
    _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "input",
        "keyevent", str(KEYEVENTS_TV["ligar_tela"])])
    dormir(1.2)
    tela = _ler_tela_tv(runner, alvo)
    if tela is True:
        return True, True
    if tela is False:
        _rodar_adb(runner, [
            "adb", "-s", alvo, "shell", "input",
            "keyevent", "26"])
        dormir(1.5)
        tela = _ler_tela_tv(runner, alvo)
    return tela, True


def ligar_tv_adb(runner=None, which=None,
                 pasta_dados=None, dormir=None,
                 transporte_mdns=None,
                 descobrir_fn=None,
                 ip_autorizado="",
                 sondar_fn=None):
    """RESERVA ADB pra LIGAR a TV do quarto
    (v7.25.2): sem token do assistente da casa, o
    'liga a tv do quarto' nao corta mais na recusa —
    redescobre a porta (mDNS/sondagem no IP
    autorizado), conecta pareado, acorda (WAKEUP/
    POWER se dormindo) e confere no dumpsys power.
    TV em standby profundo sem rede = inalcancavel
    confessado com onde travou. Dict {ok, texto,
    categoria, aceito} igual abrir_app_adb."""
    import time as _time
    dormir = dormir or _time.sleep
    estado = carregar_estado_tv(pasta_dados)
    nome_tv = estado["nome"]
    resultado = {"ok": False, "texto": "",
                 "categoria": "", "aceito": False}
    which = which or shutil.which
    if not which("adb"):
        resultado.update(
            categoria="sem_adb",
            texto="reserva ADB sem o adb no PC")
        return resultado
    runner = runner or _adb_runner_padrao
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            transporte_mdns=transporte_mdns,
            descobrir_fn=descobrir_fn,
            ip_autorizado=ip_autorizado,
            sondar_fn=sondar_fn)
    if ligacao == "precisa_parear":
        resultado.update(
            categoria="precisa_parear",
            texto="reserva ADB: " + FRASE_PAREAR_ADB)
        return resultado
    if ligacao != "conectado":
        resultado.update(
            categoria="inalcancavel",
            texto="reserva ADB não alcançou a %s "
                  "(%s)" % (nome_tv,
                            detalhe or alvo))
        return resultado
    tela_antes = _ler_tela_tv(runner, alvo)
    if tela_antes is True:
        resultado.update(
            ok=True, aceito=True, categoria="ok",
            texto="foi reserva ADB, não foi o "
                  "assistente da casa: a %s já "
                  "estava ligada (conferi no "
                  "dumpsys power)" % nome_tv)
        return resultado
    acordada, _mandou = _acordar_tv_adb(
        runner, alvo, dormir)
    resultado["aceito"] = True
    if acordada is True:
        foco = _ler_app_foco_tv(runner, alvo)
        resultado.update(
            ok=True, categoria="ok",
            texto="foi reserva ADB, não foi o "
                  "assistente da casa: acordei a "
                  "%s (WAKEUP/power) e conferi "
                  "acordada no dumpsys power%s"
                  % (nome_tv,
                     ("; em foco: %s" % foco)
                     if foco else ""))
        return resultado
    if acordada is None:
        resultado.update(
            categoria="mandou_sem_confirmar",
            texto="reserva ADB mandei acordar a "
                  "%s (WAKEUP) e ela aceitou, mas "
                  "não consegui ler o estado da "
                  "tela pra confirmar — se acendeu "
                  "aí, diz 'ligou'" % nome_tv)
        return resultado
    resultado.update(
        categoria="nao_acordou",
        texto="reserva ADB conectou na %s, mandei "
              "WAKEUP e POWER, mas ela seguiu "
              "dormindo no dumpsys power"
              % nome_tv)
    return resultado


def _erro_relatorio_tv(acao, categoria, alvo,
                       detalhe=""):
    causas = {
        "inalcancavel": (
            "TV fora da rede, IP/porta mudaram ou "
            "depuracao sem fio desligada"),
        "nao_aceitou": (
            "aviso de depuracao nao aceito na TV "
            "ou pareamento perdido"),
        "nao_confirmou": (
            "lancamento chegou mas o foco nao "
            "trocou pro app"),
        "sem_leitura": (
            "TV nao devolveu lista/foco legivel "
            "pra confirmar"),
        "comando_falhou": (
            "adb recusou o lancamento mesmo "
            "conectado"),
        "sem_pareamento": (
            "sem pareamento ADB guardado pra "
            "reserva"),
        "app_ausente": (
            "pacote do app nao esta na lista de "
            "instalados da TV"),
    }
    return {
        "area": "tv",
        "tentou": "abrir app na Philips pela "
                  "reserva ADB (acao %s, alvo %s)"
                  % (acao, alvo),
        "aconteceu": "categoria %s%s" % (
            categoria,
            ("; " + detalhe) if detalhe else ""),
        "causa_possivel": causas.get(
            categoria, "causa nao identificada"),
    }


def _parse_pm_list(saida):
    pacotes = set()
    for linha in (saida or "").splitlines():
        linha = linha.strip()
        if linha.startswith("package:"):
            nome = linha[8:].strip()
            # pm list packages -f traz caminho=package
            if "=" in nome:
                nome = nome.rsplit("=", 1)[-1]
            if nome:
                pacotes.add(nome)
    return pacotes


def pacotes_instalados_tv(runner, alvo):
    """Pacotes que a TV anuncia ter (pm list
    packages). set() se nao deu pra ler."""
    _c, saida = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "pm", "list",
        "packages"])
    return _parse_pm_list(saida)


def pacotes_instalados_tv_detalhe(runner, alvo):
    """{usuario, sistema, todos, ok}: pm list
    packages -3 (usuario) e -s (sistema)
    separados, pra inventario completo honesto.
    Sem -3/-s legivel, cai no pm list geral e
    confessa cobertura (ok=False no detalhe)."""
    _c, saida_u = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "pm", "list",
        "packages", "-3"])
    _c, saida_s = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "pm", "list",
        "packages", "-s"])
    usuario = _parse_pm_list(saida_u)
    sistema = _parse_pm_list(saida_s)
    if usuario or sistema:
        return {"usuario": usuario,
                "sistema": sistema - usuario,
                "todos": usuario | sistema,
                "ok": True}
    todos = pacotes_instalados_tv(runner, alvo)
    return {"usuario": set(), "sistema": set(),
            "todos": todos, "ok": False}


def escolher_pacote_app(app, instalados,
                        aprendido="",
                        pacote_inventario=""):
    """Package conferido na TV ou '': inventario
    real/aprendido instalado > candidato conhecido
    instalado > termo conhecido dentro do package
    real > nome contido (generico inventariado).
    Nunca fora da lista da TV: candidato que o
    inventario contradiz nao e chutado."""
    instalados = set(instalados or ())
    for preferido in (pacote_inventario, aprendido):
        if preferido and preferido in instalados:
            return preferido
    for candidato in CANDIDATOS_APPS_TV.get(app, ()):
        if candidato in instalados:
            return candidato
    try:
        import tv_apps as _ta
        termos = _ta.termos_pacote(app)
    except Exception:
        termos = ()
    if termos:
        achados = [p for p in instalados
                   if any(t in re.sub(
                       r"[^a-z0-9]+", "",
                       p.lower()) for t in termos)]
        if achados:
            return min(achados, key=len)
    chave = re.sub(r"[^a-z0-9]+", "",
                   _sem_acento(app).lower())
    if len(chave) >= 4:
        achados = [p for p in instalados
                   if chave in re.sub(
                       r"[^a-z0-9]+", "", p.lower())]
        if achados:
            return min(achados, key=len)
    return ""


def _resolver_activity_leanback(runner, alvo,
                                pacote):
    """Activity de TV do package (resolve-activity
    LEANBACK_LAUNCHER, depois LAUNCHER) ou ''.
    Sem activity fixa chutada: quem anuncia e a
    propria TV."""
    for categoria in (
            "android.intent.category.LEANBACK_LAUNCHER",
            "android.intent.category.LAUNCHER"):
        _c, saida = _rodar_adb(runner, [
            "adb", "-s", alvo, "shell", "cmd",
            "package", "resolve-activity", "--brief",
            "-a", "android.intent.action.MAIN",
            "-c", categoria, pacote])
        for linha in (saida or "").splitlines():
            linha = linha.strip()
            m = re.match(
                r"^([\w.]+)/([\w.$]+)$", linha)
            if m and m.group(1) == pacote:
                return linha
    return ""


def _lancar_app_adb(runner, alvo, pacote):
    """Lanca o package conferido: am start na
    activity leanback resolvida; sem ela, monkey
    LEANBACK_LAUNCHER e por fim LAUNCHER.
    (aceito, detalhe): aceito = comando sem erro
    da TV (evidencia de foco e outra etapa)."""
    componente = _resolver_activity_leanback(
        runner, alvo, pacote)
    tentativas = []
    if componente:
        tentativas.append([
            "adb", "-s", alvo, "shell", "am",
            "start", "-n", componente])
    tentativas.append([
        "adb", "-s", alvo, "shell", "monkey",
        "-p", pacote, "-c",
        "android.intent.category.LEANBACK_LAUNCHER",
        "1"])
    tentativas.append([
        "adb", "-s", alvo, "shell", "monkey",
        "-p", pacote, "-c",
        "android.intent.category.LAUNCHER", "1"])
    detalhe = ""
    for argv in tentativas:
        codigo, saida = _rodar_adb(runner, argv)
        texto = (saida or "").lower()
        detalhe = "rc=%s %s" % (
            codigo, " ".join(argv[5:8]))
        if codigo == 0 and \
                "no activities found" not in texto \
                and "monkey aborted" not in texto \
                and "error:" not in texto \
                and "exception" not in texto:
            return True, detalhe
    return False, detalhe


def inventario_apps_adb(runner=None, which=None,
                        pasta_dados=None,
                        transporte_mdns=None,
                        descobrir_fn=None,
                        ip_autorizado="",
                        sondar_fn=None):
    """Inventario da reserva ADB do quarto
    (v7.10.5): conecta no IP autorizado (44245
    conhecida primeiro; adb mdns/mDNS/sondagem
    so nesse IP) e lista pm list -3/-s — package
    real manda. Dict {ok, usuario, sistema,
    todos, alvo, detalhe, categoria}. Sem IP
    autorizado nenhum, nao invento aparelho."""
    estado = carregar_estado_tv(pasta_dados)
    resultado = {"ok": False, "usuario": set(),
                 "sistema": set(), "todos": set(),
                 "alvo": "", "detalhe": "",
                 "categoria": ""}
    which = which or shutil.which
    if not which("adb"):
        resultado.update(categoria="sem_adb",
                         detalhe="adb nao instalado "
                                 "no PC")
        return resultado
    runner = runner or _adb_runner_padrao
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            transporte_mdns=transporte_mdns,
            descobrir_fn=descobrir_fn,
            ip_autorizado=ip_autorizado,
            sondar_fn=sondar_fn)
    resultado["alvo"] = alvo
    if ligacao == "precisa_parear":
        resultado.update(categoria="precisa_parear",
                         detalhe=FRASE_PAREAR_ADB)
        return resultado
    if ligacao != "conectado":
        resultado.update(categoria="inalcancavel",
                         detalhe=detalhe)
        return resultado
    detalhe_pm = pacotes_instalados_tv_detalhe(
        runner, alvo)
    resultado.update(
        ok=bool(detalhe_pm["todos"]),
        usuario=detalhe_pm["usuario"],
        sistema=detalhe_pm["sistema"],
        todos=detalhe_pm["todos"],
        detalhe=detalhe,
        categoria="ok" if detalhe_pm["todos"]
        else "sem_leitura",
        detalhe_ok=detalhe_pm["ok"])
    return resultado


def abrir_app_adb(app, nome_app="", runner=None,
                  which=None, pasta_dados=None,
                  relatar_erro=None, dormir=None,
                  transporte_mdns=None,
                  descobrir_fn=None,
                  ip_autorizado="",
                  sondar_fn=None):
    """RESERVA ADB do quarto (v7.10.5): conecta
    no IP autorizado (44245 conhecida primeiro,
    descoberta so nesse IP), package do
    inventario real conferido (pm list -3/-s),
    lancamento leanback resolvido e foco
    conferido (dumpsys antes/depois). Comando
    aceito sem foco legivel = categoria
    'mandou_sem_confirmar' (nunca nega abertura;
    'abriu' do Senhor grava a rota). Dict {ok,
    texto, pacote, categoria, apps_novos,
    aceito}."""
    import time as _time
    dormir = dormir or _time.sleep
    estado = carregar_estado_tv(pasta_dados)
    nome_tv = estado["nome"]
    nome_app = nome_app or NOMES_APPS_TV.get(app, app)
    resultado = {"ok": False, "texto": "",
                 "pacote": "", "categoria": "",
                 "apps_novos": [], "aceito": False}

    def _falhar(categoria, frase, detalhe=""):
        resultado.update(categoria=categoria,
                         texto=frase)
        if relatar_erro is not None:
            try:
                relatar_erro(_erro_relatorio_tv(
                    "abrir_app_" + str(app), categoria,
                    "%s:%s" % (estado.get("ip"),
                               estado.get("porta_adb")),
                    detalhe))
            except Exception:
                pass
        return resultado

    # v7.10.5: IP autorizado conhecido (foto dele:
    # depuracao ativa + dispositivo pareado) basta
    # pra tentar conectar; pareamento pedido na
    # tela vira guia, nao chute.
    which = which or shutil.which
    if not which("adb"):
        return _falhar("sem_adb",
                       "reserva ADB sem o adb no PC")
    runner = runner or _adb_runner_padrao
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            transporte_mdns=transporte_mdns,
            descobrir_fn=descobrir_fn,
            ip_autorizado=ip_autorizado,
            sondar_fn=sondar_fn)
    if ligacao == "precisa_parear":
        return _falhar(
            "precisa_parear",
            "reserva ADB: " + FRASE_PAREAR_ADB)
    if ligacao != "conectado":
        return _falhar(
            "inalcancavel",
            "reserva ADB não alcançou a %s (%s)"
            % (nome_tv, detalhe or alvo),
            detalhe=detalhe)
    estado = carregar_estado_tv(pasta_dados)
    detalhe_pm = pacotes_instalados_tv_detalhe(
        runner, alvo)
    instalados = detalhe_pm["todos"]
    if not instalados:
        return _falhar(
            "sem_leitura",
            "reserva ADB conectou na %s, mas ela "
            "não listou os apps — não chuto package"
            % nome_tv)
    pacote_inventario = ""
    try:
        import tv_apps as _apps
        resultado["apps_novos"] = _apps.aprender(
            instalados, pasta=pasta_dados)["novos"]
        pacote_inventario = \
            _apps.pacote_do_inventario(
                app, pasta=pasta_dados) or \
            _apps.pacote_do_inventario(
                nome_app, pasta=pasta_dados)
    except Exception:
        resultado["apps_novos"] = []
    aprendido = str((estado.get("apps_pacotes")
                     or {}).get(app) or "")
    pacote = escolher_pacote_app(
        app, instalados, aprendido,
        pacote_inventario=pacote_inventario)
    if not pacote:
        parecidos_txt = ""
        try:
            import tv_apps as _apps
            parecidos = _apps.parecidos(
                nome_app, pasta=pasta_dados)
            if parecidos:
                parecidos_txt = (
                    " Parecidos nela: %s."
                    % ", ".join(n for n, _p
                                in parecidos))
        except Exception:
            pass
        return _falhar(
            "app_ausente",
            "reserva ADB: a %s não anuncia %s "
            "instalado — conferi a lista dela "
            "(%d packages).%s"
            % (nome_tv, nome_app, len(instalados),
               parecidos_txt),
            detalhe="pacotes=%d sem %s"
                    % (len(instalados), app))
    resultado["pacote"] = pacote
    # v7.25.2: acorda conferindo (WAKEUP, e POWER
    # so se seguir dormindo) antes de lancar o app.
    _acordar_tv_adb(runner, alvo, dormir)
    # Foco ja no app (ou variante conhecida dele).
    variantes = {pacote} | {
        c for c in CANDIDATOS_APPS_TV.get(app, ())
        if c in instalados}
    foco_antes = _ler_app_foco_tv(runner, alvo)
    if foco_antes in variantes:
        resultado.update(
            ok=True, aceito=True, categoria="ok",
            texto="foi reserva ADB, não foi o "
                  "assistente da casa: %s já estava "
                  "em foco na %s (package %s, "
                  "conferi no dumpsys)"
                  % (nome_app, nome_tv, foco_antes))
        return resultado
    aceito, detalhe_lanc = _lancar_app_adb(
        runner, alvo, pacote)
    if not aceito:
        return _falhar(
            "comando_falhou",
            "reserva ADB: a %s tem %s (%s), mas "
            "recusou abrir agora"
            % (nome_tv, nome_app, pacote),
            detalhe="lancamento %s pacote=%s"
                    % (detalhe_lanc, pacote))
    resultado["aceito"] = True
    foco = ""
    for tentativa in range(6):
        if tentativa:
            dormir(0.7)
        foco = _ler_app_foco_tv(runner, alvo)
        if foco in variantes:
            break
    if foco in variantes:
        if aprendido != pacote:
            pacotes = dict(estado.get("apps_pacotes")
                           or {})
            pacotes[app] = pacote
            salvar_estado_tv(
                {"apps_pacotes": pacotes},
                pasta_dados)
        resultado.update(
            ok=True, categoria="ok",
            texto="foi reserva ADB, não foi o "
                  "assistente da casa: abri %s na "
                  "%s (package %s em foco, conferi "
                  "no dumpsys)"
                  % (nome_app, nome_tv, foco))
        return resultado
    # Mandou e a TV aceitou, mas o foco nao
    # confirmou: confessa incerteza, nunca nega
    # abertura que o Senhor pode estar vendo.
    resultado.update(
        categoria="mandou_sem_confirmar",
        texto="reserva ADB mandei abrir %s na %s "
              "(package %s) e ela aceitou, mas não "
              "consegui confirmar o foco na tela "
              "— se abriu aí, diz 'abriu'"
              % (nome_app, nome_tv, pacote))
    return resultado


def abrir_url_adb(url, runner=None, which=None,
                  pasta_dados=None, dormir=None,
                  ip_autorizado=""):
    """v7.15.2 reserva: abre URL local (painel da
    casa, sem token) no navegador da Philips via
    ADB, foco conferido. Dict {ok,texto,categoria,
    aceito}. URL so http de rede privada."""
    import time as _time
    dormir = dormir or _time.sleep
    resultado = {"ok": False, "texto": "",
                 "categoria": "", "aceito": False}
    if not str(url).startswith("http://192.168."):
        resultado.update(
            categoria="url_recusada",
            texto="reserva ADB só abre endereço "
                  "local da casa, Senhor")
        return resultado
    which = which or shutil.which
    if not which("adb"):
        resultado.update(categoria="sem_adb",
                         texto="reserva ADB sem o "
                               "adb no PC")
        return resultado
    runner = runner or _adb_runner_padrao
    estado = carregar_estado_tv(pasta_dados)
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            ip_autorizado=ip_autorizado)
    if ligacao != "conectado":
        resultado.update(
            categoria=ligacao or "inalcancavel",
            texto="reserva ADB não alcançou a TV "
                  "do quarto (%s)"
                  % (detalhe or ligacao))
        return resultado
    foco_antes = _ler_app_foco_tv(runner, alvo)
    codigo, saida = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "am", "start",
        "-a", "android.intent.action.VIEW",
        "-d", url])
    texto_saida = (saida or "").lower()
    if codigo != 0 or "error" in texto_saida or \
            "exception" in texto_saida:
        resultado.update(
            categoria="comando_falhou",
            texto="reserva ADB: a TV recusou abrir "
                  "o painel no navegador")
        return resultado
    resultado["aceito"] = True
    foco = ""
    for tentativa in range(6):
        if tentativa:
            dormir(0.7)
        foco = _ler_app_foco_tv(runner, alvo)
        if foco and foco != foco_antes:
            break
    if foco and foco != foco_antes:
        resultado.update(
            ok=True, categoria="ok",
            texto="foi reserva ADB, não foi a casa: "
                  "abri o painel Casa do Duda no "
                  "navegador da TV do quarto "
                  "(%s em foco, conferi)" % foco)
    else:
        resultado.update(
            categoria="mandou_sem_confirmar",
            texto="reserva ADB mandei abrir o "
                  "painel na TV do quarto e ela "
                  "aceitou, mas não confirmei o "
                  "foco — se abriu aí, diz 'abriu'")
    return resultado


def voltar_home_adb(runner=None, which=None,
                    pasta_dados=None,
                    ip_autorizado=""):
    """v7.15.2: tira da tela voltando pra Home
    pela reserva ADB. Dict {ok,texto,categoria}."""
    resultado = {"ok": False, "texto": "",
                 "categoria": ""}
    which = which or shutil.which
    if not which("adb"):
        resultado.update(categoria="sem_adb",
                         texto="reserva ADB sem o "
                               "adb no PC")
        return resultado
    runner = runner or _adb_runner_padrao
    estado = carregar_estado_tv(pasta_dados)
    ligacao, alvo, detalhe = \
        _conectar_com_redescoberta(
            runner, estado, pasta_dados,
            ip_autorizado=ip_autorizado)
    if ligacao != "conectado":
        resultado.update(
            categoria=ligacao or "inalcancavel",
            texto="reserva ADB não alcançou a TV "
                  "do quarto (%s)"
                  % (detalhe or ligacao))
        return resultado
    codigo, _saida = _rodar_adb(runner, [
        "adb", "-s", alvo, "shell", "input",
        "keyevent", "3"])
    if codigo == 0:
        resultado.update(
            ok=True, categoria="ok",
            texto="tirei pela reserva ADB, Senhor: "
                  "voltei a TV do quarto pra tela "
                  "inicial")
    else:
        resultado.update(
            categoria="comando_falhou",
            texto="reserva ADB não conseguiu voltar "
                  "a TV do quarto pra tela inicial")
    return resultado


def controlar_tv(acao, confirmado=False, runner=None,
                 which=None, pasta_dados=None,
                 relatar_erro=None):
    """Controle da TV (ligar/volume) segue pelo
    assistente da casa (casa_ha.controlar_tv_ha);
    ADB so abre app de reserva no quarto."""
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
