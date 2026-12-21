# migracao_duka.py — DUKA v7.23.2
# Ordem do Senhor (19/12/2026): "A pasta jarvis mude
# para DUKA". Migracao unica e segura da pasta de
# instalacao: quem roda de dentro de .../jarvis agenda
# este ajudante EXTERNO e sai; o ajudante espera os
# PIDs sairem, move a pasta inteira pra irma DUKA
# (estado local/cofre/memoria/Diario/filas vao junto,
# nada disso esta no zip), atualiza autostart/atalhos/
# comando/configs que apontavam pro caminho antigo,
# confere, relanca de DUKA e registra no Diario e na
# fila da Muse. Falhou no meio: volta pra jarvis e
# confessa. Ja em DUKA: nao faz nada. DUKA ja existe
# (conflito): nao sobrescreve, confessa e espera.
# So biblioteca padrao, sem Qt.
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime

PASTA_ANTIGA = "jarvis"
PASTA_NOVA = "DUKA"
ARQ_ESTADO = "migracao_duka_estado.json"
ARQ_DIARIO = "diario_ultron.json"
ENV_TENTADA = "DUKA_MIGRACAO_TENTADA"
_ESPERA_PID_S = 120.0
_EXT_TEXTO = (".json", ".txt", ".desktop", ".sh",
              ".md", ".ini", ".cfg", ".toml")
_PULAR_DIRS = {"venv", "__pycache__", ".git",
               "backups-atualizacao",
               "backups-instalador", "correio"}


def pasta_app():
    return os.path.dirname(os.path.abspath(__file__))


def destino_de(pasta):
    pasta = os.path.abspath(str(pasta or ""))
    return os.path.join(os.path.dirname(pasta), PASTA_NOVA)


def estado_migracao(pasta=None):
    """O que fazer com esta instalacao, sem tocar em
    nada: nada (ja DUKA/outra pasta), migrar ou
    conflito (DUKA ja existe ao lado)."""
    pasta = os.path.abspath(pasta or pasta_app())
    nome = os.path.basename(pasta)
    destino = destino_de(pasta)
    base = {"origem": pasta, "destino": destino,
            "acao": "nada", "motivo": ""}
    if nome == PASTA_NOVA:
        base["motivo"] = "ja esta na pasta DUKA"
        return base
    if nome.lower() != PASTA_ANTIGA:
        base["motivo"] = ("pasta %r nao e a jarvis; "
                          "nao mexo" % nome)
        return base
    if os.path.lexists(destino):
        base["acao"] = "conflito"
        base["motivo"] = ("ja existe uma pasta DUKA ao "
                          "lado; nao sobrescrevo")
        return base
    base["acao"] = "migrar"
    base["motivo"] = "instalacao em jarvis, DUKA livre"
    return base


def _gravar_json(caminho, dados):
    try:
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def _registrar_estado(pasta, etapa, detalhe="",
                      origem="", destino=""):
    dados = {
        "etapa": etapa,
        "quando": datetime.now().isoformat(
            timespec="seconds"),
        "de": origem, "para": destino,
        "detalhe": str(detalhe or "")[:500],
        "rollback": ("mover a pasta de volta pra "
                     "jarvis (estado inteiro vai junto)"),
    }
    return _gravar_json(os.path.join(pasta, ARQ_ESTADO),
                        dados)


def _diario(pasta, titulo, resultado):
    caminho = os.path.join(pasta, ARQ_DIARIO)
    try:
        with open(caminho, encoding="utf-8") as f:
            diario = json.load(f)
        if not isinstance(diario, list):
            diario = []
    except Exception:
        diario = []
    novo_id = max([int(e.get("id") or 0) for e in diario
                   if isinstance(e, dict)], default=0) + 1
    diario.append({
        "id": novo_id,
        "quando": datetime.now().isoformat(
            timespec="seconds"),
        "acao": "migracao_duka",
        "titulo": str(titulo or "")[:200],
        "motivo": "ordem do Senhor: pasta jarvis -> DUKA",
        "resultado": str(resultado or "")[:500],
        "detalhes": "", "origem": "migracao",
        "desfazer": None, "desfeito": False,
        "importante": True, "bytes": 0,
    })
    _gravar_json(caminho, diario[-400:])


def _aviso_muse(pasta, mensagem, tipo="migracao_duka"):
    try:
        if pasta not in sys.path:
            sys.path.insert(0, pasta)
        import avisos_muse as _am
        _am.enfileirar(tipo, mensagem, pasta=pasta)
        return True
    except Exception:
        return False


def _reescrever_arquivo(caminho, origem, destino):
    """Troca caminho antigo pelo novo num arquivo de
    texto pequeno. Devolve True se mudou."""
    try:
        if os.path.getsize(caminho) > 2 * 1024 * 1024:
            return False
        with open(caminho, encoding="utf-8",
                  errors="strict") as f:
            texto = f.read()
    except Exception:
        return False
    novo = texto.replace(origem, destino)
    if caminho.endswith(".desktop") and destino in novo:
        novo = re.sub(r"(?m)^Name=Ultron\s*$",
                      "Name=DUKA", novo)
        if "duka" not in novo.lower().split(
                "keywords=")[-1].split("\n")[0]:
            novo = re.sub(
                r"(?m)^(Keywords=.*)$",
                lambda m: m.group(1).rstrip(";")
                + ";duka;", novo, count=1)
    if novo == texto:
        return False
    try:
        tmp = caminho + ".tmp-duka"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(novo)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def atualizar_referencias(origem, destino, home=None):
    """Autostart, atalhos de menu/area de trabalho,
    comando de terminal e configs de texto dentro da
    pasta nova que apontavam pra jarvis. Devolve a
    lista de arquivos reescritos."""
    home = home or os.path.expanduser("~")
    mudados = []
    candidatos = []
    for pasta in (
            os.path.join(home, ".config", "autostart"),
            os.path.join(home, ".local", "share",
                         "applications"),
            os.path.join(home, "Desktop"),
            os.path.join(home, "Área de Trabalho"),
            os.path.join(home, ".local", "bin")):
        try:
            for nome in sorted(os.listdir(pasta)):
                caminho = os.path.join(pasta, nome)
                if os.path.isfile(caminho) and (
                        nome.endswith(".desktop")
                        or nome in ("ultron", "duka")):
                    candidatos.append(caminho)
        except Exception:
            pass
    for caminho in candidatos:
        if _reescrever_arquivo(caminho, origem, destino):
            mudados.append(caminho)
    # Atalho/autostart ganham o nome DUKA no arquivo
    # tambem (ultron.desktop -> duka.desktop), sem
    # duplicar abertura no boot.
    for pasta in (
            os.path.join(home, ".config", "autostart"),
            os.path.join(home, ".local", "share",
                         "applications")):
        legado = os.path.join(pasta, "ultron.desktop")
        novo = os.path.join(pasta, "duka.desktop")
        try:
            if not os.path.isfile(legado):
                continue
            with open(legado, encoding="utf-8",
                      errors="replace") as f:
                conteudo = f.read()
            if destino not in conteudo:
                continue
            if os.path.exists(novo):
                os.remove(legado)
            else:
                os.rename(legado, novo)
            mudados.append(novo)
        except Exception:
            pass
    # Comando novo `duka` ao lado do legado `ultron`
    # (os dois abrem a mesma Inicio; legado nao quebra).
    try:
        bin_dir = os.path.join(home, ".local", "bin")
        legado = os.path.join(bin_dir, "ultron")
        novo_cmd = os.path.join(bin_dir, "duka")
        if os.path.isfile(legado) and not os.path.exists(
                novo_cmd):
            with open(legado, encoding="utf-8",
                      errors="replace") as f:
                conteudo = f.read()
            with open(novo_cmd, "w", encoding="utf-8") as f:
                f.write(conteudo.replace(origem, destino))
            os.chmod(novo_cmd, 0o755)
            mudados.append(novo_cmd)
    except Exception:
        pass
    # Configs de texto dentro da pasta (caminho salvo
    # em json/sh/desktop/txt). Cofre/binario nunca;
    # backups e venv ficam como historico.
    for raiz, dirs, nomes in os.walk(destino):
        dirs[:] = [d for d in dirs
                   if d not in _PULAR_DIRS]
        for nome in nomes:
            if not nome.lower().endswith(_EXT_TEXTO):
                continue
            caminho = os.path.join(raiz, nome)
            if _reescrever_arquivo(caminho, origem,
                                   destino):
                mudados.append(caminho)
    return mudados


def _estado_presente(pasta):
    """Nomes dos arquivos de estado local na raiz (so
    nomes, nunca conteudo) pra conferir preservacao."""
    try:
        return sorted(
            n for n in os.listdir(pasta)
            if os.path.isfile(os.path.join(pasta, n))
            and (n.endswith((".json", ".cofre", ".txt",
                             ".log", ".lock"))
                 or n == "versao_atual.txt"))
    except Exception:
        return []


def executar(pasta=None, home=None, relancar=False,
             comando_relancar=None, falhar_em=None):
    """Executa a migracao (chamado pelo ajudante externo
    com o processo principal ja fora, ou direto em
    teste). Devolve dict honesto do que aconteceu."""
    est = estado_migracao(pasta)
    origem, destino = est["origem"], est["destino"]
    if est["acao"] == "nada":
        return {"ok": True, "acao": "nada",
                "motivo": est["motivo"],
                "origem": origem, "destino": destino}
    if est["acao"] == "conflito":
        _registrar_estado(origem, "conflito",
                          est["motivo"], origem, destino)
        _diario(origem, "Pasta DUKA ja existe ao lado",
                "Nao migrei nem sobrescrevi nada, "
                "Senhor: ja existe %s. Decida o que "
                "fazer com ela que eu migro depois."
                % destino)
        _aviso_muse(origem,
                    "Migracao pra DUKA travada, MUSE: ja "
                    "existe pasta DUKA ao lado da jarvis "
                    "e nao sobrescrevi nada.")
        return {"ok": False, "acao": "conflito",
                "motivo": est["motivo"],
                "origem": origem, "destino": destino}
    estado_antes = _estado_presente(origem)
    _registrar_estado(origem, "preparada",
                      "backup/rollback: mover de volta",
                      origem, destino)
    moveu = False
    try:
        if falhar_em == "mover":
            raise OSError("falha simulada ao mover")
        os.rename(origem, destino)
        moveu = True
        if falhar_em == "referencias":
            raise OSError("falha simulada nas referencias")
        mudados = atualizar_referencias(
            origem, destino, home=home)
        # Conferencia de efeito, nao de intencao.
        if not os.path.isfile(os.path.join(
                destino, "entalho.py")):
            raise OSError("entalho.py nao esta em DUKA")
        estado_depois = _estado_presente(destino)
        faltando = [n for n in estado_antes
                    if n not in estado_depois]
        if faltando:
            raise OSError(
                "estado local nao veio junto: %s"
                % ", ".join(faltando[:5]))
    except Exception as exc:
        # Rollback: volta pra jarvis e confessa.
        voltou = False
        if moveu and os.path.isdir(destino) and not \
                os.path.lexists(origem):
            try:
                os.rename(destino, origem)
                voltou = True
            except Exception:
                voltou = False
        pasta_registro = origem if os.path.isdir(
            origem) else destino
        _registrar_estado(
            pasta_registro, "falhou",
            "%s; rollback %s" % (
                exc, "feito, de volta em jarvis"
                if voltou else "nao precisou/nao deu"),
            origem, destino)
        _diario(pasta_registro,
                "Migracao jarvis -> DUKA falhou",
                "Confesso, Senhor: %s. %s"
                % (exc, "Voltei pra pasta jarvis, "
                   "nada se perdeu." if voltou else
                   "Continuo onde estava."))
        _aviso_muse(pasta_registro,
                    "Migracao pra DUKA falhou, MUSE: %s. "
                    "Rollback %s." % (
                        exc, "feito" if voltou
                        else "nao precisou"))
        return {"ok": False, "acao": "falhou",
                "motivo": str(exc), "rollback": voltou,
                "origem": origem, "destino": destino}
    _registrar_estado(destino, "concluida",
                      "%d referencia(s) atualizada(s)"
                      % len(mudados), origem, destino)
    _diario(destino, "Agora sou o DUKA",
            "Pasta jarvis virou DUKA e eu relancei de "
            "la, Senhor. Estado, memoria, cofre e "
            "Diario vieram junto; autostart/atalhos "
            "apontam pra DUKA.")
    _aviso_muse(destino,
                "Migrei pra DUKA, MUSE: pasta jarvis "
                "virou DUKA, estado preservado, "
                "autostart/atalhos atualizados.")
    resultado = {"ok": True, "acao": "migrado",
                 "origem": origem, "destino": destino,
                 "referencias": mudados,
                 "estado_preservado": estado_depois}
    if relancar:
        comando = comando_relancar or [
            sys.executable or "python3",
            os.path.join(destino, "entalho.py")]
        env = dict(os.environ)
        env[ENV_TENTADA] = "1"
        try:
            proc = subprocess.Popen(
                comando, cwd=destino, env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True)
            resultado["relancado_pid"] = proc.pid
        except Exception as exc:
            resultado["relancar_erro"] = str(exc)
    return resultado


def _pid_vivo(pid):
    try:
        pid = int(pid)
    except Exception:
        return False
    if pid <= 0 or pid == os.getpid():
        return False
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False


def agendar_e_sair(pasta=None, argv_extra=None):
    """Chamado no bootstrap do entalho ANTES da UI: se
    esta instalacao ainda mora em jarvis, lanca o
    ajudante externo (espera este processo e o pai do
    reinicio sairem, migra e relanca de DUKA) e devolve
    True — quem chamou deve sair sem abrir janela.
    Sem migracao pendente ou ja tentada nesta abertura,
    devolve False e a abertura segue normal."""
    if os.environ.get(ENV_TENTADA):
        return False
    if os.environ.get("ULTRON_VIGIA_FILHO"):
        # Quem agenda e o bootstrap antes do vigia (ou
        # o proprio vigia); a janela filha nao agenda
        # por cima do vigia vivo.
        return False
    est = estado_migracao(pasta)
    if est["acao"] == "nada":
        return False
    origem = est["origem"]
    if est["acao"] == "conflito":
        # Confessa uma vez e abre normal depois: sem
        # loop de ajudante a cada abertura enquanto o
        # Senhor nao decide a pasta DUKA conflitante.
        try:
            with open(os.path.join(origem, ARQ_ESTADO),
                      encoding="utf-8") as f:
                if json.load(f).get("etapa") == "conflito":
                    return False
        except Exception:
            pass
    ajudante = os.path.join(origem, "migracao_duka.py")
    if not os.path.isfile(ajudante):
        return False
    pids = [str(os.getpid())]
    pai = os.environ.get("ULTRON_REINICIO_PAI_PID")
    if pai and pai not in pids:
        pids.append(str(pai))
    comando = [sys.executable or "python3", ajudante,
               "--origem", origem,
               "--esperar-pids", ",".join(pids),
               "--relancar"]
    for arg in (argv_extra or []):
        if arg not in ("--sem-vigia",):
            comando += ["--arg", str(arg)]
    env = dict(os.environ)
    env[ENV_TENTADA] = "1"
    try:
        subprocess.Popen(
            comando, cwd=os.path.dirname(origem), env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True)
    except Exception:
        return False
    return True


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    origem = pasta_app()
    esperar = []
    relancar = False
    extras = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--origem" and i + 1 < len(argv):
            origem = argv[i + 1]
            i += 2
        elif arg == "--esperar-pids" and i + 1 < len(argv):
            esperar = [p for p in argv[i + 1].split(",")
                       if p.strip()]
            i += 2
        elif arg == "--relancar":
            relancar = True
            i += 1
        elif arg == "--arg" and i + 1 < len(argv):
            extras.append(argv[i + 1])
            i += 2
        else:
            i += 1
    limite = time.time() + _ESPERA_PID_S
    while any(_pid_vivo(p) for p in esperar) and \
            time.time() < limite:
        time.sleep(0.25)
    comando = None
    if relancar:
        destino = destino_de(origem)
        comando = [sys.executable or "python3",
                   os.path.join(destino, "entalho.py")] \
            + extras
    resultado = executar(origem, relancar=relancar,
                         comando_relancar=comando)
    if not resultado.get("ok") and relancar and \
            resultado.get("acao") in ("conflito",
                                      "falhou"):
        # Confessou e continua vivo de onde estava:
        # relanca da pasta antiga sem tentar de novo
        # nesta abertura (ENV_TENTADA segura o loop).
        env = dict(os.environ)
        env[ENV_TENTADA] = "1"
        try:
            subprocess.Popen(
                [sys.executable or "python3",
                 os.path.join(origem, "entalho.py")]
                + extras,
                cwd=origem, env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True)
        except Exception:
            pass
    print(json.dumps(resultado, ensure_ascii=False,
                     default=str))
    return 0 if resultado.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
