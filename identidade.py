# identidade.py — Ultron v7.6.3 (base v7.6.2)
# v7.6.3: quem esta falando so com certeza alta de
# verdade — limiar novo (Yasmin 45/demais 50) com
# penalidade de luz baixa e qualidade do rosto da
# identidade atual; escuro/fraco = ninguem nomeado.
# v7.4.2 (print 19:54): "me chame de senhor e nao
# carlos" virou nome "Senhor E Nao Carlos" — o parser
# engolia a negacao inteira. Agora tratamento e
# separado do nome cadastrado: extrai so o pedido
# ("Senhor"), a negacao nunca entra, nome gravado
# errado migra pra tratamento Senhor com o nome
# Carlos preservado (rosto/cadastro intactos), e
# aviso/resposta usa "Senhor" no vocativo.
# v7.4.1: nome de rosto so com certeza alta pra
# QUALQUER nome (outra pessoa virou "Carlos" na foto
# dele): Carlos/Yasmin/outro fraco, sem confianca ou
# em cooldown pos-correcao nao conta como quem esta
# na camera. "Na duvida e o dono" vale so pro
# tratamento de quem digita, nao pra rotular rosto.
# v7.3.7: Yasmin so com certeza alta tambem aqui.
# Identidade do dono ancorada no nucleo (print do Carlos:
# o Ultron chamou ele de "Yasmin" na Conversa). Regras:
#   - o nome do dono fica FIXO no nucleo da memoria
#     (dados["identidade_dono"] + campo dono_nome do no
#     Nucleo Ultron + no do dono marcado dono=True);
#   - so muda se ele pedir EXPLICITAMENTE ("meu nome e X",
#     "me chama de X") -- aprender da conversa citando outra
#     pessoa ("Yasmin e minha filha") nunca troca o dono;
#   - o contexto de identidade vai em TODO cerebro (prompt
#     completo e curto, bloco core da memoria);
#   - rede de seguranca: se a resposta do cerebro chamar
#     quem esta falando pelo nome errado (vocativo), corrige
#     antes de mostrar -- mencao legitima a outra pessoa
#     ("a Yasmin e sua filha") nao e mexida;
#   - webcam: rosto reconhecido diz quem esta falando
#     (rosto.py grava identidade_atual.json; aqui le com
#     validade curta). Reconhecido como outra pessoa
#     cadastrada -> trata pelo nome dela; desconhecido, sem
#     camera ou reconhecimento velho -> dono, sem inventar.
# Sem Qt, sem efeito colateral ao importar.
import json
import os
import re
import time
import unicodedata
from datetime import date

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
NOME_DONO_PADRAO = "Carlos"
VALIDADE_ROSTO_S = 180   # reconhecimento vale 3 min


def _normalizar(texto):
    t = unicodedata.normalize("NFD", str(texto or "").lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", t).strip()


def _carregar_dados():
    caminho = os.environ.get("ULTRON_MEMORIA") or \
        os.path.join(PASTA_ULTRON, "memoria_ultron.json")
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _lembrancas(dados):
    return [l for l in (dados or {}).get("lembrancas", [])
            if isinstance(l, dict)]


def _eh_nucleo(lem):
    return lem.get("id") == "nucleo-ultron" or _normalizar(
        lem.get("titulo", "")) in (
            "nucleo", "nucleo ultron", "ultron")


def _no_dono(dados):
    """No do dono na memoria: marcado dono=True, ou o no
    'Carlos' antigo (antes da ancora existir)."""
    for lem in _lembrancas(dados):
        if lem.get("dono") and lem.get(
                "status", "ativa") == "ativa":
            return lem
    for lem in _lembrancas(dados):
        if lem.get("status", "ativa") != "ativa":
            continue
        nomes = [lem.get("titulo", "")] + list(
            lem.get("aliases") or [])
        if any(_normalizar(n) == "carlos" for n in nomes):
            return lem
    return None


def nome_dono(dados=None):
    """Nome de tratamento do dono (fixo no nucleo)."""
    if dados is None:
        dados = _carregar_dados()
    ident = (dados or {}).get("identidade_dono") or {}
    nome = str(ident.get("nome") or "").strip()
    if nome and not tratamento_errado_gravado(nome) \
            and _normalizar(nome) not in (
                "senhor", "senhora"):
        return nome
    nucleo = next((l for l in _lembrancas(dados)
                   if _eh_nucleo(l)), None)
    if nucleo and str(nucleo.get("dono_nome") or "").strip():
        return str(nucleo["dono_nome"]).strip()
    dono = _no_dono(dados)
    if dono and str(dono.get("titulo") or "").strip():
        return str(dono["titulo"]).strip().split()[0]
    return NOME_DONO_PADRAO


# ----------------------------------------------------------
# Tratamento pedido (v7.4.2): "me chame de senhor e nao
# carlos" = tratamento "Senhor", nome cadastrado continua
# Carlos. A negacao NUNCA vira parte do nome/tratamento.
_TRATAMENTO_ERRADO = re.compile(
    r"^(senhor|senhora)( e)? nao( o| a)? [a-z]+$")
_NAO_TRATAMENTO = {
    "volta", "novo", "quando", "se", "pra", "para",
    "depois", "ai", "aqui", "mais", "menos", "logo",
    "cedo", "tarde", "nada", "ninguem", "alguem",
    "voce", "vc", "eu", "ele", "ela", "isso", "disso",
    "disso", "disto", "daquilo", "assim", "desse",
    "dessa", "deste", "desta", "por", "favor",
}


def _limpar_tratamento(bruto):
    """Candidato a tratamento limpo ou None. Corta a
    negacao e o resto da frase: 'senhor e nao carlos'
    -> 'Senhor'; 'duda, nao carlos' -> 'Duda'."""
    t = str(bruto or "").strip(" .!?,;:\"'")
    # corta tudo a partir da negacao / conectivo de resto
    t = re.split(
        r"\s+(?:e\s+)?n[aã]o\b.*$", t,
        flags=re.IGNORECASE)[0]
    t = re.split(
        r"\s+(?:por favor|a partir de agora|sempre|"
        r"quando|porque|pois|viu|ta|tá)\b.*$", t,
        flags=re.IGNORECASE)[0]
    t = re.sub(r"^(?:o|a|os|as|um|uma)\s+", "", t,
               flags=re.IGNORECASE).strip(" .!?,;:")
    if not t:
        return None
    palavras = t.split()
    if len(palavras) > 3:
        return None
    if _normalizar(palavras[0]) in _NAO_TRATAMENTO:
        return None
    if any(not re.fullmatch(r"[A-Za-zÀ-ú'’-]+", w)
           for w in palavras):
        return None
    if _normalizar(t) in ("senhor", "senhora"):
        return _normalizar(t).capitalize()
    if t == t.lower():
        t = " ".join(w[:1].upper() + w[1:]
                     for w in palavras)
    return t


def extrair_pedido_tratamento(texto):
    """'me chame de senhor e nao carlos' (frase exata
    dele) e parafrases -> {'tratamento': 'Senhor'}.
    Conversa comum ('me chama de volta', 'me chama
    quando chegar', 'nao me chame de carlos' sem dizer
    como chamar) -> None, nao rouba nem inventa."""
    original = str(texto or "").strip()
    if not original or len(original) > 90:
        return None
    t = re.sub(r"^(?:ei|oi|ola|olá|hey|ultron)[, ]+",
               "", original, flags=re.IGNORECASE).strip()
    t = t.strip(" .!?")
    # "nao me chame de Carlos, me chame de senhor"
    m = re.match(
        r"^(?:n[aã]o|nunca)\s+(?:me\s+)?"
        r"(?:chame|chama|chamar|trate|trata)\s+"
        r"(?:de\s+)?.+?[,;]?\s+(?:me\s+)?"
        r"(?:chame|chama|trate|trata)\s+"
        r"(?:de\s+|como\s+)?(.+)$", t, re.IGNORECASE)
    if not m:
        # "me chame de senhor e nao carlos" e cia.
        m = re.match(
            r"^(?:me\s+(?:chame|chama)|pode\s+me\s+"
            r"(?:chamar|tratar)|quero\s+que\s+me\s+"
            r"(?:chame|chama|trate)|quero\s+ser\s+"
            r"(?:chamado|tratado)|me\s+trate|me\s+"
            r"trata|meu\s+apelido\s+(?:é|e))\s+"
            r"(?:de\s+|como\s+)?(.+)$", t, re.IGNORECASE)
    if not m:
        return None
    tratamento = _limpar_tratamento(m.group(1))
    if not tratamento:
        return None
    return {"tratamento": tratamento}


def tratamento_errado_gravado(valor):
    """'Senhor E Nao Carlos' gravado pela v7.4.1 ->
    'Senhor'; qualquer outro valor -> None."""
    norm = _normalizar(valor).strip(" .!?,")
    if _TRATAMENTO_ERRADO.match(norm):
        return norm.split()[0].capitalize()
    return None


def tratamento_dono(dados=None):
    """Como chamar o dono: 'Senhor' se ele pediu (ou
    modo formal), outro tratamento gravado, ou None
    (chama pelo nome cadastrado). Nome errado gravado
    conta como 'Senhor' mesmo antes da migracao."""
    if dados is None:
        dados = _carregar_dados()
    dados = dados or {}
    gravado = str(dados.get("tratamento_nome")
                  or "").strip()
    if gravado:
        return (tratamento_errado_gravado(gravado)
                or _limpar_tratamento(gravado)
                or gravado)
    ident = dados.get("identidade_dono") or {}
    for valor in (ident.get("tratamento"),
                  ident.get("nome")):
        errado = tratamento_errado_gravado(valor)
        if errado:
            return errado
        if _normalizar(valor) in ("senhor", "senhora"):
            return _normalizar(valor).capitalize()
    # v7.12.1 (print real: "Boa tarde, Carlos"):
    # ordem dele e "Senhor" — padrao, nao excecao.
    # So um tratamento gravado diferente manda.
    return "Senhor"


def nome_para_chamar(dados=None, falando=None):
    """Vocativo certo pra quem esta falando: outra
    pessoa reconhecida pelo nome dela (Yasmin rosa
    intacto); o dono pelo tratamento pedido
    ('Senhor'), senao pelo nome cadastrado."""
    if dados is None:
        dados = _carregar_dados()
    dono = nome_dono(dados)
    if falando and _normalizar(falando) not in (
            _normalizar(dono), "carlos", "senhor",
            "senhora"):
        return falando
    return tratamento_dono(dados) or dono


def aplicar_tratamento_texto(texto, dados=None):
    """Troca o vocativo do dono ('..., Senhor.') pelo
    tratamento pedido ('..., Senhor.'). Mencao de
    verdade ('filha de Carlos', 'Carlos contou')
    fica intacta."""
    texto = str(texto or "")
    tratamento = tratamento_dono(dados)
    if not texto or not tratamento:
        return texto
    if _normalizar(tratamento) == "carlos":
        return texto
    alvos = ["Carlos"]
    if _normalizar(tratamento) in ("senhor", "senhora"):
        alvos.append("Duda")
    for alvo in alvos:
        n = re.escape(alvo)
        texto = re.sub(
            r",\s*" + n + r"(\s*[,!.—:])",
            lambda m: ", %s%s" % (tratamento, m.group(1)),
            texto)
        texto = re.sub(
            r"^(\s*(?:oi|olá|ola|opa|e aí|e ai|bom dia|"
            r"boa tarde|boa noite|então|entao|claro|"
            r"beleza|pronto|feito|entendi|desculpa|ok|"
            r"sim|não|nao)?\s*[,!]?\s*)" + n +
            r"(\s*[,!.—:])",
            lambda m: "%s%s%s" % (m.group(1), tratamento,
                                  m.group(2)),
            texto, flags=re.IGNORECASE)
        texto = re.sub(
            r"\b(claro|beleza|pronto|feito|entendi|"
            r"desculpa|pode|tá|ta|ok|sim|não|nao|opa|"
            r"oi|olá|ola|então|entao),\s*" + n +
            r"(\s*[,!.—:])",
            lambda m: "%s, %s%s" % (m.group(1),
                                    tratamento,
                                    m.group(2)),
            texto, flags=re.IGNORECASE)
    return texto


def _ancorar_nucleo(dados, nome):
    for lem in _lembrancas(dados):
        if _eh_nucleo(lem):
            lem["dono_nome"] = nome
            detalhe = "Centro da memória do Ultron. Dono: %s." \
                % nome
            if _normalizar(lem.get("detalhe", "")) != \
                    _normalizar(detalhe):
                lem["detalhe"] = detalhe
            return lem
    return None


def garantir_identidade_dono(dados):
    """Ancora a identidade no nucleo (migracao/abertura).
    Cria o no do dono se ainda nao existir, ligado depois
    pela religacao da memoria. Idempotente; nao troca nome
    ja ancorado por pessoa citada na conversa."""
    if not isinstance(dados, dict):
        return NOME_DONO_PADRAO
    ident = dados.get("identidade_dono")
    if not isinstance(ident, dict):
        ident = {}
        dados["identidade_dono"] = ident
    # v7.4.2 migracao segura: nome/tratamento errado
    # gravado ("Senhor E Nao Carlos") vira tratamento
    # "Senhor" e o nome cadastrado volta a ser Carlos.
    # Memoria aprendida, rosto e relacoes intactos.
    nucleo_tmp = next((l for l in _lembrancas(dados)
                       if _eh_nucleo(l)), None)
    dono_tmp = _no_dono(dados)
    errado = None
    for valor in (ident.get("nome"),
                  ident.get("tratamento"),
                  dados.get("tratamento_nome"),
                  (nucleo_tmp or {}).get("dono_nome"),
                  (dono_tmp or {}).get("titulo")):
        errado = tratamento_errado_gravado(valor)
        if errado:
            break
        if _normalizar(valor) in ("senhor", "senhora") \
                and valor is ident.get("nome"):
            errado = _normalizar(valor).capitalize()
            break
    if errado:
        dados["tratamento_nome"] = errado
        dados["tratamento"] = "formal"
        ident["tratamento"] = errado
        completo = str(ident.get("nome_completo")
                       or "").strip()
        nome_real = (completo.split()[0]
                     if completo else NOME_DONO_PADRAO)
        if tratamento_errado_gravado(
                ident.get("nome")) or _normalizar(
                ident.get("nome")) in (
                "senhor", "senhora"):
            ident["nome"] = nome_real
        if dono_tmp is not None and (
                tratamento_errado_gravado(
                    dono_tmp.get("titulo"))
                or _normalizar(dono_tmp.get("titulo"))
                in ("senhor", "senhora")):
            dono_tmp["titulo"] = nome_real
            dono_tmp["aliases"] = [
                a for a in (dono_tmp.get("aliases")
                            or [])
                if not tratamento_errado_gravado(a)]
    nome = str(ident.get("nome") or "").strip()
    if not nome:
        nome = nome_dono(dados)
        ident["nome"] = nome
    ident.setdefault("nome_completo", "")
    ident["fixo"] = True
    ident.setdefault("origem", "nucleo")
    dono = _no_dono(dados)
    if dono is None:
        hoje = date.today().isoformat()
        dono = {
            "id": "carlos", "categoria": "Pessoas",
            "titulo": nome, "detalhe": "Você, %s." % nome,
            "tipo_entidade": "pessoa", "nota": "dono do Ultron",
            "aliases": [], "relacoes": [], "evidencias": [],
            "importancia": 10, "proof_count": 1,
            "manual": True, "fixada": True, "dono": True,
            "origem": "sistema", "status": "ativa",
            "criado_em": hoje, "atualizado_em": hoje,
            "ultimo_acesso": "",
        }
        dados.setdefault("lembrancas", []).append(dono)
    dono["dono"] = True
    dono["fixada"] = True
    dono["importancia"] = 10
    if nome not in [dono.get("titulo", "")] + list(
            dono.get("aliases") or []) and \
            _normalizar(nome) not in ("senhor", "senhora"):
        dono.setdefault("aliases", []).append(nome)
    _ancorar_nucleo(dados, nome)
    return nome


def aplicar_tratamento(dados, tratamento):
    """Grava o tratamento pedido ('Senhor') SEM trocar
    o nome cadastrado/rosto do dono. Devolve o
    tratamento limpo."""
    tratamento = _limpar_tratamento(tratamento) \
        or "Senhor"
    garantir_identidade_dono(dados)
    dados["tratamento_nome"] = tratamento
    dados["tratamento"] = (
        "formal" if _normalizar(tratamento) in
        ("senhor", "senhora") else "informal")
    ident = dados.setdefault("identidade_dono", {})
    ident["tratamento"] = tratamento
    return tratamento


def aplicar_nome_dono(dados, nome, nome_completo=None):
    """Troca o nome do dono -- SO chamar em pedido explicito
    dele ("meu nome e X" / "me chama de X" / editar o no
    dele na mao). Atualiza ancora, nucleo e no do dono;
    nome antigo vira alias (busca continua achando)."""
    nome = re.sub(r"\s+", " ", str(nome or "")).strip(" .!?,")
    if not nome or not isinstance(dados, dict):
        return nome_dono(dados)
    garantir_identidade_dono(dados)
    antigo = nome_dono(dados)
    # Pediu outro nome: tratamento antigo ("Senhor")
    # sai, senao o vocativo ficava preso no velho.
    dados.pop("tratamento_nome", None)
    if str(dados.get("tratamento") or "") == "formal":
        dados["tratamento"] = "informal"
    ident = dados["identidade_dono"]
    ident.pop("tratamento", None)
    ident["nome"] = nome
    if nome_completo:
        ident["nome_completo"] = str(nome_completo).strip()
    ident["fixo"] = True
    ident["origem"] = "pedido_explicito"
    dono = _no_dono(dados)
    if dono is not None:
        aliases = dono.setdefault("aliases", [])
        for candidato in (antigo, dono.get("titulo", ""), nome):
            candidato = str(candidato or "").strip()
            if candidato and candidato not in aliases and \
                    _normalizar(candidato) != _normalizar(
                        dono.get("titulo", "")):
                aliases.append(candidato)
        if nome_completo:
            dono["titulo"] = str(nome_completo).strip()
        elif _normalizar(dono.get("titulo", "")) == \
                _normalizar(antigo):
            dono["titulo"] = nome
        dono["dono"] = True
        dono["manual"] = True
        dono["atualizado_em"] = date.today().isoformat()
    _ancorar_nucleo(dados, nome)
    return nome


# ------------------------------------------------------------------
# Quem esta falando (webcam)
# ------------------------------------------------------------------
def _caminho_identidade_rosto(base=None):
    pasta = base or os.path.join(PASTA_ULTRON, "rosto_cadastro")
    return os.path.join(pasta, "identidade_atual.json")


def _yasmin_barrada(nome, confianca, agora,
                    brilho=None, qualidade_boa=None):
    """Yasmin fraca/escura/qualidade ruim ou em
    cooldown pos-correcao nao conta como quem esta
    falando (v7.6.3: limiar com penalidade de luz)."""
    if qualidade_boa is False:
        return _normalizar(nome) == "yasmin"
    if brilho is not None:
        try:
            if float(brilho) < 12.0:
                return _normalizar(nome) == "yasmin"
        except Exception:
            pass
    if _normalizar(nome) != "yasmin":
        return False
    try:
        import tema_cor as _tema
        estado = _tema.estado_correcao_yasmin(
            _carregar_dados())
    except Exception:
        estado = {"cooldown_ate": 0, "limiar": 45.0}
    if agora < float(estado.get("cooldown_ate") or 0):
        return True
    try:
        conf = float(confianca)
    except Exception:
        return True    # sem confianca = ambiguo
    limiar = float(estado.get("limiar") or 45.0)
    try:
        import rosto as _rosto_luz
        limiar -= _rosto_luz.penalidade_luz_baixa(brilho)
    except Exception:
        pass
    return conf > limiar


def _nome_barrado(nome, confianca, agora, brilho=None,
                  qualidade_boa=None):
    """Qualquer nome fraco/sem confianca/em cooldown/
    escuro/qualidade ruim nao rotula rosto (Carlos
    inclusive, v7.6.3)."""
    if qualidade_boa is False:
        return True
    if _yasmin_barrada(nome, confianca, agora,
                       brilho=brilho,
                       qualidade_boa=qualidade_boa):
        return True
    try:
        import rosto as _rosto
        estado = _rosto.estado_correcao_rosto(
            _carregar_dados())
        return _rosto.nome_barrado(
            nome, confianca, agora=agora, estado=estado,
            brilho=brilho,
            qualidade_boa=qualidade_boa)
    except Exception:
        try:
            conf = float(confianca)
        except Exception:
            return True
        return conf > 50.0


def pessoa_falando_detalhe(base=None, agora=None,
                           validade_s=VALIDADE_ROSTO_S):
    """{nome, confianca, quando} de quem a webcam
    reconheceu com certeza alta agora, ou None.
    Nome fraco/em cooldown volta None: rosto sem
    nome, nunca Carlos inventado (v7.4.1)."""
    try:
        with open(_caminho_identidade_rosto(base),
                  encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        return None
    if not isinstance(estado, dict) \
            or estado.get("reconhecido") is not True:
        return None
    nome = str(estado.get("nome") or "").strip()
    if not nome:
        return None
    try:
        quando = float(estado.get("quando") or 0)
    except Exception:
        return None
    agora = time.time() if agora is None else float(agora)
    if quando <= 0 or agora - quando > float(validade_s) \
            or quando - agora > 60:
        return None
    confianca = estado.get("confianca")
    brilho = estado.get("brilho")
    qualidade_boa = estado.get("qualidade_boa")
    if _nome_barrado(nome, confianca, agora,
                     brilho=brilho,
                     qualidade_boa=qualidade_boa):
        return None
    return {"nome": nome, "confianca": confianca,
            "quando": quando, "brilho": brilho,
            "qualidade_boa": qualidade_boa}


def pessoa_falando(base=None, agora=None,
                   validade_s=VALIDADE_ROSTO_S):
    """Nome de quem a webcam reconheceu agora, ou None
    (desconhecido/sem camera/velho -- nao inventa)."""
    detalhe = pessoa_falando_detalhe(
        base=base, agora=agora, validade_s=validade_s)
    return detalhe["nome"] if detalhe else None


def tratamento_atual(dados=None, base=None, agora=None):
    """(nome_pra_chamar, fonte): rosto reconhecido manda;
    sem rosto, o dono ancorado no nucleo."""
    falando = pessoa_falando(base=base, agora=agora)
    if falando and _normalizar(falando) not in (
            "carlos", _normalizar(nome_dono(dados))):
        return falando, "rosto"
    return nome_para_chamar(dados, falando=falando), \
        ("rosto" if falando else "dono")


def _relacao_com_dono(dados, nome):
    """'filha de Carlos' se a pessoa da memoria tem relacao
    nomeada com o dono -- liga rosto cadastrado com a
    pessoa do grafo."""
    dono = _no_dono(dados)
    if dono is None:
        return ""
    for lem in _lembrancas(dados):
        if lem.get("status", "ativa") != "ativa":
            continue
        nomes = [lem.get("titulo", "")] + list(
            lem.get("aliases") or [])
        if not any(_normalizar(n) == _normalizar(nome)
                   for n in nomes):
            continue
        for rel in lem.get("relacoes") or []:
            if isinstance(rel, dict) and rel.get(
                    "status", "ativa") == "ativa" and \
                    rel.get("para_id") == dono.get("id"):
                rotulo = str(rel.get("rotulo", "")).strip()
                if _normalizar(rotulo).endswith(" de"):
                    return "%s %s" % (rotulo, nome_dono(dados))
                return "%s de %s" % (rotulo, nome_dono(dados))
        if lem.get("nota"):
            return str(lem["nota"]).strip()
    return ""


def contexto_identidade(dados=None, falando=None, base=None,
                        agora=None):
    """Bloco de identidade pra TODO cerebro: dono fixo,
    quem esta falando e quem NAO e o dono."""
    if dados is None:
        dados = _carregar_dados()
    dono_nome = nome_dono(dados)
    completo = str(((dados or {}).get("identidade_dono")
                    or {}).get("nome_completo") or "").strip()
    if falando is None:
        falando = pessoa_falando(base=base, agora=agora)
    tratamento = tratamento_dono(dados)
    chamar = tratamento or dono_nome
    linhas = [
        "IDENTIDADE FIXA (ancorada no Núcleo Ultron): o dono "
        "deste PC e do Ultron é %s%s. Esse nome não muda "
        "sozinho — só se ele pedir explicitamente."
        % (dono_nome,
           " (%s)" % completo if completo
           and _normalizar(completo) != _normalizar(dono_nome)
           else "")]
    if tratamento and _normalizar(tratamento) != \
            _normalizar(dono_nome):
        linhas.append(
            "TRATAMENTO PEDIDO: chame o dono de %s, "
            "nunca de %s no vocativo (o nome cadastrado "
            "continua %s)." % (tratamento, dono_nome,
                               dono_nome))
    outras = []
    for lem in _lembrancas(dados):
        if lem.get("status", "ativa") != "ativa" \
                or lem.get("dono") or _eh_nucleo(lem) \
                or lem.get("tipo_entidade") != "pessoa":
            continue
        titulo = str(lem.get("titulo") or "").strip()
        if not titulo or _normalizar(titulo) == \
                _normalizar(dono_nome):
            continue
        relacao = _relacao_com_dono(dados, titulo)
        outras.append("%s%s" % (
            titulo, " (%s)" % relacao if relacao else ""))
    if outras:
        linhas.append(
            "Outras pessoas da memória NÃO são o dono: %s. "
            "Nunca chame o dono pelo nome delas."
            % ", ".join(outras[:6]))
    if falando and _normalizar(falando) not in (
            _normalizar(dono_nome), "carlos"):
        relacao = _relacao_com_dono(dados, falando)
        linhas.append(
            "QUEM ESTÁ FALANDO AGORA: %s%s — a webcam "
            "reconheceu o rosto dela/dele. Trate quem fala "
            "por %s nesta conversa (o dono continua sendo "
            "%s)." % (falando,
                      " (%s)" % relacao if relacao else "",
                      falando, dono_nome))
    elif falando:
        linhas.append(
            "QUEM ESTÁ FALANDO AGORA: %s — a webcam "
            "reconheceu o rosto do dono. Chame ele de %s."
            % (dono_nome, chamar))
    else:
        linhas.append(
            "Quem está falando é o dono, %s (sem rosto "
            "reconhecido agora). Chame ele de %s."
            % (dono_nome, chamar))
    return "\n".join(linhas)


# ------------------------------------------------------------------
# Rede de seguranca da resposta
# ------------------------------------------------------------------
def _nomes_outras_pessoas(dados, alvo):
    nomes = []
    for lem in _lembrancas(dados):
        if lem.get("status", "ativa") != "ativa" \
                or _eh_nucleo(lem) \
                or lem.get("tipo_entidade") != "pessoa":
            continue
        titulo = str(lem.get("titulo") or "").strip()
        if not titulo:
            continue
        for candidato in (titulo, titulo.split()[0]):
            if _normalizar(candidato) != _normalizar(alvo) \
                    and candidato not in nomes:
                nomes.append(candidato)
    # Rosto cadastrado sem no na memoria tambem conta.
    pasta = os.path.join(PASTA_ULTRON, "rosto_cadastro")
    try:
        for slug in sorted(os.listdir(pasta)):
            caminho = os.path.join(pasta, slug, "nome.txt")
            if not os.path.isfile(caminho):
                continue
            with open(caminho, encoding="utf-8") as f:
                nome = f.read().strip()
            if nome and _normalizar(nome) != _normalizar(alvo) \
                    and nome not in nomes:
                nomes.append(nome)
                primeiro = nome.split()[0]
                if primeiro not in nomes:
                    nomes.append(primeiro)
    except Exception:
        pass
    # Nome inteiro antes do primeiro nome (troca mais longa).
    nomes.sort(key=len, reverse=True)
    return nomes


def corrigir_tratamento_resposta(resposta, dados=None,
                                 falando=None, base=None,
                                 agora=None):
    """Se o cerebro chamou quem fala pelo nome errado
    (vocativo), corrige pro nome certo antes de mostrar.
    Mencao legitima a outra pessoa fica intacta."""
    texto = str(resposta or "")
    if not texto.strip():
        return texto
    if dados is None:
        dados = _carregar_dados()
    if falando and _normalizar(falando) not in (
            "carlos", _normalizar(nome_dono(dados))):
        alvo = falando
    else:
        alvo, _fonte = tratamento_atual(
            dados=dados, base=base, agora=agora)
    errados = _nomes_outras_pessoas(dados, alvo)
    if _normalizar(alvo) != "carlos":
        for extra in ("Carlos", "Duda"):
            if extra not in errados:
                errados.append(extra)
    for errado in errados:
        if _normalizar(errado) == _normalizar(alvo):
            continue
        n = re.escape(errado)
        # "seu nome e Yasmin" / "voce e a Yasmin"
        texto = re.sub(
            r"\b(seu nome é|seu nome e|você é|voce e|"
            r"te chamo de|chamo você de|chamo voce de)\s+"
            r"(?:a\s+|o\s+)?" + n + r"\b",
            lambda m: "%s %s" % (m.group(1), alvo),
            texto, flags=re.IGNORECASE)
        # Vocativo no comeco: "Yasmin, ..." / "Oi, Yasmin!"
        texto = re.sub(
            r"^(\s*(?:oi|olá|ola|opa|e aí|e ai|bom dia|"
            r"boa tarde|boa noite|então|entao|claro|beleza|"
            r"pronto|feito|entendi|pode deixar|ok|sim|não|"
            r"nao)?\s*[,!]?\s*)" + n + r"(\s*[,!.])",
            lambda m: "%s%s%s" % (m.group(1), alvo,
                                  m.group(2)),
            texto, flags=re.IGNORECASE)
        # Vocativo depois de confirmacao: "Claro, Yasmin, ..."
        texto = re.sub(
            r"\b(claro|beleza|pronto|feito|entendi|pode|"
            r"tá|ta|ok|sim|não|nao|opa|oi|olá|ola|então|"
            r"entao),\s*" + n + r"(\s*[,!.])",
            lambda m: "%s, %s%s" % (m.group(1), alvo,
                                    m.group(2)),
            texto, flags=re.IGNORECASE)
        # Vocativo no fim: "... pra voce, Yasmin."
        texto = re.sub(
            r",\s*" + n + r"(\s*[.!?]\s*)$",
            lambda m: ", %s%s" % (alvo, m.group(1)),
            texto, flags=re.IGNORECASE)
        texto = re.sub(
            r"\b(pra você|para você|pra voce|para voce|"
            r"você|voce),\s*" + n + r"\b",
            lambda m: "%s, %s" % (m.group(1), alvo),
            texto, flags=re.IGNORECASE)
    return texto
