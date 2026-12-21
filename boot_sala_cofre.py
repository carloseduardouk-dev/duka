# boot_sala_cofre.py — DUKA v7.24.4
# Tarefa UNICA de boot (ordem do Senhor 20/12
# 14:13-14:15): testar/resolver a camera da sala
# sozinho, reiniciar o que precisar EXCETO o
# computador (unico proibido desligar/reiniciar;
# DUKA, Home Assistant/casa e servicos podem, tudo
# automatico pra voltar), depois testes/provas/
# recuperacao e resumo curto assinado DUKA na sala
# dos tres. Marcador local com fases pra nunca
# repetir em loop: inicio -> (reinicio meu 1x) ->
# pos_reinicio -> concluida. Se eu nao voltar do
# reinicio, o aviso "vou reiniciar" ja ficou na
# sala e a fase gravada mostra onde parei — bug
# confessado, nunca silencio fingindo sucesso.
# Prova do Senhor 20/12 14:21 (foto do painel
# Casa do Duda): "Na casa eu vejo a sala mas o
# duka nao" — Camera da casa AO VIVO na sala
# (imagem 14:08), Olhos do Ultron sem imagem no
# painel, TV Quarto desligada, Samsung sala e
# Roku sala indisponiveis. A camera FUNCIONA na
# casa; falta o DUKA pegar a imagem por caminho
# legitimo (token no cofre dele apos destravar,
# entidade camera via HA; motionEye aberto ja
# tentado) e servir no app. Resumo confessa isso
# e as TVs, sem inventar causa. Casa reiniciou:
# prova Camera da casa voltando + Olhos depois.
# Frase de 12 palavras NAO nasce de longe: so na
# tela do PC com o Senhor (dia 22) — aqui so
# confesso pendente. Segredo nenhum em estado/
# Diario/sala: so booleanos e categorias.
# Sem Qt: o entalho chama em thread e injeta o
# reinicio dele; testes injetam fakes.
import json
import os
import re
import threading
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "boot_sala_7244_estado.json"
VERSAO_TAREFA = "v7.24.4"
_LOCK = threading.Lock()

_CATEGORIAS = {
    "sem_senha_no_cofre_dele": (
        "minha cópia da senha do PC não estava no "
        "meu cofre (só no cofre do sistema, "
        "travado), então não tive com o que "
        "destravar por dentro — sem chutar senha"),
    "daemon_recusou": (
        "o cofre do sistema recusou a senha que eu "
        "guardo (pode ter mudado)"),
    "daemon_ausente": (
        "não achei o programa do cofre do sistema "
        "neste PC"),
    "daemon_sem_resposta": (
        "o cofre do sistema não respondeu ao "
        "destrave"),
    "daemon_aceitou_mas_colecao_travada": (
        "o cofre do sistema aceitou a senha mas a "
        "coleção seguiu travada"),
    "keyring_sem_resposta": (
        "o cofre do sistema não respondeu"),
    "diagnostico_sem_resposta": (
        "o diagnóstico do cofre não respondeu a "
        "tempo"),
    "erro_interno": "tropecei no diagnóstico do cofre",
    "cooldown": "destrave em espera curta",
    "nao_precisou": "cofre já estava destravado",
    "destravou_daemon": "destravei por dentro",
    "destravou_unlock": "destravei por dentro",
}


def _caminho_estado(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta=None):
    try:
        with open(_caminho_estado(pasta),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _gravar_estado(estado, pasta=None):
    caminho = _caminho_estado(pasta)
    tmp = caminho + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


# ------------------------- dependencias reais --
def _diag_real(pasta):
    import senha_cofre as _sc
    return _sc.diagnosticar_e_destravar(
        pasta, forcar=True)


def _snapshot_real(nome, pasta):
    import cameras_app as _cam
    _cam.limpar_cache()
    jpeg, motivo, _cache = _cam.snapshot(
        nome, pasta=pasta)
    return bool(jpeg), str(motivo or "")


def _autodiagnostico_real(pasta):
    import autodiagnostico as _ad
    relatorio = _ad.executar(senhor=True)
    sem_resposta = relatorio.count(
        "não respondeu a tempo") + relatorio.count(
            "não respondeu em")
    return {"rodou": True,
            "areas_sem_resposta": sem_resposta}


def _autoavaliacao_real(pasta):
    import autoavaliacao as _av
    resultado = _av.avaliar(pasta=pasta, prazo_s=30)
    return {"nota": resultado.get("nota"),
            "total": resultado.get("total"),
            "parcial": bool(resultado.get("parcial")),
            "falhas": len(resultado.get("falhas")
                          or [])}


def _fala_real(pasta):
    import fala_app as _fa
    try:
        wav, _info = _fa.gerar_wav(
            "Tô aqui, Senhor.", pasta=pasta)
        return bool(wav) and wav[:4] == b"RIFF", ""
    except Exception as exc:
        return False, str(
            getattr(exc, "mensagem", "")
            or type(exc).__name__)[:120]


def _publicar_real(texto, pasta, id_msg):
    import sala_app as _sala
    _sala.acrescentar_resposta(
        texto, de="DUKA", pasta_dados=pasta,
        id_msg=id_msg)
    # id repetido = ja gravado antes (volta de
    # reinicio nao duplica); subir de novo garante
    # que uma subida que falhou nao vire "publicado".
    subida = _sala.subir_respostas(pasta_dados=pasta)
    return bool(subida.get("correio"))


def _reiniciar_ha_real(pasta):
    import casa_ha as _ha
    # confirmado=True: a ordem do Senhor 20/12
    # 14:13-14:15 ("reiniciar o que precisar exceto
    # o computador") e o sim desta tarefa unica.
    ok, texto = _ha.reiniciar_home_assistant(
        pasta=pasta, confirmado=True,
        espera_volta_s=150.0)
    return bool(ok), str(texto or "")[:200]


def _casa_painel_real(pasta):
    """Estado do painel da casa sem segredo:
    Camera da casa (entidade sala), Olhos do
    Ultron (transmissao pro painel, separada do
    snapshot do quarto) e TVs indisponiveis/
    desligadas. Sem token: confessa que nao le,
    nunca inventa estado."""
    painel = {"camera_casa_estado": "",
              "camera_casa_erro": "",
              "olhos_transmissao_no_ar": False,
              "olhos_config_ativo": False,
              "tvs_fora": []}
    try:
        import olhos_casa as _oc
        ip, _porta = _oc.endereco_transmissao()
        painel["olhos_transmissao_no_ar"] = bool(
            ip) and not str(ip).startswith("127.")
        painel["olhos_config_ativo"] = bool(
            _oc.carregar_config(pasta).get("ativo"))
    except Exception:
        pass
    try:
        import cameras_comodos as _cc
        cameras, erro = _cc.descobrir_cameras(
            pasta=pasta)
        sala = next((c for c in cameras
                     if c.get("comodo") == "sala"
                     and not c.get("olhos")), None)
        if sala is not None:
            painel["camera_casa_estado"] = str(
                sala.get("estado") or "")
        painel["camera_casa_erro"] = str(erro or "")
    except Exception as exc:
        painel["camera_casa_erro"] = type(exc).__name__
    try:
        import casa_ha as _ha
        cliente = _ha.ClienteHA(pasta=pasta)
        if cliente.token:
            ok, estados = cliente.estados()
            if ok:
                for ent in estados or []:
                    eid = str(ent.get("entity_id")
                              or "")
                    estado = str(ent.get("state")
                                 or "")
                    nome = str((ent.get("attributes")
                                or {}).get(
                                    "friendly_name")
                               or eid)
                    if eid.startswith(
                            "media_player.") and \
                            estado in ("unavailable",
                                       "off") and \
                            any(m in (eid + nome).lower()
                                for m in ("tv", "samsung",
                                          "roku")):
                        painel["tvs_fora"].append(
                            "%s (%s)" % (nome, estado))
                painel["tvs_fora"] = \
                    painel["tvs_fora"][:6]
    except Exception:
        pass
    return painel


def _tem_token_real(pasta):
    import senha_cofre as _sc
    return bool(_sc.obter_token_ha(
        pasta, finalidade="boot sala v7.24.4"))


def _frase_real(pasta):
    import cofre_ritual as _cr
    return bool(_cr.tem_frase_recuperacao(pasta))


_DEPS_REAIS = {
    "diagnosticar": _diag_real,
    "snapshot": _snapshot_real,
    "autodiagnostico": _autodiagnostico_real,
    "autoavaliacao": _autoavaliacao_real,
    "fala": _fala_real,
    "publicar": _publicar_real,
    "reiniciar_ha": _reiniciar_ha_real,
    "tem_token": _tem_token_real,
    "frase_recuperacao": _frase_real,
    "casa_painel": _casa_painel_real,
}


def _sim_nao(valor):
    return "sim" if valor else "não"


def montar_resumo(resultado):
    """Resumo curto assinado (de=DUKA na sala).
    So resultado/categoria, nunca segredo."""
    diag = resultado.get("diag") or {}
    linhas = ["Senhor, tarefa da sala %s pronta "
              "— resumo honesto:" % VERSAO_TAREFA]
    if resultado.get("sala_ok"):
        linhas.append(
            "- Câmera da sala: SIM, imagem atual "
            "conferida por dentro.")
    else:
        motivo = _CATEGORIAS.get(
            str(diag.get("destrave_categoria") or ""),
            str(resultado.get("sala_motivo")
                or "sem imagem agora"))[:220]
        linhas.append(
            "- Câmera da sala: NÃO ainda — %s."
            % motivo)
    linhas.append(
        "- Quarto/olhos: %s; voz do PC: %s; "
        "sala dos três respondendo: sim (este "
        "resumo)."
        % (_sim_nao(resultado.get("quarto_ok")),
           _sim_nao(resultado.get("voz_ok"))))
    painel = resultado.get("casa_painel") or {}
    if painel.get("camera_casa_estado"):
        linhas.append(
            "- Painel da casa: Câmera da casa "
            "estado '%s' na entidade da sala — a "
            "câmera funciona na casa; meu caminho "
            "legítimo é essa entidade com o token "
            "no meu cofre."
            % painel["camera_casa_estado"])
    else:
        linhas.append(
            "- Painel da casa: na tua foto 14:21 a "
            "Câmera da casa estava AO VIVO na sala "
            "(imagem 14:08) — a câmera funciona na "
            "casa, Senhor; eu é que não pego a "
            "imagem sem o token no meu cofre "
            "(motionEye aberto na LAN já tentei, "
            "não entrega).")
    linhas.append(
        "- Olhos do Ultron no painel: transmissão "
        "%s (config ativo %s) — separado do "
        "snapshot do quarto acima; na tua foto "
        "estava sem imagem."
        % ("no ar" if painel.get(
                "olhos_transmissao_no_ar")
           else "FORA do ar",
           _sim_nao(painel.get(
               "olhos_config_ativo"))))
    if painel.get("tvs_fora"):
        linhas.append(
            "- TVs fora agora: %s — confesso o "
            "estado, não invento a causa."
            % "; ".join(painel["tvs_fora"]))
    else:
        linhas.append(
            "- TVs: não consigo ler sem token; na "
            "tua foto Samsung sala e Roku sala "
            "indisponíveis e TV Quarto desligada "
            "— confesso, não invento a causa.")
    if resultado.get("reiniciou_ha"):
        antes = resultado.get(
            "casa_painel_antes_ha") or {}
        linhas.append(
            "- Casa antes/depois do reinício "
            "rápido: Câmera da casa '%s' -> '%s'; "
            "Olhos no painel %s -> %s."
            % (antes.get("camera_casa_estado")
               or "sem leitura",
               painel.get("camera_casa_estado")
               or "sem leitura",
               "no ar" if antes.get(
                   "olhos_transmissao_no_ar")
               else "fora",
               "no ar" if painel.get(
                   "olhos_transmissao_no_ar")
               else "fora"))
    if diag:
        linhas.append(
            "- Cofre (sem valor nenhum): arquivo "
            "da senha existe %s e decifra %s; "
            "token da casa no meu cofre %s; senha "
            "do PC no meu cofre %s; cofre do "
            "sistema presente %s, travado antes "
            "%s, depois %s; migrei token %s, "
            "senha %s."
            % (_sim_nao(diag.get(
                    "arquivo_senha_existe")),
               _sim_nao(diag.get(
                    "arquivo_senha_decifra")),
               _sim_nao(diag.get(
                    "token_casa_cofre_duka")),
               _sim_nao(diag.get(
                    "senha_pc_cofre_duka")),
               _sim_nao(diag.get(
                    "keyring_presente")),
               _sim_nao(diag.get(
                    "keyring_travado_antes")),
               _sim_nao(diag.get(
                    "keyring_travado_depois")),
               _sim_nao(diag.get(
                    "migrou_token_casa")),
               _sim_nao(diag.get(
                    "migrou_senha_pc"))))
    reinicios = []
    if resultado.get("reiniciou_ha"):
        reinicios.append(
            "reinício rápido do Home Assistant "
            "(%s)" % ("voltou" if resultado.get(
                "ha_voltou") else
                "NÃO confirmei a volta — bug, "
                "confere a casa"))
    if resultado.get("reiniciou_duka"):
        reinicios.append(
            "me reiniciei 1x e voltei (este "
            "resumo é a prova)")
    linhas.append(
        "- Reinícios: %s. O computador eu NÃO "
        "reiniciei nem desliguei."
        % ("; ".join(reinicios) if reinicios
           else "nenhum precisou"))
    auto = resultado.get("autodiagnostico") or {}
    if auto.get("rodou"):
        linhas.append(
            "- Autodiagnóstico: rodei as áreas; "
            "%d sem resposta a tempo."
            % int(auto.get("areas_sem_resposta")
                  or 0))
    aval = resultado.get("autoavaliacao") or {}
    if aval.get("nota") is not None:
        linhas.append(
            "- Autoavaliação (bateria local, não "
            "a Prova Real inteira): nota %s de %s%s."
            % (aval.get("nota"), aval.get("total"),
               ", parcial (prazo estourou)"
               if aval.get("parcial") else ""))
    else:
        linhas.append(
            "- Autoavaliação: não consegui rodar "
            "inteira agora — sem nota inventada.")
    if resultado.get("frase_recuperacao"):
        linhas.append(
            "- Frase de 12 palavras: já ativa no "
            "papel fora do PC.")
    else:
        linhas.append(
            "- Frase de 12 palavras: PENDENTE — "
            "só nasce na tela do PC contigo dia "
            "22, não criei de longe.")
    if not resultado.get("sala_ok"):
        linhas.append(
            "- Dia 22, um passo só: desbloqueia o "
            "cofre do sistema na tela do PC uma "
            "vez (ou salva a senha em "
            "Configurações → Senha) que eu migro "
            "token da casa + senha pro meu cofre "
            "sozinho e a sala volta sem desbloquear "
            "nunca mais.")
    return "\n".join(linhas)


def _provas(deps, pasta, resultado):
    """Provas internas sem segredo. Atualiza e
    devolve resultado."""
    try:
        ok, motivo = deps["snapshot"]("quarto", pasta)
    except Exception as exc:
        ok, motivo = False, type(exc).__name__
    resultado["quarto_ok"] = bool(ok)
    resultado["olhos_ok"] = bool(ok)
    try:
        ok, motivo = deps["snapshot"]("sala", pasta)
    except Exception as exc:
        ok, motivo = False, type(exc).__name__
    resultado["sala_ok"] = bool(ok)
    resultado["sala_motivo"] = str(motivo or "")[:160]
    try:
        ok, _motivo = deps["fala"](pasta)
    except Exception:
        ok = False
    resultado["voz_ok"] = bool(ok)
    try:
        painel = deps["casa_painel"](pasta) or {}
    except Exception:
        painel = {}
    resultado["casa_painel"] = {
        k: v for k, v in painel.items()
        if isinstance(v, (bool, str, list))}
    return resultado


def executar_uma_vez(pasta=None, deps=None,
                     reiniciar_eu_fn=None,
                     agora=None):
    """Roda a tarefa unica da fase atual.
    Devolve dict de estado (sem segredo). Se
    precisar me reiniciar, grava a fase ANTES,
    avisa na sala e chama reiniciar_eu_fn() uma
    vez; a volta cai aqui de novo na fase
    pos_reinicio e conclui com o resumo final."""
    deps = dict(_DEPS_REAIS, **(deps or {}))
    with _LOCK:
        estado = carregar_estado(pasta)
        if estado.get("fase") == "concluida":
            return {"estado": "ja_concluida",
                    "resultado": estado.get(
                        "resultado") or {}}
        fase = estado.get("fase") or "inicio"
        resultado = dict(estado.get("resultado") or {})
        estado["fase"] = fase
        estado["versao"] = VERSAO_TAREFA
        estado["atualizado_em"] = int(
            agora or time.time())
        _gravar_estado(estado, pasta)

        # 1) Diagnostico + destrave + migracao.
        try:
            diag = deps["diagnosticar"](pasta) or {}
        except Exception:
            diag = {"destrave_categoria":
                    "erro_interno", "destravou": False}
        resultado["diag"] = {
            k: v for k, v in diag.items()
            if isinstance(v, (bool, str, int))
            or v is None}
        # 2) Provas: quarto/olhos, sala, voz.
        _provas(deps, pasta, resultado)

        # 3) Muita falha: HA (so com token) e/ou
        # eu mesmo 1x. Computador nunca.
        if not resultado.get("sala_ok") and \
                not resultado.get("reiniciou_ha") and \
                fase == "inicio":
            try:
                tem_token = bool(deps["tem_token"](pasta))
            except Exception:
                tem_token = False
            if tem_token:
                resultado["casa_painel_antes_ha"] = \
                    dict(resultado.get(
                        "casa_painel") or {})
                resultado["reiniciou_ha"] = True
                estado["resultado"] = resultado
                _gravar_estado(estado, pasta)
                try:
                    ok, _texto = deps["reiniciar_ha"](
                        pasta)
                except Exception:
                    ok = False
                resultado["ha_voltou"] = bool(ok)
                _provas(deps, pasta, resultado)
        estado["resultado"] = resultado
        _gravar_estado(estado, pasta)

        if not resultado.get("sala_ok") and \
                fase == "inicio" and \
                not resultado.get("reiniciou_duka"):
            # Aviso antes: se eu nao voltar, a sala
            # ja sabe e a fase gravada confessa onde
            # parei. Marcador gravado ANTES de sair.
            resultado["reiniciou_duka"] = True
            estado["fase"] = "pos_reinicio"
            estado["resultado"] = resultado
            _gravar_estado(estado, pasta)
            try:
                deps["publicar"](
                    "Senhor, sala ainda sem imagem "
                    "depois do destrave por dentro. "
                    "Vou me reiniciar 1x (o "
                    "computador NÃO) e volto com o "
                    "resumo e as provas — se eu não "
                    "voltar, é bug meu, confesso "
                    "desde já.",
                    pasta, "duka-boot-7244-antes")
            except Exception:
                pass
            if reiniciar_eu_fn is not None:
                try:
                    reiniciar_eu_fn()
                except Exception:
                    pass
                return {"estado": "reiniciando",
                        "resultado": resultado}
            # Sem como reiniciar (teste/sem tela):
            # segue e conclui confessando no resumo
            # que o reinicio nao aconteceu de fato.
            resultado["reiniciou_duka"] = False
            resultado["reinicio_indisponivel"] = True

        # 4) Autodiagnostico + autoavaliacao (nota
        # honesta, parcial confessada).
        try:
            resultado["autodiagnostico"] = \
                deps["autodiagnostico"](pasta) or {}
        except Exception:
            resultado["autodiagnostico"] = {
                "rodou": False}
        try:
            resultado["autoavaliacao"] = \
                deps["autoavaliacao"](pasta) or {}
        except Exception:
            resultado["autoavaliacao"] = {}
        try:
            resultado["frase_recuperacao"] = bool(
                deps["frase_recuperacao"](pasta))
        except Exception:
            resultado["frase_recuperacao"] = False

        # 5) Resumo curto assinado na sala dos tres.
        resumo = montar_resumo(resultado)
        if resultado.get("reinicio_indisponivel"):
            resumo += ("\n- Não consegui me "
                       "reiniciar sozinho nesta "
                       "abertura — bug confessado.")
        publicado = False
        try:
            publicado = bool(deps["publicar"](
                resumo, pasta, "duka-boot-7244-final"))
        except Exception:
            publicado = False
        resultado["resumo_publicado"] = publicado
        estado["resultado"] = resultado
        # So conclui com resumo publicado; sem
        # publicar, proxima abertura tenta de novo
        # (id fixo nao duplica) sem repetir
        # reinicio (fase ja e pos_reinicio/final).
        estado["fase"] = ("concluida" if publicado
                          else "aguardando_publicar")
        estado["atualizado_em"] = int(
            agora or time.time())
        _gravar_estado(estado, pasta)
        try:
            import diario_compartilhado as _dc
            _dc.registrar(
                "Boot sala v7.24.4",
                "Tarefa unica da sala: sala %s, "
                "quarto %s, voz %s, reinicio meu "
                "%s, HA %s, resumo publicado %s. "
                "Sem valor de segredo."
                % (_sim_nao(resultado.get("sala_ok")),
                   _sim_nao(resultado.get(
                       "quarto_ok")),
                   _sim_nao(resultado.get("voz_ok")),
                   _sim_nao(resultado.get(
                       "reiniciou_duka")),
                   _sim_nao(resultado.get(
                       "reiniciou_ha")),
                   _sim_nao(publicado)),
                fonte="duka", pasta=pasta)
        except Exception:
            pass
        return {"estado": estado["fase"],
                "resultado": resultado,
                "resumo": resumo}
