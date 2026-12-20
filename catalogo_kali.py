# catalogo_kali.py — Ultron v7.12.2
# Auditoria do Kali (correcao do Senhor):
# NAO instalar programa nenhum. Ler o codigo
# fonte em TEXTO PURO, nada instalado nem
# executado sem aprovacao dele, entender o
# ataque, evoluir a defesa e testar so no
# laboratorio dele fechando a brecha. Fora, sempre: exploracao de
# terceiros, persistencia escondida,
# exfiltracao e engenharia social.
# Relatorio simples + conserto, sem jargao.
import re
import shutil
import unicodedata

FERRAMENTAS = (
    {"nome": "Nmap", "binarios": ("nmap",),
     "uso": "rede e portas abertas dos seus "
            "aparelhos",
     "alvo": "sua rede/aparelhos",
     "conserto": "porta aberta sem uso = fecha "
                 "no aparelho ou no roteador"},
    {"nome": "Nikto", "binarios": ("nikto",),
     "uso": "vulnerabilidade conhecida em painel "
            "web dos seus aparelhos",
     "alvo": "painel do seu aparelho",
     "conserto": "atualiza o firmware e troca a "
                 "senha de fabrica"},
    {"nome": "nuclei", "binarios": ("nuclei",),
     "uso": "vulnerabilidade conhecida nos seus "
            "aparelhos, com molde pronto",
     "alvo": "seu aparelho autorizado",
     "conserto": "corrige/atualiza o que ele "
                 "apontar, um por vez"},
    {"nome": "Kismet", "binarios": ("kismet",),
     "uso": "ouvir o Wi-Fi do seu repetidor/"
            "laboratorio (quem anuncia o que)",
     "alvo": "seu repetidor/laboratorio",
     "conserto": "WPA3 ou WPA2-AES, WPS "
                 "desligado, PMF ligado"},
    {"nome": "aircrack-ng",
     "binarios": ("aircrack-ng",),
     "uso": "forca da senha do SEU Wi-Fi no "
            "laboratorio",
     "alvo": "sua rede, no laboratorio",
     "conserto": "senha longa e unica (16+), "
                 "WPA3 quando der"},
    {"nome": "John the Ripper",
     "binarios": ("john",),
     "uso": "forca de senha sua, offline, no "
            "seu PC",
     "alvo": "hash/senha sua",
     "conserto": "senha longa e unica; trava de "
                 "tentativas na porta"},
    {"nome": "hashcat", "binarios": ("hashcat",),
     "uso": "forca de senha sua, offline, "
            "acelerado",
     "alvo": "hash/senha sua",
     "conserto": "senha longa e unica; trava de "
                 "tentativas na porta"},
    {"nome": "Wireshark",
     "binarios": ("wireshark", "tshark"),
     "uso": "trafego estranho na sua rede",
     "alvo": "sua rede",
     "conserto": "aparelho falando com destino "
                 "estranho = isola e confere"},
    {"nome": "tcpdump", "binarios": ("tcpdump",),
     "uso": "trafego estranho, leve, sem tela",
     "alvo": "sua rede",
     "conserto": "idem Wireshark, versao leve"},
    {"nome": "OWASP ZAP",
     "binarios": ("zaproxy", "zap.sh"),
     "uso": "painel web seu (so o seu)",
     "alvo": "seu painel autorizado",
     "conserto": "corrige o apontado no painel "
                 "e retesta"},
    {"nome": "Burp Suite",
     "binarios": ("burpsuite",),
     "uso": "painel web seu (so o seu)",
     "alvo": "seu painel autorizado",
     "conserto": "corrige o apontado no painel "
                 "e retesta"},
    {"nome": "binwalk", "binarios": ("binwalk",),
     "uso": "arquivo suspeito/firmware sem "
            "executar",
     "alvo": "arquivo seu",
     "conserto": "arquivo estranho nao abre; "
                 "quarentena e fonte oficial"},
    {"nome": "Autopsy", "binarios": ("autopsy",),
     "uso": "arquivo/disco suspeito sem executar",
     "alvo": "seu arquivo/disco",
     "conserto": "idem binwalk, analise maior"},
    {"nome": "Ghidra", "binarios": ("ghidra",),
     "uso": "APK/programa seu por dentro, sem "
            "rodar",
     "alvo": "seu APK/programa",
     "conserto": "permissao/segredo embutido = "
                 "nao instala"},
)

_FORA = ("Fora, sempre, Senhor: exploração de "
         "terceiros, persistência escondida, "
         "exfiltração e engenharia social. Só "
         "laboratório e aparelho seu/autorizado.")


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c)
                   ).lower()


def instalada(ferramenta, which=None):
    which = which or shutil.which
    return any(which(b)
               for b in ferramenta["binarios"])


def catalogo(which=None):
    return [dict(f, instalada=instalada(f, which))
            for f in FERRAMENTAS]


def proxima_leve(which=None):
    """A proxima da fila (ordem = leve/util
    primeiro), uma por vez."""
    for f in catalogo(which):
        if not f["instalada"]:
            return f
    return None


def texto_catalogo(which=None):
    # F4 (teste completo 18/12): catalogo e
    # curriculo de defesa diziam numeros
    # diferentes (14 x 22). A lista falada e a
    # do curriculo (22); as 14 daqui sao o
    # subconjunto com binario conferivel.
    try:
        import defesa_curriculo as _dc
        nomes_cur = [f[0] for f in _dc.FERRAMENTAS]
    except Exception:
        nomes_cur = []
    if nomes_cur:
        return (
            "Catálogo Kali defensivo, Senhor — %d "
            "ferramentas no currículo de defesa, "
            "sem instalar nada: %s. Estudo é "
            "leitura de fonte em texto puro, "
            "defesa e teste só no seu "
            "laboratório. Diz 'currículo de "
            "defesa' pra ver as etapas ou 'lição "
            "de defesa do nmap' pra detalhar uma. "
            % (len(nomes_cur),
               ", ".join(nomes_cur))) + _FORA
    itens = catalogo(which)
    nomes = ", ".join(f["nome"] for f in itens)
    return (
        "Catálogo Kali defensivo, Senhor — %d "
        "ferramentas, sem instalar nada: %s. "
        "Estudo é leitura de fonte em texto puro, "
        "defesa e teste só no seu laboratório. "
        % (len(itens), nomes)) + _FORA


def _achar(nome, which=None):
    alvo = _sem_acento(nome).strip()
    for f in catalogo(which):
        nomes = [_sem_acento(f["nome"])] + \
            list(f["binarios"])
        if any(alvo == n or alvo in n
               or n in alvo for n in nomes):
            return f
    return None


def plano_instalar(nome, which=None):
    """Correcao do Senhor: NAO instala programa.
    Plano e ler o codigo fonte em texto puro,
    entender o ataque e evoluir a defesa; nada
    executado sem aprovacao; teste so no
    laboratorio dele fechando a brecha."""
    f = _achar(nome, which)
    if not f:
        return ("Não achei essa no catálogo "
                "defensivo, Senhor. Diz “catálogo "
                "kali” que eu listo as leves.")
    return (
        "Não instalo programa, Senhor — nem o %s. "
        "O plano é: ler o código fonte dele em "
        "texto puro (nada instalado nem executado "
        "sem sua aprovação), entender como o "
        "ataque funciona, evoluir a defesa da "
        "casa e testar só no seu laboratório "
        "fechando a brecha. Ele mira: %s. Alvo "
        "de estudo: %s. Conserto que a defesa "
        "ganha: %s." % (f["nome"], f["uso"],
                        f["alvo"],
                        f["conserto"]))


def texto_relatorio(ferramenta, achados):
    """Relatorio simples + conserto."""
    f = _achar(ferramenta) or {"nome": ferramenta,
                               "conserto": ""}
    linhas = ["Relatório %s, Senhor (seu "
              "laboratório):" % f["nome"]]
    achados = [str(a) for a in (achados or [])]
    if achados:
        linhas += ["• " + a for a in achados]
        if f.get("conserto"):
            linhas.append("Conserto: %s."
                          % f["conserto"])
    else:
        linhas.append("• nada estranho achado "
                      "desta vez.")
    linhas.append(_FORA)
    return "\n".join(linhas)


def reconhecer(texto):
    t = " " + _sem_acento(texto).strip() + " "
    if not t.strip():
        return None
    if re.search(r"\b(nao|nunca)\b.{0,16}\b("
                 r"kali|instala|ferramenta)\b", t):
        return {"tipo": "kali_negado"}
    m = re.search(
        r"\b(?:instala(?:r)?|estuda(?:r)?|le|"
        r"ler|analisa(?:r)?)\s+(?:o\s+|a\s+)?"
        r"(nmap|nikto|nuclei|kismet|aircrack|"
        r"john|hashcat|wireshark|tcpdump|zap|"
        r"burp|binwalk|autopsy|ghidra)\b", t)
    if m:
        return {"tipo": "kali_instalar",
                "ferramenta": m.group(1)}
    m_area = re.search(
        r"\b(defesa|pesquisa|invasao|protege|"
        r"protecao)\b.{0,28}\b(bluetooth|nfc|"
        r"rfid|zigbee|z-?wave|matter|thread|"
        r"onvif|rtsp|cameras?)\b", t)
    if m_area:
        bruto = m_area.group(2)
        area = ("bluetooth" if bruto == "bluetooth"
                else "nfc" if bruto in ("nfc",
                                        "rfid")
                else "cameras" if bruto in (
                    "onvif", "rtsp", "camera",
                    "cameras") else "casa")
        return {"tipo": "defesa_area",
                "area": area}
    if re.search(r"\b(pesquisa|invasao)\b.{0,20}"
                 r"\b(defesa|laboratorio)\b", t) \
            or "defesa do laboratorio" in t:
        return {"tipo": "defesa_area", "area": ""}
    if re.search(r"\b(kali|catalogo de "
                 r"ferramentas|ferramentas de "
                 r"defesa|laboratorio de "
                 r"defesa)\b", t):
        return {"tipo": "kali_catalogo"}
    return None


# ---- pesquisa invasao x defesa (laboratorio) ----
# Conceito do ataque pra reconhecer + conserto.
# So aparelho dele/autorizado, relatorio+conserto;
# nenhum passo de ataque contra terceiro.
AREAS = {
    "wifi": (
        "Wi-Fi (aircrack/Kismet/Wifite/Reaver/"
        "Bully miram WPS e senha fraca)",
        "WPA3 (ou WPA2-AES forte), WPS DESLIGADO, "
        "PMF ligado, senha longa e única (16+). "
        "No seu repetidor de laboratório eu testo "
        "e provo que fechou."),
    "bluetooth": (
        "Bluetooth (btscanner/bluelog farejam; "
        "crackle mira pareamento fraco)",
        "Aparelho invisível quando não usa, parear "
        "só na hora de usar, firmware em dia, "
        "apagar pareamento velho."),
    "nfc": (
        "NFC/RFID (Proxmark3/mfoc miram cartão "
        "sem criptografia, de pertinho)",
        "Cartão com criptografia, limite baixo "
        "por aproximação, carteira com bloqueio "
        "RFID, aviso de compra ligado."),
    "casa": (
        "Casa inteligente Zigbee/Z-Wave/Matter/"
        "Thread (Kismet ouve o rádio)",
        "Código de pareamento guardado, UPnP "
        "desligado, rede separada pros aparelhos "
        "espertos, firmware em dia."),
    "cameras": (
        "Câmeras ONVIF/RTSP (pwneye e afins miram "
        "senha de fábrica e porta aberta)",
        "Senha única (nunca a de fábrica), RTSP "
        "com autenticação, ONVIF desligado se "
        "não usa, Telnet fechado, NENHUMA porta "
        "aberta pra internet, acesso de fora só "
        "por VPN, gravação local e alerta de "
        "acesso estranho."),
}


def texto_area(area=None):
    if area and area in AREAS:
        titulo, conserto = AREAS[area]
        return ("Defesa %s, Senhor:\n• Conserto: "
                "%s\n%s" % (titulo, conserto,
                            _FORA))
    linhas = ["Pesquisa invasão x defesa do seu "
              "laboratório, Senhor — conceito pra "
              "reconhecer + conserto, só nos seus "
              "aparelhos:"]
    for chave in ("wifi", "bluetooth", "nfc",
                  "casa", "cameras"):
        titulo, conserto = AREAS[chave]
        linhas.append("• %s\n  Conserto: %s"
                      % (titulo, conserto))
    linhas.append(_FORA)
    return "\n".join(linhas)
