# boot_tpr_7252.py — DUKA v7.25.2
# Print do Senhor 20/12 17:43: app sem NENHUMA
# camera no tablet — a porta so autorizava o
# primeiro aparelho movel por nome. Agora celular
# E tablet dele entram; resumo uma vez na sala.
import json
import os

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_tpr_7252_estado.json"
RESUMO = (
    "Recuperação do TPR, Senhor (v7.25.2): o "
    "botão Reiniciar o DUKA do PC caía no assunto "
    "da chave em vez de me reiniciar. Corrigido "
    "— reinicio eu, nunca o computador.")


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
            id_msg="duka-boot-tpr-7252")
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
