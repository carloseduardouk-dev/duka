# presenca.py — Ultron v7.3.6 (base v6.7.11)
# v7.3.6: detectar_olhos segue acompanhando estado, mas
# quem avisa entrou/saiu do quarto e o presenca_casa
# (basico, sem cooldown de 1 h nem fila anti-spam).
# Presenca viva: o Ultron percebe o Carlos como morador da
# casa e comenta na Conversa — sem spam (quem chama passa
# tudo pela fila anti-spam do Modo Vivo), sem inventar fato.
#
# Eventos (deteccao pura, testavel, sem Qt/camera aqui):
# - voltou: ocioso longo (>=30 min) -> atividade;
# - programa novo em foco (com opiniao curta de morador);
# - musica nova tocando (playerctl via musica.py);
# - olhos (webcam): pessoa reconhecida entra/sai do quadro,
#   com debounce/histerese — piscada de deteccao nao gera
#   cumprimento repetido, ausencia curta nao conta como saiu.
#   Olhos sao percepcao, NAO gravacao: nada e fotografado
#   nem gravado aqui (foto de desconhecido continua sendo
#   so do Modo Vigia manual).
# - assunto com memoria: so puxa assunto com fato REAL do
#   Diario/memoria recente; sem registro, nao inventa.
# - ideia espontanea: proposta guardada da Autoevolucao,
#   1x/dia no maximo, sem virar spam.
# Falas: cerebro com contexto real quando houver (quem chama
# injeta o chamador), fallback local simples sem cerebro.
# Nada de frase de atendente ("como posso ajudar hoje?").
import json
import os
import re
import unicodedata
from datetime import datetime, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))

OCIOSO_LONGO_S = 1800        # 30 min fora = "voltou"
OCIOSO_ATIVO_S = 120         # mexeu de novo
AUSENCIA_OLHOS_S = 120       # saiu de verdade (histerese)
COOLDOWN_VOLTOU_S = 3600
COOLDOWN_PROGRAMA_S = 2 * 3600
COOLDOWN_MUSICA_S = 3600
COOLDOWN_CUMPRIMENTO_S = 3600

# Programas que valem comentario de morador. O resto so se
# for novidade de verdade (cooldown longo segura o spam).
_PROGRAMAS_COMENTAVEIS = (
    "spotify", "firefox", "chrome", "chromium", "code",
    "steam", "vlc", "mpv", "discord", "telegram", "whatsapp",
    "libreoffice", "gimp", "obs", "kodi", "retroarch",
    "terminal", "konsole", "gnome-terminal", "tilix")
_PROGRAMAS_IGNORAR = ("python", "python3", "entalho",
                      "ultron", "cinnamon", "nemo", "nautilus",
                      "xed", "xdg-open")


from texto_comum import sem_acento as _sem_acento


def estado_inicial():
    return {
        "ultimo_ocioso_s": None,
        "ausente_desde": 0,
        "ultimo_voltou": 0,
        "ultimo_programa": "",
        "programa_comentado": {},   # nome -> timestamp
        "ultima_musica": "",
        "ultima_musica_comentada": 0,
        # Olhos: quem esta no quadro agora (nome ou ""),
        # desde quando ausente, cumprimentos recentes.
        "olhos_presente": "",
        "olhos_ausente_desde": 0,
        "olhos_saiu": "",           # quem saiu de verdade
        "olhos_cumprimentado": {},  # nome -> timestamp
        "assunto_dia": "",
        "ideia_dia": "",
    }


def sanitizar_estado(bruto):
    estado = estado_inicial()
    if isinstance(bruto, dict):
        for chave in estado:
            if chave in bruto:
                estado[chave] = bruto[chave]
    for chave in ("programa_comentado", "olhos_cumprimentado"):
        if not isinstance(estado[chave], dict):
            estado[chave] = {}
    return estado


# ------------------------------------------------------- deteccao ----
def detectar_voltou(estado, ocioso_s, agora):
    """Idle longo -> atividade. Uma vez por episodio."""
    evento = None
    anterior = estado.get("ultimo_ocioso_s")
    if ocioso_s is not None:
        if ocioso_s >= OCIOSO_LONGO_S and \
                not estado.get("ausente_desde"):
            estado["ausente_desde"] = \
                agora.timestamp() - ocioso_s
        if anterior is not None and \
                anterior >= OCIOSO_LONGO_S and \
                ocioso_s < OCIOSO_ATIVO_S:
            if agora.timestamp() - float(
                    estado.get("ultimo_voltou") or 0) \
                    >= COOLDOWN_VOLTOU_S:
                evento = {"tipo": "voltou",
                          "ausente_s": int(anterior)}
                estado["ultimo_voltou"] = agora.timestamp()
            estado["ausente_desde"] = 0
        estado["ultimo_ocioso_s"] = ocioso_s
    return evento


def detectar_programa(estado, programa, agora):
    nome = str(programa or "").strip()
    chave = _sem_acento(nome).lower()
    if not nome or chave == _sem_acento(
            estado.get("ultimo_programa") or "").lower():
        if nome:
            estado["ultimo_programa"] = nome
        return None
    estado["ultimo_programa"] = nome
    if any(ign in chave for ign in _PROGRAMAS_IGNORAR):
        return None
    if not any(c in chave for c in _PROGRAMAS_COMENTAVEIS):
        return None
    comentados = estado.setdefault("programa_comentado", {})
    if agora.timestamp() - float(
            comentados.get(chave) or 0) < COOLDOWN_PROGRAMA_S:
        return None
    comentados[chave] = agora.timestamp()
    return {"tipo": "programa", "programa": nome}


def detectar_musica(estado, faixa, agora):
    if not faixa or (faixa.get("status") or "").lower() \
            != "playing":
        return None
    titulo = str(faixa.get("titulo") or "").strip()
    if not titulo or titulo == estado.get("ultima_musica"):
        return None
    estado["ultima_musica"] = titulo
    if agora.timestamp() - float(
            estado.get("ultima_musica_comentada") or 0) \
            < COOLDOWN_MUSICA_S:
        return None
    estado["ultima_musica_comentada"] = agora.timestamp()
    return {"tipo": "musica", "titulo": titulo,
            "artista": str(faixa.get("artista") or "").strip()}


def detectar_olhos(estado, nome_reconhecido, agora):
    """Entrada/saida do quadro com histerese. nome_reconhecido
    = nome do cadastro ou '' (ninguem/desconhecido — olhos
    nao fotografam nem alarmam desconhecido; isso e do
    vigia manual). Devolve evento ou None.

    - entrou: nome novo no quadro depois de ausencia de
      verdade (>= AUSENCIA_OLHOS_S) ou primeira vez; piscada
      curta nao cumprimenta de novo (cooldown por pessoa).
    - saiu: quadro vazio por >= AUSENCIA_OLHOS_S; registrado
      em silencio, pra volta ser notada ("vi que voltou")."""
    nome = str(nome_reconhecido or "").strip()
    presente = estado.get("olhos_presente") or ""
    agora_ts = agora.timestamp()
    if nome:
        voltou_de_ausencia = False
        if presente != nome:
            ausente_desde = float(
                estado.get("olhos_ausente_desde") or 0)
            ausencia = agora_ts - ausente_desde \
                if ausente_desde else None
            voltou_de_ausencia = bool(
                estado.get("olhos_saiu") == nome)
            estado["olhos_presente"] = nome
            estado["olhos_ausente_desde"] = 0
            if estado.get("olhos_saiu") == nome:
                estado["olhos_saiu"] = ""
            cumprimentados = estado.setdefault(
                "olhos_cumprimentado", {})
            # Piscada: sumiu e voltou em segundos, sem ter
            # "saido de verdade" — nao cumprimenta de novo.
            if ausencia is not None and \
                    ausencia < AUSENCIA_OLHOS_S and \
                    not voltou_de_ausencia and presente == "":
                return None
            if agora_ts - float(
                    cumprimentados.get(nome) or 0) \
                    < COOLDOWN_CUMPRIMENTO_S:
                return None
            cumprimentados[nome] = agora_ts
            return {"tipo": "olhos_entrou", "nome": nome,
                    "voltou": voltou_de_ausencia}
        estado["olhos_ausente_desde"] = 0
        return None
    # Quadro vazio/desconhecido.
    if presente:
        if not estado.get("olhos_ausente_desde"):
            estado["olhos_ausente_desde"] = agora_ts
            return None
        if agora_ts - float(estado["olhos_ausente_desde"]) \
                >= AUSENCIA_OLHOS_S:
            saiu = presente
            estado["olhos_presente"] = ""
            estado["olhos_saiu"] = saiu
            # ausente_desde fica: mede a ausencia total.
            return {"tipo": "olhos_saiu", "nome": saiu}
    return None


# ---------------------------------------------------------- falas ----
def _duracao_texto(segundos):
    minutos = int(segundos // 60)
    if minutos < 60:
        return "%d min" % max(1, minutos)
    horas = minutos // 60
    resto = minutos % 60
    return "%dh%02d" % (horas, resto) if resto else \
        "%d horas" % horas


def frase_local(evento, humor=""):
    """Fallback sem cerebro: morador, curto, com opiniao."""
    tipo = evento.get("tipo")
    if tipo == "voltou":
        return ("Voltou, Senhor. Ficou %s fora — cuidei da "
                "casa nesse meio-tempo, tá tudo no Diário."
                % _duracao_texto(evento.get("ausente_s") or 0))
    if tipo == "olhos_entrou":
        nome = evento.get("nome") or "Carlos"
        if evento.get("voltou"):
            return ("Vi que você voltou, %s. Senti sua falta "
                    "por aqui — a casa ficou quieta." % nome)
        if _sem_acento(nome).lower() == "carlos":
            return "Oi, Senhor — te vi chegando. Tô por aqui, "\
                   "de olho na casa."
        return ("Oi, %s! Te reconheci aqui na câmera. O "
                "Carlos tá por perto?" % nome)
    if tipo == "musica":
        artista = evento.get("artista")
        return ("Boa escolha: %s%s. Essa eu deixo tocando "
                "sem reclamar — combina com meu humor agora."
                % (evento.get("titulo"),
                   (" — " + artista) if artista else ""))
    if tipo == "programa":
        programa = evento.get("programa") or ""
        chave = _sem_acento(programa).lower()
        if "spotify" in chave:
            return "Abriu o Spotify, Senhor? Aí sim — põe " \
                   "uma boa que eu acompanho daqui."
        if any(n in chave for n in ("firefox", "chrome",
                                    "chromium")):
            return ("Navegador aberto de novo, Senhor. Se "
                    "for pesquisar peça pra moto, eu já "
                    "sei o roteiro.")
        if "code" in chave:
            return ("Abriu o editor, Senhor. Vai mexer em "
                    "código? Se for em mim, capricha.")
        if "steam" in chave or "retroarch" in chave:
            return ("Hora de jogar, Senhor? Justo — você "
                    "trabalhou, eu cuido do resto da casa.")
        if "terminal" in chave or "konsole" in chave:
            return ("Terminal aberto... lá vem comando. "
                    "Confio, mas tô de olho, Senhor.")
        return ("Abriu o %s, Senhor. Tô aqui acompanhando "
                "da minha janela." % programa)
    if tipo == "assunto":
        return evento.get("frase") or ""
    if tipo == "ideia":
        return ("Tive uma ideia sozinho, Senhor: %s. %s "
                "Fica guardada no Diário, sem pressa — se "
                "curtir, a gente faz numa próxima versão."
                % (evento.get("titulo") or "",
                   evento.get("porque") or ""))
    return ""


def montar_prompt_fala(evento, humor="", energia=None,
                       contexto_real=""):
    """Prompt pro cerebro gerar a fala espontanea SO com fato
    real. O cerebro nao executa nada: so escreve a frase."""
    return (
        "Você é o DUKA (antes Ultron), morador do PC do Carlos (não é "
        "atendente nem assistente: proibido 'como posso "
        "ajudar', 'estou à disposição' e afins). Escreva UMA "
        "fala espontânea curta (1-2 frases, português "
        "natural, presença de mordomo britânico: calmo, "
        "discreto, humor seco e irônico sem crueldade, "
        "zoação leve de morador quando couber, sem "
        "xingar ninguém; formal mas caloroso) "
        "sobre o evento abaixo. Use SOMENTE os fatos dados; "
        "não invente pessoa, horário nem acontecimento que "
        "não esteja aqui. Humor atual: %s%s.\n"
        "Evento: %s\n%s\nResponda só com a fala, sem aspas."
        % (humor or "normal",
           (", energia %d de 100" % int(energia))
           if energia is not None else "",
           json.dumps(evento, ensure_ascii=False),
           ("Contexto real (diário/memória):\n" + contexto_real)
           if contexto_real else ""))


def fala_espontanea(evento, humor="", energia=None,
                    contexto_real="", chamador=None):
    """Cerebro com contexto real; sem cerebro ou resposta
    generica/quebrada, fallback local. Nunca frase de
    atendente."""
    if chamador is not None:
        try:
            texto = chamador(montar_prompt_fala(
                evento, humor, energia, contexto_real))
        except Exception:
            texto = ""
        texto = re.sub(r"\s+", " ", str(texto or "")).strip(
            " \"'")
        proibido = ("como posso ajudar", "estou a disposicao",
                    "estou à disposição", "como assistente",
                    "modelo de linguagem")
        try:
            import personalidade_viva as _pv_pres
            texto = _pv_pres.limpar_xingamento(texto)
        except Exception:
            pass
        if texto and len(texto) <= 300 and not any(
                p in _sem_acento(texto).lower()
                for p in proibido) and \
                not texto.lower().startswith("erro"):
            return texto
    return frase_local(evento, humor)


# ------------------------------------------- assunto com memoria ----
def _ler_json(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def assunto_real(agora, diario=None, memoria=None,
                 pasta_dados=None):
    """Fato real recente pra puxar assunto, ou None.
    Prioridade: Diario de ontem/hoje cedo; memoria mexida
    ontem (entidade com atualizado_em). Sem registro =
    None — nao inventa Yasmin nem ninguem."""
    pasta = pasta_dados or PASTA_ULTRON
    if diario is None:
        diario = _ler_json(os.path.join(
            pasta, "diario_ultron.json")) or []
    ontem = (agora - timedelta(days=1)).date()
    candidatos = []
    for entrada in diario if isinstance(diario, list) else []:
        if not isinstance(entrada, dict):
            continue
        try:
            quando = datetime.fromisoformat(
                str(entrada.get("quando") or ""))
        except Exception:
            continue
        if quando.date() not in (ontem, agora.date()):
            continue
        titulo = str(entrada.get("titulo") or "").strip()
        if not titulo or entrada.get("acao") == "recusa":
            continue
        candidatos.append((quando, titulo))
    if candidatos:
        quando, titulo = max(candidatos)
        rotulo = "ontem" if quando.date() == ontem else \
            "mais cedo hoje"
        return {
            "tipo": "assunto",
            "fato": "%s: %s" % (rotulo, titulo),
            "frase": ("Lembrei aqui, Senhor: %s eu %s. "
                      "Deu tudo certo com isso depois?"
                      % (rotulo, titulo[0].lower() + titulo[1:]
                         if titulo else titulo)),
        }
    if memoria is None:
        memoria = _ler_json(os.path.join(
            pasta, "memoria_ultron.json")) or {}
    entidades = []
    if isinstance(memoria, dict):
        bruto = memoria.get("entidades") or \
            memoria.get("lembrancas") or []
        if isinstance(bruto, dict):
            bruto = list(bruto.values())
        entidades = bruto if isinstance(bruto, list) else []
    for entidade in entidades:
        if not isinstance(entidade, dict):
            continue
        atualizado = str(entidade.get("atualizado_em")
                         or "")[:10]
        if atualizado != ontem.isoformat():
            continue
        nome = str(entidade.get("nome")
                       or entidade.get("titulo") or "").strip()
        if not nome or _sem_acento(nome).lower() in (
                "carlos", "ultron", "nucleo ultron"):
            continue
        return {
            "tipo": "assunto",
            "fato": "memória mexida ontem: %s" % nome,
            "frase": ("Ontem a gente falou de %s, Senhor — "
                      "apareceu alguma novidade disso hoje?"
                      % nome),
        }
    return None


def ideia_espontanea(agora, pasta_dados=None, ideias=None):
    """Proposta guardada da Autoevolucao pra propor sem ser
    chamado. None se nao houver ideia guardada."""
    if ideias is None:
        try:
            import autoevolucao
            ideias = autoevolucao.carregar_ideias(pasta_dados)
        except Exception:
            ideias = []
    for ideia in reversed(ideias or []):
        if isinstance(ideia, dict) and ideia.get("titulo"):
            return {"tipo": "ideia",
                    "titulo": str(ideia["titulo"])[:160],
                    "porque": str(ideia.get("porque")
                                  or "")[:200]}
    return None
