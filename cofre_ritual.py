# cofre_ritual.py — DUKA v7.36.14 (base v7.36.13)
# v7.36.14 regra dele pra senha pessoal: uma maiuscula,
# uma minuscula e numeros; simbolo opcional; sem
# tamanho minimo obrigatorio. Medidor segue isso.
# v7.36.13: medidor justo (maiuscula+minuscula+numero+
# simbolo = forte, sem tamanho obrigatorio; aviso so se
# realmente fraca) e ordem certa (janelinha primeiro,
# confirmacao so depois de criada de verdade).
# v7.36.12 ordem dele: senha pessoal a que ele quiser,
# sem tamanho/complexidade; fraca so avisa, nao bloqueia.
# v7.36.11: facial certeza alta substitui tudo (regra dele)
# v7.36.10: desbloqueio facial uso interno (desbloqueio_facial.py)
# v7.36.9: olhinho mostrar/ocultar na senha pessoal
# (pedido dele: ver pra saber se errou) + confirmacao
# justa com erro apontado sem expor valor.
# v7.36.8: comando local deterministico pra senha
# do PC no cofre e senha pessoal (nao cai no cerebro
# nem vira senha de conta). Janelinha mascarada local;
# ele so digita a senha, mais nada.
# v7.36.6: confirmacao visivel, normalizacao justa
# (espaco/caixa/acento nao reprovam), divergencia
# por posicao sem valor, interrupcao logada.
# Regra final 12:31: segredo SO sai falando as
# 12 frases aleatorias do papel + permissao dele
# (+ senha pessoal). Sem as 12, nada sai, nem pro
# Senhor. Uso interno do DUKA continua sempre.
# Modelo do Senhor 20/12 12:29: "Ele criptografa
# e nao pode usar? A criptografia e pra isso ele
# usa pra descriptografar e ver a senha so eu
# pondo uma senha pessoal pra eu ver a senha mas
# com permissao dele e senha pessoal".
# - DUKA descriptografa pra USO PROPRIO interno
#   (camera da sala, olhos, HA) sem expor valor.
# - Senhor so VE um segredo pelo ritual: pede,
#   DUKA confirma permissao NA TELA do PC, senha
#   pessoal em campo mascarado, mostra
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
ARQUIVO_CRIACAO = "cofre_criacao_pendente.json"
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


def senha_forte(senha):
    """Regra dele (22/12): uma maiuscula, uma
    minuscula e numeros = forte. Caractere especial
    e opcional, sem tamanho minimo obrigatorio.
    Devolve (forte, motivo)."""
    s = str(senha or "")
    tem_maiuscula = any(c.isupper() for c in s)
    tem_minuscula = any(c.islower() for c in s)
    tem_numero = any(c.isdigit() for c in s)
    if tem_maiuscula and tem_minuscula and tem_numero:
        return True, ""
    return False, ("poe uma maiuscula, uma minuscula "
                   "e numeros; simbolo e opcional")


# Nome antigo mantido so pra quem ja chamava.
def senha_mega_forte(senha):
    return senha_forte(senha)


def _caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_PESSOAL)


def comparar_senha_pessoal(a, b):
    """(ok, texto). Justa: espaco nas pontas nao reprova;
    caixa/simbolo importam (e senha). Erro aponta a
    posicao, nunca expoe caractere nenhum."""
    a = str(a or "").strip()
    b = str(b or "").strip()
    if a == b and a:
        return True, ""
    if not a or not b:
        return False, "Campo vazio, Senhor. Nada criado."
    for i, (x, y) in enumerate(zip(a, b), 1):
        if x != y:
            return False, ("Nao conferiu, Senhor: diverge "
                           "no caractere %d. Nada criado; "
                           "tenta de novo vendo pelo "
                           "olhinho." % i)
    return False, ("Nao conferiu, Senhor: uma tem %d "
                   "caracteres e a outra %d. Nada "
                   "criado; tenta de novo vendo pelo "
                   "olhinho." % (len(a), len(b)))



def tem_senha_pessoal(pasta=None):
    return os.path.exists(_caminho(pasta))


def definir_senha_pessoal(senha, pasta=None):
    # v7.36.12: ele poe a que quiser. Vazia nao;
    # fraca so avisa no texto, nunca bloqueia.
    if not str(senha or "").strip():
        return False, "Campo vazio, Senhor. Nada criado."
    _forte, _motivo = senha_forte(senha)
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
    limpar_criacao(pasta)
    if _forte:
        return True, ("Senha pessoal do cofre criada, "
                      "Senhor — forte: maiuscula, "
                      "minuscula e numeros.")
    return True, ("Senha pessoal do cofre criada, "
                  "Senhor. Aviso sem bloquear: ela "
                  "ficou fraca — %s. Tua facial e a "
                  "senha mais forte mesmo." % _motivo)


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


def marcar_criacao(tipo, pasta=None):
    """Marcador SEM valor: se atualizar/reiniciar
    no meio, o boot sabe e avisa a Muse."""
    caminho = os.path.join(pasta or PASTA_ULTRON,
                           ARQUIVO_CRIACAO)
    try:
        fd = os.open(caminho, os.O_WRONLY |
                     os.O_CREAT | os.O_TRUNC, 0o600)
        try:
            os.fchmod(fd, 0o600)
            os.write(fd, json.dumps(
                {"tipo": str(tipo or "frase"),
                 "quando": int(time.time())}).encode())
        finally:
            os.close(fd)
        return True
    except Exception:
        return False


def limpar_criacao(pasta=None):
    try:
        os.remove(os.path.join(pasta or PASTA_ULTRON,
                               ARQUIVO_CRIACAO))
    except Exception:
        pass


def criacao_pendente(pasta=None):
    try:
        with open(os.path.join(pasta or PASTA_ULTRON,
                               ARQUIVO_CRIACAO),
                  encoding="utf-8") as f:
            return str((json.load(f) or {})
                       .get("tipo") or "")
    except Exception:
        return ""


def verificar_criacao_interrompida(pasta=None,
                                   versao=""):
    """Boot: marcador sobrando = interrompeu no
    meio. Registra erro pra Muse (sem valor),
    apaga pendente nao-ativa, devolve aviso."""
    tipo = criacao_pendente(pasta)
    if not tipo:
        return ""
    limpar_criacao(pasta)
    if tipo == "frase" and not tem_frase_recuperacao(pasta):
        try:
            os.remove(_caminho_recuperacao(pasta))
        except Exception:
            pass
    rotulo = ("frase de recuperacao" if tipo == "frase"
              else "senha pessoal do cofre")
    msg = ("Interrompi a criacao da %s no meio "
           "(atualizacao/reinicio), MUSE — nada "
           "foi salvo, gerar de novo na tela do PC."
           % rotulo)
    try:
        import avisos_muse as _am
        _am.enfileirar("erro", msg, versao, 1, pasta)
    except Exception:
        pass
    return ("Interrompi a criacao da %s no meio, "
            "Senhor — nada foi salvo. Gera de novo "
            "quando quiser; avisei a Muse." % rotulo)


def divergencia_frase(digitada, esperada):
    """Posicao divergente SEM expor palavra.
    Espaco extra/final, caixa e acento nao
    reprovam (normalizacao justa)."""
    d = _normalizar_frase(digitada).split()
    e = _normalizar_frase(esperada).split()
    if d == e:
        return ""
    if len(d) != len(e):
        return ("contei %d palavra(s), Senhor — "
                "sao %d. Confere os espacos e "
                "tenta de novo." % (len(d), len(e)))
    for i, (a, b) in enumerate(zip(d, e), 1):
        if a != b:
            return ("a palavra %d nao conferiu, "
                    "Senhor. Olha o papel e tenta "
                    "de novo — nada apagado." % i)
    return "nao conferiu, Senhor."


def cancelar_frase_pendente(pasta=None):
    limpar_criacao(pasta)
    if facial_ok:
        # Regra dele 22/12: facial certeza alta e a
        # senha mais forte, substitui frase+senha.
        pass
    elif not tem_frase_recuperacao(pasta):
        try:
            os.remove(_caminho_recuperacao(pasta))
        except Exception:
            pass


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
    marcar_criacao("frase", pasta)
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
        # v7.36.6: erro nao apaga a pendente — ele
        # pode ter escorregado num espaco; tenta
        # de novo vendo o que digita.
        return False, ("Nao conferiu, Senhor. "
                       "Nada apagado: tenta de novo "
                       "vendo o campo, ou cancela "
                       "pra gerar outra.")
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
    limpar_criacao(pasta)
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
                "na tela do PC, Senhor "
                "— abro o campo mascarado aqui. "
                "Depois: minha permissao + ela, e "
                "mostro uma vez so.")
    return ("Ritual do cofre, Senhor: confirmo "
            "minha permissao na tela do PC, tu "
            "poe a senha pessoal no "
            "campo mascarado, e mostro uma vez "
            "so, temporario. Nunca no chat.")


def confirmar_permissao():
    """So a tela local do PC chama isto."""
    if time.time() - _pendente["quando"] > PENDENTE_S:
        return False
    _pendente["permissao"] = True
    return True


def revelar(senha_pessoal, pasta=None,
            frase_recuperacao=None, facial_ok=False):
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
    if facial_ok:
        # Regra dele 22/12: facial certeza alta e a
        # senha mais forte, substitui frase+senha.
        pass
    elif not tem_frase_recuperacao(pasta):
        _pendente.update(nome="", permissao=False)
        return None, ("Sem as 12 frases nada sai "
                      "do cofre, Senhor — nem pra "
                      "ti. Cria a frase na tela do "
                      "PC em casa e anota no papel.")
    elif not verificar_frase(frase_recuperacao or "",
                             pasta):
        _pendente.update(nome="", permissao=False)
        return None, ("Faltam as 12 palavras do "
                      "papel, Senhor. Nada mostrado.")
    elif not verificar_senha_pessoal(senha_pessoal, pasta):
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
    # v7.36.8: senha do PC / senha pessoal sao
    # comando local conhecido, nunca cerebro.
    if re.search(r"\bsenha\b", t) and re.search(
            r"\b(pc|computador|sistema)\b", t) and (
            "cofre" in t or re.search(
                r"\b(guarda|guardar|salva|salvar|"
                r"poe|por|coloca|colocar)\b", t)):
        if re.search(r"\b(nao|nunca|nem)\b", t):
            return {"tipo": "cofre_negado"}
        return {"tipo": "cofre_senha_pc"}
    if re.search(r"\bsenha pessoal\b", t) and (
            "cofre" in t or re.search(
                r"\b(cria|criar|define|definir|"
                r"guarda|guardar)\b", t)):
        if re.search(r"\b(nao|nunca|nem)\b", t):
            return {"tipo": "cofre_negado"}
        return {"tipo": "cofre_senha_pessoal"}
    if re.search(r"\bfacial\b|desbloqueia.*rosto|"
                 r"destrava.*rosto", t):
        if re.search(r"\b(nao|nunca|nem)\b", t):
            return {"tipo": "cofre_negado"}
        return {"tipo": "cofre_facial"}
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
    if tipo == "cofre_negado":
        return ("Beleza, Senhor. Nao mexo no cofre "
                "agora.")
    if tipo in ("cofre_senha_pc",
                "cofre_senha_pessoal"):
        # Sem texto preliminar: a janelinha abre
        # primeiro e a confirmacao vem depois, so
        # quando guardar/criar de verdade. Texto
        # daqui chegava depois da confirmacao.
        return ""
    if tipo == "cofre_guardar":
        return ("Cola o segredo aqui na Conversa "
                "do PC, Senhor, que eu guardo "
                "cifrado no meu cofre e mascara "
                "na hora. Nunca pelo Telegram/sala.")
    if tipo == "cofre_facial":
        # Sem texto preliminar (v7.36.25): chegava
        # DEPOIS do resultado na tela dele.
        return ""
    if tipo == "cofre_ritual":
        return pedir(pedido.get("nome"), pasta)
    return ""
