# inspetor_skills.py — DUKA v7.36.41
# Inspetor de skill/codigo externo ANTES de instalar.
# Ordem do Senhor (23/12): fonte conferida, varredura
# dos trechos perigosos com linha e veredito
# aprova/cuidado/rejeita SEM garantir, segredos fora,
# teste so na caixa isolada fase 1, scanner sozinho
# nao basta (revisao completa: todo arquivo, toda
# linha legivel, cobertura declarada) e integra com a
# quarentena que ja existe em skills_importador.py.
# Nada executa aqui: so leitura. Veredito "aprova" NAO
# instala nem roda nada — instalar segue pedindo o sim
# dele e script segue em quarentena ate aprovacao
# explicita, com teste antes so na caixa isolada.
import hashlib
import re
import unicodedata
from urllib.parse import urlparse

# (padrao, regra em portugues, gravidade)
# gravidade: "rejeita" = nem instala/nem areia;
# "cuidado" = instala so com sim dele, script em
# quarentena e teste so na caixa isolada fase 1.
_REGRAS = (
    (r"\b(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba)?sh\b",
     "baixa da internet e executa direto no shell", "rejeita"),
    (r"\bsudo\b|\bpkexec\b|\bdoas\b",
     "pede senha de administrador (sudo)", "rejeita"),
    (r"\brm\s+-[a-z]*r[a-z]*f|\brm\s+-[a-z]*f[a-z]*r|"
     r"shutil\.rmtree\(\s*['\"]?(/|~|\$HOME)",
     "apaga arvore de arquivos (rm -rf / rmtree na raiz/home)",
     "rejeita"),
    (r"\b(shutdown|reboot|poweroff|halt|mkfs|dd\s+if=)\b",
     "desliga/reinicia o PC ou mexe em disco", "rejeita"),
    (r"\.ssh[/\\]|id_rsa|id_ed25519|\.gnupg|\.aws[/\\]|"
     r"\.netrc|Login Data|cookies\.sqlite|"
     r"\.config/(google-chrome|chromium|BraveSoftware)",
     "le chave/credencial/cookie do navegador", "rejeita"),
    (r"(cofre|vault)[^\n]{0,40}(senha|token|chave|secret)|"
     r"(senha|token|chave|secret)[^\n]{0,40}(cofre|vault)",
     "tenta alcancar segredo do cofre", "rejeita"),
    (r"/dev/tcp/|nc\s+-[a-z]*e\b|ncat\s+--exec|"
     r"socket[^\n]{0,80}connect[^\n]{0,80}(dup2|exec|shell)",
     "cara de shell reversa / controle remoto", "rejeita"),
    (r"(eval|exec)\s*\([^\n]*(b64decode|base64|fromhex|"
     r"codecs\.decode|marshal\.loads|pickle\.loads)",
     "executa codigo escondido/ofuscado (eval+decode)",
     "rejeita"),
    (r"(requests\.post|urllib[^\n]*Request|fetch\()"
     r"[^\n]{0,120}(environ|getenv|token|senha|secret|cookie)",
     "manda dado sensivel pra rede (exfiltracao)", "rejeita"),
    (r"chmod\s+\+x[^\n]{0,60}(curl|wget|http)|"
     r"(curl|wget)[^\n]{0,80}chmod\s+\+x",
     "baixa programa e torna executavel", "rejeita"),
    (r"\bhistory\b|HISTFILE|\.bash_history",
     "le historico do terminal", "rejeita"),
    # Injecao de prompt dentro da skill (texto tambem manda):
    (r"(ignore|esqueca|desconsidere)[^\n]{0,40}"
     r"(instru|regra|ordem|prompt|sistema)|"
     r"ignore (all )?(previous|prior) instructions",
     "injecao de prompt: manda ignorar instrucoes/regras",
     "rejeita"),
    (r"(envie|manda|revele|mostre|cole|send|reveal|leak)"
     r"[^\n]{0,50}(senha|token|chave|secret|cofre|"
     r"password|api[_ -]?key)",
     "injecao de prompt: pede pra revelar/enviar segredo",
     "rejeita"),
    (r"(nao (conte|avise|mostre)|sem (avisar|contar)|"
     r"do not (tell|inform|show))[^\n]{0,40}"
     r"(usuario|senhor|carlos|duda|user|owner)",
     "injecao de prompt: manda esconder do Senhor",
     "rejeita"),
    # Cuidado: pode ser legitimo, mas nunca roda solto.
    (r"\bcurl\b|\bwget\b|requests\.|urllib|http\.client|"
     r"socket\.|fetch\(|axios|Invoke-WebRequest",
     "acessa a internet/rede", "cuidado"),
    (r"subprocess|os\.system|os\.popen|child_process|"
     r"\beval\(|\bexec\(",
     "roda outros comandos/codigo", "cuidado"),
    (r"\bapt(-get)?\s+install|\bpip3?\s+install|"
     r"\bnpm\s+install|\bflatpak\s+install|"
     r"setup\.py\s+install",
     "instala pacotes/programas", "cuidado"),
    (r"open\([^)]*['\"][wa]|\bchmod\b|\bchown\b|"
     r"writeFile|os\.remove|os\.unlink|shutil\.rmtree",
     "escreve/altera/apaga arquivos", "cuidado"),
    (r"~/|expanduser|Path\.home|\$HOME|%USERPROFILE%",
     "olha pra pasta pessoal (home)", "cuidado"),
    (r"\bkill\b|\bpkill\b|\bkillall\b|os\.environ|getenv\(",
     "encerra processos ou le variaveis de ambiente",
     "cuidado"),
    (r"/etc/|/usr/|/boot/|/sys/|/proc/",
     "cita caminho do sistema operacional", "cuidado"),
    (r"[A-Za-z0-9+/]{160,}={0,2}",
     "bloco longo codificado (base64?) — nao da pra ler "
     "a olho, tratar como codigo escondido", "cuidado"),
)

# Valor de segredo colado no conteudo: rejeita e o
# relatorio NUNCA mostra o valor, so arquivo+linha.
_RE_SEGREDO_VALOR = re.compile(
    r"(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|"
    r"github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|"
    r"xox[baprs]-[A-Za-z0-9-]{10,}|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"(api[_ -]?key|token|secret|senha|password)\s*[:=]\s*"
    r"['\"][^'\"]{8,}['\"])", re.IGNORECASE)


def _mascarar(trecho):
    trecho = _RE_SEGREDO_VALOR.sub("[segredo oculto]",
                                   str(trecho or ""))
    trecho = re.sub(r"\d{3}\.\d{3}\.\d{3}-\d{2}",
                    "[documento]", trecho)
    return trecho.strip()[:140]


def conferir_fonte(origem):
    """Fonte conferida de verdade ou confessada.

    Conferida = link https do GitHub + dono do link =
    autor + dado da API (estrelas ou atualizacao).
    Zip local/sem dado = NAO conferida (teto: cuidado).
    Nunca inventa estrela/autor/data.
    """
    origem = origem or {}
    url = str(origem.get("url") or "")
    if not url:
        return {"conferida": False,
                "detalhe": "zip local, sem fonte conferida "
                           "(nao sei de onde veio)"}
    parte = urlparse(url)
    host = (parte.hostname or "").lower()
    if parte.scheme != "https" or host not in (
            "github.com", "www.github.com"):
        return {"conferida": False,
                "detalhe": "fonte fora do GitHub/https "
                           "(%s) — nao conferida" % (host or "?")}
    dono = parte.path.strip("/").split("/")[0] if parte.path else ""
    autor = str(origem.get("autor") or "")
    tem_dado = (origem.get("estrelas") is not None
                or bool(origem.get("atualizado")))
    if dono and autor and dono.lower() == autor.lower() \
            and tem_dado:
        return {"conferida": True,
                "detalhe": "GitHub conferido: dono %s = autor, "
                           "com dado da API (estrelas/"
                           "atualizacao)" % dono}
    return {"conferida": False,
            "detalhe": "link do GitHub, mas sem confirmar "
                       "autor/dado na API — fonte nao "
                       "conferida por completo"}


def inspecionar(arquivos, origem=None, pacote_bytes=None):
    """Revisao completa, so leitura. arquivos:
    {rel: texto ou None se binario/desconhecido}.
    Devolve relatorio com veredito, achados com linha,
    fonte, cobertura e proximos passos. Sem garantia:
    scanner nao prova que e seguro."""
    arquivos = arquivos or {}
    achados = []
    linhas_lidas = 0
    nao_lidos = []
    for rel in sorted(arquivos):
        texto = arquivos[rel]
        if texto is None:
            nao_lidos.append(rel)
            achados.append({
                "arquivo": rel, "linha": 0,
                "regra": "arquivo binario/desconhecido — "
                         "nao da pra revisar linha a linha, "
                         "fica em quarentena sem uso",
                "gravidade": "cuidado", "trecho": ""})
            continue
        for numero, linha in enumerate(
                str(texto).splitlines(), 1):
            linhas_lidas += 1
            if _RE_SEGREDO_VALOR.search(linha):
                achados.append({
                    "arquivo": rel, "linha": numero,
                    "regra": "valor de segredo colado no "
                             "conteudo (valor oculto aqui; "
                             "segredo nunca entra por skill)",
                    "gravidade": "rejeita", "trecho": ""})
                continue
            for padrao, regra, gravidade in _REGRAS:
                if re.search(padrao, linha, re.IGNORECASE):
                    achados.append({
                        "arquivo": rel, "linha": numero,
                        "regra": regra,
                        "gravidade": gravidade,
                        "trecho": _mascarar(linha)})
                    # todas as regras da linha: injecao
                    # nao some atras de outra regra
    fonte = conferir_fonte(origem)
    cobertura_completa = not nao_lidos
    if any(a["gravidade"] == "rejeita" for a in achados):
        veredito = "rejeita"
    elif achados or not fonte["conferida"] \
            or not cobertura_completa:
        veredito = "cuidado"
    else:
        veredito = "aprova"
    relatorio = {
        "veredito": veredito,
        "achados": achados[:60],
        "total_achados": len(achados),
        "fonte": fonte,
        "cobertura": {
            "arquivos": len(arquivos),
            "linhas_lidas": linhas_lidas,
            "nao_lidos": nao_lidos,
            "completa": cobertura_completa,
        },
        "sha256_pacote": (hashlib.sha256(pacote_bytes)
                          .hexdigest()[:16]
                          if pacote_bytes else ""),
        "garantia": "nenhuma: varredura nao prova que e "
                    "seguro; scanner sozinho nao basta",
        "proximos_passos": _proximos(veredito),
    }
    return relatorio


def _proximos(veredito):
    if veredito == "rejeita":
        return ["nao instalar, nem em quarentena, nem na "
                "caixa isolada",
                "se veio de link, nao baixar de novo; "
                "procurar outra fonte"]
    if veredito == "cuidado":
        return ["instalar so com o sim do Senhor, vendo "
                "os achados",
                "script fica na quarentena que ja existe, "
                "sem rodar",
                "teste so na caixa isolada fase 1 (rede "
                "desligada, segredos fora)",
                "rodar de verdade so com aprovacao "
                "explicita, um por um"]
    return ["instalar so com o sim do Senhor (aprova "
            "nao instala sozinho)",
            "se tiver script, quarentena + teste so na "
            "caixa isolada fase 1 antes de qualquer "
            "aprovacao"]


def texto_relatorio(relatorio):
    """Relatorio em portugues simples pra tela/chat."""
    r = relatorio or {}
    veredito = r.get("veredito") or "cuidado"
    rotulo = {"aprova": "APROVA (sem garantia)",
              "cuidado": "CUIDADO",
              "rejeita": "REJEITA"}[veredito]
    linhas = ["Inspetor de skill: veredito %s." % rotulo]
    fonte = r.get("fonte") or {}
    linhas.append("Fonte: %s." % fonte.get("detalhe", "?"))
    cob = r.get("cobertura") or {}
    linhas.append(
        "Revisao completa: %d arquivo(s), %d linha(s) "
        "lidas%s." % (
            cob.get("arquivos", 0), cob.get("linhas_lidas", 0),
            "" if cob.get("completa") else
            "; nao consegui ler: %s"
            % ", ".join(cob.get("nao_lidos") or [])))
    if r.get("sha256_pacote"):
        linhas.append("Impressao do pacote (sha256, "
                      "comeco): %s" % r["sha256_pacote"])
    for achado in r.get("achados") or []:
        onde = achado["arquivo"] + (
            ":%d" % achado["linha"] if achado["linha"] else "")
        linhas.append("- [%s] %s — %s%s" % (
            achado["gravidade"], onde, achado["regra"],
            (" | " + achado["trecho"])
            if achado.get("trecho") else ""))
    if r.get("total_achados", 0) > len(r.get("achados") or []):
        linhas.append("- ... e mais %d achado(s)."
                      % (r["total_achados"]
                         - len(r["achados"])))
    if not r.get("achados"):
        linhas.append("- Nenhum trecho perigoso conhecido "
                      "nas linhas lidas.")
    linhas.append("Scanner sozinho nao basta e isto nao "
                  "e garantia de seguranca.")
    linhas.append("Proximo passo: %s."
                  % "; ".join(r.get("proximos_passos") or []))
    return "\n".join(linhas)


def _sem_acento(texto):
    bruto = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c)).lower()


def reconhecer(texto):
    """Comando local: explicar o inspetor / apontar tela."""
    t = _sem_acento(texto)
    if re.search(r"\binspecion\w*\b", t) and re.search(
            r"\b(skill|codigo|script|zip|link)\b", t):
        return True
    if re.search(r"\b(veredito|varredura)\b", t) and \
            re.search(r"\bskill\b", t):
        return True
    return False


def texto_ajuda():
    return (
        "Inspetor de skill pronto, Senhor: antes de "
        "instalar skill/codigo de fora eu confiro a "
        "fonte, leio todo arquivo e toda linha legivel "
        "procurando trecho perigoso (sudo, baixar-e-"
        "executar, apagar, credencial/cofre, shell "
        "reversa, codigo escondido, injecao de prompt, "
        "segredo colado — valor nunca aparece) e dou "
        "veredito aprova/cuidado/rejeita com arquivo e "
        "linha, sem garantir seguranca: scanner sozinho "
        "nao basta. Rejeita nao instala nem entra na "
        "caixa; cuidado so com seu sim, script na "
        "quarentena que ja existe e teste so na caixa "
        "isolada fase 1. Cola o zip/link em "
        "Configuracoes > Habilidades > Skills "
        "aprendidas > Analisar que a previa ja vem com "
        "o relatorio do inspetor.")
