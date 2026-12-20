# autorreflexao.py — Ultron v7.21.7 (mesclado da
# frente v7.21.6, Senhor 18/12 08:53: "faz uma
# auto reflexão sobre tudo e aprenda juntos e
# mexer em tudo no pc").
# Ele reve o que esta REGISTRADO (Diario de hoje,
# erros na fila da Muse, aulas dela, regras e o
# mapa do PC), conclui honesto em 4 partes sem
# inventar fato, manda o resumo sanitizado (so
# contagens) pra fila de avisos da Muse aprender
# junto, e guarda a licao que ela ensina de volta.
# Mapa do PC e so leitura: pasta oculta/segredo
# nem abre pra contar, conteudo de arquivo nunca
# e lido. Mexer continua pelas maos/autonomia,
# freio so sistema e segredos.
import json
import os
import re
import shutil
import threading
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "autorreflexao_estado.json"
_LOCK = threading.Lock()


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", t).strip(" .!?")
    return re.sub(r"^(ei |oi )?(ultron)[ ,]+", "", t)


def reconhecer(frase):
    """Pedido de autorreflexao/mapa ou None. Conversa
    comum ("o que tem no quarto?") nao e roubada."""
    t = _norm(frase)
    if not t:
        return None
    negado = bool(re.search(
        r"\b(nao|nunca|nem)\b", t))
    eh_reflexao = bool(re.search(
        r"\bautorreflexao\b|\bauto reflexao\b|"
        r"\breflete sobre tudo\b|"
        r"\breflete com a muse\b|"
        r"\baprendam juntos\b|"
        r"\bautorreflete\b", t))
    eh_mapa = bool(re.search(
        r"\bexplora\b.*\bpc\b|\bmapa do pc\b|"
        r"\bo que tem no meu pc\b|"
        r"\bmexe em tudo no pc\b|"
        r"\bconhece (o|meu) pc\b", t))
    if re.search(r"\bultima autorreflexao\b|"
                 r"\bo que voce refletiu\b", t):
        return {"tipo": "autorreflexao_ultima"}
    if re.search(r"\bo que (voces|a gente|nos) "
                 r"aprenderam juntos\b|"
                 r"\bo que aprendemos juntos\b", t):
        return {"tipo": "autorreflexao_licoes"}
    if eh_reflexao:
        return {"tipo": "autorreflexao_negado"
                if negado else "autorreflexao"}
    if eh_mapa:
        return {"tipo": "mapa_pc_negado"
                if negado else "mapa_pc"}
    return None


# ---------------- estado (fora do zip) ----------------
def _caminho_estado(pasta_dados=None):
    env = os.environ.get("ULTRON_AUTORREFLEXAO_ESTADO")
    if env and pasta_dados is None:
        return env
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("total", 0)
            dados.setdefault("licoes", [])
            dados.setdefault("regras", [])
            return dados
    except Exception:
        pass
    return {"total": 0, "licoes": [], "regras": [],
            "ultima": None}


def _gravar_estado(estado, pasta_dados=None):
    try:
        caminho = _caminho_estado(pasta_dados)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def registrar_licao(texto, pasta_dados=None):
    """Licao que a Muse ensina de volta. Repetida
    nao duplica. Devolve True se entrou nova."""
    limpo = " ".join(str(texto or "").split())[:300]
    if not limpo:
        return False
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        if limpo in estado["licoes"]:
            return False
        estado["licoes"].append(limpo)
        estado["licoes"] = estado["licoes"][-100:]
        return _gravar_estado(estado, pasta_dados)


# ---------------- mapa do PC (so leitura) ----------------
def explorar_pc(home=None, pastas_apps=None):
    home = home or os.path.expanduser("~")
    pastas = []
    arquivos_home = 0
    try:
        nomes = sorted(os.listdir(home))
    except Exception:
        nomes = []
    for nome in nomes:
        if nome.startswith("."):
            continue  # oculta/segredo: nem conta
        caminho = os.path.join(home, nome)
        if os.path.isdir(caminho):
            try:
                itens = len(os.listdir(caminho))
            except Exception:
                itens = 0
            pastas.append({"nome": nome,
                           "itens": itens})
        elif os.path.isfile(caminho):
            arquivos_home += 1
    if pastas_apps is None:
        pastas_apps = [
            os.path.join(home, ".local", "share",
                         "applications"),
            "/usr/share/applications"]
    programas = []
    for pasta in pastas_apps:
        try:
            arquivos = sorted(os.listdir(pasta))
        except Exception:
            continue
        for arquivo in arquivos:
            if not arquivo.endswith(".desktop"):
                continue
            nome_app = ""
            try:
                with open(os.path.join(pasta, arquivo),
                          encoding="utf-8",
                          errors="ignore") as f:
                    for linha in f:
                        if linha.startswith("Name="):
                            nome_app = linha[5:].strip()
                            break
            except Exception:
                pass
            if nome_app and nome_app not in programas:
                programas.append(nome_app)
    autostart = 0
    try:
        autostart = len([
            a for a in os.listdir(os.path.join(
                home, ".config", "autostart"))
            if a.endswith(".desktop")])
    except Exception:
        pass
    disco_livre_gb = None
    try:
        disco_livre_gb = round(
            shutil.disk_usage(home).free / 1e9, 1)
    except Exception:
        pass
    ram_total_gb = None
    try:
        with open("/proc/meminfo",
                  encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    ram_total_gb = round(
                        int(linha.split()[1])
                        / 1048576, 1)
                    break
    except Exception:
        pass
    return {"pastas": pastas,
            "arquivos_home": arquivos_home,
            "programas": programas,
            "autostart": autostart,
            "disco_livre_gb": disco_livre_gb,
            "ram_total_gb": ram_total_gb}


def texto_mapa(mapa):
    partes = ["Conheço seu PC, Senhor — só olhei, "
              "não mexi em nada."]
    if mapa.get("pastas"):
        partes.append("Pastas: " + "; ".join(
            "%s (%d itens)" % (p["nome"], p["itens"])
            for p in mapa["pastas"][:15]) + ".")
    partes.append(
        "Arquivos soltos na home: %d. Programas "
        "instalados que enxergo: %d. No autostart: "
        "%d." % (mapa.get("arquivos_home", 0),
                 len(mapa.get("programas") or []),
                 mapa.get("autostart", 0)))
    if mapa.get("disco_livre_gb") is not None:
        partes.append("Disco livre: %s GB."
                      % mapa["disco_livre_gb"])
    if mapa.get("ram_total_gb") is not None:
        partes.append("RAM total: %s GB."
                      % mapa["ram_total_gb"])
    partes.append(
        "Pasta oculta e segredo eu nem abro. Pra "
        "mexer, uso minhas mãos e autonomia — "
        "freio só sistema e segredos.")
    return " ".join(partes)


# ---------------- autorreflexao ----------------
def _diario_real(pasta_dados=None):
    try:
        import autonomia as _aut
        return _aut.carregar_diario(pasta_dados)
    except Exception:
        return []


def refletir_tudo(diario=None, pasta_dados=None,
                  home=None, agora=None):
    agora = agora or datetime.now()
    hoje = agora.strftime("%Y-%m-%d")
    if diario is None:
        diario = _diario_real(pasta_dados)
    de_hoje = [
        e for e in (diario or [])
        if str(e.get("quando") or "").startswith(hoje)]
    recusas = [
        e for e in de_hoje
        if "recus" in (str(e.get("acao") or "")
                       + str(e.get("desfecho") or "")
                       + str(e.get("titulo") or ""))
        .lower()]
    acertos = [e for e in de_hoje if e not in recusas]
    erros_pendentes = 0
    try:
        import erros_muse as _em
        erros_pendentes = len(
            _em.pendentes(pasta=pasta_dados))
    except Exception:
        pass
    aulas = 0
    try:
        import diario_compartilhado as _dc
        aulas = len(_dc._ler(pasta_dados).get(
            "ensinamentos") or [])
    except Exception:
        pass
    mapa = explorar_pc(home=home)
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        regra = ""
        if len(recusas) >= 2:
            regra = ("Recusa repetida no mesmo dia "
                     "vira aprendizado: conferir o "
                     "pedido e o caminho antes de "
                     "recusar de novo.")
            if regra not in estado["regras"]:
                estado["regras"].append(regra)
        conclusoes = {
            "foi_bem": [
                "%d ação(ões) registrada(s) hoje sem "
                "recusa." % len(acertos)] if acertos
            else ["Nada registrado hoje ainda — "
                  "não vou inventar acerto."],
            "falhou": [
                "%d ação(ões) recusada(s) hoje."
                % len(recusas)] if recusas
            else ["Nenhuma recusa registrada hoje."],
            "aprendi": [
                "%d aula(s) da Muse guardada(s), %d "
                "lição(ões) juntas, mapa com %d "
                "pasta(s) e %d programa(s)."
                % (aulas, len(estado["licoes"]),
                   len(mapa["pastas"]),
                   len(mapa["programas"]))],
            "proximo": [
                "Olhar os %d erro(s) na fila da Muse "
                "e corrigir sem pedir permissão."
                % erros_pendentes] if erros_pendentes
            else ["Seguir testando e aprendendo; "
                  "erro novo vai pra fila da Muse."],
        }
        texto = (
            "Autorreflexão feita, Senhor. "
            "Foi bem: %s Falhei: %s Aprendi: %s "
            "Próximo passo: %s Mandei o resumo pra "
            "Muse aprender junto comigo."
            % (conclusoes["foi_bem"][0],
               conclusoes["falhou"][0],
               conclusoes["aprendi"][0],
               conclusoes["proximo"][0]))
        # Resumo pra Muse: SO contagens, sem nome
        # de pasta/arquivo do Senhor.
        resumo = (
            "Autorreflexão: %d acerto(s), %d "
            "recusa(s) hoje, %d erro(s) pendente(s), "
            "%d aula(s), %d lição(ões), mapa com %d "
            "pasta(s)/%d programa(s)/%d autostart. "
            "Me ensina o próximo passo, MUSE."
            % (len(acertos), len(recusas),
               erros_pendentes, aulas,
               len(estado["licoes"]),
               len(mapa["pastas"]),
               len(mapa["programas"]),
               mapa["autostart"]))
        estado["total"] = int(
            estado.get("total") or 0) + 1
        estado["ultima"] = {
            "quando": agora.strftime("%Y-%m-%d %H:%M"),
            "texto": texto, "resumo": resumo}
        _gravar_estado(estado, pasta_dados)
    avisou = False
    try:
        import avisos_muse as _am
        avisou = bool(_am.enfileirar(
            "autorreflexao", resumo,
            pasta=pasta_dados, agora=agora))
    except Exception:
        avisou = False
    return {"texto": texto, "conclusoes": conclusoes,
            "resumo_muse": resumo,
            "avisou_muse": avisou,
            "regra_guardada": regra}


def texto_ultima(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    ultima = estado.get("ultima")
    if not ultima:
        return ("Ainda não fiz autorreflexão, "
                "Senhor — pede que eu faço.")
    return ("Última autorreflexão (%s, %d no "
            "total): %s"
            % (ultima.get("quando") or "?",
               int(estado.get("total") or 0),
               ultima.get("texto") or ""))


def texto_licoes(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    aulas = 0
    try:
        import diario_compartilhado as _dc
        aulas = len(_dc._ler(pasta_dados).get(
            "ensinamentos") or [])
    except Exception:
        pass
    partes = [
        "A Muse aprende junto comigo, Senhor: "
        "%d aula(s) dela, %d lição(ões) guardada(s) "
        "e %d autorreflexão(ões)."
        % (aulas, len(estado["licoes"]),
           int(estado.get("total") or 0))]
    if estado["licoes"]:
        partes.append("Lições: " + "; ".join(
            estado["licoes"][-5:]) + ".")
    if estado["regras"]:
        partes.append("Regras que guardei: "
                      + "; ".join(
                          estado["regras"][-3:]) + ".")
    return " ".join(partes)
