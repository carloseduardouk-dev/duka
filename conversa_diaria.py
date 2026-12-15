# conversa_diaria.py — Ultron v7.3.3
# Pedido do Carlos: "faca ele manter a conversa
# diariamente ou eu mandar limpar a conversa" + ajustes:
# dia novo comeca limpo a meia-noite (mesmo com o Ultron
# aberto), o dia anterior continua guardado e acessivel,
# reinicio/atualizacao dentro do mesmo dia mantem tudo,
# e as conversas antigas ficam na memoria dele: o resumo
# e os fatos do dia entram na memoria/galaxia existente
# antes da tela limpar — nada se perde. Limpar manual
# (botao/chat, com confirmacao) apaga so a tela/arquivo
# do dia; memoria ja aprendida NUNCA e apagada aqui.
#
# Aqui mora o nucleo deterministico (sem Qt, sem cerebro):
# - Um arquivo por dia em conversas/conversa-AAAA-MM-DD.json
#   na pasta do Ultron (~/jarvis). E dado local: o
#   atualizador ignora .json do zip e nunca sobrescreve
#   dado local, entao sobrevive a atualizacao.
# - Teto por dia (MAX_MENSAGENS_DIA / MAX_CHARS_MSG) pra
#   nao pesar no PC fraco. Retencao: NUNCA apaga dia
#   antigo sozinho — so o Carlos limpa, dia a dia, com
#   confirmacao. Arquivo de dia e pequeno (teto acima).
# - Segredo nao persiste: toda mensagem passa pela mascara
#   existente (comando_copiado.mascarar) + padroes de
#   senha/chave/token com valor (cerebro.eh_segredo)
#   ANTES de gravar. Documento/cartao tambem mascarados.
# - Gravacao atomica (tmp + os.replace), arquivo 600,
#   pasta 700: conversa e privada.
# - Consolidacao na memoria: resumo do dia vira lembranca
#   na memoria existente (memoria.adicionar_lembranca,
#   no da galaxia) e os fatos ditos pelo Carlos passam
#   pelo aprender_da_conversa de sempre (reforca, nao
#   duplica). Roda na virada da meia-noite, na abertura
#   (dia anterior nao consolidado) e antes de um limpar
#   manual. Idempotente por quantidade de mensagens.
import json
import os
import re
import unicodedata
from datetime import date, datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
PASTA_CONVERSAS = "conversas"
MAX_MENSAGENS_DIA = 400
MAX_CHARS_MSG = 4000
MAX_DIAS_CONSOLIDAR_ABERTURA = 7

_RE_ARQUIVO = re.compile(
    r"^conversa-(\d{4}-\d{2}-\d{2})\.json$")
# Senha/chave/token com valor colado ("senha e abc123",
# "token: xyz", "chave do groq = ..."): mascara o valor,
# mantem o rotulo. Complementa comando_copiado.mascarar
# (que cobre "senha=valor", sk-, bearer, cartao, doc...).
_RE_SEGREDO_VALOR = re.compile(
    r"\b(senha|password|passwd|token|api[_ ]?key|"
    r"chave(?:\s+de\s+api|\s+do\s+\w+)?|segredo|"
    r"credencial|secret)\b(\s*(?:e|é|eh|:|=)\s*)\S{4,}",
    re.IGNORECASE)
_RE_TOKEN_TELEGRAM = re.compile(
    r"\b\d{8,10}:[A-Za-z0-9_\-]{30,}\b")
_RE_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}"
                           r"|\b\d{11}\b")


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c))


def mascarar_segredo(texto):
    """Texto seguro pra gravar: reaproveita a mascara do
    comando copiado e soma senha/token com valor e
    documento. Na duvida, mascara."""
    t = str(texto or "")
    try:
        # v7.4.5: JWT puro, prefixos e rotulos com valor
        # (token do HA colado) mascarados aqui tambem.
        import segredo_conversa as _sc
        t = _sc.mascarar_texto(t)
    except Exception:
        pass
    try:
        import comando_copiado as _cc
        t = _cc.mascarar(t)
    except Exception:
        pass
    t = _RE_SEGREDO_VALOR.sub(r"\1\2[oculto]", t)
    t = _RE_TOKEN_TELEGRAM.sub("[token oculto]", t)
    t = _RE_DOCUMENTO.sub("[documento oculto]", t)
    return t


def pasta_conversas(pasta_dados=None):
    env = os.environ.get("ULTRON_CONVERSAS_PASTA")
    if env:
        return env
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        PASTA_CONVERSAS)


def _dia_iso(dia):
    if isinstance(dia, datetime):
        return dia.date().isoformat()
    if isinstance(dia, date):
        return dia.isoformat()
    return str(dia or date.today().isoformat())[:10]


def caminho_dia(dia, pasta_dados=None):
    return os.path.join(
        pasta_conversas(pasta_dados),
        "conversa-%s.json" % _dia_iso(dia))


def _ler_dia(dia, pasta_dados=None):
    try:
        with open(caminho_dia(dia, pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        dados = {}
    if not isinstance(dados, dict):
        dados = {}
    mensagens = dados.get("mensagens")
    if not isinstance(mensagens, list):
        mensagens = []
    dados["dia"] = _dia_iso(dia)
    dados["mensagens"] = [
        m for m in mensagens if isinstance(m, dict)]
    # v7.4.5: conversa antiga com segredo detectavel
    # (ex.: JWT colado antes do cofre) e mascarada ao
    # exibir E regravada mascarada — o valor some do
    # arquivo do dia sem apagar a conversa.
    mudou = False
    for m in dados["mensagens"]:
        original = str(m.get("texto") or "")
        mascarado = mascarar_segredo(original)
        if mascarado != original:
            m["texto"] = mascarado
            mudou = True
    if mudou:
        _gravar_dia(dados, pasta_dados)
    return dados


def _gravar_dia(dados, pasta_dados=None):
    caminho = caminho_dia(dados.get("dia"), pasta_dados)
    pasta = os.path.dirname(caminho)
    try:
        os.makedirs(pasta, exist_ok=True)
        try:
            os.chmod(pasta, 0o700)
        except Exception:
            pass
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        try:
            os.chmod(tmp, 0o600)
        except Exception:
            pass
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


# --------------------------------------------------- registrar/ler --
def registrar(quem, texto, hora="", pasta_dados=None,
              agora=None):
    """Guarda uma mensagem do dia (mascarada, com teto).
    quem: 'carlos', 'ultron' ou 'inicial' (saudacao).
    Devolve True se gravou. 'Pensando...' nunca entra."""
    agora = agora or datetime.now()
    texto = mascarar_segredo(str(texto or "").strip())
    if not texto or texto.startswith("Pensando"):
        return False
    if len(texto) > MAX_CHARS_MSG:
        texto = (texto[:MAX_CHARS_MSG]
                 + "\n... (mensagem longa cortada aqui; "
                   "o resto ficou na tela)")
    dados = _ler_dia(agora.date(), pasta_dados)
    dados["mensagens"].append({
        "quando": agora.isoformat(timespec="seconds"),
        "hora": str(hora or agora.strftime("%H:%M")),
        "quem": quem if quem in ("carlos", "ultron",
                                 "inicial") else "ultron",
        "texto": texto})
    # Teto do dia: mantem as mais recentes.
    dados["mensagens"] = \
        dados["mensagens"][-MAX_MENSAGENS_DIA:]
    return _gravar_dia(dados, pasta_dados)


def carregar(dia, pasta_dados=None):
    """Mensagens guardadas do dia (lista, pode ser vazia)."""
    return list(_ler_dia(dia, pasta_dados)["mensagens"])


def estado_dia(dia, pasta_dados=None):
    dados = _ler_dia(dia, pasta_dados)
    return {
        "dia": dados["dia"],
        "mensagens": list(dados["mensagens"]),
        "rolagem": dados.get("rolagem"),
        "consolidado_qtd": int(
            dados.get("consolidado_qtd") or 0),
    }


def salvar_rolagem(dia, posicao, pasta_dados=None):
    """Posicao de leitura do dia (pra reabrir onde estava).
    None = fim da conversa."""
    dados = _ler_dia(dia, pasta_dados)
    dados["rolagem"] = (None if posicao is None
                        else int(posicao))
    return _gravar_dia(dados, pasta_dados)


def dias_disponiveis(pasta_dados=None):
    """Dias com conversa guardada, mais recente primeiro."""
    pasta = pasta_conversas(pasta_dados)
    dias = []
    try:
        nomes = os.listdir(pasta)
    except Exception:
        return []
    for nome in nomes:
        m = _RE_ARQUIVO.match(nome)
        if m:
            dias.append(m.group(1))
    return sorted(dias, reverse=True)


# --------------------------------------------------------- limpar --
def limpar_dia(dia, confirmado=False, pasta_dados=None):
    """Apaga as mensagens do arquivo do dia. SO com
    confirmado=True (o sim explicito do Carlos, depois da
    pergunta). Sem confirmacao nao apaga nada e devolve
    (False, motivo). Memoria aprendida nao e tocada."""
    if not confirmado:
        return False, "sem confirmacao nao limpo"
    dados = _ler_dia(dia, pasta_dados)
    apagadas = len(dados["mensagens"])
    dados["mensagens"] = []
    dados["rolagem"] = None
    dados["consolidado_qtd"] = 0
    dados["limpa_em"] = datetime.now().isoformat(
        timespec="seconds")
    if not _gravar_dia(dados, pasta_dados):
        return False, "nao consegui gravar a limpeza"
    return True, apagadas


# ------------------------------------------- memoria (galaxia) --
def _resumo_dia(dia_iso, mensagens):
    do_carlos = [m for m in mensagens
                 if m.get("quem") == "carlos"]
    assuntos = []
    for m in do_carlos:
        trecho = re.sub(
            r"\s+", " ",
            mascarar_segredo(m.get("texto") or "")).strip()
        # Comando curto nao e assunto; frase dele sim.
        # Trecho com mascara/senha nao vira assunto.
        if "[oculto]" in trecho or "[documento" in trecho \
                or "••••" in trecho \
                or re.search(r"\b(senha|token|chave|cpf)\b",
                             _sem_acento(trecho).lower()):
            continue
        if len(trecho) >= 12 and trecho not in assuntos:
            assuntos.append(trecho[:70])
        if len(assuntos) >= 3:
            break
    dia_br = "%s/%s" % (dia_iso[8:10], dia_iso[5:7])
    texto = ("Conversa de %s guardada: %d mensagem(ns), "
             "%d sua(s)." % (dia_br, len(mensagens),
                             len(do_carlos)))
    if assuntos:
        texto += " Assuntos: " + "; ".join(assuntos) + "."
    texto += (" O arquivo do dia continua consultavel "
              "na tela Conversa (botao Ontem).")
    return texto[:600]


def consolidar_dia(dia, pasta_dados=None, memoria_mod=None):
    """Resumo/fatos do dia entram na memoria existente
    (galaxia) — chamado na virada da meia-noite, na
    abertura pro dia anterior e antes do limpar manual.
    Idempotente: mesmo numero de mensagens nao repete.
    Devolve dict honesto do que fez."""
    dados = _ler_dia(dia, pasta_dados)
    mensagens = dados["mensagens"]
    resultado = {"dia": dados["dia"], "mensagens": len(
        mensagens), "consolidou": False, "fatos": 0,
        "resumo": ""}
    if not mensagens:
        return resultado
    if int(dados.get("consolidado_qtd") or 0) == \
            len(mensagens):
        resultado["ja_estava"] = True
        return resultado
    if memoria_mod is None:
        try:
            import memoria as memoria_mod
        except Exception:
            memoria_mod = None
    if memoria_mod is None:
        return resultado
    # Fatos ditos pelo Carlos: mesmo extrator de sempre
    # (alta precisao; repetir reforca, nao duplica).
    # Memoria carregada UMA vez (PC fraco): aprender em
    # lote sobre o mesmo dict e salvar no fim.
    dados_memoria = None
    try:
        dados_memoria = memoria_mod.carregar_memoria()
    except Exception:
        dados_memoria = None
    for m in mensagens:
        if m.get("quem") != "carlos":
            continue
        try:
            if dados_memoria is not None:
                aprendido = \
                    memoria_mod.aprender_da_conversa(
                        m.get("texto") or "",
                        dados=dados_memoria, salvar=False)
            else:
                aprendido = \
                    memoria_mod.aprender_da_conversa(
                        m.get("texto") or "")
        except Exception:
            aprendido = None
        if aprendido and not aprendido.get("recusado"):
            resultado["fatos"] += 1
    if dados_memoria is not None and resultado["fatos"]:
        try:
            memoria_mod.salvar_memoria(dados_memoria)
        except Exception:
            pass
    resumo = _resumo_dia(dados["dia"], mensagens)
    try:
        guardou = memoria_mod.adicionar_lembranca(resumo)
    except Exception:
        guardou = False
    if guardou:
        resultado["resumo"] = resumo
    dados["consolidado_qtd"] = len(mensagens)
    dados["consolidado_em"] = datetime.now().isoformat(
        timespec="seconds")
    _gravar_dia(dados, pasta_dados)
    resultado["consolidou"] = bool(guardou)
    return resultado


def consolidar_pendentes(hoje=None, pasta_dados=None,
                         memoria_mod=None):
    """Abertura/virada: consolida dias passados ainda nao
    consolidados (no maximo os ultimos 7, pra nao pesar).
    Nunca apaga arquivo nenhum."""
    hoje = hoje or date.today()
    feitos = []
    for dia_iso in dias_disponiveis(pasta_dados):
        if dia_iso >= hoje.isoformat():
            continue
        if len(feitos) >= MAX_DIAS_CONSOLIDAR_ABERTURA:
            break
        try:
            dia = date.fromisoformat(dia_iso)
        except Exception:
            continue
        if (hoje - dia).days > 31:
            continue
        r = consolidar_dia(dia, pasta_dados=pasta_dados,
                           memoria_mod=memoria_mod)
        if r.get("consolidou"):
            feitos.append(r)
    return feitos


# --------------------------------------------- comandos do chat --
def reconhecer_limpar(texto):
    """'limpa a conversa' e variacoes/typos -> 'hoje' ou
    'ontem' (qual dia limpar). None se nao for pedido.
    Pergunta sobre limpar nao limpa."""
    t = _sem_acento(texto).lower().strip(" .!?")
    if not t or "?" in str(texto or ""):
        return None
    if re.search(r"\b(como|por ?que|quando|da pra|posso)\b",
                 t):
        return None
    # Nao roubar limpeza de cache/pc/lixeira etc.
    if re.search(r"\b(cache|pc|computador|lixeira|"
                 r"disco|memoria|arquivos?|pasta|"
                 r"downloads?|navegador)\b", t):
        return None
    m = re.search(
        r"\b(limpa|limpar|apaga|apagar|zera|zerar|"
        r"esvazia|esvaziar)\b.*\b(conversa|chat|"
        r"historico|mensagens?|tela)\b", t)
    if not m:
        m = re.search(
            r"\b(conversa|chat|historico)\b.*\b(limpa|"
            r"limpar|apaga|apagar|zera|zerar)\b", t)
    if not m:
        return None
    if re.search(r"\bde ontem\b|\bontem\b", t):
        return "ontem"
    return "hoje"


def reconhecer_dia(texto):
    """'mostra a conversa de ontem' / 'volta pra hoje'
    -> 'ontem' ou 'hoje'. None se nao for pedido."""
    t = _sem_acento(texto).lower().strip(" .!?")
    if not t:
        return None
    if re.search(r"\b(mostra|mostrar|abre|abrir|ve|ver|"
                 r"volta|voltar|traz|recupera|"
                 r"quero ver)\b.*\b(conversa|chat)\b.*"
                 r"\bde ontem\b", t) or re.search(
            r"\bconversa de ontem\b", t):
        return "ontem"
    if re.search(r"\b(volta|voltar|mostra|mostrar|abre|"
                 r"abrir)\b.*\b(conversa|chat)?\s*"
                 r"(de hoje|pra hoje|para hoje)\b", t) or \
            t in ("conversa de hoje", "volta pra hoje",
                  "volta para hoje"):
        return "hoje"
    return None


def eh_confirmacao_limpar(texto):
    t = _sem_acento(texto).lower().strip(" .!?")
    return t in (
        "sim", "s", "pode", "pode limpar", "limpa",
        "limpa sim", "sim limpa", "sim, limpa",
        "confirma", "confirmo", "isso", "quero",
        "sim quero", "manda ver", "vai")


def eh_recusa_limpar(texto):
    t = _sem_acento(texto).lower().strip(" .!?")
    return t in (
        "nao", "n", "nao limpa", "deixa", "deixa pra la",
        "agora nao", "cancela", "cancelar", "esquece",
        "nao quero")


def rotulo_dia(dia, hoje=None):
    """'hoje (14/12)' / 'ontem (13/12)' / '12/12'."""
    hoje = hoje or date.today()
    dia_iso = _dia_iso(dia)
    try:
        d = date.fromisoformat(dia_iso)
    except Exception:
        return dia_iso
    br = d.strftime("%d/%m")
    if d == hoje:
        return "hoje (%s)" % br
    if d == hoje - timedelta(days=1):
        return "ontem (%s)" % br
    return br
