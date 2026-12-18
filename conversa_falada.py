# conversa_falada.py — Ultron v7.18.0
# Voz PT conversando (ordem do Senhor, reel Alexa
# caseira @mateusmiranda.ia ep.1): resposta de
# conversa nao e so a 1a frase falada nem paragrafo
# lido inteiro — sao ate 3 frases curtas em fila,
# uma voz so, avatar reagindo (personalidade_viva).
# Arquitetura surrupiada com credito do reel:
# ouvir -> cerebro -> falar frase a frase com cara
# animada. Codigo oficial no GitHub do autor nao
# foi encontrado (busca 18/12/2026 vazia); nada
# instalado por cima, so a ideia leve na casa que
# ja existe (Piper/Edge/Kokoro + fila_voz unica).
# Modulo puro: prepara as falas, nao sintetiza.
import re

MAX_FRASES = 3
MAX_CARACTERES = 340
FRASE_RESTO = "O resto tá na tela, Senhor."

_SELO_RE = re.compile(
    r"(resolvi aqui|pensei com|usei (o|a|cérebro|"
    r"cerebro)|paralelo:)", re.I)
_PREFIXO_RE = re.compile(
    r"^\s*(ULTRON|MUSE)\s*:\s*", re.I)


def preparar_falas(texto, aviso=False):
    """Lista de frases PT prontas pra fila de voz.

    Conversa: ate 3 frases / 340 caracteres; passou,
    fecha com 'o resto ta na tela' (nunca le codigo,
    URL, caminho, selo tecnico nem segredo — filtro
    do voz_piper). Aviso espontaneo: 1 frase curta,
    como sempre. Vazio = nao fala nada.
    """
    bruto = str(texto or "").strip()
    if not bruto:
        return []
    bruto = _PREFIXO_RE.sub("", bruto)
    linhas = [l for l in bruto.splitlines()
              if not _SELO_RE.search(l)]
    bruto = "\n".join(linhas).strip()
    if not bruto:
        return []
    if "```" in bruto or re.search(
            r"(^|\s)(/home/|~/|[A-Za-z]:\\)", bruto):
        return ["Te respondi na tela, Senhor."]
    import voz_piper as _voz
    if aviso:
        curta = _voz.frase_curta_para_falar(bruto)
        return [curta] if curta else []
    frases = _voz.frases_para_falar(
        bruto, limite=2000)
    frases = [f for f in frases
              if f != _voz.FRASE_FINAL_TRUNCADO]
    if not frases:
        return ["Te respondi na tela, Senhor."]
    falas = []
    total = 0
    for frase in frases:
        if len(falas) >= MAX_FRASES:
            break
        if total + len(frase) > MAX_CARACTERES \
                and falas:
            break
        falas.append(frase)
        total += len(frase) + 1
    if len(falas) < len(frases):
        falas.append(FRASE_RESTO)
    return falas
