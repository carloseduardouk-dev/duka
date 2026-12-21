# casa_pagina.py — Ultron v7.10.2 (base v7.10.1)
# v7.10.2 (bug real: "atualiza Home Assistant"
# conferiu apt/Flatpak do PC): atualizar HA/Core/
# OS/casa/servidor/assistente da casa e reconhecido
# CEDO aqui (antes de rede/Roku/inventario e do PC
# em comandos.py), com parafrases/typos/negacao;
# PC so explicito (atualizacao_pc.py). Instalar
# so com sim, so update.* anunciada e nomeada no
# pedido do sim, conferindo a volta e o log
# Bluetooth hci0 depois. Bluetooth sem desativar:
# update, passive scan OFF so com sim (guia, sem
# servico anunciado nao finjo), reconectar/logs,
# USB; sequencia completa autorizada persistente
# em casa_bluetooth.py. "conta todos os erros do
# home assist": log completo da API contado por
# nivel/componente/tipo/hora, sem segredo, com
# cobertura (fonte/periodo/total); sem API, pagina
# de logs/print/OCR confessando o limite.
# v7.10.7: Roku DESPAUSADO ('vamos conectar o
# roku'): rede_inventario nao intercepta mais
# Roku/tv da sala; casa_roku volta a mandar.
# v7.10.1: rede Wi-Fi/cabo dele (rede_inventario:
# inventario leve mDNS/SSDP+ARP, conhecido x novo,
# conectar legitimo via HA so com sim).
# v7.9.9: Roku da sala (aparelho separado, ainda
# nao conectado; Samsung DLNA nao e Roku) pelo HA:
# descobrir/guia leitura, adicionar/testar so com
# sim (casa_roku.py), antes da rota da casa/TV.
# v7.9.8: conectar/diagnostico/aprender da casa
# sempre respondem (HA fora confessa a causa).
# (casa_inventario.py) roteado aqui: inventario,
# automacoes/cenas propor+criar so com sim,
# historico/logs, updates/backup, TV/presenca,
# apelidos, diagnostico diario, carta correio,
# docs oficiais. Sensivel so com sim separado.
# v7.9.6 (Senhor: 'Faz ele aprender a mexer em
# tudo do navegador e depois se ele conseguir
# nem precisar do navegador ele aprende os
# comandos e manda direto pro home assistent';
# bug real: 'procura botao reiniciar HA sem
# reiniciar' pedia sim pra reiniciar): navegacao
# autorizada completa (focar/abrir site da
# allowlist/clicar so com foco+localizador ou
# coordenada ditada/rolar/digitar exato com
# Enter so se ditado pedir/voltar/avancar/
# recarregar/aba nova/fechar aba explicito/
# trocar aba/print da pagina, uma acao por vez
# conferindo titulo/foco e confessando o que
# nao conferiu), catalogo HA direto pela API
# (entidades/ligadas/ligar-desligar nomeada
# conferindo estado/TV pelo fluxo existente/
# logs/Bluetooth/atualizacoes so com sim/
# reiniciar HA x servidor-host so com sim
# separado, servico so o anunciado), rotas
# aprendidas em estado local fora do zip
# (tarefa->API preferida, caminho do navegador
# de reserva, data/fonte/confianca; 'fiz direto,
# sem navegador' so quando verdade; API falhou
# = reserva no navegador confessando).
# PROCURAR/MOSTRAR o botao de reiniciar NUNCA
# executa nem arma confirmacao: 'sem reiniciar/
# nao reinicia/so mostra' respeitado em toda
# parafrase; resposta so onde fica
# (Configuracoes>Sistema>Reiniciar) + equivalente
# API homeassistant.restart so com sim separado.
# Limites duros de sempre: nunca senha/key/token,
# comprar/enviar formulario/apagar/aceitar
# termos/mudar configuracao so com sim daquela
# acao, login/captcha para e pede ajuda pra
# Muse no Telegram (1x/episodio, sem segredo).
# Pagina do Home Assistant no navegador + Bluetooth
# do servidor + atualizacoes + investigacao segura
# no navegador (pedidos do Senhor, 16/12/2026):
# "olha a pagina do home assist" (a pagina ja esta
# aberta no navegador dele), "ve o Bluetooth no home
# assist", "resolve o Bluetooth" (SEM desativar: ele
# escolheu atualizar o HA), "ve as atualizacoes da
# casa", "procura erros no navegador", "mexe no
# navegador e procura o erro", "investiga a pagina",
# "le os avisos da pagina", "procura nos logs",
# "procura o erro do Bluetooth no home assist".
# Comando LOCAL deterministico, antes de qualquer
# cerebro; Telegram so dono pareado privado (trava
# no entalho + telegram_privado), aprovado barrado,
# estranho silencio, grupo nunca.
#
# Regras duras:
# - So abro pagina da allowlist local: Home Assistant
#   da casa (endereco guardado, rede local) e paginas
#   oficiais ja permitidas no projeto (chave_telegram)
#   e site que ele aprovou lembrar. Site novo pede
#   "sim" antes de abrir; lembrar so com aprovacao.
# - Uma acao de leitura por vez, conferindo efeito
#   (janela ativa/titulo via xdotool) apos cada uma;
#   foco nao conferido = nao clico, nao rolo, confesso.
#   Clique por coordenada incerta NUNCA: sem localizar
#   o botao com seguranca, abro a pagina, mando print
#   (se pedido/investigacao) e guio em texto.
# - Nunca digito senha/key/token/codigo. Login,
#   captcha, permissao, download: paro e pergunto.
# - Desativar/atualizar/reiniciar/instalar/aceitar
#   termos/mudar configuracao: so com "sim" explicito
#   dele pra AQUELA acao (pendente suave do entalho).
#   Atualizar usa a entidade update.* anunciada pelo
#   HA (servico update.install); desativar Bluetooth
#   nao tem API segura aqui: mesmo com sim, so abro a
#   pagina e guio o clique dele, sem fingir.
# - Print so porque ele pediu (print explicito,
#   investigacao, ou pedido pelo Telegram de ver a
#   pagina/Bluetooth/atualizacoes): captura corrigida
#   (captura_pc), Telegram + correio (5 mais novos),
#   legenda honesta do conferido/nao conferido.
# - OCR so no pedido de leitura/investigacao, com
#   tesseract descoberto na maquina; sem OCR confesso
#   e nao invento texto/erro da pagina. Log do HA
#   vem da API local (/api/error_log) quando responde,
#   resumido e mascarado, sem segredo.
# - Bluetooth interno hci0 -112 NAO e HA caido: o
#   adaptador travou ao parar o scan; Wi-Fi e
#   entidades podem seguir. Resolucao sem desativar:
#   conferir conexao/entidades, atualizacoes HAOS/
#   Core, reiniciar o servidor (desligar 2 min) se
#   voltar, adaptador USB bom se persistir.
# - Diario so metadados (site/pagina, acoes de
#   leitura, achado resumido), sem segredo nem
#   conteudo sensivel da tela.
# Sem Qt aqui: runner/which/abridor/transporte/
# captura/envio/correio/OCR injetaveis (fakes).
import json
import os
import re
import tempfile
import time
import unicodedata
import urllib.parse
import urllib.request

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_SITES = "casa_pagina_sites.json"

# Rotas internas conhecidas do frontend do HA. O
# titulo da janela so prova "Home Assistant", nao a
# tela interna: o texto confessa isso e o print (se
# pedido) mostra a tela de verdade.
ROTAS_HA = {
    "pagina": "",
    "bluetooth": "/config/integrations",
    "atualizacoes": "/config/system",
    "investigar": "/config/logs",
    "avisos": "/config/repairs",
    "logs": "/config/logs",
    "sistema": "/config/system",
    "entidades": "/config/entities",
}
GUIAS_HA = {
    "bluetooth": ("Configurações → Dispositivos e "
                  "serviços → Bluetooth"),
    "atualizacoes": ("Configurações → Sistema → "
                     "Atualizações"),
    "investigar": "Configurações → Sistema → Logs",
    "avisos": "Configurações → Reparos",
    "logs": "Configurações → Sistema → Logs",
    "sistema": "Configurações → Sistema → Reiniciar",
    "entidades": ("Configurações → Dispositivos e "
                  "serviços → Entidades"),
}

_BT = (r"(?:bluetooth|bluetoth|bluetoot|blutufi|"
       r"blutufe|blue tooth)")
_HA = (r"(?:home ?as+ist\w*|assistente da (?:casa|"
       r"cada)|servidor da casa|pagina da casa)")
_VER_LEITURA = (r"(?:olha|olhar|olhe|ve|ver|veja|"
                r"mostra|mostrar|mostre|confere|"
                r"conferir|confira|abre|abrir|abri|"
                r"abra|traz|trazer|foca|focar)")
_VER_INVESTIGA = (r"(?:procura|procurar|procure|"
                  r"busca|buscar|investiga|"
                  r"investigar|investigue|le|ler|"
                  r"leia|olha|olhar|ve|ver|confere|"
                  r"conferir|mexe|mexer)")
_NEGACAO = re.compile(
    r"^(?:nao|nunca|nem|jamais)\b")
_PERGUNTA = re.compile(
    r"^(?:como|onde|quando|por ?que|porque|qual|"
    r"quem|o que e|oque e)\b")


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9./: ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi |ola )?(?:(?:duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"^(?:por favor |pfv )", "", t)
    return t.strip()


def mascarar(texto):
    # v7.10.2: Bearer/token/senha em log nunca
    # ecoa, em qualquer formato (nao so JWT).
    texto = re.sub(
        r"\bBearer\s+\S+", "Bearer ••••••••",
        str(texto or ""), flags=re.IGNORECASE)
    texto = re.sub(
        r"\b(token|senha|password|api[_ ]?key|"
        r"authorization)\s*[:=]\s*\S+",
        r"\1=••••••••", texto, flags=re.IGNORECASE)
    try:
        import diagnostico_cerebros as _d
        return _d.mascarar(texto)
    except Exception:
        return re.sub(
            r"\b(?:gsk_|sk-|AIza)\S+",
            "••••••••", texto)



_NAV = r"(?:navegador|navegdor|navegadro|browser)"
_PAG = r"(?:pagina|pagna)"
_REINICIAR = r"(?:reinicia|reiniciar|reinicie|restart|reboot)"
# "sem reiniciar / nao reinicia / so mostra": mostrar
# o botao NUNCA arma confirmacao de reiniciar.
_SEM_REINICIAR = re.compile(
    r"\b(?:sem|nao|nunca|nem)\s+" + _REINICIAR +
    r"\b|\bso\s+(?:mostra|mostrar|procura|procurar|"
    r"quero ver|ve|ver)\b|\bnao\s+(?:executa|"
    r"aperta|clica)\b")
_SENSIVEL_NAV = re.compile(
    r"\b(?:comprar|compra|pagar|paga|aceitar|aceita|"
    r"apagar|apaga|excluir|exclui|deletar|enviar|"
    r"envia|confirmar|confirma|salvar|salva)\b.*"
    r"\b(?:termos|formulario|compra|pagamento|"
    r"configuracao|configuracoes|isso|esse|essa|"
    r"botao)\b|\b(?:aceitar|aceita)\s+(?:os\s+)?"
    r"termos\b|\bcomprar\b|\bpagar\b")
_SEGREDO_DITADO = re.compile(
    r"(?:gsk_|sk-|AIza|Bearer\s+|token\s*[:=]|"
    r"senha\s*[:=]|password\s*[:=]|api[_ ]?key\s*[:=])"
    r"\S+|\b(?:minha|a|o)\s+(?:senha|token|key|"
    r"chave|password)\b", re.IGNORECASE)


def _alvo_reiniciar(t):
    """'host' (servidor inteiro/HAOS) x 'ha' (so o
    programa). Servidor da casa = host."""
    if re.search(r"\b(?:servidor|host|haos|sistema "
                 r"inteiro|maquina)\b", t):
        return "host"
    return "ha"


def _eh_mostrar_botao_reiniciar(t):
    """Procurar/mostrar/onde fica o botao de
    reiniciar: leitura pura, nunca executa nem
    arma sim. Vale com 'sem reiniciar', 'nao
    reinicia', 'so mostra' em qualquer posicao."""
    if not re.search(_REINICIAR, t):
        return False
    procura = re.search(
        r"\b(?:procura|procurar|procure|mostra|"
        r"mostrar|mostre|acha|achar|encontra|"
        r"encontrar|ve|ver|olha|olhar|onde|qual)\b", t)
    botao = re.search(
        r"\b(?:botao|opcao|opcoes|menu|tela|lugar|"
        r"fica|ficam)\b", t)
    if procura and botao:
        return True
    if _SEM_REINICIAR.search(t) and procura:
        return True
    if re.search(r"\bonde\b.*\b" + _REINICIAR, t):
        return True
    return False


def _reconhecer_ditado_nav(bruto):
    """Digitar texto EXATO na pagina/navegador.
    Enter SO se o ditado pedir enviar/apertar
    enter (o ditado com Muse de sempre segue no
    ditado_navegador, roteado antes). Texto longo
    vale (limite do ditado). Segredo: recusa."""
    texto_bruto = str(bruto or "").strip()
    if not texto_bruto or len(texto_bruto) > 2000:
        return None
    m = re.match(
        r"^(?:ultron[, ]+)?(?:digita|digite|digitar|"
        r"escreve|escreva|escrever|fala|fale|falar)\s+"
        r"(?:ai\s+)?(?:(?:no|na|pelo|pela)\s+"
        r"(?:navegador\w*|página|pagina|pagna)\s*)?"
        r"(?:(?:no|na)\s+(?:campo|caixa)\s*)?"
        r"(?:sem\s+(?:enviar|apertar\s+enter|enter)"
        r"\s*)?[:\-]\s*(.+)$", texto_bruto,
        re.IGNORECASE | re.DOTALL)
    if not m:
        m = re.match(
            r"^(?:ultron[, ]+)?(?:digita|digite|"
            r"digitar|escreve|escreva|escrever)\s+"
            r"(?:ai\s+)?(.+?)\s+(?:no|na|pelo|pela)\s+"
            r"(?:navegador\w*|página|pagina|pagna)"
            r"(\s+.*)?$", texto_bruto,
            re.IGNORECASE | re.DOTALL)
        if m:
            ditado = m.group(1).strip()
            resto = m.group(2) or ""
            return _pedido_ditado(ditado, resto,
                                  texto_bruto)
        return None
    # Com dois-pontos precisa citar navegador/pagina
    # antes deles (senao e conversa comum).
    cabeca = texto_bruto[:m.start(1)].lower()
    if not re.search(r"navegador|pagina|pagna|campo",
                     cabeca):
        return None
    return _pedido_ditado(m.group(1).strip(), "",
                          texto_bruto)


def _pedido_ditado(ditado, resto, bruto):
    norm = _norm(bruto)
    sem_enviar = bool(re.search(
        r"\bsem\s+(?:enviar|apertar|dar)\s*"
        r"(?:enter|enviar)?\b|\bnao\s+(?:envia|"
        r"aperta|da)\b.*\benter\b|\bsem enter\b",
        norm))
    quer_enter = bool(re.search(
        r"\be\s+(?:envia|enviar|aperta|apertar|da|"
        r"dar)\b.*\benter\b|\be envia\b|"
        r"\baperta enter\b", norm))
    # Clausulas de controle no fim saem do ditado.
    ditado = re.sub(
        r"\s+(?:sem enviar|sem apertar enter|"
        r"sem enter|e envia|e aperta enter|"
        r"aperta enter)\s*$", "", ditado,
        flags=re.IGNORECASE).strip()
    if len(ditado) >= 2 and ditado[0] in "\"'\u201c" \
            and ditado[-1] in "\"'\u201d":
        ditado = ditado[1:-1].strip()
    if not ditado:
        return {"acao": "navegador", "alvo": "pagina",
                "subacao": "digitar_sem_texto",
                "quer_print": False,
                "quer_ler": False, "lembrar": False}
    if _SEGREDO_DITADO.search(ditado) or \
            _SEGREDO_DITADO.search(bruto):
        return {"acao": "recusar_segredo",
                "alvo": "pagina", "quer_print": False,
                "quer_ler": False, "lembrar": False}
    return {"acao": "navegador", "alvo": "pagina",
            "subacao": "digitar", "texto_ditado": ditado,
            "enter": bool(quer_enter and not sem_enviar),
            "quer_print": False, "quer_ler": False,
            "lembrar": False}

# ------------------------------------------------ reconhecimento --
_ALVO_UPDATE_CASA = (
    r"(?:home ?as+ist\w*|assistente da (?:casa|cada)|"
    r"cerebro da (?:casa|cada)|servidor(?: da "
    r"(?:casa|cada))?|casa|core|haos|os da (?:casa|"
    r"cada)|sistema (?:operacional )?da (?:casa|cada))")
_VERB_UPDATE = (
    r"(?:atualiza|atualizar|atualize|atualisa|"
    r"atualisar|atualza|atuaiza|atuliza|instala|"
    r"instalar|instale)")
_PREFIXO_PEDIDO = (
    r"(?:pode|quero|precisa|preciso|bora|vamos|manda|"
    r"consegue|vai|sim|por favor|pfv)")


def _alvo_update_tipo(t):
    if re.search(r"\bcore\b", t):
        return "core"
    if re.search(r"\bhaos\b|\bos da (?:casa|cada)\b|"
                 r"sistema (?:operacional )?da "
                 r"(?:casa|cada)|\bservidor\b", t):
        return "os"
    return "casa"


def _reconhecer_cedo_v7102(t, base):
    """Sequencia/passive/erros/atualizar-casa cedo.

    None = segue o reconhecimento normal. Pedido
    devolvido ja traz quer_print/quer_ler/lembrar."""
    def pedido(acao, alvo="ha", **extra):
        d = {"acao": acao, "alvo": alvo}
        d.update(base)
        d.update(extra)
        return d
    # Sequencia Bluetooth autorizada (persistente).
    try:
        import casa_bluetooth as _bt_seq
        pedido_seq = _bt_seq.reconhecer(t)
    except Exception:
        pedido_seq = None
    if pedido_seq:
        if pedido_seq.get("negado"):
            return pedido_seq
        pedido_seq.update(base)
        return pedido_seq
    # Passive scan: so opcao com sim (sensivel).
    # "passive scan off/desliga o scan passivo" e o
    # passo seguro pro hci0; ligar explicito tambem
    # pede sim e guia o caminho inverso.
    if re.search(r"\b(?:passive scan|scan passivo|"
                 r"passive scanning)\b", t) and \
            re.search(_BT + r"|\bcasa\b|home", t) \
            and not re.search(
                r"\b(?:celular|fone|moto|carro|tv)\b",
                t):
        if re.match(r"(?:nao|nunca|nem)\b", t):
            return {"negado": True}
        modo = "on" if re.search(
            r"\b(?:liga|ligar|ativa|ativar|poe|"
            r"coloca)\b.*\b(?:passive|passivo)\b",
            t) and not re.search(
                r"\b(?:off|desliga|desligar|tira|"
                r"tirar)\b", t) else "off"
        return pedido("sensivel", "bluetooth",
                      sensivel="bluetooth_passive",
                      passive_modo=modo)
    # Erros completos contados (API, sem segredo).
    if re.search(
            r"\b(?:conta|contar|quantos|quantas|"
            r"resumo|resumir|lista|listar|todos|"
            r"todas|completo|completos)\b.*"
            r"\berros?\b", t) and re.search(
                _HA + r"|\bcasa\b|\bservidor\b", t) \
            or (re.search(r"\berros?\b", t)
                and re.search(
                    r"\b(?:por tipo|por hora|"
                    r"completos?)\b", t)
                and re.search(
                    _HA + r"|\bcasa\b", t)):
        if re.match(r"(?:nao|nunca|nem)\b", t):
            return {"negado": True}
        return pedido("erros_completos", "ha",
                      quer_ler=True)
    # Atualizar a casa x PC: pagina/navegador/aba e
    # recarregar, nao instalar update.
    if re.search(r"\b(?:" + _PAG + r"|" + _NAV +
                 r"|aba)\b", t):
        return None
    tem_casa = bool(re.search(
        r"\b" + _ALVO_UPDATE_CASA + r"\b", t))
    tem_pc = bool(re.search(
        r"\b(?:pc|computador\w*|linux|mint)\b|"
        r"sistema do (?:pc|computador)", t))
    verbo = bool(re.search(
        r"\b" + _VERB_UPDATE + r"\b", t))
    nome_update = bool(re.search(
        r"\batualizac\w*\b", t))
    if tem_casa and (verbo or nome_update):
        # Negacao: nao mexe, nao arma sim. "ve as
        # atualizacoes sem atualizar" e leitura.
        if re.search(r"\b(?:nao|nunca|jamais|nem)\b"
                     r"[^.]{0,30}\b" + _VERB_UPDATE +
                     r"\b", t) and not re.search(
                         r"\b(?:ve|ver|olha|confere|"
                         r"mostra)\b.*\batualizac", t):
            return {"negado": True}
        so_guia = bool(
            re.search(r"^(?:como|onde)\b", t)
            or re.search(r"\bsem\s+" + _VERB_UPDATE +
                         r"\b", t)
            or re.search(r"\bso\s+(?:mostra|ve|"
                         r"confere|olha)\b", t))
        leitura = bool(re.search(
            r"^(?:ve|ver|veja|olha|olhar|mostra|"
            r"mostrar|confere|conferir|procura|"
            r"procurar|tem|ha|quantas?|quais)\b", t)
            and nome_update)
        if leitura or so_guia:
            return pedido("atualizacoes", "ha",
                          so_guia=so_guia)
        if tem_pc:
            # PC E casa na mesma frase: pergunto qual
            # primeiro, um de cada vez, sem chutar.
            return pedido("perguntar_atualizar", "ha")
        if verbo:
            return pedido(
                "sensivel", "ha",
                sensivel="atualizar_ha",
                alvo_update=_alvo_update_tipo(t))
    return None


def reconhecer(texto):
    """Pedido da pagina/HA/Bluetooth/atualizacoes/
    investigacao, ou None (conversa comum nao e
    roubada: 'o bluetooth do celular', 'a casa ta
    bonita' -> None). Negacao vira {'negado': True}
    so quando cita o alvo deste comando."""
    bruto = str(texto or "").strip()
    if not bruto:
        return None
    # v7.16.5: tailscale e do casa_tailscale, nunca
    # "atualizar a casa" (roubava e caia no silencio).
    if "tailscale" in bruto.lower() or \
            "acesso remoto" in bruto.lower():
        return None
    ditado_nav = _reconhecer_ditado_nav(bruto)
    if ditado_nav:
        return ditado_nav
    if len(bruto) > 300:
        return None
    t = _norm(bruto)
    if not t or len(t.split()) > 16:
        return None
    quer_print = bool(re.search(
        r"\b(?:print|printe|screenshot|foto da tela|"
        r"foto da pagina)\b", t))
    quer_ler = bool(re.search(
        r"\b(?:le|ler|leia|ocr|texto da pagina|"
        r"o que (?:ta|esta) escrito)\b", t))
    lembrar = bool(re.search(
        r"\b(?:lembra|lembrar|guarda|guardar) "
        r"(?:esse|este|o) site\b", t))
    # Tira clausulas finais que nao mudam o alvo.
    t_limpo = re.sub(
        r"\s+(?:e )?(?:manda|tira|faz) (?:um |o )?"
        r"(?:print|printe|screenshot)(?: da (?:tela|"
        r"pagina))?$", "", t)
    t_limpo = re.sub(
        r"\s+e (?:lembra|guarda) (?:esse|este|o) "
        r"site$", "", t_limpo)
    t_limpo = re.sub(
        r"\s+(?:por favor|pfv|ai|agora|pra mim|"
        r"para mim)$", "", t_limpo).strip()
    cita_alvo = bool(re.search(
        _HA + r"|" + _BT +
        r"|\b(?:navegador|navegdor|pagina|pagna|aba|"
        r"botao|entidades|rotas|logs?|avisos?|"
        r"atualizacoes|atualizacao|mapa|ajuda|"
        r"muse|musa|reiniciar|reinicia)\b",
        t_limpo))
    _base = {"quer_print": quer_print,
             "quer_ler": quer_ler, "lembrar": lembrar}
    # --- v7.10.2 CEDO, antes de rede/Roku/
    # inventario/TV/PC: sequencia Bluetooth, passive
    # scan, erros completos e atualizar a CASA
    # (HA/Core/OS/servidor) nunca caem no PC nem no
    # cerebro. Negacao e "sem atualizar" respeitados;
    # pagina/navegador continua recarregar (abaixo).
    _cedo = _reconhecer_cedo_v7102(t_limpo, _base)
    if _cedo is not None:
        return _cedo
    # v7.10.1: rede local ANTES do Roku/casa/TV
    # (inventario leve + conectar com sim).
    # v7.10.7: Roku despausado, a rede devolve
    # None pra Roku/tv da sala e o casa_roku
    # logo abaixo reconhece.
    try:
        import rede_inventario as _rede_rec
        pedido_rede = _rede_rec.reconhecer(bruto)
    except Exception:
        pedido_rede = None
    if pedido_rede:
        if pedido_rede.get("negado"):
            return pedido_rede
        pedido_rede.update(_base)
        return pedido_rede
    # v7.9.9: Roku da sala ANTES da rota da casa
    # ('conecta o roku no home assist' nao e
    # conectar_casa generico nem app de TV).
    try:
        import casa_roku as _roku_rec
        pedido_roku = _roku_rec.reconhecer(bruto)
    except Exception:
        pedido_roku = None
    if pedido_roku:
        if pedido_roku.get("negado"):
            return pedido_roku
        pedido_roku.update(_base)
        return pedido_roku
    # v7.9.7: inventario/aprendizado HA (local).
    try:
        import casa_inventario as _inv_rec
        pedido_inv = _inv_rec.reconhecer(bruto)
    except Exception:
        pedido_inv = None
    if pedido_inv:
        if pedido_inv.get("negado"):
            return pedido_inv
        pedido_inv.update(_base)
        return pedido_inv
    if _eh_mostrar_botao_reiniciar(t_limpo):
        return dict(_base, acao="mostrar_botao_reiniciar",
                    alvo=_alvo_reiniciar(t_limpo),
                    abrir_pagina=bool(re.search(
                        _NAV + r"|" + _PAG, t_limpo)))
    if re.search(
            r"\b(?:o que|que) (?:voce |vc )?(?:ja )?"
            r"aprendeu\b.*\b(?:casa|navegador|home|"
            r"direto)\b|\brotas? aprendidas?\b|"
            r"\bo que (?:voce |vc )?sabe fazer direto\b",
            t_limpo):
        return dict(_base, acao="rotas_aprendidas",
                    alvo="casa")
    if _NEGACAO.match(t_limpo):
        return {"negado": True} if cita_alvo else None
    if _PERGUNTA.match(t_limpo) and not re.search(
            r"\b(?:atualizacao|atualizacoes)\b.*"
            + _HA, t_limpo):
        return None
    # Bluetooth de outro aparelho nao e o do servidor.
    outro_bt = bool(re.search(
        _BT + r"\s+(?:do|da|de)\s+(?:celular|fone|"
        r"moto|carro|tv|relogio|notebook|pc)\b",
        t_limpo))
    tem_ha = bool(re.search(_HA, t_limpo))
    tem_bt = bool(re.search(_BT, t_limpo))
    if outro_bt and not tem_ha:
        return None

    def pedido(acao, alvo="ha", **extra):
        base = {"acao": acao, "alvo": alvo,
                "quer_print": quer_print,
                "quer_ler": quer_ler,
                "lembrar": lembrar}
        base.update(extra)
        return base


    # --- v7.9.6: navegador autorizado completo ---
    # Uma acao por vez; foco conferido no executor.
    # Conversa comum nao e roubada: exige navegador/
    # pagina/aba/site no pedido (ou aba sozinha, que
    # so existe no navegador).
    def nav(subacao, **extra):
        return pedido("navegador", "pagina",
                      subacao=subacao, **extra)
    # Recarregar a pagina ANTES do sensivel de
    # atualizar o HA ("atualiza a pagina do home
    # assist" e recarregar, nao instalar update).
    if re.search(
            r"^(?:recarrega|recarregar|recarregue|"
            r"atualiza|atualizar|atualize|refresh)\b.*"
            r"\b(?:" + _PAG + r"|" + _NAV +
            r"|aba)\b", t_limpo):
        return nav("recarregar")
    if re.fullmatch(
            r"(?:abre|abrir|cria|criar|nova|novo) "
            r"(?:uma )?nova aba(?: no " + _NAV + r")?",
            t_limpo) or re.fullmatch(
            r"nova aba", t_limpo):
        return nav("nova_aba")
    if re.search(
            r"^(?:fecha|fechar|feche|encerra|encerrar|"
            r"encere)\b.*\baba\b", t_limpo):
        # Fechar aba SO com comando explicito de aba.
        return nav("fechar_aba")
    m_aba_num = re.search(
        r"\b(?:troca|trocar|muda|mudar|vai|ir)\b.*"
        r"\baba\s*(\d{1,2})\b|\baba\s*(\d{1,2})\b.*"
        r"\b(?:troca|muda)\b", t_limpo)
    if m_aba_num:
        return nav("trocar_aba",
                   numero=int(m_aba_num.group(1)
                              or m_aba_num.group(2)))
    if re.search(
            r"^(?:troca|trocar|muda|mudar)\b.*\baba\b|"
            r"^(?:proxima|seguinte) aba$|"
            r"^aba (?:seguinte|proxima)$", t_limpo):
        return nav("trocar_aba", direcao="proxima")
    if re.search(
            r"^aba anterior$|^(?:volta|voltar)\b.*"
            r"\baba anterior\b", t_limpo):
        return nav("trocar_aba", direcao="anterior")
    if re.search(
            r"^(?:volta|voltar|volte)\b.*\b(?:"
            + _PAG + r"|" + _NAV +
            r"|anterior)\b|^" + _PAG + r" anterior$",
            t_limpo):
        return nav("voltar")
    if re.search(
            r"^(?:avanca|avancar|avance)\b.*\b(?:"
            + _PAG + r"|" + _NAV +
            r"|seguinte)\b|^" + _PAG + r" seguinte$",
            t_limpo):
        return nav("avancar")
    if (re.search(
            r"^(?:rola|rolar|role|sobe|subir)\b.*"
            r"\b(?:pra cima|para cima|cima)\b", t_limpo)
            and re.search(_PAG + r"|" + _NAV, t_limpo)) \
            or re.search(
                r"^(?:sobe|subir) (?:a |o )?(?:" + _PAG +
                r"|" + _NAV + r")\b", t_limpo):
        return nav("rolar_cima")
    if re.search(
            r"^(?:rola|rolar|role|desce|descer)\b.*"
            r"\b(?:pra baixo|para baixo|baixo|" + _PAG +
            r"|" + _NAV + r")\b", t_limpo) and \
            re.search(_PAG + r"|" + _NAV, t_limpo):
        return nav("rolar_baixo")
    if re.search(
            r"^(?:tira|tirar|manda|mandar|faz|fazer) "
            r"(?:um |o )?(?:print|printe|screenshot) "
            r"(?:da |do )(?:" + _PAG + r"|" + _NAV +
            r")$|^(?:print|printe) (?:da |do )(?:"
            + _PAG + r"|" + _NAV + r")$", t_limpo):
        return nav("print_pagina", quer_print=True)
    if re.search(
            r"^(?:foca|focar|foque|traz|trazer)\b.*\b"
            + _NAV + r"\b", t_limpo) and not tem_ha:
        return nav("focar")
    if re.fullmatch(
            r"(?:abre|abrir|abra) (?:o |a )?" + _NAV,
            t_limpo):
        return nav("focar", abrir_se_preciso=True)
    # Clicar: coordenada ditada ou descricao. Botao
    # sensivel (comprar/aceitar/apagar/enviar...)
    # pede sim daquela acao antes de qualquer clique.
    m_coord = re.search(
        r"^(?:clica|clicar|clique|aperta|apertar)\b.*?"
        r"\b(\d{2,4})\s*[,x ]\s*(\d{2,4})\b",
        t_limpo)
    m_clique = re.match(
        r"^(?:clica|clicar|clique|aperta|apertar)\s+"
        r"(?:no|na|em|o|a)?\s*(?:botao\s+)?(.+?)"
        r"(?:\s+(?:na|no)\s+(?:" + _PAG + r"|" + _NAV +
        r"))?$", t_limpo)
    if m_coord or (m_clique and re.search(
            _PAG + r"|" + _NAV + r"|botao", t_limpo)):
        descricao = ""
        if m_clique:
            descricao = m_clique.group(1).strip()
            descricao = re.sub(
                r"\s+(?:na|no)\s+(?:" + _PAG + r"|"
                + _NAV + r")$", "", descricao).strip()
        coordenada = None
        if m_coord:
            coordenada = [int(m_coord.group(1)),
                          int(m_coord.group(2))]
            descricao = descricao or "coordenada ditada"
        if _SENSIVEL_NAV.search(t_limpo):
            return pedido(
                "sensivel", "pagina",
                sensivel="navegador_clique",
                descricao=descricao,
                coordenada=coordenada)
        return nav("clicar", descricao=descricao,
                   coordenada=coordenada)
    # Sensivel direto no navegador: comprar/aceitar
    # termos/apagar/enviar formulario/mudar
    # configuracao so com sim explicito daquela acao.
    if re.search(
            r"^(?:compra|comprar|paga|pagar|aceita|"
            r"aceitar|apaga|apagar|exclui|excluir|"
            r"envia|enviar|muda|mudar|salva|salvar)\b.*"
            r"\b(?:" + _PAG + r"|" + _NAV +
            r"|termos|formulario|configuracao|"
            r"configuracoes)\b", t_limpo):
        return pedido("sensivel", "pagina",
                      sensivel="navegador_clique",
                      descricao=t_limpo[:80],
                      coordenada=None)
    # Abrir site citado (allowlist/sim no executor).
    m_abrir_site = re.search(
        r"^(?:abre|abrir|abra|vai|ir|entra|entrar)\b.*?"
        r"\b((?:https?://)?[a-z0-9-]+"
        r"(?:\.[a-z0-9-]+)+(?:/[a-z0-9._~/-]*)?)\b",
        t_limpo)
    if m_abrir_site and not tem_ha:
        site = m_abrir_site.group(1).strip(" .")
        if not site.startswith("http"):
            site = "https://" + site
        return pedido("abrir_site", "site", site=site)

    # --- v7.9.6: catalogo HA direto (API) ---
    if re.search(r"\bentidades ligadas\b", t_limpo):
        return pedido("ligadas", "ha")
    if re.search(
            r"\b(?:lista|listar|mostra|mostrar|quais|"
            r"quantas|ve|ver)\b.*\bentidades\b|"
            r"^entidades (?:do|da|no|na) (?:"
            + _HA + r"|casa)$", t_limpo):
        return pedido("entidades", "ha")
    if re.search(
            r"\b(?:quais|lista|mostra|o que)\b.*"
            r"\b(?:ligad\w*|aces\w*)\b.*\b(?:"
            + _HA + r"|casa)\b|\bentidades ligadas\b",
            t_limpo):
        return pedido("ligadas", "ha")
    # Reiniciar HA x servidor/host: verbo direto,
    # sem procurar/mostrar/sem (isso ja saiu acima
    # como leitura). Pede sim separado no executor.
    if re.search(r"^" + _REINICIAR + r"\b", t_limpo) \
            and (tem_ha or re.search(
                r"\b(?:servidor|host|haos|casa)\b",
                t_limpo)):
        if re.search(r"\bcasa\b", t_limpo) and \
                not tem_ha and not re.search(
                    r"\b(?:servidor|host|haos)\b",
                    t_limpo):
            return pedido("perguntar_reiniciar", "ha")
        alvo_rein = _alvo_reiniciar(t_limpo)
        return pedido(
            "sensivel", alvo_rein,
            sensivel=("ha_reiniciar_host"
                      if alvo_rein == "host"
                      else "ha_reiniciar"))
    # Ligar/desligar entidade NOMEADA direto no HA
    # (TV segue no fluxo da TV; luz generica segue
    # no casa_ha — aqui exige direto/entidade/HA).
    m_ent = re.match(
        r"^(liga|ligar|ligue|acende|acender|desliga|"
        r"desligar|desligue|apaga|apagar)\s+"
        r"(?:a\s+entidade\s+|a\s+|o\s+|as\s+|os\s+)?"
        r"(.+?)\s+(?:no|pelo|pela|via|direto no|"
        r"direto pelo)\s+(?:" + _HA +
        r"|casa|assistente)\s*$", t_limpo) or re.match(
        r"^(liga|ligar|ligue|acende|acender|desliga|"
        r"desligar|desligue|apaga|apagar)\s+"
        r"a\s+entidade\s+(.+)$", t_limpo) or re.match(
        r"^(liga|ligar|ligue|acende|acender|desliga|"
        r"desligar|desligue|apaga|apagar)\s+"
        r"([a-z_]+\.[a-z0-9_]+)$", t_limpo)
    if m_ent and not re.search(
            r"\b(?:tv|televisao|roku|philips|musica|"
            r"pc|computador|ultron)\b",
            m_ent.group(2)):
        return pedido(
            "entidade_controlar", "ha",
            nome_entidade=m_ent.group(2).strip(),
            acao_entidade=(
                "desligar" if m_ent.group(1) in (
                    "desliga", "desligar", "desligue",
                    "apaga", "apagar") else "ligar"))

    # --- pedir ajuda pra Muse (Telegram do dono) ---
    if re.search(
            r"^(?:pede|pedir|pedi|chama|chamar) ajuda "
            r"(?:pra|para|a) (?:muse|musa)\b", t_limpo) \
            or re.fullmatch(
                r"(?:pede|chama) a (?:muse|musa)(?: pra "
                r"ajudar)?(?: com o " + _BT + r")?",
                t_limpo):
        return pedido("pedir_ajuda_muse",
                      "bluetooth_ha")
    # --- mapa do Bluetooth explicado simples ---
    if re.search(r"\bmapa\b", t_limpo) and (
            tem_bt or re.search(
                r"^(?:explica|explicar|explique|ve|ver|"
                r"olha|olhar|mostra|mostrar) (?:esse|"
                r"este|o) mapa$", t_limpo)):
        return pedido("mapa_bluetooth",
                      "bluetooth_ha", quer_ler=True)
    # --- da um jeito / procura sozinho ---
    if re.search(
            r"^(?:da|dar|dá) um jeito\b.*\b" + _BT +
            r"\b", t_limpo) or re.search(
            r"^(?:procura|procurar|investiga|"
            r"investigar|resolve|resolver|arruma|"
            r"arrumar)\b.*\b" + _BT +
            r"\b.*\bsozinho\b", t_limpo):
        return pedido("bluetooth", "bluetooth_ha",
                      quer_ler=True, jeito=True)
    # Orientacao da Muse (leitura segura): reconectar
    # e reler logs/entidades executa; sensivel abaixo
    # continua pedindo sim do Carlos.
    if re.search(
            r"^(?:reconecta|reconecte|rele|reler|"
            r"relê|confere|conferir)\b.*\b(?:logs?|"
            r"entidades|" + _BT + r"|" + _HA + r")\b",
            t_limpo):
        return pedido("investigar", "bluetooth_ha",
                      quer_ler=True)

    # --- sensivel direto: pede sim, nao executa ---
    if re.search(
            r"^(?:desativa|desativar|desative|desliga|"
            r"desligar|ignora|ignorar)\b.*\b" + _BT +
            r"\b", t_limpo):
        return pedido("sensivel", "bluetooth",
                      sensivel="desativar_bluetooth")
    if re.search(
            r"^(?:atualiza|atualizar|atualize|instala|"
            r"instalar)\b.*(?:\b" + _HA + r"\b|"
            r"\batualizacao\b.*\b" + _HA + r"\b|"
            r"\bhaos\b|\bcore do home\b)", t_limpo) \
            and not re.search(
                r"\b(?:pc|windows|ultron|computador)\b",
                t_limpo):
        return pedido("sensivel", "ha",
                      sensivel="atualizar_ha")
    # Reiniciar HA/servidor: fluxo existente
    # (casa_ha, com confirmacao) — nao roubo aqui.

    # --- site citado pra investigar/abrir ---
    m_site = re.search(
        r"\b(?:site|pagina|endereco)\s+"
        r"((?:https?://)?[a-z0-9-]+(?:\.[a-z0-9-]+)+"
        r"(?:/[a-z0-9._~/-]*)?)\b", t_limpo)
    if m_site and re.search(
            r"^(?:procura|procurar|investiga|"
            r"investigar|olha|olhar|ve|ver|abre|"
            r"abrir|le|ler|mexe|mexer)\b", t_limpo):
        site = m_site.group(1).strip(" .")
        if not site.startswith("http"):
            site = "https://" + site
        return pedido("investigar", "site", site=site)

    # --- investigacao combinada Bluetooth + HA ---
    if tem_bt and re.search(
            r"\b(?:erro|erros|problema|falha|logs?|"
            r"avisos?)\b", t_limpo) and re.search(
            r"^(?:procura|procurar|investiga|"
            r"investigar|ve|ver|olha|olhar|le|ler|"
            r"mexe|mexer|confere|conferir)\b",
            t_limpo):
        return pedido("investigar", "bluetooth_ha",
                      quer_ler=True)
    # --- Bluetooth do servidor ---
    if tem_bt and (
            re.search(r"^diagnostico\b.*\b" + _BT +
                      r"\b", t_limpo)
            or re.search(
                r"^(?:resolve|resolver|arruma|"
                r"arrumar|conserta|consertar|corrige|"
                r"corrigir)\b.*\b" + _BT + r"\b",
                t_limpo)
            or re.search(
                r"^" + _VER_LEITURA + r"\b.*\b" + _BT +
                r"\b", t_limpo)
            or re.fullmatch(
                r"(?:o )?" + _BT +
                r"(?: do servidor| da casa| do " +
                _HA + r")?", t_limpo)):
        return pedido("bluetooth", "bluetooth_ha")
    # --- atualizacoes do HA/da casa ---
    if re.search(r"\batualizac\w+\b", t_limpo) \
            and not re.search(
                r"\b(?:pc|windows|ultron|computador|"
                r"celular)\b", t_limpo) and (
            tem_ha or re.search(
                r"\bda casa\b|\bdo servidor\b",
                t_limpo)) and re.search(
            r"^(?:ve|ver|olha|olhar|mostra|mostrar|"
            r"confere|conferir|abre|abrir|tem|"
            r"procura|procurar)\b", t_limpo):
        return pedido("atualizacoes", "ha")
    # --- abrir/olhar a pagina do HA (antes da
    # investigacao generica: 'olha a pagina do home
    # assist' e ver a pagina, nao investigar erro) ---
    if tem_ha and re.search(
            r"^" + _VER_LEITURA + r"\b", t_limpo) \
            and not re.search(
                r"\b(?:erros?|logs?|avisos?|problema|"
                r"falha)\b", t_limpo):
        return pedido("pagina", "ha")
    # --- investigacao generica (navegador/pagina/
    # logs/avisos/erros) ---
    if re.search(
            r"^(?:mexe|mexer) no navegador\b.*\b"
            r"(?:erro|erros|problema|falha)\b",
            t_limpo) or re.search(
            r"^" + _VER_INVESTIGA + r"\b.*\b(?:erros?|"
            r"avisos?|logs?|problema|falha)\b.*\b"
            r"(?:navegador|pagina|" + _HA + r")\b",
            t_limpo) or re.search(
            r"^(?:procura|procurar|busca|buscar|le|"
            r"ler|olha|olhar|ve|ver) (?:nos?|os|o|a) "
            r"(?:logs?|avisos?)\b", t_limpo) or \
            re.search(
                r"^(?:investiga|investigar|le|ler|"
                r"olha|olhar|ve|ver|confere|conferir) "
                r"(?:a |o )?(?:pagina|navegador)\b",
                t_limpo) or re.fullmatch(
                r"(?:ve|ver|olha|olhar) o que (?:ta|"
                r"esta) errado(?: ai| aqui| la)?", t_limpo) \
            or re.fullmatch(
                r"o que (?:ta|esta) errado(?: ai|"
                r" aqui| la)?", t_limpo):
        alvo = "ha"
        if "aviso" in t_limpo:
            alvo = "avisos_ha"
        elif re.search(r"\blogs?\b", t_limpo):
            alvo = "logs_ha"
        return pedido("investigar", alvo, quer_ler=True)
    # --- abrir/olhar a pagina do HA ---
    if tem_ha and re.search(
            r"^" + _VER_LEITURA + r"\b", t_limpo):
        return pedido("pagina", "ha")
    if re.search(
            r"^" + _VER_LEITURA +
            r" (?:a |o )?pagina do " + _HA + r"$",
            t_limpo):
        return pedido("pagina", "ha")
    return None


# ------------------------------------------------ allowlist --
def _pasta_dados(pasta=None):
    return pasta or PASTA_ULTRON


def sites_lembrados(pasta=None):
    try:
        with open(os.path.join(_pasta_dados(pasta),
                               ARQUIVO_SITES),
                  encoding="utf-8") as f:
            dados = json.load(f)
        lista = dados.get("sites") if isinstance(
            dados, dict) else []
        return [str(s).lower() for s in (lista or [])
                if str(s).strip()]
    except Exception:
        return []


def lembrar_site(url, pasta=None, aprovado=False):
    """Guarda o dominio SO com aprovacao dele.
    Estado local fora do zip; sem segredo."""
    if not aprovado:
        return False
    dominio = _dominio(url)
    if not dominio:
        return False
    atuais = sites_lembrados(pasta)
    if dominio not in atuais:
        atuais.append(dominio)
    caminho = os.path.join(_pasta_dados(pasta),
                           ARQUIVO_SITES)
    try:
        fd = os.open(caminho, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"sites": atuais}, f,
                      ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def _dominio(url):
    try:
        partes = urllib.parse.urlparse(
            str(url or "") if "://" in str(url or "")
            else "https://" + str(url or ""))
        return (partes.hostname or "").lower()
    except Exception:
        return ""


def site_permitido(url, cfg=None, pasta=None):
    """(permitido, motivo). HA local guardado,
    oficiais do projeto, lembrados aprovados."""
    dominio = _dominio(url)
    if not dominio:
        return False, "endereco estranho"
    try:
        import casa_ha as _casa
        cfg_ha = cfg or _casa.carregar_config(pasta)
        host_ha = _dominio(cfg_ha.get("url_ha") or "")
        if dominio == host_ha and _casa._host_local(
                dominio):
            return True, "home assistant da casa"
    except Exception:
        pass
    try:
        import chave_telegram as _ct
        if dominio in _ct.DOMINIOS_OFICIAIS:
            return True, "pagina oficial do projeto"
    except Exception:
        pass
    if dominio in sites_lembrados(pasta):
        return True, "site que o senhor aprovou lembrar"
    return False, "site novo, fora da lista permitida"


# ------------------------------------------------ HA (API local) --
def _estado_ha(cfg=None, pasta=None, transporte=None):
    """Conexao real com o HA reusando casa_ha:
    entidades, porta que respondeu, causa curta,
    entidades update.* anunciadas. Token nunca sai."""
    import casa_ha as _casa
    cliente = _casa.ClienteHA(cfg, pasta, transporte)
    estado = {"cliente": cliente, "conectado": False,
              "entidades": 0, "porta": 0,
              "host": cliente.host or "",
              "causa": "", "updates": [],
              "estados": []}
    if cliente.erro_url:
        estado["causa"] = "endereco_invalido"
        return estado
    if not cliente.token:
        estado["causa"] = "sem_token"
        return estado
    conectado, _texto = cliente.testar()
    estado["porta"] = int(cliente.porta_atual or 0)
    if not conectado:
        estado["causa"] = cliente.ultima_causa or \
            "nao_respondeu"
        return estado
    estado["conectado"] = True
    ok, resultado = cliente.estados()
    if ok and isinstance(resultado, list):
        estado["estados"] = resultado
        estado["entidades"] = len(resultado)
        estado["updates"] = resumir_updates(resultado)
    return estado


def resumir_updates(estados):
    """Entidades update.* anunciadas pelo HA:
    nome, instalada, mais nova, disponivel, em
    andamento. So o que o HA anunciou."""
    saida = []
    for ent in estados or []:
        if not isinstance(ent, dict):
            continue
        eid = str(ent.get("entity_id") or "")
        if not eid.startswith("update."):
            continue
        attrs = ent.get("attributes") or {}
        saida.append({
            "entity_id": eid,
            "nome": str(attrs.get("friendly_name")
                        or eid),
            "instalada": str(
                attrs.get("installed_version") or ""),
            "nova": str(attrs.get("latest_version")
                        or ""),
            "disponivel": str(ent.get("state")
                              or "").lower() == "on",
            "em_andamento": bool(
                attrs.get("in_progress")),
            "titulo": str(attrs.get("title") or ""),
        })
    return saida


def _buscar_log(estado, transporte=None,
                transporte_log=None):
    """Texto do log do HA (/api/error_log) ou ''.
    So rede local, token so no cabecalho, nunca no
    retorno. transporte_log(url, token, timeout)
    injetavel; transporte fake de teste tambem vale."""
    cliente = estado.get("cliente")
    if cliente is None or not estado.get("conectado"):
        return ""
    url = cliente.url + "/api/error_log"
    try:
        if transporte_log is not None:
            status, texto = transporte_log(
                url, cliente.token, cliente.timeout)
            return str(texto or "") \
                if int(status or 0) == 200 else ""
        if transporte is not None:
            status, dados, _erro = cliente._chamar(
                "GET", "/api/error_log")
            if status != 200:
                return ""
            if isinstance(dados, str):
                return dados
            if isinstance(dados, dict):
                return str(dados.get("log")
                           or dados.get("texto") or "")
            return ""
        req = urllib.request.Request(
            url, method="GET",
            headers={"Authorization":
                     "Bearer " + str(cliente.token)})
        with urllib.request.urlopen(
                req, timeout=cliente.timeout) as r:
            if r.status != 200:
                return ""
            return r.read(200000).decode(
                "utf-8", "replace")
    except Exception:
        return ""


LIMITE_LOG_BYTES = 5000000


def _buscar_log_completo(estado, transporte=None,
                         transporte_log=None):
    """(texto, truncado, erro). Le o log COMPLETO
    que a API/token permitir (teto alto so pra nao
    travar; se bater no teto, confessa truncado).
    Token so no cabecalho, nunca no retorno."""
    cliente = estado.get("cliente")
    if cliente is None or not estado.get("conectado"):
        return "", False, "HA nao conectado"
    url = cliente.url + "/api/error_log"
    try:
        if transporte_log is not None:
            status, texto = transporte_log(
                url, cliente.token, cliente.timeout)
            if int(status or 0) != 200:
                return "", False, "HTTP %s" % status
            texto = str(texto or "")
            return texto, len(texto) >= \
                LIMITE_LOG_BYTES, ""
        if transporte is not None:
            status, dados, _erro = cliente._chamar(
                "GET", "/api/error_log")
            if status != 200:
                return "", False, "HTTP %s" % status
            if isinstance(dados, str):
                return dados, len(dados) >= \
                    LIMITE_LOG_BYTES, ""
            if isinstance(dados, dict):
                texto = str(dados.get("log")
                            or dados.get("texto") or "")
                return texto, len(texto) >= \
                    LIMITE_LOG_BYTES, ""
            return "", False, "resposta sem texto"
        req = urllib.request.Request(
            url, method="GET",
            headers={"Authorization":
                     "Bearer " + str(cliente.token)})
        with urllib.request.urlopen(
                req, timeout=cliente.timeout) as r:
            if r.status != 200:
                return "", False, "HTTP %s" % r.status
            bruto = r.read(LIMITE_LOG_BYTES + 1)
            truncado = len(bruto) > LIMITE_LOG_BYTES
            return bruto[:LIMITE_LOG_BYTES].decode(
                "utf-8", "replace"), truncado, ""
    except Exception as exc:
        return "", False, type(exc).__name__


_RE_ENTRADA_LOG = re.compile(
    r"^(\d{4}-\d{2}-\d{2})[ T](\d{2}):(\d{2}):"
    r"(\d{2})(?:\.\d+)?\s+"
    r"(DEBUG|INFO|WARNING|ERROR|CRITICAL)\s+"
    r"(?:\([^)]*\)\s+)?\[([^\]]+)\]\s*(.*)$")
_RE_EXCECAO_LOG = re.compile(
    r"^([A-Za-z_][\w.]*(?:Error|Exception|Warning|"
    r"Timeout|Interrupt|Failure))(?::|\s|$)")


def analisar_logs_completo(texto_log):
    """Conta TODOS os erros do log lido, por nivel,
    componente, tipo (assinatura/excecao) e hora.
    Entrada = linha com data/hora/nivel/componente;
    continuacao (traceback) nao vira erro novo.
    Sem log lido: zeros com 'lido': False — nunca
    invento contagem. Exemplos mascarados."""
    texto = str(texto_log or "")
    linhas = texto.splitlines()
    resumo = {"lido": bool(texto.strip()),
              "linhas": len(linhas), "entradas": 0,
              "continuacao": 0, "por_nivel": {},
              "por_hora": {}, "por_componente": {},
              "por_tipo": {}, "excecoes": {},
              "hci0_primeira": "", "hci0_ultima": "",
              "erros_sem_hci0": 0,
              "periodo": ("", ""), "bluetooth": 0,
              "hci0_112": 0, "exemplos": []}
    if not texto.strip():
        return resumo
    primeira = ultima = ""
    for linha in linhas:
        baixo = linha.lower()
        if "bluetooth" in baixo or "hci0" in baixo:
            resumo["bluetooth"] += 1
        if "hci0" in baixo and "-112" in linha:
            resumo["hci0_112"] += 1
        m = _RE_ENTRADA_LOG.match(linha.strip())
        if not m:
            resumo["continuacao"] += 1
            me = _RE_EXCECAO_LOG.match(linha.strip())
            if me:
                nome = me.group(1)
                resumo["excecoes"][nome] = \
                    resumo["excecoes"].get(nome, 0) + 1
            continue
        data, hora, _min, _seg, nivel, comp, msg = \
            m.groups()
        quando = "%s %s:%s:%s" % (data, hora, _min, _seg)
        primeira = primeira or quando
        ultima = quando
        resumo["entradas"] += 1
        for chave, valor in (
                ("por_nivel", nivel),
                ("por_hora", "%s %s:00" % (data, hora))):
            resumo[chave][valor] = \
                resumo[chave].get(valor, 0) + 1
        reg_c = resumo["por_componente"].setdefault(
            comp.strip(),
            {"qtd": 0, "primeira": quando,
             "ultima": quando})
        reg_c["qtd"] += 1
        reg_c["ultima"] = quando
        eh_hci0 = "hci0" in baixo and "-112" in linha
        if eh_hci0:
            resumo["hci0_primeira"] = \
                resumo["hci0_primeira"] or quando
            resumo["hci0_ultima"] = quando
        elif nivel in ("ERROR", "CRITICAL"):
            resumo["erros_sem_hci0"] += 1
        if nivel in ("ERROR", "CRITICAL", "WARNING"):
            assinatura = re.sub(
                r"\b\d[\d.:/-]*\b", "N",
                mascarar(msg).strip())[:90]
            assinatura = re.sub(r"\s+", " ",
                                assinatura)
            if assinatura:
                reg = resumo["por_tipo"].setdefault(
                    assinatura,
                    {"qtd": 0, "primeira": quando,
                     "ultima": quando,
                     "hci0": eh_hci0})
                reg["qtd"] += 1
                reg["ultima"] = quando
            if len(resumo["exemplos"]) < 3 and \
                    nivel in ("ERROR", "CRITICAL"):
                resumo["exemplos"].append(
                    mascarar(linha.strip())[:160])
    resumo["periodo"] = (primeira, ultima)
    return resumo


def _top(contagem, limite=8):
    return sorted((contagem or {}).items(),
                  key=lambda kv: (-kv[1], kv[0])
                  )[:limite]


def texto_erros_completos(resumo, fonte, truncado=False,
                          cobertura=""):
    """Relatorio honesto: fonte, periodo, total
    lido e contagens. So o que foi lido."""
    linhas = ["Erros do Home Assistant, Senhor "
              "(fonte: %s)." % fonte]
    if cobertura:
        linhas.append(cobertura)
    if not resumo.get("lido"):
        linhas.append(
            "Nao li log nenhum nessa fonte — nao "
            "invento contagem.")
        return "\n".join(linhas)
    ini, fim = resumo.get("periodo") or ("", "")
    linhas.append(
        "Cobertura: %d linha(s) lida(s), %d entrada(s) "
        "com data/nivel, %d linha(s) de continuacao"
        "%s%s."
        % (resumo["linhas"], resumo["entradas"],
           resumo["continuacao"],
           ("; periodo %s ate %s" % (ini, fim))
           if ini else "; sem data nas entradas",
           "; ATENCAO: log truncado no teto de "
           "leitura, contagem so ate onde li"
           if truncado else ""))
    niveis = resumo.get("por_nivel") or {}
    if niveis:
        linhas.append("Por nivel: " + ", ".join(
            "%s %d" % (k, v)
            for k, v in _top(niveis, 6)) + ".")
    else:
        linhas.append(
            "Nenhuma entrada com nivel reconhecido "
            "no log lido.")
    if resumo.get("por_hora"):
        linhas.append("Por hora: " + "; ".join(
            "%s: %d" % (k, v) for k, v in sorted(
                resumo["por_hora"].items())) + ".")
    if resumo.get("por_componente"):
        linhas.append(
            "Por componente (qtd, primeira -> "
            "ultima): " + "; ".join(
                "%s: %d (%s -> %s)"
                % (k, v["qtd"], v["primeira"],
                   v["ultima"])
                for k, v in sorted(
                    resumo["por_componente"].items(),
                    key=lambda kv: -kv[1]["qtd"])[:8])
            + ".")
    if resumo.get("por_tipo"):
        linhas.append(
            "Tipos de erro/aviso (qtd, primeira -> "
            "ultima): " + "; ".join(
                "%dx %s (%s -> %s)"
                % (v["qtd"], k, v["primeira"],
                   v["ultima"])
                for k, v in sorted(
                    resumo["por_tipo"].items(),
                    key=lambda kv: -kv[1]["qtd"])[:6])
            + ".")
    if resumo.get("excecoes"):
        linhas.append("Excecoes no traceback: "
                      + "; ".join(
                          "%s: %d" % (k, v)
                          for k, v in _top(
                              resumo["excecoes"], 6))
                      + ".")
    linhas.append(
        "Spam hci0/-112 separado: %d linha(s)%s. "
        "Outros erros (ERROR/CRITICAL sem hci0): "
        "%d. Bluetooth no total: %d linha(s)."
        % (resumo.get("hci0_112") or 0,
           (" (%s -> %s)"
            % (resumo["hci0_primeira"],
               resumo["hci0_ultima"]))
           if resumo.get("hci0_primeira") else "",
           resumo.get("erros_sem_hci0") or 0,
           resumo.get("bluetooth") or 0))
    for exemplo in resumo.get("exemplos") or []:
        linhas.append("Exemplo mascarado: " + exemplo)
    return mascarar("\n".join(linhas))


def analisar_system_log(entradas):
    """system_log/list (WebSocket): agrupa igual ao
    log REST. Cada entrada traz count/first_occurred/
    timestamp quando o HA expoe; sem isso, confesso
    no periodo. Nunca invento."""
    resumo = {"lido": bool(entradas), "linhas": 0,
              "entradas": 0, "continuacao": 0,
              "por_nivel": {}, "por_hora": {},
              "por_componente": {}, "por_tipo": {},
              "excecoes": {}, "periodo": ("", ""),
              "bluetooth": 0, "hci0_112": 0,
              "hci0_primeira": "", "hci0_ultima": "",
              "erros_sem_hci0": 0, "exemplos": []}
    primeira = ultima = ""
    for ent in entradas or []:
        if not isinstance(ent, dict):
            continue
        nome = str(ent.get("name") or "sem nome")
        msg = ent.get("message") or ""
        if isinstance(msg, list):
            msg = " ".join(str(m) for m in msg)
        msg = str(msg)
        nivel = str(ent.get("level") or "").upper()
        try:
            qtd = max(1, int(ent.get("count") or 1))
        except Exception:
            qtd = 1
        def _quando(valor):
            try:
                return time.strftime(
                    "%Y-%m-%d %H:%M:%S",
                    time.localtime(float(valor)))
            except Exception:
                return str(valor or "")[:19]
        ini = _quando(ent.get("first_occurred")
                      or ent.get("timestamp"))
        fim = _quando(ent.get("timestamp")
                      or ent.get("first_occurred"))
        primeira = primeira or ini
        if fim:
            ultima = fim
        resumo["entradas"] += qtd
        resumo["linhas"] += qtd
        if nivel:
            resumo["por_nivel"][nivel] = \
                resumo["por_nivel"].get(nivel, 0) + qtd
        if fim:
            hora = fim[:13] + ":00"
            resumo["por_hora"][hora] = \
                resumo["por_hora"].get(hora, 0) + qtd
        reg_c = resumo["por_componente"].setdefault(
            nome, {"qtd": 0, "primeira": ini,
                   "ultima": fim})
        reg_c["qtd"] += qtd
        reg_c["ultima"] = fim or reg_c["ultima"]
        baixo = (nome + " " + msg).lower()
        eh_hci0 = "hci0" in baixo and "-112" in msg
        if "bluetooth" in baixo or "hci0" in baixo:
            resumo["bluetooth"] += qtd
        if eh_hci0:
            resumo["hci0_112"] += qtd
            resumo["hci0_primeira"] = \
                resumo["hci0_primeira"] or ini
            resumo["hci0_ultima"] = fim
        elif nivel in ("ERROR", "CRITICAL"):
            resumo["erros_sem_hci0"] += qtd
        assinatura = re.sub(
            r"\b\d[\d.:/-]*\b", "N",
            mascarar(msg).strip())[:90]
        if assinatura:
            reg = resumo["por_tipo"].setdefault(
                assinatura, {"qtd": 0, "primeira": ini,
                             "ultima": fim,
                             "hci0": eh_hci0})
            reg["qtd"] += qtd
            reg["ultima"] = fim or reg["ultima"]
        if len(resumo["exemplos"]) < 3 and \
                nivel in ("ERROR", "CRITICAL"):
            resumo["exemplos"].append(mascarar(
                "%s [%s] %s" % (fim, nome, msg))[:160])
    resumo["periodo"] = (primeira, ultima)
    return resumo


def _buscar_log_websocket(estado, transporte_ws=None):
    """Alternativa system_log/list via WebSocket
    com o mesmo token do cofre. Devolve
    (entradas, erro). transporte_ws(url, token,
    timeout) injetavel; sem ele, cliente minimo
    stdlib so pro HA local guardado."""
    cliente = estado.get("cliente")
    if cliente is None or not estado.get("conectado"):
        return None, "HA nao conectado"
    porta = int(estado.get("porta")
                or cliente.porta_atual or 80)
    esquema = "wss" if cliente.esquema == "https" \
        else "ws"
    url = "%s://%s:%d/api/websocket" % (
        esquema, cliente.host, porta)
    if transporte_ws is not None:
        try:
            entradas, erro = transporte_ws(
                url, cliente.token, cliente.timeout)
            return entradas, str(erro or "")
        except Exception as exc:
            return None, type(exc).__name__
    try:
        return _websocket_system_log(
            cliente.host, porta, cliente.token,
            cliente.timeout,
            seguro=(esquema == "wss"))
    except Exception as exc:
        return None, type(exc).__name__


def _websocket_system_log(host, porta, token,
                          timeout=10, seguro=False):
    """Cliente WebSocket minimo (stdlib): handshake,
    auth com token do cofre, system_log/list.
    Frames de texto, ping/pong, fragmentacao
    simples. So host local guardado; token nunca
    sai daqui nem entra em log/relatorio."""
    import base64
    import hashlib
    import socket as _socket
    import struct as _struct
    if seguro:
        import ssl as _ssl
        bruto = _socket.create_connection(
            (host, porta), timeout=timeout)
        sock = _ssl.create_default_context(
            ).wrap_socket(bruto, server_hostname=host)
    else:
        sock = _socket.create_connection(
            (host, porta), timeout=timeout)
    sock.settimeout(timeout)
    try:
        chave = base64.b64encode(
            os.urandom(16)).decode()
        pedido = (
            "GET /api/websocket HTTP/1.1\r\n"
            "Host: %s:%d\r\nUpgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            "Sec-WebSocket-Key: %s\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
            % (host, porta, chave))
        sock.sendall(pedido.encode())
        resposta = b""
        while b"\r\n\r\n" not in resposta:
            parte = sock.recv(4096)
            if not parte:
                return None, "handshake fechou"
            resposta += parte
            if len(resposta) > 16384:
                return None, "handshake grande demais"
        cabeca, resto = resposta.split(b"\r\n\r\n", 1)
        if b" 101" not in cabeca.split(b"\r\n")[0]:
            return None, "handshake recusado"
        esperado = base64.b64encode(hashlib.sha1(
            (chave + "258EAFA5-E914-47DA-95CA-"
             "C5AB0DC85B11").encode()).digest()
            ).decode()
        if esperado.encode() not in cabeca:
            return None, "handshake nao conferiu"
        buffer = [resto]
        def _ler(n):
            while len(buffer[0]) < n:
                parte = sock.recv(65536)
                if not parte:
                    raise ConnectionError("fechou")
                buffer[0] += parte
            saida, buffer[0] = buffer[0][:n], \
                buffer[0][n:]
            return saida
        def _enviar(texto):
            dados = texto.encode()
            mascara = os.urandom(4)
            cab = bytearray([0x81])
            if len(dados) < 126:
                cab.append(0x80 | len(dados))
            elif len(dados) < 65536:
                cab.append(0x80 | 126)
                cab += _struct.pack(">H", len(dados))
            else:
                cab.append(0x80 | 127)
                cab += _struct.pack(">Q", len(dados))
            cab += mascara
            mascarado = bytes(
                b ^ mascara[i % 4]
                for i, b in enumerate(dados))
            sock.sendall(bytes(cab) + mascarado)
        def _receber():
            mensagem = b""
            while True:
                b1, b2 = _ler(2)
                fim = bool(b1 & 0x80)
                opcode = b1 & 0x0F
                tam = b2 & 0x7F
                if tam == 126:
                    tam = _struct.unpack(
                        ">H", _ler(2))[0]
                elif tam == 127:
                    tam = _struct.unpack(
                        ">Q", _ler(8))[0]
                if tam > 20000000:
                    raise ConnectionError("frame grande")
                carga = _ler(tam) if tam else b""
                if opcode == 9:  # ping -> pong
                    mascara = os.urandom(4)
                    cab = bytes([0x8A, 0x80 | len(carga)])
                    sock.sendall(cab + mascara + bytes(
                        b ^ mascara[i % 4] for i, b in
                        enumerate(carga)))
                    continue
                if opcode == 8:
                    raise ConnectionError("ws fechou")
                mensagem += carga
                if fim:
                    return mensagem.decode(
                        "utf-8", "replace")
        # auth_required -> auth -> auth_ok
        for _ in range(4):
            msg = json.loads(_receber())
            if msg.get("type") == "auth_required":
                _enviar(json.dumps(
                    {"type": "auth",
                     "access_token": token}))
            elif msg.get("type") == "auth_ok":
                break
            elif msg.get("type") == "auth_invalid":
                return None, "token recusado no ws"
        else:
            return None, "auth ws nao confirmou"
        _enviar(json.dumps(
            {"id": 1, "type": "system_log/list"}))
        for _ in range(8):
            msg = json.loads(_receber())
            if msg.get("id") == 1 and \
                    msg.get("type") == "result":
                if not msg.get("success"):
                    return None, "system_log/list recusado"
                resultado = msg.get("result")
                return (resultado if isinstance(
                    resultado, list) else []), ""
        return None, "system_log/list sem resposta"
    finally:
        try:
            sock.close()
        except Exception:
            pass


def analisar_logs(texto_log):
    """Resumo honesto do log lido: contagens reais
    de linhas Bluetooth/hci0/-112 e erro, 1 linha
    de exemplo mascarada e cortada. Sem log, zeros
    com 'lido': False — nunca invento."""
    texto = str(texto_log or "")
    if not texto.strip():
        return {"lido": False, "linhas": 0,
                "bluetooth": 0, "hci0_112": 0,
                "erros": 0, "exemplo": ""}
    linhas = texto.splitlines()
    bt = [l for l in linhas
          if "bluetooth" in l.lower()
          or "hci0" in l.lower()]
    hci = [l for l in linhas
           if "hci0" in l.lower() and "-112" in l]
    erros = [l for l in linhas
             if re.search(r"\b(ERROR|CRITICAL|"
                          r"Traceback)\b", l)]
    exemplo = ""
    if hci:
        exemplo = mascarar(hci[-1].strip())[:160]
    elif bt:
        exemplo = mascarar(bt[-1].strip())[:160]
    return {"lido": True, "linhas": len(linhas),
            "bluetooth": len(bt),
            "hci0_112": len(hci),
            "erros": len(erros), "exemplo": exemplo}


def texto_bluetooth(estado, log_resumo=None):
    """Diagnostico simples hci0 -112, sem desativar
    por padrao e sem apresentar como HA caido."""
    linhas = [
        "Bluetooth do servidor, Senhor: o adaptador "
        "interno tá travado/falhando ao parar o scan "
        "(hci0, erro -112, spam no log dele)."]
    if estado.get("conectado"):
        linhas.append(
            "Isso NÃO é o Home Assistant caído: ele "
            "respondeu em %s, porta %d, %d entidades. "
            "Wi-Fi e entidades podem seguir normais."
            % (estado.get("host") or "casa",
               int(estado.get("porta") or 0),
               int(estado.get("entidades") or 0)))
    elif estado.get("causa") == "sem_token":
        linhas.append(
            "Não conferi o HA por dentro: falta o "
            "token (cola na Conversa do PC ou na aba "
            "Casa). O spam do Bluetooth, sozinho, não "
            "prova HA caído.")
    else:
        linhas.append(
            "Não confirmei o HA respondendo agora "
            "(%s) — isso é separado do Bluetooth; "
            "sigo tentando reconectar espaçado."
            % (estado.get("causa") or "sem resposta"))
    if log_resumo and log_resumo.get("lido"):
        linhas.append(
            "No log que li do HA: %d linha(s) de "
            "Bluetooth, %d com hci0/-112."
            % (log_resumo["bluetooth"],
               log_resumo["hci0_112"]))
    linhas.append(
        "Pra resolver SEM desativar (como o senhor "
        "escolheu), na ordem: 1) atualizar o Home "
        "Assistant pela update.* anunciada — diz "
        "'atualiza o home assistant' e depois seu "
        "'sim' pra aquela atualizacao; 2) passive "
        "scan OFF (desligar o scan passivo) so com "
        "seu sim — sem servico anunciado seguro eu "
        "abro a pagina e guio o clique; 3) "
        "reconectar e reler os logs conferindo erro "
        "novo de hci0; 4) se persistir, adaptador "
        "USB Bluetooth bom. Ou diz 'resolve o "
        "bluetooth ate resolver' que eu faco a "
        "sequencia inteira autorizada, passo a "
        "passo, parando se resolver (desativar so "
        "por ultimo, nessa sequencia). Nao desativo, "
        "nao atualizo e nao reinicio nada sem seu "
        "'sim' pra aquela acao.")
    return "\n".join(linhas)


def texto_atualizacoes(estado):
    """Atualizacoes anunciadas pelo HA (update.*)
    ou confissao + guia. Devolve (texto, disponiveis)."""
    if not estado.get("conectado"):
        causa = {
            "sem_token": "falta o token do HA",
            "token_recusado": "o token foi recusado",
            "porta_fechada": "as portas recusaram",
            "fora_da_rede": "nada respondeu na rede",
            "outro_servico": "outro serviço respondeu",
        }.get(estado.get("causa"),
              "não respondeu agora")
        return ("Não conferi as atualizações, "
                "Senhor: %s. Na página dele é "
                "Configurações → Sistema → "
                "Atualizações." % causa), []
    updates = estado.get("updates") or []
    if not updates:
        return ("O HA respondeu (%d entidades, porta "
                "%d), Senhor, mas não anunciou "
                "entidade de atualização pra eu ler. "
                "Confere na página: Configurações → "
                "Sistema → Atualizações. Não invento "
                "versão." % (estado["entidades"],
                             estado["porta"])), []
    linhas = ["Atualizações que o HA anunciou, "
              "Senhor:"]
    disponiveis = []
    for up in updates:
        if up["em_andamento"]:
            linhas.append("- %s: atualizando agora "
                          "(%s)." % (up["nome"],
                                     up["instalada"]
                                     or "?"))
        elif up["disponivel"]:
            disponiveis.append(up)
            linhas.append(
                "- %s: tem atualização %s → %s."
                % (up["nome"],
                   up["instalada"] or "?",
                   up["nova"] or "?"))
        else:
            linhas.append("- %s: em dia (%s)."
                          % (up["nome"],
                             up["instalada"] or "?"))
    if disponiveis:
        linhas.append(
            "Não instalo nada sozinho. Diz 'sim, "
            "atualiza' que eu instalo só a primeira "
            "anunciada (%s) e confiro; ou clica o "
            "senhor em Configurações → Sistema → "
            "Atualizações." % disponiveis[0]["nome"])
    return "\n".join(linhas), disponiveis


# ------------------------------------------------ navegador --
def _runner_padrao(argv, entrada=None, timeout=10):
    import ditado_navegador as _dit
    return _dit._runner_padrao(argv, entrada=entrada,
                               timeout=timeout)


def _which_padrao(nome):
    import ditado_navegador as _dit
    return _dit._which_padrao(nome)


def _rodar(runner, argv):
    try:
        resultado = runner(argv)
    except TypeError:
        try:
            resultado = runner(argv, entrada=None)
        except Exception:
            return 1, "", ""
    except Exception:
        return 1, "", ""
    if isinstance(resultado, tuple):
        codigo = resultado[0] if resultado else 1
        saida = resultado[1] if len(resultado) > 1 \
            else ""
        erro = resultado[2] if len(resultado) > 2 \
            else ""
        return int(codigo or 0), str(saida or ""), \
            str(erro or "")
    return int(resultado or 0), "", ""


def _janela_ativa(runner, which):
    """(programa, titulo) da janela ativa via
    xdotool, ou ('','') sem como conferir."""
    if not which("xdotool"):
        return "", ""
    codigo, classe, _e = _rodar(runner, [
        "xdotool", "getactivewindow",
        "getwindowclassname"])
    if codigo != 0:
        return "", ""
    _c, titulo, _e2 = _rodar(runner, [
        "xdotool", "getactivewindow",
        "getwindowname"])
    return (classe or "").strip()[:60], \
        (titulo or "").strip()[:160]


_NAVEGADORES = ("firefox", "chrome", "chromium",
                "brave", "opera", "vivaldi", "edge",
                "librewolf", "waterfox", "navigator",
                "browser")


def _eh_navegador(programa, titulo):
    texto = _norm("%s %s" % (programa, titulo))
    return any(n in texto for n in _NAVEGADORES)


def _titulo_eh_ha(titulo, host=""):
    t = _norm(titulo)
    return "home assistant" in t or (
        bool(host) and _norm(host) in t)


def focar_janela_ha(runner=None, which=None,
                    host=""):
    """Foca a janela do HA ja aberta (xdotool
    search + windowactivate) e CONFERE a janela
    ativa depois. Devolve dict; sem conferir, nao
    afirma foco."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    if not which("xdotool"):
        return {"focado": False, "conferido": False,
                "titulo": "", "motivo": "sem xdotool"}
    for padrao in ("Home Assistant", host or ""):
        if not padrao:
            continue
        codigo, saida, _e = _rodar(runner, [
            "xdotool", "search", "--name", padrao])
        ids = [l.strip() for l in
               str(saida or "").splitlines()
               if l.strip()]
        if codigo != 0 or not ids:
            continue
        _rodar(runner, ["xdotool", "windowactivate",
                        ids[0]])
        programa, titulo = _janela_ativa(runner,
                                         which)
        if _titulo_eh_ha(titulo, host) and \
                _eh_navegador(programa, titulo):
            return {"focado": True,
                    "conferido": True,
                    "titulo": titulo, "motivo": ""}
        return {"focado": False, "conferido": False,
                "titulo": titulo,
                "motivo": "janela ativa nao conferiu "
                          "como HA no navegador"}
    return {"focado": False, "conferido": False,
            "titulo": "",
            "motivo": "nenhuma janela do HA achada"}


def abrir_url(url, abridor=None, runner=None,
              which=None, dormir=None, host="",
              dominio=""):
    """Abre a URL no navegador do PC e confere a
    janela ativa (titulo). Nunca digita senha/
    token: so abre o endereco. Devolve dict."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    dormir = dormir or time.sleep
    abriu = False
    try:
        if abridor is not None:
            abriu = bool(abridor(url))
        elif which("xdg-open"):
            codigo, _s, _e = _rodar(
                runner, ["xdg-open", url])
            abriu = codigo == 0
        else:
            import webbrowser as _wb
            abriu = bool(_wb.open(url))
    except Exception:
        abriu = False
    if not abriu:
        return {"abriu": False, "conferido": False,
                "titulo": "",
                "motivo": "navegador nao aceitou abrir"}
    dormir(1.2)
    programa, titulo = _janela_ativa(runner, which)
    conferido = False
    if _eh_navegador(programa, titulo):
        if host and _titulo_eh_ha(titulo, host):
            conferido = True
        elif dominio and _norm(dominio) in _norm(
                titulo):
            conferido = True
        elif not host and not dominio:
            conferido = True
    return {"abriu": True, "conferido": conferido,
            "titulo": titulo,
            "motivo": "" if conferido else
            "abri, mas o titulo da janela ativa nao "
            "conferiu a pagina"}


def rolar_pagina(runner=None, which=None, host="",
                 dominio=""):
    """Rola 1x (Page_Down) SO com foco conferido
    na pagina certa; confere o titulo depois.
    Uma acao por vez."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    programa, titulo = _janela_ativa(runner, which)
    ok_foco = _eh_navegador(programa, titulo) and (
        _titulo_eh_ha(titulo, host) if host else
        (_norm(dominio) in _norm(titulo)
         if dominio else True))
    if not ok_foco:
        return {"rolou": False, "conferido": False,
                "titulo": titulo,
                "motivo": "foco nao conferido; nao "
                          "rolei nem cliquei"}
    codigo, _s, _e = _rodar(
        runner, ["xdotool", "key", "Page_Down"])
    _p2, titulo2 = _janela_ativa(runner, which)
    return {"rolou": codigo == 0,
            "conferido": bool(titulo2) and
            _norm(titulo2) == _norm(titulo),
            "titulo": titulo2, "motivo": ""}


def clicar_seguro(descricao="", runner=None,
                  which=None, localizador=None):
    """Clique so com foco conferido E botao
    localizado com seguranca. Sem localizador
    confiavel (padrao), recusa: nada de coordenada
    cega. localizador() -> (x, y) ou None."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    programa, titulo = _janela_ativa(runner, which)
    if not _eh_navegador(programa, titulo):
        return {"clicou": False,
                "motivo": "foco nao conferido como "
                          "navegador; nao cliquei"}
    ponto = None
    if localizador is not None:
        try:
            ponto = localizador(descricao)
        except Exception:
            ponto = None
    if not ponto:
        return {"clicou": False,
                "motivo": "nao localizei o botao com "
                          "seguranca; nao cliquei as "
                          "cegas — guio o senhor"}
    x, y = int(ponto[0]), int(ponto[1])
    codigo, _s, _e = _rodar(runner, [
        "xdotool", "mousemove", str(x), str(y),
        "click", "1"])
    return {"clicou": codigo == 0, "motivo": ""}


def detectar_bloqueio(titulo="", texto_lido=""):
    """Login/captcha/permissao/download na pagina:
    parar e perguntar. '' se nada disso lido."""
    texto = _norm("%s %s" % (titulo, texto_lido))
    if re.search(r"\b(captcha|nao sou um robo|"
                 r"verifique que voce e humano)\b",
                 texto):
        return "captcha"
    if re.search(r"\b(login|entrar na conta|senha|"
                 r"sign in|log in)\b", texto) and \
            re.search(r"\b(senha|password|usuario|"
                      r"email)\b", texto):
        return "login"
    if re.search(r"\b(permitir notificacoes|"
                 r"allow notifications|baixar o "
                 r"arquivo|download do arquivo)\b",
                 texto):
        return "permissao/download"
    return ""


# ------------------------------------------------ print + OCR --
def _capturar_padrao(destino):
    import captura_pc as _cap
    resultado = _cap.capturar_pc(destino)
    if resultado.get("ok"):
        return True, ""
    return False, resultado.get("frase") or ""


def _ocr_padrao(caminho, runner=None, which=None):
    """Texto OCR real (tesseract descoberto) ou
    None se indisponivel/falhar. Nunca inventa."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    if not which("tesseract"):
        return None
    codigo, saida, _e = _rodar(
        runner, ["tesseract", caminho, "stdout"])
    if codigo != 0 or not str(saida or "").strip():
        return None
    return str(saida)


def _resumo_ocr(texto_ocr):
    """Achados so do texto realmente lido: linhas
    com erro/bluetooth/atualizacao, mascaradas."""
    linhas = [l.strip() for l in
              str(texto_ocr or "").splitlines()
              if l.strip()]
    achados = []
    for linha in linhas:
        baixo = _norm(linha)
        if re.search(r"\b(erro|error|falha|failed|"
                     r"bluetooth|hci0|atualizacao|"
                     r"update|aviso|warning)\b",
                     baixo):
            achados.append(mascarar(linha)[:140])
        if len(achados) >= 3:
            break
    return achados


def _url_ha(estado, rota=""):
    cliente = estado.get("cliente")
    if cliente is None or not cliente.host:
        return ""
    porta = int(estado.get("porta")
                or cliente.porta_atual or 80)
    # Porta 80 = sem porta na URL (jeito dele);
    # 8123 aparece explicita. Nunca token na URL.
    base = "%s://%s" % (cliente.esquema or "http",
                        cliente.host)
    if porta not in (80, 443):
        base += ":%d" % porta
    return base + (rota or "")


# ------------------------------------------------ API direta extra --
ARQUIVO_AJUDA = "casa_pagina_ajuda.json"
COOLDOWN_AJUDA_S = 1800


def _resumo_estados(estados):
    ligadas = tvs = 0
    ble = []
    for ent in estados or []:
        if not isinstance(ent, dict):
            continue
        eid = str(ent.get("entity_id") or "")
        estado = str(ent.get("state") or "").lower()
        if estado in ("on", "playing", "home",
                      "open", "unlocked"):
            ligadas += 1
        if eid.startswith("media_player."):
            tvs += 1
        attrs = ent.get("attributes") or {}
        blob = _norm(eid + " " + str(
            attrs.get("friendly_name") or "") + " "
            + str(attrs.get("device_class") or ""))
        if re.search(r"\b(bluetooth|ble|beacon)\b",
                     blob):
            nome = str(attrs.get("friendly_name")
                       or eid)
            if nome not in ble:
                ble.append(nome[:60])
    return {"ligadas": ligadas, "tvs": tvs,
            "ble": ble[:8]}


def info_api_extra(estado, transporte=None):
    """Versao do HA + integracoes Bluetooth SE a
    API oficial expuser. Nao expôs = None e quem
    chama confessa 'a API nao mostra isso'."""
    info = {"versao": "",
            "integracoes_bluetooth": None}
    cliente = estado.get("cliente")
    if cliente is None or not estado.get("conectado"):
        return info
    try:
        status, dados, _e = cliente._chamar(
            "GET", "/api/config")
        if status == 200 and isinstance(dados, dict):
            info["versao"] = str(
                dados.get("version") or "")[:30]
    except Exception:
        pass
    try:
        status, dados, _e = cliente._chamar(
            "GET", "/api/config/config_entries/entry")
        if status == 200 and isinstance(dados,
                                        list):
            info["integracoes_bluetooth"] = [
                {"dominio": str(
                    e.get("domain") or ""),
                 "titulo": str(
                     e.get("title") or "")[:60],
                 "estado": str(
                     e.get("state") or "")[:30]}
                for e in dados
                if isinstance(e, dict) and re.search(
                    r"bluetooth|ble",
                    str(e.get("domain") or ""),
                    re.IGNORECASE)][:6]
    except Exception:
        pass
    return info


def texto_mapa_bluetooth(estado, nomes=None,
                         log_resumo=None, info=None):
    """Mapa explicado na linguagem do Senhor. Nome
    so o conferido (API/print lido); sem leitura,
    confessa que nao leu nomes."""
    linhas = [
        "Esse mapa, Senhor, é assim: no meio fica "
        "o adaptador Bluetooth do servidor da casa; "
        "ao redor, os aparelhos Bluetooth/BLE que "
        "ele está ouvindo; as linhas mostram quem "
        "ele ouve/conecta; e os anúncios são os "
        "sinais que os aparelhos mandam pra serem "
        "descobertos.",
        "Mapa bonito aberto NÃO prova adaptador "
        "saudável: o erro hci0 -112 é o adaptador "
        "interno travando ao parar a procura "
        "(scan), mesmo com o mapa aberto na tela."]
    nomes = [n for n in (nomes or []) if n]
    if nomes:
        linhas.append(
            "Nomes que conferi pela API: %s."
            % ", ".join(nomes[:6]))
    else:
        linhas.append(
            "Não li os nomes dos aparelhos do mapa "
            "— a API não me mostrou nomes BLE "
            "conferidos e eu não invento nome de "
            "print que não li.")
    if info is not None and info.get(
            "integracoes_bluetooth") is None and \
            estado.get("conectado"):
        linhas.append(
            "A API não mostra as integrações "
            "Bluetooth pra mim aqui; o fallback é "
            "a página/print em Configurações → "
            "Dispositivos e serviços → Bluetooth.")
    elif info and info.get("integracoes_bluetooth"):
        linhas.append(
            "Integrações Bluetooth que a API "
            "mostrou: %s." % "; ".join(
                "%s (%s)" % (i["titulo"]
                             or i["dominio"],
                             i["estado"] or "?")
                for i in info[
                    "integracoes_bluetooth"]))
    return "\n".join(linhas)


# ------------------------------------------------ headless leve --
_NAVEGADORES_HEADLESS = (
    "chromium", "chromium-browser", "google-chrome",
    "google-chrome-stable", "brave-browser",
    "microsoft-edge", "firefox")


def descobrir_headless(which=None):
    """Navegador oculto JA instalado (leve, sem
    baixar nada). '' se nenhum: nao baixo pesado
    sem sim dele."""
    which = which or _which_padrao
    for nome in _NAVEGADORES_HEADLESS:
        try:
            caminho = which(nome)
        except Exception:
            caminho = None
        if caminho:
            return nome
    return ""


def capturar_headless(url, destino, runner=None,
                      which=None):
    """Print headless com sessao separada (perfil
    temporario apagado depois), sem senha digitada,
    timeout e fechamento pelo proprio comando.
    Devolve (ok, frase). Login/captcha: a pagina
    vai mostrar login e quem chama confessa; eu
    nao entro em conta nenhuma."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    nome = descobrir_headless(which)
    if not nome:
        return False, (
            "não achei navegador oculto leve já "
            "instalado; não baixei nada sem seu sim")
    perfil = tempfile.mkdtemp(
        prefix="ultron-headless-")
    try:
        if nome == "firefox":
            argv = [nome, "-headless", "-profile",
                    perfil, "-screenshot", destino,
                    "-window-size=1280,900", url]
        else:
            argv = [nome, "--headless=new",
                    "--disable-gpu",
                    "--user-data-dir=" + perfil,
                    "--window-size=1280,900",
                    "--virtual-time-budget=8000",
                    "--screenshot=" + destino, url]
        try:
            resultado = runner(argv, timeout=25)
        except TypeError:
            resultado = runner(argv)
        except Exception:
            return False, "navegador oculto tropeçou"
        codigo = resultado[0] if isinstance(
            resultado, tuple) and resultado else 1
        try:
            tamanho = os.path.getsize(destino)
        except Exception:
            tamanho = 0
        if int(codigo or 0) != 0 or tamanho <= 0:
            return False, (
                "navegador oculto não gerou print "
                "conferível")
        return True, ""
    finally:
        # Fecha e limpa a sessao separada: sem
        # processo zumbi nosso, sem perfil guardado.
        try:
            import shutil as _sh
            _sh.rmtree(perfil, ignore_errors=True)
        except Exception:
            pass


# ------------------------------------------------ ajuda pra Muse --
def mensagem_ajuda_muse(estado, updates=None,
                        tentativas=None,
                        falta_sim=""):
    """Mensagem pro Telegram do dono comecando
    EXATAMENTE com o pedido pra Muse. Sem segredo,
    sem token, sem print sensivel."""
    if estado.get("conectado"):
        ha = ("HA conectado, %d entidades, porta "
              "%d" % (estado["entidades"],
                      estado["porta"]))
    else:
        ha = ("HA não confirmado (%s)"
              % (estado.get("causa")
                 or "sem resposta"))
    if updates:
        up = "updates vistos: " + "; ".join(
            "%s %s→%s" % (u["nome"],
                          u["instalada"] or "?",
                          u["nova"] or "?")
            for u in updates[:3])
    else:
        up = "updates não vistos/anunciados pra mim"
    tentou = "; ".join(tentativas or []) or \
        "reconectar e reler pela API"
    return mascarar(
        "MUSE: preciso de ajuda com o Bluetooth "
        "do Home Assistant. Sintoma: adaptador "
        "interno hci0 erro -112 ao parar o scan "
        "(spam no log do servidor). %s. %s. Já "
        "tentei: %s. Falta sim do Senhor pra: %s. "
        "Não desativei nem atualizei nada."
        % (ha, up, tentou,
           falta_sim or "atualizar HA, reiniciar "
                        "servidor ou desativar "
                        "integração"))


def pode_pedir_ajuda(pasta=None, agora_ts=None):
    """1 pedido por episodio/cooldown, sem spam."""
    agora_ts = time.time() if agora_ts is None \
        else float(agora_ts)
    try:
        with open(os.path.join(_pasta_dados(pasta),
                               ARQUIVO_AJUDA),
                  encoding="utf-8") as f:
            dados = json.load(f)
        ultimo = float(dados.get("ultimo_pedido")
                       or 0)
    except Exception:
        ultimo = 0.0
    return (agora_ts - ultimo
            >= COOLDOWN_AJUDA_S), ultimo


def registrar_ajuda(pasta=None, agora_ts=None):
    agora_ts = time.time() if agora_ts is None \
        else float(agora_ts)
    caminho = os.path.join(_pasta_dados(pasta),
                           ARQUIVO_AJUDA)
    try:
        fd = os.open(caminho, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"ultimo_pedido": agora_ts}, f)
        return True
    except Exception:
        return False

# ------------------------------------------------ rotas aprendidas --
ARQUIVO_ROTAS = "casa_rotas_aprendidas.json"
# Tarefa -> (API preferida, caminho no navegador).
# So vira rota aprendida quando mostrada/executada
# de verdade; aqui e so o catalogo conhecido.
ROTAS_CONHECIDAS = {
    "reiniciar_ha": (
        "homeassistant.restart",
        "Configurações → Sistema → Reiniciar"),
    "reiniciar_host": (
        "hassio.host_reboot",
        "Configurações → Sistema → Reiniciar o host"),
    "atualizacoes": (
        "GET /api/states (update.*) + update.install",
        "Configurações → Sistema → Atualizações"),
    "entidades": (
        "GET /api/states",
        "Configurações → Dispositivos e serviços → "
        "Entidades"),
    "ligadas": (
        "GET /api/states",
        "Visão geral do Home Assistant"),
    "logs": (
        "GET /api/error_log",
        "Configurações → Sistema → Logs"),
    "bluetooth": (
        "GET /api/states + /api/error_log",
        "Configurações → Dispositivos e serviços → "
        "Bluetooth"),
    "inventario": (
        "GET /api/states + /api/services + /api/config",
        "Configurações → Dispositivos e serviços"),
    "automacoes_cenas": (
        "GET /api/states (automation.*/scene.*)",
        "Configurações → Automações e cenas"),
    "historico": (
        "GET /api/history/period",
        "Histórico do Home Assistant"),
    "updates_backup": (
        "GET /api/states (update.*/backup)",
        "Configurações → Sistema → Atualizações"),
    "entidade_controlar": (
        "POST /api/services/<dominio>/turn_on|turn_off",
        "Visão geral → entidade → ligar/desligar"),
}


def carregar_rotas(pasta=None):
    try:
        with open(os.path.join(_pasta_dados(pasta),
                               ARQUIVO_ROTAS),
                  encoding="utf-8") as f:
            dados = json.load(f)
        rotas = dados.get("rotas") if isinstance(
            dados, dict) else {}
        return rotas if isinstance(rotas, dict) else {}
    except Exception:
        return {}


def registrar_rota(tarefa, pasta=None, fonte="",
                   confianca="alta", agora=None):
    """Grava a rota aprendida em estado local fora
    do zip (preservado no update). Sem segredo nem
    conteudo pessoal: so tarefa/API/caminho/data/
    fonte/confianca. Devolve True se gravou."""
    conhecida = ROTAS_CONHECIDAS.get(tarefa)
    if not conhecida:
        return False
    rotas = carregar_rotas(pasta)
    anterior = rotas.get(tarefa) or {}
    quando = time.strftime(
        "%Y-%m-%d %H:%M", time.localtime(
            agora if agora is not None else time.time()))
    rotas[tarefa] = {
        "api": conhecida[0],
        "caminho_navegador": conhecida[1],
        "aprendida_em": anterior.get("aprendida_em")
        or quando,
        "ultima_vez": quando,
        "fonte": str(fonte or "comando do Senhor")[:80],
        "confianca": str(confianca or "alta")[:20],
        "usos": int(anterior.get("usos") or 0) + 1,
    }
    caminho = os.path.join(_pasta_dados(pasta),
                           ARQUIVO_ROTAS)
    try:
        fd = os.open(caminho, os.O_WRONLY | os.O_CREAT
                     | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump({"rotas": rotas}, f,
                      ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def tem_rota(tarefa, pasta=None):
    return tarefa in carregar_rotas(pasta)


def texto_rotas(pasta=None):
    rotas = carregar_rotas(pasta)
    if not rotas:
        return ("Ainda não gravei rota aprendida da "
                "casa/navegador, Senhor. Quando eu "
                "mostrar um caminho na página e existir "
                "comando direto equivalente, gravo aqui "
                "e nas próximas prefiro o direto, sem "
                "navegador. Diz 'procura o botão de "
                "reiniciar sem reiniciar' ou 'lista as "
                "entidades do home assist' que eu "
                "começo a aprender.")
    linhas = ["O que já aprendi da casa/navegador, "
              "Senhor (prefiro o direto, sem "
              "navegador; página é reserva):"]
    for tarefa in sorted(rotas):
        rota = rotas[tarefa] or {}
        linhas.append(
            "- %s: direto via %s (reserva: %s; "
            "aprendido %s, confiança %s, %d uso(s))."
            % (tarefa, rota.get("api") or "?",
               rota.get("caminho_navegador") or "?",
               rota.get("aprendida_em") or "?",
               rota.get("confianca") or "?",
               int(rota.get("usos") or 0)))
    return "\n".join(linhas)


def _causa_curta(causa):
    return {
        "sem_token": "falta o token do HA",
        "token_recusado": "o token foi recusado",
        "porta_fechada": "as portas recusaram",
        "fora_da_rede": "nada respondeu na rede "
                        "(fora da rede ou desligado)",
        "outro_servico": "outro serviço respondeu",
        "endereco_invalido": "endereço guardado "
                             "não serve",
        "servico_nao_anunciado": "o HA não anunciou "
                                 "esse serviço",
    }.get(causa or "", "não respondeu agora")


def _servico_anunciado(estado, dominio, servico):
    """True/False/None: None = nao consegui ler a
    lista de servicos (quem chama confessa e nao
    chama as cegas). So chamo o anunciado."""
    cliente = estado.get("cliente")
    if cliente is None:
        return None
    try:
        import casa_ha as _casa
        anunciados = _casa.servicos_anunciados(cliente)
    except Exception:
        return None
    if anunciados is None:
        return None
    return ("%s.%s" % (dominio, servico)) in anunciados


# ------------------------------------------------ navegador (acoes) --
_TECLAS_NAV = {
    "rolar_baixo": "Page_Down",
    "rolar_cima": "Page_Up",
    "voltar": "alt+Left",
    "avancar": "alt+Right",
    "recarregar": "ctrl+r",
    "nova_aba": "ctrl+t",
    "fechar_aba": "ctrl+w",
}
_ROTULO_NAV = {
    "rolar_baixo": "Rolei a página pra baixo",
    "rolar_cima": "Rolei a página pra cima",
    "voltar": "Voltei a página",
    "avancar": "Avancei a página",
    "recarregar": "Recarreguei a página",
    "nova_aba": "Abri uma nova aba",
    "fechar_aba": "Fechei a aba",
    "trocar_aba": "Troquei de aba",
}


def focar_navegador(runner=None, which=None):
    """Foca uma janela de navegador ja aberta
    (xdotool search por classe) e CONFERE a janela
    ativa. Sem conferir, nao afirma foco."""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    programa, titulo = _janela_ativa(runner, which)
    if _eh_navegador(programa, titulo):
        return {"focado": True, "conferido": True,
                "titulo": titulo, "motivo": ""}
    if not which("xdotool"):
        return {"focado": False, "conferido": False,
                "titulo": titulo, "motivo": "sem xdotool"}
    for classe in ("firefox", "chrome", "chromium",
                   "brave", "opera", "vivaldi",
                   "librewolf", "navigator"):
        codigo, saida, _e = _rodar(runner, [
            "xdotool", "search", "--class", classe])
        ids = [l.strip() for l in
               str(saida or "").splitlines()
               if l.strip()]
        if codigo != 0 or not ids:
            continue
        _rodar(runner, ["xdotool", "windowactivate",
                        ids[0]])
        programa, titulo = _janela_ativa(runner,
                                         which)
        if _eh_navegador(programa, titulo):
            return {"focado": True, "conferido": True,
                    "titulo": titulo, "motivo": ""}
        return {"focado": False, "conferido": False,
                "titulo": titulo,
                "motivo": "janela ativa nao conferiu "
                          "como navegador"}
    return {"focado": False, "conferido": False,
            "titulo": titulo,
            "motivo": "nenhuma janela de navegador "
                      "achada"}


def _ajuda_bloqueio(resultado, bloqueio, pasta=None,
                   agora=None):
    """Login/captcha: para, nao digita nada, pede
    ajuda pra Muse no Telegram 1x/episodio."""
    pode, _ult = pode_pedir_ajuda(pasta=pasta,
                                  agora_ts=agora)
    if pode:
        resultado["mensagem_muse"] = mascarar(
            "MUSE: preciso de ajuda com o navegador. "
            "Parei numa página de %s e não digitei "
            "senha/código nenhum. O Senhor precisa "
            "entrar/resolver aí; depois eu sigo da "
            "página aberta." % bloqueio)
        registrar_ajuda(pasta=pasta, agora_ts=agora)
        return ("Pedi ajuda pra Muse no seu "
                "Telegram (1x, sem segredo).")
    return ("Já pedi ajuda pra Muse há pouco "
            "(cooldown, sem spam).")


def _executar_navegador(pedido, resultado, cfg=None,
                        pasta=None, runner=None,
                        which=None, abridor=None,
                        capturar=None, enviar_foto=None,
                        postar_correio=None, ocr=None,
                        dormir=None, origem="conversa",
                        agora=None):
    sub = pedido.get("subacao") or ""
    runner = runner or _runner_padrao
    which = which or _which_padrao
    dormir = dormir or time.sleep
    if sub == "digitar_sem_texto":
        resultado["texto"] = (
            "Dita o texto, Senhor: 'digita no "
            "navegador sem enviar: oi' ou 'digita oi "
            "na página e envia'.")
        resultado["ok"] = True
        resultado["diario"] = "Ditado sem texto."
        return resultado
    if sub == "focar":
        foco = focar_navegador(runner, which)
        if foco.get("conferido"):
            resultado["texto"] = (
                "Navegador na frente, Senhor — janela "
                "conferida pelo título (%s)."
                % foco["titulo"][:60])
            resultado["ok"] = True
            resultado["foco_conferido"] = True
        elif pedido.get("abrir_se_preciso"):
            abertura = abrir_url(
                "about:blank", abridor=abridor,
                runner=runner, which=which,
                dormir=dormir)
            resultado["foco_conferido"] = bool(
                abertura.get("conferido"))
            resultado["ok"] = bool(abertura.get("abriu"))
            resultado["texto"] = (
                "Abri o navegador, Senhor%s."
                % (", título conferido"
                   if abertura.get("conferido") else
                   ", mas não conferi o título da "
                   "janela (%s) — não cliquei em nada"
                   % (abertura.get("motivo") or "?")))
        else:
            resultado["texto"] = (
                "Não foquei o navegador, Senhor: %s. "
                "Não cliquei nem digitei às cegas."
                % (foco.get("motivo") or "sem foco"))
        resultado["diario"] = (
            "Focar navegador: conferido %s."
            % resultado["foco_conferido"])
        return resultado
    # Demais acoes: foco conferido ou nada feito.
    programa, titulo = _janela_ativa(runner, which)
    if not _eh_navegador(programa, titulo):
        resultado["texto"] = (
            "A janela em foco não conferiu como "
            "navegador, Senhor (%s) — não fiz nada às "
            "cegas. Diz 'foca o navegador' ou clica "
            "na página e manda de novo."
            % (titulo[:60] or "sem título"))
        resultado["diario"] = (
            "Navegador %s: foco nao conferido, nada "
            "feito." % sub)
        return resultado
    resultado["foco_conferido"] = True
    bloqueio = detectar_bloqueio(titulo)
    if bloqueio and sub not in ("voltar", "fechar_aba",
                                "trocar_aba",
                                "print_pagina"):
        extra = _ajuda_bloqueio(resultado, bloqueio,
                                pasta=pasta,
                                agora=agora)
        resultado["texto"] = (
            "Parei, Senhor: a página parece %s. Não "
            "digito senha/código nem aceito termos — "
            "entra o senhor aí e me chama de novo. %s"
            % (bloqueio, extra))
        resultado["ok"] = True
        resultado["diario"] = (
            "Navegador parou em %s; nada digitado."
            % bloqueio)
        return resultado
    if sub == "print_pagina":
        extra, enviado, postado = _print_e_ocr(
            quer_print=True, quer_ler=False,
            foco_conferido=True, capturar=capturar,
            enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            runner=runner, which=which)
        resultado["enviado"] = enviado
        resultado["postado"] = postado
        resultado["texto"] = mascarar(
            "Print da página, Senhor — foco "
            "conferido (%s).\n%s"
            % (titulo[:60], "\n".join(extra)))
        resultado["ok"] = bool(enviado or postado)
        resultado["diario"] = (
            "Print da pagina: enviado %s, correio %s."
            % (enviado, postado))
        return resultado
    if sub == "digitar":
        ditado = pedido.get("texto_ditado") or ""
        if _SEGREDO_DITADO.search(ditado):
            resultado["texto"] = (
                "Isso parece senha/key/token, Senhor "
                "— nunca digito segredo no navegador. "
                "Digita o senhor aí.")
            resultado["ok"] = True
            resultado["diario"] = (
                "Ditado recusado: parecia segredo.")
            return resultado
        try:
            import ditado_navegador as _dit
            res = _dit.escrever_e_enviar(
                ditado, runner=runner, which=which,
                dormir=dormir,
                enviar=bool(pedido.get("enter")))
        except Exception:
            res = {"ok": False, "frase": ""}
        resultado["ok"] = bool(res.get("ok"))
        if res.get("ok"):
            resultado["texto"] = (
                "%s, Senhor. Foco do navegador "
                "conferido (%s)."
                % ("Escrevi e enviei (Enter)"
                   if pedido.get("enter") else
                   "Escrevi sem enviar",
                   titulo[:60]))
        else:
            resultado["texto"] = (
                res.get("frase") or
                "Não consegui escrever, Senhor — "
                "confere o campo focado e manda de "
                "novo.")
        # Diario so metadado: N caracteres, sem texto.
        resultado["diario"] = (
            "Ditado navegador: %d caracteres, enter "
            "%s, ok %s." % (len(ditado),
                            bool(pedido.get("enter")),
                            resultado["ok"]))
        return resultado
    if sub == "clicar":
        coordenada = pedido.get("coordenada")
        descricao = pedido.get("descricao") or ""
        if coordenada:
            clique = clicar_seguro(
                descricao, runner=runner, which=which,
                localizador=lambda _d: (
                    int(coordenada[0]),
                    int(coordenada[1])))
        else:
            clique = clicar_seguro(
                descricao, runner=runner, which=which,
                localizador=None)
        _p2, titulo2 = _janela_ativa(runner, which)
        resultado["ok"] = bool(clique.get("clicou"))
        if clique.get("clicou"):
            resultado["texto"] = (
                "Cliquei em %s, Senhor — foco "
                "conferido antes; título agora: %s."
                % (descricao or "coordenada ditada",
                   titulo2[:60] or "não lido"))
        else:
            resultado["texto"] = (
                "Não cliquei, Senhor: %s. Me diz a "
                "coordenada ('clica em 500 300 na "
                "página') ou clica o senhor aí."
                % (clique.get("motivo") or "?"))
        resultado["diario"] = (
            "Clique navegador (%s): clicou %s."
            % (descricao[:40], resultado["ok"]))
        return resultado
    tecla = _TECLAS_NAV.get(sub)
    if sub == "trocar_aba":
        if pedido.get("numero"):
            tecla = "ctrl+%d" % int(pedido["numero"])
        elif pedido.get("direcao") == "anterior":
            tecla = "ctrl+shift+Tab"
        else:
            tecla = "ctrl+Tab"
    if not tecla:
        resultado["texto"] = (
            "Não conheço essa ação do navegador, "
            "Senhor — não fiz nada.")
        return resultado
    if not which("xdotool"):
        resultado["texto"] = (
            "Falta o xdotool aqui, Senhor — sem ele "
            "não mexo no navegador. Quer que eu "
            "instale do apt oficial? Diz 'sim'.")
        resultado["diario"] = (
            "Navegador %s: sem xdotool." % sub)
        return resultado
    codigo, _s, _e = _rodar(
        runner, ["xdotool", "key", "--clearmodifiers",
                 tecla])
    dormir(0.4)
    programa2, titulo2 = _janela_ativa(runner, which)
    segue_nav = _eh_navegador(programa2, titulo2)
    resultado["ok"] = codigo == 0
    rotulo = _ROTULO_NAV.get(sub, "Fiz a ação")
    if codigo != 0:
        resultado["texto"] = (
            "Tentei, Senhor, mas a tecla não foi "
            "(%s) — não confirmo a ação." % tecla)
    elif titulo2 and _norm(titulo2) != _norm(titulo):
        resultado["texto"] = (
            "%s, Senhor — título mudou pra: %s."
            % (rotulo, titulo2[:60]))
    elif segue_nav:
        resultado["texto"] = (
            "%s, Senhor — foco do navegador seguiu "
            "conferido (%s); o efeito visual em si "
            "não confirmo só pelo título. Diz "
            "'print da página' que eu mostro."
            % (rotulo, titulo2[:60] or titulo[:60]))
    else:
        resultado["texto"] = (
            "%s, Senhor — depois a janela ativa não "
            "conferiu como navegador (%s); confesso "
            "que não conferi o efeito."
            % (rotulo, titulo2[:60] or "sem título"))
    resultado["diario"] = (
        "Navegador %s: tecla %s, ok %s, titulo "
        "mudou %s." % (sub, tecla, resultado["ok"],
                       bool(titulo2) and _norm(titulo2)
                       != _norm(titulo)))
    return resultado


# ------------------------------------------------ HA direto --
def _texto_entidades(estado, so_ligadas=False):
    estados = estado.get("estados") or []
    linhas = []
    ligadas = []
    for ent in estados:
        if not isinstance(ent, dict):
            continue
        eid = str(ent.get("entity_id") or "")
        nome = str((ent.get("attributes") or {}).get(
            "friendly_name") or eid)
        valor = str(ent.get("state") or "?")
        if valor.lower() in ("on", "playing", "home",
                             "open", "unlocked"):
            ligadas.append((nome, eid, valor))
        linhas.append((nome, eid, valor))
    if so_ligadas:
        if not ligadas:
            return ("Nenhuma entidade ligada agora, "
                    "Senhor — conferi %d entidades "
                    "direto no HA." % len(linhas))
        texto = ["Ligadas agora, Senhor (%d de %d "
                 "entidades):" % (len(ligadas),
                                  len(linhas))]
        for nome, eid, valor in ligadas[:30]:
            texto.append("- %s (%s): %s"
                         % (nome, eid, valor))
        if len(ligadas) > 30:
            texto.append("- … e mais %d."
                         % (len(ligadas) - 30))
        return "\n".join(texto)
    texto = ["Entidades do assistente da casa, "
             "Senhor: %d no total, %d ligada(s)."
             % (len(linhas), len(ligadas))]
    for nome, eid, valor in linhas[:30]:
        texto.append("- %s (%s): %s" % (nome, eid,
                                        valor))
    if len(linhas) > 30:
        texto.append("- … e mais %d (diz o nome "
                     "que eu ligo/desligo direto)."
                     % (len(linhas) - 30))
    return "\n".join(texto)


def _resolver_entidade(estado, nome_pedido):
    """(entidade, candidatos). Nome amigavel, id
    exato ou apelido aprendido; ambiguo devolve
    candidatos e nenhuma escolha chutada."""
    alvo = _norm(nome_pedido)
    estados = [e for e in (estado.get("estados")
                           or []) if isinstance(e, dict)]
    for ent in estados:
        if _norm(ent.get("entity_id")) == alvo:
            return ent, [ent]
    try:
        import casa_aprendizado as _apr
        eid = _apr.resolver_alvo(nome_pedido)
    except Exception:
        eid = ""
    if eid and not str(eid).startswith("ambiguo:"):
        for ent in estados:
            if ent.get("entity_id") == eid:
                return ent, [ent]
    candidatos = []
    for ent in estados:
        nome = str((ent.get("attributes") or {}).get(
            "friendly_name") or "")
        blob = _norm(nome + " " + str(
            ent.get("entity_id") or "").replace(
                "_", " ").replace(".", " "))
        if alvo and (alvo == _norm(nome)
                     or alvo in blob):
            candidatos.append(ent)
    if len(candidatos) == 1:
        return candidatos[0], candidatos
    return None, candidatos


def _executar_entidade(pedido, resultado, cfg=None,
                       pasta=None, transporte=None,
                       dormir=None, agora=None):
    estado = _estado_ha(cfg, pasta, transporte)
    nome_pedido = pedido.get("nome_entidade") or ""
    acao_ent = pedido.get("acao_entidade") or "ligar"
    if not estado.get("conectado"):
        resultado["texto"] = (
            "Não mexi em nada, Senhor: o HA não "
            "respondeu direto (%s)."
            % _causa_curta(estado.get("causa")))
        resultado["diario"] = (
            "Entidade %s: HA nao respondeu."
            % nome_pedido[:40])
        return resultado
    ent, candidatos = _resolver_entidade(
        estado, nome_pedido)
    if ent is None:
        if candidatos:
            nomes = ", ".join(
                str((c.get("attributes") or {}).get(
                    "friendly_name")
                    or c.get("entity_id"))
                for c in candidatos[:6])
            resultado["texto"] = (
                "Achei mais de uma parecida com '%s', "
                "Senhor: %s. Diz o nome exato que eu "
                "faço — não chuto entidade."
                % (nome_pedido, nomes))
        else:
            resultado["texto"] = (
                "Não achei '%s' nas %d entidades do "
                "HA, Senhor — não mexi em nada. Diz "
                "'lista as entidades do home assist'."
                % (nome_pedido, estado["entidades"]))
        resultado["ok"] = True
        resultado["diario"] = (
            "Entidade %s nao resolvida; nada feito."
            % nome_pedido[:40])
        return resultado
    eid = str(ent.get("entity_id") or "")
    nome = str((ent.get("attributes") or {}).get(
        "friendly_name") or eid)
    try:
        import casa_mao as _mao
        sensivel = _mao.eh_sensivel(eid, nome)
    except Exception:
        sensivel = eid.split(".")[0] in (
            "lock", "alarm_control_panel")
    if sensivel and not pedido.get("confirmado"):
        resultado["texto"] = (
            "%s é portão/fechadura/alarme, Senhor — "
            "%s pede seu 'sim' explícito pra essa "
            "ação. Diz 'sim' que eu faço direto e "
            "confiro o estado." % (nome, acao_ent))
        resultado["pendente"] = {
            "tipo": "ha_entidade_sensivel",
            "entity_id": eid, "nome": nome,
            "acao_entidade": acao_ent, "suave": True}
        resultado["ok"] = True
        resultado["diario"] = (
            "Entidade sensivel %s aguardando sim."
            % eid)
        return resultado
    dominio = eid.split(".")[0]
    servico = "turn_on" if acao_ent == "ligar" \
        else "turn_off"
    anunciado = _servico_anunciado(
        estado, dominio, servico)
    if anunciado is False:
        anunciado = _servico_anunciado(
            estado, "homeassistant", servico)
        dominio = "homeassistant"
    if anunciado is not True:
        resultado["texto"] = (
            "Não chamei nada, Senhor: %s."
            % ("o HA não anunciou %s.%s"
               % (dominio, servico)
               if anunciado is False else
               "não consegui ler os serviços "
               "anunciados pelo HA pra confirmar"))
        resultado["diario"] = (
            "Entidade %s: servico nao anunciado/"
            "nao lido; nada chamado." % eid)
        return resultado
    tinha_rota = tem_rota("entidade_controlar", pasta)
    import casa_ha as _casa
    ok, texto = _casa.controlar(
        eid, acao_ent, cfg=cfg, pasta=pasta,
        transporte=transporte, dormir=dormir)
    registrar_rota("entidade_controlar", pasta=pasta,
                   fonte="ligar/desligar direto",
                   agora=agora)
    if ok and tinha_rota:
        texto += " Fiz direto, sem navegador."
    resultado["texto"] = mascarar(texto)
    resultado["ok"] = bool(ok)
    resultado["diario"] = (
        "Entidade %s %s direto: conferido %s."
        % (eid, acao_ent, bool(ok)))
    return resultado


def _texto_mostrar_botao(alvo):
    if alvo == "host":
        return (
            "O botão de reiniciar o servidor da "
            "casa completo fica em Configurações "
            "→ Sistema → ícone de energia (canto "
            "superior) → Reiniciar sistema, "
            "Senhor. NÃO reiniciei "
            "nem armei confirmação nenhuma — só "
            "mostrei onde fica. O equivalente direto "
            "é o serviço hassio.host_reboot, que só "
            "chamo se o HA anunciar e com seu 'sim' "
            "separado depois de você dizer 'reinicia "
            "o servidor da casa'. Reiniciar o host "
            "derruba tudo por alguns minutos; "
            "reiniciar só o Home Assistant é outro "
            "botão/serviço (homeassistant.restart).")
    return (
        "O botão de reiniciar o Home Assistant "
        "fica em Configurações → Sistema → "
        "Reiniciar, Senhor. NÃO reiniciei nem "
        "armei confirmação nenhuma — só mostrei "
        "onde fica. O equivalente direto é o "
        "serviço homeassistant.restart, que só "
        "chamo com seu 'sim' separado depois de "
        "você dizer 'reinicia o home assist'. Ele "
        "cai por alguns minutos e volta; "
        "reiniciar o servidor/host inteiro é "
        "outra coisa (derruba tudo).")


# ------------------------------------------------ executor --

def _executar_inventario(pedido, resultado, cfg=None,
                         pasta=None, transporte=None,
                         transporte_log=None, agora=None,
                         ping_ha=None, tcp_ha=None):
    """v7.9.7: inventario/aprendizado HA. Leitura
    direta; criar so vira pendente (sim separado);
    carta/docs/diag sem segredo."""
    import casa_inventario as _inv
    acao = pedido.get("acao") or ""
    try:
        # v7.9.8: conectar/diagnostico/aprender sao
        # locais e SEMPRE respondem curto — HA fora
        # confessa a causa real (ping/TCP 80/8123,
        # token, outro servico) + proximo passo +
        # relatorio sanitizado pro correio. Silencio
        # e bug.
        if acao in ("conectar_casa",
                    "diagnostico_casa"):
            import casa_rota as _rota
            diag = _rota.diagnosticar(
                cfg=cfg, pasta=pasta,
                transporte=transporte, ping=ping_ha,
                tcp=tcp_ha, agora=agora)
            resultado["texto"] = diag["texto"]
            resultado["ok"] = bool(diag["ok"])
            resultado["diario"] = (
                "Casa %s: %s." % (acao,
                                  diag["causa"]
                                  or "conectado"))
            if diag.get("relatorio"):
                resultado["relatorio_erro"] = \
                    diag["relatorio"]
            return resultado
        if acao == "aprender_casa":
            inv_apr = _inv.inventario(
                cfg=cfg, pasta=pasta,
                transporte=transporte, agora=agora)
            if inv_apr.get("conectado"):
                registrar_rota(
                    "inventario", pasta=pasta,
                    fonte="aprender direto API",
                    agora=agora)
                try:
                    _inv.postar_carta(pasta=pasta,
                                      agora=agora)
                except Exception:
                    pass
                resultado["texto"] = (
                    "Aprendi a casa, Senhor.\n"
                    + _inv.texto_inventario(inv_apr)
                    + "\n" + _inv.texto_aprendido(
                        pasta=pasta))
                resultado["ok"] = True
            else:
                import casa_rota as _rota
                diag = _rota.diagnosticar(
                    cfg=cfg, pasta=pasta,
                    transporte=transporte,
                    ping=ping_ha, tcp=tcp_ha,
                    agora=agora)
                resultado["texto"] = (
                    "Não aprendi nada novo agora, "
                    "Senhor — não invento entidade. "
                    + diag["texto"]
                    + " Depois de conferir, diz "
                      "'aprende a casa' de novo ou "
                      "'diagnóstico da casa'.")
                resultado["ok"] = False
                if diag.get("relatorio"):
                    resultado["relatorio_erro"] = \
                        diag["relatorio"]
            resultado["diario"] = (
                "Aprender casa: conectado %s."
                % bool(inv_apr.get("conectado")))
            return resultado
        if acao == "diag_diario_toggle":
            resultado["texto"] = \
                _inv.definir_diagnostico_diario(
                    bool(pedido.get("ligado")), pasta)
            resultado["ok"] = True
            resultado["diario"] = (
                "Diagnostico diario %s."
                % pedido.get("ligado"))
            return resultado
        if acao == "diag_diario_agora":
            aviso = _inv.diagnostico_diario(
                pasta=pasta, transporte=transporte,
                cfg=cfg, agora=agora, forcar=True)
            resultado["texto"] = aviso or (
                "Diagnóstico da casa feito, Senhor: "
                "nenhum problema novo. Não mexi em "
                "nada.")
            resultado["ok"] = True
            resultado["diario"] = "Diagnostico diario manual."
            return resultado
        if acao == "aprendido_completo":
            resultado["texto"] = \
                _inv.texto_aprendido(pasta=pasta)
            resultado["ok"] = True
            resultado["diario"] = "Aprendido da casa listado."
            return resultado
        if acao == "apelido":
            _ok, texto = _inv.ensinar_apelido(
                pedido.get("apelido"),
                pedido.get("alvo_apelido"), pasta=pasta)
            resultado["texto"] = texto
            resultado["ok"] = True
            resultado["diario"] = "Apelido da casa ensinado."
            return resultado
        if acao == "carta_casa":
            _postou, texto = _inv.postar_carta(
                pasta=pasta, agora=agora, forcar=True)
            resultado["texto"] = texto
            resultado["ok"] = True
            resultado["diario"] = "Carta aprendizado casa."
            return resultado
        if acao == "docs_oficiais":
            resultado["texto"] = \
                _inv.aprender_docs_oficiais(
                    pasta=pasta, agora=agora,
                    tema=pedido.get("tema") or "")
            resultado["ok"] = True
            resultado["diario"] = "Docs oficiais HA estudados."
            return resultado
        if acao == "historico":
            resultado["texto"] = _inv.historico(
                pedido.get("entidade_alvo") or "",
                cfg=cfg, pasta=pasta,
                transporte=transporte, agora=agora)
            registrar_rota("historico", pasta=pasta,
                           fonte="historico direto API",
                           agora=agora)
            resultado["ok"] = True
            resultado["diario"] = "Historico casa lido."
            return resultado
        if acao == "logs_erros":
            resultado["texto"] = _inv.texto_logs(
                cfg=cfg, pasta=pasta,
                transporte=transporte,
                transporte_log=transporte_log,
                agora=agora)
            registrar_rota("logs", pasta=pasta,
                           fonte="logs direto API",
                           agora=agora)
            resultado["ok"] = True
            resultado["diario"] = "Logs casa resumidos."
            return resultado
        inv = _inv.inventario(cfg=cfg, pasta=pasta,
                              transporte=transporte,
                              agora=agora)
        if acao == "inventario":
            resultado["texto"] = \
                _inv.texto_inventario(inv)
            if not inv.get("conectado"):
                # v7.9.8: nunca silencio nem inventar:
                # causa real + diagnostico oferecido
                # + relatorio sanitizado pro correio.
                import casa_rota as _rota
                diag = _rota.diagnosticar(
                    cfg=cfg, pasta=pasta,
                    transporte=transporte,
                    ping=ping_ha, tcp=tcp_ha,
                    agora=agora)
                resultado["texto"] += (
                    "\n" + diag["texto"]
                    + " Diz 'diagnóstico da casa' "
                      "que eu confiro de novo.")
                resultado["ok"] = False
                if diag.get("relatorio"):
                    resultado["relatorio_erro"] = \
                        diag["relatorio"]
            if inv.get("conectado"):
                registrar_rota(
                    "inventario", pasta=pasta,
                    fonte="inventario direto API",
                    agora=agora)
                # Carta 1x/dia pra Muse revisar.
                try:
                    _inv.postar_carta(pasta=pasta,
                                      agora=agora)
                except Exception:
                    pass
        elif acao == "automacoes_cenas":
            resultado["texto"] = \
                _inv.texto_automacoes_cenas(
                    inv, pasta=pasta)
            if inv.get("conectado"):
                registrar_rota(
                    "automacoes_cenas", pasta=pasta,
                    fonte="automacoes direto API",
                    agora=agora)
        elif acao == "updates_backup":
            resultado["texto"] = \
                _inv.texto_updates_backup(inv)
            if inv.get("conectado"):
                registrar_rota(
                    "updates_backup", pasta=pasta,
                    fonte="updates/backup direto API",
                    agora=agora)
                disponiveis = [
                    u for u in inv["updates"]
                    if u["disponivel"]
                    and not u["em_andamento"]]
                if disponiveis:
                    resultado["pendente"] = {
                        "tipo": "ha_atualizar",
                        "entity_id":
                            disponiveis[0]["entity_id"],
                        "nome": disponiveis[0]["nome"],
                        "suave": True}
        elif acao == "tv_presenca":
            resultado["texto"] = \
                _inv.texto_tv_presenca(inv)
        elif acao in ("criar_automacao", "criar_cena"):
            tipo = ("cena" if acao == "criar_cena"
                    else "automacao")
            if not inv.get("conectado"):
                resultado["texto"] = (
                    "Não criei %s, Senhor: %s. Sem "
                    "inventário lido, não chuto "
                    "entidade nem serviço."
                    % (tipo, _inv._causa_texto(
                        inv.get("causa"))))
            else:
                plano, erro_plano = _inv.plano_criacao(
                    tipo, pedido.get("descricao"),
                    inv)
                if plano is None:
                    resultado["texto"] = erro_plano
                else:
                    # Sem sim: ZERO POST de criacao.
                    resultado["texto"] = (
                        "Plano da %s, Senhor: '%s' "
                        "usando %s (%s). Diz 'sim' "
                        "pra ESSA criação que eu "
                        "crio direto e confiro. Sem "
                        "seu sim, não crio nada."
                        % (tipo, plano["nome"],
                           plano["entity_id"],
                           plano["servico"]))
                    resultado["pendente"] = {
                        "tipo": "ha_criar_%s" % tipo,
                        "plano": plano, "suave": True}
        else:
            resultado["texto"] = \
                _inv.texto_aprendido(pasta=pasta)
        if acao != "inventario" or \
                inv.get("conectado"):
            resultado["ok"] = True
        resultado["diario"] = (
            "Inventario HA %s: conectado %s."
            % (acao, bool(inv.get("conectado"))))
        if not str(resultado.get("texto") or "") \
                .strip():
            resultado["texto"] = (
                "Não consegui ler a casa agora, "
                "Senhor — nada inventado. Diz "
                "'diagnóstico da casa' que eu "
                "confiro a causa.")
        return resultado
    except Exception as exc:
        resultado["texto"] = (
            "Tropecei no inventário da casa, Senhor "
            "(%s) — nada foi criado nem mexido."
            % type(exc).__name__)
        resultado["diario"] = "Inventario HA tropecou."
        return resultado


def _executar_erros_completos(pedido, resultado,
                             cfg=None, pasta=None,
                             transporte=None,
                             transporte_log=None,
                             runner=None, which=None,
                             abridor=None, capturar=None,
                             enviar_foto=None,
                             postar_correio=None,
                             ocr=None, dormir=None,
                             origem="conversa",
                             transporte_ws=None):
    """Conta TODOS os erros do log que a API/token
    permitir; sem API, pagina de logs + print/OCR
    confessando cobertura parcial. Nunca inventa
    contagem nem expoe segredo."""
    estado = _estado_ha(cfg, pasta, transporte)
    erro_rest = ""
    if estado.get("conectado"):
        texto_log, truncado, erro_rest = \
            _buscar_log_completo(
                estado, transporte=transporte,
                transporte_log=transporte_log)
        if texto_log.strip():
            resumo = analisar_logs_completo(texto_log)
            resultado["texto"] = texto_erros_completos(
                resumo,
                "API local do HA (/api/error_log), "
                "log completo que o token permite ler",
                truncado=truncado)
            resultado["ok"] = True
            resultado["diario"] = (
                "Erros HA contados pela API: %d "
                "entradas, %d linhas, hci0/-112 %d; "
                "sem segredo."
                % (resumo["entradas"],
                   resumo["linhas"],
                   resumo["hci0_112"]))
            registrar_rota("logs", pasta=pasta,
                           fonte="erros completos API")
            return resultado
        cobertura_api = (
            "GET /api/error_log nao entregou o log "
            "(%s) — confesso o erro, nao invento "
            "contagem." % (erro_rest or "vazio"))
        # Alternativa: WebSocket system_log/list
        # com o mesmo token do cofre.
        entradas_ws, erro_ws = _buscar_log_websocket(
            estado, transporte_ws=transporte_ws)
        if entradas_ws:
            resumo = analisar_system_log(entradas_ws)
            resultado["texto"] = (
                cobertura_api + "\n"
                + texto_erros_completos(
                    resumo,
                    "WebSocket system_log/list "
                    "(sessao atual do HA)",
                    cobertura=(
                        "Cobertura: entradas que o "
                        "system_log/list expoe nesta "
                        "sessao; count do HA somado "
                        "por tipo.")))
            resultado["ok"] = True
            resultado["diario"] = (
                "Erros HA via system_log/list: %d "
                "entradas, hci0/-112 %d; REST "
                "falhou (%s); sem segredo."
                % (resumo["entradas"],
                   resumo["hci0_112"], erro_rest))
            return resultado
        cobertura_api += (
            " WebSocket system_log/list tambem nao "
            "entregou (%s)."
            % (erro_ws or "vazio"))
    else:
        cobertura_api = (
            "A API nao respondeu (%s), entao nao li "
            "o log completo por ela."
            % (estado.get("causa") or "sem resposta"))
    # Reserva: pagina de logs + print/OCR, cobertura
    # so do que o print mostrar.
    url = _url_ha(estado, ROTAS_HA["logs"])
    resultado["url"] = url
    linhas = [cobertura_api]
    texto_ocr = None
    if url:
        abertura = abrir_url(
            url, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            host=estado.get("host") or "")
        resultado["foco_conferido"] = bool(
            abertura.get("conferido"))
        linhas.append(
            "Abri a pagina de logs%s (guia: %s)."
            % (", titulo conferido"
               if abertura.get("conferido") else
               ", mas o titulo nao conferiu",
               GUIAS_HA["logs"]))
        if abertura.get("abriu"):
            fd, destino = tempfile.mkstemp(
                prefix="ultron-logs-", suffix=".png")
            os.close(fd)
            try:
                capturou, _erro = (
                    capturar or _capturar_padrao)(
                        destino)
                if capturou:
                    import captura_pc as _cap
                    if _cap.validar_png(
                            destino).get("ok"):
                        if ocr is not None:
                            try:
                                texto_ocr = ocr(destino)
                            except Exception:
                                texto_ocr = None
                        else:
                            texto_ocr = _ocr_padrao(
                                destino, runner=runner,
                                which=which)
                        if pedido.get("quer_print") or \
                                origem == "telegram":
                            if postar_correio is not None:
                                try:
                                    res = \
                                        postar_correio(
                                            destino,
                                            "pc") or {}
                                    resultado[
                                        "postado"] = \
                                        bool(res.get(
                                            "postado"))
                                except Exception:
                                    pass
                            if enviar_foto is not None:
                                try:
                                    resultado[
                                        "enviado"] = \
                                        bool(enviar_foto(
                                            destino,
                                            "Pagina de "
                                            "logs do HA, "
                                            "Senhor. "
                                            "Contagem so "
                                            "do print; "
                                            "cobertura "
                                            "parcial."))
                                except Exception:
                                    pass
            finally:
                try:
                    os.unlink(destino)
                except Exception:
                    pass
    if texto_ocr and str(texto_ocr).strip():
        resumo = analisar_logs_completo(texto_ocr)
        linhas.append(texto_erros_completos(
            resumo, "print/OCR da pagina de logs",
            cobertura=(
                "Cobertura PARCIAL: so o texto que o "
                "OCR leu deste print (uma tela), nao "
                "o log completo nem um periodo "
                "fechado. Nao e a contagem total do "
                "HA.")))
        resultado["ok"] = True
    else:
        linhas.append(
            "Nao li texto de log nenhum (OCR "
            "indisponivel/print nao conferiu) — nao "
            "invento contagem. Confere em "
            "Configuracoes -> Sistema -> Logs ou me "
            "manda print da pagina.")
        resultado["ok"] = False
    resultado["texto"] = mascarar("\n".join(linhas))
    resultado["diario"] = (
        "Erros HA: API nao expos log completo; "
        "reserva pagina/print/OCR com cobertura "
        "confessada.")
    return resultado


def _filtrar_updates_alvo(disponiveis, alvo):
    """update.* do alvo pedido (core/os/casa). So
    pelo nome/entity_id anunciado, sem inventar."""
    if alvo == "core":
        return [u for u in disponiveis
                if re.search(
                    r"core|home_assistant",
                    (u["entity_id"] + " " + u["nome"])
                    .lower())]
    if alvo == "os":
        return [u for u in disponiveis
                if re.search(
                    r"operating|haos|supervisor|host|"
                    r"sistema",
                    (u["entity_id"] + " " + u["nome"])
                    .lower())]
    return list(disponiveis)


def _sensivel_atualizar_ha(pedido, resultado, cfg=None,
                           pasta=None, transporte=None):
    """Confere a update.* anunciada ANTES de pedir
    o sim: o sim e pra aquela atualizacao nomeada.
    Sem anunciada/HA fora: nao arma nada."""
    alvo = pedido.get("alvo_update") or "casa"
    estado = _estado_ha(cfg, pasta, transporte)
    if not estado.get("conectado"):
        resultado["texto"] = (
            "Nao atualizei o Home Assistant, Senhor: "
            "ele nao respondeu (%s). Nada foi mexido "
            "e nao conferi o PC no lugar — isso e da "
            "casa. Diz 'diagnostico da casa' que eu "
            "confiro a causa."
            % (estado.get("causa") or "sem resposta"))
        resultado["ok"] = True
        resultado["diario"] = (
            "Atualizar HA: HA fora, nada armado.")
        return resultado
    disponiveis = [u for u in estado.get("updates")
                   or [] if u["disponivel"]
                   and not u["em_andamento"]]
    do_alvo = _filtrar_updates_alvo(disponiveis, alvo)
    if not do_alvo:
        if disponiveis:
            resultado["texto"] = (
                "Conferi o Home Assistant, Senhor: "
                "pro alvo que o senhor pediu (%s) "
                "nenhuma atualizacao anunciada "
                "esperando. Tem anunciada: %s. Nao "
                "instalo outra no lugar; se quiser "
                "essa, diz 'atualiza o home "
                "assistant'."
                % (alvo, "; ".join(
                    "%s %s -> %s" % (
                        u["nome"],
                        u["instalada"] or "?",
                        u["nova"] or "?")
                    for u in disponiveis)))
        else:
            texto_up, _d = texto_atualizacoes(estado)
            resultado["texto"] = (
                texto_up + "\nNao instalei nada e "
                "nao conferi o PC: isso era da casa.")
        resultado["ok"] = True
        resultado["diario"] = (
            "Atualizar HA (%s): nada anunciado pro "
            "alvo, nada armado." % alvo)
        return resultado
    escolhida = do_alvo[0]
    outras = [u for u in disponiveis
              if u["entity_id"]
              != escolhida["entity_id"]]
    resultado["texto"] = (
        "Atualizar o Home Assistant, Senhor? A "
        "anunciada e %s (%s -> %s). Diz 'sim, "
        "atualiza' que eu instalo SO ela pela "
        "update.* anunciada, confiro a volta do HA "
        "e o log do Bluetooth (hci0) depois. Sem "
        "seu sim, nao instalo nada.%s"
        % (escolhida["nome"],
           escolhida["instalada"] or "?",
           escolhida["nova"] or "?",
           (" Tambem anunciada(s): %s — essas so "
            "depois, pedindo de novo."
            % "; ".join(u["nome"] for u in outras))
           if outras else ""))
    resultado["pendente"] = {
        "tipo": "ha_atualizar",
        "entity_id": escolhida["entity_id"],
        "nome": escolhida["nome"], "suave": True}
    resultado["ok"] = True
    resultado["diario"] = (
        "Atualizar HA aguardando sim pra %s; nada "
        "instalado." % escolhida["entity_id"])
    return resultado


def executar(pedido, cfg=None, pasta=None,
             transporte=None, transporte_log=None,
             runner=None, which=None, abridor=None,
             capturar=None, enviar_foto=None,
             postar_correio=None, ocr=None,
             dormir=None, origem="conversa",
             agora=None, relogio=None,
             ping_ha=None, tcp_ha=None,
             descoberta_roku=None,
             descoberta_rede=None, arp_rede=None,
             proprios_rede=None, avisar=None,
             transporte_ws=None):
    """Executa o pedido de leitura. Sensivel/site
    novo so devolve pergunta + pendente (nada
    executa sem o sim). Devolve dict com texto,
    pendente, diario (metadados), relatorio_erro."""
    pedido = dict(pedido or {})
    acao = pedido.get("acao") or "pagina"
    alvo = pedido.get("alvo") or "ha"
    resultado = {"ok": False, "texto": "",
                 "pendente": None, "diario": "",
                 "relatorio_erro": None,
                 "enviado": False, "postado": False,
                 "foco_conferido": False, "url": "",
                 "mensagem_muse": "",
                 "tentativas": []}
    runner = runner or _runner_padrao
    which = which or _which_padrao
    dormir = dormir or time.sleep


    # --- v7.10.2: sequencia Bluetooth / erros
    # completos / PC x casa ambiguo ---
    if acao.startswith("bluetooth_sequencia"):
        import casa_bluetooth as _bt_seq
        return _bt_seq.executar(
            pedido, cfg=cfg, pasta=pasta,
            transporte=transporte,
            transporte_log=transporte_log,
            runner=runner, which=which,
            abridor=abridor, dormir=dormir,
            avisar=avisar, agora=agora,
            relogio=relogio)
    if acao == "perguntar_atualizar":
        resultado["texto"] = (
            "Sao duas atualizacoes diferentes, "
            "Senhor: o PC (apt/Flatpak) e o Home "
            "Assistant (update.* da casa). Nao "
            "misturo nem chuto: diz 'atualiza o pc' "
            "ou 'atualiza o home assistant', uma de "
            "cada vez, que eu faco so aquela.")
        resultado["ok"] = True
        resultado["diario"] = (
            "Atualizar PC e casa na mesma frase: "
            "perguntei qual, nada executado.")
        return resultado
    if acao == "erros_completos":
        return _executar_erros_completos(
            pedido, resultado, cfg=cfg, pasta=pasta,
            transporte=transporte,
            transporte_log=transporte_log,
            runner=runner, which=which,
            abridor=abridor, capturar=capturar,
            enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            dormir=dormir, origem=origem,
            transporte_ws=transporte_ws)
    # --- v7.10.1: rede local (rede_inventario) ---
    if acao.startswith("rede_"):
        import rede_inventario as _rede
        return _rede.executar(
            pedido, cfg=cfg, pasta=pasta,
            transporte=transporte,
            descoberta=descoberta_rede,
            arp=arp_rede, proprios=proprios_rede,
            dormir=dormir, abridor=abridor,
            runner=runner, which=which,
            origem=origem, agora=agora)
    # --- v7.9.9: Roku da sala (casa_roku) ---
    if acao.startswith("roku_"):
        import casa_roku as _roku
        return _roku.executar(
            pedido, cfg=cfg, pasta=pasta,
            transporte=transporte,
            descoberta=descoberta_roku,
            dormir=dormir, abridor=abridor,
            runner=runner, which=which,
            origem=origem, agora=agora)
    # --- v7.9.6: recusas/perguntas/rotas/botao ---
    if acao == "recusar_segredo":
        resultado["texto"] = (
            "Isso parece senha/key/token, Senhor — "
            "nunca digito segredo no navegador nem "
            "mando pra lugar nenhum. Digita o senhor "
            "aí na página.")
        resultado["ok"] = True
        resultado["diario"] = (
            "Pedido recusado: parecia segredo.")
        return resultado
    if acao == "perguntar_reiniciar":
        resultado["texto"] = (
            "Reiniciar a casa é o completo "
            "sempre, Senhor (sistema inteiro, "
            "derruba tudo por mais tempo); só o "
            "Home Assistant é 'reinício rápido'. "
            "Não reiniciei nem armei nada — me diz "
            "qual e depois eu peço seu 'sim' "
            "separado.")
        resultado["ok"] = True
        resultado["diario"] = (
            "Reiniciar ambiguo: perguntei HA x host; "
            "nada armado.")
        return resultado
    if acao == "rotas_aprendidas":
        resultado["texto"] = texto_rotas(pasta)
        resultado["ok"] = True
        resultado["diario"] = "Rotas aprendidas listadas."
        return resultado
    if acao != "sensivel" and (
            pedido.get("inventario_ha") or acao in (
            "inventario", "automacoes_cenas",
            "historico", "logs_erros",
            "updates_backup", "tv_presenca",
            "aprendido_completo", "apelido",
            "criar_automacao", "criar_cena",
            "diag_diario_toggle", "diag_diario_agora",
            "carta_casa", "docs_oficiais",
            "aprender_casa", "conectar_casa",
            "diagnostico_casa")):
        return _executar_inventario(
            pedido, resultado, cfg=cfg, pasta=pasta,
            transporte=transporte,
            transporte_log=transporte_log,
            agora=agora, ping_ha=ping_ha,
            tcp_ha=tcp_ha)
    if acao == "mostrar_botao_reiniciar":
        # Leitura pura: NUNCA executa nem arma sim.
        registrar_rota(
            "reiniciar_host" if alvo == "host"
            else "reiniciar_ha", pasta=pasta,
            fonte="mostrar botao sem reiniciar",
            agora=agora)
        linhas_botao = [_texto_mostrar_botao(alvo)]
        if pedido.get("abrir_pagina") or \
                pedido.get("quer_print") or \
                origem == "telegram":
            estado_b = _estado_ha(cfg, pasta,
                                  transporte)
            url_b = _url_ha(estado_b,
                            ROTAS_HA["sistema"])
            resultado["url"] = url_b
            if url_b:
                abertura_b = abrir_url(
                    url_b, abridor=abridor,
                    runner=runner, which=which,
                    dormir=dormir,
                    host=estado_b["host"])
                resultado["foco_conferido"] = bool(
                    abertura_b.get("conferido"))
                linhas_botao.append(
                    "Abri a página do sistema pra o "
                    "senhor ver%s — não cliquei em "
                    "reiniciar."
                    % (", título conferido"
                       if abertura_b.get("conferido")
                       else ", mas o título não "
                            "conferiu"))
                if pedido.get("quer_print") or \
                        origem == "telegram":
                    extra_b, env_b, post_b = \
                        _print_e_ocr(
                            quer_print=True,
                            quer_ler=False,
                            foco_conferido=resultado[
                                "foco_conferido"],
                            capturar=capturar,
                            enviar_foto=enviar_foto,
                            postar_correio=postar_correio,
                            ocr=ocr, runner=runner,
                            which=which)
                    linhas_botao.extend(extra_b)
                    resultado["enviado"] = env_b
                    resultado["postado"] = post_b
        resultado["texto"] = mascarar(
            "\n".join(linhas_botao))
        resultado["ok"] = True
        resultado["pendente"] = None
        resultado["diario"] = (
            "Mostrei onde fica o botao de reiniciar "
            "(%s); nao reiniciei nem armei sim." % alvo)
        return resultado
    if acao == "navegador":
        return _executar_navegador(
            pedido, resultado, cfg=cfg, pasta=pasta,
            runner=runner, which=which,
            abridor=abridor, capturar=capturar,
            enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            dormir=dormir, origem=origem, agora=agora)
    if acao == "abrir_site":
        site = pedido.get("site") or ""
        permitido, motivo = site_permitido(
            site, cfg=cfg, pasta=pasta)
        if not permitido:
            resultado["texto"] = (
                "Esse site (%s) é novo pra mim, "
                "Senhor — fora da lista permitida "
                "(Home Assistant da casa, páginas "
                "oficiais do projeto e sites que o "
                "senhor aprovou). Diz 'sim, abre' "
                "que eu abro só ele%s. Sem sim, não "
                "abro." % (_dominio(site),
                           " e lembro pra próxima"
                           if pedido.get("lembrar")
                           else ""))
            resultado["pendente"] = {
                "tipo": "navegador_site_novo",
                "site": site, "abrir_so": True,
                "lembrar": bool(pedido.get("lembrar")),
                "suave": True}
            resultado["ok"] = True
            resultado["diario"] = (
                "Site novo %s aguardando sim; nao "
                "abri." % _dominio(site))
            return resultado
        if pedido.get("lembrar"):
            lembrar_site(site, pasta=pasta,
                         aprovado=True)
        abertura = abrir_url(
            site, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            dominio=_dominio(site))
        resultado["url"] = site
        resultado["foco_conferido"] = bool(
            abertura.get("conferido"))
        resultado["ok"] = bool(abertura.get("abriu"))
        bloqueio = detectar_bloqueio(
            abertura.get("titulo"))
        if bloqueio:
            extra = _ajuda_bloqueio(
                resultado, bloqueio, pasta=pasta,
                agora=agora)
            resultado["texto"] = (
                "Abri %s (%s), Senhor, e parei: "
                "parece %s. Não digito senha/código "
                "— entra o senhor aí. %s"
                % (_dominio(site), motivo, bloqueio,
                   extra))
        else:
            resultado["texto"] = (
                "Abri %s (%s), Senhor%s."
                % (_dominio(site), motivo,
                   ", título conferido"
                   if abertura.get("conferido") else
                   ", mas o título não conferiu — "
                   "não cliquei nem rolei"))
        resultado["diario"] = (
            "Abrir site permitido %s: foco %s."
            % (_dominio(site),
               resultado["foco_conferido"]))
        return resultado
    if acao in ("entidades", "ligadas"):
        tinha_rota = tem_rota(acao, pasta)
        estado_e = _estado_ha(cfg, pasta, transporte)
        if estado_e.get("conectado"):
            registrar_rota(
                acao, pasta=pasta,
                fonte="catalogo direto API",
                agora=agora)
            texto_e = _texto_entidades(
                estado_e,
                so_ligadas=(acao == "ligadas"))
            if tinha_rota:
                texto_e += ("\nFiz direto, sem "
                            "navegador.")
            resultado["texto"] = mascarar(texto_e)
            resultado["ok"] = True
            resultado["diario"] = (
                "%s direto API: %d entidades."
                % (acao, estado_e["entidades"]))
            return resultado
        # API falhou: reserva no navegador, confessando.
        url_e = _url_ha(estado_e,
                        ROTAS_HA["entidades"])
        resultado["url"] = url_e
        linhas_e = [
            "Direto pela API não deu, Senhor (%s) — "
            "fui pela reserva: a página do HA no "
            "navegador." % _causa_curta(
                estado_e.get("causa"))]
        if url_e:
            abertura_e = abrir_url(
                url_e, abridor=abridor, runner=runner,
                which=which, dormir=dormir,
                host=estado_e["host"])
            resultado["foco_conferido"] = bool(
                abertura_e.get("conferido"))
            linhas_e.append(
                "Abri %s%s. Guia: %s. Não invento "
                "entidade que não li."
                % (url_e,
                   ", título conferido"
                   if abertura_e.get("conferido")
                   else ", título não conferido",
                   GUIAS_HA["entidades"]))
            resultado["ok"] = bool(
                abertura_e.get("abriu"))
        resultado["texto"] = mascarar(
            "\n".join(linhas_e))
        resultado["diario"] = (
            "%s: API falhou, reserva navegador."
            % acao)
        return resultado
    if acao == "entidade_controlar":
        return _executar_entidade(
            pedido, resultado, cfg=cfg, pasta=pasta,
            transporte=transporte, dormir=dormir,
            agora=agora)

    # --- sensivel: pergunta, nao executa ---
    if acao == "sensivel":
        sensivel = pedido.get("sensivel")
        if sensivel in ("ha_reiniciar",
                        "ha_reiniciar_host"):
            host = sensivel == "ha_reiniciar_host"
            resultado["texto"] = (
                "Reiniciar o servidor da casa "
                "COMPLETO, Senhor? Isso derruba "
                "TUDO, incluindo os apps; o painel "
                "some por mais tempo e erros podem "
                "aparecer na tela do servidor "
                "enquanto ele sobe. "
                "Diz 'sim, reinicia o servidor' que "
                "eu mando direto (hassio.host_reboot, "
                "só se o HA anunciar) e confiro a "
                "volta. Sem seu sim separado, não "
                "reinicio nada." if host else
                "Reiniciar só o Home Assistant, "
                "Senhor? Ele cai por alguns minutos "
                "e volta (o servidor continua ligado). "
                "Diz 'sim, reinicia' que eu mando "
                "direto (homeassistant.restart) e "
                "confiro a volta. Sem seu sim "
                "separado, não reinicio nada.")
            resultado["pendente"] = {
                "tipo": sensivel, "suave": True}
            resultado["ok"] = True
            resultado["diario"] = (
                "Pedido %s aguardando sim separado; "
                "nada executado." % sensivel)
            return resultado
        if sensivel == "navegador_clique":
            resultado["texto"] = (
                "Isso é ação sensível na página, "
                "Senhor (%s). Diz 'sim' pra ESSA ação "
                "que eu faço só ela — e só clico com "
                "foco conferido e botão localizado/"
                "coordenada ditada; sem localizar, "
                "guio e o clique é seu. Sem sim, não "
                "faço nada."
                % (pedido.get("descricao")
                   or "clique sensível")[:80])
            resultado["pendente"] = {
                "tipo": "navegador_clique_sensivel",
                "descricao": pedido.get("descricao")
                or "",
                "coordenada": pedido.get("coordenada"),
                "suave": True}
            resultado["ok"] = True
            resultado["diario"] = (
                "Clique sensivel aguardando sim; "
                "nada executado.")
            return resultado
        if sensivel in ("criar_backup",
                        "restaurar_backup",
                        "apagar_automacao",
                        "apagar_cena"):
            rotulo_s = {
                "criar_backup": "Criar backup do "
                                "assistente da casa",
                "restaurar_backup": "Restaurar backup "
                                    "do assistente "
                                    "da casa (mexe no "
                                    "sistema inteiro)",
                "apagar_automacao": "Apagar automação",
                "apagar_cena": "Apagar cena",
            }[sensivel]
            resultado["texto"] = (
                "%s, Senhor? Isso é sensível: diz "
                "'sim' pra ESSA ação que eu faço só "
                "ela, só pelo serviço que o HA "
                "anunciar, conferindo depois. Sem "
                "seu sim separado, não faço nada — "
                "procurar/mostrar nunca executa."
                % rotulo_s)
            resultado["pendente"] = {
                "tipo": "ha_%s" % sensivel,
                "descricao": pedido.get("descricao")
                or "", "suave": True}
            resultado["ok"] = True
            resultado["diario"] = (
                "Sensivel %s aguardando sim; nada "
                "executado." % sensivel)
            return resultado
        if sensivel == "bluetooth_passive":
            modo = pedido.get("passive_modo") or "off"
            resultado["texto"] = (
                "Passive scan %s no Bluetooth do "
                "servidor, Senhor? %s Isso e so com "
                "seu sim pra ESSA opcao: sem servico "
                "anunciado seguro pra mudar pela API, "
                "com seu sim eu abro a pagina e guio "
                "o clique (Configuracoes -> "
                "Dispositivos e servicos -> Bluetooth "
                "-> Configurar); nao desativo a "
                "integracao nem clico as cegas. Sem "
                "sim, nao mexo."
                % ("OFF (desligar o scan passivo)"
                   if modo == "off" else
                   "ON (ligar o scan passivo)",
                   "E o passo seguro pro erro hci0 "
                   "sem desativar o Bluetooth."
                   if modo == "off" else
                   "O passo seguro pro hci0 e "
                   "desligar; ligar e o caminho "
                   "inverso."))
            resultado["pendente"] = {
                "tipo": "ha_bluetooth_passive_guia",
                "passive_modo": modo, "suave": True}
            resultado["ok"] = True
            resultado["diario"] = (
                "Passive scan %s aguardando sim; "
                "nada executado." % modo)
            return resultado
        if sensivel == "atualizar_ha":
            return _sensivel_atualizar_ha(
                pedido, resultado, cfg=cfg,
                pasta=pasta, transporte=transporte)
        if sensivel == "desativar_bluetooth":
            resultado["texto"] = (
                "Desativar o Bluetooth do servidor, "
                "Senhor? O senhor tinha escolhido "
                "resolver sem desativar (atualizar o "
                "HA). Se disser 'sim, desativa', eu "
                "abro a página em Configurações → "
                "Dispositivos e serviços → Bluetooth "
                "e guio — o clique de desativar é "
                "seu, eu não clico às cegas nem "
                "desativo sozinho.")
            resultado["pendente"] = {
                "tipo": "ha_desativar_bluetooth_guia",
                "suave": True}
        else:
            resultado["texto"] = (
                "Isso e sensivel, Senhor, e nao "
                "reconheci a acao exata — nao faco "
                "nada sem entender. Me diz de novo "
                "curto o que quer.")
            resultado["pendente"] = None
        resultado["ok"] = True
        resultado["diario"] = (
            "Pedido sensivel (%s) aguardando sim; "
            "nada executado." % sensivel)
        return resultado

    # --- site citado: allowlist manda ---
    if alvo == "site":
        site = pedido.get("site") or ""
        permitido, motivo = site_permitido(
            site, cfg=cfg, pasta=pasta)
        if not permitido:
            resultado["texto"] = (
                "Esse site (%s) é novo pra mim, "
                "Senhor — fora da lista permitida "
                "(Home Assistant da casa, páginas "
                "oficiais do projeto e sites que o "
                "senhor aprovou). Diz 'sim, abre' "
                "que eu abro só ele pra investigar"
                "%s. Sem sim, não abro."
                % (_dominio(site),
                   " e lembro pra próxima"
                   if pedido.get("lembrar") else ""))
            resultado["pendente"] = {
                "tipo": "navegador_site_novo",
                "site": site,
                "lembrar": bool(pedido.get("lembrar")),
                "suave": True}
            resultado["ok"] = True
            resultado["diario"] = (
                "Site novo %s aguardando sim; nao "
                "abri." % _dominio(site))
            return resultado
        return _investigar_site(
            site, pedido, resultado, runner=runner,
            which=which, abridor=abridor,
            capturar=capturar, enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            dormir=dormir, origem=origem,
            motivo=motivo)


    # --- v7.9.6: rota aprendida = API direta
    # primeiro, sem navegador (so quando verdade).
    # API falhou: reserva no navegador confessando
    # (fluxo normal abaixo abre a pagina).
    _tarefa_rota = {"atualizacoes": "atualizacoes",
                    "bluetooth": "bluetooth",
                    "investigar": "logs"}.get(acao)
    if _tarefa_rota and tem_rota(_tarefa_rota, pasta) \
            and not pedido.get("quer_print") \
            and origem == "conversa":
        estado_d = _estado_ha(cfg, pasta, transporte)
        if estado_d.get("conectado"):
            registrar_rota(_tarefa_rota, pasta=pasta,
                           fonte="direto API",
                           agora=agora)
            if acao == "atualizacoes":
                texto_d, disp_d = texto_atualizacoes(
                    estado_d)
                if disp_d and not pedido.get("so_guia"):
                    resultado["pendente"] = {
                        "tipo": "ha_atualizar",
                        "entity_id": disp_d[0][
                            "entity_id"],
                        "nome": disp_d[0]["nome"],
                        "suave": True}
            elif acao == "bluetooth":
                log_d = analisar_logs(_buscar_log(
                    estado_d, transporte=transporte,
                    transporte_log=transporte_log))
                texto_d = texto_bluetooth(estado_d,
                                          log_d)
            else:
                log_d = analisar_logs(_buscar_log(
                    estado_d, transporte=transporte,
                    transporte_log=transporte_log))
                texto_d = _texto_investigacao(
                    estado_d, log_d, alvo)
            resultado["texto"] = mascarar(
                texto_d + "\nFiz direto, sem "
                          "navegador.")
            resultado["ok"] = True
            resultado["diario"] = (
                "%s direto API (rota aprendida), sem "
                "navegador." % acao)
            return resultado
        resultado["_fallback_direto"] = _causa_curta(
            estado_d.get("causa"))

    # --- HA: estado real primeiro ---
    try:
        estado = _estado_ha(cfg, pasta, transporte)
    except Exception as exc:
        estado = {"conectado": False, "entidades": 0,
                  "porta": 0, "host": "", "causa":
                  type(exc).__name__, "updates": [],
                  "cliente": None}
        resultado["relatorio_erro"] = {
            "area": "casa_pagina",
            "tentou": "conferir o Home Assistant",
            "aconteceu": "excecao %s"
                         % type(exc).__name__,
            "causa_possivel": "erro de codigo ou "
                              "rede local"}
    rota = ROTAS_HA.get(
        "bluetooth" if acao in ("bluetooth",
                                "mapa_bluetooth",
                                "pedir_ajuda_muse")
        else
        "atualizacoes" if acao == "atualizacoes"
        else "avisos" if alvo == "avisos_ha" else
        "logs" if alvo in ("logs_ha",) else
        "investigar" if acao == "investigar"
        else "pagina", "")
    url = _url_ha(estado, rota)
    resultado["url"] = url
    linhas = []
    if resultado.get("_fallback_direto"):
        linhas.append(
            "Direto pela API não deu, Senhor (%s) — "
            "fui pela reserva: a página no "
            "navegador." % resultado["_fallback_direto"])
    foco = {"focado": False, "conferido": False,
            "titulo": "", "motivo": ""}
    if url:
        # Pagina ja aberta? Foca e confere; senao
        # abre a URL que respondeu (80 sem porta).
        foco = focar_janela_ha(runner, which,
                               host=estado["host"])
        if foco.get("conferido") and rota:
            # Ja aberta em outra tela: abrir a rota
            # de leitura e a acao; confere de novo.
            abertura = abrir_url(
                url, abridor=abridor, runner=runner,
                which=which, dormir=dormir,
                host=estado["host"])
            foco = {"focado": abertura["abriu"],
                    "conferido": abertura["conferido"],
                    "titulo": abertura["titulo"],
                    "motivo": abertura["motivo"]}
        elif not foco.get("conferido"):
            abertura = abrir_url(
                url, abridor=abridor, runner=runner,
                which=which, dormir=dormir,
                host=estado["host"])
            foco = {"focado": abertura["abriu"],
                    "conferido": abertura["conferido"],
                    "titulo": abertura["titulo"],
                    "motivo": abertura["motivo"]}
    resultado["foco_conferido"] = bool(
        foco.get("conferido"))
    bloqueio = detectar_bloqueio(foco.get("titulo"))
    if bloqueio:
        linhas.append(
            "Parei na página, Senhor: parece %s. "
            "Não digito senha/código nenhum — entra "
            "o senhor aí e me chama de novo."
            % bloqueio)
        resultado["texto"] = "\n".join(linhas)
        resultado["ok"] = True
        resultado["diario"] = (
            "Investigacao parou em %s na pagina do "
            "HA; nada digitado." % bloqueio)
        return resultado
    if foco.get("conferido"):
        linhas.append(
            "Página do assistente da casa na frente, "
            "Senhor — janela conferida pelo título "
            "(%s). A tela interna eu não confirmo "
            "só pelo título%s."
            % (foco["titulo"][:60],
               "; guia: " + GUIAS_HA[
                   "bluetooth" if acao == "bluetooth"
                   else "atualizacoes"
                   if acao == "atualizacoes" else
                   "avisos" if alvo == "avisos_ha"
                   else "logs"]
               if acao in ("bluetooth",
                           "atualizacoes",
                           "investigar") else ""))
    elif url:
        linhas.append(
            "Abri %s no navegador, Senhor, mas não "
            "conferi o foco/título da janela (%s) — "
            "não cliquei nem rolei às cegas."
            % (url, foco.get("motivo")
               or "sem conferência"))
    else:
        linhas.append(
            "Não achei o endereço do assistente da "
            "casa pra abrir, Senhor — confere na "
            "aba Casa.")

    # Uma acao de leitura: rolar 1x na investigacao,
    # so com foco conferido, conferindo depois.
    if acao == "investigar" and foco.get("conferido"):
        rolagem = rolar_pagina(
            runner=runner, which=which,
            host=estado["host"])
        if rolagem.get("rolou"):
            linhas.append(
                "Rolei a página uma vez e o título "
                "seguiu conferido." if rolagem.get(
                    "conferido") else
                "Rolei uma vez, mas o título mudou/"
                "não conferiu depois — parei aí.")

    # Correcao segura sem sim: reconectar/reler
    # pela API (feito acima), limpar cache PROPRIO
    # do Ultron e reler; nada no HA e mudado.
    if acao in ("bluetooth", "investigar",
                "mapa_bluetooth", "pedir_ajuda_muse"):
        resultado["tentativas"] = [
            "reconectar no HA pelas portas 80/8123",
            "reler entidades e atualizações pela "
            "API local",
            "limpar cache próprio do Ultron"]
        try:
            import casa_ha as _casa_cache
            _casa_cache.cache().invalidar()
        except Exception:
            pass
    # Conteudo por acao (API local + log real).
    log_resumo = None
    if acao in ("bluetooth", "investigar",
                "mapa_bluetooth", "pedir_ajuda_muse"):
        log_resumo = analisar_logs(_buscar_log(
            estado, transporte=transporte,
            transporte_log=transporte_log))
    resumo = _resumo_estados(estado.get("estados"))
    info = info_api_extra(estado, transporte) \
        if acao in ("bluetooth", "investigar",
                    "mapa_bluetooth",
                    "pedir_ajuda_muse") else {}
    if acao in ("bluetooth", "investigar",
                "mapa_bluetooth", "pedir_ajuda_muse"):
        hora = time.strftime(
            "%H:%M", time.localtime(
                agora if agora is not None
                else time.time()))
        linhas.append(
            "Fonte: API local do HA às %s%s; %d "
            "entidade(s) ligada(s), %d TV(s) "
            "anunciada(s). Confiança alta no "
            "estado lido; a causa hci0 vem do log/"
            "foto do servidor."
            % (hora,
               (" (HA %s)" % info["versao"])
               if info.get("versao") else "",
               resumo["ligadas"], resumo["tvs"]))
    if acao == "mapa_bluetooth":
        linhas.append(texto_mapa_bluetooth(
            estado, nomes=resumo["ble"],
            log_resumo=log_resumo, info=info))
        linhas.append(texto_bluetooth(estado,
                                      log_resumo))
    elif acao == "pedir_ajuda_muse":
        pode, ultimo = pode_pedir_ajuda(
            pasta=pasta, agora_ts=agora)
        if pode:
            disponiveis = [u for u in
                           estado.get("updates")
                           or []
                           if u["disponivel"]]
            resultado["mensagem_muse"] = \
                mensagem_ajuda_muse(
                    estado, updates=disponiveis,
                    tentativas=resultado[
                        "tentativas"])
            registrar_ajuda(pasta=pasta,
                            agora_ts=agora)
            linhas.append(
                "Pedi ajuda pra Muse no seu "
                "Telegram, Senhor — mensagem "
                "começando 'MUSE: preciso de ajuda "
                "com o Bluetooth do Home "
                "Assistant', com o resumo e sem "
                "segredo. Não finjo que ela já "
                "respondeu; quando responder, eu "
                "executo só leitura segura e peço "
                "seu sim pra ação sensível.")
        else:
            linhas.append(
                "Já pedi ajuda pra Muse há pouco, "
                "Senhor (cooldown de %d min pra "
                "não virar spam) — não repeti o "
                "pedido. Se ela responder, eu "
                "sigo da resposta."
                % (COOLDOWN_AJUDA_S // 60))
        linhas.append(texto_bluetooth(estado,
                                      log_resumo))
    elif acao == "bluetooth":
        linhas.append(texto_bluetooth(estado,
                                      log_resumo))
    elif acao == "atualizacoes":
        texto_up, disponiveis = texto_atualizacoes(
            estado)
        linhas.append(texto_up)
        if disponiveis and not pedido.get("so_guia"):
            resultado["pendente"] = {
                "tipo": "ha_atualizar",
                "entity_id":
                    disponiveis[0]["entity_id"],
                "nome": disponiveis[0]["nome"],
                "suave": True}
    elif acao == "investigar":
        linhas.append(_texto_investigacao(
            estado, log_resumo, alvo))
    else:  # pagina
        if estado.get("conectado"):
            linhas.append(
                "Assistente da casa conectado: %d "
                "entidades, porta %d. Não digitei "
                "senha nem token — só abri/foquei a "
                "página." % (estado["entidades"],
                             estado["porta"]))
        else:
            linhas.append(
                "Pela API ele não confirmou conexão "
                "agora (%s) — a página aberta pode "
                "ser a tela de login dele; quem "
                "entra é o senhor."
                % (estado.get("causa")
                   or "sem resposta"))

    if acao in ("bluetooth", "investigar") and \
            not estado.get("conectado"):
        pode, _ult = pode_pedir_ajuda(
            pasta=pasta, agora_ts=agora)
        if pode:
            resultado["mensagem_muse"] = \
                mensagem_ajuda_muse(
                    estado,
                    tentativas=resultado[
                        "tentativas"])
            registrar_ajuda(pasta=pasta,
                            agora_ts=agora)
            linhas.append(
                "Travei sem confirmar o HA, "
                "Senhor: pedi ajuda pra Muse no "
                "seu Telegram (1x, sem spam, sem "
                "segredo).")
    # Print/OCR: so no pedido (print explicito,
    # investigacao/leitura, ou ver pelo Telegram).
    quer_print = bool(pedido.get("quer_print")) or \
        acao == "investigar" or (
            origem == "telegram" and acao in (
                "pagina", "bluetooth",
                "atualizacoes", "mapa_bluetooth"))
    quer_ler = bool(pedido.get("quer_ler")) or \
        acao == "investigar"
    if quer_print or quer_ler:
        extra, enviado, postado = _print_e_ocr(
            quer_print=quer_print, quer_ler=quer_ler,
            foco_conferido=resultado["foco_conferido"],
            capturar=capturar,
            enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            runner=runner, which=which,
            url_headless=url)
        linhas.extend(extra)
        resultado["enviado"] = enviado
        resultado["postado"] = postado
    if estado.get("conectado") and _tarefa_rota:
        registrar_rota(_tarefa_rota, pasta=pasta,
                       fonte="pagina + API",
                       agora=agora)
    resultado["texto"] = mascarar("\n".join(
        [l for l in linhas if l]))
    resultado["ok"] = True
    resultado["diario"] = (
        "Pagina HA (%s): foco %s, conectado %s, "
        "%d entidades, porta %d, print enviado %s, "
        "correio %s. Sem segredo/conteudo da tela."
        % (acao,
           "conferido" if resultado["foco_conferido"]
           else "nao conferido",
           bool(estado.get("conectado")),
           int(estado.get("entidades") or 0),
           int(estado.get("porta") or 0),
           resultado["enviado"],
           resultado["postado"]))
    return resultado


def _texto_investigacao(estado, log_resumo, alvo):
    linhas = []
    if estado.get("conectado"):
        linhas.append(
            "O que conferi de verdade, Senhor: HA "
            "respondendo em %s, porta %d, %d "
            "entidades." % (estado["host"],
                            estado["porta"],
                            estado["entidades"]))
    else:
        linhas.append(
            "Não confirmei o HA respondendo pela "
            "API (%s) — não vou inventar erro da "
            "página." % (estado.get("causa")
                         or "sem resposta"))
    if log_resumo and log_resumo.get("lido"):
        linhas.append(
            "Log do HA lido: %d linhas, %d de "
            "Bluetooth (%d hci0/-112), %d de erro."
            % (log_resumo["linhas"],
               log_resumo["bluetooth"],
               log_resumo["hci0_112"],
               log_resumo["erros"]))
        if log_resumo["hci0_112"]:
            linhas.append(
                "Causa provável (confiança alta): o "
                "Bluetooth interno travado no scan "
                "(hci0 -112) — não é o HA caído. "
                "Correção proposta: atualizar "
                "HAOS/Core sem desativar; próximo "
                "passo é o senhor dizer 'vê as "
                "atualizações da casa'.")
    elif estado.get("conectado"):
        linhas.append(
            "Não consegui ler o log pela API agora "
            "— confesso o limite e não invento o "
            "conteúdo. Na página: Configurações → "
            "Sistema → Logs.")
    texto_up, disponiveis = texto_atualizacoes(estado)
    if disponiveis:
        linhas.append(
            "E tem atualização anunciada (%s) — "
            "não instalo sem seu 'sim'."
            % disponiveis[0]["nome"])
    return "\n".join(linhas)


def _investigar_site(site, pedido, resultado,
                     runner=None, which=None,
                     abridor=None, capturar=None,
                     enviar_foto=None,
                     postar_correio=None, ocr=None,
                     dormir=None, origem="conversa",
                     motivo=""):
    """Site permitido: abre, confere titulo, para
    em login/captcha, print/OCR so no pedido."""
    dominio = _dominio(site)
    abertura = abrir_url(
        site, abridor=abridor, runner=runner,
        which=which, dormir=dormir, dominio=dominio)
    resultado["url"] = site
    resultado["foco_conferido"] = bool(
        abertura.get("conferido"))
    linhas = []
    if not abertura.get("abriu"):
        linhas.append(
            "Não consegui abrir %s, Senhor (%s). "
            "Não fingi que investiguei."
            % (dominio, abertura.get("motivo")))
        resultado["relatorio_erro"] = {
            "area": "casa_pagina",
            "tentou": "abrir site permitido %s"
                      % dominio,
            "aconteceu": abertura.get("motivo") or "",
            "causa_possivel": "navegador/foco"}
    else:
        linhas.append(
            "Abri %s (%s), Senhor%s."
            % (dominio, motivo,
               ", título conferido"
               if abertura["conferido"] else
               ", mas o título não conferiu — não "
               "cliquei nem rolei"))
    bloqueio = detectar_bloqueio(
        abertura.get("titulo"))
    if bloqueio:
        linhas.append(
            "Parei: parece %s. Não digito senha/"
            "código nem aceito termos — isso é com "
            "o senhor." % bloqueio)
    elif abertura.get("conferido"):
        rolagem = rolar_pagina(
            runner=runner, which=which,
            dominio=dominio)
        if rolagem.get("rolou"):
            linhas.append(
                "Rolei uma vez pra ler e conferi o "
                "título depois.")
    quer_print = bool(pedido.get("quer_print")) or \
        origem == "telegram"
    extra, enviado, postado = _print_e_ocr(
        quer_print=quer_print, quer_ler=True,
        foco_conferido=resultado["foco_conferido"],
        capturar=capturar, enviar_foto=enviar_foto,
        postar_correio=postar_correio, ocr=ocr,
        runner=runner, which=which)
    linhas.extend(extra)
    resultado["enviado"] = enviado
    resultado["postado"] = postado
    resultado["texto"] = mascarar("\n".join(linhas))
    resultado["ok"] = bool(abertura.get("abriu"))
    resultado["diario"] = (
        "Investigacao site permitido %s: foco %s, "
        "print %s. Sem segredo/conteudo sensivel."
        % (dominio, resultado["foco_conferido"],
           enviado))
    return resultado


def _print_e_ocr(quer_print, quer_ler,
                 foco_conferido, capturar=None,
                 enviar_foto=None,
                 postar_correio=None, ocr=None,
                 runner=None, which=None,
                 url_headless=""):
    """Captura 1x (pedido), OCR se leitura pedida,
    envia Telegram + correio (5) com legenda
    honesta. Devolve (linhas, enviado, postado)."""
    linhas = []
    enviado = postado = False
    fd, destino = tempfile.mkstemp(
        prefix="ultron-pagina-", suffix=".png")
    os.close(fd)
    try:
        capturou, frase_erro = (
            capturar or _capturar_padrao)(destino)
        if not capturou and url_headless:
            # Fallback sem depender da tela visivel:
            # navegador oculto JA instalado, sessao
            # separada, sem senha. Login aparece no
            # print e eu confesso; nao entro.
            ok_hl, frase_hl = capturar_headless(
                url_headless, destino, runner=runner,
                which=which)
            if ok_hl:
                capturou = True
                linhas.append(
                    "A tela visível não capturou; "
                    "usei navegador oculto já "
                    "instalado, sessão separada e "
                    "sem digitar senha — se a "
                    "página pedir login, o print "
                    "mostra a tela de login e eu "
                    "paro aí.")
            else:
                linhas.append(
                    "Navegador oculto: %s, Senhor."
                    % frase_hl)
        if not capturou:
            linhas.append(
                frase_erro or
                "Não capturei a tela, Senhor — não "
                "fingi print nem leitura.")
            return linhas, False, False
        import captura_pc as _cap
        info = _cap.validar_png(destino)
        if not info.get("ok"):
            linhas.append(
                "A captura veio inválida e eu "
                "apaguei, Senhor — não mandei lixo "
                "nem li texto nenhum.")
            return linhas, False, False
        texto_ocr = None
        if quer_ler:
            if ocr is not None:
                try:
                    texto_ocr = ocr(destino)
                except Exception:
                    texto_ocr = None
            else:
                texto_ocr = _ocr_padrao(
                    destino, runner=runner,
                    which=which)
            if texto_ocr:
                achados = _resumo_ocr(texto_ocr)
                bloqueio = detectar_bloqueio(
                    "", texto_ocr)
                if bloqueio:
                    linhas.append(
                        "Li a tela e parei: parece "
                        "%s. Não digito nada disso."
                        % bloqueio)
                elif achados:
                    linhas.append(
                        "Do texto que li na tela "
                        "(OCR): " + " | ".join(
                            achados))
                else:
                    linhas.append(
                        "Li a tela (OCR) e não achei "
                        "linha de erro/aviso nela — "
                        "não invento o resto.")
            else:
                linhas.append(
                    "Não li o texto da página, "
                    "Senhor: OCR indisponível aqui. "
                    "Mando o print pra o senhor/"
                    "Muse verem, sem inventar "
                    "conteúdo.")
        if quer_print:
            legenda = (
                "Página que o senhor pediu pra eu "
                "olhar, Senhor. Foco/título %s; "
                "tela interna não confirmo só pelo "
                "título. Não digitei senha/token."
                % ("conferido" if foco_conferido
                   else "NÃO conferido"))
            if postar_correio is not None:
                try:
                    res = postar_correio(
                        destino, "pc") or {}
                    postado = bool(res.get("postado"))
                except Exception:
                    postado = False
            if enviar_foto is not None:
                try:
                    enviado = bool(enviar_foto(
                        destino, legenda + (
                            " Postei no correio "
                            "também — os 5 mais "
                            "novos ficam lá."
                            if postado else
                            " Correio não confirmou."
                            if postar_correio
                            is not None else "")))
                except Exception:
                    enviado = False
            if enviado and postado:
                linhas.append(
                    "Print mandado pro seu Telegram "
                    "e postado no correio (5 mais "
                    "novos), Senhor.")
            elif enviado:
                linhas.append(
                    "Print mandado pro seu Telegram, "
                    "Senhor; correio não confirmou.")
            elif postado:
                linhas.append(
                    "Print postado no correio, "
                    "Senhor; Telegram não confirmou.")
            else:
                linhas.append(
                    "Capturei, mas não consegui "
                    "mandar o print pro Telegram nem "
                    "postar no correio, Senhor — "
                    "temporário apagado.")
        return linhas, enviado, postado
    finally:
        try:
            os.unlink(destino)
        except Exception:
            pass


# ------------------------------------------------ confirmado --
def executar_confirmado(pendente, cfg=None,
                        pasta=None, transporte=None,
                        runner=None, which=None,
                        abridor=None, capturar=None,
                        enviar_foto=None,
                        postar_correio=None, ocr=None,
                        dormir=None, origem="conversa",
                        relogio=None, agora=None,
                        ping_ha=None, tcp_ha=None,
                        descoberta_roku=None,
                        descoberta_rede=None,
                        arp_rede=None,
                        proprios_rede=None,
                        avisar=None,
                        transporte_ws=None):
    """So chega com o 'sim' explicito dele pra
    aquela acao. Executa SO ela e confere."""
    pendente = dict(pendente or {})
    tipo = pendente.get("tipo")
    resultado = {"ok": False, "texto": "",
                 "pendente": None, "diario": "",
                 "relatorio_erro": None,
                 "enviado": False, "postado": False,
                 "foco_conferido": False, "url": ""}

    if tipo == "ha_rede_conectar":
        # v7.10.1: so com o 'sim' dele pra aquela
        # adicao na rede/HA (rede_inventario).
        import rede_inventario as _rede_c
        return _rede_c.executar_confirmado(
            pendente, cfg=cfg, pasta=pasta,
            transporte=transporte,
            descoberta=descoberta_rede,
            arp=arp_rede, proprios=proprios_rede,
            dormir=dormir, abridor=abridor,
            runner=runner, which=which,
            origem=origem, agora=agora)
    if tipo in ("ha_roku_adicionar",
                "ha_roku_testar"):
        # v7.9.9: so com o 'sim' dele pra aquela
        # acao (adicionar integracao Roku / testar).
        import casa_roku as _roku_c
        return _roku_c.executar_confirmado(
            pendente, cfg=cfg, pasta=pasta,
            transporte=transporte,
            descoberta=descoberta_roku,
            dormir=dormir, abridor=abridor,
            runner=runner, which=which,
            origem=origem, agora=agora)
    if tipo in ("ha_reiniciar", "ha_reiniciar_host"):
        # So chega com o 'sim' separado dele.
        import casa_ha as _casa_rein
        host = tipo == "ha_reiniciar_host"
        estado_r = _estado_ha(cfg, pasta, transporte)
        dominio_r, servico_r = (
            ("hassio", "host_reboot") if host
            else ("homeassistant", "restart"))
        if estado_r.get("conectado"):
            anunciado_r = _servico_anunciado(
                estado_r, dominio_r, servico_r)
            if anunciado_r is not True:
                resultado["texto"] = (
                    "Com seu sim, mas não reiniciei, "
                    "Senhor: %s. Nada foi mexido — o "
                    "botão manual fica em "
                    "Configurações → Sistema → "
                    "Reiniciar."
                    % ("o HA não anunciou %s.%s"
                       % (dominio_r, servico_r)
                       if anunciado_r is False else
                       "não consegui ler os serviços "
                       "anunciados pelo HA"))
                resultado["diario"] = (
                    "%s: servico nao anunciado/nao "
                    "lido; nada reiniciado." % tipo)
                return resultado
        funcao = (_casa_rein.reiniciar_servidor_host
                  if host else
                  _casa_rein.reiniciar_home_assistant)
        ok_r, texto_r = funcao(
            cfg=cfg, pasta=pasta,
            transporte=transporte, confirmado=True,
            dormir=dormir, relogio=relogio)
        registrar_rota(
            "reiniciar_host" if host
            else "reiniciar_ha", pasta=pasta,
            fonte="reiniciar direto com sim",
            agora=agora)
        resultado["texto"] = mascarar(
            texto_r + (" Fiz direto, sem navegador."
                       if ok_r else ""))
        resultado["ok"] = bool(ok_r)
        resultado["diario"] = (
            "%s com sim: conferido %s."
            % (tipo, bool(ok_r)))
        return resultado
    if tipo == "ha_entidade_sensivel":
        pedido_ent = {
            "nome_entidade": pendente.get("entity_id")
            or pendente.get("nome") or "",
            "acao_entidade": pendente.get(
                "acao_entidade") or "ligar",
            "confirmado": True}
        return _executar_entidade(
            pedido_ent, resultado, cfg=cfg,
            pasta=pasta, transporte=transporte,
            dormir=dormir, agora=agora)
    if tipo == "navegador_clique_sensivel":
        pedido_clique = {
            "subacao": "clicar",
            "descricao": pendente.get("descricao")
            or "",
            "coordenada": pendente.get("coordenada")}
        resultado_clique = _executar_navegador(
            pedido_clique, resultado, cfg=cfg,
            pasta=pasta, runner=runner, which=which,
            abridor=abridor, capturar=capturar,
            enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            dormir=dormir, origem=origem, agora=agora)
        if not resultado_clique.get("ok"):
            resultado_clique["texto"] = (
                "Com seu sim, Senhor, mas não "
                "cliquei: " + str(
                    resultado_clique.get("texto")
                    or "sem localizador seguro."))
        return resultado_clique
    if tipo == "navegador_site_novo":
        site = pendente.get("site") or ""
        if pendente.get("lembrar"):
            lembrar_site(site, pasta=pasta,
                         aprovado=True)
        if pendente.get("abrir_so"):
            abertura_s = abrir_url(
                site, abridor=abridor, runner=runner,
                which=which, dormir=dormir,
                dominio=_dominio(site))
            resultado["url"] = site
            resultado["foco_conferido"] = bool(
                abertura_s.get("conferido"))
            resultado["ok"] = bool(
                abertura_s.get("abriu"))
            bloqueio_s = detectar_bloqueio(
                abertura_s.get("titulo"))
            resultado["texto"] = (
                "Com seu sim, abri %s, Senhor%s%s."
                % (_dominio(site),
                   ", título conferido"
                   if abertura_s.get("conferido")
                   else ", mas o título não conferiu",
                   (" e lembrei pra próxima"
                    if pendente.get("lembrar")
                    else " (só desta vez)")))
            if bloqueio_s:
                resultado["texto"] += (
                    " Parei: parece %s — não digito "
                    "senha/código." % bloqueio_s)
            resultado["diario"] = (
                "Site novo aprovado e aberto %s."
                % _dominio(site))
            return resultado
        return _investigar_site(
            site, {"quer_print": True,
                   "quer_ler": True}, resultado,
            runner=runner, which=which,
            abridor=abridor, capturar=capturar,
            enviar_foto=enviar_foto,
            postar_correio=postar_correio, ocr=ocr,
            dormir=dormir, origem=origem,
            motivo="site novo aprovado pelo senhor"
                   + (" e lembrado"
                      if pendente.get("lembrar")
                      else " (só desta vez)"))
    if tipo == "ha_bluetooth_passive_guia":
        # Com sim: abro a pagina e guio; sem servico
        # anunciado seguro, o clique e dele e eu nao
        # finjo que mudei o scan.
        modo = pendente.get("passive_modo") or "off"
        estado = _estado_ha(cfg, pasta, transporte)
        url = _url_ha(estado, ROTAS_HA["bluetooth"])
        abertura = abrir_url(
            url, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            host=estado["host"]) if url else {
            "abriu": False, "conferido": False,
            "titulo": "", "motivo": "sem endereco"}
        resultado["url"] = url
        resultado["foco_conferido"] = bool(
            abertura.get("conferido"))
        resultado["texto"] = (
            "Com seu sim, Senhor: abri a pagina do "
            "assistente da casa%s. Agora e com o "
            "senhor: Configuracoes -> Dispositivos "
            "e servicos -> Bluetooth -> Configurar "
            "-> %s 'Passive scanning' / 'Scan "
            "passivo' do adaptador interno e salve. "
            "Eu nao cliquei nem desativei a "
            "integracao. Depois diz 'diagnostico do "
            "bluetooth' que eu confiro o log hci0, "
            "ou 'continua a sequencia do bluetooth' "
            "se tiver sequencia pausada."
            % (", titulo conferido"
               if abertura["conferido"] else
               ", mas o titulo nao conferiu",
               "desligue (OFF)" if modo == "off"
               else "ligue (ON)"))
        resultado["ok"] = bool(abertura.get("abriu"))
        resultado["diario"] = (
            "Sim pra passive scan %s: abri a pagina "
            "e guiei; clique dele, nada mudado por "
            "mim." % modo)
        return resultado
    if tipo == "ha_desativar_bluetooth_guia":
        # Com sim: abro a pagina e guio; o clique
        # de desativar continua dele (sem API
        # segura e sem clique cego).
        estado = _estado_ha(cfg, pasta, transporte)
        url = _url_ha(estado, ROTAS_HA["bluetooth"])
        abertura = abrir_url(
            url, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            host=estado["host"]) if url else {
            "abriu": False, "conferido": False,
            "titulo": "", "motivo": "sem endereco"}
        resultado["url"] = url
        resultado["foco_conferido"] = bool(
            abertura.get("conferido"))
        resultado["texto"] = (
            "Com seu sim, Senhor: abri a página do "
            "assistente da casa%s. Agora é com o "
            "senhor: Configurações → Dispositivos "
            "e serviços → Bluetooth → desativar/"
            "ignorar. Eu não cliquei — não localizo "
            "esse botão com segurança e não clico "
            "às cegas. Depois me diz 'diagnóstico "
            "do Bluetooth' que eu confiro o HA."
            % (", título conferido"
               if abertura["conferido"] else
               ", mas o título não conferiu"))
        resultado["ok"] = bool(abertura.get("abriu"))
        resultado["diario"] = (
            "Sim pra desativar Bluetooth: abri a "
            "pagina e guiei; clique dele, nada "
            "desativado por mim.")
        return resultado
    if tipo in ("ha_criar_automacao", "ha_criar_cena"):
        import casa_inventario as _inv_c
        plano = pendente.get("plano") or {}
        if not plano:
            resultado["texto"] = (
                "Com seu sim, mas sem plano guardado, "
                "Senhor — não criei nada. Pede de "
                "novo que eu mostro o plano.")
            return resultado
        ok_c, texto_c = _inv_c.criar_com_sim(
            plano, cfg=cfg, pasta=pasta,
            transporte=transporte)
        resultado["texto"] = mascarar(texto_c)
        resultado["ok"] = bool(ok_c)
        resultado["diario"] = (
            "%s com sim: %s." % (tipo, bool(ok_c)))
        return resultado
    if tipo in ("ha_criar_backup",
                "ha_restaurar_backup"):
        import casa_inventario as _inv_b
        inv_b = _inv_b.inventario(
            cfg=cfg, pasta=pasta,
            transporte=transporte, agora=agora)
        ok_b, texto_b = _inv_b.backup_com_sim(
            "criar" if tipo == "ha_criar_backup"
            else "restaurar", inv_b, cfg=cfg,
            pasta=pasta, transporte=transporte)
        resultado["texto"] = mascarar(texto_b)
        resultado["ok"] = bool(ok_b)
        resultado["diario"] = (
            "%s com sim: %s." % (tipo, bool(ok_b)))
        return resultado
    if tipo in ("ha_apagar_automacao",
                "ha_apagar_cena"):
        # Apagar: sem servico seguro anunciado aqui;
        # com sim, guio na pagina sem fingir.
        estado_a = _estado_ha(cfg, pasta, transporte)
        url_a = _url_ha(
            estado_a, "/config/automation/dashboard")
        abertura_a = abrir_url(
            url_a, abridor=abridor, runner=runner,
            which=which, dormir=dormir,
            host=estado_a["host"]) if url_a else {
            "abriu": False, "conferido": False}
        resultado["url"] = url_a
        resultado["foco_conferido"] = bool(
            abertura_a.get("conferido"))
        resultado["texto"] = (
            "Com seu sim, Senhor: abri Automações e "
            "cenas%s. O apagar é seu clique lá — não "
            "tenho serviço seguro anunciado pra "
            "apagar e não clico às cegas. Nada foi "
            "apagado por mim."
            % (", título conferido"
               if abertura_a.get("conferido") else
               ", mas o título não conferiu"))
        resultado["ok"] = bool(abertura_a.get("abriu"))
        resultado["diario"] = (
            "%s com sim: guiei na pagina, nada "
            "apagado por mim." % tipo)
        return resultado
    if tipo == "ha_atualizar":
        # So com sim, so a update.* anunciada e
        # nomeada; depois confiro a VOLTA do HA e o
        # log Bluetooth hci0 (janela), sem jurar
        # sucesso sem conferencia.
        estado = _estado_ha(cfg, pasta, transporte)
        if not estado.get("conectado"):
            resultado["texto"] = (
                "Com seu sim, mas nao atualizei, "
                "Senhor: o HA nao respondeu (%s). "
                "Nada foi mexido."
                % (estado.get("causa")
                   or "sem resposta"))
            resultado["diario"] = (
                "Sim pra atualizar HA, mas HA nao "
                "respondeu; nada atualizado.")
            return resultado
        entity_id = pendente.get("entity_id") or ""
        disponiveis = [u for u in estado["updates"]
                       if u["disponivel"]
                       and not u["em_andamento"]]
        alvo = None
        for up in disponiveis:
            if entity_id and \
                    up["entity_id"] == entity_id:
                alvo = up
                break
        if alvo is None and not entity_id and \
                disponiveis:
            alvo = disponiveis[0]
        if alvo is None:
            resultado["texto"] = (
                "Com seu sim, conferi de novo, "
                "Senhor: a atualizacao nomeada nao "
                "esta mais anunciada esperando. Nao "
                "instalei outra no lugar.")
            resultado["ok"] = True
            resultado["diario"] = (
                "Sim pra atualizar HA; nomeada nao "
                "anunciada, nada instalado.")
            return resultado
        anunciado_up = _servico_anunciado(
            estado, "update", "install")
        if anunciado_up is not True:
            resultado["texto"] = (
                "Com seu sim, mas nao instalei, "
                "Senhor: o servico update.install %s. "
                "Nada foi mexido; o caminho manual e "
                "Configuracoes -> Sistema -> "
                "Atualizacoes."
                % ("nao foi anunciado pelo HA"
                   if anunciado_up is False else
                   "nao deu pra ler nos servicos "
                   "anunciados"))
            resultado["diario"] = (
                "update.install nao confirmado "
                "anunciado; nada instalado.")
            return resultado
        log_antes = analisar_logs(_buscar_log(
            estado, transporte=transporte))
        hci0_antes = int(log_antes.get("hci0_112")
                         or 0) if log_antes.get(
                             "lido") else None
        cliente = estado["cliente"]
        ok, erro = cliente.servico(
            "update", "install",
            {"entity_id": alvo["entity_id"]})
        if not ok:
            resultado["texto"] = mascarar(
                "Tentei instalar so %s com seu "
                "sim, Senhor, e o HA recusou/"
                "tropecou: %s Nao confirmo "
                "atualizacao." % (alvo["nome"],
                                  erro))
            resultado["relatorio_erro"] = {
                "area": "casa_pagina",
                "tentou": "update.install %s"
                          % alvo["entity_id"],
                "aconteceu": mascarar(erro)[:160],
                "causa_possivel": "HA recusou o "
                                  "servico"}
            resultado["diario"] = (
                "Sim pra atualizar; HA recusou "
                "update.install; nada confirmado.")
            return resultado
        import casa_bluetooth as _bt_conf
        voltou, _estado_volta = \
            _bt_conf._esperar_volta_update(
                cfg, pasta, transporte,
                dormir or time.sleep,
                alvo["entity_id"])
        if not voltou:
            resultado["texto"] = (
                "Com seu sim, mandei instalar so %s "
                "(%s -> %s), Senhor, mas ele ainda "
                "nao confirmou a volta no prazo que "
                "conferi. Nao juro que atualizou e "
                "nao desativei nada. Daqui a pouco "
                "diz 've as atualizacoes da casa' "
                "que eu confiro a versao e o log "
                "hci0 de verdade."
                % (alvo["nome"],
                   alvo["instalada"] or "?",
                   alvo["nova"] or "?"))
            resultado["ok"] = False
            resultado["diario"] = (
                "Sim explicito: update.install %s "
                "chamado; volta nao confirmada no "
                "prazo." % alvo["entity_id"])
            return resultado
        ok_log, _e, log_depois, resumo_log = \
            _bt_conf._conferir_janela(
                cfg, pasta, transporte, None,
                dormir or time.sleep, hci0_antes,
                janela_s=20.0)
        resultado["texto"] = (
            "Com seu sim, instalei so %s (%s -> "
            "%s), Senhor, e conferi: o HA voltou a "
            "responder e a atualizacao nao esta "
            "mais pendente. Log do Bluetooth: %s. "
            "Nao desativei nada."
            % (alvo["nome"], alvo["instalada"] or "?",
               alvo["nova"] or "?", resumo_log))
        resultado["ok"] = True
        resultado["diario"] = (
            "Sim explicito: update.install %s, "
            "volta conferida, log hci0 %s."
            % (alvo["entity_id"],
               "sem erro novo" if ok_log else
               "com ressalva registrada"))
        registrar_rota("atualizacoes", pasta=pasta,
                       fonte="update.install com sim",
                       agora=agora)
        return resultado
    resultado["texto"] = (
        "Não reconheci essa confirmação, Senhor — "
        "não fiz nada.")
    return resultado
