# fala_app.py — DUKA v7.24.2 (base v7.24.1)
# v7.24.0 (Senhor pediu a fala do APK igual a do
# PC, sem TTS generico): sintetiza a frase com a
# MESMA voz/config que a Conversa usa neste PC —
# motor ativo (motores_voz), modelo ativo do Piper
# (a Cadu pt-BR dele), tom/pausa salvos
# (voz_piper.ajustes_voz) e velocidade salva
# (memoria_ultron.json: voz_velocidade) — e
# devolve WAV pra porta direta servir em
# POST/GET /fala (conecta_tudo, 8767, so tailnet,
# mesma autorizacao da sala). NAO toca som no PC,
# nao entra na fila_voz (o som sai no celular; a
# fila e do alto-falante daqui) e nao depende do
# cofre: Piper/modelo/ajustes sao arquivos locais
# em voz/ e motores/, fora do zip.
# Reuso de verdade: comando_piper (length_scale
# da velocidade), aplicar_tom_wav (tom grave) e
# juntar_wavs (pausa entre frases) do voz_piper —
# os mesmos do ServicoVoz, sem o tocador. Kokoro/
# Edge ativos espelham motores_voz.falar_detalhado
# sem tocar (Kokoro gera wav; Edge gera mp3 e o
# ffmpeg vira wav; sem ffmpeg, 503 honesto).
# Limites da casa: ate 3 frases curtas / ~400
# caracteres (passou, corta e avisa no cabecalho
# X-DUKA-Cortou + Diario so metadado, nunca o
# texto). Codigo/URL/caminho/segredo nao se fala:
# recusa 400 sem repetir o conteudo. Sem a voz do
# PC instalada: 503 honesto, NUNCA voz generica
# no lugar. Cache por hash (frases normalizadas +
# config da voz) em voz/cache_fala_app/ (fora do
# zip, sobrevive ao update), teto de tamanho/
# quantidade/idade; trocar voz/tom/velocidade
# muda o hash e nao serve audio da config velha.
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
import unicodedata
import wave

PASTA_ULTRON = os.path.dirname(
    os.path.abspath(__file__))
MAX_FRASES = 3
MAX_CARACTERES = 400
MAX_TEXTO_BRUTO = 20000
PASTA_CACHE = "cache_fala_app"
CACHE_MAX_BYTES = 32 * 1024 * 1024
CACHE_MAX_ARQUIVOS = 200
CACHE_MAX_IDADE_S = 7 * 24 * 3600
_LOCK_SINTESE = threading.Lock()

_ASSINATURA_RE = re.compile(
    r"^\s*(DUKA|ULTRON|MUSE)\s*:\s*", re.I)
_URL_RE = re.compile(
    r"https?://|www\.|"
    r"\b[\w-]+(?:\.[\w-]+)*\."
    r"(?:com|net|org|io|app|dev|me|co|br|gov|"
    r"edu|info|site|online|xyz)\b|"
    r"[\w.+-]+@[\w-]+\.[\w.]+", re.I)
_CODIGO_RE = re.compile(
    r"```|`[^`]+`|"
    r"(?:^|\s)(?:/home/|~/|[A-Za-z]:\\)|"
    r"\b\w+\.(?:py|json|sh|bat|ps1|onnx|wav|mp3|"
    r"zip|txt|md|html|js|css|db|sqlite|log|cfg|"
    r"ini|toml|yaml|yml)\b|"
    r"&&|\|\||=>|::|->|\$\(|\$\{|[{}]|"
    r"</?\w+[^>]*>|"
    r"^\s*(?:def|class|import|from|return|"
    r"function|const|let|var|sudo|pip|apt|"
    r"python3?|curl|wget|rm|cd|ls|mkdir|chmod|"
    r"systemctl)\b",
    re.I | re.M)
_SEGREDO_EXTRA_RE = re.compile(
    r"\bbearer\s+\S+|"
    r"\beyJ[A-Za-z0-9_-]{10,}\.|"
    r"\b(?:senha|password|passwd|token|"
    r"api[_ ]?key|chave|segredo|secret|"
    r"credencial|pin)\b\s*[:=]\s*\S+|"
    r"\b(?:senha|token|chave|segredo)\s+"
    r"(?:é|eh)\s+\S*\d\S*|"
    r"\b[A-Fa-f0-9]{24,}\b",
    re.I)


class ErroFala(Exception):
    """Erro honesto da fala: codigo HTTP + frase
    assinada DUKA, sem repetir o texto recusado."""

    def __init__(self, codigo, mensagem):
        Exception.__init__(self, mensagem)
        self.codigo = int(codigo)
        self.mensagem = str(mensagem)


def _recusar(motivo):
    return ErroFala(
        400, "DUKA: Não falo isso, Senhor — %s. "
        "Manda só a frase da conversa." % motivo)


def _tem_token_longo(texto):
    # Palavra unica gigante com letra+digito tem
    # cara de chave/token colado, nao de conversa.
    for palavra in re.split(r"\s+", texto):
        limpa = palavra.strip(".,;:!?()[]\"'")
        if len(limpa) >= 32 and re.fullmatch(
                r"[A-Za-z0-9_+/=-]+", limpa) and \
                any(c.isdigit() for c in limpa) and \
                any(c.isalpha() for c in limpa):
            return True
    return False


def preparar_frases(texto):
    """(frases, cortou) prontas pra sintetizar,
    ou ErroFala 400. Mesma limpeza/filtro da
    Conversa (voz_piper.frases_para_falar), mas
    codigo/URL/segredo aqui RECUSA inteiro em
    vez de pular calado: quem pediu ouve o nao."""
    if not isinstance(texto, str) or \
            not texto.strip():
        raise ErroFala(
            400, "DUKA: Texto vazio, Senhor — "
            "manda a frase que eu falo.")
    if len(texto) > MAX_TEXTO_BRUTO:
        raise _recusar("texto grande demais")
    bruto = _ASSINATURA_RE.sub("", texto.strip(),
                               count=1)
    if not bruto.strip():
        raise ErroFala(
            400, "DUKA: Texto vazio, Senhor — "
            "manda a frase que eu falo.")
    if _URL_RE.search(bruto):
        raise _recusar("tem link/endereço no meio")
    if _CODIGO_RE.search(bruto):
        raise _recusar("tem código/caminho no meio")
    import voz_piper as _voz
    if _SEGREDO_EXTRA_RE.search(bruto) or \
            _tem_token_longo(bruto) or \
            _voz._frase_eh_segredo(bruto):
        raise _recusar(
            "tem cara de segredo, e segredo não "
            "se fala")
    frases = _voz.frases_para_falar(
        bruto, limite=MAX_CARACTERES)
    cortou = _voz.FRASE_FINAL_TRUNCADO in frases
    frases = [f for f in frases
              if f != _voz.FRASE_FINAL_TRUNCADO]
    if len(frases) > MAX_FRASES:
        cortou = True
        frases = frases[:MAX_FRASES]
    if not frases:
        raise ErroFala(
            400, "DUKA: Não sobrou frase falável "
            "aí, Senhor — manda em palavras.")
    return frases, cortou


def config_atual(pasta=None):
    """A config viva da voz deste PC, relida a
    cada pedido (troca na tela vale sem restart,
    igual ao _obter_servico_voz do entalho)."""
    base = pasta or PASTA_ULTRON
    pasta_voz = os.path.join(base, "voz")
    pasta_motores = os.path.join(base, "motores")
    import motores_voz as _motores
    import voz_piper as _voz
    motor = _motores.motor_ativo(pasta_motores)
    ajustes = _voz.ajustes_voz(pasta_voz)
    # Velocidade mora na memoria (voz_velocidade);
    # leitura direta e leve, sem migrar/gravar nada.
    caminho_memoria = os.path.join(
        base, "memoria_ultron.json")
    if pasta is None and os.environ.get(
            "ULTRON_MEMORIA"):
        caminho_memoria = os.environ["ULTRON_MEMORIA"]
    velocidade = None
    try:
        with open(caminho_memoria,
                  encoding="utf-8") as f:
            velocidade = json.load(f).get(
                "voz_velocidade")
    except Exception:
        velocidade = None
    if motor == "piper":
        voz = _voz.estado(pasta_voz).get(
            "modelo_nome") or ""
    else:
        voz = _motores.voz_do_motor(
            motor, pasta_motores)
    return {
        "motor": motor,
        "voz": voz,
        "tom": _voz.normalizar_tom(ajustes["tom"]),
        "pausa": _voz.normalizar_pausa(
            ajustes["pausa"]),
        "velocidade": _voz.normalizar_velocidade(
            velocidade),
        "pasta": base,
        "pasta_voz": pasta_voz,
        "pasta_motores": pasta_motores,
    }


def _normalizar(texto):
    t = unicodedata.normalize("NFKD", texto)
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t.lower()).strip()


def _chave_cache(frases, config):
    material = json.dumps({
        "frases": [_normalizar(f) for f in frases],
        "motor": config.get("motor"),
        "voz": config.get("voz"),
        "tom": config.get("tom"),
        "pausa": config.get("pausa"),
        "velocidade": config.get("velocidade"),
    }, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(
        material.encode("utf-8")).hexdigest()


def _wav_valido(dados):
    if not dados or len(dados) <= 44:
        return False
    try:
        with wave.open(io.BytesIO(dados),
                       "rb") as wav:
            taxa = wav.getframerate()
            quadros = wav.getnframes()
            if not taxa or not quadros:
                return False
            if wav.getnchannels() not in (1, 2):
                return False
            if wav.getsampwidth() not in (1, 2, 3, 4):
                return False
            duracao = quadros / float(taxa)
            return 0.05 <= duracao <= 180.0
    except Exception:
        return False


def _pasta_cache(config, pasta_cache=None):
    if pasta_cache:
        return pasta_cache
    return os.path.join(config["pasta_voz"],
                        PASTA_CACHE)


def _ler_cache(caminho, agora):
    try:
        if agora - os.path.getmtime(caminho) > \
                CACHE_MAX_IDADE_S:
            os.remove(caminho)
            return None
        with open(caminho, "rb") as f:
            dados = f.read()
    except Exception:
        return None
    if not _wav_valido(dados):
        try:
            os.remove(caminho)
        except Exception:
            pass
        return None
    try:
        os.utime(caminho, (agora, agora))
    except Exception:
        pass
    return dados


def _podar_cache(pasta_cache, agora, proteger=""):
    try:
        itens = []
        for nome in os.listdir(pasta_cache):
            if not nome.endswith(".wav"):
                continue
            caminho = os.path.join(pasta_cache, nome)
            try:
                itens.append((os.path.getmtime(caminho),
                              os.path.getsize(caminho),
                              caminho))
            except Exception:
                continue
    except Exception:
        return
    vivos = []
    for mtime, tamanho, caminho in itens:
        if agora - mtime > CACHE_MAX_IDADE_S and \
                caminho != proteger:
            try:
                os.remove(caminho)
            except Exception:
                vivos.append((mtime, tamanho, caminho))
        else:
            vivos.append((mtime, tamanho, caminho))
    vivos.sort()
    total = sum(t for _m, t, _c in vivos)
    for _mtime, tamanho, caminho in list(vivos):
        if total <= CACHE_MAX_BYTES and \
                len(vivos) <= CACHE_MAX_ARQUIVOS:
            break
        if caminho == proteger:
            continue
        try:
            os.remove(caminho)
        except Exception:
            continue
        total -= tamanho
        vivos.remove((_mtime, tamanho, caminho))


def _gravar_cache(caminho, dados, agora):
    pasta_cache = os.path.dirname(caminho)
    os.makedirs(pasta_cache, exist_ok=True)
    fd, tmp = tempfile.mkstemp(
        prefix=".fala-", suffix=".tmp",
        dir=pasta_cache)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(dados)
        try:
            os.chmod(tmp, 0o600)
        except Exception:
            pass
        os.replace(tmp, caminho)
        os.utime(caminho, (agora, agora))
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except Exception:
            pass
    _podar_cache(pasta_cache, agora,
                 proteger=caminho)


def _juntar_ou_503(caminhos, pausa, destino):
    import voz_piper as _voz
    if len(caminhos) == 1:
        return caminhos[0]
    if _voz.juntar_wavs(
            caminhos,
            _voz.PAUSAS[_voz.normalizar_pausa(pausa)],
            destino):
        return destino
    raise ErroFala(
        503, "DUKA: Gerei as frases mas não "
        "consegui juntar o áudio, Senhor — tenta "
        "de novo.")


def _sintetizar_piper(frases, config, pasta_tmp):
    import voz_piper as _voz
    est = _voz.estado(config["pasta_voz"])
    if not est.get("pronto"):
        falta = " e ".join(
            "o Piper" if f == "piper" else
            "a voz em português"
            for f in (est.get("falta") or []))
        raise ErroFala(
            503, "DUKA: Minha voz do PC não tá "
            "pronta aqui, Senhor — falta %s "
            "(aba Ultron → Voz). Não ponho voz "
            "genérica no lugar."
            % (falta or "a voz"))
    binario = est.get("comando") or est.get("binario")
    modelo = est.get("modelo")
    wavs = []
    for i, frase in enumerate(frases):
        wav = os.path.join(pasta_tmp, "f%d.wav" % i)
        try:
            proc = subprocess.run(
                _voz.comando_piper(
                    binario, modelo, wav,
                    config["velocidade"]),
                input=(frase + "\n").encode("utf-8"),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, timeout=45)
        except subprocess.TimeoutExpired:
            raise ErroFala(
                503, "DUKA: Minha voz demorou "
                "demais aqui, Senhor — tenta de "
                "novo.")
        except Exception:
            raise ErroFala(
                503, "DUKA: Não consegui chamar "
                "minha voz do PC, Senhor.")
        if proc.returncode != 0 or \
                not os.path.isfile(wav) or \
                os.path.getsize(wav) < 100:
            raise ErroFala(
                503, "DUKA: Minha voz tropeçou "
                "gerando o áudio, Senhor — sigo "
                "por escrito.")
        # Tom grave do mesmo jeito da Conversa;
        # falha aqui nao cala: sai o original.
        try:
            _voz.aplicar_tom_wav(
                wav, _voz.TONS[config["tom"]])
        except Exception:
            pass
        wavs.append(wav)
    return _juntar_ou_503(
        wavs, config["pausa"],
        os.path.join(pasta_tmp, "junto.wav"))


def _sintetizar_kokoro(frases, config, pasta_tmp):
    import motores_voz as _motores
    pasta_motores = config["pasta_motores"]
    python_venv = os.path.join(
        pasta_motores, "kokoro", "venv", "bin",
        "python")
    modelo = _motores.modelo_kokoro(pasta_motores)
    vozes = os.path.join(
        pasta_motores, "kokoro", "voices-v1.0.bin")
    if not os.path.isfile(python_venv) or \
            not modelo or not os.path.isfile(vozes):
        raise ErroFala(
            503, "DUKA: O Kokoro tá ativo mas não "
            "achei ele instalado aqui, Senhor — "
            "não ponho voz genérica no lugar.")
    # Mesmo script do falar_detalhado, sem tocar.
    script = (
        "import sys\n"
        "from kokoro_onnx import Kokoro\n"
        "import soundfile as sf\n"
        "k = Kokoro(sys.argv[1], sys.argv[2])\n"
        "audio, sr = k.create(sys.argv[3], "
        "voice=sys.argv[6], "
        "speed=float(sys.argv[5]), "
        "lang='pt-br')\n"
        "sf.write(sys.argv[4], audio, sr)\n")
    velocidade = _motores._SPEED_KOKORO.get(
        config["velocidade"], 0.92)
    wavs = []
    for i, frase in enumerate(frases):
        wav = os.path.join(pasta_tmp, "f%d.wav" % i)
        try:
            proc = subprocess.run(
                [python_venv, "-c", script, modelo,
                 vozes, frase, wav,
                 "%.2f" % velocidade, config["voz"]],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, timeout=120)
        except subprocess.TimeoutExpired:
            raise ErroFala(
                503, "DUKA: Minha voz demorou "
                "demais aqui, Senhor — tenta de "
                "novo.")
        except Exception:
            raise ErroFala(
                503, "DUKA: Não consegui chamar "
                "minha voz do PC, Senhor.")
        if proc.returncode != 0 or \
                not os.path.isfile(wav) or \
                os.path.getsize(wav) < 100:
            raise ErroFala(
                503, "DUKA: Minha voz tropeçou "
                "gerando o áudio, Senhor — sigo "
                "por escrito.")
        wavs.append(wav)
    return _juntar_ou_503(
        wavs, config["pausa"],
        os.path.join(pasta_tmp, "junto.wav"))


def _sintetizar_edge(frases, config, pasta_tmp):
    import motores_voz as _motores
    pasta_motores = config["pasta_motores"]
    comandos = _motores.descobrir_edge(pasta_motores)
    if not comandos:
        raise ErroFala(
            503, "DUKA: O Edge tá ativo mas não "
            "achei ele instalado aqui, Senhor — "
            "não ponho voz genérica no lugar.")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ErroFala(
            503, "DUKA: Minha voz ativa gera MP3 "
            "e não achei o ffmpeg pra virar WAV, "
            "Senhor — sigo por escrito.")
    wavs = []
    for i, frase in enumerate(frases):
        mp3 = os.path.join(pasta_tmp, "f%d.mp3" % i)
        wav = os.path.join(pasta_tmp, "f%d.wav" % i)
        causa = "Edge falhou no serviço"
        gerou = False
        for prefixo in comandos:
            for com_ajuste in (True, False):
                try:
                    proc = subprocess.run(
                        list(prefixo) +
                        _motores._args_edge(
                            frase, mp3, config["tom"],
                            config["velocidade"],
                            com_ajuste,
                            voz=config["voz"]),
                        capture_output=True, text=True,
                        timeout=60)
                except subprocess.TimeoutExpired:
                    raise ErroFala(
                        503, "DUKA: Minha voz "
                        "demorou demais aqui, "
                        "Senhor — tenta de novo.")
                except Exception:
                    causa = "não achei o Edge instalado"
                    break
                if proc.returncode == 0 and \
                        os.path.isfile(mp3) and \
                        os.path.getsize(mp3) > 200:
                    gerou = True
                    break
                causa = _motores._causa_edge(
                    proc.stderr or "")
                if causa == "argumento recusado" \
                        and com_ajuste:
                    continue
                break
            if gerou or causa not in (
                    "não achei o Edge instalado",):
                break
        if not gerou:
            raise ErroFala(
                503, "DUKA: Minha voz tropeçou, "
                "Senhor (%s) — sigo por escrito."
                % causa)
        proc = subprocess.run(
            [ffmpeg, "-y", "-v", "error", "-i", mp3,
             wav], stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, timeout=60)
        if proc.returncode != 0 or \
                not os.path.isfile(wav) or \
                os.path.getsize(wav) < 100:
            raise ErroFala(
                503, "DUKA: Gerei a voz mas não "
                "virou WAV aqui, Senhor — sigo "
                "por escrito.")
        wavs.append(wav)
    return _juntar_ou_503(
        wavs, config["pausa"],
        os.path.join(pasta_tmp, "junto.wav"))


def _sintetizar_real(frases, config):
    """Bytes do WAV na voz/config do PC, sem
    tocar som nenhum aqui."""
    motor = config.get("motor") or "piper"
    with tempfile.TemporaryDirectory(
            prefix="ultron-fala-") as pasta_tmp:
        if motor == "kokoro":
            caminho = _sintetizar_kokoro(
                frases, config, pasta_tmp)
        elif motor == "edge":
            caminho = _sintetizar_edge(
                frases, config, pasta_tmp)
        else:
            caminho = _sintetizar_piper(
                frases, config, pasta_tmp)
        with open(caminho, "rb") as f:
            return f.read()


def gerar_wav(texto, pasta=None, sintetizar_fn=None,
              config_fn=None, pasta_cache=None,
              agora=None):
    """(wav_bytes, info) ou ErroFala 400/503.
    sintetizar_fn(frases, config) -> bytes e o
    duble dos testes; no uso real e a voz do PC."""
    agora = time.time() if agora is None else agora
    frases, cortou = preparar_frases(texto)
    config = (config_fn or config_atual)(pasta)
    pasta_do_cache = _pasta_cache(config, pasta_cache)
    caminho = os.path.join(
        pasta_do_cache,
        _chave_cache(frases, config) + ".wav")
    info = {
        "motor": config.get("motor") or "",
        "voz": config.get("voz") or "",
        "tom": config.get("tom") or "",
        "pausa": config.get("pausa") or "",
        "velocidade": config.get("velocidade") or "",
        "frases": len(frases),
        "cortou": bool(cortou),
        "cache": False,
        "bytes": 0,
    }
    dados = _ler_cache(caminho, agora)
    if dados is not None:
        info["cache"] = True
        info["bytes"] = len(dados)
        return dados, info
    # PC fraco: uma sintese por vez, sem atropelar
    # os olhos/conversa com Piper em paralelo.
    with _LOCK_SINTESE:
        dados = _ler_cache(caminho, agora)
        if dados is not None:
            info["cache"] = True
            info["bytes"] = len(dados)
            return dados, info
        if sintetizar_fn is not None:
            dados = sintetizar_fn(frases, config)
        else:
            dados = _sintetizar_real(frases, config)
        if not _wav_valido(dados):
            raise ErroFala(
                503, "DUKA: Minha voz gerou um "
                "áudio quebrado aqui, Senhor — "
                "não mando fingindo.")
        try:
            _gravar_cache(caminho, dados, agora)
        except Exception:
            pass  # cache e luxo; a fala ja existe
    info["bytes"] = len(dados)
    return dados, info
