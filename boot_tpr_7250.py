# boot_tpr_7250.py — DUKA v7.25.0
# Print do Senhor 20/12 17:43: app sem NENHUMA
# camera no tablet — a porta so autorizava o
# primeiro aparelho movel por nome. Agora celular
# E tablet dele entram; resumo uma vez na sala.
import json
import os

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_tpr_7250_estado.json"
RESUMO = (
    "TPR feito, Senhor (v7.25.0): testei tudo, "
    "errei em nome antigo, casa/TVs e memória do "
    "pedido anterior, me corrigi com a Muse e "
    "passei na reaplicação. Sala e chave do Groq "
    "seguem bloqueios honestos: dia 22 e sua "
    "decisão, sem fingir.")


def executar_uma_vez(pasta_dados=None):
    pasta = pasta_dados or PASTA_ULTRON
    caminho = os.path.join(pasta, ESTADO)
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        estado = {}
    if estado.get("resumo_publicado"):
        return {"resumo": False}
    publicado = False
    try:
        import sala_app as _sala
        msg = _sala.acrescentar_resposta(
            RESUMO, pasta_dados=pasta,
            id_msg="duka-boot-tpr-7250")
        if msg:
            _sala._subir_em_thread(pasta, None)
            publicado = True
    except Exception:
        pass
    if publicado:
        try:
            tmp = caminho + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump({"resumo_publicado": True}, f)
            os.replace(tmp, caminho)
        except Exception:
            pass
    return {"resumo": publicado}
