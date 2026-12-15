# rotinas_gatilho.py — Ultron v7.1.8
# Rotinas por palavra-gatilho nomeadas ("bom dia, Ultron",
# "modo estudo", "cheguei"): o Carlos nomeia a frase e escolhe
# acoes do catalogo seguro abaixo (so o que o Ultron ja sabe
# fazer sem inventar comando). Reconhecimento deterministico,
# antes do cerebro, na Conversa e no Telegram (mesmo caminho),
# tolerando parafrase e erro de digitacao. Dados locais em
# rotinas_gatilho.json (nunca vem do zip; ver atualizador.py).
# Sem Qt aqui: a tela mora em rotinas_tela.py e quem executa de
# verdade e o entalho (executor injetado), pra este modulo ser
# testavel sem tela e sem tocar no PC de ninguem.
import difflib
import json
import os
import re
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "rotinas_gatilho.json"

# Catalogo seguro de acoes de rotina: id -> rotulo curto.
# Cada id tem executor real no entalho (_executar_acao_rotina);
# id fora daqui nunca executa, mesmo vindo de arquivo editado
# na mao. Organizar Downloads usa o catalogo fechado do Modo
# Vivo (organizar_downloads, com Diario e desfazer); nada aqui
# apaga arquivo do sistema nem desliga o PC.
ACOES = {
    "clima": "Clima de Itaguaí",
    "noticias": "Manchetes do Jornal do Dia",
    "agenda": "Agenda de hoje",
    "briefing": "Briefing da manhã (correio)",
    "saude_pc": "Como tá meu PC",
    "musica": "Tocar música (Spotify)",
    "organizar_downloads": "Organizar Downloads",
    "abrir_navegador": "Abrir navegador",
    "abrir_arquivos": "Abrir arquivos",
    "abrir_terminal": "Abrir terminal",
    "abrir_editor": "Abrir editor de texto",
    "abrir_spotify": "Abrir Spotify",
    "cena_cheguei": "Cena Casa: Cheguei",
    "modo_discreto": "Entrar no modo discreto",
}

EXEMPLOS = [
    {"nome": "Bom dia", "gatilho": "bom dia ultron",
     "acoes": ["clima", "briefing", "agenda", "noticias"],
     "ligada": True, "exemplo": True},
    {"nome": "Modo estudo", "gatilho": "modo estudo",
     "acoes": ["abrir_editor", "abrir_navegador", "agenda"],
     "ligada": True, "exemplo": True},
    {"nome": "Cheguei", "gatilho": "cheguei",
     "acoes": ["cena_cheguei", "clima", "musica"],
     "ligada": True, "exemplo": True},
]

MAX_ROTINAS = 12
MAX_ACOES = 8


def _sem_acento(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in texto
                   if not unicodedata.combining(c))


def normalizar(texto):
    """Minuscula, sem acento, sem pontuacao, espacos simples."""
    t = _sem_acento(texto).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_ROTINAS_GATILHO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO)


def _limpar_rotina(bruta):
    if not isinstance(bruta, dict):
        return None
    nome = str(bruta.get("nome") or "").strip()[:40]
    gatilho = normalizar(bruta.get("gatilho") or nome)[:60]
    if not nome or not gatilho:
        return None
    acoes = []
    for acao in bruta.get("acoes") or []:
        if acao in ACOES and acao not in acoes:
            acoes.append(acao)
    return {"nome": nome, "gatilho": gatilho,
            "acoes": acoes[:MAX_ACOES],
            "ligada": bool(bruta.get("ligada", True)),
            "exemplo": bool(bruta.get("exemplo"))}


def carregar(pasta=None):
    """Lista de rotinas. Sem arquivo ainda: os 3 exemplos
    prontos (sem gravar nada ate ele mexer). Arquivo estragado
    nao quebra: volta pros exemplos, sem apagar o arquivo."""
    caminho = _caminho(pasta)
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        brutas = dados.get("rotinas") if isinstance(dados, dict) \
            else dados
        rotinas = [r for r in (_limpar_rotina(b)
                               for b in (brutas or [])) if r]
        return rotinas[:MAX_ROTINAS]
    except FileNotFoundError:
        return [dict(r, acoes=list(r["acoes"])) for r in EXEMPLOS]
    except Exception:
        return [dict(r, acoes=list(r["acoes"])) for r in EXEMPLOS]


def salvar(rotinas, pasta=None):
    limpas = [r for r in (_limpar_rotina(b)
                          for b in (rotinas or [])) if r]
    caminho = _caminho(pasta)
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump({"rotinas": limpas[:MAX_ROTINAS]}, f,
                  ensure_ascii=False, indent=2)
    return limpas[:MAX_ROTINAS]


def _mesmo_gatilho(a, b):
    return normalizar(a) == normalizar(b)


def criar_ou_editar(nome, gatilho, acoes, pasta=None,
                    nome_antigo=None):
    """Cria ou edita (pelo nome antigo ou pelo gatilho).
    Devolve (ok, texto, rotinas). Gatilho repetido em outra
    rotina e recusado com explicacao, nunca sobrescreve."""
    nome = str(nome or "").strip()[:40]
    gatilho_limpo = normalizar(gatilho or nome)
    if not nome or not gatilho_limpo:
        return False, ("Preciso de um nome e da frase-gatilho, "
                       "Carlos — tipo: nome 'Bom dia', gatilho "
                       "'bom dia ultron'."), carregar(pasta)
    acoes_limpa = [a for a in (acoes or []) if a in ACOES]
    if not acoes_limpa:
        return False, ("Escolhe pelo menos uma ação do "
                       "catálogo, Carlos — rotina vazia não "
                       "faz nada."), carregar(pasta)
    rotinas = carregar(pasta)
    alvo = None
    for i, r in enumerate(rotinas):
        if nome_antigo and normalizar(r["nome"]) == \
                normalizar(nome_antigo):
            alvo = i
        elif _mesmo_gatilho(r["gatilho"], gatilho_limpo) and \
                normalizar(r["nome"]) != normalizar(
                    nome_antigo or nome):
            return False, ("Esse gatilho já é da rotina "
                           "'%s', Carlos — troca a frase ou "
                           "edita aquela." % r["nome"]), rotinas
    nova = {"nome": nome, "gatilho": gatilho_limpo,
            "acoes": acoes_limpa[:MAX_ACOES], "ligada": True,
            "exemplo": False}
    if alvo is None:
        # Mesmo nome = edicao daquela rotina.
        for i, r in enumerate(rotinas):
            if normalizar(r["nome"]) == normalizar(nome):
                alvo = i
                break
    if alvo is None:
        if len(rotinas) >= MAX_ROTINAS:
            return False, ("Já são %d rotinas, Carlos — apaga "
                           "uma antes de criar outra."
                           % MAX_ROTINAS), rotinas
        rotinas.append(nova)
        texto = ("Rotina '%s' criada, Carlos: diz '%s' que eu "
                 "faço %s." % (nome, gatilho_limpo,
                               ", ".join(ACOES[a].lower()
                                         for a in nova["acoes"])))
    else:
        nova["ligada"] = rotinas[alvo].get("ligada", True)
        rotinas[alvo] = nova
        texto = ("Rotina '%s' atualizada, Carlos: gatilho "
                 "'%s', %d ação(ões)."
                 % (nome, gatilho_limpo, len(nova["acoes"])))
    return True, texto, salvar(rotinas, pasta)


def apagar(nome_ou_gatilho, pasta=None):
    rotinas = carregar(pasta)
    alvo = normalizar(nome_ou_gatilho)
    restantes = [r for r in rotinas
                 if normalizar(r["nome"]) != alvo
                 and normalizar(r["gatilho"]) != alvo]
    if len(restantes) == len(rotinas):
        return False, ("Não achei rotina '%s', Carlos — "
                       "confere o nome em Configuracoes -> Rotinas."
                       % str(nome_ou_gatilho)[:40]), rotinas
    salvar(restantes, pasta)
    return True, ("Rotina apagada, Carlos. As outras "
                  "continuam como estavam."), restantes


def alternar(nome_ou_gatilho, ligada=None, pasta=None):
    rotinas = carregar(pasta)
    alvo = normalizar(nome_ou_gatilho)
    for r in rotinas:
        if normalizar(r["nome"]) == alvo or \
                normalizar(r["gatilho"]) == alvo:
            r["ligada"] = (not r["ligada"]) if ligada is None \
                else bool(ligada)
            salvar(rotinas, pasta)
            return True, ("Rotina '%s' %s, Carlos."
                          % (r["nome"],
                             "ligada" if r["ligada"]
                             else "desligada")), rotinas
    return False, "Não achei essa rotina, Carlos.", rotinas


# --------------------------------------------------- reconhecimento --
_PREFIXOS = ("ultron ", "ei ultron ", "oi ultron ",
             "ola ultron ", "por favor ", "ativa ",
             "ativar ", "liga ", "ligar ", "inicia ",
             "iniciar ", "comeca ", "comecar ", "executa ",
             "executar ", "roda ", "rodar ", "quero ",
             "bora ", "vamos de ", "entra no ", "entra na ",
             "entrar no ", "entrar na ")
_SUFIXOS = (" ultron", " por favor", " ai", " agora")


def _variantes(texto):
    """Formas comparaveis da frase: ela mesma e sem os
    prefixos/sufixos de conversa ('ei Ultron, ativa o modo
    estudo por favor' -> 'modo estudo')."""
    base = normalizar(texto)
    formas = {base}
    fila = [base]
    while fila:
        atual = fila.pop()
        for pre in _PREFIXOS:
            if atual.startswith(pre):
                nova = atual[len(pre):].strip()
                # "ativa o modo estudo" -> tira artigo solto
                nova = re.sub(r"^(o|a|os|as) ", "", nova)
                if nova and nova not in formas:
                    formas.add(nova)
                    fila.append(nova)
        for suf in _SUFIXOS:
            if atual.endswith(suf):
                nova = atual[:-len(suf)].strip()
                if nova and nova not in formas:
                    formas.add(nova)
                    fila.append(nova)
    return formas


def _parecido(a, b):
    """Igual, ou erro de digitacao pequeno (1-2 letras) numa
    frase curta. Frase longa demais nao casa por semelhanca:
    conversa livre nao dispara rotina sem querer."""
    if a == b:
        return True
    if len(a) < 4 or len(b) < 4:
        return False
    if abs(len(a) - len(b)) > 3:
        return False
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.86


def reconhecer(texto, pasta=None, rotinas=None):
    """Rotina disparada pela frase, ou None.

    Deterministico e conservador: a frase (com prefixo/sufixo
    de conversa) tem que ser o gatilho, o nome da rotina, ou
    um erro de digitacao pequeno disso. 'bom dia' sozinho NAO
    dispara 'bom dia ultron' (saudacao comum nao e ordem) —
    mas 'bom dia, Ultron' dispara, e 'cheguei' dispara.
    Rotina desligada nao dispara."""
    formas = _variantes(texto)
    if not formas or formas == {""}:
        return None
    for rotina in (rotinas if rotinas is not None
                   else carregar(pasta)):
        if not rotina.get("ligada", True):
            continue
        alvos = {normalizar(rotina["gatilho"])}
        # Nome tambem dispara, menos saudacao pura: "bom dia"
        # sozinho e conversa, nao ordem (o gatilho e
        # "bom dia ultron").
        if normalizar(rotina["nome"]) not in (
                "bom dia", "boa tarde", "boa noite", "oi",
                "ola", "e ai"):
            alvos.add(normalizar(rotina["nome"]))
        # Nome/gatilho com "ultron" tambem vale sem ele
        # ("bom dia" so nao: ver docstring — por isso so
        # tira o ultron do alvo se sobrar 2+ palavras).
        for alvo in list(alvos):
            # "bom dia ultron" tambem vale "ultron bom dia",
            # mas nunca "bom dia" sozinho (saudacao comum).
            if alvo.endswith(" ultron"):
                alvos.add("ultron " + alvo[:-len(" ultron")])
        for forma in formas:
            for alvo in alvos:
                if forma == alvo:
                    return rotina
    # Segunda passada: erro de digitacao ("modo estduo",
    # "chegei", "bom dia ultrn").
    for rotina in (rotinas if rotinas is not None
                   else carregar(pasta)):
        if not rotina.get("ligada", True):
            continue
        alvos = {normalizar(rotina["gatilho"])}
        if normalizar(rotina["nome"]) not in (
                "bom dia", "boa tarde", "boa noite", "oi",
                "ola", "e ai"):
            alvos.add(normalizar(rotina["nome"]))
        for forma in formas:
            for alvo in alvos:
                if _parecido(forma, alvo):
                    return rotina
    return None


def reconhecer_gestao(texto):
    """Gestao pelo chat, ou None: listar/apagar/ligar/
    desligar rotina. Criar/editar e em Configuracoes -> Rotinas (botoes),
    onde ele ve o catalogo."""
    t = normalizar(texto)
    if "rotina" not in t:
        return None
    if re.search(r"\b(lista|listar|mostra|mostrar|quais|ver)\b"
                 r".*\brotinas?\b", t) or \
            t in ("rotinas", "minhas rotinas"):
        return {"tipo": "listar"}
    m = re.search(r"\b(apaga|apagar|exclui|excluir|remove|"
                  r"remover|deleta|deletar)\b.*\brotina\b\s*"
                  r"(?:chamada\s+|de\s+|do\s+|da\s+)?(.+)$", t)
    if m:
        return {"tipo": "apagar", "alvo": m.group(2).strip()}
    m = re.search(r"\b(desliga|desligar|pausa|pausar)\b.*"
                  r"\brotina\b\s*(?:chamada\s+|de\s+|do\s+|"
                  r"da\s+)?(.+)$", t)
    if m:
        return {"tipo": "desligar", "alvo": m.group(2).strip()}
    m = re.search(r"\b(liga|ligar|ativa|ativar|retoma)\b.*"
                  r"\brotina\b\s*(?:chamada\s+|de\s+|do\s+|"
                  r"da\s+)?(.+)$", t)
    if m:
        return {"tipo": "ligar", "alvo": m.group(2).strip()}
    if re.search(r"\b(cria|criar|nova|editar|edita)\b.*"
                 r"\brotina\b", t):
        return {"tipo": "criar_na_tela"}
    return None


def texto_lista(pasta=None, rotinas=None):
    rotinas = rotinas if rotinas is not None else carregar(pasta)
    if not rotinas:
        return ("Nenhuma rotina ainda, Carlos — cria na tela "
                "Rotinas: nome, frase-gatilho e as ações.")
    linhas = ["Suas rotinas por palavra-gatilho, Carlos:"]
    for r in rotinas:
        estado = "" if r.get("ligada", True) else " (desligada)"
        linhas.append(
            "• '%s' → %s%s" % (
                r["gatilho"],
                ", ".join(ACOES[a].lower() for a in r["acoes"])
                or "nenhuma ação", estado))
    linhas.append("Editar ou criar: Configuracoes -> Rotinas.")
    return "\n".join(linhas)


def executar(rotina, executor):
    """Roda as acoes na ordem pelo executor injetado
    (acao_id -> texto do que realmente aconteceu). Uma acao
    que tropeca nao derruba as outras; o relatorio diz o que
    fez e o que nao fez, sem inventar."""
    feitos, tropecos = [], []
    for acao in (rotina or {}).get("acoes") or []:
        if acao not in ACOES:
            tropecos.append("%s (fora do catálogo)" % acao)
            continue
        try:
            texto = executor(acao)
        except Exception:
            texto = ""
        if texto:
            feitos.append(str(texto).strip())
        else:
            tropecos.append(ACOES[acao].lower())
    return {"feitos": feitos, "tropecos": tropecos}


def texto_resultado(rotina, resultado):
    nome = (rotina or {}).get("nome") or "rotina"
    feitos = (resultado or {}).get("feitos") or []
    tropecos = (resultado or {}).get("tropecos") or []
    if not feitos and not tropecos:
        return ("Rotina '%s' sem ação nenhuma, Carlos — "
                "edita ela em Configuracoes -> Rotinas." % nome)
    linhas = ["Rotina '%s' rodando, Carlos:" % nome]
    linhas.extend("• %s" % f for f in feitos)
    for t in tropecos:
        linhas.append("• %s: não consegui agora, sem fingir "
                      "que fiz." % t)
    return "\n".join(linhas)
