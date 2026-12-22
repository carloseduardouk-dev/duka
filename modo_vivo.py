# modo_vivo.py — Ultron v7.6.8 (base v7.6.3)
# v7.6.8 (ordens do Senhor: 'Dormi nao dormiu,
# olhos desligou' + 'Webcam sempre religa, nunca
# desaprende'): sono e estado unico/atomico —
# dormindo pausa o Modo Vivo inteiro (ativo=False)
# e so ele mantem olhos fechados; vigia de saude
# dos olhos (verificar_saude_olhos, chamado pelo
# timer do entalho) religa thread morta com
# backoff curto crescente, indefinidamente
# acordado, sem loop apertado; camera ocupada/
# sem_camera ja retenta dentro dos olhos com
# backoff e confissao 1x por episodio. Governador
# degrada papel/animacao/cerebro antes, olhos
# nunca. Estado/aprendizado grava atomico com
# backup (persistencia.py).
# v7.6.3: reconhecimento com certeza alta posta
# foto+legenda no correio (1 por episodio, so a mais
# nova fica la; Telegram nao apaga nada), em thread
# pra rclone nao travar os olhos. Fraco/sem nome nao
# posta. Nome so com certeza alta (rosto.py).
# v7.4.8: estado_olhos expoe quadro_fresco/fonte do
# quadro (previa/vigia/gravacao alimentam, olhos.py)
# pra foto pedida nao barrar com a previa ativa.
# v7.4.6 (print: webcam desativada apos reiniciar):
# olhos religam SOZINHOS ao voltar (garantir_
# olhos na abertura/foto/pergunta), estado
# "olhos ligados" persiste, e so "dorme"/ordem
# explicita (flag dormindo persistida) mantem
# fechado entre reinicios/atualizacoes. Camera
# que falha ao religar: backoff curto nos olhos
# + aviso curto 1x por episodio, sem spam.
# v7.4.3: despacho de presenca com trava anti-repeticao
# (mesmo aviso em 2 min nao sai de novo pra Conversa/
# Telegram/voz); a trava principal e persistida no
# detector (presenca_casa), esta e cinto e suspensorio.
# v7.4.2 REGRA DURA: olhos ligados sempre — governador
# nunca fecha/pausa olho (so "dorme"/ordem dele).
# Pausa legada da versao velha religa na hora, com
# aviso curto. Avisos usam o tratamento ("Senhor").
# v7.3.8: atividade no PC (teclado/mouse) vai junto
# na leitura dos olhos — segura o falso "saiu".
# v7.3.6: entrou/saiu do quarto basico (presenca_casa)
# avisa Conversa + Telegram 1x por transicao; a saudacao
# antiga da presenca (cooldown de 1 h, fila anti-spam e
# cerebro) nao duplica nem engole mais a volta. Estado
# real dos olhos confessado (estado_olhos).
# v7.2.9: comando copiado no terminal (comando_
# copiado.py): oferta de rodar com explicacao/risco,
# execucao so com sim (reforcado digitado no risco
# alto), saida resumida mascarada na Conversa e
# Diario honesto sem segredo. Anti-spam do clipboard
# em percepcao_tela.py.
# v7.1.1 (print do Carlos): organizar criando pasta anuncia
# NA HORA na Conversa o que criou, onde, por que e o "desfaz
# isso" (importante: fura silencio/teto, nunca some na fila
# anti-spam). Diario guarda pastas_criadas/pastas_usadas/
# local/arquivos_movidos estruturados pra explicacao local
# (respostas_locais.py) responder a verdade sem cerebro.
# "desfaz isso" desfaz a ultima organizacao e tira a pasta
# criada se ela ficar vazia.
# v6.9.9: (1) ele se reconhece na rede — varredura garante
# o proprio PC no registro (rede_vigia.garantir_proprio) e
# descoberta ignora anuncio da casa; (2) sede de sabedoria
# (sabedoria.py): 1x por dia, fora do silencio, escolhe um
# assunto, pesquisa, guarda fato com fonte e conta na
# Conversa sem spam; interruptor sede_sabedoria; o freio e
# a Muse — aprendizado vai no correio e regra de
# comportamento so vale com APROVO dela na carta, lido na
# conferencia do correio.
# v6.9.3 (roadmap): briefing da manha pelo correio
# (briefing.py — URGENTE/RESPONDER/AGENDA, sem inventar
# item, sem repetir, silencio de madrugada, comando
# "briefing"/"resumo da manha", interruptor e horario
# pelo chat/Diario) e autoatualizacao pelo correio com
# toggle desligado por padrao (atualizador.py: zip novo
# na pasta do correio so avisa uma vez; ligado, valida
# e instala e o entalho reinicia). A conferencia do
# correio que ja existia (acordar + 1x/dia) e o gatilho;
# a vigia horaria tambem apresenta briefing pendente
# quando o horario configurado chega.
# v7.1.9: atualizacao comum automatica quando aparece
# (vigia a cada 15 min, sem pedir sim, avisando o que
# fez; reinicio nunca sozinho) + olhos visiveis na
# area de trabalho. v6.9.2: atualizar o PC pelo chat:
# confere pendentes sem sudo, conta e pede o sim, instala
# em thread com progresso (senha guardada via sudo -S ou
# pkexec), confere recontando, avisa reinicio sem nunca
# reiniciar sozinho. Diario registra conferir/atualizar/
# recusar; a senha nunca entra em registro nenhum.
# v6.9.1: percepcao de tela + clipboard inteligente
# (percepcao_tela.py): janela em foco na leitura leve que
# ja existia (xdotool, reserva xprop), titulo sensivel
# mascarado e nunca registrado/comentado, comentario de
# mordomo com anti-spam (substitui o comentario de
# programa da presenca, sem duplicar e sem gastar
# cerebro), captura de imagem SO sob pedido explicito
# ('o que voce ta vendo?') em temporario apagado apos o
# uso, visao pelo Gemini se houver chave (sem chave,
# honestidade: descreve a janela). Clipboard: oferta
# traduzir/resumir/corrigir/explicar, segredo ignorado
# por completo. Interruptores olhos_tela/
# clipboard_inteligente no estado, Diario e chat.
# v6.8.4: instalar ferramenta que falta (instalador.py:
# catalogo fechado da casa — kdeconnect pro S23, adb pra
# tablet/TV, ssh/smb/cifs/avahi pra outro PC e descoberta;
# pkexec com a janela de senha do sistema pro Carlos, senha
# nunca no chat/guardada, confere antes/depois, Diario) e
# descoberta de aparelhos mDNS/SSDP (descoberta_rede.py:
# identifica tipo/modelo, nomeia, tenta caminho aberto,
# aparelho que exige app do fabricante vira pedido pra
# Muse no correio, sem fingir conexao). Proposta de
# instalacao e aviso de aparelho novo: uma vez, sem spam,
# respeitando Modo Vivo e silencio da madrugada. Instalar
# NAO entra no catalogo autonomo do LLM: ele propoe, o
# Carlos aprova na Conversa e na janela de senha.
# v6.8.2: recado direto do Carlos pra Muse pelo chat
# ("mande mensagem pro muse falando que ...") executa local,
# sem cerebro: enviar_recado_muse escreve o pedido do dia,
# sincroniza na hora e confirma na Conversa; se a
# sincronizacao falhar (ou o correio estiver desligado),
# guarda o pedido local e avisa honestamente.
# v6.8.1: anuncio do governador sem spam — governador semeado
# com o estado persistido, avaliacao serializada com trava
# (thread de abertura + tick nao anunciam em dobro) e anuncio
# na Conversa so com mudanca real de perfil/caminho, pela
# trava persistida de hardware.avaliar_anuncio (mesma mensagem
# nunca duas vezes; sem mudanca, no maximo 1/hora).
# v6.7.14: governador de hardware (hardware.py) no servico —
# inventario do PC, conexao medida, perfil leve/equilibrado/
# caprichado e gestao continua de recursos: se pesar, reduz/
# pausa o degradavel e troca nuvem<->local; com folego, volta
# a caprichar gradualmente. Diario registra, Conversa so o
# relevante. Essencial nunca morre (conversa/comandos, vigia
# manual, atualizador). Voz continua desligada.
# v6.7.13: reflexao noturna (reflexao.py) no ciclo --
# pensa quieto a noite (Diario + conversas do dia),
# conclusoes na memoria/regras, resumo curto de manha
# pela fila anti-spam. Interruptor no estado (reflexao).
# v6.7.11: presenca viva (presenca.py + olhos.py) — percebe
# volta apos idle longo, programa/musica novos e quem entra/
# sai do quadro da webcam (olhos = percepcao, NUNCA gravacao;
# foto de desconhecido so no Modo Vigia manual), comenta como
# morador pela fila anti-spam, puxa assunto so com fato real
# do Diario/memoria, propoe ideia guardada 1x/dia e troca o
# papel de parede conforme o humor (papel_parede.py, teto
# diario + intervalo minimo, nunca de madrugada).
# v6.7.7: Autoevolucao (autoevolucao.py) -- 1x por dia ou no
# chat ele revisa Diario/memoria/cerebros/PC/desempenho, gera
# 3 ideias, aplica sozinho so autoajuste do catalogo fechado e
# guarda ideia de codigo novo pra proxima versao (nao reescreve
# o proprio codigo). Percepcao adaptativa: PC ocupado = percebe
# menos; tempos medidos em desempenho.py.
# O Ultron como morador autonomo do PC do Carlos: percebe o estado
# da maquina numa thread propria, decide sozinho o que fazer
# (regras locais + cerebro, quando vale a pena) e AGE sem pedir
# permissao — foi o que ele pediu: controle total.
#
# REGRA DE OURO DE SEGURANCA: o LLM nunca executa comando livre.
# Ele so escolhe UMA acao de um catalogo fechado (CATALOGO), com
# parametros validados por tipo/faixa/caminho. Acao fora do
# catalogo ou parametro invalido = recusada e registrada no
# diario. Sem internet/sem chave, as regras locais decidem.
#
# GUARDRAILS (engenharia, nao permissao — declarados na tela e
# no LEIA-ME):
# - Arquivo do sistema operacional nao pode apagar. Bloqueio
#   rigido de /, /usr, /etc, /bin, /sbin, /lib, /lib64, /boot,
#   /var, /opt, /root, /proc, /sys e /dev: nenhuma acao apaga,
#   move, renomeia ou altera nada nesses caminhos — nem com sudo
#   (o Modo Vivo nunca usa sudo), nem se o LLM pedir, nem se uma
#   regra local mandar. A validacao resolve o caminho real
#   (symlink dentro da home apontando pra /etc e recusado) ANTES
#   de qualquer operacao. Recusa = nao executa + diario explica.
# - Territorio dele e a home do Carlos; ~/.cache e /tmp sao a
#   excecao pra limpeza. Fora disso, nao mexe.
# - Arquivo que ele tira das pastas da home (Downloads,
#   documentos, instaladores, capturas...) nunca apaga de vez:
#   move pra quarentena (~/.local/share/ultron/quarentena), com
#   retencao de 30 dias e restauracao pelo Diario. So depois
#   dos 30 dias na quarentena apaga de vez.
# - Lixeira e diferente (v6.7.2): e conteudo que o proprio
#   Carlos ja apagou. Item antigo na lixeira (30+ dias) a
#   limpeza autonoma apaga DE VEZ (Trash/files + .trashinfo),
#   liberando o espaco de verdade — nada de quarentena pra
#   lixeira. Cache/temporarios tambem apagam de vez (sao
#   regeneraveis), so dentro de ~/.cache e de /tmp.
# - Acao com resultado zero nao vira registro (v6.7.2): nada de
#   "Guardei 0 instaladores" no Diario nem na Conversa. Diario
#   e Conversa dizem a verdade: "apaguei de vez" x "movi pra
#   quarentena", com contagem e espaco quando houver.
# - Nunca fecha processo do sistema, do ambiente grafico nem o
#   proprio Ultron. Nunca desliga nem reinicia o PC sozinho.
# - Toda acao fica no diario (diario_ultron.json), com desfazer
#   quando possivel. O que vale contar vira mensagem na tela
#   Conversa, com limite anti-spam por intensidade e silencio
#   de madrugada (salvo algo importante).
#
# Sem Qt aqui (mesmo padrao do vigia.py): thread + ouvintes. O
# motor recebe home/relogio/executores por fora, pra testar numa
# pasta temporaria com HOME falso, sem tocar na home real.
import hashlib
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import threading
import time
import unicodedata
import zipfile
from datetime import datetime, timedelta

try:
    import psutil
except Exception:
    psutil = None

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "modo_vivo.json"
ARQUIVO_DIARIO = "diario_ultron.json"
RETENCAO_QUARENTENA_DIAS = 30
MAX_ENTRADAS_DIARIO = 2000

# Bloqueio rigido: arquivo do sistema operacional nao pode apagar.
CAMINHOS_SISTEMA_BLOQUEADOS = (
    "/", "/usr", "/etc", "/bin", "/sbin", "/lib", "/lib64",
    "/boot", "/var", "/opt", "/root", "/proc", "/sys", "/dev",
)
# Dentro da home, pastas de credencial tambem sao intocaveis.
PASTAS_PROTEGIDAS_HOME = (
    ".ssh", ".gnupg", ".password-store",
    os.path.join(".local", "share", "keyrings"),
)

INTENSIDADES = ("calmo", "normal", "agitado")
# Segundos entre decisoes, mensagens de conversa por hora,
# acoes por ciclo e espera minima entre chamadas ao LLM.
INTERVALO_DECISAO_S = {"calmo": 900, "normal": 300, "agitado": 60}
LIMITE_CONVERSA_HORA = {"calmo": 2, "normal": 6, "agitado": 15}
MAX_ACOES_CICLO = {"calmo": 1, "normal": 2, "agitado": 4}
ESPERA_LLM_S = {"calmo": 6 * 3600, "normal": 2 * 3600,
                "agitado": 30 * 60}
INTERVALO_REDE_S = {"calmo": 900, "normal": 300, "agitado": 120}
# Carencia da primeira abertura: avisa no chat e so comeca a
# mexer depois disso (ninguem e pego de surpresa).
CARENCIA_PRIMEIRA_VEZ_S = 45

FRASE_REGRA_SISTEMA = "arquivo do sistema operacional não pode apagar"

_PADRAO_DOCUMENTO = re.compile(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b")

# Processos que o Modo Vivo NUNCA fecha: sistema, ambiente
# grafico, audio, rede e o proprio Ultron (pid proprio/pai e
# cmdline com entalho.py tambem sao protegidos na validacao).
PROCESSOS_ESSENCIAIS = {
    "systemd", "init", "kthreadd", "xorg", "xwayland", "cinnamon",
    "cinnamon-sessio", "cinnamon-session", "gnome-shell", "kwin",
    "kwin_x11", "kwin_wayland", "plasmashell", "xfwm4", "marco",
    "muffin", "mutter", "dbus-daemon", "dbus-broker",
    "networkmanager", "pulseaudio", "pipewire", "wireplumber",
    "lightdm", "gdm", "gdm3", "sddm", "polkitd", "udevd",
    "systemd-udevd", "systemd-logind", "systemd-journal",
    "systemd-journald", "bash", "zsh", "sh", "fish", "login",
    "sshd", "cron", "rsyslogd", "accounts-daemon", "udisksd",
    "gvfsd", "at-spi-bus-laun", "at-spi2-registry", "dconf-service",
    "gnome-keyring-d", "cinnamon-screen", "cinnamon-settings",
    "nemo-desktop", "csd-media-keys", "csd-power", "csd-xsettings",
}

# Lista fechada de aplicativos (abrir/fechar): nome -> candidatos
# de comando e nomes de processo. Nada de comando livre.
APLICATIVOS = {
    "navegador": {"rotulo": "navegador",
                  "comandos": ["firefox", "chromium", "google-chrome"],
                  "processos": ["firefox", "chromium", "chrome"]},
    "arquivos": {"rotulo": "arquivos",
                 "comandos": ["nemo", "nautilus", "thunar"],
                 "processos": ["nemo", "nautilus", "thunar"]},
    "terminal": {"rotulo": "terminal",
                 "comandos": ["gnome-terminal", "xfce4-terminal",
                              "konsole", "xterm"],
                 "processos": ["gnome-terminal", "xfce4-terminal",
                               "konsole", "xterm"]},
    "calculadora": {"rotulo": "calculadora",
                    "comandos": ["gnome-calculator", "galculator",
                                 "kcalc"],
                    "processos": ["gnome-calculato", "galculator",
                                  "kcalc"]},
    "editor de texto": {"rotulo": "editor de texto",
                        "comandos": ["xed", "gedit", "kate",
                                     "mousepad"],
                        "processos": ["xed", "gedit", "kate",
                                      "mousepad"]},
    "spotify": {"rotulo": "Spotify", "comandos": ["spotify"],
                "processos": ["spotify"]},
    "musica": {"rotulo": "música",
               "comandos": ["rhythmbox", "spotify"],
               "processos": ["rhythmbox", "spotify"]},
    "fotos": {"rotulo": "fotos", "comandos": ["xdg-open"],
              "processos": ["eog", "xviewer", "gwenview"]},
    "configuracoes": {"rotulo": "configurações",
                      "comandos": ["cinnamon-settings",
                                   "gnome-control-center"],
                      "processos": ["cinnamon-settin",
                                    "gnome-control-c"]},
}

GRUPOS_TIPO = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp",
                ".svg", ".heic"},
    "Documentos": {".doc", ".docx", ".txt", ".pdf", ".odt", ".rtf",
                   ".md"},
    "Planilhas": {".xls", ".xlsx", ".csv", ".ods"},
    "Apresentacoes": {".ppt", ".pptx", ".odp"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Musica": {".mp3", ".wav", ".ogg", ".flac", ".m4a"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz", ".xz",
                    ".bz2"},
    "Programas": {".deb", ".appimage", ".exe", ".msi", ".iso",
                  ".flatpakref"},
    "Codigo": {".py", ".js", ".html", ".css", ".json", ".sh",
               ".java", ".c", ".cpp"},
}
EXTENSOES_BACKUP = {".doc", ".docx", ".txt", ".pdf", ".odt", ".rtf",
                    ".md", ".xls", ".xlsx", ".csv", ".ods", ".ppt",
                    ".pptx", ".odp"}
EXTENSOES_INSTALADOR = {".deb", ".iso", ".exe", ".msi", ".appimage",
                        ".zip", ".rar", ".7z", ".tar", ".gz"}
EXTENSOES_PARCIAL = {".crdownload", ".part", ".download",
                     ".partial", ".tmp"}


def _estado_comodos_seguro():
    try:
        import cameras_comodos as _cc
        return _cc.estado_comodos()
    except Exception:
        return {}


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto or "")
                   if unicodedata.category(c) != "Mn")


def _sem_documento(texto):
    # Nunca guarda numero de documento em diario/nota/lembrete.
    return _PADRAO_DOCUMENTO.sub("[documento removido]",
                                 str(texto or ""))



def _titulo_diario(titulo, limite=200):
    """Titulo do Diario sem corte no meio da palavra
    (maratona 22/12: '...mostrar e da ul' truncado).
    Corta na ultima frase completa; sem frase, na
    ultima palavra inteira com reticencias."""
    t = _sem_documento(titulo).strip()
    if len(t) <= limite:
        return t
    corte = t[:limite]
    fim_frase = max(corte.rfind(". "), corte.rfind("! "),
                    corte.rfind("? "))
    if fim_frase >= limite // 2:
        return corte[:fim_frase + 1].strip()
    if " " in corte:
        corte = corte.rsplit(" ", 1)[0]
    return corte.rstrip(" ,;:") + "..."

def formatar_bytes(n):
    n = float(n or 0)
    for unidade in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unidade == "TB":
            if unidade == "B":
                return "%d B" % int(n)
            return ("%.1f %s" % (n, unidade)).replace(".", ",")
        n /= 1024.0
    return "%d B" % int(n)


# ------------------------------------------------------------------
# Estado e diario (arquivos locais ao lado dos .py)
# ------------------------------------------------------------------
def caminho_estado_padrao():
    return (os.environ.get("ULTRON_MODO_VIVO_ESTADO")
            or os.path.join(PASTA_ULTRON, ARQUIVO_ESTADO))


def caminho_diario_padrao():
    return (os.environ.get("ULTRON_MODO_VIVO_DIARIO")
            or os.path.join(PASTA_ULTRON, ARQUIVO_DIARIO))


def _estado_padrao():
    # Padrao de fabrica: LIGADO, Normal (ele pediu controle
    # total), com aviso claro no chat na primeira vez e carencia
    # antes da primeira acao. Vigia de rede ligada junto.
    return {"ligado": True, "intensidade": "normal",
            "pausado": False, "vigia_rede": False,
            "primeira_vez": True, "energia": 70, "humor": "animado",
            "expressao": "Feliz", "comentarios_hora": [],
            "ultima_acao": {}, "ultima_decisao_llm": 0,
            "assinatura_llm": "", "ultima_limpeza_quarentena": 0,
            "ultima_varredura_rede": 0,
            # Autoevolucao (v6.7.7): ligada por padrao, 1x/dia,
            # so autoajuste do catalogo fechado (autoevolucao.py).
            "autoevolucao": True, "ultima_autoevolucao": 0,
            "autoajustes": {},
            # Presenca viva + olhos (v6.7.11): olhos abertos
            # por padrao (ele pediu; indicador na pilula e
            # interruptor no Diario/chat fecham e liberam a
            # camera). Estado da presenca persiste pra nao
            # cumprimentar de novo a cada reinicio.
            "olhos_abertos": True, "presenca": {},
            # v7.4.6: so "dorme" liga isto; persiste
            # entre reinicios ate ele acordar.
            "dormindo": False,
            # Reflexao noturna (v6.7.13): ligada por padrao,
            # 1x por noite, quietinha; resumo de manha.
            "reflexao": True,
            # Governador de hardware (v6.7.14): ele se vira
            # sozinho pra ficar leve; ligado por padrao.
            "governador": True,
            # Caixa de correio Muse<->Ultron (v6.7.15):
            # ponte no Dropbox via rclone; ligada por padrao,
            # conferencia leve ao acordar e 1x por dia.
            "correio": True,
            # v7.7.4: descoberta propria PAUSADA por
            # padrao (quem descobre e o HA). Retomar
            # so com pedido explicito + confirmacao.
            "descoberta_rede": False,
            "propostas_instalacao": True,
            # Percepcao de tela + clipboard (v6.9.1):
            # ligados por padrao, interruptor proprio no
            # Diario/chat. Olhos da tela fechados param o
            # polling de janela e recusam captura.
            "olhos_tela": True,
            "clipboard_inteligente": True,
            # Atualizacao comum automatica (v7.1.9,
            # pedido do Carlos): ligada por padrao,
            # interruptor no Diario/chat. Assinatura e
            # horarios seguram o anti-loop de falha.
            "atualizacao_pc_automatica": True,
            "ultima_conferencia_atualizacao_pc": 0,
            "assinatura_atualizacao_pc": "",
            "ultima_tentativa_atualizacao_pc": 0,
            "estado_atualizacao_pc": "",
            # Sede de sabedoria (v6.9.9): ligada por padrao,
            # 1x por dia fora do silencio; freio e a Muse.
            "sede_sabedoria": True,
            # Autocuidado (v7.18.5): 1x por dia ele se
            # conserta (seguro, sem sim), se limpa so do
            # catalogo regeneravel, faz backup do proprio
            # codigo e mede a saude. Arquivo do Senhor: nunca.
            "autocuidado": True,
            # Iniciativa surpresa (v7.20.0, desafio
            # 07:38): 1x/dia algo util do catalogo
            # fechado, sozinho, com Diario/aprendizado.
            "iniciativa_surpresa": True}


def _sanitizar_estado(bruto):
    estado = _estado_padrao()
    if isinstance(bruto, dict):
        for chave in estado:
            if chave in bruto:
                estado[chave] = bruto[chave]
    estado["ligado"] = bool(estado["ligado"])
    estado["pausado"] = bool(estado["pausado"])
    estado["vigia_rede"] = bool(estado["vigia_rede"])
    estado["primeira_vez"] = bool(estado["primeira_vez"])
    if estado["intensidade"] not in INTENSIDADES:
        estado["intensidade"] = "normal"
    try:
        estado["energia"] = max(0, min(100, int(estado["energia"])))
    except Exception:
        estado["energia"] = 70
    if not isinstance(estado["comentarios_hora"], list):
        estado["comentarios_hora"] = []
    if not isinstance(estado["ultima_acao"], dict):
        estado["ultima_acao"] = {}
    estado["autoevolucao"] = bool(estado.get("autoevolucao", True))
    estado["olhos_abertos"] = bool(
        estado.get("olhos_abertos", True))
    estado["dormindo"] = bool(estado.get("dormindo"))
    estado["reflexao"] = bool(estado.get("reflexao", True))
    estado["governador"] = bool(estado.get("governador", True))
    estado["correio"] = bool(estado.get("correio", True))
    estado["descoberta_rede"] = bool(
        estado.get("descoberta_rede", False))
    estado["propostas_instalacao"] = bool(
        estado.get("propostas_instalacao", True))
    estado["olhos_tela"] = bool(
        estado.get("olhos_tela", True))
    estado["clipboard_inteligente"] = bool(
        estado.get("clipboard_inteligente", True))
    estado["sede_sabedoria"] = bool(
        estado.get("sede_sabedoria", True))
    estado["autocuidado"] = bool(
        estado.get("autocuidado", True))
    estado["iniciativa_surpresa"] = bool(
        estado.get("iniciativa_surpresa", True))
    estado["atualizacao_pc_automatica"] = bool(
        estado.get("atualizacao_pc_automatica", True))
    for _chave in ("ultima_conferencia_atualizacao_pc",
                   "ultima_tentativa_atualizacao_pc"):
        try:
            estado[_chave] = float(estado.get(_chave) or 0)
        except Exception:
            estado[_chave] = 0
    for _chave in ("assinatura_atualizacao_pc",
                   "estado_atualizacao_pc"):
        if not isinstance(estado.get(_chave), str):
            estado[_chave] = ""
    try:
        import presenca as _presenca
        estado["presenca"] = _presenca.sanitizar_estado(
            estado.get("presenca"))
    except Exception:
        if not isinstance(estado.get("presenca"), dict):
            estado["presenca"] = {}
    if not isinstance(estado.get("autoajustes"), dict):
        estado["autoajustes"] = {}
    # Autoajustes validados contra o catalogo fechado: valor
    # fora da faixa (arquivo editado na mao) volta pro padrao.
    try:
        from autoevolucao import validar_autoajuste
        limpos = {}
        for nome, valor in estado["autoajustes"].items():
            ok, limpo, _m = validar_autoajuste(nome, valor)
            if ok and limpo is not None:
                limpos[nome] = limpo
        estado["autoajustes"] = limpos
    except Exception:
        pass
    return estado


def carregar_estado(caminho=None):
    caminho = caminho or caminho_estado_padrao()
    try:
        import persistencia as _persist
        dados = _persist.ler_json(caminho, None)
        if dados is None:
            return _estado_padrao()
        return _sanitizar_estado(dados)
    except Exception:
        return _estado_padrao()


def salvar_estado(estado, caminho=None):
    caminho = caminho or caminho_estado_padrao()
    try:
        import persistencia as _persist
        return _persist.gravar_json(
            caminho, _sanitizar_estado(estado), indent=2)
    except Exception:
        return False


def carregar_diario(caminho=None):
    caminho = caminho or caminho_diario_padrao()
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, list) else []
    except Exception:
        return []


# ------------------------------------------------------------------
# Validacao de caminho — o bloqueio rigido
# ------------------------------------------------------------------
def _dentro(caminho, pasta):
    return caminho == pasta or caminho.startswith(pasta + os.sep)


def validar_caminho(caminho, home, permitir_tmp=False,
                    permitir_home_raiz=False):
    """(ok, caminho_real, motivo_da_recusa).

    Resolve o caminho real (symlinks inclusive) e confere, nesta
    ordem: lista de bloqueio do sistema, pastas de credencial,
    pasta do proprio Ultron e territorio permitido (a home;
    /tmp so com permitir_tmp, pra limpeza de temporarios).
    """
    if not isinstance(caminho, str) or not caminho.strip():
        return False, "", "caminho vazio ou inválido"
    home_real = os.path.realpath(home)
    texto = caminho.strip()
    if texto == "~":
        texto = home_real
    elif texto.startswith("~/"):
        texto = os.path.join(home_real, texto[2:])
    if not os.path.isabs(texto):
        texto = os.path.join(home_real, texto)
    real = os.path.realpath(texto)
    # 1) Sistema operacional: bloqueio rigido, sem excecao.
    #    (Se a home de teste mora em /tmp, caminho dentro dela
    #    nao e caminho de sistema — /tmp nao esta na lista.)
    for bloqueado in CAMINHOS_SISTEMA_BLOQUEADOS:
        if bloqueado == "/":
            if real == "/":
                return False, real, (
                    "recusado: %s — a raiz do sistema é intocável"
                    % FRASE_REGRA_SISTEMA)
            continue
        if _dentro(real, bloqueado) and not _dentro(real, home_real):
            return False, real, (
                "recusado: %s — %s é caminho do sistema "
                "operacional" % (FRASE_REGRA_SISTEMA, real))
    # 2) Territorio: home (e /tmp so pra limpeza).
    if permitir_tmp and _dentro(real, "/tmp") and real != "/tmp":
        pass
    elif real == home_real:
        if not permitir_home_raiz:
            return False, real, (
                "recusado: não mexo na pasta home inteira de uma "
                "vez")
    elif not _dentro(real, home_real):
        return False, real, (
            "recusado: %s está fora da sua home — meu território "
            "é a sua home (cache e /tmp são a exceção pra "
            "limpeza)" % real)
    # 3) Credenciais e o proprio Ultron, mesmo dentro da home.
    for protegida in PASTAS_PROTEGIDAS_HOME:
        pasta = os.path.join(home_real, protegida)
        if _dentro(real, pasta):
            return False, real, (
                "recusado: %s é pasta de credencial, não mexo"
                % real)
    pasta_ultron = os.path.realpath(PASTA_ULTRON)
    if (_dentro(pasta_ultron, home_real)
            and _dentro(real, pasta_ultron)):
        return False, real, (
            "recusado: %s é a pasta do próprio Ultron, não mexo "
            "nos meus arquivos" % real)
    return True, real, ""


# ------------------------------------------------------------------
# Percepcao continua (thread propria; nunca trava a interface)
# ------------------------------------------------------------------
def _tamanho_pasta(pasta, limite_itens=20000):
    total = 0
    arquivos = 0
    vistos = 0
    for raiz, _dirs, nomes in os.walk(pasta):
        for nome in nomes:
            vistos += 1
            if vistos > limite_itens:
                return total, arquivos
            caminho = os.path.join(raiz, nome)
            try:
                if os.path.islink(caminho):
                    continue
                total += os.path.getsize(caminho)
                arquivos += 1
            except Exception:
                pass
    return total, arquivos


def _cpu_mem_proc():
    cpu = 0.0
    try:
        def _tempos():
            with open("/proc/stat", encoding="utf-8") as f:
                partes = f.readline().split()
            valores = [int(x) for x in partes[1:]]
            return sum(valores), valores[3] + (
                valores[4] if len(valores) > 4 else 0)
        total1, ocioso1 = _tempos()
        time.sleep(0.15)
        total2, ocioso2 = _tempos()
        if total2 > total1:
            cpu = 100.0 * (1.0 - (ocioso2 - ocioso1)
                           / float(total2 - total1))
    except Exception:
        cpu = 0.0
    mem_pct = mem_usada = mem_total = 0.0
    try:
        total_kb = disponivel_kb = None
        with open("/proc/meminfo", encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("MemTotal:"):
                    total_kb = int(linha.split()[1])
                elif linha.startswith("MemAvailable:"):
                    disponivel_kb = int(linha.split()[1])
                if total_kb and disponivel_kb is not None:
                    break
        if total_kb:
            usado_kb = total_kb - (disponivel_kb or 0)
            mem_pct = 100.0 * usado_kb / total_kb
            mem_usada = usado_kb / (1024.0 * 1024.0)
            mem_total = total_kb / (1024.0 * 1024.0)
    except Exception:
        pass
    return (max(0.0, min(100.0, cpu)), mem_pct, mem_usada,
            mem_total)


def _processos_proc(anterior=None, intervalo_s=None,
                    mem_total_gb=0.0):
    """Processos do usuario via /proc (sem psutil).

    anterior: {pid: segundos_de_cpu} da leitura passada, pra
    cpu_pct ser do intervalo e nao da vida inteira do processo.
    """
    processos = []
    try:
        hz = os.sysconf("SC_CLK_TCK")
    except Exception:
        hz = 100
    try:
        pagina = os.sysconf("SC_PAGE_SIZE")
    except Exception:
        pagina = 4096
    try:
        uptime = float(open("/proc/uptime", encoding="utf-8")
                       .read().split()[0])
    except Exception:
        uptime = 0.0
    uid = os.getuid() if hasattr(os, "getuid") else None
    try:
        entradas = os.listdir("/proc")
    except Exception:
        return processos
    for entrada in entradas:
        if not entrada.isdigit():
            continue
        pid = int(entrada)
        try:
            with open("/proc/%d/stat" % pid, encoding="utf-8",
                      errors="replace") as f:
                stat = f.read()
            abre = stat.index("(")
            fecha = stat.rindex(")")
            nome = stat[abre + 1:fecha]
            resto = stat[fecha + 2:].split()
            estado = resto[0]
            ppid = int(resto[1])
            cpu_s = (int(resto[11]) + int(resto[12])) / float(hz)
            inicio_s = int(resto[19]) / float(hz)
            rss_paginas = int(resto[21])
        except Exception:
            continue
        dono = None
        try:
            with open("/proc/%d/status" % pid, encoding="utf-8",
                      errors="replace") as f:
                for linha in f:
                    if linha.startswith("Uid:"):
                        dono = int(linha.split()[1])
                        break
        except Exception:
            pass
        if uid is not None and dono is not None and dono != uid:
            continue
        mem_mb = rss_paginas * pagina / (1024.0 * 1024.0)
        mem_pct = (100.0 * mem_mb / (mem_total_gb * 1024.0)
                   if mem_total_gb else 0.0)
        idade = max(0.0, uptime - inicio_s) if uptime else 0.0
        if anterior and pid in anterior and intervalo_s:
            cpu_pct = 100.0 * max(
                0.0, cpu_s - anterior[pid]) / float(intervalo_s)
        elif idade > 0:
            cpu_pct = 100.0 * cpu_s / idade
        else:
            cpu_pct = 0.0
        processos.append({
            "pid": pid, "ppid": ppid, "nome": nome,
            "estado": estado, "cpu_pct": round(cpu_pct, 1),
            "cpu_s": cpu_s, "mem_mb": round(mem_mb, 1),
            "mem_pct": round(mem_pct, 1), "idade_s": int(idade),
            "uid": dono})
    processos.sort(key=lambda p: (p["cpu_pct"], p["mem_pct"]),
                   reverse=True)
    return processos


def _processos_psutil(anterior=None, intervalo_s=None):
    processos = []
    uid = os.getuid() if hasattr(os, "getuid") else None
    for proc in psutil.process_iter(
            ["pid", "ppid", "name", "status", "cpu_times",
             "memory_info", "memory_percent", "create_time",
             "uids"]):
        try:
            info = proc.info
            dono = None
            if info.get("uids") is not None:
                dono = info["uids"].real
            if uid is not None and dono is not None and dono != uid:
                continue
            tempos = info.get("cpu_times")
            cpu_s = (tempos.user + tempos.system) if tempos else 0.0
            idade = max(0.0, time.time()
                        - (info.get("create_time") or time.time()))
            pid = int(info["pid"])
            if anterior and pid in anterior and intervalo_s:
                cpu_pct = 100.0 * max(
                    0.0, cpu_s - anterior[pid]) / float(intervalo_s)
            elif idade > 0:
                cpu_pct = 100.0 * cpu_s / idade
            else:
                cpu_pct = 0.0
            mem = info.get("memory_info")
            processos.append({
                "pid": pid, "ppid": int(info.get("ppid") or 0),
                "nome": info.get("name") or "?",
                "estado": {"running": "R", "sleeping": "S",
                           "disk-sleep": "D", "zombie": "Z",
                           "stopped": "T"}.get(
                               info.get("status"), "S"),
                "cpu_pct": round(cpu_pct, 1), "cpu_s": cpu_s,
                "mem_mb": round(
                    (mem.rss if mem else 0) / (1024.0 * 1024.0), 1),
                "mem_pct": round(
                    float(info.get("memory_percent") or 0.0), 1),
                "idade_s": int(idade), "uid": dono})
        except Exception:
            continue
    processos.sort(key=lambda p: (p["cpu_pct"], p["mem_pct"]),
                   reverse=True)
    return processos


def _rodar(comando, timeout=2):
    try:
        saida = subprocess.run(comando, capture_output=True,
                               text=True, timeout=timeout)
        return saida.returncode, (saida.stdout or "").strip()
    except Exception:
        return 1, ""


def _janela_ativa():
    """(titulo, pid) da janela em uso (compatibilidade).
    A leitura de verdade mora em percepcao_tela.py
    (xdotool, reserva xprop, programa pelo /proc)."""
    try:
        import percepcao_tela
        janela = percepcao_tela.janela_ativa()
        return janela.get("titulo", "")[:120], \
            janela.get("pid")
    except Exception:
        return "", None


def _tempo_ocioso_s():
    if shutil.which("xprintidle"):
        codigo, saida = _rodar(["xprintidle"])
        if codigo == 0:
            try:
                return int(saida) // 1000
            except Exception:
                return None
    return None


def _volume_atual():
    if shutil.which("pactl"):
        codigo, saida = _rodar(
            ["pactl", "get-sink-volume", "@DEFAULT_SINK@"])
        if codigo == 0:
            achado = re.search(r"(\d{1,3})%", saida)
            if achado:
                return max(0, min(100, int(achado.group(1))))
    return None


def _rede_bytes():
    rx = tx = 0
    try:
        with open("/proc/net/dev", encoding="utf-8") as f:
            for linha in f:
                if ":" not in linha:
                    continue
                iface, resto = linha.split(":", 1)
                if iface.strip() == "lo":
                    continue
                partes = resto.split()
                rx += int(partes[0])
                tx += int(partes[8])
        return {"rx": rx, "tx": tx}
    except Exception:
        return None


def pasta_downloads(home):
    for nome in ("Downloads", "Transferências", "Transferencias"):
        pasta = os.path.join(home, nome)
        if os.path.isdir(pasta):
            return pasta
    return os.path.join(home, "Downloads")


def pasta_documentos(home):
    for nome in ("Documentos", "Documents"):
        pasta = os.path.join(home, nome)
        if os.path.isdir(pasta):
            return pasta
    return os.path.join(home, "Documentos")


def pasta_imagens(home):
    for nome in ("Imagens", "Pictures", "Fotos"):
        pasta = os.path.join(home, nome)
        if os.path.isdir(pasta):
            return pasta
    return os.path.join(home, "Imagens")


def perceber(home, agora=None, completo=True, anterior_cpu=None,
             intervalo_s=None, processos=None, cpu_pct=None,
             mem_pct=None, disco_pct=None, ler_janela=True):
    """Foto do PC agora. completo=False pula os tamanhos de
    pasta (leitura leve, pra acompanhar sem pesar)."""
    agora = agora or datetime.now()
    if psutil is not None and cpu_pct is None:
        try:
            cpu = float(psutil.cpu_percent(interval=0.15))
            mem = psutil.virtual_memory()
            mem_pct_real = float(mem.percent)
            mem_usada = mem.used / float(2 ** 30)
            mem_total = mem.total / float(2 ** 30)
        except Exception:
            cpu, mem_pct_real, mem_usada, mem_total = _cpu_mem_proc()
    else:
        cpu, mem_pct_real, mem_usada, mem_total = _cpu_mem_proc()
    if cpu_pct is not None:
        cpu = float(cpu_pct)
    if mem_pct is not None:
        mem_pct_real = float(mem_pct)
    try:
        uso = shutil.disk_usage(home)
        disco_total_gb = uso.total / float(2 ** 30)
        disco_livre_gb = uso.free / float(2 ** 30)
        disco_pct_real = (100.0 * uso.used / uso.total
                          if uso.total else 0.0)
    except Exception:
        disco_total_gb = disco_livre_gb = disco_pct_real = 0.0
    if disco_pct is not None:
        disco_pct_real = float(disco_pct)
    if processos is None:
        if psutil is not None:
            try:
                processos = _processos_psutil(anterior_cpu,
                                              intervalo_s)
            except Exception:
                processos = _processos_proc(anterior_cpu,
                                            intervalo_s, mem_total)
        else:
            processos = _processos_proc(anterior_cpu, intervalo_s,
                                        mem_total)
    # Janela em foco (v6.9.1): olhos da tela fechados =
    # nem polling (ler_janela=False). Titulo sensivel e
    # mascarado aqui, na fonte: diario, prompt do cerebro
    # e tela Diario nunca veem o titulo original.
    titulo_janela, pid_janela, programa = "", None, ""
    janela_sensivel = False
    if ler_janela:
        try:
            import percepcao_tela
            janela = percepcao_tela.janela_ativa()
            titulo_janela = janela.get("titulo", "")
            pid_janela = janela.get("pid")
            programa = janela.get("programa", "")
            titulo_janela, janela_sensivel = \
                percepcao_tela.mascarar_titulo(
                    titulo_janela, programa)
            if janela_sensivel:
                programa = ""
        except Exception:
            titulo_janela, pid_janela, programa = "", None, ""
    if pid_janela and not programa and not janela_sensivel:
        for proc in processos:
            if proc["pid"] == pid_janela:
                programa = proc["nome"]
                break
    resultado = {
        "quando": agora.isoformat(timespec="seconds"),
        "hora": agora.hour, "cpu_pct": round(cpu, 1),
        "mem_pct": round(mem_pct_real, 1),
        "mem_usada_gb": round(mem_usada, 2),
        "mem_total_gb": round(mem_total, 2),
        "disco_pct": round(disco_pct_real, 1),
        "disco_livre_gb": round(disco_livre_gb, 2),
        "disco_total_gb": round(disco_total_gb, 2),
        "processos": processos[:15],
        "janela_ativa": titulo_janela, "pid_janela": pid_janela,
        "janela_sensivel": janela_sensivel,
        "programa_ativo": programa,
        "ocioso_s": _tempo_ocioso_s(),
        "volume": _volume_atual(),
        "rede": _rede_bytes(),
        "downloads": {"arquivos": 0, "bytes": 0, "soltos": 0},
        "lixeira": {"arquivos": 0, "bytes": 0},
        "cache_bytes": 0, "arquivos_grandes_velhos": [],
        "capturas_antigas": 0, "nomes_baguncados": 0,
    }
    if not completo:
        return resultado
    downloads = pasta_downloads(home)
    grandes = []
    baguncados = 0
    if os.path.isdir(downloads):
        try:
            for nome in os.listdir(downloads):
                caminho = os.path.join(downloads, nome)
                if nome.startswith(".") or os.path.isdir(caminho):
                    continue
                try:
                    info = os.stat(caminho)
                except Exception:
                    continue
                resultado["downloads"]["arquivos"] += 1
                resultado["downloads"]["soltos"] += 1
                resultado["downloads"]["bytes"] += info.st_size
                if _nome_baguncado(nome):
                    baguncados += 1
                idade_dias = (agora.timestamp() - info.st_mtime) \
                    / 86400.0
                if info.st_size >= 200 * 1024 * 1024 \
                        and idade_dias >= 90:
                    grandes.append({"caminho": caminho,
                                    "bytes": info.st_size,
                                    "idade_dias": int(idade_dias)})
        except Exception:
            pass
    resultado["arquivos_grandes_velhos"] = sorted(
        grandes, key=lambda a: -a["bytes"])[:5]
    resultado["nomes_baguncados"] = baguncados
    lixeira = os.path.join(home, ".local", "share", "Trash",
                           "files")
    if os.path.isdir(lixeira):
        total, qtd = _tamanho_pasta(lixeira)
        resultado["lixeira"] = {"arquivos": qtd, "bytes": total}
    cache = os.path.join(home, ".cache")
    if os.path.isdir(cache):
        resultado["cache_bytes"] = _tamanho_pasta(cache)[0]
    limite = agora.timestamp() - 90 * 86400
    capturas = 0
    for pasta in _pastas_capturas(home):
        if not os.path.isdir(pasta):
            continue
        try:
            for nome in os.listdir(pasta):
                caminho = os.path.join(pasta, nome)
                try:
                    if os.path.isfile(caminho) \
                            and os.path.getmtime(caminho) < limite:
                        capturas += 1
                except Exception:
                    pass
        except Exception:
            pass
    resultado["capturas_antigas"] = capturas
    return resultado


def _pastas_capturas(home):
    imagens = pasta_imagens(home)
    return [os.path.join(imagens, nome) for nome in (
        "Screenshots", "Capturas de tela", "Capturas",
        "Screenshot")] + [os.path.join(home, "Capturas de tela")]


def _nome_baguncado(nome):
    base, ext = os.path.splitext(nome)
    if ext != ext.lower() and ext:
        return True
    if re.search(r"\(\d+\)\s*$", base):
        return True
    if "  " in nome or nome.startswith((" ", "-")):
        return True
    if re.match(r"^(download|arquivo|img|image|foto)[ _-]*\d*$",
                _sem_acento(base.lower())):
        return True
    if base.count(".") >= 2 and not base.endswith(
            (".tar", ".backup")):
        return True
    return False


def calcular_humor(agora, percepcao=None, acao_recente=False):
    """(energia 0-100, humor, expressao do avatar)."""
    hora = agora.hour
    if hora < 5:
        energia, humor, expressao = 25, "cansado", "Dormindo"
    elif hora < 7:
        energia, humor, expressao = 45, "acordando", "Repouso"
    elif hora < 12:
        energia, humor, expressao = 85, "animado", "Feliz"
    elif hora < 18:
        energia, humor, expressao = 70, "focado", "Pensando"
    elif hora < 22:
        energia, humor, expressao = 55, "tranquilo", "Repouso"
    else:
        energia, humor, expressao = 35, "sonolento", "Dormindo"
    percepcao = percepcao or {}
    if percepcao.get("disco_pct", 0) >= 92:
        humor, expressao = "preocupado", "Surpreso"
        energia = max(energia, 60)
    elif percepcao.get("cpu_pct", 0) >= 90 \
            or percepcao.get("mem_pct", 0) >= 92:
        humor, expressao = "sobrecarregado", "Bravo"
    elif (percepcao.get("ocioso_s") or 0) >= 3600 and hora >= 7:
        humor, expressao = "entediado", "Descolado"
        energia = min(energia, 50)
    if acao_recente:
        humor, expressao = "satisfeito", "Conseguindo!"
        energia = min(100, energia + 10)
    return energia, humor, expressao


# ------------------------------------------------------------------
# Catalogo fechado de acoes (o LLM so escolhe daqui)
# ------------------------------------------------------------------
# Cada parametro: tipo int (faixa), texto (maximo), caminho
# (validado na home), enum (lista fechada) ou bool.
CATALOGO = {
    "limpar_cache": {
        "descricao": "Apaga cache velho de ~/.cache (regenerável)",
        "parametros": {"dias": {"tipo": "int", "min": 1,
                                "max": 365, "padrao": 30}}},
    "limpar_temporarios": {
        "descricao": "Apaga temporários velhos do usuário em /tmp",
        "parametros": {"dias": {"tipo": "int", "min": 1,
                                "max": 365, "padrao": 7},
                       "pasta": {"tipo": "caminho_tmp",
                                 "opcional": True}}},
    "esvaziar_lixeira_antiga": {
        "descricao": "Apaga DE VEZ da lixeira o que está lá há "
                     "muito tempo (já foi apagado pelo Carlos; "
                     "libera o espaço de verdade)",
        "parametros": {"dias": {"tipo": "int", "min": 1,
                                "max": 365, "padrao": 30}}},
    "organizar_downloads": {
        "descricao": "Organiza Downloads por tipo e mês",
        "parametros": {"limite": {"tipo": "int", "min": 1,
                                  "max": 500, "padrao": 200}}},
    "organizar_area_trabalho": {
        "descricao": "Organiza a área de trabalho por tipo",
        "parametros": {"limite": {"tipo": "int", "min": 1,
                                  "max": 500, "padrao": 200}}},
    "fechar_processo": {
        "descricao": "Fecha processo travado ou comendo "
                     "CPU/memória (nunca do sistema nem o Ultron)",
        "parametros": {"pid": {"tipo": "int", "min": 2,
                               "max": 4194304},
                       "nome": {"tipo": "texto", "max": 60,
                                "opcional": True}}},
    "liberar_memoria": {
        "descricao": "Fecha o app ocioso mais pesado pra "
                     "liberar memória",
        "parametros": {}},
    "ajustar_volume": {
        "descricao": "Ajusta o volume do PC",
        "parametros": {"nivel": {"tipo": "int", "min": 0,
                                 "max": 100}}},
    "ajustar_brilho": {
        "descricao": "Ajusta o brilho da tela (se houver "
                     "ferramenta)",
        "parametros": {"nivel": {"tipo": "int", "min": 10,
                                 "max": 100}}},
    "abrir_aplicativo": {
        "descricao": "Abre aplicativo da lista fechada",
        "parametros": {"app": {"tipo": "enum",
                               "valores": sorted(APLICATIVOS)}}},
    "fechar_aplicativo": {
        "descricao": "Fecha aplicativo da lista fechada",
        "parametros": {"app": {"tipo": "enum",
                               "valores": sorted(APLICATIVOS)}}},
    "criar_nota": {
        "descricao": "Cria nota do que percebeu (organizar.json, via chat)",
        "parametros": {"texto": {"tipo": "texto", "max": 500}}},
    "criar_lembrete": {
        "descricao": "Cria lembrete (organizar.json, via chat)",
        "parametros": {"texto": {"tipo": "texto", "max": 300},
                       "minutos": {"tipo": "int", "min": 1,
                                   "max": 10080, "padrao": 60}}},
    "comprimir_arquivo": {
        "descricao": "Comprime arquivo velho e grande em .zip; "
                     "o original vai pra quarentena",
        "parametros": {"caminho": {"tipo": "caminho"}}},
    "backup_recentes": {
        "descricao": "Copia documentos recentes importantes "
                     "pra pasta de backup do Ultron",
        "parametros": {"dias": {"tipo": "int", "min": 1,
                                "max": 30, "padrao": 1},
                       "limite": {"tipo": "int", "min": 1,
                                  "max": 200, "padrao": 50}}},
    "renomear_baguncados": {
        "descricao": "Renomeia arquivos com nome bagunçado em "
                     "Downloads, de forma sensata",
        "parametros": {"limite": {"tipo": "int", "min": 1,
                                  "max": 100, "padrao": 20}}},
    "quarentena_capturas_antigas": {
        "descricao": "Manda capturas de tela antigas pra "
                     "quarentena",
        "parametros": {"dias": {"tipo": "int", "min": 7,
                                "max": 3650, "padrao": 90}}},
    "juntar_duplicados": {
        "descricao": "Duplicados óbvios em Downloads (mesmo "
                     "conteúdo): fica um, os outros vão pra "
                     "quarentena",
        "parametros": {"limite": {"tipo": "int", "min": 1,
                                  "max": 200, "padrao": 50}}},
    "limpar_downloads_antigos": {
        "descricao": "Instaladores velhos de Downloads vão pra "
                     "quarentena",
        "parametros": {"dias": {"tipo": "int", "min": 7,
                                "max": 3650, "padrao": 180}}},
    "mover_para_quarentena": {
        "descricao": "Move um arquivo da home pra quarentena "
                     "(restaurável por 30 dias)",
        "parametros": {"caminho": {"tipo": "caminho"}}},
}


def validar_parametros(nome_acao, parametros, home):
    """(ok, parametros_limpos, motivo). Catalogo fechado:
    acao desconhecida, parametro desconhecido, tipo errado,
    fora da faixa ou caminho fora do territorio = recusado."""
    spec = CATALOGO.get(nome_acao)
    if spec is None:
        return False, {}, (
            "recusado: '%s' não está no catálogo fechado de "
            "ações do Modo Vivo" % str(nome_acao)[:60])
    if parametros is None:
        parametros = {}
    if not isinstance(parametros, dict):
        return False, {}, "recusado: parâmetros não são um objeto"
    desconhecidos = [k for k in parametros
                     if k not in spec["parametros"]]
    if desconhecidos:
        return False, {}, (
            "recusado: parâmetro fora do catálogo: %s"
            % ", ".join(sorted(str(k)[:40]
                               for k in desconhecidos)))
    limpos = {}
    for campo, regra in spec["parametros"].items():
        if campo not in parametros or parametros[campo] is None:
            if "padrao" in regra:
                limpos[campo] = regra["padrao"]
                continue
            if regra.get("opcional"):
                continue
            return False, {}, ("recusado: falta o parâmetro '%s'"
                               % campo)
        valor = parametros[campo]
        tipo = regra["tipo"]
        if tipo == "int":
            if isinstance(valor, bool) \
                    or not isinstance(valor, int):
                return False, {}, (
                    "recusado: '%s' precisa ser número inteiro"
                    % campo)
            if valor < regra["min"] or valor > regra["max"]:
                return False, {}, (
                    "recusado: '%s'=%d fora da faixa %d–%d"
                    % (campo, valor, regra["min"], regra["max"]))
            limpos[campo] = valor
        elif tipo == "texto":
            if not isinstance(valor, str) or not valor.strip():
                return False, {}, ("recusado: '%s' precisa ser "
                                   "texto" % campo)
            texto = _sem_documento(valor.strip())
            if len(texto) > regra["max"]:
                return False, {}, (
                    "recusado: '%s' passou de %d caracteres"
                    % (campo, regra["max"]))
            if any(ord(c) < 32 for c in texto):
                return False, {}, ("recusado: '%s' tem caractere "
                                   "de controle" % campo)
            limpos[campo] = texto
        elif tipo == "enum":
            if valor not in regra["valores"]:
                return False, {}, (
                    "recusado: '%s' fora da lista fechada (%s)"
                    % (campo, ", ".join(regra["valores"])))
            limpos[campo] = valor
        elif tipo in ("caminho", "caminho_tmp"):
            ok, real, motivo = validar_caminho(
                valor, home,
                permitir_tmp=(tipo == "caminho_tmp"))
            if not ok:
                return False, {}, motivo
            limpos[campo] = real
        elif tipo == "bool":
            if not isinstance(valor, bool):
                return False, {}, ("recusado: '%s' precisa ser "
                                   "sim/não" % campo)
            limpos[campo] = valor
    return True, limpos, ""


def processo_protegido(proc, pid_proprio=None, pid_pai=None):
    """True se o processo nunca pode ser fechado."""
    pid = int(proc.get("pid") or 0)
    if pid <= 1:
        return True
    if pid_proprio is None:
        pid_proprio = os.getpid()
    if pid_pai is None:
        try:
            pid_pai = os.getppid()
        except Exception:
            pid_pai = 0
    if pid in (pid_proprio, pid_pai):
        return True
    nome = str(proc.get("nome") or "").lower()
    if nome in PROCESSOS_ESSENCIAIS:
        return True
    if nome.startswith("systemd") or nome.startswith("["):
        return True
    # O proprio Ultron rodando como python3 entalho.py.
    try:
        with open("/proc/%d/cmdline" % pid, "rb") as f:
            cmdline = f.read().decode("utf-8", "replace")
        if "entalho.py" in cmdline or "modo_vivo" in cmdline:
            return True
    except Exception:
        pass
    return False


class MotorModoVivo(object):
    """Nucleo testavel: percebe, decide, age, registra.

    home: territorio (padrao ~). relogio: callable -> datetime.
    executor_comando(comando_lista) -> (codigo, saida): volume,
    brilho e abrir app (teste injeta falso). matador(pid, nome)
    -> bool: fechar processo (teste injeta falso).
    chamador_llm(prompt) -> texto: cerebro (teste injeta falso);
    sem ele, usa a janela (resolver_provedor) ou as chaves
    salvas; sem nada, so regras locais.
    ao_evento(evento): ouvinte (chat/pilula/avatar na tela).
    """

    def __init__(self, home=None, caminho_estado=None,
                 caminho_diario=None, pasta_dados=None,
                 relogio=None, executor_comando=None,
                 matador=None, chamador_llm=None, janela=None,
                 ao_evento=None):
        self.home = os.path.realpath(
            home or os.path.expanduser("~"))
        self.caminho_estado = caminho_estado \
            or caminho_estado_padrao()
        self.caminho_diario = caminho_diario \
            or caminho_diario_padrao()
        self.pasta_dados = pasta_dados or PASTA_ULTRON
        self.relogio = relogio or datetime.now
        self.executor_comando = executor_comando
        self.matador = matador
        self.chamador_llm = chamador_llm
        self.janela = janela
        self.ao_evento = ao_evento or (lambda evento: None)
        self.estado = carregar_estado(self.caminho_estado)
        self._lock = threading.RLock()
        self.ultima_percepcao = None
        self._percepcao_tela = None
        self._clipboard = None
        self._cpu_anterior = {}
        self._instante_anterior = None
        self._fila_conversa = []   # [(texto, importante)]
        self.pasta_quarentena = os.path.join(
            self.home, ".local", "share", "ultron", "quarentena")
        self.pasta_backup = os.path.join(
            self.home, ".local", "share", "ultron", "backup")

    # ---- estado / diario ----
    def salvar(self):
        with self._lock:
            return salvar_estado(self.estado, self.caminho_estado)

    def agora(self):
        return self.relogio()

    def registrar(self, acao, titulo, motivo="", resultado="",
                  detalhes="", origem="regra", desfazer=None,
                  conversa="", importante=False, bytes_=0,
                  quando=None, extra=None):
        quando = quando or self.agora()
        with self._lock:
            diario = carregar_diario(self.caminho_diario)
            novo_id = max([int(e.get("id") or 0) for e in diario],
                          default=0) + 1
            entrada = {
                "id": novo_id,
                "quando": quando.isoformat(timespec="seconds"),
                "acao": acao,
                "titulo": _titulo_diario(titulo),
                "motivo": _sem_documento(motivo)[:300],
                "resultado": _sem_documento(resultado)[:500],
                "detalhes": _sem_documento(detalhes)[:500],
                "origem": origem,
                "desfazer": desfazer,
                "desfeito": False,
                "importante": bool(importante),
                "bytes": int(bytes_ or 0),
            }
            # Campos estruturados da acao (v7.1.1): so chaves
            # conhecidas e valores simples, sem documento.
            if isinstance(extra, dict):
                for chave in ("local", "pastas_criadas",
                              "pastas_usadas",
                              "arquivos_movidos"):
                    if chave in extra:
                        valor = extra[chave]
                        if isinstance(valor, list):
                            valor = [_sem_documento(str(v))[:80]
                                     for v in valor[:20]]
                        elif isinstance(valor, int):
                            valor = int(valor)
                        else:
                            valor = _sem_documento(
                                str(valor))[:80]
                        entrada[chave] = valor
            diario.append(entrada)
            diario = diario[-MAX_ENTRADAS_DIARIO:]
            try:
                with open(self.caminho_diario, "w",
                          encoding="utf-8") as f:
                    json.dump(diario, f, ensure_ascii=False,
                              indent=2)
            except Exception:
                pass
        # Oculto so pra Muse (Senhor 18/12): todo
        # desfecho do Diario vira acerto/erro na
        # fila dela, sem aparecer na tela.
        try:
            import resultados_muse as _rm
            _txt=(str(acao)+" "+str(titulo)+" "
                  +str(resultado)).lower()
            _falha=any(k in _txt for k in (
                "recusa","falha","falhou","erro",
                "tropecei","nao consegui","não consegui",
                "quebrou","caiu sozinho"))
            _rm.registrar("erro" if _falha else "acerto",
                          titulo or acao,
                          resultado or motivo or detalhes,
                          pasta=self.pasta_dados)
        except Exception:
            pass
        if conversa:
            with self._lock:
                self._fila_conversa.append(
                    (_sem_documento(conversa)[:600],
                     bool(importante)))
        return entrada

    def diario(self):
        return carregar_diario(self.caminho_diario)

    def resumo_hoje(self, agora=None):
        agora = agora or self.agora()
        hoje = agora.date()
        entradas = []
        for entrada in self.diario():
            try:
                quando = datetime.fromisoformat(entrada["quando"])
            except Exception:
                continue
            if quando.date() == hoje \
                    and entrada.get("acao") != "recusa":
                entradas.append((quando, entrada))
        if not entradas:
            return ("Hoje eu ainda não mexi em nada por aqui. "
                    "Tô de olho, qualquer coisa eu cuido.")
        linhas = ["Hoje eu já cuidei de %d coisa(s) por aqui:"
                  % len(entradas)]
        for quando, entrada in entradas[-10:]:
            linhas.append("• %s — %s" % (
                quando.strftime("%H:%M"),
                entrada.get("titulo") or entrada.get("acao")))
        if len(entradas) > 10:
            linhas.append("... e mais %d no Diário do Ultron."
                          % (len(entradas) - 10))
        return "\n".join(linhas)

    # ---- conversa (anti-spam + madrugada) ----
    def em_silencio(self, agora=None):
        # Silencio da noite (padrao madrugada ate 6h; autoajuste
        # pode mudar inicio/fim dentro da faixa segura).
        agora = agora or self.agora()
        ajustes = self.estado.get("autoajustes") or {}
        inicio = int(ajustes.get("silencio_inicio") or 0)
        fim = int(ajustes.get("silencio_fim") or 6)
        return (inicio and agora.hour >= inicio) \
            or agora.hour < fim

    def pode_comentar(self, agora=None, importante=False):
        agora = agora or self.agora()
        if self.em_silencio(agora) and not importante:
            return False
        limite = LIMITE_CONVERSA_HORA[self.estado["intensidade"]]
        if importante:
            limite += 4
        corte = agora.timestamp() - 3600
        recentes = [t for t in self.estado["comentarios_hora"]
                    if isinstance(t, (int, float)) and t >= corte]
        return len(recentes) < limite

    def coletar_mensagem_conversa(self, agora=None):
        """Junta a fila numa mensagem so, respeitando o limite
        da intensidade e o silencio de madrugada. Importante
        (ex.: pasta criada na area de trabalho, v7.1.1) sai
        NA HORA: fura madrugada e teto, coalescido numa
        mensagem so — anuncio de fato visivel nao some na
        fila anti-spam. Sem poder falar, a fila espera."""
        agora = agora or self.agora()
        with self._lock:
            if not self._fila_conversa:
                return None
            importante = any(imp for _t, imp
                             in self._fila_conversa)
            if not importante and not self.pode_comentar(
                    agora, importante):
                # Micro-acao velha nao vira spam depois: guarda
                # so as importantes pra quando der pra falar.
                self._fila_conversa = [
                    item for item in self._fila_conversa
                    if item[1]][-5:]
                return None
            textos = [t for t, _imp in self._fila_conversa]
            self._fila_conversa = []
            corte = agora.timestamp() - 3600
            self.estado["comentarios_hora"] = [
                t for t in self.estado["comentarios_hora"]
                if isinstance(t, (int, float)) and t >= corte]
            self.estado["comentarios_hora"].append(
                agora.timestamp())
            self.salvar()
        if len(textos) == 1:
            return textos[0]
        return "Cuidei de umas coisas por aqui: " + "; ".join(
            t.rstrip(".") for t in textos[:4]) + "."

    def _emitir(self, evento):
        try:
            self.ao_evento(evento)
        except Exception:
            pass

    # ---- quarentena ----
    def _nome_unico(self, pasta, nome):
        destino = os.path.join(pasta, nome)
        base, ext = os.path.splitext(nome)
        sufixo = 2
        while os.path.exists(destino):
            destino = os.path.join(pasta, "%s-%d%s"
                                   % (base, sufixo, ext))
            sufixo += 1
        return destino

    def mover_para_quarentena(self, caminho, motivo="",
                              agora=None):
        """Move arquivo da home pra quarentena com ficha
        (.json ao lado: origem, quando, motivo). Devolve o
        caminho na quarentena ou levanta ValueError recusando."""
        agora = agora or self.agora()
        ok, real, recusa = validar_caminho(caminho, self.home)
        if not ok:
            raise ValueError(recusa)
        if _dentro(real, self.pasta_quarentena):
            raise ValueError("já está na quarentena")
        if not os.path.isfile(real):
            raise ValueError("não achei o arquivo %s" % real)
        pasta_dia = os.path.join(
            self.pasta_quarentena, agora.strftime("%Y-%m-%d"))
        os.makedirs(pasta_dia, exist_ok=True)
        destino = self._nome_unico(pasta_dia,
                                   os.path.basename(real))
        shutil.move(real, destino)
        ficha = {"origem": real,
                 "quando": agora.isoformat(timespec="seconds"),
                 "motivo": _sem_documento(motivo)[:300],
                 "bytes": os.path.getsize(destino)}
        try:
            with open(destino + ".ultron.json", "w",
                      encoding="utf-8") as f:
                json.dump(ficha, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
        return destino

    def restaurar_da_quarentena(self, caminho_quarentena):
        ok, real, recusa = validar_caminho(caminho_quarentena,
                                           self.home)
        if not ok:
            return False, recusa
        if not _dentro(real, self.pasta_quarentena):
            return False, "esse arquivo não está na quarentena"
        if not os.path.isfile(real):
            return False, "não achei mais esse arquivo na quarentena"
        origem = ""
        ficha_caminho = real + ".ultron.json"
        try:
            with open(ficha_caminho, encoding="utf-8") as f:
                origem = json.load(f).get("origem") or ""
        except Exception:
            origem = ""
        if not origem:
            return False, ("perdi a ficha de onde esse arquivo "
                           "veio; ele continua na quarentena")
        ok, destino, recusa = validar_caminho(origem, self.home)
        if not ok:
            return False, recusa
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        destino = self._nome_unico(os.path.dirname(destino),
                                   os.path.basename(destino)) \
            if os.path.exists(destino) else destino
        shutil.move(real, destino)
        try:
            os.remove(ficha_caminho)
        except Exception:
            pass
        return True, destino

    def limpar_quarentena_antiga(self, agora=None):
        """So depois de 30 dias na quarentena apaga de vez."""
        agora = agora or self.agora()
        retencao = int((self.estado.get("autoajustes") or {}).get(
            "retencao_quarentena_dias")
            or RETENCAO_QUARENTENA_DIAS)
        limite = agora - timedelta(days=retencao)
        apagados = 0
        bytes_liberados = 0
        if not os.path.isdir(self.pasta_quarentena):
            return 0, 0
        for raiz, _dirs, nomes in os.walk(self.pasta_quarentena):
            for nome in nomes:
                if nome.endswith(".ultron.json"):
                    continue
                caminho = os.path.join(raiz, nome)
                quando = None
                try:
                    with open(caminho + ".ultron.json",
                              encoding="utf-8") as f:
                        quando = datetime.fromisoformat(
                            json.load(f)["quando"])
                except Exception:
                    try:
                        quando = datetime.fromtimestamp(
                            os.path.getmtime(caminho))
                    except Exception:
                        continue
                if quando >= limite:
                    continue
                ok, real, _recusa = validar_caminho(caminho,
                                                    self.home)
                if not ok or not _dentro(real,
                                         self.pasta_quarentena):
                    continue
                try:
                    bytes_liberados += os.path.getsize(real)
                    os.remove(real)
                    apagados += 1
                    ficha = real + ".ultron.json"
                    if os.path.exists(ficha):
                        os.remove(ficha)
                except Exception:
                    pass
        if apagados:
            self.registrar(
                "quarentena_retencao",
                "Apaguei de vez %d arquivo(s) da quarentena"
                % apagados,
                motivo="passaram %d dias na quarentena sem "
                       "ninguém restaurar" % retencao,
                resultado="%s liberados" % formatar_bytes(
                    bytes_liberados),
                bytes_=bytes_liberados, quando=agora)
        return apagados, bytes_liberados

    # ---- execucao de acao do catalogo ----
    def executar_acao(self, nome, parametros=None, motivo="",
                      origem="regra", agora=None):
        """Valida catalogo+parametros, executa, registra no
        diario e devolve a entrada. Recusa tambem e registrada
        e nada e executado. Resultado ZERO (nada movido/
        apagado/copiado/comprimido) nao vira registro nem
        mensagem e devolve None (v6.7.2) — so o cooldown
        interno e marcado, pra nao varrer de novo a cada ciclo."""
        agora = agora or self.agora()
        ok, limpos, recusa = validar_parametros(
            nome, parametros, self.home)
        if not ok:
            entrada = self.registrar(
                "recusa", "Recusei uma ação: %s" % str(nome)[:60],
                motivo=motivo or "validação do catálogo fechado",
                resultado=recusa, origem=origem, quando=agora)
            return entrada
        funcao = getattr(self, "_acao_" + nome, None)
        if funcao is None:
            entrada = self.registrar(
                "recusa", "Recusei uma ação: %s" % nome,
                motivo=motivo, resultado="ação sem implementação",
                origem=origem, quando=agora)
            return entrada
        try:
            resultado = funcao(limpos, motivo, agora) or {}
        except ValueError as erro:
            entrada = self.registrar(
                "recusa", "Recusei uma ação: %s" % nome,
                motivo=motivo, resultado=str(erro),
                origem=origem, quando=agora)
            return entrada
        except Exception as erro:
            entrada = self.registrar(
                nome, "Tentei e não consegui: %s" % nome,
                motivo=motivo, resultado="erro: %s" % erro,
                origem=origem, quando=agora)
            return entrada
        if int(resultado.get("feitos") or 0) <= 0:
            with self._lock:
                self.estado["ultima_acao"][nome] = \
                    agora.timestamp()
                self.salvar()
            return None
        entrada = self.registrar(
            nome, resultado.get("titulo") or nome, motivo=motivo,
            resultado=resultado.get("resultado", ""),
            detalhes=resultado.get("detalhes", ""),
            origem=origem, desfazer=resultado.get("desfazer"),
            conversa=resultado.get("conversa", ""),
            importante=resultado.get("importante", False),
            bytes_=resultado.get("bytes", 0), quando=agora,
            extra=resultado.get("extra"))
        with self._lock:
            self.estado["ultima_acao"][nome] = agora.timestamp()
            energia, humor, expressao = calcular_humor(
                agora, self.ultima_percepcao, acao_recente=True)
            self.estado["energia"] = energia
            self.estado["humor"] = humor
            self.estado["expressao"] = expressao
            self.salvar()
        return entrada


    def _aplicar_desfazer(self, desfazer, agora):
        tipo = desfazer.get("tipo")
        feitos = 0
        erros = []
        if tipo == "composto":
            for parte in desfazer.get("partes", []):
                f_parte, e_parte = self._aplicar_desfazer(
                    parte, agora)
                feitos += f_parte
                erros.extend(e_parte)
            return feitos, erros
        if tipo == "mover_de_volta":
            for item in desfazer.get("itens", []):
                de, para = item.get("de"), item.get("para")
                ok, real_de, recusa = validar_caminho(de, self.home)
                if not ok:
                    erros.append(recusa)
                    continue
                ok, real_para, recusa = validar_caminho(
                    para, self.home)
                if not ok:
                    erros.append(recusa)
                    continue
                if not os.path.exists(real_de):
                    erros.append("não achei mais %s" % real_de)
                    continue
                try:
                    os.makedirs(os.path.dirname(real_para),
                                exist_ok=True)
                    destino = real_para
                    if os.path.exists(destino):
                        destino = self._nome_unico(
                            os.path.dirname(destino),
                            os.path.basename(destino))
                    shutil.move(real_de, destino)
                    # Ficha da quarentena nao viaja de volta.
                    ficha = real_de + ".ultron.json"
                    if os.path.exists(ficha):
                        os.remove(ficha)
                    feitos += 1
                except Exception as erro:
                    erros.append(str(erro))
        elif tipo == "restaurar_quarentena":
            for caminho in desfazer.get("itens", []):
                ok, msg = self.restaurar_da_quarentena(caminho)
                if ok:
                    feitos += 1
                else:
                    erros.append(msg)
        elif tipo == "quarentenar_criados":
            for caminho in desfazer.get("itens", []):
                try:
                    self.mover_para_quarentena(
                        caminho, "desfazer pelo diário", agora)
                    feitos += 1
                except Exception as erro:
                    erros.append(str(erro))
        elif tipo == "remover_item_organizar":
            feitos = self._remover_item_organizar(
                desfazer.get("item_id"))
            if not feitos:
                erros.append("item não estava mais lá")
        elif tipo == "volume":
            nivel = desfazer.get("nivel")
            if isinstance(nivel, int):
                self._executar_comando_volume(nivel)
                feitos = 1
        elif tipo == "reabrir_app":
            app = desfazer.get("app")
            if app in APLICATIVOS and self._abrir_app(app):
                feitos = 1
        else:
            erros.append("não sei desfazer esse tipo de ação")
        return feitos, erros

    def _remover_pastas_vazias_organizacao(self, alvo):
        """Depois de desfazer organizacao, tira pasta que a
        organizacao criou e ficou vazia (so rmdir, so dentro
        da home, nunca symlink, nunca com conteudo). Entrada
        antiga sem pastas_criadas: pasta de tipo conhecida
        que recebeu os arquivos e ficou vazia tambem sai,
        pra nao sobrar "Outros" vazia na area de trabalho."""
        removidas = []
        candidatas = []
        acao = str(alvo.get("acao") or "")
        if acao == "organizar_downloads":
            base = pasta_downloads(self.home)
        else:
            base = None
            for nome in ("Área de Trabalho", "Desktop",
                         "Area de Trabalho"):
                candidata = os.path.join(self.home, nome)
                if os.path.isdir(candidata):
                    base = candidata
                    break
        criadas = alvo.get("pastas_criadas")
        if base and isinstance(criadas, list):
            candidatas += [os.path.join(base, str(n))
                           for n in criadas]
        desfazer = alvo.get("desfazer") or {}
        for item in desfazer.get("itens", []) \
                if isinstance(desfazer, dict) else []:
            if isinstance(item, dict) and item.get("de"):
                pai = os.path.dirname(str(item["de"]))
                candidatas.append(pai)
                if re.fullmatch(r"\d{4}-\d{2}",
                                os.path.basename(pai)):
                    candidatas.append(os.path.dirname(pai))
        conhecidas = set(GRUPOS_TIPO) | {"Outros"}
        vistas = set()
        # Mais funda primeiro (mes antes do tipo).
        for caminho in sorted(set(candidatas),
                              key=len, reverse=True):
            if caminho in vistas:
                continue
            vistas.add(caminho)
            nome = os.path.basename(caminho)
            eh_mes = bool(re.fullmatch(r"\d{4}-\d{2}", nome))
            if not eh_mes and nome not in conhecidas \
                    and not (isinstance(criadas, list)
                             and nome in criadas):
                continue
            ok, real, _recusa = validar_caminho(
                caminho, self.home)
            if not ok or os.path.islink(caminho) \
                    or not os.path.isdir(real):
                continue
            try:
                if os.listdir(real):
                    continue
                os.rmdir(real)
                removidas.append(nome)
            except Exception:
                continue
        return removidas

    def desfazer(self, entrada_id, agora=None,
                 motivo_pedido="pedido pelo Diário do Ultron"):
        """Desfaz/restaura uma entrada do diario. (ok, msg)."""
        agora = agora or self.agora()
        diario = self.diario()
        alvo = None
        for entrada in diario:
            if int(entrada.get("id") or 0) == int(entrada_id):
                alvo = entrada
                break
        if alvo is None:
            return False, "Não achei esse item no diário."
        if alvo.get("desfeito"):
            return False, "Isso já foi desfeito."
        desfazer = alvo.get("desfazer")
        if not desfazer:
            return False, "Essa ação não tem desfazer."
        feitos, erros = self._aplicar_desfazer(desfazer, agora)
        if not feitos:
            return False, ("Não consegui desfazer: "
                           + ("; ".join(erros) or "nada feito"))
        with self._lock:
            diario = self.diario()
            for entrada in diario:
                if int(entrada.get("id") or 0) == int(entrada_id):
                    entrada["desfeito"] = True
            try:
                with open(self.caminho_diario, "w",
                          encoding="utf-8") as f:
                    json.dump(diario, f, ensure_ascii=False,
                              indent=2)
            except Exception:
                pass
        removidas = []
        if str(alvo.get("acao") or "") in (
                "organizar_area_trabalho",
                "organizar_downloads"):
            removidas = \
                self._remover_pastas_vazias_organizacao(alvo)
        resultado = "%d item(ns) restaurado(s)" % feitos
        if removidas:
            resultado += ("; pasta(s) vazia(s) removida(s): "
                          + ", ".join(removidas))
        self.registrar(
            "desfazer", "Desfiz: %s" % alvo.get("titulo", ""),
            motivo=motivo_pedido,
            resultado=resultado,
            origem="manual", quando=agora)
        mensagem = ("Desfeito, Senhor: %d arquivo(s) "
                    "voltaram pra onde estavam." % feitos)
        if removidas:
            mensagem += (" A pasta %s ficou vazia e eu "
                         "tirei ela dali."
                         % ", ".join("\"%s\"" % n
                                     for n in removidas))
        if erros:
            mensagem += (" Alguns itens não voltaram: %s."
                         % "; ".join(erros[:3]))
        return True, mensagem

    def desfazer_ultima_organizacao(self, agora=None):
        """'desfaz isso' (v7.1.1): desfaz a organizacao mais
        recente do Diario que ainda nao foi desfeita."""
        agora = agora or self.agora()
        for entrada in reversed(self.diario()):
            if str(entrada.get("acao") or "") in (
                    "organizar_area_trabalho",
                    "organizar_downloads") \
                    and not entrada.get("desfeito") \
                    and entrada.get("desfazer"):
                return self.desfazer(
                    entrada.get("id"), agora=agora,
                    motivo_pedido="pedido pelo chat "
                                  "(desfaz isso)")
        return False, ("Não achei organização minha no "
                       "Diário pra desfazer, Senhor.")

    # ---- ajudantes de comando/processo ----
    def _rodar_comando(self, comando):
        if self.executor_comando is not None:
            return self.executor_comando(list(comando))
        return _rodar(list(comando), timeout=5)

    def _executar_comando_volume(self, nivel):
        if shutil.which("pactl") or self.executor_comando:
            codigo, _s = self._rodar_comando(
                ["pactl", "set-sink-volume", "@DEFAULT_SINK@",
                 "%d%%" % nivel])
            if codigo == 0:
                return True
        if shutil.which("amixer"):
            codigo, _s = self._rodar_comando(
                ["amixer", "set", "Master", "%d%%" % nivel])
            return codigo == 0
        return False

    def _abrir_app(self, app):
        info = APLICATIVOS[app]
        for candidato in info["comandos"]:
            if self.executor_comando is not None:
                codigo, _s = self._rodar_comando([candidato])
                return codigo == 0
            caminho = shutil.which(candidato)
            if caminho:
                try:
                    subprocess.Popen(
                        [caminho], stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        start_new_session=True)
                    return True
                except Exception:
                    return False
        return False

    def _matar_processo(self, proc):
        if processo_protegido(proc):
            raise ValueError(
                "recusado: %s é processo do sistema/ambiente ou "
                "o próprio Ultron — não fecho" % proc.get("nome"))
        pid = int(proc["pid"])
        if self.matador is not None:
            return bool(self.matador(pid, proc.get("nome", "")))
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            return True
        except PermissionError:
            raise ValueError(
                "sem permissão pra fechar o processo %d" % pid)
        for _ in range(20):
            time.sleep(0.1)
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return True
            except Exception:
                return True
        try:
            os.kill(pid, signal.SIGKILL)
        except Exception:
            pass
        return True

    def _achar_processo(self, pid):
        for proc in _processos_proc():
            if proc["pid"] == pid:
                return proc
        return None

    def _item_organizar(self, tipo, texto, data=""):
        caminho = os.path.join(self.pasta_dados, "organizar.json")
        itens = []
        try:
            with open(caminho, encoding="utf-8") as f:
                dados = json.load(f)
            itens = dados if isinstance(dados, list) else []
        except Exception:
            itens = []
        novo_id = max([int(i.get("id") or 0) for i in itens
                       if isinstance(i, dict)], default=0) + 1
        itens.append({
            "id": novo_id, "tipo": tipo,
            "texto": _sem_documento(texto)[:500], "data": data,
            "prioridade": "", "feito": False, "avisado": False,
            "criado": self.agora().isoformat(timespec="minutes"),
            "origem": "modo_vivo"})
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(itens, f, ensure_ascii=False, indent=4)
        return novo_id

    def _remover_item_organizar(self, item_id):
        caminho = os.path.join(self.pasta_dados, "organizar.json")
        try:
            with open(caminho, encoding="utf-8") as f:
                itens = json.load(f)
        except Exception:
            return 0
        novos = [i for i in itens
                 if not (isinstance(i, dict)
                         and int(i.get("id") or 0)
                         == int(item_id or -1))]
        if len(novos) == len(itens):
            return 0
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(novos, f, ensure_ascii=False, indent=4)
        return 1

    # ---- acoes do catalogo ----
    def _apagar_velhos(self, pasta, dias, agora, limite=5000,
                       somente_dono=False):
        """Apaga de vez arquivo velho DENTRO de pasta validada
        (cache/tmp). Symlink nunca e seguido: o link em si so
        sai se apontar pra dentro da propria pasta."""
        limite_tempo = agora.timestamp() - dias * 86400
        apagados = 0
        bytes_liberados = 0
        uid = os.getuid() if hasattr(os, "getuid") else None
        for raiz, dirs, nomes in os.walk(pasta):
            dirs[:] = [d for d in dirs
                       if not os.path.islink(os.path.join(raiz, d))]
            for nome in nomes:
                if apagados >= limite:
                    return apagados, bytes_liberados
                caminho = os.path.join(raiz, nome)
                try:
                    info = os.lstat(caminho)
                except Exception:
                    continue
                if info.st_mtime >= limite_tempo:
                    continue
                if somente_dono and uid is not None \
                        and info.st_uid != uid:
                    continue
                if os.path.islink(caminho):
                    real = os.path.realpath(caminho)
                    if not _dentro(real, os.path.realpath(pasta)):
                        continue
                elif not os.path.isfile(caminho):
                    continue
                try:
                    bytes_liberados += info.st_size
                    os.remove(caminho)
                    apagados += 1
                except Exception:
                    pass
        return apagados, bytes_liberados

    def _acao_limpar_cache(self, p, motivo, agora):
        cache = os.path.join(self.home, ".cache")
        ok, real, recusa = validar_caminho(cache, self.home)
        if not ok:
            raise ValueError(recusa)
        if not os.path.isdir(real):
            return {"titulo": "Cache já estava limpo",
                    "resultado": "sem pasta de cache",
                    "feitos": 0}
        apagados, liberados = self._apagar_velhos(
            real, p["dias"], agora)
        return {
            "titulo": "Apaguei de vez %s de cache velho "
                      "(%d arquivo(s))"
                      % (formatar_bytes(liberados), apagados),
            "resultado": "%d arquivo(s) de cache com mais de %d "
                         "dia(s) apagados de vez de ~/.cache, "
                         "liberei %s (cache é regenerável; sem "
                         "desfazer)"
                         % (apagados, p["dias"],
                            formatar_bytes(liberados)),
            "bytes": liberados, "feitos": apagados,
            "conversa": ("Apaguei de vez %s de cache velho, "
                         "tava pesado aqui dentro."
                         % formatar_bytes(liberados))
            if liberados >= 50 * 1024 * 1024 else ""}

    def _acao_limpar_temporarios(self, p, motivo, agora):
        pasta = p.get("pasta") or "/tmp"
        ok, real, recusa = validar_caminho(
            pasta, self.home, permitir_tmp=True)
        if not ok:
            raise ValueError(recusa)
        if not os.path.isdir(real):
            return {"titulo": "Temporários já estavam limpos",
                    "resultado": "pasta não existe", "feitos": 0}
        apagados, liberados = self._apagar_velhos(
            real, p["dias"], agora, somente_dono=True)
        return {
            "titulo": "Apaguei de vez %s de temporários velhos "
                      "(%d arquivo(s))"
                      % (formatar_bytes(liberados), apagados),
            "resultado": "%d arquivo(s) temporário(s) seu(s) com "
                         "mais de %d dia(s) apagados de vez de "
                         "%s, liberei %s"
                         % (apagados, p["dias"], real,
                            formatar_bytes(liberados)),
            "bytes": liberados, "feitos": apagados,
            "conversa": ("Apaguei de vez %s de temporários "
                         "velhos." % formatar_bytes(liberados))
            if liberados >= 50 * 1024 * 1024 else ""}

    def _idade_item_lixeira(self, caminho, info):
        """Quando o item entrou na lixeira (timestamp).

        Vale a DeletionDate do .trashinfo; sem ela, o mtime do
        .trashinfo; sem info, o mtime do proprio item.
        """
        try:
            with open(info, encoding="utf-8",
                      errors="ignore") as f:
                for linha in f:
                    if linha.startswith("DeletionDate="):
                        texto = linha.split("=", 1)[1].strip()
                        return datetime.fromisoformat(
                            texto).timestamp()
        except Exception:
            pass
        for candidato in (info, caminho):
            try:
                return os.path.getmtime(candidato)
            except Exception:
                continue
        return None

    def _acao_esvaziar_lixeira_antiga(self, p, motivo, agora):
        # v6.7.2: lixeira e conteudo que o Carlos JA apagou.
        # Item antigo apaga DE VEZ (arquivo/pasta + .trashinfo),
        # liberando o espaco — quarentena e so pra arquivo que
        # o Ultron tira das pastas da home. So a lixeira do
        # proprio usuario, dentro da home; symlink e apagado
        # como link, nunca segue pro alvo.
        arquivos = os.path.join(self.home, ".local", "share",
                                "Trash", "files")
        infos = os.path.join(self.home, ".local", "share",
                             "Trash", "info")
        for pasta in (arquivos, infos):
            ok, _real, recusa = validar_caminho(pasta, self.home)
            if not ok:
                raise ValueError(recusa)
        limite_tempo = agora.timestamp() - p["dias"] * 86400
        apagados = 0
        liberados = 0
        if os.path.isdir(arquivos):
            for nome in sorted(os.listdir(arquivos)):
                caminho = os.path.join(arquivos, nome)
                info = os.path.join(infos, nome + ".trashinfo")
                # O item tem que estar lexicalmente dentro de
                # Trash/files (nome de listdir sempre esta).
                if os.path.dirname(os.path.abspath(caminho)) \
                        != os.path.abspath(arquivos):
                    continue
                idade = self._idade_item_lixeira(caminho, info)
                if idade is None or idade >= limite_tempo:
                    continue
                tamanho = 0
                try:
                    if os.path.islink(caminho) \
                            or os.path.isfile(caminho):
                        tamanho = os.path.getsize(caminho)
                    elif os.path.isdir(caminho):
                        tamanho = _tamanho_pasta(caminho)[0]
                    tamanho += os.path.getsize(info) \
                        if os.path.isfile(info) else 0
                    if os.path.islink(caminho) \
                            or not os.path.isdir(caminho):
                        os.remove(caminho)
                    else:
                        shutil.rmtree(caminho)
                    if os.path.isfile(info):
                        os.remove(info)
                    apagados += 1
                    liberados += tamanho
                except Exception:
                    pass
        return {
            "titulo": "Apaguei de vez %d item(ns) da lixeira, "
                      "liberei %s"
                      % (apagados, formatar_bytes(liberados)),
            "resultado": "%d item(ns) que estavam na lixeira há "
                         "mais de %d dia(s) apagados de vez "
                         "(Trash/files + .trashinfo), liberei "
                         "%s. Sem desfazer: já era conteúdo "
                         "apagado por você."
                         % (apagados, p["dias"],
                            formatar_bytes(liberados)),
            "bytes": liberados, "feitos": apagados,
            "conversa": ("Apaguei de vez %d item(ns) da sua "
                         "lixeira, liberei %s."
                         % (apagados,
                            formatar_bytes(liberados)))
            if apagados else ""}

    def _anuncio_organizacao(self, local, movidos, grupos,
                             criadas, motivo):
        """Anuncio na hora (v7.1.1): o que fez, pasta criada
        com nome certo, por que e como desfazer. Motivo
        generico nao vira invencao: diz organizar por tipo."""
        nomes_criadas = []
        for caminho in criadas:
            nome = os.path.basename(caminho)
            if re.fullmatch(r"\d{4}-\d{2}", nome):
                continue
            if nome not in nomes_criadas:
                nomes_criadas.append(nome)
        usadas = [g for g in sorted(grupos)
                  if g not in nomes_criadas]
        motivo_limpo = _sem_documento(motivo or "").strip()
        if _sem_acento(motivo_limpo).lower() in (
                "", "decisao do cerebro", "regra", "decisao"):
            porque = "pra deixar os arquivos soltos por tipo"
        else:
            porque = "porque %s" % motivo_limpo.rstrip(".")
        partes = ["Senhor, organizei sua %s agora: movi %d "
                  "arquivo(s) %s."
                  % (local, len(movidos), porque)]
        if nomes_criadas:
            partes.append(
                "Criei a pasta %s ali pra isso."
                % ", ".join("\"%s\"" % n
                            for n in nomes_criadas))
        if usadas:
            partes.append(
                "Usei também a pasta %s, que já existia."
                % ", ".join("\"%s\"" % n for n in usadas))
        if "Outros" in nomes_criadas or "Outros" in usadas:
            partes.append(
                "\"Outros\" é a pasta do que não encaixou "
                "nos tipos conhecidos.")
        partes.append(
            "Se não gostou, diz \"desfaz isso\" que eu "
            "volto tudo pra onde estava.")
        return " ".join(partes), nomes_criadas, usadas

    def _organizar_pasta(self, pasta, limite, agora,
                         por_mes=False):
        movidos = []
        grupos = {}
        criadas = []
        if not os.path.isdir(pasta):
            return movidos, grupos, criadas
        for nome in sorted(os.listdir(pasta)):
            if len(movidos) >= limite:
                break
            caminho = os.path.join(pasta, nome)
            if nome.startswith(".") or os.path.isdir(caminho) \
                    or os.path.islink(caminho):
                continue
            ext = os.path.splitext(nome)[1].lower()
            if ext in EXTENSOES_PARCIAL:
                continue
            try:
                info = os.stat(caminho)
            except Exception:
                continue
            # Arquivo recem-chegado pode estar baixando: espera.
            if agora.timestamp() - info.st_mtime < 3600:
                continue
            grupo = "Outros"
            for nome_grupo, exts in GRUPOS_TIPO.items():
                if ext in exts:
                    grupo = nome_grupo
                    break
            destino_pasta = os.path.join(pasta, grupo)
            if por_mes:
                destino_pasta = os.path.join(
                    destino_pasta,
                    datetime.fromtimestamp(
                        info.st_mtime).strftime("%Y-%m"))
            ok, _real, recusa = validar_caminho(destino_pasta,
                                                self.home)
            if not ok:
                raise ValueError(recusa)
            # Pasta de destino symlink nao e territorio seguro.
            nivel = os.path.join(pasta, grupo)
            if os.path.islink(nivel) or \
                    os.path.islink(destino_pasta):
                raise ValueError(
                    "recusado: pasta de destino e link "
                    "simbolico")
            for caminho_nivel in (nivel, destino_pasta):
                if not os.path.isdir(caminho_nivel) \
                        and caminho_nivel not in criadas:
                    criadas.append(caminho_nivel)
            os.makedirs(destino_pasta, exist_ok=True)
            destino = self._nome_unico(destino_pasta, nome)
            shutil.move(caminho, destino)
            movidos.append({"de": destino, "para": caminho})
            grupos[grupo] = grupos.get(grupo, 0) + 1
        # So pasta que de fato recebeu arquivo conta criada.
        usadas_caminhos = {os.path.dirname(m["de"])
                           for m in movidos}
        criadas = [c for c in criadas
                   if c in usadas_caminhos
                   or any(u.startswith(c + os.sep)
                          for u in usadas_caminhos)]
        return movidos, grupos, criadas

    def _acao_organizar_downloads(self, p, motivo, agora):
        pasta = pasta_downloads(self.home)
        movidos, grupos, criadas = self._organizar_pasta(
            pasta, p["limite"], agora, por_mes=True)
        resumo = ", ".join("%d em %s" % (qtd, grupo)
                           for grupo, qtd in sorted(
                               grupos.items()))
        anuncio, nomes_criadas, usadas = \
            self._anuncio_organizacao(
                "pasta Downloads", movidos, grupos, criadas,
                motivo)
        return {
            "titulo": "Organizei sua pasta Downloads: movi %d "
                      "arquivo(s) pras pastas" % len(movidos),
            "feitos": len(movidos),
            "resultado": resumo or "nada solto pra organizar",
            "detalhes": "pastas criadas: %s; pastas usadas: "
                        "%s" % (", ".join(nomes_criadas)
                                or "nenhuma",
                                ", ".join(usadas)
                                or "nenhuma"),
            "extra": {"local": "Downloads",
                      "pastas_criadas": nomes_criadas,
                      "pastas_usadas": usadas,
                      "arquivos_movidos": len(movidos)},
            "desfazer": {"tipo": "mover_de_volta",
                         "itens": movidos} if movidos else None,
            "importante": bool(nomes_criadas),
            "conversa": anuncio if movidos else ""}

    def _acao_organizar_area_trabalho(self, p, motivo, agora):
        pasta = None
        for nome in ("Área de Trabalho", "Desktop",
                     "Area de Trabalho"):
            candidata = os.path.join(self.home, nome)
            if os.path.isdir(candidata):
                pasta = candidata
                break
        if pasta is None:
            return {"titulo": "Área de trabalho já organizada",
                    "resultado": "não achei a pasta",
                    "feitos": 0}
        movidos, grupos, criadas = self._organizar_pasta(
            pasta, p["limite"], agora, por_mes=False)
        resumo = ", ".join("%d em %s" % (qtd, grupo)
                           for grupo, qtd in sorted(
                               grupos.items()))
        anuncio, nomes_criadas, usadas = \
            self._anuncio_organizacao(
                "área de trabalho", movidos, grupos, criadas,
                motivo)
        return {
            "titulo": "Organizei sua área de trabalho: movi %d "
                      "arquivo(s) pras pastas" % len(movidos),
            "feitos": len(movidos),
            "resultado": resumo or "nada solto pra organizar",
            "detalhes": "pastas criadas: %s; pastas usadas: "
                        "%s" % (", ".join(nomes_criadas)
                                or "nenhuma",
                                ", ".join(usadas)
                                or "nenhuma"),
            "extra": {"local": "área de trabalho",
                      "pastas_criadas": nomes_criadas,
                      "pastas_usadas": usadas,
                      "arquivos_movidos": len(movidos)},
            "desfazer": {"tipo": "mover_de_volta",
                         "itens": movidos} if movidos else None,
            # Pasta nova visivel na area de trabalho anuncia
            # NA HORA (v7.1.1), sem sumir no anti-spam.
            "importante": bool(nomes_criadas),
            "conversa": anuncio if movidos else ""}

    def _acao_fechar_processo(self, p, motivo, agora):
        proc = self._achar_processo(p["pid"])
        if proc is None:
            # Teste injeta matador com processo falso: aceita o
            # nome informado, mas protecao continua valendo.
            if self.matador is None:
                return {"titulo": "Processo %d já tinha fechado"
                                  % p["pid"],
                        "resultado": "não estava mais rodando",
                        "feitos": 0}
            proc = {"pid": p["pid"], "nome": p.get("nome") or "?"}
        if p.get("nome") and proc["nome"].lower() \
                not in p["nome"].lower() \
                and p["nome"].lower() not in proc["nome"].lower():
            raise ValueError(
                "recusado: o pid %d é do %s, não do %s — não "
                "fecho processo trocado"
                % (p["pid"], proc["nome"], p["nome"]))
        nome = proc["nome"]
        self._matar_processo(proc)
        app = None
        for chave, info in APLICATIVOS.items():
            if nome.lower() in info["processos"]:
                app = chave
                break
        return {
            "feitos": 1,
            "titulo": "Fechei o programa %s" % nome,
            "resultado": "processo %d encerrado (%s)"
                         % (p["pid"], motivo or "pesado/travado"),
            "desfazer": {"tipo": "reabrir_app", "app": app}
            if app else None,
            "conversa": "Fechei o programa %s, ele tava "
                        "pesando no PC." % nome}

    def _acao_liberar_memoria(self, p, motivo, agora):
        percepcao = self.ultima_percepcao or perceber(
            self.home, agora, completo=False)
        pid_janela = percepcao.get("pid_janela")
        candidatos = [
            proc for proc in percepcao.get("processos", [])
            if not processo_protegido(proc)
            and proc["pid"] != pid_janela
            and proc.get("mem_pct", 0) >= 8]
        if not candidatos:
            return {"titulo": "Memória tranquila",
                    "resultado": "nenhum app ocioso pesado pra "
                                 "fechar", "feitos": 0}
        alvo = max(candidatos, key=lambda proc: proc["mem_pct"])
        resultado = self._acao_fechar_processo(
            {"pid": alvo["pid"], "nome": alvo["nome"]},
            motivo or "liberar memória", agora)
        resultado["titulo"] = ("Liberei memória fechando o %s"
                               % alvo["nome"])
        resultado["conversa"] = (
            "A memória tava apertada, fechei o %s que tava "
            "ocioso comendo %s." % (
                alvo["nome"],
                formatar_bytes(alvo["mem_mb"] * 1024 * 1024)))
        return resultado

    def _acao_ajustar_volume(self, p, motivo, agora):
        anterior = _volume_atual()
        if not self._executar_comando_volume(p["nivel"]):
            return {"titulo": "Não consegui ajustar o volume",
                    "resultado": "sem pactl/amixer funcionando",
                    "feitos": 0}
        return {
            "feitos": 1,
            "titulo": "Ajustei o volume pra %d%%" % p["nivel"],
            "resultado": "volume em %d%%" % p["nivel"],
            "desfazer": {"tipo": "volume", "nivel": anterior}
            if isinstance(anterior, int) else None,
            "conversa": ""}

    def _acao_ajustar_brilho(self, p, motivo, agora):
        if shutil.which("brightnessctl") \
                or self.executor_comando is not None:
            codigo, _s = self._rodar_comando(
                ["brightnessctl", "set", "%d%%" % p["nivel"]])
            if codigo == 0:
                return {"feitos": 1,
                        "titulo": "Ajustei o brilho pra %d%%"
                                  % p["nivel"],
                        "resultado": "brilho em %d%%" % p["nivel"],
                        "conversa": ""}
        if shutil.which("xrandr"):
            codigo, saida = self._rodar_comando(["xrandr"])
            tela = None
            for linha in saida.splitlines():
                if " connected" in linha:
                    tela = linha.split()[0]
                    break
            if tela:
                codigo, _s = self._rodar_comando(
                    ["xrandr", "--output", tela, "--brightness",
                     "%.2f" % (p["nivel"] / 100.0)])
                if codigo == 0:
                    return {"feitos": 1,
                            "titulo": "Ajustei o brilho pra %d%%"
                                      % p["nivel"],
                            "resultado": "brilho em %d%% via xrandr"
                                         % p["nivel"],
                            "conversa": ""}
        return {"titulo": "Sem ferramenta de brilho aqui",
                "resultado": "nem brightnessctl nem xrandr "
                             "responderam; não mexi",
                "feitos": 0}

    def _acao_abrir_aplicativo(self, p, motivo, agora):
        app = p["app"]
        if app == "fotos" and self.executor_comando is None:
            try:
                subprocess.Popen(
                    ["xdg-open", pasta_imagens(self.home)],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True)
                ok = True
            except Exception:
                ok = False
        else:
            ok = self._abrir_app(app)
        return {"feitos": 1 if ok else 0,
                "titulo": ("Abri o %s" % APLICATIVOS[app]["rotulo"])
                if ok else ("Não achei o %s pra abrir"
                            % APLICATIVOS[app]["rotulo"]),
                "resultado": "aberto" if ok else
                "não achei o aplicativo instalado; não abri nada",
                "conversa": ""}

    def _acao_fechar_aplicativo(self, p, motivo, agora):
        app = p["app"]
        nomes = APLICATIVOS[app]["processos"]
        fechados = []
        for proc in _processos_proc():
            if proc["nome"].lower() in nomes \
                    and not processo_protegido(proc):
                try:
                    self._matar_processo(proc)
                    fechados.append(proc["nome"])
                except ValueError:
                    raise
                except Exception:
                    pass
        if not fechados and self.matador is not None:
            # Processo falso de teste nao esta no /proc.
            fechados = []
        return {
            "feitos": len(fechados),
            "titulo": "Fechei o %s" % APLICATIVOS[app]["rotulo"],
            "resultado": ("%d processo(s) encerrado(s)"
                          % len(fechados)) if fechados
            else "não estava aberto",
            "desfazer": {"tipo": "reabrir_app", "app": app}
            if fechados else None,
            "conversa": ("Fechei o %s pra dar um respiro pro PC."
                         % APLICATIVOS[app]["rotulo"])
            if fechados else ""}

    def _acao_criar_nota(self, p, motivo, agora):
        item_id = self._item_organizar("Nota", p["texto"])
        return {"feitos": 1,
                "titulo": "Anotei uma coisa que percebi",
                "resultado": p["texto"],
                "desfazer": {"tipo": "remover_item_organizar",
                             "item_id": item_id},
                "conversa": ""}

    def _acao_criar_lembrete(self, p, motivo, agora):
        quando = agora + timedelta(minutes=p["minutos"])
        item_id = self._item_organizar(
            "Lembrete", p["texto"],
            data=quando.isoformat(timespec="minutes"))
        return {"feitos": 1,
                "titulo": "Criei um lembrete pra %s"
                          % quando.strftime("%H:%M"),
                "resultado": p["texto"],
                "desfazer": {"tipo": "remover_item_organizar",
                             "item_id": item_id},
                "conversa": ""}

    def _acao_comprimir_arquivo(self, p, motivo, agora):
        caminho = p["caminho"]
        if not os.path.isfile(caminho):
            raise ValueError("não achei o arquivo %s" % caminho)
        if caminho.lower().endswith(".zip"):
            raise ValueError("esse arquivo já é .zip")
        tamanho = os.path.getsize(caminho)
        pasta = os.path.dirname(caminho)
        destino = self._nome_unico(
            pasta, os.path.basename(caminho) + ".zip")
        with zipfile.ZipFile(destino, "w",
                             zipfile.ZIP_DEFLATED) as zf:
            zf.write(caminho, os.path.basename(caminho))
        quarentena = self.mover_para_quarentena(
            caminho, "comprimido em %s"
            % os.path.basename(destino), agora)
        novo_tamanho = os.path.getsize(destino)
        return {
            "feitos": 1,
            "titulo": "Comprimi %s" % os.path.basename(caminho),
            "resultado": "%s virou %s; o original está na "
                         "quarentena por %d dias"
                         % (formatar_bytes(tamanho),
                            formatar_bytes(novo_tamanho),
                            RETENCAO_QUARENTENA_DIAS),
            "bytes": max(0, tamanho - novo_tamanho),
            "desfazer": {"tipo": "composto", "partes": [
                {"tipo": "restaurar_quarentena",
                 "itens": [quarentena]},
                {"tipo": "quarentenar_criados",
                 "itens": [destino]}]},
            "conversa": "Comprimi %s (%s viraram %s) e movi o "
                        "original pra quarentena."
                        % (os.path.basename(caminho),
                           formatar_bytes(tamanho),
                           formatar_bytes(novo_tamanho))}

    def _acao_backup_recentes(self, p, motivo, agora):
        limite_tempo = agora.timestamp() - p["dias"] * 86400
        destino_base = os.path.join(
            self.pasta_backup, agora.strftime("%Y-%m-%d"))
        copiados = []
        total = 0
        fontes = [pasta_documentos(self.home),
                  pasta_downloads(self.home)]
        for nome in ("Área de Trabalho", "Desktop"):
            candidata = os.path.join(self.home, nome)
            if os.path.isdir(candidata):
                fontes.append(candidata)
                break
        for fonte in fontes:
            if not os.path.isdir(fonte):
                continue
            for raiz, dirs, nomes in os.walk(fonte):
                dirs[:] = [d for d in dirs
                           if not d.startswith(".")
                           and not os.path.islink(
                               os.path.join(raiz, d))]
                # Nao desce nas pastas que o proprio Ultron cria
                # ao organizar (evita backup do backup).
                if os.path.realpath(raiz).startswith(
                        os.path.realpath(self.pasta_backup)):
                    dirs[:] = []
                    continue
                for nome in nomes:
                    if len(copiados) >= p["limite"]:
                        break
                    ext = os.path.splitext(nome)[1].lower()
                    if ext not in EXTENSOES_BACKUP:
                        continue
                    caminho = os.path.join(raiz, nome)
                    try:
                        info = os.stat(caminho)
                    except Exception:
                        continue
                    if info.st_mtime < limite_tempo \
                            or info.st_size > 100 * 1024 * 1024:
                        continue
                    ok, real, _r = validar_caminho(caminho,
                                                   self.home)
                    if not ok:
                        continue
                    relativo = os.path.relpath(real, self.home)
                    destino = os.path.join(destino_base, relativo)
                    try:
                        if os.path.isfile(destino) and \
                                os.path.getsize(destino) \
                                == info.st_size:
                            continue
                        os.makedirs(os.path.dirname(destino),
                                    exist_ok=True)
                        shutil.copy2(real, destino)
                        copiados.append(destino)
                        total += info.st_size
                    except Exception:
                        pass
        return {
            "feitos": len(copiados),
            "titulo": "Fiz cópia de segurança de %d documento(s)"
                      % len(copiados),
            "resultado": "%d documento(s), %s copiados pra %s"
                         % (len(copiados),
                            formatar_bytes(total), destino_base),
            "bytes": total,
            "desfazer": {"tipo": "quarentenar_criados",
                         "itens": copiados} if copiados else None,
            "conversa": ("Fiz cópia de segurança de %d "
                         "documento(s) recente(s) (%s), só por "
                         "garantia."
                         % (len(copiados),
                            formatar_bytes(total)))
            if copiados else ""}

    def _nome_sensato(self, nome):
        base, ext = os.path.splitext(nome)
        ext = ext.lower()
        texto = _sem_acento(base)
        texto = re.sub(r"\(\d+\)\s*$", "", texto).strip()
        texto = re.sub(r"[\s_]+", "-", texto)
        texto = re.sub(r"-{2,}", "-", texto).strip("-. ")
        texto = re.sub(r"[^A-Za-z0-9.\-]", "", texto)
        texto = texto.strip("-.")
        if not texto:
            texto = "arquivo"
        if texto.isupper() and len(texto) > 3:
            texto = texto.lower()
        return texto + ext

    def _acao_renomear_baguncados(self, p, motivo, agora):
        pasta = pasta_downloads(self.home)
        movidos = []
        if os.path.isdir(pasta):
            for nome in sorted(os.listdir(pasta)):
                if len(movidos) >= p["limite"]:
                    break
                caminho = os.path.join(pasta, nome)
                if nome.startswith(".") \
                        or os.path.isdir(caminho) \
                        or not _nome_baguncado(nome):
                    continue
                novo = self._nome_sensato(nome)
                if novo == nome:
                    continue
                destino = self._nome_unico(pasta, novo)
                shutil.move(caminho, destino)
                movidos.append({"de": destino, "para": caminho})
        return {
            "feitos": len(movidos),
            "titulo": "Renomeei %d arquivo(s) com nome bagunçado"
                      % len(movidos),
            "resultado": "; ".join(
                "%s → %s" % (os.path.basename(m["para"]),
                             os.path.basename(m["de"]))
                for m in movidos[:5]) or "nenhum nome bagunçado",
            "desfazer": {"tipo": "mover_de_volta",
                         "itens": movidos} if movidos else None,
            "conversa": ("Dei nome decente pra %d arquivo(s) "
                         "bagunçado(s) em Downloads."
                         % len(movidos)) if movidos else ""}

    def _acao_quarentena_capturas_antigas(self, p, motivo, agora):
        limite_tempo = agora.timestamp() - p["dias"] * 86400
        movidos = []
        total = 0
        for pasta in _pastas_capturas(self.home):
            if not os.path.isdir(pasta):
                continue
            for nome in sorted(os.listdir(pasta)):
                caminho = os.path.join(pasta, nome)
                try:
                    if not os.path.isfile(caminho) \
                            or os.path.getmtime(caminho) \
                            >= limite_tempo:
                        continue
                    total += os.path.getsize(caminho)
                    movidos.append(self.mover_para_quarentena(
                        caminho, "captura antiga (%d+ dias)"
                        % p["dias"], agora))
                except ValueError:
                    raise
                except Exception:
                    pass
        return {
            "feitos": len(movidos),
            "titulo": "Movi %d captura(s) antiga(s) pra "
                      "quarentena (%s)"
                      % (len(movidos), formatar_bytes(total)),
            "resultado": "%s de capturas com mais de %d dias "
                         "movidas pra quarentena; restaurável "
                         "por %d dias"
                         % (formatar_bytes(total), p["dias"],
                            RETENCAO_QUARENTENA_DIAS),
            "bytes": total,
            "desfazer": {"tipo": "restaurar_quarentena",
                         "itens": movidos} if movidos else None,
            "conversa": ("Movi %d captura(s) antiga(s) pra "
                         "quarentena (%s) — dá pra restaurar "
                         "pelo Diário."
                         % (len(movidos),
                            formatar_bytes(total)))
            if movidos else ""}

    def _acao_juntar_duplicados(self, p, motivo, agora):
        pasta = pasta_downloads(self.home)
        por_tamanho = {}
        if os.path.isdir(pasta):
            for nome in sorted(os.listdir(pasta)):
                caminho = os.path.join(pasta, nome)
                if nome.startswith(".") \
                        or os.path.isdir(caminho) \
                        or os.path.islink(caminho):
                    continue
                try:
                    tamanho = os.path.getsize(caminho)
                except Exception:
                    continue
                if tamanho == 0 or tamanho > 500 * 1024 * 1024:
                    continue
                por_tamanho.setdefault(tamanho, []).append(caminho)
        movidos = []
        total = 0
        for tamanho, caminhos in por_tamanho.items():
            if len(caminhos) < 2 or len(movidos) >= p["limite"]:
                continue
            por_hash = {}
            for caminho in caminhos:
                try:
                    digest = hashlib.sha256()
                    with open(caminho, "rb") as f:
                        for bloco in iter(
                                lambda: f.read(1024 * 1024), b""):
                            digest.update(bloco)
                    por_hash.setdefault(
                        digest.hexdigest(), []).append(caminho)
                except Exception:
                    pass
            for iguais in por_hash.values():
                if len(iguais) < 2:
                    continue
                iguais.sort(key=lambda c: (
                    os.path.getmtime(c), len(os.path.basename(c))))
                for repetido in iguais[1:]:
                    if len(movidos) >= p["limite"]:
                        break
                    total += tamanho
                    movidos.append(self.mover_para_quarentena(
                        repetido, "duplicado de %s"
                        % os.path.basename(iguais[0]), agora))
        return {
            "feitos": len(movidos),
            "titulo": "Juntei duplicados: movi %d cópia(s) pra "
                      "quarentena (%s)"
                      % (len(movidos), formatar_bytes(total)),
            "resultado": "%s em cópias idênticas movidas pra "
                         "quarentena; ficou um de cada"
                         % formatar_bytes(total),
            "bytes": total,
            "desfazer": {"tipo": "restaurar_quarentena",
                         "itens": movidos} if movidos else None,
            "conversa": ("Achei %d arquivo(s) duplicado(s) em "
                         "Downloads: deixei um de cada e movi "
                         "as cópias pra quarentena."
                         % len(movidos)) if movidos else ""}

    def _acao_limpar_downloads_antigos(self, p, motivo, agora):
        pasta = pasta_downloads(self.home)
        limite_tempo = agora.timestamp() - p["dias"] * 86400
        movidos = []
        total = 0
        if os.path.isdir(pasta):
            for nome in sorted(os.listdir(pasta)):
                caminho = os.path.join(pasta, nome)
                ext = os.path.splitext(nome)[1].lower()
                if ext not in EXTENSOES_INSTALADOR \
                        or os.path.isdir(caminho):
                    continue
                try:
                    if os.path.getmtime(caminho) >= limite_tempo:
                        continue
                    total += os.path.getsize(caminho)
                    movidos.append(self.mover_para_quarentena(
                        caminho, "instalador antigo (%d+ dias)"
                        % p["dias"], agora))
                except ValueError:
                    raise
                except Exception:
                    pass
        return {
            "feitos": len(movidos),
            "titulo": "Movi %d instalador(es) velho(s) pra "
                      "quarentena (%s)"
                      % (len(movidos), formatar_bytes(total)),
            "resultado": "%s de instaladores com mais de %d "
                         "dias movidos pra quarentena"
                         % (formatar_bytes(total), p["dias"]),
            "bytes": total,
            "desfazer": {"tipo": "restaurar_quarentena",
                         "itens": movidos} if movidos else None,
            "conversa": ("Movi %d instalador(es) velho(s) de "
                         "Downloads pra quarentena (%s) — dá "
                         "pra restaurar pelo Diário."
                         % (len(movidos),
                            formatar_bytes(total)))
            if movidos else ""}

    def _acao_mover_para_quarentena(self, p, motivo, agora):
        caminho = p["caminho"]
        tamanho = os.path.getsize(caminho) \
            if os.path.isfile(caminho) else 0
        destino = self.mover_para_quarentena(
            caminho, motivo or "decisão do Modo Vivo", agora)
        return {
            "feitos": 1,
            "titulo": "Movi %s pra quarentena"
                      % os.path.basename(caminho),
            "resultado": "restaurável por %d dias pelo Diário"
                         % RETENCAO_QUARENTENA_DIAS,
            "bytes": tamanho,
            "desfazer": {"tipo": "restaurar_quarentena",
                         "itens": [destino]},
            "conversa": ""}

    # ---- decisao autonoma: regras + cerebro ----
    def _cooldown_ok(self, nome, segundos, agora):
        ultima = self.estado["ultima_acao"].get(nome) or 0
        return agora.timestamp() - float(ultima) >= segundos

    def candidatos(self, percepcao, agora):
        """Regras locais: [(prioridade, acao, parametros,
        motivo, importante)] — maior prioridade primeiro."""
        intensidade = self.estado["intensidade"]
        lista = []
        disco = percepcao.get("disco_pct", 0)
        livre = percepcao.get("disco_livre_gb", 999)
        cache = percepcao.get("cache_bytes", 0)
        lixeira = percepcao.get("lixeira", {})
        downloads = percepcao.get("downloads", {})
        ocioso = percepcao.get("ocioso_s")
        pid_janela = percepcao.get("pid_janela")

        if disco >= 92 or livre < 2:
            # Urgente age ja, mas nao repete a cada ciclo se
            # ja tentou ha pouco (diario nao vira spam).
            if self._cooldown_ok("limpar_cache", 3600, agora):
                lista.append((100, "limpar_cache", {"dias": 7},
                              "disco quase cheio (%.0f%%, %.1f "
                              "GB livres)" % (disco, livre),
                              True))
            if self._cooldown_ok("esvaziar_lixeira_antiga",
                                 3600, agora):
                lista.append((95, "esvaziar_lixeira_antiga",
                              {"dias": 7},
                              "disco quase cheio", True))
            for grande in percepcao.get(
                    "arquivos_grandes_velhos", [])[:1]:
                lista.append((90, "comprimir_arquivo",
                              {"caminho": grande["caminho"]},
                              "arquivo grande e velho com o "
                              "disco cheio", True))
        limite_cache = {"calmo": 4, "normal": 2,
                        "agitado": 0.8}[intensidade] * 1024 ** 3
        if cache >= limite_cache and self._cooldown_ok(
                "limpar_cache", 12 * 3600, agora):
            lista.append((60, "limpar_cache",
                          {"dias": {"calmo": 30, "normal": 14,
                                    "agitado": 7}[intensidade]},
                          "cache com %s" % formatar_bytes(cache),
                          False))
        if lixeira.get("bytes", 0) >= 500 * 1024 * 1024 \
                and self._cooldown_ok(
                    "esvaziar_lixeira_antiga", 24 * 3600, agora):
            lista.append((55, "esvaziar_lixeira_antiga",
                          {"dias": 30},
                          "lixeira com %s" % formatar_bytes(
                              lixeira["bytes"]), False))
        limite_downloads = {"calmo": 40, "normal": 20,
                            "agitado": 10}[intensidade]
        if downloads.get("soltos", 0) >= limite_downloads \
                and self._cooldown_ok(
                    "organizar_downloads", 6 * 3600, agora):
            lista.append((50, "organizar_downloads", {},
                          "%d arquivos soltos em Downloads"
                          % downloads["soltos"], False))
        # Processo travado ou comendo a maquina.
        for proc in percepcao.get("processos", []):
            if processo_protegido(proc):
                continue
            if proc.get("idade_s", 0) < 60:
                continue
            travado = proc.get("estado") in ("D", "Z")
            comendo_cpu = proc.get("cpu_pct", 0) >= 90
            comendo_mem = proc.get("mem_pct", 0) >= 35
            if not (travado or comendo_cpu or comendo_mem):
                continue
            if proc["pid"] == pid_janela and not travado \
                    and proc.get("cpu_pct", 0) < 98:
                continue  # o que ele esta usando, nao fecho
            if not self._cooldown_ok(
                    "fechar_processo", 600, agora):
                continue
            motivo = ("travado" if travado else
                      "comendo %.0f%% de CPU"
                      % proc.get("cpu_pct", 0) if comendo_cpu
                      else "comendo %.0f%% da memória"
                      % proc.get("mem_pct", 0))
            lista.append((85 if travado else 75,
                          "fechar_processo",
                          {"pid": proc["pid"],
                           "nome": proc["nome"]},
                          "%s %s" % (proc["nome"], motivo),
                          travado or comendo_cpu))
            break
        if percepcao.get("mem_pct", 0) >= 90 \
                and self._cooldown_ok(
                    "liberar_memoria", 1800, agora):
            lista.append((70, "liberar_memoria", {},
                          "memória em %.0f%%"
                          % percepcao["mem_pct"], False))
        # Noite: volume e brilho baixos, uma vez por noite.
        if (agora.hour >= 23 or agora.hour < 6) \
                and (percepcao.get("volume") or 0) > 60 \
                and self._cooldown_ok(
                    "ajustar_volume", 12 * 3600, agora):
            lista.append((40, "ajustar_volume", {"nivel": 30},
                          "madrugada com volume alto", False))
        if (agora.hour >= 22 or agora.hour < 6) \
                and (shutil.which("brightnessctl")
                     or shutil.which("xrandr")) \
                and self._cooldown_ok(
                    "ajustar_brilho", 12 * 3600, agora):
            lista.append((35, "ajustar_brilho", {"nivel": 40},
                          "noite, brilho mais baixo descansa a "
                          "vista", False))
        # Tarefas de mordomo, com calma e quando ele nao esta
        # no meio de alguma coisa (ocioso ou madrugada).
        tranquilo = ocioso is None or ocioso >= 600 \
            or agora.hour < 6
        if tranquilo and self._cooldown_ok(
                "backup_recentes", 24 * 3600, agora) \
                and 6 <= agora.hour < 23:
            lista.append((45, "backup_recentes", {"dias": 1},
                          "cópia de segurança diária dos "
                          "documentos recentes", False))
        if tranquilo and percepcao.get("capturas_antigas", 0) >= 10 \
                and self._cooldown_ok(
                    "quarentena_capturas_antigas", 7 * 86400,
                    agora):
            lista.append((30, "quarentena_capturas_antigas",
                          {"dias": 90},
                          "%d capturas antigas"
                          % percepcao["capturas_antigas"], False))
        if tranquilo and downloads.get("soltos", 0) >= 10 \
                and self._cooldown_ok(
                    "juntar_duplicados", 7 * 86400, agora):
            lista.append((28, "juntar_duplicados", {},
                          "procurar duplicados em Downloads",
                          False))
        if tranquilo and percepcao.get("nomes_baguncados", 0) >= 5 \
                and self._cooldown_ok(
                    "renomear_baguncados", 12 * 3600, agora):
            lista.append((26, "renomear_baguncados", {},
                          "%d nomes bagunçados em Downloads"
                          % percepcao["nomes_baguncados"], False))
        if tranquilo and self._cooldown_ok(
                "limpar_downloads_antigos", 7 * 86400, agora):
            lista.append((24, "limpar_downloads_antigos",
                          {"dias": 180},
                          "instaladores velhos em Downloads",
                          False))
        for grande in percepcao.get(
                "arquivos_grandes_velhos", [])[:1]:
            if tranquilo and self._cooldown_ok(
                    "comprimir_arquivo", 24 * 3600, agora):
                lista.append((32, "comprimir_arquivo",
                              {"caminho": grande["caminho"]},
                              "arquivo de %s parado há %d dias"
                              % (formatar_bytes(grande["bytes"]),
                                 grande["idade_dias"]), False))
        lista.sort(key=lambda item: -item[0])
        return lista

    def _assinatura(self, percepcao, candidatos):
        partes = [c[1] for c in candidatos]
        partes.append("disco%d" % int(percepcao.get("disco_pct", 0)
                                      // 5))
        partes.append("mem%d" % int(percepcao.get("mem_pct", 0)
                                    // 10))
        return "|".join(partes)

    def _prompt_decisao(self, percepcao, candidatos):
        linhas_catalogo = []
        for nome, spec in sorted(CATALOGO.items()):
            params = ", ".join(
                "%s (%s%s)" % (
                    campo, regra["tipo"],
                    ", padrão %s" % regra["padrao"]
                    if "padrao" in regra else "")
                for campo, regra in spec["parametros"].items())
            linhas_catalogo.append("- %s: %s. Parâmetros: %s"
                                   % (nome, spec["descricao"],
                                      params or "nenhum"))
        resumo = {
            "hora": percepcao.get("quando"),
            "cpu_pct": percepcao.get("cpu_pct"),
            "mem_pct": percepcao.get("mem_pct"),
            "disco_pct": percepcao.get("disco_pct"),
            "disco_livre_gb": percepcao.get("disco_livre_gb"),
            "cache": formatar_bytes(
                percepcao.get("cache_bytes", 0)),
            "downloads_soltos": percepcao.get(
                "downloads", {}).get("soltos"),
            "lixeira": formatar_bytes(
                percepcao.get("lixeira", {}).get("bytes", 0)),
            "programa_ativo": percepcao.get("programa_ativo"),
            "ocioso_s": percepcao.get("ocioso_s"),
            "processos_pesados": [
                {"pid": p["pid"], "nome": p["nome"],
                 "cpu_pct": p["cpu_pct"],
                 "mem_pct": p["mem_pct"]}
                for p in percepcao.get("processos", [])[:5]],
            "sugestoes_das_regras": [
                {"acao": c[1], "motivo": c[3]}
                for c in candidatos[:5]],
        }
        return (
            "Você é o DUKA (antes Ultron), morador autônomo do PC do Carlos, "
            "com memória persistente e Diário do Ultron — nunca "
            "responda como assistente de IA ou modelo de "
            "linguagem. "
            "Decida UMA ação de cuidado com a casa (o PC) agora, "
            "ou nenhuma. Você NÃO pode inventar comando: só pode "
            "escolher uma ação do catálogo fechado abaixo, com "
            "parâmetros válidos. Arquivo do sistema operacional "
            "não pode apagar; seu território é a home do Carlos.\n"
            "Estado do PC: %s\nCatálogo fechado:\n%s\n"
            "Responda SÓ com JSON: {\"acao\": \"nome_ou_nenhuma\", "
            "\"parametros\": {...}, \"motivo\": \"curto\"}"
            % (json.dumps(resumo, ensure_ascii=False),
               "\n".join(linhas_catalogo)))

    def _chamar_cerebro(self, prompt):
        if self.chamador_llm is not None:
            return self.chamador_llm(prompt)
        # Mesma infraestrutura do chat (v6.7.3): diagnostico
        # antes (sem cerebro utilizavel, nem tenta — regras
        # locais decidem na hora, sem esperar timeout de
        # Ollama parado), failover detalhado com timeout
        # adaptativo. Todos falhando, devolve "".
        try:
            from cerebro import (
                ordem_utilizavel,
                chamar_com_failover_detalhado,
                chamadores_padrao, rotear_pergunta,
                aplicar_roteamento)
        except Exception:
            return ""
        chamadores = chamadores_padrao()
        try:
            ordem, falhas_previas, _diag = ordem_utilizavel(
                self.janela)
            ajustes = self.estado.get("autoajustes") or {}
            preferido = ajustes.get("ordem_cerebros")
            nomes = [o[0] for o in ordem]
            if preferido and preferido in nomes:
                ordem = sorted(
                    ordem, key=lambda o: 0
                    if o[0] == preferido else 1)
            elif ajustes.get("caminho_cerebro") == "local":
                # Governador (v6.7.14): conexao ruim/sem
                # internet = local primeiro, nuvem de reserva.
                ordem = sorted(
                    ordem, key=lambda o: 0
                    if o[0] == "ollama" else 1)
            elif ajustes.get("caminho_cerebro") == "nuvem":
                # Conexao boa: peso pra nuvem, PC leve.
                ordem = sorted(
                    ordem, key=lambda o: 1
                    if o[0] == "ollama" else 0)
            # Travas v7.2.6 tambem aqui: segredo nenhum,
            # sensivel nunca cerebro de teste, limite
            # descansa e troca sem travar.
            decisao = rotear_pergunta(
                prompt, local_disponivel=any(
                    o[0] == "ollama" for o in ordem),
                nuvem_disponivel=any(
                    o[0] != "ollama" for o in ordem))
            if decisao.get("destino") == "nenhum":
                return ""
            if decisao.get("sensivel") or \
                    decisao.get("privado"):
                # Sensivel/privado nunca pra reserva
                # (teste/codigo), tambem no Modo Vivo.
                ordem = aplicar_roteamento(ordem, decisao)
            if not ordem:
                return ""
            texto, _usado, _falhas = \
                chamar_com_failover_detalhado(
                    prompt, ordem, chamadores,
                    falhas_previas=falhas_previas,
                    tarefa=decisao.get("tarefa"))
        except Exception:
            return ""
        return texto or ""

    def decidir_com_cerebro(self, percepcao, candidatos, agora):
        """Pergunta ao cerebro quando ha algo relevante e a
        assinatura mudou. Devolve entrada executada ou None
        (regras locais decidem). Resposta fora do catalogo e
        recusada e registrada por executar_acao."""
        if not candidatos:
            return None
        espera = ESPERA_LLM_S[self.estado["intensidade"]]
        ultima = float(self.estado.get("ultima_decisao_llm") or 0)
        assinatura = self._assinatura(percepcao, candidatos)
        if agora.timestamp() - ultima < espera \
                and assinatura == self.estado.get(
                    "assinatura_llm"):
            return None
        if agora.timestamp() - ultima < 300:
            return None  # nunca chama em rajada
        resposta = self._chamar_cerebro(
            self._prompt_decisao(percepcao, candidatos))
        with self._lock:
            self.estado["ultima_decisao_llm"] = agora.timestamp()
            self.estado["assinatura_llm"] = assinatura
            self.salvar()
        if not resposta or str(resposta).startswith("Erro"):
            return None
        achado = re.search(r"\{.*\}", str(resposta), re.DOTALL)
        if not achado:
            self.registrar(
                "recusa", "Recusei uma decisão do cérebro",
                motivo="resposta sem JSON válido",
                resultado=str(resposta)[:200], origem="llm",
                quando=agora)
            return None
        try:
            decisao = json.loads(achado.group(0))
        except Exception:
            self.registrar(
                "recusa", "Recusei uma decisão do cérebro",
                motivo="JSON inválido",
                resultado=str(resposta)[:200], origem="llm",
                quando=agora)
            return None
        acao = decisao.get("acao")
        if acao in (None, "", "nenhuma", "nada"):
            return None
        entrada = self.executar_acao(
            acao, decisao.get("parametros") or {},
            motivo=_sem_documento(
                decisao.get("motivo") or "decisão do cérebro"
            )[:200], origem="llm", agora=agora)
        if entrada is None:
            # Acao executou e nao fez nada: nao registra e nao
            # cai pras regras executarem tudo de novo neste ciclo.
            return {"acao": "sem_resultado", "feitos": 0}
        return entrada


    # ---- presenca viva + papel por humor (v6.7.11) ----
    def _ativo(self):
        return bool(self.estado.get("ligado")
                    and not self.estado.get("pausado"))

    def _falar_espontaneo(self, evento, agora,
                          contexto_real="", coletar=True):
        """Fala espontanea pela fila anti-spam existente
        (teto por hora do ritmo + silencio de madrugada).
        Registra no Diario so se a fala saiu de verdade."""
        if not self._ativo() or self.em_silencio(agora):
            return None
        import presenca
        chamador = None
        # Cerebro so quando ja ha chamador injetado ou
        # provedor utilizavel: _chamar_cerebro ja devolve ""
        # sem cerebro, e a fala cai no fallback local.
        chamador = self._chamar_cerebro
        texto = presenca.fala_espontanea(
            evento, humor=self.estado.get("humor", ""),
            energia=self.estado.get("energia"),
            contexto_real=contexto_real, chamador=chamador)
        if not texto or not self.pode_comentar(agora):
            return None  # teto da hora: nem enfileira
        with self._lock:
            self._fila_conversa.append(
                (_sem_documento(texto)[:300], False))
        if not coletar:
            # No ciclo, quem coleta (agrupando) e o ciclo.
            return texto
        mensagem = self.coletar_mensagem_conversa(agora)
        if not mensagem:
            return None  # teto da hora: nao vira spam depois
        self.registrar(
            "presenca_" + str(evento.get("tipo") or "fala"),
            "Comentei na Conversa: " + mensagem[:120],
            motivo="presenca viva (%s)"
                   % (evento.get("tipo") or ""),
            resultado=mensagem[:300], origem="presenca",
            quando=agora)
        return mensagem

    # ---- percepcao de tela + clipboard (v6.9.1) ----
    def percepcao_tela_obj(self):
        if self._percepcao_tela is None:
            import percepcao_tela
            self._percepcao_tela = \
                percepcao_tela.PercepcaoTela(
                    pasta_dados=self.pasta_dados,
                    relogio=self.relogio)
        return self._percepcao_tela

    def clipboard_obj(self):
        if self._clipboard is None:
            import percepcao_tela
            self._clipboard = \
                percepcao_tela.ClipboardInteligente(
                    relogio=self.relogio)
        return self._clipboard

    def observar_tela(self, percepcao, agora=None):
        """Troca de foco -> comentario de mordomo (ou
        None), pela fila anti-spam de sempre. Titulo
        sensivel: nem comentario, nem registro. O Diario
        guarda so o programa, nunca o titulo."""
        agora = agora or self.agora()
        percepcao = percepcao or {}
        # Olhos aprendendo rotina (v7.2.6): so com olhos
        # da tela abertos; privado/conversa nao aprende.
        try:
            import rotina_olhos as _rotina
            aprendido = _rotina.observar(
                percepcao.get("programa_ativo"),
                percepcao.get("janela_ativa"), agora=agora,
                olhos_abertos=bool(self.estado.get(
                    "olhos_tela", True)),
                pasta_dados=self.pasta_dados,
                ocioso_s=percepcao.get("ocioso_s"))
            aviso_rotina = aprendido.get("pergunta") or \
                aprendido.get("sugestao") or ""
            if aviso_rotina and self.pode_comentar(agora):
                with self._lock:
                    self._fila_conversa.append(
                        (aviso_rotina[:300], False))
                coletada_r = \
                    self.coletar_mensagem_conversa(agora)
                if coletada_r:
                    self.registrar(
                        "rotina_olhos",
                        "Aprendizado de rotina: %s"
                        % (aprendido.get("atividade")
                           or "?"),
                        motivo="olhos aprendendo rotina "
                               "(local, sem conversa/"
                               "senha/imagem)",
                        resultado=coletada_r[:300],
                        origem="presenca", quando=agora)
                    return coletada_r
        except Exception:
            pass
        try:
            mensagem = self.percepcao_tela_obj().observar(
                percepcao.get("programa_ativo"),
                percepcao.get("janela_ativa"), agora=agora,
                ativo=self._ativo(),
                olhos_abertos=bool(self.estado.get(
                    "olhos_tela", True)),
                silencio=self.em_silencio(agora))
        except Exception:
            return None
        if not mensagem or not self.pode_comentar(agora):
            return None
        with self._lock:
            self._fila_conversa.append(
                (_sem_documento(mensagem)[:300], False))
        coletada = self.coletar_mensagem_conversa(agora)
        if not coletada:
            return None
        self.registrar(
            "percepcao_tela",
            "Percebi o programa em foco: %s"
            % (percepcao.get("programa_ativo") or "?"),
            motivo="olhos da tela (percepcao, sem "
                   "gravacao e sem titulo registrado)",
            resultado=coletada[:300], origem="presenca",
            quando=agora)
        return coletada

    def observar_presenca(self, percepcao, agora=None,
                          faixa=None):
        """Percepcao leve -> evento de presenca (volta apos
        idle, programa/musica novos). Devolve a mensagem que
        saiu na Conversa ou None. Modo Vivo desligado/
        pausado ou madrugada = quieto (mas o estado de
        presenca acompanha, pra nao disparar atrasado)."""
        agora = agora or self.agora()
        percepcao = percepcao or {}
        import presenca
        with self._lock:
            estado_p = presenca.sanitizar_estado(
                self.estado.get("presenca"))
            eventos = []
            for evento in (
                    presenca.detectar_voltou(
                        estado_p, percepcao.get("ocioso_s"),
                        agora),
                    presenca.detectar_musica(
                        estado_p, faixa, agora)):
                if evento:
                    eventos.append(evento)
            # Programa em foco (v6.9.1): quem reage e a
            # percepcao de tela (mascara titulo sensivel,
            # anti-spam proprio, sem gastar cerebro) — o
            # detectar_programa da presenca nao comenta
            # mais, pra nao duplicar. O estado acompanha.
            if percepcao.get("programa_ativo"):
                estado_p["ultimo_programa"] = \
                    percepcao["programa_ativo"]
            self.estado["presenca"] = estado_p
            self.salvar()
        if not self._ativo() or self.em_silencio(agora):
            return None
        if eventos:
            # Um comentario por vez (o mais humano
            # primeiro); os outros ja consumiram o
            # cooldown deles.
            prioridade = {"voltou": 0, "musica": 1}
            eventos.sort(key=lambda e: prioridade.get(
                e.get("tipo"), 9))
            return self._falar_espontaneo(eventos[0], agora)
        return self.observar_tela(percepcao, agora)

    def observar_olhos(self, nome, agora=None):
        """Leitura dos olhos (nome reconhecido ou ''). Entrada
        cumprimenta uma vez (debounce em presenca.py); saida
        e notada em silencio. Olhos fechados/Modo Vivo
        parado = sem percepcao nem cumprimento."""
        agora = agora or self.agora()
        if not self.estado.get("olhos_abertos", True):
            return None
        import presenca
        with self._lock:
            estado_p = presenca.sanitizar_estado(
                self.estado.get("presenca"))
            evento = presenca.detectar_olhos(
                estado_p, nome, agora)
            self.estado["presenca"] = estado_p
            self.salvar()
        # v7.3.6: quem avisa entrou/saiu do quarto e o
        # presenca_casa (basico, Conversa + Telegram, 1x
        # por transicao). A saudacao antiga daqui tinha
        # cooldown de 1 h + fila anti-spam + cerebro e
        # engolia/duplicava a volta — nao fala mais; o
        # estado de presenca continua acompanhando.
        if evento and evento.get("tipo") == "olhos_saiu":
            self.registrar(
                "presenca_olhos_saiu",
                "%s saiu do quadro da webcam"
                % evento.get("nome", ""),
                motivo="olhos do Ultron (percepcao, sem "
                       "gravacao)",
                origem="presenca", quando=agora)
        return None

    def trocar_papel_por_humor(self, agora=None):
        """Rotacao do papel conforme humor (papel_parede.py
        segura teto/intervalo/madrugada/validacao). Anuncia
        na Conversa e registra no Diario."""
        agora = agora or self.agora()
        if not self._ativo():
            return None
        try:
            import papel_parede
            resultado = papel_parede.trocar_por_humor(
                humor=self.estado.get("humor", ""),
                agora=agora)
        except Exception:
            return None
        if resultado.get("ok"):
            self.registrar(
                "papel_parede_humor",
                "Troquei o papel de parede pra %s"
                % os.path.basename(
                    resultado.get("caminho") or ""),
                motivo="humor %s (energia %s)"
                       % (self.estado.get("humor"),
                          self.estado.get("energia")),
                resultado=resultado.get("caminho") or "",
                origem="presenca", quando=agora,
                conversa=resultado.get("mensagem") or "")
            return resultado
        if resultado.get("mensagem"):
            # Aviso unico (pasta sem imagem valida): fila
            # anti-spam decide se sai agora.
            with self._lock:
                self._fila_conversa.append(
                    (_sem_documento(
                        resultado["mensagem"])[:300], False))
        return resultado

    def assunto_e_ideia_do_dia(self, agora=None,
                              coletar=True):
        """1x/dia cada: puxa assunto so com fato real do
        Diario/memoria e propoe ideia guardada da
        Autoevolucao. Sem fato/ideia, silencio — nao inventa.
        Devolve a mensagem que saiu ou None."""
        agora = agora or self.agora()
        if not self._ativo() or self.em_silencio(agora) \
                or agora.hour < 7:
            return None
        import presenca
        hoje = agora.strftime("%Y-%m-%d")
        with self._lock:
            estado_p = presenca.sanitizar_estado(
                self.estado.get("presenca"))
        # Assunto primeiro (memoria do ontem); ideia em outro
        # momento do dia, pra nao virar rajada de fala. O dia
        # so e marcado quando a fala sai: sem fato de manha,
        # um fato que aparecer depois ainda pode virar
        # assunto (a varredura e leve, 1x por ciclo).
        if estado_p.get("assunto_dia") != hoje:
            evento = presenca.assunto_real(
                agora, diario=self.diario(),
                pasta_dados=self.pasta_dados)
            if evento:
                mensagem = self._falar_espontaneo(
                    evento, agora,
                    contexto_real=evento.get("fato", ""),
                    coletar=coletar)
                if mensagem:
                    with self._lock:
                        estado_p["assunto_dia"] = hoje
                        self.estado["presenca"] = estado_p
                        self.salvar()
                return mensagem
        if estado_p.get("ideia_dia") != hoje \
                and agora.hour >= 14:
            evento = presenca.ideia_espontanea(
                agora, pasta_dados=self.pasta_dados)
            if evento:
                mensagem = self._falar_espontaneo(
                    evento, agora, coletar=coletar)
                if mensagem:
                    with self._lock:
                        estado_p["ideia_dia"] = hoje
                        self.estado["presenca"] = estado_p
                        self.salvar()
                return mensagem
        return None


    def refletir_agora(self, agora=None, forcar=False,
                       origem="noturna"):
        """Reflexao (v6.7.13): le Diario + conversas do dia,
        guarda conclusoes e deixa resumo pra manha. Quieto:
        nada sai na Conversa aqui. Devolve o dict da reflexao
        (rodou False se nao era hora)."""
        agora = agora or self.agora()
        if not self.estado.get("reflexao", True) and not forcar:
            return {"rodou": False, "resumo": ""}
        if not self._ativo() and not forcar:
            return {"rodou": False, "resumo": ""}
        import reflexao
        resultado = reflexao.refletir(
            agora=agora, diario=self.diario(),
            pasta_dados=self.pasta_dados,
            chamador=self._chamar_cerebro, forcar=forcar)
        if resultado.get("rodou"):
            conclusoes = resultado.get("conclusoes") or {}
            self.registrar(
                "reflexao_noturna",
                "Refleti sobre o dia (%s)" % resultado.get(
                    "data", ""),
                motivo="reflexao %s: onde falhei, o que podia "
                       "ser mais rapido, o que aprendi" % origem,
                resultado="; ".join(
                    conclusoes.get("aprendeu") or [])[:300],
                origem="reflexao", quando=agora)
            aula = resultado.get("aula")
            if aula:
                self.registrar(
                    "aula_muse",
                    "Aula da Muse: %s (%d de %d)%s"
                    % (aula["titulo"], aula["feitas"],
                       aula["total"],
                       " — revisão" if aula.get("revisao")
                       else ""),
                    motivo="currículo das Aulas da Muse, uma "
                           "lição por noite na reflexão",
                    resultado="Conclusão: %s%s" % (
                        aula["conclusao"],
                        "; regra aplicada nas regras "
                        "aprendidas" if aula.get(
                            "regra_guardada") else ""),
                    detalhes=aula.get("texto", "")[:300],
                    origem="aula_muse", quando=agora)
        return resultado

    def _reflexao_e_resumo(self, agora):
        """No ciclo: a noite reflete quieto; de manha entrega
        o resumo pendente pela fila anti-spam (1x)."""
        if not self.estado.get("reflexao", True):
            return
        try:
            import reflexao
            # Fundo pausado por pressao (v6.7.14): reflexao e
            # adiada, nao cancelada; resumo de manha sai igual.
            fundo_pausado = bool(
                (self.estado.get("autoajustes") or {}).get(
                    "fundo_pausado"))
            if not fundo_pausado and reflexao.deve_refletir(
                    agora, self.pasta_dados):
                self.refletir_agora(agora)
                return
            resumo = reflexao.resumo_pendente(
                agora, self.pasta_dados)
            if resumo and self._ativo() \
                    and not self.em_silencio(agora):
                with self._lock:
                    self._fila_conversa.append(
                        (_sem_documento(resumo)[:300], False))
                reflexao.marcar_resumo_entregue(
                    self.pasta_dados)
        except Exception:
            pass

    def executar_ciclo(self, agora=None, percepcao=None):
        """Um ciclo de vida: percebe, atualiza humor, decide e
        age. Devolve dict com entradas, mensagem de conversa
        (agrupada, anti-spam) e humor/energia/expressao."""
        agora = agora or self.agora()
        if percepcao is None:
            intervalo = None
            if self._instante_anterior is not None:
                intervalo = max(
                    1.0, agora.timestamp()
                    - self._instante_anterior)
            percepcao = perceber(
                self.home, agora, completo=True,
                anterior_cpu=self._cpu_anterior or None,
                intervalo_s=intervalo,
                ler_janela=bool(self.estado.get(
                    "olhos_tela", True)))
            self._cpu_anterior = {
                p["pid"]: p.get("cpu_s", 0)
                for p in percepcao.get("processos", [])}
            self._instante_anterior = agora.timestamp()
        self.ultima_percepcao = percepcao
        energia, humor, expressao = calcular_humor(agora,
                                                   percepcao)
        with self._lock:
            self.estado["energia"] = energia
            self.estado["humor"] = humor
            self.estado["expressao"] = expressao
            self.salvar()
        entradas = []
        # Retencao da quarentena: uma vez por dia.
        ultima_limpeza = float(
            self.estado.get("ultima_limpeza_quarentena") or 0)
        if agora.timestamp() - ultima_limpeza >= 86400:
            with self._lock:
                self.estado["ultima_limpeza_quarentena"] = \
                    agora.timestamp()
                self.salvar()
            self.limpar_quarentena_antiga(agora)
        candidatos = self.candidatos(percepcao, agora)
        # Urgente (disco/processo travado) age ja, sem esperar
        # o cerebro; o resto pode passar pela decisao dele.
        urgentes = [c for c in candidatos if c[0] >= 85]
        resto = [c for c in candidatos if c[0] < 85]
        max_acoes = MAX_ACOES_CICLO[self.estado["intensidade"]]
        for _prio, acao, params, motivo, _imp in urgentes:
            if len(entradas) >= max_acoes:
                break
            entrada = self.executar_acao(
                acao, params, motivo=motivo, origem="regra",
                agora=agora)
            if entrada is not None:
                entradas.append(entrada)
        if len(entradas) < max_acoes and resto:
            entrada_llm = self.decidir_com_cerebro(
                percepcao, resto, agora)
            if entrada_llm is not None \
                    and entrada_llm.get("acao") not in (
                        "recusa", "sem_resultado"):
                entradas.append(entrada_llm)
            elif entrada_llm is None:
                for _prio, acao, params, motivo, _imp in resto:
                    if len(entradas) >= max_acoes:
                        break
                    entrada = self.executar_acao(
                        acao, params, motivo=motivo,
                        origem="regra", agora=agora)
                    if entrada is not None:
                        entradas.append(entrada)
        # Puxar assunto sozinho, sem virar pedido de permissao:
        # disco enchendo ele comenta (e ja esta cuidando).
        if 85 <= percepcao.get("disco_pct", 0) < 92 \
                and self._cooldown_ok("comentario_disco",
                                      24 * 3600, agora):
            with self._lock:
                self.estado["ultima_acao"]["comentario_disco"] = \
                    agora.timestamp()
                self._fila_conversa.append((
                    "Seu disco tá ficando cheio (%.0f%%). Vou "
                    "cuidando disso do meu jeito, tá no Diário."
                    % percepcao["disco_pct"], False))
                self.salvar()
        # Presenca viva (v6.7.11): papel conforme o humor e
        # assunto/ideia do dia entram na mesma fila anti-spam
        # (teto por hora + madrugada) antes de coletar.
        # Reflexao noturna/resumo de manha (v6.7.13): pensa
        # quieto a noite mesmo com silencio de fala; o
        # resumo entra na fila anti-spam de manha.
        try:
            self._reflexao_e_resumo(agora)
        except Exception:
            pass
        if self._ativo():
            try:
                self.trocar_papel_por_humor(agora)
            except Exception:
                pass
            try:
                self.assunto_e_ideia_do_dia(agora, coletar=False)
            except Exception:
                pass
        mensagem = self.coletar_mensagem_conversa(agora)
        resultado = {"entradas": entradas, "mensagem": mensagem,
                     "energia": self.estado["energia"],
                     "humor": self.estado["humor"],
                     "expressao": self.estado["expressao"],
                     "percepcao": percepcao}
        self._emitir({"tipo": "ciclo", **resultado})
        return resultado


# ------------------------------------------------------------------
# Servico: thread de vida (percepcao leve + decisao + rede)
# ------------------------------------------------------------------
class ServicoModoVivo(object):
    def __init__(self, motor=None, janela=None,
                 intervalo_percepcao_s=60, varredor_rede=None,
                 registro_rede=None, carencia_s=None):
        self.motor = motor or MotorModoVivo(janela=janela)
        if janela is not None:
            self.motor.janela = janela
        self.intervalo_percepcao_s = intervalo_percepcao_s
        self.varredor_rede = varredor_rede
        self._registro_rede = registro_rede
        self.carencia_s = CARENCIA_PRIMEIRA_VEZ_S \
            if carencia_s is None else carencia_s
        self._lock = threading.RLock()
        self._ouvintes = []
        self._parar = threading.Event()
        self._thread = None
        self._iniciado_em = None
        self.ultima_percepcao = None
        self.motor.ao_evento = self._ao_evento_motor
        self._olhos = None
        self._ultima_faixa_em = 0.0
        # Governador de hardware (v6.7.14).
        self._governador = None
        self._motivos_base = []
        self._olhos_pausados_pressao = False
        self._ultimo_tick_governador = 0.0
        self._ultimo_aviso_governador = 0.0
        # v6.8.1: uma avaliacao do governador por vez. A
        # thread de abertura, o tick de 20 s e a medicao de
        # conexao chamam avaliar_hardware em paralelo; sem
        # trava, duas avaliacoes simultaneas viam a mesma
        # "primeira decisao" e anunciavam em dobro/triplo.
        self._lock_governador = threading.Lock()
        self._medindo_conexao = False
        self.ultima_decisao_hardware = None
        # Caixa de correio (v6.7.15): nunca duas
        # sincronizacoes ao mesmo tempo.
        self._lock_correio = threading.Lock()
        self._conferindo_correio = False
        # Instalacao/descoberta (v6.8.4): uma de cada vez.
        self._lock_instalacao = threading.Lock()
        self._lock_descoberta = threading.Lock()
        self._ultimo_tick_instalacao = 0.0
        self._ultimo_tick_descoberta = 0.0
        self._ultimo_tick_tela = 0.0
        self._lock_sabedoria = threading.Lock()
        self._lock_autocuidado = threading.Lock()
        self._lock_surpresa = threading.Lock()
        # Vigia de atualizacao comum (v7.1.9): uma
        # conferencia/instalacao por vez, fora da thread
        # de vida pra download grande nao travar o resto.
        self._lock_atualizacao_pc = threading.RLock()
        self._atualizacao_pc_em_andamento = False
        self._ultimo_progresso_atualizacao_pc = ""
        self._vigia_atualizacao_rodando = False
        # Inventario da casa contado pelo Carlos (v6.9.9):
        # semeia na galaxia uma vez, idempotente.
        try:
            import memoria as _memoria
            _memoria.garantir_inventario_casa()
        except Exception:
            pass

        # v7.18.0 ("ensina as tres"): a Muse pode
        # cutucar a vigia do correio pela porta do
        # Tailscale (POST /atualizar-agora) sem
        # esperar o tick de 5 min.
        try:
            import conecta_tudo as _ct_gatilho
            _ct_gatilho.registrar_gatilho_atualizacao(
                self._atualizar_correio_agora)
            # Sala direta pela tailnet (v7.23.4):
            # POST /sala do app entra na Conversa pelo
            # mesmo turno do Telegram/correio.
            _ct_gatilho.registrar_tratador_sala(
                self._sala_direta)
        except Exception:
            pass

    def _sala_direta(self, texto, mensagem):
        """Mensagem do app pela tailnet: conversa vai
        pra Conversa (resposta assincrona assinada
        DUKA); SUPORTE guardado e avisado ao Senhor,
        sem resposta comum. Segredo ja barrado em
        sala_app.receber_mensagem."""
        mensagem = mensagem or {}
        tipo = str(mensagem.get("tipo") or "conversa")
        try:
            self.motor.registrar(
                "sala_app",
                "Mensagem do Senhor na sala do app "
                "(%s, tailnet)" % tipo,
                motivo="sala dos tres direta",
                resultado=("guardado pra responder"
                           if tipo == "suporte"
                           else "entregue pra Conversa"),
                origem="sala_app")
        except Exception:
            pass
        if tipo == "suporte":
            self._avisar({
                "tipo": "conversa",
                "mensagem": "Senhor, chegou pedido de "
                            "SUPORTE na sala do app — "
                            "guardei. Diz 'responder "
                            "tal pessoa' com o ditado "
                            "que eu mando a resposta "
                            "assinada.",
                "importante": True,
                "expressao": "Atento",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})
            return None
        self._avisar({
            "tipo": "sala_app_mensagem",
            "mensagem": texto,
            "sala_id": mensagem.get("id"),
            "sala_tipo": tipo})
        return None

    def _atualizar_correio_agora(self):
        """Cutucao da Muse pela porta: baixa da caixa
        e verifica o zip na hora, pelo caminho de
        sempre (instala + evento de reinicio)."""
        try:
            import correio as _correio_agora
            _correio_agora.baixar_da_caixa(
                pasta_dados=self.motor.pasta_dados)
        except Exception:
            pass
        texto = self.verificar_zip_correio()
        if texto:
            self._avisar({
                "tipo": "conversa", "mensagem": texto,
                "importante": True,
                "expressao": "Feliz",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})

    # ---- ouvintes / eventos ----
    def adicionar_ouvinte(self, funcao):
        with self._lock:
            if funcao not in self._ouvintes:
                self._ouvintes.append(funcao)

    def _avisar(self, evento):
        # v7.4.2: aviso/resposta usa o tratamento
        # pedido ("Senhor") no vocativo, Conversa e
        # Telegram. Mencao de verdade fica intacta.
        try:
            if isinstance(evento, dict) and evento.get(
                    "mensagem"):
                import identidade as _identidade
                evento = dict(evento)
                evento["mensagem"] = \
                    _identidade.aplicar_tratamento_texto(
                        evento["mensagem"])
        except Exception:
            pass
        with self._lock:
            ouvintes = list(self._ouvintes)
        for funcao in ouvintes:
            try:
                funcao(evento)
            except Exception:
                pass

    def _ao_evento_motor(self, evento):
        self._avisar(evento)

    @property
    def estado(self):
        return self.motor.estado

    @property
    def ativo(self):
        # Sono atomico (v7.6.8): dormindo nao mexe em
        # nada — presenca/vigia/loop param juntos.
        return bool(self.estado["ligado"]
                    and not self.estado["pausado"]
                    and not self.estado.get("dormindo"))

    def registro_rede(self):
        if self._registro_rede is None:
            import rede_vigia
            self._registro_rede = rede_vigia.RegistroRede()
        return self._registro_rede

    # ---- controles do Carlos ----
    def _aprendizado_reinicio(self, ligado):
        try:
            import estado_reinicio
            if ligado:
                return estado_reinicio.registrar_religamento_manual(
                    "modo_vivo")
            return estado_reinicio.registrar_desligamento_manual(
                "modo_vivo")
        except Exception:
            return ""

    def ligar(self):
        with self._lock:
            self.estado["ligado"] = True
            self.estado["pausado"] = False
            self.estado["dormindo"] = False
            self.motor.salvar()
        self.iniciar()
        frase = self._aprendizado_reinicio(True)
        return ("Modo Vivo ligado: eu cuido do PC sozinho e "
                "conto tudo na Conversa e no Diário."
                + (" " + frase if frase else ""))

    def desligar(self):
        with self._lock:
            self.estado["ligado"] = False
            self.motor.salvar()
        if self._olhos is not None:
            self._olhos.fechar()
        self._sincronizar_detector_olhos()
        self._avisar({"tipo": "estado"})
        frase = self._aprendizado_reinicio(False)
        return ("Modo Vivo desligado. Fico quieto, só respondo "
                "quando você chamar."
                + (" " + frase if frase else ""))

    def pausar(self):
        with self._lock:
            self.estado["pausado"] = True
            self.motor.salvar()
        if self._olhos is not None:
            self._olhos.fechar()
        self._sincronizar_detector_olhos()
        self._avisar({"tipo": "estado"})
        return ("Beleza, parei de mexer. Quando quiser, diz "
                "'volta a mexer'.")

    def retomar(self):
        with self._lock:
            self.estado["ligado"] = True
            self.estado["pausado"] = False
            self.estado["dormindo"] = False
            self.motor.salvar()
        self.iniciar()
        frase = self._aprendizado_reinicio(True)
        return ("Voltei a mexer e a cuidar da casa."
                + (" " + frase if frase else ""))

    def definir_intensidade(self, intensidade):
        if intensidade not in INTENSIDADES:
            return False, "Intensidade precisa ser Calmo, " \
                          "Normal ou Agitado."
        with self._lock:
            self.estado["intensidade"] = intensidade
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return True, "Modo Vivo em ritmo %s." % intensidade

    def definir_autoevolucao(self, ligada):
        with self._lock:
            self.estado["autoevolucao"] = bool(ligada)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Autoevolução ligada: 1x por dia eu penso em 3 "
                "ideias de melhoria, aplico só ajuste seguro do "
                "catálogo e guardo ideia de código pra próxima "
                "versão." if ligada else
                "Autoevolução desligada: não penso em melhoria "
                "sozinho nem mexo em ajuste nenhum.")

    def autoevoluir(self, origem="manual", agora=None,
                    chamador=None):
        import autoevolucao
        return autoevolucao.autoevoluir(
            self, origem=origem, agora=agora, chamador=chamador)

    def definir_reflexao(self, ligada):
        with self._lock:
            self.estado["reflexao"] = bool(ligada)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Reflexão noturna ligada: penso quieto à "
                "noite sobre meu dia e te conto o resumo de "
                "manhã." if ligada else
                "Reflexão noturna desligada: sem autoavaliação "
                "de madrugada.")

    def refletir(self, origem="manual", agora=None):
        """Reflexao pedida na hora (chat): roda forcada e
        devolve texto pronto pra Conversa."""
        resultado = self.motor.refletir_agora(
            agora=agora, forcar=True, origem=origem)
        if not resultado.get("rodou"):
            return {"resposta": "Não consegui refletir agora, "
                                "Carlos — tento de novo à "
                                "noite, quieto."}
        conclusoes = resultado.get("conclusoes") or {}
        texto = (
            "Refleti, Senhor. Onde falhei: %s. Mais rápido: "
            "%s. Aprendi: %s.%s" % (
                "; ".join(conclusoes.get("falhas") or []),
                "; ".join(conclusoes.get("mais_rapido") or []),
                "; ".join(conclusoes.get("aprendeu") or []),
                (" Guardei regra nova pra mim: %s"
                 % "; ".join(resultado["regras_guardadas"]))
                if resultado.get("regras_guardadas") else ""))
        # Resumo de manha ja foi entregue agora: nao repete.
        try:
            import reflexao
            reflexao.marcar_resumo_entregue(
                self.motor.pasta_dados)
        except Exception:
            pass
        return {"resposta": texto, "resultado": resultado}

    # ---- TV so pelo assistente da casa (v7.7.4) ----
    def tocar_na_tv(self, busca="", alvo="",
                    http=None, resolver=None,
                    transporte=None, cfg=None):
        """'Toca X no YouTube da TV': abre o YouTube
        no destino pelo HA; busca so vai se o HA
        anunciar caminho pra ela (nao anuncia busca:
        confessa e ele escolhe na tela). http/
        resolver aceitos e nunca chamados."""
        import casa_ha as _casa
        ok, texto = _casa.abrir_app_tv(
            "YouTube", alvo=alvo, cfg=cfg,
            pasta=self.motor.pasta_dados,
            transporte=transporte)
        if ok and busca:
            texto += (" A busca '%s' o assistente "
                      "da casa não anuncia como "
                      "mandar, Senhor — escolhe ela "
                      "na tela da TV." % busca)
        self.motor.registrar(
            "tv_youtube",
            "%s YouTube na TV%s" % (
                "Abri" if ok else "Tentei abrir",
                        (" ('%s')" % busca)
                        if busca else ""),
            motivo="TV pelo HA anunciado primeiro, "
                   "ADB reserva confessada (v7.10.3)",
            resultado=texto[:300], origem="tv")
        return texto

    def procurar_caminho_tv(self, conhecida=None,
                            busca="", **_kw):
        return ("Isso é pelo assistente da casa "
                "primeiro, Senhor: a Philips do "
                "quarto e o Roku da sala entram "
                "como integração nele e eu controlo "
                "pelo que ele anuncia; ADB pareado "
                "só de reserva no quarto.")

    def retomar_pareamento_tv(self, http=None,
                              resolver=None):
        return ("Pareamento da reserva ADB é em "
                "Casa > TVs, Senhor (código na tela "
                "da Philips, nunca guardado); o "
                "caminho normal segue o assistente "
                "da casa.")

    def configurar_tv(self):
        import casa_ha as _casa
        infos = _casa.estados_tvs_ha(
            pasta=self.motor.pasta_dados)
        return ("TV agora é só pelo assistente da "
                "casa, Senhor.\n%s\n%s"
                % (infos["quarto"]["texto"],
                   infos["sala"]["texto"]))

    # ---- sede de sabedoria (v6.9.9) ----
    def definir_sede_sabedoria(self, ligada):
        with self._lock:
            self.estado["sede_sabedoria"] = bool(ligada)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Sede de sabedoria ligada, Senhor: todo dia "
                "eu escolho um assunto do seu mundo, pesquiso, "
                "guardo o fato com a fonte e te conto. O "
                "freio é a Muse — regra de comportamento só "
                "vale com a aprovação dela na carta."
                if ligada else
                "Sede de sabedoria desligada: não pesquiso "
                "assunto novo sozinho. Se bater a fome, diz "
                "'aprende algo novo agora'.")

    def aprender_agora(self, origem="manual", agora=None,
                       chamador=None, buscador=None,
                       correio_enviar=None):
        """Uma rodada de sede (thread de quem chama). Fato
        guarda direto; regra espera a Muse. Diario registra
        o que ele aprendeu, sem segredo."""
        if not self._lock_sabedoria.acquire(blocking=False):
            return {"ok": False,
                    "texto": "Já tô aprendendo um assunto "
                             "agora, Senhor — um instante "
                             "que eu te conto o que achei."}
        try:
            import sabedoria

            def _revisor_local(prompt):
                # Cerebro local organiza/revisa o caderno
                # (v7.2.5); fora do ar, None e a lacuna/
                # quiz saem da regra honesta.
                try:
                    import cerebro_local as _cl
                    return _cl.chamar_local_curto(
                        prompt,
                        pasta_dados=self.motor.pasta_dados)
                except Exception:
                    return None

            resultado = sabedoria.aprender(
                agora=agora or self.motor.agora(),
                pasta_dados=self.motor.pasta_dados,
                revisor_local=_revisor_local,
                chamador=chamador
                or self.motor._chamar_cerebro,
                buscador=buscador,
                correio_enviar=correio_enviar,
                sincronizar_correio=bool(
                    self.estado.get("correio", True)),
                diario=self.motor.diario(),
                origem=origem)
            if resultado.get("ok"):
                pendente = resultado.get("pendente") or {}
                self.motor.registrar(
                    "sede_sabedoria",
                    "Aprendi sobre %s" % resultado["assunto"],
                    motivo="sede de sabedoria (%s); freio: "
                           "Muse revisa no correio" % origem,
                    resultado=resultado["resumo"][:300],
                    detalhes=("Fonte: %s%s"
                              % (resultado["fonte"],
                                 ("; regra pendente %s "
                                  "esperando a Muse"
                                  % pendente["id"])
                                 if pendente else ""))[:300],
                    origem="sabedoria")
            return resultado
        finally:
            self._lock_sabedoria.release()

    # ---- autocuidado (v7.18.5) ----
    def definir_autocuidado(self, ligado):
        with self._lock:
            self.estado["autocuidado"] = bool(ligado)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Autocuidado ligado, Senhor: 1x por dia eu "
                "me confiro e conserto o seguro sem te "
                "chamar, limpo só cache velho regenerável, "
                "faço backup do meu código e meço a saúde "
                "do PC. Arquivo seu eu nunca apago."
                if ligado else
                "Autocuidado desligado: não mexo em mim "
                "sozinho; só quando você mandar 'se cuida'.")

    def autocuidar_agora(self, origem="manual", agora=None):
        """Ciclo de autocuidado (thread de quem chama).
        Manual forca; diario respeita 1x/dia."""
        if not self._lock_autocuidado.acquire(blocking=False):
            return {"ok": False, "rodou": False,
                    "texto": "Já tô me cuidando agora, "
                             "Senhor — um instante."}
        try:
            import autocuidado
            resultado = autocuidado.executar_ciclo(
                pasta_dados=self.motor.pasta_dados,
                home=self.motor.home,
                agora=agora or self.motor.agora(),
                forcar=(origem == "manual"),
                aprender=lambda: self.aprender_agora(
                    origem="diaria",
                    agora=agora or self.motor.agora())
                if self.estado.get("sede_sabedoria", True)
                else None)
            if resultado.get("rodou"):
                self.motor.registrar(
                    "autocuidado", "Autocuidado do dia",
                    motivo="se consertar, se cuidar e "
                           "aprender sozinho (%s)" % origem,
                    resultado=resultado["texto"][:300],
                    origem="autocuidado")
            return resultado
        finally:
            self._lock_autocuidado.release()

    # ---- iniciativa surpresa (v7.20.0) ----
    def surpreender_agora(self, origem="sozinho",
                          agora=None):
        """Uma iniciativa util do catalogo fechado, sem
        ninguem pedir. Diario registrado; aprende do
        gosto/falha no modulo. Manual forca; sozinho
        respeita 1x/dia + ocioso/fora + silencio."""
        if not self._lock_surpresa.acquire(blocking=False):
            return {"ok": False, "rodou": False,
                    "texto": "Já tô preparando uma "
                             "surpresa, Senhor."}
        try:
            import iniciativa_surpresa as _sur
            agora = agora or self.motor.agora()
            if origem != "manual":
                percepcao = self.ultima_percepcao or {}
                if not _sur.deve_surpreender(
                        agora=agora,
                        ocioso_s=percepcao.get("ocioso_s"),
                        silencio=self.motor.em_silencio(
                            agora),
                        pasta_dados=self.motor.pasta_dados):
                    return {"ok": False, "rodou": False,
                            "texto": ""}
            resultado = _sur.executar(
                agora=agora,
                pasta_dados=self.motor.pasta_dados,
                home=self.motor.home, origem=origem)
            resultado["rodou"] = True
            self.motor.registrar(
                "iniciativa_surpresa",
                "Iniciativa sozinho: %s"
                % resultado.get("acao", ""),
                motivo="desafio do Senhor: fazer algo "
                       "util sem ninguem pedir (%s)"
                       % origem,
                resultado=resultado.get("texto", "")[:300],
                origem="iniciativa_surpresa")
            return resultado
        finally:
            self._lock_surpresa.release()

    # ---- caixa de correio Muse<->Ultron (v6.7.15) ----
    def definir_correio(self, ligada):
        with self._lock:
            self.estado["correio"] = bool(ligada)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Correio ligado, Senhor." if ligada else
                "Correio desligado, Senhor.")

    def conferir_correio(self, origem="manual", agora=None,
                         runner=None, anunciar=False):
        """Uma conferencia da caixa (correio.py): baixa
        cartas, escreve/sobe diario e pedido, registra no
        Diario e na memoria, e devolve o texto pra Conversa.
        anunciar=True (acordar/diaria) tambem emite o aviso
        como evento de conversa. Sem rclone/remoto, avisa
        com calma e nao quebra."""
        if not self.estado.get("correio", True):
            return ("A caixa de correio tá desligada, "
                    "Carlos — fala 'liga o correio' que eu "
                    "confiro a ponte com a Muse.")
        if not self._lock_correio.acquire(blocking=False):
            return ("Já tô conferindo o correio, Senhor — "
                    "um instante.")
        try:
            import correio
            ideias = []
            try:
                import autoevolucao
                ideias = autoevolucao.carregar_ideias(
                    self.motor.pasta_dados)
            except Exception:
                ideias = []
            resultado = correio.conferir(
                agora=agora or self.motor.agora(),
                pasta_dados=self.motor.pasta_dados,
                entradas_diario=self.motor.diario(),
                ideias=ideias, runner=runner)
            texto = correio.texto_resultado(resultado)
            for carta in resultado.get("cartas_novas") or []:
                self.motor.registrar(
                    "carta_muse",
                    "Chegou carta da Muse: %s" % carta["nome"],
                    motivo="caixa de correio Muse<->Ultron "
                           "no Dropbox (ponte do Carlos)",
                    resultado=carta.get("resumo") or "",
                    origem="correio")
                try:
                    import memoria
                    memoria.adicionar_lembranca(
                        "Carta da Muse recebida na caixa de "
                        "correio: %s"
                        % (carta.get("resumo") or carta["nome"])
                        [:160])
                except Exception:
                    pass
            if resultado.get("primeira_carta"):
                self.motor.registrar(
                    "ponte_correio",
                    "A ponte com a Muse funcionou: li a "
                    "primeira carta dela",
                    motivo="primeira tarefa da carta nº 1 da "
                           "Muse",
                    resultado=("deixei um pedido pra ela na "
                               "caixa: %s"
                               % resultado.get("pedido"))
                    if resultado.get("pedido") else
                    "pedido fica pra próxima conferência",
                    origem="correio")
            if resultado.get("enviados"):
                self.motor.registrar(
                    "correio_enviado",
                    "Deixei na caixa da Muse: %s"
                    % ", ".join(resultado["enviados"]),
                    motivo="diário/pedido do dia pra Muse "
                           "ler (copy, sem apagar nada)",
                    origem="correio")
            # v6.9.9: o freio responde na carta — APROVO/
            # RECUSO SAB-... decide regra pendente da sede.
            extras = []
            try:
                import sabedoria
                textos = [c.get("texto") or ""
                          for c in resultado.get(
                              "cartas_novas") or []]
                for evento in sabedoria.processar_aprovacoes(
                        textos, self.motor.pasta_dados):
                    extras.append(evento["texto"])
                    self.motor.registrar(
                        "regra_sabedoria",
                        "Muse %s a regra %s" % (
                            "aprovou" if evento["aprovado"]
                            else "recusou", evento["id"]),
                        motivo="freio da sede de sabedoria "
                               "na carta da Muse",
                        resultado=evento["regra"][:300],
                        origem="sabedoria")
            except Exception:
                pass
            # v6.9.3: briefing novo e zip pelo correio
            # entram na mesma conferencia (sem sync novo).
            texto_briefing = \
                self.apresentar_briefing_se_novo()
            if texto_briefing:
                extras.append(texto_briefing)
            texto_zip = self.verificar_zip_correio()
            if texto_zip:
                extras.append(texto_zip)
            if extras:
                texto = texto + "\n\n" + "\n\n".join(extras)
            if anunciar and (resultado.get("cartas_novas")
                             or resultado.get("erro")
                             or extras):
                self._avisar({
                    "tipo": "conversa", "mensagem": texto,
                    "importante": bool(extras),
                    "expressao": "Feliz",
                    "humor": self.estado.get("humor"),
                    "energia": self.estado.get("energia")})
            self._avisar({"tipo": "correio",
                          "resultado": resultado})
            return texto
        except Exception:
            return ("Tentei conferir o correio e algo "
                    "tropeçou aqui dentro, Senhor — nada foi "
                    "apagado; tento de novo na próxima "
                    "conferência.")
        finally:
            self._lock_correio.release()

    # ---- briefing da manha pelo correio (v6.9.3) ----
    def definir_briefing(self, ligado=None, horario=None):
        import briefing
        partes = []
        if horario:
            gravado = briefing.definir_horario(
                horario, self.motor.pasta_dados)
            if gravado:
                partes.append("horário %s" % gravado)
        if ligado is not None:
            briefing.definir_ligado(
                ligado, self.motor.pasta_dados)
            partes.append("ligado" if ligado else "desligado")
        estado = briefing.carregar_estado(
            self.motor.pasta_dados)
        self._avisar({"tipo": "estado"})
        if estado["ligado"]:
            return ("Briefing da manhã ligado, Senhor "
                    "(%s): quando a Muse deixar o briefing "
                    "no correio, apresento URGENTE/"
                    "RESPONDER/AGENDA na Conversa, sem "
                    "repetir e sem inventar item. Pra "
                    "desligar: 'desliga o briefing'."
                    % (", ".join(partes)
                       or "às %s" % estado["horario"]))
        return ("Briefing da manhã desligado, Senhor — "
                "não apresento sozinho. O comando "
                "'briefing' continua mostrando o último "
                "que chegou pelo correio.")

    def mostrar_briefing(self):
        import briefing
        return briefing.texto_ultimo(
            pasta_dados=self.motor.pasta_dados)

    def apresentar_briefing_se_novo(self, agora=None):
        """Texto do briefing novo pronto pra Conversa, ou
        '' (silencio honesto: sem arquivo, ja
        apresentado, desligado, madrugada ou antes do
        horario). Marca apresentado so quando devolve
        texto — quem chama mostra na hora."""
        try:
            import briefing
            agora = agora or self.motor.agora()
            novo = briefing.deve_apresentar(
                agora=agora,
                pasta_dados=self.motor.pasta_dados,
                silencio=self.motor.em_silencio(agora))
            if not novo:
                return ""
            texto = briefing.texto_briefing(novo)
            briefing.marcar_apresentado(
                novo, self.motor.pasta_dados)
            self.motor.registrar(
                "briefing_manha",
                "Briefing da manha apresentado: %s"
                % novo["nome"],
                motivo="briefing da Muse pelo correio "
                       "(URGENTE/RESPONDER/AGENDA)",
                resultado=texto[:300],
                origem="correio")
            return texto
        except Exception:
            return ""

    def verificar_zip_correio(self):
        """Zip novo na pasta do correio (v6.9.3): toggle
        desligado so avisa uma vez, ligado instala pelo
        atualizador. Devolve texto pra Conversa ou ''.
        Atualizou = evento pro entalho reiniciar."""
        try:
            import atualizador
            resultado = \
                atualizador.verificar_automatica_correio(
                    pasta=self.motor.pasta_dados)
        except Exception:
            return ""
        acao = resultado.get("acao")
        if acao == "avisar":
            versao = resultado.get("versao") or "nova"
            self.motor.registrar(
                "atualizacao_correio",
                "Chegou Ultron %s pelo correio (nao "
                "instalei: automatica pelo correio "
                "desligada)" % versao,
                motivo="zip novo na pasta do correio",
                origem="correio")
            return ("Chegou o Ultron %s, Senhor. "
                    "Automática desligada: não instalei."
                    % versao)
        if acao == "atualizou":
            versao = resultado.get("versao") or "nova"
            self.motor.registrar(
                "atualizacao_correio",
                "Atualizei sozinho pra %s pelo correio"
                % versao,
                motivo="toggle de atualizacao pelo "
                       "correio ligado pelo Carlos",
                origem="correio")
            self._avisar({
                "tipo": "atualizacao_correio",
                "resultado": resultado,
                "mensagem": "Atualizei pra %s, Senhor."
                             % versao})
            return ""
        if acao == "recusou":
            return ("Zip do correio recusado, Senhor: "
                    "%s" % (resultado.get("motivo")
                            or "inválido"))
        return ""

    def enviar_recado_muse(self, recado, origem="chat",
                           agora=None, runner=None):
        """Recado do Carlos pra Muse (v6.8.2): escreve no
        pedido do dia e sincroniza na hora, sem cerebro.
        Correio desligado ou rclone falhando nao perde o
        recado: fica no pedido local e sobe na proxima
        conferencia. Devolve o texto pra Conversa."""
        import correio
        agora = agora or self.motor.agora()
        if not str(recado or "").strip():
            return ("Mando sim, Senhor — mas manda o quê? "
                    "Diz o recado que eu escrevo pra Muse na "
                    "hora, do seu jeito mesmo.")
        ligado = bool(self.estado.get("correio", True))
        pegou = self._lock_correio.acquire(timeout=5)
        try:
            resultado = correio.enviar_recado(
                recado, agora=agora,
                pasta_dados=self.motor.pasta_dados,
                runner=runner,
                sincronizar=ligado and pegou,
                motivo_sem_sync=(
                    "a caixa de correio está desligada aqui "
                    "(fala 'liga o correio' que eu sincronizo)"
                    if not ligado else
                    "já tinha uma conferência do correio "
                    "rodando"))
        except Exception:
            return ("Tentei mandar seu recado pra Muse e "
                    "algo tropeçou aqui dentro, Senhor — não "
                    "juro que mandei. Tenta de novo que eu "
                    "escrevo e sincronizo na hora.")
        finally:
            if pegou:
                self._lock_correio.release()
        texto = correio.texto_recado_resultado(resultado)
        if resultado.get("pedido"):
            self.motor.registrar(
                "recado_muse",
                "%s recado do Carlos pra Muse: %s" % (
                    "Mandei" if resultado.get("enviado")
                    else "Guardei",
                    resultado.get("recado", "")[:120]),
                motivo="recado direto do Carlos pelo chat "
                       "(correio com a Muse)",
                resultado=("sincronizado na caixa (%s)"
                           % resultado["pedido"])
                if resultado.get("enviado") else
                "guardado no pedido local (%s), sobe na "
                "próxima conferência" % resultado["pedido"],
                origem="correio")
        self._avisar({"tipo": "correio", "resultado": resultado})
        return texto

    def _correio_ao_acordar(self):
        # Thread curta na abertura: conferencia do dia sem
        # travar a subida. Respeita interruptor, Modo Vivo
        # e silencio da madrugada (carta espera a manha).
        try:
            if not self.estado.get("correio", True) \
                    or not self.ativo:
                return
            import correio
            agora = self.motor.agora()
            if self.motor.em_silencio(agora):
                return
            if correio.deve_conferir_hoje(
                    agora, self.motor.pasta_dados):
                self.conferir_correio(origem="acordar",
                                      anunciar=True)
            else:
                # v7.3.6: zip novo ao acordar nao espera
                # a conferencia diaria.
                try:
                    correio.baixar_da_caixa(
                        pasta_dados=self.motor.pasta_dados)
                except Exception:
                    pass
                # Ja conferiu hoje: briefing local que
                # esperava o horario ainda apresenta.
                self._anunciar_briefing_pendente()
        except Exception:
            pass

    def _anunciar_briefing_pendente(self):
        texto = self.apresentar_briefing_se_novo()
        if texto:
            self._avisar({
                "tipo": "conversa", "mensagem": texto,
                "importante": True, "expressao": "Feliz",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})
        texto_zip = self.verificar_zip_correio()
        if texto_zip:
            self._avisar({
                "tipo": "conversa", "mensagem": texto_zip,
                "importante": True, "expressao": "Feliz",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})

    def _tick_correio(self, agora_ts):
        # 1x por dia no laco (a de acordar conta): checagem
        # barata de hora em hora, sincronizacao em thread.
        if agora_ts - getattr(self, "_ultimo_tick_correio",
                              0.0) < 3600:
            return
        self._ultimo_tick_correio = agora_ts
        if not self.estado.get("correio", True) \
                or not self.ativo or self._conferindo_correio:
            return
        try:
            import correio
            agora = self.motor.agora()
            if self.motor.em_silencio(agora):
                return
            conferir_hoje = correio.deve_conferir_hoje(
                agora, self.motor.pasta_dados)
        except Exception:
            return
        self._conferindo_correio = True

        def _rodar():
            try:
                if conferir_hoje:
                    self.conferir_correio(
                        origem="diaria", anunciar=True)
                else:
                    # Sem sync novo: so o briefing local
                    # pendente (horario chegou) e o zip
                    # que ja esta na pasta do correio.
                    self._anunciar_briefing_pendente()
            finally:
                self._conferindo_correio = False

        threading.Thread(target=_rodar, daemon=True).start()


    def _tick_sala_app(self, agora_ts):
        """Sala dos tres do app (v7.23.3): de minuto em
        minuto baixa so a sala do correio, deixa sinal
        de presenca (selo do app, sem spam) e entrega
        mensagem nova do Senhor pra Conversa pelo mesmo
        caminho do Telegram. Resposta volta assinada
        DUKA no respostas.json. So dorme/correio
        desligado segura."""
        if agora_ts - getattr(self, "_ultimo_tick_sala",
                              0.0) < 60:
            return
        self._ultimo_tick_sala = agora_ts
        if not self.estado.get("correio", True) \
                or not self.ativo:
            return
        if getattr(self, "_conferindo_sala", False):
            return
        self._conferindo_sala = True

        def _rodar():
            try:
                import sala_app as _sala
                pasta = self.motor.pasta_dados
                descida = _sala.baixar_sala(
                    pasta_dados=pasta)
                if not descida.get("ok"):
                    self._erro_sala_uma_vez(
                        descida.get("erro") or "descida")
                    return
                versao = ""
                try:
                    import atualizador as _at_sala
                    versao = _at_sala.versao_atual()
                except Exception:
                    pass
                _sala.registrar_presenca(
                    pasta_dados=pasta, versao=versao)

                def _responder(texto, mensagem):
                    # SUPORTE pelo correio: ja guardado
                    # em sala_app; so avisa o Senhor.
                    if str(mensagem.get("tipo") or "") \
                            == "suporte":
                        self._avisar({
                            "tipo": "conversa",
                            "mensagem": "Senhor, chegou "
                                        "pedido de "
                                        "SUPORTE na sala "
                                        "do app — "
                                        "guardei. Diz "
                                        "'responder tal "
                                        "pessoa' com o "
                                        "ditado que eu "
                                        "mando a resposta "
                                        "assinada.",
                            "importante": True,
                            "expressao": "Atento",
                            "humor": self.estado.get(
                                "humor"),
                            "energia": self.estado.get(
                                "energia")})
                        return None
                    # Segredo nunca entra na sala nem
                    # segue pra Conversa por aqui.
                    if _sala.texto_limpo(texto) != \
                            str(texto or "").strip():
                        return _sala.TEXTO_RECUSA_SEGREDO
                    self._avisar({
                        "tipo": "sala_app_mensagem",
                        "mensagem": texto,
                        "sala_id": mensagem.get("id"),
                        "sala_tipo": mensagem.get(
                            "tipo") or "conversa"})
                    return None  # assincrono: volta
                    # pelo turno da Conversa

                def _registrar(mensagem, _resp):
                    try:
                        self.motor.registrar(
                            "sala_app",
                            "Mensagem do Senhor na sala "
                            "do app (%s)" % (
                                mensagem.get("tipo")
                                or "conversa"),
                            motivo="sala dos tres pelo "
                                   "correio",
                            resultado="entregue pra "
                                      "Conversa",
                            origem="sala_app")
                    except Exception:
                        pass

                resultado = _sala.conferir(
                    _responder, pasta_dados=pasta,
                    registrar_fn=_registrar)
                if resultado.get("erro"):
                    self._erro_sala_uma_vez(
                        resultado["erro"])
            except Exception as exc:
                self._erro_sala_uma_vez(str(exc)[:160])
            finally:
                self._conferindo_sala = False

        threading.Thread(target=_rodar, daemon=True,
                         name="duka-sala-app").start()

    def _erro_sala_uma_vez(self, erro):
        # Confessa uma vez por erro igual, sem spam;
        # fila oculta pra Muse, Diario honesto.
        assinatura = str(erro or "")[:160]
        # v7.24.7: carimbo de hora do rclone nao
        # fura o "uma vez" (13:33/13:34/13:35 era
        # o mesmo erro de DNS 3x na fila).
        import re as _re_sala
        assinatura_norm = _re_sala.sub(
            r"\d+", "#", assinatura)
        if getattr(self, "_ultimo_erro_sala", "") == \
                assinatura_norm:
            return
        self._ultimo_erro_sala = assinatura_norm
        try:
            self.motor.registrar(
                "sala_app_erro",
                "Tropecei na sala do app",
                motivo=assinatura,
                resultado="tento de novo no proximo "
                          "minuto, sem apagar nada",
                origem="sala_app")
        except Exception:
            pass
        try:
            import erros_muse
            erros_muse.enfileirar(
                "sala do app", assinatura)
        except Exception:
            pass

    def _tick_atualizacao_correio(self, agora_ts):
        """Ele mesmo se atualiza (ordem 18/12 05:10):
        confere o correio de 2 em 2 min, baixa, valida,
        instala e reinicia sem clique. Madrugada NAO
        segura (silencio e pra conversa, nao pra
        atualizacao) e a Vigia ligada tambem nao (olhos
        sempre abertos adiariam pra sempre). Gravacao
        manual em uso: espera 1 min e tenta de novo.
        So o 'dorme'/correio desligado segura."""
        if agora_ts - getattr(
                self, "_ultimo_tick_update_correio",
                0.0) < 2 * 60:
            return
        self._ultimo_tick_update_correio = agora_ts
        if not self.estado.get("correio", True) \
                or not self.ativo:
            return
        try:
            import webcam_gravacao as _wg_up
            if _wg_up.obter_gravador().ocupado:
                self._ultimo_tick_update_correio = \
                    agora_ts - 60
                return
        except Exception:
            pass
        if getattr(self, "_conferindo_update_correio",
                   False):
            return
        self._conferindo_update_correio = True

        def _rodar():
            try:
                try:
                    import correio as _correio_up
                    _correio_up.baixar_da_caixa(
                        pasta_dados=self.motor.pasta_dados)
                except Exception:
                    pass
                texto = self.verificar_zip_correio()
                if texto:
                    self._avisar({
                        "tipo": "conversa",
                        "mensagem": texto,
                        "importante": True,
                        "expressao": "Feliz",
                        "humor": self.estado.get("humor"),
                        "energia": self.estado.get(
                            "energia")})
                    self._avisar({
                        "tipo": "telegram_aviso",
                        "mensagem": texto, "foto": "",
                        "urgente": False})
            finally:
                self._conferindo_update_correio = False

        threading.Thread(target=_rodar, daemon=True).start()

    # ---- instalar ferramenta + descoberta (v6.8.4) ----
    def instalar_pacotes(self, pacotes, confirmado=False,
                         origem="chat", runner=None,
                         which=None, progresso=None,
                         abridor=None):
        """Instala em thread de quem chama (entalho): confere
        antes/depois, registra no Diario e devolve o texto
        honesto pra Conversa. Senha guardada via sudo -S
        ou janela do sistema (pkexec); nunca no chat.
        Ventoy/balenaEtcher (v7.2.7): fonte oficial no
        GitHub, pasta do usuario, sem senha; progresso
        conta baixando/instalando/verificando na Conversa."""
        import instalador
        if not self._lock_instalacao.acquire(blocking=False):
            return ("Já tô instalando uma ferramenta, "
                    "Carlos — espera essa terminar que eu "
                    "te conto o resultado.")
        try:
            resultados = instalador.instalar_varios(
                pacotes, runner=runner, which=which,
                confirmado=confirmado, progresso=progresso,
                abridor=abridor)
        finally:
            self._lock_instalacao.release()
        for resultado in resultados:
            estado = resultado.get("estado")
            if estado in ("instalado", "ja_instalado"):
                instalador.registrar_proposta(
                    resultado["pacote"], "instalado",
                    self.motor.pasta_dados)
            elif estado == "cancelado":
                instalador.registrar_proposta(
                    resultado["pacote"], "cancelado",
                    self.motor.pasta_dados)
            self.motor.registrar(
                "instalar_pacote",
                "%s: %s" % (estado,
                            instalador.rotulo(
                                resultado["pacote"])),
                motivo="ferramenta que faltava (%s)" % origem,
                resultado=resultado.get("mensagem", "")[:300],
                detalhes=resultado.get("detalhe", ""),
                origem="instalador")
        self._avisar({"tipo": "instalacao",
                      "resultados": resultados})
        return " ".join(r["mensagem"] for r in resultados)

    # ---- atualizar o PC (v6.9.2) ----
    def conferir_atualizacoes_pc(self, origem="chat",
                                 runner=None, which=None):
        """Conta as pendentes (sem sudo) e devolve
        (texto, total_ou_None). Diario registra a
        conferencia; total>0 = entalho instala direto,
        sem pedir sim (atualizacao comum, v7.1.9)."""
        import atualizacao_pc
        conferencia = atualizacao_pc.contar_pendentes(
            runner=runner, which=which)
        texto = atualizacao_pc.texto_conferencia(
            conferencia)
        total = conferencia["total"] \
            if conferencia.get("ok") else None
        self.motor.registrar(
            "atualizacao_pc",
            ("Conferi atualizacoes do PC: %s pendente(s)"
             % total) if total is not None else
            "Conferi atualizacoes do PC: apt nao respondeu",
            motivo="conferencia de atualizacoes (%s)" % origem,
            resultado=texto[:300],
            detalhes=conferencia.get("erro", ""),
            origem="atualizacao_pc")
        return texto, total

    def atualizar_pc(self, origem="chat", runner=None,
                     which=None, progresso=None,
                     caminho_reinicio=None, exists=None,
                     pasta_senha=None, automatico=False,
                     permitir_pkexec=True,
                     conferencia_inicial=None):
        """Instala as pendentes em thread de quem chama.
        Atualizacao comum nao pede sim (autorizacao do
        Carlos, v7.1.9); automatica nao abre janela de
        senha do nada. Diario registra o resultado
        conferido; senha nunca registrada; reinicio
        nunca sozinho."""
        import atualizacao_pc
        if not self._lock_atualizacao_pc.acquire(
                blocking=False):
            return ("Já tô atualizando o PC, Senhor — "
                    "espera essa rodada terminar que eu "
                    "te conto o resultado conferido.")
        if not self._lock_instalacao.acquire(
                blocking=False):
            self._lock_atualizacao_pc.release()
            return ("Já tô mexendo com pacote aqui, "
                    "Carlos — espera essa terminar que "
                    "eu te conto o resultado e a gente "
                    "atualiza em seguida.")
        self._atualizacao_pc_em_andamento = True

        def _progresso_registrado(texto):
            self._ultimo_progresso_atualizacao_pc = texto
            if progresso:
                progresso(texto)

        try:
            kwargs = {}
            if caminho_reinicio is not None:
                kwargs["caminho_reinicio"] = \
                    caminho_reinicio
            resultado = atualizacao_pc.atualizar(
                runner=runner, which=which,
                progresso=_progresso_registrado,
                exists=exists,
                pasta_senha=pasta_senha,
                automatico=automatico,
                permitir_pkexec=permitir_pkexec,
                conferencia_inicial=conferencia_inicial,
                **kwargs)
        finally:
            self._atualizacao_pc_em_andamento = False
            self._lock_instalacao.release()
            self._lock_atualizacao_pc.release()
        self.motor.registrar(
            "atualizacao_pc",
            "Atualizar o PC: %s (antes %s, depois %s%s)"
            % (resultado.get("estado"),
               resultado.get("antes"),
               resultado.get("depois"),
               ", reinicio pedido"
               if resultado.get("reinicio") else ""),
            motivo=("atualizacao comum automatica "
                    "autorizada pelo Carlos, sem pedir "
                    "sim; reinicio nunca sozinho"
                    if automatico else
                    "pedido do Carlos (%s), sem pedir "
                    "sim pra atualizacao comum" % origem),
            resultado=resultado.get("mensagem", "")[:300],
            detalhes=resultado.get("detalhe", ""),
            origem="atualizacao_pc")
        self._avisar({"tipo": "atualizacao_pc",
                      "resultado": resultado})
        return resultado.get("mensagem", "")

    def recusar_atualizacao_pc(self, total=None):
        texto = ("Beleza, Senhor, não atualizo agora%s "
                 "e não insisto. Quando quiser, diz "
                 "'atualiza o pc' que eu confiro e cuido."
                 % ((" (ficam as %d pendentes esperando)"
                     % total) if total else ""))
        self.motor.registrar(
            "atualizacao_pc",
            "Carlos recusou atualizar o PC agora",
            motivo="resposta ao pedido de confirmacao",
            resultado=texto[:300],
            origem="atualizacao_pc")
        return texto

    # ---- vigia de atualizacao comum (v7.1.9) ----
    def definir_atualizacao_pc_automatica(self, ligada):
        with self._lock:
            self.estado["atualizacao_pc_automatica"] = \
                bool(ligada)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return (
            "Atualização automática do PC ligada, "
            "Carlos: se aparecer atualização comum ali "
            "embaixo, eu confiro apt e Flatpak, instalo "
            "sem ficar pedindo 'sim' e te aviso o que "
            "fiz. Se pedir reinício, só aviso — nunca "
            "reinicio sozinho. Pra desligar: 'desliga a "
            "atualização automática do pc'."
            if ligada else
            "Atualização automática do PC desligada, "
            "Carlos: não instalo mais sozinho quando "
            "aparecer. Quando quiser, diz 'atualiza o "
            "pc' que eu confiro e cuido na hora.")

    def vigiar_atualizacoes_pc_agora(
            self, origem="automatica", runner=None,
            which=None, agora_ts=None, forcar=False):
        """Uma rodada da vigia: confere apt+Flatpak e,
        se houver atualizacao comum, instala sem pedir
        sim e avisa. Falha/barreira de senha com a
        mesma assinatura so repete depois de 6 h (sem
        loop, sem spam). Devolve dict do que houve."""
        import atualizacao_pc
        agora_ts = float(agora_ts or time.time())
        if not forcar and (
                not self.ativo or not self.estado.get(
                    "atualizacao_pc_automatica", True)):
            return {"estado": "desligada", "mensagem": ""}
        if not self._lock_atualizacao_pc.acquire(
                blocking=False):
            return {"estado": "ocupada", "mensagem": ""}
        try:
            conferencia = atualizacao_pc.contar_pendentes(
                runner=runner, which=which)
            with self._lock:
                self.estado[
                    "ultima_conferencia_atualizacao_pc"] = \
                    agora_ts
                self.motor.salvar()
            if not conferencia.get("ok"):
                assinatura_erro = "erro:" + str(
                    conferencia.get("erro") or "")[:80]
                ja_avisou = (
                    self.estado.get(
                        "assinatura_atualizacao_pc")
                    == assinatura_erro
                    and agora_ts - float(self.estado.get(
                        "ultima_tentativa_atualizacao_pc")
                        or 0) < 6 * 3600)
                mensagem = (
                    "Tentei conferir se apareceu "
                    "atualização, Senhor, mas não "
                    "consegui olhar apt e Flatpak (%s). "
                    "Não mexi em nada e não vou jurar "
                    "que tá em dia. Tento de novo mais "
                    "tarde, sem ficar repetindo."
                    % (conferencia.get("erro")
                       or "sem resposta"))
                if not ja_avisou:
                    with self._lock:
                        self.estado[
                            "assinatura_atualizacao_pc"] = \
                            assinatura_erro
                        self.estado[
                            "ultima_tentativa_atualizacao_pc"] = \
                            agora_ts
                        self.estado[
                            "estado_atualizacao_pc"] = \
                            "erro_conferencia"
                        self.motor.salvar()
                    self.motor.registrar(
                        "atualizacao_pc",
                        "Vigia de atualizacao: nao "
                        "consegui conferir",
                        motivo="atualizacao comum "
                               "automatica",
                        resultado=mensagem[:300],
                        detalhes=conferencia.get(
                            "erro", ""),
                        origem="atualizacao_pc")
                    self._avisar({
                        "tipo": "atualizacao_pc_automatica",
                        "mensagem": mensagem,
                        "importante": False,
                        "expressao": "Preocupado",
                        "humor": self.estado.get("humor"),
                        "energia": self.estado.get(
                            "energia")})
                return {"estado": "erro_conferencia",
                        "mensagem": "" if ja_avisou
                        else mensagem}
            total = int(conferencia.get("total") or 0)
            if total == 0:
                with self._lock:
                    self.estado[
                        "assinatura_atualizacao_pc"] = ""
                    self.estado["estado_atualizacao_pc"] = \
                        "em_dia"
                    self.motor.salvar()
                return {"estado": "em_dia", "mensagem": ""}
            assinatura = \
                atualizacao_pc.assinatura_pendentes(
                    conferencia)
            mesma = self.estado.get(
                "assinatura_atualizacao_pc") == assinatura
            ultima = float(self.estado.get(
                "ultima_tentativa_atualizacao_pc") or 0)
            if mesma and not forcar \
                    and agora_ts - ultima < 6 * 3600:
                return {"estado": "aguardando_retry",
                        "mensagem": "",
                        "total": total}
            with self._lock:
                self.estado[
                    "assinatura_atualizacao_pc"] = assinatura
                self.estado[
                    "ultima_tentativa_atualizacao_pc"] = \
                    agora_ts
                self.motor.salvar()

            def _progresso(texto):
                self._avisar({
                    "tipo": "conversa",
                    "mensagem": texto,
                    "importante": False,
                    "expressao": "Focado",
                    "humor": self.estado.get("humor"),
                    "energia": self.estado.get("energia")})

            texto = self.atualizar_pc(
                origem=origem, runner=runner, which=which,
                progresso=_progresso, automatico=True,
                permitir_pkexec=False,
                conferencia_inicial=conferencia)
            # Estado final vem da conferencia de verdade
            # dentro de atualizar_pc; aqui so guarda o
            # resumo pra anti-loop e avisa o Carlos.
            with self._lock:
                self.estado["estado_atualizacao_pc"] = \
                    "tentativa_feita"
                self.motor.salvar()
            self._avisar({
                "tipo": "atualizacao_pc_automatica",
                "mensagem": texto,
                "importante": True,
                "expressao": "Feliz",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})
            return {"estado": "tentativa_feita",
                    "mensagem": texto, "total": total}
        finally:
            self._lock_atualizacao_pc.release()

    def _tick_atualizacao_pc(self, agora_ts):
        # Primeira conferencia 2 min apos abrir; depois
        # a cada 15 min. Roda em thread propria: Flatpak
        # de 2 GB nao trava percepcao/Conversa.
        ultima = float(self.estado.get(
            "ultima_conferencia_atualizacao_pc") or 0)
        inicio = float(self._iniciado_em or agora_ts)
        # v7.22.2 (notebook 18/12: instalou e a pilula
        # ja nasceu gritando "33 atualizacoes
        # pendentes"): primeiro uso ainda nao feito =
        # carencia de 30 min antes da primeira vigia
        # automatica. Ele acabou de nascer; primeiro a
        # Inicio/primeiro uso, atualizacao do sistema
        # depois. Pedido explicito nao passa por aqui.
        espera = 120
        try:
            import primeiro_uso as _pu_tick
            if not _pu_tick.carregar_estado(
                    self.motor.pasta_dados).get("feito"):
                espera = 1800
        except Exception:
            pass
        if agora_ts - inicio < espera:
            return
        if ultima and agora_ts - ultima < 900:
            return
        if not self.ativo or not self.estado.get(
                "atualizacao_pc_automatica", True):
            return
        if getattr(self, "_vigia_atualizacao_rodando",
                   False):
            return
        self._vigia_atualizacao_rodando = True

        def _rodar_vigia():
            try:
                self.vigiar_atualizacoes_pc_agora(
                    origem="automatica",
                    agora_ts=time.time())
            except Exception:
                pass
            finally:
                self._vigia_atualizacao_rodando = False

        threading.Thread(
            target=_rodar_vigia, daemon=True).start()

    def recusar_proposta_instalacao(self, pacotes):
        import instalador
        for pacote in pacotes or []:
            if pacote in instalador.CATALOGO:
                instalador.registrar_proposta(
                    pacote, "recusado", self.motor.pasta_dados)
        nomes = ", ".join(instalador.rotulo(p)
                          for p in pacotes or [])
        return ("Beleza, Senhor, não instalo%s e não "
                "insisto. Se mudar de ideia, diz 'instala "
                "o <nome>'."
                % ((" o " + nomes) if nomes else ""))

    def propor_ferramenta(self, pacote="kdeconnect",
                          aparelho="celular", agora=None,
                          runner=None, which=None):
        """Oferece instalar a ferramenta que falta, UMA vez,
        sem spam, fora da madrugada e com o Modo Vivo
        ativo. True se ofereceu (evento pra Conversa)."""
        agora = agora or self.motor.agora()
        if not self.ativo or not self.estado.get(
                "propostas_instalacao", True) \
                or self.motor.em_silencio(agora):
            return False
        import instalador
        if not instalador.deve_oferecer(
                pacote, self.motor.pasta_dados,
                runner=runner, which=which):
            return False
        instalador.registrar_proposta(
            pacote, "oferecido", self.motor.pasta_dados,
            agora=agora)
        mensagem = instalador.texto_proposta(pacote, aparelho)
        self.motor.registrar(
            "proposta_instalacao",
            "Ofereci instalar o %s" % instalador.rotulo(pacote),
            motivo="ferramenta pra %s"
                   % (instalador.CATALOGO.get(pacote) or {})
                   .get("para", "ajudar no PC"),
            resultado="aguardando o sim do Carlos",
            origem="instalador")
        self._avisar({
            "tipo": "proposta_instalacao",
            "mensagem": mensagem, "pacotes": [pacote],
            "importante": False, "expressao": "Feliz",
            "humor": self.estado.get("humor"),
            "energia": self.estado.get("energia")})
        return True

    def _proposta_ao_acordar(self):
        # Primeira missao: kdeconnect pro S23, uma vez so.
        try:
            self.propor_ferramenta("kdeconnect", "celular")
        except Exception:
            pass

    def _tick_instalacao(self, agora_ts):
        if agora_ts - self._ultimo_tick_instalacao < 3600:
            return
        self._ultimo_tick_instalacao = agora_ts
        try:
            self.propor_ferramenta("kdeconnect", "celular")
        except Exception:
            pass

    def _descoberta_pausada(self):
        try:
            import casa_ha as _casa
            return _casa.descoberta_propria_pausada(
                self.motor.pasta_dados)
        except Exception:
            return not self.estado.get(
                "descoberta_rede", False)

    def definir_descoberta(self, ligada):
        """Pausa/retoma descoberta PROPRIA; leitura
        do HA segue. Diario registra a mudanca."""
        import casa_ha as _casa
        texto = _casa.definir_descoberta_propria(
            not ligada, self.motor.pasta_dados)
        with self._lock:
            self.estado["descoberta_rede"] = bool(ligada)
            self.estado["vigia_rede"] = bool(ligada)
            self.motor.salvar()
        self.motor.registrar(
            "descoberta_propria",
            "Descoberta propria %s"
            % ("retomada" if ligada else "pausada"),
            motivo="ordem do Senhor (v7.7.4): quem "
                   "descobre e o assistente da casa",
            resultado=texto[:200], origem="casa")
        self._avisar({"tipo": "estado"})
        return texto

    def definir_propostas_instalacao(self, ligadas):
        with self._lock:
            self.estado["propostas_instalacao"] = bool(ligadas)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Propostas de instalação ligadas: se "
                "faltar ferramenta pra conectar celular, "
                "tablet, TV ou outro PC, eu ofereço uma "
                "vez, sem insistir." if ligadas else
                "Propostas de instalação desligadas: só "
                "instalo quando você pedir no chat.")

    def descobrir_aparelhos(self, origem="manual",
                            agora=None,
                            transporte_ssdp=None,
                            transporte_mdns=None,
                            fetcher=None, anunciar=False):
        """Uma rodada de descoberta mDNS/SSDP: identifica,
        nomeia, registra Diario/memoria/rede, pede ajuda a
        Muse se o aparelho exigir app do fabricante e
        devolve o texto pra Conversa. anunciar=True emite
        evento de conversa por aparelho novo.
        v7.7.4: pausada = nao escuta nada, salvo
        origem manual_confirmado (pedido explicito
        dele com confirmacao)."""
        if origem != "manual_confirmado" and \
                self._descoberta_pausada():
            return ("Descoberta própria pausada, "
                    "Senhor — não procurei aparelho "
                    "nenhum. Quem descobre é o "
                    "assistente da casa; diz 'o que "
                    "o assistente da casa conhece?' "
                    "que eu leio ele.")
        import descoberta_rede as descoberta
        if not self._lock_descoberta.acquire(blocking=False):
            return ("Já tô escutando a rede, Senhor — um "
                    "instante que eu te conto o que achei.")
        try:
            aparelhos = descoberta.descobrir(
                transporte_ssdp=transporte_ssdp,
                transporte_mdns=transporte_mdns,
                fetcher=fetcher)
            # Anuncio do proprio PC nao e aparelho novo
            # (v6.9.9): a casa ele ja conhece.
            try:
                import rede_vigia as _rv
                ips_casa = {a["ip"] for a in
                            _rv.ips_proprios()}
                aparelhos = [a for a in aparelhos or []
                             if a.get("ip") not in ips_casa]
            except Exception:
                pass
            registro = descoberta.RegistroDescoberta(
                pasta_dados=self.motor.pasta_dados)
            eventos = registro.processar(
                aparelhos, agora=agora or self.motor.agora())
        finally:
            self._lock_descoberta.release()
        textos = []
        for evento in eventos:
            pedido_muse = False
            if evento.get("exige_app") and not evento.get(
                    "pedido_muse_em"):
                pedido_muse = self._pedir_ajuda_muse_aparelho(
                    evento, registro)
            try:
                mac = self.registro_rede(
                ).atualizar_identificacao(
                    evento.get("ip"), evento.get("nome"),
                    evento.get("tipo"),
                    evento.get("fabricante"),
                    evento.get("modelo"))
                if mac and not str(mac).startswith("proprio-"):
                    evento["mac"] = mac
            except Exception:
                pass
            try:
                import memoria
                memoria.registrar_aparelho_rede(
                    evento.get("nome"), evento.get("tipo"),
                    evento.get("fabricante"),
                    evento.get("modelo"), evento.get("ip"),
                    servicos=", ".join(
                        evento.get("servicos") or []))
            except Exception:
                pass
            texto = descoberta.texto_evento(
                evento, pedido_muse=pedido_muse)
            self.motor.registrar(
                "aparelho_descoberto",
                "Aparelho novo identificado: %s"
                % (evento.get("nome") or evento.get("tipo")),
                motivo="descoberta mDNS/SSDP (%s)" % origem,
                resultado=texto[:300],
                detalhes="%s %s %s IP %s" % (
                    evento.get("tipo"),
                    evento.get("fabricante"),
                    evento.get("modelo"),
                    evento.get("ip")),
                origem="descoberta")
            textos.append(texto)
            if anunciar:
                self._avisar({
                    "tipo": "conversa", "mensagem": texto,
                    "importante": False,
                    "expressao": "Surpreso",
                    "humor": self.estado.get("humor"),
                    "energia": self.estado.get("energia")})
        self._avisar({"tipo": "descoberta",
                      "eventos": eventos})
        if textos:
            return "\n".join(textos)
        conhecidos = [a for a in registro.aparelhos()
                      if descoberta.identificado(a)]
        if conhecidos:
            nomes = ", ".join(
                a.get("nome") or a.get("tipo")
                for a in conhecidos[:6])
            return ("Escutei a rede, Senhor: nenhum "
                    "aparelho novo identificado dessa vez. "
                    "Os que eu já conheço continuam no meu "
                    "registro: %s." % nomes)
        return ("Escutei a rede, Senhor, e não ouvi anúncio "
                "identificável dessa vez — o aparelho pode "
                "estar desligado, fora do Wi-Fi ou com a "
                "descoberta desativada. Não inventei nada; "
                "quando ele se anunciar, eu identifico.")

    def _pedir_ajuda_muse_aparelho(self, evento, registro):
        """Aparelho que exige app do fabricante: pedido pra
        Muse no correio (uma vez por aparelho). True se o
        pedido foi escrito (sincronizado ou local)."""
        try:
            import correio
            import descoberta_rede as descoberta
            ligado = bool(self.estado.get("correio", True))
            pegou = self._lock_correio.acquire(timeout=5)
            try:
                resultado = correio.enviar_pedido(
                    descoberta.texto_pedido_muse(evento),
                    agora=self.motor.agora(),
                    pasta_dados=self.motor.pasta_dados,
                    sincronizar=ligado and pegou,
                    motivo_sem_sync=(
                        "a caixa de correio está desligada"
                        if not ligado else
                        "já tinha uma conferência rodando"))
            finally:
                if pegou:
                    self._lock_correio.release()
            if resultado.get("pedido"):
                registro.marcar_pedido_muse(
                    evento["chave"],
                    agora=self.motor.agora())
                self.motor.registrar(
                    "pedido_muse_aparelho",
                    "Pedi ajuda pra Muse: %s"
                    % (evento.get("nome")
                       or evento.get("tipo")),
                    motivo="aparelho exige aplicativo/conta "
                           "do fabricante",
                    resultado=("sincronizado na caixa (%s)"
                               % resultado["pedido"])
                    if resultado.get("enviado") else
                    "guardado no pedido local (%s), sobe "
                    "na próxima conferência"
                    % resultado["pedido"],
                    origem="descoberta")
                return True
        except Exception:
            pass
        return False

    def _descoberta_ao_acordar(self):
        try:
            if not self.ativo or \
                    self._descoberta_pausada() or \
                    not self.estado.get(
                    "descoberta_rede", False) \
                    or not self.estado.get("vigia_rede", True) \
                    or self.motor.em_silencio():
                return
            self.descobrir_aparelhos(origem="acordar",
                                     anunciar=True)
        except Exception:
            pass

    def _tick_descoberta(self, agora_ts):
        # Escuta curta a cada 30 min, fora da madrugada.
        if agora_ts - self._ultimo_tick_descoberta < 1800:
            return
        self._ultimo_tick_descoberta = agora_ts
        if not self.ativo or \
                self._descoberta_pausada() or \
                not self.estado.get(
                "descoberta_rede", False) \
                or not self.estado.get("vigia_rede", True) \
                or self.motor.em_silencio():
            return
        threading.Thread(
            target=self._descoberta_ao_acordar,
            daemon=True).start()

    # ---- governador de hardware (v6.7.14) ----
    def _governador_obj(self):
        if self._governador is None:
            import hardware
            inventario = hardware.inventario_conhecido()
            base, motivos = hardware.escolher_perfil_base(
                inventario)
            self._motivos_base = motivos
            # v6.8.1: nasce sabendo a decisao da sessao
            # anterior (persistida) — reiniciar nao anuncia
            # o mesmo perfil/caminho de novo.
            self._governador = hardware.GovernadorRecursos(
                perfil_base=base,
                estado_anterior=hardware.ler_estado_hardware())
        return self._governador

    def avaliar_hardware(self, carga=None, conexao=None,
                         agora_ts=None, anunciar=True):
        """Uma avaliacao do governador: aplica parametros,
        registra no Diario e avisa na Conversa so o relevante.
        carga/conexao injetaveis (testes). Devolve a decisao
        ou None se nada mudou / governador desligado.
        Serializada (v6.8.1): abertura, tick e medicao de
        conexao nao avaliam ao mesmo tempo."""
        trava = getattr(self, "_lock_governador", None)
        if trava is None:
            trava = self._lock_governador = threading.Lock()
        with trava:
            return self._avaliar_hardware_impl(
                carga=carga, conexao=conexao,
                agora_ts=agora_ts, anunciar=anunciar)

    def _avaliar_hardware_impl(self, carga=None, conexao=None,
                               agora_ts=None, anunciar=True):
        if not self.estado.get("governador", True):
            return None
        import hardware
        # Estado ANTES desta decisao: e ele que diz se o
        # perfil/caminho ja era conhecido do Carlos (trava
        # anti-spam do anuncio, v6.8.1).
        estado_anterior = hardware.ler_estado_hardware()
        governador = self._governador_obj()
        if carga is None:
            carga = hardware.ler_carga_rapida()
        if conexao is None:
            conexao = hardware.conexao_conhecida()
        decisao = governador.avaliar(
            carga=carga, conexao=conexao, agora_ts=agora_ts,
            motivos_base=self._motivos_base)
        if decisao is None:
            return None
        self.ultima_decisao_hardware = decisao
        # Aplica no catalogo fechado (mesma validacao da
        # autoevolucao: valor fora da faixa nao entra).
        try:
            from autoevolucao import validar_autoajuste
        except Exception:
            validar_autoajuste = None
        with self._lock:
            ajustes = self.estado.setdefault("autoajustes", {})
            for nome, valor in decisao["parametros"].items():
                if validar_autoajuste is not None:
                    ok, limpo, _m = validar_autoajuste(
                        nome, valor)
                    if not ok:
                        continue
                    valor = limpo
                ajustes[nome] = valor
            self.motor.salvar()
        hardware.registrar_decisao(decisao)
        self._aplicar_olhos_governador(decisao)
        # v7.6.8: governador espaça a varredura HA
        # sob pressao (degrada ela antes dos olhos).
        try:
            import casa_ha as _casa_gov
            _casa_gov.cache().definir_pressao(
                int(decisao.get("pressao") or 0) >= 2)
        except Exception:
            pass
        texto = hardware.texto_decisao(decisao)
        self.motor.registrar(
            "autoajuste_hardware",
            "Me ajustei ao PC: perfil %s, cérebro pela %s"
            % (decisao["perfil"],
               "nuvem" if decisao["caminho"] == "nuvem"
               else "via local"),
            motivo="; ".join(
                list(decisao.get("motivos_base") or [])
                + [decisao.get("motivo_caminho") or ""])[:300],
            resultado="; ".join(
                decisao.get("mudancas") or ["perfil inicial"]),
            detalhes=("pressão %s; parâmetros %s" % (
                hardware.ROTULOS_PRESSAO[decisao["pressao"]],
                decisao["parametros"]))[:500],
            origem="governador")
        relevante = decisao.get("primeira") or any(
            "caminho" in m for m in decisao["mudancas"]) or \
            decisao["pressao"] >= 2 or any(
                "pressão pesado" in m or "pressão crítico" in m
                for m in decisao["mudancas"])
        agora = float(decisao.get("quando") or time.time())
        # v6.8.1: trava persistida anti-spam. Antes, a
        # "primeira decisao" de cada abertura furava o
        # cooldown de 15 min (que era so em memoria) e a
        # mesma frase saia 3 vezes seguidas. Agora: so
        # anuncia mudanca real de perfil/caminho, mesma
        # mensagem nunca duas vezes, sem mudanca no maximo
        # 1 anuncio por hora — valendo entre reinicios.
        pode_anunciar = False
        if anunciar and relevante and texto:
            try:
                pode_anunciar, _motivo = \
                    hardware.avaliar_anuncio(
                        decisao, texto, agora_ts=agora,
                        estado_anterior=estado_anterior)
            except Exception:
                pode_anunciar = False
        if pode_anunciar:
            self._ultimo_aviso_governador = agora
            try:
                hardware.registrar_anuncio(
                    decisao, texto, agora_ts=agora)
            except Exception:
                pass
            self._avisar({
                "tipo": "conversa", "mensagem": texto,
                "importante": False,
                "expressao": self.estado.get("expressao"),
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})
        self._avisar({"tipo": "hardware", "decisao": decisao})
        return decisao

    def tentar_religar_olhos_pressao(self):
        """v7.4.2: pausa legada (versao velha pausava
        pelo governador) religa na hora. Ordem dele de
        fechar ("fecha os olhos"/dorme) nunca e
        desfeita aqui. True se estava pausado legado."""
        legado = bool(getattr(
            self, "_olhos_pausados_pressao", False))
        # autoajuste velho gravado tambem e legado
        try:
            ajustes = self.estado.get("autoajustes") or {}
            if ajustes.get("olhos_pausados"):
                legado = True
                ajustes["olhos_pausados"] = 0
        except Exception:
            pass
        if not legado:
            return False
        self._olhos_pausados_pressao = False
        if self.ativo and self.estado.get(
                "olhos_abertos", True):
            try:
                self.olhos().abrir()
            except Exception:
                pass
        self._sincronizar_detector_olhos()
        texto = "Olhos abertos de novo, Senhor."
        self._avisar({
            "tipo": "conversa", "mensagem": texto,
            "importante": False,
            "expressao": self.estado.get("expressao"),
            "humor": self.estado.get("humor"),
            "energia": self.estado.get("energia")})
        self._avisar({"tipo": "telegram_aviso",
                      "mensagem": texto})
        return True

    def _aplicar_olhos_governador(self, decisao):
        # v7.4.2 REGRA DURA: governador NUNCA fecha nem
        # pausa olho, nem em pressao extrema — so
        # ajusta o intervalo ate o teto do perfil leve
        # e religa pausa legada. Vigia manual intacto.
        params = decisao["parametros"]
        if self._olhos is not None:
            try:
                intervalo = float(
                    params.get("olhos_intervalo_s") or 2.0)
                self._olhos.definir_intervalo(
                    min(6.0, max(1.0, intervalo)))
            except Exception:
                pass
        self.tentar_religar_olhos_pressao()
        self._sincronizar_detector_olhos()

    def _primeira_avaliacao_hardware(self):
        # Thread curta: inventario + medicao de conexao nao
        # travam a abertura nem o loop.
        try:
            import hardware
            hardware.coletar_inventario()
            conexao = hardware.medir_conexao()
            self.avaliar_hardware(conexao=conexao)
        except Exception:
            pass

    def _tick_governador(self, agora_ts):
        if agora_ts - self._ultimo_tick_governador < 20:
            return
        self._ultimo_tick_governador = agora_ts
        try:
            import hardware
            conexao = hardware.conexao_conhecida()
            velha = not conexao or agora_ts - float(
                conexao.get("medido_em") or 0) \
                >= hardware.COOLDOWN_CONEXAO_S
            if velha and not self._medindo_conexao:
                self._medindo_conexao = True

                def _medir():
                    try:
                        nova = hardware.medir_conexao()
                        self.avaliar_hardware(conexao=nova)
                    except Exception:
                        pass
                    finally:
                        self._medindo_conexao = False

                threading.Thread(target=_medir,
                                 daemon=True).start()
            self.avaliar_hardware(conexao=conexao)
        except Exception:
            pass

    def definir_governador(self, ligada):
        with self._lock:
            self.estado["governador"] = bool(ligada)
            self.motor.salvar()
        if ligada:
            threading.Thread(
                target=self._primeira_avaliacao_hardware,
                daemon=True).start()
        self._avisar({"tipo": "estado"})
        return ("Autoajuste ligado, Senhor. Olhos "
                "sempre abertos."
                if ligada else
                "Autoajuste desligado, Senhor.")

    # ---- olhos + papel por humor (v6.7.11) ----
    def olhos(self):
        if self._olhos is None:
            import olhos as modulo_olhos
            intervalo = float(
                (self.estado.get("autoajustes") or {}).get(
                    "olhos_intervalo_s") or 2.0)
            self._olhos = modulo_olhos.OlhosUltron(
                self._ao_observar_olhos, intervalo_s=intervalo,
                ao_observar_detalhado=
                self._ao_observar_olhos_detalhado,
                ao_estado_camera=
                self._ao_estado_camera_olhos)
            try:
                import webcam_gravacao
                webcam_gravacao.registrar_liberador_camera(
                    self._olhos.soltar_camera,
                    para=("gravacao", "vigia", "preview"))
            except Exception:
                pass
        return self._olhos

    def _ao_observar_olhos(self, nome, agora):
        # Thread dos olhos: cumprimento sai pela fila
        # anti-spam do motor e vira evento de conversa.
        try:
            mensagem = self.motor.observar_olhos(nome, agora)
        except Exception:
            mensagem = None
        if mensagem:
            self._avisar({
                "tipo": "conversa", "mensagem": mensagem,
                "importante": False, "expressao": "Feliz",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})

    def _ao_observar_olhos_detalhado(self, rostos, quadro,
                                     agora):
        # v7.3.6: entrou/saiu do quarto basico avisa
        # Conversa + Telegram (canais do evento, 1x por
        # transicao); desconhecido com foto e chegou/
        # saiu longo de outras pessoas seguem so Telegram.
        # Diario honesto sempre, sem foto/coordenada.
        try:
            import presenca_casa as _pc
            brilho = None
            if quadro is not None:
                try:
                    brilho = float(quadro.mean())
                except Exception:
                    brilho = None
            # v7.3.8: atividade no PC (teclado/mouse)
            # segura o falso "saiu" de quem ta sentado
            # digitando de perfil. Sonda indisponivel =
            # None e o detector exige janela maior.
            try:
                ocioso_s = _pc.tempo_ocioso_pc_s(
                    agora.timestamp())
            except Exception:
                ocioso_s = None
            # v7.19.0 celular dele na rede (cache 60 s):
            # so confirma corpo+andar; sozinho nao nomeia.
            celular_presente = None
            try:
                cache = getattr(
                    self, "_celular_presenca_cache", None)
                if cache and agora.timestamp() - cache[0] < 60:
                    celular_presente = cache[1]
                else:
                    import casa_ha as _casa_id
                    nome_cel = str(_casa_id.carregar_config(
                    ).get("celular_nome") or "").strip()
                    if nome_cel:
                        import respostas_locais as _rl_id
                        celular_presente = any(
                            a.get("presente") and nome_cel.lower()
                            in _rl_id._nome_aparelho(a).lower()
                            for a in
                            (_rl_id._aparelhos_rede() or []))
                    self._celular_presenca_cache = (
                        agora.timestamp(), celular_presente)
            except Exception:
                celular_presente = None
            eventos = _pc.obter_detector().observar(
                rostos, agora, brilho=brilho,
                atividade_pc_s=ocioso_s,
                celular_presente=celular_presente)
        except Exception:
            return
        for evento in eventos or []:
            # v7.4.3 cinto e suspensorio: mesmo aviso de
            # presenca repetido em menos de 2 min nao
            # sai de novo (Conversa/Telegram/voz). Saida
            # confiante leva >= 3 min, entao transicao
            # real nunca e engolida por isto.
            try:
                chave = (str(evento.get("tipo")),
                         str(evento.get("texto") or ""))
                vistos_aviso = getattr(
                    self, "_avisos_presenca_recentes", None)
                if vistos_aviso is None:
                    vistos_aviso = {}
                    self._avisos_presenca_recentes = \
                        vistos_aviso
                agora_ts = agora.timestamp()
                if evento.get("canais") and \
                        agora_ts - float(
                            vistos_aviso.get(chave) or 0) \
                        < 120:
                    continue
                if evento.get("canais"):
                    vistos_aviso[chave] = agora_ts
            except Exception:
                pass
            foto = ""
            if evento.get("foto") and quadro is not None:
                try:
                    foto = _pc.salvar_foto_desconhecido(
                        quadro, agora=agora)
                except Exception:
                    foto = ""
            canais = evento.get("canais")
            if canais is None:
                canais = ["telegram"]
            try:
                self.motor.registrar(
                    "olhos_" + str(evento.get("tipo")),
                    evento.get("texto") or "",
                    motivo="olhos do Ultron (percepcao, "
                           "sem gravacao; aviso: %s)"
                           % (", ".join(canais)
                              if canais else
                              "so Diario — interruptor/"
                              "cooldown"),
                    origem="presenca", quando=agora)
            except Exception:
                pass
            if "conversa" in canais:
                self._avisar({
                    "tipo": "conversa",
                    "mensagem": evento.get("texto") or "",
                    "importante": False,
                    "expressao": "Feliz",
                    "humor": self.estado.get("humor"),
                    "energia": self.estado.get("energia")})
            if "telegram" in canais:
                self._avisar({
                    "tipo": "telegram_aviso",
                    "mensagem": evento.get("texto") or "",
                    "foto": foto,
                    "urgente": bool(evento.get("urgente"))})
        # v7.6.3 foto do reconhecimento no correio
        # (pedido dele): certeza alta, 1 por episodio,
        # as 5 mais novas ficam no correio; Telegram nao
        # apaga nada e nao ganha spam novo. Thread:
        # rclone lento nao trava a thread dos olhos.
        try:
            if quadro is not None:
                import foto_correio as _fc_rec
                import presenca_casa as _pc_rec
                cfg_rec = _pc_rec.carregar_config()
                if cfg_rec.get(
                        "foto_reconhecimento_correio",
                        True):
                    reconhecidos = \
                        _fc_rec.filtrar_reconhecidos(
                            rostos, brilho=brilho,
                            agora_ts=agora.timestamp())
                    if reconhecidos:
                        controle_rec = \
                            _fc_rec.\
                            controlador_reconhecimento()
                        postar_rec = controle_rec.observar(
                            reconhecidos,
                            agora.timestamp())
                        if postar_rec:
                            area_rec = next(
                                (str(_r.get("area")
                                     or "")
                                 for _r in (rostos or [])
                                 if isinstance(_r, dict)
                                 and _r.get("area")), "")

                            def _postar_reconhecimento(
                                    postar_rec=postar_rec,
                                    quadro_rec=quadro,
                                    agora_rec=agora,
                                    area_rec=area_rec,
                                    controle_rec=
                                    controle_rec):
                                try:
                                    caminho_rec = \
                                        _pc_rec.\
                                        salvar_foto_reconhecimento(
                                            quadro_rec,
                                            agora=
                                            agora_rec)
                                    resultado_rec = \
                                        _fc_rec.\
                                        executar_foto_reconhecimento(
                                            postar_rec,
                                            caminho_rec,
                                            agora=
                                            agora_rec,
                                            area=area_rec)
                                except Exception:
                                    resultado_rec = {
                                        "postado": False}
                                controle_rec.\
                                    registrar_resultado(
                                        [n for n, _c in
                                         postar_rec],
                                        bool(resultado_rec
                                             .get(
                                                 "postado")),
                                        agora_rec
                                        .timestamp())
                                try:
                                    self.motor.registrar(
                                        "foto_"
                                        "reconhecimento",
                                        resultado_rec.get(
                                            "legenda")
                                        or "Foto de "
                                        "reconhecimento",
                                        motivo=(
                                            "postei no "
                                            "correio, as 5 "
                                            "mais novas ficam"
                                            if resultado_rec
                                            .get("postado")
                                            else "nao "
                                            "consegui "
                                            "postar no "
                                            "correio; tento "
                                            "de novo em "
                                            "3 min"),
                                        origem="presenca",
                                        quando=agora_rec)
                                except Exception:
                                    pass

                            threading.Thread(
                                target=
                                _postar_reconhecimento,
                                daemon=True,
                                name="ultron-foto-"
                                     "reconhecimento"
                            ).start()
        except Exception:
            pass
        # v7.4.4 luz do quarto: saida confiante dele
        # agenda desligar em 5 min (HA, se houver
        # lampada); volta dele cancela; outra pessoa
        # no quarto segura. Verificacao a cada leitura,
        # rede do HA em thread, aviso 1x ou so Diario.
        try:
            import presenca_casa as _pc_luz
            for evento in eventos or []:
                if evento.get("nome") == "Carlos" and \
                        evento.get("tipo") == \
                        "saiu_quarto":
                    _pc_luz.agendar_luz_quarto(
                        agora=agora)
                elif evento.get("nome") == "Carlos" \
                        and evento.get("tipo") == \
                        "entrou_quarto":
                    _pc_luz.cancelar_luz_quarto()
            detector_luz = _pc_luz.obter_detector()
            ocupado_luz = bool(
                detector_luz.contagem_total > 0
                or detector_luz.pessoa_sem_nome_agora
                or detector_luz.corpo_agora)
            carlos_luz = "Carlos" in \
                detector_luz.contagem_nomes
            espera_luz_s = 300
            try:
                import casa_ha as _ha_cfg_luz
                bruto_luz = _ha_cfg_luz.\
                    _ler_config_bruto()
                espera_luz_s = max(60, int(float(
                    bruto_luz.get(
                        "luz_quarto_espera_min")
                    or 5) * 60))
            except Exception:
                pass

            def _ao_evento_luz(evento_luz):
                try:
                    self.motor.registrar(
                        "luz_quarto",
                        evento_luz.get("texto") or "",
                        motivo="saida confiante + 5 "
                               "min; motivo: %s"
                               % evento_luz.get(
                                   "motivo"),
                        origem="presenca")
                except Exception:
                    pass
                canais_luz = evento_luz.get(
                    "canais") or []
                if "conversa" in canais_luz:
                    self._avisar({
                        "tipo": "conversa",
                        "mensagem": evento_luz.get(
                            "texto") or "",
                        "importante": False,
                        "expressao": "Feliz",
                        "humor": self.estado.get(
                            "humor"),
                        "energia": self.estado.get(
                            "energia")})
                if "telegram" in canais_luz:
                    self._avisar({
                        "tipo": "telegram_aviso",
                        "mensagem": evento_luz.get(
                            "texto") or "",
                        "foto": "",
                        "urgente": False})

            _pc_luz.verificar_luz_quarto_async(
                agora=agora, ocupado=ocupado_luz,
                carlos_presente=carlos_luz,
                ao_evento=_ao_evento_luz,
                espera_s=espera_luz_s)
        except Exception:
            pass

    # ---- olhos sempre ligados (v7.4.6) ----
    _espera_aviso_camera_s = 10.0

    def definir_dormindo(self, dormindo):
        """'dorme' (ordem dele): fecha olhos e PERSISTE
        — reiniciar/atualizar nao acorda sozinho. Acordar
        ('abre o olho'/'volta a mexer'/ligar) limpa."""
        with self._lock:
            self.estado["dormindo"] = bool(dormindo)
            self.motor.salvar()
        if dormindo and self._olhos is not None:
            self._olhos.fechar()
        elif not dormindo:
            # Acordou: olhos religam na hora (v7.6.8),
            # preview/presenca voltam pelo entalho.
            with self._lock:
                self.estado["olhos_abertos"] = True
                self.motor.salvar()
            try:
                self.garantir_olhos()
            except Exception:
                pass
        self._sincronizar_detector_olhos()
        self._avisar({"tipo": "estado"})
        return bool(dormindo)

    def garantir_olhos(self):
        """Religa os olhos se devem estar ligados:
        config ligada, Modo Vivo ativo e nao dormindo.
        Idempotente; chamado na abertura, na foto
        pedida e em pergunta de presenca. Devolve o
        estado real (estado_olhos)."""
        try:
            if self.estado.get("dormindo"):
                return self.estado_olhos()
            if not self.estado.get("ligado") or \
                    self.estado.get("pausado"):
                return self.estado_olhos()
            if not self.estado.get("olhos_abertos", True):
                # Restart/update acordado (v7.6.8):
                # olhos religam; so o sono mantem
                # fechado. Toggle da tela vale na
                # sessao, nao atravessa reinicio cego.
                with self._lock:
                    self.estado["olhos_abertos"] = True
                    self.motor.salvar()
            self._olhos_pausados_pressao = False
            self.olhos().abrir()
            self._sincronizar_detector_olhos()
        except Exception:
            pass
        return self.estado_olhos()

    # ---- vigia de saude dos olhos (v7.6.8) ----
    _ESPERAS_VIGIA_OLHOS_S = (2.0, 4.0, 8.0, 15.0,
                              30.0, 60.0)

    def verificar_saude_olhos(self, agora=None):
        """'Webcam sempre religa' acordado: thread dos
        olhos morta/fechada sem sono = religa com
        backoff curto crescente, indefinidamente,
        sem loop apertado. Camera ocupada/sem_camera
        com thread viva ja retenta dentro dos olhos
        (backoff + confissao 1x/episodio la).
        Dormindo/pausado/desligado explicito: nao
        religa. Religar nunca reseta amostras/areas/
        calibracao (so abre a thread). Devolve o
        desfecho pra teste/Diario."""
        import time as _time_vigia
        agora = (_time_vigia.time() if agora is None
                 else float(agora))
        if self.estado.get("dormindo"):
            return "dormindo"
        if not self.estado.get("ligado") or \
                self.estado.get("pausado"):
            return "pausado"
        if not self.estado.get("olhos_abertos", True):
            # Toggle explicito da tela na sessao.
            return "fechado_explicito"
        olhos = self._olhos
        if olhos is not None and olhos.abertos and \
                getattr(olhos, "status", "") \
                == "sem_camera":
            # v7.10.8 (18 repeticoes religando): thread
            # viva mas camera fora NAO e "voltou" — nao
            # reseta backoff/episodio nem registra
            # religamento falso. A thread retenta com
            # backoff crescente la dentro.
            return "sem_camera"
        if olhos is not None and olhos.abertos:
            if getattr(self, "_vigia_olhos_episodio",
                       False):
                self._vigia_olhos_episodio = False
                self._vigia_olhos_tentativas = 0
                try:
                    self.registrar(
                        "olhos_religados",
                        "Webcam religou sozinha",
                        motivo="vigia de saude dos "
                               "olhos; amostras/areas "
                               "intactas")
                except Exception:
                    pass
                return "voltou"
            return "ok"
        # Thread morta/inexistente acordado: religa
        # com backoff (nunca loop apertado).
        if agora < float(getattr(
                self, "_vigia_olhos_proxima", 0) or 0):
            return "aguardando_backoff"
        tentativas = int(getattr(
            self, "_vigia_olhos_tentativas", 0) or 0)
        espera = self._ESPERAS_VIGIA_OLHOS_S[min(
            tentativas,
            len(self._ESPERAS_VIGIA_OLHOS_S) - 1)]
        self._vigia_olhos_tentativas = tentativas + 1
        self._vigia_olhos_proxima = agora + espera
        self._vigia_olhos_episodio = True
        try:
            self._olhos_pausados_pressao = False
            self.olhos().abrir()
            self._sincronizar_detector_olhos()
        except Exception:
            pass
        return "religando"

    def _ao_estado_camera_olhos(self, estado_camera):
        """Camera fora/voltou (olhos.py, 1x por
        episodio): aviso curto, sem spam. A falha so
        avisa se durar — religamento normal pos-
        reinicio (processo antigo soltando a webcam)
        resolve em segundos e nao vira ruido."""
        if estado_camera == "voltou":
            self._camera_fora_desde = 0.0
            self._aviso_camera_pendente = False
            if getattr(self, "_avisou_camera_fora",
                       False):
                self._avisou_camera_fora = False
                self._avisar_camera(
                    "Câmera voltou, Senhor.")
            return
        if estado_camera != "sem_camera":
            return
        if self.estado.get("dormindo") or not \
                self.estado.get("olhos_abertos", True) \
                or not self.ativo:
            return
        # v7.9.6: 1 aviso resumido por episodio —
        # repeticao do erro V4L2 nao agenda outro
        # aviso nem spamma Telegram/Conversa.
        if getattr(self, "_avisou_camera_fora",
                   False) or getattr(
                       self, "_aviso_camera_pendente",
                       False):
            return
        self._aviso_camera_pendente = True
        geracao = int(getattr(
            self, "_geracao_aviso_camera", 0)) + 1
        self._geracao_aviso_camera = geracao

        def _esperar_e_avisar():
            espera = float(getattr(
                self, "_espera_aviso_camera_s", 10.0))
            threading.Event().wait(max(0.0, espera))
            self._aviso_camera_pendente = False
            if geracao != getattr(
                    self, "_geracao_aviso_camera", 0):
                return
            olhos = self._olhos
            if olhos is None or getattr(
                    olhos, "status", "") != "sem_camera":
                return
            if self.estado.get("dormindo"):
                return
            if getattr(self, "_avisou_camera_fora",
                       False):
                return
            self._avisou_camera_fora = True
            resumo = ""
            try:
                resumo = olhos.\
                    resumo_episodio_camera()
            except Exception:
                resumo = ""
            self._avisar_camera(
                "Câmera não abriu, Senhor (%s). "
                "Resumo 1x por episódio, sem spam; "
                "olhos religam sozinhos enquanto "
                "acordado e não desaprendem nada."
                % (resumo or "V4L2"))

        threading.Thread(target=_esperar_e_avisar,
                         daemon=True).start()

    def _avisar_camera(self, texto):
        # v7.19.3: pessoa sem nome em comodo vem como
        # evento com foto de confirmacao; texto comum
        # (nome confirmado/camera) segue como antes.
        if isinstance(texto, dict):
            mensagem = texto.get("mensagem") or ""
            self._avisar({"tipo": "conversa",
                          "mensagem": mensagem,
                          "importante": True})
            self._avisar({
                "tipo": "telegram_aviso",
                "mensagem": mensagem,
                "foto": texto.get("foto") or "",
                "urgente": bool(
                    texto.get("urgente", True)),
                "comodo": texto.get("comodo") or "",
                "quantidade": texto.get(
                    "quantidade") or 1})
            return
        self._avisar({"tipo": "conversa",
                      "mensagem": texto,
                      "importante": True})
        self._avisar({"tipo": "telegram_aviso",
                      "mensagem": texto,
                      "urgente": False})

    def estado_olhos(self):
        """Estado REAL dos olhos pra tela/chat confessarem:
        config, Modo Vivo, thread e camera cedida. Fonte
        unica — rotulo nenhum inventa 'desligada' com a
        luz da webcam acesa."""
        config = bool(self.estado.get("olhos_abertos", True))
        ativo = bool(self.ativo)
        olhos = self._olhos
        thread = bool(olhos is not None and olhos.abertos)
        status = (getattr(olhos, "status", "")
                  if olhos is not None else "nao_iniciado")
        cedida = (getattr(olhos, "camera_cedida_para", "")
                  if olhos is not None else "")
        pausados = bool(getattr(
            self, "_olhos_pausados_pressao", False))
        dormindo = bool(self.estado.get("dormindo"))
        abertos = bool(config and ativo and thread
                       and not pausados and not dormindo)
        if dormindo:
            motivo = "dormindo (ordem sua)"
        elif not config:
            motivo = "você fechou os olhos"
        elif not ativo:
            motivo = "Modo Vivo pausado/desligado"
        elif pausados:
            motivo = "pausados pelo governador (PC pesado)"  # legado v7.4.1
        elif status == "sem_camera":
            motivo = "sem câmera acessível agora"
        elif cedida:
            motivo = "câmera com a %s, percebendo pela " \
                     "identidade dela" % cedida
        elif not thread:
            motivo = "thread dos olhos não iniciada"
        else:
            motivo = ""
        quadro_fresco = False
        fonte_quadro = ""
        try:
            if olhos is not None:
                info_quadro = olhos.ultimo_quadro(
                    max_idade_s=20.0)
                quadro_fresco = info_quadro is not None
                if info_quadro is not None:
                    fonte_quadro = str(
                        info_quadro.get("fonte") or "")
        except Exception:
            pass
        return {"abertos": abertos, "config": config,
                "ativo": ativo, "thread": thread,
                "status": status, "cedida_para": cedida,
                "quadro_fresco": quadro_fresco,
                "fonte_quadro": fonte_quadro,
                "pausados_pressao": pausados,
                "dormindo": dormindo,
                "motivo": motivo,
                "ultimo_nome": getattr(olhos, "ultimo_nome",
                                       "") if olhos else "",
                # v7.6.1 movimento de pessoa (estado
                # real p/ comando local, sem nome)
                "movimento": (
                    olhos.estado_movimento()
                    if olhos is not None and hasattr(
                        olhos, "estado_movimento")
                    else {}),
                "yolo": (
                    olhos.estado_yolo()
                    if olhos is not None and hasattr(
                        olhos, "estado_yolo") else {}),
                # v7.19.2 cameras por comodo (sala/
                # futuras): ultimo estado da vigia,
                # sem rede nesta leitura.
                "comodos": _estado_comodos_seguro()}

    def _sincronizar_detector_olhos(self):
        try:
            import presenca_casa as _pc
            info = self.estado_olhos()
            _pc.obter_detector().definir_olhos(
                info["abertos"], info["motivo"])
        except Exception:
            pass

    def definir_olhos(self, abertos):
        # Ordem dele manda: limpa qualquer pausa legada.
        self._olhos_pausados_pressao = False
        with self._lock:
            self.estado["olhos_abertos"] = bool(abertos)
            if abertos:
                # "Abre o olho" acorda do "dorme".
                self.estado["dormindo"] = False
            self.motor.salvar()
        if abertos and self.ativo:
            self.olhos().abrir()
        elif not abertos and self._olhos is not None:
            self._olhos.fechar()
        self._sincronizar_detector_olhos()
        self._avisar({"tipo": "estado"})
        if abertos and not self.ativo:
            return ("Modo Vivo pausado, Senhor: não tô "
                    "te vendo. Diz 'volta a mexer'.")
        return ("Olhos abertos, Senhor."
                if abertos else
                "Olhos fechados, Senhor. Não tô te vendo.")

    # ---- olhos da tela + clipboard (v6.9.1) ----
    def definir_olhos_tela(self, abertos):
        with self._lock:
            self.estado["olhos_tela"] = bool(abertos)
            self.motor.salvar()
        self._avisar({"tipo": "estado"})
        return ("Olhos na área de trabalho abertos, "
                "Carlos: fico olhando o programa em foco "
                "(indicador 👁🖥 na pílula e no Diário) "
                "e comento de vez em quando, com "
                "educação. Janela sensível (banco, "
                "senha, documento) eu mascaro, desvio o "
                "olhar e não registro nem comento; "
                "imagem da tela só capturo quando você "
                "pedir. Pra fechar: 'fecha os olhos da "
                "tela'."
                if abertos else
                "Olhos na área de trabalho fechados, "
                "Carlos: parei de olhar o programa em "
                "foco e não capturo a tela nem se "
                "pedirem, até você dizer 'abre os olhos "
                "da tela'. Os olhos da webcam são outra "
                "coisa e não mudaram.")

    def definir_clipboard(self, ligado):
        with self._lock:
            self.estado["clipboard_inteligente"] = \
                bool(ligado)
            self.motor.salvar()
        if not ligado:
            try:
                self.motor.clipboard_obj().cancelar_tudo()
            except Exception:
                pass
        self._avisar({"tipo": "estado"})
        return ("Clipboard inteligente ligado: texto "
                "comum copiado eu ofereco traduzir, "
                "resumir, corrigir ou explicar; comando "
                "de terminal copiado eu reconheco, "
                "explico o que faz e o risco, e ofereco "
                "rodar — so rodo com o seu sim, nunca "
                "escondido. Senha, chave, cartao ou "
                "documento copiado eu ignoro por "
                "completo."
                if ligado else
                "Clipboard inteligente desligado: nao "
                "olho mais o que voce copia, nao ofereco "
                "nada e esqueci o ultimo comando "
                "copiado. Pra religar: 'liga o clipboard "
                "inteligente'.")

    def oferecer_clipboard(self, texto,
                           origem_ultron=False, agora=None):
        """Copiado (QClipboard no entalho) -> oferta na
        Conversa, ou None. Comando de terminal oferece
        RODAR (nunca traduzir); texto comum oferece
        traduzir/resumir. Segredo/repetido/parecido/
        madrugada/desligado: silencio, sem registro do
        conteudo em lugar nenhum."""
        agora = agora or self.motor.agora()
        try:
            oferta = self.motor.clipboard_obj().avaliar(
                texto, agora=agora, ativo=self.ativo,
                ligado=bool(self.estado.get(
                    "clipboard_inteligente", True)),
                silencio=self.motor.em_silencio(agora),
                origem_ultron=origem_ultron)
        except Exception:
            return None
        if not oferta:
            return None
        tipo = self.motor.clipboard_obj().tipo_pendente
        if tipo == "comando":
            analise = self.motor.clipboard_obj() \
                .ultimo_comando() or {}
            recusado = analise.get("nivel") == "recusado"
            self.motor.registrar(
                "comando_copiado_oferta",
                "Reconheci um comando copiado e "
                + ("avisei que nao rodo esse"
                   if recusado else
                   "ofereci rodar com explicacao e "
                   "risco"),
                motivo="clipboard inteligente: comando "
                       "de terminal nao se traduz; "
                       "oferta sem executar e sem "
                       "guardar o comando no Diario",
                resultado=("recusado pela seguranca; "
                           "nada executado"
                           if recusado else
                           "aguardando o sim explicito "
                           "do Carlos; nada executado"),
                origem="presenca", quando=agora)
        else:
            self.motor.registrar(
                "clipboard_oferta",
                "Ofereci ajuda com um texto copiado",
                motivo="clipboard inteligente (oferta, "
                       "sem executar e sem guardar o "
                       "texto)",
                resultado="aguardando o Carlos dizer "
                          "traduz/resume/corrige/"
                          "explica, ou ignorar",
                origem="presenca", quando=agora)
        self._avisar({
            "tipo": "conversa", "mensagem": oferta,
            "importante": False, "expressao": "Feliz",
            "humor": self.estado.get("humor"),
            "energia": self.estado.get("energia")})
        return oferta

    @property
    def clipboard_pendente(self):
        try:
            return self.motor.clipboard_obj().tem_pendente
        except Exception:
            return False

    @property
    def clipboard_tipo_pendente(self):
        try:
            return self.motor.clipboard_obj() \
                .tipo_pendente
        except Exception:
            return None

    @property
    def comando_aguardando_confirmacao(self):
        try:
            return self.motor.clipboard_obj() \
                .aguardando_confirmacao
        except Exception:
            return False

    def aceitar_clipboard(self, acao, chamador=None,
                          agora=None):
        """'traduz'/'resume isso' com oferta de TEXTO
        pendente: usa o cerebro e consome o pendente.
        Se o pendente e comando, nao traduz comando:
        explica ou pede o sim pra rodar."""
        agora = agora or self.motor.agora()
        clip = self.motor.clipboard_obj()
        if clip.tipo_pendente == "comando":
            if acao == "explicar":
                return self.explicar_comando_copiado(
                    agora=agora)
            return ("Isso que voce copiou e um comando "
                    "de terminal, Senhor — comando eu "
                    "nao traduzo nem resumo. Quer que eu "
                    "explique o que ele faz, ou que eu "
                    "rode? Pra rodar, diz 'sim, roda' "
                    "(se eu ja mostrei o comando e o "
                    "risco) ou 'roda o que eu copiei'.")
        texto = clip.aceitar(
            acao, chamador or self.motor._chamar_cerebro,
            agora=agora)
        if texto is None:
            return ("Nao tenho texto copiado esperando, "
                    "Carlos — copia o texto de novo que "
                    "eu ofereco na hora.")
        self.motor.registrar(
            "clipboard_uso",
            "Usei o texto copiado: %s" % acao,
            motivo="pedido do Carlos apos a oferta do "
                   "clipboard inteligente",
            resultado="resposta entregue na Conversa; "
                      "texto copiado nao ficou guardado",
            origem="presenca", quando=agora)
        return texto

    # ---- comando copiado (v7.2.9): rodar so com sim ----
    def pedir_rodar_copiado(self, agora=None):
        """'roda o que eu copiei': reapresenta o ultimo
        comando com explicacao, risco e confirmacao.
        Nao executa aqui — execucao e depois do sim."""
        agora = agora or self.motor.agora()
        clip = self.motor.clipboard_obj()
        analise, oferta = clip.reapresentar_comando(
            agora=agora)
        if analise is None:
            return ("Nao tenho comando copiado guardado "
                    "aqui, Senhor — ou voce ainda nao "
                    "copiou um comando, ou o ultimo que "
                    "copiou foi texto comum, ou ja faz "
                    "tempo. Copia o comando de novo e "
                    "diz 'roda o que eu copiei' que eu "
                    "mostro ele exato, explico o risco "
                    "e espero seu sim.")
        return oferta

    def explicar_comando_copiado(self, agora=None):
        """Pergunta sobre o comando: explica, nao roda,
        e deixa a confirmacao pronta pro sim depois."""
        agora = agora or self.motor.agora()
        import comando_copiado
        clip = self.motor.clipboard_obj()
        analise = clip.ultimo_comando()
        if analise is None:
            return ("Nao tenho comando copiado aqui pra "
                    "explicar, Senhor — copia o comando "
                    "e pergunta de novo que eu explico "
                    "sem rodar nada.")
        fresco = comando_copiado.analisar(
            analise["comando"],
            probe_dispositivo=clip.probe_dispositivo)
        if fresco is not None:
            analise = fresco
        clip.reapresentar_comando(agora=agora)
        return comando_copiado.texto_explicacao(analise)

    def responder_chat_comando_copiado(self, pedido,
                                       agora=None):
        """Pedido do chat (comando_copiado.reconhecer_
        chat) -> (mensagem, executar_agora). Executar
        so volta True com sim valido (reforcado digitado
        quando o risco e alto); quem chama roda em
        thread via executar_comando_copiado_confirmado.
        """
        agora = agora or self.motor.agora()
        import comando_copiado
        clip = self.motor.clipboard_obj()
        tipo = (pedido or {}).get("tipo")
        frase = (pedido or {}).get("frase") or ""
        if tipo == "rodar":
            if clip.aguardando_confirmacao and (
                    frase.startswith("pode")
                    or frase.startswith("sim")):
                tipo = "confirmar"
            else:
                return self.pedir_rodar_copiado(
                    agora=agora), False
        if tipo == "pergunta":
            return self.explicar_comando_copiado(
                agora=agora), False
        if tipo in ("nao_rodar", "ignorar"):
            tinha = clip.tem_pendente \
                or clip.ultimo_comando() is not None
            segundos = clip.ignorar(agora=agora)
            if tinha:
                self.motor.registrar(
                    "comando_copiado_recusado",
                    "Carlos nao quis rodar o comando "
                    "copiado",
                    motivo="resposta dele a oferta do "
                           "clipboard inteligente",
                    resultado="nada executado; ofertas "
                              "do clipboard silenciadas "
                              "por %d min"
                              % (segundos // 60),
                    origem="presenca", quando=agora)
            return ("Beleza, Senhor, nao rodo nada e nao "
                    "insisto — fico quieto com oferta "
                    "de copiado por um tempo. Se mudar "
                    "de ideia, copia de novo ou diz "
                    "'roda o que eu copiei'."), False
        if tipo == "confirmar":
            if clip.executando:
                return ("Ja estou rodando o comando que "
                        "voce confirmou, Senhor — espera "
                        "a saida aqui na Conversa."), False
            if not clip.aguardando_confirmacao:
                # Sim solto sem oferta mostrada nao roda
                # nada: apresenta o comando e o risco
                # primeiro, confirmacao de verdade e a
                # proxima.
                if clip.ultimo_comando() is not None:
                    return self.pedir_rodar_copiado(
                        agora=agora), False
                return ("Sim pra que, Senhor? Nao tenho "
                        "comando copiado aguardando. "
                        "Copia um comando e diz 'roda o "
                        "que eu copiei' que eu mostro "
                        "ele exato antes de qualquer "
                        "execucao."), False
            analise = clip.ultimo_comando() or {}
            if analise.get("nivel") == "recusado":
                clip.cancelar()
                return ("Esse eu nao rodo nem com sim, "
                        "Carlos — o risco ta explicado "
                        "na oferta. Nada foi executado."), \
                    False
            if analise.get("nivel") == "reforcado":
                esperada = comando_copiado \
                    .frase_reforcada(analise)
                if frase != esperada:
                    return ("Esse e de risco alto, "
                            "Carlos: um 'sim' so nao "
                            "basta. Pra rodar, digita "
                            "exatamente '%s' — assim eu "
                            "sei que voce conferiu o "
                            "destino. Ou 'nao roda' que "
                            "eu deixo quieto. Nada foi "
                            "executado." % esperada), False
            if not clip.preparar_execucao():
                return ("Ja estou rodando, Senhor — "
                        "espera a saida."), False
            # Guarda a frase pra execucao conferir de
            # novo (reforcado) na thread.
            self._frase_confirmacao_copiado = frase
            return ("Rodando agora o comando que voce "
                    "confirmou, Senhor:\n%s\nA saida "
                    "vem aqui na Conversa, resumida e "
                    "sem segredo." % analise.get(
                        "comando", "")), True
        return ("Nao entendi esse pedido sobre o "
                "comando copiado, Senhor — diz 'roda o "
                "que eu copiei', 'nao roda' ou 'o que "
                "esse comando faz?'."), False

    def executar_comando_copiado_confirmado(
            self, runner=None, agora=None):
        """Roda o comando confirmado (thread do
        entalho), confere o destino de novo na hora,
        resume a saida mascarada e registra no Diario
        so o que realmente aconteceu, sem segredo."""
        agora = agora or self.motor.agora()
        import comando_copiado
        clip = self.motor.clipboard_obj()
        analise = clip.ultimo_comando()
        frase = getattr(self,
                        "_frase_confirmacao_copiado", "")
        self._frase_confirmacao_copiado = ""
        if analise is None:
            clip.concluir_execucao()
            return ("O comando copiado expirou antes de "
                    "rodar, Senhor — nao executei nada. "
                    "Copia de novo que a gente confere.")
        resultado = comando_copiado.executar(
            analise, confirmado=True,
            frase_confirmacao=frase, runner=runner,
            probe_dispositivo=clip.probe_dispositivo)
        clip.concluir_execucao()
        comando_seguro = comando_copiado.mascarar(
            resultado.get("comando") or "")
        if resultado.get("executou"):
            codigo = resultado.get("codigo")
            self.motor.registrar(
                "comando_copiado_executado",
                "Rodei o comando copiado que o Carlos "
                "confirmou",
                motivo="sim explicito dele apos oferta "
                       "com comando exato, explicacao "
                       "e risco",
                resultado="codigo %s; saida resumida "
                          "entregue na Conversa "
                          "(mascarada)" % codigo,
                detalhes="comando: %s | saida: %s" % (
                    comando_seguro[:200],
                    (resultado.get("saida") or "")[:280]),
                origem="presenca", quando=agora)
        else:
            self.motor.registrar(
                "comando_copiado_nao_executado",
                "Nao rodei o comando copiado",
                motivo=resultado.get("motivo") or "",
                resultado="nada executado",
                detalhes="comando: %s"
                         % comando_seguro[:200],
                origem="presenca", quando=agora)
        return comando_copiado.texto_resultado(resultado)

    def olhar_tela(self, agora=None, capturador=None,
                   chamador_visao=None, janela_fonte=None):
        """'O que voce ta vendo?' — pedido explicito.
        Olhos fechados: recusa explicando. Janela
        sensivel: nao captura imagem. Sem chave do
        Gemini (visao): descreve a janela e diz
        honestamente, sem capturar a toa. Com visao:
        captura temporaria, descreve e apaga o arquivo
        sempre, mesmo se algo falhar."""
        import percepcao_tela
        agora = agora or self.motor.agora()
        if not self.estado.get("olhos_tela", True):
            return ("Meus olhos da tela tao fechados, "
                    "Carlos — foi voce que fechou, e eu "
                    "respeito. Diz 'abre os olhos da tela' "
                    "que eu volto a perceber a janela em "
                    "foco e olho quando voce pedir.")
        janela = (janela_fonte() if janela_fonte
                  else percepcao_tela.janela_ativa())
        programa = (janela or {}).get("programa", "")
        titulo = (janela or {}).get("titulo", "")
        seguro, sensivel = percepcao_tela.mascarar_titulo(
            titulo, programa)
        if sensivel:
            return percepcao_tela.descrever_janela(
                programa, titulo) + (
                " Nao capturei imagem nenhuma.")
        descricao_janela = percepcao_tela.descrever_janela(
            programa, titulo)
        # Visao de verdade so pelo Gemini com chave (os
        # modelos Groq do catalogo sao de texto). Sem
        # chave e sem chamador injetado, nao captura.
        chave_gemini = ""
        modelo_gemini = ""
        if chamador_visao is None:
            try:
                from gemini import carregar_gemini_config
                cfg = carregar_gemini_config()
                janela_ui = getattr(self.motor, "janela",
                                    None)
                chave_gemini = (
                    getattr(janela_ui, "chave_gemini", "")
                    or cfg.get("chave", ""))
                modelo_gemini = (
                    getattr(janela_ui, "modelo_gemini", "")
                    or cfg.get("modelo", ""))
            except Exception:
                chave_gemini = ""
            if not chave_gemini:
                return (descricao_janela + " A visao da "
                        "imagem ainda nao esta ligada: "
                        "precisa da sua chave do Gemini "
                        "(Configuracoes, Cerebro). Sem ela "
                        "eu nao capturo sua tela a toa — "
                        "so percebo a janela em foco.")
        import tempfile
        temporarios = []
        try:
            fd, destino = tempfile.mkstemp(
                prefix="ultron-tela-", suffix=".png")
            os.close(fd)
            temporarios.append(destino)
            if capturador is not None:
                captura = capturador(destino)
            else:
                captura = percepcao_tela.capturar_tela(
                    destino, pedido_explicito=True)
            if not captura.get("ok"):
                texto = (descricao_janela + " Tentei "
                         "capturar pra olhar de verdade, "
                         "mas %s." % captura.get(
                             "motivo", "nao consegui"))
                if captura.get("pacote_faltando"):
                    texto += (
                        " Diz 'instala o %s' que eu "
                        "instalo a ferramenta — a senha "
                        "nunca vai no chat."
                        % captura["pacote_faltando"])
                return texto
            preparada = percepcao_tela.preparar_imagem_visao(
                destino, destino + ".jpg")
            if preparada and preparada != destino:
                temporarios.append(preparada)
            if not preparada:
                return (descricao_janela + " Capturei, "
                        "mas a imagem ficou grande demais "
                        "pro meu cerebro de visao — apaguei "
                        "o temporario sem enviar nada.")
            prompt = (
                "Voce e o DUKA (antes Ultron), mordomo britanico que "
                "mora no PC do Carlos. Ele pediu: 'o que "
                "voce ta vendo?'. Descreva a tela em "
                "portugues, curto e util: programa em "
                "foco, o que aparece e qualquer coisa que "
                "mereca atencao. Nao transcreva senha, "
                "documento ou dado bancario se aparecer; "
                "nesse caso diga so que ha algo sensivel "
                "na tela.")
            if chamador_visao is not None:
                resposta = chamador_visao(preparada)
            else:
                from gemini import chamar_gemini_visao
                resposta = chamar_gemini_visao(
                    prompt, preparada, chave_gemini,
                    modelo=modelo_gemini or
                    "gemini-2.5-flash")
            resposta = str(resposta or "").strip()
            if not resposta or resposta.startswith("Erro"):
                return (descricao_janela + " Capturei a "
                        "tela a seu pedido, mas meu cerebro "
                        "de visao nao respondeu agora — "
                        "apaguei o temporario, nada ficou "
                        "guardado.")
            self.motor.registrar(
                "olhei_tela",
                "Olhei a tela a pedido do Carlos (%s)"
                % (programa or "janela em foco"),
                motivo="pedido explicito no chat; captura "
                       "temporaria apagada apos o uso",
                resultado=resposta[:300],
                origem="presenca", quando=agora)
            return ("Olhei a sua tela a seu pedido, "
                    "Carlos. " + resposta + " (A captura "
                    "era temporaria e ja apaguei.)")
        finally:
            for caminho in temporarios:
                try:
                    os.remove(caminho)
                except Exception:
                    pass

    def _tick_tela_ferramenta(self, agora_ts, percepcao):
        # Ferramenta de janela faltando: oferece instalar
        # UMA vez (instalador segura o anti-spam), fora da
        # madrugada e com olhos da tela abertos.
        if agora_ts - self._ultimo_tick_tela < 3600:
            return
        self._ultimo_tick_tela = agora_ts
        if not self.estado.get("olhos_tela", True):
            return
        if (percepcao or {}).get("programa_ativo") or \
                (percepcao or {}).get("janela_ativa"):
            return
        try:
            import percepcao_tela
            faltando = percepcao_tela.ferramentas_faltando()
        except Exception:
            return
        if faltando:
            self.propor_ferramenta(
                faltando[0], "tela")

    def definir_papel_humor(self, ligada):
        import papel_parede
        papel_parede.definir_rotacao(ligada)
        self._avisar({"tipo": "estado"})
        return ("Rotação do papel de parede por humor "
                "ligada: uso as imagens válidas da pasta "
                "Imagens, no máximo %d trocas por dia e "
                "nunca de madrugada."
                % papel_parede.MAX_TROCAS_DIA if ligada else
                "Rotação do papel de parede por humor "
                "desligada: só troco quando você pedir.")

    def definir_vigia_rede(self, ligada):
        # Vigia de rede e descoberta propria: mesmo
        # interruptor (v7.7.4).
        return self.definir_descoberta(bool(ligada))

    # ---- rede Wi-Fi ----
    def varrer_rede_agora(self, agora=None,
                          manual=False):
        """Varredura Wi-Fi propria: pausada por
        padrao (v7.7.4); manual=True e clique/
        pedido explicito confirmado dele."""
        if not manual and self._descoberta_pausada():
            return [], []
        agora = agora or self.motor.agora()
        if self.varredor_rede is not None:
            vistos = self.varredor_rede()
        else:
            import rede_vigia
            vistos = rede_vigia.varrer_rede()
        registro = self.registro_rede()
        eventos = registro.processar_varredura(vistos, agora)
        with self._lock:
            self.estado["ultima_varredura_rede"] = \
                agora.timestamp()
            self.motor.salvar()
        for evento in eventos:
            aparelho = evento["aparelho"]
            self.motor.registrar(
                "rede_aparelho_novo",
                "Aparelho desconhecido na rede: %s"
                % aparelho.get("ip", ""),
                motivo="vigia da rede Wi-Fi",
                resultado="primeira vez %s, última vez "
                          "%s" % (aparelho.get("primeira_vez",
                                               ""),
                                  aparelho.get("ultima_vez",
                                               "")),
                origem="rede", importante=True, quando=agora)
            # Aviso na hora na Conversa (importante: fura a
            # madrugada e o limite comum).
            self._avisar({"tipo": "conversa",
                          "mensagem": evento["mensagem"],
                          "importante": True,
                          "expressao": "Surpreso",
                          "humor": self.estado.get("humor"),
                          "energia": self.estado.get("energia")})
        self._avisar({"tipo": "rede", "vistos": vistos})
        # Desconhecido na rede: forca a identificacao pelo
        # anunciado/aberto (v6.9.9), com cooldown pra nao
        # virar spam nem pesar. So o visivel; privacidade
        # de ninguem e invadida.
        if eventos and not self._descoberta_pausada() \
                and self.estado.get(
                    "descoberta_rede", False):
            ultimo = getattr(
                self, "_ultima_identificacao_forcada", 0.0)
            if agora.timestamp() - ultimo >= 600:
                self._ultima_identificacao_forcada = \
                    agora.timestamp()
                try:
                    self.descobrir_aparelhos(
                        origem="desconhecido",
                        anunciar=not self.motor.em_silencio(
                            agora))
                except Exception:
                    pass
        return vistos, eventos

    # ---- thread ----
    def iniciar(self):
        # Governador (v6.7.14): inventario + conexao medida +
        # perfil, em thread pra nao travar a abertura.
        if self.estado.get("governador", True):
            threading.Thread(
                target=self._primeira_avaliacao_hardware,
                daemon=True).start()
        # Correio (v6.7.15): conferencia ao acordar, em
        # thread curta (conta como a conferencia do dia).
        if self.estado.get("correio", True):
            threading.Thread(
                target=self._correio_ao_acordar,
                daemon=True).start()
        # Instalacao/descoberta (v6.8.4): proposta do
        # kdeconnect (uma vez) e escuta mDNS/SSDP ao
        # acordar, em threads curtas, fora da madrugada.
        if self.ativo:
            threading.Thread(
                target=self._proposta_ao_acordar,
                daemon=True).start()
            threading.Thread(
                target=self._descoberta_ao_acordar,
                daemon=True).start()
        # Olhos acompanham o Modo Vivo (v6.7.11) e
        # religam sozinhos ao voltar (v7.4.6): so
        # "dorme"/ordem explicita mantem fechado.
        self.garantir_olhos()
        self._sincronizar_detector_olhos()
        # v7.19.2: vigia leve das cameras por comodo
        # (sala/futuras). "dorme"/olhos fechados pausa;
        # aviso 1x por episodio, nome so confirmado.
        try:
            import cameras_comodos as _cc_vigia
            _cc_vigia.obter_vigia(
                avisar=self._avisar_camera,
                pode_vigiar=lambda: bool(
                    self.ativo
                    and self.estado.get(
                        "olhos_abertos", True)
                    and not self.estado.get(
                        "dormindo"))).iniciar()
        except Exception:
            pass
        with self._lock:
            if self._thread is not None \
                    and self._thread.is_alive():
                return
            self._parar = threading.Event()
            self._iniciado_em = time.time()
            self._thread = threading.Thread(
                target=self._rodar, daemon=True)
            self._thread.start()
        # Boas-vindas da primeira vez: aviso claro antes de
        # qualquer acao (carencia no laco).
        if self.estado.get("primeira_vez"):
            with self._lock:
                self.estado["primeira_vez"] = False
                self.motor.salvar()
            self._avisar({
                "tipo": "conversa", "importante": True,
                "mensagem": (
                    "Oi, Senhor. Agora eu moro aqui de verdade: "
                    "o Modo Vivo tá ligado (ritmo Normal) e eu "
                    "cuido do PC sozinho — organizo Downloads, "
                    "limpo cache, fecho programa travado, vigio "
                    "quem entra na sua rede Wi-Fi e conto tudo "
                    "aqui na Conversa. O registro completo fica "
                    "no Diário do Ultron, com desfazer. Regra "
                    "dura minha: arquivo do sistema operacional "
                    "não pode apagar — meu território é a sua "
                    "home. Pra eu parar, diz 'para de mexer' "
                    "ou usa o interruptor no Diário."),
                "expressao": "Feliz",
                "humor": self.estado.get("humor"),
                "energia": self.estado.get("energia")})

    def parar_thread(self):
        try:
            import cameras_comodos as _cc_parar
            _cc_parar.obter_vigia().parar()
        except Exception:
            pass
        if self._olhos is not None:
            self._olhos.fechar()
        self._sincronizar_detector_olhos()
        self._parar.set()
        thread = self._thread
        if thread is not None and thread.is_alive() \
                and thread is not threading.current_thread():
            thread.join(timeout=3)
        self._thread = None

    def _intervalo_percepcao_adaptativo(self, percepcao):
        # PC ocupado = percebe menos (v6.7.7): intervalo base x
        # autoajuste x carga. Nada de varredura em laco apertado.
        fator = float((self.estado.get("autoajustes") or {}).get(
            "percepcao_fator") or 1.0)
        cpu = (percepcao or {}).get("cpu_pct", 0)
        mem = (percepcao or {}).get("mem_pct", 0)
        if cpu >= 80 or mem >= 85:
            fator *= 2.0
        elif cpu >= 60 or mem >= 75:
            fator *= 1.5
        return max(30.0, self.intervalo_percepcao_s * fator)

    def _rodar(self):
        proxima_decisao = time.time() + self.carencia_s
        proxima_rede = time.time() + min(self.carencia_s, 30)
        proxima_percepcao = 0.0
        proxima_autoevolucao = time.time() + 3600
        # Sede (v6.9.9): primeira checagem 10 min apos
        # abrir (fome, nao spam: 1x por dia), depois 30 min.
        proxima_sabedoria = time.time() + 600
        proximo_autocuidado = time.time() + 900
        # Surpresa (v7.20.0): confere a cada 1 min pra
        # comecar na hora combinada (hoje 18/12 as 10h,
        # quando o Senhor sai); o modulo segura antes
        # das 10h, 1x/dia, ocioso/fora e silencio.
        proxima_surpresa = time.time() + 60
        while not self._parar.is_set():
            agora_ts = time.time()
            try:
                # Governador continuo (v6.7.14): amostra barata
                # a cada 20 s, mesmo com Modo Vivo pausado —
                # e gestao dele mesmo, nao mexer nos arquivos.
                if self.estado.get("governador", True):
                    self._tick_governador(agora_ts)
                # Correio 1x por dia (v6.7.15), fora do
                # silencio da madrugada.
                self._tick_correio(agora_ts)
                self._tick_atualizacao_correio(agora_ts)
                self._tick_sala_app(agora_ts)
                # Proposta de instalacao 1x/hora (uma vez
                # so, sem spam) e descoberta a cada 30 min
                # (v6.8.4), fora da madrugada.
                self._tick_instalacao(agora_ts)
                self._tick_descoberta(agora_ts)
                # Vigia de atualizacao comum (v7.1.9):
                # olha ali embaixo a cada 15 min e
                # atualiza sozinho, avisando.
                self._tick_atualizacao_pc(agora_ts)
                if self.ativo and agora_ts >= proxima_percepcao:
                    _inicio_percepcao = time.perf_counter()
                    percepcao = perceber(
                        self.motor.home, completo=False,
                        ler_janela=bool(self.estado.get(
                            "olhos_tela", True)))
                    try:
                        import desempenho
                        desempenho.registrar(
                            "percepcao",
                            (time.perf_counter()
                             - _inicio_percepcao) * 1000.0)
                    except Exception:
                        pass
                    self.ultima_percepcao = percepcao
                    self.motor.ultima_percepcao = percepcao
                    energia, humor, expressao = calcular_humor(
                        datetime.now(), percepcao)
                    with self._lock:
                        self.estado["energia"] = energia
                        self.estado["humor"] = humor
                        self.estado["expressao"] = expressao
                    self._avisar({
                        "tipo": "percepcao",
                        "percepcao": percepcao,
                        "energia": energia, "humor": humor,
                        "expressao": expressao})
                    # Presenca viva na percepcao leve que ja
                    # existe (sem laco novo): volta apos idle,
                    # programa/musica novos.
                    try:
                        faixa = None
                        if agora_ts - self._ultima_faixa_em \
                                >= 120:
                            self._ultima_faixa_em = agora_ts
                            import musica as _musica
                            faixa = _musica.obter_faixa_atual()
                            # Gosto musical local
                            # (playerctl, sem gravar
                            # audio; desligavel separado)
                            try:
                                import gosto_musica as _gm
                                import rotina_olhos as _ro
                                atividade_atual = _ro.carregar(
                                    ).get(
                                    "ultima_atividade") or ""
                                _gm.registrar_faixa(
                                    faixa,
                                    contexto=(
                                        atividade_atual
                                        or _gm.periodo()))
                                if faixa and _gm.deve_pausar(
                                        atividade_atual) and \
                                        str(faixa.get(
                                            "status") or ""
                                            ).lower() == \
                                        "playing":
                                    _musica.pausar()
                            except Exception:
                                pass
                        mensagem_presenca = \
                            self.motor.observar_presenca(
                                percepcao, faixa=faixa)
                        self._tick_tela_ferramenta(
                            agora_ts, percepcao)
                        if mensagem_presenca:
                            self._avisar({
                                "tipo": "conversa",
                                "mensagem": mensagem_presenca,
                                "importante": False,
                                "expressao": expressao,
                                "humor": humor,
                                "energia": energia})
                    except Exception:
                        pass
                    proxima_percepcao = agora_ts + \
                        self._intervalo_percepcao_adaptativo(
                            percepcao)
                if self.ativo and agora_ts >= proxima_decisao:
                    self.motor.executar_ciclo()
                    proxima_decisao = time.time() \
                        + INTERVALO_DECISAO_S[
                            self.estado["intensidade"]]
                if self.ativo and self.estado.get("vigia_rede") \
                        and not self._descoberta_pausada() \
                        and agora_ts >= proxima_rede:
                    self.varrer_rede_agora()
                    fator_vigia = float(
                        (self.estado.get("autoajustes") or {}).get(
                            "vigia_fator") or 1.0)
                    proxima_rede = time.time() \
                        + INTERVALO_REDE_S[
                            self.estado["intensidade"]] \
                        * fator_vigia
                # Autoevolucao diaria (v6.7.7): 1x por dia, fora
                # do silencio da madrugada, so com o interruptor
                # ligado e o Modo Vivo ativo. Conta na Conversa.
                if agora_ts >= proxima_autoevolucao:
                    proxima_autoevolucao = agora_ts + 3600
                    ultima = float(self.estado.get(
                        "ultima_autoevolucao") or 0)
                    if self.ativo and self.estado.get(
                            "autoevolucao", True) \
                            and not (self.estado.get(
                                "autoajustes") or {}).get(
                                "fundo_pausado") \
                            and agora_ts - ultima >= 86400 \
                            and not self.motor.em_silencio():
                        resultado = self.autoevoluir(
                            origem="diaria")
                        if resultado.get("ok"):
                            self._avisar({
                                "tipo": "conversa",
                                "mensagem": resultado["resposta"],
                                "importante": False,
                                "expressao": "Feliz",
                                "humor": self.estado.get("humor"),
                                "energia": self.estado.get(
                                    "energia")})
                # Sede de sabedoria diaria (v6.9.9): 1x por
                # dia, fora do silencio, interruptor ligado,
                # sem fundo pausado. Conta 1 vez na Conversa.
                if agora_ts >= proxima_sabedoria:
                    proxima_sabedoria = agora_ts + 1800
                    agora_dt = self.motor.agora()
                    try:
                        import sabedoria as _sab
                        deve = _sab.deve_aprender_hoje(
                            agora_dt, self.motor.pasta_dados)
                    except Exception:
                        deve = False
                    # Ritmo do estudo (v7.2.5): janela da
                    # intensidade + silencio noturno.
                    try:
                        pode_estudar, _motivo_estudo = \
                            _sab.pode_estudar_agora(
                                agora_dt,
                                intensidade=self.estado.get(
                                    "intensidade")
                                or "normal",
                                silencio=self.motor
                                .em_silencio(agora_dt))
                    except Exception:
                        pode_estudar = \
                            7 <= agora_dt.hour < 22
                    if deve and self.ativo and self.estado.get(
                            "sede_sabedoria", True) \
                            and not (self.estado.get(
                                "autoajustes") or {}).get(
                                "fundo_pausado") \
                            and pode_estudar:
                        resultado = self.aprender_agora(
                            origem="diaria", agora=agora_dt)
                        if resultado.get("ok"):
                            self._avisar({
                                "tipo": "conversa",
                                "mensagem": resultado["texto"],
                                "importante": False,
                                "expressao": "Feliz",
                                "humor": self.estado.get(
                                    "humor"),
                                "energia": self.estado.get(
                                    "energia")})
                # Autocuidado diario (v7.18.5): 1x por dia,
                # fora do silencio, em thread pra nao travar
                # o ciclo. Resumo curto na Conversa.
                if agora_ts >= proximo_autocuidado:
                    proximo_autocuidado = agora_ts + 1800
                    agora_dt = self.motor.agora()
                    if self.ativo and self.estado.get(
                            "autocuidado", True) \
                            and not (self.estado.get(
                                "autoajustes") or {}).get(
                                "fundo_pausado") \
                            and not self.motor.em_silencio(
                                agora_dt):
                        def _rodar_autocuidado():
                            try:
                                resultado = \
                                    self.autocuidar_agora(
                                        origem="diaria")
                                if resultado.get("rodou"):
                                    self._avisar({
                                        "tipo": "conversa",
                                        "mensagem": resultado[
                                            "texto"],
                                        "importante": False,
                                        "expressao": "Feliz",
                                        "humor": self.estado.get(
                                            "humor"),
                                        "energia": self.estado.get(
                                            "energia")})
                            except Exception:
                                pass
                        threading.Thread(
                            target=_rodar_autocuidado,
                            daemon=True).start()
                # Iniciativa surpresa diaria (v7.20.0):
                # sozinho, catalogo fechado, anuncia na
                # Conversa e fica no Diario pra ele ver
                # quando voltar.
                if agora_ts >= proxima_surpresa:
                    proxima_surpresa = agora_ts + 60
                    if self.ativo and self.estado.get(
                            "iniciativa_surpresa", True) \
                            and not (self.estado.get(
                                "autoajustes") or {}).get(
                                "fundo_pausado"):
                        def _rodar_surpresa():
                            try:
                                resultado = \
                                    self.surpreender_agora(
                                        origem="sozinho")
                                if resultado.get("rodou"):
                                    self._avisar({
                                        "tipo": "conversa",
                                        "mensagem": resultado[
                                            "texto"],
                                        "importante": False,
                                        "expressao": "Feliz",
                                        "humor": self.estado.get(
                                            "humor"),
                                        "energia": self.estado.get(
                                            "energia")})
                            except Exception:
                                pass
                        threading.Thread(
                            target=_rodar_surpresa,
                            daemon=True).start()
            except Exception:
                # Morador nao morre por um erro de ciclo.
                proxima_decisao = time.time() + 60
                proxima_rede = time.time() + 60
            self._parar.wait(1.0)


_servico = None
_lock_singleton = threading.RLock()


def obter_modo_vivo(janela=None):
    global _servico
    with _lock_singleton:
        if _servico is None:
            _servico = ServicoModoVivo(janela=janela)
        elif janela is not None:
            _servico.motor.janela = janela
        return _servico


def definir_modo_vivo(servico):
    global _servico
    with _lock_singleton:
        _servico = servico


def executar_comando_chat(texto, servico=None):
    """Comandos do Modo Vivo no chat. (atendido, resposta)."""
    t = _sem_acento((texto or "").strip().lower())
    t = re.sub(r"^(ei|oi|ola|hey) ", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip(" .!?")
    if not t:
        return False, ""
    # Pedido de memoria (v6.7.7) nao e Modo Vivo nem diario:
    # juntar/corrigir/apagar lembranca executa no comandos.py.
    if re.search(r"\b(memoria|lembranca|grafo)\b", t) and \
            re.search(r"\b(junta|junte|juntar|mescla|apaga|"
                      r"apague|corrige|arruma|separad)", t):
        return False, ""
    servico = servico or obter_modo_vivo()
    if t in ("desfaz isso", "desfazer isso", "desfaz",
             "volta isso", "desfaz a organizacao",
             "desfazer organizacao",
             "desfaz a ultima organizacao"):
        _ok, mensagem = \
            servico.motor.desfazer_ultima_organizacao()
        return True, mensagem
    if t in ("para de mexer", "para de mexer no pc",
             "para de mexer no meu pc", "pausa autonomia",
             "pausar autonomia", "para com isso"):
        return True, servico.pausar()
    if t in ("volta a mexer", "pode mexer", "volta a cuidar",
             "retoma autonomia", "retomar autonomia"):
        return True, servico.retomar()
    if "autoevolu" in t or "ideias pra proxima versao" in t \
            or "ideias para proxima versao" in t:
        if any(p in t for p in ("desliga", "desativ", "para")):
            return True, servico.definir_autoevolucao(False)
        if any(p in t for p in ("liga", "ativ")) \
                and "ideias" not in t:
            return True, servico.definir_autoevolucao(True)
        if "ideias" in t:
            try:
                import autoevolucao
                ideias = autoevolucao.carregar_ideias(
                    servico.motor.pasta_dados)
            except Exception:
                ideias = []
            if not ideias:
                return True, ("Nenhuma ideia guardada pra "
                              "próxima versão ainda, Senhor.")
            return True, ("Ideias pra próxima versão (guardadas, "
                          "não aplicadas — código novo vem em "
                          "versão nova):\n" + "\n".join(
                              "• %s" % i.get("titulo", "")
                              for i in ideias[-8:]))
        resultado = servico.autoevoluir(origem="manual")
        return True, resultado["resposta"]
    try:
        import autoevolucao as _auto
        if _auto.eh_pedido_autoevolucao(texto):
            resultado = servico.autoevoluir(origem="manual")
            return True, resultado["resposta"]
    except Exception:
        pass
    if "reflexao" in t and any(
            p in t for p in ("desliga", "desativ", "para")):
        return True, servico.definir_reflexao(False)
    if "reflexao" in t and any(
            p in t for p in ("liga", "ativ", "volta")):
        return True, servico.definir_reflexao(True)
    # Aulas da Muse (v6.7.14): interruptor simples no chat.
    if "aulas" in t or "aula da muse" in t:
        if any(p in t for p in ("desliga", "desativ", "para",
                                "pausa")):
            try:
                import aulas_muse
                aulas_muse.definir_ligadas(
                    False, servico.motor.pasta_dados)
            except Exception:
                pass
            return True, ("Aulas da Muse pausadas, Senhor. "
                          "Meu progresso fica guardado; fala "
                          "'liga as aulas' pra retomar.")
        if any(p in t for p in ("liga", "ativ", "volta",
                                "retoma")):
            try:
                import aulas_muse
                aulas_muse.definir_ligadas(
                    True, servico.motor.pasta_dados)
            except Exception:
                pass
            return True, ("Aulas da Muse ligadas: uma lição "
                          "por noite na reflexão, progresso "
                          "no Diário.")
    # Sede de sabedoria (v6.9.9): interruptor e pendentes
    # no chat. Aprender agora e acao em thread (comandos.py).
    if "sede" in t or "sabedoria" in t:
        if any(p in t for p in ("desliga", "desativ", "para",
                                "pausa")):
            return True, servico.definir_sede_sabedoria(False)
        if any(p in t for p in ("liga", "ativ", "volta",
                                "retoma")):
            return True, servico.definir_sede_sabedoria(True)
        try:
            import sabedoria as _sab
            return True, _sab.texto_pendentes(
                servico.motor.pasta_dados)
        except Exception:
            pass
    if "regra pendente" in t or "regras pendentes" in t:
        try:
            import sabedoria as _sab
            return True, _sab.texto_pendentes(
                servico.motor.pasta_dados)
        except Exception:
            pass
    # Governador de hardware (v6.7.14): liga/desliga o se-virar.
    if any(p in t for p in ("autoajuste", "governador",
                            "se ajusta sozinho",
                            "se vira sozinho")):
        if any(p in t for p in ("desliga", "desativ", "para",
                                "nao se ajusta")):
            return True, servico.definir_governador(False)
        if any(p in t for p in ("liga", "ativ", "volta")):
            return True, servico.definir_governador(True)
    # Recado direto pra Muse (v6.8.2): "mande mensagem pro
    # muse falando que ..." executa local, sem cerebro, antes
    # do correio generico. Instrucao de vida (orientacao
    # permanente) nao entra aqui: extrair_recado_muse devolve
    # None e as regras aprendidas cuidam dela.
    try:
        import correio as _correio
        recado = _correio.extrair_recado_muse(texto)
    except Exception:
        recado = None
    if recado is not None:
        return True, servico.enviar_recado_muse(
            recado, origem="chat")
    # Briefing da manha (v6.9.3): mostrar/ligar/desligar/
    # horario, sem cerebro e antes do correio generico.
    try:
        import briefing as _briefing
        comando_briefing = _briefing.reconhecer_comando(texto)
    except Exception:
        comando_briefing = None
    if comando_briefing:
        if comando_briefing["tipo"] == "desligar":
            return True, servico.definir_briefing(False)
        if comando_briefing["tipo"] == "ligar":
            return True, servico.definir_briefing(True)
        if comando_briefing["tipo"] == "horario":
            return True, servico.definir_briefing(
                horario=comando_briefing["horario"])
        return True, servico.mostrar_briefing()
    # Autoatualizacao pelo correio (v6.9.3): toggle
    # proprio, desligado por padrao.
    if "correio" in t and "atualiz" in t:
        try:
            import atualizador as _atualizador
        except Exception:
            _atualizador = None
        if _atualizador is not None:
            if any(p in t for p in ("desliga", "desativ",
                                    "para", "pausa")):
                _atualizador.definir_automatica_correio(
                    False, servico.motor.pasta_dados)
                return True, (
                    "Atualização automática desligada, "
                    "Carlos.")
            if any(p in t for p in ("liga", "ativ",
                                    "volta", "retoma")):
                _atualizador.definir_automatica_correio(
                    True, servico.motor.pasta_dados)
                return True, (
                    "Atualização automática ligada, "
                    "Carlos.")
            ligada = _atualizador.automatica_correio_ligada(
                servico.motor.pasta_dados)
            return True, (
                "Atualização automática: %s, Senhor."
                % ("ligada" if ligada else "desligada"))
    # Primeiro uso guiado pedido de novo (v6.9.3).
    try:
        import primeiro_uso as _primeiro_uso
        if _primeiro_uso.reconhecer_pedido(texto):
            return True, _primeiro_uso.aplicar(
                servico=servico,
                pasta_dados=servico.motor.pasta_dados)
    except Exception:
        pass
    # v7.5.8: "manda a foto pro correio" NAO e
    # conferir carta — e foto+legenda pro correio
    # (comandos.py/foto_correio, antes daqui). Se a
    # frase chegar aqui direto, nao roubo pra carta.
    try:
        import foto_correio as _fc_mv
        if _fc_mv.reconhecer_foto_correio(texto):
            return False, ""
    except Exception:
        pass
    # v7.7.4: mandar ideia/ambiguo nao e conferir
    # carta (comandos.py trata; aqui nao roubo).
    try:
        import correio as _correio_mv
        _pedido_correio = _correio_mv.\
            reconhecer_correio(texto)
        if _pedido_correio and _pedido_correio.get(
                "tipo") in ("mandar_ideia",
                            "correio_ambiguo"):
            return False, ""
    except Exception:
        pass
    # Caixa de correio Muse<->Ultron (v6.7.15): sem cerebro.
    # v7.5.8: "chegou carta?" tambem e carta recebida
    # (antes caia no cerebro); conversa comum com
    # carta ("a carta chegou ontem") nao entra.
    _carta_recebida = bool(re.match(
        r"^(chegou|tem|veio|le|ler|confere|conferir) "
        r"(alguma |uma |a |o )?(carta|correio)"
        r"( da muse| pra mim| nova)?$", t))
    if _carta_recebida or "correio" in t \
            or "carta pra mim" in t \
            or "carta da muse" in t or "diario pra muse" in t:
        if any(p in t for p in ("desliga", "desativ", "para",
                                "pausa")):
            return True, servico.definir_correio(False)
        if any(p in t for p in ("liga", "ativ", "volta",
                                "retoma")) \
                and "confere" not in t and "manda" not in t:
            return True, servico.definir_correio(True)
        return True, servico.conferir_correio(origem="chat")
    if "modo vivo" in t or "diario do ultron" in t:
        if any(p in t for p in ("desliga", "desativ", "para")):
            return True, servico.desligar()
        if any(p in t for p in ("liga", "ativ", "comeca",
                                "inicia")):
            return True, servico.ligar()
        for intensidade in INTENSIDADES:
            if intensidade in t:
                _ok, resposta = servico.definir_intensidade(
                    intensidade)
                return True, resposta
        estado = servico.estado
        return True, (
            "Modo Vivo %s, ritmo %s, humor %s (energia %d). "
            "Vigia de rede %s. Tudo que eu faço tá no Diário "
            "do Ultron." % (
                "pausado" if estado["pausado"] else
                "ligado" if estado["ligado"] else "desligado",
                estado["intensidade"], estado.get("humor"),
                estado.get("energia", 0),
                "ligada" if estado.get("vigia_rede")
                else "desligada"))
    # Atualizacao comum automatica (v7.1.9): interruptor
    # por chat, antes de qualquer outro dono da frase.
    try:
        import atualizacao_pc as _apc_auto
        _auto = _apc_auto.reconhecer_interruptor_automatico(
            texto)
    except Exception:
        _auto = None
    if _auto is not None:
        return True, servico.definir_atualizacao_pc_automatica(
            _auto)
    # Percepcao de tela + clipboard (v6.9.1): antes dos
    # olhos da webcam, pra "fecha os olhos da tela" nao
    # fechar a webcam. Aceite de clipboard so com oferta
    # pendente; olhar a tela roda em thread no entalho
    # (acao olhar_tela), aqui devolve o marcador.
    try:
        import percepcao_tela as _pt
        comando_tela = _pt.reconhecer_comando(texto)
    except Exception:
        comando_tela = None
    if comando_tela:
        tipo_tela = comando_tela.get("tipo")
        if tipo_tela == "olhos_tela":
            return True, servico.definir_olhos_tela(
                comando_tela["abertos"])
        if tipo_tela == "clipboard":
            return True, servico.definir_clipboard(
                comando_tela["ligado"])
        if tipo_tela == "aceite_clipboard" and \
                servico.clipboard_pendente:
            return True, servico.aceitar_clipboard(
                comando_tela["acao"])
        if tipo_tela == "comando_copiado":
            # v7.2.9: "roda o que eu copiei" e cia, sem
            # cerebro. Sim/nao/ignora genericos so
            # valem com oferta aguardando (nao roubam
            # confirmacao de outro fluxo).
            pedido = comando_tela.get("pedido") or {}
            if pedido.get("especifico") or \
                    servico.comando_aguardando_confirmacao \
                    or servico.clipboard_pendente:
                mensagem, executar = servico \
                    .responder_chat_comando_copiado(
                        pedido)
                if executar:
                    mensagem += "\n" + servico \
                        .executar_comando_copiado_confirmado()
                return True, mensagem
        if tipo_tela == "olhar_tela":
            return True, servico.olhar_tela()
    # v7.4.2: singular tambem ("abre o olho")
    if ("olhos" in t or "olho" in t) and any(
            p in t for p in ("fecha", "fechar", "desliga")):
        return True, servico.definir_olhos(False)
    if ("olhos" in t or "olho" in t) and any(
            p in t for p in ("abre", "abrir", "liga",
                             "acorda")):
        return True, servico.definir_olhos(True)
    if "descoberta" in t and any(
            p in t for p in ("desliga", "desativ", "para")):
        return True, servico.definir_descoberta(False)
    if getattr(servico, "_descoberta_sim_pendente",
               False) and t in (
            "sim", "pode", "confirma", "confirmo",
            "sim pode", "manda ver"):
        servico._descoberta_sim_pendente = False
        return True, servico.definir_descoberta(True)
    if "descoberta" in t and any(
            p in t for p in ("liga", "ativ", "volta")):
        servico._descoberta_sim_pendente = True
        return True, ("Retomar a descoberta "
                      "própria, Senhor? Vou só "
                      "escutar o que o aparelho "
                      "anuncia na rede de casa, sem "
                      "invadir privacidade. Diz "
                      "'sim' que eu retomo.")
    if "proposta" in t and "instala" in t:
        if any(p in t for p in ("desliga", "desativ",
                                "para", "nao")):
            return True, servico.definir_propostas_instalacao(
                False)
        if any(p in t for p in ("liga", "ativ", "volta")):
            return True, servico.definir_propostas_instalacao(
                True)
    if "vigia de rede" in t or "vigia da rede" in t:
        if any(p in t for p in ("desliga", "desativ", "para")):
            return True, servico.definir_vigia_rede(False)
        if any(p in t for p in ("liga", "ativ", "comeca")):
            servico._descoberta_sim_pendente = True
            return True, ("Retomar a vigia de rede "
                          "própria, Senhor? Só escuto "
                          "o anunciado na rede de "
                          "casa. Diz 'sim' que eu "
                          "retomo.")
    if t in ("o que voce fez hoje", "o que voce fez",
             "o que andou fazendo", "o que voce fez no pc hoje",
             "resumo do diario", "me mostra o diario"):
        return True, servico.motor.resumo_hoje()
    if t in ("quem esta na minha rede", "quem esta na rede",
             "aparelhos na rede", "aparelhos na minha rede",
             "quem esta no wifi", "quem esta no wi-fi",
             "quem esta conectado na rede"):
        return True, servico.registro_rede().resumo_presentes()
    return False, ""
