# drive_envio.py — Ultron v6.6
# Envio das gravacoes da webcam pro Google Drive, do jeito honesto:
# gravar em tempo real direto no Drive NAO e confiavel (o Drive nao
# e uma pasta local; se a internet cair no meio, perde a gravacao).
# Entao o Ultron grava local como sempre e, ao fechar cada arquivo
# de 1 hora, envia sozinho pro Drive via rclone — SE o Carlos ligar
# o interruptor "Enviar pro Drive ao terminar" (desligado de fabrica).
#
# Sem senha do Google dentro do Ultron: a autorizacao fica no
# rclone, fora do app (rclone config, uma vez). Sem rclone ou sem
# remote do tipo drive configurado, nada quebra: a tela mostra a
# dica de instalacao/configuracao e o interruptor nao finge que
# esta funcionando (os arquivos ficam na fila, esperando).
#
# Fila persistente na mesma configuracao local da webcam
# (webcam_config.json, via webcam_gravacao): sobrevive a fechar e
# abrir o Ultron. Falhou o envio, tenta de novo sozinho com espera
# crescente (1, 5, 15 min; depois fica em 15 min). "Apagar do PC
# depois de enviar" (desligado de fabrica) so apaga o arquivo local
# DEPOIS do envio confirmado; pendente de envio tambem e protegido
# da limpeza automatica por idade (webcam_gravacao cuida disso).
#
# Este modulo nao usa Qt: thread propria + ouvintes (callbacks).
# Quem chama da interface transforma o aviso em sinal Qt.
import os
import re
import shutil
import subprocess
import threading
import time
from datetime import datetime

import webcam_gravacao

ESPERAS_RETRY_S = (60, 300, 900)     # 1, 5, 15 min (depois 15)
TIMEOUT_RCLONE_S = 2 * 3600          # arquivo de 1h pode demorar
DICA_RCLONE = ("Pra enviar pra nuvem (Google Drive, OneDrive...), "
               "instale e configure o rclone uma vez: sudo apt "
               "install rclone, depois rclone config e escolha o "
               "tipo Google Drive ou Microsoft OneDrive. A senha/"
               "autorização fica no rclone, fora do Ultron.")

_ouvintes = []
_lock = threading.RLock()
_lock_processamento = threading.Lock()  # nunca dois envios do mesmo arquivo
_evento_acordar = threading.Event()
_thread = None
_cache_deteccao = {"quando": 0.0, "resultado": None}


def adicionar_ouvinte(funcao):
    with _lock:
        if funcao not in _ouvintes:
            _ouvintes.append(funcao)


def _avisar(evento):
    with _lock:
        ouvintes = list(_ouvintes)
    for funcao in ouvintes:
        try:
            funcao(evento)
        except Exception:
            pass


# ------------------------------------------------------------------
# Deteccao do rclone + remote drive
# ------------------------------------------------------------------
def _rodar_curto(args, timeout=10):
    try:
        proc = subprocess.run(args, capture_output=True, text=True,
                              timeout=timeout)
        return proc.returncode, proc.stdout or "", proc.stderr or ""
    except Exception as exc:
        return None, "", str(exc)


def detectar_remotes(forcar=False, caminho_rclone=None):
    """[{nome, remote, tipo}] de todos os remotes do rclone.

    tipo vem do `rclone config show` (drive, onedrive, ...).
    Lista vazia = sem rclone ou sem remote configurado.
    """
    agora = time.monotonic()
    if (not forcar and caminho_rclone is None
            and _cache_deteccao["resultado"] is not None
            and agora - _cache_deteccao["quando"] < 30):
        return [dict(r) for r in _cache_deteccao["resultado"]]
    rclone = caminho_rclone or shutil.which("rclone")
    remotes = []
    if rclone:
        rc, saida, _erro = _rodar_curto([rclone, "listremotes"])
        if rc == 0:
            for linha in saida.splitlines():
                nome = linha.strip().rstrip(":")
                if not nome:
                    continue
                tipo = ""
                rc2, conf, _e2 = _rodar_curto(
                    [rclone, "config", "show", nome])
                if rc2 == 0:
                    achado = re.search(r"(?m)^\s*type\s*=\s*(\S+)",
                                       conf)
                    if achado:
                        tipo = achado.group(1)
                remotes.append({"nome": nome, "remote": nome + ":",
                                "tipo": tipo})
    if caminho_rclone is None:
        _cache_deteccao["quando"] = agora
        _cache_deteccao["resultado"] = [dict(r) for r in remotes]
    return remotes


def rotulo_tipo(tipo):
    return {"drive": "Google Drive",
            "onedrive": "OneDrive"}.get(tipo, tipo or "nuvem")


def escolher_remote(cfg=None, caminho_config=None,
                    caminho_rclone=None):
    """Remote efetivo: o escolhido na tela; se nao houver escolha
    (ou ela sumiu), o primeiro drive/onedrive, senao o primeiro.
    None = sem rclone/sem remote."""
    remotes = detectar_remotes(caminho_rclone=caminho_rclone)
    if not remotes:
        return None
    if cfg is None:
        cfg = webcam_gravacao.carregar_config(caminho_config)
    escolhido = cfg.get("remote_nuvem")
    for remote in remotes:
        if remote["remote"] == escolhido:
            return remote
    for remote in remotes:
        if remote["tipo"] in ("drive", "onedrive"):
            return remote
    return remotes[0]


def detectar_rclone(forcar=False, caminho_rclone=None):
    """Compat: {instalado, remote, dica, remotes}."""
    rclone = caminho_rclone or shutil.which("rclone")
    remotes = detectar_remotes(forcar=forcar,
                               caminho_rclone=caminho_rclone)
    escolhido = escolher_remote(caminho_rclone=caminho_rclone) \
        if remotes else None
    return {"instalado": bool(rclone),
            "remote": escolhido["remote"] if escolhido else None,
            "remotes": remotes,
            "dica": "" if escolhido else DICA_RCLONE}


# ------------------------------------------------------------------
# Fila (persistida no webcam_config.json)
# ------------------------------------------------------------------
def enfileirar_se_ativado(caminho, caminho_config=None):
    """Chamado ao fechar cada arquivo. So enfileira se ligado."""
    cfg = webcam_gravacao.carregar_config(caminho_config)
    if not cfg.get("enviar_nuvem"):
        return False
    return enfileirar(caminho, caminho_config=caminho_config)


def enfileirar(caminho, caminho_config=None):
    caminho = os.path.abspath(str(caminho))
    if not os.path.isfile(caminho):
        return False
    with _lock:
        cfg = webcam_gravacao.carregar_config(caminho_config)
        fila = cfg.get("fila_drive") or []
        if any(os.path.abspath(str(i.get("caminho"))) == caminho
               for i in fila):
            return True                    # ja esta na fila
        fila.append({"caminho": caminho, "tentativas": 0,
                     "proxima_tentativa": 0, "ultimo_erro": ""})
        webcam_gravacao.atualizar_config(caminho_config,
                                         fila_drive=fila)
    _avisar({"tipo": "drive_enfileirado", "arquivo": caminho,
             "pendentes": len(fila)})
    iniciar_worker(caminho_config=caminho_config)
    return True


def pendentes(caminho_config=None):
    cfg = webcam_gravacao.carregar_config(caminho_config)
    return list(cfg.get("fila_drive") or [])


def _salvar_estado(caminho_config, fila, ultimo_envio=None):
    mudancas = {"fila_drive": fila}
    if ultimo_envio is not None:
        mudancas["ultimo_envio"] = ultimo_envio
    webcam_gravacao.atualizar_config(caminho_config, **mudancas)


def _comando_envio(rclone, remote, pasta_nuvem, caminho):
    destino = remote + (pasta_nuvem or "Ultron Webcam").strip("/")
    return [rclone, "copy", caminho, destino]


def _enviar_com_rclone(caminho, cfg, caminho_rclone=None):
    """(ok, erro). Copy sempre: apagar local e passo separado,
    so depois do sucesso confirmado aqui."""
    if not (caminho_rclone or shutil.which("rclone")):
        return False, "rclone não instalado. " + DICA_RCLONE
    escolhido = escolher_remote(cfg=cfg,
                                caminho_rclone=caminho_rclone)
    if escolhido is None:
        return False, ("rclone instalado, mas sem nenhum remote "
                       "configurado. " + DICA_RCLONE)
    rclone = caminho_rclone or shutil.which("rclone")
    cmd = _comando_envio(rclone, escolhido["remote"],
                         cfg.get("pasta_nuvem"), caminho)
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              timeout=TIMEOUT_RCLONE_S)
    except subprocess.TimeoutExpired:
        return False, "O envio pra nuvem demorou demais e foi cancelado."
    except Exception as exc:
        return False, "Não consegui rodar o rclone: %s" % exc
    if proc.returncode == 0:
        return True, ""
    detalhe = (proc.stderr or proc.stdout or "").strip().splitlines()
    return False, ("rclone falhou (código %s)%s"
                   % (proc.returncode,
                      ": " + detalhe[-1] if detalhe else ""))


def processar_fila_uma_vez(agora=None, caminho_config=None,
                           enviador=None):
    """Tenta enviar os pendentes vencidos. Deterministico p/ teste.

    enviador(caminho, cfg) -> (ok, erro); padrao = rclone de verdade.
    Devolve lista de resultados [{arquivo, ok, erro}].
    """
    with _lock_processamento:
        return _processar_fila_uma_vez(agora, caminho_config, enviador)


def _processar_fila_uma_vez(agora=None, caminho_config=None,
                             enviador=None):
    agora = time.time() if agora is None else float(agora)
    enviador = enviador or (lambda c, cfg: _enviar_com_rclone(c, cfg))
    resultados = []
    with _lock:
        cfg = webcam_gravacao.carregar_config(caminho_config)
        fila = list(cfg.get("fila_drive") or [])
    for item in list(fila):
        caminho = str(item.get("caminho") or "")
        if float(item.get("proxima_tentativa") or 0) > agora:
            continue
        if not os.path.isfile(caminho):
            # Sumiu do PC (apagado na mao): sai da fila, sem erro.
            with _lock:
                cfg = webcam_gravacao.carregar_config(caminho_config)
                fila = [i for i in cfg.get("fila_drive") or []
                        if i.get("caminho") != caminho]
                _salvar_estado(caminho_config, fila)
            continue
        _avisar({"tipo": "drive_enviando", "arquivo": caminho})
        with _lock:
            cfg = webcam_gravacao.carregar_config(caminho_config)
            _salvar_estado(caminho_config, cfg.get("fila_drive") or [],
                           {"estado": "enviando",
                            "arquivo": os.path.basename(caminho),
                            "quando": datetime.now().isoformat(
                                timespec="seconds"), "erro": ""})
        try:
            ok, erro = enviador(caminho, cfg)
        except Exception as exc:
            ok, erro = False, str(exc)
        agora_txt = datetime.now().isoformat(timespec="seconds")
        with _lock:
            cfg = webcam_gravacao.carregar_config(caminho_config)
            fila = list(cfg.get("fila_drive") or [])
            if ok:
                fila = [i for i in fila
                        if i.get("caminho") != caminho]
                _salvar_estado(caminho_config, fila,
                               {"estado": "enviado",
                                "arquivo": os.path.basename(caminho),
                                "quando": agora_txt, "erro": ""})
            else:
                for i in fila:
                    if i.get("caminho") == caminho:
                        tentativas = int(i.get("tentativas") or 0) + 1
                        i["tentativas"] = tentativas
                        espera = ESPERAS_RETRY_S[
                            min(tentativas - 1,
                                len(ESPERAS_RETRY_S) - 1)]
                        i["proxima_tentativa"] = agora + espera
                        i["ultimo_erro"] = erro
                _salvar_estado(caminho_config, fila,
                               {"estado": "erro",
                                "arquivo": os.path.basename(caminho),
                                "quando": agora_txt, "erro": erro})
        if ok and cfg.get("apagar_apos_enviar"):
            # So depois do sucesso confirmado, e so o arquivo que
            # foi enviado (padrao de nome do Ultron, por seguranca).
            try:
                if re.match(r"^ultron-(webcam|vigia)-.*\.mp4$|^ultron-rosto-.*\.jpg$",
                            os.path.basename(caminho)):
                    os.remove(caminho)
            except Exception:
                pass
        resultados.append({"arquivo": caminho, "ok": bool(ok),
                           "erro": erro})
        _avisar({"tipo": "drive_enviado" if ok else "drive_erro",
                 "arquivo": caminho, "erro": erro,
                 "pendentes": len(pendentes(caminho_config))})
    return resultados


# ------------------------------------------------------------------
# Worker (thread): acorda, envia o que venceu, dorme ate o proximo
# ------------------------------------------------------------------
def iniciar_worker(caminho_config=None):
    """Retoma a fila (ao abrir o Ultron / ao ligar o interruptor)."""
    global _thread
    cfg = webcam_gravacao.carregar_config(caminho_config)
    if not cfg.get("enviar_nuvem"):
        return False
    with _lock:
        if _thread is not None and _thread.is_alive():
            _evento_acordar.set()
            return True
        _thread = threading.Thread(
            target=_laco_worker, args=(caminho_config,), daemon=True)
        _thread.start()
    return True


def _laco_worker(caminho_config):
    while True:
        try:
            cfg = webcam_gravacao.carregar_config(caminho_config)
            if not cfg.get("enviar_nuvem"):
                return
            processar_fila_uma_vez(caminho_config=caminho_config)
            fila = pendentes(caminho_config)
            if not fila:
                return
            agora = time.time()
            proxima = min(float(i.get("proxima_tentativa") or 0)
                          for i in fila)
            espera = max(1.0, min(60.0, proxima - agora))
        except Exception:
            espera = 60.0
        _evento_acordar.wait(espera)
        _evento_acordar.clear()


def texto_status(caminho_config=None):
    """Linha curta pra tela: ultimo envio + pendentes."""
    cfg = webcam_gravacao.carregar_config(caminho_config)
    fila = cfg.get("fila_drive") or []
    ultimo = cfg.get("ultimo_envio") or {}
    partes = []
    if ultimo.get("arquivo"):
        hora = ""
        try:
            hora = datetime.fromisoformat(
                str(ultimo.get("quando"))).strftime("%d/%m %H:%M")
        except Exception:
            pass
        estado = {"enviando": "enviando", "enviado": "enviado",
                  "erro": "erro ao enviar"}.get(
                      ultimo.get("estado"), ultimo.get("estado") or "")
        partes.append("Último envio: %s %s%s" % (
            estado, ultimo["arquivo"],
            (" · " + hora) if hora else ""))
        if ultimo.get("estado") == "erro" and ultimo.get("erro"):
            partes.append(str(ultimo["erro"]))
    if fila:
        partes.append("%d arquivo(s) na fila da nuvem" % len(fila))
    if not partes:
        return "Nenhum envio pra nuvem ainda."
    return " · ".join(partes)
