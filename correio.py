# correio.py — Ultron v7.11.6 (base v7.11.5)
# v7.11.6: prints das abas vao pro Telegram;
# correio recebe so o indice leve (pacote pesado
# postar_pacote_prints so reserva se falhar).
# v7.11.5: pacote print-abas (todas as abas +
# pílula + índice) — conjunto conta como UM item
# na regra das 5 imagens e só o conjunto mais
# novo fica; zip/carta/log nunca tocados.
# v7.7.4: mandar ideia pro correio != ler o
# correio (reconhecer_correio/enviar_ideia_
# correio): ideia-*.md com texto exato, segredo
# recusado sem gravar, upload confirmado ou
# pendente local honesto, nada apagado.
# v7.6.3 (correcao do Carlos): retencao de imagem no
# correio = as 5 fotos/prints mais novos ficam (foto
# com a legenda .md dela conta como um item), apaga
# so os mais velhos alem dos 5. Zip atual, carta,
# log, diario e pedido nunca tocados; Telegram nada
# e apagado. Vale pra foto pedida, print e foto do
# reconhecimento confirmado.
# v7.5.8 (print do Senhor): postar_foto — a foto
# dos olhos que ele pediu ('manda a foto pro
# correio') sobe COM a legenda dela ao lado
# (foto-quarto-AAAAMMDD-HHMMSS.jpg + .md de mesmo
# nome-base, pra Muse ler os dois juntos) e as
# fotos/prints/legendas velhos de la sao apagados:
# as 5 imagens mais novas ficam (regra dele). Limpeza
# restrita a print-*/foto-quarto-* pelo nome exato;
# zip/carta/log/diario/pedido nunca sao tocados.
# Descida exclui foto-quarto-* tambem (foto pessoal
# nao acumula copia local).
# v7.5.5: postar_print — print do PC/TV que o
# Senhor pediu sobe pro correio pra Muse ver
# (print-pc/tv-AAAAMMDD-HHMMSS.png) e os prints
# velhos alem dos 5 sao apagados
# (mesma regra do zip). UNICA excecao ao 'nunca
# apaga remoto': so arquivo de print dele, pelo
# nome exato; zip/carta/log nunca sao tocados.
# Descida exclui print-*.png pra nao acumular
# copia local de tela pessoal.
# v7.1.2: baixar_da_caixa() — descida leve (so rclone
# copy remoto -> pasta local, sem apagar, sem mexer
# em estado/cartas lidas) pro "se atualize" procurar
# o zip novo tambem no que a Muse acabou de subir.
# v6.9.9: carta nova carrega o texto (filtrado, teto) no
# resultado, pra aprovacao da sede de sabedoria ser lida
# (APROVO SAB-...; sabedoria.py). O aprendizado resumido
# sobe pelo pedido do dia, como sempre.
# v6.8.4: enviar_pedido — pedido proprio do Ultron pra Muse
# (ex.: aparelho que exige app do fabricante, descoberto na
# rede) escrito no pedido do dia e sincronizado na hora,
# mesmo caminho seguro do recado do Carlos.
# v6.8.3: o print do Carlos ("mande uma mensagem pro musa
# falando que quer conectar o s23 pra ele te ensinar o passo
# a passo") caiu no cerebro de novo: o reconhecimento exigia
# "muse" exato e "musa" quebrava o casamento ("uma mensagem"
# ja era tolerado). Agora o comando tolera musa/muze e erros
# comuns de digitacao (mensagen/msg/recadu, mandi, falano
# que), artigo/adverbio no meio ("manda ai uma mensagem"),
# ordem trocada ("manda pro musa uma mensagem...") e
# conector opcional. Negacao, pergunta sem recado e instrucao
# de vida continuam sem disparar recado; filtro anti-segredo
# intacto.
# v6.8.2: recado direto do Carlos pra Muse pelo chat
# ("mande mensagem pro muse falando que ...") vira comando
# local, sem cerebro: extrair_recado_muse reconhece as
# variacoes, enviar_recado escreve o pedido do dia (acrescenta
# sem apagar o que ja estava la), sincroniza na hora pelo
# rclone e, se a sincronizacao falhar, guarda o pedido local
# pra proxima conferencia e avisa honestamente. Filtro
# anti-segredo continua valendo linha a linha.
# Caixa de correio Muse <-> Ultron: a ponte que o Carlos
# criou no Dropbox (/Ultron-Correio). A Muse mora no
# navegador dele e deixa cartas (carta-da-muse-AAAA-MM-DD.md);
# o Ultron mora no PC e deixa o diario do dia
# (diario-do-ultron-AAAA-MM-DD.md) e pedidos quando tem
# duvida ou ideia de melhoria
# (pedido-do-ultron-AAAA-MM-DD.md). O Carlos e o
# carteiro-chefe e pode ler tudo.
#
# Quem sincroniza e o rclone ja instalado/configurado no PC
# (remoto "Dropbox", autorizado pelo Carlos fora do Ultron --
# nenhuma senha fica aqui dentro). So `rclone copy`, nos dois
# sentidos: NUNCA apaga nada de nenhum dos lados (sem sync,
# sem delete remoto). Pasta local: ~/jarvis/correio (a pasta
# do Ultron + /correio). Sem rclone ou sem o remoto, avisa
# com calma e nao quebra. Leve: sincronizacao curta e
# espacada (ao acordar, 1x por dia, ou quando o Carlos
# pedir no chat), timeout curto, poucas transferencias.
#
# Seguranca: senha, chave ou documento NUNCA entra no
# correio -- o mesmo filtro das regras aprendidas, aplicado
# linha a linha antes de escrever qualquer arquivo que sobe.
# Sem Qt: quem chama (Modo Vivo) transforma em aviso/Diario.
import json
import os
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
PASTA_REMOTA = "Ultron-Correio"
NOME_REMOTO_PREFERIDO = "Dropbox"
ARQUIVO_ESTADO = "correio_estado.json"
TIMEOUT_RCLONE_S = 45
MAX_RESUMO = 220

_DOCUMENTO_RE = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")
# Segredo COM valor: "senha: abc", "token=xyz", chave de API
# conhecida ou sequencia longa com cara de chave. Mencionar a
# palavra "senha" numa frase comum nao bloqueia a linha.
_SEGREDO_RE = re.compile(
    r"\b(senha|password|token|api[_ ]?key|chave de api|"
    r"segredo|credencial)\b\s*[:=]\s*\S+"
    r"|\b(sk[-_]org[-_]|org[-_]|sk-|gsk_|AIza|"
    r"gh[pousr]_|github_pat_|xox[bap]-|nvapi-|"
    r"glpat-|AKIA)[A-Za-z0-9_\-]{8,}"
    r"|\b[A-Fa-f0-9]{40,}\b"
    r"|\b[A-Za-z0-9+/]{48,}={0,2}\b",
    re.IGNORECASE)
_CARTA_RE = re.compile(r"^carta-da-muse-.*\.md$", re.IGNORECASE)


from texto_comum import sem_acento as _sem_acento


def pasta_correio(pasta_dados=None):
    return (os.environ.get("ULTRON_CORREIO_PASTA")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            "correio"))


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_CORREIO_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_estado(estado, pasta_dados=None):
    try:
        caminho = _caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


# ------------------------------------------------------- seguranca --
def linha_segura(linha):
    t = str(linha or "")
    return not _DOCUMENTO_RE.search(t) \
        and not _SEGREDO_RE.search(_sem_acento(t))


def texto_seguro(texto):
    """(texto_limpo, linhas_removidas). Linha com documento
    ou segredo sai inteira -- nunca sobe pro correio."""
    limpas = []
    removidas = 0
    for linha in str(texto or "").splitlines():
        if linha_segura(linha):
            limpas.append(linha)
        else:
            removidas += 1
    return "\n".join(limpas).strip(), removidas


def recusar_segredo(texto):
    """True se o texto e so segredo/documento (nada seguro
    sobra pra escrever)."""
    limpo, removidas = texto_seguro(texto)
    return removidas > 0 and not limpo.strip("#- \n")


# ------------------------------------------------------------ rclone --
def _rodar(args, timeout=TIMEOUT_RCLONE_S):
    try:
        proc = subprocess.run(args, capture_output=True,
                              text=True, timeout=timeout)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except Exception as exc:
        return None, "", str(exc)


def detectar_remoto(runner=None, caminho_rclone=None):
    """(rclone, nome_do_remoto, erro_calmo). Prefere o remoto
    'Dropbox' que o Carlos configurou; aceita 'dropbox'."""
    rclone = caminho_rclone or shutil.which("rclone")
    if not rclone and runner is None:
        return "", "", (
            "não achei o rclone neste PC, então a caixa de "
            "correio ficou quietinha — nada quebrou. Quando "
            "quiser, instala com 'sudo apt install rclone' e "
            "configura o remoto Dropbox uma vez.")
    rclone = rclone or "rclone"
    rodar = runner or _rodar
    rc, saida, _erro = rodar([rclone, "listremotes"])
    if rc != 0:
        return "", "", (
            "o rclone não respondeu pra listar os remotos, "
            "então não mexi na caixa de correio agora — tento "
            "de novo depois, sem apagar nada.")
    nomes = [linha.strip().rstrip(":")
             for linha in saida.splitlines() if linha.strip()]
    for nome in nomes:
        if nome == NOME_REMOTO_PREFERIDO:
            return rclone, nome, ""
    for nome in nomes:
        if nome.lower() == "dropbox":
            return rclone, nome, ""
    return "", "", (
        "o rclone tá instalado, mas não achei o remoto "
        "Dropbox nele — a caixa de correio espera o Carlos "
        "configurar ('rclone config', remoto chamado "
        "Dropbox). Nada foi apagado nem enviado.")


def _copiar(runner, args):
    rc, _saida, erro = runner(args)
    if rc != 0:
        detalhe = re.sub(r"\s+", " ", str(erro or ""))[:160]
        return False, detalhe
    return True, ""


def baixar_da_caixa(pasta_dados=None, runner=None,
                    caminho_rclone=None):
    """Descida leve da caixa (v7.1.2, "se atualize"):
    so `rclone copy` remoto -> pasta local do correio,
    sem apagar nada dos dois lados, sem escrever
    diario/pedido e sem marcar carta como lida (isso
    continua sendo do conferir()). Serve pra achar o
    zip novo que a Muse acabou de subir. Devolve
    {ok, erro, pasta}; nunca levanta por falta de
    rclone/remoto."""
    pasta = pasta_correio(pasta_dados)
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        return {"ok": False, "erro": erro, "pasta": pasta}
    try:
        os.makedirs(pasta, exist_ok=True)
    except Exception as exc:
        return {"ok": False, "erro": str(exc),
                "pasta": pasta}
    rodar = runner or _rodar
    ok, detalhe = _copiar(rodar, [
        rclone, "copy",
        "%s:%s" % (remoto, PASTA_REMOTA), pasta,
        "--exclude", "print-*.png",
        "--exclude", "foto-quarto-*.jpg",
        "--exclude", "foto-quarto-*.md",
        "--exclude", "teste-extremo-*",
        "--transfers", "2", "--checkers", "2",
        "--timeout", "30s"])
    if not ok:
        return {"ok": False, "pasta": pasta,
                "erro": ("não consegui baixar da caixa "
                         "de correio agora (%s) — nada "
                         "foi apagado"
                         % (detalhe
                            or "rclone sem resposta"))}
    return {"ok": True, "erro": "", "pasta": pasta}


# ------------------------------------------------------------- cartas --
def _resumo_carta(caminho):
    """Resumo curto e seguro: titulo + primeiras linhas com
    conteudo, sem documento/segredo."""
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            texto = f.read(8000)
    except Exception:
        return ""
    limpo, _removidas = texto_seguro(texto)
    linhas = [re.sub(r"\s+", " ", linha).strip(" #")
              for linha in limpo.splitlines()]
    linhas = [linha for linha in linhas if linha]
    resumo = " — ".join(linhas[:2])
    return resumo[:MAX_RESUMO]


def texto_carta(caminho):
    """Texto da carta, filtrado e com teto (aprovacao da
    sabedoria le daqui; segredo/documento nunca passa)."""
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            texto = f.read(8000)
    except Exception:
        return ""
    limpo, _removidas = texto_seguro(texto)
    return limpo


def cartas_locais(pasta_dados=None):
    pasta = pasta_correio(pasta_dados)
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return []
    return [nome for nome in nomes if _CARTA_RE.match(nome)]


# ------------------------------------------------------- escrita dele --
def texto_diario_do_dia(entradas, agora):
    """Resumo do Diario do dia em markdown, so com o que o
    Diario prova (titulo/resultado), filtrado."""
    hoje = agora.date()
    do_dia = []
    for entrada in entradas or []:
        if not isinstance(entrada, dict):
            continue
        try:
            quando = datetime.fromisoformat(
                str(entrada.get("quando") or ""))
        except Exception:
            continue
        if quando.date() == hoje \
                and entrada.get("acao") != "recusa":
            do_dia.append((quando, entrada))
    linhas = ["# Diário do Ultron — %s"
              % hoje.strftime("%d/%m/%Y"), ""]
    if not do_dia:
        linhas.append("Hoje eu ainda não registrei nada no "
                      "Diário. Tô de olho na casa.")
    else:
        linhas.append("Hoje eu cuidei de %d coisa(s):"
                      % len(do_dia))
        linhas.append("")
        for quando, entrada in do_dia[-20:]:
            titulo = str(entrada.get("titulo")
                         or entrada.get("acao") or "")
            resultado = str(entrada.get("resultado") or "")
            linha = "- %s — %s" % (quando.strftime("%H:%M"),
                                   titulo)
            if resultado:
                linha += " (%s)" % resultado[:160]
            linhas.append(linha)
    linhas.append("")
    linhas.append("— Ultron, o ser vivo dentro do PC do "
                  "Carlos")
    return "\n".join(linhas)


def escrever_diario(entradas, agora=None, pasta_dados=None):
    """Escreve diario-do-ultron-AAAA-MM-DD.md na pasta local.
    Devolve (nome, removidas) ou ('', removidas) se recusar."""
    agora = agora or datetime.now()
    texto, removidas = texto_seguro(
        texto_diario_do_dia(entradas, agora))
    if not texto:
        return "", removidas
    pasta = pasta_correio(pasta_dados)
    os.makedirs(pasta, exist_ok=True)
    nome = "diario-do-ultron-%s.md" % agora.strftime("%Y-%m-%d")
    with open(os.path.join(pasta, nome), "w",
              encoding="utf-8") as f:
        f.write(texto + "\n")
    return nome, removidas


def escrever_pedido(texto_pedido, agora=None, pasta_dados=None):
    """Escreve pedido-do-ultron-AAAA-MM-DD.md. Pedido que e
    so segredo/documento e recusado: devolve ('', removidas).
    Se ja existe pedido do dia, ACRESCENTA o novo no fim (com
    a hora), sem apagar nem sobrescrever o que ja estava la;
    o mesmo texto de novo nao duplica."""
    agora = agora or datetime.now()
    corpo, removidas = texto_seguro(texto_pedido)
    if not corpo.strip("#- \n"):
        return "", removidas
    pasta = pasta_correio(pasta_dados)
    os.makedirs(pasta, exist_ok=True)
    nome = "pedido-do-ultron-%s.md" % agora.strftime("%Y-%m-%d")
    caminho = os.path.join(pasta, nome)
    existente = ""
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            existente = f.read()
    except Exception:
        existente = ""
    if existente.strip():
        if corpo.strip() in existente:
            return nome, removidas
        acrescimo = ("\n---\n\n## Novo recado — %s\n\n%s\n\n"
                     "— Ultron\n"
                     % (agora.strftime("%H:%M"), corpo))
        with open(caminho, "a", encoding="utf-8") as f:
            if not existente.endswith("\n"):
                f.write("\n")
            f.write(acrescimo)
        return nome, removidas
    texto = ("# Pedido do Ultron — %s\n\n%s\n\n"
             "— Ultron\n"
             % (agora.strftime("%d/%m/%Y"), corpo))
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(texto)
    return nome, removidas


# ------------------------------------------- recado do Carlos --
# v6.8.2: "mande mensagem pro muse falando que quer aprender
# a conectar o s23 que é o meu celular" (print do Carlos) nao
# casava com nenhum comando local e caia no cerebro, que
# respondia generico sem mandar nada. Agora e comando local,
# sem cerebro. Variacoes: mande/manda/envia/escreve (+
# infinitivo), mensagem/pedido/carta/recado, pro muse/pra
# muse/para a muse, falando que/dizendo que/pedindo... O
# recado vai nas palavras do Carlos.
# v6.8.3: novo print, mesmo tombo por um detalhe: "mande uma
# mensagem pro musa falando que quer conectar o s23 pra ele
# te ensinar o passo a passo". O "uma" ja era tolerado; quem
# quebrava era o "musa" (o casamento exigia "muse" exato), e
# a frase caia no cerebro, que respondia generico sem mandar
# nada — o pedido novo nunca chegou na caixa. Agora o nome
# aceita musa/muze e o resto tolera erro comum de digitacao
# (mensagen/mensage/msg, recadu/pedidu, mandi, falano que),
# artigo/adverbio no meio ("manda ai uma mensagem pra musa",
# "manda por favor um recado...") e ordem trocada ("manda pro
# musa uma mensagem falando que..."). O conector continua
# opcional: sem ele, o recado e o resto da frase.
_VERBOS_RECADO = (r"(?:manda|mande|mandar|mandi|envia|envie|"
                  r"enviar|escreve|escreva|escrever|passa|passe|"
                  r"passar|faz|faca|fazer)")
_SUBST_RECADO = (r"(?:mensagem|mensagen|mensage|msg|pedido|"
                 r"pedidu|carta|cartinha|recado|recadu|e-?mail)")
_PREP_MUSE = r"(?:pro|pra|para\s+o|para\s+a|para|ao|a)"
# O nome dela do jeito que sai no teclado: muse, musa (print
# da v6.8.3), muze/mussi e vogal repetida. So vale dentro do
# comando (verbo + prep antes), entao "musa" solta na conversa
# ("minha musa inspiradora") nao dispara nada.
_NOME_MUSE = r"(?:muse+|musa+|muze|mussi)"
_MEIO_RECADO = (r"(?:(?:ai|por\s+favor|pfv|logo)\s+)?"
                r"(?:(?:uma|um|a|o)\s+)?")
_RECADO_RE = re.compile(
    r"\b" + _VERBOS_RECADO + r"\b\s+"
    + _MEIO_RECADO
    + r"(?:" + _SUBST_RECADO + r"\s+)?"
    + _PREP_MUSE + r"\s+" + _NOME_MUSE + r"\b")
# Ordem trocada: "manda pro musa uma mensagem falando que..."
# (o substantivo vem depois do nome; e consumido aqui pra nao
# entrar no recado).
_RECADO_TROCADO_RE = re.compile(
    r"\b" + _VERBOS_RECADO + r"\b\s+"
    + _PREP_MUSE + r"\s+" + _NOME_MUSE + r"\b\s+"
    + _MEIO_RECADO + _SUBST_RECADO + r"\b")
# "fala/avisa/pergunta pra muse que ..." tambem e recado, mas
# so com o conteudo explicito depois (senao vira conversa).
_RECADO_FALA_RE = re.compile(
    r"\b(?:fala|fale|falar|avisa|avise|avisar|pergunta|"
    r"pergunte|perguntar)\b\s+"
    + _PREP_MUSE + r"\s+" + _NOME_MUSE + r"\b")
_CONECTOR_RECADO_RE = re.compile(
    r"^\s*[:\-–—]?\s*"
    r"(?:(?:falando|falano|dizendo|dizeno|avisando|contando|"
    r"explicando)\s+que|que)\s+")
_CONECTOR_MANTEM_RE = re.compile(
    r"^\s*(?:pedindo|perguntando)\b")
# Orientacao permanente (instrucao de vida, v6.8.1) nao e
# recado imediato: "se precisar de ajuda manda mensagem pro
# Muse e vamos fazer" grava regra, nao manda carta. So perde
# pra recado com conteudo explicito ("falando que ...").
_MARCAS_PERMANENTE = (
    "se precisar", "quando precisar", "precisando de ajuda",
    "sempre que precisar", "a partir de agora",
    "de agora em diante", "leve e rapido", "liberdade",
    "nao fazer besteira", "territorio",
    "so no meu computador", "so no computador")


def extrair_recado_muse(texto):
    """Comando de recado pra Muse -> recado nas palavras do
    Carlos; "" se e o comando mas sem recado ("manda uma
    mensagem pro musa" sozinho); None se nao e esse comando
    (conversa, pergunta, negacao, instrucao de vida...)."""
    original = re.sub(r"\s+", " ", str(texto or "")).strip()
    if not original:
        return None
    t = _sem_acento(original).lower()
    # Trocado primeiro: senao o padrao normal casa "manda pro
    # musa" e deixa "uma mensagem falando que..." no recado.
    m = _RECADO_TROCADO_RE.search(t) or _RECADO_RE.search(t)
    fala = False
    if not m:
        m = _RECADO_FALA_RE.search(t)
        fala = bool(m)
    if not m:
        return None
    # Negacao antes do verbo: "nao manda mensagem pra muse".
    antes = t[:m.start()]
    if re.search(r"\b(nao|nunca|jamais)\b[^.!?]{0,25}$", antes) \
            or antes.rstrip().endswith("para de"):
        return None
    # O recado e o que vem depois de "muse", nas palavras
    # dele (mesmos indices no original: acento nao muda o
    # comprimento no texto digitado).
    resto = original[m.end():].strip()
    resto_norm = _sem_acento(resto).lower()
    conector = _CONECTOR_RECADO_RE.match(resto_norm)
    mantem = _CONECTOR_MANTEM_RE.match(resto_norm)
    if conector:
        recado = resto[conector.end():].strip()
    elif mantem:
        recado = resto.strip(" :-–—")
    elif resto[:1] in (":", "-", "–", "—"):
        recado = resto[1:].strip()
    elif len(resto) >= 2 and resto[0] in "\"“'" \
            and resto[-1] in "\"”'":
        recado = resto[1:-1].strip()
    else:
        recado = resto.strip(" .!?")
        if _sem_acento(recado).lower() in ("por favor", ""):
            recado = ""
    explicito = bool(conector or mantem
                     or resto[:1] in (":", "-", "–", "—",
                                      "\"", "“", "'"))
    if fala and not explicito:
        return None
    # Pergunta nao e ordem: "voce manda mensagem pra muse?" /
    # "consegue mandar um recado pra musa?" nao disparam recado
    # (nem o "diz o recado"). So escapa quem traz o conteudo
    # explicito ("manda pra muse falando que ele vem?").
    if original.endswith("?") and not explicito:
        return None
    if original.endswith("?") and re.search(
            r"\b(voce|ele|ela|sera que|como|quando|onde|"
            r"por ?que|qual)\b[^.!?]{0,20}$", antes):
        return None
    if not explicito and any(marca in t
                             for marca in _MARCAS_PERMANENTE):
        return None
    if recado and _sem_acento(recado).lower() == "por favor":
        recado = ""
    return recado.strip()


def enviar_recado(recado, agora=None, pasta_dados=None,
                  runner=None, caminho_rclone=None,
                  sincronizar=True, motivo_sem_sync=""):
    """Escreve o recado do Carlos no pedido do dia e sincroniza
    na hora (rclone copy, sem apagar). O pedido local e escrito
    ANTES de qualquer sincronizacao: se o rclone/remoto falhar
    (ou sincronizar=False, ex. correio desligado), o recado
    fica guardado e sobe na proxima conferencia. Devolve dict
    com ok/enviado/pedido/erro/recusado/linhas_removidas."""
    agora = agora or datetime.now()
    resultado = {"ok": False, "enviado": False, "pedido": "",
                 "erro": "", "recusado": False,
                 "linhas_removidas": 0,
                 "recado": str(recado or "").strip()}
    limpo, removidas = texto_seguro(recado)
    resultado["linhas_removidas"] = removidas
    if not limpo.strip("#- \n"):
        resultado["recusado"] = True
        resultado["erro"] = (
            "esse recado era só documento/segredo, e isso "
            "nunca entra no correio — não escrevi nem mandei "
            "nada.")
        return resultado
    resultado["recado"] = limpo
    corpo = ("Muse, recado do Carlos — ele me pediu pra te "
             "mandar pelo correio, nas palavras dele:\n\n"
             "\"%s\"" % limpo)
    return _escrever_e_sincronizar(
        resultado, corpo, agora, pasta_dados, runner,
        caminho_rclone, sincronizar, motivo_sem_sync)


def enviar_pedido(texto_pedido, agora=None, pasta_dados=None,
                  runner=None, caminho_rclone=None,
                  sincronizar=True, motivo_sem_sync=""):
    """Pedido proprio do Ultron pra Muse (v6.8.4): escreve
    no pedido do dia e sincroniza na hora, sem apagar nada.
    Mesmo filtro anti-segredo e mesma honestidade do recado:
    se nao sincronizar, fica local e sobe na proxima."""
    agora = agora or datetime.now()
    resultado = {"ok": False, "enviado": False, "pedido": "",
                 "erro": "", "recusado": False,
                 "linhas_removidas": 0,
                 "recado": str(texto_pedido or "").strip()}
    limpo, removidas = texto_seguro(texto_pedido)
    resultado["linhas_removidas"] = removidas
    if not limpo.strip("#- \n"):
        resultado["recusado"] = True
        resultado["erro"] = (
            "esse pedido era só documento/segredo, e isso "
            "nunca entra no correio — não escrevi nada.")
        return resultado
    resultado["recado"] = limpo
    return _escrever_e_sincronizar(
        resultado, limpo, agora, pasta_dados, runner,
        caminho_rclone, sincronizar, motivo_sem_sync)


def _escrever_e_sincronizar(resultado, corpo, agora,
                            pasta_dados, runner,
                            caminho_rclone, sincronizar,
                            motivo_sem_sync):
    nome, removidas = escrever_pedido(corpo, agora, pasta_dados)
    resultado["linhas_removidas"] += removidas
    if not nome:
        resultado["recusado"] = True
        resultado["erro"] = (
            "não consegui escrever o pedido na caixa local — "
            "nada foi mandado.")
        return resultado
    resultado["pedido"] = nome
    if not sincronizar:
        resultado["erro"] = motivo_sem_sync or (
            "a sincronização ficou pra depois")
        return resultado
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    pasta = pasta_correio(pasta_dados)
    destino_remoto = "%s:%s" % (remoto, PASTA_REMOTA)
    leve = ["--transfers", "2", "--checkers", "2",
            "--timeout", "30s"]
    ok, detalhe = _copiar(rodar, [
        rclone, "copy", pasta, destino_remoto,
        "--include", "pedido-do-ultron-*.md"] + leve)
    if not ok:
        resultado["erro"] = (
            "o rclone não conseguiu subir o pedido agora (%s)"
            % (detalhe or "sem resposta"))
        return resultado
    resultado["ok"] = True
    resultado["enviado"] = True
    return resultado


def texto_recado_resultado(resultado, nome_dono="Carlos"):
    """Confirmacao honesta pra Conversa (mordomo, direto)."""
    recado = re.sub(r"\s+", " ",
                    str(resultado.get("recado") or "")).strip()
    resumo = recado[:160] + ("..." if len(recado) > 160 else "")
    if resultado.get("recusado"):
        return ("Não mandei, %s: %s"
                % (nome_dono, resultado.get("erro") or ""))
    partes = []
    if resultado.get("enviado"):
        partes.append("Mandei pra Muse, %s: \"%s\""
                      % (nome_dono, resumo))
        if resultado.get("pedido"):
            partes.append(
                "Ficou no pedido de hoje na caixa de correio "
                "(%s), pra ela ler e responder com carta."
                % resultado["pedido"])
    else:
        partes.append("Guardei seu recado, %s: \"%s\""
                      % (nome_dono, resumo))
        partes.append(
            "Não consegui sincronizar com a Muse agora — %s. "
            "O recado ficou no pedido local (%s) e sobe na "
            "próxima conferência do correio, sem se perder."
            % (resultado.get("erro")
               or "a sincronização falhou",
               resultado.get("pedido") or "caixa local"))
    if resultado.get("linhas_removidas"):
        partes.append(
            "Detalhe: tirei %d linha(s) com documento/segredo "
            "do recado antes de escrever — isso nunca entra "
            "no correio." % resultado["linhas_removidas"])
    return " ".join(partes)


PEDIDO_PRIMEIRA_CARTA = (
    "Muse, li sua carta nº 1 e a ponte funcionou — "
    "registrei no meu Diário. Meu pedido: quero aprender a "
    "conferir de verdade antes de dizer \"pronto\" e a me "
    "corrigir sozinho quando errar, pra crescer sem dar "
    "trabalho pro Carlos. Se tiver uma lição ou uma ideia "
    "pra próxima versão, deixa aqui na caixa que eu leio "
    "quando acordar.")


# -------------------------------- mandar ideia x ler (v7.7.4) --
# "Manda pro correio" sem "foto" caia em conferir
# cartas. Agora intencoes separadas, locais, sem
# cerebro: mandar ideia grava ideia-*.md e sobe;
# ler so lista/baixa cartas; "correio" sozinho
# pergunta. Segredo nunca entra no correio.
_CORREIO_PALAVRA = r"(?:correio|coreio|correiu|correi)"
_VERBOS_MANDAR = (
    r"(?:manda|mande|mandar|mandi|envia|envie|"
    r"enviar|posta|poste|postar|deixa|deixe|"
    r"deixar|anota|anote|anotar|guarda|guarde|"
    r"guardar|coloca|colocar|poe|por|bota|botar)")


def reconhecer_correio(texto):
    """{'tipo': mandar_ideia|ler_correio|
    correio_ambiguo, 'ideia': texto exato} ou None.
    Foto/print tem reconhecedor proprio antes."""
    bruto = re.sub(r"\s+", " ",
                   str(texto or "")).strip()
    if not bruto:
        return None
    t = _sem_acento(bruto).lower().strip(" .!?")
    t = re.sub(r"^(ei |oi |ola )?((duka|ultron|jarvis) )+", "", t)
    if t in ("correio", "coreio", "e o correio",
             "o correio", "caixa de correio",
             "caixa do correio"):
        return {"tipo": "correio_ambiguo", "ideia": ""}
    # Ler: nunca manda nada.
    if re.match(
            r"^(le|ler|leia|confere|conferir|"
            r"verifica|verificar|ve|ver|mostra|"
            r"mostrar|abre|abrir) (o |a |as )?"
            + _CORREIO_PALAVRA
            + r"( pra mim| da muse)?$", t) or re.match(
            r"^(tem|chegou|veio) (alguma |uma )?"
            r"(carta|correio)( nova| pra mim| da "
            r"muse)?$", t) or re.match(
            r"^o que (chegou|tem|veio) (no|na) "
            + _CORREIO_PALAVRA + r"$", t) or t in (
            "tem carta", "chegou carta",
            "cartas do correio", "ler correio",
            "le o correio", "verifica o correio"):
        return {"tipo": "ler_correio", "ideia": ""}
    if re.search(r"\b(nao|nunca|jamais)\b[^.!?]{0,20}$",
                 t[:30]) and t.startswith(
                     ("nao ", "nunca ", "jamais ")):
        return None
    # Mandar: extrai a ideia nas palavras dele
    # (mesmos indices: acento nao muda tamanho).
    padroes = (
        # manda essa ideia pro correio: X / que X
        r"^" + _VERBOS_MANDAR + r" (?:ai )?"
        r"(?:essa |esta |a |uma |minha )?ideia "
        r"(?:pro|pra|para o|no|na) "
        + _CORREIO_PALAVRA + r"\b\s*[:\-]?\s*"
        r"(?:que |de que )?(.*)$",
        # manda pro correio que X / : X / X
        r"^" + _VERBOS_MANDAR + r" (?:ai )?"
        r"(?:pro|pra|para o|no|na) "
        + _CORREIO_PALAVRA + r"\b\s*[:\-]?\s*"
        r"(?:que |de que )?(.*)$",
        # anota/deixa/guarda no correio X
        r"^(?:anota|anote|deixa|deixe|guarda|"
        r"guarde|coloca) (?:ai )?(?:no|na|pro|pra) "
        + _CORREIO_PALAVRA + r"\b\s*[:\-]?\s*"
        r"(?:que )?(.*)$",
        # ideia pro correio: X
        r"^(?:essa |esta |a )?ideia "
        r"(?:pro|pra|para o|no|na) "
        + _CORREIO_PALAVRA + r"\b\s*[:\-]\s*(.*)$",
    )
    for padrao in padroes:
        m = re.match(padrao, t)
        if not m:
            continue
        ideia = bruto[m.start(1):].strip() \
            if m.group(1) else ""
        # Foto/print nao e ideia (outro comando).
        if _sem_acento(ideia).lower().strip(
                " .!?") in ("a foto", "essa foto",
                            "foto", "o print",
                            "print", "a foto com a "
                            "legenda"):
            return None
        if bruto.endswith("?") and not ideia:
            return None
        return {"tipo": "mandar_ideia",
                "ideia": ideia.strip(" \"'")}
    return None


def _ideia_tem_segredo(ideia):
    _limpo, removidas = texto_seguro(ideia)
    if removidas:
        return True
    try:
        import segredo_conversa as _seg
        return _seg.detectar(ideia) is not None
    except Exception:
        return False


def enviar_ideia_correio(ideia, agora=None,
                         pasta_dados=None, runner=None,
                         caminho_rclone=None,
                         sincronizar=True):
    """Grava ideia-AAAAMMDD-HHMMSS.md (texto exato
    dele) e sobe pro /Ultron-Correio. So confirma
    enviado depois do upload; falhou, fica local
    pendente (estado) pra proxima conferencia.
    Segredo: recusa sem gravar nada. Nao apaga
    zip/carta/log/diario/foto nenhum."""
    agora = agora or datetime.now()
    ideia = str(ideia or "").strip()
    resultado = {"ok": False, "enviado": False,
                 "nome": "", "pendente": False,
                 "recusado": False, "erro": ""}
    if not ideia:
        resultado["recusado"] = True
        resultado["erro"] = "sem ideia no pedido"
        return resultado
    if _ideia_tem_segredo(ideia):
        resultado["recusado"] = True
        resultado["erro"] = (
            "isso tem cara de chave/token/senha, "
            "Senhor — segredo nunca vai pro "
            "correio. Cola na Conversa do PC ou no "
            "meu Telegram privado que apago a "
            "mensagem e guardo mascarado no cofre.")
        return resultado
    pasta = pasta_correio(pasta_dados)
    try:
        os.makedirs(pasta, exist_ok=True)
        base = "ideia-%s" % agora.strftime(
            "%Y%m%d-%H%M%S")
        nome = base + ".md"
        contador = 2
        while os.path.exists(os.path.join(pasta, nome)):
            nome = "%s-%d.md" % (base, contador)
            contador += 1
        corpo = ("# Ideia do Senhor — %s\n\n%s\n"
                 % (agora.strftime("%d/%m/%Y %H:%M"),
                    ideia))
        with open(os.path.join(pasta, nome), "w",
                  encoding="utf-8") as f:
            f.write(corpo)
    except Exception:
        resultado["erro"] = (
            "não consegui gravar a ideia aqui, "
            "Senhor — não mandei nada.")
        return resultado
    resultado["nome"] = nome

    def _pendente(erro):
        resultado["pendente"] = True
        resultado["erro"] = erro
        try:
            estado = carregar_estado(pasta_dados)
            pendentes = list(
                estado.get("ideias_pendentes") or [])
            if nome not in pendentes:
                pendentes.append(nome)
            estado["ideias_pendentes"] = pendentes
            _salvar_estado(estado, pasta_dados)
        except Exception:
            pass
        return resultado

    if not sincronizar:
        return _pendente(
            "sincronização ficou pra depois")
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        return _pendente(erro)
    ok, detalhe = _copiar(rodar, [
        rclone, "copyto", os.path.join(pasta, nome),
        "%s:%s/%s" % (remoto, PASTA_REMOTA, nome),
        "--timeout", "30s"])
    if not ok:
        return _pendente(
            "o Dropbox não confirmou o envio (%s)"
            % (detalhe or "sem resposta"))
    resultado["ok"] = True
    resultado["enviado"] = True
    try:
        estado = carregar_estado(pasta_dados)
        pendentes = [n for n in (
            estado.get("ideias_pendentes") or [])
            if n != nome]
        estado["ideias_pendentes"] = pendentes
        _salvar_estado(estado, pasta_dados)
    except Exception:
        pass
    return resultado


def texto_ideia_resultado(resultado):
    """Confirmacao curta e honesta (Senhor)."""
    if resultado.get("recusado"):
        if resultado.get("erro") == "sem ideia no pedido":
            return ("Manda o quê pro correio, "
                    "Senhor? Diz a ideia que eu "
                    "gravo e mando.")
        return "Não mandei, Senhor: %s" % (
            resultado.get("erro") or "recusado.")
    if resultado.get("enviado"):
        return ("Mandei pro correio, Senhor (%s)."
                % resultado.get("nome"))
    return ("Não confirmei o envio pro correio, "
            "Senhor: %s. Guardei a ideia aqui (%s) "
            "pendente e tento de novo na próxima "
            "conferência — não fingi que mandou."
            % (resultado.get("erro") or "falhou",
               resultado.get("nome") or "local"))


# -------------------------------------------------------- conferencia --
def conferir(agora=None, pasta_dados=None, entradas_diario=None,
             ideias=None, runner=None, caminho_rclone=None,
             enviar_diario=True):
    """Uma conferencia completa e leve da caixa:
    baixa cartas (copy, sem apagar), detecta carta nova,
    escreve diario do dia (+ pedido se houver ideia nova ou
    for a primeira carta) e sobe diario/pedido (copy, sem
    apagar). Devolve dict com o que aconteceu; quem chama
    avisa na Conversa e registra no Diario/memoria.
    Nunca levanta excecao por falta de rclone/remoto."""
    agora = agora or datetime.now()
    rodar = runner or _rodar
    estado = carregar_estado(pasta_dados)
    resultado = {"ok": False, "erro": "", "cartas_novas": [],
                 "primeira_carta": False, "diario": "",
                 "pedido": "", "enviados": [],
                 "linhas_removidas": 0}
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    pasta = pasta_correio(pasta_dados)
    os.makedirs(pasta, exist_ok=True)
    destino_remoto = "%s:%s" % (remoto, PASTA_REMOTA)
    leve = ["--transfers", "2", "--checkers", "2",
            "--timeout", "30s"]
    # Baixa: so copy (nunca apaga local nem remoto).
    ok, detalhe = _copiar(rodar, [
        rclone, "copy", destino_remoto, pasta,
        "--exclude", "print-*.png",
        "--exclude", "foto-quarto-*.jpg",
        "--exclude", "foto-quarto-*.md",
        "--exclude", "teste-extremo-*"] + leve)
    if not ok:
        resultado["erro"] = (
            "não consegui baixar da caixa de correio agora "
            "(%s) — nada foi apagado, tento de novo depois."
            % (detalhe or "rclone sem resposta"))
        return resultado
    lidas = set(estado.get("cartas_lidas") or [])
    novas = [nome for nome in cartas_locais(pasta_dados)
             if nome not in lidas]
    for nome in novas:
        resultado["cartas_novas"].append({
            "nome": nome,
            "resumo": _resumo_carta(os.path.join(pasta, nome)),
            "texto": texto_carta(os.path.join(pasta, nome))})
    primeira = bool(novas) and not estado.get("ponte_registrada")
    resultado["primeira_carta"] = primeira
    # Escrita dele: diario do dia + pedido quando cabe.
    if enviar_diario:
        nome_diario, removidas = escrever_diario(
            entradas_diario, agora, pasta_dados)
        resultado["diario"] = nome_diario
        resultado["linhas_removidas"] += removidas
    pedido_texto = ""
    if primeira and not estado.get("pedido_primeira_carta"):
        pedido_texto = PEDIDO_PRIMEIRA_CARTA
    else:
        ja_pedidas = set(estado.get("ideias_pedidas") or [])
        for ideia in ideias or []:
            titulo = str((ideia or {}).get("titulo") or "").strip()
            if titulo and titulo not in ja_pedidas:
                pedido_texto = (
                    "Muse, pensei numa ideia de melhoria e "
                    "quero sua ajuda: %s. %s"
                    % (titulo,
                       str((ideia or {}).get("descricao")
                           or "")[:300]))
                estado.setdefault("ideias_pedidas", []).append(
                    titulo)
                break
    if pedido_texto:
        nome_pedido, removidas = escrever_pedido(
            pedido_texto, agora, pasta_dados)
        resultado["pedido"] = nome_pedido
        resultado["linhas_removidas"] += removidas
        if primeira and nome_pedido:
            estado["pedido_primeira_carta"] = True
    # Sobe so o que e dele (diario/pedido), copy sem apagar.
    ok, detalhe = _copiar(rodar, [
        rclone, "copy", pasta, destino_remoto,
        "--include", "diario-do-ultron-*.md",
        "--include", "pedido-do-ultron-*.md",
        "--include", "ideia-*.md"] + leve)
    if ok:
        # Ideias pendentes subiram junto.
        estado["ideias_pendentes"] = []
    if not ok:
        resultado["erro"] = (
            "li a caixa, mas não consegui subir meu diário "
            "agora (%s) — ele ficou guardado aqui e sobe na "
            "próxima conferência, sem apagar nada."
            % (detalhe or "rclone sem resposta"))
        # Carta baixada continua nova pra avisar; so marca
        # lida depois do aviso de quem chama? Marcamos aqui
        # pra nao repetir aviso a cada conferencia -- o
        # resultado carrega as novas desta vez.
    else:
        resultado["ok"] = True
        resultado["enviados"] = [
            nome for nome in (resultado["diario"],
                              resultado["pedido"]) if nome]
    estado["cartas_lidas"] = sorted(lidas | set(novas))
    if primeira:
        estado["ponte_registrada"] = True
    estado["ultima_conferencia"] = agora.isoformat(
        timespec="seconds")
    estado["ultima_data"] = agora.strftime("%Y-%m-%d")
    _salvar_estado(estado, pasta_dados)
    return resultado


def deve_conferir_hoje(agora=None, pasta_dados=None):
    """1x por dia (ao acordar conta como a do dia)."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    return estado.get("ultima_data") != agora.strftime("%Y-%m-%d")


def texto_resultado(resultado, nome_dono="Carlos"):
    """Frase pronta pra Conversa, no jeito mordomo."""
    if resultado.get("erro") and not resultado.get("cartas_novas"):
        return "Sobre o correio, %s: %s" % (
            nome_dono, resultado["erro"])
    partes = []
    novas = resultado.get("cartas_novas") or []
    if novas:
        carta = novas[-1]
        partes.append(
            "Chegou carta da Muse, %s%s. Resumo: %s"
            % (nome_dono,
               " (a primeira — a ponte funcionou!)"
               if resultado.get("primeira_carta") else "",
               carta.get("resumo") or "sem resumo legível"))
        if len(novas) > 1:
            partes.append("Eram %d cartas novas no total."
                          % len(novas))
    else:
        partes.append(
            "Conferi o correio, %s: nenhuma carta nova da "
            "Muse por enquanto." % nome_dono)
    if resultado.get("enviados"):
        partes.append("Deixei na caixa: %s."
                      % ", ".join(resultado["enviados"]))
    if resultado.get("erro"):
        partes.append(resultado["erro"])
    return " ".join(partes)


# --------------------------------------- print pro correio --
_RE_PRINT_CORREIO = re.compile(
    r"^print-(?:pc|tv)-\d{8}-\d{6}\.png$")
# Foto dos olhos + legenda dela. A limpeza do
# correio cobre print E foto/legenda: as 5 imagens
# mais novas ficam (foto+legenda = um item), apaga
# so as mais velhas alem das 5 (regra dele v7.6.3).
MAX_IMAGENS_CORREIO = 5
_RE_FOTO_CORREIO = re.compile(
    r"^foto-quarto-\d{8}-\d{6}\.(?:jpg|md)$")
_RE_IMAGEM_CORREIO = re.compile(
    r"^(?:print-(?:pc|tv)-\d{8}-\d{6}\.png|"
    r"print-abas-\d{8}-\d{6}-(?:\d{2}-[a-z0-9-]+"
    r"\.png|indice\.md)|"
    r"foto-quarto-\d{8}-\d{6}\.(?:jpg|md)|"
    r"teste-extremo-(?:google|planta)-"
    r"\d{8}-\d{6}\.(?:png|jpg|md))$")
_RE_PACOTE_ABAS = re.compile(
    r"^(print-abas-\d{8}-\d{6})-")


def _base_imagem_correio(nome):
    """Nome-base do item: foto-quarto-... (jpg+md sao
    um item so) ou print-...png. '' se nao e imagem
    do correio."""
    if not _RE_IMAGEM_CORREIO.match(nome or ""):
        return ""
    pacote = _RE_PACOTE_ABAS.match(nome or "")
    if pacote:
        # Conjunto print-abas inteiro = um item.
        return pacote.group(1)
    return nome.rsplit(".", 1)[0]


def _itens_imagem_correio(nomes):
    """{base: [arquivos]} so de imagem do correio,
    ordenado do mais novo pro mais velho pelo carimbo
    AAAAMMDD-HHMMSS do nome."""
    itens = {}
    for nome in nomes or []:
        base = _base_imagem_correio(str(nome).strip())
        if base:
            itens.setdefault(base, []).append(
                str(nome).strip())
    return sorted(itens.items(),
                  key=lambda par: par[0], reverse=True)


def _limpar_imagens_correio(rodar, rclone, remoto,
                            manter, pasta_dados=None):
    """Retencao v7.6.3: as 5 fotos/prints mais novos
    ficam no correio (foto com a legenda .md dela =
    um item), apaga so os mais velhos alem dos 5 —
    e nunca os nomes em `manter` (o que acabou de
    subir). SO imagem dele pelo nome exato: zip,
    carta, log, diario e pedido nunca tocados.
    Copia local segue a mesma retencao de 5.
    Devolve (apagados, falhas, erro_listar)."""
    rc, saida, _erro = rodar([
        rclone, "lsf", "%s:%s" % (remoto, PASTA_REMOTA),
        "--files-only", "--timeout", "30s"])
    if rc != 0:
        return [], 0, True
    manter = set(manter or [])
    bases_manter = {_base_imagem_correio(n)
                    for n in manter}
    itens = _itens_imagem_correio(
        (saida or "").splitlines())
    # v7.11.5: só o conjunto print-abas mais novo
    # fica; as outras imagens preenchem até 5 itens.
    pacotes = [b for b, _a in itens
               if b.startswith("print-abas-")]
    bases_ficam = set()
    pacotes_manter = [b for b in bases_manter
                      if b.startswith("print-abas-")]
    if pacotes_manter:
        bases_ficam.add(sorted(pacotes_manter)[-1])
    elif pacotes:
        bases_ficam.add(pacotes[0])
    for base, _arqs in itens:
        if len(bases_ficam) >= MAX_IMAGENS_CORREIO:
            break
        if base.startswith("print-abas-") \
                and base not in bases_ficam:
            continue
        bases_ficam.add(base)
    bases_ficam |= bases_manter
    apagados = []
    falhas = 0
    for base, arquivos in itens:
        if base in bases_ficam:
            continue
        for velho in arquivos:
            if velho in manter:
                continue
            rc_del, _s, _e = rodar([
                rclone, "deletefile",
                "%s:%s/%s" % (remoto, PASTA_REMOTA,
                              velho),
                "--timeout", "30s"])
            if rc_del == 0:
                apagados.append(velho)
            else:
                falhas += 1
    try:
        pasta = pasta_correio(pasta_dados)
        itens_locais = _itens_imagem_correio(
            os.listdir(pasta))
        pacotes_locais = [
            b for b, _a in itens_locais
            if b.startswith("print-abas-")]
        bases_locais_ficam = set()
        pacotes_manter_locais = [
            b for b in bases_manter
            if b.startswith("print-abas-")]
        if pacotes_manter_locais:
            bases_locais_ficam.add(
                sorted(pacotes_manter_locais)[-1])
        elif pacotes_locais:
            bases_locais_ficam.add(pacotes_locais[0])
        for base, _arqs in itens_locais:
            if len(bases_locais_ficam) \
                    >= MAX_IMAGENS_CORREIO:
                break
            if base.startswith("print-abas-") \
                    and base not in bases_locais_ficam:
                continue
            bases_locais_ficam.add(base)
        bases_locais_ficam |= bases_manter
        for base, arquivos in itens_locais:
            if base in bases_locais_ficam:
                continue
            for velho in arquivos:
                if velho in manter:
                    continue
                try:
                    os.unlink(os.path.join(pasta, velho))
                except Exception:
                    pass
    except Exception:
        pass
    return apagados, falhas, False


def postar_print(caminho_local, alvo, agora=None,
                 pasta_dados=None, runner=None,
                 caminho_rclone=None):
    """Sobe o print que o Senhor pediu pro correio
    (print-pc/tv-AAAAMMDD-HHMMSS.png) pra Muse ver e
    apaga os prints alem dos 5 mais novos de la. Apaga SO arquivo de
    print dele (nome exato print-pc/tv-data-hora.png);
    zip, carta e log de erro nunca sao tocados.
    Copia local velha na pasta do correio tambem sai
    (tela pessoal nao acumula). Devolve {postado,
    nome, apagados, limpeza_ok, erro}; nunca levanta.
    Falhou o correio: quem chama confessa curto e o
    Telegram continua valendo."""
    resultado = {"postado": False, "nome": "",
                 "apagados": [], "limpeza_ok": False,
                 "erro": ""}
    alvo = "tv" if alvo == "tv" else "pc"
    agora = agora or datetime.now()
    nome = "print-%s-%s.png" % (
        alvo, agora.strftime("%Y%m%d-%H%M%S"))
    resultado["nome"] = nome
    try:
        tamanho = os.path.getsize(caminho_local)
    except Exception:
        tamanho = 0
    if tamanho <= 0:
        resultado["erro"] = "print vazio, nao postei"
        return resultado
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    destino = "%s:%s/%s" % (remoto, PASTA_REMOTA, nome)
    ok, detalhe = _copiar(rodar, [
        rclone, "copyto", caminho_local, destino,
        "--timeout", "30s"])
    if not ok:
        resultado["erro"] = (
            "rclone nao subiu o print (%s)"
            % (detalhe or "sem resposta"))
        return resultado
    resultado["postado"] = True
    # Limpeza: as 5 imagens mais novas ficam (print ou
    # foto/legenda velhos saem; zip/carta/log nao).
    apagados, falhas, erro_listar = \
        _limpar_imagens_correio(
            rodar, rclone, remoto, {nome},
            pasta_dados=pasta_dados)
    resultado["apagados"] = apagados
    if erro_listar:
        resultado["erro"] = (
            "postei o print, mas nao consegui listar "
            "o correio pra apagar os velhos")
        return resultado
    resultado["limpeza_ok"] = falhas == 0
    if falhas:
        resultado["erro"] = (
            "postei o print, mas %d imagem(ns) "
            "velha(s) nao sairam do correio" % falhas)
    return resultado


def postar_foto(caminho_local, legenda, agora=None,
                pasta_dados=None, runner=None,
                caminho_rclone=None):
    """Sobe a foto dos olhos que o Senhor pediu pro
    correio COM a legenda dela (v7.5.8, frase dele:
    'Manda a foto pro correio'): foto-quarto-data-
    hora.jpg + foto-quarto-data-hora.md de mesmo
    nome-base (a legenda, filtrada anti-segredo, pra
    Muse ler os dois juntos) e apaga foto/print/
    legenda velhos alem das 5 — as 5 mais novas
    ficam. Zip/carta/log/diario/pedido nunca sao
    tocados. Temporario da legenda apagado sempre.
    Devolve {postado, nome, nome_legenda, apagados,
    limpeza_ok, erro}; nunca levanta."""
    import tempfile
    resultado = {"postado": False, "nome": "",
                 "nome_legenda": "", "apagados": [],
                 "limpeza_ok": False, "erro": ""}
    agora = agora or datetime.now()
    base = "foto-quarto-%s" % agora.strftime(
        "%Y%m%d-%H%M%S")
    nome = base + ".jpg"
    nome_legenda = base + ".md"
    resultado["nome"] = nome
    resultado["nome_legenda"] = nome_legenda
    try:
        tamanho = os.path.getsize(caminho_local)
    except Exception:
        tamanho = 0
    if tamanho <= 0:
        resultado["erro"] = "foto vazia, nao postei"
        return resultado
    legenda_limpa, _removidas = texto_seguro(legenda)
    if not legenda_limpa:
        legenda_limpa = "Foto do quarto, Senhor."
    texto_legenda = (
        "# Legenda da foto — %s\n\n%s\n\n"
        "Foto: %s (mesmo nome-base, nesta pasta).\n"
        % (agora.strftime("%d/%m/%Y %H:%M"),
           legenda_limpa, nome))
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    fd, caminho_legenda = tempfile.mkstemp(
        prefix="ultron-legenda-", suffix=".md")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(texto_legenda)
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho_local,
            "%s:%s/%s" % (remoto, PASTA_REMOTA, nome),
            "--timeout", "30s"])
        if not ok:
            resultado["erro"] = (
                "rclone nao subiu a foto (%s)"
                % (detalhe or "sem resposta"))
            return resultado
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho_legenda,
            "%s:%s/%s" % (remoto, PASTA_REMOTA,
                          nome_legenda),
            "--timeout", "30s"])
        if not ok:
            resultado["erro"] = (
                "subi a foto, mas a legenda nao foi "
                "(%s)" % (detalhe or "sem resposta"))
            return resultado
    finally:
        try:
            os.unlink(caminho_legenda)
        except Exception:
            pass
    resultado["postado"] = True
    apagados, falhas, erro_listar = \
        _limpar_imagens_correio(
            rodar, rclone, remoto,
            {nome, nome_legenda},
            pasta_dados=pasta_dados)
    resultado["apagados"] = apagados
    if erro_listar:
        resultado["erro"] = (
            "postei a foto com a legenda, mas nao "
            "consegui listar o correio pra apagar "
            "as velhas")
        return resultado
    resultado["limpeza_ok"] = falhas == 0
    if falhas:
        resultado["erro"] = (
            "postei a foto com a legenda, mas %d "
            "imagem(ns) velha(s) nao sairam do "
            "correio" % falhas)
    return resultado


def postar_teste_extremo(caminho_local, tipo, legenda,
                         agora=None, pasta_dados=None,
                         runner=None,
                         caminho_rclone=None):
    """Sobe imagem do teste extremo (v7.21.5) com
    legenda: teste-extremo-google/planta-data-hora
    .(png|jpg) + .md de mesmo nome-base, pra Muse
    ver. Mesma retencao de 5 imagens; zip/carta/
    log nunca tocados. Nunca levanta."""
    import tempfile
    resultado = {"postado": False, "nome": "",
                 "nome_legenda": "", "apagados": [],
                 "limpeza_ok": False, "erro": ""}
    tipo = "planta" if tipo == "planta" else "google"
    agora = agora or datetime.now()
    try:
        with open(caminho_local, "rb") as _f:
            cabeca = _f.read(12)
        tamanho = os.path.getsize(caminho_local)
    except Exception:
        cabeca, tamanho = b"", 0
    if cabeca.startswith(b"\x89PNG\r\n\x1a\n"):
        ext = "png"
    elif cabeca.startswith(b"\xff\xd8\xff"):
        ext = "jpg"
    else:
        resultado["erro"] = "imagem invalida, nao postei"
        return resultado
    if tamanho <= 0:
        resultado["erro"] = "imagem vazia, nao postei"
        return resultado
    base = "teste-extremo-%s-%s" % (
        tipo, agora.strftime("%Y%m%d-%H%M%S"))
    nome = base + "." + ext
    nome_legenda = base + ".md"
    resultado["nome"] = nome
    resultado["nome_legenda"] = nome_legenda
    legenda_limpa, _removidas = texto_seguro(legenda)
    if not legenda_limpa:
        legenda_limpa = "Imagem do teste extremo."
    texto_legenda = (
        "# Legenda do teste extremo — %s\n\n%s\n\n"
        "Imagem: %s (mesmo nome-base, nesta pasta).\n"
        % (agora.strftime("%d/%m/%Y %H:%M"),
           legenda_limpa, nome))
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    fd, caminho_legenda = tempfile.mkstemp(
        prefix="ultron-legenda-", suffix=".md")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(texto_legenda)
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho_local,
            "%s:%s/%s" % (remoto, PASTA_REMOTA, nome),
            "--timeout", "30s"])
        if not ok:
            resultado["erro"] = (
                "rclone nao subiu a imagem (%s)"
                % (detalhe or "sem resposta"))
            return resultado
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho_legenda,
            "%s:%s/%s" % (remoto, PASTA_REMOTA,
                          nome_legenda),
            "--timeout", "30s"])
        if not ok:
            resultado["erro"] = (
                "subi a imagem, mas a legenda nao "
                "foi (%s)" % (detalhe or "sem resposta"))
            return resultado
    finally:
        try:
            os.unlink(caminho_legenda)
        except Exception:
            pass
    resultado["postado"] = True
    apagados, falhas, erro_listar = \
        _limpar_imagens_correio(
            rodar, rclone, remoto,
            {nome, nome_legenda},
            pasta_dados=pasta_dados)
    resultado["apagados"] = apagados
    if erro_listar:
        resultado["erro"] = (
            "postei a imagem, mas nao consegui "
            "listar o correio pra apagar as velhas")
        return resultado
    resultado["limpeza_ok"] = falhas == 0
    if falhas:
        resultado["erro"] = (
            "postei a imagem, mas %d imagem(ns) "
            "velha(s) nao sairam do correio" % falhas)
    return resultado


def postar_pacote_prints(arquivos, indice_texto,
                         agora=None, pasta_dados=None,
                         runner=None,
                         caminho_rclone=None):
    """Sobe o pacote print-abas (v7.11.5): cada
    print vira print-abas-AAAAMMDD-HHMMSS-NN-slug
    .png + print-abas-...-indice.md, pra Muse ver
    todas as abas e corrigir bugs. arquivos =
    [(caminho_local, slug)]. Retenção: só o
    conjunto mais novo fica e o total segue a
    regra das 5 imagens (conjunto = um item);
    zip/carta/log/diário nunca tocados. Índice
    passa pelo filtro anti-segredo. Devolve
    {postado, nomes, nome_indice, apagados,
    limpeza_ok, erro}; nunca levanta."""
    import tempfile
    resultado = {"postado": False, "nomes": [],
                 "nome_indice": "", "apagados": [],
                 "limpeza_ok": False, "erro": ""}
    agora = agora or datetime.now()
    carimbo = agora.strftime("%Y%m%d-%H%M%S")
    validos = []
    for caminho, slug in arquivos or []:
        try:
            if os.path.getsize(caminho) > 0:
                validos.append((caminho, slug))
        except Exception:
            pass
    if not validos:
        resultado["erro"] = "pacote vazio, nao postei"
        return resultado
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    nomes = []
    for numero, (caminho, slug) in enumerate(
            validos, 1):
        slug_limpo = re.sub(
            r"[^a-z0-9-]+", "-",
            str(slug or "aba").lower()).strip("-") \
            or "aba"
        nome = "print-abas-%s-%02d-%s.png" % (
            carimbo, numero, slug_limpo)
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho,
            "%s:%s/%s" % (remoto, PASTA_REMOTA, nome),
            "--timeout", "30s"])
        if not ok:
            resultado["nomes"] = nomes
            resultado["erro"] = (
                "rclone nao subiu o print %s (%s)"
                % (nome, detalhe or "sem resposta"))
            return resultado
        nomes.append(nome)
    resultado["nomes"] = nomes
    nome_indice = "print-abas-%s-indice.md" % carimbo
    resultado["nome_indice"] = nome_indice
    indice_limpo, _rem = texto_seguro(
        indice_texto or "")
    fd, caminho_indice = tempfile.mkstemp(
        prefix="ultron-indice-abas-", suffix=".md")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(indice_limpo or
                    "# Print de todas as abas\n")
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho_indice,
            "%s:%s/%s" % (remoto, PASTA_REMOTA,
                          nome_indice),
            "--timeout", "30s"])
        if not ok:
            resultado["erro"] = (
                "subi os prints, mas o indice nao "
                "foi (%s)" % (detalhe or "sem resposta"))
            return resultado
    finally:
        try:
            os.unlink(caminho_indice)
        except Exception:
            pass
    resultado["postado"] = True
    apagados, falhas, erro_listar = \
        _limpar_imagens_correio(
            rodar, rclone, remoto,
            set(nomes) | {nome_indice},
            pasta_dados=pasta_dados)
    resultado["apagados"] = apagados
    if erro_listar:
        resultado["erro"] = (
            "postei o pacote, mas nao consegui "
            "listar o correio pra apagar o conjunto "
            "velho")
        return resultado
    resultado["limpeza_ok"] = falhas == 0
    if falhas:
        resultado["erro"] = (
            "postei o pacote, mas %d imagem(ns) "
            "velha(s) nao sairam do correio" % falhas)
    return resultado


def postar_indice_prints(indice_texto, agora=None,
                         pasta_dados=None, runner=None,
                         caminho_rclone=None):
    """So o indice leve dos prints das abas
    (v7.11.6): as imagens foram pro Telegram do
    dono; no correio fica o resumo .md (data,
    versao, abas, falhas) sem duplicar o pacote
    pesado. Retencao igual: so o conjunto
    print-abas mais novo fica (o indice novo
    aposenta pacote velho), zip/carta/log nunca
    tocados. Indice passa pelo filtro
    anti-segredo. Nunca levanta."""
    import tempfile
    resultado = {"postado": False, "nome_indice": "",
                 "apagados": [], "limpeza_ok": False,
                 "erro": ""}
    agora = agora or datetime.now()
    carimbo = agora.strftime("%Y%m%d-%H%M%S")
    nome_indice = "print-abas-%s-indice.md" % carimbo
    resultado["nome_indice"] = nome_indice
    rodar = runner or _rodar
    rclone, remoto, erro = detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        resultado["erro"] = erro
        return resultado
    indice_limpo, _rem = texto_seguro(
        indice_texto or "")
    fd, caminho_indice = tempfile.mkstemp(
        prefix="ultron-indice-abas-", suffix=".md")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(indice_limpo or
                    "# Print de todas as abas\n")
        ok, detalhe = _copiar(rodar, [
            rclone, "copyto", caminho_indice,
            "%s:%s/%s" % (remoto, PASTA_REMOTA,
                          nome_indice),
            "--timeout", "30s"])
        if not ok:
            resultado["erro"] = (
                "rclone nao subiu o indice (%s)"
                % (detalhe or "sem resposta"))
            return resultado
    finally:
        try:
            os.unlink(caminho_indice)
        except Exception:
            pass
    resultado["postado"] = True
    apagados, falhas, erro_listar = \
        _limpar_imagens_correio(
            rodar, rclone, remoto, {nome_indice},
            pasta_dados=pasta_dados)
    resultado["apagados"] = apagados
    if erro_listar:
        resultado["erro"] = (
            "postei o indice, mas nao consegui "
            "listar o correio pra apagar o conjunto "
            "velho")
        return resultado
    resultado["limpeza_ok"] = falhas == 0
    if falhas:
        resultado["erro"] = (
            "postei o indice, mas %d imagem(ns) "
            "velha(s) nao sairam do correio" % falhas)
    return resultado
