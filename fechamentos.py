# fechamentos.py — Ultron v7.6.8 (base v7.4.8)
# v7.6.8 (relato real: 'Dormi nao dormiu, olhos
# desligou'): 'dormi' e variacoes claras nao eram
# reconhecidas e caiam em rota parcial que so
# fechava os olhos. Agora dormi/dorme/vai dormir/
# pode dormir = sono atomico (entalho dorme tudo
# junto, pilula dormindo) e acorda/acorda ai =
# acorda tudo junto. 'fecha de verdade' continua
# sendo sair de verdade (exit + vigia respeita).
# v7.4.8 (print Telegram 21:16: "Painel em stand-by"
# 3x no mesmo minuto): o dedup lia o disco so na
# abertura e gravava por cima com a memoria velha —
# instancia nova/reinicio sobreposto (vigia, update)
# nao via o aviso da outra e repetia, e limpar() nem
# persistia. Agora deve_avisar RELE o estado a cada
# chamada (funde pelo maior instante), grava sob
# trava de arquivo entre processos, dedup tambem
# pelo TEXTO do aviso e limpar() persiste. Cooldown
# 5 min: fechar/abrir repetido, reinicio, troca de
# aba e piscada nao rearmam em <2 min.
# v7.3.6 (spam no Telegram do Carlos: 'Painel fechado
# stand-by' repetido): causa era expandir() no hover da
# pilula limpando o dedup — cada abrir/fechar rapido
# avisava de novo, e reinicio zerava a memoria. Agora
# cooldown de 5 min NAO e limpo ao expandir e persiste
# no disco: 1 aviso por transicao real, sem rajada.
# v7.3.2 (print do Carlos): aviso de stand-by entrou
# 2x seguidas na Conversa. DeduplicadorAvisos: mesmo
# aviso (stand-by/sono/fechamento) uma vez por episodio,
# com cooldown — rajada vira 1 aviso, Diario sem duplicar.
# v7.1.7 (regra nova do Carlos): fechar o painel
# NAO mata o Ultron — ele fica em stand-by na
# pilula, vivo; se o processo morrer, o vigia
# reabre em segundos (vigia_queda.py). So o comando
# explicito de dormir/fechar de verdade
# (reconhecer_pedido_dormir: "dorme", "fecha de
# verdade"...) mantem fechado ate abrir de novo. O
# mordomo ofendido continua igual: fechamentos
# repetidos, carinha brava, trava de 60 s — e o
# "dorme" fura a trava, porque e a saida explicita.
# Ideia do Carlos: se ele fechar o Ultron varias vezes
# seguidas, o Ultron fica com carinha de bravo e
# "trava", nao deixando fechar mais por um tempo — em
# personagem, mordomo ofendido. Depois de um tempo ou
# com pedido educado ("por favor, fecha"), libera.
#
# Regra de ouro: NUNCA prender o Carlos de verdade.
# A trava e brincadeira de 60 segundos e tem tres
# saidas claras, ditas no aviso: esperar passar,
# dizer "por favor, fecha" na Conversa, ou tentar
# fechar de novo e confirmar "Fechar de verdade" no
# dialogo. Qualquer saida usada perdoa a sequencia.
#
# Aqui e so a logica pura (biblioteca padrao, sem Qt):
# contar fechamentos pedidos numa janela de tempo,
# decidir se a abertura nasce ofendida e reconhecer o
# pedido educado e o de dormir de verdade. Quem
# desenha a cara de bravo, ignora
# o fechamento e conversa e o entalho.py. Reiniciar/
# atualizar NAO conta como fechamento. Fechamento por
# queda tambem nao (quem cuida e o vigia_queda.py).
import json
import os
import re
import threading
import time
import unicodedata

ARQ_ESTADO = "fechamentos_estado.json"
JANELA_S = 900           # 15 min: "varias vezes seguidas"
LIMITE_FECHAMENTOS = 3   # fechou 3x na janela = ofendido
TRAVA_S = 60             # 1 minutinho de birra, so


def pasta_ultron():
    return os.path.dirname(os.path.abspath(__file__))


def _caminho(pasta=None):
    return os.path.join(pasta or pasta_ultron(), ARQ_ESTADO)


def _ler_estado(pasta=None):
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return {}
    return dados if isinstance(dados, dict) else {}


def _ler(pasta=None):
    dados = _ler_estado(pasta)
    brutos = dados.get("fechamentos")
    if not isinstance(brutos, list):
        return []
    saida = []
    for valor in brutos:
        try:
            saida.append(float(valor))
        except Exception:
            pass
    return saida


def _gravar(fechamentos, pasta=None):
    try:
        caminho = _caminho(pasta)
        temporario = caminho + ".tmp"
        dados = _ler_estado(pasta)
        dados["fechamentos"] = list(fechamentos)
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def _na_janela(fechamentos, agora):
    return [t for t in fechamentos
            if 0 <= agora - t <= JANELA_S]


def registrar_fechamento(agora=None, pasta=None):
    """Fechamento pedido pelo Carlos: anota e devolve
    quantos foram na janela (com este)."""
    agora = time.time() if agora is None else float(agora)
    fechamentos = _na_janela(_ler(pasta), agora)
    fechamentos.append(agora)
    _gravar(fechamentos, pasta)
    return len(fechamentos)


def avaliar_abertura(agora=None, pasta=None):
    """Abertura nasce ofendida? Devolve dict com
    ofendido (bool) e fechamentos (n na janela)."""
    agora = time.time() if agora is None else float(agora)
    fechamentos = _na_janela(_ler(pasta), agora)
    # Poda o velho ja na abertura, sem apagar a
    # sequencia que ainda esta na janela.
    _gravar(fechamentos, pasta)
    return {
        "ofendido": len(fechamentos) >= LIMITE_FECHAMENTOS,
        "fechamentos": len(fechamentos),
    }


def perdoar(pasta=None):
    """Sequencia perdoada: trava cumprida ou saida
    clara usada (pedido educado/dialogo). Proxima
    abertura nasce normal."""
    return _gravar([], pasta)


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFD", str(texto or "").lower())
    return "".join(c for c in bruto
                   if unicodedata.category(c) != "Mn")


# Frases inteiras e so elas: "fecha a noticia", "fecha
# o mapa" e afins nunca fecham o Ultron.
_RE_FECHAR = re.compile(
    r"^(ultron[, ]*)?"
    r"(fecha|fechar|pode fechar|fecha ai|fecha logo)"
    r"( (o|a) ultron| voce| vc)?[.!]*$")
_RE_FECHAR_EDUCADO = re.compile(
    r"^(ultron[, ]*)?"
    r"(por favor[, ]*(fecha|fechar|pode fechar)"
    r"( (o|a) ultron| voce| vc)?"
    r"|(fecha|fechar|pode fechar)"
    r"( (o|a) ultron| voce| vc)?[, ]*por favor)"
    r"[.!]*$")


def reconhecer_pedido_fechar(texto):
    """'educado', 'direto' ou None.

    Educado: "por favor, fecha" e variacoes — libera
    ate a trava do mordomo ofendido. Direto: "fecha",
    "fecha o ultron" — fecha normal, mas na trava
    recebe o aviso com as saidas claras.
    """
    limpo = re.sub(r"\s+", " ",
                   _sem_acento(texto)).strip(" .!?")
    if _RE_FECHAR_EDUCADO.match(limpo):
        return "educado"
    if _RE_FECHAR.match(limpo):
        return "direto"
    return None


# Dormir de verdade (v7.1.7): a UNICA ordem que mantem
# o Ultron fechado. Frase inteira e so ela — "quero
# dormir", "dorme bem", "fecha a noticia de verdade"
# nunca dormem o Ultron.
_RE_DORMIR = re.compile(
    r"^(ultron[, ]*)?"
    r"(por favor[, ]*)?"
    r"(dorme|dormi|dormir|vai dormir|pode dormir"
    r"|dorme ai|dormi ai|dorme agora|dorme de verdade"
    r"|vai dormi|pode dormi|dormir agora"
    r"|fecha de verdade|fechar de verdade"
    r"|fecha pra valer|fechar pra valer"
    r"|encerra de verdade|encerrar de verdade"
    r"|desliga de verdade)"
    r"( (o|a) ultron| voce| vc)?"
    r"([, ]*por favor)?[.!]*$")


def reconhecer_pedido_sair(texto):
    """'fecha de verdade' e cia: sair do processo
    (vigia respeita). Diferente de dormir: sono
    atomico mantem a pilula dormindo e aceita
    'acorda'."""
    limpo = re.sub(r"\s+", " ",
                   _sem_acento(texto)).strip(" .!?")
    return bool(re.match(
        r"^(ultron[, ]*)?(por favor[, ]*)?"
        r"(fecha de verdade|fechar de verdade"
        r"|fecha pra valer|fechar pra valer"
        r"|encerra de verdade|encerrar de verdade"
        r"|desliga de verdade)"
        r"( (o|a) ultron| voce| vc)?"
        r"([, ]*por favor)?[.!]*$", limpo))


_RE_ACORDAR = re.compile(
    r"^(ultron[, ]*)?"
    r"(por favor[, ]*)?"
    r"(acorda|acordar|acorda ai|acorda agora"
    r"|pode acordar|volta a mexer|acorde)"
    r"( (o|a) ultron| voce| vc)?"
    r"([, ]*por favor)?[.!]*$")


def reconhecer_pedido_acordar(texto):
    """'acorda' e variacoes claras, frase inteira.
    Conversa ('acorda cedo amanha') nao acorda nada
    porque nem dormindo ele esta — e o entalho so
    usa isto dormindo ou pra confirmar acordado."""
    limpo = re.sub(r"\s+", " ",
                   _sem_acento(texto)).strip(" .!?")
    return bool(_RE_ACORDAR.match(limpo))


def reconhecer_pedido_dormir(texto):
    """True se e a ordem explicita de dormir/fechar
    de verdade: "dorme", "fecha de verdade" e
    variacoes curtas, frase inteira."""
    limpo = re.sub(r"\s+", " ",
                   _sem_acento(texto)).strip(" .!?")
    return bool(_RE_DORMIR.match(limpo))


COOLDOWN_AVISO_S = 300


class DeduplicadorAvisos(object):
    """Um aviso por episodio (v7.3.2, reforcado v7.4.8).

    deve_avisar(chave) True so na primeira vez dentro do
    cooldown. Com persistir=True, RELE o disco a cada
    chamada e grava fundido sob trava de arquivo:
    reinicio, instancia sobreposta (vigia/update) e
    outra janela veem o aviso ja dado e nao repetem.
    deve_avisar_texto(chave, texto): mesmo TEXTO em
    janela curta tambem nao sai de novo, venha de que
    chave vier (Conversa+Telegram+voz = 1 aviso).
    limpar() encerra o episodio e persiste."""

    def __init__(self, cooldown_s=COOLDOWN_AVISO_S,
                 pasta=None, persistir=False):
        self.cooldown_s = float(cooldown_s)
        self.pasta = pasta
        self.persistir = bool(persistir)
        self._trava = threading.Lock()
        self._ultimos = {}
        self._recarregar()

    def _recarregar(self):
        """Funde o disco na memoria (maior instante
        vence): aviso de outra instancia/reinicio
        entra aqui antes de decidir."""
        if not self.persistir:
            return
        avisos = _ler_estado(self.pasta).get("avisos")
        if isinstance(avisos, dict):
            for chave, quando in avisos.items():
                try:
                    quando = float(quando)
                except Exception:
                    continue
                chave = str(chave)
                if quando > float(
                        self._ultimos.get(chave) or 0):
                    self._ultimos[chave] = quando

    def _persistir(self):
        if not self.persistir:
            return
        try:
            dados = _ler_estado(self.pasta)
            # Funde com o que outra instancia gravou
            # (nunca apaga aviso alheio por cima).
            avisos = dados.get("avisos")
            fundido = {}
            if isinstance(avisos, dict):
                for chave, quando in avisos.items():
                    try:
                        fundido[str(chave)] = float(quando)
                    except Exception:
                        pass
            for chave, quando in self._ultimos.items():
                if float(quando) > float(
                        fundido.get(chave) or 0):
                    fundido[chave] = float(quando)
            # Poda o muito velho (arquivo leve), pelo
            # maior instante gravado (relogio de teste
            # nao apaga aviso recente).
            referencia = max(fundido.values()) \
                if fundido else time.time()
            limite = referencia - max(
                self.cooldown_s * 4, 3600)
            fundido = {c: q for c, q in fundido.items()
                       if q >= limite}
            self._ultimos = dict(fundido)
            dados["avisos"] = fundido
            caminho = _caminho(self.pasta)
            temporario = "%s.tmp%d" % (
                caminho, os.getpid())
            with open(temporario, "w",
                      encoding="utf-8") as f:
                json.dump(dados, f)
            os.replace(temporario, caminho)
        except Exception:
            pass

    def _com_trava_arquivo(self, funcao):
        """Serializa ler-decidir-gravar entre processos
        (fcntl quando houver; sem ele, trava da thread
        + releitura ja seguram o caso comum)."""
        if not self.persistir:
            return funcao()
        trava = None
        try:
            import fcntl
            trava = open(_caminho(self.pasta) + ".lock",
                         "a+")
            fcntl.flock(trava, fcntl.LOCK_EX)
        except Exception:
            trava = None
        try:
            return funcao()
        finally:
            if trava is not None:
                try:
                    trava.close()
                except Exception:
                    pass

    def _recente(self, chave, agora):
        ultimo = self._ultimos.get(str(chave))
        if ultimo is None:
            return False
        # Instante no futuro (relogio voltou): trata
        # como recente — anti-spam manda; so destrava
        # se o futuro for absurdo (> cooldown).
        return (agora - float(ultimo)
                < self.cooldown_s
                and float(ultimo) - agora
                <= self.cooldown_s)

    def deve_avisar(self, chave, agora=None):
        agora = time.time() if agora is None else float(agora)
        with self._trava:
            def _decidir():
                self._recarregar()
                if self._recente(chave, agora):
                    return False
                self._ultimos[str(chave)] = agora
                self._persistir()
                return True
            return self._com_trava_arquivo(_decidir)

    def deve_avisar_texto(self, chave, texto,
                          agora=None):
        """1 aviso por episodio E por texto: mesmo
        aviso repetido em janela curta nao sai de
        novo (Conversa+Telegram+voz), mesmo se vier
        por outra chave/caminho."""
        agora = time.time() if agora is None else float(agora)
        chave_texto = "texto:" + _sem_acento(
            re.sub(r"\s+", " ", str(texto or ""))
            .strip().lower())
        with self._trava:
            def _decidir():
                self._recarregar()
                if self._recente(chave, agora) or \
                        self._recente(chave_texto, agora):
                    return False
                self._ultimos[str(chave)] = agora
                self._ultimos[chave_texto] = agora
                self._persistir()
                return True
            return self._com_trava_arquivo(_decidir)

    def registrar(self, chave, texto=None, agora=None):
        """Marca como avisado SEM avisar (episodio
        suprimido por piscada nao rearma depois)."""
        agora = time.time() if agora is None else float(agora)
        with self._trava:
            def _gravar():
                self._recarregar()
                self._ultimos[str(chave)] = agora
                if texto:
                    chave_texto = "texto:" + _sem_acento(
                        re.sub(r"\s+", " ",
                               str(texto or ""))
                        .strip().lower())
                    self._ultimos[chave_texto] = agora
                self._persistir()
                return True
            return self._com_trava_arquivo(_gravar)

    def limpar(self, chave=None):
        with self._trava:
            def _limpar():
                self._recarregar()
                if chave is None:
                    self._ultimos = {}
                else:
                    self._ultimos.pop(str(chave), None)
                self._persistir_limpeza(chave)
                return True
            return self._com_trava_arquivo(_limpar)

    def _persistir_limpeza(self, chave):
        # Limpeza precisa apagar do disco tambem (a
        # fusao por maior instante ressuscitaria).
        if not self.persistir:
            return
        try:
            dados = _ler_estado(self.pasta)
            avisos = dados.get("avisos")
            fundido = {}
            if isinstance(avisos, dict):
                for c, q in avisos.items():
                    try:
                        fundido[str(c)] = float(q)
                    except Exception:
                        pass
            if chave is None:
                fundido = {}
            else:
                fundido.pop(str(chave), None)
                for c, q in self._ultimos.items():
                    if float(q) > float(
                            fundido.get(c) or 0):
                        fundido[c] = float(q)
            self._ultimos = dict(fundido)
            dados["avisos"] = fundido
            caminho = _caminho(self.pasta)
            temporario = "%s.tmp%d" % (
                caminho, os.getpid())
            with open(temporario, "w",
                      encoding="utf-8") as f:
                json.dump(dados, f)
            os.replace(temporario, caminho)
        except Exception:
            pass
