# visao_yolo.py — Ultron v7.19.1
# YOLO leve LOCAL (ordem do Senhor 18/12 06:14:
# reconhecer pessoas, animais e objetos; os tres
# jeitos: YOLO + rosto local + corpo/andar).
# Modelo: YOLOX-Nano da Megvii (familia YOLO,
# Apache-2.0, ~3,6 MB, COCO 80 classes), rodando
# pelo OpenCV DNN que ele ja tem — sem nuvem, sem
# PyTorch, sem pacote novo. Ultralytics YOLOv8 e
# AGPL-3.0; YOLOX entrega o mesmo papel com licenca
# livre pro repo virar publico um dia.
# Download unico da fonte oficial, sha256 fixado;
# modelo mora fora do zip (sobrevive a atualizacao).
# YOLO diz O QUE e (pessoa/gato/cadeira), nunca
# QUEM e: nome continua so do rosto/corpo com
# certeza alta. Quadro nunca sai do PC nem grava.
import hashlib
import os
import threading
import time
import unicodedata
import urllib.request

URL_MODELO = ("https://github.com/Megvii-BaseDetection/"
              "YOLOX/releases/download/0.1.1rc0/"
              "yolox_nano.onnx")
SHA256_MODELO = ("c789161ed43c8269fcd4e67c67eeeb4e80c"
                 "622da2eb296a20bc6007bd18a0b7d")
TAMANHO_ENTRADA = 416
CONFIANCA_MIN = 0.35
CONFIANCA_PESSOA = 0.45

# COCO 80 em portugues (ordem oficial das classes).
CLASSES = (
    "pessoa", "bicicleta", "carro", "moto", "aviao",
    "onibus", "trem", "caminhao", "barco", "semaforo",
    "hidrante", "placa de pare", "parquimetro", "banco",
    "passaro", "gato", "cachorro", "cavalo", "ovelha",
    "vaca", "elefante", "urso", "zebra", "girafa",
    "mochila", "guarda-chuva", "bolsa", "gravata", "mala",
    "frisbee", "esqui", "prancha de neve", "bola", "pipa",
    "taco de beisebol", "luva de beisebol", "skate",
    "prancha", "raquete", "garrafa", "taca", "copo",
    "garfo", "faca", "colher", "tigela", "banana", "maca",
    "sanduiche", "laranja", "brocolis", "cenoura",
    "cachorro-quente", "pizza", "rosquinha", "bolo",
    "cadeira", "sofa", "planta", "cama", "mesa", "vaso",
    "tv", "notebook", "mouse", "controle", "teclado",
    "celular", "micro-ondas", "forno", "torradeira",
    "pia", "geladeira", "livro", "relogio", "vaso de flor",
    "tesoura", "ursinho", "secador", "escova de dentes")
ANIMAIS = frozenset(range(14, 24))


def pasta_modelo():
    base = os.environ.get("ULTRON_MODELOS") or os.path.join(
        os.path.expanduser("~"), ".local", "share",
        "ultron", "modelos")
    return base


def caminho_modelo():
    return os.path.join(pasta_modelo(), "yolox_nano.onnx")


def _sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(262144), b""):
            h.update(bloco)
    return h.hexdigest()


def modelo_pronto(caminho=None):
    caminho = caminho or caminho_modelo()
    try:
        return os.path.getsize(caminho) > 1000000 and \
            _sha256(caminho) == SHA256_MODELO
    except Exception:
        return False


def baixar_modelo(caminho=None, abrir=None):
    """Baixa da fonte oficial e confere sha256.
    Parcial nunca vira modelo; falha confessa."""
    caminho = caminho or caminho_modelo()
    if modelo_pronto(caminho):
        return True, "ja estava aqui"
    try:
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        parcial = caminho + ".parcial"
        abrir = abrir or urllib.request.urlopen
        with abrir(URL_MODELO, timeout=60) as resp, \
                open(parcial, "wb") as f:
            while True:
                bloco = resp.read(262144)
                if not bloco:
                    break
                f.write(bloco)
        if _sha256(parcial) != SHA256_MODELO:
            os.remove(parcial)
            return False, "sha256 nao bateu, descartei"
        os.replace(parcial, caminho)
        return True, "baixado e conferido"
    except Exception as exc:
        return False, "nao baixou (%s)" % type(exc).__name__


def decodificar(saida, tamanho=TAMANHO_ENTRADA):
    """Saida crua YOLOX [1,N,85] -> linhas decodificadas
    (cx,cy,w,h em px da entrada letterbox). Puro numpy."""
    import numpy as np
    dados = np.asarray(saida, dtype=np.float32)
    if dados.ndim == 3:
        dados = dados[0]
    grades, passos = [], []
    for passo in (8, 16, 32):
        n = tamanho // passo
        xv, yv = np.meshgrid(np.arange(n), np.arange(n))
        grades.append(np.stack((xv, yv), 2).reshape(-1, 2))
        passos.append(np.full((n * n, 1), passo,
                              dtype=np.float32))
    grade = np.concatenate(grades).astype(np.float32)
    passo = np.concatenate(passos)
    if dados.shape[0] != grade.shape[0]:
        raise ValueError("saida YOLOX inesperada")
    dados = dados.copy()
    dados[:, :2] = (dados[:, :2] + grade) * passo
    dados[:, 2:4] = np.exp(
        np.clip(dados[:, 2:4], -10, 10)) * passo
    return dados


def _iou(a, b):
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])
    x2, y2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)
    area_a = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    area_b = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    return inter / max(1e-9, area_a + area_b - inter)


def pos_processar(saida, largura, altura, razao,
                  confianca_min=CONFIANCA_MIN):
    """Decodifica + NMS por classe -> deteccoes no
    quadro original: {classe, rotulo, categoria,
    confianca, caixa:(x,y,w,h)}. Pessoa pede limiar
    maior (foto vazia nao se repete)."""
    import numpy as np
    dados = decodificar(saida)
    pontuacoes = dados[:, 4:5] * dados[:, 5:]
    classes = pontuacoes.argmax(1)
    confiancas = pontuacoes.max(1)
    candidatas = []
    for i in range(dados.shape[0]):
        classe = int(classes[i])
        conf = float(confiancas[i])
        limiar = CONFIANCA_PESSOA if classe == 0 \
            else confianca_min
        if conf < limiar or classe >= len(CLASSES):
            continue
        cx, cy, w, h = (float(v) / razao
                        for v in dados[i, :4])
        x1 = max(0.0, min(float(largura), cx - w / 2))
        y1 = max(0.0, min(float(altura), cy - h / 2))
        x2 = max(0.0, min(float(largura), cx + w / 2))
        y2 = max(0.0, min(float(altura), cy + h / 2))
        if x2 - x1 < 4 or y2 - y1 < 4:
            continue
        candidatas.append((conf, classe, (x1, y1, x2, y2)))
    candidatas.sort(reverse=True)
    aceitas = []
    for conf, classe, caixa in candidatas:
        if any(classe == c and _iou(caixa, b) > 0.45
               for _f, c, b in aceitas):
            continue
        aceitas.append((conf, classe, caixa))
        if len(aceitas) >= 24:
            break
    resultado = []
    for conf, classe, (x1, y1, x2, y2) in aceitas:
        categoria = ("pessoa" if classe == 0 else
                     "animal" if classe in ANIMAIS
                     else "objeto")
        resultado.append({
            "classe": classe, "rotulo": CLASSES[classe],
            "categoria": categoria,
            "confianca": round(conf, 3),
            "caixa": (int(x1), int(y1),
                      int(x2 - x1), int(y2 - y1))})
    return resultado


class DetectorYolo(object):
    """Rede carregada 1x; detectar(quadro BGR) local.
    Sem modelo/OpenCV: confessa no estado, nao quebra
    os olhos (rosto/corpo seguem mandando)."""

    def __init__(self, caminho=None, cv2=None):
        self.caminho = caminho or caminho_modelo()
        self._cv2 = cv2
        self._rede = None
        self.erro = ""
        self._baixando = False
        self._trava = threading.Lock()

    def pronto(self):
        return modelo_pronto(self.caminho)

    def garantir_modelo_async(self):
        if self.pronto() or self._baixando:
            return
        self._baixando = True

        def _baixar():
            try:
                ok, msg = baixar_modelo(self.caminho)
                self.erro = "" if ok else msg
            finally:
                self._baixando = False
        threading.Thread(target=_baixar, daemon=True).start()

    def _carregar(self):
        if self._rede is not None:
            return self._rede
        if self._cv2 is None:
            import rosto
            self._cv2 = rosto.importar_cv2()
        cv2 = self._cv2
        if not hasattr(cv2, "dnn"):
            raise RuntimeError("OpenCV sem DNN")
        rede = cv2.dnn.readNetFromONNX(self.caminho)
        rede.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
        rede.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)
        self._rede = rede
        return rede

    def detectar(self, quadro):
        """-> lista de deteccoes ou None (sem modelo
        ainda/erro confessado em self.erro)."""
        if quadro is None:
            return None
        if not self.pronto():
            self.garantir_modelo_async()
            self.erro = "modelo YOLO baixando"
            return None
        with self._trava:
            try:
                import numpy as np
                if self._cv2 is None:
                    import rosto
                    self._cv2 = rosto.importar_cv2()
                cv2 = self._cv2
                altura, largura = quadro.shape[:2]
                razao = min(TAMANHO_ENTRADA / altura,
                            TAMANHO_ENTRADA / largura)
                novo = (max(1, int(largura * razao)),
                        max(1, int(altura * razao)))
                tela = np.full((TAMANHO_ENTRADA,
                                TAMANHO_ENTRADA, 3), 114,
                               dtype=np.uint8)
                tela[:novo[1], :novo[0]] = cv2.resize(
                    quadro, novo,
                    interpolation=cv2.INTER_LINEAR)
                blob = tela.transpose(2, 0, 1)[None] \
                    .astype(np.float32)
                rede = self._carregar()
                rede.setInput(np.ascontiguousarray(blob))
                saida = rede.forward()
                self.erro = ""
                return pos_processar(saida, largura, altura,
                                     razao)
            except Exception as exc:
                self.erro = "YOLO falhou (%s)" % \
                    type(exc).__name__
                return None


def resumo(deteccoes):
    """Texto curto pt-BR do que o YOLO ve."""
    if deteccoes is None:
        return ""
    if not deteccoes:
        return "nenhuma pessoa, animal ou objeto conhecido"
    contagem = {}
    for d in deteccoes:
        contagem[d["rotulo"]] = contagem.get(
            d["rotulo"], 0) + 1
    partes = []
    for rotulo, n in sorted(contagem.items(),
                            key=lambda kv: -kv[1]):
        partes.append(rotulo if n == 1
                      else "%d %ss" % (n, rotulo))
    return ", ".join(partes[:8])


def _sem_acento(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in texto
                   if not unicodedata.combining(c)).lower()


def reconhecer_comando(texto):
    t = " ".join(_sem_acento(texto).split()).strip(" .!?")
    if t.startswith(("nao ", "nunca ")):
        return None
    if t in ("o que tem no quarto", "quem esta no quarto",
             "o que voce ve no quarto", "o que voce ta vendo ai",
             "tem animal ai", "tem algum animal ai",
             "que objetos voce ve", "o que o yolo ve",
             "estado do yolo", "yolo esta pronto"):
        return {"tipo": "visao_yolo_estado"}
    if t in ("instala o yolo", "instalar o yolo",
             "baixa o yolo", "baixar o yolo",
             "ensina o yolo"):
        return {"tipo": "visao_yolo_instalar"}
    return None


def texto_estado(estado):
    estado = estado or {}
    yolo = estado.get("yolo") or {}
    if not estado.get("abertos", True):
        return ("Olhos fechados, Senhor — nao estou "
                "vendo o quarto agora.")
    if yolo.get("erro") and not yolo.get("pronto"):
        return ("YOLO ainda nao pronto, Senhor: %s. "
                "Rosto e corpo seguem de olho."
                % yolo["erro"])
    deteccoes = yolo.get("deteccoes")
    if deteccoes is None:
        return ("YOLO ligado, Senhor, mas ainda sem "
                "leitura fresca do quadro.")
    idade = yolo.get("idade_s")
    quando = ("agora" if idade is not None and idade < 8
              else "na ultima leitura")
    return "Vejo %s, Senhor: %s." % (quando,
                                     resumo(deteccoes))
