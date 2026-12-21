# cofre_ritual.py — DUKA v7.24.2
# Regra final 12:31: segredo SO sai falando as
# 12 frases aleatorias do papel + permissao dele
# (+ senha pessoal). Sem as 12, nada sai, nem pro
# Senhor. Uso interno do DUKA continua sempre.
# Modelo do Senhor 20/12 12:29: "Ele criptografa
# e nao pode usar? A criptografia e pra isso ele
# usa pra descriptografar e ver a senha so eu
# pondo uma senha pessoal pra eu ver a senha mas
# com permissao dele e senha mega forte".
# - DUKA descriptografa pra USO PROPRIO interno
#   (camera da sala, olhos, HA) sem expor valor.
# - Senhor so VE um segredo pelo ritual: pede,
#   DUKA confirma permissao NA TELA do PC, senha
#   pessoal mega forte em campo mascarado, mostra
#   UMA vez temporario, some sozinho, Diario sem
#   valor. Senha pessoal nunca no chat/Telegram/
#   sala/app: so campo mascarado local.
# - Quem entrar no PC sem o ritual nao ve nada.
# Sem Qt: ritual testavel; tela fica no entalho.
import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_PESSOAL = "cofre_senha_pessoal.json"
ARQUIVO_RECUPERACAO = "cofre_recuperacao.json"
PENDENTE_S = 300
MOSTRA_S = 30
_ITER = 300000

_NOMES = {
    "casa_ha_token.cofre": "token da casa",
    "senha_sistema.cofre": "senha do sistema",
    "telegram_token.cofre": "token do Telegram",
    "segredos_cofre.cofre": "segredos da Conversa",
    "conta_olhos_casa_token.cofre":
        "token dos olhos",
}

# Lista de palavras da frase de recuperacao
# (12 palavras, so na tela do PC em casa).
PALAVRAS_RECUPERACAO = (
    "casa", "rio", "mar", "sol", "lua", "estrela",
    "vento", "chuva", "terra", "fogo", "pedra", "flor",
    "arvore", "folha", "praia", "onda", "barco", "peixe",
    "passaro", "cavalo", "cachorro", "gato", "livro", "mesa",
    "cadeira", "porta", "janela", "chave", "ponte", "estrada",
    "cidade", "campo", "montanha", "vale", "lago", "neve",
    "gelo", "nuvem", "trovao", "relampago", "arco", "iris",
    "jardim", "fruta", "maca", "banana", "laranja", "uva",
    "pera", "manga", "abacaxi", "coco", "cafe", "leite",
    "pao", "queijo", "mel", "sal", "acucar", "arroz",
    "feijao", "milho", "trigo", "aveia", "ovo", "carne",
    "frango", "sino", "tambor", "violao", "piano", "flauta",
    "danca", "festa", "aniversario", "presente", "carta", "foto",
    "desenho", "pintura", "cor", "azul", "verde", "vermelho",
    "amarelo", "roxo", "rosa", "preto", "branco", "cinza",
    "dourado", "prata", "cobre", "ferro", "madeira", "vidro",
    "papel", "tecido", "couro", "bola", "pipa", "bicicleta",
    "moto", "carro", "trem", "aviao", "navio", "foguete",
    "planeta", "cometa", "orbita", "telescopio", "mapa", "bussola",
    "mochila", "barraca", "fogueira", "lanterna", "corda", "ancora",
    "vela", "leme", "farol", "porto", "ilha", "deserto",
    "floresta", "selva", "savana", "geleira", "vulcao", "cachoeira",
    "nascente", "corredeira", "penhasco", "caverna", "tunel", "castelo",
    "torre", "muralha", "praca", "mercado", "feira", "loja",
    "escola", "hospital", "igreja", "museu", "teatro", "cinema",
    "biblioteca", "oficina", "garagem", "quintal", "varanda", "telhado",
    "parede", "chao", "teto", "escada", "corredor", "quarto",
    "cozinha", "banheiro", "sala", "cama", "sofa", "armario",
    "gaveta", "espelho", "relogio", "calendario", "agenda", "caderno",
    "lapis", "caneta", "borracha", "regua", "tesoura", "cola",
    "fita", "linha", "agulha", "botao", "bolso", "camisa",
    "calca", "vestido", "chapeu", "sapato", "meia", "luva",
    "oculos", "guarda",
)


def _sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize(
            "NFKD", str(texto or "").lower())
        if not unicodedata.combining(c))


def senha_mega_forte(senha):
    """Mega forte: 16+, 3 classes, sem repeticao
    boba. Devolve (ok, motivo)."""
    s = str(senha or "")
    if len(s) < 16:
        return False, "pelo menos 16 caracteres"
    classes = sum([
        any(c.islower() for c in s),
        any(c.isupper() for c in s),
        any(c.isdigit() for c in s),
        any(not c.isalnum() for c in s)])
    if classes < 3:
        return False, ("mistura letra maiuscula, "
                       "minuscula, numero e simbolo")
    if len(set(s)) < 8:
        return False, "variada de verdade, sem repetir"
    return True, ""


def _caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_PESSOAL)


def tem_senha_pessoal(pasta=None):
    return os.path.exists(_caminho(pasta))


def definir_senha_pessoal(senha, pasta=None):
    ok, motivo = senha_mega_forte(senha)
    if not ok:
        return False, ("Senha pessoal tem que ser "
                       "mega forte, Senhor: " + motivo)
    salt = secrets.token_bytes(16)
    chave = hashlib.pbkdf2_hmac(
        "sha256", str(senha).encode("utf-8"), salt,
        _ITER, dklen=32)
    registro = {
        "v": 1,
        "salt": base64.b64encode(salt).decode(),
        "hash": base64.b64encode(chave).decode()}
    caminho = _caminho(pasta)
    fd = os.open(caminho,
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                 0o600)
    try:
        os.fchmod(fd, 0o600)
        os.write(fd, json.dumps(registro).encode())
    finally:
        os.close(fd)
    return True, ("Senha pessoal do cofre criada, "
                  "Senhor. So com ela e minha "
                  "permissao tu ve um segredo.")


def verificar_senha_pessoal(senha, pasta=None):
    try:
        with open(_caminho(pasta), encoding="utf-8") as f:
            registro = json.load(f)
        salt = base64.b64decode(registro["salt"])
        esperado = base64.b64decode(registro["hash"])
    except Exception:
        return False
    chave = hashlib.pbkdf2_hmac(
        "sha256", str(senha or "").encode("utf-8"),
        salt, _ITER, dklen=32)
    return hmac.compare_digest(chave, esperado)


# --- frase de recuperacao: 12 palavras (12:30) ---
# Geradas SO na tela do PC em casa, uma vez; ele
# anota no papel fora do PC e confirma digitando
# de volta no campo local. Guardamos so o hash.
# Dia a dia o DUKA usa o cofre por dentro sem as
# palavras; ver/recuperar segredo exige as 12 do
# papel + permissao dele + senha pessoal forte.
def _caminho_recuperacao(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_RECUPERACAO)


def _normalizar_frase(frase):
    return " ".join(_sem_acento(frase).split())


def _hash_frase(frase, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        _normalizar_frase(frase).encode("utf-8"),
        salt, _ITER, dklen=32)


def tem_frase_recuperacao(pasta=None):
    try:
        with open(_caminho_recuperacao(pasta),
                  encoding="utf-8") as f:
            return bool((json.load(f) or {})
                        .get("ativa"))
    except Exception:
        return False


def gerar_frase_recuperacao(pasta=None):
    """(frase|None, texto). SO a tela local chama
    e mostra; nunca chat/sala/log/app/correio.
    Fica pendente ate ele confirmar que anotou."""
    if tem_frase_recuperacao(pasta):
        return None, ("Ja tem frase de recuperacao "
                      "ativa, Senhor. Trocar e outro "
                      "ritual, com as 12 do papel.")
    palavras = [secrets.choice(PALAVRAS_RECUPERACAO)
                for _ in range(12)]
    frase = " ".join(palavras)
    salt = secrets.token_bytes(16)
    registro = {
        "v": 1, "ativa": False,
        "salt": base64.b64encode(salt).decode(),
        "hash": base64.b64encode(
            _hash_frase(frase, salt)).decode()}
    caminho = _caminho_recuperacao(pasta)
    fd = os.open(caminho,
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                 0o600)
    try:
        os.fchmod(fd, 0o600)
        os.write(fd, json.dumps(registro).encode())
    finally:
        os.close(fd)
    return frase, ("Anota no papel fora do PC, "
                   "Senhor, e confirma digitando "
                   "de volta aqui na tela.")


def verificar_frase(frase, pasta=None):
    try:
        with open(_caminho_recuperacao(pasta),
                  encoding="utf-8") as f:
            registro = json.load(f)
        salt = base64.b64decode(registro["salt"])
        esperado = base64.b64decode(registro["hash"])
    except Exception:
        return False
    return hmac.compare_digest(
        _hash_frase(frase, salt), esperado)


def confirmar_anotou(frase_digitada, pasta=None):
    """Ele digitou de volta na tela local: ativa.
    Errado = apaga a pendente, gera outra depois."""
    if not verificar_frase(frase_digitada, pasta):
        try:
            os.remove(_caminho_recuperacao(pasta))
        except Exception:
            pass
        return False, ("Nao conferiu, Senhor. "
                       "Apaguei a pendente; geramos "
                       "outra quando quiser.")
    caminho = _caminho_recuperacao(pasta)
    with open(caminho, encoding="utf-8") as f:
        registro = json.load(f)
    registro["ativa"] = True
    fd = os.open(caminho,
                 os.O_WRONLY | os.O_TRUNC, 0o600)
    try:
        os.fchmod(fd, 0o600)
        os.write(fd, json.dumps(registro).encode())
    finally:
        os.close(fd)
    try:
        import diario_compartilhado as _dc
        _dc.registrar(
            "Cofre do DUKA",
            "Frase de recuperacao de 12 palavras "
            "criada e anotada no papel fora do "
            "PC, Senhor — palavras fora do Diario.",
            fonte="duka", pasta=pasta)
    except Exception:
        pass
    return True, ("Frase ativa, Senhor. Papel fora "
                  "do PC, guardado. No dia a dia eu "
                  "uso o cofre por dentro sem ela.")


def nomes_guardados(pasta=None):
    """So nomes, nunca valores."""
    pasta = pasta or PASTA_ULTRON
    nomes = []
    try:
        arquivos = sorted(os.listdir(pasta))
    except Exception:
        arquivos = []
    for arquivo in arquivos:
        if arquivo.endswith(".cofre"):
            nomes.append(_NOMES.get(
                arquivo,
                arquivo[:-6].replace("_", " ")))
    return nomes


def _valor_interno(nome, pasta=None):
    """Descriptografa pra uso/ritual. Interno."""
    import senha_cofre as _sc
    nome = _sem_acento(nome)
    if "casa" in nome or "home" in nome:
        return _sc.obter_token_ha(
            pasta, finalidade="ritual do cofre")
    if "olhos" in nome:
        return _sc.obter_segredo_conta(
            "olhos_casa_token", pasta)
    if "sistema" in nome or "pc" in nome:
        return _sc.obter_senha(pasta) or ""
    return _sc.obter_segredo_conta(
        nome.replace(" ", "_"), pasta)


_pendente = {"nome": "", "quando": 0.0,
             "permissao": False}


def pedir(nome, pasta=None):
    _pendente.update(
        nome=str(nome or "").strip(),
        quando=time.time(), permissao=False)
    if not tem_senha_pessoal(pasta):
        return ("Primeiro cria tua senha pessoal "
                "mega forte na tela do PC, Senhor "
                "— abro o campo mascarado aqui. "
                "Depois: minha permissao + ela, e "
                "mostro uma vez so.")
    return ("Ritual do cofre, Senhor: confirmo "
            "minha permissao na tela do PC, tu "
            "poe a senha pessoal mega forte no "
            "campo mascarado, e mostro uma vez "
            "so, temporario. Nunca no chat.")


def confirmar_permissao():
    """So a tela local do PC chama isto."""
    if time.time() - _pendente["quando"] > PENDENTE_S:
        return False
    _pendente["permissao"] = True
    return True


def revelar(senha_pessoal, pasta=None,
            frase_recuperacao=None):
    """(valor|None, texto). Exige pedido vivo +
    permissao do DUKA + senha pessoal certa.
    Uma vez: consome o pedido. Diario sem valor."""
    nome = _pendente["nome"]
    if not nome or time.time() - \
            _pendente["quando"] > PENDENTE_S:
        return None, "Pedido vencido, Senhor. Pede de novo."
    if not _pendente["permissao"]:
        return None, ("Sem minha permissao na tela "
                      "eu nao mostro, Senhor.")
    if not tem_frase_recuperacao(pasta):
        _pendente.update(nome="", permissao=False)
        return None, ("Sem as 12 frases nada sai "
                      "do cofre, Senhor — nem pra "
                      "ti. Cria a frase na tela do "
                      "PC em casa e anota no papel.")
    if not verificar_frase(frase_recuperacao or "",
                           pasta):
        _pendente.update(nome="", permissao=False)
        return None, ("Faltam as 12 palavras do "
                      "papel, Senhor. Nada mostrado.")
    if not verificar_senha_pessoal(senha_pessoal, pasta):
        _pendente.update(nome="", permissao=False)
        return None, ("Senha pessoal nao confere, "
                      "Senhor. Nada mostrado.")
    valor = _valor_interno(nome, pasta)
    _pendente.update(nome="", permissao=False)
    if not valor:
        return None, ("Nao achei esse segredo no "
                      "meu cofre, Senhor.")
    try:
        import diario_compartilhado as _dc
        _dc.registrar(
            "Cofre do DUKA",
            "Mostrei %s uma vez pelo ritual, "
            "Senhor — permissao minha + senha "
            "pessoal, valor fora do Diario." % nome,
            fonte="duka", pasta=pasta)
    except Exception:
        pass
    return valor, ("Mostrando uma vez, Senhor. "
                   "Some em %d segundos." % MOSTRA_S)


def reconhecer(texto):
    t = _sem_acento(texto)
    if re.search(r"\bquais segredos\b.*\bcofre\b|"
                 r"\bo que (tu|voce) guarda\b.*cofre",
                 t):
        return {"tipo": "cofre_nomes"}
    m = re.search(
        r"me mostra (?:o |a )?(.+?) do (?:teu )?cofre",
        t)
    if m:
        return {"tipo": "cofre_ritual",
                "nome": m.group(1).strip()}
    if re.search(r"frase de recuperacao|"
                 r"12 palavras", t):
        return {"tipo": "cofre_frase"}
    if re.search(r"guarda (?:isso )?no (?:teu )?cofre",
                 t):
        return {"tipo": "cofre_guardar"}
    return None


def executar(pedido, pasta=None):
    tipo = pedido.get("tipo")
    if tipo == "cofre_nomes":
        nomes = nomes_guardados(pasta)
        if not nomes:
            return ("Meu cofre ta vazio por aqui, "
                    "Senhor.")
        return ("Guardo no meu cofre, Senhor: "
                + ", ".join(nomes)
                + ". Valor so pelo ritual.")
    if tipo == "cofre_frase":
        if tem_frase_recuperacao(pasta):
            return ("Frase de 12 palavras ja ativa, "
                    "Senhor — papel fora do PC.")
        return ("Gero as 12 palavras so na tela "
                "do PC em casa, Senhor, uma vez. "
                "Tu anota no papel fora do PC e "
                "confirma digitando de volta.")
    if tipo == "cofre_guardar":
        return ("Cola o segredo aqui na Conversa "
                "do PC, Senhor, que eu guardo "
                "cifrado no meu cofre e mascara "
                "na hora. Nunca pelo Telegram/sala.")
    if tipo == "cofre_ritual":
        return pedir(pedido.get("nome"), pasta)
    return ""
