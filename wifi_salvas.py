# wifi_salvas.py — Ultron v7.11.6
# Ensino do Senhor: Python subprocess nas redes
# Wi-Fi SALVAS do proprio PC (NetworkManager/nmcli).
# Listar redes salvas e recuperar a propria senha
# esquecida, SO a pedido do dono, mascarada por
# padrao; revelar SO na tela local dele, com
# confirmacao. Nunca Diario/correio/Telegram/
# nuvem/log, nunca outro aparelho/vizinho. Sudo so
# com a senha guardada no cofre e o sim dele, se o
# sistema exigir. Sem Qt: reconhecedor + nmcli
# testaveis com executor falso.
import re
import subprocess
import unicodedata

MASCARA = "••••••••"


def _norm(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t
                if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t.lower()).strip()


_OUTRO = re.compile(
    r"\b(vizinho|vizinha|outro aparelho|outra pessoa|"
    r"celular d(?:o|a|ele|ela)|telefone d(?:o|a|ele|ela)|pc d(?:o|a|ele|ela)|"
    r"computador d(?:o|a|ele|ela)|roteador d(?:o|a|ele|ela))\b")
_NEGADO = re.compile(r"\b(nao|nunca|nem)\b")


def reconhecer(texto):
    """{'tipo':'wifi_listar'} |
    {'tipo':'wifi_revelar','rede':ssid|''} |
    {'tipo':'wifi_outro'} | None. So rede salva
    NESTE PC; vizinho/outro aparelho = recusa."""
    bruto = str(texto or "").strip()
    t = _norm(bruto)
    if not t or len(t.split()) > 14:
        return None
    if _NEGADO.search(t):
        return None
    menciona = bool(re.search(
        r"\b(wifi|wi fi|rede|redes)\b", t))
    if not menciona:
        return None
    if _OUTRO.search(t) and re.search(
            r"\b(senha|rede|wifi)\b", t):
        return {"tipo": "wifi_outro"}
    # Listar redes salvas
    if re.search(
            r"^(lista|listar|mostra|mostrar|quais|"
            r"ve|ver)\b.*\bredes?\b.*\bsalvas?\b", t) \
            or re.search(
                r"\bredes?\b.*\bsalvas?\b.*\b(pc|"
                r"computador|aqui)\b", t) \
            or t in ("redes wifi salvas",
                     "redes salvas",
                     "wifi salvos"):
        return {"tipo": "wifi_listar"}
    # Revelar/recuperar a propria senha salva
    m = re.search(
        r"\b(?:senha|password)\b.*?"
        r"(?:do|da|de)\s+(?:wifi|wi fi|rede)\s+"
        r"(?:salva\s+)?(.+)$", t)
    pedido_senha = bool(re.search(
        r"\b(mostra|mostrar|revela|revelar|recupera|"
        r"recuperar|esqueci|qual|lembra|ve|ver)\b"
        r".*\bsenha\b", t)) or bool(m)
    if pedido_senha and re.search(
            r"\b(wifi|wi fi|rede|salva)\b", t):
        rede = ""
        if m:
            rede = m.group(1).strip(" .!?\"'")
            # Nome original (com maiuscula/acento):
            # pega o trecho final do texto bruto.
            bruto_limpo = bruto.strip(" .!?\"'")
            if rede and len(bruto_limpo) >= len(rede):
                rede = bruto_limpo[-len(rede):]
            if rede in ("salva", "salvo", "aqui",
                        "do pc", "deste pc"):
                rede = ""
        return {"tipo": "wifi_revelar", "rede": rede}
    return None


def _executor_real(comando, entrada=None, timeout=8):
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


def listar_redes(executor=None):
    """Redes Wi-Fi salvas neste PC via nmcli.
    [{'nome','ativa'}] — senha NUNCA aqui."""
    executor = executor or _executor_real
    rc, saida, _err = executor([
        "nmcli", "-t", "-e", "yes", "-f",
        "NAME,TYPE,DEVICE", "connection", "show"])
    if rc != 0:
        return []
    redes = []
    for linha in (saida or "").splitlines():
        campos = _dividir_nmcli(linha)
        if len(campos) < 2:
            continue
        nome, tipo = campos[0].strip(), campos[1].strip()
        dispositivo = campos[2].strip() \
            if len(campos) > 2 else ""
        if tipo == "802-11-wireless" and nome:
            redes.append({"nome": nome,
                          "ativa": bool(dispositivo)})
    return redes


def _ler_psk(nome, executor, senha_sudo=None):
    comando = ["nmcli", "-s", "-g",
               "802-11-wireless-security.psk",
               "connection", "show", nome]
    rc, saida, _err = executor(comando)
    senha = (saida or "").strip()
    if rc == 0 and senha:
        return senha, False
    # Sistema exigiu privilegio: sudo SO com a
    # senha guardada (stdin, nunca argv/log) e so
    # porque o dono confirmou o revelar.
    if senha_sudo:
        rc, saida, _err = executor(
            ["sudo", "-k", "-S", "-p", ""] + comando,
            entrada=str(senha_sudo) + "\n")
        senha = (saida or "").strip()
        if rc == 0 and senha:
            return senha, True
    return "", False


def recuperar_senha(rede="", executor=None,
                    senha_sudo=None):
    """Senha da rede salva NESTE PC. Devolve dict
    {ok, rede, senha, usou_sudo, erro} — a senha
    so existe neste retorno, pra tela local apos
    confirmacao; quem chama nunca registra."""
    executor = executor or _executor_real
    redes = listar_redes(executor=executor)
    if not redes:
        return {"ok": False, "rede": "", "senha": "",
                "usou_sudo": False,
                "erro": "não achei rede Wi-Fi salva "
                        "neste PC"}
    alvo = None
    pedido = _norm(rede)
    if pedido:
        for item in redes:
            if _norm(item["nome"]) == pedido:
                alvo = item
                break
        if alvo is None:
            for item in redes:
                if pedido in _norm(item["nome"]):
                    alvo = item
                    break
        if alvo is None:
            return {"ok": False, "rede": "",
                    "senha": "", "usou_sudo": False,
                    "erro": "essa rede não está salva "
                            "neste PC, Senhor — só "
                            "recupero senha salva aqui"}
    else:
        ativas = [r for r in redes if r["ativa"]]
        alvo = ativas[0] if ativas else redes[0]
    senha, usou_sudo = _ler_psk(
        alvo["nome"], executor, senha_sudo=senha_sudo)
    if not senha:
        return {"ok": False, "rede": alvo["nome"],
                "senha": "", "usou_sudo": usou_sudo,
                "erro": "a rede %s está salva, mas o "
                        "sistema não me entregou a "
                        "senha dela" % alvo["nome"]}
    return {"ok": True, "rede": alvo["nome"],
            "senha": senha, "usou_sudo": usou_sudo,
            "erro": ""}


def mascarar(_senha=None):
    """Mascara fixa: nem o tamanho vaza."""
    return MASCARA


def texto_lista(redes):
    if not redes:
        return ("Não achei rede Wi-Fi salva neste "
                "PC, Senhor.")
    linhas = ["Redes Wi-Fi salvas neste PC, Senhor "
              "(senha mascarada):"]
    for item in redes:
        linhas.append("- %s%s: %s" % (
            item["nome"],
            " (conectada agora)" if item.get("ativa")
            else "", MASCARA))
    linhas.append(
        "Pra ver uma senha, diz aqui na tela do PC: "
        "\"mostra a senha do wifi NOME\" — eu peço "
        "confirmação e mostro só aqui, nunca no "
        "Telegram.")
    return "\n".join(linhas)


def plano_revelar(rede=""):
    alvo = (" da rede %s" % rede) if rede else \
        " da rede Wi-Fi salva"
    return ("Posso mostrar a senha%s, Senhor — só "
            "aqui na tela deste PC, depois do seu "
            "\"sim\". Não mando pro Telegram, correio "
            "nem Diário. Se o sistema exigir, uso a "
            "senha guardada no cofre. Confirma?"
            % alvo)
