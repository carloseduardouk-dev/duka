# upload_github.py — DUKA v7.34.5 (base v7.34.4)
# v7.34.5 (ordem do Senhor 22/12: repo virou
# duka e publico): 1) estado antigo
# carloseduardouk-dev/ultron migra sozinho pra
# .../duka (nao depende de redirect); 2) commit
# assina a versao REAL (o reserva v7.11.9 do
# _versao morreu) e versao menor/igual a ultima
# subida nao sobe — nunca reverter o repo;
# 3) varredura reforcada antes de QUALQUER
# upload: chave/token/senha + CPF + telefone +
# IP interno da casa/tailnet; IP interno sai
# trocado por 192.168.0.0 no que sobe (codigo
# local intacto), o resto achado para tudo e
# confessa na sala; 4) repo publico aprovado
# pelo Senhor sobe no diario so com varredura
# limpa; publico sem aprovacao segue parando.
# v7.8.9: User-Agent acompanha; lista branca
# (arquivos_do_pacote) ja inclui os modulos
# novos otimizacao_windows*.py (.py raiz).
# v7.8.7: User-Agent acompanha; lista branca ja
# inclui os scripts da raiz e os modulos novos
# (instancia_unica/instalacao_completa, .py).
# v7.8.6: lista branca (instalador_portatil)
# inclui instalar-ultron.sh/.bat/.ps1 da raiz;
# varredura cobre .bat/.ps1. User-Agent acompanha.
# upload diario/clique intactos.
# v7.8.4 (Senhor: "faz o ultron fazer o upload
# uma vez por dia ou eu clicar no upload e ele
# manda"): 1) upload AUTOMATICO 1x/dia, padrao
# LIGADO, depois das 9h quando acordado (nunca
# acorda do "dorme"); nao repete se ja subiu
# hoje nem se ja tentou hoje (falha so tenta de
# novo amanha, sem loop). Interruptor visivel
# na Inicio (cartao Upload GitHub) + comandos
# locais liga/desliga; estado (interruptor +
# datas) no github_upload_estado.json, fora do
# zip e preservado no update. Sem repo/token:
# zero rede e sem confessar repetido. 2) Clique
# no botao Upload GitHub da Inicio ENVIA (o
# clique e a confirmacao dele), mantendo todas
# as travas: varredura de segredo, lista branca,
# repo publico para pedindo confirmacao
# reforcada, sucesso so com commit+branch
# confirmados. Abrir o repo virou botao
# "Abrir repo" no mesmo cartao + comando "abre
# o github"/"abre o repositorio". Comando
# "upload github" continua pedindo o sim.
# v7.7.9: repo NOVO e VAZIO nao falhava por
# token nem por permissao: na API de Git Data,
# ler a branch de repo sem nenhum commit
# responde 409 "Git Repository is empty", e a
# v7.7.8 so plantava o primeiro arquivo se a
# resposta fosse 404 — entao confessava o 409
# cru e parava (visto no PC do Senhor). Agora
# 409 de repo vazio (na branch, num blob, na
# arvore ou no commit) planta um LEIA-ME curto
# pela Contents API, que cria o primeiro commit,
# e repete o envio inteiro uma vez; o pacote
# exato entra no commit seguinte e substitui o
# LEIA-ME curto. 409 por outro motivo nao planta
# nada: confessa a causa curta em portugues.
# v7.7.9 tambem (pedido do Senhor): com repo
# configurado, o botao GitHub da Inicio ABRE o
# repositorio no navegador padrao (URL montada
# so do dono/repo guardados e validados, sem
# token, sem rede do DUKA alem de abrir o
# navegador; abrir nao envia nada — enviar
# segue pelo comando "upload github" + sim).
# Sem repo configurado, o botao guia a
# configuracao um por vez, como antes.
# Pedido do Senhor: o cartao "Avisos" da Inicio
# vira "Upload GitHub" — enviar o codigo-fonte
# do DUKA pro GitHub dele, pra nao perder o
# projeto e baixar em outro PC.
# Desenho seguro e honesto:
# - So envia com o "sim" explicito dele na hora,
#   depois de mostrar repositorio, branch, nº de
#   arquivos e tamanho. Sem sim: zero rede.
# - Lista branca = a mesma do pacote limpo
#   (instalador_portatil.arquivos_do_pacote):
#   so codigo/material. Cofre, chave, token,
#   senha, memoria/galaxia, foto, Diario,
#   conversa, modelo de voz, estado local,
#   __pycache__/.pyc: fora por construcao.
# - Varredura de padrao de segredo antes do
#   envio; achou algo suspeito: para e confessa
#   (so o nome do arquivo), nao envia.
# - Token so no cofre local (segredo_conversa,
#   servico "github"; memoria so aponta, nunca
#   valor). Sem token/repositorio: confessa
#   curto e guia um por vez (colar token na
#   Conversa ja e interceptado/mascarado/
#   guardado/testado). Valor nunca ecoado.
# - Repositorio privado e o caminho orientado.
#   Se o configurado for publico, para antes de
#   enviar e pede confirmacao reforcada.
# - Sucesso so com confirmacao real do GitHub
#   (commit criado + branch atualizada); falha
#   confessa a causa curta. Diario so metadado.
# Envio pela API oficial do GitHub (Git Data:
# blobs -> arvore -> commit -> branch), arvore
# exata do pacote (arquivo removido aqui some
# de la no proximo upload). Transporte
# injetavel pros testes com fakes, sem rede.
# Sem Qt aqui.
import base64
import json
import os
import re
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "github_upload_estado.json"
BRANCH_PADRAO = "main"
TIMEOUT_S = 30
# Horario discreto do upload diario: a partir
# das 9h locais, quando o DUKA estiver
# acordado (se abrir as 20h e ainda nao subiu
# hoje, sobe entao; dormindo, nao acorda).
HORA_DIARIO = 9
_RE_DATA = re.compile(r"^\d{4}-\d{2}-\d{2}$")

_RE_REPO = re.compile(
    r"^([A-Za-z0-9][A-Za-z0-9-]{0,38})/"
    r"([A-Za-z0-9._-]{1,100})$")
# Padroes de segredo de verdade (alem dos do
# instalador portatil): token do Telegram,
# chave Google, JWT longo.
_RE_SEGREDO_EXTRA = re.compile(
    r"(\b\d{8,10}:[A-Za-z0-9_-]{30,}\b|"
    r"AIza[A-Za-z0-9_-]{30,}|"
    r"glpat-[A-Za-z0-9_-]{16,}|"
    r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\."
    r"[A-Za-z0-9_-]{10,})")
# v7.34.5: dado pessoal nao sobe pra repo
# publico — CPF formatado e telefone BR.
_RE_DADO_PESSOAL = re.compile(
    r"(\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|"
    r"\(\d{2}\)\s?9\d{4}-\d{4}|"
    r"\b\d{2}\s9\d{4}-\d{4}\b)")
# IP interno da casa (LAN) e da tailnet: nao
# bloqueia sozinho — sai trocado no upload.
_RE_IP_INTERNO = re.compile(
    r"\b192\.168\.(?!0\.0\b)\d{1,3}\.\d{1,3}\b|"
    r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b|\b172\.(?:1[6-9]|2\d|3[01])\."
    r"\d{1,3}\.\d{1,3}\b|\b100\.(?:6[4-9]|"
    r"[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\."
    r"\d{1,3}\b")
# Repo renomeado por ordem do Senhor (22/12):
# migra o estado guardado, sem depender do
# redirect do GitHub.
_REPO_RENOMEADO = {
    "carloseduardouk-dev/ultron":
        "carloseduardouk-dev/duka"}
# Publico aprovado pelo Senhor nessa ordem:
# diario pode subir pra ele, so com varredura
# limpa. Qualquer outro publico segue parando.
_REPO_PUBLICO_APROVADO = {
    "carloseduardouk-dev/duka"}


def _repo_atual(repo):
    return _REPO_RENOMEADO.get(
        str(repo or "").strip().lower(),
        str(repo or "").strip())


def _sanitizar_para_upload(conteudo):
    """Bytes que sobem: IP interno da casa/
    tailnet vira 192.168.0.0. So no upload —
    o codigo local do Senhor nao muda."""
    try:
        texto = conteudo.decode("utf-8")
    except Exception:
        return conteudo
    limpo = _RE_IP_INTERNO.sub("192.168.0.0", texto)
    return limpo.encode("utf-8") \
        if limpo != texto else conteudo


def _confessar_sala(texto, pasta=None):
    """Confissao na sala dos tres (best effort,
    sem segredo: so nome de arquivo/motivo)."""
    try:
        import sala_app as _sala_gh
        _sala_gh.acrescentar_resposta(
            texto, pasta_dados=pasta)
    except Exception:
        pass


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", sem).strip(" .!?")


# ------------------------------------------------- estado local --

def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    estado = {"repo": "", "branch": BRANCH_PADRAO,
              "ultimo_upload": None,
              # v7.8.4: diario nasce LIGADO (pedido
              # dele); arquivo antigo sem o campo
              # tambem le ligado. Datas ISO locais
              # do ultimo sucesso (qualquer caminho)
              # e da ultima tentativa automatica.
              "diario_ligado": True,
              "publico_aprovado": False,
              "ultimo_sucesso_data": "",
              "ultima_tentativa_diaria_data": ""}
    try:
        import persistencia as _persist
        dados = _persist.ler_json(
            _caminho_estado(pasta), None)
    except Exception:
        dados = None
    if isinstance(dados, dict):
        repo = _repo_atual(dados.get("repo") or "")
        if _RE_REPO.match(repo):
            estado["repo"] = repo
        if estado["repo"].lower() in \
                _REPO_PUBLICO_APROVADO:
            estado["publico_aprovado"] = True
        branch = str(dados.get("branch") or "")
        if re.fullmatch(r"[A-Za-z0-9._/-]{1,80}",
                        branch):
            estado["branch"] = branch
        if isinstance(dados.get("ultimo_upload"),
                      dict):
            estado["ultimo_upload"] = \
                dados["ultimo_upload"]
        if isinstance(dados.get("diario_ligado"),
                      bool):
            estado["diario_ligado"] = \
                dados["diario_ligado"]
        for campo in ("ultimo_sucesso_data",
                      "ultima_tentativa_diaria_data"):
            valor = str(dados.get(campo) or "")
            if _RE_DATA.match(valor):
                estado[campo] = valor
    return estado


def salvar_estado(estado, pasta=None):
    try:
        import persistencia as _persist
        return bool(_persist.gravar_json(
            _caminho_estado(pasta), estado,
            indent=1, modo=0o600))
    except Exception:
        return False


def definir_repo(repo, branch=None, pasta=None):
    """(ok, texto). So guarda dono/nome; token
    nunca passa por aqui."""
    repo = str(repo or "").strip().strip("/")
    repo = re.sub(
        r"^https://github\.com/", "", repo)
    repo = re.sub(r"\.git$", "", repo)
    repo = _repo_atual(repo)
    if not _RE_REPO.match(repo):
        return False, (
            "Repositório ilegível, Senhor. Me diz "
            "no formato dono/nome, ex.: 'configura "
            "github meuusuario/ultron'. Nada "
            "guardei.")
    estado = carregar_estado(pasta)
    estado["repo"] = repo
    if branch:
        estado["branch"] = str(branch)
    if not salvar_estado(estado, pasta):
        return False, ("Tropecei salvando o "
                       "repositório, Senhor.")
    return True, (
        "Repositório guardado, Senhor: %s "
        "(branch %s). Pra enviar: clica no "
        "botão Upload GitHub na Início, ou diz "
        "'upload github' que eu mostro tudo e "
        "peço seu sim antes. O upload diário "
        "automático está %s (1 vez por dia depois "
        "das %dh, se tiver token no cofre)."
        % (repo, estado["branch"],
           "ligado" if estado["diario_ligado"]
           else "desligado", HORA_DIARIO))


def texto_estado_curto(pasta=None):
    """Estado real pro cartao da Inicio (nunca
    inventado): ultimo upload + diario."""
    estado = carregar_estado(pasta)
    diario = ("diário ligado"
              if estado["diario_ligado"]
              else "diário desligado")
    ultimo = estado.get("ultimo_upload") or {}
    if ultimo.get("quando"):
        return "último upload: %s • %s" % (
            ultimo["quando"], diario)
    if estado["repo"]:
        return "nunca enviado • %s" % diario
    return "não configurado • %s" % diario


def diario_ligado(pasta=None):
    return bool(carregar_estado(pasta)
                ["diario_ligado"])


def texto_status_diario(pasta=None):
    estado = carregar_estado(pasta)
    if not estado["diario_ligado"]:
        return ("Upload diário desligado, Senhor. "
                "Clicar no botão Upload GitHub na "
                "Início envia na hora; 'upload "
                "github' mostra tudo e pede seu sim. "
                "Pra religar: 'liga o upload "
                "diário'.")
    texto = ("Upload diário ligado, Senhor: "
             "1 vez por dia depois das %dh, quando "
             "eu estiver acordado. Se já subiu "
             "hoje, não repito; se falhar, só tento "
             "amanhã. Pra desligar: 'desliga o "
             "upload diário'." % HORA_DIARIO)
    if not estado["repo"] or not tem_token(pasta):
        texto += (" Ainda falta configurar "
                  "repositório/token — sem isso eu "
                  "não tento rede.")
    return texto


def definir_diario(ligado, pasta=None):
    """(ok, texto, mudou). Persiste o interruptor
    no estado local (fora do zip, sobrevive a
    restart/update)."""
    estado = carregar_estado(pasta)
    ligado = bool(ligado)
    mudou = estado["diario_ligado"] != ligado
    estado["diario_ligado"] = ligado
    if not salvar_estado(estado, pasta):
        return False, ("Tropecei salvando o "
                       "interruptor do upload "
                       "diário, Senhor. Não juro "
                       "que mudou."), False
    if ligado:
        texto = ("Upload diário ligado, Senhor: "
                 "1 vez por dia depois das %dh, "
                 "quando eu estiver acordado. Se "
                 "já subiu hoje, não repito."
                 % HORA_DIARIO)
        if not estado["repo"] \
                or not tem_token(pasta):
            texto += (" Falta configurar "
                      "repositório/token — sem "
                      "isso, zero rede.")
    else:
        texto = ("Upload diário desligado, "
                 "Senhor. O clique no botão "
                 "Upload GitHub e o 'upload "
                 "github' + sim continuam "
                 "valendo.")
    if not mudou:
        texto = "Já estava assim, Senhor. " + texto
    return True, texto, mudou


def url_repo(pasta=None):
    """URL do repositorio configurado ou ''.
    Montada so do dono/repo guardados e
    validados pelo formato; token nunca entra
    na URL."""
    repo = carregar_estado(pasta)["repo"]
    if not repo or not _RE_REPO.match(repo):
        return ""
    return "https://github.com/%s" % repo


def abrir_repo(pasta=None, abridor=None):
    """Botao "Abrir repo" da Inicio / comando
    "abre o github" (v7.8.4; antes era o botao
    Upload): com repo configurado, abre ele no
    navegador padrao. Abrir nao envia nada e nao
    faz rede pelo DUKA. Sem repo:
    configurado=False e quem chama guia a
    configuracao um por vez. Abridor injetavel
    pros testes com fake."""
    url = url_repo(pasta)
    if not url:
        return {"ok": False, "configurado": False,
                "url": "",
                "texto": ("Upload GitHub ainda não "
                          "configurado, Senhor.")}
    try:
        if abridor is not None:
            abriu = bool(abridor(url))
        else:
            import webbrowser
            abriu = bool(webbrowser.open(url))
    except Exception:
        abriu = False
    if abriu:
        return {"ok": True, "configurado": True,
                "url": url,
                "texto": ("Abri seu repositório no "
                          "navegador, Senhor: %s. "
                          "Não enviei nada — pra "
                          "enviar, clica no botão "
                          "Upload GitHub na Início "
                          "ou diz 'upload github'."
                          % url)}
    return {"ok": False, "configurado": True,
            "url": url,
            "texto": ("Não consegui abrir o "
                      "navegador, Senhor. O "
                      "endereço é %s — não enviei "
                      "nada." % url)}


def tem_token(pasta=None):
    try:
        import segredo_conversa as _segredo
        return "github" in (
            _segredo.nomes_guardados(pasta) or [])
    except Exception:
        return False


# ---------------------------------------------------- preparar --

def arquivos_e_tamanho(pasta=None):
    import instalador_portatil as _inst
    relativos = _inst.arquivos_do_pacote(pasta)
    total = 0
    base = pasta or PASTA_ULTRON
    for rel in relativos:
        try:
            total += os.path.getsize(os.path.join(
                base, *rel.split("/")))
        except Exception:
            pass
    return relativos, total


def varrer_segredos(pasta=None, relativos=None):
    """Nome do primeiro arquivo suspeito ou ''.
    Mesma varredura do pacote limpo + extras."""
    import instalador_portatil as _inst
    base = pasta or PASTA_ULTRON
    if relativos is None:
        relativos, _total = arquivos_e_tamanho(base)
    try:
        _inst._conferir_sem_segredo(base, relativos)
    except Exception as exc:
        m = re.search(r"em (\S+);", str(exc))
        return m.group(1) if m else "arquivo"
    for rel in relativos:
        if not rel.lower().endswith(
                (".py", ".md", ".txt", ".sh", ".h",
                 ".ino", ".json", ".bat", ".ps1")):
            continue
        try:
            with open(os.path.join(
                    base, *rel.split("/")),
                    encoding="utf-8",
                    errors="replace") as f:
                conteudo = f.read()
        except Exception:
            return rel
        # v7.34.5: varre o que REALMENTE sobe
        # (IP interno ja trocado); segredo, CPF
        # ou telefone no conteudo final = para.
        conteudo = _RE_IP_INTERNO.sub(
            "192.168.0.0", conteudo)
        if _RE_SEGREDO_EXTRA.search(conteudo) \
                or _RE_DADO_PESSOAL.search(conteudo):
            return rel
    return ""


def preparar(pasta=None):
    """(texto, acao|None) do pedido de upload.
    Sem rede aqui: so confere local e pede o
    sim mostrando repo/branch/arquivos/tamanho.
    Sem repo/token: confessa e guia um por vez."""
    estado = carregar_estado(pasta)
    if not estado["repo"]:
        return ("Upload GitHub ainda não "
                "configurado, Senhor. Primeiro "
                "cria um repositório no "
                "GitHub (ex.: duka) e me diz "
                "'configura github seuusuario/"
                "duka'. Depois eu peço o token "
                "— um por vez, sem pressa."), None
    relativos, total = arquivos_e_tamanho(pasta)
    if "entalho.py" not in relativos \
            or len(relativos) < 8:
        return ("Não achei meu código completo "
                "aqui, Senhor. Não envio nada."), None
    suspeito = varrer_segredos(pasta, relativos)
    if suspeito:
        return ("Parei antes de enviar, Senhor: "
                "achei algo com cara de segredo "
                "em %s. Não subi nada. Tira isso "
                "do arquivo e pede de novo."
                % suspeito), None
    if not tem_token(pasta):
        return ("Falta o token do GitHub, Senhor. "
                "Cria um token no GitHub com "
                "permissão de conteúdo do "
                "repositório %s e cola aqui na "
                "Conversa: eu guardo mascarado no "
                "cofre e testo na hora, sem ecoar "
                "o valor. Depois diz 'upload "
                "github' de novo."
                % estado["repo"]), None
    mb = total / 1048576.0
    return ("Posso enviar meu código-fonte pro "
            "GitHub, Senhor?\n"
            "• Repositório: %s (branch %s)\n"
            "• %d arquivos, %.1f MB — só código e "
            "material do pacote limpo; cofre, "
            "chave, memória, foto e dado pessoal "
            "ficam fora, e já varri padrão de "
            "segredo.\n"
            "• Varredura reforçada antes de "
            "subir: segredo, CPF, telefone e IP "
            "interno da casa não sobem (IP sai "
            "trocado). Achou algo: paro e "
            "confesso na sala.\n"
            "Diz 'sim' que eu envio; sem sim, "
            "zero rede. (O clique no botão da "
            "Início também envia; o diário "
            "automático é 1 vez por dia.)"
            % (estado["repo"], estado["branch"],
               len(relativos), mb)), {
        "tipo": "upload_github",
        "precisa_confirmar": True,
        "repo": estado["repo"],
        "branch": estado["branch"],
        "arquivos": len(relativos)}


def preparar_clique(pasta=None):
    """Clique no botao Upload GitHub (v7.8.4): o
    clique e a confirmacao dele. Sem rede aqui:
    confere repo/token/codigo/varredura de
    segredo (mesma preparacao do comando). Se
    estiver tudo certo, enviar=True e quem chama
    roda enviar(confirmado=True) em thread — repo
    publico ainda para la pedindo confirmacao
    reforcada. Se faltar algo, texto guia um por
    vez e nada e enviado."""
    texto, acao = preparar(pasta)
    if not acao:
        return {"enviar": False, "texto": texto}
    return {"enviar": True,
            "repo": acao.get("repo") or "",
            "branch": acao.get("branch") or "",
            "arquivos": acao.get("arquivos") or 0,
            "texto": ("Com seu clique, Senhor. "
                      "Enviando pro GitHub e "
                      "conferindo…")}


# ------------------------------------------------------ enviar --

def _transporte_real(metodo, url, cabecalhos,
                     corpo, timeout):
    dados = None
    cabecalhos = dict(cabecalhos or {})
    if corpo is not None:
        dados = json.dumps(corpo).encode("utf-8")
        cabecalhos["Content-Type"] = \
            "application/json"
    req = urllib.request.Request(
        url, data=dados, headers=cabecalhos,
        method=metodo)
    try:
        with urllib.request.urlopen(
                req, timeout=timeout) as resp:
            bruto = resp.read()
            return int(resp.status), (
                json.loads(bruto.decode("utf-8"))
                if bruto else {})
    except urllib.error.HTTPError as exc:
        try:
            bruto = exc.read()
            dados_resp = json.loads(
                bruto.decode("utf-8")) if bruto \
                else {}
        except Exception:
            dados_resp = {}
        return int(exc.code), dados_resp
    except Exception:
        return 0, {}


def _mensagem_api(dados):
    if isinstance(dados, dict):
        return str(dados.get("message") or "") \
            .lower()
    return ""


def _repo_vazio(status, dados):
    """409 'Git Repository is empty': repo sem
    nenhum commit. E o unico 409 que inicializa;
    409 com outra mensagem e conflito de verdade
    e nao planta arquivo nenhum."""
    return status == 409 and "empty" in \
        _mensagem_api(dados)


def _causa(status, dados=None):
    mensagem = _mensagem_api(dados)
    if status == 0:
        return "sem rede ou GitHub fora do ar"
    if status in (401, 403):
        return ("token recusado ou sem permissão "
                "de escrita nesse repositório")
    if status == 404:
        return ("repositório não encontrado com "
                "esse token")
    if status == 409:
        if "empty" in mensagem:
            return ("o repositório está vazio e o "
                    "GitHub recusou a operação de "
                    "Git (409)")
        if "already exists" in mensagem:
            return ("a branch já existe no GitHub "
                    "(conflito 409)")
        if "fast forward" in mensagem \
                or "fast-forward" in mensagem:
            return ("a branch mudou no GitHub e o "
                    "envio não é avanço direto "
                    "(conflito 409)")
        return ("conflito no GitHub (409), sem "
                "causa legível na resposta")
    if status == 422:
        if "already exists" in mensagem:
            return ("arquivo ou branch já existe "
                    "no GitHub (422)")
        return "o GitHub recusou o envio (422)"
    return "o GitHub respondeu %d" % status


def enviar(pasta=None, confirmado=False,
           confirmado_publico=False,
           transporte=None, token=None, agora=None):
    """Envia de verdade. So com confirmado=True
    (o sim dele). Devolve dict {ok, texto,
    commit, repo, arquivos, precisa_publico}.
    Sucesso so com commit + branch atualizada
    confirmados pelo GitHub."""
    if not confirmado:
        return {"ok": False,
                "texto": ("Sem seu sim eu não "
                          "envio nada, Senhor.")}
    estado = carregar_estado(pasta)
    repo = estado["repo"]
    branch = estado["branch"]
    if not repo:
        return {"ok": False,
                "texto": ("Sem repositório "
                          "configurado, Senhor. "
                          "Não enviei nada.")}
    if token is None:
        try:
            import segredo_conversa as _segredo
            token = _segredo.obter_valor_guardado(
                "github", pasta)
        except Exception:
            token = ""
    if not token:
        return {"ok": False,
                "texto": ("Sem token do GitHub no "
                          "cofre, Senhor. Não "
                          "enviei nada.")}
    relativos, _total = arquivos_e_tamanho(pasta)
    suspeito = varrer_segredos(pasta, relativos)
    if suspeito:
        _confessar_sala(
            "Upload GitHub parado, Senhor: "
            "varredura achou algo com cara de "
            "segredo/dado pessoal em %s. Não "
            "subi nada pro repo público."
            % suspeito, pasta)
        return {"ok": False,
                "texto": ("Parei antes de enviar, "
                          "Senhor: algo com cara "
                          "de segredo em %s. Não "
                          "subi nada." % suspeito)}
    # v7.34.5: versao real ou nada; menor/igual
    # a ultima subida nao sobe (nunca reverter).
    try:
        import instalador_portatil as _inst_v
        versao_atual = _inst_v._versao(
            pasta or PASTA_ULTRON)
    except Exception:
        versao_atual = ""
    def _tupla(v):
        m = re.fullmatch(
            r"v(\d+)\.(\d+)(?:\.(\d+))?",
            str(v or ""))
        return tuple(int(x or 0)
                     for x in m.groups()) if m \
            else None
    if not _tupla(versao_atual):
        _confessar_sala(
            "Upload GitHub parado, Senhor: não "
            "li minha versão real no cabeçalho. "
            "Não subo assinando versão velha.",
            pasta)
        return {"ok": False,
                "texto": ("Parei antes de enviar, "
                          "Senhor: não li minha "
                          "versão real. Não subo "
                          "assinando versão velha.")}
    ultima = _tupla((estado.get("ultimo_upload")
                     or {}).get("versao"))
    if ultima and _tupla(versao_atual) <= ultima:
        return {"ok": False,
                "texto": ("Não subo, Senhor: minha "
                          "versão %s não é maior "
                          "que a última que já "
                          "subiu. Repo não anda "
                          "pra trás." % versao_atual)}
    chamar = transporte or _transporte_real
    cabecalhos = {
        "Authorization": "Bearer " + token,
        "Accept": "application/vnd.github+json",
        "User-Agent": "DUKA/" + versao_atual,
    }
    base_api = "https://api.github.com/repos/%s" \
        % repo

    def _chamar(metodo, caminho, corpo=None):
        return chamar(metodo, base_api + caminho,
                      cabecalhos, corpo, TIMEOUT_S)

    # 1) Repositorio existe? E publico?
    status, dados = _chamar("GET", "")
    if status != 200:
        return {"ok": False,
                "texto": ("Não enviei, Senhor: %s."
                          % _causa(status, dados))}
    if not dados.get("private") \
            and not confirmado_publico \
            and not estado.get("publico_aprovado"):
        return {"ok": False,
                "precisa_publico": True,
                "texto": (
                    "Parei antes de enviar, "
                    "Senhor: o repositório %s é "
                    "PÚBLICO — qualquer um veria "
                    "meu código. Se quer "
                    "enviar assim mesmo, diz 'sim' "
                    "de novo que eu envio sabendo "
                    "disso." % repo)}
    branch_padrao = str(
        dados.get("default_branch") or branch)
    # Repo vazio (409 "Git Repository is empty"
    # em qualquer passo de Git Data): planta o
    # primeiro arquivo pela Contents API e repete
    # o envio uma vez. inicializou lembra pra
    # confessar honesto se algo falhar depois.
    inicializou = False

    def _inicializar():
        """(ok, texto_erro). Planta LEIA-ME curto
        na branch pedida; se ela ainda nao existe
        num repo vazio (404/422) e difere da branch
        padrao do repo, planta na padrao — o envio
        repetido cria a branch pedida ja com o
        pacote inteiro."""
        nonlocal inicializou
        tentativas = [branch]
        if branch_padrao != branch:
            tentativas.append(branch_padrao)
        status_p, dados_p = 0, {}
        for alvo in tentativas:
            status_p, dados_p = _plantar_leia_me(
                _chamar, alvo)
            if status_p in (200, 201):
                inicializou = True
                return True, ""
            if status_p == 422 and "already exists" \
                    in _mensagem_api(dados_p):
                # Alguem plantou no meio: repo nao
                # esta mais vazio, repetir resolve.
                inicializou = True
                return True, ""
            if status_p not in (404, 422):
                break
        return False, (
            "Não enviei, Senhor: o repositório "
            "está vazio e não consegui plantar o "
            "primeiro arquivo pra inicializar "
            "(%s). Confere se o token tem permissão "
            "de escrita nele e pede de novo."
            % _causa(status_p, dados_p))

    def _falha(prefixo, status_f, dados_f):
        nota = ""
        if inicializou:
            nota = (" Só plantei o primeiro arquivo "
                    "pra inicializar o repositório; "
                    "o pacote não foi commitado.")
        return {"ok": False,
                "texto": ("%s, Senhor: %s.%s"
                          % (prefixo,
                             _causa(status_f, dados_f),
                             nota))}

    # 2) a 5) numa tentativa; repo vazio repete
    # uma vez depois de inicializar.
    for _tentativa in (1, 2):
        # 2) Branch atual (pai do commit), se
        # houver. 404 = branch nova num repo que
        # ja tem commit: nao planta nada, o passo
        # 5 cria a branch. 409 vazio = inicializa.
        status, ref = _chamar(
            "GET", "/git/ref/heads/%s" % branch)
        pai = ""
        if status == 200:
            pai = ((ref.get("object") or {})
                   .get("sha") or "")
        elif status == 404:
            pai = ""
        elif _repo_vazio(status, ref) \
                and not inicializou:
            ok_ini, texto_ini = _inicializar()
            if not ok_ini:
                return {"ok": False,
                        "texto": texto_ini}
            continue
        else:
            return _falha("Não enviei", status, ref)
        # 3) Blobs (um por arquivo, base64).
        base = pasta or PASTA_ULTRON
        arvore = []
        vazio_no_meio = False
        for rel in relativos:
            try:
                with open(os.path.join(
                        base, *rel.split("/")),
                        "rb") as f:
                    conteudo = f.read()
            except Exception:
                nota = ""
                if inicializou:
                    nota = (" Só plantei o primeiro "
                            "arquivo pra inicializar; "
                            "o pacote não foi "
                            "commitado.")
                return {"ok": False,
                        "texto": ("Parei no meio, "
                                  "Senhor: não li %s."
                                  "%s" % (rel, nota))}
            conteudo = _sanitizar_para_upload(
                conteudo)
            status, blob = _chamar(
                "POST", "/git/blobs",
                {"content": base64.b64encode(
                    conteudo).decode("ascii"),
                 "encoding": "base64"})
            if _repo_vazio(status, blob) \
                    and not inicializou:
                vazio_no_meio = True
                break
            if status not in (200, 201) \
                    or not blob.get("sha"):
                return _falha("Parei no meio",
                              status, blob)
            arvore.append({
                "path": rel, "mode": "100644",
                "type": "blob", "sha": blob["sha"]})
        if vazio_no_meio:
            ok_ini, texto_ini = _inicializar()
            if not ok_ini:
                return {"ok": False,
                        "texto": texto_ini}
            continue
        # 4) Arvore exata do pacote + commit.
        status, arvore_resp = _chamar(
            "POST", "/git/trees", {"tree": arvore})
        if _repo_vazio(status, arvore_resp) \
                and not inicializou:
            ok_ini, texto_ini = _inicializar()
            if not ok_ini:
                return {"ok": False,
                        "texto": texto_ini}
            continue
        if status not in (200, 201) \
                or not arvore_resp.get("sha"):
            return _falha("Parei no meio", status,
                          arvore_resp)
        mensagem = "DUKA %s — upload pelo DUKA" \
            % versao_atual
        corpo_commit = {"message": mensagem,
                        "tree": arvore_resp["sha"]}
        if pai:
            corpo_commit["parents"] = [pai]
        status, commit = _chamar(
            "POST", "/git/commits", corpo_commit)
        if _repo_vazio(status, commit) \
                and not inicializou:
            ok_ini, texto_ini = _inicializar()
            if not ok_ini:
                return {"ok": False,
                        "texto": texto_ini}
            continue
        if status not in (200, 201) \
                or not commit.get("sha"):
            return _falha("Parei no meio", status,
                          commit)
        # 5) Branch aponta pro commit novo.
        if pai:
            status, resp = _chamar(
                "PATCH",
                "/git/refs/heads/%s" % branch,
                {"sha": commit["sha"],
                 "force": False})
        else:
            status, resp = _chamar(
                "POST", "/git/refs",
                {"ref": "refs/heads/%s" % branch,
                 "sha": commit["sha"]})
        if status not in (200, 201):
            return {"ok": False,
                    "texto": ("O commit foi criado "
                              "mas a branch não "
                              "atualizou, Senhor: "
                              "%s. Não juro que "
                              "subiu."
                              % _causa(status, resp))}
        momento = agora or datetime.now()
        quando = momento.strftime("%d/%m %H:%M")
        # Sucesso de QUALQUER caminho (clique, sim
        # ou diario) marca o dia: o diario nao
        # repete hoje.
        estado["ultimo_sucesso_data"] = \
            momento.strftime("%Y-%m-%d")
        estado["ultimo_upload"] = {
            "quando": quando,
            "commit": commit["sha"][:12],
            "arquivos": len(relativos),
            "versao": versao_atual,
            "repo": repo, "branch": branch}
        salvar_estado(estado, pasta)
        nota_vazio = ""
        if inicializou:
            nota_vazio = (" O repositório estava "
                          "vazio: plantei o primeiro "
                          "arquivo e o pacote entrou "
                          "no commit seguinte.")
        return {"ok": True,
                "commit": commit["sha"],
                "repo": repo, "branch": branch,
                "arquivos": len(relativos),
                "inicializou_repo_vazio": inicializou,
                "texto": (
                    "Subiu pro GitHub, Senhor: %s "
                    "(branch %s), %d arquivos, "
                    "commit %s.%s Confira lá: "
                    "https://github.com/%s"
                    % (repo, branch, len(relativos),
                       commit["sha"][:12],
                       nota_vazio, repo))}
    # Segunda tentativa tambem bateu em repo
    # vazio mesmo apos plantar: confessa, sem
    # fingir sucesso.
    return {"ok": False,
            "texto": ("Não enviei o pacote, Senhor: "
                      "plantei o primeiro arquivo, "
                      "mas o GitHub continua dizendo "
                      "que o repositório está vazio "
                      "(409). Confere o repositório "
                      "e pede de novo.")}


def _plantar_leia_me(chamar, branch):
    """Primeiro commit de repo vazio pela
    Contents API. LEIA-ME curto de proposito: o
    LEIA-ME de verdade e grande e entra, exato,
    na arvore do commit seguinte."""
    conteudo = (
        "# DUKA\n\n"
        "Repositório inicializado pelo DUKA; o "
        "código-fonte entra no próximo commit.\n"
    ).encode("utf-8")
    return chamar(
        "PUT", "/contents/LEIA-ME.md",
        {"message": "DUKA — primeiro arquivo "
                    "(inicializa repositório vazio)",
         "content": base64.b64encode(
             conteudo).decode("ascii"),
         "branch": branch})


# ------------------------------------------- diario automatico --

def deve_enviar_diario(pasta=None, agora=None,
                       dormindo=False):
    """(deve, motivo). Sem rede: so estado local
    + relogio. Motivos: desligado, dormindo,
    sem_repo, sem_token, cedo, ja_subiu_hoje,
    ja_tentou_hoje, pronto."""
    estado = carregar_estado(pasta)
    if not estado["diario_ligado"]:
        return False, "desligado"
    if dormindo:
        # Nunca acorda do "dorme" pra subir codigo.
        return False, "dormindo"
    if not estado["repo"]:
        return False, "sem_repo"
    if not tem_token(pasta):
        return False, "sem_token"
    momento = agora or datetime.now()
    if momento.hour < HORA_DIARIO:
        return False, "cedo"
    hoje = momento.strftime("%Y-%m-%d")
    if estado["ultimo_sucesso_data"] == hoje:
        return False, "ja_subiu_hoje"
    if estado["ultima_tentativa_diaria_data"] \
            == hoje:
        return False, "ja_tentou_hoje"
    return True, "pronto"


def tentar_diario(pasta=None, agora=None,
                  dormindo=False, transporte=None,
                  token=None):
    """Uma tentativa automatica por dia, no
    maximo. Nao devendo: tentou=False, texto
    vazio, zero rede, zero confissao repetida.
    Devendo: marca a tentativa de hoje ANTES de
    enviar (falha nao vira loop; proxima so
    amanha) e envia com todas as travas — repo
    publico NAO sobe automatico, confessa curto.
    Sucesso so com commit+branch confirmados."""
    momento = agora or datetime.now()
    deve, motivo = deve_enviar_diario(
        pasta, agora=momento, dormindo=dormindo)
    if not deve:
        return {"tentou": False, "ok": False,
                "motivo": motivo, "texto": ""}
    estado = carregar_estado(pasta)
    estado["ultima_tentativa_diaria_data"] = \
        momento.strftime("%Y-%m-%d")
    salvar_estado(estado, pasta)
    resultado = enviar(
        pasta=pasta, confirmado=True,
        confirmado_publico=False,
        transporte=transporte, token=token,
        agora=momento)
    if resultado.get("precisa_publico"):
        _confessar_sala(
            "Upload diário parado, Senhor: "
            "repositório público sem tua "
            "aprovação registrada. Não subi "
            "nada.", pasta)
        return {"tentou": True, "ok": False,
                "precisa_publico": True,
                "texto": (
                    "Upload diário parado, "
                    "Senhor: o repositório é "
                    "PÚBLICO sem tua aprovação "
                    "registrada e eu não subo "
                    "automático assim. Não "
                    "enviei nada. Diz 'upload "
                    "github' e confirma reforçado "
                    "se for de propósito.")}
    if resultado.get("ok"):
        return {"tentou": True, "ok": True,
                "commit": resultado.get("commit"),
                "repo": resultado.get("repo"),
                "branch": resultado.get("branch"),
                "arquivos": resultado.get(
                    "arquivos"),
                "texto": (
                    "Upload diário feito, Senhor: "
                    "%s, %d arquivos, commit %s."
                    % (resultado.get("repo"),
                       resultado.get("arquivos")
                       or 0,
                       str(resultado.get("commit")
                           or "")[:12]))}
    return {"tentou": True, "ok": False,
            "texto": resultado.get("texto") or (
                "Upload diário não subiu, "
                "Senhor. Tento de novo amanhã.")}


# ---------------------------------------------------- comandos --

_RE_UPLOAD = re.compile(
    r"^(?:upload|uplod|upoload) (?:pro |para o |"
    r"no )?github$|"
    r"^(?:sobe|subir|manda|mandar|envia|enviar|"
    r"salva|salvar) (?:o )?(?:codigo|codigo fonte|"
    r"duka|ultron|projeto)? ?(?:pro|para o|no) github$|"
    r"^github upload$|^backup (?:no|pro) github$")
_RE_ABRIR_REPO = re.compile(
    r"^(?:abre|abrir|abra|mostra|mostrar) "
    r"(?:o |meu |seu )?(?:github|repositorio"
    r"(?: do github)?|repo)$")
# Diario automatico: objeto sempre upload +
# diario/automatico/todo dia (ancorado: conversa
# comum e negacao nao viram comando).
_OBJ_DIARIO = (
    r"(?:upload|uplod|upoload) "
    r"(?:(?:diario|diaro|automatico|automatco|"
    r"todo dia|diariamente)(?: do github| pro "
    r"github| github)?|github (?:diario|"
    r"automatico|todo dia)|do github (?:diario|"
    r"automatico|todo dia))")
_RE_DIARIO_LIGA = re.compile(
    r"^(?:pode |quero )?(?:liga|ligar|ligue|"
    r"ligua|ativa|ativar|ative) (?:o )?"
    + _OBJ_DIARIO
    + r"(?: todo dia)?(?: por favor| pra mim)?$")
_RE_DIARIO_DESLIGA = re.compile(
    r"^(?:pode |quero )?(?:desliga|desligar|"
    r"desligue|deslgia|desativa|desativar|para|"
    r"parar|cancela|cancelar) (?:o )?"
    + _OBJ_DIARIO
    + r"(?: todo dia)?(?: por favor| pra mim)?$")
_RE_DIARIO_STATUS = re.compile(
    r"^(?:status do |como (?:ta|esta) o )?"
    + _OBJ_DIARIO
    + r"(?: (?:ta|esta) ligado)?$|^o "
    + _OBJ_DIARIO + r" (?:ta|esta) ligado\??$")
_RE_CONFIG = re.compile(
    r"^(?:configura|configurar|define|guarda) "
    r"(?:o )?(?:repositorio )?(?:do )?github:? "
    r"(\S+)$|^repositorio github:? (\S+)$")


def reconhecer(texto):
    """Pedido de upload/config ou None. Ancorado:
    'manda mensagem pro fulano' nao rouba."""
    bruto = str(texto or "").strip()
    if not bruto:
        return None
    t = _norm(bruto)
    t = re.sub(r"^(ei |oi )?((duka|ultron|jarvis) )+", "", t)
    t = t.replace("git hub", "github") \
         .replace("guithub", "github") \
         .replace("githb", "github")
    if _RE_DIARIO_LIGA.match(t):
        return {"tipo": "upload_github_diario",
                "ligado": True}
    if _RE_DIARIO_DESLIGA.match(t):
        return {"tipo": "upload_github_diario",
                "ligado": False}
    if _RE_ABRIR_REPO.match(t):
        return {"tipo": "upload_github_abrir"}
    if _RE_DIARIO_STATUS.match(t):
        return {"tipo": "upload_github_diario_status"}
    if _RE_UPLOAD.match(t):
        return {"tipo": "upload_github_pedido"}
    m = _RE_CONFIG.match(t)
    if m:
        return {"tipo": "upload_github_config",
                "repo": m.group(1) or m.group(2)}
    return None


def executar(pedido, pasta=None, abridor=None):
    pedido = pedido or {}
    tipo = pedido.get("tipo")
    if tipo == "upload_github_pedido":
        return preparar(pasta)
    if tipo == "upload_github_diario":
        ok, texto, mudou = definir_diario(
            bool(pedido.get("ligado")), pasta)
        return texto, {
            "tipo": "upload_github_diario",
            "ligado": bool(pedido.get("ligado")),
            "mudou": mudou and ok,
            "diario": ("Upload diario automatico "
                       "%s pelo Senhor"
                       % ("ligado"
                          if pedido.get("ligado")
                          else "desligado"))
            if mudou and ok else None}
    if tipo == "upload_github_diario_status":
        return texto_status_diario(pasta), {
            "tipo": "upload_github_diario",
            "ligado": diario_ligado(pasta),
            "mudou": False, "diario": None}
    if tipo == "upload_github_abrir":
        resultado = abrir_repo(pasta, abridor)
        acao = {"tipo": "upload_github_abrir",
                "diario": None}
        if resultado.get("ok"):
            acao["diario"] = (
                "Senhor abriu o repositorio do "
                "GitHub no navegador (nada "
                "enviado)")
        return resultado.get("texto") or "", acao
    if tipo == "upload_github_config":
        ok, texto = definir_repo(
            pedido.get("repo"), pasta=pasta)
        acao = None
        if ok:
            acao = {"tipo": "upload_github_config",
                    "diario": texto}
        return texto, acao
    return None
