# motores_voz.py — Ultron v7.20.9 (base v7.7.8)
# v7.20.9 (Senhor 18/12 08:31, fala picotada):
# Kokoro LEVE fp16 (164 MB, sintese mais rapida)
# no lugar do fp32 de 326 MB; quem ja tem o fp32
# nao baixa de novo. Fallback automatico: Piper
# cortando 2x troca pro Kokoro SE ja instalado
# (nunca baixa sozinho, nunca nuvem sem sim);
# Kokoro/Edge falhando volta pro Piper.
# v7.7.8 (Senhor: "Duas vozes falando — uma
# so"): Edge/Kokoro falam SO pela fila unica
# (fila_voz.py), serializados com o Piper e
# com testes/alertas; processo de sintese/
# player registrado na fila (urgente mata o
# anterior limpo). Troca de motor cala antes.
# v7.7.5 ("Catalogo voz baixar de verdade"):
# fontes oficiais https e tamanhos reais/
# aproximados rotulados (Kokoro: modelos
# 326+28 MB da release oficial + ambiente,
# ~550 MB no total, nao 700; Edge: ambiente
# ~35 MB, voz e nuvem sem arquivo). ThalitaNeural
# saiu do catalogo (servico aposentou; ficou a
# ThalitaMultilingualNeural). Baixar Kokoro
# confere tamanho/sha256 publicado; falha limpa
# parcial e confessa. Desinstalar motor EM USO
# e barrado: troca antes. Fora do catalogo =
# indisponivel com motivo, sem Baixar fingindo.
# v7.6.9 (print do Senhor 13:32 na v7.6.8: Testar
# no Edge -> 'Falhou, Senhor. Voltei ao Piper.',
# com o Piper em uso): causa reproduzida com fake
# — o Edge gera MP3 e o tocador herdado do Piper
# (paplay > aplay > mpv) nao toca MP3 (aplay nunca;
# paplay so com libsndfile novo), entao o teste
# morria no player e a causa era engolida. Agora:
# MP3 toca com ffplay/mpv/mpg123/cvlc/gst-play (ou
# ffmpeg converte pra wav e paplay/aplay tocam);
# edge-tts e DESCOBERTO (venv, venv python -m,
# which, ~/.local/bin, python -m edge_tts) antes
# de dizer que falhou; argumento recusado repete
# sem tom/velocidade; timeout generoso em thread
# (quem chama); falha confessa a causa curta
# (sem internet / sem tocador / nao achei o Edge)
# e testar NAO troca motor nem salva — 'voltei ao
# Piper' saiu do teste (nunca tinha saido dele).
# v7.6.8: teste de candidata com a MESMA frase do
# Piper ('Bom dia, Senhor. Estou à disposição.'),
# tom grave no Edge (--pitch) e velocidade calma
# no Edge/Kokoro. Testar nao troca o motor ativo;
# baixar so com sim explicito na tela (confirmar),
# um por vez, tamanho antes. Kokoro nao tem tom:
# so velocidade (honesto).
# Motores de fala opcionais, leve -> pesado, SO portugues:
# Piper (padrao local) -> Edge TTS (nuvem, desligado) ->
# Kokoro (local, venv isolado) -> XTTS (indisponivel neste
# PC, honesto). Nada baixa/instala sozinho nem vira padrao
# sem clique. Desinstalar remove so a pasta gerenciada em
# motores/. Segredo nunca e falado (frase curta filtrada).

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

PASTA = os.path.dirname(os.path.abspath(__file__))
PASTA_MOTORES = os.path.join(PASTA, "motores")
ARQUIVO_ATIVO = "motor_ativo.json"
# Mesma frase de todas as candidatas (v7.6.8).
FRASE_TESTE = "Bom dia, Senhor. Estou à disposição."
# Tom -> --pitch do Edge (Hz). Normal ja era -8.
_PITCH_EDGE = {"normal": -8, "grave": -18,
               "mordomo": -28}
# Velocidade -> --rate do Edge / speed do Kokoro.
_RATE_EDGE = {"mordomo": -10, "devagar": -20,
              "normal": 0, "rapido": 10}
_SPEED_KOKORO = {"mordomo": 0.92, "devagar": 0.85,
                 "normal": 1.0, "rapido": 1.1}

# Ordem leve -> pesado. Tamanhos aproximados de download/
# disco, mostrados ANTES de baixar.
CATALOGO = (
    {"id": "piper", "rotulo": "Piper", "idioma": "pt-BR",
     "voz": "vozes pt-BR na aba Voz",
     "tamanho_mb": 90, "local": True,
     "impacto": "leve; padrão e reserva",
     "fonte": "https://github.com/rhasspy/piper + "
              "https://huggingface.co/rhasspy/piper-voices",
     "checksum": "sha256 publicado pela fonte, "
                 "conferido ao baixar"},
    {"id": "edge", "rotulo": "Edge TTS", "idioma": "pt-BR",
     "voz": "pt-BR-AntonioNeural",
     "tamanho_mb": 35, "local": False,
     "impacto": "leve no PC; nuvem, texto sai do PC",
     "fonte": "https://pypi.org/project/edge-tts/ "
              "(serviço Microsoft, sem modelo)",
     "checksum": "pip confere o pacote no índice "
                 "oficial"},
    {"id": "kokoro", "rotulo": "Kokoro", "idioma": "pt-BR",
     "voz": "pm_alex (masculina pt-BR)",
     "tamanho_mb": 390, "local": True,
     "impacto": "leve (v7.20.9); modelo fp16 164 MB "
                "+ vozes 28 MB + ambiente; mais "
                "rápido no CPU que o fp32",
     "fonte": "https://github.com/thewh1teagle/"
              "kokoro-onnx/releases",
     "checksum": "tamanho e sha256 publicado "
                 "conferidos ao baixar"},
    {"id": "xtts", "rotulo": "XTTS", "idioma": "pt-BR",
     "voz": "português (indisponível aqui)",
     "tamanho_mb": 4000, "local": True,
     "impacto": "muito pesado; vários GB e RAM",
     "fonte": "https://github.com/coqui-ai/TTS",
     "checksum": ""},
)

# Vozes pt-BR reais dos motores suportados
# (v7.6.9, nomes conferidos: lista edge-tts e
# VOICES do Kokoro-82M; Piper pt-BR oficiais sao
# so Faber/Cadu/Jeff/Edresson, em voz_piper.py).
# Masculinas primeiro (mordomo), femininas depois.
VOZES_EDGE = (
    {"id": "pt-BR-AntonioNeural", "rotulo": "Antonio",
     "genero": "masculina"},
    {"id": "pt-BR-FranciscaNeural",
     "rotulo": "Francisca", "genero": "feminina"},
    # pt-BR-ThalitaNeural foi aposentada pelo
    # servico; a Thalita viva e a multilingual.
    {"id": "pt-BR-ThalitaMultilingualNeural",
     "rotulo": "Thalita Multi", "genero": "feminina"},
)
VOZES_KOKORO = (
    {"id": "pm_alex", "rotulo": "Alex",
     "genero": "masculina"},
    {"id": "pm_santa", "rotulo": "Santa",
     "genero": "masculina"},
    {"id": "pf_dora", "rotulo": "Dora",
     "genero": "feminina"},
)
VOZES_MOTOR = {"edge": VOZES_EDGE,
               "kokoro": VOZES_KOKORO}
ARQUIVO_VOZ_MOTOR = "voz_motor.json"


def vozes_motor(motor):
    return [dict(v) for v in VOZES_MOTOR.get(motor, ())]


def voz_do_motor(motor, pasta_motores=None):
    """Voz escolhida do motor (padrao: 1a, a
    masculina). Persistida em motores/, fora do
    zip; invalida volta pro padrao."""
    vozes = VOZES_MOTOR.get(motor, ())
    if not vozes:
        return ""
    try:
        with open(os.path.join(
                pasta_motores or PASTA_MOTORES,
                ARQUIVO_VOZ_MOTOR),
                encoding="utf-8") as f:
            escolhida = str(
                json.load(f).get(motor) or "")
        if escolhida in [v["id"] for v in vozes]:
            return escolhida
    except Exception:
        pass
    return vozes[0]["id"]


def definir_voz_do_motor(motor, voz,
                         pasta_motores=None):
    vozes = [v["id"] for v in VOZES_MOTOR.get(motor, ())]
    if voz not in vozes:
        return False
    pasta = pasta_motores or PASTA_MOTORES
    try:
        os.makedirs(pasta, exist_ok=True)
        destino = os.path.join(pasta, ARQUIVO_VOZ_MOTOR)
        dados = {}
        try:
            with open(destino, encoding="utf-8") as f:
                dados = json.load(f) or {}
        except Exception:
            dados = {}
        dados[motor] = voz
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


# Fora do catalogo (v7.7.5): conhecido, mas
# INDISPONIVEL aqui com motivo honesto e fonte
# oficial https — sem botao Baixar fingindo.
# Quem baixa de verdade e Piper/Edge/Kokoro
# acima. Peso = no PC do Senhor (A10/8 GB).
CATALOGO_GITHUB = (
    {"id": "mms", "rotulo": "MMS-TTS português",
     "motor": "VITS (Meta MMS)", "pt_br": "português",
     "tamanho_mb": 145, "licenca": "CC-BY-NC 4.0",
     "peso": "leve/médio CPU",
     "fonte": "https://github.com/facebookresearch/fairseq",
     "motivo": "português (não pt-BR), licença "
               "CC-BY-NC e ambiente pesado; fora"},
    {"id": "espeak", "rotulo": "eSpeak NG",
     "motor": "formante (robótica)", "pt_br": "sim",
     "tamanho_mb": 12, "licenca": "GPL-3.0",
     "peso": "levíssimo",
     "fonte": "https://github.com/espeak-ng/espeak-ng",
     "motivo": "voz robótica e instala pelo sistema "
               "(sudo); fora do catálogo"},
    {"id": "sherpa", "rotulo": "sherpa-onnx",
     "motor": "runtime ONNX (Piper/VITS/Kokoro)",
     "pt_br": "pelos modelos", "tamanho_mb": 50,
     "licenca": "Apache-2.0", "peso": "leve CPU",
     "fonte": "https://github.com/k2-fsa/sherpa-onnx",
     "motivo": "é motor, não voz: as vozes dele já "
               "estão no catálogo (Piper/Kokoro)"},
    {"id": "chatterbox", "rotulo": "Chatterbox pt-BR",
     "motor": "clonagem 500M", "pt_br": "sim",
     "tamanho_mb": 2000, "licenca": "MIT",
     "peso": "pesado demais (GPU)",
     "fonte": "https://github.com/resemble-ai/chatterbox",
     "motivo": "pesado e sem manutenção desde 2026"},
    {"id": "xtts2", "rotulo": "Coqui XTTS-v2",
     "motor": "clonagem", "pt_br": "sim",
     "tamanho_mb": 2000, "licenca": "CPML não-comercial",
     "peso": "pesado demais",
     "fonte": "https://github.com/coqui-ai/TTS",
     "motivo": "pesado demais e licença própria"},
    {"id": "f5", "rotulo": "F5-TTS",
     "motor": "clonagem flow-matching",
     "pt_br": "só fine-tune da comunidade",
     "tamanho_mb": 1300,
     "licenca": "código MIT, pesos CC-BY-NC",
     "peso": "pesado demais (GPU)",
     "fonte": "https://github.com/SWivid/F5-TTS",
     "motivo": "pesado demais e pt-BR só em "
               "fine-tune da comunidade"},
    {"id": "bark", "rotulo": "Bark",
     "motor": "generativo", "pt_br": "sim (presets pt)",
     "tamanho_mb": 8000, "licenca": "MIT",
     "peso": "pesado demais",
     "fonte": "https://github.com/suno-ai/bark",
     "motivo": "pesado demais neste PC"},
    {"id": "melo", "rotulo": "MeloTTS",
     "motor": "VITS CPU", "pt_br": "não",
     "tamanho_mb": 200, "licenca": "MIT",
     "peso": "leve CPU",
     "fonte": "https://github.com/myshell-ai/MeloTTS",
     "motivo": "sem português oficial"},
    {"id": "styletts2", "rotulo": "StyleTTS2",
     "motor": "diffusion", "pt_br": "não (inglês)",
     "tamanho_mb": 500, "licenca": "MIT (código)",
     "peso": "pesado (GPU)",
     "fonte": "https://github.com/yl4579/StyleTTS2",
     "motivo": "sem português pronto"},
    {"id": "piper1", "rotulo": "Piper1 (fork OHF)",
     "motor": "fork do Piper", "pt_br": "pelas vozes",
     "tamanho_mb": 90, "licenca": "GPL-3.0",
     "peso": "leve",
     "fonte": "https://github.com/OHF-Voice/piper1-gpl",
     "motivo": "fork do Piper: mesmas vozes já no "
               "catálogo"},
)


def catalogo_github():
    return [dict(m) for m in CATALOGO_GITHUB]


# v7.20.9 Kokoro leve: fp16 (164 MB) no lugar do
# fp32 (326 MB) — mesma release oficial, qualidade
# praticamente igual e sintese mais rapida no CPU,
# que e o que evita picotar neste PC. Quem ja tem
# o fp32 baixado continua usando ele, sem baixar
# de novo.
URL_KOKORO_MODELO = (
    "https://github.com/thewh1teagle/kokoro-onnx/releases/"
    "download/model-files-v1.1/kokoro-v1.0.fp16.onnx")
ARQUIVO_KOKORO_LEVE = "kokoro-v1.0.fp16.onnx"
ARQUIVO_KOKORO_CLASSICO = "kokoro-v1.0.onnx"


def modelo_kokoro(pasta_motores=None):
    """Caminho do modelo Kokoro instalado: leve
    (fp16) primeiro, classico (fp32) se ja tiver.
    None se nenhum. Nao baixa nada."""
    pasta = _pasta_motor("kokoro", pasta_motores)
    for nome in (ARQUIVO_KOKORO_LEVE,
                 ARQUIVO_KOKORO_CLASSICO):
        caminho = os.path.join(pasta, nome)
        if os.path.isfile(caminho):
            return caminho
    return None
URL_KOKORO_VOZES = (
    "https://github.com/thewh1teagle/kokoro-onnx/releases/"
    "download/model-files-v1.1/voices-v1.0.bin")


def catalogo():
    return [dict(m) for m in CATALOGO
            if m["idioma"].startswith("pt")]


def _pasta_motor(motor, pasta_motores=None):
    return os.path.join(pasta_motores or PASTA_MOTORES,
                        motor)


def motor_ativo(pasta_motores=None):
    try:
        with open(os.path.join(
                pasta_motores or PASTA_MOTORES,
                ARQUIVO_ATIVO), encoding="utf-8") as f:
            motor = str(json.load(f).get("motor") or "")
        return motor if motor in (
            "piper", "edge", "kokoro") else "piper"
    except Exception:
        return "piper"


def definir_motor_ativo(motor, pasta_motores=None):
    if motor not in ("piper", "edge", "kokoro"):
        return False
    pasta = pasta_motores or PASTA_MOTORES
    try:
        os.makedirs(pasta, exist_ok=True)
        destino = os.path.join(pasta, ARQUIVO_ATIVO)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"motor": motor}, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


def proximo_fallback(motor_atual, pasta_motores=None,
                     which=None, home=None):
    """Pra quem trocar sozinho quando a fala corta
    (v7.20.9): Piper cortando -> Kokoro leve, mas
    SO se ja estiver instalado (baixar 390 MB sem
    sim, nunca; Edge e nuvem, texto sairia do PC
    sem sim, nunca). Kokoro/Edge falhando ->
    Piper, o padrao local. Sem troca possivel:
    None, e quem chama confessa em vez de fingir."""
    if motor_atual in ("kokoro", "edge"):
        return "piper"
    if instalado("kokoro", pasta_motores,
                 which=which, home=home):
        return "kokoro"
    return None


def _executavel(caminho):
    return bool(caminho) and os.path.isfile(caminho) \
        and os.access(caminho, os.X_OK)


def descobrir_edge(pasta_motores=None, which=None,
                   home=None):
    """Comandos edge-tts ja no PC, melhor primeiro
    (v7.6.9): venv gerenciado, venv via python -m,
    PATH, ~/.local/bin e o python atual via -m.
    So existencia/which/find_spec — nada executa,
    nada baixa. Lista de prefixos de comando."""
    which = which or shutil.which
    home = home or os.path.expanduser("~")
    pasta = _pasta_motor("edge", pasta_motores)
    venv_bin = os.path.join(pasta, "venv", "bin")
    candidatos = []
    exe_venv = os.path.join(venv_bin, "edge-tts")
    if _executavel(exe_venv):
        candidatos.append([exe_venv])
    python_venv = os.path.join(venv_bin, "python")
    if _executavel(python_venv) and (
            os.path.isfile(exe_venv)
            or os.path.isdir(os.path.join(
                pasta, "venv", "lib"))):
        # Script quebrado/sem +x: o modulo do venv
        # ainda pode falar via python -m edge_tts.
        candidatos.append([python_venv, "-m", "edge_tts"])
    achado = which("edge-tts")
    if achado:
        candidatos.append([achado])
    local = os.path.join(home, ".local", "bin",
                         "edge-tts")
    if _executavel(local):
        candidatos.append([local])
    try:
        if importlib.util.find_spec("edge_tts"):
            candidatos.append(
                [sys.executable, "-m", "edge_tts"])
    except Exception:
        pass
    unicos = []
    for cmd in candidatos:
        if cmd not in unicos:
            unicos.append(cmd)
    return unicos


def instalado(motor, pasta_motores=None, which=None,
              home=None):
    if motor == "piper":
        try:
            import voz_piper
            return voz_piper.estado()["pronto"]
        except Exception:
            return False
    if motor == "xtts":
        return False
    pasta = _pasta_motor(motor, pasta_motores)
    if motor == "edge":
        # v7.6.9: descoberto no PC conta como
        # instalado (nada baixa de novo). O
        # instalado.ok sozinho NAO basta mais:
        # era ele que dizia 'instalado' com o venv
        # sumido e o teste morria mudo.
        return bool(descobrir_edge(
            pasta_motores, which=which, home=home))
    if motor == "kokoro":
        return modelo_kokoro(pasta_motores) is not None and \
            os.path.isfile(os.path.join(
                pasta, "voices-v1.0.bin")) and (
            os.path.isdir(os.path.join(pasta, "venv"))
            or os.path.isfile(os.path.join(
                pasta, "instalado.ok")))
    return False


def listar(pasta_motores=None):
    ativo = motor_ativo(pasta_motores)
    itens = []
    for motor in catalogo():
        if motor["id"] in VOZES_MOTOR:
            motor = dict(motor, voz=voz_do_motor(
                motor["id"], pasta_motores))
        itens.append(dict(
            motor,
            instalado=instalado(motor["id"], pasta_motores),
            ativo=(motor["id"] == ativo),
            disponivel=(motor["id"] != "xtts"),
            motivo=("pesado demais e licença própria; "
                    "não instalo neste PC, Senhor."
                    if motor["id"] == "xtts" else "")))
    return itens


def _rodar(cmd, timeout=900, runner=None,
           voz=False):
    if runner is not None:
        return runner(cmd)
    proc = subprocess.Popen(
        cmd, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True)
    if voz:
        # Processo de fala registrado na fila
        # unica: urgente/parar mata este aqui.
        try:
            import fila_voz as _fila_voz
            _fila_voz.obter_fila()\
                .registrar_processo(proc)
        except Exception:
            pass
    try:
        saida, erro = proc.communicate(
            timeout=timeout)
    except subprocess.TimeoutExpired:
        try:
            proc.kill()
            proc.wait(timeout=2)
        except Exception:
            pass
        raise
    finally:
        if voz:
            try:
                import fila_voz as _fila_voz
                _fila_voz.obter_fila()\
                    .limpar_processo(proc)
            except Exception:
                pass
    return proc.returncode, saida, erro


def _criar_venv(pasta, pacote, runner=None, progresso=None,
                cancelado=None):
    venv = os.path.join(pasta, "venv")
    python_venv = os.path.join(venv, "bin", "python")
    if not os.path.isfile(python_venv):
        if progresso:
            progresso(5, "Preparando ambiente isolado...")
        rc, _o, _e = _rodar(
            [sys.executable, "-m", "venv", venv],
            timeout=300, runner=runner)
        if rc != 0:
            return False
    if cancelado is not None and cancelado():
        raise InterruptedError("cancelado")
    if progresso:
        progresso(20, "Instalando %s..." % pacote)
    pacotes = pacote if isinstance(pacote, (list, tuple)) \
        else [pacote]
    rc, _o, _e = _rodar(
        [python_venv, "-m", "pip", "install", "--quiet"]
        + list(pacotes), timeout=1200, runner=runner)
    return rc == 0


def instalar(motor, pasta_motores=None, progresso=None,
             cancelado=None, runner=None, abridor=None,
             tamanhos_minimos=None):
    """Instala so com clique explicito, isolado em
    motores/<motor>/. Devolve (ok, mensagem curta)."""
    if motor == "piper":
        import voz_piper
        return voz_piper.baixar_e_instalar(
            progresso=progresso)
    if motor == "xtts":
        return False, ("XTTS indisponível neste PC, "
                       "Senhor. Pesado demais.")
    if motor not in ("edge", "kokoro"):
        return False, "Motor desconhecido, Senhor."
    if instalado(motor, pasta_motores):
        return True, "Já está instalado, Senhor."
    pasta = _pasta_motor(motor, pasta_motores)
    item = next(m for m in CATALOGO if m["id"] == motor)
    try:
        os.makedirs(pasta, exist_ok=True)
        livre = shutil.disk_usage(pasta).free
        if livre < (item["tamanho_mb"] + 100) * 1024 * 1024:
            return False, "Sem espaço em disco, Senhor."
        pacote = "edge-tts" if motor == "edge" \
            else ["kokoro-onnx", "soundfile"]
        if not _criar_venv(pasta, pacote, runner=runner,
                           progresso=progresso,
                           cancelado=cancelado):
            return False, "Instalação falhou, Senhor."
        if motor == "kokoro":
            import voz_piper
            # Modelo leve oficial fp16: 164 MB; vozes:
            # 28 MB (release model-files-v1.1). Quem
            # ja tem o classico fp32 nao baixa o leve.
            # Arquivo menor que o minimo e resto
            # incompleto: baixa de novo, conferindo
            # tamanho e sha256 publicado; parcial
            # nunca vira "instalado".
            minimos = tamanhos_minimos or (
                140 * 1024 * 1024, 20 * 1024 * 1024)
            classico = os.path.join(
                pasta, ARQUIVO_KOKORO_CLASSICO)
            ja_tem_classico = os.path.isfile(
                classico) and os.path.getsize(
                    classico) >= 300 * 1024 * 1024
            itens = []
            if not ja_tem_classico:
                itens.append(
                    (URL_KOKORO_MODELO,
                     ARQUIVO_KOKORO_LEVE,
                     (40, 90), minimos[0]))
            itens.append(
                (URL_KOKORO_VOZES, "voices-v1.0.bin",
                 (90, 100), minimos[1]))
            for url, nome, faixa, minimo in itens:
                destino = os.path.join(pasta, nome)
                if not os.path.isfile(destino) or \
                        os.path.getsize(destino) < minimo:
                    voz_piper._baixar_arquivo(
                        url, destino, progresso=progresso,
                        faixa=faixa,
                        rotulo="Baixando Kokoro leve...",
                        cancelado=cancelado,
                        abridor=abridor)
            modelo = modelo_kokoro(pasta_motores)
            if modelo is None or os.path.getsize(
                    modelo) < minimos[0]:
                return False, ("Kokoro incompleto, "
                               "Senhor. Nada fingi "
                               "instalado.")
        with open(os.path.join(pasta, "instalado.ok"),
                  "w", encoding="utf-8") as f:
            f.write(motor + "\n")
        if progresso:
            progresso(100, "Pronto.")
        return True, "%s instalado, Senhor." % item["rotulo"]
    except InterruptedError:
        return False, ("Instalação cancelada, Senhor. "
                       "Nada ficou instalado.")
    except Exception as exc:
        # Causa curta (rede/checksum/incompleto)
        # sem fingir instalado; parcial ja limpo
        # pelo _baixar_arquivo.
        causa = str(exc)[:100]
        return False, ("Não instalou, Senhor%s. Nada "
                       "fingi instalado."
                       % (": " + causa if causa else ""))


def desinstalar(motor, pasta_motores=None):
    """Remove so motores/<motor>/ gerenciado.
    Motor EM USO nao desinstala (v7.7.5): troca
    antes, depois desinstala. (ok, msg, bytes)."""
    if motor == "piper":
        return False, ("Piper é o padrão, Senhor. "
                       "Desinstale o modelo na aba "
                       "Modelos."), 0
    if motor == "xtts":
        return False, "Não está instalado, Senhor.", 0
    pasta = _pasta_motor(motor, pasta_motores)
    base = os.path.realpath(pasta_motores or PASTA_MOTORES)
    if not os.path.realpath(pasta).startswith(base + os.sep):
        return False, "Não apago fora da minha pasta, Senhor.", 0
    if motor_ativo(pasta_motores) == motor:
        rotulo = next((m["rotulo"] for m in CATALOGO
                       if m["id"] == motor), motor)
        return False, ("%s está em uso, Senhor. Troca "
                       "pro Piper antes que eu "
                       "desinstalo." % rotulo), 0
    if not os.path.isdir(pasta):
        if motor == "edge" and descobrir_edge(
                pasta_motores):
            return False, (
                "Esse Edge já era do PC, Senhor. "
                "Não apago o que não instalei."), 0
        return False, "Não está instalado, Senhor.", 0
    liberado = 0
    for raiz, _dirs, arquivos in os.walk(pasta):
        for nome in arquivos:
            try:
                liberado += os.path.getsize(
                    os.path.join(raiz, nome))
            except Exception:
                pass
    try:
        shutil.rmtree(pasta)
    except Exception:
        return False, "Não consegui desinstalar, Senhor.", 0
    return True, ("Desinstalado, Senhor. Só o motor "
                  "escolhido saiu."), liberado


# -------------------------------------------------- tocar audio --
# v7.6.9: MP3 (Edge) NAO vai pro paplay/aplay do
# Piper (wav). Tocador que decodifica MP3 primeiro;
# sem nenhum, ffmpeg converte pra wav e ai sim
# paplay/aplay. Sem tocador nenhum: causa curta.
_TOCADORES_MP3 = (
    ("ffplay", ["-nodisp", "-autoexit",
                "-loglevel", "error"]),
    ("mpv", ["--no-video", "--really-quiet",
             "--audio-buffer=2"]),
    ("mpg123", ["-q"]),
    ("mpg321", ["-q"]),
    ("cvlc", ["--play-and-exit", "-q"]),
    ("gst-play-1.0", []),
    ("play", ["-q"]),
)


def comandos_player_mp3(caminho, which=None):
    """Comandos candidatos pra tocar MP3, em ordem.
    Nunca paplay/aplay (nao decodificam MP3)."""
    which = which or shutil.which
    comandos = []
    for nome, args in _TOCADORES_MP3:
        achado = which(nome)
        if achado:
            comandos.append([achado] + list(args)
                            + [caminho])
    return comandos


def _tocar_audio(caminho, player_prefixo=None,
                 runner=None, which=None):
    """(ok, causa_curta). causa vazia se tocou."""
    if player_prefixo:
        rc, _o, _e = _rodar(
            list(player_prefixo) + [caminho],
            timeout=120, runner=runner, voz=True)
        return rc == 0, ("" if rc == 0 else
                         "o tocador falhou")
    if caminho.lower().endswith(".mp3"):
        comandos = comandos_player_mp3(caminho, which)
        for cmd in comandos:
            try:
                rc, _o, _e = _rodar(
                    cmd, timeout=120,
                    runner=runner, voz=True)
            except Exception:
                rc = 1
            if rc == 0:
                return True, ""
        # Sem tocador de MP3 (ou todos falharam):
        # ffmpeg converte pra wav e o player do
        # Piper (paplay/aplay) toca o wav.
        which_fn = which or shutil.which
        ffmpeg = which_fn("ffmpeg")
        if ffmpeg:
            wav = caminho + ".wav"
            try:
                rc, _o, _e = _rodar(
                    [ffmpeg, "-y", "-v", "error",
                     "-i", caminho, wav],
                    timeout=60, runner=runner)
                if rc == 0 and os.path.isfile(wav) \
                        and os.path.getsize(wav) > 44:
                    import voz_piper
                    cmd = voz_piper.comando_player(
                        wav, which=which_fn)
                    if cmd:
                        rc2, _o, _e = _rodar(
                            cmd, timeout=120,
                            runner=runner, voz=True)
                        if rc2 == 0:
                            return True, ""
                        return False, "o tocador falhou"
                    return False, "não achei tocador"
            except Exception:
                pass
            finally:
                try:
                    os.remove(wav)
                except Exception:
                    pass
        if comandos:
            return False, "o tocador de MP3 falhou"
        return False, "não achei tocador de MP3"
    import voz_piper
    cmd = voz_piper.comando_player(
        caminho, which=which or shutil.which)
    if not cmd:
        return False, "não achei tocador"
    rc, _o, _e = _rodar(cmd, timeout=120,
                        runner=runner, voz=True)
    return rc == 0, ("" if rc == 0 else
                     "o tocador falhou")


def _tocar_wav(caminho, player_prefixo=None, runner=None):
    ok, _causa = _tocar_audio(caminho, player_prefixo,
                              runner)
    return ok


def _causa_edge(texto_erro):
    """Stderr do edge-tts -> causa curta e acionavel,
    sem vazar detalhe tecnico nem segredo."""
    erro = str(texto_erro or "").lower()
    if any(p in erro for p in (
            "getaddrinfo", "name resolution",
            "temporary failure", "clientconnector",
            "cannot connect", "connection refused",
            "connection reset", "network is unreachable",
            "ssl", "certificate", "websocket",
            "403", "forbidden", "noaudioreceived",
            "no audio", "timed out", "timeout")):
        return "Edge sem internet ou serviço fora"
    if any(p in erro for p in (
            "no module named", "modulenotfound",
            "no such file", "not found",
            "permission denied")):
        return "não achei o Edge instalado"
    if any(p in erro for p in (
            "pitch", "rate", "invalid", "unrecognized",
            "usage:")):
        return "argumento recusado"
    return "Edge falhou no serviço"


def _args_edge(frase, destino, tom, velocidade,
               com_ajuste=True,
               voz="pt-BR-AntonioNeural",
               entonacao=None):
    # Formato conferido do edge-tts: --rate=-10%
    # --pitch=-8Hz, voz pt-BR do catalogo.
    if voz not in [v["id"] for v in VOZES_EDGE]:
        voz = "pt-BR-AntonioNeural"
    args = ["--voice", voz]
    if com_ajuste:
        _ent = entonacao or {}
        rate = max(-50, min(100, _RATE_EDGE.get(
            velocidade, -10) + int(round(
                (float(_ent.get("velocidade_fator", 1.0))
                 - 1.0) * 100))))
        pitch = max(-30, min(30, _PITCH_EDGE.get(
            tom, -8) + int(round(
                (float(_ent.get("tom_fator", 1.0))
                 - 1.0) * 100))))
        args += ["--rate=%+d%%" % rate,
                 "--pitch=%+dHz" % pitch]
    args += ["--text", frase, "--write-media", destino]
    return args


def falar_detalhado(motor, texto, pasta_motores=None,
                    runner=None, player_prefixo=None,
                    timeout=90, tom="normal",
                    velocidade="mordomo", which=None,
                    home=None, voz=None, entonacao=None):
    """(ok, causa_curta). Frase curta ja filtrada;
    segredo nunca sai. Edge = nuvem, so quando
    ativo ou teste explicito de quem chama."""
    import voz_piper
    frase = voz_piper.frase_curta_para_falar(texto)
    if not frase:
        return False, "frase vazia"
    pasta = _pasta_motor(motor, pasta_motores)
    tmp = None
    try:
        if motor == "edge":
            comandos = descobrir_edge(
                pasta_motores, which=which, home=home)
            if not comandos:
                if runner is None:
                    return False, \
                        "não achei o Edge instalado"
                # Fake de teste sem instalacao real:
                # mantem o caminho classico do venv.
                comandos = [[os.path.join(
                    pasta, "venv", "bin", "edge-tts")]]
            fd, tmp = tempfile.mkstemp(
                prefix="ultron-edge-", suffix=".mp3")
            os.close(fd)
            causa = "Edge falhou no serviço"
            for prefixo in comandos:
                for com_ajuste in (True, False):
                    try:
                        rc, _o, erro = _rodar(
                            list(prefixo) + _args_edge(
                                frase, tmp, tom,
                                velocidade, com_ajuste,
                                entonacao=entonacao,
                                voz=voz or voz_do_motor(
                                    "edge",
                                    pasta_motores)),
                            timeout=timeout,
                            runner=runner, voz=True)
                    except subprocess.TimeoutExpired:
                        return False, \
                            "Edge demorou demais"
                    except Exception:
                        rc, erro = 1, "no such file"
                    if rc == 0 and os.path.isfile(tmp) \
                            and os.path.getsize(tmp) > 200:
                        ok, causa_tocar = _tocar_audio(
                            tmp, player_prefixo, runner,
                            which=which)
                        if ok:
                            return True, ""
                        return False, causa_tocar
                    causa = _causa_edge(erro)
                    if causa == "argumento recusado" \
                            and com_ajuste:
                        continue  # repete sem tom/veloc.
                    break
                if causa not in (
                        "não achei o Edge instalado",):
                    # Rede/servico: outro prefixo nao
                    # resolve; confessa ja, sem loop.
                    break
            if causa == "Edge falhou no serviço" \
                    and os.path.isfile(tmp) \
                    and os.path.getsize(tmp) <= 200:
                causa = "Edge não gerou áudio"
            return False, causa
        if motor == "kokoro":
            python_venv = os.path.join(
                pasta, "venv", "bin", "python")
            if not os.path.isfile(python_venv) \
                    and runner is None:
                return False, "não achei o Kokoro"
            fd, tmp = tempfile.mkstemp(
                prefix="ultron-kokoro-", suffix=".wav")
            os.close(fd)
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
            try:
                rc, _o, _e = _rodar(
                    [python_venv, "-c", script,
                     modelo_kokoro(pasta_motores) or
                     os.path.join(
                         pasta, ARQUIVO_KOKORO_LEVE),
                     os.path.join(pasta, "voices-v1.0.bin"),
                     frase, tmp,
                     "%.2f" % (_SPEED_KOKORO.get(
                         velocidade, 0.92) * float(
                             (entonacao or {}).get(
                                 "velocidade_fator",
                                 1.0))),
                     voz if voz in [v["id"] for v in
                                    VOZES_KOKORO]
                     else voz_do_motor(
                         "kokoro", pasta_motores)],
                    timeout=max(timeout, 180),
                    runner=runner, voz=True)
            except subprocess.TimeoutExpired:
                return False, "Kokoro demorou demais"
            if rc != 0:
                return False, "Kokoro falhou"
            return _tocar_audio(tmp, player_prefixo,
                                runner, which=which)
        return False, "motor desconhecido"
    except Exception:
        return False, "falha interna da voz"
    finally:
        if tmp:
            try:
                os.remove(tmp)
            except Exception:
                pass


def falar(motor, texto, pasta_motores=None, runner=None,
          player_prefixo=None, timeout=90,
          tom="normal", velocidade="mordomo",
          which=None, home=None, voz=None,
          urgente=False, origem="conversa",
          entonacao=None):
    """Compat: True/False, SO pela fila unica
    (v7.7.8: uma voz por vez). Quem chama volta
    ao Piper se o motor ATIVO falhar (teste nao)
    — o fallback tambem entra na fila."""
    import fila_voz as _fila_voz

    def _trabalho(_cancelar):
        ok, _causa = falar_detalhado(
            motor, texto, pasta_motores,
            runner=runner,
            player_prefixo=player_prefixo,
            timeout=timeout, tom=tom,
            velocidade=velocidade, which=which,
            home=home, voz=voz, entonacao=entonacao)
        return ok

    return bool(_fila_voz.obter_fila()
                .executar_e_esperar(
                    _trabalho,
                    origem="%s:%s" % (motor, origem),
                    urgente=urgente))


def testar(motor, pasta_motores=None, runner=None,
           player_prefixo=None, tom="normal",
           velocidade="mordomo", which=None, home=None,
           voz=None):
    """Testar NAO troca o motor ativo nem salva
    (v7.6.9). Falha confessa a causa curta e diz
    quem segue em uso — sem 'voltei ao Piper',
    porque o teste nunca saiu dele."""
    if motor == "xtts":
        return False, "XTTS indisponível neste PC, Senhor."
    if motor == "piper":
        import voz_piper
        if not voz_piper.estado()["pronto"]:
            return False, "Piper não está pronto, Senhor."
        servico = voz_piper.ServicoVoz(
            tom=tom, velocidade=velocidade)
        return bool(servico.falar_frases(
            list(voz_piper.FRASES_TESTE),
            urgente=True, origem="teste")), \
            "Testando, Senhor."
    if not instalado(motor, pasta_motores, which=which,
                     home=home) and runner is None:
        rotulo = "Edge" if motor == "edge" else motor
        return False, (
            "%s não está instalado, Senhor. "
            "Baixa no botão ao lado (~35 MB) se quiser."
            % rotulo if motor == "edge" else
            "Não está instalado, Senhor.")
    import fila_voz as _fila_voz
    # Teste entra na MESMA fila, urgente: corta a
    # fala atual limpo, nunca fala por cima.
    ok, causa = _fila_voz.obter_fila()\
        .executar_e_esperar(
            lambda _c: falar_detalhado(
                motor, FRASE_TESTE, pasta_motores,
                runner=runner,
                player_prefixo=player_prefixo,
                timeout=90, tom=tom,
                velocidade=velocidade, which=which,
                home=home, voz=voz),
            origem="%s:teste" % motor,
            urgente=True)
    if ok:
        return True, "Testando, Senhor. Nada troquei."
    ativo = motor_ativo(pasta_motores)
    segue = {"piper": "Piper", "edge": "Edge",
             "kokoro": "Kokoro"}.get(ativo, "Piper")
    return False, "%s, Senhor. %s segue em uso." % (
        causa[:1].upper() + causa[1:], segue)
