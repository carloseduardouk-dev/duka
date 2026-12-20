# deepseek_harness.py — Ultron v7.22.8
# Senhor 18/12: DeepSeek Harness como cerebro
# ajudante do Ultron (alem de instalar/abrir).
# pelo Ultron, do jeito seguro. O dsh e preview de
# desenvolvedor (sem auditoria de seguranca, aviso
# oficial no SAFETY.md do repo deepseek-ai): agente
# que executa codigo/comando. Entao o desenho e:
# - fonte oficial somente: pacote npm
#   @deepseek-ai/dsh PINADO (0.3.0-rc.4, latest em
#   18/12/2026) do registry.npmjs.org e Node oficial
#   do nodejs.org com SHA-256 conferido no
#   SHASUMS256.txt da propria versao;
# - isolado na pasta do usuario
#   (~/.local/share/ultron/apps/deepseek-harness),
#   SEM sudo, sem mexer no sistema, sem autostart,
#   Node proprio (nao troca o Node do PC);
# - DSH_HOME proprio e workspace de teste VAZIO:
#   na primeira abertura ele nao enxerga a home nem
#   projeto nenhum do Senhor;
# - chave de API NUNCA passa pelo Ultron/chat: quem
#   cola e o Senhor, em Settings > Models do dsh;
# - abre so em 127.0.0.1:3080 (padrao oficial),
#   navegador do Senhor; nada exposto na rede;
# - verifica de verdade (node --version no piso,
#   dsh --version == pinado) e confessa falha sem
#   fingir; remover = quarentena reversivel.
import hashlib
import json
import os
import platform
import re
import shutil
import socket
import subprocess
import tarfile
import time
import unicodedata
import urllib.request
from datetime import datetime

VERSAO_DSH = "0.3.0-rc.4"
PACOTE_NPM = "@deepseek-ai/dsh"
REGISTRY = "https://registry.npmjs.org/"
NODE_MIN = (24, 22, 3)  # engines do rc.4: ^24.22.3
PORTA = 3080
URL_LOCAL = "http://127.0.0.1:%d" % PORTA
ESPACO_MIN_BYTES = 1500 * 1024 * 1024
TIMEOUT_INSTALACAO_S = 1200


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)


_NOME = (r"(?:deepseek harness|deep seek harness|"
         r"harness da deepseek|harness do deepseek|"
         r"dsh)")


def reconhecer(texto):
    """Pedido do DeepSeek Harness ou None. Negacao
    nao executa; conversa comum nao e roubada."""
    t = _norm(texto)
    if not t or len(t) > 90 or not re.search(_NOME, t):
        return None
    negado = bool(re.search(
        r"\b(nao|nunca|para de|deixa de)\b", t))
    if re.fullmatch(
            r"(instala|instalar|instale|baixa|baixar|"
            r"coloca|colocar|quero|preciso de|preciso) "
            r"(o |a )?" + _NOME +
            r"( pra mim| no pc| aqui| agora| seguro|"
            r" com seguranca)*", t):
        return {"tipo": "deepseek_negado" if negado
                else "deepseek_instalar"}
    if re.fullmatch(
            r"(abre|abrir|liga|ligar|inicia|iniciar|"
            r"roda|rodar|usa|usar) (o |a )?" + _NOME +
            r"( pra mim| agora)?", t):
        return {"tipo": "deepseek_negado" if negado
                else "deepseek_abrir"}
    if re.fullmatch(
            r"(como (ta|esta)|status|estado) "
            r"(do |da |de )?" + _NOME +
            r"|" + _NOME +
            r" (ta|esta) (instalado|rodando|ligado)", t):
        return {"tipo": "deepseek_status"}
    if re.fullmatch(
            r"(remove|remover|desinstala|desinstalar|"
            r"tira|tirar|apaga|apagar) (o |a )?" +
            _NOME + r"( pra mim| agora)?", t):
        return {"tipo": "deepseek_negado" if negado
                else "deepseek_remover"}
    if negado:
        return {"tipo": "deepseek_negado"}
    return None


_RE_AJUDA = [
    re.compile(
        r"^(?:ei[, ]+|oi[, ]+)?(?:ultron[, ]+)?"
        r"(?:pede(?: ajuda)?|pergunta|manda|usa)"
        r" (?:pro|para o|pra o|ao|o) "
        r"deep ?seek harness"
        r"(?: pra| para)?[:\-]?\s+(.+)$",
        re.IGNORECASE),
    re.compile(
        r"^deep ?seek harness[, ]+ajuda"
        r"(?: nisso| aqui)?[:\-]\s+(.+)$",
        re.IGNORECASE),
]
_RE_SENSIVEL = re.compile(
    r"\b(senha|token|chave de api|api ?key|"
    r"segredo|cookie|cpf|cartao|cartão)\b|"
    r"\bsk-[A-Za-z0-9_-]{8,}\b|"
    r"\bxai-[A-Za-z0-9_-]{8,}\b", re.IGNORECASE)


def reconhecer_ajuda(texto):
    """Delegacao ao cerebro ajudante ou None.

    'pede pro DeepSeek Harness: <tarefa>' etc.
    Negacao nao executa; tarefa com segredo e
    recusada antes de sair do PC; conversa comum
    sobre ele nao e roubada."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 2200:
        return None
    if re.match(r"^(nao|não|nunca)\b", bruto,
                re.IGNORECASE) and re.search(
            _NOME, _norm(bruto)):
        return {"tipo": "deepseek_negado"}
    for padrao in _RE_AJUDA:
        m = padrao.match(bruto)
        if m:
            tarefa = m.group(1).strip(" .")
            if len(tarefa) < 3:
                return None
            if _RE_SENSIVEL.search(tarefa):
                return {
                    "tipo": "deepseek_ajuda_sensivel"}
            return {"tipo": "deepseek_ajuda",
                    "tarefa": tarefa[:2000]}
    return None


def _limpar_resposta(texto):
    t = str(texto or "").strip()
    t = re.sub(r"\bsk-[A-Za-z0-9_-]{8,}\b",
               "[chave oculta]", t)
    t = re.sub(r"\bxai-[A-Za-z0-9_-]{8,}\b",
               "[chave oculta]", t)
    t = re.sub(r"(?i)bearer\s+\S+",
               "Bearer [oculto]", t)
    return t[:4000].strip()


def ajudar(tarefa, home=None, runner=None):
    """Cerebro ajudante: uma tarefa headless, so
    leitura, no workspace de teste isolado.

    Nao e a escada de cerebros do Ultron nem
    substitui ela: e um ajudante chamado pelo
    nome, pra pensar/codigo/revisao. Sem acesso a
    home/projeto real, telemetria desligada,
    segredo do ambiente fora (so a chave do
    proprio DeepSeek, se o Senhor a pos no
    ambiente dele; o Ultron nunca a recebe)."""
    tarefa = str(tarefa or "").strip()
    if len(tarefa) < 3:
        return {"ok": False, "texto": (
            "Faltou a tarefa, Senhor. Diz 'pede pro "
            "DeepSeek Harness: <o que ele deve "
            "pensar>' que eu delego.")}
    if _RE_SENSIVEL.search(tarefa):
        return {"ok": False, "texto": (
            "Não mandei, Senhor: tarefa com senha/"
            "token/chave não sai daqui. Tira o "
            "segredo e pede de novo.")}
    if not instalado(home):
        return {"ok": False, "texto": (
            "Ele ainda não está instalado, Senhor. "
            "Diz 'instala o DeepSeek Harness' que "
            "eu instalo isolado; depois ele vira "
            "meu cérebro ajudante pelo nome.")}
    c = caminhos(home)
    env = _ambiente(c)
    env["DSH_PERMISSION_MODE"] = "read-only"
    env["DSH_TELEMETRY_DISABLED"] = "1"
    for chave in list(env):
        if chave == "DEEPSEEK_API_KEY":
            continue
        if re.search(r"(SECRET|TOKEN|PASSWORD|"
                     r"SENHA|_KEY$)", chave):
            del env[chave]
    prompt = (
        "Voce e o cerebro ajudante do Ultron, "
        "assistente do Senhor. Responda SOMENTE "
        "com texto, em portugues, curto e direto. "
        "Nao execute comandos, nao altere arquivos, "
        "nao acesse pastas: seu workspace e de "
        "teste e vazio de proposito. Se faltar "
        "contexto, confesse o que falta em vez de "
        "inventar. Tarefa do Senhor: " + tarefa)
    try:
        r = _rodar(
            runner,
            [c["node_bin"], c["bin_js"],
             "--profile", "headless", prompt],
            env=env, cwd=c["workspace"], timeout=300)
    except Exception as exc:
        return {"ok": False, "texto": (
            "O DeepSeek Harness não respondeu, "
            "Senhor (%s). Não fingi resposta; "
            "confere se ele abre e se a chave está "
            "em Settings > Models dele."
            % type(exc).__name__)}
    resposta = _limpar_resposta(r.stdout)
    if r.returncode != 0 or not resposta:
        erro = (r.stderr or "").lower()
        dica = (" Parece falta de chave/modelo: "
                "abre o DeepSeek Harness e confere "
                "Settings > Models — a chave nunca "
                "passa por mim nem pelo chat."
                if re.search(
                    r"api.?key|401|unauthorized|"
                    r"credential|no model", erro)
                else "")
        return {"ok": False, "texto": (
            "O DeepSeek Harness tropeçou e não "
            "entregou resposta, Senhor. Não inventei "
            "nada no lugar dele." + dica)}
    return {"ok": True, "texto": (
        "DeepSeek Harness ajudou, Senhor (cérebro "
        "ajudante, só leitura, workspace isolado):\n"
        + resposta)}


def caminhos(home=None):
    home = home or os.path.expanduser("~")
    base = os.path.join(
        home, ".local", "share", "ultron", "apps",
        "deepseek-harness")
    return {
        "home": home, "base": base,
        "node": os.path.join(base, "node"),
        "app": os.path.join(base, "app"),
        "dsh_home": os.path.join(base, "home"),
        "workspace": os.path.join(base, "workspace"),
        "estado": os.path.join(base, "estado.json"),
        "log": os.path.join(base, "dsh.log"),
        "bin_js": os.path.join(
            base, "app", "node_modules",
            "@deepseek-ai", "dsh", "lib", "bin.js"),
        "node_bin": os.path.join(base, "node", "bin",
                                 "node"),
        "npm_cli": os.path.join(
            base, "node", "lib", "node_modules",
            "npm", "bin", "npm-cli.js"),
        "atalho": os.path.join(
            home, ".local", "share", "applications",
            "ultron-deepseek-harness.desktop"),
    }


def _ler_estado(c):
    try:
        with open(c["estado"], encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def instalado(home=None):
    c = caminhos(home)
    estado = _ler_estado(c)
    return bool(
        os.path.isfile(c["bin_js"])
        and os.path.isfile(c["node_bin"])
        and estado.get("versao_dsh") == VERSAO_DSH)


def _porta_respondendo(porta=PORTA):
    try:
        with socket.create_connection(
                ("127.0.0.1", porta), timeout=1):
            return True
    except Exception:
        return False


def texto_status(home=None, porta_fn=None):
    c = caminhos(home)
    if not instalado(home):
        return ("DeepSeek Harness não está instalado "
                "aqui, Senhor. Diz 'instala o DeepSeek "
                "Harness' que eu instalo isolado, sem "
                "sudo e sem mexer no sistema.")
    estado = _ler_estado(c)
    rodando = (porta_fn or _porta_respondendo)()
    return (
        "DeepSeek Harness %s instalado e conferido, "
        "Senhor (Node %s próprio, pasta isolada, sem "
        "autostart). %s Workspace de teste vazio; "
        "chave de API só o Senhor cola em Settings "
        "> Models." % (
            estado.get("versao_dsh", VERSAO_DSH),
            estado.get("versao_node", "?"),
            ("Rodando agora em %s." % URL_LOCAL)
            if rodando else
            "Parado agora — 'abre o DeepSeek "
            "Harness' liga em %s." % URL_LOCAL))


def _arquitetura(machine=None):
    m = (machine or platform.machine()).lower()
    return {"x86_64": "x64", "amd64": "x64",
            "aarch64": "arm64", "arm64": "arm64"}.get(m)


def _baixar(url, destino=None, timeout=120):
    """Baixa de https oficial; devolve bytes ou
    grava em destino. Sem shell, sem redirecionar
    pra fora de https."""
    if not url.startswith("https://"):
        raise ValueError("fonte nao https")
    req = urllib.request.Request(
        url, headers={"User-Agent": "Ultron"})
    with urllib.request.urlopen(
            req, timeout=timeout) as resp:
        if not resp.geturl().startswith("https://"):
            raise ValueError("redirecionou pra fora")
        if destino is None:
            return resp.read()
        with open(destino, "wb") as f:
            shutil.copyfileobj(resp, f)
    return destino


def _escolher_node(indice, arq):
    """Newest Node 24.x >= piso com tar linux da
    arquitetura, a partir do index.json oficial."""
    melhor = None
    for item in indice or []:
        versao = str(item.get("version") or "")
        m = re.fullmatch(r"v24\.(\d+)\.(\d+)", versao)
        if not m:
            continue
        tupla = (24, int(m.group(1)), int(m.group(2)))
        if tupla < NODE_MIN:
            continue
        if ("linux-%s" % arq) not in (
                item.get("files") or []):
            continue
        if melhor is None or tupla > melhor[0]:
            melhor = (tupla, versao)
    return melhor[1] if melhor else None


def _extrair_seguro(tar_path, destino):
    """Extrai tar.gz tirando a pasta do topo, sem
    deixar membro escapar do destino."""
    os.makedirs(destino, exist_ok=True)
    raiz = os.path.realpath(destino)
    with tarfile.open(tar_path, "r:gz") as tar:
        for membro in tar.getmembers():
            partes = membro.name.split("/", 1)
            if len(partes) < 2 or not partes[1]:
                continue
            alvo = os.path.realpath(os.path.join(
                raiz, partes[1]))
            if alvo != raiz and not alvo.startswith(
                    raiz + os.sep):
                raise ValueError("membro fora do destino")
            membro.name = partes[1]
            tar.extract(membro, raiz)


def _rodar(runner, argv, env=None, cwd=None,
           timeout=TIMEOUT_INSTALACAO_S):
    runner = runner or subprocess.run
    return runner(
        argv, capture_output=True, text=True,
        env=env, cwd=cwd, timeout=timeout)


def _ambiente(c):
    env = dict(os.environ)
    env["PATH"] = os.path.join(
        c["node"], "bin") + os.pathsep + env.get(
            "PATH", "")
    env["DSH_HOME"] = c["dsh_home"]
    env["npm_config_cache"] = os.path.join(
        c["base"], "npm-cache")
    env["npm_config_userconfig"] = "/dev/null"
    env["npm_config_registry"] = REGISTRY
    return env


def _verificar(c, runner=None):
    """(ok, versao_node, detalhe) conferindo de
    verdade: node no piso e dsh na versao pinada."""
    try:
        r_node = _rodar(runner, [c["node_bin"],
                                 "--version"],
                        timeout=60)
        versao_node = (r_node.stdout or "").strip()
        m = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)",
                         versao_node)
        if not m or tuple(int(x) for x in m.groups()) \
                < NODE_MIN:
            return False, versao_node, "node abaixo do piso"
        r_dsh = _rodar(
            runner,
            [c["node_bin"], c["bin_js"], "--version"],
            env=_ambiente(c), cwd=c["workspace"],
            timeout=120)
        saida = ((r_dsh.stdout or "") +
                 (r_dsh.stderr or "")).strip()
        if r_dsh.returncode != 0 or \
                VERSAO_DSH not in saida:
            return False, versao_node, (
                "dsh nao confirmou a versao %s"
                % VERSAO_DSH)
        return True, versao_node, saida.splitlines()[0]
    except Exception as exc:
        return False, "", type(exc).__name__


def _atalho(c):
    os.makedirs(os.path.dirname(c["atalho"]),
                exist_ok=True)
    conteudo = (
        "[Desktop Entry]\nType=Application\n"
        "Name=DeepSeek Harness (Ultron)\n"
        "Comment=Agente DeepSeek isolado, workspace "
        "de teste vazio\n"
        "Exec=%s %s web --no-open\n"
        "Path=%s\nTerminal=false\n"
        "Categories=Development;\n" % (
            c["node_bin"], c["bin_js"], c["workspace"]))
    with open(c["atalho"], "w", encoding="utf-8") as f:
        f.write(conteudo)


def instalar(home=None, runner=None, baixar=None,
             machine=None, livre_fn=None):
    """Instala isolado e confere. Devolve dict com
    ok/texto; falha confessa e nao finge."""
    baixar = baixar or _baixar
    c = caminhos(home)
    if instalado(home):
        ok, versao_node, _d = _verificar(c, runner)
        if ok:
            return {"ok": True, "texto": (
                "Já estava instalado e conferido, "
                "Senhor: DeepSeek Harness %s (Node %s "
                "próprio). Não baixei nada de novo. "
                "'Abre o DeepSeek Harness' liga em %s; "
                "a chave o Senhor cola em Settings > "
                "Models, nunca no chat." % (
                    VERSAO_DSH, versao_node, URL_LOCAL))}
    arq = _arquitetura(machine)
    if not arq:
        return {"ok": False, "texto": (
            "Não instalei, Senhor: arquitetura %s sem "
            "Node oficial conhecido aqui. Nada foi "
            "mexido." % (machine or platform.machine()))}
    try:
        livre = (livre_fn or (
            lambda p: shutil.disk_usage(p).free))(
                c["home"])
    except Exception:
        livre = 0
    if livre < ESPACO_MIN_BYTES:
        return {"ok": False, "texto": (
            "Não instalei, Senhor: menos de 1,5 GB "
            "livres no disco. Nada foi mexido.")}
    os.makedirs(c["base"], exist_ok=True)
    os.makedirs(c["workspace"], exist_ok=True)
    os.makedirs(c["dsh_home"], exist_ok=True)
    tmp = os.path.join(c["base"], ".instalando")
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    try:
        indice = json.loads(baixar(
            "https://nodejs.org/dist/index.json",
            timeout=60).decode("utf-8"))
        versao_node = _escolher_node(indice, arq)
        if not versao_node:
            raise RuntimeError("sem Node 24 no piso")
        nome_tar = "node-%s-linux-%s.tar.gz" % (
            versao_node, arq)
        base_url = "https://nodejs.org/dist/%s/" % (
            versao_node)
        somas = baixar(base_url + "SHASUMS256.txt",
                       timeout=60).decode("utf-8")
        esperado = None
        for linha in somas.splitlines():
            partes = linha.split()
            if len(partes) == 2 and \
                    partes[1].lstrip("*") == nome_tar:
                esperado = partes[0].lower()
        if not esperado:
            raise RuntimeError("checksum nao publicado")
        tar_path = os.path.join(tmp, nome_tar)
        baixar(base_url + nome_tar, tar_path,
               timeout=600)
        digest = hashlib.sha256()
        with open(tar_path, "rb") as f:
            for bloco in iter(lambda: f.read(1 << 20),
                              b""):
                digest.update(bloco)
        if digest.hexdigest() != esperado:
            raise RuntimeError("checksum do Node nao "
                               "confere")
        node_novo = os.path.join(tmp, "node")
        _extrair_seguro(tar_path, node_novo)
        app_novo = os.path.join(tmp, "app")
        os.makedirs(app_novo)
        c_tmp = dict(c, node=node_novo, app=app_novo,
                     bin_js=os.path.join(
                         app_novo, "node_modules",
                         "@deepseek-ai", "dsh", "lib",
                         "bin.js"),
                     node_bin=os.path.join(
                         node_novo, "bin", "node"),
                     npm_cli=os.path.join(
                         node_novo, "lib",
                         "node_modules", "npm", "bin",
                         "npm-cli.js"))
        r = _rodar(runner, [
            c_tmp["node_bin"], c_tmp["npm_cli"],
            "install", "--prefix", app_novo,
            "--registry", REGISTRY, "--no-audit",
            "--no-fund", "--loglevel=error",
            "%s@%s" % (PACOTE_NPM, VERSAO_DSH)],
            env=_ambiente(c_tmp), cwd=c["workspace"])
        if r.returncode != 0 or not os.path.isfile(
                c_tmp["bin_js"]):
            raise RuntimeError(
                "npm nao instalou o pacote pinado")
        ok, versao_node_real, detalhe = _verificar(
            c_tmp, runner)
        if not ok:
            raise RuntimeError(detalhe)
        # Troca so depois de conferido; o que havia
        # vai pra quarentena reversivel, nao some.
        carimbo = datetime.now().strftime("%Y%m%d%H%M%S")
        for nome, novo in (("node", node_novo),
                           ("app", app_novo)):
            atual = os.path.join(c["base"], nome)
            if os.path.exists(atual):
                os.replace(atual, os.path.join(
                    c["base"],
                    "%s.quarentena-%s" % (nome, carimbo)))
            os.replace(novo, atual)
        with open(c["estado"], "w",
                  encoding="utf-8") as f:
            json.dump({
                "versao_dsh": VERSAO_DSH,
                "versao_node": versao_node_real,
                "instalado_em": datetime.now().strftime(
                    "%Y-%m-%d %H:%M"),
                "fonte": "npm oficial %s@%s + Node "
                         "oficial com SHA-256" % (
                             PACOTE_NPM, VERSAO_DSH),
            }, f, ensure_ascii=False, indent=2)
        leia = os.path.join(c["workspace"], "LEIA-ME.md")
        if not os.path.exists(leia):
            with open(leia, "w", encoding="utf-8") as f:
                f.write(
                    "# Workspace de teste do DeepSeek "
                    "Harness\n\nPasta vazia de "
                    "propósito: o agente começa sem "
                    "ver a home nem projeto nenhum. "
                    "Só aponte pra uma pasta real "
                    "quando confiar, com backup e "
                    "aprovações no modo estrito.\n")
        _atalho(c)
        return {"ok": True, "texto": (
            "Instalado e conferido, Senhor: DeepSeek "
            "Harness %s com Node %s próprio, isolado "
            "na pasta do Ultron — sem sudo, sem mexer "
            "no sistema, sem autostart. Workspace de "
            "teste vazio, então ele não enxerga sua "
            "home nem projeto nenhum. Aviso honesto: "
            "é preview de desenvolvedor, sem "
            "auditoria de segurança — aprovações no "
            "modo estrito e backup antes de apontar "
            "pra pasta real. 'Abre o DeepSeek "
            "Harness' liga em %s; a chave de API o "
            "Senhor cola em Settings > Models, nunca "
            "no chat comigo." % (
                VERSAO_DSH, versao_node_real,
                URL_LOCAL))}
    except Exception as exc:
        return {"ok": False, "texto": (
            "Não consegui instalar o DeepSeek Harness, "
            "Senhor (%s). Não fingi sucesso, não mexi "
            "no sistema e o que já funcionava ficou "
            "como estava. Posso tentar de novo quando "
            "a internet ajudar." % type(exc).__name__)}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def abrir(home=None, popen=None, porta_fn=None,
          abrir_url=None, dormir=None):
    c = caminhos(home)
    if not instalado(home):
        return {"ok": False, "texto": (
            "Ainda não está instalado, Senhor. Diz "
            "'instala o DeepSeek Harness' que eu "
            "instalo isolado e confiro.")}
    porta_fn = porta_fn or _porta_respondendo
    abrir_url = abrir_url or (
        lambda url: subprocess.Popen(
            ["xdg-open", url],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL))
    if porta_fn():
        abrir_url(URL_LOCAL)
        return {"ok": True, "texto": (
            "Já estava rodando, Senhor — abri %s no "
            "navegador. Workspace de teste vazio; "
            "chave só em Settings > Models." % URL_LOCAL)}
    popen = popen or subprocess.Popen
    dormir = dormir or time.sleep
    log = open(c["log"], "ab")
    proc = popen(
        [c["node_bin"], c["bin_js"], "web",
         "--no-open"],
        cwd=c["workspace"], env=_ambiente(c),
        stdout=log, stderr=log,
        start_new_session=True)
    for _ in range(60):
        if porta_fn():
            abrir_url(URL_LOCAL)
            return {"ok": True, "texto": (
                "DeepSeek Harness no ar, Senhor: %s "
                "aberto no navegador, só neste PC "
                "(127.0.0.1), workspace de teste "
                "vazio. Cola sua chave em Settings > "
                "Models — nunca no chat. Aprovações "
                "no modo estrito, é preview sem "
                "auditoria." % URL_LOCAL)}
        if getattr(proc, "poll", lambda: None)() \
                is not None:
            break
        dormir(0.5)
    return {"ok": False, "texto": (
        "Tentei abrir o DeepSeek Harness, Senhor, "
        "mas ele não respondeu em %s. Não fingi que "
        "abriu; o log ficou guardado pra Muse me "
        "ajudar a corrigir." % URL_LOCAL)}


def remover(home=None):
    c = caminhos(home)
    if not os.path.isdir(c["base"]):
        return {"ok": False, "texto": (
            "Ele nem está instalado aqui, Senhor — "
            "nada pra remover.")}
    carimbo = datetime.now().strftime("%Y%m%d%H%M%S")
    destino = c["base"] + ".quarentena-" + carimbo
    os.replace(c["base"], destino)
    try:
        os.remove(c["atalho"])
    except Exception:
        pass
    return {"ok": True, "texto": (
        "Removido pra quarentena reversível, Senhor "
        "— nada apagado de vez. Se quiser de volta, "
        "me chama que eu restauro.")}


def executar(tipo, home=None, tarefa=""):
    if tipo == "deepseek_ajuda":
        return ajudar(tarefa, home=home)
    if tipo == "deepseek_instalar":
        return instalar(home=home)
    if tipo == "deepseek_abrir":
        return abrir(home=home)
    if tipo == "deepseek_remover":
        return remover(home=home)
    return {"ok": True, "texto": texto_status(home)}
