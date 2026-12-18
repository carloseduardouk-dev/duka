# defesa_roteador.py — Ultron v7.18.7
# Teste de invasao SEGURO no roteador do Senhor
# (ordem 18/12 05:43): abre a pagina no navegador
# dele pra ele VER, identifica modelo/login e
# relata. So o gateway da rede dele (rota padrao,
# IP privado). Terceiro/publico: recusa.
# Senha: NUNCA forca bruta, nunca lista de senhas,
# nunca digita segredo na tela. No maximo UMA
# tentativa com credencial que o Senhor ja guardou
# no cofre (servico "roteador", formato
# usuario:senha) e so em Basic Auth; valor nunca
# aparece em texto/diario/log. Senha de fabrica
# nao e chutada: se a pagina pede login, o risco
# e relatado e ele confere a etiqueta/default
# ele mesmo, na tela aberta.
import base64
import html
import ipaddress
import re
import subprocess
import unicodedata
import urllib.error
import urllib.request


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(c for c in bruto
                   if not unicodedata.combining(c)
                   ).lower()


def reconhecer(texto):
    t = " " + _sem_acento(texto).strip() + " "
    if not t.strip():
        return None
    if "roteador" not in t and "modem" not in t:
        return None
    if re.search(r"\b(nao|nunca)\b.{0,24}\b("
                 r"acessa|abre|testa|invade|entra)\b", t):
        return {"tipo": "defesa_roteador_negado"}
    # IP citado que nao for privado = terceiro.
    ips = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", t)
    for ip in ips:
        try:
            if not ipaddress.ip_address(ip).is_private:
                return {"tipo": "defesa_roteador_terceiro"}
        except ValueError:
            return {"tipo": "defesa_roteador_terceiro"}
    if re.search(r"(teste de invasao|testa(r)? (se )?"
                 r"(consegue|invad|acess|entr)|"
                 r"acessa(r)? (o |meu )?roteador|"
                 r"abre (o |meu )?roteador|"
                 r"entra(r)? no (meu )?roteador|"
                 r"senha (padrao|de fabrica) do roteador|"
                 r"painel do roteador)", t):
        return {"tipo": "defesa_roteador",
                "ip_citado": ips[0] if ips else ""}
    return None


def gateway_padrao(executor=None):
    def _rodar(comando, timeout=8):
        try:
            s = subprocess.run(comando, capture_output=True,
                               text=True, timeout=timeout)
            return s.returncode, s.stdout or ""
        except Exception:
            return 1, ""
    try:
        _cod, saida = (executor or _rodar)(
            ["ip", "route", "show", "default"], timeout=8)
    except TypeError:
        _cod, saida = (executor or _rodar)(
            ["ip", "route", "show", "default"])
    m = re.search(r"default via (\d+\.\d+\.\d+\.\d+)",
                  saida or "")
    if not m:
        return ""
    ip = m.group(1)
    try:
        return ip if ipaddress.ip_address(
            ip).is_private else ""
    except ValueError:
        return ""


def _identificar(status, cabecalhos, corpo):
    texto = corpo or ""
    titulo = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", texto,
                  re.I | re.S)
    if m:
        titulo = html.unescape(
            re.sub(r"\s+", " ", m.group(1))).strip()[:80]
    servidor = ""
    try:
        servidor = (cabecalhos.get("Server") or "")[:60]
    except Exception:
        pass
    modelo = titulo or servidor or "não identificado"
    basic = False
    try:
        basic = "basic" in (
            cabecalhos.get("WWW-Authenticate") or ""
        ).lower()
    except Exception:
        pass
    pede_login = bool(
        status == 401 or basic or re.search(
            r"type=[\"']?password|senha|password|"
            r"login|entrar", texto, re.I))
    return {"modelo": modelo, "titulo": titulo,
            "servidor": servidor, "pede_login": pede_login,
            "basic_auth": basic, "status": status}


def _buscar(url, credencial=None, abridor_http=None):
    cab = {"User-Agent": "Ultron-defesa-roteador"}
    if credencial:
        cab["Authorization"] = "Basic " + base64.b64encode(
            credencial.encode()).decode()
    if abridor_http is not None:
        return abridor_http(url, cab)
    pedido = urllib.request.Request(url, headers=cab)
    try:
        with urllib.request.urlopen(pedido, timeout=8) as r:
            return (r.status, r.headers,
                    r.read(65536).decode(
                        "utf-8", "replace"))
    except urllib.error.HTTPError as e:
        try:
            corpo = e.read(65536).decode(
                "utf-8", "replace")
        except Exception:
            corpo = ""
        return e.code, e.headers, corpo


def _credencial_guardada(buscador=None):
    """Valor so em memoria; nunca relatado."""
    if buscador is not None:
        return buscador() or ""
    try:
        import senha_cofre
        return senha_cofre.obter_segredo_conta(
            "roteador") or ""
    except Exception:
        return ""


def executar(pedido=None, executor=None, abridor=None,
             abridor_http=None, buscador_credencial=None):
    pedido = pedido or {}
    if pedido.get("tipo") == "defesa_roteador_negado":
        return {"ok": True, "texto":
                "Beleza, Senhor. Não mexo no roteador."}
    if pedido.get("tipo") == "defesa_roteador_terceiro":
        return {"ok": False, "texto":
                "Esse endereço não é da sua rede, "
                "Senhor — roteador dos outros eu não "
                "testo. Só o seu, pelo gateway daqui."}
    gateway = gateway_padrao(executor)
    if not gateway:
        return {"ok": False, "texto":
                "Não achei o gateway da sua rede daqui, "
                "Senhor — sem ele eu não chuto endereço "
                "nem testo nada."}
    citado = pedido.get("ip_citado") or ""
    if citado and citado != gateway:
        return {"ok": False, "texto":
                "O IP citado não é o gateway da sua "
                "rede, Senhor — só testo o seu roteador "
                "(%s), não outro aparelho." % gateway}
    url = "http://%s/" % gateway
    # Abre VISIVEL no navegador dele primeiro.
    abriu = False
    try:
        if abridor is not None:
            abriu = bool(abridor(url))
        else:
            import webbrowser
            abriu = bool(webbrowser.open(url))
    except Exception:
        abriu = False
    try:
        status, cab, corpo = _buscar(
            url, abridor_http=abridor_http)
    except Exception:
        return {"ok": False, "url": url, "abriu": abriu,
                "texto":
                "Abri %s no seu navegador, Senhor, mas "
                "daqui a página não respondeu — confere "
                "na tela se ela carregou. Não forcei "
                "nada." % url}
    info = _identificar(status, cab, corpo)
    partes = [
        "Teste no seu roteador, Senhor: abri %s no "
        "seu navegador pra você ver%s." % (
            url, "" if abriu else
            " (o navegador não confirmou, confere aí)"),
        "Modelo/página: %s." % info["modelo"],
    ]
    if info["pede_login"]:
        partes.append(
            "Ele pede senha — bom sinal, não tá aberto "
            "pra qualquer um da rede.")
    else:
        partes.append(
            "ATENÇÃO: não vi pedido de senha — se o "
            "painel abriu direto na tela, põe senha "
            "de admin já, Senhor.")
    # Uma unica tentativa, so credencial guardada,
    # so Basic Auth. Sem guarda: nao chuta default.
    cred = _credencial_guardada(buscador_credencial)
    if cred and info["basic_auth"]:
        try:
            status2, _c, _b = _buscar(
                url, credencial=cred,
                abridor_http=abridor_http)
        except Exception:
            status2 = 0
        if status2 == 200:
            partes.append(
                "A credencial que você guardou no cofre "
                "entrou (uma tentativa só, valor não "
                "mostro). Se ela for a de fábrica, "
                "troca por uma sua.")
        else:
            partes.append(
                "A credencial guardada no cofre não "
                "entrou — parei aí, sem repetir nem "
                "chutar outra.")
    elif info["pede_login"]:
        partes.append(
            "Não tenho credencial sua guardada e não "
            "chuto senha de fábrica: confere na tela "
            "aberta se o navegador preenche a salva; "
            "se entrar com a da etiqueta/default, "
            "troca — default conhecida é porta "
            "aberta pra vizinho curioso.")
    partes.append(
        "Sem força bruta, sem lista de senhas, só o "
        "seu gateway. Quer, eu te guio a fechar: "
        "senha de admin forte, WPS desligado, "
        "firmware em dia.")
    return {"ok": True, "url": url, "abriu": abriu,
            "info": info, "texto": " ".join(partes)}
