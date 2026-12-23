# cameras_comodos.py — Ultron v7.19.5
# v7.19.5 (print 06:39): foto da sala guarda a
# assinatura do corpo da pessoa sem nome (YOLO,
# leituras sustentadas) na pendencia; reply com
# nome ('Mãe') registra amostra daquela camera.
# Corpo conhecido/dono daquela camera, repetido e
# forte, ganha nome sem foto. Fila de episodios:
# duas fotos seguidas nao se misturam.
# v7.19.3 (print 06:28): pessoa sem nome na sala/
# outro comodo manda a FOTO sustentada pro Telegram
# pareado perguntando se e o Senhor; resposta fecha
# a pendencia do comodo. Nome confirmado segue so
# texto. Snapshot salvo local 600, 1x por episodio.
# Ordem do Senhor (18/12 06:18): testes de
# reconhecimento tambem na sala e nas possiveis
# cameras futuras.
#
# Desenho:
# - Quarto = olhos do PC (webcam local, fluxo que
#   ja existe; aqui so entra no mapa).
# - Sala = camera da casa no assistente da casa
#   (a que nao e os Olhos do Ultron).
# - Futura = qualquer camera.* nova no assistente:
#   o comodo sai do nome/area (entrada, cozinha,
#   varanda...) ou o Senhor registra por comando;
#   sem comodo conhecido ela fica listada como
#   "sem comodo" e NAO e vigiada ate ele dizer onde
#   fica. Nada de adivinhar comodo de camera alheia.
# - Reconhecimento igual ao quarto: YOLO leve diz
#   O QUE (pessoa/animal/objeto), rosto local diz
#   QUEM so com certeza alta repetida (4 leituras
#   distintas). Pessoa sem nome so apos sustentada.
# - Snapshot so da casa local; analise em memoria.
#   Pessoa sem nome: 1 foto local 600 pro Telegram
#   pareado confirmar. Token nunca em texto.
# - Vigia leve: 1 leitura por comodo a cada ~20 s
#   (escalonado), degrada com PC pesado via
#   predicado do Modo Vivo; "dorme" pausa. Aviso
#   1x por episodio, nome so confirmado.
import json
import os
import re
import threading
import time
import unicodedata
import urllib.parse
import urllib.request

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_REGISTRO = "cameras_comodos.json"
INTERVALO_VIGIA_S = 20.0
LEITURAS_CONFIRMA = 4
INTERVALO_LEITURA_S = 1.05

# Comodos conhecidos (chave -> rotulo falado).
COMODOS = {
    "quarto": "quarto",
    "sala": "sala",
    "entrada": "entrada",
    "cozinha": "cozinha",
    "varanda": "varanda",
    "garagem": "garagem",
    "quintal": "quintal",
    "corredor": "corredor",
    "escritorio": "escritório",
    "area": "área",
    "portao": "portão",
}
# Palavras que denunciam o comodo no nome da camera.
_PISTAS = (
    ("entrada", ("entrada", "porta da frente",
                 "hall")),
    ("cozinha", ("cozinha",)),
    ("varanda", ("varanda", "sacada")),
    ("garagem", ("garagem",)),
    ("quintal", ("quintal", "fundos", "jardim")),
    ("corredor", ("corredor",)),
    ("escritorio", ("escritorio", "office")),
    ("portao", ("portao", "rua", "frente")),
    ("quarto", ("quarto", "olhos do ultron")),
    ("sala", ("sala", "estar", "camera da casa",
              "motioneye", "motion eye")),
)


def _sem_acento(texto):
    texto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in texto
        if not unicodedata.combining(c)).lower()


def _normalizar(texto):
    return " ".join(
        _sem_acento(texto).split()).strip(" .!?")


def rotulo_comodo(comodo):
    return COMODOS.get(comodo, comodo or "sem cômodo")


def comodo_da_camera(nome, entity_id="", area=""):
    """Comodo pelo nome/area/entidade, ou '' se nao
    da pra saber sem chutar."""
    blob = _normalizar("%s %s %s" % (
        nome, entity_id.replace("_", " "), area))
    if "olhos do ultron" in blob:
        return "quarto"
    for comodo, pistas in _PISTAS:
        for pista in pistas:
            if pista in blob:
                return comodo
    return ""


# ------------------------------------------------ registro --
def _caminho_registro(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_REGISTRO)


def carregar_registro(pasta=None):
    """{entity_id: comodo} dito pelo Senhor."""
    try:
        with open(_caminho_registro(pasta),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            return {str(k): str(v) for k, v in
                    bruto.items()
                    if str(v) in COMODOS}
    except Exception:
        pass
    return {}


def registrar_comodo(entity_id, comodo, pasta=None):
    if comodo not in COMODOS or not entity_id:
        return False
    registro = carregar_registro(pasta)
    registro[str(entity_id)] = comodo
    try:
        import persistencia as _per
        return bool(_per.gravar_json(
            _caminho_registro(pasta), registro))
    except Exception:
        try:
            with open(_caminho_registro(pasta), "w",
                      encoding="utf-8") as f:
                json.dump(registro, f,
                          ensure_ascii=False)
            return True
        except Exception:
            return False


def _nome_limpo(nome, entity_id=""):
    """Nome falavel da camera: URL/IP/entity_id
    nunca vira nome (teste completo 18/12 vazou
    '[endereco interno oculto]' na lista)."""
    nome = str(nome or "").strip()
    if (not nome or nome == entity_id
            or nome.startswith("camera.")
            or "://" in nome
            or re.search(r"\b(?:\d{1,3}\.){3}"
                         r"\d{1,3}\b", nome)):
        return "câmera sem nome"
    return nome


def mapear_cameras(estados, pasta=None, locais=None):
    """Estados do assistente -> lista de cameras com
    comodo. Registro do Senhor manda; depois area
    local; depois pista no nome. Camera da casa sem
    pista e a unica fora os olhos = sala (a que ja
    existe hoje). Sem comodo: fica ''."""
    registro = carregar_registro(pasta)
    locais = locais or {}
    cameras = []
    for item in estados or []:
        if not isinstance(item, dict):
            continue
        eid = str(item.get("entity_id") or "")
        if not eid.startswith("camera."):
            continue
        attrs = item.get("attributes") or {}
        local = locais.get(eid) or {}
        nome = _nome_limpo(
            local.get("nome")
            or attrs.get("friendly_name") or eid, eid)
        area = str(local.get("area") or "")
        comodo = registro.get(eid) or \
            comodo_da_camera(nome, eid, area)
        cameras.append({
            "entity_id": eid, "nome": nome,
            "comodo": comodo,
            "estado": str(item.get("state") or ""),
            "olhos": comodo == "quarto" and
            "olhos" in _normalizar(nome + eid),
        })
    fora_olhos = [c for c in cameras
                  if not c["olhos"]]
    if len(fora_olhos) == 1 and \
            not fora_olhos[0]["comodo"]:
        fora_olhos[0]["comodo"] = "sala"
    cameras.sort(key=lambda c: (
        c["comodo"] or "zz", c["nome"].lower()))
    return cameras


def descobrir_cameras(pasta=None, cliente=None,
                      transporte=None):
    """(cameras, erro). So leitura do assistente."""
    try:
        import casa_ha as _ha
        cliente = cliente or _ha.ClienteHA(
            pasta=pasta, transporte=transporte)
        if not cliente.token:
            return [], "sem token da casa"
        ok, estados = cliente.estados()
        if not ok:
            return [], "casa nao respondeu"
        locais = _ha.carregar_entidades_locais(pasta)
        return mapear_cameras(estados, pasta,
                              locais), ""
    except Exception as exc:
        return [], type(exc).__name__


# ------------------------------------------------ snapshot --
def buscar_snapshot(entity_id, pasta=None,
                    cliente=None, abrir=None,
                    timeout=8):
    """JPEG da camera pelo assistente local, em
    memoria. (bytes|None, erro). Token so no
    cabecalho, nunca devolvido."""
    try:
        import casa_ha as _ha
        cliente = cliente or _ha.ClienteHA(pasta=pasta)
        if not cliente.token or not cliente.url:
            return None, "sem token da casa"
        if not _ha._host_local(cliente.host):
            return None, "casa fora da rede local"
        caminho = "/api/camera_proxy/" + \
            urllib.parse.quote(str(entity_id),
                               safe="._-")
        req = urllib.request.Request(
            cliente.url + caminho, method="GET",
            headers={"Authorization":
                     "Bearer " + cliente.token})
        abrir = abrir or urllib.request.urlopen
        with abrir(req, timeout=timeout) as resp:
            dados = resp.read(4 * 1024 * 1024)
        if not dados or len(dados) < 500:
            return None, "snapshot vazio"
        return dados, ""
    except Exception as exc:
        return None, type(exc).__name__


def decodificar_jpeg(dados, cv2=None):
    if not dados:
        return None
    try:
        import numpy as np
        if cv2 is None:
            import rosto as _rosto
            cv2 = _rosto.importar_cv2()
        quadro = cv2.imdecode(
            np.frombuffer(dados, dtype=np.uint8),
            cv2.IMREAD_COLOR)
        return quadro
    except Exception:
        return None


# ------------------------------------------------ analise --
class AnalisadorComodo(object):
    """YOLO + rosto num quadro de qualquer comodo.
    Confirmador de nome proprio por comodo: nome da
    sala nao mistura com o do quarto."""

    def __init__(self, detector_yolo=None, cv2=None,
                 reconhecedor=None, rotulos=None):
        self._yolo = detector_yolo
        self._cv2 = cv2
        self._reconhecedor = reconhecedor
        self._rotulos = rotulos
        self._confirmadores = {}

    def _garantir(self):
        if self._cv2 is None:
            import rosto as _rosto
            self._cv2 = _rosto.importar_cv2()
        if self._yolo is None:
            import visao_yolo as _vy
            self._yolo = _vy.DetectorYolo(
                cv2=self._cv2)
        if self._reconhecedor is None:
            import rosto as _rosto
            self._reconhecedor = \
                _rosto.carregar_reconhecedor(self._cv2)
            self._rotulos = _rosto.carregar_rotulos()

    def analisar(self, comodo, quadro, agora=None):
        """{deteccoes, pessoas:[{nome,confirmando}],
        erro}. Nome vazio = pessoa sem nome."""
        agora = time.time() if agora is None \
            else float(agora)
        resultado = {"comodo": comodo,
                     "deteccoes": None,
                     "pessoas": [], "erro": "",
                     "parcial": None,
                     "quadro_tamanho": None}
        forma = getattr(quadro, "shape", None)
        try:
            if forma and len(forma) >= 2:
                resultado["quadro_tamanho"] = [
                    int(forma[1]), int(forma[0])]
        except Exception:
            pass
        if quadro is None:
            resultado["erro"] = "sem quadro"
            return resultado
        try:
            self._garantir()
        except Exception as exc:
            resultado["erro"] = type(exc).__name__
            return resultado
        try:
            resultado["deteccoes"] = \
                self._yolo.detectar(quadro)
            if resultado["deteccoes"] is None:
                resultado["erro"] = \
                    getattr(self._yolo, "erro", "") or \
                    "YOLO sem leitura"
        except Exception as exc:
            resultado["erro"] = type(exc).__name__
        try:
            import rosto as _rosto
            confirmador = self._confirmadores.get(
                comodo)
            if confirmador is None:
                confirmador = _rosto.ConfirmadorNome()
                self._confirmadores[comodo] = \
                    confirmador
            rostos = _rosto.reconhecer_todos(
                self._cv2, self._reconhecedor, quadro,
                rotulos=self._rotulos, agora=agora,
                confirmador=confirmador)
            resultado["pessoas"] = [{
                "nome": r.get("nome") or "",
                "confirmando": bool(
                    r.get("confirmando")),
                "reconhecido": bool(
                    r.get("reconhecido")),
                "confianca": r.get("confianca"),
                "qualidade_boa": r.get(
                    "qualidade_boa"),
                "brilho": (r.get("brilho_rosto")
                           if r.get("brilho_rosto")
                           is not None
                           else r.get("brilho")),
                "caixa": r.get("caixa"),
            } for r in rostos]
        except Exception:
            pass
        # Mao/tatuagem/pedaco do corpo (v7.19.9):
        # descritor numerico local; rosto de perto
        # sem tatuagem nao vira "mao".
        try:
            import identidade_parcial as _ip_cam
            desc = _ip_cam.extrair(quadro)
            if desc and not desc.get("tatuagem"):
                tamanho = resultado.get(
                    "quadro_tamanho") or [0, 0]
                caixa_desc = desc.get(
                    "caixa_rel") or []
                for pessoa in resultado["pessoas"]:
                    caixa = pessoa.get("caixa")
                    if not caixa or not tamanho[0]:
                        continue
                    rx, ry, rw, rh = [
                        float(v) for v in caixa[:4]]
                    dx, dy, dw, dh = [
                        float(v) for v in caixa_desc[:4]]
                    ix = max(0.0, min(
                        dx + dw,
                        (rx + rw) / tamanho[0])
                        - max(dx, rx / tamanho[0]))
                    iy = max(0.0, min(
                        dy + dh,
                        (ry + rh) / tamanho[1])
                        - max(dy, ry / tamanho[1]))
                    if dw * dh > 0 and \
                            (ix * iy) / (dw * dh) > 0.55:
                        desc = None
                        break
            resultado["parcial"] = desc
        except Exception:
            resultado["parcial"] = None
        return resultado


_analisador = None
_trava_analisador = threading.Lock()


def obter_analisador():
    global _analisador
    with _trava_analisador:
        if _analisador is None:
            _analisador = AnalisadorComodo()
        return _analisador


def _pessoa_presente(analise):
    if analise.get("pessoas"):
        return True
    if analise.get("parcial"):
        return True
    return any(d.get("categoria") == "pessoa"
               for d in (analise.get("deteccoes")
                         or []))


def testar_comodo(comodo, pasta=None, cliente=None,
                  buscar=None, analisar=None,
                  dormir=None, agora=None):
    """Teste de reconhecimento num comodo: descobre
    a camera, le o quadro e, havendo pessoa, confirma
    em leituras distintas antes de nomear. Devolve
    texto honesto pro Senhor."""
    dormir = dormir or time.sleep
    cameras, erro = descobrir_cameras(
        pasta=pasta, cliente=cliente)
    if erro and not cameras:
        return ("Não consegui olhar as câmeras da "
                "casa agora, Senhor (%s) — não invento "
                "o que tem na %s."
                % (erro, rotulo_comodo(comodo)))
    camera = next((c for c in cameras
                   if c["comodo"] == comodo
                   and not c["olhos"]), None)
    if camera is None:
        if comodo == "quarto":
            return ("O quarto é pelos meus olhos do "
                    "PC, Senhor — diz 'o que tem no "
                    "quarto?' que eu conto.")
        return ("Ainda não tenho câmera na %s, "
                "Senhor. Quando instalar, ela entra "
                "no assistente da casa e eu reconheço "
                "lá igual ao quarto; se ela já "
                "estiver lá sem cômodo, diz 'registra "
                "a câmera sem cômodo como %s'."
                % (rotulo_comodo(comodo),
                   rotulo_comodo(comodo)))
    buscar = buscar or (
        lambda eid: buscar_snapshot(
            eid, pasta=pasta, cliente=cliente))
    analisar = analisar or obter_analisador().analisar
    analise = None
    leituras_pessoa = 0
    for tentativa in range(LEITURAS_CONFIRMA):
        dados, erro_snap = buscar(camera["entity_id"])
        quadro = decodificar_jpeg(dados) \
            if dados else None
        if quadro is None and dados and analisar:
            # Teste injeta quadro pronto via buscar.
            quadro = dados
        if quadro is None:
            return ("A câmera da %s não entregou "
                    "imagem agora, Senhor (%s) — "
                    "confesso em vez de inventar."
                    % (rotulo_comodo(comodo),
                       erro_snap or "sem quadro"))
        analise = analisar(comodo, quadro)
        if not _pessoa_presente(analise):
            break
        leituras_pessoa += 1
        nomes = [p["nome"] for p in
                 analise.get("pessoas") or []
                 if p.get("nome")]
        if nomes:
            break
        if tentativa + 1 < LEITURAS_CONFIRMA:
            dormir(INTERVALO_LEITURA_S)
    return texto_analise(comodo, camera, analise,
                         leituras_pessoa)


def texto_analise(comodo, camera, analise,
                  leituras_pessoa=0):
    analise = analise or {}
    onde = rotulo_comodo(comodo)
    nomes = [p["nome"] for p in
             analise.get("pessoas") or []
             if p.get("nome")]
    deteccoes = analise.get("deteccoes")
    partes = []
    if nomes:
        partes.append("reconheci %s" %
                      " e ".join(nomes))
    elif _pessoa_presente(analise):
        if leituras_pessoa >= 2:
            partes.append(
                "tem pessoa, mas sem certeza do nome")
        else:
            partes.append(
                "pode ter pessoa, ainda confirmando")
    try:
        import visao_yolo as _vy
        resumo = _vy.resumo(deteccoes) \
            if deteccoes is not None else ""
    except Exception:
        resumo = ""
    if resumo and "nenhuma" not in resumo:
        partes.append("vejo " + resumo)
    if not partes:
        if analise.get("erro") and deteccoes is None:
            return ("Olhei a %s, Senhor, mas o "
                    "reconhecimento não leu o quadro "
                    "(%s) — rosto e YOLO confessam o "
                    "limite." % (onde, analise["erro"]))
        return ("Olhei a %s, Senhor: nenhuma pessoa, "
                "animal ou objeto conhecido nesta "
                "leitura." % onde)
    return "Teste na %s, Senhor: %s." % (
        onde, "; ".join(partes))


def texto_cameras(pasta=None, cliente=None):
    cameras, erro = descobrir_cameras(
        pasta=pasta, cliente=cliente)
    if erro and not cameras:
        return ("Não consegui listar as câmeras da "
                "casa agora, Senhor (%s) — meus "
                "olhos do quarto seguem de olho."
                % erro)
    if not cameras:
        return ("Nenhuma câmera no assistente da "
                "casa ainda, Senhor — só meus olhos "
                "do quarto.")
    linhas = []
    # Olhos do quarto sempre na lista, mesmo se a
    # entidade deles nao aparecer no assistente.
    if not any(c["olhos"] for c in cameras):
        linhas.append("quarto (meus olhos do PC)")
    for c in cameras:
        if c["olhos"]:
            linhas.append("quarto (meus olhos do PC)")
        elif c["comodo"]:
            linhas.append("%s (%s)" % (
                rotulo_comodo(c["comodo"]), c["nome"]))
        else:
            linhas.append("sem cômodo (%s) — diz "
                          "'registra a câmera sem "
                          "cômodo como entrada' com o "
                          "cômodo certo" % c["nome"])
    linhas = list(dict.fromkeys(linhas))
    return ("Câmeras que eu reconheço, Senhor: "
            + "; ".join(linhas) + ". Futura entra "
            "sozinha quando aparecer no assistente "
            "com o cômodo no nome.")


# ------------------------------------------------ comandos --
_RE_COMODO = "|".join(sorted(COMODOS, key=len,
                             reverse=True))


def reconhecer_comando(texto):
    t = _normalizar(texto)
    if t.startswith(("nao ", "nunca ")):
        return None
    m = re.fullmatch(
        r"(?:registra|registrar|cadastra|essa camera "
        r"e|a camera sem comodo e) (?:a camera )?"
        r"(?:sem comodo )?(?:como |da |do |na |no )?"
        r"(%s)" % _RE_COMODO, t)
    if m:
        return {"tipo": "camera_registrar",
                "comodo": m.group(1)}
    if t in ("quais cameras voce reconhece",
             "cameras dos comodos",
             "lista as cameras",
             "quais sao as cameras",
             "testa as cameras",
             "testa todas as cameras"):
        return {"tipo": "cameras_lista"}
    m = re.fullmatch(
        r"(?:testa|teste|testar) (?:o )?"
        r"reconhecimento (?:na|no|da|do) (%s)"
        % _RE_COMODO, t)
    if m:
        return {"tipo": "camera_testar",
                "comodo": m.group(1)}
    m = re.fullmatch(
        r"(?:o que tem|quem esta|tem alguem|tem "
        r"animal|o que voce ve) (?:na|no) (%s)"
        % _RE_COMODO, t)
    if m and m.group(1) != "quarto":
        return {"tipo": "camera_testar",
                "comodo": m.group(1)}
    return None


def executar_comando(pedido, pasta=None,
                     cliente=None):
    tipo = (pedido or {}).get("tipo")
    if tipo == "cameras_lista":
        return texto_cameras(pasta=pasta,
                             cliente=cliente)
    if tipo == "camera_testar":
        return testar_comodo(pedido.get("comodo"),
                             pasta=pasta,
                             cliente=cliente)
    if tipo == "camera_registrar":
        comodo = pedido.get("comodo")
        cameras, erro = descobrir_cameras(
            pasta=pasta, cliente=cliente)
        sem = [c for c in cameras
               if not c["comodo"] and not c["olhos"]]
        if len(sem) != 1:
            return ("Não achei uma câmera sem cômodo "
                    "pra registrar, Senhor — diz "
                    "'quais câmeras você reconhece' "
                    "que eu listo.")
        if registrar_comodo(sem[0]["entity_id"],
                            comodo, pasta=pasta):
            return ("Registrado, Senhor: %s agora é "
                    "a câmera da %s. Diz 'testa o "
                    "reconhecimento na %s' que eu "
                    "olho lá."
                    % (sem[0]["nome"],
                       rotulo_comodo(comodo),
                       rotulo_comodo(comodo)))
        return ("Não consegui guardar o registro, "
                "Senhor — nada mudou.")
    return None


def _conta_pessoas(analise):
    rostos = len((analise or {}).get("pessoas") or [])
    yolo = sum(
        1 for d in ((analise or {}).get("deteccoes")
                    or [])
        if d.get("categoria") == "pessoa")
    total = max(rostos, yolo)
    if total == 0 and (analise or {}).get("parcial"):
        return 1
    return total


def salvar_snapshot_confirmacao(
        dados, comodo, pasta=None, agora=None):
    """JPEG sustentado da camera do comodo -> foto
    local 600 pra confirmacao no Telegram pareado.
    Bytes invalidos/sem imagem: '' (quem chama
    confessa que nao anexou)."""
    if not isinstance(dados, (bytes, bytearray)):
        return ""
    dados = bytes(dados)
    if len(dados) < 500 or dados[:2] != b"\xff\xd8":
        return ""
    agora = float(agora or time.time())
    base = os.path.join(
        pasta or PASTA_ULTRON, "olhos-desconhecidos")
    try:
        os.makedirs(base, exist_ok=True)
        os.chmod(base, 0o700)
        nome = "%s-%s.jpg" % (
            comodo,
            time.strftime(
                "%Y%m%d-%H%M%S",
                time.localtime(agora)))
        caminho = os.path.join(base, nome)
        # Mesmo segundo/outro episodio: nao sobrescreve.
        if os.path.exists(caminho):
            caminho = os.path.join(
                base, "%s-%s-%d.jpg" % (
                    comodo,
                    time.strftime(
                        "%Y%m%d-%H%M%S",
                        time.localtime(agora)),
                    int(agora * 1000) % 1000))
        with open(caminho, "wb") as f:
            f.write(dados)
        os.chmod(caminho, 0o600)
        return caminho
    except Exception:
        return ""


def _assinatura_sem_nome(analise):
    """Assinatura do corpo da UNICA pessoa sem nome,
    ou None se nao da pra isolar sem chutar: caixa
    YOLO de pessoa + tamanho do quadro; conhecido no
    mesmo quadro sai pela caixa do rosto dele."""
    analise = analise or {}
    nomes = [p.get("nome") for p in
             analise.get("pessoas") or []
             if p.get("nome")]
    quantidade = _conta_pessoas(analise)
    if quantidade - len(nomes) != 1:
        return None
    tamanho = analise.get("quadro_tamanho")
    caixas = [d.get("caixa") for d in
              analise.get("deteccoes") or []
              if d.get("categoria") == "pessoa"
              and d.get("caixa")]
    if not tamanho or not caixas:
        return None
    if len(caixas) == 1 and quantidade == 1:
        caixa = caixas[0]
    else:
        rostos_nomeados = [
            p.get("caixa") for p in
            analise.get("pessoas") or []
            if p.get("nome") and p.get("caixa")]
        restantes = []
        for caixa in caixas:
            try:
                x, y, w, h = [float(v)
                              for v in caixa[:4]]
            except Exception:
                continue
            eh_nomeado = False
            for rosto in rostos_nomeados:
                try:
                    rx, ry, rw, rh = [
                        float(v) for v in rosto[:4]]
                except Exception:
                    continue
                cx, cy = rx + rw / 2.0, ry + rh / 2.0
                if x <= cx <= x + w and \
                        y <= cy <= y + h:
                    eh_nomeado = True
                    break
            if not eh_nomeado:
                restantes.append(caixa)
        if len(restantes) != 1:
            return None
        caixa = restantes[0]
    try:
        import identidade_corpo as _id_cam
        return _id_cam.assinatura({
            "caixa": caixa,
            "quadro_tamanho": tamanho})
    except Exception:
        return None


# ------------------------------------------------ vigia --
class VigiaComodos(object):
    """Leitura leve dos comodos com camera (fora o
    quarto, que ja tem presenca propria). Aviso 1x
    por episodio via callback; estado consultavel
    sem rede."""

    def __init__(self, pasta=None, avisar=None,
                 pode_vigiar=None, intervalo_s=None,
                 descobrir=None, buscar=None,
                 analisar=None, dormir=None,
                 celular_presente=None):
        self.pasta = pasta
        self.avisar = avisar
        self.pode_vigiar = pode_vigiar or (lambda: True)
        self.intervalo_s = float(
            intervalo_s or INTERVALO_VIGIA_S)
        self._descobrir = descobrir
        self._buscar = buscar
        self._analisar = analisar
        self._dormir = dormir or time.sleep
        self._parar = threading.Event()
        self._thread = None
        self.estado = {}
        self._episodios = {}
        self._celular_presente_fn = celular_presente
        self._celular_cache = None
        # Continuidade por comodo: ultimo Senhor
        # confirmado (rosto/corpo) + assinatura.
        # Mascara no mesmo episodio nao apaga quem
        # ele e; quadro vazio apaga.
        self._continuidade = {}

    def iniciar(self):
        if self._thread and self._thread.is_alive():
            return
        self._parar.clear()
        self._thread = threading.Thread(
            target=self._rodar, daemon=True)
        self._thread.start()

    def parar(self):
        self._parar.set()

    def _rodar(self):
        while not self._parar.is_set():
            try:
                if self.pode_vigiar():
                    self.varrer_uma_vez()
            except Exception:
                pass
            self._parar.wait(self.intervalo_s)

    def _celular_agora(self, agora):
        if self._celular_presente_fn is not None:
            try:
                return self._celular_presente_fn()
            except Exception:
                return None
        cache = self._celular_cache
        if cache and agora - cache[0] < 60:
            return cache[1]
        presente = None
        try:
            import casa_ha as _casa_cel
            nome_cel = str(_casa_cel.carregar_config(
            ).get("celular_nome") or "").strip()
            if nome_cel:
                import respostas_locais as _rl_cel
                presente = any(
                    a.get("presente")
                    and nome_cel.lower()
                    in _rl_cel._nome_aparelho(a).lower()
                    for a in
                    (_rl_cel._aparelhos_rede() or []))
        except Exception:
            presente = None
        self._celular_cache = (agora, presente)
        return presente

    def varrer_uma_vez(self, agora=None):
        agora = time.time() if agora is None \
            else float(agora)
        descobrir = self._descobrir or (
            lambda: descobrir_cameras(
                pasta=self.pasta))
        cameras, _erro = descobrir()
        for camera in cameras:
            comodo = camera.get("comodo")
            if not comodo or comodo == "quarto" \
                    or camera.get("olhos"):
                continue
            self._olhar(camera, agora)
        return dict(self.estado)

    def _olhar(self, camera, agora):
        comodo = camera["comodo"]
        buscar = self._buscar or (
            lambda eid: buscar_snapshot(
                eid, pasta=self.pasta))
        analisar = self._analisar or \
            obter_analisador().analisar
        dados, _erro = buscar(camera["entity_id"])
        ultimos_dados = dados
        quadro = decodificar_jpeg(dados) \
            if dados else None
        if quadro is None and dados:
            quadro = dados
        if quadro is None:
            self.estado[comodo] = {
                "quando": agora, "erro": "sem imagem",
                "pessoa": False, "nomes": [],
                "quantidade": 0, "sem_nome": 0}
            return
        analise = analisar(comodo, quadro,
                           agora=agora)
        # Pessoa: confirma em leituras distintas
        # antes de avisar/nomear/fotografar (foto
        # vazia nao se repete nos outros comodos).
        # Nome confirmado nao encerra se sobra pessoa
        # sem nome. Assinatura do corpo da pessoa sem
        # nome viaja em cada leitura (amostra/andar).
        leituras = 1 if _pessoa_presente(analise) \
            else 0
        historico_corpo = []
        historico_parcial = []
        if analise.get("parcial"):
            historico_parcial.append(
                analise["parcial"])
        assin_atual = _assinatura_sem_nome(analise)
        if assin_atual:
            historico_corpo.append(
                {"ts": agora, "assin": assin_atual})
        while leituras and leituras < 4:
            nomes = [p["nome"] for p in
                     analise.get("pessoas") or []
                     if p.get("nome")]
            if nomes and _conta_pessoas(analise) <= \
                    len(nomes):
                break
            if leituras >= 3 and not assin_atual:
                break
            self._dormir(INTERVALO_LEITURA_S)
            dados, _e = buscar(camera["entity_id"])
            quadro = decodificar_jpeg(dados) \
                if dados else None
            if quadro is None and dados:
                quadro = dados
            if quadro is None:
                break
            nova = analisar(
                comodo, quadro,
                agora=agora + leituras *
                INTERVALO_LEITURA_S)
            if not _pessoa_presente(nova):
                if leituras >= 3:
                    break
                leituras = 0
                analise = nova
                break
            analise = nova
            ultimos_dados = dados
            leituras += 1
            if analise.get("parcial"):
                historico_parcial.append(
                    analise["parcial"])
            assin_atual = _assinatura_sem_nome(
                analise)
            if assin_atual:
                historico_corpo.append({
                    "ts": agora + (leituras - 1) *
                    INTERVALO_LEITURA_S,
                    "assin": assin_atual})
        nomes = [p["nome"] for p in
                 analise.get("pessoas") or []
                 if p.get("nome")]
        quantidade = _conta_pessoas(analise)
        sem_nome = max(0, quantidade - len(nomes))
        assin = historico_corpo[-1]["assin"] \
            if historico_corpo else None
        andar = None
        if len(historico_corpo) >= 2:
            try:
                import identidade_corpo as _id_andar
                andar = _id_andar.\
                    caracteristicas_andar(
                        historico_corpo)
            except Exception:
                andar = None
        # Corpo ja aprendido NESSA camera, repetido e
        # forte: nome sem foto (Leila na sala, Senhor
        # de costas). Uma amostra so nunca nomeia.
        if sem_nome == 1 and assin and leituras >= 3:
            try:
                import presenca_casa as _pc_corpo
                import identidade_corpo as _id_corpo
                cfg_corpo = _pc_corpo.carregar_config(
                    self.pasta)
                achado = _id_corpo.\
                    reconhecer_dono_comodo(
                        cfg_corpo, assin, andar=andar,
                        comodo=comodo,
                        celular_presente=
                        self._celular_agora(agora)) or \
                    _id_corpo.reconhecer_conhecido(
                        cfg_corpo, assin, andar=andar,
                        comodo=comodo)
                if achado and achado.get("nome") \
                        not in nomes:
                    nomes.append(achado["nome"])
                    sem_nome -= 1
            except Exception:
                pass
        # v7.19.9 mascara/continuidade na sala e
        # cameras futuras: Senhor confirmado ha
        # pouco neste comodo, episodio ainda aberto
        # e corpo parecido = ele, sem foto. Sem
        # episodio aberto ou corpo diferente, nao.
        if sem_nome == 1 and assin and leituras >= 3 \
                and self._episodios.get(comodo):
            cont = self._continuidade.get(comodo) or {}
            if cont.get("nome") == "Carlos" and \
                    0 <= agora - float(
                        cont.get("ts") or 0) <= 180:
                try:
                    import identidade_corpo as _id_cont
                    if _id_cont.score_corpo(
                            assin, cont.get("assin")
                            or {}) >= 0.92:
                        nomes.append("Carlos")
                        sem_nome -= 1
                except Exception:
                    pass
        if "Carlos" in nomes and assin:
            self._continuidade[comodo] = {
                "nome": "Carlos", "ts": agora,
                "assin": assin}
        # Mao/tatuagem/parcial (v7.19.9): com o rosto
        # dele confirmado e ninguem mais no quadro,
        # tatuagem nova registra sozinha. Parcial ja
        # conhecido sustentado ganha nome sem foto.
        # Registro pedido por ele tambem aprende aqui.
        parcial = analise.get("parcial")
        if parcial and (leituras >= 3 or nomes == ["Carlos"]):
            try:
                import presenca_casa as _pc_parcial
                import identidade_parcial as _ip_vigia
                cfg_parcial = _pc_parcial.\
                    carregar_config(self.pasta)
                mudou_parcial = False
                if nomes == ["Carlos"] and \
                        quantidade <= 1:
                    _ip_vigia.aprender(
                        cfg_parcial, parcial,
                        nome="Carlos",
                        fonte="rosto_confirmado",
                        comodo=comodo, agora_ts=agora)
                    mudou_parcial = True
                elif sem_nome == 1 and not nomes and leituras >= 3:
                    if agora <= float(cfg_parcial.get(
                            "registrar_parcial_ate")
                            or 0):
                        _ip_vigia.aprender(
                            cfg_parcial, parcial,
                            nome="Carlos",
                            fonte="comando_registro",
                            comodo=comodo,
                            agora_ts=agora)
                        cfg_parcial.pop(
                            "registrar_parcial_ate", None)
                        cfg_parcial.pop(
                            "registrar_parcial_alvo", None)
                        nomes.append("Carlos")
                        sem_nome -= 1
                        mudou_parcial = True
                    elif not _ip_vigia.\
                            semelhante_negado(
                                cfg_parcial, parcial,
                                agora):
                        # v7.23.1 cortado na borda:
                        # melhor parcial entre leituras
                        # + celular/movimento/YOLO.
                        _mov_parcial = False
                        if len(historico_parcial) >= 2:
                            _mov_parcial = _ip_vigia.\
                                movimento_entre(
                                    historico_parcial[0],
                                    historico_parcial[-1])
                        achado_parcial = _ip_vigia.\
                            reconhecer_combinado_cortado(
                                cfg_parcial,
                                historico_parcial
                                or [parcial],
                                celular_presente=
                                self._celular_agora(
                                    agora),
                                movimento=_mov_parcial,
                                pessoa_yolo=any(
                                    d.get("categoria")
                                    == "pessoa"
                                    for d in analise.get(
                                        "deteccoes")
                                    or []))
                        if achado_parcial and \
                                achado_parcial.get(
                                    "nome") not in nomes:
                            nomes.append(
                                achado_parcial["nome"])
                            sem_nome -= 1
                if mudou_parcial:
                    _pc_parcial.salvar_config(
                        cfg_parcial, self.pasta)
            except Exception:
                pass
        # Mobília não é tatuagem (print 18/12 07:48:
        # estante de madeira + objetos escuros na
        # sala vazia viraram "tatuagem"). Parcial
        # sozinho, sem rosto e sem pessoa YOLO, só
        # conta se MEXEU entre leituras, se já é
        # conhecido (nomeado acima) ou se o Senhor
        # pediu teste/registro. Parado e desconhecido
        # = fundo da sala: sem aviso, sem foto.
        if parcial and not nomes and \
                not analise.get("pessoas") and \
                not any(d.get("categoria") == "pessoa"
                        for d in analise.get(
                            "deteccoes") or []):
            mexeu = False
            pedido = False
            try:
                import identidade_parcial as _ip_mov
                if len(historico_parcial) >= 2:
                    mexeu = _ip_mov.movimento_entre(
                        historico_parcial[0],
                        historico_parcial[-1])
                import presenca_casa as _pc_mov
                cfg_mov = _pc_mov.carregar_config(
                    self.pasta)
                pedido = agora <= max(
                    float(cfg_mov.get(
                        "teste_parcial_ate") or 0),
                    float(cfg_mov.get(
                        "registrar_parcial_ate") or 0))
            except Exception:
                pass
            if not mexeu and not pedido:
                parcial = None
                analise["parcial"] = None
                quantidade = 0
                sem_nome = 0
                leituras = 0
        pessoa = leituras >= 2 or bool(nomes)
        self.estado[comodo] = {
            "quando": agora, "pessoa": pessoa,
            "nomes": nomes,
            "quantidade": quantidade if pessoa else 0,
            "sem_nome": sem_nome if pessoa else 0,
            "deteccoes": analise.get("deteccoes"),
            "erro": analise.get("erro") or ""}
        if not pessoa:
            self._episodios.pop(comodo, None)
            self._continuidade.pop(comodo, None)
            return
        if nomes and not sem_nome:
            # Reconheceu todo mundo (07:25): cancela
            # pergunta pendente desse comodo; foto/
            # pergunta so pra desconhecido.
            try:
                import presenca_casa as _pc_rec
                from datetime import datetime as _dt_rec
                _pc_rec.cancelar_confirmacoes_reconhecidas(
                    comodo=comodo, pasta=self.pasta,
                    agora=_dt_rec.fromtimestamp(agora))
            except Exception:
                pass
        if self._episodios.get(comodo):
            return
        # Foto vazia confirmada pelo Senhor cala esse
        # comodo por 30 min (presenca_casa).
        try:
            import presenca_casa as _pc_silencio
            if agora < _pc_silencio.\
                    silencio_comodo_ate(
                        comodo, pasta=self.pasta):
                return
        except Exception:
            pass
        # v7.23.1: uma pergunta de desconhecido por
        # episodio da casa. Suprimido nao consome o
        # episodio deste comodo: depois da janela, se
        # a pessoa continuar, pergunta de novo.
        if sem_nome:
            try:
                import presenca_casa as _pc_casa
                from datetime import datetime as _dt_casa
                _cfg_casa = _pc_casa.carregar_config(
                    self.pasta)
                _teste_pedido = agora <= max(
                    float(_cfg_casa.get(
                        "teste_parcial_ate") or 0),
                    float(_cfg_casa.get(
                        "registrar_parcial_ate") or 0),
                    float(_cfg_casa.get(
                        "teste_identidade_ate") or 0))
                if _pc_casa.\
                        pergunta_desconhecido_casa_bloqueada(
                            _cfg_casa, agora, sem_nome,
                            forcar=_teste_pedido,
                            comodo=comodo):
                    return
            except Exception:
                pass
        self._episodios[comodo] = agora
        if not self.avisar:
            return
        onde = rotulo_comodo(comodo)
        if not sem_nome:
            if nomes == ["Carlos"]:
                msg = ("Você está na %s, Senhor."
                       % onde)
            elif "Carlos" in nomes:
                outros = [n for n in nomes
                          if n != "Carlos"]
                msg = ("Você e %s estão na %s, "
                       "Senhor."
                       % (" e ".join(outros), onde))
            else:
                msg = ("%s está na %s, Senhor."
                       % (" e ".join(nomes), onde))
            try:
                self.avisar(msg)
            except Exception:
                pass
            return
        # Sem certeza do nome: foto sustentada pro
        # Telegram pareado, com pergunta de
        # confirmacao e assinatura do corpo guardada
        # na pendencia (resposta com nome vira
        # amostra daquela camera).
        foto = salvar_snapshot_confirmacao(
            ultimos_dados, comodo, pasta=self.pasta,
            agora=agora)
        if nomes:
            abertura = (
                "Reconheci %s na %s, Senhor, e tem "
                "pessoa sem certeza do nome."
                % (" e ".join(
                    "você" if n == "Carlos" else n
                    for n in nomes), onde))
        elif quantidade > 1:
            abertura = (
                "Tem pessoas na %s, Senhor — sem "
                "certeza do nome." % onde)
        elif parcial and not analise.get("pessoas") \
                and not any(
                    d.get("categoria") == "pessoa"
                    for d in analise.get("deteccoes")
                    or []):
            abertura = (
                "Tem uma %s na %s, Senhor — sem "
                "certeza de quem é."
                % ("tatuagem" if parcial.get(
                    "tatuagem") else "mão/pedaço "
                    "de corpo", onde))
        else:
            abertura = (
                "Tem uma pessoa na %s, Senhor — sem "
                "certeza do nome." % onde)
        if not foto:
            msg = (abertura + " Não consegui anexar "
                   "a foto pra você confirmar.")
            try:
                self.avisar(msg)
            except Exception:
                pass
            return
        episodio_id = None
        try:
            import presenca_casa as _pc_conf
            from datetime import datetime as _dt
            episodio_id = _pc_conf.\
                registrar_confirmacao_comodo(
                    comodo, quantidade=quantidade,
                    pasta=self.pasta,
                    agora=_dt.fromtimestamp(agora),
                    nomes=nomes,
                    assin=assin if sem_nome == 1
                    else None,
                    andar=andar if sem_nome == 1
                    else None,
                    parcial=parcial if sem_nome == 1
                    else None,
                    quantidade_sem_nome=sem_nome)
        except Exception:
            episodio_id = None
        if not episodio_id:
            # Confirmacao desligada/silencio: nao manda
            # foto sem pendencia pra resposta fechar.
            try:
                self.avisar(
                    abertura + " Não abri pergunta de "
                    "confirmação agora, Senhor.")
            except Exception:
                pass
            return
        if "Carlos" in nomes:
            # Senhor reconhecido: nao pergunta se e
            # ele — duvida so da pessoa sem nome.
            legenda = (
                abertura + " Quem é a pessoa sem "
                "nome, Senhor? Responde o nome "
                "(ex.: 'Mãe'), 'estranho' ou "
                "'tem ninguém na foto'.")
        else:
            pergunta = (
                "É você entre elas, Senhor?"
                if quantidade > 1 else
                "É você, Senhor?")
            legenda = (
                abertura + " " + pergunta +
                " Responde 'sou eu', 'não sou eu', "
                "'tem ninguém na foto' ou me diz "
                "quem é (ex.: 'Mãe').")
        try:
            self.avisar({
                "tipo": "telegram_aviso",
                "mensagem": legenda,
                "foto": foto,
                "urgente": True,
                "comodo": comodo,
                "episodio_id": episodio_id,
                "quantidade": quantidade,
                "sem_nome": sem_nome,
            })
        except Exception:
            pass

_vigia = None
_trava_vigia = threading.Lock()


def obter_vigia(pasta=None, avisar=None,
                pode_vigiar=None):
    global _vigia
    with _trava_vigia:
        if _vigia is None:
            _vigia = VigiaComodos(
                pasta=pasta, avisar=avisar,
                pode_vigiar=pode_vigiar)
        else:
            if avisar is not None:
                _vigia.avisar = avisar
            if pode_vigiar is not None:
                _vigia.pode_vigiar = pode_vigiar
        return _vigia


def estado_comodos():
    if _vigia is None:
        return {}
    return {k: {"pessoa": v.get("pessoa"),
                "nomes": v.get("nomes") or [],
                "quantidade": v.get("quantidade") or 0,
                "sem_nome": v.get("sem_nome") or 0,
                "quando": v.get("quando"),
                "erro": v.get("erro") or ""}
            for k, v in _vigia.estado.items()}
