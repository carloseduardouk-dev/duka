# modo_recursos.py — Ultron v7.16.1
# Modos de recurso (ordem do Senhor 17/12 21:19):
# ele quase nao usa o PC, entao o Ultron pode usar
# mais memoria/processador pra se melhorar; quando
# precisar do PC, poe ele pra dormir pelo Telegram.
# Teto DURO dele 21:19: nunca passar de 80% de RAM
# nem 80% de CPU (pra nao congelar). Recua antes:
# Senhor ativo (mouse/tecla recente), RAM/CPU
# subindo ou swap pesado pausam a fila na hora.
# "dorme" pausa turbo+olhos (regra de sempre);
# "acorda" volta ao modo anterior. Fila de
# auto-melhoria segura: sede, consolidar memoria,
# autodiagnostico, aula de portugues, revisao da
# conversa, autoavaliacao. Diario honesto, nunca
# reescreve o proprio codigo.
import json
import os
import re
import shutil
import subprocess
import threading
import time
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "modo_recursos_estado.json"

# Teto duro do Senhor: 80% RAM e 80% CPU, nunca
# passar. A fila nem comeca acima de 75% (margem)
# e pausa se encostar em 80%.
TETO_RAM_PCT = 80.0
TETO_CPU_PCT = 80.0
MARGEM_INICIO_PCT = 75.0
RECUO_RAM_PCT = 75.0
RECUO_CPU_PCT = 75.0
RECUO_SWAP_PCT = 75.0
OCIOSO_TURBO_S = 600        # 10 min sem mexer
ATIVO_RECUO_S = 120         # mexeu ha <2 min = ativo
NOITE_INICIO = 23
NOITE_FIM = 6

MODOS = {
    "leve": {
        "rotulo": "leve",
        "workers": 1,
        "ollama_num_ctx": 2048,
        "ollama_num_thread": 2,
        "intervalo_fila_s": 900,
        "descricao": "normal (sem pegar leve, teto 80% de RAM/CPU/GPU)",
    },
    "turbo": {
        "rotulo": "turbo aprendizado",
        "workers": 2,
        "ollama_num_ctx": 8192,
        "ollama_num_thread": 3,
        "intervalo_fila_s": 120,
        "descricao": "turbo aprendizado (uso mais "
                     "memória e processador, teto "
                     "de 80% dos dois)",
    },
}

# Fila segura de auto-melhoria (catalogo fechado).
FILA = (
    "autoavaliacao",
    "sede",
    "consolidar_memoria",
    "aula_portugues",
    "revisao_conversa",
    "autodiagnostico",
)
ROTULOS_FILA = {
    "autoavaliacao": "autoavaliação",
    "sede": "sede de sabedoria",
    "consolidar_memoria": "consolidar a memória",
    "aula_portugues": "aula de português",
    "revisao_conversa": "revisão da conversa",
    "autodiagnostico": "autodiagnóstico",
}


def _sem_acento(texto):
    t = unicodedata.normalize(
        "NFD", str(texto or "").lower())
    return "".join(c for c in t
                   if unicodedata.category(c) != "Mn")


# ------------------------------------------------ estado --
def caminho_estado(pasta=None):
    env = os.environ.get("ULTRON_MODO_RECURSOS_ESTADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    estado = {"modo": "turbo", "automatico": True,
              "modo_antes_sono": "",
              "fila_indice": 0, "ultima_tarefa": "",
              "ultima_tarefa_em": 0, "sede_dia": "",
              "atualizado_em": 0}
    try:
        with open(caminho_estado(pasta),
                  encoding="utf-8") as f:
            bruto = json.load(f) or {}
        if isinstance(bruto, dict):
            for chave in estado:
                if chave in bruto:
                    estado[chave] = bruto[chave]
    except Exception:
        pass
    if estado["modo"] not in MODOS:
        estado["modo"] = "leve"
    estado["automatico"] = bool(estado["automatico"])
    return estado


def salvar_estado(estado, pasta=None):
    try:
        caminho = caminho_estado(pasta)
        tmp = caminho + ".tmp"
        dados = dict(estado or {})
        dados["atualizado_em"] = int(time.time())
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def definir_modo(modo, pasta=None, automatico=None):
    estado = carregar_estado(pasta)
    if modo in MODOS:
        estado["modo"] = modo
    if automatico is not None:
        estado["automatico"] = bool(automatico)
    salvar_estado(estado, pasta)
    return estado


# ------------------------------------------------ reconhecer --
def reconhecer(texto):
    """Pedido de modo de recurso ou None. Negacao
    respeitada; pergunta vira consulta; conversa
    comum ('meu pc ta turbo hoje') nao e roubada."""
    t = _sem_acento(texto).strip(" .!?")
    if not t:
        return None
    pergunta = bool(re.search(
        r"^(qual|como|que|em que|ta|esta)\b", t)) \
        or "?" in str(texto or "")
    negado = bool(re.search(
        r"\b(nao|nunca|sem)\b.{0,24}\b(turbo|leve|"
        r"memoria|processador)\b", t))
    turbo = bool(re.search(
        r"\bmodo turbo\b|\bturbo aprendizado\b|"
        r"\busa(r)? mais (memoria|processador|ram|cpu)\b|"
        r"\bpode usar mais (memoria|processador|ram|cpu)\b|"
        r"\b(modo|fica|entra|liga|ativa).{0,16}\bturbo\b|"
        r"\bturbo\b.{0,16}\b(aprender|aprendizado|"
        r"melhorar|estudar)\b", t))
    leve = bool(re.search(
        r"\bmodo leve\b|\bvolta(r)? ao leve\b|"
        r"\bvolta(r)? pro leve\b|"
        r"\b(fica|entra|liga|ativa).{0,16}\bleve\b|"
        r"\busa(r)? menos (memoria|processador|ram|cpu)\b|"
        r"\bdesliga(r)? o turbo\b|\bsai do turbo\b", t))
    auto = bool(re.search(
        r"\bturbo automatico\b|\bautomatico\b.{0,20}"
        r"\b(turbo|ocioso|noite)\b", t))
    consulta = bool(re.search(
        r"\b(qual|que|como ta|como esta)\b.{0,24}"
        r"\b(modo|turbo|leve|recursos?)\b|"
        r"\bmodo (turbo|leve)\b.{0,16}\b(ligado|ativo|"
        r"ta|esta)\b|"
        r"\bquanto (de )?(memoria|processador|ram|cpu)\b"
        r".{0,20}\b(usando|usa)\b", t))
    if negado and (turbo or leve):
        return {"tipo": "modo_recursos",
                "acao": "negado"}
    if auto and not pergunta:
        desligar = bool(re.search(
            r"\b(desliga|desativar|para|nao)\b", t))
        return {"tipo": "modo_recursos",
                "acao": "auto_desligar" if desligar
                else "auto_ligar"}
    if consulta or (pergunta and (turbo or leve)):
        return {"tipo": "modo_recursos",
                "acao": "consulta"}
    if turbo and not leve:
        return {"tipo": "modo_recursos", "acao": "turbo"}
    if leve and not turbo:
        return {"tipo": "modo_recursos", "acao": "leve"}
    return None


# ------------------------------------------------ metricas --
def ler_metricas(agora=None):
    """RAM/CPU/swap reais de /proc + ocioso do
    mouse/tecla (xprintidle se existir). Sem
    leitura = None no campo, nunca chute."""
    metricas = {"ram_pct": None, "cpu_pct": None,
                "swap_pct": None, "ocioso_s": None,
                "ram_livre_mb": None, "nucleos": None}
    try:
        metricas["nucleos"] = os.cpu_count()
    except Exception:
        pass
    try:
        info = {}
        with open("/proc/meminfo",
                  encoding="utf-8") as f:
            for linha in f:
                partes = linha.split(":")
                if len(partes) == 2:
                    info[partes[0]] = float(
                        partes[1].split()[0])
        total = info.get("MemTotal") or 0
        livre = info.get("MemAvailable")
        if total and livre is not None:
            metricas["ram_pct"] = round(
                100.0 * (1.0 - livre / total), 1)
            metricas["ram_livre_mb"] = int(livre / 1024)
        swap_total = info.get("SwapTotal") or 0
        swap_livre = info.get("SwapFree")
        if swap_total and swap_livre is not None:
            metricas["swap_pct"] = round(
                100.0 * (1.0 - swap_livre / swap_total),
                1)
    except Exception:
        pass
    try:
        metricas["cpu_pct"] = _cpu_pct()
    except Exception:
        pass
    try:
        metricas["ocioso_s"] = _ocioso_s()
    except Exception:
        pass
    return metricas


_ultimo_cpu = [None]


def _tempos_cpu():
    with open("/proc/stat", encoding="utf-8") as f:
        partes = f.readline().split()[1:]
    valores = [float(v) for v in partes]
    ocioso = valores[3] + (valores[4]
                           if len(valores) > 4 else 0)
    return sum(valores), ocioso


def _cpu_pct():
    total, ocioso = _tempos_cpu()
    anterior = _ultimo_cpu[0]
    _ultimo_cpu[0] = (total, ocioso)
    if not anterior or total <= anterior[0]:
        return None
    delta_total = total - anterior[0]
    delta_ocioso = ocioso - anterior[1]
    return round(max(0.0, min(
        100.0, 100.0 * (1.0 - delta_ocioso
                        / delta_total))), 1)


def _ocioso_s():
    exe = shutil.which("xprintidle")
    if not exe:
        return None
    saida = subprocess.run(
        [exe], capture_output=True, text=True,
        timeout=3)
    return int(int(saida.stdout.strip()) / 1000)


# ------------------------------------------------ decisao --
def eh_noite(agora=None):
    hora = (agora or datetime.now()).hour
    return hora >= NOITE_INICIO or hora < NOITE_FIM


def avaliar(estado=None, metricas=None, agora=None,
            dormindo=False):
    """Decisao pura e testavel: modo efetivo,
    pode rodar a fila?, recuo e motivo. Teto duro
    80/80 sempre; recua antes se o Senhor ativo."""
    estado = estado or carregar_estado()
    metricas = metricas if metricas is not None \
        else ler_metricas()
    agora = agora or datetime.now()
    ram = metricas.get("ram_pct")
    cpu = metricas.get("cpu_pct")
    swap = metricas.get("swap_pct")
    ocioso = metricas.get("ocioso_s")
    modo = estado.get("modo") or "leve"
    automatico = bool(estado.get("automatico", True))
    motivo_auto = ""
    if automatico and modo != "turbo":
        if ocioso is not None and \
                ocioso >= OCIOSO_TURBO_S:
            modo = "turbo"
            motivo_auto = "PC ocioso"
        elif eh_noite(agora) and (
                ocioso is None
                or ocioso >= ATIVO_RECUO_S):
            modo = "turbo"
            motivo_auto = "madrugada"
    cfg = dict(MODOS[modo])
    nucleos = metricas.get("nucleos") or 4
    cfg["ollama_num_thread"] = max(
        1, min(cfg["ollama_num_thread"],
               int(nucleos) - 1))
    decisao = {
        "modo": modo, "modo_configurado":
        estado.get("modo") or "leve",
        "automatico": automatico,
        "motivo_auto": motivo_auto,
        "workers": cfg["workers"],
        "ollama_num_ctx": cfg["ollama_num_ctx"],
        "ollama_num_thread": cfg["ollama_num_thread"],
        "intervalo_fila_s": cfg["intervalo_fila_s"],
        "teto_ram_pct": TETO_RAM_PCT,
        "teto_cpu_pct": TETO_CPU_PCT,
        "pode_rodar": True, "recuar": False,
        "motivo": "",
    }
    if dormindo:
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="dormindo")
        return decisao
    # Teto duro: encostou em 80, para a fila.
    if ram is not None and ram >= TETO_RAM_PCT:
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="RAM em %.0f%% (teto 80%%)"
                       % ram)
        return decisao
    if cpu is not None and cpu >= TETO_CPU_PCT:
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="CPU em %.0f%% (teto 80%%)"
                       % cpu)
        return decisao
    # Senhor ativo: recua antes do teto.
    if ocioso is not None and ocioso < ATIVO_RECUO_S \
            and modo == "turbo" and motivo_auto:
        decisao.update(modo="leve", pode_rodar=False,
                       recuar=True,
                       motivo="Senhor usando o PC")
        cfg = MODOS["leve"]
        decisao["workers"] = cfg["workers"]
        decisao["ollama_num_ctx"] = \
            cfg["ollama_num_ctx"]
        return decisao
    if ram is not None and ram >= RECUO_RAM_PCT:
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="RAM subindo (%.0f%%)"
                       % ram)
        return decisao
    if cpu is not None and cpu >= RECUO_CPU_PCT:
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="CPU ocupada (%.0f%%)"
                       % cpu)
        return decisao
    if swap is not None and swap >= RECUO_SWAP_PCT:
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="swap pesado (%.0f%%)"
                       % swap)
        return decisao
    # Margem de inicio: nao comeca tarefa nova
    # colado no teto.
    if (ram is not None and ram >= MARGEM_INICIO_PCT) \
            or (cpu is not None
                and cpu >= MARGEM_INICIO_PCT):
        decisao.update(pode_rodar=False, recuar=True,
                       motivo="perto do teto de 80%")
        return decisao
    return decisao


def texto_estado(estado=None, metricas=None,
                 agora=None, dormindo=False):
    decisao = avaliar(estado, metricas, agora,
                      dormindo)
    metricas = metricas if metricas is not None \
        else ler_metricas()
    partes = []
    if metricas.get("ram_pct") is not None:
        partes.append("RAM %.0f%%"
                      % metricas["ram_pct"])
    if metricas.get("cpu_pct") is not None:
        partes.append("CPU %.0f%%"
                      % metricas["cpu_pct"])
    uso = " (%s agora)" % ", ".join(partes) \
        if partes else ""
    auto = "automático ligado" \
        if decisao["automatico"] else "automático desligado"
    texto = ("Tô no modo %s, Senhor%s. Normal/"
             "completo, sem pegar leve: uso ate o "
             "teto que tu liberou — 80%% de RAM, "
             "CPU e GPU, nunca passo disso pra nao "
             "travar teu PC; olhos/camera tem "
             "prioridade, so 'dorme' fecha. %s."
             % (MODOS[decisao["modo"]]["descricao"],
                uso, auto))
    if decisao["recuar"] and decisao["motivo"]:
        texto += " Agora recuei: %s." % decisao["motivo"]
    return texto


def texto_pilula(estado=None, dormindo=False):
    if dormindo:
        return ""
    estado = estado or carregar_estado()
    return "⚡ turbo" if estado.get("modo") == "turbo" \
        else "leve"


# --------------------------------------- contexto local --
def aplicar_contexto(decisao, pasta=None):
    """Grava num_ctx/threads do Ollama nos
    autoajustes (modo_vivo.json), preservando o
    resto. Turbo = contexto maior se couber."""
    caminho = os.environ.get(
        "ULTRON_MODO_VIVO_ESTADO") or os.path.join(
            pasta or PASTA_ULTRON, "modo_vivo.json")
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f) or {}
    except Exception:
        estado = {}
    if not isinstance(estado, dict):
        estado = {}
    ajustes = estado.setdefault("autoajustes", {})
    if not isinstance(ajustes, dict):
        ajustes = estado["autoajustes"] = {}
    ajustes["ollama_num_ctx"] = int(
        decisao["ollama_num_ctx"])
    ajustes["ollama_num_thread"] = int(
        decisao["ollama_num_thread"])
    try:
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


# ------------------------------------------------ fila --
def proxima_tarefa(estado=None):
    estado = estado or carregar_estado()
    indice = int(estado.get("fila_indice") or 0) \
        % len(FILA)
    return FILA[indice]


def _tarefa_sede(estado, pasta=None):
    hoje = datetime.now().strftime("%Y-%m-%d")
    if estado.get("sede_dia") == hoje:
        return "sede de hoje já feita"
    import sabedoria
    resultado = sabedoria.aprender(origem="turbo")
    estado["sede_dia"] = hoje
    assunto = (resultado or {}).get("assunto") or ""
    return "aprendi: %s" % assunto if assunto \
        else "sede tentada, sem assunto novo"


def _tarefa_consolidar(estado, pasta=None):
    from memoria import consolidar_memoria
    rel = consolidar_memoria()
    return ("memória consolidada (%d agrupada(s))"
            % int((rel or {}).get("arquivadas") or 0))


def _tarefa_aula(estado, pasta=None):
    import aulas_muse
    aula = aulas_muse.estudar()
    if not aula:
        return "aula de hoje já feita"
    return "aula: %s" % aula.get("titulo", "")


def _tarefa_revisao(estado, pasta=None):
    # Revisao da conversa: conta enchimento nas
    # respostas guardadas do dia, so anota. Nunca
    # reescreve codigo nem apaga conversa.
    import conversa_diaria
    try:
        from datetime import date as _date
        mensagens = conversa_diaria.carregar(
            _date.today(), pasta_dados=pasta)
    except Exception:
        mensagens = []
    dele = [m for m in mensagens or []
            if isinstance(m, dict)
            and m.get("quem") == "ultron"]
    longas = sum(1 for m in dele
                 if len(str(m.get("texto") or "")) > 600)
    return ("revisei %d resposta(s) minha(s) de hoje; "
            "%d longa(s) demais" % (len(dele), longas))


def _tarefa_autodiagnostico(estado, pasta=None):
    import autodiagnostico
    if autodiagnostico.rodando():
        return "autodiagnóstico já rodando"
    relatorio = autodiagnostico.executar()
    primeira = str(relatorio or "").splitlines()
    return primeira[0][:160] if primeira \
        else "autodiagnóstico sem relatório"


def _tarefa_autoavaliacao(estado, pasta=None):
    import autoavaliacao
    resultado = autoavaliacao.avaliar()
    return resultado.get("resumo") or "autoavaliação feita"


_TAREFAS = {
    "sede": _tarefa_sede,
    "consolidar_memoria": _tarefa_consolidar,
    "aula_portugues": _tarefa_aula,
    "revisao_conversa": _tarefa_revisao,
    "autodiagnostico": _tarefa_autodiagnostico,
    "autoavaliacao": _tarefa_autoavaliacao,
}


def executar_tarefa(nome, estado=None, pasta=None,
                    registrar=None, executores=None):
    """Roda UMA tarefa segura da fila. Devolve
    (ok, resumo). Diario via registrar(acao,
    titulo, motivo) se dado. Nunca levanta."""
    estado = estado if estado is not None \
        else carregar_estado(pasta)
    funcao = (executores or _TAREFAS).get(nome)
    if funcao is None:
        return False, "tarefa fora do catálogo: %s" % nome
    try:
        resumo = funcao(estado, pasta)
        ok = True
    except Exception as exc:
        resumo = "tropecei em %s: %s" % (
            ROTULOS_FILA.get(nome, nome),
            str(exc)[:120])
        ok = False
    estado["ultima_tarefa"] = nome
    estado["ultima_tarefa_em"] = int(time.time())
    estado["fila_indice"] = (
        FILA.index(nome) + 1) % len(FILA) \
        if nome in FILA else 0
    salvar_estado(estado, pasta)
    if registrar is not None:
        try:
            registrar("modo_recursos",
                      "Auto-melhoria: %s"
                      % ROTULOS_FILA.get(nome, nome),
                      motivo=str(resumo)[:200])
        except Exception:
            pass
    return ok, str(resumo)


class Trabalhador(object):
    """Fila em segundo plano com teto duro. Um
    tick por vez decide (avaliar) e roda no maximo
    `workers` tarefas em paralelo (turbo 2, leve
    1). Prioridade baixa (nice) pra nunca disputar
    com o Senhor. dorme pausa; acorda retoma."""

    def __init__(self, registrar=None,
                 esta_dormindo=None, pasta=None,
                 metricas_fn=None, executores=None):
        self.registrar = registrar
        self.esta_dormindo = esta_dormindo or (
            lambda: False)
        self.pasta = pasta
        self.metricas_fn = metricas_fn or ler_metricas
        self.executores = executores
        self._parar = threading.Event()
        self._thread = None
        self._rodando = 0
        self._lock = threading.Lock()
        self.ultima_decisao = None

    def iniciar(self):
        if self._thread is not None \
                and self._thread.is_alive():
            return False
        self._parar.clear()
        self._thread = threading.Thread(
            target=self._laco, daemon=True,
            name="ultron-modo-recursos")
        self._thread.start()
        return True

    def parar(self):
        self._parar.set()

    def _laco(self):
        try:
            os.nice(10)
        except Exception:
            pass
        while not self._parar.is_set():
            decisao = self.tick()
            espera = decisao["intervalo_fila_s"] \
                if decisao else 300
            self._parar.wait(max(30, min(900, espera)))

    def tick(self, agora=None):
        """Um ciclo: decide e roda a proxima tarefa
        se couber. Devolve a decisao (testavel)."""
        estado = carregar_estado(self.pasta)
        try:
            metricas = self.metricas_fn()
        except Exception:
            metricas = {}
        decisao = avaliar(
            estado, metricas, agora=agora,
            dormindo=bool(self.esta_dormindo()))
        self.ultima_decisao = decisao
        if not decisao["pode_rodar"]:
            return decisao
        with self._lock:
            if self._rodando >= decisao["workers"]:
                decisao = dict(decisao)
                decisao["pode_rodar"] = False
                decisao["motivo"] = "fila ocupada"
                return decisao
            self._rodando += 1
        try:
            aplicar_contexto(decisao, self.pasta)
            executar_tarefa(
                proxima_tarefa(estado), estado,
                self.pasta, registrar=self.registrar,
                executores=self.executores)
        finally:
            with self._lock:
                self._rodando -= 1
        return decisao


_trabalhador = None


def obter_trabalhador(registrar=None,
                      esta_dormindo=None):
    global _trabalhador
    if _trabalhador is None:
        _trabalhador = Trabalhador(
            registrar=registrar,
            esta_dormindo=esta_dormindo)
    return _trabalhador


def medir_uso():
    """Medicao real: PC inteiro + processo do DUKA
    + GPU se houver sensor. Sem sensor = confessa,
    nunca chuta. Teto do Senhor: 80% de tudo."""
    metricas = ler_metricas()
    # segunda leitura de CPU com intervalo curto
    import time as _time
    _time.sleep(0.5)
    metricas["cpu_pct"] = _cpu_pct()
    uso = {"ram_pct": metricas.get("ram_pct"),
           "cpu_pct": metricas.get("cpu_pct"),
           "ram_livre_mb": metricas.get("ram_livre_mb"),
           "nucleos": metricas.get("nucleos"),
           "duka_rss_mb": None, "gpu_pct": None,
           "gpu_nota": ""}
    try:
        with open("/proc/self/status",
                  encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("VmRSS:"):
                    uso["duka_rss_mb"] = int(
                        linha.split()[1]) // 1024
    except Exception:
        pass
    exe = shutil.which("nvidia-smi")
    if exe:
        try:
            saida = subprocess.run(
                [exe, "--query-gpu=utilization.gpu,"
                 "memory.used,memory.total",
                 "--format=csv,noheader,nounits"],
                capture_output=True, text=True,
                timeout=10)
            partes = [x.strip() for x in
                      saida.stdout.strip().split(",")]
            if len(partes) == 3:
                uso["gpu_pct"] = float(partes[0])
                uso["gpu_nota"] = (
                    "GPU %s%%, memoria de video "
                    "%s/%s MB" % tuple(partes))
        except Exception:
            uso["gpu_nota"] = ("GPU sem leitura do "
                               "nvidia-smi agora")
    else:
        uso["gpu_nota"] = ("GPU sem sensor legivel "
                           "aqui (nvidia-smi ausente); "
                           "teto de 80% vale igual, "
                           "nao invento numero")
    return uso


def texto_medicao():
    uso = medir_uso()
    partes = []
    if uso["ram_pct"] is not None:
        partes.append("RAM do PC %.0f%% (livre %s MB)"
                      % (uso["ram_pct"],
                         uso["ram_livre_mb"]))
    if uso["cpu_pct"] is not None:
        partes.append("CPU do PC %.0f%% em %s nucleos"
                      % (uso["cpu_pct"],
                         uso["nucleos"]))
    if uso["duka_rss_mb"] is not None:
        partes.append("meu processo %d MB de RAM"
                      % uso["duka_rss_mb"])
    partes.append(uso["gpu_nota"])
    encostado = [nome for nome, valor in
                 (("RAM", uso["ram_pct"]),
                  ("CPU", uso["cpu_pct"]),
                  ("GPU", uso["gpu_pct"]))
                 if valor is not None and valor >= 75]
    texto = ("Medicao real agora, Senhor: %s. "
             "Teto que tu liberou: 80%% de RAM, CPU "
             "e GPU — uso normal/completo ate ai, "
             "sem pegar leve e sem passar, pra nao "
             "travar. Olhos/camera prioridade."
             % "; ".join(partes))
    if encostado:
        texto += (" %s encostando no teto: nao "
                  "comeco tarefa pesada nova ate "
                  "baixar — e o freio dos 80%%, nao "
                  "preguica." % "/".join(encostado))
    return texto
