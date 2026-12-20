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
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "primeiro_uso_estado.json"


from texto_comum import sem_acento as _sem_acento


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_PRIMEIRO_USO_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    estado = {"feito": False, "oferecido": False,
              "resultado": "", "aguardando": False,
              "oferecido_em": 0}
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
    estado["aguardando"] = bool(estado.get("aguardando"))
    try:
        estado["oferecido_em"] = float(
            estado.get("oferecido_em") or 0)
    except Exception:
        estado["oferecido_em"] = 0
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


def marcar_oferecido(pasta_dados=None, agora=None):
    # v7.22.5 (notebook 18/12 09:45: oferta do
    # essencial mostrada, "sim" respondeu "Sim pra
    # quê?" — a pendencia em memoria se perdeu por
    # outro caminho): a oferta fica registrada como
    # AGUARDANDO com hora, pra rede de seguranca
    # recuperar o sim/nao dela sem ressuscitar
    # oferta velha nem ignorada.
    estado = carregar_estado(pasta_dados)
    estado["oferecido"] = True
    estado["aguardando"] = True
    estado["oferecido_em"] = float(
        agora if agora is not None else time.time())
    return _salvar_estado(estado, pasta_dados)


def aguardando_resposta(pasta_dados=None, agora=None,
                        janela_s=1800):
    """True se a oferta do essencial foi mostrada ha
    pouco e ainda espera o sim/nao (nao feito, nao
    recusado, nao ignorado). Estado antigo sem hora:
    vale a hora do arquivo de estado."""
    estado = carregar_estado(pasta_dados)
    if estado["feito"] or not estado["oferecido"]:
        return False
    if estado.get("resultado"):
        return False
    # Estado novo registra aguardando; estado antigo
    # (pre-v7.22.5) nao tem o campo: oferecido sem
    # resultado tambem estava esperando resposta.
    quando = estado.get("oferecido_em") or 0
    if not quando:
        try:
            quando = os.path.getmtime(
                _caminho_estado(pasta_dados))
        except Exception:
            return False
    agora = float(agora if agora is not None
                  else time.time())
    return 0 <= agora - quando <= janela_s


def expirar(pasta_dados=None):
    """Outra mensagem depois da oferta: ele ignorou.
    Marca pra rede de seguranca nao ressuscitar um
    'sim' solto depois como se fosse pro essencial."""
    estado = carregar_estado(pasta_dados)
    if estado["feito"]:
        return False
    estado["feito"] = True
    estado["oferecido"] = True
    estado["aguardando"] = False
    estado["resultado"] = "ignorado"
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
    estado["aguardando"] = False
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
    estado["aguardando"] = False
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
