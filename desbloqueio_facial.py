# desbloqueio_facial.py — DUKA v7.36.25
# v7.36.25 (teste dele 01:37 recusou na hora):
# espera leituras por ate 8s em webcam + sala +
# quarto antes de recusar, e diz o que viu em
# cada camera, sem foto guardada. Antes: 1 leitura
# instantanea so da identidade da webcam; sala/
# quarto nunca entravam na facial.
# v7.36.11 REGRA NOVA dele 22/12: 'a facial substitui
# tudo, com facial e senha mais forte que tudo'.
# Facial dele certeza alta substitui senha/frase pra
# desbloquear e autorizar na tela do PC. Freio unico:
# fraco/desconhecido nunca destrava; sem facial, 12
# frases + senha pessoal seguem de reserva.
# Ordem dele 22/12: "ensina ele a desbloquear sem
# senha com a facial tbm". Desenho fechado:
# - camera sala/quarto/webcam, rosto do DONO com
#   certeza ALTA (distancia LBPH bem abaixo do limiar
#   de nome, qualidade boa, luz ok, leitura fresca)
#   destrava o USO INTERNO/cofre na tela do PC sem
#   digitar senha, por 10 min.
# - certeza baixa, desconhecido, escuro, velho ou
#   outra pessoa: NUNCA destrava no chute; senha
#   continua valendo do jeito de sempre.
# - SAIDA de segredo NAO muda: so 12 frases do papel
#   + permissao na tela + senha pessoal. Facial nao
#   substitui a regra final, nunca.
# - nenhuma foto nova guardada aqui; Diario registra
#   o desbloqueio sem imagem e sem valor.
import json
import os
import time

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = "desbloqueio_facial.json"
VALIDADE_S = 600          # 10 min de uso interno
FRESCOR_S = 30            # leitura tem que ser de agora
MARGEM_LBPH = 10.0        # bem abaixo do limiar de nome


def decidir(estado, agora=None):
    """(destrava, motivo). estado = identidade atual
    do rosto.py. Puro/testavel, sem camera aqui."""
    agora = time.time() if agora is None else float(agora)
    if not estado or estado.get("reconhecido") is not True:
        return False, "sem rosto reconhecido agora"
    try:
        import rosto as _r
        dono = _r.NOME_DONO_ROSTO
        nome = str(estado.get("nome") or "")
        if _r._nome_chave(nome) != _r._nome_chave(dono):
            return False, "rosto nao e o do Senhor"
        if estado.get("qualidade_boa") is False:
            return False, "qualidade do rosto fraca"
        quando = float(estado.get("quando") or 0)
        if quando <= 0 or agora - quando > FRESCOR_S:
            return False, "leitura velha"
        conf = estado.get("confianca")
        if conf is None:
            return False, "sem distancia da leitura"
        limiar = _r.limiar_para(
            dono, brilho=estado.get("brilho"))
        if limiar <= 0:
            return False, "escuro demais pra certeza"
        if float(conf) > limiar - MARGEM_LBPH:
            return False, "certeza nao e alta o bastante"
        if _r.nome_barrado(dono, conf, agora=agora,
                           brilho=estado.get("brilho"),
                           qualidade_boa=estado.get(
                               "qualidade_boa")):
            return False, "nome barrado pela guarda"
    except Exception:
        return False, "tropecei conferindo o rosto"
    return True, "rosto do Senhor com certeza alta"


def _estado_de_pessoa(pessoa, agora):
    return {"nome": pessoa.get("nome") or "",
            "reconhecido": bool(
                pessoa.get("reconhecido")
                and pessoa.get("nome")),
            "confianca": pessoa.get("confianca"),
            "brilho": pessoa.get("brilho"),
            "qualidade_boa": pessoa.get(
                "qualidade_boa"),
            "quando": agora}


def _olhar_comodos(pasta, agora, visto):
    """Sala+quarto pela casa. Devolve estado do
    dono se reconhecido; alimenta `visto`."""
    try:
        import cameras_comodos as _cc
        cameras, _erro = _cc.descobrir_cameras(
            pasta=pasta)
    except Exception:
        return None
    for cam in cameras or []:
        comodo = cam.get("comodo")
        if comodo not in ("sala", "quarto") \
                or cam.get("olhos"):
            continue
        rotulo = "camera da %s" % comodo
        try:
            dados, _e = _cc.buscar_snapshot(
                cam["entity_id"], pasta=pasta)
            quadro = _cc.decodificar_jpeg(dados) \
                if dados else None
            if quadro is None:
                visto.setdefault(
                    rotulo, "sem imagem agora")
                continue
            analise = _cc.obter_analisador().analisar(
                comodo, quadro, agora=agora)
        except Exception:
            visto.setdefault(rotulo, "tropecei lendo")
            continue
        pessoas = analise.get("pessoas") or []
        if not pessoas:
            visto[rotulo] = "nenhum rosto"
            continue
        for pessoa in pessoas:
            if pessoa.get("nome"):
                visto[rotulo] = (
                    "reconheci %s" % pessoa["nome"])
                return _estado_de_pessoa(
                    pessoa, agora)
        visto[rotulo] = (
            "rosto sem certeza do nome "
            "(luz/angulo de frente ajuda)")
    return None


def tentar(pasta=None, agora=None, estado=None,
           espera_s=8.0, dormir=None,
           olhar_comodos=None, ler_identidade=None):
    """Tenta destravar pela facial. (ok, texto).
    Espera leituras (webcam + sala + quarto) por
    ate espera_s antes de recusar; diz o que viu.
    So uso interno; saida de segredo intacta."""
    dormir = dormir or time.sleep
    _agora_fixo = agora is not None
    inicio = time.time() if agora is None \
        else float(agora)
    visto = {}
    motivo = "sem rosto reconhecido agora"
    rodadas = max(1, int(espera_s // 2) + 1) \
        if estado is None else 1
    for rodada in range(rodadas):
        agora = (inicio + rodada * 2.0
                 if _agora_fixo else time.time())
        if estado is not None:
            atual = estado
        else:
            atual = None
            try:
                if ler_identidade is not None:
                    atual = ler_identidade(agora)
                else:
                    import rosto as _r
                    atual = _r.obter_identidade_atual(
                        max_idade_s=FRESCOR_S,
                        agora=agora)
            except Exception:
                atual = None
            if atual:
                visto["webcam do quarto"] = (
                    "reconheci %s"
                    % (atual.get("nome") or "?"))
            else:
                visto.setdefault(
                    "webcam do quarto",
                    "sem rosto reconhecido")
                olhar = olhar_comodos or (
                    lambda ag, vi: _olhar_comodos(
                        pasta, ag, vi))
                try:
                    atual = olhar(agora, visto)
                except Exception:
                    atual = None
        ok, motivo = decidir(atual, agora=agora)
        if ok:
            break
        if rodada + 1 < rodadas:
            dormir(2.0)
    else:
        ok = False
    if not ok:
        detalhe = "; ".join(
            "%s: %s" % (k, v)
            for k, v in visto.items())
        return False, (
            "Facial nao destravou, Senhor (%s). "
            "Olhei por %ds — %s. Senha continua "
            "valendo — nao destravo no chute. "
            "Olha de frente pra camera com luz "
            "no rosto e tenta de novo."
            % (motivo, int(espera_s), detalhe
               or "nenhuma camera leu"))
    registro = {"quando": agora,
                "ate": agora + VALIDADE_S,
                "metodo": "facial_certeza_alta"}
    caminho = os.path.join(pasta or PASTA, ARQUIVO)
    try:
        fd = os.open(caminho, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        try:
            os.fchmod(fd, 0o600)
            os.write(fd, json.dumps(registro).encode())
        finally:
            os.close(fd)
    except Exception:
        pass
    try:
        import diario_compartilhado as _dc
        _dc.registrar(
            "Desbloqueio facial",
            "Destravei o uso interno pela facial "
            "com certeza alta, Senhor — sem foto "
            "guardada, sem valor. Saida de segredo "
            "substitui senha/frase (regra dele); "
            "reserva 12 frases + senha pessoal.",
            fonte="duka", pasta=pasta)
    except Exception:
        pass
    return True, (
        "Destravado pela facial, Senhor — tua "
        "facial e a senha mais forte: substitui "
        "senha e frase aqui na tela do PC por "
        "10 minutos. Sem facial, reserva e as "
        "12 frases + senha pessoal.")


def destravado(pasta=None, agora=None):
    agora = time.time() if agora is None else float(agora)
    try:
        with open(os.path.join(pasta or PASTA, ARQUIVO),
                  encoding="utf-8") as f:
            reg = json.load(f)
        return agora <= float(reg.get("ate") or 0)
    except Exception:
        return False
