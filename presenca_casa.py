# presenca_casa.py — Ultron v7.19.5
# v7.19.5 (print 06:39): respondeu "Mãe" citando a
# foto da sala e caiu no cerebro ("Leila esta
# cadastrada na webcam..."). Agora nome/parentesco
# direto na foto registra a pessoa DAQUELA foto:
# fila de pendencias por comodo amarrada ao
# message_id do Telegram (duas fotos seguidas nao
# se misturam), assinatura do corpo guardada na
# pendencia e amostra por camera (Leila na sala).
# v7.19.3 (print 06:28): "tem ninguem na foto" e
# correcao LOCAL sempre (nunca cerebro/selo longo),
# mesmo se a pendencia ja expirou/foi limpa. Pessoa
# sem nome na sala/outro comodo tambem manda foto
# de confirmacao e a resposta fecha ESSA pendencia
# sem marcar presenca no quarto.
# v7.19.1 (foto vazia, 18/12 06:13: "Tem ninguem
# na foto"): leitura unica/fugaz NAO vira "alguem
# entrou" nem foto-pergunta. Pessoa sem nome so
# avisa/fotografa SUSTENTADA no quadro (3 leituras
# distintas em >=4 s, ainda presente na ultima).
# Resposta "tem ninguem na foto" cancela a pergunta
# sem registrar estranho/conhecido/negado, pede
# desculpa e cala esse falso episodio por 30 min
# (ou ate quadro vazio confiante provar o vazio).
# v7.19.0 (de costas): corpo+andar+continuidade+
# celular (identidade_corpo.py); nome so certeza alta.
# Negou a foto: pergunta estranho ou conhecido pra
# registrar com nome (pendencia propria, 30 min).
# Sem certeza se e o Senhor: UMA foto so pro Telegram
# pareado perguntando "e voce, Senhor?"; ele confirma
# ou nega (sim/nao, sou eu/nao sou eu), sim ensina
# corpo/andar e fecha episodio, nao guarda negado,
# nao nomeia nem repete pergunta pra corpo parecido.
# v7.18.8 (falso "Yasmin saiu do quarto", filha nem
# estava): episodio COM NOME so nasce de certeza alta
# repetida (3 leituras distintas em >=4 s, confianca
# presente e aprovada no limiar) ou identificacao dita
# pelo Senhor. Nome sem confianca/parcial, leitura
# unica e estado legado sem prova = pessoa sem nome:
# nunca anuncia entrada nem saida com nome. Correcao
# "minha filha nem ta aqui" cancela o episodio dela.
# v7.6.3 (Carlos dormindo virou Yasmin de madrugada):
# nome so com certeza alta tambem aqui (limiar novo
# com penalidade de luz + qualidade do rosto); fraco
# = pessoa sem nome, entrada/saida 1 aviso por
# episodio como sempre. Novo pedido dele: foto +
# legenda do reconhecimento confirmado no correio
# (foto_correio/modo_vivo, 1 por episodio, so a mais
# nova fica la; Telegram nao apaga nada) — interruptor
# foto_reconhecimento_correio (padrao ligado).
# v7.6.2 (maos levantadas em luz baixa + 'sensivel
# ate mosca, sem falso positivo pessoa'): legenda e
# /movimento separam movimento pequeno (mosca/dedo,
# nao e pessoa, nao avisa sozinho) de pessoa; maos
# paradas levantadas = silhueta levantada confessada
# sem negar nem inventar nome; flicker = mudanca de
# luz, nao pessoa. 'Ninguem' so luz boa+vazio+sem
# movimento.
# v7.6.1 ("Faz ele detectar movimento"): movimento
# de pessoa confirmado (presenca_fraca.py) entra
# como pessoa SEM NOME com area — legenda "Vejo
# movimento de uma pessoa na cama, Senhor. Nao
# reconheci o rosto."; movimento fraco/incerto
# confessa sem negar; "ninguem" so com luz boa,
# quadro vazio E sem movimento. Comando local sem
# cerebro "tem movimento ai?"/"detectou
# movimento?"/"ta se mexendo alguem?" responde o
# estado real (so-do-dono no Telegram). Entrada/
# saida seguem 1 aviso por episodio daqui.
# v7.5.9 ("Faca algo a mais pra reconhecer que tem
# gente"): pessoa confirmada pela fusao de sinais
# fracos (presenca_fraca.py) entra como corpo sem
# nome com area — legenda "Vejo uma pessoa na cama,
# Senhor. Nao reconheci o rosto." Sinal fraco sem
# confirmar nao vira "ninguem": legenda confessa
# "pode ter alguem na cama que eu nao confirmei".
# Nome continua so com rosto forte.
# v7.5.8 (prints do Senhor, 02:26/02:27): (1) a
# foto mais recente dos olhos fica registrada COM
# a legenda (ultima_foto_pedida.json, 600) pra
# 'manda a foto pro correio' postar os dois juntos
# (foto_correio.py); (2) areas do quarto ensinaveis
# (cama/porta/PC/mesa/janela, 'aqui e a cama',
# 'essa area e a porta', local sem cerebro) e a
# legenda diz ONDE viu a pessoa sem nome ('Vejo
# uma pessoa na cama, Senhor. Nao reconheci o
# rosto.') — nome so com rosto forte, como sempre.
# Regioes moram no olhos_avisos.json (preservado
# no update, junto da regiao_cama da v7.5.7).
# v7.5.7 (foto dele deitado na cama, luz baixa:
# 'Nao vejo ninguem no quadro agora' com ele
# visivel): legenda/presenca/contagem nao afirmam
# quarto vazio em pouca luz — corpo/rosto fraco =
# 'Vejo uma pessoa, Senhor. Nao reconheci o
# rosto.', vazio em luz baixa = confessa que pode
# ter alguem nao visto, nunca nome inventado.
# Entrada sem nome confirmada avisa 1x por episodio
# tambem em luz fraca (antes a luz fraca calava a
# entrada); saida continua congelada no escuro
# (dormindo nao vira 'saiu'). 'Estou em cima da
# cama'/'estou na cama'/'to deitado' e comando
# local sem cerebro: confirma que e ele, marca
# presenca e ensina a regiao da cama quando o
# corpo esta visivel. Conversa comum nao rouba.
# v7.5.3: 'abre/liga/fecha seus olhos' (possessivo)
# tambem e interruptor dos olhos — antes 'abre seus
# olhos' caia em instalar programa. Sem 'ao vivo' nao
# vira video (video_telegram cuida do 'seus olhos').
# v7.5.2 (frases dele): 'Me mostre a webcam' / 'o que
# voce esta vendo' e parafrases/typos = foto pedida
# local (ultimo quadro, previa nao bloqueia);
# dormindo confessa sem foto. Conversa nao roubada.
# v7.4.8 (print Telegram 22:07): foto pedida com a
# previa ativa nao falha mais "camera ocupada com a
# preview" — sai do ultimo quadro de quem captura
# (olhos.py). Pre-cheque nao barra com camera cedida/
# quadro fresco; so "dorme"/olhos fechados por ordem
# dele barra. Sem quadro nenhum: confissao curta.
# Legenda com rostos nao lidos nao inventa ninguem.
# v7.4.6 (print Telegram 20:44: "Sou eu" em reply
# a foto "Rosto desconhecido" caiu no cerebro):
# contexto do reply chega ate aqui (contexto_
# resposta), typos leves novos (soi eu/sou eui),
# resposta "Entendido, Senhor. Era você." com
# episodio fechado e amostra se rosto visivel.
# Foto pedida: confissao curta com "Senhor",
# nunca "Carlos" no vocativo.
# v7.4.4 (print Telegram 20:15: foto do quarto com
# corpo sem rosto, ele respondeu "Sou eu" e caiu no
# cerebro morto): identificacao e comando LOCAL
# instantaneo, Conversa e Telegram, antes do cerebro:
# "Sou eu"/"esse sou eu"/"e eu" (ele) e "e a Yasmin"/
# "e minha filha"/"e a Leila/minha mae"/"e o fulano"
# (nome dito) registram quem esta no quadro: presenca
# marcada com esse nome, episodio sem nome fecha como
# essa pessoa sem reavisar, ausencia dele cancela, e
# com UM rosto visivel no quadro atual guarda UMA
# amostra nova desse nome (rosto.py; limiar intacto,
# rosto fraco continua sem nome sozinho, outra pessoa
# reconhecida nunca vira amostra de outro nome). Sem
# rosto visivel/quadro ruim: so presenca/episodio, sem
# fingir amostra. Resposta curta com "Senhor".
# Simetria: quem foi reconhecido/identificado no
# quadro, a saida avisa quem saiu (1x, Conversa +
# Telegram), pra ele e pra Yasmin/Leila/outra pessoa.
# v7.4.3 (print do Carlos: spam "Alguem entrou no
# quarto. Carlos. Nao vi o rosto." repetido a cada
# segundo — "Ele nao precisa falar a cada segundo"):
# causa raiz era a trava do aviso de corpo
# (corpo_volta_avisado) REARMAR em qualquer leitura
# vazia ou reconhecida, com a ausencia confiante nunca
# consumida: corpo piscando (detecta/nao detecta a
# cada leitura) = aviso a cada piscada. Agora aviso de
# presenca e 1x por EPISODIO, com trava persistida no
# config: entrou sem nome = 1 aviso curto ("Nao
# reconheci o rosto"), depois tenta reconhecer EM
# SILENCIO; reconheceu (voce ou fulano pelo nome) =
# 1 aviso com quem entrou, Conversa + Telegram (voz
# fala a da Conversa, 1x). Piscada de corpo/rosto,
# leitura intermitente, reinicio, troca de aba, camera
# cedida, escuro e stand-by NAO rearmam nada: so rearma
# depois de saida confiante real (quadro vazio pela
# janela toda + PC ocioso) seguida de nova entrada.
# Quem sai sem ser reconhecido sai sem nome inventado
# (1 aviso "a pessoa saiu", sem nome). Reinicio/standby
# nao inventa saida confiante pelo relogio: presenca
# conhecida continua em silencio. Desconhecido com
# foto: 1x por episodio, cooldown persistido (reinicio
# nao repete), e nunca duplica o aviso sem nome
# enquanto o episodio esta aberto.
# v7.4.2: olhos pausados pela versao velha (governador)
# confessam curto e religam na hora da pergunta
# (comandos.py/modo_vivo); governador novo nunca pausa.
# v7.4.1 (print Telegram 19:42): "Tem duas pessoas no
# quarto?" caiu no cerebro morto ("Nao consegui
# pensar"). Contar pessoas no quadro e comando LOCAL:
# detector guarda a contagem da ultima leitura (total,
# nomes reconhecidos, sem nome, corpos, rostos) e a
# resposta sai curta do estado real dos olhos, sem
# inventar pessoa nem nome. Olhos fechados/dormindo/
# escuro/sem leitura fresca confessam que nao da pra
# contar. Conversa comum ("duas pessoas me ligaram")
# nao e roubada: so pergunta sobre quarto/quadro/ai/
# aqui/com ele.
# v7.3.9 (print Telegram 19:36): "Estou no quarto sim"
# e "Tira uma foto pra ver o que voce esta vendo"
# caiam no cerebro morto. Afirmacao de presenca e foto
# pedida sao comandos locais. Presenca sem reconhecer
# confessa incerteza (perfil/fora do quadro/PC em uso/
# visto ha pouco), nunca ausencia falsa. Volta
# reconhecida avisa igual a saida (simetria): sem
# cooldown nem 2a leitura engolindo o "To te vendo".
# Foto pedida por ele e ok (conhecido sem pedido segue
# nunca fotografado; Vigia manual segue separado).
# v7.3.8 (prints do Carlos sentado digitando: "Você
# saiu do quarto" + "Tô te vendo, Senhor" sem ele sair):
# causa era ausencia = 75 s sem rosto RECONHECIDO — de
# perfil/olhando a tela/longe nao reconhece e virava
# "saiu". Agora "saiu" exige evidencia forte: NENHUMA
# pessoa no quadro (nem desconhecida/amarela) por 180 s
# E sem atividade no PC (teclado/mouse, sonda X11) no
# periodo; sem sonda de atividade, 300 s sem pessoa.
# Pessoa no quadro ou PC em uso = NAO saiu. Volta so
# avisa se a saida foi confiante. Correcao dele ("eu nao
# sai", "to aqui") e comando local: cancela a ausencia,
# desculpa curto e aperta o criterio (+60 s por vez).
# v7.3.7: Yasmin fraca contava como Carlos — SUPERADO
# na v7.4.1: fraco de qualquer nome = sem nome.
# v7.3.6 (print do Carlos 18:48: saiu e voltou ao quarto
# e ele NAO avisou; luz da camera acesa com a tela dizendo
# 'Camera desligada'): causa era pilha de travas — presenca
# so avisava apos 30 min fora + cooldown de 2 h, so Carlos,
# so Telegram, e o estado 'presente' so caia apos 20 min.
# Agora e basico, do jeito que ele pediu: entrou no quarto
# (reconhecido) = 1 aviso, saiu do quarto (ausencia real de
# 75 s) = 1 aviso, Conversa + Telegram, 1x por transicao.
# Piscada de segundos nao conta; escuro/luz fraca (TV)
# congela a ausencia (nao inventa saiu/voltou); conhecido
# nunca e fotografado (nem junto de desconhecido).
# Olhos avisando entrada/saida (pedido do Carlos):
# alguem reconhecido pelo nome aparece depois de um bom
# tempo fora -> aviso no Telegram dele; some por um bom
# tempo -> aviso de saida; rosto desconhecido sustentado
# -> aviso com UMA foto. Sem gravar video a toa, sem
# foto de conhecido, sem acender luz/TV (so aviso, por
# enquanto — coisas inteligentes ele compra aos poucos).
# v7.3.5 tambem aprende o sono do Carlos (pedido dele):
# ultimo sinal no PC a noite + primeiro de manha (olhos)
# e chegada/saida de casa no mapa = janela provavel de
# sono, falada como estimativa, nunca como certeza.
# Regra dele: escuro geralmente e dormindo — webcam
# escura sustentada e sinal de sono (apaga a luz =
# dormiu, luz volta de manha = acordou) e nao dispara
# falso "saiu de casa" no meio da noite. Luz FRACA nao
# e sono: pode ser ele vendo TV — so escuro de verdade
# (brilho bem baixo) conta.
#
# HONESTIDADE: a webcam ve o comodo do PC, nao a porta
# da casa. Chegada = apareceu na camera depois de
# ausencia longa; saida = sumiu da camera pelo tempo
# configurado ("pode ter saido"). O texto do aviso diz
# isso, sem fingir que viu a porta.
#
# Isto NAO e o Modo Vigia: vigia continua manual, com
# gravacao nas regras dele. Aqui e percepcao dos olhos
# (que ja existia) + aviso, com interruptor proprio.
# Foto de desconhecido: salva local (pasta 700, arquivo
# 600, teto com limpeza) e vai so pro Telegram pareado
# dele. Nada vai pra cerebro/correio.
import json
import os
import re
import sys
import threading
import time
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "olhos_avisos.json"
PASTA_FOTOS = "olhos-desconhecidos"
PASTA_FOTOS_PEDIDAS = "olhos-pedidas"
MAX_FOTOS = 100
DIAS_FOTOS = 30

PADRAO = {
    "ligado": True,
    "foto_desconhecido": True,
    "avisar_carlos": False,
    # Viu o Carlos sentado no PC: aviso "to te vendo",
    # 1x por sentada apos ausencia, com cooldown.
    "avisar_carlos_presente": True,
    # Legado v7.3.5 (30 min + 2 h): NAO manda mais no
    # aviso de quarto — era ele que engolia a volta real.
    "presenca_carlos_ausencia_min": 30,
    "presenca_carlos_cooldown_h": 2,
    # v7.3.8: ausencia real = 180 s sem NENHUMA pessoa
    # no quadro E sem atividade no PC (ver cabecalho).
    # Sem sonda de atividade (Wayland/sem libXss), exige
    # 300 s sem pessoa — prefere silencio a falso aviso.
    # Cada correcao dele aperta +60 s (teto 600 s).
    "avisar_entrar_sair_quarto": True,
    "ausencia_quarto_s": 180,
    "ausencia_sem_sonda_s": 300,
    "correcoes_saida": 0,
    "ultima_pessoa_ts": 0,
    "criterio_saida_v738": True,
    "cooldown_quarto_s": 60,
    "leituras_volta_quarto": 2,
    # So escuro de verdade; luz fraca (TV) nao conta.
    "brilho_escuro": 12,
    "brilho_luz_fraca": 45,
    "escuro_sustentado_min": 10,
    "ausencia_chegada_min": 15,
    "ausencia_saida_min": 20,
    "leituras_desconhecido": 3,
    # v7.6.3 pedido dele: reconheceu com certeza alta
    # -> foto+legenda no correio, 1 por episodio.
    "foto_reconhecimento_correio": True,
    "cooldown_desconhecido_min": 30,
    # v7.19.0: incerteza vira foto+pergunta ao dono.
    "confirmacao_identidade_foto": True,
    "confirmacao_identidade_validade_min": 30,
    # v7.19.1: pessoa sustentada antes de aviso/foto
    # (3 leituras distintas em >=4 s; olhos a cada
    # ~2 s) e silencio apos "ninguem na foto".
    "pessoa_sustentada_leituras": 3,
    "pessoa_sustentada_janela_s": 4,
    "foto_vazia_silencio_min": 30,
    # v7.23.1: uma foto/pergunta de desconhecido
    # por episodio da CASA (sala 05:27 nao repete
    # no quarto 05:28), janela curta configuravel.
    "pergunta_desconhecido_casa_janela_min": 5,
}


from texto_comum import sem_acento as _sem_acento


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_OLHOS_AVISOS_CONFIG")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_CONFIG)


def carregar_config(pasta=None):
    cfg = dict(PADRAO)
    cfg["pessoas"] = {}
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            bruto = json.load(f)
    except Exception:
        return cfg
    if isinstance(bruto, dict):
        for chave in PADRAO:
            if chave in bruto:
                cfg[chave] = bruto[chave]
        if isinstance(bruto.get("pessoas"), dict):
            cfg["pessoas"] = bruto["pessoas"]
        # v7.3.9: ultima_sem_nome_ts era salvo mas nunca
        # relido — o relogio de "pessoa de perfil no
        # quadro" zerava a cada leitura e enfraquecia a
        # prova de ausencia.
        for chave in ("sono_dias", "sono_estado",
                      "ultimo_aviso_presenca_carlos",
                      "ultima_sem_nome_ts",
                      "corpo_volta_avisado",
                      # v7.4.3 anti-spam por episodio
                      "entrada_sem_nome_avisada",
                      "entrada_sem_nome_em",
                      "entrada_sem_nome_reconhecido",
                      "desconhecido_avisado_em",
                      "desconhecido_episodio_avisado",
                      "anti_spam_v743",
                      # v7.4.4 identificacao dita por ele
                      "identificacoes",
                      "ultima_identificacao_em",
                      "ultima_identificacao_nome",
                      "desconhecido_identificado_em",
                      # v7.4.4 luz do quarto apos saida
                      "luz_quarto_pendente_em",
                      "luz_quarto_ocupado_registrado",
                      # v7.5.7 regiao da cama ensinada
                      "regiao_cama", "cama_ensinada_em",
                      "presenca_cama_em",
                      # v7.5.8 areas do quarto
                      "regioes", "regioes_ensinadas_em",
                      # v7.19.0 corpo/andar/continuidade
                      "identidade_corpo",
                      "trilha_identidade",
                      "trilha_corpo_historico",
                      "identidade_corpo_negados",
                      "confirmacao_identidade_pendente",
                      "identidade_negada_pendente",
                      "pessoas_conhecidas_corpo",
                      "confirmacoes_identidade",
                      "negacoes_identidade",
                      "estranhos_identidade",
                      "conhecidos_registrados_identidade",
                      # v7.19.1 foto vazia corrigida
                      "foto_vazia_silencio_ate",
                      "fotos_vazias_identidade",
                      # v7.19.3 foto da sala/comodos
                      "confirmacao_comodo_pendente",
                      "confirmacoes_comodo_pendentes",
                      "confirmacoes_comodo_total",
                      "identidade_corpo_comodos",
                      "foto_vazia_comodo_silencio_ate",
                      "confirmacoes_comodo",
                      "ultima_confirmacao_comodo",
                      # v7.19.4 teste de costas pedido
                      "teste_identidade_ate",
                      # v7.19.9 mao/tatuagem/parcial
                      "identidade_parcial",
                      "identidade_parcial_negados",
                      "trilha_parcial",
                      "registrar_parcial_ate",
                      "registrar_parcial_alvo",
                      "teste_parcial_ate",
                      # v7.23.1 pergunta unica da casa
                      "ultima_pergunta_desconhecido_casa_em",
                      "ultima_pergunta_desconhecido_casa_comodo",
                      "ultima_pergunta_desconhecido_casa_qtd"):
            if chave in bruto:
                cfg[chave] = bruto[chave]
        # Quem desligou o "to te vendo" antigo continua
        # com o aviso de quarto desligado ate religar.
        if "avisar_entrar_sair_quarto" not in bruto and \
                bruto.get("avisar_carlos_presente") is False:
            cfg["avisar_entrar_sair_quarto"] = False
        # v7.3.8: config antigo com 75 s (o falso "saiu")
        # sobe pro criterio novo na primeira leitura.
        if not bruto.get("criterio_saida_v738"):
            try:
                atual = float(cfg.get("ausencia_quarto_s")
                              or 0)
            except Exception:
                atual = 0
            if atual < 180:
                cfg["ausencia_quarto_s"] = 180
            cfg["criterio_saida_v738"] = True
    return cfg


def salvar_config(cfg, pasta=None):
    caminho = _caminho(pasta)
    try:
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=1)
        os.chmod(tmp, 0o600)
        os.replace(tmp, caminho)
        os.chmod(caminho, 0o600)
        return True
    except Exception:
        return False


_NOMES_SALA = ("muse", "duka", "ultron")


def limpar_nomes_sala(pasta=None):
    """v7.29.8: desfaz cadastro errado de Muse/
    DUKA/Ultron como pessoa conhecida (erro 21/12
    16:23). So esses tres nomes saem de pessoas e
    do corpo conhecido; pessoa de verdade fica.
    Devolve quantos registros sairam."""
    removidos = 0
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        pessoas = cfg.get("pessoas")
        if isinstance(pessoas, dict):
            for chave in list(pessoas):
                if str(chave).strip().lower() \
                        in _NOMES_SALA:
                    pessoas.pop(chave, None)
                    removidos += 1
            cfg["pessoas"] = pessoas
        conhecidos = cfg.get(
            "pessoas_conhecidas_corpo")
        if isinstance(conhecidos, dict):
            for chave in list(conhecidos):
                if str(chave).strip().lower() \
                        in _NOMES_SALA:
                    conhecidos.pop(chave, None)
                    removidos += 1
            cfg["pessoas_conhecidas_corpo"] = \
                conhecidos
        if str(cfg.get("ultima_identificacao_nome")
               or "").strip().lower() in _NOMES_SALA:
            cfg["ultima_identificacao_nome"] = ""
        if removidos:
            salvar_config(cfg, pasta)
    return removidos


# Leitura+gravacao do config sem corrida entre a thread
# dos olhos e a correcao dele no chat (v7.3.8).
_CONFIG_LOCK = threading.Lock()


# ------------------------------------- atividade no PC (v7.3.8) --
# Segundos desde o ultimo teclado/mouse no PC inteiro
# (X11 via libXss, sem instalar nada; xprintidle de
# reserva). None = sonda indisponivel (Wayland/sem
# libXss) — quem chama exige janela maior, nunca chuta.
_sonda_ocioso = {"display": None, "info": None,
                 "falhou_ate": 0.0}


def tempo_ocioso_pc_s(agora_ts=None):
    agora_ts = time.time() if agora_ts is None \
        else float(agora_ts)
    if agora_ts < _sonda_ocioso["falhou_ate"]:
        return None
    try:
        import ctypes
        if _sonda_ocioso["display"] is None:
            x11 = ctypes.CDLL("libX11.so.6")
            xss = ctypes.CDLL("libXss.so.1")

            class _Info(ctypes.Structure):
                _fields_ = [
                    ("window", ctypes.c_ulong),
                    ("state", ctypes.c_int),
                    ("kind", ctypes.c_int),
                    ("til_or_since", ctypes.c_ulong),
                    ("idle", ctypes.c_ulong),
                    ("event_mask", ctypes.c_ulong)]

            x11.XOpenDisplay.restype = ctypes.c_void_p
            x11.XDefaultRootWindow.restype = \
                ctypes.c_ulong
            xss.XScreenSaverAllocInfo.restype = \
                ctypes.POINTER(_Info)
            display = x11.XOpenDisplay(None)
            if not display:
                raise OSError("sem display X11")
            info = xss.XScreenSaverAllocInfo()
            if not info:
                raise OSError("sem XScreenSaverInfo")
            _sonda_ocioso.update(
                display=display, info=info,
                x11=x11, xss=xss)
        x11 = _sonda_ocioso["x11"]
        xss = _sonda_ocioso["xss"]
        display = _sonda_ocioso["display"]
        raiz = x11.XDefaultRootWindow(
            ctypes.c_void_p(display))
        ok = xss.XScreenSaverQueryInfo(
            ctypes.c_void_p(display),
            ctypes.c_ulong(raiz), _sonda_ocioso["info"])
        if not ok:
            raise OSError("XScreenSaverQueryInfo falhou")
        return max(0.0, _sonda_ocioso["info"].contents.idle
                   / 1000.0)
    except Exception:
        _sonda_ocioso["display"] = None
        _sonda_ocioso["info"] = None
    # Reserva: xprintidle, se ele tiver instalado.
    try:
        import shutil
        import subprocess
        caminho = shutil.which("xprintidle")
        if caminho:
            saida = subprocess.run(
                [caminho], capture_output=True, text=True,
                timeout=2)
            return max(0.0, float(saida.stdout.strip())
                       / 1000.0)
    except Exception:
        pass
    _sonda_ocioso["falhou_ate"] = agora_ts + 60.0
    return None


NOMES_QUARTO = ("carlos", "yasmin")


def _eh_quarto(nome):
    return _sem_acento(nome).lower().strip() in NOMES_QUARTO


def _duracao_curta(segundos):
    segundos = max(0, int(segundos))
    if segundos < 90:
        return "uns %d segundos" % max(1, segundos)
    minutos = int(round(segundos / 60.0))
    if minutos < 60:
        return "uns %d min" % minutos
    horas = minutos // 60
    resto = minutos % 60
    return "%dh%02d" % (horas, resto) if resto else \
        "%d horas" % horas



# ---------- confirmacao de identidade por foto ----------
PERGUNTA_CONFIRMACAO_IDENTIDADE = (
    "É você, Senhor? Responde 'sou eu' ou "
    "'não sou eu'.")
PERGUNTA_DESCONHECIDO_AO_LADO = (
    "Quem é a pessoa sem nome, Senhor? Responde "
    "o nome, 'estranho' ou 'tem ninguém na foto'.")
PERGUNTA_IDENTIDADE_NEGADA = (
    "É algum estranho ou quer que eu registre "
    "como conhecido, Senhor? Se for conhecido, "
    "me fala o nome.")


def _pendencia_confirmacao(cfg, agora_ts):
    pendente = cfg.get(
        "confirmacao_identidade_pendente")
    if not isinstance(pendente, dict):
        return None
    if float(pendente.get("expira_em") or 0) < agora_ts:
        return None
    return pendente


def _pendencias_comodo(cfg, agora_ts):
    """Fila de fotos de confirmacao fora do quarto.
    Duas fotos seguidas (Leila, depois o Senhor de
    costas) sao episodios DIFERENTES: cada uma guarda
    sua assinatura e, quando o Telegram entrega, o
    message_id dela — reply fecha a foto certa."""
    lista = cfg.get("confirmacoes_comodo_pendentes")
    if not isinstance(lista, list):
        lista = []
        legado = cfg.get("confirmacao_comodo_pendente")
        if isinstance(legado, dict):
            lista = [legado]
    return [dict(item) for item in lista
            if isinstance(item, dict)
            and float(item.get("expira_em") or 0)
            >= agora_ts]


def _salvar_pendencias_comodo(cfg, lista):
    lista = [dict(item) for item in (lista or [])
             if isinstance(item, dict)][-6:]
    cfg["confirmacoes_comodo_pendentes"] = lista
    if lista:
        cfg["confirmacao_comodo_pendente"] = lista[-1]
    else:
        cfg.pop("confirmacao_comodo_pendente", None)
    return lista


def _pendencia_comodo(cfg, agora_ts, comodo=None,
                      episodio_id=None,
                      mensagem_id=None):
    lista = _pendencias_comodo(cfg, agora_ts)
    if episodio_id:
        for item in lista:
            if str(item.get("episodio_id") or "") == \
                    str(episodio_id):
                return item
        return None
    if mensagem_id is not None:
        for item in lista:
            if item.get("mensagem_id") is not None and \
                    str(item.get("mensagem_id")) == \
                    str(mensagem_id):
                return item
        return None
    if comodo:
        candidatas = [item for item in lista
                      if item.get("comodo") == comodo]
        return candidatas[-1] if candidatas else None
    return lista[-1] if lista else None


def _remover_pendencia_comodo(cfg, agora_ts,
                              episodio_id=None,
                              comodo=None):
    lista = _pendencias_comodo(cfg, agora_ts)
    removida = None
    if episodio_id:
        for i, item in enumerate(lista):
            if str(item.get("episodio_id") or "") == \
                    str(episodio_id):
                removida = lista.pop(i)
                break
    elif comodo:
        for i in range(len(lista) - 1, -1, -1):
            if lista[i].get("comodo") == comodo:
                removida = lista.pop(i)
                break
    elif lista:
        removida = lista.pop()
    _salvar_pendencias_comodo(cfg, lista)
    return removida


def silencio_comodo_ate(comodo, pasta=None):
    """Fim do silencio apos foto vazia naquele
    comodo (0 = pode avisar)."""
    try:
        cfg = carregar_config(pasta)
        silencios = cfg.get(
            "foto_vazia_comodo_silencio_ate") or {}
        return float(silencios.get(comodo) or 0)
    except Exception:
        return 0.0


def _janela_pergunta_casa_s(cfg):
    try:
        return max(0.0, float(cfg.get(
            "pergunta_desconhecido_casa_janela_min")
            or 5)) * 60
    except Exception:
        return 300.0


def pergunta_desconhecido_casa_bloqueada(
        cfg, agora_ts, quantidade_sem_nome=1,
        forcar=False, comodo=None):
    """True se ja houve foto/pergunta de desconhecido
    em outro (ou no mesmo) comodo dentro da janela
    curta da casa. Evidencia forte de pessoa
    ADICIONAL (mais sem nome que na pergunta
    anterior) e teste pedido nao sao barrados."""
    if forcar:
        return False
    try:
        ultima = float(cfg.get(
            "ultima_pergunta_desconhecido_casa_em")
            or 0)
        qtd_anterior = int(cfg.get(
            "ultima_pergunta_desconhecido_casa_qtd")
            or 1)
        qtd = max(1, int(quantidade_sem_nome or 1))
    except Exception:
        return False
    if not ultima or qtd > qtd_anterior:
        return False
    # Mesmo comodo: episodio novo dele (quadro vazio
    # fechou o anterior; Leila e depois ele na sala
    # sao duas fotos legitimas). A trava e entre
    # comodos pelo mesmo episodio da casa.
    if comodo and comodo == cfg.get(
            "ultima_pergunta_desconhecido_casa_comodo"):
        return False
    return 0 <= float(agora_ts) - ultima < \
        _janela_pergunta_casa_s(cfg)


def registrar_pergunta_desconhecido_casa(
        cfg, agora_ts, comodo, quantidade_sem_nome=1):
    cfg["ultima_pergunta_desconhecido_casa_em"] = \
        float(agora_ts)
    cfg["ultima_pergunta_desconhecido_casa_comodo"] = \
        str(comodo or "")
    cfg["ultima_pergunta_desconhecido_casa_qtd"] = \
        max(1, int(quantidade_sem_nome or 1))


def pergunta_casa_bloqueada_pasta(
        pasta=None, agora=None,
        quantidade_sem_nome=1, forcar=False):
    agora = agora or datetime.now()
    agora_ts = agora.timestamp() if hasattr(
        agora, "timestamp") else float(agora)
    try:
        cfg = carregar_config(pasta)
    except Exception:
        return False
    return pergunta_desconhecido_casa_bloqueada(
        cfg, agora_ts, quantidade_sem_nome, forcar)


def evidencia_forte_sem_nome(rostos):
    """Evidencia de pessoa no quadro ATUAL que pode
    sustentar foto/pergunta (v7.23.1, quarto vazio
    19/12 05:28): rosto, YOLO pessoa, parcial real
    desconhecido sustentado ou corpo confirmado com
    caixa. Presenca fraca/persistida/movimento ou
    sombra sozinhos sao estado interno, nunca prova
    pra fotografar/perguntar."""
    for r in rostos or []:
        if not isinstance(r, dict):
            continue
        if r.get("nome") or r.get("reconhecido"):
            continue
        if r.get("yolo") or r.get(
                "parcial_desconhecido"):
            return True
        if r.get("presenca_fraca") or r.get(
                "persistido"):
            continue
        if r.get("rosto") and r.get(
                "confirmado") is not False:
            return True
        if (r.get("corpo") or r.get("pessoa")) and \
                r.get("confirmado") is not False and \
                (r.get("caixa") or r.get(
                    "caixa_corpo") or int(
                    r.get("caixas_corpo") or 0) >= 1):
            return True
    return False


def registrar_confirmacao_comodo(
        comodo, quantidade=1, pasta=None,
        agora=None, nomes=None, assin=None,
        andar=None, parcial=None,
        quantidade_sem_nome=None, forcar=False):
    """Pessoa(s) sem nome sustentada(s) fora do
    quarto: pendencia da foto de confirmacao, com a
    assinatura numerica do corpo daquela pessoa (so
    quando ha UMA pessoa sem nome isolavel; quem
    chama garante). Devolve o episodio_id (truthy)
    se a pergunta pode sair agora, False se nao.
    Silencio de foto vazia barra; pendencia anterior
    do mesmo comodo NAO barra outra foto — entra na
    fila e o reply amarra pelo message_id."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    comodo = str(comodo or "").strip()
    if not comodo or comodo == "quarto":
        return False
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        if not cfg.get(
                "confirmacao_identidade_foto", True):
            return False
        if not cfg.get("foto_desconhecido", True):
            return False
        silencios = cfg.get(
            "foto_vazia_comodo_silencio_ate") or {}
        if agora_ts < float(
                silencios.get(comodo) or 0):
            return False
        qtd_sem_nome = quantidade_sem_nome
        if qtd_sem_nome is None:
            qtd_sem_nome = max(1, int(
                quantidade or 1) - len(nomes or []))
        if pergunta_desconhecido_casa_bloqueada(
                cfg, agora_ts, qtd_sem_nome, forcar,
                comodo=comodo):
            return False
        validade = max(5.0, float(cfg.get(
            "confirmacao_identidade_validade_min")
            or 30)) * 60
        total = int(cfg.get(
            "confirmacoes_comodo_total") or 0) + 1
        cfg["confirmacoes_comodo_total"] = total
        episodio_id = "%s-%d-%d" % (
            comodo, int(agora_ts * 1000), total)
        pendente = {
            "episodio_id": episodio_id,
            "criado_em": float(agora_ts),
            "expira_em": float(agora_ts + validade),
            "origem": "camera_" + comodo,
            "comodo": comodo,
            "quantidade": max(
                1, int(quantidade or 1)),
            "nomes": [str(n) for n in (nomes or [])
                      if str(n).strip()],
            "assin": assin if isinstance(
                assin, dict) else None,
            "andar": andar if isinstance(
                andar, dict) else None,
            "parcial": parcial if isinstance(
                parcial, dict) else None,
            "mensagem_id": None,
        }
        lista = _pendencias_comodo(cfg, agora_ts)
        lista.append(pendente)
        _salvar_pendencias_comodo(cfg, lista)
        registrar_pergunta_desconhecido_casa(
            cfg, agora_ts, comodo, qtd_sem_nome)
        if not salvar_config(cfg, pasta):
            return False
        return episodio_id


def cancelar_confirmacoes_reconhecidas(
        comodo=None, pasta=None, agora=None):
    """Reconheceu todo mundo: pergunta pendente morre.
    Ordem do Senhor (18/12 07:25): quando conseguir
    reconhecer, nao perguntar mais — foto/pergunta so
    pra desconhecido sustentado."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        mudou = False
        if not comodo or comodo == "quarto":
            for chave in (
                    "confirmacao_identidade_pendente",
                    "identidade_negada_pendente"):
                if cfg.pop(chave, None) is not None:
                    mudou = True
        if comodo and comodo != "quarto":
            lista = _pendencias_comodo(cfg, agora_ts)
            nova = [item for item in lista
                    if item.get("comodo") != comodo]
            if len(nova) != len(lista):
                _salvar_pendencias_comodo(cfg, nova)
                mudou = True
        if mudou:
            salvar_config(cfg, pasta)
        return mudou


def vincular_mensagem_confirmacao(
        episodio_id, mensagem_id, pasta=None,
        agora=None):
    """Foto saiu no Telegram: amarra o message_id ao
    episodio, pra reply ('Mãe', 'sou eu') fechar a
    foto certa mesmo com varias na fila."""
    if not episodio_id or mensagem_id is None:
        return False
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        lista = _pendencias_comodo(cfg, agora_ts)
        achou = False
        for item in lista:
            if str(item.get("episodio_id") or "") == \
                    str(episodio_id):
                try:
                    item["mensagem_id"] = int(mensagem_id)
                except Exception:
                    item["mensagem_id"] = str(mensagem_id)
                achou = True
        if not achou:
            return False
        _salvar_pendencias_comodo(cfg, lista)
        return bool(salvar_config(cfg, pasta))


def _eh_resposta_ninguem(t):
    """'Tem ninguem na foto' e variantes (ja
    normalizado, sem acento; o rabo 'na foto' pode
    ter sido tirado pela normalizacao). So vale com
    pergunta pendente — fora dela nao rouba conversa."""
    return t in (
        "tem ninguem", "nao tem ninguem",
        "nao tem ninguem na foto", "tem ninguem na foto",
        "ninguem", "ninguem ai", "ninguem na foto",
        "foto vazia", "a foto ta vazia",
        "a foto esta vazia", "quarto vazio",
        "ta vazio", "esta vazio", "nao tem pessoa",
        "nao tem pessoa nenhuma", "nenhuma pessoa",
        "nao aparece ninguem", "nao vejo ninguem",
        "sem ninguem", "nao tem alma viva") or bool(
        re.match(
            r"^(?:nao )?(?:tem|ha|aparece|vejo) "
            r"(?:ninguem|nenhuma pessoa|pessoa nenhuma)"
            r"(?: ai| aqui| no quarto| na foto)?$", t))


def _eh_resposta_ninguem_forte(t):
    """Correcao explicita da foto/aviso. Essa nunca
    cai no cerebro (print 06:28: virou textao com
    selo de troca), mesmo sem pendencia fresca."""
    return t in (
        "tem ninguem", "nao tem ninguem",
        "nao tem ninguem na foto",
        "tem ninguem na foto", "ninguem na foto",
        "foto vazia", "a foto ta vazia",
        "a foto esta vazia", "nao aparece ninguem",
        "nao vejo ninguem", "nao tem pessoa",
        "nao tem pessoa nenhuma",
        "nenhuma pessoa")


def _pendencia_negada(cfg, agora_ts):
    pendente = cfg.get("identidade_negada_pendente")
    if not isinstance(pendente, dict):
        return None
    if float(pendente.get("expira_em") or 0) < agora_ts:
        return None
    return pendente


def _nome_resposta_negada(texto, t, etapa):
    """Nome dito na foto: 'é a Maria', 'registra como
    João Pedro', 'nome dela é Ana', parentesco/nome
    conhecido sozinho ('Mãe' = Leila, print 06:39) ou,
    com a pergunta aberta, só 'Maria'."""
    trecho = None
    padroes = (
        r"^(?:conhecido|conhecida|registra conhecido|"
        r"registrar conhecido|cadastra conhecido|"
        r"cadastrar conhecido)(?:,| )+(?:e|eh) (.+)$",
        r"^(?:registra|registrar|cadastra|cadastrar) "
        r"(?:como |ele como |ela como )?(.+)$",
        r"^(?:o )?nome (?:dele|dela|da pessoa|do "
        r"conhecido|da conhecida)? ?(?:e|eh) (.+)$",
        r"^(?:esse|essa|ele|ela|a pessoa) "
        r"(?:e|eh) (.+)$",
        r"^(?:e|eh) (.+)$",
    )
    for padrao in padroes:
        m = re.match(padrao, t)
        if m:
            trecho = m.group(1)
            break
    if trecho is None and (
            etapa in ("nome", "direto")
            or t in _PARENTESCO_IDENT
            or t in _NOMES_CONHECIDOS_IDENT):
        trecho = t
    if not trecho:
        return None
    trecho = re.sub(r"^(?:o|a) ", "", trecho.strip())
    # v7.29.8: Muse/DUKA sao nos da sala, nunca
    # pessoa da camera (erro 21/12 16:23: "Muse"
    # virou conhecido). Senhor ja estava na lista.
    if trecho in ("muse", "duka", "ultron",
                  "carlos", "duda", "senhor", "eu",
                  "sim", "nao", "sou eu", "nao sou eu",
                  "conhecido", "conhecida", "estranho",
                  "estranha", "desconhecido",
                  "desconhecida", "ninguem",
                  "tem ninguem na foto"):
        return None
    nome, _conhecido = _resolver_nome_identificacao(
        trecho)
    if not nome or nome == "Carlos":
        return None
    originais = {}
    for token in re.findall(r"[^\W\d_]+", str(texto or ""),
                            flags=re.UNICODE):
        originais.setdefault(
            _sem_acento(token).lower(), token.capitalize())
    return " ".join(
        originais.get(_sem_acento(p).lower(), p)
        for p in nome.split())


def _criar_pendencia_confirmacao(cfg, rostos, agora_ts,
                                 origem, conta_total=1,
                                 sustentada=False,
                                 forcar=False):
    """Uma pessoa incerta SUSTENTADA no quadro ->
    pendencia da foto/pergunta. Leitura unica/fugaz
    nunca pergunta (foto vazia de 18/12). So
    assinatura numerica do corpo fica guardada (a
    foto em si segue a regra do desconhecido: local
    600 + Telegram pareado). Corpo parecido com um
    'nao' recente nao gera pergunta nova."""
    if not sustentada:
        return False
    if not forcar and agora_ts < float(
            cfg.get("foto_vazia_silencio_ate") or 0):
        return False
    if not cfg.get("confirmacao_identidade_foto", True):
        return False
    if not cfg.get("foto_desconhecido", True):
        return False
    if int(conta_total or 0) != 1:
        return False
    if _pendencia_confirmacao(cfg, agora_ts):
        return True
    assin = None
    parcial = None
    try:
        import identidade_parcial as _ip_conf
        parciais = [r.get("descritor_parcial")
                    for r in (rostos or [])
                    if isinstance(r, dict)
                    and _ip_conf.descritor_valido(
                        r.get("descritor_parcial"))]
        if len(parciais) == 1:
            parcial = parciais[0]
            if _ip_conf.semelhante_negado(
                    cfg, parcial, agora_ts):
                return False
    except Exception:
        parcial = None
    try:
        import identidade_corpo as _id_conf
        corpos = [r for r in (rostos or [])
                  if isinstance(r, dict)
                  and _id_conf.assinatura(r)]
        if len(corpos) == 1:
            assin = _id_conf.assinatura(corpos[0])
        if assin and _id_conf.semelhante_negado(
                cfg, assin, agora_ts):
            return False
        historico = cfg.get("trilha_corpo_historico") or []
        andar = _id_conf.caracteristicas_andar(historico)
    except Exception:
        andar = None
    validade = max(5.0, float(cfg.get(
        "confirmacao_identidade_validade_min") or 30)) * 60
    cfg["confirmacao_identidade_pendente"] = {
        "criado_em": float(agora_ts),
        "expira_em": float(agora_ts + validade),
        "origem": str(origem or ""),
        "assin": assin,
        "andar": andar,
        "parcial": parcial,
    }
    return True


def reconhecer_resposta_confirmacao(
        texto, pasta=None, agora=None,
        contexto_resposta=False,
        contexto_comodo=None,
        contexto_mensagem_id=None,
        contexto_episodio_id=None):
    """Resposta do dono a foto de confirmacao fresca:
    sim/nao, nome direto ('Mãe', 'é a Leila', 'Maria')
    ou 'tem ninguem na foto'. Reply amarra pelo
    message_id/episodio quando da; fora de pendencia,
    'sim' continua confirmacao comum e 'sou eu'
    identificacao comum (outros donos)."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    try:
        cfg = carregar_config(pasta)
    except Exception:
        return None
    t = _normalizar_identificacao(texto)
    comodo_ctx = str(contexto_comodo or "").strip()
    # Foto certa: message_id/episodio manda; depois
    # comodo citado; sem citacao, a mais recente.
    selecionada = None
    ambiguo = False
    if contexto_episodio_id:
        selecionada = _pendencia_comodo(
            cfg, agora_ts,
            episodio_id=contexto_episodio_id)
    if selecionada is None and \
            contexto_mensagem_id is not None:
        selecionada = _pendencia_comodo(
            cfg, agora_ts,
            mensagem_id=contexto_mensagem_id)
    pendencias = _pendencias_comodo(cfg, agora_ts)
    if selecionada is None and comodo_ctx and \
            comodo_ctx != "quarto":
        candidatas = [item for item in pendencias
                      if item.get("comodo")
                      == comodo_ctx]
        if len(candidatas) == 1:
            selecionada = candidatas[0]
        elif len(candidatas) > 1 and \
                contexto_resposta:
            # Citou uma foto, mas ela nao foi amarrada
            # (foto antiga/envio sem id): nao chuta qual
            # corpo e de quem — amostra errada envenena.
            ambiguo = True
        elif candidatas:
            selecionada = candidatas[-1]
    if selecionada is None and not ambiguo and \
            not comodo_ctx and pendencias:
        selecionada = pendencias[-1]
    pendente_comodo = selecionada
    episodio_id = (selecionada or {}).get(
        "episodio_id") or ""
    # Foto vazia: cancela a pergunta certa sem virar
    # nome/estranho. Frase forte e local SEMPRE.
    if _eh_resposta_ninguem_forte(t) or (
            _eh_resposta_ninguem(t) and (
                contexto_resposta
                or _pendencia_confirmacao(cfg, agora_ts)
                or pendencias
                or _pendencia_negada(cfg, agora_ts))):
        return {"tipo": "confirmacao_identidade",
                "confirmou": False,
                "classificacao": "ninguem",
                "comodo": comodo_ctx or (
                    (pendente_comodo or {}).get(
                        "comodo") or ""),
                "episodio_id": episodio_id,
                "contexto_resposta":
                    bool(contexto_resposta)}
    negada = _pendencia_negada(cfg, agora_ts)
    # Nome direto numa foto nova manda sobre a negada
    # antiga de outra foto (reply amarrado).
    if negada and not (selecionada and (
            contexto_mensagem_id is not None
            or contexto_episodio_id)):
        etapa = str(negada.get("etapa") or "tipo")
        base = {"tipo": "confirmacao_identidade",
                "confirmou": False,
                "comodo": negada.get("comodo") or "",
                "episodio_id": negada.get(
                    "episodio_id") or "",
                "contexto_resposta":
                    bool(contexto_resposta)}
        if t in ("deixa pra la", "deixa para la",
                 "cancela", "cancelar", "nao registra",
                 "nao precisa", "esquece"):
            return dict(base, classificacao="cancelar")
        if t in ("nao sou eu", "nao", "nego",
                 "nao confirmo"):
            return dict(
                base, classificacao="perguntar_tipo")
        if re.match(
                r"^(?:e |eh )?(?:um |uma )?"
                r"(?:estranho|estranha|desconhecido|"
                r"desconhecida|intruso|intrusa)$", t) or \
                t in ("nao conheco", "eu nao conheco",
                      "nunca vi", "nao sei quem e"):
            return dict(base, classificacao="estranho")
        nome = _nome_resposta_negada(texto, t, etapa)
        if nome:
            return dict(base, classificacao="conhecido",
                        nome=nome)
        if re.match(
                r"^(?:e |eh )?(?:um |uma )?"
                r"(?:conhecido|conhecida)$", t) or t in (
                "registra conhecido",
                "registrar conhecido",
                "cadastra conhecido",
                "cadastrar conhecido",
                "registra como conhecido",
                "registrar como conhecido"):
            return dict(
                base, classificacao="perguntar_nome")
        if selecionada is None:
            return None
    pendente_quarto = _pendencia_confirmacao(
        cfg, agora_ts)
    if selecionada:
        comodo_resposta = selecionada.get(
            "comodo") or ""
    elif comodo_ctx == "quarto" and pendente_quarto:
        comodo_resposta = ""
    elif pendente_quarto and not comodo_ctx:
        comodo_resposta = ""
    elif ambiguo:
        comodo_resposta = comodo_ctx
    else:
        return None
    base = {"tipo": "confirmacao_identidade",
            "comodo": comodo_resposta,
            "episodio_id": episodio_id,
            "contexto_resposta":
                bool(contexto_resposta)}
    if ambiguo:
        # "a anterior e a Mae" / "a ultima sou eu"
        # desambigua sem chutar corpo de ninguem.
        candidatas = [item for item in pendencias
                      if item.get("comodo")
                      == comodo_ctx]
        m_ant = re.match(
            r"^(?:a |na )?(anterior|primeira|ultima|"
            r"mais recente)(?: foto)?[ ,]+(.+)$", t)
        if m_ant and len(candidatas) >= 2:
            selecionada = candidatas[0] if \
                m_ant.group(1) in (
                    "anterior", "primeira") \
                else candidatas[-1]
            resto = m_ant.group(2)
            base = dict(
                base,
                episodio_id=selecionada.get(
                    "episodio_id") or "")
            if resto in ("sou eu", "sim", "e eu"):
                return dict(base, confirmou=True)
            if resto in ("nao sou eu", "nao"):
                return dict(base, confirmou=False)
            nome_ant = _nome_resposta_negada(
                texto, resto, "direto")
            if nome_ant:
                return dict(
                    base, confirmou=False,
                    classificacao="conhecido_direto",
                    nome=nome_ant)
        # So intercepta resposta que seria da foto;
        # conversa comum segue o caminho dela.
        if t in ("sim", "sou eu", "nao", "nao sou eu") \
                or _nome_resposta_negada(
                    texto, t, "direto"):
            return dict(base, confirmou=False,
                        classificacao="ambiguo")
        return None
    if t in ("sim", "sou eu", "e eu", "eh eu", "eu",
             "esse sou eu", "essa sou eu", "confirmo",
             "sou eu sim", "sim sou eu"):
        return dict(base, confirmou=True)
    if t in ("nao", "nao sou eu", "nao sou",
             "esse nao sou eu", "essa nao sou eu",
             "nao e eu", "nego", "nao confirmo"):
        return dict(base, confirmou=False)
    if re.match(
            r"^(?:e |eh )?(?:um |uma )?"
            r"(?:estranho|estranha|desconhecido|"
            r"desconhecida|intruso|intrusa)$", t):
        return dict(base, confirmou=False,
                    classificacao="estranho_direto")
    # Nome direto, sem precisar negar antes:
    # "Mãe" / "é minha mãe" / "Leila" / "Maria".
    nome = _nome_resposta_negada(texto, t, "direto")
    if nome:
        return dict(base, confirmou=False,
                    classificacao="conhecido_direto",
                    nome=nome)
    return None


def _aprender_parcial_pendente(cfg, pendente, nome,
                               fonte, comodo,
                               agora_ts):
    """Foto confirmada ensina mao/tatuagem/parcial
    daquela pessoa (descritor numerico, sem foto)."""
    try:
        import identidade_parcial as _ip_resp
        return _ip_resp.aprender(
            cfg, (pendente or {}).get("parcial"),
            nome=nome, fonte=fonte,
            comodo=comodo or "quarto",
            agora_ts=agora_ts)
    except Exception:
        return {"aprendido": False, "amostras": 0}


def _negar_parcial_pendente(cfg, pendente, agora_ts):
    try:
        import identidade_parcial as _ip_neg
        return _ip_neg.registrar_negado(
            cfg, (pendente or {}).get("parcial"),
            agora_ts)
    except Exception:
        return False


def responder_confirmacao_identidade(
        confirmou, pasta=None, agora=None,
        classificacao=None, nome=None,
        comodo=None, episodio_id=None):
    """Fecha a pendencia ensinando: sim aprende corpo/
    andar; nome direto ('Mãe') registra conhecido com
    amostra daquela camera; nao guarda negado e
    pergunta estranho ou conhecido. Devolve
    (texto, estado)."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    nome_conhecido = None
    nome_conhecido_comodo = ""
    registro_conhecido = None
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        if classificacao == "ninguem":
            # Foto vazia: nao havia pessoa. Cancela a
            # pergunta certa (quarto ou comodo), NAO
            # registra negado/estranho/conhecido e cala
            # o falso episodio. Sem pendencia fresca
            # tambem responde local e curto: a frase
            # forte nunca vira conversa de cerebro.
            pendente_comodo = _pendencia_comodo(
                cfg, agora_ts,
                episodio_id=episodio_id) or \
                _pendencia_comodo(
                    cfg, agora_ts,
                    comodo=str(comodo or "").strip()
                    or None)
            negada_atual = _pendencia_negada(
                cfg, agora_ts)
            comodo_alvo = str(comodo or "").strip() or (
                (pendente_comodo or {}).get("comodo")
                or (negada_atual or {}).get("comodo")
                or "")
            silencio_min = max(5.0, float(cfg.get(
                "foto_vazia_silencio_min") or 30))
            silencio_ate = agora_ts + silencio_min * 60
            if comodo_alvo and comodo_alvo != "quarto":
                _remover_pendencia_comodo(
                    cfg, agora_ts,
                    episodio_id=episodio_id or (
                        (pendente_comodo or {}).get(
                            "episodio_id")),
                    comodo=comodo_alvo)
                if negada_atual and \
                        negada_atual.get(
                            "comodo") == comodo_alvo and \
                        (not episodio_id or
                         negada_atual.get(
                             "episodio_id")
                         == episodio_id):
                    cfg.pop(
                        "identidade_negada_pendente",
                        None)
                silencios = dict(cfg.get(
                    "foto_vazia_comodo_silencio_ate")
                    or {})
                silencios[comodo_alvo] = silencio_ate
                cfg["foto_vazia_comodo_silencio_ate"] = \
                    silencios
                rotulo = {
                    "sala": "sala",
                    "entrada": "entrada",
                    "cozinha": "cozinha",
                    "varanda": "varanda",
                    "garagem": "garagem",
                    "quintal": "quintal",
                    "corredor": "corredor",
                    "escritorio": "escritório",
                    "area": "área",
                    "portao": "portão",
                }.get(comodo_alvo, comodo_alvo)
                texto = (
                    "Desculpa, Senhor — foto vazia "
                    "na %s, não tinha ninguém. "
                    "Cancelei o aviso e não registrei "
                    "ninguém." % rotulo)
            else:
                cfg.pop(
                    "confirmacao_identidade_pendente",
                    None)
                if not (negada_atual and
                        negada_atual.get("comodo")):
                    cfg.pop(
                        "identidade_negada_pendente",
                        None)
                cfg["entrada_sem_nome_avisada"] = False
                cfg["entrada_sem_nome_em"] = 0
                cfg["entrada_sem_nome_reconhecido"] = ""
                cfg["corpo_volta_avisado"] = False
                cfg["desconhecido_episodio_avisado"] = \
                    False
                cfg["foto_vazia_silencio_ate"] = \
                    silencio_ate
                texto = (
                    "Desculpa, Senhor — foto vazia, "
                    "não tinha ninguém. Cancelei o "
                    "aviso e não registrei ninguém.")
            cfg["fotos_vazias_identidade"] = int(
                cfg.get("fotos_vazias_identidade")
                or 0) + 1
            salvar_config(cfg, pasta)
            return texto, {
                "confirmou": False,
                "classificacao": "ninguem",
                "comodo": comodo_alvo,
                "foto_vazia": True,
                "silencio_ate": silencio_ate}
        if classificacao == "ambiguo":
            salvar_config(cfg, pasta)
            return ("Tem mais de uma foto dessa "
                    "câmera esperando, Senhor, e não "
                    "quero guardar o corpo errado. "
                    "Me diz 'a anterior é a Mãe' ou "
                    "'a última sou eu', do jeito que "
                    "for."), {
                        "confirmou": False,
                        "classificacao": classificacao,
                        "comodo": comodo}
        if classificacao in (
                "conhecido_direto", "estranho_direto"):
            # Nome/estranho direto na foto, sem negar
            # antes: fecha SO esse episodio e guarda a
            # amostra do corpo daquela camera.
            if comodo:
                pendente = _remover_pendencia_comodo(
                    cfg, agora_ts,
                    episodio_id=episodio_id,
                    comodo=comodo)
            else:
                pendente = _pendencia_confirmacao(
                    cfg, agora_ts)
                cfg.pop(
                    "confirmacao_identidade_pendente",
                    None)
            if not pendente:
                salvar_config(cfg, pasta)
                return ("Não tenho essa foto pendente "
                        "agora, Senhor.", {
                            "confirmou": False,
                            "classificacao": classificacao,
                            "motivo": "sem_pendencia"})
            if classificacao == "estranho_direto":
                _negar_parcial_pendente(
                    cfg, pendente, agora_ts)
                cfg["estranhos_identidade"] = int(
                    cfg.get("estranhos_identidade")
                    or 0) + 1
                cfg["ultimo_estranho_identidade_em"] = \
                    agora_ts
                salvar_config(cfg, pasta)
                return ("Entendido, Senhor. Tratei "
                        "como estranho: não registrei "
                        "nome e continuo de olho."), {
                            "confirmou": False,
                            "classificacao": classificacao,
                            "comodo": comodo,
                            "episodio_id": episodio_id}
            nome_conhecido = str(nome or "").strip()
            nome_conhecido_comodo = comodo or ""
            try:
                import identidade_corpo as _id_dir
                registro_conhecido = \
                    _id_dir.registrar_conhecido(
                        cfg, nome_conhecido,
                        pendente.get("assin"),
                        andar=pendente.get("andar"),
                        agora_ts=agora_ts,
                        comodo=comodo or None)
            except Exception:
                registro_conhecido = {
                    "registrado": False,
                    "nome": nome_conhecido,
                    "amostras": 0}
            _aprender_parcial_pendente(
                cfg, pendente, nome_conhecido,
                "foto_confirmada", comodo, agora_ts)
            cfg["conhecidos_registrados_identidade"] = \
                int(cfg.get(
                    "conhecidos_registrados_"
                    "identidade") or 0) + 1
            salvar_config(cfg, pasta)
        elif classificacao:
            negada = _pendencia_negada(cfg, agora_ts)
            if not negada:
                cfg.pop("identidade_negada_pendente", None)
                salvar_config(cfg, pasta)
                return ("Não tenho pergunta de identidade "
                        "pendente agora, Senhor.", {
                            "confirmou": False,
                            "classificacao": classificacao,
                            "motivo": "sem_pendencia"})
            validade = max(5.0, float(cfg.get(
                "confirmacao_identidade_validade_min")
                or 30)) * 60
            if classificacao == "perguntar_tipo":
                negada["etapa"] = "tipo"
                negada["expira_em"] = agora_ts + validade
                cfg["identidade_negada_pendente"] = negada
                salvar_config(cfg, pasta)
                return ("Entendido, Senhor. Não é você. "
                        + PERGUNTA_IDENTIDADE_NEGADA), {
                            "confirmou": False,
                            "classificacao": classificacao,
                            "aguardando_classificacao": True}
            if classificacao == "perguntar_nome":
                negada["etapa"] = "nome"
                negada["expira_em"] = agora_ts + validade
                cfg["identidade_negada_pendente"] = negada
                salvar_config(cfg, pasta)
                return ("Qual o nome dele ou dela, "
                        "Senhor?"), {
                            "confirmou": False,
                            "classificacao": classificacao,
                            "aguardando_nome": True}
            cfg.pop("identidade_negada_pendente", None)
            if classificacao == "cancelar":
                salvar_config(cfg, pasta)
                return ("Deixei pra lá, Senhor. Não "
                        "registrei essa pessoa."), {
                            "confirmou": False,
                            "classificacao": classificacao}
            if classificacao == "estranho":
                _negar_parcial_pendente(
                    cfg, negada, agora_ts)
                cfg["estranhos_identidade"] = int(
                    cfg.get("estranhos_identidade") or 0) + 1
                cfg["ultimo_estranho_identidade_em"] = \
                    agora_ts
                salvar_config(cfg, pasta)
                return ("Entendido, Senhor. Tratei como "
                        "estranho: não registrei nome e "
                        "continuo de olho."), {
                            "confirmou": False,
                            "classificacao": classificacao}
            if classificacao == "conhecido" and nome:
                nome_conhecido = str(nome).strip()
                nome_conhecido_comodo = \
                    negada.get("comodo") or ""
                try:
                    import identidade_corpo as _id_conh
                    registro_conhecido = \
                        _id_conh.registrar_conhecido(
                            cfg, nome_conhecido,
                            negada.get("assin"),
                            andar=negada.get("andar"),
                            agora_ts=agora_ts,
                            comodo=nome_conhecido_comodo
                            or None)
                except Exception:
                    registro_conhecido = {
                        "registrado": False,
                        "nome": nome_conhecido,
                        "amostras": 0}
                _aprender_parcial_pendente(
                    cfg, negada, nome_conhecido,
                    "foto_confirmada",
                    nome_conhecido_comodo, agora_ts)
                cfg["conhecidos_registrados_identidade"] = \
                    int(cfg.get(
                        "conhecidos_registrados_"
                        "identidade") or 0) + 1
                salvar_config(cfg, pasta)
            else:
                salvar_config(cfg, pasta)
                return ("Não entendi se é estranho ou "
                        "conhecido, Senhor. "
                        + PERGUNTA_IDENTIDADE_NEGADA), {
                            "confirmou": False,
                            "classificacao": classificacao,
                            "motivo": "classificacao_invalida"}
    if nome_conhecido and nome_conhecido_comodo:
        # Foto era de outro comodo: registra nome +
        # amostra do corpo DAQUELA camera, sem marcar
        # presenca/saida do quarto.
        rotulo_conh = {
            "sala": "sala", "entrada": "entrada",
            "cozinha": "cozinha", "varanda": "varanda",
            "garagem": "garagem", "quintal": "quintal",
            "corredor": "corredor",
            "escritorio": "escritório",
            "area": "área", "portao": "portão",
        }.get(nome_conhecido_comodo,
              nome_conhecido_comodo)
        amostras_conh = int(
            (registro_conhecido or {}).get("amostras")
            or 0)
        if amostras_conh:
            texto_conh = (
                "Entendido, Senhor — é %s na %s. "
                "Guardei uma amostra do corpo dela "
                "nessa câmera (%d no total); com mais "
                "confirmações eu reconheço melhor, "
                "sem inventar nome com uma só."
                % (nome_conhecido, rotulo_conh,
                   amostras_conh)
                if nome_conhecido in (
                    "Leila", "Yasmin", "Lorena",
                    "Riana", "Maria da Penha")
                else
                "Registrei %s como conhecido na %s, "
                "Senhor, e guardei uma amostra do "
                "corpo nessa câmera (%d no total)."
                % (nome_conhecido, rotulo_conh,
                   amostras_conh))
        else:
            texto_conh = (
                "Registrei %s como conhecido na %s, "
                "Senhor. Sem medida boa do corpo "
                "nessa foto, guardei só o nome dessa "
                "confirmação."
                % (nome_conhecido, rotulo_conh))
            if nome_conhecido in (
                    "Leila", "Yasmin", "Lorena",
                    "Riana", "Maria da Penha"):
                texto_conh = (
                    "Entendido, Senhor — é %s na %s. "
                    "Sem medida boa do corpo nessa "
                    "foto, guardei só o nome dessa "
                    "confirmação."
                    % (nome_conhecido, rotulo_conh))
        return texto_conh, {
            "confirmou": False,
            "classificacao": "conhecido",
            "comodo": nome_conhecido_comodo,
            "nome": nome_conhecido,
            "registro_conhecido": registro_conhecido}
    if nome_conhecido:
        estado = registrar_identificacao(
            nome_conhecido, pasta=pasta, agora=agora,
            contexto_resposta=True)
        amostra = (estado or {}).get("amostra") or {}
        texto = ("Registrei %s como conhecido, Senhor."
                 % nome_conhecido)
        if amostra.get("aprendida"):
            texto += " Amostra do rosto guardada."
        elif amostra.get("em_andamento"):
            texto += " Guardando uma amostra desse rosto."
        elif (registro_conhecido or {}).get("amostras"):
            texto += (" Guardei o corpo/jeito pra "
                      "reconhecer melhor.")
        else:
            texto += (" Sem medida boa agora, guardei "
                      "só o nome e a presença.")
        return texto, {
            "confirmou": False,
            "classificacao": "conhecido",
            "nome": nome_conhecido,
            "registro_conhecido": registro_conhecido,
            "identificacao": estado}
    if comodo:
        with _CONFIG_LOCK:
            cfg = carregar_config(pasta)
            pendente = _remover_pendencia_comodo(
                cfg, agora_ts,
                episodio_id=episodio_id,
                comodo=comodo)
            if not pendente or pendente.get(
                    "comodo") != comodo:
                salvar_config(cfg, pasta)
                return ("Não tenho pergunta de "
                        "identidade pendente agora, "
                        "Senhor.", {
                            "confirmou": None,
                            "comodo": comodo,
                            "motivo": "sem_pendencia"})
            rotulo = {
                "sala": "sala", "entrada": "entrada",
                "cozinha": "cozinha",
                "varanda": "varanda",
                "garagem": "garagem",
                "quintal": "quintal",
                "corredor": "corredor",
                "escritorio": "escritório",
                "area": "área", "portao": "portão",
            }.get(comodo, comodo)
            if confirmou:
                cfg["confirmacoes_comodo"] = int(
                    cfg.get("confirmacoes_comodo")
                    or 0) + 1
                cfg["ultima_confirmacao_comodo"] = {
                    "comodo": comodo,
                    "nome": "Carlos",
                    "quando": float(agora_ts),
                    "quantidade": pendente.get(
                        "quantidade") or 1}
                aprendizado_comodo = {
                    "aprendido": False}
                try:
                    import identidade_corpo as _id_dono
                    aprendizado_comodo = \
                        _id_dono.aprender_confirmado(
                            cfg, pendente.get("assin"),
                            andar=pendente.get("andar"),
                            agora_ts=agora_ts,
                            comodo=comodo)
                except Exception:
                    pass
                aprendizado_parcial_comodo = \
                    _aprender_parcial_pendente(
                        cfg, pendente, "Carlos",
                        "foto_confirmada", comodo,
                        agora_ts)
                salvar_config(cfg, pasta)
                if aprendizado_parcial_comodo.get(
                        "aprendido"):
                    texto_dono = (
                        "Entendido, Senhor. Era você "
                        "na %s — registrei sua mão/"
                        "tatuagem dessa câmera pra "
                        "reconhecer só pelo parcial, "
                        "sem perguntar de novo."
                        % rotulo)
                elif aprendizado_comodo.get("aprendido"):
                    texto_dono = (
                        "Entendido, Senhor. Era você "
                        "na %s — guardei uma amostra "
                        "do seu corpo nessa câmera "
                        "pra reconhecer melhor."
                        % rotulo)
                else:
                    texto_dono = (
                        "Entendido, Senhor. Era você "
                        "na %s — registrei a "
                        "confirmação; sem medida boa "
                        "do corpo, não guardei amostra "
                        "nova dessa câmera." % rotulo)
                return texto_dono, {
                    "confirmou": True,
                    "comodo": comodo,
                    "episodio_id": episodio_id,
                    "aprendizado": aprendizado_comodo,
                    "aprendizado_parcial":
                        aprendizado_parcial_comodo}
            validade = max(5.0, float(cfg.get(
                "confirmacao_identidade_validade_min")
                or 30)) * 60
            cfg["identidade_negada_pendente"] = {
                "criado_em": float(agora_ts),
                "expira_em": float(agora_ts + validade),
                "origem": pendente.get("origem") or "",
                "comodo": comodo,
                "episodio_id": pendente.get(
                    "episodio_id") or episodio_id,
                "quantidade": pendente.get(
                    "quantidade") or 1,
                "assin": pendente.get("assin"),
                "andar": pendente.get("andar"),
                "parcial": pendente.get("parcial"),
                "etapa": "tipo",
            }
            cfg["negacoes_identidade"] = int(
                cfg.get("negacoes_identidade") or 0) + 1
            salvar_config(cfg, pasta)
        return ("Entendido, Senhor. Não é você na %s "
                "— não vou chamar essa pessoa pelo "
                "seu nome. " % rotulo
                + PERGUNTA_IDENTIDADE_NEGADA), {
                    "confirmou": False,
                    "comodo": comodo,
                    "aguardando_classificacao": True}
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        pendente = _pendencia_confirmacao(cfg, agora_ts)
        if not pendente:
            cfg.pop("confirmacao_identidade_pendente",
                    None)
            salvar_config(cfg, pasta)
            return ("Não tenho pergunta de identidade "
                    "pendente agora, Senhor.", {
                        "confirmou": None,
                        "motivo": "sem_pendencia"})
        assin = pendente.get("assin")
        andar = pendente.get("andar")
        cfg.pop("confirmacao_identidade_pendente", None)
        aprendizado = {"aprendido": False}
        aprendizado_parcial = {"aprendido": False}
        if confirmou:
            aprendizado_parcial = \
                _aprender_parcial_pendente(
                    cfg, pendente, "Carlos",
                    "foto_confirmada", "quarto",
                    agora_ts)
        else:
            _negar_parcial_pendente(
                cfg, pendente, agora_ts)
        try:
            import identidade_corpo as _id_resp
            if confirmou:
                aprendizado = _id_resp.aprender_confirmado(
                    cfg, assin, andar=andar,
                    agora_ts=agora_ts)
                cfg["confirmacoes_identidade"] = int(
                    cfg.get("confirmacoes_identidade")
                    or 0) + 1
            else:
                aprendizado = {
                    "aprendido": _id_resp.registrar_negado(
                        cfg, assin, agora_ts),
                    "negado": True}
                cfg["negacoes_identidade"] = int(
                    cfg.get("negacoes_identidade") or 0) + 1
        except Exception:
            pass
        if not confirmou:
            validade = max(5.0, float(cfg.get(
                "confirmacao_identidade_validade_min")
                or 30)) * 60
            cfg["identidade_negada_pendente"] = {
                "criado_em": float(agora_ts),
                "expira_em": float(agora_ts + validade),
                "origem": pendente.get("origem") or "",
                "assin": assin,
                "andar": andar,
                "parcial": pendente.get("parcial"),
                "etapa": "tipo",
            }
        salvar_config(cfg, pasta)
    if confirmou:
        estado = registrar_identificacao(
            "Carlos", pasta=pasta, agora=agora,
            contexto_resposta=True)
        if aprendizado_parcial.get("aprendido"):
            texto = ("Entendido, Senhor. Era você — "
                     "registrei sua mão/tatuagem pra "
                     "reconhecer só pelo parcial, sem "
                     "perguntar de novo.")
        elif aprendizado.get("aprendido"):
            texto = ("Entendido, Senhor. Era você — "
                     "guardei esse corpo/jeito pra "
                     "reconhecer melhor de costas.")
        else:
            texto = ("Entendido, Senhor. Era você. "
                     "Sem medida do corpo na foto, "
                     "não guardei amostra nova.")
        return texto, {"confirmou": True,
                       "aprendizado": aprendizado,
                       "aprendizado_parcial":
                           aprendizado_parcial,
                       "identificacao": estado}
    return ("Entendido, Senhor. Não é você — não vou "
            "chamar essa pessoa pelo seu nome. "
            + PERGUNTA_IDENTIDADE_NEGADA), {
                "confirmou": False,
                "aprendizado": aprendizado,
                "aguardando_classificacao": True}

class DetectorEntradaSaida(object):
    """Logica pura (testavel sem camera): recebe leituras
    de rostos [{nome, reconhecido}] e devolve eventos
    [{tipo, nome, texto, foto, urgente, canais, aviso}].
    canais diz onde avisa ("conversa"/"telegram"); aviso
    False = so Diario (interruptor desligado/cooldown).
    Estado persiste no config (presente/ausente/ultima
    vez), pra reinicio nao inventar entrada de quem ja
    estava nem perder ausencia ja registrada."""

    def __init__(self, pasta=None, relogio=None):
        self.pasta = pasta
        self.relogio = relogio or datetime.now
        self._lock = threading.Lock()
        self._desconhecido_leituras = 0
        self._desconhecido_primeira_ts = 0.0
        self._desconhecido_ultima_ts = 0.0
        # v7.19.1 pessoa sem nome sustentada (entrada):
        # candidato so vira aviso/foto com leituras
        # distintas espalhadas no tempo, ainda presente.
        self._sem_nome_leituras = 0
        self._sem_nome_primeira_ts = 0.0
        self._sem_nome_ultima_ts = 0.0
        self._desconhecido_avisado_em = 0.0
        self._presentes = set()
        self._pendente_volta = {}
        # Estado real dos olhos, contado por quem liga/
        # desliga a thread (modo_vivo): pra confessar
        # "olhos desligados" em vez de fingir presenca.
        self.olhos_abertos = None
        self.olhos_motivo = ""
        self.ultima_leitura_ts = 0.0
        self.ultimo_brilho = None
        self.vistos_agora = set()
        self.pessoa_sem_nome_agora = False
        # v7.3.9: ultima sonda de atividade no PC, pra
        # presenca confessar "PC em uso" em vez de
        # afirmar ausencia de quem ta de perfil.
        self.ultimo_ocioso_pc_s = None
        self.ultimo_ocioso_ts = 0.0
        # v7.3.9 corpo todo: pessoa sem rosto visivel.
        self.corpo_agora = False
        # v7.4.1: contagem da ultima leitura ("Tem duas
        # pessoas no quarto?"). Nomes so reconhecidos de
        # verdade (Yasmin fraca ja vira Carlos no loop);
        # corpo sem rosto conta 1 pessoa sem nome.
        # parcial = camera cedida (so identidade de quem
        # tomou a camera): nao da pra contar todo mundo.
        self.contagem_total = 0
        self.contagem_nomes = []
        self.contagem_sem_nome = 0
        self.contagem_corpos = 0
        self.contagem_rostos = 0
        self.contagem_parcial = False
        # v7.5.7: caixa do corpo da ultima leitura
        # (ensino da regiao da cama).
        self.ultima_caixa_corpo = None
        self.ultimo_quadro_tamanho = None
        # v7.5.8: area ensinada onde a pessoa esta
        self.area_agora = ""
        # v7.6.1: movimento de pessoa da ultima leitura
        self.movimento_agora = False
        self.movimento_confirmado_agora = False
        self.movimento_area_agora = ""

    def definir_olhos(self, abertos, motivo=""):
        self.olhos_abertos = bool(abertos)
        self.olhos_motivo = str(motivo or "")
        if not abertos:
            self.vistos_agora = set()
            self.pessoa_sem_nome_agora = False
            self.corpo_agora = False
            self.contagem_total = 0
            self.contagem_nomes = []
            self.contagem_sem_nome = 0
            self.contagem_corpos = 0
            self.contagem_rostos = 0
            self.contagem_parcial = False
            self.movimento_agora = False
            self.movimento_confirmado_agora = False
            self.movimento_area_agora = ""
            # Olhos fechados: candidato sustentado nao
            # atravessa o fechamento.
            self._sem_nome_leituras = 0
            self._sem_nome_primeira_ts = 0.0
            self._sem_nome_ultima_ts = 0.0
            self._desconhecido_leituras = 0
            self._desconhecido_primeira_ts = 0.0
            self._desconhecido_ultima_ts = 0.0

    def corrigir_nome_agora(self, nome="Carlos"):
        """v7.4.1: ele corrigiu o rotulo ("essa pessoa
        nao sou eu"). Quem estava rotulado com esse
        nome vira pessoa sem nome JA (contagem e
        presenca), sem esperar a proxima leitura."""
        alvo = _sem_acento(nome).lower().strip()
        with self._lock:
            trocou = 0
            nomes = []
            for atual in self.contagem_nomes:
                if _sem_acento(atual).lower().strip() \
                        == alvo:
                    trocou += 1
                else:
                    nomes.append(atual)
            if trocou:
                self.contagem_nomes = nomes
                self.contagem_sem_nome += trocou
                self.pessoa_sem_nome_agora = True
            self.vistos_agora = {
                n for n in self.vistos_agora
                if _sem_acento(n).lower().strip() != alvo}
            self._presentes.discard(nome)
            self._pendente_volta.pop(nome, None)
        return trocou

    def identificar_agora(self, nome):
        """v7.4.4: ele disse quem e ("Sou eu"/"e a
        Yasmin"). A pessoa sem nome do quadro vira esse
        nome JA (contagem/presenca), sem esperar a
        proxima leitura e sem reavisar. Se o nome ja
        estava reconhecido, o sem nome e outra pessoa
        e fica sem nome. Devolve True se converteu."""
        nome = str(nome or "").strip()
        if not nome:
            return False
        alvo = _sem_acento(nome).lower().strip()
        converteu = False
        with self._lock:
            ja_visto = any(
                _sem_acento(n).lower().strip() == alvo
                for n in self.contagem_nomes)
            if not ja_visto and \
                    self.contagem_sem_nome > 0:
                self.contagem_sem_nome -= 1
                self.contagem_nomes.append(nome)
                if self.contagem_corpos > 0:
                    self.contagem_corpos -= 1
                converteu = True
            elif not ja_visto and \
                    self.pessoa_sem_nome_agora:
                converteu = True
            self.pessoa_sem_nome_agora = bool(
                self.contagem_sem_nome > 0)
            self.corpo_agora = bool(
                self.contagem_corpos > 0)
            self.vistos_agora.add(nome)
            self._presentes.add(nome)
            self._pendente_volta.pop(nome, None)
            self._desconhecido_leituras = 0
        return converteu

    def _deve_avisar(self, cfg, nome):
        if _sem_acento(nome).lower().strip() == "carlos":
            return bool(cfg.get("avisar_carlos"))
        return True

    def dormindo(self):
        """Escuro confirmado = dormindo (regra dele).
        Luz fraca de TV nao conta."""
        try:
            cfg = carregar_config(self.pasta)
            return bool((cfg.get("sono_estado") or {}).get(
                "escuro_confirmado"))
        except Exception:
            return False

    def estado_atual(self, agora=None):
        """Quem esta no quarto agora, pelo estado real
        persistido + ultima leitura. Sem inventar: sem
        leitura fresca, diz ha quanto tempo foi a ultima."""
        agora = agora or self.relogio()
        agora_ts = agora.timestamp()
        cfg = carregar_config(self.pasta)
        pessoas = {}
        for nome, estado in (cfg.get("pessoas") or {}).items():
            if not isinstance(estado, dict):
                continue
            ultima = float(estado.get("ultima_vez") or 0)
            pessoas[nome] = {
                "presente": bool(estado.get("presente")),
                "ultima_vez": ultima,
                "ausente_ha_s": (max(0, int(agora_ts - ultima))
                                 if ultima and not
                                 estado.get("presente")
                                 else 0),
                "visto_agora": nome in self.vistos_agora,
                "ausencia_registrada": bool(
                    estado.get("ausencia_registrada")),
                "saida_confiante": bool(
                    estado.get("saida_confiante")),
            }
        return {
            "olhos_abertos": self.olhos_abertos,
            "olhos_motivo": self.olhos_motivo,
            "ultima_leitura_ha_s": (
                max(0, int(agora_ts - self.ultima_leitura_ts))
                if self.ultima_leitura_ts else None),
            "brilho": self.ultimo_brilho,
            "pessoa_sem_nome_agora": bool(
                self.pessoa_sem_nome_agora),
            "corpo_agora": bool(self.corpo_agora),
            "identidade_corpo": dict(getattr(
                self, "identidade_corpo_agora", {}) or {}),
            "identidade_parcial": dict(getattr(
                self, "identidade_parcial_agora", {})
                or {}),
            "corpo_caixa": self.ultima_caixa_corpo,
            "quadro_tamanho":
                self.ultimo_quadro_tamanho,
            "regiao_cama": cfg.get("regiao_cama"),
            "regioes": regioes_conhecidas(pasta=self.pasta),
            "area_agora": self.area_agora,
            "movimento": {
                "agora": bool(self.movimento_agora),
                "confirmado": bool(
                    self.movimento_confirmado_agora),
                "area": self.movimento_area_agora,
            },
            "contagem": {
                "total": int(self.contagem_total),
                "nomes": list(self.contagem_nomes),
                "sem_nome": int(self.contagem_sem_nome),
                "corpos": int(self.contagem_corpos),
                "rostos": int(self.contagem_rostos),
                "parcial": bool(self.contagem_parcial),
            },
            "ultima_pessoa_ha_s": (
                max(0, int(agora_ts - float(
                    cfg.get("ultima_pessoa_ts") or 0)))
                if cfg.get("ultima_pessoa_ts") else None),
            "ultima_sem_nome_ha_s": (
                max(0, int(agora_ts - float(
                    cfg.get("ultima_sem_nome_ts") or 0)))
                if cfg.get("ultima_sem_nome_ts") else None),
            "ocioso_pc_s": (
                self.ultimo_ocioso_pc_s
                if self.ultimo_ocioso_ts
                and agora_ts - self.ultimo_ocioso_ts <= 30
                else None),
            "avisos_ligados": bool(cfg.get("ligado", True)),
            "quarto_ligado": bool(
                cfg.get("avisar_entrar_sair_quarto", True)),
            "pessoas": pessoas,
        }

    def _registrar_escuridao(self, cfg, escuro, agora):
        """Webcam escura sustentada a noite = dormiu;
        luz de volta de manha = acordou. So agregado
        por dia (minutos), sem imagem."""
        estado = cfg.setdefault("sono_estado", {})
        agora_ts = agora.timestamp()
        sustentado_s = float(
            cfg.get("escuro_sustentado_min") or 10) * 60
        if escuro:
            if not estado.get("escuro_desde"):
                estado["escuro_desde"] = agora_ts
            desde = float(estado["escuro_desde"])
            if agora_ts - desde >= sustentado_s and \
                    not estado.get("escuro_confirmado"):
                estado["escuro_confirmado"] = True
                inicio = datetime.fromtimestamp(desde)
                if inicio.hour >= 18 or inicio.hour < 6:
                    dia = inicio.strftime("%Y-%m-%d")
                    registro = cfg.setdefault(
                        "sono_dias", {}).setdefault(dia, {})
                    if "escuro_min" not in registro:
                        registro["escuro_min"] = \
                            inicio.hour * 60 + inicio.minute
        else:
            if estado.get("escuro_confirmado") and \
                    agora.hour < 12:
                dia = agora.strftime("%Y-%m-%d")
                registro = cfg.setdefault(
                    "sono_dias", {}).setdefault(dia, {})
                if "luz_min" not in registro:
                    registro["luz_min"] = \
                        agora.hour * 60 + agora.minute
            estado["escuro_desde"] = 0
            estado["escuro_confirmado"] = False
        cfg["sono_estado"] = estado

    def observar(self, rostos, agora=None, brilho=None,
                 atividade_pc_s=None,
                 celular_presente=None):
        """atividade_pc_s: segundos desde o ultimo
        teclado/mouse no PC (None = sonda indisponivel).
        v7.3.8: "saiu" so com quadro sem NENHUMA pessoa
        pela janela toda E PC ocioso pela janela toda;
        sem sonda, janela maior sem pessoa."""
        agora = agora or self.relogio()
        agora_ts = agora.timestamp()
        with self._lock, _CONFIG_LOCK:
            cfg = carregar_config(self.pasta)
            try:
                import identidade_corpo as _id_corpo
                rostos, self.identidade_corpo_agora = \
                    _id_corpo.fundir(
                        cfg, rostos, agora_ts,
                        celular_presente=celular_presente)
            except Exception:
                self.identidade_corpo_agora = {}
            try:
                import identidade_parcial as _ip_fusao
                rostos, self.identidade_parcial_agora = \
                    _ip_fusao.fundir(
                        cfg, rostos, agora_ts,
                        celular_presente=celular_presente,
                        comodo="quarto")
            except Exception:
                self.identidade_parcial_agora = {}
            pessoas = cfg.setdefault("pessoas", {})
            eventos = []
            leitura_anterior_ts = self.ultima_leitura_ts
            self.ultima_leitura_ts = agora_ts
            self.ultimo_ocioso_pc_s = atividade_pc_s
            self.ultimo_ocioso_ts = agora_ts
            self.ultimo_brilho = brilho
            escuro = brilho is not None and float(brilho) \
                < float(cfg.get("brilho_escuro") or 12)
            # Luz fraca (TV) ou escuro: nao da pra afirmar
            # ausencia — congela, sem falso saiu/voltou.
            luz_fraca = brilho is not None and \
                float(brilho) < float(
                    cfg.get("brilho_luz_fraca") or 45)
            self._registrar_escuridao(cfg, escuro, agora)
            avisos_ligados = bool(cfg.get("ligado", True))
            quarto_ligado = avisos_ligados and bool(
                cfg.get("avisar_entrar_sair_quarto", True))
            ausencia_s = max(180.0, float(
                cfg.get("ausencia_quarto_s") or 180))
            ausencia_sem_sonda_s = max(
                ausencia_s, float(
                    cfg.get("ausencia_sem_sonda_s")
                    or 300))
            cooldown_s = float(
                cfg.get("cooldown_quarto_s") or 60)
            # v7.3.9 simetria: reconhecimento e prova da
            # volta — 1 leitura confirma. A 2a leitura +
            # cooldown engoliam a volta real dele.
            leituras_volta = 1
            vistos = {}
            desconhecido = False
            pessoa_no_quadro = False
            corpo_no_quadro = False
            # v7.4.1 contagem: cada entrada e uma pessoa
            # no quadro (rosto reconhecido, rosto sem
            # nome ou corpo sem rosto). Entrada so
            # "parcial" (camera cedida) nao e pessoa:
            # marca que a conta nao e do quadro todo.
            conta_total = 0
            conta_nomes = []
            conta_sem_nome = 0
            conta_corpos = 0
            conta_rostos = 0
            conta_parcial = False
            for rosto in rostos or []:
                if not isinstance(rosto, dict):
                    continue
                if rosto.get("parcial"):
                    conta_parcial = True
                nome = str(rosto.get("nome") or "").strip()
                # v7.4.1: nome fraco/ambiguo de QUALQUER
                # pessoa (Carlos, Yasmin, outra) ou Carlos
                # em cooldown pos-correcao vira pessoa
                # SEM NOME aqui tambem — outra pessoa
                # nunca vira "To te vendo, Senhor" nem
                # "So voce no quarto". Sem confianca na
                # entrada (camera cedida: identidade ja
                # filtrada em identidade.py) mantem o
                # nome; com confianca fraca, nao.
                reconhecido = bool(
                    rosto.get("reconhecido") and nome)
                corpo_certeza = bool(
                    reconhecido and rosto.get(
                        "identidade_corpo_certeza_alta")
                    and rosto.get("fontes_identidade"))
                if reconhecido and not corpo_certeza and \
                        rosto.get("confianca") is None:
                    # Sem confianca nao ha certeza alta:
                    # identidade parcial/cedida nao arma
                    # episodio com nome (falso Yasmin).
                    reconhecido = False
                    nome = ""
                    rosto = dict(rosto)
                    rosto["rosto"] = True
                    if rosto.get("parcial"):
                        rosto["confirmado"] = False
                        pessoa_no_quadro = True
                if reconhecido and not corpo_certeza:
                    try:
                        import rosto as _rosto_lim
                        if _rosto_lim.nome_barrado(
                                nome,
                                rosto.get("confianca"),
                                agora=agora_ts,
                                brilho=rosto.get(
                                    "brilho_rosto")
                                if rosto.get(
                                    "brilho_rosto")
                                is not None else brilho,
                                qualidade_boa=rosto.get(
                                    "qualidade_boa")):
                            reconhecido = False
                            nome = ""
                            rosto = dict(rosto)
                            rosto["rosto"] = True
                    except Exception:
                        # Falha ao conferir = sem nome.
                        reconhecido = False
                        nome = ""
                        rosto = dict(rosto)
                        rosto["rosto"] = True
                if reconhecido:
                    vistos[nome] = True
                    pessoa_no_quadro = True
                    conta_total += 1
                    conta_nomes.append(nome)
                    if rosto.get("rosto", True):
                        conta_rostos += 1
                elif (rosto.get("rosto") or
                        rosto.get("corpo") or
                        rosto.get("pessoa")) and \
                        rosto.get("confirmado") is not False:
                    # v7.4.3: deteccao sem nome NAO
                    # confirmada (objeto parado/candidato
                    # nos olhos) nao e pessoa: nao conta,
                    # nao avisa, nao fotografa.
                    desconhecido = True
                    # Pessoa sem nome (perfil/longe/corpo
                    # de costas, v7.3.9) tambem e pessoa:
                    # presente, nunca vira "saiu".
                    pessoa_no_quadro = True
                    conta_total += 1
                    conta_sem_nome += 1
                    if rosto.get("corpo"):
                        corpo_no_quadro = True
                        conta_corpos += 1
                    elif rosto.get("rosto"):
                        conta_rostos += 1
            self.vistos_agora = set(vistos)
            self.area_agora = next(
                (str(_r.get("area") or "")
                 for _r in (rostos or [])
                 if isinstance(_r, dict)
                 and _r.get("area")), "")
            # v7.6.1 movimento de pessoa (sem nome)
            _mov_leitura = next(
                (_r for _r in (rostos or [])
                 if isinstance(_r, dict)
                 and _r.get("movimento")), None)
            self.movimento_agora = bool(_mov_leitura)
            self.movimento_confirmado_agora = bool(
                _mov_leitura
                and _mov_leitura.get("confirmado")
                is not False)
            self.movimento_area_agora = str(
                (_mov_leitura or {}).get("area") or "")
            self.pessoa_sem_nome_agora = bool(desconhecido)
            self.corpo_agora = bool(corpo_no_quadro)
            for _r in rostos or []:
                if isinstance(_r, dict) and \
                        _r.get("corpo") and \
                        _r.get("caixa"):
                    self.ultima_caixa_corpo = tuple(
                        int(v) for v in _r["caixa"])
                    if _r.get("quadro_tamanho"):
                        self.ultimo_quadro_tamanho = \
                            tuple(int(v) for v in
                                  _r["quadro_tamanho"])
                    break
            self.contagem_total = conta_total
            self.contagem_nomes = conta_nomes
            self.contagem_sem_nome = conta_sem_nome
            self.contagem_corpos = conta_corpos
            self.contagem_rostos = conta_rostos
            self.contagem_parcial = conta_parcial
            # v7.4.3: valores ANTES desta leitura, pra
            # provar ausencia continua (episodio fechou)
            # sem confundir com a leitura de agora.
            ultima_pessoa_anterior_ts = float(
                cfg.get("ultima_pessoa_ts") or 0)
            ultima_sem_nome_anterior_ts = float(
                cfg.get("ultima_sem_nome_ts") or 0)
            sem_nome_no_quadro = bool(desconhecido)
            if pessoa_no_quadro:
                cfg["ultima_pessoa_ts"] = agora_ts
            if desconhecido:
                # Pessoa sem nome pode ser ele de perfil:
                # zera o relogio de "quadro vazio".
                cfg["ultima_sem_nome_ts"] = agora_ts
            # v7.4.3 janela de saida confiante (mesma da
            # saida do quarto): quadro vazio pela janela
            # toda E PC ocioso pela janela toda; sem
            # sonda, janela maior. E a unica coisa que
            # fecha episodio/rearma aviso.
            if atividade_pc_s is not None:
                janela_confiante = ausencia_s
                pc_ocioso_confiante = float(
                    atividade_pc_s) >= janela_confiante
            else:
                janela_confiante = ausencia_sem_sonda_s
                pc_ocioso_confiante = True
            leitura_anterior_fresca = bool(
                leitura_anterior_ts
                and 0 <= agora_ts - leitura_anterior_ts
                <= 120)
            if not cfg.get("anti_spam_v743"):
                # Migracao da versao do spam: se alguem
                # ja estava no quadro ha pouco (ou a
                # trava velha dizia avisado), o episodio
                # ja foi avisado — atualizar nao repete.
                cfg["anti_spam_v743"] = True
                if cfg.get("corpo_volta_avisado") or (
                        ultima_pessoa_anterior_ts
                        and agora_ts
                        - ultima_pessoa_anterior_ts
                        <= 600):
                    cfg["entrada_sem_nome_avisada"] = True
                    cfg["entrada_sem_nome_em"] = float(
                        ultima_pessoa_anterior_ts
                        or agora_ts)
                    cfg.setdefault(
                        "entrada_sem_nome_reconhecido",
                        "")
            ultima_sem_nome_ts = float(
                cfg.get("ultima_sem_nome_ts") or 0)
            chegada_s = float(
                cfg.get("ausencia_chegada_min") or 15) * 60
            saida_s = float(
                cfg.get("ausencia_saida_min") or 20) * 60
            for nome in vistos:
                estado = dict(pessoas.get(nome) or {})
                ultima = float(estado.get("ultima_vez") or 0)
                presente_antes = estado.get("presente")
                ausencia_reg = bool(
                    estado.get("ausencia_registrada"))
                ausente_desde = float(
                    estado.get("ausente_desde") or 0)
                saida_confiante = bool(
                    estado.get("saida_confiante"))
                # v7.4.3: reinicio/stand-by NAO inventa
                # saida confiante pelo relogio. Antes, gap
                # sem leituras >= 15 min virava "saiu e
                # voltou" e avisava de novo quem ja estava
                # presente conhecido. Agora so avisa volta
                # depois de saida confiante REAL registrada
                # (quadro vazio + PC ocioso, com os olhos
                # rodando). Se ele saiu e voltou com o app
                # fechado, silencio — nao invento saida.
                confirmou_presente = True
                # v7.4.3 quem entrou, 1x por episodio:
                # reconheceu na entrada ou depois do aviso
                # sem nome (tentando em silencio) = 1 aviso
                # com quem e ("voce entrou" pro dono, nome
                # pros outros), Conversa + Telegram. So
                # anuncia transicao real: saida confiante
                # registrada, episodio sem nome aberto, ou
                # entrada observada com os olhos rodando
                # (leitura anterior fresca e pessoa ausente
                # ha pelo menos a janela). Presente
                # conhecido/piscada/reinicio = silencio.
                episodio_sem_nome = bool(
                    cfg.get("entrada_sem_nome_avisada")
                    and not cfg.get(
                        "entrada_sem_nome_reconhecido"))
                transicao_observada = bool(
                    leitura_anterior_fresca
                    and not presente_antes
                    and (not ultima or agora_ts - ultima
                         >= janela_confiante))
                anunciar_entrada = False
                if not presente_antes and (
                        episodio_sem_nome
                        or (ausencia_reg
                            and saida_confiante)
                        or (transicao_observada
                            and not ausencia_reg)
                        or (not _eh_quarto(nome)
                            and ultima
                            and agora_ts - ultima
                            >= chegada_s)):
                    anunciar_entrada = True
                if _eh_quarto(nome) and ausencia_reg and \
                        not presente_antes and \
                        not saida_confiante and \
                        not episodio_sem_nome:
                    # Ausencia velha/inconfiante (ex.: o
                    # falso "saiu" da v7.3.7): volta em
                    # silencio, sem aviso falso.
                    anunciar_entrada = False
                    ausencia_reg = False
                    ausente_desde = 0
                # Episodio com nome: 3 certezas altas
                # distintas em >=4 s. Leitura unica nao
                # anuncia nem arma saida nomeada.
                episodio_confirmado = bool(
                    estado.get("episodio_certeza_alta"))
                if not episodio_confirmado:
                    ultima_certeza = float(
                        estado.get("ultima_certeza_ts")
                        or 0)
                    if not ultima_certeza or \
                            agora_ts - ultima_certeza > 120:
                        estado["leituras_certeza_alta"] = 1
                        estado["primeira_certeza_ts"] = \
                            agora_ts
                    elif agora_ts - ultima_certeza >= 1:
                        estado["leituras_certeza_alta"] = \
                            int(estado.get(
                                "leituras_certeza_alta")
                                or 0) + 1
                    estado["ultima_certeza_ts"] = agora_ts
                    if anunciar_entrada:
                        estado["entrada_anunciar_pendente"] \
                            = True
                    if int(estado.get(
                            "leituras_certeza_alta")
                            or 0) >= 3 and agora_ts - float(
                                estado.get(
                                    "primeira_certeza_ts")
                                or agora_ts) >= 4:
                        episodio_confirmado = True
                        estado["episodio_certeza_alta"] = True
                        anunciar_entrada = bool(
                            anunciar_entrada or estado.get(
                                "entrada_anunciar_pendente"))
                        estado["entrada_anunciar_pendente"] \
                            = False
                    else:
                        anunciar_entrada = False
                if anunciar_entrada:
                    self._pendente_volta.pop(nome, None)
                    avisar = quarto_ligado and \
                        self._deve_avisar(cfg, nome) \
                        if not _eh_quarto(nome) \
                        else quarto_ligado
                    if avisar:
                        estado["ultimo_aviso_entrou"] = \
                            agora_ts
                    fora_s = agora_ts - (
                        ausente_desde or ultima
                        or agora_ts)
                    if _sem_acento(nome).lower() \
                            .strip() == "carlos":
                        texto = ("Você entrou no quarto, "
                                 "Senhor.")
                    else:
                        texto = ("%s entrou no quarto, "
                                 "Senhor." % nome)
                    eventos.append({
                        "tipo": "entrou_quarto",
                        "nome": nome, "foto": False,
                        "urgente": False,
                        "aviso": bool(avisar),
                        "canais": (["conversa",
                                    "telegram"]
                                   if avisar else []),
                        "ausente_s": int(fora_s),
                        "texto": texto})
                    if episodio_sem_nome:
                        # Era essa pessoa: episodio sem
                        # nome resolvido, sem repetir.
                        cfg["entrada_sem_nome_reconhecido"] \
                            = nome
                    ausencia_reg = False
                    ausente_desde = 0
                    saida_confiante = False
                estado["ultima_vez"] = agora_ts
                # v7.4.4 simetria: quem foi reconhecido
                # no quadro (ele, Yasmin, Leila, outra
                # pessoa) tem a saida avisada com nome,
                # 1x, igual a entrada — nao so ele/Yasmin.
                estado["saida_quarto_armada"] = bool(
                    episodio_confirmado)
                estado["presente"] = bool(
                    confirmou_presente)
                estado["ausencia_registrada"] = bool(
                    ausencia_reg and not confirmou_presente)
                estado["ausente_desde"] = (
                    ausente_desde if ausencia_reg
                    and not confirmou_presente else 0)
                estado["saida_confiante"] = bool(
                    saida_confiante
                    and not confirmou_presente)
                if confirmou_presente:
                    estado["avisou_saida"] = False
                    self._presentes.add(nome)
                else:
                    self._presentes.discard(nome)
                pessoas[nome] = estado
                if _sem_acento(nome).lower().strip() \
                        == "carlos":
                    dias = cfg.setdefault("sono_dias", {})
                    dia = agora.strftime("%Y-%m-%d")
                    registro = dias.setdefault(dia, {})
                    minutos = agora.hour * 60 + agora.minute
                    if "primeiro_min" not in registro:
                        registro["primeiro_min"] = minutos
                    registro["ultimo_min"] = minutos
                    cfg["sono_dias"] = dict(
                        sorted(dias.items())[-60:])
            for nome, bruto in list(pessoas.items()):
                if nome in vistos:
                    continue
                self._pendente_volta.pop(nome, None)
                estado = dict(bruto or {})
                ultima = float(estado.get("ultima_vez") or 0)
                if not ultima or luz_fraca or \
                        conta_parcial:
                    # Escuro/luz fraca/camera cedida
                    # (leitura parcial): congela. Quem pode
                    # estar vendo TV no escuro, ou fora do
                    # quadro parcial, nao "saiu" — e nada
                    # rearma aviso.
                    continue
                if _eh_quarto(nome) or estado.get(
                        "saida_quarto_armada"):
                    # v7.3.8: evidencia forte de ausencia.
                    # Pessoa no quadro (mesmo sem nome) ou
                    # PC em uso = ele pode estar sentado
                    # de perfil digitando: NAO saiu.
                    # Outra pessoa RECONHECIDA no quadro
                    # nao segura a saida dele/dela; pessoa
                    # SEM nome segura (pode ser ele mesmo
                    # de perfil, sem reconhecer).
                    # v7.4.4: vale pra qualquer pessoa
                    # reconhecida/identificada no quadro
                    # (simetria entrada/saida). PC em uso
                    # so segura ele/Yasmin (quem senta no
                    # PC); terceira pessoa saindo com ele
                    # digitando avisa igual.
                    sem_pessoa_desde = max(
                        ultima_sem_nome_ts, ultima)
                    if atividade_pc_s is not None:
                        janela = ausencia_s
                        pc_ocioso = float(
                            atividade_pc_s) >= janela \
                            if _eh_quarto(nome) else True
                    else:
                        janela = ausencia_sem_sonda_s \
                            if _eh_quarto(nome) \
                            else ausencia_s
                        pc_ocioso = True
                    if not estado.get(
                            "episodio_certeza_alta"):
                        # Candidato/legado sem prova:
                        # limpa em silencio, sem nome.
                        if estado.get("presente") and \
                                agora_ts - ultima >= janela:
                            estado["presente"] = False
                            estado["saida_quarto_armada"] \
                                = False
                            estado["leituras_certeza_alta"] \
                                = 0
                            estado["entrada_anunciar_pendente"] \
                                = False
                            pessoas[nome] = estado
                            self._presentes.discard(nome)
                        continue
                    saiu_de_verdade = bool(
                        estado.get("presente")
                        and not desconhecido
                        and agora_ts - ultima >= janela
                        and agora_ts - sem_pessoa_desde
                        >= janela
                        and pc_ocioso)
                    if saiu_de_verdade:
                        estado["presente"] = False
                        estado["ausencia_registrada"] = True
                        estado["saida_confiante"] = True
                        estado["saida_quarto_armada"] = \
                            False
                        estado["episodio_certeza_alta"] = \
                            False
                        estado["leituras_certeza_alta"] = 0
                        estado["ausente_desde"] = ultima
                        pessoas[nome] = estado
                        self._presentes.discard(nome)
                        avisar = quarto_ligado
                        if avisar:
                            estado["ultimo_aviso_saiu"] = \
                                agora_ts
                            pessoas[nome] = estado
                        estado["avisou_saida"] = True
                        pessoas[nome] = estado
                        if _sem_acento(nome).lower() \
                                .strip() == "carlos":
                            texto = (
                                "Você saiu do quarto, "
                                "Senhor.")
                        else:
                            texto = (
                                "%s saiu do quarto, "
                                "Senhor." % nome)
                        eventos.append({
                            "tipo": "saiu_quarto",
                            "nome": nome, "foto": False,
                            "urgente": False,
                            "aviso": bool(avisar),
                            "canais": (["conversa",
                                        "telegram"]
                                       if avisar else []),
                            "ausente_s": int(
                                agora_ts - ultima),
                            "texto": texto})
                    continue
                if not estado.get("episodio_certeza_alta"):
                    if estado.get("presente") and \
                            agora_ts - ultima >= saida_s:
                        estado["presente"] = False
                        estado["saida_quarto_armada"] = False
                        pessoas[nome] = estado
                        self._presentes.discard(nome)
                    continue
                # Outras pessoas: chegou/saiu longo de
                # sempre, so Telegram.
                if estado.get("presente") and \
                        agora_ts - ultima < saida_s:
                    continue
                estado["presente"] = False
                self._presentes.discard(nome)
                if estado.get("avisou_saida"):
                    pessoas[nome] = estado
                    continue
                if agora_ts - ultima >= saida_s:
                    estado["avisou_saida"] = True
                    pessoas[nome] = estado
                    if avisos_ligados and \
                            self._deve_avisar(cfg, nome):
                        minutos = int(
                            (agora_ts - ultima) // 60)
                        eventos.append({
                            "tipo": "saiu", "nome": nome,
                            "foto": False, "urgente": False,
                            "aviso": True,
                            "canais": ["telegram"],
                            "texto": "%s saiu de casa?"
                                     % nome})
                else:
                    pessoas[nome] = estado
            if vistos and not desconhecido:
                # Reconheceu todo mundo no quadro:
                # pergunta pendente morre (07:25 — so
                # desconhecido gera foto/pergunta).
                cfg.pop(
                    "confirmacao_identidade_pendente", None)
                cfg.pop(
                    "identidade_negada_pendente", None)
            # Desconhecido sustentado: 1x por EPISODIO
            # (v7.4.3), cooldown persistido — reinicio,
            # piscada e presenca continua nao repetem.
            # Rearma so depois de pessoa sem nome ausente
            # pela janela confiante com os olhos rodando,
            # ou quadro vazio confiante (fecha episodio).
            # Conhecido no quadro = NUNCA fotografar.
            # Pessoa sem nome + PC em uso agora e
            # provavelmente ele de perfil digitando — nao
            # conta pra desconhecido nem fotografa.
            pc_em_uso = atividade_pc_s is not None \
                and float(atividade_pc_s) < 120
            if (cfg.get("desconhecido_episodio_avisado")
                    and leitura_anterior_fresca
                    and ultima_sem_nome_anterior_ts
                    and agora_ts
                    - ultima_sem_nome_anterior_ts
                    >= janela_confiante):
                cfg["desconhecido_episodio_avisado"] = \
                    False
            # v7.19.1 sustentado de verdade: leituras
            # DISTINTAS (>=1 s entre contadas) espalhadas
            # por >= janela; rajada no mesmo instante e
            # leitura fugaz nao fotografam ninguem.
            silencio_foto_vazia = agora_ts < float(
                cfg.get("foto_vazia_silencio_ate") or 0)
            # v7.19.4: pessoa YOLO sustentada e evidencia
            # forte (2 leituras do detector), nao o vulto
            # da foto vazia: silencio de 30 min e PC em
            # uso nao calam a pergunta de confirmacao.
            # Teste pedido por ele ("testa se sou eu de
            # costas") rearma o episodio por 2 min.
            yolo_no_quadro = any(
                isinstance(_r, dict) and _r.get("yolo")
                for _r in (rostos or []))
            parcial_no_quadro = any(
                isinstance(_r, dict)
                and _r.get("parcial_desconhecido")
                for _r in (rostos or []))
            yolo_no_quadro = bool(
                yolo_no_quadro or parcial_no_quadro)
            teste_identidade = agora_ts < float(
                cfg.get("teste_identidade_ate") or 0)
            # v7.23.1 (19/12 05:28): cama vazia nao
            # fotografa. Fraco/persistido sozinho nao
            # conta pra desconhecido/entrada; e a
            # pergunta da sala 05:27 cala o quarto
            # 05:28 (uma por episodio da casa).
            forte_no_quadro = bool(
                evidencia_forte_sem_nome(rostos)
                or teste_identidade)
            casa_bloqueada = \
                pergunta_desconhecido_casa_bloqueada(
                    cfg, agora_ts,
                    max(1, conta_sem_nome),
                    forcar=teste_identidade,
                    comodo="quarto")
            silencio_efetivo = bool(
                silencio_foto_vazia and not yolo_no_quadro
                and not teste_identidade)
            pc_bloqueia = bool(
                pc_em_uso and not yolo_no_quadro
                and not teste_identidade)
            leituras_sustentada = max(2, int(cfg.get(
                "pessoa_sustentada_leituras") or 3))
            janela_sustentada = max(1.0, float(cfg.get(
                "pessoa_sustentada_janela_s") or 4))
            if desconhecido and forte_no_quadro and \
                    not casa_bloqueada and \
                    not pc_bloqueia and \
                    not silencio_efetivo and \
                    not teste_identidade:
                if not self._desconhecido_leituras or \
                        agora_ts - \
                        self._desconhecido_ultima_ts > 30:
                    self._desconhecido_leituras = 1
                    self._desconhecido_primeira_ts = \
                        agora_ts
                    self._desconhecido_ultima_ts = agora_ts
                elif agora_ts - \
                        self._desconhecido_ultima_ts >= 1:
                    self._desconhecido_leituras += 1
                    self._desconhecido_ultima_ts = agora_ts
            else:
                self._desconhecido_leituras = 0
                self._desconhecido_primeira_ts = 0.0
                self._desconhecido_ultima_ts = 0.0
            desconhecido_sustentado = bool(
                self._desconhecido_leituras
                >= max(leituras_sustentada, int(cfg.get(
                    "leituras_desconhecido") or 3))
                and agora_ts
                - self._desconhecido_primeira_ts
                >= janela_sustentada)
            desconhecido = desconhecido and \
                not pc_bloqueia and not teste_identidade
            cooldown_desc_s = float(
                cfg.get("cooldown_desconhecido_min")
                or 30) * 60
            ultimo_desc = max(
                float(cfg.get("desconhecido_avisado_em")
                      or 0),
                float(self._desconhecido_avisado_em or 0))
            # Nao duplica o aviso "entrou, nao reconheci":
            # enquanto o episodio sem nome esta aberto, e
            # silencio tentando reconhecer — sem segundo
            # aviso/foto de desconhecido (v7.4.3, pedido
            # dele: avisa uma vez e fica quieto).
            episodio_sem_nome_aberto = bool(
                cfg.get("entrada_sem_nome_avisada")
                and not cfg.get(
                    "entrada_sem_nome_reconhecido"))
            ausente_confiante_pre = any(
                _eh_quarto(nome)
                and isinstance(estado, dict)
                and estado.get("ausencia_registrada")
                and estado.get("saida_confiante")
                for nome, estado in pessoas.items())
            entrada_precedencia = bool(
                sem_nome_no_quadro and not vistos
                and ausente_confiante_pre
                and not conta_parcial)
            if desconhecido and forte_no_quadro and \
                    not casa_bloqueada and \
                    not entrada_precedencia and \
                    avisos_ligados and \
                    desconhecido_sustentado and \
                    not silencio_efetivo and \
                    not episodio_sem_nome_aberto and \
                    not cfg.get(
                        "desconhecido_episodio_avisado") and \
                    agora_ts - ultimo_desc \
                    >= cooldown_desc_s:
                self._desconhecido_avisado_em = agora_ts
                cfg["desconhecido_avisado_em"] = agora_ts
                cfg["desconhecido_episodio_avisado"] = True
                registrar_pergunta_desconhecido_casa(
                    cfg, agora_ts, "quarto",
                    max(1, conta_sem_nome))
                # Mesma leitura nao gera segunda
                # foto pela entrada sem nome.
                casa_bloqueada = True
                self._desconhecido_leituras = 0
                self._desconhecido_primeira_ts = 0.0
                self._desconhecido_ultima_ts = 0.0
                # v7.5.9: corpo/presenca fraca sem rosto
                # nao e "rosto desconhecido": diz pessoa
                # (e onde), sem inventar nome.
                if corpo_no_quadro:
                    onde_desc = (
                        " " + AREAS_QUARTO[self.area_agora]
                        if self.area_agora in AREAS_QUARTO
                        else " no quarto")
                    if self.movimento_agora:
                        texto_desc = (
                            "Vejo movimento de uma "
                            "pessoa%s, Senhor. Não "
                            "reconheci o rosto."
                            % onde_desc)
                    else:
                        texto_desc = (
                            "Vejo uma pessoa%s, Senhor. "
                            "Não reconheci o rosto."
                            % onde_desc)
                else:
                    texto_desc = (
                        "Rosto desconhecido na "
                        "câmera, Senhor.")
                foto_desc = bool(cfg.get(
                    "foto_desconhecido", True)) \
                    and not escuro
                perguntar = bool(foto_desc and
                    _criar_pendencia_confirmacao(
                        cfg, rostos, agora_ts,
                        "desconhecido",
                        conta_total=conta_total,
                        sustentada=True,
                        forcar=bool(yolo_no_quadro
                                    or teste_identidade)))
                if perguntar:
                    # Senhor ja reconhecido no quadro:
                    # nao pergunta se e ele; a duvida e
                    # so a pessoa sem nome ao lado.
                    texto_desc += " " + (
                        PERGUNTA_DESCONHECIDO_AO_LADO
                        if "Carlos" in vistos else
                        PERGUNTA_CONFIRMACAO_IDENTIDADE)
                eventos.append({
                    "tipo": "desconhecido", "nome": "",
                    "foto": foto_desc,
                    "confirmacao_identidade": perguntar,
                    "urgente": True, "aviso": True,
                    "canais": ["telegram"],
                    "texto": texto_desc})
            # v7.4.3 entrada sem nome (corpo de costas OU
            # rosto nao reconhecido) apos saida confiante:
            # 1 aviso curto e depois SILENCIO tentando
            # reconhecer. A trava e persistida e NUNCA
            # rearma por leitura vazia/reconhecida/escuro/
            # camera cedida/reinicio (era o spam: a trava
            # velha rearmava a cada piscada). So fecha o
            # episodio o quadro vazio confiante abaixo.
            ausente_confiante = any(
                _eh_quarto(nome)
                and isinstance(estado, dict)
                and estado.get("ausencia_registrada")
                and estado.get("saida_confiante")
                for nome, estado in pessoas.items())
            # v7.5.7: luz fraca nao cala mais a entrada
            # CONFIRMADA (corpo deitado/rosto sem nome
            # ja passaram pelo confirmador nos olhos);
            # 1 aviso por episodio e silencio depois.
            # v7.19.1: mas entrada sem nome so avisa/
            # fotografa com pessoa SUSTENTADA no quadro
            # (3 leituras distintas em >=4 s, presente
            # na ultima). Leitura unica/fugaz (a foto
            # vazia de 18/12) morre em silencio; sumiu
            # do quadro, candidato zera.
            candidato_entrada = bool(
                sem_nome_no_quadro and forte_no_quadro
                and not casa_bloqueada and not vistos
                and (ausente_confiante
                     or teste_identidade)
                and not conta_parcial
                and not silencio_efetivo
                and (teste_identidade or not cfg.get(
                    "entrada_sem_nome_avisada")))
            if candidato_entrada:
                if not self._sem_nome_leituras or \
                        agora_ts - \
                        self._sem_nome_ultima_ts > 30:
                    self._sem_nome_leituras = 1
                    self._sem_nome_primeira_ts = agora_ts
                    self._sem_nome_ultima_ts = agora_ts
                elif agora_ts - \
                        self._sem_nome_ultima_ts >= 1:
                    self._sem_nome_leituras += 1
                    self._sem_nome_ultima_ts = agora_ts
            else:
                self._sem_nome_leituras = 0
                self._sem_nome_primeira_ts = 0.0
                self._sem_nome_ultima_ts = 0.0
            entrada_sustentada = bool(
                candidato_entrada
                and self._sem_nome_leituras
                >= leituras_sustentada
                and agora_ts - self._sem_nome_primeira_ts
                >= janela_sustentada)
            if entrada_sustentada:
                self._sem_nome_leituras = 0
                self._sem_nome_primeira_ts = 0.0
                self._sem_nome_ultima_ts = 0.0
                cfg["entrada_sem_nome_avisada"] = True
                cfg["entrada_sem_nome_em"] = agora_ts
                cfg["entrada_sem_nome_reconhecido"] = ""
                registrar_pergunta_desconhecido_casa(
                    cfg, agora_ts, "quarto",
                    max(1, conta_sem_nome))
                # Teste pedido dispara uma foto so.
                cfg["teste_identidade_ate"] = 0
                foto_sem_nome = bool(
                    cfg.get("foto_desconhecido", True)
                    and not escuro and quarto_ligado)
                perguntar = bool(foto_sem_nome and
                    _criar_pendencia_confirmacao(
                        cfg, rostos, agora_ts,
                        "entrou_sem_nome",
                        conta_total=conta_total,
                        sustentada=True,
                        forcar=bool(yolo_no_quadro
                                    or teste_identidade)))
                texto_sem_nome = (
                    "Alguém entrou no quarto, Senhor. "
                    "Tá %s, não reconheci o rosto."
                    % AREAS_QUARTO[self.area_agora]
                    if self.area_agora in AREAS_QUARTO
                    else "Alguém entrou no quarto, "
                         "Senhor. Não reconheci o rosto.")
                if perguntar:
                    texto_sem_nome += " " + \
                        PERGUNTA_CONFIRMACAO_IDENTIDADE
                eventos.append({
                    "tipo": "entrou_sem_nome", "nome": "",
                    "foto": foto_sem_nome,
                    "confirmacao_identidade": perguntar,
                    # Foto+pergunta nao espera madrugada:
                    # ele pediu pra confirmar na hora.
                    "urgente": perguntar,
                    "aviso": bool(quarto_ligado),
                    "canais": (["conversa", "telegram"]
                               if quarto_ligado else []),
                    "texto": texto_sem_nome})
            # Fecha episodio sem nome: quadro vazio
            # CONFIANTE (sem pessoa pela janela toda + PC
            # ocioso, sem escuro/parcial). Piscada de
            # segundos nao fecha. Saiu sem reconhecer =
            # 1 aviso sem nome inventado; reconheceu =
            # silencio aqui (saida da pessoa avisa pelo
            # caminho dela). Reinicio com quadro vazio ha
            # muito tempo fecha em silencio (sem aviso
            # velho) e rearma pra proxima entrada real.
            quadro_vazio_confiante = bool(
                not pessoa_no_quadro and not luz_fraca
                and not conta_parcial
                and ultima_pessoa_anterior_ts
                and agora_ts - ultima_pessoa_anterior_ts
                >= janela_confiante
                and pc_ocioso_confiante)
            if quadro_vazio_confiante:
                if cfg.get("entrada_sem_nome_avisada"):
                    if not cfg.get(
                            "entrada_sem_nome_reconhecido") \
                            and leitura_anterior_fresca:
                        eventos.append({
                            "tipo": "saiu_sem_nome",
                            "nome": "", "foto": False,
                            "urgente": False,
                            "aviso": bool(quarto_ligado),
                            "canais": (
                                ["conversa", "telegram"]
                                if quarto_ligado else []),
                            "texto": "A pessoa saiu do "
                                     "quarto, Senhor. "
                                     "Não reconheci quem "
                                     "era."})
                    cfg["entrada_sem_nome_avisada"] = False
                    cfg["entrada_sem_nome_em"] = 0
                    cfg["entrada_sem_nome_reconhecido"] = ""
                cfg["desconhecido_episodio_avisado"] = False
                # Vazio provado: silencio da foto vazia
                # acaba — proxima entrada real avisa.
                cfg["foto_vazia_silencio_ate"] = 0
                cfg.pop(
                    "confirmacao_identidade_pendente", None)
                cfg.pop(
                    "identidade_negada_pendente", None)
            # Compat: trava velha espelha a nova.
            cfg["corpo_volta_avisado"] = bool(
                cfg.get("entrada_sem_nome_avisada"))
            cfg["pessoas"] = pessoas
            salvar_config(cfg, self.pasta)
            return eventos

# ---------------- relay correcao Senhor v7.23.1 --
_COMODOS_RELAY = {
    "quarto": "quarto", "sala": "sala",
    "entrada": "entrada", "cozinha": "cozinha",
    "varanda": "varanda", "garagem": "garagem",
    "quintal": "quintal", "corredor": "corredor",
    "escritorio": "escritorio", "area": "area",
    "portao": "portao",
}
_ROTULO_RELAY = {
    "quarto": "quarto", "sala": "sala",
    "entrada": "entrada", "cozinha": "cozinha",
    "varanda": "varanda", "garagem": "garagem",
    "quintal": "quintal", "corredor": "corredor",
    "escritorio": "escritório", "area": "área",
    "portao": "portão",
}


def reconhecer_correcao_identidade(texto):
    """Correcao fechada do Senhor (relay via Muse,
    19/12 12:38 'to longe, quero que ele reconheca
    que nao tem ninguem agora'): 'tem ninguem na
    foto do quarto agora', 'na sala era eu de manha
    cedo' e variacoes com comodo. Negacao devolve
    tipo negado (quem chama nao executa)."""
    t = _normalizar_identificacao(texto)
    if not t:
        return None
    comodos = "|".join(sorted(
        _COMODOS_RELAY, key=len, reverse=True))
    m_comodo = re.search(
        r"\b(?:no|na|do|da|o|a)? ?(%s)\b" % comodos, t)
    comodo = _COMODOS_RELAY[m_comodo.group(1)] \
        if m_comodo else ""
    if re.search(r"\bnao (?:era|sou|e) eu\b", t) or \
            re.search(r"\bnao era eu\b", t):
        return {"tipo": "negado", "comodo": comodo}
    if re.search(
            r"\b(?:tem|nao tem|nao ha|ha) ninguem\b"
            r"|\bninguem (?:na foto|ai|aqui|agora)\b"
            r"|\bfoto (?:ta |esta )?vazia\b"
            r"|\b(?:ta|esta) vazi[oa]\b"
            r"|\bnao tem (?:pessoa|alma viva)\b", t):
        return {"tipo": "ninguem", "comodo": comodo}
    if re.search(
            r"\b(?:era|sou|e) eu\b"
            r"|\besse sou eu\b", t):
        return {"tipo": "era_eu", "comodo": comodo}
    return None


def corrigir_identidade_senhor(texto, pasta=None,
                               agora=None):
    """Executa a correcao do Senhor relayada pela
    Muse. 'Tem ninguem': cancela pendencia daquele
    comodo, foto vazia, silencio do fantasma, sem
    registrar estranho/conhecido. 'Era eu': resolve
    como Carlos; so aprende parcial/corpo se houver
    assinatura pendente valida daquela foto/comodo
    (pendencia vencida/sem medida nao inventa
    amostra). Devolve (texto, estado) ou None."""
    pedido = reconhecer_correcao_identidade(texto)
    if not pedido:
        return None
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    comodo = pedido.get("comodo") or ""
    if pedido["tipo"] == "negado":
        return ("Correção negada, Senhor — não mexi "
                "em nada.", {"tipo": "negado",
                             "comodo": comodo})
    if pedido["tipo"] == "ninguem":
        texto_resp, estado = \
            responder_confirmacao_identidade(
                False, pasta=pasta, agora=agora,
                classificacao="ninguem",
                comodo=comodo or None)
        with _CONFIG_LOCK:
            cfg = carregar_config(pasta)
            registrar_pergunta_desconhecido_casa(
                cfg, agora_ts,
                estado.get("comodo") or comodo
                or "quarto", 1)
            salvar_config(cfg, pasta)
        return texto_resp, dict(
            estado, tipo="ninguem")
    # era_eu
    cfg = carregar_config(pasta)
    pendencias = _pendencias_comodo(cfg, agora_ts)
    if not comodo:
        if pendencias:
            comodo = pendencias[-1].get(
                "comodo") or "quarto"
        elif _pendencia_confirmacao(cfg, agora_ts):
            comodo = "quarto"
    fresca_sala = any(
        item.get("comodo") == comodo
        for item in pendencias) if comodo \
        and comodo != "quarto" else False
    fresca_quarto = bool(
        comodo == "quarto"
        and _pendencia_confirmacao(cfg, agora_ts))
    if fresca_sala or fresca_quarto:
        texto_resp, estado = \
            responder_confirmacao_identidade(
                True, pasta=pasta, agora=agora,
                comodo=comodo if fresca_sala else None)
        return texto_resp, dict(
            estado, tipo="era_eu", comodo=comodo)
    # Sem pendencia fresca (foto de manha corrigida
    # horas depois): resolve o episodio como Carlos
    # sem guardar amostra nenhuma.
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        if comodo and comodo != "quarto":
            lista = [item for item in (
                cfg.get(
                    "confirmacoes_comodo_pendentes")
                or []) if isinstance(item, dict)
                and item.get("comodo") != comodo]
            _salvar_pendencias_comodo(cfg, lista)
            negada = cfg.get(
                "identidade_negada_pendente") or {}
            if negada.get("comodo") == comodo:
                cfg.pop(
                    "identidade_negada_pendente", None)
            cfg["ultima_confirmacao_comodo"] = {
                "comodo": comodo, "nome": "Carlos",
                "quando": float(agora_ts),
                "quantidade": 1}
        else:
            comodo = comodo or "quarto"
            cfg.pop(
                "confirmacao_identidade_pendente", None)
            negada = cfg.get(
                "identidade_negada_pendente") or {}
            if not negada.get("comodo"):
                cfg.pop(
                    "identidade_negada_pendente", None)
            if cfg.get("entrada_sem_nome_avisada"):
                cfg["entrada_sem_nome_reconhecido"] = \
                    "Carlos"
            cfg["desconhecido_episodio_avisado"] = False
        salvar_config(cfg, pasta)
    rotulo = _ROTULO_RELAY.get(comodo, comodo)
    prep = "no" if comodo in (
        "quarto", "corredor", "escritorio",
        "portao", "quintal") else "na"
    return ("Entendido, Senhor. Era você %s %s — "
            % (prep, rotulo) +
            "fechei a pergunta como você e não "
            "guardei amostra nova sem medida boa "
            "daquela foto."), {
                "tipo": "era_eu", "comodo": comodo,
                "confirmou": True,
                "aprendizado": {"aprendido": False}}


def salvar_foto_desconhecido(quadro, pasta=None,
                             agora=None, cv2=None):
    """Uma foto (nunca video), local 600, teto/limpeza.
    Devolve caminho ou ''. quadro = array do OpenCV."""
    if quadro is None:
        return ""
    agora = agora or datetime.now()
    base = os.path.join(pasta or PASTA_ULTRON, PASTA_FOTOS)
    try:
        os.makedirs(base, exist_ok=True)
        os.chmod(base, 0o700)
        nome = "desconhecido-%s.jpg" % agora.strftime(
            "%Y%m%d-%H%M%S")
        caminho = os.path.join(base, nome)
        if cv2 is None:
            import rosto
            cv2 = rosto.importar_cv2()
        if not cv2.imwrite(caminho, quadro):
            return ""
        os.chmod(caminho, 0o600)
        _limpar_fotos(base, agora)
        return caminho
    except Exception:
        return ""


def salvar_foto_pedida(quadro, pasta=None, agora=None,
                       cv2=None):
    """Foto que ELE pediu (v7.3.9): local 600, pasta
    propria 700, teto/limpeza iguais. Conhecido so
    entra aqui com pedido explicito dele."""
    if quadro is None:
        return ""
    agora = agora or datetime.now()
    base = os.path.join(pasta or PASTA_ULTRON,
                        PASTA_FOTOS_PEDIDAS)
    try:
        os.makedirs(base, exist_ok=True)
        os.chmod(base, 0o700)
        nome = "pedida-%s.jpg" % agora.strftime(
            "%Y%m%d-%H%M%S")
        caminho = os.path.join(base, nome)
        if cv2 is None:
            import rosto
            cv2 = rosto.importar_cv2()
        if not cv2.imwrite(caminho, quadro):
            return ""
        os.chmod(caminho, 0o600)
        _limpar_fotos(base, agora)
        return caminho
    except Exception:
        return ""


def salvar_foto_reconhecimento(quadro, pasta=None,
                               agora=None, cv2=None):
    """Foto do episodio de reconhecimento confirmado
    (v7.6.3, pedido dele: vai pro correio com legenda,
    as 5 mais novas ficam la). Local 600, pasta 700,
    teto/limpeza iguais. Devolve caminho ou ''."""
    if quadro is None:
        return ""
    agora = agora or datetime.now()
    base = os.path.join(pasta or PASTA_ULTRON,
                        "olhos-reconhecidos")
    try:
        os.makedirs(base, exist_ok=True)
        os.chmod(base, 0o700)
        nome = "reconhecido-%s.jpg" % agora.strftime(
            "%Y%m%d-%H%M%S")
        caminho = os.path.join(base, nome)
        if cv2 is None:
            import rosto
            cv2 = rosto.importar_cv2()
        if not cv2.imwrite(caminho, quadro):
            return ""
        os.chmod(caminho, 0o600)
        _limpar_fotos(base, agora)
        return caminho
    except Exception:
        return ""


def _limpar_fotos(base, agora):
    try:
        arquivos = []
        for nome in os.listdir(base):
            caminho = os.path.join(base, nome)
            if os.path.isfile(caminho):
                arquivos.append((os.path.getmtime(caminho),
                                 caminho))
        arquivos.sort()
        limite = agora.timestamp() - DIAS_FOTOS * 86400
        for mtime, caminho in arquivos:
            if mtime < limite:
                os.remove(caminho)
        arquivos = [(m, c) for m, c in arquivos
                    if os.path.exists(c)]
        for _mtime, caminho in arquivos[:-MAX_FOTOS] \
                if len(arquivos) > MAX_FOTOS else []:
            os.remove(caminho)
    except Exception:
        pass


def _mediana(valores):
    ordenados = sorted(valores)
    if not ordenados:
        return None
    meio = len(ordenados) // 2
    if len(ordenados) % 2:
        return ordenados[meio]
    return (ordenados[meio - 1] + ordenados[meio]) / 2.0


def _hora(minutos):
    minutos = int(round(minutos)) % (24 * 60)
    return "%dh%02d" % (minutos // 60, minutos % 60)


def texto_sono(pasta=None):
    """Janela provavel de sono do Carlos: ultimo sinal
    no PC a noite + primeiro de manha (olhos), com
    chegada/saida de casa do mapa como contexto.
    Estimativa honesta, com numero de dias."""
    cfg = carregar_config(pasta)
    dias = cfg.get("sono_dias") or {}
    ultimos = [d["ultimo_min"] for d in dias.values()
               if isinstance(d, dict)
               and d.get("ultimo_min") is not None
               and d["ultimo_min"] >= 18 * 60]
    primeiros = [d["primeiro_min"] for d in dias.values()
                 if isinstance(d, dict)
                 and d.get("primeiro_min") is not None
                 and d["primeiro_min"] < 12 * 60]
    contexto = ""
    try:
        import mapa_familia
        cfg_mapa = mapa_familia.carregar_config(pasta)
        padrao = mapa_familia.rotina(cfg_mapa, "carlos")
        partes = []
        chegada = padrao.get(("casa", "entrou"))
        saida = padrao.get(("casa", "saiu"))
        if chegada:
            partes.append("chega em casa umas %s"
                          % _hora(chegada["mediana_min"]))
        if saida:
            partes.append("sai de casa umas %s"
                          % _hora(saida["mediana_min"]))
        if partes:
            contexto = (" No mapa: você " +
                        " e ".join(partes) + ".")
    except Exception:
        pass
    escuros = [d["escuro_min"] for d in dias.values()
               if isinstance(d, dict)
               and d.get("escuro_min") is not None]
    luzes = [d["luz_min"] for d in dias.values()
             if isinstance(d, dict)
             and d.get("luz_min") is not None]
    if len(escuros) >= 3 and len(luzes) >= 3:
        dorme = _mediana(escuros)
        acorda = _mediana(luzes)
        duracao = (acorda + 24 * 60 - dorme) % (24 * 60)
        return ("Você dorme umas %s e acorda umas %s, "
                "Carlos (%dh%02d, %d noites).%s"
                % (_hora(dorme), _hora(acorda),
                   int(duracao // 60), int(duracao % 60),
                   min(len(escuros), len(luzes)), contexto))
    if len(ultimos) < 3 or len(primeiros) < 3:
        return ("Ainda aprendendo seu sono, Senhor "
                "(%d noites, %d manhãs).%s"
                % (len(ultimos), len(primeiros), contexto))
    dorme = _mediana(ultimos)
    acorda = _mediana(primeiros)
    duracao = (acorda + 24 * 60 - dorme) % (24 * 60)
    return ("Você some umas %s e volta umas %s, "
            "Carlos (%dh%02d, estimativa).%s"
            % (_hora(dorme), _hora(acorda),
               int(duracao // 60), int(duracao % 60),
               min(len(ultimos), len(primeiros)), contexto))


def texto_estado(pasta=None, olhos=None, agora=None,
                 detector=None, alvo=None):
    """Pergunta de presenca ("Estou no quarto?"):
    sim/nao curto do estado REAL dos olhos, sem
    inventar. v7.3.9: nao reconhecer NAO e ausencia —
    de perfil/fora do quadro ele some do reconhecimento
    sentado no quarto. Sem prova forte, confessa a
    incerteza ("pode ta fora do meu quadro", PC em uso,
    "te vi ha X min"). Ausencia afirmada so com saida
    confiante registrada ou quadro vazio sustentado +
    PC ocioso. alvo: carlos|yasmin|alguem|None."""
    agora = agora or datetime.now()
    det = detector or obter_detector(pasta)
    estado = det.estado_atual(agora)
    abertos = estado.get("olhos_abertos")
    motivo = estado.get("olhos_motivo") or ""
    if isinstance(olhos, dict) and olhos:
        if olhos.get("abertos") is not None:
            abertos = bool(olhos.get("abertos"))
        motivo = str(olhos.get("motivo") or motivo)
    if abertos is False:
        if (isinstance(olhos, dict)
                and olhos.get("pausados_pressao")) \
                or "governador" in motivo:
            return ("Olhos pausados pelo PC pesado, "
                    "Carlos. Religando agora.")
        return ("Olhos fechados, Senhor. Não sei quem "
                "tá no quarto. Diz 'abre os olhos'.")
    pessoas = estado.get("pessoas") or {}
    vendo = sorted(nome for nome, info in pessoas.items()
                   if info.get("visto_agora"))
    vendo_norm = {_sem_acento(n).lower().strip()
                  for n in vendo}
    sem_nome = bool(estado.get("pessoa_sem_nome_agora"))
    corpo = bool(estado.get("corpo_agora"))
    ultima_leitura = estado.get("ultima_leitura_ha_s")
    leitura_fresca = ultima_leitura is not None and \
        ultima_leitura <= 30
    brilho = estado.get("brilho")
    escuro = brilho is not None and leitura_fresca \
        and float(brilho) < 12
    luz_fraca = brilho is not None and leitura_fresca \
        and float(brilho) < 45
    ocioso = estado.get("ocioso_pc_s")
    pc_em_uso = ocioso is not None and float(ocioso) < 120
    ultima_pessoa_ha = estado.get("ultima_pessoa_ha_s")
    # Prova forte de quarto vazio: leitura fresca, sem
    # pessoa ha >= 3 min e PC ocioso ha >= 3 min.
    quarto_vazio_forte = bool(
        leitura_fresca and not vendo and not sem_nome
        and ultima_pessoa_ha is not None
        and ultima_pessoa_ha >= 180
        and ocioso is not None and float(ocioso) >= 180)
    if alvo == "yasmin":
        if "yasmin" in vendo_norm:
            return "Yasmin tá no quarto sim, Senhor."
        if sem_nome and leitura_fresca:
            return ("Tem alguém no quarto, Senhor, mas "
                    "não reconheci quem é.")
        if escuro:
            return ("Tá escuro, Senhor. Não sei se a "
                    "Yasmin tá no quarto.")
        if luz_fraca:
            return ("Tá com pouca luz, Senhor. Não "
                    "reconheci a Yasmin — pode tá aí "
                    "que eu não vi.")
        return ("Não reconheci a Yasmin agora, Senhor "
                "— pode tá fora do meu quadro.")
    if alvo == "alguem":
        if vendo:
            return ("Tem sim, Senhor: %s no quarto."
                    % " e ".join(vendo))
        if sem_nome and leitura_fresca:
            return ("Tem alguém no quarto, Senhor, mas "
                    "não reconheci quem é.")
        if luz_fraca:
            return ("Tá com pouca luz, Senhor. Não "
                    "reconheci ninguém — pode ter "
                    "alguém que eu não vi.")
        if quarto_vazio_forte:
            return "Não tô vendo ninguém no quarto agora."
        if escuro:
            return ("Tá escuro, Senhor. Não sei quem "
                    "tá no quarto.")
        if pc_em_uso:
            return ("Não reconheci ninguém agora, "
                    "Senhor, mas o PC tá em uso.")
        return ("Não reconheci ninguém agora, Senhor "
                "— pode ter alguém fora do meu quadro.")
    # alvo carlos / generico ("voce ta me vendo?")
    if "carlos" in vendo_norm:
        return "Tá no quarto sim, Senhor. Tô te vendo."
    if sem_nome and leitura_fresca:
        if corpo:
            return ("Não te reconheci agora, Senhor, "
                    "mas tem alguém no quadro (corpo, "
                    "sem rosto visível) — pode ser você "
                    "de costas ou de perfil.")
        return ("Não te reconheci agora, Senhor, mas "
                "tem alguém no quadro — pode ser você "
                "de perfil.")
    if vendo:
        return ("Não te reconheci agora, Senhor. Quem "
                "vejo é %s — você pode tá fora do meu "
                "quadro." % " e ".join(vendo))
    if escuro:
        return ("Tá escuro, Senhor. Não sei se você "
                "tá no quarto.")
    info_carlos = {}
    for nome, info in pessoas.items():
        if _sem_acento(nome).lower().strip() == "carlos":
            info_carlos = info
    ultima_vez = float(info_carlos.get("ultima_vez") or 0)
    visto_ha_s = (max(0, int(agora.timestamp()
                             - ultima_vez))
                  if ultima_vez else None)
    if info_carlos.get("saida_confiante") and \
            info_carlos.get("ausencia_registrada"):
        if visto_ha_s is not None:
            return ("Você saiu do quarto, Senhor. Te vi "
                    "há %s." % _duracao_curta(visto_ha_s))
        return "Você saiu do quarto, Senhor."
    if luz_fraca:
        return ("Tá com pouca luz, Senhor. Não te "
                "reconheci — pode tá aí que eu não "
                "vi.")
    if pc_em_uso:
        return ("Não te reconheci agora, Senhor, mas o "
                "PC tá em uso — pode tá fora do meu "
                "quadro.")
    if quarto_vazio_forte:
        return "Não tô te vendo no quarto agora, Senhor."
    if visto_ha_s is not None and visto_ha_s < 1800:
        return ("Não te reconheci agora, Senhor, mas "
                "te vi há %s — pode tá fora do meu "
                "quadro." % _duracao_curta(visto_ha_s))
    if abertos or leitura_fresca:
        return ("Não te reconheci agora, Senhor — pode "
                "tá fora do meu quadro.")
    return ("Sem leitura fresca dos olhos, Senhor. "
            "Diz 'abre os olhos'.")


# --------------------------------- correcao de presenca (v7.3.8) --
# Frase exata do print: "voce disse que sai do quarto mas
# eu nao sai" caiu no cerebro lento. Correcao de presenca
# e comando LOCAL instantaneo, antes do cerebro.
_SAI_TXT = r"(?:sai|saiu|sair|sahi)"
_GENERICAS_CORRECAO = (
    "voce errou", "vc errou", "errou", "nao e verdade",
    "nao eh verdade", "isso nao e verdade", "mentira",
    "ta errado", "esta errado", "voce se enganou",
    "se enganou",
)


def reconhecer_correcao_presenca(texto):
    """{'tipo':'correcao_presenca','generica':bool} ou
    None. Especifica ("nao sai", "to aqui") vale sempre;
    generica ("voce errou") so com aviso/ausencia recente
    (quem chama confere — nao rouba conversa comum)."""
    if str(texto or "").strip().endswith("?"):
        return None  # pergunta de presenca, nao correcao
    t = _sem_acento(texto).lower().strip()
    t = re.sub(r"[!?.…,]+$", "", t).strip()
    t = re.sub(r"\s+", " ", t.replace(",", " "))
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    if not t or len(t) > 90:
        return None
    if t in _GENERICAS_CORRECAO:
        return {"tipo": "correcao_presenca",
                "generica": True}
    if re.match(
            r"^(?:a |minha filha |a yasmin |yasmin )?"
            r"(?:nem |nao )?(?:ta|esta) aqui(?: nao)?$",
            t) and ("yasmin" in t or "filha" in t):
        return {"tipo": "correcao_presenca",
                "generica": False, "nome": "Yasmin"}
    if re.match(
            r"^(?:a yasmin|yasmin|minha filha) nao "
            r"(?:saiu|entrou)(?: do quarto| daqui)?"
            r"(?: nao)?$", t):
        return {"tipo": "correcao_presenca",
                "generica": False, "nome": "Yasmin"}
    padroes = (
        # frase exata dele + variantes
        r"^(?:voce |vc )?disse que (?:eu )?" + _SAI_TXT +
        r"(?: do quarto| daqui)? mas (?:eu )?nao " +
        _SAI_TXT + r"(?: nao)?$",
        r"^(?:voce |vc )?falou que (?:eu )?" + _SAI_TXT +
        r".*mas (?:eu )?nao " + _SAI_TXT + r"$",
        # nao sai / eu nao sai (do quarto/daqui)
        r"^(?:eu )?nao " + _SAI_TXT +
        r"(?: do quarto| daqui| de casa)?(?: nao)?$",
        r"^(?:eu )?nunca " + _SAI_TXT +
        r"(?: do quarto| daqui)?$",
        r"^nao " + _SAI_TXT + r"[ ]+(?:to|estou|tava|"
        r"estava) aqui$",
        # to aqui / estou no quarto / continuo aqui
        # v7.3.9 (print: "Estou no quarto sim" caiu no
        # cerebro): "sim" no fim/inicio, typos leves
        # (tou/esto/aki/quato) e "ue/oxe" valem. Frase
        # inteira ancorada: nao rouba conversa comum
        # ("estou aqui pra te perguntar" nao entra) e
        # "?" ja saiu acima (pergunta, nao afirmacao).
        r"^(?:sim[ ]+)?(?:eu )?(?:to|tou|estou|esto|"
        r"tava|estava|continuo|fiquei) (?:aqui|aki)"
        r"(?: o tempo todo)?(?: sim)?(?: ue| oxe)?$",
        r"^(?:sim[ ]+)?(?:eu )?(?:to|tou|estou|esto) "
        r"(?:no (?:quarto|quato)|em casa|sentado"
        r"(?: aqui)?|na frente do pc)(?: sim)?"
        r"(?: ue| oxe)?$",
        r"^to aqui sim$",
        # nao e verdade que eu sai / mentira, nao sai
        r"^nao (?:e|eh) verdade que (?:eu )?" + _SAI_TXT +
        r"(?: do quarto)?$",
        r"^(?:mentira|errou|voce errou|vc errou)"
        r"[ ]+(?:eu )?nao " + _SAI_TXT +
        r"(?: do quarto| daqui)?$",
        r"^(?:voce errou|vc errou|errou)[ ]+"
        r"(?:eu )?(?:to|estou) aqui$",
        # quem disse que eu sai / nao voltei, nao sai
        r"^quem disse que (?:eu )?" + _SAI_TXT + r".*$",
        r"^nao voltei(?: porque)?[ ]+(?:eu )?nao " +
        _SAI_TXT + r"$",
        r"^(?:eu )?tava aqui o tempo todo$",
        r"^(?:eu )?estava aqui o tempo todo$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "correcao_presenca",
                "generica": False}
    return None


def ausencia_recente(pasta=None, agora=None,
                     janela_s=1800):
    """Houve aviso de saida/ausencia registrada recente?
    Porta pras correcoes genericas ("voce errou")."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    cfg = carregar_config(pasta)
    estado = (cfg.get("pessoas") or {}).get("Carlos") \
        or {}
    if estado.get("ausencia_registrada"):
        return True
    ultimo = float(estado.get("ultimo_aviso_saiu") or 0)
    return bool(ultimo and agora_ts - ultimo <= janela_s)


def registrar_correcao_presenca(pasta=None, agora=None,
                                nome=None):
    """Ele corrigiu: cancela a ausencia na hora e aprende
    (criterio de saida +60 s, teto 600 s; contador
    guardado). Cooldown nao aperta mais (v7.3.9): ele
    engolia a volta real. Devolve o estado aprendido."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        pessoas = cfg.setdefault("pessoas", {})
        if nome and nome != "Carlos":
            estado = dict(pessoas.get(nome) or {})
            estado["presente"] = False
            estado["ausencia_registrada"] = False
            estado["saida_confiante"] = False
            estado["saida_quarto_armada"] = False
            estado["episodio_certeza_alta"] = False
            estado["leituras_certeza_alta"] = 0
            estado["entrada_anunciar_pendente"] = False
            estado["avisou_saida"] = True
            estado["corrigido_em"] = agora_ts
            pessoas[nome] = estado
            cfg["pessoas"] = pessoas
            if cfg.get("entrada_sem_nome_reconhecido") == nome:
                cfg["entrada_sem_nome_reconhecido"] = ""
            salvou = salvar_config(cfg, pasta)
            try:
                det = obter_detector(pasta)
                with det._lock:
                    det._presentes.discard(nome)
                    det.vistos_agora.discard(nome)
            except Exception:
                pass
            return {"nome": nome, "cancelado": True,
                    "salvou": bool(salvou)}
        estado = dict(pessoas.get("Carlos") or {})
        estado["presente"] = True
        estado["ausencia_registrada"] = False
        estado["saida_confiante"] = False
        estado["ausente_desde"] = 0
        estado["ultima_vez"] = agora_ts
        pessoas["Carlos"] = estado
        cfg["pessoas"] = pessoas
        cfg["ultima_pessoa_ts"] = agora_ts
        if cfg.get("entrada_sem_nome_avisada") and \
                not cfg.get("entrada_sem_nome_reconhecido"):
            cfg["entrada_sem_nome_reconhecido"] = "Carlos"
        correcoes = int(cfg.get("correcoes_saida") or 0) + 1
        cfg["correcoes_saida"] = correcoes
        cfg["ausencia_quarto_s"] = min(600.0, max(
            180.0, float(cfg.get("ausencia_quarto_s")
                         or 180)) + 60.0)
        salvou = salvar_config(cfg, pasta)
    # Detector vivo: sem volta pendente inventada.
    try:
        det = obter_detector(pasta)
        with det._lock:
            det._pendente_volta.pop("Carlos", None)
            det._presentes.add("Carlos")
            det.vistos_agora.add("Carlos")
    except Exception:
        pass
    return {"correcoes": correcoes,
            "ausencia_quarto_s": cfg["ausencia_quarto_s"],
            "cooldown_quarto_s": cfg["cooldown_quarto_s"],
            "salvou": bool(salvou)}


# --------------------------------- identificacao dita (v7.4.4) --
# Print Telegram 20:15: foto com corpo sem rosto, ele
# respondeu "Sou eu" e caiu no cerebro morto. Quem ele
# diz que esta no quadro e comando LOCAL instantaneo,
# Conversa e Telegram, antes do cerebro: ele ("Sou
# eu"/"esse sou eu"/"e eu"), terceira pessoa conhecida
# ("e a Yasmin"/"e minha filha"/"e a Leila"/"e minha
# mae") e nome dito ("e o fulano", "essa pessoa e a
# Maria"). Registra presenca com esse nome, fecha o
# episodio sem nome como essa pessoa (sem reavisar) e,
# com UM rosto visivel no quadro atual, guarda UMA
# amostra nova desse nome (limiar intacto; rosto fraco
# sozinho continua sem nome). Sem rosto visivel/quadro
# ruim/multi-rosto: so presenca/episodio, sem fingir
# amostra. Conversa comum nao e roubada (frase
# ancorada, "?" fora): "sou eu que fiz isso ontem",
# "quem sou eu?", "e minha filha que ligou ontem",
# "quem e ela?" seguem conversa.
_NOMES_CONHECIDOS_IDENT = {
    "yasmin": "Yasmin", "iasmin": "Yasmin",
    "yasmim": "Yasmin", "leila": "Leila",
    "lorena": "Lorena", "riana": "Riana",
    "sandro": "Sandro", "reinaldo": "Reinaldo",
    "maria da penha": "Maria da Penha",
}
_PARENTESCO_IDENT = {
    "minha filha": "Yasmin",
    "filha": "Yasmin",
    "minha mae": "Leila",
    "mae": "Leila",
    "meu pai": "Reinaldo",
    "pai": "Reinaldo",
    "meu irmao": "Sandro",
    "irmao": "Sandro",
}
# Palavra comum nunca vira nome de pessoa ("e o fim",
# "e a verdade", "e o carro" sao conversa).
_NAO_E_NOME_IDENT = {
    "fim", "verdade", "mentira", "carro", "casa", "foto",
    "quarto", "ultron", "senhor", "senhora", "eu", "voce",
    "vc", "ele", "ela", "isso", "aquilo", "nada", "tudo",
    "hora", "dia", "noite", "manha", "tarde", "hoje",
    "ontem", "amanha", "problema", "coisa", "negocio",
    "treco", "ai", "aqui", "sim", "nao", "talvez",
    "obrigado", "valeu", "tchau", "oi", "ola", "bom",
    "boa", "que", "quem", "onde", "quando", "como",
    "porque", "pra", "para", "de", "do", "da", "em",
    "no", "na", "um", "uma", "meu", "minha", "seu",
    "sua", "dele", "dela", "esse", "essa", "este",
    "esta", "aquele", "aquela", "outro", "outra",
    "mesmo", "mesma", "primeiro", "ultimo", "novo",
    "nova", "velho", "velha", "grande", "pequeno",
    "melhor", "pior", "certo", "errado", "sono", "fome",
    "sede", "calor", "frio", "chuva", "sol", "vento",
    "barulho", "som", "luz", "escuro", "claro", "tv",
    "pc", "celular", "telefone", "moto", "rua", "porta",
    "janela", "cama", "cadeira", "roupa", "comida",
    "cafe", "agua", "cerveja", "jogo", "filme", "musica",
    "trabalho", "escola", "dinheiro", "preco", "nome",
    "numero", "codigo", "senha", "token", "cara",
    "gente", "pessoa", "homem", "mulher", "menino",
    "menina", "crianca", "alguem", "ninguem", "todos",
    "todas", "muito", "pouco", "mais", "menos", "bem",
    "mal", "ja", "ainda", "sempre", "nunca", "agora",
    "depois", "antes", "cedo", "tarde", "longe",
    "perto", "dentro", "fora", "cima", "baixo",
    # Follow-up de conta/conversa nunca e pessoa
    # (maratona 22/12 r10: "e a metade disso" e
    # "e o dobro disso" viraram gente no quadro).
    "metade", "dobro", "disso", "disto", "dividido",
    "dividida", "vezes", "soma", "somando", "conta",
    "resultado", "resto", "quadrado", "raiz",
    "piada", "curiosidade", "aniversario", "porcento",
}


def _normalizar_identificacao(texto):
    t = _sem_acento(texto).lower().strip()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi )?(?:ultron) ", "", t)
    t = re.sub(r"^senhor ", "", t)
    t = re.sub(r"^(?:sim |olha |entao )", "", t)
    # Rabicho de conversa: "sou eu ai", "e a yasmin viu",
    # "esse sou eu na foto" — tira sem roubar o miolo.
    for _ in range(3):
        novo = re.sub(
            r"\s+(?:sim|mesmo|ai|aqui|viu|ue|oxe|"
            r"na foto|da foto)$", "", t)
        if novo == t:
            break
        t = novo
    return t.strip()


def _nome_cadastrado_identificacao(trecho):
    """Nome ja cadastrado no rosto (dinamico): quem ele
    cadastrou entra como conhecido, sem lista fixa."""
    try:
        import rosto as _rosto_ident
        for pessoa in _rosto_ident.listar_pessoas():
            nome = str((pessoa or {}).get("nome")
                       or "").strip()
            if nome and _sem_acento(nome).lower() \
                    .strip() == trecho:
                return nome
    except Exception:
        pass
    return None


def _resolver_nome_identificacao(trecho):
    """Trecho dito -> (nome canonico, conhecido) ou
    (None, False). Parentesco dele resolve pro nome
    (filha = Yasmin, a cadastrada; mae = Leila)."""
    trecho = re.sub(r"^(?:o|a) ", "", trecho.strip())
    trecho = re.sub(r"^(?:seu|sua|dona|dom) ", "",
                    trecho)
    if trecho in _PARENTESCO_IDENT:
        return _PARENTESCO_IDENT[trecho], True
    if trecho in _NOMES_CONHECIDOS_IDENT:
        return _NOMES_CONHECIDOS_IDENT[trecho], True
    cadastrado = _nome_cadastrado_identificacao(trecho)
    if cadastrado:
        return cadastrado, True
    palavras = trecho.split()
    if 1 <= len(palavras) <= 2 and all(
            len(p) >= 2 and p.isalpha()
            and p not in _NAO_E_NOME_IDENT
            for p in palavras):
        return " ".join(p.capitalize()
                        for p in palavras), False
    return None, False


def contexto_sem_nome(pasta=None, agora=None,
                      detector=None):
    """Ha episodio/pessoa sem nome recente? E o
    contexto que libera nome generico dito ("e o
    fulano") sem roubar conversa comum."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    try:
        cfg = carregar_config(pasta)
    except Exception:
        cfg = {}
    if cfg.get("entrada_sem_nome_avisada") and not \
            cfg.get("entrada_sem_nome_reconhecido"):
        return True
    if cfg.get("desconhecido_episodio_avisado"):
        return True
    ultima = float(cfg.get("ultima_sem_nome_ts") or 0)
    if ultima and agora_ts - ultima <= 1800:
        return True
    try:
        det = detector or obter_detector(pasta)
        if det.pessoa_sem_nome_agora or det.corpo_agora:
            return True
    except Exception:
        pass
    return False


def reconhecer_identificacao(texto, pasta=None,
                             agora=None, detector=None,
                             contexto_resposta=False):
    """{'tipo':'identificacao','nome':...,'dono':bool}
    ou None. Frase ancorada; pergunta nunca entra.
    contexto_resposta=True: ele respondeu (reply no
    Telegram) a foto/aviso de pessoa sem nome — formas
    curtas ("eu", "eu sou", nome conhecido sozinho)
    tambem valem, sem roubar conversa comum fora
    desse contexto."""
    bruto = str(texto or "").strip()
    if not bruto or "?" in bruto:
        return None
    t = _normalizar_identificacao(bruto)
    if not t or len(t) > 70:
        return None
    if t.startswith(("nao ", "nunca ")):
        return None  # correcao ("nao sou eu") e outro dono
    dono = {"tipo": "identificacao", "nome": "Carlos",
            "dono": True,
            "contexto_resposta": bool(contexto_resposta)}
    if contexto_resposta and t in ("eu", "eu sou"):
        return dono
    if contexto_resposta and \
            t in _NOMES_CONHECIDOS_IDENT:
        return {"tipo": "identificacao",
                "nome": _NOMES_CONHECIDOS_IDENT[t],
                "dono": False,
                "contexto_resposta": True}
    if contexto_resposta and t in _PARENTESCO_IDENT:
        return {"tipo": "identificacao",
                "nome": _PARENTESCO_IDENT[t],
                "dono": False,
                "contexto_resposta": True}
    # Ele: frase exata dele + parafrases/typos leves.
    padroes_dono = (
        r"^(?:sou|so|soi) (?:eu+|eui|eiu|ue)$",
        r"^(?:esse|essa|aquele|aquela)"
        r"(?: pessoa| ai| rosto| corpo)? sou eu+$",
        r"^a pessoa(?: ai)? sou eu+$",
        r"^quem (?:ta|esta) (?:ai|aqui|no quarto) "
        r"sou eu+$",
        r"^(?:eu )?sou (?:o )?(?:carlos|duda|senhor)$",
        r"^sou eu (?:o )?(?:carlos|duda|senhor)$",
        r"^(?:e|eh) eu+$",
    )
    if any(re.match(p, t) for p in padroes_dono):
        return dono
    # Terceira pessoa: conhecida/parentesco sempre;
    # nome generico dito so com contexto de quadro
    # (episodio sem nome) ou frase explicita do quadro.
    explicita = False
    trecho = None
    m = re.match(
        r"^(?:esse|essa|aquele|aquela)"
        r"(?: pessoa| ai| rosto| corpo)? "
        r"(?:e|eh) (.+)$", t)
    if m:
        explicita, trecho = True, m.group(1)
    if trecho is None:
        m = re.match(
            r"^a pessoa(?: ai| no quarto| da foto)? "
            r"(?:e|eh) (.+)$", t)
        if m:
            explicita, trecho = True, m.group(1)
    if trecho is None:
        m = re.match(
            r"^quem (?:ta|esta) (?:ai|aqui|no quarto) "
            r"(?:e|eh) (.+)$", t)
        if m:
            explicita, trecho = True, m.group(1)
    if trecho is None:
        m = re.match(r"^(?:e|eh) (.+)$", t)
        if m:
            trecho = m.group(1)
    if trecho is None:
        # "sou a Yasmin" / "eu sou a Leila": conhecida
        # se apresentando; generico nao entra aqui
        # ("eu sou o cara" e conversa).
        m = re.match(r"^(?:eu )?sou (.+)$", t)
        if m:
            nome, conhecido = \
                _resolver_nome_identificacao(m.group(1))
            if nome and conhecido:
                return {"tipo": "identificacao",
                        "nome": nome, "dono": False,
                        "contexto_resposta":
                            bool(contexto_resposta)}
        # "a Yasmin ta ai": afirmacao de conhecida
        # (o rabicho "ai/aqui" ja saiu na normalizacao).
        m = re.match(
            r"^(?:a |o )?(.+?) (?:ta|esta)"
            r"(?: ai| aqui| no quarto)?$", t)
        if m:
            nome, conhecido = \
                _resolver_nome_identificacao(m.group(1))
            if nome and conhecido:
                return {"tipo": "identificacao",
                        "nome": nome, "dono": False,
                        "contexto_resposta":
                            bool(contexto_resposta)}
        return None
    if re.sub(r"^(?:o|a) ", "", trecho.strip()) in (
            "carlos", "duda", "senhor"):
        return dono
    nome, conhecido = _resolver_nome_identificacao(
        trecho)
    if not nome:
        return None
    if not conhecido and not explicita and not \
            contexto_sem_nome(pasta, agora, detector):
        # "e o fulano" solto, sem episodio sem nome
        # aberto, e conversa/follow-up — nao cadastra
        # pessoa. Nome generico so com frase explicita
        # do quadro ou contexto sem nome de verdade.
        return None
    # Nome dito vale mesmo sem episodio aberto ("e o
    # fulano"); palavra comum ja foi barrada no
    # resolvedor. A trava contra envenenar amostra
    # fica no registro: sem contexto de quadro, nao
    # guarda amostra (ver registrar_identificacao).
    if not conhecido:
        # Preserva o acento que ele escreveu ("Joao"
        # com til nao vira "Joao" seco no cadastro).
        originais = {}
        for token in re.findall(r"[^\W\d_]+", bruto,
                                flags=re.UNICODE):
            originais.setdefault(
                _sem_acento(token).lower(),
                token.capitalize())
        nome = " ".join(
            originais.get(_sem_acento(p).lower(), p)
            for p in nome.split())
    return {"tipo": "identificacao", "nome": nome,
            "dono": nome == "Carlos",
            "contexto_resposta":
                bool(contexto_resposta)}


def reconhecer_sou_eu(texto):
    """Compat: so a identificacao dele ("Sou eu")."""
    pedido = reconhecer_identificacao(texto)
    if pedido and pedido.get("dono"):
        return {"tipo": "sou_eu", "nome": "Carlos",
                "dono": True}
    return None


def _servico_modo_vivo_existente():
    """Servico do Modo Vivo SE ja estiver rodando, sem
    criar um novo (criar e pesado e travaria a
    resposta curta; no app real ele ja existe)."""
    modulo = sys.modules.get("modo_vivo")
    if modulo is None:
        return None
    servico = getattr(modulo, "_servico", None)
    return servico


def _aprender_amostra_real(nome, quadro_info=None):
    """Amostra nova do quadro atual, em thread (retreino
    nao trava a resposta). Validacao sincrona e curta:
    exatamente UM rosto visivel e bom; outra pessoa
    reconhecida/multi-rosto/corpo sem rosto/quadro
    velho = nao guarda e diz o motivo, sem fingir.
    Devolve {aprendida, em_andamento, motivo}."""
    info = quadro_info
    if info is None:
        try:
            servico = _servico_modo_vivo_existente()
            if servico is not None:
                info = servico.olhos().ultimo_quadro()
        except Exception:
            info = None
    if not info or info.get("quadro") is None:
        return {"aprendida": False,
                "motivo": "sem_quadro"}
    try:
        import rosto as _rosto_ident
        ok, motivo = \
            _rosto_ident.validar_amostra_identificacao(
                info.get("rostos") or [], nome,
                brilho=info.get("brilho"))
    except Exception:
        return {"aprendida": False,
                "motivo": "sem_quadro"}
    if not ok:
        return {"aprendida": False, "motivo": motivo}
    quadro = info["quadro"]
    rostos = list(info.get("rostos") or [])

    def _rodar():
        resultado = {"aprendida": False,
                     "motivo": "falhou"}
        try:
            import rosto as _rosto_thread
            cv2 = _rosto_thread.importar_cv2()
            resultado = _rosto_thread.\
                aprender_amostra_identificacao(
                    cv2, quadro, rostos, nome=nome)
            if resultado.get("aprendida"):
                try:
                    servico = \
                        _servico_modo_vivo_existente()
                    if servico is not None:
                        servico.olhos().\
                            recarregar_reconhecedor()
                except Exception:
                    pass
        except Exception:
            pass
        # Diario honesto do resultado real da amostra.
        try:
            servico = _servico_modo_vivo_existente()
            if servico is None:
                return
            if resultado.get("aprendida"):
                titulo = ("Guardei uma amostra nova do "
                          "rosto de %s (identificacao "
                          "dita pelo Senhor)" % nome)
            else:
                titulo = ("Nao guardei amostra de %s: %s"
                          % (nome,
                             resultado.get("motivo")
                             or "falhou"))
            servico.motor.registrar(
                "identificacao_amostra", titulo,
                motivo="identificacao local v7.4.4; "
                       "limiar intacto",
                origem="presenca")
        except Exception:
            pass

    threading.Thread(target=_rodar, daemon=True,
                     name="ultron-amostra-ident").start()
    return {"aprendida": False, "em_andamento": True,
            "motivo": "guardando"}


def registrar_identificacao(nome, pasta=None, agora=None,
                            aprender_amostra=None,
                            quadro_info=None,
                            contexto_resposta=False):
    """Ele disse quem esta no quadro: presenca marcada
    com esse nome, episodio sem nome fecha como essa
    pessoa (sem reavisar), ausencia cancela, amostra
    nova se houver rosto visivel bom. Devolve o estado
    real (havia episodio/sem nome, amostra)."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    nome = str(nome or "").strip() or "Carlos"
    if nome.lower() in _NOMES_SALA:
        return {"nome": nome, "registrado": False,
                "motivo": "nome_da_sala"}
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        pessoas = cfg.setdefault("pessoas", {})
        estado = dict(pessoas.get(nome) or {})
        episodio_aberto = bool(
            cfg.get("entrada_sem_nome_avisada")
            and not cfg.get(
                "entrada_sem_nome_reconhecido"))
        desconhecido_aberto = bool(
            cfg.get("desconhecido_episodio_avisado"))
        ultima_sem_nome = float(
            cfg.get("ultima_sem_nome_ts") or 0)
        sem_nome_recente = bool(
            ultima_sem_nome
            and agora_ts - ultima_sem_nome <= 1800)
        ausencia_cancelada = bool(
            estado.get("ausencia_registrada")
            or estado.get("saida_confiante"))
        estado["presente"] = True
        estado["ausencia_registrada"] = False
        estado["saida_confiante"] = False
        estado["ausente_desde"] = 0
        estado["avisou_saida"] = False
        estado["ultima_vez"] = agora_ts
        # v7.4.4 simetria: identificada entrando/no
        # quadro, a saida dela avisa com nome, 1x.
        estado["saida_quarto_armada"] = True
        estado["episodio_certeza_alta"] = True
        estado["episodio_origem"] = "identificacao_senhor"
        estado["identificado_em"] = agora_ts
        pessoas[nome] = estado
        cfg["pessoas"] = pessoas
        cfg["ultima_pessoa_ts"] = agora_ts
        if episodio_aberto or contexto_resposta:
            # Era essa pessoa: episodio resolvido, sem
            # segundo aviso; saida dela avisa pelo
            # caminho dela, 1x. Reply a foto de rosto
            # desconhecido (v7.4.6) fecha igual, mesmo
            # se a trava ja tinha sido consumida.
            cfg["entrada_sem_nome_reconhecido"] = nome
            episodio_aberto = True
        if desconhecido_aberto or contexto_resposta:
            cfg["desconhecido_identificado_em"] = \
                agora_ts
        cfg["identificacoes"] = int(
            cfg.get("identificacoes") or 0) + 1
        cfg["ultima_identificacao_em"] = agora_ts
        cfg["ultima_identificacao_nome"] = nome
        cfg.pop("confirmacao_identidade_pendente", None)
        cfg.pop("identidade_negada_pendente", None)
        salvou = salvar_config(cfg, pasta)
    if nome == "Carlos":
        # Ele voltou/se identificou: luz do quarto
        # nao desliga (v7.4.4).
        try:
            cancelar_luz_quarto(pasta=pasta)
        except Exception:
            pass
    converteu = False
    sem_nome_agora = False
    try:
        det = obter_detector(pasta)
        sem_nome_agora = bool(
            det.pessoa_sem_nome_agora or det.corpo_agora)
        converteu = det.identificar_agora(nome)
    except Exception:
        pass
    havia = bool(episodio_aberto
                 or desconhecido_aberto
                 or sem_nome_recente
                 or sem_nome_agora
                 or ausencia_cancelada
                 or contexto_resposta)
    # Amostra so com contexto de quadro (episodio/sem
    # nome recente) ou rosto ja reconhecido com esse
    # nome: identificacao fora de contexto ("e o Joao"
    # falando de outra coisa) marca presenca, mas nao
    # envenena cadastro com a cara de quem estiver na
    # frente da camera.
    info_quadro = quadro_info
    if info_quadro is None and aprender_amostra is None:
        try:
            servico = _servico_modo_vivo_existente()
            if servico is not None:
                info_quadro = servico.olhos().\
                    ultimo_quadro()
        except Exception:
            info_quadro = None
    reconhecido_no_quadro = bool(info_quadro) and any(
        isinstance(r, dict) and r.get("reconhecido")
        and _sem_acento(r.get("nome") or "").lower()
        .strip() == _sem_acento(nome).lower().strip()
        for r in (info_quadro.get("rostos") or []))
    amostra = {"aprendida": False, "motivo": "sem_quadro"}
    if not havia and not reconhecido_no_quadro:
        amostra = {"aprendida": False,
                   "motivo": "sem_contexto"}
    else:
        try:
            if aprender_amostra is not None:
                amostra = aprender_amostra(nome) \
                    or amostra
            else:
                amostra = _aprender_amostra_real(
                    nome, quadro_info=info_quadro)
        except Exception:
            amostra = {"aprendida": False,
                       "motivo": "falhou"}
    return {
        "nome": nome,
        "havia_episodio": episodio_aberto,
        "havia_desconhecido": desconhecido_aberto,
        "havia_sem_nome": havia,
        "ausencia_cancelada": ausencia_cancelada,
        "converteu_contagem": bool(converteu),
        "amostra": amostra,
        "salvou": bool(salvou),
    }


def texto_identificacao(nome, estado):
    """Resposta curta, tratamento Senhor, honesta
    sobre a amostra (guardada/guardando/nao guardada
    e por que). Sem episodio, nao inventa que viu."""
    estado = estado or {}
    amostra = estado.get("amostra") or {}
    if nome == "Carlos":
        texto = ("Entendido, Senhor. Era você."
                 if estado.get("havia_sem_nome")
                 else "Entendido, Senhor.")
    else:
        try:
            import rosto as _rosto_txt
            quem = _rosto_txt.nome_com_artigo(nome)
        except Exception:
            quem = nome
        texto = "Entendido, Senhor. É %s." % quem
    if amostra.get("aprendida"):
        texto += " Amostra guardada."
    elif amostra.get("em_andamento"):
        texto += " Guardando uma amostra desse rosto."
    elif estado.get("havia_sem_nome"):
        motivo = amostra.get("motivo") or ""
        if motivo in ("sem_rosto", "corpo_sem_rosto",
                      "escuro"):
            texto += (" Sem rosto visível, não "
                      "guardei amostra.")
        elif motivo == "multiplos_rostos":
            texto += (" Com mais de um rosto, não "
                      "guardei amostra.")
        elif motivo == "outra_pessoa":
            texto += (" Não guardei amostra: o rosto "
                      "lido era de outra pessoa.")
        elif motivo in ("sem_quadro", "quadro_velho",
                        "parcial", "rosto_pequeno",
                        "falhou"):
            texto += (" Sem quadro bom agora, não "
                      "guardei amostra.")
    return texto



# ---------------- presenca na cama (v7.5.7) ----------------
# Ele deitado em luz baixa e a foto dizendo "nao vejo
# ninguem": "estou em cima da cama" / "estou na cama"
# / "to deitado" e comando LOCAL instantaneo, mesmo
# espirito do "sou eu": confirma que a pessoa no
# quadro e ele, marca presenca, fecha episodio sem
# nome sem spam e ensina a regiao da cama quando o
# corpo esta visivel (o movimento ali passa a contar
# com limiar menor). Sem corpo visivel, confessa e
# marca presenca do mesmo jeito — ele disse.
# Conversa comum nao rouba: "a cama ta baguncada",
# "vou deitar", "to indo pra cama", "deitei ontem"
# nao disparam (frase ancorada, "?" fora).
def reconhecer_presenca_cama(texto):
    """{'tipo':'presenca_cama'} ou None."""
    bruto = str(texto or "").strip()
    if not bruto or "?" in bruto:
        return None
    t = _normalizar_identificacao(bruto)
    if not t or len(t) > 60:
        return None
    if t.startswith(("nao ", "nunca ", "vou ",
                     "quero ", "queria ")):
        return None
    estar = r"(?:to|tou|estou|esto|tava|estava|fiquei)"
    cama = r"(?:cama|camma|camna)"
    deitado = r"(?:deitado|deitada|deitadu|deitando)"
    padroes = (
        # estou em cima da cama / to na cama
        r"^(?:eu )?" + estar + r" (?:em cima da|em cima de|na|em|no) " + cama + r"$",
        r"^(?:eu )?" + estar + r" " + deitado +
        r"(?: (?:na|em|em cima da) " + cama + r")?$",
        r"^(?:eu )?" + estar + r" " + deitado +
        r" aqui(?: (?:na|em) " + cama + r")?$",
        # deitei (agora) / ja deitei na cama
        r"^(?:ja )?deitei(?: (?:na|em|em cima da) "
        + cama + r")?(?: agora)?$",
        r"^deitei agora$",
        # sou eu, to na cama / sou eu deitado
        r"^sou eu (?:eu )?" + estar + r" (?:na|em|em cima da) " + cama + r"$",
        r"^sou eu " + deitado + r"$",
        # to aqui na cama / aqui na cama
        r"^(?:eu )?" + estar + r" aqui (?:na|em) "
        + cama + r"$",
    )
    if any(re.match(padrao, t) for padrao in padroes):
        return {"tipo": "presenca_cama", "nome": "Carlos",
                "dono": True}
    return None


def _regiao_da_caixa(caixa, tamanho):
    """Caixa do corpo + tamanho do quadro -> regiao
    normalizada com folga, ou None."""
    try:
        x, y, w, h = [float(v) for v in caixa]
        largura, altura = [float(v) for v in tamanho]
        if largura <= 0 or altura <= 0 or w <= 0 or h <= 0:
            return None
        folga_x = 0.15 * w
        folga_y = 0.25 * h
        x0 = max(0.0, (x - folga_x) / largura)
        y0 = max(0.0, (y - folga_y) / altura)
        x1 = min(1.0, (x + w + folga_x) / largura)
        y1 = min(1.0, (y + h + folga_y) / altura)
        if x1 - x0 < 0.05 or y1 - y0 < 0.05:
            return None
        return [round(x0, 3), round(y0, 3),
                round(x1, 3), round(y1, 3)]
    except Exception:
        return None


# ---------------- areas do quarto (v7.5.8) ----------------
# Regioes ensinadas do quadro (cama/porta/PC/mesa/
# janela): presenca/silhueta ali conta com limiar
# menor (rosto.py/olhos.py) e a legenda diz onde viu,
# sem inventar nome. Moram no olhos_avisos.json
# (preservado no update); regiao_cama (v7.5.7) e o
# espelho legado da area "cama".
AREAS_QUARTO = {
    "cama": "na cama",
    "porta": "na porta",
    "pc": "no PC",
    "mesa": "na mesa",
    "janela": "na janela",
}
ARQUIVO_ULTIMA_FOTO = "ultima_foto_pedida.json"


def _regiao_valida(regiao):
    try:
        valores = [float(v) for v in regiao]
        if len(valores) != 4:
            return None
        x0, y0, x1, y1 = valores
        x0, x1 = sorted((max(0.0, min(1.0, x0)),
                         max(0.0, min(1.0, x1))))
        y0, y1 = sorted((max(0.0, min(1.0, y0)),
                         max(0.0, min(1.0, y1))))
        if x1 - x0 < 0.05 or y1 - y0 < 0.05:
            return None
        return [round(x0, 3), round(y0, 3),
                round(x1, 3), round(y1, 3)]
    except Exception:
        return None


def regioes_conhecidas(pasta=None, cfg=None):
    """{area: [x0,y0,x1,y1]} ensinadas e validas.
    A cama da v7.5.7 (regiao_cama) entra mesmo sem
    o dict novo — update nao perde o que ensinou."""
    cfg = cfg if isinstance(cfg, dict) \
        else carregar_config(pasta)
    regioes = {}
    bruto = cfg.get("regioes")
    if isinstance(bruto, dict):
        for area, regiao in bruto.items():
            valida = _regiao_valida(regiao)
            if area in AREAS_QUARTO and valida:
                regioes[area] = valida
    cama = _regiao_valida(cfg.get("regiao_cama"))
    if cama and "cama" not in regioes:
        regioes["cama"] = cama
    return regioes


def area_da_caixa(caixa, tamanho, regioes=None,
                  pasta=None):
    """Area ensinada onde a caixa esta (maior fracao
    da caixa dentro da regiao, centro como desempate)
    ou ''. Caixa fora de tudo = sem area, honesto."""
    if not caixa or not tamanho:
        return ""
    regioes = regioes if regioes is not None \
        else regioes_conhecidas(pasta=pasta)
    try:
        x, y, w, h = [float(v) for v in caixa]
        largura, altura = [float(v) for v in tamanho]
    except Exception:
        return ""
    if largura <= 0 or altura <= 0 or w <= 0 or h <= 0:
        return ""
    cx = (x + w / 2.0) / largura
    cy = (y + h / 2.0) / altura
    melhor, melhor_frac = "", 0.0
    for area, regiao in (regioes or {}).items():
        valida = _regiao_valida(regiao)
        if not valida:
            continue
        rx0, ry0, rx1, ry1 = valida
        ix = max(0.0, min(x + w, rx1 * largura)
                 - max(x, rx0 * largura))
        iy = max(0.0, min(y + h, ry1 * altura)
                 - max(y, ry0 * altura))
        frac = (ix * iy) / max(1.0, w * h)
        if rx0 <= cx <= rx1 and ry0 <= cy <= ry1:
            frac += 0.25
        if frac > melhor_frac:
            melhor, melhor_frac = area, frac
    return melhor if melhor_frac >= 0.35 else ""


def _caixa_corpo_atual(detector=None, quadro_info=None,
                       pasta=None):
    """(viu_corpo, caixa, tamanho) da leitura atual:
    detector de presenca e/ou ultimo quadro dos
    olhos. Sem corpo visivel: (False, None, None)."""
    viu = False
    caixa = None
    tamanho = None
    det = detector
    if det is None:
        try:
            det = obter_detector(pasta)
        except Exception:
            det = None
    if det is not None:
        try:
            viu = bool(det.corpo_agora
                       or det.pessoa_sem_nome_agora)
            caixa = det.ultima_caixa_corpo
            tamanho = det.ultimo_quadro_tamanho
        except Exception:
            pass
    info = quadro_info
    if info is None:
        try:
            servico = _servico_modo_vivo_existente()
            if servico is not None:
                info = servico.olhos().ultimo_quadro()
        except Exception:
            info = None
    if isinstance(info, dict):
        for lido in info.get("rostos") or []:
            if isinstance(lido, dict) and \
                    (lido.get("corpo")
                     or lido.get("pessoa")
                     or lido.get("rosto")):
                viu = True
                if lido.get("caixa"):
                    caixa = lido["caixa"]
                if lido.get("quadro_tamanho"):
                    tamanho = lido["quadro_tamanho"]
        if tamanho is None and \
                info.get("quadro") is not None:
            try:
                tamanho = (int(info["quadro"].shape[1]),
                           int(info["quadro"].shape[0]))
            except Exception:
                tamanho = None
    return viu, caixa, tamanho


def registrar_ensino_area(area, pasta=None, agora=None,
                          detector=None,
                          quadro_info=None):
    """Ele ensinou uma area ('aqui e a cama'): a
    regiao sai da caixa do corpo visivel agora. Sem
    corpo visivel, nao invento regiao — confesso e
    nada muda. Devolve {area, aprendi, regiao}."""
    area = str(area or "").strip().lower()
    agora = agora or datetime.now()
    if area not in AREAS_QUARTO:
        return {"area": area, "aprendi": False,
                "regiao": None}
    viu, caixa, tamanho = _caixa_corpo_atual(
        detector=detector, quadro_info=quadro_info,
        pasta=pasta)
    regiao = _regiao_da_caixa(caixa, tamanho) \
        if caixa and tamanho else None
    if not regiao:
        return {"area": area, "aprendi": False,
                "regiao": None, "viu_corpo": bool(viu)}
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        regioes = regioes_conhecidas(cfg=cfg)
        regioes[area] = regiao
        cfg["regioes"] = regioes
        ensinadas = cfg.get("regioes_ensinadas_em")
        if not isinstance(ensinadas, dict):
            ensinadas = {}
        ensinadas[area] = agora.timestamp()
        cfg["regioes_ensinadas_em"] = ensinadas
        if area == "cama":
            cfg["regiao_cama"] = regiao
            cfg["cama_ensinada_em"] = agora.timestamp()
        salvou = salvar_config(cfg, pasta)
    return {"area": area, "aprendi": bool(salvou),
            "regiao": regiao, "viu_corpo": True}


def texto_ensino_area(estado):
    estado = estado or {}
    rotulo = AREAS_QUARTO.get(estado.get("area"), "")
    nome = {"cama": "a cama", "porta": "a porta",
            "pc": "o PC", "mesa": "a mesa",
            "janela": "a janela"}.get(
                estado.get("area"), "essa área")
    if estado.get("aprendi"):
        return ("Aprendi, Senhor: aqui é %s. "
                "Pessoa %s eu reconheço como "
                "presente, sem inventar nome."
                % (nome, rotulo))
    return ("Não vi seu corpo no quadro pra marcar "
            "%s, Senhor — não inventei região. Fica "
            "%s e diz de novo que eu aprendo."
            % (nome, rotulo or "aí"))


def reconhecer_ensino_area(texto):
    """'aqui e a cama' / 'essa area e a porta' /
    'estou na porta' -> {'tipo':'ensino_area',
    'area':...} ou None. Ancorado: conversa comum
    ('a cama ta baguncada', 'fecha a porta') nao
    ensina nada. 'estou na cama' continua sendo
    presenca_cama (que tambem ensina a cama)."""
    bruto = str(texto or "").strip()
    if not bruto or "?" in bruto:
        return None
    t = _normalizar_identificacao(bruto)
    if not t or len(t) > 60:
        return None
    if t.startswith(("nao ", "nunca ", "vou ",
                     "quero ", "queria ")):
        return None
    area = (r"(cama|camma|porta|pc|computador|mesa|"
            r"janela)")
    padroes = (
        r"^(?:aqui|isso aqui|esse canto|essa area|"
        r"este canto|esta area) e (?:a |o )?" + area
        + r"$",
        r"^(?:a |o )?" + area + r" e(?: aqui)?$",
        r"^(?:marca|guarda|aprende|anota) (?:aqui "
        r"como |isso como |essa area como )?"
        r"(?:a |o )?" + area + r"$",
        # estou na porta / to no pc / to na mesa:
        # presenca dele + ensino da area (cama fora:
        # presenca_cama cuida dela)
        r"^(?:eu )?(?:to|tou|estou|esto) "
        r"(?:na|no|em) (porta|pc|computador|mesa|"
        r"janela)$",
    )
    for padrao in padroes:
        m = re.match(padrao, t)
        if m:
            nome = m.group(1)
            if nome == "camma":
                nome = "cama"
            if nome == "computador":
                nome = "pc"
            return {"tipo": "ensino_area",
                    "area": nome}
    if t in ("quais areas voce conhece",
             "que areas voce conhece",
             "quais areas conhece",
             "areas do quarto"):
        return {"tipo": "areas_conhecidas"}
    return None


def texto_areas_conhecidas(pasta=None):
    regioes = regioes_conhecidas(pasta=pasta)
    if not regioes:
        return ("Ainda não aprendi área nenhuma do "
                "quarto, Senhor. Deita e diz 'estou "
                "na cama', ou fica num canto e diz "
                "'aqui é a porta' que eu aprendo.")
    nomes = {"cama": "cama", "porta": "porta",
             "pc": "PC", "mesa": "mesa",
             "janela": "janela"}
    lista = ", ".join(nomes[a] for a in
                      ("cama", "porta", "pc", "mesa",
                       "janela") if a in regioes)
    return ("Conheço estas áreas do quarto, "
            "Senhor: %s. Pessoa nelas eu vejo como "
            "presente, sem inventar nome." % lista)


# ---------- ultima foto dos olhos + legenda ----------
def _caminho_ultima_foto(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ULTIMA_FOTO)


def registrar_ultima_foto(caminho, legenda,
                          pasta=None, agora=None):
    """Foto pedida mais recente + a legenda dela,
    pra 'manda a foto pro correio' postar os dois
    juntos. Arquivo local 600, sem segredo."""
    agora = agora or datetime.now()
    if not caminho or not legenda:
        return False
    try:
        destino = _caminho_ultima_foto(pasta)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(
                {"caminho": str(caminho),
                 "legenda": str(legenda),
                 "quando": agora.isoformat(
                     timespec="seconds")},
                f, ensure_ascii=False)
        os.chmod(tmp, 0o600)
        os.replace(tmp, destino)
        os.chmod(destino, 0o600)
        return True
    except Exception:
        return False


def ultima_foto_pedida(pasta=None):
    """{'caminho','legenda','quando'} da foto mais
    recente dos olhos, ou None se nao ha registro
    ou o arquivo sumiu (ai quem chama tira nova)."""
    try:
        with open(_caminho_ultima_foto(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        caminho = str(dados.get("caminho") or "")
        legenda = str(dados.get("legenda") or "")
        if caminho and legenda and \
                os.path.getsize(caminho) > 0:
            return {"caminho": caminho,
                    "legenda": legenda,
                    "quando": dados.get("quando") or ""}
    except Exception:
        pass
    return None


def registrar_presenca_cama(pasta=None, agora=None,
                            detector=None,
                            quadro_info=None):
    """Ele disse que ta na cama: presenca dele marcada
    (identificacao de sempre), episodio sem nome
    fecha como ele e a regiao da cama e aprendida do
    corpo visivel, se houver. Devolve o estado real:
    viu_corpo / regiao_aprendida / identificacao."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    det = detector
    if det is None:
        try:
            det = obter_detector(pasta)
        except Exception:
            det = None
    viu_corpo = False
    caixa = None
    tamanho = None
    if det is not None:
        try:
            viu_corpo = bool(det.corpo_agora
                             or det.pessoa_sem_nome_agora)
            caixa = det.ultima_caixa_corpo
            tamanho = det.ultimo_quadro_tamanho
        except Exception:
            pass
    info = quadro_info
    if info is None:
        try:
            servico = _servico_modo_vivo_existente()
            if servico is not None:
                info = servico.olhos().ultimo_quadro()
        except Exception:
            info = None
    if isinstance(info, dict):
        for lido in info.get("rostos") or []:
            if isinstance(lido, dict) and \
                    (lido.get("corpo")
                     or lido.get("pessoa")):
                viu_corpo = True
                if lido.get("caixa"):
                    caixa = lido["caixa"]
                if lido.get("quadro_tamanho"):
                    tamanho = lido["quadro_tamanho"]
        if tamanho is None and \
                info.get("quadro") is not None:
            try:
                tamanho = (int(info["quadro"].shape[1]),
                           int(info["quadro"].shape[0]))
            except Exception:
                tamanho = None
    regiao = _regiao_da_caixa(caixa, tamanho) \
        if caixa and tamanho else None
    estado_ident = registrar_identificacao(
        "Carlos", pasta=pasta, agora=agora)
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        cfg["presenca_cama_em"] = agora_ts
        if regiao:
            cfg["regiao_cama"] = regiao
            cfg["cama_ensinada_em"] = agora_ts
            regioes = regioes_conhecidas(cfg=cfg)
            regioes["cama"] = regiao
            cfg["regioes"] = regioes
        salvou = salvar_config(cfg, pasta)
    return {"viu_corpo": bool(viu_corpo),
            "regiao_aprendida": bool(regiao),
            "regiao_cama": regiao,
            "identificacao": estado_ident,
            "salvou": bool(salvou)}


def texto_presenca_cama(estado):
    estado = estado or {}
    if estado.get("viu_corpo") and \
            estado.get("regiao_aprendida"):
        texto = ("Entendido, Senhor. É você na cama. "
                 "Aprendi esse cantinho.")
    elif estado.get("viu_corpo"):
        texto = "Entendido, Senhor. É você na cama."
    else:
        texto = ("Entendido, Senhor. Não vi seu corpo "
                 "no quadro, mas marquei você "
                 "presente na cama.")
    amostra = ((estado.get("identificacao") or {})
               .get("amostra") or {})
    if amostra.get("aprendida"):
        texto += " Amostra guardada."
    elif amostra.get("em_andamento"):
        texto += " Guardando uma amostra desse rosto."
    return texto


# --------------------------------- luz do quarto (v7.4.4) --
# Saiu do quarto (saida confiante dele) + 5 min sem
# voltar + luz do quarto acesa no HA = desliga e
# avisa curto 1x. Voltou antes = cancela. Outra
# pessoa no quarto = nao desliga (espera esvaziar).
# Sem lampada/sem token/HA fora = nao finge: Diario
# (e aviso curto 1x so se tentou e falhou com
# lampada presente). Pendencia persiste no config:
# reinicio dentro dos 5 min nao perde nem duplica.
def agendar_luz_quarto(pasta=None, agora=None):
    agora = agora or datetime.now()
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        cfg["luz_quarto_pendente_em"] = \
            agora.timestamp()
        cfg["luz_quarto_ocupado_registrado"] = False
        salvar_config(cfg, pasta)
    return True


def cancelar_luz_quarto(pasta=None):
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        tinha = bool(cfg.get("luz_quarto_pendente_em"))
        cfg["luz_quarto_pendente_em"] = 0
        cfg["luz_quarto_ocupado_registrado"] = False
        if tinha:
            salvar_config(cfg, pasta)
    return tinha


def verificar_luz_quarto(pasta=None, agora=None,
                         ocupado=False,
                         carlos_presente=False,
                         desligar=None, espera_s=300):
    """Um passo da pendencia. Devolve evento dict ou
    None (nada a fazer/agora nao). Evento com canais
    [] = so Diario. Sincrono e testavel; quem chama
    no app roda em thread (rede do HA)."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        pendente = float(
            cfg.get("luz_quarto_pendente_em") or 0)
        if not pendente:
            return None
        if carlos_presente:
            cfg["luz_quarto_pendente_em"] = 0
            cfg["luz_quarto_ocupado_registrado"] = False
            salvar_config(cfg, pasta)
            return {"tipo": "luz_quarto",
                    "motivo": "cancelado_voltou",
                    "canais": [], "aviso": False,
                    "texto": "Luz do quarto: ele voltou "
                             "antes dos 5 min, "
                             "cancelado."}
        if agora_ts - pendente < float(espera_s):
            return None
        if ocupado:
            # Outra pessoa no quarto: nao desliga,
            # espera esvaziar. Diario 1x, sem spam.
            if cfg.get("luz_quarto_ocupado_registrado"):
                return None
            cfg["luz_quarto_ocupado_registrado"] = True
            salvar_config(cfg, pasta)
            return {"tipo": "luz_quarto",
                    "motivo": "ocupado",
                    "canais": [], "aviso": False,
                    "texto": "Luz do quarto: outra "
                             "pessoa no quarto, nao "
                             "desliguei."}
        # Venceu e quarto livre: consome a pendencia
        # ANTES de chamar o HA (1 tentativa, sem spam).
        cfg["luz_quarto_pendente_em"] = 0
        cfg["luz_quarto_ocupado_registrado"] = False
        salvar_config(cfg, pasta)
    if desligar is None:
        try:
            import casa_ha as _ha_luz
            resultado = _ha_luz.desligar_luz_quarto(
                pasta=pasta)
        except Exception:
            resultado = {"ok": False, "motivo": "falhou"}
    else:
        try:
            resultado = desligar() or {}
        except Exception:
            resultado = {"ok": False, "motivo": "falhou"}
    motivo = resultado.get("motivo") or "falhou"
    if resultado.get("ok"):
        return {"tipo": "luz_quarto", "motivo": motivo,
                "canais": ["conversa", "telegram"],
                "aviso": True,
                "texto": "Luz do quarto desligada, "
                         "Senhor."}
    if motivo in ("ha_fora", "falhou"):
        return {"tipo": "luz_quarto", "motivo": motivo,
                "canais": ["conversa", "telegram"],
                "aviso": True,
                "texto": "Não consegui desligar a luz "
                         "do quarto, Senhor."}
    textos_diario = {
        "ja_apagada": "Luz do quarto ja estava "
                      "apagada; nada feito.",
        "sem_lampada": "Sem lampada inteligente do "
                       "quarto no Home Assistant; "
                       "nada desligado.",
        "sem_token": "Home Assistant sem token; luz "
                     "do quarto nao desligada.",
        "desligado_config": "Desligar luz do quarto "
                            "sozinho esta desligado "
                            "na config.",
    }
    return {"tipo": "luz_quarto", "motivo": motivo,
            "canais": [], "aviso": False,
            "texto": textos_diario.get(
                motivo, "Luz do quarto: %s." % motivo)}


_luz_verificando = threading.Lock()


def verificar_luz_quarto_async(pasta=None, agora=None,
                               ocupado=False,
                               carlos_presente=False,
                               ao_evento=None,
                               espera_s=300):
    """Versao do app: rede do HA em thread, 1 por vez.
    ao_evento(evento) recebe o resultado (aviso ou
    so Diario)."""
    if not _luz_verificando.acquire(blocking=False):
        return False

    def _rodar():
        try:
            evento = verificar_luz_quarto(
                pasta=pasta, agora=agora,
                ocupado=ocupado,
                carlos_presente=carlos_presente,
                espera_s=espera_s)
            if evento and ao_evento is not None:
                ao_evento(evento)
        except Exception:
            pass
        finally:
            _luz_verificando.release()

    threading.Thread(target=_rodar, daemon=True,
                     name="ultron-luz-quarto").start()
    return True


# --------------------------------------- foto pedida (v7.3.9) --
# Print: "Tira uma foto pra ver o que voce esta vendo"
# caiu no cerebro morto. Foto pedida por ele e comando
# local: captura na hora e manda pro Telegram pareado
# (sendPhoto de resposta) com legenda honesta; na
# Conversa salva e mostra o caminho curto. Conhecido
# SEM pedido continua nunca fotografado; Vigia manual
# segue manual e separado. Decisao: "o que voce ta
# vendo?" tambem e foto — a foto responde melhor que
# sim/nao; camera fechada/ocupada confessa curto.
def reconhecer_foto_pedida(texto):
    bruto = str(texto or "").strip()
    t = _sem_acento(bruto).lower().strip()
    # v7.4.3: emoji/pontuacao do Telegram nao quebra o
    # comando ("Tire uma foto 📸" e a frase exata dele).
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|viu)$", "", t)
    if not t or len(t) > 110:
        return None
    if re.search(r"\b(tv|tela|monitor|documento|"
                 r"ontem|antiga|velha)\b", t):
        return None  # nao rouba foto de outra coisa
    padroes = (
        # frase exata dele + variantes com foto;
        # v7.4.2: "Tire um foto" (genero errado) e
        # typos leves tambem sao comando local
        # v7.4.3: "Tire uma foto" (frase exata, ainda
        # caia em cerebro morto) e variantes/typos:
        # tire/tira/tirar foto, com/sem artigo, manda
        # foto, pode tirar, me manda uma foto ai...
        r"^(?:pode |consegue |da pra )?"
        r"(?:tira|tire|tirar|tiar|bate|bata|bater|"
        r"manda|mande|mandar|envia|envie|enviar|"
        r"mostra|mostre|mostrar)(?: me)? "
        r"(?:um |uma |a |o )?"
        r"(?:foto|fotos|fotinha|fto|fotoo|fotto)"
        r"(?: do quarto| da webcam| da camera|"
        r" dai| ai| aqui| pra mim| no telegram|"
        r" pro telegram| minha| de mim)?"
        r"(?: e manda(?: pra mim| no telegram)?)?"
        r"(?: pra (?:eu )?ver.*| pra ver.*)?$",
        r"^(?:me )?(?:manda|mande|envia|envie) "
        r"(?:um |uma |a )?(?:foto|fotinha)"
        r"(?: ai| aqui| pra mim)?$",
        r"^(?:quero|queria) (?:um |uma )?foto"
        r"(?: do quarto| da webcam| ai| aqui)?$",
        r"^(?:uma |um )?foto(?: do quarto| ai| aqui)?$",
        # mostra o quarto / quero ver o quarto
        r"^(?:me )?(?:mostra|mostrar) (?:ai )?"
        r"(?:o quarto|como (?:ta|esta) o quarto)$",
        r"^(?:quero|queria) ver (?:o quarto|ai|"
        r"o que (?:voce|vc) (?:ta|esta) vendo)$",
        # o que voce ta vendo (foto responde melhor)
        r"^(?:me )?(?:mostra|mostrar) o que "
        r"(?:voce|vc) (?:ta|esta) vendo$",
        # v7.5.2 (frases dele): "Me mostre a webcam" /
        # "o que voce esta vendo" caiam em cerebro
        # morto. Webcam/camera = foto do ultimo quadro
        # (previa ativa nao bloqueia, v7.4.8); video/ao
        # vivo continua nos trechos da v7.4.9. Ancorado:
        # conversa sobre webcam nao e roubada.
        r"^(?:me )?(?:mostra|mostre|mostrar|abre|"
        r"abrir|liga|ligar) (?:ai )?(?:a |o )?"
        r"(?:webcam|webcan|web cam|camera|cam)"
        r"(?: do quarto| ai| aqui| agora| pra mim)?$",
        r"^(?:quero|queria|deixa eu|posso) ver "
        r"(?:a |o )?(?:webcam|webcan|web cam|camera|"
        r"cam|quarto)(?: ai| aqui| agora)?$",
        r"^(?:me )?(?:mostra|mostre|mostrar) o que "
        r"(?:voce|vc) (?:ta|esta|tah) vendo"
        r"(?: ai| aqui| agora)?$",
        r"^(?:a )?(?:webcam|webcan|camera)"
        r"(?: ai| aqui| agora)?$",
        r"^o que (?:voce|vc) (?:ta|esta) vendo"
        r"(?: agora| ai)?$",
        r"^(?:voce|vc) (?:ta|esta) vendo o que$",
        r"^o que (?:voce|vc) ve(?: ai| agora)?$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "foto_pedida"}
    return None


def _legenda_foto_pedida_impl(rostos, brilho=None,
                              evidencia_fraca=None):
    """Legenda curta e honesta do que a foto mostra.
    v7.5.7: corpo/rosto fraco = pessoa sem nome;
    quadro vazio em pouca luz NAO vira 'nao vejo
    ninguem' (ele estava deitado na cama, visivel,
    e a legenda negou) — confessa a incerteza."""
    try:
        brilho_f = float(brilho) \
            if brilho is not None else None
    except Exception:
        brilho_f = None
    escuro = brilho_f is not None and brilho_f < 12
    luz_baixa = brilho_f is not None and brilho_f < 45
    if rostos is None:
        # Nao deu pra ler rosto/corpo do quadro:
        # legenda nao inventa quem/ninguem.
        if escuro:
            return ("Tá escuro no quarto, Senhor. "
                    "Não dá pra dizer se tem alguém. "
                    "Foto mesmo assim.")
        if luz_baixa:
            return ("Foto do quarto, Senhor. Tá com "
                    "pouca luz e não consegui ler "
                    "quem tá aí.")
        return "Foto do quarto, Senhor."
    nomes = []
    sem_nome = False
    corpo = False
    movimento = False
    area = ""
    for rosto in rostos or []:
        if isinstance(rosto, dict) and \
                rosto.get("area") in AREAS_QUARTO:
            area = rosto["area"]
            break
    onde = (" " + AREAS_QUARTO[area]) if area else ""
    for rosto in rostos or []:
        if not isinstance(rosto, dict):
            continue
        nome = str(rosto.get("nome") or "").strip()
        # v7.4.1: nome fraco nao entra na legenda
        if nome and rosto.get("confianca") is not None:
            try:
                import rosto as _rosto_leg
                if _rosto_leg.nome_barrado(
                        nome, rosto.get("confianca")):
                    nome = ""
                    rosto = dict(rosto)
                    rosto["rosto"] = True
            except Exception:
                pass
        if rosto.get("reconhecido") and nome:
            if nome not in nomes:
                nomes.append(nome)
        elif rosto.get("corpo") or rosto.get("pessoa"):
            corpo = True
            sem_nome = True
            if rosto.get("movimento"):
                movimento = True
        elif rosto.get("rosto"):
            sem_nome = True
    norm = {_sem_acento(n).lower().strip()
            for n in nomes}
    try:
        import rosto as _rosto_leg2
        com_artigo = _rosto_leg2.nome_com_artigo
    except Exception:
        com_artigo = lambda n: n
    if "carlos" in norm:
        outros = [com_artigo(n) for n in nomes
                  if _sem_acento(n).lower().strip()
                  != "carlos"]
        if sem_nome and not corpo:
            outros.append("mais uma que não reconheci")
        if outros:
            return ("Foto do quarto, Senhor. Tô te "
                    "vendo, e %s também."
                    % " e ".join(outros))
        if corpo:
            return ("Foto do quarto, Senhor. Tô te "
                    "vendo, e tem mais uma pessoa que "
                    "não reconheci.")
        if area:
            return ("Foto do quarto, Senhor. Tô te "
                    "vendo%s." % onde)
        return "Foto do quarto, Senhor. Tô te vendo."
    if nomes:
        quem = " e ".join(com_artigo(n) for n in nomes)
        if sem_nome:
            quem += " e mais uma que não reconheci"
        return ("Foto do quarto, Senhor. Quem vejo é "
                "%s." % quem)
    if corpo or sem_nome:
        # Pessoa presente, rosto fraco/ausente:
        # nunca nome inventado, nunca "ninguem".
        # v7.5.8: diz ONDE viu (area ensinada).
        # v7.6.1: movimento confirmado diz movimento.
        if movimento:
            return ("Vejo movimento de uma pessoa%s, "
                    "Senhor. Não reconheci o rosto."
                    % onde)
        if area:
            return ("Vejo uma pessoa%s, Senhor. "
                    "Não reconheci o rosto." % onde)
        return ("Foto do quarto, Senhor. Vejo uma "
                "pessoa, mas não reconheci o rosto.")
    # v7.5.9: sinal fraco presente mas sem confirmar
    # nao nega a pessoa: confessa onde pode ter gente.
    fraco = evidencia_fraca or {}
    # v7.6.1: movimento confirmado na evidencia (foto
    # releu o quadro) manda na legenda, mesmo sem
    # corpo/rosto na lista — nunca "ninguem".
    if fraco.get("movimento_confirmado"):
        onde_mov = ""
        area_mov = fraco.get("movimento_area") or \
            fraco.get("area")
        if area_mov in AREAS_QUARTO:
            onde_mov = " " + AREAS_QUARTO[area_mov]
        return ("Vejo movimento de uma pessoa%s, "
                "Senhor. Não reconheci o rosto."
                % onde_mov)
    if fraco.get("movimento_fraco") or \
            fraco.get("movimento"):
        onde_fraco2 = ""
        area_f2 = fraco.get("movimento_area") or \
            fraco.get("area")
        if area_f2 in AREAS_QUARTO:
            onde_fraco2 = " " + AREAS_QUARTO[area_f2]
        return ("Foto do quarto, Senhor. Vejo um "
                "movimento fraco%s — pode ter "
                "alguém que eu não confirmei."
                % onde_fraco2)
    # v7.6.2 maos levantadas paradas: silhueta
    # confessada, sem negar e sem inventar pessoa.
    if fraco.get("silhueta_levantada"):
        onde_lev = ""
        area_lev = fraco.get("levantado_area") or \
            fraco.get("area")
        if area_lev in AREAS_QUARTO:
            onde_lev = " " + AREAS_QUARTO[area_lev]
        return ("Foto do quarto, Senhor. Vejo uma "
                "silhueta levantada%s — pode ter "
                "alguém que eu não confirmei."
                % onde_lev)
    # v7.6.2 movimento pequeno (mosca/dedo): nota,
    # mas nao chama de pessoa; em luz baixa tambem
    # nao nega pessoa quieta.
    if fraco.get("movimento_pequeno") or \
            fraco.get("movimento_pequeno_recente"):
        if luz_baixa or escuro:
            return ("Foto do quarto, Senhor. Vi um "
                    "movimento pequeno e tá com pouca "
                    "luz — não confirmo pessoa.")
        return ("Foto do quarto, Senhor. Não vejo "
                "ninguém — só um movimento pequeno.")
    if fraco.get("fraco") or \
            fraco.get("movimento_incerto"):
        onde_fraco = ""
        if fraco.get("area") in AREAS_QUARTO:
            onde_fraco = " " + AREAS_QUARTO[fraco["area"]]
        return ("Foto do quarto, Senhor. Tá com pouca "
                "luz — pode ter alguém%s que eu não "
                "confirmei." % onde_fraco)
    if escuro:
        return ("Tá escuro no quarto, Senhor. Não dá "
                "pra dizer se tem alguém. Foto mesmo "
                "assim.")
    if luz_baixa:
        return ("Foto do quarto, Senhor. Tá com pouca "
                "luz e não reconheci ninguém — pode "
                "ter alguém que eu não vi.")
    return ("Foto do quarto, Senhor. Não vejo ninguém "
            "no quadro agora.")


def legenda_foto_pedida(rostos, brilho=None,
                        evidencia_fraca=None):
    """Legenda honesta curta, com o tratamento
    pedido no vocativo ("Senhor", v7.4.2)."""
    texto = _legenda_foto_pedida_impl(
        rostos, brilho, evidencia_fraca=evidencia_fraca)
    try:
        import identidade as _identidade
        return _identidade.aplicar_tratamento_texto(texto)
    except Exception:
        return texto


def reconhecer_olhos_interruptor(texto):
    """'Abre o olho' (frase exata dele, Telegram
    19:57) e variantes/typos -> {'tipo':
    'olhos_interruptor','abertos':bool} ou None.
    Singular/plural, liga/acorda/ativa; fechar idem.
    'olhos da tela' nao entra (outro dono); conversa
    comum ('abre o olho pra nao cair') nao e roubada
    (frase ancorada)."""
    t = _sem_acento(texto).lower().strip()
    t = re.sub(r"[!?.…,]+$", "", t).strip()
    t = re.sub(r"\s+", " ", t.replace(",", " "))
    t = re.sub(r"^(?:ei |oi )?(?:ultron)[ ]+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|agora|ai|viu)$",
               "", t)
    if not t or len(t) > 50 or "tela" in t:
        return None
    olho = r"(?:olho|olhos|olhu|olios|olio|olhoos)"
    # v7.5.3: possessivo tambem ('abre seus olhos')
    dono = r"(?:o |os |a |as |seus |teus |seu |teu )?"
    if re.match(
            r"^(?:abre|abri|abrir|abra|liga|ligar|"
            r"ligue|acorda|acordar|ativa|ativar|"
            r"religa|religar) " + dono
            + olho + r"$", t):
        return {"tipo": "olhos_interruptor",
                "abertos": True}
    if re.match(
            r"^(?:fecha|fechar|feche|desliga|"
            r"desligar|desligue) " + dono
            + olho + r"$", t):
        return {"tipo": "olhos_interruptor",
                "abertos": False}
    return None


def executar_foto_pedida(pasta=None, agora=None,
                         capturar=None, enviar_foto=None,
                         olhos_info=None):
    """Captura a foto pedida e (se enviar_foto) manda
    pro Telegram pareado. Fontes injetaveis pros testes
    (webcam/Telegram falsos). Nunca finge foto: olhos
    fechados/camera ocupada/sem camera = confessa
    curto, sem arquivo. Devolve dict com ok/caminho/
    legenda/texto (Conversa)/enviado/erro."""
    agora = agora or datetime.now()
    if olhos_info is None and capturar is None:
        try:
            import modo_vivo as _mv_foto
            olhos_info = _mv_foto.obter_modo_vivo(
            ).estado_olhos()
        except Exception:
            olhos_info = None
    if isinstance(olhos_info, dict) and \
            olhos_info.get("abertos") is False:
        motivo = str(olhos_info.get("motivo") or "")
        # v7.4.8: camera cedida pra previa/vigia/
        # gravacao ou quadro fresco em memoria NAO
        # barra a foto — ela sai do quadro de quem
        # captura. So dormindo/fechado por ordem dele
        # (e sem quadro) barra aqui.
        capturando = bool(
            olhos_info.get("cedida_para")
            or olhos_info.get("quadro_fresco"))
        dormindo = bool(olhos_info.get("dormindo")) \
            or "dormindo" in motivo \
            or "fechou" in motivo
        if not (capturando and not dormindo):
            if "fechou" in motivo or "fechados" in motivo \
                    or dormindo:
                texto = ("Olhos fechados, Senhor. Não "
                         "tiro foto assim — diz 'abre "
                         "os olhos'.")
            elif motivo:
                texto = ("Não consigo fotografar agora, "
                         "Senhor: %s." % motivo)
            else:
                texto = ("Não consigo fotografar agora, "
                         "Senhor. Olhos não estão "
                         "abertos.")
            return {"ok": False, "caminho": "",
                    "legenda": "", "texto": texto,
                    "enviado": False,
                    "erro": "olhos_fechados"}
        # capturando: segue pra captura do ultimo quadro
    if capturar is None:
        def capturar():
            import modo_vivo as _mv_cap
            return _mv_cap.obter_modo_vivo(
            ).olhos().capturar_foto_pedida(
                salvar=lambda quadro:
                salvar_foto_pedida(quadro, pasta=pasta,
                                   agora=agora))
    try:
        resultado = capturar() or {}
    except Exception:
        resultado = {"erro": "sem_camera"}
    if isinstance(resultado, str):
        resultado = {"caminho": resultado}
    caminho = str(resultado.get("caminho") or "")
    erro = str(resultado.get("erro") or "")
    if not caminho:
        if erro in ("camera_ocupada", "sem_quadro"):
            # v7.4.8: previa/vigia/gravacao capturando
            # nao e mais motivo de falha (foto sai do
            # quadro deles); isto so acontece sem
            # quadro nenhum em memoria.
            texto = ("Não consegui foto agora, Senhor: "
                     "sem quadro da câmera. Não fingi "
                     "foto nenhuma.")
        elif erro == "olhos_fechados":
            texto = ("Olhos fechados, Senhor. Não tiro "
                     "foto assim — diz 'abre os olhos'.")
        else:
            texto = ("Não consegui foto agora, Senhor: "
                     "sem câmera acessível. Não fingi "
                     "foto nenhuma.")
        return {"ok": False, "caminho": "", "legenda": "",
                "texto": texto, "enviado": False,
                "erro": erro or "sem_camera"}
    legenda = legenda_foto_pedida(
        resultado.get("rostos"),
        brilho=resultado.get("brilho"),
        evidencia_fraca=resultado.get(
            "evidencia_fraca"))
    # v7.5.8: foto + legenda guardadas juntas pra
    # 'manda a foto pro correio' postar os dois.
    registrar_ultima_foto(caminho, legenda,
                          pasta=pasta, agora=agora)
    enviado = False
    if enviar_foto is not None:
        try:
            retorno = enviar_foto(caminho, legenda)
            enviado = retorno is True or \
                retorno == "enviado"
        except Exception:
            enviado = False
    curto = os.path.join(
        os.path.basename(os.path.dirname(caminho)),
        os.path.basename(caminho))
    if enviar_foto is not None and not enviado:
        texto = ("%s Tirei a foto, mas não consegui "
                 "mandar pro Telegram. Salvei em %s."
                 % (legenda, curto))
    elif enviado:
        texto = "%s Mandei pro seu Telegram." % legenda
    else:
        texto = "%s Salvei em %s." % (legenda, curto)
    return {"ok": True, "caminho": caminho,
            "legenda": legenda, "texto": texto,
            "enviado": bool(enviado), "erro": ""}



# --------------------------------- movimento de pessoa (v7.6.1) --
# "Faz ele detectar movimento" (Senhor): pergunta
# sobre movimento e comando LOCAL do estado real dos
# olhos, sem cerebro. Ancorado: conversa comum
# ("movimento do carro", "faz um movimento", "o
# ventilador ta se mexendo") nao e roubada.
_MOV_TXT = r"(?:movimento|movimemto|movimentu|movimneto)"
_ALGUEM_TXT = r"(?:alguem|alguen|algum|gente|pessoa)"
_MEXENDO_TXT = r"(?:se mexendo|mexendo|se mexeno|mexeno)"


def reconhecer_movimento_pessoa(texto):
    """{'tipo':'movimento_pessoa'} ou None."""
    t = _sem_acento(texto).lower().strip()
    t = re.sub(r"[!?.…,]+$", "", t).strip()
    t = re.sub(r"\s+", " ", t.replace(",", " "))
    t = re.sub(r"^(?:ei |oi )?ultron[, ]+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    t = re.sub(r"\s+(?:por favor|pfv|agora|viu)$", "", t)
    if not t or len(t) > 70:
        return None
    if re.search(r"\b(carro|onibus|rua|transito|"
                 r"ventilador|cortina|tv|filme|jogo|"
                 r"camera tremendo|faz|fazer|faca)\b", t):
        return None
    padroes = (
        r"^(?:tem|ha|teve|ta tendo|esta tendo) "
        r"(?:algum )?" + _MOV_TXT +
        r"(?: ai| aqui| no quarto| na cama| na porta|"
        r" no pc| na mesa| na janela)?$",
        r"^(?:detectou|detetou|viu|ve|ta vendo|"
        r"esta vendo|percebeu) (?:algum )?" + _MOV_TXT +
        r"(?: ai| aqui| no quarto| na cama)?$",
        r"^" + _MOV_TXT + r" (?:ai|aqui|no quarto)$",
        r"^(?:ta|esta|tah) " + _MEXENDO_TXT + r" " +
        _ALGUEM_TXT + r"(?: ai| aqui| no quarto|"
        r" na cama)?$",
        r"^" + _ALGUEM_TXT + r" (?:ta|esta) " +
        _MEXENDO_TXT + r"(?: ai| aqui| no quarto|"
        r" na cama)?$",
        r"^(?:tem|ha) " + _ALGUEM_TXT + r" " +
        _MEXENDO_TXT + r"(?: ai| aqui| no quarto|"
        r" na cama)?$",
        r"^" + _ALGUEM_TXT + r" " + _MEXENDO_TXT +
        r"(?: ai| aqui)?$",
        r"^(?:alguem|gente) se mexeu(?: ai| aqui|"
        r" no quarto)?$",
        r"^(?:viu|detectou) " + _ALGUEM_TXT +
        r" " + _MEXENDO_TXT + r"$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "movimento_pessoa"}
    return None


def texto_movimento(pasta=None, olhos=None, agora=None,
                    detector=None, pedido=None):
    """Estado real do movimento, curto e honesto:
    movimento confirmado / fraco-incerto / sem
    movimento / pouca luz / olhos fechados. Nome
    nunca sai daqui."""
    agora = agora or datetime.now()
    det = detector or obter_detector(pasta)
    estado = det.estado_atual(agora)
    abertos = estado.get("olhos_abertos")
    motivo = estado.get("olhos_motivo") or ""
    mov = dict(estado.get("movimento") or {})
    brilho = estado.get("brilho")
    ultima = estado.get("ultima_leitura_ha_s")
    if isinstance(olhos, dict) and olhos:
        if olhos.get("abertos") is not None:
            abertos = bool(olhos.get("abertos"))
        motivo = str(olhos.get("motivo") or motivo)
        if isinstance(olhos.get("movimento"), dict) \
                and olhos["movimento"]:
            mov = dict(olhos["movimento"])
            if mov.get("brilho") is not None:
                brilho = mov.get("brilho")
            if mov.get("idade_s") is not None:
                ultima = mov.get("idade_s")
    if abertos is False:
        if "dormindo" in motivo or "fechou" in motivo \
                or not motivo:
            return ("Olhos fechados, Senhor. Não "
                    "consigo ver movimento assim.")
        return ("Não consigo ver movimento agora, "
                "Senhor: %s." % motivo)
    if ultima is None or float(ultima) > 45:
        return ("Sem leitura fresca dos olhos, "
                "Senhor. Não consigo dizer do "
                "movimento agora.")
    area = mov.get("area") or mov.get("movimento_area") \
        or estado.get("area_agora") or ""
    onde = (" " + AREAS_QUARTO[area]
            if area in AREAS_QUARTO else "")
    confirmado = bool(mov.get("confirmado")
                      or mov.get("movimento_confirmado"))
    agora_mov = bool(mov.get("agora")
                     or mov.get("movimento"))
    fraco = bool(mov.get("fraco")
                 or mov.get("movimento_fraco"))
    incerto = bool(mov.get("incerto")
                   or mov.get("movimento_incerto"))
    if confirmado and (agora_mov or mov.get("presente")):
        return ("Vejo movimento de uma pessoa%s, "
                "Senhor. Não reconheci o rosto." % onde)
    if confirmado:
        return ("Vi movimento de uma pessoa%s há "
                "pouco, Senhor. Agora tá quieto."
                % onde)
    if fraco or agora_mov:
        return ("Vejo um movimento fraco%s, Senhor — "
                "pode ter alguém que eu não "
                "confirmei." % onde)
    if mov.get("levantado") or \
            mov.get("silhueta_levantada"):
        onde_lev = onde
        area_lev = mov.get("levantado_area")
        if area_lev in AREAS_QUARTO:
            onde_lev = " " + AREAS_QUARTO[area_lev]
        return ("Vejo uma silhueta levantada%s, "
                "Senhor — pode ter alguém quieto que "
                "eu não confirmei." % onde_lev)
    if mov.get("pequeno") or \
            mov.get("movimento_pequeno") or \
            mov.get("pequeno_recente") or \
            mov.get("movimento_pequeno_recente"):
        return ("Vejo um movimento pequeno aí, "
                "Senhor — não parece pessoa.")
    if mov.get("motivo") in ("flicker_local",
                             "mudanca_global"):
        return ("Vi mudança de luz aí, Senhor — "
                "não é movimento de pessoa.")
    if brilho is not None and float(brilho) < 12:
        return ("Tá escuro, Senhor. Não dá pra dizer "
                "se tem movimento.")
    if incerto or (brilho is not None
                   and float(brilho) < 45):
        return ("Tá com pouca luz, Senhor. Não vi "
                "movimento confirmado — pode ter "
                "alguém quieto que eu não vi.")
    return "Não vejo movimento agora, Senhor."


# --------------------------------- contagem de pessoas (v7.4.1) --
# Print Telegram 19:42: "Tem duas pessoas no quarto?"
# caiu no cerebro morto. Contar e comando LOCAL do
# estado real dos olhos. So pergunta sobre quarto/
# quadro/ai/aqui/com ele: conversa comum ("duas
# pessoas me ligaram hoje", "quantas pessoas cabem no
# carro?") nao e roubada (frase ancorada + local).
_NUMEROS_TXT = {
    "um": 1, "uma": 1, "dois": 2, "duas": 2,
    "tres": 3, "quatro": 4, "cinco": 5, "seis": 6,
    "sete": 7, "oito": 8, "nove": 9, "dez": 10,
}
_NUM_TXT = r"(?:um|uma|dois|duas|tres|quatro|cinco|" \
           r"seis|sete|oito|nove|dez|\d+)"
_PESSOAS_TXT = r"(?:pessoas|pesoas|pesssoas|pessoa|gente)"
_ROSTOS_TXT = r"(?:rostos|rosto)"
_LOCAL_TXT = r"(?:no (?:quarto|quato|quadro)|nesse " \
             r"(?:quarto|quadro)|ai|aqui|comigo|na " \
             r"(?:camera|webcam)|na frente da camera)"


def _numero_do_texto(trecho):
    trecho = str(trecho or "").strip()
    if trecho.isdigit():
        return int(trecho)
    return _NUMEROS_TXT.get(trecho)


def reconhecer_contagem_pessoas(texto):
    """{'tipo':'contagem_pessoas','esperado':int|None,
    'pergunta':'numero'|'quantas'|'mais_alguem'|
    'so_eu'|'alguem_comigo','alvo':'pessoas'|'rostos'}
    ou None."""
    t = _sem_acento(texto).lower().strip()
    t = re.sub(r"[!?.…,]+$", "", t).strip()
    t = re.sub(r"\s+", " ", t.replace(",", " "))
    t = re.sub(r"^(?:ei |oi )?ultron[, ]+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    t = re.sub(r"\s+(?:agora|nesse momento|mesmo)$", "", t)
    if not t or len(t) > 80:
        return None
    # conversa comum com gente/pessoas: nunca comando
    if re.search(r"\b(ligaram|ligou|cabem|cabe|moram|"
                 r"trabalham|vieram|foram|carro|onibus|"
                 r"escola|festa|reuniao|tv|ontem)\b", t):
        return None
    # "tem duas pessoas no quarto" (frase exata dele)
    m = re.match(
        r"^(?:tem|ha|existe) (" + _NUM_TXT + r") "
        + _PESSOAS_TXT + r"(?: " + _LOCAL_TXT + r")?$", t)
    if m:
        return {"tipo": "contagem_pessoas",
                "esperado": _numero_do_texto(m.group(1)),
                "pergunta": "numero", "alvo": "pessoas"}
    m = re.match(
        r"^(" + _NUM_TXT + r") " + _PESSOAS_TXT +
        r" " + _LOCAL_TXT + r"$", t)
    if m:
        return {"tipo": "contagem_pessoas",
                "esperado": _numero_do_texto(m.group(1)),
                "pergunta": "numero", "alvo": "pessoas"}
    # quantas pessoas / quantos rostos
    if re.match(
            r"^(?:tem |ha )?(?:quantas|quntas|quantaz) "
            + _PESSOAS_TXT +
            r"(?: (?:tem|ta|estao|esta))?"
            r"(?: " + _LOCAL_TXT + r")?$", t) or \
            re.match(
            r"^(?:quantas|quntas) " + _PESSOAS_TXT +
            r" (?:voce|vc) (?:ve|ta vendo|esta vendo)"
            r"(?: " + _LOCAL_TXT + r")?$", t) or \
            re.match(
            r"^quantos (?:tem|estao|ta) (?:"
            + _LOCAL_TXT + r")$", t) or \
            re.match(
            r"^somos quantos(?: " + _LOCAL_TXT + r")?$",
            t) or \
            re.match(
            r"^quantos somos(?: " + _LOCAL_TXT + r")?$",
            t):
        return {"tipo": "contagem_pessoas",
                "esperado": None, "pergunta": "quantas",
                "alvo": "pessoas"}
    if re.match(
            r"^(?:tem )?(?:quantos|quntos) " + _ROSTOS_TXT +
            r"(?: (?:voce|vc) (?:ve|ta vendo|esta "
            r"vendo)| tem)?(?: " + _LOCAL_TXT + r")?$", t):
        return {"tipo": "contagem_pessoas",
                "esperado": None, "pergunta": "quantas",
                "alvo": "rostos"}
    # conta as pessoas / conta ai quantas tem
    if re.match(
            r"^conta(?: ai)? (?:as |quantas )?"
            + _PESSOAS_TXT +
            r"(?: tem)?(?: " + _LOCAL_TXT + r")?$", t) or \
            re.match(
            r"^conta (?:os |quantos )?" + _ROSTOS_TXT +
            r"(?: " + _LOCAL_TXT + r")?$", t):
        alvo = "rostos" if re.search(
            r"\brostos?\b", t) else "pessoas"
        return {"tipo": "contagem_pessoas",
                "esperado": None, "pergunta": "quantas",
                "alvo": alvo}
    # tem mais alguem / outra pessoa ai?
    if re.match(
            r"^tem mais (?:alguem|alguen|gente|uma pessoa)"
            r"(?: " + _LOCAL_TXT + r")?$", t) or \
            re.match(
            r"^tem outra pessoa(?: " + _LOCAL_TXT +
            r")?$", t):
        return {"tipo": "contagem_pessoas",
                "esperado": None,
                "pergunta": "mais_alguem",
                "alvo": "pessoas"}
    # so tem eu / to sozinho aqui?
    if re.match(
            r"^(?:so )?tem (?:so )?eu"
            r"(?: " + _LOCAL_TXT + r")?$", t) or \
            re.match(
            r"^sou so eu(?: " + _LOCAL_TXT + r")?$", t) or \
            re.match(
            r"^(?:to|tou|estou|esto) sozinho"
            r"(?: " + _LOCAL_TXT + r")$", t):
        return {"tipo": "contagem_pessoas",
                "esperado": 1, "pergunta": "so_eu",
                "alvo": "pessoas"}
    # tem alguem comigo?
    if re.match(
            r"^tem alguem comigo"
            r"(?: no (?:quarto|quato))?$", t) or \
            re.match(r"^alguem comigo(?: ai| aqui)?$", t):
        return {"tipo": "contagem_pessoas",
                "esperado": None,
                "pergunta": "alguem_comigo",
                "alvo": "pessoas"}
    return None


_PALAVRA_NUMERO = {
    1: "Uma", 2: "Duas", 3: "Três", 4: "Quatro",
    5: "Cinco", 6: "Seis", 7: "Sete", 8: "Oito",
    9: "Nove", 10: "Dez",
}


def _quem_na_conta(nomes, sem_nome):
    """'voce e Yasmin e mais uma que nao reconheci'."""
    partes = []
    for nome in nomes:
        if _sem_acento(nome).lower().strip() == "carlos":
            partes.append("você")
        else:
            try:
                import rosto as _rosto_art
                partes.append(
                    _rosto_art.nome_com_artigo(nome))
            except Exception:
                partes.append(nome)
    if sem_nome == 1:
        partes.append("mais uma que não reconheci"
                      if partes else
                      "uma que não reconheci")
    elif sem_nome > 1:
        partes.append("%d que não reconheci" % sem_nome)
    if len(partes) <= 1:
        return partes[0] if partes else ""
    return ", ".join(partes[:-1]) + " e " + partes[-1]


def texto_contagem(pasta=None, olhos=None, agora=None,
                   detector=None, pedido=None):
    """Resposta curta e honesta da contagem, do estado
    real dos olhos. Nunca inventa pessoa nem nome:
    nome so reconhecido com certeza alta (detector ja
    rebaixa fraco pra sem nome); olhos fechados/
    dormindo/escuro/sem leitura fresca confessam."""
    pedido = pedido or {}
    agora = agora or datetime.now()
    det = detector or obter_detector(pasta)
    estado = det.estado_atual(agora)
    abertos = estado.get("olhos_abertos")
    motivo = estado.get("olhos_motivo") or ""
    if isinstance(olhos, dict) and olhos:
        if olhos.get("abertos") is not None:
            abertos = bool(olhos.get("abertos"))
        motivo = str(olhos.get("motivo") or motivo)
    if abertos is False:
        if (isinstance(olhos, dict)
                and olhos.get("pausados_pressao")) \
                or "governador" in motivo:
            return ("Olhos pausados pelo PC pesado, "
                    "Carlos. Religando agora.")
        if "fechou" in motivo or "fechados" in motivo                 or not motivo:
            return ("Olhos fechados, Senhor. Não "
                    "consigo contar. Diz 'abre os "
                    "olhos'.")
        return ("Não consigo contar agora, Senhor: %s."
                % motivo)
    ultima = estado.get("ultima_leitura_ha_s")
    if ultima is None or ultima > 45:
        return ("Sem leitura fresca dos olhos, Senhor. "
                "Não consigo contar agora.")
    brilho = estado.get("brilho")
    conta = estado.get("contagem") or {}
    total = int(conta.get("total") or 0)
    nomes = []
    for nome in conta.get("nomes") or []:
        if nome not in nomes:
            nomes.append(nome)
    sem_nome = int(conta.get("sem_nome") or 0)
    corpos = int(conta.get("corpos") or 0)
    # duplicata de deteccao do mesmo nome: o resto
    # conta como sem nome, sem inventar outro nome
    resto = total - len(nomes) - sem_nome
    if resto > 0:
        sem_nome += resto
    if conta.get("parcial"):
        if nomes:
            return ("Câmera com a prévia, Senhor. Só "
                    "sei de %s aí — não consigo contar "
                    "todo mundo."
                    % _quem_na_conta(nomes, 0))
        return ("Câmera com a prévia, Senhor. Não "
                "consigo contar todo mundo agora.")
    esperado = pedido.get("esperado")
    pergunta = pedido.get("pergunta") or "quantas"
    carlos_na_conta = any(
        _sem_acento(n).lower().strip() == "carlos"
        for n in nomes)
    prefixo = ""
    if pergunta == "numero" and esperado is not None:
        prefixo = "Sim, Senhor. " if total == esperado \
            else "Não, Senhor. "
    elif pergunta == "so_eu":
        if total == 1 and carlos_na_conta:
            prefixo = "Sim, Senhor. "
        elif total != 1 or sem_nome:
            prefixo = "Não, Senhor. " if total != 1 \
                else ""
    elif pergunta in ("mais_alguem", "alguem_comigo"):
        if total >= 2:
            prefixo = "Sim, Senhor. "
        elif total <= 1 and carlos_na_conta:
            prefixo = "Não, Senhor. "
        elif total == 0:
            prefixo = "Não, Senhor. "
    if pedido.get("alvo") == "rostos":
        rostos = int(conta.get("rostos") or 0)
        if rostos == 0 and corpos:
            return (prefixo + "Nenhum rosto, Senhor. "
                    "Tem corpo sem rosto visível, mas "
                    "não reconheci quem é.")
        if rostos == 0:
            return (prefixo + "Nenhum rosto no quadro "
                    "agora, Senhor.")
        palavra = {1: "Um", 2: "Dois"}.get(
            rostos, _PALAVRA_NUMERO.get(
                rostos, str(rostos)))
        texto = ("%s%s %s, Senhor: %s."
                 % (prefixo, palavra,
                    "rosto" if rostos == 1 else "rostos",
                    _quem_na_conta(nomes, sem_nome
                                   - corpos)))
        if corpos:
            texto += (" E corpo sem rosto visível, "
                      "sem nome.")
        return texto
    if total == 0:
        # v7.5.7: pouca luz nao prova quarto vazio
        # (deitado/coberto some da deteccao).
        if brilho is not None and float(brilho) < 12:
            return ("Tá escuro, Senhor. Não dá pra "
                    "contar quantas pessoas tem.")
        if brilho is not None and float(brilho) < 45:
            return ("Tá com pouca luz, Senhor. Não "
                    "reconheci ninguém — pode ter "
                    "alguém que eu não vi.")
        try:
            if det.dormindo():
                return ("Tá escuro, Senhor. Não dá "
                        "pra contar quantas pessoas "
                        "tem.")
        except Exception:
            pass
        return prefixo + ("Ninguém no quadro agora."
                          if prefixo else
                          "Ninguém no quadro agora, "
                          "Carlos.")
    if total == 1 and carlos_na_conta and not sem_nome:
        return prefixo + ("Só você no quarto."
                          if prefixo else
                          "Só você no quarto, Senhor.")
    if total == 1 and sem_nome and not nomes:
        if corpos:
            return (prefixo + "Uma pessoa, Senhor, mas "
                    "não reconheci quem é (corpo, sem "
                    "rosto visível).")
        return (prefixo + "Uma pessoa, Senhor, mas "
                "não reconheci quem é.")
    palavra = _PALAVRA_NUMERO.get(total, str(total))
    texto = ("%s%s %s%s: %s."
             % (prefixo, palavra,
                "pessoa" if total == 1 else "pessoas",
                "" if prefixo else ", Senhor",
                _quem_na_conta(nomes, sem_nome)))
    if corpos and sem_nome:
        texto += " Tem corpo sem rosto visível."
    return texto


def registrar_correcao_rosto_presenca(pasta=None,
                                      agora=None):
    """v7.4.1: correcao do rotulo limpa presenca e
    contagem ja (outra pessoa nao fica 'Carlos
    presente'), sem inventar saida dele."""
    det = obter_detector(pasta)
    trocou = det.corrigir_nome_agora("Carlos")
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        pessoas = cfg.setdefault("pessoas", {})
        estado = dict(pessoas.get("Carlos") or {})
        if estado.get("presente"):
            estado["presente"] = False
            estado["ausencia_registrada"] = False
            estado["saida_confiante"] = False
            estado["ausente_desde"] = 0
            pessoas["Carlos"] = estado
            cfg["pessoas"] = pessoas
            salvar_config(cfg, pasta)
    return trocou


# ---------------------------------------------------- comandos --
def reconhecer(texto):
    t = _sem_acento(texto).lower().strip(" .!?")
    if not t:
        return None
    # "liga a luz do quarto" e luz (casa_ha), nao
    # aviso de presenca (v7.5.2).
    if not re.search(r"\b(luz|luzes|lampada|tv|televisao|roku)\b", t) and \
            re.search(r"\b(desliga|desligar|para de avisar|"
                      r"silencia)\b.*\b(me vendo|entrar e sair|"
                      r"entrou|saiu|quarto|presenca)\b", t):
        return {"tipo": "quarto_avisos", "ligado": False}
    if not re.search(r"\b(luz|luzes|lampada|tv|televisao|roku)\b", t) and \
            re.search(r"\b(liga|ligar|ativa|ativar|avisa|"
                      r"avisar)\b.*\b(me vendo|entrar e sair|"
                      r"entrou|saiu|quarto)\b", t):
        return {"tipo": "quarto_avisos", "ligado": True}
    # Pergunta de presenca (v7.3.8, Telegram e Conversa):
    # "Estou no quarto?" / "to no quarto?" / "to aqui?" /
    # "tem alguem no quarto?" / "a yasmin ta ai?" — local,
    # sim/nao do estado real, nunca cerebro.
    pergunta = str(texto or "").strip().endswith("?")
    # v7.19.9 mao/tatuagem/parcial: registrar/testar/
    # saber, local e sem roubar conversa comum.
    try:
        import identidade_parcial as _ip_cmd_rec
        pedido_parcial = \
            _ip_cmd_rec.reconhecer_comando(texto)
    except Exception:
        pedido_parcial = None
    if pedido_parcial:
        return pedido_parcial
    # v7.19.4 teste pedido: rearma a foto de
    # confirmacao mesmo com episodio aberto/silencio.
    if re.search(r"\b(testa|testar|tenta|tentar)\b", t) \
            and re.search(
                r"\b(de costas|de mascara|mascara|"
                r"sou eu|me reconhecer|"
                r"reconhecer eu|se sou eu)\b", t) and \
            not re.search(r"\bnao\b", t):
        return {"tipo": "teste_identidade"}
    if re.search(r"\b(de costas|de mascara|mascara|"
                 r"sem (o )?rosto|corpo|"
                 r"jeito de andar|andar)\b", t) and \
            re.search(r"\b(reconhece|sabe|aprendeu|"
                      r"aprendendo|identifica)\b", t):
        return {"tipo": "identidade_corpo"}
    if re.search(r"\b(yasmin|iasmin|yasmim)\b.*"
                 r"\b(ta|esta|tava|chegou)\b.*"
                 r"\b(ai|aqui|quarto|casa)\b", t) or \
            re.match(r"^(a )?(yasmin|iasmin) (ta|esta) "
                     r"(ai|aqui)$", t):
        return {"tipo": "olhos_estado", "alvo": "yasmin"}
    if re.search(r"\btem\s+(alguem|gente|pessoa)\b.*"
                 r"\b(quarto|ai|aqui)\b", t) or \
            re.search(r"\bquem\s+(ta|esta)\s+"
                      r"(no\s+quarto|ai|aqui)\b", t) or \
            re.search(r"\bquem\s+(voce\s+)?(ta|esta)\s+"
                      r"vendo\b", t):
        return {"tipo": "olhos_estado", "alvo": "alguem"}
    # v7.3.9: "to no quarto" SEM "?" e afirmacao
    # (correcao local), nao pergunta — so com "?" aqui.
    if (pergunta and re.match(
            r"^(eu )?(to|tou|estou|esto|tava|estava) "
            r"(no quarto|ai|aqui)( sim)?$", t)) or \
            (pergunta and re.match(
                r"^(eu )?(to|estou) aqui$", t)) or \
            re.search(r"\b(voce|vc|tu)?\s*(ta|esta)\s+"
                      r"me\s+vendo\b", t) or \
            re.search(r"\b(consegue|pode)\s+me\s+ver\b",
                      t) or \
            re.search(r"\b(seus\s+)?olhos\s+(tao|estao|"
                      r"ta|esta)\s+(abertos|fechados|"
                      r"ligados|desligados)\b", t):
        return {"tipo": "olhos_estado", "alvo": "carlos"}
    if re.search(r"\b(avisa|avisar|aviso)\b.*\b(telegram)\b"
                 r".*\b(entrar|sair|chegar|entrada|saida)\b",
                 t) or re.search(
            r"\b(liga|ligar|religa|religar|ativa|ativar)\b.*\b(aviso|"
            r"avisos)\b.*\b(entrada|saida|olhos|camera|"
            r"webcam)\b", t):
        return {"tipo": "olhos_avisos", "ligado": True}
    if re.search(r"\b(desliga|desligar|para de avisar|"
                 r"silencia)\b.*\b(entrada|saida|olhos|"
                 r"camera|webcam|quem entra)\b", t):
        return {"tipo": "olhos_avisos", "ligado": False}
    if re.search(r"\b(sono|dormir|acordar|acordo|durmo)\b",
                 t) and re.search(
            r"\b(meu|costumo|que horas|aprende|aprendendo|"
            r"padrao|horario)\b", t):
        return {"tipo": "sono"}
    if re.search(r"\b(avisos? de entrada|quem entrou|"
                 r"quem saiu)\b", t) and \
            re.search(r"\b(ta ligado|esta ligado|status|"
                      r"como ta)\b", t):
        return {"tipo": "olhos_avisos_status"}
    return None


def registrar_teste_identidade(pasta=None, agora=None):
    """Janela de 2 min pra foto de confirmacao
    sustentada, mesmo com silencio/episodio aberto."""
    agora = agora or datetime.now()
    agora_ts = agora.timestamp() \
        if hasattr(agora, "timestamp") else float(agora)
    with _CONFIG_LOCK:
        cfg = carregar_config(pasta)
        cfg["teste_identidade_ate"] = agora_ts + 120
        salvar_config(cfg, pasta)
    return {"ate": agora_ts + 120}


def executar_comando(pedido, pasta=None, olhos=None,
                     agora=None):
    if pedido.get("tipo") == "ensino_area":
        estado_area = registrar_ensino_area(
            pedido.get("area"), pasta=pasta,
            agora=agora)
        return texto_ensino_area(estado_area), {
            "tipo": "ensino_area",
            "area": pedido.get("area"),
            "estado_area": estado_area}
    if pedido.get("tipo") == "areas_conhecidas":
        return texto_areas_conhecidas(pasta=pasta), {
            "tipo": "areas_conhecidas"}
    if pedido.get("tipo") == "presenca_cama":
        estado_cama = registrar_presenca_cama(
            pasta=pasta, agora=agora)
        return texto_presenca_cama(estado_cama), {
            "tipo": "presenca_cama", "nome": "Carlos",
            "dono": True, "estado_cama": estado_cama}
    if pedido.get("tipo") == "confirmacao_identidade":
        texto_conf, estado_conf = \
            responder_confirmacao_identidade(
                bool(pedido.get("confirmou")),
                pasta=pasta, agora=agora,
                classificacao=pedido.get("classificacao"),
                nome=pedido.get("nome"),
                comodo=pedido.get("comodo"),
                episodio_id=pedido.get("episodio_id"))
        return texto_conf, {
            "tipo": "confirmacao_identidade",
            "confirmou": bool(pedido.get("confirmou")),
            "classificacao": pedido.get("classificacao"),
            "comodo": pedido.get("comodo"),
            "nome": pedido.get("nome"),
            "estado_confirmacao": estado_conf}
    if pedido.get("tipo") in ("identificacao",
                              "sou_eu"):
        nome = pedido.get("nome") or "Carlos"
        estado_ident = registrar_identificacao(
            nome, pasta=pasta, agora=agora,
            contexto_resposta=bool(
                pedido.get("contexto_resposta")))
        return texto_identificacao(
            nome, estado_ident), {
            "tipo": "identificacao", "nome": nome,
            "dono": bool(pedido.get("dono")
                         or nome == "Carlos"),
            "estado_identificacao": estado_ident}
    if pedido.get("tipo") == "movimento_pessoa":
        return texto_movimento(
            pasta, olhos=olhos, agora=agora,
            pedido=pedido), {"tipo": "movimento_pessoa"}
    if pedido.get("tipo") == "contagem_pessoas":
        return texto_contagem(
            pasta, olhos=olhos, agora=agora,
            pedido=pedido), None
    if pedido.get("tipo") == "correcao_rosto":
        registrar_correcao_rosto_presenca(
            pasta=pasta, agora=agora)
        return ("Desculpa, Senhor. Não é você — "
                "apertei o reconhecimento."), {
            "tipo": "correcao_rosto",
            "estado_correcao":
                pedido.get("estado_correcao") or {}}
    if pedido.get("tipo") == "foto_pedida":
        return ("Tirando a foto, Senhor.",
                {"tipo": "foto_pedida"})
    if pedido.get("tipo") == "correcao_presenca":
        estado_corr = registrar_correcao_presenca(
            pasta=pasta, agora=agora,
            nome=pedido.get("nome"))
        if pedido.get("nome"):
            return ("Desculpa, Senhor. Cancelei a "
                    "presença da %s — ela não tá aqui."
                    % pedido["nome"],
                    {"tipo": "correcao_presenca",
                     "estado_correcao": estado_corr})
        return ("Desculpa, Senhor. Você tá aqui, errei.",
                {"tipo": "correcao_presenca",
                 "estado_correcao": estado_corr})
    cfg = carregar_config(pasta)
    if pedido.get("tipo") in (
            "registrar_parcial", "teste_parcial",
            "identidade_parcial"):
        import identidade_parcial as _ip_exec
        agora_ts_cmd = (
            agora.timestamp()
            if hasattr(agora, "timestamp")
            else float(agora or 0)) or \
            datetime.now().timestamp()
        if pedido.get("tipo") == "registrar_parcial":
            with _CONFIG_LOCK:
                cfg = carregar_config(pasta)
                estado_reg = _ip_exec.pedir_registro(
                    cfg, pedido.get("alvo"),
                    agora_ts_cmd)
                salvar_config(cfg, pasta)
            alvo = {"mao": "mão", "braco": "braço"}.get(
                pedido.get("alvo"),
                pedido.get("alvo") or "mão")
            return (("Mostra sua %s pra câmera alguns "
                     "segundos, Senhor — registro "
                     "sozinho e depois reconheço só "
                     "por ela, sem perguntar.")
                    % alvo), {
                "tipo": "registrar_parcial",
                "alvo": alvo,
                "estado_registro": estado_reg}
        if pedido.get("tipo") == "teste_parcial":
            with _CONFIG_LOCK:
                cfg = carregar_config(pasta)
                estado_teste = _ip_exec.pedir_teste(
                    cfg, agora_ts_cmd)
                salvar_config(cfg, pasta)
            return (("Testando, Senhor — põe só a mão "
                     "ou a tatuagem na frente da "
                     "câmera alguns segundos. Se eu "
                     "reconhecer, não pergunto nada; "
                     "se não conhecer, mando uma foto "
                     "pra você confirmar e registro."),
                    {"tipo": "teste_parcial",
                     "estado_teste": estado_teste})
        return _ip_exec.resumo(cfg), {
            "tipo": "identidade_parcial"}
    if pedido.get("tipo") == "teste_identidade":
        registrar_teste_identidade(
            pasta=pasta, agora=agora)
        return ("Testando, Senhor — fica de costas "
                "ou de máscara alguns segundos; se eu "
                "não tiver certeza, mando foto pra "
                "você confirmar."), {
            "tipo": "teste_identidade"}
    if pedido.get("tipo") == "identidade_corpo":
        import identidade_corpo as _id_corpo_cmd
        return _id_corpo_cmd.resumo(cfg), {
            "tipo": "identidade_corpo"}
    if pedido.get("tipo") == "sono":
        return texto_sono(pasta), None
    if pedido.get("tipo") == "olhos_estado":
        return texto_estado(
            pasta, olhos=olhos, agora=agora,
            alvo=pedido.get("alvo")), None
    if pedido.get("tipo") in ("quarto_avisos",
                              "presenca_carlos"):
        ligado = bool(pedido.get("ligado"))
        cfg["avisar_entrar_sair_quarto"] = ligado
        cfg["avisar_carlos_presente"] = ligado
        if not salvar_config(cfg, pasta):
            return ("Tentei salvar, Senhor, mas não "
                    "consegui — não finjo que mudei."), None
        return ("Aviso de entrar/sair ligado, Senhor."
                if ligado else
                "Aviso de entrar/sair desligado, Senhor."), None
    if pedido.get("tipo") == "olhos_avisos_status":
        return ("Avisos pelos olhos: %s, Senhor."
                % ("ligados" if cfg.get("ligado")
                   else "desligados")), None
    cfg["ligado"] = bool(pedido.get("ligado"))
    if cfg["ligado"]:
        # v7.36.28: "liga os avisos de entrada"
        # religa TUDO que desligou por engano
        # (geral + entrar/sair do quarto +
        # presenca), nao so o interruptor geral.
        cfg["avisar_entrar_sair_quarto"] = True
        cfg["avisar_carlos_presente"] = True
    if not salvar_config(cfg, pasta):
        return ("Tentei salvar, Senhor, mas não consegui "
                "— não finjo que mudei."), None
    return ("Avisos de entrada/saída ligados, Senhor: "
            "quem eu reconhecer pelo nome chegando/saindo "
            "e rosto desconhecido com foto vão pro seu "
            "Telegram. Sem gravar vídeo à toa, sem foto "
            "de conhecido, sem acender luz/TV sozinho."
            if cfg["ligado"] else
            "Avisos de entrada/saída desligados, Senhor "
            "— os olhos voltam a ser só percepção, sem "
            "avisar nem fotografar."), None


_detector = None
_detector_lock = threading.Lock()


def obter_detector(pasta=None):
    global _detector
    with _detector_lock:
        if _detector is None:
            _detector = DetectorEntradaSaida(pasta=pasta)
        return _detector
