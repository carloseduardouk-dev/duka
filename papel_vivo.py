# papel_vivo.py — Ultron v7.7.6 (base v7.6.8)
# v7.7.6 (Senhor: "Papel desativado padrao, nao
# retirar"): o papel continua inteiro (aba Ultron >
# Papel vivo, interruptor, botoes, nucleo, cores,
# varredura), mas nasce DESATIVADO por padrao:
# instalacao nova e atualizacao sem escolha
# explicita salva = desligado, sem HUD/botoes na
# area de trabalho e sem gastar CPU/rede. Escolha
# explicita (definir_ligado: interruptor ou "liga
# papel vivo") grava escolha_explicita=True e
# sobrevive a atualizacao. Arquivo antigo sem a
# marca: o "ligado" dele era o padrao de fabrica
# gravado sozinho (varredura), nao escolha — vale
# o padrao novo desligado, 1 clique religa.
# v7.6.8 (relato real do Senhor na v7.6.7: 'Papel
# azul sumiu, botoes ficaram'): as duas camadas sao
# um conjunto so — vigia de sincronia no controlador
# (papel_vivo_tela) reergue a visual se ela cair/
# sumir atras do wallpaper, com backoff; se nao
# conseguir, esconde os botoes junto e confessa
# (Diario 1x por episodio). Comando local novo:
# 'recarrega o papel' / 'papel sumiu' recria as duas
# camadas do zero, sem cerebro.
# v7.6.7 (pedido do Senhor, imagem estilo JARVIS OS):
# "da pra fazer um papel de parede assim mas sendo o
# ultron com botoes reais? ... as funcoes sejam normal
# da area de trabalho arrastar menus normais clique
# como botao direito ainda seja do sistema operacional,
# mas ele fique no fundo se mexendo".
# Escolha dele: "Papel vivo com botoes reais" +
# "Aba Ultron segunda pagina papel vivo" +
# "Interruptor papel vivo liga/desliga" +
# "Botoes papel ativam/desativam".
# Aqui mora a logica SEM Qt (estado persistido +
# comando local), testavel sozinha com fakes. As
# janelas (visual atras + botoes reais com mascara de
# input so neles) moram em papel_vivo_tela.py.
# - Padrao DESLIGADO (v7.7.6; antes ligado): ligar
#   e um clique (aba Ultron > Papel vivo) ou "liga
#   papel vivo", efeito imediato; desligar some sem
#   residuo. A escolha explicita persiste em
#   papel_vivo_estado.json (local, fora do zip,
#   preservado na atualizacao).
# - Cada botao do papel ativa/desativa sozinho;
#   desativado some e a area volta a ser click-
#   through pro desktop (clique direito do sistema).
# - Intensidade calma/normal persistida (animacao
#   barata; governador pode pausar — olhos primeiro).
# - Comando local ANCORADO antes do cerebro: conversa
#   comum ("o papel vivo ficou bonito") nao e roubada.
# Sem rede, sem segredo, sem dado pessoal aqui.
import json
import os
import re
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "papel_vivo_estado.json"

# Botoes reais do papel (id, rotulo). A acao de cada
# um mora no entalho (handler existente, sem duplicar
# logica perigosa; pra fora continua pedindo sim).
BOTOES = (
    ("painel", "Painel"),
    ("conversa", "Conversa"),
    ("casa", "Casa"),
    ("musica", "Música"),
    ("foto", "Foto"),
    ("atualizar", "Atualizar"),
    # Descobertos pela varredura do PC (v7.6.7):
    # nascem DESATIVADOS; ele ativa os que quiser na
    # aba Ultron > Papel vivo. Indisponivel (sem o
    # pre-requisito) nunca entra no papel/mascara.
    ("navegador", "Navegador"),
    ("arquivos", "Arquivos"),
    ("terminal", "Terminal"),
    ("youtube", "YouTube"),
    ("telegram", "Telegram"),
    ("resumo", "Resumo"),
    ("biblioteca", "Biblioteca"),
    ("youtube_tv", "YouTube TV"),
)
BOTOES_CENTRAIS = ("painel", "conversa", "casa",
                   "musica", "foto", "atualizar")
IDS_BOTOES = tuple(b[0] for b in BOTOES)
ROTULOS_BOTOES = dict(BOTOES)
INTENSIDADES = ("calma", "normal")

# Cores do papel (v7.6.7, pedido dele: "Cores papel
# escolher alem azul"). Tons legiveis sobre fundo
# escuro. Verde e a cor dele; rosa/roxo e o sinal da
# Yasmin quando reconhecida (sobrepoe a escolhida no
# papel enquanto ela esta, sem apagar a escolha).
CORES = {
    "azul": {"nome": "Azul", "principal": "#38bdf8",
             "claro": "#bae6fd", "suave": "#7dd3fc",
             "fundo": "#04101f"},
    "verde": {"nome": "Verde", "principal": "#4ade80",
              "claro": "#d9f99d", "suave": "#a3e635",
              "fundo": "#04140a"},
    "roxo": {"nome": "Roxo", "principal": "#a78bfa",
             "claro": "#ede9fe", "suave": "#c4b5fd",
             "fundo": "#120826"},
    "rosa": {"nome": "Rosa", "principal": "#f472b6",
             "claro": "#fce7f3", "suave": "#f9a8d4",
             "fundo": "#1c0714"},
    "vermelho": {"nome": "Vermelho",
                 "principal": "#f87171",
                 "claro": "#fee2e2", "suave": "#fca5a5",
                 "fundo": "#1a0505"},
    "laranja": {"nome": "Laranja",
                "principal": "#fb923c",
                "claro": "#ffedd5", "suave": "#fdba74",
                "fundo": "#1a0d02"},
    "ciano": {"nome": "Ciano", "principal": "#22d3ee",
              "claro": "#cffafe", "suave": "#67e8f9",
              "fundo": "#02141a"},
    "branco": {"nome": "Branco",
               "principal": "#e5e7eb",
               "claro": "#ffffff", "suave": "#d1d5db",
               "fundo": "#0a0a0c"},
}
ORDEM_CORES = ("azul", "verde", "roxo", "rosa",
               "vermelho", "laranja", "ciano",
               "branco")
_ALIASES_COR_PAPEL = {
    "azul": "azul", "asul": "azul",
    "verde": "verde", "verdi": "verde",
    "berde": "verde", "roxo": "roxo",
    "violeta": "roxo", "lilas": "roxo",
    "rosa": "rosa", "pink": "rosa",
    "vermelho": "vermelho", "bermelho": "vermelho",
    "laranja": "laranja", "ciano": "ciano",
    "branco": "branco", "branca": "branco",
}

_arquivo_estado = None  # teste injeta caminho temporario


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c))


def caminho_estado():
    return (_arquivo_estado
            or os.environ.get("ULTRON_PAPEL_VIVO_ESTADO")
            or os.path.join(PASTA_ULTRON, ARQUIVO_ESTADO))


def estado_padrao():
    # Desligado de fabrica (v7.7.6, pedido dele; nao
    # retirar): sem escolha explicita, sem HUD/
    # botoes/CPU. Botoes centrais ativos quando ligar;
    # animacao normal (leve, ~11 quadros/s).
    return {"ligado": False,
            "escolha_explicita": False,
            "intensidade": "normal",
            "cor": "azul", "nucleo_ativo": True,
            "botoes": {bid: bid in BOTOES_CENTRAIS
                       for bid in IDS_BOTOES},
            "varredura": None}


def sanitizar_estado(bruto):
    estado = estado_padrao()
    if isinstance(bruto, dict):
        # So escolha EXPLICITA salva manda no ligado.
        # Arquivo antigo sem a marca: o ligado dele
        # era padrao de fabrica gravado sozinho, nao
        # escolha — vale o padrao novo (desligado).
        if bruto.get("escolha_explicita") is True \
                and isinstance(bruto.get("ligado"), bool):
            estado["ligado"] = bruto["ligado"]
            estado["escolha_explicita"] = True
        if bruto.get("intensidade") in INTENSIDADES:
            estado["intensidade"] = bruto["intensidade"]
        if bruto.get("cor") in CORES:
            estado["cor"] = bruto["cor"]
        if isinstance(bruto.get("nucleo_ativo"), bool):
            estado["nucleo_ativo"] = \
                bruto["nucleo_ativo"]
        botoes = bruto.get("botoes")
        if isinstance(botoes, dict):
            for bid in IDS_BOTOES:
                if isinstance(botoes.get(bid), bool):
                    estado["botoes"][bid] = botoes[bid]
        varredura = bruto.get("varredura")
        if isinstance(varredura, dict) and isinstance(
                varredura.get("botoes"), dict):
            limpa = {"quando": str(
                        varredura.get("quando") or "")[:40],
                     "botoes": {}}
            for bid in IDS_BOTOES:
                item = varredura["botoes"].get(bid)
                if isinstance(item, dict):
                    limpa["botoes"][bid] = {
                        "disponivel": bool(
                            item.get("disponivel")),
                        "detalhe": str(
                            item.get("detalhe")
                            or "")[:120],
                        "programa": str(
                            item.get("programa")
                            or "")[:60]}
            estado["varredura"] = limpa
    return estado


def carregar_estado():
    try:
        import persistencia as _persist
        dados = _persist.ler_json(caminho_estado(), None)
        if dados is None:
            return estado_padrao()
        return sanitizar_estado(dados)
    except Exception:
        return estado_padrao()


def salvar_estado(estado):
    estado = sanitizar_estado(estado)
    try:
        import persistencia as _persist
        return _persist.gravar_json(
            caminho_estado(), estado, indent=2)
    except Exception:
        return False


def ligado():
    return bool(carregar_estado()["ligado"])


def definir_ligado(valor):
    # Escolha explicita dele (interruptor/comando):
    # grava a marca pra sobreviver a atualizacao.
    estado = carregar_estado()
    estado["ligado"] = bool(valor)
    estado["escolha_explicita"] = True
    salvar_estado(estado)
    return estado


def definir_botao(botao_id, ativo):
    estado = carregar_estado()
    if botao_id in IDS_BOTOES:
        estado["botoes"][botao_id] = bool(ativo)
        salvar_estado(estado)
    return estado


def definir_nucleo(ativo):
    estado = carregar_estado()
    estado["nucleo_ativo"] = bool(ativo)
    salvar_estado(estado)
    return estado


def definir_cor(cor):
    estado = carregar_estado()
    if cor in CORES:
        estado["cor"] = cor
        salvar_estado(estado)
    return estado


def definir_intensidade(intensidade):
    estado = carregar_estado()
    if intensidade in INTENSIDADES:
        estado["intensidade"] = intensidade
        salvar_estado(estado)
    return estado


def botoes_ativos(estado=None):
    """Ativados por ele E disponiveis na varredura
    (sem varredura ainda, vale a ativacao; botao
    indisponivel nunca entra no papel/mascara)."""
    estado = estado or carregar_estado()
    varredura = (estado.get("varredura") or {}).get(
        "botoes") or {}
    ativos = []
    for bid in IDS_BOTOES:
        if not estado["botoes"].get(bid):
            continue
        item = varredura.get(bid)
        if isinstance(item, dict) and not item.get(
                "disponivel"):
            continue
        ativos.append(bid)
    return ativos


def guardar_varredura(resultado):
    estado = carregar_estado()
    estado["varredura"] = resultado
    salvar_estado(estado)
    return carregar_estado()


def texto_estado(estado=None):
    estado = estado or carregar_estado()
    if not estado["ligado"]:
        return ("Papel vivo desligado, Senhor. "
                "Liga na aba Ultron quando quiser.")
    ativos = botoes_ativos(estado)
    nomes = ", ".join(ROTULOS_BOTOES[b] for b in ativos)
    return ("Papel vivo ligado, Senhor. Botões: %s."
            % (nomes or "nenhum"))


# ---------------- comando local (antes do cerebro) ----
_ALIASES_BOTAO = {
    "painel": "painel", "conversa": "conversa",
    "chat": "conversa", "casa": "casa",
    "musica": "musica", "foto": "foto",
    "olhos": "foto", "atualizar": "atualizar",
    "atualizacao": "atualizar",
    "navegador": "navegador", "arquivos": "arquivos",
    "terminal": "terminal", "youtube pc": "youtube",
    "youtube do pc": "youtube",
    "telegram": "telegram", "resumo": "resumo",
    "biblioteca": "biblioteca",
    "youtube tv": "youtube_tv",
}
_PAPEL = (r"(?:papel(?: de parede)? (?:vivo|vivu|vico)|"
          r"paple vivo|fundo vivo|wallpaper vivo)")
_LIGA = (r"(?:liga|ligar|ligue|ligua|ativa|ativar|"
         r"ative|coloca|colocar|mostra|mostrar|poe|"
         r"acende|acender)")
_DESLIGA = (r"(?:desliga|desligar|desligue|desligua|"
            r"desativa|desativar|desative|tira|tirar|"
            r"esconde|esconder|apaga|apagar|some|sumir)")


def reconhecer(texto):
    """Pedido de papel vivo ou None (conversa comum
    nao casa: tudo ancorado, frase inteira).
    Devolve {"tipo": "papel_vivo", "acao": ...}."""
    bruto = str(texto or "").strip()
    if not bruto:
        return None
    t = _sem_acento(bruto.lower())
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi )?(?:ultron )+", "", t)
    t = re.sub(r" (?:por favor|ai|pra mim)$", "", t)
    if not t:
        return None

    # "ativa botao" sem nome / "botao youtube" (PC ou
    # TV?) / nome desconhecido: pergunta/confessa,
    # NUNCA ativa o errado nem muda estado.
    if re.fullmatch(r"(?:%s|%s) (?:o )?botao"
                    r"(?: do %s| do papel)?"
                    % (_LIGA, _DESLIGA, _PAPEL), t):
        return {"tipo": "papel_vivo",
                "acao": "botao_ambiguo"}
    if re.fullmatch(r"(?:%s|%s) (?:o )?botao youtube"
                    r"(?: do %s| do papel)?"
                    % (_LIGA, _DESLIGA, _PAPEL), t):
        return {"tipo": "papel_vivo",
                "acao": "botao_ambiguo_youtube"}
    m = re.fullmatch(
        r"(?:%s|%s) (?:o )?botao ([a-z0-9 ]+?)"
        r"(?: do %s| do papel)" % (_LIGA, _DESLIGA,
                                   _PAPEL), t)
    if m and m.group(1).strip() not in _ALIASES_BOTAO:
        return {"tipo": "papel_vivo",
                "acao": "botao_desconhecido",
                "nome": m.group(1).strip()[:40]}
    # Botao especifico: "desativa o botao casa do
    # papel vivo" / "liga botao foto".
    m = re.fullmatch(
        r"(%s|%s) (?:o )?botao "
        r"(youtube tv|painel|conversa|chat|casa|"
        r"musica|foto|olhos|atualizar|atualizacao|"
        r"navegador|arquivos|terminal|youtube pc|"
        r"youtube do pc|telegram|resumo|biblioteca)"
        r"(?: do %s| do papel)?" % (_LIGA, _DESLIGA,
                                    _PAPEL), t)
    if m:
        return {"tipo": "papel_vivo", "acao": "botao",
                "botao": _ALIASES_BOTAO[m.group(2)],
                "ativo": bool(re.fullmatch(_LIGA,
                                           m.group(1)))}
    # Todos os botoes: "desativa os botoes do papel".
    m = re.fullmatch(
        r"(%s|%s) (?:os )?botoes"
        r"(?: do %s| do papel)?" % (_LIGA, _DESLIGA,
                                    _PAPEL), t)
    if m:
        return {"tipo": "papel_vivo", "acao": "botoes",
                "ativo": bool(re.fullmatch(_LIGA,
                                           m.group(1)))}
    # Intensidade: "papel vivo calmo" / "animacao
    # calma do papel vivo".
    m = re.fullmatch(
        r"(?:%s (calmo|calma|normal)|"
        r"animacao (calma|normal) do %s)"
        % (_PAPEL, _PAPEL), t)
    if m:
        valor = m.group(1) or m.group(2)
        return {"tipo": "papel_vivo",
                "acao": "intensidade",
                "intensidade": ("calma"
                                if valor.startswith("calm")
                                else "normal")}
    # Liga/desliga o papel.
    m = re.fullmatch(
        r"(%s|%s) (?:o )?%s" % (_LIGA, _DESLIGA, _PAPEL),
        t)
    if m:
        return {"tipo": "papel_vivo", "acao": "ligar",
                "ligado": bool(re.fullmatch(_LIGA,
                                            m.group(1)))}
    # Nucleo clicavel: "ativa/desativa nucleo".
    m = re.fullmatch(
        r"(%s|%s) (?:o )?(?:botao )?nucleo"
        r"(?: do %s| do papel)?" % (_LIGA, _DESLIGA,
                                    _PAPEL), t)
    if m:
        return {"tipo": "papel_vivo", "acao": "nucleo",
                "ativo": bool(re.fullmatch(
                    _LIGA, m.group(1)))}
    # Recarregar (v7.6.8, 'papel azul sumiu, botoes
    # ficaram'): recria as duas camadas do zero.
    if re.fullmatch(
            r"(?:recarrega|recarregar|recarregue|"
            r"reergue|volta|traz de volta) (?:o )?"
            r"(?:%s|papel azul|papel)|"
            r"(?:o )?papel(?: azul| vivo)? sumiu|"
            r"sumiu o papel(?: azul| vivo)?|"
            r"papel caiu" % _PAPEL, t):
        return {"tipo": "papel_vivo",
                "acao": "recarregar"}
    # Cor: "papel verde" / "cor do papel roxo" /
    # "muda o papel pra vermelho". Desconhecida
    # confessa sem inventar nem mudar nada.
    m = re.fullmatch(
        r"(?:cor do papel(?: vivo)?|%s|papel) "
        r"([a-z]+)" % _PAPEL, t)
    if not m:
        m = re.fullmatch(
            r"(?:muda|troca|deixa|poe) (?:o )?"
            r"(?:%s|papel) (?:pra|para|de) ([a-z]+)"
            % _PAPEL, t)
    if m:
        nome_cor = m.group(1)
        if nome_cor in _ALIASES_COR_PAPEL:
            return {"tipo": "papel_vivo",
                    "acao": "cor",
                    "cor": _ALIASES_COR_PAPEL[nome_cor]}
        if nome_cor not in ("vivo", "vivu", "vico",
                            "de", "parede"):
            return {"tipo": "papel_vivo",
                    "acao": "cor_desconhecida",
                    "nome": nome_cor[:30]}
    # Varredura: "varre o pc" / "descobre botoes".
    if re.fullmatch(
            r"(?:varre|varrer|escaneia|escaneie) "
            r"(?:o )?(?:pc|computador)"
            r"(?: atras de botoes| pra descobrir botoes)?|"
            r"descobre (?:os )?botoes"
            r"(?: do papel vivo| possiveis)?|"
            r"quais botoes (?:da|posso por|tem)"
            r"(?: no papel vivo)?|"
            r"varredura (?:de botoes|do pc)", t):
        return {"tipo": "papel_vivo", "acao": "varrer"}
    # So "papel vivo": liga (ele pediu a funcao pelo
    # nome) — se ja ligado, mostra o estado.
    if re.fullmatch(_PAPEL, t):
        return {"tipo": "papel_vivo", "acao": "ligar",
                "ligado": True, "pelo_nome": True}
    # Estado: "papel vivo ta ligado" / "estado do
    # papel vivo" / "botoes do papel vivo".
    if re.fullmatch(
            r"(?:%s (?:ta|esta) (?:ligado|desligado)|"
            r"estado do %s|botoes do %s|"
            r"como (?:ta|esta) o %s)"
            % (_PAPEL, _PAPEL, _PAPEL, _PAPEL), t):
        return {"tipo": "papel_vivo", "acao": "estado"}
    return None


def executar(pedido):
    """Aplica no estado persistido e devolve
    (texto_curto, acao_pro_entalho). Quem mostra/
    esconde as janelas e o entalho (acao papel_vivo);
    aqui so o estado e a frase honesta."""
    if not pedido:
        return "", None
    acao = pedido.get("acao")
    if acao == "nucleo":
        estado = definir_nucleo(pedido.get("ativo"))
        return ("Núcleo do papel %s, Senhor."
                % ("ativado: clicar nele me abre"
                   if estado["nucleo_ativo"] else
                   "desativado: clique passa pro "
                   "desktop")), {
            "tipo": "papel_vivo", "acao": "nucleo",
            "ativo": estado["nucleo_ativo"]}
    if acao == "cor":
        estado = definir_cor(pedido.get("cor"))
        return ("Papel %s, Senhor."
                % CORES[estado["cor"]]["nome"].lower()), {
            "tipo": "papel_vivo", "acao": "cor",
            "cor": estado["cor"]}
    if acao == "cor_desconhecida":
        return ("Não conheço a cor '%s' pro papel, "
                "Senhor — não mexi. Tem: %s."
                % (pedido.get("nome"),
                   ", ".join(CORES[c]["nome"]
                             for c in ORDEM_CORES))), {
            "tipo": "papel_vivo", "acao": "estado"}
    if acao == "botao_ambiguo":
        return ("Qual botão, Senhor? Diz tipo "
                "'ativa botão Casa'."), {
            "tipo": "papel_vivo", "acao": "estado"}
    if acao == "botao_ambiguo_youtube":
        return ("YouTube do PC ou da TV, Senhor? "
                "Diz 'botão YouTube do PC' ou "
                "'botão YouTube TV'."), {
            "tipo": "papel_vivo", "acao": "estado"}
    if acao == "botao_desconhecido":
        return ("Não conheço botão '%s', Senhor — "
                "não mexi em nada. Os nomes estão na "
                "aba Ultron > Papel vivo."
                % pedido.get("nome")), {
            "tipo": "papel_vivo", "acao": "estado"}
    if acao == "recarregar":
        # Papel sumiu = ele quer o papel de volta:
        # religa (se estava desligado) e o entalho
        # recria visual+botoes do zero, juntos.
        estado = definir_ligado(True)
        return ("Recarregando o papel, Senhor — "
                "fundo e botões juntos, do zero."), {
            "tipo": "papel_vivo", "acao": "recarregar",
            "ligado": estado["ligado"]}
    if acao == "varrer":
        # Quem varre e o entalho (thread leve/curto);
        # frase inicial honesta, resultado depois.
        return ("Varrendo o PC, Senhor — só leitura, "
                "procurando botões possíveis."), {
            "tipo": "papel_vivo", "acao": "varrer"}
    if acao == "estado":
        return texto_estado(), {"tipo": "papel_vivo",
                                "acao": "estado"}
    if acao == "ligar":
        antes = ligado()
        estado = definir_ligado(pedido.get("ligado"))
        if estado["ligado"]:
            texto = ("Papel vivo ligado, Senhor. "
                     "Fico no fundo, me mexendo; "
                     "clique direito e ícones são "
                     "do sistema.")
            if antes and pedido.get("pelo_nome"):
                texto = texto_estado(estado)
        else:
            texto = ("Papel vivo desligado, Senhor. "
                     "Liga na aba Ultron quando quiser.")
        return texto, {"tipo": "papel_vivo",
                       "acao": "ligar",
                       "ligado": estado["ligado"],
                       "mudou": antes != estado["ligado"]}
    if acao == "botao":
        bid = pedido.get("botao")
        estado = definir_botao(bid, pedido.get("ativo"))
        rotulo = ROTULOS_BOTOES.get(bid, bid)
        if estado["botoes"].get(bid):
            texto = ("Botão %s do papel ativado, "
                     "Senhor." % rotulo)
        else:
            texto = ("Botão %s do papel desativado, "
                     "Senhor. O clique ali passa "
                     "pro desktop." % rotulo)
        return texto, {"tipo": "papel_vivo",
                       "acao": "botao", "botao": bid,
                       "ativo": bool(
                           estado["botoes"].get(bid))}
    if acao == "botoes":
        estado = carregar_estado()
        for bid in IDS_BOTOES:
            estado["botoes"][bid] = bool(
                pedido.get("ativo"))
        salvar_estado(estado)
        texto = ("Botões do papel ativados, Senhor."
                 if pedido.get("ativo") else
                 "Botões do papel desativados, "
                 "Senhor. Só o fundo vivo fica.")
        return texto, {"tipo": "papel_vivo",
                       "acao": "botoes",
                       "ativo": bool(pedido.get("ativo"))}
    if acao == "intensidade":
        estado = definir_intensidade(
            pedido.get("intensidade"))
        texto = ("Papel vivo em ritmo %s, Senhor."
                 % estado["intensidade"])
        return texto, {"tipo": "papel_vivo",
                       "acao": "intensidade",
                       "intensidade":
                           estado["intensidade"]}
    return "", None
