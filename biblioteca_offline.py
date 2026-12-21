# biblioteca_offline.py — Ultron v7.6.4 (base v7.6.3)
# v7.6.4 (pedido do Senhor): biblioteca offline
# modular no PC principal, ideia surrupiada com
# credito do NOMAD (servidor offline modular com
# interruptores por modulo — ver skills-exemplo/
# biblioteca-offline/SKILL.md; nenhum codigo de
# terceiros copiado, nada baixado/instalado).
# - Catalogo local de modulos/pacotes offline com
#   nome simples, pra que serve, tamanho ANTES de
#   baixar e estado (ligado/desligado/baixado/nao
#   baixado). Tela: Configuracoes > Biblioteca.
# - Essencial ligado por padrao (e nao desliga: e o
#   nucleo, olhos inclusive — so 'dorme' fecha).
#   Opcionais desligados por padrao.
# - Nada baixa sem o 'sim' explicito dele por
#   pacote: mostra tamanho -> pede sim -> so entao
#   baixa. Sem fonte segura ligada (url https +
#   sha256 no catalogo), confesso curto e nao finjo
#   download. Espaco em disco conferido antes,
#   checksum conferido depois, falha honesta.
# - Interruptor desligado = modulo nao roda (nao e
#   consultado); religar restaura. Estado persiste
#   em biblioteca_offline_estado.json (600, local,
#   preservado na atualizacao; fora do zip).
# - Comando local sem cerebro (Conversa + Telegram
#   do dono): 'biblioteca offline', 'o que tem
#   offline?', 'liga/desliga <modulo>', 'baixa
#   <pacote>' (tamanho + sim). Aprovado barrado
#   (telegram_privado), estranho em silencio.
# Sem Qt e sem rede aqui: testavel sozinho, fakes.
import hashlib
import json
import os
import re
import shutil
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "biblioteca_offline_estado.json"
PASTA_PACOTES = "biblioteca-offline"

_MB = 1024 * 1024

# Catalogo local. tamanho_bytes = quanto baixa
# (estimado enquanto nao ha fonte ligada; 0 = ja
# esta no PC). url/sha256 vazios = fonte ainda nao
# ligada: baixar confessa, nao finge. Quando uma
# fonte real entrar, url https + sha256 sao
# obrigatorios pro download acontecer.
CATALOGO = (
    {
        "id": "essencial",
        "nome": "Essencial do Ultron",
        "serve": "comandos locais, memória, diário "
                 "e olhos — o núcleo",
        "tamanho_bytes": 0,
        "presente": True,
        "essencial": True,
        "aliases": ("essencial", "nucleo",
                    "o essencial"),
        "url": "", "sha256": "",
    },
    {
        "id": "leis",
        "nome": "Leis do Brasil (resumo)",
        "serve": "resumo das leis pra consultar "
                 "sem internet",
        "tamanho_bytes": 0,
        "presente": True,
        "essencial": False,
        "aliases": ("leis", "leis do brasil",
                    "lei", "leis brasil"),
        "url": "", "sha256": "",
    },
    {
        "id": "mapa-itaguai",
        "nome": "Mapa de Itaguaí",
        "serve": "mapa da cidade guardado no PC",
        "tamanho_bytes": 0,
        "presente": True,
        "essencial": False,
        "aliases": ("mapa de itaguai",
                    "mapa itaguai", "mapa da cidade"),
        "url": "", "sha256": "",
    },
    {
        "id": "primeiros-socorros",
        "nome": "Primeiros socorros",
        "serve": "guia rápido de emergência "
                 "sem internet",
        "tamanho_bytes": 15 * _MB,
        "presente": False,
        "essencial": False,
        "aliases": ("primeiros socorros",
                    "socorros", "emergencia",
                    "primeiro socorro"),
        "url": "", "sha256": "",
    },
    {
        "id": "dicionario",
        "nome": "Dicionário de português",
        "serve": "significado das palavras "
                 "sem internet",
        "tamanho_bytes": 40 * _MB,
        "presente": False,
        "essencial": False,
        "aliases": ("dicionario",
                    "dicionario de portugues"),
        "url": "", "sha256": "",
    },
    {
        "id": "receitas",
        "nome": "Receitas offline",
        "serve": "receitas guardadas no PC",
        "tamanho_bytes": 25 * _MB,
        "presente": False,
        "essencial": False,
        "aliases": ("receitas offline",
                    "pacote de receitas",
                    "receitas"),
        "url": "", "sha256": "",
    },
    {
        "id": "manual-moto",
        "nome": "Manual da moto",
        "serve": "manutenção da DK 150 "
                 "sem internet",
        "tamanho_bytes": 30 * _MB,
        "presente": False,
        "essencial": False,
        "aliases": ("manual da moto",
                    "manual moto", "moto"),
        "url": "", "sha256": "",
    },
    {
        "id": "enciclopedia",
        "nome": "Enciclopédia resumida",
        "serve": "conhecimento geral resumido "
                 "sem internet (pacote pesado)",
        "tamanho_bytes": 800 * _MB,
        "presente": False,
        "essencial": False,
        "aliases": ("enciclopedia",
                    "enciclopedia resumida",
                    "wikipedia resumida"),
        "url": "", "sha256": "",
    },
)

_POR_ID = {m["id"]: m for m in CATALOGO}


def modulo(modulo_id):
    return _POR_ID.get(str(modulo_id or ""))


def formatar_tamanho(n):
    n = int(n or 0)
    if n <= 0:
        return "já está no PC (0 pra baixar)"
    if n < 1024:
        return "%d bytes" % n
    if n < _MB:
        return "%.0f KB" % (n / 1024.0)
    if n < 1024 * _MB:
        return "%.0f MB" % (n / float(_MB))
    return "%.1f GB" % (n / float(1024 * _MB))


# ------------------------------------------------- estado local --

def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def estado_padrao():
    return {
        "ligados": {m["id"]: bool(m["essencial"])
                    for m in CATALOGO},
        "baixados": {},
    }


def carregar_estado(pasta=None):
    estado = estado_padrao()
    try:
        import persistencia as _persist
        dados = _persist.ler_json(
            _caminho_estado(pasta), None)
        if dados is None:
            return estado
    except Exception:
        return estado
    if isinstance(dados, dict):
        ligados = dados.get("ligados")
        if isinstance(ligados, dict):
            for chave, valor in ligados.items():
                if chave in _POR_ID:
                    estado["ligados"][chave] = bool(valor)
        baixados = dados.get("baixados")
        if isinstance(baixados, dict):
            for chave, valor in baixados.items():
                if chave in _POR_ID and \
                        isinstance(valor, dict):
                    estado["baixados"][chave] = valor
    # Essencial nunca desliga, nem se o arquivo
    # vier mexido: e o nucleo (olhos inclusive).
    estado["ligados"]["essencial"] = True
    return estado


def salvar_estado(estado, pasta=None):
    caminho = _caminho_estado(pasta)
    try:
        import persistencia as _persist
        return _persist.gravar_json(
            caminho, estado, indent=1, modo=0o600)
    except Exception:
        return False


def _arquivo_pacote(modulo_id, pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        PASTA_PACOTES,
                        str(modulo_id) + ".pacote")


def esta_baixado(modulo_id, pasta=None, estado=None):
    m = modulo(modulo_id)
    if m is None:
        return False
    if m["presente"]:
        return True
    estado = estado if estado is not None \
        else carregar_estado(pasta)
    registro = estado["baixados"].get(modulo_id)
    if not registro:
        return False
    # Registro sem arquivo nao conta: confere o disco.
    return os.path.isfile(
        _arquivo_pacote(modulo_id, pasta))


def esta_ligado(modulo_id, pasta=None, estado=None):
    estado = estado if estado is not None \
        else carregar_estado(pasta)
    return bool(estado["ligados"].get(modulo_id))


def modulo_ativo(modulo_id, pasta=None, estado=None):
    """Roda/consultavel: ligado E (presente ou
    baixado). Desligado = nao roda, nao consome."""
    estado = estado if estado is not None \
        else carregar_estado(pasta)
    return esta_ligado(modulo_id, pasta, estado) \
        and esta_baixado(modulo_id, pasta, estado)


def listar(pasta=None):
    """Catalogo com estado, pra tela e pro comando."""
    estado = carregar_estado(pasta)
    linhas = []
    for m in CATALOGO:
        linhas.append({
            "id": m["id"], "nome": m["nome"],
            "serve": m["serve"],
            "tamanho_bytes": m["tamanho_bytes"],
            "tamanho_texto": formatar_tamanho(
                m["tamanho_bytes"]),
            "essencial": m["essencial"],
            "presente": m["presente"],
            "ligado": esta_ligado(
                m["id"], pasta, estado),
            "baixado": esta_baixado(
                m["id"], pasta, estado),
            "ativo": modulo_ativo(
                m["id"], pasta, estado),
            "fonte_ligada": bool(m["url"]
                                 and m["sha256"]),
        })
    return linhas


def definir_ligado(modulo_id, ligado, pasta=None):
    """Liga/desliga o interruptor e persiste.
    Devolve (ok, texto_curto)."""
    m = modulo(modulo_id)
    if m is None:
        return False, ("Não conheço esse módulo, "
                       "Senhor.")
    if m["essencial"] and not ligado:
        return False, ("O essencial não desliga, "
                       "Senhor — é meu núcleo, "
                       "olhos inclusive. Só 'dorme' "
                       "fecha.")
    estado = carregar_estado(pasta)
    estado["ligados"][modulo_id] = bool(ligado)
    if not salvar_estado(estado, pasta):
        return False, ("Não consegui guardar o "
                       "interruptor, Senhor — "
                       "não juro que mudou.")
    if ligado and not esta_baixado(
            modulo_id, pasta, estado):
        return True, ("Liguei o %s, Senhor — mas "
                      "ele ainda não foi baixado, "
                      "então não roda até baixar."
                      % m["nome"])
    return True, ("%s o %s, Senhor."
                  % ("Liguei" if ligado else "Desliguei",
                     m["nome"]))


# ------------------------------------------------- download --

def _baixador_padrao(url, destino_parcial):
    """Download https de verdade, em pedacos, sem
    sudo e sem executar nada do que baixar."""
    import urllib.request
    pedido = urllib.request.Request(
        url, headers={"User-Agent": "Ultron"})
    with urllib.request.urlopen(pedido,
                                timeout=60) as resp, \
            open(destino_parcial, "wb") as f:
        while True:
            pedaco = resp.read(256 * 1024)
            if not pedaco:
                break
            f.write(pedaco)


def baixar(modulo_id, confirmado=False, pasta=None,
           baixador=None, catalogo=None,
           espaco_livre=None):
    """Baixa um pacote SO com o sim explicito dele.

    Sem confirmado: zero rede, zero arquivo.
    Sem fonte segura (https + sha256): confessa.
    Espaco conferido antes; checksum depois; o
    parcial so vira pacote se conferir. Devolve
    dict {ok, texto} — texto curto e honesto."""
    m = None
    for item in (catalogo or CATALOGO):
        if item["id"] == modulo_id:
            m = item
            break
    if m is None:
        return {"ok": False,
                "texto": "Não conheço esse pacote, "
                         "Senhor."}
    if esta_baixado(modulo_id, pasta):
        return {"ok": True,
                "texto": "O %s já está no PC, "
                         "Senhor — nada pra baixar."
                         % m["nome"]}
    if not confirmado:
        return {"ok": False, "precisa_sim": True,
                "texto": texto_pedir_sim(m)}
    url = str(m.get("url") or "")
    sha = str(m.get("sha256") or "").lower()
    if not url.startswith("https://") or not sha:
        return {"ok": False,
                "texto": "Senhor, o %s ainda não tem "
                         "fonte segura ligada aqui "
                         "(~%s estimado). Não baixei "
                         "nada e não vou fingir. "
                         "Quando a fonte entrar, "
                         "baixo só com seu sim."
                         % (m["nome"],
                            formatar_tamanho(
                                m["tamanho_bytes"]))}
    livre = espaco_livre
    if livre is None:
        try:
            livre = shutil.disk_usage(
                pasta or PASTA_ULTRON).free
        except Exception:
            livre = None
    necessario = int(m["tamanho_bytes"] or 0)
    if livre is not None and necessario > 0 \
            and livre < necessario + 50 * _MB:
        return {"ok": False,
                "texto": "Não cabe, Senhor: o %s pede "
                         "~%s e o disco tem %s "
                         "livres. Não baixei nada."
                         % (m["nome"],
                            formatar_tamanho(necessario),
                            formatar_tamanho(livre))}
    destino = _arquivo_pacote(modulo_id, pasta)
    parcial = destino + ".parcial"
    try:
        os.makedirs(os.path.dirname(destino),
                    exist_ok=True)
        (baixador or _baixador_padrao)(url, parcial)
        h = hashlib.sha256()
        with open(parcial, "rb") as f:
            while True:
                pedaco = f.read(256 * 1024)
                if not pedaco:
                    break
                h.update(pedaco)
        if h.hexdigest().lower() != sha:
            os.remove(parcial)
            return {"ok": False,
                    "texto": "Baixei o %s mas a "
                             "conferência falhou, "
                             "Senhor — apaguei o "
                             "arquivo e não uso. "
                             "Nada ficou instalado."
                             % m["nome"]}
        os.replace(parcial, destino)
        tamanho_real = os.path.getsize(destino)
    except Exception:
        try:
            if os.path.exists(parcial):
                os.remove(parcial)
        except Exception:
            pass
        return {"ok": False,
                "texto": "Falhou baixando o %s, "
                         "Senhor — não ficou nada "
                         "pela metade. Tenta de novo "
                         "quando quiser." % m["nome"]}
    estado = carregar_estado(pasta)
    estado["baixados"][modulo_id] = {
        "quando": datetime.now().isoformat(
            timespec="seconds"),
        "bytes": tamanho_real,
        "sha256": sha,
    }
    salvar_estado(estado, pasta)
    return {"ok": True,
            "texto": "Baixei o %s, Senhor (%s, "
                     "conferido). Liga ele em "
                     "Configurações > Biblioteca "
                     "pra eu usar."
                     % (m["nome"],
                        formatar_tamanho(tamanho_real))}


def texto_pedir_sim(m):
    return ("O %s tem ~%s pra baixar, Senhor. "
            "Baixo? Diz 'sim' que eu baixo só esse "
            "pacote — sem seu sim, não baixo nada."
            % (m["nome"],
               formatar_tamanho(m["tamanho_bytes"])))


def texto_lista(pasta=None):
    linhas = ["Biblioteca offline, Senhor "
              "(Configurações > Biblioteca):"]
    for item in listar(pasta):
        if item["essencial"]:
            estado = "ligado (essencial)"
        elif item["baixado"] and item["ligado"]:
            estado = "ligado, no PC"
        elif item["baixado"]:
            estado = "desligado, no PC"
        elif item["ligado"]:
            estado = "ligado, falta baixar"
        else:
            estado = "desligado, não baixado"
        linhas.append(
            "• %s — %s; %s; %s"
            % (item["nome"], item["serve"],
               item["tamanho_texto"], estado))
    linhas.append(
        "Diz 'liga/desliga <módulo>' ou 'baixa "
        "<pacote>' — baixar só com seu sim, "
        "depois de eu mostrar o tamanho.")
    return "\n".join(linhas)


# ------------------------------------------------- comando local --

def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def _distancia(a, b):
    if abs(len(a) - len(b)) > 1:
        return 2
    anterior = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        atual = [i]
        for j, cb in enumerate(b, 1):
            atual.append(min(
                anterior[j] + 1, atual[j - 1] + 1,
                anterior[j - 1]
                + (0 if ca == cb else 1)))
        anterior = atual
    return anterior[-1]


def _parece_biblioteca(token):
    return token in ("biblioteca", "bibioteca",
                     "bibliotca") or (
        len(token) >= 8
        and _distancia(token, "biblioteca") <= 1)


def _achar_modulo(texto_norm):
    """Modulo citado no texto, ou None. Alias mais
    longo manda ('manual da moto' > 'moto')."""
    melhor = None
    for m in CATALOGO:
        for alias in m["aliases"]:
            if re.search(r"\b%s\b" % re.escape(alias),
                         texto_norm):
                if melhor is None or len(alias) \
                        > len(melhor[1]):
                    melhor = (m, alias)
    return melhor[0] if melhor else None


# Verbos com typo leve (1 letra) pros comandos.
_VERBOS = {
    "ligar": ("liga", "ligar", "ligue", "ativa",
              "ativar", "ative"),
    "desligar": ("desliga", "desligar", "desligue",
                 "desativa", "desativar",
                 "desative"),
    "baixar": ("baixa", "baixar", "baixe",
               "instala o pacote"),
}


def _verbo_inicial(t):
    for acao, verbos in _VERBOS.items():
        for verbo in verbos:
            if t == verbo or t.startswith(verbo + " "):
                return acao, t[len(verbo):].strip()
    # typo de 1 letra no primeiro token
    partes = t.split(" ", 1)
    if len(partes) == 2 and len(partes[0]) >= 4:
        for acao, verbos in _VERBOS.items():
            for verbo in verbos:
                if " " not in verbo and \
                        len(verbo) >= 4 and \
                        _distancia(partes[0],
                                   verbo) <= 1:
                    return acao, partes[1].strip()
    return None, t


def reconhecer(texto):
    """Comando da biblioteca ou None. Ancorado:
    conversa comum ('vou na biblioteca', 'baixa o
    volume', 'liga a luz') nao e roubada."""
    t = _norm(texto)
    t = re.sub(r"^(ei |oi )?((duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"\s+(por favor|pfv|viu|ai)$", "", t)
    if not t or len(t.split()) > 9:
        return None
    tokens = t.split()
    tem_biblioteca = any(_parece_biblioteca(x)
                         for x in tokens)
    tem_offline = any(x in ("offline", "ofline",
                            "offiline")
                      for x in tokens)
    # Listar: 'biblioteca offline', 'o que tem
    # offline?', 'mostra a biblioteca do ultron'
    if tem_offline and (
            tem_biblioteca
            or t in ("o que tem offline",
                     "que tem offline",
                     "o que tem de offline",
                     "tem o que offline",
                     "modulos offline",
                     "pacotes offline")):
        return {"tipo": "biblioteca_listar"}
    if tem_biblioteca and t in (
            "biblioteca", "biblioteca do ultron",
            "mostra a biblioteca",
            "me mostra a biblioteca",
            "abre a biblioteca",
            "biblioteca de modulos"):
        return {"tipo": "biblioteca_listar"}
    # Ligar/desligar/baixar <modulo>: verbo no
    # comeco + modulo citado. 'liga a luz' nao tem
    # modulo do catalogo; 'desliga o modulo leis'
    # tem — e NAO pode virar desligar o PC.
    acao, resto = _verbo_inicial(t)
    if acao and resto:
        resto_limpo = re.sub(
            r"^(o |a |os |as )?(modulo |pacote )?",
            "", resto)
        resto_limpo = re.sub(
            r"\s+(offline|da biblioteca|do ultron)$",
            "", resto_limpo)
        m = _achar_modulo(resto_limpo)
        if m is None:
            return None
        # Alias generico sozinho ('moto', 'receitas',
        # 'lei') so vale com modulo/pacote/offline
        # na frase, pra nao roubar conversa.
        alias_casado = None
        for alias in m["aliases"]:
            if re.search(r"\b%s\b" % re.escape(alias),
                         resto_limpo):
                if alias_casado is None or \
                        len(alias) > len(alias_casado):
                    alias_casado = alias
        generico = alias_casado in (
            "moto", "receitas", "lei", "socorros",
            "emergencia")
        if generico and not re.search(
                r"\b(modulo|pacote|offline|"
                r"biblioteca)\b", t):
            return None
        if acao == "baixar":
            return {"tipo": "biblioteca_baixar_pedir",
                    "modulo": m["id"]}
        return {"tipo": "biblioteca_interruptor",
                "modulo": m["id"],
                "ligado": acao == "ligar"}
    return None


def executar(pedido, pasta=None):
    """(texto, acao|None). Baixar NUNCA executa
    aqui: volta acao precisa_confirmar com o
    tamanho ja mostrado — o sim dele decide."""
    pedido = pedido or {}
    tipo = pedido.get("tipo")
    if tipo == "biblioteca_listar":
        return texto_lista(pasta), {
            "tipo": "biblioteca_listar"}
    if tipo == "biblioteca_interruptor":
        ok, texto = definir_ligado(
            pedido.get("modulo"),
            bool(pedido.get("ligado")), pasta=pasta)
        return texto, {
            "tipo": "biblioteca_interruptor",
            "modulo": pedido.get("modulo"),
            "ligado": bool(pedido.get("ligado")),
            "ok": ok}
    if tipo == "biblioteca_baixar_pedir":
        m = modulo(pedido.get("modulo"))
        if m is None:
            return ("Não conheço esse pacote, "
                    "Senhor."), None
        if esta_baixado(m["id"], pasta):
            return ("O %s já está no PC, Senhor — "
                    "nada pra baixar."
                    % m["nome"]), None
        return texto_pedir_sim(m), {
            "tipo": "biblioteca_baixar",
            "modulo": m["id"],
            "precisa_confirmar": True}
    return None
