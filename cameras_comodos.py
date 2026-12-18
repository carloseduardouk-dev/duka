# cameras_comodos.py — Ultron v7.19.2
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
# - Snapshot so da casa local, em memoria, nunca
#   grava foto nem sai do PC. Token nunca em texto.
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
        nome = str(local.get("nome") or
                   attrs.get("friendly_name") or eid)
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
                     "pessoas": [], "erro": ""}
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
            } for r in rostos]
        except Exception:
            pass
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
                "casa agora, Senhor (%s)." % erro)
    if not cameras:
        return ("Nenhuma câmera no assistente da "
                "casa ainda, Senhor — só meus olhos "
                "do quarto.")
    linhas = []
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


# ------------------------------------------------ vigia --
class VigiaComodos(object):
    """Leitura leve dos comodos com camera (fora o
    quarto, que ja tem presenca propria). Aviso 1x
    por episodio via callback; estado consultavel
    sem rede."""

    def __init__(self, pasta=None, avisar=None,
                 pode_vigiar=None, intervalo_s=None,
                 descobrir=None, buscar=None,
                 analisar=None, dormir=None):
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
        quadro = decodificar_jpeg(dados) \
            if dados else None
        if quadro is None and dados:
            quadro = dados
        if quadro is None:
            self.estado[comodo] = {
                "quando": agora, "erro": "sem imagem",
                "pessoa": False, "nomes": []}
            return
        analise = analisar(comodo, quadro,
                           agora=agora)
        # Pessoa: confirma em leituras distintas
        # antes de avisar/nomear (foto vazia nao
        # se repete nos outros comodos).
        leituras = 1 if _pessoa_presente(analise) \
            else 0
        while leituras and leituras < 3:
            nomes = [p["nome"] for p in
                     analise.get("pessoas") or []
                     if p.get("nome")]
            if nomes:
                break
            self._dormir(INTERVALO_LEITURA_S)
            dados, _e = buscar(camera["entity_id"])
            quadro = decodificar_jpeg(dados) \
                if dados else None
            if quadro is None and dados:
                quadro = dados
            if quadro is None:
                break
            analise = analisar(
                comodo, quadro,
                agora=agora + leituras *
                INTERVALO_LEITURA_S)
            if not _pessoa_presente(analise):
                leituras = 0
                break
            leituras += 1
        nomes = [p["nome"] for p in
                 analise.get("pessoas") or []
                 if p.get("nome")]
        pessoa = leituras >= 2 or bool(nomes)
        self.estado[comodo] = {
            "quando": agora, "pessoa": pessoa,
            "nomes": nomes,
            "deteccoes": analise.get("deteccoes"),
            "erro": analise.get("erro") or ""}
        episodio = self._episodios.get(comodo)
        if pessoa and not episodio:
            self._episodios[comodo] = agora
            if self.avisar:
                if nomes:
                    msg = ("%s está na %s, Senhor."
                           % (" e ".join(nomes),
                              rotulo_comodo(comodo)))
                else:
                    msg = ("Tem uma pessoa na %s, "
                           "Senhor — sem certeza do "
                           "nome."
                           % rotulo_comodo(comodo))
                try:
                    self.avisar(msg)
                except Exception:
                    pass
        elif not pessoa:
            self._episodios.pop(comodo, None)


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
                "quando": v.get("quando"),
                "erro": v.get("erro") or ""}
            for k, v in _vigia.estado.items()}
