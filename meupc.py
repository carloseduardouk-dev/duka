# meupc.py — Ultron v7.1.4 (base v7.1.1)
# v7.1.4: "Otimizar PC" de verdade (otimizar_pc.py,
# catalogo fechado pesquisado no GitHub): mede antes/
# depois, mostra ganho real com numeros ou diz
# honestamente que nao havia o que ganhar. Sem sudo
# escondido, sem apagar arquivo do sistema. Roda em
# thread; resumo curto aqui, relatorio na Conversa.
# v7.1.1: organizar pela tela anuncia pasta criada/motivo/
# "desfaz isso" e grava no Diario (comandos.py); desfazer
# usa o mesmo caminho unificado do chat.
# v6.9.4 (print do Carlos): GT 730 (GF108) seguia "sem
# leitura" mesmo apos o diagnostico da v6.8.8. Caminhos
# reais no Mint: (1) fdinfo do DRM (/proc/*/fdinfo:
# drm-engine-* em ns + drm-memory-vram) — uso calculado
# pela diferenca entre duas amostras e VRAM usada por
# processo, funciona no nouveau quando o kernel expoe;
# (2) VRAM total via glxinfo -B (mesa-utils), ja que o
# nouveau nao expoe mem_info_vram_* (isso e amdgpu) e
# gpu_busy_percent nao existe no GF108/nouveau;
# (3) temperatura pelo hwmon do device (ja existia).
# Sem uso exposto pelo driver, a tela mostra temperatura
# e VRAM reais + explicacao curta, e oferece instalar a
# ferramenta que pode destravar (nvtop, depois
# mesa-utils, depois lm-sensors). Nunca inventa numero.
# v6.8.8: GPU (placa de video) diagnosticada de verdade —
# nvidia-smi, nvtop (snapshot JSON) e nouveau/sysfs (uso se
# o driver expor, temperatura pelo hwmon do device). Sem
# leitura, a tela explica o porque numa linha curta e
# oferece instalar a ferramenta certa pelo instalador que
# ja existe (senha so na janela do sistema). Grade de
# atalhos de baixo (Area de trabalho..Bloquear) removida
# da tela a pedido do Carlos; as funcoes ficam no codigo.
# v6.8.7: monitor completo (sensores_pc.py, ideias dos
# monitores do GitHub reimplementadas): mini grafico andando
# (sparkline) em cada barra com os ultimos minutos,
# temperaturas de CPU/GPU/disco com alerta uma vez so na
# Conversa + Diario (sem leitura = "sem leitura", nunca
# inventa), quem ta pesando (top processos CPU/memoria) e
# velocidade de rede ao vivo — tudo no ritmo leve do
# autoajuste, tela compacta sem rolagem.
# v6.8.6: barras de CPU, Memoria, GPU e Disco no topo
# (print do Carlos: so via a CPU). GPU NVIDIA via
# nvidia-smi; sem ele, /sys (gpu_busy_percent) ou
# "sem leitura de uso" honesto, nunca numero inventado.
# Tela "Meu PC" de verdade: CPU, memoria, disco e tempo ligado lidos
# do sistema, nunca valores fixos.
# v6.7.14: inventario completo dos componentes (hardware.py:
# CPU/RAM/GPU/disco/rede/webcam/microfone/caixas/bateria/SO,
# honesto no que nao conseguiu ler) + perfil do governador e
# caminho nuvem/local com a conexao medida. Sem rolagem,
# botoes de 28 px.
# - psutil, se estiver instalado (cpu_percent, virtual_memory);
# - senao, /proc/stat (duas leituras com 0,2 s de intervalo) e
#   /proc/meminfo (MemTotal / MemAvailable).
# Nunca guarda documento (CPF/RG) em memoria.
import glob
import json
import re
import os
import shutil
import subprocess
import threading
import time

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
                             QLabel, QPushButton, QProgressBar, QFrame)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QPainter, QPen, QColor

try:
    import sensores_pc
except Exception:  # noqa: BLE001 - tela abre sem o monitor novo
    sensores_pc = None

try:
    from comandos import (organizar_area_trabalho,
                          organizar_area_trabalho_detalhado,
                          desfazer_organizacao_manual)
except Exception:  # noqa: BLE001 - roda sozinha sem o resto do Ultron
    organizar_area_trabalho = None
    organizar_area_trabalho_detalhado = None
    desfazer_organizacao_manual = None

try:
    import psutil
    _TEM_PSUTIL = True
except ImportError:
    psutil = None
    _TEM_PSUTIL = False

_ARQUIVO_UNDO = os.environ.get("ULTRON_ORGANIZACAO_UNDO") or \
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "organizacao_undo.json")
_GB = 2 ** 30


def _area_trabalho():
    forcada = os.environ.get("ULTRON_AREA_TRABALHO")
    if forcada:
        return os.path.realpath(os.path.expanduser(forcada))
    home = os.environ.get("ULTRON_HOME") \
        or os.path.expanduser("~")
    for nome in ("Área de Trabalho", "Desktop",
                 "Area de Trabalho"):
        candidata = os.path.join(home, nome)
        if os.path.isdir(candidata):
            return candidata
    return os.path.join(home, "Área de Trabalho")


def _contar_arquivos_soltos():
    base = _area_trabalho()
    if not os.path.isdir(base):
        return 0
    try:
        return sum(1 for nome in os.listdir(base)
                   if not nome.startswith(".")
                   and os.path.isfile(os.path.join(base, nome)))
    except Exception:  # noqa: BLE001
        return 0


def _tempo_ligado():
    # Tempo ligado real, de /proc/uptime.
    try:
        with open("/proc/uptime", encoding="utf-8") as f:
            segundos = int(float(f.read().split()[0]))
        horas, resto = divmod(segundos, 3600)
        minutos = resto // 60
        if horas >= 24:
            dias, horas = divmod(horas, 24)
            return f"{dias}d {horas}h {minutos}min"
        return f"{horas}h {minutos}min"
    except Exception:  # noqa: BLE001
        return "tempo desconhecido"


def _ler_cpu_proc():
    # Uso de CPU lido de /proc/stat: duas leituras com 0,2 s de intervalo.
    def _tempos():
        with open("/proc/stat", encoding="utf-8") as f:
            partes = f.readline().split()
        valores = [int(x) for x in partes[1:]]
        total = sum(valores)
        ocioso = valores[3] + (valores[4] if len(valores) > 4 else 0)
        return total, ocioso

    total1, ocioso1 = _tempos()
    time.sleep(0.2)
    total2, ocioso2 = _tempos()
    delta_total = total2 - total1
    delta_ocioso = ocioso2 - ocioso1
    if delta_total <= 0:
        return 0.0
    uso = 100.0 * (1.0 - delta_ocioso / delta_total)
    return max(0.0, min(100.0, uso))


def _ler_mem_proc():
    # Memoria lida de /proc/meminfo. Devolve (uso %, usado GB, total GB).
    total_kb = None
    disponivel_kb = None
    with open("/proc/meminfo", encoding="utf-8") as f:
        for linha in f:
            if linha.startswith("MemTotal:"):
                total_kb = int(linha.split()[1])
            elif linha.startswith("MemAvailable:"):
                disponivel_kb = int(linha.split()[1])
            if total_kb is not None and disponivel_kb is not None:
                break
    if not total_kb:
        return 0.0, 0.0, 0.0
    usado_kb = total_kb - (disponivel_kb or 0)
    uso = 100.0 * usado_kb / total_kb
    return uso, usado_kb / (1024.0 * 1024.0), total_kb / (1024.0 * 1024.0)


def ler_stats_sistema():
    # Devolve (cpu %, memoria %, memoria usada GB, memoria total GB).
    # psutil primeiro; sem ele, /proc. Nunca valor fixo.
    if _TEM_PSUTIL:
        try:
            cpu = float(psutil.cpu_percent(interval=0.2))
            mem = psutil.virtual_memory()
            return (cpu, float(mem.percent),
                    mem.used / _GB, mem.total / _GB)
        except Exception:  # noqa: BLE001 - cai para /proc
            pass
    try:
        cpu = _ler_cpu_proc()
    except Exception:  # noqa: BLE001
        cpu = 0.0
    try:
        mem_pct, mem_usada, mem_total = _ler_mem_proc()
    except Exception:  # noqa: BLE001
        mem_pct, mem_usada, mem_total = 0.0, 0.0, 0.0
    return cpu, mem_pct, mem_usada, mem_total


def _numero_gpu(valor):
    """Numero de saida de ferramenta ('37%', '55C', 37) ou
    None. Fora do plausivel nao vira leitura."""
    if valor is None:
        return None
    if isinstance(valor, (int, float)):
        return float(valor)
    m = re.search(r"-?\d+(?:[.,]\d+)?", str(valor))
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", "."))
    except Exception:
        return None


def _rodar_gpu(argv, timeout=3):
    try:
        r = subprocess.run(argv, capture_output=True,
                           text=True, timeout=timeout)
        return r.returncode, r.stdout or "", r.stderr or ""
    except Exception as exc:  # noqa: BLE001
        return None, "", str(exc)


def _ler_gpu_nvidia(which=None, runner=None):
    """Uso da GPU NVIDIA via nvidia-smi. (dict|None, motivo):
    motivo curto quando a ferramenta falta ou nao responde
    (driver proprietario nao carregado, por exemplo)."""
    which = which or shutil.which
    runner = runner or _rodar_gpu
    exe = which("nvidia-smi")
    if not exe:
        return None, "sem nvidia-smi neste PC"
    codigo, saida, _erro = runner(
        [exe, "--query-gpu=utilization.gpu,temperature.gpu,"
              "memory.used,memory.total",
         "--format=csv,noheader,nounits"])
    if codigo != 0 or not (saida or "").strip():
        return None, ("nvidia-smi nao respondeu (driver "
                      "proprietario nao carregado?)")
    try:
        linha = saida.strip().splitlines()[0]
        partes = [x.strip() for x in linha.split(",")]
        uso = _numero_gpu(partes[0])
        if uso is None:
            return None, "nvidia-smi respondeu sem numero de uso"
        dados = {"uso": max(0.0, min(100.0, uso)),
                 "temp": None, "mem_usada": None,
                 "mem_total": None, "fonte": "nvidia-smi",
                 "driver": "nvidia", "motivo": "",
                 "pacote_sugerido": ""}
        temp = _numero_gpu(partes[1]) if len(partes) > 1 else None
        if temp is not None and 0 < temp <= 130:
            dados["temp"] = int(round(temp))
        if len(partes) > 3:
            usada = _numero_gpu(partes[2])
            total = _numero_gpu(partes[3])
            if usada is not None and total:
                dados["mem_usada"] = int(round(usada))
                dados["mem_total"] = int(round(total))
        return dados, ""
    except Exception:  # noqa: BLE001
        return None, "nao consegui ler a resposta do nvidia-smi"


def _ler_gpu_nvtop(which=None, runner=None):
    """Reserva: nvtop --snapshot (JSON) quando a versao dele
    suporta. Versao antiga sem snapshot = sem leitura aqui,
    nunca numero inventado."""
    which = which or shutil.which
    runner = runner or _rodar_gpu
    exe = which("nvtop")
    if not exe:
        return None, "sem nvtop neste PC"
    codigo, saida, _erro = runner([exe, "--snapshot"])
    if codigo != 0 or not (saida or "").strip():
        return None, "nvtop nao respondeu em modo snapshot"
    try:
        bruto = json.loads(saida)
        itens = bruto if isinstance(bruto, list) else [bruto]
        for item in itens:
            if not isinstance(item, dict):
                continue
            uso = _numero_gpu(item.get("gpu_util"))
            if uso is None:
                uso = _numero_gpu(item.get("gpu_utilization"))
            temp = _numero_gpu(item.get("temp"))
            if temp is None:
                temp = _numero_gpu(item.get("temperature"))
            if uso is None and temp is None:
                continue
            dados = {"uso": (None if uso is None else
                             max(0.0, min(100.0, uso))),
                     "temp": (int(round(temp))
                              if temp is not None
                              and 0 < temp <= 130 else None),
                     "mem_usada": None, "mem_total": None,
                     "fonte": "nvtop", "driver": "",
                     "motivo": "", "pacote_sugerido": ""}
            usada = _numero_gpu(item.get("mem_used"))
            total = _numero_gpu(item.get("mem_total"))
            if usada is not None and total:
                # Snapshot do nvtop: memoria em bytes.
                dados["mem_usada"] = int(round(usada / 1048576))
                dados["mem_total"] = int(round(total / 1048576))
            return dados, ""
    except Exception:  # noqa: BLE001
        pass
    return None, "nvtop respondeu sem leitura de GPU"


def _texto_sys(caminho):
    try:
        with open(caminho, encoding="utf-8",
                  errors="ignore") as f:
            return f.read(4096).strip()
    except Exception:  # noqa: BLE001
        return ""


def _temp_hwmon_device(base_device):
    """Temperatura do hwmon dentro do device DRM (nouveau)."""
    candidatos = []
    for pasta in sorted(glob.glob(os.path.join(
            base_device, "hwmon", "hwmon*"))):
        for caminho in sorted(glob.glob(os.path.join(
                pasta, "temp*_input"))):
            bruto = _texto_sys(caminho)
            try:
                temp = int(bruto) / 1000.0
            except Exception:  # noqa: BLE001
                continue
            if temp <= 0 or temp > 130:
                continue
            rotulo = _texto_sys(caminho.replace(
                "_input", "_label")).lower()
            candidatos.append((rotulo, int(round(temp))))
    if not candidatos:
        return None
    for preferido in ("gpu", "edge", "junction"):
        for rotulo, temp in candidatos:
            if preferido in rotulo:
                return temp
    return max(temp for _rotulo, temp in candidatos)


def _placas_sys(raiz_sys="/sys"):
    """Placas DRM do sysfs: vendor, driver, uso (se o driver
    expuser gpu_busy_percent), temperatura (hwmon do device)
    e VRAM (mem_info_vram_*). Nouveau normalmente NAO expoe
    uso — ai uso fica None, honesto."""
    placas = []
    padrao = os.path.join(raiz_sys, "class", "drm", "card*")
    for card in sorted(glob.glob(padrao)):
        if not re.fullmatch(r"card\d+", os.path.basename(card)):
            continue
        base = os.path.join(card, "device")
        vendor = _texto_sys(os.path.join(base, "vendor")).lower()
        driver = ""
        try:
            driver = os.path.basename(os.path.realpath(
                os.path.join(base, "driver"))).lower()
        except Exception:  # noqa: BLE001
            driver = ""
        uso = _numero_gpu(_texto_sys(os.path.join(
            base, "gpu_busy_percent")))
        if uso is not None and not (0 <= uso <= 100):
            uso = None
        temp = _temp_hwmon_device(base)
        usada = _numero_gpu(_texto_sys(os.path.join(
            base, "mem_info_vram_used")))
        total = _numero_gpu(_texto_sys(os.path.join(
            base, "mem_info_vram_total")))
        placas.append({
            "card": os.path.basename(card), "vendor": vendor,
            "driver": driver,
            "uso": (None if uso is None
                    else max(0.0, min(100.0, uso))),
            "temp": temp,
            "mem_usada": (int(round(usada / 1048576))
                          if usada is not None and total
                          else None),
            "mem_total": (int(round(total / 1048576))
                          if total else None)})
    # Placa dedicada NVIDIA primeiro, depois quem tiver leitura.
    placas.sort(key=lambda p: (
        0 if p["vendor"] == "0x10de" else 1,
        0 if p["uso"] is not None else 1,
        0 if p["temp"] is not None else 1))
    return placas


def _ler_gpu_sys(raiz_sys="/sys"):
    """Reserva sysfs (AMD/Intel e nouveau quando expoe)."""
    for placa in _placas_sys(raiz_sys):
        if placa["uso"] is None and placa["temp"] is None:
            continue
        fonte = placa["driver"] or "/sys"
        return {"uso": placa["uso"], "temp": placa["temp"],
                "mem_usada": placa["mem_usada"],
                "mem_total": placa["mem_total"],
                "fonte": fonte, "driver": placa["driver"],
                "vendor": placa["vendor"], "motivo": "",
                "pacote_sugerido": ""}
    return None


# Amostra anterior do fdinfo (uso = diferenca entre duas
# leituras). Guardada no modulo: a tela atualiza a cada
# poucos segundos, a segunda leitura ja traz o uso.
_FDINFO_ANTERIOR = {"quando": None, "motores": {}}


def _ler_gpu_fdinfo(raiz_proc="/proc", agora=None,
                    estado=None):
    """Uso/VRAM pelo fdinfo do DRM (v6.9.4).

    Cada processo com a GPU aberta expoe em
    /proc/<pid>/fdinfo/<fd>: drm-driver, drm-engine-*
    (tempo de motor em ns) e drm-memory-vram /
    drm-total-memory-vram (KiB). Somando os processos e
    comparando com a amostra anterior sai o uso real —
    e o caminho que funciona no nouveau (GT 730/GF108)
    quando o kernel expoe, sem nvidia-smi. Primeira
    amostra: uso None (ainda sem diferenca), VRAM usada
    ja vem. Sem fdinfo: None, honesto."""
    estado = _FDINFO_ANTERIOR if estado is None else estado
    agora = time.monotonic() if agora is None else agora
    motores = {}
    vram_usada_kib = 0
    achou = False
    driver = ""
    try:
        pids = [p for p in os.listdir(raiz_proc)
                if p.isdigit()]
    except Exception:
        return None
    for pid in pids:
        pasta = os.path.join(raiz_proc, pid, "fdinfo")
        try:
            fds = os.listdir(pasta)
        except Exception:
            continue
        for fd in fds:
            try:
                with open(os.path.join(pasta, fd),
                          encoding="utf-8",
                          errors="ignore") as f:
                    linhas = f.read(8192).splitlines()
            except Exception:
                continue
            campos = {}
            for linha in linhas:
                if ":" in linha:
                    chave, valor = linha.split(":", 1)
                    campos[chave.strip()] = valor.strip()
            if "drm-driver" not in campos:
                continue
            achou = True
            driver = driver or campos.get("drm-driver", "")
            for chave, valor in campos.items():
                if chave.startswith("drm-engine-") and \
                        not chave.startswith(
                            "drm-engine-capacity"):
                    numero = _numero_gpu(valor)
                    if numero is not None:
                        motores[chave] = motores.get(
                            chave, 0.0) + numero
                elif chave in ("drm-memory-vram",
                               "drm-total-memory-vram"):
                    numero = _numero_gpu(valor)
                    if numero is not None:
                        vram_usada_kib += numero
    if not achou:
        return None
    uso = None
    antes_quando = estado.get("quando")
    antes_motores = estado.get("motores") or {}
    if antes_quando is not None and motores:
        delta_s = agora - antes_quando
        if delta_s > 0.2:
            razoes = []
            for chave, total_ns in motores.items():
                if chave in antes_motores:
                    delta_ns = total_ns - antes_motores[chave]
                    if delta_ns >= 0:
                        razoes.append(
                            delta_ns / (delta_s * 1e9) * 100.0)
            if razoes:
                uso = max(0.0, min(100.0, max(razoes)))
    estado["quando"] = agora
    estado["motores"] = dict(motores)
    return {"uso": uso, "temp": None,
            "mem_usada": (int(round(vram_usada_kib / 1024))
                          if vram_usada_kib else None),
            "mem_total": None, "fonte": "fdinfo do DRM",
            "driver": driver, "motivo": "",
            "pacote_sugerido": ""}


# VRAM total nao muda: le uma vez por caminho do glxinfo
# (se instalar o mesa-utils depois, o caminho muda e le
# de novo). Falha tambem fica guardada pra nao rodar o
# glxinfo a cada atualizacao da tela.
_GLXINFO_CACHE = {"exe": "__nunca__", "total_mb": None}


def _ler_vram_glxinfo(which=None, runner=None):
    """VRAM total via glxinfo -B (mesa-utils): o nouveau
    nao expoe mem_info_vram_total, mas o Mesa sabe o
    tamanho da placa ("Video memory: 2048MB"). MB ou
    None, nunca inventado."""
    which = which or shutil.which
    runner = runner or _rodar_gpu
    exe = which("glxinfo")
    if _GLXINFO_CACHE["exe"] == exe:
        return _GLXINFO_CACHE["total_mb"]
    total = None
    if exe:
        codigo, saida, _erro = runner([exe, "-B"], timeout=4)
        if codigo == 0 and saida:
            m = re.search(r"Video memory:\s*(\d+)\s*MB",
                          saida, re.IGNORECASE)
            if m:
                valor = int(m.group(1))
                if 64 <= valor <= 131072:
                    total = valor
    _GLXINFO_CACHE["exe"] = exe
    _GLXINFO_CACHE["total_mb"] = total
    return total


def diagnosticar_gpu(raiz_sys="/sys", which=None, runner=None,
                     raiz_proc="/proc"):
    """Diagnostico completo da placa de video. Sempre devolve
    dict: uso/temp podem ser None (sem leitura de verdade),
    com motivo curto e pacote_sugerido quando uma ferramenta
    do catalogo pode destravar a leitura. Nunca inventa."""
    which = which or shutil.which
    dados, motivo_nvidia = _ler_gpu_nvidia(which, runner)
    dados_nvtop, _motivo_nvtop = _ler_gpu_nvtop(which, runner)
    dados_sys = _ler_gpu_sys(raiz_sys)
    dados_fdinfo = _ler_gpu_fdinfo(raiz_proc)
    # Mescla TODOS os caminhos (v6.9.4): uso de quem tiver,
    # temperatura de quem tiver, VRAM usada/total de quem
    # tiver. GT 730 no nouveau: uso pode vir do fdinfo,
    # temperatura do hwmon, VRAM total do glxinfo.
    candidatos = [d for d in (dados, dados_nvtop,
                              dados_fdinfo, dados_sys) if d]
    placas = _placas_sys(raiz_sys)
    placa = placas[0] if placas else {}
    uso = temp = mem_usada = mem_total = None
    fonte = driver = vendor = ""
    for cand in candidatos:
        if uso is None and cand.get("uso") is not None:
            uso = cand["uso"]
            fonte = cand.get("fonte") or fonte
        if temp is None and cand.get("temp") is not None:
            temp = cand["temp"]
            fonte = fonte or cand.get("fonte") or ""
        if mem_usada is None and \
                cand.get("mem_usada") is not None:
            mem_usada = cand["mem_usada"]
        if mem_total is None and \
                cand.get("mem_total") is not None:
            mem_total = cand["mem_total"]
        driver = driver or cand.get("driver") or ""
        vendor = vendor or cand.get("vendor") or ""
    driver = driver or placa.get("driver") or ""
    vendor = vendor or placa.get("vendor") or ""
    if mem_total is None:
        mem_total = _ler_vram_glxinfo(which, runner)
    if uso is not None:
        return {"uso": uso, "temp": temp,
                "mem_usada": mem_usada,
                "mem_total": mem_total, "fonte": fonte,
                "driver": driver, "vendor": vendor,
                "motivo": "", "pacote_sugerido": ""}
    pacote = ""
    if vendor == "0x10de" and driver == "nouveau":
        # GF108/nouveau nao expoe gpu_busy_percent nem
        # mem_info_vram_*: uso so via fdinfo/nvtop quando o
        # kernel expoe. Temperatura/VRAM acima sao reais.
        motivo = ("uso nao exposto pelo driver nouveau "
                  "nesta placa; mostro temperatura e VRAM "
                  "reais, sem inventar numero")
        if not which("nvtop"):
            pacote = "nvtop"
        elif mem_total is None and not which("glxinfo"):
            pacote = "mesa-utils"
        elif temp is None and not which("sensors"):
            pacote = "lm-sensors"
    elif vendor == "0x10de" and driver == "nvidia":
        motivo = ("sem leitura de uso: driver NVIDIA "
                  "carregado, mas %s" % motivo_nvidia)
        if not which("nvtop"):
            pacote = "nvtop"
    elif vendor == "0x10de":
        motivo = "sem leitura de uso da NVIDIA: %s" % \
            motivo_nvidia
        if not which("nvtop"):
            pacote = "nvtop"
    elif placas:
        motivo = ("uso nao exposto pelo driver %s aqui; "
                  "mostro o que o sensor entrega, sem "
                  "inventar numero"
                  % (driver or "desta placa"))
        if not which("nvtop"):
            pacote = "nvtop"
        elif temp is None and not which("sensors"):
            pacote = "lm-sensors"
    else:
        motivo = "sem leitura: nao achei placa de video no sistema"
    return {"uso": None, "temp": temp,
            "mem_usada": mem_usada, "mem_total": mem_total,
            "fonte": fonte, "driver": driver,
            "vendor": vendor, "motivo": motivo,
            "pacote_sugerido": pacote}

def ler_gpu(raiz_sys="/sys", which=None, runner=None):
    """Compatibilidade: dict com leitura ou None. Quem quer
    o porque usa diagnosticar_gpu()."""
    dados = diagnosticar_gpu(raiz_sys, which, runner)
    if dados.get("uso") is None and dados.get("temp") is None:
        return None
    return dados


def ler_disco(caminho="/"):
    """(uso %, usado GB, total GB, livre GB) do disco."""
    try:
        total, usado, livre = shutil.disk_usage(caminho)
        uso = 100.0 * usado / total if total else 0.0
        return uso, usado / _GB, total / _GB, livre / _GB
    except Exception:
        return 0.0, 0.0, 0.0, 0.0


def desfazer_organizacao():
    # Mesmo caminho do "desfaz isso" do chat (v7.1.1), sem
    # duplicar logica: registro manual, pasta vazia sai.
    # Devolve (quantidade_movida, erro_ou_None).
    if desfazer_organizacao_manual is not None:
        quantidade, erro, _removidas = \
            desfazer_organizacao_manual()
        return quantidade, erro
    return 0, "Nenhuma organização para desfazer."


def _abrir(comando):
    # Roda um app em segundo plano, sem travar a tela.
    try:
        subprocess.Popen(comando, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL,
                         start_new_session=True)
        return True
    except Exception:  # noqa: BLE001
        return False


class Sparkline(QWidget):
    """Mini grafico andando (ultimos minutos, 0-100%), leve:
    QPainter com int() em tudo + try/except, sem float nas
    coordenadas. None na serie = buraco (sem leitura), a linha
    quebra ali em vez de inventar ponto."""

    def __init__(self, cor="#22c55e", parent=None):
        super().__init__(parent)
        self._cor = cor
        self._valores = []
        self.setFixedSize(104, 20)

    def set_valores(self, valores):
        try:
            self._valores = list(valores or [])
        except Exception:
            self._valores = []
        self.update()

    def valores(self):
        return list(self._valores)

    def paintEvent(self, event):
        try:
            pintor = QPainter(self)
            largura = int(self.width())
            altura = int(self.height())
            pintor.fillRect(0, 0, largura, altura,
                            QColor("#101114"))
            valores = self._valores
            if len(valores) < 2 or largura < 4 or altura < 4:
                pintor.setPen(QPen(QColor("#3f3f46"), 1))
                pintor.drawLine(0, int(altura - 2),
                                int(largura - 1),
                                int(altura - 2))
                pintor.end()
                return
            caneta = QPen(QColor(self._cor), 2)
            pintor.setPen(caneta)
            passo_x = float(largura - 3) / float(len(valores) - 1)
            anterior = None
            ultimo = None
            for idx, valor in enumerate(valores):
                if valor is None:
                    anterior = None
                    continue
                x = int(1 + idx * passo_x)
                y = int((altura - 3)
                        - (max(0.0, min(100.0, float(valor)))
                           / 100.0) * float(altura - 5))
                if anterior is not None:
                    pintor.drawLine(int(anterior[0]),
                                    int(anterior[1]),
                                    int(x), int(y))
                anterior = (x, y)
                ultimo = (x, y)
            if ultimo is not None:
                pintor.setBrush(QColor(self._cor))
                pintor.drawEllipse(int(ultimo[0] - 2),
                                   int(ultimo[1] - 2), 4, 4)
            pintor.end()
        except Exception:  # noqa: BLE001 - desenho nunca derruba
            pass


class TelaMeuPC(QWidget):
    # Resultado da otimizacao em thread (v7.1.4).
    otimizacao_pronta = pyqtSignal(object)

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        # Monitor v6.8.7: historico, vigilante de temperatura
        # e fotos anteriores (processos/rede sao delta).
        self._historicos = {}
        self._sparklines = {}
        self._vigilante_temp = (sensores_pc.VigilanteTemperatura()
                                if sensores_pc else None)
        self._foto_processos = None
        self._foto_rede = None
        self.ultimas_temperaturas = {}
        self.ultimos_processos = []
        self.ultima_rede = None
        self._otimizando = False
        self.otimizacao_pronta.connect(
            self._ao_otimizacao_pronta)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(6)

        linha_titulo = QHBoxLayout()
        linha_titulo.setSpacing(10)
        titulo = QLabel("Meu PC")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        linha_titulo.addWidget(titulo)
        self.lbl_sub = QLabel("Lendo informações do PC...")
        self.lbl_sub.setStyleSheet(f"color: #71717a; font-size: {self.tamanho_atual - 3}px;")
        linha_titulo.addWidget(self.lbl_sub)
        linha_titulo.addStretch()
        layout.addLayout(linha_titulo)

        # --- Medidores + sparkline (v6.8.6/v6.8.7) ---
        card = QFrame()
        card.setStyleSheet("background-color: #18191d; border-radius: 10px; border: 1px solid #27272a;")
        layout_card = QVBoxLayout(card)
        layout_card.setContentsMargins(12, 8, 12, 8)
        layout_card.setSpacing(4)
        self._barras = {}
        self._lbl_medidores = {}
        for chave, rotulo, cor in (
                ("cpu", "CPU", "#22c55e"),
                ("mem", "Memória", "#38bdf8"),
                ("gpu", "GPU", "#f472b6"),
                ("disco", "Disco", "#facc15")):
            linha = QHBoxLayout()
            linha.setSpacing(8)
            lbl_nome = QLabel(rotulo)
            lbl_nome.setFixedWidth(58)
            lbl_nome.setStyleSheet(
                f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
            barra = QProgressBar()
            barra.setRange(0, 100)
            barra.setValue(0)
            barra.setFixedHeight(8)
            barra.setTextVisible(False)
            barra.setStyleSheet(
                "QProgressBar { background-color: #27272a; border-radius: 4px; border: none; }"
                "QProgressBar::chunk { background-color: %s; border-radius: 4px; }" % cor)
            lbl_valor = QLabel("—")
            lbl_valor.setFixedWidth(178)
            lbl_valor.setStyleSheet(
                f"color: #d4d4d8; font-size: {self.tamanho_atual - 3}px;")
            spark = Sparkline(cor)
            linha.addWidget(lbl_nome)
            linha.addWidget(barra, 1)
            linha.addWidget(spark)
            linha.addWidget(lbl_valor)
            layout_card.addLayout(linha)
            self._barras[chave] = barra
            self._lbl_medidores[chave] = lbl_valor
            self._sparklines[chave] = spark
            if sensores_pc is not None:
                self._historicos[chave] = sensores_pc.Historico(60)
        # Compatibilidade com nomes antigos.
        self.barra_cpu = self._barras["cpu"]
        self.barra_mem = self._barras["mem"]
        self.lbl_cpu = self._lbl_medidores["cpu"]
        self.lbl_mem = self._lbl_medidores["mem"]
        self.lbl_gpu = self._lbl_medidores["gpu"]
        self.lbl_disco = self._lbl_medidores["disco"]
        layout.addWidget(card)
        # v6.8.8: porque a GPU esta sem leitura + oferta de
        # instalar a ferramenta certa (so aparece se precisar).
        linha_gpu = QHBoxLayout()
        linha_gpu.setSpacing(8)
        self.lbl_gpu_motivo = QLabel("")
        self.lbl_gpu_motivo.setWordWrap(True)
        self.lbl_gpu_motivo.setStyleSheet(
            "color: #fbbf24; font-size: %dpx;"
            % (self.tamanho_atual - 3))
        self.lbl_gpu_motivo.setVisible(False)
        linha_gpu.addWidget(self.lbl_gpu_motivo, 1)
        self.btn_instalar_gpu = QPushButton("")
        self.btn_instalar_gpu.setCursor(Qt.PointingHandCursor)
        self.btn_instalar_gpu.setFixedHeight(28)
        self.btn_instalar_gpu.setVisible(False)
        self._pacote_gpu = ""
        self.btn_instalar_gpu.clicked.connect(
            self._instalar_ferramenta_gpu)
        linha_gpu.addWidget(self.btn_instalar_gpu)
        layout.addLayout(linha_gpu)

        # --- Temperaturas + quem ta pesando (v6.8.7) ---
        card_saude = QFrame()
        card_saude.setStyleSheet(
            "background-color: #18191d; border-radius: 10px; "
            "border: 1px solid #27272a;")
        layout_saude = QHBoxLayout(card_saude)
        layout_saude.setContentsMargins(12, 7, 12, 7)
        layout_saude.setSpacing(14)
        col_temp = QVBoxLayout()
        col_temp.setSpacing(2)
        titulo_temp = QLabel("Temperaturas e saúde")
        titulo_temp.setStyleSheet(
            f"font-size: {self.tamanho_atual - 1}px; "
            "font-weight: bold;")
        col_temp.addWidget(titulo_temp)
        self._lbl_temperaturas = {}
        for chave, rotulo in (("cpu", "CPU"), ("gpu", "GPU"),
                              ("disco", "Disco")):
            lbl = QLabel("%s: sem leitura" % rotulo)
            lbl.setStyleSheet(
                "color: #d4d4d8; font-size: %dpx;"
                % (self.tamanho_atual - 3))
            col_temp.addWidget(lbl)
            self._lbl_temperaturas[chave] = lbl
        self.lbl_saude = QLabel("Saúde: lendo os sensores...")
        self.lbl_saude.setWordWrap(True)
        self.lbl_saude.setStyleSheet(
            "color: #a3e635; font-size: %dpx;"
            % (self.tamanho_atual - 3))
        col_temp.addWidget(self.lbl_saude)
        layout_saude.addLayout(col_temp, 1)
        col_peso = QVBoxLayout()
        col_peso.setSpacing(2)
        linha_peso = QHBoxLayout()
        titulo_peso = QLabel("Quem tá pesando")
        titulo_peso.setStyleSheet(
            f"font-size: {self.tamanho_atual - 1}px; "
            "font-weight: bold;")
        linha_peso.addWidget(titulo_peso)
        linha_peso.addStretch()
        self.lbl_rede = QLabel("Rede: —")
        self.lbl_rede.setStyleSheet(
            "color: #38bdf8; font-size: %dpx;"
            % (self.tamanho_atual - 3))
        linha_peso.addWidget(self.lbl_rede)
        col_peso.addLayout(linha_peso)
        self._lbl_processos = []
        for _i in range(4):
            lbl = QLabel("—")
            lbl.setStyleSheet(
                "color: #d4d4d8; font-size: %dpx;"
                % (self.tamanho_atual - 3))
            col_peso.addWidget(lbl)
            self._lbl_processos.append(lbl)
        layout_saude.addLayout(col_peso, 1)
        layout.addWidget(card_saude)

        # --- Componentes do PC (v6.7.14, hardware.py) ---
        card_inv = QFrame()
        card_inv.setStyleSheet(
            "background-color: #18191d; border-radius: 10px; "
            "border: 1px solid #27272a;")
        layout_inv = QVBoxLayout(card_inv)
        layout_inv.setContentsMargins(12, 8, 12, 8)
        layout_inv.setSpacing(4)
        linha_inv = QHBoxLayout()
        titulo_inv = QLabel("Componentes deste PC")
        titulo_inv.setStyleSheet(
            f"font-size: {self.tamanho_atual - 1}px; "
            "font-weight: bold;")
        linha_inv.addWidget(titulo_inv)
        linha_inv.addStretch()
        btn_reler = QPushButton("Relêr componentes")
        btn_reler.setCursor(Qt.PointingHandCursor)
        btn_reler.setFixedHeight(28)
        btn_reler.clicked.connect(
            lambda: self.atualizar_inventario(forcar=True))
        linha_inv.addWidget(btn_reler)
        layout_inv.addLayout(linha_inv)
        self.lbl_perfil = QLabel("Perfil: lendo o PC...")
        self.lbl_perfil.setWordWrap(True)
        self.lbl_perfil.setStyleSheet(
            "color: #a3e635; font-size: %dpx;"
            % (self.tamanho_atual - 3))
        layout_inv.addWidget(self.lbl_perfil)
        grade_inv = QGridLayout()
        grade_inv.setSpacing(3)
        self._lbl_componentes = {}
        rotulos_inv = ["Sistema", "CPU", "Memória RAM", "GPU",
                       "Disco", "Rede", "Webcam", "Microfone",
                       "Caixas de som", "Bateria"]
        for idx, rotulo in enumerate(rotulos_inv):
            lbl = QLabel("%s: —" % rotulo)
            lbl.setWordWrap(True)
            lbl.setStyleSheet(
                "color: #d4d4d8; font-size: %dpx;"
                % (self.tamanho_atual - 3))
            grade_inv.addWidget(lbl, idx // 2, idx % 2)
            self._lbl_componentes[rotulo] = lbl
        layout_inv.addLayout(grade_inv)
        layout.addWidget(card_inv)

        # --- Acoes principais ---
        linha_acoes = QHBoxLayout()
        btn_verificar = QPushButton("Verificar meu PC")
        btn_verificar.setCursor(Qt.PointingHandCursor)
        btn_verificar.setFixedHeight(28)
        btn_verificar.clicked.connect(self.verificar_pc)
        linha_acoes.addWidget(btn_verificar)
        btn_otimizar = QPushButton("Otimizar PC")
        btn_otimizar.setCursor(Qt.PointingHandCursor)
        btn_otimizar.setFixedHeight(28)
        btn_otimizar.clicked.connect(self.otimizar_pc)
        linha_acoes.addWidget(btn_otimizar)
        btn_desfazer = QPushButton("Desfazer organização")
        btn_desfazer.setCursor(Qt.PointingHandCursor)
        btn_desfazer.setFixedHeight(28)
        btn_desfazer.clicked.connect(self.desfazer_organizacao)
        linha_acoes.addWidget(btn_desfazer)
        # v7.12.7 (pedido do Senhor com print): Otimizar
        # Windows saiu do menu lateral e mora aqui,
        # dentro do Meu PC. O botao abre a secao dele
        # (tela interna 19, funcoes inteiras), com o
        # destaque do menu em Meu PC.
        self.btn_otimizar_windows = QPushButton(
            "Otimizar Windows")
        self.btn_otimizar_windows.setCursor(
            Qt.PointingHandCursor)
        self.btn_otimizar_windows.setFixedHeight(28)
        self.btn_otimizar_windows.clicked.connect(
            self.abrir_otimizar_windows)
        linha_acoes.addWidget(self.btn_otimizar_windows)
        layout.addLayout(linha_acoes)

        self.lbl_resultado = QLabel("")
        self.lbl_resultado.setVisible(False)
        self.lbl_resultado.setWordWrap(True)
        self.lbl_resultado.setStyleSheet(
            "background-color: #18191d; padding: 10px 12px; border-radius: 10px;")
        layout.addWidget(self.lbl_resultado)

        # Gerenciador DESATIVADO na v6.3: o cartão "Resumo do
        # Gerenciador" saiu daqui (o código ficou em
        # oculto/gerenciador.py para voltar depois).

        # v6.8.8: grade de atalhos de baixo (Area de
        # trabalho..Bloquear) removida da tela a pedido do
        # Carlos ("parece inutil"). As funcoes _abrir_* /
        # _organizar / _gravar_tela / _bloquear ficam no
        # codigo, caso ele queira de volta um dia.
        layout.addStretch()

        # Atualiza de verdade; perfil leve espaca mais.
        self.atualizar_stats()
        self.atualizar_inventario()
        self.timer_stats = QTimer(self)
        self.timer_stats.timeout.connect(self.atualizar_stats)
        self.timer_stats.start(self._intervalo_stats_ms())

    def _intervalo_stats_ms(self):
        try:
            import hardware
            perfil = hardware.ler_estado_hardware().get(
                "perfil")
            return 10000 if perfil == "leve" else 5000
        except Exception:
            return 5000

    def showEvent(self, event):
        super().showEvent(event)
        try:
            self.atualizar_inventario()
            self.timer_stats.start(self._intervalo_stats_ms())
        except Exception:
            pass

    def atualizar_inventario(self, forcar=False):
        """Componentes reais + perfil/caminho/conexao medida."""
        try:
            import hardware
            inv = hardware.coletar_inventario(forcar=forcar)
            for rotulo, valor in hardware.linhas_inventario(inv):
                lbl = self._lbl_componentes.get(rotulo)
                if lbl is not None:
                    lbl.setText("%s: %s" % (rotulo, valor))
            perfil = hardware.resumo_perfil_texto()
            self.lbl_perfil.setText(
                perfil or "Perfil: o governador ainda vai "
                          "avaliar este PC (Modo Vivo).")
            return inv
        except Exception:
            self.lbl_perfil.setText(
                "Não consegui ler os componentes agora.")
            return None

    # --- Estatisticas reais ---
    def _alimentar_historico(self, chave, valor):
        historico = self._historicos.get(chave)
        spark = self._sparklines.get(chave)
        if historico is not None:
            historico.adicionar(valor)
            if spark is not None:
                spark.set_valores(historico.valores())

    def _avisar_temperatura(self, sensor, temp, limite):
        """Alerta de calor: Conversa (sem roubar a tela) +
        Diario. Uma vez por episodio — quem garante e o
        VigilanteTemperatura (histerese + cooldown)."""
        texto = sensores_pc.texto_alerta_temperatura(
            sensor, temp, limite)
        pai = self.janela_principal
        try:
            if pai is not None and hasattr(
                    pai, "adicionar_mensagem_ultron"):
                pai.adicionar_mensagem_ultron(texto)
            elif pai is not None and hasattr(
                    pai, "enviar_resposta_sistema"):
                pai.enviar_resposta_sistema(texto)
        except Exception:  # noqa: BLE001
            pass
        try:
            import modo_vivo
            servico = modo_vivo.obter_modo_vivo()
            servico.motor.registrar(
                "temperatura_alta",
                "%s quente: %d°C (limite saudável %d°C)"
                % (sensores_pc.ROTULOS_SENSOR.get(sensor, sensor),
                   int(temp), int(limite)),
                motivo="sensor real passou do limite saudável",
                resultado="avisei o Carlos na Conversa uma vez; "
                          "só aviso de novo se esfriar e "
                          "esquentar outra vez",
                origem="monitor_pc", importante=True)
        except Exception:  # noqa: BLE001 - diario nao derruba tela
            pass
        return texto

    def _atualizar_saude_e_peso(self, gpu):
        """Temperaturas + alerta, top processos e rede ao vivo.
        Leitura barata no mesmo ritmo das barras; qualquer
        falha vira "sem leitura", nunca numero inventado."""
        if sensores_pc is None:
            self.lbl_saude.setText(
                "Saúde: monitor de sensores não carregou.")
            return
        try:
            temp_gpu = gpu.get("temp") if gpu else None
            fonte_gpu = gpu.get("fonte") if gpu else ""
            temps = sensores_pc.ler_temperaturas(
                temp_gpu=temp_gpu, fonte_gpu=fonte_gpu)
        except Exception:  # noqa: BLE001
            temps = {}
        self.ultimas_temperaturas = temps
        quentes = []
        com_leitura = 0
        for chave, rotulo in (("cpu", "CPU"), ("gpu", "GPU"),
                              ("disco", "Disco")):
            leitura = temps.get(chave) or {}
            temp = leitura.get("temp")
            limite = sensores_pc.LIMITES_TEMP[chave]
            texto = "%s: %s" % (
                rotulo, sensores_pc.texto_temperatura(leitura))
            if temp is not None:
                com_leitura += 1
                if temp >= limite:
                    quentes.append(rotulo)
                    texto += "  ⚠ acima de %d°C" % limite
            lbl = self._lbl_temperaturas.get(chave)
            if lbl is not None:
                lbl.setText(texto)
                lbl.setStyleSheet(
                    "color: %s; font-size: %dpx;"
                    % ("#f87171" if (temp is not None
                                     and temp >= limite)
                       else "#d4d4d8", self.tamanho_atual - 3))
        if quentes:
            self.lbl_saude.setText(
                "Saúde: %s quente — avisei na Conversa."
                % ", ".join(quentes))
            self.lbl_saude.setStyleSheet(
                "color: #f87171; font-size: %dpx;"
                % (self.tamanho_atual - 3))
        elif com_leitura:
            self.lbl_saude.setText(
                "Saúde: temperaturas dentro do saudável.")
            self.lbl_saude.setStyleSheet(
                "color: #a3e635; font-size: %dpx;"
                % (self.tamanho_atual - 3))
        else:
            self.lbl_saude.setText(
                "Saúde: sem leitura de temperatura neste PC.")
            self.lbl_saude.setStyleSheet(
                "color: #a1a1aa; font-size: %dpx;"
                % (self.tamanho_atual - 3))
        # Alerta uma vez por episodio (sem spam).
        try:
            if self._vigilante_temp is not None:
                for sensor, temp, limite in \
                        self._vigilante_temp.avaliar(temps):
                    self._avisar_temperatura(sensor, temp, limite)
        except Exception:  # noqa: BLE001
            pass
        # Quem ta pesando + rede (delta entre leituras).
        try:
            top, self._foto_processos, _agora = \
                sensores_pc.ler_processos(
                    anterior=self._foto_processos, limite=4)
        except Exception:  # noqa: BLE001
            top = []
        self.ultimos_processos = top
        for idx, lbl in enumerate(self._lbl_processos):
            if idx < len(top):
                lbl.setText("%d. %s" % (
                    idx + 1, sensores_pc.texto_processo(top[idx])))
            else:
                lbl.setText("—")
        try:
            rede, self._foto_rede = sensores_pc.ler_rede(
                anterior=self._foto_rede)
        except Exception:  # noqa: BLE001
            rede = None
        self.ultima_rede = rede
        self.lbl_rede.setText(sensores_pc.texto_rede(rede))

    def abrir_otimizar_windows(self):
        """Secao Otimizar Windows dentro do Meu PC
        (v7.12.7): abre a tela interna dele sem item
        proprio no menu lateral."""
        janela = getattr(self, "janela_principal", None)
        if janela is not None and hasattr(
                janela, "trocar_tela"):
            janela.trocar_tela(19, "Otimizar Windows")
            return True
        return False

    def atualizar_stats(self):
        cpu, mem_pct, mem_usada, mem_total = ler_stats_sistema()
        self._barras["cpu"].setValue(int(cpu))
        self._barras["mem"].setValue(int(mem_pct))
        self._lbl_medidores["cpu"].setText(f"{cpu:.0f}%")
        self._lbl_medidores["mem"].setText(
            f"{mem_pct:.0f}%  ({mem_usada:.1f} de {mem_total:.1f} GB)")
        gpu = diagnosticar_gpu()
        self.ultimo_diagnostico_gpu = gpu
        if gpu.get("uso") is None:
            self._barras["gpu"].setValue(0)
            # v6.9.4: uso nao exposto pelo driver nao e
            # "nada lido" — temperatura e VRAM reais vao
            # na frente, com o motivo curto embaixo.
            partes_gpu = []
            if gpu.get("temp") is not None:
                partes_gpu.append(f"{gpu['temp']}°C")
            if gpu.get("mem_total"):
                if gpu.get("mem_usada") is not None:
                    partes_gpu.append(
                        f"VRAM {gpu['mem_usada']} de "
                        f"{gpu['mem_total']} MB")
                else:
                    partes_gpu.append(
                        f"VRAM {gpu['mem_total']} MB")
            elif gpu.get("mem_usada") is not None:
                partes_gpu.append(
                    f"VRAM {gpu['mem_usada']} MB em uso")
            texto_gpu = "  ·  ".join(partes_gpu)
            texto_gpu = (texto_gpu + "  ·  uso não exposto"
                         if texto_gpu
                         else "sem leitura de uso")
            self._lbl_medidores["gpu"].setText(texto_gpu)
        else:
            self._barras["gpu"].setValue(int(gpu["uso"]))
            texto_gpu = f"{gpu['uso']:.0f}%"
            if gpu.get("mem_total"):
                texto_gpu += (f"  ({gpu['mem_usada']} de "
                              f"{gpu['mem_total']} MB)")
            if gpu.get("temp") is not None:
                texto_gpu += f"  {gpu['temp']}°C"
            self._lbl_medidores["gpu"].setText(texto_gpu)
        motivo = gpu.get("motivo") or ""
        self.lbl_gpu_motivo.setText(
            ("GPU: " + motivo) if motivo else "")
        self.lbl_gpu_motivo.setVisible(bool(motivo))
        self._pacote_gpu = gpu.get("pacote_sugerido") or ""
        if self._pacote_gpu:
            self.btn_instalar_gpu.setText(
                "Instalar %s" % self._pacote_gpu)
        self.btn_instalar_gpu.setVisible(bool(self._pacote_gpu))
        disco_pct, disco_usado, disco_total, disco_livre = ler_disco()
        self._barras["disco"].setValue(int(disco_pct))
        self._lbl_medidores["disco"].setText(
            f"{disco_pct:.0f}%  ({disco_usado:.0f} de "
            f"{disco_total:.0f} GB, {disco_livre:.0f} livres)")
        self.lbl_sub.setText(
            f"Linux — {disco_livre:.0f} GB livres • "
            f"Ligado há {_tempo_ligado()}")
        # v6.8.7: historico dos graficos + saude/peso/rede.
        self._alimentar_historico("cpu", cpu)
        self._alimentar_historico("mem", mem_pct)
        self._alimentar_historico("gpu", gpu.get("uso"))
        self._alimentar_historico("disco", disco_pct)
        try:
            self._atualizar_saude_e_peso(gpu)
        except Exception:  # noqa: BLE001 - monitor nao derruba
            pass
        return cpu, mem_pct

    def _instalar_ferramenta_gpu(self):
        """Botao da tela: pede pelo fluxo que ja existe
        (chat -> instalador com pkexec, senha so na janela
        do sistema). O clique e o sim dele pra ferramenta
        do catalogo; nada instala escondido."""
        pacote = getattr(self, "_pacote_gpu", "") or ""
        if not pacote:
            return
        pai = self.janela_principal
        enviar = getattr(pai, "enviar_mensagem_texto", None)
        if callable(enviar):
            try:
                pai.trocar_tela(8, "Conversa")
            except Exception:  # noqa: BLE001
                pass
            enviar("instala o %s" % pacote)
        else:
            self._mostrar(
                "Diz na Conversa: instala o %s — a senha "
                "nunca vai no chat." % pacote)

    def _mostrar(self, texto):
        self.lbl_resultado.setText(texto)
        self.lbl_resultado.setVisible(bool(texto))
        pai = self.janela_principal
        if pai is not None and hasattr(pai, "enviar_resposta_sistema"):
            try:
                pai.enviar_resposta_sistema(texto)
            except Exception:  # noqa: BLE001
                pass

    # --- Verificar e otimizar ---
    def verificar_pc(self):
        cpu, mem_pct, mem_usada, mem_total = ler_stats_sistema()
        try:
            total, usado, livre = shutil.disk_usage("/")
            livre_gb = livre // _GB
            total_gb = total // _GB
        except Exception:  # noqa: BLE001
            livre_gb, total_gb = 0, 0
        soltos = _contar_arquivos_soltos()
        texto = (f"Verificação feita: CPU {cpu:.0f}%, memória {mem_pct:.0f}% "
                 f"({mem_usada:.1f} de {mem_total:.1f} GB), disco {livre_gb} GB livres "
                 f"de {total_gb} GB, {soltos} arquivo(s) solto(s) na Área de Trabalho. "
                 f"Nada foi apagado.")
        self._mostrar(texto)
        return texto

    def otimizar_pc(self):
        # Otimizacao de verdade (v7.1.4, otimizar_pc.py):
        # catalogo fechado e seguro, medido antes/depois,
        # em thread pra tela nao travar. Resumo curto
        # aqui; relatorio com numeros na Conversa.
        if getattr(self, "_otimizando", False):
            self.lbl_resultado.setText(
                "Já estou otimizando, Senhor — espera "
                "eu medir o resultado.")
            self.lbl_resultado.setVisible(True)
            return ""
        self._otimizando = True
        self.lbl_resultado.setText(
            "Otimizando e medindo antes/depois…")
        self.lbl_resultado.setVisible(True)

        def _rodar():
            try:
                import otimizar_pc as _otimizar
                resultado = _otimizar.otimizar()
            except Exception as exc:  # noqa: BLE001
                resultado = {
                    "texto_curto": "Tropecei otimizando "
                                   "— não apaguei nada "
                                   "pela metade.",
                    "texto": "Tropecei otimizando, "
                             "Carlos (%s) — não vou "
                             "fingir ganho. Tenta de "
                             "novo daqui a pouco." % exc,
                }
            try:
                self.otimizacao_pronta.emit(resultado)
            except Exception:  # noqa: BLE001
                pass

        threading.Thread(target=_rodar, daemon=True).start()
        return ""

    def _ao_otimizacao_pronta(self, resultado):
        self._otimizando = False
        if not isinstance(resultado, dict):
            resultado = {}
        curto = resultado.get("texto_curto") or ""
        completo = resultado.get("texto") or curto
        self.lbl_resultado.setText(curto)
        self.lbl_resultado.setVisible(bool(curto))
        pai = self.janela_principal
        if pai is not None and hasattr(
                pai, "enviar_resposta_sistema"):
            try:
                pai.enviar_resposta_sistema(
                    completo, falar=False)
            except Exception:  # noqa: BLE001
                pass
        try:
            self.atualizar_stats()
        except Exception:  # noqa: BLE001
            pass

    def desfazer_organizacao(self):
        quantidade, erro = desfazer_organizacao()
        if erro and quantidade == 0:
            texto = erro
        elif erro:
            texto = f"Desfiz a organização de {quantidade} arquivo(s), mas houve erro em alguns: {erro}"
        elif quantidade == 0:
            texto = "Nenhuma organização para desfazer."
        else:
            texto = f"Desfiz a organização: {quantidade} arquivo(s) de volta na Área de Trabalho."
        self._mostrar(texto)
        return quantidade, erro

    # --- Atalhos ---
    def _abrir_area_trabalho(self):
        _abrir(["xdg-open", _area_trabalho()])

    def _abrir_captura(self):
        if shutil.which("gnome-screenshot"):
            _abrir(["gnome-screenshot", "-i"])
        else:
            self._mostrar("Captura não disponível: gnome-screenshot não encontrado.")

    def _abrir_arquivos(self):
        _abrir(["xdg-open", os.path.expanduser("~")])

    def _abrir_calculadora(self):
        if shutil.which("gnome-calculator"):
            _abrir(["gnome-calculator"])
        else:
            self._mostrar("Calculadora não encontrada (gnome-calculator).")

    def _organizar(self):
        # Pede confirmacao pelo fluxo do entalho, como o comando de voz.
        # Sem o entalho por perto, organiza direto.
        pai = self.janela_principal
        if organizar_area_trabalho is None:
            self._mostrar("Não consegui organizar: comandos.py não encontrado.")
            return
        base, plano, _ = organizar_area_trabalho(executar=False)
        if not plano:
            self._mostrar("Sua área de trabalho já está organizada, não achei arquivos soltos.")
            return
        resumo = ", ".join(f"{len(v)} em {k}" for k, v in plano.items())
        novas = [k for k in plano
                 if not os.path.isdir(os.path.join(base, k))]
        aviso_novas = (" Vou criar a pasta %s."
                       % ", ".join('"%s"' % n for n in novas)
                       if novas else "")
        if pai is not None and hasattr(pai, "enviar_resposta_sistema") and hasattr(pai, "acao_pendente"):
            pai.acao_pendente = {"tipo": "organizar", "precisa_confirmar": True}
            pai.enviar_resposta_sistema(f"Vou organizar assim: {resumo}.{aviso_novas} Confirma? Responda sim.")
        elif organizar_area_trabalho_detalhado is not None:
            detalhe = organizar_area_trabalho_detalhado(
                executar=True,
                motivo="você clicou em organizar na "
                       "tela Meu PC")
            self._mostrar(detalhe.get("erro")
                          or detalhe.get("anuncio")
                          or "Nada solto pra organizar.")
            pai_conversa = getattr(
                pai, "adicionar_mensagem_ultron", None)
            if callable(pai_conversa) \
                    and detalhe.get("anuncio"):
                pai_conversa(detalhe["anuncio"])
        else:
            _, _, movidos = organizar_area_trabalho(executar=True)
            self._mostrar(f"Organizei {len(movidos)} arquivo(s) da área de trabalho em pastas por tipo.")

    def _abrir_tarefas(self):
        # v6.7.5: a tela Organizar saiu. O atalho leva pra
        # Conversa ja listando as tarefas (dados intactos).
        pai = self.janela_principal
        enviar = getattr(pai, "enviar_mensagem_texto", None)
        if callable(enviar):
            pai.trocar_tela(8, "Conversa")
            enviar("mostra minhas tarefas")
        elif pai is not None and hasattr(pai, "trocar_tela"):
            pai.trocar_tela(8, "Conversa")
        else:
            self._mostrar(
                "Pede na Conversa: mostra minhas tarefas.")

    def _gravar_tela(self):
        # Tenta os gravadores comuns, na ordem. Nenhum: avisa.
        if shutil.which("gnome-screencast"):
            _abrir(["gnome-screencast"])
            return
        if shutil.which("wf-recorder"):
            saida = os.path.expanduser("~/Vídeos/gravacao-{}.mp4".format(
                time.strftime("%Y%m%d-%H%M%S")))
            os.makedirs(os.path.dirname(saida), exist_ok=True)
            _abrir(["wf-recorder", "-f", saida])
            self._mostrar(f"Gravando a tela em {saida}. Rode 'pkill wf-recorder' para parar.")
            return
        if shutil.which("simplescreenrecorder"):
            _abrir(["simplescreenrecorder"])
            return
        self._mostrar("Nenhum gravador de tela encontrado (gnome-screencast, wf-recorder ou simplescreenrecorder).")

    def _bloquear(self):
        if shutil.which("gnome-screensaver-command"):
            _abrir(["gnome-screensaver-command", "-l"])
        elif shutil.which("loginctl"):
            _abrir(["loginctl", "lock-session"])
        else:
            self._mostrar("Não consegui bloquear a tela: nenhum comando de bloqueio encontrado.")
