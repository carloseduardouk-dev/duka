# tema_cor.py — Ultron v7.18.2 (base v7.18.1)
# v7.18.2 (Senhor: "Faz as cores mudar na aba
# aparencia"): preset Laranja (fogo do video) +
# cor PERSONALIZADA (hex escolhido na aba
# Aparencia, tons derivados do matiz) — previa ao
# vivo, aplica na hora e persiste
# (cor_tema="personalizada" + cor_personalizada).
# v7.6.3 (madrugada: Carlos dormindo sozinho virou
# "Yasmin" 05:20 e 05:34, rosa + saudacao 2x): limiar
# dela 45 com penalidade de luz baixa (escuro<12 e
# qualidade ruim nunca entram), entrada so com 4
# leituras distintas espacadas e consistentes, saida
# so apos 60 s continuos sem ela (flicker dormindo
# nao fecha episodio) e saudacao UMA vez por episodio
# com piso de 30 min entre saudacoes — so sauda de
# novo apos saida confirmada e retorno.
# v7.3.7 (prints do Carlos): ele foi reconhecido como
# Yasmin e ficou rosa/roxo; a correcao "nao sou yasmin
# sou o Duda" caiu no cerebro morto. Agora: Yasmin so
# com certeza alta (distancia LBPH <= limiar estrito,
# leituras DISTINTAS seguidas -- reler a mesma leitura
# no timer nao conta), correcao vira comando local que
# volta pra cor dele na hora, pede desculpa curto e
# aprende (cooldown do rosa + limiar mais estrito,
# guardado na memoria, sem apagar o cadastro dela).
# Cor do robozinho/tema, personalizavel (pedido do Carlos:
# "adorei o verde mas coloque pra personalizar ele tbm e
# gostaria que ele reconhecesse minha filha e ficasse rosa
# ela gosta de rosa e roxo").
#
# - Verde e o padrao (o robozinho escolhido). Rosa, Roxo,
#   Azul, Vermelho e Dourado nos botoes de
#   Configuracoes > Personalizar e no chat local
#   ("fica rosa", "muda pra roxo", "volta pro verde"),
#   ANTES de qualquer cerebro.
# - A cor muda de verdade: carinha Robozinho (olhos/boca/
#   anteninhas/borda), borda Aurora, destaque do menu e
#   balao de resposta. Aplica na hora, sem reiniciar, e a
#   escolha do Carlos persiste em memoria_ultron.json
#   (cor_tema + aparencia), que o atualizador nunca toca.
# - Yasmin reconhecida pelo rosto (identidade que os
#   olhos/Protecao ja escrevem) -> rosa/roxo e tratamento
#   pelo nome; Carlos reconhecido ou ninguem -> volta pra
#   cor escolhida por ele. Sem reconhecimento confirmado
#   NAO inventa presenca. Histerese + permanencia minima
#   pra nao piscar a cada frame. Interruptor padrao ligado.
#   Nenhuma foto nova e salva por causa disso; Modo Vigia
#   continua manual.
# - Icone do sistema: o robozinho verde (icone-ultron.png)
#   e recolorido por rotacao de matiz (QImage, sem PIL) e
#   gravado como icone-ultron-<cor>.png na pasta do
#   Ultron; os .desktop dele (area de trabalho, menu e
#   autostart) passam a apontar pra variante. O Mint pode
#   demorar pra redesenhar o icone da area de trabalho
#   (cache) — a janela/pilula mudam na hora.
import os
import re
import time
import unicodedata

PASTA = os.path.dirname(os.path.abspath(__file__))
ICONE_BASE = "icone-ultron.png"

# nome -> tons do tema. "principal" e a cor viva (olhos do
# robozinho, destaque), "claro"/"escuro" sao os tons da
# borda Aurora e dos fundos de destaque, "visor"/"corpo"
# sao o fundo escuro e a borda da cabeca do robozinho.
CORES_TEMA = {
    "verde": {
        "nome": "Verde", "principal": "#4ade80",
        "claro": "#a3e635", "medio": "#22c55e",
        "suave": "#86efac", "fundo": "#263318",
        "borda": "#365314", "visor": "#0a1f12",
        "corpo": "#22c55e", "matiz": 120,
    },
    "rosa": {
        "nome": "Rosa", "principal": "#f472b6",
        "claro": "#f9a8d4", "medio": "#ec4899",
        "suave": "#fbcfe8", "fundo": "#3b1226",
        "borda": "#831843", "visor": "#240a18",
        "corpo": "#ec4899", "matiz": 330,
    },
    "roxo": {
        "nome": "Roxo", "principal": "#a78bfa",
        "claro": "#c4b5fd", "medio": "#8b5cf6",
        "suave": "#ddd6fe", "fundo": "#2a1a4a",
        "borda": "#4c1d95", "visor": "#180d30",
        "corpo": "#8b5cf6", "matiz": 262,
    },
    "azul": {
        "nome": "Azul", "principal": "#38bdf8",
        "claro": "#7dd3fc", "medio": "#0ea5e9",
        "suave": "#bae6fd", "fundo": "#0c2a3d",
        "borda": "#075985", "visor": "#071c2b",
        "corpo": "#0ea5e9", "matiz": 199,
    },
    "vermelho": {
        "nome": "Vermelho", "principal": "#f87171",
        "claro": "#fca5a5", "medio": "#ef4444",
        "suave": "#fecaca", "fundo": "#3d1212",
        "borda": "#7f1d1d", "visor": "#2b0a0a",
        "corpo": "#ef4444", "matiz": 0,
    },
    "dourado": {
        "nome": "Dourado", "principal": "#fbbf24",
        "claro": "#fcd34d", "medio": "#f59e0b",
        "suave": "#fde68a", "fundo": "#3a2a08",
        "borda": "#92400e", "visor": "#261b05",
        "corpo": "#f59e0b", "matiz": 43,
    },
    # Laranja fogo do video do Ultron (silhueta de
    # linhas laranja pulsando, "ouvindo").
    "laranja": {
        "nome": "Laranja", "principal": "#fb923c",
        "claro": "#fdba74", "medio": "#f97316",
        "suave": "#fed7aa", "fundo": "#3a1e08",
        "borda": "#9a3412", "visor": "#2a1405",
        "corpo": "#f97316", "matiz": 25,
    },
    # Placeholder seguro: os tons de verdade da cor
    # personalizada saem de tons_personalizados(hex);
    # esta entrada so evita KeyError em quem le
    # CORES_TEMA direto (Personalizar).
    "personalizada": {
        "nome": "Personalizada", "principal": "#fb923c",
        "claro": "#fdba74", "medio": "#f97316",
        "suave": "#fed7aa", "fundo": "#3a1e08",
        "borda": "#9a3412", "visor": "#2a1405",
        "corpo": "#f97316", "matiz": 25,
    },
}
ORDEM_CORES = ("verde", "laranja", "rosa", "roxo",
               "azul", "vermelho", "dourado")
COR_PADRAO = "verde"
# Yasmin: rosa com detalhes roxos (ela gosta dos dois).
COR_YASMIN = "rosa"
COR_YASMIN_DETALHE = "roxo"
NOME_YASMIN = "Yasmin"

_ALIASES_COR = {
    "verde": "verde", "verdinho": "verde",
    "rosa": "rosa", "rosinha": "rosa", "pink": "rosa",
    "roxo": "roxo", "roxinho": "roxo", "violeta": "roxo",
    "lilas": "roxo", "lilas ": "roxo",
    "azul": "azul", "azulzinho": "azul",
    "vermelho": "vermelho", "vermelhinho": "vermelho",
    "dourado": "dourado", "dourada": "dourado",
    "amarelo": "dourado", "ouro": "dourado",
    "laranja": "laranja", "laranjinha": "laranja",
    "fogo": "laranja",
    # typos razoaveis
    "verdi": "verde", "verdee": "verde", "berde": "verde",
    "roza": "rosa", "rossa": "rosa", "roa": "rosa",
    "rocho": "roxo", "rozo": "roxo", "roxo ": "roxo",
    "asul": "azul", "azull": "azul",
    "vermelio": "vermelho", "bermelho": "vermelho",
    "dorado": "dourado", "dourrado": "dourado",
}


def _sem_acento(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in texto
                   if not unicodedata.combining(c))


def normalizar_cor(cor):
    """'Rosa'/'roza'/'pink' -> 'rosa'; desconhecida -> ''."""
    chave = _sem_acento(cor).strip().lower()
    if chave in CORES_TEMA:
        return chave
    return _ALIASES_COR.get(chave, "")


def normalizar_hex(valor):
    """'#FB923C'/'fb923c'/'#f93' -> '#fb923c'; invalido
    -> ''. So hex de verdade, nada de nome solto."""
    texto = str(valor or "").strip().lower()
    m = re.fullmatch(r"#?([0-9a-f]{6})", texto)
    if m:
        return "#" + m.group(1)
    m = re.fullmatch(r"#?([0-9a-f]{3})", texto)
    if m:
        return "#" + "".join(c * 2 for c in m.group(1))
    return ""


def _hex_hsl(matiz, saturacao, luz):
    import colorsys
    r, g, b = colorsys.hls_to_rgb(
        matiz % 1.0, max(0.0, min(1.0, luz)),
        max(0.0, min(1.0, saturacao)))
    return "#%02x%02x%02x" % (
        round(r * 255), round(g * 255), round(b * 255))


def tons_personalizados(hex_cor):
    """Tons completos derivados de um hex escolhido:
    principal e o hex, o resto acompanha o matiz
    (claro/suave pra cima, fundo/borda/visor escuros
    tingidos). Hex invalido -> tons do padrao."""
    limpo = normalizar_hex(hex_cor)
    if not limpo:
        return dict(CORES_TEMA[COR_PADRAO])
    import colorsys
    r = int(limpo[1:3], 16) / 255.0
    g = int(limpo[3:5], 16) / 255.0
    b = int(limpo[5:7], 16) / 255.0
    matiz, luz, sat = colorsys.rgb_to_hls(r, g, b)
    sat_viva = max(sat, 0.55)
    return {
        "nome": "Personalizada",
        "principal": limpo,
        "claro": _hex_hsl(matiz, sat_viva,
                          min(0.82, luz + 0.18)),
        "medio": _hex_hsl(matiz, sat_viva,
                          max(0.32, luz - 0.08)),
        "suave": _hex_hsl(matiz, min(sat_viva, 0.85),
                          min(0.88, luz + 0.30)),
        "fundo": _hex_hsl(matiz, 0.55, 0.11),
        "borda": _hex_hsl(matiz, 0.65, 0.26),
        "visor": _hex_hsl(matiz, 0.60, 0.06),
        "corpo": _hex_hsl(matiz, sat_viva,
                          max(0.32, luz - 0.08)),
        "matiz": int(round(matiz * 360)) % 360,
    }


def tons(cor, hex_personalizado=None):
    chave = normalizar_cor(cor) or COR_PADRAO
    if chave == "personalizada":
        return tons_personalizados(hex_personalizado)
    return CORES_TEMA[chave]


def aplicar_em_aparencia(aparencia, cor, robozinho=False,
                         hex_personalizado=None):
    """Devolve copia da aparencia com a cor do tema de
    verdade (olhos/visor/corpo + cor_tema). v7.18.2:
    robozinho=False e o padrao — mudar cor NAO troca a
    carinha (Fogo continua); True so se pedido explicito."""
    nova = dict(aparencia or {})
    chave = normalizar_cor(cor) or COR_PADRAO
    if chave == "personalizada" and not \
            normalizar_hex(hex_personalizado):
        # Personalizada sem hex valido nao inventa cor:
        # volta pro padrao confessando no cor_tema.
        chave = COR_PADRAO
    t = tons(chave, hex_personalizado)
    nova["cor_tema"] = chave
    if chave == "personalizada":
        nova["cor_personalizada"] = \
            normalizar_hex(hex_personalizado)
    else:
        nova.pop("cor_personalizada", None)
    nova["cor_robo"] = chave
    nova["cor_fogo"] = chave
    if chave == "personalizada":
        nova["cor_robo_hex"] = normalizar_hex(hex_personalizado)
        nova["cor_fogo_hex"] = normalizar_hex(hex_personalizado)
    else:
        nova.pop("cor_robo_hex", None)
        nova.pop("cor_fogo_hex", None)
    nova["cor_olhos"] = t["principal"]
    nova["cor_visor"] = t["visor"]
    nova["cor_corpo"] = t["corpo"]
    if robozinho:
        nova["estilo"] = "Robozinho"
    return nova


# ------------------------------------------------- escolha salva ----

def _memoria():
    try:
        from memoria import carregar_memoria, salvar_memoria
        return carregar_memoria, salvar_memoria
    except Exception:
        return None, None


def cor_escolhida(dados=None):
    """Cor escolhida pelo Carlos (padrao verde)."""
    if dados is None:
        carregar, _salvar = _memoria()
        try:
            dados = carregar() if carregar else {}
        except Exception:
            dados = {}
    dados = dados or {}
    cor = normalizar_cor(dados.get("cor_tema"))
    if cor == "personalizada" and not \
            hex_escolhido(dados):
        cor = ""
    if cor:
        return cor
    aparencia = dados.get("aparencia") or {}
    if isinstance(aparencia, dict):
        cor = normalizar_cor(aparencia.get("cor_tema"))
        if cor == "personalizada" and not \
                hex_escolhido(dados):
            cor = ""
        if cor:
            return cor
    return COR_PADRAO


def hex_escolhido(dados=None):
    """Hex da cor personalizada salva ('' se nao tem).
    Le de cor_personalizada ou aparencia."""
    if dados is None:
        carregar, _salvar = _memoria()
        try:
            dados = carregar() if carregar else {}
        except Exception:
            dados = {}
    dados = dados or {}
    limpo = normalizar_hex(dados.get("cor_personalizada"))
    if limpo:
        return limpo
    aparencia = dados.get("aparencia") or {}
    if isinstance(aparencia, dict):
        return normalizar_hex(
            aparencia.get("cor_personalizada"))
    return ""


# v7.18.4: cores independentes — robozinho da
# lateral e avatar de fogo do Inicio, cada um com
# preset/hex proprio na aba Aparencia.
ALVOS_COR = ("robo", "fogo")


def _chaves_alvo(alvo):
    alvo = str(alvo or "").strip().lower()
    if alvo not in ALVOS_COR:
        return None
    return ("cor_" + alvo, "cor_" + alvo + "_hex")


def cor_alvo(dados=None, alvo="robo"):
    chaves = _chaves_alvo(alvo)
    if not chaves:
        return ("verde", "")
    if dados is None:
        carregar, _s = _memoria()
        try:
            dados = carregar() if carregar else {}
        except Exception:
            dados = {}
    dados = dados or {}
    aparencia = dados.get("aparencia") or {}
    if not isinstance(aparencia, dict):
        aparencia = {}
    for fonte in (dados, aparencia):
        cor = normalizar_cor(fonte.get(chaves[0]))
        hex_cor = normalizar_hex(fonte.get(chaves[1]))
        if cor == "personalizada" and not hex_cor:
            cor = ""
        if cor:
            return (cor, hex_cor if cor == "personalizada" else "")
    if alvo == "robo":
        # Lateral volta verde (foto 05:13): so muda
        # com cor_robo salva na Aparencia.
        return ("verde", "")
    legado = cor_escolhida(dados)
    if alvo == "fogo" and legado == "verde":
        return ("laranja", "")
    return (legado, hex_escolhido(dados)
            if legado == "personalizada" else "")


def aplicar_alvo_em_aparencia(aparencia, alvo, cor,
                              hex_personalizado=None):
    nova = dict(aparencia or {})
    chaves = _chaves_alvo(alvo)
    if not chaves:
        return nova
    chave = normalizar_cor(cor) or COR_PADRAO
    hex_cor = normalizar_hex(hex_personalizado)
    if chave == "personalizada" and not hex_cor:
        chave = COR_PADRAO
    nova[chaves[0]] = chave
    if chave == "personalizada":
        nova[chaves[1]] = hex_cor
    else:
        nova.pop(chaves[1], None)
    if alvo == "robo":
        t = tons(chave, hex_cor)
        nova["cor_tema"] = chave
        if chave == "personalizada":
            nova["cor_personalizada"] = hex_cor
        else:
            nova.pop("cor_personalizada", None)
        nova["cor_olhos"] = t["principal"]
        nova["cor_visor"] = t["visor"]
        nova["cor_corpo"] = t["corpo"]
    return nova


def salvar_escolha_alvo(alvo, cor, dados=None,
                        hex_personalizado=None):
    chaves = _chaves_alvo(alvo)
    chave = normalizar_cor(cor)
    if not chaves or not chave:
        return ""
    if chave == "personalizada" and not normalizar_hex(hex_personalizado):
        return ""
    carregar, salvar = _memoria()
    if carregar is None:
        return ""
    try:
        atuais = dados if isinstance(dados, dict) else carregar()
        atuais = dict(atuais or {})
        atuais[chaves[0]] = chave
        if chave == "personalizada":
            atuais[chaves[1]] = normalizar_hex(hex_personalizado)
        else:
            atuais.pop(chaves[1], None)
        atuais["aparencia"] = aplicar_alvo_em_aparencia(
            atuais.get("aparencia") or {}, alvo, chave,
            hex_personalizado=hex_personalizado)
        if alvo == "robo":
            atuais["cor_tema"] = chave
            if chave == "personalizada":
                atuais["cor_personalizada"] = normalizar_hex(hex_personalizado)
            else:
                atuais.pop("cor_personalizada", None)
        salvar(atuais)
        relido = carregar()
    except Exception:
        return ""
    if cor_alvo(relido, alvo)[0] != chave:
        return ""
    return chave


def yasmin_rosa_ligado(dados=None):
    """Interruptor do rosa/roxo da Yasmin: padrao LIGADO
    (pedido dele); so desliga se ele desligou."""
    if dados is None:
        carregar, _salvar = _memoria()
        try:
            dados = carregar() if carregar else {}
        except Exception:
            dados = {}
    dados = dados or {}
    if "yasmin_rosa_ligado" in dados:
        return bool(dados.get("yasmin_rosa_ligado"))
    return True


def salvar_escolha(cor, dados=None,
                   hex_personalizado=None):
    """Persiste a cor escolhida pelo Carlos e confere
    relendo. Devolve a cor gravada ou '' se nao gravou."""
    chave = normalizar_cor(cor)
    if not chave:
        return ""
    if chave == "personalizada" and not \
            normalizar_hex(hex_personalizado):
        return ""
    carregar, salvar = _memoria()
    if carregar is None:
        return ""
    try:
        atuais = dados if isinstance(dados, dict) \
            else carregar()
        atuais = dict(atuais or {})
        atuais["cor_tema"] = chave
        if chave == "personalizada":
            atuais["cor_personalizada"] = \
                normalizar_hex(hex_personalizado)
        else:
            atuais.pop("cor_personalizada", None)
        atuais["aparencia"] = aplicar_em_aparencia(
            atuais.get("aparencia") or {}, chave,
            hex_personalizado=hex_personalizado)
        salvar(atuais)
        relido = carregar()
    except Exception:
        return ""
    if cor_escolhida(relido) != chave:
        return ""
    if chave == "personalizada" and hex_escolhido(
            relido) != normalizar_hex(hex_personalizado):
        return ""
    return chave


def salvar_yasmin_rosa(ligado):
    carregar, salvar = _memoria()
    if carregar is None:
        return False
    try:
        dados = dict(carregar() or {})
        dados["yasmin_rosa_ligado"] = bool(ligado)
        salvar(dados)
        return yasmin_rosa_ligado(carregar()) == bool(ligado)
    except Exception:
        return False


# ------------------------------------------------ comando no chat ----

_VERBOS_COR = (
    r"(fica|ficar|muda|mudar|troca|trocar|volta|voltar|"
    r"vai|vira|virar|poe|coloca|colocar|deixa|deixar|"
    r"quero|queria|bota|pinta|pintar|usa|usar)"
)
_PREP_COR = r"(pra|para|pro|de|em|no|na|o|a)?\s*"


def reconhecer_comando_cor(texto):
    """Comando local de cor, antes do cerebro. Devolve
    {'tipo': 'cor'|'yasmin_rosa'|'status', ...} ou None.

    Aceita: "fica rosa", "muda pra roxo", "volta pro
    verde", "troca sua cor pra azul", "quero voce
    dourado", "cor rosa", typos razoaveis. NAO rouba:
    "o ceu ta azul", "compra uma camisa rosa", "a rosa
    do jardim" (sem verbo de troca falando com ele).
    Tambem o interruptor da Yasmin: "desliga o rosa da
    yasmin" / "liga o rosa da yasmin"."""
    bruto = _sem_acento(texto).strip().lower()
    bruto = re.sub(r"[!?.…,]+$", "", bruto).strip()
    if not bruto or len(bruto) > 80:
        return None
    t = re.sub(r"\s+", " ", bruto)
    t = re.sub(r"^(ei )?(ultron)[, ]+", "", t)

    # Interruptor Yasmin rosa/roxo.
    m = re.match(
        r"^(liga|ligar|ativa|ativar|desliga|desligar|"
        r"desativa|desativar|para|parar|volta|voltar)\b.*"
        r"\b(rosa|roxo)\b.*\byasmin\b", t) or re.match(
        r"^(liga|ligar|ativa|ativar|desliga|desligar|"
        r"desativa|desativar|para|parar)\b.*\byasmin\b.*"
        r"\b(rosa|roxo|cor)\b", t)
    if m:
        desligar = m.group(1) in (
            "desliga", "desligar", "desativa",
            "desativar", "para", "parar")
        return {"tipo": "yasmin_rosa",
                "ligado": not desligar}
    if re.match(r"^(quando|se)\b.*\byasmin\b.*\b"
                r"(rosa|roxo)\b", t):
        return {"tipo": "yasmin_rosa", "ligado": True}

    # Status: "que cor voce ta", "qual sua cor".
    if re.match(r"^(que|qual)\b.*\bcor\b.*\b(voce|vc|ta|"
                r"esta|ficou)\b", t) or t in (
            "que cor voce ta", "qual sua cor",
            "que cor vc ta"):
        return {"tipo": "status"}

    cores = "|".join(sorted(_ALIASES_COR, key=len,
                            reverse=True))
    padroes = (
        # "fica rosa" / "muda pra roxo" / "volta pro verde"
        r"^(ei )?((duka|ultron|jarvis) )?" + _VERBOS_COR + r"\s+" +
        _PREP_COR + r"(?P<cor>" + cores + r")$",
        # "troca sua cor pra azul" / "muda a cor pra rosa"
        r"^(ei )?((duka|ultron|jarvis) )?" + _VERBOS_COR +
        r"\s+(a |sua |tua )?cor\s+" + _PREP_COR +
        r"(?P<cor>" + cores + r")$",
        # "quero voce dourado" / "te quero rosa"
        r"^(quero|queria)\s+(voce|vc|te)\s+(?P<cor>" + cores + r")$",
        r"^(te\s+)?(quero|queria)\s+(?P<cor>" + cores + r")$",
        # "cor rosa" / "sua cor: roxo"
        r"^(sua |a )?cor[: ]\s*(?P<cor>" + cores + r")$",
        # "fica rosa pra mim" / "muda pra roxo ai"
        r"^(ei )?((duka|ultron|jarvis) )?" + _VERBOS_COR + r"\s+" +
        _PREP_COR + r"(?P<cor>" + cores +
        r")\s+(pra mim|ai|por favor|pfv)$",
    )
    for padrao in padroes:
        m = re.match(padrao, t)
        if m:
            cor = normalizar_cor(m.group("cor"))
            if cor:
                return {"tipo": "cor", "cor": cor}
    return None


def texto_cor_aplicada(cor, yasmin_cadastrada=None,
                       hex_personalizado=None):
    nome = tons(cor, hex_personalizado)["nome"].lower()
    texto = "Pronto, Senhor: fiquei %s. Salvei." % nome
    if yasmin_cadastrada is False:
        texto += (" Yasmin sem cadastro ainda: "
                  "Proteção cadastra.")
    return texto


# ---------------- correcao "nao sou a Yasmin" (v7.3.7) ----
# Aprende sem apagar cadastro: cada correcao poe o rosa
# em cooldown e aperta o limiar dela (piso 28).
COOLDOWN_CORRECAO_S = 1800.0       # 30 min sem rosa
LIMIAR_YASMIN_BASE = 45.0          # = rosto.LIMIAR_YASMIN_LBPH
LIMIAR_YASMIN_PISO = 28.0
_APERTO_POR_CORRECAO = 5.0


def estado_correcao_yasmin(dados=None):
    """{correcoes, cooldown_ate, limiar} da memoria."""
    if dados is None:
        carregar, _salvar = _memoria()
        try:
            dados = carregar() if carregar else {}
        except Exception:
            dados = {}
    dados = dados or {}
    try:
        correcoes = max(0, int(
            dados.get("yasmin_correcoes") or 0))
    except Exception:
        correcoes = 0
    try:
        cooldown_ate = float(
            dados.get("yasmin_cooldown_ate") or 0)
    except Exception:
        cooldown_ate = 0.0
    limiar = max(LIMIAR_YASMIN_PISO,
                 LIMIAR_YASMIN_BASE
                 - _APERTO_POR_CORRECAO * correcoes)
    return {"correcoes": correcoes,
            "cooldown_ate": cooldown_ate,
            "limiar": limiar}


def registrar_correcao_yasmin(agora=None):
    """Guarda a correcao na memoria (preservada no
    update) e devolve o estado novo. Cadastro da
    Yasmin nao e tocado."""
    agora = time.time() if agora is None else float(agora)
    carregar, salvar = _memoria()
    estado = estado_correcao_yasmin()
    estado["correcoes"] += 1
    estado["cooldown_ate"] = agora + COOLDOWN_CORRECAO_S
    estado["limiar"] = max(
        LIMIAR_YASMIN_PISO,
        LIMIAR_YASMIN_BASE
        - _APERTO_POR_CORRECAO * estado["correcoes"])
    if carregar is not None and salvar is not None:
        try:
            dados = dict(carregar() or {})
            dados["yasmin_correcoes"] = estado["correcoes"]
            dados["yasmin_cooldown_ate"] = \
                estado["cooldown_ate"]
            salvar(dados)
        except Exception:
            pass
    return estado


_YASMIN_TXT = r"(?:yasmin|iasmin|yasim|yasmim|yasmyn)"
_DONO_TXT = r"(?:o\s+)?(?:duda|carlos(?:\s+eduardo)?)"


def reconhecer_correcao_identidade(texto):
    """Correcao local "nao sou a Yasmin, sou o Duda"
    (frase exata do Carlos + parafrases/typos), ou
    None. Nao rouba conversa: "yasmin e minha filha",
    "sou pai da yasmin", "quem sou eu", "sou eu que
    mando", "nao sou a yasmin, sou a lorena" = None."""
    t = _sem_acento(texto).strip().lower()
    t = re.sub(r"[!?.…,]+$", "", t).strip()
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"^(ei |oi )?(ultron)[, ]+", "", t)
    if not t or len(t) > 70:
        return None
    padroes = (
        # nao sou (a) yasmin [sou (o) duda/carlos/eu]
        r"^nao sou (?:a )?" + _YASMIN_TXT +
        r"(?:[, ]+sou (?:eu|" + _DONO_TXT + r"))?$",
        # nao e a yasmin, sou eu/o duda
        r"^nao (?:e|eh) (?:a )?" + _YASMIN_TXT +
        r"[, ]+(?:quem (?:ta|esta) aqui )?sou (?:eu|" +
        _DONO_TXT + r")$",
        # sou eu, o duda / sou o duda / sou o carlos
        r"^sou eu[, ]+" + _DONO_TXT + r"$",
        r"^sou " + _DONO_TXT + r"$",
        # errou/confundiu, sou eu/o duda
        r"^(?:voce |vc )?(?:errou|confundiu|se confundiu)"
        r"[, ]+(?:sou (?:eu|" + _DONO_TXT + r")|"
        r"eu sou " + _DONO_TXT + r")$",
        r"^(?:voce |vc )?me confundiu"
        r"(?: com (?:a )?" + _YASMIN_TXT + r")?$",
        # para de me chamar de yasmin
        r"^(?:para|pare) de me chamar de (?:a )?" +
        _YASMIN_TXT + r"$",
        r"^nao me chama de (?:a )?" + _YASMIN_TXT + r"$",
        # quem ta aqui sou eu (nao a yasmin)
        r"^quem (?:ta|esta) aqui sou (?:eu|" + _DONO_TXT +
        r")(?:[, ]+nao (?:a )?" + _YASMIN_TXT + r")?$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "correcao_identidade"}
    return None


# --------------------------------------- Yasmin: histerese ----

class ControladorYasminRosa(object):
    """Decide entrar/sair do rosa/roxo da Yasmin.

    v7.6.3 (Carlos dormindo sozinho virou Yasmin 2x de
    madrugada): so entra com CERTEZA ALTA -- nome
    Yasmin E distancia LBPH <= limiar estrito (45,
    apertando a cada correcao dele) COM penalidade de
    luz baixa (brilho<45 aperta 7, <25 aperta 12,
    escuro<12 ou qualidade ruim = nunca), em 4 leituras
    DISTINTAS e espacadas (>=1,5 s entre contadas,
    buraco maximo 20 s; reler a mesma leitura no timer
    nao conta; sem confianca = ambiguo = nunca).
    Correcao dele poe cooldown. Sai so apos 60 s
    CONTINUOS sem ela certa + permanencia minima de
    60 s: flicker de quem dorme (rosto some/volta
    fraco) nao fecha episodio nem rearma saudacao.
    Saudacao: UMA vez por episodio, com piso de 30 min
    entre saudacoes; so sauda de novo apos saida
    confirmada e retorno. Carlos/ninguem = sem ela.

    observar(nome, agora, confianca=None,
             leitura_em=None, brilho=None,
             qualidade_boa=None) -> 'entrou'|'saiu'|None."""

    LEITURAS_PRA_ENTRAR = 4
    INTERVALO_MIN_LEITURA_S = 1.5
    BURACO_MAX_ENTRADA_S = 20.0
    AUSENCIA_PRA_SAIR_S = 60.0
    PERMANENCIA_MINIMA_S = 60.0
    COOLDOWN_CUMPRIMENTO_S = 1800.0   # piso 30 min

    def __init__(self, estado_correcao=None):
        self.ativo = False
        self._seguidas_yasmin = 0
        self._desde = None
        self._ultimo_cumprimento = None
        self._cumprimentou_episodio = False
        self._ultima_leitura_em = None
        self._ultima_contada_em = None
        self._sem_desde = None
        estado = estado_correcao or \
            estado_correcao_yasmin()
        self._correcoes = int(estado.get("correcoes") or 0)
        self._cooldown_ate = float(
            estado.get("cooldown_ate") or 0)
        self._limiar = float(estado.get("limiar")
                             or LIMIAR_YASMIN_BASE)

    @property
    def limiar(self):
        return self._limiar

    @property
    def cooldown_ate(self):
        return self._cooldown_ate

    def _limiar_agora(self, brilho):
        try:
            import rosto as _rosto_lim
            return self._limiar - \
                _rosto_lim.penalidade_luz_baixa(brilho)
        except Exception:
            if brilho is None:
                return self._limiar
            b = float(brilho)
            return self._limiar - (
                12.0 if b < 25 else
                7.0 if b < 45 else
                3.0 if b < 70 else 0.0)

    def _eh_yasmin_certa(self, nome, confianca, agora,
                         brilho=None, qualidade_boa=None):
        if _sem_acento(nome).strip().lower() != \
                NOME_YASMIN.lower():
            return False
        if agora < self._cooldown_ate:
            return False      # ele corrigiu: rosa de molho
        if qualidade_boa is False:
            return False      # rosto ruim nao nomeia
        if brilho is not None:
            try:
                if float(brilho) < 12.0:
                    return False   # escuro: sem nome
            except Exception:
                pass
        try:
            conf = float(confianca)
        except Exception:
            return False      # sem confianca = ambiguo
        return conf <= self._limiar_agora(brilho)

    def observar(self, nome, agora, confianca=None,
                 leitura_em=None, brilho=None,
                 qualidade_boa=None):
        agora = float(agora)
        if leitura_em is not None:
            leitura_em = float(leitura_em)
            if leitura_em == self._ultima_leitura_em:
                return None   # mesma leitura relida
            self._ultima_leitura_em = leitura_em
        if self._eh_yasmin_certa(
                nome, confianca, agora, brilho=brilho,
                qualidade_boa=qualidade_boa):
            self._sem_desde = None
            marca = leitura_em if leitura_em is not None \
                else agora
            if self._ultima_contada_em is not None:
                buraco = marca - self._ultima_contada_em
                if buraco < self.INTERVALO_MIN_LEITURA_S:
                    return None   # perto demais: nao conta
                if buraco > self.BURACO_MAX_ENTRADA_S \
                        and not self.ativo:
                    self._seguidas_yasmin = 0
            self._ultima_contada_em = marca
            self._seguidas_yasmin += 1
            if not self.ativo and self._seguidas_yasmin \
                    >= self.LEITURAS_PRA_ENTRAR:
                self.ativo = True
                self._desde = agora
                return "entrou"
            return None
        # Carlos, outra pessoa, ninguem ou Yasmin fraca.
        self._seguidas_yasmin = 0
        self._ultima_contada_em = None
        if self._sem_desde is None:
            self._sem_desde = agora
        if self.ativo and self._desde is not None and \
                agora - self._desde >= \
                self.PERMANENCIA_MINIMA_S and \
                agora - self._sem_desde >= \
                self.AUSENCIA_PRA_SAIR_S:
            # Saida confirmada: episodio fecha de
            # verdade e a saudacao rearma (piso de
            # 30 min continua valendo).
            self.ativo = False
            self._desde = None
            self._sem_desde = None
            self._cumprimentou_episodio = False
            return "saiu"
        return None

    def identificar_manual(self, agora=None):
        """Ele disse "e a Yasmin/minha filha".
        Identificacao dele vale como certeza: entra no
        rosa ja, mesmo em cooldown de correcao antiga
        — quem manda e ele. Saudacao continua 1x por
        episodio (deve_cumprimentar). 'entrou' ou None."""
        agora = time.time() if agora is None \
            else float(agora)
        estava = self.ativo
        self.ativo = True
        self._desde = agora
        self._sem_desde = None
        self._seguidas_yasmin = \
            self.LEITURAS_PRA_ENTRAR
        return None if estava else "entrou"

    def aplicar_correcao(self, estado=None, agora=None):
        """Correcao dele: sai do rosa JA, cooldown +
        limiar apertado, saudacao desarmada."""
        if estado is None:
            estado = registrar_correcao_yasmin(agora=agora)
        self._correcoes = int(estado.get("correcoes") or 0)
        self._cooldown_ate = float(
            estado.get("cooldown_ate") or 0)
        self._limiar = float(estado.get("limiar")
                             or LIMIAR_YASMIN_BASE)
        estava = self.ativo
        self.ativo = False
        self._desde = None
        self._sem_desde = None
        self._seguidas_yasmin = 0
        self._ultima_contada_em = None
        self._cumprimentou_episodio = True
        return "saiu" if estava else None

    def desligar(self):
        """Interruptor desligado: sai do rosa na hora."""
        estava = self.ativo
        self.ativo = False
        self._desde = None
        self._sem_desde = None
        self._seguidas_yasmin = 0
        self._ultima_contada_em = None
        return "saiu" if estava else None

    def deve_cumprimentar(self, agora):
        """Uma saudacao por episodio de presenca, com
        piso de 30 min. Episodio so fecha com saida
        confirmada (observar) — flicker nao repete."""
        agora = float(agora)
        if self._cumprimentou_episodio:
            return False
        if self._ultimo_cumprimento is not None and \
                agora - self._ultimo_cumprimento < \
                self.COOLDOWN_CUMPRIMENTO_S:
            return False
        self._ultimo_cumprimento = agora
        self._cumprimentou_episodio = True
        return True


# ------------------------------------------------ icone do sistema ----

def caminho_icone(cor, pasta=None, hex_personalizado=None):
    """Arquivo do icone na cor: verde e o original
    escolhido; as outras sao variantes recoloridas
    geradas localmente (fora do zip)."""
    pasta = pasta or PASTA
    chave = normalizar_cor(cor) or COR_PADRAO
    if chave == COR_PADRAO:
        return os.path.join(pasta, ICONE_BASE)
    if chave == "personalizada":
        limpo = normalizar_hex(hex_personalizado)
        sufixo = limpo[1:] if limpo else "personalizada"
        return os.path.join(
            pasta, "icone-ultron-%s.png" % sufixo)
    return os.path.join(pasta, "icone-ultron-%s.png" % chave)


def gerar_icone_cor(cor, pasta=None, hex_personalizado=None):
    """Recolore o robozinho verde pra cor pedida girando
    o matiz (o desenho e verde sobre fundo escuro, entao
    o giro mantem brilho/saturacao). QImage, sem PIL.
    Devolve o caminho gerado ou '' se nao deu (ai o icone
    fica verde e quem chama conta a verdade)."""
    pasta = pasta or PASTA
    chave = normalizar_cor(cor) or COR_PADRAO
    destino = caminho_icone(chave, pasta, hex_personalizado)
    if chave == COR_PADRAO:
        return destino if os.path.isfile(destino) else ""
    origem = os.path.join(pasta, ICONE_BASE)
    if not os.path.isfile(origem):
        return ""
    # Cache: variante mais nova que a base serve.
    try:
        if os.path.isfile(destino) and \
                os.path.getmtime(destino) >= \
                os.path.getmtime(origem):
            return destino
    except Exception:
        pass
    try:
        from PyQt5.QtGui import QImage, QColor
        imagem = QImage(origem)
        if imagem.isNull():
            return ""
        # 256 px basta pro icone e gira rapido no A10.
        if imagem.width() > 256:
            from PyQt5.QtCore import Qt
            imagem = imagem.scaled(
                256, 256, Qt.KeepAspectRatio,
                Qt.SmoothTransformation)
        imagem = imagem.convertToFormat(
            QImage.Format_ARGB32)
        alvo = tons(chave, hex_personalizado)["matiz"]
        giro = alvo - CORES_TEMA[COR_PADRAO]["matiz"]
        largura, altura = imagem.width(), imagem.height()
        for y in range(altura):
            for x in range(largura):
                cor_px = QColor(imagem.pixel(x, y))
                matiz, sat, valor, alfa = \
                    cor_px.getHsv()
                if matiz < 0 or sat < 40:
                    continue  # fundo escuro/cinza: intacto
                novo = QColor()
                novo.setHsv((matiz + giro) % 360, sat,
                            valor, alfa)
                imagem.setPixelColor(x, y, novo)
        temporario = destino + ".tmp.png"
        if not imagem.save(temporario, "PNG"):
            return ""
        os.replace(temporario, destino)
        return destino
    except Exception:
        return ""


def _pastas_desktop(home):
    return (
        os.path.join(home, "Área de Trabalho"),
        os.path.join(home, "Desktop"),
        os.path.join(home, ".local", "share",
                     "applications"),
        os.path.join(home, ".config", "autostart"),
    )


def atualizar_icones_sistema(cor, pasta=None, home=None,
                             hex_personalizado=None):
    """Aponta os ultron.desktop dele (area de trabalho,
    menu, autostart) pro icone da cor. So mexe em arquivo
    ultron.desktop existente e so na linha Icon=.
    Devolve (caminho_icone, [desktops_alterados])."""
    pasta = pasta or PASTA
    home = home or os.path.expanduser("~")
    icone = gerar_icone_cor(cor, pasta, hex_personalizado)
    if not icone:
        return "", []
    alterados = []
    for pasta_desktop in _pastas_desktop(home):
     for _nome_desktop in ("duka.desktop",
                            "ultron.desktop"):
         caminho = os.path.join(pasta_desktop,
                                _nome_desktop)
         try:
             if not os.path.isfile(caminho):
                 continue
             with open(caminho, encoding="utf-8",
                       errors="replace") as f:
                 linhas = f.read().splitlines()
         except Exception:
             continue
         novas = []
         mudou = False
         viu_icone = False
         for linha in linhas:
             if linha.strip().startswith("Icon="):
                 viu_icone = True
                 nova = "Icon=%s" % icone
                 if linha.strip() != nova:
                     mudou = True
                 novas.append(nova)
             else:
                 novas.append(linha)
         if not viu_icone:
             novas.append("Icon=%s" % icone)
             mudou = True
         if not mudou:
             continue
         try:
             temporario = caminho + ".tmp"
             with open(temporario, "w",
                       encoding="utf-8") as f:
                 f.write("\n".join(novas) + "\n")
             os.replace(temporario, caminho)
             alterados.append(caminho)
         except Exception:
             pass
    return icone, alterados
