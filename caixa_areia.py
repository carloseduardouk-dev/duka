# caixa_areia.py — Ultron v7.2.8
# Caixa de areia leve pra testar skill/script novo antes
# de rodar de verdade. Ideia surrupiada do AIO Sandbox
# (reel @editor_cyborg) COM CREDITO, sem Docker pesado
# nem computador virtual: no PC do Carlos (8 GB) e no
# servidor da casa (4 GB) isso nao cabe.
#
# Como isola, do mais forte pro mais leve:
# 1. bwrap (bubblewrap), se existir: sistema so leitura,
#    home de mentira, so a pasta da areia gravavel, rede
#    desligada (--unshare-net), sem acesso as chaves.
# 2. unshare -rn (namespace de usuario+rede): rede
#    desligada de verdade, home/TMPDIR dentro da areia.
# 3. Nenhum dos dois: NAO testa e confessa. Rede ligada
#    "na confianca" nao e caixa de areia.
# Sempre: ambiente minimo sem chave/token/senha, sem
# sudo, teto de tempo, teto de arquivo/saida, pasta
# isolada apagada no fim, relatorio simples do que
# aconteceu (codigo, tempo, arquivos criados, saida).
# Testar na areia NAO aprova nada: rodar de verdade
# continua pedindo a aprovacao explicita do Carlos, e
# script bloqueado na leitura estatica (sudo, sistema,
# apagar, credencial, desligar) nem na areia entra.
# Sem Qt aqui (nucleo testavel sozinho).
import os
import shutil
import subprocess
import sys
import tempfile
import time

TIMEOUT_AREIA_S = 15
MAX_SAIDA_CHARS = 2000
MAX_ARQUIVO_MB = 10


def _metodos_isolamento():
    """[(metodo, caminho)] do mais forte pro mais leve,
    so os que existem de verdade neste PC. Se o bwrap
    existir mas nao conseguir montar (kernel/apparmor),
    o teste cai pro unshare e o relatorio confessa."""
    metodos = []
    bwrap = shutil.which("bwrap")
    if bwrap:
        metodos.append(("bwrap", bwrap))
    unshare = shutil.which("unshare")
    if unshare:
        metodos.append(("unshare", unshare))
    return metodos


def _metodo_isolamento():
    metodos = _metodos_isolamento()
    return metodos[0] if metodos else (None, "")


def _comando_isolado(metodo, ferramenta, comando, areia):
    """Monta o comando isolado. Rede desligada nos dois
    caminhos; na areia so a propria pasta e gravavel."""
    if metodo == "bwrap":
        return [
            ferramenta,
            "--unshare-net", "--unshare-pid",
            "--die-with-parent",
            "--ro-bind", "/usr", "/usr",
            "--ro-bind", "/lib", "/lib",
            "--ro-bind-try", "/lib64", "/lib64",
            "--ro-bind-try", "/bin", "/bin",
            "--ro-bind-try", "/sbin", "/sbin",
            "--ro-bind-try", "/etc", "/etc",
            "--proc", "/proc",
            "--dev", "/dev",
            "--bind", areia, areia,
            "--chdir", areia,
            "--setenv", "HOME", areia,
            "--setenv", "TMPDIR", areia,
        ] + comando
    # unshare: namespace de usuario + rede nova e vazia
    # (sem interface: nem DNS, nem internet, nem LAN).
    return [ferramenta, "-rn"] + comando


def _limites():
    """Tetos de recurso no processo filho (best-effort)."""
    try:
        import resource
        resource.setrlimit(
            resource.RLIMIT_CPU,
            (TIMEOUT_AREIA_S + 2, TIMEOUT_AREIA_S + 5))
        teto = MAX_ARQUIVO_MB * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_FSIZE, (teto, teto))
        resource.setrlimit(resource.RLIMIT_NOFILE, (128, 128))
    except Exception:
        pass


def _inventario(areia):
    """{rel: tamanho} dos arquivos dentro da areia."""
    achados = {}
    for raiz, _dirs, nomes in os.walk(areia):
        for nome in nomes:
            caminho = os.path.join(raiz, nome)
            try:
                rel = os.path.relpath(caminho, areia)
                achados[rel] = os.path.getsize(caminho)
            except Exception:
                continue
    return achados


def testar_script(caminho_script, interpretador=None,
                  timeout=TIMEOUT_AREIA_S):
    """Testa UMA copia do script na areia. (ok, relatorio)

    ok=True quer dizer "o teste rodou e terminou" — nao
    quer dizer "script aprovado". O relatorio e texto
    simples pro Carlos decidir; aprovacao pra rodar de
    verdade continua sendo outro passo, explicito.
    """
    caminho_script = str(caminho_script or "")
    if not os.path.isfile(caminho_script):
        return False, ("Nao achei esse script pra testar, "
                       "Carlos. Nada rodou.")
    metodos = _metodos_isolamento()
    if not metodos:
        return False, (
            "Nao testei, Senhor: neste PC nao achei nem "
            "bwrap nem unshare pra desligar a rede de "
            "verdade, e caixa de areia com rede ligada na "
            "confianca nao e areia. O script continua em "
            "quarentena, sem rodar.")
    comando_base = list(interpretador or [sys.executable])
    if not comando_base or not comando_base[0]:
        return False, ("O interpretador desse script nao "
                       "esta instalado neste PC. Nao testei.")
    nome = os.path.basename(caminho_script)
    areia = tempfile.mkdtemp(prefix="ultron-areia-")
    inicio = time.time()
    try:
        # Copia SO o script pra areia: nada de chave,
        # memoria, diario ou arquivo do Carlos junto.
        copia = os.path.join(areia, nome)
        shutil.copyfile(caminho_script, copia)
        try:
            os.chmod(copia, 0o600)
        except Exception:
            pass
        antes = _inventario(areia)
        ambiente = {
            "PATH": "/usr/bin:/bin",
            "HOME": areia,
            "TMPDIR": areia,
            "LANG": os.environ.get("LANG", "C.UTF-8"),
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        estourou = False
        codigo = None
        saida = ""
        metodo_usado = None
        try:
            for metodo, ferramenta in metodos:
                comando = _comando_isolado(
                    metodo, ferramenta,
                    comando_base + [copia], areia)
                proc = subprocess.run(
                    comando, cwd=areia, env=ambiente,
                    capture_output=True, text=True,
                    timeout=timeout, preexec_fn=_limites)
                bruto = (proc.stdout or "") + (proc.stderr or "")
                # Lancador que nem montou a areia (bwrap:
                # .../unshare: ...) nao e o script rodando:
                # tenta o proximo metodo, sem fingir teste.
                if proc.returncode != 0 and bruto.strip(
                ).startswith((metodo + ":", "bwrap:",
                               "unshare:")):
                    continue
                metodo_usado = metodo
                codigo = proc.returncode
                saida = bruto[:MAX_SAIDA_CHARS]
                break
            if metodo_usado is None:
                return False, (
                    "Nao testei, Senhor: tentei montar a "
                    "caixa de areia (%s) e o sistema nao "
                    "deixou. Nada rodou e o script continua "
                    "em quarentena."
                    % " e ".join(m for m, _f in metodos))
        except subprocess.TimeoutExpired as exc:
            estourou = True
            codigo = None
            bruto = (exc.stdout or b"") + (exc.stderr or b"")
            if isinstance(bruto, bytes):
                bruto = bruto.decode("utf-8", "replace")
            saida = str(bruto)[:MAX_SAIDA_CHARS]
        except Exception as exc:
            return False, (
                "Nao consegui montar a caixa de areia (%s). "
                "Nada rodou de verdade e o script segue em "
                "quarentena." % type(exc).__name__)
        depois = _inventario(areia)
        criados = sorted(
            rel for rel in depois
            if rel not in antes
            or depois[rel] != antes.get(rel))
        segundos = time.time() - inicio
        linhas = [
            "Teste na caixa de areia: \"%s\"" % nome,
            "Isolamento: %s, rede desligada, sem chaves, "
            "sem sudo, pasta isolada (apagada no fim)."
            % ("bubblewrap" if metodo_usado == "bwrap"
               else "namespace de rede"),
        ]
        if estourou:
            linhas.append(
                "Resultado: passou de %d segundos e eu "
                "parei o teste. Script que nao termina "
                "sozinho e mau sinal." % timeout)
        else:
            linhas.append(
                "Resultado: terminou em %.1f s com codigo "
                "%d%s." % (
                    segundos, codigo,
                    " (sem erro)" if codigo == 0
                    else " (com erro — ve a saida abaixo)"))
        if criados:
            linhas.append(
                "Arquivos que ele criou/alterou na areia: "
                "%s." % ", ".join(
                    "%s (%d bytes)" % (rel, depois[rel])
                    for rel in criados[:8]))
        else:
            linhas.append(
                "Arquivos: nao criou nem alterou nada na "
                "areia.")
        linhas.append("Saida dele:\n%s"
                      % (saida.strip() or "(sem saida)"))
        linhas.append(
            "Isso ajuda voce a decidir, mas nao e "
            "garantia: areia leve nao e computador "
            "virtual. Rodar de verdade continua pedindo "
            "sua aprovacao explicita, um por um.")
        return True, "\n".join(linhas)
    finally:
        # A areia inteira some no fim: o que o script fez
        # la dentro nao fica no PC do Carlos.
        shutil.rmtree(areia, ignore_errors=True)
