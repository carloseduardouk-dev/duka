# tela_escura.py — Ultron v7.4.9
# Pedido do Senhor (frases exatas dele): "arruma a
# tela" e "tela ta escura" — diagnosticar/corrigir
# tela escura (driver GT 730/energia), SEMPRE com
# confirmacao dele antes de qualquer correcao.
#
# Regras duras:
# - Diagnostico NAO muda nada: so leituras (xrandr
#   --query/--verbose, xset q, gsettings get, sysfs
#   do driver). Causa provavel em frase simples +
#   opcoes curtas numeradas.
# - Correcao so apos "sim" explicito dele (fluxo de
#   acao pendente do entalho), UMA por vez, a opcao
#   que ele escolheu (padrao: a primeira).
# - Nunca sudo, nunca instalar/trocar driver sozinho,
#   nunca reiniciar sozinho. Driver nouveau x NVIDIA
#   e so diagnostico: trocar e pelo Gerenciador de
#   Drivers, com ele clicando.
# - Reversivel quando possivel: guarda o valor de
#   antes, confere o efeito lendo de volta e, se
#   piorar/nao conferir, desfaz e avisa curto.
# - Diario honesto (entalho): diagnostico, proposta,
#   sim/nao, aplicado/desfeito. Sem "sim" = zero
#   mudancas (testado com fakes).
# Sem Qt aqui: testavel com runner falso.
import os
import re
import shutil
import subprocess
import time
import unicodedata


def _normalizar(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    t = re.sub(r"^(por favor |pfv )", "", t)
    t = re.sub(r"\s+(por favor|pfv|agora|viu)$", "", t)
    return t


def reconhecer_tela_escura(texto):
    """Frases exatas dele + typos/parafrases, ancorado.
    Conversa comum nao e roubada: 'tela preta do
    filme', 'arruma a tela do celular', 'a tela do
    cinema' seguem conversa. 'aumenta o brilho' segue
    o comando de brilho de sempre (instantaneo)."""
    t = _normalizar(texto)
    if not t or len(t) > 70:
        return None
    if re.search(r"\b(celular|filme|cinema|serie|tv|"
                 r"youtube|jogo|foto|ontem|documento)\b",
                 t):
        return None
    tela = r"(?:tela|tella|monitor|monito)"
    padroes = (
        # frases exatas dele
        r"^arruma (?:a |minha |essa )?" + tela + r"$",
        r"^(?:a |minha )?" + tela
        + r" (?:ta|esta|tava|ficou) "
          r"(?:escura|escuro|preta|preto|apagada|"
          r"apagado|sem brilho)$",
        r"^" + tela + r" escura$",
        # parafrases/typos
        r"^(?:a |minha )?" + tela
        + r" escureceu$",
        r"^escureceu (?:a |minha )?" + tela + r"$",
        r"^(?:diagnostica|diagnosticar|verifica|"
        r"verificar|olha|ve|checa) (?:a |minha )?"
        + tela + r"$",
        r"^diagnostico (?:da |de )?" + tela + r"$",
        r"^(?:conserta|consertar|corrige|corrigir|"
        r"resolve|resolver) (?:a |minha )?" + tela
        + r"(?: escura| preta)?$",
        r"^(?:a |minha )?" + tela
        + r" (?:ta|esta) apagando$",
        r"^(?:problema|erro) (?:na |da )?" + tela + r"$",
        # "tela preta" sozinha/curta e pedido dele;
        # frase longa com contexto segue conversa
        r"^(?:a |minha )?" + tela + r" preta$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "tela_escura_diagnostico"}
    return None


def _rodar_real(argv, timeout=5):
    """(ok, saida). Sem shell, sem sudo — nunca."""
    if not argv or argv[0] == "sudo":
        return False, ""
    if not shutil.which(argv[0]):
        return False, ""
    try:
        proc = subprocess.run(
            argv, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, timeout=timeout)
        return proc.returncode == 0, \
            proc.stdout.decode("utf-8", "replace")
    except Exception:
        return False, ""


def _driver_sysfs(raiz_sys="/sys"):
    """Driver da GPU pelo sysfs (nouveau/nvidia/...).
    So leitura. '' se nao deu pra ler."""
    try:
        base = os.path.join(raiz_sys, "class", "drm")
        for nome in sorted(os.listdir(base)):
            if not re.match(r"^card\d+$", nome):
                continue
            caminho = os.path.join(
                base, nome, "device", "driver")
            try:
                driver = os.path.basename(
                    os.path.realpath(caminho)).lower()
            except Exception:
                driver = ""
            if driver:
                return driver
    except Exception:
        pass
    return ""


def diagnosticar(rodar=None, raiz_sys="/sys"):
    """So leituras — nao muda nada. Devolve dict com
    achados, causa provavel (frase simples) e opcoes
    de correcao (cada uma com comandos sem sudo,
    desfazer e como conferir)."""
    rodar = rodar or _rodar_real
    achados = {}

    # Saidas de video + modo atual (xrandr --query)
    saidas = []
    ok, saida = rodar(["xrandr", "--query"])
    if ok:
        for linha in saida.splitlines():
            m = re.match(r"^(\S+) connected( primary)?"
                         r"(?: (\d+x\d+))?", linha)
            if m:
                saidas.append({
                    "nome": m.group(1),
                    "primary": bool(m.group(2)),
                    "modo": m.group(3) or ""})
    achados["saidas"] = saidas
    principal = next(
        (s for s in saidas if s["primary"]),
        saidas[0] if saidas else None)
    achados["saida_principal"] = \
        principal["nome"] if principal else ""

    # Brilho por saida (xrandr --verbose, leitura)
    brilho = None
    ok, saida = rodar(["xrandr", "--verbose"])
    if ok and principal:
        dentro = False
        for linha in saida.splitlines():
            m = re.match(r"^(\S+) connected\b", linha)
            if m:
                dentro = m.group(1) == principal["nome"]
                continue
            if re.match(r"^\S+ disconnected\b", linha):
                dentro = False
            if dentro:
                m = re.search(r"Brightness:\s*([0-9.]+)",
                              linha)
                if m:
                    brilho = int(round(
                        float(m.group(1)) * 100))
                    break
    achados["brilho_pct"] = brilho

    # DPMS/economia (xset q, leitura)
    dpms = {"ligado": None, "monitor": "",
            "off_s": None}
    ok, saida = rodar(["xset", "q"])
    if ok:
        if "DPMS is Enabled" in saida:
            dpms["ligado"] = True
        elif "DPMS is Disabled" in saida:
            dpms["ligado"] = False
        m = re.search(r"Monitor is (\w+)", saida)
        if m:
            dpms["monitor"] = m.group(1)
        m = re.search(r"Off:\s*(\d+)", saida)
        if m:
            dpms["off_s"] = int(m.group(1))
    achados["dpms"] = dpms

    # Energia do Cinnamon (gsettings get, leitura)
    energia = {}
    for chave, caminho in (
            ("sleep_display_ac",
             "org.cinnamon.settings-daemon.plugins.power"),
            ("idle_delay",
             "org.cinnamon.desktop.session")):
        nome = chave.replace("_", "-")
        ok, saida = rodar(
            ["gsettings", "get", caminho, nome])
        if ok:
            m = re.search(r"(\d+)", saida)
            energia[chave] = int(m.group(1)) if m \
                else None
    achados["energia"] = energia

    # Driver (sysfs, leitura)
    achados["driver"] = _driver_sysfs(raiz_sys)

    # ---- causa provavel + opcoes (ordem: mais
    # provavel/segura primeiro) ----
    causas = []
    opcoes = []
    nome_saida = achados["saida_principal"]

    if dpms["monitor"] and dpms["monitor"] != "On":
        causas.append(
            "a economia de energia apagou o monitor "
            "(DPMS)")
        opcoes.append({
            "id": "acordar_tela",
            "rotulo": "acordar a tela agora",
            "comandos": [["xset", "dpms", "force",
                          "on"]],
            "desfazer": [],
            "conferir": "monitor_on"})
    if brilho is not None and brilho < 70 and nome_saida:
        causas.append(
            "o brilho da saída %s tá em %d%%"
            % (nome_saida, brilho))
        opcoes.append({
            "id": "brilho_100",
            "rotulo": "brilho da tela em 100%% "
                      "(tá em %d%%)" % brilho,
            "comandos": [["xrandr", "--output",
                          nome_saida, "--brightness",
                          "1.00"]],
            "desfazer": [["xrandr", "--output",
                          nome_saida, "--brightness",
                          "%.2f" % (brilho / 100.0)]],
            "conferir": "brilho_100",
            "antes": brilho})
    if principal and not principal["modo"] and nome_saida:
        causas.append(
            "a saída %s tá conectada sem modo de "
            "vídeo ativo" % nome_saida)
        opcoes.append({
            "id": "saida_auto",
            "rotulo": "ligar a saída %s no modo "
                      "automático dela" % nome_saida,
            "comandos": [["xrandr", "--output",
                          nome_saida, "--auto"]],
            "desfazer": [],
            "conferir": "saida_com_modo"})
    sleep_ac = energia.get("sleep_display_ac")
    if sleep_ac:
        causas.append(
            "a energia do Mint apaga a tela em %d s "
            "sem uso" % sleep_ac)
        opcoes.append({
            "id": "energia_nao_apagar",
            "rotulo": "não apagar a tela sozinha "
                      "(energia do Mint)",
            "comandos": [[
                "gsettings", "set",
                "org.cinnamon.settings-daemon."
                "plugins.power",
                "sleep-display-ac", "0"]],
            "desfazer": [[
                "gsettings", "set",
                "org.cinnamon.settings-daemon."
                "plugins.power",
                "sleep-display-ac", str(sleep_ac)]],
            "conferir": "energia_zero",
            "antes": sleep_ac})
    if dpms["ligado"] and dpms["off_s"]:
        causas.append(
            "o DPMS apaga o monitor em %d s sem uso"
            % dpms["off_s"])
        opcoes.append({
            "id": "dpms_desligar_sessao",
            "rotulo": "desligar o apagar automático "
                      "nesta sessão (DPMS)",
            "comandos": [["xset", "-dpms"],
                         ["xset", "s", "off"]],
            "desfazer": [["xset", "+dpms"],
                         ["xset", "s", "on"]],
            "conferir": "dpms_desligado"})
    if not saidas:
        causas.append(
            "não li nenhuma saída de vídeo conectada "
            "(xrandr não respondeu ou cabo/saída)")
    driver = achados["driver"]
    if driver == "nouveau":
        causas.append(
            "o driver é o livre nouveau (GT 730): "
            "ele às vezes deixa a tela escura; trocar "
            "pro NVIDIA é pelo Gerenciador de "
            "Drivers, com você clicando — não instalo "
            "nem troco driver sozinho, Senhor")
    elif driver == "nvidia":
        causas.append(
            "o driver é o NVIDIA proprietário e tá "
            "carregado")
    elif driver:
        causas.append("o driver de vídeo é o %s"
                      % driver)
    else:
        causas.append(
            "não consegui ler o driver de vídeo")

    return {"achados": achados, "causas": causas,
            "opcoes": opcoes,
            "quando": time.time()}


def texto_diagnostico(diag):
    """Frases curtas e simples, opcoes numeradas.
    Nada foi mudado — e diz isso."""
    linhas = ["Diagnostiquei sem mudar nada, Senhor."]
    if diag["causas"]:
        linhas.append("Causa provável: %s."
                      % "; ".join(diag["causas"]))
    if any(o.get("id") == "brilho_100"
           for o in diag["opcoes"]):
        linhas.append(
            "(Ideia do brilho via xrandr surrupiada "
            "com crédito de bladeofzion/dimmer no "
            "GitHub; nenhum código de lá roda aqui.)")
    if diag["opcoes"]:
        linhas.append("Posso corrigir, uma por vez, "
                      "só com seu 'sim':")
        for i, opcao in enumerate(diag["opcoes"], 1):
            linhas.append("%d. %s" % (i, opcao["rotulo"]))
        linhas.append(
            "Diz 'sim' pra opção 1, ou 'sim, opção N'. "
            "'Não' e eu não mexo em nada.")
    else:
        linhas.append(
            "Não achei correção segura pra aplicar "
            "daqui, Senhor. Confere cabo e entrada "
            "do monitor; driver eu não troco sozinho.")
    return "\n".join(linhas)


def _conferir(diag_antes, opcao, rodar, raiz_sys):
    """Le de volta e diz se o efeito aconteceu."""
    depois = diagnosticar(rodar=rodar, raiz_sys=raiz_sys)
    achados = depois["achados"]
    tipo = opcao.get("conferir")
    if tipo == "brilho_100":
        brilho = achados.get("brilho_pct")
        return brilho is not None and brilho >= 95
    if tipo == "monitor_on":
        return achados["dpms"].get("monitor") == "On"
    if tipo == "dpms_desligado":
        return achados["dpms"].get("ligado") is False
    if tipo == "energia_zero":
        return achados["energia"].get(
            "sleep_display_ac") == 0
    if tipo == "saida_com_modo":
        return any(s["modo"]
                   for s in achados["saidas"])
    return True


def aplicar_correcao(diag, indice=0, rodar=None,
                     raiz_sys="/sys", confirmado=False):
    """Aplica SO a opcao escolhida, e so com o 'sim'
    dele (confirmado=True vem do fluxo de pendencia).
    Sem confirmacao: zero comandos. Confere o efeito;
    nao conferiu/piorou: desfaz (se reversivel) e
    avisa. Nunca sudo/driver/reinicio."""
    rodar = rodar or _rodar_real
    if not confirmado:
        return {"ok": False, "aplicado": False,
                "texto": "Sem seu 'sim' eu não mexo "
                         "em nada, Senhor."}
    opcoes = diag.get("opcoes") or []
    if not (0 <= indice < len(opcoes)):
        return {"ok": False, "aplicado": False,
                "texto": "Essa opção não existe, "
                         "Senhor. Diagnostica de novo "
                         "com 'arruma a tela'."}
    opcao = opcoes[indice]
    for argv in opcao["comandos"]:
        if not argv or argv[0] == "sudo":
            return {"ok": False, "aplicado": False,
                    "texto": "Não rodo sudo sozinho, "
                             "Senhor. Parei antes."}
    for argv in opcao["comandos"]:
        ok, _saida = rodar(argv)
        if not ok:
            _desfazer(opcao, rodar)
            return {"ok": False, "aplicado": False,
                    "texto": "Tentei '%s', Senhor, mas "
                             "não deu. Desfiz o que "
                             "dava e não piorei nada."
                             % opcao["rotulo"]}
    if _conferir(diag, opcao, rodar, raiz_sys):
        return {"ok": True, "aplicado": True,
                "texto": "Pronto, Senhor: %s. Conferi "
                         "lendo de volta. Se não "
                         "melhorou, diz 'arruma a tela' "
                         "que eu vejo a próxima opção."
                         % opcao["rotulo"]}
    desfeito = _desfazer(opcao, rodar)
    return {"ok": False, "aplicado": False,
            "desfeito": desfeito,
            "texto": "Apliquei '%s', Senhor, mas não "
                     "conferiu o efeito. %s"
                     % (opcao["rotulo"],
                        "Desfiz e voltei como tava."
                        if desfeito else
                        "Não tinha desfazer seguro; "
                        "confere a tela, por favor.")}


def _desfazer(opcao, rodar):
    comandos = opcao.get("desfazer") or []
    if not comandos:
        return False
    sucesso = True
    for argv in comandos:
        if argv and argv[0] != "sudo":
            ok, _saida = rodar(argv)
            sucesso = sucesso and ok
    return sucesso
