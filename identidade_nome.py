# identidade_nome.py — DUKA v7.23.2
# Ordem do Senhor (19/12/2026): "A pasta jarvis mude
# para DUKA". O assistente da casa volta a se chamar
# DUKA (antes Ultron, pasta jarvis). Nome de 4 letras,
# igual MUSE/KARA; o robozinho verde holograma e o DUKA.
# "Ultron"/"Jarvis" seguem aceitos como chamada legada
# silenciosa (nao quebra habito nem historico), mas ele
# se apresenta e assina como DUKA. So biblioteca padrao.
import re
import unicodedata

NOME = "DUKA"
NOME_ANTIGO = "Ultron"
ASSINATURA = "DUKA:"
CHAMADAS = ("duka", "ultron", "jarvis")
MARCA_MIGRACAO_NOME = "nome_duka_v7232"

_RE_ASSINATURA = re.compile(r"(?i)^(DUKA|ULTRON)\s*:\s*")
_RE_CHAMADA = re.compile(
    r"^(?:ei |oi |ola |opa )?"
    r"(?:duka|ultron|jarvis)(?:\s+(?:duka|ultron|jarvis))*"
    r"[\s,!:.-]*")


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    return "".join(
        c for c in bruto
        if not unicodedata.combining(c))


def assinar(texto):
    """Assinatura atual DUKA:, sem duplicar. Aceita e
    converte a assinatura antiga ULTRON: (historico e
    filas velhas nao quebram)."""
    resto = _RE_ASSINATURA.sub(
        "", str(texto or "").strip(), count=1)
    if not resto:
        return ASSINATURA
    return ASSINATURA + " " + resto


def tirar_chamada(texto):
    """Tira a chamada pelo nome do comeco da frase ja
    normalizada (minuscula/sem acento): 'ei DUKA, liga
    a luz' e o legado 'ultron liga a luz' viram so o
    pedido. Sem chamada, devolve como veio."""
    return _RE_CHAMADA.sub("", str(texto or ""), count=1)


def eh_chamada(texto):
    """True se a frase comeca chamando ele (DUKA ou
    legado Ultron/Jarvis)."""
    return bool(_RE_CHAMADA.match(
        _sem_acento(texto).strip(" .!?")))


def apresentacao():
    return ("Sou o DUKA, assistente local da casa do "
            "Senhor — antes Ultron, agora DUKA. "
            "Cérebro trocável, memória local.")


def nome_efetivo(dados):
    """Nome salvo na memoria -> (nome, mudou).

    Migracao unica v7.23.2: sem a marca, nome vazio ou
    'Ultron' vira DUKA e marca. Nome escolhido pelo
    Senhor depois (marca presente) e respeitado, mesmo
    se ele um dia voltar pra outro nome na mao."""
    dados = dados if isinstance(dados, dict) else {}
    salvo = str(dados.get("nome_assistente") or "").strip()
    if dados.get(MARCA_MIGRACAO_NOME):
        return (salvo or NOME), False
    if not salvo or _sem_acento(salvo) in (
            "ultron", "jarvis"):
        return NOME, True
    return salvo, True
