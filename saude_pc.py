# saude_pc.py — Ultron v7.1.8
# "Como ta meu PC?" com nota simples e numeros reais:
# processador, memoria, disco e temperatura QUANDO houver
# leitura de verdade (sensores_pc). Sem leitura, diz "sem
# leitura" — numero inventado aqui e proibido. A nota e uma
# conta aberta sobre os numeros mostrados, nao um chute.
# Otimizar continua sendo o catalogo seguro de otimizar_pc.py
# (medido antes/depois); aqui so a oferta honesta.
# Sem Qt: quem apresenta e a Conversa/Telegram.
import os
import re
import shutil
import unicodedata


def _sem_acento(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in texto
                   if not unicodedata.combining(c))


def reconhecer(texto):
    """Pedido de saude do PC, ou None. Paraflases e typo
    leve ("como ta meu pc", "saude do computador", "meu pc
    ta bem?", "nota do pc"). "otimiza o pc" NAO entra aqui:
    e o comando de otimizar que ja existe."""
    t = re.sub(r"\s+", " ", _sem_acento(texto).lower()).strip(
        " .!?")
    if not t or "otimiz" in t:
        return None
    padroes = (
        r"\bcomo (ta|esta|anda)\b.*\b(meu pc|o pc|pc|"
        r"computador|maquina)\b",
        r"\b(saude|estado|nota)\b.*\b(pc|computador|"
        r"maquina)\b",
        r"\b(meu pc|o pc|computador)\b.*\b(ta|esta) bem\b",
        r"\bquanta?\b.*\b(memoria ram|ram|cpu|processador|"
        r"disco|temperatura)\b",
        r"\btemperatura\b.*\b(pc|processador|cpu)\b",
    )
    if any(re.search(p, t) for p in padroes):
        return {"tipo": "saude_pc"}
    return None


def _cpu_pct(raiz_proc="/proc", dormir=None):
    """Uso de CPU de /proc/stat (duas leituras). None sem
    leitura — nunca 0 fingindo medicao."""
    import time
    dormir = dormir or time.sleep

    def tempos():
        with open(os.path.join(raiz_proc, "stat"),
                  encoding="utf-8") as f:
            partes = f.readline().split()
        valores = [int(x) for x in partes[1:]]
        return sum(valores), valores[3] + (
            valores[4] if len(valores) > 4 else 0)

    try:
        total1, ocioso1 = tempos()
        dormir(0.2)
        total2, ocioso2 = tempos()
    except Exception:
        return None
    delta = total2 - total1
    if delta <= 0:
        return None
    uso = 100.0 * (1.0 - (ocioso2 - ocioso1) / delta)
    return max(0.0, min(100.0, uso))


def _memoria(raiz_proc="/proc"):
    """(uso %, usada GB, total GB) de /proc/meminfo, ou
    (None, None, None) sem leitura."""
    total = disponivel = None
    try:
        with open(os.path.join(raiz_proc, "meminfo"),
                  encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    total = int(linha.split()[1])
                elif linha.startswith("MemAvailable:"):
                    disponivel = int(linha.split()[1])
    except Exception:
        return None, None, None
    if not total:
        return None, None, None
    usada = total - (disponivel or 0)
    gb = 1024.0 * 1024.0
    return 100.0 * usada / total, usada / gb, total / gb


def _disco(caminho=None):
    """(uso %, livre GB, total GB) ou (None, None, None)."""
    try:
        total, usado, livre = shutil.disk_usage(
            caminho or os.path.expanduser("~"))
    except Exception:
        return None, None, None
    if not total:
        return None, None, None
    gb = 1024.0 ** 3
    return 100.0 * usado / total, livre / gb, total / gb


def _temperaturas():
    """{'cpu': C|None, 'gpu': C|None} pelos sensores que ja
    existem. Sem sensor = None, dito como sem leitura."""
    # So hwmon (barato, sem subprocesso): ler_temperaturas()
    # tambem tenta smartctl pro disco, peso que a Conversa
    # nao precisa pagar.
    try:
        import sensores_pc
        cpu, _fonte = sensores_pc.ler_temp_cpu()
        gpu, _fonte = sensores_pc.ler_temp_gpu_hwmon()
    except Exception:
        return {"cpu": None, "gpu": None}
    return {"cpu": float(cpu) if cpu is not None else None,
            "gpu": float(gpu) if gpu is not None else None}


def coletar(leituras=None):
    """Foto real do PC. leituras injeta numeros falsos no
    teste (dict com cpu_pct/mem_pct/mem_usada_gb/
    mem_total_gb/disco_pct/disco_livre_gb/temp_cpu/temp_gpu;
    None = sem leitura)."""
    if leituras is not None:
        return dict(leituras)
    cpu = _cpu_pct()
    mem_pct, mem_usada, mem_total = _memoria()
    disco_pct, disco_livre, disco_total = _disco()
    temps = _temperaturas()
    return {"cpu_pct": cpu, "mem_pct": mem_pct,
            "mem_usada_gb": mem_usada, "mem_total_gb": mem_total,
            "disco_pct": disco_pct,
            "disco_livre_gb": disco_livre,
            "disco_total_gb": disco_total,
            "temp_cpu": temps.get("cpu"),
            "temp_gpu": temps.get("gpu")}


def nota(dados):
    """Nota 0-10 aberta: comeca em 10 e desconta pelo que
    os numeros mostram. Sem nenhum numero, nota None (sem
    leitura nao vira nota inventada). Devolve (nota,
    descontos=[textos])."""
    descontos = []
    pontos = 10.0
    algum = False

    def num(chave):
        valor = (dados or {}).get(chave)
        try:
            return float(valor) if valor is not None else None
        except Exception:
            return None

    cpu, mem, disco = num("cpu_pct"), num("mem_pct"), \
        num("disco_pct")
    temp = num("temp_cpu")
    if cpu is not None:
        algum = True
        if cpu >= 90:
            pontos -= 3
            descontos.append("processador no talo")
        elif cpu >= 70:
            pontos -= 1.5
            descontos.append("processador trabalhando firme")
        elif cpu >= 50:
            pontos -= 0.5
    if mem is not None:
        algum = True
        if mem >= 92:
            pontos -= 3
            descontos.append("memória quase cheia")
        elif mem >= 80:
            pontos -= 1.5
            descontos.append("memória bem ocupada")
        elif mem >= 65:
            pontos -= 0.5
    if disco is not None:
        algum = True
        if disco >= 92:
            pontos -= 2.5
            descontos.append("disco quase cheio")
        elif disco >= 85:
            pontos -= 1.5
            descontos.append("disco enchendo")
        elif disco >= 75:
            pontos -= 0.5
    if temp is not None:
        algum = True
        if temp >= 90:
            pontos -= 2.5
            descontos.append("processador quente")
        elif temp >= 80:
            pontos -= 1
            descontos.append("processador esquentando")
    if not algum:
        return None, []
    return max(0.0, min(10.0, pontos)), descontos


def _fmt(valor, casas=0):
    return ("%.*f" % (casas, float(valor))).replace(".", ",")


def texto_saude(dados=None, nome_dono="Carlos"):
    """Resposta pronta: nota + numeros reais + oferta de
    otimizar seguro (3 opcoes, escolha indicada, como o
    Carlos gosta)."""
    dados = coletar() if dados is None else dados
    valor_nota, descontos = nota(dados)
    if valor_nota is None:
        return ("Não consegui ler seu PC agora, %s — sem "
                "leitura de processador, memória e disco, "
                "não vou inventar número nem nota. Tenta de "
                "novo daqui a pouco." % nome_dono)
    if valor_nota >= 8.5:
        veredito = "tá saudável"
    elif valor_nota >= 6.5:
        veredito = "tá bem, com um olho aberto"
    elif valor_nota >= 4.5:
        veredito = "tá pedindo cuidado"
    else:
        veredito = "tá sofrendo, merece atenção"
    linhas = ["Seu PC %s, %s: nota %s de 10."
              % (veredito, nome_dono, _fmt(valor_nota, 1))]

    def num(chave):
        valor = dados.get(chave)
        try:
            return float(valor) if valor is not None else None
        except Exception:
            return None

    cpu, mem, disco = num("cpu_pct"), num("mem_pct"), \
        num("disco_pct")
    linhas.append("• Processador: %s" % (
        _fmt(cpu) + "% de uso" if cpu is not None
        else "sem leitura agora"))
    if mem is not None and num("mem_total_gb"):
        linhas.append("• Memória: %s%% (%s de %s GB)" % (
            _fmt(mem), _fmt(num("mem_usada_gb") or 0, 1),
            _fmt(num("mem_total_gb"), 1)))
    else:
        linhas.append("• Memória: %s" % (
            _fmt(mem) + "%" if mem is not None
            else "sem leitura agora"))
    if disco is not None and num("disco_livre_gb") is not None:
        linhas.append("• Disco: %s%% cheio, %s GB livres" % (
            _fmt(disco), _fmt(num("disco_livre_gb"), 1)))
    else:
        linhas.append("• Disco: %s" % (
            _fmt(disco) + "% cheio" if disco is not None
            else "sem leitura agora"))
    temp_cpu, temp_gpu = num("temp_cpu"), num("temp_gpu")
    if temp_cpu is not None or temp_gpu is not None:
        partes = []
        if temp_cpu is not None:
            partes.append("processador a %s °C" % _fmt(temp_cpu))
        if temp_gpu is not None:
            partes.append("placa de vídeo a %s °C"
                          % _fmt(temp_gpu))
        linhas.append("• Temperatura: " + ", ".join(partes))
    else:
        linhas.append("• Temperatura: sem leitura de sensor "
                      "neste PC — não chuto número")
    if descontos:
        linhas.append("Descontei na nota por: %s."
                      % ", ".join(descontos))
    linhas.append(
        "Quer que eu cuide? 3 opções: 1) 'otimiza o pc' — "
        "limpeza segura do meu catálogo, medida antes/depois "
        "com números (minha escolha se a nota tá abaixo de "
        "8); 2) 'o que você pode otimizar' — mostro o "
        "catálogo antes de mexer; 3) deixar como tá, se tá "
        "rodando liso pra você.")
    return "\n".join(linhas)
