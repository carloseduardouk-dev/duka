# foto_direta_app.py — DUKA v7.26.2
# v7.26.2 (bug 20/12 20:59): foto da fila antiga/
# backup NAO anuncia na sala nem fala — um anuncio
# por foto inundou a conversa. So recado dele
# aparece (mensagem do app); backup vira no maximo
# um resumo agrupado raro (tipo backup, sem voz).
# v7.25.9 (ordem do Senhor 20/12 20:05): foto e
# erro oculto do app DIRETO pela porta 8767, sem
# depender do correio do Dropbox (que nunca
# entregou arquivo do app). Foto grava atomico em
# fotos-recebidas-app/ na pasta de dados, dedup
# por id+sha256, magic bytes conferidos, nome
# saneado sem path traversal. Diagnostico do app
# (log-erros) guarda em diagnosticos-app.jsonl
# com teto e dedup por hash do lote, segredo
# limpo/recusado. Quem pode chamar cada rota e
# deciso da porta (conecta_tudo): aqui so regra
# pura e gravacao. Sem Qt, sem rede.
import hashlib
import json
import os
import re
import threading
import time
from datetime import datetime, timezone, timedelta
from urllib.parse import unquote

PASTA_ULTRON = os.path.dirname(
    os.path.abspath(__file__))
BRT = timezone(timedelta(hours=-3))
PASTA_FOTOS = "fotos-recebidas-app"
ARQUIVO_INDICE = "indice.json"
ARQUIVO_DIAGNOSTICOS = "diagnosticos-app.jsonl"
LIMITE_FOTO_BYTES = 30 * 1024 * 1024
LIMITE_DIAGNOSTICO_BYTES = 512 * 1024
MAX_ERROS_POR_LOTE = 100
MAX_LOTES_DIAGNOSTICO = 300
ARQUIVO_RESUMO_BACKUP = "resumo-backup.json"
RESUMO_BACKUP_MIN_FOTOS = 100
RESUMO_BACKUP_MIN_SEGUNDOS = 3600
_LOCK = threading.Lock()

_RE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,159}$")
_MIMES = {"jpg": "image/jpeg", "png": "image/png",
          "webp": "image/webp", "heic": "image/heic",
          "gif": "image/gif"}
_EXTS = tuple("." + e for e in _MIMES)


class ErroFotoDireta(Exception):
    """Erro honesto com codigo HTTP e texto assinado
    pronto pra porta responder, sem repetir dado."""

    def __init__(self, codigo, mensagem):
        super().__init__(mensagem)
        self.codigo = codigo
        self.mensagem = mensagem


def _agora_iso(agora=None):
    return (agora or datetime.now(BRT)).isoformat(
        timespec="seconds")


def detectar_tipo(dados):
    """(extensao, mime) pelos magic bytes, ou None.
    Aceita jpeg/png/webp/heic/gif — o que o app
    manda de verdade; resto nao e foto aqui."""
    d = bytes(dados or b"")
    if len(d) >= 3 and d[:3] == b"\xff\xd8\xff":
        return "jpg", _MIMES["jpg"]
    if len(d) >= 8 and d[:8] == b"\x89PNG\r\n\x1a\n":
        return "png", _MIMES["png"]
    if len(d) >= 6 and d[:6] in (b"GIF87a", b"GIF89a"):
        return "gif", _MIMES["gif"]
    if len(d) >= 12 and d[:4] == b"RIFF" \
            and d[8:12] == b"WEBP":
        return "webp", _MIMES["webp"]
    if len(d) >= 12 and d[4:8] == b"ftyp" and \
            d[8:12] in (b"heic", b"heix", b"hevc",
                        b"hevx", b"heim", b"heis",
                        b"hevm", b"hevs", b"mif1",
                        b"mif2", b"msf1"):
        return "heic", _MIMES["heic"]
    return None


def sanear_id(id_foto):
    """Id estavel do app (ex. duka-<mediaId>-nome).
    So [A-Za-z0-9._-], sem barra nem espaco."""
    limpo = str(id_foto or "").strip()
    if not _RE_ID.match(limpo) or ".." in limpo:
        raise ErroFotoDireta(
            400, "DUKA: Id da foto invalido, Senhor "
                 "— manda o X-Duka-Id estavel do app.")
    return limpo


def sanear_nome(nome, extensao):
    """Nome seguro pra gravar: sem pasta, sem
    traversal, sem caractere estranho, extensao
    SEMPRE a do conteudo real (magic bytes)."""
    bruto = unquote(str(nome or "")).replace(
        "\\", "/").rsplit("/", 1)[-1].strip()
    base, _ext = os.path.splitext(bruto)
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", base)
    base = re.sub(r"-{2,}", "-", base).strip(".-_")
    if not base or base in (".", ".."):
        base = "foto"
    base = base[:110].strip(".-_") or "foto"
    return "%s.%s" % (base, extensao)


def pasta_fotos(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        PASTA_FOTOS)


def _caminho_indice(pasta_dados=None):
    return os.path.join(pasta_fotos(pasta_dados),
                        ARQUIVO_INDICE)


def _ler_indice(pasta_dados=None):
    try:
        with open(_caminho_indice(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            return {str(k): v for k, v in dados.items()
                    if isinstance(v, dict)}
    except Exception:
        pass
    return {}


def _gravar_indice(indice, pasta_dados=None):
    pasta = pasta_fotos(pasta_dados)
    os.makedirs(pasta, exist_ok=True)
    caminho = _caminho_indice(pasta_dados)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(indice, f, ensure_ascii=False)
    os.replace(tmp, caminho)


def receber_foto(dados, id_foto, nome="",
                 content_type="", pasta_dados=None,
                 origem="", agora=None,
                 origem_envio="", recado=""):
    """Grava a foto do app. Devolve dict da resposta
    {ok,id,bytes,sha256,nome,arquivo,repetida,tipo}.
    Mesmo id+sha256 = repetida, nao regrava. Mesmo
    id com conteudo novo grava versao nova (arquivo
    com sufixo, nada sobrescrito). Levanta
    ErroFotoDireta 400/413 com texto assinado."""
    dados = bytes(dados or b"")
    if not dados:
        raise ErroFotoDireta(
            400, "DUKA: Foto vazia, Senhor — nada "
                 "chegou no corpo do pedido.")
    if len(dados) > LIMITE_FOTO_BYTES:
        raise ErroFotoDireta(
            413, "DUKA: Foto grande demais aqui, "
                 "Senhor — teto de 30 MB por foto.")
    tipo_ct = str(content_type or "").split(
        ";", 1)[0].strip().lower()
    if tipo_ct and not tipo_ct.startswith("image/"):
        raise ErroFotoDireta(
            400, "DUKA: Isso nao veio como imagem, "
                 "Senhor — Content-Type image/*.")
    detectado = detectar_tipo(dados)
    if detectado is None:
        raise ErroFotoDireta(
            400, "DUKA: O conteudo nao e jpeg/png/"
                 "webp/heic/gif de verdade, Senhor "
                 "— nao guardei nada.")
    extensao, mime = detectado
    id_limpo = sanear_id(id_foto)
    nome_limpo = sanear_nome(nome, extensao)
    sha = hashlib.sha256(dados).hexdigest()
    with _LOCK:
        indice = _ler_indice(pasta_dados)
        anterior = indice.get(id_limpo) or {}
        if anterior.get("sha256") == sha and \
                anterior.get("arquivo"):
            caminho_ant = os.path.join(
                pasta_fotos(pasta_dados),
                os.path.basename(
                    str(anterior["arquivo"])))
            if os.path.isfile(caminho_ant):
                return {"ok": True, "id": id_limpo,
                        "bytes": len(dados),
                        "sha256": sha,
                        "nome": anterior.get(
                            "nome") or nome_limpo,
                        "arquivo": os.path.basename(
                            caminho_ant),
                        "repetida": True,
                        "tipo": mime}
        pasta = pasta_fotos(pasta_dados)
        os.makedirs(pasta, exist_ok=True)
        arquivo = nome_limpo
        base, ext = os.path.splitext(nome_limpo)
        contador = 2
        while os.path.exists(os.path.join(pasta,
                                          arquivo)):
            arquivo = "%s-%d%s" % (base, contador, ext)
            contador += 1
        destino = os.path.join(pasta, arquivo)
        tmp = os.path.join(
            pasta, ".tmp-%s-%d" % (sha[:12],
                                   int(time.time() * 1000)))
        try:
            with open(tmp, "wb") as f:
                f.write(dados)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, destino)
        except OSError:
            try:
                os.unlink(tmp)
            except Exception:
                pass
            raise ErroFotoDireta(
                503, "DUKA: Tropecei gravando a foto "
                     "aqui no PC, Senhor — tenta de "
                     "novo que eu confesso se falhar.")
        indice[id_limpo] = {
            "nome": nome_limpo, "arquivo": arquivo,
            "bytes": len(dados), "sha256": sha,
            "quando": _agora_iso(agora),
            "origem": str(origem or "")[:20],
            "origem_envio": classificar_origem_envio(
                id_limpo, origem_envio),
            "recado": str(recado or "")[:500],
            "tipo": mime}
        _gravar_indice(indice, pasta_dados)
    return {"ok": True, "id": id_limpo,
            "bytes": len(dados), "sha256": sha,
            "nome": nome_limpo, "arquivo": arquivo,
            "repetida": False, "tipo": mime}


def classificar_origem_envio(id_foto, origem_envio=""):
    """manual = tirada/escolhida agora por ele;
    backup = fila automatica antiga. App novo manda
    X-Duka-Origem; app velho (0.51) nao manda, entao
    o id decide: camera/escolhida = manual, resto
    (duka-<mediaId>-nome) = backup."""
    o = str(origem_envio or "").strip().lower()
    if o in ("manual", "backup"):
        return o
    i = str(id_foto or "")
    if i.startswith("duka-camera-") or \
            i.startswith("duka-escolhida-"):
        return "manual"
    return "backup"


def decidir_anuncio_foto(origem_envio, recado="",
                         repetida=False):
    """Politica da sala (v7.26.2): foto individual
    NUNCA anuncia. Recado dele ja aparece como
    mensagem dele pelo app; backup so pode virar
    resumo agrupado raro. Devolve None sempre pra
    anuncio individual — funcao pura pra teste."""
    return None


def _caminho_resumo_backup(pasta_dados=None):
    return os.path.join(pasta_fotos(pasta_dados),
                        ARQUIVO_RESUMO_BACKUP)


def registrar_backup_e_resumo(pasta_dados=None,
                              agora=None):
    """Conta foto de backup guardada. Devolve o
    total pro resumo discreto quando juntar
    RESUMO_BACKUP_MIN_FOTOS e ja tiver passado
    RESUMO_BACKUP_MIN_SEGUNDOS do ultimo resumo;
    senao None. Estado em arquivo, atomico."""
    agora_dt = agora or datetime.now(BRT)
    with _LOCK:
        estado = {}
        try:
            with open(_caminho_resumo_backup(
                    pasta_dados),
                    encoding="utf-8") as f:
                estado = json.load(f) or {}
        except Exception:
            estado = {}
        pendentes = int(estado.get("pendentes") or 0) + 1
        ultimo = estado.get("ultimo_resumo") or ""
        pode = pendentes >= RESUMO_BACKUP_MIN_FOTOS
        if pode and ultimo:
            try:
                ultimo_dt = datetime.fromisoformat(ultimo)
                pode = (agora_dt - ultimo_dt).total_seconds() \
                    >= RESUMO_BACKUP_MIN_SEGUNDOS
            except Exception:
                pode = True
        total = None
        if pode:
            total = pendentes
            pendentes = 0
            ultimo = _agora_iso(agora_dt)
        pasta = pasta_fotos(pasta_dados)
        os.makedirs(pasta, exist_ok=True)
        caminho = _caminho_resumo_backup(pasta_dados)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"pendentes": pendentes,
                       "ultimo_resumo": ultimo}, f)
        os.replace(tmp, caminho)
        return total



def listar_fotos(pasta_dados=None):
    """Lista pro lado Muse: id/nome/arquivo/bytes/
    sha256/quando/origem/tipo, mais recentes
    primeiro. Arquivo sem indice (indice perdido)
    aparece com id vazio e sha calculado."""
    pasta = pasta_fotos(pasta_dados)
    indice = _ler_indice(pasta_dados)
    por_arquivo = {}
    for id_foto, info in indice.items():
        arquivo = os.path.basename(
            str(info.get("arquivo") or ""))
        if arquivo:
            por_arquivo[arquivo] = (id_foto, info)
    fotos = []
    try:
        nomes = os.listdir(pasta)
    except Exception:
        nomes = []
    for arquivo in nomes:
        if arquivo == ARQUIVO_INDICE or \
                arquivo.startswith(".tmp-") or \
                not arquivo.lower().endswith(_EXTS):
            continue
        caminho = os.path.join(pasta, arquivo)
        if not os.path.isfile(caminho):
            continue
        id_foto, info = por_arquivo.get(arquivo,
                                        ("", {}))
        sha = str(info.get("sha256") or "")
        if not sha:
            try:
                with open(caminho, "rb") as f:
                    sha = hashlib.sha256(
                        f.read()).hexdigest()
            except Exception:
                sha = ""
        fotos.append({
            "id": id_foto,
            "nome": str(info.get("nome") or arquivo),
            "arquivo": arquivo,
            "bytes": int(info.get("bytes") or
                         os.path.getsize(caminho)),
            "sha256": sha,
            "quando": str(info.get("quando") or ""),
            "origem": str(info.get("origem") or ""),
            "origem_envio": str(
                info.get("origem_envio") or ""),
            "recado": str(info.get("recado") or ""),
            "tipo": str(info.get("tipo") or _MIMES.get(
                arquivo.rsplit(".", 1)[-1].lower(),
                "application/octet-stream"))})
    fotos.sort(key=lambda f: (f["quando"],
                              f["arquivo"]),
               reverse=True)
    return fotos


def caminho_foto(arquivo, pasta_dados=None):
    """Caminho seguro de um arquivo recebido, ou
    None. So basename dentro da pasta de fotos —
    traversal nao sai daqui."""
    nome = unquote(str(arquivo or "")).replace(
        "\\", "/").rsplit("/", 1)[-1]
    if not nome or nome.startswith(".") or \
            not nome.lower().endswith(_EXTS):
        return None
    pasta = os.path.realpath(pasta_fotos(pasta_dados))
    caminho = os.path.realpath(
        os.path.join(pasta, nome))
    if os.path.dirname(caminho) != pasta or \
            not os.path.isfile(caminho):
        return None
    return caminho


def mime_de(arquivo):
    return _MIMES.get(
        str(arquivo or "").rsplit(".", 1)[-1].lower(),
        "application/octet-stream")


# ---------------- diagnostico do app ----------------
_RE_SEGREDO = [
    re.compile(r"(?i)\b(senha|password|passwd|token|"
               r"api[_-]?key|secret|segredo|"
               r"authorization)\b\s*[:=]\s*\S+"),
    re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/-]+=*"),
    re.compile(r"\btskey-[A-Za-z0-9_-]+"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{20,}"),
]
_CHAVES_SEGREDO = {"senha", "password", "passwd",
                   "token", "api_key", "apikey",
                   "secret", "segredo",
                   "authorization"}


def limpar_segredos(valor, _profundidade=0):
    """Limpa padrao de chave/token de qualquer texto
    do diagnostico (o app ja manda limpo; aqui e a
    segunda trava). Chave com nome de segredo vira
    [oculto] inteira."""
    if _profundidade > 6:
        return "[cortado]"
    if isinstance(valor, str):
        texto = valor
        for padrao in _RE_SEGREDO:
            texto = padrao.sub("[oculto]", texto)
        return texto
    if isinstance(valor, dict):
        return {
            str(k): ("[oculto]" if str(k).lower()
                     in _CHAVES_SEGREDO else
                     limpar_segredos(v,
                                     _profundidade + 1))
            for k, v in list(valor.items())[:50]}
    if isinstance(valor, list):
        return [limpar_segredos(v, _profundidade + 1)
                for v in valor[:MAX_ERROS_POR_LOTE]]
    if isinstance(valor, (int, float, bool)) or \
            valor is None:
        return valor
    return limpar_segredos(str(valor), _profundidade + 1)


def _caminho_diagnosticos(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_DIAGNOSTICOS)


def _ler_lotes(pasta_dados=None):
    lotes = []
    try:
        with open(_caminho_diagnosticos(pasta_dados),
                  encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if not linha:
                    continue
                try:
                    lote = json.loads(linha)
                except Exception:
                    continue
                if isinstance(lote, dict):
                    lotes.append(lote)
    except Exception:
        pass
    return lotes


def receber_diagnostico(dados, pasta_dados=None,
                        origem="", agora=None):
    """Guarda o lote de erro oculto do app. Devolve
    {ok,guardados,repetido}. Dedup por hash do lote
    limpo; teto de lotes no arquivo (os mais novos
    ficam). Nao publica em sala nenhuma."""
    if not isinstance(dados, dict):
        raise ErroFotoDireta(
            400, "DUKA: Diagnostico nao veio em JSON, "
                 "Senhor — nao guardei nada.")
    tipo = str(dados.get("tipo") or "log-erros")
    if tipo != "log-erros":
        raise ErroFotoDireta(
            400, "DUKA: Tipo de diagnostico "
                 "desconhecido, Senhor — espero "
                 "log-erros do app.")
    erros_brutos = dados.get("erros")
    if not isinstance(erros_brutos, list):
        raise ErroFotoDireta(
            400, "DUKA: Diagnostico sem lista de "
                 "erros, Senhor — nao guardei nada.")
    erros = []
    for item in erros_brutos[:MAX_ERROS_POR_LOTE]:
        if not isinstance(item, dict):
            item = {"mensagem": str(item)}
        erros.append({
            "area": str(limpar_segredos(
                item.get("area") or ""))[:200],
            "contexto": str(limpar_segredos(
                item.get("contexto") or ""))[:1000],
            "mensagem": str(limpar_segredos(
                item.get("mensagem") or ""))[:2000],
            "stack": str(limpar_segredos(
                item.get("stack") or ""))[:8000],
            "hora": str(item.get("hora") or "")[:60]})
    lote = {
        "tipo": "log-erros",
        "versao": str(limpar_segredos(
            dados.get("versao") or ""))[:60],
        "hora": str(dados.get("hora") or "")[:60],
        "erros": erros}
    canonico = json.dumps(lote, ensure_ascii=False,
                          sort_keys=True)
    hash_lote = hashlib.sha256(
        canonico.encode("utf-8")).hexdigest()
    with _LOCK:
        existentes = _ler_lotes(pasta_dados)
        if any(str(l.get("hash")) == hash_lote
               for l in existentes):
            return {"ok": True, "guardados": 0,
                    "repetido": True}
        registro = dict(lote)
        registro["hash"] = hash_lote
        registro["origem"] = str(origem or "")[:20]
        registro["recebido_em"] = _agora_iso(agora)
        caminho = _caminho_diagnosticos(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "a", encoding="utf-8") as f:
            f.write(json.dumps(registro,
                               ensure_ascii=False)
                    + "\n")
        total = existentes + [registro]
        if len(total) > MAX_LOTES_DIAGNOSTICO:
            tmp = caminho + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                for l in total[-MAX_LOTES_DIAGNOSTICO:]:
                    f.write(json.dumps(
                        l, ensure_ascii=False) + "\n")
            os.replace(tmp, caminho)
    return {"ok": True, "guardados": len(erros),
            "repetido": False}


def listar_diagnosticos(pasta_dados=None, limite=20):
    """Ultimos lotes guardados (mais novo por
    ultimo, ordem de chegada), teto de 100."""
    try:
        limite = max(1, min(int(limite), 100))
    except Exception:
        limite = 20
    return _ler_lotes(pasta_dados)[-limite:]
