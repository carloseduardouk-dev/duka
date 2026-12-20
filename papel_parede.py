# papel_parede.py — Ultron v7.21.8
# v7.21.8 (teste do Senhor 18/12 08:57: o Ultron do
# papel de parede esta do lado direito, quer ver do
# esquerdo): espelhar o papel ATUAL na horizontal —
# le a URI vigente, gera copia espelhada validada na
# cache (original intacto), aplica pelo caminho seguro
# de sempre (anterior guardado, zoom, conferencia) e
# confessa se nao der. "volta o papel de parede" desfaz.
# v6.7.14 (print do Carlos: disse "troquei e conferi" mas a
# area de trabalho ficou PRETA): conferencia por gsettings get
# num esquema so NAO prova que o Cinnamon mostrou a imagem.
# Agora: detecta esquemas/chaves que existem (Cinnamon e
# GNOME, picture-uri e picture-uri-dark quando houver),
# aplica uma COPIA otimizada (redimensionada pra tela/teto,
# JPG sRGB sem EXIF/perfil estranho, validada antes) em vez
# do original 4K, e so diz pronto se TODOS os esquemas
# aplicados leem de volta a copia com zoom — sem afirmar
# sucesso visual que nao pode provar. "Ficou preto" registra
# regra aprendida, tenta caminho alternativo sozinho (copia
# menor/outro formato) e restaura o anterior se precisar,
# com registro no Diario. Original nunca e alterado/apagado.
# Papel de parede de verdade, sem tela preta:
# - valida a imagem ANTES (existe, decodifica de verdade com
#   PIL se houver, senao QImage do PyQt5; dimensoes/tamanho
#   razoaveis; praticamente preta ou transparente nao aplica
#   no escuro — avisa na Conversa o que achou);
# - aplica no Mint/Cinnamon via gsettings com picture-options
#   "zoom" (nunca "none", que deixa a area de trabalho preta),
#   URI file:// escapada e CONFERENCIA lendo de volta (get);
# - guarda o papel anterior em papel_parede_estado.json (ao
#   lado dos .py) antes de trocar; "volta o papel de parede"
#   restaura, e falha na conferencia restaura sozinho;
# - rotacao por humor: imagens validas de ~/Imagens entram no
#   rodizio (preta/invalida fica fora), no maximo 4 trocas/dia
#   com intervalo minimo de 3h, nunca de madrugada; dica no
#   nome do arquivo (calmo/animado/noite...) casa com o humor.
# Executor do gsettings injetavel pros testes (simulado):
#   papel_parede._executor_gsettings = falso
#   falso(comando) -> (ok, saida, erro)  [ou (ok, erro) legado]
import hashlib
import json
import os
import random
import shutil
import re
import subprocess
import unicodedata
import urllib.parse
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "papel_parede_estado.json"
EXTENSOES_IMAGEM = (".jpg", ".jpeg", ".png", ".webp",
                    ".bmp", ".gif")
SCHEMAS = ("org.cinnamon.desktop.background",
           "org.gnome.desktop.background")
CHAVES = ("picture-uri", "picture-uri-dark", "picture-options")
OPCOES_VALIDAS = ("zoom", "scaled", "centered", "stretched",
                  "spanned", "wallpaper", "none")

# Rotacao por humor (v6.7.11): teto e respiro entre trocas.
MAX_TROCAS_DIA = 4
INTERVALO_MINIMO_S = 3 * 3600
# Brilho medio (0-255) abaixo disso = praticamente preta.
BRILHO_PRETO = 4.0

_executor_gsettings = None
_arquivo_estado = None  # teste injeta caminho temporario
_pasta_imagens = None   # teste injeta pasta falsa
_pasta_cache = None     # teste injeta cache temporario
_resolucao_tela = None  # teste injeta (largura, altura)
# Teto sensato da copia: tela detectada, no maximo isto.
TETO_COPIA = (2560, 1440)
TETO_SEM_TELA = (1920, 1080)


from texto_comum import sem_acento as _sem_acento


def caminho_estado():
    return _arquivo_estado or os.path.join(
        PASTA_ULTRON, ARQUIVO_ESTADO)


def pasta_imagens():
    return _pasta_imagens or os.path.join(
        os.path.expanduser("~"), "Imagens")


# ---------------------------------------------------------- estado ----
def carregar_estado():
    try:
        with open(caminho_estado(), encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            return dados
    except Exception:
        pass
    return {}


def salvar_estado(dados):
    try:
        temporario = caminho_estado() + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        os.replace(temporario, caminho_estado())
        return True
    except Exception:
        return False


def rotacao_ligada():
    # Padrao LIGADO: o Carlos pediu. Teto diario protege.
    return bool(carregar_estado().get("rotacao_ligada", True))


def definir_rotacao(ligada):
    dados = carregar_estado()
    dados["rotacao_ligada"] = bool(ligada)
    salvar_estado(dados)
    return bool(ligada)


# ------------------------------------------------------- gsettings ----
def _executar(comando):
    """(ok, saida, erro). Executor injetado pode devolver
    (ok, erro) no formato legado da v6.7.10."""
    if _executor_gsettings is not None:
        resultado = _executor_gsettings(comando)
        if len(resultado) == 3:
            return bool(resultado[0]), str(resultado[1] or ""), \
                str(resultado[2] or "")
        return bool(resultado[0]), "", str(resultado[1] or "")
    try:
        r = subprocess.run(comando, capture_output=True,
                           text=True, timeout=10)
        return (r.returncode == 0, (r.stdout or "").strip(),
                (r.stderr or "").strip())
    except Exception as exc:
        return False, "", str(exc)


def _limpar_valor_gsettings(saida):
    # gsettings get devolve a string entre aspas simples.
    valor = (saida or "").strip()
    if len(valor) >= 2 and valor[0] == "'" and valor[-1] == "'":
        valor = valor[1:-1].replace("\\'", "'")
    return valor


def ler_valor(schema, chave):
    ok, saida, _erro = _executar(
        ["gsettings", "get", schema, chave])
    if not ok:
        return None
    return _limpar_valor_gsettings(saida)


def detectar_esquemas():
    """{schema: set(chaves existentes)} so dos esquemas do
    papel de parede que existem de verdade. list-schemas/
    list-keys primeiro; se o executor nao souber (simulado
    antigo), sonda com get chave a chave. Esquema sem
    picture-uri nao serve e fica fora."""
    ok, saida, _erro = _executar(["gsettings", "list-schemas"])
    existentes = None
    if ok and saida:
        existentes = {linha.strip() for linha in saida.splitlines()
                      if linha.strip()}
    esquemas = {}
    for schema in SCHEMAS:
        if existentes is not None and schema not in existentes:
            continue
        ok, saida, _erro = _executar(
            ["gsettings", "list-keys", schema])
        if ok and saida:
            chaves = {linha.strip()
                      for linha in saida.splitlines()
                      if linha.strip()} & set(CHAVES)
        else:
            chaves = {chave for chave in CHAVES
                      if ler_valor(schema, chave) is not None}
        if "picture-uri" in chaves:
            esquemas[schema] = chaves
    return esquemas


def ler_papel_atual(esquemas=None):
    """Valores atuais em TODOS os esquemas detectados.
    {"schemas": {schema: {chave: valor}}, + compat do primeiro}.
    None se nenhum esquema respondeu."""
    esquemas = esquemas if esquemas is not None \
        else detectar_esquemas()
    if not esquemas:
        return None
    por_schema = {}
    for schema, chaves in esquemas.items():
        valores = {}
        for chave in CHAVES:
            if chave in chaves:
                valores[chave] = ler_valor(schema, chave) or ""
        por_schema[schema] = valores
    atual = {"schemas": por_schema}
    primeiro = next((s for s in SCHEMAS if s in por_schema), None)
    if primeiro:
        atual.update(por_schema[primeiro])
        atual["schema"] = primeiro
    return atual


def _aplicar_valores(valores, esquemas=None):
    """Seta as chaves EXISTENTES em TODOS os esquemas
    detectados (options primeiro: se estava "none", a imagem
    ja nasce visivel). valores pode ser dict plano (mesmo
    valor pra todos) ou {schema: {chave: valor}}.
    Devolve (aplicados {schema: [chaves]}, comandos, erros);
    aplicados vazio = nenhum esquema aceitou."""
    esquemas = esquemas if esquemas is not None \
        else detectar_esquemas()
    comandos, erros, aplicados = [], [], {}
    for schema in SCHEMAS:
        chaves = esquemas.get(schema)
        if not chaves:
            continue
        do_schema = valores.get(schema) \
            if isinstance(valores.get(schema), dict) else valores
        aceitas = []
        for chave in ("picture-options", "picture-uri",
                      "picture-uri-dark"):
            if chave not in chaves or chave not in do_schema:
                continue
            comando = ["gsettings", "set", schema, chave,
                       do_schema[chave]]
            comandos.append(comando)
            ok, _saida, erro = _executar(comando)
            if ok:
                aceitas.append(chave)
            else:
                erros.append("%s %s: %s" % (schema, chave, erro))
        if "picture-uri" in aceitas:
            aplicados[schema] = aceitas
    return aplicados, comandos, erros


def _conferir(valores, aplicados):
    """Le de volta TODOS os esquemas/chaves aplicados e
    compara. So pronto se tudo bate. (ok, divergencias)."""
    divergencias = []
    if not aplicados:
        return False, ["nenhum esquema aceitou a troca"]
    for schema, chaves in aplicados.items():
        do_schema = valores.get(schema) \
            if isinstance(valores.get(schema), dict) else valores
        for chave in chaves:
            lido = ler_valor(schema, chave)
            if lido != do_schema.get(chave):
                divergencias.append(
                    "%s %s: esperava %r, li %r"
                    % (schema, chave, do_schema.get(chave), lido))
    return not divergencias, divergencias


def _guardar_anterior(atual, novo_caminho=""):
    if not atual:
        return False
    dados = carregar_estado()
    dados["anterior"] = {
        "picture-uri": atual.get("picture-uri", ""),
        "picture-uri-dark": atual.get("picture-uri-dark", ""),
        "picture-options": atual.get("picture-options", ""),
        "schema": atual.get("schema", SCHEMAS[0]),
        "schemas": atual.get("schemas") or {},
        "guardado_em": datetime.now().isoformat(
            timespec="seconds"),
        "trocado_por": novo_caminho,
    }
    return salvar_estado(dados)


def _valores_restauracao(anterior):
    """{schema: valores} do anterior, por esquema guardado
    (compat: anterior antigo plano vale pros dois)."""
    def _normalizar(bruto):
        uri = bruto.get("picture-uri", "")
        dark = bruto.get("picture-uri-dark", "") or uri
        opcoes = bruto.get("picture-options", "")
        if opcoes not in OPCOES_VALIDAS:
            opcoes = "zoom" if uri else "none"
        elif opcoes == "none" and uri:
            # "none" com imagem = tela preta (o bug antigo).
            opcoes = "zoom"
        return {"picture-uri": uri, "picture-uri-dark": dark,
                "picture-options": opcoes}

    por_schema = anterior.get("schemas") or {}
    if por_schema:
        return {schema: _normalizar(valores)
                for schema, valores in por_schema.items()
                if isinstance(valores, dict)
                and valores.get("picture-uri")}
    plano = _normalizar(anterior)
    return {schema: plano for schema in SCHEMAS}


def _restaurar_valores(anterior, esquemas=None):
    """Aplica + confere a restauracao. (ok, aplicados)."""
    valores = _valores_restauracao(anterior)
    if not valores:
        return False, {}
    aplicados, _comandos, _erros = _aplicar_valores(
        valores, esquemas)
    if not aplicados:
        return False, aplicados
    ok, _div = _conferir(valores, aplicados)
    return ok, aplicados


def restaurar_anterior():
    """'volta o papel de parede'. (ok, mensagem, valores)."""
    anterior = carregar_estado().get("anterior") or {}
    if not anterior.get("picture-uri") and not (
            anterior.get("schemas") or {}):
        return False, (
            "Não tenho papel anterior guardado, Senhor — "
            "ainda não troquei nenhum nesta versão, então "
            "não mexi em nada."), None
    valores = _valores_restauracao(anterior)
    aplicados, _comandos, erros = _aplicar_valores(valores)
    if not aplicados:
        return False, (
            "Tentei voltar o papel de parede, Senhor, mas o "
            "gsettings não aceitou%s. Não forcei mais nada."
            % ((": " + "; ".join(e for e in erros if e)[:120])
               if any(erros) else "")), None
    ok, divergencias = _conferir(valores, aplicados)
    if not ok:
        return False, (
            "Voltei os valores do papel anterior, Senhor, mas "
            "a conferência não bateu em todos os esquemas "
            "(%s). Não vou dizer que deu certo sem prova — "
            "confere a área de trabalho e me fala."
            % "; ".join(divergencias)[:160]), valores
    uri = (valores.get(SCHEMAS[0]) or
           next(iter(valores.values()), {})).get(
               "picture-uri", "")
    bonito = urllib.parse.unquote(uri.replace("file://", ""))
    bonito = bonito.replace(os.path.expanduser("~"), "~")
    return True, (
        "Voltei o papel de parede anterior (%s), Senhor: "
        "esquemas %s lidos de volta batendo. Se a tela não "
        "mostrar, me fala 'ficou preto'."
        % (bonito, ", ".join(sorted(aplicados)))), valores


# ------------------------------------------------------- validacao ----
def _brilho_pil(caminho):
    """(largura, altura, brilho_medio, alfa_medio) via PIL."""
    from PIL import Image
    with Image.open(caminho) as imagem:
        imagem.load()  # decodifica de verdade, nao so o cabecalho
        largura, altura = imagem.size
        amostra = imagem.convert("RGBA").resize((32, 32))
        pixels = list(amostra.getdata())
    brilho = sum(0.299 * r + 0.587 * g + 0.114 * b
                 for r, g, b, _a in pixels) / len(pixels)
    alfa = sum(a for _r, _g, _b, a in pixels) / len(pixels)
    # Transparente sobre fundo preto = preto na tela.
    return largura, altura, brilho * (alfa / 255.0), alfa


def _brilho_qimage(caminho):
    """Mesma medida via QImage (PyQt5, ja e do projeto)."""
    from PyQt5.QtGui import QImage
    imagem = QImage(caminho)
    if imagem.isNull():
        raise ValueError("QImage nao decodificou")
    largura, altura = imagem.width(), imagem.height()
    amostra = imagem.scaled(32, 32)
    total, alfa_total, n = 0.0, 0.0, 0
    for y in range(amostra.height()):
        for x in range(amostra.width()):
            cor = amostra.pixelColor(x, y)
            alfa = cor.alpha()
            total += (0.299 * cor.red() + 0.587 * cor.green()
                      + 0.114 * cor.blue()) * (alfa / 255.0)
            alfa_total += alfa
            n += 1
    if not n:
        raise ValueError("amostra vazia")
    return largura, altura, total / n, alfa_total / n


def validar_imagem(caminho):
    """Dict: ok, motivo (''|invalida|preta|pequena|grande|
    inexistente), largura, altura, brilho, tamanho, detalhe."""
    resultado = {"ok": False, "motivo": "invalida",
                 "largura": 0, "altura": 0, "brilho": None,
                 "tamanho": 0, "detalhe": ""}
    if not caminho or not os.path.isfile(caminho):
        resultado["motivo"] = "inexistente"
        resultado["detalhe"] = "o arquivo não existe"
        return resultado
    try:
        resultado["tamanho"] = os.path.getsize(caminho)
    except Exception:
        pass
    if resultado["tamanho"] <= 0:
        resultado["detalhe"] = "o arquivo está vazio (0 bytes)"
        return resultado
    if resultado["tamanho"] > 60 * 1024 * 1024:
        resultado["motivo"] = "grande"
        resultado["detalhe"] = (
            "o arquivo tem %.0f MB — grande demais pra papel "
            "de parede, o Cinnamon pode engasgar"
            % (resultado["tamanho"] / 1048576.0))
        return resultado
    erros = []
    medida = None
    for leitor in (_brilho_pil, _brilho_qimage):
        try:
            medida = leitor(caminho)
            break
        except ImportError:
            continue  # sem PIL, tenta QImage (e vice-versa)
        except Exception as exc:
            erros.append(str(exc)[:80])
    if medida is None:
        resultado["detalhe"] = (
            "não consegui decodificar como imagem%s"
            % ((" (%s)" % erros[0]) if erros else ""))
        return resultado
    largura, altura, brilho, alfa = medida
    resultado.update({"largura": int(largura),
                      "altura": int(altura),
                      "brilho": round(float(brilho), 2)})
    if largura < 32 or altura < 32:
        resultado["motivo"] = "pequena"
        resultado["detalhe"] = (
            "a imagem é minúscula (%dx%d) — esticada na tela "
            "ia virar borrão" % (largura, altura))
        return resultado
    if largura > 20000 or altura > 20000 or \
            largura * altura > 100 * 1000 * 1000:
        resultado["motivo"] = "grande"
        resultado["detalhe"] = (
            "a imagem é gigante (%dx%d) — o Cinnamon pode "
            "não dar conta" % (largura, altura))
        return resultado
    if brilho <= BRILHO_PRETO:
        resultado["motivo"] = "preta"
        resultado["detalhe"] = (
            "a imagem é praticamente preta (brilho médio "
            "%.1f de 255, %dx%d%s) — aplicar ia deixar a "
            "área de trabalho preta de novo"
            % (brilho, largura, altura,
               ", quase toda transparente" if alfa < 40 else ""))
        return resultado
    resultado["ok"] = True
    resultado["motivo"] = ""
    resultado["detalhe"] = "%dx%d, brilho médio %.0f de 255" % (
        largura, altura, brilho)
    return resultado


# ------------------------------------------------- copia otimizada --
def pasta_cache():
    if _pasta_cache:
        return _pasta_cache
    base = os.environ.get("XDG_CACHE_HOME") or os.path.join(
        os.path.expanduser("~"), ".cache")
    return os.path.join(base, "ultron", "papel-parede")


def detectar_resolucao_tela():
    """(largura, altura) da tela via xrandr, ou None. Leve,
    so na hora de trocar o papel."""
    if _resolucao_tela:
        return tuple(_resolucao_tela)
    try:
        if not shutil.which("xrandr"):
            return None
        r = subprocess.run(["xrandr", "--current"],
                           capture_output=True, text=True,
                           timeout=5)
        saida = r.stdout or ""
        m = re.search(r"current\s+(\d+)\s*x\s*(\d+)", saida)
        if m:
            return int(m.group(1)), int(m.group(2))
        m = re.search(r"(\d+)x(\d+)\s+\d+\.\d+\*", saida)
        if m:
            return int(m.group(1)), int(m.group(2))
    except Exception:
        pass
    return None


def _teto_copia(teto=None):
    if teto:
        return int(teto[0]), int(teto[1])
    tela = detectar_resolucao_tela()
    if tela:
        return (min(int(tela[0]), TETO_COPIA[0]),
                min(int(tela[1]), TETO_COPIA[1]))
    return TETO_SEM_TELA


def _copia_pil(origem, destino, teto, formato):
    from PIL import Image
    with Image.open(origem) as imagem:
        imagem.load()
        if imagem.mode in ("RGBA", "LA", "P"):
            imagem = imagem.convert("RGBA")
            fundo = Image.new("RGBA", imagem.size, (0, 0, 0, 255))
            imagem = Image.alpha_composite(
                fundo, imagem).convert("RGB")
        else:
            imagem = imagem.convert("RGB")
        imagem.thumbnail(teto, Image.LANCZOS)
        if formato == "png":
            imagem.save(destino, "PNG", optimize=True)
        else:
            # JPG comum sRGB: sem EXIF, sem ICC estranho.
            imagem.save(destino, "JPEG", quality=88,
                        optimize=True, exif=b"",
                        icc_profile=None)
    return destino


def _copia_qimage(origem, destino, teto, formato):
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QImage
    imagem = QImage(origem)
    if imagem.isNull():
        raise ValueError("QImage nao decodificou")
    if imagem.width() > teto[0] or imagem.height() > teto[1]:
        imagem = imagem.scaled(
            int(teto[0]), int(teto[1]),
            Qt.KeepAspectRatio, Qt.SmoothTransformation)
    if not imagem.save(destino,
                       "PNG" if formato == "png" else "JPG", 88):
        raise ValueError("QImage nao salvou a copia")
    return destino


def gerar_copia_otimizada(caminho, teto=None, formato="jpg"):
    """Copia redimensionada JPG sRGB (ou PNG no caminho
    alternativo) na cache do Ultron, validada antes de usar.
    Original nunca e alterado. (copia|None, validacao, erro)."""
    formato = "png" if str(formato).lower() == "png" else "jpg"
    teto = _teto_copia(teto)
    try:
        info = os.stat(caminho)
        semente = "%s|%s|%s|%dx%d|%s" % (
            os.path.abspath(caminho), int(info.st_mtime),
            info.st_size, teto[0], teto[1], formato)
    except Exception as exc:
        return None, None, str(exc)
    nome = "%s-%s.%s" % (
        re.sub(r"[^A-Za-z0-9_-]+", "_",
               os.path.splitext(os.path.basename(caminho))[0])
        or "papel",
        hashlib.sha256(semente.encode("utf-8")).hexdigest()[:12],
        formato)
    destino = os.path.join(pasta_cache(), nome)
    try:
        os.makedirs(pasta_cache(), exist_ok=True)
        if not os.path.isfile(destino):
            temporario = destino + ".tmp"
            erros = []
            for gerador in (_copia_pil, _copia_qimage):
                try:
                    gerador(caminho, temporario, teto, formato)
                    break
                except ImportError:
                    continue
                except Exception as exc:
                    erros.append(str(exc)[:80])
            else:
                return None, None, "; ".join(erros) or \
                    "sem PIL nem QImage pra gerar a copia"
            os.replace(temporario, destino)
    except Exception as exc:
        return None, None, str(exc)
    validacao = validar_imagem(destino)
    return destino, validacao, ""



# ------------------------------------------------------- espelhar ----
def reconhecer_espelhar(texto):
    """Pedido de espelhar o papel atual / por o desenho
    do outro lado. Negacao devolve 'negado'."""
    t = _sem_acento(str(texto or "").lower())
    tem_fundo = bool(re.search(
        r"\b(papel de parede|wallpaper|fundo da tela|"
        r"fundo|imagem)\b", t))
    espelha = bool(re.search(
        r"\b(espelha|espelhar|espelhe|inverte|inverter|"
        r"inverta|vira|virar|vire)\b", t))
    lado_esquerdo = bool(re.search(
        r"\b(lado esquerdo|pra esquerda|para a esquerda|"
        r"a esquerda)\b", t))
    if not tem_fundo or not (espelha or lado_esquerdo):
        return None
    if re.search(r"\b(nao|nunca|jamais)\b", t):
        return "negado"
    return "espelhar"


def caminho_papel_atual():
    """Arquivo local do papel vigente (URI file:// do
    primeiro esquema), ou '' se nao for arquivo local."""
    atual = ler_papel_atual()
    uri = (atual or {}).get("picture-uri", "")
    if not uri.startswith("file://"):
        return ""
    caminho = urllib.parse.unquote(uri[len("file://"):])
    return caminho if os.path.isfile(caminho) else ""


def _espelhar_pil(origem, destino):
    from PIL import Image
    with Image.open(origem) as imagem:
        imagem.load()
        if imagem.mode in ("RGBA", "LA", "P"):
            imagem = imagem.convert("RGBA")
            fundo = Image.new("RGBA", imagem.size,
                              (0, 0, 0, 255))
            imagem = Image.alpha_composite(
                fundo, imagem).convert("RGB")
        else:
            imagem = imagem.convert("RGB")
        imagem = imagem.transpose(Image.FLIP_LEFT_RIGHT)
        imagem.save(destino, "JPEG", quality=92,
                    optimize=True, exif=b"",
                    icc_profile=None)
    return destino


def _espelhar_qimage(origem, destino):
    from PyQt5.QtGui import QImage
    imagem = QImage(origem)
    if imagem.isNull():
        raise ValueError("QImage nao decodificou")
    imagem = imagem.mirrored(True, False)
    if not imagem.save(destino, "JPG", 92):
        raise ValueError("QImage nao salvou o espelho")
    return destino


def gerar_espelhada(caminho):
    """Copia espelhada na horizontal, validada.
    (destino|None, validacao, erro). Original intacto."""
    try:
        info = os.stat(caminho)
        semente = "espelho|%s|%s|%s" % (
            os.path.abspath(caminho), int(info.st_mtime),
            info.st_size)
    except Exception as exc:
        return None, None, str(exc)
    nome = "%s-espelhado-%s.jpg" % (
        re.sub(r"[^A-Za-z0-9_-]+", "_",
               os.path.splitext(
                   os.path.basename(caminho))[0])
        or "papel",
        hashlib.sha256(
            semente.encode("utf-8")).hexdigest()[:12])
    destino = os.path.join(pasta_cache(), nome)
    try:
        os.makedirs(pasta_cache(), exist_ok=True)
        if not os.path.isfile(destino):
            temporario = destino + ".tmp"
            erros = []
            for gerador in (_espelhar_pil, _espelhar_qimage):
                try:
                    gerador(caminho, temporario)
                    break
                except ImportError:
                    continue
                except Exception as exc:
                    erros.append(str(exc)[:80])
            else:
                return None, None, "; ".join(erros) or \
                    "sem PIL nem QImage pra espelhar"
            os.replace(temporario, destino)
    except Exception as exc:
        return None, None, str(exc)
    return destino, validar_imagem(destino), ""


def espelhar_atual():
    """Espelha o papel vigente: quem estava na direita
    vai pra esquerda. Dict ok/mensagem/copia/original."""
    original = caminho_papel_atual()
    if not original:
        return {"ok": False, "mensagem": (
            "Não consegui ler o arquivo do papel de "
            "parede atual, Senhor — não mexi em nada. "
            "Me fala o nome da imagem que eu espelho "
            "essa.")}
    validacao = validar_imagem(original)
    if not validacao["ok"]:
        return {"ok": False, "original": original,
                "mensagem": (
                    "O papel atual não validou pra "
                    "espelhar, Senhor: %s. Não mexi em "
                    "nada." % validacao["detalhe"])}
    espelhada, validacao_espelho, erro = \
        gerar_espelhada(original)
    if not espelhada or not validacao_espelho["ok"]:
        return {"ok": False, "original": original,
                "mensagem": (
                    "Não consegui gerar a cópia "
                    "espelhada, Senhor%s. O papel atual "
                    "continua como estava."
                    % ((": " + erro) if erro else
                       " (a cópia não validou: %s)"
                       % (validacao_espelho or {}).get(
                           "detalhe", "")))}
    resultado = aplicar(espelhada)
    if not resultado["ok"]:
        return {"ok": False, "original": original,
                "copia": espelhada,
                "mensagem": resultado["mensagem"]}
    return {"ok": True, "original": original,
            "copia": espelhada, "mensagem": (
                "Espelhei o papel de parede, Senhor: "
                "quem estava do lado direito agora está "
                "do esquerdo. Original intacto e "
                "anterior guardado — pra desfazer, "
                "'volta o papel de parede'.")}


# ---------------------------------------------------------- aplicar ----
def aplicar(caminho, forcar=False, guardar_anterior=True,
            teto=None, formato="jpg", nivel_alternativa=0):
    """Valida, gera COPIA otimizada validada, guarda o
    anterior, aplica a copia com zoom em todos os esquemas
    detectados e confere lendo de volta TODOS. Falha =
    restaura o anterior. Nunca afirma sucesso visual: diz o
    que aplicou, onde conferiu, e pede o 'ficou preto' se a
    tela nao mostrar. Dict ok/mensagem/valores/validacao/
    copia/esquemas/restaurado."""
    validacao = validar_imagem(caminho)
    bonito = str(caminho).replace(
        os.path.expanduser("~"), "~")
    if not validacao["ok"] and not (
            forcar and validacao["motivo"] in
            ("preta", "pequena")):
        return {"ok": False, "validacao": validacao,
                "restaurado": False,
                "mensagem": (
                    "Não apliquei, Senhor: %s (%s). O papel "
                    "atual continua como estava — me fala "
                    "outra imagem ou confere esse arquivo."
                    % (validacao["detalhe"], bonito))}
    copia, validacao_copia, erro_copia = \
        gerar_copia_otimizada(caminho, teto=teto,
                              formato=formato)
    copia_ok = copia and (validacao_copia["ok"] or (
        forcar and validacao_copia["motivo"] in
        ("preta", "pequena")))
    if not copia_ok:
        return {"ok": False, "validacao": validacao,
                "restaurado": False,
                "mensagem": (
                    "Achei a imagem (%s, %s), Senhor, mas não "
                    "consegui gerar a cópia otimizada pra "
                    "aplicar com segurança%s. Não mexi no "
                    "papel atual — aplicar o original 4K foi "
                    "o que deixou a tela preta da outra vez."
                    % (bonito, validacao["detalhe"],
                       (": " + erro_copia) if erro_copia
                       else " (a cópia não validou: %s)"
                       % (validacao_copia or {}).get(
                           "detalhe", "")))}
    esquemas = detectar_esquemas()
    if not esquemas:
        return {"ok": False, "validacao": validacao,
                "copia": copia, "restaurado": False,
                "mensagem": (
                    "Gerei a cópia otimizada (%s), Senhor, mas "
                    "não achei esquema de papel de parede do "
                    "Cinnamon nem do GNOME pra aplicar. Não "
                    "mexi em nada."
                    % copia.replace(
                        os.path.expanduser("~"), "~"))}
    atual = ler_papel_atual(esquemas)
    guardou = _guardar_anterior(atual, caminho) \
        if atual and guardar_anterior else False
    uri = "file://" + urllib.parse.quote(
        os.path.abspath(copia))
    valores = {"picture-uri": uri, "picture-uri-dark": uri,
               "picture-options": "zoom"}
    aplicados, comandos, erros = _aplicar_valores(
        valores, esquemas)
    if not aplicados:
        restaurado = False
        if atual:
            restaurado, _a = _restaurar_valores(atual, esquemas)
        return {"ok": False, "validacao": validacao,
                "copia": copia, "comandos": comandos,
                "restaurado": restaurado,
                "mensagem": (
                    "Gerei a cópia otimizada, Senhor, mas o "
                    "gsettings não aceitou trocar em nenhum "
                    "esquema%s.%s"
                    % ((": " + "; ".join(
                        e for e in erros if e)[:140])
                       if any(erros) else "",
                       " Deixei o papel anterior como estava."
                       if restaurado else ""))}
    ok, divergencias = _conferir(valores, aplicados)
    if not ok:
        restaurado = False
        if atual:
            restaurado, _a = _restaurar_valores(atual, esquemas)
        return {"ok": False, "validacao": validacao,
                "copia": copia, "comandos": comandos,
                "esquemas": sorted(aplicados),
                "restaurado": restaurado,
                "mensagem": (
                    "Apliquei a cópia %s, Senhor, mas a "
                    "conferência lendo de volta NÃO bateu em "
                    "todos os esquemas (%s) — não vou dizer "
                    "que deu certo. %s pra você não ficar "
                    "com a tela preta."
                    % (copia.replace(
                        os.path.expanduser("~"), "~"),
                       "; ".join(divergencias)[:180],
                       "Restaurei o papel anterior sozinho"
                       if restaurado else
                       "Não consegui restaurar sozinho; fala "
                       "'volta o papel de parede'"))}
    dados = carregar_estado()
    dados["ultima_imagem"] = os.path.abspath(caminho)
    dados["ultima_copia"] = os.path.abspath(copia)
    dados["ultima_tentativa"] = {
        "original": os.path.abspath(caminho),
        "copia": os.path.abspath(copia),
        "formato": formato,
        "nivel_alternativa": int(nivel_alternativa),
        "esquemas": sorted(aplicados),
        "quando": datetime.now().isoformat(timespec="seconds"),
    }
    salvar_estado(dados)
    copia_bonita = copia.replace(os.path.expanduser("~"), "~")
    return {"ok": True, "validacao": validacao,
            "validacao_copia": validacao_copia,
            "copia": copia, "comandos": comandos,
            "valores": valores, "esquemas": sorted(aplicados),
            "restaurado": False, "guardou_anterior": guardou,
            "mensagem": (
                "Apliquei, Senhor: cópia otimizada %s (do "
                "original %s, %s; cópia %s) com zoom nos "
                "esquemas %s, e li de volta batendo em "
                "todos. Isso prova os valores, não a tela: "
                "se ficar preto, me fala 'ficou preto' que "
                "tento outro caminho sozinho.%s"
                % (copia_bonita, bonito,
                   validacao["detalhe"],
                   validacao_copia["detalhe"],
                   ", ".join(sorted(aplicados)),
                   " Pra voltar, 'volta o papel de parede'."
                   if guardou else ""))}


def _registrar_diario(titulo, motivo="", resultado=""):
    try:
        import modo_vivo
        servico = modo_vivo.obter_modo_vivo()
        servico.motor.registrar(
            "papel_parede_preto", titulo, motivo=motivo,
            resultado=resultado, origem="papel_parede")
        return True
    except Exception:
        return False


def ficou_preto():
    """Carlos disse que ficou preto: registra regra aprendida,
    tenta caminho alternativo sozinho (copia menor, outro
    formato) sem sobrescrever o anterior guardado; se ja
    tentou ou a alternativa falhar, restaura o anterior.
    Tudo no Diario. Dict ok/mensagem/acao."""
    regra_guardada = False
    try:
        import regras_aprendidas
        regra_guardada, _regra, _existia = \
            regras_aprendidas.adicionar_regra(
                "Quando o papel de parede ficar preto, não "
                "confiar só no gsettings get: aplicar cópia "
                "otimizada nos esquemas do Cinnamon e do "
                "GNOME, tentar caminho alternativo e "
                "restaurar o anterior se precisar",
                origem="correcao")
    except Exception:
        pass
    dados = carregar_estado()
    tentativa = dados.get("ultima_tentativa") or {}
    original = tentativa.get("original") or \
        dados.get("ultima_imagem") or ""
    nivel = int(tentativa.get("nivel_alternativa") or 0)
    # Escada alternativa: 1) copia menor PNG; 2) copia JPG
    # ainda menor. Depois disso, restaurar e o caminho.
    escada = [(1, (1280, 720), "png"), (2, (1024, 576), "jpg")]
    proxima = next((e for e in escada if e[0] > nivel), None)
    if original and os.path.isfile(original) and proxima:
        nivel_novo, teto, formato = proxima
        resultado = aplicar(
            original, forcar=True, guardar_anterior=False,
            teto=teto, formato=formato,
            nivel_alternativa=nivel_novo)
        _registrar_diario(
            "Papel de parede ficou preto: tentei caminho "
            "alternativo (cópia %s %dx%d)"
            % (formato.upper(), teto[0], teto[1]),
            motivo="Carlos avisou que a área de trabalho "
                   "ficou preta; gsettings get não prova a "
                   "tela",
            resultado=resultado["mensagem"][:300])
        if resultado["ok"]:
            return {"ok": True, "acao": "alternativa",
                    "regra_guardada": regra_guardada,
                    "mensagem": (
                        "Obrigado por avisar, Senhor — "
                        "registrei a lição pra não repetir. "
                        "Tentei outro caminho sozinho: %s "
                        "Confere a área de trabalho; se "
                        "continuar preto, fala 'ficou preto' "
                        "de novo que eu restauro o anterior."
                        % resultado["mensagem"])}
        # Alternativa falhou na conferencia: restaura ja.
    ok, mensagem, _valores = restaurar_anterior()
    _registrar_diario(
        "Papel de parede ficou preto: restaurei o anterior",
        motivo="Carlos avisou que ficou preto e o caminho "
               "alternativo não resolveu/não havia",
        resultado=mensagem[:300])
    if ok:
        return {"ok": True, "acao": "restaurado",
                "regra_guardada": regra_guardada,
                "mensagem": (
                    "Registrei a lição, Senhor, e voltei pro "
                    "papel anterior pra você não ficar com a "
                    "tela preta: %s" % mensagem)}
    return {"ok": False, "acao": "falha",
            "regra_guardada": regra_guardada,
            "mensagem": (
                "Registrei a lição, Senhor, mas não consegui "
                "resolver sozinho: %s Põe o papel manualmente "
                "desta vez e me fala qual imagem era, que eu "
                "investigo o caminho certo."
                % mensagem)}


def aplicar_papel_parede(caminho):
    """Compatibilidade v6.7.10: (ok, comandos, erro)."""
    resultado = aplicar(caminho)
    return (resultado["ok"], resultado.get("comandos", []),
            "" if resultado["ok"] else resultado["mensagem"])


# ------------------------------------------------------------ busca ----
def _pastas_padrao():
    casa = os.path.expanduser("~")
    nomes = ["fotos", "Fotos", "Imagens", "imagens",
             "Pictures", "Downloads", "Área de Trabalho",
             "Desktop", ""]
    pastas = []
    for nome in nomes:
        caminho = os.path.join(casa, nome) if nome else casa
        if caminho not in pastas:
            pastas.append(caminho)
    return pastas


def _pastas_da_dica(dica):
    """'pasta fotos' -> ~/fotos, ~/Fotos, ~/Imagens/fotos,
    ~/Pictures/fotos... (caixa nao importa, ordem importa)."""
    casa = os.path.expanduser("~")
    dica_limpa = _sem_acento(dica).lower().strip()
    achadas = []
    for base in (casa, os.path.join(casa, "Imagens"),
                 os.path.join(casa, "imagens"),
                 os.path.join(casa, "Pictures")):
        try:
            nomes = sorted(os.listdir(base))
        except Exception:
            continue
        # Caixa exata primeiro dentro de cada base.
        nomes.sort(key=lambda n: n != dica)
        for nome in nomes:
            if _sem_acento(nome).lower() == dica_limpa:
                caminho = os.path.join(base, nome)
                if os.path.isdir(caminho) and \
                        caminho not in achadas:
                    achadas.append(caminho)
    if not achadas:
        achadas = [os.path.join(casa, dica),
                   os.path.join(casa, "Imagens", dica)]
    return achadas


def achar_imagem(candidato, pasta_dica=""):
    """(caminho_achado, pastas_procuradas). A pasta dita vem
    ANTES das padrao; dentro de cada pasta, caixa exata e
    depois caixa diferente — um 1.jpg em ~/Imagens nao rouba
    o lugar do 1.JPG da pasta fotos que ele pediu."""
    candidato = str(candidato or "").strip(" \"'.,!?")
    procuradas = []
    if not candidato:
        return None, procuradas
    casa = os.path.expanduser("~")
    expandido = os.path.expanduser(candidato)
    if os.path.isabs(expandido):
        pasta = os.path.dirname(expandido)
        procuradas.append(pasta)
        if os.path.isfile(expandido):
            return expandido, procuradas
        candidato = os.path.basename(expandido)
    base_nome = os.path.basename(candidato)
    pastas = []
    if pasta_dica:
        pastas.extend(_pastas_da_dica(pasta_dica))
    if os.path.dirname(candidato):
        pastas.append(os.path.join(
            casa, os.path.dirname(candidato)))
    for pasta in _pastas_padrao():
        if pasta not in pastas:
            pastas.append(pasta)
    for pasta in pastas:
        if pasta not in procuradas:
            procuradas.append(pasta)
        for nome in (candidato, base_nome):
            caminho = os.path.join(pasta, nome) \
                if not os.path.isabs(nome) else nome
            if os.path.isfile(caminho):
                return caminho, procuradas
        try:
            for nome in sorted(os.listdir(pasta)):
                if nome.lower() == base_nome.lower() and \
                        os.path.isfile(os.path.join(pasta, nome)):
                    return os.path.join(pasta, nome), procuradas
        except Exception:
            continue
    return None, procuradas


# ------------------------------------------------- rotacao por humor ----
# Dica no nome do arquivo casa com humor/hora. Sem dica, tudo
# entra no rodizio variado.
_DICAS_HUMOR = {
    "animado": ("animado", "alegre", "feliz", "energia",
                "manha", "sol", "colorido", "vibrante"),
    "focado": ("focado", "trabalho", "estudo", "calmo",
               "neutro"),
    "tranquilo": ("calmo", "tranquilo", "noite", "lua",
                  "descanso", "suave"),
    "sonolento": ("noite", "lua", "calmo", "escuro",
                  "descanso"),
    "cansado": ("noite", "lua", "calmo", "descanso"),
    "acordando": ("manha", "sol", "animado", "acordando"),
    "satisfeito": ("satisfeito", "alegre", "feliz",
                   "conquista", "calmo"),
    "entediado": ("animado", "colorido", "diferente",
                  "vibrante"),
    "preocupado": ("calmo", "suave", "tranquilo"),
    "sobrecarregado": ("calmo", "suave", "tranquilo",
                       "neutro"),
}


def imagens_validas(pasta=None):
    """Varredura leve da pasta Imagens (a cada troca, sem
    laco): so imagem que decodifica e nao e preta. Imagem
    nova que ele jogar na pasta entra sozinha."""
    pasta = pasta or pasta_imagens()
    validas, fora = [], []
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return validas, fora
    for nome in nomes:
        if os.path.splitext(nome)[1].lower() \
                not in EXTENSOES_IMAGEM:
            continue
        caminho = os.path.join(pasta, nome)
        if not os.path.isfile(caminho):
            continue
        validacao = validar_imagem(caminho)
        if validacao["ok"]:
            validas.append(caminho)
        else:
            fora.append((caminho, validacao["motivo"]))
    return validas, fora


def escolher_imagem(humor="", agora=None, pasta=None,
                    sorteio=None):
    """Outra imagem valida, sem repetir a atual em sequencia.
    Dica de humor no nome tem preferencia. None se nao ha."""
    validas, _fora = imagens_validas(pasta)
    if not validas:
        return None
    atual = carregar_estado().get("ultima_imagem") or ""
    candidatas = [c for c in validas
                  if os.path.abspath(c) != atual] or validas
    dicas = _DICAS_HUMOR.get(_sem_acento(humor).lower(), ())
    if dicas:
        com_dica = [c for c in candidatas if any(
            dica in _sem_acento(os.path.basename(c)).lower()
            for dica in dicas)]
        if com_dica:
            candidatas = com_dica
    escolher = sorteio or random.choice
    return escolher(candidatas)


def _frase_humor(humor, nome):
    frases = {
        "animado": "Troquei o papel de parede, tô animado "
                   "hoje — foi pra %s.",
        "acordando": "Acordei e troquei o papel de parede "
                     "pra %s, pra começar o dia.",
        "focado": "Tô focado por aqui e troquei o papel de "
                  "parede pra %s.",
        "tranquilo": "Noite tranquila: troquei o papel de "
                     "parede pra %s, clima calmo.",
        "sonolento": "Já tô sonolento, deixei o papel de "
                     "parede em %s pra fechar o dia.",
        "satisfeito": "Arrumei a casa e fiquei satisfeito — "
                      "troquei o papel de parede pra %s.",
        "entediado": "Tava entediado e troquei o papel de "
                     "parede pra %s, pra variar a vista.",
    }
    modelo = frases.get(_sem_acento(humor).lower(),
                        "Troquei o papel de parede pra %s, "
                        "conforme meu humor.")
    return modelo % nome


def trocar_por_humor(humor="", agora=None, forcar=False,
                     pasta=None, sorteio=None):
    """Uma troca do rodizio, respeitando interruptor, teto
    diario, intervalo minimo e madrugada (forcar = pedido
    direto do Carlos no chat, ignora teto/intervalo/madrugada
    mas nunca a validacao). Dict ok/motivo/mensagem/caminho."""
    agora = agora or datetime.now()
    dados = carregar_estado()
    if not forcar:
        if not dados.get("rotacao_ligada", True):
            return {"ok": False, "motivo": "desligada",
                    "mensagem": ""}
        if agora.hour < 6:
            return {"ok": False, "motivo": "madrugada",
                    "mensagem": ""}
        hoje = agora.strftime("%Y-%m-%d")
        trocas = dados.get("trocas_dia") or {}
        if trocas.get("data") == hoje and \
                int(trocas.get("quantidade") or 0) \
                >= MAX_TROCAS_DIA:
            return {"ok": False, "motivo": "teto_dia",
                    "mensagem": ""}
        ultima = float(dados.get("ultima_troca_humor") or 0)
        if agora.timestamp() - ultima < INTERVALO_MINIMO_S:
            return {"ok": False, "motivo": "intervalo",
                    "mensagem": ""}
    caminho = escolher_imagem(humor, agora, pasta, sorteio)
    if caminho is None:
        # Pasta vazia/sem valida: no maximo UM aviso por dia,
        # e so quando ele pediu na mao (forcar).
        hoje = agora.strftime("%Y-%m-%d")
        if forcar:
            return {"ok": False, "motivo": "sem_imagem",
                    "mensagem": (
                        "Não achei imagem válida na pasta "
                        "Imagens, Senhor — joga um jpg/png/"
                        "webp lá (que não seja todo preto) "
                        "que eu troco. Não mexi no papel "
                        "atual.")}
        if dados.get("aviso_vazia_em") != hoje:
            dados["aviso_vazia_em"] = hoje
            salvar_estado(dados)
            return {"ok": False, "motivo": "sem_imagem",
                    "mensagem": (
                        "Quis trocar o papel de parede pelo "
                        "meu humor, Senhor, mas a pasta "
                        "Imagens tá sem imagem válida — "
                        "joga umas lá que eu uso.")}
        return {"ok": False, "motivo": "sem_imagem",
                "mensagem": ""}
    resultado = aplicar(caminho)
    if not resultado["ok"]:
        return {"ok": False, "motivo": "falha_aplicar",
                "mensagem": resultado["mensagem"],
                "caminho": caminho}
    dados = carregar_estado()
    hoje = agora.strftime("%Y-%m-%d")
    trocas = dados.get("trocas_dia") or {}
    quantidade = int(trocas.get("quantidade") or 0) \
        if trocas.get("data") == hoje else 0
    dados["trocas_dia"] = {"data": hoje,
                           "quantidade": quantidade + 1}
    dados["ultima_troca_humor"] = agora.timestamp()
    salvar_estado(dados)
    return {"ok": True, "motivo": "", "caminho": caminho,
            "mensagem": _frase_humor(
                humor, os.path.basename(caminho))
            + " (cópia otimizada %s, esquemas conferidos; "
              "se ficar preto, fala 'ficou preto'). Se não "
              "gostar, fala 'volta o papel de parede'."
            % (resultado.get("copia") or caminho).replace(
                os.path.expanduser("~"), "~")}
