# local_first.py — DUKA v7.29.3
# v7.29.3: 1.5b por um dia com data e aviso
# de 24h uma vez (mantem ou volta, sem voltar
# sozinho); relay fechado do Senhor aceita
# usar/voltar. Base v7.29.2:
# v7.29.2: teste fechado do qwen2.5:1.5b (ordem
# do Senhor 21/12): baixa so do Ollama oficial
# sem trocar o padrao, mede os dois com a mesma
# pergunta, conversa curta nos dois, recomenda
# honesto e mantem o leve ate ele decidir
# ("usa o modelo local 1.5b" / "volta o modelo
# local leve"). Negacao nao baixa nada.
# Local-first honesto (ordem do Senhor 21/12, reel
# @brmetaverso: agente local offline num Galaxy Z
# Fold com Qwen ~35B a ~20 tok/s no NPU — afirmacao
# do autor, NAO confirmada; aqui nao se promete
# igual no PC de 8 GB nem no celular sem testar).
# 1) Modo offline de verdade: conversa e tarefa
#    simples so no cerebro local, zero nuvem, selo
#    [local/offline]; local caido confessa e NAO
#    sobe escondido. Escolha persiste entre
#    reinicios (arquivo de estado fora do zip).
# 2) Medicao real do cerebro local (pergunta curta
#    fixa, tokens/s do eval_count/eval_duration do
#    Ollama — sem contagem, sem inventar) com
#    comparacao honesta com a afirmacao do reel.
# 3) Candidatos leves so como proposta com tamanho
#    estimado: nada baixa sem o sim do Senhor.
# Freio sistema+segredos intacto; sensivel ja era
# so local, offline vale pra tudo.
import json
import os
import shutil
import re
import threading
import unicodedata
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_ESTADO = "modo_local_estado.json"
_LOCK = threading.Lock()

# Afirmacao do reel, rotulada como nao confirmada.
REEL_TOKENS_S = 20.0


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    t = t.strip(" ?!.")
    return re.sub(
        r"^(ei |oi )?(duka|ultron)[ ,]+", "", t)


def _caminho(pasta=None):
    env = os.environ.get("ULTRON_MODO_LOCAL_ESTADO")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA, ARQ_ESTADO)


def carregar_estado(pasta=None):
    try:
        with open(_caminho(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            return dados
    except Exception:
        pass
    return {}


def _salvar_estado(estado, pasta=None):
    caminho = _caminho(pasta)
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


def modo_offline(pasta=None):
    """True se o Senhor ligou o modo offline
    (persistido; sobrevive a reiniciar/atualizar)."""
    return bool(carregar_estado(pasta).get("offline"))


def _diario(objetivo, desfecho, pasta=None):
    try:
        import autonomia as _aut
        _aut.registrar_diario(
            objetivo, desfecho, pasta_dados=pasta)
    except Exception:
        pass


def definir_offline(ligado, pasta=None, agora=None):
    with _LOCK:
        estado = carregar_estado(pasta)
        estado["offline"] = bool(ligado)
        estado["desde"] = (
            agora or datetime.now()).isoformat(
                timespec="seconds")
        ok = _salvar_estado(estado, pasta)
    _diario(
        "Modo offline %s" % ("ligado" if ligado
                             else "desligado"),
        "escolha do Senhor persistida"
        if ok else "falhou ao persistir",
        pasta=pasta)
    return ok


# ---------------- comandos ----------------
def reconhecer(texto):
    t = _norm(texto)
    if not t:
        return None
    # Negacao nao executa: "nao entra em modo
    # offline", "nunca mede teu cerebro local".
    if re.search(
            r"\b(nao|nunca)\b[^.]{0,30}"
            r"(modo offline|offline|modelo local 1[.,]5b|"
            r"so (o )?cerebro local|"
            r"mede|medir|modo normal)", t):
        return {"tipo": "local_first_negado"}
    # Status antes de ligar ("como ta teu cerebro
    # local" nao e ordem de medir nem de ligar).
    if re.fullmatch(
            r"(como (ta|esta)|qual (e )?o estado d[eo]) "
            r"(teu |seu |o )?cerebro local|"
            r"status do cerebro local|"
            r"teu cerebro local( ta vivo)?", t):
        return {"tipo": "cerebro_local_status"}
    if re.fullmatch(
            r"(tu |voce )?(ta|esta) (em )?modo offline|"
            r"modo offline (ta|esta) ligado|"
            r"qual (e )?teu modo( de cerebro)?", t):
        return {"tipo": "offline_status"}
    # Teste fechado do 1.5b (v7.29.2) antes da
    # medicao generica: "testa o modelo local
    # 1.5b" nao e so medir o atual.
    if re.fullmatch(
            r"(testa|testar|experimenta|experimentar|"
            r"baixa e testa|compara|comparar) "
            r"(o )?(modelo )?(local )?"
            r"(qwen ?2[.,]5:? ?)?1[.,]5b|"
            r"teste do (modelo )?(local )?1[.,]5b|"
            r"compara (o )?1[.,]5b com (o )?0[.,]5b", t):
        return {"tipo": "modelo_15b_testar"}
    if re.fullmatch(
            r"(usa|usar|troca|trocar|fica|ficar) "
            r"(pro |para o |o |no )?(modelo )?(local )?"
            r"(qwen ?2[.,]5:? ?)?1[.,]5b"
            r"( por um dia| por 24 ?h| por hoje)?|"
            r"modelo local (e )?o 1[.,]5b", t):
        return {"tipo": "modelo_15b_usar",
                "por_um_dia": "por um dia" in t
                or "por 24" in t
                or "por hoje" in t}
    if re.fullmatch(
            r"(volta|voltar|retoma|retomar) "
            r"(pro |para o |o |ao )?(modelo )?(local )?"
            r"(leve|0[.,]5b)|"
            r"(usa|usar) (o )?(modelo )?(local )?"
            r"(leve|0[.,]5b)", t):
        return {"tipo": "modelo_leve_voltar"}
    # Medicao real.
    if re.fullmatch(
            r"(mede|medir|testa|testar|mede a velocidade d[eo]|"
            r"qual (e )?a velocidade d[eo]) "
            r"(teu |seu |o )?cerebro local|"
            r"quantos tokens( por segundo|/s)? "
            r"(tu|voce|teu cerebro local) "
            r"(faz|gera|consegue)", t):
        return {"tipo": "cerebro_local_medir"}
    # Candidatos leves (proposta, sem baixar).
    if re.fullmatch(
            r"(quais|que) modelos (locais )?(leves )?"
            r"(tu |voce )?(sugere|recomenda|conhece)|"
            r"modelo local maior( cabe)?|"
            r"candidatos (de )?modelo local", t):
        return {"tipo": "cerebro_local_candidatos"}
    # Desligar offline / voltar ao normal.
    if re.fullmatch(
            r"(volta|voltar|retoma) (o |pro |ao |para o )?"
            r"modo normal|"
            r"(sai|sair|desliga|desligar|desativa|"
            r"desativar) (d[eo] |o )?modo offline|"
            r"volta a usar (a )?nuvem|"
            r"modo normal", t):
        return {"tipo": "offline_desligar"}
    # Ligar offline.
    if re.fullmatch(
            r"(entra|entrar|liga|ligar|ativa|ativar|"
            r"fica|ficar|trabalha|trabalhar|vai|ir)? ?"
            r"(em |no |o )?modo offline|"
            r"so (o )?cerebro local|"
            r"so usa (o )?(cerebro )?local|"
            r"offline( agora)?", t):
        return {"tipo": "offline_ligar"}
    return None


def _modelo_conversa(pasta=None):
    """Modelo que a conversa usa de verdade (leve
    instalado), pra medicao nao medir outro."""
    try:
        import cerebro_local as _cl
        estado = _cl.carregar_estado(pasta)
        configurado = estado.get("modelo_escolhido") \
            or _cl.MODELO_LEVE
    except Exception:
        configurado = "qwen2.5:0.5b"
    try:
        import cerebro as _cb
        modelo, _motivo = _cb.modelo_local_conversa(
            configurado)
        return modelo or configurado
    except Exception:
        return configurado


def _fmt(valor):
    return ("%.1f" % float(valor or 0)).replace(
        ".", ",")


def texto_comparacao(medicao):
    """Comparacao honesta com a afirmacao do reel:
    numero medido aqui x numero afirmado la, sem
    prometer igual (NPU de topo x A10 sem NPU)."""
    if not medicao:
        return ""
    modelo = medicao.get("modelo") or ""
    tamanho = ""
    try:
        import cerebro_local as _cl
        tamanho = _cl.tamanho_texto(modelo)
    except Exception:
        tamanho = ""
    base = ("Pra comparar sem ilusao, Senhor: o reel "
            "afirma ~%s tokens/s com um Qwen de ~35B "
            "no NPU de um celular topo de linha — "
            "afirmacao do autor, nao confirmei. Aqui "
            "e o %s%s num PC de 8 GB sem NPU"
            % (_fmt(REEL_TOKENS_S), modelo,
               (" (%s)" % tamanho) if tamanho else ""))
    tokens_s = medicao.get("tokens_s")
    if tokens_s:
        return (base + ", medido a %s tokens/s. "
                "Local de verdade ja e isso: simples "
                "e privado aqui dentro, sem nuvem — "
                "igual ao reel eu nao prometo sem "
                "hardware pra isso." % _fmt(tokens_s))
    return (base + ". Sem contagem de tokens do "
            "Ollama eu nao invento a comparacao em "
            "tokens/s.")


def medir(pasta=None, gerador=None):
    """Mede de verdade (sincrono; quem chama na
    tela roda em thread). Devolve texto pronto."""
    try:
        import cerebro_local as _cl
    except Exception:
        return ("Tropecei medindo, Senhor — nao "
                "invento numero.")
    modelo = _modelo_conversa(pasta)
    resultado = _cl.medir_velocidade(
        modelo=modelo, gerador=gerador,
        pasta_dados=pasta)
    texto = resultado.get("texto") or ""
    if resultado.get("ok"):
        comp = texto_comparacao(
            resultado.get("medicao"))
        if comp:
            texto += "\n" + comp
        if modo_offline(pasta):
            texto += "\n[local/offline]"
    return texto


def texto_status(pasta=None):
    offline = modo_offline(pasta)
    partes = []
    if offline:
        partes.append(
            "To em modo offline, Senhor: so cerebro "
            "local, zero nuvem, selo [local/offline] "
            "na resposta. Se o local cair eu confesso "
            "e nao subo escondido — 'volta o modo "
            "normal' desfaz.")
    else:
        partes.append(
            "Modo normal, Senhor: local primeiro no "
            "simples, nuvem so se o local falhar ou "
            "a pergunta for dificil. 'Modo offline' "
            "fecha a nuvem de vez.")
    try:
        _ativo, _e_ativo = _padrao_atual(pasta)
        partes.append(
            "Modelo local ativo: %s%s."
            % (_ativo,
               " (escolha explicita do Senhor)"
               if _e_ativo.get("escolha_explicita")
               else ""))
    except Exception:
        pass
    medicao = None
    try:
        import cerebro_local as _cl
        medicao = _cl.carregar_estado(pasta).get(
            "ultima_medicao")
        if medicao:
            partes.append(_cl.texto_medicao(medicao))
            partes.append(texto_comparacao(medicao))
    except Exception:
        medicao = None
    if not medicao:
        partes.append(
            "Ainda nunca medi a velocidade do meu "
            "cerebro local, Senhor — diz 'mede teu "
            "cerebro local' que eu rodo a pergunta "
            "curta fixa e trago o numero real, sem "
            "inventar.")
    return "\n".join(p for p in partes if p)


def texto_candidatos(pasta=None):
    try:
        import cerebro_local as _cl
        catalogo = _cl.CATALOGO_MODELOS
    except Exception:
        return ("Nao consegui ler meu catalogo "
                "local agora, Senhor.")
    linhas = [
        "Candidatos leves pro teu PC de 8 GB, "
        "Senhor — proposta so, nada baixa sem teu "
        "sim:"]
    for modelo in ("qwen2.5:0.5b", "llama3.2:1b",
                   "qwen2.5:1.5b", "llama3.2:3b",
                   "qwen3.5:4b"):
        info = catalogo.get(modelo) or {}
        linhas.append(
            "- %s: ~%s MB de download (estimado), "
            "%s" % (modelo,
                    info.get("tamanho_mb", "?"),
                    info.get("para", "")))
    linhas.append(
        "Minha escolha: ficar no leve pra conversa "
        "e so testar o 1.5b se a medicao do atual "
        "mostrar folga. Modelo de 35B do reel nao "
        "cabe aqui — nao prometo igual.")
    return "\n".join(linhas)


def executar(pedido, pasta=None):
    tipo = (pedido or {}).get("tipo")
    if tipo == "local_first_negado":
        return ("Beleza, Senhor. Nao mudo o modo "
                "do cerebro nem meço agora.")
    if tipo == "offline_ligar":
        if modo_offline(pasta):
            return ("Ja to em modo offline, Senhor: "
                    "so cerebro local, zero nuvem. "
                    "[local/offline]")
        definir_offline(True, pasta=pasta)
        return ("Modo offline ligado, Senhor: "
                "conversa e tarefa simples so no "
                "cerebro local, zero chamada de "
                "nuvem, selo [local/offline] na "
                "resposta. Se o local cair eu "
                "confesso e nao subo escondido. "
                "A escolha fica salva entre "
                "reinicios; 'volta o modo normal' "
                "desfaz. [local/offline]")
    if tipo == "offline_desligar":
        if not modo_offline(pasta):
            return ("Ja to no modo normal, Senhor: "
                    "local primeiro, nuvem so se "
                    "precisar.")
        definir_offline(False, pasta=pasta)
        return ("Voltei ao modo normal, Senhor: "
                "local primeiro no simples, nuvem "
                "so se o local falhar ou a "
                "pergunta for dificil — selo diz "
                "quem respondeu e por que.")
    if tipo == "offline_status":
        if modo_offline(pasta):
            return ("To em modo offline, Senhor: "
                    "so cerebro local, zero nuvem. "
                    "[local/offline]")
        return ("To no modo normal, Senhor: local "
                "primeiro, nuvem de reserva.")
    if tipo == "cerebro_local_status":
        return texto_status(pasta)
    if tipo == "cerebro_local_candidatos":
        return texto_candidatos(pasta)
    if tipo == "cerebro_local_medir":
        return medir(pasta=pasta)
    if tipo == "modelo_15b_testar":
        return testar_15b(pasta=pasta)
    if tipo == "modelo_15b_usar":
        return usar_15b(
            pasta=pasta,
            por_um_dia=bool(
                pedido.get("por_um_dia")))
    if tipo == "modelo_leve_voltar":
        return voltar_leve(pasta=pasta)
    return None


# ---------------- teste do 1.5b (v7.29.2) ----------------
MODELO_TESTE = "qwen2.5:1.5b"
MODELO_PADRAO = "qwen2.5:0.5b"
PERGUNTA_MEDICAO = ("Responda em uma frase curta: "
                    "o que é um backup?")
PERGUNTA_SIMPLES = ("Responda em português, em uma "
                    "frase curta: qual é a capital "
                    "do Brasil?")
PERGUNTA_ABERTA = ("Responda em português, em duas "
                   "frases no máximo: como você "
                   "ajudaria o Senhor num dia "
                   "corrido?")


def _padrao_atual(pasta=None):
    try:
        import cerebro_local as _cl
        estado = _cl.carregar_estado(pasta)
        return (estado.get("modelo_escolhido")
                or MODELO_PADRAO), estado
    except Exception:
        return MODELO_PADRAO, {}


def _gerar(gerador, prompt, modelo, num_predict=80):
    if gerador is not None:
        return gerador(prompt, modelo)
    import cerebro_local as _cl
    return _cl.gerar_local(prompt, modelo,
                           timeout=120,
                           num_predict=num_predict)


def _rodar_modelo(modelo, gerador=None, leitor_ram=None):
    """Medicao + conversa simples + aberta curta,
    mesma pergunta pros dois modelos. Erro vira
    confissao no dict, nunca numero inventado."""
    import cerebro_local as _cl
    ram_antes = _cl.ram_livre_mb(leitor=leitor_ram)
    saida = {"modelo": modelo, "ok": False,
             "ram_antes_mb": ram_antes}
    try:
        med = _gerar(gerador, PERGUNTA_MEDICAO, modelo)
        simples = _gerar(gerador, PERGUNTA_SIMPLES,
                         modelo)
        aberta = _gerar(gerador, PERGUNTA_ABERTA,
                        modelo, num_predict=110)
    except Exception as exc:
        saida["erro"] = type(exc).__name__
        return saida
    saida.update({
        "ok": True,
        "tokens_s": (round(float(med["tokens_s"]), 2)
                     if med.get("tokens_s")
                     else None),
        "tokens": med.get("tokens"),
        "medicao_s": round(float(
            med.get("segundos") or 0), 2),
        "simples_s": round(float(
            simples.get("segundos") or 0), 2),
        "simples": (simples.get("texto") or "")[:300],
        "aberta_s": round(float(
            aberta.get("segundos") or 0), 2),
        "aberta": (aberta.get("texto") or "")[:400],
        "ram_depois_mb": _cl.ram_livre_mb(
            leitor=leitor_ram),
    })
    return saida


def _recomendacao(leve, maior):
    """Heuristica dita em voz alta: 1.5b so vale
    se responder simples em tempo de conversa e
    nao arrastar; qualidade quem julga e o
    Senhor lendo as respostas lado a lado."""
    if not maior.get("ok"):
        return ("manter o leve: o 1.5b nem "
                "completou o teste")
    if not leve.get("ok"):
        return ("o leve falhou no teste e o 1.5b "
                "respondeu; mesmo assim nao troco "
                "sozinho — decide, Senhor")
    ts = maior.get("tokens_s")
    if ts is not None and ts < 3.0:
        return ("manter o leve: 1.5b a %s tokens/s "
                "e conversa arrastada neste PC"
                % _fmt(ts))
    if (maior.get("simples_s") or 999) > 20:
        return ("manter o leve: o 1.5b demorou "
                "%s s so na pergunta simples"
                % _fmt(maior["simples_s"]))
    if not (maior.get("simples") or "").strip():
        return ("manter o leve: o 1.5b nao "
                "respondeu a simples")
    return ("o 1.5b aguentou o teste sem travar; "
            "se as respostas dele te agradarem "
            "mais, diz 'usa o modelo local 1.5b' "
            "— ate la o padrao continua o leve")


def _linha_modelo(r):
    if not r.get("ok"):
        return ("- %s: nao completou (%s) — sem "
                "numero inventado"
                % (r["modelo"], r.get("erro")
                   or "falhou"))
    ts = ("%s tokens/s" % _fmt(r["tokens_s"])
          if r.get("tokens_s")
          else "tokens/s nao informado pelo Ollama")
    ram = ""
    if r.get("ram_antes_mb") and r.get("ram_depois_mb"):
        ram = ("; RAM livre %d MB antes, %d MB "
               "depois" % (r["ram_antes_mb"],
                           r["ram_depois_mb"]))
    return ("- %s: %s (medicao em %s s); simples "
            "em %s s: \"%s\"; aberta em %s s: "
            "\"%s\"%s"
            % (r["modelo"], ts, _fmt(r["medicao_s"]),
               _fmt(r["simples_s"]), r["simples"],
               _fmt(r["aberta_s"]), r["aberta"], ram))


def testar_15b(pasta=None, baixador=None,
               gerador=None, deteccao=None,
               espaco_livre_mb=None,
               leitor_ram=None):
    """Baixa (se preciso) e compara 1.5b x 0.5b.
    Padrao NAO troca: so o Senhor troca depois."""
    import cerebro_local as _cl
    padrao_antes, _estado = _padrao_atual(pasta)
    deteccao = deteccao if deteccao is not None \
        else _cl.detectar_ollama()
    ja_tinha = _cl.modelo_instalado(
        MODELO_TESTE, deteccao.get("modelos"))
    if not ja_tinha:
        if espaco_livre_mb is None:
            try:
                espaco_livre_mb = shutil.disk_usage(
                    os.path.expanduser("~")).free \
                    // (1024 * 1024)
            except Exception:
                espaco_livre_mb = None
        # ~1 GB de download + folga pro Ollama
        # desempacotar sem apertar o disco.
        if espaco_livre_mb is not None and \
                espaco_livre_mb < 1500:
            return ("Nao baixei nada, Senhor: o "
                    "1.5b pede cerca de 1 GB e so "
                    "tem %d MB livres no disco. "
                    "Libera espaco que eu testo."
                    % espaco_livre_mb)
        baixar = baixador or (
            lambda: _cl.baixar_modelo(
                MODELO_TESTE, confirmado=True,
                deteccao=deteccao, pasta_dados=pasta,
                escolher=False))
        resultado = baixar()
        if not resultado.get("ok"):
            return ("Teste do 1.5b nao rolou, "
                    "Senhor — confesso sem inventar "
                    "numero: "
                    + (resultado.get("mensagem")
                       or "download falhou"))
    leve = _rodar_modelo(MODELO_PADRAO, gerador,
                         leitor_ram)
    maior = _rodar_modelo(MODELO_TESTE, gerador,
                          leitor_ram)
    rec = _recomendacao(leve, maior)
    padrao_depois, _e = _padrao_atual(pasta)
    with _LOCK:
        estado = carregar_estado(pasta)
        estado["ultimo_teste_15b"] = {
            "quando": datetime.now().isoformat(
                timespec="seconds"),
            "leve": leve, "maior": maior,
            "recomendacao": rec,
            "padrao_antes": padrao_antes,
            "padrao_depois": padrao_depois}
        _salvar_estado(estado, pasta)
    _diario("Teste do modelo local 1.5b",
            "comparado com o 0.5b; padrao mantido "
            "(%s); recomendacao: %s"
            % (padrao_depois, rec), pasta=pasta)
    return ("Teste do 1.5b pronto, Senhor — "
            "mesmas perguntas nos dois, aqui no "
            "PC:\n%s\n%s\nMinha recomendacao "
            "honesta: %s. O padrao continua %s; "
            "nao troquei nada sozinho. 'Usa o "
            "modelo local 1.5b' troca, 'volta o "
            "modelo local leve' desfaz."
            % (_linha_modelo(leve),
               _linha_modelo(maior), rec,
               padrao_depois))


def usar_15b(pasta=None, deteccao=None,
             agora=None, por_um_dia=False):
    import cerebro_local as _cl
    deteccao = deteccao if deteccao is not None \
        else _cl.detectar_ollama()
    if not _cl.modelo_instalado(
            MODELO_TESTE, deteccao.get("modelos")):
        return ("O 1.5b ainda nao ta baixado aqui, "
                "Senhor — diz 'testa o modelo "
                "local 1.5b' que eu baixo do "
                "Ollama oficial, comparo com o "
                "leve e so depois tu decide.")
    estado = _cl.carregar_estado(pasta)
    estado["modelo_escolhido"] = MODELO_TESTE
    estado["escolha_explicita"] = True
    estado["reduzido_por_lentidao"] = False
    _cl._salvar_estado(estado, pasta)
    # v7.29.3: um dia de teste com data guardada.
    # Depois de 24h ele pergunta UMA vez se mantem
    # ou volta (heartbeat) — nao volta sozinho sem
    # avisar, nao fica preso no lento.
    from datetime import timedelta
    inicio = agora or datetime.now()
    with _LOCK:
        meu = carregar_estado(pasta)
        meu["modelo_15b_desde"] = inicio.isoformat(
            timespec="seconds")
        meu["modelo_15b_avisar_em"] = (
            inicio + timedelta(hours=24)
        ).isoformat(timespec="seconds")
        meu["modelo_15b_aviso_feito"] = False
        meu["modelo_15b_por_um_dia"] = bool(
            por_um_dia)
        _salvar_estado(meu, pasta)
    _diario("Modelo local trocado pro 1.5b",
            "escolha explicita do Senhor%s; aviso "
            "de 24h armado"
            % (" por um dia" if por_um_dia else ""),
            pasta=pasta)
    return ("Pronto, Senhor: conversa local agora "
            "no %s, escolha tua guardada%s. Daqui "
            "a um dia eu pergunto uma vez se "
            "mantem ou volta — nao volto sozinho "
            "sem avisar. Se engasgar, 'volta o "
            "modelo local leve' desfaz na hora."
            % (MODELO_TESTE,
               " por um dia de teste"
               if por_um_dia else ""))


def aviso_24h_pendente(pasta=None, agora=None):
    """Texto do aviso de 24h ou None. So espia:
    quem entrega marca feito (heartbeat), pra
    madrugada/dorme nao gastar o aviso unico."""
    meu = carregar_estado(pasta)
    if meu.get("modelo_15b_aviso_feito"):
        return None
    quando = meu.get("modelo_15b_avisar_em")
    if not quando:
        return None
    try:
        limite = datetime.fromisoformat(quando)
    except Exception:
        return None
    if (agora or datetime.now()) < limite:
        return None
    # So avisa se o 1.5b continua sendo o ativo.
    padrao, _e = _padrao_atual(pasta)
    if padrao != MODELO_TESTE:
        return None
    return ("ja faz um dia no modelo local 1.5b, "
            "Senhor — mantem ele ou volta o leve? "
            "Diz 'usa o modelo local 1.5b' pra "
            "manter mais um dia ou 'volta o "
            "modelo local leve' pra desfazer. "
            "Nao volto sozinho sem teu sim.")


def marcar_aviso_24h(pasta=None):
    with _LOCK:
        meu = carregar_estado(pasta)
        meu["modelo_15b_aviso_feito"] = True
        _salvar_estado(meu, pasta)


def voltar_leve(pasta=None):
    import cerebro_local as _cl
    estado = _cl.carregar_estado(pasta)
    estado["modelo_escolhido"] = MODELO_PADRAO
    estado["escolha_explicita"] = False
    _cl._salvar_estado(estado, pasta)
    with _LOCK:
        meu = carregar_estado(pasta)
        for chave in ("modelo_15b_desde",
                      "modelo_15b_avisar_em",
                      "modelo_15b_por_um_dia"):
            meu.pop(chave, None)
        meu["modelo_15b_aviso_feito"] = True
        _salvar_estado(meu, pasta)
    _diario("Modelo local voltou pro leve",
            "escolha do Senhor", pasta=pasta)
    return ("Voltei pro leve, Senhor: conversa "
            "local no %s, rapido como antes. O "
            "1.5b continua baixado pra quando "
            "quiser testar de novo."
            % MODELO_PADRAO)
