# voz_piper.py — Ultron v7.18.0
# v7.18.0: entonacao por clima (brincalhao vivo,
# serio calmo) sobre tom/velocidade escolhidos.
# v7.8.5 (Senhor, print 19:31: 'varias vozes
# indisponiveis' poluindo a pagina 5 de 7 do
# Catalogo): indisponivel nasce ESCONDIDA no
# Catalogo (interruptor 'Mostrar indisponiveis'
# desligado por padrao, escolha em
# voz/voz_estado.json fora do zip, estado antigo
# sem o campo = desligado). Filtro/contagem/
# paginacao puros aqui: instalada/testavel
# primeiro, baixavel de verdade depois,
# indisponivel por ultimo e so se ele ligar —
# com o motivo honesto e SEM Baixar fingindo.
# Comando local 'mostra/esconde vozes
# indisponiveis' (+parafrases/typos, negacao
# respeitada, conversa comum nao vira ordem).
# v7.8.2 (Senhor: "Manda o Ultron baixar as 3
# vozes pt-BR oficiais pra eu testar"): Faber,
# Cadu e Jeff medium (~63 MB cada, par .onnx +
# .onnx.json) da fonte oficial Hugging Face
# rhasspy/piper-voices v1.0.0, uma por vez, com
# progresso/tamanho, pulando a ja instalada e
# valida (par quebrado na pasta voz/ baixa de
# novo; externo nao sobrescreve), checksum da
# fonte + JSON Piper + idioma conferidos antes
# de entrar. Nao troca a voz atual: Testar na
# lista fala a mesma frase curta; Usar e dele.
# Comando local pede o sim com o total que falta.
# v7.8.1 (Senhor: "Poe la na aba voz pra eu
# adicionar manualmente e peca os dois arquivos
# ele verifica e ve se pode usar"): voz manual
# Piper com os DOIS arquivos dele (.onnx +
# .onnx.json, mesmo nome-base): valida extensao/
# base/tamanho/JSON do Piper/idioma (nao-pt
# detectavel recusa; sem sinal, nao inventa),
# TESTA falando frase curta pela fila unica com
# o Piper existente e SO salva (copia pra
# voz/manuais/, fora do zip, sobrevive a update)
# se o teste passar. Falha nao salva voz quebrada
# nem apaga existente. Manual aparece em
# Mordomo/Modelos/Catalogo com Testar/Usar/
# Remover (remover so manual; em uso protege).
# Comando local "adicionar voz manualmente" abre
# a aba/guia; aprovado no Telegram barrado.
# v7.7.8 (Senhor: "Duas vozes falando — uma
# so"): TODA fala do Piper passa pela fila
# unica (fila_voz.py), serializada com Edge/
# Kokoro/testes/alertas. Instancia nova de
# teste nao fala mais por cima da conversa.
# Urgente interrompe limpo; normal espera.
# v7.7.5 (ordem do Senhor: "Catalogo voz baixar
# de verdade"): o catalogo baixa de verdade, so
# de fonte oficial https (Hugging Face rhasspy/
# piper-voices, tag v1.0.0), com tamanho mostrado
# antes e sim explicito. Download confere o
# tamanho (Content-Length) e o sha256 que a
# fonte publica no cabecalho (x-linked-etag do
# Hugging Face); checksum errado/incompleto
# apaga o parcial e confessa, nunca finge
# instalada. Os dois arquivos (.onnx + .json)
# so entram juntos, depois de conferidos.
# Desinstalar a voz EM USO e barrado: troca
# antes, depois desinstala. Comando local por
# nome ("baixa/testa/usa/desinstala a voz X",
# parafrases/typos, ambiguo pergunta) sem
# cerebro; baixar/desinstalar por chat pede o
# sim com o tamanho. Nada baixa sozinho.
# v7.6.8 (reel do Jarvis que o Senhor mandou: 'eu
# queria a voz'; escolha dele: testar vozes e
# escolher): candidatas mordomo grave em portugues
# (Piper pt-BR primeiro; Edge/Kokoro so se ja houver
# suporte, com peso/aviso), MESMA frase de teste pra
# todas, testar nao troca nem salva, 'Usar esta' so
# entao salva, ativa + ultima testada guardadas.
# Ajustes finos leves: tom grave (re-amostragem do
# wav, sem biblioteca nova), velocidade calma e
# pausa entre frases — testar antes de salvar e
# voltar ao padrao. Comando local com parafrases/
# typos: 'testa a voz', 'testa outra voz', 'voz mais
# grave', 'voz mais calma', 'usa essa voz'. Voz
# exata do filme/reel nao existe: e timbre mordomo
# grave em portugues, honesto. Piper/vozes ja no PC
# sao descobertos antes de qualquer download; sem
# sim explicito, zero download (tela confirma).
# v7.3.8 (Carlos ja tinha Piper no PC e a tela Voz
# mandou baixar): reconhece Piper e voz pt-BR ja
# existentes no sistema ANTES de mandar baixar —
# binario no PATH, ~/.local/bin, ~/piper, /usr/local/bin,
# pasta voz/ e modulo pip (python -m piper); modelo
# .onnx pt_BR em ~/ , ~/.local/share, ~/piper e pasta
# do Ultron. Achou, usa; so baixa o que falta, dizendo
# o que.
# v7.3.6 (pedido do Carlos): voz LIGADA por padrao,
# grave e calma tipo mordomo (pt_BR-faber-medium e a
# masculina grave do catalogo pt do Piper; sem sotaque
# britanico real em portugues — ritmo 'mordomo' um
# pouco mais lento, length_scale 1.12, sem distorcer).
# Fala frase CURTA: resposta longa vira 1 frase ou
# 'Te respondi na tela, Senhor.' Nunca codigo/URL/
# caminho/selo/lista. Falha confessa curto 1x.
# Voz leve com Piper (pedido do Carlos em 2026-12-13, depois
# do reel do VoiceStudio: clonagem de voz ficou de lado por
# ser pesada demais pro PC dele — AMD A10 + GT 730 + 8 GB).
# O Piper e um TTS local, so CPU, rapido, com voz pt-BR
# pronta (pt_BR-faber-medium). NAO e a voz do Carlos clonada.
#
# O binario do Piper e o modelo da voz NAO vao no zip (leve):
# ficam na pasta voz/ dentro da pasta do Ultron, baixados SO
# com o clique dele em Configuracoes > Voz. Download oficial:
# - Piper: github.com/rhasspy/piper, release 2023.11.14-2,
#   piper_linux_x86_64.tar.gz (conferido em 2026-12-13).
# - Voz: huggingface.co/rhasspy/piper-voices, tag v1.0.0,
#   pt/pt_BR/faber/medium/pt_BR-faber-medium.onnx (+ .json),
#   uns 61 MB (conferido em 2026-12-13).
# Nada e instalado no sistema, nada de sudo: so arquivos na
# pasta voz/ do proprio Ultron. A pasta voz/ sobrevive a
# atualizacao por zip (o atualizador so troca arquivos do
# pacote e o backup so copia .py).
#
# Este modulo e logica + servico em thread, sem Qt: quem
# desenha e o config_voz.py, quem chama e o entalho.py.
# Falar nunca trava a tela: sintetiza e toca em subprocesso,
# frase por frase, e para na hora quando ele manda calar,
# manda mensagem nova ou desliga a voz.
#
# Segredo nunca e falado: frase com cara de senha/chave/
# token/documento/cartao e pulada (mesmo filtro anti-segredo
# da percepcao de tela). Markdown, emoji e link nao sao
# lidos. Texto gigante nao e lido inteiro: fala o comeco e
# avisa que o resto esta escrito na Conversa.
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import tarfile
import sys
import tempfile
import time
import threading
import unicodedata
import urllib.request

PASTA = os.path.dirname(os.path.abspath(__file__))
PASTA_VOZ = os.path.join(PASTA, "voz")

NOME_VOZ = "pt_BR-faber-medium"
URL_PIPER = (
    "https://github.com/rhasspy/piper/releases/download/"
    "2023.11.14-2/piper_linux_x86_64.tar.gz")
_BASE_VOZ = (
    "https://huggingface.co/rhasspy/piper-voices/resolve/"
    "v1.0.0/pt/pt_BR/faber/medium/")
URL_VOZ_ONNX = _BASE_VOZ + NOME_VOZ + ".onnx"
URL_VOZ_JSON = _BASE_VOZ + NOME_VOZ + ".onnx.json"

# Velocidade = length_scale do Piper (maior = mais devagar).
# "mordomo" = grave/calmo padrao da v7.3.6.
VELOCIDADES = {"mordomo": 1.12, "devagar": 1.25,
               "normal": 1.0, "rapido": 0.85}
VELOCIDADE_PADRAO = "mordomo"
VOLUME_PADRAO = 90

# Teto de caracteres falados por resposta. Briefing da manha
# ganha teto maior (sao itens curtos, ele pediu pra ouvir).
LIMITE_PADRAO = 600
LIMITE_BRIEFING = 1400
FRASE_FINAL_TRUNCADO = (
    "O resto está escrito na Conversa, Senhor.")

# v7.6.8: MESMA frase curta de mordomo pra testar
# TODAS as candidatas (comparacao justa). Em duas
# frases pra pausa entre elas aparecer no teste.
FRASE_TESTE = "Bom dia, Senhor. Estou à disposição."
FRASES_TESTE = ("Bom dia, Senhor.",
                "Estou à disposição.")

# Ajustes finos (v7.6.8), limites seguros pra nao
# ficar robotico/inaudivel. Tom = fator de altura
# aplicado re-amostrando o wav do Piper (stdlib,
# leve): menor = mais grave e um pouco mais longo.
TONS = {"normal": 1.0, "grave": 0.94, "mordomo": 0.88}
TOM_PADRAO = "normal"
ORDEM_TONS = ("normal", "grave", "mordomo")
# Pausa entre frases faladas (segundos).
PAUSAS = {"curta": 0.15, "mordomo": 0.45, "longa": 0.8}
PAUSA_PADRAO = "curta"
ORDEM_PAUSAS = ("curta", "mordomo", "longa")
ARQUIVO_ESTADO_VOZ = "voz_estado.json"

# Voz manual (v7.8.1): par .onnx + .onnx.json que
# o Senhor escolhe na aba Voz. Copia salva em
# voz/manuais/ + registro voz/vozes_manuais.json
# (so metadado): fora do zip, o atualizador nao
# toca e sobrevive a restart/update.
PASTA_VOZES_MANUAIS = "manuais"
ARQUIVO_VOZES_MANUAIS = "vozes_manuais.json"
# Tamanho razoavel: modelo Piper de verdade tem
# MBs (low ~20 MB, medium ~63 MB); minúsculo e
# arquivo incompleto/errado, absurdo nao e voz.
TAMANHO_MANUAL_MIN = 1 * 1024 * 1024
TAMANHO_MANUAL_MAX = 500 * 1024 * 1024
TAMANHO_MANUAL_JSON_MAX = 5 * 1024 * 1024


def normalizar_velocidade(velocidade):
    v = str(velocidade or "").strip().lower()
    v = "".join(c for c in unicodedata.normalize("NFKD", v)
                if not unicodedata.combining(c))
    return v if v in VELOCIDADES else VELOCIDADE_PADRAO


def normalizar_tom(tom):
    t = _sem_acento(str(tom or "")).strip().lower()
    return t if t in TONS else TOM_PADRAO


def normalizar_pausa(pausa):
    t = _sem_acento(str(pausa or "")).strip().lower()
    return t if t in PAUSAS else PAUSA_PADRAO


def normalizar_volume(volume):
    try:
        return max(0, min(100, int(volume)))
    except Exception:
        return VOLUME_PADRAO


# ---------------------------------------------------------- caminhos --
# Vozes pt-BR conhecidas, na ordem de preferencia (faber
# = masculina grave, a escolhida; as outras servem se
# ele ja tiver uma delas no PC).
VOZES_PT_BR = (
    "pt_BR-faber-medium", "pt_BR-cadu-medium",
    "pt_BR-jeff-medium", "pt_BR-edresson-low",
    "pt_BR-faber-low",
)


def _executavel(caminho):
    return bool(caminho) and os.path.isfile(caminho) \
        and os.access(caminho, os.X_OK)


def _candidatos_binario(pasta_voz, home):
    candidatos = [
        os.path.join(pasta_voz, "piper", "piper"),
        os.path.join(pasta_voz, "piper"),
        os.path.join(PASTA, "piper", "piper"),
        os.path.join(home, ".local", "bin", "piper"),
        os.path.join(home, "piper", "piper"),
        os.path.join(home, "piper"),
        "/usr/local/bin/piper",
        "/usr/bin/piper",
    ]
    try:
        import site
        candidatos.insert(3, os.path.join(
            site.getuserbase(), "bin", "piper"))
    except Exception:
        pass
    return candidatos


def _pastas_modelo(pasta_voz, home):
    return [
        pasta_voz,
        PASTA,
        os.path.join(home, "piper"),
        os.path.join(home, ".local", "share", "piper"),
        os.path.join(home, ".local", "share",
                     "piper-voices"),
        os.path.join(home, ".local", "share",
                     "piper-tts"),
        os.path.join(home, ".cache", "piper"),
        home,
        "/usr/local/share/piper-voices",
        "/usr/share/piper-voices",
    ]


def _modelo_valido(caminho):
    try:
        return os.path.isfile(caminho) and \
            os.path.getsize(caminho) > 1024 * 1024 and \
            os.path.isfile(caminho + ".json")
    except Exception:
        return False


def _achar_modelo(pasta_voz, home):
    """Modelo pt_BR ja existente no PC, ou ''. Prefere a
    faber (grave); aceita outra pt_BR que ele ja tenha.
    So pastas conhecidas, sem varrer o disco."""
    pastas = _pastas_modelo(pasta_voz, home)
    for nome in VOZES_PT_BR:
        for pasta in pastas:
            caminho = os.path.join(pasta, nome + ".onnx")
            if _modelo_valido(caminho):
                return caminho
    # Qualquer outra voz pt_BR nas pastas pequenas
    # (na home so o nivel de cima, pra ficar leve).
    for pasta in pastas:
        try:
            achados = sorted(glob.glob(
                os.path.join(pasta, "pt_BR-*.onnx")))
            achados += sorted(glob.glob(os.path.join(
                pasta, "*", "pt_BR-*.onnx")))
        except Exception:
            achados = []
        for caminho in achados:
            if _modelo_valido(caminho):
                return caminho
    # Ultimo recurso (v7.8.1): voz manual que ele
    # adicionou e testou, mesmo sem prefixo pt_BR
    # no nome. Catalogo/pt_BR descoberto vem antes.
    for item in vozes_manuais(pasta_voz):
        if _modelo_valido(item["caminho"]):
            return item["caminho"]
    return ""


def _descobrir(pasta_voz=None, home=None, which=None,
               verificar_modulo=True):
    """Piper + voz: primeiro o que ja existe no PC dele,
    depois a pasta voz/ do Ultron. Nada baixa aqui."""
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    which = which or shutil.which
    comando = None
    binario = ""
    origem = ""
    do_path = which("piper")
    for candidato in _candidatos_binario(pasta_voz, home):
        if _executavel(candidato):
            binario = candidato
            comando = [candidato]
            origem = ("ultron" if candidato.startswith(
                pasta_voz) else "sistema")
            break
    if comando is None and _executavel(do_path):
        binario = do_path
        comando = [do_path]
        origem = "sistema"
    if comando is None and verificar_modulo:
        # Piper via pip --user: python -m piper.
        try:
            import importlib.util
            if importlib.util.find_spec("piper"):
                binario = sys.executable
                comando = [sys.executable, "-m", "piper"]
                origem = "sistema"
        except Exception:
            pass
    modelo = ""
    ativo = modelo_ativo_nome(pasta_voz)
    if ativo:
        modelo = _achar_modelo_nome(ativo, pasta_voz, home)
    if not modelo:
        modelo = _achar_modelo(pasta_voz, home)
    return {
        "pasta_voz": pasta_voz,
        "comando": comando,
        "binario": binario or os.path.join(
            pasta_voz, "piper", "piper"),
        "origem": origem,
        "modelo": modelo or os.path.join(
            pasta_voz, NOME_VOZ + ".onnx"),
        "modelo_achado": modelo,
    }


def caminho_binario(pasta_voz=None):
    """Piper achado (sistema ou voz/) ou o caminho local
    onde ele ficaria se baixar."""
    return _descobrir(pasta_voz)["binario"]


def caminho_modelo(pasta_voz=None):
    achado = _descobrir(pasta_voz)["modelo_achado"]
    return achado or os.path.join(
        pasta_voz or PASTA_VOZ, NOME_VOZ + ".onnx")


def caminho_modelo_json(pasta_voz=None):
    return caminho_modelo(pasta_voz) + ".json"


_cache_estado = {}


def invalidar_cache_estado():
    _cache_estado.clear()


def estado(pasta_voz=None, home=None, which=None,
           verificar_modulo=True):
    """Estado honesto da voz, sem baixar nada. Reconhece
    o Piper/voz que ele ja tem no PC (v7.3.8). Cache de
    5 s pra nao varrer pasta a cada frase falada."""
    chave = (pasta_voz or PASTA_VOZ,
             home or os.path.expanduser("~"),
             which is None, verificar_modulo)
    agora = time.time()
    guardado = _cache_estado.get(chave)
    if guardado and agora - guardado[0] < 5.0:
        return dict(guardado[1])
    desc = _descobrir(pasta_voz, home=home, which=which,
                      verificar_modulo=verificar_modulo)
    tem_piper = desc["comando"] is not None
    tem_voz = bool(desc["modelo_achado"])
    falta = []
    if not tem_piper:
        falta.append("piper")
    if not tem_voz:
        falta.append("voz")
    resultado = {
        "piper": bool(tem_piper),
        "voz": bool(tem_voz),
        "pronto": bool(tem_piper and tem_voz),
        "binario": desc["binario"],
        "comando": desc["comando"],
        "origem": desc["origem"],
        "modelo": desc["modelo"],
        "modelo_nome": os.path.basename(
            desc["modelo"]).replace(".onnx", ""),
        "falta": falta,
        "pasta_voz": desc["pasta_voz"],
    }
    _cache_estado[chave] = (agora, dict(resultado))
    return resultado


def texto_estado_voz(est=None, pasta_voz=None):
    """Frase curta do estado pra tela/chat."""
    est = est or estado(pasta_voz)
    if est["pronto"]:
        if est.get("origem") == "sistema":
            return ("Piper achado no seu PC, Senhor. "
                    "Voz pronta.")
        return "Voz pronta, Senhor."
    return texto_falta(pasta_voz, est=est)


def texto_falta(pasta_voz=None, est=None):
    """Diz SO o que realmente falta baixar (v7.3.8)."""
    est = est or estado(pasta_voz)
    falta = est.get("falta") or []
    if falta == ["voz"]:
        return ("Piper achado no seu PC, Senhor. Falta "
                "só a voz em português: aba Ultron "
                "→ Voz → Baixar.")
    if falta == ["piper"]:
        return ("Voz em português achada, Senhor. "
                "Falta só o programa Piper: aba "
                "Ultron → Voz → Baixar.")
    return ("Falta o Piper e a voz em português, "
            "Senhor. Aba Ultron → Voz → Baixar.")


# ------------------------------------------------- texto pra falar --
def _sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize(
            "NFKD", str(texto or ""))
        if not unicodedata.combining(c))


def limpar_texto_fala(texto):
    """Tira o que nao se le em voz alta: markdown, emoji,
    link, codigo, simbolo decorativo. Mantem as palavras."""
    t = str(texto or "")
    # Bloco de codigo nao se le.
    t = re.sub(r"```.*?```", " ", t, flags=re.DOTALL)
    # Imagem markdown some; link vira o rotulo.
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    # URL crua nao se le.
    t = re.sub(r"https?://\S+|www\.\S+", " ", t)
    # Codigo inline: fica a palavra, sem crase.
    t = t.replace("`", "")
    # Negrito/italico/titulo/citacao markdown.
    t = re.sub(r"(\*\*|__)(.+?)\1", r"\2", t)
    t = re.sub(r"(?<!\w)[*_]([^*_]+)[*_](?!\w)", r"\1", t)
    t = re.sub(r"(?m)^\s{0,3}#{1,6}\s*", "", t)
    t = re.sub(r"(?m)^\s*>\s?", "", t)
    # Marcador de lista vira pausa de frase.
    t = re.sub(r"(?m)^\s*(?:[-*+]|\d+[.)])\s+", ". ", t)
    t = t.replace("•", ". ")
    # Hora HH:MM se le como hora, nao como numero solto.
    def _hora(m):
        h, minuto = int(m.group(1)), int(m.group(2))
        if minuto == 0:
            return "%d horas" % h
        return "%d e %d" % (h, minuto)
    t = re.sub(r"\b([01]?\d|2[0-3]):([0-5]\d)\b", _hora, t)
    # Travessao e reticencias viram pausa simples.
    t = t.replace("—", ", ").replace("–", ", ")
    t = t.replace("…", "...")
    # Emoji e simbolo decorativo fora (categoria S* do
    # Unicode), menos % que se le. Grau vira palavra.
    t = t.replace("°C", " graus").replace("°", " graus")
    limpo = []
    for c in t:
        if c == "%":
            limpo.append(" por cento")
        elif unicodedata.category(c).startswith("S"):
            limpo.append(" ")
        else:
            limpo.append(c)
    t = "".join(limpo)
    # Quebra de linha vira espaco; pontuacao duplicada some.
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([,.!?;:])", r"\1", t)
    t = re.sub(r"([.!?])\s*\.", r"\1", t)
    t = re.sub(r"^\s*[.,;:]\s*", "", t)
    return t.strip()


_SEGREDO_RESERVA_RE = re.compile(
    r"\b(senha|password|passwd|token|api[_ ]?key|"
    r"chave de api|segredo|secret|credencial)\b\s*[:=]\s*\S+"
    r"|\b(sk[-_]org[-_]|org[-_]|sk-|gsk_|AIza|"
    r"gh[pousr]_|github_pat_|xox[bap]-|nvapi-|"
    r"glpat-)[A-Za-z0-9_\-]{8,}"
    r"|\b[A-Fa-f0-9]{32,}\b",
    re.IGNORECASE)


def _frase_eh_segredo(frase):
    """True se a frase tem cara de segredo/documento/cartao.
    Reusa o filtro anti-segredo da percepcao de tela; se o
    modulo faltar, usa a rede de reserva daqui."""
    try:
        import percepcao_tela
        return bool(percepcao_tela.eh_segredo(frase))
    except Exception:
        return bool(_SEGREDO_RESERVA_RE.search(
            _sem_acento(frase)))


def frases_para_falar(texto, limite=LIMITE_PADRAO):
    """Lista de frases prontas pra sintetizar, na ordem.

    - limpa markdown/emoji/link;
    - pula frase com cara de segredo (nunca fala senha,
      chave, token, documento ou cartao);
    - respeita o teto de caracteres: passou, corta e
      avisa que o resto esta na Conversa.
    """
    if not str(texto or "").strip():
        return []
    # Divide o texto ORIGINAL (linha e frase) e confere
    # segredo ANTES de limpar: a limpeza troca '=' por
    # espaco e esconderia um 'token=...' do filtro.
    brutas = []
    for linha in str(texto).splitlines():
        brutas.extend(re.split(r"(?<=[.!?])\s+", linha))
    frases = []
    total = 0
    cortou = False
    for bruta in brutas:
        if _frase_eh_segredo(bruta):
            continue
        frase = limpar_texto_fala(bruta).strip(" .")
        if len(frase) < 2:
            continue
        if len(frase) > 400:
            frase = frase[:400].rsplit(" ", 1)[0]
            cortou = True
        if total + len(frase) > max(80, int(limite)):
            cortou = True
            break
        frases.append(frase + ".")
        total += len(frase) + 1
    if cortou and frases:
        frases.append(FRASE_FINAL_TRUNCADO)
    return frases


def frase_curta_para_falar(texto):
    """Versao falada: 1 frase curta com sentido, ou o
    aviso de tela. Nunca paragrafo/codigo/URL/caminho/
    selo tecnico/lista."""
    bruto = str(texto or "").strip()
    if not bruto:
        return ""
    # Selo tecnico da escada nao se fala.
    linhas = [l for l in bruto.splitlines()
              if "resolvi aqui" not in l
              and "pensei com o" not in l
              and "usei cérebro" not in l
              and "usei cerebro" not in l]
    bruto = "\n".join(linhas).strip()
    if "```" in bruto or re.search(
            r"(^|\s)(/home/|~/|[A-Za-z]:\\\\)", bruto):
        return "Te respondi na tela, Senhor."
    frases = frases_para_falar(bruto, limite=1000)
    frases = [f for f in frases
              if f != FRASE_FINAL_TRUNCADO]
    if not frases:
        return "Te respondi na tela, Senhor."
    junto = " ".join(frases)
    if len(junto) <= 120 and len(frases) <= 2:
        return junto
    primeira = frases[0]
    if 15 <= len(primeira) <= 120:
        return primeira
    return "Te respondi na tela, Senhor."


# ------------------------------------------------ comando no chat --
_COMANDOS_DESLIGAR = (
    "cala a boca", "cala boca", "para de falar",
    "pare de falar", "desliga a voz", "desligar a voz",
    "silencio", "fica quieto", "fica quieta",
    "sem voz", "tira a voz",
)
_COMANDOS_LIGAR = (
    "pode falar", "liga a voz", "ligar a voz",
    "volta a falar", "volte a falar", "fala comigo",
    "quero ouvir sua voz", "quero ouvir tua voz",
)
_COMANDOS_TESTAR = (
    "testa a voz", "testar a voz", "teste de voz",
    "testa sua voz", "testa tua voz", "testa voz",
    "fala alguma coisa", "diz alguma coisa",
    "quero ouvir a voz", "ouvir a voz",
)
# v7.6.8: fluxo guiado testar -> escolher, local.
_COMANDOS_TESTAR_PROXIMA = (
    "testa outra voz", "testar outra voz",
    "testa as vozes", "testar as vozes",
    "testa as outras vozes", "proxima voz",
    "outra voz", "testa a proxima voz",
    "testa a proxima", "muda a voz pra eu ouvir",
    "quero testar as vozes", "testar vozes",
    "testa vozes",
)
_COMANDOS_MAIS_GRAVE = (
    "voz mais grave", "deixa a voz mais grave",
    "deixa mais grave", "mais grave",
    "voz mas grave", "voz mais grossa",
    "engrossa a voz", "fala mais grave",
    "tom mais grave", "voz de mordomo",
    "voz mordomo", "deixa a voz de mordomo",
)
_COMANDOS_MAIS_CALMA = (
    "voz mais calma", "deixa a voz mais calma",
    "mais calma", "voz mas calma", "fala mais calmo",
    "fala mais calma", "fala mais devagar",
    "voz mais devagar", "voz mais lenta",
    "fala devagar", "mais devagar",
)
_COMANDOS_USAR_ESSA = (
    "usa essa voz", "usa essa", "usar essa voz",
    "fica com essa voz", "fica com essa",
    "escolho essa voz", "escolho essa",
    "quero essa voz", "quero essa", "essa voz",
    "usa ela", "fica essa voz",
)
_COMANDOS_PADRAO_VOZ = (
    "voz padrao", "volta a voz padrao",
    "volta pra voz padrao", "ajuste padrao da voz",
    "volta o ajuste da voz",
)
_COMANDOS_STATUS_VOZ = (
    "qual voz", "qual e a voz", "qual voz voce usa",
    "que voz e essa", "qual voz ta ativa",
    "qual voz esta ativa",
)
# v7.8.1: abrir aba/guia da voz manual. So frase
# curta e direta; conversa sobre adicionar voz
# ("ele quer adicionar uma voz no pc dele") nao
# vira ordem.
_COMANDOS_ADICIONAR_MANUAL = (
    "adicionar voz manualmente",
    "adiciona voz manualmente",
    "adicionar uma voz manualmente",
    "adiciona uma voz manualmente",
    "adicionar voz manual", "adiciona voz manual",
    "adicionar uma voz manual",
    "adiciona uma voz manual",
    "quero adicionar uma voz",
    "quero adicionar voz manualmente",
    "colocar voz manualmente",
    "coloca voz manualmente",
    "instalar voz manualmente",
    "instala voz manualmente",
    "adisionar voz manualmente",
    "adicionar vos manualmente",
    "poe uma voz manualmente",
    "bota uma voz manualmente",
)


def reconhecer_comando_voz(texto):
    """'desligar'|'ligar'|'testar'|'testar_proxima'|
    'mais_grave'|'mais_calma'|'usar_essa'|'padrao'|
    'status'|'adicionar_manual'|'
    'baixar_tres_oficiais'|'
    'mostrar_indisponiveis'|'
    'esconder_indisponiveis'|None.

    So frase curta e direta (vocativo 'ultron' e
    'por favor' opcionais, typos comuns aceitos):
    conversa sobre voz nao vira ordem ('ele tem a
    voz mais grave que a minha' nao muda nada) e
    pergunta aberta segue conversa, menos o status
    curto da lista. Local, sem cerebro."""
    t = _sem_acento(texto).lower().strip(" .!?")
    t = re.sub(r"\s+", " ", t.replace(",", " ")).strip()
    for prefixo in ("ultron ", "ei ultron ", "oi ultron ",
                    "por favor ", "quero que voce ",
                    "quero que vc "):
        if t.startswith(prefixo):
            t = t[len(prefixo):]
            break
    for sufixo in (" ultron", " por favor", " pfv"):
        if t.endswith(sufixo):
            t = t[:-len(sufixo)].strip()
            break
    if t in _COMANDOS_DESLIGAR:
        return "desligar"
    if t in _COMANDOS_LIGAR:
        return "ligar"
    if t in _COMANDOS_TESTAR_PROXIMA:
        return "testar_proxima"
    if t in _COMANDOS_TESTAR:
        return "testar"
    if t in _COMANDOS_MAIS_GRAVE:
        return "mais_grave"
    if t in _COMANDOS_MAIS_CALMA:
        return "mais_calma"
    if t in _COMANDOS_USAR_ESSA:
        return "usar_essa"
    if t in _COMANDOS_PADRAO_VOZ:
        return "padrao"
    if t in _COMANDOS_STATUS_VOZ:
        return "status"
    if t in _COMANDOS_ADICIONAR_MANUAL:
        return "adicionar_manual"
    # v7.8.5: interruptor do Catalogo. Frase curta
    # e ancorada (objeto obrigatorio: vozes/voz +
    # indisponiveis, ou indisponiveis do catalogo);
    # conversa sobre o assunto ('varias vozes
    # indisponiveis', 'ele mostra vozes
    # indisponiveis no video') nao vira ordem.
    # Negacao respeitada: 'nao mostra...' esconde,
    # 'nao esconde...' mostra.
    _indisp = (r"(?:(?:(?:as|os|a|o) )?"
               r"(?:vozes|voz|vos) "
               r"(?:indisponiveis|indisponivel|"
               r"indisponivei|indispoviveis|"
               r"indisponiveis do catalogo|"
               r"indisponivel do catalogo)"
               r"|(?:as|os) "
               r"(?:indisponiveis|indisponivel|"
               r"indispoviveis) "
               r"(?:do|no) catalogo)")
    _mostrar = (r"(?:mostra|mostrar|mostre|exibe|"
                r"exibir|exiba|liga|ligar|ativa|"
                r"ativar|quero ver|deixa visivel|"
                r"deixar visivel)")
    _esconder = (r"(?:esconde|esconder|esconda|"
                 r"oculta|ocultar|oculte|tira|tirar|"
                 r"desliga|desligar|desativa|"
                 r"desativar|nao quero ver|"
                 r"sem mostrar)")
    if re.match(r"^(?:nao|nunca) " + _esconder
                + r" (?:as |os |a |o )?" + _indisp
                + r"$", t) or re.match(
            r"^" + _mostrar + r" " + _indisp + r"$", t):
        return "mostrar_indisponiveis"
    if re.match(r"^(?:nao|nunca) " + _mostrar
                + r" (?:as |os |a |o )?" + _indisp
                + r"$", t) or re.match(
            r"^" + _esconder + r" " + _indisp + r"$", t):
        return "esconder_indisponiveis"
    # v7.8.2: as 3 oficiais (Faber/Cadu/Jeff).
    # Frase curta e direta; conversa sobre as
    # vozes nao vira ordem de baixar.
    if re.match(
            r"^(manda |pode |quero |vai )?"
            r"(baixa|baixar|baxa|instala|instalar) "
            r"(as |os )?(3|tres) vozes"
            r"( pt[ -]?br)?( oficiais| oficias)?"
            r"( pra eu testar| para eu testar|"
            r" pra testar)?$", t) or re.match(
            r"^(baixa|baixar|baxa) as vozes oficiais"
            r"( pt[ -]?br)?$", t):
        return "baixar_tres_oficiais"
    return None


# ---------------- comando por nome (v7.7.5) --
# "baixa/testa/usa/desinstala a voz X" local, sem
# cerebro, com parafrases/typos. Nome ambiguo ou
# ausente pergunta curto; conversa sobre voz nao
# vira ordem. Baixar/desinstalar aqui so RECONHECE:
# quem chama pede o sim com o tamanho antes.
_ALIASES_VOZ = {
    "faber": "modelo:pt_BR-faber-medium",
    "cadu": "modelo:pt_BR-cadu-medium",
    "kadu": "modelo:pt_BR-cadu-medium",
    "jeff": "modelo:pt_BR-jeff-medium",
    "jef": "modelo:pt_BR-jeff-medium",
    "jeffe": "modelo:pt_BR-jeff-medium",
    "edresson": "modelo:pt_BR-edresson-low",
    "ederson": "modelo:pt_BR-edresson-low",
    "edressom": "modelo:pt_BR-edresson-low",
    "antonio": "motor:edge:pt-BR-AntonioNeural",
    "francisca": "motor:edge:pt-BR-FranciscaNeural",
    "francissca": "motor:edge:pt-BR-FranciscaNeural",
    "thalita": "motor:edge:pt-BR-ThalitaMultilingualNeural",
    "talita": "motor:edge:pt-BR-ThalitaMultilingualNeural",
    "alex": "motor:kokoro:pm_alex",
    "santa": "motor:kokoro:pm_santa",
    "dora": "motor:kokoro:pf_dora",
}
# Motor pelo nome: baixar/desinstalar e do motor;
# testar/usar cai na voz escolhida dele (quem
# chama resolve "motor:<id>" sem voz).
_ALIASES_MOTOR = {
    "piper": "motor:piper",
    "edge": "motor:edge",
    "edje": "motor:edge",
    "kokoro": "motor:kokoro",
    "cocoro": "motor:kokoro",
}
_VERBOS_VOZ = {
    "baixa": "baixar", "baixar": "baixar",
    "baxa": "baixar", "instala": "baixar",
    "instalar": "baixar", "testa": "testar",
    "testar": "testar", "usa": "usar",
    "usar": "usar", "desinstala": "desinstalar",
    "desinstalar": "desinstalar",
    "desintala": "desinstalar",
    "remove": "desinstalar",
    "remover": "desinstalar",
    "apaga": "desinstalar",
    "apagar": "desinstalar",
}


def reconhecer_comando_voz_nomeada(texto):
    """{'acao','chave'} | {'acao','ambiguo':[...]} |
    None. Frase curta e direta, com ou sem "a voz"
    ("baixa a dora", "testa voz faber"). Genero sem
    nome ("baixa a voz feminina") e ambiguo: quem
    chama pergunta. "tira a voz" segue desligar
    (reconhecer_comando_voz), nao entra aqui."""
    t = _sem_acento(texto).lower().strip(" .!?")
    t = re.sub(r"\s+", " ", t.replace(",", " ")).strip()
    for prefixo in ("ultron ", "ei ultron ", "oi ultron ",
                    "por favor ", "quero que voce ",
                    "quero que vc "):
        if t.startswith(prefixo):
            t = t[len(prefixo):]
            break
    for sufixo in (" ultron", " por favor", " pfv",
                   " pra mim", " ai"):
        if t.endswith(sufixo):
            t = t[:-len(sufixo)].strip()
            break
    m = re.match(
        r"^(baixa|baixar|baxa|instala|instalar|testa|"
        r"testar|usa|usar|desinstala|desinstalar|"
        r"desintala|remove|remover|apaga|apagar)"
        r"(?:\s+(?:a|o|essa|esse|esta|este))?"
        r"(\s+voz)?(?:\s+(?:do|da|de))?"
        r"(?:\s+([a-z]+))?$", t)
    if not m:
        return None
    acao = _VERBOS_VOZ[m.group(1)]
    disse_voz = bool(m.group(2))
    nome = m.group(3) or ""
    if not nome or nome in ("feminina", "masculina",
                            "mulher", "homem"):
        # v7.15.11: "desinstalar" pelado (sem alvo) e
        # autodestruicao do Ultron, nunca voz. Voz so
        # com alvo explicito: "desinstalar voz",
        # "desinstala a voz Faber", genero dito.
        if acao == "desinstalar" and not disse_voz \
                and not nome:
            return None
        if acao in ("baixar", "desinstalar"):
            return {"acao": acao, "ambiguo": nome}
        return None
    if nome in _ALIASES_VOZ:
        return {"acao": acao, "chave": _ALIASES_VOZ[nome]}
    if nome in _ALIASES_MOTOR:
        return {"acao": acao,
                "chave": _ALIASES_MOTOR[nome]}
    return None


def catalogo_vozes(pasta_voz=None, home=None,
                   pasta_motores=None):
    """Catalogo completo da aba Ultron > Voz >
    Catalogo: vozes pt-BR que BAIXAM de verdade
    (candidatas_mordomo) + motores conhecidos
    indisponiveis com motivo e fonte https, sem
    botao Baixar fingindo. Nada baixa aqui."""
    vozes = [dict(c, disponivel=True)
             for c in candidatas_mordomo(
                 pasta_voz, home, pasta_motores)]
    try:
        import motores_voz as _motores
        fora = [dict(i, disponivel=False)
                for i in _motores.catalogo_github()]
    except Exception:
        fora = []
    return vozes + fora


# ------------------------------------------------------- comandos --
def comando_piper(binario, modelo, caminho_wav,
                  velocidade=VELOCIDADE_PADRAO,
                  config=None, velocidade_fator=1.0):
    escala = VELOCIDADES[normalizar_velocidade(velocidade)]
    try:
        # fator >1 = fala mais viva/rapida = escala menor
        escala = escala / max(0.8, min(1.2,
                                       float(velocidade_fator)))
    except Exception:
        pass
    base = list(binario) if isinstance(
        binario, (list, tuple)) else [binario]
    comando = base + ["--model", modelo]
    if config:
        # Voz manual antes de salvar (v7.8.1): o
        # companheiro escolhido pode estar em outra
        # pasta; sem --config o Piper procuraria
        # <modelo>.onnx.json do lado do .onnx.
        comando += ["--config", config]
    return comando + [
            "--length_scale", ("%.2f" % escala),
            "--output_file", caminho_wav]


def comando_player(caminho_wav, volume=VOLUME_PADRAO,
                   which=None):
    """Quem toca o wav: paplay (com volume) > aplay > mpv.
    None se nenhum existir — ai o erro e honesto."""
    which = which or shutil.which
    volume = normalizar_volume(volume)
    if which("paplay"):
        return ["paplay",
                "--volume=%d" % int(volume / 100.0 * 65536),
                caminho_wav]
    if which("aplay"):
        return ["aplay", "-q", caminho_wav]
    if which("mpv"):
        return ["mpv", "--no-video", "--really-quiet",
                "--volume=%d" % volume, caminho_wav]
    return None


# --------------------------------------------------------- servico --
class ServicoVoz:
    """Fala frase por frase sem travar a tela,
    sempre pela fila unica de voz (v7.7.8):
    uma voz por vez entre motores/origens.

    falar(urgente=True) interrompe limpo o que
    estiver falando (mensagem nova/teste manda);
    sem urgente, espera a vez na fila. parar()
    cala tudo na hora. Erro vira aviso honesto
    via ao_erro, uma vez por chamada.

    binario/modelo/player_prefixo sao injetaveis pra teste
    com piper falso; no uso real vem da pasta voz/.
    """

    def __init__(self, pasta_voz=None, ao_erro=None,
                 volume=VOLUME_PADRAO,
                 velocidade=VELOCIDADE_PADRAO,
                 binario=None, modelo=None,
                 player_prefixo=None, config=None,
                 tom=TOM_PADRAO, pausa=PAUSA_PADRAO):
        self.pasta_voz = pasta_voz or PASTA_VOZ
        self.ao_erro = ao_erro
        self.volume = normalizar_volume(volume)
        self.velocidade = normalizar_velocidade(velocidade)
        self.tom = normalizar_tom(tom)
        self.pausa = normalizar_pausa(pausa)
        self._binario_fixo = binario
        self._modelo_fixo = modelo
        self._config_fixo = config
        self._player_prefixo = player_prefixo
        self._lock = threading.Lock()
        self._fila = []
        self._geracao = 0
        self._proc = None
        self._thread = None
        self._erro_avisado = False

    # -- estado --
    @property
    def falando(self):
        with self._lock:
            return bool(self._fila) or self._proc is not None

    def pronto(self):
        if self._binario_fixo and self._modelo_fixo:
            return True
        return estado(self.pasta_voz)["pronto"]

    # -- controle --
    def falar(self, texto, limite=None,
              urgente=False, origem="conversa",
              entonacao=None):
        # Padrao v7.3.6: frase curta. Limite explicito
        # grande = leitura pedida (briefing/noticia).
        if limite and int(limite) > 200:
            frases = frases_para_falar(texto, limite=limite)
        else:
            curta = frase_curta_para_falar(texto)
            frases = [curta] if curta else []
        if not frases:
            return False
        return self.falar_frases(
            frases, urgente=urgente, origem=origem,
            entonacao=entonacao)

    def falar_frases(self, frases, urgente=False,
                     origem="conversa", entonacao=None):
        frases = [f for f in (frases or [])
                  if str(f).strip()]
        if not frases:
            return False
        import fila_voz as _fila_voz

        def _trabalho(cancelar):
            with self._lock:
                self._geracao += 1
                geracao = self._geracao
                self._fila = list(frases)
                self._erro_avisado = False
                self._entonacao_atual = dict(entonacao or {})
            return self._trabalhar(geracao, cancelar)

        _fila_voz.obter_fila().enfileirar(
            _trabalho, origem="piper:" + str(origem),
            urgente=urgente)
        return True

    def falar_e_esperar(self, frases, urgente=True,
                        origem="teste", timeout=120):
        """Fala pela fila unica e ESPERA o fim
        (quem chama ja esta em thread): True so se
        sintetizou e tocou tudo. E o teste da voz
        manual (v7.8.1): salvar so depois do True.
        Interrompido por fala mais nova/timeout =
        False honesto, sem fingir que testou."""
        frases = [f for f in (frases or [])
                  if str(f).strip()]
        if not frases:
            return False
        import fila_voz as _fila_voz
        fila = _fila_voz.obter_fila()

        def _trabalho(cancelar):
            with self._lock:
                self._geracao += 1
                geracao = self._geracao
                self._fila = list(frases)
                self._erro_avisado = False
            return self._trabalhar(geracao, cancelar)

        bilhete = fila.enfileirar(
            _trabalho, origem="piper:" + str(origem),
            urgente=urgente)
        if not bilhete["pronto"].wait(timeout):
            bilhete["cancelar"].set()
            fila.parar_tudo()
            return False
        return bool(bilhete.get("resultado")) \
            and not bilhete.get("cancelado")

    def parar(self):
        # Cala a voz inteira (atual + pendentes),
        # de qualquer motor/origem: uma voz so.
        with self._lock:
            self._geracao += 1
            self._fila = []
            proc = self._proc
            self._proc = None
        self._matar(proc)
        try:
            import fila_voz as _fila_voz
            _fila_voz.obter_fila().parar_tudo()
        except Exception:
            pass

    # -- interno --

    @staticmethod
    def _matar(proc):
        if proc is None:
            return
        try:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=2)
                except Exception:
                    proc.kill()
        except Exception:
            pass

    def _avisar_erro(self, mensagem):
        with self._lock:
            if self._erro_avisado:
                return
            self._erro_avisado = True
        if callable(self.ao_erro):
            try:
                self.ao_erro(mensagem)
            except Exception:
                pass

    def _trabalhar(self, geracao, cancelar=None):
        # True so se falou TODAS as frases (v7.8.1:
        # o teste da voz manual depende disso).
        primeira = True
        while True:
            if cancelar is not None \
                    and cancelar.is_set():
                with self._lock:
                    if geracao == self._geracao:
                        self._fila = []
                return False
            with self._lock:
                if geracao != self._geracao:
                    return False
                if not self._fila:
                    return True
                frase = self._fila.pop(0)
            if not primeira:
                # Pausa de mordomo entre frases (v7.6.8),
                # cortavel na hora se ele mandar calar.
                restante = PAUSAS[normalizar_pausa(
                    self.pausa)] * float(
                    (getattr(self, "_entonacao_atual", {})
                     or {}).get("pausa_fator", 1.0))
                while restante > 0:
                    if cancelar is not None \
                            and cancelar.is_set():
                        return False
                    with self._lock:
                        if geracao != self._geracao:
                            return False
                    time.sleep(min(0.05, restante))
                    restante -= 0.05
            primeira = False
            if not self._falar_uma(frase, geracao):
                with self._lock:
                    if geracao == self._geracao:
                        self._fila = []
                return False

    def _falar_uma(self, frase, geracao):
        est = estado(self.pasta_voz)
        binario = self._binario_fixo or est["comando"] \
            or est["binario"]
        modelo = self._modelo_fixo or est["modelo"]
        if not self._binario_fixo and not est["pronto"]:
            self._avisar_erro(texto_falta(self.pasta_voz))
            return False
        wav = None
        try:
            fd, wav = tempfile.mkstemp(
                prefix="ultron-voz-", suffix=".wav")
            os.close(fd)
            # 1) Sintetiza a frase (Piper le do stdin).
            proc = subprocess.Popen(
                comando_piper(
                    binario, modelo, wav,
                    self.velocidade,
                    config=self._config_fixo,
                    velocidade_fator=float(
                        (getattr(self,
                                 "_entonacao_atual", {})
                         or {}).get(
                             "velocidade_fator", 1.0))),
                stdin=subprocess.PIPE,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL)
            with self._lock:
                if geracao != self._geracao:
                    self._matar(proc)
                    return False
                self._proc = proc
            try:
                import fila_voz as _fila_voz
                _fila_voz.obter_fila()\
                    .registrar_processo(proc)
            except Exception:
                pass
            try:
                proc.communicate(
                    input=(frase + "\n").encode("utf-8"),
                    timeout=60)
            except subprocess.TimeoutExpired:
                self._matar(proc)
                self._avisar_erro(
                    "Voz demorou demais, Senhor. "
                    "Sigo por escrito.")
                return False
            with self._lock:
                if self._proc is proc:
                    self._proc = None
                if geracao != self._geracao:
                    return False
            # Tom grave (v7.6.8): re-amostra o wav.
            # Falha aqui nao cala a voz: toca o original.
            try:
                aplicar_tom_wav(
                    wav, TONS[normalizar_tom(self.tom)]
                    * float((getattr(
                        self, "_entonacao_atual", {})
                        or {}).get("tom_fator", 1.0)))
            except Exception:
                pass
            if proc.returncode != 0 \
                    or not os.path.isfile(wav) \
                    or os.path.getsize(wav) < 100:
                self._avisar_erro(
                    "Voz tropeçou, Senhor. "
                    "Sigo por escrito.")
                return False
            # 2) Toca o wav gerado.
            if self._player_prefixo:
                cmd = list(self._player_prefixo) + [wav]
            else:
                cmd = comando_player(wav, self.volume)
            if not cmd:
                self._avisar_erro(
                    "Sem tocador de áudio aqui, Senhor.")
                return False
            proc = subprocess.Popen(
                cmd, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL)
            with self._lock:
                if geracao != self._geracao:
                    self._matar(proc)
                    return False
                self._proc = proc
            try:
                import fila_voz as _fila_voz
                _fila_voz.obter_fila()\
                    .registrar_processo(proc)
            except Exception:
                pass
            try:
                proc.wait(timeout=180)
            except subprocess.TimeoutExpired:
                self._matar(proc)
            with self._lock:
                if self._proc is proc:
                    self._proc = None
            return True
        except Exception:
            self._avisar_erro(
                "Voz tropeçou, Senhor. Sigo por escrito.")
            return False
        finally:
            if wav:
                try:
                    os.remove(wav)
                except Exception:
                    pass


# -------------------------------------------------------- download --
class ErroDownloadVoz(Exception):
    """Causa curta e honesta do download (rede,
    checksum, incompleto). Quem chama confessa
    sem fingir instalada."""


def _sha256_de_cabecalho(headers):
    """sha256 publicado pela fonte oficial no
    cabecalho: o Hugging Face manda o sha256 do
    arquivo LFS em x-linked-etag. So aceita
    64 hex; etag comum (md5/aspas) nao vira
    checksum inventado."""
    if headers is None:
        return ""
    for nome in ("x-linked-etag", "X-Linked-Etag",
                 "etag", "ETag"):
        try:
            valor = str(headers.get(nome) or "")
        except Exception:
            valor = ""
        valor = valor.strip().strip('"').lower()
        if re.fullmatch(r"[0-9a-f]{64}", valor):
            return valor
    return ""


def _abridor_oficial(capturados):
    """Opener padrao que guarda os cabecalhos das
    respostas de redirecionamento (e neles que o
    Hugging Face publica x-linked-etag/tamanho;
    a resposta final do CDN pode nao repetir)."""
    class _Redireciona(
            urllib.request.HTTPRedirectHandler):
        def http_error_302(self, req, fp, code, msg,
                           headers):
            capturados.append(headers)
            return super().http_error_302(
                req, fp, code, msg, headers)
        http_error_301 = http_error_302
        http_error_303 = http_error_302
        http_error_307 = http_error_302
        http_error_308 = http_error_302
    opener = urllib.request.build_opener(_Redireciona())

    def _abrir(req):
        return opener.open(req, timeout=60)
    return _abrir


def _baixar_arquivo(url, destino, progresso=None,
                    faixa=(0, 100), rotulo="",
                    cancelado=None, abridor=None,
                    sha256_esperado="",
                    tamanho_esperado=0):
    """Baixa pra arquivo .parcial e so move no fim,
    depois de conferir: tamanho (Content-Length
    ou tamanho_esperado) e sha256 (o esperado ou
    o que a fonte oficial publica no cabecalho).
    Download cortado/checksum errado nunca vira
    arquivo 'pronto': parcial apagado e
    ErroDownloadVoz com a causa curta.
    cancelado(): True interrompe e apaga."""
    parcial = destino + ".parcial"
    req = urllib.request.Request(
        url, headers={"User-Agent": "Ultron/7.10.5"})
    capturados = []
    abrir = abridor or _abridor_oficial(capturados)
    try:
        return _baixar_arquivo_impl(
            abrir, url, req, parcial, destino, progresso,
            faixa, rotulo, cancelado, capturados,
            str(sha256_esperado or "").lower(),
            int(tamanho_esperado or 0))
    except BaseException:
        try:
            os.remove(parcial)
        except Exception:
            pass
        raise


def _baixar_arquivo_impl(abrir, url, req, parcial, destino,
                         progresso, faixa, rotulo,
                         cancelado, capturados=(),
                         sha256_esperado="",
                         tamanho_esperado=0):
    sha = hashlib.sha256()
    try:
        resposta = abrir(req)
    except InterruptedError:
        raise
    except Exception as exc:
        raise ErroDownloadVoz(
            "rede não respondeu (%s)"
            % (str(exc)[:80] or "erro de rede"))
    with resposta as resp, open(parcial, "wb") as saida:
        cabecalhos = [getattr(resp, "headers", None)]
        cabecalhos.extend(capturados or ())
        total = int(tamanho_esperado or 0)
        esperado_sha = sha256_esperado
        for cab in cabecalhos:
            if cab is None:
                continue
            if not esperado_sha:
                esperado_sha = _sha256_de_cabecalho(cab)
            if not total:
                for nome in ("x-linked-size",
                             "Content-Length"):
                    try:
                        total = int(cab.get(nome) or 0)
                    except Exception:
                        total = 0
                    if total:
                        break
        baixado = 0
        while True:
            if cancelado is not None and cancelado():
                raise InterruptedError("cancelado")
            try:
                bloco = resp.read(256 * 1024)
            except Exception as exc:
                raise ErroDownloadVoz(
                    "rede caiu no meio (%s)"
                    % (str(exc)[:80] or "erro de rede"))
            if not bloco:
                break
            saida.write(bloco)
            sha.update(bloco)
            baixado += len(bloco)
            if progresso and total > 0:
                pct = faixa[0] + int(
                    (faixa[1] - faixa[0])
                    * min(1.0, baixado / float(total)))
                progresso(pct, rotulo)
    if total and baixado != total:
        raise ErroDownloadVoz(
            "baixou incompleto (%d de %d bytes)"
            % (baixado, total))
    if esperado_sha and sha.hexdigest() != esperado_sha:
        raise ErroDownloadVoz(
            "checksum não confere com o da fonte "
            "oficial")
    os.replace(parcial, destino)
    return destino


def _extrair_tar_seguro(caminho_tar, destino):
    """Extrai o tar do Piper sem deixar arquivo escapar da
    pasta voz/ (nada de caminho absoluto nem '..')."""
    destino_real = os.path.realpath(destino)
    with tarfile.open(caminho_tar, "r:gz") as tar:
        for membro in tar.getmembers():
            nome = membro.name.replace("\\", "/")
            if nome.startswith("/") or ".." in nome.split("/"):
                raise ValueError(
                    "arquivo estranho no pacote: %s" % nome)
            alvo = os.path.realpath(
                os.path.join(destino_real, nome))
            if alvo != destino_real and not alvo.startswith(
                    destino_real + os.sep):
                raise ValueError(
                    "arquivo fora da pasta: %s" % nome)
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
            elif membro.issym():
                # Link simbolico so se apontar pra dentro.
                alvo_link = os.path.realpath(os.path.join(
                    os.path.dirname(alvo), membro.linkname))
                if alvo_link.startswith(
                        destino_real + os.sep):
                    os.makedirs(os.path.dirname(alvo),
                                exist_ok=True)
                    if os.path.lexists(alvo):
                        os.remove(alvo)
                    os.symlink(membro.linkname, alvo)
            # Qualquer outro tipo (device, fifo) e ignorado.


def baixar_e_instalar(pasta_voz=None, progresso=None):
    """Baixa SO o que falta (v7.3.8): Piper ja achado no
    PC nao baixa de novo; voz ja achada tambem nao. O que
    baixar vai pra pasta voz/. SO com o clique dele.
    Devolve (ok, mensagem honesta). Sem sudo, sem
    instalar no sistema, sem tocar fora da pasta voz/ —
    modelo achado em outro lugar nunca e sobrescrito."""
    pasta_voz = pasta_voz or PASTA_VOZ
    invalidar_cache_estado()
    est = estado(pasta_voz)
    if est["pronto"]:
        return True, texto_estado_voz(est) + (
            " É só apertar \"Testar voz\".")
    falta = list(est["falta"])
    try:
        os.makedirs(pasta_voz, exist_ok=True)
        if "piper" in falta:
            if progresso:
                progresso(0, "Baixando o Piper...")
            tar_tmp = os.path.join(
                pasta_voz, "piper_linux_x86_64.tar.gz")
            _baixar_arquivo(
                URL_PIPER, tar_tmp, progresso=progresso,
                faixa=(0, 30), rotulo="Baixando o Piper...")
            if progresso:
                progresso(30, "Descompactando o Piper...")
            _extrair_tar_seguro(tar_tmp, pasta_voz)
            try:
                os.remove(tar_tmp)
            except Exception:
                pass
            binario = os.path.join(
                pasta_voz, "piper", "piper")
            if os.path.isfile(binario):
                os.chmod(binario, 0o755)
            if not _executavel(binario):
                return False, (
                    "Baixei o Piper, Senhor, mas o "
                    "programa não veio no pacote. "
                    "Nada fingi pronto.")
        if "voz" in falta:
            # Mesmo caminho conferido do catalogo
            # (tamanho + sha256 da fonte, staging).
            def _prog_voz(pct, rotulo=""):
                if progresso:
                    progresso(35 + int(pct * 0.65),
                              rotulo or "Baixando a voz "
                              "em português...")
            ok_voz, msg_voz = baixar_modelo(
                NOME_VOZ, pasta_voz=pasta_voz,
                progresso=_prog_voz)
            if not ok_voz:
                return False, msg_voz
        invalidar_cache_estado()
        est = estado(pasta_voz)
        if not est["pronto"]:
            return False, (
                "Baixei, mas a voz ainda não ficou "
                "pronta, Senhor — não vou jurar que deu "
                "certo. " + texto_falta(est=est))
        if progresso:
            progresso(100, "Voz pronta!")
        if falta == ["voz"]:
            return True, (
                "Voz em português baixada, Senhor! O "
                "Piper do seu PC eu aproveitei. Aperta "
                "\"Testar voz\" pra me ouvir.")
        if falta == ["piper"]:
            return True, (
                "Piper baixado, Senhor! A voz que você "
                "já tinha eu aproveitei. Aperta "
                "\"Testar voz\" pra me ouvir.")
        return True, (
            "Voz baixada, Senhor! Piper + voz em "
            "português na pasta voz/ aqui do Ultron. "
            "Aperta \"Testar voz\" pra me ouvir.")
    except Exception as exc:
        for nome in os.listdir(pasta_voz) \
                if os.path.isdir(pasta_voz) else []:
            if nome.endswith(".parcial"):
                try:
                    os.remove(os.path.join(pasta_voz, nome))
                except Exception:
                    pass
        invalidar_cache_estado()
        return False, (
            "O download da voz tropeçou, Senhor (%s) "
            "— continuo por escrito. Confere a "
            "internet e clica em baixar de novo na "
            "aba Ultron → Voz."
            % (str(exc)[:120] or "erro de rede"))


# ------------------------------------------------ catalogo (v7.4.5) --
# So portugues (pt-BR). Fonte oficial ja usada pelo projeto:
# Hugging Face rhasspy/piper-voices v1.0.0. Nao ha voz
# pt-BR "high" oficial nesse catalogo: as "medium"
# (~63 MB) sao as mais pesadas/maior qualidade oficiais
# em pt-BR e vem marcadas assim, sem inventar modelo.
_BASE_CATALOGO = (
    "https://huggingface.co/rhasspy/piper-voices/resolve/"
    "v1.0.0/pt/pt_BR/")
# Fonte oficial unica das vozes Piper pt-BR:
# Hugging Face rhasspy/piper-voices (tag v1.0.0),
# pasta pt/pt_BR com so estas 4 masculinas
# (faber/cadu/jeff medium, edresson low; ~63 MB
# cada, pasta inteira ~253 MB). Feminina Piper
# pt-BR oficial nao existe: feminina e Edge
# (nuvem) ou Kokoro Dora (local pesada).
FONTE_PIPER_VOZES = (
    "https://huggingface.co/rhasspy/piper-voices")
CHECKSUM_PIPER = (
    "sha256 publicado pela fonte no cabeçalho, "
    "conferido ao baixar")
CATALOGO_PIPER = (
    {"id": "pt_BR-faber-medium", "rotulo": "Faber",
     "idioma": "pt-BR", "tamanho_mb": 63, "pesado": True,
     "genero": "masculina", "motor": "Piper",
     "fonte": FONTE_PIPER_VOZES,
     "checksum": CHECKSUM_PIPER,
     "nota": "masculina grave, a mordomo de sempre",
     "url_onnx": _BASE_CATALOGO
     + "faber/medium/pt_BR-faber-medium.onnx",
     "url_json": _BASE_CATALOGO
     + "faber/medium/pt_BR-faber-medium.onnx.json"},
    {"id": "pt_BR-cadu-medium", "rotulo": "Cadu",
     "idioma": "pt-BR", "tamanho_mb": 63, "pesado": True,
     "genero": "masculina", "motor": "Piper",
     "fonte": FONTE_PIPER_VOZES,
     "checksum": CHECKSUM_PIPER,
     "nota": "masculina pt-BR local",
     "url_onnx": _BASE_CATALOGO
     + "cadu/medium/pt_BR-cadu-medium.onnx",
     "url_json": _BASE_CATALOGO
     + "cadu/medium/pt_BR-cadu-medium.onnx.json"},
    {"id": "pt_BR-jeff-medium", "rotulo": "Jeff",
     "idioma": "pt-BR", "tamanho_mb": 63, "pesado": True,
     "genero": "masculina", "motor": "Piper",
     "fonte": FONTE_PIPER_VOZES,
     "checksum": CHECKSUM_PIPER,
     "nota": "masculina pt-BR local",
     "url_onnx": _BASE_CATALOGO
     + "jeff/medium/pt_BR-jeff-medium.onnx",
     "url_json": _BASE_CATALOGO
     + "jeff/medium/pt_BR-jeff-medium.onnx.json"},
    {"id": "pt_BR-edresson-low", "rotulo": "Edresson",
     "idioma": "pt-BR", "tamanho_mb": 63, "pesado": False,
     "genero": "masculina", "motor": "Piper",
     "fonte": FONTE_PIPER_VOZES,
     "checksum": CHECKSUM_PIPER,
     "nota": "masculina pt-BR local (low)",
     "url_onnx": _BASE_CATALOGO
     + "edresson/low/pt_BR-edresson-low.onnx",
     "url_json": _BASE_CATALOGO
     + "edresson/low/pt_BR-edresson-low.onnx.json"},
)
ARQUIVO_MODELO_ATIVO = "modelo_ativo.json"
# v7.8.2: as 3 medium oficiais que o Senhor
# mandou baixar pra testar (Edresson low fica
# fora: ele pediu as 3 medium).
VOZES_OFICIAIS_3 = (
    "pt_BR-faber-medium", "pt_BR-cadu-medium",
    "pt_BR-jeff-medium")


def catalogo_piper():
    return [dict(item) for item in CATALOGO_PIPER
            if item["idioma"].startswith("pt")]


def _item_catalogo(nome):
    for item in CATALOGO_PIPER:
        if item["id"] == nome:
            return item
    return None


def modelo_ativo_nome(pasta_voz=None):
    pasta_voz = pasta_voz or PASTA_VOZ
    try:
        with open(os.path.join(pasta_voz,
                               ARQUIVO_MODELO_ATIVO),
                  encoding="utf-8") as f:
            nome = str(json.load(f).get("modelo") or "")
        # Catalogo ou voz manual adicionada (v7.8.1).
        if _item_catalogo(nome) \
                or nome in _ids_manuais(pasta_voz):
            return nome
        return ""
    except Exception:
        return ""


def definir_modelo_ativo(nome, pasta_voz=None):
    """Persiste o modelo escolhido (sobrevive a reinicio/
    atualizacao: fica em voz/, fora do zip)."""
    pasta_voz = pasta_voz or PASTA_VOZ
    if not _item_catalogo(nome) \
            and nome not in _ids_manuais(pasta_voz):
        return False
    try:
        os.makedirs(pasta_voz, exist_ok=True)
        destino = os.path.join(pasta_voz,
                               ARQUIVO_MODELO_ATIVO)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"modelo": nome}, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        invalidar_cache_estado()
        return True
    except Exception:
        return False


def _achar_modelo_nome(nome, pasta_voz, home):
    # voz/ primeiro (catalogo), voz/manuais/ por
    # ultimo (manual v7.8.1): copia do catalogo
    # ganha se as duas existirem.
    pastas = _pastas_modelo(pasta_voz, home) \
        + [_pasta_manuais(pasta_voz)]
    for pasta in pastas:
        caminho = os.path.join(pasta, nome + ".onnx")
        if _modelo_valido(caminho):
            return caminho
    return ""


def listar_modelos(pasta_voz=None, home=None):
    """Vozes manuais do Senhor primeiro (v7.8.1,
    pra ele achar a que adicionou), depois o
    catalogo pt-BR, com o estado real de cada
    uma. Manual com nome do catalogo nao duplica:
    o item do catalogo ganha a marca manual."""
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    ativo = modelo_ativo_nome(pasta_voz)
    achado_padrao = _achar_modelo(pasta_voz, home)
    manuais = vozes_manuais(pasta_voz)
    manual_por_id = {m["id"]: m for m in manuais}
    pasta_manuais = os.path.realpath(
        _pasta_manuais(pasta_voz)) + os.sep

    def _ativo(ident, caminho):
        return bool(
            ident == ativo
            or (not ativo and caminho
                and caminho == achado_padrao))

    itens = []
    ids_catalogo = {i["id"] for i in catalogo_piper()}
    for manual in manuais:
        if manual["id"] in ids_catalogo:
            continue
        itens.append({
            "id": manual["id"],
            "rotulo": manual["rotulo"],
            "idioma": manual.get("idioma") or "",
            "tamanho_mb": manual["tamanho_mb"],
            "pesado": manual["tamanho_mb"] >= 50,
            "genero": "manual", "motor": "Piper",
            "fonte": "arquivos seus (manual)",
            "checksum": "",
            "nota": "voz manual adicionada por você",
            "descricao": manual["descricao"],
            "url_onnx": "", "url_json": "",
            "caminho": manual["caminho"],
            "instalado": True, "gerenciado": True,
            "externo": False, "manual": True,
            "ativo": _ativo(manual["id"],
                            manual["caminho"]),
        })
    for item in catalogo_piper():
        caminho = _achar_modelo_nome(
            item["id"], pasta_voz, home)
        gerenciado = bool(caminho) and os.path.realpath(
            caminho).startswith(
                os.path.realpath(pasta_voz) + os.sep)
        eh_manual = bool(
            caminho and os.path.realpath(caminho)
            .startswith(pasta_manuais)
            and item["id"] in manual_por_id)
        itens.append(dict(
            item, caminho=caminho,
            instalado=bool(caminho),
            gerenciado=gerenciado,
            externo=bool(caminho) and not gerenciado,
            manual=eh_manual,
            descricao=_DESCRICAO_MODELO.get(
                item["id"], "masculina pt-BR"),
            ativo=_ativo(item["id"], caminho)))
    return itens


def baixar_modelo(nome, pasta_voz=None, progresso=None,
                  cancelado=None, abridor=None,
                  tamanho_minimo=10 * 1024 * 1024,
                  home=None):
    """Baixa um modelo do catalogo pra voz/, da
    fonte oficial https, conferindo tamanho e
    sha256 publicado. Os dois arquivos so entram
    juntos depois de conferidos (.novo -> destino):
    falha nao deixa voz pela metade nem finge
    instalada. Nao sobrescreve existente, nao
    ativa sozinho. Devolve (ok, mensagem)."""
    item = _item_catalogo(nome)
    if item is None:
        return False, "Modelo fora do catálogo, Senhor."
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    destino = os.path.join(pasta_voz, nome + ".onnx")
    achado = _achar_modelo_nome(nome, pasta_voz, home)
    if achado:
        # Integridade (v7.8.2): instalada de verdade
        # = par valido (tamanho/JSON Piper/pt), nao
        # so arquivo presente. Par quebrado NA
        # pasta voz/ baixa de novo (o velho so sai
        # quando o novo conferido entrar); fora da
        # pasta, nao sobrescrevo o que nao e meu.
        if validar_par_voz_manual(
                achado, achado + ".json").get("ok"):
            return True, ("Já está no PC, Senhor. "
                          "Não baixei de novo.")
        if os.path.realpath(achado) != \
                os.path.realpath(destino):
            return False, (
                "Achei %s no PC mas o par está "
                "quebrado, Senhor, e fora da minha "
                "pasta eu não sobrescrevo."
                % item["rotulo"])
    novos = (destino + ".novo", destino + ".json.novo")
    try:
        os.makedirs(pasta_voz, exist_ok=True)
        livre = shutil.disk_usage(pasta_voz).free
        if livre < (item["tamanho_mb"] + 20) * 1024 * 1024:
            return False, "Sem espaço em disco, Senhor."
        _baixar_arquivo(item["url_onnx"], novos[0],
                        progresso=progresso, faixa=(0, 95),
                        rotulo="Baixando %s..." % item["rotulo"],
                        cancelado=cancelado, abridor=abridor)
        _baixar_arquivo(item["url_json"], novos[1],
                        progresso=progresso, faixa=(95, 100),
                        rotulo="Baixando %s..." % item["rotulo"],
                        cancelado=cancelado, abridor=abridor)
        if os.path.getsize(novos[0]) < tamanho_minimo:
            raise ErroDownloadVoz("modelo incompleto")
        with open(novos[1], encoding="utf-8") as f:
            dados = json.load(f)
        # Integridade alem do checksum (v7.8.2):
        # JSON tem que ser config Piper pt de
        # verdade, senao nao entra como pronta.
        audio = dados.get("audio") \
            if isinstance(dados, dict) else None
        taxa = audio.get("sample_rate") \
            if isinstance(audio, dict) else None
        mapa = dados.get("phoneme_id_map") \
            if isinstance(dados, dict) else None
        espeak = dados.get("espeak") \
            if isinstance(dados, dict) else None
        voz_espeak = espeak.get("voice") \
            if isinstance(espeak, dict) else None
        if isinstance(taxa, bool) \
                or not isinstance(taxa, int) \
                or not 8000 <= taxa <= 48000 \
                or not ((isinstance(mapa, dict)
                         and mapa)
                        or (isinstance(voz_espeak, str)
                            and voz_espeak.strip())):
            raise ErroDownloadVoz(
                "config da voz não é do Piper")
        idioma, _sinais = _idioma_do_par(dados, nome)
        if idioma and not idioma.startswith("pt"):
            raise ErroDownloadVoz(
                "voz baixada não é português (%s)"
                % idioma)
        os.replace(novos[0], destino)
        os.replace(novos[1], destino + ".json")
        invalidar_cache_estado()
        if progresso:
            progresso(100, "%s pronto." % item["rotulo"])
        return True, ("%s baixado e conferido, Senhor. "
                      "Testa aí; usar é outro botão."
                      % item["rotulo"])
    except InterruptedError:
        _limpar_baixa_voz(pasta_voz, novos)
        return False, ("Download cancelado, Senhor. "
                       "Nada ficou instalado.")
    except ErroDownloadVoz as exc:
        _limpar_baixa_voz(pasta_voz, novos)
        return False, ("Não baixou, Senhor: %s. "
                       "Nada ficou instalado." % exc)
    except Exception:
        _limpar_baixa_voz(pasta_voz, novos)
        return False, ("Download falhou, Senhor. "
                       "Nada ficou instalado.")


def estado_tres_oficiais(pasta_voz=None, home=None):
    """Estado real das 3 medium oficiais (v7.8.2):
    instalada so com par valido; faltando soma o
    tamanho pra confirmar antes de baixar."""
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    itens = []
    for nome in VOZES_OFICIAIS_3:
        item = _item_catalogo(nome)
        caminho = _achar_modelo_nome(
            nome, pasta_voz, home)
        instalada = bool(caminho) and \
            validar_par_voz_manual(
                caminho, caminho + ".json").get("ok")
        itens.append({
            "id": nome, "rotulo": item["rotulo"],
            "tamanho_mb": item["tamanho_mb"],
            "instalada": instalada,
            "caminho": caminho if instalada else "",
        })
    faltando = [i for i in itens if not i["instalada"]]
    return {
        "itens": itens, "faltando": faltando,
        "instaladas": len(itens) - len(faltando),
        "total_mb_faltando": sum(
            i["tamanho_mb"] for i in faltando),
    }


def baixar_tres_oficiais(pasta_voz=None, progresso=None,
                         cancelado=None, abridor=None,
                         home=None, baixar_um=None):
    """Baixa Faber/Cadu/Jeff medium (v7.8.2), uma
    por vez da fonte oficial, pulando instalada
    valida e conferindo cada par (checksum da
    fonte + JSON Piper/pt em baixar_modelo).
    Progresso geral com rotulo e tamanho; falha
    numa nao impede as outras; cancelar para.
    Nao ativa nem troca a voz atual. Devolve
    (ok_todas_prontas, mensagem honesta)."""
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    baixar_um = baixar_um or baixar_modelo
    est = estado_tres_oficiais(pasta_voz, home)
    faltando = est["faltando"]
    if not faltando:
        return True, (
            "As 3 vozes oficiais já estão no PC, "
            "Senhor: Faber, Cadu e Jeff. Testa cada "
            "uma na aba Voz — mesma frase curta; "
            "usar é outro botão.")
    try:
        os.makedirs(pasta_voz, exist_ok=True)
        livre = shutil.disk_usage(pasta_voz).free
    except Exception:
        livre = 0
    if livre < (est["total_mb_faltando"] + 20) \
            * 1024 * 1024:
        return False, (
            "Sem espaço em disco pras vozes que "
            "faltam (~%d MB), Senhor. Nada baixei."
            % est["total_mb_faltando"])
    total = len(faltando)
    prontas = [i["rotulo"] for i in est["itens"]
               if i["instalada"]]
    falhas = []
    for indice, item in enumerate(faltando):
        if cancelado is not None and cancelado():
            return False, (
                "Download cancelado, Senhor. Prontas: "
                "%s. Nada troquei na voz atual."
                % (", ".join(prontas) or "nenhuma"))
        base = int(indice * 100 / total)
        teto = int((indice + 1) * 100 / total)
        rotulo = ("Baixando %s (%d de %d, ~%d MB)..."
                  % (item["rotulo"], indice + 1, total,
                     item["tamanho_mb"]))
        if progresso:
            progresso(base, rotulo)

        def _prog(pct, _rotulo="", base=base,
                  teto=teto, rotulo=rotulo):
            if progresso:
                progresso(
                    base + int((teto - base)
                               * max(0, min(100, pct))
                               / 100.0),
                    rotulo)
        try:
            ok, mensagem = baixar_um(
                item["id"], pasta_voz=pasta_voz,
                progresso=_prog, cancelado=cancelado,
                abridor=abridor, home=home)
        except TypeError:
            # baixar_um de teste antigo sem home.
            ok, mensagem = baixar_um(
                item["id"], pasta_voz=pasta_voz,
                progresso=_prog, cancelado=cancelado,
                abridor=abridor)
        except Exception:
            ok, mensagem = False, "download falhou"
        # Confere o efeito, nao o relato: par valido
        # no disco e o que conta como pronta.
        caminho = _achar_modelo_nome(
            item["id"], pasta_voz, home)
        valida = bool(caminho) and \
            validar_par_voz_manual(
                caminho, caminho + ".json").get("ok")
        if ok and valida:
            prontas.append(item["rotulo"])
        else:
            falhas.append(item["rotulo"])
        if progresso:
            progresso(teto, rotulo)
    invalidar_cache_estado()
    if falhas:
        return False, (
            "Não ficaram prontas: %s, Senhor. "
            "Prontas pra testar: %s. A voz atual "
            "não troquei; tenta de novo na aba Voz."
            % (", ".join(falhas),
               ", ".join(prontas) or "nenhuma"))
    return True, (
        "As 3 vozes oficiais estão prontas, Senhor: "
        "Faber, Cadu e Jeff. Testa cada uma na aba "
        "Voz — mesma frase curta; a voz atual não "
        "troquei, usar é outro botão.")


def _limpar_baixa_voz(pasta, novos=()):
    """Apaga parcial/staging da baixa que falhou:
    retomar e baixar de novo limpo, sem resto."""
    for alvo in novos:
        for caminho in (alvo, alvo + ".parcial"):
            try:
                os.remove(caminho)
            except Exception:
                pass
    _limpar_parciais(pasta)


def _limpar_parciais(pasta):
    try:
        for nome in os.listdir(pasta):
            if nome.endswith(".parcial"):
                try:
                    os.remove(os.path.join(pasta, nome))
                except Exception:
                    pass
    except Exception:
        pass


def desinstalar_modelo(nome, pasta_voz=None, home=None):
    """Remove SO o modelo gerenciado em voz/.
    Externo descoberto e protegido. Voz EM USO
    nao desinstala (v7.7.5): troca antes, depois
    desinstala — nada de trocar sozinho escondido.
    Devolve (ok, mensagem, bytes_liberados)."""
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    item = next((i for i in listar_modelos(
        pasta_voz, home) if i["id"] == nome), None)
    # Voz manual (v7.8.1): sai pelo Remover, que
    # tambem limpa o registro. Catalogo segue aqui.
    if item and item.get("manual"):
        return remover_voz_manual(
            nome, pasta_voz=pasta_voz, home=home)
    caminho = _achar_modelo_nome(nome, pasta_voz, home)
    if not caminho:
        return False, "Não está instalado, Senhor.", 0
    if item and item["ativo"]:
        return False, ("%s está em uso, Senhor. Troca "
                       "de voz antes que eu desinstalo."
                       % item["rotulo"]), 0
    if not os.path.realpath(caminho).startswith(
            os.path.realpath(pasta_voz) + os.sep):
        return False, ("Esse modelo está fora da minha "
                       "pasta, Senhor. Não apago."), 0
    liberado = 0
    try:
        for alvo in (caminho, caminho + ".json"):
            if os.path.isfile(alvo):
                liberado += os.path.getsize(alvo)
                os.remove(alvo)
    except Exception:
        return False, "Não consegui desinstalar, Senhor.", 0
    invalidar_cache_estado()
    return True, ("Desinstalado, Senhor. Só o %s saiu."
                  % (item["rotulo"] if item else nome)), \
        liberado


# --------------------------------- voz manual (v7.8.1) --
# Pedido do Senhor: na aba Voz, adicionar
# manualmente pedindo os DOIS arquivos da voz
# Piper (.onnx + .onnx.json); ele verifica se
# pode usar. Verificar = par valido + TESTE
# falando frase curta pela fila unica; so salva
# (copia pra voz/manuais/, fora do zip) se o
# teste passar. Original dele fica onde esta.
def _pasta_manuais(pasta_voz=None):
    return os.path.join(pasta_voz or PASTA_VOZ,
                        PASTA_VOZES_MANUAIS)


def _base_segura(base):
    return bool(re.match(
        r"^[A-Za-z0-9][A-Za-z0-9._-]*$", str(base or ""))
        and ".." not in str(base)
        and not str(base).endswith("."))


def _rotulo_manual(base):
    m = re.match(r"^pt[_-](?:BR|PT)[_-](.+)$",
                 str(base or ""))
    if m:
        nome = re.split(r"[-_]", m.group(1))[0]
        if nome and nome.lower() not in (
                "medium", "low", "high", "x"):
            return "%s (manual)" % nome.capitalize()
    return "%s (manual)" % base


def _familia_idioma(valor, so_nome=False):
    """'pt_BR'/'pt-br'/'Português' -> ('pt',
    'pt-BR'/'pt'). Sem sinal legivel: ('', '')."""
    v = _sem_acento(str(valor or "")).strip().lower()
    v = v.replace("_", "-")
    nomes = {"portuguese": "pt", "portugues": "pt",
             "english": "en", "spanish": "es",
             "espanol": "es", "french": "fr",
             "german": "de", "italian": "it"}
    if v in nomes:
        return nomes[v], nomes[v]
    if so_nome or not v:
        return "", ""
    m = re.match(r"^([a-z]{2,3})(?:-([a-z]{2}))?$", v)
    if not m:
        return "", ""
    familia = m.group(1)
    regiao = (m.group(2) or "").upper()
    return familia, familia + (
        "-" + regiao if regiao else "")


def _idioma_do_par(dados, base):
    """(idioma, familias) pelos sinais do JSON e
    do nome-base. idioma '' = nao deu pra saber
    (nao inventa); 'confuso' = sinais brigando."""
    sinais = {}

    def _juntar(valor, so_nome=False):
        familia, rotulo = _familia_idioma(
            valor, so_nome=so_nome)
        if familia and (familia not in sinais
                        or "-" in rotulo):
            sinais[familia] = rotulo

    lingua = dados.get("language")
    if isinstance(lingua, dict):
        _juntar(lingua.get("code"))
        _juntar(lingua.get("family"))
        _juntar(lingua.get("name_english"),
                so_nome=True)
        _juntar(lingua.get("name_native"),
                so_nome=True)
    elif isinstance(lingua, str):
        _juntar(lingua)
    espeak = dados.get("espeak")
    if isinstance(espeak, dict):
        _juntar(espeak.get("voice"))
    m = re.match(r"^([a-z]{2})[_-]([A-Z]{2})(?:[-_]|$)",
                 str(base or ""))
    if m:
        _juntar("%s_%s" % (m.group(1), m.group(2)))
    if not sinais:
        return "", sinais
    if set(sinais) == {"pt"}:
        return sinais["pt"], sinais
    if "pt" in sinais:
        return "confuso", sinais
    return sorted(sinais.values())[0], sinais


def validar_par_voz_manual(caminho_onnx,
                           caminho_json):
    """Confere o par escolhido, sem salvar nada.
    Devolve dict: ok + info, ou ok=False + erro
    curto em portugues dizendo o que faltou.
    Nunca inclui caminho inteiro (so nome do
    arquivo): diario/log so metadado."""
    def _erro(mensagem):
        return {"ok": False, "erro": mensagem}

    onnx = str(caminho_onnx or "").strip()
    js = str(caminho_json or "").strip()
    if not onnx:
        return _erro(
            "Faltou o arquivo .onnx da voz, Senhor. "
            "Nada salvei.")
    if not js:
        return _erro(
            "Faltou o companheiro .onnx.json da voz, "
            "Senhor. Os dois arquivos andam juntos; "
            "nada salvei.")
    nome_onnx = os.path.basename(onnx)
    nome_json = os.path.basename(js)
    if not nome_onnx.lower().endswith(".onnx") \
            or nome_onnx.lower().endswith(".onnx.json"):
        return _erro(
            "O primeiro arquivo tem que ser o modelo "
            ".onnx, Senhor (veio %s). Nada salvei."
            % nome_onnx)
    if not nome_json.lower().endswith(".onnx.json"):
        return _erro(
            "O segundo arquivo tem que ser o "
            "companheiro .onnx.json, Senhor (veio "
            "%s). Nada salvei." % nome_json)
    base = nome_onnx[:-len(".onnx")]
    base_json = nome_json[:-len(".onnx.json")]
    if base.casefold() != base_json.casefold():
        return _erro(
            "Os nomes não combinam, Senhor: %s pede "
            "o companheiro %s.onnx.json (veio %s). "
            "Nada salvei."
            % (nome_onnx, base, nome_json))
    if not _base_segura(base):
        return _erro(
            "Nome de arquivo estranho pra voz, "
            "Senhor (%s). Renomeia simples, tipo "
            "pt_BR-nome-medium.onnx, e tenta de "
            "novo. Nada salvei." % nome_onnx)
    for caminho, nome in ((onnx, nome_onnx),
                          (js, nome_json)):
        if os.path.isdir(caminho):
            return _erro(
                "%s é uma pasta, Senhor, não arquivo. "
                "Escolhe o arquivo da voz. Nada "
                "salvei." % nome)
        if not os.path.isfile(caminho):
            return _erro(
                "Não achei o arquivo %s, Senhor. "
                "Confere onde ele está e escolhe de "
                "novo. Nada salvei." % nome)
        if not os.access(caminho, os.R_OK):
            return _erro(
                "Não consigo ler o arquivo %s, "
                "Senhor. Nada salvei." % nome)
    try:
        tamanho = os.path.getsize(onnx)
        tamanho_json = os.path.getsize(js)
    except Exception:
        return _erro(
            "Não consegui conferir os arquivos, "
            "Senhor. Nada salvei.")
    if tamanho < TAMANHO_MANUAL_MIN:
        return _erro(
            "O modelo %s é pequeno demais pra ser "
            "voz Piper (%d KB), Senhor — parece "
            "incompleto ou arquivo errado. Nada "
            "salvei." % (nome_onnx, tamanho // 1024))
    if tamanho > TAMANHO_MANUAL_MAX:
        return _erro(
            "O modelo %s é grande demais pra voz "
            "Piper (%d MB), Senhor. Nada salvei."
            % (nome_onnx, tamanho // (1024 * 1024)))
    if tamanho_json <= 0 \
            or tamanho_json > TAMANHO_MANUAL_JSON_MAX:
        return _erro(
            "O companheiro %s tem tamanho estranho "
            "pra config do Piper, Senhor. Nada "
            "salvei." % nome_json)
    try:
        with open(onnx, "rb") as f:
            if not f.read(1):
                raise ValueError("vazio")
        with open(js, encoding="utf-8") as f:
            dados = json.load(f)
    except ValueError:
        return _erro(
            "O companheiro %s não é um JSON válido, "
            "Senhor. Nada salvei." % nome_json)
    except Exception:
        return _erro(
            "Não consegui ler os arquivos da voz, "
            "Senhor. Nada salvei.")
    if not isinstance(dados, dict):
        return _erro(
            "O companheiro %s não parece config do "
            "Piper, Senhor. Nada salvei." % nome_json)
    audio = dados.get("audio")
    taxa = audio.get("sample_rate") \
        if isinstance(audio, dict) else None
    if isinstance(taxa, bool) \
            or not isinstance(taxa, int) \
            or not 8000 <= taxa <= 48000:
        return _erro(
            "O companheiro %s não parece config do "
            "Piper, Senhor: falta audio/sample_rate. "
            "Nada salvei." % nome_json)
    mapa = dados.get("phoneme_id_map")
    espeak = dados.get("espeak")
    voz_espeak = espeak.get("voice") \
        if isinstance(espeak, dict) else None
    if not (isinstance(mapa, dict) and mapa) \
            and not (isinstance(voz_espeak, str)
                     and voz_espeak.strip()):
        return _erro(
            "O companheiro %s não parece config do "
            "Piper, Senhor: falta phoneme_id_map ou "
            "espeak/voice. Nada salvei." % nome_json)
    lingua = dados.get("language")
    if lingua is not None and not isinstance(
            lingua, (dict, str)):
        return _erro(
            "O companheiro %s tem language estranho, "
            "Senhor. Nada salvei." % nome_json)
    idioma, sinais = _idioma_do_par(dados, base)
    if idioma == "confuso":
        return _erro(
            "O idioma no arquivo está confuso, "
            "Senhor (%s). Não vou inventar; nada "
            "salvei." % ", ".join(sorted(
                sinais.values())))
    if idioma and not idioma.startswith("pt"):
        return _erro(
            "Essa voz não é português, Senhor: o "
            "arquivo diz %s. Só uso voz em "
            "português; nada salvei." % idioma)
    return {
        "ok": True, "base": base,
        "rotulo": _rotulo_manual(base),
        "idioma": idioma,
        "tamanho_mb": max(
            1, round(tamanho / (1024 * 1024))),
        "tamanho_bytes": tamanho,
        "tamanho_json_bytes": tamanho_json,
        "sample_rate": taxa,
    }


def _ler_registro_manuais(pasta_voz=None):
    try:
        with open(os.path.join(
                pasta_voz or PASTA_VOZ,
                ARQUIVO_VOZES_MANUAIS),
                encoding="utf-8") as f:
            dados = json.load(f)
        itens = dados.get("vozes") \
            if isinstance(dados, dict) else []
    except Exception:
        itens = []
    return [i for i in itens
            if isinstance(i, dict)
            and _base_segura(i.get("id"))]


def _salvar_registro_manuais(itens, pasta_voz=None):
    pasta_voz = pasta_voz or PASTA_VOZ
    try:
        os.makedirs(pasta_voz, exist_ok=True)
        destino = os.path.join(
            pasta_voz, ARQUIVO_VOZES_MANUAIS)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"vozes": itens}, f,
                      ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


def vozes_manuais(pasta_voz=None):
    """Vozes manuais salvas de verdade em
    voz/manuais/: o par no disco manda (registro
    so guarda metadado). Par quebrado nao aparece
    como instalada."""
    pasta = _pasta_manuais(pasta_voz)
    registro = {i["id"]: i for i in
                _ler_registro_manuais(pasta_voz)}
    itens = []
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        nomes = []
    for nome in nomes:
        if not nome.lower().endswith(".onnx") \
                or nome.lower().endswith(".onnx.json"):
            continue
        caminho = os.path.join(pasta, nome)
        info = validar_par_voz_manual(
            caminho, caminho + ".json")
        if not info.get("ok"):
            continue
        meta = registro.get(info["base"]) or {}
        idioma = info["idioma"] \
            or str(meta.get("idioma") or "")
        itens.append({
            "id": info["base"],
            "rotulo": info["rotulo"],
            "idioma": idioma,
            "tamanho_mb": info["tamanho_mb"],
            "caminho": caminho, "manual": True,
            "adicionada_em": str(
                meta.get("adicionada_em") or ""),
            "descricao": (
                "voz manual sua em português"
                if idioma.startswith("pt") else
                "voz manual sua, idioma não "
                "confirmado no arquivo"),
        })
    return itens


def _ids_manuais(pasta_voz=None):
    return {i["id"] for i in vozes_manuais(pasta_voz)}


def testar_modelo_falando(caminho_onnx,
                          caminho_json=None,
                          pasta_voz=None, binario=None,
                          player_prefixo=None,
                          volume=VOLUME_PADRAO,
                          velocidade=VELOCIDADE_PADRAO,
                          tom=TOM_PADRAO,
                          pausa=PAUSA_PADRAO,
                          frase=FRASE_TESTE,
                          timeout=120):
    """Teste de verdade ANTES de salvar (v7.8.1):
    fala a frase curta com o Piper existente,
    pela fila unica (uma voz so), e espera o
    fim. (True, '') so se falou; senao causa
    curta. Sem Piper, confessa e nao salva."""
    comando = binario or estado(pasta_voz)["comando"]
    if not comando:
        return False, (
            "Falta o Piper no PC, Senhor. Baixa ele "
            "na aba Voz primeiro que eu testo e "
            "salvo a voz manual.")
    erros = []
    servico = ServicoVoz(
        pasta_voz=pasta_voz,
        ao_erro=erros.append, volume=volume,
        velocidade=velocidade, tom=tom, pausa=pausa,
        binario=comando, modelo=caminho_onnx,
        config=caminho_json,
        player_prefixo=player_prefixo)
    ok = servico.falar_e_esperar(
        [frase], urgente=True,
        origem="teste-manual", timeout=timeout)
    if ok:
        return True, ""
    mensagem = erros[0] if erros else (
        "A voz não falou no teste, Senhor.")
    return False, mensagem.replace(
        ", Carlos", ", Senhor")


def adicionar_voz_manual(caminho_onnx, caminho_json,
                         pasta_voz=None, testar=None,
                         binario=None,
                         player_prefixo=None,
                         volume=VOLUME_PADRAO,
                         velocidade=VELOCIDADE_PADRAO,
                         tom=TOM_PADRAO,
                         pausa=PAUSA_PADRAO):
    """Fluxo inteiro: valida o par, testa falando
    e SO entao copia pra voz/manuais/ + registro.
    Falha em qualquer passo: nada salvo, nenhuma
    voz existente apagada/sobrescrita, original
    intacto. Devolve (ok, mensagem, info)."""
    pasta_voz = pasta_voz or PASTA_VOZ
    info = validar_par_voz_manual(
        caminho_onnx, caminho_json)
    if not info.get("ok"):
        return False, info["erro"], info
    info = dict(info, caminho_onnx=caminho_onnx,
                caminho_json=caminho_json)
    base = info["base"]
    destino = os.path.join(
        _pasta_manuais(pasta_voz), base + ".onnx")
    if base in _ids_manuais(pasta_voz):
        return False, (
            "Essa voz manual já está adicionada, "
            "Senhor. Não sobrescrevi nada; testa "
            "ou usa ela na lista."), info
    if os.path.exists(destino) \
            or os.path.exists(destino + ".json"):
        return False, (
            "Já há arquivo com esse nome na pasta "
            "das vozes manuais, Senhor. Não "
            "sobrescrevo; renomeia a voz ou remove "
            "a antiga primeiro."), info
    if _item_catalogo(base) and _achar_modelo_nome(
            base, pasta_voz, os.path.expanduser("~")):
        return False, (
            "Essa voz já está instalada pelo "
            "catálogo, Senhor. Não dupliquei nada; "
            "testa ou usa ela na lista."), info
    # Teste falando ANTES de salvar, sempre.
    try:
        if callable(testar):
            ok, mensagem = testar(info)
        else:
            ok, mensagem = testar_modelo_falando(
                caminho_onnx, caminho_json,
                pasta_voz=pasta_voz, binario=binario,
                player_prefixo=player_prefixo,
                volume=volume, velocidade=velocidade,
                tom=tom, pausa=pausa)
    except Exception:
        ok, mensagem = False, (
            "O teste da voz tropeçou, Senhor.")
    if not ok:
        if "nada salvei" not in mensagem.lower():
            mensagem = mensagem.rstrip() \
                + " Nada salvei, Senhor."
        return False, mensagem, info
    # Teste passou: copia o par junto (staging ->
    # destino), registra metadado e confere o
    # efeito no disco antes de confirmar.
    pasta = _pasta_manuais(pasta_voz)
    staging = (destino + ".novo",
               destino + ".json.novo")
    try:
        os.makedirs(pasta, exist_ok=True)
        shutil.copyfile(caminho_onnx, staging[0])
        shutil.copyfile(caminho_json, staging[1])
        if os.path.getsize(staging[0]) \
                != info["tamanho_bytes"] \
                or os.path.getsize(staging[1]) \
                != info["tamanho_json_bytes"]:
            raise OSError("copia incompleta")
        if os.path.exists(destino) \
                or os.path.exists(destino + ".json"):
            raise FileExistsError(base)
        os.replace(staging[0], destino)
        os.replace(staging[1], destino + ".json")
    except FileExistsError:
        for alvo in staging:
            try:
                os.remove(alvo)
            except Exception:
                pass
        return False, (
            "Já há arquivo com esse nome na pasta "
            "das vozes manuais, Senhor. Não "
            "sobrescrevi nada."), info
    except Exception:
        for alvo in staging + (destino,
                              destino + ".json"):
            try:
                os.remove(alvo)
            except Exception:
                pass
        return False, (
            "A voz falou no teste, mas não consegui "
            "copiar os arquivos, Senhor. Nada ficou "
            "salvo pela metade."), info
    registro = [i for i in _ler_registro_manuais(
        pasta_voz) if i["id"] != base]
    registro.append({
        "id": base, "rotulo": info["rotulo"],
        "idioma": info["idioma"],
        "tamanho_mb": info["tamanho_mb"],
        "adicionada_em": time.strftime(
            "%Y-%m-%dT%H:%M:%S"),
    })
    if not _salvar_registro_manuais(
            registro, pasta_voz) \
            or base not in _ids_manuais(pasta_voz):
        for alvo in (destino, destino + ".json"):
            try:
                os.remove(alvo)
            except Exception:
                pass
        _salvar_registro_manuais(
            [i for i in registro if i["id"] != base],
            pasta_voz)
        return False, (
            "A voz falou no teste, mas não consegui "
            "registrar ela, Senhor. Nada ficou salvo "
            "pela metade."), info
    invalidar_cache_estado()
    mensagem = (
        "Voz %s adicionada, Senhor: verifiquei os "
        "dois arquivos e ela falou no teste. Está "
        "na lista com Testar, Usar e Remover."
        % info["rotulo"])
    if not info["idioma"]:
        mensagem += (
            " Não deu pra saber o idioma pelo "
            "arquivo; confere ouvindo no Testar.")
    return True, mensagem, dict(info, caminho=destino)


def remover_voz_manual(nome, pasta_voz=None,
                       home=None):
    """Remove SO voz manual (v7.8.1): par em
    voz/manuais/ + registro. Catalogo/externa nao
    sai por aqui; em uso protege (troca antes).
    Devolve (ok, mensagem, bytes_liberados)."""
    pasta_voz = pasta_voz or PASTA_VOZ
    home = home or os.path.expanduser("~")
    if not _base_segura(nome) \
            or nome not in _ids_manuais(pasta_voz):
        return False, (
            "Essa não é voz manual, Senhor. Só "
            "removo por aqui a que o senhor "
            "adicionou; a do catálogo usa "
            "Desinstalar."), 0
    item = next((i for i in listar_modelos(
        pasta_voz, home) if i["id"] == nome), None)
    if item and item["ativo"]:
        return False, (
            "%s está em uso, Senhor. Troca de voz "
            "antes que eu removo."
            % item["rotulo"]), 0
    destino = os.path.join(
        _pasta_manuais(pasta_voz), nome + ".onnx")
    if not os.path.realpath(destino).startswith(
            os.path.realpath(_pasta_manuais(pasta_voz))
            + os.sep):
        return False, (
            "Não removi, Senhor: caminho fora da "
            "pasta das vozes manuais."), 0
    liberado = 0
    try:
        for alvo in (destino, destino + ".json"):
            if os.path.isfile(alvo):
                liberado += os.path.getsize(alvo)
                os.remove(alvo)
    except Exception:
        return False, (
            "Não consegui remover a voz manual, "
            "Senhor."), 0
    _salvar_registro_manuais(
        [i for i in _ler_registro_manuais(pasta_voz)
         if i["id"] != nome], pasta_voz)
    ultima = ultima_testada(pasta_voz)
    if ultima.get("chave") in (
            "modelo:" + nome, "manual:" + nome):
        dados = carregar_estado_voz(pasta_voz)
        dados["ultima_testada"] = {}
        _salvar_estado_voz(dados, pasta_voz)
    invalidar_cache_estado()
    if os.path.exists(destino) \
            or os.path.exists(destino + ".json"):
        return False, (
            "Não consegui remover tudo da voz "
            "manual, Senhor."), 0
    return True, (
        "Voz manual %s removida, Senhor. Só ela "
        "saiu." % _rotulo_manual(nome)), liberado


# --------------------------------- escolha mordomo (v7.6.8) --
def _caminho_estado_voz(pasta_voz=None):
    return os.path.join(pasta_voz or PASTA_VOZ,
                        ARQUIVO_ESTADO_VOZ)


def carregar_estado_voz(pasta_voz=None):
    """Tom/pausa salvos + ultima candidata testada.
    Fica em voz/ (fora do zip, sobrevive ao update).
    Sem arquivo: padrao de sempre, nada inventado."""
    try:
        with open(_caminho_estado_voz(pasta_voz),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if not isinstance(dados, dict):
            dados = {}
    except Exception:
        dados = {}
    ultima = dados.get("ultima_testada")
    if not isinstance(ultima, dict) \
            or not ultima.get("chave"):
        ultima = {}
    return {
        "tom": normalizar_tom(dados.get("tom")),
        "pausa": normalizar_pausa(dados.get("pausa")),
        "ultima_testada": ultima,
        # v7.8.5: interruptor do Catalogo. Estado
        # antigo sem o campo (ou valor torto) =
        # DESLIGADO: indisponivel nasce escondida.
        "mostrar_indisponiveis_catalogo":
            dados.get(
                "mostrar_indisponiveis_catalogo")
            is True,
    }


def _salvar_estado_voz(dados, pasta_voz=None):
    pasta_voz = pasta_voz or PASTA_VOZ
    try:
        os.makedirs(pasta_voz, exist_ok=True)
        destino = _caminho_estado_voz(pasta_voz)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


def ajustes_voz(pasta_voz=None):
    estado = carregar_estado_voz(pasta_voz)
    return {"tom": estado["tom"],
            "pausa": estado["pausa"]}


def salvar_ajustes_voz(tom=None, pausa=None,
                       pasta_voz=None):
    """Salva SO quando ele manda (Salvar ajuste /
    comando). Testar ajuste nao passa por aqui."""
    dados = carregar_estado_voz(pasta_voz)
    if tom is not None:
        dados["tom"] = normalizar_tom(tom)
    if pausa is not None:
        dados["pausa"] = normalizar_pausa(pausa)
    return _salvar_estado_voz(dados, pasta_voz)


def registrar_ultima_testada(chave, rotulo,
                             pasta_voz=None):
    """Marca qual candidata foi testada por ultimo.
    Testar NAO troca a voz ativa nem salva ajuste:
    so lembra pra tela mostrar e pro 'usa essa voz'."""
    dados = carregar_estado_voz(pasta_voz)
    dados["ultima_testada"] = {
        "chave": str(chave or ""),
        "rotulo": str(rotulo or ""),
    }
    return _salvar_estado_voz(dados, pasta_voz)


def ultima_testada(pasta_voz=None):
    return carregar_estado_voz(
        pasta_voz)["ultima_testada"]


# ----- Catalogo sem poluicao (v7.8.5) -----
def mostrar_indisponiveis_catalogo(pasta_voz=None):
    """Escolha do interruptor, em voz/ (fora do
    zip, sobrevive a restart/update). Padrao
    DESLIGADO, inclusive estado antigo sem o
    campo."""
    return bool(carregar_estado_voz(pasta_voz).get(
        "mostrar_indisponiveis_catalogo"))


def salvar_mostrar_indisponiveis_catalogo(
        mostrar, pasta_voz=None):
    """Grava SO o interruptor, preservando tom/
    pausa/ultima testada do mesmo arquivo."""
    dados = carregar_estado_voz(pasta_voz)
    dados["mostrar_indisponiveis_catalogo"] = \
        bool(mostrar)
    return _salvar_estado_voz(dados, pasta_voz)


def filtrar_catalogo_vozes(itens,
                           mostrar_indisponiveis=False):
    """(visiveis, contagem) do Catalogo, puro.

    Ordem honesta: instalada/testavel primeiro,
    baixavel de verdade depois, indisponivel por
    ultimo — e indisponivel so entra se o
    interruptor estiver ligado (desligado, ela e
    escondida e contada, sem sumir do total).
    Dentro de cada grupo a ordem original fica
    (manual primeiro, como sempre)."""
    itens = list(itens or [])

    def _grupo(item):
        if not item.get("disponivel"):
            return 2
        return 0 if item.get("instalado") else 1

    ordenados = sorted(itens, key=_grupo)
    instaladas = sum(
        1 for i in itens
        if i.get("disponivel") and i.get("instalado"))
    baixaveis = sum(
        1 for i in itens
        if i.get("disponivel")
        and not i.get("instalado"))
    indisponiveis = sum(
        1 for i in itens if not i.get("disponivel"))
    if mostrar_indisponiveis:
        visiveis = ordenados
        escondidas = 0
    else:
        visiveis = [i for i in ordenados
                    if i.get("disponivel")]
        escondidas = indisponiveis
    contagem = {
        "total": len(itens),
        "prontas_baixaveis": instaladas + baixaveis,
        "instaladas": instaladas,
        "baixaveis": baixaveis,
        "indisponiveis": indisponiveis,
        "escondidas": escondidas,
        "visiveis": len(visiveis),
    }
    return visiveis, contagem


def texto_contagem_catalogo(contagem,
                            mostrar_indisponiveis=False):
    """Contagem honesta pra tela, curta."""
    prontas = int(contagem.get(
        "prontas_baixaveis") or 0)
    indisp = int(contagem.get("indisponiveis") or 0)
    texto = ("%d %s" % (
        prontas,
        "voz pronta/baixável" if prontas == 1
        else "vozes prontas/baixáveis"))
    if indisp:
        if mostrar_indisponiveis:
            texto += " · %d %s" % (
                indisp,
                "indisponível mostrada"
                if indisp == 1
                else "indisponíveis mostradas")
        else:
            texto += " · %d %s" % (
                indisp,
                "indisponível escondida"
                if indisp == 1
                else "indisponíveis escondidas")
    return texto


def paginar_catalogo(itens, pagina, por_pagina):
    """(fatia, pagina_ok, total_paginas), puro.

    Pagina fora do alcance (ex.: estava na 5 com
    indisponiveis e desligou o interruptor) volta
    pra ultima pagina REAL — sem pagina vazia/
    fantasma. Lista vazia = pagina 1 de 1 vazia,
    pra tela confessar em vez de quebrar."""
    itens = list(itens or [])
    por_pagina = max(1, int(por_pagina or 1))
    total_paginas = max(
        1, (len(itens) + por_pagina - 1)
        // por_pagina)
    try:
        pagina = int(pagina)
    except Exception:
        pagina = 0
    pagina = max(0, min(pagina, total_paginas - 1))
    inicio = pagina * por_pagina
    return (itens[inicio:inicio + por_pagina],
            pagina, total_paginas)


_DESCRICAO_MODELO = {
    "pt_BR-faber-medium":
        "masculina grave, a mordomo de sempre",
    "pt_BR-cadu-medium": "masculina pt-BR, compara aí",
    "pt_BR-jeff-medium": "masculina pt-BR, compara aí",
    "pt_BR-edresson-low":
        "masculina pt-BR leve, compara aí",
}


def candidatas_mordomo(pasta_voz=None, home=None,
                       pasta_motores=None):
    """Lista guiada (v7.7.5: 10 vozes pt-BR —
    Piper 4 + Edge 3 + Kokoro 3, masculinas
    primeiro): Piper pt-BR
    masculinas primeiro (descobertas no PC antes de
    oferecer download), Edge/Kokoro so porque ja ha
    suporte, com peso/aviso. Nada baixa aqui."""
    pasta_voz = pasta_voz or PASTA_VOZ
    try:
        import motores_voz as _motores
        motor_ativo = _motores.motor_ativo(pasta_motores)
        motores = {m["id"]: m for m in
                   _motores.listar(pasta_motores)}
    except Exception:
        motor_ativo = "piper"
        motores = {}
    ultima = ultima_testada(pasta_voz).get("chave", "")
    candidatas = []
    for item in listar_modelos(pasta_voz, home):
        chave = "modelo:" + item["id"]
        eh_manual = bool(item.get("manual"))
        candidatas.append({
            "chave": chave, "tipo": "modelo",
            "id": item["id"],
            # Manual ja traz "(manual)" no rotulo;
            # catalogo ganha "(Piper)" como sempre.
            "rotulo": (
                item["rotulo"]
                if "(manual)" in item["rotulo"]
                else item["rotulo"] + " (manual)")
            if eh_manual
            else item["rotulo"] + " (Piper)",
            "descricao": item.get("descricao") or
            _DESCRICAO_MODELO.get(
                item["id"], "masculina pt-BR"),
            "tamanho_mb": item["tamanho_mb"],
            "instalado": item["instalado"],
            "externo": item["externo"],
            "caminho": item["caminho"],
            "ativo": bool(item["ativo"]
                          and motor_ativo == "piper"),
            "ultima_testada": chave == ultima,
            "nuvem": False, "pesado": item["pesado"],
            # Piper pt-BR oficial: so masculinas
            # (conferido; feminina e Edge/Kokoro).
            # Manual: genero nao inventado.
            "genero": "manual" if eh_manual
            else "masculina", "motor": "Piper",
            "manual": eh_manual,
            "idioma": item.get("idioma") or "",
            "fonte": item.get("fonte", ""),
            "checksum": item.get("checksum", ""),
            "nota_baixar": "adicionada por você"
            if eh_manual else "baixa só esta voz",
        })
    # Todas as vozes pt-BR reais de cada motor
    # (Edge 3 nuvem, Kokoro 3 local pesado).
    # ThalitaNeural saiu: o servico aposentou;
    # ficou ThalitaMultilingualNeural.
    # Masculinas primeiro (mordomo), femininas
    # depois; Piper ja veio no topo. Chave:
    # motor:<motor>:<voz>. Baixar/desinstalar e do
    # motor (voz de nuvem nao tem arquivo proprio).
    try:
        import motores_voz as _mv
    except Exception:
        _mv = None
    extras = []
    for motor_id in ("edge", "kokoro"):
        item = motores.get(motor_id)
        if not item or _mv is None:
            continue
        voz_ativa = _mv.voz_do_motor(motor_id,
                                     pasta_motores)
        for voz in _mv.vozes_motor(motor_id):
            chave = "motor:%s:%s" % (motor_id, voz["id"])
            if motor_id == "edge":
                descricao = (
                    voz["genero"]
                    + " nuvem; o texto sai do PC")
            else:
                descricao = (
                    voz["genero"]
                    + " local pesada; pode demorar "
                      "no A10")
            extras.append({
                "chave": chave, "tipo": "motor",
                "id": motor_id, "voz": voz["id"],
                "rotulo": "%s %s" % (
                    item["rotulo"], voz["rotulo"]),
                "descricao": descricao,
                "tamanho_mb": item["tamanho_mb"],
                "instalado": item["instalado"],
                "externo": False, "caminho": "",
                "ativo": bool(
                    motor_ativo == motor_id
                    and voz_ativa == voz["id"]),
                "ultima_testada": chave == ultima,
                "nuvem": not item["local"],
                "pesado": motor_id == "kokoro",
                "genero": voz["genero"],
                "motor": item["rotulo"],
                "fonte": item.get("fonte", ""),
                "checksum": item.get("checksum", ""),
                "nota_baixar": (
                    "instala o motor Edge; a voz é "
                    "nuvem, sem arquivo próprio"
                    if motor_id == "edge" else
                    "instala o motor Kokoro inteiro "
                    "(pesado); as 3 vozes vêm juntas"),
                "_masculina": voz["genero"]
                == "masculina",
            })
    extras.sort(key=lambda c: not c["_masculina"])
    for candidata in extras:
        candidata.pop("_masculina", None)
    candidatas.extend(extras)
    return candidatas


def proxima_candidata(pasta_voz=None, home=None,
                      pasta_motores=None):
    """Proxima candidata INSTALADA depois da ultima
    testada (ciclo). Nao instalada nunca entra no
    ciclo: testar nao baixa nada. None se nenhuma
    instalada."""
    instaladas = [c for c in candidatas_mordomo(
        pasta_voz, home, pasta_motores)
        if c["instalado"]]
    if not instaladas:
        return None
    ultima = ultima_testada(pasta_voz).get("chave", "")
    chaves = [c["chave"] for c in instaladas]
    if ultima in chaves:
        indice = (chaves.index(ultima) + 1) \
            % len(instaladas)
        return instaladas[indice]
    return instaladas[0]


def aplicar_tom_wav(caminho, fator):
    """Altura do wav por re-amostragem (stdlib).
    fator < 1 = mais grave e um pouco mais longo.
    Limite seguro 0.82-1.0; fora disso ou formato
    estranho, nao mexe (voz original toca igual).
    Devolve True se aplicou."""
    try:
        fator = float(fator)
    except Exception:
        return False
    if fator >= 0.999 or fator < 0.82:
        return False
    import array
    import wave
    try:
        with wave.open(caminho, "rb") as origem:
            canais = origem.getnchannels()
            largura = origem.getsampwidth()
            taxa = origem.getframerate()
            quadros = origem.readframes(
                origem.getnframes())
        if largura != 2 or canais not in (1, 2) \
                or not quadros:
            return False
        amostras = array.array("h")
        amostras.frombytes(quadros[:len(quadros)
                                    - len(quadros) % 2])
        total_quadros = len(amostras) // canais
        if total_quadros < 100:
            return False
        novo_total = int(total_quadros / fator)
        saida = array.array("h", bytes(
            2 * novo_total * canais))
        for i in range(novo_total):
            pos = i * fator
            base = int(pos)
            frac = pos - base
            seguinte = min(base + 1, total_quadros - 1)
            for canal in range(canais):
                a = amostras[base * canais + canal]
                b = amostras[seguinte * canais + canal]
                saida[i * canais + canal] = int(
                    a + (b - a) * frac)
        tmp = caminho + ".tom"
        with wave.open(tmp, "wb") as destino:
            destino.setnchannels(canais)
            destino.setsampwidth(largura)
            destino.setframerate(taxa)
            destino.writeframes(saida.tobytes())
        os.replace(tmp, caminho)
        return True
    except Exception:
        try:
            os.remove(caminho + ".tom")
        except Exception:
            pass
        return False
