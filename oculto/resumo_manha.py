# resumo_manha.py
# Tela "Resumo da Manhã" (Ultron v6): o poder do OpenJarvis com a
# cara simples do Ultron. De manhã, em texto curto e direto: o que
# tem na agenda de hoje, os e-mails importantes, as tarefas e
# lembretes de hoje, os hábitos do dia e o clima de Itaguaí.
#
# Regras duras (Linux Mint / PyQt5):
# - 1 QScrollArea no app, so na Conversa (v6.7.6): o resumo cabe no painel de
#   840x540 (no máximo 6 linhas geradas, no máximo 5 e-mails e 4
#   itens na lista simples). Sem QComboBox, sem HTML <font> em
#   QPushButton, botões pequenos de 28 px, sem float no QPainter
#   (não há desenho manual aqui).
# - SEM VOZ: o resumo é só texto. Nada de microfone, nada de falar.
# - NUNCA pede senha do Google e NUNCA guarda senha: Gmail e Agenda
#   usam o OAuth do Google (credentials.json + token.json para o
#   Gmail, token_calendario.json para a Agenda). Sem configuração,
#   a tela mostra o passo a passo curto em vez de quebrar.
# - NUNCA inventa dados: o resumo gerado pelo Cérebro só resume o
#   que foi lido de verdade (agenda, e-mails, tarefas, hábitos,
#   clima). Sem Cérebro disponível, mostra a lista simples — nunca
#   inventa compromissos, e-mails ou tarefas.
# - Nenhum documento (CPF/RG) é guardado nem enviado ao Cérebro:
#   o prompt só leva títulos/assuntos e horários do dia.
import json
import threading
import urllib.request
from datetime import datetime, timedelta

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QApplication)
from PyQt5.QtCore import Qt, QObject, pyqtSignal

try:
    from memoria import saudacao_por_horario
except Exception:
    def saudacao_por_horario():
        hora = datetime.now().hour
        if hora < 12:
            return "Bom dia, Carlos!"
        if hora < 18:
            return "Boa tarde, Carlos!"
        return "Boa noite, Carlos!"

try:
    import gmail_organizar as gmail
except Exception:
    gmail = None

try:
    import calendario as agenda
except Exception:
    agenda = None

try:
    from organizar import carregar_itens, buscar_previsao, carregar_cidade
except Exception:
    carregar_itens = None
    buscar_previsao = None
    carregar_cidade = None

try:
    from habitos import carregar_habitos, HABITOS
except Exception:
    carregar_habitos = None
    HABITOS = []

DIAS_PT = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
           "sexta-feira", "sábado", "domingo"]
MESES_PT = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
            "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

PALAVRAS_IMPORTANTES = ("prazo", "boleto", "vencimento", "vence", "pagar",
                        "reunião", "reuniao", "consulta", "agendar")


def data_de_hoje_pt():
    """Data de hoje em português, sem depender do locale do sistema."""
    agora = datetime.now()
    return "%s, %d de %s de %d" % (
        DIAS_PT[agora.weekday()], agora.day, MESES_PT[agora.month - 1],
        agora.year)


def _parse_data(texto):
    """Lê uma data de item do Organizar: ISO, 'dd/mm hh:mm' ou 'dd/mm'."""
    texto = (texto or "").strip()
    if not texto:
        return None
    try:
        return datetime.fromisoformat(texto)
    except Exception:
        pass
    agora = datetime.now()
    for formato in ("%d/%m %H:%M", "%d/%m"):
        try:
            dt = datetime.strptime(texto, formato)
            return dt.replace(year=agora.year)
        except ValueError:
            continue
    return None


def _eh_de_hoje(item):
    """Tarefa/Lembrete vale para o resumo de hoje se: não feito e
    (sem data, com data de hoje, ou com data vencida)."""
    if not isinstance(item, dict) or item.get("feito"):
        return False
    dt = _parse_data(item.get("data") or "")
    if dt is None:
        # Sem data: vale se foi criado hoje (lembrete novo) ou se é
        # tarefa pendente (trabalho em aberto).
        if item.get("tipo") == "Tarefa":
            return True
        criado = _parse_data(item.get("criado") or "")
        return criado is not None and criado.date() == datetime.now().date()
    return dt.date() <= datetime.now().date()


def _email_importante(email):
    texto = ((email.get("assunto") or "") + " " +
             (email.get("resumo") or "")).lower()
    return any(p in texto for p in PALAVRAS_IMPORTANTES)


def coletar_dados_manha():
    """Lê agenda, Gmail, Organizar, hábitos e clima. Nunca estoura:
    cada fonte que falhar vira uma linha de aviso no resumo."""
    hoje = datetime.now().date()
    dados = {"eventos": [], "emails": [], "itens": [], "habitos": {},
             "clima": None, "avisos": []}

    # Agenda: só lista se já estiver autorizada — listar sem token
    # abriria o navegador do nada. Sem ela, vira aviso.
    if agenda is None:
        dados["avisos"].append("Agenda: módulo não encontrado.")
    else:
        estado, mensagem = agenda.status_calendario()
        if estado == "ok":
            eventos, erro = agenda.listar_eventos_hoje(8)
            if erro:
                dados["avisos"].append("Agenda: %s" % erro)
            else:
                dados["eventos"] = eventos
        elif estado == "sem_token":
            dados["avisos"].append("Agenda: falta autorizar (botão Conectar Agenda).")
        elif estado == "sem_credenciais":
            dados["avisos"].append("Agenda: falta o credentials.json (ver LEIA-ME).")
        else:
            dados["avisos"].append("Agenda: %s" % mensagem.split("\n")[0])

    # Gmail: mesmo cuidado — só lista se já estiver autorizado.
    if gmail is None:
        dados["avisos"].append("Gmail: módulo não encontrado.")
    else:
        estado, mensagem = gmail.status_gmail()
        if estado == "ok":
            emails, erro = gmail.listar_nao_lidos(8)
            if erro:
                dados["avisos"].append("Gmail: %s" % erro)
            else:
                dados["emails"] = emails
        elif estado == "sem_token":
            dados["avisos"].append("Gmail: falta autorizar (botão Conectar Gmail no Organizar).")
        elif estado == "sem_credenciais":
            dados["avisos"].append("Gmail: falta o credentials.json (ver LEIA-ME).")
        else:
            dados["avisos"].append("Gmail: %s" % mensagem.split("\n")[0])

    # Tarefas e lembretes de hoje (organizar.json).
    if carregar_itens is not None:
        try:
            dados["itens"] = [i for i in (carregar_itens() or [])
                              if _eh_de_hoje(i)][:6]
        except Exception:
            dados["avisos"].append("Organizar: não consegui ler as tarefas.")

    # Hábitos de hoje.
    if carregar_habitos is not None:
        try:
            dados["habitos"] = (carregar_habitos() or {}).get(hoje.isoformat(), {}) or {}
        except Exception:
            pass

    # Clima de Itaguaí (Open-Meteo, sem chave; sem internet, sem quebrar).
    if buscar_previsao is not None and carregar_cidade is not None:
        try:
            dados["clima"] = buscar_previsao(carregar_cidade())
        except Exception:
            dados["clima"] = None

    return dados


def texto_lista_simples(dados):
    """Resumo em lista simples, sem precisar do Cérebro. É o que o
    usuário vê antes de apertar 'Gerar resumo' — e o que fica se o
    Cérebro não estiver disponível."""
    linhas = []
    eventos = dados.get("eventos") or []
    if eventos:
        partes = []
        for ev in eventos[:4]:
            hora = (ev.get("hora") or "").strip()
            partes.append("%s %s" % (hora, ev.get("titulo", "")) if hora
                          else ev.get("titulo", ""))
        linhas.append("Agenda hoje: " + " · ".join(partes))
    else:
        linhas.append("Agenda hoje: nenhum compromisso.")

    emails = dados.get("emails") or []
    if emails:
        importantes = [e for e in emails if _email_importante(e)]
        outros = [e for e in emails if not _email_importante(e)]
        ordenados = (importantes + outros)[:5]
        partes = []
        for e in ordenados:
            marca = "! " if e in importantes else ""
            partes.append("%s%s" % (marca, (e.get("assunto") or "(sem assunto)").strip()))
        linhas.append("E-mails (%d não lidos): %s" % (len(emails), " · ".join(partes)))
    else:
        linhas.append("E-mails: nenhum não lido.")

    itens = dados.get("itens") or []
    if itens:
        partes = []
        for it in itens[:4]:
            tipo = it.get("tipo") or "Tarefa"
            partes.append("[%s] %s" % (tipo, (it.get("texto") or "").strip()))
        linhas.append("Para hoje: " + " · ".join(partes))
    else:
        linhas.append("Para hoje: nada pendente.")

    habitos = dados.get("habitos") or {}
    if HABITOS:
        partes = []
        for chave, nome, meta, _un in HABITOS:
            feito = int(habitos.get(chave, 0))
            partes.append("%s %d/%d" % (nome, feito, meta))
        linhas.append("Hábitos: " + " · ".join(partes))

    clima = dados.get("clima") or {}
    if clima and clima.get("temperatura") is not None:
        linhas.append("Itaguaí: %s°C, %s" % (
            clima.get("temperatura"), clima.get("condicao") or ""))
    else:
        linhas.append("Clima: sem conexão no momento.")
    return "\n".join(linhas)


def _prompt_resumo(dados):
    """Prompt curto para o Cérebro: só os dados lidos, com a ordem de
    resumir em no máximo 6 linhas e não inventar nada."""
    return (
        "Resuma o dia de hoje em no máximo 6 linhas curtas e diretas, "
        "em português, como o Ultron, morador do PC do Carlos. Use SÓ os dados "
        "abaixo — não invente compromissos, e-mails, tarefas ou horários. "
        "Se não houver nada numa parte, diga isso em uma linha.\n\n"
        + texto_lista_simples(dados)
    )


def gerar_resumo_com_cerebro(janela, dados):
    """Gera o resumo com o Cérebro que já existe (Automático: Groq ->
    Gemini -> Ollama, com o mesmo failover do chat). Devolve o texto
    pronto, ou uma frase começando com 'Erro' se não deu. Roda fora
    da thread da interface — quem chama usa thread."""
    try:
        from cerebro import resolver_provedor
        from groq import chamar_groq
        from gemini import (carregar_gemini_config, chamar_gemini,
                            MODELO_PADRAO as MODELO_GEMINI)
    except Exception as e:
        return "Erro: não consegui abrir o Cérebro (%s)." % e
    prompt = _prompt_resumo(dados)
    try:
        provedor, chave, modelo = resolver_provedor(janela)
    except Exception as e:
        return "Erro: não consegui escolher a IA (%s)." % e
    try:
        if provedor == "groq":
            resposta = chamar_groq(prompt, chave, modelo)
            if (resposta.startswith("Erro Groq:") and "limite" in resposta
                    and getattr(janela, "modo_cerebro", "auto") == "auto"):
                chave_gem = (getattr(janela, "chave_gemini", "")
                             or carregar_gemini_config().get("chave", ""))
                if chave_gem:
                    resposta = chamar_gemini(
                        prompt, chave_gem,
                        getattr(janela, "modelo_gemini", "") or MODELO_GEMINI)
            return resposta
        if provedor == "gemini":
            if not chave:
                return ("Erro: falta a chave do Gemini. Vai na aba Cérebro, "
                        "cria uma grátis no Google AI Studio e cola lá.")
            return chamar_gemini(prompt, chave, modelo)
        # Ollama local, mesmo endereço do chat.
        corpo = json.dumps({"model": modelo, "prompt": prompt,
                            "stream": False}).encode("utf-8")
        req = urllib.request.Request(
            "http://localhost:11434/api/generate", data=corpo,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            resultado = json.loads(resp.read().decode("utf-8"))
        return resultado.get("response", "Sem resposta do Ollama.")
    except Exception as e:
        return "Erro: não consegui gerar o resumo (%s)." % e


class _SinalResumo(QObject):
    resumo_pronto = pyqtSignal(str)


class TelaResumoManha(QWidget):
    """Tela do Resumo da Manhã. Cabe no painel 840x540 sem rolar:
    título + data + status + texto do resumo + 3 botões (28 px)."""

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self._dados = None
        self._texto_atual = ""
        self._gerando = False
        self._sinal = _SinalResumo()
        self._sinal.resumo_pronto.connect(self._mostrar_resumo_gerado)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(8)

        titulo = QLabel("Resumo da Manhã")
        titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 5}px; font-weight: bold;")
        layout.addWidget(titulo)

        self.lbl_data = QLabel("")
        self.lbl_data.setStyleSheet("color: #71717a;")
        self.lbl_data.setWordWrap(True)
        layout.addWidget(self.lbl_data)

        self.lbl_status = QLabel("Toque em Atualizar para ler agenda, e-mails e tarefas.")
        self.lbl_status.setStyleSheet("color: #71717a;")
        self.lbl_status.setWordWrap(True)
        layout.addWidget(self.lbl_status)

        self.lbl_resumo = QLabel("O resumo aparece aqui.")
        self.lbl_resumo.setWordWrap(True)
        self.lbl_resumo.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.lbl_resumo.setMinimumHeight(230)
        self.lbl_resumo.setStyleSheet(
            "background-color: #18191d; border: 1px solid #27272a; "
            "border-radius: 10px; padding: 10px 12px;")
        layout.addWidget(self.lbl_resumo)

        linha_botoes = QHBoxLayout()
        linha_botoes.setSpacing(6)
        estilo_botao = ("background-color: #18191d; color: #f4f4f5; "
                        "border: 1px solid #27272a; border-radius: 6px; "
                        "font-size: 12px; padding: 2px 8px;")
        self.btn_gerar = QPushButton("Gerar resumo")
        self.btn_gerar.setCursor(Qt.PointingHandCursor)
        self.btn_gerar.setFixedHeight(28)
        self.btn_gerar.setStyleSheet(estilo_botao)
        self.btn_gerar.clicked.connect(self._gerar_resumo)
        linha_botoes.addWidget(self.btn_gerar)

        self.btn_atualizar = QPushButton("Atualizar")
        self.btn_atualizar.setCursor(Qt.PointingHandCursor)
        self.btn_atualizar.setFixedHeight(28)
        self.btn_atualizar.setStyleSheet(estilo_botao)
        self.btn_atualizar.clicked.connect(self._atualizar)
        linha_botoes.addWidget(self.btn_atualizar)

        self.btn_copiar = QPushButton("Copiar resumo")
        self.btn_copiar.setCursor(Qt.PointingHandCursor)
        self.btn_copiar.setFixedHeight(28)
        self.btn_copiar.setStyleSheet(estilo_botao)
        self.btn_copiar.clicked.connect(self._copiar_resumo)
        linha_botoes.addWidget(self.btn_copiar)

        self.btn_conectar_agenda = QPushButton("Conectar Agenda")
        self.btn_conectar_agenda.setCursor(Qt.PointingHandCursor)
        self.btn_conectar_agenda.setFixedHeight(28)
        self.btn_conectar_agenda.setStyleSheet(estilo_botao)
        self.btn_conectar_agenda.clicked.connect(self._conectar_agenda)
        self.btn_conectar_agenda.hide()
        linha_botoes.addWidget(self.btn_conectar_agenda)
        linha_botoes.addStretch()
        layout.addLayout(linha_botoes)

        self.lbl_ajuda = QLabel("")
        self.lbl_ajuda.setStyleSheet("color: #71717a;")
        self.lbl_ajuda.setWordWrap(True)
        self.lbl_ajuda.hide()
        layout.addWidget(self.lbl_ajuda)

        layout.addStretch()
        self._atualizar_data()

    def _atualizar_data(self):
        try:
            self.lbl_data.setText("%s — %s" % (
                saudacao_por_horario(), data_de_hoje_pt()))
        except Exception:
            self.lbl_data.setText(data_de_hoje_pt())

    def _mostrar_texto(self, texto):
        self._texto_atual = texto or ""
        self.lbl_resumo.setText(self._texto_atual)

    def _atualizar(self):
        """Lê as fontes e mostra a lista simples na hora (sem IA)."""
        self._atualizar_data()
        self.lbl_status.setText("Lendo agenda, e-mails e tarefas...")
        QApplication.processEvents()
        try:
            self._dados = coletar_dados_manha()
        except Exception as e:
            self._dados = {"eventos": [], "emails": [], "itens": [],
                           "habitos": {}, "clima": None,
                           "avisos": ["Não consegui ler os dados: %s" % e]}
        self._mostrar_texto(texto_lista_simples(self._dados))
        avisos = self._dados.get("avisos") or []
        n_eventos = len(self._dados.get("eventos") or [])
        n_emails = len(self._dados.get("emails") or [])
        n_itens = len(self._dados.get("itens") or [])
        partes = ["%d compromisso(s) · %d e-mail(s) · %d item(ns) para hoje"
                  % (n_eventos, n_emails, n_itens)]
        if avisos:
            partes.append(avisos[0])
        self.lbl_status.setText(" · ".join(partes))
        # Agenda sem autorizar: mostra o botão de conectar e a ajuda curta.
        if agenda is not None:
            try:
                estado, _msg = agenda.status_calendario()
            except Exception:
                estado = "ok"
            self.btn_conectar_agenda.setVisible(estado == "sem_token")
            if estado in ("sem_credenciais", "sem_biblioteca"):
                self.lbl_ajuda.setText(
                    "Para ler a Agenda: ative a API do Google Calendar no "
                    "mesmo projeto do Gmail e use o mesmo credentials.json. "
                    "Passo a passo completo no LEIA-ME da v6.")
                self.lbl_ajuda.show()
            else:
                self.lbl_ajuda.hide()
        self.btn_gerar.setEnabled(True)
        self.btn_gerar.setText("Gerar resumo")

    def _gerar_resumo(self):
        """Gera o resumo com o Cérebro, em thread (não trava a tela).
        Sem dados e sem Cérebro, fica a lista simples — nunca inventa."""
        if self._gerando:
            return
        if self._dados is None:
            self._atualizar()
        if not (self._dados.get("eventos") or self._dados.get("emails")
                or self._dados.get("itens")):
            self.lbl_status.setText(
                "Nada para resumir hoje — sem compromissos, e-mails ou itens.")
            return
        self._gerando = True
        self.btn_gerar.setEnabled(False)
        self.btn_gerar.setText("Gerando...")
        self.lbl_status.setText("Gerando o resumo com o Cérebro...")
        janela = self.janela_principal
        dados = self._dados

        def _trabalhar():
            texto = gerar_resumo_com_cerebro(janela, dados)
            self._sinal.resumo_pronto.emit(texto)

        threading.Thread(target=_trabalhar, daemon=True).start()

    def _mostrar_resumo_gerado(self, texto):
        self._gerando = False
        self.btn_gerar.setEnabled(True)
        self.btn_gerar.setText("Gerar resumo")
        texto = (texto or "").strip()
        if not texto or texto.startswith("Erro"):
            # Cérebro fora: fica a lista simples e avisa o erro.
            self.lbl_status.setText(
                "%s Ficou a lista simples acima." % (texto or "Erro ao gerar."))
            return
        # No máximo 6 linhas: corta o resto sem inventar nada.
        linhas = [l for l in texto.splitlines() if l.strip()][:6]
        self._mostrar_texto("\n".join(linhas))
        self.lbl_status.setText("Resumo gerado pelo Cérebro.")

    def _copiar_resumo(self):
        try:
            QApplication.clipboard().setText(self._texto_atual)
            self.lbl_status.setText("Resumo copiado.")
        except Exception as e:
            self.lbl_status.setText("Não consegui copiar: %s" % e)

    def _conectar_agenda(self):
        """Autoriza a Agenda no navegador (OAuth) e atualiza o resumo."""
        if agenda is None:
            self.lbl_status.setText("Módulo da Agenda não encontrado.")
            return
        self.lbl_status.setText("Agenda: autorize no navegador...")
        _servico, erro = agenda.obter_servico_calendario()
        if erro:
            self.lbl_status.setText(erro)
            return
        self._atualizar()
