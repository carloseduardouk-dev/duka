# conversa_muse.py — Ultron v7.15.4 (base v7.15.3)
# v7.15.4 (bug real 17/12): ordem de diagnostico/
# conserto dentro de orientacao longa so registrava.
# Agora registra E executa autodiagnostico das 5
# areas; resto da orientacao segue sem executar.
# v7.10.6 (bug real): orientacao MUSE: longa era
# interpretada como comando abrir app e/ou pedido
# de chave pelas palavras dentro do texto. Agora
# MUSE: e orientacao/conversa: so saudacao simples
# e comando local CURTO de leitura ja existente
# (inventario/aprende a casa/conta erros) executam;
# todo o resto registra aprendizado local
# sanitizado e responde DUKA: curto, sem abrir
# app/TV, sem pedir/coletar chave e sem rebaixar
# rota confirmada. Duvida = orientacao vence.
# Chave real so segue o fluxo seguro se for segredo
# ISOLADO do dono; mencionar chave nao coleta nada.
# v7.9.4 (pedido do Senhor): conversa Muse<->Ultron
# pelo Telegram. Mensagem do dono pareado comecando
# com 'MUSE:' (caixa/espaco variam: 'Muse: oi',
# 'MUSE: oi Ultron') e a Muse falando atraves dele.
# Resposta comeca com 'DUKA:', SEM chamar de
# Senhor nessa troca — colega de equipe, frase
# curta. Sem prefixo, tudo como sempre (Senhor).
# - Saudacao/simples resolve LOCAL, sem key/cerebro.
# - Pedido de acao: ver v7.10.6 acima (so comando
#   curto de leitura executa; orientacao nao vira
#   acao nem cerebro nem pedido de chave).
# - So dono pareado (ou Conversa do PC): aprovado
#   nao ganha o canal, estranho silencio, grupo
#   nunca. Segredo com prefixo cai no fluxo de
#   segredo antes (apagar/mascarar/cofre), nunca eco.
# - Diario so metadado da troca (N caracteres), sem
#   conteudo.
# Sem Qt aqui: testavel com fakes.
import json
import os
import re
import threading
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(
    os.path.abspath(__file__))
ARQUIVO_ORIENTACOES = "orientacoes_muse.json"
MAX_ORIENTACOES = 50
_LOCK_ORIENTACOES = threading.Lock()

_RE_PREFIXO = re.compile(
    r"^\s*muse\s*:\s*(.*?)\s*$",
    re.IGNORECASE | re.DOTALL)


def reconhecer(texto):
    """Conteudo depois de 'MUSE:' ou None. So com
    dois-pontos: 'muse, oi' e conversa comum."""
    m = _RE_PREFIXO.match(str(texto or ""))
    if not m:
        return None
    return m.group(1).strip()


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t.lower()).strip(
        " .,;:!?")


def resposta_simples(conteudo, versao=""):
    """Saudacao/simples local, sem key. Frase ja no
    tom colega (sem Senhor, sem prefixo — quem
    chama poe 'DUKA:'). None = nao e simples."""
    norm = _norm(conteudo)
    if not norm:
        return "Oi, MUSE — manda a mensagem que eu levo pro Senhor."
    if re.fullmatch(
            r"(oi|ola|eae|hey|opa)( (duka|ultron|jarvis))?", norm):
        return "Oi, MUSE — tô aqui, de olho na casa pro Senhor."
    if norm in ("bom dia", "bom dia duka", "bom dia ultron"):
        return "Bom dia, MUSE — tô aqui, de olho na casa pro Senhor."
    if norm in ("boa tarde", "boa tarde duka", "boa tarde ultron"):
        return "Boa tarde, MUSE — tô aqui, de olho na casa pro Senhor."
    if norm in ("boa noite", "boa noite duka", "boa noite ultron"):
        return "Boa noite, MUSE — tô aqui, de olho na casa pro Senhor."
    if re.fullmatch(
            r"(como (voce |vc )?(esta|ta)|tudo bem|"
            r"como vai)( (duka|ultron|jarvis))?", norm):
        return ("Tô bem, MUSE, de olho na casa e no "
                "PC. E você?")
    if re.fullmatch(
            r"(quem e voce|quem e vc|se apresenta|"
            r"qual seu nome)", norm):
        return ("Sou o DUKA, assistente local da "
                "casa do Senhor — antes Ultron, agora "
                "DUKA. Cérebro trocável, memória "
                "local.")
    # v7.29.6: versao/hora/dia/foto-sem-anexo/
    # negacao tambem na sala da Muse, com typo e
    # abreviacao ("qual tua versao", "q horas
    # sao") — leitura local, sem cerebro.
    try:
        import conhecidos_rapidos as _cr_cm
        if _cr_cm.eh_pergunta_versao(conteudo):
            if versao:
                return "Tô na %s, MUSE." % versao
            return ("Não consegui ler minha versão "
                    "agora, MUSE.")
        _resp_cm = _cr_cm.responder(
            conteudo, versao=versao, vocativo="")
        if _resp_cm:
            return _resp_cm.replace(
                "chamo a Muse", "te chamo aqui")
    except Exception:
        pass
    if re.fullmatch(
            r"(qual (a )?sua versao|que versao|"
            r"versao)", norm):
        if versao:
            return "Tô na %s, MUSE." % versao
        return "Não consegui ler minha versão agora, MUSE."
    if re.fullmatch(r"(obrigado|obrigada|valeu|"
                    r"brigado)( (duka|ultron|jarvis))?", norm):
        return "De nada, MUSE. Tamo junto."
    if re.fullmatch(r"(tchau|ate logo|fui|"
                    r"boa noite)( (duka|ultron|jarvis))?", norm):
        return "Até já, MUSE. Fico de olho aqui."
    if re.fullmatch(
            r"(o que voce sabe fazer|o que vc sabe|"
            r"ajuda|help|seus comandos)", norm):
        return ("Comando local, olhos na casa, "
                "memória, Telegram do Senhor e "
                "ditado no navegador. Manda aí, MUSE.")
    return None


def para_ultron(frase):
    """Resposta da troca: comeca 'DUKA:', sem
    vocativo Senhor. Nao mexe em 'Senhor' que e
    mencao de verdade no meio ('casa do Senhor')."""
    texto = str(frase or "").strip()
    if not texto:
        return texto
    # Vocativos: '..., Senhor.' / 'Senhor, ...' /
    # '..., senhor!' no fim ou comeco de frase.
    texto = re.sub(r",\s*[Ss]enhor(?=[.!?:])", "",
                   texto)
    texto = re.sub(r"\s+[Ss]enhor(?=:)", "", texto)
    texto = re.sub(r",\s*[Ss]enhor,\s*", ", ",
                   texto)
    texto = re.sub(r"(^|[.!?]\s+)[Ss]enhor,\s*",
                   r"\1", texto)
    # Assinatura nova DUKA:; a antiga ULTRON: e
    # aceita e convertida, sem duplicar.
    texto = re.sub(r"(?i)^(DUKA|ULTRON)\s*:\s*",
                   "", texto)
    if not texto:
        return "DUKA:"
    return "DUKA: " + texto[0].upper() + texto[1:]


# ---------------- v7.10.6: orientacao x comando --
# Comando curto de LEITURA que ja existia e segue
# executando com MUSE: (inventario/aprende a
# casa/conta erros e afins). Lista FECHADA: verbo
# de acao (abrir/ligar/apagar/chave...) nunca entra,
# texto longo nunca entra, duvida = orientacao.
_LIMITE_COMANDO_CHARS = 90
_LIMITE_COMANDO_PALAVRAS = 12
_RE_ACAO_PROIBIDA = re.compile(
    r"\b(abre|abrir|abra|abri|liga|ligar|ligue|"
    r"desliga|desligar|fecha|fechar|apaga|apagar|"
    r"deleta|deletar|remove|remover|instala|"
    r"instalar|atualiza|atualizar|conecta|conectar|"
    r"coneta|pareia|parear|reinicia|reiniciar|"
    r"desliga|dorme|dormir|acorda|chave|key|keys|"
    r"token|senha|password|segredo|cofre|credencial|"
    r"codigo|pin|compra|comprar|manda|mandar|envia|"
    r"enviar|escreve|escrever|digita|digitar|clica|"
    r"clicar|cria|criar|gera|gerar|procura uma|"
    r"quero|preciso|usa|usar|use|tenta|tentar|"
    r"coloca|colocar|poe|bota|botar|inicia|iniciar|"
    r"toca|tocar|passa|passar|muda|mudar|troca|"
    r"trocar|configura|configurar|adiciona|"
    r"adicionar|marca|marcar|desativa|desativar|"
    r"ativa|ativar|abrindo|ligando|desligando|"
    r"fechando|apagando|instalando|atualizando|"
    r"conectando|pareando|reiniciando|pede|pedir|"
    r"pedindo|coleta|coletar|coletando|rebaixa|"
    r"rebaixar|rebaixando|mexe|mexer|mexendo|faz|"
    r"fazer|fazendo|executa|executar|executando)\b")
_PADROES_COMANDO_CURTO = (
    # inventario/lista de leitura (casa/rede/TV/apps)
    re.compile(
        r"^(inventario|invetario|lista|listar|liste|"
        r"quais|mostra|mostrar|mostre|procura|"
        r"procurar|proucura|o que tem|quem ta|"
        r"quem esta)\b.*\b(casa|rede|wifi|wi fi|cabo|"
        r"tv|televisao|televisor|philips|quarto|sala|"
        r"apps?|aplicativos?|instalad\w*|aparelhos?|"
        r"dispositivos?|entidades?|painel|"
        r"dashboard)\b"),
    re.compile(
        r"^(quais|o que|lista|mostra)\b.*\bapps?\b"),
    # aprende a casa / o que aprendeu da casa
    re.compile(
        r"^(aprende|aprender|aprendi|estuda|estudar|"
        r"varre|varrer|varredura)\b.*\b(casa|home|"
        r"assistente)\b"),
    re.compile(
        r"^o que (voce |vc )?(aprendeu|sabe) d[ae] "
        r"casa\b"),
    # erros/diagnostico de leitura
    re.compile(
        r"^(conta|contar|quais|mostra|mostrar|"
        r"lista|listar)\b.*\berros?\b"),
    re.compile(r"^erros? (de )?hoje\b"),
    re.compile(
        r"^(diagnostico|diagnostica|status|estado|"
        r"como (ta|esta)|saude)\b.*\b(casa|pc|"
        r"computador|servidor|home|assistente|"
        r"cerebros?|bluetooth|rede)\b"),
    re.compile(r"^o que (ta|esta) ligado\b"),
)


def classificar(conteudo):
    """'simples' | 'comando_curto' | 'orientacao'.

    MUSE: de qualquer tamanho e orientacao/conversa
    da Muse. So executa o comando local curto de
    leitura ja existente (lista fechada acima);
    abrir app/TV, chave/token e qualquer acao pelas
    palavras do texto sao orientacao — nada executa.
    """
    texto = str(conteudo or "").strip()
    if resposta_simples(texto) is not None:
        return "simples"
    try:
        import autodiagnostico as _auto
        if _auto.reconhecer(texto):
            return "autodiagnostico"
    except Exception:
        pass
    norm = _norm(texto)
    if not norm:
        return "simples"
    if len(texto) > _LIMITE_COMANDO_CHARS or \
            len(norm.split()) > \
            _LIMITE_COMANDO_PALAVRAS:
        return "orientacao"
    if "\n" in texto or ";" in texto:
        return "orientacao"
    # 'lista completa de tudo que ta instalado na tv'
    # e leitura; 'instala/instalar' (verbo) nao e.
    if _RE_ACAO_PROIBIDA.search(norm):
        return "orientacao"
    for padrao in _PADROES_COMANDO_CURTO:
        if padrao.search(norm):
            return "comando_curto"
    return "orientacao"


def eh_segredo_isolado(texto):
    """True so se a mensagem MUSE: e, na pratica,
    SO um segredo colado (forma de segredo, sem
    frase em volta) ou rotulo curto + valor. E o
    unico caso em que o fluxo seguro de chave do
    dono continua valendo com o prefixo; orientacao
    que MENCIONA chave/token nunca coleta nada.
    Sem prefixo devolve False (fluxo de sempre)."""
    conteudo = reconhecer(texto)
    if conteudo is None:
        return False
    bruto = conteudo.strip().strip("`'\"")
    if not bruto:
        return False
    # Rotulo curto: 'token: X', 'chave do groq: X'.
    m = re.fullmatch(
        r"(?i)(token|chave|key|api[ _-]?key|senha|"
        r"password|segredo)(\s+(do|da|de|para|pro|pra)"
        r"\s+[\w.-]{1,24})?\s*[:=]\s*(\S{6,})", bruto)
    if m:
        return True
    if any(c.isspace() for c in bruto):
        return False
    # Token unico com cara de segredo (nunca 'oi',
    # 'pula' ou palavra comum curta).
    if len(bruto) >= 16 and re.fullmatch(
            r"[A-Za-z0-9_+/=.:-]+", bruto) and \
            any(c.isdigit() for c in bruto) and \
            any(c.isalpha() for c in bruto):
        return True
    if len(bruto) >= 24 and re.fullmatch(
            r"[A-Za-z0-9_+/=-]+", bruto):
        return True
    return False


def sanitizar_orientacao(texto, limite=500):
    """Resumo local seguro da orientacao: segredo/
    token/senha/chave com valor, token longo, CPF,
    chat_id e e-mail nunca entram no registro."""
    bruto = " ".join(str(texto or "").split())
    bruto = re.sub(
        r"(?i)\b(bearer|token|senha|password|chave|"
        r"api[_ -]?key|key|secret|segredo|codigo|"
        r"code|pin)\b\s*[:=]?\s*\S+",
        r"\1 •••", bruto)
    bruto = re.sub(
        r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b", "•••", bruto)
    bruto = re.sub(
        r"[\w.+-]+@[\w-]+\.[\w.-]+", "•••", bruto)
    bruto = re.sub(r"\b[A-Za-z0-9_\-]{28,}\b",
                   "•••", bruto)
    bruto = re.sub(
        r"(?i)\bchat[_ ]?id\s*[:=]?\s*-?\d+",
        "chat •••", bruto)
    try:
        import log_reinicio as _log
        limpa = _log.sanitizar_linha(bruto)
        if limpa:
            bruto = limpa
    except Exception:
        pass
    return bruto[:limite]


def caminho_orientacoes(pasta=None):
    env = os.environ.get("ULTRON_ORIENTACOES_MUSE")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ORIENTACOES)


def registrar_orientacao_local(conteudo, pasta=None,
                               agora=None):
    """Guarda a orientacao sanitizada em arquivo
    LOCAL fora do zip (sobrevive ao update, ultimas
    50). Devolve o registro ou None. Nunca guarda
    segredo nem o texto cru."""
    resumo = sanitizar_orientacao(conteudo)
    if not resumo:
        return None
    ts = agora or datetime.now()
    if isinstance(ts, (int, float)):
        ts = datetime.fromtimestamp(ts)
    registro = {
        "data": ts.strftime("%Y-%m-%d %H:%M"),
        "resumo": resumo,
        "caracteres": len(str(conteudo or "")),
        "fonte": "muse_orientacao",
    }
    with _LOCK_ORIENTACOES:
        dados = {"orientacoes": []}
        try:
            import persistencia as _per
            lido = _per.ler_json(
                caminho_orientacoes(pasta), {})
            if isinstance(lido, dict) and isinstance(
                    lido.get("orientacoes"), list):
                dados = lido
            dados["orientacoes"].append(registro)
            dados["orientacoes"] = \
                dados["orientacoes"][-MAX_ORIENTACOES:]
            if not _per.gravar_json(
                    caminho_orientacoes(pasta), dados):
                return None
        except Exception:
            try:
                caminho = caminho_orientacoes(pasta)
                if os.path.exists(caminho):
                    with open(caminho,
                              encoding="utf-8") as f:
                        lido = json.load(f)
                    if isinstance(lido, dict) and \
                            isinstance(
                                lido.get(
                                    "orientacoes"),
                                list):
                        dados = lido
                dados["orientacoes"].append(registro)
                dados["orientacoes"] = dados[
                    "orientacoes"][-MAX_ORIENTACOES:]
                with open(caminho, "w",
                          encoding="utf-8") as f:
                    json.dump(dados, f,
                              ensure_ascii=False,
                              indent=2)
            except Exception:
                return None
    return dict(registro)


def frase_confirmacao_orientacao(registrada=True,
                                 rota=None):
    """DUKA: curto confirmando entendimento sem
    fingir execucao. rota: dict opcional com
    'preservada'/'tarefa'/'caminho' da rota HA/TV."""
    if rota and rota.get("preservada"):
        return ("DUKA: Entendi, MUSE — registrei "
                "a orientação e a rota confirmada "
                "%s segue valendo, sem rebaixar. "
                "Não executei abertura nem pedi "
                "chave por ela."
                % rota.get("tarefa", "aprendida"))
    if rota and rota.get("tarefa"):
        return ("DUKA: Entendi, MUSE — aprendi a "
                "rota %s -> %s pra conferir no "
                "efeito, sem executar abertura nem "
                "pedir chave agora."
                % (rota["tarefa"],
                   rota.get("caminho", "")))
    if registrada:
        return ("DUKA: Entendi, MUSE — registrei "
                "a orientação local. Não executei "
                "abertura nem pedi chave por ela; "
                "rota confirmada segue valendo.")
    return ("DUKA: Entendi, MUSE — não consegui "
            "registrar aqui, mas não executei "
            "abertura nem pedi chave por ela.")
