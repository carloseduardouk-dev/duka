# otimizacao_windows.py — Ultron v7.8.8
# Otimizacao do Windows dentro do Ultron
# (pedido do Senhor, aproveitando as ideias
# boas do 1.bat dele da pasta PROGRAMAS do
# OneDrive, lido como texto e NUNCA executado
# direto): catalogo FECHADO de acoes oficiais
# do proprio Windows, cada uma com
# confirmacao de 2 cliques na tela (o 1o arma
# mostrando o que faz, se pede admin e se
# pede reiniciar; o 2o executa), progresso por
# etapa, frases curtas, sucesso so com codigo
# de saida conferido e Diario honesto so com
# metadado (modo_vivo.registrar, se houver
# servico de pe).
#
# O que ficou FORA de proposito (nao entra,
# nao baixa, nao executa): ativador de
# Office/Windows, serial de antivirus,
# atualizador de driver de terceiro, tweaks
# em massa de registro e desativar
# servico/telemetria. Servico e
# inicializacao aqui sao SO listar.
#
# Antes de acao que mexe (limpeza, reset de
# rede, SFC, DISM, CHKDSK agendar, winget) a
# tela oferece criar ponto de restauracao
# primeiro; se o ponto falhar, confessa e
# pergunta se continua sem ele. Desfazer,
# quando da, e o ponto de restauracao
# (rstrui); temporario apagado nao volta e a
# tela diz isso antes.
#
# Admin so quando precisa: detecta elevacao
# (ctypes IsUserAnAdmin); sem admin, so
# aquele comando relanca elevado via
# PowerShell Start-Process -Verb RunAs,
# confessando o UAC (o Senhor confirma na
# janela do Windows; negou, nada roda).
# No Linux nada executa: confessa "isso e do
# Windows, Senhor".
#
# Executor/elevador/abridor sao injetaveis
# pra teste com fakes, sem rodar comando
# real do sistema nos testes.
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from datetime import datetime

TEXTO_LINUX = (
    "Isso é do Windows, Senhor — aqui no "
    "Linux eu não executo nada disso. No "
    "Ultron instalado no Windows, a tela "
    "Otimizar Windows cuida com 2 cliques "
    "por ação.")

# -------------------------------------------------
# Catalogo fechado (14 itens; CHKDSK em dois
# botoes: so leitura e agendar /f).
# campos: id, titulo, descricao (curta, pra
# armar), admin, reiniciar, mexe (oferece
# ponto antes), longo, reforcada.
# -------------------------------------------------
CATALOGO = [
    {"id": "ponto_restauracao",
     "titulo": "Ponto de restauração",
     "descricao": "Cria um ponto pra voltar "
                  "atrás se algo der errado. "
                  "É o desfazer das outras "
                  "ações.",
     "admin": True, "reiniciar": False,
     "mexe": False},
    {"id": "limpeza",
     "titulo": "Limpeza de temporários",
     "descricao": "Apaga temporário velho "
                  "(mais de 1 dia), cache do "
                  "Windows Update e de "
                  "miniaturas, e o conteúdo "
                  "do CrashDumps, do WER "
                  "ReportArchive e do cache "
                  "de shaders NVIDIA "
                  "(DXCache) — só o conteúdo, "
                  "nunca a pasta; arquivo em "
                  "uso eu pulo. Atenção: com "
                  "o DXCache limpo, na "
                  "primeira abertura o jogo "
                  "recompila os shaders e "
                  "pode demorar um pouco. "
                  "Apagado não volta. Conto "
                  "arquivos e MB por pasta, "
                  "de verdade.",
     "admin": False, "reiniciar": False,
     "mexe": True},
    {"id": "cleanmgr",
     "titulo": "Limpeza de Disco oficial",
     "descricao": "Abre a Limpeza de Disco "
                  "do próprio Windows "
                  "(cleanmgr). O senhor "
                  "escolhe lá o que limpar.",
     "admin": False, "reiniciar": False,
     "mexe": False},
    {"id": "sfc",
     "titulo": "SFC /scannow",
     "descricao": "Confere e conserta "
                  "arquivo do sistema "
                  "corrompido. Pode demorar "
                  "bastante, Senhor.",
     "admin": True, "reiniciar": False,
     "mexe": True, "longo": True},
    {"id": "dism",
     "titulo": "DISM RestoreHealth",
     "descricao": "Conserta a imagem do "
                  "Windows que o SFC usa. "
                  "Pode demorar e usar a "
                  "internet.",
     "admin": True, "reiniciar": False,
     "mexe": True, "longo": True},
    {"id": "reset_rede",
     "titulo": "Reset de rede",
     "descricao": "Limpa o cache DNS e "
                  "reseta Winsock e IP. "
                  "Depois precisa reiniciar "
                  "pra valer.",
     "admin": True, "reiniciar": True,
     "mexe": True},
    {"id": "info",
     "titulo": "Info do sistema e rede",
     "descricao": "Só leitura: resumo do "
                  "Windows, memória e IP. "
                  "Não mexe em nada.",
     "admin": False, "reiniciar": False,
     "mexe": False},
    {"id": "backup_drivers",
     "titulo": "Backup de drivers",
     "descricao": "Exporta os drivers pra "
                  "Documentos, numa pasta "
                  "com a data de hoje. "
                  "Nada é instalado.",
     "admin": True, "reiniciar": False,
     "mexe": False},
    {"id": "inicializacao",
     "titulo": "Programas de inicialização",
     "descricao": "Só lista o que abre "
                  "junto com o Windows e "
                  "abre o Gerenciador de "
                  "Tarefas. Não desativo "
                  "nada sozinho.",
     "admin": False, "reiniciar": False,
     "mexe": False},
    {"id": "servicos",
     "titulo": "Serviços principais",
     "descricao": "Só lista os serviços "
                  "principais e o estado "
                  "deles. Nunca desativo "
                  "serviço, Senhor.",
     "admin": False, "reiniciar": False,
     "mexe": False},
    {"id": "chkdsk_leitura",
     "titulo": "CHKDSK só leitura",
     "descricao": "Confere o disco sem "
                  "consertar nada "
                  "(chkdsk sem /f).",
     "admin": True, "reiniciar": False,
     "mexe": False, "longo": True},
    {"id": "chkdsk_agendar",
     "titulo": "CHKDSK agendar /f",
     "descricao": "Agenda o conserto do "
                  "disco pro próximo "
                  "reinício. Demora no "
                  "boot e não dá pra usar "
                  "o PC durante. Confirmação "
                  "reforçada, Senhor.",
     "admin": True, "reiniciar": True,
     "mexe": True, "reforcada": True},
    {"id": "winget",
     "titulo": "Atualizar programas (winget)",
     "descricao": "Atualiza os programas "
                  "pelo winget oficial "
                  "(winget upgrade --all). "
                  "Algum pode pedir sua "
                  "permissão no caminho.",
     "admin": False, "reiniciar": False,
     "mexe": True, "longo": True},
    {"id": "memoria",
     "titulo": "Diagnóstico de memória",
     "descricao": "Abre o diagnóstico de "
                  "memória do Windows "
                  "(mdsched). Ele pergunta "
                  "se reinicia agora ou "
                  "depois.",
     "admin": False, "reiniciar": True,
     "mexe": False},
    {"id": "restaurar",
     "titulo": "Restauração do Sistema",
     "descricao": "Abre a Restauração do "
                  "Sistema (rstrui) pra "
                  "voltar a um ponto "
                  "anterior. É o desfazer.",
     "admin": False, "reiniciar": True,
     "mexe": False},
]

_POR_ID = {a["id"]: a for a in CATALOGO}


def catalogo():
    """Copia do catalogo fechado."""
    return [dict(a) for a in CATALOGO]


def acao(acao_id):
    item = _POR_ID.get(str(acao_id or ""))
    return dict(item) if item else None


def eh_windows(plataforma=None):
    return (plataforma or sys.platform) == "win32"


def eh_admin():
    """Elevacao de verdade (Windows). Fora do
    Windows ou sem conseguir conferir: False
    honesto."""
    if not eh_windows():
        return False
    try:
        import ctypes
        return bool(
            ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def texto_armar(acao_id, plataforma=None,
                admin=None):
    """O que o 1o clique mostra: o que faz,
    admin, reiniciar, ponto antes."""
    item = acao(acao_id)
    if item is None:
        return "Essa ação eu não conheço, Senhor."
    if not eh_windows(plataforma):
        return TEXTO_LINUX
    partes = [item["descricao"]]
    if item.get("admin"):
        if admin is None:
            admin = eh_admin()
        partes.append(
            "Pede admin: já estou como admin."
            if admin else
            "Pede admin: o Windows vai pedir "
            "sua permissão (UAC) — negou, "
            "nada roda.")
    else:
        partes.append("Sem admin.")
    if item.get("reiniciar"):
        partes.append("Pode pedir reiniciar.")
    if item.get("mexe"):
        partes.append(
            "Antes, ofereço criar um ponto "
            "de restauração.")
    if item.get("longo"):
        partes.append("Pode demorar, Senhor.")
    partes.append(
        "Clique de novo pra executar, "
        "Senhor.")
    return " ".join(partes)


# -------------------------------------------------
# Executor padrao (injetavel nos testes)
# -------------------------------------------------
def _decodificar(bruto):
    if bruto is None:
        return ""
    if isinstance(bruto, str):
        return bruto
    for cod in ("utf-8", "cp850", "cp1252"):
        try:
            return bruto.decode(cod)
        except Exception:
            continue
    return bruto.decode("utf-8", "replace")


def _executar_padrao(cmd, timeout=None,
                     entrada=None):
    """(codigo, saida). Sem shell: lista
    fechada do catalogo, nunca texto livre."""
    try:
        proc = subprocess.run(
            list(cmd), input=(
                entrada.encode("utf-8")
                if entrada else None),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=timeout or 600)
        return proc.returncode, _decodificar(
            proc.stdout)
    except subprocess.TimeoutExpired as exc:
        return 124, _decodificar(exc.output)
    except FileNotFoundError:
        return 127, "comando não encontrado"
    except Exception as exc:
        return 1, "%s: %s" % (
            type(exc).__name__, str(exc)[:160])


def _abrir_padrao(cmd):
    """Abre programa oficial (GUI) sem travar:
    sucesso e o processo ter subido."""
    try:
        proc = subprocess.Popen(
            list(cmd),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        return 127, "programa não encontrado"
    except Exception as exc:
        return 1, "%s: %s" % (
            type(exc).__name__, str(exc)[:160])
    time.sleep(0.4)
    codigo = proc.poll()
    if codigo is None:
        return 0, "aberto"
    return codigo, "fechou na abertura"


def _aspas_ps(texto):
    return "'" + str(texto).replace(
        "'", "''") + "'"


def montar_comando_elevado(cmd, arquivo_saida,
                           entrada=None):
    """PowerShell que relanca SO este comando
    elevado (UAC), espera, devolve o codigo
    de saida e guarda a saida em arquivo
    (Start-Process com RunAs nao captura
    stdout direto). Funcao pura: testavel
    sem Windows."""
    alvo = " ".join(_aspas_ps(p) for p in cmd)
    interno = "& %s *> %s; exit $LASTEXITCODE" % (
        alvo, _aspas_ps(arquivo_saida))
    if entrada:
        linhas = ",".join(
            _aspas_ps(l) for l in
            str(entrada).splitlines() if l)
        interno = "%s | %s" % (linhas, interno)
    externo = (
        "$p = Start-Process -FilePath "
        "'powershell.exe' -ArgumentList "
        "'-NoProfile','-Command',%s "
        "-Verb RunAs -Wait -PassThru; "
        "exit $p.ExitCode" % _aspas_ps(interno))
    return ["powershell", "-NoProfile",
            "-Command", externo]


def _elevar_padrao(cmd, timeout=None,
                   entrada=None):
    arquivo = os.path.join(
        tempfile.gettempdir(),
        "ultron-elevado-%d.txt" % os.getpid())
    try:
        codigo, saida = _executar_padrao(
            montar_comando_elevado(
                cmd, arquivo, entrada=entrada),
            timeout=timeout)
        texto = ""
        try:
            with open(arquivo, "rb") as f:
                texto = _decodificar(f.read())
        except Exception:
            pass
        return codigo, (texto or saida)
    finally:
        try:
            os.remove(arquivo)
        except Exception:
            pass


def _uac_negado(codigo, saida):
    t = str(saida or "").lower()
    return ("cancel" in t and (
        "user" in t or "usu" in t)) or \
        "1223" in t or "0x800704c7" in t


# -------------------------------------------------
# Diario honesto: so metadado
# -------------------------------------------------
def _registrar_diario(texto, registrador=None):
    """modo_vivo.registrar se houver servico
    de pe; nunca cria servico nem grava
    caminho com nome do usuario."""
    try:
        if registrador is not None:
            registrador(
                "otimizacao_windows", texto,
                motivo="pedido do Senhor na "
                       "tela Otimizar Windows, "
                       "2 cliques")
            return True
        mv = sys.modules.get("modo_vivo")
        servico = getattr(mv, "_servico", None) \
            if mv else None
        if servico is not None and hasattr(
                servico, "registrar"):
            servico.registrar(
                "otimizacao_windows", texto,
                motivo="pedido do Senhor na "
                       "tela Otimizar Windows, "
                       "2 cliques")
            return True
    except Exception:
        pass
    return False


# -------------------------------------------------
# Limpeza de temporarios (contagem conferida)
# -------------------------------------------------
def pastas_limpeza_padrao(ambiente=None):
    """Pastas da limpeza, cada uma com
    rotulo (pro resultado por pasta),
    padroes|None e idade minima propria.
    So temporario/cache/relatorio
    regeneravel; nunca pasta do usuario.
    As 3 do reel do Fortleko (pedido do
    Senhor 21/12): CrashDumps (relatorio
    de programa que travou), WER
    ReportArchive (relatorio de erro do
    Windows) e NVIDIA DXCache (cache de
    shaders; jogo recompila na 1a
    abertura) — nessas sai o conteudo
    todo, sem idade minima; nas de
    temporario segue so o velho (>1 dia).
    """
    env = ambiente if ambiente is not None \
        else os.environ
    pastas = []

    def junta(pasta, rotulo, padroes=None,
              idade=None):
        if pasta:
            pastas.append({
                "pasta": pasta, "rotulo": rotulo,
                "padroes": padroes,
                "idade_minima_seg": idade})

    junta(env.get("TEMP") or env.get("TMP"),
          "Temporários (TEMP)")
    raiz = env.get("SystemRoot") or env.get(
        "WINDIR") or r"C:\Windows"
    junta(os.path.join(raiz, "Temp"),
          r"Windows\Temp")
    junta(os.path.join(
        raiz, "SoftwareDistribution",
        "Download"), "Cache do Windows Update")
    local = env.get("LOCALAPPDATA")
    if local:
        junta(os.path.join(
            local, "Microsoft", "Windows",
            "Explorer"), "Miniaturas",
            padroes=("thumbcache_*.db",
                     "iconcache_*.db"))
        junta(os.path.join(local, "CrashDumps"),
              "CrashDumps", idade=0)
        junta(os.path.join(
            local, "NVIDIA", "DXCache"),
            "NVIDIA DXCache", idade=0)
    programdata = env.get("ProgramData") or \
        r"C:\ProgramData"
    junta(os.path.join(
        programdata, "Microsoft", "Windows",
        "WER", "ReportArchive"),
        "WER ReportArchive", idade=0)
    return pastas


def limpar_temporarios(pastas=None,
                       idade_minima_seg=86400,
                       agora_ts=None,
                       progresso=None):
    """Apaga so o CONTEUDO das pastas dadas
    (arquivo velho >1 dia por padrao; pasta
    com idade propria 0 sai inteira).
    Nunca apaga a pasta em si nem arquivo
    recente onde a idade vale. Arquivo
    travado/em uso ou sem permissao e
    pulado sem travar o resto. Subpasta que
    ficou vazia sai; a raiz nunca. Conta o
    que saiu de verdade (conferido no
    disco), por pasta e no total."""
    agora = agora_ts if agora_ts is not None \
        else time.time()
    resultado = {"arquivos": 0, "bytes": 0,
                 "pulados": 0, "recentes": 0,
                 "pastas": 0, "por_pasta": []}
    for entrada in (pastas or []):
        if isinstance(entrada, dict):
            pasta = entrada.get("pasta")
            padroes = entrada.get("padroes")
            rotulo = entrada.get("rotulo") or \
                os.path.basename(
                    str(pasta or "").rstrip(
                        "/\\")) or "Pasta"
            idade = entrada.get(
                "idade_minima_seg")
            if idade is None:
                idade = idade_minima_seg
        else:
            pasta, padroes = entrada
            rotulo = os.path.basename(
                str(pasta or "").rstrip(
                    "/\\")) or "Pasta"
            idade = idade_minima_seg
        por = {"rotulo": rotulo, "arquivos": 0,
               "bytes": 0, "pulados": 0,
               "recentes": 0, "existe": False}
        resultado["por_pasta"].append(por)
        if not pasta or not os.path.isdir(pasta):
            continue
        por["existe"] = True
        resultado["pastas"] += 1
        if progresso:
            progresso("Limpando %s, Senhor…"
                      % rotulo)
        for raiz, _dirs, arquivos in os.walk(
                pasta):
            for nome in arquivos:
                if padroes and not any(
                        _casa_padrao(nome, p)
                        for p in padroes):
                    continue
                caminho = os.path.join(raiz, nome)
                try:
                    info = os.lstat(caminho)
                except Exception:
                    por["pulados"] += 1
                    continue
                if agora - info.st_mtime < idade:
                    por["recentes"] += 1
                    continue
                tamanho = info.st_size
                try:
                    os.remove(caminho)
                except Exception:
                    por["pulados"] += 1
                    continue
                if os.path.exists(caminho):
                    por["pulados"] += 1
                    continue
                por["arquivos"] += 1
                por["bytes"] += tamanho
        # Subpasta vazia sai (de baixo pra
        # cima); a raiz nunca, e subpasta com
        # arquivo travado/recente fica.
        for raiz, dirs, _arq in os.walk(
                pasta, topdown=False):
            if os.path.abspath(raiz) == \
                    os.path.abspath(pasta):
                continue
            try:
                os.rmdir(raiz)
            except Exception:
                pass
        por["mb"] = round(
            por["bytes"] / (1024.0 * 1024.0), 2)
        for chave in ("arquivos", "bytes",
                      "pulados", "recentes"):
            resultado[chave] += por[chave]
    for por in resultado["por_pasta"]:
        por.setdefault("mb", 0.0)
    resultado["mb"] = round(
        resultado["bytes"] / (1024.0 * 1024.0),
        2)
    return resultado


def _casa_padrao(nome, padrao):
    import fnmatch
    return fnmatch.fnmatch(
        nome.lower(), padrao.lower())


# -------------------------------------------------
# Etapas de cada acao (catalogo fechado)
# -------------------------------------------------
_PS = ["powershell", "-NoProfile",
       "-ExecutionPolicy", "Bypass", "-Command"]

_SERVICOS_PRINCIPAIS = (
    "wuauserv", "BITS", "WinDefend", "Spooler",
    "WSearch", "SysMain", "AudioSrv", "Dhcp",
    "Dnscache", "EventLog", "Schedule",
    "LanmanServer", "ProfSvc", "UserManager",
    "Themes", "W32Time")


def _etapas(acao_id, destino_drivers=None):
    """Lista de etapas: dict com rotulo, tipo
    (comando/abrir/limpeza/winget/info),
    cmd, admin, timeout, entrada."""
    if acao_id == "ponto_restauracao":
        script = (
            "Enable-ComputerRestore -Drive "
            "$env:SystemDrive; "
            "Checkpoint-Computer -Description "
            "'Ultron v7.9.4' -RestorePointType "
            "MODIFY_SETTINGS; "
            "exit $LASTEXITCODE")
        return [{"rotulo": "Criando o ponto, "
                           "Senhor…",
                 "tipo": "comando",
                 "cmd": _PS + [script],
                 "admin": True, "timeout": 900}]
    if acao_id == "limpeza":
        return [{"rotulo": "Limpando "
                           "temporários, "
                           "Senhor…",
                 "tipo": "limpeza"}]
    if acao_id == "cleanmgr":
        return [{"rotulo": "Abrindo a Limpeza "
                           "de Disco, Senhor…",
                 "tipo": "abrir",
                 "cmd": ["cleanmgr.exe"]}]
    if acao_id == "sfc":
        return [{"rotulo": "SFC conferindo o "
                           "sistema — pode "
                           "demorar, Senhor…",
                 "tipo": "comando",
                 "cmd": ["sfc", "/scannow"],
                 "admin": True, "timeout": 7200}]
    if acao_id == "dism":
        return [{"rotulo": "DISM consertando a "
                           "imagem — pode "
                           "demorar, Senhor…",
                 "tipo": "comando",
                 "cmd": ["dism", "/Online",
                         "/Cleanup-Image",
                         "/RestoreHealth"],
                 "admin": True, "timeout": 7200}]
    if acao_id == "reset_rede":
        script = (
            "netsh winsock reset; "
            "$a = $LASTEXITCODE; "
            "netsh int ip reset; "
            "$b = $LASTEXITCODE; "
            "if ($a -ne 0 -or $b -ne 0) "
            "{ exit 1 }")
        return [
            {"rotulo": "Limpando o cache DNS, "
                       "Senhor…",
             "tipo": "comando",
             "cmd": ["ipconfig", "/flushdns"],
             "timeout": 120},
            {"rotulo": "Resetando Winsock e "
                       "IP, Senhor…",
             "tipo": "comando",
             "cmd": _PS + [script],
             "admin": True, "timeout": 600}]
    if acao_id == "info":
        return [
            {"rotulo": "Lendo o sistema, "
                       "Senhor…",
             "tipo": "comando",
             "cmd": ["systeminfo"],
             "timeout": 300},
            {"rotulo": "Lendo a rede, Senhor…",
             "tipo": "comando",
             "cmd": ["ipconfig"],
             "timeout": 120}]
    if acao_id == "backup_drivers":
        return [{"rotulo": "Exportando os "
                           "drivers, Senhor…",
                 "tipo": "comando",
                 "cmd": ["pnputil",
                         "/export-driver", "*",
                         destino_drivers or ""],
                 "admin": True, "timeout": 1800}]
    if acao_id == "inicializacao":
        script = (
            "Get-CimInstance "
            "Win32_StartupCommand | "
            "ForEach-Object { $_.Name }")
        return [
            {"rotulo": "Listando a "
                       "inicialização, "
                       "Senhor…",
             "tipo": "comando",
             "cmd": _PS + [script],
             "timeout": 300},
            {"rotulo": "Abrindo o Gerenciador "
                       "de Tarefas, Senhor…",
             "tipo": "abrir",
             "cmd": ["taskmgr.exe", "/0",
                     "/startup"]}]
    if acao_id == "servicos":
        nomes = ",".join(
            _aspas_ps(n)
            for n in _SERVICOS_PRINCIPAIS)
        script = (
            "Get-Service -Name %s "
            "-ErrorAction SilentlyContinue | "
            "ForEach-Object { "
            "\"$($_.Name)=$($_.Status)\" }"
            % nomes)
        return [{"rotulo": "Listando os "
                           "serviços, Senhor…",
                 "tipo": "comando",
                 "cmd": _PS + [script],
                 "timeout": 300}]
    if acao_id == "chkdsk_leitura":
        return [{"rotulo": "CHKDSK só lendo o "
                           "disco — pode "
                           "demorar, Senhor…",
                 "tipo": "comando",
                 "cmd": ["chkdsk"],
                 "admin": True, "timeout": 7200}]
    if acao_id == "chkdsk_agendar":
        return [{"rotulo": "Agendando o CHKDSK "
                           "/f, Senhor…",
                 "tipo": "comando",
                 "cmd": ["chkdsk", "/f"],
                 "admin": True, "timeout": 600,
                 "entrada": "S\nY\n"}]
    if acao_id == "winget":
        return [{"rotulo": "Atualizando pelo "
                           "winget — pode "
                           "demorar, Senhor…",
                 "tipo": "winget",
                 "cmd": ["winget", "upgrade",
                         "--all",
                         "--accept-source-"
                         "agreements",
                         "--accept-package-"
                         "agreements",
                         "--disable-"
                         "interactivity"],
                 "timeout": 7200}]
    if acao_id == "memoria":
        return [{"rotulo": "Abrindo o "
                           "diagnóstico de "
                           "memória, Senhor…",
                 "tipo": "abrir",
                 "cmd": ["mdsched.exe"]}]
    if acao_id == "restaurar":
        return [{"rotulo": "Abrindo a "
                           "Restauração do "
                           "Sistema, Senhor…",
                 "tipo": "abrir",
                 "cmd": ["rstrui.exe"]}]
    return []


def destino_drivers_padrao(agora=None,
                           ambiente=None):
    env = ambiente if ambiente is not None \
        else os.environ
    perfil = env.get("USERPROFILE") or \
        os.path.expanduser("~")
    quando = agora or datetime.now()
    return os.path.join(
        perfil, "Documents",
        "Ultron-Drivers-%s"
        % quando.strftime("%Y-%m-%d"))


# -------------------------------------------------
# Resumos curtos da saida (so o util)
# -------------------------------------------------
def _resumo_info(saida_sistema, saida_rede):
    linhas = []
    chaves = (
        ("host", ("host name", "nome do host")),
        ("sistema", ("os name", "nome do so",
                     "nome do sistema")),
        ("versao", ("os version", "versão do so",
                    "versao do so")),
        ("memoria", ("total physical memory",
                     "memória física total",
                     "memoria fisica total")))
    achados = {}
    for linha in str(saida_sistema or ""
                     ).splitlines():
        if ":" not in linha:
            continue
        chave, valor = linha.split(":", 1)
        chave = chave.strip().lower()
        for nome, apelidos in chaves:
            if chave in apelidos and \
                    nome not in achados:
                achados[nome] = valor.strip()
    rotulos = {"host": "PC", "sistema": "Sistema",
               "versao": "Versão",
               "memoria": "Memória"}
    for nome in ("host", "sistema", "versao",
                 "memoria"):
        if achados.get(nome):
            linhas.append("%s: %s" % (
                rotulos[nome], achados[nome][:80]))
    ips = re.findall(
        r"IPv4[^:]*:\s*([0-9.]+)",
        str(saida_rede or ""))
    if ips:
        linhas.append("IP: %s" % ", ".join(
            ips[:3]))
    return linhas


def _resumo_lista(saida, limite=12):
    itens = [l.strip() for l in
             str(saida or "").splitlines()
             if l.strip()]
    linhas = itens[:limite]
    if len(itens) > limite:
        linhas.append("… e mais %d, Senhor."
                      % (len(itens) - limite))
    return linhas


def _frase_final(acao_id, ok, detalhes):
    if not ok:
        return ("Não deu certo, Senhor — "
                "confessei o motivo aí embaixo "
                "e nada ficou pela metade sem "
                "aviso.")
    frases = {
        "ponto_restauracao":
            "Ponto de restauração criado, "
            "Senhor. É o seu desfazer.",
        "cleanmgr":
            "Abri a Limpeza de Disco oficial, "
            "Senhor — escolha lá o que "
            "limpar.",
        "sfc":
            "SFC terminou, Senhor. O "
            "resultado dele está aí embaixo.",
        "dism":
            "DISM terminou, Senhor.",
        "reset_rede":
            "Rede resetada, Senhor. "
            "Reinicie pra valer.",
        "info":
            "Info lida, Senhor — só leitura, "
            "nada mexido.",
        "inicializacao":
            "Listei a inicialização, Senhor "
            "— não desativei nada. O "
            "Gerenciador de Tarefas abriu "
            "na aba certa.",
        "servicos":
            "Serviços listados, Senhor — "
            "não desativei nenhum.",
        "chkdsk_leitura":
            "CHKDSK só leitura terminou, "
            "Senhor — nada consertado nem "
            "mexido.",
        "chkdsk_agendar":
            "CHKDSK /f agendado, Senhor. "
            "No próximo reinício ele "
            "confere e conserta — demora "
            "no boot.",
        "winget":
            "Winget terminou, Senhor.",
        "memoria":
            "Abri o diagnóstico de memória, "
            "Senhor — ele pergunta se "
            "reinicia agora ou depois.",
        "restaurar":
            "Abri a Restauração do Sistema, "
            "Senhor — escolha o ponto lá.",
    }
    return frases.get(
        acao_id, "Pronto, Senhor.")


# -------------------------------------------------
# Execucao (2 cliques: confirmado obrigatorio)
# -------------------------------------------------
def executar_acao(acao_id, confirmado=False,
                  reforco=False,
                  criar_ponto_antes=False,
                  sem_ponto_confirmado=False,
                  plataforma=None, admin=None,
                  executor=None, elevador=None,
                  abridor=None, progresso=None,
                  registrador=None,
                  pastas=None, destino=None,
                  achar_programa=None):
    """Roda UMA acao do catalogo fechado.

    Sem confirmado=True (o 2o clique) nao
    executa nada: devolve o texto de armar.
    CHKDSK agendar exige tambem reforco=True.
    Acao que mexe + criar_ponto_antes: cria o
    ponto primeiro; se falhar e o Senhor nao
    confirmou seguir sem ele, para e pergunta
    (estado 'ponto_falhou').
    Devolve dict com ok/estado/mensagem/
    detalhes/etapas/diario."""
    item = acao(acao_id)
    if item is None:
        return {"ok": False,
                "estado": "desconhecida",
                "mensagem": "Essa ação eu não "
                            "conheço, Senhor. "
                            "Nada foi feito.",
                "detalhes": [], "etapas": []}
    if not eh_windows(plataforma):
        return {"ok": False, "estado": "linux",
                "mensagem": TEXTO_LINUX,
                "detalhes": [], "etapas": []}
    if not confirmado:
        return {"ok": False,
                "estado": "precisa_confirmar",
                "mensagem": texto_armar(
                    acao_id, plataforma,
                    admin=admin),
                "detalhes": [], "etapas": []}
    if item.get("reforcada") and not reforco:
        return {"ok": False,
                "estado": "precisa_reforco",
                "mensagem": "Essa pede "
                            "confirmação "
                            "reforçada, Senhor: "
                            "o botão tem que "
                            "dizer que agenda o "
                            "/f pro próximo "
                            "reinício.",
                "detalhes": [], "etapas": []}

    executor = executor or _executar_padrao
    elevador = elevador or _elevar_padrao
    abridor = abridor or _abrir_padrao
    if admin is None:
        admin = eh_admin()

    def avisar(frase):
        if progresso:
            try:
                progresso(frase)
            except Exception:
                pass

    # Ponto de restauracao antes (oferecido
    # pela tela nas acoes que mexem).
    if item.get("mexe") and criar_ponto_antes:
        avisar("Criando ponto de restauração "
               "antes, Senhor…")
        ponto = executar_acao(
            "ponto_restauracao", confirmado=True,
            plataforma=plataforma, admin=admin,
            executor=executor, elevador=elevador,
            abridor=abridor, progresso=progresso,
            registrador=registrador)
        if not ponto.get("ok"):
            if not sem_ponto_confirmado:
                return {
                    "ok": False,
                    "estado": "ponto_falhou",
                    "mensagem":
                        "O ponto de restauração "
                        "falhou, Senhor — não "
                        "executei nada ainda. "
                        "Clique de novo pra "
                        "continuar sem ponto, "
                        "ou cancele.",
                    "detalhes":
                        ponto.get("detalhes")
                        or [],
                    "etapas":
                        ponto.get("etapas") or []}
            avisar("Seguindo sem ponto, como o "
                   "senhor confirmou…")

    destino_final = None
    if acao_id == "backup_drivers":
        destino_final = destino or \
            destino_drivers_padrao()
        try:
            os.makedirs(destino_final,
                        exist_ok=True)
        except Exception:
            return {"ok": False,
                    "estado": "falhou",
                    "mensagem": "Não consegui "
                                "criar a pasta "
                                "de destino, "
                                "Senhor. Nada "
                                "foi exportado.",
                    "detalhes": [],
                    "etapas": []}

    etapas_resultado = []
    detalhes = []
    saidas = []
    tudo_ok = True
    for etapa in _etapas(acao_id, destino_final):
        avisar(etapa["rotulo"])
        tipo = etapa.get("tipo", "comando")
        if tipo == "limpeza":
            resumo = limpar_temporarios(
                pastas if pastas is not None
                else pastas_limpeza_padrao(),
                progresso=progresso)
            codigo = 0
            saida = ""
            detalhes.append(
                "%d arquivo(s) apagado(s), "
                "%.2f MB liberados "
                "(conferido no disco); %d "
                "pulado(s) (em uso/sem "
                "permissão), %d recente(s) "
                "mantido(s)."
                % (resumo["arquivos"],
                   resumo["mb"],
                   resumo["pulados"],
                   resumo["recentes"]))
            for por in resumo.get(
                    "por_pasta") or []:
                if not por.get("existe"):
                    continue
                detalhes.append(
                    "%s: %d arquivo(s), %.2f "
                    "MB liberados."
                    % (por["rotulo"],
                       por["arquivos"],
                       por["mb"]))
                if por["rotulo"] == \
                        "NVIDIA DXCache" and \
                        por["arquivos"]:
                    detalhes.append(
                        "DXCache limpo, Senhor: "
                        "na primeira abertura o "
                        "jogo recompila os "
                        "shaders e pode demorar "
                        "um pouco.")
            etapas_resultado.append({
                "rotulo": etapa["rotulo"],
                "codigo": 0, "ok": True,
                "resumo": resumo})
            saidas.append(saida)
            continue
        if tipo == "winget":
            achar = achar_programa or shutil.which
            if not achar("winget"):
                etapas_resultado.append({
                    "rotulo": etapa["rotulo"],
                    "codigo": 127, "ok": False})
                detalhes.append(
                    "Não achei o winget neste "
                    "Windows, Senhor — nada "
                    "foi atualizado.")
                tudo_ok = False
                break
        cmd = etapa["cmd"]
        if tipo == "abrir":
            codigo, saida = abridor(cmd)
        elif etapa.get("admin") and not admin:
            avisar("O Windows vai pedir sua "
                   "permissão (UAC), Senhor…")
            codigo, saida = elevador(
                cmd, timeout=etapa.get(
                    "timeout"),
                entrada=etapa.get("entrada"))
            if codigo != 0 and _uac_negado(
                    codigo, saida):
                detalhes.append(
                    "Permissão negada no UAC, "
                    "Senhor — nada foi feito "
                    "nesta etapa.")
        else:
            codigo, saida = executor(
                cmd, timeout=etapa.get(
                    "timeout"),
                entrada=etapa.get("entrada"))
        ok_etapa = (codigo == 0)
        # Winget: -1978335189 = nada pra
        # atualizar (ja esta tudo em dia).
        if tipo == "winget" and codigo in (
                -1978335189, 2316632107):
            ok_etapa = True
            detalhes.append(
                "Tudo já estava atualizado, "
                "Senhor.")
        etapas_resultado.append({
            "rotulo": etapa["rotulo"],
            "codigo": codigo, "ok": ok_etapa})
        saidas.append(saida or "")
        if not ok_etapa:
            tudo_ok = False
            if codigo == 124:
                detalhes.append(
                    "Demorou demais e eu "
                    "parei de esperar, Senhor "
                    "(%s)." % etapa["rotulo"])
            elif not any("UAC" in d
                         for d in detalhes):
                trecho = _resumo_lista(saida, 3)
                detalhes.append(
                    "Etapa falhou (código %s): "
                    "%s" % (codigo,
                            etapa["rotulo"]))
                detalhes.extend(trecho)
            # Reset de rede: continua as
            # outras etapas mesmo se uma
            # falhar; o resto para aqui.
            if acao_id != "reset_rede":
                break

    # Resumos por acao (curtos, honestos).
    if tudo_ok and acao_id == "info":
        detalhes.extend(_resumo_info(
            saidas[0] if saidas else "",
            saidas[1] if len(saidas) > 1
            else ""))
    if tudo_ok and acao_id in (
            "inicializacao", "servicos"):
        detalhes.extend(_resumo_lista(
            saidas[0] if saidas else ""))
    if acao_id == "backup_drivers" and \
            destino_final:
        total = 0
        try:
            for raiz, _d, arquivos in os.walk(
                    destino_final):
                total += len([
                    a for a in arquivos
                    if a.lower().endswith(
                        ".inf")])
        except Exception:
            total = 0
        detalhes.append(
            "%d driver(s) (.inf) na pasta "
            "%s, Senhor."
            % (total,
               os.path.basename(destino_final)))
        if tudo_ok and total == 0:
            tudo_ok = False
            detalhes.append(
                "O comando disse ok, mas não "
                "achei driver nenhum na "
                "pasta — não vou fingir "
                "backup, Senhor.")
    if tudo_ok and acao_id in ("sfc", "dism",
                               "chkdsk_leitura"):
        detalhes.extend(_resumo_lista(
            saidas[-1] if saidas else "", 4))

    mensagem = _frase_final(
        acao_id, tudo_ok, detalhes)
    if tudo_ok and acao_id == "limpeza":
        mensagem = ("Limpeza feita, Senhor. "
                    "Temporário apagado não "
                    "volta — o ponto de "
                    "restauração é o desfazer "
                    "do resto.")
    diario = "Otimizar Windows: %s — %s" % (
        item["titulo"],
        "ok" if tudo_ok else "falhou")
    if acao_id == "limpeza" and \
            etapas_resultado:
        resumo = etapas_resultado[0].get(
            "resumo") or {}
        diario += " (%d arquivos, %.2f MB)" % (
            resumo.get("arquivos", 0),
            resumo.get("mb", 0))
    _registrar_diario(diario, registrador)
    return {"ok": tudo_ok,
            "estado": "ok" if tudo_ok
                      else "falhou",
            "mensagem": mensagem,
            "detalhes": detalhes[:16],
            "etapas": etapas_resultado,
            "diario": diario}


# -------------------------------------------------
# Comando local (Conversa/Telegram do dono):
# so ABRE a tela (executar e 2 cliques la).
# -------------------------------------------------
def _norm(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or "").lower())
    sem = "".join(
        c for c in bruto
        if not unicodedata.combining(c))
    sem = re.sub(r"[^a-z0-9 ]+", " ", sem)
    return re.sub(r"\s+", " ", sem).strip()


_TIPOS = (
    ("otmizar", "otimizar"),
    ("otimisa", "otimiza"),
    ("otimisar", "otimizar"),
    ("otimizacaoo", "otimizacao"),
    ("otimizacai", "otimizacao"),
    ("windos", "windows"),
    ("windowns", "windows"),
    ("wimdows", "windows"),
    ("windwos", "windows"),
)

_RE_PEDIDO = re.compile(
    r"^(?:por favor )?"
    r"(?:(?:abre|abrir|mostra|mostrar|quero|"
    r"pode|consegue|manda) )?"
    r"(?:a |o )?(?:tela (?:de|do) )?"
    r"(?:otimizacao(?: do| de)? windows|"
    r"otimizacao|"
    r"otimizar (?:o )?windows|"
    r"otimiza (?:ai )?(?:o )?windows|"
    r"otimizar windows)"
    r"(?: pra mim| por favor| ai)?$")
_RE_COMO = re.compile(
    r"^como (?:eu )?(?:otimizo|otimizar|"
    r"faco pra otimizar) (?:o )?windows$")
_RE_NEGACAO = re.compile(
    r"^nao (?:abre|abrir|otimiza|otimizar|"
    r"mexe|mexer)(?: em)? (?:a |o )?"
    r"(?:otimizacao(?: do windows)?|windows)$")


def reconhecer(texto):
    """Pedido de abrir Otimizar Windows ou
    None. Ancorado: conversa comum ('o
    windows ta lento', 'acho que vou
    otimizar o windows amanha', 'otimizar
    windows e bom?') nao e roubada, e
    'otimiza o pc' continua do otimizador
    do Linux."""
    bruto = str(texto or "").strip()
    if not bruto or "?" in bruto:
        return None
    t = _norm(bruto)
    t = re.sub(r"^(ei |oi )?((duka|ultron|jarvis) )+", "", t)
    for errado, certo in _TIPOS:
        t = re.sub(r"\b%s\b" % errado, certo, t)
    if _RE_NEGACAO.match(t):
        return {"tipo": "otimizar_windows",
                "negacao": True}
    if _RE_COMO.match(t):
        return {"tipo": "otimizar_windows",
                "como": True}
    if _RE_PEDIDO.match(t):
        return {"tipo": "otimizar_windows"}
    return None


def executar(pedido, plataforma=None):
    """(texto, acao|None) pro comandos.py.
    So abre a tela; executar acao e 2
    cliques la dentro, nunca pelo chat."""
    pedido = pedido or {}
    if pedido.get("negacao"):
        return ("Beleza, Senhor, não abro a "
                "otimização do Windows. Nada "
                "foi mexido."), None
    if pedido.get("como"):
        return ("É na tela Otimizar Windows, "
                "Senhor: cada ação pede 2 "
                "cliques (o 1º mostra o que "
                "faz, o 2º executa). Diz "
                "'otimizar windows' que eu "
                "abro pra o senhor."), None
    if not eh_windows(plataforma):
        return TEXTO_LINUX, {
            "tipo": "otimizar_windows_abrir",
            "manter_tela": True}
    return ("Abrindo Otimizar Windows, "
            "Senhor — cada ação pede 2 "
            "cliques, nada roda sozinho."), {
        "tipo": "otimizar_windows_abrir",
        "manter_tela": True}
