# camera_diag.py — Ultron v7.12.1
# Diagnostico da webcam dele (erro real: V4L2 sem
# abrir repetindo). Le /dev/video*, permissao do
# grupo video, processo ocupando (fuser/lsof se
# houver) e tenta indices alternativos de verdade
# (abre + le quadro) antes de confessar. Causa
# curta e honesta, 1x por episodio no Telegram
# (olhos.py/modo_vivo.py cuidam do anti-spam).
# Nunca mata processo de ninguem, nunca sudo.
import glob
import json
import os
import re
import subprocess

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_INDICE = "camera_indice.json"


def _rodar(comando, timeout=5):
    try:
        saida = subprocess.run(
            comando, capture_output=True, text=True,
            timeout=timeout)
        return saida.returncode, (saida.stdout or "") \
            + (saida.stderr or "")
    except Exception:
        return 1, ""


def _exec(executor, comando, timeout=5):
    try:
        return (executor or _rodar)(comando,
                                    timeout=timeout)
    except TypeError:
        return (executor or _rodar)(comando)
    except Exception:
        return 1, ""


def grupos_do_usuario():
    """Nomes dos grupos do processo (sem sudo)."""
    nomes = set()
    try:
        import grp
        for gid in os.getgroups():
            try:
                nomes.add(grp.getgrgid(gid).gr_name)
            except Exception:
                pass
        try:
            nomes.add(grp.getgrgid(
                os.getegid()).gr_name)
        except Exception:
            pass
    except Exception:
        pass
    return nomes


def parse_fuser(texto):
    """Saida do fuser -> pids (numeros soltos)."""
    return [int(p) for p in
            re.findall(r"\b(\d{2,7})\b", texto or "")]


def parse_lsof(texto):
    """Saida do lsof -t -> pids, um por linha."""
    pids = []
    for linha in (texto or "").splitlines():
        linha = linha.strip()
        if linha.isdigit():
            pids.append(int(linha))
    return pids


def _nome_processo(pid, leitor=None):
    if leitor is not None:
        try:
            return str(leitor(pid) or "")
        except Exception:
            return ""
    try:
        with open("/proc/%d/comm" % int(pid),
                  encoding="utf-8",
                  errors="ignore") as f:
            return f.read().strip()
    except Exception:
        return ""


def ocupantes(caminho, executor=None, leitor=None,
              pid_proprio=None):
    """Quem segura o dispositivo agora (fuser, senao
    lsof). So le; nunca mata nem pede sudo."""
    pid_proprio = os.getpid() if pid_proprio is None \
        else pid_proprio
    pids = []
    _cod, saida = _exec(executor,
                        ["fuser", caminho])
    pids = parse_fuser(saida)
    if not pids:
        _cod, saida = _exec(
            executor, ["lsof", "-t", caminho])
        pids = parse_lsof(saida)
    lista = []
    for pid in sorted(set(pids)):
        lista.append({
            "pid": pid,
            "nome": _nome_processo(pid, leitor),
            "proprio": pid == pid_proprio})
    return lista


def diagnosticar(pasta_dev="/dev", executor=None,
                 grupos=None, leitor_processo=None,
                 pid_proprio=None, acesso=None):
    """Foto honesta da camera: dispositivos,
    permissao, grupo video, ocupantes e causa
    provavel curta. Nao abre a camera aqui."""
    acesso = acesso or os.access
    grupos = grupos_do_usuario() if grupos is None \
        else set(grupos)
    caminhos = sorted(
        glob.glob(os.path.join(pasta_dev, "video*")),
        key=lambda c: (len(c), c))
    dispositivos = []
    for caminho in caminhos:
        m = re.search(r"video(\d+)$", caminho)
        if not m:
            continue
        indice = int(m.group(1))
        grupo = ""
        try:
            import grp
            grupo = grp.getgrgid(
                os.stat(caminho).st_gid).gr_name
        except Exception:
            pass
        dispositivos.append({
            "caminho": caminho,
            "indice": indice,
            "grupo": grupo,
            "leitura": bool(acesso(caminho, os.R_OK)),
            "escrita": bool(acesso(caminho, os.W_OK)),
            "ocupantes": ocupantes(
                caminho, executor, leitor_processo,
                pid_proprio)})
    dispositivos.sort(key=lambda d: d["indice"])
    no_grupo_video = "video" in grupos
    diag = {
        "dispositivos": dispositivos,
        "indices": [d["indice"]
                    for d in dispositivos],
        "grupo_video_usuario": no_grupo_video,
        "causa_codigo": "ok",
        "causa_curta": "",
    }
    if not dispositivos:
        diag["causa_codigo"] = "sem_dispositivo"
        diag["causa_curta"] = (
            "nenhum /dev/video* neste PC — webcam "
            "desconectada ou não reconhecida")
        return diag
    livres = [d for d in dispositivos
              if d["leitura"] and d["escrita"]]
    if not livres:
        diag["causa_codigo"] = "sem_permissao"
        diag["causa_curta"] = (
            "sem permissão nos /dev/video* "
            "(grupo do aparelho: %s; você %s no "
            "grupo video)"
            % (dispositivos[0]["grupo"] or "?",
               "tá" if no_grupo_video else "não tá"))
        return diag
    ocupados = [d for d in livres
                if any(not o["proprio"]
                       for o in d["ocupantes"])]
    if len(ocupados) == len(livres):
        quem = []
        for d in ocupados:
            for o in d["ocupantes"]:
                if not o["proprio"]:
                    quem.append(o["nome"]
                                or "pid %d" % o["pid"])
        diag["causa_codigo"] = "ocupada"
        diag["causa_curta"] = (
            "câmera ocupada por %s"
            % (", ".join(sorted(set(quem)))
               or "outro programa"))
        return diag
    return diag


def ordem_indices(diag, preferido=None):
    """Indice que ja funcionou primeiro, depois os
    livres com permissao, depois o resto."""
    dispositivos = (diag or {}).get(
        "dispositivos") or []
    ordem = []
    if preferido is not None:
        ordem.append(int(preferido))
    for d in dispositivos:
        if d.get("leitura") and d.get("escrita") \
                and not any(
                    not o.get("proprio")
                    for o in d.get("ocupantes") or []):
            ordem.append(d["indice"])
    for d in dispositivos:
        ordem.append(d["indice"])
    if not ordem:
        ordem = [0]
    vistos, final = set(), []
    for indice in ordem:
        if indice not in vistos:
            vistos.add(indice)
            final.append(indice)
    return final


def abrir_captura(cv2, diag=None, preferido=None,
                  fabrica=None):
    """Tenta cada indice (V4L2 quando houver):
    abre E le um quadro de verdade. Devolve
    (captura, quadro, indice, tentativas)."""
    fabrica = fabrica or cv2.VideoCapture
    backend = getattr(cv2, "CAP_V4L2", None)
    tentativas = []
    for indice in ordem_indices(diag, preferido):
        captura = None
        try:
            try:
                captura = fabrica(indice, backend) \
                    if backend is not None \
                    else fabrica(indice)
            except TypeError:
                captura = fabrica(indice)
            try:
                captura.set(
                    cv2.CAP_PROP_FRAME_WIDTH, 640)
                captura.set(
                    cv2.CAP_PROP_FRAME_HEIGHT, 480)
            except Exception:
                pass
            if not captura.isOpened():
                tentativas.append(
                    (indice, "não abriu"))
                captura.release()
                continue
            ok, quadro = captura.read()
            if not ok or quadro is None:
                tentativas.append(
                    (indice, "abriu sem quadro"))
                captura.release()
                continue
            tentativas.append((indice, "ok"))
            return captura, quadro, indice, tentativas
        except Exception as exc:
            tentativas.append(
                (indice, type(exc).__name__))
            try:
                if captura is not None:
                    captura.release()
            except Exception:
                pass
    return None, None, None, tentativas


def carregar_indice(pasta=None):
    try:
        with open(os.path.join(pasta or PASTA,
                               ARQUIVO_INDICE),
                  encoding="utf-8") as f:
            dados = json.load(f)
        return int(dados.get("indice"))
    except Exception:
        return None


def salvar_indice(indice, pasta=None):
    try:
        caminho = os.path.join(pasta or PASTA,
                               ARQUIVO_INDICE)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"indice": int(indice)}, f)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def texto_diagnostico(diag=None, **kwargs):
    diag = diag if diag is not None \
        else diagnosticar(**kwargs)
    linhas = ["Diagnóstico da câmera, Senhor — "
              "lido agora, sem cérebro:"]
    if not diag["dispositivos"]:
        linhas.append(
            "• Nenhum /dev/video* neste PC: webcam "
            "desconectada ou não reconhecida. "
            "Confere o cabo/USB que eu religo "
            "sozinho quando ela voltar.")
        return "\n".join(linhas)
    for d in diag["dispositivos"]:
        quem = ", ".join(
            (o["nome"] or "pid %d" % o["pid"])
            + (" (eu mesmo)" if o["proprio"] else "")
            for o in d["ocupantes"])
        linhas.append(
            "• %s: grupo %s, leitura %s, escrita "
            "%s%s"
            % (d["caminho"], d["grupo"] or "?",
               "ok" if d["leitura"] else "NEGADA",
               "ok" if d["escrita"] else "NEGADA",
               ("; ocupada por " + quem)
               if quem else "; livre"))
    linhas.append(
        "• Você %s no grupo video."
        % ("tá" if diag["grupo_video_usuario"]
           else "NÃO tá"))
    if diag["causa_curta"]:
        linhas.append("• Causa provável: %s."
                      % diag["causa_curta"])
        if diag["causa_codigo"] == "sem_permissao":
            linhas.append(
                "• Conserto: entrar no grupo video "
                "e relogar (eu guio; sudo só com "
                "seu sim e senha do cofre).")
    else:
        linhas.append(
            "• Dispositivo livre e com permissão: "
            "tento os índices %s, um a um, até "
            "ler quadro de verdade."
            % ", ".join(str(i)
                        for i in diag["indices"]))
    linhas.append(
        "Olhos seguem ligados enquanto acordado; "
        "religo com espera crescente, sem spam.")
    return "\n".join(linhas)
