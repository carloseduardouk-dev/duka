# automacao_presenca.py — DUKA v7.36.39
# Ordem do Senhor (23/12 23:49): reconhecer quando
# sair de casa -> desligar a TV do quarto e o
# monitor do PC. Chegou -> religa o monitor (padrao
# sim, configuravel); TV na chegada NAO liga (ele
# nao pediu). Automacao nasce LIGADA por ordem dele,
# com comando pra desligar. Evento vem do APK por
# GPS (saiu >=250m / chegou <=150m) SEM coordenada:
# so "presenca: saiu de casa"/"presenca: chegou em
# casa". Uma vez por episodio, anti-repique contra
# pulo de GPS, Diario registra, falha confessa —
# TV que nao responde nunca vira "desliguei".
import json
import os
import re
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "automacao_presenca_estado.json"
ANTI_REPIQUE_S = 120

_PADRAO = {
    "ligada": True,
    "chegada_monitor": True,
    "chegada_tv": False,
    "ultimo_estado": "",
    "ultimo_quando": 0,
    "ultimo_id": "",
}


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9: ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(duka|ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|viu)$", "", t)
    return t


def reconhecer(texto):
    """Pedido fechado da automacao ou None. Nao rouba
    'desliga a tv/monitor' nem conversa comum."""
    t = _norm(texto)
    if not t or len(t) > 80:
        return None
    if t in ("presenca: saiu de casa",
             "presenca saiu de casa"):
        return {"tipo": "evento_saiu"}
    if t in ("presenca: chegou em casa",
             "presenca chegou em casa"):
        return {"tipo": "evento_chegou"}
    auto = (r"(?:a )?automacao(?: de)?"
            r"(?: saida| chegada| presenca| casa)?")
    if re.match(r"^(?:desliga|desligar|pausa|pausar) "
                + auto + r"$", t):
        return {"tipo": "automacao_desligar"}
    if re.match(r"^(?:liga|ligar|ativa|ativar|"
                r"religa|religar) " + auto + r"$", t):
        return {"tipo": "automacao_ligar"}
    if re.match(r"^(?:status d[ao] |como esta a |"
                r"automacao (?:de )?(?:saida|chegada|"
                r"presenca) (?:esta )?)"
                + auto.replace("(?:a )?", "")
                + r"(?: esta)?$", t) or t in (
            "automacao de saida",
            "automacao de chegada",
            "automacao de presenca"):
        return {"tipo": "automacao_status"}
    if re.match(r"^chegada (?:liga|acende) (?:o )?"
                r"monitor$", t):
        return {"tipo": "chegada_monitor",
                "valor": True}
    if re.match(r"^chegada nao (?:liga|acende|mexe)"
                r"(?: n[oa])? (?:o )?monitor$", t):
        return {"tipo": "chegada_monitor",
                "valor": False}
    return None


def _caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar(pasta=None):
    estado = dict(_PADRAO)
    try:
        with open(_caminho(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            for chave in _PADRAO:
                if chave in dados:
                    estado[chave] = dados[chave]
    except Exception:
        pass
    return estado


def _salvar(estado, pasta=None):
    try:
        caminho = _caminho(pasta)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        try:
            os.chmod(caminho, 0o600)
        except Exception:
            pass
    except Exception:
        pass


def _diario_real(titulo, detalhe):
    try:
        import modo_vivo as _mv
        motor = (_mv._servico.motor
                 if getattr(_mv, "_servico", None)
                 is not None else _mv.MotorModoVivo())
        motor.registrar(
            "automacao_presenca", titulo,
            motivo="ordem do Senhor: saiu de casa "
                   "desliga TV do quarto e monitor",
            resultado=detalhe, origem="presenca_gps",
            importante=True)
    except Exception:
        pass


def _monitor_real(tipo):
    import monitor_pc
    return monitor_pc.executar({"tipo": tipo})


def _tv_real(acao):
    import casa_ha
    return casa_ha.controlar_tv_ha(acao, alvo="quarto")


def executar(pedido, pasta=None, monitor_fn=None,
             tv_fn=None, diario_fn=None, agora=None,
             evento_id=""):
    """(ok, texto). Acoes injetaveis pra teste; no
    real, monitor via DPMS e TV do quarto pelo HA
    (caminho que ja funciona, efeito conferido)."""
    monitor_fn = monitor_fn or _monitor_real
    tv_fn = tv_fn or _tv_real
    diario_fn = diario_fn or _diario_real
    agora = time.time() if agora is None else agora
    tipo = (pedido or {}).get("tipo")
    estado = carregar(pasta)

    if tipo == "automacao_desligar":
        estado["ligada"] = False
        _salvar(estado, pasta)
        diario_fn("Automação de saída desligada",
                  "ordem do Senhor")
        return True, (
            "Automação de saída desligada, Senhor — "
            "sair de casa não desliga mais a TV do "
            "quarto nem o monitor. Pra voltar: "
            "\"liga a automação de saída\".")
    if tipo == "automacao_ligar":
        estado["ligada"] = True
        _salvar(estado, pasta)
        diario_fn("Automação de saída ligada",
                  "ordem do Senhor")
        return True, (
            "Automação de saída ligada, Senhor — "
            "saiu de casa, desligo a TV do quarto e "
            "o monitor; chegou, religo o monitor.")
    if tipo == "automacao_status":
        return True, (
            "Automação de saída %s, Senhor. Saiu: "
            "desligo TV do quarto + monitor. Chegou: "
            "%s o monitor; a TV não ligo na chegada. "
            "Último episódio: %s."
            % ("LIGADA" if estado["ligada"]
               else "DESLIGADA",
               "religo" if estado["chegada_monitor"]
               else "não mexo n",
               estado["ultimo_estado"] or "nenhum"))
    if tipo == "chegada_monitor":
        estado["chegada_monitor"] = bool(
            pedido.get("valor"))
        _salvar(estado, pasta)
        return True, (
            "Anotado, Senhor: na chegada %s o monitor."
            % ("religo" if estado["chegada_monitor"]
               else "não mexo n"))

    if tipo not in ("evento_saiu", "evento_chegou"):
        return False, "Automação: pedido desconhecido, Senhor."

    novo = "fora" if tipo == "evento_saiu" else "casa"
    if evento_id and evento_id == estado["ultimo_id"]:
        return True, ("Esse episódio já tratei, "
                      "Senhor — não repito.")
    if not estado["ligada"]:
        estado["ultimo_estado"] = novo
        estado["ultimo_quando"] = agora
        estado["ultimo_id"] = evento_id
        _salvar(estado, pasta)
        return True, (
            "Vi que o Senhor %s, mas a automação de "
            "saída tá desligada — não mexi em nada."
            % ("saiu de casa" if novo == "fora"
               else "chegou em casa"))
    if estado["ultimo_estado"] == novo:
        return True, ("Já sabia desse episódio, "
                      "Senhor — uma vez só por saída/"
                      "chegada, não repito.")
    if estado["ultimo_estado"] and \
            agora - float(estado["ultimo_quando"] or 0) \
            < ANTI_REPIQUE_S:
        # GPS pulou casa<->fora em segundos: nao
        # desliga nada no chute, episodio nao consome.
        diario_fn(
            "Automação: pulo de GPS ignorado",
            "%s logo depois de %s; nada desligado"
            % (novo, estado["ultimo_estado"]))
        return False, (
            "O GPS pulou rápido demais, Senhor — "
            "ignorei pra não desligar nada no chute.")

    estado["ultimo_estado"] = novo
    estado["ultimo_quando"] = agora
    estado["ultimo_id"] = evento_id
    _salvar(estado, pasta)

    if novo == "fora":
        ok_mon, texto_mon = monitor_fn(
            "monitor_desligar")
        try:
            ok_tv, texto_tv = tv_fn("desligar")
        except Exception:
            ok_tv, texto_tv = False, (
                "a TV do quarto não respondeu")
        detalhe = "monitor: %s; TV quarto: %s" % (
            "apagado" if ok_mon else "FALHOU",
            "desligada" if ok_tv else "FALHOU")
        diario_fn("Senhor saiu de casa — automação",
                  detalhe)
        if ok_mon and ok_tv:
            return True, (
                "Senhor saiu de casa: monitor apagado "
                "e TV do quarto desligada. Eu e os "
                "olhos seguimos vivos.")
        partes = []
        partes.append(
            "monitor apagado" if ok_mon
            else "monitor NÃO apagou (%s)" % texto_mon)
        partes.append(
            "TV do quarto desligada" if ok_tv
            else "TV do quarto NÃO confirmei "
                 "desligada (%s)" % texto_tv)
        return False, (
            "Senhor saiu de casa, automação rodou: "
            + "; ".join(partes) + ".")

    # chegou: monitor conforme config; TV nunca.
    if not estado["chegada_monitor"]:
        diario_fn("Senhor chegou em casa — automação",
                  "monitor sem mexer (config dele)")
        return True, (
            "Bem-vindo, Senhor. Automação não mexeu "
            "no monitor, como o senhor configurou.")
    ok_mon, texto_mon = monitor_fn("monitor_ligar")
    diario_fn("Senhor chegou em casa — automação",
              "monitor: %s" % ("aceso" if ok_mon
                                else "FALHOU"))
    if ok_mon:
        return True, ("Bem-vindo, Senhor — monitor "
                      "aceso de volta.")
    return False, (
        "Bem-vindo, Senhor, mas o monitor não "
        "acendeu pelo meu comando (%s) — mexe o "
        "mouse que a tela volta." % texto_mon)
