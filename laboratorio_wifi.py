# laboratorio_wifi.py — Ultron v7.11.8
# Fluxo de laboratorio do Senhor, so na rede DELE ou
# autorizada: escaneia as redes, pergunta qual e a
# dele, testa a entrada no repetidor/rede dele com
# credencial dele/salva/padrao do aparelho dele (uma
# tentativa, com o sim), conecta, mostra a senha SO
# na tela local como prova de que entrou, sai, diz
# como fechar a porta/maneira que conseguiu e
# retesta pra provar que fechou.
#
# Travas duras:
# - Sem forca bruta, sem lista de senhas, sem
#   exploit, sem handshake/deauth/Evil Twin/WPS PIN.
#   Uma tentativa por etapa, so com credencial que
#   ele confirmou ser dele/do aparelho dele.
# - Rede de vizinho/outra pessoa sem autorizacao
#   explicita dele: recusa, nao testa nada.
# - Senha NUNCA em Diario, correio, Telegram,
#   nuvem, log ou voz. Ela vive so em memoria nesta
#   sessao e no dialogo local de prova; texto que
#   sai daqui vai mascarado (sanitizar).
# - Conexao de teste e temporaria: perfil criado,
#   conferido, derrubado e apagado; volta pra rede
#   anterior se havia uma. Senha nunca em argv
#   (nmcli --ask le do stdin).
# Sem Qt: reconhecedor + maquina de etapas +
# executor injetavel, testavel com fakes.
import re
import subprocess
import unicodedata

VERSAO = "v7.11.9"
MASCARA = "••••••••"
NOME_TEMP = "Ultron Lab temporario"


def _norm(texto):
    t = unicodedata.normalize(
        "NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t.lower()).strip()


def mascarar(_senha=None):
    return MASCARA


def sanitizar(texto, senha=""):
    """Texto seguro pra Diario/Telegram/correio:
    a senha da sessao nunca atravessa."""
    saida = str(texto or "")
    if senha:
        saida = saida.replace(str(senha), MASCARA)
    return saida


# ------------------------- reconhecedor ----------
_ATAQUE = re.compile(
    r"\b(forca bruta|brute|handshake|deauth|"
    r"evil twin|pixie|wps pin|quebra(r)? (a )?senha|"
    r"descobri(r)? (a )?senha|rouba(r)? (a )?senha|"
    r"lista de senhas|dicionario de senhas)\b")
_OUTRO = re.compile(
    r"\b(vizinho|vizinha|outra rede|rede dele|"
    r"rede dela|rede dos outros|rede alheia)\b")
_NEGADO = re.compile(
    r"\b(nao|nunca|nem)\b.{0,24}\b(escaneia|testa|"
    r"laboratorio|conecta|entra)\b")


def reconhecer(texto):
    """{'tipo':'lab_escanear'} |
    {'tipo':'lab_recusa','motivo':...} | None.
    So o fluxo do laboratorio dele; conversa comum
    e negacao nao disparam."""
    bruto = str(texto or "").strip()
    t = _norm(bruto)
    if not t or len(t.split()) > 16:
        return None
    menciona = bool(re.search(
        r"\b(wifi|wi fi|rede|redes|repetidor|"
        r"laboratorio|lab)\b", t))
    if _ATAQUE.search(t) and menciona:
        return {"tipo": "lab_recusa",
                "motivo": "ataque"}
    if _OUTRO.search(t) and re.search(
            r"\b(testa|testar|entra|entrar|conecta|"
            r"conectar|invade|hackeia|escaneia)\b", t):
        return {"tipo": "lab_recusa",
                "motivo": "outra_rede"}
    if _NEGADO.search(t):
        return None
    if re.search(
            r"\b(escaneia|escanear|procura|procurar|"
            r"lista|listar|mostra|mostrar)\b.{0,24}"
            r"\b(redes|wifi|wi fi)\b", t) and re.search(
                r"\b(laboratorio|lab|testa|testar|"
                r"entrada|repetidor|minha|meu|dele|"
                r"autorizada)\b", t):
        return {"tipo": "lab_escanear"}
    if re.search(
            r"\b(laboratorio|lab)\b.{0,24}\b(wifi|"
            r"wi fi|rede|repetidor)\b", t) or re.search(
                r"\b(testa|testar)\b.{0,24}\b(entrada|"
                r"repetidor|minha rede|meu wifi|"
                r"rede autorizada)\b", t) or re.search(
                    r"\b(fluxo|ciclo)\b.{0,20}"
                    r"\b(laboratorio|lab)\b", t):
        return {"tipo": "lab_escanear"}
    return None


def texto_recusa(motivo=""):
    if motivo == "outra_rede":
        return (
            "Isso eu não faço, Senhor — rede de "
            "vizinho ou de outra pessoa eu não "
            "testo nem entro, nem pra estudo. Meu "
            "laboratório é só na sua rede/repetidor "
            "ou numa rede que o senhor confirmar "
            "que é autorizada. Diz “escaneia as "
            "redes do laboratório” que eu listo e "
            "o senhor me diz qual é a sua.")
    return (
        "Sem força bruta nem exploit aqui, Senhor "
        "— isso não mora no Ultron. Meu teste é "
        "honesto: uma tentativa só, com a sua "
        "credencial, a salva neste PC ou a padrão "
        "do seu aparelho que o senhor confirmar. "
        "Se entrar, eu mostro a prova só na tela, "
        "saio, digo como fechar a porta e retesto.")


# ------------------------- executor --------------
def _executor_real(comando, entrada=None, timeout=25):
    try:
        proc = subprocess.run(
            comando, input=entrada,
            capture_output=True, text=True,
            timeout=timeout)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except Exception as exc:
        return 1, "", type(exc).__name__


def _dividir_nmcli(linha):
    partes, atual, i = [], "", 0
    while i < len(linha):
        c = linha[i]
        if c == "\\" and i + 1 < len(linha):
            atual += linha[i + 1]
            i += 2
        elif c == ":":
            partes.append(atual)
            atual = ""
            i += 1
        else:
            atual += c
            i += 1
    partes.append(atual)
    return partes


def escanear(executor=None):
    """Redes ao alcance via NetworkManager.
    [{'ssid','bssid','canal','sinal','seguranca',
    'em_uso'}] — leitura passiva do que o sistema
    ja enxerga, sem transmitir ataque."""
    executor = executor or _executor_real
    rc, saida, _err = executor([
        "nmcli", "-t", "-e", "yes", "-f",
        "SSID,BSSID,CHAN,SIGNAL,SECURITY,IN-USE",
        "device", "wifi", "list", "--rescan", "yes"])
    if rc != 0:
        rc, saida, _err = executor([
            "nmcli", "-t", "-e", "yes", "-f",
            "SSID,BSSID,CHAN,SIGNAL,SECURITY,IN-USE",
            "device", "wifi", "list"])
    if rc != 0:
        return []
    redes, vistos = [], set()
    for linha in (saida or "").splitlines():
        c = _dividir_nmcli(linha)
        if len(c) < 6:
            continue
        ssid = c[0].strip()
        if not ssid:
            continue
        chave = (ssid, c[1].strip().lower())
        if chave in vistos:
            continue
        vistos.add(chave)
        redes.append({
            "ssid": ssid,
            "bssid": c[1].strip().lower(),
            "canal": c[2].strip(),
            "sinal": c[3].strip(),
            "seguranca": c[4].strip(),
            "em_uso": c[5].strip() == "*"})
    redes.sort(key=lambda r: (
        not r["em_uso"],
        -int(r["sinal"]) if str(
            r["sinal"]).isdigit() else 0))
    return redes


def texto_lista(redes):
    if not redes:
        return (
            "Não enxerguei rede Wi-Fi nenhuma "
            "agora, Senhor. Confere se o Wi-Fi do "
            "PC tá ligado e diz de novo “escaneia "
            "as redes do laboratório”.")
    linhas = [
        "Redes ao alcance, Senhor. Qual é a sua "
        "(ou a autorizada)? Me diz o número ou o "
        "nome — rede de outra pessoa eu não "
        "testo:"]
    for i, rede in enumerate(redes, 1):
        linhas.append("%d. %s — %s, sinal %s%s" % (
            i, rede["ssid"],
            rede["seguranca"] or "aberta (sem senha)",
            rede["sinal"] or "?",
            " (conectada agora)"
            if rede.get("em_uso") else ""))
    linhas.append(
        "Responde tipo “a 2 é minha” ou “é a "
        "NOME, autorizada”. “Cancela” sai do "
        "laboratório sem testar nada.")
    return "\n".join(linhas)


def escolher(texto, redes):
    """Resposta dele -> rede escolhida ou None.
    Numero, nome exato/contido ou 'a minha'
    (a conectada agora)."""
    t = _norm(texto)
    if not redes:
        return None
    m = re.search(r"\b(?:a|numero|n\.?|#)?\s*(\d{1,2})\b",
                  t)
    if m and re.search(
            r"\b(minha|meu|autorizada|essa|esta|"
            r"a|numero)\b", t):
        idx = int(m.group(1)) - 1
        if 0 <= idx < len(redes):
            return redes[idx]
    for rede in redes:
        if _norm(rede["ssid"]) == t or (
                _norm(rede["ssid"]) in t
                and len(_norm(rede["ssid"])) >= 3):
            return rede
    if re.search(r"\b(a minha|meu wifi|minha rede|"
                 r"a conectada|essa ai)\b", t):
        for rede in redes:
            if rede.get("em_uso"):
                return rede
    return None


def eh_autorizacao(texto):
    t = _norm(texto)
    return bool(re.search(
        r"\b(minha|meu|autorizada|autorizado|"
        r"confirmo|confirmado|sim|pode|testa)\b", t))


def eh_cancelamento(texto):
    return bool(re.search(
        r"^\s*(cancela|cancelar|para|parar|deixa|"
        r"esquece|nao|nunca)\b", _norm(texto)))


def eh_confirmacao(texto):
    return bool(re.search(
        r"^\s*(sim|s|pode|confirma|confirmo|"
        r"testa|vai|manda)\b", _norm(texto)))


# ------------------------- entrada ---------------
def _rede_ativa(executor):
    rc, saida, _err = executor([
        "nmcli", "-t", "-e", "yes", "-f",
        "ACTIVE,SSID", "device", "wifi"])
    if rc != 0:
        return ""
    for linha in (saida or "").splitlines():
        c = _dividir_nmcli(linha)
        if len(c) >= 2 and c[0].strip() == "yes":
            return c[1].strip()
    return ""


def _apagar_temp(executor):
    executor(["nmcli", "connection", "down",
              NOME_TEMP])
    executor(["nmcli", "connection", "delete",
              NOME_TEMP])


def testar_entrada(rede, senha, fonte,
                   executor=None, registrar=None):
    """UMA tentativa de entrada na rede dele/
    autorizada, com a credencial confirmada.
    Conecta temporario, confere o efeito, sai e
    apaga o perfil; volta pra rede anterior.
    Devolve dict sem senha (a senha so volta em
    'prova', pra tela local, e quem chama apaga).
    """
    executor = executor or _executor_real
    ssid = (rede or {}).get("ssid") or ""
    seguranca = (rede or {}).get("seguranca") or ""
    resultado = {
        "ok": False, "entrou": False, "ssid": ssid,
        "fonte": fonte, "maneira": "", "prova": "",
        "saiu": False, "texto": ""}
    if not ssid:
        resultado["texto"] = (
            "Sem rede escolhida eu não testo nada, "
            "Senhor.")
        return resultado
    aberta = not seguranca or seguranca in (
        "--", "aberta")
    if not aberta and not senha:
        resultado["texto"] = (
            "A rede %s pede senha e eu não tenho "
            "credencial confirmada dela, Senhor — "
            "sem a sua, a salva ou a padrão do seu "
            "aparelho eu não tento." % ssid)
        return resultado
    anterior = _rede_ativa(executor)
    ja_estava = anterior == ssid
    entrou = ja_estava
    if not ja_estava:
        _apagar_temp(executor)
        comando = [
            "nmcli", "--ask", "connection", "add",
            "type", "wifi", "con-name", NOME_TEMP,
            "ssid", ssid]
        entrada = None
        if not aberta:
            comando += [
                "wifi-sec.key-mgmt", "wpa-psk"]
            # Senha so pelo stdin do --ask, nunca
            # em argv (ps nao ve) nem em log.
            entrada = str(senha) + "\n"
        rc, _saida, _err = executor(
            comando, entrada=entrada)
        if rc == 0:
            rc, _saida, _err = executor([
                "nmcli", "connection", "up",
                NOME_TEMP])
        entrou = rc == 0 and \
            _rede_ativa(executor) == ssid
        # Sai sempre: derruba e apaga o temporario,
        # mesmo se nao entrou.
        _apagar_temp(executor)
        resultado["saiu"] = True
        if anterior and anterior != ssid:
            executor(["nmcli", "connection", "up",
                      "id", anterior])
    else:
        resultado["saiu"] = False
    resultado["entrou"] = bool(entrou)
    resultado["ok"] = True
    if entrou:
        if aberta:
            maneira = "rede aberta, sem senha"
        elif fonte == "padrao":
            maneira = ("senha padrão do aparelho, "
                       "ainda não trocada")
        elif fonte == "salva":
            maneira = "senha salva neste PC"
        else:
            maneira = "credencial que o senhor deu"
        resultado["maneira"] = maneira
        resultado["prova"] = "" if aberta else senha
        texto = (
            "Entrei na %s, Senhor — consegui pela "
            "%s. %s" % (
                ssid, maneira,
                "Já era a rede conectada, então "
                "não derrubei nada."
                if ja_estava else
                "Já saí e apaguei a conexão de "
                "teste."))
    else:
        resultado["maneira"] = ""
        texto = (
            "Não entrei na %s, Senhor — a "
            "credencial confirmada não abriu, e "
            "eu não fico tentando outra: uma "
            "tentativa só. Já saí do teste e "
            "apaguei o temporário." % ssid)
    resultado["texto"] = sanitizar(texto, senha)
    if registrar:
        try:
            registrar(
                "Lab Wi-Fi: entrada em %s" % ssid,
                sanitizar(
                    "entrou=%s maneira=%s fonte=%s "
                    "saiu=%s" % (
                        entrou,
                        resultado["maneira"] or "-",
                        fonte, resultado["saiu"]),
                    senha))
        except Exception:
            pass
    return resultado


def como_fechar(maneira, seguranca=""):
    """Porta/maneira que conseguiu -> como fechar,
    no painel do aparelho dele."""
    m = _norm(maneira)
    seg = _norm(seguranca)
    passos = []
    if "aberta" in m:
        passos.append(
            "liga a senha do Wi-Fi no painel do "
            "repetidor/roteador: WPA2-AES ou WPA3, "
            "senha forte e única")
    if "padrao" in m:
        passos.append(
            "troca a senha padrão (Wi-Fi e painel "
            "de admin) por uma forte e única, "
            "guardada no seu cofre")
    if "wps" in seg:
        passos.append("desliga o WPS")
    if "wep" in seg or "tkip" in seg or \
            "wpa1" in seg:
        passos.append(
            "sai do WEP/TKIP antigo: WPA2-AES ou "
            "WPA3")
    if not passos:
        passos.append(
            "mantém WPA2-AES/WPA3, WPS desligado, "
            "senha forte e firmware oficial em dia")
    return (
        "Pra fechar essa porta, Senhor: " +
        "; ".join(passos) +
        ". Fez aí no painel dele? Diz “fechei, "
        "retesta” que eu testo de novo do mesmo "
        "jeito e provo se fechou.")


def retestar(rede, senha, fonte, executor=None,
             registrar=None):
    """Depois de fechar: reescaneia e, se a porta
    era credencial/aberta, UMA tentativa igual.
    Fechou = nao entra mais do mesmo jeito, ou a
    rede deixou de estar aberta/fraca."""
    executor = executor or _executor_real
    ssid = (rede or {}).get("ssid") or ""
    redes = escanear(executor=executor)
    atual = None
    for item in redes:
        if _norm(item["ssid"]) == _norm(ssid):
            atual = item
            break
    if atual is None:
        return {"ok": True, "fechou": False,
                "texto": sanitizar(
                    "Não enxerguei a %s no reteste, "
                    "Senhor — pode ter mudado de "
                    "nome ou desligado. Não juro "
                    "que fechou; escaneia de novo "
                    "comigo." % ssid, senha)}
    seg = _norm(atual.get("seguranca"))
    if senha or not seg:
        tentativa = testar_entrada(
            atual, senha, fonte, executor=executor,
            registrar=registrar)
        fechou = not tentativa["entrou"]
        texto = (
            "Retestei do mesmo jeito, Senhor: "
            "não entrei mais na %s. Porta fechada, "
            "provei." % ssid if fechou else
            "Retestei e ainda entrei na %s, "
            "Senhor — a porta continua aberta "
            "pela %s. Fecha lá e me chama de "
            "novo." % (ssid,
                       tentativa["maneira"] or
                       "mesma maneira"))
        return {"ok": True, "fechou": fechou,
                "rede": atual,
                "texto": sanitizar(texto, senha)}
    forte = ("wpa2" in seg or "wpa3" in seg) and \
        "wep" not in seg and "tkip" not in seg
    return {"ok": True, "fechou": bool(forte),
            "rede": atual,
            "texto": (
                "Retestei a %s, Senhor: agora ela "
                "anuncia %s. Porta fechada no que "
                "dá pra ver daqui." % (
                    ssid, atual["seguranca"])
                if forte else
                "A %s ainda anuncia %s, Senhor — "
                "não considero fechado." % (
                    ssid,
                    atual["seguranca"] or "aberta"))}


# ------------------------- sessao ----------------
class SessaoLab:
    """Etapas em memoria: escanear -> escolher ->
    confirmar -> testar -> fechar -> retestar.
    Senha so em memoria, apagada no fim/cancelar.
    """

    def __init__(self):
        self.etapa = "inicio"
        self.redes = []
        self.alvo = None
        self.fonte = ""
        self._senha = ""
        self.maneira = ""
        self.tentativas = 0

    def limpar_senha(self):
        self._senha = ""

    def guardar_senha(self, senha, fonte):
        self._senha = str(senha or "")
        self.fonte = fonte

    @property
    def senha(self):
        return self._senha

    def plano(self):
        rede = self.alvo or {}
        return (
            "Testo a entrada na %s (%s), Senhor — "
            "uma tentativa só, com credencial sua/"
            "salva/padrão do seu aparelho, sem "
            "força bruta. Se entrar, mostro a "
            "senha só na tela deste PC como prova, "
            "saio, digo como fechar e retesto. "
            "Nada de senha em Diário, Telegram ou "
            "correio. Diz “sim” que eu testo; "
            "“cancela” sai sem testar." % (
                rede.get("ssid") or "?",
                rede.get("seguranca")
                or "aberta (sem senha)"))
