# autoevolucao.py — Ultron v6.9.4 (base v6.7.14)
# v6.9.4 (print do Carlos): 'Pensar em melhorias agora'
# ficou pensando pra sempre — o failover do cerebro
# (nuvem+nuvem+Ollama) nao tinha teto na rodada. Agora
# a chamada ao cerebro tem timeout (padrao 45 s):
# estourou ou falhou, gera as 3 ideias LOCALMENTE do
# diario/PC/memoria, escolhe, aplica ajuste seguro ou
# guarda ideia, e devolve a resposta pronta pra
# Conversa. Nunca fica pensando pra sempre.
# v6.7.14: catalogo ganhou os parametros do governador de
# hardware (hardware.py): perfil, pressao, caminho do cerebro
# nuvem/local, intervalo dos olhos, animacao do grafo, contexto
# do Ollama e pausas do degradavel. Faixas fechadas valem pra
# qualquer origem (autoevolucao ou governador).
# O Ultron pensa em como melhorar: revisa o proprio Diario, a
# memoria, o desempenho dos cerebros, o estado do PC e as
# medidas de desempenho (desempenho.py), gera 3 ideias com o
# cerebro (Groq/Gemini/Ollama, via Modo Vivo) no formato que o
# Carlos gosta -- 3 opcoes, dizendo qual escolhe e por que.
#
# LIMITE HONESTO: ideia que e ajuste seguro do CATALOGO FECHADO
# abaixo ele aplica sozinho, registra no Diario e conta na
# Conversa. Ideia que exige codigo novo ele NAO aplica: guarda
# em "Ideias pra proxima versao" (ideias_proxima_versao.json,
# visivel na tela Diario) pro Carlos passar adiante. Ele se
# ajusta sozinho, mas nao reescreve o proprio codigo -- isso
# continua vindo em versao nova, pra ele nao se quebrar.
# Arquivo do sistema operacional nao pode apagar (regra dura
# do Modo Vivo continua valendo pra qualquer autoajuste).
import json
import os
import threading
import re
import unicodedata
from datetime import datetime

ARQUIVO_IDEIAS = "ideias_proxima_versao.json"
FRASE_LIMITE = ("Eu me ajusto sozinho no que é seguro, mas não "
                "reescrevo meu próprio código — ideia de código "
                "novo fica guardada em 'Ideias pra próxima "
                "versão', pra vir numa versão nova sem eu me "
                "quebrar.")

# Catalogo fechado de autoajustes seguros: nome -> regra.
# Fora daqui (ou valor fora da faixa) = nao aplica, vira ideia
# pra proxima versao. Acoes sem valor executam na hora.
CATALOGO_AUTOAJUSTES = {
    "intensidade_modo_vivo": {
        "descricao": "Ritmo do Modo Vivo (calmo/normal/agitado)",
        "tipo": "enum", "valores": ("calmo", "normal", "agitado")},
    "percepcao_fator": {
        "descricao": "Intervalo de percepção do PC x fator "
                     "(maior = percebe menos, fica mais leve)",
        "tipo": "float", "min": 0.5, "max": 3.0},
    "vigia_fator": {
        "descricao": "Intervalo da vigia de rede x fator "
                     "(maior = varre menos, fica mais leve)",
        "tipo": "float", "min": 0.5, "max": 4.0},
    "retencao_quarentena_dias": {
        "descricao": "Dias de retenção da quarentena",
        "tipo": "int", "min": 7, "max": 90},
    "silencio_inicio": {
        "descricao": "Hora em que começa o silêncio da noite",
        "tipo": "int", "min": 21, "max": 23},
    "silencio_fim": {
        "descricao": "Hora em que termina o silêncio da noite",
        "tipo": "int", "min": 5, "max": 9},
    "ordem_cerebros": {
        "descricao": "Cérebro preferido (groq/gemini/ollama/"
                     "automatico)",
        "tipo": "enum",
        "valores": ("groq", "gemini", "ollama", "automatico")},
    "radar_qualidade": {
        "descricao": "Qualidade/frequência do radar do mapa "
                     "(leve/normal)",
        "tipo": "enum", "valores": ("leve", "normal")},
    # Governador de hardware (v6.7.14, hardware.py).
    "perfil_hardware": {
        "descricao": "Perfil pelo hardware "
                     "(leve/equilibrado/caprichado)",
        "tipo": "enum",
        "valores": ("leve", "equilibrado", "caprichado")},
    "nivel_pressao": {
        "descricao": "Pressão de recursos 0-3 (folgado a "
                     "crítico)",
        "tipo": "int", "min": 0, "max": 3},
    "caminho_cerebro": {
        "descricao": "Caminho do cérebro (nuvem/local)",
        "tipo": "enum", "valores": ("nuvem", "local")},
    "olhos_intervalo_s": {
        "descricao": "Intervalo dos olhos/webcam em segundos "
                     "(maior = mais leve)",
        "tipo": "float", "min": 1.0, "max": 6.0},
    "olhos_pausados": {
        # v7.4.2 regra dura: olhos ligados sempre; o
        # catalogo so aceita 0 (nunca pausar olho).
        "descricao": "Olhos ligados sempre (só 0; "
                     "governador nunca pausa olho)",
        "tipo": "int", "min": 0, "max": 0},
    "grafo_animacao_ms": {
        "descricao": "Animação do grafo em ms (0 = pausada, "
                     "maior = mais leve)",
        "tipo": "int", "min": 0, "max": 500},
    "ollama_num_ctx": {
        "descricao": "Contexto do cérebro local/Ollama",
        "tipo": "int", "min": 512, "max": 8192},
    "ollama_num_predict": {
        "descricao": "Tamanho máximo da resposta local",
        "tipo": "int", "min": 60, "max": 400},
    "ollama_num_thread": {
        "descricao": "Threads do cérebro local/Ollama "
                     "(deixa núcleo livre)",
        "tipo": "int", "min": 1, "max": 8},
    "fundo_pausado": {
        "descricao": "Fundo não essencial pausado por pressão "
                     "(autoevolução/reflexão adiadas, 0/1)",
        "tipo": "int", "min": 0, "max": 1},
    "consolidar_memoria": {
        "descricao": "Consolidar a memória agora (juntar "
                     "duplicadas e nós genéricos)",
        "tipo": "acao"},
    "organizar_downloads": {
        "descricao": "Organizar a pasta Downloads agora",
        "tipo": "acao"},
    "organizar_area_trabalho": {
        "descricao": "Organizar a área de trabalho agora",
        "tipo": "acao"},
}

# Gargalo medido -> autoajustes que atacam ele (v6.7.7: se algo
# esta lento, uma das 3 ideias TEM que atacar o gargalo).
_AJUSTES_POR_GARGALO = {
    "abertura": ("percepcao_fator", "radar_qualidade"),
    "troca_tela": ("radar_qualidade", "percepcao_fator"),
    "comando_local": ("consolidar_memoria", "percepcao_fator"),
    "busca_memoria": ("consolidar_memoria",),
    "percepcao": ("percepcao_fator", "intensidade_modo_vivo"),
}
_IDEIA_GARGALO = {
    "abertura": ("Deixar a abertura mais leve espaçando a "
                 "percepção do PC", "percepcao_fator", 1.5),
    "troca_tela": ("Radar do mapa em modo leve pra troca de "
                   "tela pesar menos", "radar_qualidade", "leve"),
    "comando_local": ("Consolidar a memória pra comando e "
                      "busca responderem mais rápido",
                      "consolidar_memoria", None),
    "busca_memoria": ("Consolidar a memória pra busca ficar "
                      "mais rápida", "consolidar_memoria", None),
    "percepcao": ("Perceber o PC com menos frequência pra "
                  "ficar leve", "percepcao_fator", 2.0),
}


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize(
        "NFD", str(texto or "").lower())
        if unicodedata.category(c) != "Mn")


def eh_pedido_autoevolucao(texto):
    """'pensa em como voce pode melhorar' e variacoes."""
    t = _sem_acento(texto).strip(" .!?")
    return bool(re.search(
        r"autoevolu|pensa\w* em como (voce|vc) pode melhorar|"
        r"como (voce|vc) pode melhorar|ideias? de melhoria|"
        r"pensa\w* (numa |em uma )?melhoria|melhora voce mesmo|"
        r"se melhora|evolui sozinho", t))


def validar_autoajuste(nome, valor):
    """(ok, valor_limpo, motivo) contra o catalogo fechado."""
    spec = CATALOGO_AUTOAJUSTES.get(str(nome or ""))
    if spec is None:
        return False, None, ("'%s' não está no catálogo fechado "
                             "de autoajustes" % str(nome)[:60])
    tipo = spec["tipo"]
    if tipo == "acao":
        return True, None, ""
    if tipo == "enum":
        valor = _sem_acento(valor).strip()
        if valor not in spec["valores"]:
            return False, None, "valor fora da lista: %s" % valor
        return True, valor, ""
    try:
        numero = float(str(valor).replace(",", "."))
    except Exception:
        return False, None, "valor não é número: %s" % valor
    if numero < spec["min"] or numero > spec["max"]:
        return False, None, ("valor %s fora da faixa segura "
                             "%s–%s" % (numero, spec["min"],
                                        spec["max"]))
    if tipo == "int":
        return True, int(round(numero)), ""
    return True, round(numero, 2), ""


def aplicar_autoajuste(servico, nome, valor=None):
    """Aplica um autoajuste do catalogo. (ok, descricao).
    Nunca executa codigo novo nem comando livre."""
    ok, limpo, motivo = validar_autoajuste(nome, valor)
    if not ok:
        return False, motivo
    motor = servico.motor
    estado = servico.estado
    ajustes = estado.setdefault("autoajustes", {})
    if nome == "intensidade_modo_vivo":
        antes = estado.get("intensidade")
        servico.definir_intensidade(limpo)
        return True, "ritmo do Modo Vivo: %s → %s" % (antes, limpo)
    if nome == "consolidar_memoria":
        try:
            from memoria import consolidar_memoria
            rel = consolidar_memoria()
        except Exception as exc:
            return False, "não consegui consolidar: %s" % exc
        return True, ("memória consolidada (%d duplicada(s)/"
                      "genérico(s) agrupado(s))"
                      % rel.get("arquivadas", 0))
    if nome in ("organizar_downloads", "organizar_area_trabalho"):
        entrada = motor.executar_acao(
            nome, {}, motivo="autoevolução", origem="autoevolucao")
        if entrada is None:
            return True, ("%s: já estava organizado, nada "
                          "precisou mexer" % nome)
        return True, entrada.get("titulo") or nome
    chave = nome
    antes = ajustes.get(chave)
    ajustes[chave] = "" if limpo == "automatico" else limpo
    motor.salvar()
    rotulos = {
        "percepcao_fator": "intervalo de percepção x%s",
        "vigia_fator": "intervalo da vigia de rede x%s",
        "retencao_quarentena_dias": "retenção da quarentena: "
                                    "%s dias",
        "silencio_inicio": "silêncio da noite começa às %sh",
        "silencio_fim": "silêncio da noite termina às %sh",
        "ordem_cerebros": "cérebro preferido: %s",
        "radar_qualidade": "radar do mapa: %s",
        "perfil_hardware": "perfil de hardware: %s",
        "nivel_pressao": "pressão de recursos: %s",
        "caminho_cerebro": "caminho do cérebro: %s",
        "olhos_intervalo_s": "olhos a cada %ss",
        "olhos_pausados": "olhos ligados sempre (pausa=%s)",
        "grafo_animacao_ms": "animação do grafo: %sms",
        "ollama_num_ctx": "contexto local: %s",
        "ollama_num_predict": "resposta local até %s tokens",
        "fundo_pausado": "fundo não essencial pausado: %s",
    }
    return True, "%s (antes: %s)" % (
        rotulos[chave] % limpo, antes if antes not in (None, "")
        else "padrão")


# --------------------------------------- ideias pra proxima versao --
def caminho_ideias(pasta_dados=None):
    if os.environ.get("ULTRON_IDEIAS_PROXIMA_VERSAO"):
        return os.environ["ULTRON_IDEIAS_PROXIMA_VERSAO"]
    pasta = pasta_dados or os.path.dirname(
        os.path.abspath(__file__))
    return os.path.join(pasta, ARQUIVO_IDEIAS)


def carregar_ideias(pasta_dados=None):
    try:
        with open(caminho_ideias(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, list) else []
    except Exception:
        return []


def guardar_ideia(titulo, porque="", pasta_dados=None,
                  agora=None):
    """Guarda ideia de codigo novo (dedup por titulo). Devolve
    a ideia guardada ou a que ja existia."""
    titulo = str(titulo or "").strip()[:200]
    if not titulo:
        return None
    ideias = carregar_ideias(pasta_dados)
    chave = _sem_acento(titulo)
    for ideia in ideias:
        if _sem_acento(ideia.get("titulo", "")) == chave:
            return ideia
    ideia = {"titulo": titulo,
             "porque": str(porque or "").strip()[:300],
             "quando": (agora or datetime.now()).isoformat(
                 timespec="seconds"),
             "origem": "autoevolucao"}
    ideias.append(ideia)
    try:
        with open(caminho_ideias(pasta_dados), "w",
                  encoding="utf-8") as f:
            json.dump(ideias, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return ideia


# ------------------------------------------------- revisao / ideias --
def _resumo_revisao(servico, agora):
    """Foto curta e enxuta pra o cerebro pensar (prompt curto:
    diario recente, memoria, cerebros, PC, desempenho)."""
    motor = servico.motor
    diario = motor.diario()[-12:]
    linhas_diario = ["- %s" % (e.get("titulo") or e.get("acao"))
                     for e in diario]
    memoria_txt = "sem leitura"
    try:
        from memoria import carregar_memoria, eh_nome_generico
        dados = carregar_memoria()
        ativas = [l for l in dados.get("lembrancas", [])
                  if l.get("status", "ativa") == "ativa"]
        genericos = [l.get("titulo") for l in ativas
                     if eh_nome_generico(l.get("titulo", ""))]
        memoria_txt = ("%d nós ativos; nós genéricos soltos: %s"
                       % (len(ativas),
                          ", ".join(genericos) or "nenhum"))
    except Exception:
        pass
    cerebros_txt = "sem leitura"
    try:
        from cerebro_aprendizado import texto_aprendizado
        cerebros_txt = str(texto_aprendizado() or "")[:300]
    except Exception:
        pass
    percepcao = servico.ultima_percepcao or motor.ultima_percepcao
    pc_txt = "sem leitura ainda"
    if percepcao:
        pc_txt = ("CPU %.0f%%, memória %.0f%%, disco %.0f%%, "
                  "Downloads soltos %s"
                  % (percepcao.get("cpu_pct", 0),
                     percepcao.get("mem_pct", 0),
                     percepcao.get("disco_pct", 0),
                     percepcao.get("downloads", {}).get("soltos")))
    desempenho_txt = "sem medidas ainda"
    gargalo_txt = ""
    try:
        import desempenho
        desempenho_txt = desempenho.resumo_texto()
        gargalo_txt = desempenho.texto_gargalo()
    except Exception:
        pass
    estado = servico.estado
    return {
        "diario": "\n".join(linhas_diario) or "- nada ainda",
        "memoria": memoria_txt,
        "cerebros": cerebros_txt,
        "pc": pc_txt,
        "desempenho": desempenho_txt,
        "gargalo": gargalo_txt,
        "estado": ("Modo Vivo %s, ritmo %s, autoajustes %s"
                   % ("ligado" if estado.get("ligado")
                      else "desligado",
                      estado.get("intensidade"),
                      estado.get("autoajustes") or {})),
    }


def _prompt_ideias(revisao):
    catalogo = "\n".join(
        "- %s: %s" % (nome, spec["descricao"])
        for nome, spec in sorted(CATALOGO_AUTOAJUSTES.items()))
    return (
        "Você é o DUKA (antes Ultron), morador autônomo do PC do Carlos. "
        "Pense em como VOCÊ pode melhorar e gere EXATAMENTE 3 "
        "ideias concretas, dizendo qual escolheria e por quê. "
        "Ideia de ajuste seguro usa SÓ um autoajuste do catálogo "
        "fechado abaixo (nome + valor). Ideia que exige código "
        "novo marca tipo \"codigo\" (você não reescreve seu "
        "próprio código). Se houver gargalo de desempenho "
        "medido, uma das 3 ideias TEM que atacar esse gargalo "
        "com autoajuste do catálogo.\n"
        "Seu Diário recente:\n%s\nMemória: %s\nCérebros: %s\n"
        "PC agora: %s\nDesempenho medido: %s\nGargalo: %s\n"
        "Estado: %s\nCatálogo fechado de autoajustes:\n%s\n"
        "Responda SÓ com JSON: {\"ideias\": [{\"titulo\": \"...\", "
        "\"porque\": \"...\", \"tipo\": \"autoajuste|codigo\", "
        "\"ajuste\": \"nome_ou_null\", \"valor\": ...}], "
        "\"escolhida\": 1, \"motivo_escolha\": \"...\"}"
        % (revisao["diario"][:900], revisao["memoria"],
           revisao["cerebros"], revisao["pc"],
           revisao["desempenho"], revisao["gargalo"],
           revisao["estado"], catalogo))


def _ideias_locais(revisao):
    """Sem cerebro utilizavel: 3 ideias honestas das regras
    locais (gargalo primeiro), sem fingir que pensou com LLM."""
    ideias = []
    try:
        import desempenho
        g = desempenho.gargalo()
    except Exception:
        g = None
    if g is not None and g[0] in _IDEIA_GARGALO:
        titulo, ajuste, valor = _IDEIA_GARGALO[g[0]]
        ideias.append({"titulo": titulo,
                       "porque": "gargalo medido: %s"
                       % revisao["gargalo"],
                       "tipo": "autoajuste", "ajuste": ajuste,
                       "valor": valor})
    ideias.append({
        "titulo": "Consolidar a memória (juntar duplicadas e "
                  "nós genéricos)",
        "porque": "memória enxuta busca mais rápido e erra menos",
        "tipo": "autoajuste", "ajuste": "consolidar_memoria",
        "valor": None})
    ideias.append({
        "titulo": "Espaçar a percepção do PC quando ele estiver "
                  "ocupado",
        "porque": "PC ocupado = eu percebo menos e fico leve",
        "tipo": "autoajuste", "ajuste": "percepcao_fator",
        "valor": 1.5})
    ideias.append({
        "titulo": "Carregar telas pesadas só quando abrir "
                  "(mapa, grafo, câmera)",
        "porque": "abertura mais leve; exige código, então vai "
                  "pra próxima versão",
        "tipo": "codigo", "ajuste": None, "valor": None})
    return ideias[:3], 1, "ataca o gargalo medido primeiro"


def _normalizar_ideias(bruto):
    ideias = []
    for item in (bruto or [])[:3]:
        if not isinstance(item, dict):
            continue
        titulo = str(item.get("titulo") or "").strip()[:200]
        if not titulo:
            continue
        ajuste = item.get("ajuste")
        ok, valor, _motivo = validar_autoajuste(
            ajuste, item.get("valor")) if ajuste else (
            False, None, "")
        tipo = "autoajuste" if ok else "codigo"
        ideias.append({
            "titulo": titulo,
            "porque": str(item.get("porque") or "").strip()[:300],
            "tipo": tipo,
            "ajuste": ajuste if ok else None,
            "valor": valor if ok else None})
    return ideias


def _garantir_ideia_gargalo(ideias, escolhida, revisao):
    """Se ha gargalo medido e nenhuma ideia ataca ele, troca a
    ultima nao-escolhida pela ideia do gargalo."""
    try:
        import desempenho
        g = desempenho.gargalo()
    except Exception:
        g = None
    if g is None or g[0] not in _IDEIA_GARGALO:
        return ideias, escolhida
    aceitos = _AJUSTES_POR_GARGALO.get(g[0], ())
    if any(i.get("ajuste") in aceitos for i in ideias):
        return ideias, escolhida
    titulo, ajuste, valor = _IDEIA_GARGALO[g[0]]
    nova = {"titulo": titulo,
            "porque": "gargalo medido: %s" % revisao["gargalo"],
            "tipo": "autoajuste", "ajuste": ajuste, "valor": valor}
    for indice in (2, 1, 0):
        if indice < len(ideias) and indice != escolhida - 1:
            ideias[indice] = nova
            return ideias, escolhida
    ideias.append(nova)
    return ideias[:3], escolhida


TIMEOUT_CEREBRO_S = 45


def _chamar_com_timeout(funcao, timeout_s):
    """Chama o cerebro com teto de tempo. (resposta, estourou):
    estourou = thread abandonada (daemon, resultado jogado
    fora) e quem chama segue com as ideias locais."""
    caixa = {}

    def _rodar():
        try:
            caixa["resposta"] = funcao()
        except Exception:
            caixa["resposta"] = ""

    fio = threading.Thread(target=_rodar, daemon=True)
    fio.start()
    fio.join(max(1.0, float(timeout_s)))
    if fio.is_alive():
        return "", True
    return caixa.get("resposta") or "", False


def autoevoluir(servico, origem="manual", agora=None,
                chamador=None, timeout_s=TIMEOUT_CEREBRO_S):
    """Uma rodada de Autoevolucao. Devolve dict com ideias,
    escolhida, mudanca e a resposta pronta pra Conversa.
    Interruptor desligado / Modo Vivo desligado ou pausado /
    rodada diaria de madrugada = nao faz nada, e diz por que."""
    agora = agora or servico.motor.agora()
    estado = servico.estado
    if not estado.get("autoevolucao", True):
        return {"ok": False, "motivo": "desligada",
                "resposta": "Autoevolução tá desligada, Senhor "
                "— não pensei em nada nem mexi em nada. Liga no "
                "Diário do Ultron ou fala 'liga a autoevolução'."}
    if not estado.get("ligado") or estado.get("pausado"):
        return {"ok": False, "motivo": "modo_vivo_parado",
                "resposta": "Modo Vivo tá %s, Senhor — "
                "autoevolução respeita isso e não mexeu em "
                "nada." % ("pausado" if estado.get("pausado")
                           else "desligado")}
    ajustes = estado.get("autoajustes") or {}
    silencio_inicio = int(ajustes.get("silencio_inicio") or 0)
    silencio_fim = int(ajustes.get("silencio_fim") or 6)
    madrugada = (agora.hour >= silencio_inicio
                 if silencio_inicio else False) \
        or agora.hour < silencio_fim
    if origem == "diaria" and madrugada:
        return {"ok": False, "motivo": "madrugada",
                "resposta": ""}
    try:
        revisao = _resumo_revisao(servico, agora)
    except Exception:
        revisao = {"diario": "- sem leitura", "memoria": "",
                   "cerebros": "", "pc": "", "desempenho": "",
                   "gargalo": "", "estado": ""}
    ideias, escolhida, motivo_escolha = None, 1, ""
    usou_cerebro = False
    prompt = _prompt_ideias(revisao)
    if chamador is not None:
        resposta, estourou = _chamar_com_timeout(
            lambda: chamador(prompt), timeout_s)
    else:
        resposta, estourou = _chamar_com_timeout(
            lambda: servico.motor._chamar_cerebro(prompt),
            timeout_s)
    if resposta and not str(resposta).startswith("Erro"):
        achado = re.search(r"\{.*\}", str(resposta), re.DOTALL)
        if achado:
            try:
                dados = json.loads(achado.group(0))
                ideias = _normalizar_ideias(dados.get("ideias"))
                escolhida = int(dados.get("escolhida") or 1)
                motivo_escolha = str(
                    dados.get("motivo_escolha") or "")[:300]
                usou_cerebro = len(ideias) == 3
            except Exception:
                ideias = None
    if not ideias or len(ideias) < 3:
        ideias, escolhida, motivo_escolha = _ideias_locais(revisao)
        usou_cerebro = False
    escolhida = max(1, min(3, escolhida))
    ideias, escolhida = _garantir_ideia_gargalo(
        ideias, escolhida, revisao)
    ideia = ideias[escolhida - 1]
    mudanca = ""
    guardadas = []
    # Ideia de codigo novo (escolhida ou nao) vai pra lista,
    # nunca e aplicada sozinho.
    for item in ideias:
        if item["tipo"] == "codigo":
            guardada = guardar_ideia(
                item["titulo"], item["porque"],
                pasta_dados=servico.motor.pasta_dados, agora=agora)
            if guardada:
                guardadas.append(item["titulo"])
    if ideia["tipo"] == "autoajuste":
        ok, descricao = aplicar_autoajuste(
            servico, ideia["ajuste"], ideia.get("valor"))
        mudanca = descricao if ok else (
            "não apliquei: %s (guardei como ideia)" % descricao)
        if not ok:
            guardar_ideia(ideia["titulo"], ideia["porque"],
                          pasta_dados=servico.motor.pasta_dados,
                          agora=agora)
    else:
        mudanca = ("não apliquei sozinho: exige código novo, "
                   "guardei em 'Ideias pra próxima versão' "
                   "pra você me passar depois")
    estado["ultima_autoevolucao"] = agora.timestamp()
    try:
        servico.motor.salvar()
    except Exception:
        pass
    linhas = ["Pensei em como melhorar, Senhor — 3 ideias%s:"
              % ("" if usou_cerebro else
                 " (o cérebro %s, então gerei localmente "
                 "do meu Diário, memória e PC)"
                 % ("demorou mais de %d s" % int(timeout_s)
                    if estourou else
                    "não respondeu utilizável agora"))]
    for i, item in enumerate(ideias, 1):
        linhas.append("%d. %s%s" % (
            i, item["titulo"],
            " — %s" % item["porque"] if item["porque"] else ""))
    linhas.append("Eu escolho a %d%s." % (
        escolhida,
        ": %s" % motivo_escolha if motivo_escolha else ""))
    linhas.append("O que mudou: %s." % mudanca)
    if guardadas and ideia["tipo"] == "autoajuste":
        linhas.append("Ideia(s) de código novo guardada(s) em "
                      "'Ideias pra próxima versão': %s."
                      % "; ".join(guardadas))
    linhas.append(FRASE_LIMITE)
    resposta_texto = "\n".join(linhas)
    try:
        servico.motor.registrar(
        "autoevolucao",
        "Autoevolução: escolhi '%s'" % ideia["titulo"][:120],
        motivo=motivo_escolha or ideia["porque"],
        resultado=mudanca,
        detalhes="3 ideias: %s" % "; ".join(
            i["titulo"] for i in ideias),
        origem="autoevolucao", quando=agora)
    except Exception:
        pass
    return {"ok": True, "ideias": ideias, "escolhida": escolhida,
            "motivo_escolha": motivo_escolha, "mudanca": mudanca,
            "usou_cerebro": usou_cerebro,
            "guardadas": guardadas, "resposta": resposta_texto}
