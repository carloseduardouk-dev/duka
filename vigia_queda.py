# vigia_queda.py — Ultron v7.10.8 (base v7.10.7)
# v7.10.8: 'Desligar' de verdade (botao/comando
# do Senhor): marcador 'desligado' + codigo 75,
# vigia NAO revive na hora. Marcador e estado
# local fora do zip (vigia_saida_estado.json);
# proximo login/autostart ou abertura manual
# limpa o marcador e abre normal, como o
# 'dormindo'. Desliga so o Ultron, nunca o PC.
# v7.3.2 (defeito: PC reiniciou e o Ultron nao acordou):
# a saida/erro da janela agora vai pra ultron-janela.log
# (antes sumia no autostart — nao havia onde olhar);
# queda ganha mais folego (8 reaberturas, esperas ate
# 60 s, ~5 min) pra sessao grafica lenta do boot nao
# fazer o vigia desistir cedo demais; queda/volta vao
# pro log de abertura e pro Diario (acordar_pc.py).
# "dorme"/fechamento intencional seguem respeitados.
# v7.1.7 (regra nova do Carlos, opcao 1 + precisao
# dele): fechar o painel nem sai do processo — ele
# fica em stand-by na pilula, vivo (entalho.py).
# Este vigia e a rede de seguranca: se o processo
# morrer ou for encerrado por fora, ele SEMPRE se
# reabre sozinho em segundos e avisa na Conversa e
# no Telegram que voltou. SO nao volta se
# o Carlos mandar explicitamente dormir/fechar de
# verdade por comando ("dorme", "fecha de verdade"
# na Conversa/Telegram, ou confirmar "Fechar de
# verdade" no dialogo do mordomo) — ai respeita ate
# ele abrir de novo. Reiniciar/atualizar tambem nao
# ressuscita por aqui: a instancia nova ja subiu com
# o proprio vigia (marcador de saida + codigo 74).
# Logout/desligar (sinal no vigia) encerra a sessao:
# nao briga com o sistema operacional.
# Ideia original do Carlos: "ja que ele ta vivo, se o
# painel fechar/cair sozinho, ele se reabre sozinho".
#
# Como funciona: quem abre o entalho.py primeiro nao e
# a janela — e este vigia leve (so biblioteca padrao,
# sem Qt, dormindo no wait). Ele lanca a janela de
# verdade como filha (ULTRON_VIGIA_FILHO=1) e espera.
#
# - Fechamento de proposito REABRE (v7.1.7): janela
#   fechada (codigo 0) ou filha encerrada por
#   SIGTERM/SIGINT/SIGHUP volta em 2 s, sem limite de
#   voltas (quem freia a sequencia e o mordomo
#   ofendido, com carinha brava e trava de 60 s).
#   A janela nova avisa na Conversa e no Telegram
#   (ULTRON_VIGIA_MOTIVO=fechamento no ambiente).
# - Dormir de verdade NAO reabre: marcador de saida
#   "dormindo" (vigia_saida_estado.json) e/ou codigo
#   de saida 73. Reiniciar/atualizar idem, marcador
#   "reiniciando"/codigo 74 (a filha nova ja subiu
#   pelo reiniciar.py com o proprio vigia — sem
#   duplicar instancia).
# - Queda de verdade reabre: codigo de erro ou sinal
#   de quebra (SIGABRT do PyQt, SIGSEGV, SIGBUS,
#   SIGFPE, SIGKILL de falta de memoria...). A janela
#   nova avisa na Conversa e no Telegram que caiu e
#   voltou (ULTRON_VIGIA_MOTIVO=queda).
# - Sem loop de queda/reabertura: no maximo 5
#   reaberturas seguidas, esperando 2, 5, 15, 30 e
#   60 s entre elas. Ficou de pe 10 min, a conta zera
#   (queda nova e episodio novo). Desistiu: grava o
#   marcador vigia_queda_estado.json (a proxima
#   abertura manual avisa na Conversa, honestamente),
#   tenta uma notificacao do sistema e para — nunca
#   fica brigando com o Carlos nem com o PC.
# - Este vigia NAO e o Modo Vigia da camera: aquele
#   continua so manual, como sempre.
# - Pra desligar o vigia: ULTRON_SEM_VIGIA=1 no
#   ambiente ou --sem-vigia na linha de comando.
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime

ENV_FILHO = "ULTRON_VIGIA_FILHO"
ENV_TENTATIVA = "ULTRON_VIGIA_TENTATIVA"
ENV_CODIGO = "ULTRON_VIGIA_CODIGO"
ENV_MOTIVO = "ULTRON_VIGIA_MOTIVO"
# Codigos de saida combinados com o entalho.py:
# dormir de verdade e reiniciar/atualizar nunca
# ressuscitam por este vigia (v7.1.7).
CODIGO_DORMIR = 73
CODIGO_REINICIAR = 74
CODIGO_DESLIGAR = 75
ARQ_MARCADOR_SAIDA = "vigia_saida_estado.json"
ESPERA_FECHAMENTO_S = 2   # fechou, volta em segundos
ENV_SEM_VIGIA = "ULTRON_SEM_VIGIA"
ARQ_ESTADO = "vigia_queda_estado.json"
NOME_LOG = "ultron-vigia.log"
MAX_TENTATIVAS = 8
ESPERAS_S = (2, 5, 15, 30, 60, 60, 60, 60)
NOME_LOG_JANELA = "ultron-janela.log"
ESTAVEL_S = 600          # 10 min de pe zera a conta
_LOG_MAX_BYTES = 128 * 1024

# Saida que e fechamento de proposito (v7.1.7: volta
# sozinho mesmo assim), nao queda: sem backoff nem
# limite de tentativas — quem freia e o mordomo.
_SINAIS_PEDIDOS = tuple(
    s for s in (getattr(signal, "SIGTERM", None),
                getattr(signal, "SIGINT", None),
                getattr(signal, "SIGHUP", None))
    if s is not None)


def pasta_ultron():
    return os.path.dirname(os.path.abspath(__file__))


def deve_supervisionar(env=None, argv=None):
    env = os.environ if env is None else env
    argv = sys.argv[1:] if argv is None else argv
    if env.get(ENV_FILHO):
        return False
    if env.get(ENV_SEM_VIGIA):
        return False
    if "--sem-vigia" in [str(a) for a in argv]:
        return False
    return True


def classificar_saida(codigo):
    """Codigo de saida da filha -> motivo (v7.1.7).

    "dormindo" (73) e "reiniciando" (74) nao voltam
    por este vigia. "fechamento" (0 ou SIGTERM/
    SIGINT/SIGHUP so na filha) volta em segundos,
    mesmo de proposito — regra nova do Carlos.
    O resto e "queda" (erro/abort/segfault/kill por
    memoria), com backoff e limite de tentativas.
    """
    try:
        codigo = int(codigo)
    except Exception:
        return "queda"
    if codigo == CODIGO_DORMIR:
        return "dormindo"
    if codigo == CODIGO_REINICIAR:
        return "reiniciando"
    if codigo == CODIGO_DESLIGAR:
        return "desligado"
    if codigo == 0:
        return "fechamento"
    if codigo < 0 and (-codigo) in _SINAIS_PEDIDOS:
        return "fechamento"
    return "queda"


def eh_queda(codigo):
    """Compatibilidade: True so pra queda de verdade."""
    return classificar_saida(codigo) == "queda"


# ----- marcador de saida (dormindo/reiniciando) -----
# Escrito pela janela logo antes de sair; o vigia le
# e apaga ao ver a filha terminar. Dupla protecao
# com os codigos 73/74: se um falhar, o outro segura.
# Marcador velho (de uma abertura anterior) nunca
# segura a volta: vale so o escrito nesta execucao,
# e a abertura manual limpa o que sobrou.

def gravar_marcador_saida(tipo, pasta=None, agora=None):
    if tipo not in ("dormindo", "reiniciando",
                    "desligado"):
        return False
    pasta = pasta or pasta_ultron()
    dados = {
        "tipo": tipo,
        "quando": float(time.time() if agora is None
                        else agora),
        "pid": os.getpid(),
    }
    try:
        caminho = os.path.join(pasta, ARQ_MARCADOR_SAIDA)
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def _pid_vivo(pid):
    try:
        pid = int(pid)
    except Exception:
        return False
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False
    return True


def _ler_marcador_saida(pasta=None):
    caminho = os.path.join(
        pasta or pasta_ultron(), ARQ_MARCADOR_SAIDA)
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    return dados if isinstance(dados, dict) else None


def limpar_marcador_saida(pasta=None,
                          preservar_vivo=False):
    # v7.21.2: na troca de processo, a instancia NOVA
    # nao apaga o marcador "reiniciando" da ANTIGA
    # ainda viva — sem ele, a saida da antiga (mesmo
    # quebrando na limpeza) virava "queda" pro vigia
    # dela, que reabria outra copia brigando com a
    # nova: loop de queda pos-atualizacao (08:37).
    if preservar_vivo:
        dados = _ler_marcador_saida(pasta)
        if dados and _pid_vivo(dados.get("pid")) and \
                int(dados.get("pid") or 0) != os.getpid():
            try:
                idade = time.time() - float(
                    dados.get("quando") or 0)
            except Exception:
                idade = 0
            if idade < 180:
                return False
    try:
        os.remove(os.path.join(
            pasta or pasta_ultron(), ARQ_MARCADOR_SAIDA))
        return True
    except Exception:
        return False


def ler_e_limpar_marcador_saida(pasta=None, desde=None,
                               pid_esperado=None):
    """Devolve "dormindo"/"reiniciando" ou None.

    desde = inicio (relogio de parede) da execucao da
    filha: marcador anterior a isso e sobra velha,
    ignorado e apagado — nunca segura a volta.
    pid_esperado: marcador de OUTRA instancia ainda
    viva nao e consumido aqui (v7.21.2).
    """
    pasta = pasta or pasta_ultron()
    dados = _ler_marcador_saida(pasta)
    if dados is None:
        return None
    if pid_esperado:
        try:
            pid_marcador = int(dados.get("pid") or 0)
        except Exception:
            pid_marcador = 0
        if pid_marcador and \
                pid_marcador != int(pid_esperado) and \
                _pid_vivo(pid_marcador):
            return None
    limpar_marcador_saida(pasta)
    if not isinstance(dados, dict):
        return None
    tipo = dados.get("tipo")
    if tipo not in ("dormindo", "reiniciando",
                    "desligado"):
        return None
    if desde is not None:
        try:
            quando = float(dados.get("quando") or 0)
        except Exception:
            return None
        # Folga de 10 s pra relogio/ordem de escrita.
        if quando < float(desde) - 10:
            return None
    return tipo


def descrever_codigo(codigo):
    try:
        codigo = int(codigo)
    except Exception:
        return "erro desconhecido"
    if codigo < 0:
        nomes = {
            int(signal.SIGABRT): "abortou por dentro",
            int(signal.SIGSEGV): "quebrou por dentro",
            int(signal.SIGBUS): "quebrou por dentro",
            int(signal.SIGFPE): "quebrou por dentro",
            int(signal.SIGKILL):
                "foi derrubado pelo sistema "
                "(talvez falta de memoria)",
        }
        return nomes.get(-codigo,
                         "morreu pelo sinal %d" % -codigo)
    return "saiu com erro (codigo %d)" % codigo


def _registrar_log(pasta, texto):
    try:
        caminho = os.path.join(pasta, NOME_LOG)
        if os.path.isfile(caminho) \
                and os.path.getsize(caminho) > _LOG_MAX_BYTES:
            os.remove(caminho)
        with open(caminho, "a", encoding="utf-8",
                  errors="replace") as f:
            f.write("%s %s\n" % (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                texto))
    except Exception:
        pass


def gravar_desistencia(pasta, tentativas, codigo,
                       agora=None):
    """Marcador pra proxima abertura avisar na Conversa
    que o vigia desistiu (aviso honesto, sem loop)."""
    dados = {
        "desistiu": True,
        "tentativas": int(tentativas),
        "codigo": int(codigo),
        "quando": (agora or datetime.now()).isoformat(
            timespec="seconds"),
    }
    try:
        caminho = os.path.join(pasta, ARQ_ESTADO)
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(temporario, caminho)
    except Exception:
        pass
    return dados


def ler_e_limpar_desistencia(pasta=None):
    """Janela nova: le o marcador de desistencia, apaga
    e devolve os dados (None se nao desistiu)."""
    pasta = pasta or pasta_ultron()
    caminho = os.path.join(pasta, ARQ_ESTADO)
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    try:
        os.remove(caminho)
    except Exception:
        pass
    if isinstance(dados, dict) and dados.get("desistiu"):
        return dados
    return None


def _log_abertura(pasta, texto):
    try:
        import acordar_pc as _acordar
        _acordar.registrar_log_abertura(texto, pasta=pasta)
    except Exception:
        pass


def _diario(pasta, titulo, resultado):
    try:
        import acordar_pc as _acordar
        _acordar.registrar_diario(titulo, resultado,
                                  pasta=pasta)
    except Exception:
        pass


def _abrir_log_janela(pasta):
    """Arquivo pra onde vao stdout/stderr da janela.

    No autostart nao ha terminal: sem isto, o erro que
    mata a janela cedo (display, plugin Qt) some e
    ninguem sabe por que ele nao acordou. Rotaciona
    simples pelo tamanho. None = nao deu, segue herdando.
    """
    try:
        caminho = os.path.join(pasta, NOME_LOG_JANELA)
        if os.path.isfile(caminho) and \
                os.path.getsize(caminho) > _LOG_MAX_BYTES:
            with open(caminho, encoding="utf-8",
                      errors="replace") as f:
                linhas = f.readlines()
            with open(caminho, "w", encoding="utf-8") as f:
                f.writelines(linhas[len(linhas) // 2:])
        arquivo = open(caminho, "a", encoding="utf-8",
                       errors="replace")
        arquivo.write("%s --- janela lancada pelo vigia "
                      "---\n" % datetime.now().strftime(
                          "%Y-%m-%d %H:%M:%S"))
        arquivo.flush()
        return arquivo
    except Exception:
        return None


def _notificar_desistencia(tentativas):
    # Aviso imediato se o sistema tiver notify-send;
    # sem ele, o marcador avisa na proxima abertura.
    try:
        caminho = shutil.which("notify-send")
        if not caminho:
            return False
        subprocess.run(
            [caminho, "DUKA",
             "Caí %d vezes seguidas e desisti de me "
             "reabrir sozinho pra não entrar em loop, "
             "Carlos. Me abre de novo quando puder que "
             "eu conto o que houve." % int(tentativas)],
            timeout=3, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        return True
    except Exception:
        return False


class _Vigia(object):
    """Estado do supervisor (testavel com filha falsa)."""

    def __init__(self, comando, pasta, env_base=None,
                 popen_factory=None, dormir=None,
                 agora=None, max_tentativas=MAX_TENTATIVAS,
                 esperas=ESPERAS_S, estavel_s=ESTAVEL_S,
                 notificar=None, agora_parede=None,
                 espera_fechamento=ESPERA_FECHAMENTO_S,
                 dono_vivo=None):
        self.comando = list(comando)
        self.pasta = pasta
        self.env_base = dict(
            os.environ if env_base is None else env_base)
        self.popen_factory = popen_factory or subprocess.Popen
        self.dormir = dormir or time.sleep
        self.agora = agora or time.monotonic
        self.max_tentativas = int(max_tentativas)
        self.esperas = tuple(esperas)
        self.estavel_s = float(estavel_s)
        self.notificar = notificar or _notificar_desistencia
        self.agora_parede = agora_parede or time.time
        self.espera_fechamento = float(espera_fechamento)
        self.filho = None
        self.parar_pedido = False
        # v7.12.7: vigia nunca ressuscita duplicado.
        self.dono_vivo = dono_vivo

    def _ambiente_filha(self, tentativa, codigo,
                        motivo=""):
        env = dict(self.env_base)
        env[ENV_FILHO] = "1"
        env["ULTRON_VIGIA_PAI_PID"] = str(os.getpid())
        env[ENV_TENTATIVA] = str(int(tentativa))
        env[ENV_CODIGO] = "" if codigo is None \
            else str(int(codigo))
        env[ENV_MOTIVO] = str(motivo or "")
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env["PYTHONUNBUFFERED"] = "1"
        return env

    def pedir_parada(self, *_args):
        # SIGTERM/SIGINT/SIGHUP no VIGIA = sessao
        # encerrando (logout/desligar/Ctrl+C no
        # terminal): encerra a filha e nao reabre —
        # nao briga com o sistema. Fechar so a janela
        # nao passa por aqui: a filha sai e volta.
        self.parar_pedido = True
        filho = self.filho
        if filho is not None:
            try:
                filho.terminate()
            except Exception:
                pass

    def _esperar(self, espera):
        # Espera em pedacinhos: parada pedida no meio
        # (logout/encerrar) nao espera o relogio
        # inteiro pra obedecer. False = parada pedida.
        restante = float(espera)
        while restante > 0 and not self.parar_pedido:
            passo = min(0.25, restante)
            self.dormir(passo)
            restante -= passo
        return not self.parar_pedido

    def rodar(self):
        # Abertura manual: marcador de saida que sobrou
        # de antes nao vale mais (o Carlos abriu de
        # novo — dormiu ate ele querer, e ele quis).
        limpar_marcador_saida(self.pasta,
                              preservar_vivo=True)
        tentativa_queda = 0
        voltas_fechamento = 0
        ultimo_codigo = None
        ultimo_motivo = ""
        ultima_conta = 0
        while True:
            # v7.12.7: ja tem Ultron dono vivo (outro
            # vigia/autostart/manual)? Este vigia sai
            # sem lancar filha concorrente. Registro
            # velho nao segura: o ping falha e limpa.
            _dono = self.dono_vivo
            if _dono is None:
                try:
                    import instancia_unica as _iu_vigia
                    _dono = _iu_vigia.existente_vivo
                except Exception:
                    _dono = lambda: False
            try:
                if _dono():
                    _registrar_log(
                        self.pasta,
                        "ja tem Ultron de pe; vigia "
                        "duplicado sai sem lancar "
                        "outra copia")
                    return 0
            except Exception:
                pass
            inicio = self.agora()
            inicio_parede = self.agora_parede()
            log_janela = _abrir_log_janela(self.pasta)
            try:
                extras = {}
                if log_janela is not None:
                    extras = {"stdout": log_janela,
                              "stderr": subprocess.STDOUT}
                self.filho = self.popen_factory(
                    self.comando, cwd=self.pasta,
                    env=self._ambiente_filha(
                        ultima_conta, ultimo_codigo,
                        ultimo_motivo),
                    stdin=subprocess.DEVNULL,
                    close_fds=True, **extras)
            except Exception as exc:
                _registrar_log(
                    self.pasta,
                    "nao consegui lancar a janela: %s" % exc)
                _log_abertura(
                    self.pasta,
                    "ERRO: nao consegui lancar a janela "
                    "(%s). Veja ultron-janela.log." % exc)
                if log_janela is not None:
                    try:
                        log_janela.close()
                    except Exception:
                        pass
                return 1
            pid_filho = getattr(self.filho, "pid", None)
            codigo = self.filho.wait()
            if log_janela is not None:
                try:
                    log_janela.close()
                except Exception:
                    pass
            duracao = self.agora() - inicio
            self.filho = None
            if self.parar_pedido:
                _registrar_log(
                    self.pasta,
                    "parada pedida ao vigia (sessao); "
                    "nao reabro")
                return 0
            # Dormir/reiniciar de verdade: marcador da
            # janela ou codigo combinado. Respeita ate
            # o Carlos abrir de novo (dormindo) ou a
            # instancia nova cuidar dela mesma
            # (reiniciando) — nunca duplica.
            marcador = ler_e_limpar_marcador_saida(
                self.pasta, desde=inicio_parede,
                pid_esperado=pid_filho)
            motivo = marcador or classificar_saida(codigo)
            if motivo in ("dormindo", "reiniciando",
                      "desligado"):
                _registrar_log(
                    self.pasta,
                    "saida %s (codigo %s); nao reabro"
                    % (motivo, codigo))
                return 0
            if duracao >= self.estavel_s:
                # Ficou de pe bastante: episodio novo,
                # contas recomecam.
                tentativa_queda = 0
                voltas_fechamento = 0
            ultimo_codigo = codigo
            ultimo_motivo = motivo
            if motivo == "fechamento":
                # Regra nova (v7.1.7): fechou de
                # proposito, volta sozinho em segundos,
                # sem limite — quem freia sequencia e o
                # mordomo ofendido na janela nova.
                voltas_fechamento += 1
                ultima_conta = voltas_fechamento
                _registrar_log(
                    self.pasta,
                    "fechamento de proposito (codigo "
                    "%s); volto em %ds (volta %d)"
                    % (codigo,
                       int(self.espera_fechamento),
                       voltas_fechamento))
                if not self._esperar(
                        self.espera_fechamento):
                    return 0
                continue
            # Caiu sozinho.
            if tentativa_queda >= self.max_tentativas:
                _registrar_log(
                    self.pasta,
                    "desisti depois de %d reaberturas "
                    "(ultimo codigo %s)"
                    % (tentativa_queda, codigo))
                gravar_desistencia(
                    self.pasta, tentativa_queda, codigo)
                _log_abertura(
                    self.pasta,
                    "ERRO: cai %d vezes seguidas e desisti "
                    "de reabrir sozinho pra nao entrar em "
                    "loop (ultimo codigo %s). O erro da "
                    "janela esta em ultron-janela.log."
                    % (tentativa_queda, codigo))
                _diario(
                    self.pasta,
                    "Cai varias vezes e desisti de voltar",
                    "Foram %d reaberturas seguidas sem "
                    "firmar; parei pra nao entrar em loop "
                    "e fiquei fechado ate abertura manual."
                    % tentativa_queda)
                try:
                    self.notificar(tentativa_queda)
                except Exception:
                    pass
                return int(codigo) if int(codigo) > 0 else 1
            espera = self.esperas[min(
                tentativa_queda, len(self.esperas) - 1)]
            tentativa_queda += 1
            ultima_conta = tentativa_queda
            _registrar_log(
                self.pasta,
                "caiu sozinho (codigo %s, %s); reabro em "
                "%ds (tentativa %d de %d)"
                % (codigo, descrever_codigo(codigo),
                   int(espera), tentativa_queda,
                   self.max_tentativas))
            _log_abertura(
                self.pasta,
                "cai sozinho (%s, codigo %s); meu vigia "
                "me reabre em %ds (tentativa %d de %d). "
                "Erro da janela em ultron-janela.log."
                % (descrever_codigo(codigo), codigo,
                   int(espera), tentativa_queda,
                   self.max_tentativas))
            _diario(
                self.pasta, "Cai sozinho",
                "Queda (%s, codigo %s); o vigia reabre "
                "em %ds (tentativa %d de %d)."
                % (descrever_codigo(codigo), codigo,
                   int(espera), tentativa_queda,
                   self.max_tentativas))
            if not self._esperar(espera):
                return 0


def supervisionar(comando=None, pasta=None, argv=None):
    pasta = pasta or pasta_ultron()
    # v7.23.2 DUKA: vigia lancado direto de .../jarvis
    # agenda a migracao externa e sai; o ajudante
    # relanca de DUKA com o proprio vigia.
    try:
        import migracao_duka as _mig_duka
        if _mig_duka.agendar_e_sair(
                pasta=pasta,
                argv_extra=list(argv if argv is not None else sys.argv[1:])):
            return 0
    except Exception:
        pass
    if comando is None:
        argumentos = [str(a) for a in
                      (sys.argv[1:] if argv is None else argv)
                      if str(a) != "--sem-vigia"]
        comando = [sys.executable or "python3",
                   os.path.join(pasta, "entalho.py")] \
            + argumentos
    vigia = _Vigia(comando, pasta)
    sinais = [signal.SIGTERM, signal.SIGINT]
    if getattr(signal, "SIGHUP", None) is not None:
        sinais.append(signal.SIGHUP)
    for sinal in sinais:
        try:
            signal.signal(sinal, vigia.pedir_parada)
        except Exception:
            pass
    return vigia.rodar()


if __name__ == "__main__":
    sys.exit(supervisionar())
