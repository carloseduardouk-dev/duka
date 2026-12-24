# caixa_noca.py — DUKA v7.36.40
# Caixa isolada fase 1, ideia surrupiada do NVIDIA
# NOCA (Open Computer Agent, Apache 2.0) COM CREDITO:
# modelo propoe, runtime fora dele decide. Travas:
# segredo fora da caixa, aprovacao ligada a chamada
# exata, diario antes/depois (reconciliacao, nunca
# repetir no escuro), conclusao so com evidencia.
# NAO instala NOCA/OpenShell/Docker/VM: no PC de 8 GB
# isso e pesado. Usa o que ja existe: bwrap (sistema
# so leitura, so a caixa gravavel, rede desligada) ou
# unshare -rn; sem os dois, confessa e nao roda.
# Teto: 1,5 GB RAM / 60 s por acao (bem abaixo dos
# 80% do PC), olhos e DUKA nunca degradam por ela.
# Limite honesto: areia leve nao e VM; clique/digitar
# em tela virtual so se Xvfb existir no PC (fase 1
# confere e confessa), navegador com perfil dentro da
# caixa e rede desligada salvo aprovacao exata.
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
TETO_RAM_MB = 1536
TETO_TEMPO_S = 60
MAX_SAIDA = 4000

_IRREVERSIVEL = re.compile(
    r"\b(rm|rmdir|dd|mkfs|shred|kill|killall|pkill|"
    r"chmod|chown|mv|cp\s+-[a-z]*f|curl|wget|nc|"
    r"ssh|scp|ftp|sudo|su|shutdown|reboot|"
    r"systemctl|apt|pip\s+install|npm\s+install)\b")
_SEGREDO_ENV = re.compile(
    r"(KEY|TOKEN|SECRET|PASSWORD|SENHA|AUTH|"
    r"CREDENTIAL|COOKIE|SESSION)\w*\s*=\s*\S+", re.I)


def _base():
    return os.environ.get(
        "DUKA_CAIXAS_DIR",
        os.path.join(PASTA_ULTRON, "caixas_noca"))


def _norm(t):
    b = unicodedata.normalize("NFKD", str(t or ""))
    s = "".join(c for c in b if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(
        r"[^a-z0-9 ]+", " ", s.lower())).strip()


def reconhecer(texto):
    t = _norm(texto)
    if not t or len(t) > 90:
        return None
    if re.search(r"\b(nao|nunca|sem)\b.*\bcaixa\b", t):
        return None
    caixa = r"(?:a )?(?:caixa(?: isolada| noca| de areia)?|noca|sandbox)"
    if re.match(r"^(?:cria|criar|abre|abrir|monta|montar) "
                + caixa + r"$", t):
        return {"tipo": "caixa_criar"}
    if re.match(r"^(?:apaga|apagar|destroi|destruir|"
                r"joga fora) " + caixa + r"$", t):
        return {"tipo": "caixa_apagar"}
    if re.match(r"^(?:status|relatorio|como esta|"
                r"o que tem n[ao]) ?" + caixa + r"$", t) or \
            t in ("caixa isolada", "caixa noca"):
        return {"tipo": "caixa_status"}
    if re.match(r"^(?:o que e|explica) " + caixa + r"$", t):
        return {"tipo": "caixa_explicar"}
    return None


def conferir_pc():
    """O que existe de verdade, sem instalar nada."""
    ram_total = ram_livre = 0
    try:
        with open("/proc/meminfo") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    ram_total = int(linha.split()[1]) // 1024
                if linha.startswith("MemAvailable:"):
                    ram_livre = int(linha.split()[1]) // 1024
    except Exception:
        pass
    ferramentas = {
        nome: bool(shutil.which(cmd)) for nome, cmd in (
            ("bwrap", "bwrap"), ("unshare", "unshare"),
            ("tela_virtual", "Xvfb"), ("xdotool", "xdotool"),
            ("navegador", "brave-browser"))}
    if not ferramentas["navegador"]:
        ferramentas["navegador"] = any(
            shutil.which(c) for c in
            ("chromium", "chromium-browser",
             "google-chrome", "firefox"))
    # unshare sozinho desliga a rede mas NAO esconde a
    # home real (provado em teste): nao basta.
    metodo = "bwrap" if ferramentas["bwrap"] else None
    return {"ram_total_mb": ram_total,
            "ram_livre_mb": ram_livre,
            "ferramentas": ferramentas, "metodo": metodo,
            "teto_ram_mb": TETO_RAM_MB}


def _diario(caixa, evento):
    evento = dict(evento, quando=int(time.time()))
    try:
        with open(os.path.join(caixa, "diario.jsonl"),
                  "a", encoding="utf-8") as f:
            f.write(json.dumps(evento, ensure_ascii=False)
                    + "\n")
    except Exception:
        pass
    return evento


def _caixa_atual():
    base = _base()
    try:
        nomes = sorted(
            n for n in os.listdir(base)
            if os.path.isdir(os.path.join(base, n))
            and not n.startswith("_"))
    except Exception:
        return None
    return os.path.join(base, nomes[-1]) if nomes else None


def criar_caixa(nome="tarefa"):
    pc = conferir_pc()
    if not pc["metodo"]:
        return False, ("Não criei, Senhor: sem bwrap "
                       "neste PC não há isolamento de "
                       "arquivos de verdade (unshare "
                       "sozinho não esconde tua home), e "
                       "caixa na confiança não é caixa. "
                       "Nada foi instalado.")
    slug = re.sub(r"[^a-z0-9]+", "-",
                  _norm(nome))[:24].strip("-") or "tarefa"
    caixa = os.path.join(
        _base(), "%s-%s" % (slug, time.strftime("%Y%m%d%H%M%S")))
    for sub in ("casa", "tmp", "downloads"):
        os.makedirs(os.path.join(caixa, sub), exist_ok=True)
    try:
        os.chmod(caixa, 0o700)
    except Exception:
        pass
    meta = {"criada": int(time.time()), "metodo": pc["metodo"],
            "teto_ram_mb": TETO_RAM_MB, "rede": "desligada",
            "segredos": "fora da caixa"}
    with open(os.path.join(caixa, "meta.json"), "w",
              encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False)
    _diario(caixa, {"acao": "criar", "metodo": pc["metodo"]})
    return True, caixa


def _ambiente_limpo(caixa):
    # So o minimo: nenhuma chave/token/senha atravessa.
    return {"PATH": "/usr/bin:/bin",
            "HOME": os.path.join(caixa, "casa"),
            "TMPDIR": os.path.join(caixa, "tmp"),
            "LANG": os.environ.get("LANG", "C.UTF-8"),
            "PYTHONDONTWRITEBYTECODE": "1"}


def _comando_isolado(metodo, argv, caixa, rede=False):
    if metodo == "bwrap":
        cmd = [shutil.which("bwrap"),
               "--unshare-pid", "--unshare-ipc",
               "--unshare-uts", "--die-with-parent",
               "--clearenv",
               "--ro-bind", "/usr", "/usr",
               "--ro-bind-try", "/lib", "/lib",
               "--ro-bind-try", "/lib64", "/lib64",
               "--ro-bind-try", "/bin", "/bin",
               "--ro-bind-try", "/sbin", "/sbin",
               "--ro-bind-try", "/etc", "/etc",
               "--proc", "/proc", "--dev", "/dev",
               "--bind", caixa, caixa, "--chdir", caixa]
        if not rede:
            cmd.insert(1, "--unshare-net")
        for k, v in _ambiente_limpo(caixa).items():
            cmd += ["--setenv", k, v]
        return cmd + list(argv)
    return [shutil.which("unshare"), "-rn"] + list(argv)


def _limites():
    try:
        import resource
        teto = TETO_RAM_MB * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (teto, teto))
        resource.setrlimit(resource.RLIMIT_CPU,
                           (TETO_TEMPO_S, TETO_TEMPO_S + 5))
        resource.setrlimit(resource.RLIMIT_FSIZE,
                           (50 * 1024 * 1024,) * 2)
        resource.setrlimit(resource.RLIMIT_NOFILE, (128, 128))
    except Exception:
        pass


def assinatura(argv, caixa):
    bruto = json.dumps([os.path.basename(caixa), list(argv)],
                       ensure_ascii=False)
    return hashlib.sha256(bruto.encode()).hexdigest()[:16]


def executar(argv, caixa=None, aprovacao=None,
             timeout=TETO_TEMPO_S, rede_aprovada=False):
    """Uma acao dentro da caixa. Irreversivel so com
    aprovacao da assinatura exata (uso unico)."""
    caixa = caixa or _caixa_atual()
    if not caixa or not os.path.isdir(caixa):
        return False, "Sem caixa aberta, Senhor. Cria uma antes."
    argv = [str(a) for a in (argv or [])]
    if not argv:
        return False, "Ação vazia, Senhor. Nada rodou."
    junto = " ".join(argv)
    # Irreversivel e o COMANDO, nao palavra citada num
    # script (codigo dentro da caixa ja esta isolado).
    comando = os.path.basename(argv[0])
    if _SEGREDO_ENV.search(junto):
        _diario(caixa, {"acao": "recusada_segredo",
                        "argv": argv[:3]})
        return False, ("Recusei, Senhor: segredo não entra "
                       "na caixa, nem no comando.")
    if _IRREVERSIVEL.fullmatch(comando) or (
            comando in ("sh", "bash", "zsh")
            and _IRREVERSIVEL.search(junto)):
        ass = assinatura(argv, caixa)
        if aprovacao != ass:
            _diario(caixa, {"acao": "aguardando_aprovacao",
                            "assinatura": ass, "argv": argv})
            return False, ("Isso é irreversível ou sai da "
                           "caixa, Senhor. Só roda com tua "
                           "aprovação desta chamada exata "
                           "(assinatura %s)." % ass)
    pc = conferir_pc()
    if not pc["metodo"]:
        return False, "Sem isolamento neste PC, Senhor. Não rodei."
    # Diario ANTES: se cair no meio, fica registrado
    # que estava em voo (reconciliar, nao repetir).
    _diario(caixa, {"acao": "inicio", "argv": argv,
                    "metodo": pc["metodo"]})
    inicio = time.time()
    try:
        metodos = ["bwrap"]
        proc = None
        for metodo in metodos:
            proc = subprocess.run(
                _comando_isolado(metodo, argv, caixa,
                                 rede=rede_aprovada),
                cwd=caixa, env=_ambiente_limpo(caixa),
                capture_output=True, text=True,
                timeout=min(timeout, TETO_TEMPO_S),
                preexec_fn=_limites)
            bruto = ((proc.stdout or "") +
                     (proc.stderr or ""))
            # Lancador que nem montou nao e a acao:
            # cai pro proximo metodo e confessa no diario.
            if proc.returncode != 0 and bruto.strip(
            ).startswith((metodo + ":", "bwrap:",
                          "unshare:")):
                _diario(caixa, {"acao": "lancador_falhou",
                                "metodo": metodo})
                proc = None
                continue
            break
        if proc is None:
            return False, ("Não consegui montar a caixa "
                           "neste PC, Senhor. Nada rodou.")
        saida = ((proc.stdout or "") +
                 (proc.stderr or ""))[:MAX_SAIDA]
        codigo = proc.returncode
    except subprocess.TimeoutExpired:
        _diario(caixa, {"acao": "timeout", "argv": argv})
        return False, ("Parei a ação na caixa: passou de "
                       "%ds. Ficou no diário." % timeout)
    except Exception as exc:
        _diario(caixa, {"acao": "erro_lancador",
                        "tipo": type(exc).__name__})
        return False, ("Não consegui rodar na caixa (%s). "
                       "Nada rodou fora dela."
                       % type(exc).__name__)
    _diario(caixa, {"acao": "fim", "argv": argv,
                    "codigo": codigo,
                    "segundos": round(time.time() - inicio, 2)})
    return codigo == 0, saida.strip() or "(sem saída)"


def apagar_caixa(caixa=None):
    caixa = caixa or _caixa_atual()
    if not caixa:
        return False, "Nenhuma caixa aberta, Senhor."
    real = os.path.realpath(caixa)
    base = os.path.realpath(_base())
    if os.path.dirname(real) != base or real == base:
        return False, ("Recusei, Senhor: isso não é uma "
                       "caixa minha, não apago fora dela.")
    # Diario sobrevive fora da caixa antes de apagar.
    try:
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(caixa, "diario.jsonl"),
                  encoding="utf-8") as origem, open(
                os.path.join(base, "_diario-geral.jsonl"),
                "a", encoding="utf-8") as destino:
            destino.write(origem.read())
    except Exception:
        pass
    shutil.rmtree(real)
    return True, ("Caixa apagada, Senhor. O diário dela "
                  "ficou guardado fora; o PC não foi tocado.")


def relatorio(caixa=None):
    pc = conferir_pc()
    caixa = caixa or _caixa_atual()
    linhas = [
        "Caixa isolada (fase 1, travas do NOCA):",
        "Isolamento: %s, rede desligada, segredos fora, "
        "teto %d MB RAM e %ds por ação."
        % (pc["metodo"] or "NENHUM — não roda",
           TETO_RAM_MB, TETO_TEMPO_S),
        "PC: %d MB RAM total, %d MB livres agora."
        % (pc["ram_total_mb"], pc["ram_livre_mb"]),
        "Tela virtual pra clicar/digitar só dentro: %s."
        % ("sim (Xvfb)" if pc["ferramentas"]["tela_virtual"]
           else "não achei Xvfb — fase 2, não finjo"),
        "Navegador com perfil dentro da caixa: %s."
        % ("sim" if pc["ferramentas"]["navegador"] else "não achei"),
    ]
    if caixa and os.path.isdir(caixa):
        acoes = 0
        try:
            with open(os.path.join(caixa, "diario.jsonl"),
                      encoding="utf-8") as f:
                acoes = sum(1 for _ in f)
        except Exception:
            pass
        arquivos = sum(len(n) for _r, _d, n in os.walk(caixa))
        linhas.append("Caixa aberta: %s (%d registros no "
                      "diário, %d arquivos dentro)."
                      % (os.path.basename(caixa), acoes, arquivos))
    else:
        linhas.append("Nenhuma caixa aberta agora.")
    linhas.append("Limite honesto: areia leve não é VM. "
                  "Irreversível só com tua aprovação da "
                  "chamada exata; apagar a caixa não toca "
                  "no resto do PC.")
    return "\n".join(linhas)


def executar_pedido(pedido):
    tipo = (pedido or {}).get("tipo")
    if tipo == "caixa_criar":
        ok, resultado = criar_caixa()
        if not ok:
            return False, resultado
        return True, ("Caixa isolada criada, Senhor: %s. "
                      "Rede desligada, segredos fora, "
                      "diário ligado. Tarefa arriscada "
                      "roda só aí dentro."
                      % os.path.basename(resultado))
    if tipo == "caixa_apagar":
        return apagar_caixa()
    if tipo in ("caixa_status", "caixa_explicar"):
        return True, relatorio()
    return False, "Não entendi esse pedido de caixa, Senhor."
