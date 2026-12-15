# gmail_organizar.py
# Ler o Gmail para organizar: lista e-mails recentes nao lidos e sugere
# criar Tarefa, Lembrete ou Nota a partir de cada um.
#
# Regras duras:
# - NUNCA pede a senha do Gmail dentro do Ultron e NUNCA guarda senha.
#   O acesso usa OAuth2 do Google: credentials.json (baixado do Google
#   Cloud) + token.json (gerado na primeira autorizacao, no navegador).
# - Se a biblioteca google-api-python-client nao estiver instalada, nada
#   quebra: o import fica dentro de try/except e a tela explica como
#   instalar. O resto do Organizar continua funcionando.
# - Se ainda nao estiver configurado, mostra o passo a passo simples.
import json
import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CREDENCIAIS = os.path.join(PASTA, "credentials.json")
ARQUIVO_TOKEN = os.path.join(PASTA, "token.json")
ESCOPOS = ["https://www.googleapis.com/auth/gmail.readonly"]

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
    "Para ler o Gmail no Ultron (sem senha, so autorizacao do Google):\n"
    "1. Abra console.cloud.google.com e crie um projeto (ex: Ultron).\n"
    "2. Em APIs e Servicos > Biblioteca, ative a API do Gmail.\n"
    "3. Em APIs e Servicos > Credenciais, crie um ID do cliente OAuth\n"
    "   (tipo: app para computador) e baixe o arquivo JSON.\n"
    "4. Renomeie o arquivo para credentials.json e coloque na pasta\n"
    "   do Ultron, junto com o entalho.py.\n"
    "5. Volte aqui e toque em Conectar Gmail: o navegador abre para\n"
    "   voce autorizar com a sua conta Google. Pronto.\n"
    "O Ultron nunca pede a sua senha do Gmail e nunca guarda senha."
)

COMO_INSTALAR = (
    "Falta a biblioteca do Google. Instale com:\n"
    "pip install google-api-python-client google-auth-oauthlib\n"
    "Depois feche e abra o Ultron de novo. O resto do Organizar\n"
    "continua funcionando sem ela."
)


def status_gmail():
    """Devolve (estado, mensagem) para a tela decidir o que mostrar.

    Estados: 'ok' | 'sem_biblioteca' | 'sem_credenciais' | 'sem_token'.
    """
    if not BIBLIOTECA_DISPONIVEL:
        return "sem_biblioteca", COMO_INSTALAR
    if not os.path.exists(ARQUIVO_CREDENCIAIS):
        return "sem_credenciais", PASSO_A_PASSO
    if not os.path.exists(ARQUIVO_TOKEN):
        return "sem_token", (
            "credentials.json encontrado. Falta autorizar:\n"
            "toque em Conectar Gmail e autorize no navegador.\n"
            "O Ultron nunca pede a sua senha do Gmail."
        )
    return "ok", "Gmail conectado."


def obter_servico():
    """Cria o servico do Gmail (ou None, com a mensagem do erro).

    Reusa o token salvo; renova sozinho quando expira. Na primeira vez
    abre o navegador para autorizar (fluxo OAuth do Google).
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
            return None, "Nao consegui conectar ao Gmail: %s" % e
    try:
        return build("gmail", "v1", credentials=creds), ""
    except Exception as e:
        return None, "Nao consegui abrir o Gmail: %s" % e


def listar_nao_lidos(max_resultados=10):
    """Lista e-mails recentes nao lidos.

    Devolve (lista, mensagem_erro). Cada item: id, assunto, remetente,
    data e resumo. Em qualquer falha devolve ([], mensagem) sem estourar.
    """
    servico, erro = obter_servico()
    if servico is None:
        return [], erro
    try:
        resp = servico.users().messages().list(
            userId="me", q="is:unread", maxResults=max_resultados).execute()
        mensagens = resp.get("messages", [])
        resultado = []
        for m in mensagens:
            try:
                detalhe = servico.users().messages().get(
                    userId="me", id=m["id"], format="metadata",
                    metadataHeaders=["Subject", "From", "Date"]).execute()
                cabecalhos = {h["name"]: h["value"]
                              for h in detalhe.get("payload", {}).get("headers", [])}
                resultado.append({
                    "id": m["id"],
                    "assunto": cabecalhos.get("Subject", "(sem assunto)"),
                    "remetente": cabecalhos.get("From", ""),
                    "data": cabecalhos.get("Date", ""),
                    "resumo": detalhe.get("snippet", ""),
                })
            except Exception:
                continue
        return resultado, ""
    except Exception as e:
        return [], "Nao consegui listar os e-mails: %s" % e


def sugerir_tipo(email):
    """Sugere Tarefa, Lembrete ou Nota a partir do assunto/resumo."""
    texto = ((email.get("assunto") or "") + " " +
             (email.get("resumo") or "")).lower()
    for palavra in ("lembrar", "lembrete", "vencimento", "vence", "pagar",
                    "boleto", "prazo", "agendar", "reuniao", "consulta"):
        if palavra in texto:
            return "Lembrete"
    for palavra in ("tarefa", "fazer", "pendente", "resolver", "revisar",
                    "responder", "enviar", "providenciar"):
        if palavra in texto:
            return "Tarefa"
    return "Nota"


def texto_para_item(email):
    """Texto pronto para virar item: assunto (+ remetente, se houver)."""
    assunto = (email.get("assunto") or "(sem assunto)").strip()
    remetente = (email.get("remetente") or "").strip()
    if remetente:
        return "%s (%s)" % (assunto, remetente)
    return assunto
