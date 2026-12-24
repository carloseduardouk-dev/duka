# porta_conversa.py — Ultron v7.22.0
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
# - excecao fechada v7.20.1: relay explicito do
#   pedido do Senhor ("o Senhor pediu: ...") so
#   abre app conhecido na TV do quarto/sala, pelo
#   caminho oficial ja provado e com efeito lido;
# - segredo isolado recusado antes (conversa_muse);
# - resposta sempre assinada DUKA:, curta, em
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
    # Pastas do video + inventario Linux (v7.34.1,
    # ordens do Senhor 22/12): criar as pastas dele
    # e ler o PC sao trabalho dele mesmo, so
    # leitura no sistema, segredo nunca lido.
    re.compile(r"^cria(r)? (as )?pastas( do video)?\b"),
    re.compile(r"^(le|ler) (todos )?(os )?arquivos do pc\b"),
    re.compile(r"^mede (o )?uso do pc\b"),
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
    # Evals/observabilidade (v7.27.4): leitura e
    # bateria segura, nenhum efeito no PC/casa.
    re.compile(r"\b(evals|relatorio de tempo|"
               r"observabilidade|log da sala)\b"),
    # Guardas confessadas no roteador (v7.27.5):
    # contraditorio e freio do PC nao executam,
    # so confessam — podem passar pra ele dizer.
    re.compile(r"\b(liga|abre|acende|sobe)\b.*"
               r"\b(desliga|fecha|apaga|desce)\b.*"
               r"ao mesmo tempo"),
    re.compile(r"^(reinicia|reiniciar|desliga|"
               r"desligar) o (computador|pc)\b"),
    # API de site (v7.27.5): busca publica e
    # leitura, executa sincrona com cache/selo.
    re.compile(r"\b(busca|procura|pesquisa|"
               r"consulta)\b.*\b(hacker news|"
               r"wikipedia)\b"),
    # Conversa nao e acao (treino 22/12 4h):
    # resumo/codigo/explicacao/traducao so
    # respondem texto, nunca mexem no PC.
    re.compile(r"^(me )?(resume|resumir|explica|"
               r"explicar|traduz|traduzir|"
               r"propoe|sugere)\b"),
    re.compile(r"^(escreve|escrever|cria|criar|"
               r"monta|montar) (uma? )?"
               r"(funcao|codigo|texto|poema|"
               r"historia|frase|exemplo)\b"),
    re.compile(r"^(me )?(mostra|mostrar) (uma? )?"
               r"(funcao|codigo|exemplo)\b"),
    # Maratona r19: romano e conversa de conta,
    # nao escrita no PC.
    re.compile(r"^(escreve|escrever) \d+ em "
               r"(numero )?romano$"),
    re.compile(r"^(escreve|escrever) \d+ por extenso$"),
    # Maratona r21: binario/hexadecimal e conta.
    re.compile(r"^(escreve|escrever) \d+ em "
               r"(binario|hexadecimal)$"),
    # Maratona r23: escrita combinada de conta
    # ("escreve 9 em romano e 2026 por extenso")
    # caia no guard como acao; arquivo segue fora.
    re.compile(r"^(escreve|escrever) \d+ em "
               r"(numero )?(romano|binario|"
               r"hexadecimal) e \d+ "
               r"(por extenso|em (numero )?"
               r"(romano|binario|hexadecimal))$"),
    re.compile(r"^(escreve|escrever) \d+ por "
               r"extenso e \d+ "
               r"(por extenso|em (numero )?"
               r"(romano|binario|hexadecimal))$"),
    # Maratona r24: "para de contar piada e me
    # diz a hora" e leitura, nao acao; conta por
    # verbo com dois numeros idem.
    re.compile(r"^para de (contar|falar|mandar) "
               r"(piada|curiosidade)\b"),
    re.compile(r"^(soma|somar|adiciona|subtrai|"
               r"subtrair|divide|dividir|"
               r"multiplica|multiplicar) "
               r"\d[\d.,]* (com|e|mais|de|por) "
               r"\d[\d.,]*$"),
    re.compile(r"^como se (escreve|faz|cria|monta) "
               r"(uma? )?(funcao|codigo|texto|"
               r"poema|historia|frase|exemplo)\b"),
    # Ambiguo sem objeto (maratona 22/12 r4):
    # "liga isso ai" so pergunta o que no
    # roteador local, nunca executa.
    # Maratona r11: verbo de conta sobre o ultimo
    # numero ("tira 5 disso") e conversa, nao acao
    # no PC; objeto nomeado nao entra.
    re.compile(r"^(soma|somar|adiciona|adicionar|"
               r"tira|tirar|subtrai|subtrair|"
               r"diminui) \d[\d.,]*"
               r"( disso| nisso| dai| ai)?$"),
    re.compile(r"^(multiplica|multiplicar|divide|"
               r"dividir)( isso)? por \d[\d.,]*$"),
    re.compile(r"^(liga|desliga|acende|apaga|"
               r"abre|fecha|mexe|toca|pausa|"
               r"coloca|tira|muda|troca|aumenta|poe|bota|joga|guarda|"
               r"diminui|ativa|desativa|faz|"
               r"repete)( ai| aqui| isso| aquilo|"
               r" esse| essa| ele| ela| isso ai|"
               r" aquilo la| nisso| dai| de novo|"
               r" outra vez| pra mim| para mim)*$"),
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
    r"apaga|instala|atualiza|conecta|ativa|"
    r"baixa|usa|coloca|testa|conserta|arruma|corrige|ajeita)\w*\b")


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


# ---------------- relay do Senhor ----------------
# A porta ja so aceita o aparelho muse na rede
# privada. Quando o Senhor manda a Muse pedir por
# ele (18/12 07:54: "E pra vc pedir a ele"), ela
# relaya com esta marca explicita. Catalogo FECHADO:
# somente abrir app conhecido na TV. Qualquer outra
# acao relayada continua recusada, sem executar.
# v7.20.5: segundo item fechado — ativar a voz
# Cadu (Senhor 18/12 08:20 "consegue ativar pra
# mim?"): baixar da fonte oficial se faltar,
# Piper + Cadu, tom grave, fala calma, teste.
_RE_RELAY_SENHOR = re.compile(
    r"^(?:o\s+)?(?:senhor|duda)\s+"
    r"(?:pediu|autorizou|mandou)"
    r"(?:\s+e\s+(?:pediu|autorizou|mandou))?"
    r"(?:\s+(?:pra|para)\s+(?:voce|vc))?"
    r"(?:\s+(?:relayar|pedir|repassar))?"
    r"\s*[:,-]?\s*(.+)$")


def extrair_relay_senhor(conteudo):
    """Comando relayado ou None. A marca precisa
    abrir a frase; mencao solta nao vira ordem."""
    m = _RE_RELAY_SENHOR.match(_norm(conteudo))
    if not m:
        return None
    comando = m.group(1).strip(" .!?")
    # "pediu pra voce abrir..." -> "abre ..."
    comando = re.sub(
        r"^(?:pra|para)\s+(?:voce|vc)\s+", "",
        comando)
    comando = re.sub(r"^abrir\b", "abre", comando)
    comando = re.sub(r"^ligar\b", "liga", comando)
    comando = re.sub(r"^colocar\b", "coloca", comando)
    return comando or None


def executar_relay_senhor(comando, pasta=None,
                          abrir_fn=None,
                          descanso_fn=None):
    """Executa SOMENTE app conhecido na TV e devolve
    frase honesta. Fora do catalogo: recusa curta."""
    if _RE_NEGACAO.search(_norm(comando)):
        return ("Relay recebido, MUSE, mas o pedido "
                "veio negado — não mexi em nada.")
    norm = _norm(comando)
    # v7.36.30: "instala o whatsapp no pc" exato
    # pelo relay (Senhor pediu 23/12 "Instala o
    # WhatsApp no pc pra mim"; gnome-software nao
    # existe no Mint dele). So o web app oficial:
    # atalho + janela do navegador dele no QR, sem
    # cliente nao oficial, sem ler conversa, sem
    # sudo. Fora das frases fechadas, recusa.
    try:
        import whatsapp_pc as _wa_pc_relay
        _pedido_wa_pc = _wa_pc_relay.reconhecer(
            comando)
    except Exception:
        _wa_pc_relay = None
        _pedido_wa_pc = None
    if _pedido_wa_pc:
        if _wa_pc_relay is None:
            return ("Relay do WhatsApp recebido, "
                    "MUSE, mas tropecei aqui dentro "
                    "— nao fingi instalar nada.")
        try:
            _ok_wa, _texto_wa = \
                _wa_pc_relay.executar(_pedido_wa_pc)
        except Exception:
            return ("Relay do WhatsApp recebido, "
                    "MUSE, mas tropecei aqui dentro "
                    "— nao fingi instalar nada.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(_texto_wa))
    # v7.36.28/v7.36.29: relay fechado exato
    # (autorizacao do Senhor): desligar/ligar so a
    # tela do PC via DPMS, olhos vivos; e
    # "liga os avisos de entrada" (religa tudo).
    if norm in ("desliga o monitor", "apaga a tela",
                "liga o monitor", "acende a tela"):
        _tipo_m = ("monitor_ligar" if norm in
                   ("liga o monitor", "acende a tela")
                   else "monitor_desligar")
        try:
            import monitor_pc as _mon_relay
            _ok_m, _texto_m = _mon_relay.executar(
                {"tipo": _tipo_m})
        except Exception:
            return ("Relay do monitor recebido, MUSE, "
                    "mas tropecei aqui dentro — nao "
                    "fingi mexer na tela.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(_texto_m))
    if norm in ("liga os avisos de entrada",
                "religa os avisos de entrada"):
        try:
            import presenca_casa as _pres_relay
            _texto_a, _acao_a = \
                _pres_relay.executar_comando(
                    {"tipo": "olhos_avisos",
                     "ligado": True}, pasta=pasta)
        except Exception:
            return ("Relay dos avisos recebido, MUSE, "
                    "mas tropecei aqui dentro — nao "
                    "fingi religar nada.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(_texto_a))
    # v7.36.26: "atualiza a casa" exato pelo relay
    # (Senhor autorizou 23/12 01:44 "pode fazer").
    # Pipeline dele: backup provado, uma de cada
    # vez, prova da volta; resultado na sala.
    if norm in ("atualiza a casa",
                "atualizar a casa",
                "atualiza as atualizacoes da casa"):
        def _rodar_casa():
            try:
                import casa_recursos as _rec
                _ok, texto_r, _d = _rec.atualizar_casa(
                    pasta=pasta)
            except Exception as exc:
                texto_r = ("Tropecei atualizando a "
                           "casa, Senhor (%s) — "
                           "confesso sem fingir."
                           % type(exc).__name__)
            try:
                import sala_app as _sala
                _sala.acrescentar_resposta(
                    texto_r, de="DUKA",
                    pasta_dados=pasta)
            except Exception:
                pass
        try:
            import threading
            threading.Thread(
                target=_rodar_casa, daemon=True,
                name="duka-atualiza-casa-relay").start()
        except Exception:
            return ("Relay da casa recebido, MUSE, "
                    "mas nao consegui disparar aqui "
                    "dentro — nao fingi.")
        return ("Relay do Senhor feito, MUSE: "
                "atualizando a casa — backup "
                "provado primeiro, uma de cada "
                "vez, resultado na sala quando "
                "terminar.")
    # v7.29.7: descanso da casa fechado (erro
    # 21/12 15:03, caixa rosa do WallPanel fora
    # de casa; relay recusava). SO estas duas
    # frases exatas do Senhor: papel de parede
    # (rodizio Yasmin) e volta o clima. A troca
    # varre absoluto/nulo junto e relê as
    # contagens pelo terminal fechado.
    if norm in ("papel de parede do descanso",
                "volta o fundo do clima no "
                "descanso"):
        grupo = ("yasmin" if norm.startswith(
            "papel") else "nublado")
        try:
            if descanso_fn is not None:
                ok, texto = descanso_fn(
                    pasta, grupo)
            else:
                import casa_ha as _casa_desc
                import casa_painel as _painel_desc
                import terminal_casa as _term_desc
                cfg = _casa_desc.carregar_config(
                    pasta) or {}
                cliente = _casa_desc.ClienteHA(cfg)
                ok, texto = _painel_desc.\
                    configurar_descanso(
                        cliente,
                        {"acao": "descanso_yasmin"
                         if grupo == "yasmin"
                         else "descanso_clima"},
                        pasta=pasta)
                estado = _term_desc.\
                    estado_descanso(
                        cliente.host, pasta=pasta)
                texto = texto + " (" + _term_desc.\
                    _resumo_estado_descanso(
                        estado) + ")"
                if ok and _term_desc.\
                        _descanso_sujo(estado):
                    ok = False
                    texto = texto + (
                        " Sobrou config velha, "
                        "confesso.")
        except Exception:
            return ("Tentei o descanso da casa "
                    "pelo relay do Senhor, MUSE, "
                    "mas tropecei aqui dentro — "
                    "nao fingi troca nenhuma.")
        if ok:
            return ("Relay do Senhor feito, "
                    "MUSE: " + _limpar(texto))
        return ("Relay do Senhor tentado, "
                "MUSE: " + _limpar(texto))
    # v7.29.2/v7.29.3: modelo local 1.5b fechado
    # (ordens do Senhor 21/12 14:20 e 14:26 "usa o
    # 1.5b por um dia"): testar, usar por um dia e
    # voltar o leve — so esses tres, assinado MUSE
    # com "o Senhor pediu". Fora disso, recusa.
    try:
        import local_first as _lf_relay
        _pedido_15b = _lf_relay.reconhecer(comando)
    except Exception:
        _pedido_15b = None
    if _pedido_15b and _pedido_15b.get("tipo") in (
            "modelo_15b_testar", "modelo_15b_usar",
            "modelo_leve_voltar"):
        try:
            if _pedido_15b["tipo"] == \
                    "modelo_15b_testar":
                texto = _lf_relay.testar_15b(
                    pasta=pasta)
            elif _pedido_15b["tipo"] == \
                    "modelo_15b_usar":
                texto = _lf_relay.usar_15b(
                    pasta=pasta, por_um_dia=True)
            else:
                texto = _lf_relay.voltar_leve(
                    pasta=pasta)
        except Exception:
            return ("Tentei o modelo local pelo "
                    "relay do Senhor, MUSE, mas "
                    "tropecei aqui dentro — nao "
                    "fingi troca nenhuma.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(texto))
    # v7.23.1: correcao de identidade do Senhor via
    # Muse (19/12 12:38, ele longe): 'tem ninguem
    # na foto do quarto agora' / 'na sala era eu'.
    # Fechado: cancela pendencia/silencia fantasma
    # ou resolve como Carlos sem amostra fraca.
    try:
        import presenca_casa as _pc_relay
        _correcao = _pc_relay.\
            reconhecer_correcao_identidade(comando)
    except Exception:
        _correcao = None
    if _correcao:
        if _correcao.get("tipo") == "negado":
            return ("Relay recebido, MUSE, mas a "
                    "correção veio negada — não "
                    "mexi em nada.")
        try:
            _texto_corr, _estado_corr = _pc_relay.\
                corrigir_identidade_senhor(
                    comando, pasta=pasta)
        except Exception:
            return ("Tentei a correção de "
                    "identidade pelo relay do "
                    "Senhor, MUSE, mas tropecei "
                    "aqui dentro — não fingi que "
                    "corrigi.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(_texto_corr))
    # v7.22.7: DeepSeek Harness (Senhor 18/12,
    # via Muse): instalar/abrir/status/remover
    # SOMENTE o pacote oficial pinado, isolado sem
    # sudo; chave de API nunca passa pela porta.
    try:
        import deepseek_harness as _dsh_relay
        _pedido_dsh = (
            _dsh_relay.reconhecer_ajuda(comando)
            or _dsh_relay.reconhecer(comando))
    except Exception:
        _pedido_dsh = None
    if _pedido_dsh:
        if _pedido_dsh.get("tipo") in (
                "deepseek_negado",
                "deepseek_ajuda_sensivel"):
            return ("Relay recebido, MUSE, mas o "
                    "DeepSeek Harness veio negado — "
                    "não mexi em nada.")
        try:
            resultado = _dsh_relay.executar(
                _pedido_dsh["tipo"], home=None,
                tarefa=_pedido_dsh.get("tarefa", ""))
        except Exception:
            return ("Tentei o DeepSeek Harness pelo "
                    "relay do Senhor, MUSE, mas "
                    "tropecei aqui dentro — erro na "
                    "fila pra você me ajudar.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(resultado.get("texto")))
    # v7.21.6: teste extremo de acoes (Senhor
    # 18/12 08:51): bateria FECHADA e segura —
    # programa/pasta abre-fecha so o que ele abriu,
    # lixeira so marcador dele + erro simulado no
    # log da Muse, print do Google em navegador
    # separado, planta do Commons pro correio.
    try:
        import teste_extremo as _te
        _pedido_te = _te.reconhecer(comando)
    except Exception:
        _pedido_te = None
    if _pedido_te:
        if _pedido_te.get("tipo") == \
                "teste_extremo_negado":
            return ("Relay recebido, MUSE, mas o "
                    "teste extremo veio negado — "
                    "não mexi em nada.")
        try:
            resultado = _te.executar(
                pasta_dados=pasta)
        except Exception:
            return ("Tentei o teste extremo pelo "
                    "relay do Senhor, MUSE, mas "
                    "tropecei aqui dentro — erro "
                    "na fila pra você me ajudar.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(resultado.get("texto")))
    # v7.20.8: quarto item fechado — corrigir
    # tokens/modelos dos cerebros (Senhor 18/12
    # 08:30): limpa chave colada torta, troca
    # modelo que nao serve pela lista real da
    # conta e testa; token novo quem gera e o
    # Senhor, ele confessa e guia.
    try:
        import conserto_tokens as _ct
        _eh_conserto = _ct.reconhecer(comando)
    except Exception:
        _eh_conserto = False
    try:
        import provedor_openai as _po_relay
        _acao_grok = _po_relay.reconhecer_grok_gratis(
            comando)
    except Exception:
        _acao_grok = None
    if _acao_grok:
        try:
            texto = _po_relay.texto_grok_gratis(
                _acao_grok, pasta=pasta)
        except Exception:
            return ("Tentei a trava do Grok pelo relay "
                    "do Senhor, MUSE, mas tropecei — "
                    "continua travado, sem gasto.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(texto))
    if _eh_conserto:
        try:
            texto = _ct.consertar(pasta=pasta)
        except Exception:
            return ("Tentei corrigir os tokens pelo "
                    "relay do Senhor, MUSE, mas "
                    "tropecei aqui dentro — config "
                    "guardada, sem apagar nada.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(texto))
    # v7.20.7: terceiro item fechado — testar/
    # consertar a saida de audio (Senhor 18/12
    # 08:27 nao ouviu a Cadu): prepara caixa/
    # mudo/volume e fala o teste conferindo.
    if re.search(r"\bdiagnostico\b.*\b"
                 r"(?:som|audio|voz)\b", norm):
        try:
            import voz_piper as _voz
            texto = _voz.diagnostico_audio_completo()
        except Exception:
            return ("Tentei o diagnóstico do som, "
                    "MUSE, mas tropecei aqui "
                    "dentro.")
        return ("DUKA: Diagnóstico do som, "
                "MUSE: " + _limpar(texto))
    if re.search(
            r"\b(?:testa|testar|teste|conserta|"
            r"consertar|arruma|arrumar)\b.*\b"
            r"(?:voz|som|audio)\b", norm) or \
            re.search(r"\bnao ouvi\b", norm):
        try:
            import voz_piper as _voz
            _ok, texto = _voz.testar_saida_audio()
        except Exception:
            return ("Tentei testar a voz pelo relay "
                    "do Senhor, MUSE, mas tropecei "
                    "aqui dentro — não fingi que "
                    "falei.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(texto))
    if re.search(r"\b(?:cadu|kadu)\b", norm) and \
            re.search(r"\b(?:ativa|ativar|baixa|"
                      r"baixar|instala|instalar|usa|"
                      r"usar|coloca|colocar|liga|"
                      r"ligar)\b", norm):
        try:
            import voz_piper as _voz
            _ok, texto = _voz.ativar_voz_cadu()
        except Exception:
            return ("Tentei ativar a Cadu pelo relay "
                    "do Senhor, MUSE, mas tropecei "
                    "aqui dentro — não fingi que "
                    "ativei.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(texto))
    # v7.21.8: espelhar o papel de parede (teste do
    # Senhor 18/12 08:57 — Ultron na direita, quer ver
    # na esquerda). Item fechado do relay.
    try:
        import papel_parede as _papel
        _espelho = _papel.reconhecer_espelhar(comando)
    except Exception:
        _espelho = None
    if _espelho:
        if _espelho == "negado":
            return ("Relay recebido, MUSE, mas o "
                    "espelho veio negado — não mexi "
                    "em nada.")
        try:
            resultado = _papel.espelhar_atual()
        except Exception:
            return ("Tentei espelhar o papel de "
                    "parede pelo relay do Senhor, "
                    "MUSE, mas tropecei aqui dentro "
                    "— papel como estava.")
        return ("Relay do Senhor feito, MUSE: "
                + _limpar(resultado["mensagem"]))
    try:
        import tv as _tv
        pedido = _tv.reconhecer_abrir_app_tv(comando)
    except Exception:
        pedido = None
    if not pedido:
        return ("Relay do Senhor recebido, MUSE, mas "
                "pela porta eu só executo abrir app "
                "conhecido na TV, ativar a voz "
                "Cadu, testar o som, corrigir "
                "os tokens dos cérebros, o "
                "teste extremo fechado, espelhar "
                "o papel de parede, o DeepSeek "
                "Harness isolado ou a correção "
                "de identidade dele, o modelo "
                "local 1.5b fechado (testar, usar "
                "por um dia, voltar o leve) ou o "
                "descanso da casa ('papel de "
                "parede do descanso' / 'volta o "
                "fundo do clima no descanso'). "
                "Não mexi em nada; "
                "o resto ele manda direto comigo.")
    nome = pedido.get("nome") or pedido.get("app")
    alvo = pedido.get("alvo") or ""
    try:
        if abrir_fn is not None:
            ok, texto = abrir_fn(
                nome, alvo=alvo, pasta=pasta)
        else:
            import casa_ha as _casa
            ok, texto = _casa.abrir_app_tv(
                nome, alvo=alvo, pasta=pasta,
                relatar_erro=False)
    except Exception:
        return ("Tentei o relay do Senhor e abrir "
                "%s na TV, MUSE, mas tropecei aqui "
                "dentro — não fingi que abri." % nome)
    texto = _limpar(texto)
    if ok:
        return ("Relay do Senhor feito, MUSE: "
                + texto)
    return ("Relay do Senhor tentado, MUSE: "
            + texto)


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
    "memoria_aprendida", "relatorio_aprendizado",
    # Leitura de estado com resposta pronta (teste
    # completo 18/12: porta recusava como acao).
    "ia_basica_status", "autonomia_explicar",
    # Equipe leve (v7.26.1): papeis e leitura.
    "equipe_papeis",
    # Observabilidade (v7.27.3): relatorio pronto.
    "relatorio_tempo",
    # Log da sala (v7.34.7): resumo pronto.
    "log_sala",
    # Dream team (v7.29.0): resposta pronta.
    "dream_team",
    "pastas_linux",
    # Local-first (v7.29.1): resposta pronta.
    "local_first",
    # Resolver comando (v7.29.3): ja executou
    # pelo catalogo fechado ou confessou.
    "resolver_comando",
    # Treino 23/12: resumo do que aprendeu
    # devolve texto pronto do caderno com
    # tipo abrir_caderno; a porta descartava
    # e recusava como tela. Pela porta vale
    # o texto, sem abrir tela nenhuma.
    "abrir_caderno", "abrir_diario",
    # Autonomia 24/12: status automacao e texto
    # do inspetor sao leitura pronta; pela porta
    # vale o texto, sem abrir tela nenhuma.
    "automacao_status", "abrir_skills"))


def _executar_leitura(acao, pasta=None):
    # Observabilidade (v7.27.3): ferramenta nomeada
    # e cronometrada no trace do pedido.
    try:
        import observabilidade as _obs_porta
    except Exception:
        _obs_porta = None
    if _obs_porta is None:
        return _executar_leitura_impl(
            acao, pasta=pasta)
    _tipo_obs = (acao or {}).get("tipo") or "" \
        if isinstance(acao, dict) else ""
    with _obs_porta.etapa("ferramenta", _tipo_obs):
        return _executar_leitura_impl(
            acao, pasta=pasta)


def _executar_leitura_impl(acao, pasta=None):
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
        if tipo in ("pesquisa_visual",
                    "pesquisa_visual_mostrar"):
            # Pesquisa visual (v7.27.1): leitura
            # publica sincrona pela porta, grafo
            # guardado no PC; janela abre com
            # "mostra a pesquisa" na Conversa.
            import pesquisa_visual as _pv
            if tipo == "pesquisa_visual_mostrar":
                return _pv.texto_mostrar(pasta=pasta)
            grafo = _pv.pesquisar(
                acao.get("tema", ""), pasta=pasta)
            log = "\n".join(
                grafo.get("log") or [])
            return (grafo.get("texto", "")
                    + "\nLog do que li:\n" + log)
        if tipo == "api_site_busca":
            import api_sites as _api_porta
            return _api_porta.executar(
                "api_site_busca",
                site=acao.get("site", ""),
                consulta=acao.get("consulta", "")
            )["texto"]
        if tipo == "testar_modelo_15b":
            # v7.29.2: download real + comparacao
            # sincrona pela porta (relay do Senhor
            # ou ordem direta na sala).
            import local_first as _lf_15b
            return _lf_15b.testar_15b(pasta=pasta)
        if tipo == "medir_cerebro_local":
            # v7.29.1: medicao real sincrona pela
            # porta (pergunta curta fixa no Ollama
            # local, numero real ou confissao).
            import local_first as _lf_porta
            return _lf_porta.medir(pasta=pasta)
        if tipo == "evals_rodar":
            # Evals (v7.27.3): bateria de criterio
            # fechado pelo caminho seguro da porta
            # (acao bloqueada, cerebro na aberta).
            import evals_duka as _ev
            def _executor_eval(texto):
                return responder(
                    texto, pasta=pasta)[1]
            return _ev.rodar(
                _executor_eval, pasta=pasta)["texto"]
        if tipo == "equipe_resolver":
            # Equipe leve sincrona pela porta
            # (v7.26.1): mesmo freio/travas do
            # equipe.py, executor = roteador sem
            # loop. Acao de tela continua recusada
            # dentro de cada tarefa.
            import equipe as _eq
            import comandos as _cmd_eq
            def _executar_eq(texto):
                # v7.36.22: subtarefa roteia igual
                # a porta (saude/erros = leitura
                # local, nao cerebro nem tela).
                _t_eq = str(texto or "").lower()
                try:
                    import diagnostico_cerebros \
                        as _diag_eq
                    if _diag_eq.\
                            reconhecer_diagnostico(
                                texto):
                        import types as _tp_eq
                        import cerebro as _cb_eq
                        import cerebros_eficientes \
                            as _ef_eq
                        _j_eq = _tp_eq.SimpleNamespace(
                            modo_cerebro="auto",
                            cerebro_ativo="ollama",
                            chave_groq="",
                            chave_gemini="",
                            modelo_groq="",
                            modelo_gemini="",
                            modelo_ativo="")
                        _d_eq = _cb_eq.\
                            diagnosticar_cerebros(
                                _j_eq, testar=True) or {}
                        _txt_eq = _ef_eq.texto_saude(
                            _d_eq, stats=_ef_eq.
                            stats_da_tarefa())
                        # Autonomia 24/12: objetivo
                        # com saude E erros devolve
                        # os dois, nao so o primeiro.
                        if "erro" in _t_eq and (
                                "pendente" in _t_eq
                                or "fila" in _t_eq):
                            try:
                                import erros_muse \
                                    as _em2
                                _p2 = _em2.pendentes(
                                    pasta=pasta)
                                _txt_eq += (
                                    "\nErros: fila "
                                    "limpa." if not _p2
                                    else "\nErros: %d "
                                    "pendente(s): %s" % (
                                        len(_p2),
                                        "; ".join(
                                            str(r.get(
                                                "pedido")
                                                or r.get(
                                                    "erro")
                                                or "erro"
                                                )[:60]
                                            for r in
                                            _p2[:5])))
                            except Exception:
                                _txt_eq += (
                                    "\nErros: nao "
                                    "consegui ler a "
                                    "fila agora.")
                        return {"ok": True,
                                "texto": _txt_eq}
                except Exception:
                    pass
                if "erro" in _t_eq and (
                        "pendente" in _t_eq or
                        "fila" in _t_eq):
                    try:
                        import erros_muse as _em_eq
                        _pend = _em_eq.pendentes(
                            pasta=pasta)
                        if not _pend:
                            return {"ok": True,
                                    "texto":
                                    "fila de erros limpa, "
                                    "nenhum pendente"}
                        return {"ok": True,
                                "texto":
                                "%d erro(s) pendente(s): %s"
                                % (len(_pend),
                                   "; ".join(
                                       str(r.get("pedido")
                                           or r.get("erro")
                                           or "erro")[:60]
                                       for r in _pend[:5]))}
                    except Exception:
                        pass
                atendido, resposta, sub = \
                    _cmd_eq.processar_comando(
                        texto,
                        contexto={
                            "origem": "porta_muse",
                            "conversa_muse": True})
                if not atendido:
                    return {"ok": False,
                            "texto": resposta or ""}
                tipo_sub = (sub or {}).get(
                    "tipo") if isinstance(
                        sub, dict) else None
                if tipo_sub and tipo_sub not in \
                        _ACAO_SO_RESPOSTA:
                    leitura = _executar_leitura(
                        sub, pasta=pasta)
                    if leitura:
                        return {"ok": True,
                                "texto": leitura}
                    return {"ok": False,
                            "texto":
                            "ação de tela/PC, "
                            "pela porta não "
                            "executo"}
                return {"ok": True,
                        "texto": resposta or ""}
            return _eq.executar(
                acao.get("objetivo", ""),
                _executar_eq,
                pasta_dados=pasta)["texto"]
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
    # v7.29.1: roteamento tambem pela porta —
    # offline/sensivel tiram a nuvem da ordem.
    try:
        ordem = _cb.aplicar_roteamento(
            ordem, decisao)
    except Exception:
        pass
    if decisao.get("sensivel") or \
            decisao.get("privado"):
        ordem = [i for i in ordem
                 if i[0] == "ollama"]
        if not ordem:
            return ("Isso é sensível, MUSE, e meu "
                    "cérebro local tá fora — não "
                    "mando pra nuvem.")
    prompt = (
        "Você é o DUKA (antes Ultron), assistente local da casa "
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
        if decisao.get("offline"):
            return ("Meu cérebro local tá fora, "
                    "MUSE, e tô em modo offline — "
                    "não subi pra nuvem escondido. "
                    "[local/offline]")
        return ("Meus cérebros tão fora agora, "
                "MUSE — não vou inventar "
                "resposta.")
    try:
        import observabilidade as _obs_cb
        _etapa_cb = _obs_cb.etapa(
            "cerebro",
            "/".join(i[0] for i in ordem))
    except Exception:
        import contextlib as _ctx_cb
        _etapa_cb = _ctx_cb.nullcontext()
    with _etapa_cb:
        # v7.28.0: paralelo tambem pela porta (antes
        # so o caminho do Senhor tentava; treino pela
        # porta nunca sincronizava). Simples/sensivel
        # o plano recusa e a escada decide.
        _par = None
        try:
            _par = _cb.chamar_cerebros_paralelos(
                prompt, ordem,
                _cb.chamadores_padrao(),
                decisao=decisao, pergunta=conteudo,
                prompts=prompts)
        except Exception:
            _par = None
        if _par and _par[0]:
            texto, usado, falhas, _plano = _par
            selo_par = (_plano or {}).get("selo") or ""
            return texto.strip() + (
                ("\n" + selo_par) if selo_par else "")
        texto, usado, falhas = \
            _cb.chamar_com_failover_detalhado(
                prompt, ordem,
                _cb.chamadores_padrao(),
                prompts=prompts,
                tarefa=decisao.get("tarefa"),
                pergunta=conteudo)
    if not texto or _cb.eh_erro_cerebro(texto):
        if decisao.get("offline"):
            return ("Meu cérebro local não "
                    "respondeu agora, MUSE, e tô "
                    "em modo offline — confesso e "
                    "não subi pra nuvem escondido. "
                    "[local/offline]")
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
              registrar_fn=None, relay_fn=None,
              saude_fn=None):
    # Observabilidade (v7.27.3): pedido da porta
    # cronometrado por etapas no diario oculto.
    try:
        import observabilidade as _obs_resp
    except Exception:
        _obs_resp = None
    if _obs_resp is None:
        _cod_r, _txt_r = _responder_impl(
            conteudo, pasta=pasta, versao=versao,
            tratador=tratador, cerebro_fn=cerebro_fn,
            registrar_fn=registrar_fn,
            relay_fn=relay_fn, saude_fn=saude_fn)
    else:
        with _obs_resp.Pedido(
                "porta_muse", conteudo,
                pasta=pasta):
            _cod_r, _txt_r = _responder_impl(
                conteudo, pasta=pasta,
                versao=versao,
                tratador=tratador,
                cerebro_fn=cerebro_fn,
                registrar_fn=registrar_fn,
                relay_fn=relay_fn,
                saude_fn=saude_fn)
    # Follow-up (maratona r6): guarda a ultima
    # troca pra proxima pergunta curta nao
    # perder o contexto.
    try:
        import conhecidos_rapidos as _cr_reg
        _cr_reg.registrar_troca(conteudo, _txt_r)
    except Exception:
        pass
    return _cod_r, _txt_r


def _responder_impl(conteudo, pasta=None, versao="",
                    tratador=None, cerebro_fn=None,
                    registrar_fn=None, relay_fn=None,
                    saude_fn=None):
    """Conteudo depois do 'MUSE:' -> (codigo,
    frase sem prefixo). Quem chama assina DUKA:.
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
        return 200, re.sub(r"(?i)^(DUKA|ULTRON)\s*:\s*", "", frase) \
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
    comando_relay = extrair_relay_senhor(texto_rota)
    if comando_relay:
        return 200, executar_relay_senhor(
            comando_relay, pasta=pasta,
            abrir_fn=relay_fn)
    # Correcao de identidade sem a marca do Senhor
    # nao executa pela porta (v7.23.1).
    try:
        import presenca_casa as _pc_sem_marca
        _corr_sem = _pc_sem_marca.\
            reconhecer_correcao_identidade(texto_rota)
    except Exception:
        _corr_sem = None
    if _corr_sem and _corr_sem.get("comodo"):
        return 200, ("Correção de identidade pela "
                     "porta só com a marca do "
                     "Senhor, MUSE — sem ela não "
                     "mexi em nada.")
    recusa = bloqueio_acao(texto_rota)
    if recusa:
        return 200, recusa
    # Follow-up com contexto (maratona r6):
    # conta sobre a ultima resposta resolve
    # local; referencial curto ("e quantos
    # habitantes tem la") vai ao cerebro com a
    # troca anterior, sem perder o "la".
    try:
        import conhecidos_rapidos as _cr_fu
        _fu = _cr_fu.followup(texto_rota)
    except Exception:
        _fu = None
    if _fu:
        if _fu[0] == "conta":
            return 200, _fu[1] + "."
        try:
            _resp_fu = (cerebro_fn
                        or _cerebro_padrao)(
                _fu[1], pasta=pasta)
        except Exception:
            _resp_fu = ""
        if _resp_fu:
            return 200, _limpar(_resp_fu)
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
    # Saude dos cerebros (teste completo 18/12):
    # na Conversa quem atende e o entalho, mas a
    # porta pula ele e caia no cerebro (16,7 s e
    # "nao responderam"). Aqui roda LOCAL sincrono:
    # diagnostico real + nota/passo por gargalo.
    try:
        import diagnostico_cerebros as _diag_porta
        _eh_saude = _diag_porta.reconhecer_diagnostico(
            texto_rota)
    except Exception:
        _eh_saude = False
    if _eh_saude:
        try:
            if saude_fn is not None:
                return 200, _limpar(saude_fn())
            import types as _types
            import cerebro as _cb_saude
            import cerebros_eficientes as _ef_saude
            _janela = _types.SimpleNamespace(
                modo_cerebro="auto",
                cerebro_ativo="ollama", chave_groq="",
                chave_gemini="", modelo_groq="",
                modelo_gemini="", modelo_ativo="")
            _diag = _cb_saude.diagnosticar_cerebros(
                _janela, testar=True) or {}
            return 200, _limpar(_ef_saude.texto_saude(
                _diag,
                stats=_ef_saude.stats_da_tarefa()))
        except Exception:
            return 200, ("Tropecei no diagnóstico "
                         "dos cérebros aqui dentro, "
                         "MUSE — não vou inventar "
                         "nota. Comando local segue "
                         "ok sem cérebro.")
    # Movimento (C11): leitura de presenca, nunca
    # acao da tela. Intercepta antes do roteador
    # pra nao depender de estado de outro tratador.
    try:
        import presenca_casa as _pc_porta
        _mov = _pc_porta.reconhecer_movimento_pessoa(
            texto_rota)
    except Exception:
        _mov = None
    if _mov:
        _olhos = None
        try:
            import modo_vivo as _mv_porta
            _olhos = _mv_porta.obter_modo_vivo(
            ).estado_olhos()
        except Exception:
            _olhos = None
        try:
            _txt_mov, _acao_mov = \
                _pc_porta.executar_comando(
                    _mov, olhos=_olhos)
            if _txt_mov:
                return 200, _limpar(_txt_mov)
        except Exception:
            pass
        return 200, ("Não consegui ler o movimento "
                     "agora, MUSE — não vou "
                     "inventar presença.")
    # Autorreflexao/mapa (v7.21.7): Muse pede,
    # ele reflete SINCRONO e devolve a conclusao;
    # resumo so-contagens tambem vai pra fila dela.
    try:
        import autorreflexao as _ar_porta
        _pedido_ar = _ar_porta.reconhecer(texto_rota)
    except Exception:
        _pedido_ar = None
    if _pedido_ar:
        _tipo_ar = _pedido_ar["tipo"]
        try:
            if _tipo_ar == "autorreflexao":
                return 200, _limpar(
                    _ar_porta.refletir_tudo(
                        pasta_dados=pasta)["texto"])
            if _tipo_ar == "autorreflexao_ultima":
                return 200, _limpar(
                    _ar_porta.texto_ultima(pasta))
            if _tipo_ar == "autorreflexao_licoes":
                return 200, _limpar(
                    _ar_porta.texto_licoes(pasta))
            if _tipo_ar == "mapa_pc":
                return 200, _limpar(_ar_porta.texto_mapa(
                    _ar_porta.explorar_pc()))
            return 200, ("Pedido negado, MUSE — "
                         "não mexi em nada.")
        except Exception:
            return 200, ("Tropecei na autorreflexão "
                         "aqui dentro, MUSE — não "
                         "vou inventar conclusão.")
    # Explorar casa / atualizacoes esperando
    # (maratona 22/12 r5): leitura pura, mas o
    # roteador devolvia acao e a porta recusava
    # como tela/PC. Roda sincrono aqui; atualizar
    # a casa (pipeline) NAO entra, segue recusado.
    _norm_casa = _norm(texto_rota)
    if _norm_casa in ("como ta a tv da sala",
                      "como esta a tv da sala",
                      "como ta a tv do quarto",
                      "como esta a tv do quarto",
                      "como ta a tv"):
        try:
            import casa_ha as _casa_tv
            return 200, _limpar(
                _casa_tv.texto_estado(pasta=pasta))
        except Exception:
            return 200, ("Tropecei lendo a TV na "
                         "casa agora, MUSE — "
                         "confesso sem inventar.")
    if _norm_casa in ("como ta a casa",
                      "como esta a casa",
                      "explora a casa",
                      "explorar a casa",
                      "explore a casa",
                      "ve as atualizacoes da casa",
                      "quais atualizacoes da casa",
                      "atualizacoes da casa"):
        try:
            import casa_recursos as _rec_porta
            if _norm_casa.startswith("como"):
                import casa_ha as _casa_st
                return 200, _limpar(
                    _casa_st.texto_estado(
                        pasta=pasta))
            if _norm_casa.startswith("explor"):
                _ok_c, _txt_c, _d_c = \
                    _rec_porta.explorar_casa(
                        pasta=pasta)
            else:
                _ok_c, _txt_c, _d_c = \
                    _rec_porta.\
                    texto_atualizacoes_casa(
                        pasta=pasta)
            return 200, _limpar(_txt_c)
        except Exception:
            return 200, ("Tropecei lendo a casa "
                         "agora, MUSE — confesso "
                         "sem fingir que li. Token "
                         "segue preso ate o "
                         "desbloqueio do Senhor.")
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
