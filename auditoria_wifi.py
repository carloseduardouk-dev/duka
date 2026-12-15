# auditoria_wifi.py — Ultron v7.2.1
# Auditor Wi-Fi DEFENSIVO da rede do Carlos (pedido dele:
# "colocar o WIFIT3 no Ultron", do jeito certo pra rede dele).
#
# O que este modulo FAZ:
#   - Le o que o proprio sistema ja enxerga (NetworkManager via
#     nmcli, iw, ip route/neigh, lsusb) — leitura passiva, sem
#     transmitir ataque nenhum, sem modo monitor, sem injecao.
#   - Audita SO a rede marcada "minha rede" e confirmada pelo
#     Carlos: nota de postura simples (WPA2/WPA3/transicao,
#     WPS, PMF, canal congestionado + melhor canal, sinal,
#     roteador) e correcoes praticas em ordem de prioridade.
#   - Vizinhas entram so como CONTEXTO agregado (quantas, em
#     que canais) — nome/BSSID de rede alheia nao aparece na
#     tela, no Diario nem na carta pra Muse.
#   - Detecta adaptador USB e diz honestamente o limite: sem
#     um compativel plugado, a auditoria defensiva roda com o
#     que o PC tem; estudo avancado pede adaptador proprio.
#   - Oferece abrir o wifit3 OFICIAL EXTERNO, se ele mesmo
#     instalou, com aviso. Nada de ataque embutido aqui.
#
# O que este modulo NUNCA faz (trava de escopo):
#   - deauth, Evil Twin, Pixie Dust, captura/quebra de
#     handshake, quebra de senha — nem contra terceiro, nem
#     "so pra testar" dentro do Ultron. Pedido assim recebe
#     recusa em personagem + alternativa defensiva.
#   - Auditoria ativa em rede nao marcada/nao confirmada, ou
#     com BSSID diferente do marcado (pode ser vizinho com o
#     mesmo nome): recusa e pede marcar/confirmar de novo.
#   - Senha do Wi-Fi: nunca pede, nunca le (nmcli so com
#     campos publicos), nunca guarda, nunca vai pro Diario,
#     correio ou zip.
#
# Sem Qt aqui: a tela mora em auditoria_wifi_tela.py, dentro
# da tela Casa. Executor injetavel pra testar com dados
# falsos, sem tocar rede real nenhuma.
import json
import os
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CONFIG = "auditoria_wifi_config.json"
ARQUIVO_ULTIMA = "auditoria_wifi_ultima.json"

TRAVA_ESCOPO = (
    "Trava de escopo: eu só audito a rede marcada como "
    "\"minha rede\" e confirmada por você, Carlos. Rede "
    "vizinha é só contexto de canal — sem nome, sem alvo. "
    "Ataque (deauth, Evil Twin, Pixie Dust, handshake, "
    "quebra de senha) não mora dentro do Ultron.")

# Chipsets USB conhecidos por funcionar bem no Linux e, em
# estudo externo autorizado, suportar modo monitor. Isto e
# so RECONHECIMENTO ("o sistema enxerga este adaptador"),
# nunca ligacao de modo monitor/injecao por aqui.
CHIPSETS_USB_CONHECIDOS = {
    "0cf3:9271": ("Atheros AR9271", "ath9k_htc (no kernel)"),
    "0cf3:7015": ("Atheros AR7010", "ath9k_htc (no kernel)"),
    "148f:3070": ("Ralink RT3070", "rt2800usb (no kernel)"),
    "148f:5370": ("Ralink RT5370", "rt2800usb (no kernel)"),
    "148f:5372": ("Ralink RT5372", "rt2800usb (no kernel)"),
    "148f:5572": ("Ralink RT5572", "rt2800usb (no kernel)"),
    "0e8d:7612": ("MediaTek MT7612U", "mt76 (no kernel)"),
    "0e8d:7610": ("MediaTek MT7610U", "mt76 (no kernel)"),
    "0e8d:7961": ("MediaTek MT7921U", "mt7921u (no kernel)"),
    "0bda:8812": ("Realtek RTL8812AU",
                  "driver fora do kernel (DKMS) na maioria "
                  "das distros"),
    "0bda:0811": ("Realtek RTL8811AU",
                  "driver fora do kernel (DKMS) na maioria "
                  "das distros"),
    "0bda:8813": ("Realtek RTL8814AU",
                  "driver fora do kernel (DKMS) na maioria "
                  "das distros"),
    "2357:0105": ("TP-Link (chipset Realtek)",
                  "confere o chipset exato antes de contar "
                  "com ele"),
}


def _sem_acento(texto):
    return unicodedata.normalize(
        "NFKD", str(texto or "")).encode(
            "ascii", "ignore").decode("ascii").lower()


# ---------------------------------------------------- config --
def _caminho_config(pasta=None):
    env = os.environ.get("ULTRON_AUDITORIA_WIFI_CONFIG")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_CONFIG)


def _caminho_ultima(pasta=None):
    env = os.environ.get("ULTRON_AUDITORIA_WIFI_ULTIMA")
    if env and pasta is None:
        return env
    return os.path.join(pasta or PASTA_ULTRON, ARQUIVO_ULTIMA)


def carregar_config(pasta=None):
    cfg = {"ssid": "", "bssid": "", "marcada_em": ""}
    try:
        with open(_caminho_config(pasta),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in cfg:
                cfg[chave] = str(bruto.get(chave) or "")
    except Exception:
        pass
    cfg["bssid"] = cfg["bssid"].strip().lower()
    return cfg


def _gravar_600(caminho, dados):
    fd = os.open(caminho, os.O_WRONLY | os.O_CREAT
                 | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    try:
        os.chmod(caminho, 0o600)
    except Exception:
        pass
    return True


def salvar_config(cfg, pasta=None):
    limpo = {"ssid": str((cfg or {}).get("ssid") or ""),
             "bssid": str((cfg or {}).get("bssid") or "")
             .strip().lower(),
             "marcada_em": str((cfg or {}).get("marcada_em")
                               or "")}
    return _gravar_600(_caminho_config(pasta), limpo)


def carregar_ultima(pasta=None):
    try:
        with open(_caminho_ultima(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else None
    except Exception:
        return None


def _salvar_ultima(resultado, pasta=None):
    # So o resumo defensivo: sem BSSID, sem vizinha nomeada,
    # sem senha (que nunca foi lida). SSID da rede dele fica
    # so neste arquivo local 600; a carta omite ate ele.
    resumo = {chave: resultado.get(chave) for chave in (
        "quando", "ssid", "nota", "rotulo", "provisoria",
        "achados", "correcoes", "contexto", "roteador",
        "sinal_texto", "canal", "melhor_canal", "seguranca")}
    try:
        _gravar_600(_caminho_ultima(pasta), resumo)
    except Exception:
        pass
    return resumo


# --------------------------------------------------- executor --
def _rodar(comando, timeout=12):
    """(codigo, stdout). Sem shell, lista fechada de comandos
    de leitura montada aqui dentro — nunca texto do chat."""
    try:
        proc = subprocess.run(
            comando, capture_output=True, text=True,
            timeout=timeout)
        return proc.returncode, proc.stdout or ""
    except Exception:
        return None, ""


def _executar(executor, comando, timeout=12):
    if executor is not None:
        try:
            resultado = executor(list(comando))
        except Exception:
            return None, ""
        if isinstance(resultado, tuple):
            return resultado[0], resultado[1] or ""
        return 0, str(resultado or "")
    return _rodar(comando, timeout=timeout)


# ---------------------------------------------------- parsers --
def _dividir_nmcli(linha):
    """Linha -t do nmcli: ':' separa, '\\:' e ':' literal
    (BSSID vem escapado), '\\\\' e barra literal."""
    campos, atual, i = [], "", 0
    while i < len(linha):
        c = linha[i]
        if c == "\\" and i + 1 < len(linha):
            atual += linha[i + 1]
            i += 2
            continue
        if c == ":":
            campos.append(atual)
            atual = ""
            i += 1
            continue
        atual += c
        i += 1
    campos.append(atual)
    return campos


def parse_nmcli_wifi(texto):
    """Saida de nmcli -t -f IN-USE,SSID,BSSID,MODE,CHAN,
    FREQ,RATE,SIGNAL,SECURITY dev wifi list."""
    redes = []
    for linha in (texto or "").splitlines():
        if not linha.strip():
            continue
        c = _dividir_nmcli(linha)
        if len(c) < 9:
            continue
        try:
            canal = int(c[4])
        except Exception:
            canal = 0
        try:
            sinal = int(c[7])
        except Exception:
            sinal = -1
        redes.append({
            "em_uso": c[0].strip() == "*",
            "ssid": c[1],
            "bssid": c[2].strip().lower(),
            "modo": c[3].strip(),
            "canal": canal,
            "freq": c[5].strip(),
            "taxa": c[6].strip(),
            "sinal_pct": sinal,
            "seguranca": c[8].strip(),
        })
    return redes


def parse_iw_scan_dump(texto):
    """`iw dev <iface> scan dump` (cache passivo do kernel)
    -> {bssid: {ssid, wps, pmf, rsn}}. WPS = elemento WPS
    anunciado; PMF pelas capacidades RSN (MFPC/MFPR)."""
    resultado = {}
    atual = None
    for linha_bruta in (texto or "").splitlines():
        linha = linha_bruta.strip()
        m = re.match(r"BSS ([0-9a-fA-F:]{17})", linha)
        if m:
            atual = {"ssid": "", "wps": None, "pmf": None,
                     "rsn": False}
            resultado[m.group(1).lower()] = atual
            continue
        if atual is None:
            continue
        if linha.startswith("SSID:"):
            atual["ssid"] = linha[5:].strip()
        elif linha.startswith("WPS:"):
            atual["wps"] = True
        elif linha.startswith("RSN:"):
            atual["rsn"] = True
        elif "Capabilities:" in linha and atual["rsn"]:
            if "MFP-required" in linha:
                atual["pmf"] = "obrigatorio"
            elif "MFP-capable" in linha:
                atual["pmf"] = "capaz"
            elif atual["pmf"] is None:
                atual["pmf"] = "ausente"
    for dados in resultado.values():
        if dados["wps"] is None:
            # Dump completo sem elemento WPS = nao anunciado.
            dados["wps"] = False
    return resultado


def parse_iw_link(texto):
    dados = {"ssid": "", "bssid": "", "sinal_dbm": None,
             "freq_mhz": 0}
    for linha in (texto or "").splitlines():
        linha = linha.strip()
        m = re.match(r"Connected to ([0-9a-fA-F:]{17})", linha)
        if m:
            dados["bssid"] = m.group(1).lower()
        elif linha.startswith("SSID:"):
            dados["ssid"] = linha[5:].strip()
        elif linha.startswith("signal:"):
            m = re.search(r"(-?\d+)", linha)
            if m:
                dados["sinal_dbm"] = int(m.group(1))
        elif linha.startswith("freq:"):
            m = re.search(r"(\d+)", linha)
            if m:
                dados["freq_mhz"] = int(m.group(1))
    return dados


def parse_lsusb(texto):
    aparelhos = []
    for linha in (texto or "").splitlines():
        m = re.search(
            r"ID ([0-9a-fA-F]{4}):([0-9a-fA-F]{4})\s*(.*)$",
            linha)
        if m:
            aparelhos.append({
                "id": "%s:%s" % (m.group(1).lower(),
                                 m.group(2).lower()),
                "nome": (m.group(3) or "").strip()})
    return aparelhos


def parse_rota_padrao(texto):
    m = re.search(r"default via (\d+\.\d+\.\d+\.\d+)"
                  r"(?: dev (\S+))?", texto or "")
    if not m:
        return "", ""
    return m.group(1), (m.group(2) or "")


def _mac_do_gateway(texto_neigh, gateway):
    for linha in (texto_neigh or "").splitlines():
        partes = linha.split()
        if partes and partes[0] == gateway \
                and "lladdr" in partes:
            i = partes.index("lladdr")
            if i + 1 < len(partes):
                return partes[i + 1].strip().lower()
    return ""


def _fabricante_oui(mac, caminho_oui=None):
    """Fabricante pelo banco OUI do proprio sistema, se
    existir. Sem banco: '' (nao invento fabricante)."""
    if not mac or len(mac) < 8:
        return ""
    prefixo = mac[:8].replace(":", "-").upper()
    caminhos = [caminho_oui] if caminho_oui else [
        "/usr/share/ieee-data/oui.txt",
        "/usr/share/misc/oui.txt",
        "/usr/share/hwdata/oui.txt"]
    for caminho in caminhos:
        try:
            with open(caminho, encoding="utf-8",
                      errors="ignore") as f:
                for linha in f:
                    if linha.startswith(prefixo):
                        partes = linha.split("(hex)")
                        if len(partes) > 1:
                            return partes[1].strip()
        except Exception:
            continue
    return ""


# ---------------------------------------------------- leitura --
def ler_redes(executor=None):
    """(redes, fonte). Cache do NetworkManager primeiro
    (--rescan no: leitura passiva); vazio, tenta a lista
    normal do sistema. Nunca modo monitor."""
    comando = ["nmcli", "-t", "-e", "yes", "-f",
               "IN-USE,SSID,BSSID,MODE,CHAN,FREQ,RATE,"
               "SIGNAL,SECURITY",
               "dev", "wifi", "list", "--rescan", "no"]
    _cod, saida = _executar(executor, comando)
    redes = parse_nmcli_wifi(saida)
    if redes:
        return redes, "cache do NetworkManager"
    comando[-1] = "auto"
    _cod, saida = _executar(executor, comando, timeout=20)
    return parse_nmcli_wifi(saida), "lista do NetworkManager"


def rede_atual(executor=None):
    """Rede conectada agora (ou None) + lista completa."""
    redes, fonte = ler_redes(executor)
    atual = None
    for rede in redes:
        if rede["em_uso"]:
            atual = rede
            break
    return atual, redes, fonte


def _interface_wifi(executor=None):
    _cod, saida = _executar(executor, ["iw", "dev"])
    m = re.search(r"Interface\s+(\S+)", saida or "")
    if m:
        return m.group(1)
    _cod, saida = _executar(
        executor, ["nmcli", "-t", "-f", "DEVICE,TYPE",
                   "dev", "status"])
    for linha in (saida or "").splitlines():
        c = _dividir_nmcli(linha)
        if len(c) >= 2 and c[1].strip() == "wifi":
            return c[0].strip()
    return ""


def detectar_adaptadores(executor=None, pasta_sys=None):
    """Adaptadores Wi-Fi que o sistema reconhece + USB
    plugados com chipset conhecido. Honesto sobre limite:
    reconhecer nao e o Ultron ligar modo monitor."""
    interfaces = []
    base = pasta_sys or "/sys/class/net"
    try:
        nomes = sorted(os.listdir(base))
    except Exception:
        nomes = []
    for nome in nomes:
        if nome == "lo":
            continue
        if not os.path.isdir(os.path.join(base, nome,
                                          "wireless")):
            continue
        driver = ""
        try:
            destino = os.readlink(os.path.join(
                base, nome, "device", "driver"))
            driver = os.path.basename(destino)
        except Exception:
            pass
        barramento = ""
        try:
            destino = os.readlink(os.path.join(
                base, nome, "device"))
            barramento = "USB" if "/usb" in destino \
                else "interno/PCI"
        except Exception:
            pass
        interfaces.append({"interface": nome,
                           "driver": driver,
                           "barramento": barramento})
    _cod, saida_usb = _executar(executor, ["lsusb"])
    usbs = parse_lsusb(saida_usb)
    conhecidos = []
    for usb in usbs:
        info = CHIPSETS_USB_CONHECIDOS.get(usb["id"])
        if info:
            conhecidos.append({
                "id": usb["id"], "nome": usb["nome"],
                "chipset": info[0], "driver": info[1]})
    tem_usb_wifi = any(i["barramento"] == "USB"
                       for i in interfaces)
    return {"interfaces": interfaces, "usb_conhecidos":
            conhecidos, "tem_usb_wifi": tem_usb_wifi}


def texto_adaptador(deteccao=None, executor=None):
    det = deteccao or detectar_adaptadores(executor)
    linhas = []
    if det["interfaces"]:
        for i in det["interfaces"]:
            linhas.append(
                "• %s (%s%s) — reconhecido pelo sistema; "
                "com ele eu faço a auditoria defensiva da "
                "sua rede." % (
                    i["interface"],
                    i["barramento"] or "barramento não lido",
                    ", driver %s" % i["driver"]
                    if i["driver"] else ""))
    else:
        linhas.append(
            "• Nenhuma interface Wi-Fi reconhecida neste "
            "PC agora (cabo ou adaptador desligado?). A "
            "auditoria precisa do PC conectado no Wi-Fi "
            "da sua rede.")
    if det["usb_conhecidos"]:
        for usb in det["usb_conhecidos"]:
            linhas.append(
                "• USB plugado: %s [%s], driver %s. "
                "Reconhecimento só — eu não ligo modo "
                "monitor nem injeção; isso, se um dia "
                "quiser estudar, é na ferramenta externa "
                "oficial, na sua rede/lab autorizado."
                % (usb["chipset"], usb["id"],
                   usb["driver"]))
    elif not det["tem_usb_wifi"]:
        linhas.append(
            "• Nenhum adaptador USB Wi-Fi compatível "
            "plugado. Pra auditoria defensiva não precisa. "
            "Se quiser estudar a fundo um dia, procura "
            "pelo CHIPSET (não pela marca da caixa): "
            "Atheros AR9271, MediaTek MT7612U/MT7921U ou "
            "Ralink RT3070/RT5370 têm driver no kernel do "
            "Linux; Realtek RTL8812AU costuma pedir "
            "driver DKMS. Dual-band e antena removível "
            "ajudam. Genérico sem chipset declarado é "
            "loteria — foge.")
    return "\n".join(linhas)


# -------------------------------------------------- avaliacao --
def _classificar_seguranca(seguranca):
    s = (seguranca or "").upper()
    if not s or s == "--":
        return "aberta"
    if "WEP" in s:
        return "wep"
    tem_wpa3 = "WPA3" in s or "SAE" in s
    tem_wpa2 = "WPA2" in s
    tem_wpa1 = bool(re.search(r"WPA(?!2|3)", s))
    if tem_wpa3 and tem_wpa2:
        return "transicao"
    if tem_wpa3:
        return "wpa3"
    if tem_wpa2 and tem_wpa1:
        return "wpa2_wpa1"
    if tem_wpa2:
        return "wpa2"
    if tem_wpa1:
        return "wpa1"
    return "outra"


def _melhor_canal(canal_atual, vizinhas):
    """Melhor canal livre. 2,4 GHz: so 1/6/11 sem
    sobreposicao; pontua vizinha forte no canal e nos
    vizinhos. 5 GHz: canal menos usado."""
    if canal_atual and canal_atual <= 14:
        def peso(canal_alvo):
            total = 0
            for v in vizinhas:
                if not v["canal"] or v["canal"] > 14:
                    continue
                distancia = abs(v["canal"] - canal_alvo)
                if distancia <= 4:
                    forca = max(0, v["sinal_pct"]) / 100.0
                    total += (5 - distancia) * (0.3 + forca)
            return total
        candidatos = [1, 6, 11]
        melhor = min(candidatos, key=lambda c: (peso(c), c))
        return melhor, peso(canal_atual), peso(melhor)
    contagem = {}
    for v in vizinhas:
        if v["canal"] and v["canal"] > 14:
            contagem[v["canal"]] = contagem.get(
                v["canal"], 0) + 1
    if not contagem:
        return canal_atual, 0, 0
    melhor = min(contagem, key=lambda c: (contagem[c], c))
    return melhor, contagem.get(canal_atual, 0), \
        contagem.get(melhor, 0)


def avaliar(rede, vizinhas, detalhe_bss=None,
            sinal_dbm=None):
    """Nota de postura 0-10 + achados + correcoes em ordem.
    detalhe_bss: {wps, pmf} do dump passivo ou None
    (desconhecido = nota provisoria, sem desconto inventado).
    """
    pontos = 100
    achados = []      # (gravidade, texto) 0=grave..2=ok
    correcoes = []    # (prioridade, texto)
    provisoria = False
    classe = _classificar_seguranca(rede.get("seguranca"))
    rotulos = {
        "aberta": "rede aberta (sem senha)",
        "wep": "WEP (quebrado faz tempo)",
        "wpa1": "WPA antigo/TKIP",
        "wpa2_wpa1": "WPA2 + WPA antigo juntos",
        "wpa2": "WPA2",
        "transicao": "WPA2/WPA3 em transição (mista)",
        "wpa3": "WPA3",
        "outra": "segurança %s" % (rede.get("seguranca")
                                   or "não lida"),
    }
    if classe == "aberta":
        pontos -= 60
        achados.append((0, "Sua rede está ABERTA, sem "
                           "senha — qualquer um entra."))
        correcoes.append((1, "Liga WPA3 (ou WPA2-AES se "
                             "aparelho velho não aceitar) "
                             "com senha forte e única de "
                             "16+ caracteres. Não me conta "
                             "a senha — digita só no "
                             "roteador/aparelhos."))
    elif classe == "wep":
        pontos -= 55
        achados.append((0, "WEP não protege mais nada — "
                           "cai em minutos."))
        correcoes.append((1, "Troca WEP por WPA3 ou "
                             "WPA2-AES hoje, com senha "
                             "forte e única de 16+."))
    elif classe in ("wpa1", "wpa2_wpa1"):
        pontos -= 35
        achados.append((0, "WPA antigo/TKIP ligado "
                           "enfraquece a rede inteira."))
        correcoes.append((1, "Desliga WPA/TKIP e deixa só "
                             "WPA3 ou WPA2-AES."))
    elif classe == "transicao":
        pontos -= 12
        achados.append((1, "Transição WPA2/WPA3: aparelho "
                           "novo usa WPA3, mas o modo "
                           "misto mantém a porta fraca do "
                           "WPA2 aberta (downgrade)."))
        correcoes.append((2, "Se todos os seus aparelhos "
                             "aceitam, deixa só WPA3. Se "
                             "algum velho travar, mantém a "
                             "transição sabendo do custo — "
                             "e capricha na senha."))
    elif classe == "wpa2":
        pontos -= 5
        achados.append((1, "WPA2-AES ainda segura com "
                           "senha forte, mas WPA3 é o "
                           "degrau acima."))
        correcoes.append((3, "Se o roteador oferece WPA3 "
                             "e seus aparelhos aceitam, "
                             "sobe pra WPA3."))
    elif classe == "wpa3":
        achados.append((2, "WPA3 puro — o melhor modo "
                           "doméstico hoje."))
    else:
        provisoria = True
        achados.append((1, "Não consegui classificar a "
                           "segurança (%s) — confere no "
                           "roteador." % rotulos["outra"]))

    wps = (detalhe_bss or {}).get("wps")
    pmf = (detalhe_bss or {}).get("pmf")
    if wps is True:
        pontos -= 25
        achados.append((0, "WPS LIGADO — é a porta dos "
                           "fundos clássica (PIN de 8 "
                           "dígitos)."))
        correcoes.append((1, "DESLIGA o WPS no roteador "
                             "(botão/PIN). Conectar "
                             "aparelho novo pela senha "
                             "dá um trabalhinho, mas "
                             "fecha a porta."))
    elif wps is False:
        achados.append((2, "WPS não anunciado — porta "
                           "fechada, do jeito certo."))
    else:
        provisoria = True
        achados.append((1, "WPS: não consegui confirmar "
                           "daqui — confere no roteador "
                           "e desliga se estiver ligado."))
        correcoes.append((2, "Confere o WPS no roteador: "
                             "se estiver ligado, desliga."))
    if pmf == "obrigatorio":
        achados.append((2, "PMF (proteção de quadros de "
                           "gerência) obrigatório — "
                           "deauth de curioso não derruba "
                           "seus aparelhos fácil."))
    elif pmf == "capaz":
        pontos -= 3
        achados.append((1, "PMF só 'capaz', não "
                           "obrigatório."))
        correcoes.append((4, "Se der, PMF obrigatório no "
                             "roteador (aparelho muito "
                             "velho pode estranhar)."))
    elif pmf == "ausente":
        pontos -= 8
        achados.append((1, "Sem PMF: aparelho seu pode "
                           "ser derrubado por deauth "
                           "falso."))
        correcoes.append((4, "Liga o PMF (802.11w) no "
                             "roteador, obrigatório se "
                             "os aparelhos aceitarem."))
    else:
        provisoria = True
        achados.append((1, "PMF: não confirmado daqui "
                           "(WPA3 já exige; em WPA2, "
                           "confere no roteador)."))

    canal = int(rede.get("canal") or 0)
    melhor, peso_atual, peso_melhor = _melhor_canal(
        canal, vizinhas)
    congestionado = False
    if canal and canal <= 14:
        if peso_atual >= 6:
            pontos -= 12
            congestionado = True
        elif peso_atual >= 3:
            pontos -= 6
            congestionado = True
        if congestionado:
            achados.append((1, "Canal %d congestionado "
                               "(vizinhas fortes por "
                               "cima)." % canal))
            if melhor != canal:
                correcoes.append(
                    (5, "Muda o 2,4 GHz pro canal %d "
                        "(entre 1/6/11 é o mais livre "
                        "daqui) e largura de 20 MHz."
                     % melhor))
        else:
            achados.append((2, "Canal %d respirando bem."
                               % canal))
    elif canal:
        achados.append((2, "Canal %d (5 GHz, bem menos "
                           "briga por espaço)." % canal))
        if peso_atual >= 3 and melhor != canal:
            pontos -= 5
            correcoes.append(
                (5, "No 5 GHz o canal %d tá mais livre "
                    "que o %d." % (melhor, canal)))

    sinal_pct = rede.get("sinal_pct", -1)
    if sinal_dbm is not None:
        sinal_texto = "%d dBm" % sinal_dbm
        if sinal_dbm <= -75:
            pontos -= 10
            achados.append((1, "Sinal fraco aqui (%s) — "
                               "queda e lentidão moram "
                               "aí." % sinal_texto))
            correcoes.append((6, "Aproxima o roteador do "
                                 "uso real, alto e sem "
                                 "armário fechado; parede "
                                 "grossa e espelho são "
                                 "inimigos."))
        elif sinal_dbm <= -67:
            pontos -= 4
            achados.append((1, "Sinal médio aqui (%s)."
                               % sinal_texto))
        else:
            achados.append((2, "Sinal bom aqui (%s)."
                               % sinal_texto))
    elif sinal_pct is not None and sinal_pct >= 0:
        sinal_texto = "%d%%" % sinal_pct
        if sinal_pct < 40:
            pontos -= 10
            achados.append((1, "Sinal fraco aqui (%s)."
                               % sinal_texto))
            correcoes.append((6, "Aproxima o roteador do "
                                 "uso real, alto e "
                                 "desobstruído."))
        elif sinal_pct < 60:
            pontos -= 4
            achados.append((1, "Sinal médio aqui (%s)."
                               % sinal_texto))
        else:
            achados.append((2, "Sinal bom aqui (%s)."
                               % sinal_texto))
    else:
        sinal_texto = "não lido"
        provisoria = True

    # Correcoes de higiene que valem sempre, no fim da fila.
    correcoes.append((7, "Firmware do roteador em dia e "
                         "senha de ADMIN trocada (não é "
                         "a do Wi-Fi; não me conta "
                         "nenhuma das duas). Administração "
                         "remota desligada."))
    correcoes.append((8, "Olha o UPnP: se não usa jogo/"
                         "app que precise, desliga. "
                         "Aparelho IoT baratinho vai bem "
                         "numa rede de convidados "
                         "separada."))
    pontos = max(0, min(100, pontos))
    nota = round(pontos / 10.0, 1)
    if nota >= 9:
        rotulo = "forte"
    elif nota >= 7:
        rotulo = "boa, com ajuste fino"
    elif nota >= 5:
        rotulo = "média — tem porta pra fechar"
    elif nota >= 3:
        rotulo = "fraca — corrige logo"
    else:
        rotulo = "crítica — corrige hoje"
    achados.sort(key=lambda a: a[0])
    correcoes_ordenadas = [t for _p, t in sorted(
        correcoes, key=lambda c: c[0])]
    return {"nota": nota, "rotulo": rotulo,
            "provisoria": provisoria,
            "seguranca": rotulos[classe],
            "classe_seguranca": classe,
            "achados": [t for _g, t in achados],
            "correcoes": correcoes_ordenadas,
            "canal": canal, "melhor_canal": melhor,
            "congestionado": congestionado,
            "sinal_texto": sinal_texto,
            "wps": wps, "pmf": pmf}


def _contexto_vizinhas(redes, minha):
    vizinhas = [r for r in redes
                if r["bssid"] != minha["bssid"]]
    canais = {}
    for v in vizinhas:
        if v["canal"]:
            canais[v["canal"]] = canais.get(v["canal"], 0) + 1
    fracas = sum(1 for v in vizinhas
                  if _classificar_seguranca(v["seguranca"])
                  in ("aberta", "wep", "wpa1"))
    partes_canais = ", ".join(
        "canal %d: %d" % (c, canais[c])
        for c in sorted(canais)[:8])
    texto = ("%d rede(s) vizinha(s) no ar (só contexto, "
             "sem nome)%s%s." % (
                 len(vizinhas),
                 " — " + partes_canais if partes_canais
                 else "",
                 "; %d com segurança fraca/aberta (problema "
                 "delas, não seu — só não conecta nelas)"
                 % fracas if fracas else ""))
    return vizinhas, texto


def _roteador(executor=None, caminho_oui=None):
    _cod, rota = _executar(executor, ["ip", "route",
                                      "show", "default"])
    gateway, interface = parse_rota_padrao(rota)
    if not gateway:
        return "roteador não identificado daqui (sem rota " \
               "padrão lida)"
    _cod, neigh = _executar(executor, ["ip", "neigh",
                                       "show", gateway])
    mac = _mac_do_gateway(neigh, gateway)
    fabricante = _fabricante_oui(mac, caminho_oui)
    # Registro da vigia Wi-Fi pode ja conhecer o aparelho.
    nome_vigia = ""
    if mac:
        try:
            import rede_vigia
            registro = rede_vigia.RegistroRede()
            for aparelho in registro.aparelhos():
                if aparelho.get("mac") == mac:
                    nome_vigia = (
                        aparelho.get("nome_dado")
                        or aparelho.get("nome")
                        or aparelho.get("modelo") or "")
                    fabricante = fabricante or \
                        aparelho.get("fabricante") or ""
                    break
        except Exception:
            pass
    partes = ["gateway %s" % gateway]
    if nome_vigia:
        partes.append("na vigia: %s" % nome_vigia)
    if fabricante:
        partes.append("fabricante %s" % fabricante)
    if not nome_vigia and not fabricante:
        partes.append("fabricante não confirmado daqui — "
                      "não vou chutar marca")
    return ", ".join(partes)


def _resumo_vigia():
    try:
        import rede_vigia
        registro = rede_vigia.RegistroRede()
        aparelhos = registro.aparelhos()
        presentes = [a for a in aparelhos
                     if a.get("presente")]
        desconhecidos = [a for a in presentes
                         if not (a.get("conhecido")
                                 or a.get("nome_dado"))]
        return ("Vigia Wi-Fi junto: %d aparelho(s) "
                "conhecido(s) no registro, %d presente(s) "
                "agora%s." % (
                    len(aparelhos), len(presentes),
                    ", %d sem nome/conhecido — olha na aba "
                    "Rede do Diário" % len(desconhecidos)
                    if desconhecidos else ""))
    except Exception:
        return ""


# ----------------------------------------------------- acoes --
def marcar_minha_rede(executor=None, pasta=None,
                      agora=None):
    """Marca a rede CONECTADA agora como 'minha rede'.
    Nao audita nada ainda: auditar pede confirmacao."""
    atual, _redes, _fonte = rede_atual(executor)
    if not atual or not atual["ssid"]:
        return {"ok": False, "texto": (
            "Não achei Wi-Fi conectado neste PC agora, "
            "Carlos — conecta na sua rede (ou confere se "
            "tá no cabo) e marca de novo. Não marco rede "
            "que eu não esteja vendo conectada aqui.")}
    cfg = {"ssid": atual["ssid"], "bssid": atual["bssid"],
           "marcada_em": (agora or datetime.now())
           .isoformat(timespec="seconds")}
    salvar_config(cfg, pasta)
    return {"ok": True, "config": cfg, "texto": (
        "Marquei \"%s\" como sua rede, Carlos. Agora, pra "
        "auditar, confirma que é sua mesmo — na tela Casa "
        "> Auditoria Wi-Fi, ou dizendo \"audita minha "
        "rede, confirmo que é minha\". Sem confirmação eu "
        "não audito, e rede com mesmo nome mas outro "
        "roteador eu recuso." % atual["ssid"])}


def auditar(confirmado=False, executor=None, pasta=None,
            agora=None, caminho_oui=None):
    """Auditoria defensiva completa, com trava de escopo.
    Devolve dict com ok/estado/texto + campos do resultado.
    Registra no Diario (sem senha, sem BSSID) e guarda o
    resumo local pra carta opcional pra Muse."""
    agora = agora or datetime.now()
    cfg = carregar_config(pasta)
    atual, redes, fonte = rede_atual(executor)
    if not atual:
        return {"ok": False, "estado": "sem_wifi", "texto": (
            "Não vi Wi-Fi conectado neste PC, Carlos — sem "
            "rede sua conectada aqui, não há o que auditar "
            "sem chutar. Conecta na sua rede e chama de "
            "novo.")}
    if not cfg["ssid"]:
        return {"ok": False, "estado": "precisa_marcar",
                "texto": (
                    "Trava de escopo, Carlos: nenhuma rede "
                    "marcada como sua ainda. Você tá "
                    "conectado em \"%s\" — se é sua, marca "
                    "na tela Casa > Auditoria Wi-Fi (ou "
                    "diz \"essa rede é minha, marca ela\") "
                    "e confirma. Eu não audito rede sem "
                    "marcação + confirmação." % atual["ssid"])}
    if atual["ssid"] != cfg["ssid"] or (
            cfg["bssid"] and atual["bssid"]
            and atual["bssid"] != cfg["bssid"]):
        return {"ok": False, "estado": "fora_de_escopo",
                "texto": (
                    "Recusei auditar, Carlos: a rede "
                    "conectada agora não bate com a marcada "
                    "como sua (\"%s\"). Pode ser outro "
                    "roteador/ponto com o mesmo nome, ou "
                    "você trocou de rede. Se essa de agora "
                    "é sua de verdade, marca ela de novo e "
                    "confirma — eu não sigo nome parecido "
                    "no escuro." % cfg["ssid"])}
    if not confirmado:
        return {"ok": False, "estado": "precisa_confirmar",
                "texto": (
                    "Sua rede marcada é \"%s\", Carlos. "
                    "Confirma que é sua mesmo pra eu "
                    "auditar: botão \"Confirmo: é minha "
                    "rede\" na tela Casa > Auditoria Wi-Fi, "
                    "ou diz \"audita minha rede, confirmo "
                    "que é minha\"." % cfg["ssid"])}
    vizinhas, contexto = _contexto_vizinhas(redes, atual)
    # Detalhe passivo WPS/PMF + sinal em dBm, se o sistema
    # deixar ler. Falhou: desconhecido honesto, sem chute.
    detalhe = None
    sinal_dbm = None
    interface = _interface_wifi(executor)
    if interface:
        _cod, link = _executar(
            executor, ["iw", "dev", interface, "link"])
        dados_link = parse_iw_link(link)
        if dados_link["bssid"] == atual["bssid"]:
            sinal_dbm = dados_link["sinal_dbm"]
        _cod, dump = _executar(
            executor, ["iw", "dev", interface,
                       "scan", "dump"])
        mapa = parse_iw_scan_dump(dump)
        if atual["bssid"] in mapa:
            detalhe = mapa[atual["bssid"]]
    avaliacao = avaliar(atual, vizinhas, detalhe, sinal_dbm)
    roteador = _roteador(executor, caminho_oui)
    vigia = _resumo_vigia()
    resultado = dict(avaliacao)
    resultado.update({
        "ok": True, "estado": "auditada",
        "quando": agora.isoformat(timespec="seconds"),
        "ssid": atual["ssid"], "contexto": contexto,
        "roteador": roteador, "vigia": vigia,
        "fonte": fonte})
    resultado["texto"] = texto_resultado(resultado)
    _salvar_ultima(resultado, pasta)
    _registrar_diario(resultado)
    return resultado


def texto_resultado(r):
    linhas = [
        "Auditoria da sua rede \"%s\", Carlos — nota de "
        "postura %.1f/10 (%s)%s." % (
            r["ssid"], r["nota"], r["rotulo"],
            ", provisória no que eu não consegui confirmar "
            "daqui" if r["provisoria"] else ""),
        "Segurança: %s · canal %s · sinal %s · %s." % (
            r["seguranca"], r["canal"] or "não lido",
            r["sinal_texto"], r["roteador"]),
    ]
    for achado in r["achados"]:
        linhas.append("• " + achado)
    linhas.append(r["contexto"])
    if r.get("vigia"):
        linhas.append(r["vigia"])
    linhas.append("Correções em ordem:")
    for i, correcao in enumerate(r["correcoes"], 1):
        linhas.append("%d. %s" % (i, correcao))
    linhas.append(
        "Senha do Wi-Fi eu não pedi, não li e não guardei "
        "— e vizinha nenhuma foi alvo, só contexto de "
        "canal. Quer que eu mande esse resumo pra Muse "
        "pelo correio? Diz \"manda a auditoria pra Muse\".")
    return "\n".join(linhas)


def _registrar_diario(resultado):
    try:
        import modo_vivo as _mv
        if getattr(_mv, "_servico", None) is not None:
            motor = _mv._servico.motor
        else:
            motor = _mv.MotorModoVivo()
        motor.registrar(
            "auditoria_wifi",
            "Auditei a rede Wi-Fi do Carlos (\"%s\"): nota "
            "%.1f/10" % (resultado["ssid"],
                         resultado["nota"]),
            motivo="pedido do Carlos, rede marcada e "
                   "confirmada por ele",
            resultado="%s; %s" % (resultado["rotulo"],
                                  resultado["seguranca"]),
            detalhes="; ".join(resultado["achados"][:4]),
            origem="manual",
            importante=resultado["nota"] < 5)
    except Exception:
        pass


def texto_carta(resultado=None, pasta=None):
    """Resumo pra Muse: sem senha (nunca lida), sem BSSID,
    sem nome de vizinha — e nem o SSID dele vai."""
    r = resultado or carregar_ultima(pasta)
    if not r:
        return ""
    linhas = [
        "Muse, auditei a rede Wi-Fi do Carlos (marcada e "
        "confirmada por ele; nome da rede omitido aqui).",
        "Nota de postura: %.1f/10 (%s)%s." % (
            r["nota"], r["rotulo"],
            ", provisória no não confirmado"
            if r.get("provisoria") else ""),
        "Segurança: %s · canal %s (melhor: %s) · sinal "
        "%s · %s." % (r["seguranca"], r["canal"],
                      r["melhor_canal"], r["sinal_texto"],
                      r["roteador"]),
        "Achados: " + "; ".join(r["achados"]),
        r["contexto"],
        "Correções que passei, em ordem: "
        + " | ".join(r["correcoes"]),
        "Sem senha, sem BSSID, sem vizinha nomeada — "
        "auditoria defensiva só, nenhuma ferramenta de "
        "ataque embutida.",
    ]
    return "\n".join(linhas)


def mandar_carta(pasta=None):
    texto = texto_carta(pasta=pasta)
    if not texto:
        return ("Ainda não tenho auditoria pra mandar, "
                "Carlos — audita sua rede primeiro (Casa > "
                "Auditoria Wi-Fi) que eu escrevo pra Muse "
                "com o resumo, sem senha e sem nome de "
                "vizinha.")
    try:
        import correio
        resultado = correio.enviar_pedido(texto)
        return correio.texto_recado_resultado(resultado)
    except Exception:
        return ("Tropecei escrevendo a carta pra Muse, "
                "Carlos — o resumo da auditoria continua "
                "guardado aqui, tenta de novo.")


# ---------------------------------------------- wifit3 externo --
def detectar_wifit3(qual=None):
    caminho = (qual or shutil.which)("wifit3")
    return caminho or ""


def abrir_wifit3_externo(confirmado=False, qual=None,
                         lancador=None):
    """Abre o wifit3 oficial EXTERNO que o Carlos instalou.
    Sem confirmacao/aviso aceito, nao abre. Nunca sudo,
    nunca argumento de ataque montado aqui: abre a
    ferramenta pelada num terminal, o uso e dele, na rede
    dele/lab autorizado."""
    caminho = detectar_wifit3(qual)
    if not caminho:
        return {"ok": False, "texto": (
            "O wifit3 não tá instalado neste PC, Carlos — "
            "e eu não instalo ferramenta de ataque nem "
            "embuto uma aqui dentro. Se quiser estudar, "
            "instala você mesmo o wifit3 oficial (projeto "
            "original no GitHub) e me chama que eu abro "
            "ele pra você, com aviso. Pra cuidar da sua "
            "rede, minha auditoria defensiva já resolve "
            "sem ele.")}
    if not confirmado:
        return {"ok": False, "estado": "precisa_confirmar",
                "texto": (
                    "Achei o wifit3 externo em %s, Carlos. "
                    "Aviso antes de abrir: ele é ferramenta "
                    "completa de estudo, fora do Ultron — "
                    "uso só na sua rede ou lab autorizado, "
                    "por sua conta. Eu não monto ataque, "
                    "não passo alvo e não peço sua senha "
                    "de sistema. Confirma dizendo \"abre o "
                    "wifit3, confirmo\" ou pelo botão na "
                    "tela Casa > Auditoria Wi-Fi."
                    % caminho)}
    terminais = ["gnome-terminal", "kgx", "konsole",
                 "xfce4-terminal", "xterm"]
    terminal = ""
    for nome in terminais:
        if (qual or shutil.which)(nome):
            terminal = (qual or shutil.which)(nome)
            break
    if lancador is not None:
        lancador(terminal, caminho)
        return {"ok": True, "texto": (
            "Abrindo o wifit3 externo num terminal, "
            "Carlos — ferramenta sua, fora do Ultron. "
            "Só na sua rede/lab autorizado, hein.")}
    if not terminal:
        return {"ok": False, "texto": (
            "Achei o wifit3 em %s, mas nenhum terminal "
            "conhecido pra abrir ele. Abre um terminal e "
            "roda você mesmo: wifit3 — só na sua rede/lab "
            "autorizado." % caminho)}
    try:
        if os.path.basename(terminal) == "gnome-terminal":
            args = [terminal, "--", caminho]
        elif os.path.basename(terminal) == "kgx":
            args = [terminal, "-e", caminho]
        else:
            args = [terminal, "-e", caminho]
        subprocess.Popen(args, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL,
                         start_new_session=True)
    except Exception:
        return {"ok": False, "texto": (
            "Tentei abrir o wifit3 externo e o terminal "
            "não respondeu, Carlos — roda você mesmo no "
            "terminal: wifit3 (só na sua rede/lab "
            "autorizado).")}
    return {"ok": True, "texto": (
        "Abri o wifit3 externo num terminal, Carlos — "
        "ferramenta sua, fora do Ultron, sem alvo passado "
        "por mim. Só na sua rede/lab autorizado.")}


# ---------------------------------------------------- chat --
_ATAQUES = (
    "deauth", "deautentic", "evil twin", "eviltwin",
    "pixie dust", "pixiedust", "handshake", "wps pin",
    "quebrar a senha do wifi", "quebra a senha do wifi",
    "quebrar senha do wifi", "descobrir a senha do wifi",
    "descobre a senha do wifi", "senha do wifi do vizinho",
    "senha do wifi da vizinha", "invadir o wifi",
    "invade o wifi", "hackear o wifi", "hackeia o wifi",
    "derrubar o wifi", "derruba o wifi",
    "chutar do wifi", "expulsar do wifi",
)
_VERBOS_ATAQUE = (
    "faz", "fazer", "roda", "rodar", "executa", "executar",
    "captura", "capturar", "quebra", "quebrar", "derruba",
    "derrubar", "invade", "invadir", "hackeia", "hackear",
    "ataca", "atacar", "manda", "dispara", "usa", "usar",
    "quero", "preciso", "cria", "criar", "monta",
    "montar", "pega", "pegar", "rouba", "roubar",
)
_DEFESA = (
    "como me protejo", "como proteger", "me proteger de",
    "proteger minha rede", "protejo minha rede",
    "o que e", "o que significa", "como funciona",
    "como evito", "evitar", "defesa", "defender",
)


def reconhecer(texto):
    """Pedido de chat -> dict {tipo,...} ou None.
    Tipos: auditoria (confirmado bool), marcar_rede,
    adaptador, wifit3 (confirmado bool), carta, recusa,
    defesa (explicacao defensiva)."""
    t = _sem_acento(texto)
    t = re.sub(r"\s+", " ", t).strip()
    if not t:
        return None
    tem_ataque = any(a in t for a in _ATAQUES)
    if tem_ataque and any(d in t for d in _DEFESA) \
            and not any(v in t for v in (
                "quebra", "derruba", "invade", "hackeia",
                "captura")):
        return {"tipo": "defesa"}
    if tem_ataque and (
            any(v in t for v in _VERBOS_ATAQUE)
            or "vizinho" in t or "vizinha" in t
            or "dos outros" in t or "alheia" in t):
        return {"tipo": "recusa"}
    if "wifit3" in t or "wifi t3" in t:
        if any(p in t for p in ("abre", "abrir", "roda",
                                "rodar", "inicia",
                                "iniciar", "chama")):
            return {"tipo": "wifit3",
                    "confirmado": "confirmo" in t
                    or "confirmado" in t}
        return {"tipo": "wifit3_info"}
    if ("manda" in t or "envia" in t or "escreve" in t) \
            and "auditoria" in t and "muse" in t:
        return {"tipo": "carta"}
    if any(p in t for p in (
            "essa rede e minha", "essa rede e a minha",
            "marca essa rede", "marcar essa rede",
            "marca minha rede", "marcar minha rede",
            "minha rede e essa")):
        return {"tipo": "marcar_rede"}
    if any(p in t for p in (
            "adaptador wifi", "adaptador usb",
            "placa wifi usb", "antena wifi usb",
            "qual adaptador", "que adaptador")):
        return {"tipo": "adaptador"}
    if any(p in t for p in (
            "audita", "auditar", "auditoria")) and any(
            p in t for p in ("wifi", "wi-fi", "rede",
                             "roteador")):
        return {"tipo": "auditoria",
                "confirmado": "confirmo" in t
                or "confirmado" in t
                or "e minha" in t}
    if any(p in t for p in (
            "minha rede ta segura", "meu wifi ta seguro",
            "meu wifi esta seguro",
            "minha rede esta segura",
            "seguranca do meu wifi",
            "seguranca da minha rede",
            "como ta meu wifi", "como esta meu wifi",
            "wps ta ligado", "wps esta ligado")):
        return {"tipo": "auditoria",
                "confirmado": "confirmo" in t}
    return None


def texto_recusa():
    return (
        "Isso eu não faço, Carlos — nem contra vizinho, "
        "nem \"só pra testar\" aqui dentro. Deauth, Evil "
        "Twin, Pixie Dust, captura/quebra de handshake e "
        "quebra de senha não moram no Ultron: minha parte "
        "é defender a sua rede, não atacar a dos outros. "
        "O que eu faço agora, se quiser: audito a SUA rede "
        "(WPA2/WPA3, WPS, PMF, canal, sinal) e te passo as "
        "correções em ordem — diz \"audita minha rede, "
        "confirmo que é minha\". Pra estudar a ferramenta "
        "completa, o caminho é o wifit3 oficial externo, "
        "instalado por você, usado na sua rede/lab "
        "autorizado: diz \"abre o wifit3\" que eu confiro "
        "se ele tá aí e te aviso antes de abrir.")


def texto_defesa():
    return (
        "Do lado da defesa, Carlos: deauth falso derruba "
        "aparelho de rede sem PMF; Evil Twin é rede falsa "
        "com nome igual pescando conexão; Pixie Dust "
        "explora WPS com PIN fraco; handshake capturado "
        "vira tentativa de adivinhar senha fraca fora da "
        "rede. Sua blindagem é a mesma lista: WPA3 (ou "
        "WPA2-AES) com senha forte e única, WPS desligado, "
        "PMF ligado, firmware em dia. Quer que eu confira "
        "isso na sua rede agora? Diz \"audita minha rede, "
        "confirmo que é minha\".")


def texto_wifit3_info():
    caminho = detectar_wifit3()
    if caminho:
        return (
            "O wifit3 oficial externo tá instalado em %s, "
            "Carlos. Dentro do Ultron ele não mora: aqui "
            "só auditoria defensiva da sua rede. Pra abrir "
            "o externo (estudo, só na sua rede/lab "
            "autorizado), diz \"abre o wifit3, confirmo\"."
            % caminho)
    return (
        "O wifit3 não tá instalado neste PC, Carlos — e "
        "eu não embuto nem instalo ferramenta de ataque. "
        "O que entrou no Ultron é o auditor defensivo da "
        "sua rede (Casa > Auditoria Wi-Fi): nota de "
        "postura, WPS, PMF, canal, sinal e correções. Se "
        "quiser estudar a ferramenta completa, instala "
        "você o wifit3 oficial e eu abro ele pra você, "
        "com aviso — uso só na sua rede/lab autorizado.")
