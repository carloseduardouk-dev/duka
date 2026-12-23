# cerebro.py — Ultron v7.17.8 (base v7.17.7)
# v7.17.8 (Senhor: todos os cerebros em
# paralelo quando ajuda): divisao/corrida/
# revisao/votacao em cerebros_paralelos.py;
# simples nao queima, sensivel so local,
# morto fora, selo quem fez o que e por que.
# v7.17.5 (Senhor: ensina ele a usar os
# cerebros melhor): comando local nunca espera
# cerebro (roteador local vem antes, como
# sempre); pergunta simples fica no local leve;
# dificil/codigo tenta o local com coleira curta
# (4 s) e SOBE a escada pra nuvem sem gastar o
# orcamento inteiro esperando o Llama; failover
# leve pula quem descansando; chave recusada/
# modelo que nao serviu e cerebro MORTO marcado
# (cooldown longo, config guardada, nunca
# liberado no 'todos descansando' — nao entra em
# loop martelando o Groq; so key nova ou o
# 'diagnostico dos cerebros' explicito retesta);
# diagnostico de saude testa cada um, marca
# vivo/morto/descansando e mantem a config;
# selo curto diz QUEM respondeu e POR QUE
# ('usei o Gemini - Groq chave recusada');
# sensivel/privado so no local, segredo nenhum.
# Nenhum provedor/key novo.
# v7.9.2 (Senhor escolheu o failover leve
# surrupiado com credito do FreeLLMAPI,
# tashfeenahmed/freellmapi, MIT; nenhum codigo
# de terceiros, sem servico separado nem porta
# nova): limite 429/quota, queda rede/timeout/
# 5xx ou chave recusada 401/403 pula pro proximo
# da escada com nota curta de contexto local
# (sem segredo/sensivel), dentro do orcamento
# total de sempre; selo nomeia a troca ('Groq
# bateu limite, respondeu Gemini'); cooldown/
# backoff por provedor em estado fora do zip
# (failover_leve.py) — descansando nao e chamado
# de novo (nao martela); tela Cerebros mostra
# limite/custo so o que o provedor informou
# (header/resposta), senao 'nao informado', +
# contagem local rotulada; sensivel/privado so
# no local (gratuito/teste nenhum recebe), sem
# local confessa e nao manda; todos mortos
# confessa curto nomeando o que falhou.
# v7.9.1 (Senhor: 'Cerebro trocavel, memoria
# local', ideia OpenBot/@marcelot.delima com
# credito, nenhum codigo de terceiros): selo
# nomeia o motor que respondeu (local/Llama/
# Groq/Gemini/Nemotron reserva/OpenRouter);
# aplicar_roteamento aceita motor fixado (primeiro
# da fila, resto da escada assume no failover com
# o mesmo contexto; sensivel nunca pra reserva
# mesmo fixada); tela Cerebros mostra vivo/morto/
# nao testado por sonda real + em uso/fixado e
# botoes de troca persistem fora do zip
# (cerebro_trocavel.py). Memoria/habilidades sao
# arquivos locais: trocar motor nao toca nelas.
# Ajuste v7.8.3 (ordem do Senhor: "Nemotron cerebro
# reserva codigo"): a vaga NVIDIA que ja existia
# (provedor_openai.py, modelo padrao Nemotron 3
# Ultra, chave so no cofre local) ganha o papel de
# RESERVA DE CODIGO na escada automatica: pedido de
# codigo (escrever/corrigir/explicar codigo/script,
# erro de programacao, typos) so cai nela se local
# e nuvem principal falharem/indisponiveis, dentro
# do orcamento total de sempre; conversa comum nao
# muda de caminho e comando local continua local.
# Sem chave NVIDIA guardada, a vaga confessa "nao
# configurado/sem chave" no diagnostico/reservas e
# zero rede — nunca finge que responde, nunca pede
# chave fora da Conversa do Ultron. Sensivel/privado
# (WhatsApp/e-mail/agenda/segredo) nunca vai pra
# reserva: sai da ordem inteira. Selo marca
# "Nemotron (reserva de codigo)"; Diario so
# metadado (provedor/motivo), sem codigo dele.
# v7.6.6: sem chave/chave invalida pede UMA chave
# v7.6.6: sem chave/chave invalida pede UMA chave
# por vez na Conversa (guardar mascarado + testar),
# sem lista de pedidos nem ecoar valor antigo.
# v7.5.2: todos os cerebros falharam vira relatorio
# pra Muse no correio (provedor+motivo, nunca
# prompt nem chave; 1 por episodio).
# v7.3.8 (print: "Pensando... ja faz 15 s" e depois
# "Sem cerebro"): teto curto de espera — orcamento
# total de 15 s pra escada inteira (nuvem 8 s, Ollama
# 8 s com reserva / 15 s sozinho), sem contagem na
# tela; estourou, confessa curto na hora.
# v7.3.7: cerebro morto em frase curta, sem textao.
# v7.2.7 (print do Carlos): chave recusada/limite/caiu
# troca sozinho pra outro cerebro ou local, aviso curto
# uma vez, selo honesto; nunca responder so "chave nao
# aceita" e parar. Comando local nem chega aqui.
# v7.2.6 (decisao do Carlos: cerebro no automatico, ele
# nao escolhe modelo; ideias surrupiadas do OpenJarvis de
# Stanford, com credito na tela/LEIA-ME, sem copiar codigo
# nem instalar o projeto): modo Automatico e o padrao e
# escolhe local/Groq/Gemini/NVIDIA/OpenRouter conforme
# tarefa, privacidade, velocidade, limite e peso no PC
# (inteligencia por watt, aprendendo por tipo de tarefa em
# cerebro_aprendizado.py); selo diz onde respondeu e por
# que; forcar um continua possivel na tela Cerebros.
# Local primeiro: simples/privado/offline fica aqui dentro
# (qwen3.5:4b recomendado, leve de reserva — cerebro_
# local.py); dificil vai pra nuvem; limite/caiu troca sem
# travar (cooldown); sensivel nunca pra cerebro de teste
# (NVIDIA/OpenRouter); senha/chave nunca pra cerebro
# nenhum (eh_segredo barra antes de qualquer chamada);
# dado local processa local e a nuvem so recebe resumo
# autorizado, sem conteudo sensivel (preparar_resumo_
# nuvem). Tela Cerebros simples: estado de cada um,
# limite/cooldown, ultima troca e por que.
# v7.2.5: roteamento simples/privado/offline -> cerebro
# local, dificil -> nuvem, sensivel NUNCA pra cerebro de
# teste, selo, pagina Local com instalacao guiada.
import inspect
import json
import os
import re
import socket
import threading
import time
import urllib.request
import urllib.error
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit, QHBoxLayout,
    QGridLayout, QStackedWidget,
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor
try:
    # Reusa o canvas do grafo de memoria; se falhar, a tela mostra
    # so o texto do grafo, sem quebrar (ver _construir_layout).
    from memoria_grafo import CanvasGrafo, TelaMemoriaGrafo
except Exception:
    CanvasGrafo = None
    TelaMemoriaGrafo = None
try:
    # Estatisticas locais do aprendizado do Cerebro (cerebro_stats.json).
    # Se o modulo faltar, o modo Automatico volta a ordem fixa.
    from cerebro_aprendizado import (
        registrar_resposta, ordem_aprendida, texto_aprendizado,
        ultima_resposta, cooldowns_ativos, registrar_limite,
        registrar_troca, texto_ultima_troca,
    )
except Exception:
    registrar_resposta = None
    ordem_aprendida = None
    texto_aprendizado = None
    ultima_resposta = None
    cooldowns_ativos = None
    registrar_limite = None
    registrar_troca = None
    texto_ultima_troca = None
try:
    # Persona + rede de seguranca (v6.7.1), tambem no teste da
    # aba Cerebro: ele testa o Ultron, nao um chatbot generico.
    from personalidade import (
        montar_prompt_chat, montar_prompt_chat_curto,
        garantir_persona,
    )
except Exception:
    montar_prompt_chat = None
    montar_prompt_chat_curto = None
    garantir_persona = None
from gemini import (
    carregar_gemini_config, salvar_gemini_config, chamar_gemini,
    MODELOS_GEMINI, MODELO_PADRAO as MODELO_PADRAO_GEMINI,
    ARQUIVO_CONFIG as ARQUIVO_CONFIG_GEMINI,
)
try:
    # Reservas gratuitas compativeis com OpenAI (v7.1.8):
    # NVIDIA + OpenRouter, chave local protegida e filtro de
    # dado sensivel antes de enviar (provedor_openai.py).
    import provedor_openai as _reservas
except Exception:
    _reservas = None
try:
    import failover_leve as _failover
except Exception:
    _failover = None
try:
    import personalidade_viva as _pv
except Exception:
    _pv = None
try:
    import cerebros_paralelos as _paralelos
except Exception:
    _paralelos = None
from groq import (
    carregar_groq_config, salvar_groq_config, chamar_groq, listar_modelos_groq,
    nome_amigavel_modelo,
    MODELOS_GROQ, MODELO_PADRAO as MODELO_PADRAO_GROQ,
    ARQUIVO_CONFIG as ARQUIVO_CONFIG_GROQ,
)

OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"
OLLAMA_GERAR_URL = "http://localhost:11434/api/generate"
# v6.7.3: o PC do Carlos e um AMD A10 antigo com modelo leve.
# Conexao curta (2 s: Ollama desligado falha rapido), prompt
# curto + contexto reduzido (num_ctx 1024, resposta limitada)
# pra gerar em tempo util. Tetos curtos desde a v7.3.8
# (ver ORCAMENTO_CEREBRO_S abaixo).
TIMEOUT_CONEXAO_OLLAMA = 2
# v7.3.8: tetos curtos (era 90/30/20 somando minutos
# de "Pensando..." pra depois falhar).
# v7.28.1 (treino 21/12): 8s por tentativa com o
# PC carregado (olhos/casa) estourava ate prompt
# curto — conversa confessava sempre. Resposta em
# 15-25s vale mais que confissao em 9s; comando
# local continua instantaneo e fora da fila.
TIMEOUT_GERACAO_OLLAMA = 25
TIMEOUT_OLLAMA_COM_RESERVA = 14
TIMEOUT_NUVEM = 14
TIMEOUT_TESTE_NUVEM = 10
# Orcamento TOTAL da escada numa resposta: passou
# disso, confessa curto — nunca espera a soma dos
# timeouts de cada provedor.
ORCAMENTO_CEREBRO_S = 28.0
# Sentinela interna de "todos os cerebros falharam" (o Modo
# Vivo compara com ela pra decidir pelas regras locais). Ela
# NAO e mais mostrada na Conversa: quem mostra usa
# frase_reserva(), que varia e diz o motivo real.
RESPOSTA_CEREBRO_TRAVADO = (
    "Não consigo conversar direito agora, Senhor — mas os comandos daqui eu faço.")
MODELO_LOCAL_PADRAO = "qwen3.5:4b"
MODELO_LOCAL_LEVE = "qwen2.5:0.5b"

MODELOS_OLLAMA = [
    ("Qwen 3.5 4b (recomendado)", "qwen3.5:4b"),
    ("Llama 3.2 3b (meio-termo)", "llama3.2:3b"),
    ("Qwen 2.5 0.5b (leve de reserva)", "qwen2.5:0.5b"),
    ("Llama 3 (Geral / Avancado)", "llama3"),
    ("Llama 3.2 (Versao Compacta)", "llama3.2"),
    ("Mistral (Raciocinio)", "mistral"),
    ("Phi-3 (Microsoft)", "phi3"),
]

NOMES_PROVEDOR = {
    "groq": "Groq",
    "gemini": "Gemini",
    "nvidia": "NVIDIA (reserva)",
    "openrouter": "OpenRouter (reserva)",
    "grok": "Grok (xAI, só grátis)",
    "ollama": "Ollama (no seu PC)",
}
# Ordem fixa completa: principais, reservas gratuitas e o
# local por ultimo (no modo automatico o governador pode
# por o Ollama primeiro se a conexao estiver ruim).
# v7.3.4 (ordem do Carlos, escada de resolucao):
# 1) comando local conhecido executa na hora, sem
# cerebro (comandos.rotear_intencao); 2) conversa vai
# primeiro pro modelo local via Ollama (o Llama daqui
# de casa, modelo leve configurado), sem internet,
# com teto de tempo honesto; 3) nuvem gratuita so se
# o local falhar/demorar alem do teto. Pergunta
# dificil NAO pula degrau por padrao — so pula se ele
# forcar um cerebro na tela Cerebros (modo escolha).
ORDEM_FIXA = ["ollama", "groq", "gemini", "nvidia",
              "openrouter", "grok"]
RESERVAS = ("nvidia", "openrouter", "grok")


def _cfg_reserva(provedor):
    if _reservas is None or provedor not in RESERVAS:
        return {"chave": "", "modelo": "", "base": ""}
    try:
        return _reservas.carregar_config()[provedor]
    except Exception:
        return {"chave": "", "modelo": "", "base": ""}


# Reserva de codigo (v7.8.3): e a MESMA vaga NVIDIA
# de sempre — mesmo cofre local
# (openai_compativel_config.json), mesma chave que
# ele ja guardou, nenhum provedor novo nem chave
# nova embutida. O modelo Nemotron e o padrao ja
# catalogado em provedor_openai.py; se ele trocou o
# modelo da NVIDIA pra outro, pedido de codigo usa
# o Nemotron pela mesma chave e conversa comum
# segue no modelo escolhido.
MODELO_NEMOTRON_CODIGO = (
    ((_reservas.PROVEDORES.get("nvidia") or {})
     .get("modelo_padrao") if _reservas is not None
     else None)
    or "nvidia/nemotron-3-ultra-550b-a55b")
NOME_RESERVA_CODIGO = "Nemotron (reserva de código)"


def modelo_eh_nemotron(modelo):
    return "nemotron" in str(modelo or "").lower()


def status_reserva_codigo():
    """Estado honesto da reserva de codigo (Nemotron
    via vaga NVIDIA existente). Sem chave guardada
    no cofre local: nao configurado, zero rede, sem
    fingir resposta — e diz como configurar depois
    (colar a chave so na Conversa do Ultron, fluxo
    existente de guardar mascarada + testar). A
    chave nunca aparece aqui."""
    cfg = _cfg_reserva("nvidia")
    tem_chave = bool(cfg.get("chave"))
    modelo = cfg.get("modelo") or MODELO_NEMOTRON_CODIGO
    if not tem_chave:
        texto = (
            "Reserva de código (Nemotron): não "
            "configurado/sem chave — sem chave da "
            "NVIDIA guardada no cofre local eu não "
            "chamo ele nem finjo que responde. Pra "
            "configurar depois: cola a chave da "
            "NVIDIA aqui na Conversa do Ultron que eu "
            "guardo mascarada no cofre local e testo "
            "na hora (nunca em outro chat). Com chave, "
            "ele só entra em pedido de código, depois "
            "do local e da nuvem principal.")
    elif modelo_eh_nemotron(modelo):
        texto = (
            "Reserva de código (Nemotron): "
            "configurado (modelo %s, chave salva no "
            "cofre local) — só pra pedido de código, "
            "depois do local e da nuvem principal, "
            "dentro do orçamento de sempre; dado "
            "sensível nunca vai pra ele." % modelo)
    else:
        texto = (
            "Reserva de código (Nemotron): chave da "
            "NVIDIA salva no cofre local; em pedido "
            "de código eu chamo o modelo %s pela "
            "mesma chave, depois do local e da nuvem "
            "principal. Conversa comum segue no "
            "modelo escolhido (%s). Dado sensível "
            "nunca vai pra reserva."
            % (MODELO_NEMOTRON_CODIGO, modelo))
    return {"configurado": tem_chave,
            "tem_chave": tem_chave,
            "modelo": modelo,
            "modelo_codigo": MODELO_NEMOTRON_CODIGO,
            "modelo_nemotron": modelo_eh_nemotron(modelo),
            "nome": NOME_RESERVA_CODIGO,
            "texto": texto}


def texto_reserva_codigo():
    return status_reserva_codigo()["texto"]


def _ordem_com_reservas(ordem):
    """Escada (v7.3.4): Ollama local primeiro, depois a
    nuvem principal, reservas por ultimo."""
    ordem = [p for p in ordem if p not in RESERVAS]
    local = [p for p in ordem if p == "ollama"]
    nuvem = [p for p in ordem if p != "ollama"]
    return local + nuvem + list(RESERVAS)


def selo_cerebro(provedor):
    """Selo visivel na Conversa, na linguagem do Carlos
    (v7.3.4, escada): onde resolveu de verdade.
    'local' = comando do catalogo, resolvido aqui no
    PC sem cerebro; 'ollama' = modelo local daqui de
    casa; nuvem = so quando o local falhou/demorou."""
    provedor = str(provedor or "ollama").lower()
    if provedor == "local":
        return ("⬢ resolvi aqui no PC", True)
    if provedor in ("groq", "gemini", "nvidia",
                    "openrouter", "grok"):
        nome = {"groq": "Groq", "gemini": "Gemini",
                "nvidia": "Nemotron (reserva)",
                "openrouter": "OpenRouter (reserva)",
                "grok": "Grok (só grátis)"}[provedor]
        return ("☁ usei o %s" % nome, False)
    return ("⬢ pensei com o Llama daqui de casa", True)


# ----------------------------------------------------------
# Roteamento (v7.2.5): simples/privado/offline vai pro
# cerebro local; dificil vai pra nuvem. Conteudo
# sensivel nunca vai pra cerebro de teste
# (NVIDIA/OpenRouter): eles saem da ordem inteira.
# ----------------------------------------------------------
_PRIVADO_RE = re.compile(
    r"\b(senha|cpf|cnpj|documento|endereco|banco|conta|"
    r"salario|pix|cartao|whatsapp|watsapp|zap|e-?mail|"
    r"agenda|calendario|conversa com|"
    r"minha familia|meu filho|minha filha|diagnostico|"
    r"arquivo pessoal|meus arquivos|meu arquivo|"
    r"remedio|exame)\b")
_DIFICIL_RE = re.compile(
    r"\b(explique|explica|analise|analisa|compare|"
    r"compara|por que|porque|codigo|programa|script|"
    r"redija|escreva um texto|resuma|traduza|calcule|"
    r"planeje|estrategia|passo a passo|detalhad)\w*")
# Segredo com valor: senha/chave/token colados. Isso nao
# vai pra cerebro NENHUM (nem local): barra antes.
_SEGREDO_RE = re.compile(
    r"\b(senha|password|token|api[_ ]?key|chave de api|"
    r"chave do groq|chave do gemini|segredo|credencial)"
    r"\b\s*(e|eh|:|=)\s*\S{4,}"
    r"|\b(sk-or-|sk[-_]org[-_]|org[-_]|sk-|gsk_|"
    r"AIza|gh[pousr]_|github_pat_|xox[bap]-|nvapi-|"
    r"glpat-|AKIA)[A-Za-z0-9_\-]{8,}"
    r"|\b\d{8,10}:[A-Za-z0-9_\-]{30,}\b"
    # v7.4.5: JWT puro (token do Home Assistant colado
    # na Conversa) tambem nunca vai pra cerebro nenhum.
    r"|\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}"
    r"\.[A-Za-z0-9_\-]{4,}\b"
    r"|\bbearer\s+[A-Za-z0-9._\-]{16,}",
    re.IGNORECASE)
_PRESSA_RE = re.compile(
    r"\b(rapido|rapida|urgente|pressa|agora mesmo|"
    r"correndo)\b")


def _sem_acento_rota(texto):
    import unicodedata
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


def eh_segredo(texto):
    """Senha/chave/token com valor colado no texto."""
    return bool(_SEGREDO_RE.search(
        _sem_acento_rota(texto)))


RESPOSTA_SEGREDO = (
    "Isso parece senha/chave, Senhor. Não mando pra "
    "cérebro nenhum. Cola aqui na Conversa do PC que "
    "eu guardo mascarado e testo na hora.")


# Pedido de codigo (v7.8.3): escrever/corrigir/
# explicar codigo/script, erro de programacao e
# typos comuns. Conversa comum NAO entra (codigo
# de barras/postal, programa de TV, funcao de
# inspetor, "nao quero codigo") — ela segue o
# caminho de sempre e nunca cai na reserva por
# engano. Privado/sensivel e checado ANTES (em
# classificar_tarefa): codigo que mexe com
# WhatsApp/e-mail/agenda continua privado e a
# reserva sai da ordem.
_CODIGO_OBJETO = (
    r"(?:codigo|codgo|codgio|codigoo|code|script|"
    r"scrpit|scritp|programa|progama|progrma|"
    r"funcao|classe|metodo|algoritmo|query|regex|"
    r"api|loop|laco|variavel|array)")
_CODIGO_VERBO = (
    r"(?:escrev\w+|cria\w*|faz\w*|monta\w*|"
    r"corrig\w+|conserta\w*|arruma\w*|explica\w*|"
    r"revisa\w*|melhora\w*|otimiza\w*|traduz\w*|"
    r"converte\w*|gera\w*|completa\w*|termina\w*|"
    r"debug\w*|depura\w*|refatora\w*|implementa\w*)")
_CODIGO_LINGUAGEM = (
    r"(?:python|pythom|piton|javascript|java\s*script|"
    r"typescript|java|c\+\+|c#|php|html|css|sql|"
    r"bash|shell|powershell|kotlin|swift|rust|"
    r"golang|node)")
_CODIGO_FORTE_RE = re.compile(
    r"```"
    r"|\btraceback\b|\bstack\s*trace\b"
    r"|\b(syntaxerror|typeerror|valueerror|"
    r"nameerror|importerror|modulenotfounderror|"
    r"indexerror|keyerror|attributeerror|"
    r"runtimeerror|exception)\b"
    r"|\bnao compila\b|\berro de programacao\b"
    r"|\berro no (?:codigo|script|programa)\b"
    r"|\b(?:codigo|script|programa) (?:quebrou|"
    r"deu erro|nao roda|nao funciona|ta quebrado)\b"
    r"|\bcompilador\b|\bcompilar\b"
    r"|(?m:^\s*(?:def |class |import |"
    r"from \w+ import|function |const |let |var |"
    r"print\(|console\.log))")
_CODIGO_NAO_RE = re.compile(
    r"\bcodigo (?:de barras|postal|de area|do produto|"
    r"de rastreio|de verificacao|de seguranca|"
    r"do banco)\b"
    r"|\bprograma (?:de tv|de radio|de culinaria|"
    r"de auditorio|do governo|social)\b"
    r"|\bfuncao (?:de|do|da) (?:inspetor|diretor|"
    r"professor|social)\b"
    r"|\bscript (?:do filme|da peca|do video)\b"
    r"|\b(?:nao|nunca) (?:quero|preciso|manda|"
    r"responde|fala)\b[^.]{0,25}\b"
    r"(?:codigo|script|programa)\b"
    r"|\bsem (?:codigo|script)\b")


def eh_pedido_codigo(texto):
    """True so pra pedido de codigo de verdade
    (parafrase/typo inclusos); conversa comum e
    os falsos amigos acima ficam fora."""
    bruto = str(texto or "")
    t = _sem_acento_rota(bruto)
    if not t.strip():
        return False
    if _CODIGO_FORTE_RE.search(t) or \
            _CODIGO_FORTE_RE.search(bruto):
        return True
    if _CODIGO_NAO_RE.search(t):
        # Falso amigo: so vira codigo se houver um
        # pedido de codigo de verdade junto.
        return bool(re.search(
            _CODIGO_VERBO + r"\b[^.]{0,40}\b"
            + _CODIGO_OBJETO + r"\b", t)
            and not re.search(
                r"\b(?:nao|nunca|sem)\b[^.]{0,25}\b"
                r"(?:codigo|script|programa)\b", t))
    if re.search(_CODIGO_VERBO + r"\b[^.]{0,40}\b"
                 + _CODIGO_OBJETO + r"\b", t):
        return True
    if re.search(r"\b" + _CODIGO_OBJETO
                 + r"\b[^.]{0,40}\b" + _CODIGO_VERBO
                 + r"\b", t):
        return True
    if re.search(r"\b(?:esse|este|meu|o) "
                 r"(?:codigo|script|programa)\b", t):
        return True
    if re.search(r"\b(?:bug|debug|depurar)\b", t):
        return True
    if re.search(r"\b" + _CODIGO_LINGUAGEM + r"\b", t) \
            and re.search(
                r"\b(?:" + _CODIGO_OBJETO + r"|erro|"
                r"exemplo|como|funcao)\b", t):
        return True
    if re.search(r"\b[\w-]+\.(?:py|js|ts|html|css|"
                 r"java|cpp|sh|php|json)\b", t) \
            and re.search(
                r"\b(?:erro|corrig\w+|arruma\w*|"
                r"explica\w*|abre|roda|executa\w*)\b", t):
        return True
    if re.search(r"\bprogramacao\b|\bprogramar\b", t):
        return True
    return False


def classificar_tarefa(texto):
    """Tipo de tarefa pro aprendizado por watt."""
    t = _sem_acento_rota(texto)
    if eh_segredo(texto) or _PRIVADO_RE.search(t):
        return "privado"
    if eh_pedido_codigo(texto):
        return "codigo"
    if re.search(r"\b(resuma|resumo|resume|sintetize)\b",
                 t):
        return "resumo"
    if _DIFICIL_RE.search(t) or len(t.split()) > 40:
        return "dificil"
    if len(t.split()) <= 12:
        return "simples"
    return "conversa"


def eh_sensivel(texto):
    """Dado sensivel de verdade (documento, chave, conta,
    e-mail...): mesmo filtro das reservas."""
    if _reservas is not None:
        try:
            return any(_reservas.linha_sensivel(linha)
                       for linha in str(texto or "")
                       .splitlines() if linha.strip())
        except Exception:
            pass
    return bool(re.search(r"\d{3}\.\d{3}\.\d{3}-\d{2}"
                          r"|\b\d{11}\b", str(texto or "")))


def _modo_offline():
    """v7.29.1: modo offline persistido (local_first).
    Ligado = zero nuvem em conversa/tarefa, sem
    subir escondido se o local cair."""
    try:
        import local_first as _lf
        return bool(_lf.modo_offline())
    except Exception:
        return False


def rotear_pergunta(texto, local_disponivel=True,
                    nuvem_disponivel=True, pressa=None):
    """Decisao do automatico: {destino, motivo, sensivel,
    privado, tarefa, pressa}. destino = local/nuvem/
    nenhum. Local primeiro: segredo -> nenhum; privado/
    sensivel -> local; offline -> local; simples/conversa
    -> local se de pe; dificil/codigo -> nuvem (rende
    mais por watt que o 4b no A10), salvo sem nuvem."""
    texto = str(texto or "").strip()
    t = _sem_acento_rota(texto)
    tarefa = classificar_tarefa(texto)
    if pressa is None:
        pressa = bool(_PRESSA_RE.search(t))
    if eh_segredo(texto):
        return {"destino": "nenhum", "sensivel": True,
                "privado": True, "tarefa": "privado",
                "pressa": bool(pressa), "codigo": False,
                "reserva_codigo": False,
                "motivo": "senha/chave não vai pra "
                          "cérebro nenhum"}
    sensivel = eh_sensivel(texto)
    privado = sensivel or bool(_PRIVADO_RE.search(t))
    # Reserva de codigo so pra codigo nao-privado:
    # WhatsApp/e-mail/agenda/segredo nunca caem nela.
    reserva_codigo = tarefa == "codigo" and not privado
    palavras = len(t.split())
    dificil = tarefa in ("dificil", "codigo") \
        or palavras > 40
    # v7.17.5: nivel + coleira do local. Simples/
    # conversa: local leve com tempo normal.
    # Dificil/codigo: local tenta rapidinho (4 s)
    # e a escada sobe pra nuvem com orcamento
    # sobrando. Privado: so local, tempo cheio.
    nivel = ("privado" if privado else
             "codigo" if tarefa == "codigo" else
             "dificil" if dificil else
             "simples" if tarefa == "simples"
             else "conversa")
    orcamento_local = (15.0 if privado else
                       4.0 if nivel in ("dificil",
                                        "codigo")
                       else 8.0)
    offline = _modo_offline()
    base = {"offline": offline,
            "sensivel": sensivel, "tarefa": tarefa,
            "pressa": bool(pressa), "nivel": nivel,
            "orcamento_local_s": orcamento_local,
            "codigo": tarefa == "codigo",
            "reserva_codigo": reserva_codigo}
    if offline:
        # v7.29.1: offline vale pra tudo (sensivel ja
        # era so local). Sem local, confessa — nunca
        # sobe pra nuvem escondido.
        return dict(base, destino="local",
                    privado=privado,
                    motivo="modo offline: so cerebro "
                           "local, zero nuvem")
    if privado:
        if local_disponivel:
            return dict(base, destino="local", privado=True,
                        motivo="sensível, só aqui dentro")
        return dict(base, destino="local", privado=True,
                    motivo="sensível, só aqui dentro")
    if not nuvem_disponivel:
        return dict(base, destino="local", privado=False,
                    motivo="offline, aqui dentro")
    # Escada do Carlos (v7.3.4): dificil/longa NAO pula
    # direto pra nuvem por padrao. Local primeiro
    # sempre que de pe; nuvem so se o local falhar,
    # demorar alem do teto ou estiver fora do ar (o
    # failover desce o degrau sozinho).
    if local_disponivel:
        return dict(
            base, destino="local", privado=False,
            motivo=("código: tento aqui e subo a "
                    "escada" if reserva_codigo else
                    "pergunta difícil: tento aqui e "
                    "subo a escada" if nivel == "dificil"
                    else "pergunta simples: local "
                         "primeiro" if nivel == "simples"
                    else "conversa daqui de casa"))
    return dict(
        base, destino="nuvem", privado=False,
        motivo=("local fora, subi pra nuvem"
                if not reserva_codigo else
                "código: local fora, nuvem e "
                "Nemotron de reserva"))


def ajustar_reserva_codigo(ordem, decisao):
    """Pedido de codigo: a vaga NVIDIA da ordem vira
    a reserva Nemotron (modelo Nemotron pela mesma
    chave do cofre; variante Nemotron ja escolhida
    fica). Posicao na escada nao muda — reserva so
    depois de local e nuvem principal falharem/
    indisponiveis. Sem chave ela nem esta na ordem
    (ordem_provedores so inclui quem tem chave):
    zero rede, sem fingir. Conversa comum: ordem
    intacta."""
    ordem = list(ordem or [])
    if not (decisao or {}).get("reserva_codigo"):
        return ordem
    ajustada = []
    for item in ordem:
        if item[0] == "nvidia" and not \
                modelo_eh_nemotron(item[2]):
            item = (item[0], item[1],
                    MODELO_NEMOTRON_CODIGO)
        ajustada.append(item)
    return ajustada


def aplicar_roteamento(ordem, decisao, cooldowns=None,
                       fixado=None):
    """Reordena a tentativa conforme a decisao. Segredo:
    ordem vazia. Sensivel/privado (WhatsApp, e-mail,
    agenda, segredo, arquivo pessoal): SO o local —
    Groq/Gemini/Nemotron/OpenRouter sao gratuitos/
    teste e nenhum recebe; sem local, ordem vazia e
    quem chama confessa sem mandar. Codigo: vaga NVIDIA vira Nemotron de
    reserva, na mesma posicao da escada. Quem esta
    em cooldown de limite vai pro fim (troca sem
    travar), mas nao some se for o unico caminho."""
    ordem = list(ordem or [])
    decisao = decisao or {}
    if decisao.get("destino") == "nenhum":
        return []
    if decisao.get("sensivel") or decisao.get("privado"):
        ordem = [item for item in ordem
                 if item[0] == "ollama"]
    if decisao.get("offline") or _modo_offline():
        # v7.29.1: offline nao tem nuvem nem fixada.
        return [item for item in ordem
                if item[0] == "ollama"]
    ordem = ajustar_reserva_codigo(ordem, decisao)
    if fixado:
        # Motor fixado pelo Senhor (v7.9.1) vai
        # primeiro; se morrer, o resto da escada
        # assume com o mesmo contexto (failover) e
        # quem chama confessa. Sensivel ja tirou a
        # reserva acima, mesmo fixada.
        return sorted(ordem, key=lambda item: 0
                      if item[0] == fixado else 1)
    # v7.19.7 roteador inteligente: simples/privado
    # local; dificil/codigo/resumo/pressa no rapido
    # confiavel medido primeiro (sem queimar a
    # coleira do local lento); forte revisa no
    # paralelo; sensivel ja ficou so local acima.
    if cooldowns is None:
        cooldowns = {}
        if cooldowns_ativos is not None:
            try:
                cooldowns = cooldowns_ativos() or {}
            except Exception:
                cooldowns = {}
        if _failover is not None:
            try:
                for _prov, _cd in (
                        _failover.cooldowns()
                        or {}).items():
                    cooldowns.setdefault(_prov, _cd)
            except Exception:
                pass
    try:
        import cerebros_eficientes as _ef
        stats = _ef.stats_da_tarefa(
            decisao.get("tarefa"))
        # Tempo EWMA do failover complementa o
        # aprendizado quando ainda ha pouca amostra.
        if _failover is not None:
            estado = _failover.carregar_estado()
            for _prov, _item in (
                    estado.get("provedores")
                    or {}).items():
                if isinstance(_item, dict) and \
                        _item.get("tempo_medio_s") \
                        is not None:
                    alvo = stats.setdefault(_prov, {})
                    alvo.setdefault(
                        "tempo_medio",
                        _item["tempo_medio_s"])
                    alvo.setdefault(
                        "total",
                        int(_item.get("medicoes")
                            or 0))
                    if alvo.get("taxa_acerto") is None \
                            and _item.get("medicoes"):
                        alvo["taxa_acerto"] = (
                            int(_item.get("sucessos")
                                or 0)
                            / max(1, int(
                                _item["medicoes"])))
        return _ef.ordenar(
            ordem, decisao, stats=stats,
            cooldowns=cooldowns)
    except Exception:
        local = [i for i in ordem if i[0] == "ollama"]
        nuvem = [i for i in ordem if i[0] != "ollama"]
        return local + nuvem


def preparar_resumo_nuvem(texto, autorizado=False,
                          limite=900):
    """A IA vai ate o dado local: pra nuvem so sai resumo
    AUTORIZADO pelo Carlos, sem linha sensivel e nunca
    com segredo. Sem autorizacao ou com segredo: None
    (nada sai). O resumo e extrativo e honesto: primeiras
    linhas limpas, marcadas como resumo."""
    if not autorizado or eh_segredo(texto):
        return None
    linhas = []
    for linha in str(texto or "").splitlines():
        linha = linha.strip()
        if not linha:
            continue
        if _reservas is not None:
            try:
                if _reservas.linha_sensivel(linha):
                    continue
            except Exception:
                pass
        if eh_sensivel(linha):
            continue
        linhas.append(linha)
    limpo = "\n".join(linhas).strip()
    if not limpo:
        return None
    if len(limpo) > limite:
        limpo = limpo[:limite].rsplit(" ", 1)[0] + "..."
    return ("[RESUMO AUTORIZADO pelo Carlos — dado "
            "original ficou no PC dele]\n" + limpo)


def filtrar_prompt_nuvem(prompt):
    """Tira linha sensivel do contexto antes da nuvem
    principal. Segredo no prompt inteiro: None."""
    if eh_segredo(prompt):
        return None
    linhas = []
    for linha in str(prompt or "").splitlines():
        if _reservas is not None:
            try:
                if _reservas.linha_sensivel(linha):
                    continue
            except Exception:
                pass
        linhas.append(linha)
    return "\n".join(linhas)


def selo_rota(provedor, decisao=None, falhas=None):
    """Selo da Conversa dizendo onde rodou + por que.
    Codigo resolvido pela vaga NVIDIA: o selo marca
    a reserva de codigo pelo nome (Nemotron)."""
    if (decisao or {}).get("offline") or (
            str(provedor or "").lower()
            in ("ollama", "local") and _modo_offline()):
        return ("[local/offline] pensei com o "
                "cerebro local daqui de casa · modo "
                "offline, zero nuvem", True)
    if (decisao or {}).get("destino") == "nenhum":
        return ("⬢ nenhum cérebro · senha/chave "
                "barrada aqui dentro", True)
    if str(provedor or "").lower() == "nvidia" and \
            (decisao or {}).get("reserva_codigo"):
        return ("☁ usei o Nemotron (reserva de "
                "código) · os anteriores falharam", False)
    # v7.9.2: houve troca, o selo nomeia quem
    # falhou e quem respondeu ('Groq bateu
    # limite, respondeu Gemini').
    if _failover is not None and falhas \
            and str(provedor).lower() != "local":
        # v7.17.5: selo quem+porque da troca.
        trocas = [f for f in falhas
                  if isinstance(f, dict)
                  and not f.get("previa")
                  and f.get("provedor")
                  and f.get("provedor") != provedor]
        if trocas:
            return (_failover.selo_failover(
                        provedor, falhas),
                    provedor in ("ollama", "local"))
    texto, local = selo_cerebro(provedor)
    motivo = (decisao or {}).get("motivo") or ""
    if motivo:
        texto += " · " + motivo
    return texto, local


def _autoajustes_hardware():
    """Autoajustes do governador (modo_vivo.json), cache 30 s.
    {} se nao houver — ai vale o comportamento de sempre."""
    try:
        import desempenho

        def _ler():
            caminho = os.environ.get(
                "ULTRON_MODO_VIVO_ESTADO") or os.path.join(
                    os.path.dirname(os.path.abspath(__file__)),
                    "modo_vivo.json")
            with open(caminho, encoding="utf-8") as f:
                estado = json.load(f)
            ajustes = estado.get("autoajustes") or {}
            return ajustes if isinstance(ajustes, dict) else {}

        return desempenho.cache_obter(
            "autoajustes_hardware", 30, _ler) or {}
    except Exception:
        return {}


def _ordenar_por_caminho(ordem):
    """Escada do Carlos (v7.3.4) manda no automatico:
    Ollama local primeiro sempre; o governador nao pula
    degrau (so ele forcando na tela Cerebros)."""
    return sorted(ordem, key=lambda p: 0
                  if p == "ollama" else 1)


def resolver_provedor(janela):
    # Decide qual IA vai responder, sem quebrar se faltar atributo.
    # Devolve (provedor, chave, modelo).
    # Modo automatico: escolhe pela pontuacao aprendida (taxa de acerto e
    # tempo medio, o mais rapido e confiavel primeiro); sem historico,
    # mantem a ordem fixa Groq com chave -> Gemini com chave -> Ollama.
    # Modo escolha/local: usa o cerebro_ativo da janela.
    modo = getattr(janela, "modo_cerebro", "auto") or "auto"
    ativo = getattr(janela, "cerebro_ativo", "ollama") or "ollama"

    def _chave_groq():
        return getattr(janela, "chave_groq", "") or carregar_groq_config().get("chave", "")

    def _chave_gemini():
        return getattr(janela, "chave_gemini", "") or carregar_gemini_config().get("chave", "")

    def _modelo_groq():
        # O modelo salvo no arquivo vale mesmo sem a chave na janela:
        # e ele que o chat usa quando a Groq e o provedor ativo.
        return (
            getattr(janela, "modelo_groq", "")
            or carregar_groq_config().get("modelo")
            or MODELO_PADRAO_GROQ
        )

    def _modelo_gemini():
        bruto = (
            getattr(janela, "modelo_gemini", "")
            or carregar_gemini_config().get("modelo")
            or MODELO_PADRAO_GEMINI
        )
        try:
            import cerebros_eficientes as _ef_mg
            return _ef_mg.modelo_corrigido(
                "gemini", bruto)
        except Exception:
            return bruto

    def _modelo_local():
        # v7.9.8: conversa no leve ja instalado.
        return modelo_local_conversa(
            getattr(janela, "modelo_ativo", "")
            or MODELO_LOCAL_PADRAO)[0]

    def _ordem_automatica():
        # Ordem aprendida primeiro; a fixa completa o que faltar.
        fixa = list(ORDEM_FIXA)
        try:
            aprendida = list(ordem_aprendida() or []) if ordem_aprendida else []
        except Exception:
            aprendida = []
        return _ordenar_por_caminho(_ordem_com_reservas(
            aprendida + [p for p in fixa
                         if p not in aprendida]))

    if modo == "auto":
        for provedor in _ordem_automatica():
            if provedor == "groq" and _chave_groq():
                return ("groq", _chave_groq(), _modelo_groq())
            if provedor == "gemini" and _chave_gemini():
                return ("gemini", _chave_gemini(), _modelo_gemini())
            if provedor in RESERVAS:
                cfg = _cfg_reserva(provedor)
                if cfg.get("chave"):
                    return (provedor, cfg["chave"],
                            cfg.get("modelo") or "")
            if provedor == "ollama":
                return ("ollama", "", _modelo_local())
        return ("ollama", "", _modelo_local())
    if ativo == "groq":
        return ("groq", _chave_groq(), _modelo_groq())
    if ativo == "gemini":
        return ("gemini", _chave_gemini(), _modelo_gemini())
    if ativo in RESERVAS:
        cfg = _cfg_reserva(ativo)
        return (ativo, cfg.get("chave") or "",
                cfg.get("modelo") or "")
    return ("ollama", "", _modelo_local())


def eh_erro_cerebro(texto):
    """True se o texto e marcador interno de falha de provedor
    ("Erro Groq: ...", "Falta a chave...", vazio). Esses textos
    sao pra logica de failover — nunca pra tela."""
    texto = str(texto or "").strip()
    if not texto:
        return True
    return texto.startswith(("Erro ", "Erro:", "Falta a chave"))


def ordem_provedores(janela, tarefa=None):
    """[(provedor, chave, modelo), ...] na ordem de tentativa.

    Automatico: ordem aprendida (cerebro_aprendizado) completada
    pela fixa Groq -> Gemini -> Ollama, so quem tem chave (o
    Ollama local sempre entra). Escolha manual: o escolhido
    primeiro, os outros depois. So no PC (local): so o Ollama,
    sem vazar pra nuvem. O primeiro item e o mesmo que
    resolver_provedor() devolve.
    """
    modo = getattr(janela, "modo_cerebro", "auto") or "auto"
    ativo = getattr(janela, "cerebro_ativo", "ollama") or "ollama"

    def _chave_groq():
        return getattr(janela, "chave_groq", "") or \
            carregar_groq_config().get("chave", "")

    def _chave_gemini():
        return getattr(janela, "chave_gemini", "") or \
            carregar_gemini_config().get("chave", "")

    def _item(provedor):
        if provedor == "groq":
            chave = _chave_groq()
            if not chave:
                return None
            modelo = (getattr(janela, "modelo_groq", "")
                      or carregar_groq_config().get("modelo")
                      or MODELO_PADRAO_GROQ)
            return ("groq", chave, modelo)
        if provedor == "gemini":
            chave = _chave_gemini()
            if not chave:
                return None
            modelo = (getattr(janela, "modelo_gemini", "")
                      or carregar_gemini_config().get("modelo")
                      or MODELO_PADRAO_GEMINI)
            try:
                import cerebros_eficientes as _ef_mg2
                modelo = _ef_mg2.modelo_corrigido(
                    "gemini", modelo)
            except Exception:
                pass
            return ("gemini", chave, modelo)
        if provedor in RESERVAS:
            cfg = _cfg_reserva(provedor)
            if not cfg.get("chave"):
                return None
            return (provedor, cfg["chave"],
                    cfg.get("modelo") or "")
        return ("ollama", "",
                modelo_local_conversa(
                    getattr(janela, "modelo_ativo", "")
                    or MODELO_LOCAL_PADRAO)[0])

    if modo == "local":
        return [_item("ollama")]
    if modo == "auto":
        fixa = list(ORDEM_FIXA)
        try:
            aprendida = list(
                ordem_aprendida(tarefa) or []) \
                if ordem_aprendida else []
        except Exception:
            aprendida = []
        ordem = _ordenar_por_caminho(_ordem_com_reservas(
            aprendida + [p for p in fixa
                         if p not in aprendida]))
        # Limite: quem esta descansando vai pro fim da
        # fila automatica (troca sem travar).
        try:
            descansando = set(
                (cooldowns_ativos() or {}).keys()) \
                if cooldowns_ativos else set()
        except Exception:
            descansando = set()
        if descansando and len(ordem) > 1:
            ordem = sorted(
                ordem, key=lambda p: 1
                if p in descansando else 0)
    else:  # forcar: o escolhido primeiro, resto reserva
        ordem = [ativo] + [p for p in ORDEM_FIXA
                           if p != ativo]
    itens = []
    for provedor in ordem:
        item = _item(provedor)
        if item is not None and item[0] not in (
                i[0] for i in itens):
            itens.append(item)
    # v7.2.7: descansando vai pro fim em qualquer modo
    # (forcado tambem), troca automatica sem travar.
    return reordenar_cooldown(itens) or [_item("ollama")]


def listar_modelos_ollama(url=None, timeout=1.5):
    """(rodando, [modelos], motivo) perguntando ao Ollama.

    rodando=False + motivo "parado" = ninguem escutando na
    porta (servico desligado/nao instalado). Nunca levanta.
    """
    url = url or os.environ.get("ULTRON_OLLAMA_TAGS_URL") \
        or OLLAMA_TAGS_URL
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        motivo = classificar_falha("ollama", excecao=exc)
        return False, [], ("parado" if motivo in (
            "ollama_parado", "sem_internet", "lento") else motivo)
    modelos = []
    for item in (dados or {}).get("models", []) or []:
        nome = (item or {}).get("name") or ""
        if nome:
            modelos.append(nome)
    return True, modelos, ""


def detalhes_ollama(url_tags=None, url_ps=None,
                    timeout=1.5):
    """(rodando, [{nome,tamanho_gb,parametros}],
    carregado) — /api/tags + /api/ps (v7.9.4,
    diagnostico honesto). Nunca levanta."""
    url_tags = url_tags or os.environ.get(
        "ULTRON_OLLAMA_TAGS_URL") or OLLAMA_TAGS_URL
    try:
        with urllib.request.urlopen(
                url_tags, timeout=timeout) as resp:
            dados = json.loads(
                resp.read().decode("utf-8"))
    except Exception:
        return False, [], ""
    try:
        import diagnostico_cerebros as _diag
        modelos = _diag.detalhes_modelos_ollama(dados)
    except Exception:
        modelos = []
    carregado = ""
    url_ps = url_ps or url_tags.replace(
        "/api/tags", "/api/ps")
    try:
        with urllib.request.urlopen(
                url_ps, timeout=timeout) as resp:
            ps = json.loads(resp.read().decode("utf-8"))
        nomes = [str(m.get("name") or "")
                 for m in (ps or {}).get("models")
                 or [] if isinstance(m, dict)]
        carregado = ", ".join(
            n for n in nomes if n)[:80]
    except Exception:
        carregado = ""
    return True, modelos, carregado


_cache_modelos_ollama = [0.0, None]


def modelo_local_conversa(configurado="",
                          instalados=None,
                          listar=None, agora=None):
    """v7.9.8: modelo Ollama da conversa = leve JA
    instalado (descobrir antes via /api/tags com
    cache curto; nunca baixar sem sim). Ollama
    parado/desconhecido: mantem o configurado.
    Devolve (modelo, motivo)."""
    configurado = str(configurado or "").strip() \
        or MODELO_LOCAL_PADRAO
    if instalados is None:
        agora = time.time() if agora is None else agora
        if _cache_modelos_ollama[1] is not None and \
                agora - _cache_modelos_ollama[0] < 60:
            instalados = _cache_modelos_ollama[1]
        else:
            try:
                rodando, achados, _motivo = (
                    listar() if listar is not None
                    else listar_modelos_ollama(
                        timeout=0.8))
            except Exception:
                rodando, achados = False, []
            instalados = list(achados or []) \
                if rodando else []
            _cache_modelos_ollama[0] = agora
            _cache_modelos_ollama[1] = instalados
    if not instalados:
        return (configurado,
                "Ollama parado ou sem modelo "
                "descoberto; mantive o configurado")
    try:
        import cerebro_local as _cl_leve
        return _cl_leve.escolher_leve_instalado(
            instalados, configurado)
    except Exception:
        return configurado, "mantive o configurado"


def modelo_ollama_instalado(modelo, instalados):
    """True se o modelo escolhido esta de fato baixado.

    "llama3" casa com "llama3:latest" (e o que o ollama pull
    baixa); "qwen2.5:0.5b" so casa com ele mesmo — outro
    tamanho do mesmo modelo nao serve de substituto."""
    modelo = str(modelo or "").strip()
    if not modelo:
        return False
    instalados = [str(m).strip() for m in (instalados or [])]
    if modelo in instalados:
        return True
    if ":" not in modelo and (modelo + ":latest") in instalados:
        return True
    return False


def comando_baixar_modelo(modelo):
    return "ollama pull %s" % (modelo or MODELO_LOCAL_PADRAO)


def chamar_ollama_local(prompt, modelo, url=None,
                        timeout_conexao=TIMEOUT_CONEXAO_OLLAMA,
                        timeout_geracao=TIMEOUT_GERACAO_OLLAMA,
                        num_predict=None, num_ctx=None):
    """Chama o Ollama local. Levanta excecao em falha (quem
    chama decide o failover); nunca devolve erro cru pra tela.

    v6.7.3, realista pro AMD A10: conexao curta (2 s), contexto
    reduzido e resposta limitada — modelo leve com prompt curto
    responde em tempo util. v6.7.14: contexto/resposta vem do
    perfil do governador (leve 1024/100, caprichado 4096/220),
    com teto seguro; parametro explicito manda.
    """
    ajustes = _autoajustes_hardware()
    if num_ctx is None:
        try:
            num_ctx = int(ajustes.get("ollama_num_ctx") or 1024)
        except Exception:
            num_ctx = 1024
    if num_predict is None:
        try:
            num_predict = int(
                ajustes.get("ollama_num_predict") or 140)
        except Exception:
            num_predict = 140
        num_predict = max(60, min(400, int(num_predict)))
    else:
        # Explicito (ex.: teste rapido com 8) manda, com teto.
        num_predict = max(8, min(400, int(num_predict)))
    num_ctx = max(512, min(8192, int(num_ctx)))
    url = url or os.environ.get("ULTRON_OLLAMA_GERAR_URL") \
        or OLLAMA_GERAR_URL
    from urllib.parse import urlparse
    partes = urlparse(url)
    host = partes.hostname or "localhost"
    porta = partes.port or 11434
    with socket.create_connection((host, porta),
                                  timeout=timeout_conexao):
        pass
    _opcoes = {"num_ctx": int(num_ctx),
               "num_predict": int(num_predict),
               "temperature": 0.7}
    try:
        _threads = int(ajustes.get("ollama_num_thread")
                       or 0)
    except Exception:
        _threads = 0
    if _threads:
        _opcoes["num_thread"] = max(1, min(8, _threads))
    corpo = json.dumps({
        "model": modelo, "prompt": prompt, "stream": False,
        # So acorda quando chamado e dorme 90 s depois,
        # devolvendo a RAM (v7.2.6).
        "keep_alive": "90s",
        "options": _opcoes,
    }).encode("utf-8")
    req = urllib.request.Request(
        url, data=corpo,
        headers={"Content-Type": "application/json"},
        method="POST")
    with urllib.request.urlopen(req,
                                timeout=timeout_geracao) as resp:
        dados = json.loads(resp.read().decode("utf-8"))
    return (dados.get("response") or "").strip()


# ------------------------------------------------------------------
# Motivo da falha + frase de reserva que varia (v6.7.3)
# ------------------------------------------------------------------
def classificar_falha(provedor, texto="", excecao=None):
    """Motivo curto e honesto de uma falha de cerebro:
    sem_chave, chave_invalida, limite, sem_internet,
    ollama_parado, sem_modelo, modelo_invalido, lento, vazio
    ou erro. E interno: a tela mostra frase_reserva()."""
    if excecao is not None:
        codigo = getattr(excecao, "code", None)
        if codigo in (401, 403):
            return "chave_invalida"
        if codigo == 429:
            return "limite"
        if isinstance(codigo, int) and 500 <= codigo <= 599:
            return "caiu"
        if codigo == 404 and provedor == "ollama":
            return "sem_modelo"
        if codigo == 400:
            return "modelo_invalido"
        mensagem = str(excecao).lower()
        razao = str(getattr(excecao, "reason", "") or "").lower()
        junto = mensagem + " " + razao
        # v7.9.4: causa real distinguida — DNS nao e
        # "sem internet", timeout nao e queda.
        try:
            import diagnostico_cerebros as _diag_r
            tipo_rede = _diag_r.classificar_erro_rede(
                excecao)
        except Exception:
            tipo_rede = "erro"
        if tipo_rede == "timeout":
            return "lento"
        if tipo_rede == "recusado":
            return "ollama_parado" if provedor == "ollama" \
                else "recusado"
        if tipo_rede in ("dns", "sem_rota", "ssl"):
            return tipo_rede
        if isinstance(excecao, (TimeoutError, socket.timeout)) \
                or "timed out" in junto or "timeout" in junto:
            return "lento"
        if provedor == "ollama" and isinstance(
                excecao, (ConnectionError, OSError)):
            return "ollama_parado"
        return "erro"
    t = str(texto or "").strip().lower()
    if not t:
        return "vazio"
    if "dado sensivel" in t or "dado sensível" in t:
        return "sensivel"
    if "falta a chave" in t or "sem chave" in t:
        return "sem_chave"
    if "chave invalida" in t or "chave inválida" in t \
            or "sem permissao" in t or "sem permissão" in t:
        return "chave_invalida"
    if "limite" in t or "429" in t or "quota" in t \
            or "rate limit" in t or "too many requests" in t:
        return "limite"
    if "401" in t or "403" in t:
        return "chave_invalida"
    if any(c in t for c in ("erro 500", "erro 502",
                            "erro 503", "erro 504",
                            "error 500", "error 502",
                            "error 503", "error 504",
                            "internal server error",
                            "bad gateway",
                            "service unavailable")):
        return "caiu"
    # v7.9.4: marcador com causa real do provedor
    # (gemini/provedor_openai/groq): dns/timeout/
    # sem rota/recusado/ssl/http NNN registrados.
    for _tipo in ("dns", "sem_rota", "recusado",
                  "ssl"):
        if ("rede:" + _tipo) in t or (
                _tipo == "dns" and "dns" in t):
            return _tipo
    if "rede:timeout" in t:
        return "lento"
    import re as _re_http
    _m_http = _re_http.search(
        r"(?:erro|http) (\d{3})\b", t)
    if _m_http:
        _cod = int(_m_http.group(1))
        if _cod in (401, 403):
            return "chave_invalida"
        if _cod == 429:
            return "limite"
        if 500 <= _cod <= 599:
            return "caiu"
        if _cod in (400, 404):
            return "modelo_invalido"
        return "http_%d" % _cod
    if "sem internet" in t or "fora do ar" in t:
        return "sem_internet"
    if "modelo invalido" in t or "modelo inválido" in t \
            or "modelo nao" in t or "not found" in t:
        return "sem_modelo" if provedor == "ollama" \
            else "modelo_invalido"
    if "timed out" in t or "timeout" in t:
        return "lento"
    if "nao consegui falar com o ollama" in t \
            or "não consegui falar com o ollama" in t:
        return "ollama_parado"
    if "vazio" in t:
        return "vazio"
    return "erro"


# v7.3.4: motivo curto SEM relatorio tecnico (nada de
# nome de provedor/chave na Conversa) — cerebro morto
# nunca e resposta pra comando local, e na conversa
# comum e so uma frase honesta em personagem.
_MOTIVO_CURTO = {
    "sem_chave": "tô sem cérebro pra conversa agora",
    "chave_invalida": "tô sem cérebro pra conversa agora",
    "limite": "meu cérebro bateu no limite por agora",
    "sem_internet": "tô sem internet pra pensar agora",
    "caiu": "meu cérebro caiu por agora",
    "ollama_parado": "meu cérebro local tá desligado",
    "sem_modelo": "meu cérebro local ainda não tá pronto",
    "modelo_invalido": "meu cérebro não serviu agora",
    "lento": "meu cérebro tá lento hoje",
    "vazio": "meu cérebro respondeu vazio",
    "sensivel": "isso é privado e meu cérebro local tá fora",
    "erro": "deu um tropeço aqui dentro",
    "dns": "o DNS falhou pra pensar agora",
    "sem_rota": "tô sem rota de rede pra pensar",
    "recusado": "o provedor recusou a conexão",
    "ssl": "falha de certificado no provedor",
}

# v7.3.7: frase curta sempre (regra do Carlos). Nada
# de textao de cerebro morto.
_FRASES_RESERVA = (
    "Não consigo conversar direito agora, Senhor — mas os comandos daqui eu faço.",
    "Minha cabeça tá fora do ar agora, Senhor. O resto eu sigo tocando.",
    "Não consegui pensar dessa vez, Senhor. Comando direto eu ainda obedeço.",
    "Deu um branco aqui, Senhor — comando direto eu faço, conversa tento já já.",
)
_ultima_frase_reserva = [""]


def frase_reserva(falhas=None, evitar=""):
    """Todos mortos: confessa curto em portugues
    simples, nomeando o que falhou (v7.9.2).
    Nunca finge resposta nem mostra erro cru."""
    if _failover is not None:
        frase = _failover.confessar_todos_mortos(falhas)
        if frase and frase != evitar:
            return frase
    # v7.28.7: nao repete a mesma frase de reserva
    for frase in _FRASES_RESERVA:
        if frase != evitar and frase != _ultima_frase_reserva[0]:
            _ultima_frase_reserva[0] = frase
            return frase
    return _FRASES_RESERVA[0]


def _motivo_falha_curto(falha):
    nome = NOMES_PROVEDOR.get(
        falha.get("provedor"),
        str(falha.get("provedor") or "cérebro"))
    nome = nome.replace(" (no seu PC)", "").replace(
        " (reserva)", "")
    return {
        "chave_invalida":
            "a chave do %s foi recusada" % nome,
        "limite": "o %s bateu no limite grátis" % nome,
        "sem_internet":
            "não consegui falar com o %s" % nome,
        "caiu": "o %s caiu" % nome,
        "lento": "o %s demorou demais" % nome,
        "sem_chave": "tô sem chave do %s" % nome,
        "ollama_parado": "meu cérebro local tá desligado",
        "sem_modelo":
            "o modelo local ainda não foi baixado",
    }.get(falha.get("motivo") or "erro",
          "o %s tropeçou" % nome)


def aviso_troca_cerebro(falhas, usado=None, ja_avisou=None):
    """Aviso curto UMA vez por provedor+motivo (v7.2.7,
    print do Carlos: Groq recusou a chave e a resposta
    final foi so isso). Com outro cerebro respondendo,
    avisa a troca e segue; sem nenhum, explica o proximo
    passo e lembra que comando local nao depende de
    cerebro. Nunca repete chave nem erro cru em ingles.
    ja_avisou: set mutavel guardado por quem chama."""
    tentadas = [f for f in (falhas or [])
                if isinstance(f, dict)
                and not f.get("previa")]
    if not tentadas:
        return ""
    ja_avisou = ja_avisou if ja_avisou is not None else set()
    novas = []
    for falha in tentadas:
        chave = "%s:%s" % (falha.get("provedor"),
                           falha.get("motivo"))
        if chave not in ja_avisou:
            ja_avisou.add(chave)
            novas.append(falha)
    if not novas:
        return ""
    motivos = "; ".join(_motivo_falha_curto(f)
                        for f in novas)
    if usado:
        # v7.9.2: aviso curto nomeando a troca.
        if _failover is not None:
            return _failover.aviso_troca(usado, novas)
        return "Troquei de cérebro e respondi, Senhor."
    return frase_reserva(tentadas)


def frase_sem_cerebro_curta():
    """Depois do aviso unico: curta, sem repetir o motivo
    da chave, com o caminho local sempre aberto."""
    return ("Não consegui pensar agora, Senhor. "
            "Comando local conhecido eu faço.")


def reordenar_cooldown(ordem, cooldowns=None):
    """Quem esta descansando (chave recusada/limite/caiu)
    vai pro fim da fila em qualquer modo — inclusive
    forcado — pra troca automatica acontecer na proxima
    mensagem sem esperar a chave ruim de novo."""
    ordem = list(ordem or [])
    if len(ordem) <= 1:
        return ordem
    if cooldowns is None and cooldowns_ativos is not None:
        try:
            cooldowns = cooldowns_ativos()
        except Exception:
            cooldowns = {}
    descansando = set((cooldowns or {}).keys())
    if not descansando:
        return ordem
    return sorted(ordem, key=lambda item: 1
                  if item[0] in descansando else 0)


def aviso_sem_cerebro(diagnostico=None, modo="auto"):
    """Aviso UNICO curto quando nenhum cerebro esta
    utilizavel (v7.3.4: sem relatorio tecnico de
    provedor/chave; comando local segue funcionando).
    Nao repete a cada mensagem: quem chama guarda que
    ja avisou."""
    diag = diagnostico or {}
    ollama = diag.get("ollama") or {}
    modelo = ollama.get("modelo") or MODELO_LOCAL_PADRAO
    if modo == "local":
        return ("Não consegui pensar agora, Senhor. Baixa o "
                "modelo: %s. Não executei nada disso; comando local conhecido eu faço."
                % comando_baixar_modelo(modelo))
    # v7.6.6: pede UMA chave por vez (a primeira sem
    # chave), dizendo servico e motivo; colar aqui
    # guarda mascarado e testa. Sem lista de pedidos.
    for provedor in ("groq", "gemini", "nvidia",
                     "openrouter"):
        if (diag.get(provedor) or {}).get(
                "estado") == "sem_chave":
            try:
                import segredo_conversa as _sc
                return _sc.pedido_chave_nova(
                    provedor, "sem_chave")
            except Exception:
                break
    return ("Não consegui pensar agora, Senhor. "
            "Comando local conhecido eu faço.")


TIMEOUT_LOCAL_DIFICIL = 4.0


def timeout_tentativa(provedor, tem_reserva=False,
                      tarefa=None):
    """Tempo maximo de uma tentativa (v7.3.8, curto;
    v7.17.5 coleira por nivel): nuvem 8 s; Ollama
    dificil/codigo COM reserva esperando so 4 s —
    travou, sobe a escada e a nuvem ainda tem
    orcamento de sobra; simples/conversa 8 s com
    reserva; ultimo/unico (privado) 15 s. O
    orcamento total da escada corta antes da soma."""
    # v7.28.7: conversa/simples nao arrasta 14+14s
    # em serie (prova 21/12: 31s pra falhar). Local
    # leve 6s, nuvem 8s; dificil/codigo igual.
    if provedor == "ollama":
        if not tem_reserva:
            return TIMEOUT_GERACAO_OLLAMA
        if tarefa in ("dificil", "codigo"):
            return TIMEOUT_LOCAL_DIFICIL
        if tarefa in ("conversa", "simples", None, ""):
            return 6.0
        return TIMEOUT_OLLAMA_COM_RESERVA
    if tarefa in ("conversa", "simples", None, ""):
        return 8.0
    return TIMEOUT_NUVEM


def _chamar_com_timeout(chamar, prompt, chave, modelo, timeout):
    """Chamador novo aceita timeout como 4o argumento; o antigo
    (3 argumentos) continua funcionando."""
    try:
        parametros = inspect.signature(chamar).parameters
        aceita = len(parametros) >= 4 or any(
            p.kind == inspect.Parameter.VAR_POSITIONAL
            for p in parametros.values())
    except Exception:
        aceita = False
    if aceita:
        return chamar(prompt, chave, modelo, timeout)
    return chamar(prompt, chave, modelo)


_ultima_troca_diario = [0.0, ""]


def _registrar_troca_cerebro(falhas, usado, tarefa=None):
    """Avisa no Diario quando um cerebro falhou e outro
    assumiu sozinho (v7.1.8). So falha tentada de verdade
    (previa do diagnostico nao e troca), com respiro de
    10 min pra nao inundar o Diario se o principal estiver
    no limite. Nunca registra prompt nem chave."""
    tentadas = [f for f in (falhas or [])
                if not f.get("previa")]
    if not tentadas or not usado:
        return False
    assinatura = "%s>%s" % (
        ",".join(str(f.get("provedor")) for f in tentadas),
        usado)
    agora = time.time()
    if assinatura == _ultima_troca_diario[1] and \
            agora - _ultima_troca_diario[0] < 600:
        return False
    _ultima_troca_diario[0] = agora
    _ultima_troca_diario[1] = assinatura
    nomes = ", ".join(
        NOMES_PROVEDOR.get(f.get("provedor"),
                           str(f.get("provedor")))
        for f in tentadas)
    # So metadado: quem assumiu, nunca o codigo dele.
    nome_usado = (NOME_RESERVA_CODIGO
                  if usado == "nvidia"
                  and tarefa == "codigo"
                  else NOMES_PROVEDOR.get(usado, usado))
    if registrar_troca is not None:
        try:
            motivos = ", ".join(
                str(f.get("motivo") or "falha")
                for f in tentadas)
            registrar_troca(
                tentadas[0].get("provedor"), usado,
                "%s falhou (%s); troquei sozinho sem "
                "travar" % (nomes, motivos))
        except Exception:
            pass
    try:
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        motor = servico.motor if servico is not None \
            else _mv.MotorModoVivo()
        motor.registrar(
            "troca_cerebro",
            "Troquei de cérebro sozinho: %s falhou, %s "
            "assumiu" % (nomes, nome_usado),
            motivo="failover automatico do Brain",
            resultado="resposta entregue pelo %s"
                      % nome_usado,
            origem="cerebro")
        return True
    except Exception:
        return False


def chamar_com_failover_detalhado(prompt, ordem, chamadores,
                                  ao_tentar=None, prompts=None,
                                  falhas_previas=None,
                                  orcamento_s=None,
                                  relogio=None, tarefa=None,
                                  pergunta=None,
                                  conversa_recente=None,
                                  respeitar_cooldown=True,
                                  estado_pasta=None):
    """Failover com motivo: tenta cada cerebro da ordem ate um
    responder de verdade. Devolve (texto, provedor, falhas);
    se todos falharem, (None, None, falhas) — quem mostra na
    tela usa frase_reserva(falhas), nunca erro cru.

    prompts: dict provedor -> prompt proprio (o Ollama recebe
    o curto). falhas_previas: falhas ja sabidas pelo
    diagnostico (ex.: Ollama parado, nem tenta). Cada
    tentativa tem timeout adaptativo (timeout_tentativa) e
    alimenta ao_tentar(provedor, ok, duracao).
    v7.9.2: quem esta em cooldown nao e chamado
    (nao martela); na troca, o proximo recebe nota
    curta de contexto local (pergunta/conversa
    recente resumida, sem segredo/sensivel) junto
    do mesmo pedido; contagem local/cooldown/selo
    gravam em failover_leve (fora do zip)."""
    falhas = list(falhas_previas or [])
    ordem = list(ordem or [])
    if _modo_offline():
        # v7.29.1 defesa em profundidade: mesmo se
        # quem chamou esquecer o filtro, offline
        # nao chama nuvem nenhuma.
        ordem = [item for item in ordem
                 if item[0] == "ollama"]
    # v7.3.8: orcamento total curto. Cada tentativa
    # recebe no maximo o que resta; restando menos de
    # 2 s, nem tenta — confessa curto em vez de deixar
    # o "Pensando..." arrastar pra depois falhar.
    relogio = relogio or time.time
    orcamento = ORCAMENTO_CEREBRO_S \
        if orcamento_s is None else float(orcamento_s)
    if orcamento_s is None and tarefa in (
            "conversa", "simples", None, ""):
        orcamento = 14.0  # v7.28.7 conversa curta
    inicio_escada = relogio()
    # v7.9.4: cooldown nao prende tudo. Se TODOS da
    # escada estao descansando, tenta o de menor
    # espera (chave recusada por ultimo: penalidade
    # maior) em vez de recusar tudo; sucesso limpa
    # o descanso dele. Comando local nunca passa
    # por aqui, entao cooldown nao bloqueia local.
    _liberado_cooldown = None
    if respeitar_cooldown and _failover is not None \
            and ordem:
        try:
            _cds = {}
            for _prov, _ch, _mod in ordem:
                _cd = _failover.em_cooldown(
                    _prov, pasta=estado_pasta)
                if _cd:
                    _cds[_prov] = _cd
            if len(_cds) == len(ordem):
                # v7.17.5: chave recusada/modelo que
                # nao serviu = morto marcado. Retentar
                # a mesma config nao revive — so key
                # nova ou diagnostico explicito. Nunca
                # liberado aqui (sem loop no Groq).
                vivos = {
                    k: v for k, v in _cds.items()
                    if v.get("motivo") not in (
                        "chave_invalida",
                        "modelo_invalido")}
                if vivos:
                    _liberado_cooldown = min(
                        vivos.items(),
                        key=lambda kv: float(
                            kv[1].get("ate") or 0))[0]
        except Exception:
            _liberado_cooldown = None
    for indice, (provedor, chave, modelo) in enumerate(ordem):
        restante = orcamento - (relogio() - inicio_escada)
        if restante < 2.0:
            falhas.append({"provedor": provedor,
                           "motivo": "lento",
                           "duracao": 0.0})
            break
        if respeitar_cooldown and _failover is not None:
            try:
                descansando = _failover.em_cooldown(
                    provedor, pasta=estado_pasta)
            except Exception:
                descansando = None
            if descansando and provedor != \
                    _liberado_cooldown:
                # Nao martela quem bateu limite/caiu/
                # teve chave recusada: pula sem rede.
                # (Todos descansando: o de menor
                # espera e tentado, v7.9.4.)
                falhas.append({
                    "provedor": provedor,
                    "motivo": descansando.get("motivo")
                              or "limite",
                    "duracao": 0.0,
                    "descansando": True,
                    "ate": descansando.get("ate") or 0})
                continue
        chamar = (chamadores or {}).get(provedor)
        if chamar is None:
            falhas.append({"provedor": provedor, "motivo": "erro",
                           "duracao": 0.0})
            continue
        texto_prompt = (prompts or {}).get(provedor, prompt)
        tentadas = [f for f in falhas
                    if not f.get("previa")]
        if tentadas and _failover is not None:
            # Troca: nota curta de contexto local
            # (resumo do pedido/conversa recente,
            # sem segredo/sensivel) + mesmo pedido.
            nota = _failover.nota_contexto(
                tentadas, pergunta=pergunta,
                conversa_recente=conversa_recente)
            texto_prompt = nota + "\n\n" + str(texto_prompt)
        timeout = min(
            timeout_tentativa(
                provedor,
                tem_reserva=indice < len(ordem) - 1,
                tarefa=tarefa),
            max(1.0, restante))
        inicio = time.time()
        excecao = None
        try:
            texto = _chamar_com_timeout(
                chamar, texto_prompt, chave, modelo, timeout)
        except Exception as exc:
            texto, excecao = "", exc
        duracao = time.time() - inicio
        ok = excecao is None and not eh_erro_cerebro(texto)
        motivo = None if ok else classificar_falha(
            provedor, texto, excecao)
        if ao_tentar is not None:
            try:
                ao_tentar(provedor, ok, duracao, motivo)
            except TypeError:
                try:
                    ao_tentar(provedor, ok, duracao)
                except Exception:
                    pass
            except Exception:
                pass
        if _failover is not None:
            try:
                _failover.registrar_tentativa(
                    provedor, ok, motivo=motivo,
                    pasta=estado_pasta,
                    duracao_s=duracao)
            except Exception:
                pass
        if ok:
            _registrar_troca_cerebro(falhas, provedor,
                                     tarefa=tarefa)
            if _failover is not None:
                try:
                    _failover.registrar_selo(
                        provedor, falhas,
                        pasta=estado_pasta,
                        modelo=modelo)
                except Exception:
                    pass
            return str(texto).strip(), provedor, falhas
        if registrar_limite is not None and (
                motivo in (
                    "limite", "chave_invalida",
                    "sem_internet", "lento", "caiu",
                    "dns", "sem_rota", "recusado",
                    "ssl")
                or str(motivo).startswith("http_")):
            try:
                registrar_limite(
                    provedor,
                    "sem_internet" if motivo in (
                        "caiu", "dns", "sem_rota",
                        "recusado", "ssl")
                    or str(motivo).startswith("http_")
                    else motivo)
            except Exception:
                pass
        falhas.append({
            "provedor": provedor,
            "motivo": motivo,
            "duracao": duracao,
        })
    if falhas:
        try:
            import log_reinicio as _log_erro
            _log_erro.relatar_erro_async({
                "area": "cerebro",
                "tentou": "responder pela escada de "
                          "cerebros (%s)" % ", ".join(
                              str(f.get("provedor"))
                              for f in falhas),
                "aconteceu": "todos falharam: %s"
                             % "; ".join(
                                 "%s=%s" % (
                                     f.get("provedor"),
                                     f.get("motivo"))
                                 for f in falhas),
                "causa_possivel": "sem internet, chave "
                                  "recusada/limite ou "
                                  "modelo local parado",
                # v7.9.4: detalhe sanitizado por
                # provedor (motivo real + volta),
                # sem prompt/segredo. Dedup/
                # cooldown do relatorio no
                # log_reinicio.
                "detalhes": [
                    "%s: %s%s" % (
                        f.get("provedor"),
                        f.get("motivo"),
                        (" descansando ate %s"
                         % time.strftime(
                             "%H:%M",
                             time.localtime(
                                 float(f["ate"]))))
                        if f.get("descansando")
                        and f.get("ate") else "")
                    for f in falhas]})
        except Exception:
            pass
    return None, None, falhas


def chamadores_padrao():
    """Chamadores de todos os cerebros pro failover, num
    lugar so (Conversa, Modo Vivo e teste da aba usam o
    mesmo mapa — reserva nova entra em todos de uma vez)."""
    chamadores = {
        "groq": lambda t, c, m, timeout=TIMEOUT_NUVEM:
            chamar_groq(t, c, m, timeout=timeout),
        "gemini": lambda t, c, m, timeout=TIMEOUT_NUVEM:
            chamar_gemini(t, c, m, timeout=timeout),
        "ollama": lambda t, c, m,
            timeout=TIMEOUT_GERACAO_OLLAMA:
            chamar_ollama_local(t, m,
                                timeout_geracao=timeout),
    }
    if _reservas is not None:
        for provedor in RESERVAS:
            chamadores[provedor] = _reservas.chamador(provedor)
    return chamadores


def chamar_com_failover(prompt, ordem, chamadores,
                        ao_tentar=None):
    """Compatibilidade: mesmo failover, devolvendo
    (texto, provedor_que_respondeu) e a sentinela
    RESPOSTA_CEREBRO_TRAVADO se todos falharem (o Modo Vivo
    compara com ela). A Conversa usa a versao detalhada."""
    texto, usado, _falhas = chamar_com_failover_detalhado(
        prompt, ordem, chamadores, ao_tentar=ao_tentar)
    if texto is None:
        ultimo = ordem[-1][0] if ordem else None
        return RESPOSTA_CEREBRO_TRAVADO, ultimo
    return texto, usado


def _vivos_paralelo(ordem, estado_pasta=None):
    """Ordem sem morto: chave recusada/modelo que
    nao serviu/limite nao entra em paralelo nem pra
    votar. v7.27.6: lento/timeout em descanso ENTRA
    — lento nao e morto, e no paralelo quem demora
    nao segura os outros (era a causa do paralelo
    nunca sincronizar: pool < 2 e ele nem tentava)."""
    vivos = []
    for item in ordem or []:
        if _failover is not None:
            try:
                cd = _failover.em_cooldown(
                    item[0], pasta=estado_pasta)
                if cd and cd.get("motivo") not in (
                        "lento", "timeout"):
                    continue
            except Exception:
                pass
        vivos.append(item)
    return vivos


def chamar_cerebros_paralelos(prompt, ordem, chamadores,
                              decisao=None, pergunta=None,
                              prompts=None, ao_tentar=None,
                              orcamento_s=None,
                              estado_pasta=None):
    """v7.17.8: cerebros juntos quando ajuda.
    Devolve (texto, usado, falhas, plano) ou None
    quando paralelo nao vale (simples, sensivel,
    menos de 2 vivos) — ai a escada de sempre
    decide. Plano traz modo/motivo/papeis/selo."""
    if _paralelos is None:
        return None
    if _modo_offline() or (decisao or {}).get(
            "offline"):
        return None
    vivos = _vivos_paralelo(ordem, estado_pasta)
    plano = _paralelos.planejar(
        pergunta or prompt, decisao,
        [item[0] for item in vivos])
    if not plano:
        return None
    from concurrent.futures import (
        ThreadPoolExecutor, as_completed)
    orcamento = ORCAMENTO_CEREBRO_S \
        if orcamento_s is None else float(orcamento_s)
    # Codigo: Nemotron e reserva, nao autor; entra
    # so como revisor se nao houver outro.
    pool = list(vivos)
    if (decisao or {}).get("reserva_codigo"):
        pool = sorted(pool, key=lambda i: 1
                      if i[0] == "nvidia" else 0)
    pool = pool[:int(plano.get("limite") or 3)]
    # Selo confessa quem ficou fora (morto/
    # descansando): nao votou nem revisou.
    _fora = [NOMES_PROVEDOR.get(i[0], i[0])
             for i in (ordem or [])
             if i[0] not in [v[0] for v in vivos]]
    if _fora:
        plano["motivo"] += (" · fora: "
                            + ", ".join(_fora))
    falhas = []
    papeis = []

    def _chamar(item, texto_prompt, papel):
        provedor, chave, modelo = item
        chamar = (chamadores or {}).get(provedor)
        inicio = time.time()
        if chamar is None:
            return (provedor, papel, None,
                    {"provedor": provedor,
                     "motivo": "erro", "duracao": 0.0})
        excecao = None
        try:
            texto = _chamar_com_timeout(
                chamar, texto_prompt, chave, modelo,
                max(1.0, orcamento))
        except Exception as exc:
            texto, excecao = "", exc
        duracao = time.time() - inicio
        ok = excecao is None and \
            not eh_erro_cerebro(texto)
        motivo = None if ok else classificar_falha(
            provedor, texto, excecao)
        if ao_tentar is not None:
            try:
                ao_tentar(provedor, ok, duracao, motivo)
            except Exception:
                pass
        if _failover is not None:
            try:
                _failover.registrar_tentativa(
                    provedor, ok, motivo=motivo,
                    pasta=estado_pasta,
                    duracao_s=duracao)
            except Exception:
                pass
        if ok:
            return (provedor, papel,
                    str(texto).strip(), None)
        return (provedor, papel, None,
                {"provedor": provedor,
                 "motivo": motivo,
                 "duracao": duracao})

    def _prompt(item, extra=""):
        base = (prompts or {}).get(item[0], prompt)
        # v7.18.0: mesmo personagem em todo cerebro
        # do paralelo (base ja traz persona; trecho
        # curto reforca humor sem xingar).
        if _pv is not None and \
                _pv.TRECHO_PERSONA_VIVA_CURTO not in str(base):
            extra = ((extra + " ") if extra else "") + \
                _pv.TRECHO_PERSONA_VIVA_CURTO
        return (extra + "\n\n" + str(base)) if extra \
            else base

    def _nome(prov):
        return NOMES_PROVEDOR.get(prov, prov)

    modo = plano["modo"]
    if modo == "divisao":
        partes = plano["partes"]
        tarefas = []
        for i, parte in enumerate(partes):
            item = pool[i % len(pool)]
            tarefas.append((item, _prompt(
                item,
                "Responda SO esta parte do pedido, "
                "em portugues, direto: " + parte),
                "fez a parte %d" % (i + 1)))
        resultados = {}
        with ThreadPoolExecutor(
                max_workers=len(tarefas)) as ex:
            futuros = {ex.submit(_chamar, *t): i
                       for i, t in enumerate(tarefas)}
            for fut in as_completed(
                    futuros, timeout=orcamento + 5):
                i = futuros[fut]
                prov, papel, texto, falha = fut.result()
                if falha:
                    falhas.append(falha)
                else:
                    resultados[i] = texto
                    papeis.append((_nome(prov), papel))
        if not resultados:
            return None, None, falhas, plano
        texto = "\n\n".join(
            resultados[i] for i in sorted(resultados))
        if len(resultados) < len(partes):
            texto += ("\n\n(Uma parte falhou, "
                      "Senhor — entreguei o resto.)")
        plano["papeis"] = papeis
        plano["selo"] = _paralelos.selo_paralelo(
            papeis, plano["motivo"])
        return texto, pool[0][0], falhas, plano
    if modo == "votacao":
        tarefas = [(item, _prompt(
            item,
            "Responda o fato direto, curto, com o "
            "numero/nome principal logo no comeco."),
            "votou") for item in pool]
        votos = []
        with ThreadPoolExecutor(
                max_workers=len(tarefas)) as ex:
            for fut in as_completed(
                    [ex.submit(_chamar, *t)
                     for t in tarefas],
                    timeout=orcamento + 5):
                prov, papel, texto, falha = fut.result()
                if falha:
                    falhas.append(falha)
                else:
                    votos.append((prov, texto))
                    papeis.append((_nome(prov), papel))
        if not votos:
            return None, None, falhas, plano
        contagem = {}
        for prov, texto in votos:
            chave = _paralelos.chave_voto(texto)
            contagem.setdefault(chave, []).append(
                (prov, texto))
        vencedores = max(contagem.values(), key=len)
        prov, texto = vencedores[0]
        if len(vencedores) == 1 and len(votos) > 1:
            texto += ("\n\n(Os cérebros divergiram, "
                      "Senhor — mostrei a primeira "
                      "resposta; vale conferir.)")
            plano["motivo"] = ("fato sem maioria: "
                               "divergência confessada")
        plano["papeis"] = papeis
        plano["selo"] = _paralelos.selo_paralelo(
            papeis, plano["motivo"])
        return texto, prov, falhas, plano
    if modo == "corrida":
        # Rapido x profundo: primeira resposta BOA
        # ganha; resposta rala espera o outro.
        tarefas = [(item, _prompt(
            item, "Responda direto e curto."
            if i == 0 else
            "Responda completo e bem pensado."),
            "correu (rápido)" if i == 0
            else "correu (profundo)")
            for i, item in enumerate(pool)]
        ex = ThreadPoolExecutor(
            max_workers=len(tarefas))
        futuros = [ex.submit(_chamar, *t)
                   for t in tarefas]
        escolhido = None
        try:
            for fut in as_completed(
                    futuros, timeout=orcamento + 5):
                prov, papel, texto, falha = fut.result()
                if falha:
                    falhas.append(falha)
                    continue
                papeis.append((_nome(prov), papel))
                if len(texto) >= 40 or escolhido:
                    escolhido = (prov, texto)
                    break
                escolhido = (prov, texto)
        finally:
            ex.shutdown(wait=False)
        if not escolhido:
            return None, None, falhas, plano
        plano["papeis"] = papeis
        plano["selo"] = _paralelos.selo_paralelo(
            papeis, plano["motivo"])
        return escolhido[1], escolhido[0], falhas, plano
    # revisao: autor escreve, segundo cerebro revisa
    autor, revisor = pool[0], pool[1]
    prov, _papel, texto, falha = _chamar(
        autor, _prompt(autor), "escreveu")
    if falha:
        falhas.append(falha)
        autor, revisor = pool[1], pool[0]
        prov, _papel, texto, falha = _chamar(
            autor, _prompt(autor), "escreveu")
        if falha:
            falhas.append(falha)
            return None, None, falhas, plano
    papeis.append((_nome(autor[0]), "escreveu"))
    pedido_revisao = (
        "Revise a resposta abaixo pro pedido do "
        "Senhor. Se estiver certa e completa, "
        "responda so APROVADO, sem underscore "
        "nem ingles. Se tiver erro ou "
        "falta, devolva a resposta final corrigida "
        "inteira, em portugues, chamando ele de "
        "Senhor, curto e natural, humor leve se "
        "couber e sem xingar ninguem; assunto serio "
        "sem piada.\n\nPEDIDO:\n" + str(pergunta or "")
        + "\n\nRESPOSTA:\n" + texto)
    # Todos os outros vivos revisam juntos;
    # maioria APROVADO mantem o autor, senao
    # vale a primeira correcao.
    revisores = [i for i in pool
                 if i[0] != autor[0]] or [revisor]
    revisoes = []
    with ThreadPoolExecutor(
            max_workers=len(revisores)) as ex:
        futuros = {ex.submit(
            _chamar, item, pedido_revisao,
            "revisou"): i
            for i, item in enumerate(revisores)}
        achados = {}
        for fut in as_completed(
                futuros, timeout=orcamento + 5):
            prov_r, _p, revisao, falha_r = \
                fut.result()
            if falha_r:
                falhas.append(falha_r)
            else:
                papeis.append(
                    (_nome(prov_r), "revisou"))
                achados[futuros[fut]] = revisao
        revisoes = [achados[i]
                    for i in sorted(achados)]
    if not revisoes:
        plano["motivo"] += \
            " (revisor falhou, valeu o autor)"
    else:
        # Treino 23/12: revisor respondeu
        # "_APPROVADO" (ingles, com underscore),
        # nao casou com "APROVADO" exato e o
        # token virou "correcao", apagando o
        # codigo do autor. Token de aprovacao
        # em qualquer grafia e aprovacao, e
        # correcao de uma palavra so nunca
        # substitui a resposta do autor.
        def _eh_aprovacao(r):
            t = re.sub(r"[^A-Z]", "",
                       str(r or "").upper())
            return t in ("APROVADO", "APROVADA",
                         "APPROVED", "OK",
                         "CORRETO", "CERTA",
                         "CERTO")
        def _correcao_util(r):
            t = str(r or "").strip()
            t = re.sub(
                r"^[_\s]*(APROVADO|APPROVED)"
                r"[_\s:.-]*", "", t,
                flags=re.I).strip()
            if len(t.split()) < 2:
                return ""
            return t
        aprovados = [r for r in revisoes
                     if _eh_aprovacao(r)]
        correcoes = [c for c in
                     (_correcao_util(r)
                      for r in revisoes)
                     if c and not _eh_aprovacao(c)]
        if correcoes and len(aprovados) * 2 \
                <= len(revisoes):
            texto = correcoes[0]
    plano["papeis"] = papeis
    plano["selo"] = _paralelos.selo_paralelo(
        papeis, plano["motivo"])
    return texto, autor[0], falhas, plano


# ------------------------------------------------------------------
# Diagnostico dos cerebros (v6.7.3)
# ------------------------------------------------------------------
def _chave_e_modelo(janela, provedor):
    if provedor == "groq":
        cfg = carregar_groq_config()
        chave = getattr(janela, "chave_groq", "") \
            or cfg.get("chave", "")
        modelo = getattr(janela, "modelo_groq", "") \
            or cfg.get("modelo") or MODELO_PADRAO_GROQ
        return chave, modelo
    if provedor == "gemini":
        cfg = carregar_gemini_config()
        chave = getattr(janela, "chave_gemini", "") \
            or cfg.get("chave", "")
        modelo = getattr(janela, "modelo_gemini", "") \
            or cfg.get("modelo") or MODELO_PADRAO_GEMINI
        try:
            import cerebros_eficientes as _ef_mg3
            modelo = _ef_mg3.modelo_corrigido(
                "gemini", modelo)
        except Exception:
            pass
        return chave, modelo
    if provedor in RESERVAS:
        cfg = _cfg_reserva(provedor)
        return cfg.get("chave") or "", cfg.get("modelo") or ""
    return "", getattr(janela, "modelo_ativo", "") \
        or MODELO_LOCAL_PADRAO


def _texto_ultima(provedor):
    if ultima_resposta is None:
        return ""
    try:
        ultima = ultima_resposta(provedor)
    except Exception:
        ultima = None
    if not ultima:
        return " Ainda sem resposta registrada."
    segundos = ("%.1f" % float(ultima.get("segundos") or 0)) \
        .replace(".", ",")
    return " Última resposta: %s s, %s." % (
        segundos, "deu certo" if ultima.get("ok") else "falhou")


def diagnosticar_cerebros(janela, testar=False,
                          chamadores_teste=None,
                          ollama_tags_url=None,
                          ollama_gerar_url=None):
    """Status claro de cada cerebro, em portugues simples.

    Sem testar: presenca de chave + Ollama rodando/modelo
    (consulta local rapida). Com testar=True: chama cada
    cerebro utilizavel com um pedido minusculo ("responda so:
    ok") e mede o tempo — e o botao "Testar cerebros".
    chamadores_teste injeta cerebros falsos no teste.

    Devolve {provedor: {estado, utilizavel, saudavel, modelo,
    texto, tempo_teste}, "algum_utilizavel": bool,
    "resumo": str}. Chave nenhuma aparece no resultado."""
    diag = {}
    sites = {"groq": "console.groq.com",
             "gemini": "aistudio.google.com",
             "nvidia": "build.nvidia.com",
             "openrouter": "openrouter.ai/keys",
             "grok": "console.x.ai"}
    for provedor in ("groq", "gemini", "nvidia",
                     "openrouter", "grok"):
        chave, modelo = _chave_e_modelo(janela, provedor)
        nome = NOMES_PROVEDOR[provedor]
        item = {"provedor": provedor, "nome": nome,
                "modelo": modelo, "tempo_teste": None,
                "ultima_texto": _texto_ultima(provedor)}
        if provedor == "grok" and chave and not (
                _cfg_reserva("grok").get(
                    "credito_gratis_confirmado")):
            item.update(
                estado="trava_gratis", utilizavel=False,
                saudavel=False, saude="trava_gratis",
                texto=("Grok (xAI, só grátis): chave "
                       "salva, mas trava só-grátis "
                       "ligada — só uso se o Senhor "
                       "confirmar crédito grátis/"
                       "promocional e fatura em US$ 0 "
                       "em console.x.ai."))
        elif not chave:
            item.update(
                estado="sem_chave", utilizavel=False,
                saudavel=False, saude="sem_chave",
                texto=(("Grok (xAI, só grátis): sem "
                        "chave — API não tem grátis "
                        "garantido; só entra se houver "
                        "crédito grátis/promocional em "
                        "console.x.ai e fatura em US$ 0.")
                       if provedor == "grok" else
                       ("%s: sem chave — cria grátis em %s e "
                        "cola aqui na Conversa que eu "
                        "guardo mascarada e testo na hora."
                        % (nome, sites[provedor]))))
        elif not testar:
            item.update(
                estado="chave_salva", utilizavel=True,
                saudavel=True, saude="nao_testado",
                texto=("%s: chave salva (modelo %s), ainda não "
                       "testada — aperta Testar cérebros."
                       % (nome, modelo)))
        else:
            chamar = (chamadores_teste or {}).get(provedor)
            if chamar is None:
                if provedor == "groq":
                    chamar = lambda t, c, m, timeout=TIMEOUT_TESTE_NUVEM: \
                        chamar_groq(t, c, m, timeout=timeout)
                elif provedor == "gemini":
                    chamar = lambda t, c, m, timeout=TIMEOUT_TESTE_NUVEM: \
                        chamar_gemini(t, c, m, timeout=timeout)
                elif _reservas is not None:
                    chamar = _reservas.chamador(provedor)
                else:
                    chamar = lambda t, c, m, timeout=TIMEOUT_TESTE_NUVEM: \
                        "Erro reserva: modulo nao carregou."
            inicio = time.time()
            excecao = None
            try:
                resposta = _chamar_com_timeout(
                    chamar, "Responda só com a palavra: ok",
                    chave, modelo, TIMEOUT_TESTE_NUVEM)
            except Exception as exc:
                resposta, excecao = "", exc
            duracao = time.time() - inicio
            item["tempo_teste"] = duracao
            if excecao is None and not eh_erro_cerebro(resposta):
                # v7.17.5: saude registrada — vivo sai
                # do descanso na hora.
                if _failover is not None:
                    try:
                        _failover.registrar_tentativa(
                            provedor, True)
                    except Exception:
                        pass
                item.update(
                    estado="ok", utilizavel=True, saudavel=True,
                    saude="vivo",
                    texto=("%s: chave ok, respondeu em %s s "
                           "(modelo %s)."
                           % (nome,
                              ("%.1f" % duracao).replace(".", ","),
                              modelo)))
            else:
                motivo = classificar_falha(provedor, resposta,
                                           excecao)
                explicacao = {
                    "chave_invalida": "a chave não foi aceita; "
                                      "cria uma nova e cola aqui "
                                      "na Conversa que eu guardo "
                                      "mascarada e testo na hora",
                    "limite": "limite grátis atingido por agora; "
                              "espera um pouco",
                    "sem_internet": "sem internet ou serviço "
                                    "fora do ar agora",
                    # v7.9.4: causa real, sem generico
                    "dns": "o DNS não resolveu o "
                           "domínio do provedor (não "
                           "afirmo sem internet)",
                    "sem_rota": "sem rota de rede "
                                "(rede local fora?)",
                    "recusado": "o provedor recusou "
                                "a conexão",
                    "ssl": "falha de certificado/SSL",
                    "caiu": "o provedor respondeu "
                            "erro de servidor",
                    "lento": "demorou demais pra responder",
                    "modelo_invalido": "o modelo escolhido não "
                                       "serviu; troca o modelo",
                    "vazio": "respondeu vazio",
                }.get(motivo, "deu erro no teste")
                # v7.17.5: morto marcado no estado
                # (cooldown), config/chave/modelo
                # GUARDADOS — nada apagado, so nao
                # martela ate key nova ou novo
                # diagnostico explicito.
                if _failover is not None:
                    try:
                        _failover.registrar_tentativa(
                            provedor, False,
                            motivo=motivo)
                    except Exception:
                        pass
                item.update(
                    estado="erro", motivo=motivo,
                    utilizavel=motivo not in (
                        "chave_invalida",
                        "modelo_invalido"),
                    saudavel=False, saude="morto",
                    config_mantida=True,
                    texto=("%s: erro — %s. Marquei "
                           "como morto por agora; sua "
                           "configuração ficou guardada."
                           % (nome, explicacao)))
        item["texto"] += item["ultima_texto"]
        diag[provedor] = item

    _chave, modelo_local = _chave_e_modelo(janela, "ollama")
    rodando, instalados, _motivo = listar_modelos_ollama(
        url=ollama_tags_url)
    # Automatico local (v7.2.6): se o modelo da janela
    # nao esta baixado mas outro do catalogo esta, usa o
    # instalado (recomendado/meio/leve conforme RAM) em
    # vez de declarar sem modelo.
    if rodando and instalados:
        # v7.27.7: diagnostico testa o modelo que a
        # CONVERSA usa (leve instalado), nao o maior
        # que cabe — testar o 3b lento marcava o
        # local morto e jogava ele em descanso mesmo
        # com o leve pronto pra conversar.
        try:
            modelo_local, _motivo_leve = \
                modelo_local_conversa(
                    modelo_local, instalados)
        except Exception:
            pass
    item = {"provedor": "ollama", "nome": NOMES_PROVEDOR["ollama"],
            "modelo": modelo_local, "tempo_teste": None,
            "instalados": instalados,
            "ultima_texto": _texto_ultima("ollama")}
    if not rodando:
        item.update(
            estado="parado", utilizavel=False, saudavel=False,
            saude="morto", config_mantida=True,
            texto=("Ollama (no seu PC): parado. Liga ele e "
                   "baixa o modelo leve: %s."
                   % comando_baixar_modelo(modelo_local)))
    elif not modelo_ollama_instalado(modelo_local, instalados):
        item.update(
            estado="sem_modelo", utilizavel=False,
            saudavel=False, saude="morto",
            config_mantida=True,
            texto=("Ollama (no seu PC): rodando, mas o modelo "
                   "%s não tá baixado. Baixa com: %s."
                   % (modelo_local,
                      comando_baixar_modelo(modelo_local))))
    elif not testar:
        item.update(
            estado="pronto", utilizavel=True, saudavel=True,
            saude="nao_testado",
            texto=("Ollama (no seu PC): rodando, modelo %s "
                   "instalado. Aperta Testar cérebros pra medir "
                   "o tempo." % modelo_local))
    else:
        chamar = (chamadores_teste or {}).get("ollama")
        if chamar is None:
            chamar = lambda t, c, m, timeout=TIMEOUT_OLLAMA_COM_RESERVA: \
                chamar_ollama_local(
                    t, m, url=ollama_gerar_url,
                    timeout_geracao=timeout, num_predict=8)
        inicio = time.time()
        excecao = None
        try:
            resposta = _chamar_com_timeout(
                chamar, "Responda só com a palavra: ok", "",
                modelo_local, TIMEOUT_OLLAMA_COM_RESERVA)
        except Exception as exc:
            resposta, excecao = "", exc
        duracao = time.time() - inicio
        item["tempo_teste"] = duracao
        if excecao is None and not eh_erro_cerebro(resposta):
            if _failover is not None:
                try:
                    _failover.registrar_tentativa(
                        "ollama", True)
                except Exception:
                    pass
            item.update(
                estado="ok", utilizavel=True, saudavel=True,
                saude="vivo",
                texto=("Ollama (no seu PC): rodando, modelo %s "
                       "respondeu em %s s."
                       % (modelo_local,
                          ("%.1f" % duracao).replace(".", ","))))
        else:
            motivo = classificar_falha("ollama", resposta,
                                       excecao)
            if _failover is not None:
                try:
                    _failover.registrar_tentativa(
                        "ollama", False, motivo=motivo)
                except Exception:
                    pass
            item.update(
                estado="erro", motivo=motivo, utilizavel=True,
                saudavel=False, saude="morto",
                config_mantida=True,
                texto=("Ollama (no seu PC): rodando com o "
                       "modelo %s, mas o teste falhou (%s). "
                       "No seu PC ele pode demorar; a chave "
                       "grátis do Groq responde bem mais rápido."
                       % (modelo_local,
                          "lento demais" if motivo == "lento"
                          else "erro no teste")))
    # v7.9.4: modelo leve JA instalado sugerido
    # quando o teste demorou (descobre antes).
    try:
        import diagnostico_cerebros as _diag_ol
        _leve = _diag_ol.sugerir_modelo_leve(
            modelo_local, instalados,
            item.get("tempo_teste"))
        if _leve:
            item["texto"] += (
                " Tem modelo leve já instalado: %s "
                "— testa ele, bem mais rápido "
                "nesse PC." % _leve)
            item["modelo_leve"] = _leve
    except Exception:
        pass
    item["texto"] += item["ultima_texto"]
    diag["ollama"] = item
    # v7.9.2: limite/custo honestos + contagem
    # local por provedor (failover_leve). Sem info
    # do provedor: 'nao informado', nunca inventado.
    if _failover is not None:
        try:
            estado_fo = _failover.carregar_estado()
            descansando_fo = _failover.cooldowns()
            for provedor_fo in ORDEM_FIXA:
                item_fo = diag.get(provedor_fo)
                if not isinstance(item_fo, dict):
                    continue
                salvo = (estado_fo.get("provedores")
                         or {}).get(provedor_fo) or {}
                limite_fo, custo_fo = \
                    _failover.texto_limite_custo(
                        provedor_fo, salvo)
                item_fo["limite_texto"] = limite_fo
                item_fo["custo_texto"] = custo_fo
                item_fo["chamadas_dia"] = int(
                    salvo.get("chamadas_dia") or 0)
                item_fo["falhas_dia"] = int(
                    salvo.get("falhas_dia") or 0)
                item_fo["cooldown"] = \
                    descansando_fo.get(provedor_fo)
                if item_fo["cooldown"] and \
                        item_fo.get("saude") not in (
                            "morto", "vivo"):
                    item_fo["saude"] = "descansando"
            diag["linhas_limites"] = \
                _failover.linhas_limites()
            diag["ultimo_selo"] = _failover.ultimo_selo()
        except Exception:
            pass

    modo = getattr(janela, "modo_cerebro", "auto") or "auto"
    if modo == "local":
        utilizaveis = [diag["ollama"]] \
            if diag["ollama"]["utilizavel"] else []
    else:
        utilizaveis = [diag[p] for p in ORDEM_FIXA
                       if diag[p]["utilizavel"]]
    # Reserva de codigo (Nemotron): vaga rotulada no
    # diagnostico e colada no texto da NVIDIA, pra
    # tela/status mostrarem configurado ou a
    # confissao de sem chave (sem fingir resposta).
    diag["reserva_codigo"] = status_reserva_codigo()
    if diag.get("nvidia") is not None:
        diag["nvidia"]["reserva_codigo"] = \
            diag["reserva_codigo"]
        diag["nvidia"]["texto"] += \
            " " + diag["reserva_codigo"]["texto"]
    diag["algum_utilizavel"] = bool(utilizaveis)
    if utilizaveis:
        diag["resumo"] = ("Cérebro utilizável: %s."
                          % ", ".join(u["nome"]
                                      for u in utilizaveis))
    else:
        diag["resumo"] = ("Nenhum cérebro utilizável agora — "
                          "segue o passo a passo aqui embaixo "
                          "que eu acordo de verdade.")
    return diag


def ordem_utilizavel(janela, diagnostico=None):
    """(ordem, falhas_previas, diagnostico): a ordem de
    tentativa ja sem quem o diagnostico sabe que nao vai
    responder (Ollama parado/sem modelo, nuvem sem chave) —
    failover rapido, sem esperar timeout a toa."""
    diag = diagnostico or diagnosticar_cerebros(janela)
    # v7.17.5: morto marcado (chave recusada/modelo
    # que nao serviu, em cooldown) sai da ordem sem
    # rede nem espera — config guardada, volta com
    # key nova ou diagnostico explicito ok.
    mortos = {}
    if _failover is not None:
        try:
            for _prov, _cd in (_failover.cooldowns()
                               or {}).items():
                if _cd.get("motivo") in (
                        "chave_invalida",
                        "modelo_invalido"):
                    mortos[_prov] = _cd
        except Exception:
            mortos = {}
    ordem, falhas = [], []
    for provedor, chave, modelo in ordem_provedores(janela):
        if provedor == "ollama":
            modelo_diag = (diag.get("ollama") or {}).get(
                "modelo")
            if modelo_diag:
                modelo = modelo_diag
        item = diag.get(provedor) or {}
        if provedor in mortos:
            falhas.append({
                "provedor": provedor,
                "motivo": mortos[provedor].get(
                    "motivo") or "chave_invalida",
                "duracao": 0.0, "previa": True,
                "descansando": True,
                "ate": mortos[provedor].get("ate") or 0})
        elif item.get("utilizavel"):
            ordem.append((provedor, chave, modelo))
        else:
            motivo = {"sem_chave": "sem_chave",
                      "parado": "ollama_parado",
                      "sem_modelo": "sem_modelo"}.get(
                          item.get("estado"), "erro")
            falhas.append({"provedor": provedor,
                           "motivo": motivo, "duracao": 0.0,
                           "previa": True})
    return ordem, falhas, diag


def _buscar_lembrancas_simples(pergunta, limite=5):
    # APOSENTADO na v6.7.6: era a busca duplicada por
    # palavra-chave (substring, sem acento tratado, sem
    # relacoes) que divergia do grafo. Mantido so o nome, pra
    # quem ainda chama: delega pra busca unica de memoria.py.
    try:
        from memoria import buscar_contexto
        return buscar_contexto(pergunta, limite=limite)
    except Exception:
        return []


def contexto_grafo_para_pergunta(pergunta,
                                orcamento=None):
    """Contexto de memoria pra pergunta do chat (v6.7.6).

    Duas camadas, com orcamento: o bloco core curto (fixadas/
    manuais/importantes, sempre vale) + as lembrancas relevantes
    pra pergunta pela busca unica (BM25 + entidade exata +
    vizinho no grafo + importancia + recencia), cada uma com as
    relacoes do no ("Yasmin -- filha de --> Carlos"). E assim
    que "filha" traz a Yasmin mesmo sem a palavra no detalhe.
    Devolve "" quando nao ha nada. Nunca levanta excecao.
    """
    try:
        from memoria import buscar_contexto, contexto_core
        partes = []
        core = contexto_core()
        if core:
            partes.append(core)
        if (pergunta or "").strip():
            relacionadas = buscar_contexto(
                pergunta, limite=8,
                orcamento=int(orcamento or 1100))
            linhas = []
            for item in relacionadas or []:
                titulo = str(item.get("titulo", "") or "").strip()
                nota = str(item.get("nota", "") or "").strip()
                detalhe = str(item.get("detalhe", "") or "").strip()
                if not titulo:
                    continue
                texto = nota or detalhe
                if len(texto) > 120:
                    texto = texto[:120] + "..."
                linha = f"- {titulo}: {texto}" if texto \
                    and texto != titulo else f"- {titulo}"
                relacoes = item.get("relacoes") or []
                if relacoes:
                    linha += " (" + "; ".join(relacoes[:3]) + ")"
                linhas.append(linha)
            if linhas:
                partes.append("Lembranças relacionadas:\n"
                              + "\n".join(linhas))
        return "\n".join(partes)
    except Exception:
        return ""


class _FonteMiniGrafo(QWidget):
    # Dono pequeno do CanvasGrafo para a tela do Cerebro: carrega as
    # mesmas lembrancas da memoria e oferece os atributos que o canvas
    # espera do pai (nos, conexoes e _visivel). Os nos sao reposicionados
    # quando a largura muda, para caber nos 220 px de altura.
    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.termo_busca = ""
        self._lembrancas = []
        self.nos = []
        self.conexoes = []
        self._carregar_nos()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.canvas = CanvasGrafo(self)
        layout.addWidget(self.canvas)

    def _carregar_nos(self):
        try:
            from memoria import carregar_memoria
            self._lembrancas = (carregar_memoria() or {}).get("lembrancas", []) or []
        except Exception:
            self._lembrancas = []
        self._posicionar_nos()

    def _posicionar_nos(self):
        # v6.7.6: mini-grafo com cor por tipo e relacoes nomeadas
        # (linha com rotulo), igual a tela Memoria; arquivada fora.
        import math
        largura = max(self.width(), 360)
        centro_x = largura // 2
        centro_y = 110
        raio_x = max(80, centro_x - 100)
        raio_y = 65
        try:
            from memoria import eh_entidade_nucleo
        except Exception:
            eh_entidade_nucleo = lambda l: False
        todas = [l for l in self._lembrancas
                 if isinstance(l, dict)
                 and l.get("status", "ativa") == "ativa"]
        nucleo_lem = next(
            (l for l in todas if eh_entidade_nucleo(l)), None)
        self.nos = [
            {"id": 0, "texto": "Núcleo Ultron", "x": centro_x,
             "y": centro_y, "cor": QColor("#22c55e"),
             "tipo": "core",
             "lembranca_id": (nucleo_lem or {}).get("id"),
             "aliases": list((nucleo_lem or {}).get("aliases")
                             or ["núcleo", "ultron"]),
             "relacoes": list((nucleo_lem or {}).get("relacoes")
                              or [])}
        ]
        self.conexoes = []
        ativas = [l for l in todas
                  if not eh_entidade_nucleo(l)]
        total = len(ativas)
        passo = (2 * math.pi) / max(total, 1)
        angulo = 0
        indice_por_id = {}
        if nucleo_lem is not None:
            indice_por_id[nucleo_lem.get("id")] = 0
        cores_tipo = {"pessoa": "#ec4899", "lugar": "#a855f7",
                      "coisa": "#eab308", "fato": "#38bdf8"}
        for indice, lem in enumerate(ativas):
            no_id = indice + 1
            indice_por_id[lem.get("id")] = no_id
            x = centro_x + int(raio_x * math.cos(angulo))
            y = centro_y + int(raio_y * math.sin(angulo))
            angulo += passo
            self.nos.append({
                "id": no_id,
                "texto": lem.get("titulo", ""),
                "detalhe": lem.get("detalhe", ""),
                "nota": lem.get("nota", ""),
                "categoria": lem.get("categoria", ""),
                "tipo_entidade": lem.get("tipo_entidade", "fato"),
                "x": x, "y": y,
                "cor": QColor(cores_tipo.get(
                    lem.get("tipo_entidade", "fato"), "#38bdf8")),
                "tipo": "filho",
            })
        com_relacao = set()
        for lem in todas:
            de = indice_por_id.get(lem.get("id"))
            for rel in lem.get("relacoes") or []:
                if rel.get("status", "ativa") != "ativa":
                    continue
                para = indice_por_id.get(rel.get("para_id"))
                if de is not None and para is not None \
                        and de != para:
                    self.conexoes.append({
                        "de": de, "para": para,
                        "rotulo": rel.get("rotulo", "")})
                    com_relacao.add(de)
                    com_relacao.add(para)
        for no in self.nos[1:]:
            if no["id"] not in com_relacao:
                self.conexoes.append((0, no["id"]))

    def _visivel(self, no):
        return True

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._posicionar_nos()
        if hasattr(self, "canvas"):
            self.canvas.update()


class TelaCerebro(QWidget):
    # Resultado do diagnostico/teste rodando em thread (a tela
    # nunca congela esperando rede/Ollama).
    diagnostico_pronto = pyqtSignal(dict, int)
    # Pagina Local (v7.2.5): resultado de baixar/remover/
    # medir rodando em thread, texto pronto pra tela.
    local_pronto = pyqtSignal(str)

    def __init__(self, parent=None, tamanho_padrao=13, nome_assistente="DUKA"):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.nome_assistente = nome_assistente
        self.janela_principal = parent

        # Garante os atributos que o chat usa, sem quebrar se faltarem.
        if not hasattr(self.janela_principal, "modo_cerebro"):
            self.janela_principal.modo_cerebro = "auto"
        if not hasattr(self.janela_principal, "modelo_ativo"):
            self.janela_principal.modelo_ativo = MODELO_LOCAL_PADRAO
        if not hasattr(self.janela_principal, "cerebro_ativo"):
            self.janela_principal.cerebro_ativo = "ollama"
        cfg_groq = carregar_groq_config()
        cfg_gemini = carregar_gemini_config()
        if not hasattr(self.janela_principal, "chave_groq"):
            self.janela_principal.chave_groq = cfg_groq.get("chave", "")
        if not hasattr(self.janela_principal, "chave_gemini"):
            self.janela_principal.chave_gemini = cfg_gemini.get("chave", "")
        if not hasattr(self.janela_principal, "modelo_groq"):
            self.janela_principal.modelo_groq = cfg_groq.get("modelo") or MODELO_PADRAO_GROQ
        if not hasattr(self.janela_principal, "modelo_gemini"):
            self.janela_principal.modelo_gemini = cfg_gemini.get("modelo") or MODELO_PADRAO_GEMINI

        # Lista de modelos Groq mostrada na tela: comeca com a lista
        # local e pode ser trocada pelo botao "Atualizar" (API da Groq).
        self.modelos_groq_ativos = list(MODELOS_GROQ)
        self.lbl_modelos_nuvem = None
        self.cabecalho_modelos = None
        self.lbl_status_modelos = None
        # Diagnostico (v6.7.3): ultimo resultado + trava de
        # thread. chamadores/urls injetaveis pra teste com
        # cerebro falso, sem rede real.
        self.ultimo_diagnostico = None
        self._diag_rodando = False
        self._diag_geracao = 0
        self.chamadores_teste_diag = None
        self.ollama_tags_url_diag = None
        self.ollama_gerar_url_diag = None
        self.diagnostico_pronto.connect(self._aplicar_diagnostico)
        self._local_rodando = False
        self._local_modelo = MODELO_LOCAL_PADRAO
        self.local_pronto.connect(self._aplicar_local)

        self._construir_layout()

    # ---------- Ollama local ----------

    def _listar_modelos_instalados(self):
        # Pergunta ao Ollama quais modelos ja estao baixados.
        # Se o Ollama estiver desligado, devolve None e deixa
        # tudo clicavel (da pra escolher o modelo pra baixar).
        rodando, instalados, _motivo = listar_modelos_ollama(
            url=getattr(self, "ollama_tags_url_diag", None))
        return set(instalados) if rodando else None

    def _modelo_instalado(self, modelo, instalados):
        if instalados is None:
            return True
        return modelo_ollama_instalado(modelo, instalados)

    def _chamar_ollama(self, prompt, modelo):
        # Ollama local com conexao curta + geracao de 120 s
        # (v6.7.2). Falha vira marcador interno "Erro ..." pro
        # failover; quem mostra na tela troca pela resposta em
        # personagem — erro cru nunca aparece.
        try:
            texto = chamar_ollama_local(prompt, modelo)
            return texto or "Erro local: Ollama respondeu vazio."
        except Exception:
            return "Erro local: nao consegui falar com o Ollama."

    # ---------- Construcao da tela ----------

    # ---------- Compacto, sem rolagem (v5.2) ----------
    # Sem rolagem: o painel tem 840x540 e tudo tem que caber.
    # Por isso o Cerebro virou 2 paginas internas (QStackedWidget) com
    # abas pequenas no topo: "Cerebro" (config) e "Grafo e teste".
    # Botoes compactos: 28 px de altura, fonte 12 px, em grade de 3
    # colunas. Espacamento 6, margens 10, textos curtos.

    def _criar_botao(self, rotulo):
        btn = QPushButton(rotulo)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedHeight(28)
        return btn

    def trocar_pagina(self, indice):
        self.paginas.setCurrentIndex(indice)
        self.atualizar_estilo_botoes()
        if indice == 2:
            # Abrir o Diagnostico ja mostra o estado atual
            # (sem testar a nuvem; thread, sem congelar).
            self.atualizar_diagnostico_async(testar=False)
        if indice == 4:
            self.atualizar_local_async()

    def _construir_layout(self):
        self.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout_externo = QVBoxLayout(self)
        layout_externo.setContentsMargins(10, 10, 10, 10)
        layout_externo.setSpacing(6)

        # --- Abas pequenas no topo: Cerebro | Grafo e teste ---
        linha_abas = QHBoxLayout()
        linha_abas.setSpacing(6)
        self.botoes_pagina = {}
        for rotulo, indice in [("Cérebro", 0), ("Grafo e teste", 1),
                               ("Cérebros", 2),
                               ("Reservas grátis", 3),
                               ("Local", 4)]:
            btn = self._criar_botao(rotulo)
            btn.clicked.connect(lambda checked, i=indice: self.trocar_pagina(i))
            linha_abas.addWidget(btn)
            self.botoes_pagina[indice] = btn
        linha_abas.addStretch()
        layout_externo.addLayout(linha_abas)

        self.paginas = QStackedWidget(self)
        self.paginas.setStyleSheet("background-color: #121316;")
        layout_externo.addWidget(self.paginas, stretch=1)

        self._construir_pagina_cerebro()
        self._construir_pagina_grafo()
        self._construir_pagina_diagnostico()
        self._construir_pagina_reservas()
        self._construir_pagina_local()
        self.paginas.setCurrentIndex(0)

    def _construir_pagina_cerebro(self):
        pagina = QWidget()
        pagina.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        self.paginas.addWidget(pagina)

        lbl_titulo = QLabel("Cérebro")
        lbl_titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 3}px; font-weight: bold;")
        layout.addWidget(lbl_titulo)

        lbl_desc = QLabel(
            f"Você não precisa escolher modelo, Senhor: no Automático eu "
            "decido sozinho (local primeiro; difícil na nuvem grátis; "
            "limite eu troco sem travar) e o selo diz onde rodei."
        )
        lbl_desc.setWordWrap(True)
        lbl_desc.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_desc)

        # A IA e so para conversar: sem ela, o Ultron continua obedecendo.
        lbl_sem_ia = QLabel(
            "Os comandos simples (música, volume, timers, abrir apps) funcionam mesmo sem ela."
        )
        lbl_sem_ia.setWordWrap(True)
        lbl_sem_ia.setStyleSheet(f"color: #a3e635; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_sem_ia)

        self.lbl_modo_atual = QLabel("")
        self.lbl_modo_atual.setWordWrap(True)
        self.lbl_modo_atual.setStyleSheet(f"color: #a3e635; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(self.lbl_modo_atual)

        # O que o Cérebro aprendeu com o uso (números reais do stats).
        self.lbl_aprendizado = QLabel("")
        self.lbl_aprendizado.setWordWrap(True)
        self.lbl_aprendizado.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(self.lbl_aprendizado)
        self._atualizar_lbl_aprendizado()

        # --- 3 modos em grade de 3 colunas ---
        grade_modos = QGridLayout()
        grade_modos.setContentsMargins(0, 0, 0, 0)
        grade_modos.setSpacing(6)
        self.botoes_modo = {}
        for coluna, (rotulo, modo) in enumerate([
            ("Automático (padrão)", "auto"),
            ("Forçar uma IA", "escolha"),
            ("Só no meu PC", "local"),
        ]):
            btn = self._criar_botao(rotulo)
            btn.clicked.connect(lambda checked, m=modo: self.selecionar_modo(m))
            grade_modos.addWidget(btn, 0, coluna)
            self.botoes_modo[modo] = btn
        layout.addLayout(grade_modos)

        # --- Seção "Eu escolho a IA" ---
        self.secao_escolha = QWidget()
        self.secao_escolha.setStyleSheet("background-color: #121316;")
        layout_escolha = QVBoxLayout(self.secao_escolha)
        layout_escolha.setContentsMargins(0, 0, 0, 0)
        layout_escolha.setSpacing(6)

        lbl_escolha = QLabel("Escolhe a IA:")
        lbl_escolha.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout_escolha.addWidget(lbl_escolha)

        grade_provedores = QGridLayout()
        grade_provedores.setContentsMargins(0, 0, 0, 0)
        grade_provedores.setSpacing(6)
        self.botoes_provedor = {}
        for indice, (rotulo, provedor) in enumerate([
            ("Claude", "claude"),
            ("ChatGPT", "chatgpt"),
            ("Gemini", "gemini"),
            ("Groq", "groq"),
        ]):
            btn = self._criar_botao(rotulo)
            btn.clicked.connect(lambda checked, p=provedor: self.selecionar_provedor(p))
            grade_provedores.addWidget(btn, indice // 3, indice % 3)
            self.botoes_provedor[provedor] = btn
        layout_escolha.addLayout(grade_provedores)

        self.lbl_aviso = QLabel("")
        self.lbl_aviso.setWordWrap(True)
        self.lbl_aviso.setStyleSheet(f"color: #fbbf24; font-size: {self.tamanho_atual - 2}px;")
        self.lbl_aviso.setVisible(False)
        layout_escolha.addWidget(self.lbl_aviso)

        # Modelos do provedor escolhido (Gemini ou Groq).
        self.secao_modelos_nuvem = QWidget()
        self.secao_modelos_nuvem.setStyleSheet("background-color: #121316;")
        self.layout_modelos_nuvem = QVBoxLayout(self.secao_modelos_nuvem)
        self.layout_modelos_nuvem.setContentsMargins(0, 0, 0, 0)
        self.layout_modelos_nuvem.setSpacing(6)
        self.grade_modelos_nuvem = QGridLayout()
        self.grade_modelos_nuvem.setContentsMargins(0, 0, 0, 0)
        self.grade_modelos_nuvem.setSpacing(6)
        self.layout_modelos_nuvem.addLayout(self.grade_modelos_nuvem)
        # Aviso do botao "Atualizar": aparece quando a lista nao pode
        # ser atualizada pela API (sem chave ou sem internet).
        self.lbl_status_modelos = QLabel("")
        self.lbl_status_modelos.setWordWrap(True)
        self.lbl_status_modelos.setStyleSheet(
            f"color: #fbbf24; font-size: {self.tamanho_atual - 2}px;"
        )
        self.lbl_status_modelos.setVisible(False)
        self.layout_modelos_nuvem.addWidget(self.lbl_status_modelos)
        layout_escolha.addWidget(self.secao_modelos_nuvem)
        self.botoes_modelo_nuvem = {}
        layout.addWidget(self.secao_escolha)

        # --- Seção "No meu PC" (Ollama) ---
        self.secao_local = QWidget()
        self.secao_local.setStyleSheet("background-color: #121316;")
        layout_local = QVBoxLayout(self.secao_local)
        layout_local.setContentsMargins(0, 0, 0, 0)
        layout_local.setSpacing(6)

        lbl_local = QLabel("Ollama — IA local, no seu PC, sem internet:")
        lbl_local.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout_local.addWidget(lbl_local)

        self.lbl_status_local = QLabel("")
        self.lbl_status_local.setWordWrap(True)
        self.lbl_status_local.setStyleSheet(
            f"color: #fbbf24; font-size: {self.tamanho_atual - 2}px;")
        self.lbl_status_local.setVisible(False)
        layout_local.addWidget(self.lbl_status_local)

        grade_local = QGridLayout()
        grade_local.setContentsMargins(0, 0, 0, 0)
        grade_local.setSpacing(6)
        self.botoes_modelos = {}
        instalados = self._listar_modelos_instalados()
        for indice, (nome_amigavel, id_modelo) in enumerate(MODELOS_OLLAMA):
            esta_instalado = self._modelo_instalado(id_modelo, instalados)
            rotulo = nome_amigavel if esta_instalado else nome_amigavel + " (não instalado)"
            btn = self._criar_botao(rotulo)
            btn.setEnabled(esta_instalado)
            btn.clicked.connect(lambda checked, m=id_modelo: self.selecionar_modelo_local(m))
            grade_local.addWidget(btn, indice // 3, indice % 3)
            self.botoes_modelos[id_modelo] = btn
        layout_local.addLayout(grade_local)
        layout.addWidget(self.secao_local)

        # --- Conectar as IAs grátis ---
        lbl_conectar = QLabel("Conectar as IAs grátis:")
        lbl_conectar.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_conectar)

        self.input_chave = QLineEdit()
        self.input_chave.setEchoMode(QLineEdit.Password)
        self.input_chave.setPlaceholderText("Cole aqui a chave (Groq ou Gemini)")
        self.input_chave.setFixedHeight(28)
        self.input_chave.setStyleSheet(
            f"background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
            f"border-radius: 8px; padding: 4px 8px; font-size: {self.tamanho_atual - 1}px;"
        )
        layout.addWidget(self.input_chave)

        self.lbl_status_groq, self.btn_salvar_groq = self._linha_provedor(
            layout, "Groq",
            self.salvar_chave_groq, self.trocar_chave_groq, self.remover_chave_groq,
        )
        self.lbl_status_gemini, self.btn_salvar_gemini = self._linha_provedor(
            layout, "Gemini",
            self.salvar_chave_gemini, self.trocar_chave_gemini, self.remover_chave_gemini,
        )

        lbl_dica = QLabel(
            "Chaves grátis, sem cartão: Groq em console.groq.com, Gemini em aistudio.google.com. "
            "A chave fica só no seu PC, nunca vai para a memória do Ultron."
        )
        lbl_dica.setWordWrap(True)
        lbl_dica.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(lbl_dica)

        self._mostrar_modelos_nuvem()
        self._aplicar_visibilidade_secoes()
        self._atualizar_status_chaves()
        self.atualizar_estilo_botoes()
        layout.addStretch()

    def _construir_pagina_grafo(self):
        pagina = QWidget()
        pagina.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        self.paginas.addWidget(pagina)

        lbl_grafo_titulo = QLabel("Grafo do conhecimento")
        lbl_grafo_titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 1}px; font-weight: bold;")
        layout.addWidget(lbl_grafo_titulo)

        lbl_grafo_desc = QLabel(
            "O chat usa estas lembranças como contexto da pergunta."
        )
        lbl_grafo_desc.setWordWrap(True)
        lbl_grafo_desc.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_grafo_desc)

        # Mini-grafo: reusa a TelaMemoriaGrafo com mini=True (canvas fixo
        # de 500x220, sem campo de nova lembrança), com tamanho mínimo de
        # 500x220 e fundo escuro #121316. O widget em si é mais alto que
        # 220 px (título + canvas + detalhe), por isso NÃO tem altura fixa:
        # fixar 220 px esmagaria o layout e os filhos transbordariam.
        # Se o parâmetro mini= ainda não existir, usa a tela cheia; se a
        # importação falhar, volta para o _FonteMiniGrafo da v5.1. A tela
        # nunca quebra aqui.
        self.mini_grafo = None
        self.mini_grafo_mini = False
        if TelaMemoriaGrafo is not None:
            try:
                self.mini_grafo = TelaMemoriaGrafo(self, self.tamanho_atual, mini=True)
                self.mini_grafo_mini = True
            except TypeError:
                try:
                    self.mini_grafo = TelaMemoriaGrafo(self, self.tamanho_atual)
                except Exception:
                    self.mini_grafo = None
            except Exception:
                self.mini_grafo = None
        if self.mini_grafo is None and CanvasGrafo is not None:
            try:
                self.mini_grafo = _FonteMiniGrafo(self, self.tamanho_atual)
            except Exception:
                self.mini_grafo = None
        if self.mini_grafo is not None:
            self.mini_grafo.setMinimumSize(500, 220)
            self.mini_grafo.setStyleSheet("background-color: #121316;")
            self.mini_grafo.setAutoFillBackground(True)
            layout.addWidget(self.mini_grafo)

        # --- Testar esta IA ---
        lbl_testar = QLabel("Testar esta IA:")
        lbl_testar.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_testar)

        self.input_teste = QLineEdit()
        self.input_teste.setText("Oi! Me conta uma curiosidade rápida.")
        self.input_teste.setFixedHeight(28)
        self.input_teste.setStyleSheet(
            f"background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
            f"border-radius: 8px; padding: 4px 8px; font-size: {self.tamanho_atual - 1}px;"
        )
        layout.addWidget(self.input_teste)

        btn_testar = self._criar_botao("Testar")
        btn_testar.setFixedWidth(120)
        btn_testar.clicked.connect(self.testar_ia)
        layout.addWidget(btn_testar)

        self.lbl_resultado = QLabel("A resposta do teste aparece aqui, com o tempo que ela levou.")
        self.lbl_resultado.setWordWrap(True)
        self.lbl_resultado.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(self.lbl_resultado)

        layout.addStretch()

    def _construir_pagina_diagnostico(self):
        # Pagina 2 (v6.7.3): estado claro de cada cerebro +
        # botao "Testar cerebros". Sem rolagem, botoes 28 px,
        # cor so em QLabel.
        pagina = QWidget()
        pagina.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(3)
        self.paginas.addWidget(pagina)

        lbl_titulo = QLabel("Cérebros — automático")
        lbl_titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 1}px; "
            "font-weight: bold;")
        layout.addWidget(lbl_titulo)

        lbl_desc = QLabel(
            "Automático: Llama daqui → nuvem grátis, "
            "Nemotron de reserva. Bateu limite/caiu/"
            "chave recusada, pulo pro próximo e o "
            "selo nomeia a troca. Fixar, só se o "
            "Senhor quiser:")
        lbl_desc.setWordWrap(True)
        lbl_desc.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_desc)

        grade_forcar = QGridLayout()
        grade_forcar.setSpacing(4)
        self.botoes_forcar = {}
        for i, (rotulo, alvo) in enumerate([
                ("Automático", "auto"), ("Groq", "groq"),
                ("Gemini", "gemini"), ("NVIDIA", "nvidia"),
                ("OpenRouter", "openrouter"),
                ("Grok só grátis", "grok"),
                ("Local", "ollama")]):
            btn = self._criar_botao(rotulo)
            btn.clicked.connect(
                lambda _c=False, a=alvo:
                self.forcar_cerebro(a))
            grade_forcar.addWidget(btn, i // 3, i % 3)
            self.botoes_forcar[alvo] = btn
        layout.addLayout(grade_forcar)
        # v7.9.1: motores vivos/mortos por sonda real
        # + quem esta em uso/fixado (sem fingir vivo
        # com chave salva sem teste).
        self.lbl_motores_vivos = QLabel(
            "Motores: conferindo... (● vivo só quem "
            "respondeu na sonda; ? não testado = chave "
            "salva sem teste; ○ morto/sem chave)")
        self.lbl_motores_vivos.setWordWrap(True)
        self.lbl_motores_vivos.setStyleSheet(
            f"color: #a3e635; font-size: {max(9, self.tamanho_atual - 4)}px;")
        layout.addWidget(self.lbl_motores_vivos)
        self.lbl_ultima_troca = QLabel("")
        self.lbl_ultima_troca.setWordWrap(True)
        self.lbl_ultima_troca.setStyleSheet(
            f"color: #fbbf24; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(self.lbl_ultima_troca)
        linha_resumo = QHBoxLayout()
        linha_resumo.setSpacing(4)
        self.btn_resumo_nuvem = self._criar_botao(
            "Resumo pra nuvem: desligado")
        self.btn_resumo_nuvem.clicked.connect(
            self._alternar_resumo_nuvem)
        # v7.9.2: sensivel so no local, sem resumo
        # pra nuvem: botao fora da tela (nao engana
        # nem ocupa a pagina sem rolagem).
        self.btn_resumo_nuvem.setVisible(False)
        linha_resumo.addStretch()
        self.lbl_diag = {}
        for provedor in ORDEM_FIXA:
            lbl = QLabel("%s: conferindo..." % NOMES_PROVEDOR[provedor])
            lbl.setWordWrap(True)
            lbl.setStyleSheet(
                f"color: #e4e4e7; font-size: {max(9, self.tamanho_atual - 4)}px;")
            layout.addWidget(lbl)
            self.lbl_diag[provedor] = lbl

        self.lbl_diag_resumo = QLabel("")
        self.lbl_diag_resumo.setWordWrap(True)
        self.lbl_diag_resumo.setStyleSheet(
            f"color: #a3e635; font-size: {self.tamanho_atual - 2}px; "
            "font-weight: bold;")
        layout.addWidget(self.lbl_diag_resumo)
        # v7.9.2: limite/custo so o informado pelo
        # provedor (senao 'nao informado') + contagem
        # local rotulada + cooldown. Sem inventar.
        self.lbl_limites = QLabel(
            "Limites: conferindo... (limite/custo só "
            "o que o provedor informou; contagem é "
            "local daqui)")
        self.lbl_limites.setWordWrap(True)
        self.lbl_limites.setStyleSheet(
            f"color: #a1a1aa; font-size: {max(9, self.tamanho_atual - 4)}px;")
        layout.addWidget(self.lbl_limites)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_testar_cerebros = self._criar_botao(
            "Testar cérebros")
        self.btn_testar_cerebros.clicked.connect(
            self.testar_cerebros)
        linha.addWidget(self.btn_testar_cerebros)
        linha.addStretch()
        layout.addLayout(linha)

        lbl_credito = QLabel(
            "Memória/habilidades no seu PC. Sensível "
            "só no local, nunca em provedor grátis. "
            "Créditos: OpenJarvis, OpenBot e "
            "FreeLLMAPI (MIT), sem código de "
            "terceiros nem serviço separado.")
        lbl_credito.setWordWrap(True)
        lbl_credito.setStyleSheet(
            f"color: #71717a; font-size: {self.tamanho_atual - 3}px;")
        layout.addWidget(lbl_credito)
        layout.addStretch()

    def _construir_pagina_reservas(self):
        # Pagina 3 (v7.1.8): reservas gratuitas compativeis
        # com OpenAI (NVIDIA/OpenRouter). Chave mascarada,
        # modelo por botoes ou campo, dado sensivel nunca vai
        # pra elas (provedor_openai.filtrar_sensivel).
        pagina = QWidget()
        pagina.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        self.paginas.addWidget(pagina)
        lbl_titulo = QLabel("Reservas grátis (NVIDIA / OpenRouter)")
        lbl_titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 1}px; "
            "font-weight: bold;")
        layout.addWidget(lbl_titulo)
        lbl_desc = QLabel(
            "Se Groq/Gemini falharem ou baterem no limite, "
            "eu troco sozinho pra uma reserva dessas e aviso "
            "no Diário. A vaga NVIDIA é a reserva de "
            "código (Nemotron): pedido de código só cai "
            "nela se os anteriores falharem; sem chave, "
            "ela confessa não configurado e não chama "
            "nada. Dado sensível (documento, senha, "
            "cartão, conta, WhatsApp, e-mail, agenda) "
            "nunca vai pra elas — filtro antes de "
            "enviar.")
        lbl_desc.setWordWrap(True)
        lbl_desc.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_desc)
        self.input_chave_reserva = QLineEdit()
        self.input_chave_reserva.setEchoMode(QLineEdit.Password)
        self.input_chave_reserva.setPlaceholderText(
            "Cole aqui a chave (NVIDIA ou OpenRouter)")
        self.input_chave_reserva.setFixedHeight(28)
        self.input_chave_reserva.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; border-radius: 8px; "
            "padding: 4px 8px; font-size: 12px;")
        layout.addWidget(self.input_chave_reserva)
        self.lbl_status_reserva = {}
        self.input_modelo_reserva = {}
        self.botoes_modelo_reserva = {}
        if _reservas is not None:
            for provedor in RESERVAS:
                info = _reservas.PROVEDORES[provedor]
                cfg = _cfg_reserva(provedor)
                linha = QHBoxLayout()
                linha.setSpacing(4)
                lbl = QLabel("%s: %s" % (
                    ("NVIDIA — reserva de código "
                     "(Nemotron)"
                     if provedor == "nvidia"
                     else info["nome"]),
                    "chave salva" if cfg.get("chave")
                    else "não configurado/sem chave "
                         "(%s)" % info["site"]))
                lbl.setStyleSheet(
                    f"font-size: {self.tamanho_atual - 2}px;")
                linha.addWidget(lbl, stretch=1)
                self.lbl_status_reserva[provedor] = lbl
                btn_salvar = self._criar_botao("Salvar chave")
                btn_salvar.clicked.connect(
                    lambda _c=False, p=provedor:
                    self._salvar_chave_reserva(p))
                linha.addWidget(btn_salvar)
                btn_remover = self._criar_botao("Remover")
                btn_remover.clicked.connect(
                    lambda _c=False, p=provedor:
                    self._remover_chave_reserva(p))
                linha.addWidget(btn_remover)
                layout.addLayout(linha)
                grade = QGridLayout()
                grade.setSpacing(4)
                for i, (rotulo, modelo) in enumerate(
                        info["modelos"]):
                    btn = self._criar_botao(rotulo)
                    btn.clicked.connect(
                        lambda _c=False, p=provedor, m=modelo:
                        self._salvar_modelo_reserva(p, m))
                    grade.addWidget(btn, i // 3, i % 3)
                    self.botoes_modelo_reserva[
                        (provedor, modelo)] = btn
                layout.addLayout(grade)
                campo = QLineEdit()
                campo.setPlaceholderText(
                    "Modelo %s (editável)" % info["nome"])
                campo.setText(cfg.get("modelo") or "")
                campo.setFixedHeight(28)
                campo.setStyleSheet(
                    "background-color: #18191d; color: #f4f4f5; "
                    "border: 1px solid #27272a; "
                    "border-radius: 8px; padding: 4px 8px; "
                    "font-size: 12px;")
                campo.editingFinished.connect(
                    lambda p=provedor:
                    self._salvar_modelo_reserva(
                        p, self.input_modelo_reserva[p].text()))
                layout.addWidget(campo)
                self.input_modelo_reserva[provedor] = campo
        layout.addStretch()


    # ---------- Pagina Local (v7.2.5) ----------
    def _construir_pagina_local(self):
        # Cerebro local quantizado: plano com tamanho
        # ANTES do sim, baixar/remover/medir em thread.
        # Nada baixa sem o botao do sim dele.
        pagina = QWidget()
        pagina.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        self.paginas.addWidget(pagina)
        lbl_titulo = QLabel("Cérebro local (no seu PC)")
        lbl_titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 1}px; "
            "font-weight: bold;")
        layout.addWidget(lbl_titulo)
        self.lbl_local_status = QLabel(
            "Conferindo o cérebro local...")
        self.lbl_local_status.setWordWrap(True)
        self.lbl_local_status.setStyleSheet(
            f"color: #e4e4e7; font-size: "
            f"{self.tamanho_atual - 2}px;")
        layout.addWidget(self.lbl_local_status)
        # Escolha do modelo (catalogo fechado, com tamanho).
        grade = QGridLayout()
        grade.setSpacing(4)
        self.botoes_modelo_local = {}
        try:
            import cerebro_local as _cl
            catalogo = list(_cl.CATALOGO_MODELOS.items())
        except Exception:
            catalogo = []
        for i, (modelo, info) in enumerate(catalogo):
            btn = self._criar_botao(
                "%s · %s" % (modelo,
                             _cl.tamanho_texto(modelo)))
            btn.clicked.connect(
                lambda _c=False, m=modelo:
                self._escolher_modelo_local(m))
            grade.addWidget(btn, i // 2, i % 2)
            self.botoes_modelo_local[modelo] = btn
        layout.addLayout(grade)
        self.lbl_local_plano = QLabel("")
        self.lbl_local_plano.setWordWrap(True)
        self.lbl_local_plano.setStyleSheet(
            f"color: #a1a1aa; font-size: "
            f"{self.tamanho_atual - 2}px;")
        layout.addWidget(self.lbl_local_plano)
        linha = QHBoxLayout()
        linha.setSpacing(4)
        self.btn_baixar_local = self._criar_botao(
            "Instalar em um passo (meu sim)")
        self.btn_baixar_local.clicked.connect(
            self._baixar_local)
        linha.addWidget(self.btn_baixar_local)
        self.btn_medir_local = self._criar_botao(
            "Medir velocidade")
        self.btn_medir_local.clicked.connect(
            self._medir_local)
        linha.addWidget(self.btn_medir_local)
        self.btn_remover_local = self._criar_botao(
            "Remover modelo")
        self.btn_remover_local.clicked.connect(
            self._remover_local)
        linha.addWidget(self.btn_remover_local)
        linha.addStretch()
        layout.addLayout(linha)
        lbl_rota = QLabel(
            "Roteamento: pergunta simples, privada ou sem "
            "internet eu respondo aqui dentro; difícil "
            "vai pra nuvem grátis. O selo na Conversa diz "
            "onde rodei. Dado sensível nunca vai pra "
            "cérebro de teste (NVIDIA/OpenRouter) e "
            "senha/chave pra nenhum. Se o modelo ficar "
            "pesado na medição real, reduzo pro leve "
            "sozinho e aviso. Ideia local-primeiro do "
            "OpenJarvis (Stanford), com crédito.")
        lbl_rota.setWordWrap(True)
        lbl_rota.setStyleSheet(
            f"color: #a1a1aa; font-size: "
            f"{self.tamanho_atual - 2}px;")
        layout.addWidget(lbl_rota)
        layout.addStretch()

    def _escolher_modelo_local(self, modelo):
        self._local_modelo = modelo
        self.atualizar_local_async()

    def atualizar_local_async(self):
        if getattr(self, "_local_rodando", False):
            return
        self._local_rodando = True
        modelo = getattr(self, "_local_modelo",
                         MODELO_LOCAL_PADRAO)

        def _rodar():
            try:
                import cerebro_local as _cl
                texto = _cl.status_texto() + "\n\n" + \
                    _cl.plano_instalacao(modelo)
            except Exception:
                texto = ("Tropecei conferindo o cérebro "
                         "local, Senhor — não invento "
                         "estado. Tenta abrir de novo.")
            self.local_pronto.emit(texto)

        threading.Thread(target=_rodar, daemon=True).start()

    def _acao_local_async(self, funcao, aviso):
        if getattr(self, "_local_rodando", False):
            self.lbl_local_status.setText(
                "Já tô cuidando disso, Senhor — um "
                "instante.")
            return
        self._local_rodando = True
        self._local_sincronizar = True
        self.lbl_local_status.setText(aviso)
        modelo = getattr(self, "_local_modelo",
                         MODELO_LOCAL_PADRAO)

        def _rodar():
            try:
                resultado = funcao(modelo)
                texto = resultado.get("mensagem") or \
                    resultado.get("texto") or ""
            except Exception:
                texto = ("Tropecei aqui dentro, Senhor — "
                         "não juro que deu certo. "
                         "Confere e tenta de novo.")
            self.local_pronto.emit(texto)

        threading.Thread(target=_rodar, daemon=True).start()

    def _baixar_local(self):
        # Instalacao em UM passo guiado (v7.2.6): o
        # clique e o sim dele (plano+tamanho ja na tela);
        # instalo o Ollama se faltar, baixo o modelo,
        # confiro e meço — tudo em thread, confessando
        # cada etapa que falhar.
        def _fazer(modelo):
            import cerebro_local as _cl
            deteccao = _cl.detectar_ollama()
            if not deteccao.get("instalado"):
                import instalador as _inst
                resultado = _inst.instalar("ollama")
                if resultado.get("estado") not in (
                        "instalado", "ja_instalado"):
                    return resultado
                deteccao = _cl.detectar_ollama()
            resultado = _cl.baixar_modelo(
                modelo, confirmado=True,
                deteccao=deteccao)
            if resultado.get("ok"):
                medicao = _cl.medir_velocidade(
                    modelo=modelo)
                resultado = dict(resultado)
                resultado["mensagem"] = (
                    resultado.get("mensagem", "")
                    + "\n" + medicao.get("texto", "")
                    + "\nPronto em um passo: o automático "
                      "já usa o local primeiro e troca "
                      "sozinho conforme RAM/pressa.")
            return resultado
        self._acao_local_async(
            _fazer,
            "Instalando em um passo com o seu sim, "
            "Carlos — Ollama (se faltar), modelo e "
            "medição. Pode demorar conforme a "
            "internet; a tela não trava e eu confiro "
            "cada etapa.")

    def _medir_local(self):
        def _fazer(modelo):
            import cerebro_local as _cl
            return _cl.medir_velocidade(modelo=modelo)
        self._acao_local_async(
            _fazer,
            "Medindo de verdade, Senhor — uma pergunta "
            "curta aqui dentro, sem travar a tela.")

    def _remover_local(self):
        # Remover tambem so com o sim: primeiro clique
        # mostra o plano; o segundo confirma.
        if not getattr(self, "_remover_armado", False):
            self._remover_armado = True
            try:
                import cerebro_local as _cl
                resultado = _cl.remover_modelo(
                    self._local_modelo, confirmado=False)
                self.lbl_local_status.setText(
                    resultado["mensagem"]
                    + " Aperta Remover modelo de novo "
                      "pra confirmar.")
            except Exception:
                self._remover_armado = False
            return
        self._remover_armado = False

        def _fazer(modelo):
            import cerebro_local as _cl
            return _cl.remover_modelo(modelo,
                                      confirmado=True)
        self._acao_local_async(
            _fazer, "Removendo e conferindo, Senhor...")

    def _aplicar_local(self, texto):
        self._local_rodando = False
        lbl = getattr(self, "lbl_local_status", None)
        if lbl is not None:
            lbl.setText(str(texto or ""))
        # Modelo escolhido de verdade vira o modelo ativo
        # do chat local (sem apagar a escolha manual dele
        # se o download nao aconteceu: so sincroniza do
        # estado gravado pelo cerebro_local).
        try:
            import cerebro_local as _cl
            estado = _cl.carregar_estado()
            escolhido = estado.get("modelo_escolhido")
            if escolhido and getattr(
                    self, "_local_sincronizar", False):
                self._local_sincronizar = False
                self.janela_principal.modelo_ativo = \
                    escolhido
                self._local_modelo = escolhido
        except Exception:
            pass
        try:
            self.atualizar_estilo_botoes()
        except Exception:
            pass

    def _atualizar_status_reservas(self):
        if _reservas is None:
            return
        for provedor, lbl in getattr(
                self, "lbl_status_reserva", {}).items():
            info = _reservas.PROVEDORES[provedor]
            cfg = _cfg_reserva(provedor)
            rotulo = info["nome"]
            if provedor == "nvidia":
                rotulo = ("NVIDIA — reserva de código "
                          "(Nemotron)")
            lbl.setText("%s: %s (modelo %s)" % (
                rotulo,
                "chave salva" if cfg.get("chave")
                else "não configurado/sem chave (%s); "
                     "cola a chave na Conversa do "
                     "Ultron" % info["site"],
                cfg.get("modelo") or "-"))
            campo = self.input_modelo_reserva.get(provedor)
            if campo is not None and not campo.hasFocus():
                campo.setText(cfg.get("modelo") or "")

    def _salvar_chave_reserva(self, provedor):
        if _reservas is None:
            return
        chave = self.input_chave_reserva.text().strip()
        if not chave:
            self.lbl_status_reserva[provedor].setText(
                "%s: cole a chave antes de salvar."
                % _reservas.PROVEDORES[provedor]["nome"])
            return
        _reservas.salvar_config(provedor, chave=chave)
        self.input_chave_reserva.clear()
        self._atualizar_status_reservas()
        self._apos_mudar_chave()

    def _remover_chave_reserva(self, provedor):
        if _reservas is None:
            return
        _reservas.salvar_config(provedor, chave="")
        self.input_chave_reserva.clear()
        self._atualizar_status_reservas()
        self._apos_mudar_chave()

    def _salvar_modelo_reserva(self, provedor, modelo):
        if _reservas is None or not str(modelo or "").strip():
            return
        _reservas.salvar_config(
            provedor, modelo=str(modelo).strip())
        self._atualizar_status_reservas()


    # ---------- Diagnostico (v6.7.3) ----------

    def _apos_mudar_chave(self):
        # Chave salva/removida: o aviso unico da Conversa pode
        # voltar a valer se ficar sem cerebro, e o diagnostico
        # se atualiza.
        try:
            self.janela_principal._aviso_sem_cerebro_mostrado = False
        except Exception:
            pass
        self.atualizar_diagnostico_async(testar=False)

    def atualizar_diagnostico(self, testar=False):
        """Diagnostico sincrono (teste usa direto; a tela usa
        a versao em thread). Devolve o dict e pinta a pagina."""
        self._diag_geracao += 1
        diag = diagnosticar_cerebros(
            self.janela_principal, testar=testar,
            chamadores_teste=self.chamadores_teste_diag,
            ollama_tags_url=self.ollama_tags_url_diag,
            ollama_gerar_url=self.ollama_gerar_url_diag)
        self._aplicar_diagnostico(diag, self._diag_geracao)
        return diag

    def atualizar_diagnostico_async(self, testar=False):
        if getattr(self, "_diag_rodando", False):
            return
        self._diag_rodando = True
        self._diag_geracao += 1
        geracao = self._diag_geracao
        btn = getattr(self, "btn_testar_cerebros", None)
        if btn is not None and testar:
            btn.setEnabled(False)
            btn.setText("Testando...")
        janela = self.janela_principal
        chamadores = self.chamadores_teste_diag
        tags_url = self.ollama_tags_url_diag
        gerar_url = self.ollama_gerar_url_diag

        def _rodar():
            try:
                diag = diagnosticar_cerebros(
                    janela, testar=testar,
                    chamadores_teste=chamadores,
                    ollama_tags_url=tags_url,
                    ollama_gerar_url=gerar_url)
            except Exception:
                diag = {"algum_utilizavel": False,
                        "resumo": "Não consegui conferir os "
                                  "cérebros agora."}
            self.diagnostico_pronto.emit(diag, geracao)

        threading.Thread(target=_rodar, daemon=True).start()

    def testar_cerebros(self):
        """Botao Testar cerebros: testa um por um, em thread,
        e mostra o resultado em portugues simples."""
        if getattr(self, "lbl_diag_resumo", None) is not None:
            self.lbl_diag_resumo.setText(
                "Testando um por um, aguenta aí...")
        self.atualizar_diagnostico_async(testar=True)

    def _aplicar_diagnostico(self, diag, geracao=None):
        # Resultado de thread velha (ex.: refresh ao abrir a
        # aba) nao sobrescreve um teste mais novo.
        if geracao is not None and geracao != self._diag_geracao:
            return
        self._diag_rodando = False
        self.ultimo_diagnostico = diag
        btn = getattr(self, "btn_testar_cerebros", None)
        if btn is not None:
            btn.setEnabled(True)
            btn.setText("Testar cérebros")
        for provedor, lbl in getattr(self, "lbl_diag", {}).items():
            item = (diag or {}).get(provedor) or {}
            if item.get("texto"):
                # v7.9.1: tela mostra a 1a frase (o
                # texto completo segue no diagnostico);
                # pagina sem rolagem nao pode estourar.
                curto = item["texto"].split(". ")[0]
                curto = curto.split(" e cola aqui")[0]
                curto = curto.split(" e cola em")[0]
                if not curto.endswith("."):
                    curto += "."
                lbl.setText(curto)
                cor = "#a3e635" if item.get("saudavel") else \
                    "#fbbf24" if item.get("utilizavel") else \
                    "#f87171"
                lbl.setStyleSheet(
                    f"color: {cor}; "
                    f"font-size: {max(9, self.tamanho_atual - 4)}px;")
        # Limite/cooldown e ultima troca (v7.2.6)
        try:
            descansando = cooldowns_ativos() \
                if cooldowns_ativos else {}
        except Exception:
            descansando = {}
        for provedor, item_cd in (descansando or {}).items():
            lbl = getattr(self, "lbl_diag", {}).get(provedor)
            if lbl is not None:
                minutos = max(
                    1, int(item_cd.get("restante_s") or 0)
                    // 60)
                lbl.setText(
                    lbl.text()
                    + " No limite/descansando (%s): volto "
                      "em ~%d min; enquanto isso troco "
                      "sozinho." % (
                          item_cd.get("motivo"), minutos))
        lbl_troca = getattr(self, "lbl_ultima_troca", None)
        if lbl_troca is not None and texto_ultima_troca:
            try:
                lbl_troca.setText(texto_ultima_troca(
                    NOMES_PROVEDOR))
            except Exception:
                pass
            # v7.9.1: sem troca registrada, nao ocupa
            # linha na pagina apertada.
            lbl_troca.setVisible(
                bool(lbl_troca.text().strip())
                and "nenhuma ainda" not in
                lbl_troca.text())
        self._atualizar_btn_resumo()
        try:
            import cerebro_trocavel as _ct
            lbl_vivos = getattr(
                self, "lbl_motores_vivos", None)
            if lbl_vivos is not None:
                lbl_vivos.setText(_ct.texto_motores(
                    diag,
                    modo=getattr(self.janela_principal,
                                 "modo_cerebro", "auto"),
                    motor=getattr(self.janela_principal,
                                  "cerebro_ativo",
                                  "ollama"),
                    usado=getattr(self.janela_principal,
                                  "_motor_ultimo_usado",
                                  None)))
        except Exception:
            pass
        lbl_lim = getattr(self, "lbl_limites", None)
        if lbl_lim is not None:
            linhas = (diag or {}).get("linhas_limites")
            if not linhas and _failover is not None:
                try:
                    linhas = _failover.linhas_limites()
                except Exception:
                    linhas = None
            if linhas:
                lbl_lim.setText(
                    "Limites/custo (só o informado; "
                    "contagem local):\n"
                    + "\n".join(linhas))
        resumo = getattr(self, "lbl_diag_resumo", None)
        if resumo is not None and (diag or {}).get("resumo"):
            resumo.setText(diag["resumo"])
            cor = "#a3e635" if diag.get("algum_utilizavel") \
                else "#f87171"
            resumo.setStyleSheet(
                f"color: {cor}; "
                f"font-size: {self.tamanho_atual - 2}px; "
                "font-weight: bold;")

    def showEvent(self, event):
        # A tela abre: recarrega o mini-grafo (lembrancas novas aparecem)
        # e atualiza o rotulo do aprendizado com os numeros mais recentes.
        super().showEvent(event)
        self._atualizar_mini_grafo()
        self._atualizar_lbl_aprendizado()
        self._atualizar_status_chaves()

    def _atualizar_mini_grafo(self):
        grafo = getattr(self, "mini_grafo", None)
        if grafo is None:
            return
        try:
            recarregar = getattr(grafo, "_carregar_nos_memoria", None) or getattr(grafo, "_carregar_nos", None)
            if callable(recarregar):
                recarregar()
        except Exception:
            pass
        try:
            canvas = getattr(grafo, "widget_canvas", None) or getattr(grafo, "canvas", None)
            if canvas is not None:
                canvas.update()
            grafo.update()
        except Exception:
            pass

    def _atualizar_lbl_aprendizado(self):
        lbl = getattr(self, "lbl_aprendizado", None)
        if lbl is None:
            return
        try:
            texto = texto_aprendizado() if texto_aprendizado else None
        except Exception:
            texto = None
        lbl.setText(texto or "Ainda aprendendo — use o chat algumas vezes")

    def _linha_provedor(self, layout_geral, nome, salvar, trocar, remover):
        # Uma linha compacta por provedor: nome, status, Salvar, Trocar e
        # Remover (botoes de 28 px). Sem linha extra de site: os sites ja
        # estao na dica abaixo, para a pagina caber sem rolar.
        linha = QHBoxLayout()
        linha.setSpacing(6)
        lbl_nome = QLabel(f"{nome}:")
        lbl_nome.setStyleSheet(f"font-size: {self.tamanho_atual - 1}px; font-weight: bold;")
        linha.addWidget(lbl_nome)
        lbl_status = QLabel("não conectada")
        lbl_status.setStyleSheet(f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;")
        linha.addWidget(lbl_status)
        linha.addStretch()
        btn_salvar = self._criar_botao("Salvar")
        btn_salvar.clicked.connect(salvar)
        linha.addWidget(btn_salvar)
        btn_trocar = self._criar_botao("Trocar")
        btn_trocar.clicked.connect(trocar)
        linha.addWidget(btn_trocar)
        btn_remover = self._criar_botao("Remover")
        btn_remover.clicked.connect(remover)
        linha.addWidget(btn_remover)
        layout_geral.addLayout(linha)
        return lbl_status, btn_salvar

    # ---------- Modos e provedores ----------

    def _persistir_modo(self):
        # v7.9.1: espelho fora do zip
        # (cerebro_motor_estado.json) alem da memoria.
        try:
            import cerebro_trocavel as _ct
            _ct.salvar_escolha(
                getattr(self.janela_principal,
                        "modo_cerebro", "auto"),
                getattr(self.janela_principal,
                        "cerebro_ativo", "ollama"))
        except Exception:
            pass
        try:
            from memoria import carregar_memoria, salvar_memoria
            dados = carregar_memoria()
            dados["modo_cerebro"] = getattr(
                self.janela_principal, "modo_cerebro",
                "auto")
            dados["cerebro_ativo"] = getattr(
                self.janela_principal, "cerebro_ativo",
                "ollama")
            salvar_memoria(dados)
        except Exception:
            pass

    def forcar_cerebro(self, alvo):
        """Forcar um cerebro (ou voltar pro automatico).
        Persiste: reiniciar mantem a escolha."""
        if alvo == "auto":
            self.selecionar_modo("auto")
        elif alvo == "ollama":
            self.selecionar_modo("local")
        elif alvo in ORDEM_FIXA:
            self.janela_principal.cerebro_ativo = alvo
            self.janela_principal.modo_cerebro = "escolha"
            self._persistir_modo()
            self._aplicar_visibilidade_secoes()
            self._mostrar_modelos_nuvem()
            self.atualizar_estilo_botoes()
        self.atualizar_diagnostico_async(testar=False)

    def _atualizar_btn_resumo(self):
        btn = getattr(self, "btn_resumo_nuvem", None)
        if btn is None:
            return
        ligado = bool(getattr(
            self.janela_principal,
            "resumo_nuvem_autorizado", False))
        btn.setText("Resumo pra nuvem: %s"
                    % ("autorizado" if ligado
                       else "desligado"))

    def _alternar_resumo_nuvem(self):
        atual = bool(getattr(
            self.janela_principal,
            "resumo_nuvem_autorizado", False))
        self.janela_principal.resumo_nuvem_autorizado = \
            not atual
        try:
            from memoria import carregar_memoria, salvar_memoria
            dados = carregar_memoria()
            dados["resumo_nuvem_autorizado"] = not atual
            salvar_memoria(dados)
        except Exception:
            pass
        self._atualizar_btn_resumo()

    def selecionar_modo(self, modo):
        self.janela_principal.modo_cerebro = modo
        if modo == "local":
            self.janela_principal.cerebro_ativo = "ollama"
        elif modo == "escolha":
            if getattr(self.janela_principal, "cerebro_ativo", "ollama") not in ("gemini", "groq"):
                # Prefere o provedor que ja tem chave; senao, Gemini.
                if getattr(self.janela_principal, "chave_groq", ""):
                    self.janela_principal.cerebro_ativo = "groq"
                else:
                    self.janela_principal.cerebro_ativo = "gemini"
        else:  # auto
            provedor, _chave, _modelo = resolver_provedor(self.janela_principal)
            self.janela_principal.cerebro_ativo = provedor
        self._persistir_modo()
        self._aplicar_visibilidade_secoes()
        self._mostrar_modelos_nuvem()
        self.atualizar_estilo_botoes()

    def selecionar_provedor(self, provedor):
        if provedor in ("claude", "chatgpt"):
            # Sem API inventada: so avisa que ainda nao da para ligar.
            self.lbl_aviso.setText("Em breve — precisa da sua chave")
            self.lbl_aviso.setVisible(True)
            return
        self.lbl_aviso.setText("")
        self.lbl_aviso.setVisible(False)
        if provedor == "groq":
            chave = self.input_chave.text().strip() or getattr(self.janela_principal, "chave_groq", "") or carregar_groq_config().get("chave", "")
            if not chave:
                self.lbl_status_groq.setText("Falta a chave: cole uma grátis do console.groq.com e aperte Salvar.")
                return
            self.janela_principal.chave_groq = chave
        else:  # gemini
            chave = self.input_chave.text().strip() or getattr(self.janela_principal, "chave_gemini", "") or carregar_gemini_config().get("chave", "")
            if not chave:
                self.lbl_status_gemini.setText("Falta a chave: cole uma grátis do aistudio.google.com e aperte Salvar.")
                return
            self.janela_principal.chave_gemini = chave
        self.janela_principal.cerebro_ativo = provedor
        self.janela_principal.modo_cerebro = "escolha"
        self._persistir_modo()
        self._aplicar_visibilidade_secoes()
        self._mostrar_modelos_nuvem()
        self.atualizar_estilo_botoes()

    def selecionar_modelo_local(self, modelo):
        instalados = self._listar_modelos_instalados()
        if instalados is not None and not self._modelo_instalado(
                modelo, instalados):
            self.lbl_status_local.setText(
                "Esse modelo ainda não tá baixado. Roda no "
                "terminal: %s" % comando_baixar_modelo(modelo))
            self.lbl_status_local.setVisible(True)
            return
        self.lbl_status_local.setVisible(False)
        self.janela_principal.cerebro_ativo = "ollama"
        self.janela_principal.modelo_ativo = modelo
        self.atualizar_estilo_botoes()

    def selecionar_modelo_nuvem(self, provedor, modelo):
        if provedor == "groq":
            # Salva o modelo mesmo sem chave: a escolha fica guardada
            # em groq_config.json e vale quando a chave for colada.
            chave = getattr(self.janela_principal, "chave_groq", "") or carregar_groq_config().get("chave", "")
            salvar_groq_config(chave, modelo)
            self.janela_principal.modelo_groq = modelo
        else:
            chave = getattr(self.janela_principal, "chave_gemini", "") or carregar_gemini_config().get("chave", "")
            salvar_gemini_config(chave, modelo)
            self.janela_principal.modelo_gemini = modelo
        self.janela_principal.cerebro_ativo = provedor
        self.janela_principal.modelo_ativo = modelo
        self.atualizar_estilo_botoes()

    # ---------- Chaves (Groq / Gemini) ----------

    def _atualizar_status_chaves(self):
        # "Chave salva" nao e "funcionando": quem confirma e o
        # Testar cerebros, na pagina Diagnostico.
        if getattr(self.janela_principal, "chave_groq", "") or carregar_groq_config().get("chave"):
            self.lbl_status_groq.setText("chave salva")
        else:
            self.lbl_status_groq.setText("sem chave")
        if getattr(self.janela_principal, "chave_gemini", "") or carregar_gemini_config().get("chave"):
            self.lbl_status_gemini.setText("chave salva")
        else:
            self.lbl_status_gemini.setText("sem chave")

    def salvar_chave_groq(self):
        chave = self.input_chave.text().strip()
        if not chave:
            self.lbl_status_groq.setText("Cole a chave antes de salvar.")
            return
        modelo = getattr(self.janela_principal, "modelo_groq", "") or MODELO_PADRAO_GROQ
        salvar_groq_config(chave, modelo)
        self.janela_principal.chave_groq = chave
        self.input_chave.clear()
        self._atualizar_status_chaves()
        self._apos_mudar_chave()
        self.atualizar_estilo_botoes()

    def salvar_chave_gemini(self):
        chave = self.input_chave.text().strip()
        if not chave:
            self.lbl_status_gemini.setText("Cole a chave antes de salvar.")
            return
        modelo = getattr(self.janela_principal, "modelo_gemini", "") or MODELO_PADRAO_GEMINI
        salvar_gemini_config(chave, modelo)
        self.janela_principal.chave_gemini = chave
        self.input_chave.clear()
        self._atualizar_status_chaves()
        self._apos_mudar_chave()
        self.atualizar_estilo_botoes()

    def trocar_chave_groq(self):
        # Limpa o campo para colar uma chave nova (a antiga continua salva ate Salvar).
        self.input_chave.clear()
        self.input_chave.setFocus()
        self.lbl_status_groq.setText("Cole a nova chave e aperte Salvar.")

    def trocar_chave_gemini(self):
        self.input_chave.clear()
        self.input_chave.setFocus()
        self.lbl_status_gemini.setText("Cole a nova chave e aperte Salvar.")

    def remover_chave_groq(self):
        try:
            os.remove(ARQUIVO_CONFIG_GROQ)
        except Exception:
            pass
        self.janela_principal.chave_groq = ""
        self.input_chave.clear()
        self._atualizar_status_chaves()
        if getattr(self.janela_principal, "cerebro_ativo", "") == "groq":
            provedor, _chave, _modelo = resolver_provedor(self.janela_principal)
            self.janela_principal.cerebro_ativo = provedor
        self._apos_mudar_chave()
        self.atualizar_estilo_botoes()

    def remover_chave_gemini(self):
        try:
            os.remove(ARQUIVO_CONFIG_GEMINI)
        except Exception:
            pass
        self.janela_principal.chave_gemini = ""
        self.input_chave.clear()
        self._atualizar_status_chaves()
        if getattr(self.janela_principal, "cerebro_ativo", "") == "gemini":
            provedor, _chave, _modelo = resolver_provedor(self.janela_principal)
            self.janela_principal.cerebro_ativo = provedor
        self._apos_mudar_chave()
        self.atualizar_estilo_botoes()

    # ---------- Teste ----------

    def testar_ia(self):
        pergunta = self.input_teste.text().strip() or "Oi! Me conta uma curiosidade rápida."
        # Mesmo prompt do chat: persona + resumo vivo (v6.7.1);
        # pro Ollama, o prompt curto (v6.7.3).
        prompt = pergunta
        prompt_curto = pergunta
        # Skill aprendida (v7.2.4) tambem no teste do cerebro.
        contexto_skills = ""
        try:
            import skills_importador as _skills
            contexto_skills = _skills.contexto_para_pergunta(
                pergunta) or ""
        except Exception:
            contexto_skills = ""
        if montar_prompt_chat is not None:
            try:
                prompt = montar_prompt_chat(
                    pergunta, contexto_skills=contexto_skills)
            except TypeError:
                try:
                    prompt = montar_prompt_chat(pergunta)
                except Exception:
                    prompt = pergunta
            except Exception:
                prompt = pergunta
        if montar_prompt_chat_curto is not None:
            try:
                prompt_curto = montar_prompt_chat_curto(
                    pergunta, contexto_skills=contexto_skills)
            except TypeError:
                try:
                    prompt_curto = montar_prompt_chat_curto(
                        pergunta)
                except Exception:
                    prompt_curto = prompt
            except Exception:
                prompt_curto = prompt
        self.lbl_resultado.setText("Testando... aguarde um pouco.")
        inicio = time.time()
        registro = {"usado": None, "falhas": []}

        def _tentou(provedor, ok, duracao):
            try:
                if registrar_resposta is not None:
                    registrar_resposta(provedor, ok,
                                       max(0.0, duracao))
            except Exception:
                pass

        def _chamar(texto):
            # Failover detalhado (v6.7.3): ordem ja sem quem o
            # diagnostico sabe que nao responde; todos
            # falhando, frase de reserva que varia e diz o
            # motivo — nunca erro cru nem a mesma frase sempre.
            ordem, falhas_previas, _diag = ordem_utilizavel(
                self.janela_principal)
            if not ordem:
                registro["falhas"] = falhas_previas
                return frase_reserva(
                    falhas_previas,
                    evitar=getattr(self, "_ultima_reserva_teste",
                                   ""))
            chamadores = chamadores_padrao()
            resposta, usado, falhas = \
                chamar_com_failover_detalhado(
                    texto, ordem, chamadores, ao_tentar=_tentou,
                    prompts={"ollama": prompt_curto},
                    falhas_previas=falhas_previas)
            registro["usado"] = usado
            registro["falhas"] = falhas
            if resposta is None:
                return frase_reserva(
                    falhas,
                    evitar=getattr(self, "_ultima_reserva_teste",
                                   ""))
            return resposta

        if garantir_persona is not None:
            resposta = garantir_persona(_chamar, prompt,
                                        pergunta=pergunta)
        else:
            resposta = _chamar(prompt)
        self._ultima_reserva_teste = resposta
        duracao = time.time() - inicio
        usado = registro.get("usado")
        sufixo = ("\n\n(%s, %.1f segundos)"
                  % (NOMES_PROVEDOR.get(usado, usado), duracao)
                  if usado else
                  "\n\n(%.1f segundos — confere a página "
                  "Diagnóstico)" % duracao)
        self.lbl_resultado.setText(resposta + sufixo)
        self._atualizar_lbl_aprendizado()

    # ---------- Visual ----------

    def _aplicar_visibilidade_secoes(self):
        modo = getattr(self.janela_principal, "modo_cerebro", "auto") or "auto"
        self.secao_escolha.setVisible(modo == "escolha")
        self.secao_local.setVisible(modo == "local")

    def _criar_cabecalho_modelos(self, provedor):
        # Linha do titulo da secao de modelos: "Modelo Groq:" + selo
        # "Rapido - tem gratis" + botao "Atualizar" (so na Groq).
        # Tudo em botoes e rotulos pequenos, sem rolagem.
        cabecalho = QWidget()
        cabecalho.setStyleSheet("background-color: #121316;")
        linha = QHBoxLayout(cabecalho)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)
        self.lbl_modelos_nuvem = QLabel(f"Modelo {NOMES_PROVEDOR[provedor]}:")
        self.lbl_modelos_nuvem.setStyleSheet(
            f"color: #a1a1aa; font-size: {self.tamanho_atual - 2}px;"
        )
        linha.addWidget(self.lbl_modelos_nuvem)
        if provedor == "groq":
            selo = QLabel("Rápido - tem grátis")
            selo.setStyleSheet(
                "background-color: #263318; color: #a3e635; "
                "border: 1px solid #365314; border-radius: 8px; padding: 2px 8px;"
                f"font-size: {self.tamanho_atual - 2}px; font-weight: bold;"
            )
            linha.addWidget(selo)
            linha.addStretch()
            btn_atualizar = self._criar_botao("Atualizar")
            btn_atualizar.setFixedWidth(90)
            btn_atualizar.clicked.connect(self.atualizar_modelos_groq)
            linha.addWidget(btn_atualizar)
        return cabecalho

    def atualizar_modelos_groq(self):
        # Busca a lista de modelos na API da Groq. Sem chave ou sem
        # internet, mantem a lista local e avisa (sem quebrar a tela).
        chave = getattr(self.janela_principal, "chave_groq", "") or carregar_groq_config().get("chave", "")
        if not chave:
            self.lbl_status_modelos.setText(
                "Não foi possível atualizar — mantendo a lista local"
            )
            self.lbl_status_modelos.setVisible(True)
            return
        ok, ids = listar_modelos_groq(chave)
        if not ok or not ids:
            self.lbl_status_modelos.setText(
                "Não foi possível atualizar — mantendo a lista local"
            )
            self.lbl_status_modelos.setVisible(True)
            return
        conhecidos = {mid: nome for nome, mid in MODELOS_GROQ}
        novos = []
        # Primeiro os modelos conhecidos (na ordem da lista local),
        # depois os novos da API, ate 12 no total.
        for nome, mid in MODELOS_GROQ:
            if mid in ids:
                novos.append((nome, mid))
        for mid in ids:
            if mid not in conhecidos and len(novos) < 12:
                novos.append((nome_amigavel_modelo(mid), mid))
        # O modelo ja escolhido continua na lista mesmo se a API nao
        # o trouxer mais (o chat continua usando ele).
        modelo_atual = getattr(self.janela_principal, "modelo_groq", "") or MODELO_PADRAO_GROQ
        if all(mid != modelo_atual for _nome, mid in novos):
            novos.append((nome_amigavel_modelo(modelo_atual), modelo_atual))
        self.modelos_groq_ativos = novos
        self.lbl_status_modelos.setText(f"Lista atualizada: {len(novos)} modelos da Groq.")
        self.lbl_status_modelos.setVisible(True)
        self._mostrar_modelos_nuvem()

    def _mostrar_modelos_nuvem(self):
        # Refaz os botoes de modelo do provedor ativo (Gemini ou Groq),
        # em grade de 3 colunas com botoes de 28 px. Na Groq, o cabecalho
        # traz o selo "Rapido - tem gratis" e o botao "Atualizar".
        for i in reversed(range(self.grade_modelos_nuvem.count())):
            item = self.grade_modelos_nuvem.takeAt(i)
            if item.widget() is not None:
                item.widget().deleteLater()
        cabecalho = getattr(self, "cabecalho_modelos", None)
        if cabecalho is not None:
            cabecalho.deleteLater()
            self.cabecalho_modelos = None
        self.lbl_modelos_nuvem = None
        self.botoes_modelo_nuvem = {}
        provedor = getattr(self.janela_principal, "cerebro_ativo", "")
        modo = getattr(self.janela_principal, "modo_cerebro", "auto") or "auto"
        if modo != "escolha" or provedor not in ("gemini", "groq"):
            self.secao_modelos_nuvem.setVisible(False)
            return
        self.secao_modelos_nuvem.setVisible(True)
        self.cabecalho_modelos = self._criar_cabecalho_modelos(provedor)
        self.layout_modelos_nuvem.insertWidget(0, self.cabecalho_modelos)
        modelos = MODELOS_GEMINI if provedor == "gemini" else self.modelos_groq_ativos
        for indice, (nome_amigavel, id_modelo) in enumerate(modelos):
            btn = self._criar_botao(nome_amigavel)
            btn.clicked.connect(lambda checked, m=id_modelo, p=provedor: self.selecionar_modelo_nuvem(p, m))
            self.grade_modelos_nuvem.addWidget(btn, indice // 3, indice % 3)
            self.botoes_modelo_nuvem[(provedor, id_modelo)] = btn
        self.atualizar_estilo_botoes()

    def atualizar_estilo_botoes(self):
        cerebro = getattr(self.janela_principal, "cerebro_ativo", "ollama") or "ollama"
        modo = getattr(self.janela_principal, "modo_cerebro", "auto") or "auto"
        modelo_atual = getattr(self.janela_principal, "modelo_ativo", MODELO_LOCAL_PADRAO) or MODELO_LOCAL_PADRAO
        modelo_groq = getattr(self.janela_principal, "modelo_groq", "") or MODELO_PADRAO_GROQ
        modelo_gemini = getattr(self.janela_principal, "modelo_gemini", "") or MODELO_PADRAO_GEMINI
        estilo_ativo = """
            QPushButton {
                background-color: #263318;
                color: #a3e635;
                border: 1px solid #365314;
                border-radius: 8px;
                font-weight: bold;
                text-align: left;
                padding-left: 10px;
                font-size: 12px;
            }
        """
        estilo_normal = """
            QPushButton {
                background-color: #18191d;
                color: #f4f4f5;
                border: 1px solid #27272a;
                border-radius: 8px;
                text-align: left;
                padding-left: 10px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #222328;
                border-color: #3f3f46;
            }
        """
        estilo_aba_ativa = """
            QPushButton {
                background-color: #263318;
                color: #a3e635;
                border: 1px solid #365314;
                border-radius: 8px;
                font-weight: bold;
                text-align: center;
                font-size: 12px;
            }
        """
        estilo_aba = """
            QPushButton {
                background-color: #18191d;
                color: #f4f4f5;
                border: 1px solid #27272a;
                border-radius: 8px;
                text-align: center;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #222328;
                border-color: #3f3f46;
            }
        """
        paginas = getattr(self, "paginas", None)
        indice_atual = paginas.currentIndex() if paginas is not None else 0
        for indice, btn in getattr(self, "botoes_pagina", {}).items():
            btn.setStyleSheet(estilo_aba_ativa if indice == indice_atual else estilo_aba)
        for mod, btn in self.botoes_modo.items():
            btn.setStyleSheet(estilo_ativo if mod == modo else estilo_normal)
        for prov, btn in self.botoes_provedor.items():
            btn.setStyleSheet(estilo_ativo if (modo == "escolha" and prov == cerebro) else estilo_normal)
        for mod, btn in self.botoes_modelos.items():
            btn.setStyleSheet(estilo_ativo if (cerebro == "ollama" and mod == modelo_atual) else estilo_normal)
        for (prov, mod), btn in self.botoes_modelo_nuvem.items():
            modelo_prov = modelo_groq if prov == "groq" else modelo_gemini
            btn.setStyleSheet(estilo_ativo if (cerebro == prov and mod == modelo_prov) else estilo_normal)

        # Texto curto dizendo qual IA esta respondendo agora.
        provedor, _chave, modelo = resolver_provedor(self.janela_principal)
        nome = NOMES_PROVEDOR.get(provedor, provedor)
        if modo == "auto":
            self.lbl_modo_atual.setText(f"Automático (padrão): eu escolho; agora {nome} ({modelo}).")
        elif modo == "escolha":
            self.lbl_modo_atual.setText(f"Forçado por você: {nome} ({modelo}). Automático volta quando quiser.")
        else:
            self.lbl_modo_atual.setText(f"No seu PC: Ollama ({modelo}).")
