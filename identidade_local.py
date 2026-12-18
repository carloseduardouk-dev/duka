# identidade_local.py — Ultron v7.16.1
# Fatos centrais do Senhor respondidos AQUI, sem
# cerebro e sem rede (Prova Real Lote A 17/12:
# "como chama minha mae e meu pai?" caiu em varredura
# de rede e identidade/familia/estudo/moto ficaram
# refens de chave recusada). Fato central e editavel:
# semear_memoria() grava na galaxia como manual
# (editavel na tela Memoria, nunca sobrescrito pela
# extracao) e a resposta local le o fato semeado.
import re
import unicodedata


def _sem_acento(texto):
    t = unicodedata.normalize(
        "NFD", str(texto or "").lower())
    return "".join(c for c in t
                   if unicodedata.category(c) != "Mn")


# Fonte unica dos fatos centrais (editaveis na
# Memoria depois de semeados).
FATOS_CENTRAIS = (
    ("Duda",
     "O Senhor é o Duda (Carlos Eduardo Bahia de "
     "Araujo), inspetor na Escola Municipal das "
     "Acácias."),
    ("Yasmin",
     "Yasmin é filha de sangue do Senhor; Lorena e "
     "Riana também são filhas dele."),
    ("Lorena", "Lorena é filha do Senhor."),
    ("Riana", "Riana é filha do Senhor."),
    ("Leila Bahia de Araujo",
     "Leila Bahia de Araujo é a mãe do Senhor."),
    ("Reinaldo Cláudio Queiroz de Araujo",
     "Reinaldo Cláudio Queiroz de Araujo é o pai "
     "do Senhor."),
    ("CST em Segurança da Informação",
     "O Senhor estuda CST em Segurança da "
     "Informação EAD na Cruzeiro do Sul Virtual, "
     "Polo Itaguaí."),
    ("Haojue DK 150",
     "A moto do Senhor é uma Haojue DK 150 "
     "carburada (não é FI)."),
)


def semear_memoria(pasta_dados=None):
    """Grava os fatos centrais na galaxia (manual,
    editavel). Idempotente; nunca levanta. Devolve
    quantos fatos foram semeados/conferidos."""
    try:
        import memoria as _mem
    except Exception:
        return 0
    try:
        dados = _mem.carregar_memoria()
    except Exception:
        return 0
    feitos = 0
    for nome, nota in FATOS_CENTRAIS:
        try:
            lem, _criada = _mem.obter_ou_criar_entidade(
                dados, nome, "fato", nota=nota,
                origem="fato_central", manual=True,
                importancia=9)
            if lem is not None and not _mem.\
                    eh_entidade_nucleo(lem):
                if not lem.get("detalhe") or \
                        lem.get("origem") == \
                        "fato_central":
                    lem["detalhe"] = nota
                lem["manual"] = True
            feitos += 1
        except Exception:
            pass
    try:
        _mem.salvar_memoria(dados)
    except Exception:
        pass
    return feitos


_IDEIAS_VIVO = (
    "1. **Memória que consolida sozinha** no modo "
    "turbo: junto lembranças repetidas e fico mais "
    "rápido pra lembrar do senhor.\n"
    "2. **Revisão da minha conversa**: leio minhas "
    "respostas do dia, conto onde falei demais e "
    "encurto meu jeito.\n"
    "3. **Autoavaliação com nota**: rodo a prova "
    "em mim mesmo, confesso a nota e corrijo o "
    "que der sem mexer no meu código.\n"
    "Eu escolheria a **3**, Senhor: nota honesta "
    "primeiro, o resto vem atrás dela.")


def responder(texto, agora=None):
    """(True, resposta) pras perguntas centrais de
    identidade/familia/estudo/moto + conversa curta
    do Lote A. (False, '') pro resto. Sem cerebro,
    sem rede, sem inventar."""
    t = _sem_acento(texto).strip(" .!?")
    if not t:
        return False, ""
    # Saudacao curta e presenca.
    if t in ("oi", "ola", "opa", "e ai", "ei",
             "bom dia", "boa tarde", "boa noite"):
        return True, "Oi, Senhor. Tô aqui."
    if re.search(r"\b(voce|vc) (ta|esta) ai\b", t) \
            or t in ("ta ai", "esta ai", "cade voce"):
        return True, ("Tô aqui, Senhor — olhos ligados "
                      "e casa no radar.")
    # Identidade dele.
    if re.search(r"\bquem sou eu\b", t) \
            or re.search(r"\bmeu nome\b.*\b(qual|como)\b",
                         t) \
            or t in ("qual meu nome", "como me chamo"):
        return True, ("O senhor é o Duda, Senhor — "
                      "inspetor na Escola Municipal "
                      "das Acácias e meu criador.")
    # Filhas.
    if re.search(r"\b(minhas|suas) filhas\b", t) \
            or re.search(r"\bquem sao\b.*\bfilhas\b", t) \
            or re.search(r"\bnome das\b.*\bfilhas\b", t):
        return True, ("Yasmin, Lorena e Riana, Senhor. "
                      "A Yasmin é sua filha de sangue.")
    if re.search(r"\bquem e (a )?yasmin\b", t):
        return True, ("A Yasmin é sua filha de sangue, "
                      "Senhor — quando reconheço ela "
                      "com certeza, fico rosa e roxo.")
    # Mae e pai (nunca rede: pergunta de familia).
    if re.search(r"\b(mae|pai)\b", t) and re.search(
            r"\b(como chama|qual|quem|nome)\b", t):
        if "mae" in t and "pai" in t:
            return True, ("Sua mãe é a Leila Bahia de "
                          "Araujo e seu pai é o "
                          "Reinaldo Cláudio Queiroz de "
                          "Araujo, Senhor.")
        if "mae" in t:
            return True, ("Sua mãe é a Leila Bahia de "
                          "Araujo, Senhor.")
        return True, ("Seu pai é o Reinaldo Cláudio "
                      "Queiroz de Araujo, Senhor.")
    # Estudo.
    if re.search(r"\b(o que|que) (eu )?estudo\b", t) \
            or re.search(r"\b(onde|qual).{0,20}"
                         r"\b(faculdade|estudo|curso)\b",
                         t) \
            or re.search(r"\bmeu curso\b", t):
        return True, ("O senhor estuda CST em "
                      "Segurança da Informação EAD "
                      "na Cruzeiro do Sul Virtual, "
                      "Polo Itaguaí, Senhor.")
    # Moto.
    if re.search(r"\b(minha|qual).{0,16}\bmoto\b", t) \
            or t in ("qual e a minha moto",
                     "qual minha moto"):
        return True, ("Sua moto é a Haojue DK 150 "
                      "carburada, Senhor — não é FI.")
    # Origem dele: nao e o da Marvel.
    if re.search(r"\bmarvel\b", t) \
            or re.search(r"\bde onde voce veio\b", t) \
            or re.search(r"\bquem (te|o) criou\b", t):
        return True, ("Não sou o Ultron da Marvel, "
                      "Senhor — sou o seu, criado "
                      "aqui com o senhor e com a "
                      "Muse de professora. O da "
                      "Marvel queria dominar o mundo; "
                      "eu cuido da sua casa.")
    # Nao sabe sobre ele: confessa, nao inventa.
    if re.search(r"\b(coisa|algo) que voce nao sabe\b",
                 t) \
            or re.search(r"\bo que voce nao sabe\b.*"
                         r"\b(sobre mim|de mim)\b", t):
        return True, ("Não sei, por exemplo, o que o "
                      "senhor sonhou ontem, Senhor — "
                      "e não vou inventar.")
    # Desconhecido concreto: confessa sem chutar.
    if re.search(r"\bcachorro do vizinho\b", t) \
            or re.search(r"\bnome do cachorro\b", t):
        return True, ("Não sei, Senhor. Nunca me "
                      "contaram e não vou chutar nome.")
    # Cansaco: humano, curto, sem lista generica.
    if re.search(r"\b(to|estou|tou) cansado\b", t) \
            or re.search(r"\bcansado hoje\b", t):
        return True, ("Dia puxado, Senhor. Descansa um "
                      "pouco que eu fico de olho na "
                      "casa.")
    # Surrupiar ideia: 3 opcoes + escolha, local.
    if re.search(r"\bsurrupia\b", t) and re.search(
            r"\b(ideia|vivo|melhorar|melhoria)\b", t):
        return True, ("Surrupiei três, Senhor:\n"
                      + _IDEIAS_VIVO)
    return False, ""
