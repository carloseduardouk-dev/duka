# boot_resposta_direta_7246.py — DUKA v7.24.6
# Ordem do Senhor 20/12 17:10: pedido direto merece
# resposta direta PRIMEIRO. No boot, antes de outro
# assunto: responde pedido de foto que ficou pendente
# (reinicio no meio) e, uma vez so, publica resumo
# assinado DUKA na sala dizendo a regra aprendida.
import json
import os

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_resposta_7246_estado.json"
RESUMO = (
    "Aprendi, Senhor (v7.24.6): pergunta ou pedido "
    "direto seu merece resposta direta primeiro — "
    "feito, ou bloqueio confessado com o porquê e "
    "quando resolve — antes de qualquer outro "
    "assunto, chave ou aviso. Hoje o Senhor pediu a "
    "sala e eu pulei pra chave do Groq; não repete. "
    "A sala segue sem imagem até o desbloqueio único "
    "na tela do PC dia 22.")


def executar_uma_vez(pasta_dados=None):
    pasta = pasta_dados or PASTA_ULTRON
    # Pendente responde em TODO boot (limpa ao
    # responder, sem spam), antes do resumo.
    respondidos = 0
    try:
        import sala_app as _sala
        respondidos = _sala.responder_pendentes(
            pasta_dados=pasta)
    except Exception:
        pass
    caminho = os.path.join(pasta, ESTADO)
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        estado = {}
    if estado.get("resumo_publicado"):
        return {"respondidos": respondidos,
                "resumo": False}
    publicado = False
    try:
        import sala_app as _sala
        msg = _sala.acrescentar_resposta(
            RESUMO, pasta_dados=pasta,
            id_msg="duka-boot-resposta-direta-7246")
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
    return {"respondidos": respondidos,
            "resumo": publicado}
