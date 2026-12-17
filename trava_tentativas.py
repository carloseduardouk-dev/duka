# trava_tentativas.py — Ultron v7.12.2
# Licao do reel @duckstreak (defesa): PIN de 4
# digitos sem limite de tentativas cai rapido
# (exemplo: tentativa 1698). Com trava de 5
# tentativas + espera de 15 min, o mesmo ataque
# leva ~3,5 dias. Hash lento sozinho segura so
# ~78 s. Regra da casa: TODA porta (login,
# codigo, painel, HA, Telegram) tem trava de
# tentativas com espera CRESCENTE e alerta de
# insistencia; PIN curto sozinho nunca protege
# coisa importante.
# Logica pura e testavel: estado e dict simples
# que quem chama guarda onde ja guarda o seu.
import time

MAX_FALHAS = 5
ESPERA_BASE_S = 15 * 60          # 15 min
ESPERA_MAX_S = 24 * 60 * 60      # teto 1 dia


def estado_novo():
    return {"falhas": 0, "nivel": 0,
            "bloqueado_ate": 0, "alertado": False}


def espera_do_nivel(nivel):
    """Espera crescente: 15, 30, 60, 120... min,
    com teto de 1 dia."""
    nivel = max(0, int(nivel or 0))
    return min(ESPERA_BASE_S * (2 ** nivel),
               ESPERA_MAX_S)


def espera_restante(estado, agora=None):
    agora = time.time() if agora is None else agora
    return max(0, int((estado or {}).get(
        "bloqueado_ate") or 0) - int(agora))


def bloqueado(estado, agora=None):
    return espera_restante(estado, agora) > 0


def registrar_falha(estado, agora=None):
    """Conta 1 falha. Ao bater MAX_FALHAS, tranca
    com espera crescente e marca alerta de
    insistencia (1x por episodio de trava).
    Devolve dict com o que aconteceu."""
    agora = time.time() if agora is None else agora
    estado = estado if isinstance(estado, dict) \
        else estado_novo()
    if bloqueado(estado, agora):
        # Insistir durante a trava nao encurta
        # nada nem conta como tentativa nova.
        return {"estado": estado, "trancou": False,
                "insistiu_trancado": True,
                "espera_s": espera_restante(
                    estado, agora),
                "alertar": False}
    estado["falhas"] = int(
        estado.get("falhas") or 0) + 1
    if estado["falhas"] >= MAX_FALHAS:
        espera = espera_do_nivel(
            estado.get("nivel") or 0)
        estado["bloqueado_ate"] = int(agora) + espera
        estado["nivel"] = int(
            estado.get("nivel") or 0) + 1
        estado["falhas"] = 0
        alertar = not estado.get("alertado")
        estado["alertado"] = True
        return {"estado": estado, "trancou": True,
                "insistiu_trancado": False,
                "espera_s": espera,
                "alertar": alertar}
    return {"estado": estado, "trancou": False,
            "insistiu_trancado": False,
            "espera_s": 0, "alertar": False,
            "restam": MAX_FALHAS - estado["falhas"]}


def registrar_sucesso(estado):
    """Acertou: zera falhas e nivel (dono de
    verdade nao herda castigo)."""
    return estado_novo()


def texto_espera(segundos):
    segundos = int(segundos or 0)
    if segundos >= 3600:
        return "%d h %02d min" % (
            segundos // 3600,
            (segundos % 3600) // 60)
    if segundos >= 60:
        return "%d min" % (segundos // 60)
    return "%d s" % segundos


def texto_licao_pin():
    """A licao, simples, com os numeros do reel."""
    return (
        "Lição de defesa, Senhor (reel do "
        "@duckstreak): PIN de 4 dígitos sem limite "
        "de tentativas cai rápido — no exemplo, na "
        "tentativa 1698. Com trava de 5 tentativas "
        "+ espera de 15 min, o mesmo ataque leva "
        "~3,5 dias. E hash lento sozinho segura só "
        "~78 s: quem protege é a trava, não o "
        "disfarce da senha.\n"
        "Regra da casa, que eu sigo em toda porta "
        "que controlo: trava de tentativas com "
        "espera crescente (15, 30, 60 min...) e "
        "alerta quando alguém insiste. PIN curto "
        "sozinho nunca protege coisa importante — "
        "senha longa e única + trava + segundo "
        "fator quando der.\n"
        + guia_portas_externas())


def guia_portas_externas():
    """Onde eu nao controlo (HA, roteador, painel
    de aparelho), o guia pro Senhor ligar a
    mesma trava."""
    return (
        "Nas portas de fora do meu controle, "
        "Senhor:\n"
        "• Home Assistant: liga o banimento por "
        "tentativas de login (ip_ban) e o segundo "
        "fator na sua conta; senha longa e única.\n"
        "• Roteador/repetidor: troca a senha de "
        "admin (nunca a de fábrica), desliga "
        "acesso remoto e WPS; se tiver trava de "
        "login, liga.\n"
        "• Painel de câmera/aparelho: nada de PIN "
        "curto sozinho — senha forte, sem nuvem "
        "quando der, sem porta aberta pra fora.\n"
        "• Telegram: código de pareamento meu já "
        "tem trava (5 erros queimam o código e "
        "trancam com espera crescente); sua conta "
        "com senha de duas etapas ligada.")
