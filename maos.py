# maos.py — Ultron v7.18.0
# Maos do Ultron no PC: LISTA FECHADA, editavel
# pelo Senhor. So tres maos existem no codigo:
# abrir programa, criar pasta (so dentro da home)
# e pesquisar. O Senhor liga/desliga cada uma
# falando ("desliga a mao de criar pasta"); estado
# em maos_estado.json ao lado dos .py, sobrevive a
# atualizacao. Fora da lista = recusa curta, sem
# cerebro inventando caminho. Sistema e INTOCAVEL
# no codigo: apagar Windows/pasta do sistema e
# recusado sempre, mesmo se ele pedir pra por
# "apagar" na lista — essa mao nao existe.
# Sem Qt; abridor de URL injetavel pros testes.
import os
import re
import subprocess
import unicodedata
import urllib.parse

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "maos_estado.json"

# Catalogo fechado: id -> nome/descricao/aliases.
# Editar a lista = ligar/desligar estes; acao nova
# so entra com codigo novo (versao nova), nunca
# por comando de voz/chat.
CATALOGO = {
    "abrir_programa": {
        "nome": "abrir programa",
        "descricao": "abrir programa instalado no PC",
        "aliases": ("abrir programa", "abrir programas",
                    "abrir aplicativo", "abrir app"),
    },
    "criar_pasta": {
        "nome": "criar pasta",
        "descricao": "criar pasta dentro da sua home",
        "aliases": ("criar pasta", "criar pastas",
                    "fazer pasta", "nova pasta"),
    },
    "pesquisar": {
        "nome": "pesquisar",
        "descricao": "pesquisar na internet no navegador",
        "aliases": ("pesquisar", "pesquisa",
                    "buscar na internet",
                    "procurar na internet"),
    },
}
_ALIAS = {}
for _id, _dados in CATALOGO.items():
    for _a in _dados["aliases"]:
        _ALIAS[_a] = _id

RECUSA_FORA_LISTA = (
    "Não faço isso, Senhor — fora da lista das "
    "minhas mãos. Não mexi em nada.")
RECUSA_SISTEMA = (
    "Arquivo do sistema não pode apagar, Senhor. "
    "Não mexi em nada.")


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", t).strip(" .!?")
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip()
    return t


# ---------------------------------------------------------- estado --
def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_MAOS_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    estado = {a: True for a in CATALOGO}
    try:
        import persistencia as _persist
        dados = _persist.ler_json(
            _caminho_estado(pasta_dados), None)
        if isinstance(dados, dict):
            maos = dados.get("maos") or dados
            for acao in CATALOGO:
                if acao in maos:
                    estado[acao] = bool(maos[acao])
    except Exception:
        pass
    return estado


def _salvar_estado(estado, pasta_dados=None):
    try:
        import persistencia as _persist
        return _persist.gravar_json(
            _caminho_estado(pasta_dados),
            {"maos": estado}, indent=2, modo=0o600)
    except Exception:
        return False


def permitida(acao, pasta_dados=None):
    if acao not in CATALOGO:
        return False
    return bool(carregar_estado(pasta_dados)[acao])


def definir(acao, ligada, pasta_dados=None):
    """Liga/desliga uma mao da lista. Fora do
    catalogo nao entra: recusa curta, nada muda."""
    if acao not in CATALOGO:
        return False, RECUSA_FORA_LISTA
    estado = carregar_estado(pasta_dados)
    estado[acao] = bool(ligada)
    _salvar_estado(estado, pasta_dados)
    nome = CATALOGO[acao]["nome"]
    if ligada:
        return True, ("Mão de %s ligada, Senhor." % nome)
    return True, ("Mão de %s desligada, Senhor. "
                  "Não faço mais isso até você ligar "
                  "de novo." % nome)


def texto_lista(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    linhas = ["Minhas mãos, Senhor (lista fechada, "
              "você edita ligando/desligando):"]
    for acao, dados in CATALOGO.items():
        linhas.append(
            "%s %s — %s" % (
                "●" if estado[acao] else "○",
                dados["nome"], dados["descricao"]))
    linhas.append(
        "Fora disso eu recuso. Sistema é intocável: "
        "arquivo do sistema não pode apagar.")
    return "\n".join(linhas)


def _recusa_desligada(acao):
    nome = CATALOGO[acao]["nome"]
    return ("Essa mão tá desligada, Senhor: %s. "
            "Diz 'liga a mão de %s' que eu volto a "
            "fazer." % (nome, nome))


# ------------------------------------------------- sistema intocavel --
_ALVO_SISTEMA_RE = re.compile(
    r"\b(windows|system32|syswow64|sistema operacional|"
    r"pasta do sistema|arquivo do sistema|"
    r"arquivos do sistema|o linux|do linux|"
    r"registro do windows|boot|bios|uefi)\b|"
    r"(?:^|[\s'\"])(?:/etc|/usr|/bin|/sbin|/boot|/sys|"
    r"/proc|/dev|/var/lib|/lib|/opt)(?:/|\b)|"
    r"\b[a-z]:\\(?:windows|program files|programdata)\b")
_DESTRUTIVO_RE = re.compile(
    r"\b(apaga|apagar|apague|exclui|excluir|deleta|"
    r"deletar|remove|remover|destroi|destruir|"
    r"formata|formatar|zera|zerar|limpa|limpar)\w*\b")


def alvo_sistema(texto):
    """True se o alvo citado e sistema/Windows.
    Trava de codigo, nao de conversa."""
    return bool(_ALVO_SISTEMA_RE.search(_norm(texto)))


def caminho_sistema(caminho, home=None):
    """True se o caminho sai da home ou aponta pra
    sistema. Symlink e resolvido antes de julgar."""
    try:
        real = os.path.realpath(str(caminho or ""))
        casa = os.path.realpath(
            home or os.path.expanduser("~"))
        return not (real == casa or real.startswith(
            casa.rstrip(os.sep) + os.sep))
    except Exception:
        return True


# ---------------------------------------------------------- executar --
_BASES = {
    "area de trabalho": ("Área de Trabalho", "Desktop",
                         "Area de Trabalho"),
    "desktop": ("Área de Trabalho", "Desktop"),
    "documentos": ("Documentos", "Documents"),
    "downloads": ("Downloads",),
    "home": (),
    "minha pasta": (),
}


def criar_pasta(nome, local="area de trabalho",
                home=None):
    """Cria pasta SO dentro da home. Devolve
    (ok, mensagem, caminho). Nome com barra/.. ou
    base que escapa da home (symlink) = recusa."""
    nome = re.sub(r"\s+", " ", str(nome or "")).strip()
    if (not nome or len(nome) > 80
            or nome in (".", "..")
            or "/" in nome or "\\" in nome
            or "\x00" in nome
            or nome.startswith(".")):
        return False, ("Esse nome de pasta eu não "
                       "crio, Senhor. Diz um nome "
                       "simples, tipo 'cria uma pasta "
                       "chamada Teste'."), ""
    if alvo_sistema(nome):
        return False, RECUSA_SISTEMA, ""
    casa = os.path.realpath(
        home or os.environ.get("ULTRON_MAOS_HOME")
        or os.path.expanduser("~"))
    candidatos = _BASES.get(_norm(local),
                            _BASES["area de trabalho"])
    base = casa
    for cand in candidatos:
        possivel = os.path.join(casa, cand)
        if os.path.isdir(possivel):
            base = possivel
            break
    else:
        if candidatos:
            base = os.path.join(casa, candidatos[-1])
    destino = os.path.join(base, nome)
    if caminho_sistema(destino, home=casa):
        return False, RECUSA_SISTEMA, ""
    if os.path.isfile(destino):
        return False, ("Já tem um arquivo chamado %s "
                       "aí, Senhor — não mexi nele."
                       % nome), ""
    ja = os.path.isdir(destino)
    try:
        os.makedirs(destino, exist_ok=True)
    except Exception:
        return False, ("Tropecei criando a pasta %s, "
                       "Senhor — não fingi que criei."
                       % nome), ""
    onde = os.path.relpath(destino, casa)
    if ja:
        return True, ("A pasta %s já existia, Senhor "
                      "(~/%s). Não dupliquei."
                      % (nome, onde)), destino
    return True, ("Pasta %s criada, Senhor: ~/%s."
                  % (nome, onde)), destino


def _abrir_url(url):
    for cmd in (["xdg-open", url], ["gio", "open", url]):
        try:
            subprocess.Popen(
                cmd, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL)
            return True
        except Exception:
            continue
    try:
        import webbrowser
        return bool(webbrowser.open(url))
    except Exception:
        return False


def pesquisar(consulta, abridor=None):
    """Pesquisa no navegador do PC. Consulta vazia
    ou com cara de segredo nao sai daqui."""
    consulta = re.sub(r"\s+", " ",
                      str(consulta or "")).strip()
    if not consulta:
        return False, ("Pesquisar o quê, Senhor? Diz "
                       "tipo 'pesquisa receita de "
                       "bolo'.")
    url = ("https://duckduckgo.com/?q="
           + urllib.parse.quote_plus(consulta))
    abrir = abridor or _abrir_url
    try:
        ok = bool(abrir(url))
    except Exception:
        ok = False
    if not ok:
        return False, ("Tropecei abrindo o navegador "
                       "pra pesquisar, Senhor — não "
                       "fingi que pesquisei.")
    return True, ("Pesquisando '%s' no navegador, "
                  "Senhor." % consulta[:80])


# ---------------------------------------------------------- reconhecer --
def _acao_por_alias(t):
    # Alias mais longo primeiro ("criar pasta" antes
    # de "pesquisa" solta dentro da frase).
    for alias in sorted(_ALIAS, key=len, reverse=True):
        if re.search(r"\b%s\b" % re.escape(alias), t):
            return _ALIAS[alias]
    return None


def reconhecer(texto, pasta_dados=None):
    """Pedido das maos, ou None (conversa/outro
    comando segue o fluxo de sempre). Recusas vem
    como {acao: recusa_*, mensagem: curta}."""
    original = str(texto or "").strip()
    if not original or original.lstrip().upper(
            ).startswith("MUSE:"):
        return None
    t = _norm(original)

    # Lista das maos (consulta, nao executa nada).
    if re.search(
            r"\b(quais|lista|mostra|ver)\b.*\bmaos\b|"
            r"\bmaos (permitidas|ligadas|desligadas)\b|"
            r"\bo que (suas|as) maos fazem\b", t):
        return {"acao": "lista"}

    # Editar a lista: liga/desliga/poe/tira mao
    # conhecida; por mao desconhecida = recusa.
    m_editar = re.search(
        r"\b(liga|ligar|desliga|desligar|permite|"
        r"permitir|proibe|proibir|poe|coloca|"
        r"adiciona|tira|remove|retira)\b(.+)$", t)
    if m_editar and re.search(r"\bmaos?\b", t):
        verbo, resto = m_editar.group(1), m_editar.group(2)
        acao = _acao_por_alias(resto)
        if acao is None:
            return {"acao": "recusa_fora_lista",
                    "mensagem": RECUSA_FORA_LISTA}
        ligada = verbo in ("liga", "ligar", "permite",
                           "permitir", "poe", "coloca",
                           "adiciona")
        return {"acao": "editar", "mao": acao,
                "ligada": ligada}
    m_proibir = re.search(
        r"\b(proibe|proibir|permite|permitir)\s+"
        r"(?:de\s+)?(.+)$", t)
    if m_proibir:
        acao = _acao_por_alias(m_proibir.group(2))
        if acao:
            return {"acao": "editar", "mao": acao,
                    "ligada": m_proibir.group(1).startswith(
                        "permit")}

    # Sistema intocavel: destrutivo + alvo sistema
    # recusa no codigo, antes de qualquer fluxo.
    if _DESTRUTIVO_RE.search(t) and alvo_sistema(t):
        return {"acao": "recusa_sistema",
                "mensagem": RECUSA_SISTEMA}

    # Fora da lista: apagar pasta/arquivo/programa,
    # formatar disco, rodar comando solto. Lixeira,
    # lembranca e conversa comum nao sao daqui.
    if re.search(
            r"\b(formata|formatar)\b.*\b(pc|computador|"
            r"disco|hd|ssd|pendrive)\b|"
            r"\b(roda|rodar|executa|executar)\b.*"
            r"\b(comando|terminal|script|shell)\b|"
            r"\b(apaga|apagar|exclui|excluir|deleta|"
            r"deletar)\w*\s+(?:a\s+|o\s+|essa\s+|esse\s+|"
            r"uma\s+|um\s+)?(pasta|arquivo|programa|"
            r"aplicativo)\b", t):
        return {"acao": "recusa_fora_lista",
                "mensagem": RECUSA_FORA_LISTA}

    negacao = bool(re.search(
        r"^(nao|nunca|jamais)\b", t))
    como = bool(re.match(r"^como\b", t))

    # Criar pasta: "cria uma pasta chamada X (na
    # area de trabalho|nos documentos|...)".
    m_pasta = re.search(
        r"\b(cria|criar|faz|fazer|monta|montar)\b\s+"
        r"(?:pra mim\s+|para mim\s+)?(?:uma?\s+)?"
        r"pasta\b\s*(.*)$", t)
    if m_pasta:
        if negacao:
            return {"acao": "negado",
                    "mensagem": "Beleza, Senhor. Não "
                                "crio pasta nenhuma."}
        resto = (m_pasta.group(2) or "").strip()
        local = "area de trabalho"
        m_local = re.search(
            r"\b(?:na|no|em)\s+(area de trabalho|"
            r"desktop|documentos|downloads|home|"
            r"minha pasta)\b", resto)
        if m_local:
            local = m_local.group(1)
            resto = (resto[:m_local.start()]
                     + resto[m_local.end():]).strip()
        nome = re.sub(
            r"^(chamada|chamado|de nome|nome)\s+", "",
            resto).strip(" :.-")
        # Nome com acento/maiuscula vem do original
        # quando da pra casar; senao vale o normalizado.
        m_orig = re.search(
            r"pasta\s+(?:chamada\s+|chamado\s+)?"
            r"(.+?)(?:\s+(?:na|no|em)\s+|$)",
            original, flags=re.I)
        if m_orig:
            nome_orig = m_orig.group(1).strip(" .!?")
            if _norm(nome_orig) == nome:
                nome = nome_orig
        if como or not nome:
            return {"acao": "criar_pasta_guia",
                    "mensagem": "É só dizer 'cria uma "
                                "pasta chamada Teste', "
                                "Senhor, que eu crio na "
                                "área de trabalho."}
        if not permitida("criar_pasta", pasta_dados):
            return {"acao": "recusa_desligada",
                    "mensagem": _recusa_desligada(
                        "criar_pasta")}
        return {"acao": "criar_pasta", "nome": nome,
                "local": local}

    # Pesquisar: verbo de pesquisa + consulta.
    m_pesq = re.search(
        r"\b(pesquisa|pesquisar|busca|buscar|procura|"
        r"procurar)\b\s+"
        r"(?:pra mim\s+|para mim\s+)?"
        r"(?:na internet\s+|na web\s+|no google\s+|"
        r"sobre\s+)?(.+)$", t)
    if m_pesq and (m_pesq.group(1).startswith("pesquis")
                   or re.search(
                       r"\b(internet|web|google)\b", t)):
        if negacao:
            return {"acao": "negado",
                    "mensagem": "Beleza, Senhor. Não "
                                "pesquiso nada."}
        consulta = (m_pesq.group(2) or "").strip(" .!?")
        if como or not consulta:
            return {"acao": "pesquisar_guia",
                    "mensagem": "É só dizer 'pesquisa "
                                "receita de bolo', "
                                "Senhor."}
        if not permitida("pesquisar", pasta_dados):
            return {"acao": "recusa_desligada",
                    "mensagem": _recusa_desligada(
                        "pesquisar")}
        return {"acao": "pesquisar",
                "consulta": consulta}

    # Abrir programa: mao ligada segue o fluxo de
    # sempre (instalador/entalho); desligada recusa
    # aqui, antes dele.
    if not permitida("abrir_programa", pasta_dados):
        try:
            import instalador as _inst
            pedido = _inst.reconhecer_pedido_abrir(
                original)
        except Exception:
            pedido = None
        if pedido and not pedido.get("negacao") \
                and not pedido.get("como"):
            return {"acao": "recusa_desligada",
                    "mensagem": _recusa_desligada(
                        "abrir_programa")}
    return None


def executar(pedido, pasta_dados=None, home=None,
             abridor=None):
    """Executa pedido de reconhecer(). Devolve
    (atendido, mensagem, acao_entalho_ou_None)."""
    if not pedido:
        return False, "", None
    acao = pedido.get("acao")
    if acao == "lista":
        return True, texto_lista(pasta_dados), None
    if acao == "editar":
        _ok, msg = definir(pedido.get("mao"),
                           pedido.get("ligada"),
                           pasta_dados)
        return True, msg, None
    if acao in ("recusa_fora_lista", "recusa_sistema",
                "recusa_desligada", "negado",
                "criar_pasta_guia", "pesquisar_guia"):
        return True, pedido.get("mensagem") or \
            RECUSA_FORA_LISTA, None
    if acao == "criar_pasta":
        if not permitida("criar_pasta", pasta_dados):
            return True, _recusa_desligada(
                "criar_pasta"), None
        _ok, msg, _caminho = criar_pasta(
            pedido.get("nome"), pedido.get("local"),
            home=home)
        return True, msg, None
    if acao == "pesquisar":
        if not permitida("pesquisar", pasta_dados):
            return True, _recusa_desligada(
                "pesquisar"), None
        _ok, msg = pesquisar(pedido.get("consulta"),
                             abridor=abridor)
        return True, msg, None
    return False, "", None
