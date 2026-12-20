# otimizar_pc.py — Ultron v7.1.4
# Pedido do Carlos: pesquisar no GitHub comandos e
# projetos de otimizacao de Linux e ensinar o Ultron
# o que ele pode fazer pra se otimizar e otimizar o
# PC — catalogo fechado e seguro, sempre verificando
# o resultado e contando o que fez com numeros. O
# "Otimizar PC" mostra ganho real ou diz honestamente
# que nao havia o que ganhar.
#
# Pesquisa (2026-12-13, ideias reimplementadas, codigo
# nenhum copiado):
# - BleachBit (github.com/bleachbit/bleachbit,
#   GPL-3.0): limpeza por perfil de aplicativo —
#   cache de navegador/miniaturas/pacotes com idade.
#   Aqui virou lista fechada de subpastas de cache
#   regeneravel com idade minima, so dentro da home.
# - Stacer (github.com/oguzhaninan/Stacer, GPL-3.0,
#   abandonado): painel com cache/lixeira/inicio/
#   processos. Aqui: medir e relatar, sem matar
#   processo nem desligar inicio sozinho.
# - kondo (github.com/tbillington/kondo, MIT): cache
#   de build/pacote velho (pip/npm/yarn) e descartavel.
# - auto-cpufreq (github.com/AdnanHodzic/auto-cpufreq,
#   GPL-3.0) e TLP: governador de CPU/energia e
#   assunto de daemon com sudo — fora do catalogo,
#   so relato honesto, nunca sudo escondido.
# - Comandos padrao do sistema: systemd-analyze blame
#   (quem atrasa a inicializacao, so leitura),
#   journalctl --disk-usage e cache do apt (medir e
#   mostrar o comando com sudo pro Carlos decidir),
#   flatpak uninstall --unused --user (runtime sem
#   uso da instalacao do usuario, sem sudo).
#
# Regras duras: arquivo do sistema operacional nao
# pode apagar; nada de sudo escondido (este modulo
# nunca chama sudo); territorio e a home do Carlos
# (temporario /tmp so arquivo dele, velho, no topo);
# processo pesado e inicializacao sao so relato;
# lixeira so esvazia a pedido explicito dele; ganho e
# medido antes/depois, nunca prometido.
import os
import shutil
import subprocess
import time

# Cache regeneravel conhecido, com idade minima em
# dias (ideia BleachBit/kondo, lista nossa fechada).
_CACHE_CATALOGO = (
    (".cache/thumbnails", 30, "miniaturas"),
    (".cache/mesa_shader_cache", 30, "cache de shader"),
    (".cache/fontconfig", 90, "cache de fontes"),
    (".cache/pip", 60, "cache do pip"),
    (".cache/yarn", 60, "cache do yarn"),
    (".cache/mozilla", 90, "cache do Firefox"),
    (".cache/google-chrome", 90, "cache do Chrome"),
    (".cache/chromium", 90, "cache do Chromium"),
    (".cache/BraveSoftware", 90, "cache do Brave"),
    (".npm/_cacache", 90, "cache do npm"),
)
_MAX_ARQUIVOS = 30000
_DIA_S = 86400


def pasta_ultron():
    return os.path.dirname(os.path.abspath(__file__))


def formatar_bytes(n):
    n = float(n or 0)
    for unidade in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unidade == "TB":
            if unidade == "B":
                return "%d B" % int(n)
            return ("%.1f %s" % (n, unidade)).replace(
                ".", ",")
        n /= 1024.0
    return "%d B" % int(n)


def _dentro(caminho, pasta):
    caminho = os.path.realpath(caminho)
    pasta = os.path.realpath(pasta)
    return caminho == pasta or caminho.startswith(
        pasta + os.sep)


def _tamanho_pasta(pasta, limite=_MAX_ARQUIVOS):
    total = 0
    arquivos = 0
    vistos = 0
    for raiz, dirs, nomes in os.walk(pasta):
        dirs[:] = [d for d in dirs if not os.path.islink(
            os.path.join(raiz, d))]
        for nome in nomes:
            vistos += 1
            if vistos > limite:
                return total, arquivos, True
            caminho = os.path.join(raiz, nome)
            try:
                if os.path.islink(caminho):
                    continue
                total += os.path.getsize(caminho)
                arquivos += 1
            except Exception:
                pass
    return total, arquivos, False


def _apagar_velhos(pasta, dias, agora,
                   limite=_MAX_ARQUIVOS):
    """Apaga arquivo velho dentro de pasta ja validada.
    Symlink nunca e seguido nem apagado. Devolve
    (apagados, bytes_liberados, parcial)."""
    limite_tempo = agora - dias * _DIA_S
    apagados = 0
    liberados = 0
    vistos = 0
    parcial = False
    for raiz, dirs, nomes in os.walk(pasta):
        dirs[:] = [d for d in dirs if not os.path.islink(
            os.path.join(raiz, d))]
        for nome in nomes:
            vistos += 1
            if vistos > limite:
                parcial = True
                break
            caminho = os.path.join(raiz, nome)
            try:
                info = os.lstat(caminho)
            except Exception:
                continue
            if info.st_mtime >= limite_tempo:
                continue
            if os.path.islink(caminho) \
                    or not os.path.isfile(caminho):
                continue
            try:
                os.remove(caminho)
                apagados += 1
                liberados += info.st_size
            except Exception:
                pass
        if parcial:
            break
    # Pastas vazias que sobraram, de baixo pra cima,
    # so dentro da pasta do catalogo.
    for raiz, dirs, _nomes in os.walk(pasta, topdown=False):
        if os.path.realpath(raiz) == os.path.realpath(pasta):
            continue
        try:
            os.rmdir(raiz)
        except Exception:
            pass
    return apagados, liberados, parcial


def _rodar(comando, timeout=15):
    """(codigo, saida) sem shell, sem sudo, nunca."""
    if comando and os.path.basename(
            str(comando[0])) in ("sudo", "pkexec", "su"):
        return -1, ""
    try:
        proc = subprocess.run(
            list(comando), timeout=timeout,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True,
            errors="replace")
        return proc.returncode, proc.stdout or ""
    except Exception:
        return -1, ""


def _item(id_, nome, liberado=0, arquivos=0,
          detalhe="", relato=False):
    return {"id": id_, "nome": nome,
            "liberado": int(liberado),
            "arquivos": int(arquivos),
            "detalhe": detalhe, "relato": bool(relato)}


def _limpar_cache_catalogo(home, agora):
    total_lib = 0
    total_arq = 0
    partes = []
    parcial = False
    for relativo, dias, rotulo in _CACHE_CATALOGO:
        pasta = os.path.join(home, relativo)
        if not os.path.isdir(pasta) \
                or os.path.islink(pasta) \
                or not _dentro(pasta, home):
            continue
        apagados, liberados, estourou = _apagar_velhos(
            pasta, dias, agora)
        parcial = parcial or estourou
        if apagados:
            partes.append("%s: %s em %d arquivo(s) com "
                          "mais de %d dias"
                          % (rotulo,
                             formatar_bytes(liberados),
                             apagados, dias))
            total_lib += liberados
            total_arq += apagados
    detalhe = "; ".join(partes) if partes else (
        "nenhum cache velho do catálogo pra apagar")
    if parcial:
        detalhe += " (varredura parcial: cache grande, " \
                   "parei no limite de segurança)"
    return _item("cache", "Cache velho regenerável",
                 total_lib, total_arq, detalhe)


def _limpar_tmp_proprio(tmp_dir, agora, dias=7):
    """Temporario do Carlos no /tmp: so arquivo dele,
    regular, velho, no topo da pasta. Arquivo do
    sistema e de outro usuario: intocado."""
    apagados = 0
    liberados = 0
    uid = os.getuid() if hasattr(os, "getuid") else None
    limite_tempo = agora - dias * _DIA_S
    try:
        nomes = os.listdir(tmp_dir)
    except Exception:
        nomes = []
    for nome in nomes[:_MAX_ARQUIVOS]:
        if nome.startswith(("systemd-", "snap.", ".X")):
            continue
        caminho = os.path.join(tmp_dir, nome)
        try:
            info = os.lstat(caminho)
        except Exception:
            continue
        if info.st_mtime >= limite_tempo:
            continue
        if uid is not None and info.st_uid != uid:
            continue
        if os.path.islink(caminho) \
                or not os.path.isfile(caminho):
            continue
        try:
            os.remove(caminho)
            apagados += 1
            liberados += info.st_size
        except Exception:
            pass
    detalhe = ("%d arquivo(s) seu(s) com mais de %d "
               "dias" % (apagados, dias)) if apagados else \
        "nenhum temporário seu velho no /tmp"
    return _item("tmp", "Temporários seus no /tmp",
                 liberados, apagados, detalhe)


def _otimizar_ultron(pasta, agora):
    """O Ultron se otimiza: __pycache__ da pasta dele,
    pronto de reinicio velho e log grande aparado
    (guardando o fim, que e o que diagnostica)."""
    apagados = 0
    liberados = 0
    for sub in ("__pycache__",
                os.path.join("oculto", "__pycache__")):
        alvo = os.path.join(pasta, sub)
        if os.path.isdir(alvo) and not os.path.islink(alvo) \
                and _dentro(alvo, pasta):
            tamanho, arquivos, _p = _tamanho_pasta(alvo)
            try:
                shutil.rmtree(alvo)
                apagados += arquivos
                liberados += tamanho
            except Exception:
                pass
    try:
        nomes = os.listdir(pasta)
    except Exception:
        nomes = []
    for nome in nomes:
        caminho = os.path.join(pasta, nome)
        try:
            info = os.lstat(caminho)
        except Exception:
            continue
        if nome.startswith(".ultron-pronto-") \
                and info.st_mtime < agora - _DIA_S \
                and os.path.isfile(caminho) \
                and not os.path.islink(caminho):
            try:
                os.remove(caminho)
                apagados += 1
                liberados += info.st_size
            except Exception:
                pass
        elif nome in ("ultron-reinicio.log",
                      "ultron-vigia.log") \
                and info.st_size > 512 * 1024 \
                and os.path.isfile(caminho):
            try:
                with open(caminho, "rb") as f:
                    f.seek(-128 * 1024, os.SEEK_END)
                    cauda = f.read()
                with open(caminho, "wb") as f:
                    f.write(cauda)
                liberados += info.st_size - len(cauda)
                apagados += 1
            except Exception:
                pass
    detalhe = ("%d item(ns) meu(s) limpo(s)" % apagados) \
        if apagados else "já estava enxuto"
    return _item("ultron", "Eu mesmo (Ultron)",
                 liberados, apagados, detalhe)


def _flatpak_sem_uso(home, runner):
    if not shutil.which("flatpak"):
        return _item("flatpak", "Flatpak sem uso", 0, 0,
                     "flatpak não instalado", relato=True)
    pasta = os.path.join(
        home, ".local", "share", "flatpak")
    antes, _a, _p = _tamanho_pasta(pasta) \
        if os.path.isdir(pasta) else (0, 0, False)
    codigo, _saida = runner(
        ["flatpak", "uninstall", "--unused",
         "--user", "-y"], timeout=180)
    depois, _a, _p = _tamanho_pasta(pasta) \
        if os.path.isdir(pasta) else (0, 0, False)
    liberado = max(0, antes - depois)
    if codigo != 0:
        return _item(
            "flatpak", "Flatpak sem uso", liberado, 0,
            "o flatpak não concluiu (código %s); "
            "liberado medido: %s"
            % (codigo, formatar_bytes(liberado)),
            relato=True)
    detalhe = ("runtime(s) sem uso removido(s) da sua "
               "instalação de usuário") if liberado else \
        "nenhum runtime sem uso na sua instalação"
    return _item("flatpak", "Flatpak sem uso",
                 liberado, 0, detalhe)


def medir_lixeira(home):
    base = os.path.join(
        home, ".local", "share", "Trash")
    total = 0
    arquivos = 0
    for sub in ("files", "info"):
        pasta = os.path.join(base, sub)
        if os.path.isdir(pasta):
            tamanho, qtd, _p = _tamanho_pasta(pasta)
            total += tamanho
            arquivos += qtd
    return total, arquivos


def esvaziar_lixeira(home=None):
    """So a pedido explicito do Carlos. Apaga o
    conteudo da lixeira dele e mede o liberado."""
    home = os.path.realpath(home or os.path.expanduser("~"))
    antes, _qtd = medir_lixeira(home)
    base = os.path.join(
        home, ".local", "share", "Trash")
    for sub in ("files", "info"):
        pasta = os.path.join(base, sub)
        if not os.path.isdir(pasta) \
                or os.path.islink(pasta) \
                or not _dentro(pasta, home):
            continue
        for nome in os.listdir(pasta):
            caminho = os.path.join(pasta, nome)
            try:
                if os.path.islink(caminho) \
                        or os.path.isfile(caminho):
                    os.remove(caminho)
                elif os.path.isdir(caminho):
                    shutil.rmtree(caminho)
            except Exception:
                pass
    depois, _qtd = medir_lixeira(home)
    liberado = max(0, antes - depois)
    return {
        "liberado": liberado,
        "texto": "Lixeira esvaziada, Senhor: liberei "
                 "%s de verdade (medi antes e depois)."
                 % formatar_bytes(liberado)
                 if liberado else
                 "A lixeira já estava vazia, Senhor — "
                 "nada pra liberar.",
    }


def _memoria():
    dados = {}
    try:
        with open("/proc/meminfo", encoding="utf-8") as f:
            for linha in f:
                chave, _, resto = linha.partition(":")
                partes = resto.split()
                if partes:
                    try:
                        dados[chave.strip()] = \
                            int(partes[0]) * 1024
                    except Exception:
                        pass
    except Exception:
        pass
    return dados


def _processos_pesados(limite=5):
    """Top memoria via /proc (so relato, nunca mata)."""
    processos = []
    try:
        pids = [n for n in os.listdir("/proc")
                if n.isdigit()]
    except Exception:
        return processos
    for pid in pids:
        try:
            nome = ""
            rss = 0
            with open("/proc/%s/status" % pid,
                      encoding="utf-8",
                      errors="replace") as f:
                for linha in f:
                    if linha.startswith("Name:"):
                        nome = linha.split(":", 1)[1].strip()
                    elif linha.startswith("VmRSS:"):
                        rss = int(linha.split()[1]) * 1024
            if rss > 0 and nome:
                processos.append(
                    (rss, nome, int(pid),
                     int(pid) == os.getpid()))
        except Exception:
            continue
    processos.sort(reverse=True)
    return processos[:limite]


def _inicializacao(home, runner):
    """systemd-analyze blame (leitura) + autostart do
    usuario. So relato: nao desliga nada sozinho."""
    lentos = []
    if shutil.which("systemd-analyze"):
        codigo, saida = runner(
            ["systemd-analyze", "blame"], timeout=10)
        if codigo == 0:
            for linha in (saida or "").splitlines()[:5]:
                linha = linha.strip()
                if linha:
                    lentos.append(linha)
    # v7.21.4: nomear os programas, nao so contar —
    # o Senhor perguntou "que programas?" logo depois
    # do relato so com o numero.
    autostart = []
    try:
        import acordar_pc as _acordar
        autostart = [
            e["nome"] + (" (sou eu)" if e["sou_eu"]
                         else "")
            + ("" if e["ligado"] else " — desligado")
            for e in _acordar.listar_autostart(
                home=home, pasta_sistema=None)["meus"]]
    except Exception:
        pasta = os.path.join(home, ".config", "autostart")
        try:
            autostart = [
                n[:-len(".desktop")]
                for n in sorted(os.listdir(pasta))
                if n.endswith(".desktop")]
        except Exception:
            autostart = []
    return lentos, autostart


def _journal_e_apt(runner, apt_dir):
    journal = None
    if shutil.which("journalctl"):
        codigo, saida = runner(
            ["journalctl", "--disk-usage"], timeout=10)
        if codigo == 0:
            import re
            m = re.search(
                r"([\d]+(?:[.,][\d]+)?)\s*([KMGT])",
                saida or "")
            if m:
                valor = float(
                    m.group(1).replace(",", "."))
                mult = {"K": 1024, "M": 1024 ** 2,
                        "G": 1024 ** 3, "T": 1024 ** 4}
                journal = int(valor * mult[m.group(2)])
    apt = 0
    if os.path.isdir(apt_dir):
        try:
            for nome in os.listdir(apt_dir):
                if nome.endswith(".deb"):
                    try:
                        apt += os.path.getsize(
                            os.path.join(apt_dir, nome))
                    except Exception:
                        pass
        except Exception:
            pass
    return journal, apt


def catalogo_texto():
    return (
        "O que eu posso otimizar, Senhor — catálogo "
        "fechado e seguro, aprendido pesquisando "
        "projetos do GitHub (ideias reimplementadas, "
        "código nenhum copiado):\n"
        "• Faço sozinho, sem sudo, medindo antes e "
        "depois: cache velho regenerável (miniaturas, "
        "navegador, pip/npm/yarn — ideia do BleachBit, "
        "GPL-3.0, e do kondo, MIT), temporário seu "
        "velho no /tmp, runtime Flatpak sem uso da "
        "sua instalação, e eu mesmo (__pycache__, "
        "log grande, coleta de memória).\n"
        "• Só meço e conto, sem mexer: processo "
        "pesado (nunca mato), memória, disco, quem "
        "atrasa a inicialização (systemd-analyze "
        "blame, ideia do Stacer, GPL-3.0) e programas "
        "do seu autostart.\n"
        "• Só a seu pedido explícito: esvaziar a lixeira.\n"
        "• Nunca: apagar arquivo do sistema "
        "operacional, sudo escondido, drop_caches "
        "pra fingir memória livre, desligar serviço "
        "ou mexer em governador de CPU (auto-cpufreq/"
        "TLP, GPL-3.0, são daemon com sudo — fora do "
        "meu catálogo). Journal e cache do apt eu "
        "meço e te mostro o comando; quem roda com "
        "sudo é você, se quiser.\n"
        "Diz 'otimiza o pc' que eu executo e conto o "
        "ganho real com números — ou digo "
        "honestamente que não havia o que ganhar.")


def otimizar(home=None, pasta=None, tmp_dir="/tmp",
             apt_dir="/var/cache/apt/archives",
             agora=None, runner=None,
             executar_flatpak=True):
    """Executa o catalogo fechado e devolve dict com
    itens, total_liberado, texto (completo, pra
    Conversa) e texto_curto (pra tela Meu PC)."""
    home = os.path.realpath(
        home or os.path.expanduser("~"))
    pasta = os.path.realpath(pasta or pasta_ultron())
    agora = time.time() if agora is None else float(agora)
    runner = runner or _rodar

    itens = [
        _limpar_cache_catalogo(home, agora),
        _limpar_tmp_proprio(tmp_dir, agora),
        _otimizar_ultron(pasta, agora),
    ]
    if executar_flatpak:
        itens.append(_flatpak_sem_uso(home, runner))
    total = sum(i["liberado"] for i in itens)

    lixeira_bytes, lixeira_qtd = medir_lixeira(home)
    journal, apt = _journal_e_apt(runner, apt_dir)
    memoria = _memoria()
    pesados = _processos_pesados()
    lentos, autostart = _inicializacao(home, runner)
    try:
        disco = shutil.disk_usage(home)
        disco_livre = disco.free
    except Exception:
        disco_livre = 0

    linhas = []
    for item in itens:
        linhas.append(
            "• %s: liberou %s (%s)."
            % (item["nome"],
               formatar_bytes(item["liberado"]),
               item["detalhe"]))
    if total >= 1024 * 1024:
        abertura = (
            "Otimização de verdade, Senhor — medi "
            "antes e depois e liberei %s no total:"
            % formatar_bytes(total))
    elif total > 0:
        abertura = (
            "Otimizei, Senhor, mas o ganho real foi "
            "pequeno: %s no total. Não havia muito o "
            "que ganhar sem apagar coisa sua ou usar "
            "sudo — não vou fingir que acelerei o PC:"
            % formatar_bytes(total))
    else:
        abertura = (
            "Otimizei, Senhor, e o ganho real foi "
            "zero: não havia o que ganhar no catálogo "
            "seguro (o Modo Vivo já limpa cache velho "
            "sozinho). Não vou fingir que acelerei "
            "nada. O que eu medi:")
    relato = []
    if lixeira_bytes:
        relato.append(
            "lixeira com %s em %d item(ns) — não "
            "esvaziei sem você mandar; diz 'esvazia a "
            "lixeira' que eu esvazio medindo"
            % (formatar_bytes(lixeira_bytes),
               lixeira_qtd))
    if journal:
        relato.append(
            "journal do sistema com %s (pediria sudo: "
            "sudo journalctl --vacuum-size=500M)"
            % formatar_bytes(journal))
    if apt:
        relato.append(
            "cache de pacotes do apt com %s (pediria "
            "sudo: sudo apt autoclean)"
            % formatar_bytes(apt))
    if relato:
        linhas.append("• Não mexi, só medi: "
                      + "; ".join(relato) + ".")
    if pesados:
        linhas.append(
            "• Quem pesa na memória agora: "
            + ", ".join(
                "%s %s%s" % (
                    nome, formatar_bytes(rss),
                    " (sou eu)" if meu else "")
                for rss, nome, _pid, meu in pesados)
            + ". Não matei processo nenhum.")
    if memoria.get("MemTotal"):
        linhas.append(
            "• Memória: %s disponíveis de %s; disco "
            "da sua home com %s livres."
            % (formatar_bytes(
                memoria.get("MemAvailable", 0)),
               formatar_bytes(memoria["MemTotal"]),
               formatar_bytes(disco_livre)))
    if lentos or autostart:
        trecho = ("inicialização mais lenta: "
                  + "; ".join(lentos)) if lentos else ""
        if autostart:
            trecho += ("; " if trecho else "") + (
                "%d programa(s) no seu autostart: %s "
                "(não desliguei nenhum)"
                % (len(autostart), "; ".join(autostart)))
        linhas.append("• " + trecho + ".")
    texto = abertura + "\n" + "\n".join(linhas)
    texto_curto = (
        "Otimização medida: liberou %s no total. "
        "Detalhes com números na Conversa."
        % formatar_bytes(total)) if total else (
        "Otimização medida: ganho real zero — não "
        "havia o que ganhar no catálogo seguro. "
        "Detalhes na Conversa.")
    return {"itens": itens, "total_liberado": total,
            "texto": texto, "texto_curto": texto_curto,
            "lixeira_bytes": lixeira_bytes,
            "journal_bytes": journal, "apt_bytes": apt}
