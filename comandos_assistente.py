# comandos_assistente.py — Ultron v7.6.5 (base v7.6.2)
# v7.6.5: ajuda cita agente pessoal com confirmacao.
# v7.6.4: ajuda cita biblioteca offline.
# v7.6.2: ajuda cita movimento sensivel ate mosca
# sem virar pessoa + maos levantadas em luz baixa
# ('tem movimento ai?', /movimento so do Senhor).
# v7.5.9: ajuda cita presenca fraca na cama em luz
# baixa (respiracao/cama vazia aprendida no claro).
# v7.5.8: ajuda cita 'manda a foto pro correio'
# (/fotocorreio) e ensino de area do quarto.
# v7.5.6: ajuda cita /atualizar (primeiro do
# menu do bot, so do Senhor).
# v7.5.5: ajuda cita print do PC/TV e youtube na
# TV (locais, so-do-dono no Telegram).
# Catalogo fechado de comandos comuns de assistente
# (pedido do Senhor): ideias surrupiadas com credito
# do Home Assistant/OHF-Voice intents, OpenVoiceOS
# (Mycroft) e Rhasspy — ver skills-exemplo/
# comandos-assistente/SKILL.md. NADA de terceiros e
# baixado/instalado/executado: so os nomes das ideias
# (hora/data, clima, volume/mudo, luzes, status,
# ajuda) reimplementados leves com o que o Ultron ja
# tem. Deterministico, antes do cerebro, Conversa e
# Telegram. Leitura direta; mudar estado (fechar
# programa, desligar luzes) pede o "sim" dele.
# Sem Qt; fontes injetaveis pra teste com fakes.
import json
import os
import re
import shutil
import socket
import subprocess
import unicodedata
import urllib.request
from datetime import datetime

# Itaguai/RJ (mesma fonte do clima de comandos.py).
_LAT, _LON = -22.8525, -43.7756

TEXTO_AJUDA = (
    "Comandos locais, Senhor (sem cérebro, na hora):\n"
    "• Atualizar: /atualizar no Telegram (primeiro "
    "do menu do bot) ou 'se atualize' — procuro a "
    "versão nova no correio e me atualizo (com "
    "gravação em andamento eu paro e salvo com "
    "prazo curto, sem travar)\n"
    "• Reiniciar/desligar: 'reinicia' volta na hora "
    "avisando; 'desliga' desliga só eu (não o PC), "
    "com seu 'sim' — volto abrindo de novo ou no "
    "próximo login; botão Desligar do lado do "
    "Reiniciar Ultron na tela Ultron e em "
    "Configurações > Painel\n"
    "• Casa (só pelo assistente da casa): 'o que "
    "está conectado?', 'o que o assistente da casa "
    "conhece?', 'abre o youtube no quarto/na sala', "
    "'youtube no roku', 'liga a tv da sala', "
    "'volume da sala mais alto', 'pausa a "
    "descoberta' (quem descobre é o HA)\n"
    "• Correio: 'manda essa ideia pro correio: ...' "
    "manda; 'lê o correio'/'tem carta?' só lê; "
    "'correio' sozinho eu pergunto mandar ou ler\n"
    "• Olhos: 'me mostre a webcam' (foto), 'o que você "
    "está vendo', 'quem tá no quarto?', 'me mostre seus "
    "olhos ao vivo' (vídeo em trechos), 'para o vídeo'; "
    "deitado em pouca luz eu junto sinais fracos "
    "(respiração, silhueta, mãos levantadas) e "
    "detecto movimento sensível até mosca — mas só "
    "chamo de pessoa com corpo/braço, sem inventar "
    "nome; 'tem movimento aí?' (/movimento) diz o "
    "movimento agora; 'estou na cama' me ensina "
    "onde você tá; 'aqui é a cama'/'essa área é a "
    "porta' ensina as áreas; 'manda a foto pro "
    "correio' (/fotocorreio) posta foto + legenda "
    "pra Muse\n"
    "• PC: 'status do pc', 'uso de cpu', 'quanto de "
    "memória', 'espaço no disco', 'meu ip', 'print da "
    "tela' (/print) — print vai pro seu Telegram e "
    "pro correio, só você pode pedir; print da TV "
    "não dá mais (TV só pelo HA); 'abre/fecha o "
    "firefox' (fechar pede sim)\n"
    "• Som: 'aumenta/abaixa o volume', 'silencia o pc', "
    "'pausa/continua a música'\n"
    "• Biblioteca offline: 'biblioteca offline' / "
    "'o que tem offline?' mostra módulos, tamanhos "
    "e interruptores (Configurações > Biblioteca); "
    "'liga/desliga <módulo>'; 'baixa <pacote>' só "
    "com seu sim, depois do tamanho\n"
    "• Agente pessoal: 'resumo do dia' (e-mail + "
    "calendário, só os seus e só com acesso real; "
    "sem acesso eu confesso e guio), 'manda "
    "whatsapp pra NOME: texto' mostra contato e "
    "texto exato e pergunta 'posso mandar?' — "
    "sem seu sim, zero envio; 'cameras publicas' "
    "só fontes públicas/legais; 'permissoes do "
    "agente' e interruptores em Configurações > "
    "Agente\n"
    "• Papel vivo: 'liga/desliga papel vivo', "
    "'ativa/desativa botão Casa', 'varre o pc' / "
    "'descobre botões' (config na aba Ultron > "
    "Papel vivo; ícones e clique direito seguem "
    "do sistema)\n"
    "• Dia a dia: 'que horas são', 'que dia é hoje', "
    "'como tá o clima', 'vai chover hoje?', 'me lembra "
    "de...', 'conta uma piada'\n"
    "O resto eu tento pelo cérebro, Senhor.")

PROGRAMAS_FECHAR = {
    "firefox": "firefox", "navegador": "firefox",
    "chrome": "chrome", "chromium": "chromium",
    "spotify": "spotify", "vlc": "vlc",
    "calculadora": "gnome-calculator",
    "terminal": "gnome-terminal",
    "arquivos": "nautilus",
    "gerenciador de arquivos": "nautilus",
}


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|viu)$", "", t)
    return t


def reconhecer(texto):
    """Comando do catalogo ou None. Ancorado/curto:
    conversa comum nao e roubada."""
    t = _norm(texto)
    if not t or len(t.split()) > 9:
        return None
    if t in ("ajuda", "comandos", "lista de comandos",
             "quais comandos voce tem",
             "quais comandos vc tem",
             "o que voce sabe fazer",
             "o que vc sabe fazer",
             "o que voce pode fazer",
             "me mostra os comandos",
             "mostra os comandos"):
        return {"tipo": "assistente_ajuda"}
    if t in ("bom dia", "boa tarde", "boa noite"):
        return {"tipo": "assistente_saudacao",
                "saudacao": t}
    if t in ("vai chover hoje", "vai chover",
             "chove hoje", "previsao de chuva",
             "tem chuva hoje", "vai chover amanha"):
        return {"tipo": "assistente_chuva",
                "amanha": "amanha" in t}
    if t in ("status do pc", "status do computador",
             "como ta o pc", "como esta o pc",
             "como ta o computador",
             "saude do pc", "uso de cpu",
             "quanto de cpu", "cpu ta quanto",
             "quanto de memoria", "uso de memoria",
             "memoria ta quanto",
             "quanto de memoria ta usando",
             "memoria ram"):
        return {"tipo": "assistente_status_pc"}
    if t in ("meu ip", "qual meu ip", "qual e meu ip",
             "ip do pc", "endereco ip"):
        return {"tipo": "assistente_ip"}
    m = re.match(
        r"^(?:fecha|fechar|feche|encerra|encerrar) "
        r"(?:o |a )?(.+)$", t)
    if m and m.group(1).strip() in PROGRAMAS_FECHAR:
        nome = m.group(1).strip()
        return {"tipo": "assistente_fechar_programa",
                "nome": nome,
                "processo": PROGRAMAS_FECHAR[nome],
                "precisa_confirmar": True}
    return None


def texto_saudacao(saudacao, agora=None):
    agora = agora or datetime.now()
    return "%s, Senhor. São %02d:%02d." % (
        saudacao.capitalize(), agora.hour, agora.minute)


def texto_chuva(amanha=False, buscar=None):
    """Chuva hoje/amanha pela mesma fonte do clima
    (Open-Meteo, Itaguai). Sem internet: confessa."""
    buscar = buscar or _buscar_chuva
    try:
        dados = buscar()
        diario = dados.get("daily") or {}
        probs = diario.get(
            "precipitation_probability_max") or []
        somas = diario.get("precipitation_sum") or []
        indice = 1 if amanha else 0
        prob = probs[indice] if len(probs) > indice \
            else None
        soma = somas[indice] if len(somas) > indice \
            else None
        if prob is None and soma is None:
            raise ValueError("sem previsao")
        quando = "Amanhã" if amanha else "Hoje"
        if prob is not None and float(prob) >= 50:
            veredito = "provável chuva"
        elif prob is not None and float(prob) >= 20:
            veredito = "chance de chuva"
        else:
            veredito = "chuva improvável"
        extra = ""
        if prob is not None:
            extra = " (chance máxima de %d%%" % round(
                float(prob))
            if soma is not None:
                extra += ", até %.1f mm" % float(soma)
            extra += ")"
        return ("%s em Itaguaí: %s, Senhor%s. "
                "Fonte: Open-Meteo." % (quando, veredito,
                                        extra))
    except Exception:
        return ("Sem internet agora, Senhor — não "
                "consegui ver a previsão de chuva. "
                "Não invento.")


def _buscar_chuva():
    url = ("https://api.open-meteo.com/v1/forecast"
           "?latitude=%s&longitude=%s"
           "&daily=precipitation_probability_max,"
           "precipitation_sum"
           "&timezone=America%%2FSao_Paulo"
           "&forecast_days=2" % (_LAT, _LON))
    with urllib.request.urlopen(url, timeout=5) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _ler_memoria():
    total = disponivel = None
    with open("/proc/meminfo", encoding="utf-8") as f:
        for linha in f:
            if linha.startswith("MemTotal:"):
                total = int(linha.split()[1])
            elif linha.startswith("MemAvailable:"):
                disponivel = int(linha.split()[1])
    if not total or disponivel is None:
        return None
    usada_pct = round(100 * (1 - disponivel / total))
    return usada_pct, total / 1048576.0


def _ler_carga():
    with open("/proc/loadavg", encoding="utf-8") as f:
        carga1 = float(f.read().split()[0])
    nucleos = os.cpu_count() or 1
    return carga1, nucleos


def texto_status_pc(ler_memoria=None, ler_carga=None,
                    uso_disco=None):
    """CPU/memoria/disco lidos de verdade (/proc e
    disco da home). O que nao ler, nao afirma."""
    partes = []
    try:
        carga, nucleos = (ler_carga or _ler_carga)()
        partes.append(
            "carga da CPU %.1f em %d núcleo(s)"
            % (carga, nucleos))
    except Exception:
        pass
    try:
        memoria = (ler_memoria or _ler_memoria)()
        if memoria:
            partes.append(
                "memória %d%% usada de %.0f GB"
                % memoria)
    except Exception:
        pass
    try:
        disco = (uso_disco or shutil.disk_usage)(
            os.path.expanduser("~"))
        livre_gb = disco.free / 1e9
        usado_pct = round(
            100 * disco.used / disco.total) \
            if disco.total else 0
        partes.append(
            "disco %d%% usado, %.0f GB livres"
            % (usado_pct, livre_gb))
    except Exception:
        pass
    if not partes:
        return ("Não consegui ler o estado do PC "
                "agora, Senhor. Não invento número.")
    return "PC agora, Senhor: %s." % "; ".join(partes)


def texto_ip(resolver=None):
    """IP local na rede de casa (sem sair pra
    internet: so pergunta a rota local)."""
    try:
        if resolver is not None:
            ip = resolver()
        else:
            soquete = socket.socket(
                socket.AF_INET, socket.SOCK_DGRAM)
            try:
                soquete.connect(("192.168.2.1", 80))
                ip = soquete.getsockname()[0]
            finally:
                soquete.close()
        if not ip:
            raise ValueError("sem ip")
        return ("IP deste PC na rede de casa, "
                "Senhor: %s." % ip)
    except Exception:
        return ("Não consegui ler o IP local agora, "
                "Senhor.")


def _rodar_padrao(argv, timeout=5):
    try:
        proc = subprocess.run(
            argv, capture_output=True, text=True,
            timeout=timeout)
        return proc.returncode, (proc.stdout or "") \
            + (proc.stderr or "")
    except Exception:
        return 1, ""


def fechar_programa(nome, processo, runner=None):
    """Fecha programa conhecido (so com o sim dele,
    quem chama garante). SIGTERM no processo exato
    do catalogo e confere se saiu. Nunca mata por
    nome parcial nem processo fora do catalogo."""
    if PROGRAMAS_FECHAR.get(nome) != processo:
        return ("Esse programa não tá no meu catálogo "
                "fechado, Senhor. Não fecho.")
    runner = runner or _rodar_padrao
    codigo, saida = runner(["pgrep", "-x", processo])
    pids = [p for p in saida.split() if p.isdigit()]
    if codigo != 0 or not pids:
        return ("O %s não tá aberto agora, Senhor."
                % nome)
    for pid in pids:
        runner(["kill", "-TERM", pid])
    codigo, saida = runner(["pgrep", "-x", processo])
    restantes = [p for p in saida.split() if p.isdigit()]
    if not restantes:
        return "Fechei o %s, Senhor — conferi." % nome
    return ("Mandei fechar o %s, Senhor, mas ele "
            "segue aberto. Não forcei." % nome)


def executar(pedido, agora=None, buscar_chuva=None,
             runner=None):
    """Texto de resposta ou None se nao e daqui.
    Fechar programa NAO executa aqui: volta a acao
    com precisa_confirmar pra quem roteia."""
    pedido = pedido or {}
    tipo = pedido.get("tipo")
    if tipo == "assistente_ajuda":
        return TEXTO_AJUDA, None
    if tipo == "assistente_saudacao":
        return texto_saudacao(
            pedido.get("saudacao") or "Olá", agora), None
    if tipo == "assistente_chuva":
        return texto_chuva(
            bool(pedido.get("amanha")),
            buscar=buscar_chuva), None
    if tipo == "assistente_status_pc":
        return texto_status_pc(), None
    if tipo == "assistente_ip":
        return texto_ip(), None
    if tipo == "assistente_fechar_programa":
        return ("Fechar o %s, Senhor? Diz 'sim' que "
                "eu fecho e confiro."
                % pedido.get("nome")), dict(pedido)
    return None
