# persistencia.py — Ultron v7.6.8
# Regra dura do Senhor: "Webcam sempre religa, nunca
# desaprende." Aqui mora a metade "nunca desaprende"
# pros arquivos de aprendizado/estado em JSON:
# - Gravar e atomico: arquivo temporario + fsync +
#   rename. Nunca sobrescrever no lugar (queda no
#   meio da gravacao nao corrompe o que ele ensinou).
# - Antes de trocar, a versao anterior valida vira
#   "<arquivo>.bak" (so a anterior, sem pilha).
# - Ler arquivo corrompido: restaura do .bak e
#   registra evento pra confessar curto o que foi
#   restaurado. Sem backup: devolve o padrao, mantem
#   o corrompido no disco (nunca apaga aprendizado
#   por erro de leitura) e registra a perda exata.
# - Religar webcam/restart/update nunca passa por
#   aqui pra apagar nada: so leitura/gravacao segura.
# Sem Qt, sem rede, sem segredo em evento (so o nome
# do arquivo).
import json
import os
import shutil
import threading

_trava = threading.Lock()
_eventos = []
_eventos_vistos = set()


def _registrar_evento(tipo, caminho):
    nome = os.path.basename(str(caminho or ""))
    chave = (tipo, nome)
    with _trava:
        if chave in _eventos_vistos:
            return
        _eventos_vistos.add(chave)
        _eventos.append({"tipo": tipo, "arquivo": nome})


def consumir_eventos():
    """Eventos de restauracao/perda pra confessar 1x
    na abertura. Limpa a fila (o visto fica, pra nao
    repetir no mesmo processo)."""
    with _trava:
        eventos = list(_eventos)
        _eventos.clear()
        return eventos


def texto_evento(evento):
    nome = (evento or {}).get("arquivo") or "arquivo"
    if (evento or {}).get("tipo") == "restaurado":
        return ("O arquivo %s corrompeu, Senhor — "
                "restaurei o backup anterior. Nada do "
                "que o senhor ensinou se perdeu." % nome)
    return ("Perdi o arquivo %s, Senhor — corrompeu "
            "sem backup. Guardei o corrompido e "
            "comecei esse item do zero; me reensina "
            "só isso." % nome)


def _ler_json(caminho):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def ler_json(caminho, padrao=None):
    """Le JSON com rede de seguranca. Arquivo que nao
    existe = padrao (primeiro uso, sem evento).
    Corrompido com .bak valido = restaura e avisa.
    Corrompido sem .bak = padrao + evento de perda,
    arquivo corrompido preservado no disco."""
    if not os.path.isfile(caminho):
        return padrao
    try:
        return _ler_json(caminho)
    except Exception:
        pass
    backup = caminho + ".bak"
    if os.path.isfile(backup):
        try:
            dados = _ler_json(backup)
        except Exception:
            dados = None
            _registrar_evento("perdido", caminho)
            return padrao
        try:
            shutil.copyfile(backup, caminho)
        except Exception:
            pass
        _registrar_evento("restaurado", caminho)
        return dados
    _registrar_evento("perdido", caminho)
    return padrao


def gravar_json(caminho, dados, indent=2, modo=None):
    """Gravacao atomica com backup da anterior.
    Devolve True/False, nunca levanta."""
    try:
        pasta = os.path.dirname(os.path.abspath(caminho))
        os.makedirs(pasta, exist_ok=True)
        # Backup so da anterior valida (nunca empilha,
        # nunca guarda corrompido como backup).
        if os.path.isfile(caminho):
            try:
                _ler_json(caminho)
                shutil.copyfile(caminho, caminho + ".bak")
            except Exception:
                pass
        temporario = "%s.tmp%d" % (caminho, os.getpid())
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False,
                      indent=indent)
            f.flush()
            os.fsync(f.fileno())
        if modo is not None:
            try:
                os.chmod(temporario, modo)
            except Exception:
                pass
        os.replace(temporario, caminho)
        if modo is not None:
            try:
                os.chmod(caminho, modo)
            except Exception:
                pass
        return True
    except Exception:
        try:
            os.remove("%s.tmp%d" % (caminho, os.getpid()))
        except Exception:
            pass
        return False
