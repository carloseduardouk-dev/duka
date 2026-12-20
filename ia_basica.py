# ia_basica.py — Ultron v7.19.8
# Ordem do Senhor (18/12 07:27): virar uma IA basica
# pra melhorar a eficiencia. Tres pecas, tudo local:
# 1) IA local leve: classifica intencao/complexidade e
#    escolhe a rota (ferramenta local, modelo leve ja
#    instalado, modelo maior de fundo ou nuvem) sem
#    baixar nada e sem mandar sensivel pra fora.
# 2) Aprende com o uso: sucesso/falha por assinatura do
#    pedido viram licao; caminho que falhou nao e o
#    primeiro da proxima vez, caminho que funcionou e.
# 3) Pensa antes de agir: plano -> acao -> verificar
#    -> corrigir com alternativa -> guardar licao.
# Freio continua SO sistema e segredos (autonomia.py).
# Estado fora do zip; segredo nunca entra na licao.
import hashlib
import json
import os
import re
import threading
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "ia_basica_estado.json"
MAX_LICOES = 160
_LOCK = threading.Lock()

_SENSIVEL = re.compile(
    r"\b(senha|token|chave|key|cookie|codigo de "
    r"verificacao|segredo|cpf|cartao|banco|saldo|"
    r"extrato|pix)\b")
_FERRAMENTA = re.compile(
    r"\b(liga|desliga|abre|fecha|mostra|coloca|tira|"
    r"reinicia|atualiza|instala|baixa|manda|envia|"
    r"lembra|esquece|procura|busca|testa|confere|"
    r"verifica|arruma|conserta|limpa|cuida)\b")
_PERGUNTA = re.compile(
    r"^(o que|quem|quando|onde|como|por ?que|qual|"
    r"quais|quanto|quantos|tem|ta|esta|voce sabe)\b|\?$")
_DIFICIL = re.compile(
    r"\b(explica|analisa|compara|resume|escreve|cria|"
    r"planeja|pesquisa|investiga|programa|codigo|"
    r"prova|relatorio|estrategia|diagnostico)\b")


def _normalizar(texto):
    bruto = unicodedata.normalize("NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    return re.sub(r"^(ei |oi )?(ultron)[ ,]+", "", t)


def _assinatura(texto):
    """Assinatura estavel sem guardar o pedido cru:
    palavras de acao/alvo principais, sem numeros."""
    t = _normalizar(texto)
    t = re.sub(r"\d+", "#", t)
    palavras = [p for p in re.findall(r"[a-z#]{3,}", t)
                if p not in ("senhor", "para", "pra",
                             "com", "sem", "que", "uma",
                             "isso", "aqui", "agora")]
    base = " ".join(palavras[:8]) or t[:60]
    return hashlib.sha256(base.encode()).hexdigest()[:16], base


def classificar(texto):
    """Intencao + complexidade + sensivel, so local."""
    t = _normalizar(texto)
    sensivel = bool(_SENSIVEL.search(t))
    if _FERRAMENTA.search(t):
        intencao = "acao"
    elif _PERGUNTA.search(t):
        intencao = "pergunta"
    else:
        intencao = "conversa"
    pontos = len(t.split())
    if _DIFICIL.search(t):
        pontos += 12
    if intencao == "acao":
        pontos += 4
    complexidade = ("simples" if pontos <= 10 else
                    "media" if pontos <= 24 else "dificil")
    return {"intencao": intencao,
            "complexidade": complexidade,
            "sensivel": sensivel}


def _caminho(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("ativa", False)
            dados.setdefault("licoes", {})
            dados.setdefault("total", 0)
            dados.setdefault("acertos", 0)
            return dados
    except Exception:
        pass
    return {"ativa": False, "licoes": {}, "total": 0,
            "acertos": 0}


def _salvar(estado, pasta_dados=None):
    licoes = estado.get("licoes") or {}
    if len(licoes) > MAX_LICOES:
        ordenadas = sorted(
            licoes.items(),
            key=lambda kv: kv[1].get("ultimo", ""))
        estado["licoes"] = dict(ordenadas[-MAX_LICOES:])
    caminho = _caminho(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def ativar(pasta_dados=None):
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        estado["ativa"] = True
        _salvar(estado, pasta_dados)
    return texto_status(pasta_dados=pasta_dados)


def registrar_resultado(texto, caminho, ok,
                        pasta_dados=None):
    """Aprende com o uso. Segredo nunca vira licao."""
    classe = classificar(texto)
    if classe["sensivel"]:
        return None
    assinatura, base = _assinatura(texto)
    caminho = str(caminho or "local")[:40]
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        estado["ativa"] = True
        estado["total"] = int(estado.get("total") or 0) + 1
        if ok:
            estado["acertos"] = int(
                estado.get("acertos") or 0) + 1
        licao = estado["licoes"].setdefault(assinatura, {
            "base": base, "caminhos": {}, "ultimo": ""})
        dados = licao["caminhos"].setdefault(
            caminho, {"ok": 0, "falha": 0})
        dados["ok" if ok else "falha"] += 1
        licao["ultimo"] = datetime.now().strftime(
            "%Y-%m-%d %H:%M")
        _salvar(estado, pasta_dados)
        try:
            import resultados_muse as _rm
            _rm.registrar("acerto" if ok else "erro",
                          "ia basica: "+caminho, base,
                          pasta=pasta_dados)
        except Exception:
            pass
        return licao


def caminho_aprendido(texto, pasta_dados=None):
    """Melhor caminho conhecido ou None. Falha repetida
    sem sucesso nao volta como primeira escolha."""
    if classificar(texto)["sensivel"]:
        return None
    assinatura, _base = _assinatura(texto)
    licao = (carregar_estado(pasta_dados).get("licoes")
             or {}).get(assinatura)
    if not licao:
        return None
    melhor, nota = None, 0
    for caminho, dados in (licao.get("caminhos")
                           or {}).items():
        valor = int(dados.get("ok") or 0) * 2 - int(
            dados.get("falha") or 0)
        if valor > nota:
            melhor, nota = caminho, valor
    return melhor


def escolher_rota(texto, instalados=None, ram_mb=None,
                  pressa=False, pasta_dados=None):
    """Rota eficiente: ferramenta local pra acao, leve
    pra simples/conversa, maior/nuvem so pro dificil.
    Sensivel nunca sai do PC. Nada baixa aqui."""
    classe = classificar(texto)
    aprendido = caminho_aprendido(texto, pasta_dados)
    if classe["sensivel"]:
        rota, motivo = "local", "sensível fica no PC"
    elif classe["intencao"] == "acao":
        rota, motivo = "ferramenta", "ação é ferramenta local"
    elif classe["complexidade"] == "simples":
        rota, motivo = "leve", "simples no leve, rápido"
    elif classe["complexidade"] == "media":
        rota, motivo = "leve", "médio tenta o leve antes"
    else:
        rota, motivo = "forte", "difícil pede cérebro forte"
    modelo = ""
    try:
        import cerebro_local as _cl
        if rota == "leve":
            modelo, _m = _cl.escolher_leve_instalado(
                instalados)
        elif rota in ("local", "forte"):
            escolha = _cl.escolher_automatico(
                instalados, ram_mb=ram_mb, pressa=pressa)
            modelo = escolha.get("modelo") or ""
            if rota == "forte" and not escolha.get(
                    "disponivel"):
                rota = "nuvem"
                motivo = ("difícil sem modelo local "
                          "baixado: nuvem, sem baixar nada")
    except Exception:
        pass
    return {"rota": rota, "modelo": modelo,
            "motivo": motivo, "aprendido": aprendido,
            **classe}


def planejar(texto, instalados=None, ram_mb=None,
             pasta_dados=None):
    rota = escolher_rota(texto, instalados, ram_mb,
                         pasta_dados=pasta_dados)
    passos = ["entender o pedido",
              "usar a rota %s (%s)" % (rota["rota"],
                                       rota["motivo"]),
              "agir uma vez, sem repetir à toa",
              "verificar o resultado de verdade",
              "se falhar, corrigir com alternativa",
              "guardar a lição do que funcionou"]
    if rota.get("aprendido"):
        passos.insert(1, "começar pelo caminho que já "
                         "funcionou: %s" % rota["aprendido"])
    return {"rota": rota, "passos": passos}


def pensar_agir_verificar(objetivo, executar,
                          verificar=None,
                          alternativas=None,
                          pasta_dados=None,
                          max_tentativas=3):
    """Loop basico de IA: plano, acao, verificacao,
    correcao e aprendizado. executar(caminho, objetivo)
    ou executar(objetivo). Freio sistema/segredos para
    antes; resto segue e registra no Diario."""
    objetivo = str(objetivo or "").strip()
    plano = planejar(objetivo, pasta_dados=pasta_dados)
    try:
        import autonomia as _aut
        nome_freio = _aut.freio(objetivo)
    except Exception:
        _aut, nome_freio = None, None
    if nome_freio:
        return {"ok": False, "freio": nome_freio,
                "tentativas": 0, "plano": plano,
                "texto": ("Aqui eu paro, Senhor: freio de "
                          "%s. Não mexi em nada."
                          % nome_freio)}
    caminhos = []
    if plano["rota"].get("aprendido"):
        caminhos.append(plano["rota"]["aprendido"])
    caminhos.append(plano["rota"]["rota"])
    for alt in alternativas or []:
        if alt not in caminhos:
            caminhos.append(alt)
    if "ferramenta" not in caminhos:
        caminhos.append("ferramenta")
    caminhos = caminhos[:max(1, max_tentativas)]
    ultimo = None
    for i, caminho in enumerate(caminhos, 1):
        try:
            try:
                ultimo = executar(caminho, objetivo)
            except TypeError:
                ultimo = executar(objetivo)
        except Exception as exc:
            ultimo = {"ok": False,
                      "texto": "tropecei: %s"
                      % type(exc).__name__}
        ok = _verificar(ultimo, verificar)
        registrar_resultado(objetivo, caminho, ok,
                            pasta_dados)
        if ok:
            if _aut:
                _aut.registrar_diario(
                    objetivo, "resolveu (IA básica)",
                    pasta_dados, tentativas=i)
            texto = _texto(ultimo) or (
                "Resolvi, Senhor — pensei, agi, conferi "
                "e guardei a lição.")
            return {"ok": True, "tentativas": i,
                    "caminho": caminho, "plano": plano,
                    "resultado": ultimo, "texto": texto}
    if _aut:
        _aut.registrar_diario(
            objetivo, "caiu tentando (IA básica)",
            pasta_dados, tentativas=len(caminhos))
    return {"ok": False, "tentativas": len(caminhos),
            "plano": plano, "resultado": ultimo,
            "texto": ("Caí tentando, Senhor — conferi, "
                      "tentei alternativa e guardei a "
                      "lição pra não repetir o mesmo "
                      "caminho primeiro.")}


def _verificar(resultado, verificar):
    if verificar is not None:
        try:
            return bool(verificar(resultado))
        except Exception:
            return False
    if isinstance(resultado, dict):
        if "ok" in resultado:
            return bool(resultado["ok"])
        texto = str(resultado.get("texto") or "")
    else:
        texto = str(resultado or "")
    t = _normalizar(texto)
    return bool(t) and not re.search(
        r"tropecei|nao consegui|nao deu|falhou|erro", t)


def _texto(resultado):
    if isinstance(resultado, dict):
        return str(resultado.get("texto") or "").strip()
    return str(resultado or "").strip()


def reconhecer(texto):
    t = _normalizar(texto)
    if not t or re.search(r"\b(nao|nunca) (vira|ativa|"
                           r"pensa)\b", t):
        return None
    if re.fullmatch(
            r"(vira|seja|ativa|liga) (uma )?ia basica|"
            r"ia basica( ligada| ativada)?", t):
        return {"tipo": "ia_basica_ativar"}
    if re.fullmatch(
            r"(como (ta|esta) (sua|a) ia basica|"
            r"status da ia basica|"
            r"o que (voce|vc) aprendeu com o uso)", t):
        return {"tipo": "ia_basica_status"}
    m = re.match(
        r"^(pensa antes de agir|pensa,? age e confere|"
        r"ia basica resolve)[: ]+(.+)$", t)
    if m:
        return {"tipo": "ia_basica_resolver",
                "objetivo": m.group(2).strip(" .")}
    return None


def texto_status(instalados=None, pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    total = int(estado.get("total") or 0)
    acertos = int(estado.get("acertos") or 0)
    taxa = ("sem uso registrado ainda" if not total else
            "%d de %d tentativas fecharam" % (acertos,
                                              total))
    modelo = ""
    try:
        import cerebro_local as _cl
        modelo, _m = _cl.escolher_leve_instalado(
            instalados)
    except Exception:
        pass
    return ("IA básica %s, Senhor: penso antes de agir, "
            "uso o leve local pro simples, ferramenta "
            "local pra ação e cérebro forte só pro "
            "difícil. Aprendo com o uso — %s, %d "
            "lição(ões) guardada(s)%s. Sensível nunca "
            "sai do PC."
            % ("ligada" if estado.get("ativa") else
               "pronta", taxa,
               len(estado.get("licoes") or {}),
               ("; leve atual %s" % modelo) if modelo
               else ""))
