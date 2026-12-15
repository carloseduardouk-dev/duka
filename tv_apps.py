# tv_apps.py — Ultron v7.7.4 (base v7.6.8)
# v7.7.4: inventario de apps vem do source list
# do assistente da casa por destino (quarto/sala),
# nao mais de pacote direto na TV. Registro antigo
# guardado nao e apagado, so nao manda mais.
# Ordem do Senhor: "Apps TV, controle Bluetooth
# microfone." Inventario persistente dos apps da
# Philips (pacote conferido via ADB, nome amigavel
# conhecido, apelido dele), nunca desaprende: app
# novo anuncia 1x, removido marca indisponivel sem
# apagar registro. Controle Bluetooth com microfone:
# desenho HONESTO — o mic do controle fala com a
# TV/Android TV, nao direto com o PC; o Ultron nao
# escuta esse mic por magica. Se a TV/HA um dia
# expuser comando de voz reconhecido, ele entra
# aqui como comando dele com as mesmas regras;
# ate la, confessa o limite (satelite ESP32-S3 do
# roadmap e a orelha de verdade). Sem escuta
# continua, sem audio pra nuvem.
import difflib
import os
import re
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "tv_apps.json"

NOMES_CONHECIDOS = {
    "com.google.android.youtube.tv": "YouTube",
    "com.google.android.youtube": "YouTube",
    "com.netflix.ninja": "Netflix",
    "com.netflix.mediaclient": "Netflix",
    "com.spotify.tv.android": "Spotify",
    "com.spotify.music": "Spotify",
    "com.globo.globoplay": "Globoplay",
    "com.amazon.amazonvideo.livingroom": "Prime Video",
    "com.disney.disneyplus": "Disney+",
    "com.hbo.hbonow": "Max",
    "com.wbd.stream": "Max",
    "tv.pluto.android": "Pluto TV",
    "com.google.android.apps.youtube.music":
        "YouTube Music",
}


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c))


def _norm(texto):
    t = _sem_acento(texto).lower()
    return re.sub(r"[^a-z0-9]+", "", t)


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
    return dados


def salvar(dados, pasta=None):
    import persistencia as _per
    return _per.gravar_json(caminho(pasta), dados)


def nome_amigavel(pacote):
    if pacote in NOMES_CONHECIDOS:
        return NOMES_CONHECIDOS[pacote]
    parte = pacote.rsplit(".", 1)[-1]
    return parte.replace("_", " ").title()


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
                "desde": agora, "indisponivel": False,
                "visto_em": agora}
            if not primeira:
                novos.append(pacote)
        else:
            registro["indisponivel"] = False
            registro["visto_em"] = agora
    for pacote, registro in apps.items():
        if pacote not in vistos and \
                not registro.get("indisponivel"):
            registro["indisponivel"] = True
            removidos.append(pacote)
    salvar(dados, pasta)
    return {"novos": novos, "removidos": removidos,
            "total": len(vistos), "primeira": primeira}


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


def texto_apps(pasta=None):
    dados = carregar(pasta)
    apps = [(r.get("nome") or p, p, r)
            for p, r in dados["apps"].items()]
    if not apps:
        return ("Ainda não aprendi os apps da TV, "
                "Senhor — preciso dela ligada e "
                "pareada no ADB pra listar. Diz "
                "'quais apps tem na tv?' com ela "
                "ligada que eu varro.")
    disponiveis = sorted(
        n for n, _p, r in apps
        if not r.get("indisponivel"))
    indisponiveis = sum(
        1 for _n, _p, r in apps
        if r.get("indisponivel"))
    texto = ("Apps que aprendi na TV, Senhor "
             "(%d): %s. Diz 'abre <app> na tv'."
             % (len(disponiveis),
                ", ".join(disponiveis[:20])
                + (" e mais %d" % (len(disponiveis) - 20)
                   if len(disponiveis) > 20 else "")))
    if indisponiveis:
        texto += (" %d removido(s) guardado(s) sem "
                  "desaprender." % indisponiveis)
    return texto


def reconhecer_apps_tv(texto):
    t = _sem_acento(texto).lower().strip(" .!?")
    t = re.sub(r"\s+", " ", t)
    if re.search(r"\b(quais|que|lista|mostra)\b.*"
                 r"\bapps?\b.*\b(tv|televisao|quarto|"
                 r"sala|roku|philips)\b", t) \
            or t in ("apps da tv", "apps tv",
                     "apps do quarto", "apps da sala",
                     "apps do roku"):
        alvo = ("sala" if re.search(
                    r"\b(sala|roku|rocu)\b", t)
                else "quarto" if re.search(
                    r"\b(quarto|philips)\b", t)
                else "")
        return {"tipo": "apps_tv", "alvo": alvo}
    if re.search(r"\b(microfone|mic|botao de voz)\b.*"
                 r"\b(controle|tv)\b", t) or re.search(
            r"\bcontrole\b.*\b(microfone|mic|voz)\b",
            t):
        return {"tipo": "controle_mic"}
    return None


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
    regras (portao/alarme confirma, aprovado
    limitado). Devolve pedido reconhecido ou None
    — quem chama executa pelo roteador de sempre."""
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
