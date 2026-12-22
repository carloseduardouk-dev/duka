# resolver_comando.py — DUKA v7.29.3
# Ordem do Senhor 21/12 14:27: "Mesmo lento
# quero algo que resolva quando der comandos".
# Comando conhecido continua deterministico no
# roteador, sem esperar cerebro. Comando ambiguo/
# desconhecido com cara de comando vai pro cerebro
# LOCAL (o 1.5b quando ele for o escolhido) com
# catalogo FECHADO das acoes que ele ja sabe
# executar: o modelo so escolhe um id do catalogo
# ou NENHUM — nunca inventa acao, nunca manda na
# nuvem. Executou pela frase canonica do proprio
# roteador, confere o efeito (atendido + resposta
# pronta de tipo aceito) e responde curto o que
# fez. Nao entendeu, fora do catalogo ou efeito
# nao provado: confessa e pergunta, sem fingir.
# Lento ok (limite generoso), travado nao: aviso
# "pensando, Senhor" se demorar, quando houver
# canal de aviso. Freio sistema+segredos intacto:
# catalogo so tem leitura/status com prova; nada
# de apagar, gastar, enviar, segredo ou sistema.
# Negacao nao executa.
import re
import threading
import time
import unicodedata

# id -> (descricao pro modelo, frase canonica que
# o roteador ja atende, tipos de acao aceitos como
# efeito provado; None = resposta pronta sem acao)
CATALOGO = {
    "hora": ("dizer que horas sao",
             "que horas são", (None,)),
    "dia": ("dizer que dia e hoje",
            "que dia é hoje", (None,)),
    "versao": ("dizer a versao dele que ta rodando",
               "qual versão tu tá rodando", (None,)),
    "heartbeat": ("mostrar o heartbeat/checklist "
                  "que ele confere sozinho",
                  "como tá teu heartbeat",
                  ("dream_team",)),
    "responsabilidades": ("listar tarefas "
                          "pendentes, "
                          "responsabilidades e "
                          "compromissos continuos "
                          "dele",
                          "quais tuas "
                          "responsabilidades",
                          ("dream_team",)),
    "skills": ("listar as skills que ele aprendeu",
               "quais skills tu aprendeu",
               ("dream_team",)),
    "cerebro_local": ("status do cerebro local/"
                      "modo offline e medicao",
                      "como tá teu cérebro local",
                      ("local_first",)),
    "sabe_fazer": ("listar o que ele sabe fazer",
                   "o que tu sabe fazer", (None,)),
    "papeis": ("mostrar os papeis da equipe dele",
               "quais são teus papéis",
               ("equipe_papeis",)),
    "relatorio_tempo": ("relatorio de onde ele "
                        "demorou nos pedidos",
                        "onde tu demorou",
                        ("relatorio_tempo",)),
}

TIMEOUT_CEREBRO_S = 90
AVISO_PENSANDO_S = 8

_VERBOS = (
    r"(confere|conferir|verifica|verificar|checa|"
    r"checar|resolve|resolver|mostra|mostrar|"
    r"me mostra|me diz|me fala|da uma olhada|"
    r"olha ai|ve ai|vê aí)")
_RE_COMANDO = re.compile(
    r"^(por favor )?" + _VERBOS + r"\b|"
    r"^(quero|preciso) que (tu|voce) "
    r"(confira|verifique|cheque|resolva|mostre|"
    r"olhe)\b")
_RE_NEGACAO = re.compile(
    r"\b(nao|nunca|nem)\s+"
    r"(confere|conferir|verifica|verificar|checa|"
    r"checar|resolve|resolver|mostra|mostrar|"
    r"mexe|mexer)\w*\b")


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    t = t.strip(" ?!.")
    return re.sub(
        r"^(ei |oi )?(duka|ultron)[ ,]+", "", t)


def parece_comando(texto):
    """Cara de comando ambiguo: verbo de conferir/
    resolver/mostrar abrindo a frase. Pergunta
    aberta e conversa nao entram."""
    t = _norm(texto)
    if not t or t.startswith("muse:"):
        return False
    return bool(_RE_COMANDO.search(t))


def negado(texto):
    return bool(_RE_NEGACAO.search(_norm(texto)))


def _modelo_ativo(pasta=None):
    try:
        import cerebro_local as _cl
        estado = _cl.carregar_estado(pasta)
        return (estado.get("modelo_escolhido")
                or _cl.MODELO_LEVE)
    except Exception:
        return "qwen2.5:0.5b"


def _prompt(texto):
    linhas = [
        "Voce escolhe UMA acao do catalogo fechado "
        "abaixo para o pedido do Senhor, ou NENHUM "
        "se nenhuma servir. Responda SO o id da "
        "acao ou NENHUM, sem explicar, sem "
        "inventar acao fora do catalogo.",
        "Catalogo:"]
    for cid, (desc, _frase, _tipos) in \
            CATALOGO.items():
        linhas.append("- %s: %s" % (cid, desc))
    linhas.append(
        "Exemplos: 'confere ai tuas tarefas "
        "pendentes' -> responsabilidades; 'da uma "
        "olhada no relogio' -> hora; 'como tu ta "
        "por dentro' -> heartbeat; 'confere se a "
        "porta ta trancada' -> NENHUM; 'resolve o "
        "barulho da rua' -> NENHUM.")
    linhas.append("Pedido do Senhor: %s" % texto)
    linhas.append("Resposta (so o id ou NENHUM):")
    return "\n".join(linhas)


def _prompt_curto(texto):
    """Segunda tentativa (prova viva 21/12: o 1.5b
    disse NENHUM pra 'tarefas pendentes' no prompt
    longo): so ids com sinonimo curto."""
    return (
        "Escolha o id certo ou NENHUM. "
        "hora=relogio/horas, dia=data/hoje, "
        "versao=versao dele, heartbeat=por dentro/"
        "checklist, responsabilidades=tarefas "
        "pendentes/compromissos, skills=aprendizado, "
        "cerebro_local=modelo local/offline, "
        "sabe_fazer=capacidades, papeis=equipe, "
        "relatorio_tempo=demora. Pedido: %s. "
        "Responda so o id ou NENHUM:" % texto)


def _escolher(texto, pasta=None, gerador=None,
              aviso_fn=None,
              timeout_s=TIMEOUT_CEREBRO_S,
              aviso_s=AVISO_PENSANDO_S,
              prompt=None):
    """(id ou None, segundos, modelo). Cerebro
    local lento ok; passou do limite, confessa
    (None) sem travar o resto."""
    modelo = _modelo_ativo(pasta)
    resultado = {}
    prompt = prompt or _prompt(texto)

    def _rodar():
        try:
            if gerador is not None:
                resultado["r"] = gerador(
                    prompt, modelo)
            else:
                import cerebro_local as _cl
                resultado["r"] = _cl.gerar_local(
                    prompt, modelo,
                    timeout=timeout_s, num_predict=20)
        except Exception as exc:
            resultado["erro"] = type(exc).__name__

    inicio = time.time()
    fio = threading.Thread(target=_rodar,
                           daemon=True)
    fio.start()
    fio.join(aviso_s)
    if fio.is_alive() and aviso_fn is not None:
        try:
            aviso_fn("Pensando, Senhor — cérebro "
                     "local escolhendo do meu "
                     "catálogo, lento mas "
                     "resolvendo.")
        except Exception:
            pass
    fio.join(max(0.0, timeout_s
                 - (time.time() - inicio)))
    segundos = time.time() - inicio
    if fio.is_alive() or "r" not in resultado:
        return None, segundos, modelo
    bruto = _norm(resultado["r"].get("texto"))
    for token in re.split(r"[^a-z_]+", bruto):
        if token in CATALOGO:
            return token, segundos, modelo
        if token == "nenhum":
            return None, segundos, modelo
    return None, segundos, modelo


def _diario(objetivo, desfecho, pasta=None):
    try:
        import autonomia as _aut
        _aut.registrar_diario(
            objetivo, desfecho, pasta_dados=pasta)
    except Exception:
        pass


def resolver(texto, pasta=None, gerador=None,
             executor=None, aviso_fn=None,
             timeout_s=TIMEOUT_CEREBRO_S,
             aviso_s=AVISO_PENSANDO_S):
    """Texto pronto pro Senhor. Sempre responde:
    resolveu com prova, ou confessou e perguntou.
    Nunca executa fora do catalogo."""
    if negado(texto):
        return ("Beleza, Senhor. Não confiro nem "
                "resolvo isso agora — nada "
                "executado.")
    cid, segundos, modelo = _escolher(
        texto, pasta=pasta, gerador=gerador,
        aviso_fn=aviso_fn, timeout_s=timeout_s,
        aviso_s=aviso_s)
    if cid is None:
        # Confessar e o ultimo passo: segunda
        # tentativa com prompt curto antes de
        # desistir (lento ok, ordem do Senhor).
        cid2, seg2, modelo = _escolher(
            texto, pasta=pasta, gerador=gerador,
            aviso_fn=None, timeout_s=timeout_s,
            aviso_s=timeout_s,
            prompt=_prompt_curto(texto))
        segundos += seg2
        cid = cid2
    if cid is None:
        _diario("Comando ambiguo nao resolvido",
                "cerebro local nao achou acao no "
                "catalogo fechado; confessou e "
                "perguntou", pasta=pasta)
        return ("Não entendi esse comando direito, "
                "Senhor, e não vou fingir: meu "
                "cérebro local olhou meu catálogo "
                "fechado de ações e nenhuma serviu "
                "com certeza. Nada executado. Me "
                "diz de outro jeito o que tu quer "
                "que eu confira ou resolva?")
    desc, frase, tipos = CATALOGO[cid]
    if executor is not None:
        atendido, resposta, acao = executor(frase)
    else:
        import comandos as _cmd
        atendido, resposta, acao = \
            _cmd.processar_comando(
                frase,
                contexto={"origem": "resolver",
                          "resolver_comando": True})
    tipo = (acao or {}).get("tipo") \
        if isinstance(acao, dict) else None
    # Efeito provado: roteador atendeu, resposta
    # pronta e tipo dentro do aceito pro catalogo.
    # Fora disso, confessa — nao diz que fez.
    if not atendido or not (resposta or "").strip() \
            or tipo not in tipos:
        _diario("Comando ambiguo sem prova",
                "escolheu %s mas efeito nao "
                "provou; confessou" % cid,
                pasta=pasta)
        return ("Entendi como '%s', Senhor, tentei "
                "pelo meu caminho conhecido, mas o "
                "efeito não provou aqui dentro — "
                "não vou dizer que fiz. Nada "
                "confirmado; manda de novo do "
                "jeito direto que eu tento outra "
                "via." % desc)
    _diario("Comando ambiguo resolvido",
            "%s via catalogo fechado, cerebro "
            "local %s em %.1fs"
            % (cid, modelo, segundos), pasta=pasta)
    return ("Resolvi, Senhor — entendi como: %s "
            "(cérebro local %s escolheu do meu "
            "catálogo em %s s).\n%s"
            % (desc, modelo,
               ("%.1f" % segundos).replace(
                   ".", ","),
               resposta.strip()))
