# olhos.py — Ultron v7.12.1 (base v7.11.9)
# v7.12.1 (erro real: V4L2 sem abrir repetindo):
# diagnostico de verdade (camera_diag: /dev/video*,
# permissao/grupo video, processo ocupando) e
# indices alternativos tentados um a um (abre + le
# quadro), indice bom lembrado. Causa curta no
# aviso 1x por episodio; religar com backoff,
# olhos sempre on acordado.
# v7.10.8 (erro real 08:57: V4L2 nao abriu e 18
# repeticoes religando acordado): episodio de
# camera fora PERSISTE em disco local (fora do
# zip) — queda/volta do processo nao reseta o
# aviso (1x por episodio, janela 30 min sem ok),
# backoff crescente 2/4/8/15/30/60 s, olhos
# sempre on acordado, nunca desaprende, causa
# curta V4L2/ocupada sem inventar que voltou.
# v7.9.6 (bug real: log camera V4L2 repetido):
# erro de camera resumido 1x por episodio (aviso
# + relatorio), sem spam; religar/abrir de novo
# no mesmo episodio NAO reseta o aviso; olhos
# religam sozinhos enquanto acordado (backoff +
# vigia do modo_vivo) e nunca desaprendem
# (amostras/areas/calibracao intactas).
# v7.6.3 (Carlos dormindo virou Yasmin de madrugada):
# nome so sai do rosto.py com certeza alta (limiar
# estrito + penalidade de luz + qualidade minima +
# 4 quadros consistentes); aqui o brilho do quadro e
# o avancar (releitura da foto nao conta) viajam
# junto e a identidade atual grava brilho/qualidade.
# Fraco/deitado/escuro = pessoa sem nome (presenca e
# movimento da v7.6.2 intactos, mosca nao e pessoa).
# Olhos sempre ligados, so 'dorme' fecha (e zera a
# confirmacao de nome: acordar confirma de novo).
# v7.6.2 (maos levantadas em luz baixa nao vistas +
# 'sensivel ate mosca, sem falso positivo pessoa'):
# presenca_fraca em dois niveis (movimento bruto/
# pequeno nao vira pessoa nem aviso; pessoa so com
# blob plausivel+score; silhueta levantada estatica
# como apoio/incerteza). Em luz baixa, leitura
# intermediaria leve so de movimento (160x120,
# sem Haar) entre leituras cheias: mao devagar nao
# espera 2 s pra acumular. Olhos sempre ligados,
# so 'dorme' fecha; analise lenta/governador alto
# degrada a intermediaria antes de qualquer olho.
# v7.6.1 ("Faz ele detectar movimento"): o
# analisador de presenca fraca agora confirma
# pessoa SEM NOME por movimento localizado
# sustentado (presenca_fraca.py, mesmo quadro
# 160x120 nesta thread, sem custo novo de Haar);
# a leitura sai com movimento=True + area, a
# legenda diz "Vejo movimento de uma pessoa..." e
# estado_movimento() alimenta o comando local
# "tem movimento ai?". Olhos sempre ligados, so
# "dorme" fecha (e apaga o movimento afirmado).
# v7.5.9 ("Faca algo a mais pra reconhecer que tem
# gente"): sem deteccao forte, a fusao de sinais
# fracos (presenca_fraca.py: respiracao localizada,
# cama diferente da vazia aprendida no claro,
# silhueta deitada, borda, Haar girado fraco) roda
# na thread dos olhos em quadro 160x120 e confirma
# pessoa SEM NOME na cama em luz baixa. Haar fraco
# degrada primeiro (a cada 3 leituras, so luz baixa
# e analise rapida); olhos sempre ligados, so
# "dorme" fecha (e apaga a presenca fraca).
# v7.5.8: areas ensinadas do quarto (cama/porta/
# PC/mesa/janela) chegam ao detector de movimento
# e cada leitura de pessoa ganha a area onde esta
# (legenda diz 'na cama', sem inventar nome); caixa
# deitada na cama ensinada confirma no confirmador
# mesmo sem quadro vazio antes. Olhos sempre
# ligados: analise em thread, degrada o girado.
# v7.5.7 (foto dele deitado na cama, luz baixa,
# 'Nao vejo ninguem'): presenca confirmada nao
# oscila — em luz baixa ela persiste por um tempo
# curto apos a ultima prova real (corpo/rosto sem
# nome), sem renovar sozinha; foto pedida rele o
# quadro quando a leitura guardada veio vazia;
# caixa do corpo viaja junto (ensino da cama);
# regiao da cama ensinada chega ao detector de
# movimento. Analise lenta degrada a tentativa
# girada no claro antes de qualquer olho fechar:
# olhos sempre ligados, so 'dorme' fecha.
# v7.5.2: camera sem quadro (1a vez do episodio)
# vira relatorio pra Muse no correio, sem foto.
# v7.4.9: observar_quadro_externo — quem captura pro
# video ao vivo em trechos (video_telegram) entrega o
# quadro e a percepcao/presenca continua igual (mesmos
# callbacks), sem disputar a camera. Fechado por ordem
# dele ("dorme"): ignora.
# v7.4.8 (print Telegram 22:07, ele na rua): foto
# pedida com a PREVIA ativa falhava "camera ocupada
# com a preview" — os olhos cediam a camera, o ultimo
# quadro envelhecia e a foto confessava. Agora quem
# captura (previa/vigia/gravacao OpenCV) alimenta o
# ultimo quadro em memoria (registrar_quadro_captura,
# ~1x/s, so memoria) e a foto sai dele: previa NUNCA
# bloqueia foto. Quadro velho com captura ativa:
# espera curta por quadro fresco da mesma captura;
# so confessa curto se nao houver quadro nenhum
# (camera morta/dormindo). "dorme"/fechar os olhos
# continua fechando: quadro apaga e nao reenche.
# v7.4.6 (prints Telegram 20:44-20:46): foto pedida
# usa o ULTIMO QUADRO dos olhos ja abertos (sem
# reabrir/disputar a camera); camera que falha ao
# religar no reinicio (processo antigo segurando)
# tenta de novo com backoff curto 2/4/8/15/30 s
# (era 60 s cego), avisa curto 1x por episodio e
# nunca desiste em silencio. Olhos sempre ligados:
# so 'dorme'/ordem dele fecha (modo_vivo).
# v7.4.4: ultimo quadro + rostos guardados SO em
# memoria (nunca disco) por poucos segundos, pra
# identificacao dita por ele ("Sou eu"/"e a Yasmin")
# guardar amostra nova do rosto visivel atual.
# Fechar/ceder a camera apaga. Apos retreino, o
# reconhecedor recarrega na proxima leitura.
# v7.4.3: objeto parado nao e pessoa — corpo/rosto sem
# nome so conta com evidencia confirmada (entrada
# observada consistente ou movimento real, rosto.py
# ConfirmadorSemNome); cadeira/roupa/sombra fixa =
# quadro vazio honesto, sem aviso/foto/contagem.
# v7.4.1: multi-rosto de verdade (Carlos e Leila
# juntos, cada um com seu nome ou sem nome) e
# contagem le a lista detalhada daqui (cada
# rosto/corpo = 1 pessoa); camera cedida
# marca leitura PARCIAL (so identidade de quem tomou
# a camera — contagem confessa, nao inventa total).
# Nome fraco ja sai sem nome do rosto.py (limiar
# apertado pra todo nome, nunca Carlos inventado).
# v7.3.9: foto pedida por ele (capturar_foto_pedida)
# usa o MESMO VideoCapture dos olhos, com trava pra
# nao disputar quadro com a thread de percepcao.
# Camera cedida/ocupada ou olhos fechados: confessa,
# sem fingir foto. Sem pedido, conhecido segue nunca
# fotografado aqui.
# v7.3.7: a distancia LBPH viaja junto (identidade
# atual + lista detalhada); fraco de qualquer nome
# sai sem nome (v7.4.1), nunca rosa/Carlos por engano.
# v7.3.6: camera cedida pra previa ao vivo NAO e disputada
# (antes a thread tentava reabrir o VideoCapture por cima
# da previa, falhava e dormia 60 s em 'sem_camera' com a
# tela dizendo 'olhos abertos'). Cedida: percebe pela
# identidade que a previa escreve; previa fechou ->
# devolver_camera() e a percepcao retoma o fluxo proprio.
# Presenca funciona com painel aberto na Protecao, em
# stand-by/pilula e sem aba nenhuma: a thread e do Modo
# Vivo, nao da tela. So 'dorme'/olhos fechados param.
# v7.3.5 (pedido do Carlos): leitura detalhada multi-
# rosto (ao_observar_detalhado) pros avisos de entrada/
# saida no Telegram (presenca_casa.py): reconhecido pelo
# nome, desconhecido com UMA foto, sem gravar video.
# Conhecido nunca e fotografado; quadro continua
# descartado aqui — quem decide foto de desconhecido e
# o detector, com interruptor proprio. Vigia manual
# continua manual e separado.
# v6.7.14: intervalo ajustavel em tempo real pelo governador
# de hardware (PC pesado = olha menos; critico = pausa os
# olhos de percepcao e volta sozinho com folego). Vigia
# manual continua intocado e so manual.
# Os olhos do Ultron: percepcao visual de baixa taxa pela
# webcam (1 quadro a cada 2 s), reaproveitando deteccao e
# reconhecimento do cadastro existente (rosto.py).
#
# REGRA DURA: olhos sao PERCEPCAO, nao gravacao. Nenhum
# quadro e gravado nem fotografado aqui — o quadro vive na
# memoria, vira (nome reconhecido ou '') e e descartado.
# Foto de desconhecido continua sendo SO do Modo Vigia
# manual, nas regras dele. Nada sai do PC.
#
# Camera ocupada (vigia manual, gravacao, preview da tela
# Protecao): os olhos nao brigam pela camera — leem a
# identidade que esses fluxos ja escrevem
# (identidade_atual.json) e percebem por ela. Fechar os
# olhos (interruptor persistido no estado do Modo Vivo)
# para a thread e libera a camera se nada mais usar.
import json
import os
import sys
import threading
import time
from datetime import datetime

INTERVALO_S = 2.0
ESPERA_CAMERA_OCUPADA_S = 10.0
# v7.4.6: backoff curto da camera (reinicio com o
# processo antigo ainda segurando a webcam nao
# pode deixar os olhos mortos por 60 s).
ESPERAS_SEM_CAMERA_S = (2.0, 4.0, 8.0, 15.0, 30.0, 60.0)
# v7.10.8: episodio persistente anti-spam entre
# quedas/restart (estado local, fora do zip).
ARQUIVO_EPISODIO_CAMERA = "camera_episodio_estado.json"
JANELA_AVISO_CAMERA_S = 1800.0
ESPERA_SEM_CAMERA_S = ESPERAS_SEM_CAMERA_S[-1]


def camera_ocupada_por_outro():
    """Vigia manual/gravacao usando a camera agora?"""
    try:
        import vigia
        if vigia.obter_vigia().vigiando:
            return True
    except Exception:
        pass
    try:
        import webcam_gravacao
        if webcam_gravacao.obter_gravador().ocupado:
            return True
    except Exception:
        pass
    return False


# v7.4.8: ultimo quadro de QUEM estiver capturando
# (olhos, previa, vigia, gravacao OpenCV), so em
# memoria. Buffer do modulo: vale mesmo se a instancia
# dos olhos trocar no reinicio/atualizacao, e a foto
# pedida usa o quadro fresco de quem capturou — a
# previa ativa nunca bloqueia a foto. rostos=None =
# "quem capturou nao leu rostos" (a foto le na hora,
# pra legenda honesta); lista = leitura de quem capturou.
_quadro_captura = {"quadro": None, "rostos": None,
                   "quando": 0.0, "brilho": None,
                   "fonte": ""}
_trava_quadro_captura = threading.Lock()


def _copia_quadro(quadro):
    try:
        return quadro.copy()
    except Exception:
        return quadro


def _brilho_quadro(quadro):
    try:
        return float(quadro.mean())
    except Exception:
        return None


def registrar_quadro_captura(quadro, rostos=None,
                             fonte="preview",
                             quando=None):
    """Quem capturou (previa/vigia/gravacao) entrega o
    quadro atual, ~1x/s. So memoria, nunca disco.
    Olhos fechados por ordem dele ("dorme"/"fecha os
    olhos"): nao reenche — foto continua confessando."""
    if quadro is None:
        return False
    try:
        modulo = sys.modules.get("modo_vivo")
        servico = getattr(modulo, "_servico", None) \
            if modulo is not None else None
        olhos = getattr(servico, "_olhos", None) \
            if servico is not None else None
        if olhos is not None and getattr(
                olhos, "_fechado_explicito", False) \
                and not olhos.abertos:
            return False
        if servico is not None and servico.estado.get(
                "dormindo"):
            return False
    except Exception:
        pass
    with _trava_quadro_captura:
        _quadro_captura["quadro"] = _copia_quadro(quadro)
        _quadro_captura["rostos"] = (
            list(rostos) if rostos is not None else None)
        _quadro_captura["quando"] = float(
            quando if quando is not None
            else datetime.now().timestamp())
        _quadro_captura["brilho"] = _brilho_quadro(quadro)
        _quadro_captura["fonte"] = str(fonte or "")
    return True


def quadro_captura(max_idade_s=20.0, agora_ts=None):
    """Copia do ultimo quadro de quem captura, ou None
    se velho/inexistente. Idade protege: quadro de
    captura morta nao vira foto fingida de agora."""
    agora_ts = float(agora_ts if agora_ts is not None
                     else datetime.now().timestamp())
    with _trava_quadro_captura:
        if _quadro_captura["quadro"] is None:
            return None
        idade = agora_ts - _quadro_captura["quando"]
        if idade < 0 or idade > float(max_idade_s):
            return None
        return {"quadro": _copia_quadro(
                    _quadro_captura["quadro"]),
                "rostos": (list(_quadro_captura["rostos"])
                           if _quadro_captura["rostos"]
                           is not None else None),
                "quando": _quadro_captura["quando"],
                "brilho": _quadro_captura["brilho"],
                "fonte": _quadro_captura["fonte"],
                "idade_s": idade}


# v7.15.3: ao vivo da casa lento (foto dele: sala
# rapida, olhos nao). Causa: quadro so renovava na
# percepcao (2 s). Cliente da stream pede quadros
# rapidos por janela curta; a thread dos olhos
# captura sem reconhecimento entre leituras, so
# enquanto alguem assiste. Olhos sempre on, nada
# gravado, percepcao nao atrasa.
_demanda_stream_ate = [0.0]


def pedir_quadros_rapidos(duracao_s=20.0):
    _demanda_stream_ate[0] = max(
        _demanda_stream_ate[0],
        time.time() + max(1.0, float(duracao_s)))
    return _demanda_stream_ate[0]


def stream_rapido_pedido():
    return time.time() < _demanda_stream_ate[0]


def apagar_quadro_captura():
    with _trava_quadro_captura:
        _quadro_captura["quadro"] = None
        _quadro_captura["rostos"] = None
        _quadro_captura["quando"] = 0.0
        _quadro_captura["brilho"] = None
        _quadro_captura["fonte"] = ""


class OlhosUltron(object):
    """Thread de percepcao. ao_observar(nome, agora) recebe
    o nome reconhecido ('' = ninguem/desconhecido) a cada
    leitura. Fontes injetaveis pros testes:
    fonte_quadro() -> quadro ou None; reconhecer(quadro) ->
    nome ou ''; ocupada() -> bool; ler_identidade() -> nome.
    """

    def __init__(self, ao_observar, intervalo_s=INTERVALO_S,
                 fonte_quadro=None, reconhecer=None,
                 ocupada=None, ler_identidade=None,
                 relogio=None, ao_observar_detalhado=None,
                 ao_estado_camera=None, pasta_estado=None,
                 diagnosticar_camera=None):
        self._diagnosticar_camera = diagnosticar_camera
        self._diag_camera = None
        self._causa_camera = ""
        self._indice_camera = None
        self.ao_observar = ao_observar
        self.ao_observar_detalhado = ao_observar_detalhado
        self.intervalo_s = float(intervalo_s)
        self._fonte_quadro = fonte_quadro
        self._reconhecer = reconhecer
        self._ocupada = ocupada or camera_ocupada_por_outro
        self._ler_identidade = ler_identidade
        self.relogio = relogio or datetime.now
        self._parar = threading.Event()
        self._thread = None
        self._captura = None
        self._cv2 = None
        self._reconhecedor = None
        self._reconhecedor_carregado = False
        self._trava_quadro = threading.Lock()
        self.status = "fechados"  # fechados|abertos|ocupada|sem_camera
        self.ultimo_nome = ""
        self._camera_cedida_para = ""  # preview|vigia|gravacao
        self._fundo_movimento = None  # corpo sem rosto
        self._confirmador_sem_nome = None  # v7.4.3
        # v7.5.7 persistencia em luz baixa + custo
        self._presenca_sem_nome_ate = 0.0
        self._ultima_caixa_corpo = None
        self._ultima_analise_ms = 0.0
        self._regiao_cama_cache = (0.0, None)
        self._regioes_cache = (0.0, {})
        self._ultima_area = ""
        # v7.5.9 presenca fraca (sinais combinados)
        self._presenca_fraca = None
        self._fraca_leituras = 0
        self._ultima_evidencia_fraca = {}
        self._fraca_ref_salva_versao = -1
        self._fraca_ref_salva_em = 0.0
        # v7.4.4: ultimo quadro/rostos so em memoria,
        # pra amostra da identificacao dita por ele.
        self._ultimo_quadro = None
        self._ultimos_rostos = []
        self._ultimo_quadro_em = 0.0
        self._ultima_fonte_quadro = ""
        # v7.4.8: fechado por ordem dele ("dorme"/
        # "fecha os olhos") != thread ainda subindo.
        # So o explicito barra foto/quadro externo.
        self._fechado_explicito = False
        self._trava_ultimo_quadro = threading.Lock()
        # v7.4.6: aviso curto 1x por episodio de camera
        # fora (e 1x quando volta), sem spam.
        self.ao_estado_camera = ao_estado_camera
        self._falhas_camera = 0
        self._avisou_sem_camera = False
        # v7.10.8: marcador do episodio em disco.
        self._pasta_estado = pasta_estado
        # v7.19.1 YOLO leve local (pessoas/animais/
        # objetos); rosto/corpo seguem quem nomeia.
        self._yolo = None
        self._yolo_deteccoes = None
        self._yolo_em = 0.0
        self._yolo_erro = ""
        self._yolo_pessoa_seguida = 0
        # v7.19.4: pessoa YOLO confirmada em 2 leituras
        # fica no quadro entre consultas (~4 s); sem
        # isto ela piscava a cada 2 s e o contador de
        # pessoa sustentada zerava pra sempre.
        self._yolo_pessoa_entrada = None
        self._yolo_pessoa_em = 0.0
        # Animal piscando (gato/cachorro some e
        # volta): so lista apos 2 leituras seguidas
        # ou confianca alta (teste completo 18/12).
        self._yolo_animal_seguido = {}

    def _espera_sem_camera(self):
        """Backoff curto progressivo, teto 30 s."""
        indice = min(self._falhas_camera,
                     len(ESPERAS_SEM_CAMERA_S) - 1)
        return ESPERAS_SEM_CAMERA_S[max(0, indice)]

    def _caminho_episodio_camera(self):
        pasta = self._pasta_estado or os.path.dirname(
            os.path.abspath(__file__))
        return os.path.join(
            pasta, ARQUIVO_EPISODIO_CAMERA)

    def _ler_episodio_camera(self):
        try:
            with open(self._caminho_episodio_camera(),
                      "r", encoding="utf-8") as f:
                dados = json.load(f)
            return dados if isinstance(dados, dict) \
                else {}
        except Exception:
            return {}

    def _gravar_episodio_camera(self, dados):
        try:
            caminho = self._caminho_episodio_camera()
            tmp = caminho + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(dados, f)
            os.replace(tmp, caminho)
        except Exception:
            pass

    def _registrar_falha_camera(self):
        self._falhas_camera += 1
        if self._avisou_sem_camera:
            return
        # v7.10.8: mesmo episodio entre quedas do
        # processo: aviso/relatorio 1x na janela,
        # contagem segue no marcador (resumo honesto
        # sem 18 repeticoes).
        agora = self.relogio().timestamp()
        episodio = self._ler_episodio_camera()
        avisado_em = float(
            episodio.get("avisado_em") or 0)
        ultimo_ok = float(episodio.get("ultimo_ok") or 0)
        falhas_total = int(
            episodio.get("falhas") or 0) + 1
        self._falhas_camera = max(
            self._falhas_camera, falhas_total)
        mesmo_episodio = (
            avisado_em > 0
            and ultimo_ok <= avisado_em
            and agora - avisado_em
            < JANELA_AVISO_CAMERA_S)
        self._avisou_sem_camera = True
        # v7.12.1: diagnostico real 1x por episodio
        # (dispositivo/permissao/ocupante), causa
        # curta no aviso e no relatorio — sem chute.
        try:
            if self._diagnosticar_camera is not None:
                self._diag_camera = \
                    self._diagnosticar_camera()
            else:
                import camera_diag as _cd
                self._diag_camera = _cd.diagnosticar()
            self._causa_camera = (
                (self._diag_camera or {}).get(
                    "causa_curta") or "")
        except Exception:
            self._causa_camera = ""
        self._gravar_episodio_camera({
            "avisado_em": (avisado_em if mesmo_episodio
                           else agora),
            "ultimo_ok": ultimo_ok,
            "falhas": falhas_total})
        if mesmo_episodio:
            return
        self._avisar_estado_camera("sem_camera")
        try:
            import log_reinicio as _log_erro
            _log_erro.relatar_erro_async({
                "area": "camera",
                "tentou": "capturar quadro da webcam "
                          "(olhos sempre abertos)",
                "aconteceu": "camera nao entregou "
                             "quadro (V4L2/ocupada)",
                "causa_possivel":
                    self._causa_camera
                    or "camera ocupada por "
                       "outro programa, "
                       "desconectada ou sem "
                       "permissao"})
        except Exception:
            pass

    def resumo_episodio_camera(self):
        """Resumo 1x do episodio de camera fora:
        tentativas contadas, sem repetir log."""
        return ("câmera não abriu (V4L2), %d "
                "tentativa(s) neste episódio%s; "
                "sigo tentando religar sozinho "
                "enquanto acordado, sem desaprender "
                "nada"
                % (int(self._falhas_camera or 0),
                   (" — causa provável: "
                    + self._causa_camera)
                   if self._causa_camera else ""))

    def _registrar_camera_ok(self):
        voltou = self._avisou_sem_camera
        self._falhas_camera = 0
        self._avisou_sem_camera = False
        # v7.10.8: ok real fecha o episodio no disco
        # (so grava se havia episodio, nao a cada
        # quadro); proxima falha avisa 1x de novo.
        episodio = self._ler_episodio_camera()
        if episodio.get("avisado_em") or \
                episodio.get("falhas"):
            self._gravar_episodio_camera({
                "avisado_em": 0,
                "ultimo_ok":
                    self.relogio().timestamp(),
                "falhas": 0})
        if voltou:
            self._avisar_estado_camera("voltou")

    def _avisar_estado_camera(self, estado):
        if self.ao_estado_camera is not None:
            try:
                self.ao_estado_camera(estado)
            except Exception:
                pass

    def definir_intervalo(self, intervalo_s):
        """Governador de hardware: frequencia dos olhos sem
        reiniciar a thread (vale ja na proxima espera)."""
        try:
            self.intervalo_s = max(1.0, min(30.0,
                                            float(intervalo_s)))
        except Exception:
            pass
        return self.intervalo_s

    @property
    def abertos(self):
        return self._thread is not None and \
            self._thread.is_alive()

    def abrir(self):
        self._fechado_explicito = False
        if self.abertos:
            return True
        self._parar = threading.Event()
        self._thread = threading.Thread(
            target=self._rodar, daemon=True,
            name="ultron-olhos")
        # v7.9.6: religar no MESMO episodio (camera
        # nunca voltou) nao reseta aviso/contagem —
        # senao cada religada vira spam novo. So
        # camera ok ou 'dorme' explicito fecha o
        # episodio.
        self._thread.start()
        self.status = "abertos"
        return True

    def _guardar_ultimo_quadro(self, quadro, rostos,
                               fonte="olhos"):
        if quadro is None:
            return
        quando = self.relogio().timestamp()
        with self._trava_ultimo_quadro:
            self._ultimo_quadro = _copia_quadro(quadro)
            self._ultimos_rostos = (
                list(rostos) if rostos is not None
                else None)
            self._ultimo_quadro_em = quando
            self._ultimo_brilho_quadro = \
                _brilho_quadro(quadro)
            self._ultima_fonte_quadro = str(fonte or "")
        # Buffer do modulo tambem: outra instancia
        # (reinicio) e a foto usam o mesmo quadro.
        registrar_quadro_captura(
            quadro, rostos=rostos, fonte=fonte,
            quando=quando)

    def registrar_quadro_externo(self, quadro,
                                 rostos=None,
                                 fonte="preview"):
        """Quadro de quem capturou (previa/vigia/
        gravacao): vira o ultimo quadro dos olhos sem
        disputar a camera. Fechado por ordem dele:
        ignora."""
        if quadro is None or (
                getattr(self, "_fechado_explicito", False)
                and not self.abertos):
            return False
        self._guardar_ultimo_quadro(
            quadro, rostos, fonte=fonte)
        return True

    def ultimo_quadro(self, max_idade_s=15.0):
        """Quadro mais fresco em memoria (olhos ou quem
        estiver capturando: previa/vigia/gravacao) +
        rostos da leitura (None = nao lidos ainda), ou
        None se velho/inexistente. So memoria."""
        # v7.4.8: camera cedida pra previa nao deixa o
        # quadro envelhecer — a previa alimenta o
        # buffer. Thread ainda subindo com previa
        # capturando tambem vale; fechado por ordem
        # dele apaga e nao reenche (fechar()).
        agora_ts = self.relogio().timestamp()
        proprio = None
        with self._trava_ultimo_quadro:
            if self._ultimo_quadro is not None:
                idade = agora_ts - self._ultimo_quadro_em
                if 0 <= idade <= float(max_idade_s):
                    proprio = {
                        "quadro": _copia_quadro(
                            self._ultimo_quadro),
                        "rostos": (
                            list(self._ultimos_rostos)
                            if self._ultimos_rostos
                            is not None else None),
                        "quando": self._ultimo_quadro_em,
                        "brilho": getattr(
                            self, "_ultimo_brilho_quadro",
                            None),
                        "fonte": getattr(
                            self, "_ultima_fonte_quadro",
                            ""),
                        "idade_s": idade}
        externo = quadro_captura(
            max_idade_s=max_idade_s, agora_ts=agora_ts)
        if proprio is None:
            return externo
        if externo is None:
            return proprio
        return (externo if externo["quando"]
                >= proprio["quando"] else proprio)

    def tem_quadro_fresco(self, max_idade_s=20.0):
        return self.ultimo_quadro(
            max_idade_s=max_idade_s) is not None

    def _apagar_ultimo_quadro(self):
        with self._trava_ultimo_quadro:
            self._ultimo_quadro = None
            self._ultimos_rostos = []
            self._ultimo_quadro_em = 0.0
            self._ultima_fonte_quadro = ""
        apagar_quadro_captura()

    def recarregar_reconhecedor(self):
        """Apos amostra nova/retreino: proxima leitura
        carrega o modelo novo do disco."""
        self._reconhecedor = None
        self._reconhecedor_carregado = False

    def fechar(self):
        """Fecha os olhos: para a thread e libera a camera."""
        self._fechado_explicito = True
        # v7.5.9: sem olhar, presenca fraca nao fica
        # afirmada (referencia da cama vazia fica).
        try:
            if self._presenca_fraca is not None:
                self._presenca_fraca.esquecer_presenca()
            self._ultima_evidencia_fraca = {}
            self._yolo_deteccoes = None
            self._yolo_pessoa_seguida = 0
            self._yolo_pessoa_entrada = None
            self._yolo_pessoa_em = 0.0
        except Exception:
            pass
        try:
            # v7.6.3: dormiu = nome confirmado nao vale
            # ao acordar; confirma em quadros de novo.
            import rosto as _rosto_dorme
            _rosto_dorme.confirmador_nome().esquecer()
        except Exception:
            pass
        self._apagar_ultimo_quadro()
        self._parar.set()
        self._camera_cedida_para = ""
        thread = self._thread
        if thread is not None and \
                thread is not threading.current_thread():
            thread.join(timeout=3)
        self._thread = None
        self._liberar_camera()
        self._falhas_camera = 0
        self._avisou_sem_camera = False
        self.status = "fechados"
        self.ultimo_nome = ""

    def soltar_camera(self, para="preview"):
        """Cede a camera pra gravacao/vigia/preview sem
        fechar os olhos: a thread continua e percebe pela
        identidade que esses fluxos escrevem. NAO tenta
        reabrir o dispositivo por cima de quem tomou."""
        self._camera_cedida_para = str(para or "preview")
        # Ultimo quadro fica (idade maxima no uso):
        # foto pedida logo apos a previa abrir ainda
        # sai do quadro real dos olhos.
        self._liberar_camera()
        if self.abertos:
            self.status = "ocupada"

    def devolver_camera(self):
        """Previa fechou: percepcao retoma a camera no
        proximo ciclo (sem esperar timeout nenhum)."""
        self._camera_cedida_para = ""
        if self.abertos and self.status == "ocupada":
            self.status = "abertos"
        return True

    @property
    def camera_cedida_para(self):
        return self._camera_cedida_para

    def _liberar_camera(self):
        captura, self._captura = self._captura, None
        if captura is not None:
            try:
                captura.release()
            except Exception:
                pass

    # ---- fontes reais (webcam + cadastro existente) ----
    def _quadro_real(self):
        if self._cv2 is None:
            import rosto
            self._cv2 = rosto.importar_cv2()
        cv2 = self._cv2
        if self._captura is None:
            # v7.12.1: nao e so o indice 0 — tenta
            # os /dev/video* reais um a um (abre +
            # le quadro), indice bom lembrado.
            import camera_diag as _cd
            diag = self._diag_camera
            if diag is None:
                try:
                    diag = _cd.diagnosticar()
                    self._diag_camera = diag
                except Exception:
                    diag = None
            preferido = self._indice_camera
            if preferido is None:
                preferido = _cd.carregar_indice(
                    self._pasta_estado)
            captura, quadro, indice, _tent = \
                _cd.abrir_captura(
                    cv2, diag=diag,
                    preferido=preferido)
            if captura is None:
                # Proxima tentativa relê o
                # diagnostico (cabo voltou?).
                self._diag_camera = None
                return None
            self._captura = captura
            self._indice_camera = indice
            self._causa_camera = ""
            _cd.salvar_indice(
                indice, self._pasta_estado)
            return quadro
        ok, quadro = self._captura.read()
        if not ok or quadro is None:
            self._liberar_camera()
            self._diag_camera = None
            return None
        return quadro

    def _agora_ts(self):
        try:
            return self.relogio().timestamp()
        except Exception:
            return time.time()

    def _regiao_cama(self):
        """Regiao da cama ensinada ('estou na cama'),
        do config dos avisos, cache curto. None =
        nunca ensinou."""
        agora = time.time()
        quando, regiao = self._regiao_cama_cache
        if agora - quando < 20.0:
            return regiao
        regiao = None
        try:
            import json as _json
            import os as _os
            caminho = _os.environ.get(
                "ULTRON_OLHOS_AVISOS_CONFIG") or \
                _os.path.join(
                    _os.path.dirname(
                        _os.path.abspath(__file__)),
                    "olhos_avisos.json")
            with open(caminho, encoding="utf-8") as f:
                bruto = _json.load(f)
            if isinstance(bruto, dict):
                regiao = bruto.get("regiao_cama")
        except Exception:
            regiao = None
        self._regiao_cama_cache = (agora, regiao)
        return regiao

    def _regioes(self):
        """Areas ensinadas do quarto (v7.5.8), do
        config dos avisos, cache curto. A cama da
        v7.5.7 entra mesmo sem o dict novo."""
        agora = time.time()
        quando, regioes = self._regioes_cache
        if agora - quando < 20.0:
            return regioes
        regioes = {}
        try:
            import presenca_casa as _pc_areas
            regioes = _pc_areas.regioes_conhecidas()
        except Exception:
            cama = self._regiao_cama()
            regioes = {"cama": cama} if cama else {}
        self._regioes_cache = (agora, regioes)
        return regioes

    def _area_da_caixa(self, caixa, quadro):
        try:
            import presenca_casa as _pc_area
            tamanho = (int(quadro.shape[1]),
                       int(quadro.shape[0]))
            return _pc_area.area_da_caixa(
                caixa, tamanho,
                regioes=self._regioes())
        except Exception:
            return ""

    def _fundo(self, rosto):
        if self._fundo_movimento is None:
            self._fundo_movimento = \
                rosto.FundoMovimento()
        try:
            self._fundo_movimento.definir_regiao_cama(
                self._regiao_cama())
            self._fundo_movimento.definir_regioes(
                self._regioes())
        except Exception:
            pass
        return self._fundo_movimento

    def _caminho_referencia_fraca(self):
        import os as _os
        config = _os.environ.get(
            "ULTRON_OLHOS_AVISOS_CONFIG")
        pasta = (_os.path.dirname(_os.path.abspath(config))
                 if config else _os.path.dirname(
                     _os.path.abspath(__file__)))
        return _os.path.join(
            pasta, "presenca_fraca_referencia.bin")

    def _analisador_fraco(self):
        if self._presenca_fraca is None:
            import presenca_fraca as _pf
            analisador = _pf.AnalisadorPresencaFraca()
            try:
                _pf.carregar_referencia(
                    self._caminho_referencia_fraca(),
                    analisador)
            except Exception:
                pass
            self._presenca_fraca = analisador
        return self._presenca_fraca

    def _observar_fraco(self, quadro, brilho,
                        vazio_forte=False,
                        haar_fraco=False, avancar=True):
        """Uma leitura da fusao fraca (v7.5.9). Devolve
        o resultado ou {} se nao der (nunca quebra a
        percepcao forte). Salva a referencia da cama
        vazia quando ela aprende (throttle: primeira
        vez na hora, adaptacao devagar)."""
        try:
            analisador = self._analisador_fraco()
            resultado = analisador.observar(
                quadro, regioes=self._regioes(),
                brilho=brilho, haar_fraco=haar_fraco,
                vazio_forte=vazio_forte, avancar=avancar)
        except Exception:
            return {}
        if avancar:
            resultado = dict(resultado)
            resultado["_quando_ts"] = self._agora_ts()
            self._ultima_evidencia_fraca = resultado
            versao = resultado.get("ref_versao", 0)
            if resultado.get("aprendeu_referencia") \
                    and versao != \
                    self._fraca_ref_salva_versao:
                agora = time.time()
                primeira = self._fraca_ref_salva_versao < 0
                if primeira or agora - \
                        self._fraca_ref_salva_em >= 120.0:
                    try:
                        import presenca_fraca as _pf2
                        if _pf2.salvar_referencia(
                                self._caminho_referencia_fraca(),
                                analisador):
                            self._fraca_ref_salva_versao = \
                                versao
                            self._fraca_ref_salva_em = agora
                    except Exception:
                        pass
        return resultado

    def _pessoa_fraca(self, resultado, quadro):
        """Resultado fraco confirmado -> leitura de
        pessoa SEM nome (mesmo formato do corpo)."""
        caixa = None
        tamanho = None
        try:
            largura = int(quadro.shape[1])
            altura = int(quadro.shape[0])
            tamanho = (largura, altura)
            norm = resultado.get("caixa_norm")
            if norm:
                caixa = (
                    int(norm[0] * largura),
                    int(norm[1] * altura),
                    max(1, int((norm[2] - norm[0])
                               * largura)),
                    max(1, int((norm[3] - norm[1])
                               * altura)))
        except Exception:
            pass
        area = resultado.get("area") or ""
        self._ultima_area = area
        if caixa:
            self._ultima_caixa_corpo = caixa
        return {"nome": "", "reconhecido": False,
                "rosto": False, "corpo": True,
                "pessoa": True, "confirmado": True,
                "presenca_fraca": True,
                "movimento": bool(resultado.get(
                    "movimento_confirmado")),
                "sinais": list(
                    resultado.get("sinais") or []),
                "caixa": caixa,
                "quadro_tamanho": tamanho,
                "area": area}

    def estado_yolo(self):
        idade = None
        if self._yolo_em:
            idade = max(0.0, time.time() - self._yolo_em)
        pronto = False
        try:
            import visao_yolo as _vy
            pronto = _vy.modelo_pronto()
        except Exception:
            pass
        return {"pronto": pronto, "erro": self._yolo_erro,
                "deteccoes": self._yolo_deteccoes,
                "idade_s": idade}

    def _observar_yolo(self, quadro, rostos):
        """YOLO a cada ~4 s (governador degrada ele
        antes dos olhos). Pessoa YOLO so vira presenca
        sem nome apos 2 leituras seguidas e se rosto/
        corpo nao viram ninguem; animal/objeto so
        estado consultavel, sem aviso inventado."""
        agora = time.time()
        tem_pessoa = any(
            isinstance(r, dict) and (
                r.get("reconhecido") or r.get("pessoa")
                or r.get("rosto") or r.get("corpo"))
            for r in (rostos or []))
        if agora - self._yolo_em < 4.0 or \
                self._ultima_analise_ms >= 900:
            # Entre consultas YOLO a pessoa confirmada
            # continua no quadro por ate 6 s (olhos leem
            # a cada ~2 s); a proxima consulta decide.
            if not tem_pessoa and \
                    self._yolo_pessoa_entrada and \
                    agora - self._yolo_pessoa_em < 6.0:
                return [dict(self._yolo_pessoa_entrada)]
            return rostos
        self._yolo_em = agora
        try:
            if self._yolo is None:
                import visao_yolo as _vy
                self._yolo = _vy.DetectorYolo(cv2=self._cv2)
            deteccoes = self._yolo.detectar(quadro)
            self._yolo_erro = self._yolo.erro
            if deteccoes is None:
                self._yolo_pessoa_entrada = None
                return rostos
            _animais = {}
            for _d in deteccoes:
                if _d.get("categoria") == "animal":
                    _animais[_d.get("nome")] = \
                        self._yolo_animal_seguido.get(
                            _d.get("nome"), 0) + 1
            self._yolo_animal_seguido = _animais
            deteccoes = [
                _d for _d in deteccoes
                if _d.get("categoria") != "animal"
                or _animais.get(_d.get("nome"), 0) >= 2
                or (_d.get("confianca") or 0) >= 0.65]
            self._yolo_deteccoes = deteccoes
            pessoas = [d for d in deteccoes
                       if d.get("categoria") == "pessoa"]
            self._yolo_pessoa_seguida = (
                self._yolo_pessoa_seguida + 1
                if pessoas else 0)
            if pessoas and \
                    self._yolo_pessoa_seguida >= 2:
                maior = max(pessoas, key=lambda d:
                            d.get("confianca") or 0)
                tamanho = None
                try:
                    tamanho = (int(quadro.shape[1]),
                               int(quadro.shape[0]))
                except Exception:
                    pass
                self._yolo_pessoa_entrada = {
                    "nome": "", "reconhecido": False,
                    "rosto": False, "corpo": True,
                    "pessoa": True, "confirmado": True,
                    "yolo": True,
                    "caixa": maior.get("caixa"),
                    "quadro_tamanho": tamanho,
                    "area": self._area_da_caixa(
                        maior.get("caixa"), quadro)}
                self._yolo_pessoa_em = agora
                if not tem_pessoa:
                    return [dict(
                        self._yolo_pessoa_entrada)]
                # v7.19.9 mascara: rosto sem nome no
                # quadro nao pode esconder o corpo.
                # Cola a caixa do corpo YOLO na unica
                # pessoa (ou na que contem o rosto),
                # pra fusao corpo/andar/celular/
                # continuidade decidir sem ver rosto.
                try:
                    caixa_y = maior.get("caixa")
                    alvos = [r for r in (rostos or [])
                             if isinstance(r, dict)
                             and not r.get("caixa_corpo")
                             and (r.get("rosto")
                                  or r.get("pessoa")
                                  or r.get("reconhecido"))]
                    escolhido = None
                    if len(alvos) == 1:
                        escolhido = alvos[0]
                    elif caixa_y:
                        x, y, w, h = [float(v) for v in
                                      caixa_y[:4]]
                        dentro = []
                        for r in alvos:
                            cx_r = r.get("caixa")
                            if not cx_r:
                                continue
                            rx, ry, rw, rh = [
                                float(v) for v in
                                cx_r[:4]]
                            if x <= rx + rw / 2.0 <= x + w \
                                    and y <= ry + rh / 2.0 \
                                    <= y + h:
                                dentro.append(r)
                        if len(dentro) == 1:
                            escolhido = dentro[0]
                    if escolhido is not None and caixa_y:
                        escolhido["caixa_corpo"] = caixa_y
                        escolhido["quadro_tamanho"] = \
                            tamanho
                        escolhido["yolo_corpo"] = True
                except Exception:
                    pass
            else:
                self._yolo_pessoa_entrada = None
                self._yolo_pessoa_em = 0.0
        except Exception:
            self._yolo_erro = "YOLO indisponivel"
            self._yolo_pessoa_entrada = None
        return rostos

    def _observar_parcial(self, quadro, rostos):
        """Mao/tatuagem/pedaco do corpo (v7.19.9):
        descritor numerico local anexado a pessoa do
        quadro, ou candidato parcial quando so isso
        aparece. Quem nomeia/aprende e a fusao em
        presenca_casa; aqui so percebe, sem foto."""
        if quadro is None or \
                self._ultima_analise_ms >= 900:
            return rostos
        try:
            import identidade_parcial as _ip
            desc = _ip.extrair(quadro)
        except Exception:
            return rostos
        if not desc:
            return rostos
        rostos = [dict(r) if isinstance(r, dict) else r
                  for r in (rostos or [])]
        # Rosto de perto nao vira "mao": se o pedaco
        # de pele e praticamente a caixa do rosto e
        # nao tem tatuagem, nao anexa.
        try:
            largura = int(quadro.shape[1])
            altura = int(quadro.shape[0])
        except Exception:
            largura = altura = 0
        caixa_desc = desc.get("caixa_rel") or []
        for rosto in rostos:
            if not isinstance(rosto, dict) or \
                    not rosto.get("rosto") or \
                    not rosto.get("caixa") or \
                    not largura or desc.get("tatuagem"):
                continue
            try:
                rx, ry, rw, rh = [
                    float(v) for v in rosto["caixa"][:4]]
                dx, dy, dw, dh = [
                    float(v) for v in caixa_desc[:4]]
                ix = max(0.0, min(dx + dw,
                                  (rx + rw) / largura)
                         - max(dx, rx / largura))
                iy = max(0.0, min(dy + dh,
                                  (ry + rh) / altura)
                         - max(dy, ry / altura))
                if dw * dh > 0 and \
                        (ix * iy) / (dw * dh) > 0.55:
                    return rostos
            except Exception:
                pass
        pessoas = [r for r in rostos
                   if isinstance(r, dict)
                   and (r.get("pessoa")
                        or r.get("corpo")
                        or r.get("rosto")
                        or r.get("reconhecido"))]
        if len(pessoas) == 1:
            pessoas[0]["descritor_parcial"] = desc
            return rostos
        if not pessoas:
            tamanho = None
            caixa = None
            if largura and caixa_desc:
                tamanho = (largura, altura)
                caixa = tuple(int(round(v * lado))
                              for v, lado in zip(
                                  caixa_desc,
                                  (largura, altura,
                                   largura, altura)))
            return [{
                "nome": "", "reconhecido": False,
                "rosto": False, "corpo": True,
                "pessoa": True, "confirmado": False,
                "parcial_candidato": True,
                "descritor_parcial": desc,
                "caixa": caixa,
                "quadro_tamanho": tamanho,
                "area": self._area_da_caixa(
                    caixa, quadro),
            }]
        return rostos

    def estado_movimento(self):
        """Estado real do movimento de pessoa da
        ultima leitura (comando local 'tem movimento
        ai?'). Sem leitura/fechado: confessa via
        idade/motivo, nunca inventa."""
        ev = dict(self._ultima_evidencia_fraca or {})
        idade = None
        if ev.get("_quando_ts"):
            idade = max(0.0, self._agora_ts()
                        - float(ev["_quando_ts"]))
        return {
            "agora": bool(ev.get("movimento")),
            "confirmado": bool(
                ev.get("movimento_confirmado")),
            "fraco": bool(ev.get("movimento_fraco")),
            "incerto": bool(
                ev.get("movimento_incerto")),
            "motivo": str(
                ev.get("movimento_motivo") or ""),
            "area": str(ev.get("movimento_area")
                        or ev.get("area") or ""),
            "presente": bool(ev.get("presente")),
            "brilho": ev.get("brilho"),
            "idade_s": idade,
            "hits": int(ev.get("movimento_hits") or 0),
            "bruto": bool(ev.get("movimento_bruto")),
            "pequeno": bool(ev.get(
                "movimento_pequeno")),
            "pequeno_recente": bool(ev.get(
                "movimento_pequeno_recente")),
            "levantado": bool(ev.get(
                "silhueta_levantada")),
            "levantado_area": str(ev.get(
                "levantado_area") or ""),
        }

    def _persistido_luz_baixa(self, brilho, quadro):
        """Pessoa sem nome confirmada ha pouco e luz
        baixa: leitura vazia de agora nao apaga a
        pessoa (deitado/coberto pisca). Nao renova o
        prazo — so prova real renova."""
        if brilho is None or brilho >= 45:
            return None
        if self._agora_ts() > \
                self._presenca_sem_nome_ate:
            return None
        tamanho = None
        try:
            tamanho = (int(quadro.shape[1]),
                       int(quadro.shape[0]))
        except Exception:
            tamanho = None
        return {"nome": "", "reconhecido": False,
                "rosto": False, "corpo": True,
                "pessoa": True, "confirmado": True,
                "persistido": True,
                "area": self._ultima_area,
                "caixa": self._ultima_caixa_corpo,
                "quadro_tamanho": tamanho}

    def _reconhecer_real(self, quadro):
        rostos = self._reconhecer_todos_real(quadro)
        for rosto_lido in rostos:
            if rosto_lido.get("reconhecido"):
                return rosto_lido.get("nome") or ""
        return ""

    def _reconhecer_todos_real(self, quadro,
                               avancar=True):
        """Todos os rostos do quadro: [{nome, reconhecido,
        rosto: True}]. Identidade atual = primeiro
        reconhecido (tratamento pelo nome de sempre).
        v7.5.7: luz baixa/deitado (rosto.py realca e
        gira), persistencia curta da presenca sem nome
        em luz baixa e caixa do corpo junto."""
        inicio = time.monotonic()
        try:
            return self._reconhecer_todos_impl(
                quadro, avancar=avancar)
        finally:
            self._ultima_analise_ms = (
                time.monotonic() - inicio) * 1000.0

    def _reconhecer_todos_impl(self, quadro,
                               avancar=True):
        import rosto
        if self._cv2 is None:
            # v7.4.8: quadro veio da previa/vigia e os
            # olhos nunca abriram captura propria.
            self._cv2 = rosto.importar_cv2()
        cv2 = self._cv2
        if self._confirmador_sem_nome is None:
            self._confirmador_sem_nome = \
                rosto.ConfirmadorSemNome()
        brilho = _brilho_quadro(quadro)
        luz_baixa = bool(brilho is not None
                         and brilho < 45)
        # Analise lenta no claro: degrada a tentativa
        # girada antes de fechar olho (olhos sempre
        # ligados). Em luz baixa o girado e o ponto.
        tentar_deitado = bool(
            luz_baixa
            or self._ultima_analise_ms < 700)
        try:
            caixas = rosto.detectar_rostos(
                cv2, quadro,
                tentar_deitado=tentar_deitado)
        except TypeError:
            caixas = rosto.detectar_rostos(cv2, quadro)
        if not caixas:
            # v7.3.9 corpo todo: sem rosto de frente,
            # corpo/perfil/movimento ainda e pessoa no
            # quadro (costas, perfil, longe, deitado).
            rosto.registrar_identidade_atual(None, False)
            try:
                fundo = self._fundo(rosto)
                corpo = rosto.detectar_corpo(cv2, quadro)
                movimento = fundo.pessoa_no_quadro(
                    cv2, quadro)
                caixa_mov = getattr(
                    fundo, "ultima_caixa_quadro", None)
            except Exception:
                corpo, movimento, caixa_mov = [], False, None
            # v7.4.3: objeto parado nao vira pessoa.
            caixa_candidata = (corpo[0] if corpo
                               else caixa_mov)
            area_candidata = (
                getattr(fundo, "ultima_area", "")
                or self._area_da_caixa(
                    caixa_candidata, quadro))
            confirmado = self._confirmador_sem_nome \
                .observar(
                    corpo, movimento=movimento,
                    luz_baixa=luz_baixa,
                    na_cama=area_candidata == "cama")
            if confirmado:
                caixa = caixa_candidata
                self._ultima_area = area_candidata
                if caixa:
                    self._ultima_caixa_corpo = tuple(
                        int(v) for v in caixa)
                # Prova real renova a persistencia.
                self._presenca_sem_nome_ate = \
                    self._agora_ts() + (
                        180 if luz_baixa else 60)
                tamanho = None
                try:
                    tamanho = (int(quadro.shape[1]),
                               int(quadro.shape[0]))
                except Exception:
                    tamanho = None
                # v7.5.9: historico da fusao fraca nao
                # fura quando a deteccao forte confirma.
                self._observar_fraco(
                    quadro, brilho, avancar=avancar)
                return [{"nome": "", "reconhecido": False,
                         "rosto": False, "corpo": True,
                         "pessoa": True,
                         "confirmado": True,
                         "caixa": self._ultima_caixa_corpo,
                         "quadro_tamanho": tamanho,
                         "caixas_corpo": len(corpo),
                         "area": area_candidata,
                         "movimento": bool(movimento)}]
            # v7.5.9: deteccao forte vazia nao e prova
            # de quarto vazio (deitado coberto some do
            # Haar e do MOG2). Fusao de sinais fracos:
            # respiracao localizada + cama diferente da
            # vazia + silhueta/borda + Haar girado fraco
            # (degradado: a cada 3 leituras, so luz
            # baixa e analise rapida).
            haar_fraco = False
            if avancar:
                self._fraca_leituras += 1
            if luz_baixa and avancar \
                    and self._fraca_leituras % 3 == 1 \
                    and self._ultima_analise_ms < 900:
                try:
                    haar_fraco = bool(
                        rosto.detectar_fraco_deitado(
                            cv2, quadro))
                except Exception:
                    haar_fraco = False
            resultado_fraco = self._observar_fraco(
                quadro, brilho,
                vazio_forte=bool(
                    brilho is not None
                    and brilho >= 50
                    and not corpo
                    and not movimento),
                haar_fraco=haar_fraco,
                avancar=avancar)
            if resultado_fraco.get("presente"):
                self._presenca_sem_nome_ate = \
                    self._agora_ts() + (
                        180 if luz_baixa else 60)
                return [self._pessoa_fraca(
                    resultado_fraco, quadro)]
            persistido = self._persistido_luz_baixa(
                brilho, quadro)
            if persistido is not None:
                return [persistido]
            return []
        # v7.5.9: alimenta o historico da fusao fraca
        # tambem com rosto no quadro (respiracao/
        # referencia nao furam); pessoa forte manda.
        resultado_fraco = self._observar_fraco(
            quadro, brilho, avancar=avancar)
        if not self._reconhecedor_carregado:
            self._reconhecedor = \
                rosto.carregar_reconhecedor(cv2)
            self._reconhecedor_carregado = True
        # v7.4.1 multi-rosto: cada rosto com seu nome
        # ou sem nome; identidade atual (quem fala) e
        # so o primeiro reconhecido, a lista vai toda
        # pro detector (contagem/presenca por pessoa).
        rostos = rosto.reconhecer_todos(
            cv2, self._reconhecedor, quadro,
            caixas=caixas, brilho=brilho,
            avancar=avancar,
            agora=self._agora_ts())
        # v7.4.3: rosto SEM nome tambem precisa de
        # evidencia de pessoa (objeto parado com cara
        # de rosto nao vira "rosto desconhecido").
        # Reconhecido pelo nome nao passa por aqui.
        sem_nome = [r for r in rostos
                    if not r.get("reconhecido")]
        if sem_nome:
            movimento = False
            try:
                fundo = self._fundo(rosto)
                movimento = fundo.pessoa_no_quadro(
                    cv2, quadro)
            except Exception:
                movimento = False
            for r in rostos:
                if r.get("caixa") and not r.get("area"):
                    r["area"] = self._area_da_caixa(
                        r["caixa"], quadro)
            confirmado = self._confirmador_sem_nome \
                .observar(
                    [r.get("caixa") for r in sem_nome
                     if r.get("caixa")],
                    movimento=movimento,
                    luz_baixa=luz_baixa,
                    na_cama=any(
                        r.get("area") == "cama"
                        for r in sem_nome))
            if confirmado:
                for r in sem_nome:
                    r["confirmado"] = True
                self._presenca_sem_nome_ate = \
                    self._agora_ts() + (
                        180 if luz_baixa else 60)
            elif luz_baixa and self._agora_ts() <= \
                    self._presenca_sem_nome_ate:
                # Piscada em luz baixa de quem ja estava
                # confirmado: nao oscila pra "ninguem".
                for r in sem_nome:
                    r["confirmado"] = True
                    r["persistido"] = True
            else:
                rostos = [r for r in rostos
                          if r.get("reconhecido")]
        else:
            # Sem pessoa sem nome: episodio fecha com
            # leituras vazias (rearma pra proxima).
            self._confirmador_sem_nome.observar([])
        principal = ("", False, None, None, None)
        for lido in rostos:
            if lido.get("reconhecido") and \
                    lido.get("nome"):
                principal = (
                    lido["nome"], True,
                    lido.get("confianca"),
                    lido.get("brilho_rosto")
                    if lido.get("brilho_rosto")
                    is not None else brilho,
                    lido.get("qualidade_boa"))
                break
        rosto.registrar_identidade_atual(
            principal[0] or None, principal[1],
            confianca=principal[2],
            brilho=principal[3],
            qualidade_boa=principal[4])
        if not rostos and resultado_fraco.get(
                "presente"):
            return [self._pessoa_fraca(
                resultado_fraco, quadro)]
        return rostos

    def _identidade_real(self):
        # v7.3.7: passa pelo filtro de certeza da
        # Yasmin (fraca/cooldown = ninguem aqui; o
        # tratamento cai no dono, nunca nela).
        try:
            import identidade
            detalhe = identidade.pessoa_falando_detalhe(
                validade_s=30)
            return detalhe["nome"] if detalhe else ""
        except Exception:
            return ""

    def observar_uma_vez(self):
        """Uma leitura. Devolve o nome ('' se ninguem) ou
        None se nao deu pra olhar agora (camera ocupada sem
        identidade fresca / sem camera)."""
        quadro = None
        rostos = None
        try:
            if self._ocupada() or self._camera_cedida_para:
                self._liberar_camera()
                self.status = "ocupada"
                ler = self._ler_identidade or \
                    self._identidade_real
                nome = ler() or ""
                # Camera com vigia/preview: so identidade
                # conhecida (ja filtrada por certeza em
                # identidade.py), sem desconhecido nem
                # foto aqui. v7.4.1: parcial=True — a
                # contagem nao finge total do quadro.
                rostos = ([{"nome": nome,
                            "reconhecido": True,
                            "rosto": True,
                            "parcial": True}] if nome
                          else [{"parcial": True}])
            else:
                fonte = self._fonte_quadro or self._quadro_real
                with self._trava_quadro:
                    quadro = fonte()
                if quadro is None:
                    self.status = "sem_camera"
                    self._registrar_falha_camera()
                    return None
                if self._reconhecer is not None:
                    nome = self._reconhecer(quadro) or ""
                    rostos = ([{"nome": nome,
                                "reconhecido": True,
                                "rosto": True}]
                              if nome else [])
                else:
                    rostos = self._reconhecer_todos_real(
                        quadro)
                    nome = next(
                        (r["nome"] for r in rostos
                         if r.get("reconhecido")), "")
                self._camera_cedida_para = ""
                self.status = "abertos"
                self._registrar_camera_ok()
        except Exception:
            self.status = "sem_camera"
            self._liberar_camera()
            self._registrar_falha_camera()
            return None
        if quadro is not None:
            rostos = self._observar_yolo(quadro, rostos)
            rostos = self._observar_parcial(
                quadro, rostos)
        self.ultimo_nome = nome
        if quadro is not None:
            self._guardar_ultimo_quadro(quadro, rostos)
        agora = self.relogio()
        try:
            self.ao_observar(nome, agora)
        except Exception:
            pass
        if self.ao_observar_detalhado is not None:
            try:
                self.ao_observar_detalhado(
                    rostos or [], quadro, agora)
            except Exception:
                pass
        return nome

    def observar_quadro_externo(self, quadro):
        """Percepcao a partir do quadro de quem capturou
        (video ao vivo em trechos, v7.4.9): mesmos
        callbacks/presenca da leitura propria, sem
        abrir segundo VideoCapture. Fechado por ordem
        dele: nao percebe nem guarda quadro."""
        if quadro is None or (
                getattr(self, "_fechado_explicito", False)
                and not self.abertos):
            return None
        try:
            rostos = self._rostos_do_quadro(quadro)
            if rostos is None:
                rostos = []
            nome = next(
                (r["nome"] for r in rostos
                 if isinstance(r, dict)
                 and r.get("reconhecido")), "")
        except Exception:
            return None
        rostos = self._observar_yolo(quadro, rostos)
        rostos = self._observar_parcial(quadro, rostos)
        self.ultimo_nome = nome
        self._guardar_ultimo_quadro(
            quadro, rostos, fonte="video_telegram")
        agora = self.relogio()
        try:
            self.ao_observar(nome, agora)
        except Exception:
            pass
        if self.ao_observar_detalhado is not None:
            try:
                self.ao_observar_detalhado(
                    rostos, quadro, agora)
            except Exception:
                pass
        return nome

    def _rostos_do_quadro(self, quadro, avancar=True):
        """Rostos/corpo do quadro da foto (legenda
        honesta). None = nao deu pra ler (legenda nao
        inventa ninguem/quem)."""
        try:
            if self._reconhecer is not None:
                nome = self._reconhecer(quadro) or ""
                return ([{"nome": nome,
                          "reconhecido": True,
                          "rosto": True}]
                        if nome else [])
            return self._reconhecer_todos_real(
                quadro, avancar=avancar)
        except Exception:
            return None

    def capturar_foto_pedida(self, salvar=None,
                             espera_s=2.5):
        """Foto que ELE pediu: sai do ultimo quadro em
        memoria de QUEM estiver capturando (olhos,
        previa, vigia, gravacao) — previa ativa NUNCA
        bloqueia (v7.4.8, print 22:07). Quadro velho
        com captura ativa: espera curta por quadro
        fresco da mesma captura. So confessa se nao
        houver quadro nenhum (camera morta) ou olhos
        fechados por ordem dele ("dorme"). Nunca abre
        segundo VideoCapture por cima de quem capturou
        e nunca finge foto."""
        if getattr(self, "_fechado_explicito", False) \
                and not self.abertos:
            return {"erro": "olhos_fechados"}
        try:
            ocupada = bool(self._ocupada())
        except Exception:
            ocupada = False
        captura_ativa = bool(
            ocupada or self._camera_cedida_para)
        # Espera curta: quadro fresco (<=3 s) usa ja;
        # quadro mais velho com captura ativa espera
        # um fresco da mesma captura; sem quadro com
        # captura ativa (previa abrindo) espera o
        # primeiro. Sem captura ativa, nao espera:
        # le da captura dos olhos logo abaixo.
        limite = time.monotonic() + max(
            0.0, float(espera_s))
        info = self.ultimo_quadro(max_idade_s=20.0)
        while captura_ativa and (
                info is None
                or float(info.get("idade_s") or 0) > 3.0):
            restante = limite - time.monotonic()
            if restante <= 0:
                break
            time.sleep(min(0.1, restante))
            novo = self.ultimo_quadro(max_idade_s=20.0)
            if novo is not None and (
                    info is None or novo["quando"]
                    > info["quando"]):
                info = novo
                if float(info.get("idade_s") or 0) <= 3.0:
                    break
        if info is not None:
            quadro = info["quadro"]
            rostos = info.get("rostos")
            if rostos is None or rostos == []:
                # v7.5.7: leitura guardada vazia nao e
                # prova de quarto vazio (deitado/luz
                # baixa pisca) — rele o MESMO quadro da
                # foto antes da legenda dizer ninguem.
                relidos = self._rostos_do_quadro(
                    quadro, avancar=False)
                if relidos:
                    rostos = relidos
                elif rostos is None:
                    rostos = relidos
            caminho = salvar(quadro) if salvar else ""
            if salvar and not caminho:
                return {"erro": "sem_camera"}
            return {"caminho": caminho,
                    "rostos": rostos,
                    "evidencia_fraca": dict(
                        self._ultima_evidencia_fraca),
                    "brilho": info.get("brilho"),
                    "fonte": info.get("fonte") or "",
                    "do_ultimo_quadro": True}
        if captura_ativa:
            # Captura ativa mas nenhum quadro chegou na
            # espera curta (ex.: gravacao ffmpeg, que
            # nao entrega quadro em memoria, ou camera
            # morta): confessa curto, sem fingir foto.
            return {"erro": "sem_quadro",
                    "para": self._camera_cedida_para or ""}
        if not self.abertos:
            return {"erro": "olhos_fechados"}
        # Sem quadro fresco (camera religando): tenta
        # ler da MESMA captura dos olhos, poucas vezes
        # com espera curta — nunca abre um segundo
        # VideoCapture por cima.
        try:
            fonte = self._fonte_quadro or self._quadro_real
            quadro = None
            for tentativa in range(3):
                with self._trava_quadro:
                    quadro = fonte()
                if quadro is not None:
                    break
                if tentativa < 2:
                    self._parar.wait(0.7)
            if quadro is None:
                self._registrar_falha_camera()
                return {"erro": "sem_camera"}
            rostos = self._rostos_do_quadro(quadro)
            self._registrar_camera_ok()
            self._guardar_ultimo_quadro(quadro, rostos)
            caminho = salvar(quadro) if salvar else ""
            if salvar and not caminho:
                return {"erro": "sem_camera"}
            return {"caminho": caminho, "rostos": rostos,
                    "evidencia_fraca": dict(
                        self._ultima_evidencia_fraca),
                    "brilho": _brilho_quadro(quadro),
                    "fonte": "olhos"}
        except Exception:
            return {"erro": "sem_camera"}

    def _leitura_movimento_intermediaria(self):
        """v7.6.2: entre leituras cheias, em luz baixa,
        uma leitura leve so da fusao fraca/movimento
        (160x120, sem Haar) pra mao devagar acumular
        score sem esperar o ciclo inteiro. Nao avisa
        ninguem sozinha: quem avisa e a leitura cheia
        seguinte (<=1 ciclo). PC pesado (analise lenta
        ou governador com intervalo alto) degrada isto
        primeiro — olhos nunca fecham por performance."""
        try:
            if self._parar.is_set() \
                    or self._camera_cedida_para:
                return False
            if self.intervalo_s > 2.5 \
                    or self._ultima_analise_ms >= 900:
                return False
            ev = self._ultima_evidencia_fraca or {}
            brilho = ev.get("brilho")
            if not (brilho is not None
                    and float(brilho) < 45) and not (
                        ev.get("movimento_fraco")
                        or ev.get("movimento_pequeno")):
                return False
            if self._ocupada():
                return False
            fonte = self._fonte_quadro or \
                self._quadro_real
            with self._trava_quadro:
                quadro = fonte()
            if quadro is None:
                return False
            self._observar_fraco(
                quadro, _brilho_quadro(quadro),
                avancar=True)
            return True
        except Exception:
            return False

    def _esperar_bombeando(self, segundos):
        # Espera da percepcao; com stream assistida,
        # captura quadro leve a ~8 fps sem reconhecer
        # (so alimenta o buffer). Camera cedida pra
        # previa/vigia: quem capturou ja alimenta.
        fim = time.time() + max(0.0, float(segundos))
        while not self._parar.is_set():
            restante = fim - time.time()
            if restante <= 0:
                return
            if not stream_rapido_pedido() or \
                    self._camera_cedida_para:
                self._parar.wait(restante)
                return
            try:
                fonte = self._fonte_quadro or \
                    self._quadro_real
                with self._trava_quadro:
                    quadro = fonte()
                if quadro is not None:
                    registrar_quadro_captura(
                        quadro, rostos=None,
                        fonte="stream")
            except Exception:
                pass
            self._parar.wait(min(0.12, restante))

    def _rodar(self):
        while not self._parar.is_set():
            nome = self.observar_uma_vez()
            if nome is None:
                espera = self._espera_sem_camera() \
                    if self.status == "sem_camera" \
                    else ESPERA_CAMERA_OCUPADA_S
                self._parar.wait(espera)
            else:
                metade = max(0.2, self.intervalo_s / 2.0)
                self._esperar_bombeando(metade)
                if not self._parar.is_set():
                    self._leitura_movimento_intermediaria()
                    self._esperar_bombeando(max(
                        0.0, self.intervalo_s - metade))
        self._liberar_camera()
