# ouvido_whisper.py — Ultron v7.4.5
# Whisper local opcional (whisper.cpp), idioma pt fixo.
# Nada baixa sozinho, nada de nuvem, audio nunca sai do PC
# e o WAV temporario e apagado. Sem escuta continua: so
# grava poucos segundos apos clique explicito em Testar.

import json
import os
import shutil
import subprocess
import tarfile
import tempfile

PASTA = os.path.dirname(os.path.abspath(__file__))
PASTA_OUVIDO = os.path.join(PASTA, "ouvido")
ARQUIVO_ESTADO = "whisper_estado.json"
IDIOMA = "pt"

URL_BINARIO = (
    "https://github.com/ggml-org/whisper.cpp/releases/"
    "download/v1.9.1/whisper-bin-ubuntu-x64.tar.gz")
_BASE_MODELO = (
    "https://huggingface.co/ggerganov/whisper.cpp/resolve/"
    "main/")

CATALOGO = (
    {"id": "tiny", "rotulo": "Whisper tiny",
     "arquivo": "ggml-tiny.bin", "tamanho_mb": 78,
     "nota": "leve; português mais fraco",
     "url": _BASE_MODELO + "ggml-tiny.bin"},
    {"id": "base", "rotulo": "Whisper base",
     "arquivo": "ggml-base.bin", "tamanho_mb": 148,
     "nota": "recomendado pro português",
     "url": _BASE_MODELO + "ggml-base.bin"},
)


def catalogo():
    return [dict(m, idioma=IDIOMA) for m in CATALOGO]


def _item(modelo):
    for item in CATALOGO:
        if item["id"] == modelo:
            return item
    return None


def _caminho_estado(pasta_ouvido=None):
    return os.path.join(pasta_ouvido or PASTA_OUVIDO,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_ouvido=None):
    try:
        with open(_caminho_estado(pasta_ouvido),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_estado(estado, pasta_ouvido=None):
    pasta = pasta_ouvido or PASTA_OUVIDO
    try:
        os.makedirs(pasta, exist_ok=True)
        destino = _caminho_estado(pasta)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


def _executavel(caminho):
    return bool(caminho) and os.path.isfile(caminho) \
        and os.access(caminho, os.X_OK)


def achar_binario(pasta_ouvido=None, home=None, which=None):
    """(caminho, gerenciado). Reconhece whisper-cli ja
    existente; externo nunca e apagado."""
    pasta_ouvido = pasta_ouvido or PASTA_OUVIDO
    home = home or os.path.expanduser("~")
    which = which or shutil.which
    candidatos = [
        os.path.join(pasta_ouvido, "whisper-cli"),
        os.path.join(pasta_ouvido, "bin", "whisper-cli"),
        os.path.join(home, ".local", "bin", "whisper-cli"),
        "/usr/local/bin/whisper-cli",
        "/usr/bin/whisper-cli",
        which("whisper-cli"),
    ]
    for caminho in candidatos:
        if _executavel(caminho):
            gerenciado = os.path.realpath(
                caminho).startswith(
                    os.path.realpath(pasta_ouvido) + os.sep)
            return caminho, gerenciado
    return "", False


def achar_modelo(modelo, pasta_ouvido=None, home=None):
    item = _item(modelo)
    if item is None:
        return "", False
    pasta_ouvido = pasta_ouvido or PASTA_OUVIDO
    home = home or os.path.expanduser("~")
    for pasta in (pasta_ouvido, PASTA,
                  os.path.join(home, ".cache", "whisper"),
                  os.path.join(home, "whisper"),
                  home):
        caminho = os.path.join(pasta, item["arquivo"])
        try:
            if os.path.isfile(caminho) and \
                    os.path.getsize(caminho) > 1024 * 1024:
                gerenciado = os.path.realpath(
                    caminho).startswith(
                        os.path.realpath(pasta_ouvido)
                        + os.sep)
                return caminho, gerenciado
        except Exception:
            pass
    return "", False


def listar(pasta_ouvido=None, home=None, which=None):
    estado = carregar_estado(pasta_ouvido)
    ativo = estado.get("modelo_ativo") or ""
    ligado = bool(estado.get("ligado"))
    binario, bin_gerenciado = achar_binario(
        pasta_ouvido, home, which)
    itens = []
    for item in catalogo():
        caminho, gerenciado = achar_modelo(
            item["id"], pasta_ouvido, home)
        itens.append(dict(
            item, caminho=caminho,
            instalado=bool(caminho and binario),
            modelo_instalado=bool(caminho),
            binario_instalado=bool(binario),
            gerenciado=gerenciado,
            externo=bool(caminho) and not gerenciado,
            ativo=(item["id"] == ativo and ligado)))
    return itens


def definir_ativo(modelo, ligado=True, pasta_ouvido=None):
    if modelo not in ("tiny", "base"):
        return False
    estado = carregar_estado(pasta_ouvido)
    estado["modelo_ativo"] = modelo
    estado["ligado"] = bool(ligado)
    estado["idioma"] = IDIOMA
    return _salvar_estado(estado, pasta_ouvido)


def _extrair_tar_seguro(caminho_tar, destino):
    destino_real = os.path.realpath(destino)
    with tarfile.open(caminho_tar, "r:gz") as tar:
        for membro in tar.getmembers():
            nome = membro.name.replace("\\", "/")
            if nome.startswith("/") or \
                    ".." in nome.split("/"):
                raise ValueError("arquivo estranho")
            alvo = os.path.realpath(
                os.path.join(destino_real, nome))
            if alvo != destino_real and not alvo.startswith(
                    destino_real + os.sep):
                raise ValueError("arquivo fora da pasta")
            if membro.isdir():
                os.makedirs(alvo, exist_ok=True)
            elif membro.isfile():
                os.makedirs(os.path.dirname(alvo),
                            exist_ok=True)
                origem = tar.extractfile(membro)
                if origem is None:
                    continue
                with origem, open(alvo, "wb") as saida:
                    shutil.copyfileobj(origem, saida)
                if membro.mode & 0o111:
                    os.chmod(alvo, 0o755)


def baixar(modelo, pasta_ouvido=None, progresso=None,
           cancelado=None, abridor=None,
           tamanho_minimo=10 * 1024 * 1024):
    """Baixa binario (se faltar) + modelo pra ouvido/.
    Nao sobrescreve existente, nao ativa sozinho."""
    item = _item(modelo)
    if item is None:
        return False, "Modelo fora do catálogo, Senhor."
    pasta_ouvido = pasta_ouvido or PASTA_OUVIDO
    binario, _g = achar_binario(pasta_ouvido)
    caminho_modelo, _g2 = achar_modelo(modelo, pasta_ouvido)
    if binario and caminho_modelo:
        return True, "Já está no PC, Senhor. Não baixei de novo."
    try:
        import voz_piper
        os.makedirs(pasta_ouvido, exist_ok=True)
        livre = shutil.disk_usage(pasta_ouvido).free
        precisa = item["tamanho_mb"] + 60
        if livre < precisa * 1024 * 1024:
            return False, "Sem espaço em disco, Senhor."
        if not binario:
            tar_tmp = os.path.join(
                pasta_ouvido, "whisper-bin.tar.gz")
            voz_piper._baixar_arquivo(
                URL_BINARIO, tar_tmp, progresso=progresso,
                faixa=(0, 25), rotulo="Baixando ouvido...",
                cancelado=cancelado, abridor=abridor)
            _extrair_tar_seguro(tar_tmp, pasta_ouvido)
            try:
                os.remove(tar_tmp)
            except Exception:
                pass
            # O pacote pode trazer o binario em subpasta:
            # promove o whisper-cli achado pra raiz gerenciada.
            achado, _g = achar_binario(pasta_ouvido)
            if not achado:
                for raiz, _dirs, arquivos in os.walk(
                        pasta_ouvido):
                    if "whisper-cli" in arquivos:
                        origem = os.path.join(
                            raiz, "whisper-cli")
                        destino = os.path.join(
                            pasta_ouvido, "whisper-cli")
                        if os.path.realpath(origem) != \
                                os.path.realpath(destino):
                            shutil.copyfile(origem, destino)
                        os.chmod(destino, 0o755)
                        achado = destino
                        break
            if not achado:
                return False, "Ouvido incompleto, Senhor."
            os.chmod(achado, 0o755)
        if not caminho_modelo:
            destino = os.path.join(pasta_ouvido,
                                   item["arquivo"])
            voz_piper._baixar_arquivo(
                item["url"], destino, progresso=progresso,
                faixa=(25, 100), rotulo="Baixando ouvido...",
                cancelado=cancelado, abridor=abridor)
            if os.path.getsize(destino) < tamanho_minimo:
                raise ValueError("modelo incompleto")
        if progresso:
            progresso(100, "Ouvido pronto.")
        return True, "%s baixado, Senhor." % item["rotulo"]
    except InterruptedError:
        return False, "Download cancelado, Senhor."
    except Exception:
        return False, "Download falhou, Senhor."


def desinstalar(modelo, pasta_ouvido=None, home=None):
    """Remove so o modelo gerenciado em ouvido/. Binario
    compartilhado fica pros outros modelos. Externo e
    protegido. (ok, msg, bytes)."""
    pasta_ouvido = pasta_ouvido or PASTA_OUVIDO
    caminho, gerenciado = achar_modelo(
        modelo, pasta_ouvido, home)
    if not caminho:
        return False, "Não está instalado, Senhor.", 0
    if not gerenciado:
        return False, ("Esse modelo está fora da minha "
                       "pasta, Senhor. Não apago."), 0
    liberado = 0
    try:
        liberado = os.path.getsize(caminho)
        os.remove(caminho)
    except Exception:
        return False, "Não consegui desinstalar, Senhor.", 0
    estado = carregar_estado(pasta_ouvido)
    if estado.get("modelo_ativo") == modelo:
        estado["ligado"] = False
        _salvar_estado(estado, pasta_ouvido)
    return True, "Desinstalado, Senhor.", liberado


def comando_gravar(caminho_wav, segundos=4, which=None):
    which = which or shutil.which
    if which("parecord"):
        return ["parecord", "--file-format=wav",
                "--rate=16000", "--channels=1",
                "--format=s16le", caminho_wav]
    if which("arecord"):
        return ["arecord", "-q", "-f", "S16_LE",
                "-r", "16000", "-c", "1",
                "-d", str(int(segundos)), caminho_wav]
    return None


def comando_transcrever(binario, modelo, caminho_wav):
    return [binario, "-m", modelo, "-f", caminho_wav,
            "-l", IDIOMA, "-nt", "-np"]


def testar_ouvido(modelo="base", pasta_ouvido=None,
                  segundos=4, runner=None, gravador=None,
                  transcritor=None, which=None):
    """Grava poucos segundos (so apos clique), transcreve
    local em pt, apaga o WAV. (ok, texto_ou_erro).
    runner/gravador/transcritor injetaveis pros testes:
    zero rede sempre."""
    pasta_ouvido = pasta_ouvido or PASTA_OUVIDO
    binario, _g = achar_binario(pasta_ouvido, which=which)
    caminho_modelo, _g2 = achar_modelo(modelo, pasta_ouvido)
    if not binario or not caminho_modelo:
        return False, "Ouvido não instalado, Senhor."
    wav = None
    try:
        fd, wav = tempfile.mkstemp(
            prefix="ultron-ouvido-", suffix=".wav")
        os.close(fd)
        if gravador is not None:
            ok = gravador(wav, segundos)
            if not ok:
                return False, "Microfone não respondeu, Senhor."
        else:
            cmd = comando_gravar(wav, segundos, which)
            if not cmd:
                return False, "Sem microfone aqui, Senhor."
            if runner is not None:
                rc, _o, _e = runner(cmd, segundos)
            elif cmd[0] == "parecord":
                proc = subprocess.Popen(
                    cmd, stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL)
                try:
                    proc.wait(timeout=int(segundos))
                except subprocess.TimeoutExpired:
                    proc.terminate()
                    try:
                        proc.wait(timeout=3)
                    except Exception:
                        proc.kill()
                rc = 0 if os.path.isfile(wav) and \
                    os.path.getsize(wav) > 1000 else 1
            else:
                proc = subprocess.run(
                    cmd, capture_output=True, text=True,
                    timeout=int(segundos) + 10)
                rc = proc.returncode
            if rc != 0:
                return False, "Microfone não respondeu, Senhor."
        if transcritor is not None:
            texto = transcritor(binario, caminho_modelo, wav)
        else:
            cmd = comando_transcrever(
                binario, caminho_modelo, wav)
            if runner is not None:
                rc, saida, _e = runner(cmd, 120)
            else:
                proc = subprocess.run(
                    cmd, capture_output=True, text=True,
                    timeout=180)
                rc, saida = proc.returncode, proc.stdout
            if rc != 0:
                return False, "Não entendi, Senhor."
            texto = " ".join(
                str(saida or "").split()).strip()
        texto = " ".join(str(texto or "").split()).strip()
        if not texto:
            return False, "Não ouvi nada, Senhor."
        return True, texto[:200]
    except Exception:
        return False, "Ouvido tropeçou, Senhor."
    finally:
        if wav:
            try:
                os.remove(wav)
            except Exception:
                pass
