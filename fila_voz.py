# fila_voz.py — Ultron v7.7.8
# Correcao do Senhor: "Duas vozes falando — uma
# so." Causa: cada caminho falava por conta
# propria — ServicoVoz do Piper (e instancias
# novas a cada teste de modelo/ajuste), thread
# solta do Edge/Kokoro, fallback pro Piper — sem
# trava comum. Duas origens/motores ao mesmo
# tempo = duas vozes juntas.
# Agora TODA fala passa por esta fila unica
# serializada: uma sintese/reproducao por vez,
# entre motores (Piper/Edge/Kokoro) e origens
# (Conversa, alerta, briefing, teste, papel).
# - Normal: espera na fila (FIFO, teto curto).
# - Urgente (conversa nova, teste clicado):
#   interrompe a atual de forma limpa (mata o
#   processo de audio registrado) e descarta as
#   pendentes comuns. Nunca sobrepoe.
# - Processo de audio/sintese se registra aqui;
#   cancelar mata o processo de verdade.
# - Orfao de restart/update: processo de TTS
#   antigo (arquivo temporario ultron-voz-/
#   ultron-edge-/ultron-kokoro- na linha de
#   comando) e encerrado na abertura e na troca
#   de motor — sem tocar em player do Senhor
#   (musica dele nao tem esse temporario).
# Sem Qt e sem rede: testavel com fakes.
import os
import signal
import threading
import time

_TETO_PENDENTES = 6
_MARCAS_ORFAO = ("ultron-voz-", "ultron-edge-",
                 "ultron-kokoro-")


def _matar_proc(proc):
    if proc is None:
        return
    try:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
    except Exception:
        pass


class FilaVozUnica(object):
    """Uma voz por vez. fn(cancelar_evento) roda
    na thread trabalhadora, serializada."""

    def __init__(self):
        self._lock = threading.Lock()
        self._pendentes = []
        self._atual = None
        self._proc = None
        self._thread = None
        self._local = threading.local()

    # -- estado --
    @property
    def falando(self):
        with self._lock:
            return self._atual is not None

    def estado(self):
        with self._lock:
            return {
                "falando": self._atual is not None,
                "origem": (self._atual or {}).get(
                    "origem", ""),
                "pendentes": len(self._pendentes),
            }

    def dentro_da_fila(self):
        return bool(getattr(self._local, "dentro",
                            False))

    # -- entrada --
    def enfileirar(self, fn, origem="",
                   urgente=False):
        """Agenda fn e devolve o bilhete (dict com
        'pronto' Event e 'resultado'). Urgente
        interrompe a fala atual limpo e descarta
        pendentes comuns."""
        bilhete = {
            "fn": fn, "origem": str(origem or ""),
            "urgente": bool(urgente),
            "cancelar": threading.Event(),
            "pronto": threading.Event(),
            "resultado": None, "cancelado": False,
        }
        with self._lock:
            if urgente:
                for pendente in self._pendentes:
                    pendente["cancelado"] = True
                    pendente["cancelar"].set()
                    pendente["pronto"].set()
                self._pendentes = []
                atual = self._atual
                proc = self._proc
                if atual is not None:
                    atual["cancelado"] = True
                    atual["cancelar"].set()
            else:
                atual, proc = None, None
                # Teto: fala velha demais nao acumula
                # (alerta atrasado nao vira eco).
                while len(self._pendentes) >= \
                        _TETO_PENDENTES:
                    velho = self._pendentes.pop(0)
                    velho["cancelado"] = True
                    velho["cancelar"].set()
                    velho["pronto"].set()
            self._pendentes.append(bilhete)
            self._garantir_thread()
        if urgente and atual is not None:
            _matar_proc(proc)
        return bilhete

    def executar_e_esperar(self, fn, origem="",
                           urgente=False,
                           timeout=None):
        """Enfileira e espera o resultado (quem
        chama ja esta em thread). Dentro da fila
        roda direto: ja esta serializado, esperar
        seria deadlock."""
        if self.dentro_da_fila():
            return fn(threading.Event())
        bilhete = self.enfileirar(
            fn, origem=origem, urgente=urgente)
        bilhete["pronto"].wait(timeout)
        return bilhete.get("resultado")

    def parar_tudo(self):
        """Cala agora: cancela atual (matando o
        processo) e descarta pendentes."""
        with self._lock:
            for pendente in self._pendentes:
                pendente["cancelado"] = True
                pendente["cancelar"].set()
                pendente["pronto"].set()
            self._pendentes = []
            atual = self._atual
            proc = self._proc
            if atual is not None:
                atual["cancelado"] = True
                atual["cancelar"].set()
        _matar_proc(proc)

    # -- processo atual (sintese/player) --
    def registrar_processo(self, proc):
        with self._lock:
            self._proc = proc
            atual = self._atual
            cancelar = bool(
                atual is not None
                and atual["cancelar"].is_set())
        if cancelar:
            _matar_proc(proc)

    def limpar_processo(self, proc):
        with self._lock:
            if self._proc is proc:
                self._proc = None

    # -- interno --
    def _garantir_thread(self):
        if self._thread is not None \
                and self._thread.is_alive():
            return
        self._thread = threading.Thread(
            target=self._trabalhar, daemon=True,
            name="ultron-fila-voz")
        self._thread.start()

    def _trabalhar(self):
        self._local.dentro = True
        while True:
            with self._lock:
                if not self._pendentes:
                    self._atual = None
                    self._thread = None
                    return
                bilhete = self._pendentes.pop(0)
                self._atual = bilhete
                self._proc = None
            try:
                if not bilhete["cancelar"].is_set():
                    bilhete["resultado"] = \
                        bilhete["fn"](
                            bilhete["cancelar"])
            except Exception:
                bilhete["resultado"] = None
            finally:
                with self._lock:
                    if self._atual is bilhete:
                        self._atual = None
                    self._proc = None
                bilhete["pronto"].set()


_FILA = None
_FILA_LOCK = threading.Lock()


def obter_fila():
    global _FILA
    with _FILA_LOCK:
        if _FILA is None:
            _FILA = FilaVozUnica()
        return _FILA


def matar_orfaos_tts(pasta_proc="/proc",
                      pid_proprio=None):
    """Encerra TTS orfao de processo antigo
    (restart/update): so quem tem o temporario
    do Ultron na linha de comando. Devolve
    quantos encerrou. Nunca o proprio processo,
    nunca player generico do Senhor."""
    pid_proprio = pid_proprio or os.getpid()
    # Nunca o proprio processo nem quem o lancou
    # (ancestrais): so orfao de verdade.
    protegidos = {pid_proprio}
    try:
        atual = pid_proprio
        for _ in range(12):
            with open(os.path.join(
                    pasta_proc, str(atual), "stat"),
                    encoding="utf-8",
                    errors="replace") as f:
                campos = f.read().rsplit(")", 1)[-1]\
                    .split()
            pai = int(campos[1])
            if pai <= 1 or pai in protegidos:
                break
            protegidos.add(pai)
            atual = pai
    except Exception:
        pass
    mortos = 0
    try:
        entradas = os.listdir(pasta_proc)
    except Exception:
        return 0
    for nome in entradas:
        if not nome.isdigit():
            continue
        pid = int(nome)
        if pid in protegidos:
            continue
        try:
            with open(os.path.join(
                    pasta_proc, nome, "cmdline"),
                    "rb") as f:
                cmdline = f.read().decode(
                    "utf-8", "replace")
        except Exception:
            continue
        if not any(marca in cmdline
                   for marca in _MARCAS_ORFAO):
            continue
        try:
            os.kill(pid, signal.SIGTERM)
            mortos += 1
        except Exception:
            continue
    if mortos:
        # Respiro curto e confere quem sobrou.
        time.sleep(0.3)
        for nome in entradas:
            if not nome.isdigit():
                continue
            pid = int(nome)
            if pid in protegidos:
                continue
            try:
                with open(os.path.join(
                        pasta_proc, nome, "cmdline"),
                        "rb") as f:
                    cmdline = f.read().decode(
                        "utf-8", "replace")
            except Exception:
                continue
            if any(marca in cmdline
                   for marca in _MARCAS_ORFAO):
                try:
                    os.kill(pid, signal.SIGKILL)
                except Exception:
                    pass
    return mortos
