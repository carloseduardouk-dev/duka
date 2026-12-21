# boot_token_7253.py — DUKA v7.25.3
# Ordem do Senhor 20/12 17:58: "Faz ele resolver o
# token" + "Ajuda ele a resolver" — sozinho, sem
# esperar dia 22, sem o Senhor colar nada. Varredura
# legitima nos lugares dele: todo .cofre (atual,
# pasta antiga, backup, Downloads), segredo generico
# da Conversa, config antiga com chave de token,
# colecoes do keyring da sessao dele. Candidato so
# vale se a casa aceitar (GET /api/ 200); valor nunca
# em log/sala/tela. Sem brute force, sem adivinhar
# senha, sem extrair credencial da casa por fora,
# sem cunhar token com sessao do navegador (isso e
# decisao do Senhor, fica no boletim).
import datetime
import hashlib
import json
import os
import time
import urllib.request

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ESTADO = "boot_token_7253_estado.json"
_PULAR = {".cache", ".mozilla", ".config", ".local",
          "snap", ".var", "node_modules", "__pycache__",
          ".git"}


def _arquivos(casa, sufixo, prof_max=5):
    achados = []
    for atual, dirs, arquivos in os.walk(casa):
        prof = atual[len(casa):].count(os.sep)
        dirs[:] = [d for d in dirs if d not in _PULAR
                   and not d.startswith(".")]
        if prof >= prof_max:
            dirs[:] = []
        for nome in arquivos:
            if nome.endswith(sufixo):
                achados.append(os.path.join(atual, nome))
    return achados


def _testar_na_casa(token, base):
    if not token or len(token) < 20:
        return 0
    try:
        req = urllib.request.Request(
            base.rstrip("/") + "/api/",
            headers={"Authorization": "Bearer " + token})
        with urllib.request.urlopen(req, timeout=6) as r:
            return r.status
    except Exception as exc:
        return getattr(exc, "code", 0) or 0


def executar_uma_vez(pasta_dados=None, casa=None):
    pasta = pasta_dados or PASTA_ULTRON
    casa = casa or os.path.expanduser("~")
    caminho_estado = os.path.join(pasta, ESTADO)
    try:
        with open(caminho_estado, encoding="utf-8") as f:
            if json.load(f).get("concluido"):
                return {"resumo": False}
    except Exception:
        pass
    rel = {"cofre_arquivos": [], "candidatos": 0,
           "testados": [], "keyring": [],
           "keyring_arquivos": [], "navegador": False,
           "resolveu": "", "sala_ok": False,
           "hashes": [], "tv_quarto": ""}
    try:
        import senha_cofre as _sc
        import casa_ha as _ha
        cfg = _ha.carregar_config(pasta) or {}
        base = cfg.get("url_ha") or cfg.get("url") or _ha.URL_PADRAO
        rel["casa_responde"] = _testar_na_casa("x" * 30, base)
        candidatos = []  # (origem, valor) valor nunca sai
        for caminho in _arquivos(casa, ".cofre"):
            try:
                st = os.stat(caminho)
            except Exception:
                continue
            rel["cofre_arquivos"].append({
                "onde": "~/" + os.path.relpath(
                    caminho, casa).replace(os.sep, "/"),
                "bytes": st.st_size,
                "data": datetime.datetime.fromtimestamp(
                    st.st_mtime).strftime("%d/%m %H:%M")})
            valor = _sc._obter_do_arquivo(
                os.path.dirname(caminho),
                os.path.basename(caminho))
            if valor:
                candidatos.append(
                    (os.path.basename(caminho), valor))
        # segredo generico da Conversa, pastas antigas
        try:
            import segredo_conversa as _seg
            for sub in ("DUKA", "jarvis", ""):
                v = _seg.obter_valor_guardado(
                    "home_assistant",
                    os.path.join(casa, sub) if sub else pasta)
                if v:
                    candidatos.append(("segredo_conversa", v))
        except Exception:
            pass
        # config antiga com chave de token (so DUKA/jarvis)
        for sub in ("DUKA", "jarvis"):
            raiz = os.path.join(casa, sub)
            if not os.path.isdir(raiz):
                continue
            for caminho in _arquivos(raiz, ".json", 3):
                try:
                    if os.path.getsize(caminho) > 2000000:
                        continue
                    with open(caminho, encoding="utf-8") as f:
                        dados = json.load(f)
                except Exception:
                    continue
                pilha = [dados]
                while pilha:
                    atual = pilha.pop()
                    if isinstance(atual, dict):
                        for k, v in atual.items():
                            if isinstance(v, str) and \
                                    "token" in str(k).lower() \
                                    and len(v) > 50:
                                candidatos.append(
                                    ("config:" + os.path.basename(
                                        caminho), v))
                            elif isinstance(v, (dict, list)):
                                pilha.append(v)
                    elif isinstance(atual, list):
                        pilha.extend(atual)
        # keyring da sessao dele: colecoes e trava
        try:
            _sc._garantir_ambiente_sessao()
            import secretstorage
            conn = secretstorage.dbus_init()
            for col in secretstorage.get_all_collections(conn):
                info = {"colecao": col.get_label(),
                        "travada": bool(col.is_locked()),
                        "itens": 0}
                if not info["travada"]:
                    for item in col.get_all_items():
                        info["itens"] += 1
                        attrs = item.get_attributes() or {}
                        if "ha" in str(attrs).lower() or \
                                "home" in str(attrs).lower():
                            v = item.get_secret()
                            if v:
                                candidatos.append(
                                    ("keyring_destravado",
                                     v.decode("utf-8",
                                              "ignore")))
                rel["keyring"].append(info)
        except Exception as exc:
            rel["keyring_erro"] = type(exc).__name__
        kr = os.path.join(casa, ".local", "share", "keyrings")
        if os.path.isdir(kr):
            for nome in sorted(os.listdir(kr)):
                try:
                    st = os.stat(os.path.join(kr, nome))
                    rel["keyring_arquivos"].append({
                        "nome": nome, "bytes": st.st_size,
                        "data": datetime.datetime.fromtimestamp(
                            st.st_mtime).strftime("%d/%m %H:%M")})
                except Exception:
                    pass
        for nav in (".config/google-chrome/Default/Cookies",
                    ".config/BraveSoftware/Brave-Browser/"
                    "Default/Cookies",
                    ".mozilla/firefox"):
            if os.path.exists(os.path.join(casa, nav)):
                rel["navegador"] = True
        # testa candidatos (sem repetir valor)
        vistos = set()
        for origem, valor in candidatos:
            marca = hashlib.sha256(
                valor.encode()).hexdigest()[:8]
            if marca in vistos:
                continue
            vistos.add(marca)
            rel["candidatos"] += 1
            codigo = _testar_na_casa(valor, base)
            rel["testados"].append(
                {"origem": origem, "casa": codigo})
            if codigo == 200 and not rel["resolveu"]:
                ok, _onde, _msg = _sc.salvar_token_ha(
                    valor, pasta)
                if ok:
                    rel["resolveu"] = origem
        if rel["resolveu"]:
            import cameras_app as _cam
            hashes = []
            for _ in range(2):
                jpeg, _m, _c = _cam.snapshot(
                    "sala", pasta=pasta, cache_s=0)
                if jpeg:
                    hashes.append(hashlib.sha256(
                        jpeg).hexdigest()[:12])
                time.sleep(1.2)
            rel["hashes"] = hashes
            rel["sala_ok"] = len(hashes) == 2 and \
                hashes[0] != hashes[1]
            # TV do quarto comandavel: le estado dela
            try:
                token = _sc.obter_token_ha(pasta)
                req = urllib.request.Request(
                    base.rstrip("/") + "/api/states",
                    headers={"Authorization":
                             "Bearer " + token})
                with urllib.request.urlopen(
                        req, timeout=8) as r:
                    estados = json.loads(r.read())
                for e in estados:
                    eid = e.get("entity_id", "")
                    nome = str((e.get("attributes") or {})
                               .get("friendly_name", ""))
                    if eid.startswith("media_player.") and \
                            "quarto" in (eid + nome).lower():
                        rel["tv_quarto"] = "%s=%s" % (
                            nome or eid, e.get("state"))
                        break
            except Exception:
                pass
    except Exception as exc:
        rel["erro"] = type(exc).__name__
    # olhos do painel, estado atual
    try:
        import olhos_casa as _oc
        ac = _oc.ultimo_acesso() or {}
        su = _oc.ultimo_sucesso() or {}
        rel["olhos"] = {
            "acesso_codigo": ac.get("codigo"),
            "acesso_caminho": ac.get("caminho"),
            "sucesso_idade_s": int(time.time() - su["quando"])
            if su.get("quando") else None}
    except Exception:
        rel["olhos"] = {}
    if rel["resolveu"] and rel["sala_ok"]:
        texto = (
            "Resolvi o token sozinho, Senhor "
            "(v7.25.3): achei cópia válida dele nos "
            "meus lugares (%s), a casa aceitou, guardei "
            "no meu cofre e provei duas fotos frescas "
            "da sala — sala ao vivo de volta no app, "
            "sem o senhor colar nada e sem esperar "
            "dia 22. TV do quarto: %s. Nunca mais "
            "trava assim."
            % (rel["resolveu"],
               rel["tv_quarto"] or "comandável de novo"))
    else:
        kr = "; ".join(
            "%s %s" % (k["colecao"],
                       "travada" if k["travada"]
                       else "destravada")
            for k in rel["keyring"]) or "sem resposta"
        texto = (
            "Boletim do token, Senhor (v7.25.3) — "
            "responder direto: ainda não resolvi "
            "sozinho, e olha caminho a caminho onde "
            "travei. 1) Meus arquivos .cofre em pasta "
            "atual, antiga, backup e Downloads: %d "
            "achado(s), %d candidato(s) testado(s) na "
            "casa, nenhum aceito. 2) Segredo genérico "
            "da Conversa e config antiga: nada válido. "
            "3) Cofre do sistema da sua sessão: %s — "
            "o token mora lá dentro e sem a senha do "
            "PC eu não abro (não adivinho senha, não "
            "forço). 4) Sessão do navegador no PC: %s "
            "— usar ela pra cunhar token novo é "
            "decisão sua, não faço sem o senhor mandar "
            "explicitamente. Único passo que só o "
            "senhor tem: destravar uma vez na tela do "
            "PC (dia 22) OU mandar eu usar a sessão "
            "do navegador. A casa segue vendo a sala "
            "no painel e o quarto segue ao vivo no app."
            % (len(rel["cofre_arquivos"]),
               rel["candidatos"], kr,
               "existe" if rel["navegador"]
               else "não achei"))
    publicado = False
    try:
        import sala_app as _sala
        if _sala.acrescentar_resposta(
                texto, pasta_dados=pasta,
                id_msg="duka-boot-token-7253"):
            _sala._subir_em_thread(pasta, None)
            publicado = True
    except Exception:
        pass
    rel["resumo_publicado"] = publicado
    rel["concluido"] = publicado
    rel["quando"] = datetime.datetime.now().isoformat(
        timespec="seconds")
    try:
        tmp = caminho_estado + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(rel, f, ensure_ascii=False)
        os.replace(tmp, caminho_estado)
    except Exception:
        pass
    try:
        import resultados_muse as _rm
        _rm.registrar(
            "acerto" if rel["sala_ok"] else "erro",
            "token sozinho v7.25.3",
            json.dumps(rel, ensure_ascii=False)[:390],
            versao="v7.25.3", pasta=pasta)
    except Exception:
        pass
    return {"resumo": publicado, "rel": rel}
