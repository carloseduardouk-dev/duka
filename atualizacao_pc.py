# atualizacao_pc.py — Ultron v7.10.2 (base v7.10.1)
# v7.10.2 (bug real: "atualiza Home Assistant"
# conferiu apt/Flatpak do PC): HA/Core/OS/casa/
# servidor/assistente da casa NUNCA e PC aqui.
# Atualizar o PC so com alvo EXPLICITO (pc/
# computador/linux/mint/sistema do pc, apt/
# flatpak). Imperativo solto e "atualizacoes
# pendentes" sem alvo nao capturam mais: viram
# pergunta de esclarecimento (reconhecer_ambiguo)
# em vez de chutar o PC.
# v7.1.9 (prints do Carlos): ele disse sim pra 5
# Flatpak, o Gerenciador ainda mostrava 6 (2 GB) e
# nada tinha atualizado. Causa provavel na contagem:
# deduplicar so pelo ID escondia ref/locale/branch/
# arquitetura/escopo que o Gerenciador conta. Agora
# conta por ref completa + escopo, com --all; instala
# sistema/usuario explicito e nao-interativo; le
# progresso com retorno de carro; e so diz sucesso
# se a reconferencia apt+Flatpak zerar. Se a contagem
# nao cair, confessa que nao atualizou e diz o motivo.
# Pedido novo do Carlos: atualizacao comum automatica
# quando aparecer, sem pedir sim toda vez, avisando o
# que fez. Reinicio continua NUNCA sozinho: so avisa.
# v7.1.2 (print do Telegram): "Chegou sua nova
# versao se atualize" caiu aqui pelo imperativo
# solto ("atualize" em qualquer posicao) e ele
# conferiu o PC em vez de se atualizar. Agora
# reconhecer_pedido recusa explicitamente todo
# pedido de autoatualizacao do Ultron
# (atualizador.reconhecer_pedido_autoatualizacao),
# mesmo se a ordem dos comandos mudar um dia.
# "Atualiza o pc" continua sendo o sistema.
# v6.9.3 (print do Carlos): "parece ter novas
# atualizacoes atualize que vou reiniciar" caiu no
# cerebro e voltou papo generico, sem conferir nada.
# O imperativo (atualiza/atualize) agora vale em
# qualquer posicao da frase e "parece ter novas
# atualizacoes" tambem e pedido de conferir — sem
# capturar "atualiza o mapa/ultron/papel de parede/
# correio", negacao nem instrucao permanente. E o
# progresso nao repete mais o mesmo numero: "ja
# baixei 107 e instalei 35" saiu 3x igual porque o
# anuncio era so por tempo; agora so anuncia quando
# o par (baixados, instalados) muda de verdade, com
# intervalo minimo entre anuncios (AnunciadorProgresso).
# "tem 33 atualizacoes pendentes atualiza o pc pra mim"
# (print do Carlos, Gerenciador de Atualizacoes do Mint
# aberto com 33 pendentes): antes caia no cerebro e voltava
# texto sem sentido, sem atualizar nada. Agora e comando
# local, sem cerebro:
# 1) confere quantas atualizacoes ha (apt list
#    --upgradable, sem sudo) e conta na Conversa;
# 2) pede o sim do Carlos (nada instala sem o sim);
# 3) com o sim, instala em thread (quem chama e o
#    entalho/modo_vivo): senha guardada via sudo -S pela
#    entrada padrao (Configuracoes > Senha, decisao do
#    Carlos) ou, sem senha guardada, pkexec com a janela
#    do sistema. argv fechado, sem shell, senha nunca em
#    linha de comando, nunca no chat/log/Diario;
# 4) avisa progresso e confere o resultado no fim
#    recontando as pendentes -- sem jurar sucesso;
# 5) se pedir reinicio (/var/run/reboot-required), avisa
#    e NUNCA reinicia sozinho.
# Senha cancelada/errada: aceita com calma, sem loop.
# v7.1.3: apt E flatpak (print real: Gerenciador
# mostrava 6 Flatpak e o apt dizia nenhuma). Nunca
# 'tudo em dia' sem olhar os dois.
# Sem Qt: testavel sozinho com apt/pkexec/sudo falsos.
import codecs
import hashlib
import os
import re
import select
import shutil
import subprocess
import time
import unicodedata

CAMINHO_REINICIO = "/var/run/reboot-required"
TIMEOUT_CONFERIR_S = 120
TIMEOUT_ATUALIZAR_S = 7200
# Intervalo minimo entre anuncios de progresso (s).
INTERVALO_PROGRESSO_S = 20


class AnunciadorProgresso:
    """Decide se o progresso merece anuncio na Conversa.

    So anuncia quando o par (baixados, instalados)
    MUDA de verdade em relacao ao ultimo anuncio E ja
    passou o intervalo minimo desde ele (v6.9.3: o
    mesmo "baixei 107 e instalei 35" repetiu 3x porque
    o anuncio antigo era so por tempo, com o apt
    ocupado num pacote grande sem mudar a contagem).
    Numero que mudou dentro do intervalo nao se perde:
    nao e registrado, entao o proximo anuncio (passado
    o intervalo) mostra o numero novo."""

    def __init__(self, intervalo=INTERVALO_PROGRESSO_S,
                 inicio=None):
        self.intervalo = float(intervalo)
        self._ultimo_par = None
        # Comeco da operacao conta como "ultimo anuncio"
        # pra primeira noticia nao sair no primeiro pacote.
        self._ultimo_quando = inicio

    def deve_anunciar(self, baixados, instalados,
                      agora=None):
        par = (int(baixados or 0), int(instalados or 0))
        if par == (0, 0) or par == self._ultimo_par:
            return False
        if agora is None:
            agora = time.monotonic()
        if self._ultimo_quando is not None and \
                agora - self._ultimo_quando < self.intervalo:
            return False
        self._ultimo_par = par
        self._ultimo_quando = agora
        return True


from texto_comum import sem_acento as _sem_acento


def _limpo(texto):
    return re.sub(r"\s+", " ",
                  _sem_acento(texto).lower()).strip()


# --------------------------------------------------- reconhecer pedido --
# Objetos que NAO sao o PC: "atualiza o mapa/ultron/..."
# tem dono proprio e nao entra aqui. v7.10.2: a casa
# (Home Assistant/Core/OS/servidor/assistente) entrou
# nesta lista E numa trava propria abaixo, porque o
# imperativo solto capturava "atualiza Home Assistant"
# e conferia apt/Flatpak do PC (bug real).
_OBJETOS_OUTROS = (
    r"(mapa|ultron|memoria|papel de parede|musica|"
    r"spotify|navegador|celular|telefone|tv|televisao|"
    r"roteador|modem|instagram|whatsapp|jogo|lista|"
    r"nota|tarefa|lembrete|habito|diario|clima|tempo|"
    r"preco|estoque|agenda|email|e-mail|correio|"
    r"briefing|zip|casa|servidor|core|haos|"
    r"bluetooth|assistente|home)")
# Alvo da casa: nunca PC, em nenhuma parafrase.
_ALVO_CASA = (
    r"(home ?as+ist\w*|home ?assistant|assistente da "
    r"(?:casa|cada)|cerebro da (?:casa|cada)|servidor"
    r"(?: da (?:casa|cada))?|\bcasa\b|\bcore\b|"
    r"\bhaos\b|\bos da (?:casa|cada)\b|sistema "
    r"(?:operacional )?da (?:casa|cada)|bluetooth)")
_VERBO_ATUALIZAR = (
    r"(atualiza|atualizar|atualize|atualizai|"
    r"atualisa|atualisar|atualza|atualzar|atuaiza|"
    r"atuliza|atualiza ai|atualiza-ai|atualizando)")
# Alvo EXPLICITO do PC (v7.10.2): so isto autoriza
# conferir apt/Flatpak. "sistema" sozinho, "tudo",
# "notebook" e imperativo solto NAO bastam mais.
_ALVO_PC = (
    r"(\bpc\b|\bp c\b|computador\w*|computado\b|"
    r"\blinux\b|\bmint\b|sistema do (?:pc|"
    r"computador|linux|mint)|\bapt\b|\bflatpak\b)")
_OBJETO_PC = _ALVO_PC


def _tem_alvo_casa(t):
    return bool(re.search(_ALVO_CASA, t))


def _tem_alvo_pc(t):
    return bool(re.search(_ALVO_PC, t))


def reconhecer_pedido(texto):
    """Pedido de atualizar/conferir atualizacao do PC.

    Devolve None, ou dict {negacao: bool}. v7.10.2:
    SO com alvo explicito do PC (pc/computador/linux/
    mint/sistema do pc/apt/flatpak). Casa/Home
    Assistant/Core/OS/servidor NUNCA entra, nem pelo
    imperativo solto. Sem alvo explicito devolve
    None (quem chama pergunta PC x casa)."""
    original = str(texto or "").strip()
    if not original:
        return None
    t = _limpo(original)
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^ultron[, ]+", "", t).strip()
    if not t:
        return None
    # Trava da casa primeiro, antes de tudo: qualquer
    # mencao a HA/Core/OS/casa/servidor/assistente da
    # casa nao e o PC, mesmo se a frase tambem falar
    # "sistema"/"atualizacao". Com PC E casa na mesma
    # frase tambem nao chuto: casa_pagina pergunta
    # qual dos dois, um de cada vez.
    if _tem_alvo_casa(t):
        return None
    # Instrucao permanente ("quando tiver atualizacao
    # me avisa", "sempre atualiza sozinho") nao e
    # ordem de agora: vira regra/interruptor no fluxo
    # normal.
    if any(marca in t for marca in (
            "sempre que", "quando tiver", "quando houver",
            "quando chegar", "se chegar",
            "toda vez", "de agora em diante",
            "a partir de agora", "me avisa quando",
            "me avise quando", "quando aparecer",
            "automaticamente", "atualizacao automatica",
            "atualizacoes automaticas")):
        return None
    # Autoatualizacao do Ultron (zip) nao e o PC.
    try:
        import atualizador as _atualizador
        if _atualizador.reconhecer_pedido_autoatualizacao(
                original) is not None:
            return None
    except Exception:
        pass
    # Objeto de outro dono ("atualiza o mapa/papel de
    # parede/celular..."): nao e o PC, mesmo com a
    # palavra atualizacao na frase.
    if re.search(r"\b" + _VERBO_ATUALIZAR + r"\b"
                 r"[^.]{0,40}\b" + _OBJETOS_OUTROS +
                 r"\b", t) and not _tem_alvo_pc(t):
        return None
    if re.search(r"\batualizac\w*\s+(do|da|de|no|na)\s+"
                 + _OBJETOS_OUTROS + r"\b", t) \
            and not _tem_alvo_pc(t):
        return None
    # Frase de terceiro / automatico, nao ordem:
    # "o mint atualiza sozinho", "ele atualiza depois".
    if re.search(r"\b(atualiza|atualizar)\s+sozinho\b", t) \
            and "agora" not in t:
        return None
    if re.search(r"\b(ele|ela|o mint|o sistema|o linux|"
                 r"o windows)\s+(atualiza|atualizou)\b", t):
        return None
    # apt/flatpak que o Carlos conhece: alvo explicito
    # do PC, traduz pro caminho seguro (conferir + sim
    # + sudo guardado/pkexec), sem sudo solto/shell.
    if re.search(r"\b(?:sudo\s+)?apt(?:-get)?\s+"
                 r"(update|upgrade|dist-upgrade|"
                 r"full-upgrade)\b", t) or re.search(
                     r"\bflatpak\s+(update|upgrade)\b", t):
        return {"negacao": False}
    # Daqui pra baixo: sem alvo explicito do PC, nao
    # capturo. E a correcao do bug: imperativo solto,
    # "tem atualizacao pendente", "atualiza o sistema"
    # e "instala as atualizacoes" nao chutam mais o
    # PC (viram pergunta PC x casa em comandos.py).
    if not _tem_alvo_pc(t):
        return None
    # Negacao explicita com alvo do PC: confirma e
    # nao mexe em nada.
    if re.search(r"\b(nao|nunca|jamais|nem)\b[^.]{0,30}\b"
                 + _VERBO_ATUALIZAR + r"\b", t) or \
            re.search(r"^" + _VERBO_ATUALIZAR +
                      r"\s+nao\b", t) or \
            "nao quero atualizar" in t or \
            re.search(r"\bsem\s+" + _VERBO_ATUALIZAR +
                      r"\b", t):
        return {"negacao": True}
    # Condicional/pergunta de informacao nao e ordem:
    # "se atualizar o pc me avisa" ja saiu acima;
    # "como atualiza o pc?" e pergunta, nao executa.
    if re.search(r"^(como|onde|quando|por ?que|"
                 r"porque|qual|o que)\b", t):
        return None
    if re.search(r"\b(se|caso)\b[^.]{0,20}\b"
                 r"(atualiza|atualizar)\b", t):
        return None
    # Ordem/conferencia com alvo explicito: verbo de
    # atualizar/instalar/conferir, ou "atualizacoes
    # (pendentes) do/no pc", ou numero de pendentes
    # falando do PC ("tem 33 atualizacoes pendentes
    # atualiza o pc pra mim", frase do print).
    if re.search(r"\b" + _VERBO_ATUALIZAR + r"\b", t) \
            or re.search(
                r"\b(instala|instalar|instale|baixa|"
                r"baixar|baixe|aplica|aplicar|faz|fazer|"
                r"confere|conferir|verifica|verificar|"
                r"checa|checar|olha|olhar|ve|veja|tem|"
                r"quantas?)\b[^.]{0,40}\batualizac", t) \
            or re.search(
                r"\batualizac\w*\b[^.]{0,30}"
                r"\b(pendente\w*|novas?)\b", t) \
            or re.search(r"\batualizac\w*\b", t):
        return {"negacao": False}
    return None


def reconhecer_ambiguo(texto):
    """Atualizar sem dizer O QUE: True pra quem chama
    perguntar 'PC ou Home Assistant?' em vez de
    chutar (v7.10.2). Nao rouba autoatualizacao do
    Ultron, objeto de outro dono, instrucao
    permanente/automatica, negacao nem pergunta de
    informacao."""
    original = str(texto or "").strip()
    if not original or len(original) > 200:
        return False
    t = _limpo(original)
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^ultron[, ]+", "", t).strip()
    if not t or _tem_alvo_casa(t) or _tem_alvo_pc(t):
        return False
    if any(marca in t for marca in (
            "sempre que", "quando tiver", "quando houver",
            "quando chegar", "se chegar", "toda vez",
            "de agora em diante", "a partir de agora",
            "me avisa quando", "me avise quando",
            "atualizacao automatica",
            "atualizacoes automaticas", "sozinho")):
        return False
    try:
        import atualizador as _atualizador
        if _atualizador.reconhecer_pedido_autoatualizacao(
                original) is not None:
            return False
    except Exception:
        pass
    if re.search(r"\b(nao|nunca|jamais)\b", t):
        return False
    if re.search(r"^(como|onde|quando|por ?que|"
                 r"porque|qual|quem|o que)\b", t):
        return False
    if re.search(r"\b" + _VERBO_ATUALIZAR + r"\b"
                 r"[^.]{0,40}\b" + _OBJETOS_OUTROS +
                 r"\b", t):
        return False
    if re.search(r"\batualizac\w*\s+(do|da|de|no|na)\s+"
                 + _OBJETOS_OUTROS + r"\b", t):
        return False
    # Verbo solto com objeto vago (sistema/tudo) ou
    # atualizacoes sem dono: ambiguo de verdade.
    if re.search(r"\b" + _VERBO_ATUALIZAR + r"\b", t):
        return True
    if re.search(r"\b(instala|instalar|baixa|baixar|"
                 r"aplica|aplicar|confere|conferir|"
                 r"verifica|verificar|tem|quantas?|"
                 r"parece|chegou|chegaram|saiu)\b"
                 r"[^.]{0,40}\batualizac", t):
        return True
    if re.search(r"\batualizac\w*\s+"
                 r"(pendentes?|novas?)\b", t):
        return True
    return False


def eh_confirmacao(texto):
    t = _limpo(texto).strip(" .!?")
    return t in (
        "sim", "s", "pode", "confirma", "confirmo",
        "sim atualiza", "sim, atualiza", "atualiza",
        "atualize", "sim atualize", "pode atualize",
        "pode atualizar", "atualiza sim", "manda ver",
        "vai", "isso", "quero", "sim quero",
        "instala", "sim instala", "pode instalar")


def eh_recusa(texto):
    t = _limpo(texto).strip(" .!?")
    return t in (
        "nao", "n", "nao atualiza", "nao, nao atualiza",
        "deixa", "deixa pra la", "agora nao", "cancela",
        "cancelar", "esquece", "nao quero",
        "depois", "outra hora")


def reconhecer_interruptor_automatico(texto):
    """Liga/desliga a atualizacao comum automatica do
    PC. True/False, ou None se nao e esse pedido.
    "Quando aparecer atualizacao, atualiza sozinho"
    liga; "desliga a atualizacao automatica do pc"
    desliga. Autoatualizacao do Ultron (zip) nao entra:
    precisa falar do PC/sistema/atualizacoes comuns."""
    t = _limpo(texto)
    if not t or _tem_alvo_casa(t):
        # v7.10.2: automatica da casa/HA nunca liga a
        # do PC.
        return None
    if "ultron" in t and "pc" not in t:
        return None
    fala_pc = any(p in t for p in (
        "atualizacao automatica", "atualizacoes automaticas",
        "atualiza sozinho", "atualizar sozinho",
        "atualize sozinho", "atualiza o pc sozinho",
        "quando aparecer atualizacao",
        "quando tiver atualizacao",
        "quando houver atualizacao",
        "se aparecer atualizacao",
        "se tiver atualizacao"))
    if not fala_pc:
        return None
    if any(p in t for p in (
            "desliga", "desativ", "para de atualizar",
            "nao atualiza sozinho", "nao atualizar sozinho",
            "nao quero atualizacao automatica",
            "sem atualizacao automatica")):
        return False
    if any(p in t for p in (
            "liga", "ativ", "pode atualizar sozinho",
            "atualiza sozinho", "atualizar sozinho",
            "atualize sozinho", "quando aparecer",
            "quando tiver", "quando houver",
            "se aparecer", "se tiver")):
        return True
    return None


# --------------------------------------------------- conferir pendentes --
def _env():
    env = dict(os.environ)
    env["DEBIAN_FRONTEND"] = "noninteractive"
    env["APT_LISTCHANGES_FRONTEND"] = "none"
    env["UCF_FORCE_CONFFOLD"] = "1"
    return env


def _rodar(argv, timeout=30, entrada=None):
    """argv sem shell, sempre. (codigo, stdout, stderr);
    codigo None = nem rodou. entrada = stdin (senha do
    sudo -S), nunca argv."""
    try:
        proc = subprocess.run(
            list(argv), capture_output=True, text=True,
            timeout=timeout, shell=False, env=_env(),
            input=entrada)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except subprocess.TimeoutExpired:
        return None, "", "tempo esgotado"
    except Exception as exc:
        return None, "", str(exc)


def _contar_apt(runner, which):
    apt = which("apt")
    if not apt:
        return {"ok": False, "total": 0, "pacotes": [],
                "refs": [], "erro": "não achei o apt neste PC"}
    codigo, saida, erro = runner(
        [apt, "list", "--upgradable"],
        timeout=TIMEOUT_CONFERIR_S)
    if codigo != 0:
        return {"ok": False, "total": 0, "pacotes": [],
                "refs": [], "erro": _resumo(saida, erro)
                or "o apt não respondeu"}
    pacotes = []
    for linha in (saida or "").splitlines():
        linha = linha.strip()
        m = re.match(r"^([a-z0-9][a-z0-9+.\-]*)/\S+\s+\S+",
                     linha)
        if m and ("upgradable" in linha
                  or "atualiz" in _sem_acento(linha)):
            pacotes.append(m.group(1))
    return {"ok": True, "total": len(pacotes),
            "pacotes": pacotes, "refs": [], "erro": ""}


def _contar_flatpak(runner, which):
    """Atualizacoes Flatpak por REF completa + escopo.

    O Gerenciador do Mint conta cada ref que vai mudar:
    aplicativo, runtime, extensao de locale/debug,
    branch/arquitetura e a mesma ref no sistema e no
    usuario. A versao antiga deduplicava so pelo ID e
    escondia locale/debug/arquitetura secundaria (sem
    --all): foi assim que o Ultron contou 5 onde o
    Gerenciador mostrava 6. Agora: --all, colunas com
    ref/branch/arch/origem e chave (escopo, ref)."""
    flatpak = which("flatpak")
    if not flatpak:
        return {"ok": True, "total": 0, "pacotes": [],
                "refs": [], "erro": "", "ausente": True}
    achados = {}
    for escopo, extra in (("sistema", ["--system"]),
                          ("usuario", ["--user"])):
        codigo, saida, erro = runner(
            [flatpak, "remote-ls", "--updates", "--all",
             "--columns=ref,application,name,branch,arch,origin"]
            + extra,
            timeout=TIMEOUT_CONFERIR_S)
        if codigo != 0:
            return {"ok": False, "total": 0, "pacotes": [],
                    "refs": [],
                    "erro": _resumo(saida, erro)
                    or "o flatpak não respondeu"}
        for linha in (saida or "").splitlines():
            linha = linha.strip()
            if not linha:
                continue
            partes = [p.strip() for p in linha.split("	")]
            if len(partes) < 2:
                # Saida inesperada sem colunas: a primeira
                # palavra so vale se parecer ref/id.
                primeira = linha.split()[0].strip()
                if "/" not in primeira and "." not in primeira:
                    continue
                partes = [primeira, primeira, primeira,
                          "", "", ""]
            ref = partes[0]
            app = partes[1] if len(partes) > 1 else ref
            nome = partes[2] if len(partes) > 2 else ""
            branch = partes[3] if len(partes) > 3 else ""
            arch = partes[4] if len(partes) > 4 else ""
            origem = partes[5] if len(partes) > 5 else ""
            if not ref or ref.lower() in (
                    "ref", "application", "name", "nome"):
                continue
            # Ref completa costuma vir app/arch/branch;
            # se veio so o ID, completa com arch/branch
            # pra nao colapsar variantes distintas.
            ref_chave = ref
            if "/" not in ref and (arch or branch):
                ref_chave = "%s/%s/%s" % (
                    ref, arch or "-", branch or "-")
            rotulo = nome or app or ref
            detalhes = []
            if branch and branch not in ("stable", "master"):
                detalhes.append(branch)
            if arch and arch not in ("x86_64", "aarch64"):
                detalhes.append(arch)
            if escopo == "usuario":
                detalhes.append("usuário")
            if ".Locale" in ref or ".locale" in ref.lower():
                detalhes.append("idioma")
            if ".Debug" in ref or ".debug" in ref.lower():
                detalhes.append("debug")
            if detalhes:
                rotulo = "%s (%s)" % (
                    rotulo, ", ".join(detalhes))
            achados[(escopo, ref_chave)] = {
                "escopo": escopo, "ref": ref_chave,
                "aplicativo": app, "nome": nome or app,
                "rotulo": rotulo, "branch": branch,
                "arch": arch, "origem": origem}
    refs = [achados[chave] for chave in sorted(achados)]
    # Rotulos repetidos de refs distintas ganham a ref
    # curta, pra lista nao parecer duplicada nem sumir.
    contagem_rotulo = {}
    for item in refs:
        contagem_rotulo[item["rotulo"]] = \
            contagem_rotulo.get(item["rotulo"], 0) + 1
    pacotes = []
    for item in refs:
        rotulo = item["rotulo"]
        if contagem_rotulo.get(rotulo, 0) > 1:
            rotulo = "%s [%s]" % (rotulo, item["ref"])
            item["rotulo"] = rotulo
        pacotes.append(rotulo)
    return {"ok": True, "total": len(refs),
            "pacotes": pacotes, "refs": refs, "erro": ""}


def contar_pendentes(runner=None, which=None):
    """Pendentes do PC inteiro: apt + flatpak.
    {ok, total, pacotes, apt, flatpak, erro}. ok=False
    se nao deu pra olhar qualquer um dos dois — sem
    olhar flatpak, nunca 'tudo em dia'."""
    runner = runner or _rodar
    which = which or shutil.which
    apt = _contar_apt(runner, which)
    flat = _contar_flatpak(runner, which)
    erros = []
    if not apt["ok"]:
        erros.append("apt: %s" % apt["erro"])
    if not flat["ok"]:
        erros.append("flatpak: %s" % flat["erro"])
    return {"ok": not erros,
            "total": apt["total"] + flat["total"],
            "pacotes": apt["pacotes"] + flat["pacotes"],
            "apt": apt, "flatpak": flat,
            "erro": "; ".join(erros)}


def _detalhe_contagem(conferencia):
    apt = conferencia.get("apt") or {}
    flat = conferencia.get("flatpak") or {}
    partes = ["%d do sistema (apt)" % apt.get("total", 0)]
    if flat.get("ausente"):
        partes.append("sem Flatpak neste PC")
    else:
        nomes = flat.get("pacotes") or []
        partes.append(
            "%d de aplicativos Flatpak%s"
            % (flat.get("total", 0),
               (" (%s)" % _lista_curta(nomes, limite=8))
               if nomes else ""))
    return " e ".join(partes)


def assinatura_pendentes(conferencia):
    """Assinatura estavel do conjunto pendente (apt +
    refs Flatpak), pra vigia automatica nao repetir a
    mesma tentativa falha em loop nem avisar igual."""
    apt = sorted((conferencia.get("apt") or {}).get(
        "pacotes") or [])
    flat = sorted(
        "%s:%s" % (r.get("escopo"), r.get("ref"))
        for r in ((conferencia.get("flatpak") or {}).get(
            "refs") or []))
    if not flat:
        flat = sorted((conferencia.get("flatpak") or {}).get(
            "pacotes") or [])
    bruto = "\n".join(apt + ["--flatpak--"] + flat)
    return hashlib.sha256(
        bruto.encode("utf-8")).hexdigest()[:24]


def _lista_curta(nomes, limite=8):
    nomes = [str(n) for n in (nomes or []) if str(n)]
    if not nomes:
        return ""
    texto = ", ".join(nomes[:limite])
    if len(nomes) > limite:
        texto += " e mais %d" % (len(nomes) - limite)
    return texto


def precisa_reiniciar(caminho=CAMINHO_REINICIO,
                      exists=None):
    exists = exists or os.path.exists
    try:
        return bool(exists(caminho))
    except Exception:
        return False


def _resumo(saida, erro, senha=None):
    texto = "\n".join(p for p in (erro or "", saida or "")
                      if p)
    try:
        import senha_cofre
        texto = senha_cofre.limpar_saida(texto, senha)
    except Exception:
        pass
    linhas = [re.sub(r"\s+", " ", linha).strip()
              for linha in texto.splitlines()
              if linha.strip()]
    uteis = [linha for linha in linhas
             if re.search(
                 r"(E:|error|erro|unable|nao foi|"
                 r"not found|could not|failed|falhou|"
                 r"dpkg|lock|trava|permission|permissao|"
                 r"authentication|autentic|authorization|"
                 r"autoriz|polkit|network|rede|resolve|"
                 r"no space|espaco|deploy|ostree|remote|"
                 r"checksum|assinat|gpg|dependen|held|"
                 r"retidos|interromp|sub-process|"
                 r"retornou.*codigo|nothing to do|"
                 r"nada para fazer|already up.to.date|"
                 r"ja esta atualizado)",
                 _sem_acento(linha), re.IGNORECASE)]
    # Linha de barra de progresso nao e motivo de falha.
    sem_barra = [linha for linha in linhas
                 if not re.search(
                     r"\b\d{1,3}%\b.*(KB|MB|GB|B/s)",
                     linha)]
    resumo = " ".join((uteis or sem_barra or linhas)[-3:])[:400]
    resumo = re.sub(r"\d{3}\.\d{3}\.\d{3}-\d{2}|"
                    r"\b\d{11}\b",
                    "[documento removido]", resumo)
    return resumo


def _plural(total):
    if total == 1:
        return "1 atualização pendente"
    return "%d atualizações pendentes" % total


def texto_conferencia(conferencia):
    """Conta pro Carlos (apt + flatpak). Atualizacao
    comum nao pede sim toda vez (pedido dele): avisa e
    instala. So diz em dia se olhou os dois."""
    if not conferencia.get("ok"):
        return (
            "Tentei conferir as atualizações, Senhor, "
            "mas não consegui olhar tudo (%s). Não mexi "
            "em nada e não vou jurar que tá em dia sem "
            "olhar apt e Flatpak. Se o Gerenciador de "
            "Atualizações estiver aberto, fecha ele e "
            "me pede de novo."
            % (conferencia.get("erro") or "sem resposta"))
    total = int(conferencia.get("total") or 0)
    if total == 0:
        return (
            "Conferi apt e Flatpak, Senhor: nenhuma "
            "atualização pendente — seu PC tá tudo em "
            "dia. Não precisei mexer em nada.")
    return (
        "Conferi, Senhor: tem %s no seu PC — %s. "
        "Atualização comum eu não fico pedindo 'sim' "
        "toda vez: já vou instalar e te aviso o que "
        "fiz, conferindo apt e Flatpak no fim. Se "
        "pedir reinício, eu só aviso — nunca reinicio "
        "sozinho."
        % (_plural(total),
           _detalhe_contagem(conferencia)))


def texto_antes_de_atualizar(total=None, via_senha=False):
    quanto = (" as %s" % _plural(total)) if total else \
        " as atualizações"
    senha_txt = (
        "Uso a senha guardada em Configurações → Senha, "
        "sem abrir janela nenhuma."
        if via_senha else
        "Vai abrir a janela do sistema pedindo sua "
        "senha — digita lá, nunca aqui no chat.")
    return (
        "Deixa comigo, Senhor: vou instalar%s. %s Pode "
        "demorar um pouco (baixar + instalar); eu aviso "
        "o progresso e confiro o resultado no fim, sem "
        "travar nossa conversa." % (quanto, senha_txt))


# --------------------------------------------------- instalar de verdade --
def _rodar_com_progresso(argv, timeout=TIMEOUT_ATUALIZAR_S,
                         entrada=None, progresso=None,
                         rotulo="Atualizando"):
    """Roda argv sem shell lendo a saida em pedacos.

    Apt separa por linha; Flatpak usa retorno de carro
    e percentual. Ler so por linha fazia o Flatpak
    parecer travado (print dos 2 GB). Aqui le bytes com
    select, quebra em \\r/\\n, conta apt e itens Flatpak
    concluidos e, se ficar sem linha nova, manda um
    sinal de vida honesto: processo vivo ha X, sem
    inventar percentual. Senha vai so no stdin."""
    try:
        proc = subprocess.Popen(
            list(argv), stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, shell=False,
            env=_env(), bufsize=0)
    except Exception as exc:
        return None, "", str(exc)
    try:
        if entrada is not None:
            proc.stdin.write(entrada.encode("utf-8"))
        proc.stdin.close()
    except Exception:
        pass
    linhas = []
    baixados = 0
    instalados = 0
    inicio = time.monotonic()
    ultimo_anuncio = inicio
    anunciador = AnunciadorProgresso(inicio=inicio)
    decodificador = codecs.getincrementaldecoder(
        "utf-8")(errors="replace")
    resto = ""
    fd = proc.stdout.fileno() if proc.stdout else None

    def _consumir(texto):
        nonlocal baixados, instalados, ultimo_anuncio
        for linha in re.split(r"[\r\n]+", texto):
            linha = linha.strip()
            if not linha:
                continue
            linhas.append(linha)
            if re.match(r"^(Get:|Obter:)", linha):
                baixados += 1
            elif re.match(
                    r"^(Setting up|Configurando)\b", linha):
                instalados += 1
            elif re.search(
                    r"^\d+\.\s*\[.*\]\s+\S+", linha) or \
                    re.search(
                        r"\b(Installing|Updating|Installed|"
                        r"Updated|Instalando|Atualizando|"
                        r"Instalado|Atualizado)\b.*"
                        r"\b\d+/\d+\b",
                        _sem_acento(linha), re.IGNORECASE):
                instalados += 1
        agora = time.monotonic()
        if progresso and anunciador.deve_anunciar(
                baixados, instalados, agora=agora):
            ultimo_anuncio = agora
            try:
                progresso(
                    "%s, Senhor: já baixei %d e concluí "
                    "%d item(ns) até agora. Segue firme "
                    "que eu confiro apt e Flatpak no fim."
                    % (rotulo, baixados, instalados))
            except Exception:
                pass

    try:
        while True:
            if fd is None:
                break
            prontos, _w, _x = select.select([fd], [], [], 5.0)
            agora = time.monotonic()
            if prontos:
                bloco = os.read(fd, 8192)
                if not bloco:
                    break
                texto = resto + decodificador.decode(bloco)
                partes = re.split(r"([\r\n]+)", texto)
                # Ultimo pedaco pode estar incompleto.
                resto = partes[-1] if partes else ""
                completo = "".join(partes[:-1])
                if completo:
                    _consumir(completo)
            else:
                if proc.poll() is not None:
                    break
                # Sinal de vida: Flatpak grande pode ficar
                # muito tempo sem linha nova. Nao inventa
                # progresso; diz que o processo segue vivo.
                if progresso and agora - ultimo_anuncio >= 60:
                    ultimo_anuncio = agora
                    minutos = max(
                        1, int((agora - inicio) // 60))
                    try:
                        progresso(
                            "%s, Senhor: continuo aqui há "
                            "%d min, processo vivo e sem "
                            "erro até agora. Não vou "
                            "interromper com frase solta; "
                            "aviso quando conferir o fim."
                            % (rotulo, minutos))
                    except Exception:
                        pass
            if agora - inicio > timeout:
                # Nao mata apt/flatpak no meio (pior que
                # esperar): segue ate terminar.
                timeout = float("inf")
        if resto:
            _consumir(resto + decodificador.decode(
                b"", final=True))
        codigo = proc.wait()
    except Exception as exc:
        return None, "\n".join(linhas[-80:]), str(exc)
    return codigo, "\n".join(linhas[-120:]), ""

def atualizar(runner=None, which=None, progresso=None,
              caminho_reinicio=CAMINHO_REINICIO,
              exists=None, pasta_senha=None,
              automatico=False, permitir_pkexec=True,
              conferencia_inicial=None):
    """Instala apt E Flatpak e confere os dois no fim.

    Atualizacao comum nao pede sim (autorizacao do
    Carlos). Automatica sem senha guardada nao abre
    janela de senha do nada: faz o Flatpak que der e
    confessa a barreira do apt uma vez (quem chama
    segura o anti-spam). Estados: atualizado,
    atualizado_com_aviso, parcial, falhou,
    nao_confirmado, aguardando_senha, em_dia,
    cancelado, senha_errada. Sucesso so com reconferencia
    zerada; contagem que nao caiu e falha confessada,
    nunca "atualizei o que deu". Nunca reinicia."""
    which = which or shutil.which
    resultado = {"estado": "falhou", "antes": None,
                 "depois": None, "reinicio": False,
                 "via": "", "mensagem": "", "detalhe": "",
                 "barreira_senha": False,
                 "assinatura": ""}
    conferencia = conferencia_inicial or contar_pendentes(
        runner=runner, which=which)
    if not conferencia.get("ok"):
        resultado["detalhe"] = conferencia.get("erro", "")
        resultado["mensagem"] = texto_conferencia(
            conferencia)
        return resultado
    antes = int(conferencia.get("total") or 0)
    antes_apt = int((conferencia.get("apt") or {}).get(
        "total") or 0)
    antes_flat = int((conferencia.get("flatpak") or {}).get(
        "total") or 0)
    resultado["antes"] = antes
    resultado["assinatura"] = assinatura_pendentes(
        conferencia)
    if antes == 0:
        resultado["estado"] = "em_dia"
        resultado["depois"] = 0
        resultado["mensagem"] = texto_conferencia(
            conferencia)
        return resultado
    if progresso:
        try:
            progresso(
                "%s, Senhor: vi %s (%s) e já vou "
                "instalar sem ficar pedindo 'sim'. "
                "Aviso o progresso e confiro apt e "
                "Flatpak no fim; se pedir reinício, "
                "só aviso, nunca reinicio sozinho."
                % ("Atualização automática" if automatico
                   else "Deixa comigo",
                   _plural(antes),
                   _detalhe_contagem(conferencia)))
        except Exception:
            pass

    codigos = []
    resumos = []
    fez_alguma_coisa = False

    # ---- apt (so se tiver pendente do sistema) ----
    if antes_apt:
        apt_get = which("apt-get")
        if not apt_get:
            resumos.append(
                "apt: não achei o apt-get neste PC")
        else:
            senha = None
            try:
                import senha_cofre
                senha = senha_cofre.obter_senha(pasta_senha)
            except Exception:
                senha = None
            sudo = which("sudo") if senha else None
            pkexec = which("pkexec") if permitir_pkexec \
                else None
            argv = None
            entrada = None
            if senha and sudo:
                argv = [sudo, "-k", "-S", "-p", "",
                        apt_get, "upgrade", "-y",
                        "-o",
                        "Dpkg::Options::=--force-confold"]
                entrada = senha + "\n"
                resultado["via"] = "senha_guardada"
            elif pkexec:
                argv = [pkexec, apt_get, "upgrade", "-y",
                        "-o",
                        "Dpkg::Options::=--force-confold"]
                resultado["via"] = "pkexec"
            elif automatico and not permitir_pkexec:
                # Vigia automatica nao abre janela de
                # senha sem o Carlos pedir na hora.
                resultado["barreira_senha"] = True
                resumos.append(
                    "apt: %d pendente(s) do sistema "
                    "esperando senha guardada ou seu "
                    "'atualiza o pc' pra abrir a janela "
                    "do sistema" % antes_apt)
            else:
                resumos.append(
                    "apt: sem senha guardada e sem pkexec, "
                    "não tenho caminho seguro de pedir "
                    "senha (nunca peço no chat)")
            if argv is not None:
                fez_alguma_coisa = True
                if runner is not None:
                    codigo, saida, erro = runner(
                        argv, timeout=TIMEOUT_ATUALIZAR_S,
                        entrada=entrada)
                else:
                    codigo, saida, erro = \
                        _rodar_com_progresso(
                            argv, entrada=entrada,
                            progresso=progresso,
                            rotulo="Atualizando o sistema")
                try:
                    import senha_cofre
                    saida = senha_cofre.limpar_saida(
                        saida, senha)
                    erro = senha_cofre.limpar_saida(
                        erro, senha)
                except Exception:
                    pass
                if resultado["via"] == "pkexec" \
                        and codigo in (126, 127):
                    resultado["estado"] = "cancelado"
                    resultado["detalhe"] = (
                        "janela de senha cancelada")
                    resultado["mensagem"] = (
                        "Sem problema, Senhor — a janela "
                        "de senha foi cancelada, então "
                        "não atualizei o sistema e não "
                        "vou insistir. Quando quiser, "
                        "diz 'atualiza o pc'.")
                    return resultado
                if resultado["via"] == "senha_guardada" \
                        and codigo not in (0, None):
                    try:
                        import senha_cofre
                        errada = \
                            senha_cofre.parece_senha_errada(
                                saida, erro)
                    except Exception:
                        errada = False
                    if errada:
                        resultado["estado"] = "senha_errada"
                        resultado["detalhe"] = (
                            "senha guardada recusada")
                        try:
                            import senha_cofre
                            resultado["mensagem"] = \
                                senha_cofre.texto_senha_errada(
                                    "atualizar o PC")
                        except Exception:
                            resultado["mensagem"] = (
                                "A senha guardada não foi "
                                "aceita, Senhor — não "
                                "atualizei o sistema. "
                                "Confere em Configurações "
                                "→ Senha.")
                        return resultado
                senha = None
                entrada = None
                codigos.append(codigo)
                if codigo != 0:
                    resumos.append(
                        "apt: %s" % (_resumo(saida, erro)
                                     or "não respondeu"))

    # ---- Flatpak: escopos que tem pendente, explicito ----
    if antes_flat:
        flatpak = which("flatpak")
        refs = (conferencia.get("flatpak") or {}).get(
            "refs") or []
        escopos = []
        for escopo in ("sistema", "usuario"):
            if any(r.get("escopo") == escopo for r in refs):
                escopos.append(escopo)
        if not escopos:
            escopos = ["sistema", "usuario"]
        if progresso:
            try:
                progresso(
                    "Agora os aplicativos Flatpak, Senhor "
                    "(%d: %s)…"
                    % (antes_flat,
                       _lista_curta(
                           (conferencia.get("flatpak")
                            or {}).get("pacotes") or [])))
            except Exception:
                pass
        for escopo in escopos:
            extra = ["--system"] if escopo == "sistema" \
                else ["--user"]
            argv = [flatpak, "update", "--noninteractive",
                    "-y"] + extra
            fez_alguma_coisa = True
            if runner is not None:
                codigo, saida, erro = runner(
                    argv, timeout=TIMEOUT_ATUALIZAR_S)
            else:
                codigo, saida, erro = _rodar_com_progresso(
                    argv, progresso=progresso,
                    rotulo="Atualizando Flatpak")
            codigos.append(codigo)
            if codigo != 0:
                resumos.append(
                    "flatpak (%s): %s"
                    % ("sistema" if escopo == "sistema"
                       else "usuário",
                       _resumo(saida, erro)
                       or "não respondeu"))

    # Confere os dois de verdade no fim, sempre.
    depois_conf = contar_pendentes(runner=runner,
                                   which=which)
    resultado["reinicio"] = precisa_reiniciar(
        caminho_reinicio, exists=exists)
    aviso_reinicio = (
        " O sistema tá pedindo um reinício pra "
        "terminar de aplicar — reinicia quando for "
        "bom pra você; eu nunca reinicio sozinho."
        if resultado["reinicio"] else "")
    nomes_antes = _lista_curta(
        conferencia.get("pacotes") or [])
    if not depois_conf.get("ok"):
        resultado["estado"] = "nao_confirmado"
        resultado["depois"] = None
        resultado["detalhe"] = "; ".join(
            resumos + [depois_conf.get("erro", "")])
        resultado["mensagem"] = (
            "Rodei a atualização, Senhor, mas não "
            "consegui conferir apt e Flatpak no fim "
            "(%s). Não juro que atualizou nem que tá "
            "em dia.%s"
            % (depois_conf.get("erro") or "sem resposta",
               aviso_reinicio))
        return resultado

    depois = int(depois_conf.get("total") or 0)
    resultado["depois"] = depois
    comandos_ok = bool(codigos) and all(
        c == 0 for c in codigos)
    resumo_txt = "; ".join(resumos)
    resultado["detalhe"] = resumo_txt

    if depois == 0 and comandos_ok \
            and not resultado["barreira_senha"]:
        resultado["estado"] = "atualizado"
        resultado["mensagem"] = (
            "Pronto, Senhor: atualizei seu PC e "
            "conferi apt e Flatpak — eram %s (%s%s) "
            "e agora não sobrou nenhuma pendente. "
            "Tá tudo em dia.%s"
            % (_plural(antes),
               _detalhe_contagem(conferencia),
               ("; " + nomes_antes) if nomes_antes else "",
               aviso_reinicio))
        return resultado
    if depois == 0:
        resultado["estado"] = "atualizado_com_aviso"
        resultado["mensagem"] = (
            "Conferi apt e Flatpak no fim, Senhor: "
            "não sobrou nenhuma pendente (eram %s). "
            "Mas não escondo o aviso: %s.%s"
            % (_plural(antes),
               resumo_txt or "um comando retornou erro",
               aviso_reinicio))
        return resultado
    if resultado["barreira_senha"] and depois < antes:
        resultado["estado"] = "parcial"
        resultado["mensagem"] = (
            "Atualizei o que não precisava de senha, "
            "Senhor, e conferi apt e Flatpak: eram "
            "%s e sobraram %s (%s). O resto é do "
            "sistema e espera senha guardada ou seu "
            "'atualiza o pc' pra abrir a janela do "
            "sistema — não abro janela de senha "
            "sozinho do nada.%s"
            % (_plural(antes), _plural(depois),
               _detalhe_contagem(depois_conf),
               aviso_reinicio))
        return resultado
    if resultado["barreira_senha"] and not fez_alguma_coisa:
        resultado["estado"] = "aguardando_senha"
        resultado["mensagem"] = (
            "Vi %s ali embaixo, Senhor (%s), mas são "
            "do sistema e eu não tenho senha guardada "
            "pra atualizar sozinho sem abrir janela "
            "do nada. Guarda a senha em Configurações "
            "→ Senha ou diz 'atualiza o pc' que eu "
            "abro a janela do sistema na hora. Não "
            "mexi em nada ainda.%s"
            % (_plural(antes),
               _detalhe_contagem(conferencia),
               aviso_reinicio))
        return resultado
    if depois < antes:
        resultado["estado"] = "parcial"
        resultado["mensagem"] = (
            "Atualizei parte, Senhor, e conferi apt "
            "e Flatpak: eram %s e sobraram %s (%s). "
            "Não zerou, então não juro que tá em "
            "dia.%s%s"
            % (_plural(antes), _plural(depois),
               _detalhe_contagem(depois_conf),
               (" Motivo/resposta: %s." % resumo_txt)
               if resumo_txt else
               " Os comandos terminaram sem erro "
               "aparente, mas a conferência ainda "
               "mostra pendente — pode ser pacote "
               "retido ou o Gerenciador segurando.",
               aviso_reinicio))
        return resultado
    # Contagem igual ou maior: nao atualizou de verdade.
    resultado["estado"] = "falhou"
    if not resultado["detalhe"]:
        resultado["detalhe"] = (
            "comandos terminaram sem erro aparente, "
            "mas a reconferencia continuou %d" % depois)
    resultado["mensagem"] = (
        "Confesso, Senhor: rodei a atualização, mas "
        "conferi apt e Flatpak no fim e continua %s "
        "(%s) — não atualizou de verdade, não vou "
        "dizer que fez. Motivo/resposta: %s.%s "
        "Não fico repetindo em loop; tento de novo "
        "quando mudar o conjunto ou você mandar "
        "'atualiza o pc'."
        % (_plural(depois),
           _detalhe_contagem(depois_conf),
           resumo_txt or resultado["detalhe"],
           aviso_reinicio))
    return resultado

