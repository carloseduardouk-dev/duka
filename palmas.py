# palmas.py — Ultron v7.2.6
# Acordar com duas palmas (ideia surrupiada do projeto
# OpenJarvis, de Stanford — crédito na tela e no LEIA-ME;
# nenhum código copiado, nenhum projeto instalado).
#
# Regras duras daqui:
# - DESLIGADO por padrão: microfone só abre se o Carlos
#   ligar em Configurações → Voz (ou pelo chat), e o
#   indicador visível mostra quando tá ouvindo.
# - Nada é gravado: o áudio vira só nível/picos em
#   memória, na hora, e some. Sem arquivo, sem Diário
#   com som, sem nuvem.
# - Palma de verdade é pico curto e seco: sobe muito
#   acima do fundo, com crista alta (pico >> média) e
#   cai rápido. Barulho comum/TV é sustentado: o fundo
#   adaptativo sobe junto e a crista é baixa — não acorda.
# - Duas palmas numa janela curta (0,25–1,0 s), com
#   debounce entre elas e respiro depois de acordar.
# - Sem dependência nova: escuta com parecord (Pulse/
#   PipeWire) ou arecord (ALSA), o que o Mint tiver;
#   sem nenhum dos dois, confessa e não finge ouvir.
import json
import math
import os
import re
import shutil
import struct
import subprocess
import threading
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "palmas_estado.json"
SENSIBILIDADES = ("baixa", "media", "alta")
# Limiar absoluto de pico (amostra int16, máx 32767) e
# quanto o pico precisa passar do fundo adaptativo.
_LIMIARES = {
    "baixa": {"pico_min": 14000, "vezes_fundo": 6.0},
    "media": {"pico_min": 9000, "vezes_fundo": 4.5},
    "alta": {"pico_min": 5500, "vezes_fundo": 3.5},
}
JANELA_MIN_S = 0.25
JANELA_MAX_S = 1.0
DEBOUNCE_S = 0.20
RESPOSTA_COOLDOWN_S = 4.0


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_PALMAS_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    """{ligado, sensibilidade}. Padrão: DESLIGADO."""
    estado = {"ligado": False, "sensibilidade": "media"}
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            estado["ligado"] = bool(dados.get("ligado"))
            sens = str(dados.get("sensibilidade")
                       or "media").lower()
            if sens in SENSIBILIDADES:
                estado["sensibilidade"] = sens
    except Exception:
        pass
    return estado


def salvar_estado(ligado=None, sensibilidade=None,
                  pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    if ligado is not None:
        estado["ligado"] = bool(ligado)
    if sensibilidade in SENSIBILIDADES:
        estado["sensibilidade"] = sensibilidade
    try:
        caminho = _caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
    except Exception:
        pass
    return estado


class DetectorPalmas:
    """Detector puro e testável: recebe quadros de
    amostras int16 (lista de ints) com o instante e
    devolve True só na segunda palma da janela."""

    def __init__(self, sensibilidade="media"):
        self.sensibilidade = sensibilidade \
            if sensibilidade in SENSIBILIDADES else "media"
        self.fundo = 300.0        # nível de fundo (RMS)
        self._ultima_palma = None
        self._ultimo_pico = -10.0
        self._acordou_em = -10.0
        self.palmas_vistas = 0

    def definir_sensibilidade(self, sensibilidade):
        if sensibilidade in SENSIBILIDADES:
            self.sensibilidade = sensibilidade
        self._ultima_palma = None

    def _eh_palma(self, amostras):
        if not amostras:
            return False
        pico = max(abs(int(a)) for a in amostras)
        soma = sum(float(a) * float(a) for a in amostras)
        rms = math.sqrt(soma / len(amostras)) or 1.0
        lim = _LIMIARES[self.sensibilidade]
        crista = pico / rms
        # Palma: pico alto, muito acima do fundo e seco
        # (crista alta). TV/voz/música sustentada tem
        # crista baixa e o fundo já subiu junto.
        eh = (pico >= lim["pico_min"]
              and pico >= self.fundo * lim["vezes_fundo"]
              and crista >= 3.0)
        if not eh:
            # Fundo adaptativo: aprende o barulho comum
            # devagar, sem perseguir pico de palma.
            alvo = min(rms, 6000.0)
            self.fundo = self.fundo * 0.92 + alvo * 0.08
            self.fundo = max(80.0, min(6000.0, self.fundo))
        return eh

    def alimentar(self, amostras, agora=None):
        agora = time.time() if agora is None else float(agora)
        if agora - self._acordou_em < RESPOSTA_COOLDOWN_S:
            return False
        if not self._eh_palma(amostras):
            return False
        if agora - self._ultimo_pico < DEBOUNCE_S:
            return False          # eco da mesma palma
        self._ultimo_pico = agora
        self.palmas_vistas += 1
        if self._ultima_palma is None:
            self._ultima_palma = agora
            return False
        intervalo = agora - self._ultima_palma
        if JANELA_MIN_S <= intervalo <= JANELA_MAX_S:
            self._ultima_palma = None
            self._acordou_em = agora
            return True
        # Fora da janela: esta vira a primeira da próxima.
        self._ultima_palma = agora
        return False


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


def reconhecer_comando_palmas(texto):
    """Chat: liga/desliga/sensibilidade. None se não for.
    Parafrases do Carlos, com erro de digitação comum."""
    t = _sem_acento(texto)
    if "palma" not in t:
        return None
    if re.search(r"\b(desliga|desligar|para|parar|tira|"
                 r"cancela)\b", t):
        return {"ligado": False}
    sens = None
    if re.search(r"mais sensivel|aumenta.*sensibilidade|"
                 r"sensibilidade alta", t):
        sens = "alta"
    elif re.search(r"menos sensivel|diminui.*sensibilidade|"
                   r"sensibilidade baixa", t):
        sens = "baixa"
    elif "sensibilidade media" in t:
        sens = "media"
    if re.search(r"\b(liga|ligar|ativa|ativar|acorda|"
                 r"acordar)\b", t):
        resultado = {"ligado": True}
        if sens:
            resultado["sensibilidade"] = sens
        return resultado
    if sens:
        return {"sensibilidade": sens}
    return None


class EscutaPalmas:
    """Thread de escuta (só quando ligado). Chama
    ao_acordar() na thread dela — quem usa leva pra
    thread da tela por sinal. ao_estado(ouvindo, texto)
    alimenta o indicador visível."""

    def __init__(self, ao_acordar, ao_estado=None,
                 sensibilidade="media", which=None):
        self.ao_acordar = ao_acordar
        self.ao_estado = ao_estado
        self.detector = DetectorPalmas(sensibilidade)
        self._which = which or shutil.which
        self._proc = None
        self._thread = None
        self._parar = threading.Event()
        self.ouvindo = False
        self.erro = ""

    def _comando(self):
        parecord = self._which("parecord")
        if parecord:
            return [parecord, "--raw", "--format=s16le",
                    "--rate=16000", "--channels=1",
                    "--latency-msec=30"]
        arecord = self._which("arecord")
        if arecord:
            return [arecord, "-q", "-f", "S16_LE",
                    "-r", "16000", "-c", "1", "-t", "raw"]
        return None

    def _avisar(self, ouvindo, texto=""):
        self.ouvindo = bool(ouvindo)
        if self.ao_estado is not None:
            try:
                self.ao_estado(bool(ouvindo), texto)
            except Exception:
                pass

    def iniciar(self):
        if self._thread is not None \
                and self._thread.is_alive():
            return True
        comando = self._comando()
        if comando is None:
            self.erro = ("não achei parecord nem arecord "
                         "neste PC pra ouvir o microfone")
            self._avisar(False, self.erro)
            return False
        self._parar.clear()
        self.erro = ""
        self._thread = threading.Thread(
            target=self._rodar, args=(comando,),
            daemon=True)
        self._thread.start()
        return True

    def _rodar(self, comando):
        try:
            self._proc = subprocess.Popen(
                comando, stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL)
        except Exception as exc:
            self.erro = "não consegui abrir o microfone"
            self._avisar(False, self.erro)
            return
        self._avisar(True, "ouvindo palmas")
        # Quadros de ~30 ms a 16 kHz mono int16.
        tamanho = 480 * 2
        try:
            while not self._parar.is_set():
                dados = self._proc.stdout.read(tamanho)
                if not dados:
                    break
                n = len(dados) // 2
                amostras = struct.unpack(
                    "<%dh" % n, dados[:n * 2])
                if self.detector.alimentar(amostras):
                    try:
                        self.ao_acordar()
                    except Exception:
                        pass
        except Exception:
            pass
        finally:
            self._avisar(False, self.erro)
            self._encerrar_proc()

    def _encerrar_proc(self):
        proc, self._proc = self._proc, None
        if proc is not None:
            try:
                proc.terminate()
                proc.wait(timeout=2)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass

    def parar(self):
        self._parar.set()
        self._encerrar_proc()
        self._avisar(False, "")


def texto_estado(estado=None, ouvindo=False, erro=""):
    estado = estado or carregar_estado()
    if not estado.get("ligado"):
        return ("Acordar com duas palmas: desligado "
                "(microfone fechado).")
    if erro:
        return ("Acordar com duas palmas: ligado, mas "
                "%s — não tô ouvindo de verdade." % erro)
    if ouvindo:
        return ("● Microfone ouvindo palmas "
                "(sensibilidade %s). Bate duas palmas "
                "que eu acordo. Nada é gravado."
                % estado.get("sensibilidade", "media"))
    return ("Acordar com duas palmas: ligado "
            "(sensibilidade %s), abrindo o microfone..."
            % estado.get("sensibilidade", "media"))
