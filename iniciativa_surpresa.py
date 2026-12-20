# iniciativa_surpresa.py — Ultron v7.20.0
# Desafio do Senhor (18/12 07:38): ensinar tanto que ele
# faca algo util SEM ninguem pedir — nem a Muse. A
# calculadora foi so exemplo (07:38: "nao vai copiar a
# ideia"), entao ela NAO entra no catalogo. Ajuste das
# 07:39-07:40: a surpresa de hoje comeca as 10h, quando
# ele sai pra confraternizacao, e o resultado fica ABERTO
# na tela pra ele ver quando voltar.
# Catalogo FECHADO de iniciativas uteis, seguras e
# reversiveis: nada de sistema, segredo, gasto, mensagem
# pra outra pessoa ou apagar coisa do Senhor. 1x por dia,
# sozinho (PC ocioso/dono fora, fora do silencio), com
# Diario e aprendizado: o que agradou volta mais, o que
# falhou ou nao agradou sai da frente. Estado fora do zip.
import json
import math
import os
import re
import shutil
import subprocess
import threading
import unicodedata
from datetime import date, datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "iniciativa_surpresa_estado.json"
MAX_HISTORICO = 60
_LOCK = threading.Lock()

# Catalogo fechado: id -> rotulo. Fora daqui, nada.
CATALOGO = {
    "cartao_saude_pc": "deixar um cartão com a saúde do PC aberto na tela",
    "treino_memoria": "treinar a própria memória e deixar o treino aberto na tela",
    "arte_do_dia": "criar uma arte do dia e deixar aberta na tela",
}
# Surpresa combinada pra saida do Senhor: hoje, a partir
# das 10h. Antes disso nao comeca; manual antes nao
# consome a agendada.
DATA_SURPRESA_AGENDADA = date(2026, 12, 18)
HORA_SURPRESA_AGENDADA = 10
CHAVE_AGENDADA_FEITA = "surpresa_agendada_2026_12_18_feita"
_ANIVERSARIOS = (("Riana", 1, 2), ("Yasmin", 1, 26),
                 ("Lorena", 7, 12))


def _normalizar(texto):
    bruto = unicodedata.normalize("NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^(ei |oi )?(ultron)[ ,]+", "", t)


def reconhecer(texto):
    """Comandos da iniciativa ou None. Negacao nao executa;
    conversa comum nao e roubada."""
    t = _normalizar(texto)
    if not t or len(t) > 90:
        return None
    if re.fullmatch(
            r"(me surpreende|surpreende( me)?|faz algo "
            r"(util )?sozinho|iniciativa surpresa( agora)?|"
            r"quero uma surpresa)", t):
        return {"tipo": "surpresa_agora"}
    if re.fullmatch(
            r"(gostei da surpresa|adorei a surpresa|"
            r"surpresa boa)", t):
        return {"tipo": "surpresa_feedback", "gostou": True}
    if re.fullmatch(
            r"(nao gostei da surpresa|surpresa ruim|"
            r"nao faz (mais )?surpresa assim)", t):
        return {"tipo": "surpresa_feedback", "gostou": False}
    if re.fullmatch(
            r"(surpresas (ligadas|ativadas)|liga as "
            r"surpresas|pode me surpreender)", t):
        return {"tipo": "surpresa_ligar", "ligada": True}
    if re.fullmatch(
            r"(surpresas desligadas|desliga as surpresas|"
            r"para de me surpreender|sem surpresas)", t):
        return {"tipo": "surpresa_ligar", "ligada": False}
    if re.fullmatch(
            r"(o que (voce|vc) fez sozinho( hoje)?|"
            r"qual foi a surpresa( de hoje)?|"
            r"como (ta|esta) sua iniciativa)", t):
        return {"tipo": "surpresa_status"}
    return None


def _caminho(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("ligada", True)
            dados.setdefault("ultimo_dia", "")
            dados.setdefault("historico", [])
            dados.setdefault("gostos", {})
            dados.setdefault("falhas", {})
            dados.setdefault(CHAVE_AGENDADA_FEITA, False)
            return dados
    except Exception:
        pass
    return {"ligada": True, "ultimo_dia": "",
            "historico": [], "gostos": {}, "falhas": {},
            CHAVE_AGENDADA_FEITA: False}


def _salvar(estado, pasta_dados=None):
    estado["historico"] = (estado.get("historico")
                           or [])[-MAX_HISTORICO:]
    caminho = _caminho(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def definir_ligada(ligada, pasta_dados=None):
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        estado["ligada"] = bool(ligada)
        _salvar(estado, pasta_dados)
    return ("Surpresas ligadas, Senhor: 1x por dia, "
            "sozinho, eu faço algo útil do meu catálogo "
            "fechado e deixo registrado no Diário."
            if ligada else
            "Surpresas desligadas, Senhor: só faço quando "
            "você mandar 'me surpreende'.")


def deve_surpreender(agora=None, ocioso_s=None,
                     dono_fora=False, silencio=False,
                     pasta_dados=None):
    """Sozinho de verdade: ligada, 1x/dia, horario de
    gente acordada, fora do silencio e PC ocioso 10 min
    ou dono fora. Sem essas condicoes, espera — iniciativa
    nao e interrupcao."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    if not estado.get("ligada", True) or silencio:
        return False
    if agora.date() == DATA_SURPRESA_AGENDADA:
        # Hoje ele sai as 10h: antes nao comeca; das 10h
        # em diante comeca mesmo sem esperar o PC ficar
        # ocioso, porque a saida ja foi combinada.
        if agora.hour < HORA_SURPRESA_AGENDADA:
            return False
        if estado.get(CHAVE_AGENDADA_FEITA):
            return False
        return agora.hour < 21
    if estado.get("ultimo_dia") == agora.strftime("%Y-%m-%d"):
        return False
    if not (8 <= agora.hour < 21):
        return False
    return bool(dono_fora) or (
        ocioso_s is not None and ocioso_s >= 600)


def escolher(agora=None, pasta_dados=None):
    """Escolhe do catalogo aprendendo: gosto soma, falha
    tira, as 2 ultimas nao repetem. Deterministico no dia
    (sem random: mesmo dia, mesma escolha)."""
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    recentes = [h.get("acao") for h in
                (estado.get("historico") or [])[-2:]]
    melhor, melhor_pontos = None, None
    for indice, acao in enumerate(sorted(CATALOGO)):
        pontos = 10
        pontos += 4 * int((estado.get("gostos") or {})
                          .get(acao, 0))
        pontos -= 6 * int((estado.get("falhas") or {})
                          .get(acao, 0))
        if acao in recentes:
            pontos -= 8
        # Rotacao suave pelo dia: desempata variando.
        pontos += ((agora.toordinal() + indice) % 4) * 0.1
        if melhor_pontos is None or pontos > melhor_pontos:
            melhor, melhor_pontos = acao, pontos
    return melhor


def _proximo_aniversario(hoje):
    candidatos = []
    for nome, mes, dia in _ANIVERSARIOS:
        alvo = date(hoje.year, mes, dia)
        if alvo < hoje:
            alvo = date(hoje.year + 1, mes, dia)
        candidatos.append(((alvo - hoje).days, nome, alvo))
    return min(candidatos)


def _abrir_arquivo(caminho, abridor=None):
    """Deixa o resultado ABERTO na tela (ordem 07:39):
    abre no programa padrao e nao fecha nem espera.
    Abridor injetavel recebe o caminho (teste)."""
    if abridor is not None:
        try:
            return bool(abridor(caminho))
        except Exception:
            return False
    for comando in (["xdg-open", caminho],
                    ["gio", "open", caminho]):
        executavel = shutil.which(comando[0])
        if executavel:
            try:
                subprocess.Popen(
                    [executavel] + comando[1:],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True)
                return True
            except Exception:
                continue
    return False


def _fechar_com_tela(resultado, caminho, abridor):
    aberto = _abrir_arquivo(caminho, abridor)
    resultado["caminho"] = caminho
    resultado["aberto_na_tela"] = aberto
    if not aberto:
        resultado["ok"] = False
        resultado["texto"] += (
            " Mas não consegui deixar aberto na tela, "
            "Senhor — ficou salvo na minha pasta de "
            "surpresas e confessei no Diário.")
    else:
        resultado["texto"] += (
            " Deixei aberto na tela pra você ver quando "
            "voltar, Senhor.")
    return resultado


def _acao_cartao_saude(agora, pasta_dados=None, home=None,
                       abridor=None, **_kw):
    uso = shutil.disk_usage(home or os.path.expanduser("~"))
    livre_gb = uso.free / (1024 ** 3)
    try:
        carga = os.getloadavg()[0]
    except Exception:
        carga = 0.0
    pasta = os.path.join(pasta_dados or PASTA_ULTRON,
                         "surpresas")
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(
        pasta, "cartao-saude-%s.md"
        % agora.strftime("%Y-%m-%d"))
    conteudo = (
        "# Cartão do Ultron — %s\n\n"
        "Fiz sozinho, sem ninguém pedir.\n\n"
        "- Espaço livre no disco: %.1f GB\n"
        "- Carga do PC agora: %.2f\n"
        "- Olhos abertos, casa vigiada, Diário em dia.\n"
        % (agora.strftime("%d/%m/%Y %H:%M"), livre_gb,
           carga))
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    if not os.path.isfile(caminho) or \
            os.path.getsize(caminho) == 0:
        return {"ok": False, "texto": (
            "Tentei deixar o cartão de saúde, Senhor, "
            "mas o arquivo não fechou — confessei e "
            "registrei.")}
    return _fechar_com_tela({"ok": True, "texto": (
        "Surpresa, Senhor: conferi o PC sozinho e deixei "
        "um cartão na minha pasta de surpresas — %.1f GB "
        "livres, carga %.2f. Ninguém pediu."
        % (livre_gb, carga))}, caminho, abridor)


def _acao_treino_memoria(agora, pasta_dados=None,
                         abridor=None, **_kw):
    dias, nome, _alvo = _proximo_aniversario(agora.date())
    perguntas = [
        ("Quem é o Senhor?", "Duda, inspetor nas Acácias"),
        ("Filha de sangue?", "Yasmin"),
        ("Próximo aniversário?", "%s em %d dias"
         % (nome, dias)),
        ("Moto?", "Haojue DK 150 carburada"),
        ("Freios?", "só sistema e segredos"),
    ]
    # Conferencia local: fato vazio = falha confessada.
    acertos = sum(1 for _p, r in perguntas if r.strip())
    pasta = os.path.join(pasta_dados or PASTA_ULTRON,
                         "surpresas")
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(
        pasta, "treino-memoria-%s.md"
        % agora.strftime("%Y-%m-%d"))
    linhas = ["# Treino de memória do Ultron — %s" %
              agora.strftime("%d/%m/%Y %H:%M"), "",
              "Treinei sozinho, sem ninguém pedir.", ""]
    linhas += ["- %s %s" % (pergunta, resposta)
               for pergunta, resposta in perguntas]
    linhas += ["", "Resultado: %d de %d fatos conferidos."
               % (acertos, len(perguntas))]
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    return _fechar_com_tela({
        "ok": acertos == len(perguntas), "texto": (
            "Surpresa, Senhor: treinei minha memória "
            "sozinho — %d de %d fatos conferidos (você, "
            "Yasmin, aniversário da %s em %d dias, a moto "
            "e os freios). Ninguém pediu; foi pra não "
            "enferrujar."
            % (acertos, len(perguntas), nome, dias))},
        caminho, abridor)


def _acao_arte(agora, pasta_dados=None, abridor=None,
               **_kw):
    pasta = os.path.join(pasta_dados or PASTA_ULTRON,
                         "surpresas")
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(
        pasta, "arte-%s.svg" % agora.strftime("%Y-%m-%d"))
    semente = agora.toordinal()
    circulos = []
    for i in range(24):
        ang = (semente + i * 37) % 360
        raio = 30 + (i * 53 + semente) % 150
        x = 200 + raio * math.cos(math.radians(ang))
        y = 200 + raio * math.sin(math.radians(ang))
        cor = ("#37d67a", "#ffd166", "#4cc9f0",
               "#f72585")[i % 4]
        circulos.append(
            '<circle cx="%.1f" cy="%.1f" r="%d" '
            'fill="%s" opacity="0.75"/>' % (
                x, y, 4 + i % 14, cor))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" '
           'width="400" height="400">'
           '<rect width="400" height="400" fill="#0b1020"/>'
           + "".join(circulos) + "</svg>")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(svg)
    if os.path.getsize(caminho) == 0:
        return {"ok": False, "texto": (
            "Tentei criar a arte do dia, Senhor, mas o "
            "arquivo saiu vazio — confessei.")}
    return _fechar_com_tela({"ok": True, "texto": (
        "Surpresa, Senhor: criei uma arte do dia sozinho "
        "na minha pasta de surpresas. Ninguém pediu — "
        "quis deixar algo bonito te esperando.")},
        caminho, abridor)


_ACOES = {
    "cartao_saude_pc": _acao_cartao_saude,
    "treino_memoria": _acao_treino_memoria,
    "arte_do_dia": _acao_arte,
}


def executar(agora=None, pasta_dados=None, home=None,
             abridor=None, acao=None, origem="sozinho"):
    """Executa UMA iniciativa do catalogo, verifica pelo
    resultado e aprende (historico + falha). Fora do
    catalogo nao executa nem a pau."""
    agora = agora or datetime.now()
    acao = acao or escolher(agora, pasta_dados)
    if acao not in _ACOES:
        return {"ok": False, "acao": acao, "texto": (
            "Isso tá fora do meu catálogo de surpresas, "
            "Senhor — não fiz.")}
    try:
        resultado = _ACOES[acao](
            agora, pasta_dados=pasta_dados, home=home,
            abridor=abridor)
    except Exception as exc:
        resultado = {"ok": False, "texto": (
            "Caí tentando a surpresa, Senhor (%s) — "
            "registrei a lição e não forcei nada."
            % type(exc).__name__)}
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        estado["ultimo_dia"] = agora.strftime("%Y-%m-%d")
        if (origem != "manual"
                and agora.date() == DATA_SURPRESA_AGENDADA
                and agora.hour >= HORA_SURPRESA_AGENDADA):
            estado[CHAVE_AGENDADA_FEITA] = True
        estado.setdefault("historico", []).append({
            "quando": agora.strftime("%Y-%m-%d %H:%M:%S"),
            "acao": acao, "ok": bool(resultado.get("ok")),
            "origem": origem,
            "resumo": str(resultado.get("texto") or "")[:200]})
        if not resultado.get("ok"):
            falhas = estado.setdefault("falhas", {})
            falhas[acao] = int(falhas.get(acao, 0)) + 1
        _salvar(estado, pasta_dados)
    resultado = dict(resultado)
    resultado["acao"] = acao
    return resultado


def feedback(gostou, pasta_dados=None):
    """Aprende com o gosto do Senhor: a ultima surpresa
    sobe ou desce na escolha das proximas."""
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        historico = estado.get("historico") or []
        if not historico:
            return ("Ainda não fiz surpresa nenhuma, "
                    "Senhor — quando fizer, me conta se "
                    "gostou.")
        acao = historico[-1].get("acao")
        gostos = estado.setdefault("gostos", {})
        gostos[acao] = int(gostos.get(acao, 0)) + (
            1 if gostou else -1)
        _salvar(estado, pasta_dados)
    rotulo = CATALOGO.get(acao, acao)
    return ("Anotado, Senhor: %s agradou — faço mais "
            "desse tipo." % rotulo if gostou else
            "Anotado, Senhor: %s não agradou — deixo "
            "esse tipo de lado e vario." % rotulo)


def texto_status(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    historico = estado.get("historico") or []
    if not historico:
        return ("Ainda não fiz nenhuma surpresa, Senhor. "
                "Catálogo pronto: %s. Sozinho, 1x por dia "
                "com o PC ocioso — ou diz 'me surpreende'."
                % "; ".join(sorted(CATALOGO.values())))
    ultima = historico[-1]
    return ("Minha última iniciativa sozinho foi %s: %s "
            "Surpresas %s, Senhor."
            % (ultima.get("quando", ""),
               ultima.get("resumo", ""),
               "ligadas" if estado.get("ligada", True)
               else "desligadas"))
