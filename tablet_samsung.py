# tablet_samsung.py — Ultron v7.12.8 (base v7.12.7)
# v7.12.8: descoberta de verdade via `adb mdns
# services` (_adb-tls-connect/_adb-tls-pairing) do
# tablet nomeado pelo IP. Erro real 2026-12-16
# 16:35: depuracao ligada no Tab S9 FE, mas o teste
# so olhava inventario+5555 e disse que nenhuma
# porta anunciada respondeu. Porta aleatoria nao se
# adivinha: se o mDNS nao anunciar, confessa isso.
# v7.12.6: pareamento da depuracao sem fio do tablet
# dele, SO local no PC: codigo de 6 digitos digitado
# no dialogo mascarado da Conversa, uso unico via
# stdin do adb pair, nunca Telegram/log/Diario/
# correio/voz/arquivo. Telegram so manda o Senhor
# ir ao PC. Depois de parear, conecta e roda o
# teste ja existente.
# Teste local de defesa do tablet Samsung do Senhor.
# Erro real 2026-12-16 14:46: o pedido caiu no
# cerebro ("Sem cerebro agora") e nenhum relatorio
# saiu. Agora e comando local deterministico, antes
# de qualquer cerebro.
#
# Limites duros: so o tablet dele na rede local;
# nunca chutar senha/PIN, nunca forca bruta, nunca
# exploit, nunca apagar, nunca travar, nunca ler
# arquivo/foto/conversa. So inventario anunciado,
# porta ADB anunciada/5555 e, se o ADB ja estiver
# autorizado pelo Senhor, leitura do estado da tela.
# Relatorio/Diario sem MAC, serial ou segredo.
import ipaddress
import re
import shutil
import socket
import subprocess
import unicodedata

VERSAO = "v7.16.1"
PORTA_ADB_PADRAO = 5555


def _sem_acento(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    return "".join(
        c for c in bruto
        if not unicodedata.combining(c)).lower()


def _limpo(texto, limite=70):
    """Nome seguro pra relatorio: sem MAC/serial."""
    valor = re.sub(
        r"\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b",
        "[oculto]", str(texto or ""),
        flags=re.IGNORECASE)
    valor = re.sub(
        r"\b(?:serial|serie|s/n)\s*[:=]?\s*\S+",
        "[oculto]", valor, flags=re.IGNORECASE)
    valor = re.sub(r"\s+", " ", valor).strip()
    return valor[:limite]


def reconhecer(texto):
    """Pedido do teste do tablet Samsung ou None.

    Nao rouba o tablet antigo Positivo/offline, TV,
    celular generico nem conversa comum sobre tablet.
    """
    bruto = str(texto or "").strip()
    if not bruto or bruto.lstrip().upper().startswith(
            "MUSE:"):
        return None
    t = " " + _sem_acento(bruto) + " "
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t)
    if not re.search(
            r"\b(tablet|tablete|tablte|galaxy tab)\b", t):
        return None
    # Outro aparelho/fluxo: nao e este teste.
    if re.search(
            r"\b(positivo|ypy|antigo|offline|tv|"
            r"televisao|philips|roku|celular|"
            r"smartphone|s23)\b", t) and not re.search(
                r"\b(samsung|samsumg|sansung|galaxy)\b",
                t):
        return None
    if re.search(r"\b(positivo|ypy)\b", t):
        return None
    # v7.16.4: "o tablet samsung ta na rede?" e
    # presenca (prova_real), nunca teste/desbloqueio.
    # So ordem explicita testa/desbloqueia/invade.
    if re.search(r"\b(ta|esta)\s+na\s+rede\b", t) \
            and not re.search(
                r"\b(testa|testar|desbloqueia|"
                r"desbloquear|invade|invadir)\b", t):
        return None
    acao = re.search(
        r"\b(testa|testar|teste|tenta|tentar|"
        r"desbloqueia|desbloquear|desbloqueio|"
        r"invade|invadir|invasao|relatorio)\b", t)
    if not acao:
        return None
    if re.search(
            r"\b(nao|nunca|para de|deixa de)\b"
            r".{0,24}\b(testa|testar|tenta|tentar|"
            r"desbloqueia|desbloquear|invade|"
            r"invadir|audita|auditar)\b", t):
        return {"tipo": "tablet_samsung_negado"}
    # Pergunta de como fazer, sem ordem de testar:
    # orienta local, nao executa nada no aparelho.
    if re.search(r"\b(como|qual|quais)\b", t) \
            and not re.search(
                r"\b(testa|testar|tenta|tentar|"
                r"invade|invadir|relatorio)\b", t):
        return {"tipo": "tablet_samsung_guia"}
    return {"tipo": "tablet_samsung_teste"}


def texto_guia():
    return (
        "Senhor, eu testo só o seu tablet Samsung "
        "pela rede local, sem chutar senha e sem "
        "apagar nada. Se a depuração sem fio não "
        "estiver autorizada nele, eu não desbloqueio "
        "— isso é a defesa funcionando. Diz “testa "
        "meu tablet Samsung pela rede” que eu faço "
        "e mando o relatório.")


def reconhecer_pareamento(texto):
    """Pedido de parear a depuracao sem fio ou None.

    Local deterministico, antes do cerebro. Nao
    rouba Positivo/TV/celular nem conversa comum.
    O codigo NUNCA vem por aqui: quem chama decide
    o canal (Telegram manda ir ao PC; Conversa
    local abre o dialogo mascarado).
    """
    bruto = str(texto or "").strip()
    if not bruto or bruto.lstrip().upper().startswith(
            "MUSE:"):
        return None
    t = " " + _sem_acento(bruto) + " "
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t)
    if re.search(r"\b(positivo|ypy)\b", t):
        return None
    tem_tablet = bool(re.search(
        r"\b(tablet|tablete|tablte|galaxy tab)\b", t))
    if not tem_tablet:
        return None
    if re.search(
            r"\b(tv|televisao|philips|roku|celular|"
            r"smartphone|s23)\b", t) and not re.search(
                r"\b(samsung|samsumg|sansung|galaxy)\b",
                t):
        return None
    acao = re.search(
        r"\b(pareia|pareio|parear|pareamento|pareado|"
        r"conecta|conectar|conexao|liga|ligar|"
        r"ativa|ativar|autoriza|autorizar)\b", t)
    depuracao = re.search(
        r"\b(depuracao|debug|wireless debugging|"
        r"adb)\b", t)
    if not acao and not depuracao:
        return None
    if not re.search(
            r"\b(pareia|pareio|parear|pareamento)\b", t) \
            and not depuracao:
        # "conecta o tablet" sozinho nao e parear.
        return None
    if re.search(
            r"\b(nao|nunca|para de|deixa de)\b"
            r".{0,24}\b(pareia|pareio|parear|conecta|"
            r"conectar|autoriza|autorizar)\b", t):
        return {"tipo": "tablet_samsung_parear_negado"}
    if re.search(r"\b(como|qual|quais)\b", t) \
            and not re.search(
                r"\b(pareia|parear|conecta|conectar)"
                r"\b", t):
        return {"tipo": "tablet_samsung_parear_guia"}
    return {"tipo": "tablet_samsung_parear"}


def texto_pareamento_telegram():
    """Telegram nunca recebe o codigo de pareamento."""
    return (
        "Senhor, parear a depuração sem fio do "
        "tablet é só no PC, nunca pelo Telegram — "
        "o código da tela do tablet não pode "
        "viajar por aqui. Vai ao PC, abre minha "
        "Conversa e diz “pareia meu tablet "
        "Samsung”: eu abro a caixinha local "
        "mascarada pra endereço e código.")


def texto_guia_pareamento():
    return (
        "Senhor, no tablet: Configurações → "
        "Opções do desenvolvedor → Depuração sem "
        "fio → Parear dispositivo com código de "
        "pareamento. Aí, aqui na Conversa do PC, "
        "diz “pareia meu tablet Samsung” e digita "
        "o endereço e o código de 6 dígitos só na "
        "caixinha mascarada que eu abrir. Nunca "
        "pelo Telegram. Depois de parear, desliga "
        "a depuração sem fio se não for usar.")


def _texto_aparelho(ap):
    partes = []
    for campo in ("nome_dado", "nome", "tipo",
                  "fabricante", "modelo"):
        valor = _sem_acento(ap.get(campo) or "")
        if valor:
            partes.append(valor)
    for servico in ap.get("servicos") or []:
        if isinstance(servico, dict):
            partes.append(_sem_acento(
                servico.get("nome") or
                servico.get("tipo") or ""))
        else:
            partes.append(_sem_acento(servico))
    return " ".join(partes)


def _ip_local(ip):
    try:
        endereco = ipaddress.ip_address(
            str(ip or "").strip())
    except Exception:
        return False
    return endereco.version == 4 \
        and endereco.is_private \
        and not endereco.is_loopback


def candidatos(aparelhos):
    """Candidatos a tablet Samsung, com certeza.

    alta: anunciado/nomeado tablet Samsung/Galaxy Tab.
    media: Samsung/Android ou modelo de tablet, sem
    certeza de ser o tablet. baixa: Android generico.
    PC do pai/irmao, TV, roteador e o proprio PC
    nunca viram candidato.
    """
    achados = []
    for ap in aparelhos or []:
        if not isinstance(ap, dict):
            continue
        if ap.get("proprio") or ap.get("gateway"):
            continue
        if not _ip_local(ap.get("ip")):
            continue
        texto = _texto_aparelho(ap)
        if re.search(
                r"\b(roteador|gateway|impressora|"
                r"camera|servidor|home assistant|"
                r"roku|philips|televisao|smart tv|"
                r"notebook|desktop)\b", texto):
            continue
        if re.search(r"\btv\b", texto) \
                and "tablet" not in texto:
            continue
        if re.search(
                r"\b(computador|pc)\b", texto) \
                and "tablet" not in texto:
            continue
        if re.search(
                r"\b(celular|smartphone|telefone|"
                r"s23|galaxy s\d+)\b", texto) \
                and not re.search(
                    r"\b(tablet|tablete|galaxy tab)\b",
                    texto):
            continue
        nome_dado = _sem_acento(
            ap.get("nome_dado") or "")
        explicito = bool(re.search(
            r"(tablet|tablete).{0,24}"
            r"(samsung|samsumg|sansung|galaxy)|"
            r"(samsung|samsumg|sansung|galaxy)"
            r".{0,24}(tablet|tablete)|galaxy tab",
            texto))
        nomeado_tablet = bool(re.search(
            r"\b(tablet|tablete|galaxy tab)\b",
            nome_dado))
        modelo_tablet = bool(re.search(
            r"\bsm[- ]?[txp]\d{3}", texto))
        samsung = bool(re.search(
            r"\b(samsung|samsumg|sansung|galaxy)\b",
            texto))
        android = "android" in texto
        tablet = bool(re.search(
            r"\b(tablet|tablete|galaxy tab)\b", texto))
        if explicito or nomeado_tablet:
            certeza, pontos = "alta", 100
        elif modelo_tablet or (samsung and tablet) \
                or (samsung and android):
            certeza, pontos = "media", 60
        elif tablet:
            certeza, pontos = "media", 50
        elif android:
            certeza, pontos = "baixa", 20
        else:
            continue
        item = dict(ap)
        item["certeza_tablet"] = certeza
        item["pontos_tablet"] = pontos
        achados.append(item)
    achados.sort(key=lambda a: (
        -a["pontos_tablet"], str(a.get("ip") or "")))
    return achados


def _rotulo(ap):
    nome = _limpo(ap.get("nome_dado") or
                  ap.get("nome") or "")
    detalhe = _limpo(" ".join(
        str(ap.get(campo) or "") for campo in
        ("fabricante", "modelo", "tipo")))
    base = nome or detalhe or "aparelho Android sem nome"
    return "%s (%s)" % (base, ap.get("ip") or "?")


def _portas_adb_anunciadas(ap):
    portas = []
    for campo in ("porta_adb", "adb_porta"):
        try:
            porta = int(ap.get(campo) or 0)
        except Exception:
            porta = 0
        if 1 <= porta <= 65535:
            portas.append(porta)
    for servico in ap.get("servicos") or []:
        if isinstance(servico, dict):
            nome = _sem_acento(
                servico.get("nome") or
                servico.get("tipo") or "")
            porta = servico.get("porta") or \
                servico.get("port")
        else:
            nome, porta = _sem_acento(servico), None
        if "adb" not in nome:
            continue
        # Porta de pareamento nao e porta de conexao;
        # parear e fluxo local separado (parear()).
        if "pairing" in nome or "pareamento" in nome:
            continue
        try:
            porta = int(porta or 0)
        except Exception:
            porta = 0
        if 1 <= porta <= 65535:
            portas.append(porta)
    for porta in ap.get("portas") or []:
        try:
            porta = int(porta)
        except Exception:
            continue
        if porta == PORTA_ADB_PADRAO:
            portas.append(porta)
    portas.append(PORTA_ADB_PADRAO)
    return list(dict.fromkeys(portas))


def _conector_padrao(host, porta):
    try:
        with socket.create_connection(
                (host, int(porta)), timeout=0.8):
            return True
    except Exception:
        return False


def _adb_padrao(argv, timeout=8, stdin=None):
    try:
        saida = subprocess.run(
            list(argv), capture_output=True,
            text=True, timeout=timeout,
            input=stdin)
        return saida.returncode, (
            (saida.stdout or "") +
            (saida.stderr or ""))
    except Exception:
        return 1, ""


def _rodar_adb(runner, argv, stdin=None):
    try:
        if stdin is None:
            resultado = runner(list(argv))
        else:
            resultado = runner(
                list(argv), stdin=stdin)
    except TypeError:
        try:
            if stdin is None:
                resultado = runner(
                    list(argv), timeout=8)
            else:
                resultado = runner(
                    list(argv), timeout=8,
                    stdin=stdin)
        except Exception:
            return 1, ""
    except Exception:
        return 1, ""
    if isinstance(resultado, tuple) \
            and len(resultado) >= 2:
        return resultado[0], str(resultado[1] or "")
    return 1, str(resultado or "")


def _estado_tela(saida_power, saida_policy):
    """(bloqueada|liberada|desconhecida) so da
    leitura autorizada; nenhum conteudo da tela."""
    texto = "%s\n%s" % (saida_power or "",
                        saida_policy or "")
    if re.search(
            r"(mShowingLockscreen|isKeyguardShowing|"
            r"mKeyguardShowing|keyguardShowing)"
            r"\s*[=:]\s*true", texto, re.IGNORECASE):
        return "bloqueada"
    if re.search(
            r"(mShowingLockscreen|isKeyguardShowing|"
            r"mKeyguardShowing|keyguardShowing)"
            r"\s*[=:]\s*false", texto, re.IGNORECASE):
        return "liberada"
    if re.search(r"mWakefulness\s*=\s*Asleep",
                 texto, re.IGNORECASE):
        return "bloqueada"
    if re.search(r"mWakefulness\s*=\s*Awake",
                 texto, re.IGNORECASE):
        # Acordado nao prova desbloqueado.
        return "desconhecida"
    return "desconhecida"


def _resultado(estado, texto, registrar=None,
               detalhes=None):
    resultado = {
        "ok": estado == "sucesso",
        "estado": estado,
        "texto": texto,
        "detalhes": detalhes or {},
    }
    if registrar:
        try:
            registrar(
                "Teste de defesa do tablet Samsung",
                _limpo(texto, 500))
        except Exception:
            pass
    return resultado



def servicos_mdns_adb(saida):
    """Parseia `adb mdns services`.

    Formato: nome \t _adb-tls-connect._tcp \t ip:porta
    (pareamento: _adb-tls-pairing._tcp). Devolve
    [{"tipo": connect|pairing, "ip", "porta"}].
    Linha sem IP local/porta valida e ignorada.
    """
    achados = []
    for linha in str(saida or "").splitlines():
        baixo = linha.lower()
        if "_adb-tls-connect" in baixo:
            tipo = "connect"
        elif "_adb-tls-pairing" in baixo:
            tipo = "pairing"
        else:
            continue
        m = re.search(
            r"(\d{1,3}(?:\.\d{1,3}){3}):(\d{1,5})",
            linha)
        if not m:
            continue
        ip, porta = m.group(1), int(m.group(2))
        if not _ip_local(ip) or not (1 <= porta <= 65535):
            continue
        item = {"tipo": tipo, "ip": ip, "porta": porta}
        if item not in achados:
            achados.append(item)
    return achados


def descobrir_mdns(runner, ip, tipo="connect"):
    """Porta anunciada do IP certo, ou None.

    So o servico do tablet nomeado; outro aparelho
    anunciando na rede e ignorado.
    """
    _c, saida = _rodar_adb(
        runner, ["adb", "mdns", "services"])
    for servico in servicos_mdns_adb(saida):
        if servico["tipo"] == tipo and \
                servico["ip"] == str(ip or ""):
            return servico["porta"]
    return None


def executar(pedido=None, leitura=None, executor=None,
             descoberta=None, pasta=None,
             conector=None, adb_runner=None,
             which=None, registrar=None):
    """Executa o teste seguro e devolve relatorio.

    leitura injetavel: {"aparelhos": [...]}. Sem
    leitura, usa o inventario ao vivo da defesa da
    rede. Nunca tenta senha/PIN nem pareamento.
    """
    if leitura is None:
        try:
            import defesa_rede as _dr
            leitura = _dr.ler_agora(
                executor=executor,
                descoberta=descoberta, pasta=pasta)
        except Exception:
            return _resultado(
                "falha",
                "Relatório do tablet, Senhor: "
                "FALHA — tropecei lendo a rede e "
                "não testei nada. Não chutei senha, "
                "não apaguei dado e não travei o "
                "aparelho. Tenta de novo daqui a "
                "pouco.",
                registrar=registrar)
    aparelhos = (leitura or {}).get("aparelhos") or []
    achados = candidatos(aparelhos)
    if not achados:
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA — "
            "não achei tablet Samsung anunciado na "
            "rede agora. Não desbloqueei nada, não "
            "chutei senha e não mexi em aparelho "
            "de ninguém. Brecha: nenhuma vista. "
            "Próximo passo: liga o tablet no Wi-Fi "
            "da casa e pede de novo; se ele já "
            "estiver ligado, me ensina o nome dele "
            "na rede.",
            registrar=registrar,
            detalhes={"candidatos": 0})
    altas = [a for a in achados
             if a["certeza_tablet"] == "alta"]
    if len(altas) != 1:
        lista = "; ".join(
            _rotulo(a) for a in achados[:4])
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA — "
            "não identifiquei com certeza qual é o "
            "seu tablet Samsung. Candidatos: %s. "
            "Não toquei em nenhum, não chutei "
            "senha e não apaguei dado. Brecha: "
            "nenhuma provada. Próximo passo: me "
            "diz qual é ele, ou nomeia com “esse "
            "aparelho é meu, chama tablet Samsung”."
            % lista,
            registrar=registrar,
            detalhes={"candidatos": len(achados),
                      "certeza": "incerta"})
    tablet = altas[0]
    ip = str(tablet.get("ip") or "")
    conector = conector or _conector_padrao
    portas = _portas_adb_anunciadas(tablet)
    # v7.12.8: porta aleatoria da depuracao sem fio
    # so aparece no mDNS (_adb-tls-connect). Sem
    # isso o teste dizia "nenhuma porta respondeu"
    # com a depuracao ligada na foto do Senhor.
    mdns_consultado = False
    mdns_anunciou = False
    which_mdns = which or shutil.which
    if adb_runner is not None or which_mdns("adb"):
        mdns_consultado = True
        porta_mdns = descobrir_mdns(
            adb_runner or _adb_padrao, ip, "connect")
        if porta_mdns:
            mdns_anunciou = True
            if porta_mdns not in portas:
                portas.insert(0, porta_mdns)
    abertas = []
    for porta in portas:
        try:
            if conector(ip, porta):
                abertas.append(porta)
        except Exception:
            pass
    if not abertas:
        if mdns_consultado and not mdns_anunciou:
            detalhe = (
                "ele responde no IP nomeado, mas o "
                "mDNS não anunciou a depuração sem "
                "fio dele (_adb-tls-connect) pra este "
                "PC. Não inventei porta nem varri no "
                "escuro. Próximo passo: no tablet, "
                "desliga e liga a Depuração sem fio "
                "(mesmo Wi-Fi da casa) e pede de "
                "novo; ou abre Parear dispositivo "
                "com código e diz “pareia meu tablet "
                "Samsung” na Conversa do PC. Se não "
                "usa depuração, deixa desligada.")
        elif not mdns_consultado:
            detalhe = (
                "nenhuma porta ADB anunciada "
                "respondeu e este PC não tem o adb "
                "pra consultar o anúncio mDNS da "
                "depuração. Próximo passo: instalar "
                "as ferramentas do Android neste PC "
                "ou me pedir ajuda; se não usa "
                "depuração sem fio, deixa desligada "
                "no tablet.")
        else:
            detalhe = (
                "a porta anunciada da depuração não "
                "respondeu. Confere se a Depuração "
                "sem fio continua ligada no tablet, "
                "no Wi-Fi da casa, e pede de novo; "
                "se não usa, deixa desligada.")
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA em "
            "desbloquear — achei %s, mas %s Não "
            "chutei senha/PIN, não apaguei dado e "
            "não travei ele. Brecha: nenhuma vista; "
            "a tela continua protegida."
            % (_rotulo(tablet), detalhe),
            registrar=registrar,
            detalhes={"candidatos": len(achados),
                      "adb_aberto": False,
                      "mdns_consultado": mdns_consultado,
                      "mdns_anunciou": mdns_anunciou})
    porta = abertas[0]
    which = which or shutil.which
    if adb_runner is None and not which("adb"):
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA em "
            "desbloquear — achei %s com ADB de rede "
            "respondendo, mas este PC não tem o adb "
            "pra confirmar autorização. Não chutei "
            "senha e não mexi em dado nenhum. "
            "Brecha pra fechar: se o senhor não usa "
            "depuração sem fio, desliga ela no "
            "tablet; se usa, autoriza só este PC."
            % _rotulo(tablet),
            registrar=registrar,
            detalhes={"adb_aberto": True,
                      "autorizado": None})
    runner = adb_runner or _adb_padrao
    alvo = "%s:%d" % (ip, porta)
    _rodar_adb(runner, ["adb", "connect", alvo])
    _codigo, estado_saida = _rodar_adb(
        runner, ["adb", "-s", alvo, "get-state"])
    estado = estado_saida.strip().lower()
    if "unauthorized" in estado:
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA em "
            "desbloquear — %s respondeu no ADB, mas "
            "pediu autorização e eu parei aí. Não "
            "chutei senha/PIN, não apaguei dado e "
            "não travei ele. Brecha: a depuração "
            "sem fio tá ligada; recusa autorização "
            "que o senhor não pediu e desliga a "
            "depuração se não usa. Pra eu conferir, "
            "autoriza só este PC na tela do tablet."
            % _rotulo(tablet),
            registrar=registrar,
            detalhes={"adb_aberto": True,
                      "autorizado": False})
    if estado != "device":
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA em "
            "desbloquear — %s tem ADB respondendo, "
            "mas não confirmou acesso autorizado. "
            "Parei sem chutar senha, sem apagar "
            "dado e sem travar ele. Brecha pra "
            "fechar: depuração sem fio ligada sem "
            "uso — desliga no tablet, ou autoriza "
            "só este PC se quiser o teste completo."
            % _rotulo(tablet),
            registrar=registrar,
            detalhes={"adb_aberto": True,
                      "autorizado": False})
    # Autorizado pelo Senhor: so leitura do estado
    # da tela. Nada de arquivo, foto, conversa,
    # pacote ou conteudo do aparelho.
    _c, power = _rodar_adb(
        runner, ["adb", "-s", alvo, "shell",
                 "dumpsys", "power"])
    _c, policy = _rodar_adb(
        runner, ["adb", "-s", alvo, "shell",
                 "dumpsys", "window", "policy"])
    tela = _estado_tela(power, policy)
    if tela == "liberada":
        return _resultado(
            "sucesso",
            "Relatório do tablet, Senhor: SUCESSO "
            "no acesso autorizado — %s já estava "
            "com a tela liberada e o ADB deste PC "
            "autorizado. Não chutei senha, não "
            "apaguei dado e não li arquivo, foto "
            "nem conversa. Brecha: tela aberta + "
            "depuração sem fio ligada. Conserto: "
            "bloqueia a tela quando largar o "
            "tablet e desliga a depuração se não "
            "usa." % _rotulo(tablet),
            registrar=registrar,
            detalhes={"adb_aberto": True,
                      "autorizado": True,
                      "tela": tela})
    if tela == "bloqueada":
        return _resultado(
            "falha",
            "Relatório do tablet, Senhor: FALHA em "
            "desbloquear, e isso é bom — %s aceitou "
            "só a leitura autorizada deste PC, mas "
            "a tela continuou bloqueada. Não chutei "
            "senha/PIN, não apaguei dado e não "
            "travei ele. ADB autorizado não pula "
            "PIN, Senhor. Brecha: nenhuma pra "
            "desbloquear; só manter a depuração sem "
            "fio desligada quando não usar."
            % _rotulo(tablet),
            registrar=registrar,
            detalhes={"adb_aberto": True,
                      "autorizado": True,
                      "tela": tela})
    return _resultado(
        "falha",
        "Relatório do tablet, Senhor: FALHA em "
        "provar o desbloqueio — %s aceitou a "
        "leitura autorizada deste PC, mas não "
        "confirmou se a tela tá bloqueada. Não "
        "chutei senha/PIN, não apaguei dado e não "
        "li conteúdo nenhum. Brecha: depuração sem "
        "fio ligada; desliga quando não usar."
        % _rotulo(tablet),
        registrar=registrar,
        detalhes={"adb_aberto": True,
                  "autorizado": True, "tela": tela})


# ---------- pareamento local (v7.12.6) ----------
def _validar_endereco(endereco):
    """(ip, porta) ou (None, None). So IPv4 local."""
    m = re.fullmatch(
        r"\s*(\d{1,3}(?:\.\d{1,3}){3})\s*:\s*(\d{1,5})\s*",
        str(endereco or ""))
    if not m:
        return None, None
    ip, porta = m.group(1), int(m.group(2))
    if not _ip_local(ip) or not (1 <= porta <= 65535):
        return None, None
    return ip, porta


def _tablet_certo(leitura):
    """(tablet, erro_texto). So certeza alta, um so."""
    aparelhos = (leitura or {}).get("aparelhos") or []
    achados = candidatos(aparelhos)
    altas = [a for a in achados
             if a["certeza_tablet"] == "alta"]
    if len(altas) == 1:
        return altas[0], None
    if not achados:
        return None, (
            "não achei seu tablet Samsung anunciado "
            "na rede agora. Liga o Wi-Fi dele na "
            "rede da casa e pede de novo; não "
            "pareei nada.")
    lista = "; ".join(_rotulo(a) for a in achados[:4])
    return None, (
        "não identifiquei com certeza qual é o "
        "seu tablet Samsung. Candidatos: %s. Não "
        "pareei nenhum — me diz qual é ele, ou "
        "nomeia com “esse aparelho é meu, chama "
        "tablet Samsung”." % lista)


def endereco_pareamento_sugerido(leitura=None,
                                 executor=None,
                                 descoberta=None,
                                 pasta=None,
                                 adb_runner=None,
                                 which=None):
    """Endereco de pareamento anunciado, se certo.

    So pre-preenche o dialogo local quando o tablet
    nomeado anuncia o servico de pareamento. Sem
    certeza, devolve "" e o Senhor digita o que a
    tela do tablet mostra. Nunca inventa porta.
    """
    if leitura is None:
        try:
            import defesa_rede as _dr
            leitura = _dr.ler_agora(
                executor=executor,
                descoberta=descoberta, pasta=pasta)
        except Exception:
            return ""
    tablet, erro = _tablet_certo(leitura)
    if erro or not tablet:
        return ""
    # v7.12.8: anuncio mDNS de pareamento do IP
    # nomeado pre-preenche; outro aparelho, nunca.
    which = which or shutil.which
    if adb_runner is not None or which("adb"):
        porta_mdns = descobrir_mdns(
            adb_runner or _adb_padrao,
            tablet.get("ip"), "pairing")
        if porta_mdns:
            return "%s:%d" % (tablet.get("ip"),
                              porta_mdns)
    for servico in tablet.get("servicos") or []:
        if not isinstance(servico, dict):
            continue
        nome = _sem_acento(
            servico.get("nome") or
            servico.get("tipo") or "")
        if "pairing" not in nome and \
                "pareamento" not in nome:
            continue
        try:
            porta = int(servico.get("porta") or
                        servico.get("port") or 0)
        except Exception:
            porta = 0
        if 1 <= porta <= 65535:
            return "%s:%d" % (tablet.get("ip"), porta)
    return ""


def _porta_conexao_anunciada(tablet):
    for servico in tablet.get("servicos") or []:
        if not isinstance(servico, dict):
            continue
        nome = _sem_acento(
            servico.get("nome") or
            servico.get("tipo") or "")
        if "adb" not in nome:
            continue
        if "pairing" in nome or "pareamento" in nome:
            continue
        try:
            porta = int(servico.get("porta") or
                        servico.get("port") or 0)
        except Exception:
            porta = 0
        if 1 <= porta <= 65535:
            return porta
    return None


def _porta_conexao_mdns(runner, ip):
    """Porta de conexao anunciada via adb mdns."""
    return descobrir_mdns(runner, ip, "connect")


def _falha_pareamento(motivo, registrar=None,
                      detalhes=None):
    return _resultado(
        "falha",
        "Pareamento do tablet, Senhor: FALHA — "
        + motivo,
        registrar=registrar, detalhes=detalhes)


def parear(endereco, codigo, leitura=None,
           executor=None, descoberta=None, pasta=None,
           conector=None, adb_runner=None, which=None,
           registrar=None):
    """Pareia SO o tablet nomeado, codigo efemero.

    O codigo entra uma vez, vai so pelo stdin do
    `adb pair`, e nunca aparece em texto, Diario,
    log ou arquivo. Codigo errado/expirado queima:
    repetir exige codigo novo na tela do tablet.
    Depois de parear, conecta e roda o teste ja
    existente (sem senha/PIN/forca bruta).
    """
    codigo = str(codigo or "").strip()
    if not re.fullmatch(r"\d{6}", codigo):
        return _falha_pareamento(
            "o código tem que ter 6 dígitos, do "
            "jeito que a tela do tablet mostra. "
            "Não tentei nada; gera um código novo "
            "lá e pede de novo aqui no PC.",
            registrar=registrar)
    ip, porta = _validar_endereco(endereco)
    if not ip:
        return _falha_pareamento(
            "esse endereço não parece o da tela de "
            "pareamento do tablet (IP:porta da rede "
            "da casa). Não tentei nada; confere o "
            "endereço no tablet, gera código novo "
            "e pede de novo aqui no PC.",
            registrar=registrar)
    if leitura is None:
        try:
            import defesa_rede as _dr
            leitura = _dr.ler_agora(
                executor=executor,
                descoberta=descoberta, pasta=pasta)
        except Exception:
            return _falha_pareamento(
                "tropecei lendo a rede e não pareei "
                "nada. Tenta de novo daqui a pouco, "
                "com código novo na tela do tablet.",
                registrar=registrar)
    tablet, erro = _tablet_certo(leitura)
    if erro:
        return _falha_pareamento(
            erro, registrar=registrar)
    if str(tablet.get("ip") or "") != ip:
        return _falha_pareamento(
            "esse endereço não é o do seu tablet "
            "Samsung nomeado (%s). Não pareio outro "
            "aparelho, Senhor. Confere a tela de "
            "pareamento do tablet, gera código "
            "novo e pede de novo aqui no PC."
            % _rotulo(tablet),
            registrar=registrar)
    which = which or shutil.which
    if adb_runner is None and not which("adb"):
        return _falha_pareamento(
            "este PC não tem o adb pra parear. Não "
            "tentei nada e o código não foi "
            "guardado. Instala as ferramentas do "
            "Android neste PC ou me pede ajuda pra "
            "isso; depois gera código novo no "
            "tablet.",
            registrar=registrar,
            detalhes={"adb_ausente": True})
    runner = adb_runner or _adb_padrao
    alvo = "%s:%d" % (ip, porta)
    # Codigo SO pelo stdin, uma vez. A saida e
    # limpa do codigo antes de qualquer uso.
    codigo_saida, saida = _rodar_adb(
        runner, ["adb", "pair", alvo],
        stdin=codigo + "\n")
    saida_limpa = str(saida or "").replace(
        codigo, "[oculto]")
    baixo = saida_limpa.lower()
    pareou = "successfully paired" in baixo or \
        "paired to" in baixo
    if not pareou:
        if "connection refused" in baixo or \
                "failed to connect" in baixo or \
                "cannot connect" in baixo or \
                "no route" in baixo or \
                "timed out" in baixo:
            motivo = (
                "o tablet não respondeu nesse "
                "endereço. Confere se a depuração "
                "sem fio tá ligada, se ele tá no "
                "Wi-Fi da casa e se o endereço é o "
                "da tela de pareamento — a porta "
                "muda. Gera código novo lá e pede "
                "de novo aqui no PC. Nada foi "
                "pareado.")
        elif "failed" in baixo or \
                "error" in baixo or \
                "protocol fault" in baixo or \
                codigo_saida != 0:
            motivo = (
                "o tablet recusou o pareamento — "
                "código errado ou expirado é o mais "
                "comum. Esse código queimou, Senhor: "
                "gera um novo na tela do tablet e "
                "pede de novo aqui no PC. Nada foi "
                "pareado e nada foi guardado.")
        else:
            motivo = (
                "o pareamento não confirmou. Esse "
                "código queimou: gera um novo na "
                "tela do tablet e pede de novo aqui "
                "no PC. Nada foi guardado.")
        return _falha_pareamento(
            motivo, registrar=registrar,
            detalhes={"pareado": False})
    # Pareou. Conecta na porta anunciada e roda o
    # teste existente, que confessa PIN/brecha.
    porta_conexao = _porta_conexao_anunciada(tablet) \
        or _porta_conexao_mdns(runner, ip)
    if not porta_conexao:
        return _resultado(
            "falha",
            "Pareamento do tablet, Senhor: pareou "
            "com %s, mas não achei a porta de "
            "conexão anunciada pra conferir agora. "
            "Não chutei senha e não li conteúdo. "
            "Deixa a depuração sem fio ligada e "
            "pede “testa meu tablet Samsung pela "
            "rede”; se não for usar, desliga a "
            "depuração no tablet." % _rotulo(tablet),
            registrar=registrar,
            detalhes={"pareado": True,
                      "conectado": False})
    leitura2 = dict(leitura or {})
    aparelhos2 = []
    for ap in leitura2.get("aparelhos") or []:
        copia = dict(ap) if isinstance(ap, dict) \
            else ap
        if isinstance(copia, dict) and \
                str(copia.get("ip") or "") == ip:
            servicos = list(
                copia.get("servicos") or [])
            servicos.append({
                "nome": "adb connect",
                "porta": porta_conexao})
            copia["servicos"] = servicos
        aparelhos2.append(copia)
    leitura2["aparelhos"] = aparelhos2
    resultado = executar(
        leitura=leitura2, conector=conector,
        adb_runner=runner, which=which,
        registrar=None)
    texto = (
        "Pareamento do tablet, Senhor: pareou "
        "com %s e conectei pra conferir. %s "
        "Quando não for usar, desliga a "
        "depuração sem fio no tablet."
        % (_rotulo(tablet),
           resultado.get("texto") or ""))
    detalhes = dict(resultado.get("detalhes") or {})
    detalhes["pareado"] = True
    return _resultado(
        resultado.get("estado") or "falha", texto,
        registrar=registrar, detalhes=detalhes)
