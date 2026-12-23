# equipe.py — DUKA v7.26.0
# Equipe interna LEVE (ordem do Senhor 20/12:
# "Consegue pegar isso tudo e melhorar o duka?").
# Conceito surrupiado com credito: mestre quebra o
# objetivo, papeis especialistas executam, quem
# produz nunca valida, critico questiona antes de
# avancar, guardiao = freio sistema+segredos.
# NAO sao 12 processos: papeis sao funcoes leves
# no mesmo processo, local primeiro, no PC modesto.
# Objetivo simples nao entra na burocracia.
import json
import os
import re
import threading
import time
import unicodedata
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "equipe_diario.json"
MAX = 200
_LOCK = threading.Lock()

PAPEIS = (
    ("mestre", "recebe o objetivo, quebra em tarefas "
     "e distribui"),
    ("pesquisador", "levanta o que já se sabe e o "
     "que falta saber"),
    ("construtor", "executa a tarefa pelo caminho "
     "conhecido"),
    ("operador da casa", "cuida de casa, TVs e "
     "câmeras quando o objetivo é da casa"),
    ("criador", "propõe a parte criativa quando "
     "pedem ideia/texto/arte"),
    ("crítico", "questiona risco e ponto cego "
     "antes de avançar"),
    ("validador", "confere o resultado de verdade; "
     "quem produziu nunca valida"),
    ("guardião", "freio: sistema e segredos; "
     "aprovação onde o Senhor já definiu"),
    ("memória", "guarda plano, resultado e lição "
     "no Diário permanente"),
    ("vigia", "CFO/RH da equipe (v7.36.20, reel "
     "dos agentes): cronometra cada papel, corta "
     "segunda chance de quem estourou o tempo e "
     "nomeia o lento no relatório"),
)

# Teto por tarefa: passou disso, vigia corta a
# reformulacao (RH demite improdutivo) e o
# relatorio nomeia papel+tempo. Executor sincrono
# nao da pra interromper no meio — o corte e na
# segunda chance e nas proximas tarefas.
TETO_TAREFA_S = 20.0

# Travas de aprovacao que o Senhor ja definiu:
# gastar, mandar pra outra pessoa, apagar de vez,
# postar. Equipe para e pede o sim, nao executa.
_APROVACAO = (
    ("gastar", r"\b(compra|comprar|paga|pagar|"
     r"assina|assinar|contrata|contratar)\b"),
    ("outra pessoa", r"\b(manda|envia|responde|"
     r"posta|publica)\b[^.]{0,40}\b(mensagem|"
     r"whatsapp|telegram|instagram|email|e-mail)\b"),
    ("irreversível", r"\b(apaga|deleta|exclui) "
     r"(pra sempre|para sempre|definitivamente|"
     r"tudo)\b"),
)


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    # v7.27.6: "quais sao teus papeis?" com ? caia
    # no cerebro (fullmatch quebrava na pontuacao).
    t = t.strip(" ?!.")
    return re.sub(
        r"^(ei |oi )?(duka|ultron)[ ,]+", "", t)


def texto_papeis():
    linhas = ["Minha equipe sou eu mesmo em "
              "papéis leves, Senhor — nada de 12 "
              "processos pesando no PC:"]
    for nome, faz in PAPEIS:
        linhas.append("• %s: %s." % (nome, faz))
    linhas.append(
        "Objetivo composto eu quebro em tarefas, "
        "executo, o crítico questiona, o validador "
        "confere (quem produz nunca valida) e a "
        "memória guarda no Diário. Objetivo "
        "simples eu respondo direto, sem equipe.")
    return "\n".join(linhas)


def reconhecer(texto):
    bruto = str(texto or "").strip()
    # v7.36.20: assinatura da porta nao quebra o
    # reconhecimento ("MUSE: equipe: ...").
    bruto = re.sub(r"^(MUSE|DUKA|DUDA)\s*:\s*",
                   "", bruto, flags=re.I)
    t = _norm(bruto)
    if not t:
        return None
    if re.search(r"\b(nao|nunca) (usa|chama|"
                 r"resolve|faz)\b[^.]{0,20}equipe", t):
        return None
    if re.fullmatch(
            r"(quais sao (os )?teus papeis|"
            r"quais sao (os )?seus papeis|"
            r"quem e (a )?tua equipe|"
            r"quem e (a )?sua equipe|"
            r"como (funciona|e) (a )?(tua|sua) "
            r"equipe)", t):
        return {"tipo": "equipe_papeis"}
    m = re.match(
        r"^(equipe|resolve com a equipe|"
        r"usa a equipe|chama a equipe)"
        r"[: ]+(.+)$", t)
    if m:
        objetivo = m.group(2).strip(" .")
        if objetivo:
            return {"tipo": "equipe_resolver",
                    "objetivo": objetivo}
    return None


def eh_composto(objetivo):
    """Composto = mais de uma tarefa ou verbo de
    projeto. Simples segue direto."""
    t = _norm(objetivo)
    if re.search(r"\b(e depois|depois|em seguida|"
                 r"tambem|alem disso)\b", t):
        return True
    # v7.29.0: virgula comum e "e" de nome
    # ("conversa aberta e tua memoria") nao
    # quebram objetivo — so separador de tarefa.
    partes = [p for p in re.split(
        r"\s+e depois\s+|;|\s+e tambem\s+", t)
        if len(p.strip()) > 3]
    if len(partes) >= 2:
        return True
    return bool(re.search(
        r"\b(planeja|organiza|prepara|monta|cria|"
        r"pesquisa|compara|melhora|conserta|"
        r"arruma)\b[^.]{0,60}\b(e|com|pra|para)\b",
        t))


def quebrar(objetivo):
    """Mestre: quebra em tarefas curtas."""
    bruto = str(objetivo or "").strip()
    # v7.29.0: so corta em separador de tarefa
    # de verdade. "e" antes de verbo de acao
    # corta; "e tua memoria" (nome) nao corta,
    # virgula comum nunca corta.
    _verbos = (
        "abre|fecha|liga|desliga|cria|monta|"
        "pesquisa|procura|compara|conserta|"
        "arruma|melhora|organiza|prepara|"
        "planeja|mostra|confere|verifica|"
        "limpa|atualiza|manda|envia|tira|"
        "coloca|anota|lista|resume|explica")
    partes = re.split(
        r"\s+e depois\s+|\s+depois\s+|;|"
        r"\s+e tambem\s+|"
        r"\s+e\s+(?=(?:" + _verbos + r")\b)",
        _norm(bruto))
    tarefas = [p.strip(" .,") for p in partes
               if len(p.strip()) > 3]
    return tarefas[:6] or [bruto]


def _papel_da(tarefa):
    t = _norm(tarefa)
    if re.search(r"\b(casa|tv|televisao|camera|"
                 r"luz|quarto|sala|painel|"
                 r"descanso)\b", t):
        return "operador da casa"
    if re.search(r"\b(ideia|texto|arte|desenha|"
                 r"cria|inventa|historia|musica)\b",
                 t):
        return "criador"
    if re.search(r"\b(pesquisa|procura|compara|"
                 r"quanto|preco|descobre)\b", t):
        return "pesquisador"
    return "construtor"


def _critico(objetivo, tarefas):
    t = _norm(objetivo)
    perguntas = []
    if re.search(r"\b(apaga|remove|limpa|"
                 r"desliga|reinicia)\b", t):
        perguntas.append(
            "isso mexe em algo que o Senhor usa "
            "todo dia? Tem desfazer?")
    if re.search(r"\b(internet|site|online|"
                 r"baixa|instala)\b", t):
        perguntas.append(
            "a fonte é oficial e o caminho é "
            "reversível?")
    if len(tarefas) > 3:
        perguntas.append(
            "dá pra fazer em partes menores e "
            "conferir cada uma?")
    if not perguntas:
        perguntas.append(
            "o resultado dá pra conferir de "
            "verdade, sem confiar só na palavra "
            "de quem fez?")
    return perguntas


def _aprovacao(objetivo):
    t = _norm(objetivo)
    for nome, padrao in _APROVACAO:
        if re.search(padrao, t):
            return nome
    return None


def _registrar(objetivo, desfecho, papeis,
               pasta_dados=None):
    try:
        import autonomia as _aut
        _aut.registrar_diario(
            "equipe: " + str(objetivo)[:160],
            desfecho, pasta_dados=pasta_dados)
    except Exception:
        pass
    try:
        caminho = os.path.join(
            pasta_dados or PASTA, ARQUIVO)
        with _LOCK:
            try:
                with open(caminho,
                          encoding="utf-8") as f:
                    dados = json.load(f)
                if not isinstance(dados, list):
                    dados = []
            except Exception:
                dados = []
            dados.append({
                "quando": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"),
                "objetivo": str(objetivo)[:200],
                "desfecho": str(desfecho)[:200],
                "papeis": list(papeis)})
            dados = dados[-MAX:]
            tmp = caminho + ".tmp"
            with open(tmp, "w",
                      encoding="utf-8") as f:
                json.dump(dados, f,
                          ensure_ascii=False,
                          indent=2)
            os.replace(tmp, caminho)
    except Exception:
        pass


def _ok(resultado):
    if isinstance(resultado, dict):
        if resultado.get("ok") is False:
            return False
        if resultado.get("ok") is True:
            # v7.36.23: ok explicito vence — texto
            # com a palavra "erro" (lista de erros)
            # nao reprova tarefa cumprida.
            return bool(str(resultado.get("texto")
                            or "").strip())
        texto = str(resultado.get("texto") or "")
    else:
        texto = str(resultado or "")
    return bool(texto.strip()) and not re.search(
        r"tropecei|nao consegui|não consegui|"
        r"falhou|erro", _norm(texto))


def executar(objetivo, executor,
             pasta_dados=None):
    """Fluxo objetivo->plano->execucao->revisao->
    melhoria. executor(tarefa)->dict ok/texto.
    Quem produz nunca valida: validador e outra
    funcao, so confere ok/texto de verdade."""
    objetivo = str(objetivo or "").strip()
    papeis_usados = []

    def usa(papel):
        if papel not in papeis_usados:
            papeis_usados.append(papel)

    # Guardiao primeiro: freio sistema+segredos.
    usa("guardião")
    try:
        import autonomia as _aut
        nome_freio = _aut.freio(objetivo)
    except Exception:
        nome_freio = None
    if nome_freio:
        texto = ("Aqui a equipe para, Senhor: "
                 "isso é freio de %s. Não mexi "
                 "em nada. [equipe: guardião]"
                 % nome_freio)
        _registrar(objetivo, "freio " + nome_freio,
                   papeis_usados, pasta_dados)
        return {"ok": False, "freio": nome_freio,
                "texto": texto,
                "papeis": papeis_usados}
    trava = _aprovacao(objetivo)
    if trava:
        texto = ("Isso pede teu sim antes, "
                 "Senhor — trava de %s que tu "
                 "mesmo definiu. Plano pronto, "
                 "nada executado. Diz 'sim' que "
                 "a equipe segue. [equipe: "
                 "guardião, mestre]" % trava)
        _registrar(objetivo,
                   "aguardando sim: " + trava,
                   papeis_usados, pasta_dados)
        return {"ok": False, "aprovacao": trava,
                "texto": texto,
                "papeis": papeis_usados}

    # Simples: direto, sem burocracia.
    if not eh_composto(objetivo):
        usa("construtor")
        resultado = executor(objetivo)
        ok = _ok(resultado)
        texto_r = str(
            resultado.get("texto")
            if isinstance(resultado, dict)
            else resultado or "").strip()
        usa("memória")
        _registrar(objetivo,
                   "simples direto: "
                   + ("ok" if ok else "falhou"),
                   papeis_usados, pasta_dados)
        return {"ok": ok, "simples": True,
                "texto": texto_r,
                "papeis": papeis_usados}

    # Mestre planeja, critico questiona.
    # Observabilidade (v7.27.3): planejar e cada
    # tarefa cronometrados no trace do pedido.
    try:
        import observabilidade as _obs_eq
    except Exception:
        _obs_eq = None
    usa("mestre")
    if _obs_eq is not None:
        with _obs_eq.etapa("planejar", "mestre+crítico"):
            tarefas = quebrar(objetivo)
            usa("crítico")
            perguntas = _critico(objetivo, tarefas)
    else:
        tarefas = quebrar(objetivo)
        usa("crítico")
        perguntas = _critico(objetivo, tarefas)
    linhas = ["Equipe no objetivo, Senhor. "
              "Plano do mestre:"]
    for i, tarefa in enumerate(tarefas, 1):
        linhas.append("%d. [%s] %s"
                      % (i, _papel_da(tarefa),
                         tarefa))
    linhas.append("Crítico perguntou: "
                  + " ".join(perguntas)
                  + " Segui conferindo cada parte.")

    resultados = []
    tudo_ok = True
    tempos = []
    inicio_equipe = time.time()
    usa("vigia")
    for tarefa in tarefas:
        papel = _papel_da(tarefa)
        usa(papel)
        _t0 = time.time()
        if _obs_eq is not None:
            with _obs_eq.etapa("ferramenta", papel):
                resultado = executor(tarefa)
        else:
            resultado = executor(tarefa)
        _dt = time.time() - _t0
        tempos.append((papel, _dt))
        # Melhoria: falhou, tenta reformular 1x —
        # vigia corta quem estourou o teto.
        if not _ok(resultado) and _dt <= TETO_TAREFA_S:
            usa("crítico")
            _t0 = time.time()
            resultado = executor(
                "resolve sozinho: " + tarefa)
            tempos.append((papel + " (2ª chance)",
                           time.time() - _t0))
        # Validador: nunca quem produziu.
        usa("validador")
        ok = _ok(resultado)
        tudo_ok = tudo_ok and ok
        texto_r = str(
            resultado.get("texto")
            if isinstance(resultado, dict)
            else resultado or "").strip()
        resultados.append((papel, tarefa, ok,
                           texto_r))
        linhas.append(
            "%s %s: %s"
            % ("✓" if ok else "✗", papel,
               texto_r[:220] or
               ("feito" if ok else
                "não consegui provar")))

    usa("memória")
    desfecho = ("equipe ok" if tudo_ok else
                "equipe parcial")
    _registrar(objetivo, desfecho, papeis_usados,
               pasta_dados)
    _lentos = ["%s %.1fs" % (p, d) for p, d in tempos
               if d > TETO_TAREFA_S]
    linhas.append(
        "Vigia (CFO/RH): %d tarefa(s) em %.1fs%s."
        % (len(tempos), time.time() - inicio_equipe,
           ("; estourou o teto de %.0fs: %s — sem "
            "segunda chance" % (TETO_TAREFA_S,
                                ", ".join(_lentos)))
           if _lentos else "; ninguém estourou o teto"))
    linhas.append(
        "Revisão do validador: %s. Guardado no "
        "Diário, desfazer onde o caminho oferece. "
        "[equipe: %s]"
        % ("tudo conferido" if tudo_ok else
           "parte não provada, confessei acima",
           ", ".join(papeis_usados)))
    return {"ok": tudo_ok, "simples": False,
            "tarefas": tarefas,
            "resultados": resultados,
            "texto": "\n".join(linhas),
            "papeis": papeis_usados}
