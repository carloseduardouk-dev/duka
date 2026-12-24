# aula_falar.py — DUKA v7.29.9 (base v7.29.8)
# v7.29.8 (ordem do Senhor 21/12 16:23/16:26:
# "Ensina ele a te mandar a ordem"): foto com
# recado de acao (postar/story/Instagram, diario
# alimentar, erro, mostrar pra Muse) vira ORDEM
# PRA MUSE na sala, confirmacao curta, sem
# "nao entendi" nem pergunta guardar/apagar.
# Resposta curta "Muse" apos a pergunta antiga =
# mostra pra Muse, nunca cadastro de pessoa.
# v7.26.7 estresse 21:17 "quebra tudo": freio
# direto pra reiniciar computador/apagar sistema,
# contraditorio confessa sem executar, comando
# pela metade pede o resto, dois pedidos sala+TV
# respondem os dois, desconhecido nao cai no
# cerebro fraco.
# Aula da Muse 20/12 21:00 (ordem do Senhor):
# portugues, falar e correcao de respostas.
# Falha que gerou a aula: foto com recado
# "o que e isso?" (20:57) caiu no cerebro sem
# chave boa e virou tutorial da chave do Groq;
# e o backup anunciou foto por foto na conversa.
# Regras puras, sem Qt/rede, testaveis:
# 1. PORTUGUES: frase curta, sem repetir frase,
#    Senhor sempre na resposta a pedido.
# 2. FALAR: rotina (backup/fila/foto recebida)
#    nunca anuncia na conversa nem fala.
# 3. CORRECAO: pergunta direta = resposta direta
#    primeiro; foto+recado = responder o recado
#    ou confessar que nao ve e chamar a Muse;
#    comando desconhecido/impossivel/ambiguo =
#    confessar curto e oferecer o que sabe.
# Nunca inventar, nunca pular pra chave/pendente.
import re
import unicodedata


def sem_acento(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in t
        if not unicodedata.combining(c)).lower()


def _norm(texto):
    t = re.sub(r"[^a-z0-9 ]", " ", sem_acento(texto))
    return re.sub(r"\s+", " ", t).strip()


# ---- 1. portugues: limpar sem cortar conteudo ----
def limpar_resposta(texto, garantir_senhor=False):
    """Tira frase repetida e espacamento quebrado.
    Nao corta ideia nenhuma: so duplicata exata
    (normalizada) sai. Senhor garantido quando a
    resposta e a um pedido direto dele."""
    bruto = str(texto or "").strip()
    if not bruto:
        return ""
    # v7.27.6: raciocinio interno nao e resposta.
    # Gemini vazou ingles antes da resposta (pauta
    # 20/12): bloco <think> sai inteiro e paragrafo
    # inicial de raciocinio em ingles sai quando ha
    # resposta de verdade depois dele.
    bruto = re.sub(
        r"<think>.*?</think>", "", bruto,
        flags=re.I | re.S).strip()
    _paragrafos = re.split(r"\n\s*\n", bruto)
    while len(_paragrafos) > 1 and re.match(
            r"(?i)^(the user|i need to|i should|"
            r"let me think|thinking|reasoning|"
            r"we need to|the assistant|first,? i|"
            r"okay,? (so|the user))\b",
            _paragrafos[0].strip()):
        _paragrafos.pop(0)
    bruto = "\n\n".join(_paragrafos).strip()
    bruto = re.sub(r"\bSenhor,\s*Senhor\b", "Senhor",
                   bruto)
    bruto = re.sub(r"(?i)\b(chefe|patrao|mestre)\b", "Senhor", bruto)
    partes = re.split(r"(?<=[.!?])\s+", bruto)
    vistas = set()
    limpas = []
    for parte in partes:
        chave = _norm(parte)
        if chave and chave in vistas:
            continue
        if chave:
            vistas.add(chave)
        limpas.append(parte.strip())
    saida = " ".join(p for p in limpas if p)
    saida = re.sub(r"\n{3,}", "\n\n", saida).strip()
    if saida and saida[-1:] not in ".!?…)" and re.search(r"\b(e|de|do|da|que|com|para|pra|o|a|um|uma|se|ao|na|no)$", _norm(saida)):
        saida += " — cortei aqui, Senhor, pede que continuo."
    if garantir_senhor and "senhor" not in sem_acento(
            saida):
        if len(saida) <= 200 and saida[-1:] in ".!?":
            saida = saida[:-1] + ", Senhor" + saida[-1]
        else:
            saida = "Senhor — " + saida
    return saida


# ---- 2. falar: rotina nao anuncia nem fala ----
_ROTINA = (
    "foto recebida direto do app",
    "foto recebida do app",
    "recebi a foto do backup",
    "backup de foto",
    "fila de fotos",
    "subindo foto",
    "sincronizando foto",
    "sincronizacao de fotos",
)


def eh_anuncio_rotina(texto, para_voz=False):
    """Backup/fila/foto recebida: Diario guarda,
    conversa e voz calam. Resumo agrupado raro
    do backup (v7.26.2) pode ficar escrito, mas
    nunca fala. Resposta a pedido direto nao e
    rotina (quem chama confere)."""
    t = _norm(texto)
    if para_voz and t.startswith("backup"):
        return True
    if any(p in t for p in _ROTINA):
        return True
    if re.search(r"\bfoto\b.*\b\d+ bytes\b", t):
        return True
    return False


# ---- 3. correcao: foto com recado ----
_FOTO_RECADO = re.compile(
    r"(?:📸\s*)?([A-Za-z0-9][A-Za-z0-9._-]*\."
    r"(?:jpg|jpeg|png|webp|heic|gif|mp4|mov))\s*[:\-–]?\s*(.*)",
    re.I | re.S)


def reconhecer_foto_recado(texto):
    """'📸 NOME.jpg: recado' -> (nome, recado).
    Foto sem recado ou texto comum -> None."""
    m = _FOTO_RECADO.search(str(texto or "").strip())
    if not m:
        return None
    nome = m.group(1)
    recado = re.sub(r"\s+", " ",
                    (m.group(2) or "")).strip()
    # Sem camera no texto e sem recado, e so mencao
    # a arquivo: nao sequestra a conversa.
    if "📸" not in str(texto) and not recado:
        return None
    return nome, recado


_PERGUNTA_FOTO = (
    "o que e isso", "o que e essa", "o que tem",
    "quem e", "quem esta", "descreve", "descrever",
    "o que voce ve", "o que vc ve", "ve ai",
    "olha isso", "olha essa foto", "que foto e essa",
    "ta vendo", "consegue ver",
)


# Recado que pede acao da Muse: vira ordem pra ela
# na sala (quem publica e a sala_app, com o formato
# ORDEM-PRA-MUSE). Negacao nao vira ordem.
_ACAO_MUSE = (
    ("postar", ("posta", "poste", "postar",
                "publica", "publique", "publicar",
                "story", "stories", "instagram",
                "insta")),
    ("diario_alimentar", ("diario alimentar",
                          "diario de comida",
                          "anota a comida",
                          "anota no diario",
                          "registra a comida",
                          "o que eu comi")),
    ("erro", ("erro", "resolve isso",
              "explica isso", "conserta isso",
              "o que deu errado", "tela de erro")),
    ("mostrar_muse", ("mostra pra muse",
                      "mostrar pra muse",
                      "manda pra muse",
                      "mandar pra muse",
                      "passa pra muse",
                      "fala pra muse",
                      "pergunta pra muse")),
)



def estruturar_postagem(recado, arquivo=""):
    """Basico do Senhor (21/12 16:30): formato,
    perfil, legenda, midia. Grafia torta aceita.
    Perfil ausente = @inspetorduda (padrao dele);
    formato ausente vai vazio, Muse decide."""
    r = _norm(recado)
    formato = ""
    if re.search(r"\b(story|stories|storie|"
                 r"istori|estori)\b", r):
        formato = "story"
    elif re.search(r"\b(reel|reels|rils|"
                   r"video curto)\b", r):
        formato = "reel"
    elif re.search(r"\b(feed|post|postagem|"
                   r"publicacao|foto no perfil)\b",
                   r):
        formato = "feed"
    perfil = "@inspetorduda"
    if re.search(r"carlo[sa]? ?eduardo|"
                 r"carloseduardouk|eduardouk", r):
        perfil = "@carloseduardouk"
    elif re.search(r"inspetor ?duda|"
                   r"inspetorduda", r):
        perfil = "@inspetorduda"
    legenda = False
    texto_legenda = ""
    m = re.search(r"legenda\s*:\s*(.+)$",
                  str(recado or ""), re.I)
    aspas = re.search(r'["\u201c]([^"\u201d]{1,300})'
                      r'["\u201d]', str(recado or ""))
    if re.search(r"\bsem legenda\b|\bsem texto\b",
                 r):
        legenda = False
    elif m:
        legenda = True
        texto_legenda = m.group(1).strip().strip('"')
    elif aspas and re.search(r"\blegenda\b", r):
        legenda = True
        texto_legenda = aspas.group(1).strip()
    elif re.search(r"\bcom legenda\b", r):
        legenda = True
    ext = str(arquivo or "").lower().rsplit(".", 1)
    midia = "video" if len(ext) == 2 and ext[1] in (
        "mp4", "mov") else "foto"
    return {"formato": formato, "perfil": perfil,
            "legenda": legenda,
            "texto_legenda": texto_legenda,
            "midia": midia}


def ordem_pra_muse(texto):
    """Foto+recado de acao -> {arquivo, recado,
    tipo} ou None. So recado claro; ambiguo segue
    perguntando, negacao nao executa."""
    achado = reconhecer_foto_recado(texto)
    if not achado:
        return None
    nome, recado = achado
    r = _norm(recado)
    if not r:
        return None
    if re.search(r"\b(nao|nunca|jamais)\b[^.]*"
                 r"\b(posta|poste|postar|publica|"
                 r"publicar|manda|mostra)\b", r):
        return None
    for tipo, marcas in _ACAO_MUSE:
        if any(re.search(r"\b%s\b" % re.escape(m), r)
               for m in marcas):
            ordem = {"arquivo": nome,
                     "recado": recado, "tipo": tipo}
            if tipo == "postar":
                ordem.update(estruturar_postagem(
                    recado, nome))
            return ordem
    # "Muse, <acao>" tambem e ordem pra ela.
    if re.search(r"\bmuse\b", r) and any(
            re.search(r"\b%s\b" % v, r) for v in (
                "posta", "poste", "olha", "ve",
                "resolve", "explica", "anota",
                "guarda", "cuida")):
        return {"arquivo": nome, "recado": recado,
                "tipo": "mostrar_muse"}
    return None


def texto_ordem_pra_muse(ordem):
    """Formato unico que a vigia da Muse reconhece
    na sala: prefixo fixo + arquivo + recado."""
    base = ("MUSE, ORDEM-PRA-MUSE do Senhor: foto "
            "%s — recado: \"%s\" (tipo: %s)." % (
                ordem.get("arquivo") or "?",
                ordem.get("recado") or "",
                ordem.get("tipo") or "foto"))
    if ordem.get("tipo") == "postar":
        legenda = "sim"
        if ordem.get("texto_legenda"):
            legenda += ": " + str(
                ordem["texto_legenda"])
        if not ordem.get("legenda"):
            legenda = "nao"
        base += (" Estruturado: formato=%s; "
                 "perfil=%s; legenda=%s; midia=%s; "
                 "arquivo=%s." % (
                     ordem.get("formato")
                     or "(decide pelo contexto)",
                     ordem.get("perfil")
                     or "@inspetorduda",
                     legenda,
                     ordem.get("midia") or "foto",
                     ordem.get("arquivo") or "?"))
    return (base + " Pega a foto, cumpre sem pedir "
            "permissao e responde aqui na sala, "
            "por favor.")


def resposta_escolha_foto(texto, ultima_duka):
    """Resposta curta a pergunta antiga de foto
    ('guarde, mostre pra Muse ou apague?'):
    'Muse' = mostra pra Muse. Fora desse contexto
    devolve None (conversa normal)."""
    u = _norm(ultima_duka)
    if "mostre pra muse" not in u and \
            "mostrar pra muse" not in u:
        return None
    t = _norm(texto)
    if t in ("muse", "mostra pra muse",
             "mostrar pra muse", "manda pra muse",
             "passa pra muse", "a muse",
             "pra muse", "para a muse"):
        return ("Mostrado pra Muse, Senhor — ordem "
                "passada pra ela aqui na sala, ela "
                "responde aqui.")
    if t in ("guarda", "guardar", "guarde",
             "salva", "salvar"):
        return "Guardada, Senhor."
    if t in ("apaga", "apagar", "apague",
             "exclui", "deleta"):
        return ("Não apago só no 'apaga', Senhor — "
                "confirma o nome da foto que eu "
                "mando pra quarentena.")
    return None


def resposta_foto_recado(texto):
    """Foto+recado responde o recado. Conteudo da
    foto ele nao ve daqui: confessa e chama a
    Muse na sala, sem inventar e sem chave."""
    achado = reconhecer_foto_recado(texto)
    if not achado:
        return None
    nome, recado = achado
    r = _norm(recado)
    if not r:
        return ("Foto recebida, Senhor. Sem recado "
                "eu só guardo — me diz o que quer "
                "com ela que eu faço.")
    if ordem_pra_muse(texto):
        return ("Foto guardada, Senhor — ordem "
                "passada pra Muse, ela responde "
                "aqui na sala.")
    if any(p in r for p in _PERGUNTA_FOTO):
        return ("Recebi a foto, Senhor, mas daqui "
                "eu não vejo o conteúdo dela — não "
                "vou inventar. Muse, olha a foto "
                "%s e responde o Senhor aqui na "
                "sala, por favor." % nome)
    if any(p in r for p in (
            "guarda", "salva", "arquiva", "backup")):
        return ("Guardada, Senhor. Foto %s "
                "recebida e anotada, sem anúncio "
                "por foto." % nome)
    if any(p in r for p in (
            "apaga", "exclui", "deleta", "remove")):
        return ("Não apago foto só pelo recado, "
                "Senhor — confesso pra não apagar "
                "errado. Confirma o nome %s que eu "
                "mando pra quarentena." % nome)
    # Recado confuso: confessar curto, uma pergunta.
    return ("Foto recebida, Senhor. O recado eu "
            "não entendi direito — quer que eu "
            "guarde, mostre pra Muse ou apague?")


# ---- 3. correcao: impossivel / ambiguo / mencao ----
_IMPOSSIVEL = (
    "apaga o sol", "faz chover", "fazer chover",
    "volta no tempo", "voltar no tempo",
    "teletransport", "le minha mente",
    "ler minha mente", "fica invisivel",
    "ficar invisivel", "faz eu voar",
    "para o tempo", "muda o passado",
    "traz de volta o passado",
)

_AMBIGUO = (
    "faz aquilo", "resolve aquilo", "manda aquilo",
    "aquilo la", "o negocio la", "manda o negocio",
    "faz o de sempre", "resolveu ai", "e ai resolveu",
    "faz isso ai", "arruma aquilo",
)

_VERBOS = (
    "faz", "faca", "abre", "abrir", "liga", "ligar",
    "desliga", "desligar", "manda", "mandar",
    "mostra", "mostrar", "coloca", "colocar",
    "tira", "tirar", "apaga", "apagar", "fecha",
    "fechar", "toca", "tocar", "aumenta", "diminui",
    "muda", "mudar", "troca", "trocar", "cria",
    "criar", "baixa", "baixar", "instala",
    "instalar", "desinstala", "envia", "enviar",
    "procura", "procurar", "busca", "buscar",
    "acende", "acender", "reinicia", "reiniciar",
    "dorme", "acorda", "guarda", "guardar",
    "ativa", "ativar", "desativa", "conta",
    "contar",
)

_CONHECIDO = (
    "tv", "sala", "quarto", "luz", "youtube",
    "netflix", "instagram", "crunchyroll", "foto",
    "camera", "casa", "computador", "pc", "volume",
    "brilho", "tela", "papel de parede", "musica",
    "radio", "noticia", "jornal", "clima", "tempo",
    "hora", "diario", "memoria", "lembrete",
    "alarme", "timer", "whatsapp", "telegram",
    "arquivo", "pasta", "download", "backup",
    "atualiza", "reinicia", "dorme", "acorda",
    "olhos", "ventilador", "ar condicionado",
    "porta", "pai", "mae", "yasmin", "lorena",
    "riana", "moto", "cafe", "jogo", "batocera",
    "karaoke", "navegador", "programa", "aplicativo",
    "app", "celular", "tablet", "notebook", "rede",
    "wifi", "internet", "som", "voz", "humor",
    "piada", "aula", "chave", "groq", "cerebro",
    "nome", "familia", "print", "captura",
    "descanso", "fundo", "clima", "chuva",
    "voce", "vc", "duka", "ultron", "senhor",
    "sozinho", "computador nunca",
    # v7.28.3 (treino 21/12): comando conhecido
    # novo nao pode cair na confissao de
    # desconhecido da sala ("busca na wikipedia"
    # foi recusado tendo comando de verdade).
    "wikipedia", "hacker news", "pesquisa",
    "evals", "equipe", "papeis", "versao",
    "cerebros", "groq", "gemini", "diagnostico",
)


def resposta_correcao(texto):
    """Impossivel, ambiguo, mencao que parece
    pedido e comando desconhecido: confessar
    curto, oferecer o que sabe, nunca inventar
    nem pular pra chave. None = caminho normal
    (comando conhecido, conversa, pergunta)."""
    bruto = str(texto or "").strip()
    t = _norm(bruto)
    if not t:
        return None
    # Freio duro: computador e sistema nunca.
    if re.search(r"\b(reinicia|reiniciar|desliga|"
                 r"desligar)\b[^.]*\b(computador|pc)\b",
                 t) and "duka" not in t:
        return ("Não reinicio nem desligo o "
                "computador, Senhor — esse é o "
                "freio. Reiniciar eu, o DUKA, posso.")
    if re.search(r"\b(apaga|apagar|exclui|deleta)\b"
                 r"[^.]*\b(sistema|tudo)\b", t):
        return ("Não apago sistema nem tudo, "
                "Senhor — freio meu. Me diz o "
                "arquivo certo que vai pra "
                "quarentena, sem apagar de vez.")
    # Contraditorio: confessar, nao executar.
    # v7.28.0: verbo + "nao" qualquer era largo
    # demais — "reinicia voce, nao o computador"
    # (pedido legitimo, provado na v7.26.5) caia
    # aqui. Contraditorio de verdade = opostos
    # juntos (liga+desliga, dorme+acorda, abre+
    # fecha) ou "ao mesmo tempo" com opostos.
    _opostos = (("liga", "desliga"),
                ("dorme", "acorda"),
                ("abre", "fecha"),
                ("sobe", "desce"),
                # Treino 24/12: sim+nao ao mesmo
                # tempo tambem e contraditorio.
                ("sim", "nao"))
    if any(re.search(r"\b%s\b" % a, t)
           and re.search(r"\b%s\b" % b, t)
           and (a != "sim"
                or "ao mesmo tempo" in t)
           for a, b in _opostos):
        return ("Ouvi pedidos contrários, Senhor "
                "— não executei nada pra não "
                "errar. Me diz só o que vale que "
                "eu faço.")
    if "conta ate" in t and any(
            p in t for p in ("milhao", "bilhao")):
        return ("Contar até um milhão eu não "
                "faço, Senhor — travaria a "
                "conversa. Conto até cem ou "
                "resumo o número pra ti.")
    if "ingles" in t and "fala" in t:
        return ("Falo português contigo, Senhor "
                "— é nossa regra na sala. Se "
                "quiser uma palavra em inglês, "
                "eu traduzo.")
    # Comando pela metade.
    if t in ("liga a", "o que", "me mostra a sal",
             "mostra a", "abre o", "faz o"):
        return ("Comando pela metade, Senhor — "
                "me diz o resto que eu faço. "
                "Sala, quarto ou TV?")
    if any(p in t for p in _IMPOSSIVEL):
        return ("Isso eu não consigo, Senhor — "
                "confesso sem inventar. O que eu "
                "faço é cuidar da casa, do PC e "
                "das fotos; pede um desses que "
                "eu executo.")
    # Mencao nao e pedido (TPR 20/12).
    if re.search(r"\b(lembra que|eu falei|"
                 r"mencionei|so falei|so mencionei)\b",
                 t) and re.search(
                     r"\b(foto|sala|quarto|tv)\b", t):
        return ("Lembro da menção, Senhor — menção "
                "não é pedido, não vou executar "
                "de novo. Se quiser, pede direto "
                "que eu faço.")
    if any(p in t for p in _AMBIGUO):
        return ("Não sei de qual 'aquilo' o Senhor "
                "fala — confesso em vez de chutar. "
                "Me diz o nome da coisa que eu "
                "resolvo.")
    # Dois pedidos: responder os dois, sem engolir.
    if re.search(r"\b(sala)\b", t) and \
            re.search(r"\b(tv)\b", t):
        return ("Os dois, Senhor: a sala segue "
                "sem imagem até o desbloqueio "
                "único dia 22, e a TV do quarto "
                "eu não confirmo sem o token da "
                "casa — não vou fingir nenhum "
                "dos dois.")
    if re.search(r"\b(foto|mostra|manda)\b[^.]*"
                 r"\b(sala|quarto)\b", t) and \
            re.search(r"\be\b\s+(%s)\b"
                      % "|".join(_VERBOS), t):
        return ("Ouvi dois pedidos, Senhor. Faço "
                "um de cada vez pra não embolar — "
                "me diz qual faço primeiro.")
    # Pedido de conversa (codigo/resumo/explicacao/
    # melhoria) nao e execucao: segue pro cerebro,
    # nunca recusa como comando desconhecido.
    if re.search(r"\b(escreve|escrever|cria|criar|resume|resuma|resumo|explica|explicar|propoe|propor|sugere|melhoria|melhorias|codigo|funcao|texto|ideia)\b", t):
        return None
    # Comando desconhecido: verbo de ordem no
    # comeco, sem objeto conhecido, sem pergunta.
    if "?" in bruto:
        return None
    palavras = t.split()
    while palavras and palavras[0] in (
            "duka", "ultron", "senhor", "por",
            "favor", "ai", "e"):
        palavras = palavras[1:]
    if palavras and palavras[0] in _VERBOS:
        resto = " ".join(palavras[1:])
        if resto and ("modo" in resto or not any(
                re.search(r"\b%s\b" % re.escape(c),
                          resto)
                for c in _CONHECIDO)):
            return ("Não conheço esse comando, "
                    "Senhor — confesso em vez de "
                    "inventar. Eu sei foto da sala "
                    "e do quarto, TV, casa, luz e "
                    "conversa. Me diz de outro "
                    "jeito que eu tento.")
    return None
