# sensores_pc.py — Ultron v6.8.8 (base v6.8.7)
# v6.8.8: temperatura da GPU tambem pelo hwmon dentro do
# device DRM (nouveau), nao so /sys/class/hwmon.
# Monitor do PC inspirado nos monitores do GitHub que o
# Carlos viu (sparklines do Prism Monitor, sensores do NUC
# Control, processos do Vital) — ideias reimplementadas do
# zero, sem copiar codigo de ninguem, sem dependencia nova:
#
# 1) Historico curto (ultimos minutos) de CPU/memoria/GPU/
#    disco pra o mini grafico andando de cada barra.
# 2) Temperaturas REAIS: CPU pelo hwmon (/sys/class/hwmon,
#    k10temp/coretemp/zenpower...) ou thermal_zone; GPU pelo
#    nvidia-smi (quem le e o meupc, aqui so recebe) ou hwmon
#    amdgpu/nouveau; disco pelo hwmon drivetemp/nvme ou pelo
#    smartctl SE existir e responder SEM sudo. Sem leitura,
#    devolve None e a tela diz "sem leitura" — nunca inventa
#    numero. Passou do limite saudavel: alerta UMA vez por
#    episodio (histerese pra rearmar + cooldown), pra Conversa
#    e pro Diario, sem spam.
# 3) Quem ta pesando: top processos por CPU/memoria lidos de
#    /proc (stat + meminfo, delta entre leituras) e velocidade
#    de rede ao vivo de /proc/net/dev (download/upload).
#
# Tudo leitura barata, no ritmo leve do autoajuste (a tela Meu
# PC atualiza a cada 5 s, ou 10 s no perfil leve). Nenhum
# documento/segredo e lido nem guardado; nome de processo e o
# "comm" curto do kernel, sem linha de comando (que pode ter
# caminho/argumento pessoal).
import glob
import os
import re
import shutil
import subprocess
import time
from collections import deque

# Limite saudavel (alerta) e histerese (so rearma depois de
# esfriar ate limite-histerese). CPU/GPU de desktop aguentam
# mais; disco mecanico/SSD sofre bem antes.
LIMITES_TEMP = {"cpu": 85, "gpu": 85, "disco": 55}
HISTERESE_TEMP = {"cpu": 10, "gpu": 10, "disco": 8}
ROTULOS_SENSOR = {"cpu": "CPU", "gpu": "GPU", "disco": "disco"}
# Mesmo quente sem esfriar, so repete o aviso depois disso.
COOLDOWN_ALERTA_S = 1800
# smartctl e o mais pesado daqui: no maximo 1 leitura/minuto.
COOLDOWN_SMART_S = 60

_cache_smart = {"quando": 0.0, "temp": None}


# ------------------------------------------------------ historico --
class Historico(object):
    """Ultimas N amostras (None = sem leitura naquela hora).
    Com a tela a cada 5 s e N=60, sao os ultimos ~5 minutos."""

    def __init__(self, maximo=60):
        self._valores = deque(maxlen=max(2, int(maximo)))

    def adicionar(self, valor):
        try:
            numero = None if valor is None else float(valor)
        except Exception:
            numero = None
        if numero is not None:
            numero = max(0.0, min(100.0, numero))
        self._valores.append(numero)
        return numero

    def valores(self):
        return list(self._valores)

    def __len__(self):
        return len(self._valores)


# --------------------------------------------------- temperaturas --
def _ler_texto(caminho):
    try:
        with open(caminho, encoding="utf-8", errors="ignore") as f:
            return f.read(4096).strip()
    except Exception:
        return ""


def _temp_miligrados(caminho):
    """temp*_input do hwmon vem em miligrados. None se invalido
    ou fora do plausivel (sensor quebrado nao vira numero)."""
    bruto = _ler_texto(caminho)
    try:
        temp = int(bruto) / 1000.0
    except Exception:
        return None
    if temp <= 0 or temp > 130:
        return None
    return int(round(temp))


def _hwmon_por_nome(raiz_sys, nomes):
    """[(nome, pasta)] dos hwmon cujo name esta em nomes,
    na ordem de preferencia de nomes."""
    achados = []
    for pasta in sorted(glob.glob(os.path.join(
            raiz_sys, "class", "hwmon", "hwmon*"))):
        nome = _ler_texto(os.path.join(pasta, "name")).lower()
        if nome in nomes:
            achados.append((nomes.index(nome), nome, pasta))
    achados.sort()
    return [(nome, pasta) for _i, nome, pasta in achados]


def _temp_hwmon(pasta, rotulos_preferidos=()):
    """Temperatura de um hwmon: prefere o sensor com rotulo
    conhecido (Tctl/Package...), senao a maior leitura valida
    (o ponto mais quente e o que importa pra saude)."""
    candidatos = []
    for caminho in sorted(glob.glob(os.path.join(
            pasta, "temp*_input"))):
        temp = _temp_miligrados(caminho)
        if temp is None:
            continue
        rotulo = _ler_texto(caminho.replace(
            "_input", "_label")).lower()
        candidatos.append((rotulo, temp))
    if not candidatos:
        return None
    for preferido in rotulos_preferidos:
        for rotulo, temp in candidatos:
            if preferido in rotulo:
                return temp
    return max(temp for _rotulo, temp in candidatos)


def ler_temp_cpu(raiz_sys="/sys"):
    """(temp|None, fonte). AMD A10 do Carlos: k10temp (Tctl).
    Intel: coretemp (Package). Reserva: thermal_zone da CPU."""
    for nome, pasta in _hwmon_por_nome(
            raiz_sys, ("k10temp", "zenpower", "coretemp",
                       "cpu_thermal", "acpitz")):
        temp = _temp_hwmon(pasta, ("tctl", "tdie", "package",
                                   "cpu", "core 0"))
        if temp is not None:
            return temp, "hwmon %s" % nome
    for pasta in sorted(glob.glob(os.path.join(
            raiz_sys, "class", "thermal", "thermal_zone*"))):
        tipo = _ler_texto(os.path.join(pasta, "type")).lower()
        if any(chave in tipo for chave in
               ("cpu", "x86_pkg", "acpitz", "k10temp")):
            temp = _temp_miligrados(os.path.join(pasta, "temp"))
            if temp is not None:
                return temp, "thermal_zone %s" % tipo
    return None, ""


def ler_temp_gpu_hwmon(raiz_sys="/sys"):
    """Reserva pra GPU sem nvidia-smi (AMD/Intel/Nouveau):
    /sys/class/hwmon e tambem o hwmon dentro do device DRM
    (/sys/class/drm/card*/device/hwmon/hwmon*), que e onde o
    nouveau costuma expor a temperatura da placa."""
    for nome, pasta in _hwmon_por_nome(
            raiz_sys, ("amdgpu", "radeon", "nouveau", "i915")):
        temp = _temp_hwmon(pasta, ("edge", "junction", "gpu"))
        if temp is not None:
            return temp, "hwmon %s" % nome
    for pasta in sorted(glob.glob(os.path.join(
            raiz_sys, "class", "drm", "card*", "device",
            "hwmon", "hwmon*"))):
        nome = _ler_texto(os.path.join(pasta, "name")).lower()
        if nome and nome not in ("amdgpu", "radeon",
                                 "nouveau", "i915", "xe"):
            continue
        temp = _temp_hwmon(pasta, ("edge", "junction", "gpu"))
        if temp is not None:
            return temp, "hwmon %s" % (nome or "gpu")
    return None, ""


def _parse_smartctl(saida):
    """Temperatura de disco da saida do smartctl -A (SATA:
    Temperature_Celsius; NVMe: 'Temperature: NN Celsius')."""
    for linha in (saida or "").splitlines():
        baixo = linha.lower()
        if "temperature_celsius" in baixo or \
                "airflow_temperature" in baixo:
            numeros = re.findall(r"\d+", linha)
            # Ultimo numero da linha e o valor bruto (graus).
            if numeros:
                temp = int(numeros[-1])
                if 0 < temp <= 100:
                    return temp
        m = re.match(r"\s*temperature:\s*(\d+)\s*celsius", baixo)
        if m:
            temp = int(m.group(1))
            if 0 < temp <= 100:
                return temp
    return None


def _dispositivos_disco(raiz_sys="/sys", raiz_dev="/dev"):
    """Discos fisicos provaveis (/dev/sda, /dev/nvme0n1...),
    sem particao, sem loop/ram. So pra tentar o smartctl."""
    dispositivos = []
    base = os.path.join(raiz_sys, "block")
    try:
        nomes = sorted(os.listdir(base))
    except Exception:
        nomes = []
    for nome in nomes:
        if not re.match(r"^(sd[a-z]|hd[a-z]|nvme\d+n\d+|"
                        r"mmcblk\d+)$", nome):
            continue
        removivel = _ler_texto(os.path.join(
            base, nome, "removable"))
        if removivel == "1":
            continue
        dispositivos.append(os.path.join(raiz_dev, nome))
    return dispositivos[:2]


def ler_temp_disco(raiz_sys="/sys", raiz_dev="/dev", rodar=None,
                   agora_ts=None, usar_cache=True):
    """(temp|None, fonte). hwmon drivetemp/nvme primeiro
    (barato); smartctl so se existir, SEM sudo, com cache de
    1 minuto — se ele pedir permissao, e "sem leitura"."""
    for nome, pasta in _hwmon_por_nome(
            raiz_sys, ("drivetemp", "nvme")):
        temp = _temp_hwmon(pasta)
        if temp is not None:
            return temp, "hwmon %s" % nome
    agora = float(agora_ts if agora_ts is not None else time.time())
    if usar_cache and agora - _cache_smart["quando"] \
            < COOLDOWN_SMART_S:
        temp = _cache_smart["temp"]
        return temp, ("smartctl" if temp is not None else "")
    temp = None
    if rodar is None:
        exe = shutil.which("smartctl")
        if exe:
            def rodar(comando):
                proc = subprocess.run(
                    comando, capture_output=True, text=True,
                    timeout=3)
                return proc.stdout or ""
            rodar = rodar
            prefixo = [exe]
        else:
            prefixo = None
    else:
        prefixo = ["smartctl"]
    if prefixo:
        for dispositivo in _dispositivos_disco(raiz_sys, raiz_dev):
            try:
                saida = rodar(prefixo + ["-A", dispositivo])
            except Exception:
                continue
            temp = _parse_smartctl(saida)
            if temp is not None:
                break
    _cache_smart["quando"] = agora
    _cache_smart["temp"] = temp
    return temp, ("smartctl" if temp is not None else "")


def ler_temperaturas(raiz_sys="/sys", raiz_dev="/dev",
                     temp_gpu=None, fonte_gpu="", rodar=None,
                     agora_ts=None):
    """{cpu|gpu|disco: {"temp": int|None, "fonte": str}}.
    temp_gpu vem do meupc (nvidia-smi); sem ela, tenta hwmon.
    None = sem leitura de verdade, nunca numero inventado."""
    cpu, fonte_cpu = ler_temp_cpu(raiz_sys)
    if temp_gpu is None:
        gpu, fonte_gpu = ler_temp_gpu_hwmon(raiz_sys)
    else:
        gpu = int(temp_gpu)
        fonte_gpu = fonte_gpu or "nvidia-smi"
    disco, fonte_disco = ler_temp_disco(
        raiz_sys, raiz_dev, rodar=rodar, agora_ts=agora_ts)
    return {
        "cpu": {"temp": cpu, "fonte": fonte_cpu},
        "gpu": {"temp": gpu, "fonte": fonte_gpu},
        "disco": {"temp": disco, "fonte": fonte_disco},
    }


def texto_temperatura(leitura):
    """'62°C' ou 'sem leitura' — honesto, sem inventar."""
    temp = (leitura or {}).get("temp")
    if temp is None:
        return "sem leitura"
    return "%d°C" % int(temp)


# --------------------------------------------- alerta sem spam --
class VigilanteTemperatura(object):
    """Avisa UMA vez quando um sensor passa do limite saudavel.
    So avisa de novo depois que esfriar abaixo de
    limite-histerese e esquentar outra vez (episodio novo), ou
    apos o cooldown se continuar quente sem nunca esfriar.
    Sem leitura (None) nunca alerta nem rearma."""

    def __init__(self, limites=None, histerese=None,
                 cooldown_s=COOLDOWN_ALERTA_S):
        self.limites = dict(limites or LIMITES_TEMP)
        self.histerese = dict(histerese or HISTERESE_TEMP)
        self.cooldown_s = float(cooldown_s)
        self._alertando = {}      # sensor -> bool
        self._ultimo_alerta = {}  # sensor -> ts

    def avaliar(self, temperaturas, agora_ts=None):
        """[(sensor, temp, limite)] dos alertas NOVOS desta
        leitura. temperaturas: {sensor: temp|None} ou o dict
        de ler_temperaturas ({sensor: {"temp": ...}})."""
        agora = float(agora_ts if agora_ts is not None
                      else time.time())
        alertas = []
        for sensor, limite in self.limites.items():
            bruto = (temperaturas or {}).get(sensor)
            temp = bruto.get("temp") if isinstance(
                bruto, dict) else bruto
            if temp is None:
                continue
            try:
                temp = float(temp)
            except Exception:
                continue
            if temp <= limite - self.histerese.get(sensor, 10):
                self._alertando[sensor] = False
                continue
            if temp < limite:
                continue
            ja_alertou = self._alertando.get(sensor, False)
            ultimo = self._ultimo_alerta.get(sensor, 0.0)
            if ja_alertou and agora - ultimo < self.cooldown_s:
                continue
            self._alertando[sensor] = True
            self._ultimo_alerta[sensor] = agora
            alertas.append((sensor, int(round(temp)), int(limite)))
        return alertas


def texto_alerta_temperatura(sensor, temp, limite):
    rotulo = ROTULOS_SENSOR.get(sensor, sensor)
    artigo = "o" if sensor == "disco" else "a"
    return ("Senhor, %s %s esquentou: %d°C (o limite saudável "
            "que eu vigio é %d°C). Vale conferir ventilação e "
            "poeira quando der — sigo de olho e só aviso de "
            "novo se esfriar e esquentar outra vez."
            % (artigo, rotulo, int(temp), int(limite)))


# -------------------------------------------------- processos --
def _mem_total_kb(raiz_proc):
    for linha in _ler_texto(os.path.join(
            raiz_proc, "meminfo")).splitlines():
        if linha.startswith("MemTotal:"):
            try:
                return int(linha.split()[1])
            except Exception:
                return 0
    return 0


def _foto_processos(raiz_proc):
    """{pid: (nome, jiffies_cpu, rss_bytes)} de /proc/*/stat.
    Nome = comm do kernel (curto, sem argumento pessoal).
    Processo do kernel (rss 0) fica fora."""
    foto = {}
    try:
        nomes = os.listdir(raiz_proc)
    except Exception:
        return foto
    tamanho_pagina = 4096
    try:
        tamanho_pagina = int(os.sysconf("SC_PAGE_SIZE"))
    except Exception:
        pass
    for nome in nomes:
        if not nome.isdigit():
            continue
        bruto = _ler_texto(os.path.join(raiz_proc, nome, "stat"))
        # comm pode ter espaco/parentese: corta no ultimo ')'.
        fecha = bruto.rfind(")")
        abre = bruto.find("(")
        if abre < 0 or fecha < 0:
            continue
        comm = bruto[abre + 1:fecha].strip() or "?"
        # v7.12.7: processo do proprio Ultron aparece
        # com nome proprio em "Quem ta pesando" (foto
        # real: 4x python3 a 94-98% era Ultron
        # duplicado invisivel). So o nome do script
        # desta pasta e conferido; cmdline nunca e
        # mostrado nem guardado (segredo nao vaza).
        try:
            with open(os.path.join(raiz_proc, nome,
                                   "cmdline"), "rb") as _f:
                _partes = [p.decode("utf-8", "replace")
                           for p in _f.read().split(b"\0")
                           if p]
        except Exception:
            _partes = []
        _pasta = os.path.dirname(os.path.abspath(__file__))
        for _parte in _partes:
            _caminho = _parte if os.path.isabs(_parte) \
                else os.path.join(_pasta, _parte)
            _real = os.path.realpath(_caminho)
            if _real == os.path.join(_pasta, "entalho.py"):
                comm = ("Ultron (eu)"
                        if int(nome) == os.getpid()
                        else "Ultron (duplicado)")
                break
            if _real == os.path.join(_pasta,
                                     "vigia_queda.py"):
                comm = "Ultron (vigia)"
                break
        campos = bruto[fecha + 2:].split()
        # campos[0]=state(3) ... utime=14 -> campos[11],
        # stime=15 -> campos[12], rss=24 -> campos[21].
        try:
            jiffies = int(campos[11]) + int(campos[12])
            rss = int(campos[21]) * tamanho_pagina
        except Exception:
            continue
        if rss <= 0:
            continue
        foto[int(nome)] = (comm, jiffies, rss)
    return foto


def ler_processos(raiz_proc="/proc", anterior=None, agora_ts=None,
                  limite=4):
    """(top, foto_atual, agora) — top = [{pid, nome, cpu_pct,
    mem_pct}] ordenado por peso (CPU+memoria). cpu_pct e o
    delta desde a foto anterior (% de um nucleo, como o top);
    na primeira leitura cpu_pct vem None (sem delta ainda) e
    a ordem e pela memoria — honesto, sem chutar."""
    agora = float(agora_ts if agora_ts is not None else time.time())
    foto = _foto_processos(raiz_proc)
    mem_total = _mem_total_kb(raiz_proc) * 1024
    ticks = 100
    try:
        ticks = int(os.sysconf("SC_CLK_TCK")) or 100
    except Exception:
        pass
    foto_ant, quando_ant = (anterior or (None, None))
    dt = (agora - quando_ant) if quando_ant else 0.0
    itens = []
    for pid, (nome, jiffies, rss) in foto.items():
        cpu_pct = None
        if foto_ant and pid in foto_ant and dt > 0:
            delta = jiffies - foto_ant[pid][1]
            if delta >= 0:
                cpu_pct = 100.0 * (delta / float(ticks)) / dt
        mem_pct = (100.0 * rss / mem_total) if mem_total else 0.0
        itens.append({"pid": pid, "nome": nome,
                      "cpu_pct": cpu_pct, "mem_pct": mem_pct,
                      "rss_mb": rss / 1048576.0})
    itens.sort(key=lambda i: (i["cpu_pct"] or 0.0) + i["mem_pct"],
               reverse=True)
    return itens[:max(1, int(limite))], (foto, agora), agora


def texto_processo(item):
    cpu = item.get("cpu_pct")
    cpu_txt = "CPU —" if cpu is None else "CPU %.0f%%" % cpu
    return "%s · %s · mem %.1f%%" % (
        item.get("nome") or "?", cpu_txt,
        float(item.get("mem_pct") or 0.0))


# ------------------------------------------------------- rede --
def _foto_rede(raiz_proc):
    """(rx_bytes, tx_bytes) somando interfaces reais (sem lo)
    de /proc/net/dev."""
    rx = tx = 0
    achou = False
    for linha in _ler_texto(os.path.join(
            raiz_proc, "net", "dev")).splitlines():
        if ":" not in linha:
            continue
        nome, resto = linha.split(":", 1)
        if nome.strip() == "lo":
            continue
        campos = resto.split()
        try:
            rx += int(campos[0])
            tx += int(campos[8])
            achou = True
        except Exception:
            continue
    return (rx, tx) if achou else None


def ler_rede(raiz_proc="/proc", anterior=None, agora_ts=None):
    """({"download_bps","upload_bps"}|None, foto_atual).
    Primeira leitura: velocidades None (sem delta ainda)."""
    agora = float(agora_ts if agora_ts is not None else time.time())
    foto = _foto_rede(raiz_proc)
    if foto is None:
        return None, None
    foto_ant, quando_ant = (anterior or (None, None))
    download = upload = None
    if foto_ant and quando_ant and agora > quando_ant:
        dt = agora - quando_ant
        download = max(0.0, (foto[0] - foto_ant[0]) / dt)
        upload = max(0.0, (foto[1] - foto_ant[1]) / dt)
    return ({"download_bps": download, "upload_bps": upload},
            (foto, agora))


def formatar_velocidade(bps):
    if bps is None:
        return "—"
    bps = float(bps)
    if bps >= 1048576:
        return ("%.1f MB/s" % (bps / 1048576.0)).replace(".", ",")
    if bps >= 1024:
        return "%.0f KB/s" % (bps / 1024.0)
    return "%.0f B/s" % bps


def texto_rede(rede):
    if not rede:
        return "Rede: sem leitura"
    return "Rede ↓ %s · ↑ %s" % (
        formatar_velocidade(rede.get("download_bps")),
        formatar_velocidade(rede.get("upload_bps")))
