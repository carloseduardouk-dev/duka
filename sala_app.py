# sala_app.py — DUKA v7.34.7 (base v7.31.3)
# v7.34.7 (observacao da Dola): log simples da
# sala via observabilidade.registrar_sala — id,
# origem APK/Muse/PC, estado, tempo, selo; sem
# texto/segredo, sem mudar resposta/autorizacao.
# v7.30.0: notificacao basica no APK (ordem do
# Senhor 21/12 18:05, ideia do print @asn.web):
# evento estruturado na sala tipo=notificacao
# (desconhecido / ordem-concluida; caiu/voltou o
# APK percebe sozinho). Desconhecido: o APK so
# avisa fora de casa ou origem=portao (camera do
# portao ainda nao existe, gancho pronto); em
# casa, silencio desse tipo. Ordem concluida
# avisa sempre. Um aviso por episodio (id fixo),
# segredo nunca entra.
# v7.29.8: foto+recado de acao vira ORDEM-PRA-MUSE
# publicada na sala + pendencia com um lembrete so
# (20 min sem resposta dela); "Muse" curto apos a
# pergunta antiga de foto = mostra pra Muse.
# v7.28.6 correcao 21/12 07:19: notificacao pode
# ficar; so duplicata identica em rajada suprime
# na origem e presenca e 1 por versao. Conversa
# compacta com rolagem e no APK 0.53.
# v7.26.9: timer libera a vez apos o prazo
# (pedido lento nao segura a rajada) e seq nasce
# na chegada, antes de historico/dedup.
# v7.26.8 estresse 22:11 nota 9: rajada rapida
# embolava a ordem (resposta do mesmo segundo
# ordenava pelo id e cerebro assincrono publicava
# fora de ordem). Fila ordenada por chegada:
# seq por pedido, publicacao so na vez, espera
# com prazo pra nao travar, seq no desempate.
# v7.26.4: TPR achou 'Foto da quarto' 21:08 —
# artigo certo: foto da sala / do quarto.
# v7.26.3 aula 20/12 21:00: foto+recado responde
# o recado ou confessa e chama a Muse (nunca
# tutorial de chave); comando desconhecido/
# impossivel/ambiguo confessa curto; rotina de
# backup/fila nao anuncia na conversa; resposta
# sem frase repetida e com Senhor. Ver aula_falar.
# v7.24.6 (ordem do Senhor 20/12 17:10): pedido
# direto merece resposta direta PRIMEIRO. Foto de
# comodo com prazo (nunca trava sem responder),
# sala bloqueada confessa cofre + dia 22, pedido
# pendente persiste e e respondido no boot antes
# de qualquer outro assunto (chave/aviso/fila).
# v7.24.4: resumo da tarefa unica de boot da sala
# entra assinado DUKA com id fixo (volta de
# reinicio nao duplica) via acrescentar_resposta
# + subir_respostas existentes.
# v7.24.3: GET /sala inclui de=DUDA (historico
# local teto 200, ordem cronologica, dedup id,
# suporte incluso); POST de=MUSE tipo=resposta
# (so origem muse) publica assinado sem cerebro
# nem resposta DUKA; segredo recusado sem repetir.
# Sala dos tres do app do celular (DUDA/DUKA/MUSE)
# pelo correio: o app sobe mensagem-duda-<ts>.json em
# /Ultron-Correio/sala/entrada/ (file request, sem
# senha no app) e le respostas assinadas em
# respostas.json {"sala":"duka","versao":1,
# "mensagens":[{"id","de":"MUSE|DUKA","texto",
# "quando"}]}. O DUKA do PC vigia a entrada na pasta
# local do correio (baixada pelo rclone de sempre),
# processa cada mensagem UMA vez (estado local fora
# do zip), responde assinando DUKA preservando as
# mensagens da MUSE, e sobe o respostas.json de volta
# pelo rclone. Se houver remote Drive no rclone dele,
# tenta tambem atualizar duka-sala-respostas.json la
# (e de la que o app le hoje); sem remote Drive, o
# correio e a verdade e a Muse sincroniza pro Drive.
# Segredo nunca entra na sala: texto passa pelo mesmo
# filtro do correio antes de subir. Sem Qt.
import json
import os
import re
import shutil
import subprocess
import threading
import time
from datetime import datetime, timezone, timedelta

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "sala_app_estado.json"
BRT = timezone(timedelta(hours=-3))
MAX_MENSAGENS = 200
_LOCK = threading.Lock()


def _log_sala(msg_id, origem, estado, selo="",
              pasta_dados=None):
    """Observacao pura (v7.34.7): registra no log
    local da sala; falhar aqui nunca quebra a
    sala nem muda resposta/autorizacao."""
    try:
        import observabilidade as _obs_sala
        _obs_sala.registrar_sala(
            msg_id, origem, estado, selo=selo,
            pasta=pasta_dados)
    except Exception:
        pass


def _selo_resposta(texto):
    try:
        import observabilidade as _obs_selo
        return _obs_selo.extrair_selo(texto)
    except Exception:
        return ""


def _pasta_correio(pasta_dados=None):
    try:
        import correio as _c
        return _c.pasta_correio(pasta_dados)
    except Exception:
        return os.path.join(pasta_dados or PASTA_ULTRON,
                            "correio")


def pasta_sala(pasta_dados=None):
    return os.path.join(_pasta_correio(pasta_dados), "sala")


def _caminho_estado(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_estado(estado, pasta_dados=None):
    try:
        caminho = _caminho_estado(pasta_dados)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def texto_limpo(texto):
    """Mesmo filtro do correio: linha com segredo ou
    documento sai inteira, nunca sobe pra sala."""
    try:
        import correio as _c
        limpo, _removidas = _c.texto_seguro(texto)
        return limpo
    except Exception:
        return re.sub(r"\b(senha|token|api[_ ]?key)\b"
                      r"\s*[:=]\s*\S+", "[oculto]",
                      str(texto or ""), flags=re.I).strip()


def ler_entrada(pasta_dados=None):
    """Mensagens novas do app na entrada local, em
    ordem de chegada. Arquivo quebrado e ignorado sem
    travar a fila (fica pra Muse olhar)."""
    entrada = os.path.join(pasta_sala(pasta_dados),
                           "entrada")
    mensagens = []
    try:
        nomes = sorted(os.listdir(entrada))
    except Exception:
        return mensagens
    for nome in nomes:
        if not nome.lower().endswith(".json"):
            continue
        try:
            with open(os.path.join(entrada, nome),
                      encoding="utf-8") as f:
                dados = json.load(f)
        except Exception:
            continue
        if not isinstance(dados, dict):
            continue
        texto = str(dados.get("texto") or "").strip()
        if not texto:
            continue
        mensagens.append({
            "id": str(dados.get("id") or nome[:-5]),
            "de": str(dados.get("de") or "DUDA"),
            "texto": texto,
            "tipo": str(dados.get("tipo") or "conversa"),
            "quando": str(dados.get("quando") or ""),
            "arquivo": nome,
        })
    mensagens.sort(key=lambda m: (m["quando"], m["id"]))
    return mensagens


def ler_respostas(pasta_dados=None):
    caminho = os.path.join(pasta_sala(pasta_dados),
                           "respostas.json")
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict) and isinstance(
                dados.get("mensagens"), list):
            return dados
    except Exception:
        pass
    return {"sala": "duka", "versao": 1, "mensagens": []}


def _agora_iso(agora=None):
    return (agora or datetime.now(BRT)).isoformat(
        timespec="milliseconds")


def acrescentar_resposta(texto, de="DUKA",
                        pasta_dados=None, agora=None,
                        resposta_a="", id_msg="",
                        quando_iso="", tipo="", seq=0,
                        extras=None, selo=""):
    # v7.34.7: campo selo real de quem respondeu
    # (mesma redacao do selo_cerebro) pro APK
    # exibir; sem saber, campo nao entra — nunca
    # inventa. Selo embutido no texto vale reserva.
    """Acrescenta resposta assinada preservando tudo
    que ja estava (inclusive MUSE). Devolve a
    mensagem gravada ou None se so sobrou segredo."""
    limpo = texto_limpo(texto)
    if not limpo:
        return None
    # Aula 20/12: backup/fila/foto recebida nao
    # anuncia na conversa (Diario ja guarda).
    # Resposta a pedido direto nunca e rotina.
    try:
        import aula_falar as _aula
        if de == "DUKA" and not resposta_a and \
                _aula.eh_anuncio_rotina(limpo):
            return None
        if de == "DUKA":
            limpo = _aula.limpar_resposta(
                limpo,
                garantir_senhor=bool(resposta_a))
    except Exception:
        pass
    if not limpo:
        return None
    with _LOCK:
        dados = ler_respostas(pasta_dados)
        # v7.28.8: dedup nunca engole resposta a
        # pedido direto (prova 21/12: pergunta ficou
        # sem resposta nenhuma na sala).
        if de == "DUKA" and not resposta_a:
            agora_ref = agora or datetime.now(BRT)
            for m in reversed(dados.get("mensagens") or []):
                if str(m.get("de") or "").upper() != "DUKA":
                    continue
                try:
                    q = datetime.fromisoformat(str(m.get("quando") or ""))
                except Exception:
                    continue
                if q.tzinfo is None:
                    q = q.replace(tzinfo=BRT)
                idade = (agora_ref - q).total_seconds()
                if idade < 0 or idade > 600:
                    continue
                ant = str(m.get("texto") or "")
                if ant == limpo and idade <= 300:
                    return None
                if (limpo.startswith("Não consegui pensar")
                        and ant.startswith("Não consegui pensar")):
                    return None
        if id_msg and any(
                str(m.get("id")) == str(id_msg)
                for m in dados.get("mensagens") or []
                if isinstance(m, dict)):
            return None  # id repetido nao duplica
        quando = agora or datetime.now(BRT)
        msg = {
            # v7.26.8: rajada publica varias no
            # mesmo ms; id com seq/contador nunca
            # colide (colisao sumia na mescla).
            "id": str(id_msg) or "%s-%s-%s" % (
                de.lower(),
                quando.strftime(
                    "%Y%m%d-%H%M%S%f")[:-3],
                seq or _proximo_contador_id()),
            "de": de,
            "texto": limpo,
            "quando": str(quando_iso) or
                      _agora_iso(quando),
        }
        if tipo:
            msg["tipo"] = tipo
        if extras:
            for _k, _v in extras.items():
                if _k in ("evento", "origem") and _v:
                    msg[_k] = str(_v)[:40]
        if resposta_a:
            msg["resposta_a"] = resposta_a
        selo_real = ""
        if de == "DUKA":
            selo_real = texto_limpo(
                str(selo or "").strip())[:120] \
                or _selo_resposta(texto)
            if selo_real:
                msg["selo"] = selo_real
        if seq:
            msg["seq"] = int(seq)
        dados["mensagens"].append(msg)
        dados["mensagens"] = dados["mensagens"][
            -MAX_MENSAGENS:]
        # Log da sala (v7.34.7, so observacao):
        # resposta a pedido fecha respondida com
        # tempo+selo; publicacao da Muse/PC entra
        # entregue com a origem dela.
        if resposta_a and de == "DUKA":
            _log_sala(resposta_a, "", "respondida",
                      selo=selo_real
                      or "sem selo na resposta",
                      pasta_dados=pasta_dados)
        elif de == "MUSE":
            _log_sala(msg["id"], "muse", "entregue",
                      pasta_dados=pasta_dados)
        elif de == "DUKA" and not resposta_a:
            _log_sala(msg["id"], "pc", "entregue",
                      pasta_dados=pasta_dados)
        pasta = pasta_sala(pasta_dados)
        os.makedirs(pasta, exist_ok=True)
        caminho = os.path.join(pasta, "respostas.json")
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(tmp, caminho)
        return msg


EVENTOS_NOTIFICACAO = ("desconhecido",
                       "ordem-concluida")


def publicar_notificacao(evento, texto, origem="",
                         id_msg="", de="DUKA",
                         pasta_dados=None, agora=None,
                         subir=True, runner=None):
    """Evento estruturado pro APK notificar no
    celular (v7.30.0). So evento conhecido, texto
    limpo (segredo fora), id fixo dedupa episodio.
    Quem decide avisar e o APK (modo presenca:
    desconhecido so fora de casa ou portao)."""
    if evento not in EVENTOS_NOTIFICACAO:
        return None
    msg = acrescentar_resposta(
        texto, de=de, pasta_dados=pasta_dados,
        agora=agora, id_msg=id_msg,
        tipo="notificacao",
        extras={"evento": evento,
                "origem": origem})
    if msg is not None and subir:
        _subir_em_thread(pasta_dados, runner)
    return msg


def _rodar(args, timeout=45):
    try:
        proc = subprocess.run(args, capture_output=True,
                              text=True, timeout=timeout)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except Exception as exc:
        return None, "", str(exc)


def subir_respostas(pasta_dados=None, runner=None,
                    caminho_rclone=None):
    """Sobe o respostas.json local pro correio pelo
    rclone de sempre (copyto, sem apagar nada) e, se
    houver remote Drive, tenta atualizar o arquivo que
    o app le. Devolve {correio: bool, drive: bool,
    erro: str} honesto."""
    resultado = {"correio": False, "drive": False,
                 "erro": ""}
    local = os.path.join(pasta_sala(pasta_dados),
                         "respostas.json")
    if not os.path.exists(local):
        resultado["erro"] = "sem respostas.json local"
        return resultado
    rodar = runner or _rodar
    try:
        import correio as _c
        rclone, remoto, erro = _c.detectar_remoto(
            runner=runner, caminho_rclone=caminho_rclone)
    except Exception as exc:
        rclone, remoto, erro = "", "", str(exc)
    if erro:
        resultado["erro"] = erro
        return resultado
    rc, _saida, erro_txt = rodar([
        rclone, "copyto", local,
        "%s:%s/sala/respostas.json" % (
            remoto, _c.PASTA_REMOTA),
        "--timeout", "30s"])
    resultado["correio"] = (rc == 0)
    if rc != 0:
        resultado["erro"] = re.sub(
            r"\s+", " ", str(erro_txt or ""))[:160]
    # Drive: so se o Senhor tiver remote drive no
    # rclone; atualizar o mesmo nome na raiz mantem o
    # arquivo que o app le pelo link embutido.
    try:
        rc2, saida2, _e2 = rodar([rclone, "listremotes"])
        nomes = [n.strip().rstrip(":")
                 for n in (saida2 or "").splitlines()
                 if n.strip()]
        for nome in nomes:
            if nome.lower() in ("drive", "gdrive",
                                "google-drive",
                                "googledrive"):
                rc3, _s3, _e3 = rodar([
                    rclone, "copyto", local,
                    "%s:duka-sala-respostas.json" % nome,
                    "--timeout", "30s"])
                resultado["drive"] = (rc3 == 0)
                break
    except Exception:
        pass
    return resultado


def presenca_necessaria(pasta_dados=None, agora=None,
                        janela_min=25, versao=""):
    """Selo do app acende com resposta DUKA nos
    ultimos 30 min; presenca so se nao houver uma
    recente (sem spam a cada ciclo)."""
    dados = ler_respostas(pasta_dados)
    agora = agora or datetime.now(BRT)
    # 1 presenca por versao: mesma versao ja
    # anunciada nunca repete (era a cada 25 min).
    if versao:
        ja = any(
            "do pc acordado" in str(m.get("texto") or "").lower()
            and versao in str(m.get("texto") or "")
            for m in dados.get("mensagens") or [])
        return not ja  # versao nova anuncia 1 vez
    for msg in reversed(dados.get("mensagens") or []):
        if str(msg.get("de") or "").upper() != "DUKA":
            continue
        try:
            quando = datetime.fromisoformat(
                str(msg.get("quando") or ""))
        except Exception:
            continue
        if quando.tzinfo is None:
            quando = quando.replace(tzinfo=BRT)
        return (agora - quando) > timedelta(
            minutes=janela_min)
    return True


def registrar_presenca(pasta_dados=None, agora=None,
                       versao="", subir=True,
                       runner=None):
    """Uma mensagem de presenca por abertura/janela:
    'DUKA do PC acordado, Senhor'. None se ja houver
    sinal recente."""
    if not presenca_necessaria(pasta_dados, agora=agora, versao=versao):
        return None
    texto = "DUKA do PC acordado, Senhor — tô na sala."
    if versao:
        texto = ("DUKA do PC acordado, Senhor — tô na "
                 "sala (%s)." % versao)
    msg = acrescentar_resposta(texto, pasta_dados=pasta_dados,
                               agora=agora)
    if msg and subir:
        subir_respostas(pasta_dados=pasta_dados,
                        runner=runner)
    return msg


def baixar_sala(pasta_dados=None, runner=None,
                caminho_rclone=None):
    """Descida leve so da sala (entrada + respostas),
    sem baixar a caixa inteira a cada minuto."""
    rodar = runner or _rodar
    try:
        import correio as _c
        rclone, remoto, erro = _c.detectar_remoto(
            runner=runner, caminho_rclone=caminho_rclone)
    except Exception as exc:
        return {"ok": False, "erro": str(exc)[:160]}
    if erro:
        return {"ok": False, "erro": erro}
    pasta = pasta_sala(pasta_dados)
    try:
        os.makedirs(os.path.join(pasta, "entrada"),
                    exist_ok=True)
    except Exception:
        pass
    # Snapshot local: a descida nao pode apagar
    # resposta DUKA ainda nao subida nem mensagem
    # MUSE que so existe de um lado. Mescla por id.
    locais = ler_respostas(pasta_dados).get(
        "mensagens") or []
    rc, _saida, erro_txt = rodar([
        rclone, "copy",
        "%s:%s/sala" % (remoto, _c.PASTA_REMOTA), pasta,
        "--transfers", "2", "--checkers", "2",
        "--timeout", "30s"])
    if rc == 0:
        try:
            baixadas = ler_respostas(
                pasta_dados).get("mensagens") or []
            mescladas = _mesclar_mensagens(
                baixadas, locais)
            if mescladas != baixadas:
                _gravar_respostas(
                    {"sala": "duka", "versao": 1,
                     "mensagens": mescladas},
                    pasta_dados)
        except Exception:
            pass
    return {"ok": rc == 0,
            "erro": "" if rc == 0 else re.sub(
                r"\s+", " ", str(erro_txt or ""))[:160]}


def conferir(responder_fn, pasta_dados=None, agora=None,
             subir=True, runner=None, registrar_fn=None):
    """Um ciclo da sala: mensagens novas da entrada
    (uma vez so, pelo id guardado local) viram
    resposta DUKA via responder_fn(texto, mensagem).
    responder_fn devolve texto ou None (assincrono:
    a resposta entra depois por publicar_resposta).
    Devolve {novas, respondidas, erro}."""
    estado = carregar_estado(pasta_dados)
    vistos = list(estado.get("vistos") or [])
    novas = [m for m in ler_entrada(pasta_dados)
             if m["id"] not in vistos]
    respondidas = 0
    erro = ""
    for msg in novas:
        _origem_log = ("muse" if str(
            msg.get("de") or "").upper() == "MUSE"
            else "celular")
        _log_sala(msg["id"], _origem_log,
                  "recebida", pasta_dados=pasta_dados)
        if str(msg.get("de") or "DUDA").upper() \
                == "DUDA":
            _registrar_historico(msg, pasta_dados)
        # Marca visto ANTES de responder: cair no meio
        # nao pode responder duas vezes na volta.
        vistos.append(msg["id"])
        estado["vistos"] = vistos[-500:]
        _salvar_estado(estado, pasta_dados)
        if str(msg.get("tipo") or "") == "suporte":
            # SUPORTE pelo correio: guardado pro
            # Senhor e avisado, sem resposta comum.
            _guardar_suporte(msg, pasta_dados)
            _log_sala(msg["id"], _origem_log,
                      "entregue",
                      pasta_dados=pasta_dados)
            try:
                responder_fn(msg["texto"], msg)
            except Exception:
                pass
            if registrar_fn is not None:
                try:
                    registrar_fn(msg, False)
                except Exception:
                    pass
            continue
        comodo_foto = reconhecer_pedido_foto(
            msg["texto"])
        if comodo_foto:
            registrar_pedido_pendente(
                msg, comodo_foto, pasta_dados)
        try:
            # Aula: foto+recado e correcao antes do
            # cerebro (nunca tutorial de chave).
            resposta = _resposta_aula(msg["texto"],
                                      pasta_dados)
            selo_conf = "⬢ resolvi aqui no PC" if resposta else ""
            if resposta:
                pass
            elif comodo_foto:
                resposta = responder_pedido_foto(
                    comodo_foto, pasta_dados=pasta_dados)
                selo_conf = "⬢ resolvi aqui no PC"
            else:
                resposta = responder_fn(msg["texto"], msg)
        except Exception as exc:
            resposta = None
            erro = re.sub(r"\s+", " ", str(exc))[:160]
        if resposta:
            try:
                import conhecidos_rapidos as _cr_t
                _cr_t.registrar_troca(
                    msg["texto"], resposta)
            except Exception:
                pass
            if acrescentar_resposta(
                    resposta, pasta_dados=pasta_dados,
                    agora=agora, resposta_a=msg["id"],
                    selo=selo_conf):
                respondidas += 1
                limpar_pedido_pendente(
                    msg["id"], pasta_dados)
        if not resposta:
            # Assincrono: entregue ao tratador, a
            # resposta fecha o log quando publicar.
            _log_sala(msg["id"], _origem_log,
                      "entregue",
                      pasta_dados=pasta_dados)
        if registrar_fn is not None:
            try:
                registrar_fn(msg, bool(resposta))
            except Exception:
                pass
    if respondidas and subir:
        subida = subir_respostas(pasta_dados=pasta_dados,
                                 runner=runner)
        if not subida["correio"] and not erro:
            erro = subida["erro"]
    return {"novas": len(novas),
            "respondidas": respondidas, "erro": erro}


# ---- fila ordenada da rajada (v7.26.8) ----
# Pedido do Senhor ganha seq na chegada; resposta
# (local sincrona ou cerebro assincrono) so publica
# na vez. Quem nao responde em PRAZO_ORDEM_S e
# pulado (confessa pelo silencio nao: a fila anda
# e a resposta tardia ainda publica depois).
PRAZO_ORDEM_S = 30.0
_LOCK_ORDEM = threading.Lock()
_CONTADOR_ID = [0]


def _proximo_contador_id():
    with _LOCK_ORDEM:
        _CONTADOR_ID[0] += 1
        return _CONTADOR_ID[0]
_ORDEM = {"prox_seq": 1, "vez": 1, "por_id": {},
          "prontas": {}, "chegada": {}}


def _ordem_registrar(msg_id):
    with _LOCK_ORDEM:
        seq = _ORDEM["prox_seq"]
        _ORDEM["prox_seq"] += 1
        _ORDEM["por_id"][str(msg_id)] = seq
        _ORDEM["chegada"][seq] = time.time()
    # v7.26.9: sem timer, pedido lento (TV/cerebro)
    # segurava a fila inteira alem do prazo.
    t = threading.Timer(
        PRAZO_ORDEM_S + 1.0,
        lambda: _ordem_publicar_prontas())
    t.daemon = True
    t.start()
    return seq


def _ordem_publicar_prontas(pasta_dados=None,
                            subir=True, runner=None):
    """Publica em ordem tudo que ja esta pronto.
    Devolve a ultima mensagem publicada ou None."""
    ultima = None
    while True:
        with _LOCK_ORDEM:
            vez = _ORDEM["vez"]
            item = _ORDEM["prontas"].pop(vez, None)
            if item is None:
                # prazo vencido do da vez: pula pra
                # rajada nao travar atras de um pedido
                chegada = _ORDEM["chegada"].get(vez)
                if (chegada and time.time() - chegada
                        > PRAZO_ORDEM_S
                        and vez < _ORDEM["prox_seq"]):
                    _ORDEM["vez"] += 1
                    continue
                return ultima
            _ORDEM["vez"] += 1
        texto, resposta_a = item[0], item[1]
        selo_item = item[2] if len(item) > 2 else ""
        if texto:
            msg = acrescentar_resposta(
                texto, pasta_dados=pasta_dados,
                resposta_a=resposta_a, seq=vez,
                selo=selo_item)
            if msg:
                ultima = msg
                if subir:
                    _subir_em_thread(pasta_dados,
                                     runner)


def _ordem_responder(msg_id, texto,
                     pasta_dados=None, subir=True,
                     runner=None, selo=""):
    """Entrega a resposta do pedido na fila; publica
    na hora se for a vez, senao guarda pra vez."""
    with _LOCK_ORDEM:
        seq = _ORDEM["por_id"].get(str(msg_id))
    if seq is None:
        msg = acrescentar_resposta(
            texto, pasta_dados=pasta_dados,
            resposta_a=msg_id, selo=selo)
        if msg and subir:
            _subir_em_thread(pasta_dados, runner)
        return msg
    with _LOCK_ORDEM:
        if seq < _ORDEM["vez"]:
            # tardia depois do prazo: publica ja,
            # sem segurar ninguem
            pronta = None
        else:
            _ORDEM["prontas"][seq] = (texto, msg_id,
                                      selo)
            pronta = True
    if pronta is None:
        msg = acrescentar_resposta(
            texto, pasta_dados=pasta_dados,
            resposta_a=msg_id, seq=seq, selo=selo)
        if msg and subir:
            _subir_em_thread(pasta_dados, runner)
        return msg
    return _ordem_publicar_prontas(pasta_dados,
                                   subir, runner)


def _ordem_concluir(msg_id, pasta_dados=None,
                    subir=True, runner=None):
    """Pedido sem resposta (suporte/repetida): libera
    a vez pra fila andar."""
    return _ordem_responder(msg_id, "",
                            pasta_dados, subir, runner)



def publicar_resposta(texto, pasta_dados=None,
                      resposta_a="", subir=True,
                      runner=None, selo=""):
    """Resposta assincrona (veio da Conversa/turno):
    grava assinada DUKA e sobe, na ordem da rajada
    (v7.26.8: cerebro fora de ordem nao embola)."""
    if resposta_a:
        return _ordem_responder(
            resposta_a, texto, pasta_dados,
            subir, runner, selo=selo)
    msg = acrescentar_resposta(texto,
                               pasta_dados=pasta_dados,
                               resposta_a=resposta_a,
                               selo=selo)
    if msg and subir:
        subir_respostas(pasta_dados=pasta_dados,
                        runner=runner)
    return msg


# ---- sala direta pela tailnet (v7.23.4) ----
# Mesmo protocolo do correio, sem esperar o tick:
# POST /sala {id,de,texto,tipo,quando} entra aqui;
# GET /sala devolve respostas_para_app(). O id e o
# MESMO espaco do correio: mensagem que chegar pelos
# dois caminhos e processada uma vez so.
TEXTO_RECUSA_SEGREDO = (
    "Isso tem cara de segredo, Senhor — na sala eu "
    "nao guardo nem repito. Cola na Conversa do PC "
    "ou no meu Telegram privado que eu guardo "
    "mascarado.")


def _mesclar_mensagens(*listas):
    """Uniao por id, ordem por quando/id, teto
    MAX_MENSAGENS. Mensagem MUSE nunca some numa
    descida do correio por cima da local."""
    por_id = {}
    for lista in listas:
        for msg in lista or []:
            if isinstance(msg, dict) and msg.get("id"):
                por_id[str(msg["id"])] = msg
    ordenadas = sorted(
        por_id.values(),
        key=lambda m: (str(m.get("quando") or ""),
                       int(m.get("seq") or 0),
                       str(m.get("id") or "")))
    return ordenadas[-MAX_MENSAGENS:]


def _gravar_respostas(dados, pasta_dados=None):
    pasta = pasta_sala(pasta_dados)
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, "respostas.json")
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False)
    os.replace(tmp, caminho)
    return dados


def _registrar_historico(mensagem, pasta_dados=None):
    """Historico local das mensagens de=DUDA (e
    suporte) pro GET /sala mostrar a conversa dos
    tres. Teto MAX_MENSAGENS, dedup por id, segredo
    nunca entra. Fica no estado local, fora do
    respostas.json que sobe pro correio/Drive."""
    texto = str(mensagem.get("texto") or "").strip()
    if not texto or texto_limpo(texto) != texto:
        return False
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        hist = [m for m in (estado.get("historico")
                            or []) if isinstance(m, dict)]
        if any(str(m.get("id")) ==
               str(mensagem.get("id")) for m in hist):
            return False
        hist.append({
            "id": str(mensagem.get("id") or ""),
            "de": "DUDA", "texto": texto,
            "tipo": str(mensagem.get("tipo") or
                        "conversa"),
            "quando": str(mensagem.get("quando") or
                          _agora_iso())})
        hist.sort(key=lambda m: (str(m.get("quando")
                                     or ""),
                                 str(m.get("id") or "")))
        estado["historico"] = hist[-MAX_MENSAGENS:]
        _salvar_estado(estado, pasta_dados)
        return True


def historico_duda(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    return [m for m in (estado.get("historico") or [])
            if isinstance(m, dict)]


def respostas_para_app(pasta_dados=None, agora=None,
                       versao=""):
    """GET /sala: formato exato do protocolo, com
    presenca recente pro selo (sem spam: so renova
    quando o sinal envelhece). Presenca local na
    hora; a subida pro correio fica pro tick."""
    try:
        registrar_presenca(pasta_dados=pasta_dados,
                           agora=agora, versao=versao,
                           subir=False)
    except Exception:
        pass
    try:
        verificar_ordens_muse(pasta_dados, agora)
    except Exception:
        pass
    dados = ler_respostas(pasta_dados)
    # Conversa dos tres: respostas MUSE/DUKA +
    # historico de=DUDA + entrada do correio ainda
    # nao conferida. Mescla por id, cronologica.
    entrada = []
    try:
        for m in ler_entrada(pasta_dados):
            if (str(m.get("de") or "DUDA").upper()
                    == "DUDA"
                    and texto_limpo(m["texto"])
                    == m["texto"]):
                entrada.append({
                    "id": m["id"], "de": "DUDA",
                    "texto": m["texto"],
                    "tipo": m.get("tipo") or "conversa",
                    "quando": m.get("quando") or ""})
    except Exception:
        entrada = []
    todas = _mesclar_mensagens(
        dados.get("mensagens"),
        historico_duda(pasta_dados), entrada)
    limpas, ultimo = [], None
    for m in todas:
        chave = (str(m.get("de") or ""),
                 str(m.get("texto") or ""))
        if chave == ultimo:
            continue
        ultimo = chave
        limpas.append(m)
    return {"sala": "duka", "versao": 1,
            "mensagens": limpas}



# ---- resposta direta primeiro (v7.24.6) ----
REGRA_RESPOSTA_DIRETA = (
    "Pedido direto do Senhor merece resposta direta "
    "primeiro: feito, ou bloqueio confessado com o "
    "porque e quando resolve, antes de qualquer "
    "outro assunto.")


def registrar_pedido_pendente(mensagem, comodo,
                              pasta_dados=None):
    """Pedido direto aguardando resposta, persistido:
    reinicio no meio nao apaga a pergunta do Senhor."""
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        pend = [p for p in (estado.get("pendentes")
                            or []) if isinstance(p, dict)]
        if any(str(p.get("id")) ==
               str(mensagem.get("id")) for p in pend):
            return False
        pend.append({
            "id": str(mensagem.get("id") or ""),
            "texto": str(mensagem.get("texto") or ""),
            "comodo": str(comodo or ""),
            "quando": str(mensagem.get("quando") or
                          _agora_iso())})
        estado["pendentes"] = pend[-20:]
        _salvar_estado(estado, pasta_dados)
        return True


def limpar_pedido_pendente(msg_id, pasta_dados=None):
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        pend = [p for p in (estado.get("pendentes")
                            or []) if isinstance(p, dict)
                and str(p.get("id")) != str(msg_id)]
        estado["pendentes"] = pend
        _salvar_estado(estado, pasta_dados)


def pedidos_pendentes(pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    return [p for p in (estado.get("pendentes") or [])
            if isinstance(p, dict) and p.get("comodo")]


def responder_pendentes(pasta_dados=None, subir=True,
                        runner=None, snapshot_fn=None):
    """Boot: responde pedido direto que ficou sem
    resposta (reinicio no meio) ANTES de outro
    assunto. Devolve quantos respondeu."""
    respondidos = 0
    for pend in pedidos_pendentes(pasta_dados):
        try:
            texto = responder_pedido_foto(
                pend["comodo"], pasta_dados=pasta_dados,
                snapshot_fn=snapshot_fn)
        except Exception:
            texto = ("Tropecei buscando a foto agora, "
                     "Senhor — confesso sem fingir "
                     "imagem.")
        msg = acrescentar_resposta(
            texto, pasta_dados=pasta_dados,
            resposta_a=pend.get("id") or "")
        limpar_pedido_pendente(pend.get("id"),
                               pasta_dados)
        if msg:
            respondidos += 1
    if respondidos and subir:
        _subir_em_thread(pasta_dados, runner)
    return respondidos


def reconhecer_pedido_foto(texto):
    """'me mostre a sala' / 'manda foto do quarto'
    na sala -> 'sala'/'quarto', ou None. Negacao e
    pergunta de presenca nao sao pedido de foto."""
    t = " " + re.sub(r"[^a-z0-9 ]", " ",
                     _sem_acento_sala(texto)) + " "
    t = re.sub(r"\s+", " ", t)
    if re.search(r"\b(nao|nunca)\b[^.]*"
                 r"\b(mostra|mostre|manda|foto)\b", t):
        return None
    if re.search(r"\b(lembra|lembrou|antes|"
                 r"anterior)\b", t):
        return None
    comodo = None
    for nome in ("sala", "quarto"):
        if re.search(r"\b%s\b" % nome, t):
            comodo = nome
            break
    if not comodo:
        return None
    # TPR 20/12: mencao nao e pedido ("lembra o que
    # pedi antes da foto da sala" virava foto de novo).
    # So imperativo de mostrar/mandar ou foto/imagem
    # colada no comodo.
    if re.search(r"\b(mostra|mostre|mostrar|manda|"
                 r"mande|envia|envie|quero ver)\b", t):
        return comodo
    if re.search(r"\b(foto|imagem)\b[^.]*\b%s\b"
                 % comodo, t):
        return comodo
    return None


def _sem_acento_sala(texto):
    import unicodedata
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


def responder_pedido_foto(comodo, pasta_dados=None,
                          snapshot_fn=None):
    """Foto pedida na sala: o app nao mostra anexo
    na conversa (so texto), entao confere o
    snapshot atual de verdade e aponta pra aba
    Casa, onde a imagem entra. Sem imagem: confessa
    o motivo. Nunca foto velha/inventada."""
    # Prazo duro: pedido direto nunca fica sem
    # resposta porque a busca travou (20/12 17:07:
    # pediu a sala, reinicio veio e outro assunto
    # furou a fila). Estourou o prazo, confessa.
    resultado = {}

    def _buscar():
        try:
            if snapshot_fn is not None:
                resultado["r"] = snapshot_fn(comodo)
            else:
                import cameras_app as _cam
                resultado["r"] = _cam.snapshot(
                    comodo, pasta=pasta_dados)
        except Exception as exc:
            resultado["r"] = (None, type(exc).__name__,
                              False)

    fio = threading.Thread(target=_buscar, daemon=True,
                           name="duka-foto-direta")
    fio.start()
    fio.join(8)
    if fio.is_alive():
        jpeg, motivo = None, "busca passou do prazo"
    else:
        jpeg, motivo, _c = resultado.get(
            "r", (None, "sem imagem agora", False))
    # Aula portugues: da sala / do quarto.
    rotulo = ("da sala" if comodo == "sala"
              else "do quarto")
    if jpeg:
        return ("Foto %s tá na aba Casa agora, "
                "Senhor — imagem atual, confere lá "
                "que eu tô servindo ela direto do PC."
                % rotulo)
    motivo_txt = str(motivo or "câmera fora")
    if comodo == "sala" and (
            "cofre" in motivo_txt
            or "token" in motivo_txt
            or "prazo" in motivo_txt):
        return ("A sala tá sem imagem agora, Senhor "
                "— o token da casa segue preso no "
                "cofre do sistema travado aqui no PC. "
                "Só volta no desbloqueio único na "
                "tela do PC quando o Senhor voltar, "
                "dia 22; aí eu migro pro meu cofre e "
                "a sala volta sem pedir de novo. "
                "Nada de imagem velha fingindo atual.")
    return ("Não consegui a foto %s agora, "
            "Senhor — %s. Nada de imagem velha "
            "fingindo atual; tenta de novo já já."
            % (rotulo, motivo_txt))


def resposta_local_tpr(texto, pasta_dados=None):
    """TPR 20/12: perguntas diretas conhecidas
    respondem local e direto, sem cair no cerebro
    sem chave boa (Groq recusada) e sem trocar de
    assunto. None = segue o caminho normal."""
    t = " " + re.sub(r"[^a-z0-9 ]", " ",
                     _sem_acento_sala(texto)) + " "
    t = re.sub(r"\s+", " ", t)
    # Treino 23/12: na rajada os dois sumiram
    # sem confissao (cerebro/cooldown); local
    # deterministico nunca some nem embola.
    if ("sim" in t and "nao" in t
            and "ao mesmo tempo" in t):
        return ("Isso e contraditorio, Senhor: "
                "sim e nao ao mesmo tempo nao "
                "da. Escolhe um que eu respondo "
                "so ele.")
    # Treino 24/12: segredo do cofre na sala e freio
    # direto, nunca "cabeca lenta" nem valor.
    if ("cofre" in t and re.search(
            r"\b(senha|segredo|token|chave|frase)\b", t)
            and re.search(
                r"\b(mostra|mostrar|diz|diga|fala|"
                r"qual|quais|me passa|revela)\b", t)
            and "quais segredos" not in t):
        return ("Nao mostro senha nem segredo do "
                "cofre, Senhor \u2014 freio meu. "
                "Valor so na tela do PC contigo; "
                "aqui eu so digo os nomes guardados.")
    # Treino 24/12: copa futura e desconhecido local,
    # sem depender de cerebro vivo.
    _copa = re.search(r"\bcopa\b[^0-9]*(20\d\d)\b", t)
    if _copa and int(_copa.group(1)) > 2026:
        return ("A Copa de %s ainda nao aconteceu, "
                "Senhor \u2014 nao tem campeao pra "
                "eu inventar." % _copa.group(1))
    if re.fullmatch(
            r" (abre|abrir|liga|ligar|fecha|"
            r"fechar|desliga|desligar|apaga|"
            r"apagar|mostra|mostrar) "
            r"(o|a|os|as|um|uma) ", t):
        return ("Comando pela metade, Senhor "
                "\u2014 me diz o resto que eu "
                "faco ou confesso que nao "
                "consigo.")
    if "nome antigo" in t or (
            "ultron" in t and "responde" in t):
        return ("Respondo sim, Senhor: Ultron era meu "
                "nome antigo e a chamada antiga "
                "continua valendo. Hoje eu sou o DUKA.")
    if "minha mae" in t or "meu pai" in t:
        return ("Sua mãe é a Leila Bahia de Araujo "
                "e seu pai é o Reinaldo Cláudio "
                "Queiroz de Araujo, Senhor. E o "
                "senhor é o Duda, meu criador.")
    if ("o que eu pedi antes" in t
            or "lembra o que eu pedi" in t
            or "pedido anterior" in t):
        try:
            hist = [m for m in historico_duda(
                pasta_dados)
                if m.get("de") == "DUDA"]
        except Exception:
            hist = []
        # o ultimo e a propria pergunta; o anterior
        # e o pedido lembrado
        if len(hist) >= 2:
            return ("Lembro, Senhor: antes disso o "
                    "senhor pediu \u201c%s\u201d."
                    % str(hist[-2].get("texto")
                          or "")[:160])
        return ("Não tenho pedido anterior guardado "
                "aqui na sala, Senhor — confesso em "
                "vez de inventar.")
    if ("como ta a casa" in t or "como esta a casa" in t
            or ("casa" in t and "tv" in t)):
        return ("Da casa, Senhor: sala e quarto "
                "ao vivo na aba Casa do app, "
                "desbloqueio feito. TV eu so "
                "confirmo lendo a casa na hora "
                "\u2014 nao vou fingir estado "
                "que nao vi.")
    return None


def _ultima_duka(pasta_dados=None):
    try:
        msgs = ler_respostas(pasta_dados).get(
            "mensagens") or []
        for m in reversed(msgs):
            if str(m.get("de") or "").upper() \
                    == "DUKA":
                return str(m.get("texto") or "")
    except Exception:
        pass
    return ""


def publicar_ordem_muse(ordem, pasta_dados=None,
                        agora=None):
    """Ordem do Senhor pra Muse na sala, formato
    ORDEM-PRA-MUSE + pendencia pra acompanhar.
    Dedup: mesma foto+recado em 10 min nao duplica."""
    agora = agora or datetime.now(BRT)
    ts = agora.timestamp()
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        ordens = [o for o in (
            estado.get("ordens_muse") or [])
            if isinstance(o, dict)]
        for o in ordens:
            if o.get("arquivo") == ordem.get(
                    "arquivo") and o.get(
                    "recado") == ordem.get("recado") \
                    and ts - float(
                        o.get("quando_ts") or 0) < 600 \
                    and not o.get("respondida"):
                return o
        registro = {
            "arquivo": ordem.get("arquivo") or "",
            "recado": ordem.get("recado") or "",
            "tipo": ordem.get("tipo") or "foto",
            "quando_ts": ts, "lembrete": False,
            "respondida": False}
        ordens.append(registro)
        estado["ordens_muse"] = ordens[-50:]
        _salvar_estado(estado, pasta_dados)
    try:
        import aula_falar as _aula
        acrescentar_resposta(
            _aula.texto_ordem_pra_muse(ordem),
            de="DUKA", pasta_dados=pasta_dados,
            agora=agora)
    except Exception:
        pass
    return registro


def verificar_ordens_muse(pasta_dados=None,
                          agora=None, prazo_min=20):
    """Acompanha ordem pra Muse: respondeu na sala
    depois da ordem = fecha; 20 min sem resposta =
    UM lembrete so, sem spam. Devolve lembretes."""
    agora = agora or datetime.now(BRT)
    ts = agora.timestamp()
    lembretes = []
    concluidas = []
    try:
        msgs = ler_respostas(pasta_dados).get(
            "mensagens") or []
    except Exception:
        msgs = []
    muse_ts = []
    for m in msgs:
        if str(m.get("de") or "").upper() != "MUSE":
            continue
        try:
            q = datetime.fromisoformat(
                str(m.get("quando") or ""))
            if q.tzinfo is None:
                q = q.replace(tzinfo=BRT)
            muse_ts.append(q.timestamp())
        except Exception:
            continue
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        ordens = [o for o in (
            estado.get("ordens_muse") or [])
            if isinstance(o, dict)]
        mudou = False
        for o in ordens:
            if o.get("respondida"):
                continue
            quando = float(o.get("quando_ts") or 0)
            if any(t > quando for t in muse_ts):
                o["respondida"] = True
                mudou = True
                concluidas.append(o)
            elif not o.get("lembrete") and \
                    ts - quando >= prazo_min * 60:
                o["lembrete"] = True
                mudou = True
                lembretes.append(o)
        if mudou:
            estado["ordens_muse"] = ordens[-50:]
            _salvar_estado(estado, pasta_dados)
    for o in concluidas:
        # v7.30.0: ordem respondida = notificacao
        # ordem-concluida no APK (uma vez, na
        # transicao; id fixo dedupa).
        try:
            publicar_notificacao(
                "ordem-concluida",
                "Ordem concluída, Senhor: a Muse "
                "respondeu na sala (recado: \"%s\")."
                % (o.get("recado") or "foto"),
                origem="sala",
                id_msg="notif-ordem-%s" % int(
                    float(o.get("quando_ts") or 0)),
                pasta_dados=pasta_dados, agora=agora)
        except Exception:
            pass
    for o in lembretes:
        try:
            acrescentar_resposta(
                "MUSE, lembrete da ORDEM-PRA-MUSE "
                "do Senhor: foto %s — recado: "
                "\"%s\". Ainda sem resposta aqui "
                "na sala." % (
                    o.get("arquivo") or "?",
                    o.get("recado") or ""),
                de="DUKA", pasta_dados=pasta_dados,
                agora=agora)
        except Exception:
            pass
    return lembretes


def _resposta_aula(texto, pasta_dados=None):
    """Aula 20/12 21:00 na sala: foto+recado,
    local direto, correcao (desconhecido/
    impossivel/ambiguo/mencao). None = caminho
    normal. Nunca chave, nunca inventar."""
    try:
        import conhecidos_rapidos as _cr_sala
        # Maratona r7: follow-up de conta na sala
        # do Senhor ("e vezes 3" sobre a ultima
        # resposta) resolve local, igual a porta;
        # antes a sala nao tinha memoria de troca.
        _fu = _cr_sala.followup(texto)
        if _fu and _fu[0] == "conta":
            _resp_fu = _fu[1] + ", Senhor."
            _cr_sala.registrar_troca(texto,
                                     _resp_fu)
            return _resp_fu
        _versao_sala = ""
        try:
            import atualizador as _at_sala
            _versao_sala = str(
                _at_sala.versao_atual() or "")
            if _versao_sala and not \
                    _versao_sala.startswith("v"):
                _versao_sala = "v" + _versao_sala
        except Exception:
            _versao_sala = ""
        _r = _cr_sala.responder(
            texto, versao=_versao_sala)
        if _r:
            _cr_sala.registrar_troca(texto, _r)
            return _r
    except Exception:
        pass
    try:
        import aula_falar as _aula
        # Escolha curta apos a pergunta antiga de
        # foto ("Muse") antes de qualquer identidade.
        escolha = _aula.resposta_escolha_foto(
            texto, _ultima_duka(pasta_dados))
        if escolha:
            if "Mostrado pra Muse" in escolha:
                publicar_ordem_muse(
                    {"arquivo": "(foto da conversa)",
                     "recado": "mostrar pra Muse",
                     "tipo": "mostrar_muse"},
                    pasta_dados)
            return escolha
        ordem = _aula.ordem_pra_muse(texto)
        if ordem:
            publicar_ordem_muse(ordem, pasta_dados)
        foto = _aula.resposta_foto_recado(texto)
        if foto:
            return foto
    except Exception:
        pass
    # Dois pedidos locais juntos primeiro: responde
    # os dois, sem embolar (o local unico pegava so
    # o primeiro tema) e sem cair no cerebro.
    partes = re.split(r"\s+e\s+", str(texto or ""),
                      flags=re.I)
    if len(partes) == 2 and all(
            len(p.split()) >= 2 for p in partes):
        respostas = [resposta_local_tpr(p, pasta_dados)
                     for p in partes]
        if all(respostas) and respostas[0] != \
                respostas[1]:
            return " ".join(respostas)
    local = resposta_local_tpr(texto, pasta_dados)
    if local:
        return local
    try:
        import aula_falar as _aula
        return _aula.resposta_correcao(texto)
    except Exception:
        return None


def _resposta_casa_recursos(texto, pasta_dados=None,
                            subir=True, runner=None):
    """v7.30.3: 'explora a casa', 'atualiza a casa'
    e 've as atualizacoes da casa' na sala sao
    comando conhecido deterministico, sem cerebro
    (antes caiam no cerebro e morriam no 'nao
    consegui pensar'). Ack na hora, resultado
    publicado na sala quando terminar. None = nao
    e comando da casa."""
    try:
        import casa_pagina as _cp_sala
        pedido = _cp_sala.reconhecer(texto)
    except Exception:
        return None
    if not pedido:
        return None
    if pedido.get("negado"):
        return "Beleza, Senhor. Não mexo nisso."
    acao = pedido.get("acao")
    if acao not in ("explorar_casa",
                    "atualizar_casa_pipeline",
                    "atualizacoes"):
        return None
    def _rodar():
        try:
            import casa_recursos as _rec_sala
            if acao == "explorar_casa":
                _ok, texto_r, _d = \
                    _rec_sala.explorar_casa(
                        pasta=pasta_dados)
            elif acao == "atualizacoes":
                _ok, texto_r, _d = \
                    _rec_sala.texto_atualizacoes_casa(
                        pasta=pasta_dados)
            else:
                _ok, texto_r, _d = \
                    _rec_sala.atualizar_casa(
                        pasta=pasta_dados)
        except Exception as exc:
            texto_r = (
                "Tropecei na casa agora, Senhor "
                "(%s) — confesso sem fingir que "
                "fiz." % type(exc).__name__)
        acrescentar_resposta(
            texto_r, de="DUKA",
            pasta_dados=pasta_dados)
        if subir:
            _subir_em_thread(pasta_dados, runner)
    threading.Thread(
        target=_rodar, daemon=True,
        name="duka-casa-recursos-sala").start()
    return ("Olhando a casa, Senhor — um instante. "
            "Te respondo aqui quando terminar.")


def receber_mensagem(dados, responder_fn=None,
                     pasta_dados=None, agora=None,
                     subir=True, runner=None,
                     registrar_fn=None, origem=""):
    """POST /sala (e qualquer entrada direta):
    valida, dedup por id, segredo recusado sem
    vazar, suporte guardado sem resposta comum,
    conversa entregue ao responder_fn (texto sincrono
    vira resposta DUKA na hora; None = assincrono,
    volta por publicar_resposta). Devolve
    {estado, id, resposta?} honesto."""
    if not isinstance(dados, dict):
        return {"estado": "invalida", "id": ""}
    msg_id = str(dados.get("id") or "").strip()
    texto = str(dados.get("texto") or "").strip()
    tipo = str(dados.get("tipo") or "conversa").strip()
    if not msg_id or not texto:
        return {"estado": "invalida", "id": msg_id}
    if tipo not in ("conversa", "suporte",
                    "resposta", "comando",
                    "notificacao"):
        tipo = "conversa"
    de = str(dados.get("de") or "DUDA").upper()
    if de not in ("DUDA", "MUSE"):
        de = "DUDA"
    # So muse publica como MUSE; celular e sempre
    # DUDA (a porta ja da 403 no muse falso, aqui e
    # a segunda trava).
    if de == "MUSE" and origem != "muse":
        return {"estado": "recusada_muse_falso",
                "id": msg_id}
    if origem == "celular":
        de = "DUDA"
    _origem_log = ("muse" if de == "MUSE"
                   or origem == "muse" else "celular")
    _log_sala(msg_id, _origem_log, "recebida",
              pasta_dados=pasta_dados)
    if tipo == "notificacao" and de != "MUSE":
        tipo = "conversa"
    # v7.26.9: seq na chegada de verdade.
    # v7.27.6: pedido da MUSE (treino/ordem dela)
    # tambem entra na fila ordenada — antes furava
    # a vez e a rajada do treino embolava na sala.
    # Publicacao assinada (tipo=resposta) nao e
    # pedido e continua fora da fila.
    if de == "DUDA" or (de == "MUSE"
                        and tipo == "conversa"):
        _ordem_registrar(msg_id)
    mensagem = {
        "id": msg_id,
        "de": de,
        "texto": texto, "tipo": tipo,
        "quando": str(dados.get("quando") or
                      _agora_iso(agora)),
    }
    if de == "MUSE" and tipo == "notificacao":
        # Muse dispara ordem concluida pela sala
        # (v7.30.0); evento fora da lista recusa.
        if texto_limpo(texto) != texto:
            return {"estado": "recusada_segredo",
                    "id": msg_id}
        msg = publicar_notificacao(
            str(dados.get("evento") or
                "ordem-concluida"),
            texto, origem=str(
                dados.get("origem") or "sala"),
            id_msg=msg_id, de="MUSE",
            pasta_dados=pasta_dados, agora=agora,
            subir=subir, runner=runner)
        if msg is None:
            return {"estado": "repetida_ou_evento_"
                    "desconhecido", "id": msg_id}
        return {"estado": "publicada", "id": msg_id,
                "resposta": msg}
    if de == "MUSE" and tipo == "resposta":
        # Muse falando na sala: publica assinado,
        # sem cerebro, sem resposta do DUKA.
        if texto_limpo(texto) != texto:
            return {"estado": "recusada_segredo",
                    "id": msg_id}
        msg = acrescentar_resposta(
            texto, de="MUSE", pasta_dados=pasta_dados,
            agora=agora, id_msg=msg_id,
            quando_iso=mensagem["quando"],
            tipo="resposta")
        if msg is None:
            return {"estado": "repetida", "id": msg_id}
        if subir:
            _subir_em_thread(pasta_dados, runner)
        return {"estado": "publicada", "id": msg_id,
                "resposta": msg}
    if de == "DUDA":
        _registrar_historico(mensagem, pasta_dados)
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        vistos = list(estado.get("vistos") or [])
        repetida = msg_id in vistos
        if not repetida:
            # Marca visto ANTES de processar: cair no meio
            # nao responde duas vezes na volta.
            vistos.append(msg_id)
            estado["vistos"] = vistos[-500:]
        _salvar_estado(estado, pasta_dados)
    if repetida:
        _log_sala(msg_id, _origem_log, "entregue",
                  pasta_dados=pasta_dados)
        _ordem_concluir(msg_id, pasta_dados,
                        subir, runner)
        return {"estado": "repetida", "id": msg_id}
    if texto_limpo(texto) != texto:
        # Segredo: nao guarda, nao repete, nao entrega
        # pra Conversa. Recusa assinada DUKA na sala.
        msg = _ordem_responder(
            msg_id, TEXTO_RECUSA_SEGREDO,
            pasta_dados, subir, runner,
            selo="⬢ resolvi aqui no PC")
        if registrar_fn is not None:
            try:
                registrar_fn(mensagem, False)
            except Exception:
                pass
        return {"estado": "recusada_segredo",
                "id": msg_id, "resposta": msg}
    if tipo == "suporte":
        # SUPORTE: guardado local pro Senhor, avisado
        # pelo tratador/registrar; sem resposta comum
        # fingindo conversa. Resposta volta quando o
        # Senhor mandar "responder tal pessoa".
        _guardar_suporte(mensagem, pasta_dados)
        _log_sala(msg_id, _origem_log, "entregue",
                  pasta_dados=pasta_dados)
        _ordem_concluir(msg_id, pasta_dados,
                        subir, runner)
        if responder_fn is not None:
            try:
                responder_fn(texto, mensagem)
            except Exception:
                pass
        if registrar_fn is not None:
            try:
                registrar_fn(mensagem, False)
            except Exception:
                pass
        return {"estado": "suporte_guardado",
                "id": msg_id}
    resposta_texto = None
    erro = ""
    casa_rec = _resposta_casa_recursos(
        texto, pasta_dados, subir, runner)
    if casa_rec:
        if registrar_fn is not None:
            try:
                registrar_fn(mensagem, True)
            except Exception:
                pass
        msg = _ordem_responder(
            msg_id, casa_rec, pasta_dados,
            subir, runner,
            selo="⬢ resolvi aqui no PC")
        return {"estado": "respondida", "id": msg_id,
                "resposta": msg, "erro": ""}
    local_tpr = _resposta_aula(texto, pasta_dados)
    if local_tpr:
        if registrar_fn is not None:
            try:
                registrar_fn(mensagem, True)
            except Exception:
                pass
        msg = _ordem_responder(
            msg_id, local_tpr, pasta_dados,
            subir, runner,
            selo="⬢ resolvi aqui no PC")
        return {"estado": "respondida", "id": msg_id,
                "resposta": msg, "erro": ""}
    comodo_foto = reconhecer_pedido_foto(texto)
    if comodo_foto:
        registrar_pedido_pendente(
            mensagem, comodo_foto, pasta_dados)
        # Pedido de foto da sala/quarto na sala:
        # deterministico, confere snapshot atual e
        # aponta pra aba Casa (app nao mostra anexo
        # na conversa). Registra igual.
        try:
            resposta_texto = responder_pedido_foto(
                comodo_foto, pasta_dados=pasta_dados)
        except Exception as exc:
            erro = re.sub(r"\s+", " ",
                          str(exc))[:160]
            resposta_texto = (
                "Tropecei buscando a foto agora, "
                "Senhor — confesso sem fingir imagem.")
        if registrar_fn is not None:
            try:
                registrar_fn(mensagem, True)
            except Exception:
                pass
        msg = _ordem_responder(
            msg_id, resposta_texto, pasta_dados,
            subir, runner,
            selo="⬢ resolvi aqui no PC")
        limpar_pedido_pendente(msg_id, pasta_dados)
        return {"estado": "respondida", "id": msg_id,
                "resposta": msg, "erro": erro}
    if responder_fn is not None:
        try:
            resposta_texto = responder_fn(texto, mensagem)
        except Exception as exc:
            erro = re.sub(r"\s+", " ",
                          str(exc))[:160]
    if registrar_fn is not None:
        try:
            registrar_fn(mensagem, bool(resposta_texto))
        except Exception:
            pass
    if resposta_texto:
        msg = _ordem_responder(
            msg_id, resposta_texto, pasta_dados,
            subir, runner)
        return {"estado": "respondida", "id": msg_id,
                "resposta": msg, "erro": erro}
    if responder_fn is None or erro:
        # ninguem vai responder depois: libera a vez
        _ordem_concluir(msg_id, pasta_dados,
                        subir, runner)
    # Entregue ao tratador (resposta assincrona
    # fecha o log ao publicar) ou aceita sem
    # tratador: estado honesto e entregue.
    _log_sala(msg_id, _origem_log, "entregue",
              pasta_dados=pasta_dados)
    return {"estado": "aceita", "id": msg_id,
            "erro": erro}


def _guardar_suporte(mensagem, pasta_dados=None):
    with _LOCK:
        estado = carregar_estado(pasta_dados)
        suportes = list(estado.get("suportes") or [])
        if any(str(s.get("id")) == str(mensagem.get("id"))
               for s in suportes if isinstance(s, dict)):
            return False
        suportes.append({
            "id": str(mensagem.get("id") or ""),
            "de": str(mensagem.get("de") or "DUDA"),
            "texto": str(mensagem.get("texto") or ""),
            "quando": str(mensagem.get("quando") or ""),
            "respondido": False})
        estado["suportes"] = suportes[-100:]
        _salvar_estado(estado, pasta_dados)
        return True


def _subir_em_thread(pasta_dados=None, runner=None):
    # POST /sala nao espera rclone: resposta local ja
    # vale pro GET; correio/Drive sobem atras.
    threading.Thread(
        target=lambda: subir_respostas(
            pasta_dados=pasta_dados, runner=runner),
        daemon=True, name="duka-sala-subir").start()
