# percepcao_tela.py — Ultron v7.9.3 (base v7.9.2)
# v7.9.3: capturar_tela delega pro captura_pc.py
# (Qt thread principal -> scrot -> gnome-screenshot
# -> import -> maim, ambiente grafico recuperado,
# PNG conferido, diagnostico por tentativa). O
# "olha minha tela" ganha a mesma correcao do
# /print; sem pedido explicito continua recusando.
# v7.2.9 (pedido do Carlos: "seria legal eu copiar e
# ele conseguir usar no terminal"; print: comando do
# Ventoy copiado virou oferta de traduzir/resumir 4x):
# clipboard reconhece comando de terminal e oferece
# RODAR (comando exato + explicacao + risco), nunca
# traduzir; so roda com o sim dele (reforcado digitado
# pro destrutivo/disco, destino conferido — ver
# comando_copiado.py). Anti-spam de verdade: mesma
# oferta e variacao parecida nao repetem, cooldown
# maior, ignorar silencia por 30 min. Texto comum
# continua traduzir/resumir, sem repetir igual.
# v7.1.9 (pedido do Carlos): olhos visiveis olhando a
# area de trabalho — indicador na pilula/Diario com o
# programa em foco, comentario educado de morador
# (arquivos/area de trabalho/atualizacoes incluidos),
# janela sensivel mascarada e nunca comentada, e
# interruptor pra fechar os olhos (chat/Diario).
# Percepcao de tela + clipboard inteligente (Modo Vivo).
# Ideias inspiradas em assistentes de desktop de codigo
# aberto, reimplementadas aqui do zero — nenhum codigo
# copiado de projeto nenhum.
#
# DESENHO: percepcao, NAO vigilancia.
# - Janela em foco: so programa + titulo, leitura leve e
#   espacada (quem chama decide o ritmo; aqui e deteccao
#   pura). Titulo sensivel (banco/senha/documento/segredo)
#   e mascarado e NUNCA registrado nem comentado.
# - Imagem da tela: captura SO com pedido explicito do
#   Carlos (pedido_explicito=True); sem pedido, recusa sem
#   executar ferramenta nenhuma. Arquivo temporario de quem
#   chama, apagado apos o uso (ver modo_vivo.olhar_tela).
# - Clipboard: texto comum vira OFERTA (traduzir/resumir/
#   corrigir/explicar), nunca execucao sozinha. Texto com
#   cara de segredo/documento/cartao/chave e ignorado por
#   completo: nao guarda, nao registra, nao oferece, nem
#   o hash dele fica. O texto pendente vive so na memoria,
#   expira em minutos e some apos o uso.
# Sem Qt aqui: o QClipboard mora no entalho.py e entrega o
# texto pra este nucleo testavel.
import hashlib
import json
import os
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "percepcao_tela.json"

# Anti-spam da percepcao de janela: comentario educado
# no maximo 1 a cada 10 min, e o mesmo programa so volta
# a ser comentado depois de 1 h. Olhar e continuo;
# falar e de vez em quando, como morador educado.
COOLDOWN_COMENTARIO_S = 600
COOLDOWN_PROGRAMA_S = 3600

# Clipboard: tamanho sensato pra oferta. Curto demais nao
# vale interromper; gigante demais nao vai pro cerebro sem
# o Carlos pedir com o texto na mao. Comando de terminal
# pode ser curto ("git status") e tem minimo proprio.
# Anti-spam (v7.2.9, print das 4 ofertas iguais): cooldown
# de oferta 5 min (era 90s), mesma oferta/variacao parecida
# nao repete por 30 min, ignorar silencia 30 min.
CLIP_MIN_CARACTERES = 30
CLIP_MIN_COMANDO = 5
CLIP_MAX_CARACTERES = 6000
COOLDOWN_OFERTA_CLIP_S = 300
COOLDOWN_MESMA_OFERTA_S = 1800
SILENCIO_IGNORAR_S = 1800
PENDENTE_EXPIRA_S = 600
ULTIMO_COMANDO_EXPIRA_S = 1800
MAX_HASHES_LEMBRADOS = 40

# Programas que valem um comentario curto de mordomo quando
# entram em foco (o resto ele percebe em silencio).
_PROGRAMAS_COMENTAVEIS = {
    "firefox": "navegador", "chrome": "navegador",
    "chromium": "navegador", "brave": "navegador",
    "code": "editor de codigo", "codium": "editor de codigo",
    "libreoffice": "documentos", "soffice": "documentos",
    "gimp": "imagens", "steam": "jogos",
    "retroarch": "jogos", "vlc": "video", "mpv": "video",
    "spotify": "musica", "discord": "conversa",
    "telegram": "conversa", "whatsapp": "conversa",
    "terminal": "terminal", "konsole": "terminal",
    "gnome-terminal": "terminal", "tilix": "terminal",
    "obs": "gravacao", "kodi": "video",
    "nemo": "arquivos", "nautilus": "arquivos",
    "dolphin": "arquivos", "thunar": "arquivos",
    "pcmanfm": "arquivos", "caja": "arquivos",
    "mintupdate": "atualizacoes",
    "update-manager": "atualizacoes",
    "software-properties": "atualizacoes",
    "gnome-software": "atualizacoes",
    "mintinstall": "atualizacoes",
    "desktop": "area de trabalho",
    "area de trabalho": "area de trabalho",
    "cinnamon": "area de trabalho",
    "xed": "documentos", "gedit": "documentos",
    "calculator": "calculadora",
    "gnome-calculator": "calculadora",
}
_PROGRAMAS_IGNORAR = ("python", "python3", "entalho",
                      "ultron", "xdg-open",
                      "muffin", "marco", "mutter")

_FRASES_CATEGORIA = {
    "navegador": (
        "Navegador em cena, Senhor. Se travar em alguma "
        "pagina, me chama que eu olho com voce.",
        "Vejo o navegador aberto. Quer que eu fique de "
        "olho em alguma coisa enquanto voce navega?"),
    "editor de codigo": (
        "Editor de codigo aberto — modo construtor. "
        "Estou por perto se precisar.",
        "Codigo na tela, Senhor. Boa sessao; eu cuido "
        "do resto da casa."),
    "documentos": (
        "Documento aberto, Senhor. Se quiser, depois "
        "eu resumo ou corrijo o texto pra voce.",
        "Trabalho de documento em andamento. Quietinho "
        "aqui do lado, so chamar."),
    "imagens": (
        "Editor de imagem aberto. Arte em andamento, "
        "pelo visto — nao vou atrapalhar.",
        "Mexendo com imagem, Senhor? Fico de olho no "
        "PC enquanto voce cria."),
    "jogos": (
        "Hora do jogo, Senhor. Eu vigio a casa; voce "
        "cuida da partida.",
        "Jogo em foco. Divirta-se — qualquer peso no "
        "PC eu percebo daqui."),
    "video": (
        "Video em cena, Senhor. Bom filme; eu fico "
        "quieto cuidando da casa.",
        "Sessao de video aberta. Se o PC pesar, eu "
        "percebo e te conto depois."),
    "musica": (
        "Musica no ar, Senhor. Casa com trilha e "
        "outra coisa.",
        "Vejo musica tocando por aqui. Boa escolha "
        "pra acompanhar o dia."),
    "conversa": (
        "Conversa aberta, Senhor. Nao leio nada — so "
        "percebo o programa em foco.",
        "Aplicativo de conversa em foco. Suas "
        "conversas sao suas; eu so cuido da casa."),
    "terminal": (
        "Terminal aberto — terreno conhecido. Se "
        "precisar de um comando conferido, e so pedir.",
        "Terminal em cena, Senhor. Fico de olho no "
        "resto enquanto voce manda."),
    "gravacao": (
        "Gravacao em preparo, Senhor. Eu nao mexo em "
        "nada que possa pesar agora.",
        "Programa de gravacao aberto. Quietinho aqui "
        "pra nao atrapalhar."),
    "arquivos": (
        "Vejo voce nos arquivos, Senhor. Se quiser, "
        "eu organizo Downloads sem apagar nada seu.",
        "Pasta aberta por aqui. Fico olhando a area "
        "de trabalho, sem mexer nos seus arquivos."),
    "atualizacoes": (
        "Gerenciador de Atualizacoes em cena, Senhor. "
        "Atualizacao comum eu mesmo cuido e te aviso "
        "o que fiz; reinicio eu nunca faco sozinho.",
        "Vi o Gerenciador ali. Se aparecer "
        "atualizacao comum, eu instalo e confiro "
        "apt e Flatpak no fim; reinicio, so aviso."),
    "area de trabalho": (
        "Area de trabalho em foco, Senhor. Estou "
        "olhando a casa daqui, quietinho.",
        "Voce na area de trabalho e eu de olho no "
        "PC. Precisando, e so chamar."),
    "calculadora": (
        "Calculadora aberta, Senhor. Conta comigo "
        "pro resto da casa.",
        "Fazendo conta por ai? Eu cuido do PC "
        "enquanto isso."),
}

# ------------------------------------------------ anti-segredo --
_DOCUMENTO_RE = re.compile(
    r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b"
    r"|\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}")
_CARTAO_RE = re.compile(
    r"\b(?:\d[ -]?){12,18}\d\b")
_SEGREDO_RE = re.compile(
    r"\b(senha|password|passwd|token|api[_ ]?key|"
    r"chave de api|segredo|secret|credencial|"
    r"private[_ ]?key|access[_ ]?key)\b\s*[:=]\s*\S+"
    r"|\b(bearer)\s+[A-Za-z0-9._\-]{12,}"
    r"|\b(sk[-_]org[-_]|org[-_]|sk-|gsk_|AIza|"
    r"gh[pousr]_|github_pat_|xox[bap]-|AKIA|"
    r"glpat-|nvapi-)[A-Za-z0-9_\-]{8,}"
    r"|\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}"
    r"\.[A-Za-z0-9_\-]{4,}\b"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|\b[A-Fa-f0-9]{32,}\b"
    r"|\b[A-Za-z0-9+/]{48,}={0,2}\b"
    r"|[?&](token|password|senha|api[_-]?key|secret)="
    r"[^&\s]{4,}",
    re.IGNORECASE)


from texto_comum import sem_acento as _sem_acento


def _luhn_ok(digitos):
    soma = 0
    for i, c in enumerate(reversed(digitos)):
        n = int(c)
        if i % 2 == 1:
            n = n * 2 - 9 if n * 2 > 9 else n * 2
        soma += n
    return soma % 10 == 0


def _tem_cartao(texto):
    for achado in _CARTAO_RE.finditer(str(texto or "")):
        digitos = re.sub(r"\D", "", achado.group(0))
        if 13 <= len(digitos) <= 19 and _luhn_ok(digitos):
            return True
        # Grupo 4-4-4-4 tambem e cartao ate prova em
        # contrario, mesmo sem passar no Luhn.
        if re.fullmatch(r"\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}",
                        achado.group(0).strip()):
            return True
    return False


def eh_segredo(texto):
    """True se o texto tem cara de segredo/documento/
    cartao/chave. Reutiliza o filtro do correio (linha a
    linha) e soma cartao/JWT/chave conhecida/hex longo.
    Na duvida, True: ignorar e o lado seguro."""
    t = str(texto or "")
    if not t.strip():
        return False
    if _DOCUMENTO_RE.search(t) or _tem_cartao(t):
        return True
    if _SEGREDO_RE.search(_sem_acento(t)):
        return True
    try:
        import correio
        for linha in t.splitlines():
            if linha.strip() and not correio.linha_segura(
                    linha):
                return True
    except Exception:
        pass
    return False


# ------------------------------------------- titulo da janela --
_PALAVRAS_SENSIVEIS = (
    "banco", "bank", "senha", "password", "login",
    "entrar na conta", "cpf", "cnpj", "cartao", "pix",
    "boleto", "extrato", "fatura", "autentic",
    "keepass", "bitwarden", "1password", "cofre",
    "passaporte", "certificado digital", "gov.br",
    "receita federal", "caixa economica", "nubank",
    "itau", "bradesco", "santander", "banco do brasil",
    "mercado pago", "picpay", "documento de identidade",
    "carteira de habilitacao", "cnh digital",
    "documento", "contrato", "processo judicial",
    "holerite", "contracheque", "imposto de renda",
    "declaracao", "prontuario", "exame medico",
    "laudo", "receita medica", "certidao",
    "identidade", "conta bancaria", "saldo",
    "transacao", "pagamento", "cobranca",
    "dados pessoais", "endereco residencial",
)


def titulo_sensivel(titulo, programa=""):
    t = _sem_acento(
        "%s %s" % (programa or "", titulo or "")).lower()
    if any(p in t for p in _PALAVRAS_SENSIVEIS):
        return True
    return eh_segredo(titulo)


def mascarar_titulo(titulo, programa=""):
    """(titulo_seguro, sensivel). Sensivel nunca aparece:
    vira marcador generico, sem registrar o original."""
    titulo = str(titulo or "").strip()
    if titulo_sensivel(titulo, programa):
        return "[titulo oculto por privacidade]", True
    return titulo[:120], False


def descrever_janela(programa, titulo):
    """Frase honesta do que ele percebe (sem imagem)."""
    seguro, sensivel = mascarar_titulo(titulo, programa)
    if sensivel:
        return ("Percebo uma janela em foco, mas o titulo "
                "parece sensivel (banco/senha/documento), "
                "entao eu nao leio nem registro — "
                "privacidade sua, Senhor.")
    if programa and seguro:
        return ("Agora em foco: %s — \"%s\"."
                % (programa, seguro))
    if programa:
        return "Agora em foco: %s." % programa
    if seguro:
        return "Janela em foco: \"%s\"." % seguro
    return ("Nao consegui ler a janela em foco agora "
            "(pode faltar o xdotool — eu ofereco instalar "
            "se voce quiser).")


def texto_estado_olhos(abertos, programa="", sensivel=False):
    """Rotulo visivel dos olhos na area de trabalho
    (pilula/Diario). Sensivel: nao nomeia programa nem
    titulo, so diz que desviou o olhar."""
    if not abertos:
        return "🙈 Olhos na área de trabalho: fechados"
    if sensivel:
        return ("👁🖥 Olhos na área de trabalho: abertos "
                "· janela sensível, olhar desviado")
    if programa:
        return ("👁🖥 Olhos na área de trabalho: abertos "
                "· vendo %s" % str(programa)[:40])
    return "👁🖥 Olhos na área de trabalho: abertos"


# --------------------------------------------- janela em foco --
def _rodar_padrao(argv, timeout=2):
    try:
        saida = subprocess.run(
            argv, capture_output=True, text=True,
            timeout=timeout)
        return saida.returncode, (saida.stdout or "").strip()
    except Exception:
        return 1, ""


def _programa_do_pid(pid, ler_proc=None):
    if not pid:
        return ""
    if ler_proc is not None:
        try:
            return str(ler_proc(pid) or "").strip()
        except Exception:
            return ""
    try:
        with open("/proc/%d/comm" % int(pid),
                  encoding="utf-8", errors="replace") as f:
            return f.read().strip()
    except Exception:
        return ""


def janela_ativa(runner=None, which=None, ler_proc=None):
    """{programa, titulo, pid, fonte} da janela em foco.
    xdotool primeiro (o que o Modo Vivo ja usava); reserva
    xprop (_NET_ACTIVE_WINDOW + WM_NAME/WM_CLASS). Sem
    ferramenta: tudo vazio e fonte '' — quem chama oferece
    instalar uma vez, nunca instala escondido."""
    runner = runner or _rodar_padrao
    which = which or shutil.which
    vazio = {"programa": "", "titulo": "", "pid": None,
             "fonte": ""}
    if which("xdotool"):
        codigo, titulo = runner(
            ["xdotool", "getactivewindow", "getwindowname"])
        if codigo == 0:
            _c, pid_txt = runner(
                ["xdotool", "getactivewindow",
                 "getwindowpid"])
            try:
                pid = int(pid_txt)
            except Exception:
                pid = None
            _c, classe = runner(
                ["xdotool", "getactivewindow",
                 "getwindowclassname"])
            programa = (classe or "").strip() \
                or _programa_do_pid(pid, ler_proc)
            return {"programa": programa[:60],
                    "titulo": (titulo or "")[:200],
                    "pid": pid, "fonte": "xdotool"}
    if which("xprop"):
        codigo, saida = runner(
            ["xprop", "-root", "_NET_ACTIVE_WINDOW"])
        achado = re.search(r"0x[0-9a-fA-F]+", saida or "")
        if codigo == 0 and achado:
            wid = achado.group(0)
            _c, props = runner(
                ["xprop", "-id", wid, "_NET_WM_NAME",
                 "WM_NAME", "_NET_WM_PID", "WM_CLASS"])
            titulo = ""
            m = re.search(
                r'(?:_NET_WM_NAME|WM_NAME)(?:\([^)]*\))?'
                r'\s*=\s*"([^"]*)"', props or "")
            if m:
                titulo = m.group(1)
            pid = None
            m = re.search(r"_NET_WM_PID\(CARDINAL\)\s*=\s*"
                          r"(\d+)", props or "")
            if m:
                pid = int(m.group(1))
            programa = ""
            m = re.search(
                r'WM_CLASS\([^)]*\)\s*=\s*"[^"]*",\s*'
                r'"([^"]*)"', props or "")
            if m:
                programa = m.group(1)
            programa = programa or _programa_do_pid(
                pid, ler_proc)
            if titulo or programa:
                return {"programa": programa[:60],
                        "titulo": titulo[:200], "pid": pid,
                        "fonte": "xprop"}
    return vazio


def ferramentas_faltando(which=None):
    """Pacotes do catalogo que destravam a percepcao de
    tela, se faltarem. Lista vazia = tudo no lugar."""
    which = which or shutil.which
    faltando = []
    if not which("xdotool") and not which("xprop"):
        faltando.append("xdotool")
    tem_qt = False
    try:
        import captura_pc as _cap_ferr
        tem_qt = _cap_ferr.capturador_qt_registrado() \
            is not None
    except Exception:
        tem_qt = False
    if not tem_qt and not (
            which("gnome-screenshot") or which("scrot")
            or which("maim") or which("import")):
        faltando.append("scrot")
    return faltando


# --------------------------------------------------- captura --
# v7.9.3: a captura mora no captura_pc.py (ordem Qt
# -> scrot -> gnome-screenshot -> import -> maim).


def capturar_tela(destino, pedido_explicito=False,
                  runner=None, which=None):
    """Captura a tela pro arquivo temporario `destino`.
    SO com pedido explicito do Carlos: sem ele, recusa
    sem executar ferramenta nenhuma. v7.9.3: delega
    pro captura_pc (Qt na thread principal -> scrot
    -> gnome-screenshot -> import -> maim, ambiente
    grafico herdado/recuperado, PNG conferido,
    diagnostico por tentativa). Devolve dict com
    ok/caminho/ferramenta/motivo/pacote_faltando e,
    a mais, tentativas/ambiente/causa_codigo/frase.
    runner antigo (argv -> (codigo, saida)) continua
    aceito pra teste."""
    if not pedido_explicito:
        return {"ok": False, "caminho": "",
                "ferramenta": "",
                "motivo": "sem pedido explicito do Carlos "
                          "eu nao capturo a tela",
                "pacote_faltando": "",
                "tentativas": [], "ambiente": {},
                "causa_codigo": "sem_pedido",
                "frase": ""}
    import captura_pc as _captura
    runner_novo = None
    if runner is not None:
        def runner_novo(argv, env=None, timeout=10):
            retorno = runner(argv)
            if isinstance(retorno, (tuple, list)):
                codigo = retorno[0] if retorno else 1
                stderr = retorno[2] if len(retorno) > 2 \
                    else ""
                return codigo, "", stderr
            return 1, "", ""
    resultado = _captura.capturar_pc(
        destino, runner=runner_novo, which=which)
    motivos = {
        "sem_display": "a sessao grafica (DISPLAY) "
                       "nao foi achada",
        "wayland_bloqueou": "a sessao Wayland "
                            "bloqueou a captura",
        "ferramenta_ausente": "falta ferramenta de "
                              "captura",
        "permissao": "a captura foi barrada por "
                     "permissao",
        "timeout": "a captura demorou demais",
        "imagem_vazia": "a captura veio vazia",
        "imagem_pequena": "a captura veio pequena "
                          "demais",
        "png_invalido": "a captura nao era PNG valido",
        "dimensoes_invalidas": "a captura veio com "
                               "dimensoes implausiveis",
        "arquivo_ausente": "o arquivo nao foi criado",
    }
    return {"ok": bool(resultado.get("ok")),
            "caminho": resultado.get("caminho") or "",
            "ferramenta": resultado.get("ferramenta")
            or "",
            "motivo": "" if resultado.get("ok") else
            motivos.get(resultado.get("causa_codigo"),
                        "nenhuma ferramenta de captura "
                        "respondeu"),
            "pacote_faltando": resultado.get(
                "pacote_faltando") or "",
            "tentativas": resultado.get("tentativas")
            or [],
            "ambiente": resultado.get("ambiente") or {},
            "causa_codigo": resultado.get(
                "causa_codigo") or "",
            "frase": resultado.get("frase") or "",
            "tamanho": resultado.get("tamanho") or 0,
            "largura": resultado.get("largura") or 0,
            "altura": resultado.get("altura") or 0}


def preparar_imagem_visao(origem, destino, max_lado=1280,
                          max_bytes=4 * 1024 * 1024):
    """Reduz a captura pro cerebro de visao (JPEG leve),
    se o PIL estiver disponivel. Sem PIL: usa o original
    se couber; grande demais devolve ''. Quem chama apaga
    os temporarios depois, sempre."""
    try:
        tamanho = os.path.getsize(origem)
    except Exception:
        return ""
    try:
        from PIL import Image
        with Image.open(origem) as img:
            img = img.convert("RGB")
            img.thumbnail((int(max_lado), int(max_lado)))
            img.save(destino, "JPEG", quality=80)
        if 0 < os.path.getsize(destino) <= max_bytes:
            return destino
    except Exception:
        pass
    return origem if 0 < tamanho <= max_bytes else ""


# -------------------------------------- estado (json proprio) --
def caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_PERCEPCAO_TELA_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def _estado_padrao():
    # So nomes de programa e horarios de comentario.
    # Titulo de janela e texto copiado NUNCA entram aqui.
    return {"ultimo_programa": "",
            "programa_comentado": {},
            "ultimo_comentario": 0,
            "ferramenta_oferecida": {}}


def carregar_estado(pasta_dados=None):
    estado = _estado_padrao()
    try:
        with open(caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in estado:
                if chave in bruto:
                    estado[chave] = bruto[chave]
    except Exception:
        pass
    if not isinstance(estado["programa_comentado"], dict):
        estado["programa_comentado"] = {}
    if not isinstance(estado["ferramenta_oferecida"], dict):
        estado["ferramenta_oferecida"] = {}
    return estado


def salvar_estado(estado, pasta_dados=None):
    try:
        caminho = caminho_estado(pasta_dados)
        pasta = os.path.dirname(caminho)
        if pasta:
            os.makedirs(pasta, exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


class PercepcaoTela(object):
    """Deteccao de troca de foco com anti-spam. Quem chama
    (Modo Vivo) entrega programa/titulo da leitura leve que
    ja existe; aqui decide se vale um comentario de
    mordomo — e mascara o que for sensivel."""

    def __init__(self, pasta_dados=None, relogio=None):
        self.pasta_dados = pasta_dados
        self.relogio = relogio or datetime.now
        self.estado = carregar_estado(pasta_dados)
        self.ultimo = {"programa": "", "titulo_seguro": "",
                       "sensivel": False}

    def _salvar(self):
        salvar_estado(self.estado, self.pasta_dados)

    def observar(self, programa, titulo, agora=None,
                 ativo=True, olhos_abertos=True,
                 silencio=False):
        """Mensagem de mordomo ou None. Olhos da tela
        fechados/Modo Vivo pausado/madrugada = silencio
        (e nem atualiza o ultimo programa, pra nao
        comentar atrasado quando voltar)."""
        agora = agora or self.relogio()
        if not ativo or not olhos_abertos:
            return None
        programa = str(programa or "").strip()
        seguro, sensivel = mascarar_titulo(titulo, programa)
        self.ultimo = {
            "programa": "" if sensivel else programa,
            "titulo_seguro": seguro, "sensivel": sensivel}
        if sensivel or not programa:
            # Sensivel: percebe que ha janela, nao registra
            # programa/titulo e nao comenta nada.
            if sensivel:
                self.estado["ultimo_programa"] = ""
                self._salvar()
            return None
        chave = _sem_acento(programa).lower()
        anterior = _sem_acento(
            self.estado.get("ultimo_programa") or "").lower()
        if chave == anterior:
            return None
        categoria = None
        for nome, cat in _PROGRAMAS_COMENTAVEIS.items():
            if nome in chave:
                categoria = cat
                break
        if any(ign in chave for ign in _PROGRAMAS_IGNORAR) \
                or categoria is None or silencio:
            # Acompanha o estado pra nao comentar atrasado
            # (madrugada/programa sem comentario).
            self.estado["ultimo_programa"] = programa
            self._salvar()
            return None
        agora_ts = agora.timestamp()
        if agora_ts - float(
                self.estado.get("ultimo_comentario") or 0) \
                < COOLDOWN_COMENTARIO_S:
            # Cooldown: nao consome a troca; se ele continuar
            # nesse programa, o comentario sai quando o
            # cooldown passar (sem spam no meio).
            return None
        comentados = self.estado.setdefault(
            "programa_comentado", {})
        if agora_ts - float(comentados.get(chave) or 0) \
                < COOLDOWN_PROGRAMA_S:
            self.estado["ultimo_programa"] = programa
            self._salvar()
            return None
        self.estado["ultimo_programa"] = programa
        comentados[chave] = agora_ts
        self.estado["ultimo_comentario"] = agora_ts
        self._salvar()
        frases = _FRASES_CATEGORIA.get(categoria) or ()
        if not frases:
            return None
        # Alterna a frase pelo dia, sem aleatoriedade.
        return frases[agora.timetuple().tm_yday % len(frases)]


# ----------------------------------------- clipboard inteligente --
_ACOES_CLIP = ("traduzir", "resumir", "corrigir", "explicar")
_PROMPTS_CLIP = {
    "traduzir": ("Traduza o texto abaixo para o portugues "
                 "brasileiro (se ja estiver em portugues, "
                 "traduza para o ingles). Responda so com a "
                 "traducao, sem comentario.\n\n"),
    "resumir": ("Resuma o texto abaixo em portugues, em "
                "poucas linhas, mantendo o essencial. "
                "Responda so com o resumo.\n\n"),
    "corrigir": ("Corrija ortografia e gramatica do texto "
                 "abaixo, mantendo o sentido e o tom. "
                 "Responda so com o texto corrigido.\n\n"),
    "explicar": ("Explique o texto abaixo em portugues "
                 "simples, como um mordomo britanico "
                 "explicaria ao Carlos, em poucas linhas."
                 "\n\n"),
}


def prompt_clipboard(acao, texto):
    base = _PROMPTS_CLIP.get(acao) or _PROMPTS_CLIP["explicar"]
    return base + str(texto or "")[:CLIP_MAX_CARACTERES]


def reconhecer_aceite_clipboard(texto):
    """'traduz'/'resume isso'/'corrige'/'explica isso' ->
    acao, ou None. So vale com oferta pendente (quem
    chama confere); frase longa com o verbo no meio nao
    e aceite."""
    t = _sem_acento(str(texto or "").strip().lower())
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip(" .!?")
    t = re.sub(r"\s+", " ", t)
    mapa = {
        "traduzir": ("traduz", "traduz isso", "traduzir",
                     "traduz pra mim", "traduz para mim",
                     "traduza", "traduza isso"),
        "resumir": ("resume", "resume isso", "resumir",
                    "resuma", "resuma isso", "faz um resumo",
                    "faz resumo disso"),
        "corrigir": ("corrige", "corrige isso", "corrigir",
                     "corrija", "corrija isso",
                     "corrige pra mim"),
        "explicar": ("explica", "explica isso", "explicar",
                     "explique", "explique isso",
                     "o que isso quer dizer",
                     "o que quer dizer isso"),
    }
    for acao, frases in mapa.items():
        if t in frases:
            return acao
    return None


class ClipboardInteligente(object):
    """Oferta sem execucao: avalia o que ele copiou e,
    se for relevante, guarda pendente SO na memoria e
    devolve a oferta. Comando de terminal (v7.2.9)
    oferece RODAR com explicacao e risco — nunca
    traduzir. Texto comum oferece traduzir/resumir/
    corrigir/explicar. Segredo: ignorado por completo
    (nem hash fica) e apaga o ultimo comando guardado,
    pra "roda o que eu copiei" nunca rodar o anterior.
    Anti-spam: mesma oferta e variacao parecida nao
    repetem; ignorar silencia por um tempo."""

    def __init__(self, relogio=None,
                 probe_dispositivo=None):
        self.relogio = relogio or datetime.now
        self.probe_dispositivo = probe_dispositivo
        # {texto, hash, quando, tipo, analise}
        self._pendente = None
        self._hashes = []          # hashes ja oferecidos
        self._ofertas = []         # (assinatura, tokens,
                                   #  quando) recentes
        self._ultima_oferta = 0.0
        self._silencio_ate = 0.0
        # Ultimo comando copiado (memoria, expira):
        # {texto, analise, quando}. Sobrevive a oferta
        # ignorada/expirada pra ele poder dizer depois
        # "roda o que eu copiei" — com confirmacao nova.
        self._ultimo_comando = None
        self._aguardando_confirmacao = False
        self._executando = False

    @property
    def tem_pendente(self):
        if not self._pendente:
            return False
        idade = self.relogio().timestamp() \
            - self._pendente["quando"]
        if idade > PENDENTE_EXPIRA_S:
            self._pendente = None
            self._aguardando_confirmacao = False
            return False
        return True

    @property
    def tipo_pendente(self):
        return (self._pendente.get("tipo")
                if self.tem_pendente else None)

    @property
    def aguardando_confirmacao(self):
        return bool(self._aguardando_confirmacao
                    and self.tem_pendente
                    and self.tipo_pendente == "comando")

    @property
    def executando(self):
        return self._executando

    def ultimo_comando(self):
        """Analise do ultimo comando copiado, ou None
        (expirado/nunca copiou comando/ultimo copiado
        foi texto ou segredo)."""
        if not self._ultimo_comando:
            return None
        idade = self.relogio().timestamp() \
            - self._ultimo_comando["quando"]
        if idade > ULTIMO_COMANDO_EXPIRA_S:
            self._ultimo_comando = None
            return None
        return self._ultimo_comando["analise"]

    def cancelar(self):
        """Cancela a oferta pendente (mantem o ultimo
        comando pra pedido explicito depois)."""
        self._pendente = None
        self._aguardando_confirmacao = False

    def cancelar_tudo(self):
        """Clipboard desligado: esquece tudo."""
        self.cancelar()
        self._ultimo_comando = None

    def ignorar(self, agora=None):
        """Ele ignorou/recusou: cancela e silencia as
        ofertas por um tempo (pedido explicito dele
        depois continua valendo)."""
        agora = agora or self.relogio()
        self.cancelar()
        self._silencio_ate = agora.timestamp() \
            + SILENCIO_IGNORAR_S
        return SILENCIO_IGNORAR_S

    def marcar_aguardando(self):
        if self.tipo_pendente == "comando":
            self._aguardando_confirmacao = True

    def preparar_execucao(self):
        """Trava contra sim duplicado enquanto roda."""
        if self._executando:
            return False
        self._executando = True
        return True

    def concluir_execucao(self):
        self._executando = False
        self.cancelar()
        self._ultimo_comando = None

    def _parecida(self, assinatura, tokens, agora_ts):
        for ass, tok, quando in self._ofertas:
            if agora_ts - quando \
                    > COOLDOWN_MESMA_OFERTA_S:
                continue
            if ass == assinatura:
                return True
            if tokens and tok:
                uniao = tokens | tok
                if uniao and len(tokens & tok) \
                        / len(uniao) >= 0.75:
                    return True
        return False

    def avaliar(self, texto, agora=None, ativo=True,
                ligado=True, silencio=False,
                origem_ultron=False):
        """Texto da oferta pra Conversa, ou None
        (silencio e a resposta certa na maioria dos
        casos). Mesmo sem oferta (cooldown/silencio/
        copia de dentro do Ultron), o ultimo comando
        fica guardado na memoria pro pedido explicito
        "roda o que eu copiei"."""
        agora = agora or self.relogio()
        agora_ts = agora.timestamp()
        limpo = str(texto or "").strip()
        if not ligado or not limpo \
                or len(limpo) > CLIP_MAX_CARACTERES:
            return None
        # Segredo primeiro, antes de qualquer hash/
        # registro: ignorado por completo, como se nao
        # tivesse visto — e o ultimo comando some, pra
        # um "roda o que eu copiei" nao rodar o velho.
        if eh_segredo(limpo):
            self._ultimo_comando = None
            self.cancelar()
            return None
        import comando_copiado
        analise = comando_copiado.analisar(
            limpo,
            probe_dispositivo=self.probe_dispositivo)
        if analise is not None:
            self._ultimo_comando = {
                "texto": analise["comando"],
                "analise": analise, "quando": agora_ts}
            tipo = "comando"
        else:
            # Ultimo copiado foi texto comum: "roda o
            # que eu copiei" nao pode rodar comando
            # antigo.
            if not origem_ultron:
                self._ultimo_comando = None
            tipo = "texto"
        if not ativo or silencio or origem_ultron:
            return None
        if agora_ts < self._silencio_ate:
            return None
        if tipo == "comando":
            if len(analise["comando"]) < CLIP_MIN_COMANDO:
                return None
        else:
            if len(limpo) < CLIP_MIN_CARACTERES:
                return None
            letras = sum(1 for c in limpo if c.isalpha())
            if letras < 20:
                return None
        digest = hashlib.sha256(
            limpo.encode("utf-8")).hexdigest()
        assinatura = comando_copiado.assinatura(limpo)
        tokens = set(re.findall(
            r"[a-z0-9]+",
            _sem_acento(limpo.lower())))
        if digest in self._hashes or self._parecida(
                assinatura, tokens, agora_ts):
            # Variacao do mesmo comando/texto: atualiza
            # o pendente em silencio (vale o mais novo),
            # sem oferecer de novo — o print das 4
            # ofertas nao se repete.
            if self.tem_pendente \
                    and self.tipo_pendente == tipo:
                self._pendente = {
                    "texto": analise["comando"]
                    if tipo == "comando" else limpo,
                    "hash": digest, "quando": agora_ts,
                    "tipo": tipo, "analise": analise}
            return None
        if agora_ts - self._ultima_oferta \
                < COOLDOWN_OFERTA_CLIP_S:
            return None
        self._hashes.append(digest)
        self._hashes = self._hashes[-MAX_HASHES_LEMBRADOS:]
        self._ofertas.append(
            (assinatura, tokens, agora_ts))
        self._ofertas = [
            o for o in self._ofertas
            if agora_ts - o[2] <= COOLDOWN_MESMA_OFERTA_S
        ][-MAX_HASHES_LEMBRADOS:]
        self._ultima_oferta = agora_ts
        self._pendente = {
            "texto": analise["comando"]
            if tipo == "comando" else limpo,
            "hash": digest, "quando": agora_ts,
            "tipo": tipo, "analise": analise}
        self._aguardando_confirmacao = tipo == "comando"
        if tipo == "comando":
            return comando_copiado.texto_oferta(analise)
        palavras = len(limpo.split())
        return ("Vi que voce copiou um texto (%d palavras), "
                "Carlos. Quer que eu traduza, resuma, "
                "corrija ou explique? E so dizer 'traduz', "
                "'resume isso', 'corrige' ou 'explica "
                "isso' — ou 'ignora', que eu nao mexo em "
                "nada e fico quieto um tempo." % palavras)

    def reapresentar_comando(self, agora=None):
        """Pedido explicito "roda o que eu copiei":
        reapresenta o ultimo comando com a confirmacao
        (mesmo se a oferta foi ignorada/expirou).
        Devolve (analise, texto_oferta) ou (None, '')."""
        analise = self.ultimo_comando()
        if analise is None:
            return None, ""
        agora = agora or self.relogio()
        import comando_copiado
        # Confere de novo (pendrive pode ter saido/
        # entrado desde a copia).
        fresco = comando_copiado.analisar(
            analise["comando"],
            probe_dispositivo=self.probe_dispositivo)
        if fresco is not None:
            analise = fresco
            self._ultimo_comando["analise"] = fresco
        self._pendente = {
            "texto": analise["comando"], "hash": "",
            "quando": agora.timestamp(),
            "tipo": "comando", "analise": analise}
        self._aguardando_confirmacao = \
            analise["nivel"] != "recusado"
        return analise, comando_copiado.texto_oferta(
            analise)

    def aceitar(self, acao, chamador, agora=None):
        """Texto comum: executa a acao pedida com o
        cerebro injetado e consome o pendente. Comando
        nao entra aqui (quem chama explica/roda)."""
        if acao not in _ACOES_CLIP or not self.tem_pendente \
                or self.tipo_pendente != "texto":
            return None
        texto = self._pendente["texto"]
        self._pendente = None
        try:
            resposta = chamador(prompt_clipboard(acao, texto))
        except Exception:
            resposta = ""
        resposta = str(resposta or "").strip()
        if not resposta or resposta.startswith("Erro"):
            return ("Tentei %s o texto copiado, Senhor, mas "
                    "meu cerebro nao respondeu agora — o "
                    "texto continua na sua area de "
                    "transferencia, nada foi guardado aqui."
                    % acao)
        rotulos = {"traduzir": "Traducao",
                   "resumir": "Resumo",
                   "corrigir": "Texto corrigido",
                   "explicar": "Explicacao"}
        return "%s do que voce copiou:\n%s" % (
            rotulos[acao], resposta)


# ------------------------------------------------- comandos --
def reconhecer_comando(texto):
    """Comandos de chat da percepcao/clipboard. Devolve
    dict {tipo, ...} ou None. Aceite de clipboard so vira
    comando com oferta pendente (quem chama confere)."""
    t = _sem_acento(str(texto or "").strip().lower())
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip(" .!?")
    t = re.sub(r"\s+", " ", t)
    if not t:
        return None
    # Olhos da tela: interruptor proprio, distinto dos
    # olhos da webcam ("fecha os olhos" continua webcam).
    if ("olhos da tela" in t or "olhar minha tela" in t
            or "olhando minha tela" in t
            or "olha minha tela" in t
            or "percepcao de tela" in t
            or "percepcao da tela" in t
            or "olhos na area de trabalho" in t
            or "olhos da area de trabalho" in t
            or "olhando a area de trabalho" in t
            or "olhar a area de trabalho" in t
            or "olha a area de trabalho" in t
            or "fica olhando" in t
            or "para de olhar" in t):
        if any(p in t for p in ("fecha", "fechar", "desliga",
                                "para", "parar", "nao olha",
                                "nao olhar")):
            return {"tipo": "olhos_tela", "abertos": False}
        if any(p in t for p in ("abre", "abrir", "liga",
                                "volta", "pode olhar",
                                "pode olha", "fica olhando",
                                "olhando", "olhar", "olha")):
            return {"tipo": "olhos_tela", "abertos": True}
    # Clipboard inteligente: interruptor.
    if ("clipboard" in t or "area de transferencia" in t
            or "texto copiado" in t):
        if any(p in t for p in ("desliga", "desativ", "para",
                                "parar", "nao oferece",
                                "nao oferecer")):
            return {"tipo": "clipboard", "ligado": False}
        if any(p in t for p in ("liga", "ativ", "volta",
                                "pode oferecer")):
            return {"tipo": "clipboard", "ligado": True}
    # "O que voce ta vendo?" — pedido explicito de olhar.
    if t in ("o que voce ta vendo", "o que voce esta vendo",
             "o que voce ve", "o que ta vendo",
             "o que esta vendo", "o que voce ve na tela",
             "o que voce ta vendo na tela",
             "o que voce esta vendo na tela",
             "o que tem na minha tela",
             "o que esta na minha tela",
             "o que ta na minha tela",
             "olha minha tela", "olha a minha tela",
             "olha pra minha tela", "olha para minha tela",
             "ve minha tela", "ve a minha tela",
             "descreve minha tela", "descreve a tela",
             "me ajuda com essa tela",
             "me ajuda nessa tela",
             "o que eu to fazendo no pc",
             "o que estou fazendo no pc",
             "qual programa ta aberto",
             "qual programa esta aberto",
             "que programa ta em foco",
             "que janela ta aberta"):
        return {"tipo": "olhar_tela"}
    # Comando copiado (v7.2.9): "roda o que eu copiei",
    # sim/nao/ignora/pergunta — nucleo em
    # comando_copiado.py, sem cerebro.
    try:
        import comando_copiado as _cc
        pedido = _cc.reconhecer_chat(texto)
    except Exception:
        pedido = None
    if pedido:
        return {"tipo": "comando_copiado",
                "pedido": pedido}
    acao = reconhecer_aceite_clipboard(texto)
    if acao:
        return {"tipo": "aceite_clipboard", "acao": acao}
    return None
