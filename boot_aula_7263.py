# boot_aula_7263.py — DUKA v7.26.3
# Aula 20/12 21:00 + TPR/estresse: resumo uma vez
# na sala, id fixo (reinicio nao duplica).
import json
import os

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_aula_7263_estado.json"
RESUMO = (
    "Aula feita, Senhor (v7.26.3): português "
    "curto sem repetir e Senhor sempre; voz só "
    "quando importa — backup e fila não anunciam "
    "mais por foto; foto com recado eu respondo "
    "o recado ou confesso que não vejo e chamo a "
    "Muse, sem pular pra chave. Comando que não "
    "conheço, confesso curto. Sala dia 22 e Groq "
    "seguem bloqueios honestos, sem fingir.")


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
            id_msg="duka-boot-aula-7263")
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
