# foto_correio.py — Ultron v7.6.3 (base v7.6.2)
# v7.6.3 (pedido do Carlos): reconheceu com certeza
# alta -> foto+legenda no correio, 1 por episodio,
# as 5 mais novas ficam (ver fim do arquivo).
# Print do Senhor (Telegram, 2026-12-15 02:27): ele
# pediu /foto, veio a foto do quarto com legenda, ai
# escreveu "Manda a foto pro correio" e eu respondi
# com carta antiga da Muse. Causa: nao existia esse
# comando; a frase caia no "correio" generico do
# modo_vivo, que confere cartas recebidas.
# Agora "manda a foto pro correio" (e parafrases) e
# comando LOCAL instantaneo, sem cerebro, Conversa +
# Telegram, so-do-dono: posta no Dropbox
# /Ultron-Correio a foto mais recente dos olhos JUNTO
# com a legenda dela (correio.postar_foto: foto +
# arquivo .md de mesmo nome-base, as 5 mais novas
# fica). Sem foto recente guardada, tira uma nova na
# hora com os olhos abertos; olhos fechados/"dorme"
# confessa curto, sem reabrir sozinho nem fingir.
# Ancorado: "chegou carta?", "le o correio", "manda
# a foto pro telegram", "tira uma foto" e conversa
# comum com foto/correio NAO entram aqui.
# Sem Qt; ultima foto/captura/postagem injetaveis
# pra teste com fakes, sem rede/camera reais.
import os
import re
import unicodedata
from datetime import datetime

_VERBOS = (r"(?:manda|mande|mandar|mandi|envia|envie|"
           r"enviar|posta|poste|postar|coloca|colocar|"
           r"poe|por|bota|botar|joga|jogar|sobe|subir|"
           r"passa|passar)")
_FOTO = r"(?:foto|fotos|fotinha|fto|fotoo|fotto)"
# Destino: correio (com typos leves) ou a Muse.
_DESTINO = (r"(?:(?:pro|pra|para o|para a|para|no|na|ao|a) "
            r"(?:correio|coreio|correiu|correi|caixa do "
            r"correio|caixa de correio|dropbox|muse|musa|"
            r"muze))")


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi |ola )?(?:(?:duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|agora|ai|viu)$",
               "", t)
    return t.strip()


def reconhecer_foto_correio(texto):
    """{'tipo':'foto_correio'} ou None. Frase ancorada
    inteira: conversa comum nao posta foto nenhuma.
    Pergunta/negacao nao e ordem."""
    bruto = str(texto or "").strip()
    if not bruto or "?" in bruto:
        return None
    t = _norm(bruto)
    if not t or len(t.split()) > 10:
        return None
    if t.startswith(("nao ", "nunca ", "jamais ")):
        return None
    # foto da tela/print e outro comando (print_tela);
    # foto antiga/de ontem nao e a dos olhos.
    if re.search(r"\b(tela|print|tv|documento|ontem|"
                 r"antiga|velha|telegram|whatsapp|"
                 r"instagram)\b", t):
        return None
    padroes = (
        # manda/envia/posta (essa) foto pro correio /
        # pra Muse, com "com a legenda" opcional
        r"^(?:me )?" + _VERBOS + r" (?:ai )?"
        r"(?:essa |esta |a |uma |o )?" + _FOTO
        + r"(?: do quarto| da webcam| da camera)? "
        + _DESTINO
        + r"(?: com a legenda| com legenda)?$",
        # manda pro correio a foto (ordem trocada)
        r"^(?:me )?" + _VERBOS + r" " + _DESTINO
        + r" (?:essa |esta |a |uma )?" + _FOTO
        + r"(?: com a legenda| com legenda)?$",
        # foto pro correio / essa foto pra muse
        r"^(?:essa |esta |a )?" + _FOTO + r" "
        + _DESTINO + r"(?: com a legenda)?$",
        # tira uma foto e manda pro correio
        r"^(?:tira|tire|tirar|bate|bater) "
        r"(?:uma |um |a )?" + _FOTO
        + r" e " + _VERBOS + r" (?:ela )?"
        + _DESTINO + r"$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "foto_correio"}
    return None


def _ultima_padrao(pasta=None):
    import presenca_casa as _pc
    return _pc.ultima_foto_pedida(pasta=pasta)


def _capturar_padrao(pasta=None, agora=None):
    import presenca_casa as _pc
    return _pc.executar_foto_pedida(pasta=pasta,
                                    agora=agora)


def _postar_padrao(caminho, legenda, agora=None):
    import correio as _correio
    return _correio.postar_foto(caminho, legenda,
                                agora=agora)


def executar_foto_correio(pasta=None, agora=None,
                          ultima=None, capturar=None,
                          postar=None, olhos_info=None):
    """Posta a foto mais recente dos olhos + legenda
    no correio. Sem foto recente guardada (arquivo
    sumiu/nunca tirou), tira uma nova na hora — olhos
    fechados confessam (executar_foto_pedida), sem
    reabrir sozinho. Devolve {ok, postado, texto,
    nome, nome_legenda, legenda, nova}. So diz que
    mandou se postou de verdade."""
    agora = agora or datetime.now()
    if isinstance(olhos_info, dict) and \
            olhos_info.get("abertos") is False and \
            not (olhos_info.get("cedida_para")
                 or olhos_info.get("quadro_fresco")):
        # "dorme" dele: nao reabro nem posto foto
        # velha fingindo que e de agora.
        return {"ok": False, "postado": False,
                "nome": "", "nome_legenda": "",
                "legenda": "", "nova": False,
                "texto": ("Tô dormindo, Senhor — olhos "
                          "fechados por sua ordem. Não "
                          "postei foto nenhuma. Diz "
                          "'abre os olhos' que eu "
                          "mando.")}
    foto = None
    nova = False
    try:
        foto = (ultima or (lambda: _ultima_padrao(
            pasta=pasta)))()
    except Exception:
        foto = None
    caminho = str((foto or {}).get("caminho") or "")
    legenda = str((foto or {}).get("legenda") or "")
    try:
        tamanho = os.path.getsize(caminho) \
            if caminho else 0
    except Exception:
        tamanho = 0
    if tamanho <= 0 or not legenda:
        # Sem foto recente guardada com legenda: foto
        # nova na hora (olhos abertos) ou confissao.
        try:
            resultado = (capturar or (
                lambda: _capturar_padrao(
                    pasta=pasta, agora=agora)))() or {}
        except Exception:
            resultado = {}
        if not resultado.get("ok") or \
                not resultado.get("caminho"):
            return {"ok": False, "postado": False,
                    "nome": "", "nome_legenda": "",
                    "legenda": "", "nova": False,
                    "texto": resultado.get("texto") or (
                        "Não consegui foto agora, "
                        "Senhor. Não postei nada no "
                        "correio.")}
        caminho = str(resultado["caminho"])
        legenda = str(resultado.get("legenda") or
                      "Foto do quarto, Senhor.")
        nova = True
    try:
        postagem = (postar or (
            lambda c, l: _postar_padrao(
                c, l, agora=agora)))(caminho, legenda) \
            or {}
    except Exception:
        postagem = {}
    if postagem.get("postado"):
        return {"ok": True, "postado": True,
                "nome": postagem.get("nome") or "",
                "nome_legenda":
                    postagem.get("nome_legenda") or "",
                "legenda": legenda, "nova": nova,
                "texto": ("Mandei a foto com a legenda "
                          "pro correio, Senhor — as 5 "
                          "fotos mais novas ficam lá.")}
    return {"ok": False, "postado": False,
            "nome": postagem.get("nome") or "",
            "nome_legenda":
                postagem.get("nome_legenda") or "",
            "legenda": legenda, "nova": nova,
            "texto": ("Não consegui postar a foto no "
                      "correio agora, Senhor — não "
                      "fingi que mandei. Tenta de "
                      "novo daqui a pouco.")}


# ---- foto do reconhecimento no correio (v7.6.3) ----
# Pedido do Carlos: reconheceu alguem com certeza
# alta -> foto + legenda no correio (/Ultron-Correio,
# postar_foto mantem as 5 mais novas, apaga alem;
# Telegram nao apaga nada). UMA foto por episodio de
# reconhecimento: episodio fecha apos 10 min sem
# aquele nome confirmado; flicker/reinicio nao
# repete (estado persistido). Fraco/sem nome/parcial
# nao posta foto de reconhecimento. Automatico dos
# olhos (so-do-dono por natureza: aprovado/estranho
# nao tem papel nisso).
import json as _json
import threading as _threading


def filtrar_reconhecidos(rostos, brilho=None,
                         agora_ts=None):
    """[(nome, confianca)] so de reconhecimento com
    certeza alta NESTA leitura: nome confirmado,
    distancia dentro do limiar com luz/qualidade,
    sem leitura parcial. Fraco = fora (sem nome
    inventado na legenda)."""
    achados = {}
    for rosto in rostos or []:
        if not isinstance(rosto, dict):
            continue
        if rosto.get("parcial"):
            continue
        nome = str(rosto.get("nome") or "").strip()
        if not nome or not rosto.get("reconhecido"):
            continue
        conf = rosto.get("confianca")
        if conf is None:
            continue
        try:
            import rosto as _rosto_filtro
            if _rosto_filtro.nome_barrado(
                    nome, conf, agora=agora_ts,
                    brilho=rosto.get("brilho_rosto")
                    if rosto.get("brilho_rosto")
                    is not None else brilho,
                    qualidade_boa=rosto.get(
                        "qualidade_boa")):
                continue
        except Exception:
            continue
        chave = _norm(nome)
        if chave not in achados or \
                float(conf) < achados[chave][1]:
            achados[chave] = (nome, float(conf))
    return sorted(achados.values())


def legenda_reconhecimento(reconhecidos, agora=None,
                           area=""):
    """Legenda honesta: quem, com que distancia (menor
    = mais parecido), sem inventar ninguem."""
    agora = agora or datetime.now()
    partes = []
    for nome, conf in reconhecidos or []:
        partes.append("%s (distância LBPH %.0f)"
                      % (nome, float(conf)))
    quem = " e ".join(partes) if partes else "alguém"
    onde = (" na %s" % area) if area else ""
    return ("Reconheci %s com certeza alta%s, Senhor "
            "— %s. Foto do episódio de reconhecimento; "
            "as 5 fotos mais novas ficam no correio."
            % (quem, onde,
               agora.strftime("%d/%m/%Y %H:%M")))


class ControladorFotoReconhecimento(object):
    """Um post por episodio e por pessoa. Episodio
    fecha com 10 min sem o nome confirmado; estado
    em JSON local (preservado no update) pra reinicio
    nao repostar quem ja estava. Falha de postagem
    tenta de novo em 3 min, sem spam a cada quadro."""

    AUSENCIA_EPISODIO_S = 600.0
    RETENTATIVA_S = 180.0

    def __init__(self, caminho_estado=None, pasta=None):
        self._lock = _threading.Lock()
        if caminho_estado:
            self.caminho = caminho_estado
        else:
            base = pasta or os.path.dirname(
                os.path.abspath(__file__))
            self.caminho = os.environ.get(
                "ULTRON_FOTO_RECONHECIMENTO_ESTADO") or \
                os.path.join(
                    base,
                    "reconhecimento_foto_estado.json")
        self._estado = self._carregar()

    def _carregar(self):
        try:
            with open(self.caminho, encoding="utf-8") as f:
                bruto = _json.load(f)
            return bruto if isinstance(bruto, dict) else {}
        except Exception:
            return {}

    def _salvar(self):
        try:
            temporario = self.caminho + ".tmp"
            with open(temporario, "w",
                      encoding="utf-8") as f:
                _json.dump(self._estado, f,
                           ensure_ascii=False)
            os.chmod(temporario, 0o600)
            os.replace(temporario, self.caminho)
        except Exception:
            pass

    def observar(self, reconhecidos, agora_ts):
        """Devolve [(nome, conf)] que devem postar
        AGORA (episodio novo ou retentativa vencida).
        Atualiza ultima vista de quem esta confirmado."""
        agora_ts = float(agora_ts)
        postar = []
        with self._lock:
            for nome, conf in reconhecidos or []:
                chave = _norm(nome)
                registro = dict(
                    self._estado.get(chave) or {})
                ultima_vista = float(
                    registro.get("ultima_vista") or 0)
                # Novo so na primeira vez ou apos
                # ausencia longa; postagem pendente
                # (falhou) nao e episodio novo — a
                # retentativa de 3 min manda.
                episodio_novo = bool(
                    not ultima_vista
                    or agora_ts - ultima_vista
                    > self.AUSENCIA_EPISODIO_S)
                registro["nome"] = nome
                registro["ultima_vista"] = agora_ts
                if episodio_novo:
                    registro["postado_em"] = 0
                    registro["proxima_tentativa"] = 0
                self._estado[chave] = registro
                if not registro.get("postado_em") and \
                        agora_ts >= float(
                            registro.get(
                                "proxima_tentativa")
                            or 0):
                    postar.append((nome, float(conf)))
            self._salvar()
        return postar

    def registrar_resultado(self, nomes, ok, agora_ts):
        agora_ts = float(agora_ts)
        with self._lock:
            for nome in nomes or []:
                registro = dict(
                    self._estado.get(_norm(nome)) or {})
                if not registro:
                    continue
                if ok:
                    registro["postado_em"] = agora_ts
                    registro["proxima_tentativa"] = 0
                else:
                    registro["proxima_tentativa"] = \
                        agora_ts + self.RETENTATIVA_S
                self._estado[_norm(nome)] = registro
            self._salvar()


_controlador_reconhecimento = None
_trava_controlador = _threading.Lock()


def controlador_reconhecimento(pasta=None):
    global _controlador_reconhecimento
    with _trava_controlador:
        if _controlador_reconhecimento is None:
            _controlador_reconhecimento = \
                ControladorFotoReconhecimento(pasta=pasta)
        return _controlador_reconhecimento


def executar_foto_reconhecimento(reconhecidos,
                                 caminho_foto,
                                 agora=None, area="",
                                 postar=None):
    """Posta foto+legenda do reconhecimento no
    correio (postar_foto mantem as 5 mais novas). Sem reconhecido/foto: nao posta.
    Devolve {postado, legenda, nome, erro}."""
    agora = agora or datetime.now()
    if not reconhecidos or not caminho_foto:
        return {"postado": False, "legenda": "",
                "nome": "", "erro": "sem reconhecimento"}
    legenda = legenda_reconhecimento(
        reconhecidos, agora=agora, area=area)
    try:
        postagem = (postar or (
            lambda c, l: _postar_padrao(
                c, l, agora=agora)))(caminho_foto,
                                      legenda) or {}
    except Exception:
        postagem = {}
    return {"postado": bool(postagem.get("postado")),
            "legenda": legenda,
            "nome": postagem.get("nome") or "",
            "apagados": postagem.get("apagados") or [],
            "erro": postagem.get("erro") or ""}
