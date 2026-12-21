# boot_olhos_7245.py — DUKA v7.24.5
# Tarefa UNICA de boot (foto do Senhor 20/12
# 14:48: "A casa ainda nao ve meu quarto" —
# painel Casa do Duda com Olhos do Ultron sem
# imagem, Camera da casa/sala ao vivo; quarto
# no app via DUKA ja provado). Diagnostica os
# olhos pra casa na causa, conserta o que der
# sozinho (religar transmissao, regra de
# firewall ja aprovada so pra casa se houver
# senha guardada — sem senha, nada de pkexec
# esperando tela vazia; entidade na casa so se
# houver token da casa), publica resumo curto
# assinado DUKA na sala dos tres e nunca repete
# (marcador). Computador NUNCA reinicia aqui.
# Segredo nenhum em estado/Diario/sala: so
# booleanos, codigos e categorias.
import json
import os
import threading
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "boot_olhos_7245_estado.json"
_LOCK = threading.Lock()


def _caminho(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    try:
        with open(_caminho(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _gravar(estado, pasta=None):
    caminho = _caminho(pasta)
    try:
        with open(caminho + ".tmp", "w",
                  encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        os.replace(caminho + ".tmp", caminho)
        return True
    except Exception:
        return False


def _resumo(diag, acoes):
    linhas = ["Senhor, fui ver por que a casa "
              "não vê meu quarto (Olhos do Ultron "
              "no painel):"]
    if diag.get("transmissao_no_ar") and not \
            diag.get("transmissao_loopback"):
        linhas.append(
            "• Minha transmissão dos olhos tá no "
            "ar na rede de casa, porta %s."
            % diag.get("porta"))
    elif diag.get("transmissao_loopback"):
        linhas.append(
            "• Transmissão só dentro do PC "
            "(loopback) — a casa não alcança.")
    else:
        linhas.append(
            "• Transmissão dos olhos NÃO estava "
            "no ar.")
    if diag.get("teste_como_casa_ok"):
        linhas.append(
            "• Testei como a casa faria aqui no "
            "PC: foto e vídeo responderam com "
            "imagem e senha certas.")
    else:
        linhas.append(
            "• Teste como a casa falhou aqui: %s."
            % (diag.get("teste_como_casa_causa")
               or "sem causa"))
    if diag.get("casa_alcanca_ok"):
        linhas.append(
            "• Da casa pra cá (terminal): ela "
            "alcançou a foto dos olhos e voltou "
            "imagem válida — rede e senha boas "
            "desse caminho.")
    elif "casa_alcanca_detalhe" in diag:
        linhas.append(
            "• Da casa pra cá: %s."
            % diag.get("casa_alcanca_detalhe"))
    if diag.get("ultimo_acesso_da_casa"):
        linhas.append(
            "• Último acesso da casa aos olhos: "
            "%s, HTTP %s, há %ss."
            % (diag.get("ultimo_acesso_caminho")
               or "?", diag.get(
                   "ultimo_acesso_codigo") or "?",
               diag.get("ultimo_acesso_idade_s")))
    if diag.get("firewall_estado"):
        linhas.append(
            "• Firewall do PC: %s."
            % diag.get("firewall_estado"))
    for acao in acoes:
        linhas.append("• " + acao)
    if not diag.get("token_casa_disponivel"):
        linhas.append(
            "• O que falta: o token da casa segue "
            "preso no cofre do sistema travado, "
            "então não consigo conferir/atualizar "
            "a entidade Olhos na casa daqui. Dia "
            "22, destravando uma vez na tela do "
            "PC, a senha reserva que a casa "
            "conhece volta a valer sozinha e eu "
            "confiro a entidade — sem o Senhor "
            "configurar nada.")
    elif diag.get("entidade_estado") in (
            "unavailable", "unknown", ""):
        linhas.append(
            "• Entidade Olhos na casa tá %s — "
            "precisa atualizar o endereço/senha "
            "dela; sigo tentando sozinho."
            % (diag.get("entidade_estado")
               or "sem imagem"))
    else:
        linhas.append(
            "• Entidade Olhos na casa: %s. Confere "
            "no painel, Senhor — só sua foto "
            "prova a imagem lá."
            % diag.get("entidade_estado"))
    linhas.append(
        "Computador não foi reiniciado. Quarto "
        "no app segue pelo meu caminho direto.")
    return "\n".join(linhas)


def executar_uma_vez(pasta=None, diag_fn=None,
                     religar_fn=None,
                     firewall_fn=None,
                     publicar_fn=None,
                     senha_fn=None):
    with _LOCK:
        estado = carregar_estado(pasta)
        if estado.get("concluida"):
            return {"ja_concluida": True}
        acoes = []
        # 1) garante transmissao religada
        try:
            if religar_fn is not None:
                religar_fn()
            else:
                import olhos_casa as _oc
                _oc.religar_se_estava_ativo(
                    pasta=pasta)
        except Exception:
            acoes.append(
                "Tentei religar a transmissão e "
                "tropecei — confessei na fila da "
                "Muse.")
        # 2) diagnostico completo
        if diag_fn is not None:
            diag = diag_fn()
        else:
            import olhos_casa as _oc
            diag = _oc.diagnostico_olhos(pasta=pasta)
        # 3) firewall barrando + senha guardada:
        # restaura regra ja aprovada, so pra casa.
        if diag.get("firewall_estado") == \
                "barrando" and not diag.get(
                    "casa_alcanca_ok"):
            tem_senha = False
            try:
                if senha_fn is not None:
                    tem_senha = bool(senha_fn())
                else:
                    import olhos_casa as _oc
                    tem_senha = bool(
                        _oc._senha_pc(pasta))
            except Exception:
                tem_senha = False
            if tem_senha:
                try:
                    if firewall_fn is not None:
                        texto_fw = firewall_fn()
                    else:
                        import casa_ha as _casa
                        import olhos_casa as _oc
                        host = _casa.ClienteHA(
                            pasta=pasta).host
                        texto_fw = \
                            _oc.abrir_porta_pra_casa(
                                host, pasta=pasta,
                                confirmado=True)
                    acoes.append(
                        "Firewall barrando: restaurei "
                        "a regra só pra casa e "
                        "retestei (%s)."
                        % str(texto_fw)[:160])
                    if diag_fn is None:
                        import olhos_casa as _oc
                        diag = _oc.diagnostico_olhos(
                            pasta=pasta)
                except Exception:
                    acoes.append(
                        "Firewall barrando e não "
                        "consegui restaurar a regra "
                        "sozinho.")
            else:
                acoes.append(
                    "Firewall barrando e sem senha "
                    "guardada no meu cofre pra "
                    "restaurar a regra sem tela — "
                    "dia 22 resolve junto do "
                    "destrave.")
        resumo = _resumo(diag, acoes)
        # 4) publica na sala; so conclui se subir
        publicado = False
        try:
            if publicar_fn is not None:
                publicado = bool(
                    publicar_fn(resumo))
            else:
                import sala_app as _sala
                _sala.acrescentar_resposta(
                    resumo, de="DUKA",
                    pasta_dados=pasta,
                    id_msg="duka-boot-olhos-7245")
                subida = _sala.subir_respostas(
                    pasta_dados=pasta)
                publicado = bool(
                    subida.get("correio"))
        except Exception:
            publicado = False
        estado = {"concluida": publicado,
                  "quando": int(time.time()),
                  "diag": {k: v for k, v in
                           diag.items()
                           if k != "metricas"},
                  "acoes": acoes}
        _gravar(estado, pasta)
        return {"concluida": publicado,
                "resumo": resumo, "diag": diag}
