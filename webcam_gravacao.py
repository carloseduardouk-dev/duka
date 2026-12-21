# webcam_gravacao.py — Ultron v7.4.8 (base v6.6)
# v7.4.8: gravacao OpenCV alimenta o ultimo quadro
# em memoria dos olhos (~1x/s), entao foto pedida
# nao falha "camera ocupada". Modo ffmpeg nao tem
# quadro em memoria: foto confessa curto, honesto.
# Gravacao da webcam (SO VIDEO, sem audio) de tres jeitos:
#   1. botao Gravar/Parar em Configuracoes > Habilidades > Dispositivos
#   2. comando no chat ("grava minha webcam" / "para de gravar")
#   3. agendamento (tela ou chat), unico ou recorrente semanal
#      (dias da semana / todo dia / dias uteis), salvo em JSON local.
#
# Motor: tenta OpenCV (cv2.VideoCapture + VideoWriter mp4v); se o
# OpenCV nao existir ou nao abrir a camera/o arquivo, tenta ffmpeg
# com entrada v4l2 (/dev/video0). Se nenhum existir, avisa para
# instalar o ffmpeg (sudo apt install ffmpeg) e nao quebra nada.
# Nada e obrigatorio instalar: sem os dois, o resto do Ultron segue.
#
# Qualidade moderada de proposito (gravacao longa nao pode encher o
# disco): 640x480, ~20 fps. No ffmpeg, libx264 CRF 28 quando existe
# (senao mpeg4); no OpenCV pede 640x480 a camera, sem exigir — se a
# camera entregar outro tamanho, grava no tamanho que ela entregar.
# Estimativa honesta: ~0,1 a 0,6 GB por hora (cena parada gasta bem
# menos que cena com muito movimento).
#
# Arquivos divididos de 1 em 1 hora: cada arquivo tem no maximo 1h,
# nomeado pela hora em que comecou (ultron-webcam-AAAA-MM-DD-HHMM.mp4).
# Ex.: todo dia 06:00-12:00 gera -0600, -0700, ..., -1100 (6 arquivos);
# dias uteis 12:00-00:00 gera -1200, ..., -2300 (12 arquivos). A troca
# de arquivo fecha o da hora e abre o proximo na hora (OpenCV troca o
# VideoWriter mantendo a camera aberta; ffmpeg encerra o processo da
# hora com 'q' e abre outro — pausa de fracao de segundo).
#
# Agendamento so dispara com o Ultron ABERTO (nao ha servico em
# segundo plano). Se o Ultron abrir no meio da janela agendada, a
# gravacao comeca atrasada, so pelo tempo que resta, e avisa no chat.
# Janela que ja acabou nao grava retroativo: ocorrencia perdida e
# pulada (a recorrente segue para a proxima). Termino <= inicio =
# termina no dia seguinte (12:00-00:00 = 12h, ate o fim do dia;
# 23:00-01:00 cruza a meia-noite). Horarios iguais sao recusados e a
# janela maxima e de 12 horas (protecao contra erro de digitacao e
# disco cheio). Sem dia marcado na tela = agendamento unico (hoje, ou
# amanha se o inicio ja passou); com dias marcados = repete toda
# semana nesses dias, ate cancelar.
#
# Na v6.6: configuracao local (webcam_config.json ao lado dos .py)
# com pasta de gravacoes escolhivel (padrao ~/Videos), retencao em
# dias (padrao 7, minimo 1) com limpeza automatica SO dos arquivos
# ultron-webcam-*.mp4 antigos da pasta atual (ao abrir o Ultron e ao
# terminar cada gravacao; nunca o arquivo gravando nem pendente de
# envio pro Drive), e liberadores de camera (a pre-visualizacao da
# tela Protecao com rosto solta a camera antes de gravar: a
# gravacao tem prioridade). O envio pro Drive vive em drive_envio.py
# (rclone, fila persistente); aqui so enfileiramos cada arquivo de
# 1h quando ele fecha.
#
# Este modulo nao usa Qt: roda em threads proprias e avisa por
# ouvintes (callbacks). Quem chama da interface (habilidades.py /
# entalho.py) transforma o aviso em sinal Qt para nao mexer na tela
# de outra thread.
import importlib.util
import json
import os
import re
import shutil
import stat as _stat
import subprocess
import threading
import time
import unicodedata
import uuid
from collections import deque
from datetime import datetime, timedelta

DISPOSITIVO_VIDEO = "/dev/video0"
DURACAO_SEGMENTO_S = 3600          # arquivos de no maximo 1 hora
DURACAO_MAXIMA_JANELA_MIN = 12 * 60
LARGURA, ALTURA, FPS = 640, 480, 20
ARQUIVO_AGENDAMENTOS = "webcam_agendamentos.json"
ARQUIVO_CONFIG = "webcam_config.json"
RETENCAO_PADRAO_DIAS = 7
RETENCAO_MINIMA_DIAS = 1
RETENCAO_MAXIMA_DIAS = 365
PASTA_NUVEM_PADRAO = "Ultron Webcam"
PASTA_DRIVE_PADRAO = PASTA_NUVEM_PADRAO   # nome antigo
# Padroes do Ultron na pasta de gravacoes: gravacao continua,
# clipe do modo vigia, foto de rosto e miniatura do clipe.
# A limpeza automatica e o total de espaco olham SO esses nomes.
_PADRAO_GRAVACAO = re.compile(
    r"^ultron-(webcam|vigia)-.*\.mp4$"
    r"|^ultron-(rosto|vigia)-.*\.jpg$")

DIAS_CURTO = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
DIAS_LONGO = ["segunda", "terça", "quarta", "quinta", "sexta",
              "sábado", "domingo"]


# ------------------------------------------------------------------
# Utilidades
# ------------------------------------------------------------------
def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto or "")
                   if unicodedata.category(c) != "Mn")


def pasta_videos(home=None):
    """~/Vídeos ou ~/Videos, a que existir; se nenhuma, cria ~/Vídeos."""
    home = home or os.path.expanduser("~")
    for nome in ("Vídeos", "Videos"):
        caminho = os.path.join(home, nome)
        if os.path.isdir(caminho):
            return caminho
    caminho = os.path.join(home, "Vídeos")
    try:
        os.makedirs(caminho, exist_ok=True)
    except Exception:
        pass
    return caminho


def caminho_segmento(pasta, quando):
    """Nome com data/hora do inicio do arquivo, sem sobrescrever."""
    base = "ultron-webcam-%s" % quando.strftime("%Y-%m-%d-%H%M")
    caminho = os.path.join(pasta, base + ".mp4")
    sufixo = 2
    while os.path.exists(caminho):
        caminho = os.path.join(pasta, "%s-%d.mp4" % (base, sufixo))
        sufixo += 1
    return caminho


def formatar_duracao(segundos):
    segundos = max(0, int(segundos))
    h, resto = divmod(segundos, 3600)
    m, s = divmod(resto, 60)
    if h:
        return "%d:%02d:%02d" % (h, m, s)
    return "%02d:%02d" % (m, s)


def rotulo_dias(dias):
    """[0..4] -> 'Dias úteis'; todos -> 'Todo dia'; [] -> 'Uma vez'."""
    dias = sorted(set(int(d) for d in (dias or [])))
    if not dias:
        return "Uma vez"
    if dias == list(range(7)):
        return "Todo dia"
    if dias == list(range(5)):
        return "Dias úteis"
    if dias == [5, 6]:
        return "Fim de semana"
    return ", ".join(DIAS_CURTO[d] for d in dias)


def _minutos(hora_texto):
    h, m = hora_texto.split(":")
    return int(h) * 60 + int(m)


def validar_janela(hora_inicio, hora_fim):
    """Devolve (duracao_min, erro). Termino <= inicio = dia seguinte."""
    try:
        ini, fim = _minutos(hora_inicio), _minutos(hora_fim)
    except Exception:
        return None, "Horário inválido: use HH:MM (ex.: 14:00)."
    if ini == fim:
        return None, ("Início e término iguais (%s) não dá: "
                      "escolha um término diferente." % hora_inicio)
    duracao = fim - ini
    if duracao <= 0:
        duracao += 24 * 60   # cruza a meia-noite (12:00-00:00 = 12h)
    if duracao > DURACAO_MAXIMA_JANELA_MIN:
        return None, ("Janela de %s é longa demais (máximo 12 horas por "
                      "agendamento). Confira os horários."
                      % formatar_duracao(duracao * 60))
    return duracao, ""


def _janela_no_dia(data, hora_inicio, hora_fim):
    ini = datetime.combine(data, datetime.strptime(hora_inicio, "%H:%M").time())
    duracao, _erro = validar_janela(hora_inicio, hora_fim)
    return ini, ini + timedelta(minutes=duracao or 0)


def calcular_janela_unica(hora_inicio, hora_fim, agora, data_alvo=None):
    """Agendamento unico. Sem data_alvo: hoje, ou amanha se ja passou.

    Devolve (inicio, fim, erro). Com data_alvo (hoje/amanha pedido no
    chat), inicio ja passado vira erro claro em vez de pular de dia
    sem avisar.
    """
    _dur, erro = validar_janela(hora_inicio, hora_fim)
    if erro:
        return None, None, erro
    if data_alvo is not None:
        inicio, fim = _janela_no_dia(data_alvo, hora_inicio, hora_fim)
        if inicio <= agora:
            return None, None, ("Esse horário de início (%s) já passou. "
                                "Escolha um horário daqui para frente."
                                % inicio.strftime("%d/%m %H:%M"))
        return inicio, fim, ""
    inicio, fim = _janela_no_dia(agora.date(), hora_inicio, hora_fim)
    if inicio <= agora:
        inicio, fim = _janela_no_dia(agora.date() + timedelta(days=1),
                                     hora_inicio, hora_fim)
    return inicio, fim, ""


def proxima_ocorrencia(dias, hora_inicio, hora_fim, agora,
                       ignorar_data=None):
    """Proxima ocorrencia recorrente com inicio > agora (ou None)."""
    dias = sorted(set(int(d) for d in (dias or [])))
    if not dias:
        return None
    for desloc in range(0, 9):
        data = agora.date() + timedelta(days=desloc)
        if data.weekday() not in dias:
            continue
        if ignorar_data and data.isoformat() == ignorar_data:
            continue
        inicio, fim = _janela_no_dia(data, hora_inicio, hora_fim)
        if inicio > agora:
            return inicio, fim
    return None


def _ocorrencia_em_curso(dias, hora_inicio, hora_fim, agora):
    """Ocorrencia recorrente cuja janela contem `agora` (ou None).

    Olha hoje e ontem: janela de sexta 12:00-00:00 ainda esta em
    curso sexta a noite e termina sabado 00:00; sabado/domingo nao
    iniciam ocorrencia nova de dias uteis.
    """
    dias = set(int(d) for d in (dias or []))
    for desloc in (0, -1):
        data = agora.date() + timedelta(days=desloc)
        if data.weekday() not in dias:
            continue
        inicio, fim = _janela_no_dia(data, hora_inicio, hora_fim)
        if inicio <= agora < fim:
            return inicio, fim
    return None



# ------------------------------------------------------------------
# Configuracao local (v6.6): pasta, retencao, Drive, fila, limpeza
# Um JSON so (webcam_config.json ao lado dos .py), compartilhado
# pela tela Protecao com rosto, Habilidades, chat e agendador.
# ------------------------------------------------------------------
_lock_config = threading.RLock()


def caminho_config_padrao():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        ARQUIVO_CONFIG)


def _config_padrao():
    return {
        "retencao_dias": RETENCAO_PADRAO_DIAS,
        "pasta_gravacoes": None,      # None = padrao ~/Videos
        "enviar_nuvem": False,
        "remote_nuvem": None,         # ex.: "onedrive:" (rclone)
        "pasta_nuvem": PASTA_NUVEM_PADRAO,
        "apagar_apos_enviar": False,
        "ultima_limpeza": None,       # {quando, apagados, liberados}
        "fila_drive": [],             # pendentes de envio (drive_envio)
        "ultimo_envio": None,         # {estado, arquivo, quando, erro}
        "modo_vigia": False,          # vigia ligado na mao (retoma)
        "sensibilidade_vigia": 5,     # 1 (so movimento grande) a 10
    }


def _sanitizar_config(bruto):
    cfg = _config_padrao()
    if not isinstance(bruto, dict):
        return cfg
    try:
        cfg["retencao_dias"] = max(
            RETENCAO_MINIMA_DIAS,
            min(RETENCAO_MAXIMA_DIAS, int(bruto.get("retencao_dias"))))
    except Exception:
        pass
    pasta = bruto.get("pasta_gravacoes")
    cfg["pasta_gravacoes"] = str(pasta) if pasta else None
    # Nuvem (v6.6): Google Drive, OneDrive ou outro remote do
    # rclone. Chaves antigas enviar_drive/pasta_drive migram.
    if "enviar_nuvem" in bruto:
        cfg["enviar_nuvem"] = bool(bruto.get("enviar_nuvem"))
    else:
        cfg["enviar_nuvem"] = bool(bruto.get("enviar_drive"))
    remote = str(bruto.get("remote_nuvem") or "").strip()
    cfg["remote_nuvem"] = remote or None
    cfg["apagar_apos_enviar"] = bool(bruto.get("apagar_apos_enviar"))
    pasta_nuvem = str(bruto.get("pasta_nuvem")
                      or bruto.get("pasta_drive") or "").strip()
    cfg["pasta_nuvem"] = pasta_nuvem or PASTA_NUVEM_PADRAO
    if isinstance(bruto.get("ultima_limpeza"), dict):
        cfg["ultima_limpeza"] = bruto["ultima_limpeza"]
    if isinstance(bruto.get("ultimo_envio"), dict):
        cfg["ultimo_envio"] = bruto["ultimo_envio"]
    cfg["modo_vigia"] = bool(bruto.get("modo_vigia"))
    try:
        cfg["sensibilidade_vigia"] = max(
            1, min(10, int(bruto.get("sensibilidade_vigia"))))
    except Exception:
        pass
    fila = bruto.get("fila_drive")
    if isinstance(fila, list):
        cfg["fila_drive"] = [item for item in fila
                             if isinstance(item, dict)
                             and item.get("caminho")]
    return cfg


def carregar_config(caminho_config=None):
    caminho_config = caminho_config or caminho_config_padrao()
    with _lock_config:
        try:
            with open(caminho_config, encoding="utf-8") as f:
                return _sanitizar_config(json.load(f))
        except Exception:
            return _config_padrao()


def salvar_config(cfg, caminho_config=None):
    caminho_config = caminho_config or caminho_config_padrao()
    cfg = _sanitizar_config(cfg)
    with _lock_config:
        try:
            pasta = os.path.dirname(os.path.abspath(caminho_config))
            os.makedirs(pasta, exist_ok=True)
            temporario = caminho_config + ".tmp"
            with open(temporario, "w", encoding="utf-8") as f:
                json.dump(cfg, f, ensure_ascii=False, indent=2)
            os.replace(temporario, caminho_config)
            return True
        except Exception:
            return False


def atualizar_config(caminho_config=None, **mudancas):
    """Le, muda as chaves pedidas e salva. Devolve a config nova."""
    with _lock_config:
        cfg = carregar_config(caminho_config)
        cfg.update(mudancas)
        cfg = _sanitizar_config(cfg)
        salvar_config(cfg, caminho_config)
        return cfg


def definir_retencao(dias, caminho_config=None):
    try:
        dias = int(dias)
    except Exception:
        dias = RETENCAO_PADRAO_DIAS
    dias = max(RETENCAO_MINIMA_DIAS, min(RETENCAO_MAXIMA_DIAS, dias))
    atualizar_config(caminho_config, retencao_dias=dias)
    return dias


_cache_gravavel = {}


def _pasta_gravavel(pasta):
    """True se e pasta existente e da pra escrever nela de verdade.

    Resultado cacheado por 10 s: a tela consulta a pasta atual com
    frequencia e nao precisa criar arquivo de prova toda vez.
    """
    agora = time.monotonic()
    guardado = _cache_gravavel.get(pasta)
    if guardado is not None and agora - guardado[0] < 10:
        return guardado[1]
    resultado = _pasta_gravavel_sem_cache(pasta)
    _cache_gravavel[pasta] = (agora, resultado)
    return resultado


def _pasta_gravavel_sem_cache(pasta):
    try:
        if not pasta or not os.path.isdir(pasta):
            return False
        # Sem bit de escrita do dono = nao gravavel (vale mesmo
        # rodando como root, onde o teste de escrita passaria).
        modo = os.stat(pasta).st_mode
        if not (modo & _stat.S_IWUSR):
            return False
        prova = os.path.join(
            pasta, ".ultron-teste-escrita-%s" % uuid.uuid4().hex[:8])
        with open(prova, "w") as f:
            f.write("ok")
        os.remove(prova)
        return True
    except Exception:
        return False


def resolver_pasta_gravacoes(cfg=None, caminho_config=None):
    """(pasta_efetiva, aviso). Escolhida invalida -> padrao + aviso.

    A escolha salva NAO e apagada (a pasta pode voltar, ex. disco
    externo remontado); enquanto ela nao servir, grava na padrao.
    """
    if cfg is None:
        cfg = carregar_config(caminho_config)
    escolhida = cfg.get("pasta_gravacoes")
    if escolhida:
        escolhida = os.path.expanduser(str(escolhida))
        if _pasta_gravavel(escolhida):
            return escolhida, ""
        return pasta_videos(), (
            "A pasta escolhida (%s) sumiu ou não dá pra escrever "
            "nela — usando a pasta padrão %s por enquanto. "
            "Escolha outra pasta na tela Proteção."
            % (escolhida, pasta_videos()))
    return pasta_videos(), ""


def definir_pasta_gravacoes(pasta, caminho_config=None):
    """Salva a pasta escolhida. (ok, mensagem). Nao move nada."""
    pasta = os.path.expanduser(str(pasta or "").strip())
    if not pasta:
        return False, "Nenhuma pasta escolhida."
    if not os.path.isdir(pasta):
        return False, "Essa pasta não existe: %s" % pasta
    if not _pasta_gravavel(pasta):
        return False, ("Não dá pra escrever nessa pasta: %s" % pasta)
    atualizar_config(caminho_config, pasta_gravacoes=pasta)
    return True, ("Pasta de gravações: %s. Vale pras próximas "
                  "gravações; as antigas ficam onde estavam." % pasta)


def listar_gravacoes(pasta):
    """[(caminho, tamanho, mtime)] SO ultron-webcam-*.mp4 da pasta.

    Direto na pasta (sem subpastas), sem link simbolico: e o escopo
    exato da limpeza automatica e do total de espaco.
    """
    achados = []
    try:
        nomes = os.listdir(pasta)
    except Exception:
        return achados
    for nome in nomes:
        if not _PADRAO_GRAVACAO.match(nome):
            continue
        caminho = os.path.join(pasta, nome)
        try:
            if os.path.islink(caminho) or not os.path.isfile(caminho):
                continue
            info = os.stat(caminho)
            achados.append((caminho, int(info.st_size),
                            float(info.st_mtime)))
        except Exception:
            continue
    return sorted(achados)


def formatar_tamanho(n_bytes):
    n = float(max(0, int(n_bytes)))
    for unidade in ("B", "KB", "MB", "GB"):
        if n < 1024 or unidade == "GB":
            if unidade == "B":
                return "%d B" % int(n)
            return ("%.1f %s" % (n, unidade)).replace(".", ",")
        n /= 1024.0
    return "%.1f GB" % n


def resumo_espaco(pasta):
    """(n_arquivos, bytes, texto) das gravacoes do Ultron na pasta."""
    lista = listar_gravacoes(pasta)
    total = sum(tam for _c, tam, _m in lista)
    texto = "Gravações: %d arquivo%s · %s" % (
        len(lista), "" if len(lista) == 1 else "s",
        formatar_tamanho(total))
    return len(lista), total, texto


def _caminhos_protegidos(extra=None, cfg=None):
    """Nunca apagar: gravando agora + pendentes de envio ao Drive."""
    protegidos = set()
    for caminho in (extra or []):
        if caminho:
            protegidos.add(os.path.abspath(str(caminho)))
    gravador = _gravador
    if gravador is not None and gravador.ocupado:
        for caminho in list(gravador.arquivos) + [gravador.caminho_atual]:
            if caminho:
                protegidos.add(os.path.abspath(str(caminho)))
    if cfg is None:
        cfg = carregar_config()
    for item in cfg.get("fila_drive") or []:
        caminho = item.get("caminho")
        if caminho:
            protegidos.add(os.path.abspath(str(caminho)))
    return protegidos


def limpar_gravacoes_antigas(pasta=None, dias=None, protegidos=None,
                             agora=None, caminho_config=None,
                             registrar=True):
    """Apaga SO ultron-webcam-*.mp4 mais velhos que `dias` na pasta.

    Nunca outros arquivos, nunca subpastas/links, nunca fora da
    pasta, nunca o que esta gravando nem pendente de envio ao
    Drive. Devolve dict com apagados/liberados/pasta/dias/quando.
    """
    cfg = carregar_config(caminho_config)
    if dias is None:
        dias = cfg["retencao_dias"]
    dias = max(RETENCAO_MINIMA_DIAS,
               min(RETENCAO_MAXIMA_DIAS, int(dias)))
    if pasta is None:
        pasta, _aviso = resolver_pasta_gravacoes(cfg, caminho_config)
    agora = agora or datetime.now()
    limite = agora.timestamp() - dias * 86400
    protegidos_abs = _caminhos_protegidos(protegidos, cfg)
    pasta_real = os.path.realpath(pasta)
    apagados, liberados = 0, 0
    for caminho, tamanho, mtime in listar_gravacoes(pasta):
        if mtime >= limite:
            continue
        if os.path.abspath(caminho) in protegidos_abs:
            continue
        # Cinto e suspensorio: o arquivo tem que morar direto na
        # pasta (realpath), com o padrao de nome do Ultron.
        if os.path.dirname(os.path.realpath(caminho)) != pasta_real:
            continue
        if not _PADRAO_GRAVACAO.match(os.path.basename(caminho)):
            continue
        try:
            os.remove(caminho)
            apagados += 1
            liberados += tamanho
        except Exception:
            continue
    resultado = {
        "apagados": apagados, "liberados": liberados,
        "pasta": pasta, "dias": dias,
        "quando": agora.isoformat(timespec="seconds"),
    }
    if registrar:
        atualizar_config(caminho_config, ultima_limpeza={
            "quando": resultado["quando"], "apagados": apagados,
            "liberados": liberados})
    return resultado


def texto_ultima_limpeza(cfg=None, caminho_config=None, agora=None):
    if cfg is None:
        cfg = carregar_config(caminho_config)
    ultima = cfg.get("ultima_limpeza")
    if not ultima:
        return "Última limpeza: ainda não rodou."
    apagados = int(ultima.get("apagados") or 0)
    quando_txt = ""
    try:
        quando = datetime.fromisoformat(str(ultima.get("quando")))
        agora = agora or datetime.now()
        if quando.date() == agora.date():
            quando_txt = "hoje"
        elif quando.date() == (agora - timedelta(days=1)).date():
            quando_txt = "ontem"
        else:
            quando_txt = quando.strftime("%d/%m")
    except Exception:
        quando_txt = ""
    if apagados == 0:
        detalhe = "nenhum arquivo apagado"
    elif apagados == 1:
        detalhe = "1 arquivo apagado"
    else:
        detalhe = "%d arquivos apagados" % apagados
    return "Última limpeza: %s%s." % (
        (quando_txt + ", ") if quando_txt else "", detalhe)


# ------------------------------------------------------------------
# Liberadores de camera (v6.6): quem esta usando a camera so pra
# mostrar (pre-visualizacao) solta antes de a gravacao comecar.
# A gravacao tem prioridade; o liberador roda de forma sincrona
# no iniciar(), antes da thread do motor abrir a camera.
# ------------------------------------------------------------------
_liberadores_camera = []
_lock_liberadores = threading.Lock()


def registrar_liberador_camera(funcao, para=("gravacao",)):
    """para: quem pode tomar a camera deste liberador.

    Pre-visualizacao: ("gravacao", "vigia") — solta pra qualquer um.
    Modo vigia: ("gravacao",) — so a gravacao manual/agendada
    (prioridade maior) pausa o vigia.
    """
    with _lock_liberadores:
        item = (funcao, tuple(para))
        if item not in _liberadores_camera:
            _liberadores_camera.append(item)


def remover_liberador_camera(funcao):
    with _lock_liberadores:
        _liberadores_camera[:] = [
            item for item in _liberadores_camera
            if item[0] is not funcao]


def liberar_camera_para(quem):
    with _lock_liberadores:
        funcoes = [f for f, para in _liberadores_camera
                   if quem in para]
    for funcao in funcoes:
        try:
            # Quem aceita saber pra quem cedeu (olhos:
            # preview x vigia x gravacao) recebe; os
            # demais liberadores antigos seguem sem arg.
            import inspect as _inspect
            try:
                aceita = len(_inspect.signature(
                    funcao).parameters) >= 1
            except Exception:
                aceita = False
            if aceita:
                funcao(quem)
            else:
                funcao()
        except Exception:
            pass


def _liberar_camera_para_gravacao():
    liberar_camera_para("gravacao")

# ------------------------------------------------------------------
# Motores reais (OpenCV -> ffmpeg)
# Interface do motor: abrir() -> (ok, erro);
# gravar_segmento(caminho, parar_evento, duracao_max_s, ao_pronto)
#   -> {"ok": bool, "erro": str, "completo": bool}
# completo=True quando o segmento acabou porque deu 1h ou porque
# pediram para parar; False + ok = camera parou sozinha no meio.
# fechar() libera a camera.
# ------------------------------------------------------------------
def _tem_opencv():
    try:
        return importlib.util.find_spec("cv2") is not None
    except Exception:
        return False


def _tem_ffmpeg():
    return shutil.which("ffmpeg") is not None


class _MotorReal(object):
    def __init__(self, dispositivo=DISPOSITIVO_VIDEO):
        self.dispositivo = dispositivo
        self.modo = None            # "opencv" ou "ffmpeg"
        self._cv2 = None
        self._captura = None
        self._largura = LARGURA
        self._altura = ALTURA
        self._fps = FPS
        self._encoder_ffmpeg = None

    # ---- abertura ----
    def abrir(self):
        erros = []
        if _tem_opencv():
            ok, erro = self._abrir_opencv()
            if ok:
                self.modo = "opencv"
                return True, ""
            erros.append(erro)
        if _tem_ffmpeg():
            # ffmpeg so abre de verdade no primeiro segmento; aqui so
            # confirma que o programa existe.
            self.modo = "ffmpeg"
            return True, ""
        if erros:
            return False, erros[0]
        return False, ("Não achei OpenCV nem ffmpeg para gravar. "
                       "Instale com: sudo apt install ffmpeg")

    def _abrir_opencv(self):
        try:
            # v6.7.8: cv2 tardio/protegido — importar saneia o
            # ambiente Qt contaminado pelo pip logo depois.
            import ambiente_qt
            cv2 = ambiente_qt.importar_cv2()
        except Exception as exc:
            return False, "OpenCV não carregou (%s)." % exc
        self._cv2 = cv2
        try:
            captura = cv2.VideoCapture(self.dispositivo)
            if not captura.isOpened():
                captura.release()
                return False, ("Não consegui abrir a webcam em %s "
                               "(desligada, ocupada por outro programa "
                               "ou inexistente)." % self.dispositivo)
            # Pede resolucao moderada, sem exigir: se a camera nao
            # suportar, ela entrega o que tiver e gravamos assim.
            try:
                captura.set(cv2.CAP_PROP_FRAME_WIDTH, LARGURA)
                captura.set(cv2.CAP_PROP_FRAME_HEIGHT, ALTURA)
                captura.set(cv2.CAP_PROP_FPS, FPS)
            except Exception:
                pass
            largura = int(captura.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
            altura = int(captura.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
            fps = captura.get(cv2.CAP_PROP_FPS) or 0
            self._largura = largura if 16 <= largura <= 3840 else LARGURA
            self._altura = altura if 16 <= altura <= 2160 else ALTURA
            self._fps = int(fps) if 5 <= fps <= 30 else FPS
            self._captura = captura
            return True, ""
        except Exception as exc:
            return False, "Erro ao abrir a webcam: %s" % exc

    def fechar(self):
        if self._captura is not None:
            try:
                self._captura.release()
            except Exception:
                pass
            self._captura = None

    # ---- segmento ----
    def gravar_segmento(self, caminho, parar, duracao_max_s, ao_pronto):
        if self.modo == "opencv":
            resultado = self._segmento_opencv(caminho, parar,
                                              duracao_max_s, ao_pronto)
            if resultado["ok"] or resultado.get("pronto"):
                return resultado
            # Writer/camera falhou antes de gravar: tenta ffmpeg.
            if _tem_ffmpeg():
                self.fechar()
                self.modo = "ffmpeg"
                return self._segmento_ffmpeg(caminho, parar,
                                             duracao_max_s, ao_pronto)
            return resultado
        return self._segmento_ffmpeg(caminho, parar, duracao_max_s,
                                     ao_pronto)

    def _segmento_opencv(self, caminho, parar, duracao_max_s, ao_pronto):
        cv2 = self._cv2
        writer = None
        pronto = False
        try:
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(caminho, fourcc, float(self._fps),
                                     (self._largura, self._altura))
            if not writer.isOpened():
                writer.release()
                return {"ok": False, "pronto": False,
                        "erro": "OpenCV não conseguiu criar o arquivo "
                                "de vídeo (codec mp4v)."}
            limite = time.monotonic() + duracao_max_s
            falhas = 0
            while not parar.is_set():
                restante = limite - time.monotonic()
                if restante <= 0:
                    return {"ok": True, "erro": "", "completo": True,
                            "pronto": pronto}
                ok, quadro = self._captura.read()
                if not ok or quadro is None:
                    falhas += 1
                    if falhas > 50:
                        return {"ok": False, "pronto": pronto,
                                "erro": "A webcam parou de entregar "
                                        "imagem (desligada ou ocupada?)."}
                    time.sleep(0.05)
                    continue
                falhas = 0
                if (quadro.shape[1] != self._largura
                        or quadro.shape[0] != self._altura):
                    quadro = cv2.resize(quadro,
                                        (self._largura, self._altura))
                writer.write(quadro)
                # v7.4.8: foto pedida sai do quadro de
                # quem captura (~1x/s, so memoria).
                _agora_mono = time.monotonic()
                if _agora_mono - getattr(
                        self, "_ultimo_quadro_olhos",
                        0.0) >= 1.0:
                    self._ultimo_quadro_olhos = _agora_mono
                    try:
                        import olhos as _olhos_grav
                        _olhos_grav.\
                            registrar_quadro_captura(
                                quadro, rostos=None,
                                fonte="gravacao")
                    except Exception:
                        pass
                if not pronto:
                    pronto = True
                    ao_pronto()
            return {"ok": True, "erro": "", "completo": True,
                    "pronto": pronto}
        except Exception as exc:
            return {"ok": False, "pronto": pronto,
                    "erro": "Erro gravando com OpenCV: %s" % exc}
        finally:
            if writer is not None:
                try:
                    writer.release()   # fecha o mp4 direito
                except Exception:
                    pass

    def _encoder(self):
        if self._encoder_ffmpeg is None:
            self._encoder_ffmpeg = "mpeg4"
            try:
                saida = subprocess.run(
                    ["ffmpeg", "-hide_banner", "-encoders"],
                    capture_output=True, text=True, timeout=5)
                if "libx264" in (saida.stdout or ""):
                    self._encoder_ffmpeg = "libx264"
            except Exception:
                pass
        return self._encoder_ffmpeg

    def _comando_ffmpeg(self, caminho, duracao_max_s, com_formato=True):
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
               "-f", "v4l2"]
        if com_formato:
            cmd += ["-video_size", "%dx%d" % (LARGURA, ALTURA),
                    "-framerate", str(FPS)]
        cmd += ["-i", self.dispositivo, "-an",
                "-vf", "scale=%d:%d,fps=%d" % (LARGURA, ALTURA, FPS),
                "-t", "%.3f" % max(0.1, duracao_max_s)]
        if self._encoder() == "libx264":
            cmd += ["-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "28", "-pix_fmt", "yuv420p"]
        else:
            cmd += ["-c:v", "mpeg4", "-q:v", "6",
                    "-pix_fmt", "yuv420p"]
        cmd += [caminho]
        return cmd

    def _segmento_ffmpeg(self, caminho, parar, duracao_max_s, ao_pronto):
        # Primeira tentativa pedindo 640x480/20fps a camera; se ela
        # recusar o formato, tenta de novo sem pedir (escala na saida).
        resultado = self._rodar_ffmpeg(caminho, parar, duracao_max_s,
                                       ao_pronto, com_formato=True)
        if (not resultado["ok"] and not resultado.get("pronto")
                and not parar.is_set()):
            try:
                if os.path.exists(caminho) and os.path.getsize(caminho) == 0:
                    os.remove(caminho)
            except Exception:
                pass
            resultado2 = self._rodar_ffmpeg(caminho, parar, duracao_max_s,
                                            ao_pronto, com_formato=False)
            if resultado2["ok"] or resultado2.get("pronto"):
                return resultado2
            resultado = resultado2
        return resultado

    def _rodar_ffmpeg(self, caminho, parar, duracao_max_s, ao_pronto,
                      com_formato):
        proc = None
        erros = deque(maxlen=20)
        try:
            proc = subprocess.Popen(
                self._comando_ffmpeg(caminho, duracao_max_s, com_formato),
                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE, text=True)
        except Exception as exc:
            return {"ok": False, "pronto": False,
                    "erro": "Não consegui iniciar o ffmpeg: %s" % exc}

        def _drenar():
            try:
                for linha in proc.stderr:
                    if linha.strip():
                        erros.append(linha.strip())
            except Exception:
                pass

        threading.Thread(target=_drenar, daemon=True).start()

        # Espera um instante: se o ffmpeg morreu na abertura (camera
        # ocupada/inexistente/formato recusado), avisa na hora.
        limite_abertura = time.monotonic() + 0.8
        while time.monotonic() < limite_abertura:
            if proc.poll() is not None:
                detalhe = erros[-1] if erros else ""
                return {"ok": False, "pronto": False,
                        "erro": self._erro_ffmpeg(detalhe)}
            if parar.is_set():
                break
            time.sleep(0.05)
        if proc.poll() is not None:
            detalhe = erros[-1] if erros else ""
            return {"ok": False, "pronto": False,
                    "erro": self._erro_ffmpeg(detalhe)}
        ao_pronto()

        # Gravando: espera o segmento acabar (o -t encerra sozinho)
        # ou o pedido de parar. Parada limpa: 'q' no stdin, depois
        # SIGINT, e so no timeout e que mata — mp4 valido.
        while proc.poll() is None:
            if parar.is_set():
                self._encerrar_ffmpeg(proc)
                break
            time.sleep(0.1)
        if parar.is_set():
            return {"ok": True, "erro": "", "completo": True,
                    "pronto": True}
        if proc.returncode == 0:
            return {"ok": True, "erro": "", "completo": True,
                    "pronto": True}
        detalhe = erros[-1] if erros else ""
        return {"ok": False, "pronto": True,
                "erro": self._erro_ffmpeg(detalhe)}

    def _erro_ffmpeg(self, detalhe):
        base = ("Não consegui gravar com o ffmpeg em %s (webcam "
                "desligada, ocupada por outro programa ou "
                "inexistente)." % self.dispositivo)
        return base + (" Detalhe: " + detalhe if detalhe else "")

    @staticmethod
    def _encerrar_ffmpeg(proc):
        try:
            proc.stdin.write("q\n")
            proc.stdin.flush()
        except Exception:
            pass
        try:
            proc.wait(timeout=5)
            return
        except Exception:
            pass
        try:
            proc.send_signal(2)        # SIGINT, ainda limpo
            proc.wait(timeout=3)
            return
        except Exception:
            pass
        try:
            proc.kill()
            proc.wait(timeout=3)
        except Exception:
            pass


# ------------------------------------------------------------------
# Gravador (thread + segmentos de 1h + avisos)
# ------------------------------------------------------------------
class GravadorWebcam(object):
    def __init__(self, pasta_destino=None, dispositivo=DISPOSITIVO_VIDEO,
                 motor_factory=None, duracao_segmento_s=DURACAO_SEGMENTO_S,
                 relogio=None, caminho_config=None,
                 limpar_ao_terminar=True):
        # pasta_destino fixo = teste/uso especial; None = pasta da
        # configuracao (escolhida na tela ou padrao ~/Videos),
        # resolvida a cada iniciar() — trocar a pasta vale ja na
        # proxima gravacao, sem reiniciar.
        self.pasta_destino = pasta_destino
        self.caminho_config = caminho_config
        self.limpar_ao_terminar = limpar_ao_terminar
        self.aviso_pasta = ""
        self.dispositivo = dispositivo
        self._motor_factory = motor_factory
        self.duracao_segmento_s = duracao_segmento_s
        self._relogio = relogio or datetime.now
        self._lock = threading.Lock()
        self._ouvintes = []
        self.estado = "parado"     # parado|iniciando|gravando|parando
        self.arquivos = []
        self.caminho_atual = None
        self.rotulo = ""
        self.agendamento_id = None
        self._inicio_monotonico = None
        self._parar = threading.Event()
        self._thread = None
        self._pronto = threading.Event()
        self.ultimo_erro = ""

    # ---- ouvintes ----
    def adicionar_ouvinte(self, funcao):
        with self._lock:
            if funcao not in self._ouvintes:
                self._ouvintes.append(funcao)

    def _avisar(self, evento):
        with self._lock:
            ouvintes = list(self._ouvintes)
        for funcao in ouvintes:
            try:
                funcao(evento)
            except Exception:
                pass

    # ---- estado ----
    @property
    def ocupado(self):
        return self.estado in ("iniciando", "gravando", "parando")

    @property
    def gravando(self):
        return self.estado == "gravando"

    def tempo_decorrido_s(self):
        if self._inicio_monotonico is None or not self.ocupado:
            return 0
        return max(0, int(time.monotonic() - self._inicio_monotonico))

    def resumo_arquivos(self):
        """Texto curto: 1 arquivo = caminho; varios = pasta + lista."""
        if not self.arquivos:
            return ""
        if len(self.arquivos) == 1:
            return self.arquivos[0]
        nomes = [os.path.basename(a) for a in self.arquivos]
        return ("%d arquivos em %s: %s"
                % (len(nomes), os.path.dirname(self.arquivos[0]),
                   ", ".join(nomes)))

    # ---- iniciar / parar ----
    def iniciar(self, rotulo="", agendamento_id=None,
                origem=None):
        """Comeca em thread (nao trava a tela). (ok, mensagem)."""
        with self._lock:
            if self.ocupado:
                return False, ("Já estou gravando a webcam há %s "
                               "(arquivo atual: %s). Diga 'para de "
                               "gravar' para encerrar."
                               % (formatar_duracao(self.tempo_decorrido_s()),
                                  self.caminho_atual or "abrindo a câmera"))
            # Pre-checagens so no motor real (mock de teste passa).
            if self._motor_factory is None:
                if not os.path.exists(self.dispositivo):
                    return False, ("Não achei a webcam em %s. Ela pode "
                                   "estar desligada — confira o botão "
                                   "Ligar câmera em Habilidades > "
                                   "Dispositivos." % self.dispositivo)
                if not _tem_opencv() and not _tem_ffmpeg():
                    return False, ("Não achei OpenCV nem ffmpeg para "
                                   "gravar. Instale com: "
                                   "sudo apt install ffmpeg")
            if self.pasta_destino:
                pasta, aviso_pasta = self.pasta_destino, ""
            else:
                pasta, aviso_pasta = resolver_pasta_gravacoes(
                    caminho_config=self.caminho_config)
            self.aviso_pasta = aviso_pasta
            try:
                os.makedirs(pasta, exist_ok=True)
            except Exception as exc:
                # Pasta escolhida quebrou de vez: cai pra padrao
                # em vez de perder a gravacao.
                if pasta == pasta_videos():
                    return False, ("Não consegui criar a pasta de "
                                   "vídeos %s: %s" % (pasta, exc))
                self.aviso_pasta = (
                    "Não consegui usar a pasta %s (%s) — gravando "
                    "na pasta padrão %s." % (pasta, exc, pasta_videos()))
                pasta = pasta_videos()
                try:
                    os.makedirs(pasta, exist_ok=True)
                except Exception as exc2:
                    return False, ("Não consegui criar a pasta de "
                                   "vídeos %s: %s" % (pasta, exc2))
            self.estado = "iniciando"
            self.arquivos = []
            self.caminho_atual = None
            self.rotulo = rotulo or ""
            self.agendamento_id = agendamento_id
            self.ultimo_erro = ""
            self._inicio_monotonico = time.monotonic()
            self._parar = threading.Event()
            self._pronto = threading.Event()
            self._thread = threading.Thread(
                target=self._rodar, args=(pasta,), daemon=True)
        # Fora do lock: a pre-visualizacao solta a camera (a
        # gravacao tem prioridade) antes de o motor abrir.
        _liberar_camera_para_gravacao()
        with self._lock:
            # Se pararam antes de comecar, a thread mesmo assim
            # roda e encerra limpa pelo evento _parar.
            self._thread.start()
        mensagem = "Começando a gravar a webcam (só vídeo, sem áudio)…"
        if self.aviso_pasta:
            mensagem = self.aviso_pasta + " " + mensagem
        # Aprendizado pos-reinicio (v6.7.8): religou na mao
        # logo depois de reiniciar? Conta (agendamento e
        # restauracao nao contam).
        origem_real = origem or (
            "agendamento" if agendamento_id or str(
                rotulo).startswith("agendamento")
            else "restauracao" if rotulo == "restauracao"
            else "manual")
        if origem_real == "manual":
            try:
                import estado_reinicio
                frase = estado_reinicio.registrar_religamento_manual(
                    "gravacao_manual")
                if frase:
                    self._avisar({"tipo": "aprendizado_reinicio",
                                  "texto": frase})
            except Exception:
                pass
        return True, mensagem

    def parar(self, origem="manual"):
        with self._lock:
            if not self.ocupado:
                return False, "Não estou gravando nada agora."
            if self.estado == "parando":
                return True, "Já estou parando a gravação…"
            self.estado = "parando"
            self._parar.set()
        if origem == "manual":
            try:
                import estado_reinicio
                frase = estado_reinicio.registrar_desligamento_manual(
                    "gravacao_manual")
                if frase:
                    self._avisar({"tipo": "aprendizado_reinicio",
                                  "texto": frase})
            except Exception:
                pass
        return True, "Parando a gravação…"

    def aguardar_pronto(self, timeout=5):
        return self._pronto.wait(timeout)

    def aguardar_parado(self, timeout=10):
        limite = time.monotonic() + timeout
        while time.monotonic() < limite:
            if self.estado == "parado":
                return True
            time.sleep(0.02)
        return self.estado == "parado"

    # ---- thread de gravacao ----
    def _rodar(self, pasta):
        motor = None
        erro_final = ""
        try:
            if self._motor_factory is not None:
                motor = self._motor_factory()
            else:
                motor = _MotorReal(self.dispositivo)
            ok, erro = motor.abrir()
            if not ok:
                erro_final = erro
            else:
                while not self._parar.is_set():
                    caminho = caminho_segmento(pasta, self._relogio())
                    with self._lock:
                        self.caminho_atual = caminho
                    primeiro = [not self.arquivos]

                    def ao_pronto(caminho=caminho, primeiro=primeiro):
                        with self._lock:
                            if caminho not in self.arquivos:
                                self.arquivos.append(caminho)
                            if self.estado == "iniciando":
                                self.estado = "gravando"
                        self._pronto.set()
                        if primeiro[0]:
                            self._avisar(self._evento("iniciado"))
                        else:
                            self._avisar(self._evento("segmento"))

                    resultado = motor.gravar_segmento(
                        caminho, self._parar,
                        float(self.duracao_segmento_s), ao_pronto)
                    if not resultado.get("ok"):
                        erro_final = resultado.get("erro") or \
                            "A gravação parou por um erro."
                        self._descartar_vazio(caminho)
                        break
                    if not resultado.get("completo") \
                            and not self._parar.is_set():
                        erro_final = ("A webcam parou de gravar no meio "
                                      "(desligada ou ocupada?).")
                        break
                    # Arquivo fechado (1h ou parada): se o envio pro
                    # Drive estiver ligado, entra na fila agora —
                    # nao espera a gravacao inteira terminar.
                    self._enfileirar_drive(caminho)
                    # Segmento de 1h fechado: o laco abre o proximo.
        except Exception as exc:
            erro_final = "Erro inesperado gravando: %s" % exc
        finally:
            if motor is not None:
                try:
                    motor.fechar()
                except Exception:
                    pass
            duracao = self.tempo_decorrido_s()
            with self._lock:
                arquivos = list(self.arquivos)
                rotulo, ag_id = self.rotulo, self.agendamento_id
                self.estado = "parado"
                self.caminho_atual = None
                self.agendamento_id = None
                self._inicio_monotonico = None
                self.ultimo_erro = erro_final
            self._pronto.set()
            # Limpeza automatica ao terminar (manual ou agendada):
            # so ultron-webcam-*.mp4 antigos da pasta atual, nunca
            # os arquivos que acabaram de ser gravados.
            limpeza = None
            if self.limpar_ao_terminar:
                try:
                    limpeza = limpar_gravacoes_antigas(
                        pasta=pasta, protegidos=arquivos,
                        caminho_config=self.caminho_config)
                except Exception:
                    limpeza = None
            evento = {"tipo": "erro" if erro_final and not arquivos
                      else "parado",
                      "arquivos": arquivos, "pasta": pasta,
                      "duracao_s": duracao, "erro": erro_final,
                      "rotulo": rotulo, "agendamento_id": ag_id,
                      "limpeza": limpeza,
                      "aviso_pasta": self.aviso_pasta}
            self._avisar(evento)

    def _enfileirar_drive(self, caminho):
        # Import tardio: drive_envio usa a config daqui; sem ele
        # (ou com o envio desligado) nao acontece nada.
        try:
            if not caminho or not os.path.isfile(caminho):
                return
            if os.path.getsize(caminho) <= 0:
                return
            import drive_envio
            drive_envio.enfileirar_se_ativado(
                caminho, caminho_config=self.caminho_config)
        except Exception:
            pass

    def _evento(self, tipo):
        with self._lock:
            return {"tipo": tipo, "arquivos": list(self.arquivos),
                    "caminho_atual": self.caminho_atual,
                    "pasta": os.path.dirname(self.caminho_atual or ""),
                    "duracao_s": self.tempo_decorrido_s(),
                    "erro": "", "rotulo": self.rotulo,
                    "agendamento_id": self.agendamento_id}

    @staticmethod
    def _descartar_vazio(caminho):
        try:
            if os.path.exists(caminho) and os.path.getsize(caminho) == 0:
                os.remove(caminho)
        except Exception:
            pass


# ------------------------------------------------------------------
# Agendador (unico + recorrente semanal, JSON, thread de checagem)
# ------------------------------------------------------------------
class AgendadorWebcam(object):
    def __init__(self, gravador, caminho_json=None, iniciar_thread=True,
                 relogio=None, vigia=None):
        self.gravador = gravador
        # Servico do modo vigia (vigia.py); None = singleton preguiçoso.
        self._vigia = vigia
        if caminho_json is None:
            caminho_json = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                ARQUIVO_AGENDAMENTOS)
        self.caminho_json = caminho_json
        self._relogio = relogio or datetime.now
        self._lock = threading.RLock()
        self._ouvintes = []
        self.agendamentos = []
        self.avisos_ao_abrir = []
        self._ultima_verificacao = None
        self._carregar()
        gravador.adicionar_ouvinte(self._ao_evento_gravador)
        self._parar_thread = threading.Event()
        self._thread = None
        if iniciar_thread:
            self._thread = threading.Thread(target=self._laco, daemon=True)
            self._thread.start()

    # ---- ouvintes ----
    def adicionar_ouvinte(self, funcao):
        with self._lock:
            if funcao not in self._ouvintes:
                self._ouvintes.append(funcao)

    def _avisar(self, evento):
        with self._lock:
            ouvintes = list(self._ouvintes)
        for funcao in ouvintes:
            try:
                funcao(evento)
            except Exception:
                pass

    # ---- persistencia ----
    def _carregar(self):
        agora = self._relogio()
        dados = []
        try:
            with open(self.caminho_json, encoding="utf-8") as f:
                bruto = json.load(f)
            if isinstance(bruto, list):
                dados = bruto
        except Exception:
            dados = []
        mudou = False
        for item in dados:
            ag = self._sanitizar(item)
            if ag is None:
                mudou = True
                continue
            if not ag["dias"]:
                # Unico: janela ja encerrada nao dispara retroativo.
                try:
                    fim = datetime.fromisoformat(ag["fim"])
                except Exception:
                    mudou = True
                    continue
                if fim <= agora:
                    self.avisos_ao_abrir.append(
                        "Agendamento único de %s já tinha passado com o "
                        "Ultron fechado e foi descartado (não gravei "
                        "retroativo)." % self.descricao(ag))
                    mudou = True
                    continue
            # Recorrente: ocorrencias passadas sao puladas em
            # silencio; se abriu no meio da janela, a checagem
            # comeca atrasada avisando (ver verificar_agora).
            self.agendamentos.append(ag)
        if mudou:
            self._salvar()

    @staticmethod
    def _sanitizar(item):
        try:
            dias = sorted(set(int(d) for d in item.get("dias", [])
                              if 0 <= int(d) <= 6))
            hi, hf = str(item["hora_inicio"]), str(item["hora_fim"])
            _dur, erro = validar_janela(hi, hf)
            if erro:
                return None
            return {
                "id": str(item.get("id") or uuid.uuid4().hex[:8]),
                "dias": dias,
                "hora_inicio": hi,
                "hora_fim": hf,
                "inicio": item.get("inicio"),
                "fim": item.get("fim"),
                "estado": "pendente",
                "origem": str(item.get("origem", "")),
                "criado_em": item.get("criado_em"),
                "ultima_ocorrencia": item.get("ultima_ocorrencia"),
                "ocorrencia_inicio": None,
                "ocorrencia_fim": None,
                # v6.6: "continua" (padrao, agendamentos antigos)
                # ou "vigia" (so grava quando tem movimento).
                "modo": ("vigia" if item.get("modo") == "vigia"
                         else "continua"),
            }
        except Exception:
            return None

    def _salvar(self):
        try:
            pasta = os.path.dirname(os.path.abspath(self.caminho_json))
            os.makedirs(pasta, exist_ok=True)
            temporario = self.caminho_json + ".tmp"
            with open(temporario, "w", encoding="utf-8") as f:
                json.dump(self.agendamentos, f, ensure_ascii=False,
                          indent=2)
            os.replace(temporario, self.caminho_json)
        except Exception:
            pass

    # ---- descricao / proxima ----
    def descricao(self, ag):
        texto = "%s %s–%s" % (rotulo_dias(ag.get("dias")),
                              ag["hora_inicio"], ag["hora_fim"])
        if ag.get("modo") == "vigia":
            texto += " · vigia"
        return texto

    def _obter_vigia(self):
        if self._vigia is None:
            import vigia as modulo_vigia
            self._vigia = modulo_vigia.obter_vigia()
        return self._vigia

    def proxima(self, ag, agora=None):
        agora = agora or self._relogio()
        if ag.get("estado") in ("gravando", "vigiando") \
                and ag.get("ocorrencia_fim"):
            try:
                return (datetime.fromisoformat(ag["ocorrencia_inicio"]),
                        datetime.fromisoformat(ag["ocorrencia_fim"]))
            except Exception:
                pass
        if ag["dias"]:
            return proxima_ocorrencia(ag["dias"], ag["hora_inicio"],
                                      ag["hora_fim"], agora,
                                      ignorar_data=ag.get(
                                          "ultima_ocorrencia"))
        try:
            return (datetime.fromisoformat(ag["inicio"]),
                    datetime.fromisoformat(ag["fim"]))
        except Exception:
            return None

    def listar(self):
        with self._lock:
            copia = [dict(ag) for ag in self.agendamentos]
        agora = self._relogio()

        def chave(ag):
            prox = self.proxima(ag, agora)
            return prox[0] if prox else datetime.max

        return sorted(copia, key=chave)

    # ---- criar / cancelar ----
    def adicionar(self, dias, hora_inicio, hora_fim, agora=None,
                  origem="", data_alvo=None, modo="continua"):
        """(ok, mensagem, agendamento). dias=[] = unico.

        modo="continua" grava a janela inteira; modo="vigia" liga
        o modo vigia na janela (so grava quando tem movimento).
        """
        agora = agora or self._relogio()
        dias = sorted(set(int(d) for d in (dias or [])))
        _dur, erro = validar_janela(hora_inicio, hora_fim)
        if erro:
            return False, erro, None
        ag = {
            "id": uuid.uuid4().hex[:8],
            "dias": dias,
            "hora_inicio": hora_inicio,
            "hora_fim": hora_fim,
            "inicio": None, "fim": None,
            "estado": "pendente",
            "origem": origem,
            "criado_em": agora.isoformat(timespec="seconds"),
            "ultima_ocorrencia": None,
            "ocorrencia_inicio": None,
            "ocorrencia_fim": None,
            "modo": "vigia" if modo == "vigia" else "continua",
        }
        if dias:
            # Criado no meio da janela de hoje: nao comeca no meio
            # sem pedir — a primeira ocorrencia e a proxima, e a
            # confirmacao diz a data dela.
            em_curso = _ocorrencia_em_curso(dias, hora_inicio, hora_fim,
                                            agora)
            if em_curso:
                ag["ultima_ocorrencia"] = em_curso[0].date().isoformat()
            elif agora >= _janela_no_dia(agora.date(), hora_inicio,
                                         hora_fim)[0] \
                    and agora.weekday() in dias:
                ag["ultima_ocorrencia"] = agora.date().isoformat()
            prox = self.proxima(ag, agora)
            quando = ("próxima: %s %s" % (
                DIAS_CURTO[prox[0].weekday()],
                prox[0].strftime("%d/%m às %H:%M"))) if prox else ""
        else:
            inicio, fim, erro = calcular_janela_unica(
                hora_inicio, hora_fim, agora, data_alvo=data_alvo)
            if erro:
                return False, erro, None
            ag["inicio"] = inicio.isoformat(timespec="seconds")
            ag["fim"] = fim.isoformat(timespec="seconds")
            if inicio.date() == agora.date():
                quando = "hoje %s" % inicio.strftime("%d/%m")
            elif inicio.date() == agora.date() + timedelta(days=1):
                quando = "amanhã %s" % inicio.strftime("%d/%m")
            else:
                quando = inicio.strftime("%d/%m")
        with self._lock:
            self.agendamentos.append(ag)
            self._salvar()
        if ag["modo"] == "vigia":
            mensagem = ("Agendado em modo vigia: %s (%s). Só vigia "
                        "com o Ultron aberto; grava só quando tem "
                        "movimento, na pasta de gravações."
                        % (self.descricao(ag), quando))
        else:
            mensagem = ("Agendado: %s (%s). Só grava com o Ultron "
                        "aberto; arquivos de 1h na pasta de "
                        "gravações, só vídeo."
                        % (self.descricao(ag), quando))
        self._avisar({"tipo": "agendamento_criado", "agendamento": dict(ag),
                      "mensagem": mensagem})
        return True, mensagem, dict(ag)

    def cancelar(self, agendamento_id):
        with self._lock:
            alvo = None
            for ag in self.agendamentos:
                if ag["id"] == agendamento_id:
                    alvo = ag
                    break
            if alvo is None:
                return False, "Não achei esse agendamento."
            descricao = self.descricao(alvo)
            gravando_este = (
                alvo.get("estado") == "gravando"
                and self.gravador.ocupado
                and self.gravador.agendamento_id == agendamento_id)
            vigiando_este = alvo.get("estado") == "vigiando"
            self.agendamentos.remove(alvo)
            self._salvar()
        if vigiando_este:
            try:
                self._obter_vigia().desligar_fonte(
                    "agendamento:" + str(agendamento_id))
            except Exception:
                pass
            mensagem = ("Agendamento cancelado (%s) e o modo vigia "
                        "dele foi desligado." % descricao)
        elif gravando_este:
            self.gravador.parar()
            mensagem = ("Agendamento cancelado (%s) e a gravação dele "
                        "foi encerrada." % descricao)
        else:
            mensagem = "Agendamento cancelado: %s." % descricao
        self._avisar({"tipo": "agendamento_cancelado",
                      "agendamento": dict(alvo), "mensagem": mensagem})
        return True, mensagem

    # ---- checagem periodica ----
    def _laco(self):
        while not self._parar_thread.is_set():
            try:
                self.verificar_agora()
            except Exception:
                pass
            self._parar_thread.wait(0.5)

    def parar_thread(self):
        self._parar_thread.set()

    def verificar_agora(self, agora=None):
        """Dispara inicio/termino devidos. Deterministico p/ teste."""
        agora = agora or self._relogio()
        eventos = []
        with self._lock:
            for ag in list(self.agendamentos):
                if ag.get("estado") == "vigiando":
                    fim = None
                    try:
                        fim = datetime.fromisoformat(
                            ag["ocorrencia_fim"])
                    except Exception:
                        pass
                    if fim and agora >= fim:
                        try:
                            self._obter_vigia().desligar_fonte(
                                "agendamento:" + str(ag["id"]))
                        except Exception:
                            pass
                        eventos.append({
                            "tipo": "agendamento_encerrado",
                            "agendamento": dict(ag),
                            "mensagem": "Modo vigia agendado "
                                        "terminou: %s."
                                        % self.descricao(ag)})
                        self._encerrar_ocorrencia(ag)
                    continue
                if ag.get("estado") == "gravando":
                    fim = None
                    try:
                        fim = datetime.fromisoformat(
                            ag["ocorrencia_fim"])
                    except Exception:
                        pass
                    nosso = (self.gravador.ocupado
                             and self.gravador.agendamento_id == ag["id"])
                    if fim and agora >= fim and nosso:
                        # Termino agendado: para limpo; o evento
                        # "parado" do gravador traz os arquivos.
                        self.gravador.parar(origem="agendamento")
                    elif not nosso and not (
                            self.gravador.estado == "parando"):
                        # Parou na mao (ou deu erro): ocorrencia
                        # encerrada; recorrente segue para a proxima.
                        self._encerrar_ocorrencia(ag)
                    continue

                janela = self._janela_devida(ag, agora)
                if janela is None:
                    # Unico cuja janela acabou sem disparar (Ultron
                    # dormiu/fechou): descarta sem retroativo.
                    if not ag["dias"]:
                        try:
                            fim = datetime.fromisoformat(ag["fim"])
                        except Exception:
                            fim = None
                        if fim and fim <= agora:
                            self.agendamentos.remove(ag)
                            eventos.append({
                                "tipo": "agendamento_vencido",
                                "agendamento": dict(ag),
                                "mensagem": "Agendamento %s passou sem "
                                            "gravar e foi descartado."
                                            % self.descricao(ag)})
                    continue
                inicio, fim = janela
                ag["ultima_ocorrencia"] = inicio.date().isoformat()
                if ag.get("modo") == "vigia":
                    # Janela vigia: liga o vigia (se uma gravacao
                    # manual estiver rolando, ele espera pausado —
                    # gravacao tem prioridade — e retoma depois).
                    try:
                        ok, mensagem_vigia = self._obter_vigia(
                        ).ligar_fonte("agendamento:" + str(ag["id"]))
                    except Exception as exc:
                        ok, mensagem_vigia = False, str(exc)
                    if not ok:
                        eventos.append({
                            "tipo": "agendamento_erro",
                            "agendamento": dict(ag),
                            "mensagem": "Não consegui ligar o modo "
                                        "vigia agendado (%s): %s"
                                        % (self.descricao(ag),
                                           mensagem_vigia)})
                        if not ag["dias"]:
                            self.agendamentos.remove(ag)
                        continue
                    ag["estado"] = "vigiando"
                    ag["ocorrencia_inicio"] = inicio.isoformat(
                        timespec="seconds")
                    ag["ocorrencia_fim"] = fim.isoformat(
                        timespec="seconds")
                    texto = ("Começou o modo vigia agendado: %s "
                             "(termina às %s; grava só quando tem "
                             "movimento)." % (self.descricao(ag),
                                               fim.strftime("%H:%M")))
                    if mensagem_vigia:
                        texto += " " + mensagem_vigia
                    eventos.append({
                        "tipo": "agendamento_iniciado",
                        "agendamento": dict(ag), "mensagem": texto,
                        "atrasado": (agora - inicio).total_seconds()
                        > 90})
                    continue
                if self.gravador.ocupado:
                    eventos.append({
                        "tipo": "agendamento_pulou",
                        "agendamento": dict(ag),
                        "mensagem": "Hora de gravar (%s), mas já havia "
                                    "uma gravação em andamento — pulei "
                                    "esta ocorrência."
                                    % self.descricao(ag)})
                    if not ag["dias"]:
                        self.agendamentos.remove(ag)
                    continue
                atrasado = (agora - inicio).total_seconds() > 90
                rotulo = "agendamento %s" % self.descricao(ag)
                ok, mensagem = self.gravador.iniciar(
                    rotulo=rotulo, agendamento_id=ag["id"])
                if not ok:
                    eventos.append({
                        "tipo": "agendamento_erro",
                        "agendamento": dict(ag),
                        "mensagem": "Não consegui começar a gravação "
                                    "agendada (%s): %s"
                                    % (self.descricao(ag), mensagem)})
                    if not ag["dias"]:
                        self.agendamentos.remove(ag)
                    continue
                ag["estado"] = "gravando"
                ag["ocorrencia_inicio"] = inicio.isoformat(
                    timespec="seconds")
                ag["ocorrencia_fim"] = fim.isoformat(timespec="seconds")
                if atrasado:
                    texto = ("O Ultron abriu dentro do horário agendado "
                             "(%s): a gravação começou atrasada às %s e "
                             "termina às %s."
                             % (self.descricao(ag),
                                agora.strftime("%H:%M"),
                                fim.strftime("%H:%M")))
                else:
                    texto = ("Começou a gravação agendada: %s (termina "
                             "às %s, só vídeo)."
                             % (self.descricao(ag),
                                fim.strftime("%H:%M")))
                eventos.append({"tipo": "agendamento_iniciado",
                                "agendamento": dict(ag),
                                "mensagem": texto, "atrasado": atrasado})
            self._salvar()
            self._ultima_verificacao = agora
        for evento in eventos:
            self._avisar(evento)
        return eventos

    def _janela_devida(self, ag, agora):
        if ag["dias"]:
            janela = _ocorrencia_em_curso(ag["dias"], ag["hora_inicio"],
                                          ag["hora_fim"], agora)
            if janela is None:
                return None
            if ag.get("ultima_ocorrencia") == janela[0].date().isoformat():
                return None
            return janela
        try:
            inicio = datetime.fromisoformat(ag["inicio"])
            fim = datetime.fromisoformat(ag["fim"])
        except Exception:
            return None
        if inicio <= agora < fim:
            return inicio, fim
        return None

    def _encerrar_ocorrencia(self, ag):
        ag["estado"] = "pendente"
        ag["ocorrencia_inicio"] = None
        ag["ocorrencia_fim"] = None
        if not ag["dias"] and ag in self.agendamentos:
            self.agendamentos.remove(ag)
        self._salvar()

    def _ao_evento_gravador(self, evento):
        if evento.get("tipo") not in ("parado", "erro"):
            return
        ag_id = evento.get("agendamento_id")
        if not ag_id:
            return
        with self._lock:
            for ag in list(self.agendamentos):
                if ag["id"] == ag_id and ag.get("estado") == "gravando":
                    self._encerrar_ocorrencia(ag)
                    break


# ------------------------------------------------------------------
# Singletons compartilhados (tela + chat usam o mesmo gravador)
# ------------------------------------------------------------------
_gravador = None
_agendador = None
# RLock: obter_agendador() chama obter_gravador() por dentro.
_lock_singleton = threading.RLock()


def obter_gravador():
    global _gravador
    with _lock_singleton:
        if _gravador is None:
            _gravador = GravadorWebcam()
        return _gravador


def obter_agendador():
    global _agendador
    with _lock_singleton:
        if _agendador is None:
            _agendador = AgendadorWebcam(obter_gravador())
        return _agendador


def definir_singletons(gravador=None, agendador=None):
    """Para testes: injeta gravador/agendador falsos."""
    global _gravador, _agendador
    with _lock_singleton:
        if gravador is not None:
            _gravador = gravador
        if agendador is not None:
            _agendador = agendador


# ------------------------------------------------------------------
# Comandos de chat
# ------------------------------------------------------------------
_DIA_PALAVRAS = {
    "segunda": 0, "segundas": 0, "seg": 0,
    "terca": 1, "tercas": 1, "ter": 1,
    "quarta": 2, "quartas": 2, "qua": 2,
    "quinta": 3, "quintas": 3, "qui": 3,
    "sexta": 4, "sextas": 4, "sex": 4,
    "sabado": 5, "sabados": 5, "sab": 5,
    "domingo": 6, "domingos": 6, "dom": 6,
}
_TEMPO_RE = (r"(meio dia|meia noite|\d{1,2}(?::\d{2}|h\d{2}|h)?"
             r"(?: da manha| da tarde| da noite| da madrugada)?)")
_FAIXA_RE = re.compile(
    r"\b(?:das|de|do|da)?\s*" + _TEMPO_RE +
    r"\s*(?:as|ate|a|-)\s*(?:as\s+)?" + _TEMPO_RE + r"\b")


def _normalizar(texto):
    t = _sem_acento((texto or "").strip().lower())
    t = t.replace("meio-dia", "meio dia").replace("meia-noite",
                                                   "meia noite")
    t = re.sub(r"[^a-z0-9: -]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis) ", "", t)
    t = re.sub(r"^(por favor|faz favor) ", "", t)
    t = re.sub(r" (por favor|faz favor)$", "", t)
    return t.strip()


def _converter_tempo(texto_tempo):
    """'14:00'|'14h30'|'14h'|'14'|'meio dia'|'6 da tarde' -> 'HH:MM'."""
    texto_tempo = texto_tempo.strip()
    if texto_tempo == "meio dia":
        return "12:00"
    if texto_tempo == "meia noite":
        return "00:00"
    periodo = None
    for sufixo in (" da manha", " da tarde", " da noite",
                   " da madrugada"):
        if texto_tempo.endswith(sufixo):
            periodo = sufixo.strip()
            texto_tempo = texto_tempo[:-len(sufixo)].strip()
            break
    m = re.fullmatch(r"(\d{1,2})(?::(\d{2})|h(\d{2})|h)?", texto_tempo)
    if not m:
        return None
    hora = int(m.group(1))
    minuto = int(m.group(2) or m.group(3) or 0)
    if periodo in ("da tarde", "da noite") and hora < 12:
        hora += 12
    if periodo in ("da manha", "da madrugada") and hora == 12:
        hora = 0
    if hora == 24 and minuto == 0:
        hora = 0
    if hora > 23 or minuto > 59:
        return None
    return "%02d:%02d" % (hora, minuto)


def _extrair_dias(t):
    """Dias da semana citados no texto normalizado (ou None)."""
    if re.search(r"\b(todo dia|todos os dias|diariamente)\b", t):
        return list(range(7))
    if re.search(r"\bdias? uteis\b|\bdias? de semana\b", t):
        return list(range(5))
    if re.search(r"\bfins? de semana\b", t):
        return [5, 6]
    # Faixa de dias: "de segunda a sexta", "seg a sex".
    nomes = "|".join(sorted(_DIA_PALAVRAS, key=len, reverse=True))
    m = re.search(r"\b(?:de )?(%s)(?: feira)? a (%s)(?: feira)?\b"
                  % (nomes, nomes), t)
    if m:
        ini, fim = _DIA_PALAVRAS[m.group(1)], _DIA_PALAVRAS[m.group(2)]
        dias = []
        dia = ini
        while True:
            dias.append(dia)
            if dia == fim:
                break
            dia = (dia + 1) % 7
        return sorted(dias)
    dias = sorted(set(_DIA_PALAVRAS[p] for p in t.split()
                      if p in _DIA_PALAVRAS))
    return dias or None


def interpretar_comando(texto):
    """Reconhece comando de webcam. Dict ou None (segue p/ IA)."""
    t = _normalizar(texto)
    if not t:
        return None
    # Pergunta nao e ordem: "como gravar a webcam?" vai para a IA.
    if re.match(r"(como|qual|quais|por ?que|o que|quando|onde|quem)\b", t):
        return None
    # Tela nao e webcam: nao captura "grava minha tela".
    if "tela" in t and "webcam" not in t and "camera" not in t:
        return None

    menciona = bool(re.search(r"\b(webcam|camera|gravacao|gravar|grava|"
                              r"grave|agendar|agenda|agende)\b", t))

    # ---- listar / cancelar agendamentos ----
    if "agendamento" in t and re.search(r"\b(mostra|mostrar|lista|"
                                        r"listar|ver|quais)\b", t):
        return {"tipo": "listar_agendamentos"}
    if re.search(r"\b(cancela|cancelar|apaga|apagar|remove|remover)\b", t) \
            and ("agendamento" in t or "gravacao" in t):
        return {"tipo": "cancelar_agendamento",
                "todos": "todos" in t or "todas" in t}

    # ---- parar ----
    if re.search(r"\b(para|parar|pare|encerra|encerrar|termina|"
                 r"terminar|finaliza|finalizar|desliga|"
                 r"desligar|desligue)\b.*\b(gravar|"
                 r"gravacao|webcam|camera)\b", t) \
            or t in ("para de gravar", "parar gravacao",
                     "para a gravacao"):
        return {"tipo": "parar"}

    # ---- agendar (faixa de horarios) ----
    m = _FAIXA_RE.search(t)
    if m and (menciona or "webcam" in t):
        hora_inicio = _converter_tempo(m.group(1))
        hora_fim = _converter_tempo(m.group(2))
        if hora_inicio is None or hora_fim is None:
            return {"tipo": "erro",
                    "mensagem": "Não entendi esses horários. Tenta "
                                "assim: grava minha webcam das 14:00 "
                                "às 15:00."}
        dias = _extrair_dias(t)
        data_alvo = None
        if not dias:
            dias = []
            # "hoje"/"amanha" explicitos so no agendamento unico.
            resto = t[:m.start()] + " " + t[m.end():]
            # (marcado depois, com a data de verdade, em executar)
            if re.search(r"\bamanha\b", resto):
                data_alvo = "amanha"
            elif re.search(r"\bhoje\b", resto):
                data_alvo = "hoje"
        return {"tipo": "agendar", "dias": dias,
                "hora_inicio": hora_inicio, "hora_fim": hora_fim,
                "data_alvo": data_alvo}

    # ---- gravar por tempo ("por 10 minutos") nao e suportado ----
    if re.search(r"\b(grava|gravar)\b", t) and \
            re.search(r"\bpor \d+ (minuto|minutos|hora|horas)\b", t):
        return {"tipo": "erro",
                "mensagem": "Gravar 'por X minutos' eu ainda não faço. "
                            "Usa horário: 'grava minha webcam das "
                            "14:00 às 15:00' — ou grava agora e depois "
                            "diz 'para de gravar'."}

    # ---- horario solto sem termino ----
    if menciona and re.search(r"\b(as|a) " + _TEMPO_RE + r"\b", t) \
            and re.search(r"\b(grava|gravar|agenda|agendar)\b", t):
        return {"tipo": "erro",
                "mensagem": "Faltou o horário de término. Tenta: "
                            "'grava minha webcam das 14:00 às 15:00'."}

    # ---- comecar agora ----
    if re.search(r"\b(grava|gravar|grave)\b.*\b(webcam|camera|video)\b",
                 t) \
            or re.search(r"\b(webcam|camera)\b.*\b(grava|gravar)\b", t) \
            or re.search(r"\b(comeca|comecar|inicia|iniciar|liga|"
                         r"ligar)\b.*\b(gravar|gravacao)\b", t) \
            or t in ("grava", "gravar", "comeca a gravar",
                     "inicia a gravacao"):
        return {"tipo": "iniciar"}
    return None


def executar_comando_chat(texto, agora=None, gravador=None,
                          agendador=None):
    """(atendido, resposta). Nao atendido = segue o caminho normal."""
    acao = interpretar_comando(texto)
    if acao is None:
        return False, ""
    agora = agora or datetime.now()
    gravador = gravador or obter_gravador()
    tipo = acao["tipo"]

    if tipo == "erro":
        return True, acao["mensagem"]

    if tipo == "iniciar":
        ok, mensagem = gravador.iniciar(rotulo="chat")
        if ok:
            mensagem += (" Quando quiser encerrar, diz 'para de "
                         "gravar'. Salvo em arquivos de 1h na pasta "
                         "Vídeos.")
        return True, mensagem

    if tipo == "parar":
        _ok, mensagem = gravador.parar()
        return True, mensagem

    # Daqui para baixo precisa do agendador.
    agendador = agendador or obter_agendador()

    if tipo == "agendar":
        data_alvo = None
        if acao.get("data_alvo") == "hoje":
            data_alvo = agora.date()
        elif acao.get("data_alvo") == "amanha":
            data_alvo = agora.date() + timedelta(days=1)
        _ok, mensagem, _ag = agendador.adicionar(
            acao["dias"], acao["hora_inicio"], acao["hora_fim"],
            agora=agora, origem="chat", data_alvo=data_alvo)
        return True, mensagem

    if tipo == "listar_agendamentos":
        lista = agendador.listar()
        if not lista:
            return True, ("Nenhum agendamento de webcam. Tenta: "
                          "'grava minha webcam todo dia das 06:00 às "
                          "12:00'.")
        linhas = []
        for ag in lista[:8]:
            prox = agendador.proxima(ag, agora)
            extra = ""
            if ag.get("estado") == "gravando":
                extra = " (gravando agora)"
            elif prox:
                extra = " (próxima: %s %s)" % (
                    DIAS_CURTO[prox[0].weekday()],
                    prox[0].strftime("%d/%m %H:%M"))
            linhas.append("• %s%s" % (agendador.descricao(ag), extra))
        return True, ("Agendamentos da webcam (só com o Ultron "
                      "aberto):\n" + "\n".join(linhas))

    if tipo == "cancelar_agendamento":
        lista = agendador.listar()
        if not lista:
            return True, "Não há agendamento de webcam para cancelar."
        if acao.get("todos") or len(lista) == 1:
            mensagens = []
            for ag in lista:
                _ok, mensagem = agendador.cancelar(ag["id"])
                mensagens.append(mensagem)
            return True, "\n".join(mensagens)
        linhas = ["• %s" % agendador.descricao(ag) for ag in lista]
        return True, ("Tem mais de um agendamento:\n" + "\n".join(linhas)
                      + "\nDiz 'cancela todos os agendamentos da "
                        "webcam' para apagar todos, ou cancela um por "
                        "um na tela Habilidades > Dispositivos.")

    return False, ""
