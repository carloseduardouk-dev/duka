# pilula_estado.py — Ultron v7.15.3
# Logica pura da pilula (sem Qt): hover anti-flicker,
# geometria travada, ultima aba, texto elidido e
# icone unico. Video real 2026-12-16: duas pilulas
# sobrepostas, pilula esticando/dividindo no hover,
# texto cortado e dois icones na transicao.
# Causa: animacao de min/max dentro de janela ja
# redimensionada + hover imediato + filha mostrando
# pilula antes do pai sair. Aqui fica a regra; o
# entalho so aplica.
import os
import re

VERSAO = "v7.16.1"
ATRASO_HOVER_MS = 180
ZONA_MORTA_PX = 4
LARGURA_COMPACTA = 360
ALTURA_COMPACTA = 40


def dentro_zona_util(x, y, largura, altura,
                     zona=ZONA_MORTA_PX):
    """Cursor dentro da pilula longe da borda.

    Encostar 1-2 px na borda nao abre: era o
    abre/fecha tremendo ao passar raspando.
    """
    try:
        x, y = int(x), int(y)
        largura, altura = int(largura), int(altura)
    except Exception:
        return False
    zona = max(0, int(zona))
    return (zona <= x < largura - zona
            and zona <= y < altura - zona)


class HoverPilula(object):
    """Maquina de estados do hover, testavel.

    modo mouse: entrar agenda abrir apos o atraso;
    sair antes cancela; entrar de novo nao reagenda
    em loop. modo clicar: hover nunca abre.
    """

    def __init__(self, modo="mouse",
                 atraso_ms=ATRASO_HOVER_MS):
        self.modo = "clicar" if str(modo).lower() \
            .startswith("clic") else "mouse"
        self.atraso_ms = max(0, int(atraso_ms))
        self._agendado_em = None
        self._dentro = False

    def definir_modo(self, modo):
        self.modo = "clicar" if str(modo).lower() \
            .startswith("clic") else "mouse"
        if self.modo == "clicar":
            self._agendado_em = None

    def entrou(self, agora_ms, dentro_util=True):
        """True se deve agendar a abertura agora."""
        self._dentro = True
        if self.modo != "mouse" or not dentro_util:
            return False
        if self._agendado_em is not None:
            return False
        self._agendado_em = int(agora_ms)
        return True

    def saiu(self):
        self._dentro = False
        self._agendado_em = None

    def deve_abrir(self, agora_ms):
        if self._agendado_em is None or not self._dentro:
            return False
        if int(agora_ms) - self._agendado_em \
                >= self.atraso_ms:
            self._agendado_em = None
            return True
        return False

    @property
    def agendado(self):
        return self._agendado_em is not None


def geometria_alvo(expandido, largura_expandida,
                   altura_expandida,
                   largura_compacta=LARGURA_COMPACTA,
                   altura_compacta=ALTURA_COMPACTA):
    """Tamanho final travado, sem quadro intermediario.

    A troca e instantanea e atomica: moldura e janela
    no mesmo tamanho final, nunca animando min/max
    por dentro (era o esticar/dividir do video).
    """
    if expandido:
        return (max(80, int(largura_expandida)),
                max(24, int(altura_expandida)))
    return (max(80, int(largura_compacta)),
            max(24, int(altura_compacta)))


def aba_ao_expandir(ultima_aba, total_abas,
                    pendente=None, padrao=1):
    """Ultima aba usada, previsivel.

    Pendente explicita manda; senao ultima valida
    (nunca a pilula, indice 0); senao padrao.
    """
    total = max(1, int(total_abas or 1))
    for candidato in (pendente, ultima_aba, padrao):
        try:
            indice = int(candidato)
        except Exception:
            continue
        if 1 <= indice < total:
            return indice
    return 1 if total > 1 else 0


def aba_ao_expandir_pilula(total_abas=2):
    """Clique/hover na pilula abre SEMPRE no Inicio.

    Ordem do Senhor 18/12: pilula nao volta pra
    Conversa nem pra ultima aba; Inicio primeiro.
    """
    return 1 if int(total_abas or 0) > 1 else 0


def elidir_texto(texto, limite=42):
    """Texto da pilula nunca cortado seco.

    Corta em fronteira de palavra com reticencias;
    o inteiro vai no tooltip (quem chama).
    """
    texto = re.sub(r"\s+", " ", str(texto or "")).strip()
    limite = max(8, int(limite))
    if len(texto) <= limite:
        return texto
    corte = texto[:limite - 1]
    if " " in corte:
        corte = corte.rsplit(" ", 1)[0]
    return corte.rstrip(" ,;:·-") + "…"


def planejar_icones(arquivos):
    """Icone unico na area de trabalho.

    arquivos: [{nome, exec}] dos .desktop da pasta.
    Canonico = ultron.desktop. Extra = outro .desktop
    cujo Exec aponta pro entalho.py/Ultron (duplicado
    da transicao). Arquivo alheio nunca entra.
    Devolve {manter, extras} com nomes.
    """
    manter = None
    extras = []
    for arq in arquivos or []:
        if not isinstance(arq, dict):
            continue
        nome = str(arq.get("nome") or "")
        if not nome.lower().endswith(".desktop"):
            continue
        execucao = str(arq.get("exec") or "")
        nosso = "entalho.py" in execucao or \
            re.search(r"\bultron\b", execucao,
                      re.IGNORECASE) is not None
        if nome == "ultron.desktop":
            manter = nome
        elif nosso:
            extras.append(nome)
    if manter is None and extras:
        # Sem canonico, o primeiro nosso vira o unico
        # e os demais sao extras (nao apaga o ultimo).
        manter = extras.pop(0)
    return {"manter": manter, "extras": extras}


def ler_icones_desktop(pasta):
    """Le nome+Exec dos .desktop de uma pasta."""
    achados = []
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return achados
    for nome in nomes:
        if not nome.lower().endswith(".desktop"):
            continue
        execucao = ""
        try:
            with open(os.path.join(pasta, nome),
                      encoding="utf-8",
                      errors="replace") as f:
                for linha in f:
                    if linha.startswith("Exec="):
                        execucao = linha[5:].strip()
                        break
        except Exception:
            continue
        achados.append({"nome": nome,
                        "exec": execucao})
    return achados


def dono_pode_desenhar(trava_segurada,
                       pai_reinicio_vivo=False):
    """So o dono da trava desenha pilula/painel.

    Filha de reinicio com pai vivo espera escondida:
    o pai some primeiro, ela assume e so entao
    aparece — nunca duas pilulas sobrepostas.
    """
    return bool(trava_segurada)


# v7.12.9: um ritmo so pra pilula. Antes eram 3
# timers brigando (letreiro 6 s, texto 30 s,
# repintura 60 s); agora 1 tick de 6 s decide o
# que fazer: girar letreiro todo tick, texto base
# a cada 5 ticks (30 s), repintura a cada 10
# (60 s). Painel aberto: nada gira, so repintura
# de seguranca. Letreiro desligado: sem giro.
TICK_PILULA_MS = 6000
TICKS_TEXTO_BASE = 5
TICKS_REPINTURA = 10


class RitmoPilula(object):
    """Agenda pura do tick unico da pilula."""

    def __init__(self):
        self._tick = 0

    def avancar(self, expandido=False,
                letreiro_ligado=False):
        self._tick += 1
        return {
            "girar_letreiro": bool(
                letreiro_ligado and not expandido),
            "texto_base": bool(
                not expandido
                and self._tick % TICKS_TEXTO_BASE == 0),
            "repintar": bool(
                self._tick % TICKS_REPINTURA == 0),
        }
