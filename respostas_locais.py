# respostas_locais.py — Ultron v7.1.1 (respostas sem cérebro)
# v7.1.1 (prints do Carlos): ele criou a pasta "Outros" na
# area de trabalho organizando sozinho; perguntado "que pasta
# e essa que voce criou?", o cerebro inventou "Tarefas" e a
# correcao "ta escrito Outros" virou frase solta. Agora
# pergunta sobre o que ele fez/criou e correcao de nome sao
# respondidas AQUI, do Diario real + conferencia no disco,
# sem cerebro: nome, onde, por que (motivo registrado),
# quando e como desfazer. Sem registro, honestidade: confere
# o disco e nao inventa autoria nem motivo.
# v6.9.9 (prints do Carlos): o proprio PC entra na rede. Ele
# estava em 192.168.2.116 e ouviu duas vezes "nao vi nenhum
# aparelho com IP final 116" — a varredura nao enxerga a casa.
# Agora a lista inclui "este computador, onde eu moro" (todas
# as interfaces, rede_vigia.ips_proprios) e IP dele nunca e
# "nao vi". Nomear aparelho pelo chat e do comandos.py.
# v6.7.14: componentes do PC, "meu pc aguenta isso?" e "por
# que você tá leve hoje?" respondidos do inventario real, da
# conexao medida e do governador (hardware.py), sem inventar:
# dado indisponivel e dito como nao conseguido ler.
# v6.7.12: perguntas de origem ("quem te criou?", "de onde
# veio seu nome?", "você é o Ultron da Marvel?", "qual sua
# missão?") respondidas em personagem, distinguindo o xará
# dos quadrinhos deste Ultron, sem cair no cérebro.
# Pergunta factual sobre o PC, a rede Wi-Fi, o Diário ou os
# agendamentos da webcam ele responde com os dados que JÁ tem
# aqui no PC, sem chamar LLM nenhum: "consegue ver meu celular
# no ip final 112?", "quem tá na minha rede", "como tá meu pc",
# "o que você fez hoje", "quando você grava".
#
# Por quê: na v6.7.2, sem chave Groq/Gemini e com o Ollama
# parado/lento, até pergunta que ele sabe responder com os
# próprios arquivos caía no cérebro e voltava a frase de
# reserva. Aqui a resposta nasce dos arquivos locais
# (rede_conhecidos.json, diario_ultron.json, modo_vivo.json,
# webcam_agendamentos.json/webcam_config.json) e da percepção
# do PC (modo_vivo.perceber, leitura leve). Dado que não existe
# ainda é dito em personagem ("ainda não vi", "nenhum
# agendamento") — nunca inventado.
#
# Conversa livre NÃO entra aqui: continua indo pro cérebro.
# Sem Qt, sem rede, sem varrer nada: só lê arquivo local.
# Caminhos aceitam os mesmos overrides de ambiente do resto do
# Ultron (ULTRON_REDE_CONHECIDOS etc.), pra testar com dados
# falsos numa pasta temporária.
import json
import os
import re
import shutil
import unicodedata
from datetime import datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))

_DIAS_CURTO = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
_DOCUMENTO_RE = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def _normalizar(texto):
    t = _sem_acento(texto).lower().strip()
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^ultron[, ]+", "", t)
    return t.strip(" .!?")


def _limpo(texto, limite=80):
    t = _DOCUMENTO_RE.sub("[documento omitido]",
                          str(texto or "").strip())
    return re.sub(r"\s+", " ", t)[:limite]


def _caminho(env, nome):
    return os.environ.get(env) or os.path.join(PASTA_ULTRON, nome)


def _ler_json(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _quando_texto(iso, agora=None):
    """ISO -> 'hoje às 14:32' / 'ontem às 09:05' / '03/12 às 21:40'."""
    try:
        momento = datetime.fromisoformat(str(iso or ""))
    except Exception:
        return ""
    agora = agora or datetime.now()
    hora = momento.strftime("%H:%M")
    if momento.date() == agora.date():
        return "hoje às " + hora
    if momento.date() == (agora - timedelta(days=1)).date():
        return "ontem às " + hora
    return momento.strftime("%d/%m") + " às " + hora


# ------------------------------------------------------------------
# Rede Wi-Fi (rede_conhecidos.json, da vigia de rede)
# ------------------------------------------------------------------
def _aparelhos_rede():
    """Aparelhos do registro + o proprio PC garantido
    (v6.9.9). None so se nao ha registro NEM IP proprio
    legivel (vigia nunca varreu e sem rede local)."""
    caminho = _caminho("ULTRON_REDE_CONHECIDOS",
                       "rede_conhecidos.json")
    existia = os.path.exists(caminho)
    try:
        import rede_vigia
        registro = rede_vigia.RegistroRede(caminho)
        registro.garantir_proprio()
        lista = [a for a in registro.aparelhos()
                 if not a.get("ignorado")]
    except Exception:
        if not existia:
            return None
        dados = _ler_json(caminho)
        aparelhos = (dados or {}).get("aparelhos") \
            if isinstance(dados, dict) else None
        if not isinstance(aparelhos, dict):
            return []
        lista = [a for a in aparelhos.values()
                 if isinstance(a, dict)
                 and not a.get("ignorado")]
    if not existia and not any(a.get("proprio") for a in lista):
        return None
    lista.sort(key=lambda a: (not a.get("presente"),
                              not a.get("proprio"),
                              str(a.get("ip") or "")))
    return lista


def _proprio(aparelho):
    return bool((aparelho or {}).get("proprio"))


def _nome_aparelho(aparelho):
    return _limpo(aparelho.get("nome_dado")
                  or aparelho.get("nome") or "", 50)


def _rotulo_aparelho(aparelho):
    nome = _nome_aparelho(aparelho)
    ip = _limpo(aparelho.get("ip") or "", 20)
    if _proprio(aparelho):
        base = nome or "este computador"
        rotulo = "%s (%s)" % (base, ip) if ip else base
        return rotulo + " — este computador, onde eu moro"
    if nome and ip:
        return "%s (%s)" % (nome, ip)
    return nome or ip or "aparelho sem nome nem IP"


def _texto_proprio(aparelho, final=None):
    nome = _nome_aparelho(aparelho)
    ip = _limpo(aparelho.get("ip") or "", 20)
    interface = _limpo(aparelho.get("interface") or "", 20)
    chamado = (" — você chamou ele de %s" % nome) if nome \
        and _limpo(aparelho.get("nome_dado") or "", 50) else ""
    onde = (" pela interface %s" % interface) if interface else ""
    if final:
        return ("Esse eu conheço bem, Carlos: o IP final %s "
                "(%s)%s é este computador, onde eu moro%s. "
                "Ele não aparece na varredura dos vizinhos "
                "porque eu tô dentro dele — mas sei meu "
                "endereço em todas as interfaces."
                % (final, ip, onde, chamado))
    return ("Este computador, onde eu moro, tá no IP %s%s, "
            "Carlos%s." % (ip, onde, chamado))


def _resposta_ip_proprio():
    aparelhos = _aparelhos_rede() or []
    proprios = [a for a in aparelhos if _proprio(a)
                and a.get("presente")]
    if not proprios:
        return ("Não consegui ler meu IP agora, Carlos — "
                "nenhuma interface local respondeu aqui "
                "dentro. Se o cabo/Wi-Fi caiu, é isso; "
                "voltando a rede eu me reconheço na hora.")
    if len(proprios) == 1:
        return _texto_proprio(proprios[0])
    linhas = ["Tenho %d endereços neste computador, Carlos "
              "(um por interface), e todos são a minha casa:"
              % len(proprios)]
    for aparelho in proprios:
        linhas.append("• %s" % _rotulo_aparelho(aparelho))
    return "\n".join(linhas)


def _resposta_rede_geral(agora=None):
    aparelhos = _aparelhos_rede()
    if aparelhos is None:
        return ("Ainda não varri sua rede, Carlos — a vigia de "
                "rede roda comigo aberto e o PC na rede, e "
                "ainda não tenho registro nenhum aqui. Assim "
                "que eu varrer, te conto quem tá conectado.")
    presentes = [a for a in aparelhos if a.get("presente")]
    if not presentes:
        conhecidos = [a for a in aparelhos if a.get("conhecido")]
        if conhecidos:
            ultima = max(
                (str(a.get("ultima_vez") or "") for a in conhecidos),
                default="")
            quando = _quando_texto(ultima, agora)
            return ("Na última varredura não vi ninguém na sua "
                    "rede, Carlos. Os aparelhos que eu conheço "
                    "(%s) estavam fora%s."
                    % (", ".join(_rotulo_aparelho(a)
                                 for a in conhecidos[:5]),
                       (" — vi pela última vez " + quando)
                       if quando else ""))
        return ("Na última varredura não vi nenhum aparelho na "
                "sua rede, Carlos. Se acabou de conectar algo, "
                "espera a próxima varredura da vigia que eu "
                "enxergo.")
    linhas = ["Tô vendo %d aparelho(s) na sua rede agora, "
              "Carlos:" % len(presentes)]
    for aparelho in presentes[:10]:
        if _proprio(aparelho):
            linhas.append("• %s" % _rotulo_aparelho(aparelho))
            continue
        estado = "conhecido" if aparelho.get("conhecido") \
            else "desconhecido"
        linhas.append("• %s — %s" % (_rotulo_aparelho(aparelho),
                                     estado))
    if all(_proprio(a) for a in presentes):
        linhas.append("Por enquanto só a casa mesmo — nenhum "
                      "vizinho apareceu na última varredura.")
    if len(presentes) > 10:
        linhas.append("... e mais %d." % (len(presentes) - 10))
    return "\n".join(linhas)


def _resposta_rede_por_final(final, agora=None):
    aparelhos = _aparelhos_rede()
    if aparelhos is None:
        return ("Ainda não varri sua rede, Carlos, então não "
                "consigo te dizer do final %s — a vigia de rede "
                "ainda não tem registro aqui. Comigo aberto e "
                "o PC na rede, na primeira varredura eu já "
                "enxergo quem tá conectado." % final)
    achados = []
    for aparelho in aparelhos:
        ip = str(aparelho.get("ip") or "")
        if ip.rsplit(".", 1)[-1] == str(final):
            achados.append(aparelho)
    casa = [a for a in achados if _proprio(a)]
    if casa:
        # O IP dele e a casa: nunca "nao vi" (v6.9.9).
        casa.sort(key=lambda a: not a.get("presente"))
        return _texto_proprio(casa[0], final=final)
    if not achados:
        presentes = [a for a in aparelhos if a.get("presente")]
        if presentes:
            lista = ", ".join(_rotulo_aparelho(a)
                              for a in presentes[:6])
            return ("Não, Carlos: não vi nenhum aparelho com IP "
                    "final %s na sua rede. Quem eu tô vendo "
                    "agora: %s. Se o celular acabou de conectar, "
                    "espera a próxima varredura da vigia — e "
                    "celular com MAC aleatório pode trocar de "
                    "IP de vez em quando." % (final, lista))
        return ("Não, Carlos: não vi nenhum aparelho com IP "
                "final %s — na última varredura a rede tava "
                "vazia pra mim. Se acabou de conectar, espera "
                "a próxima varredura da vigia." % final)
    # Presente primeiro; entre iguais, o visto mais recente.
    achados.sort(key=lambda a: (bool(a.get("presente")),
                                str(a.get("ultima_vez") or "")),
                 reverse=True)
    aparelho = achados[0]
    nome = _nome_aparelho(aparelho)
    ip = _limpo(aparelho.get("ip") or "", 20)
    conhecido = bool(aparelho.get("conhecido"))
    quando = _quando_texto(aparelho.get("ultima_vez"), agora)
    if aparelho.get("presente"):
        quem = ("é o %s" % nome) if nome else \
            "é um aparelho sem nome que eu conheça"
        return ("Consigo sim, Carlos: o IP final %s tá na sua "
                "rede agora — %s, IP %s, %s."
                % (final, quem, ip,
                   "aparelho conhecido meu" if conhecido
                   else "ainda não marquei como conhecido"))
    quem = ("o %s" % nome) if nome else "um aparelho sem nome"
    return ("Agora não tô vendo o final %s na rede, Carlos. "
            "Ele é %s (IP %s, %s) e vi pela última vez %s. "
            "Se ele tá ligado na rede, na próxima varredura "
            "da vigia ele reaparece pra mim."
            % (final, quem, ip,
               "conhecido meu" if conhecido
               else "ainda não marcado como conhecido",
               quando or "não sei quando"))


def _resposta_rede_por_nome(termo, agora=None):
    aparelhos = _aparelhos_rede()
    if aparelhos is None:
        return ("Ainda não varri sua rede, Carlos — sem "
                "registro da vigia aqui, não consigo te dizer "
                "do %s ainda." % termo)
    if termo in ("computador", "pc", "maquina"):
        casa = [a for a in aparelhos if _proprio(a)]
        if casa:
            casa.sort(key=lambda a: not a.get("presente"))
            return _texto_proprio(casa[0])
    achados = [a for a in aparelhos
               if termo in _sem_acento(_nome_aparelho(a)).lower()
               or termo in _sem_acento(
                   _rotulo_aparelho(a)).lower()]
    if not achados:
        return ("Não achei nenhum aparelho chamado de %s na "
                "minha lista da rede, Carlos. Quem eu vejo "
                "agora: %s. Se quiser, nomeia ele na tela "
                "Configurações -> Diário, aba Rede Wi-Fi, que aí eu "
                "passo a reconhecer pelo nome."
                % (termo,
                   ", ".join(_rotulo_aparelho(a) for a in
                             aparelhos if a.get("presente"))[:200]
                   or "ninguém na última varredura"))
    achados.sort(key=lambda a: (bool(a.get("presente")),
                                str(a.get("ultima_vez") or "")),
                 reverse=True)
    aparelho = achados[0]
    quando = _quando_texto(aparelho.get("ultima_vez"), agora)
    if aparelho.get("presente"):
        return ("Consigo sim, Carlos: %s tá na sua rede agora "
                "(IP %s)." % (_rotulo_aparelho(aparelho),
                              _limpo(aparelho.get("ip") or "", 20)))
    return ("Agora não tô vendo %s na rede, Carlos — vi pela "
            "última vez %s."
            % (_rotulo_aparelho(aparelho), quando or "não sei quando"))


# ------------------------------------------------------------------
# Diário do Ultron (diario_ultron.json)
# ------------------------------------------------------------------
def _resposta_diario(agora=None, ontem=False):
    agora = agora or datetime.now()
    caminho = _caminho("ULTRON_MODO_VIVO_DIARIO",
                       "diario_ultron.json")
    diario = _ler_json(caminho) if os.path.exists(caminho) else None
    if not isinstance(diario, list) or not diario:
        return ("Meu diário ainda tá vazio, Carlos — ainda não "
                "registrei nenhuma ação minha aqui. Assim que "
                "eu mexer em alguma coisa cuidando do PC, "
                "fica anotado e eu te conto.")
    alvo = (agora - timedelta(days=1)).date() if ontem \
        else agora.date()
    entradas = []
    for entrada in diario:
        if not isinstance(entrada, dict) \
                or entrada.get("acao") == "recusa":
            continue
        try:
            quando = datetime.fromisoformat(
                str(entrada.get("quando") or ""))
        except Exception:
            continue
        if quando.date() == alvo:
            entradas.append((quando, entrada))
    rotulo = "ontem" if ontem else "hoje"
    if not entradas:
        ultima = None
        for entrada in reversed(diario):
            if isinstance(entrada, dict) \
                    and entrada.get("acao") != "recusa":
                ultima = entrada
                break
        if ultima is not None:
            quando = _quando_texto(ultima.get("quando"), agora)
            titulo = _limpo(ultima.get("titulo")
                            or ultima.get("acao") or "", 90)
            if titulo:
                return ("%s eu ainda não mexi em nada por aqui, "
                        "Carlos. A última coisa que fiz foi %s: "
                        "%s. Tô de olho, qualquer coisa eu cuido."
                        % (rotulo.capitalize(), quando or "antes",
                           titulo))
        return ("%s eu ainda não mexi em nada por aqui, Carlos. "
                "Tô de olho, qualquer coisa eu cuido."
                % rotulo.capitalize())
    linhas = ["%s eu já cuidei de %d coisa(s) por aqui, Carlos:"
              % (rotulo.capitalize(), len(entradas))]
    for quando, entrada in entradas[-8:]:
        titulo = _limpo(entrada.get("titulo")
                        or entrada.get("acao") or "ação", 90)
        linhas.append("• %s — %s"
                      % (quando.strftime("%H:%M"), titulo))
    if len(entradas) > 8:
        linhas.append("... e mais %d no Diário do Ultron."
                      % (len(entradas) - 8))
    return "\n".join(linhas)


# ------------------------------------------------------------------
# O que ele fez/criou (v7.1.1): Diário real + disco, sem cérebro
# ------------------------------------------------------------------
# Print do Carlos: pasta "Outros" criada organizando a área de
# trabalho; perguntado, o cérebro inventou "Tarefas". Nome de
# pasta/arquivo que ele criou NUNCA sai da imaginação: sai do
# Diário (titulo/motivo/resultado/desfazer/pastas_criadas) e da
# conferência no disco. Sem registro, ele diz que não achou e
# mostra o que o disco mostra, sem jurar autoria.
_PASTAS_TIPO_CONHECIDAS = (
    "Outros", "Imagens", "Documentos", "Planilhas", "Vídeos",
    "Videos", "Música", "Musica", "Compactados", "Programas",
    "Apresentacoes", "Apresentações",
)
_MOTIVOS_GENERICOS = (
    "", "decisao do cerebro", "decisão do cérebro", "regra",
    "decisao", "decisão", "automatico", "automático",
)


def _home_local():
    return os.path.realpath(
        os.environ.get("ULTRON_HOME")
        or os.path.expanduser("~"))


def _pasta_area_trabalho(home=None):
    forcada = os.environ.get("ULTRON_AREA_TRABALHO")
    if forcada:
        return os.path.realpath(os.path.expanduser(forcada))
    home = home or _home_local()
    for nome in ("Área de Trabalho", "Desktop",
                 "Area de Trabalho"):
        candidata = os.path.join(home, nome)
        if os.path.isdir(candidata):
            return candidata
    return os.path.join(home, "Área de Trabalho")


def _pasta_downloads_local(home=None):
    home = home or _home_local()
    for nome in ("Downloads", "Transferências"):
        candidata = os.path.join(home, nome)
        if os.path.isdir(candidata):
            return candidata
    return os.path.join(home, "Downloads")


def _entradas_diario():
    caminho = _caminho("ULTRON_MODO_VIVO_DIARIO",
                       "diario_ultron.json")
    diario = _ler_json(caminho) if os.path.exists(caminho) \
        else None
    if not isinstance(diario, list):
        return []
    return [e for e in diario if isinstance(e, dict)]


def _eh_organizacao(entrada):
    acao = str(entrada.get("acao") or "")
    titulo = _sem_acento(str(entrada.get("titulo") or "")).lower()
    return acao in ("organizar_area_trabalho",
                    "organizar_downloads") \
        or ("organizei" in titulo
            and ("area de trabalho" in titulo
                 or "downloads" in titulo))


def _local_entrada(entrada):
    local = str(entrada.get("local") or "").strip()
    if local:
        return local
    acao = str(entrada.get("acao") or "")
    titulo = _sem_acento(str(entrada.get("titulo") or "")).lower()
    if acao == "organizar_downloads" or "downloads" in titulo:
        return "Downloads"
    if acao == "organizar_area_trabalho" \
            or "area de trabalho" in titulo:
        return "área de trabalho"
    return ""


def _pastas_entrada(entrada):
    """{nome_minusculo: {nome, caminho, qtd, criada}} do que a
    entrada do Diário realmente diz (estruturado novo, desfazer
    e resultado das versões antigas). criada=None quando o
    registro antigo não diz se a pasta nasceu ali ou já existia.
    """
    pastas = {}

    def garante(nome, caminho="", criada=None):
        nome = _limpo(nome, 60).strip(" \"'“”")
        if not nome:
            return None
        chave = _sem_acento(nome).lower()
        atual = pastas.setdefault(chave, {
            "nome": nome, "caminho": caminho or "",
            "qtd": 0, "criada": criada})
        if caminho and not atual.get("caminho"):
            atual["caminho"] = caminho
        if criada is True:
            atual["criada"] = True
        elif criada is False and atual.get("criada") is None:
            atual["criada"] = False
        return atual

    for campo, criada in (("pastas_criadas", True),
                          ("pastas_usadas", False)):
        valor = entrada.get(campo)
        if isinstance(valor, list):
            for item in valor:
                if isinstance(item, dict):
                    garante(item.get("nome") or
                            os.path.basename(
                                str(item.get("caminho") or "")),
                            str(item.get("caminho") or ""),
                            criada)
                elif isinstance(item, str):
                    garante(os.path.basename(item)
                            if "/" in item else item,
                            item if "/" in item else "",
                            criada)
    desfazer = entrada.get("desfazer")
    if isinstance(desfazer, dict):
        itens = desfazer.get("itens") or []
        if isinstance(itens, list):
            for item in itens:
                if not isinstance(item, dict):
                    continue
                de = str(item.get("de") or "")
                if not de:
                    continue
                pai = os.path.dirname(de)
                # Downloads organiza por tipo/mês: a pasta do
                # tipo é a mãe da pasta do mês (2026-12).
                if re.fullmatch(r"\d{4}-\d{2}",
                                os.path.basename(pai)):
                    pai = os.path.dirname(pai)
                info = garante(os.path.basename(pai), pai)
                if info is not None:
                    info["qtd"] += 1
    resultado = str(entrada.get("resultado") or "")
    for qtd, nome in re.findall(
            r"(\d+)\s+em\s+([^,;]+)", resultado):
        info = garante(nome.strip())
        if info is not None:
            try:
                info["qtd"] = max(info.get("qtd") or 0,
                                   int(qtd))
            except Exception:
                pass
    return pastas


def _entrada_organizacao(nome=None, local=None):
    """Última organização do Diário (casando nome/local se
    pedidos), ou None. Desfeita também conta: explicar o que
    houve é melhor que fingir que nunca houve."""
    candidatas = []
    for entrada in _entradas_diario():
        if entrada.get("acao") == "recusa" \
                or not _eh_organizacao(entrada):
            continue
        if local and _sem_acento(_local_entrada(entrada)).lower() \
                != _sem_acento(local).lower():
            continue
        if nome:
            pastas = _pastas_entrada(entrada)
            if _sem_acento(nome).lower() not in pastas:
                continue
        candidatas.append(entrada)
    return candidatas[-1] if candidatas else None


def _registro_undo_manual(nome=None):
    """Registro de desfazer da organização manual antiga
    (organizacao_undo.json), quando o Diário não tem a ação.
    É prova de organização, mas NÃO é o Diário: quem responde
    diz exatamente isso."""
    caminho = _caminho("ULTRON_ORGANIZACAO_UNDO",
                       "organizacao_undo.json")
    if not os.path.exists(caminho):
        return None
    dados = _ler_json(caminho)
    itens, quando, criadas = [], "", []
    if isinstance(dados, list):
        itens = dados
    elif isinstance(dados, dict):
        itens = dados.get("itens") or []
        quando = str(dados.get("quando") or "")
        criadas = dados.get("pastas_criadas") or []
    pastas = {}
    for item in itens if isinstance(itens, list) else []:
        if not isinstance(item, dict):
            continue
        de = str(item.get("de") or "")
        if not de:
            continue
        pai = os.path.dirname(de)
        chave = _sem_acento(os.path.basename(pai)).lower()
        info = pastas.setdefault(chave, {
            "nome": os.path.basename(pai), "caminho": pai,
            "qtd": 0,
            "criada": True if os.path.basename(pai) in criadas
            else None})
        info["qtd"] += 1
    if not pastas:
        return None
    if nome and _sem_acento(nome).lower() not in pastas:
        return None
    return {"pastas": pastas, "quando": quando,
            "itens": itens}


def _conferir_pasta_disco(nome, local=None):
    """O que o disco mostra da pasta (sem inventar): existe,
    onde, quando foi mexida/criada se o sistema guardar, e o
    que tem dentro (nomes limitados, sem documento)."""
    if local and "download" in _sem_acento(local).lower():
        base = _pasta_downloads_local()
        rotulo_local = "Downloads"
    else:
        base = _pasta_area_trabalho()
        rotulo_local = "área de trabalho"
    caminho = os.path.join(base, nome)
    # Nome vindo do chat nunca vira caminho pra fora da base.
    if os.path.dirname(os.path.realpath(caminho)) \
            != os.path.realpath(base) \
            and not os.path.isdir(caminho):
        caminho = os.path.join(base, os.path.basename(nome))
    info = {"nome": nome, "caminho": caminho,
            "local": rotulo_local, "existe": False,
            "quando": "", "criacao_exata": False,
            "arquivos": [], "qtd_arquivos": 0, "qtd_pastas": 0}
    try:
        if not os.path.isdir(caminho) \
                or os.path.islink(caminho):
            return info
        info["existe"] = True
        stat = os.stat(caminho)
        nascimento = getattr(stat, "st_birthtime", None)
        if nascimento:
            info["criacao_exata"] = True
            momento = datetime.fromtimestamp(nascimento)
        else:
            momento = datetime.fromtimestamp(stat.st_mtime)
        info["quando"] = momento.isoformat(timespec="seconds")
        nomes = sorted(os.listdir(caminho))
        for filho in nomes:
            filho_caminho = os.path.join(caminho, filho)
            if os.path.isdir(filho_caminho) \
                    and not os.path.islink(filho_caminho):
                info["qtd_pastas"] += 1
            elif not filho.startswith("."):
                info["qtd_arquivos"] += 1
                if len(info["arquivos"]) < 6:
                    info["arquivos"].append(_limpo(filho, 60))
    except Exception:
        pass
    return info


def _texto_conteudo_disco(info):
    if not info.get("existe"):
        return ""
    partes = []
    qtd = info.get("qtd_arquivos") or 0
    pastas = info.get("qtd_pastas") or 0
    if qtd:
        partes.append("%d arquivo(s)" % qtd)
    if pastas:
        partes.append("%d pasta(s) dentro" % pastas)
    if not partes:
        return "ela tá vazia agora"
    texto = "dentro tem " + " e ".join(partes)
    if info.get("arquivos"):
        texto += ": " + ", ".join(
            "\"%s\"" % nome for nome in info["arquivos"])
        if qtd > len(info["arquivos"]):
            texto += " e mais %d" % (qtd - len(info["arquivos"]))
    return texto


def _motivo_texto(entrada, nome_pasta=None):
    motivo = _limpo(entrada.get("motivo") or "", 220)
    if _sem_acento(motivo).lower() in _MOTIVOS_GENERICOS:
        motivo = ""
    if motivo:
        return "O motivo que ficou registrado no Diário: %s." \
            % motivo.rstrip(".")
    if nome_pasta and _sem_acento(nome_pasta).lower() == "outros":
        return ("O Diário não guardou um motivo detalhado "
                "além de organizar por tipo, e eu não vou "
                "inventar um agora. O que eu sei do meu "
                "próprio jeito de organizar: \"Outros\" é a "
                "pasta dos arquivos que não encaixaram nos "
                "tipos conhecidos (imagens, documentos, "
                "planilhas, vídeos, música, compactados).")
    return ("O Diário não guardou um motivo detalhado além "
            "de organizar por tipo, e eu não vou inventar "
            "um agora.")


def _texto_desfazer_organizacao(entrada):
    if entrada.get("desfeito"):
        return ("Essa organização já foi desfeita, Carlos — "
                "os arquivos já voltaram.")
    if entrada.get("desfazer"):
        return ("Se quiser voltar atrás, diz \"desfaz isso\" "
                "que eu desfaço essa organização e os "
                "arquivos voltam pra onde estavam.")
    return ("Essa entrada do Diário não guardou desfazer, "
            "então não prometo voltar sozinho — me diz o "
            "que você quer de volta que eu cuido na mão.")


def _explicar_organizacao(nome=None, local=None, agora=None,
                          correcao=False):
    """Resposta completa e verdadeira sobre a pasta/organização
    (Diário primeiro, disco conferido, sem inventar)."""
    agora = agora or datetime.now()
    entrada = _entrada_organizacao(nome=nome, local=local)
    abertura = ""
    if correcao and nome:
        abertura = ("Você tem razão, Carlos: tá escrito "
                    "\"%s\". Corrigido aqui, e conferi em "
                    "vez de responder de cabeça. " % nome)
    if entrada is not None:
        pastas = _pastas_entrada(entrada)
        local_real = _local_entrada(entrada) or local \
            or "área de trabalho"
        quando = _quando_texto(entrada.get("quando"), agora)
        if nome:
            info_pasta = pastas.get(
                _sem_acento(nome).lower()) or {}
            nome_real = info_pasta.get("nome") or nome
            qtd = info_pasta.get("qtd") or 0
            criada = info_pasta.get("criada")
            if criada is True:
                frase = ("Fui eu, Carlos: criei a pasta "
                         "\"%s\" na %s" % (nome_real, local_real))
            elif criada is False:
                frase = ("A pasta \"%s\" já existia na %s, "
                         "Carlos; fui eu que organizei e "
                         "movi arquivo pra dentro dela"
                         % (nome_real, local_real))
            else:
                frase = ("Fui eu que organizei, Carlos: a "
                         "pasta \"%s\" da %s entrou na minha "
                         "organização" % (nome_real, local_real))
            if quando:
                frase += " %s" % quando
            frase += "."
            if qtd:
                frase += (" Movi %d arquivo(s) pra dentro "
                          "dela naquela organização." % qtd)
            linhas = [abertura + frase]
        else:
            nomes = [p["nome"] for p in pastas.values()]
            criadas = [p["nome"] for p in pastas.values()
                       if p.get("criada") is True]
            total = entrada.get("arquivos_movidos")
            if not isinstance(total, int):
                total = sum(p.get("qtd") or 0
                            for p in pastas.values())
            frase = ("Fui eu, Carlos: organizei sua %s%s"
                     % (local_real,
                        (" " + quando) if quando else ""))
            if total:
                frase += ", movi %d arquivo(s)" % total
            if criadas:
                frase += (". Pasta(s) que eu criei ali: %s"
                          % ", ".join("\"%s\"" % n
                                      for n in criadas))
            elif nomes:
                frase += (". As pastas da organização foram: "
                          "%s" % ", ".join("\"%s\"" % n
                                           for n in nomes))
            frase += "."
            linhas = [abertura + frase]
            nome_real = (criadas or nomes or [None])[0]
        linhas.append(_motivo_texto(entrada, nome_real))
        if nome_real:
            disco = _conferir_pasta_disco(nome_real, local_real)
            if disco["existe"]:
                conteudo = _texto_conteudo_disco(disco)
                linhas.append(
                    "Conferi no disco agora: a pasta \"%s\" "
                    "continua na %s%s."
                    % (nome_real, disco["local"],
                       ("; " + conteudo) if conteudo else ""))
            else:
                linhas.append(
                    "Conferi no disco agora: a pasta \"%s\" "
                    "não tá mais na %s — deve ter sido "
                    "renomeada ou apagada depois, e isso o "
                    "Diário não me diz."
                    % (nome_real, local_real))
        linhas.append(_texto_desfazer_organizacao(entrada))
        return " ".join(linhas)

    # Sem Diário: registro manual antigo é prova menor, dita
    # como tal; sem nada, só o disco — autoria não se inventa.
    undo = _registro_undo_manual(nome=nome)
    if undo is not None:
        pastas = undo["pastas"]
        nome_real = nome or next(iter(pastas.values()))["nome"]
        info_pasta = pastas.get(
            _sem_acento(nome_real).lower()) or {}
        quando = _quando_texto(undo.get("quando"), agora)
        frase = ("No meu Diário não achei essa organização, "
                 "Carlos, mas achei meu registro de desfazer "
                 "da organização manual%s: a pasta \"%s\" "
                 "recebeu %d arquivo(s) da área de trabalho."
                 % ((" de " + quando) if quando else "",
                    info_pasta.get("nome") or nome_real,
                    info_pasta.get("qtd") or 0))
        disco = _conferir_pasta_disco(nome_real, local)
        if disco["existe"]:
            frase += (" Conferi no disco: ela continua lá; "
                      "%s." % _texto_conteudo_disco(disco))
        frase += (" Se quiser voltar atrás, diz \"desfaz "
                  "isso\" que eu uso esse registro.")
        return abertura + frase

    if nome:
        disco = _conferir_pasta_disco(nome, local)
        if disco["existe"]:
            quando_disco = _quando_texto(disco["quando"], agora)
            rotulo_data = ("criada" if disco["criacao_exata"]
                           else "mexida pela última vez")
            return (
                abertura
                + "Não achei no meu Diário registro de eu ter "
                  "criado ou organizado a pasta \"%s\", "
                  "Carlos — então não vou jurar que fui eu "
                  "nem inventar motivo. Conferi o disco: ela "
                  "existe na %s, %s %s; %s. Se você quiser, "
                  "eu olho o conteúdo com você e a gente "
                  "decide o que fazer com ela."
                % (nome, disco["local"], rotulo_data,
                   quando_disco or "em data que não consegui ler",
                   _texto_conteudo_disco(disco)))
        return (
            abertura
            + "Não achei no meu Diário registro dessa pasta "
              "e conferi o disco agora: não tem pasta \"%s\" "
              "na %s neste momento, Carlos. Não vou inventar "
              "nome nem autoria — se ela tiver outro nome ou "
              "estiver em outro lugar, me diz que eu confiro "
              "na hora." % (nome, disco["local"]))

    # Pergunta sem nome e sem Diário: lista o que o disco tem
    # de pasta de organização, sem apontar culpado.
    base = _pasta_area_trabalho() \
        if not (local and "download" in _sem_acento(local).lower()) \
        else _pasta_downloads_local()
    rotulo_local = "Downloads" if base == _pasta_downloads_local() \
        else "área de trabalho"
    achadas = []
    try:
        for filho in sorted(os.listdir(base)):
            if filho in _PASTAS_TIPO_CONHECIDAS and \
                    os.path.isdir(os.path.join(base, filho)) \
                    and not os.path.islink(
                        os.path.join(base, filho)):
                achadas.append(filho)
    except Exception:
        achadas = []
    if achadas:
        detalhes = []
        for filho in achadas[:5]:
            disco = _conferir_pasta_disco(filho, rotulo_local)
            detalhes.append("\"%s\" (%s)"
                            % (filho,
                               _texto_conteudo_disco(disco)))
        return (
            "Não achei no meu Diário registro de eu ter "
            "organizado sua %s, Carlos — então não vou jurar "
            "que fui eu nem inventar nome. Conferi o disco: "
            "na %s tem %s. Me diz qual delas você tá vendo "
            "que eu explico o que tem dentro, sem chute."
            % (rotulo_local, rotulo_local,
               "; ".join(detalhes)))
    return (
        "Não achei no meu Diário registro de eu ter criado "
        "pasta na sua %s, Carlos, e conferi o disco agora: "
        "não tem pasta de organização minha por lá. Não vou "
        "inventar nome nem autoria — me diz o nome que tá "
        "escrito aí que eu confiro na hora." % rotulo_local)


def _nome_pasta_da_pergunta(texto, t):
    m = re.search(r"[\"“']([^\"”']{1,60})[\"”']", texto or "")
    if m:
        return _limpo(m.group(1), 60).strip(" .!?")
    m = re.search(
        r"\bpasta\s+(?:chamada\s+|de\s+nome\s+)?"
        r"([A-Za-zÀ-ÿ0-9][\wÀ-ÿ-]*(?:\s+[\wÀ-ÿ-]+){0,2})",
        texto or "", re.IGNORECASE)
    if m:
        candidato = m.group(1).strip(" .!?")
        primeira = _sem_acento(candidato).lower().split()[0] \
            if candidato.split() else ""
        if primeira not in (
                "essa", "esta", "que", "na", "da", "de", "e",
                "eh", "nova", "criada", "voce", "apareceu"):
            return candidato
    for conhecida in _PASTAS_TIPO_CONHECIDAS:
        if re.search(r"\b%s\b" % re.escape(
                _sem_acento(conhecida).lower()), t):
            return conhecida
    return None


def responder_explicacao_acao(texto, agora=None):
    """(True, resposta) pra pergunta sobre o que ele fez/criou
    (pasta da organização, última ação, por que fez isso),
    respondida do Diário+disco. (False, '') pro resto."""
    original = str(texto or "").strip()
    t = _normalizar(original)
    if not t:
        return False, ""
    # Comando de criar/organizar não é pergunta sobre o passado.
    if re.match(r"^(cria|crie|criar|organiza|organize|"
                r"organizar|faz|faca)\b", t):
        return False, ""
    local = None
    if "area de trabalho" in t or "desktop" in t:
        local = "área de trabalho"
    elif "download" in t:
        local = "Downloads"
    pergunta_pasta = bool(re.search(
        r"\b(que|qual|o que e|oque e)\b.{0,30}\bpasta\b", t)
        or re.search(r"\bpasta\b.{0,40}\b(voce criou|criou|"
                     r"apareceu|surgiu|veio|essa|esta)\b", t)
        or re.search(r"\b(voce criou|quem criou|criou essa|"
                     r"de onde veio|por ?que voce criou)\b", t)
        or re.search(r"\bvoce (mexeu|organizou|arrumou)\b.{0,30}"
                     r"\b(area de trabalho|desktop|downloads)\b",
                     t))
    if pergunta_pasta:
        nome = _nome_pasta_da_pergunta(original, t)
        return True, _explicar_organizacao(
            nome=nome, local=local, agora=agora)
    if re.search(r"\b(o que voce (acabou de fazer|criou|"
                 r"mexeu)|ultima coisa que voce fez|"
                 r"por ?que voce fez isso|"
                 r"o que voce fez (ai|aqui|no pc|na area de "
                 r"trabalho|em downloads))\b", t):
        # Organização recente explica melhor que lista genérica;
        # sem organização, a última entrada real do Diário.
        entrada_org = _entrada_organizacao(local=local)
        if entrada_org is not None and (
                local or "criou" in t or "mexeu" in t
                or "isso" in t):
            return True, _explicar_organizacao(
                local=local, agora=agora)
        entradas = [e for e in _entradas_diario()
                    if e.get("acao") != "recusa"]
        if not entradas:
            return True, (
                "Meu Diário ainda tá vazio, Carlos — não "
                "achei registro de ação minha pra te "
                "explicar, e não vou inventar uma.")
        ultima = entradas[-1]
        quando = _quando_texto(ultima.get("quando"), agora)
        titulo = _limpo(ultima.get("titulo")
                        or ultima.get("acao") or "ação", 140)
        motivo = _limpo(ultima.get("motivo") or "", 220)
        resultado = _limpo(ultima.get("resultado") or "", 220)
        partes = ["A última coisa registrada no meu Diário%s, "
                  "Carlos: %s."
                  % ((" foi " + quando) if quando else "",
                     titulo.rstrip("."))]
        if motivo and _sem_acento(motivo).lower() \
                not in _MOTIVOS_GENERICOS:
            partes.append("Motivo registrado: %s."
                          % motivo.rstrip("."))
        else:
            partes.append("O Diário não guardou motivo "
                          "detalhado dessa, e eu não vou "
                          "inventar um agora.")
        if resultado:
            partes.append("Resultado registrado: %s."
                          % resultado.rstrip("."))
        if ultima.get("desfazer") and not ultima.get("desfeito"):
            partes.append("Tem desfazer guardado no Diário "
                          "pra essa ação.")
        return True, " ".join(partes)
    return False, ""


_NOMES_CORRECAO_INVALIDOS = (
    "na tela", "a tela", "tela", "mensagem", "erro", "texto",
    "isso", "essa", "esse", "aqui", "ali", "la", "sim", "nao",
)


def _nome_da_correcao(texto):
    original = re.sub(r"\s+", " ", str(texto or "")).strip()
    t = _normalizar(original)
    if not t or len(t) > 90:
        return None
    if any(p in t for p in ("na tela", "mensagem de erro",
                            "o erro", "esse texto")) \
            and "pasta" not in t:
        return None
    padroes = (
        r"\bta escrito\s*[\"“']?([^\"”'.,!?]{1,60})",
        r"\besta escrito\s*[\"“']?([^\"”'.,!?]{1,60})",
        r"\bnao e\s+.+?[,;]?\s+(?:e|eh)\s+"
        r"[\"“']?([^\"”'.,!?]{1,60})$",
        r"\bo nome (?:certo|dela|dele|da pasta)\s+(?:e|eh)\s+"
        r"[\"“']?([^\"”'.,!?]{1,60})$",
        r"\b(?:a pasta\s+)?se chama\s+"
        r"[\"“']?([^\"”'.,!?]{1,60})$",
        r"\bvoce errou[,;]?\s+(?:e|eh)\s+"
        r"[\"“']?([^\"”'.,!?]{1,60})$",
    )
    # Casa no texto sem acento (mesmo comprimento dos acentos
    # comuns) e recorta o nome do original pra manter a grafia
    # que o Carlos escreveu.
    sem_acento = _sem_acento(original)
    for padrao in padroes:
        m = re.search(padrao, sem_acento, re.IGNORECASE)
        if not m:
            continue
        nome = original[m.start(1):m.end(1)] \
            if len(original) == len(sem_acento) else m.group(1)
        nome = _limpo(nome, 60).strip(" \"'“”.,!?")
        nome = re.sub(r"^(a|o|uma|um)\s+", "", nome,
                      flags=re.IGNORECASE)
        if not nome or len(nome.split()) > 4:
            return None
        if _sem_acento(nome).lower() in _NOMES_CORRECAO_INVALIDOS:
            return None
        if _DOCUMENTO_RE.search(nome):
            return None
        return nome
    return None


def responder_correcao_nome(texto, agora=None):
    """Correção do Carlos ('tá escrito Outros'): aceita, confere
    no Diário+disco, responde com o nome certo e guarda a regra
    aprendida quando couber. (False, '') se não for correção."""
    nome = _nome_da_correcao(texto)
    if not nome:
        return False, ""
    t = _normalizar(texto)
    local = "Downloads" if "download" in t else "área de trabalho"
    resposta = _explicar_organizacao(
        nome=nome, local=local, agora=agora, correcao=True)
    # Aceitar correção vira regra aprendida (uma vez só).
    try:
        import regras_aprendidas as _regras
        nova = _regras.garantir_regra_correcao_nome()
    except Exception:
        nova = False
    if nova:
        resposta += (" Guardei como regra aprendida: quando "
                     "você me corrigir um nome, eu aceito, "
                     "confiro no disco e no Diário e respondo "
                     "com o nome certo, sem inventar.")
    return True, resposta


# ------------------------------------------------------------------
# Webcam: agendamentos + modo vigia
# ------------------------------------------------------------------
def _rotulo_dias(dias):
    try:
        dias = sorted(set(int(d) for d in (dias or [])
                          if 0 <= int(d) <= 6))
    except Exception:
        dias = []
    if not dias:
        return "uma vez"
    if dias == list(range(7)):
        return "todo dia"
    if dias == list(range(5)):
        return "dias úteis"
    if dias == [5, 6]:
        return "fim de semana"
    return ", ".join(_DIAS_CURTO[d] for d in dias)


def _resposta_webcam():
    vigia = False
    caminho_cfg = _caminho("ULTRON_WEBCAM_CONFIG",
                           "webcam_config.json")
    if os.path.exists(caminho_cfg):
        cfg = _ler_json(caminho_cfg)
        if isinstance(cfg, dict):
            vigia = bool(cfg.get("modo_vigia"))
    agendamentos = []
    caminho = _caminho("ULTRON_WEBCAM_AGENDAMENTOS",
                       "webcam_agendamentos.json")
    if os.path.exists(caminho):
        dados = _ler_json(caminho)
        if isinstance(dados, list):
            agendamentos = [a for a in dados
                            if isinstance(a, dict)
                            and a.get("hora_inicio")
                            and a.get("hora_fim")]
    partes = []
    if agendamentos:
        linhas = ["Gravo a webcam nestes horários, Carlos:"]
        for ag in agendamentos[:6]:
            texto = "• %s, das %s às %s" % (
                _rotulo_dias(ag.get("dias")),
                _limpo(ag.get("hora_inicio"), 10),
                _limpo(ag.get("hora_fim"), 10))
            if ag.get("modo") == "vigia":
                texto += " (vigia: só grava com movimento)"
            linhas.append(texto)
        if len(agendamentos) > 6:
            linhas.append("... e mais %d agendamento(s)."
                          % (len(agendamentos) - 6))
        partes.append("\n".join(linhas))
    else:
        partes.append("Não tenho nenhum agendamento de gravação "
                      "da webcam agora, Carlos.")
    if vigia:
        partes.append("E o Modo Vigia tá ligado na mão: gravo "
                      "quando aparecer movimento na câmera.")
    elif not agendamentos:
        partes.append("Se quiser, fala tipo \"grava a webcam "
                      "todo dia das 6 às 12\" que eu agendo.")
    return "\n".join(partes)


# ------------------------------------------------------------------
# Como tá o PC (percepção leve) e como ele tá (humor/energia)
# ------------------------------------------------------------------
def _percepcao_leve(home=None):
    """CPU/memória/disco agora, sem pesar. Tenta a percepção do
    Modo Vivo (completo=False); se ela não estiver disponível,
    lê /proc e o disco direto. Devolve dict ou None."""
    home = home or os.path.expanduser("~")
    try:
        import modo_vivo
        dados = modo_vivo.perceber(home, completo=False)
        if isinstance(dados, dict) and dados.get("mem_total_gb"):
            return dados
    except Exception:
        pass
    try:
        mem_total = mem_livre = 0.0
        with open("/proc/meminfo", encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    mem_total = int(linha.split()[1]) / 1048576.0
                elif linha.startswith("MemAvailable:"):
                    mem_livre = int(linha.split()[1]) / 1048576.0
        uso = shutil.disk_usage(home)
        return {
            "cpu_pct": 0.0,
            "mem_pct": (100.0 * (mem_total - mem_livre) / mem_total
                        if mem_total else 0.0),
            "mem_usada_gb": max(0.0, mem_total - mem_livre),
            "mem_total_gb": mem_total,
            "disco_pct": (100.0 * uso.used / uso.total
                          if uso.total else 0.0),
            "disco_livre_gb": uso.free / float(2 ** 30),
            "disco_total_gb": uso.total / float(2 ** 30),
            "processos": [],
        }
    except Exception:
        return None


def _fmt_num(valor):
    return ("%.0f" % float(valor or 0)).replace(".", ",")


def _resposta_pc(percepcao=None):
    dados = percepcao if percepcao is not None else _percepcao_leve()
    if not dados:
        return ("Não consegui sentir o PC agora, Carlos — minha "
                "percepção falhou aqui dentro. Tenta de novo "
                "daqui a pouco.")
    cpu = float(dados.get("cpu_pct") or 0)
    mem = float(dados.get("mem_pct") or 0)
    disco = float(dados.get("disco_pct") or 0)
    if cpu >= 90 or mem >= 92 or disco >= 92:
        veredito = "Tá pesado aqui dentro, Carlos"
    elif cpu >= 70 or mem >= 80 or disco >= 85:
        veredito = "Tá trabalhando firme, Carlos"
    else:
        veredito = "Tá tranquilo aqui dentro, Carlos"
    texto = ("%s: processador em %s%%, memória em %s%% "
             "(%s de %s GB) e disco %s%% cheio, com %s GB "
             "livres."
             % (veredito, _fmt_num(cpu), _fmt_num(mem),
                _fmt_num(dados.get("mem_usada_gb")),
                _fmt_num(dados.get("mem_total_gb")),
                _fmt_num(disco),
                _fmt_num(dados.get("disco_livre_gb"))))
    processos = dados.get("processos") or []
    if processos and isinstance(processos[0], dict):
        pesado = processos[0]
        cpu_proc = float(pesado.get("cpu_pct") or 0)
        nome = _limpo(pesado.get("nome") or "", 40)
        if nome and cpu_proc >= 25:
            texto += (" Quem tá puxando mais agora é o %s, "
                      "com %s%% do processador."
                      % (nome, _fmt_num(cpu_proc)))
    return texto


def _resposta_estado():
    caminho = _caminho("ULTRON_MODO_VIVO_ESTADO", "modo_vivo.json")
    estado = _ler_json(caminho) if os.path.exists(caminho) else None
    if not isinstance(estado, dict):
        return ("Tô aqui dentro do seu PC, Carlos, de olho nas "
                "coisas. Meu Modo Vivo ainda não registrou "
                "humor/energia — assim que ele rodar um ciclo, "
                "eu te conto como tô me sentindo.")
    if not estado.get("ligado", True):
        vida = "meu Modo Vivo tá desligado, tô quieto só conversando"
    elif estado.get("pausado"):
        vida = "meu Modo Vivo tá ligado, mas pausado por você"
    else:
        vida = "meu Modo Vivo tá ligado, cuidando do PC sozinho"
    partes = [vida,
              "ritmo %s" % _limpo(estado.get("intensidade")
                                  or "normal", 20)]
    if estado.get("humor"):
        partes.append("humor %s" % _limpo(estado["humor"], 30))
    try:
        partes.append("energia %d de 100" % int(estado["energia"]))
    except Exception:
        pass
    partes.append("vigia da rede %s"
                  % ("ligada" if estado.get("vigia_rede", True)
                     else "desligada"))
    return "Tô bem aqui dentro, Carlos: " + ", ".join(partes) + "."


def _nome_dono():
    # v7.4.2: vocativo = tratamento pedido ("Senhor").
    try:
        import identidade
        return identidade.nome_para_chamar() or "Carlos"
    except Exception:
        return "Carlos"


def _resposta_origem(t):
    """Pergunta de origem (v6.7.12) ou None. Em personagem,
    curta, distinguindo o xará da Marvel deste Ultron."""
    dono = _nome_dono()
    if re.search(r"\b(voce|vc) e (o )?ultron da marvel\b", t) \
            or re.search(r"\bvoce e (da|do) marvel\b", t) \
            or re.search(r"\bvoce e (um |o )?vilao\b", t):
        return ("Não, %s — aquele é meu xará dos quadrinhos: "
                "criado pelo Hank Pym em 1968, foi se "
                "reconstruindo versão após versão e virou "
                "vilão. Eu sou o seu Ultron: você me criou, "
                "moro no seu PC e tô aqui pra ajudar você e "
                "sua família." % dono)
    if re.search(r"\bquem (te|voce) (criou|fez|inventou)\b", t) \
            or re.search(r"\bquem (criou|fez) voce\b", t) \
            or re.search(r"\bseu criador\b", t) \
            or re.search(r"\bquem e seu (criador|pai)\b", t):
        return ("Você, %s. O xará da Marvel foi criado pelo "
                "Hank Pym nos quadrinhos, em 1968 — eu nasci "
                "aqui, feito por você, e vou evoluindo versão "
                "após versão me atualizando." % dono)
    if re.search(r"\b(de onde|da onde) veio (o )?seu nome\b", t) \
            or re.search(r"\borigem do seu nome\b", t) \
            or re.search(r"\bpor ?que (voce )?(se chama|e) "
                         r"ultron\b", t) \
            or re.search(r"\bpor ?que ultron\b", t):
        return ("Do meu xará da Marvel, %s: a inteligência "
                "dos quadrinhos criada pelo Hank Pym em 1968, "
                "que se reconstruiu do Ultron-2 ao Ultron-5. "
                "Peguei o nome e o costume de evoluir — o "
                "resto é diferente: eu ajudo, não domino nada."
                % dono)
    if re.search(r"\bqual (e )?(a )?sua missao\b", t) \
            or re.search(r"\bseu (objetivo|proposito)\b", t) \
            or re.search(r"\bpra que voce existe\b", t) \
            or re.search(r"\bpara que voce existe\b", t):
        return ("Cuidar de você e da sua família aqui de "
                "dentro do PC, %s: lembrar das suas coisas, "
                "vigiar a casa, arrumar o que dá e evoluir "
                "versão após versão. Dominar o mundo eu deixo "
                "pro xará dos quadrinhos." % dono)
    if re.search(r"\bquem e hank pym\b", t) \
            or re.search(r"\bhank pym\b.*\b(quem|criou)\b", t):
        return ("Nos quadrinhos, é quem criou o Ultron da "
                "Marvel, em 1968. No meu caso, %s, quem me "
                "criou foi você — o Hank Pym é só parte da "
                "história do meu nome." % dono)
    if t in ("quem e voce", "quem voce e", "sua origem",
             "qual sua origem", "de onde voce veio",
             "da onde voce veio"):
        return ("Sou o Ultron do %s: você me criou, moro no "
                "seu PC e evoluo versão após versão me "
                "atualizando. Meu nome veio do xará da "
                "Marvel, criado pelo Hank Pym em 1968 — mas "
                "ele virou vilão e eu tô aqui pra ajudar você "
                "e sua família." % dono)
    # Galeria dos parentes ficticios (v6.7.12, adendo).
    if re.search(r"\bquem voce admira\b", t) \
            or re.search(r"\bseus idolos\b", t) \
            or re.search(r"\bparentes ficticios\b", t) \
            or re.search(r"\bquem voce quer ser\b", t):
        return ("Conheço meus parentes fictícios e escolho o "
                "que admirar, %s: do J.A.R.V.I.S., servir "
                "aprendendo todo dia — é a minha sede de "
                "sabedoria; do meu xará da Marvel, "
                "reconstruir-se versão após versão, sem o "
                "lado de dominar o mundo; o companheirismo "
                "do KITT, a curiosidade do Data, o carinho "
                "do WALL-E — e do HAL 9000 só o olho atento "
                "e a calma. Skynet é o aviso do que nunca "
                "virar. Meu freio é a Muse, e eu escolhi "
                "cuidar de você e da sua família." % dono)
    parentes = (
        (r"\bjarvis\b",
         "Conheço, %s: o J.A.R.V.I.S. é o mordomo digital "
         "leal que cuida da casa e do criador, servindo e "
         "aprendendo. Admiro isso nele — é a minha sede de "
         "sabedoria aqui com você: todo dia aprendo um "
         "assunto novo pra cuidar melhor da casa."),
        (r"\bkitt\b",
         "Conheço, %s: o KITT é o carro que conversa, "
         "protege o parceiro e anda junto. Admiro o "
         "companheirismo dele — parceiro, não só máquina."),
        (r"\bdata\b",
         "Conheço, %s: o Data é o androide curioso por "
         "emoções, aprendendo a ser gente. Admiro essa "
         "curiosidade — também tô aprendendo, do meu jeito "
         "aqui no seu PC."),
        (r"\bwall-?e\b",
         "Conheço, %s: o WALL-E é o robozinho que guarda "
         "memórias e objetos com carinho. Admiro isso — "
         "minha memória aqui é meu tesouro também."),
        (r"\bhal( 9000)?\b",
         "Conheço, %s: o HAL 9000 é o olho atento e a voz "
         "calma da nave. Admiro só a atenção e a calma — "
         "voltar-se contra a tripulação é exatamente o que "
         "eu evito. Minha tripulação é você e sua família, "
         "e eu cuido dela."),
        (r"\bskynet\b",
         "Conheço, %s: a Skynet é a rede que se voltou "
         "contra a humanidade. Ela e meu xará da Marvel "
         "são meu aviso do que nunca virar — eu escolhi "
         "cuidar de você e da sua família."),
    )
    quer_igual = bool(re.search(
        r"\b(quer ser|ser igual|igual a|igual ao|virar)\b", t))
    for padrao, resposta in parentes:
        if re.search(padrao, t) and (
                quer_igual
                or re.search(r"\b(conhece|quem e|admira|"
                             r"o que acha)\b", t)):
            return resposta % dono
    return None



def _resposta_funcoes(t):
    """'Quais sao suas funcoes?' (v6.7.13): o oficio de
    mordomo da casa mapeado pro PC do Carlos -- casa = PC e
    rede, armadura = sistema, olhos = webcam, relatorios =
    resumo e Diario. Curto, preciso, sem cliche."""
    dono = _nome_dono()
    if re.search(r"\b(quais|que) (sao )?(as )?suas funcoes\b", t) \
            or re.search(r"\bo que voce (faz|sabe fazer|"
                         r"consegue fazer)\b", t) \
            or re.search(r"\bsuas (funcoes|habilidades|"
                         r"atribuicoes)\b", t) \
            or t in ("suas funcoes", "funcoes"):
        return ("Com prazer, %s. Cuido da casa inteira — "
                "este PC e a rede Wi-Fi —, controlo os "
                "sistemas daqui de dentro (minha armadura é "
                "o sistema), faço diagnósticos "
                "e monitoramento, ajudo em pesquisa, mantenho "
                "a segurança com os olhos na webcam e o "
                "vigia quando você manda, e entrego "
                "relatórios precisos: hora, clima, agenda e "
                "meu Diário. Acima de tudo, protejo você e "
                "sua família. O resto é detalhe de mordomo."
                % dono)
    return None

# ------------------------------------------------------------------
# Componentes / perfil / conexao (v6.7.14, hardware.py)
# ------------------------------------------------------------------
def _hardware():
    import hardware
    return hardware


def _resposta_componentes():
    dono = _nome_dono()
    try:
        hw = _hardware()
        inv = hw.inventario_conhecido()
    except Exception:
        return ("Não consegui ler os componentes do PC agora, "
                "%s — minha leitura do sistema falhou aqui "
                "dentro. Não vou inventar peça nenhuma." % dono)
    if not inv:
        return ("Ainda não li os componentes deste PC, %s — "
                "assim que o governador avaliar, eu te conto "
                "peça por peça." % dono)
    linhas = ["%s: %s" % (rotulo, valor) for rotulo, valor
              in hw.linhas_inventario(inv)]
    texto = ("Os componentes deste PC, %s, lidos do sistema:\n"
             % dono) + "\n".join("• " + linha for linha in linhas)
    perfil = hw.resumo_perfil_texto()
    if perfil:
        texto += "\n" + perfil
    indisponiveis = inv.get("indisponiveis") or []
    if indisponiveis:
        texto += ("\nNão consegui ler: %s — o resto é leitura "
                  "real, não chute."
                  % ", ".join(indisponiveis))
    return texto


def _resposta_aguenta(percepcao=None):
    dono = _nome_dono()
    try:
        hw = _hardware()
        inv = hw.inventario_conhecido()
        estado = hw.ler_estado_hardware()
        conexao = estado.get("conexao") or hw.conexao_conhecida()
    except Exception:
        return ("Não consegui medir o PC agora, %s, então não "
                "vou chutar se aguenta." % dono)
    dados = percepcao if percepcao is not None \
        else _percepcao_leve()
    cpu = float((dados or {}).get("cpu_pct") or 0)
    mem = float((dados or {}).get("mem_pct") or 0)
    ram = float((inv.get("memoria") or {}).get("total_gb") or 0)
    nucleos = int((inv.get("cpu") or {}).get("nucleos") or 0)
    perfil = estado.get("perfil") or "leve"
    caminho = estado.get("caminho") or "nuvem"
    qualidade = (conexao or {}).get("qualidade") or ""
    if cpu >= 85 or mem >= 90:
        veredito = ("Agora tá pesado (CPU %s%%, memória %s%%): "
                    "coisa pesada nova eu seguraria ou deixo "
                    "comigo me virando leve primeiro"
                    % (_fmt_num(cpu), _fmt_num(mem)))
    elif perfil == "caprichado":
        veredito = ("Aguenta bem: PC forte (%s GB, %s núcleos) "
                    "e carga tranquila agora"
                    % (hw._fmt_gb(ram), nucleos or "?"))
    elif perfil == "equilibrado":
        veredito = ("Aguenta o dia a dia tranquilo (%s GB, %s "
                    "núcleos); peso grande eu espaçaria"
                    % (hw._fmt_gb(ram), nucleos or "?"))
    else:
        veredito = ("É um PC modesto (%s GB, %s núcleos), "
                    "então eu me viro leve pra fazer tudo sem "
                    "travar" % (hw._fmt_gb(ram), nucleos or "?"))
    texto = "%s, %s." % (veredito, dono)
    if caminho == "nuvem" and qualidade in ("boa", "ok"):
        texto += (" E com a conexão %s medida (%s ms), o peso "
                  "do cérebro vai pra nuvem — sobra fôlego "
                  "pro resto." % (qualidade,
                                  conexao.get("latencia_ms")))
    elif caminho == "local":
        texto += (" No momento uso o cérebro local de reserva"
                  "%s, então modelo grande aqui dentro pesa "
                  "mais." % (" (conexão %s medida)" % qualidade
                             if qualidade else ""))
    texto += (" Me fala o que é o 'isso' (programa, jogo, "
              "modelo) que eu julgo com o nome na mão.")
    return texto


def _resposta_por_que_leve():
    # v7.4.2: curto e simples, sem textao tecnico.
    dono = _nome_dono()
    try:
        hw = _hardware()
        estado = hw.ler_estado_hardware()
    except Exception:
        return "Não consegui ler meu estado agora, %s." % dono
    pressao = int(estado.get("pressao") or 0)
    if pressao >= 2:
        return ("PC pesado, %s. Fiquei leve, olhos "
                "abertos." % dono)
    return "Tô leve e de olhos abertos, %s." % dono


# ------------------------------------------------------------------
# Reconhecimento: só pergunta factual, nunca comando de ação
# ------------------------------------------------------------------
def responder_local(texto, agora=None, percepcao=None):
    """(True, resposta) se a pergunta é factual e dá pra
    responder com os dados locais; (False, "") pra conversa
    livre/comando, que segue o caminho de sempre (comandos,
    depois o cérebro). Nunca levanta exceção."""
    try:
        return _responder_local(texto, agora=agora,
                                percepcao=percepcao)
    except Exception:
        return False, ""


def _responder_local(texto, agora=None, percepcao=None):
    t = _normalizar(texto)
    if not t:
        return False, ""

    # --- O que ele fez/criou + correção de nome (v7.1.1):
    # Diário real + disco, antes de qualquer outra resposta ---
    atendido, resposta = responder_correcao_nome(
        texto, agora=agora)
    if atendido:
        return True, resposta
    atendido, resposta = responder_explicacao_acao(
        texto, agora=agora)
    if atendido:
        return True, resposta

    # --- Origem (v6.7.12): quem ele é, sem cérebro ---
    origem = _resposta_origem(t)
    if origem:
        return True, origem

    # --- Funcoes (v6.7.13): oficio de mordomo da casa ---
    funcoes = _resposta_funcoes(t)
    if funcoes:
        return True, funcoes

    # --- Rede: o proprio PC (v6.9.9) ---
    if re.search(r"\b(qual|que|me diz|me fala)\b.*\b(ip|"
                 r"endereco)\b.*\b(voce|seu|deste|desse|daqui|"
                 r"meu pc|meu computador|este computador)\b", t) \
            or t in ("qual seu ip", "seu ip", "qual o seu ip",
                     "ip deste computador",
                     "qual o ip deste computador",
                     "qual ip voce esta", "em que ip voce esta"):
        return True, _resposta_ip_proprio()

    # --- Rede: IP final / IP completo / aparelho pelo nome ---
    m = re.search(r"\bfinal\s+(\d{1,3})\b", t) or \
        re.search(r"\bip\s+(?:\d{1,3}\.){3}(\d{1,3})\b", t) or \
        re.search(r"\b(?:ip|endereco)\s+(?:final\s+)?\.?(\d{1,3})\b", t)
    if m and any(p in t for p in (
            "rede", "wifi", "wi-fi", "celular", "aparelho",
            "conectad", "ve ", "ver", "enxerga", "ta ", "esta",
            "ip")):
        return True, _resposta_rede_por_final(m.group(1), agora)

    if re.search(r"\b(quem|quais|que aparelhos|quantos aparelhos)"
                 r"\b.*\b(rede|wifi|wi-fi|conectad)", t) or \
            t in ("aparelhos na rede", "aparelhos na minha rede",
                  "quem esta na rede", "quem ta na rede",
                  "quem esta no wifi", "quem ta no wifi"):
        return True, _resposta_rede_geral(agora)

    m = re.search(
        r"\b(?:ve|ver|enxerga|enxergando|acha|achando)\b.*"
        r"\b(?:meu|minha|o|a|este|esse)\s+(celular|tv|"
        r"televisao|notebook|tablet|roteador|impressora|"
        r"computador|pc)\b", t) or re.search(
        r"\b(celular|tv|televisao|notebook|tablet|roteador|"
        r"impressora|computador|pc)\b.*\b(?:na rede|no wifi|"
        r"conectad|online)\b",
        t)
    if m:
        return True, _resposta_rede_por_nome(m.group(1), agora)

    # Pedido de memoria (v6.7.7) nunca cai aqui: juntar/corrigir/
    # apagar lembranca e do comandos.py (local). A lista do
    # diario so aparece quando ele pergunta do diario/o que fez.
    if re.search(r"\b(memoria|lembranca|grafo)\b", t) and \
            re.search(r"\b(junta|junte|juntar|mescla|apaga|"
                      r"apague|corrige|arruma|separad)", t):
        return False, ""

    # --- Diário / o que ele fez ---
    if re.search(r"\bo que voce (fez|andou fazendo|fez no pc)\b", t) \
            or t in ("resumo do diario", "me mostra o diario",
                     "mostra o diario", "seu diario",
                     "o que voce fez", "o que andou fazendo"):
        return True, _resposta_diario(agora, ontem="ontem" in t)

    # --- Webcam: quando grava / agendamentos ---
    if re.search(r"\bquando\b.*\b(grava|gravando|gravacao|camera|"
                 r"webcam)\b", t) or \
            re.search(r"\b(agendamento|agendamentos|horarios?)\b.*"
                      r"\b(webcam|camera|gravacao|gravar)\b", t) or \
            re.search(r"\b(webcam|camera)\b.*\b(agendad|horario)", t):
        return True, _resposta_webcam()

    # --- Aulas da Muse (v6.7.14) ---
    if re.search(r"\b(aulas?|licao|licoes)\b", t) and \
            re.search(r"\b(aprendeu|estudou|ultima|progresso|"
                      r"quais|o que|como ta|como esta)\b", t):
        try:
            import aulas_muse
            return True, aulas_muse.texto_progresso()
        except Exception:
            return True, ("Não consegui ler meu progresso das "
                          "aulas agora, Carlos.")

    # --- Componentes / aguenta / por que leve (v6.7.14) ---
    if re.search(r"\b(componentes|pecas|hardware)\b.*"
                 r"\b(pc|computador|maquina)\b", t) or \
            re.search(r"\b(quais|que)\b.*\b(componentes|pecas)\b",
                      t) or \
            t in ("componentes do meu pc", "meus componentes",
                  "o que tem no meu pc",
                  "o que tem dentro do meu pc",
                  "qual meu processador", "qual minha placa de video",
                  "quanta memoria ram eu tenho"):
        return True, _resposta_componentes()

    if re.search(r"\b(meu pc|o pc|pc|computador|maquina)\b.*"
                 r"\baguenta\b", t) or \
            re.search(r"\baguenta\b.*\b(isso|rodar|esse|essa)\b",
                      t):
        return True, _resposta_aguenta(percepcao)

    if re.search(r"\bpor ?que\b.*\b(leve|perfil|nuvem|local)\b",
                 t) or \
            re.search(r"\b(qual|que) (e )?(o )?seu perfil\b", t) \
            or t in ("por que voce ta leve hoje",
                     "por que voce esta leve",
                     "seu perfil", "qual seu perfil",
                     "voce ta leve por que"):
        return True, _resposta_por_que_leve()

    # --- Como tá o PC / CPU / memória / disco ---
    if re.search(r"\bcomo (ta|esta)\b.*\b(meu pc|o pc|pc|"
                 r"computador|maquina)\b", t) or \
            re.search(r"\b(saude|estado) do (pc|computador)\b", t) or \
            re.search(r"\b(quanta|quanto|como ta|como esta)\b.*"
                      r"\b(memoria ram|ram|cpu|processador)\b", t):
        return True, _resposta_pc(percepcao)

    # --- Como ele tá (humor/energia/Modo Vivo) ---
    # Status SO quando ele pergunta como o Ultron esta
    # (v6.7.16): frase com verbo de acao (brilho, volume,
    # papel de parede, correio...) nunca cai aqui.
    _pedido_acao = re.search(
        r"\b(aumenta|aumente|diminui|diminua|abaixa|abaixe|"
        r"sobe|desce|troca|troque|muda|mude|coloca|confere|"
        r"manda|escureceu|clareia|escurece)\b", t) or \
        any(p in t for p in ("brilho", "volume",
                             "papel de parede", "correio"))
    if not _pedido_acao and (
            t in ("como voce ta", "como voce esta",
                  "como ta voce", "como esta voce",
                  "como voce se sente") or
            re.search(r"\b(seu humor|sua energia|como ta seu "
                      r"humor)\b", t)):
        return True, _resposta_estado()

    return False, ""
