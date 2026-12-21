# hardware.py — Ultron v7.4.2 (base v7.4.1)
# v7.4.2 REGRA DURA (Carlos 19:55): OLHOS LIGADOS
# SEMPRE. O governador NUNCA pausa/fecha olhos nem
# percepcao de presenca, nem em pressao extrema.
# Leveza degrada animacao, radar, efeitos, fundo e
# cerebro local. So "dorme"/ordem dele fecha olho.
# Aviso curto, sem textao tecnico.
# v6.8.1: fim do spam do autoajuste. O governador nasce
# semeado com o estado persistido (perfil/caminho/pressao da
# sessao anterior), entao reiniciar nao vira "primeira decisao"
# de novo; e o anuncio na Conversa passa por trava persistida
# (avaliar_anuncio): so anuncia quando perfil/caminho muda de
# verdade, mesma mensagem nunca duas vezes seguidas e no
# maximo 1 anuncio por hora sem mudanca real.
# Ele conhece o PC onde mora e se vira sozinho pra ficar leve
# e poder fazer tudo:
#
# 1) INVENTARIO completo lido do sistema (/proc, /sys, /dev e
#    comandos leves ja usados no projeto: lspci/pactl quando
#    existem), com cache — CPU, RAM, GPU, disco, rede, webcam,
#    microfone, caixas de som, bateria e sistema operacional.
#    O que nao der pra ler fica marcado como indisponivel;
#    nunca inventa componente.
#
# 2) CONEXAO medida de verdade (latencia de conexao TCP curta
#    pros servidores dos cerebros na nuvem), com cache e
#    cooldown pra nao martelar a rede. A internet do Carlos e
#    de 1 Gb, mas ele nao assume: mede. Conexao boa = o peso
#    vai pra nuvem (cerebro na nuvem preferido, o caminho mais
#    leve pro PC); sem internet/ruim = caminho local de reserva.
#
# 3) GOVERNADOR de recursos continuo: perfil base pelo hardware
#    (leve/equilibrado/caprichado) + pressao do momento
#    (CPU/RAM/gargalo medido/bateria). Se algo dele pesar, ele
#    mesmo reduz frequencia/qualidade, pausa o nao essencial
#    (animacao do grafo, radar, olhos de percepcao, fundo) ou
#    troca nuvem<->local; quando sobra folego, volta a
#    caprichar GRADUALMENTE. Histerese + cooldown pra nao
#    oscilar. Essencial NUNCA morre: conversa/comandos,
#    seguranca/vigia manual quando ligado e o atualizador nao
#    sao tocados pelo governador.
#
# Voz continua DESLIGADA nesta versao. Estrategia registrada
# pro futuro (o caminho mais leve pro PC): reconhecimento de
# voz na nuvem quando a conexao estiver boa, modelo pequeno
# local como reserva sem internet, sem escuta pesada continua.
#
# Sem dependencia nova. Estado local em hardware_estado.json e
# inventario_pc.json (fora do zip de entrega; atualizacao nao
# sobrescreve). Nenhum documento/segredo e lido nem guardado:
# sem MAC, sem numero de serie, sem hostname no inventario.
import json
import os
import platform
import shutil
import socket
import subprocess
import threading
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_INVENTARIO = "inventario_pc.json"
ARQUIVO_ESTADO = "hardware_estado.json"

PERFIS = ("leve", "equilibrado", "caprichado")
_NIVEL_PERFIL = {"leve": 0, "equilibrado": 1, "caprichado": 2}

# Parametros por perfil (viram autoajustes validados pelo
# catalogo fechado da autoevolucao). Leve = percebe/olha menos,
# radar leve, grafo lento, contexto local pequeno e cerebro na
# nuvem quando der. Caprichado = o contrario, com folego.
PARAMETROS_PERFIL = {
    "leve": {
        "percepcao_fator": 2.0, "vigia_fator": 2.0,
        "olhos_intervalo_s": 6.0, "radar_qualidade": "leve",
        # v7.27.8: prompt curto local tem ~2,4k
        # caracteres; ctx 1024 truncava a persona e
        # o modelo leve engasgava. 2048 cabe, saida
        # curta (90) responde rapido.
        "grafo_animacao_ms": 120, "ollama_num_ctx": 2048,
        "ollama_num_predict": 60,
    },
    "equilibrado": {
        "percepcao_fator": 1.0, "vigia_fator": 1.0,
        "olhos_intervalo_s": 3.0, "radar_qualidade": "normal",
        "grafo_animacao_ms": 80, "ollama_num_ctx": 2048,
        "ollama_num_predict": 160,
    },
    "caprichado": {
        "percepcao_fator": 0.7, "vigia_fator": 0.7,
        "olhos_intervalo_s": 2.0, "radar_qualidade": "normal",
        "grafo_animacao_ms": 50, "ollama_num_ctx": 4096,
        "ollama_num_predict": 220,
    },
}

# Pressao do momento: 0 folgado, 1 atencao, 2 pesado, 3 critico.
ROTULOS_PRESSAO = ("folgado", "atenção", "pesado", "crítico")
# Teto de perfil por pressao (pesado/critico = leve na hora).
_TETO_POR_PRESSAO = {0: "caprichado", 1: "equilibrado",
                     2: "leve", 3: "leve"}
# Degradacao extra por pressao, alem do perfil (v7.4.2):
# animacao/radar/efeitos/fundo/cerebro local cedem
# PRIMEIRO e por ultimo. OLHOS NUNCA: olhos_pausados e
# sempre 0 e o intervalo dos olhos nunca passa do
# perfil leve (6 s) — presenca e funcao basica.
_DEGRADACAO_PRESSAO = {
    0: {"olhos_pausados": 0},
    1: {"grafo_animacao_ms": 160,
        "radar_qualidade": "leve", "olhos_pausados": 0},
    2: {"percepcao_fator": 2.5, "olhos_intervalo_s": 6.0,
        "olhos_pausados": 0,
        "grafo_animacao_ms": 0, "radar_qualidade": "leve",
        "ollama_num_ctx": 1024, "ollama_num_predict": 80,
        "fundo_pausado": 1},
    3: {"percepcao_fator": 3.0, "vigia_fator": 3.0,
        "olhos_intervalo_s": 6.0, "olhos_pausados": 0,
        "grafo_animacao_ms": 0, "radar_qualidade": "leve",
        "ollama_num_ctx": 768, "ollama_num_predict": 60,
        "fundo_pausado": 1},
}

# Medicao de conexao: TCP curto pros hosts dos cerebros na
# nuvem (e o caminho que importa). Sem enviar dado nenhum:
# conecta, mede o tempo e fecha.
_HOSTS_CONEXAO = (("api.groq.com", 443),
                  ("generativelanguage.googleapis.com", 443))
COOLDOWN_CONEXAO_S = 600        # no maximo 1 medicao/10 min
TIMEOUT_CONEXAO_S = 1.5
TTL_INVENTARIO_S = 6 * 3600     # parte estatica; dinamica relê

_lock = threading.RLock()
_cache_inventario = None        # (quando_ts, inventario)
_cache_conexao = None           # dict da ultima medicao
_cache_estado = None            # (quando_ts, estado)
_ultimo_stat_cpu = None         # (total, ocioso) p/ carga rapida


# ------------------------------------------------------------ util --
def _caminho_estado():
    return os.environ.get("ULTRON_HARDWARE_ESTADO") or os.path.join(
        PASTA_ULTRON, ARQUIVO_ESTADO)


def _caminho_inventario():
    return os.environ.get("ULTRON_INVENTARIO_PC") or os.path.join(
        PASTA_ULTRON, ARQUIVO_INVENTARIO)


def _ler_texto(caminho, limite=65536):
    try:
        with open(caminho, encoding="utf-8", errors="ignore") as f:
            return f.read(limite)
    except Exception:
        return ""


def _ler_json(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else None
    except Exception:
        return None


def _gravar_json(caminho, dados):
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def _rodar_padrao(comando, timeout=3):
    try:
        if not shutil.which(comando[0]):
            return ""
        proc = subprocess.run(comando, capture_output=True,
                              text=True, timeout=timeout)
        return proc.stdout or ""
    except Exception:
        return ""


def _fmt_gb(valor):
    try:
        return ("%.1f" % float(valor)).replace(".", ",")
    except Exception:
        return "?"


# ------------------------------------------------------- inventario --
_FABRICANTES_PCI = {"0x10de": "NVIDIA", "0x1002": "AMD",
                    "0x8086": "Intel", "0x1a03": "ASPEED"}


def _cpu(proc):
    modelo = ""
    nucleos = 0
    for linha in _ler_texto(os.path.join(proc, "cpuinfo")).splitlines():
        if linha.startswith("processor"):
            nucleos += 1
        elif linha.startswith("model name") and not modelo:
            modelo = linha.split(":", 1)[1].strip()
        elif linha.startswith("Hardware") and not modelo:
            modelo = linha.split(":", 1)[1].strip()
    if not nucleos:
        nucleos = os.cpu_count() or 0
    return {"modelo": modelo, "nucleos": int(nucleos or 0)}


def _memoria(proc):
    total = disponivel = 0.0
    for linha in _ler_texto(os.path.join(proc, "meminfo")).splitlines():
        if linha.startswith("MemTotal:"):
            total = int(linha.split()[1]) / 1048576.0
        elif linha.startswith("MemAvailable:"):
            disponivel = int(linha.split()[1]) / 1048576.0
    return {"total_gb": round(total, 2),
            "livre_gb": round(disponivel, 2),
            "usada_gb": round(max(0.0, total - disponivel), 2),
            "uso_pct": round(100.0 * (total - disponivel) / total, 1)
            if total else 0.0}


def _gpu(sys_, rodar):
    # lspci (se existir) da o modelo; senao, fabricante pelo
    # /sys/class/drm — honesto sobre o que conseguiu ler.
    saida = rodar(["lspci"], timeout=3) if rodar else ""
    for linha in (saida or "").splitlines():
        baixo = linha.lower()
        if "vga compatible controller" in baixo or \
                "3d controller" in baixo or \
                "display controller" in baixo:
            modelo = linha.split(":", 2)[-1].strip()
            # Tira "(rev xx)" do fim.
            if " (rev " in modelo:
                modelo = modelo.split(" (rev ")[0].strip()
            if modelo:
                return {"modelo": modelo, "fonte": "lspci"}
    base = os.path.join(sys_, "class", "drm")
    try:
        for nome in sorted(os.listdir(base)):
            if not nome.startswith("card") or "-" in nome:
                continue
            vendor = _ler_texto(os.path.join(
                base, nome, "device", "vendor")).strip().lower()
            if vendor:
                fabricante = _FABRICANTES_PCI.get(vendor, vendor)
                return {"modelo": "GPU %s (modelo exato não "
                        "consegui ler)" % fabricante,
                        "fonte": "/sys"}
    except Exception:
        pass
    return {"modelo": "", "fonte": ""}


def _disco(home):
    try:
        uso = shutil.disk_usage(home or os.path.expanduser("~"))
        gb = float(2 ** 30)
        return {"total_gb": round(uso.total / gb, 1),
                "livre_gb": round(uso.free / gb, 1),
                "uso_pct": round(100.0 * uso.used / uso.total, 1)
                if uso.total else 0.0}
    except Exception:
        return {"total_gb": 0.0, "livre_gb": 0.0, "uso_pct": 0.0}


def _rede(sys_):
    interfaces = []
    base = os.path.join(sys_, "class", "net")
    try:
        nomes = sorted(os.listdir(base))
    except Exception:
        nomes = []
    for nome in nomes:
        if nome == "lo":
            continue
        estado = _ler_texto(os.path.join(
            base, nome, "operstate")).strip()
        velocidade = _ler_texto(os.path.join(
            base, nome, "speed")).strip()
        try:
            mbps = int(velocidade)
        except Exception:
            mbps = 0
        interfaces.append({
            "nome": nome,
            "tipo": "Wi-Fi" if os.path.isdir(os.path.join(
                base, nome, "wireless")) else "cabo",
            "estado": estado or "desconhecido",
            "link_mbps": mbps if mbps > 0 else 0,
        })
    ativa = next((i for i in interfaces if i["estado"] == "up"),
                 interfaces[0] if interfaces else None)
    return {"interfaces": interfaces, "ativa": ativa}


def _webcam(sys_, dev):
    cameras = []
    base = os.path.join(sys_, "class", "video4linux")
    try:
        for nome in sorted(os.listdir(base)):
            rotulo = _ler_texto(os.path.join(
                base, nome, "name")).strip()
            cameras.append(rotulo or nome)
    except Exception:
        pass
    if not cameras:
        try:
            videos = [n for n in sorted(os.listdir(dev))
                      if n.startswith("video")]
            cameras = videos
        except Exception:
            cameras = []
    return {"presente": bool(cameras), "nomes": cameras[:4]}


def _audio(proc, rodar):
    # /proc/asound/cards + pcm dizem placa e captura/reproducao;
    # pactl (ja usado no projeto) confirma mic/caixa padrao.
    placas = []
    for linha in _ler_texto(os.path.join(
            proc, "asound", "cards")).splitlines():
        linha = linha.strip()
        if linha and linha[0].isdigit() and "[" in linha:
            nome = linha.split("]", 1)[-1].strip(" -")
            if nome:
                placas.append(nome)
    pcm = _ler_texto(os.path.join(proc, "asound", "pcm"))
    tem_captura = "capture" in pcm
    tem_reproducao = "playback" in pcm
    mic = caixa = ""
    if rodar:
        saida = rodar(["pactl", "get-default-source"], timeout=2)
        mic = (saida or "").strip().splitlines()[0] \
            if (saida or "").strip() else ""
        saida = rodar(["pactl", "get-default-sink"], timeout=2)
        caixa = (saida or "").strip().splitlines()[0] \
            if (saida or "").strip() else ""
        # Monitor do sink nao e microfone de verdade.
        if mic.endswith(".monitor"):
            mic = ""
    return {
        "placas": placas[:4],
        "microfone": bool(tem_captura or mic),
        "microfone_nome": mic,
        "caixas": bool(tem_reproducao or caixa),
        "caixas_nome": caixa,
    }


def _bateria(sys_):
    base = os.path.join(sys_, "class", "power_supply")
    try:
        nomes = sorted(os.listdir(base))
    except Exception:
        nomes = []
    for nome in nomes:
        tipo = _ler_texto(os.path.join(base, nome, "type")).strip()
        if tipo != "Battery" and not nome.upper().startswith("BAT"):
            continue
        capacidade = _ler_texto(os.path.join(
            base, nome, "capacity")).strip()
        estado = _ler_texto(os.path.join(
            base, nome, "status")).strip()
        try:
            pct = int(capacidade)
        except Exception:
            pct = None
        return {"presente": True, "pct": pct,
                "estado": estado or "desconhecido"}
    return {"presente": False, "pct": None, "estado": ""}


def _sistema(etc):
    nome = ""
    for linha in _ler_texto(os.path.join(
            etc, "os-release")).splitlines():
        if linha.startswith("PRETTY_NAME="):
            nome = linha.split("=", 1)[1].strip().strip('"')
            break
    return {"nome": nome or platform.system(),
            "kernel": platform.release(),
            "arquitetura": platform.machine()}


def coletar_inventario(home=None, raiz_proc="/proc",
                       raiz_sys="/sys", raiz_etc="/etc",
                       raiz_dev="/dev", rodar=None,
                       forcar=False, usar_cache=True):
    """Inventario completo e honesto. Cache em memoria + arquivo
    (parte estatica); RAM/disco/bateria/rede sao relidos a cada
    chamada barata. Com raizes falsas (testes) nao usa cache de
    arquivo nem comandos reais se rodar for injetado."""
    global _cache_inventario
    padrao = (raiz_proc == "/proc" and raiz_sys == "/sys")
    agora = time.time()
    if usar_cache and padrao and not forcar:
        with _lock:
            if _cache_inventario and \
                    agora - _cache_inventario[0] < TTL_INVENTARIO_S:
                inv = dict(_cache_inventario[1])
                # Dinamico sempre fresco (leitura barata).
                inv["memoria"] = _memoria(raiz_proc)
                inv["disco"] = _disco(home)
                inv["bateria"] = _bateria(raiz_sys)
                inv["rede"] = _rede(raiz_sys)
                return inv
        salvo = _ler_json(_caminho_inventario())
        if salvo and agora - float(salvo.get("lido_em") or 0) \
                < TTL_INVENTARIO_S:
            with _lock:
                _cache_inventario = (float(salvo["lido_em"]), salvo)
            return coletar_inventario(home=home, usar_cache=True)
    if rodar is None and padrao:
        rodar = _rodar_padrao
    inv = {
        "cpu": _cpu(raiz_proc),
        "memoria": _memoria(raiz_proc),
        "gpu": _gpu(raiz_sys, rodar),
        "disco": _disco(home),
        "rede": _rede(raiz_sys),
        "webcam": _webcam(raiz_sys, raiz_dev),
        "audio": _audio(raiz_proc, rodar),
        "bateria": _bateria(raiz_sys),
        "sistema": _sistema(raiz_etc),
        "lido_em": agora,
    }
    indisponiveis = []
    if not inv["cpu"]["modelo"]:
        indisponiveis.append("modelo da CPU")
    if not inv["gpu"]["modelo"]:
        indisponiveis.append("GPU")
    if not inv["memoria"]["total_gb"]:
        indisponiveis.append("memória RAM")
    if not inv["disco"]["total_gb"]:
        indisponiveis.append("disco")
    if not inv["rede"]["interfaces"]:
        indisponiveis.append("rede")
    inv["indisponiveis"] = indisponiveis
    if padrao:
        with _lock:
            _cache_inventario = (agora, inv)
        _gravar_json(_caminho_inventario(), inv)
    return inv


def inventario_conhecido():
    """Ultimo inventario (cache/arquivo) sem coletar pesado;
    coleta leve se nunca houve. Nunca levanta."""
    try:
        return coletar_inventario()
    except Exception:
        return {}


# --------------------------------------------------------- conexao --
def _conectar_padrao(host, porta, timeout):
    inicio = time.perf_counter()
    with socket.create_connection((host, porta), timeout=timeout):
        pass
    return (time.perf_counter() - inicio) * 1000.0


def classificar_conexao(latencias_ms, tentativas):
    """(qualidade, latencia_ms|None) das medicoes. Puro."""
    ok = [float(x) for x in (latencias_ms or [])
          if isinstance(x, (int, float)) and x >= 0]
    if not ok:
        return "sem_internet", None
    latencia = min(ok)
    if len(ok) < tentativas and latencia >= 120:
        return "ruim", round(latencia)
    if latencia < 120:
        return "boa", round(latencia)
    if latencia < 350:
        return "ok", round(latencia)
    return "ruim", round(latencia)


def medir_conexao(conectar=None, agora_ts=None, forcar=False,
                  cooldown_s=COOLDOWN_CONEXAO_S):
    """Mede latencia/disponibilidade de verdade, leve e com
    cooldown: dentro do cooldown devolve a ultima medicao sem
    tocar na rede. conectar(host, porta, timeout)->ms injetavel
    pros testes. Nunca levanta."""
    global _cache_conexao
    agora = float(agora_ts if agora_ts is not None else time.time())
    with _lock:
        ultima = _cache_conexao
    if ultima is None:
        estado = ler_estado_hardware()
        ultima = estado.get("conexao") \
            if isinstance(estado.get("conexao"), dict) else None
        if ultima:
            with _lock:
                _cache_conexao = ultima
    if ultima and not forcar and \
            agora - float(ultima.get("medido_em") or 0) < cooldown_s:
        return dict(ultima, do_cache=True)
    conectar = conectar or _conectar_padrao
    latencias = []
    for host, porta in _HOSTS_CONEXAO:
        try:
            latencias.append(float(conectar(
                host, porta, TIMEOUT_CONEXAO_S)))
        except Exception:
            pass
    qualidade, latencia = classificar_conexao(
        latencias, len(_HOSTS_CONEXAO))
    medicao = {"qualidade": qualidade, "latencia_ms": latencia,
               "medido_em": agora, "do_cache": False}
    with _lock:
        _cache_conexao = medicao
    estado = ler_estado_hardware()
    estado["conexao"] = medicao
    salvar_estado_hardware(estado)
    return dict(medicao)


def conexao_conhecida():
    """Ultima medicao conhecida (sem medir agora) ou None."""
    with _lock:
        if _cache_conexao:
            return dict(_cache_conexao)
    estado = ler_estado_hardware()
    conexao = estado.get("conexao")
    return dict(conexao) if isinstance(conexao, dict) else None


def caminho_cerebro(conexao, perfil="leve"):
    """('nuvem'|'local', motivo): conexao boa/ok joga o peso
    pra nuvem (mais leve pro PC); ruim/sem internet, local de
    reserva. Sem medicao ainda: nuvem se o PC e fraco (perfil
    leve), senao local ate medir — e o governador mede logo."""
    qualidade = (conexao or {}).get("qualidade") or ""
    latencia = (conexao or {}).get("latencia_ms")
    if qualidade in ("boa", "ok"):
        return "nuvem", ("conexão %s medida (%s ms): o peso vai "
                         "pra nuvem e o PC fica leve"
                         % (qualidade, latencia))
    if qualidade == "sem_internet":
        return "local", ("sem internet na última medição: uso o "
                         "cérebro local de reserva")
    if qualidade == "ruim":
        return "local", ("conexão ruim medida (%s ms): o cérebro "
                         "local responde sem depender dela"
                         % latencia)
    if perfil == "leve":
        return "nuvem", ("ainda não medi a conexão; PC modesto, "
                         "começo pela nuvem e confirmo medindo")
    return "local", "ainda não medi a conexão; começo pelo local"


# --------------------------------------------------- perfil base --
def escolher_perfil_base(inventario, medidas=None):
    """(perfil, motivos) pelo hardware + desempenho medido.
    Puro: inventario falso fraco/forte gera perfil diferente."""
    inv = inventario or {}
    ram = float((inv.get("memoria") or {}).get("total_gb") or 0)
    nucleos = int((inv.get("cpu") or {}).get("nucleos") or 0)
    motivos = []
    if ram and ram <= 8.5 or nucleos and nucleos <= 4:
        perfil = "leve"
        motivos.append("PC modesto (%s GB de RAM, %s núcleos)"
                       % (_fmt_gb(ram), nucleos or "?"))
    elif ram >= 15 and nucleos >= 8:
        perfil = "caprichado"
        motivos.append("PC forte (%s GB de RAM, %s núcleos)"
                       % (_fmt_gb(ram), nucleos))
    elif ram or nucleos:
        perfil = "equilibrado"
        motivos.append("PC intermediário (%s GB de RAM, %s "
                       "núcleos)" % (_fmt_gb(ram), nucleos or "?"))
    else:
        perfil = "leve"
        motivos.append("não consegui ler RAM/CPU; começo leve "
                       "por segurança")
    disco_livre = float((inv.get("disco") or {}).get(
        "livre_gb") or 0)
    if disco_livre and disco_livre < 5 and perfil != "leve":
        perfil = "leve"
        motivos.append("disco quase cheio (%s GB livres)"
                       % _fmt_gb(disco_livre))
    # Gargalo medido de verdade (desempenho.py) desce um nivel.
    gargalo = None
    try:
        import desempenho
        gargalo = desempenho.gargalo(medidas)
    except Exception:
        gargalo = None
    if gargalo and _NIVEL_PERFIL[perfil] > 0:
        perfil = PERFIS[_NIVEL_PERFIL[perfil] - 1]
        motivos.append("gargalo medido em %s; desci um nível"
                       % gargalo[0])
    return perfil, motivos


def parametros(perfil, pressao=0, caminho="nuvem"):
    """Autoajustes completos do perfil sob a pressao atual."""
    params = dict(PARAMETROS_PERFIL.get(perfil)
                  or PARAMETROS_PERFIL["leve"])
    params.update(_DEGRADACAO_PRESSAO.get(int(pressao), {}))
    # v7.4.2 trava dura: nenhum caminho do governador
    # pausa olho, venha o parametro de onde vier.
    params["olhos_pausados"] = 0
    if float(params.get("olhos_intervalo_s") or 6.0) > 6.0:
        params["olhos_intervalo_s"] = 6.0
    params.setdefault("fundo_pausado", 0)
    params["perfil_hardware"] = perfil
    params["nivel_pressao"] = int(pressao)
    params["caminho_cerebro"] = caminho
    return params


# ------------------------------------------------------ governador --
def nivel_pressao(carga):
    """0..3 pela carga atual {cpu_pct, mem_pct, bateria_pct,
    bateria_estado, gargalo}. Puro."""
    carga = carga or {}
    cpu = float(carga.get("cpu_pct") or 0)
    mem = float(carga.get("mem_pct") or 0)
    if cpu >= 92 or mem >= 93:
        nivel = 3
    elif cpu >= 80 or mem >= 85:
        nivel = 2
    elif cpu >= 65 or mem >= 75:
        nivel = 1
    else:
        nivel = 0
    bateria = carga.get("bateria_pct")
    if isinstance(bateria, (int, float)) and bateria <= 20 and \
            "discharg" in str(carga.get("bateria_estado")
                              or "").lower():
        nivel = max(nivel, 1)
    if carga.get("gargalo") and nivel == 0 and (cpu >= 50
                                                or mem >= 60):
        nivel = 1
    return nivel


class GovernadorRecursos(object):
    """Gestao continua: degrada rapido quando pesa (2 amostras
    seguidas), recupera devagar (1 nivel por cooldown, so com
    folga de verdade — histerese). avaliar() devolve a decisao
    nova ou None se nada mudou."""

    def __init__(self, perfil_base="leve",
                 amostras_para_degradar=2,
                 cooldown_recuperacao_s=180,
                 cooldown_troca_caminho_s=300,
                 estado_anterior=None):
        self.perfil_base = perfil_base \
            if perfil_base in PERFIS else "leve"
        self.amostras_para_degradar = max(
            1, int(amostras_para_degradar))
        self.cooldown_recuperacao_s = float(
            cooldown_recuperacao_s)
        self.cooldown_troca_caminho_s = float(
            cooldown_troca_caminho_s)
        self.pressao = 0
        self.perfil = None        # None = ainda nao decidiu
        self.caminho = None
        self._candidato_pressao = None
        self._amostras_candidato = 0
        self._ultima_mudanca_pressao = 0.0
        self._ultima_troca_caminho = 0.0
        self._caminho_candidato = None
        self._ja_decidiu = False
        # v6.8.1: semeia com a decisao persistida da sessao
        # anterior. Sem isso, todo reinicio nascia "sem
        # decidir" e a primeira avaliacao anunciava o mesmo
        # perfil/caminho de novo na Conversa (spam do print:
        # a mesma frase 3 vezes). Com a semente, avaliar o
        # mesmo estado devolve None; so mudanca real decide.
        anterior = estado_anterior \
            if isinstance(estado_anterior, dict) else {}
        perfil_ant = anterior.get("perfil")
        caminho_ant = anterior.get("caminho")
        if perfil_ant in PERFIS and caminho_ant in (
                "nuvem", "local"):
            self.perfil = perfil_ant
            self.caminho = caminho_ant
            try:
                self.pressao = max(0, min(3, int(
                    anterior.get("pressao") or 0)))
            except Exception:
                self.pressao = 0
            desde = anterior.get("desde")
            try:
                desde = float(desde) if desde else 0.0
            except Exception:
                desde = 0.0
            self._ultima_mudanca_pressao = desde
            self._ultima_troca_caminho = desde
            self._ja_decidiu = True

    def definir_base(self, perfil_base):
        if perfil_base in PERFIS:
            self.perfil_base = perfil_base

    def _perfil_efetivo(self):
        teto = _TETO_POR_PRESSAO[self.pressao]
        if _NIVEL_PERFIL[self.perfil_base] <= _NIVEL_PERFIL[teto]:
            return self.perfil_base
        return teto

    def avaliar(self, carga=None, conexao=None, agora_ts=None,
                motivos_base=None):
        agora = float(agora_ts if agora_ts is not None
                      else time.time())
        alvo = nivel_pressao(carga)
        mudancas = []
        # --- pressao com histerese ---
        if alvo > self.pressao:
            # Degradar: exige amostras seguidas (nao e um pico
            # de 1 segundo), mas critico degrada na hora.
            if alvo >= 3:
                self._amostras_candidato = \
                    self.amostras_para_degradar
                self._candidato_pressao = alvo
            elif self._candidato_pressao == alvo:
                self._amostras_candidato += 1
            else:
                self._candidato_pressao = alvo
                self._amostras_candidato = 1
            if self._amostras_candidato >= \
                    self.amostras_para_degradar:
                mudancas.append(
                    "pressão %s → %s (CPU %s%%, memória %s%%)"
                    % (ROTULOS_PRESSAO[self.pressao],
                       ROTULOS_PRESSAO[alvo],
                       int(float((carga or {}).get("cpu_pct")
                                 or 0)),
                       int(float((carga or {}).get("mem_pct")
                                 or 0))))
                self.pressao = alvo
                self._ultima_mudanca_pressao = agora
                self._candidato_pressao = None
                self._amostras_candidato = 0
        elif alvo < self.pressao:
            self._candidato_pressao = None
            self._amostras_candidato = 0
            # Recuperar: gradual, 1 nivel por cooldown, e so se
            # a folga e de verdade (histerese: sair do pesado
            # pede bem menos carga do que entrar).
            cpu = float((carga or {}).get("cpu_pct") or 0)
            mem = float((carga or {}).get("mem_pct") or 0)
            folga = cpu < 55 and mem < 70
            if folga and agora - self._ultima_mudanca_pressao \
                    >= self.cooldown_recuperacao_s:
                novo = self.pressao - 1
                mudancas.append(
                    "pressão %s → %s (sobrou fôlego: CPU %s%%, "
                    "memória %s%%)"
                    % (ROTULOS_PRESSAO[self.pressao],
                       ROTULOS_PRESSAO[novo], int(cpu), int(mem)))
                self.pressao = novo
                self._ultima_mudanca_pressao = agora
        else:
            self._candidato_pressao = None
            self._amostras_candidato = 0

        perfil = self._perfil_efetivo()
        if perfil != self.perfil:
            if self.perfil is not None:
                mudancas.append("perfil %s → %s"
                                % (self.perfil, perfil))
            self.perfil = perfil

        # --- caminho nuvem/local com cooldown anti-oscilacao ---
        caminho, motivo_caminho = caminho_cerebro(
            conexao, perfil)
        if self.caminho is None:
            self.caminho = caminho
            self._ultima_troca_caminho = agora
        elif caminho != self.caminho:
            # Sem internet troca na hora (nuvem nao responde);
            # o resto espera o cooldown pra nao ficar pingando.
            urgente = (conexao or {}).get(
                "qualidade") == "sem_internet" \
                and caminho == "local"
            if urgente or agora - self._ultima_troca_caminho \
                    >= self.cooldown_troca_caminho_s:
                mudancas.append("caminho do cérebro %s → %s"
                                % (self.caminho, caminho))
                self.caminho = caminho
                self._ultima_troca_caminho = agora
                self._caminho_candidato = None
            else:
                self._caminho_candidato = caminho
        else:
            self._caminho_candidato = None

        if not mudancas and self._ja_decidiu:
            return None
        self._ja_decidiu = True
        params = parametros(self.perfil, self.pressao,
                            self.caminho)
        return {
            "perfil": self.perfil,
            "perfil_base": self.perfil_base,
            "pressao": self.pressao,
            "caminho": self.caminho,
            "parametros": params,
            "mudancas": mudancas,
            "motivo_caminho": motivo_caminho,
            "motivos_base": list(motivos_base or []),
            "conexao": dict(conexao) if conexao else None,
            "quando": agora,
            "primeira": not mudancas,
        }

    _ja_decidiu = False


def texto_decisao(decisao):
    """Frase curta e simples pro Carlos (v7.4.2): sem
    textao tecnico, sem numero cru, sem listar
    subsistema. Detalhe fica no Diario/historico."""
    if not decisao:
        return ""
    try:
        import identidade as _identidade
        quem = _identidade.nome_para_chamar()
    except Exception:
        quem = "Carlos"
    mudancas = decisao.get("mudancas") or []
    if decisao.get("primeira"):
        return "Pronto, %s. Me ajustei ao PC." % quem
    if decisao.get("pressao", 0) >= 2:
        return ("PC pesado, %s. Fiquei leve, olhos "
                "abertos." % quem)
    if any("caminho" in m for m in mudancas):
        return "Troquei o caminho, %s." % quem
    if any("pressão" in m for m in mudancas):
        return "PC aliviou, %s." % quem
    return "Me reajustei, %s." % quem


# ------------------------------------------------- estado persistido --
def ler_estado_hardware():
    global _cache_estado
    agora = time.time()
    with _lock:
        if _cache_estado and agora - _cache_estado[0] < 30:
            return dict(_cache_estado[1])
    estado = _ler_json(_caminho_estado()) or {}
    with _lock:
        _cache_estado = (agora, estado)
    return dict(estado)


def salvar_estado_hardware(estado):
    global _cache_estado
    limpo = {k: v for k, v in (estado or {}).items()
             if k in ("perfil", "perfil_base", "pressao",
                      "caminho", "motivo", "motivo_caminho",
                      "desde", "conexao", "historico",
                      # v6.8.1: trava anti-spam do anuncio
                      # (ultimo anuncio persistido).
                      "anuncio_perfil", "anuncio_caminho",
                      "anuncio_texto", "anuncio_em")}
    historico = limpo.get("historico")
    if isinstance(historico, list):
        limpo["historico"] = historico[-30:]
    with _lock:
        _cache_estado = (time.time(), limpo)
    return _gravar_json(_caminho_estado(), limpo)


def registrar_decisao(decisao):
    """Persiste perfil/caminho/motivo + historico curto."""
    estado = ler_estado_hardware()
    estado.update({
        "perfil": decisao.get("perfil"),
        "perfil_base": decisao.get("perfil_base"),
        "pressao": decisao.get("pressao"),
        "caminho": decisao.get("caminho"),
        "motivo_caminho": decisao.get("motivo_caminho"),
        "desde": decisao.get("quando"),
    })
    if decisao.get("conexao"):
        estado["conexao"] = decisao["conexao"]
    historico = estado.get("historico")
    if not isinstance(historico, list):
        historico = []
    if decisao.get("mudancas"):
        historico.append({
            "quando": decisao.get("quando"),
            "mudancas": list(decisao["mudancas"])[:6],
            "perfil": decisao.get("perfil"),
            "caminho": decisao.get("caminho"),
            "pressao": decisao.get("pressao"),
        })
    estado["historico"] = historico
    salvar_estado_hardware(estado)
    return estado


# --------------------------------------- anuncio sem spam (v6.8.1) --
# O anuncio de autoajuste na Conversa so sai quando perfil ou
# caminho muda DE VERDADE em relacao ao ultimo anuncio. A trava
# e persistida (hardware_estado.json: anuncio_*), entao vale
# entre reinicios e atualizacoes — era ai que morava o spam:
# o estado em memoria zerava a cada abertura e a "primeira
# decisao" furava o cooldown anunciando o mesmo perfil.
INTERVALO_MIN_ANUNCIO_S = 3600   # sem mudanca real: 1/hora


def _texto_anuncio_norm(texto):
    return " ".join(str(texto or "").split()).lower()


def avaliar_anuncio(decisao, texto, agora_ts=None,
                    estado_anterior=None):
    """(pode_anunciar, motivo) pra decisao do governador.

    Regras, nesta ordem:
    - mesma mensagem do ultimo anuncio: nunca de novo;
    - perfil/caminho igual ao ultimo anuncio: nao anuncia
      (so texto diferente, ex. pressao, e no maximo 1/hora);
    - perfil/caminho diferente do ultimo anuncio: mudanca de
      verdade, anuncia mesmo dentro da hora;
    - sem anuncio registrado mas com estado anterior igual
      (atualizacao vinda da v6.7.16, que nao gravava anuncio):
      o Carlos ja ouviu esse perfil/caminho — nao repete.
    """
    if not decisao or not str(texto or "").strip():
        return False, "sem decisao/texto"
    agora = float(agora_ts if agora_ts is not None
                  else time.time())
    estado = ler_estado_hardware()
    ultimo_texto = estado.get("anuncio_texto") or ""
    if ultimo_texto and _texto_anuncio_norm(texto) == \
            _texto_anuncio_norm(ultimo_texto):
        return False, "mesma mensagem do ultimo anuncio"
    perfil = decisao.get("perfil")
    caminho = decisao.get("caminho")
    anuncio_perfil = estado.get("anuncio_perfil")
    anuncio_caminho = estado.get("anuncio_caminho")
    if anuncio_perfil or anuncio_caminho:
        if perfil == anuncio_perfil and \
                caminho == anuncio_caminho:
            # Sem mudanca de perfil/caminho: so um texto
            # diferente (pressao) pode sair, 1x por hora.
            try:
                ultimo_em = float(estado.get("anuncio_em")
                                  or 0)
            except Exception:
                ultimo_em = 0.0
            if agora - ultimo_em < INTERVALO_MIN_ANUNCIO_S:
                return False, ("perfil/caminho igual ao "
                               "anunciado, dentro da hora")
            return True, "texto novo apos 1 hora"
        return True, "perfil/caminho mudou de verdade"
    # Nunca anunciou (ou veio de versao sem a trava): se o
    # estado anterior ja era esse perfil/caminho, o Carlos ja
    # foi avisado nas sessoes passadas — nao repete no upgrade.
    anterior = estado_anterior \
        if isinstance(estado_anterior, dict) else {}
    if anterior.get("perfil") == perfil and \
            anterior.get("caminho") == caminho and perfil:
        return False, "perfil/caminho ja conhecido do Carlos"
    return True, "primeiro anuncio ou mudanca real"


def registrar_anuncio(decisao, texto, agora_ts=None):
    """Persiste o anuncio feito (trava anti-repeticao)."""
    if not decisao:
        return False
    agora = float(agora_ts if agora_ts is not None
                  else time.time())
    estado = ler_estado_hardware()
    estado.update({
        "anuncio_perfil": decisao.get("perfil"),
        "anuncio_caminho": decisao.get("caminho"),
        "anuncio_texto": str(texto or "")[:300],
        "anuncio_em": agora,
    })
    return salvar_estado_hardware(estado)


# -------------------------------------------------------- carga --
def ler_carga_rapida(raiz_proc="/proc", raiz_sys="/sys"):
    """CPU% (delta desde a ultima leitura) + memoria% + bateria,
    leitura baratissima pra o governador. Primeira leitura: CPU
    pela media desde o boot e melhor que nada, marcada."""
    global _ultimo_stat_cpu
    cpu_pct = 0.0
    try:
        partes = _ler_texto(os.path.join(
            raiz_proc, "stat")).splitlines()[0].split()
        valores = [int(x) for x in partes[1:]]
        total = sum(valores)
        ocioso = valores[3] + (valores[4]
                               if len(valores) > 4 else 0)
        with _lock:
            anterior = _ultimo_stat_cpu
            _ultimo_stat_cpu = (total, ocioso)
        if anterior and total > anterior[0]:
            cpu_pct = 100.0 * (1.0 - (ocioso - anterior[1])
                               / float(total - anterior[0]))
        elif total:
            cpu_pct = 100.0 * (1.0 - ocioso / float(total))
    except Exception:
        cpu_pct = 0.0
    mem = _memoria(raiz_proc)
    bateria = _bateria(raiz_sys)
    gargalo = None
    try:
        import desempenho
        gargalo = desempenho.gargalo()
    except Exception:
        gargalo = None
    return {"cpu_pct": round(max(0.0, min(100.0, cpu_pct)), 1),
            "mem_pct": mem.get("uso_pct") or 0.0,
            "bateria_pct": bateria.get("pct"),
            "bateria_estado": bateria.get("estado") or "",
            "gargalo": gargalo[0] if gargalo else None}


# -------------------------------------------------------- textos --
def linhas_inventario(inv):
    """[(rotulo, valor)] pra tela Meu PC, honesto no que falta."""
    inv = inv or {}
    cpu = inv.get("cpu") or {}
    mem = inv.get("memoria") or {}
    gpu = inv.get("gpu") or {}
    disco = inv.get("disco") or {}
    rede = inv.get("rede") or {}
    ativa = rede.get("ativa") or {}
    webcam = inv.get("webcam") or {}
    audio = inv.get("audio") or {}
    bateria = inv.get("bateria") or {}
    sistema = inv.get("sistema") or {}
    nao_li = "não consegui ler"
    if ativa:
        rede_txt = "%s (%s, %s%s)" % (
            ativa.get("nome"), ativa.get("tipo"),
            ativa.get("estado"),
            ", link %d Mb/s" % ativa["link_mbps"]
            if ativa.get("link_mbps") else "")
    else:
        rede_txt = nao_li
    if bateria.get("presente"):
        bateria_txt = "%s%% (%s)" % (
            bateria.get("pct") if bateria.get("pct") is not None
            else "?", bateria.get("estado") or "?")
    else:
        bateria_txt = "nenhuma detectada (desktop ou sem leitura)"
    return [
        ("Sistema", "%s · kernel %s · %s" % (
            sistema.get("nome") or nao_li,
            sistema.get("kernel") or "?",
            sistema.get("arquitetura") or "?")),
        ("CPU", "%s · %s núcleos" % (
            cpu.get("modelo") or nao_li, cpu.get("nucleos") or "?")),
        ("Memória RAM", "%s GB total · %s GB livre (%s%% em uso)"
         % (_fmt_gb(mem.get("total_gb")),
            _fmt_gb(mem.get("livre_gb")),
            int(mem.get("uso_pct") or 0))
         if mem.get("total_gb") else nao_li),
        ("GPU", gpu.get("modelo") or nao_li),
        ("Disco", "%s GB total · %s GB livre (%s%% cheio)"
         % (_fmt_gb(disco.get("total_gb")),
            _fmt_gb(disco.get("livre_gb")),
            int(disco.get("uso_pct") or 0))
         if disco.get("total_gb") else nao_li),
        ("Rede", rede_txt),
        ("Webcam", ", ".join(webcam.get("nomes") or [])
         if webcam.get("presente") else "nenhuma detectada"),
        ("Microfone", (audio.get("microfone_nome")
                       or "detectado")
         if audio.get("microfone") else "nenhum detectado"),
        ("Caixas de som", (audio.get("caixas_nome")
                           or "detectadas")
         if audio.get("caixas") else "nenhuma detectada"),
        ("Bateria", bateria_txt),
    ]


def resumo_inventario_texto(inv=None):
    inv = inv if inv is not None else inventario_conhecido()
    if not inv:
        return ""
    linhas = ["%s: %s" % (rotulo, valor)
              for rotulo, valor in linhas_inventario(inv)]
    return "\n".join(linhas)


def resumo_perfil_texto(estado=None, conexao=None):
    estado = estado if estado is not None \
        else ler_estado_hardware()
    conexao = conexao if conexao is not None \
        else (estado.get("conexao") or conexao_conhecida())
    perfil = estado.get("perfil")
    if not perfil:
        return ""
    caminho = estado.get("caminho") or "nuvem"
    pressao = int(estado.get("pressao") or 0)
    texto = ("Perfil de hardware %s (pressão %s), cérebro pela "
             "%s" % (perfil, ROTULOS_PRESSAO[pressao],
                     "nuvem" if caminho == "nuvem"
                     else "via local"))
    if conexao and conexao.get("qualidade"):
        texto += "; conexão medida %s%s" % (
            conexao["qualidade"],
            " (%s ms)" % conexao["latencia_ms"]
            if conexao.get("latencia_ms") is not None else "")
    return texto + "."


def contexto_hardware():
    """Linha curta pro conhecimento dele (prompt): componentes
    principais + perfil/caminho. Cacheado, nunca levanta."""
    try:
        inv = inventario_conhecido()
        cpu = inv.get("cpu") or {}
        mem = inv.get("memoria") or {}
        gpu = inv.get("gpu") or {}
        partes = []
        if cpu.get("modelo"):
            partes.append("CPU %s (%s núcleos)"
                          % (cpu["modelo"], cpu.get("nucleos")))
        if mem.get("total_gb"):
            partes.append("%s GB de RAM"
                          % _fmt_gb(mem["total_gb"]))
        if gpu.get("modelo"):
            partes.append("GPU %s" % gpu["modelo"])
        perfil = resumo_perfil_texto()
        if perfil:
            partes.append(perfil.rstrip("."))
        if not partes:
            return ""
        return "O PC onde você mora: " + "; ".join(partes) + "."
    except Exception:
        return ""
