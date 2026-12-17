# google_simples.py — Ultron v6.4
# Gmail + Agenda SEM OAuth (ideia estudada do Open Ultron,
# github.com/codeWithNitish01/OpenUltron): em vez do projeto no
# Google Cloud + credentials.json, usa dois caminhos simples que o
# proprio Google oferece:
# - Gmail: IMAP (imap.gmail.com) com uma "senha de app" do Google.
#   SO LEITURA: a caixa e aberta com readonly=True e so os cabecalhos
#   (assunto/remetente/data) sao lidos, com BODY.PEEK (nem marca
#   como lido). O Ultron NUNCA envia e-mail.
# - Agenda: a URL secreta no formato iCal da agenda. SO LEITURA:
#   baixa o arquivo .ics e le os compromissos de hoje.
#
# Configuracao: google_config.json, ao lado dos .py, com
#   {"gmail_endereco": "...", "gmail_senha_app": "...",
#    "agenda_ical_url": "..."}
# Criado/editado na tela Configuracoes > Google (ou na mao, a partir
# de google_config.exemplo.json). SEGREDO: a senha de app e a URL
# secreta do iCal dao acesso de leitura a conta — nunca compartilhe
# o google_config.json, nunca suba ele para o GitHub.
#
# So biblioteca padrao do Python (imaplib, email, urllib, zoneinfo).
# Nada de instalar. O caminho antigo (OAuth, gmail_organizar.py)
# continua existindo como reserva para quem ja configurou.
import email
import imaplib
import json
import os
import re
import unicodedata
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from email.header import decode_header

try:
    from zoneinfo import ZoneInfo
    FUSO_LOCAL = ZoneInfo("America/Sao_Paulo")
except Exception:  # sem tzdata: Brasil nao tem mais horario de verao
    FUSO_LOCAL = timezone(timedelta(hours=-3), "America/Sao_Paulo")

PASTA = os.path.dirname(os.path.abspath(__file__))
# A variavel de ambiente existe so para os testes nao tocarem no
# arquivo de verdade; no uso normal vale o google_config.json.
ARQUIVO_CONFIG = os.environ.get(
    "ULTRON_GOOGLE_CONFIG", os.path.join(PASTA, "google_config.json"))

# Palavras que marcam e-mail importante com "!" (mesma ideia do
# Resumo da Manha da v6): prazo, boleto, reuniao, vencimento.
PALAVRAS_IMPORTANTES = ("prazo", "boleto", "reuniao", "vencimento")

PASSO_A_PASSO_GMAIL = (
    "Para ler o Gmail no Ultron, sem OAuth e sem projeto no Google Cloud:\n"
    "1. Ative a verificacao em duas etapas na sua conta Google\n"
    "   (myaccount.google.com > Seguranca) — a senha de app so existe com ela.\n"
    "2. Ainda em myaccount.google.com > Seguranca, abra \"Senhas de app\",\n"
    "   crie uma com o nome Ultron e copie os 16 caracteres.\n"
    "3. No Ultron: Configuracoes > Google. Cole o seu e-mail e a senha\n"
    "   de app e toque em Salvar. Depois toque em Ler Gmail.\n"
    "E so leitura: o Ultron nao envia e-mail e nem marca como lido.\n"
    "A senha de app e segredo: nunca compartilhe o google_config.json."
)

PASSO_A_PASSO_AGENDA = (
    "Para ler a Agenda no Ultron, sem OAuth:\n"
    "1. Abra o Google Agenda no navegador (calendar.google.com).\n"
    "2. Configuracoes (engrenagem) > Configuracoes > a sua agenda\n"
    "   (em \"Configuracoes de outras agendas\" / \"Minhas agendas\").\n"
    "3. Role ate \"Integrar agenda\" e copie o \"Endereco secreto\n"
    "   no formato iCal\" (termina em .ics).\n"
    "4. No Ultron: Configuracoes > Google. Cole a URL e toque em Salvar.\n"
    "Depois e so pedir no chat: \"agenda de hoje\".\n"
    "Essa URL e secreta: quem tiver ela le a sua agenda. Nao compartilhe."
)

PASSO_A_PASSO = PASSO_A_PASSO_GMAIL + "\n\n" + PASSO_A_PASSO_AGENDA


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto or "")
                   if unicodedata.category(c) != "Mn")


def eh_importante(assunto, resumo=""):
    texto = _sem_acento(((assunto or "") + " " + (resumo or "")).lower())
    return any(p in texto for p in PALAVRAS_IMPORTANTES)


# ---------------------------------------------------------- config ---
def carregar_config():
    """Config do Google. v7.12.2: e-mail, senha
    de app e URL iCal moram no COFRE; o json
    guarda so o que nao e segredo (migracao:
    valor antigo no json ainda e lido uma vez
    e some no proximo salvar)."""
    dados = {}
    try:
        with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            dados = bruto
    except Exception:
        dados = {}
    config = {
        "gmail_endereco": str(dados.get("gmail_endereco") or "").strip(),
        "gmail_senha_app": str(dados.get("gmail_senha_app") or "").strip(),
        "agenda_ical_url": str(dados.get("agenda_ical_url") or "").strip(),
    }
    try:
        import senha_cofre as _cofre
        for chave, servico in (
                ("gmail_endereco", "gmail_email"),
                ("gmail_senha_app", "gmail_senha"),
                ("agenda_ical_url", "agenda_ical")):
            do_cofre = _cofre.obter_segredo_conta(servico)
            if do_cofre:
                config[chave] = do_cofre
    except Exception:
        pass
    return config


def salvar_config(gmail_endereco="", gmail_senha_app="", agenda_ical_url=""):
    """v7.12.2: e-mail+senha+URL iCal vao pro
    COFRE; o json fica sem segredo (chmod 600).
    Devolve a config completa so pra uso
    interno de quem chamou."""
    dados = {
        "gmail_endereco": (gmail_endereco or "").strip(),
        # A senha de app vem com espacos de 4 em 4; o IMAP aceita
        # sem espacos, e guardar sem evita erro de colagem.
        "gmail_senha_app": (gmail_senha_app or "").replace(" ", "").strip(),
        "agenda_ical_url": (agenda_ical_url or "").strip(),
    }
    try:
        import senha_cofre as _cofre
        for chave, servico in (
                ("gmail_endereco", "gmail_email"),
                ("gmail_senha_app", "gmail_senha"),
                ("agenda_ical_url", "agenda_ical")):
            if dados[chave]:
                _cofre.salvar_segredo_conta(
                    servico, dados[chave])
    except Exception:
        pass
    sem_segredo = {chave: "" for chave in dados}
    with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as f:
        json.dump(sem_segredo, f, ensure_ascii=False, indent=4)
    try:
        os.chmod(ARQUIVO_CONFIG, 0o600)
    except Exception:
        pass
    return dados


def gmail_configurado(config=None):
    config = carregar_config() if config is None else config
    return bool(config.get("gmail_endereco") and config.get("gmail_senha_app"))


def agenda_configurada(config=None):
    config = carregar_config() if config is None else config
    return bool(config.get("agenda_ical_url"))


def status_google():
    """{'gmail': (estado, msg), 'agenda': (estado, msg)} p/ a tela."""
    config = carregar_config()
    if gmail_configurado(config):
        gmail = ("ok", "Gmail configurado (senha de app).")
    else:
        gmail = ("sem_config", PASSO_A_PASSO_GMAIL)
    if agenda_configurada(config):
        agenda = ("ok", "Agenda configurada (iCal secreto).")
    else:
        agenda = ("sem_config", PASSO_A_PASSO_AGENDA)
    return {"gmail": gmail, "agenda": agenda}


# ----------------------------------------------------------- gmail ---
def _decodificar_cabecalho(valor):
    if not valor:
        return ""
    partes = []
    try:
        for trecho, codificacao in decode_header(valor):
            if isinstance(trecho, bytes):
                partes.append(trecho.decode(codificacao or "utf-8",
                                            errors="replace"))
            else:
                partes.append(trecho)
    except Exception:
        return str(valor)
    return " ".join("".join(partes).split())


def listar_nao_lidos(max_resultados=10, config=None):
    """E-mails nao lidos via IMAP + senha de app. SO LEITURA.

    Devolve (lista, mensagem_erro). Cada item: id, assunto,
    remetente, data, resumo (vazio: so cabecalho) e importante.
    Importantes (prazo/boleto/reuniao/vencimento) vem primeiro.
    Sem configuracao ou em qualquer falha: ([], mensagem), sem
    estourar e sem abrir navegador nenhum.
    """
    config = carregar_config() if config is None else config
    if not gmail_configurado(config):
        return [], PASSO_A_PASSO_GMAIL
    conexao = None
    try:
        conexao = imaplib.IMAP4_SSL("imap.gmail.com", 993, timeout=15)
        conexao.login(config["gmail_endereco"], config["gmail_senha_app"])
        # readonly=True: nem marcar como lido o Ultron consegue.
        conexao.select("INBOX", readonly=True)
        _tipo, dados = conexao.search(None, "UNSEEN")
        ids = dados[0].split() if dados and dados[0] else []
        ids = ids[-max(1, int(max_resultados)):]  # os mais recentes
        resultado = []
        for num in reversed(ids):
            try:
                _tipo, partes = conexao.fetch(
                    num, "(BODY.PEEK[HEADER.FIELDS (SUBJECT FROM DATE)])")
                bruto = b""
                for parte in partes or []:
                    if isinstance(parte, tuple) and len(parte) > 1:
                        bruto += parte[1]
                msg = email.message_from_bytes(bruto)
                assunto = _decodificar_cabecalho(msg.get("Subject")) or "(sem assunto)"
                resultado.append({
                    "id": num.decode("ascii", "replace"),
                    "assunto": assunto,
                    "remetente": _decodificar_cabecalho(msg.get("From")),
                    "data": _decodificar_cabecalho(msg.get("Date")),
                    "resumo": "",
                    "importante": eh_importante(assunto),
                })
            except Exception:
                continue
        resultado.sort(key=lambda e: not e["importante"])
        return resultado, ""
    except imaplib.IMAP4.error:
        import conta_senha as _conta
        return [], _conta.texto_aviso(
            "Gmail", onde="Configurações > Google")
    except Exception as e:
        return [], "Nao consegui ler o Gmail agora: %s" % e
    finally:
        if conexao is not None:
            try:
                conexao.logout()
            except Exception:
                pass


# ---------------------------------------------------------- agenda ---
def _desdobrar_linhas(texto):
    """ICS dobra linha longa com espaco/tab no comeco da seguinte."""
    linhas = []
    for linha in (texto or "").replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if linha[:1] in (" ", "\t") and linhas:
            linhas[-1] += linha[1:]
        elif linha.strip():
            linhas.append(linha.rstrip())
    return linhas


def _analisar_data_ics(valor, parametros):
    """Valor de DTSTART/DTEND -> (datetime com fuso | date, dia_inteiro).

    Aceita: 20261212 (dia inteiro), 20261212T140000 com TZID=...,
    20261212T170000Z (UTC) e horario sem fuso (vale America/Sao_Paulo).
    Devolve (None, False) se nao entender.
    """
    valor = (valor or "").strip()
    if re.fullmatch(r"\d{8}", valor):
        try:
            return date(int(valor[0:4]), int(valor[4:6]), int(valor[6:8])), True
        except ValueError:
            return None, False
    m = re.fullmatch(r"(\d{8})T(\d{6})(Z?)", valor)
    if not m:
        return None, False
    dia_txt, hora_txt, zulu = m.groups()
    try:
        ingenuo = datetime(int(dia_txt[0:4]), int(dia_txt[4:6]), int(dia_txt[6:8]),
                           int(hora_txt[0:2]), int(hora_txt[2:4]), int(hora_txt[4:6]))
    except ValueError:
        return None, False
    if zulu:
        return ingenuo.replace(tzinfo=timezone.utc).astimezone(FUSO_LOCAL), False
    tzid = (parametros or {}).get("TZID", "").strip('"')
    fuso = FUSO_LOCAL
    if tzid and tzid != "America/Sao_Paulo":
        try:
            from zoneinfo import ZoneInfo
            fuso = ZoneInfo(tzid)
        except Exception:
            fuso = FUSO_LOCAL
    return ingenuo.replace(tzinfo=fuso).astimezone(FUSO_LOCAL), False


_DIAS_RRULE = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}


def _ocorre_no_dia(inicio, rrule, dia_alvo):
    """O evento (inicio: date|datetime) ocorre em dia_alvo?

    RRULE minimo: FREQ=DAILY/WEEKLY/MONTHLY/YEARLY, INTERVAL, COUNT,
    UNTIL e BYDAY (so no WEEKLY). Sem RRULE: so no dia do inicio.
    """
    dia_inicio = inicio.date() if isinstance(inicio, datetime) else inicio
    if dia_alvo < dia_inicio:
        return False
    if not rrule:
        return dia_alvo == dia_inicio
    partes = {}
    for pedaco in rrule.split(";"):
        if "=" in pedaco:
            chave, valor = pedaco.split("=", 1)
            partes[chave.strip().upper()] = valor.strip().upper()
    freq = partes.get("FREQ", "")
    try:
        intervalo = max(1, int(partes.get("INTERVAL", "1")))
    except ValueError:
        intervalo = 1
    # UNTIL: data (20261231) ou data-hora UTC (20261231T235959Z).
    ate = partes.get("UNTIL", "")
    if ate:
        limite, _ = _analisar_data_ics(ate, {})
        if limite is not None:
            dia_limite = limite.date() if isinstance(limite, datetime) else limite
            if dia_alvo > dia_limite:
                return False
    # COUNT: quantas ocorrencias no total, contando a primeira.
    contagem = None
    try:
        contagem = int(partes["COUNT"]) if "COUNT" in partes else None
    except ValueError:
        contagem = None

    if freq == "DAILY":
        diferenca = (dia_alvo - dia_inicio).days
        if diferenca % intervalo:
            return False
        return contagem is None or diferenca // intervalo < contagem
    if freq == "WEEKLY":
        byday = [d for d in partes.get("BYDAY", "").split(",") if d in _DIAS_RRULE]
        dias_semana = sorted({_DIAS_RRULE[d] for d in byday}) or [dia_inicio.weekday()]
        if dia_alvo.weekday() not in dias_semana:
            return False
        segunda_inicio = dia_inicio - timedelta(days=dia_inicio.weekday())
        segunda_alvo = dia_alvo - timedelta(days=dia_alvo.weekday())
        semanas = (segunda_alvo - segunda_inicio).days // 7
        if semanas % intervalo:
            return False
        if contagem is not None:
            # Ocorrencias ate o dia alvo (inclusive), semana a semana.
            ocorridas = 0
            semana = segunda_inicio
            while semana <= segunda_alvo:
                for wd in dias_semana:
                    d = semana + timedelta(days=wd)
                    if dia_inicio <= d <= dia_alvo:
                        ocorridas += 1
                semana += timedelta(weeks=intervalo)
            if ocorridas > contagem:
                return False
        return True
    if freq == "MONTHLY":
        meses = (dia_alvo.year - dia_inicio.year) * 12 + (dia_alvo.month - dia_inicio.month)
        if meses < 0 or meses % intervalo or dia_alvo.day != dia_inicio.day:
            return False
        return contagem is None or meses // intervalo < contagem
    if freq == "YEARLY":
        anos = dia_alvo.year - dia_inicio.year
        if anos < 0 or anos % intervalo:
            return False
        if (dia_alvo.month, dia_alvo.day) != (dia_inicio.month, dia_inicio.day):
            return False
        return contagem is None or anos // intervalo < contagem
    return dia_alvo == dia_inicio


def analisar_ics(texto, dia_alvo=None):
    """Le um .ics e devolve os compromissos de dia_alvo (padrao: hoje).

    Cada item: titulo, hora ("HH:MM" ou "o dia todo"), fim, local e
    dia_inteiro. Dia inteiro primeiro, depois por hora. Evento de
    varios dias (dia inteiro) aparece em todos os dias do periodo.
    """
    dia_alvo = dia_alvo or datetime.now(FUSO_LOCAL).date()
    eventos = []
    atual = None
    for linha in _desdobrar_linhas(texto):
        if linha == "BEGIN:VEVENT":
            atual = {}
            continue
        if linha == "END:VEVENT":
            if atual is not None:
                eventos.append(atual)
            atual = None
            continue
        if atual is None or ":" not in linha:
            continue
        nome_param, valor = linha.split(":", 1)
        pedacos = nome_param.split(";")
        nome = pedacos[0].strip().upper()
        parametros = {}
        for pedaco in pedacos[1:]:
            if "=" in pedaco:
                chave, val = pedaco.split("=", 1)
                parametros[chave.strip().upper()] = val.strip()
        atual[nome] = (valor.strip(), parametros)

    resultado = []
    for evento in eventos:
        if "DTSTART" not in evento:
            continue
        inicio, dia_inteiro = _analisar_data_ics(*evento["DTSTART"])
        if inicio is None:
            continue
        fim = None
        if "DTEND" in evento:
            fim, _ = _analisar_data_ics(*evento["DTEND"])
        rrule = evento.get("RRULE", ("", {}))[0]
        # EXDATE simples: datas excluidas da recorrencia.
        excluidas = set()
        if "EXDATE" in evento:
            for valor in evento["EXDATE"][0].split(","):
                excluida, _ = _analisar_data_ics(valor, evento["EXDATE"][1])
                if excluida is not None:
                    excluidas.add(excluida.date() if isinstance(excluida, datetime)
                                  else excluida)
        if dia_alvo in excluidas:
            continue
        ocorre = _ocorre_no_dia(inicio, rrule, dia_alvo)
        if not ocorre and dia_inteiro and isinstance(fim, date) and not rrule:
            # Evento de dia inteiro de varios dias: DTEND e exclusivo.
            ocorre = inicio <= dia_alvo < fim
        if not ocorre:
            continue
        titulo = evento.get("SUMMARY", ("(sem titulo)", {}))[0]
        titulo = titulo.replace("\\,", ",").replace("\\n", " ").strip() or "(sem titulo)"
        local = evento.get("LOCATION", ("", {}))[0].replace("\\,", ",").strip()
        if dia_inteiro:
            hora_txt, fim_txt = "o dia todo", ""
        else:
            hora_txt = inicio.strftime("%H:%M")
            fim_txt = fim.strftime("%H:%M") if isinstance(fim, datetime) else ""
        resultado.append({
            "titulo": titulo, "hora": hora_txt, "fim": fim_txt,
            "local": local, "dia_inteiro": dia_inteiro,
        })
    resultado.sort(key=lambda e: (not e["dia_inteiro"], e["hora"]))
    return resultado


def listar_eventos_hoje(max_resultados=8, config=None, dia_alvo=None):
    """Compromissos de hoje pela URL secreta iCal. SO LEITURA.

    Devolve (lista, mensagem_erro), sem estourar em falha nenhuma.
    """
    config = carregar_config() if config is None else config
    if not agenda_configurada(config):
        return [], PASSO_A_PASSO_AGENDA
    url = config["agenda_ical_url"]
    if not url.lower().startswith(("http://", "https://")):
        return [], ("A URL da agenda nao parece valida. Confira em "
                    "Configuracoes > Google (e o endereco secreto no "
                    "formato iCal, termina em .ics).")
    try:
        pedido = urllib.request.Request(url, headers={"User-Agent": "Ultron"})
        with urllib.request.urlopen(pedido, timeout=15) as resp:
            texto = resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        import conta_senha as _conta
        if _conta.eh_falha_autenticacao(e):
            return [], _conta.texto_aviso(
                "Agenda",
                onde="Configurações > Google")
        return [], "Nao consegui baixar a agenda agora."
    if "BEGIN:VCALENDAR" not in texto:
        return [], ("O que voltou da URL nao e uma agenda (.ics). Confira "
                    "se colou o endereco secreto no formato iCal.")
    return analisar_ics(texto, dia_alvo=dia_alvo)[:max(1, int(max_resultados))], ""
