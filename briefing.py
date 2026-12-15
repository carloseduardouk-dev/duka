# briefing.py — Ultron v6.9.3
# Briefing da manha URGENTE/RESPONDER/AGENDA via correio
# com a Muse (roadmap do Carlos, ideia do OpenJarvis sem
# senha do Google no Ultron): a Muse deixa na caixa de
# correio (Dropbox/Ultron-Correio, sincronizada pelo
# rclone que ja existe) um arquivo
# briefing-da-muse-AAAA-MM-DD.md, e o Ultron apresenta
# na Conversa em 3 baldes ao acordar / no horario
# configurado. Sem briefing novo: silencio honesto,
# nunca inventa item. Nao repete o mesmo briefing
# (assinatura do conteudo), respeita o silencio de
# madrugada, comando "briefing"/"resumo da manha"
# mostra o ultimo, interruptor pra desligar e horario
# pelo chat ("briefing as 7:30").
#
# Formato esperado do arquivo (markdown simples):
#   # Briefing — 13/12/2026
#   ## URGENTE
#   - item
#   ## RESPONDER
#   - item
#   ## AGENDA
#   - 14h item
# Balde vazio no arquivo = "nada no briefing" (ausencia
# dita, item nunca inventado). Linha com documento ou
# segredo sai inteira (mesmo filtro do correio).
# Sem Qt: quem chama (Modo Vivo/entalho) apresenta.
import hashlib
import json
import os
import re
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "briefing_estado.json"
HORARIO_PADRAO = "07:00"
MAX_ITENS_BALDE = 8
MAX_BYTES = 64 * 1024

_BRIEFING_RE = re.compile(
    r"^briefing-da-muse-(\d{4}-\d{2}-\d{2})\.md$",
    re.IGNORECASE)

BALDES = ("urgente", "responder", "agenda")
_ROTULOS = {"urgente": "🔴 URGENTE",
            "responder": "🟡 RESPONDER",
            "agenda": "🗓 AGENDA"}
# Cabecalho do balde, com sinonimos tolerados.
_CABECALHOS = {
    "urgente": ("urgente", "urgentes", "urgencia"),
    "responder": ("responder", "respostas", "resposta",
                  "para responder"),
    "agenda": ("agenda", "compromissos", "compromisso",
               "hoje"),
}


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _limpo(texto):
    return re.sub(r"\s+", " ",
                  _sem_acento(texto).lower()).strip()


# ---------------------------------------------------------- estado --
def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_BRIEFING_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    estado = {"ligado": True, "horario": HORARIO_PADRAO,
              "ultimo_apresentado": "", "ultimo_nome": ""}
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
    estado["ligado"] = bool(estado.get("ligado", True))
    if not _horario_valido(estado.get("horario")):
        estado["horario"] = HORARIO_PADRAO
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


def _horario_valido(texto):
    m = re.match(r"^(\d{1,2}):(\d{2})$", str(texto or ""))
    return bool(m) and int(m.group(1)) <= 23 \
        and int(m.group(2)) <= 59


def definir_ligado(ligado, pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    estado["ligado"] = bool(ligado)
    _salvar_estado(estado, pasta_dados)
    return bool(ligado)


def definir_horario(horario, pasta_dados=None):
    """'7:30'/'07:30' -> grava '07:30'. None se invalido."""
    m = re.match(r"^(\d{1,2})[:h](\d{2})?$",
                 str(horario or "").strip())
    if not m:
        return None
    hora, minuto = int(m.group(1)), int(m.group(2) or 0)
    if hora > 23 or minuto > 59:
        return None
    texto = "%02d:%02d" % (hora, minuto)
    estado = carregar_estado(pasta_dados)
    estado["horario"] = texto
    _salvar_estado(estado, pasta_dados)
    return texto


# --------------------------------------------------------- arquivo --
def pasta_correio_local(pasta_dados=None):
    try:
        import correio
        return correio.pasta_correio(pasta_dados)
    except Exception:
        return (os.environ.get("ULTRON_CORREIO_PASTA")
                or os.path.join(pasta_dados or PASTA_ULTRON,
                                "correio"))


def briefings_locais(pasta_dados=None, pasta=None):
    """[(data_iso, nome)] dos briefings na pasta do
    correio, mais novo por ultimo."""
    pasta = pasta or pasta_correio_local(pasta_dados)
    achados = []
    try:
        nomes = os.listdir(pasta)
    except Exception:
        return []
    for nome in nomes:
        m = _BRIEFING_RE.match(nome)
        if m:
            achados.append((m.group(1), nome))
    return sorted(achados)


def _balde_da_linha(linha_limpa):
    """Balde se a linha e cabecalho de balde, senao None.
    Aceita '## URGENTE', 'URGENTE:', '**Agenda**'."""
    texto = linha_limpa.strip(" #*:-—").strip()
    for balde, nomes in _CABECALHOS.items():
        if texto in nomes:
            return balde
    return None


def analisar_texto(texto):
    """Markdown do briefing -> {urgente:[], responder:[],
    agenda:[], titulo:str}. Item so entra se estiver
    escrito no arquivo; linha com documento/segredo sai
    inteira (filtro do correio)."""
    resultado = {balde: [] for balde in BALDES}
    resultado["titulo"] = ""
    try:
        import correio
        texto, _removidas = correio.texto_seguro(texto)
    except Exception:
        pass
    balde_atual = None
    for linha in str(texto or "").splitlines():
        bruta = linha.strip()
        if not bruta:
            continue
        limpa = _limpo(bruta)
        balde = _balde_da_linha(limpa)
        if balde:
            balde_atual = balde
            continue
        if bruta.startswith("#"):
            if not resultado["titulo"]:
                resultado["titulo"] = bruta.strip(" #")[:120]
            continue
        if balde_atual is None:
            # Texto fora de balde nao vira item inventado
            # em balde nenhum; so o titulo aproveita.
            continue
        item = re.sub(r"^[-*•]\s*", "", bruta)
        item = re.sub(r"^\d+[.)]\s*", "", item).strip()
        item = item.strip("*").strip()
        if item:
            resultado[balde_atual].append(item[:300])
    return resultado


def ler_ultimo(pasta_dados=None, pasta=None):
    """Ultimo briefing local analisado, ou None se nao
    houver arquivo nenhum. {nome, data, assinatura,
    baldes, titulo}."""
    pasta = pasta or pasta_correio_local(pasta_dados)
    locais = briefings_locais(pasta_dados, pasta=pasta)
    if not locais:
        return None
    data, nome = locais[-1]
    try:
        with open(os.path.join(pasta, nome), "rb") as f:
            bruto = f.read(MAX_BYTES)
    except Exception:
        return None
    texto = bruto.decode("utf-8", "replace")
    analisado = analisar_texto(texto)
    return {
        "nome": nome,
        "data": data,
        "assinatura": hashlib.sha256(bruto).hexdigest(),
        "titulo": analisado["titulo"],
        "baldes": {balde: analisado[balde]
                   for balde in BALDES},
    }


def tem_conteudo(briefing):
    return bool(briefing) and any(
        briefing["baldes"].get(balde) for balde in BALDES)


def texto_briefing(briefing, nome_dono="Carlos"):
    """Os 3 baldes prontos pra Conversa. Balde vazio diz
    que nao veio nada nele — item nunca e inventado."""
    if not briefing:
        return ""
    try:
        data_br = datetime.strptime(
            briefing["data"], "%Y-%m-%d").strftime("%d/%m/%Y")
    except Exception:
        data_br = briefing.get("data") or ""
    linhas = ["Briefing da manhã%s, %s — direto do "
              "correio com a Muse:"
              % ((" de " + data_br) if data_br else "",
                 nome_dono)]
    for balde in BALDES:
        itens = briefing["baldes"].get(balde) or []
        linhas.append("")
        linhas.append(_ROTULOS[balde])
        if not itens:
            linhas.append("• nada no briefing")
            continue
        for item in itens[:MAX_ITENS_BALDE]:
            linhas.append("• %s" % item)
        if len(itens) > MAX_ITENS_BALDE:
            linhas.append("• … e mais %d no arquivo do "
                          "briefing"
                          % (len(itens) - MAX_ITENS_BALDE))
    # Secao Itaguai (v7.2.6): manchete local relevante
    # do correio entra no briefing; sem manchete, diz.
    try:
        import noticias_itaguai as _ita
        linhas.append("")
        linhas.append(_ita.texto_briefing_itaguai())
    except Exception:
        pass
    return "\n".join(linhas)


# ----------------------------------------------------- apresentacao --
def deve_apresentar(agora=None, pasta_dados=None,
                    pasta=None, silencio=False):
    """Briefing novo pronto pra apresentar, ou None.

    None = silencio honesto: desligado, madrugada
    (silencio=True, quem chama sabe), antes do horario
    configurado, sem arquivo, arquivo sem item nenhum
    ou o mesmo briefing ja apresentado."""
    estado = carregar_estado(pasta_dados)
    if not estado["ligado"] or silencio:
        return None
    agora = agora or datetime.now()
    hora, minuto = (int(p) for p in
                    estado["horario"].split(":"))
    if (agora.hour, agora.minute) < (hora, minuto):
        return None
    briefing = ler_ultimo(pasta_dados, pasta=pasta)
    if not tem_conteudo(briefing):
        return None
    if briefing["assinatura"] == \
            estado.get("ultimo_apresentado"):
        return None
    return briefing


def marcar_apresentado(briefing, pasta_dados=None):
    if not briefing:
        return False
    estado = carregar_estado(pasta_dados)
    estado["ultimo_apresentado"] = briefing["assinatura"]
    estado["ultimo_nome"] = briefing["nome"]
    return _salvar_estado(estado, pasta_dados)


def texto_ultimo(pasta_dados=None, pasta=None,
                 nome_dono="Carlos"):
    """Comando manual: mostra o ultimo briefing que
    houver (mesmo ja apresentado). Sem arquivo ou sem
    item: diz honestamente, sem inventar."""
    briefing = ler_ultimo(pasta_dados, pasta=pasta)
    if not briefing:
        return ("Ainda não chegou briefing nenhum pelo "
                "correio, %s — a Muse deixa um arquivo "
                "briefing-da-muse-AAAA-MM-DD.md na caixa "
                "e eu apresento aqui. Sem arquivo, não "
                "invento item nenhum." % nome_dono)
    if not tem_conteudo(briefing):
        return ("Chegou o briefing %s, %s, mas ele veio "
                "sem item nenhum nos baldes URGENTE/"
                "RESPONDER/AGENDA — não vou inventar "
                "conteúdo." % (briefing["nome"], nome_dono))
    return texto_briefing(briefing, nome_dono=nome_dono)


# --------------------------------------------------------- comando --
def reconhecer_comando(texto):
    """Comando de briefing no chat, ou None.

    Devolve {tipo: mostrar|ligar|desligar|horario,
    horario: 'HH:MM'|None}. 'resumo da manha' e o
    briefing (nao confundir com 'o que voce fez hoje',
    que e o Diario)."""
    t = _limpo(texto).strip(" .!?")
    if not t:
        return None
    eh_briefing = "briefing" in t or \
        "resumo da manha" in t or \
        "resumo de manha" in t
    if not eh_briefing:
        return None
    # Horario: "briefing as 7:30", "briefing 7h30",
    # "muda o briefing pra 8h".
    m = re.search(r"\b(\d{1,2})[:h](\d{2})?\b", t)
    if m and any(p in t for p in ("as ", "pra ", "para ",
                                  "horario", "muda",
                                  "troca", "configura")):
        hora, minuto = int(m.group(1)), int(m.group(2) or 0)
        if hora <= 23 and minuto <= 59:
            return {"tipo": "horario",
                    "horario": "%02d:%02d" % (hora, minuto)}
    if any(p in t for p in ("desliga", "desativ", "para de",
                            "pausa", "nao quero")):
        return {"tipo": "desligar", "horario": None}
    if any(p in t for p in ("liga", "ativ", "volta",
                            "retoma")):
        return {"tipo": "ligar", "horario": None}
    return {"tipo": "mostrar", "horario": None}
