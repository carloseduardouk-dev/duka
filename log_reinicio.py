# log_reinicio.py — Ultron v7.9.3 (base v7.9.2)
# v7.9.3: relatorio de erro aceita "detalhes"
# (lista curta sanitizada linha a linha, ex.:
# tentativas do /print do PC com ferramenta/
# codigo/stderr resumido/ambiente sem valores).
# Dedup/cooldown de sempre, sem imagem/segredo.
# v7.5.2 (pedido do Senhor): alem do reinicio, erro
# em tempo real (TV/camera/cerebro/atualizacao/tela)
# vira relatorio curto e honesto pra Muse no mesmo
# correio: tentou/aconteceu/causa possivel/versao/
# hora, sanitizado, 1 por episodio (dedup/cooldown
# 6h), pendente sem rede, retencao limitada, frase
# curta so na primeira vez e Diario honesto.
# v7.4.9: secao Auto-reparo no relatorio (ideias
# surrupiadas com credito, auto_reparo.py; correcao
# so com confirmacao dele, sem codigo externo).
# Ao reiniciar/atualizar e voltar: relatorio curto pra
# Muse no correio Dropbox (rclone ja usado), 1 por evento,
# sem travar a abertura. Sanitizacao obrigatoria: linha
# com segredo/documento/caminho sensivel sai inteira.
# Falha de envio = pendente local, tenta depois, sem spam.

import hashlib
import json
import os
import re
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "log_reinicio_estado.json"
MAX_LOGS = 20
MAX_LINHAS = 30

_DOC_RE = re.compile(
    r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")
_CAMINHO_RE = re.compile(
    r"(/home/[^/\s]+|/root|C:\\\\Users\\\\[^\\\\\s]+)")


def sanitizar_linha(linha):
    """Linha limpa ou '' (removida na duvida)."""
    texto = " ".join(str(linha or "").split())[:200]
    if not texto:
        return ""
    if _DOC_RE.search(texto) or _CAMINHO_RE.search(texto):
        return ""
    try:
        import segredo_conversa as _sc
        if _sc.detectar(texto) is not None:
            return ""
        if _sc.mascarar_texto(texto) != texto:
            return ""
    except Exception:
        pass
    try:
        import correio as _correio
        if not _correio.linha_segura(texto):
            return ""
    except Exception:
        pass
    return texto


def sanitizar_linhas(linhas):
    limpas = []
    for linha in list(linhas or [])[:MAX_LINHAS]:
        limpa = sanitizar_linha(linha)
        if limpa:
            limpas.append(limpa)
    return limpas


def gerar_relatorio(evento, agora=None):
    """Texto markdown curto, so eventos reais recebidos."""
    evento = evento or {}
    agora = agora or datetime.now()
    acertos = sanitizar_linhas(evento.get("acertos"))
    erros = sanitizar_linhas(evento.get("erros"))
    linhas = [
        "# Log de reinício do Ultron (pra Muse)",
        "",
        "- Quando: %s" % agora.strftime("%d/%m/%Y %H:%M"),
        "- Tipo: %s" % sanitizar_linha(
            evento.get("tipo") or "reinício"),
    ]
    if evento.get("versao_anterior"):
        linhas.append("- Versão anterior: %s"
                      % sanitizar_linha(
                          evento["versao_anterior"]))
    if evento.get("versao_nova"):
        linhas.append("- Versão nova: %s"
                      % sanitizar_linha(evento["versao_nova"]))
    if evento.get("abertura_ms"):
        try:
            linhas.append("- Abertura: %.1f s"
                          % (float(evento["abertura_ms"])
                             / 1000.0))
        except Exception:
            pass
    linhas += ["", "## Acertos"]
    linhas += ["- " + a for a in acertos] or \
        ["- (nenhum registrado)"]
    linhas += ["", "## Erros"]
    linhas += ["- " + e for e in erros] or \
        ["- (nenhum registrado)"]
    linhas += ["", "## Auto-reparo"]
    try:
        import auto_reparo as _ar_log
        linhas.append("- " + sanitizar_linha(
            _ar_log.linha_log_reinicio()))
    except Exception:
        linhas.append(
            "- Auto-reparo: correcao so com "
            "confirmacao do Senhor.")
    linhas += ["", "Sem segredos, sem conversa, sem fotos."]
    return "\n".join(linhas) + "\n"


def _chave_evento(evento, agora):
    base = "|".join(str(evento.get(k) or "") for k in (
        "tipo", "versao_anterior", "versao_nova",
        "origem"))
    base += "|" + agora.strftime("%Y%m%d%H%M")
    return hashlib.sha256(base.encode("utf-8")).hexdigest()[:16]


def _caminho_estado(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA, ARQUIVO_ESTADO)


def _carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def _salvar_estado(estado, pasta_dados=None):
    try:
        destino = _caminho_estado(pasta_dados)
        tmp = destino + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, destino)
        return True
    except Exception:
        return False


def _pasta_correio(pasta_dados=None):
    import correio as _correio
    return _correio.pasta_correio(pasta_dados)


def _retencao(pasta):
    try:
        logs = sorted(
            n for n in os.listdir(pasta)
            if n.startswith("log-reinicio-ultron-")
            and n.endswith(".md"))
        for nome in logs[:-MAX_LOGS]:
            try:
                os.remove(os.path.join(pasta, nome))
            except Exception:
                pass
    except Exception:
        pass


def _sincronizar(pasta_dados=None, runner=None,
                 caminho_rclone=None):
    import correio as _correio
    rodar = runner or _correio._rodar
    rclone, remoto, erro = _correio.detectar_remoto(
        runner=runner, caminho_rclone=caminho_rclone)
    if erro:
        return False, "correio indisponível"
    pasta = _pasta_correio(pasta_dados)
    ok, _detalhe = _correio._copiar(rodar, [
        rclone, "copy", pasta,
        "%s:%s" % (remoto, _correio.PASTA_REMOTA),
        "--include", "log-reinicio-ultron-*.md",
        "--include", "erro-ultron-*.md",
        "--transfers", "2", "--checkers", "2",
        "--timeout", "30s"])
    return ok, ("" if ok else "envio falhou")


def registrar_e_enviar(evento, agora=None, pasta_dados=None,
                       runner=None, caminho_rclone=None,
                       sincronizar=True):
    """Grava o log sanitizado e tenta enviar. Dedup por
    evento+minuto. Devolve dict {ok, enviado, arquivo,
    duplicado, pendente}. Nunca levanta."""
    agora = agora or datetime.now()
    resultado = {"ok": False, "enviado": False,
                 "arquivo": "", "duplicado": False,
                 "pendente": False}
    try:
        estado = _carregar_estado(pasta_dados)
        chave = _chave_evento(evento or {}, agora)
        if chave in (estado.get("enviados") or []) or \
                chave in (estado.get("registrados") or []):
            resultado["duplicado"] = True
            resultado["ok"] = True
            return resultado
        pasta = _pasta_correio(pasta_dados)
        os.makedirs(pasta, exist_ok=True)
        nome = "log-reinicio-ultron-%s.md" % \
            agora.strftime("%Y%m%d-%H%M%S")
        caminho = os.path.join(pasta, nome)
        texto = gerar_relatorio(evento, agora)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(texto)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, caminho)
        _retencao(pasta)
        resultado["arquivo"] = nome
        resultado["ok"] = True
        registrados = (estado.get("registrados") or [])[-49:]
        registrados.append(chave)
        estado["registrados"] = registrados
        pendentes = list(estado.get("pendentes") or [])
        if nome not in pendentes:
            pendentes.append(nome)
        estado["pendentes"] = pendentes[-MAX_LOGS:]
        _salvar_estado(estado, pasta_dados)
        if sincronizar:
            enviado, _erro = _sincronizar(
                pasta_dados, runner, caminho_rclone)
            if enviado:
                estado = _carregar_estado(pasta_dados)
                estado["pendentes"] = []
                enviados = (estado.get("enviados")
                            or [])[-49:]
                enviados.append(chave)
                estado["enviados"] = enviados
                _salvar_estado(estado, pasta_dados)
                resultado["enviado"] = True
            else:
                resultado["pendente"] = True
        else:
            resultado["pendente"] = True
        return resultado
    except Exception:
        return resultado


def tentar_pendentes(pasta_dados=None, runner=None,
                     caminho_rclone=None):
    """Reenvia pendentes sem gerar log novo nem spam."""
    estado = _carregar_estado(pasta_dados)
    if not (estado.get("pendentes") or []):
        return {"ok": True, "enviado": False,
                "pendente": False}
    try:
        enviado, _erro = _sincronizar(
            pasta_dados, runner, caminho_rclone)
    except Exception:
        enviado = False
    if enviado:
        estado["pendentes"] = []
        _salvar_estado(estado, pasta_dados)
    return {"ok": True, "enviado": bool(enviado),
            "pendente": not enviado}


# ---------------- erros em tempo real (v7.5.2) --
# Pedido do Senhor: o Ultron enxerga os proprios erros
# e manda pra Muse no correio pra ela corrigir. Mesmo
# caminho do log de reinicio (pasta do correio + rclone
# pro Dropbox /Ultron-Correio/), estendido pra falha em
# tempo real: TV, camera, cerebro, atualizacao recusada,
# excecao numa tela. 1 relatorio por episodio: mesmo erro
# dentro do cooldown so conta repeticao, nao spamma nem
# repete a frase. Sem rede: fica pendente e o
# tentar_pendentes() de sempre envia depois. Retencao
# limitada. Sanitizado: sem segredo/token/codigo de
# pareamento/conversa/foto — linha duvidosa sai inteira.

MAX_ERROS = 20
COOLDOWN_ERRO_S = 6 * 3600
FRASE_ERRO_ENVIADO = "Mandei o erro pra Muse no correio, Senhor."
FRASE_ERRO_PENDENTE = ("Guardei o erro pra mandar pra Muse "
                       "quando a rede voltar, Senhor.")

_CODIGO_PAREAMENTO_RE = re.compile(
    r"\b(codigo|código|pairing|pareamento)\b[^\d]{0,12}\d{6}\b",
    re.IGNORECASE)


def _sanitizar_erro(texto):
    """Linha de erro limpa ou '' (na duvida, fora). Alem
    da sanitizacao de sempre, codigo de pareamento de
    6 digitos citado como codigo derruba a linha."""
    limpa = sanitizar_linha(texto)
    if not limpa or _CODIGO_PAREAMENTO_RE.search(limpa):
        return ""
    return limpa


def _versao_atual_curta():
    try:
        with open(os.path.join(PASTA, "versao_atual.txt"),
                  encoding="utf-8") as f:
            return f.read().strip()[:20]
    except Exception:
        return ""


def gerar_relatorio_erro(erro, agora=None, repeticoes=0):
    """Markdown curto e honesto: tentou, aconteceu,
    causa possivel (sem certeza inventada), versao, hora."""
    erro = erro or {}
    agora = agora or datetime.now()
    area = _sanitizar_erro(erro.get("area") or "geral") \
        or "geral"
    linhas = [
        "# Erro do Ultron (pra Muse corrigir)",
        "",
        "- Quando: %s" % agora.strftime("%d/%m/%Y %H:%M"),
        "- Versão: %s" % (_sanitizar_erro(
            erro.get("versao") or _versao_atual_curta())
            or "não lida"),
        "- Área: %s" % area,
        "- Tentou: %s" % (_sanitizar_erro(
            erro.get("tentou")) or "(não registrado)"),
        "- Aconteceu: %s" % (_sanitizar_erro(
            erro.get("aconteceu")) or "(não registrado)"),
        "- Causa possível (sem certeza): %s" % (
            _sanitizar_erro(erro.get("causa_possivel"))
            or "não identificada"),
    ]
    if repeticoes and int(repeticoes) > 1:
        linhas.append(
            "- Repetiu %d vezes desde o último relatório "
            "desse mesmo erro." % int(repeticoes))
    detalhes = []
    for linha in list(erro.get("detalhes") or [])[:14]:
        limpa = _sanitizar_erro(linha)
        if limpa:
            detalhes.append(limpa)
    if detalhes:
        linhas += ["", "## Detalhes"]
        linhas += ["- " + d for d in detalhes]
    linhas += ["",
               "Sem segredos, sem conversa, sem fotos, "
               "sem código de pareamento."]
    return "\n".join(linhas) + "\n"


def _chave_erro(erro):
    """Impressao do erro sem numeros (IP/porta/hora nao
    criam episodio novo do mesmo erro)."""
    base = "|".join(
        re.sub(r"\d+", "#", str((erro or {}).get(k) or ""))
        .lower()
        for k in ("area", "tentou", "aconteceu"))
    return hashlib.sha256(
        base.encode("utf-8")).hexdigest()[:16]


def _retencao_erros(pasta):
    try:
        logs = sorted(
            n for n in os.listdir(pasta)
            if n.startswith("erro-ultron-")
            and n.endswith(".md"))
        for nome in logs[:-MAX_ERROS]:
            try:
                os.remove(os.path.join(pasta, nome))
            except Exception:
                pass
    except Exception:
        pass


def _diario_padrao(titulo, motivo):
    """Diario honesto do envio (modo_vivo), best effort:
    nunca derruba o relatorio."""
    try:
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        motor = servico.motor if servico is not None \
            else _mv.MotorModoVivo()
        motor.registrar(
            "erro_correio", titulo, motivo=motivo,
            origem="log_reinicio")
    except Exception:
        pass


def registrar_erro_e_enviar(erro, agora=None,
                            pasta_dados=None, runner=None,
                            caminho_rclone=None,
                            sincronizar=True, diario=None,
                            cooldown_s=COOLDOWN_ERRO_S):
    """Grava o relatorio sanitizado e tenta enviar pelo
    correio. Dedup/cooldown por impressao do erro: o
    mesmo erro dentro do cooldown so conta repeticao
    (sem arquivo novo, sem frase repetida). Sem rede:
    pendente, tentar_pendentes() envia depois.
    Devolve {ok, enviado, pendente, duplicado, arquivo,
    frase, repeticoes}. Nunca levanta."""
    agora = agora or datetime.now()
    resultado = {"ok": False, "enviado": False,
                 "pendente": False, "duplicado": False,
                 "arquivo": "", "frase": "",
                 "repeticoes": 0}
    try:
        estado = _carregar_estado(pasta_dados)
        erros = estado.get("erros")
        if not isinstance(erros, dict):
            erros = {}
        chave = _chave_erro(erro)
        anterior = erros.get(chave) or {}
        ultimo = anterior.get("ultimo_ts") or 0
        repeticoes = int(anterior.get("vezes") or 0) + 1
        resultado["repeticoes"] = repeticoes
        if ultimo and agora.timestamp() - float(ultimo) \
                < float(cooldown_s):
            anterior["vezes"] = repeticoes
            erros[chave] = anterior
            estado["erros"] = erros
            _salvar_estado(estado, pasta_dados)
            resultado["ok"] = True
            resultado["duplicado"] = True
            return resultado
        pasta = _pasta_correio(pasta_dados)
        os.makedirs(pasta, exist_ok=True)
        area = re.sub(r"[^a-z0-9_-]", "",
                      str((erro or {}).get("area")
                          or "geral").lower())[:20] \
            or "geral"
        nome = "erro-ultron-%s-%s.md" % (
            agora.strftime("%Y%m%d-%H%M%S"), area)
        caminho = os.path.join(pasta, nome)
        texto = gerar_relatorio_erro(
            erro, agora, repeticoes=repeticoes)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(texto)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, caminho)
        _retencao_erros(pasta)
        resultado["arquivo"] = nome
        resultado["ok"] = True
        erros[chave] = {"ultimo_ts": agora.timestamp(),
                        "vezes": repeticoes,
                        "arquivo": nome}
        # Estado limitado: so as impressoes recentes.
        if len(erros) > 50:
            recentes = sorted(
                erros.items(),
                key=lambda kv: kv[1].get("ultimo_ts") or 0)
            erros = dict(recentes[-50:])
        estado["erros"] = erros
        pendentes = list(estado.get("pendentes") or [])
        if nome not in pendentes:
            pendentes.append(nome)
        estado["pendentes"] = pendentes[-MAX_LOGS:]
        _salvar_estado(estado, pasta_dados)
        enviado = False
        if sincronizar:
            enviado, _erro = _sincronizar(
                pasta_dados, runner, caminho_rclone)
        if enviado:
            estado = _carregar_estado(pasta_dados)
            # A copia leva todos os relatorios da
            # pasta: pendente antigo tambem subiu.
            estado["pendentes"] = []
            _salvar_estado(estado, pasta_dados)
            resultado["enviado"] = True
            resultado["frase"] = FRASE_ERRO_ENVIADO
        else:
            resultado["pendente"] = True
            resultado["frase"] = FRASE_ERRO_PENDENTE
        try:
            import erros_muse as _em
            _em.enfileirar(
                "erro na area %s" % area,
                str((erro or {}).get("aconteceu")
                    or (erro or {}).get("tentou")
                    or "erro"),
                detalhes=[str((erro or {}).get(
                    "causa_possivel") or "")],
                pasta=pasta_dados, agora=agora)
        except Exception:
            pass
        titulo = ("Mandei um erro pra Muse no correio"
                  if enviado else
                  "Guardei um erro pra Muse no correio "
                  "(pendente, sem rede)")
        motivo = "area %s; arquivo %s" % (area, nome)
        try:
            (diario or _diario_padrao)(titulo, motivo)
        except Exception:
            pass
        return resultado
    except Exception:
        return resultado


def relatar_erro_async(erro, ao_terminar=None):
    """Ponto unico dos ganchos automaticos (TV/camera/
    cerebro/tela/atualizacao): thread curta, nunca
    trava quem chamou, nunca levanta. ULTRON_RELATAR_
    ERROS=0 desliga (teste/smoke sem efeito colateral).
    ao_terminar(resultado) roda na thread — quem chama
    volta pra UI pelo sinal dele."""
    if os.environ.get("ULTRON_RELATAR_ERROS") == "0":
        return None
    import threading

    def _rodar():
        try:
            resultado = registrar_erro_e_enviar(erro)
        except Exception:
            resultado = {"ok": False, "frase": ""}
        if ao_terminar is not None:
            try:
                ao_terminar(resultado)
            except Exception:
                pass

    fio = threading.Thread(
        target=_rodar, daemon=True,
        name="ultron-erro-correio")
    fio.start()
    return fio
