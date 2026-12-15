# vigia.py — Ultron v7.4.8 (Modo Vigia)
# v7.4.8: vigia capturando alimenta o ultimo quadro
# em memoria dos olhos (~1x/s, rostos lidos na foto),
# entao foto pedida nao falha "camera ocupada".
# v6.7.8, pedidos do Carlos:
# - Vigia MANUAL: nao restaura sozinho no reinicio nem entra
#   no aprendizado de religar. Estava ligado e reiniciou?
#   Volta desligado, com aviso esperando o comando dele.
# - Rosto CONHECIDO (cadastrado) nao gera foto nem alerta:
#   no maximo registro silencioso no Diario.
# - Rosto DESCONHECIDO: rajada de fotos enquanto estiver na
#   camera, guardando as mais nitidas (teto por episodio),
#   cada uma com versao melhorada (recorte ampliado no rosto,
#   brilho/contraste/nitidez) ao lado da original, registro
#   no Diario e UM aviso na Conversa com a melhor foto e
#   quantas foram guardadas. Clipe por movimento: igual.
# Vigia do espaco do Carlos, tipo camera de seguranca caseira:
# a camera fica observando e SO grava quando tem movimento
# (diferenca de quadros com OpenCV). Continua gravando por ~10 s
# depois que o movimento para e fecha o clipe
# (ultron-vigia-AAAA-MM-DD-HHMMSS.mp4 + miniatura .jpg do mesmo
# nome), na mesma pasta das gravacoes. Quando um rosto aparece,
# tira foto (ultron-rosto-AAAA-MM-DD-HHMMSS.jpg, no maximo uma a
# cada 60 s) e avisa no chat; com opencv-contrib + pessoas
# cadastradas com nome (v6.7.2), avisa QUEM apareceu pelo
# nome, ou rosto desconhecido.
#
# Prioridade da camera (uma captura so, nunca duas):
#   gravacao manual/agendada  >  modo vigia  >  pre-visualizacao
# A gravacao pausa o vigia (que retoma sozinho ao terminar); o
# vigia toma a camera da pre-visualizacao, que passa a mostrar os
# quadros do proprio vigia. Clipe e foto entram no mesmo fluxo de
# envio pro Drive (drive_envio) e da limpeza automatica por idade
# (webcam_gravacao) das outras gravacoes.
#
# Ligado na mao (interruptor na tela, fica salvo e retoma ao abrir
# o Ultron) e/ou dentro de janela agendada em modo vigia
# (agendador). Tudo fica no PC dele — e no Drive dele, se o envio
# estiver ligado. Nada sai pra outro lugar.
#
# Sem Qt: thread propria + ouvintes. O nucleo (MotorVigia) recebe
# quadros e relogio por fora, pra testar com quadros sinteticos.
import os
import threading
import time
from datetime import datetime

import webcam_gravacao

try:
    import rosto as modulo_rosto
except Exception:
    modulo_rosto = None

SILENCIO_PARA_FECHAR_S = 10.0     # grava ate 10 s apos o movimento
INTERVALO_FOTO_ROSTO_S = 60.0     # compatibilidade (antigo anti-spam)
# Rajada do desconhecido (v6.7.8):
INTERVALO_CANDIDATO_S = 0.8       # foto candidata a cada ~0,8 s
MAX_FOTOS_EPISODIO = 6            # teto de pares original+melhorada
DURACAO_MAX_EPISODIO_S = 45.0     # episodio fecha mesmo com ele la
AUSENCIA_PARA_FECHAR_S = 5.0      # sumiu por 5 s: fecha e avisa
ESPERA_ENTRE_EPISODIOS_S = 60.0   # ele continua la: nao enche disco
INTERVALO_DIARIO_CONHECIDO_S = 300.0  # diario silencioso, sem spam
FPS_VIGIA = 10
LARGURA, ALTURA = 640, 480
DICA_OPENCV = ("O modo vigia precisa do OpenCV pra enxergar "
               "movimento. Instale uma vez: sudo apt install "
               "python3-opencv")


def limiar_movimento(sensibilidade):
    """Fracao de pixels mudados que conta como movimento.

    Sensibilidade 1 = so movimento grande (3% do quadro);
    10 = qualquer mexidinha (0,1%). Padrao 5 (~0,55%).
    """
    sensibilidade = max(1, min(10, int(sensibilidade)))
    return 0.03 * (0.001 / 0.03) ** ((sensibilidade - 1) / 9.0)


def detectar_movimento(cv2, anterior_cinza, atual_cinza,
                       sensibilidade=5):
    """(tem_movimento, fracao_mudada). Quadros em cinza, mesmo tamanho."""
    if anterior_cinza is None or atual_cinza is None:
        return False, 0.0
    try:
        diff = cv2.absdiff(anterior_cinza, atual_cinza)
        _limiar, mascara = cv2.threshold(diff, 25, 255,
                                         cv2.THRESH_BINARY)
        mudados = int(cv2.countNonZero(mascara))
        total = int(mascara.shape[0]) * int(mascara.shape[1])
        fracao = mudados / float(total) if total else 0.0
        return fracao >= limiar_movimento(sensibilidade), fracao
    except Exception:
        return False, 0.0


def _nome_unico(pasta, base, extensao):
    caminho = os.path.join(pasta, base + extensao)
    sufixo = 2
    while os.path.exists(caminho):
        caminho = os.path.join(pasta, "%s-%d%s" % (base, sufixo,
                                                    extensao))
        sufixo += 1
    return caminho


class MotorVigia(object):
    """Nucleo testavel: recebe quadros BGR + instante, decide tudo.

    escritor_factory(caminho) -> objeto com write(quadro)/release()
    (padrao: cv2.VideoWriter mp4v). detector_rosto(quadro) ->
    caixas; reconhecedor(recorte) -> (reconhecido|None, confianca).
    salvar_imagem(caminho, quadro) -> bool (padrao cv2.imwrite).
    """

    def __init__(self, cv2=None, pasta_destino=None,
                 caminho_config=None, sensibilidade=None,
                 escritor_factory=None, detector_rosto=None,
                 reconhecedor=None, salvar_imagem=None,
                 ao_evento=None, silencio_s=SILENCIO_PARA_FECHAR_S,
                 intervalo_foto_s=INTERVALO_FOTO_ROSTO_S):
        self._cv2 = cv2
        self.pasta_destino = pasta_destino
        self.caminho_config = caminho_config
        self._sensibilidade_fixa = sensibilidade
        self._escritor_factory = escritor_factory
        self._detector_rosto = detector_rosto
        self._reconhecedor = reconhecedor
        self._salvar_imagem = salvar_imagem
        self._ao_evento = ao_evento or (lambda evento: None)
        self.silencio_s = float(silencio_s)
        self.intervalo_foto_s = float(intervalo_foto_s)
        self._anterior_cinza = None
        self._escritor = None
        self.clipe_atual = None
        self._ultimo_movimento = None
        self._ultima_foto_rosto = None
        self._ultima_checagem_rosto = None
        self.clipes_fechados = []
        self.fotos_rosto = []
        # Rajada do desconhecido + diario do conhecido.
        self._episodio = None       # {inicio, ultimo_visto, candidatos}
        self._proximo_episodio_em = 0.0
        self._ultimo_candidato_em = 0.0
        self._diario_conhecido_em = {}

    # ---- configuracao ----
    def sensibilidade(self):
        if self._sensibilidade_fixa is not None:
            return max(1, min(10, int(self._sensibilidade_fixa)))
        cfg = webcam_gravacao.carregar_config(self.caminho_config)
        return int(cfg.get("sensibilidade_vigia") or 5)

    def pasta(self):
        if self.pasta_destino:
            return self.pasta_destino
        pasta, _aviso = webcam_gravacao.resolver_pasta_gravacoes(
            caminho_config=self.caminho_config)
        return pasta

    @property
    def gravando_clipe(self):
        return self._escritor is not None

    def _evento(self, evento):
        try:
            self._ao_evento(evento)
        except Exception:
            pass

    # ---- quadro a quadro ----
    def processar_quadro(self, quadro, agora=None):
        """agora = datetime do quadro. Devolve lista de eventos."""
        agora = agora or datetime.now()
        eventos = []
        if quadro is None:
            return eventos
        cv2 = self._cv2
        cinza = None
        movimento = False
        if cv2 is not None:
            try:
                cinza = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)
                cinza = cv2.GaussianBlur(cinza, (5, 5), 0)
                pequeno = cv2.resize(cinza, (320, 240))
            except Exception:
                pequeno = None
            if pequeno is not None:
                movimento, _fracao = detectar_movimento(
                    cv2, self._anterior_cinza, pequeno,
                    self.sensibilidade())
                self._anterior_cinza = pequeno
        instante = agora.timestamp()
        if movimento:
            self._ultimo_movimento = instante
            if not self.gravando_clipe:
                evento = self._abrir_clipe(quadro, agora)
                if evento:
                    eventos.append(evento)
        if self.gravando_clipe:
            try:
                self._escritor.write(quadro)
            except Exception:
                pass
            if (self._ultimo_movimento is not None
                    and instante - self._ultimo_movimento
                    >= self.silencio_s):
                evento = self.fechar_clipe(agora)
                if evento:
                    eventos.append(evento)
        evento_rosto = self._verificar_rosto(quadro, agora)
        if evento_rosto:
            eventos.append(evento_rosto)
        for evento in eventos:
            self._evento(evento)
        return eventos

    def _abrir_clipe(self, quadro, agora):
        pasta = self.pasta()
        try:
            os.makedirs(pasta, exist_ok=True)
        except Exception as exc:
            return {"tipo": "vigia_erro",
                    "erro": "Não consegui usar a pasta %s: %s"
                            % (pasta, exc)}
        base = "ultron-vigia-" + agora.strftime("%Y-%m-%d-%H%M%S")
        caminho = _nome_unico(pasta, base, ".mp4")
        try:
            if self._escritor_factory is not None:
                escritor = self._escritor_factory(caminho)
            else:
                altura, largura = quadro.shape[:2]
                fourcc = self._cv2.VideoWriter_fourcc(*"mp4v")
                escritor = self._cv2.VideoWriter(
                    caminho, fourcc, float(FPS_VIGIA),
                    (int(largura), int(altura)))
                if not escritor.isOpened():
                    escritor.release()
                    return {"tipo": "vigia_erro",
                            "erro": "OpenCV não conseguiu criar o "
                                    "clipe (codec mp4v)."}
        except Exception as exc:
            return {"tipo": "vigia_erro",
                    "erro": "Não consegui abrir o clipe: %s" % exc}
        self._escritor = escritor
        self.clipe_atual = caminho
        # Miniatura do momento (mesmo nome, .jpg) pro resumo do dia.
        miniatura = caminho[:-4] + ".jpg"
        self._salvar(miniatura, quadro)
        return {"tipo": "vigia_clipe_iniciado", "arquivo": caminho,
                "miniatura": miniatura,
                "quando": agora.isoformat(timespec="seconds")}

    def fechar_clipe(self, agora=None):
        if not self.gravando_clipe:
            return None
        caminho = self.clipe_atual
        try:
            self._escritor.release()
        except Exception:
            pass
        self._escritor = None
        self.clipe_atual = None
        self._ultimo_movimento = None
        self.clipes_fechados.append(caminho)
        self._pos_arquivo(caminho)
        return {"tipo": "vigia_clipe_fechado", "arquivo": caminho,
                "quando": (agora or datetime.now()).isoformat(
                    timespec="seconds")}

    # ---- rosto: conhecido silencioso, desconhecido em rajada ----
    def _reconhecer_caixa(self, quadro, caixa):
        """(nome|None, reconhecido True/False/None)."""
        if self._reconhecedor is None:
            return None, None
        try:
            resultado = self._reconhecedor(quadro, caixa)
        except Exception:
            return None, None
        if isinstance(resultado, (tuple, list)) \
                and len(resultado) == 3:
            nome, _conf, reconhecido = resultado
            return (nome or None), reconhecido
        if isinstance(resultado, (tuple, list)) \
                and len(resultado) == 2:
            primeiro, _conf = resultado
            if isinstance(primeiro, str) and primeiro:
                return primeiro, True
            return None, primeiro
        return None, None

    def _pontuar_candidato(self, quadro, caixa):
        """Nitidez (variancia do laplaciano no rosto) + tamanho
        do rosto + brilho saudavel. Maior = melhor foto."""
        x, y, w, h = [int(v) for v in caixa]
        area = float(max(1, w) * max(1, h))
        pontos = min(area / 40000.0, 2.0)
        if self._cv2 is None:
            return pontos
        try:
            cv2 = self._cv2
            altura, largura = quadro.shape[:2]
            x0, y0 = max(0, x), max(0, y)
            x1 = min(largura, x + w)
            y1 = min(altura, y + h)
            recorte = quadro[y0:y1, x0:x1]
            if recorte.size == 0:
                return pontos
            cinza = cv2.cvtColor(recorte, cv2.COLOR_BGR2GRAY)
            nitidez = float(cv2.Laplacian(
                cinza, cv2.CV_64F).var())
            pontos += min(nitidez / 300.0, 4.0)
            brilho = float(cinza.mean())
            if 60 <= brilho <= 200:
                pontos += 0.5
            elif brilho < 30 or brilho > 235:
                pontos -= 0.5
        except Exception:
            pass
        return pontos

    def _melhorar_foto(self, quadro, caixa):
        """Versao melhorada: recorte ampliado no rosto (com
        margem), contraste (CLAHE/equalize), brilho e nitidez.
        Sem cv2, devolve o quadro como esta."""
        if self._cv2 is None or quadro is None:
            return quadro
        try:
            cv2 = self._cv2
            x, y, w, h = [int(v) for v in caixa]
            altura, largura = quadro.shape[:2]
            margem_x, margem_y = int(w * 0.45), int(h * 0.55)
            x0 = max(0, x - margem_x)
            y0 = max(0, y - margem_y)
            x1 = min(largura, x + w + margem_x)
            y1 = min(altura, y + h + margem_y)
            recorte = quadro[y0:y1, x0:x1]
            if recorte.size == 0:
                return quadro
            # Amplia ate ~900 px no lado maior (sem exagerar).
            lado = max(recorte.shape[:2])
            if lado < 900:
                escala = min(3.0, 900.0 / float(lado))
                recorte = cv2.resize(
                    recorte,
                    (int(recorte.shape[1] * escala),
                     int(recorte.shape[0] * escala)),
                    interpolation=cv2.INTER_CUBIC)
            # Contraste no canal de luz (LAB) + brilho leve.
            try:
                lab = cv2.cvtColor(recorte, cv2.COLOR_BGR2LAB)
                canais = list(cv2.split(lab))
                clahe = cv2.createCLAHE(clipLimit=2.0,
                                        tileGridSize=(8, 8))
                canais[0] = clahe.apply(canais[0])
                recorte = cv2.cvtColor(cv2.merge(canais),
                                       cv2.COLOR_LAB2BGR)
            except Exception:
                recorte = cv2.convertScaleAbs(
                    recorte, alpha=1.12, beta=8)
            # Nitidez (unsharp mask leve).
            borrado = cv2.GaussianBlur(recorte, (0, 0), 3)
            recorte = cv2.addWeighted(recorte, 1.5, borrado,
                                      -0.5, 0)
            return recorte
        except Exception:
            return quadro

    def _verificar_rosto(self, quadro, agora):
        instante = agora.timestamp()
        # Episodio aberto e desconhecido sumiu: fecha e avisa.
        if self._episodio is not None and instante \
                - self._episodio["ultimo_visto"] \
                >= AUSENCIA_PARA_FECHAR_S:
            return self._fechar_episodio(agora)
        if (self._ultima_checagem_rosto is not None
                and instante - self._ultima_checagem_rosto < 0.5):
            return None
        self._ultima_checagem_rosto = instante
        if self._detector_rosto is not None:
            caixas = self._detector_rosto(quadro) or []
        elif self._cv2 is not None and modulo_rosto is not None:
            caixas = modulo_rosto.detectar_rostos(self._cv2, quadro)
        else:
            caixas = []
        if not caixas:
            return None
        desconhecido = None
        evento_conhecido = None
        for caixa in caixas:
            nome, reconhecido = self._reconhecer_caixa(
                quadro, caixa)
            if reconhecido is True:
                # Conhecido: SEM foto, SEM alerta. So diario
                # silencioso, no maximo 1x a cada 5 min/pessoa.
                chave = nome or "rosto conhecido"
                ultimo = self._diario_conhecido_em.get(chave, 0)
                if instante - ultimo \
                        >= INTERVALO_DIARIO_CONHECIDO_S:
                    self._diario_conhecido_em[chave] = instante
                    quem = nome or "Rosto conhecido"
                    evento_conhecido = {
                        "tipo": "vigia_rosto_conhecido",
                        "nome": nome, "reconhecido": True,
                        "texto_diario": (
                            "%s passou pela câmera às %s "
                            "(conhecido: sem foto, sem alerta)."
                            % (quem, agora.strftime("%H:%M"))),
                        "quando": agora.isoformat(
                            timespec="seconds")}
            elif desconhecido is None:
                # False = desconhecido; None = sem reconhecedor
                # (ninguem cadastrado/contrib faltando): trata
                # como desconhecido, que e o que ele e pra nos.
                desconhecido = caixa
        if desconhecido is None:
            return evento_conhecido
        # Rajada: candidato a cada ~0,8 s, guarda os melhores.
        if self._episodio is None:
            if instante < self._proximo_episodio_em:
                return evento_conhecido
            self._episodio = {"inicio": instante,
                              "ultimo_visto": instante,
                              "candidatos": []}
        episodio = self._episodio
        episodio["ultimo_visto"] = instante
        if instante - self._ultimo_candidato_em \
                >= INTERVALO_CANDIDATO_S:
            self._ultimo_candidato_em = instante
            try:
                copia = quadro.copy()
            except Exception:
                copia = quadro
            episodio["candidatos"].append({
                "quadro": copia, "caixa": tuple(desconhecido),
                "quando": agora,
                "pontos": self._pontuar_candidato(
                    quadro, desconhecido)})
            # Memoria sob controle: fica so com os melhores
            # (com folga pra escolher no fechamento).
            if len(episodio["candidatos"]) > MAX_FOTOS_EPISODIO * 3:
                episodio["candidatos"].sort(
                    key=lambda c: c["pontos"], reverse=True)
                episodio["candidatos"] = \
                    episodio["candidatos"][:MAX_FOTOS_EPISODIO * 2]
        if instante - episodio["inicio"] \
                >= DURACAO_MAX_EPISODIO_S:
            return self._fechar_episodio(agora)
        return evento_conhecido

    def _fechar_episodio(self, agora=None):
        """Salva as fotos mais nitidas (original + melhorada),
        registra o ultimo desconhecido e devolve UM evento de
        aviso. Sem candidato, nao avisa nada."""
        episodio, self._episodio = self._episodio, None
        if not episodio or not episodio["candidatos"]:
            return None
        agora = agora or datetime.now()
        self._proximo_episodio_em = \
            agora.timestamp() + ESPERA_ENTRE_EPISODIOS_S
        candidatos = sorted(episodio["candidatos"],
                            key=lambda c: c["pontos"],
                            reverse=True)[:MAX_FOTOS_EPISODIO]
        melhor = candidatos[0]
        candidatos.sort(key=lambda c: c["quando"])
        pasta = self.pasta()
        try:
            os.makedirs(pasta, exist_ok=True)
        except Exception:
            pass
        salvas = []
        for indice, candidato in enumerate(candidatos, 1):
            quando = candidato["quando"]
            base = "ultron-rosto-" + quando.strftime(
                "%Y-%m-%d-%H%M%S") + "-%02d" % indice
            caminho = _nome_unico(pasta, base, ".jpg")
            if not self._salvar(caminho, candidato["quadro"]):
                continue
            melhorada = caminho[:-4] + "-melhorada.jpg"
            self._salvar(melhorada, self._melhorar_foto(
                candidato["quadro"], candidato["caixa"]))
            salvas.append({"arquivo": caminho,
                           "melhorada": melhorada,
                           "quando": quando,
                           "pontos": candidato["pontos"]})
            self.fotos_rosto.append(caminho)
        if not salvas:
            return None
        # Melhor foto = a mais nitida (pela pontuacao).
        melhor_salva = max(salvas, key=lambda f: f["pontos"])
        self._ultima_foto_rosto = agora.timestamp()
        for foto in salvas:
            self._pos_arquivo(foto["arquivo"])
            self._pos_arquivo(foto["melhorada"])
        if modulo_rosto is not None:
            try:
                modulo_rosto.registrar_ultimo_desconhecido(
                    melhor_salva["arquivo"],
                    melhorada=melhor_salva["melhorada"],
                    quantidade=len(salvas),
                    quando=melhor_salva["quando"].isoformat(
                        timespec="seconds"))
            except Exception:
                pass
        hora = melhor_salva["quando"].strftime("%H:%M:%S")
        texto = (
            "Rosto desconhecido na câmera às %s, Carlos — "
            "guardei %d foto(s) (as mais nítidas), cada uma "
            "com a versão melhorada do rosto ao lado. Melhor "
            "foto: %s (melhorada: %s). Se você conhece, diz "
            "'esse é meu pai' ou 'cadastra esse como <nome>' "
            "que eu cadastro pela foto."
            % (hora, len(salvas), melhor_salva["arquivo"],
               melhor_salva["melhorada"]))
        return {"tipo": "vigia_rosto",
                "arquivo": melhor_salva["arquivo"],
                "melhorada": melhor_salva["melhorada"],
                "arquivos": [f["arquivo"] for f in salvas],
                "melhoradas": [f["melhorada"] for f in salvas],
                "quantidade": len(salvas),
                "reconhecido": False, "nome": None,
                "texto": texto,
                "texto_diario": (
                    "Desconhecido na câmera às %s: %d foto(s) "
                    "guardada(s) + melhoradas. Melhor: %s"
                    % (hora, len(salvas),
                       melhor_salva["melhorada"])),
                "quando": melhor_salva["quando"].isoformat(
                    timespec="seconds")}

    def fechar(self, agora=None):
        """Parar o vigia no meio da rajada nao perde as fotos."""
        evento = self._fechar_episodio(agora)
        if evento:
            self._evento(evento)
        return evento

    def _salvar(self, caminho, quadro):
        try:
            if self._salvar_imagem is not None:
                return bool(self._salvar_imagem(caminho, quadro))
            if self._cv2 is not None:
                return bool(self._cv2.imwrite(caminho, quadro))
        except Exception:
            pass
        return False

    def _pos_arquivo(self, caminho):
        # Mesmo fluxo das outras gravacoes: fila do Drive (se
        # ligado) + limpeza automatica por idade (protegendo o
        # arquivo que acabou de fechar).
        try:
            import drive_envio
            drive_envio.enfileirar_se_ativado(
                caminho, caminho_config=self.caminho_config)
        except Exception:
            pass
        try:
            webcam_gravacao.limpar_gravacoes_antigas(
                pasta=os.path.dirname(caminho),
                protegidos=[caminho],
                caminho_config=self.caminho_config)
        except Exception:
            pass


# ------------------------------------------------------------------
# Servico: thread + camera + fontes (manual / agendamento)
# ------------------------------------------------------------------
class ServicoVigia(object):
    def __init__(self, dispositivo=webcam_gravacao.DISPOSITIVO_VIDEO,
                 caminho_config=None, captura_factory=None,
                 motor_factory=None):
        self.dispositivo = dispositivo
        self.caminho_config = caminho_config
        self._captura_factory = captura_factory
        self._motor_factory = motor_factory
        self._lock = threading.RLock()
        self._ouvintes = []
        self._ouvintes_quadro = []
        self.fontes = set()          # {"manual", "agendamento:<id>"}
        self.estado = "desligado"    # desligado|vigiando|pausado|erro
        self.ultimo_erro = ""
        self._parar = threading.Event()
        self._thread = None
        self.motor = None
        # Gravacao manual/agendada tem prioridade: ela chama o
        # liberador antes de abrir a camera; ao parar, retomamos.
        webcam_gravacao.registrar_liberador_camera(
            self._pausar_para_gravacao, para=("gravacao",))
        try:
            gravador = webcam_gravacao.obter_gravador()
            gravador.adicionar_ouvinte(self._ao_evento_gravador)
        except Exception:
            pass

    # ---- ouvintes ----
    def adicionar_ouvinte(self, funcao):
        with self._lock:
            if funcao not in self._ouvintes:
                self._ouvintes.append(funcao)

    def adicionar_ouvinte_quadro(self, funcao):
        """Pre-visualizacao: recebe quadros do vigia (sem 2a captura)."""
        with self._lock:
            if funcao not in self._ouvintes_quadro:
                self._ouvintes_quadro.append(funcao)

    def remover_ouvinte_quadro(self, funcao):
        with self._lock:
            if funcao in self._ouvintes_quadro:
                self._ouvintes_quadro.remove(funcao)

    def _avisar(self, evento):
        with self._lock:
            ouvintes = list(self._ouvintes)
        for funcao in ouvintes:
            try:
                funcao(evento)
            except Exception:
                pass

    @property
    def ligado(self):
        return bool(self.fontes)

    @property
    def vigiando(self):
        return self.estado == "vigiando"

    # ---- ligar / desligar por fonte ----
    def ligar_fonte(self, fonte):
        """(ok, mensagem). fonte: 'manual' ou 'agendamento:<id>'."""
        if modulo_rosto is None or not modulo_rosto.tem_opencv():
            if self._captura_factory is None:
                self.estado = "erro"
                self.ultimo_erro = DICA_OPENCV
                return False, DICA_OPENCV
        with self._lock:
            self.fontes.add(fonte)
            if fonte == "manual":
                webcam_gravacao.atualizar_config(
                    self.caminho_config, modo_vigia=True)
        mensagem = self._tentar_iniciar()
        return True, mensagem

    def desligar_fonte(self, fonte):
        with self._lock:
            self.fontes.discard(fonte)
            if fonte == "manual":
                webcam_gravacao.atualizar_config(
                    self.caminho_config, modo_vigia=False)
            restam = bool(self.fontes)
        if not restam:
            self._parar_thread()
            self.estado = "desligado"
            self._avisar({"tipo": "vigia_desligado"})
        return True, ""

    def alternar_manual(self):
        if "manual" in self.fontes:
            self.desligar_fonte("manual")
            return True, "Vigia desligado, Senhor."
        ok, mensagem = self.ligar_fonte("manual")
        if ok:
            return True, mensagem or "Vigia ligado, Senhor."
        return False, mensagem

    def retomar_se_estava_ligado(self):
        """Vigia MANUAL (v6.7.8): nunca religa sozinho.

        Se estava ligado antes de fechar/reiniciar, volta
        DESLIGADO, limpa a marca salva e devolve o aviso pra
        Conversa — so liga quando o Carlos mandar.
        """
        cfg = webcam_gravacao.carregar_config(self.caminho_config)
        if cfg.get("modo_vigia"):
            webcam_gravacao.atualizar_config(
                self.caminho_config, modo_vigia=False)
            return True, (
                "O Modo Vigia estava ligado antes, Carlos, mas "
                "deixei ele desligado como você prefere — ele "
                "só liga quando você mandar ('liga o modo "
                "vigia').")
        return True, ""

    # ---- prioridade da gravacao ----
    def _pausar_para_gravacao(self):
        if not self.ligado:
            return
        self._parar_thread()
        self.estado = "pausado"
        self._avisar({"tipo": "vigia_pausado",
                      "texto": "Modo vigia pausado: a gravação "
                               "manual/agendada tomou a câmera. "
                               "Retoma sozinho ao terminar."})

    def _ao_evento_gravador(self, evento):
        if evento.get("tipo") in ("parado", "erro") and self.ligado \
                and self.estado == "pausado":
            self._tentar_iniciar()

    # ---- thread da camera ----
    def _tentar_iniciar(self):
        gravador = None
        try:
            gravador = webcam_gravacao.obter_gravador()
        except Exception:
            pass
        if gravador is not None and gravador.ocupado:
            self.estado = "pausado"
            self._avisar({"tipo": "vigia_pausado",
                          "texto": "Modo vigia esperando: há uma "
                                   "gravação em andamento (ela tem "
                                   "prioridade)."})
            return "Vigia ligado, Senhor. Esperando a gravação."
        # O vigia toma a camera da pre-visualizacao (que passa a
        # mostrar os quadros daqui).
        webcam_gravacao.liberar_camera_para("vigia")
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                self.estado = "vigiando"
                return ""
            self._parar = threading.Event()
            self._thread = threading.Thread(
                target=self._rodar, daemon=True)
            self._thread.start()
        return ""

    def _parar_thread(self):
        self._parar.set()
        thread = self._thread
        if thread is not None and thread.is_alive() \
                and thread is not threading.current_thread():
            thread.join(timeout=3)
        self._thread = None
        if self.motor is not None:
            try:
                self.motor.fechar_clipe()
            except Exception:
                pass

    def _criar_motor(self, cv2):
        if self._motor_factory is not None:
            return self._motor_factory(cv2)
        # Recarrega o modelo se o cadastro mudar com o vigia ligado
        # (cache pelo mtime do arquivo do modelo).
        cache = {"mtime": None, "reconhecedor": None}

        def reconhecer(quadro, caixa):
            if modulo_rosto is None:
                return None, None, None
            caminho_modelo = os.path.join(
                modulo_rosto.pasta_cadastro(), "modelo_lbph.yml")
            try:
                mtime = os.path.getmtime(caminho_modelo)
            except Exception:
                mtime = None
            if mtime != cache["mtime"]:
                cache["mtime"] = mtime
                cache["reconhecedor"] = \
                    modulo_rosto.carregar_reconhecedor(cv2)
            if cache["reconhecedor"] is None:
                return None, None, None
            recorte = modulo_rosto.recorte_cinza(cv2, quadro, caixa)
            # v7.6.3: certeza alta tambem no vigia
            # (qualidade + luz + quadros consistentes);
            # fraco/deitado/escuro = sem nome.
            qualidade = modulo_rosto.qualidade_rosto(
                quadro, caixa)
            brilho_nome = qualidade.get("brilho_rosto")
            if brilho_nome is None:
                brilho_nome = modulo_rosto.brilho_medio(
                    quadro)
            nome, conf, reconhecido = \
                modulo_rosto.reconhecer_pessoa(
                    cv2, cache["reconhecedor"], recorte,
                    brilho=brilho_nome,
                    qualidade_boa=qualidade.get("boa"))
            import time as _tempo_vigia
            if nome and reconhecido:
                if not modulo_rosto.confirmador_nome()\
                        .observar(nome, caixa,
                                  _tempo_vigia.time()):
                    nome, reconhecido = None, False
            elif caixa:
                modulo_rosto.confirmador_nome().observar(
                    "", caixa, _tempo_vigia.time())
            try:
                modulo_rosto.registrar_identidade_atual(
                    nome, reconhecido, confianca=conf,
                    brilho=brilho_nome,
                    qualidade_boa=qualidade.get("boa"))
            except Exception:
                pass
            return nome, conf, reconhecido

        return MotorVigia(cv2=cv2, caminho_config=self.caminho_config,
                          reconhecedor=reconhecer,
                          ao_evento=self._avisar)

    def _rodar(self):
        cv2 = None
        captura = None
        try:
            cv2 = (modulo_rosto.importar_cv2()
                   if modulo_rosto is not None else None)
            if cv2 is None:
                raise ImportError("rosto.py nao carregou")
        except Exception:
            if self._captura_factory is None:
                self.estado = "erro"
                self.ultimo_erro = DICA_OPENCV
                self._avisar({"tipo": "vigia_erro",
                              "erro": DICA_OPENCV})
                return
        try:
            if self._captura_factory is not None:
                captura = self._captura_factory()
            else:
                captura = cv2.VideoCapture(self.dispositivo)
                if not captura.isOpened():
                    captura.release()
                    self.estado = "erro"
                    self.ultimo_erro = (
                        "Não consegui abrir a webcam em %s pro modo "
                        "vigia (desligada ou ocupada?)."
                        % self.dispositivo)
                    self._avisar({"tipo": "vigia_erro",
                                  "erro": self.ultimo_erro})
                    return
                try:
                    captura.set(cv2.CAP_PROP_FRAME_WIDTH, LARGURA)
                    captura.set(cv2.CAP_PROP_FRAME_HEIGHT, ALTURA)
                    captura.set(cv2.CAP_PROP_FPS, FPS_VIGIA)
                except Exception:
                    pass
            self.motor = self._criar_motor(cv2)
            self.estado = "vigiando"
            self.ultimo_erro = ""
            self._avisar({"tipo": "vigia_ligado"})
            intervalo = 1.0 / FPS_VIGIA
            ultimo_quadro_tela = 0.0
            falhas = 0
            while not self._parar.is_set():
                inicio = time.monotonic()
                ok, quadro = captura.read()
                if not ok or quadro is None:
                    falhas += 1
                    if falhas > 50:
                        self.estado = "erro"
                        self.ultimo_erro = (
                            "A webcam parou de entregar imagem pro "
                            "modo vigia.")
                        self._avisar({"tipo": "vigia_erro",
                                      "erro": self.ultimo_erro})
                        break
                    self._parar.wait(0.05)
                    continue
                falhas = 0
                self.motor.processar_quadro(quadro, datetime.now())
                # v7.4.8: foto pedida sai do quadro de
                # quem captura (~1x/s, so memoria).
                if inicio - getattr(
                        self, "_ultimo_quadro_olhos",
                        0.0) >= 1.0:
                    self._ultimo_quadro_olhos = inicio
                    try:
                        import olhos as _olhos_vigia
                        _olhos_vigia.\
                            registrar_quadro_captura(
                                quadro, rostos=None,
                                fonte="vigia")
                    except Exception:
                        pass
                # Pre-visualizacao recebe ~5 quadros/s do vigia.
                if inicio - ultimo_quadro_tela >= 0.2:
                    ultimo_quadro_tela = inicio
                    with self._lock:
                        ouvintes = list(self._ouvintes_quadro)
                    for funcao in ouvintes:
                        try:
                            funcao(quadro)
                        except Exception:
                            pass
                restante = intervalo - (time.monotonic() - inicio)
                if restante > 0:
                    self._parar.wait(restante)
        except Exception as exc:
            self.estado = "erro"
            self.ultimo_erro = "Erro no modo vigia: %s" % exc
            self._avisar({"tipo": "vigia_erro",
                          "erro": self.ultimo_erro})
        finally:
            if self.motor is not None:
                try:
                    self.motor.fechar()
                except Exception:
                    pass
                try:
                    self.motor.fechar_clipe()
                except Exception:
                    pass
            if captura is not None:
                try:
                    captura.release()
                except Exception:
                    pass
            if self.estado == "vigiando":
                self.estado = "pausado" if self.ligado else "desligado"


# ------------------------------------------------------------------
# Resumo do dia (miniaturas)
# ------------------------------------------------------------------
def momentos_do_dia(pasta=None, caminho_config=None, dia=None):
    """[{miniatura, arquivo, hora}] de hoje, mais novo primeiro.

    Miniatura de clipe = ultron-vigia-...jpg (abre o .mp4 do mesmo
    nome); foto de rosto = ultron-rosto-...jpg (abre ela mesma).
    """
    if pasta is None:
        pasta, _aviso = webcam_gravacao.resolver_pasta_gravacoes(
            caminho_config=caminho_config)
    dia = dia or datetime.now().date()
    momentos = []
    try:
        nomes = os.listdir(pasta)
    except Exception:
        return momentos
    for nome in nomes:
        if not (nome.startswith("ultron-vigia-")
                or nome.startswith("ultron-rosto-")):
            continue
        if not nome.endswith(".jpg"):
            continue
        caminho = os.path.join(pasta, nome)
        try:
            info = os.stat(caminho)
        except Exception:
            continue
        quando = datetime.fromtimestamp(info.st_mtime)
        if quando.date() != dia:
            continue
        if nome.startswith("ultron-vigia-"):
            clipe = caminho[:-4] + ".mp4"
            arquivo = clipe if os.path.isfile(clipe) else caminho
            tipo = "movimento"
        else:
            arquivo = caminho
            tipo = "rosto"
        momentos.append({"miniatura": caminho, "arquivo": arquivo,
                         "hora": quando.strftime("%H:%M"),
                         "quando": quando, "tipo": tipo})
    momentos.sort(key=lambda m: m["quando"], reverse=True)
    return momentos


# ------------------------------------------------------------------
# Singleton + chat
# ------------------------------------------------------------------
_vigia = None
_lock_singleton = threading.RLock()


def obter_vigia():
    global _vigia
    with _lock_singleton:
        if _vigia is None:
            _vigia = ServicoVigia()
        return _vigia


def definir_vigia(vigia):
    global _vigia
    with _lock_singleton:
        _vigia = vigia


def executar_comando_chat(texto, vigia=None):
    """'liga/desliga o modo vigia'. (atendido, resposta)."""
    t = webcam_gravacao._sem_acento((texto or "").strip().lower())
    if "vigia" not in t:
        return False, ""
    vigia = vigia or obter_vigia()
    if any(p in t for p in ("desliga", "desativ", "para o", "parar")):
        vigia.desligar_fonte("manual")
        return True, "Vigia desligado, Senhor."
    if any(p in t for p in ("liga", "ativ", "comeca", "inicia")):
        ok, mensagem = vigia.ligar_fonte("manual")
        if ok:
            return True, mensagem or "Vigia ligado, Senhor."
        return True, mensagem
    if any(p in t for p in ("esta", "status", "como")):
        estado = {"vigiando": "vigiando agora",
                  "pausado": "ligado, pausado (gravação em andamento)",
                  "erro": "com erro: " + (vigia.ultimo_erro or ""),
                  "desligado": "desligado"}.get(vigia.estado,
                                                vigia.estado)
        return True, "Modo vigia: %s." % estado
    return False, ""
