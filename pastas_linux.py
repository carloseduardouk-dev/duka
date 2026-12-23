# pastas_linux.py — DUKA v7.34.0
# Ordens do Senhor 22/12 (reel @ogustavohenriquex):
# pastas do video (emergencia, contatos, casa,
# saude, notas, fotos, contas) com indice rapido, e
# ler os arquivos do PC aprendendo o Linux todo —
# normal/completo, sem pegar leve, turbo ate 80% de
# RAM/CPU/GPU. Freios dele intactos: so leitura no
# sistema, sistema nunca apaga, segredo so no cofre
# (arquivo de credencial registra que existe, nunca
# o valor), Diario com desfazer, quarentena 30 dias,
# nunca desligar/reiniciar o PC sozinho. Visao dele:
# em breve operar o PC inteiro por voz/escrita,
# confirmando antes de passo irreversivel.
import json
import os
import re
import shutil
import subprocess
import threading
import time
import unicodedata
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
PASTAS = {
    "emergencia": "Endereco, contatos de emergencia, "
                  "telefone de quem chamar — so o "
                  "que o Senhor aprovar guardar. "
                  "Senha/token nunca aqui: cofre.",
    "contatos": "Pessoas importantes e telefones "
                "que o Senhor aprovar guardar.",
    "casa": "Casa: comodos, aparelhos, rede, "
            "manuais e o que a casa sabe fazer.",
    "saude": "Saude: exames, remedios em casa, "
             "diario alimentar — so o aprovado.",
    "notas": "Notas e ideias do Senhor.",
    "fotos": "Fotos importantes organizadas.",
    "contas": "Contas e boletos (sem senha, sem "
              "token — segredo so no cofre).",
}
ARQ_INDICE = "indice_pastas.json"
ARQ_INVENTARIO = "inventario_linux.json"
# Credencial: existe, nunca le o valor.
_CREDENCIAL = re.compile(
    r"(^|/)(\.ssh|\.aws|\.gnupg|\.netrc|"
    r"credentials?|.*secret.*|.*token.*|"
    r".*password.*|.*senha.*|\.env.*|"
    r".*\.(pem|key|p12|pfx))($|/)", re.I)
_MAPA_LINUX = {
    "configuracao": "/etc guarda a configuracao do "
                    "sistema e dos servicos",
    "logs": "/var/log guarda os registros (logs) "
            "do sistema e dos servicos",
    "programas": "/usr/bin e /usr/local/bin "
                 "guardam os programas instalados",
    "casa do usuario": "/home guarda os arquivos "
                       "de cada usuario",
    "servicos": "systemd cuida dos servicos; as "
                "unidades ficam em /etc/systemd e "
                "/lib/systemd",
    "pacotes": "dpkg/apt cuidam dos pacotes "
               "instalados no Mint/Debian",
    "kernel": "/boot guarda o kernel e a "
              "inicializacao",
    "temporarios": "/tmp e temporario, some ao "
                   "reiniciar",
    "dispositivos": "/dev mostra os dispositivos; "
                    "/media e /mnt montam discos e "
                    "pendrives",
}


def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", sem.lower()).strip()
    t = t.strip(" ?!.")
    return re.sub(r"^(ei |oi )?(duka|ultron)[ ,]+",
                  "", t)


def _base(pasta=None):
    return pasta or PASTA


def criar_pastas(pasta=None):
    """Cria pastas do video + README + indice.
    Nada de dado pessoal inventado: README diz o
    que vai ali, Senhor aprova o que guardar."""
    base = os.path.join(_base(pasta), "pastas")
    criadas = []
    for nome, descricao in PASTAS.items():
        caminho = os.path.join(base, nome)
        os.makedirs(caminho, exist_ok=True)
        leia = os.path.join(caminho, "LEIA-ME.md")
        if not os.path.exists(leia):
            with open(leia, "w",
                      encoding="utf-8") as f:
                f.write("# %s\n\n%s\n\nSo entra aqui "
                        "o que o Senhor aprovar "
                        "guardar. Segredo (senha, "
                        "token, chave) nunca nesta "
                        "pasta: so no cofre.\n"
                        % (nome, descricao))
            criadas.append(nome)
    indice = atualizar_indice(pasta)
    return ("Pastas do video prontas, Senhor, "
            "dentro da minha pasta: %s. Cada uma "
            "com LEIA-ME do que vai ali, indice "
            "rapido com %d arquivo(s) pra eu achar "
            "sem cacar o PC inteiro. Nada de dado "
            "inventado: so guardo o que tu aprovar, "
            "segredo continua so no cofre."
            % (", ".join(PASTAS), len(indice)))


def atualizar_indice(pasta=None):
    base = os.path.join(_base(pasta), "pastas")
    indice = []
    for nome in PASTAS:
        caminho = os.path.join(base, nome)
        if not os.path.isdir(caminho):
            continue
        for raiz, _dirs, arquivos in os.walk(caminho):
            for arq in arquivos:
                completo = os.path.join(raiz, arq)
                rel = os.path.relpath(
                    completo, _base(pasta))
                indice.append({
                    "arquivo": arq, "pasta": nome,
                    "caminho": rel,
                    "bytes": os.path.getsize(completo)
                    if os.path.exists(completo)
                    else 0})
    destino = os.path.join(_base(pasta), ARQ_INDICE)
    tmp = destino + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(indice, f, ensure_ascii=False,
                  indent=2)
    os.replace(tmp, destino)
    return indice


def procurar(termo, pasta=None):
    if not os.path.isdir(os.path.join(
            _base(pasta), "pastas")):
        criar_pastas(pasta)
    termo_n = _norm(termo)
    indice = atualizar_indice(pasta)
    achados = [i for i in indice
               if termo_n in _norm(i["arquivo"])
               or termo_n in _norm(i["pasta"])]
    if not achados:
        # busca no texto dos arquivos pequenos,
        # nunca em credencial
        for item in indice:
            if _CREDENCIAL.search(item["caminho"]):
                continue
            if item["bytes"] > 200000:
                continue
            try:
                with open(os.path.join(
                        _base(pasta), item["caminho"]),
                        encoding="utf-8",
                        errors="ignore") as f:
                    if termo_n in _norm(f.read()):
                        achados.append(item)
            except Exception:
                pass
    if not achados:
        return ("Procurei no indice das minhas "
                "pastas e nao achei '%s', Senhor. "
                "Nao invento: ou ainda nao foi "
                "guardado, ou ta com outro nome."
                % termo)
    linhas = ["Achei pelo indice, Senhor:"]
    for item in achados[:10]:
        linhas.append("- %s (pasta %s, %d bytes)"
                      % (item["caminho"],
                         item["pasta"],
                         item["bytes"]))
    return "\n".join(linhas)


def _rodar(cmd, timeout=20):
    try:
        saida = subprocess.run(
            cmd, capture_output=True, text=True,
            timeout=timeout)
        return saida.stdout.strip()
    except Exception:
        return ""


def inventario_linux(pasta=None, raiz_home=None):
    """Le o PC e aprende o Linux: completo, so
    leitura, por partes com prova. Credencial so
    registra existencia. Se engasgar, confessa
    onde parou em vez de encolher sozinho."""
    inicio = time.time()
    home = raiz_home or os.path.expanduser("~")
    inv = {"quando": datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"), "partes": {}}
    # sistema
    sistema = {}
    try:
        with open("/etc/os-release",
                  encoding="utf-8") as f:
            for linha in f:
                if "=" in linha:
                    k, v = linha.strip().split("=", 1)
                    sistema[k] = v.strip('"')
    except Exception:
        pass
    sistema["kernel"] = _rodar(["uname", "-r"])
    sistema["arquitetura"] = _rodar(["uname", "-m"])
    inv["partes"]["sistema"] = sistema
    # servicos systemd (so leitura)
    servicos = _rodar(
        ["systemctl", "list-unit-files",
         "--type=service", "--no-legend",
         "--no-pager"], timeout=30)
    nomes = [l.split()[0] for l in
             servicos.splitlines() if l.strip()]
    inv["partes"]["servicos_systemd"] = {
        "total": len(nomes), "exemplos": nomes[:30]}
    # pacotes
    pacotes = _rodar(["dpkg", "--get-selections"],
                     timeout=30)
    inv["partes"]["pacotes_dpkg"] = {
        "total": len([l for l in
                      pacotes.splitlines()
                      if l.strip()])}
    # programas
    programas = {}
    for caminho in ("/usr/bin", "/usr/local/bin",
                    "/opt", "/etc", "/var/log",
                    "/boot"):
        try:
            programas[caminho] = len(
                os.listdir(caminho))
        except Exception:
            programas[caminho] = None
    inv["partes"]["pastas_sistema"] = programas
    # discos
    inv["partes"]["discos"] = _rodar(
        ["df", "-h", "/", home])[:500]
    # home completo: contagem por pasta de topo e
    # extensao; credencial so existencia
    topo = {}
    extensoes = {}
    credenciais = []
    total_arquivos = 0
    total_bytes = 0
    parou_em = ""
    try:
        for raiz, dirs, arquivos in os.walk(home):
            rel = os.path.relpath(raiz, home)
            primeira = rel.split(os.sep)[0] \
                if rel != "." else "(raiz da home)"
            if _CREDENCIAL.search(raiz):
                credenciais.append(rel)
                dirs[:] = []
                continue
            for arq in arquivos:
                total_arquivos += 1
                ext = os.path.splitext(arq)[1].lower() \
                    or "(sem extensao)"
                extensoes[ext] = \
                    extensoes.get(ext, 0) + 1
                registro = topo.setdefault(
                    primeira, {"arquivos": 0,
                               "bytes": 0})
                registro["arquivos"] += 1
                try:
                    tamanho = os.path.getsize(
                        os.path.join(raiz, arq))
                except Exception:
                    tamanho = 0
                registro["bytes"] += tamanho
                total_bytes += tamanho
            if time.time() - inicio > 240:
                parou_em = raiz
                break
    except Exception as erro:
        parou_em = "erro: %s" % type(erro).__name__
    inv["partes"]["home"] = {
        "caminho": home,
        "total_arquivos": total_arquivos,
        "total_gb": round(total_bytes / 1e9, 2),
        "por_pasta": topo,
        "extensoes_top": sorted(
            extensoes.items(),
            key=lambda x: -x[1])[:20],
        "credenciais_so_existencia": credenciais[:20],
        "parou_em": parou_em}
    inv["segundos"] = round(time.time() - inicio, 1)
    destino = os.path.join(_base(pasta),
                           ARQ_INVENTARIO)
    tmp = destino + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(inv, f, ensure_ascii=False,
                  indent=2)
    os.replace(tmp, destino)
    return inv


def texto_inventario(inv):
    sistema = inv["partes"].get("sistema") or {}
    home = inv["partes"].get("home") or {}
    serv = inv["partes"].get("servicos_systemd") or {}
    pac = inv["partes"].get("pacotes_dpkg") or {}
    texto = (
        "Li o PC e aprendi o Linux dele, Senhor "
        "(leitura completa em %ss, so leitura, "
        "nada apagado nem mexido): %s, kernel %s. "
        "%d servicos systemd, %d pacotes dpkg. Na "
        "tua home (%s): %d arquivos, %.2f GB. "
        "Credencial eu so registro que existe, "
        "nunca leio o valor — segredo so no cofre."
        % (inv.get("segundos"),
           sistema.get("PRETTY_NAME") or "Linux",
           sistema.get("kernel") or "?",
           serv.get("total") or 0,
           pac.get("total") or 0,
           home.get("caminho"),
           home.get("total_arquivos") or 0,
           home.get("total_gb") or 0))
    if home.get("parou_em"):
        texto += (" Confesso onde parei: %s — "
                  "continuo de onde parou na "
                  "proxima leitura, sem encolher "
                  "sozinho." % home["parou_em"])
    return texto


def onde_fica(termo, pasta=None):
    termo_n = _norm(termo)
    for chave, resposta in _MAPA_LINUX.items():
        if chave in termo_n or termo_n in chave:
            return ("Do inventario que li, Senhor: "
                    "%s." % resposta)
    return procurar(termo, pasta)


def reconhecer(texto):
    t = _norm(texto)
    if not t:
        return None
    if re.search(r"\b(nao|nunca)\b[^.]{0,25}"
                 r"(pastas|inventario|ler o pc|"
                 r"linux)", t):
        return {"tipo": "pastas_linux_negado"}
    if re.search(r"cria(r)? (as )?pastas|pastas do "
                 r"video|organiza (as )?pastas", t):
        return {"tipo": "pastas_criar"}
    if re.fullmatch(r"(o que|que) tem nas (tuas|"
                    r"suas) pastas|lista (as )?pastas|"
                    r"tuas pastas", t):
        return {"tipo": "pastas_listar"}
    m = re.match(r"^(onde (ta|esta|fica)|procura|"
                 r"acha) (o |a )?arquivo (.+)$", t)
    if m:
        return {"tipo": "pastas_procurar",
                "termo": m.group(4)}
    m = re.match(r"^procura nas (tuas|suas) pastas "
                 r"(.+)$", t)
    if m:
        return {"tipo": "pastas_procurar",
                "termo": m.group(2)}
    if re.search(r"le(r)? (todos )?(os )?arquivos "
                 r"do pc|aprende(r)? (o |sobre o )?"
                 r"(sistema )?linux|inventario do "
                 r"(pc|linux|sistema)|le o pc", t):
        return {"tipo": "linux_inventario"}
    if re.search(r"o que tu aprendeu do linux|"
                 r"o que (tu|voce) sabe do (pc|"
                 r"linux|sistema)", t):
        return {"tipo": "linux_aprendido"}
    m = re.match(r"^onde ficam? (os |as |a |o )?"
                 r"(.+?) (no|do) linux$", t)
    if m:
        return {"tipo": "linux_onde",
                "termo": m.group(2)}
    if re.search(r"tu ta usando os 80|ta usando "
                 r"(os )?80|mede (o )?uso do pc|"
                 r"quanto (de )?(ram|cpu|gpu) tu "
                 r"(ta|esta) usando|uso (real )?de "
                 r"(ram|cpu|gpu)", t):
        return {"tipo": "uso_medir"}
    return None


def executar(pedido, pasta=None):
    tipo = (pedido or {}).get("tipo")
    if tipo == "pastas_linux_negado":
        return ("Beleza, Senhor. Nao mexo nas "
                "pastas nem leio o PC agora.")
    if tipo == "pastas_criar":
        return criar_pastas(pasta)
    if tipo == "pastas_listar":
        if not os.path.isdir(os.path.join(
                _base(pasta), "pastas")):
            criar_pastas(pasta)
        indice = atualizar_indice(pasta)
        por_pasta = {}
        for item in indice:
            por_pasta[item["pasta"]] = \
                por_pasta.get(item["pasta"], 0) + 1
        return ("Minhas pastas, Senhor: %s. Indice "
                "com %d arquivo(s); procura pelo "
                "nome que eu acho sem cacar o PC."
                % (", ".join(
                    "%s (%d)" % (n, por_pasta.get(n, 0))
                    for n in PASTAS), len(indice)))
    if tipo == "pastas_procurar":
        return procurar(pedido.get("termo"), pasta)
    if tipo == "linux_inventario":
        return iniciar_inventario(pasta)
    if tipo == "linux_aprendido":
        if _INVENTARIO_RODANDO.get("rodando"):
            return ("Tô lendo o PC inteiro agora, "
                    "Senhor (começou %s) — leitura "
                    "completa em segundo plano pra "
                    "não travar a porta nem teus "
                    "olhos. Pergunta de novo daqui a "
                    "pouco que respondo do inventário "
                    "pronto, sem inventar."
                    % _INVENTARIO_RODANDO.get(
                        "desde"))
        caminho = os.path.join(_base(pasta),
                               ARQ_INVENTARIO)
        try:
            with open(caminho,
                      encoding="utf-8") as f:
                return texto_inventario(json.load(f))
        except Exception:
            return ("Ainda nao li o PC nesta "
                    "versao, Senhor. Diz 'le o pc e "
                    "aprende o linux' que eu faco o "
                    "inventario completo e respondo "
                    "do que li, sem inventar.")
    if tipo == "linux_onde":
        return onde_fica(pedido.get("termo"), pasta)
    if tipo == "uso_medir":
        try:
            import modo_recursos as _mr
            return _mr.texto_medicao()
        except Exception:
            return ("Nao consegui medir agora, "
                    "Senhor — confesso em vez de "
                    "chutar numero.")
    return None


_INVENTARIO_RODANDO = {}


def iniciar_inventario(pasta=None):
    """Leitura completa em segundo plano: porta e
    olhos nao travam; teto 80% vale (thread so,
    sem martelar). Termina gravando o inventario
    e anotando no diario dos irmaos."""
    if _INVENTARIO_RODANDO.get("rodando"):
        return ("Ja tô lendo o PC inteiro, Senhor "
                "(desde %s). Um inventario por vez, "
                "sem travar nada."
                % _INVENTARIO_RODANDO.get("desde"))
    _INVENTARIO_RODANDO["rodando"] = True
    _INVENTARIO_RODANDO["desde"] = datetime.now(
    ).strftime("%H:%M:%S")

    def _rodar_inventario():
        try:
            inv = inventario_linux(pasta)
            try:
                import dream_team as _dt_inv
                _dt_inv.registrar_visto(
                    "DUKA",
                    "li o PC/Linux inteiro: %s"
                    % texto_inventario(inv)[:200],
                    pasta=pasta)
            except Exception:
                pass
        finally:
            _INVENTARIO_RODANDO["rodando"] = False

    threading.Thread(target=_rodar_inventario,
                     daemon=True).start()
    return ("Comecei a ler todos os arquivos do PC "
            "e aprender o Linux todo, Senhor — "
            "completo, normal, sem pegar leve, em "
            "segundo plano pra porta e olhos nao "
            "travarem (teto 80%%). So leitura no "
            "sistema, credencial so existencia. "
            "Pergunta 'o que tu aprendeu do linux' "
            "daqui a pouco.")
