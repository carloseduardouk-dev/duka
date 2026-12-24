# diagnostico_pc.py — Ultron v7.11.5 (base v7.11.4)
# v7.11.5 (erro real: "instala o zram" caiu na
# otimizacao leve em loop): frase com zram NUNCA
# vira otimizacao — ou e pedido zram, ou nada.
# v7.11.4: "instala/remove o zram" reconhecido aqui e
# executado por zram_pc com plano + sim e senha do cofre.
# Duda escolheu a opcao 1 (gratis): medir de verdade onde
# o PC trava (A10/GT730/8GB/Mint) e otimizar so o que e
# reversivel, com sim dele. Diagnostico e comando LOCAL
# deterministico: funciona sem cerebro nenhum (Groq
# rejeitado nao bloqueia). Regras duras: nunca sudo,
# nunca pede senha, nunca fecha navegador dele, cache so
# pra quarentena (nunca apagar), olhos sempre ligados
# (so espacar analise), numero so de leitura real —
# sem leitura, confessa "sem leitura", nunca inventa.
import json
import os
import re
import shutil
import subprocess
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_OTIMIZACAO = "otimizacao_leve.json"
PASTA_QUARENTENA = "quarentena-otimizacao"

# Cache regeneravel velho que pode ir pra quarentena
# (mesma lista fechada do otimizar_pc, idade minima).
_CACHE = (
    (".cache/thumbnails", 30, "miniaturas"),
    (".cache/mesa_shader_cache", 30, "cache de shader"),
    (".cache/fontconfig", 90, "cache de fontes"),
    (".cache/pip", 60, "cache do pip"),
    (".cache/yarn", 60, "cache do yarn"),
    (".cache/mozilla", 90, "cache do Firefox"),
    (".cache/google-chrome", 90, "cache do Chrome"),
    (".cache/chromium", 90, "cache do Chromium"),
    (".cache/BraveSoftware", 90, "cache do Brave"),
    (".npm/_cacache", 90, "cache do npm"),
)
_MAX_ARQUIVOS = 20000


def _sem_acento(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in texto
                   if not unicodedata.combining(c))


def _norm(texto):
    t = re.sub(r"\s+", " ", _sem_acento(texto).lower())
    t = t.strip(" .!?")
    t = re.sub(r"^(duka|ultron|jarvis|ei duka|ei ultron|por favor)[ ,]+", "", t)
    t = re.sub(r"[ ,]+por favor$", "", t)
    return t


def reconhecer(texto):
    """Comando local de PC, ou None. Diagnostico,
    otimizar (com sim) e desfazer — parafrases/typos do
    Senhor. Negacao nao executa. Nao rouba casa/TV:
    'otimiza a tv' e 'diagnostico da casa' devolvem None
    (casa tem rota propria)."""
    t = _norm(texto)
    if not t:
        return None
    if re.search(r"\b(tv|roku|luz|luzes|casa|home assist\w*|"
                 r"assistente da casa|painel)\b", t) and \
            not re.search(r"\b(pc|computador)\b", t):
        return None
    # Treino 24/12: "diagnostico dos cerebros" e dos
    # cerebros, nao do PC — rota propria no entalho.
    if re.search(r"\bcerebros?\b", t) and \
            not re.search(r"\b(pc|computador)\b", t):
        return None
    if "zram" in t:
        try:
            import zram_pc as _zram
            pedido_zram = _zram.reconhecer(texto)
        except Exception:
            pedido_zram = None
        if pedido_zram:
            return pedido_zram
        # Com "zram" na frase e sem pedido zram
        # reconhecido, NUNCA cai na otimizacao leve.
        return None
    if re.search(r"\b(nao|nunca|nem)\b.{0,20}\b(otimiz|"
                 r"diagnost|mexe|limpa)", t):
        return {"tipo": "pc_negado"}
    # v7.12.1: diagnostico da camera/webcam e dele,
    # nao do PC inteiro nem do cerebro.
    if re.search(r"\b(camera|webcam|olhos)\b", t) and \
            re.search(r"\b(diagnost\w*|por ?que|"
                      r"nao (abre|abriu|funciona)|"
                      r"sem camera|v4l2|confere|"
                      r"verifica|testa)\b", t):
        return {"tipo": "diagnostico_camera"}
    if re.search(r"\b(desfaz|desfazer|volta|reverte|"
                 r"restaura)\b.{0,25}\b(otimizacao|"
                 r"otimizar|ajustes? leves?)\b", t) or \
            t in ("desfaz", "desfazer otimizacao"):
        return {"tipo": "desfazer_otimizacao"}
    if re.search(r"\bdiagnost\w*\b", t) or re.search(
            r"\bonde\b.{0,15}\b(travando|trava|engasgando|"
            r"lento|pesado)\b", t) or re.search(
            r"\b(pc|computador|ultron|voce|vc)\b.{0,20}"
            r"\b(travando|trava|engasgando|travou)\b", t) or \
            re.search(r"\bpor ?que\b.{0,20}\b(travando|"
                      r"lento|pesado)\b", t) or \
            re.search(r"\b(gargalo|medir o pc|mede o pc|"
                      r"examina o pc)\b", t):
        return {"tipo": "diagnostico_pc"}
    if re.search(r"\botimiz(a|ar|e|acao)?\b", t) or \
            re.search(r"\bdeixa\b.{0,15}\b(pc|computador|"
                      r"ultron|voce|vc)\b.{0,15}\bleve\b",
                      t) or \
            re.search(r"\balivia\b.{0,15}\b(pc|computador|"
                      r"ultron)\b", t):
        # 'o que voce pode otimizar' e catalogo, nao ordem.
        if re.search(r"\b(o que|que|como|quais)\b.{0,30}"
                     r"\botimiz", t):
            return None
        return {"tipo": "otimizar_pc_leve"}
    return None


# ------------------------------------------------------ leituras --
def _ler(caminho):
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            return f.read()
    except Exception:
        return None


def _rodar(comando, timeout=4):
    """Comando leve de leitura, sem sudo, lista fechada
    de quem chama. None em qualquer falha."""
    try:
        r = subprocess.run(comando, capture_output=True,
                           text=True, timeout=timeout)
        if r.returncode != 0:
            return None
        return r.stdout or ""
    except Exception:
        return None


def _cpu_amostra(raiz_proc):
    bruto = _ler(os.path.join(raiz_proc, "stat"))
    if not bruto:
        return None
    partes = bruto.splitlines()[0].split()[1:]
    try:
        valores = [int(x) for x in partes]
    except Exception:
        return None
    ocioso = valores[3] + (valores[4] if len(valores) > 4
                           else 0)
    iowait = valores[4] if len(valores) > 4 else 0
    return sum(valores), ocioso, iowait


def _meminfo(raiz_proc):
    bruto = _ler(os.path.join(raiz_proc, "meminfo")) or ""
    dados = {}
    for linha in bruto.splitlines():
        if ":" in linha:
            chave, resto = linha.split(":", 1)
            try:
                dados[chave.strip()] = int(
                    resto.split()[0])  # kB
            except Exception:
                pass
    return dados


def _processos(raiz_proc, limite=400):
    """[(nome, rss_mb)] dos maiores, agrupando Ultron/
    Ollama/navegador. Leitura de /proc, sem sudo."""
    grupos = {"DUKA": 0.0, "Ollama": 0.0,
              "navegador": 0.0}
    outros = []
    try:
        pids = [p for p in os.listdir(raiz_proc)
                if p.isdigit()][:limite]
    except Exception:
        return grupos, outros
    for pid in pids:
        comm = (_ler(os.path.join(raiz_proc, pid, "comm"))
                or "").strip()
        status = _ler(os.path.join(raiz_proc, pid,
                                   "status")) or ""
        rss = None
        for linha in status.splitlines():
            if linha.startswith("VmRSS:"):
                try:
                    rss = int(linha.split()[1]) / 1024.0
                except Exception:
                    rss = None
        if not comm or rss is None:
            continue
        cmd = (_ler(os.path.join(raiz_proc, pid,
                                 "cmdline")) or "")
        cmd = cmd.replace("\x00", " ").lower()
        nome = comm.lower()
        if "ollama" in nome or "ollama" in cmd:
            grupos["Ollama"] += rss
        elif any(n in nome for n in
                 ("chrome", "chromium", "firefox", "brave",
                  "edge", "opera", "vivaldi")):
            grupos["navegador"] += rss
        elif "entalho" in cmd or "ultron" in cmd or \
                "jarvis" in cmd or "/duka/" in cmd:
            grupos["DUKA"] += rss
        else:
            outros.append((comm, rss))
    outros.sort(key=lambda x: -x[1])
    return grupos, outros[:3]


def coletar(raiz_proc="/proc", raiz_sys="/sys", home=None,
            rodar=None, dormir=None, leituras=None):
    """Foto real do PC. leituras injeta fake no teste.
    Campo sem leitura = None (confessado, nao chutado)."""
    if leituras is not None:
        return dict(leituras)
    rodar = rodar or _rodar
    dormir = dormir or time.sleep
    home = home or os.path.expanduser("~")
    d = {}
    # CPU modelo/nucleos/carga
    cpuinfo = _ler(os.path.join(raiz_proc, "cpuinfo")) or ""
    modelo = None
    nucleos = 0
    for linha in cpuinfo.splitlines():
        if linha.startswith("model name") and not modelo:
            modelo = linha.split(":", 1)[1].strip()
        if linha.startswith("processor"):
            nucleos += 1
    d["cpu_modelo"] = modelo
    d["cpu_nucleos"] = nucleos or (os.cpu_count() or None)
    carga = (_ler(os.path.join(raiz_proc, "loadavg"))
             or "").split()
    try:
        d["carga1"] = float(carga[0])
    except Exception:
        d["carga1"] = None
    a1 = _cpu_amostra(raiz_proc)
    dormir(0.25)
    a2 = _cpu_amostra(raiz_proc)
    d["cpu_pct"] = d["iowait_pct"] = None
    if a1 and a2 and a2[0] > a1[0]:
        delta = a2[0] - a1[0]
        d["cpu_pct"] = max(0.0, min(100.0, 100.0 * (
            1.0 - (a2[1] - a1[1]) / delta)))
        d["iowait_pct"] = max(0.0, min(100.0, 100.0 *
                                       (a2[2] - a1[2])
                                       / delta))
    # Memoria/swap/zram
    mem = _meminfo(raiz_proc)
    gb = 1024.0 * 1024.0
    total = mem.get("MemTotal")
    disp = mem.get("MemAvailable")
    d["mem_total_gb"] = total / gb if total else None
    d["mem_usada_gb"] = ((total - disp) / gb
                         if total and disp is not None
                         else None)
    d["mem_pct"] = (100.0 * (total - disp) / total
                    if total and disp is not None else None)
    swap_total = mem.get("SwapTotal")
    swap_livre = mem.get("SwapFree")
    d["swap_total_gb"] = (swap_total / gb
                          if swap_total is not None else None)
    d["swap_usada_gb"] = ((swap_total - swap_livre) / gb
                          if swap_total is not None and
                          swap_livre is not None else None)
    swaps = _ler(os.path.join(raiz_proc, "swaps")) or ""
    d["zram"] = "zram" in swaps
    # Disco da home: espaco + tipo SSD/HD pelo rotational
    try:
        uso = shutil.disk_usage(home)
        d["disco_total_gb"] = uso.total / 1024.0 ** 3
        d["disco_livre_gb"] = uso.free / 1024.0 ** 3
        d["disco_pct"] = 100.0 * uso.used / uso.total
    except Exception:
        d["disco_total_gb"] = d["disco_livre_gb"] = None
        d["disco_pct"] = None
    d["disco_tipo"] = None
    d["disco_modelo"] = None
    mounts = _ler(os.path.join(raiz_proc, "mounts")) or ""
    melhor = ("", "")
    for linha in mounts.splitlines():
        partes = linha.split()
        if len(partes) >= 2 and home.startswith(partes[1]):
            if len(partes[1]) > len(melhor[1]):
                melhor = (partes[0], partes[1])
    dev = os.path.basename(melhor[0]) if melhor[0] else ""
    base = re.sub(r"(p?\d+)$", "", dev)
    if base:
        rot = _ler(os.path.join(raiz_sys, "block", base,
                                "queue", "rotational"))
        if rot is not None:
            d["disco_tipo"] = ("HD mecânico"
                               if rot.strip() == "1"
                               else "SSD")
        modelo_d = _ler(os.path.join(raiz_sys, "block",
                                     base, "device",
                                     "model"))
        if modelo_d:
            d["disco_modelo"] = modelo_d.strip()
    # GPU/driver/VRAM (lspci -k e nvidia-smi, leitura)
    d["gpu"] = d["gpu_driver"] = d["gpu_vram_gb"] = None
    lspci = rodar(["lspci", "-k"]) or ""
    linhas = lspci.splitlines()
    for i, linha in enumerate(linhas):
        if re.search(r"VGA compatible|3D controller|"
                     r"Display controller", linha):
            d["gpu"] = linha.split(": ", 1)[-1].strip()
            for extra in linhas[i + 1:i + 4]:
                if "Kernel driver in use:" in extra:
                    d["gpu_driver"] = extra.split(
                        ":", 1)[1].strip()
            break
    smi = rodar(["nvidia-smi",
                 "--query-gpu=memory.total,driver_version",
                 "--format=csv,noheader,nounits"])
    if smi:
        partes = [p.strip() for p in
                  smi.splitlines()[0].split(",")]
        try:
            d["gpu_vram_gb"] = float(partes[0]) / 1024.0
        except Exception:
            pass
        if len(partes) > 1 and partes[1]:
            d["gpu_driver"] = partes[1]
    # Placa-mae pelo DMI (leitura comum, sem sudo)
    placa = []
    for nome in ("board_vendor", "board_name"):
        valor = _ler(os.path.join(raiz_sys, "class", "dmi",
                                  "id", nome))
        if valor and valor.strip() not in (
                "To be filled by O.E.M.", "None"):
            placa.append(valor.strip())
    d["placa_mae"] = " ".join(placa) or None
    # Slots/modulos: dmidecode sem sudo quase sempre
    # recusa; se recusar, confessa (nunca pede senha).
    d["ram_slots"] = None
    d["ram_modulos"] = None
    dmi = rodar(["dmidecode", "-t", "memory"])
    if dmi:
        tamanhos = re.findall(r"Size:\s*(\d+)\s*([MG]B)",
                              dmi)
        vazios = len(re.findall(r"Size:\s*No Module",
                                dmi))
        if tamanhos or vazios:
            d["ram_slots"] = len(tamanhos) + vazios
            d["ram_modulos"] = ["%s %s" % t
                                for t in tamanhos]
    # Temperatura (sensor real ou None)
    d["temp_cpu"] = d["temp_gpu"] = None
    try:
        import saude_pc as _saude
        temps = _saude._temperaturas()
        d["temp_cpu"] = temps.get("cpu")
        d["temp_gpu"] = temps.get("gpu")
    except Exception:
        pass
    grupos, outros = _processos(raiz_proc)
    d["proc_grupos"] = grupos
    d["proc_outros"] = outros
    return d


def gargalos(d):
    """[(peso, texto)] com evidencia dos numeros. Vazio =
    nenhum gargalo claro agora (nao inventa culpado)."""
    achados = []

    def num(chave):
        v = (d or {}).get(chave)
        return float(v) if isinstance(v, (int, float)) \
            else None

    cpu, carga = num("cpu_pct"), num("carga1")
    nucleos = num("cpu_nucleos") or 0
    mem = num("mem_pct")
    swap_u, swap_t = num("swap_usada_gb"), \
        num("swap_total_gb")
    iowait = num("iowait_pct")
    disco = num("disco_pct")
    temp = num("temp_cpu")
    if mem is not None and mem >= 85:
        achados.append((90, "memória em %.0f%% — pouca "
                        "folga, o PC engasga" % mem))
    if swap_u is not None and swap_u >= 1.0:
        achados.append((85, "swap com %.1f GB em uso — "
                        "memória faltando de verdade"
                        % swap_u))
    elif swap_u is not None and swap_t and \
            swap_u / swap_t >= 0.25 and swap_u >= 0.3:
        achados.append((70, "swap %.0f%% usado (%.1f GB)"
                        % (100 * swap_u / swap_t, swap_u)))
    if cpu is not None and cpu >= 85:
        achados.append((80, "processador em %.0f%% — "
                        "no talo agora" % cpu))
    elif carga is not None and nucleos and \
            carga > nucleos * 1.5:
        achados.append((75, "fila de tarefas %.1f pra "
                        "%d núcleos — mais trabalho que "
                        "processador" % (carga, nucleos)))
    if iowait is not None and iowait >= 15:
        achados.append((72, "espera de disco %.0f%% do "
                        "tempo — disco segurando tudo"
                        % iowait))
    if disco is not None and disco >= 90:
        achados.append((65, "disco %.0f%% cheio" % disco))
    if temp is not None and temp >= 85:
        achados.append((60, "processador a %.0f °C — "
                        "calor derruba desempenho" % temp))
    grupos = (d or {}).get("proc_grupos") or {}
    for nome in ("navegador", "Ollama", "DUKA"):
        rss = grupos.get(nome) or 0
        if rss >= 1500:
            achados.append((55, "%s usando %.1f GB de "
                            "memória" % (nome, rss / 1024)))
    achados.sort(key=lambda x: -x[0])
    return achados


def _fmt(v, casas=0):
    return ("%.*f" % (casas, float(v))).replace(".", ",")


def texto_diagnostico(d=None):
    d = coletar() if d is None else d
    linhas = ["Diagnóstico do PC, Senhor — medido agora, "
              "sem cérebro:"]
    if d.get("cpu_modelo") or d.get("cpu_pct") is not None:
        linhas.append("• Processador: %s%s%s" % (
            d.get("cpu_modelo") or "modelo sem leitura",
            (" (%d núcleos)" % d["cpu_nucleos"])
            if d.get("cpu_nucleos") else "",
            (", %s%% de uso" % _fmt(d["cpu_pct"]))
            if d.get("cpu_pct") is not None
            else ", uso sem leitura"))
    else:
        linhas.append("• Processador: sem leitura agora")
    if d.get("mem_total_gb"):
        linhas.append("• Memória: %s de %s GB (%s%%)" % (
            _fmt(d.get("mem_usada_gb") or 0, 1),
            _fmt(d["mem_total_gb"], 1),
            _fmt(d.get("mem_pct") or 0)))
    else:
        linhas.append("• Memória: sem leitura agora")
    if d.get("swap_total_gb") is not None:
        linhas.append("• Swap: %s de %s GB em uso%s" % (
            _fmt(d.get("swap_usada_gb") or 0, 1),
            _fmt(d["swap_total_gb"], 1),
            ", com zram" if d.get("zram")
            else ", sem zram"))
    if d.get("disco_total_gb"):
        linhas.append("• Disco: %s%s, %s%% cheio, %s GB "
                      "livres" % (
                          d.get("disco_tipo") or
                          "tipo sem leitura",
                          (" " + d["disco_modelo"])
                          if d.get("disco_modelo") else "",
                          _fmt(d.get("disco_pct") or 0),
                          _fmt(d.get("disco_livre_gb")
                               or 0, 1)))
    if d.get("gpu"):
        linhas.append("• Vídeo: %s%s%s" % (
            d["gpu"],
            (", driver " + d["gpu_driver"])
            if d.get("gpu_driver") else "",
            (", %s GB de VRAM"
             % _fmt(d["gpu_vram_gb"], 1))
            if d.get("gpu_vram_gb") else
            ", VRAM sem leitura"))
    else:
        linhas.append("• Vídeo: sem leitura agora")
    if d.get("placa_mae"):
        linhas.append("• Placa-mãe: %s" % d["placa_mae"])
    if d.get("ram_slots"):
        linhas.append("• Slots de memória: %d (%s)" % (
            d["ram_slots"],
            ", ".join(d.get("ram_modulos") or [])
            or "módulos sem leitura"))
    else:
        linhas.append("• Slots de memória: sem leitura "
                      "sem mexer no sistema; "
                      "confiro quando o senhor abrir a "
                      "tampa ou rodar o comando")
    if d.get("temp_cpu") is not None or \
            d.get("temp_gpu") is not None:
        partes = []
        if d.get("temp_cpu") is not None:
            partes.append("processador %s °C"
                          % _fmt(d["temp_cpu"]))
        if d.get("temp_gpu") is not None:
            partes.append("vídeo %s °C"
                          % _fmt(d["temp_gpu"]))
        linhas.append("• Temperatura: " + ", ".join(partes))
    else:
        linhas.append("• Temperatura: sem sensor lido "
                      "neste PC — não chuto")
    grupos = d.get("proc_grupos") or {}
    pesados = ["%s %s MB" % (n, _fmt(grupos[n]))
               for n in ("DUKA", "Ollama", "navegador")
               if grupos.get(n)]
    if pesados:
        linhas.append("• Quem pesa na memória: " +
                      ", ".join(pesados))
    achados = gargalos(d)
    if achados:
        linhas.append("Gargalo provável: " +
                      achados[0][1] + ".")
        for _peso, texto in achados[1:3]:
            linhas.append("Também pesa: " + texto + ".")
    else:
        linhas.append("Gargalo: nenhum claro nesta "
                      "medição — se trava em pico, diz "
                      "'diagnóstico do pc' bem na hora "
                      "do travamento que eu pego o "
                      "culpado.")
    linhas.append("Quer que eu alivie grátis e "
                  "reversível? Diz 'otimiza o pc' que "
                  "eu mostro o plano e só faço com seu "
                  "sim — sem sudo, sem fechar seu "
                  "navegador, olhos ligados.")
    return "\n".join(linhas)


# ------------------------------------------------------ otimizar --
def plano_texto():
    return ("Plano grátis e reversível, Senhor:\n"
            "• Eu mesmo mais leve: olhos ligados "
            "analisando mais espaçado, grafo/radar/"
            "fundo pausados, cérebro local com menos "
            "contexto e menos threads (deixo núcleo "
            "livre pro senhor)\n"
            "• Cache velho regenerável vai pra "
            "quarentena (não apago; 'desfaz a "
            "otimização' traz tudo de volta)\n"
            "• Meço antes/depois e registro no Diário\n"
            "Sem sudo, sem senha, sem fechar seu "
            "navegador. Efeito do Cinnamon e swap eu "
            "só guio; o zram eu instalo com seu sim "
            "resolvendo sozinho aqui ('instala o "
            "zram'). Confirma? Responde sim.")


def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_OTIMIZACAO)


def _ajustes_leves(nucleos=None):
    nucleos = int(nucleos or os.cpu_count() or 4)
    return {
        "perfil_hardware": "leve",
        "percepcao_fator": 2.0,
        "vigia_fator": 2.0,
        "olhos_intervalo_s": 6.0,
        "olhos_pausados": 0,
        "grafo_animacao_ms": 160,
        "radar_qualidade": "leve",
        "fundo_pausado": 1,
        "ollama_num_ctx": 1024,
        "ollama_num_predict": 80,
        "ollama_num_thread": max(2, min(4, nucleos - 1)),
    }


def _quarentena_cache(home, pasta, agora=None):
    """Move cache velho pra quarentena dentro da pasta
    do Ultron. Devolve [{de, para, bytes}]. Symlink
    nunca; so dentro da home; teto de arquivos."""
    agora = agora or time.time()
    destino_raiz = os.path.join(pasta, PASTA_QUARENTENA)
    movidos = []
    vistos = 0
    for rel, dias, _rotulo in _CACHE:
        origem = os.path.join(home, rel)
        if not os.path.isdir(origem) or \
                os.path.islink(origem):
            continue
        limite = agora - dias * 86400
        for raiz, dirs, nomes in os.walk(origem):
            dirs[:] = [x for x in dirs if not os.path.islink(
                os.path.join(raiz, x))]
            for nome in nomes:
                vistos += 1
                if vistos > _MAX_ARQUIVOS:
                    return movidos
                caminho = os.path.join(raiz, nome)
                try:
                    info = os.lstat(caminho)
                except Exception:
                    continue
                if info.st_mtime >= limite or \
                        os.path.islink(caminho) or \
                        not os.path.isfile(caminho):
                    continue
                rel_arq = os.path.relpath(caminho, home)
                destino = os.path.join(destino_raiz,
                                       rel_arq)
                try:
                    os.makedirs(os.path.dirname(destino),
                                exist_ok=True)
                    if os.path.exists(destino):
                        destino += ".%d" % int(agora)
                    shutil.move(caminho, destino)
                except Exception:
                    continue
                movidos.append({"de": caminho,
                                "para": destino,
                                "bytes": info.st_size})
    return movidos


def otimizar(confirmado=False, pasta=None, home=None,
             coletar_fn=None):
    """Aplica o plano leve. Sem sim, nao faz nada.
    Devolve {ok, texto, antes, depois}."""
    if not confirmado:
        return {"ok": False, "texto": plano_texto()}
    pasta = pasta or PASTA_ULTRON
    home = home or os.path.expanduser("~")
    coletar_fn = coletar_fn or (lambda: coletar(home=home))
    antes = coletar_fn()
    # Autoajustes: guarda anteriores pra desfazer exato.
    try:
        import modo_vivo as _mv
        caminho_mv = os.path.join(pasta, "modo_vivo.json")
        estado = _mv.carregar_estado(caminho_mv)
        ajustes = estado.setdefault("autoajustes", {})
        aplicados = _ajustes_leves(antes.get("cpu_nucleos"))
        anteriores = {k: ajustes.get(k) for k in aplicados}
        ajustes.update(aplicados)
        ajustes["olhos_pausados"] = 0
        _mv.salvar_estado(estado, caminho_mv)
    except Exception:
        return {"ok": False, "texto": (
            "Tropecei aplicando os ajustes leves, "
            "Senhor — não juro ganho e não mexi em "
            "mais nada.")}
    movidos = _quarentena_cache(home, pasta)
    registro = {"quando": time.time(),
                "anteriores": anteriores,
                "aplicados": aplicados,
                "quarentena": movidos}
    try:
        with open(_caminho_estado(pasta), "w",
                  encoding="utf-8") as f:
            json.dump(registro, f, ensure_ascii=False)
    except Exception:
        pass
    depois = coletar_fn()
    liberado = sum(m["bytes"] for m in movidos)
    linhas = ["Otimizei leve, Senhor — medido:"]
    if antes.get("mem_pct") is not None and \
            depois.get("mem_pct") is not None:
        linhas.append("• Memória: %s%% → %s%%" % (
            _fmt(antes["mem_pct"]),
            _fmt(depois["mem_pct"])))
    if antes.get("cpu_pct") is not None and \
            depois.get("cpu_pct") is not None:
        linhas.append("• Processador: %s%% → %s%% "
                      "(foto do momento)" % (
                          _fmt(antes["cpu_pct"]),
                          _fmt(depois["cpu_pct"])))
    linhas.append("• Cache velho pra quarentena: %d "
                  "arquivo(s), %s MB (nada apagado)" % (
                      len(movidos),
                      _fmt(liberado / 1048576.0, 1)))
    linhas.append("• Eu mais leve: olhos ligados "
                  "espaçados, grafo/radar/fundo "
                  "pausados, cérebro local enxuto "
                  "(%d threads)" %
                  aplicados["ollama_num_thread"])
    if not depois.get("zram"):
        linhas.append("• Sem zram aqui: ele ajuda "
                      "muito com 8 GB. Diz 'instala o "
                      "zram' que eu instalo com seu "
                      "sim resolvendo sozinho aqui — "
                      "nunca peço nem mostro a senha.")
    linhas.append("Pra voltar tudo: 'desfaz a "
                  "otimização'.")
    return {"ok": True, "texto": "\n".join(linhas),
            "antes": antes, "depois": depois,
            "movidos": movidos}


def desfazer(pasta=None):
    """Restaura autoajustes anteriores e traz a
    quarentena de volta. Honesto no que nao deu."""
    pasta = pasta or PASTA_ULTRON
    try:
        with open(_caminho_estado(pasta),
                  encoding="utf-8") as f:
            registro = json.load(f)
    except Exception:
        return {"ok": False, "texto": (
            "Não achei otimização leve minha pra "
            "desfazer, Senhor — nada mexido.")}
    restaurados = 0
    try:
        import modo_vivo as _mv
        caminho_mv = os.path.join(pasta, "modo_vivo.json")
        estado = _mv.carregar_estado(caminho_mv)
        ajustes = estado.setdefault("autoajustes", {})
        for chave, valor in (registro.get("anteriores")
                             or {}).items():
            if valor is None:
                ajustes.pop(chave, None)
            else:
                ajustes[chave] = valor
        ajustes["olhos_pausados"] = 0
        _mv.salvar_estado(estado, caminho_mv)
    except Exception:
        return {"ok": False, "texto": (
            "Tropecei restaurando os ajustes, Senhor "
            "— não juro que voltou.")}
    falhas = 0
    for item in registro.get("quarentena") or []:
        de, para = item.get("de"), item.get("para")
        if not de or not para or \
                not os.path.isfile(para):
            falhas += 1
            continue
        try:
            os.makedirs(os.path.dirname(de), exist_ok=True)
            if os.path.exists(de):
                falhas += 1
                continue
            shutil.move(para, de)
            restaurados += 1
        except Exception:
            falhas += 1
    try:
        os.remove(_caminho_estado(pasta))
    except Exception:
        pass
    texto = ("Desfiz a otimização, Senhor: ajustes de "
             "volta e %d arquivo(s) da quarentena "
             "restaurados." % restaurados)
    if falhas:
        texto += (" %d não voltaram (já existia arquivo "
                  "novo no lugar ou sumiu da "
                  "quarentena) — confesso, não forcei."
                  % falhas)
    return {"ok": True, "texto": texto}
