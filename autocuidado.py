# autocuidado.py — Ultron v7.18.5
# Ordem do Senhor (18/12 05:15): o que ele mesmo pode
# fazer, ensinar pra ele mesmo fazer. Tres frentes:
# 1) Se consertar: diagnostica, tenta reparo SEGURO do
#    catalogo fechado sem pedir sim (regra dele de
#    17/12), confere e so conta resumo. Nao achou conserto
#    seguro: manda pra Muse pela fila de erros e confessa.
# 2) Se cuidar: limpeza so do catalogo regeneravel
#    (otimizar_pc), backup do proprio codigo com manifesto
#    conferido e saude medida (saude_pc). NUNCA apaga
#    arquivo do Senhor, nunca lixeira, nunca sudo/sistema.
# 3) Aprender sozinho: a sede diaria ja existe
#    (sabedoria.py); aqui entra o relatorio curto do que
#    aprendeu, com fonte e lacuna honesta.
# Estado fora do zip (sobrevive a atualizacao). Sem Qt.
import json
import os
import re
import shutil
import threading
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "autocuidado_estado.json"
MAX_HISTORICO = 60
_LOCK = threading.Lock()


def _normalizar(texto):
    bruto = unicodedata.normalize("NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)


def reconhecer(texto):
    """Comandos de autocuidado ou None. Negacao nao executa;
    conversa comum nao e roubada."""
    t = _normalizar(texto)
    if not t or len(t) > 80:
        return None
    if re.search(r"\b(nao|nunca|para de|deixa de)\b", t):
        return None
    if re.fullmatch(
            r"(relatorio (do|de) ((que )?(voce |vc )?"
            r"aprendeu|aprendizado)( hoje)?|"
            r"o que (voce|vc) aprendeu "
            r"hoje|resumo do (seu )?aprendizado( de hoje)?)",
            t):
        return {"tipo": "relatorio_aprendizado"}
    if re.fullmatch(
            r"((tenta|pode|vai) )?se (conserta|consertar|"
            r"repara|reparar)( sozinho| agora)?|"
            r"conserta (voce|vc)( mesmo)?|autorreparo|"
            r"auto reparo agora", t):
        return {"tipo": "se_consertar"}
    if re.fullmatch(
            r"(se cuida|cuida de (voce|vc)( mesmo)?|"
            r"faz (o )?autocuidado|autocuidado( agora)?|"
            r"se cuida agora|cuida do pc sozinho)", t):
        return {"tipo": "autocuidado"}
    return None


def _caminho_estado(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("ultimo_cuidado", "")
            dados.setdefault("historico", [])
            return dados
    except Exception:
        pass
    return {"ultimo_cuidado": "", "historico": []}


def _salvar_estado(estado, pasta_dados=None):
    estado["historico"] = (estado.get("historico")
                           or [])[-MAX_HISTORICO:]
    caminho = _caminho_estado(pasta_dados)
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


def deve_cuidar_hoje(agora=None, pasta_dados=None):
    agora = agora or datetime.now()
    return carregar_estado(pasta_dados).get(
        "ultimo_cuidado") != agora.strftime("%Y-%m-%d")


# ------------------------------------------------ se consertar --
def diagnosticar(pasta=None):
    """Leitura apenas: compila os .py dele em memoria (sem
    __pycache__), confere JSON de estado e a fila da Muse.
    Devolve problemas sanitizados, sem segredo."""
    pasta = pasta or PASTA_ULTRON
    problemas = []
    arquivos = 0
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return {"problemas": ["não consegui ler minha "
                              "própria pasta"],
                "arquivos": 0}
    for nome in nomes:
        caminho = os.path.join(pasta, nome)
        if nome.endswith(".py") and os.path.isfile(caminho) \
                and not os.path.islink(caminho):
            arquivos += 1
            try:
                with open(caminho, encoding="utf-8",
                          errors="replace") as f:
                    compile(f.read(), nome, "exec")
            except SyntaxError as exc:
                problemas.append(
                    "%s não compila (linha %s)"
                    % (nome, exc.lineno or "?"))
            except Exception:
                problemas.append("%s não deu pra ler" % nome)
        elif nome.endswith(".json") and os.path.isfile(caminho) \
                and nome != "google_config.exemplo.json":
            try:
                with open(caminho, encoding="utf-8") as f:
                    json.load(f)
            except Exception:
                problemas.append("%s está ilegível" % nome)
    return {"problemas": problemas[:12], "arquivos": arquivos}


def _reparos_seguros(pasta, agora_ts):
    """Catalogo fechado, sem sim e sem apagar coisa do
    Senhor: so temporario MEU velho (.tmp de estado, mais
    de 1h) e pastas minhas que sumiram. Devolve feitos."""
    feitos = []
    for sub in ("backups-atualizacao",):
        alvo = os.path.join(pasta, sub)
        if not os.path.isdir(alvo):
            try:
                os.makedirs(alvo, exist_ok=True)
                feitos.append("recriei minha pasta %s" % sub)
            except Exception:
                pass
    try:
        for nome in os.listdir(pasta):
            if not nome.endswith(".tmp"):
                continue
            caminho = os.path.join(pasta, nome)
            try:
                if os.path.isfile(caminho) \
                        and not os.path.islink(caminho) \
                        and agora_ts - os.path.getmtime(
                            caminho) > 3600:
                    os.remove(caminho)
                    feitos.append(
                        "tirei temporário meu velho (%s)"
                        % nome)
            except Exception:
                pass
    except Exception:
        pass
    return feitos


def se_consertar(pasta=None, pasta_dados=None, agora=None,
                 enfileirar=None):
    """Diagnostica -> repara o seguro -> confere de novo.
    Sobrou problema: fila sanitizada pra Muse, resumo
    curto pro Senhor, sem erro cru."""
    agora = agora or datetime.now()
    pasta = pasta or PASTA_ULTRON
    antes = diagnosticar(pasta)
    feitos = _reparos_seguros(pasta, agora.timestamp())
    depois = diagnosticar(pasta)
    problemas = depois["problemas"]
    enfileirado = False
    if problemas:
        try:
            if enfileirar is None:
                import erros_muse
                enfileirar = erros_muse.enfileirar
            registro = enfileirar(
                "autorreparo: problema sem conserto seguro",
                "; ".join(problemas),
                detalhes=["arquivos conferidos: %d"
                          % depois["arquivos"]],
                pasta=pasta_dados or pasta, agora=agora)
            enfileirado = bool(registro)
        except Exception:
            enfileirado = False
    if not problemas and not feitos:
        texto = ("Me conferi todinho, Senhor: %d arquivos "
                 "compilando, estados legíveis, nada pra "
                 "consertar. Tô inteiro."
                 % depois["arquivos"])
    elif not problemas:
        texto = ("Me consertei sozinho, Senhor: %s. "
                 "Conferi de novo e tá tudo compilando."
                 % "; ".join(feitos))
    else:
        texto = ("Achei %d problema(s) que não têm conserto "
                 "seguro meu, Senhor — não forcei nada%s. "
                 "Mandei pra Muse direto e te conto quando "
                 "fechar."
                 % (len(problemas),
                    (" (o seguro eu já fiz: %s)"
                     % "; ".join(feitos)) if feitos else ""))
    return {"ok": not problemas, "texto": texto,
            "feitos": feitos, "problemas": problemas,
            "enfileirado": enfileirado,
            "arquivos": depois["arquivos"],
            "problemas_antes": antes["problemas"]}


# --------------------------------------------------- se cuidar --
def _backup_codigo(pasta, fazer=None, limpar=None):
    """Backup do proprio codigo pelo caminho de sempre,
    com manifesto conferido. Mantem so o anterior
    (regra do Senhor), nunca arquivo dele."""
    if fazer is None:
        import atualizador
        fazer = atualizador.fazer_backup
        limpar = atualizador.limpar_backups_antigos
    destino = fazer(pasta)
    manifesto = os.path.join(destino, "manifesto.json")
    if not os.path.isfile(manifesto):
        raise RuntimeError("backup sem manifesto")
    with open(manifesto, encoding="utf-8") as f:
        dados = json.load(f)
    arquivos = dados.get("arquivos") or dados.get("files") \
        or []
    if limpar is not None:
        limpar(pasta)
    return {"destino": destino,
            "arquivos": len(arquivos) if isinstance(
                arquivos, (list, dict)) else 0}


def relatorio_aprendizado(pasta_dados=None, agora=None):
    """Resumo curto do estudo mais recente: assunto, o que
    aprendeu, fonte e o que ainda nao sabe. Honesto se
    ainda nao estudou hoje."""
    agora = agora or datetime.now()
    try:
        import sabedoria
        estado = sabedoria.carregar_estado(pasta_dados)
    except Exception:
        estado = {"historico": [], "pendentes": []}
    historico = [h for h in estado.get("historico") or []
                 if isinstance(h, dict)]
    if not historico:
        return ("Ainda não estudei nada registrado, Senhor "
                "— diz 'aprende algo novo agora' que eu "
                "mato a sede e te conto.")
    ultimo = historico[-1]
    hoje = ultimo.get("data") == agora.strftime("%Y-%m-%d")
    abertura = ("Relatório do meu aprendizado de hoje, "
                "Senhor:" if hoje else
                "Hoje ainda não estudei, Senhor — o último "
                "foi em %s:" % (ultimo.get("data") or "?"))
    def _limpo(v):
        s = str(v or "")
        s = re.sub(r"https?://\S+", "", s)
        s = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}"
                   r"(?::\d+)?\b", "", s)
        s = re.sub(r"\b(?:wlp|wlan|eth|enp|eno|wlx)"
                   r"[\w]*\b", "", s)
        return re.sub(r"\s{2,}", " ", s).strip(" ,;")
    linhas = [abertura,
              "• Assunto: %s" % (_limpo(
                  ultimo.get("assunto")) or "?"),
              "• Aprendi: %s" % _limpo(
                  ultimo.get("resumo"))]
    if ultimo.get("ligacao"):
        linhas.append("• Pra sua vida: %s"
                      % _limpo(ultimo["ligacao"]))
    if ultimo.get("fonte"):
        linhas.append("• Fonte: %s" % _limpo(ultimo["fonte"]))
    if ultimo.get("lacuna"):
        linhas.append("• Ainda não sei: %s"
                      % _limpo(ultimo["lacuna"]))
    # Regra velha esperando nao polui o relatorio:
    # so pendente de ate 7 dias (sem data = velha).
    from datetime import timedelta as _td
    _limite = (agora - _td(days=7)).strftime("%Y-%m-%d")
    pendentes = [p for p in estado.get("pendentes") or []
                 if isinstance(p, dict)
                 and p.get("status") == "pendente"
                 and str(p.get("data") or "") >= _limite]
    if pendentes:
        linhas.append(
            "• Regra esperando a Muse aprovar: %s "
            "(não vale ainda)" % pendentes[-1].get("id", ""))
    return "\n".join(linhas)


def executar_ciclo(pasta=None, pasta_dados=None, home=None,
                   agora=None, forcar=False, aprender=None,
                   otimizar=None, saude=None, backup=None,
                   enfileirar=None):
    """Ciclo diario (ou manual forcado): conserto seguro,
    limpeza do catalogo, backup conferido, saude medida e
    aprendizado do dia se a sede ainda nao bebeu. Resumo
    curto; detalhe no historico local."""
    agora = agora or datetime.now()
    pasta = pasta or PASTA_ULTRON
    pasta_dados = pasta_dados or pasta
    with _LOCK:
        if not forcar and not deve_cuidar_hoje(
                agora, pasta_dados):
            return {"ok": True, "rodou": False,
                    "texto": ""}
        reparo = se_consertar(pasta, pasta_dados, agora,
                              enfileirar=enfileirar)
        # Limpeza: catalogo fechado regeneravel, sem
        # flatpak (nada de desinstalar sozinho) e sem
        # lixeira/arquivo do Senhor.
        liberado = 0
        try:
            if otimizar is None:
                import otimizar_pc
                otimizar = otimizar_pc.otimizar
            resultado_limpeza = otimizar(
                home=home, pasta=pasta,
                agora=agora.timestamp(),
                executar_flatpak=False) or {}
            liberado = int(resultado_limpeza.get(
                "total_liberado") or 0)
        except Exception:
            liberado = 0
        # Backup do meu codigo, conferido.
        backup_ok = False
        backup_arquivos = 0
        try:
            if backup is not None:
                info = backup(pasta) or {}
            else:
                info = _backup_codigo(pasta)
            backup_ok = True
            backup_arquivos = int(info.get("arquivos") or 0)
        except Exception:
            backup_ok = False
        # Saude medida, nota aberta.
        nota_pc = None
        try:
            if saude is None:
                import saude_pc
                dados = saude_pc.coletar()
                nota_pc, _d = saude_pc.nota(dados)
            else:
                nota_pc = saude()
        except Exception:
            nota_pc = None
        # Aprendizado do dia (sede ja existente).
        aprendeu = ""
        try:
            import sabedoria
            if aprender is not None and \
                    sabedoria.deve_aprender_hoje(
                        agora, pasta_dados):
                resultado = aprender() or {}
                if resultado.get("ok"):
                    aprendeu = resultado.get("assunto") or ""
        except Exception:
            aprendeu = ""
        partes = ["Autocuidado feito, Senhor."]
        partes.append(
            "Me conferi: %s." % (
                "inteiro, nada pra consertar"
                if reparo["ok"] and not reparo["feitos"]
                else "; ".join(reparo["feitos"])
                if reparo["ok"]
                else "%d problema(s) na fila da Muse"
                % len(reparo["problemas"])))
        partes.append(
            "Limpeza segura liberou %s (só cache velho "
            "regenerável e temporário meu — arquivo seu, "
            "nenhum)."
            % _formatar_bytes(liberado))
        partes.append(
            "Backup do meu código %s."
            % ("feito e conferido (%d arquivos)"
               % backup_arquivos if backup_ok
               else "não fechou — confesso, tento amanhã"))
        if nota_pc is not None:
            partes.append("Saúde do PC: nota %s de 10."
                          % ("%.1f" % nota_pc).replace(
                              ".", ","))
        if aprendeu:
            partes.append("E aprendi sobre %s — diz "
                          "'relatório do aprendizado' que "
                          "eu conto." % aprendeu)
        texto = " ".join(partes)
        estado = carregar_estado(pasta_dados)
        estado["ultimo_cuidado"] = agora.strftime("%Y-%m-%d")
        estado.setdefault("historico", []).append({
            "data": agora.strftime("%Y-%m-%d %H:%M"),
            "reparo_ok": bool(reparo["ok"]),
            "feitos": reparo["feitos"],
            "problemas": len(reparo["problemas"]),
            "liberado": liberado,
            "backup_ok": backup_ok,
            "nota_pc": nota_pc,
            "aprendeu": aprendeu})
        _salvar_estado(estado, pasta_dados)
        return {"ok": True, "rodou": True, "texto": texto,
                "reparo": reparo, "liberado": liberado,
                "backup_ok": backup_ok, "nota_pc": nota_pc,
                "aprendeu": aprendeu}


def _formatar_bytes(n):
    n = float(n or 0)
    for unidade in ("B", "KB", "MB", "GB"):
        if n < 1024 or unidade == "GB":
            return ("%.0f %s" % (n, unidade)) if n >= 10 \
                or unidade == "B" else \
                ("%.1f %s" % (n, unidade)).replace(".", ",")
        n /= 1024.0
    return "0 B"
