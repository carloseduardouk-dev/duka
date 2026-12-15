# casa_mao.py — Ultron v7.6.8
# Ordem do Senhor: "HA mão a mais dele." Ultron e
# o cerebro/personalidade no PC; o Home Assistant
# e a mao que alcanca os aparelhos. Comando dele
# -> resolve entidade aprendida -> HA executa ->
# CONFERE o efeito relendo -> confirma curto so
# se mudou; nao mudou, confessa o que viu. Fila
# simples um por vez na ordem. Cenas so as que
# ele montar/aprovar, cada acao conferida, com
# desfazer voltando estados anteriores. Portao/
# fechadura/alarme/camera de seguranca: confirmacao
# explicita a cada uso, nunca automatico. Token
# so no cofre (casa_ha), nunca passa por aqui.
import os
import queue
import threading
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CENAS = "casa_cenas.json"
ARQUIVO_MAO = "casa_mao_estado.json"

DOMINIOS_SENSIVEIS = ("lock", "alarm_control_panel")
_PALAVRAS_SENSIVEIS = ("portao", "portão", "fechadura",
                       "alarme", "camera de seguranca",
                       "câmera de segurança")


def eh_sensivel(entity_id, nome=""):
    dominio = str(entity_id or "").split(".", 1)[0]
    if dominio in DOMINIOS_SENSIVEIS:
        return True
    texto = (str(entity_id or "") + " "
             + str(nome or "")).lower()
    return any(p in texto for p in _PALAVRAS_SENSIVEIS)


def _caminho_cenas(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_CENAS)


def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_MAO)


def carregar_cenas(pasta=None):
    import persistencia as _per
    dados = _per.ler_json(_caminho_cenas(pasta), {})
    return dados if isinstance(dados, dict) else {}


def montar_cena(nome, acoes, pasta=None,
                aprovado=False):
    """Cena so nasce com sim dele. acoes: lista de
    {entity_id, acao} (ligar/desligar)."""
    nome = str(nome or "").strip().lower()[:40]
    if not aprovado:
        return False, ("Não montei a cena '%s', "
                       "Senhor — falta seu sim. "
                       "Nenhuma cena nasce ligada "
                       "sozinha." % nome)
    limpas = []
    for item in acoes or []:
        eid = str((item or {}).get("entity_id") or "")
        acao = str((item or {}).get("acao") or "")
        if "." in eid and acao in ("ligar", "desligar"):
            limpas.append({"entity_id": eid,
                           "acao": acao})
    if not nome or not limpas:
        return False, ("Cena sem nome ou sem ação "
                       "não serve, Senhor.")
    cenas = carregar_cenas(pasta)
    cenas[nome] = {"acoes": limpas,
                   "montada_em": time.time()}
    import persistencia as _per
    _per.gravar_json(_caminho_cenas(pasta), cenas)
    return True, ("Cena '%s' montada, Senhor: %d "
                  "ação(ões), cada uma conferida. "
                  "Diz '%s' pra rodar e 'desfaz' "
                  "pra voltar." % (nome, len(limpas),
                                   nome))


def _registrar_ultima(registro, pasta=None):
    import persistencia as _per
    _per.gravar_json(_caminho_estado(pasta), registro)


def ultima_acao(pasta=None):
    import persistencia as _per
    dados = _per.ler_json(_caminho_estado(pasta), {})
    return dados if isinstance(dados, dict) else {}


class MaoHA(object):
    """Fila ordenada da mao: um comando por vez, na
    ordem, cada um conferido. executor(entity_id,
    acao) -> (ok, texto) injetavel pros testes;
    padrao usa casa_ha.controlar (confere relendo).
    leitor(entity_id) -> estado str, pra desfazer."""

    def __init__(self, pasta=None, cfg=None,
                 transporte=None, executor=None,
                 leitor=None, dormir=None):
        self.pasta = pasta
        self.cfg = cfg
        self.transporte = transporte
        self._executor = executor
        self._leitor = leitor
        self._dormir = dormir
        self._fila = queue.Queue()
        self._trava = threading.RLock()
        self._rodando = False
        self._desfazer = []

    def _executar_um(self, entity_id, acao, nome=""):
        if self._executor is not None:
            return self._executor(entity_id, acao)
        import casa_ha as _casa
        return _casa.controlar(
            entity_id, acao, cfg=self.cfg,
            pasta=self.pasta,
            transporte=self.transporte,
            dormir=self._dormir)

    def _ler_estado(self, entity_id):
        if self._leitor is not None:
            return self._leitor(entity_id)
        import casa_ha as _casa
        cliente = _casa.ClienteHA(self.cfg, self.pasta,
                                  self.transporte)
        estado = cliente.estado_entidade(entity_id)
        return str((estado or {}).get("state") or "")

    def pedir(self, entity_id, acao, nome="",
              confirmado=False):
        """Enfileira e executa na ordem (sincrono
        pra quem chama em thread). Sensivel sem
        confirmacao explicita: nao executa."""
        if eh_sensivel(entity_id, nome) and \
                not confirmado:
            return False, (
                "%s é portão/fechadura/alarme, "
                "Senhor — isso pede seu sim "
                "explícito a cada uso. Diz 'sim, "
                "%s' que eu faço e confiro."
                % (nome or entity_id, acao))
        resultado = {}
        self._fila.put((entity_id, acao, nome,
                        resultado))
        # Um por vez, na ordem da fila: quem chega
        # depois espera a vez, sem embolar.
        with self._trava:
            self._rodando = True
            try:
                while True:
                    eid, ac, nm, res = self._fila.get()
                    try:
                        antes = self._ler_estado(eid)
                    except Exception:
                        antes = ""
                    try:
                        ok, texto = self._executar_um(
                            eid, ac, nm)
                    except Exception:
                        ok, texto = False, (
                            "A mão falhou falando com "
                            "o assistente da casa, "
                            "Senhor — não repito em "
                            "loop.")
                    res["ok"] = bool(ok)
                    res["texto"] = texto
                    registro = {
                        "quando": time.time(),
                        "entity_id": eid, "acao": ac,
                        "nome": nm or eid,
                        "conferido": bool(ok),
                        "estado_antes": antes,
                        "texto": str(texto)[:200]}
                    try:
                        _registrar_ultima(registro,
                                          self.pasta)
                    except Exception:
                        pass
                    if ok and antes in ("on", "off",
                                        "playing",
                                        "paused"):
                        inversa = ("desligar"
                                   if ac == "ligar"
                                   else "ligar")
                        self._desfazer.append(
                            {"entity_id": eid,
                             "acao": inversa,
                             "nome": nm})
                    self._fila.task_done()
                    if res is resultado:
                        break
            finally:
                self._rodando = False
        return resultado.get("ok", False), \
            resultado.get("texto", "")

    def executar_cena(self, nome, confirmado=False):
        cenas = carregar_cenas(self.pasta)
        cena = cenas.get(str(nome or "").lower())
        if not cena:
            return False, (
                "Não tenho cena '%s' montada, "
                "Senhor. Monta comigo na tela Casa "
                "ou diz o que ela faz que eu "
                "proponho e só ligo com seu sim."
                % nome)
        textos = []
        tudo_ok = True
        for item in cena.get("acoes") or []:
            ok, texto = self.pedir(
                item["entity_id"], item["acao"],
                confirmado=confirmado)
            textos.append(texto)
            tudo_ok = tudo_ok and ok
        if tudo_ok:
            return True, ("Cena '%s' feita e "
                          "conferida, Senhor. 'Desfaz' "
                          "volta como estava." % nome)
        return False, ("Cena '%s' não confirmou "
                       "tudo, Senhor: %s"
                       % (nome, " ".join(textos)[:300]))

    def desfazer(self):
        if not self._desfazer:
            return False, ("Nada pra desfazer, "
                           "Senhor — nenhuma ação da "
                           "mão registrada nesta "
                           "sessão.")
        itens, self._desfazer = self._desfazer, []
        textos = []
        tudo_ok = True
        for item in reversed(itens):
            ok, texto = self.pedir(
                item["entity_id"], item["acao"],
                item.get("nome") or "",
                confirmado=True)
            textos.append(texto)
            tudo_ok = tudo_ok and ok
        # Desfazer nao vira novo desfazer em loop.
        self._desfazer = []
        if tudo_ok:
            return True, ("Desfeito, Senhor: voltei "
                          "%d ação(ões) como estava."
                          % len(itens))
        return False, ("Desfazer não confirmou "
                       "tudo, Senhor: %s"
                       % " ".join(textos)[:300])


_mao = None


def mao(pasta=None):
    global _mao
    if _mao is None:
        _mao = MaoHA(pasta=pasta)
    return _mao
