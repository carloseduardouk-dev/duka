# whatsapp_ultron.py — Ultron v7.8.3 (base v7.8.2)
# v7.8.3 (Senhor confirmou "Sim" pra conectar):
# caminho OFICIAL e honesto, sem ban — NADA de
# biblioteca nao oficial, automacao/scraping do
# WhatsApp Web, ler conversa ou apertar enviar
# por ele. Conectar = abrir https://web.whatsapp.com/
# no navegador padrao dele (xdg-open em lista, sem
# shell; abridor injetavel p/ teste) e guiar o QR
# no celular uma vez; a sessao fica no navegador
# dele e o Ultron NAO le conversa. Estado de
# conexao e DECLARADO por ele ("ja conectei" /
# "desconectei", com data/hora), rotulado nao
# verificado — sem ler a conta nao da pra conferir
# por fora, e nao finjo que conferi. Contato com
# telefone so local (whatsapp_estado.json, nunca
# zip/Diario/correio/cerebro/memoria), mostrado so
# com final mascarado. Mandar so com confirmacao
# de contato E texto exato: com o sim dele, abre o
# link oficial send?phone=&text= com a mensagem
# pronta e ELE aperta enviar la; sem sim, zero
# abertura. Silencio configuravel (padrao
# 22:00-07:00) respeitado em pode_avisar; sem ler
# a conta NAO ha aviso de mensagem chegando —
# regras prontas, sem fingir aviso. Auto-resposta
# padrao DESLIGADA, so regra ensinada+aprovada, e
# honestamente nao responde ninguem sem leitura.
# Regras duras: QR escaneado por ele, nunca pedir
# senha/codigo em chat; so os aparelhos DELE sao
# legitimos em Aparelhos conectados (desconhecido/
# fantasma ele desconecta la; QR de outra pessoa
# nunca) — orientacao no guia/status, sem fingir
# verificacao: o Ultron nao enxerga nem remove
# aparelho da conta (nao le a conta). Nome
# ambiguo pergunta qual, nunca chuta; conversa
# nunca vai pra
# cerebro gratuito/de teste, Diario so metadado
# (sem nome/texto/telefone). Sem Qt: a tela mora
# em whatsapp_tela.py.
import json
import os
import re
import subprocess
import unicodedata
from datetime import datetime
from urllib.parse import quote

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "whatsapp_estado.json"

URL_WEB = "https://web.whatsapp.com/"
URL_ENVIAR = "https://web.whatsapp.com/send"

# Teto de avisos por hora, por intensidade do Modo Vivo.
TETO_AVISOS_HORA = {"calmo": 2, "normal": 6, "agitado": 15}

SILENCIO_PADRAO = {"inicio": "22:00", "fim": "07:00"}

# Phantom legitimo = so aparelho DELE. Orientacao
# honesta pro Senhor conferir; o Ultron NAO
# enxerga nem remove aparelho da conta.
ALERTA_APARELHOS_DELE = (
    "Só os seus aparelhos são legítimos, Senhor: "
    "confere em WhatsApp > Aparelhos conectados; "
    "desconhecido/fantasma que não for seu, "
    "desconecta lá na hora; e nunca escaneia QR "
    "que outra pessoa mandar. Eu não enxergo nem "
    "removo aparelho da sua conta (não leio a "
    "conta) — é só orientação pra você conferir, "
    "sem fingir verificação.")

GUIA_CONECTAR = (
    "No celular, Senhor: WhatsApp > Aparelhos "
    "conectados > Conectar aparelho > escaneia o QR "
    "que aparece no navegador, uma vez só. Depois "
    "volta aqui e diz 'já conectei o whatsapp'. "
    "Nunca me passa senha nem código no chat — a "
    "sessão fica no seu navegador e eu não leio "
    "suas conversas. " + ALERTA_APARELHOS_DELE)

# Limites honestos do caminho oficial, sem rodeio.
O_QUE_FALTA = (
    "O caminho é o oficial, Senhor: eu abro o "
    "WhatsApp Web no seu navegador e você escaneia "
    "o QR no celular uma vez — a sessão fica no seu "
    "navegador. Eu NÃO leio suas conversas, NÃO "
    "automatizo a página e NÃO aperto enviar por "
    "você: isso arriscaria seu número. Pra mandar, "
    "mostro contato (só o final do telefone) e "
    "texto exato, pergunto 'posso mandar?' e, com "
    "seu sim, abro a conversa oficial com a "
    "mensagem pronta — quem aperta enviar é você. "
    "Sem ler a conta, não consigo conferir a sessão "
    "por fora nem avisar mensagem chegando: a "
    "conexão aqui é a que você declarar, e as "
    "regras de aviso/silêncio ficam prontas sem "
    "fingir aviso. Auto-resposta segue DESLIGADA "
    "por padrão e não responde ninguém sem leitura.")


from texto_comum import sem_acento as _sem_acento


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_WHATSAPP_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def _estado_padrao():
    return {"contatos_importantes": [],
            "contatos_telefone": [],
            "conexao_declarada": None,
            "silencio": dict(SILENCIO_PADRAO),
            "avisos_ligados": True,
            "resposta_automatica": False,
            "regra_resposta": "",
            "avisos_hora": []}


def carregar_estado(pasta_dados=None):
    """Estado local + migracao do formato antigo
    (v7.2.5/v7.6.5): campos novos ganham padrao
    seguro sem apagar regra/marcado nenhum."""
    estado = _estado_padrao()
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return estado
    if not isinstance(dados, dict):
        return estado
    marcados = dados.get("contatos_importantes")
    if isinstance(marcados, list):
        estado["contatos_importantes"] = [
            str(c).strip()[:60] for c in marcados
            if str(c).strip()]
    cadastrados = dados.get("contatos_telefone")
    if isinstance(cadastrados, list):
        for item in cadastrados:
            if not isinstance(item, dict):
                continue
            nome = re.sub(r"\s+", " ",
                          str(item.get("nome") or "")
                          ).strip()[:60]
            telefone = normalizar_telefone(
                item.get("telefone"))
            if nome and telefone:
                estado["contatos_telefone"].append(
                    {"nome": nome,
                     "telefone": telefone})
    conexao = dados.get("conexao_declarada")
    if isinstance(conexao, dict) and \
            "conectado" in conexao:
        estado["conexao_declarada"] = {
            "conectado": bool(conexao.get("conectado")),
            "quando": str(conexao.get("quando") or "")}
    silencio = dados.get("silencio")
    if isinstance(silencio, dict):
        ini = _hora_valida(silencio.get("inicio"))
        fim = _hora_valida(silencio.get("fim"))
        if ini and fim and ini != fim:
            estado["silencio"] = {"inicio": ini,
                                  "fim": fim}
    estado["avisos_ligados"] = bool(
        dados.get("avisos_ligados", True))
    # Responder sozinho: DESLIGADO por padrao, so
    # liga com regra aprovada por ele.
    estado["resposta_automatica"] = bool(
        dados.get("resposta_automatica", False))
    estado["regra_resposta"] = str(
        dados.get("regra_resposta") or "")[:300]
    avisos = dados.get("avisos_hora")
    if isinstance(avisos, list):
        estado["avisos_hora"] = [
            t for t in avisos
            if isinstance(t, (int, float))]
    return estado


def _salvar_estado(estado, pasta_dados=None):
    caminho = _caminho_estado(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        try:
            import persistencia as _persist
            return bool(_persist.gravar_json(
                caminho, estado, indent=2, modo=0o600))
        except Exception:
            pass
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        try:
            os.chmod(caminho, 0o600)
        except Exception:
            pass
        return True
    except Exception:
        return False


# ------------------------------------------- telefone local --
def normalizar_telefone(bruto):
    """Telefone BR -> digitos com 55, ou None.
    10-11 digitos (DDD+numero) ganha 55; 12-13
    comecando 55 vale; o resto e invalido e quem
    chama confessa — nunca chuto numero."""
    digitos = re.sub(r"\D+", "", str(bruto or ""))
    if len(digitos) in (10, 11):
        return "55" + digitos
    if len(digitos) in (12, 13) and \
            digitos.startswith("55"):
        return digitos
    return None


def mascarar_telefone(digitos):
    digitos = re.sub(r"\D+", "", str(digitos or ""))
    if len(digitos) < 4:
        return "•••"
    return "•••" + digitos[-4:]


def contatos_cadastrados(pasta_dados=None):
    return list(carregar_estado(pasta_dados)
                ["contatos_telefone"])


def nomes_conhecidos(pasta_dados=None):
    """Cadastrados (com telefone) + importantes,
    sem duplicar o mesmo nome: 'Maria' cadastrada
    e marcada e uma pessoa so, nao ambiguidade."""
    estado = carregar_estado(pasta_dados)
    nomes = []
    vistos = set()
    for item in estado["contatos_telefone"]:
        chave = _sem_acento(item["nome"]).lower()
        if chave not in vistos:
            vistos.add(chave)
            nomes.append(item["nome"])
    for nome in estado["contatos_importantes"]:
        chave = _sem_acento(nome).lower()
        if chave not in vistos:
            vistos.add(chave)
            nomes.append(nome)
    return nomes


def telefone_de(nome, pasta_dados=None):
    alvo = _sem_acento(nome).lower()
    for item in contatos_cadastrados(pasta_dados):
        if _sem_acento(item["nome"]).lower() == alvo:
            return item["telefone"]
    return None


def cadastrar_contato(nome, telefone, trocar=False,
                      pasta_dados=None):
    """Cadastra nome+telefone SO local. Mesmo nome
    com telefone diferente: recusa dizendo o final
    atual; so troca com trocar=True explicito."""
    nome = re.sub(r"\s+", " ", str(nome or "")).strip()[:60]
    if not nome:
        return False, ("Me diz o nome do contato, "
                       "Senhor, que eu cadastro.")
    digitos = normalizar_telefone(telefone)
    if not digitos:
        return False, (
            "Esse telefone não fecha, Senhor — preciso "
            "de DDD + número ou já "
            "com 55 na frente. Não cadastrei nada e "
            "não chuto número de ninguém.")
    estado = carregar_estado(pasta_dados)
    alvo = _sem_acento(nome).lower()
    for item in estado["contatos_telefone"]:
        if _sem_acento(item["nome"]).lower() == alvo:
            if item["telefone"] == digitos:
                return True, (
                    "%s já tá cadastrado com esse "
                    "telefone, Senhor (final %s)."
                    % (item["nome"],
                       mascarar_telefone(digitos)))
            if not trocar:
                return False, (
                    "%s já tá cadastrado com outro "
                    "telefone, Senhor (final %s). Não "
                    "troquei nada — pra trocar de "
                    "verdade diz: 'troca o telefone "
                    "do whatsapp de %s pra <número "
                    "novo>'."
                    % (item["nome"],
                       mascarar_telefone(
                           item["telefone"]),
                       item["nome"]))
            item["telefone"] = digitos
            _salvar_estado(estado, pasta_dados)
            return True, (
                "Telefone de %s trocado, Senhor — "
                "agora final %s. Fica só aqui no seu "
                "PC." % (item["nome"],
                         mascarar_telefone(digitos)))
    estado["contatos_telefone"].append(
        {"nome": nome, "telefone": digitos})
    _salvar_estado(estado, pasta_dados)
    return True, (
        "Contato %s cadastrado, Senhor (final %s). "
        "O número fica só aqui no seu PC — nunca vai "
        "pra Diário, correio ou cérebro."
        % (nome, mascarar_telefone(digitos)))


# ------------------------------------------ conexao oficial --
def abrir_url_oficial(url, abridor=None):
    """Abre SO endereco oficial do WhatsApp Web no
    navegador padrao dele (xdg-open em lista, sem
    shell). Abridor injetavel pra teste. Outro
    endereco nunca abre por aqui."""
    url = str(url or "")
    if not url.startswith("https://web.whatsapp.com/"):
        return False
    try:
        if abridor is not None:
            return bool(abridor(url))
        processo = subprocess.Popen(
            ["xdg-open", url],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True)
        return processo is not None
    except Exception:
        return False


def conectar(abridor=None):
    """Abre o WhatsApp Web oficial + guia do QR.
    Nao le conversa, nao pede senha/codigo."""
    if abrir_url_oficial(URL_WEB, abridor=abridor):
        return {"ok": True, "estado": "aberto",
                "mensagem": (
                    "Abri o WhatsApp Web oficial no "
                    "seu navegador, Senhor. " +
                    GUIA_CONECTAR)}
    return {"ok": False, "estado": "falhou_abrir",
            "mensagem": (
                "Não consegui abrir o navegador, "
                "Senhor — não finjo que abri. Abre "
                "web.whatsapp.com na mão que dá no "
                "mesmo. " + GUIA_CONECTAR)}


def declarar_conexao(conectado, agora=None,
                     pasta_dados=None):
    """Guarda a DECLARACAO dele com data/hora.
    Rotulado nao verificado: sem ler a conta, o
    Ultron nao confere a sessao por fora."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    estado["conexao_declarada"] = {
        "conectado": bool(conectado),
        "quando": agora.strftime("%Y-%m-%d %H:%M")}
    _salvar_estado(estado, pasta_dados)
    if conectado:
        return True, (
            "Anotado, Senhor: você declarou que "
            "conectou o WhatsApp (%s). Sendo honesto: "
            "eu não consigo verificar a sessão por "
            "fora sem ler sua conta — e não leio. "
            "Pra mandar, cadastra o contato com "
            "telefone e diz 'manda zap pra NOME: "
            "texto' que eu preparo com confirmação."
            % agora.strftime("%d/%m %H:%M"))
    return True, (
        "Anotado, Senhor: você declarou que "
        "desconectou o WhatsApp (%s). Não verifiquei "
        "por fora — sem ler sua conta eu não consigo, "
        "e não leio. Quando quiser, diz 'conecta o "
        "whatsapp' que eu abro o oficial de novo."
        % agora.strftime("%d/%m %H:%M"))


def texto_conexao(estado=None, pasta_dados=None):
    estado = estado or carregar_estado(pasta_dados)
    conexao = estado.get("conexao_declarada")
    if not conexao:
        return ("Conexão: nenhuma declarada ainda, "
                "Senhor — diz 'conecta o whatsapp' que "
                "eu abro o oficial e guio o QR.")
    quando = str(conexao.get("quando") or "")
    try:
        quando = datetime.strptime(
            quando, "%Y-%m-%d %H:%M").strftime(
                "%d/%m %H:%M")
    except Exception:
        pass
    if conexao.get("conectado"):
        return ("Conexão: conectado, declarado por "
                "você em %s (não verificado por mim — "
                "não leio sua conta)." % quando)
    return ("Conexão: desconectado, declarado por "
            "você em %s (não verificado por mim)."
            % quando)


# -------------------------------------------------- silencio --
def _hora_valida(bruto):
    m = re.match(r"^\s*(\d{1,2})(?:[:h](\d{2}))?\s*$",
                 str(bruto or ""))
    if not m:
        return None
    hora = int(m.group(1))
    minuto = int(m.group(2) or 0)
    if hora > 23 or minuto > 59:
        return None
    return "%02d:%02d" % (hora, minuto)


def definir_silencio(inicio, fim, pasta_dados=None):
    ini = _hora_valida(inicio)
    fim_v = _hora_valida(fim)
    if not ini or not fim_v or ini == fim_v:
        return False, (
            "Horário de silêncio não fechou, Senhor "
            "— diz assim: 'silêncio do whatsapp das "
            "22 às 7'. Não mexi em nada.")
    estado = carregar_estado(pasta_dados)
    estado["silencio"] = {"inicio": ini, "fim": fim_v}
    _salvar_estado(estado, pasta_dados)
    return True, (
        "Silêncio do WhatsApp guardado, Senhor: das "
        "%s às %s. Nesse horário aviso nenhum te "
        "interrompe — e, sendo honesto, sem ler sua "
        "conta eu não aviso mensagem chegando em "
        "horário nenhum; a regra fica pronta."
        % (ini, fim_v))


def silencio_agora(agora=None, pasta_dados=None,
                   estado=None):
    """True dentro do silencio (atravessa a
    meia-noite: 22:00-07:00 pega 23h e 3h)."""
    agora = agora or datetime.now()
    estado = estado or carregar_estado(pasta_dados)
    silencio = estado.get("silencio") or SILENCIO_PADRAO
    ini = _hora_valida(silencio.get("inicio")) or "22:00"
    fim = _hora_valida(silencio.get("fim")) or "07:00"
    atual = agora.hour * 60 + agora.minute
    ini_m = int(ini[:2]) * 60 + int(ini[3:])
    fim_m = int(fim[:2]) * 60 + int(fim[3:])
    if ini_m < fim_m:
        return ini_m <= atual < fim_m
    return atual >= ini_m or atual < fim_m


# --------------------------------------------- importantes --
def marcar_importante(nome, pasta_dados=None):
    """Marca contato/grupo que importa (nome que ELE
    deu). Repetido nao duplica."""
    nome = re.sub(r"\s+", " ", str(nome or "")).strip()[:60]
    if not nome:
        return False, ("Me diz o nome do contato ou "
                       "grupo, Senhor, que eu marco.")
    estado = carregar_estado(pasta_dados)
    lista = estado["contatos_importantes"]
    if any(_sem_acento(c).lower() == _sem_acento(nome).lower()
           for c in lista):
        return True, ("%s já tá marcado como importante, "
                      "Senhor." % nome)
    lista.append(nome)
    _salvar_estado(estado, pasta_dados)
    return True, (
        "Marquei %s como importante, Senhor. Sendo "
        "honesto: sem ler sua conta eu não aviso "
        "mensagem chegando — a regra fica pronta e "
        "respeita o silêncio; dos outros, silêncio "
        "sempre." % nome)


def desmarcar_importante(nome, pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    antes = len(estado["contatos_importantes"])
    estado["contatos_importantes"] = [
        c for c in estado["contatos_importantes"]
        if _sem_acento(c).lower()
        != _sem_acento(nome).lower()]
    if len(estado["contatos_importantes"]) == antes:
        return False, ("%s não tava marcado, Senhor — "
                       "não mexi em nada." % nome)
    _salvar_estado(estado, pasta_dados)
    return True, ("Desmarquei %s, Senhor." % nome)


def eh_importante(nome, pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    alvo = _sem_acento(nome).lower()
    return any(_sem_acento(c).lower() == alvo
               for c in estado["contatos_importantes"])


def pode_avisar(nome, agora=None, intensidade="normal",
                silencio=None, pasta_dados=None):
    """(pode, motivo). Aviso so de quem importa, fora
    do silencio configurado, dentro do teto. Nao
    registra nada: quem avisa chama registrar_aviso.
    silencio=None le o horario guardado; True/False
    explicito continua valendo (compatibilidade)."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    if not estado.get("avisos_ligados", True):
        return False, "avisos do WhatsApp desligados"
    if not eh_importante(nome, pasta_dados):
        return False, "contato/grupo não marcado"
    if silencio is None:
        silencio = silencio_agora(agora, estado=estado)
    if silencio:
        return False, "horário de silêncio do WhatsApp"
    teto = TETO_AVISOS_HORA.get(
        str(intensidade or "normal").lower(), 6)
    corte = agora.timestamp() - 3600
    recentes = [t for t in estado.get("avisos_hora") or []
                if isinstance(t, (int, float)) and t >= corte]
    if len(recentes) >= teto:
        return False, ("teto de avisos do ritmo %s "
                       "atingido" % intensidade)
    return True, ""


def registrar_aviso(agora=None, pasta_dados=None):
    """Conta 1 aviso no teto. So o horario: nenhum texto
    de conversa, nenhum nome de terceiro guardado."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    corte = agora.timestamp() - 3600
    estado["avisos_hora"] = [
        t for t in estado.get("avisos_hora") or []
        if isinstance(t, (int, float)) and t >= corte]
    estado["avisos_hora"].append(agora.timestamp())
    _salvar_estado(estado, pasta_dados)
    return True


# --------------------------------------------- mandar oficial --
def resolver_contato(nome, contatos):
    """Nome -> contato unico, ou ambiguidade honesta.
    contatos: lista de nomes conhecidos. Nome repetido
    ou parecido demais: devolve os candidatos pra ele
    escolher — nunca chuta."""
    nome = re.sub(r"\s+", " ", str(nome or "")).strip()
    contatos = [str(c).strip() for c in (contatos or [])
                if str(c).strip()]
    if not nome:
        return {"estado": "sem_nome", "contato": "",
                "candidatos": []}
    alvo = _sem_acento(nome).lower()
    exatos = [c for c in contatos
              if _sem_acento(c).lower() == alvo]
    if len(exatos) == 1:
        # Nome curto com outro contato de mesmo primeiro
        # nome ("Maria" x "Maria Silva"): ambiguo de
        # verdade — pergunta qual, nunca chuta.
        if " " not in alvo:
            outros = [c for c in contatos
                      if c not in exatos
                      and _sem_acento(c).lower()
                      .split()[:1] == [alvo]]
            if outros:
                return {"estado": "ambiguo",
                        "contato": "",
                        "candidatos": exatos + outros}
        return {"estado": "unico", "contato": exatos[0],
                "candidatos": exatos}
    if len(exatos) > 1:
        return {"estado": "ambiguo", "contato": "",
                "candidatos": exatos}
    parecidos = [c for c in contatos
                 if alvo in _sem_acento(c).lower()
                 or _sem_acento(c).lower() in alvo]
    if len(parecidos) == 1:
        return {"estado": "unico", "contato": parecidos[0],
                "candidatos": parecidos}
    if len(parecidos) > 1:
        return {"estado": "ambiguo", "contato": "",
                "candidatos": parecidos}
    return {"estado": "nao_achei", "contato": "",
            "candidatos": []}


def preparar_envio(nome, texto, contatos=None,
                   pasta_dados=None):
    """Prepara mostrando contato + final mascarado +
    texto EXATO e pergunta 'posso mandar?'. Nao abre
    nada: devolve a pendencia pro sim explicito dele.
    Ambiguo pergunta qual; sem telefone confessa e
    ensina cadastrar; sem texto pede o texto exato."""
    texto = str(texto or "").strip()
    if not texto:
        return {"ok": False, "estado": "sem_texto",
                "mensagem": ("Me diz o texto exato da "
                             "mensagem, Senhor, que eu "
                             "preparo sem mudar uma "
                             "vírgula.")}
    conhecidos = contatos
    if conhecidos is None:
        conhecidos = nomes_conhecidos(pasta_dados)
    resolvido = resolver_contato(nome, conhecidos)
    _fem = _sem_acento(str(nome or "")).lower().split()[:1] in (
        ["yasmin"], ["lorena"], ["riana"], ["leila"])
    _dela = "dela" if _fem else "dele"
    _ela = "ela" if _fem else "ele"
    if resolvido["estado"] == "ambiguo":
        return {"ok": False, "estado": "ambiguo",
                "candidatos": resolvido["candidatos"],
                "mensagem": (
                    "Tem mais de um contato parecido com "
                    "'%s', Senhor: %s. Qual deles? Não "
                    "chuto contato de ninguém."
                    % (nome,
                       ", ".join(resolvido["candidatos"])))}
    if resolvido["estado"] == "nao_achei":
        return {"ok": False, "estado": "nao_achei",
                "contato": nome, "texto": texto,
                "rascunho_preparado": True,
                "mensagem": (
                    "Preparei o rascunho, Senhor — "
                    "não enviei nada:\nPara: %s\n"
                    "Mensagem: \"%s\"\n"
                    "Posso mandar assim que o telefone "
                    "%s estiver cadastrado? Cadastra "
                    "na Conversa do PC: 'cadastra "
                    "contato whatsapp %s' seguido do "
                    "telefone %s — não invento número "
                    "nem mando pra nome chutado."
                    % (nome, texto, _dela, nome, _dela))}
    contato = resolvido["contato"]
    telefone = telefone_de(contato, pasta_dados)
    if not telefone:
        return {"ok": False, "estado": "sem_telefone",
                "contato": contato,
                "mensagem": (
                    "%s tá conhecido, mas sem telefone "
                    "cadastrado, Senhor — sem número eu "
                    "não abro a conversa oficial. "
                    "Preparei o rascunho: \"%s\". "
                    "Posso mandar assim que cadastrar? "
                    "Cadastra assim: 'cadastra contato "
                    "whatsapp %s' seguido do telefone "
                    "%s, na Conversa do PC (fica "
                    "só no seu PC)."
                    % (contato, texto, contato, _dela))}
    final = mascarar_telefone(telefone)
    # v7.9.1: rascunho pra revisao dele (cerebro
    # trocavel): nada sai sem o sim explicito.
    return {"ok": True, "estado": "aguardando_sim",
            "rascunho_revisao": True,
            "precisa_confirmar": True,
            "contato": contato, "texto": texto,
            "telefone": telefone, "final": final,
            "mensagem": (
                "Posso mandar, Senhor? Confere contato "
                "e texto exato:\nPara: %s (final %s)\n"
                "Mensagem: \"%s\"\n"
                "Com seu sim eu abro a conversa no "
                "WhatsApp Web oficial com a mensagem "
                "pronta (o texto vai no link pro "
                "WhatsApp oficial) e o senhor aperta "
                "enviar lá — eu não envio sozinho. "
                "Diz 'sim' ou 'não'."
                % (contato, final, texto))}


def confirmar_envio(pendencia, sim_explicito,
                    transporte=None, registrador=None,
                    abridor=None):
    """So com o sim explicito dele: abre o link
    oficial com a mensagem pronta e ELE aperta
    enviar. Sem sim, zero abertura. Abridor
    falhando confessa, nao jura envio. Diario so
    metadado (sem nome/texto/telefone)."""
    if not sim_explicito:
        return {"ok": False, "estado": "sem_sim",
                "mensagem": ("Sem o seu sim eu não abro "
                             "nada, Senhor. A mensagem "
                             "fica só preparada.")}
    pendencia = pendencia or {}
    if pendencia.get("estado") != "aguardando_sim":
        return {"ok": False, "estado": "sem_pendencia",
                "mensagem": ("Não tem mensagem de "
                             "WhatsApp preparada agora, "
                             "Senhor — prepara primeiro "
                             "que eu mostro contato e "
                             "texto exato.")}
    if transporte is not None:
        # Compatibilidade/teste: transporte injetado.
        try:
            enviado = bool(transporte(
                pendencia["contato"],
                pendencia["texto"]))
        except Exception:
            enviado = False
        if not enviado:
            return {"ok": False, "estado": "falhou",
                    "mensagem": ("Tentei e não deu, "
                                 "Senhor — não juro "
                                 "envio que não "
                                 "confirmei.")}
        _registrar_metadado(registrador)
        return {"ok": True, "estado": "enviado",
                "mensagem": ("Enviado, Senhor — do "
                             "jeito exato que você "
                             "aprovou.")}
    telefone = normalizar_telefone(
        pendencia.get("telefone"))
    if not telefone:
        return {"ok": False, "estado": "sem_telefone",
                "mensagem": (
                    "Essa preparação tá sem telefone, "
                    "Senhor — não abri nada. Cadastra "
                    "o contato com telefone e prepara "
                    "de novo que eu mostro o final "
                    "mascarado antes do sim.")}
    url = ("%s?phone=%s&text=%s"
           % (URL_ENVIAR, telefone,
              quote(str(pendencia.get("texto") or ""),
                    safe="")))
    if not abrir_url_oficial(url, abridor=abridor):
        return {"ok": False, "estado": "falhou_abrir",
                "mensagem": (
                    "Não consegui abrir o navegador, "
                    "Senhor — não abri a conversa e "
                    "não juro envio nenhum. Confere o "
                    "navegador padrão e prepara de "
                    "novo.")}
    _registrar_metadado(registrador)
    return {"ok": True, "estado": "aberto_pronto",
            "mensagem": (
                "Abri a conversa no WhatsApp Web "
                "oficial com a mensagem pronta, "
                "Senhor — confere lá e aperta enviar. "
                "Eu não enviei sozinho: quem manda é "
                "o senhor.")}


def _registrar_metadado(registrador):
    if registrador is None:
        return
    try:
        # So metadado: nunca nome, texto ou telefone.
        registrador(
            "whatsapp_aberto_pronto",
            "Abri conversa oficial do WhatsApp com "
            "mensagem pronta, com o sim do Senhor",
            motivo="confirmação explícita dele",
            resultado="aberto pronto; ele aperta "
                      "enviar",
            detalhes="", origem="whatsapp")
    except Exception:
        pass


def definir_resposta_automatica(ligada, regra="",
                                aprovada_por_ele=False,
                                pasta_dados=None):
    """Responder sozinho: padrao DESLIGADO; ligar exige
    regra escrita E aprovada por ele. Sem leitura da
    conta, ligar so guarda a regra — nao responde
    ninguem, e confessa isso."""
    estado = carregar_estado(pasta_dados)
    if not ligada:
        estado["resposta_automatica"] = False
        _salvar_estado(estado, pasta_dados)
        return True, ("Resposta automática do WhatsApp "
                      "desligada, Senhor. Eu não respondo "
                      "por você.")
    regra = re.sub(r"\s+", " ", str(regra or "")).strip()[:300]
    if not regra or not aprovada_por_ele:
        return False, ("Pra eu responder por você no "
                       "WhatsApp, Senhor, preciso da "
                       "regra escrita e aprovada por você "
                       "— sem isso fica desligado, que é "
                       "o padrão seguro.")
    estado["resposta_automatica"] = True
    estado["regra_resposta"] = regra
    _salvar_estado(estado, pasta_dados)
    return True, ("Regra de resposta automática guardada "
                  "e aprovada por você, Senhor. Sendo "
                  "honesto: sem ler sua conta, ela não "
                  "responde ninguém — só vale se um dia "
                  "existir leitura oficial e segura.")


def status_texto(pasta_dados=None, curto=False):
    estado = carregar_estado(pasta_dados)
    marcados = estado["contatos_importantes"]
    cadastrados = estado["contatos_telefone"]
    silencio = estado.get("silencio") or SILENCIO_PADRAO
    auto = ("ligada com regra aprovada (sem leitura, "
            "não responde ninguém)"
            if estado.get("resposta_automatica")
            else "DESLIGADA (padrão seguro)")
    if curto:
        return (
            "WhatsApp oficial, Senhor: abro no seu "
            "navegador, não leio conversa e não aperto "
            "enviar.\n%s\n"
            "Contatos com telefone: %d · importantes: "
            "%d · silêncio %s-%s · auto-resposta %s.\n%s"
            % (texto_conexao(estado), len(cadastrados),
               len(marcados), silencio["inicio"],
               silencio["fim"], auto,
               ALERTA_APARELHOS_DELE))
    lista_cadastrados = ", ".join(
        "%s (final %s)" % (
            c["nome"],
            mascarar_telefone(c["telefone"]))
        for c in cadastrados)
    linhas = [
        "WhatsApp no Ultron, Senhor — caminho "
        "oficial, sem automação e sem ler conversa:",
        texto_conexao(estado),
        "Contatos com telefone cadastrado: %s."
        % (lista_cadastrados or
           "nenhum ainda (cadastra com 'cadastra "
           "contato whatsapp NOME' + telefone dele)"),
        "Marcados como importantes: %s."
        % (", ".join(marcados) if marcados
           else "nenhum ainda"),
        "Silêncio: das %s às %s. Avisos: %s, só de "
        "quem importa e dentro do teto — mas, sem "
        "ler sua conta, não aviso mensagem "
        "chegando; as regras ficam prontas sem "
        "fingir aviso."
        % (silencio["inicio"], silencio["fim"],
           "ligados" if estado.get("avisos_ligados",
                                   True)
           else "desligados"),
        "Responder por você sozinho: %s." % auto,
        ALERTA_APARELHOS_DELE,
        O_QUE_FALTA,
    ]
    return "\n".join(linhas)
