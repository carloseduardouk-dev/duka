# obsidian_vault.py (Ultron v5.1)
# Le uma pasta de notas Markdown no estilo Obsidian e devolve os nos
# e as conexoes do vault, no mesmo formato de no usado pelo grafo
# (titulo / detalhe / categoria / origem).
# So usa a biblioteca padrao. Nunca levanta excecao para fora: em
# qualquer erro, devolve ([], []).
import os
import re

# [[Nome]] ou [[Nome|texto]] (o texto depois de | e #secao sao ignorados).
_PADRAO_LINK = re.compile(r"\[\[([^\]|#\]]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")

# Links para um arquivo que nao existe no vault sao ignorados, por isso
# a conexao so e criada quando o destino esta entre os titulos lidos.


def ler_vault(pasta):
    """Le recursivamente os *.md de `pasta` e devolve (nos, conexoes).

    Cada arquivo vira um no:
        {"titulo": nome sem .md, "detalhe": primeira linha nao vazia
         (max. 120 caracteres), "categoria": "Vault", "origem": caminho}

    Cada link [[Nome]] ou [[Nome|texto]] dentro de um arquivo vira uma
    conexao (titulo_origem, titulo_destino), so quando o destino existe
    como arquivo no vault. Arquivos ocultos (nome comecado por ".", em
    qualquer nivel, incluindo pastas ocultas) sao ignorados.

    Se `pasta` for vazia, inexistente ou nao for um diretorio, devolve
    ([], []) sem erro. Qualquer outro erro tambem devolve ([], []).
    """
    try:
        if not pasta or not isinstance(pasta, (str, os.PathLike)):
            return [], []
        pasta = os.fspath(pasta)
        if not pasta or not os.path.isdir(pasta):
            return [], []

        titulos = set()
        arquivos = []  # (titulo, caminho, texto)
        for raiz, pastas, nomes in os.walk(pasta):
            # Ignora pastas ocultas (nao desce nelas).
            pastas[:] = [p for p in pastas if not p.startswith(".")]
            for nome in sorted(nomes):
                if nome.startswith("."):
                    continue
                if not nome.lower().endswith(".md"):
                    continue
                caminho = os.path.join(raiz, nome)
                titulo = nome[:-3]
                try:
                    with open(caminho, "r", encoding="utf-8", errors="ignore") as f:
                        texto = f.read()
                except Exception:
                    continue
                titulos.add(titulo)
                arquivos.append((titulo, caminho, texto))

        nos = []
        conexoes = []
        vistos = set()
        for titulo, caminho, texto in arquivos:
            detalhe = ""
            for linha in texto.splitlines():
                linha = linha.strip()
                if linha:
                    detalhe = linha[:120]
                    break
            nos.append({
                "titulo": titulo,
                "detalhe": detalhe,
                "categoria": "Vault",
                "origem": os.path.abspath(caminho),
            })
            for destino in _PADRAO_LINK.findall(texto):
                destino = destino.strip()
                if not destino or destino not in titulos:
                    continue
                par = (titulo, destino)
                if par not in vistos:
                    vistos.add(par)
                    conexoes.append(par)

        return nos, conexoes
    except Exception:
        return [], []


def carregar_nos_vault():
    """Le o vault configurado na memoria e devolve (nos, conexoes).

    O caminho do vault fica em memoria_ultron.json, na chave
    "vault_obsidian". Sem caminho salvo (ou com caminho invalido),
    devolve ([], []) sem erro.
    """
    try:
        from memoria import carregar_memoria
        dados = carregar_memoria()
        pasta = (dados or {}).get("vault_obsidian") or ""
        return ler_vault(pasta)
    except Exception:
        return [], []


# --- Notas com coordenadas (v6.2, para o mapa do Inicio) ---
# Formatos aceitos (qualquer um dos dois, lat antes de lon):
#   frontmatter YAML no topo da nota:
#       ---
#       lat: -22.8526
#       lon: -43.7753
#       ---
#   ou uma linha em qualquer lugar da nota:
#       local: -22.8526, -43.7753
#   "geo:" vale no lugar de "local:"; "latitude"/"longitude" e
#   "lng" valem no lugar de "lat"/"lon". "geo: [lat, lon]" (lista)
#   tambem vale. So vale numero decimal com ponto; lat -90..90 e
#   lon -180..180. Sem coordenadas validas, a nota e ignorada.

_PADRAO_NUM = r"(-?\d+(?:\.\d+)?)"
_PADRAO_LOCAL = re.compile(
    r"(?:^|\n)\s*(?:local|geo|location|localização|localizacao)"
    r"\s*:\s*\[?\s*" + _PADRAO_NUM + r"\s*,\s*" + _PADRAO_NUM + r"\s*\]?",
    re.IGNORECASE)
_PADRAO_LAT = re.compile(
    r"(?:^|\n)\s*(?:lat|latitude)\s*:\s*" + _PADRAO_NUM, re.IGNORECASE)
_PADRAO_LON = re.compile(
    r"(?:^|\n)\s*(?:lon|lng|longitude)\s*:\s*" + _PADRAO_NUM, re.IGNORECASE)
_PADRAO_GEO_LISTA = re.compile(
    r"(?:^|\n)\s*geo\s*:\s*\[\s*" + _PADRAO_NUM + r"\s*,\s*"
    + _PADRAO_NUM + r"\s*\]", re.IGNORECASE)


def _coordenadas_do_texto(texto):
    """Extrai (lat, lon) do texto de uma nota ou None."""
    try:
        if not texto:
            return None
        # Frontmatter: so o bloco entre os dois primeiros "---".
        frente = ""
        linhas = texto.splitlines()
        if linhas and linhas[0].strip() == "---":
            for i in range(1, len(linhas)):
                if linhas[i].strip() == "---":
                    frente = "\n".join(linhas[1:i])
                    break
        m = _PADRAO_GEO_LISTA.search(frente)
        if m:
            lat, lon = float(m.group(1)), float(m.group(2))
        else:
            m_lat = _PADRAO_LAT.search(frente)
            m_lon = _PADRAO_LON.search(frente)
            if m_lat and m_lon:
                lat, lon = float(m_lat.group(1)), float(m_lon.group(1))
            else:
                m = _PADRAO_LOCAL.search(texto)
                if not m:
                    return None
                lat, lon = float(m.group(1)), float(m.group(2))
        if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
            return None
        return lat, lon
    except Exception:
        return None


def ler_notas_com_coordenadas(pasta):
    """Le as *.md de `pasta` e devolve as que tem coordenadas.

    Cada item: {"titulo": nome sem .md, "lat": float, "lon": float,
    "origem": caminho}. Sem pasta valida ou sem notas com coordenadas,
    devolve [] sem erro. Nunca levanta excecao para fora.
    """
    try:
        if not pasta or not isinstance(pasta, (str, os.PathLike)):
            return []
        pasta = os.fspath(pasta)
        if not pasta or not os.path.isdir(pasta):
            return []
        notas = []
        for raiz, pastas, nomes in os.walk(pasta):
            pastas[:] = [p for p in pastas if not p.startswith(".")]
            for nome in sorted(nomes):
                if nome.startswith("."):
                    continue
                if not nome.lower().endswith(".md"):
                    continue
                caminho = os.path.join(raiz, nome)
                try:
                    with open(caminho, "r", encoding="utf-8",
                              errors="ignore") as f:
                        texto = f.read()
                except Exception:
                    continue
                coords = _coordenadas_do_texto(texto)
                if coords is None:
                    continue
                lat, lon = coords
                notas.append({
                    "titulo": nome[:-3],
                    "lat": lat,
                    "lon": lon,
                    "origem": os.path.abspath(caminho),
                })
        return notas
    except Exception:
        return []


def carregar_notas_com_coordenadas():
    """Le as notas com coordenadas do vault configurado na memoria.

    Sem vault configurado (ou invalido), devolve [] sem erro.
    """
    try:
        from memoria import carregar_memoria
        dados = carregar_memoria()
        pasta = (dados or {}).get("vault_obsidian") or ""
        return ler_notas_com_coordenadas(pasta)
    except Exception:
        return []
