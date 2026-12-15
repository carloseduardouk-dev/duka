# revisao_evolucao.py — Ultron v7.2.6
# Habito de autoevolucao: revisar versoes antigas
# (historico do LEIA-ME), Diario, regras e correcoes
# procurando funcao perdida, erro repetido, pedido nao
# atendido e ideia antiga que agora faz sentido.
# Formato: 3 ideias dizendo qual escolhe. Ajuste seguro
# de comportamento (catalogo fechado) aplica sozinho e
# reporta; codigo novo vai pra lista da proxima versao
# + carta de revisao pra Muse pelo correio. NUNCA
# reescreve o proprio codigo. Caderno de evolucao
# visivel (caderno_evolucao.md, local). Backup da
# versao anterior mantido (so um, regra do updater).
# Heranca de ideias antigas com credito de onde veio.
import os
import re
import unicodedata
from collections import Counter
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQ_CADERNO = "caderno_evolucao.md"


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


def caminho_caderno(pasta_dados=None):
    return (os.environ.get("ULTRON_CADERNO_EVOLUCAO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQ_CADERNO))


def _ler(caminho, limite=200000):
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            return f.read(limite)
    except Exception:
        return ""


def analisar(leia_me="", diario_texto="", regras="",
             ideias_antigas=None):
    """Achados puros/testaveis das fontes antigas."""
    achados = []
    # Funcao perdida: citada em versao antiga como
    # removida/perdida/quebrou.
    for m in re.finditer(
            r"^.*\b(removid[ao]|perdid[ao]|quebrou|"
            r"parou de funcionar|sumiu)\b.*$",
            leia_me or "", re.IGNORECASE | re.MULTILINE):
        linha = m.group(0).strip(" #-")[:160]
        if linha:
            achados.append({
                "tipo": "funcao_perdida", "texto": linha,
                "credito": "histórico de versões "
                           "(LEIA-ME)"})
        if len(achados) >= 3:
            break
    # Erro repetido no Diario/correcoes.
    erros = Counter()
    for palavra in ("timeout", "travou", "fechou sozinho",
                    "erro", "falhou", "crash"):
        n = _sem_acento(diario_texto).count(palavra)
        if n >= 2:
            erros[palavra] = n
    for palavra, n in erros.most_common(2):
        achados.append({
            "tipo": "erro_repetido",
            "texto": "'%s' apareceu %dx no Diário/"
                     "correções" % (palavra, n),
            "credito": "Diário do Ultron"})
    # Pedido nao atendido / pendente.
    for fonte, nome in ((leia_me, "LEIA-ME"),
                        (regras, "regras"),
                        (diario_texto, "Diário")):
        for m in re.finditer(
                r"^.*\b(pendente|ainda nao|falta|"
                r"nao atendido|proxima versao)\b.*$",
                fonte or "", re.IGNORECASE | re.MULTILINE):
            linha = m.group(0).strip(" #-")[:160]
            if linha and not any(
                    a["texto"] == linha for a in achados):
                achados.append({
                    "tipo": "pedido_pendente",
                    "texto": linha, "credito": nome})
            break
    # Ideia antiga que agora faz sentido (heranca).
    for ideia in (ideias_antigas or [])[:2]:
        titulo = ideia.get("titulo") if isinstance(
            ideia, dict) else str(ideia)
        if titulo:
            achados.append({
                "tipo": "ideia_antiga", "texto": titulo[:160],
                "credito": "Ideias pra próxima versão "
                           "(herança, com crédito)"})
    return achados


def tres_ideias(achados):
    """3 ideias, escolhida = primeira acionavel."""
    ideias = []
    for achado in achados:
        if achado["tipo"] == "erro_repetido":
            ideias.append({
                "titulo": "Espaçar percepção e aliviar o "
                          "PC pra parar o erro repetido "
                          "(%s)" % achado["texto"],
                "tipo": "autoajuste",
                "ajuste": "percepcao_fator", "valor": 1.5,
                "credito": achado["credito"]})
        elif achado["tipo"] == "funcao_perdida":
            ideias.append({
                "titulo": "Resgatar função perdida: %s"
                          % achado["texto"],
                "tipo": "codigo", "ajuste": None,
                "valor": None, "credito": achado["credito"]})
        else:
            ideias.append({
                "titulo": "Retomar: %s" % achado["texto"],
                "tipo": "codigo", "ajuste": None,
                "valor": None, "credito": achado["credito"]})
    ideias.append({
        "titulo": "Consolidar a memória (duplicadas e "
                  "nós genéricos)",
        "tipo": "autoajuste", "ajuste": "consolidar_memoria",
        "valor": None, "credito": "revisão de evolução"})
    ideias.append({
        "titulo": "Revisar de novo na semana que vem e "
                  "comparar com este caderno",
        "tipo": "codigo", "ajuste": None, "valor": None,
        "credito": "revisão de evolução"})
    return ideias[:3]


def registrar_caderno(texto, pasta_dados=None, agora=None):
    caminho = caminho_caderno(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        novo = not os.path.exists(caminho)
        with open(caminho, "a", encoding="utf-8") as f:
            if novo:
                f.write("# Caderno de evolução do Ultron\n"
                        "Revisões, ideias herdadas com "
                        "crédito e o que foi aplicado/"
                        "guardado. Nunca reescrevo meu "
                        "próprio código.\n\n")
            f.write("## %s\n%s\n\n" % (
                (agora or datetime.now()).strftime(
                    "%Y-%m-%d %H:%M"), texto))
        return True
    except Exception:
        return False


def texto_caderno(pasta_dados=None, limite=1200):
    texto = _ler(caminho_caderno(pasta_dados))
    if not texto:
        return ("Caderno de evolução: ainda vazio — "
                "aperta Revisar versões antigas que eu "
                "começo, com crédito de onde cada ideia "
                "veio.")
    return texto[-limite:]


def revisar(servico=None, pasta_dados=None, agora=None,
            pasta_correio=None, fontes=None):
    """Revisao completa: achados -> 3 ideias -> aplica
    ajuste seguro (se houver servico) ou guarda codigo
    pra proxima versao + carta pra Muse no correio
    local. Devolve texto pro Carlos/Diario."""
    agora = agora or datetime.now()
    if fontes is None:
        base = pasta_dados or PASTA_ULTRON
        fontes = {
            "leia_me": _ler(os.path.join(base, "LEIA-ME.md")),
            "diario_texto": "",
            "regras": _ler(os.path.join(
                base, "regras_aprendidas.md")),
        }
        try:
            import autoevolucao as _ae
            fontes["ideias_antigas"] = _ae.carregar_ideias(
                pasta_dados)
        except Exception:
            fontes["ideias_antigas"] = []
        if servico is not None:
            try:
                fontes["diario_texto"] = "\n".join(
                    str(e.get("titulo") or e.get("acao")
                        or "") + " " + str(
                        e.get("resultado") or "")
                    for e in servico.motor.diario()[-60:])
            except Exception:
                pass
    achados = analisar(**fontes)
    ideias = tres_ideias(achados)
    escolhida = ideias[0]
    linhas = ["Revisei versões antigas, Diário, regras "
              "e correções, Carlos. 3 ideias:"]
    for i, ideia in enumerate(ideias, 1):
        linhas.append("%d. %s (veio de: %s)%s" % (
            i, ideia["titulo"], ideia["credito"],
            " ← escolho esta" if i == 1 else ""))
    # Aplica seguro / guarda codigo.
    if escolhida["tipo"] == "autoajuste" and servico:
        try:
            import autoevolucao as _ae
            resultado = _ae.aplicar_autoajuste(
                servico, escolhida["ajuste"],
                escolhida["valor"])
            linhas.append("Ajuste seguro aplicado "
                          "sozinho e reportado: %s"
                          % resultado)
        except Exception:
            linhas.append("Tentei o ajuste seguro e "
                          "tropecei — guardei como ideia, "
                          "sem fingir que apliquei.")
            escolhida = dict(escolhida, tipo="codigo")
    if escolhida["tipo"] == "codigo":
        try:
            import autoevolucao as _ae
            _ae.guardar_ideia(
                escolhida["titulo"],
                "herança da revisão de evolução; veio "
                "de %s" % escolhida["credito"],
                pasta_dados=pasta_dados, agora=agora)
        except Exception:
            pass
        linhas.append(
            "Isso exige código novo: guardei em 'Ideias "
            "pra próxima versão' e deixo carta pra Muse "
            "revisar pelo correio. Nunca reescrevo meu "
            "próprio código.")
        # Carta pra Muse (arquivo local do correio;
        # sincroniza pelo caminho que ja existe).
        try:
            pasta = pasta_correio
            if not pasta:
                import correio as _correio
                pasta = _correio.pasta_correio()
            os.makedirs(pasta, exist_ok=True)
            caminho = os.path.join(
                pasta, "revisao-evolucao-%s.md"
                % agora.strftime("%Y-%m-%d"))
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("# Revisão de evolução — pra "
                        "Muse revisar\n\n" +
                        "\n".join(linhas) + "\n")
        except Exception:
            linhas.append("(Carta pra Muse não saiu "
                          "agora — ideia guardada aqui.)")
    linhas.append("Backup: mantenho só o da versão "
                  "imediatamente anterior, como você "
                  "mandou. Registro no Caderno de "
                  "evolução (Diário → Autoevolução).")
    texto = "\n".join(linhas)
    registrar_caderno(texto, pasta_dados, agora)
    return texto
