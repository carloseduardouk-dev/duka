# primeiro_uso.py — Ultron v6.9.3
# Primeiro uso guiado (roadmap do Carlos): uma vez so,
# ele oferece configurar o essencial pedindo so o sim —
# correio com a Muse ligado, olhos (da tela e da
# webcam, percepcao) abertos e briefing da manha
# ligado. Depois de feito (ou recusado, ou ignorado),
# nao repete: so volta se ele pedir no chat
# ("configura o essencial" / "primeiro uso").
# Sem Qt e sem senha nenhuma: aplicar() recebe o
# servico do Modo Vivo e usa os interruptores que ja
# existem; o que falhar e dito, nao fingido.
import json
import os
import re
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "primeiro_uso_estado.json"


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_PRIMEIRO_USO_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    estado = {"feito": False, "oferecido": False,
              "resultado": ""}
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            for chave in estado:
                if chave in dados:
                    estado[chave] = dados[chave]
    except Exception:
        pass
    estado["feito"] = bool(estado.get("feito"))
    estado["oferecido"] = bool(estado.get("oferecido"))
    return estado


def _salvar_estado(estado, pasta_dados=None):
    try:
        caminho = _caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


def deve_oferecer(pasta_dados=None):
    """True so na primeirissima vez: nunca feito e
    nunca oferecido. Ignorou uma vez, nao insiste."""
    estado = carregar_estado(pasta_dados)
    return not estado["feito"] and not estado["oferecido"]


def marcar_oferecido(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    estado["oferecido"] = True
    return _salvar_estado(estado, pasta_dados)


def texto_oferta(nome_dono="Carlos"):
    return (
        "Novidade rápida, %s — uma vez só: quer que eu "
        "configure o essencial com um 'sim' seu? Correio "
        "com a Muse ligado (cartas e o briefing da "
        "manhã URGENTE/RESPONDER/AGENDA), olhos abertos "
        "(percepção da tela e da webcam, sem gravar "
        "nada) e briefing ligado às 7h. Sem senha "
        "nenhuma envolvida. Diz 'sim' que eu configuro, "
        "'não' que deixo como está e não pergunto de "
        "novo." % nome_dono)


def aplicar(servico=None, pasta_dados=None,
            nome_dono="Carlos"):
    """O sim dele: liga correio, olhos e briefing pelos
    interruptores existentes. Devolve o texto honesto
    do que ligou (e do que nao deu). Marca feito."""
    feitos = []
    falhas = []
    if servico is not None:
        for rotulo, metodo in (
                ("correio com a Muse", "definir_correio"),
                ("olhos da tela", "definir_olhos_tela"),
                ("olhos da webcam", "definir_olhos")):
            try:
                getattr(servico, metodo)(True)
                feitos.append(rotulo)
            except Exception:
                falhas.append(rotulo)
    else:
        falhas.extend(("correio com a Muse",
                       "olhos da tela", "olhos da webcam"))
    try:
        import briefing
        briefing.definir_ligado(True, pasta_dados)
        feitos.append("briefing da manhã (%s)"
                      % briefing.carregar_estado(
                          pasta_dados)["horario"])
    except Exception:
        falhas.append("briefing da manhã")
    estado = carregar_estado(pasta_dados)
    estado["feito"] = True
    estado["oferecido"] = True
    estado["resultado"] = "configurado"
    _salvar_estado(estado, pasta_dados)
    texto = ("Pronto, %s: essencial configurado — %s. "
             "Tudo tem interruptor próprio (Diário e "
             "chat) se quiser desligar algo depois."
             % (nome_dono, ", ".join(feitos) or "nada"))
    if falhas:
        texto += (" Não consegui ligar: %s — confere "
                  "comigo depois, sem fingir que ligou."
                  % ", ".join(falhas))
    return texto


def recusar(pasta_dados=None, nome_dono="Carlos"):
    estado = carregar_estado(pasta_dados)
    estado["feito"] = True
    estado["oferecido"] = True
    estado["resultado"] = "recusado"
    _salvar_estado(estado, pasta_dados)
    return ("Beleza, %s — deixo tudo como está e não "
            "pergunto de novo. Se um dia quiser, diz "
            "'configura o essencial' que eu faço."
            % nome_dono)


def reconhecer_pedido(texto):
    """Ele pedindo o guiado de novo no chat."""
    t = re.sub(r"\s+", " ",
               _sem_acento(texto).lower()).strip(" .!?")
    return t in ("primeiro uso", "configura o essencial",
                 "configurar o essencial",
                 "configura tudo essencial") or \
        "configura o essencial" in t
