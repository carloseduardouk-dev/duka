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



# v7.25.5: fundo do descanso relativo sem
# depender do token da casa (travado no
# keyring; vigia da casa nem lia entidades).
# Pelo terminal fechado: poe fundo.html e
# troca image_url com IP da LAN por
# iframe+/local/... no storage do Lovelace,
# backup antes; mudou = reinicio rapido do
# core pra config nova valer (painel volta
# sozinho). Idempotente.
_SCRIPT_DESCANSO_RELATIVO = (
    "CFG=/config; [ -d \"$CFG\" ] || "
    "CFG=/homeassistant; "
    "mkdir -p \"$CFG/www/descanso\" || exit 5; "
    "base64 -d > \"$CFG/www/descanso/"
    "fundo.html.ultron-tmp\" || exit 6; "
    "mv \"$CFG/www/descanso/"
    "fundo.html.ultron-tmp\" "
    "\"$CFG/www/descanso/fundo.html\"; "
    "MUDOU=0; ACHOU=0; "
    "for F in \"$CFG\"/.storage/lovelace.*; do "
    "[ -f \"$F\" ] || continue; "
    "case \"$F\" in *.bak*) continue;; esac; "
    "grep -q 'local/descanso' \"$F\" "
    "2>/dev/null || continue; ACHOU=1; "
    "if grep -q 'iframe+/local/descanso' "
    "\"$F\" 2>/dev/null; then continue; fi; "
    "cp \"$F\" \"$F.bak-ultron-descanso\"; "
    "sed -i 's#https\\?://[^\" ]*/local/"
    "descanso/\\(sol\\|nublado\\|chuva\\)"
    "\\.jpg#iframe+/local/descanso/"
    "fundo.html?g=\\1#g' \"$F\"; "
    "grep -q 'iframe+/local/descanso' \"$F\" "
    "&& MUDOU=1; done; "
    "if [ \"$MUDOU\" = 1 ]; then "
    "ha core restart >/dev/null 2>&1; "
    "echo migrado; "
    "elif [ \"$ACHOU\" = 1 ]; then "
    "echo ja-relativo; else echo sem-achado; fi")
CATALOGO_ESCRITA["descanso_relativo"] = \
    _SCRIPT_DESCANSO_RELATIVO

# v7.25.8: g=yasmin alterna yasmin1..yasmin6 a
# cada 60 s com crossfade; foto que falhar cai
# pro fundo do clima (nublado), nunca tela preta.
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
    "if(g=='yasmin'){"
    "var fotos=['yasmin1.jpg','yasmin2.jpg','yasmin3.jpg','yasmin4.jpg','yasmin5.jpg','yasmin6.jpg'],i=0,"
    "frente=A,tras=B;"
    "frente.onerror=function(){"
    "frente.onerror=null;frente.src='nublado.jpg'};"
    "frente.src=fotos[0];tras.style.opacity=0;"
    "setInterval(function(){"
    "i=(i+1)%fotos.length;"
    "tras.onerror=function(){"
    "tras.onerror=null;tras.src='nublado.jpg'};"
    "tras.onload=function(){"
    "tras.style.opacity=1;frente.style.opacity=0;"
    "var t=frente;frente=tras;tras=t};"
    "tras.src=fotos[i]},60000);"
    "}else{"
    "if(['sol','nublado','chuva']"
    ".indexOf(g)<0)g='nublado';"
    "B.style.display='none';A.src=g+'.jpg';"
    "}"
    "</script></body></html>").encode("utf-8")


def migrar_descanso_relativo(host, pasta=None,
                             executor=None):
    """Texto curto ou '': migra o fundo do
    descanso pra relativo pelo terminal."""
    import base64 as _b64
    if not host or not os.path.exists(
            caminho_privada(pasta)):
        return ""
    comando = "sh -c '%s'" % (
        CATALOGO_ESCRITA["descanso_relativo"]
        .replace("'", "'\\''"))
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor,
        entrada=_b64.b64encode(
            _HTML_FUNDO).decode())
    if codigo == 0 and "migrado" in saida:
        _diario("Descanso relativo",
                motivo="image_url sem IP da LAN; "
                       "core reiniciado")
        return ("Fundo do descanso arrumado, "
                "Senhor: sem IP da rede local, "
                "funciona em casa e de fora. "
                "A casa reiniciou rapidinho e "
                "o painel volta sozinho.")
    return ""

# v7.25.6: descanso com fotos da Yasmin (ordem
# 20/12 19:03, so as duas por enquanto) ou volta
# pro clima. Pelo terminal fechado, sem token da
# casa: troca o g= do image_url no storage do
# Lovelace (backup antes), reinicia o core uma
# vez se mudou. Idempotente.
def _script_descanso_grupo(destino):
    return (
        "CFG=/config; [ -d \"$CFG\" ] || "
        "CFG=/homeassistant; "
        "MUDOU=0; ACHOU=0; JA=0; "
        "for F in \"$CFG\"/.storage/lovelace.*; do "
        "[ -f \"$F\" ] || continue; "
        "case \"$F\" in *.bak*) continue;; esac; "
        "grep -q 'local/descanso' \"$F\" "
        "2>/dev/null || continue; ACHOU=1; "
        "if grep -q 'fundo.html?g=" + destino + "' "
        "\"$F\" 2>/dev/null; then JA=1; continue; fi; "
        "cp \"$F\" \"$F.bak-ultron-descanso\"; "
        "sed -i 's#fundo\\.html?g="
        "\\(sol\\|nublado\\|chuva\\|yasmin\\)"
        "#fundo.html?g=" + destino + "#g; "
        "s#https\\?://[^\" ]*/local/descanso/"
        "\\(sol\\|nublado\\|chuva\\)\\.jpg"
        "#iframe+/local/descanso/fundo.html?g="
        + destino + "#g' \"$F\"; "
        "grep -q 'fundo.html?g=" + destino + "' "
        "\"$F\" && MUDOU=1; done; "
        "if [ \"$MUDOU\" = 1 ]; then "
        "ha core restart >/dev/null 2>&1; "
        "echo aplicado; "
        "elif [ \"$JA\" = 1 ]; then echo ja-estava; "
        "elif [ \"$ACHOU\" = 1 ]; then "
        "echo sem-troca; else echo sem-achado; fi")


CATALOGO_ESCRITA["descanso_yasmin"] = \
    _script_descanso_grupo("yasmin")
CATALOGO_ESCRITA["descanso_clima"] = \
    _script_descanso_grupo("nublado")


def aplicar_descanso_grupo(host, grupo,
                           pasta=None, executor=None):
    """(ok, detalhe): aponta o descanso pra
    'yasmin' (rodizio das fotos) ou 'nublado'
    (clima; a vigia ajusta depois)."""
    chave = ("descanso_yasmin" if grupo == "yasmin"
             else "descanso_clima")
    if not host or not os.path.exists(
            caminho_privada(pasta)):
        return False, "sem chave do terminal da casa"
    comando = "sh -c '%s'" % (
        CATALOGO_ESCRITA[chave].replace(
            "'", "'\\''"))
    codigo, saida, _p = _rodar_ssh(
        host, comando, pasta, executor)
    linha = (saida.splitlines()
             or ["sem resposta"])[0][:80]
    if codigo == 0 and linha in ("aplicado",
                                 "ja-estava"):
        _diario("Descanso " + grupo,
                motivo="image_url g=" + grupo
                + " pelo terminal; " + linha)
        return True, linha
    return False, linha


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
