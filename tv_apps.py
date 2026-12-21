# tv_apps.py — Ultron v7.15.17 (base v7.15.13)
# v7.15.5: Instagram na TV do quarto (Senhor viu
# o app na Philips): candidato com.instagram.*
# so vale se inventario real ADB/HA mostrar;
# abertura confirma pacote em foco (dumpsys).
# v7.10.9: APPS_FOTO_SALA (8 do Roku).
# v7.10.6 (inventario real da Philips dele):
# Paramount+ = com.cbs.ca e YouTube Music =
# com.google.android.youtube.tvmusic (eram dados
# como faltando); Live TV e Wi-Fi Display Sink
# procurados tambem nos apps de SISTEMA (pm -s),
# com termos do namespace Philips/MediaTek.
# Objetivo: achar os 11 da foto pelo package real.
# v7.10.5: inventario real (pm list -3/-s via
# 44245/descoberta no IP autorizado) manda nos
# 11 da foto; candidato sem inventario nao abre
# mais pelo HA (package errado Netflix/Prime).
# v7.10.4 (bugs reais do Senhor): "lista completa
# de tudo que ta instalado na tv" virava "instalar
# completo" do PC — o reconhecedor da lista da TV
# agora cobre parafrases/typos/negacao e roda com
# prioridade absoluta no comandos.py. Inventario
# completo da TV do quarto = uniao do que o
# assistente da casa anuncia (media_player+remote:
# source_list/app_list/activity_list/app_id/
# media_title) com a reserva ADB pareada
# (pm list packages: apps do usuario e, pra
# "tudo/completa", tambem os de sistema separados
# e contados com honestidade de cobertura).
# Foto real da TV dele: Crunchyroll, Netflix,
# YouTube, Prime Video, YouTube Music,
# MultiMediaPlayer, Live TV, Wi-Fi Display Sink,
# Mercado Play, Pluto TV e Paramount+ — todos com
# alias pt-BR/typos pra abrir pelo nome falado.
# Package candidato conhecido e SO candidato: o
# inventario real (HA/ADB) manda; se o package
# real diferir, vale o do inventario e a rota
# aprendida guarda ele. Package desconhecido
# mostra o package mesmo, sem inventar nome.
# Inventario aprendido fica em tv_apps.json LOCAL
# fora do zip (sobrevive ao update).
# v7.7.4: inventario de apps vem do source list
# do assistente da casa por destino (quarto/sala).
# Controle Bluetooth com microfone: desenho
# HONESTO — o mic do controle fala com a TV, nao
# direto com o PC; sem escuta continua, sem audio
# pra nuvem (satelite ESP32-S3 do roadmap).
import difflib
import os
import re
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "tv_apps.json"

# Nome amigavel + aliases falados (pt-BR/typos) +
# packages CANDIDATOS conhecidos por app. Candidato
# nao e chute: so vale se o inventario real da TV
# (HA anunciado ou pm list do ADB) mostrar ele —
# package real diferente manda e fica aprendido.
APPS_CONHECIDOS = {
    "youtube": {
        "nome": "YouTube",
        "aliases": ("youtube", "you tube", "yutube",
                    "youtub", "iutube"),
        "pacotes": ("com.google.android.youtube.tv",
                    "com.google.android.apps.youtube.tv",
                    "com.google.android.youtube"),
        "termos": ("youtube",)},
    "youtubemusic": {
        "nome": "YouTube Music",
        "aliases": ("youtube music", "you tube music",
                    "musica do youtube",
                    "youtube musica", "yutube music"),
        "pacotes": ("com.google.android.youtube.tvmusic",
                    "com.google.android.apps.youtube.music"),
        "termos": ("youtubetvmusic", "tvmusic",
                   "youtubemusic")},
    "netflix": {
        "nome": "Netflix",
        "aliases": ("netflix", "netiflix", "netflx",
                    "netflixs"),
        "pacotes": ("com.netflix.ninja",
                    "com.netflix.mediaclient"),
        "termos": ("netflix",)},
    "primevideo": {
        "nome": "Prime Video",
        "aliases": ("prime video", "amazon prime video",
                    "amazon prime", "primevideo",
                    "prime", "praime video"),
        "pacotes": ("com.amazon.amazonvideo.livingroom",
                    "com.amazon.amazonvideo.livingroom.nvidia",
                    "com.amazon.avod.thirdpartyclient"),
        "termos": ("amazonvideo", "primevideo",
                   "avodthirdparty")},
    "crunchyroll": {
        "nome": "Crunchyroll",
        "aliases": ("crunchyroll", "crunchy roll",
                    "crunchroll", "cranchiroll",
                    "crunchy", "crunch roll"),
        "pacotes": ("com.crunchyroll.crunchyroid",
                    "com.ellation.crunchyroll"),
        "termos": ("crunchyroll", "crunchyroid")},
    "multimediaplayer": {
        "nome": "MultiMediaPlayer",
        "aliases": ("multimediaplayer",
                    "multi media player",
                    "multimedia player",
                    "midia player", "media player",
                    "player de midia"),
        "pacotes": ("com.mediatek.wwtv.mediaplayer",),
        "termos": ("multimediaplayer", "mediaplayer")},
    "livetv": {
        "nome": "Live TV",
        "aliases": ("live tv", "tv ao vivo",
                    "canais ao vivo", "laive tv"),
        # Live TV costuma ser app de SISTEMA na
        # Philips: vale o pm list -s tambem.
        "pacotes": ("org.droidtv.channels",
                    "org.droidtv.livetv",
                    "com.google.android.tv"),
        "termos": ("droidtvchannels", "livetv",
                   "livechannels", "tvchannels",
                   "droidtvlive")},
    "wifidisplaysink": {
        "nome": "Wi-Fi Display Sink",
        "aliases": ("wi fi display sink",
                    "wifi display sink",
                    "wi fi display", "wifi display",
                    "espelhar tela", "espelhamento",
                    "espelhamento de tela",
                    "espelhar a tela",
                    "espelhamento tela",
                    "screen mirroring", "miracast"),
        # Wi-Fi Display Sink tambem e de SISTEMA:
        # candidato so vale se o inventario (-s)
        # mostrar; termo acha o package real.
        "pacotes": ("org.droidtv.wifidisplay",
                    "com.mediatek.wwtv.wifidisplay"),
        "termos": ("wifidisplaysink", "wifidisplay",
                   "displaysink", "miracast",
                   "wifisink")},
    "mercadoplay": {
        "nome": "Mercado Play",
        "aliases": ("mercado play", "mercadoplay",
                    "mercado livre play"),
        "pacotes": ("com.mercadolibre",),
        "termos": ("mercadoplay", "mercadolibre")},
    "pluto": {
        "nome": "Pluto TV",
        "aliases": ("pluto tv", "pluto"),
        "pacotes": ("tv.pluto.android",),
        "termos": ("pluto",)},
    "paramountplus": {
        "nome": "Paramount+",
        "aliases": ("paramount plus", "paramount mais",
                    "paramount+", "paramountplus",
                    "paramount"),
        "pacotes": ("com.cbs.ca", "com.cbs.ott",
                    "com.cbs.app"),
        "termos": ("paramount", "cbsott", "cbsca",
                   "cbsapp")},
    # v7.10.8: apps da foto do Roku da sala
    # (pagina 1 de 8 do Senhor): nome/alias pt-BR
    # e typos pra casar com a source_list real
    # anunciada no HA, sem chutar source.
    "guiaaovivo": {
        "nome": "Guia de TV ao vivo",
        "aliases": ("guia de tv ao vivo",
                    "guia tv ao vivo",
                    "guia de tv", "guia ao vivo",
                    "roku live tv guide",
                    "live tv guide",
                    "guia de canais",
                    "canais do roku"),
        "pacotes": (),
        "termos": ("guiaaovivo", "livetvguide")},
    "adrenalinapura": {
        "nome": "Adrenalina Pura+",
        "aliases": ("adrenalina pura+",
                    "adrenalina pura",
                    "adrenalina pura mais",
                    "adrenalinapura",
                    "adrenalina"),
        "pacotes": (),
        "termos": ("adrenalinapura",)},
    "instagram": {
        "nome": "Instagram",
        "aliases": ("instagram", "insta", "instagran",
                    "instagram tv"),
        "pacotes": ("com.instagram.android",
                    "com.instagram.android.tv",
                    "com.instagram.lite"),
        "termos": ("instagram",)},
    "spotify": {
        "nome": "Spotify",
        "aliases": ("spotify", "spotfy", "spotifi",
                    "spotifai"),
        "pacotes": ("com.spotify.tv.android",
                    "com.spotify.music"),
        "termos": ("spotify",)},
    "musica": {
        "nome": "Música",
        "aliases": ("musica", "musicas"),
        "pacotes": ("com.spotify.tv.android",
                    "com.spotify.music"),
        "termos": ("spotify",)},
    "globoplay": {
        "nome": "Globoplay",
        "aliases": ("globoplay", "globo play",
                    "globoplei"),
        "pacotes": ("com.globo.globoplay",),
        "termos": ("globoplay",)},
    "disneyplus": {
        "nome": "Disney+",
        "aliases": ("disney plus", "disney mais",
                    "disneyplus", "disney"),
        "pacotes": ("com.disney.disneyplus",),
        "termos": ("disneyplus",)},
    "max": {
        "nome": "Max",
        "aliases": ("hbo max", "max"),
        "pacotes": ("com.wbd.stream", "com.hbo.hbonow"),
        "termos": ("wbdstream", "hbonow")},
}

# Os 11 da foto real da TV do quarto (v7.10.4).
APPS_FOTO_QUARTO = (
    "crunchyroll", "netflix", "youtube", "primevideo",
    "youtubemusic", "multimediaplayer", "livetv",
    "wifidisplaysink", "mercadoplay", "pluto",
    "paramountplus")

# Os 8 da foto do Roku da sala (pagina 1 de 8,
# v7.10.8; nomes canonicos em casa_roku).
APPS_FOTO_SALA = (
    "guiaaovivo", "netflix", "primevideo",
    "paramountplus", "adrenalinapura",
    "crunchyroll", "wifidisplaysink", "youtube")

NOMES_CONHECIDOS = {}
for _chave, _info in APPS_CONHECIDOS.items():
    for _pacote in _info["pacotes"]:
        NOMES_CONHECIDOS.setdefault(_pacote,
                                    _info["nome"])


from texto_comum import sem_acento as _sem_acento


def _norm(texto):
    t = _sem_acento(texto).lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def _norm_frase(texto):
    t = _sem_acento(str(texto or "")).lower()
    t = re.sub(r"[^a-z0-9+ ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def chave_do_nome(nome):
    """Nome falado/anunciado -> chave conhecida
    ('prime', 'paramount mais', 'tv ao vivo',
    'espelhar tela'...) ou ''. Alias mais longo
    primeiro: 'youtube music' nunca vira youtube,
    'musica do youtube' nunca vira musica."""
    frase = _norm_frase(nome)
    if not frase:
        return ""
    if frase in APPS_CONHECIDOS:
        return frase
    pares = []
    for chave, info in APPS_CONHECIDOS.items():
        for alias in info["aliases"]:
            pares.append((len(alias), alias, chave))
    for _tam, alias, chave in sorted(pares,
                                     reverse=True):
        if frase == alias:
            return chave
    compacto = _norm(nome)
    for chave, info in APPS_CONHECIDOS.items():
        if compacto == _norm(info["nome"]):
            return chave
    return ""


def nome_da_chave(chave):
    info = APPS_CONHECIDOS.get(chave or "")
    return info["nome"] if info else ""


def candidatos_pacote(chave):
    info = APPS_CONHECIDOS.get(chave or "")
    return tuple(info["pacotes"]) if info else ()


def termos_pacote(chave):
    info = APPS_CONHECIDOS.get(chave or "")
    return tuple(info["termos"]) if info else ()


def caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def carregar(pasta=None):
    import persistencia as _per
    dados = _per.ler_json(caminho(pasta),
                          {"apps": {}, "apelidos": {}})
    if not isinstance(dados, dict):
        return {"apps": {}, "apelidos": {}}
    dados.setdefault("apps", {})
    dados.setdefault("apelidos", {})
    if not isinstance(dados["apps"], dict):
        dados["apps"] = {}
    if not isinstance(dados["apelidos"], dict):
        dados["apelidos"] = {}
    return dados


def salvar(dados, pasta=None):
    import persistencia as _per
    return _per.gravar_json(caminho(pasta), dados)


def nome_amigavel(pacote, rotulo=""):
    """Nome pra mostrar: rotulo anunciado pela
    fonte > mapa de packages conhecidos > o
    package mesmo (nunca inventa nome)."""
    pacote = str(pacote or "").strip()
    # Package real conhecido manda: rotulo velho
    # (YouTube Music gravado como YouTube, Paramount+
    # como com.cbs.ca cru) nao esconde o nome certo.
    if pacote in NOMES_CONHECIDOS:
        return NOMES_CONHECIDOS[pacote]
    rotulo = str(rotulo or "").strip()
    if rotulo:
        return rotulo
    # Package real diferente do candidato, mas com
    # termo conhecido dentro (com.philips.
    # multimediaplayer): nome do app conhecido.
    compacto = _norm(pacote)
    pares = []
    for chave, info in APPS_CONHECIDOS.items():
        for termo in info["termos"]:
            pares.append((len(termo), termo,
                          info["nome"]))
    for _tam, termo, nome in sorted(pares,
                                    reverse=True):
        if termo and termo in compacto:
            return nome
    return pacote


def aprender(pacotes, pasta=None, agora=None):
    """Atualiza inventario da lista real da TV.
    {novos, removidos, total}. Primeira vez aprende
    sem spam; novo depois anuncia 1x (quem chama);
    removido marca indisponivel sem apagar."""
    agora = agora if agora is not None else time.time()
    dados = carregar(pasta)
    apps = dados["apps"]
    primeira = not apps
    vistos = set(pacotes or ())
    novos, removidos = [], []
    for pacote in sorted(vistos):
        registro = apps.get(pacote)
        if registro is None:
            apps[pacote] = {
                "nome": nome_amigavel(pacote),
                "pacote": pacote,
                "desde": agora, "indisponivel": False,
                "visto_em": agora}
            if not primeira:
                novos.append(pacote)
        else:
            registro["indisponivel"] = False
            registro["visto_em"] = agora
            registro.setdefault("pacote", pacote)
    for pacote, registro in apps.items():
        if pacote not in vistos and \
                not registro.get("indisponivel") and \
                not str(pacote).startswith("ha:"):
            registro["indisponivel"] = True
            removidos.append(pacote)
    salvar(dados, pasta)
    return {"novos": novos, "removidos": removidos,
            "total": len(vistos), "primeira": primeira}


def aprender_inventario(registros, pasta=None,
                        destino="quarto", fontes=(),
                        cobertura="", agora=None):
    """Guarda o inventario aprendido (HA+ADB) local
    fora do zip pra abrir por nome depois.
    registros: [{nome, pacote, sistema, fonte}].
    Fonte parcial nunca marca o resto indisponivel
    (HA sem ADB nao apaga o que o ADB ja viu)."""
    agora = agora if agora is not None else time.time()
    dados = carregar(pasta)
    apps = dados["apps"]
    total = 0
    for reg in registros or []:
        if not isinstance(reg, dict):
            continue
        pacote = str(reg.get("pacote") or "").strip()
        nome = str(reg.get("nome") or "").strip()
        if not pacote and not nome:
            continue
        chave_reg = pacote or ("ha:" + _norm(nome))
        atual = apps.get(chave_reg) or {}
        atual.update({
            "nome": nome_amigavel(pacote, nome),
            "pacote": pacote,
            "sistema": bool(reg.get("sistema")),
            "fonte": str(reg.get("fonte") or ""),
            "destino": destino,
            "indisponivel": False,
            "visto_em": agora})
        atual.setdefault("desde", agora)
        apps[chave_reg] = atual
        total += 1
    dados["inventario"] = {
        "destino": destino,
        "fontes": [str(f) for f in (fontes or ())],
        "cobertura": str(cobertura or "")[:300],
        "total": total,
        "atualizado_em": agora}
    salvar(dados, pasta)
    return {"total": total,
            "inventario": dados["inventario"]}


def registro_do_inventario(nome_ou_chave, pasta=None):
    """Registro aprendido pelo nome falado/chave/
    apelido. None sem registro (nunca inventa
    package)."""
    dados = carregar(pasta)
    apps = dados["apps"]
    apelido = dados["apelidos"].get(
        _norm(nome_ou_chave))
    if apelido and apelido in apps:
        return dict(apps[apelido])
    chave = chave_do_nome(nome_ou_chave) or \
        _norm(nome_ou_chave)
    for pacote, registro in apps.items():
        if registro.get("indisponivel"):
            continue
        nome_reg = registro.get("nome") or ""
        if chave and chave_do_nome(nome_reg) == chave:
            return dict(registro)
        if nome_reg and _norm(nome_reg) == \
                _norm(nome_ou_chave):
            return dict(registro)
    for pacote in candidatos_pacote(chave):
        registro = apps.get(pacote)
        if registro and not registro.get(
                "indisponivel"):
            return dict(registro)
    termos = termos_pacote(chave)
    if termos:
        achados = [r for p, r in apps.items()
                   if not r.get("indisponivel")
                   and r.get("pacote")
                   and any(t in _norm(p)
                           for t in termos)]
        if achados:
            return dict(min(
                achados,
                key=lambda r: len(r.get("pacote")
                                  or "")))
    return None


def pacote_do_inventario(nome_ou_chave, pasta=None):
    registro = registro_do_inventario(nome_ou_chave,
                                      pasta)
    if registro:
        return str(registro.get("pacote") or "")
    return ""


def ensinar_apelido(apelido, pacote, pasta=None):
    dados = carregar(pasta)
    if pacote not in dados["apps"]:
        return False, ("Esse app não tá no inventário "
                       "da TV ainda, Senhor.")
    dados["apelidos"][_norm(apelido)] = pacote
    salvar(dados, pasta)
    return True, ("Aprendi, Senhor: '%s' é %s na TV."
                  % (apelido,
                     dados["apps"][pacote]["nome"]))


def parecidos(nome, pasta=None, limite=3):
    """Apps aprendidos parecidos com o pedido (pra
    oferecer 3 opcoes quando o pedido nao existe)."""
    dados = carregar(pasta)
    alvo = _norm(nome)
    nomes = {}
    for pacote, registro in dados["apps"].items():
        if not registro.get("indisponivel"):
            nomes[registro.get("nome") or pacote] = pacote
    achados = difflib.get_close_matches(
        str(nome or ""), list(nomes), n=limite,
        cutoff=0.4)
    if not achados and alvo:
        achados = [n for n in nomes
                   if alvo[:4] in _norm(n)][:limite]
    return [(n, nomes[n]) for n in achados]


def dividir_em_blocos(texto, limite=3400):
    """Blocos que cabem no Telegram (limite 4096),
    cortando em linha, nunca no meio do nome."""
    texto = str(texto or "")
    if len(texto) <= limite:
        return [texto] if texto else []
    blocos, atual = [], ""
    for linha in texto.split("\n"):
        while len(linha) > limite:
            if atual:
                blocos.append(atual.rstrip("\n"))
                atual = ""
            blocos.append(linha[:limite])
            linha = linha[limite:]
        if len(atual) + len(linha) + 1 > limite \
                and atual:
            blocos.append(atual.rstrip("\n"))
            atual = ""
        atual += linha + "\n"
    if atual.strip():
        blocos.append(atual.rstrip("\n"))
    return blocos


def com_marcadores_parte(texto, limite=3400):
    """Texto longo ganha '--- parte i/n ---' entre
    blocos: quem envia (Telegram) corta em linha e
    nada se perde nem corta no meio."""
    blocos = dividir_em_blocos(texto, limite)
    if len(blocos) <= 1:
        return texto
    total = len(blocos)
    partes = []
    for i, bloco in enumerate(blocos, 1):
        if i > 1:
            partes.append("--- parte %d/%d ---"
                          % (i, total))
        partes.append(bloco)
    return "\n".join(partes)


def texto_apps(pasta=None):
    dados = carregar(pasta)
    apps = [(r.get("nome") or p, p, r)
            for p, r in dados["apps"].items()]
    if not apps:
        return ("Ainda não aprendi os apps da TV, "
                "Senhor — diz 'lista completa de tudo "
                "que tá instalado na tv' com ela "
                "ligada que eu leio o assistente da "
                "casa e a reserva ADB.")
    disponiveis = sorted(
        (n, p) for n, p, r in apps
        if not r.get("indisponivel"))
    indisponiveis = sum(
        1 for _n, _p, r in apps
        if r.get("indisponivel"))
    linhas = ["Apps que aprendi na TV, Senhor (%d):"
              % len(disponiveis)]
    for nome, pacote in disponiveis:
        linhas.append("- %s%s" % (
            nome,
            " (%s)" % pacote
            if pacote and pacote != nome
            and not str(pacote).startswith("ha:")
            else ""))
    linhas.append("Diz 'abre <app> na tv'.")
    if indisponiveis:
        linhas.append(
            "%d removido(s) guardado(s) sem "
            "desaprender." % indisponiveis)
    return com_marcadores_parte("\n".join(linhas))


# Lista de apps da TV (v7.10.4): destino TV dito +
# intencao de listar/instalados. Roda com prioridade
# absoluta no comandos.py, ANTES de instalar-completo
# do PC/cerebro: "lista completa de tudo que ta
# instalado na tv" e da TV, nunca do PC.
_DESTINO_LISTA_TV = (
    r"(?:tv|tivi|televisao|televisor|philips|quarto|"
    r"sala|roku|rocu)")


def reconhecer_apps_tv(texto):
    t = _norm_frase(texto)
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis) ", "", t)
    # "pede/manda/fala (pro ultron) a lista..." e o
    # pedido dele do mesmo jeito.
    t = re.sub(r"^(pede|pedir|manda|mandar|fala|"
               r"falar|diz|dizer) (pro |pra |para )?"
               r"(ultron )?", "", t)
    if not t:
        return None
    if re.search(r"\b(microfone|mic|botao de voz)\b.*"
                 r"\b(controle|tv)\b", t) or re.search(
            r"\bcontrole\b.*\b(microfone|mic|voz)\b",
            t):
        return {"tipo": "controle_mic"}
    if not re.search(r"\b" + _DESTINO_LISTA_TV
                     + r"\b", t):
        return None
    intencao = bool(
        re.search(r"\b(apps?|aplicativos?|programas?|"
                  r"instalad\w*)\b", t)
        or re.search(
            r"\b(lista|listar|liste|mostra|mostrar|"
            r"mostre|quais)\b.*\b"
            + _DESTINO_LISTA_TV + r"\b", t)
        or re.search(
            r"\b" + _DESTINO_LISTA_TV
            + r"\b.*\b(lista|listar|apps?|"
              r"aplicativos?|instalad\w*)\b", t))
    if not intencao:
        return None
    # Abrir app nao e listar ("abre o prime na tv"
    # segue no tv.py), salvo se pediu a lista junto.
    if re.search(r"\b(abre|abrir|abra|coloca|poe|"
                 r"bota|liga|inicia)\b", t) \
            and not re.search(
                r"\b(lista|listar|quais|instalad\w*)\b",
                t):
        return None
    negado = bool(re.search(
        r"\b(nao|nunca|nem)\s+(lista|listar|liste|"
        r"mostra|mostrar|mostre)\b", t)
        or re.search(
            r"\bnao\s+(quero|precisa)\b.*\b(lista|"
            r"apps?|aplicativos?)\b", t))
    completo = bool(re.search(
        r"\b(completa|completo|tudo|todos|todas|"
        r"sistema)\b", t))
    alvo = ("sala" if re.search(
                r"\b(sala|roku|rocu)\b", t)
            else "quarto" if re.search(
                r"\b(quarto|philips)\b", t)
            else "")
    return {"tipo": "apps_tv", "alvo": alvo,
            "completo": completo, "negado": negado}


def texto_controle_mic():
    """Limite honesto, sem fingir escuta."""
    return ("Honesto, Senhor: o microfone do "
            "controle fala com a TV, não direto "
            "comigo no PC — eu não escuto ele por "
            "mágica. Se a TV/assistente da casa um "
            "dia me entregar o comando já "
            "reconhecido, eu executo como comando "
            "seu, com as mesmas regras. Até lá, "
            "minha orelha de verdade é o microfone "
            "do PC (e o satélite do roadmap). "
            "Parear o controle com o PC só se o "
            "senhor pedir — pode desemparelhar da "
            "TV.")


def receber_comando_controle(texto, origem="controle"):
    """Comando ja reconhecido vindo da TV/HA (se um
    dia existir): entra como comando dele, mesmas
    regras. Devolve pedido reconhecido ou None —
    quem chama executa pelo roteador de sempre."""
    texto = str(texto or "").strip()
    if not texto:
        return None
    try:
        import casa_ha as _casa
        pedido = _casa.reconhecer_casa(texto)
        if pedido:
            pedido["origem"] = origem
            return pedido
    except Exception:
        pass
    try:
        import tv as _tv
        pedido_app = _tv.reconhecer_abrir_app_tv(texto)
        if pedido_app:
            return {"tipo": "abrir_app_tv",
                    "app": pedido_app["app"],
                    "nome": pedido_app["nome"],
                    "origem": origem}
    except Exception:
        pass
    return None
