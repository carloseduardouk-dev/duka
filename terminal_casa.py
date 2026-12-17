# terminal_casa.py — Ultron v7.15.3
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
