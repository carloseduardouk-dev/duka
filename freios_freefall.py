# freios_freefall.py — DUKA v7.36.43
# Padrao Freefall (ordem do Senhor 24/12): clique
# so com sim, risco classificado antes (enviar/
# apagar/pagar/senha), parada de emergencia de
# verdade e MCP local SO LEITURA (stdio, sem
# pacote externo, sem rede, sem segredo).
# Senha nunca e digitada; pagar nunca executa.
import json
import os
import re
import subprocess
import sys
import time
import unicodedata

PASTA = os.path.dirname(os.path.abspath(__file__))
PENDENTE = os.path.join(PASTA, "clique_pendente.json")


def _norm(t):
    t = unicodedata.normalize("NFKD", str(t or ""))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(t.lower().split()).strip(" .!?")


def classificar_risco(texto):
    """Devolve (nivel, motivo). nivel: livre |
    confirmar | nunca. Puro, sem executar nada."""
    t = _norm(texto)
    if re.search(r"\b(senha|password|token|chave|"
                 r"codigo de verificacao)\b", t) and \
            re.search(r"\b(digita|escreve|cola|poe|"
                      r"coloca|usa|manda|envia)\b", t):
        return ("nunca",
                "senha/segredo quem digita e o "
                "Senhor, na tela local")
    if re.search(r"\b(paga|pagar|pagamento|pix|"
                 r"boleto|compra|comprar)\b", t):
        return ("confirmar",
                "dinheiro so com sim explicito do "
                "Senhor e ele confirma no banco")
    if re.search(r"\b(apaga|apagar|deleta|deletar|"
                 r"exclui|excluir|remove|remover)\b", t):
        return ("confirmar",
                "apagar so com sim; arquivo do "
                "Senhor vai pra quarentena 30 dias")
    if re.search(r"\b(manda|envia|enviar|responde|"
                 r"posta|publica)\b", t) and \
            re.search(r"\b(whatsapp|telegram|email|"
                      r"e-mail|instagram|mensagem|"
                      r"foto|arquivo)\b", t):
        return ("confirmar",
                "enviar so depois do 'posso "
                "mandar?' com texto exato")
    return ("livre", "")


_PARADAS = ("para tudo agora", "para tudo",
            "parada de emergencia",
            "para de emergencia", "emergencia para",
            "para, duka, para", "para duka para",
            "congela tudo", "stop tudo")


def eh_parada_emergencia(texto):
    return _norm(texto) in _PARADAS


def parada_emergencia(pausar=None, cancelar=None):
    """Pausa autonomia + cancela pendencia de
    envio/clique. Olhos NAO fecham (regra dele:
    so 'dorme' fecha). Devolve texto honesto."""
    feitos = []
    try:
        if pausar is None:
            import modo_vivo as _mv
            pausar = _mv.obter_modo_vivo().pausar
        pausar()
        feitos.append("autonomia pausada")
    except Exception:
        feitos.append("autonomia nao confirmou pausa")
    try:
        if os.path.exists(PENDENTE):
            os.remove(PENDENTE)
            feitos.append("clique pendente cancelado")
    except Exception:
        pass
    if cancelar is not None:
        try:
            cancelar()
            feitos.append("pendencias canceladas")
        except Exception:
            pass
    return ("Parada de emergencia, Senhor: "
            + "; ".join(feitos)
            + ". Olhos seguem abertos; 'volta a "
              "mexer' retoma.")


_CLIQUE_RE = re.compile(
    r"^clica(?:r)? (?:em |no ponto |na posicao )?"
    r"(\d{1,5})[ ,x]+(\d{1,5})$")


def reconhecer_clique(texto):
    m = _CLIQUE_RE.match(_norm(texto))
    if not m:
        return None
    x, y = int(m.group(1)), int(m.group(2))
    if x > 10000 or y > 10000:
        return None
    return (x, y)


def preparar_clique(x, y, agora=None):
    with open(PENDENTE, "w", encoding="utf-8") as f:
        json.dump({"x": x, "y": y,
                   "quando": agora or time.time()}, f)
    return ("Clique em %d,%d pronto, Senhor — "
            "digo 'sim clica' em ate 60s que eu "
            "clico; sem sim, nao mexo no mouse."
            % (x, y))


def executar_clique_confirmado(texto, runner=None,
                               agora=None):
    if _norm(texto) not in ("sim clica",
                            "sim, clica",
                            "confirma clique"):
        return None
    try:
        with open(PENDENTE, encoding="utf-8") as f:
            p = json.load(f)
    except Exception:
        return ("Nenhum clique esperando sim, "
                "Senhor — nada cliquei.")
    try:
        os.remove(PENDENTE)
    except Exception:
        pass
    if (agora or time.time()) - float(
            p.get("quando") or 0) > 60:
        return ("Clique venceu (60s), Senhor — "
                "pede de novo que eu preparo.")
    cmd = ["xdotool", "mousemove", str(int(p["x"])),
           str(int(p["y"])), "click", "1"]
    try:
        if runner is not None:
            runner(cmd)
        else:
            subprocess.run(cmd, timeout=5,
                           check=True,
                           capture_output=True)
    except Exception as e:
        return ("Nao consegui clicar, Senhor "
                "(%s) — confesso, nao fingi."
                % type(e).__name__)
    return "Cliquei em %d,%d, Senhor." % (p["x"], p["y"])


# ---- MCP local so leitura (stdio JSON-RPC) ----
_FERRAMENTAS = [
    {"name": "duka_risco",
     "description": "Classifica risco de um pedido "
                    "(livre/confirmar/nunca). "
                    "Nao executa nada.",
     "inputSchema": {"type": "object",
                     "properties": {"texto":
                                    {"type": "string"}},
                     "required": ["texto"]}},
    {"name": "duka_versao",
     "description": "Versao do DUKA lida do "
                    "LEIA-ME local.",
     "inputSchema": {"type": "object",
                     "properties": {}}},
]


def _versao():
    try:
        with open(os.path.join(PASTA, "LEIA-ME.md"),
                  encoding="utf-8") as f:
            return f.readline().strip().lstrip("# ")
    except Exception:
        return "desconhecida"


def mcp_responder(pedido):
    """Um pedido JSON-RPC -> resposta ou None.
    So leitura; metodo fora da lista = erro."""
    metodo = (pedido or {}).get("method", "")
    pid = (pedido or {}).get("id")
    if metodo == "initialize":
        resultado = {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "duka",
                           "version": _versao()}}
    elif metodo == "tools/list":
        resultado = {"tools": _FERRAMENTAS}
    elif metodo == "tools/call":
        params = pedido.get("params") or {}
        nome = params.get("name")
        args = params.get("arguments") or {}
        if nome == "duka_risco":
            nivel, motivo = classificar_risco(
                args.get("texto", ""))
            texto = nivel + (": " + motivo
                             if motivo else "")
        elif nome == "duka_versao":
            texto = _versao()
        else:
            return {"jsonrpc": "2.0", "id": pid,
                    "error": {"code": -32602,
                              "message":
                              "ferramenta fora do "
                              "catalogo so-leitura"}}
        resultado = {"content": [{"type": "text",
                                  "text": texto}]}
    elif metodo.startswith("notifications/"):
        return None
    else:
        return {"jsonrpc": "2.0", "id": pid,
                "error": {"code": -32601,
                          "message": "metodo nao "
                                     "suportado"}}
    return {"jsonrpc": "2.0", "id": pid,
            "result": resultado}


def mcp_stdio(entrada=None, saida=None):
    entrada = entrada or sys.stdin
    saida = saida or sys.stdout
    for linha in entrada:
        linha = linha.strip()
        if not linha:
            continue
        try:
            pedido = json.loads(linha)
        except Exception:
            continue
        resp = mcp_responder(pedido)
        if resp is not None:
            saida.write(json.dumps(resp) + "\n")
            saida.flush()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "mcp":
        mcp_stdio()
