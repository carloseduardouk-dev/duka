# criacoes.py — Ultron v7.1.8
# "Faz uma pagina de...", "cria um script que...": o cerebro
# gera o conteudo, o Ultron salva em ~/Ultron-criacoes (pasta
# dele, fora da pasta do programa pra sobreviver a
# atualizacao) e SO abre/executa com o "sim" explicito dele.
# Codigo gerado nunca roda sem confirmacao — nem script, nem
# pagina com script dentro. Sem Qt aqui.
import os
import re
import unicodedata
from datetime import datetime

PASTA_CRIACOES = "Ultron-criacoes"
MAX_BYTES = 200_000


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t if not unicodedata.combining(c))


def pasta_criacoes(home=None):
    env = os.environ.get("ULTRON_CRIACOES_PASTA")
    if env and home is None:
        return env
    return os.path.join(home or os.path.expanduser("~"),
                        PASTA_CRIACOES)


def reconhecer(texto):
    """Pedido de criacao, ou None: {tipo: pagina|script|
    automacao, pedido: str}. Conservador: precisa do verbo
    de criar + o que criar; "cria uma tarefa" e do chat de
    tarefas, nao daqui."""
    original = str(texto or "").strip()
    t = _sem_acento(original).lower()
    if not t:
        return None
    if re.search(r"\b(tarefa|nota|lembrete|rotina)\b", t):
        return None
    m = re.search(
        r"\b(faz|fazer|cria|criar|monta|montar|gera|gerar|"
        r"escreve|escrever|programa|programar)\b\s+"
        r"(?:pra mim\s+|para mim\s+)?(?:uma?\s+|um\s+)?"
        r"(pagina|site|html|script|programinha|programa|"
        r"automacao|automatizacao)\b\s*(.*)$", t)
    if not m:
        return None
    coisa = m.group(2)
    resto = (m.group(3) or "").strip(" :.-")
    tipo = "pagina" if coisa in ("pagina", "site", "html") \
        else ("automacao" if coisa in ("automacao",
                                       "automatizacao")
              else "script")
    pedido = resto or original
    # Tira o "que/de/pra" inicial do pedido pra frase ficar
    # limpa ("script que renomeia fotos" -> "renomeia fotos").
    pedido_limpo = re.sub(r"^(que|de|pra|para|com)\s+", "",
                          pedido).strip()
    return {"tipo": tipo, "pedido": pedido_limpo or pedido,
            "original": original}


def extensao(tipo, pedido=""):
    if tipo == "pagina":
        return ".html"
    t = _sem_acento(pedido).lower()
    if "bash" in t or "shell" in t:
        return ".sh"
    return ".py"


def nome_arquivo(tipo, pedido, agora=None):
    agora = agora or datetime.now()
    base = _sem_acento(pedido).lower()
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")[:40] \
        or tipo
    return "%s-%s%s" % (base, agora.strftime("%Y%m%d-%H%M%S"),
                        extensao(tipo, pedido))


def prompt_geracao(tipo, pedido):
    """Prompt pro cerebro: so o arquivo, sem explicacao em
    volta, em portugues, sem segredo nem comando destrutivo.
    O que voltar ainda passa por extrair_codigo + confirmacao
    antes de qualquer execucao."""
    if tipo == "pagina":
        formato = ("um unico arquivo HTML completo (CSS e "
                   "JavaScript dentro dele, sem biblioteca "
                   "externa), bonito e simples, em portugues "
                   "brasileiro")
    elif tipo == "automacao":
        formato = ("um unico script Python 3 seguro, com "
                   "comentarios em portugues, que NUNCA apaga "
                   "arquivo do sistema, nunca desliga o PC e "
                   "pede confirmacao antes de mexer em "
                   "arquivo do usuario")
    else:
        formato = ("um unico script Python 3 (ou bash, se o "
                   "pedido for de terminal), com comentarios "
                   "em portugues e sem comando destrutivo")
    return ("Gere %s para este pedido do Carlos: %s\n"
            "Responda SO com o codigo do arquivo, sem "
            "explicacao antes ou depois, sem cercas de "
            "markdown. Nada de senha, chave ou dado pessoal "
            "inventado dentro do codigo."
            % (formato, pedido))


def extrair_codigo(resposta):
    """Tira cerca de markdown se o cerebro teimar; devolve
    '' se nao sobrar codigo de verdade."""
    texto = str(resposta or "").strip()
    m = re.search(r"```(?:\w+)?\s*\n(.*?)```", texto, re.DOTALL)
    if m:
        texto = m.group(1).strip()
    if len(texto) < 20:
        return ""
    # Recusa/explicacao do cerebro nao vira arquivo: precisa
    # ter cara de codigo de verdade.
    marcadores = ("<html", "<!doctype", "def ", "import ",
                  "print(", "#!/", "function ", "const ",
                  "var ", "class ", "for ", "while ",
                  "echo ", "<div", "<body", "return ")
    baixo = texto.lower()
    if not any(m in baixo for m in marcadores):
        return ""
    return texto[:MAX_BYTES]


def salvar(tipo, pedido, codigo, home=None, agora=None):
    """Salva na pasta de criacoes e devolve o caminho.
    Nome com data/hora: nunca sobrescreve criacao antiga."""
    pasta = pasta_criacoes(home)
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, nome_arquivo(tipo, pedido,
                                               agora))
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(codigo.rstrip() + "\n")
    return caminho


def texto_pronto(tipo, pedido, caminho):
    nome = os.path.basename(caminho)
    if tipo == "pagina":
        acao = "abro ela no navegador"
    else:
        acao = "executo ele aqui"
    return ("Pronto, Carlos: criei %s em ~/Ultron-criacoes/"
            "%s. Nao abri nem executei nada ainda — codigo "
            "gerado so roda com seu sim. Quer que eu %s "
            "agora? Responde 'sim' que eu faço, ou 'nao' que "
            "fica guardado pra voce olhar antes."
            % ("a página" if tipo == "pagina" else "o script",
               nome, acao))


def comando_abrir(caminho):
    """Comando pra abrir/executar DEPOIS do sim. Pagina abre
    no navegador; .py roda com python3; .sh com bash. Lista
    de argumentos, nunca shell com texto do pedido."""
    caminho = str(caminho)
    if caminho.endswith(".html"):
        return ["xdg-open", caminho]
    if caminho.endswith(".sh"):
        return ["bash", caminho]
    return ["python3", caminho]
