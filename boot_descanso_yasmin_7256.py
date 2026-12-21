# boot_descanso_yasmin_7256.py — DUKA v7.25.8
# Ordem do Senhor 20/12 19:03 + 19:59: papel
# de parede do descanso alternando as seis
# fotos da Yasmin. As fotos vem pelo correio
# (descanso-yasmin/yasmin1.jpg..yasmin6.jpg,
# preparadas pela Muse do album dele); aqui so
# baixo, instalo na casa pelo terminal fechado
# e aponto o descanso pro rodizio. Foto de
# familia: so na casa dele, nunca publica.
# Concluido = silencio pra sempre; falhou =
# tenta de novo no proximo boot, sem spam.
import json
import os
import urllib.request

PASTA_ULTRON = os.path.dirname(
    os.path.abspath(__file__))
ESTADO = "boot_descanso_yasmin_7258_estado.json"
FOTOS = ("yasmin1", "yasmin2", "yasmin3",
         "yasmin4", "yasmin5", "yasmin6")


def _estado(pasta):
    try:
        with open(os.path.join(pasta, ESTADO),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) \
            else {}
    except Exception:
        return {}


def _gravar_estado(pasta, dados):
    try:
        with open(os.path.join(pasta, ESTADO), "w",
                  encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
    except Exception:
        pass


def _conferir_http(base, nome):
    try:
        req = urllib.request.Request(
            base.rstrip("/")
            + "/local/descanso/%s.jpg" % nome)
        with urllib.request.urlopen(
                req, timeout=8) as r:
            dados = r.read(64)
            return r.status, len(dados)
    except Exception as exc:
        return getattr(exc, "code", 0) or 0, 0


def executar_uma_vez(pasta_dados=None):
    pasta = pasta_dados or PASTA_ULTRON
    if _estado(pasta).get("concluido"):
        return ""
    try:
        import casa_ha as _ha
        import correio as _correio
        import terminal_casa as _term
        cfg = _ha.carregar_config(pasta) or {}
        cliente = _ha.ClienteHA(cfg)
        host = cliente.host
        base = (getattr(cliente, "url", "")
                or cfg.get("url_ha")
                or _ha.URL_PADRAO)
        # 1) fotos do correio pra pasta local:
        # copyto so das seis (caixa inteira
        # estourava o tempo do rclone).
        import subprocess as _sp
        pasta_fotos = os.path.join(
            _correio.pasta_correio(pasta),
            "descanso-yasmin")
        os.makedirs(pasta_fotos, exist_ok=True)
        rclone, remoto, erro_r = \
            _correio.detectar_remoto()
        if erro_r:
            _gravar_estado(pasta, {
                "ultimo_erro": "sem rclone/remoto"})
            return ""
        for nome in FOTOS:
            destino = os.path.join(
                pasta_fotos, nome + ".jpg")
            if os.path.exists(destino) and \
                    os.path.getsize(destino) > 20000:
                continue
            r = _sp.run(
                [rclone, "copyto",
                 "%s:%s/descanso-yasmin/%s.jpg"
                 % (remoto, _correio.PASTA_REMOTA,
                    nome),
                 destino, "--timeout", "30s"],
                capture_output=True, text=True,
                timeout=60)
            if r.returncode != 0:
                _gravar_estado(pasta, {
                    "ultimo_erro":
                    "copyto %s rc=%s"
                    % (nome, r.returncode)})
                return ""
        dados_fotos = {}
        for nome in FOTOS:
            caminho = os.path.join(
                pasta_fotos, nome + ".jpg")
            try:
                with open(caminho, "rb") as f:
                    dados = f.read()
            except Exception:
                dados = b""
            if len(dados) < 20000 or \
                    dados[:2] != b"\xff\xd8":
                _gravar_estado(pasta, {
                    "ultimo_erro":
                    "foto %s invalida %d bytes"
                    % (nome, len(dados))})
                return ""
            dados_fotos[nome] = dados
        # 2) instala fotos + pagina do rodizio.
        for nome in FOTOS:
            ok, _det = _term.instalar_fundo_descanso(
                host, nome, dados_fotos[nome],
                pasta=pasta)
            if not ok:
                _gravar_estado(pasta, {
                    "ultimo_erro":
                    "instalar %s: %s"
                    % (nome, _det)})
                return ""
        ok, _det = _term.instalar_fundo_descanso(
            host, "fundo", _term._HTML_FUNDO,
            pasta=pasta)
        if not ok:
            return ""
        # 3) confere imagem alcancavel na casa.
        for nome in FOTOS:
            status, _n = _conferir_http(base, nome)
            if status != 200:
                _gravar_estado(pasta, {
                    "ultimo_erro":
                    "http %s status %s base %s"
                    % (nome, status, base)})
                return ""
        # 4) aponta o descanso pro rodizio.
        ok, _det = _term.aplicar_descanso_grupo(
            host, "yasmin", pasta=pasta)
        if not ok:
            _gravar_estado(pasta, {
                "ultimo_erro":
                "aplicar: %s" % _det})
            return ""
        # 5) estado: vigia do clima nao sobrescreve.
        try:
            import casa_painel as _painel
            estado = _painel._ler_estado_descanso(
                pasta)
            estado.update({
                "fundo_conjunto": "yasmin",
                "fundo_ativo": True})
            _painel._gravar(
                _painel.ARQUIVO_DESCANSO,
                estado, pasta)
        except Exception:
            pass
        _gravar_estado(pasta, {"concluido": True})
        return (
            "Descanso com as fotos da Yasmin, "
            "Senhor: as seis alternando a cada "
            "minuto atrás do relógio, conferidas "
            "na casa. Pra voltar ao clima diz "
            "'volta o fundo do clima no descanso'.")
    except Exception as exc:
        _gravar_estado(pasta, {
            "ultimo_erro": "excecao %s"
            % type(exc).__name__})
        return ""
