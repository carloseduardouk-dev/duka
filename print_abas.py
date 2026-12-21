# print_abas.py — Ultron v7.11.9 (base v7.11.8)
# v7.11.6: Senhor prefere no Telegram (facilita,
# Muse ja conversa la, bug resolve rapido):
# albuns ordenados + indice curto; correio so
# indice/resumo, pacote so reserva se falhar.
# Pedido do Senhor (16/12 11:13): "manda print de
# todas as abas" / "print de tudo" / "mostra como
# você está" — ele saiu de casa, esqueceu de tirar
# print de como o Ultron está ficando, e a Muse
# precisa ver tudo pra corrigir bugs. Comando
# LOCAL do dono (Telegram/local), sem cérebro:
# abre o painel, percorre cada aba/tela real uma
# a uma tirando print da janela, fecha pra pílula
# e tira print dela, volta ao estado anterior e
# posta o pacote no correio com índice (data,
# versão, aba). Segredo mascarado antes de cada
# print (entalho); cofre nunca aberto/revelado.
# Sem Qt aqui: reconhecedor + índice testáveis.
import re
import unicodedata


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi |ola )?((duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|ai|viu)$",
               "", t)
    return t.strip()


_VERBO = (r"(?:manda|mandar|tira|tirar|faz|fazer|"
          r"envia|enviar|bate|bater|captura|capturar|"
          r"mostra|mostrar|quero|queria)")
_PRINT = r"(?:prints?|printe|prnt|screenshots?|fotos?)"


def reconhecer(texto):
    """{'tipo': 'print_abas'} ou None. Ancorado:
    conversa comum ('mostra como você está de
    saúde') não dispara; negação respeitada."""
    t = _norm(texto)
    if not t or len(t.split()) > 12:
        return None
    if re.search(r"\b(nao|nunca|nem)\b", t):
        return None
    padroes = (
        # manda/tira print de todas as abas/telas
        r"^(?:me )?" + _VERBO + r" (?:um |uma |o |a |os |as )?"
        + _PRINT + r" de tod[ao]s (?:as |os )?"
        r"(?:abas|telas|paginas)(?: suas| do ultron)?$",
        r"^(?:me )?" + _PRINT
        + r" de tod[ao]s (?:as |os )?"
        r"(?:abas|telas|paginas)$",
        # print de tudo / print geral / print completo
        r"^(?:me )?" + _VERBO + r" (?:um |uma |o |a |os |as )?"
        + _PRINT + r" (?:de tudo|geral|completo|"
        r"de todas)$",
        r"^(?:me )?" + _PRINT
        + r" (?:de tudo|geral|completo)$",
        # mostra como você está / está ficando
        r"^(?:me )?mostra como voce (?:esta|ta)"
        r"(?: ficando)?$",
        r"^(?:me )?mostra como (?:voce|vc) esta "
        r"ficando$",
        r"^como voce esta ficando$",
        # manda print de você / de como você está
        r"^(?:me )?" + _VERBO + r" (?:um |uma |o |a |os |as )?"
        + _PRINT + r" de (?:voce|vc|como voce esta"
        r"(?: ficando)?)$",
        # percorre as abas tirando print
        r"^(?:me )?(?:percorre|passa) (?:por )?"
        r"tod[ao]s (?:as |os )?(?:abas|telas|paginas)"
        r"(?: e)?(?: tira| tirando| manda| mandando)?"
        r"(?: " + _PRINT + r")?$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "print_abas"}
    return None


def slug(rotulo):
    t = _norm(rotulo)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") \
        or "aba"


def texto_indice(versao, agora, itens, falhas):
    """Índice .md do pacote: data, versão e cada
    aba com o nome do arquivo; falha confessada
    pelo nome. Sem segredo (só rótulos/arquivos)."""
    linhas = [
        "# Print de todas as abas — %s"
        % agora.strftime("%d/%m/%Y %H:%M"),
        "",
        "Versão: %s" % (versao or "desconhecida"),
        "Pedido do Senhor: ver como o Ultron está "
        "ficando; Muse olha tudo e corrige bugs.",
        "Segredos mascarados antes de cada print; "
        "cofre não foi aberto.",
        "",
        "## Abas (%d prints)" % len(itens),
        "",
    ]
    for numero, rotulo, nome in itens:
        linhas.append("%02d. %s — `%s`"
                      % (numero, rotulo, nome))
    if falhas:
        linhas += ["", "## Não consegui", ""]
        for rotulo, motivo in falhas:
            linhas.append("- %s: %s"
                          % (rotulo, motivo))
    linhas.append("")
    return "\n".join(linhas)


TAMANHO_LOTE_TELEGRAM = 10


def lotes(itens, tamanho=TAMANHO_LOTE_TELEGRAM):
    """Lotes ordenados pro album do Telegram
    (Bot API: 2-10 por sendMediaGroup). A ordem
    de entrada e a ordem de envio — a pilula ja
    vem por ultimo nos passos e continua assim."""
    itens = list(itens or [])
    tamanho = max(2, min(10, int(tamanho or 10)))
    return [itens[i:i + tamanho]
            for i in range(0, len(itens), tamanho)]


def legenda_item(numero, total, rotulo, versao):
    """Legenda de cada print no Telegram: numero,
    aba e versao, pra Muse saber o que esta
    vendo sem abrir o correio."""
    return "%02d/%02d — %s (%s)" % (
        int(numero), int(total), rotulo,
        versao or "versao desconhecida")


def texto_indice_curto(versao, agora, itens, falhas,
                       destino="Telegram"):
    """Indice curto que abre/fecha o envio no
    Telegram e vai leve pro correio. itens =
    [(numero, rotulo, nome_ou_caminho)]."""
    linhas = [
        "Print de todas as abas, Senhor — %s, %s."
        % (versao or "versao desconhecida",
           agora.strftime("%d/%m/%Y %H:%M")),
        "%d prints em ordem no %s, pilula por "
        "ultimo. Segredos mascarados; cofre nao "
        "foi aberto." % (len(itens), destino),
        "",
    ]
    for numero, rotulo, _nome in itens:
        linhas.append("%02d. %s" % (numero, rotulo))
    if falhas:
        linhas += ["", "Nao consegui:"]
        for rotulo, motivo in falhas:
            linhas.append("- %s: %s" % (rotulo, motivo))
    return "\n".join(linhas)


# v7.11.9: foto real veio recorte gigante borrado
# nas abas depois da Inicio. Conferir dimensao e
# proporcao contra a janela esperada (x DPR) antes
# de enviar; fora disso nao envia, tenta de novo.
def validar_dimensoes(largura, altura,
                      esperado_largura,
                      esperado_altura, dpr=1.0):
    try:
        largura, altura = int(largura), int(altura)
        el = float(esperado_largura) * float(dpr or 1)
        ea = float(esperado_altura) * float(dpr or 1)
    except Exception:
        return False, "dimensão ilegível"
    if largura < 200 or altura < 30:
        return False, "print pequeno demais"
    if el <= 0 or ea <= 0:
        return False, "janela esperada ilegível"
    if abs(largura - el) > max(8, el * 0.04) or \
            abs(altura - ea) > max(8, ea * 0.04):
        return False, (
            "print %dx%d fora da janela %dx%d"
            % (largura, altura, el, ea))
    prop = largura / float(altura)
    prop_esperada = el / ea
    if abs(prop - prop_esperada) > \
            prop_esperada * 0.05:
        return False, "proporção do print errada"
    return True, ""


def tamanho_envio(largura, altura, pilula=False):
    """Tamanho legivel no Telegram: painel ate
    1600 de largura (sem ampliar borrado); pilula
    pequena amplia 3x com fundo, pra ler."""
    largura, altura = int(largura), int(altura)
    if pilula:
        escala = max(1, min(4, 1080 // max(1, largura)))
        return largura * escala, altura * escala
    if largura > 1600:
        escala = 1600.0 / largura
        return 1600, max(1, int(altura * escala))
    return largura, altura
