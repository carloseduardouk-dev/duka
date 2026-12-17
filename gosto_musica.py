# gosto_musica.py — Ultron v7.2.6
# Aprender o que ele ouve pela sessao de midia do Linux
# (playerctl/MPRIS: musica/artista/pausado, SEM gravar
# audio). Gosto por contexto/horario, perfil editavel/
# apagavel, sugerir parecida, modo estudo com o som
# dele, pausar em aula/chamada. Historico LOCAL, nunca
# pra cerebro de teste (NVIDIA/OpenRouter), desligavel
# separado dos olhos.
import json
import os
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQ_ESTADO = "gosto_musica.json"


def caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_GOSTO_MUSICA_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQ_ESTADO))


def _padrao():
    return {"ligado": True, "faixas": {},
            "artistas": {}, "contextos": {},
            "ultima": "", "pausou_em": ""}


def carregar(pasta_dados=None):
    estado = _padrao()
    try:
        with open(caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in estado:
                if chave in bruto:
                    estado[chave] = bruto[chave]
    except Exception:
        pass
    return estado


def salvar(estado, pasta_dados=None):
    try:
        caminho = caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


def periodo(agora=None):
    hora = (agora or datetime.now()).hour
    if hora < 6:
        return "madrugada"
    if hora < 12:
        return "manhã"
    if hora < 18:
        return "tarde"
    return "noite"


def definir_ligado(ligado, pasta_dados=None):
    estado = carregar(pasta_dados)
    estado["ligado"] = bool(ligado)
    salvar(estado, pasta_dados)
    return ("Aprendizado de música ligado, Senhor: "
            "anoto só música/artista/pausado do "
            "playerctl, sem gravar áudio, aqui neste PC."
            if ligado else
            "Aprendizado de música desligado, Senhor — "
            "não anoto mais o que toca. Os olhos são "
            "outra coisa e não mudaram.")


def registrar_faixa(faixa, contexto="", agora=None,
                    pasta_dados=None):
    """Anota 1 observacao de faixa tocando. Pausada ou
    aprendizado desligado: nao anota. Mesma faixa
    repetida na sequencia nao infla a contagem."""
    estado = carregar(pasta_dados)
    if not estado.get("ligado", True):
        return False
    faixa = faixa or {}
    titulo = str(faixa.get("titulo") or "").strip()
    artista = str(faixa.get("artista") or "").strip()
    status = str(faixa.get("status") or "").lower()
    if not titulo or status == "paused":
        return False
    chave = "%s — %s" % (titulo, artista) if artista \
        else titulo
    if estado.get("ultima") == chave:
        return False
    estado["ultima"] = chave
    estado["faixas"][chave] = int(
        estado["faixas"].get(chave) or 0) + 1
    if artista:
        estado["artistas"][artista] = int(
            estado["artistas"].get(artista) or 0) + 1
    ctx = contexto or periodo(agora)
    contextos = estado["contextos"].setdefault(ctx, {})
    contextos[chave] = int(contextos.get(chave) or 0) + 1
    # Historico enxuto: top 200 faixas.
    if len(estado["faixas"]) > 200:
        estado["faixas"] = dict(sorted(
            estado["faixas"].items(),
            key=lambda i: -i[1])[:200])
    salvar(estado, pasta_dados)
    return True


def deve_pausar(atividade):
    """Aula/chamada: pausar a musica e educado."""
    texto = str(atividade or "").lower()
    return any(p in texto for p in (
        "aula", "chamada", "reuniao", "reunião",
        "meet", "zoom", "teams", "videochamada"))


def perfil_texto(pasta_dados=None):
    estado = carregar(pasta_dados)
    if not estado.get("ligado", True):
        return ("Gosto musical: aprendizado desligado, "
                "Carlos. Diz 'liga o aprendizado de "
                "música' se quiser de volta.")
    faixas = estado.get("faixas") or {}
    if not faixas:
        return ("Gosto musical: ainda não anotei nada — "
                "quando tocar música no PC (playerctl/"
                "MPRIS), aprendo música/artista e "
                "contexto, sem gravar áudio. Histórico "
                "local, nunca pra cérebro de teste.")
    top_artistas = sorted(
        (estado.get("artistas") or {}).items(),
        key=lambda i: -i[1])[:3]
    top_faixas = sorted(faixas.items(),
                        key=lambda i: -i[1])[:3]
    partes = ["Gosto musical aprendido (local, "
              "apagável):"]
    if top_artistas:
        partes.append("artistas: " + ", ".join(
            "%s (%dx)" % (a, n) for a, n in top_artistas))
    partes.append("mais ouvidas: " + "; ".join(
        "%s (%dx)" % (f, n) for f, n in top_faixas))
    contextos = estado.get("contextos") or {}
    for ctx in ("estudando", "manhã", "tarde", "noite"):
        if contextos.get(ctx):
            melhor = max(contextos[ctx],
                         key=contextos[ctx].get)
            partes.append("%s: %s" % (ctx, melhor))
    return " · ".join(partes) + "."


def sugerir_parecida(contexto="", pasta_dados=None):
    estado = carregar(pasta_dados)
    contextos = estado.get("contextos") or {}
    if contexto and contextos.get(contexto):
        melhor = max(contextos[contexto],
                     key=contextos[contexto].get)
        return ("Pro seu momento de %s, Senhor, o som "
                "que você mais repete é '%s'. Quer que "
                "eu coloque? Só com seu sim."
                % (contexto, melhor))
    faixas = estado.get("faixas") or {}
    if not faixas:
        return ("Ainda não aprendi seu gosto, Senhor — "
                "toca umas músicas no PC que eu anoto "
                "artista/contexto e sugiro parecida "
                "depois, sem gravar áudio.")
    melhor = max(faixas, key=faixas.get)
    artista = melhor.split(" — ")[-1]
    return ("Pelo seu histórico local, Senhor, "
            "parecida com o que você ouve: mais de "
            "%s — sua mais repetida é '%s'. Quer que "
            "eu coloque? Só com seu sim."
            % (artista, melhor))


def som_de_estudo(pasta_dados=None):
    return sugerir_parecida("estudando", pasta_dados)


def apagar(pasta_dados=None):
    ligado = carregar(pasta_dados).get("ligado", True)
    estado = _padrao()
    estado["ligado"] = ligado
    salvar(estado, pasta_dados)
    return ("Apaguei seu histórico/gosto musical "
            "local, Senhor. Começo do zero.")


def resumo_para_cerebro(provedor, pasta_dados=None):
    """Historico NUNCA pra cerebro de teste."""
    if provedor in ("nvidia", "openrouter"):
        return ""
    return perfil_texto(pasta_dados)
