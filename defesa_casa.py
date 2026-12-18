# defesa_casa.py — Ultron v7.11.9
# Ordem do Senhor (2026-12-16 11:27): "Quem vai
# mandar na casa é ele deixa ele fazer tudo ele é
# minha defesa".
#
# Modo defesa: autonomia dentro da casa/pasta dele
# sem pedir cada passo — vigiar/auditar a própria
# rede, aparelhos, Home Assistant e PC; agir
# sozinho no seguro (cenas, luz, TV, presença,
# corrigir rota/erro seguro); narrar curto;
# Diário honesto; alertar o dono no Telegram.
#
# Freios dele, sempre:
# - SO intocável, exceto pacote autorizado
#   específico com o sim dele (ex.: zram);
# - segredo nunca exposto (nem em alerta/Diário);
# - mensagem pra outra pessoa: confirmação antes;
# - aparelho de outra pessoa: nunca;
# - compra/gasto: só com sim;
# - apagar: quarentena, nunca direto;
# - desconhecido na rede: avisar, sem invadir.
# APK: analisar antes de instalar; instalar só no
# aparelho dele e com sim.
import hashlib
import json
import os
import re
import unicodedata
import zipfile
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "defesa_estado.json"
VERSAO = "v7.16.1"


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in bruto
        if not unicodedata.combining(c)).lower()


def caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA, ARQUIVO_ESTADO)


def _estado_padrao():
    # Padrão ligado: autonomia da casa (ordem dele).
    return {"ligado": True, "ultima_auditoria": 0,
            "ultimo_alerta": "", "conhecidos": [],
            "alertas_desconhecidos": {}}


def carregar_estado(pasta=None):
    estado = _estado_padrao()
    try:
        with open(caminho_estado(pasta),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in estado:
                if chave in bruto:
                    estado[chave] = bruto[chave]
    except Exception:
        pass
    estado["ligado"] = bool(estado["ligado"])
    if not isinstance(estado["conhecidos"], list):
        estado["conhecidos"] = []
    if not isinstance(
            estado.get("alertas_desconhecidos"), dict):
        estado["alertas_desconhecidos"] = {}
    return estado


def salvar_estado(estado, pasta=None):
    try:
        import persistencia as _persist
        return _persist.gravar_json(
            caminho_estado(pasta), estado, indent=2)
    except Exception:
        try:
            with open(caminho_estado(pasta), "w",
                      encoding="utf-8") as f:
                json.dump(estado, f,
                          ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False


def definir_ligado(ligado, pasta=None):
    estado = carregar_estado(pasta)
    estado["ligado"] = bool(ligado)
    salvar_estado(estado, pasta)
    return estado["ligado"]


def esta_ligado(pasta=None):
    return carregar_estado(pasta)["ligado"]


# ---------------- freios ----------------
# Categorias de ação e o que a defesa pode fazer.
# "sozinho" = age e narra; "confirmar" = pede o
# sim do Senhor; "nunca" = recusa e explica curto.
_CATEGORIAS = {
    # Dentro da casa/pasta dele: autonomia.
    "casa_luz": "sozinho",
    "casa_tv": "sozinho",
    "casa_cena": "sozinho",
    "casa_presenca": "sozinho",
    "casa_rota_corrigir": "sozinho",
    "casa_erro_seguro": "sozinho",
    "rede_auditar": "sozinho",
    "rede_avisar": "sozinho",
    "ha_auditar": "sozinho",
    "pc_auditar": "sozinho",
    "pasta_organizar": "sozinho",
    "apagar_quarentena": "sozinho",
    "apk_analisar": "sozinho",
    # Precisa do sim dele.
    "sistema_pacote": "confirmar",
    "compra": "confirmar",
    "mensagem_outra_pessoa": "confirmar",
    "apk_instalar": "confirmar",
    "conectar_aparelho_novo": "confirmar",
    # Nunca, nem com pressa.
    "sistema_mexer": "nunca",
    "segredo_expor": "nunca",
    "aparelho_outra_pessoa": "nunca",
    "invadir_desconhecido": "nunca",
    "apagar_direto": "nunca",
}

_MOTIVOS = {
    "sistema_pacote": "pacote do sistema só com o "
                      "seu sim, Senhor",
    "compra": "gasto só com o seu sim, Senhor",
    "mensagem_outra_pessoa": "mensagem pra outra "
                             "pessoa só com a sua "
                             "confirmação, Senhor",
    "apk_instalar": "instalar APK só depois da "
                    "análise e com o seu sim, Senhor",
    "conectar_aparelho_novo": "conectar aparelho "
                              "novo só com o seu "
                              "sim, Senhor",
    "sistema_mexer": "arquivo do sistema "
                     "operacional eu não mexo, "
                     "Senhor",
    "segredo_expor": "segredo eu nunca exponho, "
                     "Senhor",
    "aparelho_outra_pessoa": "aparelho de outra "
                             "pessoa eu nunca "
                             "mexo, Senhor",
    "invadir_desconhecido": "desconhecido na rede "
                            "eu aviso, não invado, "
                            "Senhor",
    "apagar_direto": "apagar direto eu não faço, "
                     "Senhor — vai pra quarentena",
}


def avaliar_acao(categoria, sim_do_dono=False):
    """(decisao, motivo). Decisao: sozinho,
    confirmar ou nunca. Categoria desconhecida
    pede confirmacao (nunca age no escuro)."""
    decisao = _CATEGORIAS.get(categoria, "confirmar")
    if decisao == "confirmar" and sim_do_dono:
        return "sozinho", "com o seu sim, Senhor"
    motivo = _MOTIVOS.get(
        categoria,
        "isso eu só faço com o seu sim, Senhor")
    if decisao == "sozinho":
        motivo = "dentro da sua casa, eu cuido, Senhor"
    return decisao, motivo


# ---------------- comandos ----------------
def reconhecer(texto):
    """Pedido de defesa ou None. Local, sem cérebro.
    Não rouba conversa comum nem negação."""
    t = " " + _sem_acento(texto).strip() + " "
    if not t.strip():
        return None
    # v7.12.4: tablet Samsung e local deterministico
    # antes de rede/casa/cerebro (erro real: caiu no
    # "Sem cerebro agora" e nao mandou relatorio).
    try:
        import tablet_samsung as _tablet
        # v7.12.6: pareamento local antes do teste.
        pedido_tablet = _tablet.\
            reconhecer_pareamento(texto) or \
            _tablet.reconhecer(texto)
        if pedido_tablet:
            return pedido_tablet
    except Exception:
        pass
    # v7.11.9: rede ao vivo/cameras/backup primeiro.
    try:
        import defesa_rede as _dr
        pedido_rede = _dr.reconhecer(texto)
        if pedido_rede:
            return pedido_rede
    except Exception:
        pass
    if re.search(r"\b(nao|nunca|para de|deixa de)\b"
                 r".{0,20}\b(defesa|auditar|vigiar)\b",
                 t) and "desliga" not in t:
        return {"tipo": "defesa_negado"}
    if re.search(r"\b(desliga|desativar?|pausa|"
                 r"para)\b.{0,24}\b(modo defesa|"
                 r"defesa da casa|defesa)\b", t):
        return {"tipo": "defesa_desligar"}
    if re.search(r"\b(liga|ativar?|volta|retoma)\b"
                 r".{0,24}\b(modo defesa|"
                 r"defesa da casa|defesa)\b", t):
        return {"tipo": "defesa_ligar"}
    if re.search(r"\b(modo defesa|defesa da casa)\b"
                 r".{0,20}\b(ligado|ativo|"
                 r"funcionando)\b", t) or re.search(
                     r"\b(quem manda na casa|"
                     r"voce e minha defesa|"
                     r"sua defesa|status da defesa|"
                     r"como esta a defesa)\b", t):
        return {"tipo": "defesa_status"}
    if re.search(r"\b(ataca|invade|testa|quebra|"
                 r"derruba|hackeia)\b.{0,28}\b("
                 r"vizinho|vizinha|outra rede|"
                 r"rede dele|rede dela)\b", t):
        return {"tipo": "defesa_recusa_vizinho"}
    if re.search(r"\b(ciclo|testa|testar|"
                 r"laboratorio)\b.{0,28}\b("
                 r"repetidor|laboratorio|lab)\b",
                 t) and "repetidor" in t:
        return {"tipo": "defesa_ciclo_lab"}
    if re.search(r"\b(audita|auditar|defesa|"
                 r"confere|verifica|laboratorio)\b"
                 r".{0,28}\b(repetidor)\b", t):
        return {"tipo": "defesa_repetidor"}
    if re.search(r"\b(audita|auditar|defesa|"
                 r"confere|verifica|forca)\b"
                 r".{0,28}\b(meu wifi|minha rede|"
                 r"wifi|senha do wifi)\b", t):
        return {"tipo": "defesa_wifi"}
    if re.search(r"\b(audita|auditar|auditoria|"
                 r"vigia|vigiar|confere|verifica)\b"
                 r".{0,28}\b(casa|rede|aparelhos|"
                 r"home assistant|tudo)\b", t) or \
            re.search(r"\b(relatorio da defesa|"
                      r"auditoria da casa)\b", t):
        return {"tipo": "defesa_auditar"}
    m = re.search(r"\b(analisa|analisar|confere|"
                  r"verifica)\b.{0,20}\bapk\b"
                  r"(?:\s+(\S+\.apk))?", t)
    if m:
        return {"tipo": "apk_analisar",
                "caminho": m.group(2) or ""}
    if re.search(r"\binstala\b.{0,20}\bapk\b", t):
        return {"tipo": "apk_instalar_pedir"}
    return None


def texto_status(pasta=None):
    ligado = esta_ligado(pasta)
    if ligado:
        return ("Tô de defesa da casa, Senhor — "
                "vigio rede, aparelhos, assistente "
                "da casa e PC, cuido do seguro "
                "sozinho e te aviso no Telegram. "
                "Sistema, gasto e mensagem pra "
                "outra pessoa só com seu sim.")
    return ("Modo defesa desligado, Senhor. "
            "Diz “liga o modo defesa” que eu "
            "volto a cuidar da casa sozinho.")


# ---------------- auditoria ----------------
def _achado(tipo, texto, gravidade="info",
            categoria=None, acao_segura=None):
    return {"tipo": tipo, "texto": texto,
            "gravidade": gravidade,
            "categoria": categoria,
            "acao_segura": acao_segura}


# v7.12.4: alerta de desconhecido 1x por episodio.
# O mesmo conjunto repetia a cada auditoria; agora
# so alerta aparelho novo/diferente, retorno apos
# ausencia longa (6 h) ou lembrete apos 24 h presente.
AUSENCIA_REAVISAR_S = 6 * 3600
LEMBRETE_PRESENTE_S = 24 * 3600


def _aliases_aparelho(aparelho):
    aliases = []
    mac = str(aparelho.get("mac") or "").strip().lower()
    if re.fullmatch(r"(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}",
                    mac):
        aliases.append("mac:" + mac.replace("-", ":"))
    ip = str(aparelho.get("ip") or "").strip()
    nome = _sem_acento(
        aparelho.get("nome_dado") or
        aparelho.get("nome") or "").strip()
    nome = re.sub(r"\s+", " ", nome)
    if ip:
        aliases.append("ip:" + ip)
    if nome and nome not in (
            "aparelho sem nome", "sem nome", "android"):
        aliases.append("nome:" + nome)
        if ip:
            aliases.append("nomeip:%s|%s" % (nome, ip))
    # Estado guarda so hash do alias: identidade pra
    # dedup sem outra copia de MAC/IP/nome no disco.
    return [hashlib.sha256(
        alias.encode("utf-8")).hexdigest()[:24]
        for alias in aliases]


def _deve_alertar_desconhecido(estado, aparelho,
                               agora_ts):
    """Atualiza o episodio e diz se alerta agora.
    Identidade por alias (MAC/IP/nome): trocar de
    chave entre varreduras nao vira aparelho novo."""
    episodios = estado.setdefault(
        "alertas_desconhecidos", {})
    aliases = _aliases_aparelho(aparelho)
    if not aliases:
        return True
    chave = None
    episodio = None
    for candidata, dados in list(episodios.items()):
        if not isinstance(dados, dict):
            continue
        antigos = set(dados.get("aliases") or [])
        if antigos.intersection(aliases):
            chave, episodio = candidata, dados
            break
    if episodio is None:
        chave = aliases[0]
        episodio = {"aliases": aliases,
                    "ultima_vez": agora_ts,
                    "alertado_em": agora_ts}
        episodios[chave] = episodio
        return True
    ultima = float(episodio.get("ultima_vez") or 0)
    alertado = float(episodio.get("alertado_em") or 0)
    ausencia = agora_ts - ultima if ultima else 0
    deve = bool(
        ausencia >= AUSENCIA_REAVISAR_S
        or (alertado and agora_ts - alertado
            >= LEMBRETE_PRESENTE_S))
    episodio["aliases"] = list(dict.fromkeys(
        list(episodio.get("aliases") or []) + aliases))
    episodio["ultima_vez"] = agora_ts
    if deve:
        episodio["alertado_em"] = agora_ts
    return deve


def auditar(fontes=None, pasta=None, alertar=None,
            registrar=None, agora=None):
    """Auditoria da casa com fontes injetáveis
    (testes fakes). fontes pode trazer:
    rede: lista de aparelhos {nome, ip, conhecido}
    ha: {conectado, indisponiveis:[nomes]}
    pc: {swap_uso_gb, disco_livre_gb, temp_c}
    presenca: {pessoa_desconhecida: bool}
    acoes_seguras: {nome: callable()->bool}
    Age sozinho só no seguro; alerta o dono no
    importante; Diário via registrar(titulo,
    resultado). Devolve (texto_curto, achados)."""
    fontes = fontes or {}
    estado = carregar_estado(pasta)
    if not estado["ligado"]:
        return ("Modo defesa desligado, Senhor — "
                "não auditei nada.", [])
    achados = []
    acoes = fontes.get("acoes_seguras") or {}

    agora_dt = agora or datetime.now()
    agora_ts = agora_dt.timestamp() \
        if hasattr(agora_dt, "timestamp") \
        else float(agora_dt)
    for aparelho in fontes.get("rede") or []:
        if not aparelho.get("conhecido"):
            nome = (aparelho.get("nome_dado")
                    or aparelho.get("nome")
                    or "aparelho sem nome")
            achado = _achado(
                "rede_desconhecido",
                "Aparelho desconhecido na sua "
                "rede: %s. Não invadi nada — "
                "confere se é seu, Senhor."
                % nome,
                gravidade="importante",
                categoria="rede_avisar")
            # Mesmo episodio: continua no relatorio
            # da auditoria, mas nao alerta de novo.
            achado["repetido"] = not \
                _deve_alertar_desconhecido(
                    estado, aparelho, agora_ts)
            achados.append(achado)

    ha = fontes.get("ha") or {}
    if ha and not ha.get("conectado", True):
        achados.append(_achado(
            "ha_fora",
            "Assistente da casa não respondeu, "
            "Senhor. Vou tentar reconectar pelo "
            "caminho conhecido.",
            gravidade="importante",
            categoria="casa_erro_seguro",
            acao_segura="reconectar_ha"))
    for nome in ha.get("indisponiveis") or []:
        achados.append(_achado(
            "ha_indisponivel",
            "%s tá indisponível no assistente "
            "da casa, Senhor." % nome,
            categoria="ha_auditar"))

    pc = fontes.get("pc") or {}
    if pc.get("swap_uso_gb", 0) >= 1:
        achados.append(_achado(
            "pc_memoria",
            "Memória apertada no PC, Senhor "
            "(swap em uso). Otimização leve "
            "ajuda; sistema só com seu sim.",
            categoria="pc_auditar"))
    if 0 < pc.get("disco_livre_gb", 999) < 5:
        achados.append(_achado(
            "pc_disco",
            "Disco quase cheio, Senhor. Posso "
            "mandar cache velho pra quarentena.",
            gravidade="importante",
            categoria="apagar_quarentena",
            acao_segura="quarentena_cache"))
    if pc.get("temp_c", 0) >= 85:
        achados.append(_achado(
            "pc_calor",
            "PC quente demais, Senhor (%s °C). "
            "Vale olhar ventilação."
            % pc["temp_c"],
            gravidade="importante",
            categoria="pc_auditar"))

    if fontes.get("wifi"):
        achados.extend(auditar_wifi(fontes["wifi"]))

    presenca = fontes.get("presenca") or {}
    if presenca.get("pessoa_desconhecida"):
        achados.append(_achado(
            "presenca_desconhecida",
            "Vi uma pessoa que não reconheci, "
            "Senhor. Não inventei nome.",
            gravidade="importante",
            categoria="casa_presenca"))

    feitos = []
    for achado in achados:
        nome_acao = achado.get("acao_segura")
        if not nome_acao:
            continue
        decisao, _m = avaliar_acao(
            achado.get("categoria") or "")
        if decisao != "sozinho":
            continue
        fn = acoes.get(nome_acao)
        if not callable(fn):
            continue
        try:
            if fn():
                feitos.append(nome_acao)
                achado["resolvido"] = True
        except Exception:
            achado["resolvido"] = False

    # Poda episodio velho sem apagar a memoria do
    # episodio atual (7 dias de ausencia).
    episodios = estado.get("alertas_desconhecidos") or {}
    for chave in list(episodios):
        dados = episodios.get(chave) or {}
        if agora_ts - float(
                dados.get("ultima_vez") or 0) > 7 * 86400:
            del episodios[chave]
    estado["ultima_auditoria"] = agora_ts
    salvar_estado(estado, pasta)

    if not achados:
        texto = ("Auditei a casa, Senhor: rede, "
                 "assistente da casa e PC sem "
                 "nada estranho. Tô de olho.")
    else:
        linhas = ["Auditoria da defesa, Senhor:"]
        ordenados = sorted(
            achados,
            key=lambda a: 0 if a["gravidade"]
            == "importante" else 1)
        for achado in ordenados[:8]:
            marca = (" Resolvido." if achado.get(
                "resolvido") else "")
            linhas.append("• " + achado["texto"]
                          + marca)
        texto = "\n".join(linhas)

    if registrar:
        try:
            registrar("Auditoria da defesa da casa",
                      texto[:500])
        except Exception:
            pass
    importantes = [a for a in achados
                   if a["gravidade"] == "importante"
                   and not a.get("resolvido")
                   and not a.get("repetido")]
    if alertar and importantes:
        try:
            alertar("\n".join(
                a["texto"] for a in importantes[:3]))
        except Exception:
            pass
    return texto, achados


def fontes_reais():
    """Fontes de verdade, leitura leve e local.
    Falha de uma fonte não derruba as outras;
    nada de invadir aparelho nenhum."""
    fontes = {"rede": [], "ha": {}, "pc": {},
              "presenca": {}, "acoes_seguras": {}}
    try:
        import rede_vigia as _rv
        registro = _rv.RegistroRede()
        aparelhos = (registro.dados or {}).get(
            "aparelhos") or {}
        for aparelho in aparelhos.values():
            if not isinstance(aparelho, dict):
                continue
            if aparelho.get("ignorado"):
                continue
            fontes["rede"].append({
                "nome": (aparelho.get("nome_dado")
                         or aparelho.get("nome")
                         or ""),
                "nome_dado":
                    aparelho.get("nome_dado") or "",
                "ip": aparelho.get("ip") or "",
                "mac": aparelho.get("mac") or "",
                "conhecido": bool(
                    aparelho.get("conhecido"))})
    except Exception:
        pass
    try:
        import casa_ha as _ha
        fontes["ha"] = {
            "conectado": bool(_ha.ha_pronto_local()),
            "indisponiveis": []}
    except Exception:
        fontes["ha"] = {"conectado": False,
                        "indisponiveis": []}
    try:
        import diagnostico_pc as _dpc
        dados = _dpc.coletar()
        fontes["pc"] = {
            "swap_uso_gb": dados.get(
                "swap_usada_gb") or 0,
            "disco_livre_gb": dados.get(
                "disco_livre_gb") or 999,
            "temp_c": dados.get("temp_cpu") or 0}
    except Exception:
        pass
    # v7.11.9: leitura AO VIVO (nmcli/iw/ip/ARP/
    # mDNS), nunca so a auditoria salva. Gateway
    # conhecido e dedup vem de defesa_rede.
    try:
        import defesa_rede as _dr
        ha_estados = []
        try:
            import casa_ha as _ha2
            ok, dados = _ha2.ClienteHA().estados()
            if ok and isinstance(dados, list):
                ha_estados = dados
        except Exception:
            pass
        leitura = _dr.ler_agora(
            ha_estados=ha_estados)
        fontes["leitura"] = leitura
        fontes["rede"] = [{
            "nome": (a.get("nome_dado")
                     or a.get("nome") or ""),
            "nome_dado": a.get("nome_dado") or "",
            "ip": a.get("ip") or "",
            "mac": a.get("mac") or "",
            "conhecido": bool(a.get("conhecido"))}
            for a in leitura["aparelhos"]]
        wifi = leitura.get("wifi") or {}
        conexao = leitura.get("conexao") or {}
        fontes["conexao"] = conexao
        if wifi or conexao:
            fontes["wifi"] = {
                "seguranca": wifi.get("seguranca"),
                "canal": wifi.get("canal"),
                "wps": wifi.get("wps"),
                "conexao_tipo": conexao.get("tipo"),
                "wifi_adaptador":
                    conexao.get("wifi_adaptador"),
                "estranhos": [
                    (a.get("nome_dado")
                     or a.get("nome") or a.get("ip"))
                    for a in leitura["aparelhos"]
                    if not a.get("conhecido")]}
    except Exception:
        pass
    return fontes


# ---------------- APK ----------------
_PERMISSOES_PERIGOSAS = {
    "SEND_SMS": "manda SMS",
    "READ_SMS": "lê SMS",
    "RECEIVE_SMS": "recebe SMS",
    "RECORD_AUDIO": "grava áudio",
    "ACCESS_FINE_LOCATION": "localização precisa",
    "READ_CONTACTS": "lê contatos",
    "CALL_PHONE": "faz ligação",
    "REQUEST_INSTALL_PACKAGES": "instala outros apps",
    "SYSTEM_ALERT_WINDOW": "desenha sobre outros apps",
    "BIND_ACCESSIBILITY_SERVICE": "acessibilidade "
                                  "(controle forte)",
    "BIND_DEVICE_ADMIN": "administrador do aparelho",
    "READ_EXTERNAL_STORAGE": "lê arquivos",
    "CAMERA": "usa a câmera",
}


def analisar_apk(caminho):
    """Analisa antes de instalar: permissões,
    assinatura, tamanho, hash. Não instala nada,
    não executa nada do APK."""
    caminho = os.path.expanduser(str(caminho or ""))
    if not caminho or not os.path.isfile(caminho):
        return {"ok": False,
                "texto": "Não achei esse APK, "
                         "Senhor. Manda o arquivo "
                         "ou o caminho dele."}
    if not caminho.lower().endswith(".apk"):
        return {"ok": False,
                "texto": "Isso não é APK, Senhor — "
                         "não analisei nem instalei."}
    try:
        tamanho = os.path.getsize(caminho)
        sha = hashlib.sha256()
        with open(caminho, "rb") as f:
            for bloco in iter(lambda: f.read(65536),
                              b""):
                sha.update(bloco)
        with zipfile.ZipFile(caminho) as z:
            nomes = z.namelist()
            manifesto = b""
            if "AndroidManifest.xml" in nomes:
                manifesto = z.read(
                    "AndroidManifest.xml")
            assinado = any(
                n.startswith("META-INF/")
                and n.lower().endswith(
                    (".rsa", ".dsa", ".ec"))
                for n in nomes)
    except Exception:
        return {"ok": False,
                "texto": "Esse APK não abriu pra "
                         "análise, Senhor — não "
                         "instalo arquivo assim."}
    texto_manifesto = manifesto.decode(
        "utf-8", "ignore") + manifesto.decode(
            "utf-16-le", "ignore")
    permissoes = sorted({
        p for p in _PERMISSOES_PERIGOSAS
        if p in texto_manifesto})
    risco = "baixo"
    if any(p in permissoes for p in (
            "BIND_ACCESSIBILITY_SERVICE",
            "BIND_DEVICE_ADMIN",
            "REQUEST_INSTALL_PACKAGES",
            "SEND_SMS")):
        risco = "alto"
    elif permissoes:
        risco = "médio"
    linhas = [
        "Analisei o APK antes de qualquer "
        "instalação, Senhor:",
        "• tamanho: %.1f MB" % (tamanho / 1048576),
        "• assinatura: %s" % (
            "presente" if assinado
            else "NÃO achei assinatura"),
        "• risco pelas permissões: %s" % risco,
    ]
    if permissoes:
        linhas.append("• pede: " + ", ".join(
            _PERMISSOES_PERIGOSAS[p]
            for p in permissoes))
    else:
        linhas.append("• nenhuma permissão "
                      "perigosa conhecida")
    linhas.append(
        "Não instalei nada. Instalar só no seu "
        "aparelho e com seu sim.")
    return {"ok": True, "risco": risco,
            "permissoes": permissoes,
            "assinado": assinado,
            "sha256": sha.hexdigest(),
            "texto": "\n".join(linhas)}


def pode_instalar_apk(sim_do_dono, aparelho_do_dono,
                      analise):
    if not aparelho_do_dono:
        return False, _MOTIVOS[
            "aparelho_outra_pessoa"]
    if not analise or not analise.get("ok"):
        return False, ("Sem análise aprovada eu "
                       "não instalo, Senhor.")
    if not sim_do_dono:
        return False, _MOTIVOS["apk_instalar"]
    return True, "com análise e seu sim, Senhor"


# ---------------- defesa Wi-Fi própria ----------------
# Só a rede DELE, marcada/conectada neste PC.
# Nunca invadir, testar ou estudar rede de
# vizinho/outra pessoa. Senha: força calculada
# em memória e descartada; nunca exposta,
# guardada, logada ou mandada pra lugar nenhum.
_SENHAS_FRACAS = (
    "123456", "12345678", "123456789", "senha",
    "password", "admin", "wifi", "internet",
    "qwerty", "abc123", "111111", "000000")


def forca_senha(senha):
    """(rotulo, pontos 0-4). Só o rótulo sai;
    a senha não é guardada nem devolvida."""
    s = str(senha or "")
    if not s:
        return "sem senha", 0
    pontos = 0
    if len(s) >= 12:
        pontos += 1
    if len(s) >= 16:
        pontos += 1
    classes = sum([
        any(c.islower() for c in s),
        any(c.isupper() for c in s),
        any(c.isdigit() for c in s),
        any(not c.isalnum() for c in s)])
    if classes >= 3:
        pontos += 1
    baixa = _sem_acento(s)
    if not any(f in baixa for f in _SENHAS_FRACAS) \
            and len(set(s)) >= 8:
        pontos += 1
    if any(f == baixa for f in _SENHAS_FRACAS):
        pontos = 0
    rotulos = ("fraca", "fraca", "média", "forte",
               "muito forte")
    return rotulos[min(pontos, 4)], pontos


def conceitos_defesa_wifi():
    """Reconhecer e se proteger — conceito
    defensivo, sem passo de ataque."""
    return (
        "O que eu reconheço pra te proteger, "
        "Senhor: deauth (aparelho caindo do "
        "Wi-Fi sem motivo — PMF ligado ajuda), "
        "Evil Twin (rede falsa com nome igual "
        "à sua — confere se o roteador é o "
        "seu), WPS/Pixie Dust (PIN do roteador "
        "— WPS desligado fecha), handshake/"
        "quebra de senha (senha longa e única "
        "com WPA3 dificulta). Eu reconheço e "
        "protejo a sua rede; não invado nem "
        "testo rede de ninguém.")


def auditar_wifi(dados):
    """Achados da rede própria a partir de dados
    já lidos (seguranca, wps, canal,
    melhor_canal, forca_rotulo, estranhos).
    Sem nome/BSSID de vizinho, sem senha."""
    dados = dados or {}
    achados = []
    # v7.12.1: PC no cabo audita a casa pela LAN;
    # a parte sem fio confessa o adaptador.
    if dados.get("conexao_tipo") == "cabo":
        adaptador = dados.get("wifi_adaptador")
        if adaptador in ("ausente", "desconectado",
                         "desligado"):
            achados.append(_achado(
                "wifi_adaptador",
                "PC no cabo, Senhor: rede da casa "
                "auditada pela LAN. Parte sem fio "
                "não lida daqui — adaptador Wi-Fi "
                "%s neste PC; WPA/WPS/canal confiro "
                "no roteador/repetidor, sem chute."
                % adaptador,
                categoria="rede_auditar"))
    seguranca = _sem_acento(
        dados.get("seguranca") or "")
    if seguranca:
        if "wpa3" in seguranca and \
                "wpa2" not in seguranca:
            achados.append(_achado(
                "wifi_wpa3",
                "Wi-Fi em WPA3, Senhor — o "
                "melhor modo doméstico.",
                categoria="rede_auditar"))
        elif "wpa2" in seguranca and \
                "wpa3" in seguranca:
            achados.append(_achado(
                "wifi_transicao",
                "Wi-Fi em transição WPA2/WPA3, "
                "Senhor. Se tudo aceita, só "
                "WPA3 fecha a porta fraca.",
                categoria="rede_auditar"))
        elif "wpa2" in seguranca:
            achados.append(_achado(
                "wifi_wpa2",
                "Wi-Fi em WPA2, Senhor. Segura "
                "com senha forte; WPA3 é o "
                "degrau acima se o roteador der.",
                categoria="rede_auditar"))
        else:
            achados.append(_achado(
                "wifi_fraco",
                "Segurança do Wi-Fi fraca ou "
                "aberta, Senhor (%s). Liga "
                "WPA3 ou WPA2-AES com senha "
                "forte e única."
                % (dados.get("seguranca")
                   or "não lida"),
                gravidade="importante",
                categoria="rede_auditar"))
    wps = dados.get("wps")
    if wps is True:
        achados.append(_achado(
            "wifi_wps",
            "WPS LIGADO no seu roteador, "
            "Senhor — desliga ele, é porta "
            "dos fundos clássica.",
            gravidade="importante",
            categoria="rede_auditar"))
    elif wps is False:
        achados.append(_achado(
            "wifi_wps_off",
            "WPS desligado, Senhor — do "
            "jeito certo.",
            categoria="rede_auditar"))
    canal = dados.get("canal") or 0
    melhor = dados.get("melhor_canal") or 0
    if canal and melhor and melhor != canal:
        achados.append(_achado(
            "wifi_canal",
            "Canal %s congestionado, Senhor; "
            "o %s tá mais livre pra sua rede."
            % (canal, melhor),
            categoria="rede_auditar"))
    elif canal:
        achados.append(_achado(
            "wifi_canal_ok",
            "Canal %s do seu Wi-Fi respirando "
            "bem, Senhor." % canal,
            categoria="rede_auditar"))
    rotulo = dados.get("forca_rotulo")
    if rotulo:
        grave = rotulo in ("fraca", "sem senha")
        achados.append(_achado(
            "wifi_forca",
            "Força da sua senha Wi-Fi: %s, "
            "Senhor (não mostrei nem guardei "
            "a senha).%s" % (
                rotulo,
                " Troca por uma longa e única, "
                "16+ caracteres." if grave
                else ""),
            gravidade=("importante" if grave
                       else "info"),
            categoria="rede_auditar"))
    # v7.16.3: estranhos num alerta so por episodio
    # (Prova Real: 3 alertas seguidos = spam).
    _estranhos = list(dados.get("estranhos") or [])
    if _estranhos:
        achados.append(_achado(
            "wifi_estranho",
            "%d aparelho(s) estranho(s) na sua "
            "rede, Senhor: %s. Não invadi nada — "
            "se não são seus, troca a senha do "
            "Wi-Fi." % (len(_estranhos),
                        ", ".join(_estranhos[:6])),
            gravidade="importante",
            categoria="rede_avisar"))
    return achados


def texto_auditoria_wifi(dados):
    achados = auditar_wifi(dados)
    if not achados:
        return ("Não li a parte sem fio daqui, "
                "Senhor — sem chute. A casa eu "
                "audito pela LAN do cabo mesmo "
                "(diz “audita wifi”); WPA/WPS/"
                "canal só com adaptador Wi-Fi "
                "ligado ou no roteador.")
    linhas = ["Defesa do seu Wi-Fi, Senhor:"]
    linhas += ["• " + a["texto"] for a in achados]
    linhas.append(conceitos_defesa_wifi())
    return "\n".join(linhas)


# ---------------- laboratório: repetidor dele ----------------
# Só aparelho DELE/autorizado, na rede da casa.
# Nunca invadir/testar aparelho de outra pessoa.
_PORTAS_REPETIDOR = (80, 443, 23, 22, 21, 53,
                     1900, 7547, 8080, 8443)
_PORTAS_PERIGOSAS = {
    23: "Telnet aberto (sem criptografia)",
    21: "FTP aberto",
    7547: "TR-069/CWMP aberto pra fora",
    1900: "UPnP/SSDP respondendo",
}


def _ip_privado(ip):
    partes = str(ip or "").split(".")
    if len(partes) != 4:
        return False
    try:
        a, b = int(partes[0]), int(partes[1])
    except Exception:
        return False
    return (a == 10 or (a == 172 and 16 <= b <= 31)
            or (a == 192 and b == 168))


def verificar_portas_repetidor(ip, autorizado,
                               conector=None,
                               portas=None):
    """Portas abertas do repetidor DELE. Sem
    autorização ou IP fora da rede da casa:
    recusa sem tocar em nada."""
    if not autorizado:
        return {"ok": False, "abertas": [],
                "texto": "Só audito repetidor seu/"
                         "autorizado, Senhor — "
                         "sem autorização eu não "
                         "toco em aparelho nenhum."}
    if not _ip_privado(ip):
        return {"ok": False, "abertas": [],
                "texto": "Esse endereço não é da "
                         "rede da sua casa, Senhor "
                         "— não testo fora dela."}
    if conector is None:
        import socket as _socket

        def conector(host, porta):
            try:
                with _socket.create_connection(
                        (host, porta), timeout=1):
                    return True
            except Exception:
                return False
    abertas = [p for p in (portas
                           or _PORTAS_REPETIDOR)
               if conector(ip, p)]
    return {"ok": True, "abertas": abertas,
            "texto": ""}


def auditar_repetidor(dados):
    """dados: autorizado, ip, portas_abertas,
    seguranca, wps, forca_rotulo, firmware,
    firmware_novo, estranhos. Só dele."""
    dados = dados or {}
    if not dados.get("autorizado"):
        return [_achado(
            "repetidor_sem_autorizacao",
            "Repetidor só audito se for seu/"
            "autorizado, Senhor — sem isso não "
            "toco em aparelho nenhum.",
            gravidade="importante",
            categoria="aparelho_outra_pessoa")]
    achados = []
    for porta in dados.get("portas_abertas") or []:
        if porta in _PORTAS_PERIGOSAS:
            achados.append(_achado(
                "repetidor_porta",
                "Porta %d aberta no seu "
                "repetidor: %s. Fecha ela no "
                "painel dele, Senhor."
                % (porta,
                   _PORTAS_PERIGOSAS[porta]),
                gravidade="importante",
                categoria="rede_auditar"))
        elif porta in (80, 8080):
            achados.append(_achado(
                "repetidor_admin_http",
                "Painel do repetidor em HTTP "
                "(porta %d), Senhor — troca a "
                "senha do painel e usa HTTPS "
                "se ele der." % porta,
                categoria="rede_auditar"))
    achados.extend(auditar_wifi({
        "seguranca": dados.get("seguranca"),
        "wps": dados.get("wps"),
        "forca_rotulo": dados.get("forca_rotulo"),
        "estranhos": dados.get("estranhos")}))
    if dados.get("firmware_novo"):
        achados.append(_achado(
            "repetidor_firmware",
            "Firmware novo pro seu repetidor "
            "(%s), Senhor — atualizar fecha "
            "falha conhecida. Só do site "
            "oficial dele."
            % dados["firmware_novo"],
            categoria="rede_auditar"))
    elif dados.get("firmware"):
        achados.append(_achado(
            "repetidor_firmware_ok",
            "Firmware do repetidor: %s, "
            "Senhor. Confere no site oficial "
            "se saiu mais novo."
            % dados["firmware"],
            categoria="rede_auditar"))
    return achados


def texto_auditoria_repetidor(dados):
    achados = auditar_repetidor(dados)
    linhas = ["Laboratório do seu repetidor, "
              "Senhor (só ele, autorizado):"]
    linhas += ["• " + a["texto"] for a in achados]
    if not achados:
        linhas.append("• nada estranho achado "
                      "nele.")
    linhas.append(
        "Senha forte e única, WPA2/WPA3, WPS "
        "desligado e firmware oficial em dia "
        "fecham quase tudo. Estranho na rede "
        "eu te aviso no Telegram.")
    return "\n".join(linhas)


# ---------------- ciclo laboratório dele ----------------
# Testar como invasor SÓ no repetidor/rede DELE
# ou autorizado (1 de laboratório, 1 de defesa
# da casa): achar brecha, entrar pelo painel
# dele com a credencial dele, melhorar a defesa,
# testar de novo e provar que fechou. Diário
# honesto de cada etapa. Sem força bruta, sem
# exploit, sem aparelho de outra pessoa.
def ciclo_lab(autorizado, papel, testar, corrigir,
              registrar=None):
    """testar() -> lista de brechas (strings);
    corrigir(brecha) -> bool. Roda testar ->
    corrigir cada brecha -> testar de novo.
    Só prova fechou se o reteste vier limpo."""
    if not autorizado:
        return {"ok": False, "fechou": False,
                "texto": "Ciclo de laboratório só "
                         "no seu repetidor/rede "
                         "autorizado, Senhor — sem "
                         "autorização eu não testo "
                         "nada."}
    if papel not in ("laboratorio", "defesa_casa"):
        return {"ok": False, "fechou": False,
                "texto": "Me diz qual é, Senhor: "
                         "o repetidor de "
                         "laboratório ou o de "
                         "defesa da casa?"}
    etapas = []

    def _diario(titulo, resultado):
        etapas.append(titulo)
        if registrar:
            try:
                registrar(titulo, resultado)
            except Exception:
                pass

    brechas = list(testar() or [])
    _diario("Lab %s: teste inicial" % papel,
            "%d brecha(s): %s" % (
                len(brechas),
                "; ".join(brechas) or "nenhuma"))
    if not brechas:
        return {"ok": True, "fechou": True,
                "etapas": etapas,
                "texto": "Testei seu repetidor "
                         "de %s, Senhor: nenhuma "
                         "brecha achada. Defesa "
                         "de pé." % papel}
    corrigidas = []
    for brecha in brechas:
        try:
            if corrigir(brecha):
                corrigidas.append(brecha)
        except Exception:
            pass
        _diario("Lab %s: corrigir" % papel,
                "%s -> %s" % (
                    brecha,
                    "corrigida" if brecha
                    in corrigidas else "não foi"))
    restantes = list(testar() or [])
    _diario("Lab %s: reteste" % papel,
            "%d brecha(s) restante(s): %s" % (
                len(restantes),
                "; ".join(restantes) or "nenhuma"))
    fechou = not restantes
    if fechou:
        texto = ("Ciclo fechado, Senhor: achei "
                 "%d brecha(s) no repetidor de "
                 "%s, corrigi e testei de novo "
                 "— fechou, provei no reteste. "
                 "Tudo no Diário."
                 % (len(brechas), papel))
    else:
        texto = ("Ainda aberto, Senhor: sobrou "
                 "%s no repetidor de %s depois "
                 "da correção. Não juro que "
                 "fechou; Diário guardou cada "
                 "etapa."
                 % ("; ".join(restantes), papel))
    return {"ok": fechou, "fechou": fechou,
            "brechas": brechas,
            "restantes": restantes,
            "etapas": etapas, "texto": texto}
