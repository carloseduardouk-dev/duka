# zram_pc.py — Ultron v7.11.5
# Duda autorizou (2026-12-16 11:09): "Instala o zram
# resolvendo sozinho aqui" — ele ja usa a senha do
# cofre pra atualizar o PC. Comando LOCAL do dono,
# com plano + sim: instala o pacote oficial
# zram-tools (Mint/Ubuntu) via apt, configura 50% da
# RAM, ativa o servico e confere o efeito em
# /proc/swaps. Reversivel: "remove o zram" com sim.
# Regras duras: senha SO do cofre local, SO via stdin
# do sudo -S (nunca argv/log/chat/Diario), nunca pede
# nem mostra senha; sistema so esse pacote e essa
# config (com backup da anterior); erro confessado
# curto e limpo da senha; sucesso so com zram ativo
# relido, nunca fingido.
import os
import re
import shutil
import subprocess
import tempfile
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
CONFIG_ZRAM = "/etc/default/zramswap"
BACKUP_ZRAM = "/etc/default/zramswap.ultron-backup"
PACOTE = "zram-tools"
SERVICO = "zramswap"
PERCENTUAL = 50


def _sem_acento(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in texto
                   if not unicodedata.combining(c))


def _norm(texto):
    t = re.sub(r"\s+", " ", _sem_acento(texto).lower())
    t = t.strip(" .!?")
    t = re.sub(r"^(duka|ultron|jarvis|ei duka|ei ultron|por favor)[ ,]+", "", t)
    t = re.sub(r"[ ,]+por favor$", "", t)
    return t


def reconhecer(texto):
    """Comando local de zram, ou None. Parafrases do
    Senhor; negacao nao executa; pergunta sobre o que
    e zram e conversa, nao ordem."""
    t = _norm(texto)
    if not t or "zram" not in t:
        return None
    if re.search(r"\b(o que|que|pra que|para que|como|"
                 r"por ?que)\b.{0,25}\bzram\b", t) and \
            not re.search(r"\b(instala|instalar|remove|"
                          r"remover|ativa|ativar)\b", t):
        return None
    if re.search(r"\b(nao|nunca|nem)\b.{0,25}\b(instala|"
                 r"instalar|remove|remover|ativa|mexe)",
                 t):
        return {"tipo": "pc_negado"}
    if re.search(r"\b(remove|remover|desinstala|"
                 r"desinstalar|tira|tirar|desativa|"
                 r"desativar|desliga|desligar)\b.{0,20}"
                 r"\bzram\b", t) or re.search(
                     r"\bzram\b.{0,20}\b(fora|off)\b", t):
        return {"tipo": "remover_zram"}
    if re.search(r"\b(instala|instalar|coloca|colocar|"
                 r"ativa|ativar|liga|ligar|poe|botar|"
                 r"bota)\b.{0,20}\bzram\b", t):
        return {"tipo": "instalar_zram"}
    if re.search(r"\bzram\b.{0,25}\b(ativo|ativado|"
                 r"funcionando|ligado|instalado|ta|esta|"
                 r"tem)\b", t) or \
            re.search(r"\b(tem|esta|ta)\b.{0,15}\bzram\b",
                      t):
        return {"tipo": "status_zram"}
    return None


# ------------------------------------------------------ leituras --
def _ler(caminho):
    try:
        with open(caminho, encoding="utf-8",
                  errors="replace") as f:
            return f.read()
    except Exception:
        return None


def estado(raiz_proc="/proc"):
    """Foto real: zram ativo/tamanho/uso + memoria e
    swap do meminfo. Sem leitura = None, sem chute."""
    swaps = _ler(os.path.join(raiz_proc, "swaps")) or ""
    ativo = False
    tamanho_gb = usado_gb = None
    dispositivos = 0
    for linha in swaps.splitlines()[1:]:
        partes = linha.split()
        if len(partes) >= 4 and "zram" in partes[0]:
            ativo = True
            dispositivos += 1
            try:
                # Soma TODOS os dispositivos zram
                # (v7.11.7: ler so o ultimo deu
                # 0,2 GB suspeito no PC real).
                tamanho_gb = (tamanho_gb or 0) + \
                    int(partes[2]) / 1048576.0
                usado_gb = (usado_gb or 0) + \
                    int(partes[3]) / 1048576.0
            except Exception:
                pass
    mem = {}
    for linha in (_ler(os.path.join(raiz_proc,
                                    "meminfo")) or ""
                  ).splitlines():
        if ":" in linha:
            chave, resto = linha.split(":", 1)
            try:
                mem[chave.strip()] = int(resto.split()[0])
            except Exception:
                pass
    gb = 1048576.0
    total, disp = mem.get("MemTotal"), mem.get(
        "MemAvailable")
    swap_t, swap_l = mem.get("SwapTotal"), mem.get(
        "SwapFree")
    mem_total_gb = (total / gb
                    if total else None)
    esperado_gb = (mem_total_gb * PERCENTUAL / 100.0
                   if mem_total_gb else None)
    return {
        "mem_total_gb": mem_total_gb,
        "zram_esperado_gb": esperado_gb,
        "zram_dispositivos": dispositivos,
        "zram_tamanho_ok": bool(
            ativo and tamanho_gb and esperado_gb
            and tamanho_gb >= esperado_gb * 0.8),
        "zram_ativo": ativo,
        "zram_gb": tamanho_gb,
        "zram_usado_gb": usado_gb,
        "mem_pct": (100.0 * (total - disp) / total
                    if total and disp is not None
                    else None),
        "swap_usada_gb": ((swap_t - swap_l) / gb
                          if swap_t is not None and
                          swap_l is not None else None),
        "swap_total_gb": (swap_t / gb
                          if swap_t is not None else None),
    }


def _fmt(v, casas=1):
    return ("%.*f" % (casas, float(v))).replace(".", ",")


def texto_status(raiz_proc="/proc"):
    e = estado(raiz_proc)
    if e["zram_ativo"]:
        return ("O zram tá ativo aqui, Senhor%s. "
                "Memória comprimida segurando o "
                "tranco." % (
                    (" — %s GB, %s GB em uso" % (
                        _fmt(e["zram_gb"] or 0),
                        _fmt(e["zram_usado_gb"] or 0)))
                    if e["zram_gb"] else ""))
    return ("Sem zram ativo aqui, Senhor. Quer que eu "
            "instale? Diz 'instala o zram' que eu "
            "mostro o plano e só faço com seu sim, "
            "resolvendo sozinho aqui.")


def plano_texto(tipo="instalar_zram"):
    if tipo == "remover_zram":
        return ("Plano pra tirar o zram, Senhor:\n"
                "• Paro e desativo o serviço zramswap\n"
                "• Removo o pacote zram-tools pelo apt\n"
                "• Se tinha config anterior guardada, "
                "trago ela de volta\n"
                "• Confiro no /proc/swaps que saiu\n"
                "Resolvo sozinho aqui, sem mostrar pra "
                "ninguém. Confirma? Responde sim.")
    return ("Plano do zram, Senhor:\n"
            "• Instalo o pacote oficial zram-tools "
            "pelo apt (o mesmo caminho da atualização "
            "do PC, resolvo sozinho aqui — nunca "
            "mostro nem peço aqui)\n"
            "• Configuro 50% da RAM como memória "
            "comprimida, com backup da config que "
            "existir\n"
            "• Ativo o serviço e confiro o zram "
            "ativo no /proc/swaps, medindo "
            "antes/depois\n"
            "Reversível: 'remove o zram' desfaz. "
            "Confirma? Responde sim.")


# ------------------------------------------------------ execucao --
def _rodar(argv, timeout=180, entrada=None):
    """argv sem shell. entrada = senha via stdin do
    sudo -S, nunca argv."""
    env = dict(os.environ)
    env["DEBIAN_FRONTEND"] = "noninteractive"
    env["APT_LISTCHANGES_FRONTEND"] = "none"
    env["UCF_FORCE_CONFFOLD"] = "1"
    try:
        proc = subprocess.run(
            list(argv), capture_output=True, text=True,
            timeout=timeout, shell=False, env=env,
            input=entrada)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except subprocess.TimeoutExpired:
        return None, "", "tempo esgotado"
    except Exception as exc:
        return None, "", type(exc).__name__


def _limpar(texto, senha):
    try:
        import senha_cofre
        return senha_cofre.limpar_saida(texto or "", senha)
    except Exception:
        if senha:
            return (texto or "").replace(senha, "***")
        return texto or ""


def _resumo(saida, erro, senha):
    bruto = _limpar((erro or "") + "\n" + (saida or ""),
                    senha)
    linhas = [l.strip() for l in bruto.splitlines()
              if l.strip()]
    uteis = [l for l in linhas if not re.search(
        r"^(Reading|Building|Get:|Hit:|Ign:|Fetched|"
        r"Selecting|Preparing|Unpacking|Setting up|"
        r"Processing|\(Reading database)", l)]
    texto = (uteis or linhas)[-1] if (uteis or linhas) \
        else "sem detalhe"
    return texto[:180]


class _Sudo:
    """sudo -k -S com senha so no stdin. Lista fechada
    de comandos de quem chama; nada de shell."""

    def __init__(self, runner, which, senha):
        self.runner = runner or _rodar
        self.sudo = which("sudo")
        self.senha = senha
        self.chamadas = []

    def __call__(self, argv, timeout=180):
        completo = [self.sudo, "-k", "-S", "-p", ""] + \
            list(argv)
        self.chamadas.append(list(argv))
        codigo, saida, erro = self.runner(
            completo, timeout=timeout,
            entrada=self.senha + "\n")
        return codigo, _limpar(saida, self.senha), \
            _limpar(erro, self.senha)


def _algoritmo(raiz_sys="/sys"):
    """zstd se o kernel anunciar, senao lz4 (seguro)."""
    for nome in ("zram0", "zram1"):
        bruto = _ler(os.path.join(
            raiz_sys, "block", nome,
            "comp_algorithm")) or ""
        if "zstd" in bruto:
            return "zstd"
        if bruto:
            return "lz4"
    return "lz4"


def _preparar(runner, which, senha_fn, pasta):
    """(sudo, erro_texto). Sem senha guardada confessa
    o caminho — nunca pede senha no chat."""
    which = which or shutil.which
    if not which("sudo"):
        return None, ("Não achei o sudo neste PC, "
                      "Senhor — sem ele não instalo "
                      "pacote do sistema.")
    if not which("apt-get"):
        return None, ("Não achei o apt-get neste PC, "
                      "Senhor — este caminho é do "
                      "Mint/Ubuntu.")
    senha = None
    try:
        if senha_fn is not None:
            senha = senha_fn()
        else:
            import senha_cofre
            senha = senha_cofre.obter_senha(pasta)
    except Exception:
        senha = None
    if not senha:
        return None, ("Não achei caminho pra resolver sozinho no "
                      "cofre, Senhor — sem ela não "
                      "uso sudo e nunca peço senha "
                      "aqui. Guarda em Configurações → "
                      "Senha e me chama de novo.")
    return _Sudo(runner, which, senha), None


def _antes_depois(antes, depois):
    partes = []
    if antes.get("mem_pct") is not None and \
            depois.get("mem_pct") is not None:
        partes.append("memória %s%% → %s%%" % (
            _fmt(antes["mem_pct"], 0),
            _fmt(depois["mem_pct"], 0)))
    if antes.get("swap_usada_gb") is not None and \
            depois.get("swap_usada_gb") is not None:
        partes.append("swap %s → %s GB em uso" % (
            _fmt(antes["swap_usada_gb"]),
            _fmt(depois["swap_usada_gb"])))
    return "; ".join(partes)


def instalar(confirmado=False, runner=None, which=None,
             senha_fn=None, pasta=None,
             raiz_proc="/proc", raiz_sys="/sys",
             config=CONFIG_ZRAM, backup=BACKUP_ZRAM,
             dormir=None):
    """Instala e ativa o zram. Sem sim, so o plano.
    Sucesso so com zram ativo relido em /proc/swaps."""
    if not confirmado:
        return {"ok": False,
                "texto": plano_texto("instalar_zram")}
    pasta = pasta or PASTA_ULTRON
    which = which or shutil.which
    dormir = dormir or time.sleep
    antes = estado(raiz_proc)
    if antes["zram_ativo"] and \
            antes.get("zram_tamanho_ok"):
        return {"ok": True, "ja_ativo": True, "texto": (
            "O zram já tá ativo aqui, Senhor%s — não "
            "instalei nada de novo." % (
                (" (%s GB)" % _fmt(antes["zram_gb"]))
                if antes["zram_gb"] else ""))}
    # Ativo mas pequeno (erro real: 0,2 GB dito
    # 50%): com o sim ja dado, corrige o tamanho
    # pra ~50% da RAM em vez de jurar que ta bom.
    sudo, erro = _preparar(runner, which, senha_fn, pasta)
    if erro:
        return {"ok": False, "texto": erro}
    apt = which("apt-get")
    codigo, saida, err = sudo(
        [apt, "install", "-y", PACOTE], timeout=300)
    if codigo != 0:
        # Lista velha e causa comum: atualiza a lista
        # uma vez e tenta de novo, so esse pacote.
        sudo([apt, "update"], timeout=300)
        codigo, saida, err = sudo(
            [apt, "install", "-y", PACOTE], timeout=300)
    if codigo != 0:
        return {"ok": False, "texto": (
            "Não consegui instalar o zram-tools, "
            "Senhor — o apt respondeu: %s. Não mexi "
            "em mais nada." % _resumo(saida, err,
                                     sudo.senha))}
    # Backup da config anterior (se existir e ainda
    # nao houver backup meu — nao sobrescrevo backup).
    tinha_config = os.path.exists(config)
    if tinha_config and not os.path.exists(backup):
        sudo([which("cp") or "cp", "-a", config, backup],
             timeout=30)
    algoritmo = _algoritmo(raiz_sys)
    # SIZE explicito em MiB (50% da RAM): PERCENT
    # sozinho rendeu 0,2 GB no PC real.
    tamanho_mib = int(
        (antes.get("mem_total_gb") or 0)
        * 1024 * PERCENTUAL / 100.0)
    conteudo = ("# Configurado pelo Ultron a pedido do "
                "Senhor (v7.11.9)\n"
                "ALGO=%s\nPERCENT=%d\n"
                % (algoritmo, PERCENTUAL))
    if tamanho_mib > 0:
        conteudo += "SIZE=%d\n" % tamanho_mib
    conteudo += "PRIORITY=100\n"
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(
                "w", delete=False, encoding="utf-8",
                prefix="zramswap-ultron-") as f:
            f.write(conteudo)
            tmp = f.name
        codigo, saida, err = sudo(
            [which("cp") or "cp", tmp, config],
            timeout=30)
        if codigo == 0:
            sudo([which("chmod") or "chmod", "644",
                  config], timeout=30)
    finally:
        if tmp:
            try:
                os.remove(tmp)
            except Exception:
                pass
    if codigo != 0:
        return {"ok": False, "texto": (
            "Instalei o pacote, Senhor, mas tropecei "
            "gravando a config do zram: %s. Não juro "
            "que ativou." % _resumo(saida, err,
                                   sudo.senha))}
    systemctl = which("systemctl") or "systemctl"
    sudo([systemctl, "enable", SERVICO], timeout=60)
    # restart (nao so enable --now): dispositivo
    # ja ativo pequeno so muda de tamanho assim.
    codigo, saida, err = sudo(
        [systemctl, "restart", SERVICO], timeout=120)
    depois = estado(raiz_proc)
    if not depois["zram_ativo"]:
        dormir(1.0)
        depois = estado(raiz_proc)
    if not depois["zram_ativo"]:
        return {"ok": False, "texto": (
            "Instalei e configurei o zram, Senhor, "
            "mas ele não apareceu ativo no "
            "/proc/swaps — não juro sucesso. %s"
            "Se puder, reinicia o PC quando for "
            "conveniente e diz 'o zram tá ativo?' "
            "que eu confiro." % (
                ("O serviço respondeu: %s. "
                 % _resumo(saida, err, sudo.senha))
                if codigo != 0 else ""))}
    if depois["zram_ativo"] and not \
            depois.get("zram_tamanho_ok"):
        return {"ok": False, "texto": (
            "O zram ativou, Senhor, mas ficou "
            "pequeno: %s GB, esperado perto de "
            "%s GB (50%% da RAM). Não juro que "
            "tá certo — confere a config "
            "/etc/default/zramswap comigo."
            % (_fmt(depois["zram_gb"] or 0),
               _fmt(depois.get(
                   "zram_esperado_gb") or 0)))}
    medida = _antes_depois(antes, depois)
    return {"ok": True, "texto": (
        "Pronto, Senhor: zram instalado e ativo — "
        "%s GB de memória comprimida (%s, %d%% da "
        "RAM), conferido no /proc/swaps.%s Pra "
        "desfazer: 'remove o zram'." % (
            _fmt(depois["zram_gb"] or 0), algoritmo,
            PERCENTUAL,
            (" Antes/depois: " + medida + ".")
            if medida else "")),
        "antes": antes, "depois": depois}


def remover(confirmado=False, runner=None, which=None,
            senha_fn=None, pasta=None,
            raiz_proc="/proc", config=CONFIG_ZRAM,
            backup=BACKUP_ZRAM, dormir=None):
    """Remove o zram e restaura a config anterior se
    houver backup meu. Sem sim, so o plano."""
    if not confirmado:
        return {"ok": False,
                "texto": plano_texto("remover_zram")}
    pasta = pasta or PASTA_ULTRON
    which = which or shutil.which
    dormir = dormir or time.sleep
    antes = estado(raiz_proc)
    dpkg = which("dpkg-query")
    instalado = False
    if dpkg:
        try:
            r = (runner or _rodar)(
                [dpkg, "-W", "-f=${Status}", PACOTE],
                timeout=30, entrada=None)
            instalado = r[0] == 0 and \
                "install ok installed" in (r[1] or "")
        except Exception:
            instalado = False
    if not antes["zram_ativo"] and not instalado:
        return {"ok": True, "ja_fora": True, "texto": (
            "Não achei zram ativo nem o pacote "
            "zram-tools aqui, Senhor — nada pra "
            "remover.")}
    sudo, erro = _preparar(runner, which, senha_fn, pasta)
    if erro:
        return {"ok": False, "texto": erro}
    systemctl = which("systemctl") or "systemctl"
    sudo([systemctl, "disable", "--now", SERVICO],
         timeout=120)
    apt = which("apt-get")
    codigo, saida, err = sudo(
        [apt, "remove", "-y", PACOTE], timeout=300)
    if codigo != 0:
        return {"ok": False, "texto": (
            "Tropecei removendo o zram-tools, Senhor "
            "— o apt respondeu: %s. Não juro que "
            "saiu." % _resumo(saida, err, sudo.senha))}
    # Config anterior de volta (se eu guardei backup);
    # sem backup, a minha config sai junto.
    if os.path.exists(backup):
        sudo([which("cp") or "cp", "-a", backup, config],
             timeout=30)
        sudo([which("rm") or "rm", "-f", backup],
             timeout=30)
    elif os.path.exists(config):
        sudo([which("rm") or "rm", "-f", config],
             timeout=30)
    depois = estado(raiz_proc)
    if depois["zram_ativo"]:
        dormir(1.0)
        depois = estado(raiz_proc)
    if depois["zram_ativo"]:
        return {"ok": False, "texto": (
            "Removi o pacote, Senhor, mas o zram "
            "ainda aparece ativo no /proc/swaps — "
            "não juro que saiu; um reinício do PC "
            "quando for conveniente resolve e eu "
            "confiro depois.")}
    medida = _antes_depois(antes, depois)
    return {"ok": True, "texto": (
        "Tirei o zram, Senhor — pacote removido e "
        "conferido fora do /proc/swaps.%s Se mudar "
        "de ideia: 'instala o zram'." % (
            (" Antes/depois: " + medida + ".")
            if medida else "")),
        "antes": antes, "depois": depois}
