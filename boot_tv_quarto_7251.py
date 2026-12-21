# boot_tv_quarto_7251.py — DUKA v7.25.1
# Pedido do Senhor 20/12 17:51 "liga a tv do
# quarto": sem token eu recusei sem tentar a
# reserva ADB pareada da Philips. Agora ligar/
# abrir app no quarto sem token tenta a reserva
# (redescobre porta, WAKEUP/power, confere) e
# confessa; sem rede na TV, confessa onde travou
# e o cartao TV Quarto do painel Casa do Duda.
# Resumo uma vez na sala, sem pedir token novo.
import json
import os

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_tv_quarto_7251_estado.json"
RESUMO = (
    "Senhor, corrigi a rota da TV do quarto "
    "(v7.25.1): sem o token da casa eu não recuso "
    "mais direto — tento a reserva ADB pareada da "
    "Philips (redescubro a porta, acordo com "
    "WAKEUP/power e confiro), confessando que foi "
    "reserva e não o assistente da casa. Se a TV "
    "tiver em standby profundo sem rede e eu não "
    "alcançar, confesso onde travou e o caminho é "
    "tocar no cartão TV Quarto no painel Casa do "
    "Duda até o desbloqueio dia 22. Sem colar "
    "token novo. Pode pedir 'liga a tv do quarto'.")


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
            id_msg="duka-boot-tv-quarto-7251")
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
