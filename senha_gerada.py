# senha_gerada.py — Ultron v7.16.2
# Ordem do Senhor (17/12 22:08): "Deixa ele criar
# a senha e mascara ela vamos testar ele".
# Ultron gera senha forte pra conta nova (ex.:
# Tailscale), mostra SO mascarada, guarda no cofre
# local (senha_cofre, entrada por servico) e revela
# SO na tela do PC, com confirmacao dele na hora.
# Nunca Telegram/chat/log/print/Diario/correio.
# Tailscale entra por Google/Microsoft/GitHub/Apple
# (sem senha propria): a senha gerada serve pra conta
# do provedor que ele escolher ou pra onde ele pedir.
import re
import secrets
import string

_ALFABETO = (string.ascii_letters + string.digits
             + "!@#$%*-_=+")
TAMANHO_PADRAO = 20


def gerar(tamanho=TAMANHO_PADRAO, escolha=None):
    """Senha forte: maiuscula, minuscula, numero e
    simbolo garantidos, resto aleatorio seguro.
    escolha injetavel pros testes (fake)."""
    escolha = escolha or secrets.choice
    n = max(12, min(64, int(tamanho or TAMANHO_PADRAO)))
    obrigatorias = [escolha(string.ascii_uppercase),
                    escolha(string.ascii_lowercase),
                    escolha(string.digits),
                    escolha("!@#$%*-_=+")]
    resto = [escolha(_ALFABETO)
             for _ in range(n - len(obrigatorias))]
    senha = obrigatorias + resto
    # Embaralha com fonte segura (Fisher-Yates).
    for i in range(len(senha) - 1, 0, -1):
        j = secrets.randbelow(i + 1) \
            if escolha is secrets.choice else i
        senha[i], senha[j] = senha[j], senha[i]
    return "".join(senha)


def mascara(senha):
    """So bolinhas + tamanho. Nenhum caractere real,
    nem primeiro/ultimo."""
    return "•" * min(len(str(senha or "")), 24)


def _slug(servico):
    slug = re.sub(r"[^a-z0-9]+", "_",
                  str(servico or "conta").lower())
    return slug.strip("_") or "conta"


def criar_e_guardar(servico="tailscale", pasta=None,
                    tamanho=TAMANHO_PADRAO,
                    gerador=None, cofre=None):
    """Gera, guarda no cofre e devolve (ok, texto)
    com a senha SO mascarada. Se ja existe senha
    guardada pro servico, NAO troca sozinho: avisa
    mascarado e pede ordem explicita de trocar."""
    servico = _slug(servico)
    if cofre is None:
        import senha_cofre as cofre
    existente = ""
    try:
        existente = cofre.obter_segredo_conta(
            servico, pasta=pasta) or ""
    except Exception:
        existente = ""
    if existente:
        return False, (
            "Já tenho uma senha guardada pra %s, "
            "Senhor: %s (%d caracteres, no cofre). "
            "Não troco sozinho — se quiser outra, "
            "diz 'troca a senha do %s'."
            % (servico, mascara(existente),
               len(existente), servico))
    senha = (gerador or gerar)(tamanho)
    ok, onde = cofre.salvar_segredo_conta(
        servico, senha, pasta=pasta)
    if not ok:
        return False, (
            "Gerei a senha, Senhor, mas não consegui "
            "guardar no cofre — então não mostro nem "
            "uso, pra não perder. Confere o cofre e "
            "diz 'cria a senha do %s' de novo."
            % servico)
    return True, (
        "Senha criada e guardada no cofre, Senhor: "
        "%s (%d caracteres, %s). Só aparece na tela "
        "do PC quando o senhor confirmar — nunca "
        "pelo Telegram. Diz 'mostra a senha do %s' "
        "aqui no PC que eu abro a janelinha."
        % (mascara(senha), len(senha), onde, servico))


def trocar(servico="tailscale", pasta=None,
           tamanho=TAMANHO_PADRAO, gerador=None,
           cofre=None):
    """Troca explicita: gera outra e substitui no
    cofre. Texto so mascarado."""
    servico = _slug(servico)
    if cofre is None:
        import senha_cofre as cofre
    senha = (gerador or gerar)(tamanho)
    ok, onde = cofre.salvar_segredo_conta(
        servico, senha, pasta=pasta)
    if not ok:
        return False, (
            "Não consegui guardar a senha nova do "
            "%s no cofre, Senhor — a antiga continua "
            "valendo." % servico)
    return True, (
        "Senha do %s trocada e guardada, Senhor: "
        "%s (%d caracteres, %s). A antiga não vale "
        "mais aqui comigo."
        % (servico, mascara(senha), len(senha), onde))


def revelar_local(servico="tailscale", pasta=None,
                  origem="pc", confirmado=False,
                  cofre=None, dialogo=None):
    """Revela SO na tela do PC, com confirmacao.
    origem telegram/chat: recusa sem mostrar nada.
    dialogo(senha, servico) injetavel pros testes;
    padrao = janelinha Qt mascarada com botao
    mostrar/copiar, fecha sozinha."""
    servico = _slug(servico)
    if str(origem or "").lower() in (
            "telegram", "chat", "correio", "whatsapp"):
        return False, (
            "Senha eu não mando por aqui, Senhor — "
            "só na tela do PC. Diz 'mostra a senha "
            "do %s' na Conversa do PC que eu abro a "
            "janelinha lá." % servico)
    if not confirmado:
        return False, (
            "Posso mostrar a senha do %s aqui na "
            "tela do PC, Senhor? Confirma com 'sim, "
            "mostra a senha do %s' que eu abro a "
            "janelinha — ela não vai pra conversa, "
            "log nem print." % (servico, servico))
    if cofre is None:
        import senha_cofre as cofre
    senha = ""
    try:
        senha = cofre.obter_segredo_conta(
            servico, pasta=pasta) or ""
    except Exception:
        senha = ""
    if not senha:
        return False, (
            "Não tenho senha guardada pro %s, "
            "Senhor. Diz 'cria a senha do %s' que eu "
            "gero uma forte e guardo no cofre."
            % (servico, servico))
    mostrar = dialogo or _dialogo_qt
    try:
        ok = mostrar(senha, servico)
    except Exception:
        ok = False
    if not ok:
        return False, (
            "Não consegui abrir a janelinha aqui no "
            "PC, Senhor — a senha continua guardada "
            "e mascarada: %s." % mascara(senha))
    return True, (
        "Mostrei só na tela do PC, Senhor. Fecha a "
        "janelinha quando terminar — nada foi pra "
        "conversa nem pro Diário.")


def _dialogo_qt(senha, servico):
    """Janelinha local: campo mascarado, botao
    Mostrar/Esconder e Copiar. Sem log do valor."""
    from PyQt5.QtWidgets import (
        QApplication, QDialog, QHBoxLayout, QLabel,
        QLineEdit, QPushButton, QVBoxLayout)
    caixa = QDialog()
    caixa.setWindowTitle(
        "Senha do %s — só neste PC" % servico)
    caixa.setMinimumWidth(480)
    leiaute = QVBoxLayout(caixa)
    leiaute.addWidget(QLabel(
        "Senha guardada no cofre. Não compartilhe "
        "nem tire print."))
    linha = QHBoxLayout()
    campo = QLineEdit(senha)
    campo.setReadOnly(True)
    campo.setEchoMode(QLineEdit.Password)
    botao_mostrar = QPushButton("Mostrar")

    def _alternar(_=False):
        if campo.echoMode() == QLineEdit.Password:
            campo.setEchoMode(QLineEdit.Normal)
            botao_mostrar.setText("Esconder")
        else:
            campo.setEchoMode(QLineEdit.Password)
            botao_mostrar.setText("Mostrar")

    botao_mostrar.clicked.connect(_alternar)
    botao_copiar = QPushButton("Copiar")
    botao_copiar.clicked.connect(
        lambda _=False:
        QApplication.clipboard().setText(senha))
    linha.addWidget(campo)
    linha.addWidget(botao_mostrar)
    linha.addWidget(botao_copiar)
    leiaute.addLayout(linha)
    fechar = QPushButton("Fechar")
    fechar.clicked.connect(caixa.accept)
    leiaute.addWidget(fechar)
    caixa.exec_()
    campo.clear()
    return True


_SERVICOS = ("tailscale", "google", "microsoft",
             "github", "apple", "nabu casa",
             "home assistant", "casa")


def reconhecer(texto):
    """Pedido de senha gerada/mostrar/trocar, ou
    None. Pergunta/negacao nao executam."""
    bruto = str(texto or "").strip()
    if not bruto or len(bruto) > 200:
        return None
    import casa_ha as _casa
    t = _casa._sem_acento(bruto.lower())
    if "senha" not in t:
        return None
    servico = "conta"
    for nome in _SERVICOS:
        if nome in t:
            servico = nome
            break
    m = re.search(r"(\d{1,2})\s*(?:caracteres|letras)?",
                  t)
    tamanho = int(m.group(1)) if m and \
        12 <= int(m.group(1)) <= 64 else TAMANHO_PADRAO
    if re.search(r"\b(nao|nunca|nem)\b.*\b(cria|criar|"
                 r"gera|gerar|troca|trocar|mostra|"
                 r"mostrar)\b.*\bsenha\b", t):
        return {"tipo": "senha_gerada",
                "acao": "negado", "servico": servico}
    if re.search(r"\bsim\b.*\b(mostra|mostrar|revela|"
                 r"revelar)\b.*\bsenha\b", t):
        return {"tipo": "senha_gerada",
                "acao": "revelar", "servico": servico,
                "confirmado": True}
    if re.search(r"\b(mostra|mostrar|revela|revelar|"
                 r"qual|quero ver)\b.*\bsenha\b", t):
        return {"tipo": "senha_gerada",
                "acao": "revelar", "servico": servico,
                "confirmado": False}
    if re.search(r"\b(troca|trocar|muda|mudar|"
                 r"renova|renovar)\b.*\bsenha\b", t):
        return {"tipo": "senha_gerada",
                "acao": "trocar", "servico": servico,
                "tamanho": tamanho}
    if re.search(r"\b(cria|criar|gera|gerar|faz|"
                 r"fazer|inventa|inventar)\b.*"
                 r"\bsenha\b", t):
        return {"tipo": "senha_gerada",
                "acao": "criar", "servico": servico,
                "tamanho": tamanho}
    return None
