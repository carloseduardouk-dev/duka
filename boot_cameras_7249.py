# boot_cameras_7249.py — DUKA v7.24.9
# Print do Senhor 20/12 17:43: app sem NENHUMA
# camera no tablet — a porta so autorizava o
# primeiro aparelho movel por nome. Agora celular
# E tablet dele entram; resumo uma vez na sala.
import json
import os

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_cameras_7249_estado.json"
RESUMO = (
    "Câmeras do app restauradas, Senhor (v7.24.9): "
    "a porta só reconhecia um aparelho seu e o "
    "tablet tomava recusa nas duas câmeras. Agora "
    "celular e tablet seus na rede privada entram "
    "— quarto ao vivo de volta nos dois. A sala "
    "segue sem imagem até o desbloqueio único na "
    "tela do PC dia 22, sem fingir foto velha.")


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
            id_msg="duka-boot-cameras-7249")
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
