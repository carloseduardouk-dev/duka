# papel_vivo_varredura.py — Ultron v7.6.7
# v7.6.7 (pedido do Senhor): "Varredura PC descobrir
# botoes possiveis." Varredura leve, SO LEITURA, pra
# descobrir quais botoes do papel vivo sao reais
# neste PC — nada fingido, nada instalado, sem sudo,
# sem rede nova, sem arquivo pessoal/senha/conversa:
# so which/.desktop de programas conhecidos e
# capacidades que o proprio Ultron ja anuncia
# (Casa/HA com token guardado, TV pareada por ADB,
# camera em /dev/video*, modulos do agente/biblioteca
# presentes). Sem certeza = "nao sei"/indisponivel
# com motivo curto, nunca inventa.
# Sondas injetaveis pros testes com ambiente falso:
#   varrer(which=falso, existe_desktop=falso,
#          capacidades={...}, video_existe=falso)
import glob
import os
import shutil
from datetime import datetime

import papel_vivo

# Programas conhecidos por botao (ordem de preferencia
# no Mint/Cinnamon dele primeiro).
_PROGRAMAS = {
    "navegador": ("firefox", "chromium",
                  "chromium-browser", "google-chrome",
                  "brave-browser", "vivaldi"),
    "arquivos": ("nemo", "nautilus", "thunar",
                 "dolphin", "pcmanfm", "caja"),
    "terminal": ("gnome-terminal", "tilix", "konsole",
                 "xfce4-terminal", "kitty", "alacritty",
                 "mate-terminal", "xterm"),
    "telegram": ("telegram-desktop", "telegram"),
}
_DESKTOPS = {
    "telegram": ("org.telegram.desktop.desktop",
                 "telegramdesktop.desktop",
                 "telegram.desktop"),
    "navegador": ("firefox.desktop",
                  "chromium.desktop",
                  "google-chrome.desktop"),
}
_PASTAS_DESKTOP = ("/usr/share/applications",
                   "/usr/local/share/applications",
                   "~/.local/share/applications",
                   "/var/lib/flatpak/exports/share/"
                   "applications",
                   "~/.local/share/flatpak/exports/"
                   "share/applications")


def _existe_desktop_real(nome_arquivo):
    for pasta in _PASTAS_DESKTOP:
        caminho = os.path.join(
            os.path.expanduser(pasta), nome_arquivo)
        if os.path.isfile(caminho):
            return True
    return False


def _video_real():
    try:
        return bool(glob.glob("/dev/video[0-9]*"))
    except Exception:
        return False


def _capacidades_reais():
    """Capacidades do Ultron ja existentes, leitura
    local barata (sem rede): token da Casa guardado,
    TV pareada, modulos presentes. Falha = nao sei
    (False com motivo honesto no catalogo)."""
    caps = {}
    try:
        import casa_ha
        caps["casa_token"] = bool(casa_ha.tem_token())
        caps["casa_pronta"] = bool(
            casa_ha.ha_pronto_local())
    except Exception:
        caps["casa_token"] = False
        caps["casa_pronta"] = False
    # v7.7.4: TV so pelo HA; sem pareamento direto.
    caps["tv_pareada"] = caps.get("casa_pronta", False)
    for chave, modulo in (("agente", "agente_pessoal"),
                          ("biblioteca",
                           "biblioteca_offline")):
        try:
            __import__(modulo)
            caps[chave] = True
        except Exception:
            caps[chave] = False
    return caps


def varrer(which=None, existe_desktop=None,
           capacidades=None, video_existe=None,
           agora=None):
    """Catalogo de botoes possiveis neste PC:
    {"quando": iso, "botoes": {id: {"disponivel": bool,
    "detalhe": frase curta, "programa": nome ou ""}}}.
    Rapido (which/stat), sem travar interface/olhos."""
    which = which or shutil.which
    existe_desktop = existe_desktop or _existe_desktop_real
    video_existe = video_existe or _video_real
    caps = capacidades if capacidades is not None \
        else _capacidades_reais()
    botoes = {}

    def por(id_, disponivel, detalhe, programa=""):
        botoes[id_] = {"disponivel": bool(disponivel),
                       "detalhe": detalhe,
                       "programa": programa}

    # Capacidades centrais do Ultron: sempre reais.
    por("painel", True, "abre o painel do Ultron")
    por("conversa", True, "abre a Conversa")
    por("musica", True, "abre a tela Música")
    por("atualizar", True,
        "abre Atualizar o Ultron")
    if caps.get("casa_pronta"):
        por("casa", True, "Casa pronta (HA com token)")
    elif caps.get("casa_token"):
        por("casa", True,
            "token da Casa guardado; abre a tela Casa")
    else:
        # Abrir a tela Casa e real (e onde cola o
        # token); controlar a casa e que nao finge.
        por("casa", True,
            "sem token do HA ainda; abre pra configurar")
    if video_existe():
        por("foto", True, "câmera detectada (/dev/video)")
    else:
        por("foto", False,
            "não achei câmera em /dev/video")
    # Programas instalados conhecidos.
    for bid, candidatos in _PROGRAMAS.items():
        achado = ""
        for nome in candidatos:
            try:
                if which(nome):
                    achado = nome
                    break
            except Exception:
                continue
        if not achado:
            for arquivo in _DESKTOPS.get(bid, ()):
                try:
                    if existe_desktop(arquivo):
                        achado = arquivo.replace(
                            ".desktop", "")
                        break
                except Exception:
                    continue
        if achado:
            por(bid, True, "instalado: %s" % achado,
                programa=achado)
        elif bid == "telegram":
            por(bid, False,
                "Telegram do PC não achei; o bot segue "
                "na tela Celular")
        else:
            por(bid, False,
                "não achei instalado neste PC")
    # YouTube no PC vive na tela Musica (real); com
    # navegador, melhor ainda.
    if botoes["navegador"]["disponivel"]:
        por("youtube", True,
            "YouTube na tela Música/navegador")
    else:
        por("youtube", True, "YouTube na tela Música")
    if caps.get("agente"):
        por("resumo", True,
            "resumo do dia (permissões mandam)")
    else:
        por("resumo", False, "agente pessoal ausente")
    if caps.get("biblioteca"):
        por("biblioteca", True, "biblioteca offline")
    else:
        por("biblioteca", False,
            "biblioteca offline ausente")
    if caps.get("tv_pareada") or caps.get("casa_pronta"):
        por("youtube_tv", True,
            "HA pronto: abre YouTube na TV pelo "
            "assistente da casa")
    else:
        por("youtube_tv", False,
            "HA não pronto pra TV")
    quando = (agora or datetime.now()).isoformat(
        timespec="seconds")
    return {"quando": quando, "botoes": botoes}


def texto_resumo(resultado):
    botoes = (resultado or {}).get("botoes") or {}
    disponiveis = [papel_vivo.ROTULOS_BOTOES[bid]
                   for bid in papel_vivo.IDS_BOTOES
                   if (botoes.get(bid) or {}).get(
                       "disponivel")]
    indisponiveis = [papel_vivo.ROTULOS_BOTOES[bid]
                     for bid in papel_vivo.IDS_BOTOES
                     if bid in botoes
                     and not botoes[bid].get(
                         "disponivel")]
    texto = ("Varri o PC, Senhor: %d botões "
             "possíveis (%s)."
             % (len(disponiveis),
                ", ".join(disponiveis) or "nenhum"))
    if indisponiveis:
        texto += (" Indisponíveis: %s — motivo na "
                  "aba Ultron > Papel vivo."
                  % ", ".join(indisponiveis))
    return texto
