# caderno.py — Ultron v7.2.5
# Caderno de aprendizado visivel: o que ele aprendeu
# hoje, a fonte, o que ainda nao sabe (lacunas honestas)
# e um quiz curto opcional pro Carlos.
#
# Nada inventado: sem estudo no dia, diz que nao estudou
# e por que (sede desligada, silencio da noite, janela
# da intensidade, ou simplesmente ainda nao chegou a
# hora). Le o estado real da sede (sabedoria.py); estudo
# antigo sem resumo guardado (versoes anteriores) e
# mostrado como e, sem preencher o que nao existe.
# Sem Qt: a tela mora em caderno_tela.py.
from datetime import datetime


def montar_caderno(agora=None, pasta_dados=None,
                   intensidade="normal", silencio=False,
                   sede_ligada=True):
    """Pagina do caderno de hoje, so com dado real.
    Devolve dict: estudou_hoje, assunto, resumo, fonte,
    motivo, ligacao, lacuna, quiz, revisao_local,
    motivo_sem_estudo, lacunas_gerais, ultimos."""
    agora = agora or datetime.now()
    import sabedoria
    estado = sabedoria.carregar_estado(pasta_dados)
    historico = [h for h in (estado.get("historico") or [])
                 if isinstance(h, dict)]
    hoje = agora.strftime("%Y-%m-%d")
    de_hoje = [h for h in historico
               if h.get("data") == hoje]
    pagina = {
        "data": hoje,
        "estudou_hoje": bool(de_hoje),
        "assunto": "", "resumo": "", "fonte": "",
        "motivo": "", "ligacao": "", "lacuna": "",
        "quiz": None, "revisao_local": False,
        "local": False, "motivo_sem_estudo": "",
        "lacunas_gerais": _lacunas_gerais(estado,
                                          historico),
        "ultimos": [
            {"data": h.get("data") or "",
             "assunto": h.get("assunto") or "",
             "fonte": h.get("fonte") or ""}
            for h in historico[-5:]][::-1],
    }
    if de_hoje:
        ultimo = de_hoje[-1]
        pagina.update({
            "assunto": ultimo.get("assunto") or "",
            "resumo": ultimo.get("resumo") or "",
            "fonte": ultimo.get("fonte") or "",
            "motivo": ultimo.get("motivo") or "",
            "ligacao": ultimo.get("ligacao") or "",
            "lacuna": ultimo.get("lacuna") or "",
            "quiz": ultimo.get("quiz"),
            "revisao_local": bool(
                ultimo.get("revisao_local")),
            "local": bool(ultimo.get("local")),
        })
        if not pagina["resumo"]:
            # Estudo de versao antiga: so assunto/fonte
            # foram guardados. Honesto, sem preencher.
            pagina["resumo"] = (
                "(estudo de uma versão anterior: guardei "
                "o assunto e a fonte, mas não o resumo — "
                "não vou inventar um agora)")
        if not pagina["lacuna"]:
            pagina["lacuna"] = sabedoria.lacuna_honesta(
                {"assunto": pagina["assunto"],
                 "fonte": pagina["fonte"]})
        return pagina
    # Nao estudou hoje: motivo real, nesta ordem.
    if not sede_ligada:
        pagina["motivo_sem_estudo"] = (
            "minha sede de sabedoria tá desligada — "
            "liga de novo ou diz 'aprende algo novo "
            "agora' que eu estudo na hora")
    else:
        pode, motivo = sabedoria.pode_estudar_agora(
            agora, intensidade=intensidade,
            silencio=silencio)
        if not pode:
            pagina["motivo_sem_estudo"] = motivo
        else:
            pagina["motivo_sem_estudo"] = (
                "ainda não chegou minha hora de estudar "
                "hoje (confiro de tempos em tempos, no "
                "ritmo %s) — ou diz 'aprende algo novo "
                "agora' que eu vou já" % intensidade)
    return pagina


def _lacunas_gerais(estado, historico):
    """O que ele ainda nao sabe, de verdade: regras
    esperando a Muse + assuntos do catalogo que nunca
    estudou. Maximo 4 linhas, sem encher a tela."""
    lacunas = []
    for item in estado.get("pendentes") or []:
        if isinstance(item, dict) \
                and item.get("status") == "pendente":
            lacunas.append(
                "Regra esperando a Muse aprovar na "
                "carta: \"%s\" (não vale ainda)."
                % (item.get("regra") or ""))
    try:
        import sabedoria
        estudados = {
            str(h.get("assunto") or "").lower()
            for h in historico}
        nunca = [a for a in sabedoria.assuntos_catalogo()
                 if a.lower() not in estudados]
        if nunca:
            lacunas.append(
                "Assuntos que eu ainda não estudei: %s."
                % ", ".join(nunca[:3]))
    except Exception:
        pass
    if not historico:
        lacunas.append(
            "Meu caderno tá vazio ainda: nenhum estudo "
            "guardado até aqui.")
    return lacunas[:4]


def texto_caderno(pagina):
    """Pagina em texto pra Conversa/chat, em personagem,
    sem frase generica de robo."""
    if not pagina.get("estudou_hoje"):
        linhas = [
            "Senhor, meu caderno de hoje tá em branco: "
            "não estudei ainda porque %s."
            % (pagina.get("motivo_sem_estudo")
               or "ainda não chegou a hora")]
        if pagina.get("ultimos"):
            ultimo = pagina["ultimos"][0]
            linhas.append(
                "O último estudo foi %s: %s (fonte: %s)."
                % (ultimo["data"], ultimo["assunto"],
                   ultimo["fonte"]))
        for lacuna in pagina.get("lacunas_gerais") or []:
            linhas.append("Ainda não sei: %s" % lacuna)
        return "\n".join(linhas)
    linhas = [
        "Caderno de hoje, Senhor — estudei %s%s."
        % (pagina["assunto"],
           (" (escolhi porque %s)" % pagina["motivo"])
           if pagina.get("motivo") else ""),
        "O que aprendi: %s" % pagina["resumo"],
        "Fonte: %s" % pagina["fonte"],
    ]
    if pagina.get("ligacao"):
        linhas.append(pagina["ligacao"])
    if pagina.get("lacuna"):
        linhas.append("O que ainda não sei: %s"
                      % pagina["lacuna"])
    if pagina.get("revisao_local"):
        linhas.append(
            "Meu cérebro local organizou esta página "
            "aqui dentro, sem sair do PC.")
    quiz = pagina.get("quiz") or {}
    if quiz.get("pergunta"):
        linhas.append(quiz["pergunta"])
        for indice, opcao in enumerate(
                quiz.get("opcoes") or []):
            linhas.append("%d) %s" % (indice + 1, opcao))
        if quiz.get("opcoes"):
            linhas.append(
                "Aperta a alternativa na tela Caderno "
                "— quiz opcional, sem nota nem "
                "cobrança.")
    return "\n".join(linhas)


def conferir_quiz(pagina, escolha):
    """(acertou_ou_None, texto). escolha = indice 0..n.
    Sem opcoes (pergunta aberta), nao finge correcao."""
    quiz = (pagina or {}).get("quiz") or {}
    opcoes = quiz.get("opcoes") or []
    correta = quiz.get("correta")
    if not opcoes or correta is None:
        return None, ("Esse quiz é de responder com "
                      "suas palavras, Senhor — confere "
                      "no resumo do caderno de hoje.")
    try:
        escolha = int(escolha)
    except Exception:
        escolha = -1
    if escolha == correta:
        return True, ("Isso aí, Senhor: acertou. É o "
                      "que eu aprendi hoje, guardado na "
                      "galáxia com a fonte.")
    return False, ("Quase, Senhor: a certa era a %d — "
                   "\"%s\" Sem cobrança: o caderno fica "
                   "aqui pra reler quando quiser."
                   % (correta + 1, opcoes[correta]))
