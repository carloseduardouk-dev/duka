# autodiagnostico.py — Ultron v7.15.6
# v7.15.6: conserto do travamento real de
# 2026-12-17 13:20 (so a frase de espera, relatorio
# nunca chegou; 13:42 repetiu a frase). Causa: as
# areas rodavam em sequencia SEM prazo — casa sem
# responder (sonda+reparo repetindo rede), olhos
# (fuser/lsof por aparelho) e hardware somavam sem
# teto, e a entrega saia da thread direto pra tela.
# Agora: areas em paralelo, prazo proprio por area,
# relatorio SEMPRE chega confessando quem estourou,
# e perguntar no meio devolve o parcial real.
# v7.15.5: area 'ultron' — ele mesmo procurando
# bugs proprios (sintaxe dos modulos centrais,
# processos duplicados, erros de hoje, rotas
# de amostra) junto do diagnostico do PC.
# Bug real 2026-12-17: ordem longa da Muse so
# registrava orientacao e comando curto relatou
# so a casa pedindo sim. Regra do Senhor desde o
# inicio: se nao for se autodestruir, conserto
# seguro NAO precisa de sim. Aqui: diagnostico
# das 5 areas (hardware, software, casa, olhos,
# cerebro), relata as 5 sempre, conserta o
# seguro sozinho e confessa o pendente. Sim so
# pra gastar, apagar de vez, mensagem a outra
# pessoa, mexer no SO ou irreversivel. Cerebro
# morto/chave recusada nunca bloqueia nem vira
# pedido de chave: confessa curto e segue local.
import re
import threading
import time
import unicodedata

AREAS = ("ultron", "hardware", "software",
         "casa", "olhos", "cerebro")
ROTULOS = {"ultron": "Eu (Ultron)",
           "hardware": "Hardware",
           "software": "Software", "casa": "Casa",
           "olhos": "Olhos", "cerebro": "Cérebro"}
# Prazo proprio por area (sonda + conserto seguro
# juntos). Estourou: entra no relatorio como "nao
# respondeu em X s" e NUNCA trava o conjunto.
PRAZOS_S = {"ultron": 8, "hardware": 15,
            "software": 8, "casa": 25,
            "olhos": 15, "cerebro": 5}
# Estado da rodada atual/ultima, pra responder
# "cade o relatorio?" com o parcial real.
_trava_estado = threading.Lock()
_estado = {"rodando": False, "inicio": 0.0,
           "prazo_total": 0.0, "prontas": {},
           "senhor": True, "ultimo_relatorio": "",
           "terminou_em": 0.0}


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t.lower()).strip(
        " .,;:!?")


def reconhecer(texto):
    """Ordem de autodiagnostico/conserto, curta ou
    longa (inclusive dentro de orientacao MUSE:).
    Negacao e pergunta de catalogo nao executam."""
    t = _norm(texto)
    if not t:
        return None
    if reconhecer_pergunta(texto):
        return None
    if re.search(r"\b(nao|nunca|nem)\b.{0,25}\b"
                 r"(diagnost\w*|consert\w*|repar\w*|"
                 r"mexe|resolve)", t):
        return None
    if re.search(r"^(o que|como|quais|que)\b.{0,30}"
                 r"\b(diagnost\w*|consert\w*)\b", t) \
            and not re.search(
                r"\b(agora|resolve|conserta|relata)\b",
                t):
        return None
    auto = re.search(
        r"\b(auto ?diagnost\w*|se diagnostica|"
        r"diagnostica (tudo|voce|vc)|se conserta|"
        r"se repara|conserta (voce|vc|seus erros)|"
        r"procura\w* (de )?erro|em procura de erro|"
        r"verifica\w* (tudo|hardware e|por erros)|"
        r"diagnostica hardware)\b", t)
    areas = sum(1 for a in
                ("hardware", "software", "casa",
                 "olhos", "cerebro") if a in t)
    ordem = re.search(
        r"\b(diagnost\w*|consert\w*|repar\w*|"
        r"resolve\w*|arruma\w*)\b", t)
    if auto or (ordem and areas >= 2):
        return {"tipo": "autodiagnostico"}
    return None


def reconhecer_pergunta(texto):
    """'Cade o relatorio?' e parentes: pergunta pelo
    andamento, nao e ordem nova de diagnosticar."""
    t = _norm(texto)
    if not t:
        return False
    return bool(re.search(
        r"\b(cade|kd|terminou|acabou|ja foi|"
        r"e ai|como (ta|esta)|quanto falta)\b"
        r".{0,40}\b(relatorio|autodiagnost\w*|"
        r"diagnostico)\b", t) or re.search(
        r"\b(relatorio|autodiagnost\w*)\b.{0,25}"
        r"\b(cade|terminou|acabou|pronto)\b", t))


def _fmt_s(segundos):
    return ("%g" % round(float(segundos), 1)) \
        .replace(".", ",")


def _montar_relatorio(prontas, senhor, parcial=False):
    linhas = []
    for area in AREAS:
        frase = prontas.get(area) or \
            "não respondeu a tempo"
        linhas.append("- %s: %s" % (ROTULOS[area],
                                     frase))
    if parcial:
        cab = ("Relatório parcial, Senhor — "
               "o que já conferi:"
               if senhor else
               "ULTRON: relatório parcial, MUSE:")
    else:
        cab = ("Autodiagnóstico pronto, Senhor — "
               "conserto seguro eu faço sem sim:"
               if senhor else
               "Autodiagnóstico pronto, MUSE — "
               "conserto seguro sem sim:")
    return cab + "\n" + "\n".join(linhas)


def estado_parcial(senhor=True, agora=None):
    """Resposta real ao 'cade o relatorio?': areas
    prontas x pendentes; passou do prazo total,
    entrega o parcial na hora. None se nao ha
    rodada atual nem relatorio recente (30 min)."""
    agora = time.monotonic() if agora is None \
        else agora
    with _trava_estado:
        rodando = _estado["rodando"]
        inicio = _estado["inicio"]
        prazo = _estado["prazo_total"]
        prontas = dict(_estado["prontas"])
        ultimo = _estado["ultimo_relatorio"]
        terminou = _estado["terminou_em"]
    if rodando:
        passou = agora - inicio
        if passou >= prazo:
            return _montar_relatorio(
                prontas, senhor, parcial=True) + (
                "\nPassei do prazo de %s s, Senhor — "
                "entreguei o que tinha em vez de te "
                "deixar esperando." % _fmt_s(prazo)
                if senhor else
                "\nPrazo de %s s estourado; parcial "
                "entregue." % _fmt_s(prazo))
        feitas = [ROTULOS[a] for a in AREAS
                  if a in prontas]
        faltam = [ROTULOS[a] for a in AREAS
                  if a not in prontas]
        if senhor:
            return ("Tô nisso, Senhor: %d de %d "
                    "áreas prontas (%s). Faltam %s — "
                    "volto em até %s s com o "
                    "relatório, mesmo se alguma "
                    "travar." % (
                        len(feitas), len(AREAS),
                        ", ".join(feitas) or "nenhuma",
                        ", ".join(faltam),
                        _fmt_s(max(0.0,
                                   prazo - passou))))
        return ("ULTRON: autodiagnóstico rodando, "
                "MUSE: %d/%d prontas (%s); faltam "
                "%s; prazo %s s." % (
                    len(feitas), len(AREAS),
                    ", ".join(feitas) or "nenhuma",
                    ", ".join(faltam),
                    _fmt_s(prazo)))
    if ultimo and agora - terminou <= 1800:
        return ultimo
    return None


def rodando():
    with _trava_estado:
        return bool(_estado["rodando"])


# ---------------- sondas reais (leitura + reparo seguro)
def _sonda_hardware():
    import diagnostico_pc as _d
    dados = _d.coletar()
    partes = []
    if dados.get("cpu_pct") is not None:
        partes.append("CPU %.0f%%" % dados["cpu_pct"])
    if dados.get("mem_pct") is not None:
        partes.append("memória %.0f%%"
                      % dados["mem_pct"])
    if dados.get("disco_pct") is not None:
        partes.append("disco %.0f%% cheio"
                      % dados["disco_pct"])
    if not partes:
        return {"ok": False,
                "frase": "sem leitura agora"}
    pesado = (dados.get("disco_pct") or 0) >= 85 \
        or (dados.get("mem_pct") or 0) >= 90
    r = {"ok": not pesado, "frase": ", ".join(partes)}
    if pesado:
        def _reparo():
            res = _d.otimizar(confirmado=True)
            return str(res.get("texto") or
                       "otimização leve aplicada") \
                if isinstance(res, dict) else \
                "otimização leve aplicada"
        r["reparo"] = ("otimização leve reversível "
                       "(cache velho em quarentena)",
                       _reparo)
    return r


def _sonda_software():
    versao = ""
    try:
        import atualizador as _a
        versao = _a.versao_atual() or ""
    except Exception:
        pass
    erros = []
    try:
        import diagnostico_cerebros as _dc
        erros = _dc.erros_de_hoje()
    except Exception:
        pass
    frase = ("rodando %s" % versao) if versao \
        else "versão sem leitura"
    frase += ("; %d erro(s) anotado(s) hoje"
              % len(erros)) if erros else \
        "; sem erro anotado hoje"
    return {"ok": not erros, "frase": frase}


def _sonda_casa():
    import casa_rota as _cr
    diag = _cr.diagnosticar()
    if diag.get("ok"):
        return {"ok": True, "frase":
                "assistente respondeu, %d entidades"
                % diag.get("entidades", 0)}
    causa = diag.get("causa") or "não respondeu"
    r = {"ok": False, "frase":
         "não alcançou (%s); sigo tentando "
         "espaçado" % causa}

    def _reparo():
        de_novo = _cr.diagnosticar()
        if de_novo.get("ok"):
            return "reconectou na segunda tentativa"
        raise RuntimeError("casa segue sem responder")
    r["reparo"] = ("tentar reconectar", _reparo)
    return r


def _sonda_olhos():
    import camera_diag as _cd
    diag = _cd.diagnosticar()
    if not diag.get("dispositivos"):
        return {"ok": False, "frase":
                "nenhuma câmera reconhecida; religo "
                "sozinho quando ela voltar"}
    if diag.get("causa_curta"):
        return {"ok": False, "frase":
                diag["causa_curta"]}
    return {"ok": True, "frase": "câmera presente "
            "e legível, olhos ligados"}


def _sonda_cerebro():
    import socket
    ollama = False
    try:
        with socket.create_connection(
                ("127.0.0.1", 11434), timeout=1.5):
            ollama = True
    except Exception:
        pass
    if ollama:
        return {"ok": True, "frase":
                "cérebro local respondeu"}
    return {"ok": False, "frase":
            "local não respondeu agora; comando "
            "local segue sem cérebro e sem pedir "
            "chave"}


def _sonda_ultron():
    """Ele mesmo: bugs proprios sem executar codigo
    alheio — sintaxe, duplicados, erros, rotas."""
    import os, py_compile
    pasta = os.path.dirname(os.path.abspath(__file__))
    bugs = []
    for nome in ("entalho.py", "comandos.py",
                 "casa_ha.py", "autodiagnostico.py",
                 "tv_apps.py", "terminal_casa.py"):
        caminho = os.path.join(pasta, nome)
        if not os.path.exists(caminho):
            bugs.append("falta %s" % nome); continue
        try:
            py_compile.compile(caminho, doraise=True)
        except Exception:
            bugs.append("sintaxe quebrada em %s" % nome)
    duplicados = 0
    try:
        for pid in os.listdir("/proc"):
            if not pid.isdigit() or int(pid) == os.getpid():
                continue
            try:
                cmd = open("/proc/%s/cmdline" % pid,
                           "rb").read().decode(
                               "utf-8", "ignore")
            except Exception:
                continue
            if "entalho.py" in cmd:
                duplicados += 1
    except Exception:
        pass
    if duplicados:
        bugs.append("%d copia(s) duplicada(s) minha(s) "
                    "rodando" % duplicados)
    try:
        for amostra in ("se autodiagnostica e resolve",
                        "abre o instagram na tv do quarto"):
            if reconhecer(amostra) is None and \
                    "autodiagnost" in amostra:
                bugs.append("rota de autodiagnostico "
                            "nao reconhece a propria ordem")
    except Exception:
        bugs.append("teste de rota falhou")
    if bugs:
        return {"ok": False, "frase":
                "achei em mim: " + "; ".join(bugs[:4])}
    return {"ok": True, "frase":
            "me examinei: modulos centrais inteiros, "
            "sem copia duplicada, rotas respondendo"}


SONDAS_REAIS = {"ultron": _sonda_ultron, "hardware": _sonda_hardware,
                "software": _sonda_software,
                "casa": _sonda_casa,
                "olhos": _sonda_olhos,
                "cerebro": _sonda_cerebro}


def _rodar_area(area, sonda, prontas):
    """Sonda + conserto seguro de UMA area. Roda em
    thread propria; excecao vira frase honesta."""
    try:
        r = sonda() or {}
    except Exception:
        r = {"ok": False,
             "frase": "não consegui conferir agora"}
    frase = str(r.get("frase") or "sem leitura")
    reparo = r.get("reparo")
    if reparo and not r.get("ok"):
        nome, fn = reparo
        try:
            feito = fn()
            frase += "; consertei: %s" % (feito or nome)
        except Exception:
            frase += ("; tentei %s e não resolveu "
                      "ainda" % nome)
    with _trava_estado:
        prontas[area] = frase
        if _estado["rodando"]:
            _estado["prontas"][area] = frase


def executar(sondas=None, senhor=True, prazos=None):
    """6 areas em paralelo, prazo proprio por area,
    relatorio SEMPRE sai — area travada entra como
    'nao respondeu em X s', nunca silencio."""
    sondas = sondas or SONDAS_REAIS
    prazos = dict(PRAZOS_S, **(prazos or {}))
    prazo_total = max(prazos[a] for a in AREAS)
    prontas = {}
    with _trava_estado:
        _estado.update(
            rodando=True, inicio=time.monotonic(),
            prazo_total=prazo_total, prontas={},
            senhor=senhor)
    try:
        threads = {}
        for area in AREAS:
            th = threading.Thread(
                target=_rodar_area,
                args=(area, sondas[area], prontas),
                daemon=True)
            th.start()
            threads[area] = th
        inicio = time.monotonic()
        for area in AREAS:
            restante = prazos[area] - (
                time.monotonic() - inicio)
            if restante > 0:
                threads[area].join(restante)
        for area in AREAS:
            if area not in prontas:
                prontas[area] = (
                    "não respondeu em %s s — segui "
                    "sem travar o resto"
                    % _fmt_s(prazos[area]))
        relatorio = _montar_relatorio(prontas, senhor)
    except Exception:
        # Nem o montador pode calar: relata o que ha.
        relatorio = _montar_relatorio(prontas, senhor)
    with _trava_estado:
        _estado.update(
            rodando=False, prontas=dict(prontas),
            ultimo_relatorio=relatorio,
            terminou_em=time.monotonic())
    return relatorio
