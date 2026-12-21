# telegram_bot.py — Ultron v7.12.7 (base v7.11.6)
# v7.12.6: parear depuracao sem fio do tablet pelo
# Telegram NUNCA pede codigo: responde curto mandando
# o Senhor ao PC (Conversa local, dialogo mascarado).
# Aprovado segue barrado.
# v7.12.5: teste do tablet Samsung atendido AQUI,
# no handler do dono, antes do callback pro
# entalho/cerebro. Erro real 14:58: frase exata
# caiu no Llama do processo velho e nenhum
# relatorio saiu. Agora ack imediato + executor
# local em thread + relatorio neste chat; o
# entalho so registra o evento no Diario.
# v7.11.6: sendMediaGroup — album ordenado de
# prints das abas so pro dono pareado, lotes de
# ate 10 com legenda por foto; lote que falhar
# tenta foto a foto e confessa o que nao foi.
# v7.10.6: MUSE: do dono que nao e segredo isolado
# e orientacao — nao apaga como segredo, nao coleta
# chave, nao vira comando de barra/privado; quem
# classifica e o entalho/conversa_muse. Aprovado/
# estranho/grupo seguem barrados/silencio.
# v7.10.4: mensagem longa (inventario completo
# da TV) corta em linha, nunca no meio do nome.
# v7.9.6: navegacao/casa direto/rotas so do dono
# (telegram_privado barra aprovado); procurar
# botao reiniciar sem reiniciar nunca arma sim.
# v7.9.5: pagina HA/Bluetooth/mapa/investigacao
# so do dono (telegram_privado barra aprovado);
# /atualizar segue primeiro no menu.
# v7.9.4 (Senhor insistiu: chave pelo Telegram so
# do dono pareado, maxima protecao): segredo
# detectado aqui, ANTES de encaminhar pra
# Conversa/cerebro/log/diario, e a mensagem e
# apagada na hora (deleteMessage). Dono privado:
# encaminha com contexto (message_id, tipo_chat,
# mensagem_apagada) pro entalho guardar no cofre
# e testar uma por vez (chave_telegram.py).
# Aprovado: apaga e barra com a frase so-do-dono,
# sem guardar. Estranho: apaga e silencio total,
# sem guardar nem gerar pedido. Grupo/canal:
# apaga se der e ignora, nunca aceita. Token do
# proprio bot: apaga, nao guarda nem troca pelo
# Telegram (so tela Celular/Conversa do PC) e
# avisa da nuvem/exposicao. Valor nunca ecoado.
# v7.5.6: /atualizar e o PRIMEIRO comando do
# menu visual do dono (setMyCommands so no chat
# dele; telegram_privado.MENU_DONO) e da /ajuda
# dele. Aprovado barrado, estranho em silencio
# (nem a lista vaza). Alias /update.
# v7.5.4: BOT PRIVADO (telegram_privado.py). Dono
# pareado continua dono; estranho segue em silencio
# total (nada executa, nada recebe), mas agora gera
# UM pedido de aprovacao pro dono (dedup/cooldown).
# So o dono aprova/recusa/revoga, local sem cerebro.
# Aprovado usa comando simples, com resposta no chat
# dele; o que e so do dono (aprovar gente, segredo,
# foto/video/presenca, apagar, desligar, dorme...)
# e barrado aqui e de novo no entalho. Foto/video/
# aviso continuam SO pro dono pareado. Menu de
# comandos com barra (/aovivo, /parar, /foto, /ajuda,
# /status, /conectados, /casa, /olhos, /hora, /clima,
# /musica, /aprovados, /pedidos): atalho local sem
# cerebro pra frase natural equivalente; estranho
# nem a lista ve; aprovado so os normais. Menu
# visual registrado SO no escopo do chat do dono
# (setMyCommands scope=chat) — no padrao ele vazaria
# a lista pra qualquer estranho.
# v7.4.9: enviar_video_resposta/sendVideo — trecho
# curto do video ao vivo pedido por ele, SO pro chat
# pareado (resposta, sem regra de aviso/madrugada).
# Bot API nao tem live pro chat do bot: trechos
# seguidos sao a aproximacao honesta (video_telegram).
# v7.4.8 (print 21:16: stand-by 3x no mesmo minuto):
# enviar_aviso RELE o ultimo aviso do disco antes de
# decidir duplicado — instancia sobreposta/reinicio
# nao repete aviso que a outra copia ja mandou.
# v7.4.6 (print 20:44): reply a foto/aviso NAO e
# mais descartado — o contexto (respondeu a foto
# de rosto desconhecido?) viaja junto do texto
# pro roteador local, pra "Sou eu" fechar o
# episodio na hora, sem cerebro. Tratamento
# "Senhor" no vocativo.
# v7.3.9: enviar_foto_resposta — foto que ele pediu
# e resposta (vai sempre pro pareado, sem regra de
# aviso/madrugada), diferente da foto de aviso.
# v7.3.6: aviso identico repetido em menos de 5 min
# nao reenvia (rede de seguranca anti-spam; aviso com
# hora no texto, tipo entrou/saiu, nao e afetado).
# v7.3.5 (pedido do Carlos): avisos do mapa da familia
# e dos olhos so no Telegram dele; rosto desconhecido
# vai com UMA foto (sendPhoto multipart, stdlib) so pro
# chat pareado, respeitando ligado/avisos/madrugada
# (desconhecido = urgente). Foto nunca vai pra outro
# chat nem entra em log/Diario/correio.
# v7.1.3 (print do Carlos na tela Celular): "Ultimo
# tropeco: o Telegram respondeu erro 409 Conflict:
# terminated by other getUpdates request..." — duas
# copias escutando o mesmo bot ao mesmo tempo (o
# reinicio da atualizacao, ou o Ultron aberto duas
# vezes). Conserto em tres frentes:
# 1. Uma instancia so escuta: trava de arquivo (flock)
#    chaveada pelo token (hash, nunca o token) numa
#    pasta compartilhada do usuario. Quem nao pega a
#    trava ESPERA quieto e retoma sozinho quando a
#    outra copia sair — sem brigar pelo getUpdates,
#    sem perder mensagem (offset so anda depois de
#    processar, e update repetido e ignorado).
#    Desligar/ligar rapido (ou trocar o token) tambem
#    nao cria duas threads: a nova so nasce quando a
#    velha morre de verdade.
# 2. Erro cru em ingles nunca chega na tela: tudo vira
#    portugues simples (traduzir_erro_telegram) e o
#    tropeco so aparece ENQUANTO esta acontecendo —
#    resolveu, some. Erro salvo de uma sessao anterior
#    nao volta pra tela.
# 3. 409 de uma copia sem trava (versao antiga, outro
#    PC): espera longa e crescente entre tentativas,
#    sem martelar o Telegram.
# Bot do Telegram pra falar com o Ultron pelo celular
# (escolha do Carlos: a tela Celular deixou de ser
# "Em breve"). Biblioteca padrao pura (urllib, long
# polling leve numa thread): nenhuma dependencia nova,
# leve pro PC dele (GT 730, 8 GB).
#
# Seguranca, do jeito combinado:
# - O token e colado SO no campo mascarado da tela
#   Celular e guardado local em telegram_token.cofre
#   (permissao 600, cifrado com a mesma cifra do cofre
#   de senha quando ela esta disponivel). Token NUNCA
#   aparece em chat, Diario, correio, log ou mensagem
#   de erro: toda saida passa por limpar_token().
# - So obedece o dono e quem ele aprovar: primeiro
#   contato pareia com um codigo de 6 digitos mostrado
#   na tela do Ultron (ele manda o codigo pro bot).
#   Depois disso, o chat_id pareado e o dono; outro
#   chat so manda se o dono aprovar o pedido dele
#   (v7.5.4). Estranho e ignorado EM SILENCIO (sem
#   resposta, sem registro do texto) e so gera um
#   pedido de aprovacao pro dono, com anti-spam.
#   Codigo errado tambem e silencio; 5 tentativas
#   erradas invalidam o codigo (gera outro na tela).
# - Mensagem pareada entra pelo mesmo caminho da
#   Conversa (quem liga isso e o entalho): mesmos
#   comandos locais e mesmo cerebro, resposta volta
#   pro Telegram em personagem de mordomo.
# - Avisos importantes (desconhecido no Modo Vigia =
#   urgente, fura a madrugada; atualizacao do PC
#   pronta = nao urgente, espera a manha) com
#   interruptor liga/desliga. Sem spam: fila com
#   teto e sem repetir o mesmo aviso enfileirado.
# Sem Qt aqui: testavel sozinho, com API falsa.
import hashlib
import json
import os
import re
import secrets
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

try:
    import fcntl
except Exception:  # sem flock (nao e o Linux do Carlos)
    fcntl = None

try:
    import telegram_privado
except Exception:  # copia incompleta: so o dono manda
    telegram_privado = None

try:
    import segredo_conversa
except Exception:  # sem detector: so token do bot barra
    segredo_conversa = None

try:
    import chave_telegram
except Exception:  # frases de reserva abaixo
    chave_telegram = None

try:
    import conversa_muse
except Exception:  # sem classificador: fluxo antigo
    conversa_muse = None


def _eh_muse_sem_segredo_isolado(texto):
    """MUSE: orientacao/conversa (v7.10.6): True
    quando nao e segredo isolado do dono."""
    if conversa_muse is None:
        return False
    try:
        return (conversa_muse.reconhecer(texto)
                is not None and not conversa_muse.
                eh_segredo_isolado(texto))
    except Exception:
        return False

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_TOKEN = "telegram_token.cofre"
ARQUIVO_ESTADO = "telegram_estado.json"
NOME_DONO = "Senhor"

# Token do BotFather: "<id do bot>:<segredo>".
_RE_TOKEN = re.compile(r"^\d{5,}:[A-Za-z0-9_-]{20,}$")
_RE_TOKEN_NO_TEXTO = re.compile(r"\b\d{5,}:[A-Za-z0-9_-]{20,}\b")

CODIGO_VALIDADE_S = 600        # 10 minutos pra parear
MAX_TENTATIVAS_CODIGO = 5
LONG_POLL_S = 25               # espera do getUpdates
TIMEOUT_ENVIO_S = 15
TIMEOUT_VIDEO_S = 60       # trecho de video sobe devagar
MAX_TEXTO_TELEGRAM = 4000      # limite da API e 4096


def dividir_texto_telegram(texto,
                           limite=MAX_TEXTO_TELEGRAM):
    """Blocos <= limite cortando em linha (v7.10.4:
    inventario da TV nao corta no meio do nome).
    Linha maior que o limite corta na marra."""
    texto = str(texto or "")
    if len(texto) <= limite:
        return [texto] if texto else []
    blocos, atual = [], ""
    for linha in texto.split("\n"):
        while len(linha) > limite:
            if atual:
                blocos.append(atual.rstrip("\n"))
                atual = ""
            blocos.append(linha[:limite])
            linha = linha[limite:]
        if len(atual) + len(linha) + 1 > limite \
                and atual:
            blocos.append(atual.rstrip("\n"))
            atual = ""
        atual += linha + "\n"
    if atual.strip():
        blocos.append(atual.rstrip("\n"))
    return blocos
def prefixar_ultron(texto):
    """Assinatura visivel das respostas no Telegram
    (pedido do Senhor 18/12 00:05: ele gosta de ver
    DUKA:/MUSE: na conversa). Toda resposta de
    texto/legenda sai 'DUKA: ...', sem duplicar se
    ja vier assinada. A mensagem do link de
    autorizacao NAO passa por aqui (link limpo)."""
    texto = str(texto or "").strip()
    if not texto:
        return ""
    resto = re.sub(r"(?i)^(DUKA|ULTRON)\s*:\s*", "", texto)
    return "DUKA: " + resto


MAX_FILA_AVISOS = 20
# Silencio de madrugada pros avisos nao urgentes: o
# mesmo padrao do Modo Vivo (0h ate 6h).
MADRUGADA_FIM_H = 6
# Trava de instancia unica do polling (v7.1.3): arquivo
# de trava chaveado por hash do token, numa pasta do
# usuario compartilhada entre copias do Ultron (duas
# pastas com o mesmo token tambem nao brigam). O nome
# do arquivo nunca carrega o token, so 16 hex do hash.
ARQUIVO_TRAVA = "telegram_polling.lock"
TRAVA_RETRY_S = 3          # de quanto em quanto tempo
                           # quem espera tenta a trava
# 409 (outra copia sem trava escutando): espera longa e
# crescente, sem martelar nem derrubar a outra a cada
# poucos segundos. Teto de 60 s.
ESPERA_CONFLITO_S = (10, 20, 30, 45, 60)

# Mensagens de tropeco: portugues simples, sempre. Sao
# as UNICAS formas de erro que a tela Celular mostra.
MSG_OUTRA_COPIA = (
    "outra cópia minha também estava falando com o "
    "Telegram — estou esperando ela terminar, sem "
    "brigar. Suas mensagens não se perdem; retomo "
    "sozinho daqui a pouco.")
MSG_TOKEN_RECUSADO = (
    "o Telegram não aceitou o token guardado — confere "
    "se é o token certo do @BotFather e cola de novo "
    "no campo aqui da tela.")
MSG_ESPERA_PEDIDA = (
    "o Telegram pediu pra eu esperar um pouquinho "
    "antes de falar de novo — já retomo sozinho.")
MSG_TELEGRAM_TROPECOU = (
    "o Telegram tropeçou do lado dele agora — vou "
    "tentar de novo sozinho daqui a pouco.")
MSG_SEM_CONEXAO = (
    "não consegui falar com o Telegram agora "
    "(internet ou Telegram fora do ar) — vou tentar "
    "de novo sozinho.")
MSG_TROPECO_GENERICO = (
    "tropecei falando com o Telegram agora — vou "
    "tentar de novo sozinho daqui a pouco.")
_MENSAGENS_AMIGAVEIS = (
    MSG_OUTRA_COPIA, MSG_TOKEN_RECUSADO, MSG_ESPERA_PEDIDA,
    MSG_TELEGRAM_TROPECOU, MSG_SEM_CONEXAO,
    MSG_TROPECO_GENERICO,
    "token não encontrado no PC")


def traduzir_erro_telegram(mensagem="", codigo=None):
    """Qualquer erro do Telegram/rede -> portugues
    simples e agradavel (v7.1.3). Erro cru em ingles
    (o 409 do print do Carlos e qualquer outro) NUNCA
    passa daqui: o que nao reconhecemos vira a frase
    generica, sem ecoar o texto original."""
    texto = str(mensagem or "").strip()
    baixo = texto.lower()
    try:
        codigo = int(codigo) if codigo is not None else None
    except Exception:
        codigo = None
    if codigo is None:
        # Erro salvo antigo, tipo "o Telegram respondeu
        # erro 409 Conflict: ...": o numero vem no texto.
        m = re.search(r"\berro\s+(\d{3})\b", baixo)
        if m:
            codigo = int(m.group(1))
    if codigo == 409 or "conflict" in baixo \
            or "terminated by other getupdates" in baixo \
            or "other getupdates" in baixo:
        if "webhook" in baixo:
            return ("o Telegram está entregando minhas "
                    "mensagens pra outro lugar (webhook) "
                    "em vez de pra mim — confere se outro "
                    "programa não pegou esse bot.")
        return MSG_OUTRA_COPIA
    if codigo in (401, 404) or "unauthorized" in baixo \
            or "recusou o token" in baixo \
            or "não aceitou o token" in baixo:
        return MSG_TOKEN_RECUSADO
    if codigo == 429 or "too many requests" in baixo \
            or "retry after" in baixo:
        return MSG_ESPERA_PEDIDA
    if codigo == 403 or "bot was blocked" in baixo \
            or "forbidden" in baixo:
        return ("o Telegram disse que o bot foi "
                "bloqueado nessa conversa — abre o bot "
                "no celular e manda um oi pra ele.")
    if codigo == 400 or "chat not found" in baixo \
            or "bad request" in baixo:
        return ("o Telegram não achou essa conversa — "
                "abre o bot no celular, manda um oi e "
                "confere o pareamento aqui na tela.")
    if codigo is not None and codigo >= 500:
        return MSG_TELEGRAM_TROPECOU
    if "não consegui falar com o telegram" in baixo \
            or "timed out" in baixo or "timeout" in baixo \
            or "connection" in baixo or "network" in baixo \
            or "urlopen" in baixo or "getaddrinfo" in baixo \
            or "name or service not known" in baixo:
        return MSG_SEM_CONEXAO
    if texto in _MENSAGENS_AMIGAVEIS:
        return texto
    return MSG_TROPECO_GENERICO


class ErroTelegram(Exception):
    """Erro da API/rede, ja traduzido pra portugues
    simples e sem token na mensagem. codigo = HTTP da
    Bot API (409, 429...), espera_s = retry_after."""

    def __init__(self, mensagem, codigo=None, espera_s=0):
        super().__init__(mensagem)
        self.codigo = codigo
        try:
            self.espera_s = max(0, int(espera_s or 0))
        except Exception:
            self.espera_s = 0


def limpar_token(texto, token=None):
    """Tira o token (e qualquer coisa com cara de token)
    de qualquer texto antes de ele virar mensagem, log
    ou erro. Defesa em profundidade."""
    texto = str(texto or "")
    if token:
        texto = texto.replace(str(token), "[token removido]")
    texto = _RE_TOKEN_NO_TEXTO.sub(
        "[token removido]", texto)
    # v7.9.4: mascara segredo generico (gsk_, org_,
    # JWT etc.) em qualquer saida do bot.
    if segredo_conversa is not None:
        try:
            texto = segredo_conversa.mascarar_texto(texto)
        except Exception:
            pass
    return texto


def detectar_token(texto):
    """True se o texto contem algo com cara de token do
    bot (pra recusar no chat sem ecoar nem guardar)."""
    return bool(_RE_TOKEN_NO_TEXTO.search(str(texto or "")))


def token_valido(token):
    return bool(_RE_TOKEN.match(str(token or "").strip()))


def em_madrugada(agora=None):
    agora = agora or datetime.now()
    return agora.hour < MADRUGADA_FIM_H


# ---------------------------------------------------------- token local --

def _caminho(pasta, nome):
    return os.path.join(pasta or PASTA_ULTRON, nome)


def _escrever_600(caminho, conteudo_bytes):
    fd = os.open(caminho,
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.fchmod(fd, 0o600)
        os.write(fd, conteudo_bytes)
    finally:
        os.close(fd)
    os.chmod(caminho, 0o600)


def salvar_token(token, pasta=None):
    """Guarda o token local (600, cifrado se der).
    Devolve (ok, mensagem) — a mensagem nunca contem
    o token."""
    token = str(token or "").strip()
    if not token:
        return False, ("Cola o token no campo primeiro, "
                       "Carlos — campo vazio eu não guardo.")
    if not token_valido(token):
        return False, ("Esse texto não tem cara de token "
                       "do BotFather, Senhor (é algo como "
                       "123456789:AA...). Não guardei nada; "
                       "confere se copiou o token inteiro.")
    registro = None
    try:
        import senha_cofre
        registro = senha_cofre._cifrar(token)
        registro["tipo"] = "telegram"
    except Exception:
        registro = None
    if registro is None:
        # Sem a cifra (copia incompleta): arquivo local
        # 600 mesmo assim, nunca em outro lugar.
        registro = {"v": 0, "tipo": "telegram",
                    "dados": token}
    try:
        _escrever_600(
            _caminho(pasta, ARQUIVO_TOKEN),
            json.dumps(registro).encode("utf-8"))
    except Exception:
        return False, ("Não consegui guardar o token aqui "
                       "no PC, Senhor — nada ficou "
                       "guardado. Tenta de novo.")
    return True, ("Token guardado aqui no PC (arquivo "
                  "local, permissão 600), Senhor. Ele não "
                  "vai pro chat, pro Diário nem pro "
                  "correio.")


def obter_token(pasta=None):
    """Uso interno (chamar a API). Nunca mostrar."""
    try:
        with open(_caminho(pasta, ARQUIVO_TOKEN), "r",
                  encoding="utf-8") as f:
            registro = json.load(f)
    except Exception:
        return ""
    if not isinstance(registro, dict):
        return ""
    if registro.get("v") == 0:
        return str(registro.get("dados") or "")
    try:
        import senha_cofre
        return senha_cofre._decifrar(registro) or ""
    except Exception:
        return ""


def tem_token(pasta=None):
    return os.path.exists(_caminho(pasta, ARQUIVO_TOKEN))


def apagar_token(pasta=None):
    caminho = _caminho(pasta, ARQUIVO_TOKEN)
    if not os.path.exists(caminho):
        return False, ("Não tinha token guardado, Senhor "
                       "— nada pra apagar.")
    try:
        tamanho = os.path.getsize(caminho)
        fd = os.open(caminho, os.O_WRONLY)
        try:
            os.write(fd, b"\x00" * max(tamanho, 1))
            os.fsync(fd)
        finally:
            os.close(fd)
    except Exception:
        pass
    try:
        os.remove(caminho)
    except Exception:
        return False, ("Tropecei apagando o token, "
                       "Carlos — confere o estado na tela.")
    return True, ("Token apagado, Senhor. O bot fica "
                  "desligado até colar um token novo aqui.")


# ---------------------------------------------------------- cliente API --

def _transporte_urllib(token, metodo, params, timeout):
    """POST form-encoded pra Bot API. A URL contem o
    token: ela NUNCA entra em erro/log/mensagem."""
    url = "https://api.telegram.org/bot%s/%s" % (token, metodo)
    dados = urllib.parse.urlencode(params or {}).encode("utf-8")
    pedido = urllib.request.Request(
        url, data=dados,
        headers={"Content-Type":
                 "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(
                pedido, timeout=timeout) as resposta:
            bruto = resposta.read()
    except urllib.error.HTTPError as exc:
        # Corpo do erro traz descricao/codigo uteis pra
        # CLASSIFICAR, mas o texto cru (ingles) nunca
        # vira mensagem: traduzir_erro_telegram decide
        # o que o Carlos le. URL/token nunca entram.
        detalhe = ""
        espera_s = 0
        try:
            corpo = json.loads(
                exc.read().decode("utf-8", "replace"))
            detalhe = str(corpo.get("description") or "")
            espera_s = int(
                (corpo.get("parameters") or {}).get(
                    "retry_after") or 0)
        except Exception:
            detalhe = ""
        raise ErroTelegram(
            traduzir_erro_telegram(detalhe, exc.code),
            codigo=exc.code, espera_s=espera_s)
    except ErroTelegram:
        raise
    except Exception:
        raise ErroTelegram(MSG_SEM_CONEXAO)
    try:
        resultado = json.loads(bruto.decode("utf-8", "replace"))
    except Exception:
        raise ErroTelegram(MSG_TROPECO_GENERICO)
    if not resultado.get("ok"):
        codigo = resultado.get("error_code")
        raise ErroTelegram(
            traduzir_erro_telegram(
                str(resultado.get("description") or ""),
                codigo),
            codigo=codigo)
    return resultado.get("result")


def _transporte_foto_urllib(token, metodo, params,
                            caminho_foto, timeout,
                            campo="photo",
                            nome_arquivo="foto.jpg",
                            tipo_conteudo="image/jpeg"):
    """POST multipart sendPhoto/sendVideo. URL com
    token nunca entra em erro/log."""
    fronteira = "ultron-" + secrets.token_hex(12)
    with open(caminho_foto, "rb") as f:
        foto = f.read()
    partes = []
    for chave, valor in (params or {}).items():
        partes.append(
            ("--%s\r\nContent-Disposition: form-data; "
             "name=\"%s\"\r\n\r\n%s\r\n"
             % (fronteira, chave, valor)).encode("utf-8"))
    partes.append(
        ("--%s\r\nContent-Disposition: form-data; "
         "name=\"%s\"; filename=\"%s\"\r\n"
         "Content-Type: %s\r\n\r\n"
         % (fronteira, campo, nome_arquivo,
            tipo_conteudo)).encode("utf-8"))
    partes.append(foto)
    partes.append(("\r\n--%s--\r\n"
                   % fronteira).encode("utf-8"))
    dados = b"".join(partes)
    url = "https://api.telegram.org/bot%s/%s" % (token,
                                                 metodo)
    pedido = urllib.request.Request(
        url, data=dados,
        headers={"Content-Type":
                 "multipart/form-data; boundary=%s"
                 % fronteira})
    try:
        with urllib.request.urlopen(
                pedido, timeout=timeout) as resposta:
            bruto = resposta.read()
    except urllib.error.HTTPError as exc:
        detalhe = ""
        try:
            corpo = json.loads(
                exc.read().decode("utf-8", "replace"))
            detalhe = str(corpo.get("description") or "")
        except Exception:
            detalhe = ""
        raise ErroTelegram(
            traduzir_erro_telegram(detalhe, exc.code),
            codigo=exc.code)
    except ErroTelegram:
        raise
    except Exception:
        raise ErroTelegram(MSG_SEM_CONEXAO)
    try:
        resultado = json.loads(bruto.decode("utf-8",
                                            "replace"))
    except Exception:
        raise ErroTelegram(MSG_TROPECO_GENERICO)
    if not resultado.get("ok"):
        raise ErroTelegram(
            traduzir_erro_telegram(
                str(resultado.get("description") or ""),
                resultado.get("error_code")),
            codigo=resultado.get("error_code"))
    return resultado.get("result")


def _transporte_grupo_urllib(token, metodo, params,
                             arquivos, timeout):
    """POST multipart sendMediaGroup: params +
    varios arquivos (campo, caminho, nome, tipo).
    URL com token nunca entra em erro/log."""
    fronteira = "ultron-" + secrets.token_hex(12)
    partes = []
    for chave, valor in (params or {}).items():
        partes.append(
            ("--%s\r\nContent-Disposition: form-data; "
             "name=\"%s\"\r\n\r\n%s\r\n"
             % (fronteira, chave, valor)).encode("utf-8"))
    for campo, caminho, nome_arquivo, tipo in arquivos:
        with open(caminho, "rb") as f:
            dados_foto = f.read()
        partes.append(
            ("--%s\r\nContent-Disposition: form-data; "
             "name=\"%s\"; filename=\"%s\"\r\n"
             "Content-Type: %s\r\n\r\n"
             % (fronteira, campo, nome_arquivo,
                tipo)).encode("utf-8"))
        partes.append(dados_foto)
        partes.append(b"\r\n")
    partes.append(("--%s--\r\n" % fronteira)
                  .encode("utf-8"))
    dados = b"".join(partes)
    url = "https://api.telegram.org/bot%s/%s" % (
        token, metodo)
    pedido = urllib.request.Request(
        url, data=dados,
        headers={"Content-Type":
                 "multipart/form-data; boundary=%s"
                 % fronteira})
    try:
        with urllib.request.urlopen(
                pedido, timeout=timeout) as resposta:
            bruto = resposta.read()
    except urllib.error.HTTPError as exc:
        detalhe = ""
        try:
            corpo = json.loads(
                exc.read().decode("utf-8", "replace"))
            detalhe = str(corpo.get("description") or "")
        except Exception:
            detalhe = ""
        raise ErroTelegram(
            traduzir_erro_telegram(detalhe, exc.code),
            codigo=exc.code)
    except ErroTelegram:
        raise
    except Exception:
        raise ErroTelegram(MSG_SEM_CONEXAO)
    try:
        resultado = json.loads(
            bruto.decode("utf-8", "replace"))
    except Exception:
        raise ErroTelegram(MSG_TROPECO_GENERICO)
    if not resultado.get("ok"):
        raise ErroTelegram(
            traduzir_erro_telegram(
                str(resultado.get("description") or ""),
                resultado.get("error_code")),
            codigo=resultado.get("error_code"))
    return resultado.get("result")


class ClienteTelegram(object):
    """Cliente minimo da Bot API (stdlib). O transporte
    e injetavel pros testes usarem uma API falsa."""

    def __init__(self, token, transporte=None,
                 transporte_foto=None,
                 transporte_grupo=None):
        self._token = str(token or "")
        self._transporte = transporte or _transporte_urllib
        self._transporte_foto = transporte_foto or \
            _transporte_foto_urllib
        self._transporte_grupo = transporte_grupo or \
            _transporte_grupo_urllib

    def _chamar(self, metodo, params=None, timeout=TIMEOUT_ENVIO_S):
        try:
            return self._transporte(
                self._token, metodo, params or {}, timeout)
        except ErroTelegram:
            raise
        except Exception:
            # Nem a excecao crua (ingles, URL, token)
            # vira mensagem: so a frase amigavel.
            raise ErroTelegram(MSG_TROPECO_GENERICO)

    def get_me(self):
        return self._chamar("getMe", {}, timeout=TIMEOUT_ENVIO_S)

    def get_updates(self, offset, timeout_poll=LONG_POLL_S):
        resultado = self._chamar(
            "getUpdates",
            {"offset": int(offset or 0),
             "timeout": int(timeout_poll),
             "allowed_updates": json.dumps(["message"])},
            timeout=int(timeout_poll) + 10)
        return resultado if isinstance(resultado, list) else []

    def set_my_commands(self, comandos, escopo=None):
        """Menu visual do bot. Escopo de chat = so
        aquele chat ve a lista (nunca o padrao, que
        mostraria pra qualquer estranho)."""
        params = {"commands": json.dumps([
            {"command": nome, "description": descricao}
            for nome, descricao in comandos])}
        if escopo:
            params["scope"] = json.dumps(escopo)
        return self._chamar("setMyCommands", params,
                            timeout=TIMEOUT_ENVIO_S)

    def set_my_name(self, nome):
        """Nome de exibicao do bot (Bot API setMyName,
        v7.23.2 DUKA). O username nao muda por codigo:
        @UltronPC_BOT continua sendo o endereco."""
        return self._chamar(
            "setMyName", {"name": str(nome or "DUKA")[:64]},
            timeout=TIMEOUT_ENVIO_S)

    def delete_my_commands(self, escopo=None):
        params = {}
        if escopo:
            params["scope"] = json.dumps(escopo)
        return self._chamar("deleteMyCommands", params,
                            timeout=TIMEOUT_ENVIO_S)

    def delete_message(self, chat_id, message_id):
        """deleteMessage (v7.9.4): apaga a mensagem
        com segredo do chat. True so se a API
        confirmou; qualquer falha vira False sem
        ecoar texto nem token."""
        if chat_id is None or message_id is None:
            return False
        try:
            resultado = self._chamar(
                "deleteMessage",
                {"chat_id": int(chat_id),
                 "message_id": int(message_id)},
                timeout=TIMEOUT_ENVIO_S)
        except Exception:
            return False
        return resultado is not False

    def send_message(self, chat_id, texto):
        texto = prefixar_ultron(
            limpar_token(texto, self._token))
        if not texto:
            return False
        for pedaco in dividir_texto_telegram(texto):
            self._chamar(
                "sendMessage",
                {"chat_id": int(chat_id), "text": pedaco},
                timeout=TIMEOUT_ENVIO_S)
        return True

    def send_message_id(self, chat_id, texto):
        """sendMessage devolvendo o message_id (pra
        apagar depois, ex.: link de autorizacao que
        o dono pediu no Telegram). None se falhar."""
        texto = limpar_token(texto, self._token).strip()
        if not texto:
            return None
        resultado = self._chamar(
            "sendMessage",
            {"chat_id": int(chat_id), "text": texto},
            timeout=TIMEOUT_ENVIO_S)
        if isinstance(resultado, dict):
            return resultado.get("message_id")
        return None

    def send_photo(self, chat_id, caminho_foto,
                   legenda=""):
        return self.send_photo_id(
            chat_id, caminho_foto, legenda) is not None

    def send_photo_id(self, chat_id, caminho_foto,
                      legenda=""):
        """sendPhoto devolvendo o message_id (reply do
        dono fecha a foto certa, v7.19.5)."""
        legenda = prefixar_ultron(
            limpar_token(legenda, self._token))[:1024]
        if not caminho_foto or \
                not os.path.isfile(caminho_foto):
            return None
        try:
            resultado = self._transporte_foto(
                self._token, "sendPhoto",
                {"chat_id": int(chat_id),
                 "caption": legenda},
                caminho_foto, TIMEOUT_ENVIO_S)
        except ErroTelegram:
            raise
        except Exception:
            raise ErroTelegram(MSG_TROPECO_GENERICO)
        if isinstance(resultado, dict):
            return resultado.get("message_id") or True
        return True


    def send_media_group(self, chat_id, itens):
        """Album ordenado (sendMediaGroup): itens =
        [(caminho, legenda)], 2-10 fotos, legenda
        em cada uma. Fora disso devolve False sem
        chamar a API (quem chama fatia em lotes)."""
        itens = [(c, prefixar_ultron(
                      limpar_token(l, self._token))[:1024])
                 for c, l in (itens or [])
                 if c and os.path.isfile(c)]
        if not 2 <= len(itens) <= 10:
            return False
        media = []
        arquivos = []
        for i, (caminho, legenda) in enumerate(itens):
            campo = "foto%d" % i
            media.append({
                "type": "photo",
                "media": "attach://%s" % campo,
                "caption": legenda})
            arquivos.append((
                campo, caminho,
                os.path.basename(caminho) or "print.png",
                "image/png"))
        try:
            self._transporte_grupo(
                self._token, "sendMediaGroup",
                {"chat_id": int(chat_id),
                 "media": json.dumps(media)},
                arquivos, TIMEOUT_ENVIO_S)
        except ErroTelegram:
            raise
        except Exception:
            raise ErroTelegram(MSG_TROPECO_GENERICO)
        return True

    def send_video(self, chat_id, caminho_video,
                   legenda=""):
        """Trecho curto (sendVideo). supports_streaming
        pra tocar no celular sem baixar inteiro."""
        legenda = prefixar_ultron(
            limpar_token(legenda, self._token))[:1024]
        if not caminho_video or \
                not os.path.isfile(caminho_video):
            return False
        try:
            self._transporte_foto(
                self._token, "sendVideo",
                {"chat_id": int(chat_id),
                 "caption": legenda,
                 "supports_streaming": "true"},
                caminho_video, TIMEOUT_VIDEO_S,
                campo="video",
                nome_arquivo="trecho.mp4",
                tipo_conteudo="video/mp4")
        except TypeError:
            # Transporte falso antigo (testes) sem os
            # kwargs novos: chama do jeito classico.
            try:
                self._transporte_foto(
                    self._token, "sendVideo",
                    {"chat_id": int(chat_id),
                     "caption": legenda,
                     "supports_streaming": "true"},
                    caminho_video, TIMEOUT_VIDEO_S)
            except ErroTelegram:
                raise
            except Exception:
                raise ErroTelegram(MSG_TROPECO_GENERICO)
        except ErroTelegram:
            raise
        except Exception:
            raise ErroTelegram(MSG_TROPECO_GENERICO)
        return True


# --------------------------------------- trava de instancia unica --

def _pasta_trava(pasta, pasta_trava=None):
    """Onde mora o arquivo de trava: pasta do usuario
    compartilhada entre copias (~/.cache/ultron), pra
    duas pastas do Ultron com o mesmo token tambem nao
    brigarem. ULTRON_TELEGRAM_TRAVA_DIR sobrescreve
    (testes). Sem cache gravavel, cai pra pasta do
    proprio Ultron."""
    candidatas = []
    if pasta_trava:
        candidatas.append(pasta_trava)
    ambiente = os.environ.get("ULTRON_TELEGRAM_TRAVA_DIR")
    if ambiente:
        candidatas.append(ambiente)
    candidatas.append(os.path.join(
        os.path.expanduser("~"), ".cache", "ultron"))
    candidatas.append(pasta or PASTA_ULTRON)
    for candidata in candidatas:
        try:
            os.makedirs(candidata, exist_ok=True)
            if os.path.isdir(candidata) \
                    and os.access(candidata, os.W_OK):
                return candidata
        except Exception:
            continue
    return pasta or PASTA_ULTRON


def caminho_trava(token, pasta=None, pasta_trava=None):
    """Arquivo de trava deste token: hash curto no nome,
    token nunca. Tokens diferentes nao se bloqueiam."""
    resumo = hashlib.sha256(
        str(token or "").encode("utf-8")).hexdigest()[:16]
    return os.path.join(
        _pasta_trava(pasta, pasta_trava),
        "telegram_polling_%s.lock" % resumo)


class TravaPolling(object):
    """Trava de arquivo (flock) do polling: so quem
    segura a trava chama getUpdates. Tentar e nao
    bloquear: quem nao pega espera e tenta de novo.
    O arquivo NUNCA e apagado (apagar com alguem
    segurando criaria um arquivo novo e duas travas).
    """

    def __init__(self, caminho):
        self.caminho = caminho
        self._fd = None

    @property
    def segurando(self):
        return self._fd is not None

    def tentar(self):
        """True se pegou a trava (ou se nao ha flock
        neste sistema: ai vale a guarda de thread)."""
        if self._fd is not None:
            return True
        if fcntl is None:
            return True
        try:
            fd = os.open(self.caminho,
                         os.O_RDWR | os.O_CREAT, 0o600)
        except Exception:
            # Sem conseguir criar a trava, nao travar o
            # bot pra sempre: escuta sem ela (o 409 com
            # espera longa continua protegendo).
            return True
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            # Outra copia esta escutando: fecha e espera.
            try:
                os.close(fd)
            except Exception:
                pass
            return False
        except Exception:
            try:
                os.close(fd)
            except Exception:
                pass
            return True
        self._fd = fd
        try:
            os.fchmod(fd, 0o600)
            os.ftruncate(fd, 0)
            # So o pid, pra diagnostico. Nada de token.
            os.write(fd, ("%d\n" % os.getpid()).encode())
        except Exception:
            pass
        return True

    def soltar(self):
        fd, self._fd = self._fd, None
        if fd is None:
            return
        try:
            if fcntl is not None:
                fcntl.flock(fd, fcntl.LOCK_UN)
        except Exception:
            pass
        try:
            os.close(fd)
        except Exception:
            pass


# ---------------------------------------------------------- servico --

def contexto_da_mensagem(mensagem):
    """Contexto do reply (v7.4.6): ele respondeu a uma
    foto/aviso? Era de pessoa sem nome? So marcadores
    curtos — o texto citado nao entra no roteamento
    (era o risco: a legenda citada virar comando)."""
    mensagem = mensagem or {}
    resposta_a = mensagem.get("reply_to_message") or {}
    citacao = mensagem.get("quote") or {}
    citado = " ".join(str(parte or "") for parte in (
        resposta_a.get("text"),
        resposta_a.get("caption"),
        citacao.get("text"))).lower()
    import unicodedata as _ud
    citado = "".join(
        c for c in _ud.normalize("NFKD", citado)
        if not _ud.combining(c))
    marcadores = (
        "desconhecido", "sem nome", "nao reconheci",
        "alguem entrou", "corpo sem rosto",
        "tem alguem", "pessoa no quarto",
        # v7.19.0 foto de confirmacao de identidade
        "e voce, senhor", "responde 'sou eu'",
        "nao sou eu",
        # v7.19.3 foto de confirmacao por comodo
        "sem certeza do nome", "pessoa na sala",
        "pessoas na sala")
    comodo_confirmacao = ""
    for comodo in (
            "sala", "entrada", "cozinha", "varanda",
            "garagem", "quintal", "corredor",
            "escritorio", "area", "portao", "quarto"):
        if ("na " + comodo) in citado or \
                ("no " + comodo) in citado:
            comodo_confirmacao = comodo
            break
    return {
        "origem": "telegram",
        "resposta_a": bool(resposta_a),
        "resposta_a_message_id": resposta_a.get(
            "message_id"),
        "resposta_a_foto": bool(
            resposta_a.get("photo")),
        "resposta_a_desconhecido": bool(
            resposta_a and any(
                m in citado for m in marcadores)),
        "comodo_confirmacao": comodo_confirmacao,
    }


def _estado_padrao():
    return {
        "ligado": False,
        "avisos": True,
        "chat_id": None,
        "nome_pareado": "",
        "username_pareado": "",
        "bot_username": "",
        "codigo_pareamento": "",
        "codigo_expira": 0,
        "tentativas_codigo": 0,
        "trava_codigo": {},
        "offset": 0,
        "fila_avisos": [],
        "ultimo_aviso_texto": "",
        "ultimo_aviso_quando": 0,
        "ultimo_erro": "",
    }


class ServicoTelegram(object):
    """Dono do bot: estado, pareamento, polling e avisos.

    ao_receber_mensagem(texto): mensagem do dono ja
    pareado; pode devolver a resposta (testes/caminho
    direto) ou None (o entalho responde depois, pelo
    mesmo caminho da Conversa, via enviar_resposta).
    ao_evento(dict): pareou/despareou/ligou/erro etc,
    pra tela Celular se atualizar. Nunca carrega token.
    """

    def __init__(self, pasta=None, ao_receber_mensagem=None,
                 ao_evento=None, cliente_factory=None,
                 relogio=None, agora_dt=None,
                 pasta_trava=None):
        self.pasta = pasta or PASTA_ULTRON
        self.pasta_trava = pasta_trava
        self.ao_receber_mensagem = ao_receber_mensagem
        self.ao_evento = ao_evento
        self._cliente_factory = cliente_factory or (
            lambda token: ClienteTelegram(token))
        self._relogio = relogio or time.time
        self._agora_dt = agora_dt or datetime.now
        self._lock = threading.RLock()
        self._parar = threading.Event()
        self._thread = None
        self._cliente = None
        # v7.1.3: trava de instancia unica + tropeco so
        # enquanto acontece. _erro_vigente nasce False:
        # erro salvo de sessao anterior (o 409 cru do
        # print) nao volta pra tela.
        self._trava = None
        self._aguardando_trava = False
        self._reiniciar_pendente = False
        self._erro_vigente = False
        self._erro_tipo = ""
        self.estado = self._carregar_estado()
        # v7.5.4: aprovados/pedidos (arquivo local 600,
        # preservado na atualizacao). Sem o modulo,
        # ninguem alem do dono entra — nunca o contrario.
        self.privado = None
        if telegram_privado is not None:
            try:
                self.privado = telegram_privado.ListaPrivada(
                    pasta=self.pasta, relogio=self._relogio)
            except Exception:
                self.privado = None

    # ----- estado local (600: tem chat_id e codigo) -----
    def _carregar_estado(self):
        estado = _estado_padrao()
        try:
            with open(_caminho(self.pasta, ARQUIVO_ESTADO),
                      "r", encoding="utf-8") as f:
                dados = json.load(f)
            if isinstance(dados, dict):
                for chave in estado:
                    if chave in dados:
                        estado[chave] = dados[chave]
        except Exception:
            pass
        return estado

    def _salvar_estado(self):
        try:
            _escrever_600(
                _caminho(self.pasta, ARQUIVO_ESTADO),
                json.dumps(self.estado,
                           ensure_ascii=False).encode("utf-8"))
        except Exception:
            pass

    def _emitir(self, tipo, **extra):
        if self.ao_evento is None:
            return
        evento = {"tipo": tipo}
        evento.update(extra)
        try:
            self.ao_evento(evento)
        except Exception:
            pass

    # ----- leitura segura pra tela -----
    def estado_publico(self):
        with self._lock:
            return {
                "ligado": bool(self.estado.get("ligado")),
                "rodando": bool(
                    self._thread is not None
                    and self._thread.is_alive()),
                "tem_token": tem_token(self.pasta),
                "pareado": self.estado.get("chat_id")
                is not None,
                "nome_pareado":
                    self.estado.get("nome_pareado") or "",
                "username_pareado":
                    self.estado.get("username_pareado") or "",
                "bot_username":
                    self.estado.get("bot_username") or "",
                "avisos": bool(self.estado.get("avisos", True)),
                "codigo_pendente": bool(
                    self._codigo_vigente()),
                # So tropeco ACONTECENDO agora, e sempre
                # traduzido: erro velho/cru salvo nao
                # aparece (v7.1.3, print do Carlos).
                "ultimo_erro": (
                    traduzir_erro_telegram(
                        self.estado.get("ultimo_erro") or "")
                    if self._erro_vigente else ""),
                "aguardando_outra_instancia":
                    bool(self._aguardando_trava),
                "escutando": bool(
                    self._trava is not None
                    and self._trava.segurando
                    and self._thread is not None
                    and self._thread.is_alive()),
                # v7.5.4: bot privado na tela Celular
                # (rotulo curto, sem segredo nenhum).
                "aprovados": self._rotulos_privados(
                    "aprovados"),
                "pedidos_pendentes":
                    self._rotulos_privados("pendentes"),
            }

    def _rotulos_privados(self, chave):
        if self.privado is None:
            return []
        try:
            pessoas = (self.privado.aprovados()
                       if chave == "aprovados"
                       else self.privado.pendentes())
            return [telegram_privado.rotulo_pessoa(p)
                    for p in pessoas]
        except Exception:
            return []

    def papel_chat(self, chat_id):
        """'dono', 'aprovado' ou 'estranho' (v7.5.4)."""
        dono_id = self.estado.get("chat_id")
        if dono_id is not None:
            try:
                if int(chat_id) == int(dono_id):
                    return "dono"
            except Exception:
                pass
        if self.privado is not None and \
                self.privado.eh_aprovado(chat_id):
            return "aprovado"
        return "estranho"

    def apagar_mensagem(self, chat_id, message_id):
        """Apaga uma mensagem do chat (v7.9.4, chave
        pelo Telegram). True/False, nunca levanta,
        nunca registra texto/valor. Sem cliente ou
        sem message_id: False (quem chama avisa pra
        apagar manualmente)."""
        if chat_id is None or message_id is None:
            return False
        cliente = self._obter_cliente()
        if cliente is None or not hasattr(
                cliente, "delete_message"):
            return False
        try:
            return bool(cliente.delete_message(
                chat_id, message_id))
        except Exception:
            return False

    def _segredo_detectado(self, texto):
        """Deteccao cedo (v7.9.4), antes de qualquer
        encaminhamento: padroes existentes do
        segredo_conversa + token do bot. Devolve o
        dict interno ou None; o valor nunca sai
        daqui em frase/log — so o servico importa
        pra decidir a excecao do token do bot."""
        if detectar_token(texto):
            return {"servico": "telegram",
                    "tipo": "telegram"}
        if segredo_conversa is not None:
            try:
                return segredo_conversa.detectar(texto)
            except Exception:
                return None
        return None

    def texto_estado_curto(self):
        publico = self.estado_publico()
        if not publico["tem_token"]:
            return "Sem token"
        if not publico["ligado"]:
            return "Desligado"
        if publico["aguardando_outra_instancia"]:
            return "Esperando a outra cópia"
        if publico["pareado"]:
            return "Pareado"
        return "Aguardando pareamento"

    # ----- codigo de pareamento -----
    def _codigo_vigente(self):
        codigo = str(self.estado.get("codigo_pareamento")
                     or "")
        if not codigo:
            return ""
        if self._relogio() > float(
                self.estado.get("codigo_expira") or 0):
            return ""
        return codigo

    def gerar_codigo_pareamento(self):
        """Codigo novo de 6 digitos, valido por 10 min.
        So a tela do Ultron mostra; nunca vai pro chat,
        Diario ou correio."""
        with self._lock:
            codigo = "%06d" % secrets.randbelow(1000000)
            self.estado["codigo_pareamento"] = codigo
            self.estado["codigo_expira"] = (
                self._relogio() + CODIGO_VALIDADE_S)
            self.estado["tentativas_codigo"] = 0
            # Dono na tela do PC gerando codigo novo
            # e presenca fisica: limpa a trava.
            self.estado["trava_codigo"] = {}
            self._salvar_estado()
            return codigo

    def codigo_atual(self):
        """Codigo vigente pra tela mostrar (gera um se
        nao houver e ainda nao pareou)."""
        with self._lock:
            if self.estado.get("chat_id") is not None:
                return ""
            vigente = self._codigo_vigente()
            if vigente:
                return vigente
            return self.gerar_codigo_pareamento()

    # ----- ligar/desligar -----
    def _obter_cliente(self):
        token = obter_token(self.pasta)
        if not token:
            return None
        if self._cliente is None:
            self._cliente = self._cliente_factory(token)
        return self._cliente

    def recarregar_token(self):
        """Token trocado na tela: cliente novo na proxima
        chamada (o pareamento fica: o chat_id do dono e
        o mesmo em outro bot)."""
        with self._lock:
            self._cliente = None

    def definir_ligado(self, ligado):
        """(ok, mensagem em personagem). Ligar exige
        token guardado; desligar para o polling."""
        with self._lock:
            if ligado:
                if not tem_token(self.pasta):
                    return False, (
                        "Pra ligar o bot eu preciso do "
                        "token primeiro, Senhor — cria o "
                        "bot no @BotFather e cola o token "
                        "no campo aqui da tela Celular.")
                self.estado["ligado"] = True
                self.estado["ultimo_erro"] = ""
                self._erro_vigente = False
                self._erro_tipo = ""
                self._salvar_estado()
                self._iniciar_thread()
                if self.estado.get("chat_id") is None:
                    self.codigo_atual()
                self._emitir("ligou")
                return True, (
                    "Bot do Telegram ligado, Senhor. "
                    + ("Já estamos pareados: pode me "
                       "chamar pelo celular."
                       if self.estado.get("chat_id")
                       is not None else
                       "Manda o código de pareamento que "
                       "está na tela pro bot, no celular, "
                       "que eu reconheço você."))
            self.estado["ligado"] = False
            self._salvar_estado()
            self._parar_thread()
            self._emitir("desligou")
            return True, ("Bot do Telegram desligado, "
                          "Carlos. Pelo celular eu fico "
                          "quieto até você ligar de novo.")

    def iniciar_se_ligado(self):
        """Abertura do Ultron: religa sozinho se estava
        ligado (e tem token). Nunca liga por conta."""
        with self._lock:
            if self.estado.get("ligado") and tem_token(
                    self.pasta):
                self._iniciar_thread()
                return True
            return False

    def _iniciar_thread(self):
        """Uma thread de polling so, sempre (v7.1.3).
        Se a velha ainda esta morrendo (long poll de ate
        ~35 s), nao nasce outra por cima — era assim que
        desligar/ligar rapido e trocar o token criavam
        dois getUpdates brigando (409). Marca reinicio
        pendente e o supervisor religa quando a velha
        sair de verdade."""
        with self._lock:
            if self._thread is not None \
                    and self._thread.is_alive():
                if self._parar.is_set():
                    self._reiniciar_pendente = True
                return
            self._reiniciar_pendente = False
            self._parar.clear()
            self._thread = threading.Thread(
                target=self._supervisor_polling, daemon=True,
                name="ultron-telegram")
            self._thread.start()

    def _supervisor_polling(self):
        try:
            self._loop_polling()
        finally:
            with self._lock:
                if self._thread is threading.current_thread():
                    self._thread = None
                reiniciar = bool(
                    self._reiniciar_pendente
                    and self.estado.get("ligado"))
                self._reiniciar_pendente = False
            if reiniciar:
                # A velha morreu e soltou a trava: agora
                # sim nasce a nova, sem sobreposicao.
                self._iniciar_thread()

    def _parar_thread(self):
        with self._lock:
            self._reiniciar_pendente = False
            self._parar.set()
            thread = self._thread
            # NAO apaga self._thread se ela segue viva:
            # apagar era o que deixava nascer outra por
            # cima. O supervisor limpa ao sair.
        if thread is not None and thread.is_alive() \
                and thread is not threading.current_thread():
            thread.join(timeout=2)

    def parar(self):
        """Fechar/reiniciar o Ultron: para a thread sem
        mudar o interruptor salvo."""
        self._parar_thread()

    def definir_avisos(self, ligados):
        with self._lock:
            self.estado["avisos"] = bool(ligados)
            self._salvar_estado()
            self._emitir("avisos", ligados=bool(ligados))
            return bool(ligados)

    def desparear(self):
        """Esquece o chat pareado e gera codigo novo.
        O bot continua ligado, mas so obedece quem
        parear de novo com o codigo da tela."""
        with self._lock:
            self.estado["chat_id"] = None
            self.estado["nome_pareado"] = ""
            self.estado["username_pareado"] = ""
            self._salvar_estado()
            # v7.5.4: dono novo nao herda aprovados.
            if self.privado is not None:
                try:
                    self.privado.limpar_tudo()
                except Exception:
                    pass
            codigo = self.gerar_codigo_pareamento()
            self._emitir("despareou")
            return codigo

    # ----- envio -----
    def enviar_resposta(self, texto):
        """Resposta pro dono pareado: vai sempre (ele
        pediu), mesmo de madrugada. Aviso, foto e
        video continuam so pra ele."""
        return self.enviar_resposta_para(
            self.estado.get("chat_id"), texto)

    def enviar_resposta_para(self, chat_id, texto):
        """Resposta pro chat de quem pediu (v7.5.4):
        dono ou aprovado. Estranho NUNCA recebe nada
        por aqui — nem confirmacao de que o bot existe
        pra ele."""
        with self._lock:
            ligado = bool(self.estado.get("ligado"))
        if chat_id is None or not ligado:
            return False
        if self.papel_chat(chat_id) == "estranho":
            return False
        cliente = self._obter_cliente()
        if cliente is None:
            return False
        try:
            enviado = bool(
                cliente.send_message(chat_id, texto))
        except ErroTelegram as exc:
            self._registrar_erro(
                str(exc), codigo=getattr(exc, "codigo", None),
                tipo="envio")
            return False
        if enviado and self._erro_tipo in ("envio", "rede"):
            # Envio voltou: tropeco de envio/rede acabou.
            # Conflito de polling nao se resolve enviando.
            self._limpar_erro()
        return enviado

    def enviar_link_dono(self, texto):
        """Mensagem sensivel pedida pelo dono (link
        de autorizacao): SO pro chat pareado dele,
        nunca aprovado/grupo/estranho. Devolve
        message_id pra apagar ao conectar."""
        with self._lock:
            ligado = bool(self.estado.get("ligado"))
            dono_id = self.estado.get("chat_id")
        if not ligado or dono_id is None:
            return None
        if self.papel_chat(dono_id) != "dono":
            return None
        cliente = self._obter_cliente()
        if cliente is None or not hasattr(
                cliente, "send_message_id"):
            return None
        try:
            return cliente.send_message_id(
                dono_id, texto)
        except ErroTelegram:
            return None

    def apagar_link_dono(self, message_id):
        """Apaga a mensagem do link no chat do dono."""
        dono_id = self.estado.get("chat_id")
        if dono_id is None or message_id is None:
            return False
        return self.apagar_mensagem(
            dono_id, message_id)

    def enviar_aviso(self, texto, urgente=False):
        """Aviso importante pro celular. Devolve
        'enviado', 'enfileirado' (madrugada, nao
        urgente: espera a manha) ou 'nao' (desligado,
        sem pareamento ou interruptor de avisos off)."""
        texto = limpar_token(texto).strip()
        if not texto:
            return "nao"
        with self._lock:
            if not self.estado.get("ligado") \
                    or self.estado.get("chat_id") is None \
                    or not self.estado.get("avisos", True):
                return "nao"
            # v7.4.8: outra instancia/reinicio pode ter
            # mandado este aviso e gravado no disco;
            # memoria velha nao repete (stand-by 3x).
            try:
                disco = self._carregar_estado()
                if float(disco.get(
                        "ultimo_aviso_quando") or 0) > \
                        float(self.estado.get(
                            "ultimo_aviso_quando") or 0):
                    self.estado["ultimo_aviso_texto"] = \
                        disco.get("ultimo_aviso_texto") \
                        or ""
                    self.estado["ultimo_aviso_quando"] = \
                        disco.get("ultimo_aviso_quando")
            except Exception:
                pass
            agora = float(self._relogio())
            if texto == self.estado.get(
                    "ultimo_aviso_texto") and \
                    0 <= agora - float(self.estado.get(
                        "ultimo_aviso_quando") or 0) < 300:
                return "duplicado"
            self.estado["ultimo_aviso_texto"] = texto
            self.estado["ultimo_aviso_quando"] = agora
            self._salvar_estado()
            if not urgente and em_madrugada(self._agora_dt()):
                fila = self.estado.get("fila_avisos") or []
                if not any(item.get("texto") == texto
                           for item in fila
                           if isinstance(item, dict)):
                    fila.append({
                        "texto": texto,
                        "urgente": False,
                        "quando": self._relogio()})
                    self.estado["fila_avisos"] = \
                        fila[-MAX_FILA_AVISOS:]
                    self._salvar_estado()
                return "enfileirado"
        return "enviado" if self.enviar_resposta(texto) \
            else "nao"

    def enviar_foto_resposta(self, caminho_foto,
                             legenda=""):
        """Foto pedida pelo dono: resposta, vai sempre
        (ele pediu) pro chat pareado — sem interruptor
        de avisos nem espera da madrugada. Devolve
        True/False; falhou, quem chama confessa."""
        legenda = limpar_token(legenda).strip()
        with self._lock:
            if not self.estado.get("ligado") or \
                    self.estado.get("chat_id") is None:
                return False
            chat_id = self.estado.get("chat_id")
        cliente = self._obter_cliente()
        if cliente is None:
            return False
        try:
            return bool(cliente.send_photo(
                chat_id, caminho_foto, legenda))
        except ErroTelegram as exc:
            self._registrar_erro(
                str(exc), codigo=getattr(exc, "codigo",
                                         None),
                tipo="envio")
            return False

    def enviar_album_resposta(self, itens):
        """Album de prints pedido pelo dono: lotes
        ordenados de ate 10 (sendMediaGroup), resto
        de 1 vai sendPhoto, tudo so pro chat
        pareado. Lote que falhar tenta foto a foto
        na mesma ordem. Devolve dict honesto
        {enviadas, total, lotes, falhas:[indices]}
        — quem chama confessa e usa a reserva."""
        itens = [(c, limpar_token(l).strip())
                 for c, l in (itens or []) if c]
        resultado = {"enviadas": 0,
                     "total": len(itens),
                     "lotes": 0, "falhas": []}
        if not itens:
            return resultado
        with self._lock:
            if not self.estado.get("ligado") or \
                    self.estado.get("chat_id") is None:
                resultado["falhas"] = list(
                    range(len(itens)))
                return resultado
            chat_id = self.estado.get("chat_id")
        cliente = self._obter_cliente()
        if cliente is None:
            resultado["falhas"] = list(
                range(len(itens)))
            return resultado
        for inicio in range(0, len(itens), 10):
            lote = itens[inicio:inicio + 10]
            resultado["lotes"] += 1
            try:
                if len(lote) == 1:
                    ok = bool(cliente.send_photo(
                        chat_id, lote[0][0],
                        lote[0][1]))
                else:
                    ok = bool(cliente.send_media_group(
                        chat_id, lote))
            except ErroTelegram as exc:
                self._registrar_erro(
                    str(exc),
                    codigo=getattr(exc, "codigo", None),
                    tipo="envio")
                ok = False
            except Exception:
                ok = False
            if ok:
                resultado["enviadas"] += len(lote)
                continue
            # Lote falhou: foto a foto, mesma ordem,
            # pra nao perder o pacote inteiro.
            for j, (caminho, legenda) in \
                    enumerate(lote):
                try:
                    foi = bool(cliente.send_photo(
                        chat_id, caminho, legenda))
                except Exception:
                    foi = False
                if foi:
                    resultado["enviadas"] += 1
                else:
                    resultado["falhas"].append(
                        inicio + j)
        return resultado

    def enviar_video_resposta(self, caminho_video,
                              legenda=""):
        """Trecho do video ao vivo que ELE pediu:
        resposta, vai sempre pro chat pareado — sem
        interruptor de avisos nem madrugada, e nunca
        pra outro chat. True/False; falhou, quem chama
        confessa e para (video_telegram)."""
        legenda = limpar_token(legenda).strip()
        with self._lock:
            if not self.estado.get("ligado") or \
                    self.estado.get("chat_id") is None:
                return False
            chat_id = self.estado.get("chat_id")
        cliente = self._obter_cliente()
        if cliente is None:
            return False
        try:
            return bool(cliente.send_video(
                chat_id, caminho_video, legenda))
        except ErroTelegram as exc:
            self._registrar_erro(
                str(exc), codigo=getattr(exc, "codigo",
                                         None),
                tipo="envio")
            return False

    def enviar_foto_aviso(self, caminho_foto, legenda="",
                          urgente=False):
        """Foto de aviso (desconhecido na camera) so pro
        chat pareado. Madrugada sem urgencia: enfileira
        so o texto da legenda, foto nao espera na fila.
        Devolve 'enviado'/'enfileirado'/'nao'."""
        legenda = limpar_token(legenda).strip()
        with self._lock:
            if not self.estado.get("ligado") \
                    or self.estado.get("chat_id") is None \
                    or not self.estado.get("avisos", True):
                return "nao"
            chat_id = self.estado.get("chat_id")
            madrugada = em_madrugada(self._agora_dt())
        if not urgente and madrugada:
            return self.enviar_aviso(legenda,
                                     urgente=False)
        cliente = self._obter_cliente()
        if cliente is None:
            return "nao"
        try:
            enviado = bool(cliente.send_photo(
                chat_id, caminho_foto, legenda))
        except ErroTelegram as exc:
            self._registrar_erro(
                str(exc), codigo=getattr(exc, "codigo",
                                         None),
                tipo="envio")
            # Foto falhou: texto ainda avisa.
            return self.enviar_aviso(legenda,
                                     urgente=urgente)
        return "enviado" if enviado else "nao"

    def enviar_foto_aviso_id(self, caminho_foto,
                             legenda="",
                             urgente=False):
        """Igual enviar_foto_aviso, devolvendo
        (estado, message_id) pra amarrar o reply a
        foto de confirmacao certa (v7.19.5)."""
        legenda = limpar_token(legenda).strip()
        with self._lock:
            if not self.estado.get("ligado") \
                    or self.estado.get("chat_id") is None \
                    or not self.estado.get("avisos", True):
                return "nao", None
            chat_id = self.estado.get("chat_id")
            madrugada = em_madrugada(self._agora_dt())
        if not urgente and madrugada:
            return self.enviar_aviso(
                legenda, urgente=False), None
        cliente = self._obter_cliente()
        if cliente is None:
            return "nao", None
        try:
            if hasattr(cliente, "send_photo_id"):
                mensagem_id = cliente.send_photo_id(
                    chat_id, caminho_foto, legenda)
            else:
                mensagem_id = True if cliente.send_photo(
                    chat_id, caminho_foto, legenda) \
                    else None
        except ErroTelegram as exc:
            self._registrar_erro(
                str(exc), codigo=getattr(exc, "codigo",
                                         None),
                tipo="envio")
            return self.enviar_aviso(
                legenda, urgente=urgente), None
        if mensagem_id is None:
            return "nao", None
        return "enviado", mensagem_id

    def _despachar_fila_avisos(self):
        if em_madrugada(self._agora_dt()):
            return 0
        with self._lock:
            fila = list(self.estado.get("fila_avisos") or [])
            if not fila:
                return 0
            self.estado["fila_avisos"] = []
            self._salvar_estado()
        enviados = 0
        for item in fila:
            texto = (item.get("texto")
                     if isinstance(item, dict) else "")
            if texto and self.enviar_resposta(texto):
                enviados += 1
        return enviados

    def _registrar_erro(self, mensagem, codigo=None,
                        tipo="geral"):
        """Guarda o tropeco JA traduzido e marca vigente:
        a tela so mostra enquanto ele estiver
        acontecendo (v7.1.3)."""
        amigavel = traduzir_erro_telegram(mensagem, codigo)
        with self._lock:
            self.estado["ultimo_erro"] = amigavel[:200]
            self._erro_vigente = True
            self._erro_tipo = tipo
            self._salvar_estado()
        self._emitir("erro", mensagem=amigavel)

    def _limpar_erro(self):
        """Resolveu: o tropeco some da tela (e do estado
        salvo), sem ficar assombrando como 'ultimo
        tropeco' pra sempre."""
        with self._lock:
            tinha = self._erro_vigente or bool(
                self.estado.get("ultimo_erro"))
            self._erro_vigente = False
            self._erro_tipo = ""
            if self.estado.get("ultimo_erro"):
                self.estado["ultimo_erro"] = ""
                self._salvar_estado()
        if tinha:
            self._emitir("erro_resolvido")

    # ----- recebimento (nucleo testavel) -----
    def processar_update(self, update):
        """Um update da API. Devolve a acao: 'pareou',
        'mensagem', 'mensagem_aprovado', 'comando_dono',
        'so_dono', 'pedido_aprovacao', 'ajuda',
        'ignorado' ou 'codigo_errado'. Estranho e
        codigo errado sao silencio total pra quem
        mandou: nenhuma resposta sai pra ele (o pedido
        de aprovacao vai so pro dono, 1 vez)."""
        if not isinstance(update, dict):
            return "ignorado"
        mensagem = update.get("message") or {}
        chat = mensagem.get("chat") or {}
        chat_id = chat.get("id")
        texto = str(mensagem.get("text")
                    or mensagem.get("caption")
                    or "").strip()
        message_id = mensagem.get("message_id")
        # Chave pelo Telegram (v7.9.4): deteccao CEDO,
        # antes de eco/log/diario/roteador/cerebro.
        # Grupo/canal nunca aceita: apaga se der e
        # ignora em silencio, sem guardar nada.
        if chat.get("type") not in (None, "private"):
            if texto and self._segredo_detectado(texto):
                self.apagar_mensagem(
                    chat_id, message_id)
            return "ignorado"
        if chat_id is None or not texto:
            return "ignorado"
        remetente = mensagem.get("from") or {}

        with self._lock:
            pareado_id = self.estado.get("chat_id")

        if pareado_id is not None:
            contexto = contexto_da_mensagem(mensagem)
            contexto["chat_id"] = int(chat_id)
            contexto["nome"] = str(
                remetente.get("first_name") or "")[:60]
            contexto["username"] = str(
                remetente.get("username") or "")[:60]
            contexto["message_id"] = message_id
            contexto["tipo_chat"] = chat.get("type") \
                or "private"
            papel = self.papel_chat(chat_id)
            contexto["papel"] = papel
            det = self._segredo_detectado(texto)
            if det and papel == "dono" and \
                    _eh_muse_sem_segredo_isolado(texto):
                # Orientacao da Muse mencionando
                # chave/token: nao apaga, nao coleta,
                # nao pede chave (v7.10.6). Segredo
                # isolado do dono segue o cofre.
                det = None
            if det:
                # Apaga na hora, seja de quem for:
                # segredo nao fica no chat. So o dono
                # privado segue pro cofre (entalho).
                apagada = self.apagar_mensagem(
                    int(chat_id), message_id)
                contexto["segredo_telegram"] = True
                contexto["mensagem_apagada"] = apagada
                if papel == "estranho":
                    # Silencio total: sem resposta, sem
                    # guardar, sem pedido de aprovacao.
                    return "ignorado"
                if papel == "aprovado":
                    # Barrado, sem guardar nem ecoar.
                    if telegram_privado is not None:
                        self.enviar_resposta_para(
                            int(chat_id),
                            telegram_privado.FRASE_SO_DONO)
                    return "segredo_barrado"
                if det.get("servico") == "telegram":
                    # Token do proprio bot: excecao
                    # mantida, nao guarda nem troca
                    # pelo Telegram (tela Celular/PC).
                    if chave_telegram is not None:
                        frase = chave_telegram. \
                            com_avisos(
                                chave_telegram.
                                FRASE_TOKEN_BOT,
                                apagada)
                    else:
                        frase = (
                            "Isso é o token do meu bot, "
                            "Senhor: pelo Telegram não "
                            "guardo. Cola no campo "
                            "mascarado da tela Celular, "
                            "no PC.")
                    self.enviar_resposta(frase)
                    return "segredo_barrado"
                return self._mensagem_do_dono(
                    texto, contexto=contexto)
            if papel == "dono":
                return self._mensagem_do_dono(
                    texto, contexto=contexto)
            if papel == "aprovado":
                return self._mensagem_do_aprovado(
                    texto, int(chat_id), contexto=contexto)
            return self._mensagem_de_estranho(
                int(chat_id), remetente)

        # Sem pareamento, segredo nao pareia nem
        # guarda: apaga se der e silencio.
        if self._segredo_detectado(texto):
            self.apagar_mensagem(chat_id, message_id)
            return "ignorado"

        # Ainda nao pareado: so o codigo da tela pareia.
        candidato = texto
        if candidato.lower().startswith("/start"):
            candidato = candidato[6:].strip()
        candidato = candidato.replace("-", "").replace(" ", "")
        with self._lock:
            # v7.12.2 trava de tentativas (licao
            # PIN): trancado, nem o codigo certo
            # entra ate a espera acabar. Silencio
            # pro estranho, como sempre.
            try:
                import trava_tentativas as _trava
                _trava_estado = self.estado.get(
                    "trava_codigo") or {}
                if _trava.bloqueado(
                        _trava_estado,
                        agora=self._relogio()):
                    return "codigo_trancado"
            except Exception:
                _trava = None
            vigente = self._codigo_vigente()
            if vigente and candidato == vigente:
                self.estado["chat_id"] = int(chat_id)
                self.estado["nome_pareado"] = str(
                    remetente.get("first_name") or "")[:60]
                self.estado["username_pareado"] = str(
                    remetente.get("username") or "")[:60]
                self.estado["codigo_pareamento"] = ""
                self.estado["codigo_expira"] = 0
                self.estado["tentativas_codigo"] = 0
                self.estado["trava_codigo"] = {}
                self._salvar_estado()
                nome = self.estado["nome_pareado"]
            elif vigente and re.fullmatch(r"\d{6}", candidato):
                tentativas = int(
                    self.estado.get("tentativas_codigo")
                    or 0) + 1
                self.estado["tentativas_codigo"] = tentativas
                if tentativas >= MAX_TENTATIVAS_CODIGO:
                    # Codigo queimado: so um novo, gerado
                    # na tela, pareia daqui pra frente.
                    self.estado["codigo_pareamento"] = ""
                    self.estado["codigo_expira"] = 0
                    # v7.12.2: espera CRESCENTE
                    # (15, 30, 60 min...) + alerta de
                    # insistencia 1x por episodio.
                    try:
                        import trava_tentativas \
                            as _trava2
                        _estado_trava = \
                            _trava2.estado_novo()
                        _antes = self.estado.get(
                            "trava_codigo") or {}
                        _estado_trava["nivel"] = int(
                            _antes.get("nivel")
                            or 0)
                        _estado_trava["alertado"] = \
                            bool(_antes.get(
                                "alertado"))
                        for _ in range(
                                MAX_TENTATIVAS_CODIGO):
                            _res_trava = _trava2.\
                                registrar_falha(
                                    _estado_trava,
                                    agora=self.
                                    _relogio())
                        self.estado["trava_codigo"] = \
                            _estado_trava
                        if _res_trava.get("alertar"):
                            self._emitir(
                                "codigo_insistencia",
                                espera_s=_res_trava.
                                get("espera_s") or 0)
                    except Exception:
                        pass
                self._salvar_estado()
                return "codigo_errado"
            else:
                return "ignorado"
        self._emitir("pareou", nome=nome)
        self.enviar_resposta(
            "Pareado, %s. Sou eu, o Ultron da sua casa — "
            "agora você fala comigo daqui do celular "
            "igualzinho à Conversa do PC: pede, pergunta, "
            "manda 'atualiza o pc', o que for. Este bot "
            "é privado: só você manda, e outro só usa se "
            "você aprovar o pedido dele aqui "
            "('aprova <id>'). Estranho eu ignoro em "
            "silêncio." % NOME_DONO)
        return "pareou"

    def _mensagem_do_dono(self, texto, contexto=None):
        limpo = texto.strip()
        baixo = limpo.lower()
        if (contexto or {}).get("segredo_telegram"):
            # Chave do dono (v7.9.4): ja apagada no
            # processar_update. Nao vira comando barra,
            # ajuda nem comando do bot privado: vai
            # direto pro entalho, que guarda no cofre
            # e testa uma por vez, sem eco/cerebro.
            pass
        elif detectar_token(limpo):
            # Token do bot nunca entra na Conversa/
            # Diario nem e guardado pelo Telegram
            # (v7.9.4): apaga a mensagem e recusa sem
            # ecoar. Segunda trava do processar_update.
            ctx = contexto or {}
            apagada = self.apagar_mensagem(
                ctx.get("chat_id"),
                ctx.get("message_id"))
            if chave_telegram is not None:
                frase = chave_telegram.com_avisos(
                    chave_telegram.FRASE_TOKEN_BOT,
                    apagada)
            else:
                frase = ("Token aqui não, %s — nem pelo "
                         "Telegram. Ele só é colado no "
                         "campo mascarado da tela "
                         "Celular, no PC. Não guardei "
                         "nem repeti nada." % NOME_DONO)
            self.enviar_resposta(frase)
            return "segredo_barrado"
        # Menu de comandos (v7.5.4): /comando e atalho
        # local pra frase natural equivalente, sem
        # cerebro. Desconhecido nao cai no cerebro.
        # Segredo do dono pula tudo isso (v7.9.4).
        _segredo = bool((contexto or {}).get(
            "segredo_telegram"))
        _muse = _eh_muse_sem_segredo_isolado(limpo)
        barra = None
        if telegram_privado is not None \
                and not _segredo and not _muse:
            barra = telegram_privado.\
                reconhecer_comando_barra(limpo)
        if barra is not None:
            if barra.get("desconhecido"):
                self.enviar_resposta(
                    "Não conheço esse comando, %s. "
                    "Manda /ajuda que eu listo os que "
                    "valem." % NOME_DONO)
                return "comando_desconhecido"
            if barra.get("comando") == "ajuda":
                self.enviar_resposta(
                    telegram_privado.texto_ajuda_barra(
                        "dono"))
                return "ajuda"
            limpo = barra.get("frase") or limpo
            if contexto is not None:
                contexto["comando_barra"] = \
                    barra.get("comando")
        elif baixo == "ajuda" and not _segredo \
                and not _muse:
            if telegram_privado is not None:
                self.enviar_resposta(
                    telegram_privado.texto_ajuda_barra(
                        "dono"))
            else:
                self.enviar_resposta(
                    "Às ordens, %s." % NOME_DONO)
            return "ajuda"
        elif baixo.startswith("/") and not _segredo \
                and not _muse:
            limpo = limpo[1:].strip()
            if not limpo:
                return "ignorado"
        # Bot privado (v7.5.4): aprovar/recusar/revogar/
        # listar e local, instantaneo, sem cerebro — e
        # nao rouba conversa comum ('aprova o
        # orcamento' nao e comando, ver telegram_
        # privado.reconhecer_comando_dono).
        # v7.12.5: tablet Samsung local neste
        # handler, antes de privado/callback/cerebro.
        if not _segredo and not _muse and \
                self._atender_tablet_telegram(limpo):
            return "tablet_samsung"
        privado = (None if (_segredo or _muse)
                   else self.comando_dono_local(limpo))
        if privado is not None:
            resposta_privado, evento = privado
            self.enviar_resposta(resposta_privado)
            self._emitir(evento.get("tipo") or "privado",
                         pessoa=evento.get("pessoa") or "",
                         chat_id=evento.get("chat_id"),
                         ok=bool(evento.get("ok")))
            return "comando_dono"
        resposta = None
        if self.ao_receber_mensagem is not None:
            try:
                # v7.4.6: contexto do reply junto; callback
                # antigo (so texto) continua valendo.
                import inspect as _inspect
                try:
                    parametros = _inspect.signature(
                        self.ao_receber_mensagem).parameters
                    aceita_contexto = len(parametros) >= 2 \
                        or any(p.kind == p.VAR_POSITIONAL
                               for p in
                               parametros.values())
                except (TypeError, ValueError):
                    aceita_contexto = False
                if aceita_contexto:
                    resposta = self.ao_receber_mensagem(
                        limpo, contexto or {})
                else:
                    resposta = self.ao_receber_mensagem(
                        limpo)
            except Exception:
                resposta = None
        if resposta:
            self.enviar_resposta(str(resposta))
        return "mensagem"

    def _atender_tablet_telegram(self, texto):
        """Teste/pareamento do tablet do dono (v7.12.6).

        Local deterministico NESTE handler: ack na
        hora, executor em thread (rede demora) e
        relatorio de sucesso/falha neste chat. Nunca
        cerebro, nunca senha/PIN/forca bruta (limites
        no tablet_samsung.py). True se atendeu."""
        try:
            import tablet_samsung as _tab
            # v7.12.6: pareamento primeiro; codigo
            # nunca pelo Telegram.
            pedido_par = _tab.reconhecer_pareamento(
                texto)
            if pedido_par:
                tipo_par = pedido_par.get("tipo")
                if tipo_par == \
                        "tablet_samsung_parear_negado":
                    self.enviar_resposta(
                        "Beleza, Senhor. Não pareio "
                        "o tablet agora. Não mexi "
                        "em nada.")
                elif tipo_par == \
                        "tablet_samsung_parear_guia":
                    self.enviar_resposta(
                        _tab.texto_guia_pareamento())
                else:
                    self.enviar_resposta(
                        _tab.texto_pareamento_telegram())
                return True
            pedido = _tab.reconhecer(texto)
        except Exception:
            return False
        if not pedido:
            return False
        tipo = pedido.get("tipo")
        if tipo == "tablet_samsung_negado":
            self.enviar_resposta(
                "Beleza, Senhor. Não testo o tablet "
                "agora. Não mexi em nada.")
            return True
        if tipo == "tablet_samsung_guia":
            self.enviar_resposta(_tab.texto_guia())
            return True
        self.enviar_resposta(
            "Testando seu tablet Samsung pela rede "
            "agora, Senhor — sem chutar senha, sem "
            "apagar dado e sem travar ele. Já mando "
            "o relatório de sucesso ou falha.")

        def _rodar():
            try:
                executor = getattr(
                    self, "_executor_tablet", None)
                if executor is not None:
                    resultado = executor()
                else:
                    resultado = _tab.executar()
                texto_rel = (resultado or {}).get(
                    "texto") or ""
            except Exception:
                texto_rel = (
                    "Relatório do tablet, Senhor: "
                    "FALHA — tropecei no teste local "
                    "e não fingi resultado. Não "
                    "chutei senha nem mexi em dado.")
            if texto_rel:
                self.enviar_resposta(texto_rel)
            self._emitir(
                "tablet_samsung",
                texto=texto_rel[:300])

        self._thread_tablet = threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-tablet-telegram")
        self._thread_tablet.start()
        return True

    def registrar_menu_comandos(self):
        """Menu visual SO no chat do dono (v7.5.4):
        setMyCommands com escopo de chat. No escopo
        padrao a lista vazaria pra estranho, entao o
        padrao e apagado e administrativo nunca vai
        pra fora do chat dele. Rede falhou: silencio,
        o bot segue igual (menu e enfeite, nao poder).
        Devolve True se registrou."""
        dono_id = self.estado.get("chat_id")
        if dono_id is None or telegram_privado is None:
            return False
        cliente = self._obter_cliente()
        if cliente is None or not hasattr(
                cliente, "set_my_commands"):
            return False
        try:
            try:
                cliente.delete_my_commands(
                    escopo={"type": "default"})
            except Exception:
                pass
            try:
                if hasattr(cliente, "set_my_name"):
                    cliente.set_my_name("DUKA")
            except Exception:
                pass
            cliente.set_my_commands(
                telegram_privado.MENU_DONO,
                escopo={"type": "chat",
                        "chat_id": int(dono_id)})
            return True
        except Exception:
            return False

    # ----- bot privado (v7.5.4) -----
    def comando_dono_local(self, texto):
        """Aprovar/recusar/revogar/listar, local sem
        cerebro. (resposta, evento) ou None se nao e
        comando. Quem chama ja conferiu que e o dono
        (Telegram pareado ou Conversa do PC). Aprovou:
        o aprovado recebe um aviso curto no chat dele;
        recusado/revogado nao recebe nada."""
        if self.privado is None or telegram_privado is None:
            return None
        resultado = telegram_privado.executar_comando_dono(
            texto, self.privado,
            dono_id=self.estado.get("chat_id"))
        if resultado is None:
            return None
        resposta, evento = resultado
        if evento.get("tipo") == "aprovou" and \
                evento.get("chat_id") is not None:
            self.enviar_resposta_para(
                evento["chat_id"],
                "Acesso liberado pelo Senhor. Por aqui "
                "vale comando simples: hora, clima, luz, "
                "TV, volume e música. Manda /ajuda pra "
                "ver a lista curta.")
        return resposta, evento

    def _mensagem_de_estranho(self, chat_id, remetente):
        """Estranho: silencio total pra ele — nada
        executa, nada volta, texto nao e guardado. So
        um pedido de aprovacao pro dono, com dedup/
        cooldown (repetir nao gera enxurrada)."""
        if self.privado is None:
            return "ignorado"
        try:
            registro = self.privado.registrar_pedido(
                chat_id,
                nome=remetente.get("first_name") or "",
                username=remetente.get("username") or "",
                dono_id=self.estado.get("chat_id"))
        except Exception:
            return "ignorado"
        if registro.get("resultado") != "novo":
            return "ignorado"
        pedido = registro.get("pedido") or {}
        # Aviso no Telegram do dono + evento pra
        # Conversa/Diario do PC. Sem o texto do estranho.
        self.enviar_resposta(
            self.privado.texto_aviso_pedido(pedido))
        self._emitir(
            "pedido_aprovacao",
            pessoa=telegram_privado.rotulo_pessoa(pedido),
            chat_id=pedido.get("chat_id"))
        return "pedido_aprovacao"

    def _mensagem_do_aprovado(self, texto, chat_id,
                              contexto=None):
        """Aprovado pelo dono: comando simples, resposta
        no chat DELE. O que e so do dono barra aqui
        (e de novo no entalho, segunda trava)."""
        limpo = texto.strip()
        baixo = limpo.lower()
        if detectar_token(limpo):
            # Aprovado com token/segredo: apaga e
            # barra, sem guardar nem ecoar (v7.9.4).
            self.apagar_mensagem(
                chat_id,
                (contexto or {}).get("message_id"))
            if telegram_privado is not None:
                self.enviar_resposta_para(
                    chat_id,
                    telegram_privado.FRASE_SO_DONO)
            return "segredo_barrado"
        # Menu de comandos (v7.5.4): aprovado so usa
        # os normais; so-do-dono barra com frase curta
        # e a ajuda dele nao expoe o resto.
        barra = None
        if telegram_privado is not None:
            barra = telegram_privado.\
                reconhecer_comando_barra(limpo)
        if barra is not None:
            if barra.get("desconhecido"):
                self.enviar_resposta_para(
                    chat_id,
                    "Não conheço esse comando. Manda "
                    "/ajuda que eu listo os que valem "
                    "por aqui.")
                return "comando_desconhecido"
            if barra.get("comando") == "ajuda":
                self.enviar_resposta_para(
                    chat_id,
                    telegram_privado.texto_ajuda_barra(
                        "aprovado"))
                return "ajuda"
            if barra.get("so_dono"):
                self.enviar_resposta_para(
                    chat_id, telegram_privado.FRASE_SO_DONO)
                return "so_dono"
            limpo = barra.get("frase") or limpo
            if contexto is not None:
                contexto["comando_barra"] = \
                    barra.get("comando")
        elif baixo == "ajuda":
            if telegram_privado is not None:
                self.enviar_resposta_para(
                    chat_id,
                    telegram_privado.texto_ajuda_barra(
                        "aprovado"))
            return "ajuda"
        elif baixo.startswith("/"):
            limpo = limpo[1:].strip()
            if not limpo:
                return "ignorado"
        # v7.12.5: teste do tablet e so do dono.
        try:
            import tablet_samsung as _tab_apr
            _pedido_apr = _tab_apr.reconhecer(limpo) \
                or _tab_apr.reconhecer_pareamento(
                    limpo)
        except Exception:
            _pedido_apr = None
        if _pedido_apr:
            if telegram_privado is not None:
                self.enviar_resposta_para(
                    chat_id,
                    telegram_privado.FRASE_SO_DONO)
            return "so_dono"
        if telegram_privado is not None:
            admin = telegram_privado.\
                reconhecer_comando_dono(
                    limpo, lista=self.privado,
                    dono_id=self.estado.get("chat_id"))
            if admin is not None or \
                    telegram_privado.eh_so_dono(limpo):
                # Aprovado nao aprova/revoga ninguem nem
                # faz o que e so do dono.
                self.enviar_resposta_para(
                    chat_id, telegram_privado.FRASE_SO_DONO)
                return "so_dono"
        resposta = None
        if self.ao_receber_mensagem is not None:
            try:
                import inspect as _inspect
                try:
                    parametros = _inspect.signature(
                        self.ao_receber_mensagem).parameters
                    aceita_contexto = len(parametros) >= 2 \
                        or any(p.kind == p.VAR_POSITIONAL
                               for p in
                               parametros.values())
                except (TypeError, ValueError):
                    aceita_contexto = False
                if aceita_contexto:
                    resposta = self.ao_receber_mensagem(
                        limpo, contexto or {})
                else:
                    resposta = self.ao_receber_mensagem(
                        limpo)
            except Exception:
                resposta = None
        if resposta:
            self.enviar_resposta_para(
                chat_id, str(resposta))
        return "mensagem_aprovado"

    # ----- polling leve -----
    def _esperar_trava(self, token):
        """Pega a trava de instancia unica ou espera
        quieto (v7.1.3). Outra copia escutando: avisa
        em portugues simples uma vez, tenta de novo a
        cada poucos segundos e retoma sozinho quando
        ela sair — sem chamar getUpdates, sem brigar,
        sem perder mensagem (o offset nao anda aqui).
        Devolve True com a trava na mao."""
        trava = TravaPolling(caminho_trava(
            token, pasta=self.pasta,
            pasta_trava=self.pasta_trava))
        avisou = False
        while not self._parar.is_set():
            with self._lock:
                if not self.estado.get("ligado"):
                    return False
            if trava.tentar():
                with self._lock:
                    self._trava = trava
                    estava_esperando = self._aguardando_trava
                    self._aguardando_trava = False
                if estava_esperando:
                    # A outra copia saiu e eu assumi: o
                    # tropeco acabou, some da tela.
                    self._limpar_erro()
                    self._emitir("assumiu_polling")
                return True
            with self._lock:
                self._aguardando_trava = True
            if not avisou:
                avisou = True
                self._registrar_erro(
                    MSG_OUTRA_COPIA, codigo=409,
                    tipo="conflito")
                self._emitir("aguardando_outra_instancia")
            if self._parar.wait(TRAVA_RETRY_S):
                break
        with self._lock:
            self._aguardando_trava = False
        return False

    def _soltar_trava(self):
        with self._lock:
            trava, self._trava = self._trava, None
            self._aguardando_trava = False
        if trava is not None:
            trava.soltar()

    def _loop_polling(self):
        try:
            self._loop_polling_com_trava()
        finally:
            self._soltar_trava()

    def _loop_polling_com_trava(self):
        espera_erro = 5
        conflitos = 0
        token = obter_token(self.pasta)
        if not token:
            self._registrar_erro(
                "token não encontrado no PC", tipo="geral")
            return
        # Uma instancia so escuta este bot: sem a trava,
        # espera a outra copia terminar (v7.1.3).
        if not self._esperar_trava(token):
            return
        # Nome do bot pra tela (uma vez, sem pressa).
        # Sucesso aqui NAO limpa tropeco de polling: so
        # getUpdates respondendo prova que resolveu.
        try:
            cliente = self._obter_cliente()
            if cliente is not None:
                eu = cliente.get_me() or {}
                with self._lock:
                    self.estado["bot_username"] = str(
                        eu.get("username") or "")[:60]
                    self._salvar_estado()
                self._emitir("bot_identificado")
        except ErroTelegram as exc:
            self._registrar_erro(
                str(exc), codigo=getattr(exc, "codigo", None),
                tipo="rede")
        except Exception:
            pass
        # Menu de comandos so no chat do dono (v7.5.4);
        # falhar aqui nao quebra nada.
        try:
            self.registrar_menu_comandos()
        except Exception:
            pass
        while not self._parar.is_set():
            with self._lock:
                if not self.estado.get("ligado"):
                    break
                offset = int(self.estado.get("offset") or 0)
            cliente = self._obter_cliente()
            if cliente is None:
                self._registrar_erro(
                    "token não encontrado no PC",
                    tipo="geral")
                break
            inicio_poll = self._relogio()
            try:
                updates = cliente.get_updates(offset)
            except ErroTelegram as exc:
                codigo = getattr(exc, "codigo", None)
                if codigo == 409:
                    # Outra copia SEM trava (versao antiga
                    # ou outro PC) tambem escutando: espera
                    # longa e crescente, sem martelar nem
                    # derrubar a outra a cada 5 s. Offset
                    # intacto: nenhuma mensagem se perde e
                    # nenhuma repete quando retomar.
                    self._registrar_erro(
                        str(exc), codigo=409, tipo="conflito")
                    espera = ESPERA_CONFLITO_S[min(
                        conflitos,
                        len(ESPERA_CONFLITO_S) - 1)]
                    conflitos += 1
                    if self._parar.wait(espera):
                        break
                    continue
                self._registrar_erro(
                    str(exc), codigo=codigo, tipo="rede")
                espera = max(
                    espera_erro,
                    min(120, getattr(exc, "espera_s", 0)))
                if self._parar.wait(espera):
                    break
                espera_erro = min(60, espera_erro * 2)
                continue
            except Exception:
                self._registrar_erro(
                    MSG_TROPECO_GENERICO, tipo="rede")
                if self._parar.wait(espera_erro):
                    break
                espera_erro = min(60, espera_erro * 2)
                continue
            # getUpdates respondeu: qualquer tropeco que
            # estava acontecendo acabou — some da tela.
            espera_erro = 5
            conflitos = 0
            self._limpar_erro()
            for update in updates:
                try:
                    update_id = int(update.get("update_id"))
                except Exception:
                    continue
                with self._lock:
                    ja_visto = update_id + 1 <= int(
                        self.estado.get("offset") or 0)
                if ja_visto:
                    # Reentrega (ex.: depois de um 409):
                    # ja processado, nao repete.
                    continue
                try:
                    self.processar_update(update)
                except Exception:
                    # Um update estranho nunca derruba o bot.
                    pass
                # Offset so anda DEPOIS de processar: se o
                # Ultron cair no meio, a mensagem volta na
                # proxima escuta em vez de se perder.
                with self._lock:
                    if update_id + 1 > int(
                            self.estado.get("offset") or 0):
                        self.estado["offset"] = update_id + 1
                        self._salvar_estado()
            try:
                self._despachar_fila_avisos()
            except Exception:
                pass
            # Long polling de verdade espera no servidor;
            # se a resposta voltar instantanea e vazia
            # (rede/API estranha), nao gira a CPU a toa.
            if not updates and \
                    self._relogio() - inicio_poll < 1:
                if self._parar.wait(1):
                    break


_servico = None
_servico_lock = threading.Lock()


def obter_servico(pasta=None, ao_receber_mensagem=None,
                  ao_evento=None):
    """Singleton do processo (mesmo padrao do Modo
    Vivo). Callbacks novos substituem os antigos."""
    global _servico
    with _servico_lock:
        if _servico is None:
            _servico = ServicoTelegram(
                pasta=pasta,
                ao_receber_mensagem=ao_receber_mensagem,
                ao_evento=ao_evento)
        else:
            if ao_receber_mensagem is not None:
                _servico.ao_receber_mensagem = \
                    ao_receber_mensagem
            if ao_evento is not None:
                _servico.ao_evento = ao_evento
        return _servico
