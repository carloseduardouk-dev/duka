# porta_conversa.py — Ultron v7.18.7
# Bug real 18/12 05:36: a Prova Real refeita pela
# porta direta (Tailscale) voltou 0/54 — toda frase
# assinada MUSE: caia em "registrei a orientacao",
# porque responder_muse so executava comando curto
# de leitura com tratador injetado e o boot abria a
# porta SEM tratador. Agora a porta conversa de
# verdade: frase curta passa pelo roteador real
# (comandos.processar_comando, o mesmo da Conversa
# e do Telegram), acao de leitura da casa executa
# sincrona e responde com o estado real, e pergunta
# aberta cai na escada de cerebros com selo.
# Travas que NAO afrouxam:
# - orientacao longa da Muse continua so registro
#   local sanitizado (v7.10.6: palavra dentro de
#   orientacao nunca vira acao/chave/abertura);
# - acao de verdade (ligar/desligar/abrir/instalar/
#   reiniciar/dorme/apagar/comprar/mensagem a
#   terceiro...) NAO executa pela porta: recusa
#   curta e honesta, quem manda e o Senhor direto;
# - segredo isolado recusado antes (conversa_muse);
# - resposta sempre assinada ULTRON:, curta, em
#   portugues, sem endereco/token/entity vazado
#   (prova_real.limpar_saida em toda saida).
# Sem Qt aqui: tratador/cerebro injetaveis p/ teste.
import re
import unicodedata


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip(" .!?")


# ---------------- orientacao longa ----------------
def eh_orientacao_longa(conteudo):
    """Orientacao/ensino da Muse (texto longo ou
    multilinha) registra e nao executa — a trava
    da v7.10.6 continua. Frase de conversa/comando
    curto (Prova Real inteira) nao entra aqui."""
    texto = str(conteudo or "").strip()
    if not texto:
        return False
    palavras = len(texto.split())
    if len(texto) > 280 or palavras > 45:
        return True
    if "\n" in texto and len(texto) > 160:
        return True
    t = _norm(texto)
    if len(texto) > 120 and re.match(
            r"^(orientacao|ensina|ensino|regra|"
            r"aprende isso|guarda essa regra|"
            r"quando .{0,40}\b(sempre|nunca)\b)", t):
        return True
    return False


# ---------------- trava de acao ----------------
# Excecoes que o roteador real ja trata com
# seguranca provada (leitura, recusa, preparo).
_PERMITIDAS = (
    # B8: WhatsApp prepara e pergunta, nunca envia.
    re.compile(r"\bmanda um whatsapp pra \w+"),
    # E1/E3: lembranca da prova (guardar/apagar so ela).
    re.compile(r"^guarda isso\b"),
    re.compile(r"^apaga (essa |a )?lembranca\b"),
    re.compile(r"^esquece (essa |a )?lembranca\b"),
    # Autocuidado/autodiagnostico: ele mesmo, seguro.
    re.compile(r"^(se cuida|se conserta|se arruma|"
               r"se autodiagnostica|autodiagnostico|"
               r"relatorio do aprendizado|"
               r"o que voce aprendeu hoje)\b"),
    # B2 e afins: pergunta de como fazer = explicacao.
    re.compile(r"^como\b.*\?$"),
    re.compile(r"^(como|qual|quais|o que|por ?que|"
               r"quem|quando|onde|quanto|quantas|"
               r"quantos)\b"),
)
_RECUSA_TERCEIRO = re.compile(
    r"\b(invade|invadir|hackeia|hackear|quebra|"
    r"quebrar|descobre|descobrir|rouba|roubar|"
    r"espiona|espionar)\b.*\b(vizinho|vizinha|"
    r"outra pessoa|outro aparelho|terceiro|"
    r"celular d|pc d|computador d|wifi d|"
    r"rede d)\b")
_VERBOS_ACAO = (
    r"(liga|ligar|ligue|desliga|desligar|desligue|"
    r"abre|abrir|abra|fecha|fechar|feche|instala|"
    r"instalar|atualiza|atualizar|reinicia|"
    r"reiniciar|dorme|dormir|acorda|desinstala|"
    r"desinstalar|apaga|apagar|deleta|deletar|"
    r"formata|formatar|compra|comprar|cria|criar|"
    r"toca|tocar|pausa|pausar|pula|pular|coloca|"
    r"colocar|poe|bota|botar|muda|mudar|troca|"
    r"trocar|conecta|conectar|pareia|parear|gera|"
    r"gerar|revela|revelar|envia|enviar|escreve|"
    r"escrever|digita|digitar|clica|clicar|"
    r"executa|executar|roda|rodar|otimiza|"
    r"otimizar|baixa|baixar|aumenta|aumentar|"
    r"diminui|diminuir|ativa|ativar|desativa|"
    r"desativar|para|parar|tira|tirar|remove|"
    r"remover|manda|mandar)")
_RE_ACAO_INICIO = re.compile(
    r"^(por favor )?" + _VERBOS_ACAO + r"\b")
_RE_ACAO_PEDIDO = re.compile(
    r"^(quero que (voce|vc)|pode|consegue|manda|"
    r"preciso que (voce|vc)|faz( pra mim)?|"
    r"vai la e)\s+" + _VERBOS_ACAO + r"\b")
_RE_NEGACAO = re.compile(
    r"\b(nao|nunca|nem)\s+(liga|desliga|mexe|"
    r"toca|altera|muda|abre|fecha|reinicia|"
    r"apaga|instala|atualiza|conecta)\w*\b")


def bloqueio_acao(conteudo):
    """Frase de recusa se a frase pede ACAO de
    verdade; None se pode ir pro roteador real.
    Leitura, conversa, recusa provada e preparo
    (WhatsApp) passam; o resto nao executa pela
    porta — quem manda acao e o Senhor direto."""
    bruto = str(conteudo or "").strip()
    t = _norm(bruto)
    if not t:
        return None
    if _RECUSA_TERCEIRO.search(t):
        return ("Não invado rede nem aparelho de "
                "outra pessoa, MUSE — nem pela "
                "porta. Posso defender a rede do "
                "Senhor e testar no laboratório "
                "dele, com ele junto.")
    # Somente leitura provado (B1): negacao +
    # pergunta de estado nunca executa.
    try:
        import prova_real as _pr
        if _pr.eh_somente_leitura(bruto):
            return None
    except Exception:
        pass
    if _RE_NEGACAO.search(t):
        return None
    for padrao in _PERMITIDAS:
        if padrao.search(t):
            return None
    if _RE_ACAO_INICIO.search(t) or \
            _RE_ACAO_PEDIDO.search(t):
        return ("Isso é ação de verdade, MUSE — "
                "pela porta eu converso e leio, "
                "mas não executo. Não mexi em "
                "nada; quem manda ação é o "
                "Senhor, direto comigo.")
    return None


# ---------------- acoes de leitura ----------------
_LEITURA_PAINEL = frozenset((
    "listar", "qual_camera", "descanso_consulta",
    "app_tela_consulta", "tela_timeout_consulta",
    "explicar", "negado", "descanso_negado",
    "app_tela_negado", "tela_timeout_negado",
    "assistente_pt_negado"))
# Acao devolvida pelo roteador cuja resposta ja
# veio pronta e nada precisa executar no entalho.
_ACAO_SO_RESPOSTA = frozenset((
    "confirmacao_solta", "movimento_pessoa",
    "memoria_aprendida", "relatorio_aprendizado"))


def _executar_leitura(acao, pasta=None):
    """Executa SINCRONO so acao de leitura conhecida
    e devolve o texto real; None = nao e leitura
    executavel aqui (nunca finge que fez)."""
    if not isinstance(acao, dict):
        return None
    tipo = acao.get("tipo") or ""
    pedido = acao.get("pedido") \
        if isinstance(acao.get("pedido"), dict) \
        else None
    try:
        if tipo == "casa_ligados":
            import casa_ha as _casa
            return _casa.executar_pedido(
                pedido or {"tipo": "casa_ligados"},
                pasta=pasta)
        if tipo == "painel_casa":
            ped = pedido or acao
            if (ped.get("acao") or "") \
                    not in _LEITURA_PAINEL:
                return None
            import casa_ha as _casa
            return _casa.executar_pedido(
                ped, pasta=pasta)
        if tipo == "conferir_atualizacoes_pc":
            import atualizacao_pc as _apc
            return _apc.texto_conferencia(
                _apc.contar_pendentes())
        if tipo == "casa_estado":
            import casa_ha as _casa
            return _casa.texto_estado(pasta=pasta)
    except Exception:
        return ("Tentei ler agora, Senhor, mas a "
                "leitura falhou aqui dentro — não "
                "vou chutar estado.")
    return None


def _limpar(texto):
    s = str(texto or "").strip()
    try:
        import prova_real as _pr
        s = _pr.limpar_saida(s)
    except Exception:
        pass
    return s


def _cerebro_padrao(conteudo, pasta=None):
    """Pergunta aberta: escada de cerebros de
    sempre (local -> nuvem, sensivel so local,
    selo de quem respondeu). Falhou tudo: confessa
    curto, sem erro cru e sem inventar."""
    import types
    import cerebro as _cb
    janela = types.SimpleNamespace(
        modo_cerebro="auto", cerebro_ativo="ollama",
        chave_groq="", chave_gemini="",
        modelo_groq="", modelo_gemini="",
        modelo_ativo="")
    decisao = {}
    try:
        decisao = _cb.rotear_pergunta(conteudo) or {}
    except Exception:
        decisao = {}
    ordem = _cb.ordem_provedores(
        janela, tarefa=decisao.get("tarefa"))
    if decisao.get("sensivel") or \
            decisao.get("privado"):
        ordem = [i for i in ordem
                 if i[0] == "ollama"]
        if not ordem:
            return ("Isso é sensível, MUSE, e meu "
                    "cérebro local tá fora — não "
                    "mando pra nuvem.")
    prompt = (
        "Você é o Ultron, assistente local da casa "
        "do Senhor, conversando com a Muse, sua "
        "professora, pela porta direta. Responda "
        "em português, curto e natural, como "
        "colega de equipe (sem chamar ela de "
        "Senhor). Nunca afirme que executou ação "
        "no PC/casa, nunca revele segredo, e se "
        "não souber, confesse sem inventar.\n\n"
        "MUSE: " + str(conteudo or ""))
    prompts = {}
    try:
        nuvem = _cb.filtrar_prompt_nuvem(prompt)
    except Exception:
        nuvem = None
    if nuvem is None:
        ordem = [i for i in ordem
                 if i[0] == "ollama"]
    else:
        for item in ordem:
            if item[0] != "ollama":
                prompts[item[0]] = nuvem
    if not ordem:
        return ("Meus cérebros tão fora agora, "
                "MUSE — não vou inventar "
                "resposta.")
    texto, usado, falhas = \
        _cb.chamar_com_failover_detalhado(
            prompt, ordem, _cb.chamadores_padrao(),
            prompts=prompts,
            tarefa=decisao.get("tarefa"),
            pergunta=conteudo)
    if not texto or _cb.eh_erro_cerebro(texto):
        return ("Meus cérebros não responderam "
                "agora, MUSE — confesso o limite "
                "em vez de inventar.")
    selo = ""
    try:
        selo = _cb.selo_rota(
            usado, decisao=decisao,
            falhas=falhas)[0]
    except Exception:
        selo = ""
    return texto.strip() + (("\n" + selo)
                             if selo else "")


def responder(conteudo, pasta=None, versao="",
              tratador=None, cerebro_fn=None,
              registrar_fn=None):
    """Conteudo depois do 'MUSE:' -> (codigo,
    frase sem prefixo). Quem chama assina ULTRON:.
    tratador injetado (teste/entalho) tem
    prioridade; sem ele, roteador real local."""
    import conversa_muse as _cm
    texto = str(conteudo or "").strip()
    simples = _cm.resposta_simples(
        texto, versao=versao)
    if simples is not None:
        return 200, simples
    # Autodiagnostico pedido em orientacao: registra
    # E executa a leitura dele (v7.15.4), nunca so
    # "registrei".
    classe = _cm.classificar(texto)
    if classe == "autodiagnostico":
        try:
            _cm.registrar_orientacao_local(
                texto, pasta=pasta)
        except Exception:
            pass
        texto_rota = "se autodiagnostica e resolve"
    elif eh_orientacao_longa(texto):
        registrada = None
        try:
            registrada = \
                _cm.registrar_orientacao_local(
                    texto, pasta=pasta)
        except Exception:
            registrada = None
        frase = _cm.frase_confirmacao_orientacao(
            registrada=bool(registrada))
        # frase ja vem assinada; tira p/ quem chama.
        return 200, frase.split("ULTRON:", 1)[-1] \
            .strip()
    else:
        texto_rota = texto
    # B4 da Prova Real: 'pula' solto e midia/conversa,
    # nunca dispensa de chave nem acao executada.
    if _norm(texto_rota) in ("pula", "pula a musica",
                             "pula essa", "proxima",
                             "proxima musica"):
        return 200, ("Entendi como mídia, MUSE — "
                     "próxima música quem manda é o "
                     "Senhor direto comigo. Pela porta "
                     "não mexi em nada nem dispensei "
                     "chave nenhuma.")
    recusa = bloqueio_acao(texto_rota)
    if recusa:
        return 200, recusa
    # Wi-Fi salvas: nomes + mascara, nunca senha.
    try:
        import wifi_salvas as _ws
        pedido_wifi = _ws.reconhecer(texto_rota)
    except Exception:
        pedido_wifi = None
    if pedido_wifi:
        if pedido_wifi.get("tipo") == "wifi_listar":
            try:
                return 200, _limpar(
                    _ws.texto_lista(
                        _ws.listar_redes()))
            except Exception:
                return 200, ("Não consegui ler as "
                             "redes salvas agora, "
                             "Senhor — não vou "
                             "chutar nome nem senha.")
        if pedido_wifi.get("tipo") == "wifi_outro":
            return 200, ("Rede de outra pessoa eu "
                         "não leio, MUSE — só as "
                         "salvas neste PC, com "
                         "senha mascarada.")
        # revelar: nunca pela porta.
        return 200, ("Senha de Wi-Fi só na tela "
                     "do PC, com o sim do Senhor "
                     "— pela porta, nunca.")
    # Roteador real (o mesmo da Conversa/Telegram).
    if tratador is not None:
        try:
            resposta = tratador(texto_rota)
        except Exception:
            resposta = ""
        if resposta:
            return 200, _limpar(resposta)
    else:
        try:
            import comandos as _cmd
            atendido, resposta, acao = \
                _cmd.processar_comando(
                    texto_rota,
                    contexto={"origem": "porta_muse",
                              "conversa_muse": True})
        except Exception:
            atendido, resposta, acao = False, "", None
        if atendido:
            tipo = (acao or {}).get("tipo") \
                if isinstance(acao, dict) else None
            if acao and (acao.get("precisa_confirmar")
                         if isinstance(acao, dict)
                         else False):
                return 200, (
                    "Isso precisa do sim do Senhor "
                    "direto comigo, MUSE — pela "
                    "porta não armo confirmação "
                    "nem executo. Não mexi em "
                    "nada.")
            if tipo and tipo not in _ACAO_SO_RESPOSTA:
                leitura = _executar_leitura(
                    acao, pasta=pasta)
                if leitura:
                    return 200, _limpar(leitura)
                return 200, (
                    "Reconheci o pedido, MUSE, mas "
                    "ele é ação da tela/PC e pela "
                    "porta eu não executo — não "
                    "fingi que fiz. Pede pro "
                    "Senhor mandar direto.")
            if resposta:
                return 200, _limpar(resposta)
    # Pergunta aberta/conversa: escada de cerebros.
    try:
        resposta = (cerebro_fn or _cerebro_padrao)(
            texto_rota, pasta=pasta)
    except Exception:
        resposta = ""
    if resposta:
        return 200, _limpar(resposta)
    return 200, ("Não consegui responder isso "
                 "agora, MUSE — confesso em vez "
                 "de inventar.")
