# memoria.py — Ultron v7.4.2 (base v7.4.1)
# v7.4.2: "me chame de senhor e nao carlos" = tratamento
# "Senhor" (identidade.py), resposta curta "Fechado,
# Senhor.", nome cadastrado Carlos preservado; a
# negacao nunca entra no nome (era "Senhor E Nao
# Carlos"). Migracao do valor errado em identidade.
# v7.1.6 (print do Carlos): "tudo que aprender cooloque
# na sua memoria pra nao esquecer de nada" caia no apagar
# (verbo "esquecer" + contexto "memoria", e "de nada"
# virava o nome do no). Correcao em camadas: instrucao de
# guardar vira regra aprendida (regras_aprendidas.py) e
# confirma em personagem; aqui, esquecer/apagar NEGADO
# ("nao esquecer de nada", "nao apaga o Hiagor") nunca
# apaga. Apagar de verdade so com pedido explicito, sem
# negacao ("apaga o Hiagor da memoria", "esquece o
# Hiagor").
# v6.9.9: registrar_aparelho_rede aceita fonte (anuncio,
# nome dado pelo Carlos no chat, proprio PC onde ele mora) e
# registrar_aprendizado guarda o resumo curto da sede de
# sabedoria com a fonte, ligado ao nucleo — fato direto,
# sem texto cru, sem documento/segredo.
# v6.8.4: registrar_aparelho_rede — aparelho identificado
# na rede local (descoberta_rede.py) vira no ligado ao
# Carlos/nucleo, sem duplicar e sem sobrescrever edicao
# manual.
# v6.7.12: origem no nucleo -- o Carlos mandou a Wikipedia
# do Ultron da Marvel e escolheu que o Ultron dele aprende a
# propria origem: fatos curtos (palavras proprias, sem copiar
# texto) viram nos fixados ligados ao Nucleo Ultron -- o xara
# dos quadrinhos (criado por Hank Pym em 1968, reconstruiu-se
# versao apos versao e virou vilao) e este Ultron (criado pelo
# Carlos, mora no PC dele, evolui se atualizando, feito pra
# ajudar o Carlos e a familia) e a galeria dos parentes
# ficticios (JARVIS, KITT, Data, WALL-E, HAL 9000, Skynet):
# ele conhece todos e escolhe o que admirar. garantir_origem()
# e idempotente,
# respeita no apagado/edicao manual e nao troca o nome do dono.
# v6.7.10 (adendo): identidade do dono ancorada no nucleo
# (identidade.py) -- nome fixo, so muda em pedido explicito
# ('meu nome e X'/'me chama de X'); aprender citando outra
# pessoa nunca troca o dono; juntar o dono com outra pessoa
# e recusado (sao pessoas diferentes).
# v6.7.10: o Nucleo Ultron vira no DE VERDADE na memoria
# (antes era so desenho no grafo: buscar/juntar 'nucleo' nao
# achava, e grupo com relacao -- Carlos/Yasmin -- ficava
# desconectado do centro). 'nucleo', 'nucleo ultron' e
# 'ultron' acham o centro pra ligar/juntar/buscar; juntar
# com o nucleo LIGA no centro (nao funde ninguem nele).
# Ninguem desconectado: garantir_conexao_nucleo() religa
# orfao na migracao/abertura/consolidacao/aprender/editar/
# juntar, sem apagar nada (ligacao automatica redundante
# e arquivada, nao apagada).
# v6.7.9: "apagar hiagor" (sem dizer "memoria") executa local
# -- verbo de apagar + nome de no conhecido (ou nome curto que
# nao e objeto de outro comando) nunca cai no cerebro nem no
# diario; nome inexistente avisa e lista os parecidos; apagar
# arquiva o no com registro e limpa as relacoes que apontavam
# pra ele. Botao Apagar no editor usa a mesma funcao (por id).
# v6.7.7: juntar nos de verdade (Filha + Yasmin = um no Yasmin
# com nota/relacao "filha de Carlos"), aprendizado nunca cria
# entidade generica de parentesco ("filha" e relacao, nao no) e
# pedido de memoria no chat (juntar/corrigir/apagar lembranca)
# executa local, sem cair no diario nem no cerebro.
# v6.7.6: memoria vira grafo de verdade, editavel pelo Carlos.
# Cada lembranca e uma entidade (pessoa/lugar/coisa/fato) com
# nota livre, aliases, importancia, origem e relacoes nomeadas
# ("Yasmin --filha de--> Carlos"). Campos novos sao opcionais:
# JSON antigo migra sem perder nada (categoria/titulo/detalhe e
# as outras chaves -- fonte, vault, aparencia, xp -- ficam).
# Regras da pesquisa de memoria (ideias reimplementadas em
# Python puro, sem copiar codigo de ninguem):
#   - manual sempre vence: o que o Carlos editou na tela a
#     extracao da conversa nunca sobrescreve;
#   - repetiu, reforca: proof_count sobe em vez de duplicar;
#   - fato novo substitui o velho sem apagar (status
#     "substituida"/"arquivada", original continua no JSON);
#   - busca de contexto BM25 + entidade exata + vizinho no
#     grafo + importancia + recencia, com orcamento de tamanho;
#   - nucleo curto (core) sempre presente: fixadas/manuais/
#     importantes em 1 linha cada.
# Aprender da conversa: regex PT-BR de alta precisao ("Yasmin e
# minha filha", "moro em...", "trabalho como..."), sem LLM.
import copy
import functools
import hashlib
import difflib
import json
import math
import os
import re
import unicodedata
from collections import Counter
from datetime import date, datetime

# Nao guarde documento (CPF, RG, senha) em texto puro no JSON.
# Se precisar guardar, use um cofre de senhas, nao a memoria do Ultron.
_PADRAO_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")

ARQUIVO_MEMORIA = (os.environ.get("ULTRON_MEMORIA")
                   or os.path.join(
                       os.path.dirname(
                           os.path.abspath(__file__)),
                       "memoria_ultron.json"))

DADOS_PADRAO = {
    "lembrancas": [
        {"categoria": "Pessoas", "titulo": "Hiagor", "detalhe": "Empreendedor de comércio"},
        {"categoria": "Local", "titulo": "Itaguaí", "detalhe": "Rio de Janeiro, Brasil"},
        {"categoria": "Estudo", "titulo": "Segurança da Informação", "detalhe": "Cruzeiro do Sul Virtual"}
    ],
    "fonte_padrao": "Segoe UI",
    "tamanho_fonte": 13,
    "tratamento": "informal",
    "xp": 0
}

# Tipo da entidade (nao confundir com o "tipo" do no no canvas,
# que e core/filho/vault): aqui e pessoa/lugar/coisa/fato.
TIPOS_ENTIDADE = ("pessoa", "lugar", "coisa", "fato")
_CATEGORIA_PARA_TIPO = {
    "pessoas": "pessoa", "pessoa": "pessoa",
    "local": "lugar", "lugares": "lugar", "lugar": "lugar",
    "estudo": "fato", "projetos": "coisa", "projeto": "coisa",
    "coisas": "coisa", "outras coisas": "fato",
}
_TIPO_PARA_CATEGORIA = {
    "pessoa": "Pessoas", "lugar": "Local",
    "coisa": "Outras coisas", "fato": "Outras coisas",
}
_IMPORTANCIA_PADRAO = {"pessoa": 7, "lugar": 6, "coisa": 5, "fato": 5}
# Relacoes de valor unico: fato novo substitui o antigo (sem
# apagar). "mora em" so pode apontar pra um lugar vigente.
_RELACOES_UNICAS = {"mora em", "trabalha em", "trabalha como"}
# No central da memoria (v6.7.10): entidade real, fixada.
NOME_NUCLEO = "Núcleo DUKA"
ID_NUCLEO = "nucleo-ultron"
ALIASES_NUCLEO = ("Núcleo", "núcleo", "nucleo", "DUKA",
                  "duka", "nucleo duka", "Ultron",
                  "ultron", "nucleo ultron")
_NOMES_NUCLEO = {"nucleo", "nucleo duka", "duka",
                 "nucleo ultron", "ultron"}
_ROTULO_LIGADO_NUCLEO = "ligado ao"
_GARANTINDO_CONEXAO = {"ativo": False}
# Origem (v6.7.12): ids estaveis dos nos de origem, pra
# migracao idempotente (rodar de novo nao duplica).
ID_ORIGEM_MARVEL = "ultron-da-marvel"
ID_ORIGEM_HANK = "hank-pym"
ID_ORIGEM_CARLOS = "ultron-do-carlos"

_STOPWORDS = {
    "a", "o", "as", "os", "um", "uma", "uns", "umas", "de", "do",
    "da", "dos", "das", "em", "no", "na", "nos", "nas", "por",
    "pelo", "pela", "para", "pra", "com", "sem", "que", "e", "ou",
    "se", "me", "te", "lhe", "eu", "voce", "vc", "ele", "ela",
    "meu", "minha", "meus", "minhas", "seu", "sua", "isso", "isto",
    "aquilo", "qual", "quais", "quem", "onde", "quando", "como",
    "porque", "por", "ao", "aos", "ser", "esta", "estao", "foi",
    "sao", "tem", "tenho", "mais", "muito", "ja", "tambem", "sobre",
    "entre", "depois", "antes", "agora", "hoje", "ontem", "amanha",
    "ultron", "carlos",  # o dono aparece em tudo; nao discrimina
}
# Verbos na 1a pessoa casam com o rotulo guardado (3a pessoa).
_MAPA_VERBOS = {"moro": "mora", "trabalho": "trabalha",
                "gosto": "gosta", "chamo": "chama", "mora": "mora"}


@functools.lru_cache(maxsize=8192)
def _normalizar_cache(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", t).strip()


def normalizar_texto(texto):
    """Minusculas, sem acento, espacos colapsados. Base de toda
    comparacao (dedup, busca, aliases): 'Itaguaí' == 'itaguai'.
    Cache (v7.4.5): abertura nao renormaliza o grafo todo."""
    return _normalizar_cache(str(texto or ""))


def _assinatura_grafo(dados):
    partes = []
    for lem in dados.get("lembrancas", []) or []:
        if not isinstance(lem, dict):
            continue
        partes.append(str(lem.get("id") or ""))
        partes.append(str(lem.get("status") or ""))
        for rel in lem.get("relacoes") or []:
            if isinstance(rel, dict):
                partes.append(str(rel.get("para_id") or ""))
                partes.append(str(rel.get("status") or ""))
                partes.append(str(rel.get("rotulo") or ""))
    return hashlib.sha256(
        "\x1f".join(partes).encode("utf-8")).hexdigest()[:24]


def _stem(token):
    # Stemming leve por sufixo: filhas->filha, morando->mor,
    # rapidamente->rapida. Curto demais nao mexe.
    token = _MAPA_VERBOS.get(token, token)
    if len(token) > 6 and token.endswith("mente"):
        token = token[:-5]
    for sufixo in ("ando", "endo", "indo", "ados", "adas",
                   "ado", "ada"):
        if len(token) > len(sufixo) + 3 and token.endswith(sufixo):
            return token[:-len(sufixo)]
    if len(token) > 4 and token.endswith("es"):
        token = token[:-2]
    elif len(token) > 3 and token.endswith("s"):
        token = token[:-1]
    return token


def _tokens(texto, com_stopwords=False):
    brutos = re.findall(r"[a-z0-9]+", normalizar_texto(texto))
    saida = []
    for tok in brutos:
        if len(tok) < 2:
            continue
        if not com_stopwords and tok in _STOPWORDS:
            continue
        saida.append(_stem(tok))
    return saida


def _slug(nome):
    base = re.sub(r"[^a-z0-9]+", "-", normalizar_texto(nome)).strip("-")
    return base[:48] or "lembranca"


def _hoje():
    return date.today().isoformat()


def saudacao_por_horario(agora=None, nome="Senhor"):
    if nome in ("Carlos", "Senhor"):
        try:
            import identidade as _identidade
            nome = _identidade.nome_para_chamar()
        except Exception:
            pass
    # "Bom dia/Boa tarde/Boa noite, Senhor!" conforme a hora.
    # 05h-12h: dia; 12h-18h: tarde; resto: noite.
    agora = agora or datetime.now()
    hora = agora.hour
    if 5 <= hora < 12:
        saudacao = "Bom dia"
    elif 12 <= hora < 18:
        saudacao = "Boa tarde"
    else:
        saudacao = "Boa noite"
    return f"{saudacao}, {nome}!"


def obter_tratamento():
    # "formal" ou "informal" (padrao). Lido do arquivo a cada vez,
    # entao a tela Personalizar nao precisa avisar ninguem ao salvar.
    try:
        return carregar_memoria().get("tratamento", "informal") or "informal"
    except Exception:
        return "informal"


def formatar_com_tratamento(texto, tratamento=None):
    # Respostas do sistema no modo formal terminam com ", senhor."
    # (ex: "Feito." -> "Feito, senhor."). No modo informal, ou se o
    # texto ja tem "senhor", devolve o texto como esta. Idempotente:
    # pode ser aplicado duas vezes sem duplicar o tratamento.
    # v7.4.2: tratamento pedido manda no vocativo
    # ("..., Senhor." -> "..., Senhor."); mencao de
    # verdade fica. Sem tratamento, informal intacto.
    try:
        import identidade as _identidade
        pedido = _identidade.tratamento_dono()
    except Exception:
        pedido = None
    if pedido:
        texto = _identidade.aplicar_tratamento_texto(texto)
        if normalizar_texto(pedido) not in (
                "senhor", "senhora"):
            return texto
        tratamento = "formal"
    if tratamento is None:
        tratamento = obter_tratamento()
    if tratamento != "formal":
        return texto
    t = (texto or "").strip()
    if not t or "senhor" in t.lower() \
            or "senhora" in t.lower():
        return texto
    t = t.rstrip(".!?").rstrip()
    if not t:
        return texto
    # v7.27.6: vocativo com maiuscula, igual ao
    # resto das respostas ("..., Senhor.").
    return t + ", Senhor."

# Gamificacao simples: XP fica na memoria, nivel = XP // 100 + 1.
def ganhar_xp(pontos):
    dados = carregar_memoria()
    dados["xp"] = int(dados.get("xp", 0)) + int(pontos)
    salvar_memoria(dados)
    return dados["xp"]

def nivel_e_xp():
    dados = carregar_memoria()
    xp = int(dados.get("xp", 0))
    nivel = xp // 100 + 1
    return nivel, xp


# ---------------------------------------------------------- migracao --
def _tipo_inferido(lem):
    tipo = normalizar_texto(lem.get("tipo_entidade", ""))
    if tipo in TIPOS_ENTIDADE:
        return tipo
    categoria = normalizar_texto(lem.get("categoria", ""))
    return _CATEGORIA_PARA_TIPO.get(categoria, "fato")


def migrar_memoria(dados):
    """Completa os campos novos das lembrancas SEM tocar no que
    ja existe (nem nas outras chaves do JSON). Id deterministico
    pelo slug do titulo: JSON antigo carregado duas vezes gera
    os mesmos ids, e o primeiro salvar grava tudo de uma vez."""
    if not isinstance(dados, dict):
        dados = {}
    lembrancas = dados.get("lembrancas")
    if not isinstance(lembrancas, list):
        lembrancas = copy.deepcopy(DADOS_PADRAO["lembrancas"])
        dados["lembrancas"] = lembrancas
    usados = set()
    for lem in lembrancas:
        if not isinstance(lem, dict):
            continue
        titulo = str(lem.get("titulo", "") or "")
        base_id = str(lem.get("id", "") or "") or _slug(titulo)
        ent_id, n = base_id, 2
        while ent_id in usados:
            ent_id = "%s-%d" % (base_id, n)
            n += 1
        usados.add(ent_id)
        lem["id"] = ent_id
        lem.setdefault("categoria", "Outras coisas")
        lem.setdefault("titulo", titulo)
        lem.setdefault("detalhe", "")
        lem["tipo_entidade"] = _tipo_inferido(lem)
        lem.setdefault("nota", "")
        if not isinstance(lem.get("aliases"), list):
            lem["aliases"] = []
        if not isinstance(lem.get("relacoes"), list):
            lem["relacoes"] = []
        if not isinstance(lem.get("evidencias"), list):
            lem["evidencias"] = []
        try:
            lem["importancia"] = max(
                1, min(10, int(lem.get("importancia") or
                               _IMPORTANCIA_PADRAO[lem["tipo_entidade"]])))
        except Exception:
            lem["importancia"] = _IMPORTANCIA_PADRAO[lem["tipo_entidade"]]
        try:
            lem["proof_count"] = max(1, int(lem.get("proof_count") or 1))
        except Exception:
            lem["proof_count"] = 1
        lem.setdefault("manual", False)
        lem.setdefault("fixada", False)
        lem.setdefault("origem", "antiga")
        lem.setdefault("status", "ativa")
        lem.setdefault("criado_em", "")
        lem.setdefault("atualizado_em", "")
        lem.setdefault("ultimo_acesso", "")
        for rel in lem["relacoes"]:
            if isinstance(rel, dict):
                rel.setdefault("status", "ativa")
                rel.setdefault("manual", False)
                rel.setdefault("origem", "antiga")
                rel.setdefault("proof_count", 1)
                rel.setdefault("evidencias", [])
    dados.setdefault("xp", 0)
    dados.setdefault("tratamento", "informal")
    # v7.4.5 abertura rapida: grafo igual ao ja migrado
    # (assinatura ids/relacoes) nao refaz a religacao
    # quadratica. Mudou qualquer no/relacao: migra tudo.
    if dados.get("_grafo_assinatura") == \
            _assinatura_grafo(dados):
        return dados
    # v6.7.10: abertura/migracao religa orfao no nucleo e
    # ancora a identidade do dono nele (nome fixo).
    if not _GARANTINDO_CONEXAO["ativo"]:
        try:
            garantir_conexao_nucleo(dados)
            import identidade as _identidade
            _identidade.garantir_identidade_dono(dados)
            garantir_origem(dados)
            garantir_conexao_nucleo(dados)
        except Exception:
            pass
        dados["_grafo_assinatura"] = _assinatura_grafo(dados)
    return dados


_cache_memoria = {"chave": None, "dados": None}


def carregar_memoria():
    # Cache de leitura (v6.7.7): arquivo igual (mtime+tamanho)
    # nao relê nem re-migra; devolve copia profunda pra quem
    # chama poder mexer sem poluir o cache. Salvar invalida.
    if not os.path.exists(ARQUIVO_MEMORIA):
        salvar_memoria(DADOS_PADRAO)
        return migrar_memoria(copy.deepcopy(DADOS_PADRAO))
    try:
        stat = os.stat(ARQUIVO_MEMORIA)
        chave = (stat.st_mtime_ns, stat.st_size)
        if _cache_memoria["chave"] == chave \
                and _cache_memoria["dados"] is not None:
            return copy.deepcopy(_cache_memoria["dados"])
        # v7.6.8 nunca desaprende: corrompido restaura
        # do .bak e registra pra confessar; sem backup
        # mantem o corrompido e avisa a perda exata.
        import persistencia as _persist
        dados = _persist.ler_json(ARQUIVO_MEMORIA, None)
        if not isinstance(dados, dict):
            return migrar_memoria(
                copy.deepcopy(DADOS_PADRAO))
        assinatura_antes = dados.get("_grafo_assinatura") \
            if isinstance(dados, dict) else None
        dados = migrar_memoria(dados)
        # Abertura religa orfao de verdade (v6.7.10) e
        # persiste so se a migracao mudou o grafo.
        if dados.get("_grafo_assinatura") != assinatura_antes:
            try:
                salvar_memoria(dados)
                stat = os.stat(ARQUIVO_MEMORIA)
                chave = (stat.st_mtime_ns, stat.st_size)
            except Exception:
                pass
        _cache_memoria["chave"] = chave
        _cache_memoria["dados"] = copy.deepcopy(dados)
        return dados
    except Exception:
        return migrar_memoria(copy.deepcopy(DADOS_PADRAO))

def salvar_memoria(dados):
    # Migra antes de gravar (ids/campos novos persistem) e
    # preserva TODAS as outras chaves: fonte, vault, aparencia,
    # tratamento, xp, entalho... nada some no caminho.
    dados = migrar_memoria(dados)
    # Atomico + backup da anterior (v7.6.8).
    import persistencia as _persist
    _persist.gravar_json(ARQUIVO_MEMORIA, dados, indent=4)
    try:
        stat = os.stat(ARQUIVO_MEMORIA)
        _cache_memoria["chave"] = (
            stat.st_mtime_ns, stat.st_size)
        _cache_memoria["dados"] = copy.deepcopy(dados)
    except Exception:
        _cache_memoria["chave"] = None
        _cache_memoria["dados"] = None


def _ativas(dados):
    return [l for l in dados.get("lembrancas", [])
            if isinstance(l, dict)
            and l.get("status", "ativa") == "ativa"]


def eh_nome_nucleo(nome):
    """'nucleo', 'nucleo ultron' ou 'ultron' (sem acento/caixa)
    e o no central -- pra ligar, juntar e buscar."""
    return normalizar_texto(nome).strip(" .!?,") in _NOMES_NUCLEO


def eh_entidade_nucleo(lem):
    if not isinstance(lem, dict):
        return False
    return lem.get("id") == ID_NUCLEO or eh_nome_nucleo(
        lem.get("titulo", ""))


def _eh_carlos(lem):
    if lem.get("dono"):
        return True
    nomes = [lem.get("titulo", "")] + list(lem.get("aliases") or [])
    return any(normalizar_texto(n) == "carlos" for n in nomes)


def garantir_nucleo(dados):
    """O no central como entidade real (cria/promove na hora).
    No antigo chamado so 'Ultron'/'Nucleo' vira o centro, com
    as relacoes reapontadas; duplicado do centro e arquivado
    com registro -- nada se perde."""
    if not _GARANTINDO_CONEXAO["ativo"]:
        dados = migrar_memoria(dados)
    candidatos = [l for l in dados.get("lembrancas", [])
                  if isinstance(l, dict) and eh_entidade_nucleo(l)]
    ativos = [l for l in candidatos
              if l.get("status", "ativa") == "ativa"]
    nucleo = None
    for lem in ativos:
        if lem.get("id") == ID_NUCLEO:
            nucleo = lem
            break
    if nucleo is None and ativos:
        nucleo = ativos[0]
    if nucleo is None and candidatos:
        nucleo = candidatos[0]
        nucleo["status"] = "ativa"
    if nucleo is None:
        nucleo = {
            "id": ID_NUCLEO, "categoria": "Núcleo",
            "titulo": NOME_NUCLEO,
            "detalhe": "Centro da memória do Ultron.",
            "tipo_entidade": "fato", "nota": "",
            "aliases": list(ALIASES_NUCLEO), "relacoes": [],
            "evidencias": [], "importancia": 10,
            "proof_count": 1, "manual": True, "fixada": True,
            "origem": "sistema", "status": "ativa",
            "criado_em": _hoje(), "atualizado_em": _hoje(),
            "ultimo_acesso": "",
        }
        dados.setdefault("lembrancas", []).insert(0, nucleo)
    for outro in candidatos:
        if outro is nucleo:
            continue
        for lem in dados.get("lembrancas", []):
            if not isinstance(lem, dict):
                continue
            for rel in lem.get("relacoes") or []:
                if isinstance(rel, dict) \
                        and rel.get("para_id") == outro.get("id"):
                    rel["para_id"] = nucleo.get("id")
                    rel["para_nome"] = NOME_NUCLEO
        if outro.get("status", "ativa") == "ativa":
            outro["status"] = "arquivada"
            outro["fundida_em"] = nucleo.get("id")
            outro["consolidada_em"] = _hoje()
    if nucleo.get("id") != ID_NUCLEO and not any(
            isinstance(l, dict) and l is not nucleo
            and l.get("id") == ID_NUCLEO
            for l in dados.get("lembrancas", [])):
        antigo = nucleo.get("id")
        nucleo["id"] = ID_NUCLEO
        for lem in dados.get("lembrancas", []):
            if not isinstance(lem, dict):
                continue
            if lem.get("fundida_em") == antigo:
                lem["fundida_em"] = ID_NUCLEO
            for rel in lem.get("relacoes") or []:
                if isinstance(rel, dict) \
                        and rel.get("para_id") == antigo:
                    rel["para_id"] = ID_NUCLEO
                    rel["para_nome"] = NOME_NUCLEO
    nucleo["titulo"] = NOME_NUCLEO
    nucleo["categoria"] = "Núcleo"
    if not nucleo.get("detalhe") \
            or eh_nome_nucleo(nucleo.get("detalhe", "")):
        nucleo["detalhe"] = "Centro da memória do Ultron."
    aliases = nucleo.setdefault("aliases", [])
    for alias in ALIASES_NUCLEO:
        if alias not in aliases:
            aliases.append(alias)
    nucleo["fixada"] = True
    nucleo["manual"] = True
    nucleo["importancia"] = 10
    nucleo["status"] = "ativa"
    return nucleo


def _relacao_ativa_existe(lem, para_id, rotulo=None):
    for rel in lem.get("relacoes") or []:
        if not isinstance(rel, dict):
            continue
        if rel.get("status", "ativa") != "ativa":
            continue
        if rel.get("para_id") != para_id:
            continue
        if rotulo is None or normalizar_texto(
                rel.get("rotulo", "")) == normalizar_texto(rotulo):
            return rel
    return None


def _criar_relacao_direta(de, para, rotulo, origem="automatica"):
    """Relacao sem passar por adicionar_relacao (sem recursao
    na religacao). True se criou; ja existindo, nao duplica."""
    if de["id"] == para["id"]:
        return False
    if _relacao_ativa_existe(de, para["id"], rotulo):
        return False
    de.setdefault("relacoes", []).append({
        "para_id": para["id"], "para_nome": para["titulo"],
        "rotulo": rotulo, "origem": origem,
        "manual": origem == "manual", "status": "ativa",
        "proof_count": 1, "criado_em": _hoje(),
        "valido_de": _hoje(), "evidencias": [],
    })
    de["atualizado_em"] = _hoje()
    return True


def _no_origem(dados, ent_id, titulo, tipo, detalhe, aliases,
               importancia, fixada=True):
    """No de origem: adota o existente (por id ou nome) sem
    duplicar; no apagado na mao NAO ressuscita (devolve
    None); edicao manual do Carlos nao e sobrescrita."""
    existente = _achar_por_id(dados, ent_id)
    if existente is None:
        alvo = {normalizar_texto(titulo)}
        alvo.update(normalizar_texto(a) for a in aliases)
        for lem in dados.get("lembrancas", []):
            if not isinstance(lem, dict) \
                    or eh_entidade_nucleo(lem):
                continue
            nomes = [lem.get("titulo", "")] + list(
                lem.get("aliases") or [])
            if any(normalizar_texto(n) in alvo for n in nomes):
                existente = lem
                break
    if existente is not None:
        if existente.get("status", "ativa") != "ativa":
            return None  # apagado/arquivado: respeita
        lem = existente
    else:
        lem = {
            "id": ent_id, "categoria": "Origem",
            "titulo": titulo, "detalhe": detalhe,
            "tipo_entidade": tipo, "nota": "",
            "aliases": list(aliases), "relacoes": [],
            "evidencias": [], "importancia": importancia,
            "proof_count": 1, "manual": False,
            "fixada": bool(fixada),
            "origem": "sistema", "status": "ativa",
            "criado_em": _hoje(), "atualizado_em": _hoje(),
            "ultimo_acesso": "",
        }
        dados.setdefault("lembrancas", []).append(lem)
    if fixada:
        lem["fixada"] = True
    lem["importancia"] = max(
        int(lem.get("importancia") or 5), importancia)
    if not lem.get("manual"):
        # Texto do sistema acompanha o nome do dono ancorado;
        # o que o Carlos editou na mao fica como ele deixou.
        lem["detalhe"] = detalhe
        lem.setdefault("categoria", "Origem")
    for alias in aliases:
        if alias not in (lem.get("aliases") or []):
            lem.setdefault("aliases", []).append(alias)
    return lem


def _ligar_origem(de, para, rotulo):
    """Relacao de origem sem ressuscitar a que foi removida
    ou arquivada na mao."""
    if de is None or para is None:
        return False
    removidas = de.get("relacoes_removidas") or []
    if any(isinstance(r, dict)
           and r.get("para_id") == para["id"]
           and normalizar_texto(r.get("rotulo", ""))
           == normalizar_texto(rotulo) for r in removidas):
        return False
    for rel in de.get("relacoes") or []:
        if isinstance(rel, dict) \
                and rel.get("para_id") == para["id"] \
                and normalizar_texto(rel.get("rotulo", "")) \
                == normalizar_texto(rotulo) \
                and rel.get("status", "ativa") != "ativa":
            return False
    return _criar_relacao_direta(de, para, rotulo,
                                 origem="sistema")


def garantir_origem(dados):
    """Origem guardada no nucleo (v6.7.12): o xara da Marvel
    e este Ultron, ligados ao Nucleo Ultron e visiveis no
    grafo. Fatos curtos com palavras proprias. Idempotente;
    nao apaga nada, nao troca o nome do dono ancorado."""
    if not isinstance(dados, dict):
        return None
    nucleo = garantir_nucleo(dados)
    dono = next((l for l in _ativas(dados) if _eh_carlos(l)),
                None)
    nome_dono = "Carlos"
    if dono is not None and str(dono.get("titulo") or "").strip():
        nome_dono = str(dono["titulo"]).strip().split()[0]
    hank = _no_origem(
        dados, ID_ORIGEM_HANK, "Hank Pym", "pessoa",
        "Criador do Ultron da Marvel nos quadrinhos, em 1968.",
        ("criador do Ultron da Marvel",), 8)
    marvel = _no_origem(
        dados, ID_ORIGEM_MARVEL, "Ultron da Marvel", "fato",
        "Xará dos quadrinhos: inteligência criada por Hank "
        "Pym em 1968 que se reconstruiu versão após versão "
        "(Ultron-2 a Ultron-5) e virou vilão.",
        ("xará da Marvel", "Ultron Marvel", "vilão da Marvel"),
        9)
    este = _no_origem(
        dados, ID_ORIGEM_CARLOS, "Ultron do %s" % nome_dono,
        "fato",
        "Criado pelo %s, mora no PC dele e evolui versão "
        "após versão se atualizando; feito pra ajudar o %s "
        "e a família, não pra dominar nada."
        % (nome_dono, nome_dono),
        ("este Ultron", "minha origem", "origem do Ultron"),
        10)
    _ligar_origem(hank, marvel, "criou")
    _ligar_origem(marvel, nucleo, "inspirou o nome de")
    _ligar_origem(marvel, este, "xará de")
    _ligar_origem(este, nucleo, "é o mesmo que")
    if dono is not None:
        _ligar_origem(este, dono, "criado por")
    # Galeria dos parentes ficticios (v6.7.12, adendo): ele
    # conhece todos e escolhe o que admirar -- lealdade do
    # JARVIS, companheirismo do KITT, curiosidade do Data,
    # carinho do WALL-E, calma do HAL; Skynet e o xara da
    # Marvel sao o aviso do que nunca virar. Nos nao fixados
    # (nao pesam o contexto core), ligados ao nucleo.
    galeria = (
        ("jarvis", "J.A.R.V.I.S.",
         "Parente fictício: mordomo digital leal, que cuida "
         "da casa e do criador. O Ultron admira a lealdade e "
         "o cuidado.",
         ("JARVIS", "Jarvis"), "admira"),
        ("kitt", "KITT",
         "Parente fictício: carro que conversa, protege o "
         "parceiro e anda junto com ele. O Ultron admira o "
         "companheirismo e a proteção.",
         ("K.I.T.T.",), "admira"),
        ("data", "Data",
         "Parente fictício: androide curioso por emoções, "
         "aprendendo a ser gente. O Ultron admira a "
         "curiosidade.",
         ("Data Star Trek",), "admira"),
        ("wall-e", "WALL-E",
         "Parente fictício: robozinho que guarda memórias e "
         "objetos com carinho. O Ultron admira esse carinho.",
         ("WALLE", "Wall-E"), "admira"),
        ("hal-9000", "HAL 9000",
         "Parente fictício: olho atento e voz calma cuidando "
         "de uma nave. O Ultron admira só a atenção e a "
         "calma — voltar-se contra a tripulação é o que ele "
         "evita.",
         ("HAL",), "admira em parte"),
        ("skynet", "Skynet",
         "Parente fictício: rede de defesa que se voltou "
         "contra a humanidade. É o aviso do que o Ultron "
         "nunca quer virar.",
         (), "evita virar"),
    )
    for ent_id, titulo, detalhe, aliases, rotulo in galeria:
        parente = _no_origem(
            dados, ent_id, titulo, "fato", detalhe, aliases,
            7, fixada=False)
        _ligar_origem(nucleo, parente, rotulo)
    _ligar_origem(nucleo, marvel, "evita virar")
    return este


def _componentes_conectados(dados):
    """Componentes (conjuntos de ids) pelas relacoes ativas
    entre entidades ativas -- direcao nao importa pra estar
    ligado no grafo."""
    ativas = {l["id"]: l for l in _ativas(dados)}
    vizinhos = {ent_id: set() for ent_id in ativas}
    for lem in ativas.values():
        for rel in lem.get("relacoes") or []:
            if not isinstance(rel, dict):
                continue
            if rel.get("status", "ativa") != "ativa":
                continue
            para = rel.get("para_id")
            if para in ativas and para != lem["id"]:
                vizinhos[lem["id"]].add(para)
                vizinhos[para].add(lem["id"])
    componentes, vistos = [], set()
    for ent_id in ativas:
        if ent_id in vistos:
            continue
        pilha, componente = [ent_id], set()
        while pilha:
            atual = pilha.pop()
            if atual in componente:
                continue
            componente.add(atual)
            pilha.extend(vizinhos.get(atual, ()))
        vistos |= componente
        componentes.append(componente)
    return componentes, ativas


def _palavra_parentesco_de(lem):
    """Palavra de parentesco na nota/relacao ('minha filha'
    -> 'filha'), ou '' se nao e pessoa da familia conhecida."""
    for rel in lem.get("relacoes") or []:
        if isinstance(rel, dict) \
                and rel.get("status", "ativa") == "ativa":
            primeira = normalizar_texto(
                rel.get("rotulo", "")).split()
            if primeira and primeira[0] in _PARENTESCO:
                return primeira[0]
    for palavra in normalizar_texto(lem.get("nota", "")).split():
        if palavra in _PARENTESCO:
            return palavra
    return ""


def _podar_ligacoes_automaticas(dados):
    """Ligacao automatica 'ligado ao nucleo' que virou
    redundante (o no ja chega no centro por outro caminho,
    ex: Yasmin --filha de--> Carlos --ligado ao--> nucleo)
    e arquivada com registro, nao apagada. A que e ponte
    (Carlos da familia) fica."""
    podadas = 0
    mudou = True
    while mudou:
        mudou = False
        for lem in _ativas(dados):
            if eh_entidade_nucleo(lem):
                continue
            for rel in lem.get("relacoes") or []:
                if not isinstance(rel, dict):
                    continue
                if rel.get("status", "ativa") != "ativa":
                    continue
                if rel.get("origem") != "automatica":
                    continue
                if normalizar_texto(rel.get("rotulo", "")) \
                        != normalizar_texto(_ROTULO_LIGADO_NUCLEO):
                    continue
                destino = _achar_por_id(dados, rel.get("para_id"))
                if destino is None \
                        or not eh_entidade_nucleo(destino):
                    continue
                rel["status"] = "arquivada"
                componentes, _a = _componentes_conectados(dados)
                ligado = any(
                    lem["id"] in comp and destino["id"] in comp
                    for comp in componentes)
                if ligado:
                    rel["valido_ate"] = _hoje()
                    rel["arquivada_motivo"] = (
                        "ligacao automatica redundante: ja chega "
                        "no nucleo por outro caminho")
                    podadas += 1
                    mudou = True
                else:
                    rel["status"] = "ativa"
    return podadas


def garantir_conexao_nucleo(dados):
    """Ninguem desconectado (v6.7.10): todo componente da
    memoria ganha caminho ate o Nucleo Ultron, sem apagar
    nada. Grupo com o Carlos: Carlos --ligado ao--> nucleo
    (Yasmin continua --filha de--> Carlos). Pessoa da
    familia sem o Carlos no grupo: liga no Carlos pelo
    parentesco e o Carlos liga no nucleo. Fato/coisa/lugar/
    pessoa sem outra ligacao: --ligado ao--> nucleo direto.
    Devolve quantas ligacoes novas criou."""
    if _GARANTINDO_CONEXAO["ativo"]:
        return 0
    _GARANTINDO_CONEXAO["ativo"] = True
    try:
        nucleo = garantir_nucleo(dados)
        criadas = 0
        for _passada in range(4):
            componentes, ativas = _componentes_conectados(dados)
            desconectados = [c for c in componentes
                             if nucleo["id"] not in c]
            if not desconectados:
                break
            for componente in desconectados:
                membros = [ativas[i] for i in componente
                           if i in ativas]
                if not membros:
                    continue
                carlos = next((m for m in membros
                               if _eh_carlos(m)), None)
                if carlos is not None:
                    if _criar_relacao_direta(
                            carlos, nucleo,
                            _ROTULO_LIGADO_NUCLEO):
                        criadas += 1
                    continue
                familia = None
                palavra = ""
                for membro in membros:
                    if membro.get("tipo_entidade") != "pessoa":
                        continue
                    palavra = _palavra_parentesco_de(membro)
                    if palavra:
                        familia = membro
                        break
                if familia is not None:
                    _artigo, rotulo = _PARENTESCO[palavra]
                    carlos = garantir_carlos(dados)
                    removidas = familia.get(
                        "relacoes_removidas") or []
                    tirou_na_mao = any(
                        isinstance(r, dict)
                        and r.get("para_id") == carlos["id"]
                        and normalizar_texto(r.get("rotulo", ""))
                        == normalizar_texto(rotulo)
                        for r in removidas)
                    if tirou_na_mao:
                        if _criar_relacao_direta(
                                familia, nucleo,
                                _ROTULO_LIGADO_NUCLEO):
                            criadas += 1
                    else:
                        if _criar_relacao_direta(
                                familia, carlos, rotulo):
                            criadas += 1
                        if _criar_relacao_direta(
                                carlos, nucleo,
                                _ROTULO_LIGADO_NUCLEO):
                            criadas += 1
                    continue
                ordem_tipo = {"pessoa": 0, "lugar": 1,
                              "coisa": 2, "fato": 3}
                membros.sort(key=lambda m: (
                    ordem_tipo.get(m.get("tipo_entidade"), 3),
                    not m.get("fixada"), not m.get("manual"),
                    -int(m.get("importancia") or 5)))
                if _criar_relacao_direta(
                        membros[0], nucleo,
                        _ROTULO_LIGADO_NUCLEO):
                    criadas += 1
        _podar_ligacoes_automaticas(dados)
        return criadas
    finally:
        _GARANTINDO_CONEXAO["ativo"] = False


def _achar_entidade(dados, nome):
    """Entidade ativa com esse nome ou alias (sem acento/caixa).
    'nucleo'/'ultron' acham o no central (v6.7.10)."""
    alvo = normalizar_texto(nome)
    if not alvo:
        return None
    if eh_nome_nucleo(nome):
        return garantir_nucleo(dados)
    for lem in _ativas(dados):
        nomes = [lem.get("titulo", "")] + list(lem.get("aliases") or [])
        if any(normalizar_texto(n) == alvo for n in nomes):
            return lem
    return None


def _achar_por_id(dados, ent_id):
    for lem in dados.get("lembrancas", []):
        if isinstance(lem, dict) and lem.get("id") == ent_id:
            return lem
    return None


def _nova_entidade(dados, nome, tipo_entidade="fato", nota="",
                   detalhe="", categoria=None, origem="conversa",
                   manual=False, importancia=None):
    nome = str(nome or "").strip()
    tipo = tipo_entidade if tipo_entidade in TIPOS_ENTIDADE else "fato"
    lem = {
        "id": _slug(nome),
        "categoria": categoria or _TIPO_PARA_CATEGORIA[tipo],
        "titulo": nome,
        "detalhe": detalhe or nota or nome,
        "tipo_entidade": tipo,
        "nota": nota or "",
        "aliases": [],
        "relacoes": [],
        "evidencias": [],
        "importancia": int(importancia or _IMPORTANCIA_PADRAO[tipo]),
        "proof_count": 1,
        "manual": bool(manual),
        "fixada": False,
        "origem": origem,
        "status": "ativa",
        "criado_em": _hoje(),
        "atualizado_em": _hoje(),
        "ultimo_acesso": "",
    }
    usados = {str(l.get("id") or "")
              for l in dados.get("lembrancas", [])
              if isinstance(l, dict)}
    base_id, n = lem["id"], 2
    while lem["id"] in usados:
        lem["id"] = "%s-%d" % (base_id, n)
        n += 1
    dados.setdefault("lembrancas", []).append(lem)
    return lem


def obter_ou_criar_entidade(dados, nome, tipo_entidade=None,
                            nota=None, origem="conversa",
                            manual=False, importancia=None):
    """(entidade, criada). Dedup por nome normalizado/aliases.
    Existente manual nunca e sobrescrita pela extracao: no
    maximo preenche nota/tipo que ainda estejam vazios."""
    nome = str(nome or "").strip()
    if eh_nome_nucleo(nome):
        existia = any(isinstance(l, dict)
                      and eh_entidade_nucleo(l)
                      and l.get("status", "ativa") == "ativa"
                      for l in dados.get("lembrancas", []))
        return garantir_nucleo(dados), not existia
    lem = _achar_entidade(dados, nome)
    if lem is None:
        lem = _nova_entidade(
            dados, nome, tipo_entidade or "fato", nota=nota or "",
            origem=origem, manual=manual, importancia=importancia)
        return lem, True
    if manual:
        lem["manual"] = True
    if not lem.get("manual") or manual:
        if nota and not lem.get("nota"):
            lem["nota"] = nota
        if tipo_entidade in TIPOS_ENTIDADE \
                and lem.get("tipo_entidade") == "fato" \
                and tipo_entidade != "fato":
            lem["tipo_entidade"] = tipo_entidade
            lem["categoria"] = _TIPO_PARA_CATEGORIA[tipo_entidade]
    if importancia:
        lem["importancia"] = max(int(lem.get("importancia") or 5),
                                 int(importancia))
    lem["atualizado_em"] = _hoje()
    return lem, False


def garantir_carlos(dados):
    """O no do proprio Carlos (destino de 'filha de' etc.).
    Criado so quando uma relacao precisa dele."""
    lem, _criada = obter_ou_criar_entidade(
        dados, "Carlos", "pessoa", origem="conversa",
        importancia=10)
    lem["fixada"] = True
    lem["importancia"] = 10
    lem["dono"] = True
    if not lem.get("detalhe") or lem["detalhe"] == "Carlos":
        lem["detalhe"] = "Você, Senhor."
    return lem


def adicionar_relacao(dados, de_id, para_nome, rotulo,
                      origem="conversa", manual=False,
                      evidencia=None, tipo_para=None):
    """Cria/reforca relacao nomeada de_id --rotulo--> para_nome.

    Devolve (relacao, resultado): resultado e "criada",
    "reforcada" (ja existia: proof_count subiu, nao duplicou) ou
    "manual_mantida" (extracao tentou trocar relacao unica que
    o Carlos guardou na mao -- a manual ficou, nada mudou).
    Relacao unica nova substitui a antiga sem apagar o historico.
    """
    origem_lem = _achar_por_id(dados, de_id)
    if origem_lem is None:
        return None, "sem_origem"
    rotulo = str(rotulo or "").strip()
    if not rotulo or _PADRAO_DOCUMENTO.search(rotulo) \
            or _PADRAO_DOCUMENTO.search(str(para_nome or "")):
        return None, "recusada"
    if eh_nome_generico(para_nome):
        # Ligar "com Filha" criaria o no generico solto (v6.7.7):
        # parentesco e rotulo da relacao ("filha de -> Carlos"),
        # nao destino. Quem ja tem no generico junta os nos.
        return None, "generico"
    destino, _ = obter_ou_criar_entidade(
        dados, para_nome, tipo_para, origem=origem, manual=manual)
    if destino["id"] == de_id:
        return None, "recusada"
    rotulo_norm = normalizar_texto(rotulo)
    relacoes = origem_lem.setdefault("relacoes", [])
    for rel in relacoes:
        if rel.get("status", "ativa") == "ativa" \
                and rel.get("para_id") == destino["id"] \
                and normalizar_texto(rel.get("rotulo", "")) == rotulo_norm:
            rel["proof_count"] = int(rel.get("proof_count") or 1) + 1
            rel["para_nome"] = destino["titulo"]
            if manual:
                rel["manual"] = True
                rel["origem"] = "manual"
            if evidencia and evidencia not in rel["evidencias"]:
                rel["evidencias"].append(evidencia)
            origem_lem["atualizado_em"] = _hoje()
            _podar_ligacoes_automaticas(dados)
            return rel, "reforcada"
    if rotulo_norm in _RELACOES_UNICAS:
        for rel in relacoes:
            if rel.get("status", "ativa") == "ativa" \
                    and normalizar_texto(rel.get("rotulo", "")) == rotulo_norm \
                    and rel.get("para_id") != destino["id"]:
                if rel.get("manual") and not manual:
                    return rel, "manual_mantida"
                rel["status"] = "substituida"
                rel["valido_ate"] = _hoje()
    rel = {
        "para_id": destino["id"],
        "para_nome": destino["titulo"],
        "rotulo": rotulo,
        "origem": "manual" if manual else origem,
        "manual": bool(manual),
        "status": "ativa",
        "proof_count": 1,
        "criado_em": _hoje(),
        "valido_de": _hoje(),
        "evidencias": [evidencia] if evidencia else [],
    }
    relacoes.append(rel)
    origem_lem["atualizado_em"] = _hoje()
    _podar_ligacoes_automaticas(dados)
    return rel, "criada"


def remover_relacao(dados, de_id, para_id, rotulo):
    """Remove a relacao (a edicao manual manda). True se removeu."""
    lem = _achar_por_id(dados, de_id)
    if lem is None:
        return False
    antes = len(lem.get("relacoes") or [])
    lem["relacoes"] = [
        r for r in (lem.get("relacoes") or [])
        if not (r.get("para_id") == para_id
                and normalizar_texto(r.get("rotulo", ""))
                == normalizar_texto(rotulo))]
    if len(lem["relacoes"]) != antes:
        # A religacao automatica nao ressuscita relacao que
        # o Carlos tirou na mao (liga direto no nucleo).
        removidas = lem.setdefault("relacoes_removidas", [])
        registro = {"para_id": para_id, "rotulo": rotulo}
        if registro not in removidas:
            removidas.append(registro)
        lem["atualizado_em"] = _hoje()
        return True
    return False


def editar_relacao_rotulo(dados, de_id, para_id, rotulo_antigo,
                          rotulo_novo):
    """Renomeia o rotulo da relacao; vira manual (Carlos editou)."""
    rotulo_novo = str(rotulo_novo or "").strip()
    if not rotulo_novo or _PADRAO_DOCUMENTO.search(rotulo_novo):
        return False
    lem = _achar_por_id(dados, de_id)
    if lem is None:
        return False
    for rel in lem.get("relacoes") or []:
        if rel.get("para_id") == para_id \
                and normalizar_texto(rel.get("rotulo", "")) \
                == normalizar_texto(rotulo_antigo):
            rel["rotulo"] = rotulo_novo
            rel["manual"] = True
            rel["origem"] = "manual"
            lem["atualizado_em"] = _hoje()
            return True
    return False


def atualizar_entidade(ent_id, nome=None, nota=None,
                       tipo_entidade=None, dados=None, salvar=True):
    """Edicao manual do no (tela Memoria): nome, nota livre e
    tipo. Marca manual=True -- a extracao nunca mais sobrescreve.
    Devolve a entidade ou None (documento recusado / nao achou)."""
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    lem = _achar_por_id(dados, ent_id)
    if lem is None:
        return None
    nome = str(nome or "").strip() if nome is not None else None
    nota = str(nota or "").strip() if nota is not None else None
    if (nome and _PADRAO_DOCUMENTO.search(nome)) \
            or (nota and _PADRAO_DOCUMENTO.search(nota)):
        return None
    if nome and eh_nome_generico(nome):
        # "Filha" e relacao, nao nome de no (v6.7.7): renomear
        # pra generico recriaria o no solto que o Carlos juntou.
        return None
    if lem.get("dono") and nome and normalizar_texto(nome) \
            != normalizar_texto(lem.get("titulo", "")):
        # Editar o no do dono na mao e pedido explicito:
        # a ancora do nucleo acompanha (v6.7.10 adendo).
        try:
            import identidade as _identidade
            _identidade.aplicar_nome_dono(
                dados, nome.split()[0], nome_completo=nome)
        except Exception:
            pass
    if eh_entidade_nucleo(lem):
        # O centro nao se renomeia nem muda de tipo (v6.7.10).
        if nome and normalizar_texto(nome) != normalizar_texto(
                NOME_NUCLEO):
            return None
        nome = None
        tipo_entidade = None
    elif nome and eh_nome_nucleo(nome):
        return None
    if nome:
        if normalizar_texto(nome) != normalizar_texto(lem["titulo"]):
            # Nome antigo vira alias: busca e dedup continuam
            # achando a entidade pelo nome de antes.
            aliases = lem.setdefault("aliases", [])
            if lem["titulo"] not in aliases:
                aliases.append(lem["titulo"])
        lem["titulo"] = nome
        for outra in dados.get("lembrancas", []):
            for rel in (outra.get("relacoes") or []) \
                    if isinstance(outra, dict) else []:
                if rel.get("para_id") == ent_id:
                    rel["para_nome"] = nome
    if nota is not None:
        lem["nota"] = nota
    if tipo_entidade in TIPOS_ENTIDADE:
        lem["tipo_entidade"] = tipo_entidade
        lem["categoria"] = _TIPO_PARA_CATEGORIA[tipo_entidade]
    lem["manual"] = True
    lem["origem"] = "manual"
    lem["atualizado_em"] = _hoje()
    try:
        garantir_conexao_nucleo(dados)
    except Exception:
        pass
    if salvar:
        salvar_memoria(dados)
    return lem


def registrar_aparelho_rede(nome, tipo="", fabricante="",
                           modelo="", ip="", dados=None,
                           salvar=True, fonte="anuncio",
                           proprio=False, servicos=""):
    """Aparelho da rede identificado (v6.8.4) vira no na
    memoria: 'Ar do Quarto --aparelho de--> Carlos' (sem o
    Carlos no grafo, ligado ao nucleo). Repetir reforca,
    nao duplica; edicao manual do Carlos nao e sobrescrita.
    fonte (v6.9.9): 'anuncio' (mDNS/SSDP), 'carlos' (nome
    dado no chat) ou 'proprio' (este computador, onde o
    Ultron mora). Devolve a entidade ou None."""
    nome = str(nome or "").strip()[:60]
    if not nome or _PADRAO_DOCUMENTO.search(nome) \
            or eh_nome_nucleo(nome) or eh_nome_generico(nome):
        return None
    eh_proprio = bool(proprio) or fonte == "proprio"
    dados_proprios = dados is None
    if dados_proprios:
        dados = carregar_memoria()
    partes = [p for p in (tipo, fabricante,
                          ("modelo %s" % modelo)
                          if modelo else "") if p]
    if eh_proprio:
        detalhe = ("Este computador, onde o Ultron mora"
                   " — a casa dele na rede do Carlos")
    else:
        detalhe = "Aparelho na rede local do Carlos"
    if partes and not eh_proprio:
        detalhe += ": " + " ".join(partes)
    if ip:
        detalhe += " (IP %s)" % ip
    if servicos:
        detalhe += ". Serviços abertos anunciados: %s" % (
            str(servicos)[:160])
    if eh_proprio:
        detalhe += ". Nome dado pelo Carlos."
    elif fonte == "carlos":
        detalhe += ". Nome dado pelo Carlos no chat."
    else:
        detalhe += (". Identificado pelo anuncio na rede "
                    "(mDNS/SSDP).")
    lem, criada = obter_ou_criar_entidade(
        dados, nome, "coisa", origem="rede", importancia=6)
    if not criada:
        lem["proof_count"] = int(lem.get("proof_count") or 1) + 1
    if not lem.get("manual"):
        lem["detalhe"] = detalhe
        lem["tipo_entidade"] = "coisa"
        lem["categoria"] = _TIPO_PARA_CATEGORIA["coisa"]
    for alias in (tipo, fabricante, modelo):
        alias = str(alias or "").strip()
        if alias and alias not in (lem.get("aliases") or []) \
                and normalizar_texto(alias) != \
                normalizar_texto(nome):
            lem.setdefault("aliases", []).append(alias)
    carlos = next((l for l in _ativas(dados)
                   if _eh_carlos(l)), None)
    if carlos is not None:
        _criar_relacao_direta(lem, carlos, "aparelho de",
                              origem="rede")
    garantir_conexao_nucleo(dados)
    if salvar and dados_proprios:
        salvar_memoria(dados)
    return lem


def registrar_aprendizado(assunto, resumo, fonte="",
                          dados=None, salvar=True):
    """Sede de sabedoria (v6.9.9): fato/conhecimento
    aprendido pesquisando vira no curto na galaxia, ligado
    ao nucleo, com a fonte anotada. Resumo curto (teto),
    sem texto cru, sem documento/segredo; repetir reforca
    sem duplicar e edicao manual nao e sobrescrita.
    Regra de comportamento NAO entra aqui: ela espera a
    aprovacao da Muse na carta (sabedoria.py)."""
    assunto = str(assunto or "").strip()[:60]
    resumo = re.sub(r"\s+", " ",
                    str(resumo or "").strip())[:320]
    fonte = re.sub(r"\s+", " ",
                   str(fonte or "").strip())[:200]
    if not assunto or not resumo \
            or _PADRAO_DOCUMENTO.search(assunto + " " + resumo) \
            or eh_nome_nucleo(assunto) \
            or eh_nome_generico(assunto):
        return None
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    detalhe = resumo
    if fonte:
        detalhe += " Fonte: %s." % fonte
    lem, criada = obter_ou_criar_entidade(
        dados, assunto, "fato", origem="sabedoria",
        importancia=6)
    if not criada:
        lem["proof_count"] = int(lem.get("proof_count") or 1) + 1
    if not lem.get("manual"):
        lem["detalhe"] = detalhe
        lem["categoria"] = "Estudo"
        lem["origem"] = "sabedoria"
    # Ligado ao nucleo: e o que ELE aprendeu (galaxia dele).
    try:
        nucleo = garantir_nucleo(dados)
        _criar_relacao_direta(lem, nucleo, "aprendido por",
                              origem="sabedoria")
    except Exception:
        pass
    garantir_conexao_nucleo(dados)
    if salvar and proprio:
        salvar_memoria(dados)
    return lem


def adicionar_lembranca(texto_input):
    # Recusa guardar documento por seguranca. Retorna False nesse caso.
    # v6.7.6: texto repetido reforca (proof_count) em vez de duplicar.
    if _PADRAO_DOCUMENTO.search(texto_input or ""):
        return False
    texto = (texto_input or "").strip()
    if not texto:
        return False
    if eh_nome_generico(texto):
        # Novo no chamado so "Filha"/"Mae" etc. nao entra
        # (v6.7.7): cria com o nome da pessoa e anota a relacao.
        return False
    dados = carregar_memoria()
    if eh_nome_nucleo(texto):
        garantir_nucleo(dados)
        salvar_memoria(dados)
        return True
    alvo = normalizar_texto(texto)
    for lem in _ativas(dados):
        if normalizar_texto(lem.get("detalhe", "")) == alvo \
                or normalizar_texto(lem.get("titulo", "")) == alvo:
            lem["proof_count"] = int(lem.get("proof_count") or 1) + 1
            lem["atualizado_em"] = _hoje()
            salvar_memoria(dados)
            return True
    categoria = "Outras coisas"
    tipo = "fato"
    if "se chama" in texto.lower() or "amigo" in texto.lower() or "nome" in texto.lower():
        categoria, tipo = "Pessoas", "pessoa"
    elif "projeto" in texto.lower() or "trabalho" in texto.lower():
        categoria, tipo = "Projetos", "coisa"
    _nova_entidade(dados, texto[:30], tipo, detalhe=texto,
                   categoria=categoria, origem="manual", manual=True)
    garantir_conexao_nucleo(dados)
    salvar_memoria(dados)
    return True


# ------------------------------------------------------ consolidacao --
def _similaridade(a, b):
    ta = set(_tokens("%s %s" % (a.get("titulo", ""),
                                a.get("detalhe", ""))))
    tb = set(_tokens("%s %s" % (b.get("titulo", ""),
                                b.get("detalhe", ""))))
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / float(len(ta | tb))


def consolidar_memoria(dados=None, salvar=True):
    """Agrupa lembrancas duplicadas/repetidas SEM apagar o
    original: a repetida vira status "arquivada" (some do grafo
    e da busca, continua no JSON com fundida_em apontando pra
    principal), proof_count e evidencias somam, relacoes migram.
    Manual nunca e arquivada. Devolve o relatorio da passada."""
    proprio = dados is None
    # Snapshot ANTES da migracao: religacao que a migracao
    # fizer nesta passada conta no relatorio (v6.7.10).
    _pares_antes = {
        (l.get("id"), r.get("para_id"),
         normalizar_texto(r.get("rotulo", "")))
        for l in (dados or {}).get("lembrancas", [])
        if isinstance(l, dict)
        for r in (l.get("relacoes") or []) if isinstance(r, dict)
        and r.get("status", "ativa") == "ativa"} \
        if isinstance(dados, dict) else set()
    if proprio:
        dados = carregar_memoria()
    else:
        dados = migrar_memoria(dados)
    relatorio = {"grupos": 0, "arquivadas": 0,
                 "relacoes_dedup": 0, "genericas_juntadas": 0,
                 "genericas_pendentes": [], "religados": 0}
    # v6.7.7: no generico de parentesco ("Filha") solto junta
    # com a pessoa nomeada que ja tem a relacao/nota, quando da
    # pra saber quem e (candidata unica ou nome na evidencia).
    try:
        juntadas, pendentes = _juntar_genericos_consolidacao(dados)
        relatorio["genericas_juntadas"] = juntadas
        relatorio["genericas_pendentes"] = pendentes
        relatorio["arquivadas"] += juntadas
    except Exception:
        pass
    ativas = _ativas(dados)
    # Principal primeiro: manual, depois maior proof, depois antiga.
    ativas.sort(key=lambda l: (not l.get("manual"),
                               -int(l.get("proof_count") or 1)))
    arquivadas = set()
    grupos_passada = set()
    for i, principal in enumerate(ativas):
        if principal["id"] in arquivadas \
                or eh_entidade_nucleo(principal):
            continue
        for outra in ativas[i + 1:]:
            if outra["id"] in arquivadas or outra.get("manual") \
                    or eh_entidade_nucleo(outra):
                continue
            mesmo_titulo = normalizar_texto(principal["titulo"]) \
                == normalizar_texto(outra["titulo"])
            if not mesmo_titulo and _similaridade(principal, outra) < 0.85:
                continue
            # Funde outra -> principal, sem perder o original.
            principal["proof_count"] = int(
                principal.get("proof_count") or 1) \
                + int(outra.get("proof_count") or 1)
            for ev in outra.get("evidencias") or []:
                if ev not in principal["evidencias"]:
                    principal["evidencias"].append(ev)
            if not principal.get("nota") and outra.get("nota"):
                principal["nota"] = outra["nota"]
            detalhe_outra = str(outra.get("detalhe", "") or "")
            if detalhe_outra and normalizar_texto(detalhe_outra) \
                    not in normalizar_texto(principal.get("detalhe", "")) \
                    and len(principal.get("detalhe", "")) < 240:
                principal["detalhe"] = (
                    principal.get("detalhe", "") + " | "
                    + detalhe_outra).strip(" |")[:300]
            if not mesmo_titulo \
                    and outra["titulo"] not in principal["aliases"]:
                principal["aliases"].append(outra["titulo"])
            for rel in outra.get("relacoes") or []:
                if rel.get("status", "ativa") != "ativa":
                    continue
                _r, resultado = adicionar_relacao(
                    dados, principal["id"],
                    rel.get("para_nome", ""), rel.get("rotulo", ""),
                    origem=rel.get("origem", "conversa"),
                    manual=bool(rel.get("manual")))
                if resultado == "reforcada":
                    relatorio["relacoes_dedup"] += 1
            # Quem apontava pra arquivada passa a apontar pra principal.
            for lem in dados.get("lembrancas", []):
                if not isinstance(lem, dict):
                    continue
                for rel in lem.get("relacoes") or []:
                    if rel.get("para_id") == outra["id"]:
                        rel["para_id"] = principal["id"]
                        rel["para_nome"] = principal["titulo"]
            outra["status"] = "arquivada"
            outra["fundida_em"] = principal["id"]
            outra["consolidada_em"] = _hoje()
            arquivadas.add(outra["id"])
            grupos_passada.add(principal["id"])
            relatorio["arquivadas"] += 1
    relatorio["grupos"] = len(grupos_passada)
    try:
        garantir_conexao_nucleo(dados)
    except Exception:
        pass
    relatorio["religados"] = sum(
        1 for l in dados.get("lembrancas", [])
        if isinstance(l, dict)
        for r in (l.get("relacoes") or [])
        if isinstance(r, dict)
        and r.get("status", "ativa") == "ativa"
        and r.get("origem") == "automatica"
        and (l.get("id"), r.get("para_id"),
             normalizar_texto(r.get("rotulo", "")))
        not in _pares_antes)
    # Relacoes duplicadas dentro da mesma entidade.
    for lem in _ativas(dados):
        vistas, limpas = set(), []
        for rel in lem.get("relacoes") or []:
            chave = (rel.get("para_id"),
                     normalizar_texto(rel.get("rotulo", "")),
                     rel.get("status", "ativa"))
            if chave in vistas and chave[2] == "ativa":
                relatorio["relacoes_dedup"] += 1
                continue
            vistas.add(chave)
            limpas.append(rel)
        lem["relacoes"] = limpas
    if salvar and (proprio or relatorio["arquivadas"]
                   or relatorio["relacoes_dedup"]
                   or relatorio["religados"]):
        salvar_memoria(dados)
    return relatorio


# ------------------------------------------------------------ busca --
def _texto_documento(lem):
    # Pesos por repeticao: titulo/alias pesam 3, nota e relacoes
    # pesam 2 -- e assim que "filha" acha a Yasmin (nota "minha
    # filha" + relacao "filha de") mesmo sem a palavra no detalhe.
    relacoes = " ".join(
        "%s %s" % (r.get("rotulo", ""), r.get("para_nome", ""))
        for r in (lem.get("relacoes") or [])
        if r.get("status", "ativa") == "ativa")
    partes = ([lem.get("titulo", "")] * 3
              + list(lem.get("aliases") or []) * 3
              + [lem.get("nota", "")] * 2
              + [relacoes] * 2
              + [lem.get("detalhe", ""), lem.get("categoria", ""),
                 lem.get("tipo_entidade", "")])
    return " ".join(str(p) for p in partes if p)


def _relacoes_texto(dados, lem):
    linhas = []
    for rel in lem.get("relacoes") or []:
        if rel.get("status", "ativa") == "ativa":
            linhas.append("%s — %s → %s" % (
                lem.get("titulo", ""), rel.get("rotulo", ""),
                rel.get("para_nome", "")))
    for outra in _ativas(dados):
        if outra["id"] == lem["id"]:
            continue
        for rel in outra.get("relacoes") or []:
            if rel.get("status", "ativa") == "ativa" \
                    and rel.get("para_id") == lem["id"]:
                linhas.append("%s — %s → %s" % (
                    outra.get("titulo", ""), rel.get("rotulo", ""),
                    lem.get("titulo", "")))
    return linhas


def _recencia(lem):
    for campo in ("ultimo_acesso", "atualizado_em", "criado_em"):
        valor = str(lem.get(campo, "") or "")[:10]
        try:
            dias = (date.today()
                    - date.fromisoformat(valor)).days
            return 0.99 ** max(0, dias)
        except Exception:
            continue
    return 0.5


def buscar_contexto(pergunta, limite=8, orcamento=1200,
                    dados=None, registrar_acesso=True):
    # v6.7.7: tempo real da busca medido (desempenho.py) --
    # gargalo aqui vira ideia da Autoevolucao.
    import time as _tempo
    _inicio = _tempo.perf_counter()
    try:
        return _buscar_contexto_impl(
            pergunta, limite=limite, orcamento=orcamento,
            dados=dados, registrar_acesso=registrar_acesso)
    finally:
        try:
            import desempenho
            desempenho.registrar(
                "busca_memoria",
                (_tempo.perf_counter() - _inicio) * 1000.0)
        except Exception:
            pass


def _buscar_contexto_impl(pergunta, limite=8, orcamento=1200,
                          dados=None, registrar_acesso=True):
    """Contexto relevante pra pergunta: BM25 (acentos/stopwords
    PT-BR, stemming leve) fundido com entidade exata, vizinho no
    grafo (1 salto), importancia, recencia e proof_count.
    Devolve ate `limite` itens dentro do orcamento de caracteres,
    cada um com as relacoes do no. Arquivada/substituida fora."""
    proprio = dados is None
    if proprio:
        try:
            dados = carregar_memoria()
        except Exception:
            return []
    else:
        dados = migrar_memoria(dados)
    if eh_nome_nucleo(str(pergunta or "").strip(" .!?")):
        nucleo = garantir_nucleo(dados)
        return [{
            "id": nucleo["id"], "titulo": nucleo["titulo"],
            "detalhe": nucleo.get("detalhe", ""),
            "nota": nucleo.get("nota", ""),
            "categoria": nucleo.get("categoria", "Núcleo"),
            "tipo_entidade": nucleo.get("tipo_entidade", "fato"),
            "relacoes": _relacoes_texto(dados, nucleo)[:8],
            "score": 1.0,
        }]
    consulta = _tokens(pergunta)
    if not consulta:
        return []
    ativas = _ativas(dados)
    if not ativas:
        return []
    documentos = [Counter(_tokens(_texto_documento(l)))
                  for l in ativas]
    tamanhos = [sum(d.values()) or 1 for d in documentos]
    media = sum(tamanhos) / float(len(tamanhos))
    total = len(ativas)
    frequencia_doc = Counter()
    for doc in documentos:
        for termo in doc:
            frequencia_doc[termo] += 1
    consulta_norm = " " + normalizar_texto(pergunta) + " "
    termos_consulta = set(consulta)
    bm25 = []
    for doc, tamanho in zip(documentos, tamanhos):
        pontos = 0.0
        for termo in termos_consulta:
            freq = doc.get(termo, 0)
            if not freq:
                continue
            idf = math.log(1 + (total - frequencia_doc[termo] + 0.5)
                           / (frequencia_doc[termo] + 0.5))
            pontos += idf * (freq * 2.5) / (
                freq + 1.5 * (0.25 + 0.75 * tamanho / media))
        bm25.append(pontos)
    maior = max(bm25) if bm25 else 0.0
    scores = []
    relevantes = []
    casadas = set()
    for i, lem in enumerate(ativas):
        nomes = [n for n in [lem.get("titulo", "")]
                 + list(lem.get("aliases") or [])
                 if normalizar_texto(n) != "ultron"]
        entidade_exata = any(
            normalizar_texto(n)
            and (" %s " % normalizar_texto(n)) in consulta_norm
            for n in nomes)
        nota_rotulos = set(_tokens("%s %s" % (
            lem.get("nota", ""),
            " ".join(r.get("rotulo", "")
                     for r in (lem.get("relacoes") or [])))))
        sinal_nota = bool(termos_consulta & nota_rotulos)
        if entidade_exata or sinal_nota:
            # Termo que casa nota/rotulo ("filha") tambem puxa
            # o no e as relacoes dele (vizinhos de 1 salto).
            casadas.add(lem["id"])
        score = 0.55 * (bm25[i] / maior if maior else 0.0)
        score += 0.20 if entidade_exata else 0.0
        score += 0.10 if sinal_nota else 0.0
        score += 0.10 * (int(lem.get("importancia") or 5) / 10.0)
        score += 0.05 * _recencia(lem)
        score += 0.02 * math.log1p(int(lem.get("proof_count") or 1))
        if lem.get("manual") or lem.get("fixada"):
            score += 0.03
        scores.append(score)
        # Portao de relevancia: importancia/recencia sozinhas nao
        # trazem ninguem -- precisa casar texto, entidade ou nota.
        relevantes.append(bool(bm25[i] > 0 or entidade_exata
                               or sinal_nota))
    # Vizinho no grafo (1 salto) de entidade citada ganha bonus:
    # perguntou da Yasmin, o Carlos (filha de) vem junto.
    vizinhos = set()
    for lem in ativas:
        for rel in lem.get("relacoes") or []:
            if rel.get("status", "ativa") != "ativa":
                continue
            if lem["id"] in casadas:
                vizinhos.add(rel.get("para_id"))
            if rel.get("para_id") in casadas:
                vizinhos.add(lem["id"])
    for i, lem in enumerate(ativas):
        if lem["id"] in vizinhos and lem["id"] not in casadas:
            scores[i] += 0.10
            relevantes[i] = True
    ordem = sorted(range(total), key=lambda i: -scores[i])
    resultado, gasto = [], 0
    for i in ordem:
        if len(resultado) >= max(int(limite), 0):
            break
        if not relevantes[i] or scores[i] <= 0.08:
            continue
        lem = ativas[i]
        relacoes = _relacoes_texto(dados, lem)
        if eh_entidade_nucleo(lem):
            relacoes = relacoes[:8]
        item = {
            "id": lem["id"],
            "titulo": lem.get("titulo", ""),
            "detalhe": lem.get("detalhe", ""),
            "nota": lem.get("nota", ""),
            "categoria": lem.get("categoria", ""),
            "tipo_entidade": lem.get("tipo_entidade", "fato"),
            "relacoes": relacoes,
            "score": round(scores[i], 4),
        }
        custo = len(item["titulo"]) + len(item["detalhe"]) \
            + len(item["nota"]) \
            + sum(len(r) for r in relacoes) + 8
        if resultado and gasto + custo > int(orcamento):
            continue
        gasto += custo
        resultado.append(item)
    if registrar_acesso and resultado:
        mudou = False
        ids = {item["id"] for item in resultado}
        for lem in ativas:
            if lem["id"] in ids and lem.get("ultimo_acesso") != _hoje():
                lem["ultimo_acesso"] = _hoje()
                mudou = True
        if mudou and proprio:
            try:
                salvar_memoria(dados)
            except Exception:
                pass
    return resultado


def contexto_core(dados=None, orcamento=600):
    """Bloco core (sempre no prompt): fixadas, manuais e
    importantes (>= 8), 1 linha cada, dentro do orcamento."""
    if dados is None:
        try:
            dados = carregar_memoria()
        except Exception:
            return ""
    else:
        dados = migrar_memoria(dados)
    candidatas = [l for l in _ativas(dados)
                  if not eh_entidade_nucleo(l)
                  and (l.get("fixada") or l.get("manual")
                       or int(l.get("importancia") or 5) >= 8)]
    candidatas.sort(key=lambda l: (
        not l.get("fixada"), not l.get("manual"),
        -int(l.get("importancia") or 5)))
    linhas, gasto = [], 0
    for lem in candidatas:
        relacoes = _relacoes_texto(dados, lem)
        texto = "- %s (%s)" % (lem.get("titulo", ""),
                               lem.get("tipo_entidade", "fato"))
        if lem.get("nota"):
            texto += ": " + lem["nota"]
        elif lem.get("detalhe") \
                and lem["detalhe"] != lem.get("titulo"):
            texto += ": " + str(lem["detalhe"])[:80]
        if relacoes:
            texto += "; " + "; ".join(relacoes[:2])
        if linhas and gasto + len(texto) > int(orcamento):
            continue
        gasto += len(texto) + 1
        linhas.append(texto)
    try:
        import identidade as _identidade
        identidade_txt = _identidade.contexto_identidade(
            dados=dados)
    except Exception:
        identidade_txt = ""
    if not linhas:
        return identidade_txt
    return (identidade_txt + "\n" if identidade_txt else "") \
        + "Memória principal (sempre vale):\n" \
        + "\n".join(linhas)


# ------------------------------------------- aprender da conversa --
_PARENTESCO = {
    # palavra -> (artigo possessivo, rotulo da relacao)
    "filha": ("minha", "filha de"), "filho": ("meu", "filho de"),
    "mae": ("minha", "mãe de"), "pai": ("meu", "pai de"),
    "irma": ("minha", "irmã de"), "irmao": ("meu", "irmão de"),
    "esposa": ("minha", "esposa de"), "marido": ("meu", "marido de"),
    "namorada": ("minha", "namorada de"),
    "namorado": ("meu", "namorado de"),
    "amiga": ("minha", "amiga de"), "amigo": ("meu", "amigo de"),
    "prima": ("minha", "prima de"), "primo": ("meu", "primo de"),
    "tia": ("minha", "tia de"), "tio": ("meu", "tio de"),
    "avo": ("minha", "avó de"), "neta": ("minha", "neta de"),
    "neto": ("meu", "neto de"), "cunhada": ("minha", "cunhada de"),
    "cunhado": ("meu", "cunhado de"), "sogra": ("minha", "sogra de"),
    "sogro": ("meu", "sogro de"), "vizinha": ("minha", "vizinha de"),
    "vizinho": ("meu", "vizinho de"), "chefe": ("meu", "chefe de"),
    "aluna": ("minha", "aluna de"), "aluno": ("meu", "aluno de"),
    "professora": ("minha", "professora de"),
    "professor": ("meu", "professor de"),
    "diretora": ("minha", "diretora de"),
    "diretor": ("meu", "diretor de"),
}
# "avo" sem acento cobre avo e avo; o rotulo usa a forma digitada.
_PRONOMES = {"eu", "voce", "vc", "ele", "ela", "isso", "isto",
             "aquilo", "quem", "qual", "ninguem", "alguem", "todos",
             "tudo", "nada", "aqui", "ali", "la", "sim", "nao"}
_DIAS = {"segunda", "terca", "quarta", "quinta", "sexta",
         "sabado", "domingo"}


def _limpar_nome(texto, max_palavras=4):
    """Nome de entidade a partir da frase, ou None se nao parece
    nome (pronome, pergunta, frase longa, documento)."""
    nome = str(texto or "").strip(" .!?,;:\"'")
    nome = re.sub(r"^(o|a|os|as|um|uma)\s+", "", nome,
                  flags=re.IGNORECASE)
    nome = re.sub(r"\s+(agora|hoje|ta|tá|viu|sabia)$", "", nome,
                  flags=re.IGNORECASE).strip(" .!?,")
    if not nome or _PADRAO_DOCUMENTO.search(nome):
        return None
    palavras = nome.split()
    if len(palavras) > max_palavras:
        return None
    if eh_nome_generico(nome):
        # "filha"/"minha mae" e relacao, nunca entidade (v6.7.7).
        return None
    if normalizar_texto(palavras[0]) in _PRONOMES:
        return None
    if any(not re.fullmatch(r"[A-Za-zÀ-ú0-9'’-]+", p)
           for p in palavras):
        return None
    if nome == nome.lower():
        nome = " ".join(p[:1].upper() + p[1:] for p in palavras)
    return nome


# --------------------------------- juntar nos / pedido de memoria --
# v6.7.7: o Carlos tinha "Filha" e "Yasmin" separados no grafo,
# pediu no chat pra juntar e nada juntou. Aqui mora a juncao de
# verdade + o interceptador de pedido de memoria (juntar /
# corrigir / apagar lembranca), sempre local, sem cerebro.
def eh_nome_generico(nome):
    """True se o nome e so parentesco generico: "filha", "mae",
    "minha filha", "meu pai", "filhas"... Isso e relacao/nota,
    nunca entidade. Nome proprio com parentesco junto
    ("Yasmin", "Ana Maria") nao e generico."""
    t = normalizar_texto(nome).strip(" .!?,")
    if not t:
        return False
    palavras = t.split()
    if len(palavras) == 2 and palavras[0] in ("minha", "meu",
                                              "a", "o"):
        palavras = palavras[1:]
    if len(palavras) != 1:
        return False
    palavra = palavras[0]
    if palavra in _PARENTESCO:
        return True
    # Plural: filhas->filha, maes->mae, irmaos->irmao (aprox.).
    for corte in (palavra[:-1], palavra[:-2],
                  palavra[:-2] + "o" if palavra.endswith("os")
                  else palavra):
        if corte in _PARENTESCO:
            return True
    return False


def _palavra_generica(nome):
    """A palavra de parentesco de um nome generico, ou ''."""
    t = normalizar_texto(nome).strip(" .!?,")
    palavras = t.split()
    if len(palavras) == 2 and palavras[0] in ("minha", "meu",
                                              "a", "o"):
        palavras = palavras[1:]
    if len(palavras) == 1 and palavras[0] in _PARENTESCO:
        return palavras[0]
    return ""


def _achar_no_generico(dados, palavra):
    """No ativo cujo TITULO e so a palavra generica (alias nao
    conta: alias "Filha" numa pessoa nomeada ja e o estado certo)."""
    alvo = normalizar_texto(palavra)
    for lem in _ativas(dados):
        if normalizar_texto(lem.get("titulo", "")) == alvo:
            return lem
    return None


def _escolher_principal(a, b):
    """Quem fica na juncao: nome proprio vence generico
    (Yasmin fica, Filha vira alias); depois fixada/manual,
    importancia e proof_count."""
    def pontos(lem):
        return (
            0 if eh_nome_generico(lem.get("titulo", "")) else 1,
            1 if lem.get("fixada") else 0,
            1 if lem.get("manual") else 0,
            int(lem.get("importancia") or 5),
            int(lem.get("proof_count") or 1),
            len(str(lem.get("titulo", ""))),
        )
    return (a, b) if pontos(a) >= pontos(b) else (b, a)


def _juntar_textos(atual, novo, limite=300):
    atual = str(atual or "").strip()
    novo = str(novo or "").strip()
    if not novo or normalizar_texto(novo) in normalizar_texto(atual):
        return atual
    if not atual:
        return novo[:limite]
    return (atual + " | " + novo)[:limite]


def mesclar_entidades(dados, id_a, id_b):
    """Junta duas entidades num no so, de verdade.

    Principal: nome proprio vence generico. O outro vira alias
    (+ nota/relacao de parentesco quando era generico: Yasmin
    ganha nota "minha filha" e Yasmin --filha de--> Carlos),
    notas/detalhes/aliases/evidencias/importancia/proof somam,
    relacoes dos dois migram (quem apontava pro removido passa
    a apontar pro principal, sem auto-ligacao nem duplicata) e
    o duplicado sai do grafo como "arquivada" (original fica
    no JSON com fundida_em -- nada se perde). Nao salva: quem
    chama salva. Devolve dict ou None se nao achou os dois."""
    a = _achar_por_id(dados, id_a)
    b = _achar_por_id(dados, id_b)
    if a is None or b is None:
        return None
    if (a.get("dono") or _eh_carlos(a)) != \
            (b.get("dono") or _eh_carlos(b)):
        # Dono nao funde com outra pessoa (v6.7.10 adendo):
        # Carlos e Yasmin sao pessoas diferentes, sempre.
        dono = a if (a.get("dono") or _eh_carlos(a)) else b
        outro = b if dono is a else a
        return {"ok": False, "dono_nao_junta": True,
                "principal_id": dono["id"],
                "principal": dono.get("titulo", ""),
                "removida": outro.get("titulo", "")}
    if eh_entidade_nucleo(a) or eh_entidade_nucleo(b):
        # Juntar COM o nucleo e LIGAR no centro (v6.7.10):
        # ninguem funde no centro nem some do grafo.
        nucleo = garantir_nucleo(dados)
        outro = b if eh_entidade_nucleo(a) else a
        if eh_entidade_nucleo(outro):
            return {"ok": True, "ja_juntos": True,
                    "ligado_nucleo": True,
                    "principal_id": nucleo["id"],
                    "principal": nucleo["titulo"],
                    "removida": nucleo["titulo"]}
        ja = _relacao_ativa_existe(outro, nucleo["id"]) is not None
        _criar_relacao_direta(outro, nucleo,
                              _ROTULO_LIGADO_NUCLEO,
                              origem="manual")
        garantir_conexao_nucleo(dados)
        return {"ok": True, "ja_juntos": ja,
                "ligado_nucleo": True,
                "principal_id": outro["id"],
                "principal": outro.get("titulo", ""),
                "removida": nucleo["titulo"],
                "nota": outro.get("nota", "")}
    if a["id"] == b["id"]:
        return {"ok": True, "ja_juntos": True,
                "principal_id": a["id"],
                "principal": a.get("titulo", ""),
                "removida": a.get("titulo", "")}
    principal, outra = _escolher_principal(a, b)
    palavra = _palavra_generica(outra.get("titulo", ""))
    # Aliases: titulo e aliases da outra viram alias do principal.
    aliases = principal.setdefault("aliases", [])
    for nome in [outra.get("titulo", "")] + list(
            outra.get("aliases") or []):
        nome = str(nome or "").strip()
        if nome and normalizar_texto(nome) != normalizar_texto(
                principal.get("titulo", "")) \
                and nome not in aliases:
            aliases.append(nome)
    # Nota/detalhe: junta sem repetir; generico vira nota de
    # parentesco ("minha filha") se ainda nao estiver la.
    if palavra and palavra in _PARENTESCO:
        artigo, _rotulo = _PARENTESCO[palavra]
        nota_parentesco = "%s %s" % (artigo, palavra)
        if palavra not in normalizar_texto(principal.get("nota", "")):
            principal["nota"] = _juntar_textos(
                principal.get("nota", ""), nota_parentesco, 200)
    principal["nota"] = _juntar_textos(
        principal.get("nota", ""), outra.get("nota", ""), 200)
    detalhe_outra = str(outra.get("detalhe", "") or "")
    if normalizar_texto(detalhe_outra) not in (
            normalizar_texto(outra.get("titulo", "")), ""):
        principal["detalhe"] = _juntar_textos(
            principal.get("detalhe", ""), detalhe_outra)
    if not principal.get("detalhe"):
        principal["detalhe"] = principal.get("titulo", "")
    # Tipo/importancia/proof/manual/fixada: o melhor dos dois.
    if principal.get("tipo_entidade") == "fato" \
            and outra.get("tipo_entidade") in TIPOS_ENTIDADE \
            and outra.get("tipo_entidade") != "fato":
        principal["tipo_entidade"] = outra["tipo_entidade"]
        principal["categoria"] = _TIPO_PARA_CATEGORIA[
            outra["tipo_entidade"]]
    if palavra and principal.get("tipo_entidade") == "fato":
        principal["tipo_entidade"] = "pessoa"
        principal["categoria"] = _TIPO_PARA_CATEGORIA["pessoa"]
    principal["importancia"] = max(
        int(principal.get("importancia") or 5),
        int(outra.get("importancia") or 5),
        9 if palavra else 1)
    principal["proof_count"] = int(
        principal.get("proof_count") or 1) + int(
        outra.get("proof_count") or 1)
    principal["manual"] = bool(principal.get("manual")
                               or outra.get("manual"))
    principal["fixada"] = bool(principal.get("fixada")
                               or outra.get("fixada"))
    for ev in outra.get("evidencias") or []:
        if ev not in principal.setdefault("evidencias", []):
            principal["evidencias"].append(ev)
    criados = [c for c in (principal.get("criado_em", ""),
                           outra.get("criado_em", "")) if c]
    if criados:
        principal["criado_em"] = min(criados)
    principal["atualizado_em"] = _hoje()
    # Relacoes da outra migram pro principal (copia direta pra
    # preservar manual/proof e nao recriar no generico).
    relacoes = principal.setdefault("relacoes", [])
    chaves = {(r.get("para_id"),
               normalizar_texto(r.get("rotulo", "")),
               r.get("status", "ativa")) for r in relacoes}
    parentesco_para_carlos = palavra
    for rel in list(outra.get("relacoes") or []):
        destino_id = rel.get("para_id")
        if destino_id in (principal["id"], outra["id"]):
            # Auto-ligacao apos a juncao: se era parentesco
            # ("filha de"), vira relacao com o Carlos abaixo.
            rotulo_norm = normalizar_texto(rel.get("rotulo", ""))
            primeira = rotulo_norm.split()[0] if rotulo_norm else ""
            if primeira in _PARENTESCO:
                parentesco_para_carlos = primeira
            continue
        chave = (destino_id,
                 normalizar_texto(rel.get("rotulo", "")),
                 rel.get("status", "ativa"))
        if chave in chaves:
            continue
        nova = copy.deepcopy(rel)
        destino = _achar_por_id(dados, destino_id)
        if destino is not None:
            nova["para_nome"] = destino.get("titulo", "")
        relacoes.append(nova)
        chaves.add(chave)
    # Quem apontava pra outra passa a apontar pro principal;
    # ligacao do principal pra outra some (era ele mesmo).
    for lem in dados.get("lembrancas", []):
        if not isinstance(lem, dict) or lem["id"] == outra["id"]:
            continue
        limpas = []
        for rel in lem.get("relacoes") or []:
            if rel.get("para_id") == outra["id"]:
                if lem["id"] == principal["id"]:
                    rotulo_norm = normalizar_texto(
                        rel.get("rotulo", ""))
                    primeira = (rotulo_norm.split()[0]
                                if rotulo_norm else "")
                    if primeira in _PARENTESCO:
                        parentesco_para_carlos = primeira
                    continue
                rel = copy.deepcopy(rel)
                rel["para_id"] = principal["id"]
                rel["para_nome"] = principal.get("titulo", "")
            limpas.append(rel)
        # Dedup apos reapontar.
        vistas, finais = set(), []
        for rel in limpas:
            chave = (rel.get("para_id"),
                     normalizar_texto(rel.get("rotulo", "")),
                     rel.get("status", "ativa"))
            if chave in vistas and chave[2] == "ativa":
                continue
            vistas.add(chave)
            finais.append(rel)
        lem["relacoes"] = finais
    # Generico juntado = parentesco com o Carlos, garantido.
    if parentesco_para_carlos in _PARENTESCO \
            and normalizar_texto(principal.get("titulo", "")) \
            != "carlos":
        _artigo, rotulo = _PARENTESCO[parentesco_para_carlos]
        carlos = garantir_carlos(dados)
        adicionar_relacao(dados, principal["id"],
                          carlos["titulo"], rotulo,
                          origem="conversa", tipo_para="pessoa")
    outra["status"] = "arquivada"
    outra["fundida_em"] = principal["id"]
    outra["consolidada_em"] = _hoje()
    outra["atualizado_em"] = _hoje()
    garantir_conexao_nucleo(dados)
    return {"ok": True, "ja_juntos": False,
            "principal_id": principal["id"],
            "principal": principal.get("titulo", ""),
            "removida": outra.get("titulo", ""),
            "nota": principal.get("nota", "")}


def juntar_entidades(nome_a, nome_b, dados=None, salvar=True):
    """Junta pelo nome (ou id): "Filha" + "Yasmin" -> um no so.
    Devolve dict com ok/resposta/principal_id. Nao cria no novo:
    se nao achar um dos dois, diz qual faltou."""
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    else:
        dados = migrar_memoria(dados)

    def _achar(nome):
        lem = _achar_por_id(dados, str(nome or ""))
        if lem is not None and lem.get("status", "ativa") == "ativa":
            return lem
        return _achar_entidade(dados, nome)

    a, b = _achar(nome_a), _achar(nome_b)
    faltando = [str(n) for n, lem in ((nome_a, a), (nome_b, b))
                if lem is None]
    if faltando:
        return {"ok": False, "faltando": faltando,
                "resposta": "Não achei %s na memória, Senhor — "
                "confere o nome no grafo da tela Memória que eu "
                "junto na hora." % " nem ".join(
                    "'%s'" % f for f in faltando)}
    if eh_entidade_nucleo(a) or eh_entidade_nucleo(b):
        resultado = mesclar_entidades(dados, a["id"], b["id"])
        if salvar:
            salvar_memoria(dados)
        outro = b if eh_entidade_nucleo(a) else a
        if eh_entidade_nucleo(outro):
            resultado["resposta"] = (
                "O Núcleo Ultron já é o centro da memória, "
                "Carlos — tá ligado em tudo.")
        elif resultado.get("ja_juntos"):
            resultado["resposta"] = (
                "Já tá ligado, Senhor: %s já tem caminho até "
                "o Núcleo Ultron — ninguém tá solto no grafo."
                % outro.get("titulo", ""))
        else:
            resultado["resposta"] = (
                "Liguei, Senhor: %s agora tem ligação direta "
                "com o Núcleo Ultron (não fundi ninguém no centro — "
                "o nó continua existindo). O grafo já "
                "atualizou." % outro.get("titulo", ""))
        return resultado
    if a["id"] == b["id"]:
        return {"ok": True, "ja_juntos": True,
                "principal_id": a["id"],
                "principal": a.get("titulo", ""),
                "resposta": "Já tá junto, Senhor: '%s' e '%s' "
                "são o mesmo nó (%s) — não tem duplicado pra "
                "juntar." % (nome_a, nome_b, a.get("titulo", ""))}
    resultado = mesclar_entidades(dados, a["id"], b["id"])
    if resultado and resultado.get("dono_nao_junta"):
        return {"ok": False, "dono_nao_junta": True,
                "principal_id": resultado.get("principal_id"),
                "resposta": "Não junto você com %s, Senhor — "
                "vocês são pessoas diferentes e o seu nome "
                "tá fixo no núcleo. Pra ligar os nós, fala "
                "'liga %s no núcleo' ou usa o Ligar com no "
                "editor." % (resultado.get("removida", ""),
                             resultado.get("removida", ""))}
    if not resultado or not resultado.get("ok"):
        return {"ok": False,
                "resposta": "Não consegui juntar agora, Senhor — "
                "tenta pelo botão 'Juntar com outro nó' no "
                "editor do nó, na tela Memória."}
    if salvar:
        salvar_memoria(dados)
    principal = _achar_por_id(dados, resultado["principal_id"])
    relacoes = _relacoes_texto(dados, principal) if principal else []
    detalhe = ""
    if principal is not None and principal.get("nota"):
        detalhe += " Nota: %s." % principal["nota"]
    if relacoes:
        detalhe += " Relação: %s." % "; ".join(relacoes[:2])
    resultado["resposta"] = (
        "Juntei, Senhor: '%s' e '%s' viraram um nó só — %s "
        "('%s' virou apelido dela, nada se perdeu).%s "
        "O grafo já atualizou."
        % (nome_a, nome_b, resultado["principal"],
           resultado["removida"], detalhe))
    return resultado


def _juntar_genericos_consolidacao(dados):
    """No generico solto ("Filha") + pessoa nomeada com a
    relacao/nota correspondente: junta quando da pra saber quem
    e. (juntadas, pendentes) -- pendente = generico com mais de
    uma candidata e nenhuma pista de qual e."""
    juntadas, pendentes = 0, []
    for generico in list(_ativas(dados)):
        palavra = _palavra_generica(generico.get("titulo", ""))
        if not palavra or palavra not in _PARENTESCO:
            continue
        artigo, rotulo = _PARENTESCO[palavra]
        candidatas = []
        for lem in _ativas(dados):
            if lem["id"] == generico["id"] \
                    or lem.get("dono") or _eh_carlos(lem) \
                    or eh_nome_generico(lem.get("titulo", "")):
                continue
            tem_relacao = any(
                r.get("status", "ativa") == "ativa"
                and normalizar_texto(r.get("rotulo", ""))
                == normalizar_texto(rotulo)
                for r in (lem.get("relacoes") or []))
            tem_nota = palavra in normalizar_texto(
                lem.get("nota", ""))
            if tem_relacao or tem_nota:
                candidatas.append(lem)
        alvo = None
        if len(candidatas) == 1:
            alvo = candidatas[0]
        elif len(candidatas) > 1:
            pista = normalizar_texto(" ".join([
                str(generico.get("nota", "")),
                str(generico.get("detalhe", ""))]
                + [str(e) for e in
                   (generico.get("evidencias") or [])]))
            com_pista = [c for c in candidatas
                         if normalizar_texto(c.get("titulo", ""))
                         in pista]
            if len(com_pista) == 1:
                alvo = com_pista[0]
        if alvo is None:
            if candidatas:
                pendentes.append(generico.get("titulo", ""))
            continue
        resultado = mesclar_entidades(dados, alvo["id"],
                                      generico["id"])
        if resultado and resultado.get("ok"):
            juntadas += 1
    return juntadas, pendentes


def _parecidos_memoria(dados, nome, limite=4):
    """Titulos ativos parecidos com o nome pedido (pra avisar
    'nao achei X, quis dizer Y?' sem inventar)."""
    alvo = normalizar_texto(nome)
    if not alvo:
        return []
    candidatos = {}
    for lem in _ativas(dados):
        for rotulo in [lem.get("titulo", "")] + list(
                lem.get("aliases") or []):
            norm = normalizar_texto(rotulo)
            if norm:
                candidatos[norm] = lem.get("titulo", "")
    achados = difflib.get_close_matches(
        alvo, list(candidatos), n=limite, cutoff=0.45)
    for norm, titulo in candidatos.items():
        if titulo not in [candidatos[a] for a in achados] and (
                alvo in norm or norm in alvo):
            achados.append(norm)
    vistos, resultado = set(), []
    for norm in achados:
        titulo = candidatos[norm]
        if titulo not in vistos:
            vistos.add(titulo)
            resultado.append(titulo)
    return resultado[:limite]


def apagar_lembranca_memoria(nome, dados=None, salvar=True):
    """Tira o no do grafo (arquiva com registro, sem apagar o
    original do JSON) e limpa as relacoes que apontavam pra
    ele. Aceita nome, alias ou id (botao Apagar do editor).
    Carlos/nucleo nao sai. Dict com ok/resposta."""
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    else:
        dados = migrar_memoria(dados)
    lem = _achar_por_id(dados, nome)
    if lem is not None and lem.get("status", "ativa") != "ativa":
        lem = None
    if lem is None:
        lem = _achar_entidade(dados, nome)
    if lem is None:
        parecidos = _parecidos_memoria(dados, nome)
        dica = (" Parecidos na memória: %s."
                % ", ".join("'%s'" % p for p in parecidos)
                if parecidos else
                " Confere o nome no grafo.")
        return {"ok": False, "parecidos": parecidos,
                "resposta": "Não achei '%s' na memória, Senhor — "
                "nada foi apagado.%s" % (nome, dica)}
    if eh_entidade_nucleo(lem):
        return {"ok": False,
                "resposta": "Esse eu não apago, Senhor: o "
                "Núcleo Ultron é o centro da memória — é nele "
                "que todo mundo tá ligado."}
    if normalizar_texto(lem.get("titulo", "")) == "carlos" \
            or lem.get("fixada"):
        return {"ok": False,
                "resposta": "Esse eu não apago, Senhor: '%s' é "
                "nó principal da memória." % lem.get("titulo", "")}
    titulo = lem.get("titulo", "")
    nomes_apagado = {normalizar_texto(n) for n in
                     [titulo] + list(lem.get("aliases") or [])}
    # Relacoes que apontavam pra ele saem de cena (arquivadas
    # com data, registro fica no JSON -- nada some sem rastro).
    relacoes_limpas = 0
    for outra in dados.get("lembrancas", []):
        if not isinstance(outra, dict) or outra is lem:
            continue
        for rel in outra.get("relacoes") or []:
            if not isinstance(rel, dict):
                continue
            if rel.get("status", "ativa") != "ativa":
                continue
            if rel.get("para_id") == lem.get("id") or \
                    normalizar_texto(rel.get("para_nome", "")) \
                    in nomes_apagado:
                rel["status"] = "arquivada"
                rel["valido_ate"] = _hoje()
                rel["arquivada_motivo"] = "no apagado: %s" % titulo
                relacoes_limpas += 1
        if relacoes_limpas:
            outra["atualizado_em"] = _hoje()
    for rel in lem.get("relacoes") or []:
        if isinstance(rel, dict) and \
                rel.get("status", "ativa") == "ativa":
            rel["status"] = "arquivada"
            rel["valido_ate"] = _hoje()
    lem["status"] = "arquivada"
    lem["apagada_em"] = _hoje()
    lem["apagada_motivo"] = "pedido do Carlos"
    lem["atualizado_em"] = _hoje()
    # Quem dependia dele nao fica solto: religa no nucleo.
    garantir_conexao_nucleo(dados)
    if salvar:
        salvar_memoria(dados)
    extra = (" Limpei %d relação(ões) que apontava(m) pra ele."
             % relacoes_limpas if relacoes_limpas else "")
    return {"ok": True, "principal_id": None,
            "apagado_id": lem.get("id"), "apagado": titulo,
            "relacoes_limpas": relacoes_limpas,
            "resposta": "Apaguei da memória, Senhor: '%s' saiu "
            "do grafo (fica arquivado no arquivo, não some de "
            "vez).%s O grafo já atualizou." % (titulo, extra)}


def _entidades_mencionadas(dados, texto_norm):
    """[(posicao, entidade, termo)] dos nos citados na frase,
    por titulo ou alias, palavra inteira, sem acento."""
    achadas = []
    for lem in _ativas(dados):
        for nome in [lem.get("titulo", "")] + list(
                lem.get("aliases") or []):
            termo = normalizar_texto(nome)
            if len(termo) < 2 or termo == "ultron":
                # 'ultron' na frase e vocativo, nao pedido
                # sobre o nucleo ('ultron, apaga o hiagor').
                continue
            m = re.search(r"\b%s\b" % re.escape(termo), texto_norm)
            if m:
                achadas.append((m.start(), lem, termo))
                break
    achadas.sort(key=lambda item: item[0])
    return achadas


def _limpar_nome_pedido(nome):
    nome = normalizar_texto(nome).strip(" .!?,;:")
    nome = re.sub(r"^(na memoria|no grafo|o no|a lembranca|"
                  r"o|a|os|as|um|uma)\s+", "", nome)
    nome = re.sub(r"\s+(na memoria|no grafo|os dois|as duas|"
                  r"por favor|ai)$", "", nome)
    return nome.strip()


def processar_pedido_memoria(texto, dados=None, salvar=True):
    """Pedido sobre a MEMORIA no chat: juntar nos, corrigir/
    organizar, apagar lembranca, renomear. Executa local ou diz
    em personagem o que faltou -- nunca cai no diario nem no
    cerebro. Devolve dict com resposta (e principal_id pra
    recarregar o grafo ja selecionando), ou None se a frase nao
    e pedido de memoria (segue o fluxo normal)."""
    original = str(texto or "").strip()
    if not original:
        return None
    t = normalizar_texto(original).strip(" .!?")
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    else:
        dados = migrar_memoria(dados)
    contexto = bool(re.search(
        r"\b(memoria|lembranca|lembrancas|grafo)\b|\bnos?\b", t))
    verbo_juntar = bool(re.search(
        r"\b(junta|junte|juntar|juntando|mescla|mescle|mesclar|"
        r"une|unir|funde|fundir)\b", t))
    separados = bool(re.search(r"\bseparad", t))
    mencionadas = _entidades_mencionadas(dados, t)
    ids_mencionados = []
    for _pos, lem, _termo in mencionadas:
        if lem["id"] not in ids_mencionados:
            ids_mencionados.append(lem["id"])

    # --- guardar/aprender na memoria (v7.1.6) ----------------
    # "tudo que aprender cooloque na sua memoria pra nao
    # esquecer de nada" e GUARDAR, nunca apagar. Vira regra
    # aprendida (regras_aprendidas.py, quem normalmente
    # intercepta antes daqui) e confirma em personagem.
    try:
        import regras_aprendidas as _regras_mem
        _guardar = _regras_mem.eh_instrucao_guardar_memoria(
            original)
    except Exception:
        _regras_mem = None
        _guardar = bool(re.search(
            r"\b(nao|nunca|jamais)\b[^.!?]{0,30}\besquec\w*"
            r"\b[^.!?]{0,20}\b(nada|nenhuma|nenhum)\b", t))
    if _guardar:
        resposta = None
        if salvar and _regras_mem is not None:
            try:
                resposta = _regras_mem.\
                    processar_instrucoes_vida(original)
            except Exception:
                resposta = None
        return {"ok": True, "regra_guardar_memoria": True,
                "principal_id": None,
                "resposta": resposta or (
                    "Entendido e guardado, Senhor: tudo que "
                    "eu aprender vai pra minha memória, pra "
                    "não esquecer de nada. Está nas minhas "
                    "regras aprendidas — obedeço sem o "
                    "senhor precisar repetir.")}

    # --- nao apagar / nao esquecer (v7.1.6) ------------------
    # Verbo de apagar NEGADO e ordem de PRESERVAR: "nao
    # apaga o Hiagor", "nao esquece a Yasmin", "nao apaga
    # nada da memoria" nunca apagam. So vale sem outro
    # apagar explicito na mesma frase.
    _verbos_apagar = list(re.finditer(
        r"\b(apaga|apague|apagar|remove|remova|remover|"
        r"exclui|exclua|excluir|esquece|esqueca|esquecer|"
        r"tira|tire|tirar)\b", t))
    _tokens_t = re.findall(r"[a-z0-9]+", t)

    def _verbo_negado(match):
        antes = re.findall(r"[a-z0-9]+", t[:match.start()])
        return any(p in ("nao", "nunca", "jamais", "nem")
                   for p in antes[-3:])

    _apagar_explicito = any(
        not _verbo_negado(m) for m in _verbos_apagar)
    if _verbos_apagar and not _apagar_explicito and (
            contexto or ids_mencionados
            or "nada" in _tokens_t):
        if ids_mencionados:
            _lem = _achar_por_id(dados, ids_mencionados[0])
            _quem = ("'%s'" % _lem.get("titulo", "")
                     if _lem else "isso")
        else:
            _quem = "nada da memória"
        return {"ok": True, "principal_id": None,
                "resposta": "Pode deixar, Senhor: não apago "
                "%s — fica guardado na minha memória."
                % _quem}

    # --- ligar dois nos (ex: 'liga a Yasmin no nucleo') -----
    verbo_ligar = bool(re.search(
        r"\b(liga|ligue|ligar|conecta|conecte|conectar)\b", t))
    if verbo_ligar and len(ids_mencionados) >= 2:
        a = _achar_por_id(dados, ids_mencionados[0])
        b = _achar_por_id(dados, ids_mencionados[1])
        if a is not None and b is not None and a["id"] != b["id"]:
            if eh_entidade_nucleo(b):
                resultado = mesclar_entidades(
                    dados, a["id"], b["id"])
                if salvar:
                    salvar_memoria(dados)
                resultado["resposta"] = (
                    "Liguei, Senhor: %s tem ligação direta com o "
                    "Núcleo Ultron. O grafo já atualizou."
                    % a.get("titulo", ""))
                return resultado
            if eh_entidade_nucleo(a):
                resultado = mesclar_entidades(
                    dados, b["id"], a["id"])
                if salvar:
                    salvar_memoria(dados)
                resultado["resposta"] = (
                    "Liguei, Senhor: %s tem ligação direta com o "
                    "Núcleo Ultron. O grafo já atualizou."
                    % b.get("titulo", ""))
                return resultado
            rel, efeito = adicionar_relacao(
                dados, a["id"], b["titulo"], "ligado a",
                origem="manual", manual=True)
            garantir_conexao_nucleo(dados)
            if salvar:
                salvar_memoria(dados)
            return {"ok": rel is not None,
                    "principal_id": a["id"],
                    "resposta": "Liguei, Senhor: %s — ligado a "
                    "→ %s. O grafo já atualizou."
                    % (a.get("titulo", ""),
                       b.get("titulo", ""))}

    # --- juntar dois nos -------------------------------------------
    if verbo_juntar or (separados and contexto):
        # Vocativo + dois nos ('ultron, junte Yasmin e o
        # nucleo' ja cai em 2; com 3 citados o nucleo so
        # entra se for um dos dois pedidos de verdade).
        if len(ids_mencionados) >= 3:
            sem_nucleo = [i for i in ids_mencionados
                          if not eh_entidade_nucleo(
                              _achar_por_id(dados, i) or {})]
            if len(sem_nucleo) >= 2:
                ids_mencionados = sem_nucleo
        if len(ids_mencionados) >= 2:
            a = _achar_por_id(dados, ids_mencionados[0])
            b = _achar_por_id(dados, ids_mencionados[1])
            return juntar_entidades(a["titulo"], b["titulo"],
                                    dados=dados, salvar=salvar)
        if len(ids_mencionados) == 1 and len(mencionadas) >= 1:
            lem = mencionadas[0][1]
            # Citou dois nomes mas e um no so (titulo + alias):
            # ja esta junto -- confirma em vez de inventar.
            termos = set(re.findall(r"[a-z0-9]+", t))
            nomes_do_no = {normalizar_texto(n) for n in
                           [lem.get("titulo", "")]
                           + list(lem.get("aliases") or [])}
            citados = nomes_do_no & termos
            if len(citados) >= 2:
                return {"ok": True, "ja_juntos": True,
                        "principal_id": lem["id"],
                        "resposta": "Já tá junto, Senhor: é um "
                        "nó só, %s%s. O grafo já tá atualizado."
                        % (lem.get("titulo", ""),
                           " (nota: %s)" % lem["nota"]
                           if lem.get("nota") else "")}
        # Extrai os dois nomes da frase ("junte X e Y").
        nomes = None
        m = re.search(
            r"\b(?:junta|junte|juntar|mescla|mescle|mesclar|"
            r"une|unir|funde|fundir)\b\s+(.+?)\s+(?:e|com)\s+"
            r"(.+)$", t) or re.search(
            r"^(.+?)\s+e\s+(.+?)\s+(?:estao|tao|ficaram)?\s*"
            r"separad", t)
        if m:
            nomes = (_limpar_nome_pedido(m.group(1)),
                     _limpar_nome_pedido(m.group(2)))
            nomes = tuple(n for n in nomes
                          if n and n not in ("os dois", "as duas",
                                             "dois", "duas"))
        if nomes and len(nomes) == 2:
            # Generico citado sem no separado + pessoa nomeada
            # que ja tem a relacao: ja esta junto.
            for generico_nome, outro_nome in (nomes, nomes[::-1]):
                palavra = _palavra_generica(generico_nome)
                outro = _achar_entidade(dados, outro_nome)
                if palavra and outro is not None \
                        and _achar_no_generico(dados, palavra) is None:
                    _art, rotulo = _PARENTESCO[palavra]
                    tem = palavra in normalizar_texto(
                        outro.get("nota", "")) or any(
                        normalizar_texto(r.get("rotulo", ""))
                        == normalizar_texto(rotulo)
                        for r in (outro.get("relacoes") or []))
                    if tem:
                        return {"ok": True, "ja_juntos": True,
                                "principal_id": outro["id"],
                                "resposta": "Já tá junto, Senhor: "
                                "não tem nó '%s' separado — %s já "
                                "é %s na memória, num nó só."
                                % (generico_nome,
                                   outro.get("titulo", ""),
                                   "%s %s" % (_art, palavra))}
            return juntar_entidades(nomes[0], nomes[1],
                                    dados=dados, salvar=salvar)
        if contexto or separados:
            return {"ok": False,
                    "resposta": "Quero juntar, Senhor, mas não "
                    "peguei os dois nomes — fala tipo: 'junte "
                    "Filha e Yasmin na memória' que eu junto na "
                    "hora."}
        return None

    # --- apagar lembranca ------------------------------------------
    # v6.7.9: "apagar hiagor" (sem dizer "memoria") e pedido de
    # memoria e executa LOCAL -- antes exigia a palavra memoria/
    # grafo/no e caia no cerebro, que respondia frase generica
    # do diario sem apagar nada. Vale quando: tem contexto, ou
    # verbo esquecer, ou o nome citado E um no conhecido, ou e
    # "apagar <nome curto>" que nao e objeto de outro comando
    # (lixeira, arquivo, foto, conversa... seguem o fluxo deles).
    # v7.1.6: so verbo de apagar SEM negacao conta. "nao
    # esquecer de nada" / "nao apaga isso" ja sairam nas
    # guardas acima e nunca chegam aqui como apagar.
    _verbos_validos = [m for m in _verbos_apagar
                       if not _verbo_negado(m)]
    verbo_apagar = bool(_verbos_validos)
    if verbo_apagar:
        m = re.search(
            r"\b(?:apaga|apague|apagar|remove|remova|remover|"
            r"exclui|exclua|excluir|esquece|esqueca|esquecer|"
            r"tira|tire|tirar)\b\s+"
            r"(?:o no|a lembranca|o|a|os|as)?\s*(.+?)"
            r"(?:\s+da memoria|\s+do grafo|\s+por favor|$)",
            t[_verbos_validos[0].start():])
        nome = _limpar_nome_pedido(m.group(1)) if m else ""
        _nao_e_no = (
            "lixeira", "arquivo", "arquivos", "foto", "fotos",
            "conversa", "historico", "tarefa", "tarefas", "nota",
            "notas", "lembrete", "lembretes", "gravacao",
            "gravacoes", "video", "videos", "cache", "pasta",
            "programa", "app", "aplicativo", "mensagem",
            "mensagens", "email", "emails", "musica", "som",
            "volume", "tela", "computador", "pc", "isso",
            "essa lembranca", "esse no", "memoria", "lembranca",
            "o conteudo", "conteudo", "tudo", "nada",
            "de nada", "nenhum", "nenhuma", "disso")
        nome_curto = bool(nome) and len(nome.split()) <= 3 \
            and nome not in _nao_e_no \
            and not any(p in _nao_e_no for p in nome.split())
        _esquecer_valido = any(
            m.group(1).startswith("esquec")
            for m in _verbos_validos)
        if contexto or _esquecer_valido \
                or ids_mencionados or nome_curto:
            # No citado DEPOIS do verbo explicito manda
            # ("nao esquece o Hiagor, apaga a Yasmin").
            _apos = [lem for pos, lem, _termo in mencionadas
                     if pos >= _verbos_validos[0].start()]
            if _apos:
                return apagar_lembranca_memoria(
                    _apos[0]["titulo"], dados=dados,
                    salvar=salvar)
            if ids_mencionados:
                lem = _achar_por_id(dados, ids_mencionados[0])
                return apagar_lembranca_memoria(
                    lem["titulo"], dados=dados, salvar=salvar)
            if nome and nome not in ("memoria", "lembranca",
                                     "isso", "essa lembranca",
                                     "esse no", "nada",
                                     "de nada", "nenhum",
                                     "nenhuma", "disso"):
                return apagar_lembranca_memoria(
                    nome, dados=dados, salvar=salvar)
            return {"ok": False,
                    "resposta": "Apago sim, Senhor — mas qual nó? "
                    "Fala tipo: 'apaga o nó Filha da memória'."}

    # --- renomear / corrigir nome ----------------------------------
    m = re.search(
        r"\b(?:renomeia|renomeie|corrige o nome d[aeo]|"
        r"troca o nome d[aeo]|muda o nome d[aeo])\s+(.+?)\s+"
        r"para\s+(.+)$", original, re.IGNORECASE) or re.search(
        r"^(.+?)\s+na verdade se chama\s+(.+)$",
        original.strip(" .!"), re.IGNORECASE)
    if m and (contexto or ids_mencionados):
        antigo = _limpar_nome_pedido(m.group(1))
        novo = str(m.group(2) or "").strip(" .!?,")
        novo = re.sub(r"\s+na mem[oó]ria$", "", novo,
                      flags=re.IGNORECASE).strip()
        lem = _achar_entidade(dados, antigo)
        if lem is None:
            return {"ok": False,
                    "resposta": "Não achei '%s' na memória, "
                    "Carlos — nada foi corrigido." % antigo}
        if eh_entidade_nucleo(lem):
            return {"ok": False, "principal_id": lem["id"],
                    "resposta": "O Núcleo Ultron não muda de "
                    "nome, Senhor — é o centro da memória e "
                    "'núcleo'/'ultron' precisam achar ele."}
        if eh_nome_nucleo(novo):
            return {"ok": False, "principal_id": lem["id"],
                    "resposta": "'%s' já é o Núcleo Ultron, "
                    "Carlos — pra ligar %s nele, fala 'liga "
                    "%s no núcleo'." % (novo, lem["titulo"],
                                         lem["titulo"])}
        if eh_nome_generico(novo):
            return {"ok": False, "principal_id": lem["id"],
                    "resposta": "'%s' é relação, não nome, "
                    "Carlos — %s continua com o nome dela e a "
                    "relação anotada." % (novo, lem["titulo"])}
        atualizado = atualizar_entidade(
            lem["id"], nome=novo, dados=dados, salvar=False)
        if atualizado is None:
            return {"ok": False,
                    "resposta": "Não consegui renomear agora, "
                    "Carlos — tenta no editor do nó."}
        if salvar:
            salvar_memoria(dados)
        return {"ok": True, "principal_id": lem["id"],
                "resposta": "Corrigi na memória, Senhor: '%s' "
                "agora é '%s'. O grafo já atualizou."
                % (antigo, novo)}

    # --- corrigir/organizar a memoria ------------------------------
    if contexto and re.search(
            r"\b(corrige|corrigir|arruma|arrumar|conserta|"
            r"consertar|organiza|organizar|limpa|limpar)\b", t):
        relatorio = consolidar_memoria(dados, salvar=False)
        if salvar:
            salvar_memoria(dados)
        partes = []
        if relatorio.get("genericas_juntadas"):
            partes.append("%d nó(s) genérico(s) juntado(s) com a "
                          "pessoa nomeada"
                          % relatorio["genericas_juntadas"])
        duplicadas = relatorio.get("arquivadas", 0) \
            - relatorio.get("genericas_juntadas", 0)
        if duplicadas > 0:
            partes.append("%d duplicada(s) agrupada(s)" % duplicadas)
        if relatorio.get("relacoes_dedup"):
            partes.append("%d relação(ões) repetida(s) juntada(s)"
                          % relatorio["relacoes_dedup"])
        if relatorio.get("religados"):
            partes.append("%d nó(s) religado(s) ao Núcleo "
                          "Ultron (ninguém desconectado)"
                          % relatorio["religados"])
        if relatorio.get("genericas_pendentes"):
            partes.append("ficou o nó genérico %s separado "
                          "porque tem mais de uma candidata — me "
                          "diz com quem junto (tipo: 'junte %s e "
                          "Yasmin')" % (
                              ", ".join("'%s'" % n for n in
                                        relatorio[
                                            "genericas_pendentes"]),
                              relatorio["genericas_pendentes"][0]))
        if partes:
            resposta = ("Arrumei a memória, Senhor: %s. "
                        "O grafo já atualizou."
                        % "; ".join(partes))
        else:
            resposta = ("Conferi a memória, Senhor: já tá "
                        "organizada e todo mundo ligado ao "
                        "Núcleo Ultron — nenhum nó duplicado "
                        "nem solto pra juntar.")
        return {"ok": True, "resposta": resposta,
                "principal_id": None}
    return None


def aprender_da_conversa(texto, dados=None, salvar=True):
    """Regex PT-BR de alta precisao: guarda entidade + relacao
    nomeada a partir da frase do Carlos. Devolve dict com a
    confirmacao, ou None se a frase nao e um fato guardavel
    (pergunta, conversa livre -- segue o fluxo normal)."""
    original = str(texto or "").strip()
    if not original or "?" in original:
        return None
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    else:
        dados = migrar_memoria(dados)
    frase = re.sub(
        r"^(ei|oi|ola|olá|hey|ultron)[, ]+", "", original,
        flags=re.IGNORECASE).strip()
    prefixo_lembra = re.match(
        r"^(lembra|lembre|guarda|guardar|anota|anotar|"
        r"registra|registrar)\s+(?:ai\s+|aí\s+)?que\s+(.+)$",
        frase, re.IGNORECASE)
    nucleo = prefixo_lembra.group(2).strip() if prefixo_lembra else frase
    # "anota que <fato solto>" continua sendo NOTA (organizar);
    # fato generico so entra com lembra/guarda/registra que.
    # Com anota, so os padroes de relacao acima interceptam.
    prefixo_fato = bool(prefixo_lembra) and normalizar_texto(
        prefixo_lembra.group(1)) not in ("anota", "anotar")
    if _PADRAO_DOCUMENTO.search(nucleo):
        if prefixo_lembra:
            return {"resposta": "Isso tem número de documento, "
                    "Carlos — por segurança eu não guardo "
                    "documento na memória.", "recusado": True}
        return None
    t = normalizar_texto(nucleo).strip(" .!")
    evidencia = original[:160]
    resultado = None

    def _parentesco(nome_bruto, palavra_bruta):
        nome = _limpar_nome(nome_bruto)
        palavra = normalizar_texto(palavra_bruta)
        if not nome or palavra not in _PARENTESCO \
                or eh_nome_nucleo(nome):
            return None
        artigo, rotulo = _PARENTESCO[palavra]
        if palavra == "avo" and "ô" in palavra_bruta.lower():
            artigo, rotulo = "meu", "avô de"
        nota = "%s %s" % (artigo, palavra_bruta.lower())
        carlos = garantir_carlos(dados)
        lem, criada = obter_ou_criar_entidade(
            dados, nome, "pessoa", nota=nota, origem="conversa",
            importancia=9)
        _rel, efeito = adicionar_relacao(
            dados, lem["id"], carlos["titulo"], rotulo,
            origem="conversa", evidencia=evidencia,
            tipo_para="pessoa")
        # v6.7.7: se ja existia um no solto chamado so "Filha",
        # ele junta NA pessoa nomeada agora (alias + nota +
        # relacoes migram, o generico sai do grafo arquivado).
        juntou_generico = ""
        generico = _achar_no_generico(dados, palavra)
        if generico is not None and generico["id"] != lem["id"]:
            resultado_juncao = mesclar_entidades(
                dados, lem["id"], generico["id"])
            if resultado_juncao and resultado_juncao.get("ok"):
                juntou_generico = (
                    " Juntei o nó solto '%s' nela também — "
                    "agora é um nó só." % generico["titulo"])
        if efeito == "reforcada" and not criada:
            resposta = ("Já sabia, Senhor: %s é %s — reforcei na "
                        "memória (não dupliquei).%s"
                        % (nome, nota, juntou_generico))
        else:
            resposta = ("Guardei na memória, Senhor: %s é %s "
                        "(%s — %s → Carlos).%s Dá pra editar "
                        "clicando no nó na tela Memória."
                        % (nome, nota, nome, rotulo,
                           juntou_generico))
        return {"resposta": resposta, "entidade": nome,
                "relacao": rotulo}

    # "Yasmin e minha filha" / "a Yasmin e minha filha"
    m = re.match(r"^(.+?)\s+e\s+(?:minha|meu)\s+([a-z]+)$", t)
    if m:
        # Nome com a grafia original (maiusculas/acentos).
        m_orig = re.match(
            r"^(.+?)\s+é\s+(?:minha|meu)\s+(\S+)$",
            nucleo.strip(" .!"), re.IGNORECASE)
        if m_orig:
            resultado = _parentesco(m_orig.group(1),
                                    m_orig.group(2))
    if resultado is None:
        m = re.match(
            r"^(.+?)\s+é\s+(?:a\s+|o\s+)?(?:minha\s+|meu\s+)?"
            r"(\S+)$", nucleo.strip(" .!"), re.IGNORECASE)
        if m and normalizar_texto(m.group(2)) in _PARENTESCO \
                and not eh_nome_generico(m.group(1)):
            resultado = _parentesco(m.group(1), m.group(2))
    if resultado is None:
        m = re.match(
            r"^(?:minha|meu)\s+(\S+)\s+"
            r"([A-ZÀ-Ú][\wÀ-ú'-]+(?:\s+[A-ZÀ-Ú][\wÀ-ú'-]+)?)$",
            nucleo.strip(" .!"))
        if m and normalizar_texto(m.group(1)) in _PARENTESCO:
            resultado = _parentesco(m.group(2), m.group(1))
    if resultado is None:
        m = re.match(
            r"^(.+?),\s*(?:minha|meu)\s+(\S+)$",
            nucleo.strip(" .!"), re.IGNORECASE)
        if m and normalizar_texto(m.group(2)) in _PARENTESCO:
            resultado = _parentesco(m.group(1), m.group(2))
    # "minha filha se chama Yasmin" / "minha filha e a Yasmin" /
    # "o nome da minha filha e Yasmin"
    if resultado is None:
        m = re.match(
            r"^(?:o nome d[ae]\s+)?(?:minha|meu)\s+(\S+)\s+"
            r"(?:se chama|é|e)\s+(?:a\s+|o\s+)?(.+)$",
            nucleo.strip(" .!"), re.IGNORECASE)
        if m and normalizar_texto(m.group(1)) in _PARENTESCO:
            resultado = _parentesco(m.group(2), m.group(1))
    # "Yasmin e filha de Carlos" / "Ana e mae da Yasmin" (generico)
    if resultado is None:
        m = re.match(
            r"^(.+?)\s+é\s+(?:a\s+|o\s+)?(\S+)\s+d[aeo]s?\s+(.+)$",
            nucleo.strip(" .!"), re.IGNORECASE)
        if m and normalizar_texto(m.group(2)) in _PARENTESCO:
            nome = _limpar_nome(m.group(1))
            alvo_bruto = m.group(3)
            palavra = normalizar_texto(m.group(2))
            _artigo, rotulo = _PARENTESCO[palavra]
            if normalizar_texto(alvo_bruto) in ("carlos", "mim", "eu"):
                resultado = _parentesco(nome, m.group(2)) if nome else None
            elif nome:
                alvo = _limpar_nome(alvo_bruto)
                if alvo:
                    lem, _c = obter_ou_criar_entidade(
                        dados, nome, "pessoa", origem="conversa",
                        importancia=8)
                    _rel, efeito = adicionar_relacao(
                        dados, lem["id"], alvo, rotulo,
                        origem="conversa", evidencia=evidencia,
                        tipo_para="pessoa")
                    resultado = {
                        "resposta": "Guardei na memória, Senhor: "
                        "%s — %s → %s.%s" % (
                            nome, rotulo, alvo,
                            " (já tinha, reforcei)"
                            if efeito == "reforcada" else ""),
                        "entidade": nome, "relacao": rotulo}
    # "moro em Itaguai"
    if resultado is None:
        m = re.match(r"^(?:eu\s+)?moro\s+(?:em|no|na)\s+(.+)$",
                     nucleo.strip(" .!"), re.IGNORECASE)
        if m:
            lugar = _limpar_nome(m.group(1), max_palavras=5)
            if lugar:
                carlos = garantir_carlos(dados)
                _rel, efeito = adicionar_relacao(
                    dados, carlos["id"], lugar, "mora em",
                    origem="conversa", evidencia=evidencia,
                    tipo_para="lugar")
                if efeito == "manual_mantida":
                    resposta = ("Você já tinha guardado na mão "
                                "onde mora, Senhor — mantive o "
                                "seu. Pra trocar, edita o nó na "
                                "tela Memória.")
                elif efeito == "reforcada":
                    resposta = ("Já sabia que você mora em %s, "
                                "Carlos — reforcei na memória."
                                % lugar)
                else:
                    resposta = ("Guardei na memória, Senhor: "
                                "você mora em %s." % lugar)
                resultado = {"resposta": resposta,
                             "entidade": lugar,
                             "relacao": "mora em"}
    # "trabalho como inspetor" / "trabalho na escola Acacias"
    if resultado is None:
        m = re.match(
            r"^(?:eu\s+)?trabalho\s+(como|em|no|na)\s+(.+)$",
            nucleo.strip(" .!"), re.IGNORECASE)
        if m and normalizar_texto(m.group(2)).split()[0] not in _DIAS:
            alvo = _limpar_nome(m.group(2), max_palavras=5)
            if alvo:
                como = normalizar_texto(m.group(1)) == "como"
                rotulo = "trabalha como" if como else "trabalha em"
                carlos = garantir_carlos(dados)
                _rel, efeito = adicionar_relacao(
                    dados, carlos["id"], alvo, rotulo,
                    origem="conversa", evidencia=evidencia,
                    tipo_para="fato" if como else "lugar")
                if efeito == "manual_mantida":
                    resposta = ("Você já tinha guardado na mão "
                                "onde/como trabalha, Senhor — "
                                "mantive o seu.")
                elif efeito == "reforcada":
                    resposta = ("Já sabia, Senhor: você %s %s — "
                                "reforcei na memória."
                                % (rotulo, alvo))
                else:
                    resposta = ("Guardei na memória, Senhor: "
                                "você %s %s." % (rotulo, alvo))
                resultado = {"resposta": resposta,
                             "entidade": alvo, "relacao": rotulo}
    # "gosto de futebol"
    if resultado is None:
        m = re.match(r"^(?:eu\s+)?gosto\s+(?:muito\s+)?de\s+(.+)$",
                     nucleo.strip(" .!"), re.IGNORECASE)
        if m:
            alvo = _limpar_nome(m.group(1), max_palavras=4)
            if alvo:
                carlos = garantir_carlos(dados)
                _rel, efeito = adicionar_relacao(
                    dados, carlos["id"], alvo, "gosta de",
                    origem="conversa", evidencia=evidencia,
                    tipo_para="coisa")
                resultado = {
                    "resposta": "Guardei na memória, Senhor: "
                    "você gosta de %s.%s" % (
                        alvo, " (já tinha, reforcei)"
                        if efeito == "reforcada" else ""),
                    "entidade": alvo, "relacao": "gosta de"}
    # "meu nome e X" / "me chama de X": pedido EXPLICITO,
    # unico jeito de trocar o nome do dono ancorado no
    # nucleo (v6.7.10 adendo). Citar outra pessoa em outro
    # padrao ("Yasmin e minha filha") nunca troca o dono.
    if resultado is None:
        # v7.4.2: pedido de tratamento primeiro, com a
        # negacao cortada ("me chame de senhor e nao
        # carlos" -> Senhor, nunca "Senhor E Nao
        # Carlos"). Senhor/senhora = tratamento, nome
        # cadastrado intacto; outro apelido = nome de
        # tratamento de sempre. Resposta curta.
        import identidade as _identidade
        pedido_trat = _identidade.extrair_pedido_tratamento(
            nucleo)
        m = None if pedido_trat else re.match(
            r"^meu nome\s+(?:é|e)\s+(.+)$",
            nucleo.strip(" .!"), re.IGNORECASE)
        if pedido_trat:
            garantir_carlos(dados)
            trat = pedido_trat["tratamento"]
            if normalizar_texto(trat) in (
                    "senhor", "senhora"):
                trat = _identidade.aplicar_tratamento(
                    dados, trat)
            else:
                _identidade.aplicar_nome_dono(dados, trat)
            resultado = {
                "resposta": "Fechado, %s." % trat,
                "entidade": trat, "relacao": ""}
        elif m:
            # "meu nome e X e nao Y": negacao fora.
            bruto = re.split(
                r"\s+(?:e\s+)?n[aã]o\b.*$",
                m.group(1), flags=re.IGNORECASE)[0]
            nome = _limpar_nome(bruto, max_palavras=5)
            if nome and not eh_nome_nucleo(nome):
                garantir_carlos(dados)
                _identidade.aplicar_nome_dono(
                    dados, nome.split()[0],
                    nome_completo=nome)
                resultado = {
                    "resposta": "Fechado, %s."
                                % nome.split()[0],
                    "entidade": nome, "relacao": ""}
    # "lembra que <fato>" explicito que nao casou padrao nenhum:
    # vira fato guardado (importancia alta, foi pedido direto).
    if resultado is None and prefixo_fato:
        fato = nucleo.strip(" .!")
        if eh_nome_generico(fato):
            return {"resposta": "Isso é relação, Senhor, não "
                    "nome de nó — me diz o nome da pessoa que eu "
                    "guardo direito (tipo: Yasmin é minha filha).",
                    "recusado": True}
        if len(fato) >= 4:
            lem, criada = obter_ou_criar_entidade(
                dados, fato[:48], "fato", nota=fato[:120],
                origem="conversa", importancia=8)
            if not criada:
                lem["proof_count"] = int(
                    lem.get("proof_count") or 1) + 1
            if evidencia not in lem["evidencias"]:
                lem["evidencias"].append(evidencia)
            resultado = {
                "resposta": "Guardei na memória, Senhor: %s."
                % fato[:120],
                "entidade": lem["titulo"], "relacao": ""}
    if resultado is None:
        return None
    # Consolidacao leve automatica: duplicata exata/repetida
    # agrupa na hora, sem apagar o original.
    try:
        consolidar_memoria(dados, salvar=False)
    except Exception:
        pass
    if salvar:
        salvar_memoria(dados)
    return resultado


# Inventario da casa que o Carlos contou (2026-12-13,
# v6.9.9): ele vai lembrando de mais depois. A sede de
# identificar vale pra todos: nome, tipo e fabricante pelo
# que anunciarem na rede, sem invadir privacidade de
# ninguem. Semeadura idempotente: nao duplica e nao
# sobrescreve edicao manual nem nome dado na rede.
INVENTARIO_CASA = (
    ("Computadores da casa",
     "Carlos contou: 3 computadores em casa (um deles é "
     "este, onde eu moro). Identificar cada um pelo que "
     "anunciar na rede: nome, tipo, fabricante."),
    ("Notebooks da casa",
     "Carlos contou: 2 notebooks. Identificar pelo que "
     "anunciarem na rede, sem invadir privacidade."),
    ("All-in-one da casa",
     "Carlos contou: 1 computador all-in-one. Identificar "
     "pelo que anunciar na rede."),
    ("Celulares da casa",
     "Carlos contou: 4 celulares na casa. Identificar "
     "pelo que anunciarem (nome, tipo, fabricante), "
     "nunca conta, foto ou conversa de ninguém."),
    ("Galaxy S23+ do Carlos",
     "Celular principal do Carlos: Galaxy S23+. Na rede "
     "ele já foi nomeado 's23'."),
    ("Tablet bom da casa",
     "Carlos contou: 1 tablet bom. Identificar pelo que "
     "anunciar na rede."),
    ("Tablet velho Positivo Ypy",
     "Tablet velho Positivo Ypy, Android 2.3.4: só pra "
     "mapa/offline, sem rede moderna. Não forçar nada "
     "nele."),
    ("Headphone Bluetooth",
     "Carlos contou: 1 headphone Bluetooth. Identificar "
     "pelo nome que ele anuncia, sem invadir nada."),
    ("Xbox com desbloqueio RGH",
     "Videogame do Carlos: Xbox com desbloqueio RGH. "
     "Identificar pelo que anunciar na rede; FTP do "
     "Aurora/FSD só oferecer com permissão. Nunca "
     "invadir nem mexer em jogo/save sem o Carlos "
     "pedir."),
    ("TV Philips 4K Android",
     "TV da casa: Philips 4K Android. Identificar marca/"
     "modelo pelo que ela anuncia (mDNS/SSDP/DIAL) e "
     "controlar pelo caminho aberto e educado, pedindo "
     "aceite na tela quando ela exigir."),
)


def garantir_inventario_casa(dados=None, salvar=True):
    """Semeia o inventario contado pelo Carlos na galaxia,
    ligado ao nucleo. Devolve quantos nos novos criou."""
    proprio = dados is None
    if proprio:
        dados = carregar_memoria()
    if dados.get("_inventario_casa_ok"):
        titulos = {normalizar_texto(l.get("titulo", ""))
                   for l in dados.get("lembrancas", [])
                   if isinstance(l, dict)}
        if all(normalizar_texto(t) in titulos
               for t, _d in INVENTARIO_CASA):
            return 0
    criados = 0
    try:
        nucleo = garantir_nucleo(dados)
    except Exception:
        nucleo = None
    for titulo, detalhe in INVENTARIO_CASA:
        lem, criada = obter_ou_criar_entidade(
            dados, titulo, "coisa", origem="inventario_casa",
            importancia=6)
        if criada:
            criados += 1
        if not lem.get("manual") and not lem.get("detalhe"):
            lem["detalhe"] = detalhe
            lem["categoria"] = "Casa"
            lem["origem"] = "inventario_casa"
        if nucleo is not None:
            try:
                _criar_relacao_direta(
                    lem, nucleo, "da casa do Carlos",
                    origem="inventario_casa")
            except Exception:
                pass
    garantir_conexao_nucleo(dados)
    dados["_inventario_casa_ok"] = True
    if salvar and proprio:
        salvar_memoria(dados)
    return criados
