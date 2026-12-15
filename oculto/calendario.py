# calendario.py
# Ler a Agenda do Google (Google Calendar) para o Resumo da Manhã:
# lista os compromissos de hoje. Mesmo padrão do gmail_organizar.py.
#
# Regras duras:
# - SÓ LEITURA (escopo calendar.readonly): o Ultron nunca cria, edita
#   ou apaga compromisso nenhum.
# - NUNCA pede a senha do Google dentro do Ultron e NUNCA guarda senha.
#   O acesso usa OAuth2 do Google: credentials.json (o MESMO arquivo do
#   Gmail, baixado do Google Cloud) + token_calendario.json (gerado na
#   primeira autorização, no navegador). O token do Gmail (token.json)
#   NÃO é tocado: ele foi autorizado só para o Gmail, e um token novo
#   com outro escopo precisa de arquivo próprio — por isso o nome
#   diferente. Apagar token_calendario.json só faz o Ultron pedir a
#   autorização de novo; o Gmail continua funcionando.
# - Se a biblioteca google-api-python-client não estiver instalada, nada
#   quebra: o import fica dentro de try/except e a tela explica como
#   instalar. O resto do Resumo da Manhã continua funcionando.
# - Se ainda não estiver configurado, mostra o passo a passo simples.
import os
from datetime import datetime, timedelta

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CREDENCIAIS = os.path.join(PASTA, "credentials.json")
ARQUIVO_TOKEN = os.path.join(PASTA, "token_calendario.json")
ESCOPOS = ["https://www.googleapis.com/auth/calendar.readonly"]

try:
    from googleapiclient.discovery import build
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    BIBLIOTECA_DISPONIVEL = True
except Exception:
    build = None
    Request = None
    Credentials = None
    InstalledAppFlow = None
    BIBLIOTECA_DISPONIVEL = False

PASSO_A_PASSO = (
    "Para ler a Agenda no Ultron (sem senha, só autorização do Google):\n"
    "1. Use o MESMO projeto do Google Cloud que você já criou para o Gmail\n"
    "   (console.cloud.google.com). Se ainda não criou, siga o passo a passo\n"
    "   do Gmail na tela Organizar.\n"
    "2. Em APIs e Serviços > Biblioteca, ative também a API do Google Calendar.\n"
    "3. O arquivo credentials.json é o mesmo do Gmail — não precisa baixar outro.\n"
    "4. Toque em Conectar Agenda: o navegador abre para você autorizar\n"
    "   com a sua conta Google (só leitura da agenda). Pronto.\n"
    "O Ultron nunca pede a sua senha do Google e nunca guarda senha."
)

COMO_INSTALAR = (
    "Falta a biblioteca do Google. Instale com:\n"
    "pip install google-api-python-client google-auth-oauthlib\n"
    "Depois feche e abra o Ultron de novo. O resto do Resumo da Manhã\n"
    "continua funcionando sem ela."
)


def status_calendario():
    """Devolve (estado, mensagem) para a tela decidir o que mostrar.

    Estados: 'ok' | 'sem_biblioteca' | 'sem_credenciais' | 'sem_token'.
    """
    if not BIBLIOTECA_DISPONIVEL:
        return "sem_biblioteca", COMO_INSTALAR
    if not os.path.exists(ARQUIVO_CREDENCIAIS):
        return "sem_credenciais", PASSO_A_PASSO
    if not os.path.exists(ARQUIVO_TOKEN):
        return "sem_token", (
            "credentials.json encontrado. Falta autorizar a agenda:\n"
            "toque em Conectar Agenda e autorize no navegador.\n"
            "O Ultron nunca pede a sua senha do Google."
        )
    return "ok", "Agenda conectada."


def obter_servico_calendario():
    """Cria o serviço do Calendar (ou None, com a mensagem do erro).

    Reusa o token salvo (token_calendario.json); renova sozinho quando
    expira. Na primeira vez abre o navegador para autorizar (OAuth).
    """
    if not BIBLIOTECA_DISPONIVEL:
        return None, COMO_INSTALAR
    if not os.path.exists(ARQUIVO_CREDENCIAIS):
        return None, PASSO_A_PASSO
    creds = None
    if os.path.exists(ARQUIVO_TOKEN):
        try:
            creds = Credentials.from_authorized_user_file(ARQUIVO_TOKEN, ESCOPOS)
        except Exception:
            creds = None
    if not creds or not creds.valid:
        try:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    ARQUIVO_CREDENCIAIS, ESCOPOS)
                creds = flow.run_local_server(port=0)
            with open(ARQUIVO_TOKEN, "w", encoding="utf-8") as f:
                f.write(creds.to_json())
        except Exception as e:
            return None, "Não consegui conectar à Agenda: %s" % e
    try:
        return build("calendar", "v3", credentials=creds), ""
    except Exception as e:
        return None, "Não consegui abrir a Agenda: %s" % e


def _hora_de(inicio):
    """Hora (HH:MM) de um evento, ou 'o dia todo' para evento de dia inteiro."""
    if not isinstance(inicio, dict):
        return ""
    data_hora = inicio.get("dateTime") or ""
    if data_hora:
        try:
            return datetime.fromisoformat(data_hora).strftime("%H:%M")
        except Exception:
            return data_hora[11:16] if len(data_hora) >= 16 else ""
    if inicio.get("date"):
        return "o dia todo"
    return ""


def listar_eventos_hoje(max_resultados=8):
    """Lista os compromissos de hoje (só leitura).

    Devolve (lista, mensagem_erro). Cada item: id, titulo, hora,
    fim e local. Em qualquer falha devolve ([], mensagem) sem estourar.
    """
    servico, erro = obter_servico_calendario()
    if servico is None:
        return [], erro
    try:
        agora = datetime.now().astimezone()
        inicio_dia = agora.replace(hour=0, minute=0, second=0, microsecond=0)
        fim_dia = inicio_dia + timedelta(days=1)
        resp = servico.events().list(
            calendarId="primary",
            timeMin=inicio_dia.isoformat(),
            timeMax=fim_dia.isoformat(),
            singleEvents=True, orderBy="startTime",
            maxResults=max_resultados).execute()
        resultado = []
        for evento in resp.get("items", []):
            inicio = evento.get("start", {}) or {}
            fim = evento.get("end", {}) or {}
            resultado.append({
                "id": evento.get("id", ""),
                "titulo": (evento.get("summary") or "(sem título)").strip(),
                "hora": _hora_de(inicio),
                "fim": _hora_de(fim),
                "local": (evento.get("location") or "").strip(),
            })
        return resultado, ""
    except Exception as e:
        return [], "Não consegui listar os compromissos: %s" % e
