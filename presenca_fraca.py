# presenca_fraca.py — Ultron v7.6.2 (base v7.6.1)
# v7.6.2 (Senhor deitado, DUAS MAOS LEVANTADAS em
# luz baixa, 'Mas ele nao viu' + 'Sensivel ate
# mosca, mas sem falso positivo pessoa'): causa
# reproduzida — limiar era 3,5x a mediana do diff
# absoluto borrado (o piso de ruido da camera no
# escuro virava limiar ~8 e mao de delta 4-5 nunca
# passava: blob_pequeno), braco fino de 2-3 px em
# 160x120 diluia no blur, maos paradas nao geram
# diff e, sem area ensinada, maos no mesmo lugar
# viravam 'objeto repetitivo'. Agora DOIS niveis:
# (1) movimento bruto sensivel ate mosca/dedo
# (gamma, diff com sinal borrado por eixo, limiar
# pelo ruido MAD do quadro, celulas 4x4, blob
# minimo minusculo) — so responde quando ele
# pergunta, nunca avisa nem vira pessoa; (2) pessoa
# so com blob plausivel (alongado/area, duas maos
# somam), score temporal com decaimento (2 fortes
# ou 3 fracos, consistencia espacial contra ruido),
# silhueta levantada estatica como apoio/incerteza
# honesta. Nome nunca sai daqui.
# v7.6.1 ("Faz ele detectar movimento", Senhor,
# deitado em luz baixa e a legenda ainda negando):
# movimento de pessoa vira sinal de PRIMEIRA classe
# aqui dentro (nao modulo novo): frame differencing
# localizado em 160x120, blob plausivel agrupado por
# celulas (area min/max, caixa, preenchimento),
# comparado com o resto do quadro e sustentado em
# varias leituras confirma pessoa SEM NOME mesmo sem
# rosto/corpo Haar/silhueta/referencia — braco/
# cabeca/perna mexendo deitado em luz baixa conta.
# Rejeita flicker de TV/luz global (diff em tudo ou
# retangulo de sinal unico), ruido de camera no
# escuro (espalhado, sem blob), 1 frame isolado e
# objeto repetitivo de caixa estavel fora das areas
# de pessoa (ventilador/cortina). Ideias surrupiadas
# com credito em skills-exemplo/deteccao-movimento/
# (frame differencing + blur + area de contorno +
# zonas + cooldown); nenhum codigo de terceiros.
# "Faca algo a mais pra reconhecer que tem gente"
# (Senhor, 2026-12-15 ~02:26, deitado na cama em luz
# baixa, /foto: "pouca luz e nao reconheci ninguem").
# Causa: cada sinal fraco era descartado sozinho —
# Haar de rosto/corpo falha com corpo coberto, o
# MOG2 absorve quem ja estava deitado/imovel como
# fundo, o blob da respiracao e pequeno demais pro
# blob_e_pessoa, e a foto relia o mesmo quadro uma
# vez so. Nenhum sinal sozinho prova gente; juntos,
# provam presenca SEM nome.
#
# Fusao leve de sinais fracos, so numpy (que ja vem
# com o OpenCV do PC dele), quadro reduzido a
# 160x120, na thread dos olhos, sem baixar nada:
#  - micro-movimento/respiracao LOCALIZADO na area
#    (diff borrado entre leituras, persistente em
#    varias leituras, comparado com o resto do
#    quadro pra ruido/TV nao contar);
#  - diferenca pra referencia da CAMA VAZIA aprendida
#    so com luz boa e quadro vazio confiante (nunca
#    com ele deitado — ensinar a area nao aprende
#    referencia, porque ele esta nela);
#  - silhueta larga/baixa (monte do corpo coberto);
#  - borda longa do monte; Haar girado fraco (rosto.py)
#    como apoio, nunca sozinho.
# Confirma pessoa SEM NOME so com pontos de familias
# diferentes e um sinal que objeto parado nao tem
# (respiracao persistente, ou referencia forte na
# cama ensinada). Cobertor/travesseiro/objeto parado
# nao viram gente; nome nunca sai daqui. Histerese:
# confirma em 2 leituras, sai apos varias sem sinal
# (entrada/saida sem oscilar nem spam — quem avisa
# 1x por episodio continua o presenca_casa.py).
# A referencia e uma miniatura borrada 160x120 da
# cama VAZIA, arquivo local 600, nunca vai pro zip
# nem pro correio.
import json
import os
from collections import deque

LARGURA = 160
ALTURA = 120
ARQUIVO_REFERENCIA = "presenca_fraca_referencia.bin"
# Sem cama ensinada, procura na parte de baixo do
# quadro (onde cama/sofa costumam estar) e nao diz
# "na cama" — area so a ensinada.
REGIAO_PADRAO = (0.05, 0.35, 0.95, 0.98)
BRILHO_MINIMO_CONFIRMA = 10.0
BRILHO_APRENDE_VAZIA = 50.0
# v7.6.1 movimento de pessoa: abaixo disto e escuro
# demais pra afirmar (so ruido) — confessa incerto.
BRILHO_MINIMO_MOVIMENTO = 8.0
# Areas onde pessoa e esperada: movimento repetido
# ali (braco acenando na cama) nao e ventilador.
AREAS_PESSOA = ("cama", "pc", "mesa", "porta")


def _numpy():
    import numpy
    return numpy


def cinza_pequeno(quadro):
    """Quadro BGR/cinza -> cinza float32 160x120
    (media em blocos, sem cv2). None se nao der."""
    np = _numpy()
    try:
        img = np.asarray(quadro)
        if img.ndim == 3:
            img = (img[:, :, 0].astype("float32") * 0.114
                   + img[:, :, 1].astype("float32") * 0.587
                   + img[:, :, 2].astype("float32") * 0.299)
        elif img.ndim == 2:
            img = img.astype("float32")
        else:
            return None
        alt, larg = img.shape[:2]
        if alt < 8 or larg < 8:
            return None
        if (larg, alt) == (LARGURA, ALTURA):
            return img
        # Media em blocos quando divide bem; senao,
        # amostragem por indice (leve, sem cv2).
        if larg % LARGURA == 0 and alt % ALTURA == 0:
            bl = larg // LARGURA
            ba = alt // ALTURA
            return img.reshape(
                ALTURA, ba, LARGURA, bl).mean(axis=(1, 3))
        ys = (np.arange(ALTURA) * alt // ALTURA)
        xs = (np.arange(LARGURA) * larg // LARGURA)
        return img[np.ix_(ys, xs)]
    except Exception:
        return None


def _borrar(np, img, raio):
    """Box blur por imagem integral (leve)."""
    if raio <= 0:
        return img
    alt, larg = img.shape
    integral = np.zeros((alt + 1, larg + 1),
                        dtype="float64")
    integral[1:, 1:] = np.cumsum(
        np.cumsum(img.astype("float64"), axis=0), axis=1)
    ys0 = np.maximum(0, np.arange(alt) - raio)
    ys1 = np.minimum(alt, np.arange(alt) + raio + 1)
    xs0 = np.maximum(0, np.arange(larg) - raio)
    xs1 = np.minimum(larg, np.arange(larg) + raio + 1)
    soma = (integral[np.ix_(ys1, xs1)]
            - integral[np.ix_(ys0, xs1)]
            - integral[np.ix_(ys1, xs0)]
            + integral[np.ix_(ys0, xs0)])
    area = ((ys1 - ys0)[:, None]
            * (xs1 - xs0)[None, :]).astype("float64")
    return (soma / area).astype("float32")


def _gamma(np, img):
    """Realce gamma (raiz) so pra analise: delta
    pequeno em luz baixa cresce (mao escura contra
    parede escura); a foto enviada nao muda."""
    return (np.sqrt(np.clip(img, 0.0, 255.0) / 255.0)
            * 255.0).astype("float32")


def _borrar_eixo(np, img, raio, eixo):
    """Box blur num eixo so (media movel). Braco fino
    vertical mexendo de lado gera faixa de 1 coluna:
    blur nos dois eixos dilui 3x; blur ao longo do
    braco preserva o sinal e mata ruido."""
    if raio <= 0:
        return img
    pad = [(0, 0), (0, 0)]
    pad[eixo] = (raio, raio)
    cheio = np.pad(img, pad, mode="edge")
    soma = np.cumsum(cheio, axis=eixo, dtype="float64")
    zeros = [(1, 0) if i == eixo else (0, 0)
             for i in range(2)]
    soma = np.pad(soma, zeros)
    n = img.shape[eixo]
    alto = np.take(soma, np.arange(n) + 2 * raio + 1,
                   axis=eixo)
    baixo = np.take(soma, np.arange(n), axis=eixo)
    return ((alto - baixo) / (2 * raio + 1)) \
        .astype("float32")


def _diff_movimento(np, atual_g, anterior_g):
    """Diff com sinal borrado por eixo + sigma do
    ruido pelo MAD. Devolve (diff_abs, sigma, bruto)
    — bruto e o diff com sinal sem blur (ponto
    pequeno tipo mosca/dedo). O limiar sai do ruido
    REAL do quadro, nao de multiplo da mediana do
    diff absoluto (era a causa da v7.6.1 nao ver as
    maos: piso de ruido virava limiar alto demais)."""
    d = atual_g - anterior_g
    vertical = _borrar_eixo(np, d, 2, 0)
    horizontal = _borrar_eixo(np, d, 2, 1)
    diff = np.maximum(np.abs(vertical),
                      np.abs(horizontal))
    mediana = float(np.median(vertical))
    sigma = 1.4826 * float(np.median(
        np.abs(vertical - mediana)))
    return diff, sigma, d


def _mascara_regiao(np, regiao):
    x0, y0, x1, y1 = regiao
    mascara = np.zeros((ALTURA, LARGURA), dtype=bool)
    ix0 = max(0, min(LARGURA - 1, int(x0 * LARGURA)))
    ix1 = max(ix0 + 1, min(LARGURA, int(round(x1 * LARGURA))))
    iy0 = max(0, min(ALTURA - 1, int(y0 * ALTURA)))
    iy1 = max(iy0 + 1, min(ALTURA, int(round(y1 * ALTURA))))
    mascara[iy0:iy1, ix0:ix1] = True
    return mascara, (ix0, iy0, ix1, iy1)


def _forma(np, mascara, caixa_regiao):
    """Forma de uma mascara dentro da regiao: fracao,
    extensao horizontal/vertical em fracao do QUADRO
    e caixa normalizada. Projecao por coluna/linha,
    sem rotular componentes (leve)."""
    ix0, iy0, ix1, iy1 = caixa_regiao
    recorte = mascara[iy0:iy1, ix0:ix1]
    if recorte.size == 0:
        return {"fracao": 0.0, "largura_quadro": 0.0,
                "altura_quadro": 0.0, "caixa_norm": None}
    fracao = float(recorte.mean())
    colunas = recorte.mean(axis=0)
    linhas = recorte.mean(axis=1)
    cols = [i for i, v in enumerate(colunas) if v >= 0.12]
    rows = [i for i, v in enumerate(linhas) if v >= 0.12]
    if not cols or not rows:
        return {"fracao": fracao, "largura_quadro": 0.0,
                "altura_quadro": 0.0, "caixa_norm": None}
    largura_quadro = (cols[-1] - cols[0] + 1) / float(LARGURA)
    altura_quadro = (rows[-1] - rows[0] + 1) / float(ALTURA)
    caixa_norm = [(ix0 + cols[0]) / float(LARGURA),
                  (iy0 + rows[0]) / float(ALTURA),
                  (ix0 + cols[-1] + 1) / float(LARGURA),
                  (iy0 + rows[-1] + 1) / float(ALTURA)]
    return {"fracao": fracao,
            "largura_quadro": largura_quadro,
            "altura_quadro": altura_quadro,
            "caixa_norm": caixa_norm}


class AnalisadorPresencaFraca(object):
    """Estado temporal dos sinais fracos. Uma leitura
    por vez (thread dos olhos). observar() devolve
    dict com presente/pontos/sinais/area/caixa_norm/
    fraco/aprendeu_referencia. Nome nunca sai daqui:
    presente fraco e pessoa SEM nome, sempre."""

    def __init__(self, referencia=None, meta_ref=None):
        self._anterior = None
        self._anterior2 = None
        self._micro_hits = deque(maxlen=8)
        self._haar_hits = deque(maxlen=4)
        # v7.6.1 movimento de pessoa (historico curto)
        self._mov_hits = deque(maxlen=8)
        self._mov_blobs = deque(maxlen=10)
        self.movimento_confirmado = False
        # v7.6.2 dois niveis + score com decaimento
        self._mov_pontos = 0.0
        self._mov_centro = None
        self._mov_confirmado_restam = 0
        self._pequeno_hits = deque(maxlen=3)
        self._pequeno_restam = 0
        self._levantado_seguidas = 0
        self._levantado_segura = 0
        self.presente = False
        self._confirma_seguidas = 0
        self._sem_sinal_seguidas = 0
        self._vazia_seguidas = 0
        self.referencia = referencia
        self.meta_ref = dict(meta_ref or {})
        self.ref_versao = 0
        self.ultimo_resultado = {}

    # ---------- referencia da cama vazia ----------
    def definir_referencia(self, referencia, meta=None):
        self.referencia = referencia
        self.meta_ref = dict(meta or {})

    def _talvez_aprender_vazia(self, np, pequeno, brilho,
                               vazio_forte, bloqueia,
                               micro_global):
        """Aprende/atualiza a cama vazia SO com luz
        boa, quadro vazio confiante (Haar/MOG2 vazios,
        quem chama garante), sinais fracos baixos e
        cena estavel, por 3 leituras seguidas. Com ele
        deitado em luz baixa NUNCA aprende: seria
        aprender o corpo como fundo."""
        if not (vazio_forte
                and brilho is not None
                and brilho >= BRILHO_APRENDE_VAZIA
                and not bloqueia
                and micro_global < 0.01
                and not self.presente):
            self._vazia_seguidas = 0
            return False
        self._vazia_seguidas += 1
        if self._vazia_seguidas < 3:
            return False
        borrado = _borrar(np, pequeno, 2)
        if self.referencia is None:
            self.referencia = borrado
            self.meta_ref = {"brilho": float(brilho)}
            self.ref_versao += 1
            return True
        # Adaptacao lenta (roupa de cama trocada no
        # claro): EMA pequena, so nas mesmas condicoes.
        self.referencia = (
            self.referencia * 0.95 + borrado * 0.05)
        self.meta_ref["brilho"] = float(brilho)
        self.ref_versao += 1
        return True

    # ---------- sinais ----------
    def _sinal_micro(self, np, pequeno, mascara,
                     caixa_regiao):
        """Respiracao/micro-movimento localizado.
        v7.6.2: mesmo diff sensivel do movimento
        (gamma, sinal borrado por eixo, limiar pelo
        ruido MAD) — o limiar velho (3x mediana do
        diff absoluto) apagava respiracao em luz baixa.
        Devolve (hit, fracao_regiao, fracao_fora)."""
        if self._anterior is None:
            return False, 0.0, 0.0
        atual_g = _gamma(np, pequeno)
        diff, sigma, _d = _diff_movimento(
            np, atual_g, _gamma(np, self._anterior))
        if self._anterior2 is not None:
            diff2, _s2, _d2 = _diff_movimento(
                np, atual_g,
                _gamma(np, self._anterior2))
            diff = np.maximum(diff, diff2 * 0.9)
        limiar = max(1.6, 2.6 * sigma)
        micro = diff > limiar
        frac_regiao = float(micro[mascara].mean()) \
            if mascara.any() else 0.0
        frac_fora = float(micro[~mascara].mean()) \
            if (~mascara).any() else 0.0
        forma = _forma(np, micro, caixa_regiao)
        hit = bool(
            frac_regiao >= 0.004
            and frac_regiao >= 2.0 * frac_fora + 0.003
            and forma["largura_quadro"] >= 0.05)
        return hit, frac_regiao, frac_fora

    def _sinal_referencia(self, np, pequeno, mascara,
                          caixa_regiao):
        """Diferenca pra cama vazia aprendida, com
        normalizacao de luz pelo resto do quadro.
        Devolve (pontos, forma) — 0/2/3."""
        if self.referencia is None:
            return 0, None
        ref = self.referencia
        if ref.shape != pequeno.shape:
            return 0, None
        borrado = _borrar(np, pequeno, 2)
        fora = ~mascara
        if fora.sum() < 200:
            fora = np.ones_like(mascara)
        media_atual = float(borrado[fora].mean())
        media_ref = float(ref[fora].mean())
        desvio_atual = float(borrado[fora].std()) or 1.0
        desvio_ref = float(ref[fora].std()) or 1.0
        ganho = desvio_ref / desvio_atual
        if ganho < 0.25 or ganho > 4.0:
            return 0, None  # luz mudou demais: nao prova
        ajustado = (borrado - media_atual) * ganho \
            + media_ref
        diff = np.abs(ajustado - ref)
        # Ruido amplificado pelo ganho entra no limiar.
        limiar = max(7.0, 5.0 * ganho)
        mascara_diff = diff > limiar
        frac_fora = float(mascara_diff[fora].mean())
        if frac_fora > 0.20:
            # Cena/camera mudou: referencia nao vale
            # pra esta leitura (reaprende no claro).
            return 0, None
        forma = _forma(np, mascara_diff, caixa_regiao)
        larga = forma["largura_quadro"] >= 0.28
        alta = forma["altura_quadro"] >= 0.05
        if larga and alta and forma["fracao"] >= 0.14:
            return 3, forma
        if larga and alta and forma["fracao"] >= 0.07:
            return 2, forma
        return 0, forma

    def _sinal_silhueta(self, np, pequeno, mascara,
                        caixa_regiao):
        """Monte largo/baixo desviando do tom da area.
        Sozinho nao prova (cobertor tambem e monte):
        vale 1 ponto de apoio."""
        ix0, iy0, ix1, iy1 = caixa_regiao
        recorte = _borrar(np, pequeno, 2)[iy0:iy1, ix0:ix1]
        if recorte.size < 100:
            return 0, None
        mediana = float(np.median(recorte))
        desvio = float(np.median(
            np.abs(recorte - mediana))) * 1.4826
        limiar = max(4.0, 1.0 * desvio)
        mascara_monte = np.zeros(
            (ALTURA, LARGURA), dtype=bool)
        mascara_monte[iy0:iy1, ix0:ix1] = (
            np.abs(recorte - mediana) > limiar)
        forma = _forma(np, mascara_monte, caixa_regiao)
        if (0.06 <= forma["fracao"] <= 0.70
                and forma["largura_quadro"] >= 0.30
                and forma["largura_quadro"]
                >= 1.8 * max(0.01, forma["altura_quadro"])):
            return 1, forma
        return 0, forma

    def _sinal_borda(self, np, pequeno, mascara,
                     caixa_regiao):
        """Borda longa (contorno do monte). Apoio: 1."""
        borrado = _borrar(np, pequeno, 1)
        grad_x = np.abs(np.diff(borrado, axis=1,
                                prepend=borrado[:, :1]))
        grad_y = np.abs(np.diff(borrado, axis=0,
                                prepend=borrado[:1, :]))
        grad = np.maximum(grad_x, grad_y)
        ix0, iy0, ix1, iy1 = caixa_regiao
        recorte = grad[iy0:iy1, ix0:ix1]
        if recorte.size < 100:
            return 0
        limiar = max(2.2, float(np.percentile(
            recorte, 90)))
        bordas = recorte > limiar
        fracao = float(bordas.mean())
        # Linha com borda cobrindo boa parte da largura
        # = contorno comprido, nao ruido espalhado.
        cobertura_linha = float(bordas.mean(axis=1).max()) \
            if bordas.shape[0] else 0.0
        if 0.008 <= fracao <= 0.35 \
                and cobertura_linha >= 0.25:
            return 1
        return 0


    # ---------- movimento (v7.6.2: dois niveis) ----------
    # Nivel 1 bruto/pequeno: sensivel ate mosca/dedo,
    # so responde pergunta/legenda, nunca avisa nem
    # vira pessoa. Nivel 2 pessoa: blob plausivel
    # (alongado/area, duas maos somam) + persistencia
    # com score/decaimento no observar().
    def _blobs(self, np, mascara, sinal, celula=4,
               frac_min=0.18):
        """Agrupa mascara em celulas (4x4: braco fino
        de 2-3 px em 160x120 nao some mais) e devolve
        blobs ordenados por area de pixels."""
        cel_h, cel_w = ALTURA // celula, LARGURA // celula
        recorte = mascara.reshape(cel_h, celula,
                                  cel_w, celula)
        ativa = recorte.mean(axis=(1, 3)) >= frac_min
        if not ativa.any():
            return []
        vistos = np.zeros_like(ativa)
        blobs = []
        for cy in range(cel_h):
            for cx in range(cel_w):
                if not ativa[cy, cx] or vistos[cy, cx]:
                    continue
                pilha = [(cy, cx)]
                vistos[cy, cx] = True
                celulas = []
                while pilha:
                    y, x = pilha.pop()
                    celulas.append((y, x))
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            ny, nx = y + dy, x + dx
                            if (0 <= ny < cel_h
                                    and 0 <= nx < cel_w
                                    and ativa[ny, nx]
                                    and not vistos[ny, nx]):
                                vistos[ny, nx] = True
                                pilha.append((ny, nx))
                ys = [c[0] for c in celulas]
                xs = [c[1] for c in celulas]
                caixa = [min(xs) * celula / float(LARGURA),
                         min(ys) * celula / float(ALTURA),
                         (max(xs) + 1) * celula
                         / float(LARGURA),
                         (max(ys) + 1) * celula
                         / float(ALTURA)]
                masc_blob = np.zeros_like(mascara)
                for (y, x) in celulas:
                    masc_blob[y * celula:(y + 1) * celula,
                              x * celula:(x + 1) * celula] \
                        = True
                pixels = mascara & masc_blob
                area_frac = float(pixels.mean())
                area_caixa = max(
                    1e-6, (caixa[2] - caixa[0])
                    * (caixa[3] - caixa[1]))
                sinais = sinal[pixels] \
                    if sinal is not None else None
                if sinais is not None and sinais.size:
                    # Halo de sinal ~0 ao redor do blob
                    # nao conta: TV acendendo e sinal
                    # unico de verdade, corpo e misto.
                    fortes = sinais[np.abs(sinais) > 1.0]
                    pos = float((fortes > 0).mean()) \
                        if fortes.size else 0.5
                    intensidade = float(
                        np.abs(sinais).mean())
                else:
                    pos, intensidade = 0.5, 0.0
                blobs.append({
                    "caixa_norm": caixa,
                    "area_frac": area_frac,
                    "largura": caixa[2] - caixa[0],
                    "altura": caixa[3] - caixa[1],
                    "preenchimento":
                        area_frac / area_caixa,
                    "sinal_unico": max(pos, 1.0 - pos),
                    "intensidade": intensidade,
                    "centro": [(caixa[0] + caixa[2]) / 2.0,
                               (caixa[1] + caixa[3]) / 2.0],
                    "celulas": len(celulas),
                })
        blobs.sort(key=lambda b: b["area_frac"],
                   reverse=True)
        return blobs

    def _combinar_blobs(self, blobs):
        """Duas maos/braco+mao somam: caixa uniao,
        area somada, centro ponderado pela area."""
        caixa = [min(b["caixa_norm"][0] for b in blobs),
                 min(b["caixa_norm"][1] for b in blobs),
                 max(b["caixa_norm"][2] for b in blobs),
                 max(b["caixa_norm"][3] for b in blobs)]
        area = sum(b["area_frac"] for b in blobs)
        peso = max(1e-9, area)
        centro = [sum(b["centro"][i] * b["area_frac"]
                      for b in blobs) / peso
                  for i in (0, 1)]
        area_caixa = max(1e-6, (caixa[2] - caixa[0])
                         * (caixa[3] - caixa[1]))
        return {
            "caixa_norm": caixa, "area_frac": area,
            "largura": caixa[2] - caixa[0],
            "altura": caixa[3] - caixa[1],
            "preenchimento": area / area_caixa,
            "sinal_unico": sum(
                b["sinal_unico"] * b["area_frac"]
                for b in blobs) / peso,
            "intensidade": sum(
                b["intensidade"] * b["area_frac"]
                for b in blobs) / peso,
            "centro": centro,
            "celulas": sum(b["celulas"] for b in blobs),
            "partes": len(blobs),
        }

    def _area_do_movimento(self, blob, regioes):
        """Area ensinada do blob (centro dentro ou
        sobreposicao >=40% da caixa do blob)."""
        caixa = blob["caixa_norm"]
        cx, cy = blob["centro"]
        area_caixa = max(1e-6, (caixa[2] - caixa[0])
                         * (caixa[3] - caixa[1]))
        melhor, melhor_frac = "", 0.0
        for nome, regiao in (regioes or {}).items():
            try:
                x0, y0, x1, y1 = [float(v) for v in regiao]
            except Exception:
                continue
            ix = max(0.0, min(caixa[2], x1)
                     - max(caixa[0], x0))
            iy = max(0.0, min(caixa[3], y1)
                     - max(caixa[1], y0))
            frac = (ix * iy) / area_caixa
            if x0 <= cx <= x1 and y0 <= cy <= y1:
                frac = max(frac, 0.5)
            if frac > melhor_frac:
                melhor, melhor_frac = str(nome), frac
        return melhor if melhor_frac >= 0.4 else ""

    def _repetitivo(self, blob, area):
        """Ventilador/cortina: mesmo blob, mesma caixa,
        leitura apos leitura, fora das areas onde
        pessoa e esperada. Braco acenando na cama/PC
        nao cai aqui; e quem ja foi confirmado pessoa
        nao some por isto (observar segura presenca)."""
        if area in AREAS_PESSOA:
            return False
        historico = list(self._mov_blobs)[-7:]
        if len(historico) < 7:
            return False
        caixas = [b["caixa_norm"] for b in historico]
        caixas.append(blob["caixa_norm"])
        for i in range(4):
            valores = [c[i] for c in caixas]
            if max(valores) - min(valores) > 0.03:
                return False
        areas = [b["area_frac"] for b in historico]
        areas.append(blob["area_frac"])
        media = sum(areas) / len(areas)
        if media <= 0:
            return False
        desvio = (sum((a - media) ** 2 for a in areas)
                  / len(areas)) ** 0.5
        return desvio / media < 0.18

    def _sinal_movimento(self, np, pequeno, regioes,
                         brilho):
        """Frame differencing sensivel em dois niveis.
        hit = blob plausivel de pessoa nesta leitura
        (confirmar exige score no observar); bruto =
        qualquer movimento localizado (mosca/dedo);
        pequeno = bruto sem plausibilidade de pessoa."""
        vazio = {"hit": False, "bruto": False,
                 "pequeno": False, "area": "",
                 "caixa_norm": None, "incerto": False,
                 "motivo": "", "frac_global": 0.0,
                 "forca": 0, "blob": None}
        if self._anterior is None:
            return dict(vazio, motivo="primeira_leitura")
        if brilho is not None and \
                brilho < BRILHO_MINIMO_MOVIMENTO:
            return dict(vazio, incerto=True,
                        motivo="escuro_demais")
        atual_g = _gamma(np, pequeno)
        diff, sigma, d_bruto = _diff_movimento(
            np, atual_g, _gamma(np, self._anterior))
        if self._anterior2 is not None:
            # Movimento lento acumula em 2 leituras.
            diff2, _s2, _d2 = _diff_movimento(
                np, atual_g, _gamma(np, self._anterior2))
            diff = np.maximum(diff, diff2 * 0.8)
        limiar = max(1.8, 3.0 * sigma)
        mascara = diff > limiar
        # Ponto pequeno e rapido (mosca): diff sem
        # blur, limiar alto pro ruido nao entrar.
        limiar_ponto = max(7.0, 11.0 * sigma)
        mascara = mascara | (np.abs(d_bruto)
                             > limiar_ponto)
        frac_global = float(mascara.mean())
        vazio["frac_global"] = frac_global
        # Luz acendeu/apagou, flicker global: mexeu o
        # quadro inteiro, nao e pessoa localizada.
        if frac_global > 0.30 or \
                float((diff > 6.0).mean()) > 0.35:
            return dict(vazio, incerto=True,
                        motivo="mudanca_global")
        blobs = self._blobs(np, mascara, d_bruto)
        if not blobs:
            incerto = bool(
                frac_global >= 0.01
                and brilho is not None and brilho < 45)
            return dict(vazio, incerto=incerto,
                        motivo="sem_blob")
        maior = blobs[0]
        # Nivel 1: movimento bruto localizado. Ruido
        # espalhado (muitos pedacinhos, nenhum blob
        # manda) nao e nem mosca.
        bruto = bool(maior["area_frac"] >= 0.0009
                     and frac_global <= 0.08)
        if frac_global > 0.08 and \
                maior["area_frac"] < 0.002:
            return dict(vazio, incerto=bool(
                brilho is not None and brilho < 45),
                motivo="ruido_espalhado")
        # Nivel 2: partes plausiveis de pessoa. Mosca/
        # ponto rapido e pequeno e nao alongado: fica
        # no nivel 1, nunca confirma pessoa.
        plausiveis = []
        for b in blobs:
            maior_dim = max(b["largura"], b["altura"])
            menor_dim = max(0.01, min(b["largura"],
                                      b["altura"]))
            # Dedo sozinho (maior dimensao curta) fica
            # no nivel pequeno: pessoa pede braco/
            # cabeca/perna, nao um dedinho.
            alongado = (maior_dim >= 0.15
                        and maior_dim >= 1.7 * menor_dim)
            if b["area_frac"] < 0.0003:
                continue
            if b["area_frac"] > 0.35 or \
                    b["largura"] > 0.92 or \
                    b["altura"] > 0.95:
                continue
            if alongado or (b["area_frac"] >= 0.0035
                            and b["preenchimento"]
                            >= 0.25):
                plausiveis.append(b)
        if not plausiveis:
            return dict(vazio, bruto=bruto,
                        pequeno=bruto,
                        caixa_norm=maior["caixa_norm"],
                        motivo="movimento_pequeno"
                        if bruto else "blob_pequeno",
                        blob=maior)
        grupo = [plausiveis[0]]
        for b in plausiveis[1:4]:
            perto = any(
                max(abs(b["centro"][0] - g["centro"][0]),
                    abs(b["centro"][1] - g["centro"][1]))
                <= 0.40 for g in grupo)
            if perto:
                grupo.append(b)
        blob = self._combinar_blobs(grupo)
        area = self._area_do_movimento(blob, regioes)
        # Localizado de verdade: fora das partes
        # plausiveis quase nada mexeu (TV/ruido no
        # resto nao conta junto).
        fora = mascara.copy()
        for b in grupo:
            cx = b["caixa_norm"]
            fora[int(cx[1] * ALTURA):
                 max(int(cx[1] * ALTURA) + 1,
                     int(cx[3] * ALTURA)),
                 int(cx[0] * LARGURA):
                 max(int(cx[0] * LARGURA) + 1,
                     int(cx[2] * LARGURA))] = False
        frac_fora = float(fora.mean())
        if frac_fora > 0.15 and \
                frac_fora > 3.0 * blob["area_frac"]:
            return dict(vazio, bruto=bruto,
                        pequeno=bruto, incerto=True,
                        motivo="movimento_espalhado",
                        blob=blob)
        if (blob["largura"] > 0.75
                or blob["altura"] > 0.75) and \
                blob["preenchimento"] < 0.08:
            return dict(vazio, bruto=bruto,
                        pequeno=bruto, incerto=True,
                        motivo="movimento_espalhado",
                        blob=blob)
        area_min = 0.0011 if area else 0.0016
        if blob["area_frac"] < area_min:
            return dict(vazio, bruto=bruto,
                        pequeno=bruto, area=area,
                        caixa_norm=blob["caixa_norm"],
                        motivo="movimento_pequeno",
                        blob=blob)
        # Retangulo cheio de sinal unico = tela/TV ou
        # luz mudando numa regiao, nao corpo (corpo
        # mexendo tem sinal misto: sai de um lugar,
        # entra em outro). Nem bruto vira: e luz.
        if blob["preenchimento"] >= 0.65 and \
                blob["sinal_unico"] >= 0.88 and \
                blob["area_frac"] >= 0.025:
            return dict(vazio, incerto=True,
                        motivo="flicker_local",
                        blob=blob)
        if self._repetitivo(blob, area):
            return dict(vazio, bruto=bruto,
                        pequeno=False,
                        motivo="objeto_repetitivo",
                        area=area,
                        caixa_norm=blob["caixa_norm"],
                        blob=blob)
        forca = 2 if (blob["area_frac"] >= 0.004
                      or (blob["area_frac"] >= 0.0015
                          and blob["intensidade"]
                          >= 2.2 * limiar)) else 1
        return {"hit": True, "bruto": True,
                "pequeno": False, "area": area,
                "caixa_norm": blob["caixa_norm"],
                "incerto": False, "motivo": "",
                "frac_global": frac_global,
                "forca": forca, "blob": blob}

    def _sinal_levantado(self, np, pequeno, regioes):
        """Maos/bracos levantados PARADOS: silhueta
        vertical fina acima da cama (desvio do fundo
        local, gamma, blur ao longo do braco). Sozinho
        e incerteza honesta; confirma so combinado
        (observar). Travesseiro/monte largo e baixo
        nao entra; listras de cortina (>3) tambem nao.
        Devolve dict hit/area/caixa_norm."""
        vazio = {"hit": False, "area": "",
                 "caixa_norm": None}
        cama = (regioes or {}).get("cama")
        regiao = tuple(cama) if cama else REGIAO_PADRAO
        x0, y0, x1, y1 = [float(v) for v in regiao]
        y0e = max(0.0, y0 - 0.38)
        g = _gamma(np, pequeno)
        fundo = _borrar(np, g, 6)
        desvio = _borrar_eixo(np, g - fundo, 3, 0)
        # Tira faixa horizontal uniforme (borda parede/
        # cama, cabecceira): braco fino e pico local na
        # horizontal, faixa nao e.
        desvio = desvio - _borrar_eixo(np, desvio, 6, 1)
        ix0, ix1 = int(x0 * LARGURA), int(x1 * LARGURA)
        iy0, iy1 = int(y0e * ALTURA), int(y1 * ALTURA)
        recorte = desvio[iy0:iy1, ix0:ix1]
        if recorte.size < 200:
            return vazio
        mediana = float(np.median(recorte))
        sigma = 1.4826 * float(np.median(
            np.abs(recorte - mediana)))
        limiar = max(1.8, 2.6 * sigma)
        mascara = np.zeros((ALTURA, LARGURA), dtype=bool)
        mascara[iy0:iy1, ix0:ix1] = \
            np.abs(recorte) > limiar
        candidatos = []
        for b in self._blobs(np, mascara, desvio):
            cx = b["caixa_norm"]
            if b["altura"] < 0.14:
                continue
            if not (0.02 <= b["largura"] <= 0.10):
                continue
            if b["altura"] < 2.2 * b["largura"]:
                continue
            if b["area_frac"] < 0.0006:
                continue
            # Nasce na cama e sobe acima dela: topo
            # perto/acima do topo da cama, base dentro.
            if cx[1] > y0 + 0.08:
                continue
            if cx[3] < y0 + 0.10 or cx[3] > y1 + 0.02:
                continue
            candidatos.append(b)
        if not candidatos or len(candidatos) > 3:
            return vazio
        blob = self._combinar_blobs(candidatos)
        return {"hit": True,
                "area": "cama" if cama else "",
                "caixa_norm": blob["caixa_norm"],
                "blob": blob}

    # ---------- leitura ----------
    def observar(self, quadro, regioes=None, brilho=None,
                 haar_fraco=False, vazio_forte=False,
                 avancar=True):
        """Uma leitura. regioes: areas ensinadas
        {nome: [x0,y0,x1,y1]}; a cama manda se houver.
        avancar=False = releitura do mesmo quadro (foto):
        avalia sem avancar o historico temporal."""
        np = _numpy()
        pequeno = cinza_pequeno(quadro)
        if pequeno is None:
            return {"presente": self.presente, "pontos": 0,
                    "sinais": [], "area": "",
                    "caixa_norm": None, "fraco": False,
                    "aprendeu_referencia": False,
                    "movimento": False,
                    "movimento_confirmado": False,
                    "movimento_fraco": False,
                    "movimento_incerto": True,
                    "movimento_motivo": "sem_quadro",
                    "movimento_area": "",
                    "movimento_caixa_norm": None,
                    "movimento_hits": 0,
                    "movimento_bruto": False,
                    "movimento_pequeno": False,
                    "movimento_pequeno_recente": False,
                    "silhueta_levantada": False,
                    "levantado_area": "",
                    "movimento_pontos": 0.0}
        if brilho is None:
            brilho = float(pequeno.mean())
        regioes = regioes or {}
        cama = regioes.get("cama")
        cama_ensinada = bool(cama)
        regiao = tuple(cama) if cama else REGIAO_PADRAO
        mascara, caixa_regiao = _mascara_regiao(np, regiao)

        # v7.6.2: movimento em dois niveis primeiro
        # (bruto ate mosca; pessoa so plausivel+score).
        movimento = self._sinal_movimento(
            np, pequeno, regioes, brilho)
        mov_hit = bool(movimento.get("hit"))
        bruto = bool(movimento.get("bruto"))
        pequeno_mov = bool(movimento.get("pequeno"))
        # Objeto repetitivo fora de area nao confirma
        # pessoa nova, mas nao apaga quem ja estava
        # confirmado mexendo no mesmo lugar (maos sem
        # area ensinada viravam "ventilador").
        repetitivo_segura = bool(
            movimento.get("motivo")
            == "objeto_repetitivo" and self.presente)
        # Score temporal com decaimento e consistencia
        # espacial: 2 hits fortes ou 3 fracos confirmam;
        # intermitente acumula; ruido em lugar aleatorio
        # nao soma cheio; 1 frame nunca confirma.
        pontos_hit = 0.0
        if mov_hit:
            pontos_hit = 2.0 if movimento.get(
                "forca") == 2 else 1.0
            centro = (movimento.get("blob") or {}).get(
                "centro")
            if centro and self._mov_centro:
                dist = max(
                    abs(centro[0] - self._mov_centro[0]),
                    abs(centro[1] - self._mov_centro[1]))
                if dist > 0.22:
                    pontos_hit *= 0.5
            if centro:
                self._mov_centro = list(centro)
        if avancar:
            self._mov_hits.append(mov_hit)
            if mov_hit:
                self._mov_pontos = min(
                    4.0, self._mov_pontos + pontos_hit)
                if movimento.get("blob"):
                    self._mov_blobs.append(
                        movimento["blob"])
            else:
                self._mov_pontos = max(
                    0.0, self._mov_pontos - 0.6)
                if sum(self._mov_hits) == 0:
                    self._mov_blobs.clear()
                    self._mov_centro = None
            self._pequeno_hits.append(pequeno_mov)
            if pequeno_mov and \
                    sum(self._pequeno_hits) >= 2:
                self._pequeno_restam = 3
            elif self._pequeno_restam > 0:
                self._pequeno_restam -= 1
            if self._mov_confirmado_restam > 0:
                self._mov_confirmado_restam -= 1
        mov_hits = sum(self._mov_hits)
        # Na releitura da foto (avancar=False), o hit
        # de agora soma com o historico ja lido.
        pontos_total = self._mov_pontos + (
            pontos_hit if (mov_hit and not avancar)
            else 0.0)
        hits_total = mov_hits + (
            1 if (mov_hit and not avancar) else 0)
        movimento_confirmado_agora = bool(
            mov_hit and (pontos_total >= 3.0
                         or (hits_total >= 3
                             and pontos_total >= 2.0)))
        if avancar and movimento_confirmado_agora:
            self._mov_confirmado_restam = 5
        # Confirmado ha pouco continua valendo pra
        # legenda/estado (parou as maos pra foto nao
        # vira "ninguem"); presenca tem histerese
        # propria, isto nao confirma episodio novo.
        movimento_confirmado = bool(
            movimento_confirmado_agora
            or self._mov_confirmado_restam > 0)
        movimento_fraco = bool(
            (mov_hit or repetitivo_segura)
            and not movimento_confirmado_agora)
        if avancar:
            self.movimento_confirmado = \
                movimento_confirmado
        pequeno_recente = bool(
            pequeno_mov or self._pequeno_restam > 0)
        # Maos levantadas paradas (silhueta estatica)
        levantado = self._sinal_levantado(
            np, pequeno, regioes) \
            if brilho >= BRILHO_MINIMO_MOVIMENTO \
            else {"hit": False, "area": "",
                  "caixa_norm": None}
        levantado_hit = bool(levantado.get("hit"))
        if avancar:
            if levantado_hit:
                self._levantado_seguidas += 1
            else:
                self._levantado_seguidas = 0
                self._levantado_segura = 0
        micro_hit, frac_micro, frac_fora = \
            self._sinal_micro(np, pequeno, mascara,
                              caixa_regiao)
        if avancar:
            self._micro_hits.append(bool(micro_hit))
            self._haar_hits.append(bool(haar_fraco))
        micro_hits = sum(self._micro_hits)
        micro_recentes = sum(list(self._micro_hits)[-4:])
        micro_persistente = bool(
            micro_hits >= 3 and micro_recentes >= 1)
        pontos_micro = (3 if micro_hits >= 5
                        and micro_recentes >= 2 else
                        2 if micro_persistente else 0)
        pontos_ref, forma_ref = self._sinal_referencia(
            np, pequeno, mascara, caixa_regiao)
        pontos_monte, forma_monte = self._sinal_silhueta(
            np, pequeno, mascara, caixa_regiao)
        pontos_borda = self._sinal_borda(
            np, pequeno, mascara, caixa_regiao) \
            if (pontos_monte or pontos_ref
                or pontos_micro) else 0
        pontos_haar = 2 if any(self._haar_hits) else 0

        pontos_mov = (4 if movimento_confirmado_agora
                      else 1 if movimento_fraco else 0)
        pontos_levantado = 2 if levantado_hit else 0
        familias = sum(1 for p in (pontos_micro,
                                   pontos_ref,
                                   pontos_monte,
                                   pontos_borda,
                                   pontos_haar,
                                   pontos_mov,
                                   pontos_levantado) if p)
        pontos = (pontos_micro + pontos_ref
                  + pontos_monte + pontos_borda
                  + pontos_haar + pontos_mov
                  + pontos_levantado)
        sinais = []
        if movimento_confirmado_agora:
            sinais.append("movimento_pessoa")
        elif movimento_fraco:
            sinais.append("movimento_fraco")
        elif pequeno_mov:
            sinais.append("movimento_pequeno")
        if levantado_hit:
            sinais.append("silhueta_levantada")
        if pontos_micro:
            sinais.append("respiracao")
        if pontos_ref:
            sinais.append("cama_diferente_da_vazia")
        if pontos_monte:
            sinais.append("silhueta_deitada")
        if pontos_borda:
            sinais.append("borda_do_monte")
        if pontos_haar:
            sinais.append("haar_fraco")

        # Qualificador: sinal que objeto parado nao
        # tem. Respiracao persistente sempre; referencia
        # forte so na cama ENSINADA (fora dela, objeto
        # comprido novo nao vira gente sem respirar).
        qualifica = bool(
            micro_persistente
            or (pontos_ref >= 3 and cama_ensinada))
        confirma_agora = bool(
            pontos >= 4 and familias >= 2 and qualifica
            and brilho >= BRILHO_MINIMO_CONFIRMA)
        # Movimento sustentado confirma sozinho como
        # pessoa SEM NOME (a persistencia 3-em-5 ja e
        # a histerese de entrada; nome nunca daqui).
        if movimento_confirmado_agora and \
                brilho >= BRILHO_MINIMO_MOVIMENTO:
            confirma_agora = True
        # Silhueta levantada so confirma combinada com
        # sinal que objeto parado nao tem (movimento
        # fraco de pessoa acumulando, respiracao, Haar
        # fraco ou cama diferente da vazia) ou com
        # persistencia + pontos de outras familias.
        # Sozinha: incerteza honesta, nunca pessoa.
        if levantado_hit and \
                brilho >= BRILHO_MINIMO_MOVIMENTO and (
                    self._mov_pontos >= 1.0
                    or micro_persistente
                    or pontos_haar
                    or pontos_ref >= 2
                    or (self._levantado_seguidas >= 4
                        and pontos >= 5
                        and familias >= 3)):
            confirma_agora = True

        aprendeu = False
        if avancar:
            if confirma_agora:
                self._confirma_seguidas += 1
                self._sem_sinal_seguidas = 0
                if movimento_confirmado_agora or \
                        self._confirma_seguidas >= 2:
                    self.presente = True
            elif self.presente:
                if micro_hit or mov_hit \
                        or repetitivo_segura:
                    self._sem_sinal_seguidas = 0
                elif levantado_hit and \
                        self._levantado_segura < 15:
                    # Maos paradas levantadas seguram a
                    # presenca um tempo, nao pra sempre
                    # (objeto parecido nao prende episodio).
                    self._levantado_segura += 1
                    self._sem_sinal_seguidas = 0
                else:
                    self._sem_sinal_seguidas += 1
                    # Histerese: sinal fraco restante
                    # segura mais um pouco; sem nada,
                    # sai em 4 leituras. Respiracao ou
                    # confirma zera a conta (dormindo
                    # nao oscila pra "saiu").
                    teto = 6 if pontos >= 2 else 4
                    if self._sem_sinal_seguidas >= teto:
                        self.presente = False
                        self._confirma_seguidas = 0
            else:
                self._confirma_seguidas = 0
            # Luz boa + vazio confiante fecha mais
            # rapido (saiu e acendeu a luz).
            if self.presente and vazio_forte \
                    and not mov_hit and not levantado_hit \
                    and brilho >= BRILHO_APRENDE_VAZIA \
                    and pontos <= 3:
                self._sem_sinal_seguidas += 1
                if self._sem_sinal_seguidas >= 2:
                    self.presente = False
                    self._confirma_seguidas = 0
            micro_global = max(0.0, frac_micro - frac_fora)
            # Monte/borda parados nao bloqueiam: sao
            # exatamente a cama vazia que a referencia
            # guarda. Respiracao/diff bloqueiam.
            aprendeu = self._talvez_aprender_vazia(
                np, pequeno, brilho, vazio_forte,
                bool(micro_persistente or mov_hit
                     or movimento_confirmado_agora
                     or levantado_hit
                     or pontos_ref >= 2),
                micro_global)
            self._anterior2 = self._anterior
            self._anterior = pequeno

        caixa_norm = None
        if movimento_confirmado_agora and \
                movimento.get("caixa_norm"):
            caixa_norm = movimento["caixa_norm"]
        elif levantado_hit and \
                levantado.get("caixa_norm"):
            caixa_norm = levantado["caixa_norm"]
        else:
            for forma in (forma_ref, forma_monte):
                if forma and forma.get("caixa_norm"):
                    caixa_norm = forma["caixa_norm"]
                    break
        # Area: movimento confirmado manda (porta nao
        # vira cama); sem ele, cama ensinada de sempre.
        area_resultado = ""
        if movimento_confirmado_agora and \
                movimento.get("area"):
            area_resultado = movimento["area"]
        elif levantado_hit and levantado.get("area"):
            area_resultado = levantado["area"]
        elif cama_ensinada:
            area_resultado = "cama"
        elif movimento_confirmado_agora:
            area_resultado = ""
        resultado = {
            "presente": bool(self.presente),
            "pontos": int(pontos),
            "sinais": sinais,
            "area": area_resultado,
            "caixa_norm": caixa_norm,
            "fraco": bool(not self.presente
                          and (pontos >= 2
                               or movimento_fraco
                               or levantado_hit
                               or movimento.get(
                                   "incerto"))),
            "aprendeu_referencia": bool(aprendeu),
            "ref_versao": self.ref_versao,
            "micro_hits": int(micro_hits),
            # v7.6.1 estado do movimento (comando
            # 'tem movimento ai?' e legenda leem daqui)
            "movimento": bool(mov_hit),
            "movimento_confirmado": bool(
                movimento_confirmado),
            "movimento_fraco": bool(movimento_fraco),
            "movimento_incerto": bool(
                movimento.get("incerto")),
            "movimento_motivo": str(
                movimento.get("motivo") or ""),
            "movimento_area": str(
                movimento.get("area") or ""),
            "movimento_caixa_norm": movimento.get(
                "caixa_norm"),
            "movimento_hits": int(mov_hits),
            "movimento_bruto": bool(bruto),
            "movimento_pequeno": bool(pequeno_mov),
            "movimento_pequeno_recente": bool(
                pequeno_recente),
            "movimento_pontos": float(self._mov_pontos),
            "silhueta_levantada": bool(levantado_hit),
            "levantado_area": str(
                levantado.get("area") or ""),
            "levantado_caixa_norm": levantado.get(
                "caixa_norm"),
            "brilho": float(brilho),
        }
        if avancar:
            self.ultimo_resultado = resultado
        return resultado

    def esquecer_presenca(self):
        """Olhos fechados por ordem dele: presenca
        fraca nao fica afirmada sem olhar. Referencia
        da cama vazia fica (e da cama, nao dele)."""
        self.presente = False
        self._confirma_seguidas = 0
        self._sem_sinal_seguidas = 0
        self._micro_hits.clear()
        self._haar_hits.clear()
        self._mov_hits.clear()
        self._mov_blobs.clear()
        self.movimento_confirmado = False
        self._mov_pontos = 0.0
        self._mov_centro = None
        self._mov_confirmado_restam = 0
        self._pequeno_hits.clear()
        self._pequeno_restam = 0
        self._levantado_seguidas = 0
        self._levantado_segura = 0
        self._anterior = None
        self._anterior2 = None
        self.ultimo_resultado = {}


def salvar_referencia(caminho, analisador):
    """Grava a miniatura da cama vazia (600, local).
    Nunca vai pro zip/correio (atualizador barra)."""
    if analisador is None \
            or analisador.referencia is None:
        return False
    np = _numpy()
    try:
        img = np.clip(analisador.referencia, 0, 255) \
            .astype("uint8")
        cabecalho = json.dumps({
            "largura": LARGURA, "altura": ALTURA,
            "meta": analisador.meta_ref}).encode("utf-8")
        tmp = caminho + ".tmp"
        with open(tmp, "wb") as f:
            f.write(b"ULTRON-CAMA-VAZIA-1\n")
            f.write(str(len(cabecalho)).encode("ascii")
                    + b"\n")
            f.write(cabecalho)
            f.write(img.tobytes())
        os.chmod(tmp, 0o600)
        os.replace(tmp, caminho)
        os.chmod(caminho, 0o600)
        return True
    except Exception:
        return False


def carregar_referencia(caminho, analisador):
    """Le a miniatura guardada, se houver e couber."""
    np = _numpy()
    try:
        with open(caminho, "rb") as f:
            dados = f.read()
        linhas = dados.split(b"\n", 2)
        if len(linhas) != 3 \
                or linhas[0] != b"ULTRON-CAMA-VAZIA-1":
            return False
        tamanho = int(linhas[1])
        cabecalho = json.loads(
            linhas[2][:tamanho].decode("utf-8"))
        corpo = linhas[2][tamanho:]
        if cabecalho.get("largura") != LARGURA \
                or cabecalho.get("altura") != ALTURA \
                or len(corpo) != LARGURA * ALTURA:
            return False
        img = np.frombuffer(corpo, dtype="uint8") \
            .reshape(ALTURA, LARGURA).astype("float32")
        analisador.definir_referencia(
            img, cabecalho.get("meta") or {})
        return True
    except Exception:
        return False
