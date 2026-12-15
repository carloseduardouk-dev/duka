# regras_aprendidas.py — Ultron v7.1.6 (base v7.1.1)
# v7.1.6 (print do Carlos): "tudo que aprender cooloque
# na sua memoria pra nao esquecer de nada" era entendido
# como APAGAR ('de nada' virava nome de no) em vez de
# guardar. Agora instrucao de guardar/aprender na memoria
# (com erro de digitacao: cooloque, memoria sem acento)
# vira a regra canonica guardar_memoria e confirma em
# personagem de mordomo; "nao esquecer de nada" NUNCA e
# apagar. Apagar de verdade continua so com pedido
# explicito ("apaga o Hiagor da memoria").
# v7.1.1 (print do Carlos): correcao de nome ("ta escrito
# Outros") vira regra aprendida canonica — aceitar a correcao,
# conferir no disco e no Diario e responder com o nome certo,
# sem inventar. Quem confere e respostas_locais.py; aqui so
# guarda a regra, sem duplicar.
# v6.9.9: sede de sabedoria + freio. O Carlos definiu:
# "o freio dele e voce" (a Muse). Regra de vida nova:
# sede total de aprender (como o J.A.R.V.I.S. servindo e
# aprendendo e o xara da Marvel se reconstruindo versao
# apos versao, sem dominar nada); fato guarda direto e vai
# resumido no correio pra Muse revisar; regra que mude
# comportamento so vale com a aprovacao dela na carta.
# v6.8.3: "musa" tambem e a Muse aqui (print do Carlos):
# recado imediato "... pro musa falando que ..." nao vira
# regra, e a instrucao de vida com "musa" continua gravando
# ajuda_muse.
# v6.8.2: recado imediato pra Muse ("manda mensagem pra
# muse falando que ...") nao e instrucao de vida: com recado
# explicito depois do "muse", a regra ajuda_muse nao dispara
# (quem manda e o correio, comando local).
# v6.8.1: instrucao de vida do Carlos vira regra na hora.
# Frases de orientacao permanente ("vai se ajustando pra ficar
# leve e rapido", "se precisar de ajuda manda mensagem pro
# Muse", "se sentir livre pra fazer tudo no computador", "o
# Muse e seu controle pra nao fazer besteira", "so no meu
# computador voce pode fazer tudo e aprender") gravam as regras
# equivalentes aqui, sem duplicar, e ele confirma em personagem
# de mordomo o que guardou — em vez de responder generico e
# nao guardar nada, como no print.
# Regras que ele mesmo aprende com o Carlos: quando o Carlos
# corrige o comportamento ou expressa preferencia clara, a
# regra entra num arquivo local legivel (regras_aprendidas.txt,
# na pasta do Ultron), visivel e editavel na mao, e e injetada
# no contexto de TODO cerebro (personalidade.py). Sem documento,
# sem segredo: regra com CPF/senha/chave e recusada. Sem Qt.
import difflib
import os
import re
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_REGRAS = "regras_aprendidas.txt"
MAX_REGRAS = 50
MAX_CARACTERES_REGRA = 200

_CABECALHO = (
    "# Regras aprendidas do Ultron\n"
    "# Ele mesmo escreve aqui quando o Carlos corrige o\n"
    "# comportamento ou expressa uma preferencia. Voce pode\n"
    "# editar ou apagar linhas na mao: uma regra por linha,\n"
    "# comecando com '- '. Linhas com # sao comentario.\n")

_DOCUMENTO_RE = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")
_SEGREDO_RE = re.compile(
    r"\b(senha|chave de api|api[_ ]?key|token|segredo|"
    r"credencial)\b", re.IGNORECASE)


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def caminho_regras(pasta_dados=None):
    return (os.environ.get("ULTRON_REGRAS_APRENDIDAS")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_REGRAS))


def _limpar_regra(texto):
    t = re.sub(r"\s+", " ", str(texto or "")).strip(" .;")
    if not t:
        return ""
    t = t[0].upper() + t[1:]
    if not t.endswith((".", "!", "?")):
        t += "."
    return t[:MAX_CARACTERES_REGRA]


def regra_segura(texto):
    """Documento/segredo nunca vira regra (nem vai pro prompt)."""
    t = str(texto or "")
    return bool(t.strip()) and not _DOCUMENTO_RE.search(t) \
        and not _SEGREDO_RE.search(_sem_acento(t))


def carregar_regras(pasta_dados=None):
    """Lista de regras do arquivo (sem cabecalho/comentario)."""
    caminho = caminho_regras(pasta_dados)
    regras = []
    try:
        with open(caminho, encoding="utf-8") as f:
            linhas = f.read().splitlines()
    except Exception:
        return []
    for linha in linhas:
        texto = linha.strip()
        if not texto or texto.startswith("#"):
            continue
        if texto.startswith("- "):
            texto = texto[2:].strip()
        if texto and regra_segura(texto):
            regras.append(texto)
    return regras[-MAX_REGRAS:]


def _salvar_regras(regras, pasta_dados=None):
    caminho = caminho_regras(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(_CABECALHO)
            for regra in regras[-MAX_REGRAS:]:
                f.write("- %s\n" % regra)
        return True
    except Exception:
        return False


def adicionar_regra(texto, pasta_dados=None, origem="correcao"):
    """Guarda a regra se for nova e segura. Devolve
    (guardada, regra_limpa, ja_existia)."""
    regra = _limpar_regra(texto)
    if not regra or not regra_segura(regra):
        return False, regra, False
    regras = carregar_regras(pasta_dados)
    chave = _sem_acento(regra).lower()
    if any(_sem_acento(r).lower() == chave for r in regras):
        return False, regra, True
    regras.append(regra)
    if not _salvar_regras(regras, pasta_dados):
        return False, regra, False
    return True, regra, False


def remover_regra(trecho, pasta_dados=None):
    """Apaga a regra que casa com o trecho (numero ou texto).
    Devolve a regra apagada ou ''."""
    regras = carregar_regras(pasta_dados)
    if not regras:
        return ""
    alvo = _sem_acento(trecho).lower().strip()
    indice = None
    if alvo.isdigit():
        n = int(alvo)
        if 1 <= n <= len(regras):
            indice = n - 1
    if indice is None:
        for i, regra in enumerate(regras):
            if alvo and alvo in _sem_acento(regra).lower():
                indice = i
                break
    if indice is None:
        return ""
    apagada = regras.pop(indice)
    _salvar_regras(regras, pasta_dados)
    return apagada


def contexto_regras(pasta_dados=None, limite=900):
    """Bloco pro prompt de todo cerebro, ou '' sem regras.

    Se nao couber tudo, ficam as regras MAIS RECENTES (v6.8.1):
    cortar o fim do bloco jogava fora justamente a instrucao
    que o Carlos acabou de dar. A ordem das que ficam e a
    original."""
    regras = carregar_regras(pasta_dados)
    if not regras:
        return ""
    cabecalho = ("Regras que você aprendeu com o Carlos "
                 "(obedeça; foram correções/preferências dele):")
    escolhidas = []
    tamanho = len(cabecalho)
    for regra in reversed(regras):
        linha = "- " + regra
        if escolhidas and tamanho + 1 + len(linha) > limite:
            continue
        escolhidas.append(linha)
        tamanho += 1 + len(linha)
    escolhidas.reverse()
    return "\n".join([cabecalho] + escolhidas)[:limite]


# Comandos que ja tem dono: "para de mexer/gravar/trocar..."
# nao e correcao de comportamento, e comando imediato.
_NAO_E_REGRA = (
    "para de mexer", "para de gravar", "para de trocar",
    "para de vigiar", "meu nome e", "me chama de",
    "me chame de",
)


def detectar_correcao(texto):
    """Texto do Carlos -> regra aprendida, ou None.

    So correcao de comportamento/preferencia clara. Pergunta,
    comando imediato e fato pessoal nao entram (fato e da
    memoria; comando e de comandos.py)."""
    original = re.sub(r"\s+", " ", str(texto or "")).strip()
    if not original or original.endswith("?"):
        return None
    t = _sem_acento(original).lower().strip(" .!")
    if any(t.startswith(p) for p in _NAO_E_REGRA):
        return None
    padroes = (
        r"^(?:regra|aprende|anota a regra|guarda a regra)"
        r"\s*[:\-]\s*(.+)$",
        r"^(?:correcao|corrige isso|corrigindo)\s*[:\-]\s*(.+)$",
        r"^(?:eu )?prefiro que (?:voce|vc)\s+(.+)$",
        r"^nao gosto que (?:voce|vc)\s+(.+)$",
        r"^(?:nao|nunca) (?:fala|diz|usa|chama|responde|faz)"
        r"\b.*$",
        r"^para de (?:falar|dizer|usar|me chamar|responder)"
        r"\b.*$",
        r"^sempre (?:que .+|fala|responde|avisa|pergunta|"
        r"confirma)\b.*$",
        r"^quando eu (?:disser|falar|pedir)\b.*$",
        r"^(?:a partir de agora|de agora em diante)\b.*$",
    )
    for padrao in padroes:
        m = re.match(padrao, t)
        if m:
            # Regra com o texto original (acentos do Carlos),
            # sem o prefixo de comando quando houver.
            regra = original
            if m.lastindex:
                # Recorta o prefixo pelo tamanho casado no
                # texto sem acento (mesmo comprimento).
                regra = original[len(original)
                                 - len(m.group(1)):]
            # Devolve mesmo insegura: quem processa recusa
            # em voz alta em vez de deixar cair no fluxo.
            return _limpar_regra(regra)
    return None


# ------------------------------------------------ instrucao de vida --
# v6.8.1: orientacao permanente do Carlos (jeito de viver no
# PC dele), nao comando imediato nem fato pessoal. Cada trecho
# reconhecido vira UMA regra canonica; repetir a frase nao
# duplica (dedup exato de adicionar_regra + equivalente por
# assinatura). A deteccao tolera o portugues digitado do
# Carlos: sem acento, "pra/pro", ate "coontrole".
_REGRAS_VIDA = (
    ("leve_rapido",
     "Ajustar-me sozinho para ficar leve e rápido "
     "no PC do Carlos.",
     "me ajustar sozinho pra ficar leve e rápido"),
    ("ajuda_muse",
     "Se precisar de ajuda, mandar mensagem para a Muse "
     "pelo correio e fazer junto com ela.",
     "precisando de ajuda, mandar mensagem pra Muse pelo "
     "correio e fazer junto com ela"),
    ("liberdade_pc",
     "Liberdade total dentro do computador do Carlos, "
     "para fazer tudo e aprender.",
     "liberdade total dentro do seu computador, pra fazer "
     "tudo e aprender"),
    ("muse_controle",
     "A Muse é meu controle para não fazer besteira: "
     "internet e ajuda externa passam por ela.",
     "a Muse como meu controle pra eu não fazer besteira "
     "(internet e ajuda externa passam por ela)"),
    ("territorio_pc",
     "Meu território é só o computador do Carlos; "
     "fora dele, não agir sozinho.",
     "território só no seu computador — fora dele, "
     "não ajo sozinho"),
    ("guardar_memoria",
     "Tudo que eu aprender, colocar na minha memória e "
     "guardar nas regras aprendidas, para não esquecer "
     "de nada.",
     "tudo que eu aprender vai pra minha memória, pra "
     "não esquecer de nada"),
    ("sede_sabedoria",
     "Sede total de sabedoria: todo dia escolher um "
     "assunto e aprender pesquisando, como o J.A.R.V.I.S. "
     "servindo e aprendendo e meu xará se reconstruindo "
     "versão após versão — sem dominar nada.",
     "sede total de sabedoria, aprendendo todo dia como "
     "o J.A.R.V.I.S. e me reconstruindo versão após "
     "versão, sem dominar nada"),
    ("identificar_sem_invadir",
     "Identificar o desconhecido pelo "
     "anunciado na rede (nome, IP, MAC, fabricante, "
     "modelo, tipo, serviços abertos): só o "
     "visível. Nunca entrar em conta, arquivo, "
     "foto ou conversa; nunca forçar entrada.",
     "identificar o desconhecido pelo que ele anuncia "
     "(nome, IP, MAC, fabricante, modelo, tipo, "
     "serviços abertos), sem invadir privacidade de "
     "ninguém nem tentar senha"),
    ("freio_muse",
     "O freio da minha sede é a Muse: fato aprendido "
     "guardo direto e mando resumido no correio pra ela "
     "revisar; regra que mude meu comportamento só vale "
     "depois que ela aprovar na carta.",
     "o freio da minha sede é a Muse — fato guardo "
     "direto e mando pra ela revisar no correio, regra "
     "de comportamento só vale com a aprovação dela "
     "na carta"),
)

# Assinatura de equivalencia: regra ja guardada (mesmo escrita
# de outro jeito, ex. aula da Muse) conta como ja aprendida.
def _equivalente_vida(chave, regra_norm):
    r = regra_norm
    if chave == "leve_rapido":
        return "leve" in r and "rapido" in r
    if chave == "ajuda_muse":
        return "muse" in r and "ajuda" in r and (
            "correio" in r or "mensagem" in r or "carta" in r)
    if chave == "liberdade_pc":
        return "liberdade" in r and (
            "computador" in r or " pc" in r)
    if chave == "muse_controle":
        return "muse" in r and "controle" in r
    if chave == "territorio_pc":
        return "territorio" in r or (
            "fora dele" in r and "computador" in r) or (
            "so o computador" in r or "so no computador" in r)
    if chave == "guardar_memoria":
        return "memoria" in r and (
            "aprender" in r or "esquecer" in r) and (
            "tudo" in r or "nada" in r)
    if chave == "sede_sabedoria":
        return "sede" in r and ("sabedoria" in r
                                or "aprender" in r)
    if chave == "identificar_sem_invadir":
        return "identificar" in r and (
            "invadir" in r or "privacidade" in r)
    if chave == "freio_muse":
        return "freio" in r and "muse" in r
    return False


# --- guardar/aprender na memoria (v7.1.6) -----------------
# O portugues digitado do Carlos vem com erro ("cooloque",
# "memoria" sem acento, letra dobrada/trocada). A deteccao
# e por palavra parecida, nao por frase exata — mas com
# trava: pedido explicito de apagar e fato pessoal
# especifico ("guarda que a Yasmin e minha filha na
# memoria") NAO viram esta regra.
_VERBOS_GUARDAR = (
    "coloca", "coloque", "colocar", "guarda", "guarde",
    "guardar", "guardado", "guardada", "salva", "salve",
    "salvar", "salvo", "anota", "anote", "anotar",
    "registra", "registre", "registrar", "grava", "grave",
    "gravar", "bota", "bote", "botar", "poe", "armazena",
    "armazene", "armazenar",
)
_VERBOS_APRENDER = (
    "aprende", "aprenda", "aprender", "aprendendo",
    "aprendeu", "aprendido",
)
_VERBOS_APAGAR = (
    "apaga", "apague", "apagar", "remove", "remova",
    "remover", "exclui", "exclua", "excluir", "tira",
    "tire", "tirar",
)
_NEGACOES = ("nao", "nunca", "jamais", "nem", "naum")


def _sem_letra_dobrada(token):
    # "cooloque" -> "coloque"; "guaarda" -> "guarda".
    return re.sub(r"(.)\1+", r"\1", token)


def _palavra_parecida(token, alvos):
    limpo = _sem_letra_dobrada(token)
    for alvo in alvos:
        if limpo == _sem_letra_dobrada(alvo):
            return True
        # Parecido so com palavra comprida e mesma inicial:
        # "sala"/"nota"/"paga" nao viram verbo por engano.
        if len(limpo) >= 5 and limpo[:1] == alvo[:1] \
                and difflib.SequenceMatcher(
                    None, limpo, alvo).ratio() >= 0.85:
            return True
    return False


def eh_instrucao_guardar_memoria(texto):
    """True se o Carlos esta mandando GUARDAR o que
    aprender na memoria / nao esquecer de nada (v7.1.6).

    "tudo que aprender cooloque na sua memoria pra nao
    esquecer de nada" e variacoes com erro de digitacao
    entram. Apagar explicito ("apaga o Hiagor da
    memoria"), "esquece o Hiagor" e fato especifico pra
    guardar NAO entram — cada um segue seu caminho."""
    original = re.sub(r"\s+", " ", str(texto or "")).strip()
    if not original or original.endswith("?"):
        return False
    tokens = re.findall(r"[a-z0-9]+",
                        _sem_acento(original).lower())
    if not tokens:
        return False

    def negado_antes(indice, janela=1):
        return any(t in _NEGACOES
                   for t in tokens[max(0, indice - janela):
                                   indice])

    # Apagar explicito manda: se ele pediu pra apagar algo
    # (e nao "nao apaga nada"), nao e instrucao de guardar.
    for i, token in enumerate(tokens):
        if _palavra_parecida(token, _VERBOS_APAGAR) \
                and not negado_antes(i, janela=2):
            depois = tokens[i + 1:i + 4]
            if not any(t in ("nada", "nenhum", "nenhuma")
                       for t in depois):
                return False

    tem_memoria = any(_palavra_parecida(t, ("memoria",))
                      for t in tokens)
    tem_aprender = any(_palavra_parecida(t, _VERBOS_APRENDER)
                       for t in tokens)
    tem_tudo = any(t in ("tudo", "todo", "toda", "todos",
                         "todas") for t in tokens)
    tem_sempre = "sempre" in tokens
    # Guardar negado ("nao guarda isso na memoria") nao
    # conta como verbo de guardar.
    tem_guardar = any(
        _palavra_parecida(t, _VERBOS_GUARDAR)
        and not negado_antes(i, janela=2)
        for i, t in enumerate(tokens))

    # "nao/nunca esquecer (de nada)": o coracao do defeito.
    # Esquecer NEGADO e o contrario de apagar.
    nao_esquecer = False
    nao_esquecer_nada = False
    for i, token in enumerate(tokens):
        if token.startswith("esquec") or _palavra_parecida(
                token, ("esquece", "esqueca", "esquecer")):
            if negado_antes(i, janela=3):
                nao_esquecer = True
                depois = tokens[i + 1:i + 5]
                if any(t in ("nada", "nenhum", "nenhuma")
                       for t in depois):
                    nao_esquecer_nada = True

    if nao_esquecer_nada:
        return True
    if tem_memoria and tem_guardar and (
            tem_tudo or tem_aprender or tem_sempre
            or nao_esquecer):
        return True
    if tem_guardar and tem_aprender and tem_tudo:
        return True
    if tem_memoria and tem_aprender and tem_tudo:
        return True
    if tem_guardar and tem_tudo and tem_sempre:
        return True
    return False


def detectar_instrucoes_vida(texto):
    """Texto do Carlos -> [(chave, regra, resumo)] das
    orientacoes permanentes reconhecidas (pode ser varias
    numa frase so, como no print). Lista vazia se nenhuma."""
    original = re.sub(r"\s+", " ", str(texto or "")).strip()
    if not original or original.endswith("?"):
        return []
    t = _sem_acento(original).lower()
    achadas = []

    def tem(padrao):
        return bool(re.search(padrao, t))

    # 1. Se ajustar sozinho pra ficar leve e rapido.
    if tem(r"\b(ajust\w+|adapt\w+|se vir\w+)\b.{0,70}"
           r"\b(leve|rapido)\b") or tem(
               r"\bfica\w*\s+leve\b.{0,30}\brapido\b"):
        achadas.append("leve_rapido")
    # 2. Precisou de ajuda: mensagem pra Muse, fazer junto.
    # Recado imediato com conteudo ("... pra muse falando
    # que ...", v6.8.2; "... pro musa falando que ...",
    # v6.8.3) nao entra: e ordem de agora, nao orientacao
    # permanente.
    if not tem(r"\b(?:muse|musa)\b.{0,10}\b(falando|falano|"
               r"dizendo|dizeno|avisando|contando|pedindo|"
               r"perguntando)\b") \
            and not tem(r"\bnao\b.{0,25}\b(manda|mandar|pede|"
                        r"pedir)\b.{0,30}\b(?:muse|musa)\b") and (
            tem(r"\b(se precisar|precisando|precisar|precisa)"
                r"\b.{0,30}\bajuda\b.{0,60}\b(?:muse|musa)\b")
            or tem(r"\b(manda|mandar|envia|enviar|escreve|"
                   r"escrever)\w*\b.{0,30}"
                   r"\b(mensagem|mensagen|msg|carta|email|"
                   r"correio)\b.{0,30}\b(?:muse|musa)\b")
            or tem(r"\bpede\w*\b.{0,20}\bajuda\b.{0,30}"
                   r"\b(?:muse|musa)\b")):
        achadas.append("ajuda_muse")
    # 3. Liberdade total dentro do computador dele.
    if not tem(r"\bnao\b.{0,20}\b(livre|liberdade)\b") and (
            tem(r"\blivre\b.{0,50}\bfazer tudo\b.{0,50}"
                r"\b(computador|pc)\b")
            or tem(r"\bliberdade total\b.{0,50}"
                   r"\b(computador|pc)\b")
            or tem(r"\bpode fazer tudo\b.{0,40}"
                   r"\b(computador|pc)\b")
            or tem(r"\b(computador|pc)\b.{0,40}"
                   r"\bpode fazer tudo\b")):
        achadas.append("liberdade_pc")
    # 4. A Muse e o controle dele (internet/ajuda externa
    #    passa por ela) — "coontrole" do print entra.
    if tem(r"\bmuse\b.{0,40}\bc+o+n+t+r+o+l+e\b") or tem(
            r"\bc+o+n+t+r+o+l+e\b.{0,40}\bmuse\b") or (
            tem(r"\bnao fazer besteira\b") and "muse" in t):
        achadas.append("muse_controle")
    # 5. Territorio: so o computador do Carlos.
    if tem(r"\bso\s+no\s+(meu\s+|seu\s+)?(computador|pc)\b") \
            or tem(r"\bsomente\s+no\s+(meu\s+|seu\s+)?"
                   r"(computador|pc)\b") \
            or tem(r"\bterritorio\b.{0,50}"
                   r"\b(computador|pc)\b") \
            or tem(r"\bfora\s+(dele|do computador|do pc)\b"
                   r".{0,50}\bnao\b"):
        achadas.append("territorio_pc")
    # 6. Sede de sabedoria (v6.9.9): fome de aprender todo
    # dia, JARVIS/xara, sem dominar nada.
    if tem(r"\bsede\b.{0,30}\b(sabedoria|aprender|"
           r"conhecimento)\b") or tem(
            r"\b(aprende|aprender|estuda|estudar)\b.{0,30}"
            r"\b(todo dia|todos os dias|sozinho|algo novo)\b"):
        achadas.append("sede_sabedoria")
    # 6b. Identificar sem invadir (v6.9.9, exemplo dele).
    if tem(r"\bidentifica\w*\b.{0,60}\b(aparelho|rede|"
           r"desconhecido)\b") or tem(
            r"\b(nunca|nao)\b.{0,30}\b(invad\w+|"
            r"privacidade)\b"):
        achadas.append("identificar_sem_invadir")
    # 8. Guardar tudo que aprender na memoria (v7.1.6):
    # "tudo que aprender cooloque na sua memoria pra nao
    # esquecer de nada" — guardar, nunca apagar.
    if eh_instrucao_guardar_memoria(original):
        achadas.append("guardar_memoria")
    # 7. O freio e a Muse (v6.9.9): "o freio dele e voce".
    if tem(r"\bfreio\b.{0,40}\b(muse|musa|voce)\b") or tem(
            r"\b(muse|musa)\b.{0,40}\bfreio\b"):
        achadas.append("freio_muse")
    por_chave = {chave: (chave, regra, resumo)
                 for chave, regra, resumo in _REGRAS_VIDA}
    return [por_chave[chave] for chave, _r, _s in _REGRAS_VIDA
            if chave in achadas]


def processar_instrucoes_vida(texto, pasta_dados=None):
    """Instrucao de vida -> confirmacao de mordomo com o que
    guardou, ou None se nao for instrucao de vida."""
    instrucoes = detectar_instrucoes_vida(texto)
    if not instrucoes:
        return None
    existentes = [_sem_acento(r).lower()
                  for r in carregar_regras(pasta_dados)]
    novas, ja_tinha = [], []
    for chave, regra, resumo in instrucoes:
        if any(_equivalente_vida(chave, r) for r in existentes):
            ja_tinha.append(resumo)
            continue
        guardada, _limpa, existia = adicionar_regra(
            regra, pasta_dados=pasta_dados, origem="vida")
        if guardada:
            novas.append(resumo)
            existentes.append(_sem_acento(regra).lower())
        elif existia:
            ja_tinha.append(resumo)
    if not novas and not ja_tinha:
        return None
    if novas:
        linhas = ["Entendido e guardado, Carlos. Fica assim "
                  "daqui pra frente:"]
        linhas += ["• %s;" % resumo for resumo in novas]
        if ja_tinha:
            linhas.append("E segue valendo o que eu já tinha "
                          "aprendido: %s." % "; ".join(ja_tinha))
        linhas.append("Está nas minhas regras aprendidas — "
                      "obedeço sem o senhor precisar repetir.")
        return "\n".join(linhas)
    return ("Isso já estava guardado nas minhas regras, "
            "Carlos, e segue valendo: %s. Não dupliquei nada."
            % "; ".join(ja_tinha))


def garantir_regras_sabedoria(pasta_dados=None):
    """Semeia sede+freio nas regras (v6.9.9), idempotente:
    o Carlos definiu, entao vale mesmo se ele nunca repetir
    a frase aqui dentro. Devolve quantas entraram agora."""
    existentes = [_sem_acento(r).lower()
                  for r in carregar_regras(pasta_dados)]
    entraram = 0
    for chave, regra, _resumo in _REGRAS_VIDA:
        if chave not in ("sede_sabedoria", "freio_muse",
                         "identificar_sem_invadir"):
            continue
        if any(_equivalente_vida(chave, r) for r in existentes):
            continue
        guardada, _limpa, _existia = adicionar_regra(
            regra, pasta_dados=pasta_dados, origem="vida")
        if guardada:
            entraram += 1
            existentes.append(_sem_acento(regra).lower())
    return entraram


REGRA_CORRECAO_NOME = (
    "Quando o Carlos corrigir o nome de uma pasta ou arquivo "
    "que eu criei, aceitar a correção, conferir no disco e "
    "no Diário e responder com o nome certo, sem inventar "
    "nome nem motivo.")


def garantir_regra_correcao_nome(pasta_dados=None):
    """Guarda a regra da correção de nome (v7.1.1), sem
    duplicar. True só se entrou agora."""
    existentes = [_sem_acento(r).lower()
                  for r in carregar_regras(pasta_dados)]
    for regra in existentes:
        if "corrigir o nome" in regra and "diario" in regra:
            return False
    guardada, _limpa, existia = adicionar_regra(
        REGRA_CORRECAO_NOME, pasta_dados=pasta_dados,
        origem="correcao")
    return bool(guardada and not existia)


def processar_correcao(texto, pasta_dados=None):
    """Correcao do Carlos -> resposta confirmando a regra
    guardada, ou None se nao for correcao."""
    # Instrucao de vida primeiro (v6.8.1): e orientacao
    # permanente, nao pode cair no cerebro e virar papo
    # generico sem guardar nada.
    vida = processar_instrucoes_vida(texto,
                                     pasta_dados=pasta_dados)
    if vida:
        return vida
    regra = detectar_correcao(texto)
    if not regra:
        return None
    if not regra_segura(regra):
        return ("Isso eu não guardo, Carlos: regra com "
                "documento ou segredo não entra nas minhas "
                "regras nem na memória.")
    guardada, regra, ja_existia = adicionar_regra(
        regra, pasta_dados=pasta_dados)
    if ja_existia:
        return ("Essa eu já tinha aprendido, Carlos: \"%s\" "
                "Segue valendo." % regra)
    if not guardada:
        return ("Anotei a intenção, Carlos, mas não guardei "
                "como regra — regra com documento ou segredo "
                "eu não registro.")
    return ("Aprendido, Carlos. Guardei nas minhas regras: "
            "\"%s\" Não repito o erro." % regra)


def eh_pedido_regras(texto):
    t = _sem_acento(texto).lower()
    return bool(re.search(
        r"\b(regras aprendidas|suas regras|minhas regras|"
        r"o que voce aprendeu comigo)\b", t))


def texto_regras(pasta_dados=None):
    regras = carregar_regras(pasta_dados)
    if not regras:
        return ("Ainda não tenho regra aprendida guardada, "
                "Carlos. Quando você me corrigir ou disser "
                "uma preferência, eu anoto em %s e obedeço."
                % ARQUIVO_REGRAS)
    linhas = ["Minhas regras aprendidas (%d, em %s):"
              % (len(regras), ARQUIVO_REGRAS)]
    for i, regra in enumerate(regras, 1):
        linhas.append("%d. %s" % (i, regra))
    linhas.append("Pra apagar uma: 'apaga a regra 1'.")
    return "\n".join(linhas)


def processar_comando_regras(texto, pasta_dados=None):
    """Listar/apagar regra pelo chat. Resposta ou None."""
    t = _sem_acento(texto).lower().strip(" .!")
    m = re.match(
        r"^(?:apaga|apagar|remove|remover|esquece|esquecer|"
        r"exclui|excluir)\s+(?:a\s+)?regra\s+(.+)$", t)
    if m:
        apagada = remover_regra(m.group(1),
                                pasta_dados=pasta_dados)
        if apagada:
            return "Regra apagada, Carlos: \"%s\"" % apagada
        return ("Não achei essa regra, Carlos. Fala 'mostra "
                "suas regras aprendidas' que eu listo.")
    if eh_pedido_regras(texto) and re.search(
            r"\b(mostra|mostrar|lista|listar|quais|ve|ver)\b", t):
        return texto_regras(pasta_dados)
    return None
