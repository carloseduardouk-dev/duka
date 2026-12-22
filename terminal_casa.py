# terminal_casa.py — Ultron v7.15.17
# Escolha do Senhor (16/12 19:27): usar o app
# Terminal & SSH da casa com CHAVE, sem senha.
# - Par de chaves gerado aqui no PC; privada so
#   em arquivo 600 nesta pasta, nunca em texto/
#   Telegram/Diario/log/print.
# - "prepara chave do terminal da casa": mostra
#   SO a publica em dialogo local pra colar no
#   authorized_keys do app; salvar e reiniciar
#   o app; depois "testa terminal da casa".
# - SSH so rede local, host key conferida
#   (accept-new na primeira vez, com aviso;
#   mudou depois = recusa).
# - Comandos FECHADOS somente leitura primeiro:
#   versao, espaco, logs recentes sanitizados,
#   entidades/cameras (pela API da casa).
# - Escrita so catalogo fechado com sim do
#   Senhor; nunca apagar sistema; nunca comando
#   livre do cerebro.
import os
import re
import stat
import subprocess

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
USUARIO_SSH = "root"  # padrao do app Terminal & SSH
PORTA_SSH = 22
TIMEOUT_S = 12

CATALOGO_LEITURA = {
    "versao": "ha core info; ha host info",
    "espaco": "df -h / /config 2>/dev/null || df -h",
    "logs": "ha core logs 2>/dev/null | tail -n 50",
}
# Escrita: catalogo fechado, so com sim explicito.
CATALOGO_ESCRITA = {
    "atualizar_loja": "ha store reload",
    # v7.15.1: o app Terminal nao tem python3 nem
    # curl garantido; instalar o curl oficial do
    # Alpine, so com sim, pra testar casa->PC.
    "instalar_curl": "apk add --no-cache curl",
}

# v7.15.3: robo verde no terminal da casa
# (previa 2 escolhida pelo Senhor). Desenho em
# texto colorido; hook idempotente no perfil.
# Se o app Terminal & SSH resetar ao atualizar/
# reiniciar, garantir_robo() reaplica sozinho.
MARCA_ROBO = "ultron-robo-casa-v1"
ROBO_TERMINAL = (
    "\033[1;32m"
    "        ┌──────────────┐\n"
    "        │              │\n"
    "        │   ●      ●   │\n"
    "        │      ‿       │\n"
    "        └──────┬──┬────┘\n"
    "          ┌────┴──┴────┐\n"
    "          │   ULTRON   │\n"
    "          └────┬──┬────┘\n"
    "              /    \\\n"
    "\033[1;37m            ULTRON\n"
    "\033[1;32m          CASA DO DUDA\n"
    "\033[0m  Boa noite, Senhor. "
    "A casa está de olho.\n")

def _script_robo():
    linhas = ROBO_TERMINAL.splitlines()
    corpo = "\n".join(
        "printf '%s\\n' '%s'" % (
            "%s", linha.replace("'", "'\\''"))
        for linha in linhas)
    return (
        "cat > \"$HOME/.ultron_robo.sh\" <<'EOF_ROBO'\n"
        "# " + MARCA_ROBO + "\n" + corpo + "\nEOF_ROBO\n"
        "for f in \"$HOME/.bashrc\" \"$HOME/.profile\"; do "
        "touch \"$f\"; "
        "grep -q '" + MARCA_ROBO + "' \"$f\" 2>/dev/null || "
        "printf '\\n# " + MARCA_ROBO + "\\n"
        "[ -f \"$HOME/.ultron_robo.sh\" ] && "
        "sh \"$HOME/.ultron_robo.sh\"\\n' >> \"$f\"; "
        "done; echo robo-aplicado")

# v7.15.8: rest_command do quiosque (camera em
# tela cheia no monitor do servidor). O nucleo do
# HA alcanca o REST local do quiosque
# (127.0.0.1:8080); este terminal e container
# isolado, localhost dele nao e o do servidor.
# Idempotente: bloco marcado, backup antes,
# ha core check depois; check falhou, restaura.
# rest_command ja existente no arquivo: nao
# sobrescreve nem duplica a chave (confessa).
_SCRIPT_QUIOSQUE = (
    "CFG=/config/configuration.yaml; "
    "[ -f \"$CFG\" ] || "
    "CFG=/homeassistant/configuration.yaml; "
    "if grep -q ultron_quiosque_url \"$CFG\" "
    "2>/dev/null; then echo ja-existe; exit 0; fi; "
    "if grep -q '^rest_command:' \"$CFG\" "
    "2>/dev/null; then echo rest-command-existe; "
    "exit 3; fi; "
    "[ -f \"$CFG.bak-ultron-quiosque\" ] || "
    "cp \"$CFG\" \"$CFG.bak-ultron-quiosque\"; "
    "printf '%s\\n' '' "
    "'# ultron-quiosque v7.15.8: camera em tela "
    "cheia no monitor do servidor' "
    "'rest_command:' "
    "'  ultron_quiosque_url:' "
    "'    url: \"http://127.0.0.1:8080/launch_url\"' "
    "'    method: POST' "
    "'    content_type: \"application/json\"' "
    "'    payload: '\\''{\"url\": \"{{ url }}\"}'\\''' "
    ">> \"$CFG\"; "
    "if ha core check >/dev/null 2>&1; then "
    "echo instalado; else "
    "cp \"$CFG.bak-ultron-quiosque\" \"$CFG\"; "
    "echo check-falhou-restaurado; exit 4; fi")
CATALOGO_ESCRITA["quiosque_rest_command"] = \
    _SCRIPT_QUIOSQUE

# v7.15.9: rest_command do tempo da tela do
# quiosque (display_on com timeout em segundos;
# 0 = nunca escurece). Mesmo desenho fechado:
# idempotente, backup proprio antes (sempre
# fresco, pra restaurar o estado de agora),
# ha core check depois; check falhou, restaura.
# Se o bloco ultron_quiosque_url ja existe (da
# camera em tela cheia), o comando novo entra
# logo depois do payload dele, dentro do mesmo
# rest_command:. rest_command de outra pessoa
# sem o nosso bloco: nao sobrescreve (confessa).
_SCRIPT_QUIOSQUE_TELA = (
    "CFG=/config/configuration.yaml; "
    "[ -f \"$CFG\" ] || "
    "CFG=/homeassistant/configuration.yaml; "
    "if grep -q ultron_quiosque_tela \"$CFG\" "
    "2>/dev/null; then echo ja-existe; exit 0; fi; "
    "cp \"$CFG\" \"$CFG.bak-ultron-quiosque-tela\" "
    "|| exit 5; "
    "if grep -q ultron_quiosque_url \"$CFG\" "
    "2>/dev/null; then "
    "awk '/payload:.*\\{\\{ url \\}\\}/"
    "{print; "
    "print \"  ultron_quiosque_tela:\"; "
    "print \"    url: "
    "\\\"http://127.0.0.1:8080/display_on\\\"\"; "
    "print \"    method: POST\"; "
    "print \"    content_type: "
    "\\\"application/json\\\"\"; "
    "print \"    payload: "
    "\\\"{\\\\\\\"timeout\\\\\\\": "
    "{{ timeout | int }}}\\\"\"; "
    "next} {print}' \"$CFG\" "
    "> \"$CFG.ultron-tmp\" && "
    "mv \"$CFG.ultron-tmp\" \"$CFG\"; "
    "elif grep -q '^rest_command:' \"$CFG\" "
    "2>/dev/null; then echo rest-command-existe; "
    "exit 3; "
    "else printf '%s\\n' '' "
    "'# ultron-quiosque v7.15.9: camera em tela "
    "cheia + tempo da tela no monitor do servidor' "
    "'rest_command:' "
    "'  ultron_quiosque_url:' "
    "'    url: \"http://127.0.0.1:8080/launch_url\"' "
    "'    method: POST' "
    "'    content_type: \"application/json\"' "
    "'    payload: '\\''{\"url\": \"{{ url }}\"}'\\''' "
    "'  ultron_quiosque_tela:' "
    "'    url: \"http://127.0.0.1:8080/display_on\"' "
    "'    method: POST' "
    "'    content_type: \"application/json\"' "
    "'    payload: \"{\\\"timeout\\\": "
    "{{ timeout | int }}}\"' "
    ">> \"$CFG\"; fi; "
    "if grep -q ultron_quiosque_tela \"$CFG\" "
    "2>/dev/null && ha core check >/dev/null 2>&1; "
    "then echo instalado; else "
    "cp \"$CFG.bak-ultron-quiosque-tela\" \"$CFG\"; "
    "echo check-falhou-restaurado; exit 4; fi")
CATALOGO_ESCRITA["quiosque_tela_rest_command"] = \
    _SCRIPT_QUIOSQUE_TELA

# v7.15.12: wallpanel.js (descanso com relogio)
# em config/www, conteudo pelo stdin do SSH
# (nunca argv), backup do anterior, sha256
# conferido na casa contra o esperado (argv so
# com o hash, que nao e segredo). Idempotente:
# mesmo hash ja posto = nada muda.
_SCRIPT_WALLPANEL_JS = (
    "ESPERADO=\"$1\"; "
    "CFG=/config; [ -d \"$CFG\" ] || "
    "CFG=/homeassistant; "
    "mkdir -p \"$CFG/www\" || exit 5; "
    "DEST=\"$CFG/www/wallpanel.js\"; "
    "if [ -f \"$DEST\" ] && command -v sha256sum "
    ">/dev/null 2>&1; then "
    "ATUAL=$(sha256sum \"$DEST\" | cut -d' ' -f1); "
    "if [ \"$ATUAL\" = \"$ESPERADO\" ]; then "
    "cat >/dev/null; echo ja-existe; exit 0; fi; "
    "fi; "
    "[ -f \"$DEST\" ] && "
    "cp \"$DEST\" \"$DEST.bak-ultron\"; "
    "cat > \"$DEST.ultron-tmp\" || exit 6; "
    "if command -v sha256sum >/dev/null 2>&1; then "
    "NOVO=$(sha256sum \"$DEST.ultron-tmp\" | "
    "cut -d' ' -f1); "
    "if [ \"$NOVO\" != \"$ESPERADO\" ]; then "
    "rm -f \"$DEST.ultron-tmp\"; "
    "echo hash-nao-conferiu; exit 7; fi; fi; "
    "mv \"$DEST.ultron-tmp\" \"$DEST\" && "
    "echo instalado")
CATALOGO_ESCRITA["wallpanel_js"] = \
    _SCRIPT_WALLPANEL_JS


def instalar_wallpanel_js(host, conteudo_js,
                          sha256_esperado,
                          pasta=None, executor=None):
    """(ok, detalhe): poe o wallpanel.js oficial
    em config/www pelo catalogo fechado, com o
    conteudo no stdin e hash conferido la."""
    if not host:
        return False, "endereco da casa desconhecido"
    if not re.fullmatch(r"[0-9a-f]{64}",
                        str(sha256_esperado or "")):
        return False, "hash esperado invalido"
    if not os.path.exists(caminho_privada(pasta)):
        return False, (
            "ainda nao tenho chave do terminal "
            "da casa (diz 'prepara chave do "
            "terminal da casa' na Conversa do PC)")
    # Script no argv (sh -c), JS no stdin: sem
    # herdoc competindo pelo mesmo stdin.
    comando = "sh -c '%s' -- %s" % (
        CATALOGO_ESCRITA["wallpanel_js"].replace(
            "'", "'\\''"),
        sha256_esperado)
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor,
        entrada=conteudo_js)
    _diario("WallPanel na casa",
            motivo="wallpanel.js oficial em "
                   "config/www, hash conferido; "
                   "codigo %s" % codigo)
    if codigo == 0 and ("instalado" in saida
                        or "ja-existe" in saida):
        return True, saida.splitlines()[0][:80]
    return False, (
        "o terminal da casa recusou: %s"
        % (saida.splitlines()
           or ["sem resposta"])[0][:140])


# v7.15.13: fundos do descanso (sol/nublado/
# chuva, gerados pelo Ultron) em
# config/www/descanso/, base64 pelo stdin,
# nome fechado + sha256 conferido na casa.
# Idempotente: mesmo hash = nada muda.
_SCRIPT_FUNDO_DESCANSO = (
    "NOME=\"$1\"; ESPERADO=\"$2\"; "
    "case \"$NOME\" in sol|nublado|chuva|yasmin1|yasmin2|yasmin3|yasmin4|yasmin5|yasmin6) "
    "EXT=jpg;; fundo) EXT=html;; "
    "*) echo nome-recusado; exit 8;; esac; "
    "CFG=/config; [ -d \"$CFG\" ] || "
    "CFG=/homeassistant; "
    "mkdir -p \"$CFG/www/descanso\" || exit 5; "
    "DEST=\"$CFG/www/descanso/$NOME.$EXT\"; "
    "if [ -f \"$DEST\" ] && command -v sha256sum "
    ">/dev/null 2>&1; then "
    "ATUAL=$(sha256sum \"$DEST\" | cut -d' ' -f1); "
    "if [ \"$ATUAL\" = \"$ESPERADO\" ]; then "
    "cat >/dev/null; echo ja-existe; exit 0; fi; "
    "fi; "
    "[ -f \"$DEST\" ] && "
    "cp \"$DEST\" \"$DEST.bak-ultron\"; "
    "base64 -d > \"$DEST.ultron-tmp\" || exit 6; "
    "if command -v sha256sum >/dev/null 2>&1; then "
    "NOVO=$(sha256sum \"$DEST.ultron-tmp\" | "
    "cut -d' ' -f1); "
    "if [ \"$NOVO\" != \"$ESPERADO\" ]; then "
    "rm -f \"$DEST.ultron-tmp\"; "
    "echo hash-nao-conferiu; exit 7; fi; fi; "
    "mv \"$DEST.ultron-tmp\" \"$DEST\" && "
    "echo instalado")
CATALOGO_ESCRITA["fundo_descanso"] = \
    _SCRIPT_FUNDO_DESCANSO


def instalar_fundo_descanso(host, nome, dados,
                            pasta=None,
                            executor=None):
    """(ok, detalhe): poe um fundo do descanso
    em config/www/descanso/ pelo catalogo
    fechado (base64 no stdin, hash conferido)."""
    import base64 as _b64
    import hashlib as _hashlib
    if nome not in ("sol", "nublado", "chuva",
                    "yasmin1", "yasmin2", "yasmin3",
                    "yasmin4", "yasmin5",
                    "yasmin6", "fundo"):
        return False, "nome de fundo recusado"
    if not host:
        return False, "endereco da casa desconhecido"
    if not dados or len(dados) > 600000:
        return False, "fundo com tamanho estranho"
    if not os.path.exists(caminho_privada(pasta)):
        return False, (
            "ainda nao tenho chave do terminal "
            "da casa")
    sha = _hashlib.sha256(dados).hexdigest()
    comando = "sh -c '%s' -- %s %s" % (
        CATALOGO_ESCRITA["fundo_descanso"].replace(
            "'", "'\\''"),
        nome, sha)
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor,
        entrada=_b64.b64encode(dados).decode())
    if codigo == 0 and ("instalado" in saida
                        or "ja-existe" in saida):
        return True, saida.splitlines()[0][:80]
    return False, (
        "o terminal da casa recusou: %s"
        % (saida.splitlines()
           or ["sem resposta"])[0][:140])



# v7.25.5 + v7.29.7 + v7.30.1: fundo do
# descanso relativo. v7.30.1: varredura
# alem de lovelace.* — todo .storage e YAML
# de dashboard (absoluto sobrevivia fora do
# lovelace e a caixa rosa voltou 21/12 20:51)
# sem depender do token da casa (travado no
# keyring; vigia da casa nem lia entidades).
# Pelo terminal fechado: poe fundo.html e varre
# TODOS os storages lovelace (sem pular arquivo
# que ja tem relativo — era o furo de 21/12
# 15:03: relativo num bloco + absoluto LAN
# noutro, o absoluto sobrevivia e o WallPanel
# mostrava caixa rosa "Failed to update media"
# fora de casa; "media from null" = image_url
# nulo/ausente/lista com null com show_images
# ligado). Troca QUALQUER URL absoluta
# http(s)://.../local/descanso/... (jpg qualquer,
# fundo.html com qualquer g) e relativo puro
# "/local/descanso/..." por
# iframe+/local/descanso/fundo.html?g=<grupo>,
# normaliza image_url nulo/vazio/ausente/lista
# com null pro iframe do grupo. Backup antes
# (so quando muda), idempotente, core restart
# so se mudou. Mudanca retira o velho: nenhum
# endereco LAN absoluto sobra em config de
# descanso. ULTRON_CFG so pra teste local com
# storage falso; na casa vale /config.
_GRUPOS_DESCANSO = ("yasmin", "sol", "nublado",
                    "chuva")


def _script_descanso(destino=None, padrao="yasmin"):
    """Script fechado do descanso. destino=None:
    reparo relativo mantendo o grupo atual de
    cada arquivo (padrao se sem pista). destino
    yasmin/nublado: aponta tudo pra esse grupo.
    fundo.html (base64) vem pelo stdin."""
    if destino not in (None, "yasmin", "nublado"):
        destino = None
    if padrao not in _GRUPOS_DESCANSO:
        padrao = "yasmin"
    troca_iframe = (
        "sed -i \"s#iframe+/local/descanso/"
        "fundo\\.html?g=[a-z]*#$URL#g\" \"$F\"; "
        if destino else "")
    return (
        "# descanso g=" + (destino or "atual")
        + "\n"
        "CFG=${ULTRON_CFG:-/config}; "
        "[ -d \"$CFG\" ] || CFG=/homeassistant; "
        "mkdir -p \"$CFG/www/descanso\" || exit 5; "
        "base64 -d > \"$CFG/www/descanso/"
        "fundo.html.ultron-tmp\" || exit 6; "
        "mv \"$CFG/www/descanso/"
        "fundo.html.ultron-tmp\" "
        "\"$CFG/www/descanso/fundo.html\"; "
        "MUDOU=0; ACHOU=0; JA=0; "
        "for F in \"$CFG\"/.storage/* "
        "\"$CFG\"/*.yaml "
        "\"$CFG\"/dashboards/*.yaml; do "
        "[ -f \"$F\" ] || continue; "
        "case \"$F\" in *.bak*|*.ultron-tmp*|"
        "*_resources|*_dashboards|*auth*|"
        "*token*|*person*|*restore*) "
        "continue;; esac; "
        "if grep -q 'local/descanso' \"$F\" "
        "2>/dev/null; then ACHOU=1; "
        "elif grep -q 'wallpanel' \"$F\" "
        "2>/dev/null && grep -Eq "
        "'\"show_images\"[[:space:]]*:[[:space:]]*"
        "true' \"$F\" 2>/dev/null; then ACHOU=1; "
        "else continue; fi; "
        + ("G=" + destino + "; " if destino else
           "G=$(grep -o 'iframe+/local/descanso/"
           "fundo\\.html?g=[a-z]*' \"$F\" "
           "2>/dev/null | head -n 1 | "
           "sed 's/.*g=//'); "
           "case \"$G\" in yasmin|sol|nublado|"
           "chuva) ;; *) G=;; esac; "
           "if [ -z \"$G\" ]; then "
           "G=$(grep -o 'fundo\\.html?g=[a-z]*' "
           "\"$F\" 2>/dev/null | head -n 1 | "
           "sed 's/.*g=//'); "
           "case \"$G\" in yasmin|sol|nublado|"
           "chuva) ;; *) G=;; esac; fi; "
           "if [ -z \"$G\" ] && grep -q "
           "'/local/descanso/yasmin[0-9]*\\.jpg' "
           "\"$F\" 2>/dev/null; then G=yasmin; fi; "
           "if [ -z \"$G\" ]; then "
           "for C in sol nublado chuva; do "
           "if grep -q \"/local/descanso/$C.jpg\" "
           "\"$F\" 2>/dev/null; then G=$C; "
           "break; fi; done; fi; "
           "[ -n \"$G\" ] || G=" + padrao + "; ")
        + "URL=\"iframe+/local/descanso/"
        "fundo.html?g=$G\"; "
        "cp \"$F\" \"$F.ultron-tmp-antes\" "
        "|| continue; "
        # lista com null/absoluto/vazia vira a
        # string iframe (antes do absoluto, pra
        # nao sobrar [\"iframe+...\"]).
        "if grep -Eq '\"image_url\"[[:space:]]*:"
        "[[:space:]]*\\[[^]]*(null|"
        "/local/descanso)' \"$F\" 2>/dev/null || "
        "grep -Eq '\"image_url\"[[:space:]]*:"
        "[[:space:]]*\\[[[:space:]]*\\]' \"$F\" "
        "2>/dev/null; then "
        "sed -i \"s#\\\"image_url\\\"[[:space:]]*:"
        "[[:space:]]*\\[[^]]*\\]#\\\"image_url\\\": "
        "\\\"$URL\\\"#g\" \"$F\"; fi; "
        + troca_iframe
        # qualquer absoluto de descanso, jpg
        # qualquer ou fundo.html com qualquer g.
        + "sed -i \"s#https\\?://[^\\\" ]*/local/"
        "descanso/[^\\\" ]*#$URL#g\" \"$F\"; "
        # relativo puro (WallPanel le como pasta
        # de midia e quebra igual).
        "sed -i \"s#\\\"/local/descanso/[^\\\"]*"
        "\\\"#\\\"$URL\\\"#g; "
        "s#\\\"local/descanso/[^\\\"]*\\\"#"
        "\\\"$URL\\\"#g\" \"$F\"; "
        # image_url nulo/vazio com imagens
        # ligadas = caixa "media from null".
        "if grep -Eq '\"show_images\"[[:space:]]*:"
        "[[:space:]]*true' \"$F\" 2>/dev/null; "
        "then "
        "sed -i \"s#\\\"image_url\\\"[[:space:]]*:"
        "[[:space:]]*null#\\\"image_url\\\": "
        "\\\"$URL\\\"#g; "
        "s#\\\"image_url\\\"[[:space:]]*:"
        "[[:space:]]*\\\"\\\"#\\\"image_url\\\": "
        "\\\"$URL\\\"#g\" \"$F\"; "
        "if ! grep -q '\"image_url\"' \"$F\" "
        "2>/dev/null; then "
        "sed -i \"s#\\\"show_images\\\""
        "[[:space:]]*:[[:space:]]*true#"
        "\\\"show_images\\\": true, "
        "\\\"image_url\\\": \\\"$URL\\\"#\" "
        "\"$F\"; fi; fi; "
        "if cmp -s \"$F.ultron-tmp-antes\" \"$F\"; "
        "then rm -f \"$F.ultron-tmp-antes\"; "
        "else mv \"$F.ultron-tmp-antes\" "
        "\"$F.bak-ultron-descanso\"; MUDOU=1; fi; "
        "grep -q \"fundo.html?g=$G\" \"$F\" "
        "2>/dev/null && JA=1; done; "
        "if [ \"$MUDOU\" = 1 ]; then "
        "ha core restart >/dev/null 2>&1; "
        + ("echo aplicado; " if destino else
           "echo migrado; ")
        + ("elif [ \"$JA\" = 1 ]; then "
           "echo ja-estava; " if destino else
           "elif [ \"$ACHOU\" = 1 ]; then "
           "echo ja-relativo; ")
        + "elif [ \"$ACHOU\" = 1 ]; then "
        "echo sem-troca; else echo sem-achado; fi")


_SCRIPT_DESCANSO_RELATIVO = _script_descanso()
CATALOGO_ESCRITA["descanso_relativo"] = \
    _SCRIPT_DESCANSO_RELATIVO

# Leitura fechada do estado do descanso: SO
# contagens e grupo, nenhum endereco/segredo
# sai da casa (prova sem vazar LAN em log).
_SCRIPT_DESCANSO_ESTADO = (
    "CFG=${ULTRON_CFG:-/config}; "
    "[ -d \"$CFG\" ] || CFG=/homeassistant; "
    "ABS=0; PURO=0; NULO=0; REL=0; ARQ=0; "
    "GRUPO=; "
    "for F in \"$CFG\"/.storage/* "
        "\"$CFG\"/*.yaml "
        "\"$CFG\"/dashboards/*.yaml; do "
    "[ -f \"$F\" ] || continue; "
    "case \"$F\" in *.bak*|*.ultron-tmp*|"
        "*_resources|*_dashboards|*auth*|"
        "*token*|*person*|*restore*) "
    "continue;; esac; "
    "if grep -q 'local/descanso' \"$F\" "
    "2>/dev/null; then :; "
    "elif grep -q 'wallpanel' \"$F\" 2>/dev/null "
    "&& grep -Eq '\"show_images\"[[:space:]]*:"
    "[[:space:]]*true' \"$F\" 2>/dev/null; "
    "then :; else continue; fi; "
    "ARQ=$((ARQ+1)); "
    "ABS=$((ABS+$(grep -o 'https\\?://[^\" ]*/"
    "local/descanso/' \"$F\" 2>/dev/null | "
    "wc -l | tr -d ' '))); "
    "PURO=$((PURO+$(grep -o '\"/local/descanso/' "
    "\"$F\" 2>/dev/null | wc -l | tr -d ' ')"
    "+$(grep -o '\"local/descanso/' \"$F\" "
    "2>/dev/null | wc -l | tr -d ' '))); "
    "NULO=$((NULO+$(grep -o '\"image_url\""
    "[[:space:]]*:[[:space:]]*null' \"$F\" "
    "2>/dev/null | wc -l | tr -d ' ')"
    "+$(grep -o '\"image_url\"[[:space:]]*:"
    "[[:space:]]*\\[[^]]*null' \"$F\" "
    "2>/dev/null | wc -l | tr -d ' ')"
    "+$(grep -o '\"image_url\"[[:space:]]*:"
    "[[:space:]]*\"\"' \"$F\" 2>/dev/null | "
    "wc -l | tr -d ' '))); "
    "if grep -Eq '\"show_images\"[[:space:]]*:"
    "[[:space:]]*true' \"$F\" 2>/dev/null && "
    "! grep -q '\"image_url\"' \"$F\" "
    "2>/dev/null; then NULO=$((NULO+1)); fi; "
    "REL=$((REL+$(grep -o 'iframe+/local/"
    "descanso/fundo.html?g=[a-z]*' \"$F\" "
    "2>/dev/null | wc -l | tr -d ' '))); "
    "if [ -z \"$GRUPO\" ]; then "
    "GRUPO=$(grep -o 'iframe+/local/descanso/"
    "fundo.html?g=[a-z]*' \"$F\" 2>/dev/null | "
    "head -n 1 | sed 's/.*g=//'); fi; done; "
    "echo \"arquivos=$ARQ absoluto=$ABS "
    "puro=$PURO nulo=$NULO relativo=$REL "
    "grupo=${GRUPO:-nenhum}\"")
CATALOGO_LEITURA["descanso_estado"] = \
    _SCRIPT_DESCANSO_ESTADO

# v7.25.8 + v7.29.7: g=yasmin alterna
# yasmin1..yasmin6 a cada 60 s com crossfade;
# foto que falhar cai pro fundo do clima
# (nublado), clima que falhar cai pro nublado,
# nublado que falhar some (fundo preto do
# relogio) — nunca caixa de erro na tela.
_HTML_FUNDO = (
    "<!doctype html><html><head>"
    "<meta charset=utf-8><style>"
    "html,body{margin:0;height:100%;"
    "background:#000;overflow:hidden}"
    "img{position:absolute;inset:0;width:100%;"
    "height:100%;object-fit:cover;display:block;"
    "transition:opacity 1.5s ease}"
    "</style></head><body>"
    "<img id=a alt=''><img id=b alt=''>"
    "<script>"
    "var g=new URLSearchParams(location.search)"
    ".get('g');"
    "var A=document.getElementById('a'),"
    "B=document.getElementById('b');"
    "function reserva(img){"
    "img.onerror=function(){"
    "img.onerror=null;img.style.display='none'};"
    "img.src='nublado.jpg'}"
    "if(g=='yasmin'){"
    "var fotos=['yasmin1.jpg','yasmin2.jpg','yasmin3.jpg','yasmin4.jpg','yasmin5.jpg','yasmin6.jpg'],i=0,"
    "frente=A,tras=B;"
    "frente.onerror=function(){reserva(frente)};"
    "frente.src=fotos[0];tras.style.opacity=0;"
    "setInterval(function(){"
    "i=(i+1)%fotos.length;"
    "tras.style.display='block';"
    "tras.onerror=function(){reserva(tras)};"
    "tras.onload=function(){"
    "tras.style.opacity=1;frente.style.opacity=0;"
    "var t=frente;frente=tras;tras=t};"
    "tras.src=fotos[i]},60000);"
    "}else{"
    "if(['sol','nublado','chuva']"
    ".indexOf(g)<0)g='nublado';"
    "B.style.display='none';"
    "A.onerror=function(){reserva(A)};"
    "A.src=g+'.jpg';"
    "}"
    "</script></body></html>").encode("utf-8")


def _grupo_padrao_descanso(pasta=None):
    """Grupo atual guardado no PC (rodizio da
    Yasmin manda; clima usa o ultimo grupo).
    Sem pista: yasmin, a ordem vigente."""
    try:
        import json as _json
        caminho = os.path.join(
            pasta or PASTA_ULTRON,
            "casa_descanso_relogio.json")
        with open(caminho, encoding="utf-8") as f:
            estado = _json.load(f)
        if isinstance(estado, dict):
            if estado.get("fundo_conjunto") == \
                    "yasmin":
                return "yasmin"
            grupo = estado.get("fundo_grupo")
            if grupo in ("sol", "nublado",
                         "chuva"):
                return grupo
    except Exception:
        pass
    return "yasmin"


def estado_descanso(host, pasta=None,
                    executor=None):
    """Contagens do descanso na casa pelo
    terminal fechado (sem endereco/segredo) ou
    None se nao deu pra ler."""
    if not host or not os.path.exists(
            caminho_privada(pasta)):
        return None
    codigo, saida, _p = _rodar_ssh(
        host, CATALOGO_LEITURA["descanso_estado"],
        pasta, executor)
    if codigo != 0:
        return None
    estado = {}
    for par in saida.split():
        if "=" in par:
            chave, valor = par.split("=", 1)
            estado[chave] = valor
    for chave in ("arquivos", "absoluto", "puro",
                  "nulo", "relativo"):
        try:
            estado[chave] = int(estado.get(chave))
        except Exception:
            return None
    if estado.get("grupo") not in \
            _GRUPOS_DESCANSO + ("nenhum",):
        estado["grupo"] = "nenhum"
    return estado


def _resumo_estado_descanso(estado):
    if not estado:
        return "estado nao lido"
    return ("absoluto=%d puro=%d nulo=%d "
            "relativo=%d grupo=%s" % (
                estado["absoluto"], estado["puro"],
                estado["nulo"], estado["relativo"],
                estado["grupo"]))


def _descanso_sujo(estado):
    return bool(estado) and (
        estado["absoluto"] > 0
        or estado["puro"] > 0
        or estado["nulo"] > 0)


def reparar_descanso(host, pasta=None,
                     executor=None, padrao=None):
    """(mudou, texto_curto, estado_depois):
    varredura total do descanso pelo terminal
    fechado. Diario so quando muda."""
    import base64 as _b64
    if not host or not os.path.exists(
            caminho_privada(pasta)):
        return False, "", None
    script = _script_descanso(
        padrao=padrao
        or _grupo_padrao_descanso(pasta))
    comando = "sh -c '%s'" % script.replace(
        "'", "'\\''")
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor,
        entrada=_b64.b64encode(
            _HTML_FUNDO).decode())
    linha = (saida.splitlines()
             or ["sem resposta"])[0][:80]
    estado = estado_descanso(
        host, pasta=pasta, executor=executor)
    resumo = _resumo_estado_descanso(estado)
    if codigo == 0 and linha == "migrado":
        _diario("Descanso reparado",
                motivo="varredura total sem "
                       "endereco LAN absoluto/"
                       "nulo; core reiniciado; "
                + resumo)
        return True, (
            "Consertei o descanso da casa, "
            "Senhor: tirei o endereço velho da "
            "rede local e o fundo nulo da "
            "configuração (%s). A casa "
            "reiniciou rapidinho e o painel "
            "volta sozinho; recarrega que a "
            "caixa rosa some." % resumo), estado
    if codigo == 0 and linha in ("ja-relativo",
                                 "sem-achado"):
        return False, "", estado
    _diario("Descanso: reparo nao fechou",
            motivo=linha + "; " + resumo)
    return False, (
        "Tentei consertar o descanso da casa, "
        "Senhor, mas nao fechou (%s; %s) — "
        "nao fingi conserto." % (linha, resumo)
    ), estado


def migrar_descanso_relativo(host, pasta=None,
                             executor=None):
    """Texto curto ou '': reparo total do
    descanso pelo terminal (boot). Limpo =
    silencio."""
    _mudou, texto, _estado = reparar_descanso(
        host, pasta=pasta, executor=executor)
    return texto


# v7.29.7: auto-reparo no boot/vigia — detecta
# absoluto/puro/nulo, aplica a migracao sozinho
# UMA vez por episodio e avisa curto; ja
# relativo = silencio. Episodio guardado com
# assinatura+hora: mesmo problema nao martela
# (retry so se mudar a assinatura ou passar 1 h,
# ex. terminal fora do ar no boot).
ARQUIVO_EPISODIO_DESCANSO = \
    "descanso_reparo_estado.json"


def vigia_descanso(host, pasta=None, executor=None,
                   agora=None):
    """Texto curto ou '' (silencio se limpo ou
    episodio ja tratado)."""
    import json as _json
    import time as _time
    pasta = pasta or PASTA_ULTRON
    estado = estado_descanso(
        host, pasta=pasta, executor=executor)
    if estado is None:
        return ""
    caminho = os.path.join(
        pasta, ARQUIVO_EPISODIO_DESCANSO)
    if not _descanso_sujo(estado):
        try:
            if os.path.exists(caminho):
                os.remove(caminho)
        except Exception:
            pass
        return ""
    assinatura = _resumo_estado_descanso(estado)
    agora = _time.time() if agora is None \
        else float(agora)
    try:
        with open(caminho, encoding="utf-8") as f:
            episodio = _json.load(f)
    except Exception:
        episodio = {}
    if isinstance(episodio, dict) and \
            episodio.get("assinatura") == \
            assinatura and agora - float(
                episodio.get("quando") or 0) < 3600:
        return ""
    try:
        with open(caminho, "w",
                  encoding="utf-8") as f:
            _json.dump(
                {"assinatura": assinatura,
                 "quando": agora}, f)
    except Exception:
        pass
    _mudou, texto, _depois = reparar_descanso(
        host, pasta=pasta, executor=executor)
    return texto


# v7.25.6 + v7.29.7: descanso com fotos da
# Yasmin ou volta pro clima, com a mesma
# varredura total (absoluto/nulo nao sobrevivem
# a troca de grupo). Pelo terminal fechado, sem
# token da casa; backup antes, reinicia o core
# uma vez se mudou. Idempotente. Depois relê o
# estado (contagens) e confessa se sobrou sujo.
def _script_descanso_grupo(destino):
    return _script_descanso(destino=destino)


CATALOGO_ESCRITA["descanso_yasmin"] = \
    _script_descanso_grupo("yasmin")
CATALOGO_ESCRITA["descanso_clima"] = \
    _script_descanso_grupo("nublado")


def aplicar_descanso_grupo(host, grupo,
                           pasta=None, executor=None):
    """(ok, detalhe): aponta o descanso pra
    'yasmin' (rodizio das fotos) ou 'nublado'
    (clima; a vigia ajusta depois), varrendo
    absoluto/nulo junto. Detalhe traz as
    contagens relidas, sem endereco."""
    import base64 as _b64
    destino = ("yasmin" if grupo == "yasmin"
               else "nublado")
    if not host or not os.path.exists(
            caminho_privada(pasta)):
        return False, "sem chave do terminal da casa"
    comando = "sh -c '%s'" % (
        _script_descanso_grupo(destino).replace(
            "'", "'\\''"))
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor,
        entrada=_b64.b64encode(
            _HTML_FUNDO).decode())
    linha = (saida.splitlines()
             or ["sem resposta"])[0][:80]
    if codigo != 0 or linha not in ("aplicado",
                                    "ja-estava"):
        return False, linha
    estado = estado_descanso(
        host, pasta=pasta, executor=executor)
    resumo = _resumo_estado_descanso(estado)
    if _descanso_sujo(estado):
        _diario("Descanso " + destino,
                motivo="trocou mas sobrou sujo: "
                + resumo)
        return False, (
            "%s mas sobrou config velha (%s)"
            % (linha, resumo))
    _diario("Descanso " + destino,
            motivo="image_url g=" + destino
            + " pelo terminal; " + linha
            + "; " + resumo)
    return True, linha + " (" + resumo + ")"


CATALOGO_LEITURA["robo_estado"] = (
    "grep -l '" + MARCA_ROBO + "' "
    "\"$HOME/.bashrc\" \"$HOME/.profile\" "
    "2>/dev/null; test -f \"$HOME/.ultron_robo.sh\" "
    "&& echo robo-presente || echo robo-ausente")
CATALOGO_ESCRITA["robo_terminal"] = _script_robo()


def garantir_robo(host, pasta=None, executor=None,
                  anunciar_falha=False):
    """Robo presente? silencio. Resetou? reaplica
    pelo catalogo fechado e conta honesto."""
    if not host or not os.path.exists(
            caminho_privada(pasta)):
        return ("Ainda não tenho chave do terminal "
                "da casa, Senhor — robô não posto."
                if anunciar_falha else "")
    codigo, saida, _p = _rodar_ssh(
        host, CATALOGO_LEITURA["robo_estado"],
        pasta, executor)
    if codigo == 0 and "robo-presente" in saida:
        return ""
    if codigo != 0:
        return ("Não entrei no terminal da casa "
                "pra pôr o robô, Senhor (%s)."
                % (saida.splitlines()
                   or ["sem resposta"])[0][:120]
                if anunciar_falha else "")
    codigo, saida, _p = _rodar_ssh(
        host, CATALOGO_ESCRITA["robo_terminal"],
        pasta, executor)
    if codigo == 0 and "robo-aplicado" in saida:
        _diario("Robô verde no terminal da casa",
                motivo="catalogo fechado; reaplica "
                       "se o app resetar")
        return ("Pus o robô verde no terminal da "
                "casa, Senhor. Abre o Terminal que "
                "ele aparece; se o app resetar um "
                "dia, eu reaplico sozinho.")
    return ("Tentei pôr o robô no terminal e a "
            "casa recusou, Senhor: %s"
            % (saida.splitlines()
               or ["sem resposta"])[0][:120]
            if anunciar_falha else "")


def _pasta_chaves(pasta=None):
    return os.path.join(pasta or PASTA_ULTRON,
                        "terminal_casa")


def caminho_privada(pasta=None):
    return os.path.join(_pasta_chaves(pasta),
                        "id_ed25519")


def caminho_publica(pasta=None):
    return caminho_privada(pasta) + ".pub"


def _diario(titulo, motivo=""):
    try:
        import modo_vivo as _mv
        _mv.obter_modo_vivo().registrar(
            "terminal_casa", titulo, motivo=motivo,
            origem="casa")
    except Exception:
        pass


def gerar_chave(pasta=None, executor=None):
    """(ok, texto). Gera se nao existir; privada
    600, pasta 700. Nunca devolve a privada."""
    destino = _pasta_chaves(pasta)
    privada = caminho_privada(pasta)
    if os.path.exists(privada) and os.path.exists(
            caminho_publica(pasta)):
        return True, "ja_existia"
    try:
        os.makedirs(destino, mode=0o700, exist_ok=True)
        os.chmod(destino, 0o700)
    except Exception:
        return False, "sem_pasta"
    rodar = executor or subprocess.run
    try:
        resultado = rodar(
            ["ssh-keygen", "-t", "ed25519", "-N", "",
             "-C", "ultron-casa", "-f", privada],
            capture_output=True, text=True,
            timeout=30)
        if resultado.returncode != 0:
            return False, "ssh_keygen_falhou"
    except Exception:
        return False, "ssh_keygen_falhou"
    try:
        os.chmod(privada, 0o600)
        os.chmod(caminho_publica(pasta), 0o644)
    except Exception:
        pass
    _diario("Chave do terminal da casa gerada",
            motivo="privada so neste PC (600); "
                   "publica pra colar no app")
    return True, "gerada"


def chave_publica(pasta=None):
    try:
        with open(caminho_publica(pasta),
                  encoding="utf-8") as f:
            return f.read().strip()
    except Exception:
        return ""


def mostrar_publica_local(pasta=None, executor=None):
    """Dialogo SO na tela do PC com a chave
    PUBLICA + passo a passo. (ok, texto)"""
    ok, _estado = gerar_chave(pasta, executor=executor)
    publica = chave_publica(pasta)
    if not ok or not publica:
        return False, (
            "Não consegui gerar a chave aqui no PC, "
            "Senhor — nada foi aberto na casa. "
            "Confere se o ssh-keygen tá instalado e "
            "diz 'prepara chave do terminal da "
            "casa' de novo.")
    instrucoes = (
        "Na casa: Configurações → Apps → "
        "Terminal & SSH → Configuração → "
        "authorized_keys: cola a chave pública "
        "abaixo, Salvar e reiniciar o app. "
        "Depois diz 'testa terminal da casa'. "
        "Senha nenhuma vai por chat: a privada "
        "fica só aqui no PC.")
    try:
        from PyQt5.QtWidgets import (
            QApplication, QDialog, QHBoxLayout,
            QLabel, QLineEdit, QPushButton,
            QVBoxLayout)
        caixa = QDialog()
        caixa.setWindowTitle(
            "Chave do terminal da casa — só neste PC")
        caixa.setMinimumWidth(520)
        leiaute = QVBoxLayout(caixa)
        leiaute.addWidget(QLabel(instrucoes))
        leiaute.addWidget(QLabel("Chave pública:"))
        linha = QHBoxLayout()
        campo = QLineEdit(publica)
        campo.setReadOnly(True)
        botao = QPushButton("Copiar")
        botao.clicked.connect(
            lambda _=False:
            QApplication.clipboard().setText(publica))
        linha.addWidget(campo)
        linha.addWidget(botao)
        leiaute.addLayout(linha)
        fechar = QPushButton("Fechar")
        fechar.clicked.connect(caixa.accept)
        leiaute.addWidget(fechar)
        caixa.exec_()
        return True, (
            "Chave pronta, Senhor — mostrei só a "
            "pública aqui na tela do PC. Cola no "
            "authorized_keys do Terminal & SSH, "
            "salva, reinicia o app e diz 'testa "
            "terminal da casa'.")
    except Exception:
        return False, (
            "Chave gerada, Senhor, mas não consegui "
            "abrir a janelinha aqui no PC pra "
            "mostrar a pública. " + instrucoes)


def sanitizar_saida(texto):
    """Logs sem segredo: token/senha/url longa
    viram ***."""
    texto = str(texto or "")
    texto = re.sub(
        r"(?i)(token|password|senha|secret|api[_-]?key)"
        r"(\s*[:=]\s*)\S+", r"\1\2***", texto)
    texto = re.sub(r"([?&][A-Za-z_]+=)[^&\s]+",
                   r"\1***", texto)
    texto = re.sub(r"\b[A-Za-z0-9_\-]{40,}\b",
                   "***", texto)
    return texto[:2000]


def _rodar_ssh(host, comando, pasta=None,
               executor=None, entrada=None):
    """(codigo, saida_sanitizada, primeira_vez).
    Comando vem SO dos catalogos fechados.
    entrada (v7.15.1) vai pelo stdin do SSH —
    credencial nunca em argv/log/texto."""
    conhecida = os.path.join(_pasta_chaves(pasta),
                             "known_hosts")
    primeira = not (os.path.exists(conhecida)
                    and os.path.getsize(conhecida) > 0)
    argv = ["ssh", "-i", caminho_privada(pasta),
            "-p", str(PORTA_SSH),
            "-o", "BatchMode=yes",
            "-o", "ConnectTimeout=8",
            "-o", "StrictHostKeyChecking=accept-new",
            "-o", "UserKnownHostsFile=" + conhecida,
            "-o", "IdentitiesOnly=yes",
            "%s@%s" % (USUARIO_SSH, host), comando]
    rodar = executor or subprocess.run
    try:
        resultado = rodar(argv, capture_output=True,
                          text=True, timeout=TIMEOUT_S,
                          input=entrada)
    except subprocess.TimeoutExpired:
        return -1, "tempo esgotado", primeira
    except Exception:
        return -1, "ssh nao rodou neste PC", primeira
    saida = sanitizar_saida(
        (resultado.stdout or "")
        + (("\n" + resultado.stderr)
           if resultado.returncode != 0
           and resultado.stderr else ""))
    return resultado.returncode, saida.strip(), primeira


def ler_catalogo(host, chave, pasta=None,
                 executor=None):
    """Leitura fechada do catalogo (versao/espaco/
    logs): texto sanitizado ou '' se nao deu.
    v7.30.2: explorar a casa sem token usa isto."""
    comando = CATALOGO_LEITURA.get(str(chave or ""))
    if not host or not comando:
        return ""
    if not os.path.exists(caminho_privada(pasta)):
        return ""
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor)
    return saida if codigo == 0 else ""


def testar(host, pasta=None, executor=None,
           cliente=None):
    """'testa terminal da casa': leitura fechada
    + entidades/cameras pela API. Texto honesto."""
    if not os.path.exists(caminho_privada(pasta)):
        return (
            "Ainda não tenho chave do terminal da "
            "casa, Senhor. Diz 'prepara chave do "
            "terminal da casa' aqui na Conversa do "
            "PC que eu gero e mostro só a pública "
            "pra colar no app.")
    if not host:
        return ("Não sei o endereço da casa agora, "
                "Senhor — terminal não testado.")
    codigo, saida, primeira = _rodar_ssh(
        host, CATALOGO_LEITURA["versao"], pasta,
        executor)
    if codigo != 0:
        baixo = saida.lower()
        if "permission denied" in baixo:
            return (
                "A casa recusou minha chave, Senhor "
                "— ela ainda não tá instalada no "
                "app. Cola a pública no "
                "authorized_keys do Terminal & SSH "
                "('prepara chave do terminal da "
                "casa' mostra de novo), salva, "
                "reinicia o app e diz 'testa "
                "terminal da casa'.")
        if "host key" in baixo or \
                "remote host identification" in baixo:
            return (
                "Parei, Senhor: a identidade SSH da "
                "casa mudou desde a primeira vez. "
                "Não entro até o senhor confirmar "
                "que foi troca legítima do servidor.")
        return (
            "Não entrei no terminal da casa, "
            "Senhor (%s). Confere se o app "
            "Terminal & SSH tá ligado e diz "
            "'testa terminal da casa' de novo."
            % (saida.splitlines() or ["sem resposta"])[0][:120])
    linhas = ["Entrei no terminal da casa com "
              "chave, Senhor — só leitura."]
    if primeira:
        linhas.append(
            "Primeira vez: guardei a identidade "
            "SSH da casa; se ela mudar um dia, eu "
            "paro e aviso.")
    versao = [l for l in saida.splitlines()
              if "version" in l.lower()][:3]
    if versao:
        linhas.append("Versão: " + "; ".join(
            v.strip() for v in versao))
    codigo_e, espaco, _p = _rodar_ssh(
        host, CATALOGO_LEITURA["espaco"], pasta,
        executor)
    if codigo_e == 0 and espaco:
        linhas.append("Espaço: " + espaco.splitlines()[-1])
    codigo_l, logs, _p = _rodar_ssh(
        host, CATALOGO_LEITURA["logs"], pasta,
        executor)
    if codigo_l == 0:
        linhas.append(
            "Logs recentes lidos e sanitizados "
            "(%d linhas), sem segredo."
            % len(logs.splitlines()))
    if cliente is not None:
        try:
            ok_s, estados = cliente.estados()
            if ok_s:
                cameras = [e for e in estados or []
                           if str(e.get("entity_id")
                                  or "").startswith(
                                      "camera.")]
                linhas.append(
                    "Pela API: %d entidades, %d "
                    "câmeras (%s)." % (
                        len(estados or []),
                        len(cameras),
                        ", ".join(
                            str((c.get("attributes")
                                 or {}).get(
                                     "friendly_name")
                                or c.get("entity_id"))
                            for c in cameras)
                        or "nenhuma"))
        except Exception:
            pass
    _diario("Terminal da casa testado",
            motivo="SSH com chave, somente leitura"
                   + ("; primeira vez, host key "
                      "guardada" if primeira else ""))
    return "\n".join(linhas)


def executar_escrita(nome, host, confirmado=False,
                     pasta=None, executor=None):
    """Escrita SO catalogo fechado + sim. Nunca
    comando livre, nunca apagar sistema."""
    comando = CATALOGO_ESCRITA.get(str(nome or ""))
    if not comando:
        return ("Isso não tá no meu catálogo "
                "fechado do terminal, Senhor — "
                "comando livre eu não rodo.")
    if not confirmado:
        return ("Isso mexe na casa pelo terminal, "
                "Senhor. Diz 'sim' que eu faço e "
                "confiro.")
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor)
    _diario("Terminal da casa: escrita",
            motivo="%s com sim do Senhor; codigo %s"
                   % (nome, codigo))
    if codigo == 0:
        return "Feito pelo terminal da casa, Senhor (%s)." % nome
    return ("Tentei pelo terminal e a casa "
            "recusou, Senhor: %s"
            % (saida.splitlines() or ["sem resposta"])[0][:120])


def robo_console_servidor():
    """v7.15.5: Senhor quer o robo verde na tela
    fisica do servidor (console do HAOS), nao so
    no Terminal. Honesto: aquela tela e o console
    oficial do Home Assistant OS (banner + CLI
    'ha >'), sistema somente-leitura que volta ao
    original ao reiniciar/atualizar; nao ha caminho
    suportado pra trocar o banner sem mexer no SO
    da casa, e isso eu nao faco. O robo fica no
    Terminal & SSH (garantir_robo reaplica). Se um
    dia o HAOS permitir, entra pelo catalogo."""
    return ("Senhor, na tela fisica do servidor "
            "nao consigo por o robo de forma que "
            "fique: aquela e a tela oficial do "
            "sistema da casa, somente-leitura, e "
            "voltaria ao desenho original ao "
            "reiniciar. Nao vou mexer no sistema "
            "dela. O robo verde segue no Terminal "
            "da casa, e eu reaplico se resetar.")
