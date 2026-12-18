# defesa_curriculo.py — Ultron v7.18.7
# Curriculo de defesa (ordem do Senhor 18/12):
# aprender as ferramentas normais de invasao
# (Kali e afins) pra se proteger delas.
# Regra dura: NAO instala Kali nem ferramenta
# no PC principal. Le documentacao/codigo
# fonte oficial em TEXTO PURO, entende o
# principio do ataque, os sinais e a defesa.
# Teste so no laboratorio/aparelho do Senhor,
# com ele escolhendo o alvo, prova so na tela
# dele, fecha a brecha e retesta ate nao
# entrar. Terceiro: nunca.
import json
import os
import re
import unicodedata

ESTADO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "defesa_curriculo_estado.json")

REGRAS = (
    "Regras do laboratório, Senhor: sem "
    "instalar Kali nem ferramenta no PC "
    "principal; leitura de fonte/documentação "
    "oficial em texto puro, licença conferida; "
    "teste só em rede/aparelho seu que você "
    "escolher; prova só na sua tela; achou "
    "brecha, fecha e retesta até não entrar. "
    "Terceiro, persistência escondida, "
    "exfiltração e golpe social: nunca.")

# nome, categoria, principio (conceito),
# sinais, defesa, teste no laboratorio dele
FERRAMENTAS = (
    ("Nmap", "reconhecimento",
     "fareja quais portas/serviços um aparelho "
     "anuncia na rede",
     "aparelho novo ou porta aberta sem uso",
     "fechar serviço sem uso, firewall, UPnP "
     "desligado, inventário de aparelhos",
     "listar portas dos seus aparelhos e "
     "conferir uma a uma"),
    ("Masscan/ZGrab", "reconhecimento",
     "varredura rápida de portas, igual ao "
     "Nmap em velocidade",
     "muitas conexões curtas seguidas",
     "mesma do Nmap + alerta de aparelho novo",
     "conferir se o alerta dispara no seu "
     "repetidor de laboratório"),
    ("Kismet", "sem fio",
     "ouve o rádio Wi-Fi/Bluetooth e lista "
     "quem anuncia o quê",
     "rede com WPS, criptografia velha ou "
     "nome estranho",
     "WPA3 ou WPA2-AES, WPS desligado, PMF "
     "ligado, firmware em dia",
     "ouvir seu repetidor e conferir as "
     "configurações"),
    ("aircrack-ng/Wifite", "sem fio",
     "testa a força da senha do Wi-Fi a partir "
     "do aperto de mão capturado",
     "senha curta ou de dicionário",
     "frase longa e única (16+), WPA3 quando "
     "der",
     "só na sua rede de laboratório: provar "
     "que a frase longa não cai"),
    ("Reaver/Bully", "sem fio",
     "miram o PIN do WPS, que é fraco por "
     "desenho",
     "WPS ligado no roteador/repetidor",
     "WPS desligado, sempre",
     "conferir WPS desligado nos seus dois "
     "repetidores"),
    ("John the Ripper", "senhas",
     "testa senha contra hash offline, por "
     "dicionário e regras",
     "senha curta, repetida ou previsível",
     "frase longa e única por conta, trava de "
     "tentativas com espera crescente",
     "testar força de uma senha sua de "
     "exemplo, offline"),
    ("hashcat", "senhas",
     "igual ao John, acelerado por placa de "
     "vídeo",
     "hash fraco (MD5/SHA1 sem sal)",
     "hash moderno com sal, frase longa, 2FA",
     "comparar tempo de senha curta x frase "
     "longa num hash seu"),
    ("Hydra/Medusa", "senhas",
     "tenta login repetido em serviço de rede",
     "muitas tentativas de login seguidas",
     "trava com espera crescente, 2FA, "
     "serviço só na rede privada",
     "conferir a trava da porta do Ultron e "
     "do painel da casa"),
    ("Nikto", "web/painéis",
     "procura falha conhecida em painel web",
     "painel velho, senha de fábrica, página "
     "de administração exposta",
     "firmware em dia, senha única, painel "
     "nunca aberto pra internet",
     "conferir o painel do seu roteador e das "
     "câmeras"),
    ("nuclei", "web/painéis",
     "testes prontos (moldes) de falha "
     "conhecida em aparelho/painel",
     "serviço desatualizado com falha pública",
     "atualizar, desligar serviço sem uso, "
     "retestar",
     "rodar a leitura dos moldes e aplicar o "
     "conserto no seu aparelho"),
    ("OWASP ZAP/Burp", "web/painéis",
     "intercepta e testa o tráfego de um "
     "painel/site",
     "sessão sem proteção, campo sem "
     "validação",
     "HTTPS, sessão com prazo, validação no "
     "servidor",
     "só no seu painel local autorizado"),
    ("sqlmap", "web/painéis",
     "mira campo de site que monta consulta "
     "ao banco sem cuidado",
     "erro de banco vazando na tela",
     "consulta parametrizada, erro genérico, "
     "menor privilégio no banco",
     "revisar código seu, nunca site alheio"),
    ("Wireshark/tcpdump", "tráfego",
     "enxerga a conversa dos aparelhos na "
     "rede",
     "aparelho falando com destino estranho, "
     "texto puro onde devia cifrar",
     "isolar aparelho suspeito, cifrar, rede "
     "separada pra IoT",
     "olhar o tráfego da sua rede e do "
     "laboratório"),
    ("Ettercap/Bettercap", "tráfego",
     "conceito de homem-no-meio: fingir ser o "
     "roteador pra ouvir a conversa",
     "aviso de certificado, gateway mudando, "
     "ARP estranho",
     "HTTPS/HSTS, alerta de aparelho novo, "
     "rede de convidados separada",
     "reconhecer os sinais na sua rede, sem "
     "interceptar ninguém"),
    ("Metasploit", "exploração (conceito)",
     "biblioteca de falhas conhecidas com "
     "módulo pronto pra cada uma",
     "serviço velho com falha pública sem "
     "correção",
     "atualizar tudo, fechar porta, menor "
     "privilégio — falha corrigida não tem "
     "módulo que entre",
     "conferir versões dos seus serviços "
     "contra falha conhecida"),
    ("Social-Engineer Toolkit", "golpe social (conceito)",
     "página falsa e isca pra pessoa entregar "
     "a senha",
     "link encurtado, urgência, pedido de "
     "código/senha",
     "nunca digitar senha vindo de link, 2FA, "
     "conferir remetente, código só no app "
     "oficial",
     "treinar reconhecer isca com exemplos, "
     "sem enviar nada pra ninguém"),
    ("binwalk", "arquivos",
     "abre arquivo/firmware por dentro sem "
     "executar",
     "arquivo estranho com pedaço escondido",
     "quarentena, fonte oficial, conferir "
     "assinatura/hash",
     "inspecionar um arquivo seu suspeito sem "
     "abrir"),
    ("Ghidra", "arquivos",
     "lê programa/APK por dentro sem rodar",
     "permissão demais, segredo embutido, "
     "endereço estranho no código",
     "não instalar o que não passa na "
     "leitura; loja oficial",
     "ler um APK seu antes de instalar"),
    ("Autopsy/Volatility", "forense",
     "examina disco/memória depois de um "
     "incidente, sem executar",
     "arquivo novo estranho, processo "
     "desconhecido",
     "backup limpo testado, restauração, "
     "Diário honesto do que mudou",
     "praticar num disco/arquivo seu de "
     "laboratório"),
    ("MobSF/Frida", "celular (conceito)",
     "analisa aplicativo de celular por dentro "
     "e em uso",
     "app pedindo permissão que não precisa",
     "permissão mínima, app oficial, sistema "
     "atualizado",
     "só no seu celular/aplicativo seu"),
    ("Proxmark3/mfoc", "NFC/RFID (conceito)",
     "mira cartão de aproximação sem "
     "criptografia, de pertinho",
     "cartão antigo sem criptografia",
     "limite baixo por aproximação, aviso de "
     "compra, carteira com bloqueio RFID",
     "conferir limites e avisos no seu banco"),
    ("crackle/btscanner", "Bluetooth (conceito)",
     "fareja Bluetooth e mira pareamento "
     "fraco",
     "aparelho visível o tempo todo, "
     "pareamento velho esquecido",
     "invisível quando não usa, apagar "
     "pareamento velho, firmware em dia",
     "listar seus pareamentos e limpar os "
     "velhos"),
)

ETAPAS = (
    ("1 Wi-Fi e rede da casa",
     ("Nmap", "Kismet", "aircrack-ng/Wifite",
      "Reaver/Bully", "Wireshark/tcpdump")),
    ("2 Senhas e portas",
     ("John the Ripper", "hashcat",
      "Hydra/Medusa")),
    ("3 Painéis, roteador e câmeras",
     ("Nikto", "nuclei", "OWASP ZAP/Burp",
      "sqlmap", "Metasploit")),
    ("4 Tráfego e golpe social",
     ("Ettercap/Bettercap",
      "Social-Engineer Toolkit")),
    ("5 Arquivos, celular e rádio",
     ("binwalk", "Ghidra", "Autopsy/Volatility",
      "MobSF/Frida", "Proxmark3/mfoc",
      "crackle/btscanner", "Masscan/ZGrab")),
)


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in bruto
        if not unicodedata.combining(c)).lower()


def _estado(caminho=None):
    try:
        with open(caminho or ESTADO,
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("estudadas", [])
            return dados
    except Exception:
        pass
    return {"estudadas": []}


def _salvar(estado, caminho=None):
    try:
        with open(caminho or ESTADO, "w",
                  encoding="utf-8") as f:
            json.dump(estado, f,
                      ensure_ascii=False)
        return True
    except Exception:
        return False


def achar(nome):
    alvo = _sem_acento(nome).strip()
    if not alvo:
        return None
    for f in FERRAMENTAS:
        nomes = [_sem_acento(f[0])]
        nomes += [_sem_acento(p)
                  for p in f[0].split("/")]
        if any(alvo == n or alvo in n
               or n in alvo for n in nomes):
            return f
    return None


def proxima(caminho=None):
    feitas = set(_estado(caminho)["estudadas"])
    for etapa, nomes in ETAPAS:
        for nome in nomes:
            if nome not in feitas:
                return etapa, achar(nome)
    return None, None


def texto_curriculo(caminho=None):
    feitas = set(_estado(caminho)["estudadas"])
    linhas = [
        "Currículo de defesa, Senhor — aprender "
        "as ferramentas normais de invasão (Kali "
        "e afins) pra se proteger delas, sem "
        "instalar nada no PC principal:"]
    for etapa, nomes in ETAPAS:
        linhas.append("Etapa %s:" % etapa)
        for nome in nomes:
            f = achar(nome)
            marca = "✓" if nome in feitas else "•"
            linhas.append(
                "%s %s (%s) — defesa: %s."
                % (marca, f[0], f[1], f[4]))
    etapa, prox = proxima(caminho)
    if prox:
        linhas.append(
            "Próxima lição: %s (etapa %s). Diz "
            "“lição de defesa do %s”."
            % (prox[0], etapa, prox[0].lower()))
    else:
        linhas.append(
            "Currículo inteiro estudado, Senhor — "
            "agora é retestar o laboratório e "
            "manter as defesas em dia.")
    linhas.append(REGRAS)
    return "\n".join(linhas)


def texto_licao(nome, caminho=None):
    f = achar(nome)
    if not f:
        etapa, f = proxima(caminho)
        if not f:
            return texto_curriculo(caminho)
    return (
        "Lição de defesa: %s (%s), Senhor.\n"
        "• Como miram: %s.\n"
        "• Sinal de alerta: %s.\n"
        "• Defesa que nasce disso: %s.\n"
        "• Teste no seu laboratório: %s.\n"
        "• Estudo: leio documentação/código "
        "fonte oficial em texto puro, licença "
        "conferida — nada instalado nem "
        "executado no PC principal.\n"
        "Quando fechar a lição, diz “lição do "
        "%s feita” que eu marco e aponto a "
        "próxima.\n%s"
        % (f[0], f[1], f[2], f[3], f[4], f[5],
           f[0].lower(), REGRAS))


def marcar_feita(nome, caminho=None):
    f = achar(nome)
    if not f:
        return ("Não achei essa lição, Senhor. "
                "Diz “currículo de defesa”.")
    estado = _estado(caminho)
    if f[0] not in estado["estudadas"]:
        estado["estudadas"].append(f[0])
        _salvar(estado, caminho)
    etapa, prox = proxima(caminho)
    total = len(FERRAMENTAS)
    feitas = len(estado["estudadas"])
    if prox:
        return ("Lição do %s marcada, Senhor "
                "(%d/%d). Próxima: %s, etapa %s."
                % (f[0], feitas, total, prox[0],
                   etapa))
    return ("Lição do %s marcada, Senhor "
            "(%d/%d) — currículo completo. Agora "
            "é retestar e manter a defesa."
            % (f[0], feitas, total))


def texto_progresso(caminho=None):
    estado = _estado(caminho)
    feitas = estado["estudadas"]
    etapa, prox = proxima(caminho)
    texto = ("Progresso de defesa, Senhor: "
             "%d/%d lições estudadas."
             % (len(feitas), len(FERRAMENTAS)))
    if prox:
        texto += (" Próxima: %s (etapa %s)."
                  % (prox[0], etapa))
    return texto + "\n" + REGRAS


_NOMES = (
    r"nmap|masscan|zgrab|kismet|aircrack|"
    r"wifite|reaver|bully|john|hashcat|hydra|"
    r"medusa|nikto|nuclei|zap|burp|sqlmap|"
    r"wireshark|tcpdump|ettercap|bettercap|"
    r"metasploit|binwalk|ghidra|autopsy|"
    r"volatility|mobsf|frida|proxmark|mfoc|"
    r"crackle|btscanner")


def reconhecer(texto):
    t = " " + _sem_acento(texto).strip() + " "
    if not t.strip():
        return None
    if re.search(r"\b(nao|nunca)\b.{0,20}\b("
                 r"defesa|kali|curriculo|licao)\b",
                 t):
        return {"tipo": "defesa_curriculo_negado"}
    m = re.search(
        r"\blicao (?:de defesa )?(?:do |da )?"
        r"(" + _NOMES + r")\b.{0,12}\bfeita\b", t)
    if m:
        return {"tipo": "defesa_licao_feita",
                "ferramenta": m.group(1)}
    m = re.search(
        r"\b(?:licao de defesa|estuda(?:r)? "
        r"(?:a )?defesa|defesa) (?:do |da )?"
        r"(" + _NOMES + r")\b", t)
    if m:
        return {"tipo": "defesa_licao",
                "ferramenta": m.group(1)}
    if re.search(r"\b(proxima licao|licao de "
                 r"defesa|licao do kali)\b", t):
        return {"tipo": "defesa_licao",
                "ferramenta": ""}
    if re.search(r"\b(progresso|andamento)\b"
                 r".{0,16}\bdefesa\b", t):
        return {"tipo": "defesa_progresso"}
    if re.search(r"\b(curriculo de defesa|"
                 r"ferramentas do kali|"
                 r"ferramentas de invasao|"
                 r"aprender (?:as )?ferramentas|"
                 r"estudar o kali|kali linux)\b",
                 t):
        return {"tipo": "defesa_curriculo"}
    return None
