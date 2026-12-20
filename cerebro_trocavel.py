# cerebro_trocavel.py — Ultron v7.9.2 (base v7.9.1)
# v7.9.2: failover leve (failover_leve.py, ideia
# surrupiada com credito do FreeLLMAPI MIT, sem
# servico separado): comandos locais 'quem
# respondeu' e 'limites dos cerebros' (parafrases/
# typos, conversa comum nao roubada); sensivel
# so no local, mesmo com motor gratuito fixado.
# v7.9.1 (Senhor escolheu 'Cerebro trocavel,
# memoria local', ideia surrupiada com credito do
# OpenBot, reel do @marcelot.delima; nenhum codigo
# de terceiros): habilidades (skills) e memoria sao
# arquivos locais dele, no PC dele — trocar de
# motor nunca reconstroi nem perde nada disso. O
# motor e peca trocavel em segundos sobre a escada
# que ja existia (cerebro.py): local deterministico
# -> Llama/Ollama local -> nuvem gratis, Nemotron
# (NVIDIA) de reserva de codigo/raciocinio. Este
# modulo e so a camada fina: comando local de
# troca/consulta (sem cerebro), escolha manual
# persistente fora do zip, estado honesto dos
# motores (vivo so com sonda que respondeu) e a
# trava de rascunho (nada gerado por cerebro sai
# sem o sim dele). Failover, orcamento, selo e
# trava de sensivel continuam em cerebro.py.
import json
import os
import re
import unicodedata

CREDITO = ("Ideia surrupiada com crédito do OpenBot "
           "(reel do @marcelot.delima) — nenhum "
           "código de terceiros; habilidades e "
           "memória são arquivos locais seus, o "
           "cérebro é só o motor trocável.")

# Motor canonico -> rotulo curto pro Senhor.
MOTORES = {
    "ollama": "Llama daqui de casa (local)",
    "groq": "Groq (nuvem grátis)",
    "gemini": "Gemini (nuvem grátis)",
    "nvidia": "Nemotron (reserva NVIDIA)",
    "openrouter": "OpenRouter (reserva grátis)",
    "grok": "Grok (xAI, só crédito grátis)",
}
ORDEM_MOTORES = ("ollama", "groq", "gemini",
                 "nvidia", "openrouter", "grok")
RESERVAS_TESTE = ("nvidia", "openrouter", "grok")
# v7.9.2: todos os de nuvem sao gratuitos/teste.
GRATUITOS = ("groq", "gemini", "nvidia", "openrouter", "grok")

_ALIASES = {
    "llama": "ollama", "lama": "ollama",
    "ollama": "ollama", "olama": "ollama",
    "local": "ollama", "do pc": "ollama",
    "daqui de casa": "ollama",
    "groq": "groq", "groque": "groq",
    "gemini": "gemini", "gemine": "gemini",
    "jemini": "gemini",
    "nemotron": "nvidia", "nemotrom": "nvidia",
    "nvidia": "nvidia", "envidia": "nvidia",
    "openrouter": "openrouter",
    "open router": "openrouter",
    "openruter": "openrouter",
    "grok": "grok", "xai": "grok", "x ai": "grok",
}
_AUTO = ("automatico", "automatica", "auto",
         "automatico de novo")
_CEREBRO = r"(?:cerebro|cerebo|selebro|cerebroo|motor|ia)"
_TROCA = (r"(?:troca|troque|trocar|muda|mude|mudar|"
          r"poe|por|coloca|colocar|fixa|fixar|deixa|"
          r"deixe|usa|use|usar|quero|bota|botar|"
          r"passa|passar|volta|voltar)")


def _sem_acento(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)
                   ).lower().strip()


def _limpar(texto):
    t = _sem_acento(texto).strip(" .!?")
    t = re.sub(r"^(ei |oi )?(ultron[ ,]+)?", "", t)
    t = re.sub(r"[, ]+(por favor|pra mim|para mim|"
               r"agora|senhor|ai|pfv)$", "", t)
    return t.strip(" .!?")


def motor_de_alias(nome):
    return _ALIASES.get(_limpar(nome))


def reconhecer(texto):
    """Comando local de cerebro trocavel (v7.9.1),
    ancorado: conversa comum ('meu cerebro ta
    cansado', 'vi um llama no zoologico') nao vira
    ordem. Devolve dict ou None."""
    t = _limpar(texto)
    if not t:
        return None
    aliases = "|".join(sorted(
        (re.escape(a) for a in _ALIASES),
        key=len, reverse=True))
    auto = "|".join(_AUTO)
    # v7.9.2: quem respondeu (ancorado; 'quem
    # respondeu a carta' nao rouba conversa).
    if re.fullmatch(
            r"quem (?:me |foi que )?respondeu"
            r"(?: por ultimo| agora| dessa vez| ai)?", t) \
            or re.fullmatch(
            r"(?:qual|que) " + _CEREBRO +
            r" respondeu(?: por ultimo| agora)?", t) \
            or t in ("quem respondeu por ultimo",
                     "quem foi que respondeu",
                     "quem respondeu ai",
                     "qual cerebro respondeu"):
        return {"tipo": "cerebro_trocavel",
                "acao": "quem_respondeu"}
    # v7.9.2: limites/custos dos cerebros.
    if re.fullmatch(
            r"(?:mostra|mostre|mostrar|abre|abra|abrir|"
            r"quero ver|ve|ver)? ?(?:os |as )?"
            r"(?:limites?|custos?)(?: e custos?)?"
            r"(?: dos| das| de| do)? ?"
            r"(?:cerebros|cerebos|motores|provedores|ias)?",
            t) and ("limite" in t or "custo" in t) \
            and any(w in t for w in (
                "cerebro", "cerebo", "motor",
                "provedor", "limites", "custos")) \
            or t in ("limites dos cerebros",
                     "limite dos cerebros",
                     "limites dos motores",
                     "limites e custos",
                     "quanto falta de limite"):
        return {"tipo": "cerebro_trocavel",
                "acao": "limites", "abrir": True}
    # Como funciona: explica, nao troca.
    if re.fullmatch(
            r"(?:como|o que e|oque e|que e) (?:funciona |"
            r"troca |trocar |muda |mudar |e |eh )?"
            r"(?:o |a )?" + _CEREBRO +
            r"(?: trocavel| automatico)?", t) or \
            re.fullmatch(r"como (?:troco|mudo|fixo) "
                         r"(?:o |a )?" + _CEREBRO, t):
        return {"tipo": "cerebro_trocavel",
                "acao": "como"}
    # Negacao: respeita, nao troca.
    m = re.fullmatch(
        r"nao (?:quero|troca|troque|muda|mude|poe|"
        r"coloca|fixa|deixa|usa|use|volta|volte)? ?"
        r"(?:o |a )?(?:" + _CEREBRO + r" )?"
        r"(?:pra|para|pro|em|no|na)? ?(" + aliases +
        r"|" + auto + r")", t)
    if m:
        alvo = m.group(1)
        return {"tipo": "cerebro_trocavel",
                "acao": "negacao",
                "motor": motor_de_alias(alvo) or "auto"}
    # Qual ta usando / qual e o motor atual.
    if re.fullmatch(
            r"(?:qual|que|quem) " + _CEREBRO +
            r"(?: voce| vc| tu)? (?:ta|esta|tava|"
            r"usando|usa|usou|e|eh|atual|ativo|"
            r"fixado|escolhido)(?: usando| usa| agora)?"
            r"(?:\?)?", t) or t in (
            "qual cerebro", "que cerebro",
            "cerebro atual", "motor atual",
            "qual motor", "que motor ta usando",
            "qual cerebro ta usando",
            "qual cerebro esta usando",
            "que cerebro voce usa",
            "qual ia ta usando"):
        return {"tipo": "cerebro_trocavel",
                "acao": "qual"}
    # Motores vivos/mortos.
    if re.fullmatch(
            r"(?:motores|cerebros) (?:vivos|mortos|"
            r"vivos e mortos|ligados|funcionando)", t) \
            or re.fullmatch(
            r"(?:quais|que) (?:motores|cerebros) "
            r"(?:tao|estao|ta|esta) (?:vivos|mortos|"
            r"ligados|funcionando)", t) or t in (
            "motores vivos", "cerebros vivos",
            "status dos motores",
            "status dos cerebros",
            "estado dos motores"):
        return {"tipo": "cerebro_trocavel",
                "acao": "vivos"}
    # Abrir a tela Cerebro.
    if re.fullmatch(
            r"(?:abre|abra|abrir|mostra|mostre|mostrar|"
            r"quero ver) (?:a )?(?:tela (?:do |de )?)?"
            + _CEREBRO, t) or t in (
            "tela cerebro", "tela do cerebro"):
        return {"tipo": "cerebro_trocavel",
                "acao": "abrir"}
    # Voltar ao automatico.
    if re.fullmatch(
            _TROCA + r" (?:o |a )?(?:" + _CEREBRO +
            r" )?(?:pra|para|pro|em|no|na|de volta (?:pra|para|ao))? ?"
            r"(?:" + auto + r")", t) or t in (
            "cerebro automatico", "modo automatico",
            "volta pro automatico",
            "voltar ao automatico"):
        return {"tipo": "cerebro_trocavel",
                "acao": "automatico"}
    # Fixar um motor: 'troca o cerebro pra llama',
    # 'fixa no gemini', 'usa o nemotron', 'cerebro
    # groq'. Exige verbo de troca ou a palavra
    # cerebro/motor junto do nome — nome solto em
    # conversa nao rouba.
    m = re.fullmatch(
        _TROCA + r" (?:o |a )?(?:" + _CEREBRO +
        r" )?(?:pra|para|pro|em|no|na)? ?(" + aliases +
        r")", t)
    if m:
        return {"tipo": "cerebro_trocavel",
                "acao": "fixar",
                "motor": motor_de_alias(m.group(1))}
    m = re.fullmatch(
        _CEREBRO + r" (?:fixo |fixado )?(?:em |no |na )?"
        r"(" + aliases + r")", t)
    if m:
        return {"tipo": "cerebro_trocavel",
                "acao": "fixar",
                "motor": motor_de_alias(m.group(1))}
    return None


# ------------------------------------------------ escolha --
def caminho_estado(pasta=None):
    env = os.environ.get("ULTRON_CEREBRO_MOTOR_ESTADO")
    if env:
        return env
    base = pasta or os.path.dirname(
        os.path.abspath(__file__))
    return os.path.join(
        base, "cerebro_motor_estado.json")


def salvar_escolha(modo, motor, pasta=None):
    """Escolha fora do zip (estado local, na lista
    NUNCA_SOBRESCREVER do atualizador) + espelho na
    memoria dele (modo_cerebro/cerebro_ativo de
    sempre). Memoria/habilidades nao sao tocadas."""
    modo = modo if modo in ("auto", "escolha",
                            "local") else "auto"
    motor = motor if motor in MOTORES else "ollama"
    dados = {"modo_cerebro": modo,
             "cerebro_ativo": motor}
    try:
        caminho = caminho_estado(pasta)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(tmp, caminho)
    except Exception:
        pass
    try:
        from memoria import (carregar_memoria,
                             salvar_memoria)
        memoria = carregar_memoria() or {}
        memoria.update(dados)
        salvar_memoria(memoria)
    except Exception:
        pass
    return dados


def carregar_escolha(pasta=None):
    """(modo, motor) salvos; padrao automatico."""
    try:
        with open(caminho_estado(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f) or {}
        modo = dados.get("modo_cerebro")
        motor = dados.get("cerebro_ativo")
        if modo in ("auto", "escolha", "local") and \
                motor in MOTORES:
            return modo, motor
    except Exception:
        pass
    return None


def aplicar_escolha(janela, pasta=None):
    """Restart/update: reaplica a escolha salva na
    janela (se houver). Devolve (modo, motor) ou
    None sem escolha salva (vale a memoria)."""
    escolha = carregar_escolha(pasta)
    if escolha is None or janela is None:
        return escolha
    janela.modo_cerebro, janela.cerebro_ativo = escolha
    return escolha


def rotulo_motor(motor):
    return MOTORES.get(motor, str(motor or "cérebro"))


def texto_qual(modo, motor, usado=None):
    if modo == "auto":
        base = ("Automático, Senhor: escada local → "
                "Llama daqui de casa → nuvem grátis, "
                "Nemotron de reserva. ")
        if usado:
            base += ("Quem respondeu por último: %s."
                     % rotulo_motor(usado))
        else:
            base += "O selo na Conversa diz quem respondeu."
        return base
    if modo == "local":
        return ("Só no seu PC, Senhor: %s. Sem nuvem."
                % rotulo_motor("ollama"))
    return ("Fixado no %s, Senhor. Se ele morrer, "
            "desço a escada e confesso — 'troca o "
            "cérebro pra automático' volta ao normal."
            % rotulo_motor(motor))


def executar(pedido, janela=None, diagnostico=None,
             usado=None, pasta=None):
    """Executa o comando reconhecido. Devolve
    (texto_curto, acao_dict). Fixar/automatico
    mexem na janela (se houver) e persistem; qual/
    vivos so leem. Nenhum motor e chamado aqui."""
    pedido = pedido or {}
    acao_nome = pedido.get("acao")
    modo = getattr(janela, "modo_cerebro", "auto") \
        or "auto"
    motor = getattr(janela, "cerebro_ativo",
                    "ollama") or "ollama"
    if acao_nome == "quem_respondeu":
        try:
            import failover_leve as _fo
            texto = _fo.texto_quem_respondeu(
                usado=usado, pasta=pasta)
        except Exception:
            texto = texto_qual(modo, motor, usado=usado)
        return (texto, {"tipo": "cerebro_trocavel",
                        "acao": "quem_respondeu",
                        "motor": usado})
    if acao_nome == "limites":
        try:
            import failover_leve as _fo
            texto = _fo.texto_limites(pasta=pasta)
        except Exception:
            texto = ("Abre a tela Cérebro, Senhor: "
                     "limites e custos lá, sem "
                     "inventar número.")
        return (texto, {"tipo": "cerebro_trocavel",
                        "acao": "limites",
                        "abrir": True})
    if acao_nome == "como":
        return ("Na tela Cérebro (Configurações → "
                "Cérebro → Cérebros) tem os motores "
                "vivos/mortos e os botões pra fixar um "
                "ou voltar ao Automático, Senhor. Ou "
                "diz 'troca o cérebro pra llama'. "
                "Memória e habilidades ficam aqui no "
                "seu PC, trocar motor não perde nada.",
                {"tipo": "cerebro_trocavel",
                 "acao": "como"})
    if acao_nome == "negacao":
        alvo = pedido.get("motor")
        nome = ("automático" if alvo == "auto"
                else rotulo_motor(alvo))
        return ("Tá bom, Senhor: não troco pra %s. "
                "Fica como está." % nome,
                {"tipo": "cerebro_trocavel",
                 "acao": "negacao", "motor": alvo})
    if acao_nome == "qual":
        return (texto_qual(modo, motor, usado=usado),
                {"tipo": "cerebro_trocavel",
                 "acao": "qual", "modo": modo,
                 "motor": motor})
    if acao_nome == "vivos":
        if diagnostico is None:
            return ("Abre a tela Cérebro, Senhor: lá "
                    "eu confiro motor por motor e "
                    "mostro vivo/morto sem fingir.",
                    {"tipo": "cerebro_trocavel",
                     "acao": "vivos", "abrir": True})
        return (texto_motores(diagnostico, modo, motor,
                              usado=usado),
                {"tipo": "cerebro_trocavel",
                 "acao": "vivos"})
    if acao_nome == "abrir":
        return ("Abrindo a tela Cérebro, Senhor: "
                "motores vivos/mortos e troca manual "
                "lá dentro.",
                {"tipo": "cerebro_trocavel",
                 "acao": "abrir", "abrir": True})
    if acao_nome == "automatico":
        if janela is not None:
            janela.modo_cerebro = "auto"
        salvar_escolha("auto", motor, pasta=pasta)
        return ("Cérebro no automático, Senhor. "
                "Memória e habilidades intactas aqui "
                "no PC.",
                {"tipo": "cerebro_trocavel",
                 "acao": "automatico", "modo": "auto",
                 "motor": motor})
    if acao_nome == "fixar":
        alvo = pedido.get("motor")
        if alvo not in MOTORES:
            return ("Esse motor eu não conheço, "
                    "Senhor. Tem Llama, Groq, Gemini, "
                    "Nemotron e OpenRouter.",
                    {"tipo": "cerebro_trocavel",
                     "acao": "fixar", "motor": alvo})
        if janela is not None:
            janela.modo_cerebro = "escolha"
            janela.cerebro_ativo = alvo
        salvar_escolha("escolha", alvo, pasta=pasta)
        extra = ""
        if alvo in GRATUITOS:
            extra = (" Dado sensível (WhatsApp, "
                     "e-mail, agenda, segredo, arquivo "
                     "pessoal) nunca vai pra provedor "
                     "gratuito: aí só o local responde "
                     "e eu confesso.")
        return ("Fixado no %s, Senhor. Se ele "
                "morrer, outro assume com o mesmo "
                "contexto e eu confesso a troca.%s"
                % (rotulo_motor(alvo), extra),
                {"tipo": "cerebro_trocavel",
                 "acao": "fixar", "modo": "escolha",
                 "motor": alvo})
    return ("Não entendi esse comando de cérebro, "
            "Senhor.", {"tipo": "cerebro_trocavel",
                        "acao": acao_nome})


# ------------------------------------------------ motores --
def estado_motor(item):
    """Vivo so com sonda que respondeu (ok/pronto).
    Chave salva sem teste = nao testado, nunca vivo
    fingido. O resto = morto/indisponivel."""
    estado = (item or {}).get("estado") or ""
    if estado in ("ok", "pronto"):
        return "vivo"
    if estado == "chave_salva":
        return "não testado"
    if estado == "sem_chave":
        return "sem chave"
    if estado in ("parado", "sem_modelo"):
        return "morto"
    if estado == "erro":
        return "morto"
    return "não testado"


def motores_vivos(diagnostico, modo="auto",
                  motor="ollama", usado=None):
    """Lista honesta por motor, na ordem da escada."""
    diag = diagnostico or {}
    lista = []
    for provedor in ORDEM_MOTORES:
        item = diag.get(provedor) or {}
        lista.append({
            "motor": provedor,
            "rotulo": rotulo_motor(provedor),
            "estado": estado_motor(item),
            "utilizavel": bool(item.get("utilizavel")),
            "modelo": item.get("modelo") or "",
            "fixado": modo == "escolha"
                      and motor == provedor,
            "em_uso": usado == provedor,
            "texto": item.get("texto") or "",
        })
    return lista


def texto_motores(diagnostico, modo="auto",
                  motor="ollama", usado=None):
    partes = []
    for m in motores_vivos(diagnostico, modo, motor,
                           usado=usado):
        marca = {"vivo": "● vivo",
                 "morto": "○ morto",
                 "sem chave": "○ sem chave",
                 "não testado": "? não testado"}[
                     m["estado"]]
        extra = ""
        if m["fixado"]:
            extra = " (fixado)"
        elif m["em_uso"]:
            extra = " (respondeu por último)"
        curto = {"ollama": "Llama (local)",
                 "groq": "Groq", "gemini": "Gemini",
                 "nvidia": "Nemotron",
                 "openrouter": "OpenRouter"}[
                     m["motor"]]
        partes.append("%s: %s%s" % (curto, marca,
                                    extra))
    return ("Motores, Senhor — " + "; ".join(partes)
            + ". Vivo só quem respondeu na sonda.")


def ordem_com_fixado(ordem, fixado, decisao=None):
    """Fixado primeiro, resto na escada. Segredo:
    ordem vazia. Sensivel/privado: reserva de
    teste/gratis fora SEMPRE, mesmo fixada (quem
    chama confessa com aviso_fixado_barrado)."""
    ordem = list(ordem or [])
    decisao = decisao or {}
    if decisao.get("destino") == "nenhum":
        return []
    if decisao.get("sensivel") or \
            decisao.get("privado"):
        ordem = [i for i in ordem if i[0] == "ollama"]
    if fixado:
        ordem = sorted(
            ordem, key=lambda i: 0 if i[0] == fixado
            else 1)
    return ordem


def aviso_fixado_barrado(fixado, decisao=None):
    decisao = decisao or {}
    if fixado in GRATUITOS and (
            decisao.get("sensivel")
            or decisao.get("privado")):
        return ("Isso é sensível, Senhor: não mando "
                "pro %s fixado (gratuito). Só o "
                "local responde isso."
                % rotulo_motor(fixado))
    return ""


def aviso_fixado_morto(falhas, fixado, usado=None):
    """Fixado morreu e outro assumiu: confessa
    curto, nomeando os dois. Sem troca, ''."""
    if not fixado or not usado or usado == fixado:
        return ""
    tentadas = [f for f in (falhas or [])
                if isinstance(f, dict)
                and not f.get("previa")
                and f.get("provedor") == fixado]
    previas = [f for f in (falhas or [])
               if isinstance(f, dict)
               and f.get("provedor") == fixado]
    if not tentadas and not previas:
        return ""
    # v7.19.3: selo de uma linha so; o aviso de
    # troca nao repete a mesma historia depois.
    return ("☁ %s fixado não respondeu; respondeu "
            "%s, Senhor."
            % (rotulo_motor(fixado),
               rotulo_motor(usado)))[:90]


# ------------------------------------------------ rascunho --
# Nada gerado por cerebro (mensagem, post, e-mail,
# upload) sai sem revisao + sim dele. WhatsApp e
# upload GitHub ja tinham pendencia propria; esta
# e a trava generica, no mesmo espirito.
def preparar_rascunho(tipo, destino, texto,
                      motor=None):
    texto = str(texto or "").strip()
    if not texto:
        return {"ok": False, "estado": "sem_texto",
                "mensagem": ("Rascunho vazio, Senhor — "
                             "não preparo envio sem "
                             "texto pra revisar.")}
    selo = (" Gerado pelo %s." % rotulo_motor(motor)
            if motor else "")
    return {
        "ok": True, "estado": "aguardando_sim",
        "tipo": str(tipo or "mensagem"),
        "destino": str(destino or ""),
        "texto": texto, "motor": motor,
        "precisa_confirmar": True,
        "mensagem": (
            "Rascunho pra sua revisão, Senhor — "
            "nada foi enviado.%s\nPara: %s\n"
            "Texto exato:\n\"%s\"\n"
            "Diz 'sim' que eu envio; 'não' descarta."
            % (selo, destino or "(destino a "
               "confirmar)", texto)),
    }


def aprovar_rascunho(rascunho, sim_explicito,
                     enviador=None):
    """So com sim explicito chama o enviador (uma
    vez). Sem sim/enviador: zero envio, confessa."""
    if not sim_explicito:
        return {"ok": False, "estado": "sem_sim",
                "mensagem": ("Sem o seu sim eu não "
                             "envio nada, Senhor. "
                             "O rascunho fica só "
                             "preparado.")}
    rascunho = rascunho or {}
    if rascunho.get("estado") != "aguardando_sim":
        return {"ok": False, "estado": "sem_rascunho",
                "mensagem": ("Não tem rascunho "
                             "esperando revisão, "
                             "Senhor.")}
    if enviador is None:
        return {"ok": False, "estado": "sem_canal",
                "mensagem": ("Aprovado, Senhor, mas "
                             "não tenho canal de "
                             "envio ligado pra isso "
                             "— não juro envio.")}
    try:
        enviado = bool(enviador(
            rascunho.get("destino"),
            rascunho.get("texto")))
    except Exception:
        enviado = False
    if not enviado:
        return {"ok": False, "estado": "falhou",
                "mensagem": ("Tentei enviar e não "
                             "confirmou, Senhor — "
                             "não juro envio.")}
    return {"ok": True, "estado": "enviado",
            "mensagem": ("Enviado, Senhor — do jeito "
                         "exato que o senhor "
                         "revisou e aprovou.")}
