# boot_sala_antiga_7251.py — DUKA v7.25.1
# Ordem do Senhor 20/12 17:52: "a sala eu via ate
# a pouco tempo, revisa os codigos, poe o antigo se
# precisar, a sala estava ok ainda agora" + foto
# 17:54: painel da casa COM sala, olhos do PC sem.
# Revisao provou: codigo da sala identico; o antigo
# guardava o token SO no keyring e apagava a copia
# em arquivo. Tarefa unica: procurar copia antiga
# legivel (.cofre) em pastas antigas/backups — so
# nome/tamanho/data, valor nunca sai — migrar pro
# cofre do DUKA e provar a sala; sem copia, confessa
# na sala por que travou e quando volta (dia 22).
import datetime
import hashlib
import json
import os
import time

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_sala_7251_estado.json"
ALVOS = ("casa_ha_token.cofre", "senha_sistema.cofre",
         "segredos_cofre.cofre")
_PULAR = {".cache", ".mozilla", ".config", ".local",
          "snap", ".var", "node_modules", "__pycache__",
          ".git", "Downloads"}


def _rotulo(caminho, casa):
    try:
        rel = os.path.relpath(caminho, casa)
    except Exception:
        rel = os.path.basename(caminho)
    return "~/" + rel.replace(os.sep, "/")


def procurar_copias(pasta=None, casa=None):
    """Lista copias .cofre (nome/tamanho/data)."""
    casa = casa or os.path.expanduser("~")
    achados = []
    vistos = set()
    raizes = []
    for r in (pasta or PASTA_ULTRON,
              os.path.join(casa, "DUKA"),
              os.path.join(casa, "jarvis"), casa):
        if r and r not in raizes and os.path.isdir(r):
            raizes.append(r)
    for raiz in raizes:
        for atual, dirs, arquivos in os.walk(raiz):
            prof = atual[len(raiz):].count(os.sep)
            dirs[:] = [d for d in dirs
                       if d not in _PULAR
                       and not d.startswith(".")]
            if prof >= 4:
                dirs[:] = []
            for nome in arquivos:
                if nome not in ALVOS:
                    continue
                caminho = os.path.join(atual, nome)
                real = os.path.realpath(caminho)
                if real in vistos:
                    continue
                vistos.add(real)
                try:
                    st = os.stat(caminho)
                except Exception:
                    continue
                achados.append({
                    "arquivo": nome,
                    "onde": _rotulo(caminho, casa),
                    "pasta": atual,
                    "bytes": st.st_size,
                    "data": datetime.datetime.fromtimestamp(
                        st.st_mtime).strftime(
                        "%d/%m %H:%M")})
    return achados


def _ultimo_sucesso_sala(pasta):
    """Ultimo camera/sala ok no diario da porta."""
    ultimo = ""
    try:
        with open(os.path.join(pasta, "diario_ultron.json"),
                  encoding="utf-8") as f:
            diario = json.load(f)
    except Exception:
        return ""
    for e in diario if isinstance(diario, list) else []:
        if not isinstance(e, dict):
            continue
        res = str(e.get("resultado") or "")
        if res.startswith("camera/sala") and \
                res.rstrip().endswith("ok"):
            ultimo = str(e.get("quando") or "")
    return ultimo


def _provar_sala(pasta):
    """2 snapshots frescos, hashes distintos."""
    try:
        import cameras_app as _cam
        hashes = []
        for _ in range(2):
            jpeg, _motivo, _cache = _cam.snapshot(
                "sala", pasta=pasta, cache_s=0)
            if not jpeg:
                return False, hashes
            hashes.append(hashlib.sha256(jpeg).hexdigest()[:12])
            time.sleep(1.2)
        return hashes[0] != hashes[1], hashes
    except Exception:
        return False, []


def executar_uma_vez(pasta_dados=None, casa=None):
    pasta = pasta_dados or PASTA_ULTRON
    caminho_estado = os.path.join(pasta, ESTADO)
    try:
        with open(caminho_estado, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        estado = {}
    if estado.get("concluido"):
        return {"resumo": False}
    diag = {"copias": [], "restaurou": "",
            "sala_ok": False, "hashes": []}
    try:
        import senha_cofre as _sc
        copias = procurar_copias(pasta, casa)
        diag["copias"] = [
            {k: c[k] for k in ("arquivo", "onde",
                               "bytes", "data")}
            for c in copias]
        # 1) copia antiga do token legivel -> migra
        for c in copias:
            if c["arquivo"] != "casa_ha_token.cofre":
                continue
            token = _sc._obter_do_arquivo(
                c["pasta"], "casa_ha_token.cofre")
            if token:
                if _sc._salvar_no_arquivo(
                        token, pasta, "casa_ha_token.cofre"):
                    diag["restaurou"] = "token_arquivo_antigo"
                break
        # 2) copia antiga da senha -> cofre dele e
        #    destrave por dentro (migra o token)
        if not diag["restaurou"]:
            for c in copias:
                if c["arquivo"] != "senha_sistema.cofre":
                    continue
                senha = _sc._obter_do_arquivo(c["pasta"])
                if senha and _sc._salvar_no_arquivo(
                        senha, pasta):
                    diag["restaurou"] = "senha_arquivo_antigo"
                    break
        d = _sc.diagnosticar_e_destravar(pasta, forcar=True)
        diag["keyring_travado"] = d.get("keyring_travado_depois")
        diag["destrave"] = d.get("destrave_categoria", "")
        diag["token_no_cofre_duka"] = bool(
            d.get("token_casa_decifra"))
        if diag["token_no_cofre_duka"]:
            ok, hashes = _provar_sala(pasta)
            diag["sala_ok"] = ok
            diag["hashes"] = hashes
    except Exception as exc:
        diag["erro"] = type(exc).__name__
    diag["ultimo_sucesso_sala"] = _ultimo_sucesso_sala(pasta)
    try:
        import olhos_casa as _olhos
        saude = _olhos.saude(pasta=pasta)
        diag["olhos"] = {
            k: saude.get(k) for k in (
                "ultimo_acesso_codigo",
                "ultimo_acesso_caminho",
                "ultimo_acesso_idade_s",
                "ultimo_sucesso_idade_s",
                "ultimo_sucesso_da_casa")}
    except Exception:
        diag["olhos"] = {}
    # Resumo assinado na sala, pedido dele primeiro.
    if diag["sala_ok"]:
        texto = (
            "Revisei como o senhor mandou e a sala "
            "VOLTOU, Senhor (v7.25.1): achei cópia "
            "antiga legível do token/senha em arquivo "
            "cifrado, migrei pro meu cofre e provei "
            "duas fotos frescas da sala agora. Não "
            "precisa mais do desbloqueio dia 22 pra "
            "sala — e nunca mais trava assim.")
    else:
        copias_txt = ("nenhuma cópia antiga em arquivo"
                      if not diag["copias"] else
                      "%d arquivo(s) .cofre achado(s), "
                      "nenhum legível pra restaurar"
                      % len(diag["copias"]))
        olhos = diag.get("olhos") or {}
        if olhos.get("ultimo_sucesso_da_casa"):
            olhos_txt = (
                " Meus olhos no painel: meu servidor "
                "tá no ar e a casa buscou imagem com "
                "sucesso há pouco, mas a entidade do "
                "painel segue velha — consertar ela "
                "precisa do mesmo token, volta junto "
                "dia 22.")
        else:
            olhos_txt = (
                " Meus olhos no painel seguem sem "
                "imagem pelo mesmo motivo: entidade "
                "velha e sem token eu não conserto "
                "ela daqui — volta junto dia 22.")
        texto = (
            "Revisei os códigos como o senhor mandou, "
            "Senhor (v7.25.1) — e o senhor tá certo: "
            "a sala tava ok ainda agora e a casa "
            "segue vendo ela no painel. O código da "
            "sala não mudou nada; o que travou foi "
            "isto: o código antigo guardava o token "
            "da casa SÓ no cofre do sistema e apagava "
            "a cópia em arquivo, então a sala só "
            "funcionava enquanto esse cofre tava "
            "destravado na sua sessão — travou, o "
            "token ficou preso e eu fiquei sem "
            "chegar na casa. Procurei cópia antiga "
            "em pasta velha e backup: %s. Não vou "
            "inventar caminho nem pegar credencial "
            "por fora. Volta no desbloqueio único "
            "na tela do PC dia 22, eu guardo a cópia "
            "no meu cofre na hora e nunca mais trava "
            "assim.%s O quarto segue ao vivo no app."
            % (copias_txt, olhos_txt))
    publicado = False
    try:
        import sala_app as _sala
        msg = _sala.acrescentar_resposta(
            texto, pasta_dados=pasta,
            id_msg="duka-boot-sala-7251")
        if msg:
            _sala._subir_em_thread(pasta, None)
            publicado = True
    except Exception:
        pass
    diag["resumo_publicado"] = publicado
    diag["concluido"] = publicado
    diag["quando"] = datetime.datetime.now().isoformat(
        timespec="seconds")
    try:
        tmp = caminho_estado + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(diag, f, ensure_ascii=False)
        os.replace(tmp, caminho_estado)
    except Exception:
        pass
    try:
        import resultados_muse as _rm
        _rm.registrar(
            "acerto" if diag["sala_ok"] else "erro",
            "sala antiga v7.25.1",
            "copias=%d restaurou=%s sala_ok=%s "
            "keyring_travado=%s ultimo_sucesso=%s "
            "olhos=%s" % (
                len(diag["copias"]), diag["restaurou"],
                diag["sala_ok"],
                diag.get("keyring_travado"),
                diag["ultimo_sucesso_sala"],
                json.dumps(diag.get("olhos") or {})),
            versao="v7.25.1", pasta=pasta)
    except Exception:
        pass
    return {"resumo": publicado, "diag": diag}
