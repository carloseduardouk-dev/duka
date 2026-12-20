# inventario_cerebros.py — todos os cerebros que
# o Senhor colocou, sem segredo: inventario +
# saude + escada + paralelo. Morto/descansando/
# sem chave fica FORA de voto/revisao/corrida;
# config guardada, volta com key nova/diagnostico.
import re
import unicodedata

ESCADA = ("ollama", "groq", "gemini", "nvidia",
          "openrouter", "grok")
PAPEIS = {
    "ollama": "local primeiro: simples, privado e sensível",
    "groq": "nuvem rápida pro difícil",
    "gemini": "nuvem pro difícil e revisão",
    "nvidia": "Nemotron: reserva e código",
    "openrouter": "reserva da nuvem",
    "grok": "última reserva, só crédito grátis confirmado",
}
NOMES = {
    "ollama": "Llama/Ollama (local)",
    "groq": "Groq",
    "gemini": "Gemini",
    "nvidia": "Nemotron/NVIDIA",
    "openrouter": "OpenRouter",
    "grok": "Grok (xAI, só grátis)",
}


def _norm(texto):
    base = unicodedata.normalize(
        "NFKD", str(texto or ""))
    limpo = "".join(c for c in base
                    if not unicodedata.combining(c))
    return re.sub(r"\s+", " ",
                  re.sub(r"[^a-z0-9 ]+", " ",
                         limpo.lower())).strip()


def reconhecer(texto):
    """Inventario local: nao rouba conversa comum
    nem negacao."""
    t = _norm(texto)
    if not t or re.search(
            r"\b(nao|nunca|sem)\b.{0,20}\b(cerebros?|"
            r"inventario)\b", t):
        return False
    return bool(re.search(
        r"\b(inventario|lista|quais|quantos|mostra|"
        r"mostrar|me fala|fala|diz)\b.{0,25}\b"
        r"(cerebros?|ias?|modelos?)\b"
        r"|\b(cerebros?|ias?) (que )?(voce|vc) tem\b"
        r"|\btodos os cerebros\b.{0,30}\b"
        r"(quais|lista|inventario|saude|estado)\b"
        r"|\bcomo (voce|vc) usa (os |todos os )?"
        r"cerebros\b", t))


def _estado(item):
    item = item or {}
    saude = str(item.get("saude") or "")
    estado = str(item.get("estado") or "")
    if item.get("cooldown") or saude == "descansando":
        return "descansando", False
    if saude == "vivo" or estado == "ok":
        return "vivo", True
    if estado == "trava_gratis" or saude == "trava_gratis":
        return "trava só-grátis", False
    if estado == "sem_chave" or saude == "sem_chave":
        return "sem chave", False
    if saude == "morto" or estado in (
            "erro", "parado", "sem_modelo"):
        return "morto", False
    if item.get("utilizavel"):
        return "pronto (não testado agora)", True
    return "não confirmado", False


def montar(diag):
    """Inventario completo na ordem da escada.
    diag = diagnosticar_cerebros(); chave nunca
    entra, so estado/modelo/papel."""
    diag = diag or {}
    itens = []
    for provedor in ESCADA:
        bruto = diag.get(provedor) or {}
        estado, vivo = _estado(bruto)
        itens.append({
            "provedor": provedor,
            "nome": bruto.get("nome")
            or NOMES[provedor],
            "modelo": str(bruto.get("modelo") or ""),
            "estado": estado,
            "vivo": vivo,
            "papel": PAPEIS[provedor],
            "tempo_teste": bruto.get("tempo_teste"),
        })
    return {
        "itens": itens,
        "vivos": [i["provedor"] for i in itens
                  if i["vivo"]],
        "fora": [i["provedor"] for i in itens
                 if not i["vivo"]],
        "escada": list(ESCADA),
    }


def texto(diag, senhor=True):
    inv = montar(diag)
    vocativo = ", Senhor" if senhor else ""
    linhas = ["Inventário dos cérebros%s:" % vocativo]
    for i, item in enumerate(inv["itens"], 1):
        marca = "●" if item["vivo"] else "○"
        modelo = (" · " + item["modelo"]
                  if item["modelo"] else "")
        linhas.append(
            "%d. %s %s — %s%s · %s"
            % (i, marca, item["nome"],
               item["estado"], modelo, item["papel"]))
    vivos = [NOMES[p] for p in inv["vivos"]]
    fora = [NOMES[p] for p in inv["fora"]]
    linhas.append(
        "Escada: local → nuvem rápida → nuvem → "
        "reservas. Simples/privado fica local; "
        "difícil sobe; sensível nunca sai do PC.")
    linhas.append(
        "Juntos quando ajuda: tarefa grande divide, "
        "fato vota, código/importante um escreve e "
        "os outros revisam, pressa vira corrida. "
        "Pedindo 'todos os cérebros', uso todos os "
        "vivos; sem pedir, até 3 pra não queimar cota.")
    linhas.append(
        "Vivos agora: %s. Fora por agora: %s — "
        "morto/descansando/sem chave não vota, não "
        "revisa e não corre; config fica guardada."
        % (", ".join(vivos) or "nenhum",
           ", ".join(fora) or "nenhum"))
    linhas.append(
        "O selo diz quem fez o quê e por quê; "
        "divergência sem maioria eu confesso.")
    return "\n".join(linhas)
