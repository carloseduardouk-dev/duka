# estado_reinicio.py — Ultron v7.4.6 (base v6.7.8)
# v7.4.6 (pedido do Senhor): a PREVIA da camera
# religa junto com os olhos ao reiniciar/
# atualizar, sem ele pedir — preferencia da
# previa persiste (ligou na mao = volta; desligou
# na mao = nao volta). So "dorme" mantem tudo
# fechado: retrato dormindo nao restaura previa
# nem olhos.
# O que estava ligado antes de reiniciar volta ligado depois
# (pedido do Carlos), e o Ultron percebe o padrao se ele tiver
# que religar a mesma coisa na mao logo depois de reiniciar.
#
# Regra expressa do Carlos: o MODO VIGIA fica manual. Ele nao
# restaura sozinho, nao entra no aprendizado e, se estava
# ligado antes do reinicio, volta desligado (no maximo com
# aviso na Conversa esperando o comando dele). O agendamento
# em modo vigia tambem nao e religado por este modulo: quem
# manda no vigia e o Carlos, na mao ou pelo agendamento que
# ele mesmo criou — nunca a restauracao de estado.
#
# Arquivo local estado_reinicio.json, ao lado dos .py:
#   pendente: retrato do que estava ligado, esperando a proxima
#             abertura confirmar o reinicio (se o reinicio
#             falhar, o retrato continua valendo pra abertura
#             manual seguinte).
#   ultimo_reinicio_em / restaurados: pra saber, nos minutos
#             seguintes, o que NAO voltou sozinho.
#   religamentos: contagem de religadas manuais pos-reinicio.
#   aprendidos: estados que ele religou na mao mais de uma vez
#               e que passam a restaurar sozinhos.
# Sem Qt, testavel sozinho. Nenhum dado sai do PC.
import json
import os
import time
from datetime import datetime

ARQUIVO_ESTADO = "estado_reinicio.json"
JANELA_RELIGAMENTO_S = 15 * 60
RELIGAMENTOS_PRA_APRENDER = 2

# Estados que podem restaurar/aprender. Vigia NAO esta aqui de
# proposito (manual, ordem do Carlos) — qualquer tentativa de
# registrar "vigia"/"modo_vigia" e ignorada.
ESTADOS = ("preview", "gravacao_manual", "modo_vivo",
           "olhos")
ROTULOS = {
    "preview": "a webcam (pré-visualização da Proteção)",
    "gravacao_manual": "a gravação da webcam",
    "modo_vivo": "o Modo Vivo",
    "olhos": "os olhos (percepção da webcam)",
}
_ALIASES = {
    "camera": "preview", "webcam": "preview",
    "pre_visualizacao": "preview", "protecao": "preview",
    "gravacao": "gravacao_manual", "gravar": "gravacao_manual",
    "vivo": "modo_vivo", "autonomia": "modo_vivo",
    "percepcao": "olhos",
}
_EXCLUIDOS = {"vigia", "modo_vigia", "modo-vigia"}


def _pasta(pasta=None):
    return pasta or os.path.dirname(os.path.abspath(__file__))


def caminho_estado(pasta=None):
    return os.path.join(_pasta(pasta), ARQUIVO_ESTADO)


def _normalizar_estado(estado):
    chave = str(estado or "").strip().lower().replace(" ", "_")
    if chave in _EXCLUIDOS:
        return None
    chave = _ALIASES.get(chave, chave)
    return chave if chave in ESTADOS else None


def carregar(pasta=None):
    try:
        with open(caminho_estado(pasta), encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def salvar(dados, pasta=None):
    try:
        caminho = caminho_estado(pasta)
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def salvar_retrato(retrato, pasta=None, agora=None):
    """Grava o retrato pre-reinicio (pendente de restauracao).

    retrato: dict com preview/gravacao_manual/modo_vivo (bool),
    modo_vivo_pausado, modo_vivo_intensidade, tela, subaba e
    vigia_estava_ligado (so pra avisar; nunca restaura).
    """
    agora = float(agora if agora is not None else time.time())
    dados = carregar(pasta)
    limpo = {}
    for estado in ESTADOS:
        limpo[estado] = bool((retrato or {}).get(estado))
    limpo["modo_vivo_pausado"] = bool(
        (retrato or {}).get("modo_vivo_pausado"))
    limpo["modo_vivo_intensidade"] = str(
        (retrato or {}).get("modo_vivo_intensidade") or "")
    limpo["tela"] = (retrato or {}).get("tela")
    limpo["subaba"] = (retrato or {}).get("subaba")
    limpo["vigia_estava_ligado"] = bool(
        (retrato or {}).get("vigia_estava_ligado"))
    limpo["dormindo"] = bool(
        (retrato or {}).get("dormindo"))
    limpo["quando"] = agora
    limpo["quando_texto"] = datetime.fromtimestamp(
        agora).isoformat(timespec="seconds")
    dados["pendente"] = limpo
    salvar(dados, pasta)
    return limpo


def retrato_pendente(pasta=None):
    pendente = carregar(pasta).get("pendente")
    return pendente if isinstance(pendente, dict) else None


def atualizar_pendente(campo, valor, pasta=None):
    """O reinicio falhou e o pai seguiu aberto: se o Carlos
    mudar o estado na mao, o retrato pendente acompanha (nao
    restaura depois algo que ele ja desligou)."""
    estado = _normalizar_estado(campo)
    if estado is None and campo != "vigia_estava_ligado":
        return False
    dados = carregar(pasta)
    pendente = dados.get("pendente")
    if not isinstance(pendente, dict):
        return False
    pendente[estado or campo] = bool(valor)
    dados["pendente"] = pendente
    return salvar(dados, pasta)


def aprendidos(pasta=None):
    bruto = carregar(pasta).get("aprendidos") or []
    return [e for e in bruto if _normalizar_estado(e) == e]


def definir_previa_preferencia(ligada, pasta=None):
    """Ele ligou/desligou a previa na mao: a escolha
    persiste e manda no proximo reinicio (v7.4.6)."""
    dados = carregar(pasta)
    dados["previa_preferencia"] = bool(ligada)
    return salvar(dados, pasta)


def previa_preferencia(pasta=None):
    """True/False se ele ja escolheu; None se nunca."""
    valor = carregar(pasta).get("previa_preferencia")
    return None if valor is None else bool(valor)


def previa_deve_ligar(pasta=None):
    """Previa ao vivo LIGADA por padrao (v7.22.6,
    notebook 18/12 09:50: instalacao nova abriu a
    Protecao com a previa desligada e ele teve que
    tocar em "Ligar previa ao vivo"). So nao liga se
    ele desligou na mao um dia (preferencia False);
    nunca escolheu (None) = liga. "Dorme" continua
    mandando por cima, conferido por quem chama."""
    return previa_preferencia(pasta) is not False


def deve_restaurar(estado, retrato, pasta=None):
    """True se o estado volta sozinho nesta abertura.

    Volta se estava ligado no retrato OU se foi aprendido
    (religado na mao pos-reinicio mais de uma vez). Vigia:
    nunca.
    """
    chave = _normalizar_estado(estado)
    if chave is None:
        return False
    # "Dorme" manda: previa/olhos nao religam sozinhos
    # ate ele acordar (v7.4.6).
    if retrato and retrato.get("dormindo") and chave in (
            "preview", "olhos"):
        return False
    if retrato and retrato.get(chave):
        return True
    # Previa: preferencia dele (ligou na mao um dia e
    # nao desligou) religa no reinicio mesmo se ele
    # tinha saido da tela da Protecao antes (v7.4.6).
    if chave == "preview" and retrato is not None \
            and previa_preferencia(pasta) is True:
        return True
    return chave in aprendidos(pasta)


def confirmar_abertura(restaurados, pasta=None, agora=None):
    """A nova instancia subiu: consome o retrato pendente e
    marca o instante do reinicio pra janela de aprendizado.
    Devolve o retrato consumido (ou None)."""
    agora = float(agora if agora is not None else time.time())
    dados = carregar(pasta)
    pendente = dados.pop("pendente", None)
    if not isinstance(pendente, dict):
        pendente = None
    if pendente is not None:
        dados["ultimo_reinicio_em"] = agora
        dados["restaurados"] = [
            e for e in (restaurados or [])
            if _normalizar_estado(e) == e]
        dados["ultimo_retrato"] = pendente
        salvar(dados, pasta)
    return pendente


def registrar_religamento_manual(estado, pasta=None, agora=None):
    """Carlos religou algo na mao. Se foi logo depois de um
    reinicio e aquilo nao tinha voltado sozinho, conta. Na
    segunda vez, aprende: passa a restaurar sozinho e devolve
    a frase pra contar na Conversa. Senao devolve "".

    Modo Vigia nunca entra (manual, ordem do Carlos).
    """
    chave = _normalizar_estado(estado)
    if chave is None:
        return ""
    agora = float(agora if agora is not None else time.time())
    dados = carregar(pasta)
    # Ainda ha retrato pendente = o reinicio falhou e o pai
    # continua aberto; religar agora so atualiza o retrato.
    if isinstance(dados.get("pendente"), dict):
        atualizar_pendente(chave, True, pasta)
        return ""
    ultimo = dados.get("ultimo_reinicio_em")
    if not ultimo or agora - float(ultimo) > JANELA_RELIGAMENTO_S:
        return ""
    if chave in (dados.get("restaurados") or []):
        return ""          # voltou sozinho; nao foi religada
    if chave in aprendidos(pasta):
        return ""          # ja aprendeu
    # Uma contagem por reinicio: religar duas vezes na mesma
    # janela nao finge padrao.
    contados = dados.setdefault("contados_neste_reinicio", {})
    if contados.get(chave) == ultimo:
        return ""
    contados[chave] = ultimo
    religamentos = dados.setdefault("religamentos", {})
    religamentos[chave] = int(religamentos.get(chave) or 0) + 1
    frase = ""
    if religamentos[chave] >= RELIGAMENTOS_PRA_APRENDER:
        lista = dados.setdefault("aprendidos", [])
        if chave not in lista:
            lista.append(chave)
        frase = (
            "Percebi um padrão, Senhor: você religou %s na mão "
            "logo depois de reiniciar mais de uma vez. Aprendi "
            "— da próxima vez eu religo sozinho, sem você "
            "precisar mandar." % ROTULOS[chave])
    salvar(dados, pasta)
    return frase


def registrar_desligamento_manual(estado, pasta=None, agora=None):
    """Desligar na mao logo apos reiniciar desfaz o aprendizado
    daquele estado (ele manda) e atualiza retrato pendente."""
    chave = _normalizar_estado(estado)
    if chave is None:
        return ""
    agora = float(agora if agora is not None else time.time())
    dados = carregar(pasta)
    if isinstance(dados.get("pendente"), dict):
        atualizar_pendente(chave, False, pasta)
        return ""
    ultimo = dados.get("ultimo_reinicio_em")
    if not ultimo or agora - float(ultimo) > JANELA_RELIGAMENTO_S:
        return ""
    lista = dados.get("aprendidos") or []
    if chave in lista:
        lista.remove(chave)
        dados["aprendidos"] = lista
        religamentos = dados.setdefault("religamentos", {})
        religamentos[chave] = 0
        salvar(dados, pasta)
        return ("Beleza, Senhor: você desligou %s depois de "
                "reiniciar, então desaprendi de religar sozinho."
                % ROTULOS[chave])
    return ""
