# diario_ultron.py — Ultron v7.1.9 (tela Diario)
# v7.1.9: olhos na area de trabalho com nome claro e
# estado visivel (programa em foco ou olhar desviado
# em janela sensivel) + interruptor da atualizacao
# comum automatica (sem pedir sim; reinicio nunca).
# v6.9.9: aba Rede mostra o proprio PC identificado
# ("este computador, onde eu moro", sem Ignorar a casa) e
# a sub-aba Autoevolucao ganha o interruptor da sede de
# sabedoria + "Aprender algo novo agora" (freio: Muse).
# v6.9.4 (prints do Carlos): (1) 'Pensar em melhorias
# agora' conclui sempre — watchdog honesto, botao
# reabilita, resultado anunciado na Conversa (nao so
# no status da sub-aba); (2) linha de interruptores
# cortada dos dois lados reorganizada em DUAS linhas
# de botoes pequenos, rotulos com quebra de verdade
# (Ignored horizontal) e linhas longas elididas —
# nada vaza pela direita, sem rolagem.
# v6.9.3: interruptor do briefing da manha pelo
# correio na linha do correio (sub-aba Autoevolucao),
# com horario no rotulo; horario muda pelo chat
# ("briefing as 7:30").
# v6.9.1: interruptores dos olhos da tela e do clipboard
# inteligente na linha de presenca (mesma altura: o
# texto explicativo encurtou e o completo foi pro
# tooltip). Indicador tambem na pilula (entalho).
# v6.8.9: registro do diario nao vaza mais da caixinha
# (print do Carlos: texto cortado na vertical). Causa: 5
# cartoes com label wordWrap de ate ~3 linhas + guardrail
# de 4 linhas nao cabiam nos 540 px do painel e o layout
# espremia os cartoes abaixo da altura do texto. Agora
# cada registro e um cartao de altura FIXA (42 px) com
# titulo de 1 linha e detalhe de 1 linha, cortados com
# reticencias (QFontMetrics.elidedText) e texto completo
# no tooltip ao passar o mouse; guardrail resumido em
# 2 linhas (completo no tooltip); percepcao/resumo com
# altura fixa de 1-2 linhas. Sem rolagem nova.
# v6.8.4: rede mostra tipo/fabricante/modelo identificados
# pela descoberta mDNS/SSDP; "Varrer agora" tambem escuta
# anuncios (descoberta) e nomeia quem reconhecer.
# v6.8.2: campo de nomear aparelho da rede nao apaga mais o
# que o Carlos digita. Causa: o timer de 5s (e cada evento do
# Modo Vivo) chamava atualizar_tudo -> _atualizar_rede, que
# limpava o layout e recriava o QLineEdit vazio — texto e
# foco sumiam no meio da digitacao. Agora o rascunho fica
# guardado por MAC, a reconstrucao da lista e adiada enquanto
# o campo esta em edicao (com foco) e o texto digitado e
# reaplicado apos qualquer refresh; Enter/Nomear confirma,
# Esc cancela sem salvar. Sem timeout fechando editor.
# v6.7.11: interruptores do papel de parede por humor e dos
# olhos (webcam = percepcao, nao gravacao) na linha de
# controles, com o estado sempre visivel.
# v6.7.7: sub-aba Autoevolucao (interruptor, ideias pra proxima
# versao, limite honesto escrito) + resumo de desempenho medido.
# A casa do Modo Vivo: o que ele percebe, como ele esta
# (energia/humor), os controles do Carlos (interruptor,
# intensidade Calmo/Normal/Agitado, Pausar autonomia — controle,
# nao pedido de permissao) e o diario completo do que ele fez,
# quando e por que, com Desfazer/Restaurar por item, paginado
# sem barra de rolagem. Sub-aba Rede Wi-Fi: aparelhos da rede
# local, nomear/marcar conhecido/ignorar, historico de
# primeira/ultima vez.
#
# Regras do projeto: PyQt5, ZERO barra de rolagem, sem
# QComboBox, botoes pequenos (28 px), cor em QLabel (nada de
# HTML <font> em QPushButton — no Mint mostra o codigo literal).
import os
import threading
from datetime import datetime

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QStackedWidget, QLineEdit, QSizePolicy,
)
from PyQt5.QtCore import Qt, QEvent, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QFontMetrics

try:
    import modo_vivo
except Exception:
    modo_vivo = None
try:
    import rede_vigia
except Exception:
    rede_vigia = None

ESTILO_BOTAO = (
    "background-color: #27272a; color: #f4f4f5; border-radius: 6px; "
    "font-size: 11px; padding: 2px 8px;")
ESTILO_BOTAO_ATIVO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-weight: bold; font-size: 11px; padding: 2px 8px;")
ESTILO_CARTAO = (
    "QFrame { background-color: #18191d; border: 1px solid "
    "#27272a; border-radius: 10px; }")
ITENS_POR_PAGINA = 5
APARELHOS_POR_PAGINA = 3


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(ESTILO_BOTAO)
    return b


def _rotulo(texto, estilo="color: #a1a1aa; font-size: 11px; "
                          "border: none;", quebra=True):
    lbl = QLabel(texto)
    lbl.setWordWrap(quebra)
    # v6.9.4: sem isto o QLabel exige a largura da linha
    # inteira e o texto vaza/corta na direita.
    lbl.setSizePolicy(QSizePolicy.Ignored,
                      QSizePolicy.Preferred)
    lbl.setMinimumWidth(0)
    lbl.setStyleSheet(estilo)
    return lbl


def _limpar_layout(layout):
    while layout.count():
        item = layout.takeAt(0)
        if item.widget():
            item.widget().deleteLater()
        elif item.layout():
            _limpar_layout(item.layout())


class TelaDiarioUltron(QWidget):
    evento_modo_vivo = pyqtSignal(object)

    def __init__(self, parent=None, tamanho_padrao=13):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = parent
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        self.servico = None
        if modo_vivo is not None:
            try:
                self.servico = modo_vivo.obter_modo_vivo()
                self.servico.adicionar_ouvinte(
                    lambda ev: self.evento_modo_vivo.emit(ev))
            except Exception:
                self.servico = None
        self.evento_modo_vivo.connect(self._ao_evento)
        self._pagina_diario_atual = 0
        self._pagina_rede_atual = 0
        self._assinatura_diario = None
        # Rascunho do nome por MAC (v6.8.2): o texto digitado
        # sobrevive a refresh da lista ate confirmar/cancelar.
        self._rascunhos_rede = {}
        self._campos_rede = {}
        self._rede_refresh_pendente = False
        self._construir()
        self.atualizar_tudo()
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._timer.start(5000)

    # ================= construcao =================
    def _construir(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(6)

        linha_titulo = QHBoxLayout()
        linha_titulo.setSpacing(8)
        titulo = QLabel("Diário do Ultron")
        titulo.setStyleSheet(
            "font-size: %dpx; font-weight: bold; color: #a3e635;"
            % (self.tamanho_atual + 5))
        linha_titulo.addWidget(titulo)
        self.lbl_estado = _rotulo(
            "", "color: #a3e635; font-size: 11px; "
                "font-weight: bold; border: none;", quebra=False)
        linha_titulo.addWidget(self.lbl_estado)
        linha_titulo.addStretch()
        layout.addLayout(linha_titulo)

        # Controles: interruptor + pausar + intensidade.
        linha_controles = QHBoxLayout()
        linha_controles.setSpacing(6)
        self.btn_ligar = _botao("Modo Vivo: ligado")
        self.btn_ligar.clicked.connect(self._alternar_ligado)
        linha_controles.addWidget(self.btn_ligar)
        self.btn_pausar = _botao("Pausar autonomia")
        self.btn_pausar.clicked.connect(self._alternar_pausa)
        linha_controles.addWidget(self.btn_pausar)
        linha_controles.addWidget(_rotulo(
            "Ritmo:", "color: #a1a1aa; font-size: 11px; "
                      "border: none;", quebra=False))
        self.botoes_intensidade = {}
        for intensidade, rotulo in (("calmo", "Calmo"),
                                    ("normal", "Normal"),
                                    ("agitado", "Agitado")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, i=intensidade:
                self._definir_intensidade(i))
            linha_controles.addWidget(b)
            self.botoes_intensidade[intensidade] = b
        linha_controles.addStretch()
        layout.addLayout(linha_controles)

        # Presenca viva (v6.7.11): papel por humor + olhos.
        # v6.9.4 (print): 4 botoes + rotulo numa linha so
        # cortava dos dois lados. Agora DUAS linhas de
        # botoes pequenos, sem corte e sem rolagem.
        linha_presenca = QHBoxLayout()
        linha_presenca.setSpacing(6)
        self.btn_papel_humor = _botao("Papel por humor: ligado")
        self.btn_papel_humor.clicked.connect(
            self._alternar_papel_humor)
        linha_presenca.addWidget(self.btn_papel_humor)
        self.btn_olhos = _botao("Olhos webcam: abertos")
        self.btn_olhos.clicked.connect(self._alternar_olhos)
        linha_presenca.addWidget(self.btn_olhos)
        self.btn_atualizacao_auto = _botao(
            "Atualização automática: ligada")
        self.btn_atualizacao_auto.clicked.connect(
            self._alternar_atualizacao_auto)
        self.btn_atualizacao_auto.setToolTip(
            "Se aparecer atualização comum, confiro apt "
            "e Flatpak, instalo sem pedir 'sim' e aviso "
            "o que fiz. Reinício nunca sozinho: só aviso.")
        linha_presenca.addWidget(
            self.btn_atualizacao_auto)
        linha_presenca.addStretch()
        layout.addLayout(linha_presenca)
        linha_presenca2 = QHBoxLayout()
        linha_presenca2.setSpacing(6)
        self.btn_olhos_tela = _botao(
            "👁🖥 Olhos na área de trabalho: abertos")
        self.btn_olhos_tela.clicked.connect(
            self._alternar_olhos_tela)
        linha_presenca2.addWidget(self.btn_olhos_tela)
        self.btn_clipboard = _botao("Clipboard: ligado")
        self.btn_clipboard.clicked.connect(
            self._alternar_clipboard)
        linha_presenca2.addWidget(self.btn_clipboard)
        self.btn_apagar_rotina = _botao(
            "Apagar rotina aprendida")
        self.btn_apagar_rotina.clicked.connect(
            lambda: self._apagar_aprendizado("rotina"))
        linha_presenca2.addWidget(self.btn_apagar_rotina)
        self.btn_apagar_musica = _botao(
            "Apagar gosto musical")
        self.btn_apagar_musica.clicked.connect(
            lambda: self._apagar_aprendizado("musica"))
        linha_presenca2.addWidget(self.btn_apagar_musica)
        rotulo_presenca = _rotulo(
            "Percepção, não vigilância (detalhes no mouse).",
            "color: #a1a1aa; font-size: 11px; border: none;",
            quebra=False)
        rotulo_presenca.setToolTip(
            "Papel: imagens válidas de ~/Imagens, máx. "
            "4/dia, nunca de madrugada. Olhos (webcam): "
            "percebo quem entra/sai do quadro e cumprimento "
            "pelo nome — não gravo nem fotografo (foto só "
            "no Modo Vigia manual). Olhos na área de "
            "trabalho: percebo programa/janela em foco "
            "e comento com educação; título sensível "
            "(banco/senha/documento) é mascarado e nunca "
            "registrado; imagem da tela só capturo quando "
            "você pede ('o que você tá vendo?'), em "
            "arquivo temporário apagado depois. Clipboard "
            "inteligente: texto comum copiado vira oferta "
            "de traduzir/resumir/corrigir/explicar; comando "
            "de terminal copiado é reconhecido, explicado "
            "com o risco e só roda com o seu sim (nunca "
            "traduzido, nunca escondido); senha, chave, "
            "cartão ou documento copiado é ignorado por "
            "completo.")
        linha_presenca2.addWidget(rotulo_presenca)
        linha_presenca2.addStretch()
        layout.addLayout(linha_presenca2)

        self.lbl_percepcao = _rotulo("", quebra=False)
        self.lbl_percepcao.setFixedHeight(16)
        layout.addWidget(self.lbl_percepcao)
        self.lbl_desempenho = _rotulo(
            "", "color: #a3e635; font-size: 11px; border: none;",
            quebra=False)
        self.lbl_desempenho.setFixedHeight(16)
        layout.addWidget(self.lbl_desempenho)

        linha_subabas = QHBoxLayout()
        linha_subabas.setSpacing(6)
        self.botoes_subaba = {}
        self.subaba_atual = 0
        for rotulo, indice in (("O que eu fiz", 0),
                               ("Rede Wi-Fi", 1),
                               ("Autoevolução", 2)):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, i=indice: self.trocar_subaba(i))
            linha_subabas.addWidget(b)
            self.botoes_subaba[indice] = b
        linha_subabas.addStretch()
        layout.addLayout(linha_subabas)

        self.paginas = QStackedWidget()
        layout.addWidget(self.paginas, stretch=1)
        self.paginas.addWidget(self._pagina_diario())
        self.paginas.addWidget(self._pagina_rede())
        self.paginas.addWidget(self._pagina_autoevolucao())
        self.trocar_subaba(0)

    def trocar_subaba(self, indice):
        self.subaba_atual = indice
        self.paginas.setCurrentIndex(indice)
        for i, b in self.botoes_subaba.items():
            b.setStyleSheet(ESTILO_BOTAO_ATIVO if i == indice
                            else ESTILO_BOTAO)
        if indice == 1:
            self._atualizar_rede()
        elif indice == 2:
            self._atualizar_autoevolucao()
        else:
            self._atualizar_diario(forcar=True)

    def _pagina_diario(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(6)
        self.lbl_guardrail = _rotulo(
            "Regra dura: arquivo do sistema operacional não "
            "pode apagar. Território: sua home; o que tiro "
            "das suas pastas vai pra quarentena por 30 dias "
            "e dá pra restaurar aqui.")
        # Completo no tooltip; na tela, 2 linhas fixas pra
        # nao espremer os registros (v6.8.9).
        self.lbl_guardrail.setToolTip(
            "Controle total, com regra dura: arquivo do "
            "sistema operacional não pode apagar. Meu "
            "território é a sua home (cache e /tmp são a "
            "exceção pra limpeza); arquivo que tiro das suas "
            "pastas vai pra quarentena por 30 dias e dá pra "
            "restaurar aqui — lixeira antiga, que você já "
            "apagou, apago de vez pra liberar o espaço. "
            "Nunca fecho processo do sistema nem desligo o "
            "PC sozinho.")
        self.lbl_guardrail.setFixedHeight(28)
        lay.addWidget(self.lbl_guardrail)
        self.layout_diario = QVBoxLayout()
        self.layout_diario.setSpacing(4)
        lay.addLayout(self.layout_diario)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_diario_anterior = _botao("↑ Mais recentes")
        self.btn_diario_anterior.clicked.connect(
            lambda: self._paginar_diario(-1))
        linha.addWidget(self.btn_diario_anterior)
        self.btn_diario_proxima = _botao("↓ Mais antigas")
        self.btn_diario_proxima.clicked.connect(
            lambda: self._paginar_diario(1))
        linha.addWidget(self.btn_diario_proxima)
        self.lbl_pagina_diario = _rotulo("", quebra=False)
        linha.addWidget(self.lbl_pagina_diario)
        linha.addStretch()
        self.btn_resumo = _botao("O que fiz hoje?")
        self.btn_resumo.clicked.connect(self._mostrar_resumo)
        linha.addWidget(self.btn_resumo)
        lay.addLayout(linha)
        self.lbl_resumo = _rotulo("")
        self.lbl_resumo.setFixedHeight(28)
        lay.addWidget(self.lbl_resumo)
        lay.addStretch()
        return pagina

    def _pagina_autoevolucao(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(6)
        lay.addWidget(_rotulo(
            "1x por dia (ou quando você pedir 'pensa em como "
            "você pode melhorar' na Conversa) eu reviso meu "
            "Diário, memória, cérebros, PC e desempenho, penso "
            "em 3 ideias e escolho uma. Ajuste seguro do "
            "catálogo eu aplico sozinho e conto na Conversa."))
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_autoevolucao = _botao("Autoevolução: ligada")
        self.btn_autoevolucao.clicked.connect(
            self._alternar_autoevolucao)
        linha.addWidget(self.btn_autoevolucao)
        self.btn_pensar_melhoria = _botao(
            "Pensar em melhorias agora")
        self.btn_pensar_melhoria.clicked.connect(
            self._pensar_melhoria)
        linha.addWidget(self.btn_pensar_melhoria)
        linha.addStretch()
        lay.addLayout(linha)
        # Limite honesto, escrito na tela (v6.7.7).
        lay.addWidget(_rotulo(
            "Limite honesto: eu me ajusto sozinho no que é "
            "seguro, mas não reescrevo meu próprio código — "
            "ideia de código novo fica guardada aqui em "
            "'Ideias pra próxima versão', pra vir numa versão "
            "nova sem eu me quebrar."))
        # Reflexao noturna + regras aprendidas (v6.7.13):
        # interruptor e regras visiveis (arquivo editavel).
        linha_reflexao = QHBoxLayout()
        linha_reflexao.setSpacing(6)
        self.btn_reflexao = _botao("Reflexão noturna: ligada")
        self.btn_reflexao.clicked.connect(
            self._alternar_reflexao)
        linha_reflexao.addWidget(self.btn_reflexao)
        # Caixa de correio Muse<->Ultron (v6.7.15).
        self.btn_correio = _botao("Correio com a Muse: ligado")
        self.btn_correio.clicked.connect(
            self._alternar_correio)
        linha_reflexao.addWidget(self.btn_correio)
        linha_reflexao.addStretch()
        lay.addLayout(linha_reflexao)
        linha_briefing = QHBoxLayout()
        linha_briefing.setSpacing(6)
        # Briefing da manha pelo correio (v6.9.3).
        self.btn_briefing = _botao("Briefing: ligado 07:00")
        self.btn_briefing.setToolTip(
            "Briefing da manhã URGENTE/RESPONDER/AGENDA "
            "que a Muse deixa no correio: apresento na "
            "Conversa no horário, sem repetir e sem "
            "inventar item. Horário pelo chat: "
            "'briefing às 7:30'. Comando 'briefing' "
            "mostra o último.")
        self.btn_briefing.clicked.connect(
            self._alternar_briefing)
        linha_briefing.addWidget(self.btn_briefing)
        # Sede de sabedoria (v6.9.9): interruptor + aprender
        # agora, botoes pequenos na mesma linha.
        self.btn_sede = _botao("Sede de sabedoria: ligada")
        self.btn_sede.setToolTip(
            "Todo dia escolho um assunto do seu mundo, "
            "pesquiso, guardo o fato com a fonte e conto na "
            "Conversa. O freio é a Muse: regra de "
            "comportamento só vale com a aprovação dela "
            "na carta.")
        self.btn_sede.clicked.connect(self._alternar_sede)
        linha_briefing.addWidget(self.btn_sede)
        self.btn_aprender = _botao("Aprender algo novo agora")
        self.btn_aprender.clicked.connect(self._aprender_agora)
        linha_briefing.addWidget(self.btn_aprender)
        linha_briefing.addStretch()
        lay.addLayout(linha_briefing)
        self.lbl_regras = _rotulo("")
        lay.addWidget(self.lbl_regras)
        self.lbl_ideias_proxima = _rotulo("")
        lay.addWidget(self.lbl_ideias_proxima)
        linha_revisao = QHBoxLayout()
        linha_revisao.setSpacing(6)
        self.btn_revisar_antigas = _botao(
            "Revisar versões antigas")
        self.btn_revisar_antigas.clicked.connect(
            self._revisar_antigas)
        linha_revisao.addWidget(self.btn_revisar_antigas)
        linha_revisao.addStretch()
        lay.addLayout(linha_revisao)
        self.lbl_caderno_evolucao = _rotulo("")
        lay.addWidget(self.lbl_caderno_evolucao)
        self.lbl_autoevolucao_status = _rotulo("")
        lay.addWidget(self.lbl_autoevolucao_status)
        lay.addStretch()
        return pagina

    def _revisar_antigas(self):
        try:
            import revisao_evolucao as _rev
            texto = _rev.revisar(servico=self.servico)
            self.lbl_autoevolucao_status.setText(texto)
            self.lbl_caderno_evolucao.setText(
                _rev.texto_caderno())
        except Exception:
            self.lbl_autoevolucao_status.setText(
                "Tropecei revisando as versões antigas, "
                "Carlos — sem fingir revisão.")
        self._atualizar_autoevolucao()

    def _alternar_autoevolucao(self):
        if self.servico is None:
            return
        ligada = not self.servico.estado.get("autoevolucao", True)
        mensagem = self.servico.definir_autoevolucao(ligada)
        self.lbl_autoevolucao_status.setText(mensagem)
        self._atualizar_autoevolucao()

    def _alternar_reflexao(self):
        if self.servico is None:
            return
        ligada = not self.servico.estado.get("reflexao", True)
        mensagem = self.servico.definir_reflexao(ligada)
        self.lbl_autoevolucao_status.setText(mensagem)
        self._atualizar_autoevolucao()

    def _alternar_briefing(self):
        if self.servico is None:
            return
        try:
            import briefing
            ligado = briefing.carregar_estado(
                self.servico.motor.pasta_dados)["ligado"]
        except Exception:
            ligado = True
        mensagem = self.servico.definir_briefing(
            not ligado)
        self.lbl_autoevolucao_status.setText(mensagem)
        self._atualizar_autoevolucao()

    def _alternar_sede(self):
        if self.servico is None:
            return
        ligada = not self.servico.estado.get(
            "sede_sabedoria", True)
        mensagem = self.servico.definir_sede_sabedoria(ligada)
        self.lbl_autoevolucao_status.setText(mensagem)
        self._atualizar_autoevolucao()

    def _aprender_agora(self):
        # Sede manual (v6.9.9): thread + watchdog como o
        # "Pensar em melhorias", resultado na Conversa.
        if self.servico is None:
            self.lbl_autoevolucao_status.setText(
                "Modo Vivo não carregou — não consegui "
                "aprender agora.")
            return
        if getattr(self, "_aprendendo", False):
            return
        self._aprendendo = True
        self.btn_aprender.setEnabled(False)
        self.lbl_autoevolucao_status.setText(
            "Sede de sabedoria: escolhendo um assunto e "
            "pesquisando...")

        def _rodar():
            try:
                resultado = self.servico.aprender_agora(
                    origem="manual")
                texto = resultado.get("texto", "") or (
                    "Não consegui aprender agora, Carlos.")
            except Exception as exc:
                texto = ("Tropecei aprendendo agora, "
                         "Carlos: %s" % exc)
            self.evento_modo_vivo.emit(
                {"tipo": "sabedoria_pronta", "texto": texto})

        threading.Thread(target=_rodar, daemon=True).start()

    def _alternar_correio(self):
        if self.servico is None:
            return
        ligada = not self.servico.estado.get("correio", True)
        mensagem = self.servico.definir_correio(ligada)
        self.lbl_autoevolucao_status.setText(mensagem)
        self._atualizar_autoevolucao()

    def _pensar_melhoria(self):
        # v6.9.4 (print): conclui sempre. A rodada tem
        # timeout proprio no cerebro (autoevolucao.py) e
        # aqui um watchdog de 75 s: se nada voltar, avisa
        # honesto na Conversa e reabilita o botao — nunca
        # fica "Pensando..." pra sempre.
        if self.servico is None:
            self.lbl_autoevolucao_status.setText(
                "Modo Vivo não carregou — não consegui "
                "pensar em melhorias agora.")
            return
        if getattr(self, "_pensando_melhoria", False):
            return
        self._pensando_melhoria = True
        self._geracao_melhoria = getattr(
            self, "_geracao_melhoria", 0) + 1
        geracao = self._geracao_melhoria
        self.btn_pensar_melhoria.setEnabled(False)
        self.lbl_autoevolucao_status.setText(
            "Pensando em 3 ideias de melhoria...")

        def _watchdog():
            if geracao != getattr(self, "_geracao_melhoria", 0):
                return
            if not getattr(self, "_pensando_melhoria", False):
                return
            self._pensando_melhoria = False
            self.btn_pensar_melhoria.setEnabled(True)
            texto = ("Demorei demais pensando em melhorias "
                     "e parei por aqui, Carlos — nada foi "
                     "aplicado. Tenta de novo que eu gero "
                     "localmente do Diário e do PC.")
            self.lbl_autoevolucao_status.setText(texto)
            self._anunciar_conversa(texto)

        QTimer.singleShot(75000, _watchdog)

        def _rodar():
            try:
                resultado = self.servico.autoevoluir(
                    origem="manual")
                texto = resultado.get("resposta", "") or (
                    "Pensei, mas não sobrou ideia "
                    "aproveitável agora, Carlos.")
            except Exception as exc:
                texto = ("Não consegui pensar em melhorias "
                         "agora, Carlos: %s" % exc)
            # Volta pra UI pelo sinal que ja existe.
            self.evento_modo_vivo.emit(
                {"tipo": "autoevolucao_pronta",
                 "texto": texto, "geracao": geracao})

        threading.Thread(target=_rodar, daemon=True).start()

    def _anunciar_conversa(self, texto):
        janela = getattr(self, "janela_principal", None)
        enviar = getattr(janela, "enviar_resposta_sistema",
                         None)
        if callable(enviar) and texto:
            try:
                enviar(texto)
            except Exception:
                pass

    def _atualizar_autoevolucao(self):
        if self.servico is None:
            return
        ligada = bool(self.servico.estado.get(
            "autoevolucao", True))
        self.btn_autoevolucao.setText(
            "Autoevolução: ligada" if ligada
            else "Autoevolução: desligada")
        self.btn_autoevolucao.setStyleSheet(
            ESTILO_BOTAO_ATIVO if ligada else ESTILO_BOTAO)
        reflexao_ligada = bool(self.servico.estado.get(
            "reflexao", True))
        self.btn_reflexao.setText(
            "Reflexão noturna: ligada" if reflexao_ligada
            else "Reflexão noturna: desligada")
        self.btn_reflexao.setStyleSheet(
            ESTILO_BOTAO_ATIVO if reflexao_ligada
            else ESTILO_BOTAO)
        correio_ligado = bool(self.servico.estado.get(
            "correio", True))
        self.btn_correio.setText(
            "Correio com a Muse: ligado" if correio_ligado
            else "Correio com a Muse: desligado")
        self.btn_correio.setStyleSheet(
            ESTILO_BOTAO_ATIVO if correio_ligado
            else ESTILO_BOTAO)
        try:
            import briefing
            estado_briefing = briefing.carregar_estado(
                self.servico.motor.pasta_dados)
            briefing_ligado = estado_briefing["ligado"]
            self.btn_briefing.setText(
                "Briefing: ligado %s"
                % estado_briefing["horario"]
                if briefing_ligado
                else "Briefing: desligado")
            self.btn_briefing.setStyleSheet(
                ESTILO_BOTAO_ATIVO if briefing_ligado
                else ESTILO_BOTAO)
        except Exception:
            pass
        sede_ligada = bool(self.servico.estado.get(
            "sede_sabedoria", True))
        self.btn_sede.setText(
            "Sede de sabedoria: ligada" if sede_ligada
            else "Sede de sabedoria: desligada")
        self.btn_sede.setStyleSheet(
            ESTILO_BOTAO_ATIVO if sede_ligada else ESTILO_BOTAO)
        try:
            import regras_aprendidas
            regras = regras_aprendidas.carregar_regras(
                self.servico.motor.pasta_dados)
        except Exception:
            regras = []
        if regras:
            self.lbl_regras.setText(
                "Regras aprendidas (%d, em "
                "regras_aprendidas.txt — editável):\n%s" % (
                    len(regras), "\n".join(
                        "• %s" % r for r in regras[-4:])))
        else:
            self.lbl_regras.setText(
                "Regras aprendidas: nenhuma ainda. Me corrija "
                "na Conversa que eu anoto e obedeço.")
        try:
            import autoevolucao
            ideias = autoevolucao.carregar_ideias(
                self.servico.motor.pasta_dados)
        except Exception:
            ideias = []
        if ideias:
            self.lbl_ideias_proxima.setText(
                "Ideias pra próxima versão (%d, guardadas — "
                "não aplicadas):\n%s" % (
                    len(ideias), "\n".join(
                        "• %s" % i.get("titulo", "")
                        for i in ideias[-5:])))
        else:
            self.lbl_ideias_proxima.setText(
                "Ideias pra próxima versão: nenhuma guardada "
                "ainda.")

    def _pagina_rede(self):
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lay.setContentsMargins(0, 4, 0, 0)
        lay.setSpacing(6)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_vigia_rede = _botao(
            "Descoberta própria: pausada")
        self.btn_vigia_rede.clicked.connect(
            self._alternar_vigia_rede)
        linha.addWidget(self.btn_vigia_rede)
        self.btn_varrer = _botao("Varrer agora")
        self.btn_varrer.clicked.connect(self._varrer_agora)
        linha.addWidget(self.btn_varrer)
        linha.addStretch()
        lay.addLayout(linha)
        lay.addWidget(_rotulo(
            "Descoberta própria pausada: quem descobre "
            "aparelho é o assistente da casa e eu só leio "
            "o que ele já tem. Retomar/varrer pede "
            "confirmação e só escuta o que o aparelho "
            "anuncia na rede de casa. Não expulso "
            "ninguém — isso é no roteador."))
        self.layout_rede = QVBoxLayout()
        self.layout_rede.setSpacing(4)
        lay.addLayout(self.layout_rede)
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_rede_anterior = _botao("↑ Anterior")
        self.btn_rede_anterior.clicked.connect(
            lambda: self._paginar_rede(-1))
        linha_pag.addWidget(self.btn_rede_anterior)
        self.btn_rede_proxima = _botao("↓ Próxima")
        self.btn_rede_proxima.clicked.connect(
            lambda: self._paginar_rede(1))
        linha_pag.addWidget(self.btn_rede_proxima)
        self.lbl_pagina_rede = _rotulo("", quebra=False)
        linha_pag.addWidget(self.lbl_pagina_rede)
        linha_pag.addStretch()
        lay.addLayout(linha_pag)
        lay.addStretch()
        return pagina

    # ================= controles =================
    def _alternar_ligado(self):
        if self.servico is None:
            return
        if self.servico.estado["ligado"]:
            self.servico.desligar()
        else:
            self.servico.ligar()
        self.atualizar_tudo()

    def _alternar_pausa(self):
        if self.servico is None:
            return
        if self.servico.estado["pausado"]:
            self.servico.retomar()
        else:
            self.servico.pausar()
        self.atualizar_tudo()

    def _alternar_papel_humor(self):
        if self.servico is None:
            return
        try:
            import papel_parede
            ligada = not papel_parede.rotacao_ligada()
        except Exception:
            return
        self.servico.definir_papel_humor(ligada)
        self.atualizar_tudo()

    def _alternar_olhos(self):
        if self.servico is None:
            return
        self.servico.definir_olhos(
            not self.servico.estado.get("olhos_abertos", True))
        self.atualizar_tudo()

    def _alternar_olhos_tela(self):
        if self.servico is None:
            return
        self.servico.definir_olhos_tela(
            not self.servico.estado.get("olhos_tela", True))
        self.atualizar_tudo()

    def _alternar_atualizacao_auto(self):
        if self.servico is None:
            return
        self.servico.definir_atualizacao_pc_automatica(
            not self.servico.estado.get(
                "atualizacao_pc_automatica", True))
        self.atualizar_tudo()

    def _alternar_clipboard(self):
        if self.servico is None:
            return
        self.servico.definir_clipboard(
            not self.servico.estado.get(
                "clipboard_inteligente", True))
        self.atualizar_tudo()

    def _definir_intensidade(self, intensidade):
        if self.servico is None:
            return
        self.servico.definir_intensidade(intensidade)
        self.atualizar_tudo()

    def _alternar_vigia_rede(self):
        if self.servico is None:
            return
        ligada = bool(
            self.servico.estado.get("vigia_rede"))
        if not ligada and not getattr(
                self, "_descoberta_confirmando",
                False):
            self._descoberta_confirmando = True
            self.btn_vigia_rede.setText(
                "Retomar descoberta? Toca de novo")
            return
        self._descoberta_confirmando = False
        self.servico.definir_vigia_rede(not ligada)
        self.atualizar_tudo()

    def _varrer_agora(self):
        if self.servico is None:
            return
        try:
            import casa_ha as _ha
            pausada = _ha.descoberta_propria_pausada()
        except Exception:
            pausada = True
        if pausada and not getattr(
                self, "_varrer_confirmando", False):
            self._varrer_confirmando = True
            self.btn_varrer.setText(
                "Varrer 1x? Toca de novo")
            self.lbl_pagina_rede.setText(
                "descoberta pausada — confirma pra "
                "procurar uma vez")
            return
        self._varrer_confirmando = False
        import threading
        threading.Thread(
            target=self._varrer_thread, daemon=True).start()
        self.lbl_pagina_rede.setText("varrendo a rede local...")

    def _varrer_thread(self):
        try:
            self.servico.varrer_rede_agora(
                manual=True)
        except Exception:
            pass
        # Descoberta mDNS/SSDP junto (v6.8.4): identifica e
        # nomeia; aparelho novo avisa na Conversa.
        try:
            self.servico.descobrir_aparelhos(
                origem="manual_confirmado",
                anunciar=True)
        except Exception:
            pass

    def _mostrar_resumo(self):
        if self.servico is None:
            return
        self.lbl_resumo.setText(
            self.servico.motor.resumo_hoje())

    # ================= atualizacao =================
    def ao_entrar(self):
        self.atualizar_tudo()

    def ao_sair(self):
        pass

    def _tick(self):
        if self.isVisible():
            self.atualizar_tudo()

    def _ao_evento(self, evento):
        if isinstance(evento, dict) and evento.get("tipo") == \
                "autoevolucao_pronta":
            # Resultado velho (watchdog ja avisou) nao
            # anuncia duas vezes.
            if evento.get("geracao") is not None and \
                    evento.get("geracao") != getattr(
                        self, "_geracao_melhoria", None):
                pass
            elif getattr(self, "_pensando_melhoria", False):
                self._pensando_melhoria = False
                self.btn_pensar_melhoria.setEnabled(True)
                texto = evento.get("texto", "")
                self.lbl_autoevolucao_status.setText(texto)
                # v6.9.4: anuncia na Conversa, nao so aqui.
                self._anunciar_conversa(texto)
                self._assinatura_diario = None
        if isinstance(evento, dict) and evento.get("tipo") == \
                "sabedoria_pronta" \
                and getattr(self, "_aprendendo", False):
            self._aprendendo = False
            self.btn_aprender.setEnabled(True)
            texto = evento.get("texto", "")
            self.lbl_autoevolucao_status.setText(texto)
            self._anunciar_conversa(texto)
        self.atualizar_tudo()

    def atualizar_tudo(self):
        if self.servico is None:
            self.lbl_estado.setText("Modo Vivo não carregou")
            return
        estado = self.servico.estado
        if not estado["ligado"]:
            texto_estado = "● desligado"
        elif estado["pausado"]:
            texto_estado = "● pausado (não estou mexendo)"
        else:
            texto_estado = "● vivo e cuidando da casa"
        self.lbl_estado.setText(
            "%s · humor %s · energia %d" % (
                texto_estado, estado.get("humor", ""),
                estado.get("energia", 0)))
        self.btn_ligar.setText(
            "Modo Vivo: ligado" if estado["ligado"]
            else "Modo Vivo: desligado")
        self.btn_ligar.setStyleSheet(
            ESTILO_BOTAO_ATIVO if estado["ligado"]
            else ESTILO_BOTAO)
        self.btn_pausar.setText(
            "Voltar a mexer" if estado["pausado"]
            else "Pausar autonomia")
        self.btn_pausar.setStyleSheet(
            ESTILO_BOTAO_ATIVO if estado["pausado"]
            else ESTILO_BOTAO)
        for intensidade, b in self.botoes_intensidade.items():
            b.setStyleSheet(
                ESTILO_BOTAO_ATIVO
                if estado["intensidade"] == intensidade
                else ESTILO_BOTAO)
        if not getattr(self,
                       "_descoberta_confirmando",
                       False):
            self.btn_vigia_rede.setText(
                "Descoberta própria: ligada"
                if estado.get("vigia_rede")
                else "Descoberta própria: pausada")
        if not getattr(self, "_varrer_confirmando",
                       False):
            self.btn_varrer.setText("Varrer agora")
        self.btn_vigia_rede.setStyleSheet(
            ESTILO_BOTAO_ATIVO if estado.get("vigia_rede")
            else ESTILO_BOTAO)
        try:
            import papel_parede
            papel_ligado = papel_parede.rotacao_ligada()
        except Exception:
            papel_ligado = True
        self.btn_papel_humor.setText(
            "Papel por humor: ligado" if papel_ligado
            else "Papel por humor: desligado")
        self.btn_papel_humor.setStyleSheet(
            ESTILO_BOTAO_ATIVO if papel_ligado
            else ESTILO_BOTAO)
        olhos_abertos = bool(estado.get("olhos_abertos", True))
        self.btn_olhos.setText(
            "Olhos webcam: abertos" if olhos_abertos
            else "Olhos webcam: fechados")
        self.btn_olhos.setStyleSheet(
            ESTILO_BOTAO_ATIVO if olhos_abertos
            else ESTILO_BOTAO)
        olhos_tela = bool(estado.get("olhos_tela", True))
        self.btn_olhos_tela.setText(
            "👁🖥 Olhos na área de trabalho: abertos"
            if olhos_tela else
            "🙈 Olhos na área de trabalho: fechados")
        auto_ligada = bool(estado.get(
            "atualizacao_pc_automatica", True))
        self.btn_atualizacao_auto.setText(
            "Atualização automática: ligada"
            if auto_ligada else
            "Atualização automática: desligada")
        self.btn_atualizacao_auto.setStyleSheet(
            ESTILO_BOTAO_ATIVO if auto_ligada
            else ESTILO_BOTAO)
        self.btn_olhos_tela.setStyleSheet(
            ESTILO_BOTAO_ATIVO if olhos_tela
            else ESTILO_BOTAO)
        clipboard_ligado = bool(
            estado.get("clipboard_inteligente", True))
        self.btn_clipboard.setText(
            "Clipboard: ligado" if clipboard_ligado
            else "Clipboard: desligado")
        self.btn_clipboard.setStyleSheet(
            ESTILO_BOTAO_ATIVO if clipboard_ligado
            else ESTILO_BOTAO)
        percepcao = self.servico.ultima_percepcao \
            or self.servico.motor.ultima_percepcao
        if percepcao:
            ocioso = percepcao.get("ocioso_s")
            texto_ocioso = ("ocioso há %d min" % (ocioso // 60)
                            if ocioso is not None
                            else "sem leitura de ociosidade")
            try:
                import percepcao_tela as _pt_diario
                olhos_txt = _pt_diario.texto_estado_olhos(
                    olhos_tela,
                    programa=percepcao.get(
                        "programa_ativo") or "",
                    sensivel=bool(percepcao.get(
                        "janela_sensivel")))
            except Exception:
                olhos_txt = (
                    "👁🖥 Olhos na área de trabalho: "
                    "abertos" if olhos_tela else
                    "🙈 Olhos na área de trabalho: "
                    "fechados")
            try:
                import rotina_olhos as _ro_d
                import gosto_musica as _gm_d
                olhos_txt += " · " + \
                    _ro_d.resumo_diario() + " " + \
                    _gm_d.perfil_texto()
            except Exception:
                pass
            self.lbl_percepcao.setText(
                "%s · CPU %.0f%% · memória %.0f%% · "
                "disco %.0f%% (%.1f GB livres) · %s"
                % (olhos_txt,
                   percepcao.get("cpu_pct", 0),
                   percepcao.get("mem_pct", 0),
                   percepcao.get("disco_pct", 0),
                   percepcao.get("disco_livre_gb", 0),
                   texto_ocioso))
        else:
            self.lbl_percepcao.setText(
                "Percebendo o PC... (CPU, memória, disco, "
                "processos, janela em uso, Downloads, lixeira "
                "e cache)")
        try:
            import desempenho
            self.lbl_desempenho.setText(desempenho.resumo_texto())
        except Exception:
            pass
        if self.subaba_atual == 0:
            self._atualizar_diario()
        elif self.subaba_atual == 2:
            self._atualizar_autoevolucao()
        else:
            # Refresh automatico (timer/evento): nunca rouba
            # foco nem apaga o nome sendo digitado (v6.8.2).
            self._atualizar_rede(automatico=True)

    def _apagar_aprendizado(self, qual):
        try:
            if qual == "rotina":
                import rotina_olhos as _ro
                texto = _ro.apagar_aprendizado()
            else:
                import gosto_musica as _gm
                texto = _gm.apagar()
        except Exception:
            texto = "Tropecei apagando, Carlos."
        try:
            self.lbl_percepcao.setText(texto)
        except Exception:
            pass

    def _paginar_diario(self, delta):
        self._pagina_diario_atual = max(0, self._pagina_diario_atual + delta)
        self._atualizar_diario(forcar=True)

    def _atualizar_diario(self, forcar=False):
        if self.servico is None:
            return
        diario = list(reversed(self.servico.motor.diario()))
        assinatura = (len(diario),
                      diario[0]["id"] if diario else 0,
                      self._pagina_diario_atual)
        if not forcar and assinatura == self._assinatura_diario:
            return
        self._assinatura_diario = assinatura
        total_paginas = max(
            1, (len(diario) + ITENS_POR_PAGINA - 1)
            // ITENS_POR_PAGINA)
        self._pagina_diario_atual = min(self._pagina_diario_atual,
                                  total_paginas - 1)
        inicio = self._pagina_diario_atual * ITENS_POR_PAGINA
        pagina = diario[inicio:inicio + ITENS_POR_PAGINA]
        _limpar_layout(self.layout_diario)
        if not pagina:
            self.layout_diario.addWidget(_rotulo(
                "Ainda não fiz nada. Quando eu cuidar de alguma "
                "coisa, conto aqui e na Conversa."))
        for entrada in pagina:
            self.layout_diario.addWidget(
                self._linha_diario(entrada))
        self.lbl_pagina_diario.setText(
            "página %d de %d · %d registro(s)"
            % (self._pagina_diario_atual + 1, total_paginas,
               len(diario)))
        self.btn_diario_anterior.setEnabled(
            self._pagina_diario_atual > 0)
        self.btn_diario_proxima.setEnabled(
            self._pagina_diario_atual < total_paginas - 1)

    def _linha_diario(self, entrada):
        """Cartao de altura fixa (42 px, v6.8.9): titulo e
        detalhe em 1 linha cada, cortados com reticencias
        na largura real da tela; texto completo no tooltip.
        Nada de wordWrap espremido vazando da caixinha."""
        cartao = QFrame()
        cartao.setStyleSheet(ESTILO_CARTAO)
        cartao.setFixedHeight(42)
        lay = QHBoxLayout(cartao)
        lay.setContentsMargins(8, 4, 8, 4)
        lay.setSpacing(6)
        try:
            quando = datetime.fromisoformat(entrada["quando"])
            hora = quando.strftime("%d/%m %H:%M")
        except Exception:
            hora = ""
        titulo = "%s — %s" % (hora, entrada.get("titulo", ""))
        detalhe = entrada.get("resultado") or ""
        motivo = entrada.get("motivo") or ""
        if motivo:
            detalhe = ("porque %s. %s" % (motivo, detalhe)).strip()
        detalhe = " ".join(str(detalhe).split())
        titulo = " ".join(str(titulo).split())
        # Largura disponivel: tela real quando ja existe;
        # senao, a do painel (840 - sidebar - margens).
        largura_tela = int(self.width())
        if largura_tela < 200:
            largura_tela = 597
        tem_botao = bool(entrada.get("desfazer")
                         and not entrada.get("desfeito"))
        largura_texto = max(
            180, largura_tela - 28 - (86 if tem_botao else 0))
        fonte_titulo = QFont()
        fonte_titulo.setPixelSize(11)
        fonte_titulo.setBold(True)
        met_titulo = QFontMetrics(fonte_titulo)
        fonte_det = QFont()
        fonte_det.setPixelSize(11)
        met_det = QFontMetrics(fonte_det)
        coluna = QVBoxLayout()
        coluna.setContentsMargins(0, 0, 0, 0)
        coluna.setSpacing(1)
        lbl_titulo = _rotulo(
            met_titulo.elidedText(
                titulo, Qt.ElideRight, int(largura_texto)),
            "color: #f4f4f5; font-size: 11px; "
            "font-weight: bold; border: none;", quebra=False)
        lbl_titulo.setFixedHeight(15)
        coluna.addWidget(lbl_titulo)
        lbl_det = _rotulo(
            met_det.elidedText(
                detalhe, Qt.ElideRight, int(largura_texto))
            if detalhe else "",
            "color: #a1a1aa; font-size: 11px; border: none;",
            quebra=False)
        lbl_det.setFixedHeight(15)
        coluna.addWidget(lbl_det)
        lay.addLayout(coluna, stretch=1)
        completo = titulo + (chr(10) + detalhe if detalhe else "")
        cartao.setToolTip(completo)
        lbl_titulo.setToolTip(completo)
        lbl_det.setToolTip(completo)
        if tem_botao:
            b = _botao("Desfazer")
            b.clicked.connect(
                lambda _, i=entrada["id"]: self._desfazer(i))
            lay.addWidget(b)
        elif entrada.get("desfeito"):
            lay.addWidget(_rotulo(
                "desfeito", "color: #71717a; font-size: 11px; "
                            "border: none;", quebra=False))
        return cartao


    def _desfazer(self, entrada_id):
        if self.servico is None:
            return
        ok, mensagem = self.servico.motor.desfazer(entrada_id)
        self.lbl_resumo.setText(mensagem)
        self._assinatura_diario = None
        self.atualizar_tudo()

    def _paginar_rede(self, delta):
        self._pagina_rede_atual = max(0, self._pagina_rede_atual + delta)
        self._atualizar_rede()

    def _editando_nome_rede(self):
        """True se algum campo de nome esta com foco (Carlos
        digitando): refresh automatico nao pode reconstruir a
        lista agora."""
        for campo in list(self._campos_rede.values()):
            try:
                if campo.hasFocus():
                    return True
            except Exception:
                pass
        return False

    def _atualizar_rede(self, automatico=False, forcar=False):
        if self.servico is None:
            return
        if automatico and not forcar \
                and self._editando_nome_rede():
            # Adia a reconstrucao ate confirmar/cancelar: o
            # texto e o foco do campo ficam intocados.
            self._rede_refresh_pendente = True
            return
        self._rede_refresh_pendente = False
        try:
            registro = self.servico.registro_rede()
            registro.garantir_proprio()
            aparelhos = registro.aparelhos()
        except Exception:
            aparelhos = []
        total_paginas = max(
            1, (len(aparelhos) + APARELHOS_POR_PAGINA - 1)
            // APARELHOS_POR_PAGINA)
        self._pagina_rede_atual = min(self._pagina_rede_atual,
                                total_paginas - 1)
        inicio = self._pagina_rede_atual * APARELHOS_POR_PAGINA
        pagina = aparelhos[inicio:inicio + APARELHOS_POR_PAGINA]
        _limpar_layout(self.layout_rede)
        self._campos_rede = {}
        if not pagina:
            self.layout_rede.addWidget(_rotulo(
                "Nenhum aparelho visto ainda. A primeira "
                "varredura roda sozinha com o Modo Vivo ligado, "
                "ou toca em Varrer agora."))
        for aparelho in pagina:
            self.layout_rede.addWidget(
                self._linha_rede(aparelho))
        self.lbl_pagina_rede.setText(
            "página %d de %d · %d aparelho(s) no histórico"
            % (self._pagina_rede_atual + 1, total_paginas,
               len(aparelhos)))
        self.btn_rede_anterior.setEnabled(self._pagina_rede_atual > 0)
        self.btn_rede_proxima.setEnabled(
            self._pagina_rede_atual < total_paginas - 1)

    def _linha_rede(self, aparelho):
        cartao = QFrame()
        cartao.setStyleSheet(ESTILO_CARTAO)
        lay = QHBoxLayout(cartao)
        lay.setContentsMargins(8, 4, 8, 4)
        lay.setSpacing(6)
        nome = aparelho.get("nome_dado") \
            or aparelho.get("nome") or "sem nome"
        if aparelho.get("proprio"):
            nome += " — este computador, onde eu moro"
        estado = ("conhecido" if aparelho.get("conhecido")
                  else "ignorado" if aparelho.get("ignorado")
                  else "DESCONHECIDO")
        presente = "na rede agora" if aparelho.get("presente") \
            else "fora da rede"
        primeira = str(aparelho.get("primeira_vez", ""))[:16] \
            .replace("T", " ")
        ultima = str(aparelho.get("ultima_vez", ""))[:16] \
            .replace("T", " ")
        detalhe = " ".join(p for p in (
            aparelho.get("tipo") or "",
            aparelho.get("fabricante") or "",
            aparelho.get("modelo") or "") if p)
        lbl = _rotulo(
            "%s%s — %s · MAC %s · %s · %s\nprimeira vez %s · "
            "última vez %s" % (
                nome,
                (" (%s)" % detalhe) if detalhe else "",
                aparelho.get("ip", ""), aparelho["mac"],
                estado, presente, primeira, ultima),
            "color: #e4e4e7; font-size: 11px; border: none;")
        lay.addWidget(lbl, stretch=1)
        campo = QLineEdit()
        campo.setPlaceholderText("nome (ex.: TV Philips)")
        campo.setFixedWidth(100)
        campo.setFixedHeight(28)
        campo.setStyleSheet(
            "background-color: #121316; color: #f4f4f5; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "font-size: 11px; padding: 2px 6px;")
        # Rascunho reaplicado apos refresh (v6.8.2): o texto
        # digitado nunca some por tempo nem por varredura.
        mac = aparelho["mac"]
        rascunho = self._rascunhos_rede.get(mac, "")
        if rascunho:
            campo.setText(rascunho)
            campo.setCursorPosition(len(rascunho))
        campo.textChanged.connect(
            lambda texto, m=mac: self._guardar_rascunho_rede(
                m, texto))
        campo.returnPressed.connect(
            lambda m=mac, c=campo: self._nomear(m, c.text()))
        campo.installEventFilter(self)
        self._campos_rede[mac] = campo
        lay.addWidget(campo)
        b_nomear = _botao("Nomear")
        b_nomear.clicked.connect(
            lambda _, mac=aparelho["mac"], c=campo:
            self._nomear(mac, c.text()))
        lay.addWidget(b_nomear)
        b_conhecido = _botao("Conhecido")
        b_conhecido.clicked.connect(
            lambda _, mac=aparelho["mac"]:
            self._marcar(mac, "conhecido"))
        lay.addWidget(b_conhecido)
        if not aparelho.get("proprio"):
            # Ele nao ignora a propria casa (v6.9.9).
            b_ignorar = _botao("Ignorar")
            b_ignorar.clicked.connect(
                lambda _, mac=aparelho["mac"]:
                self._marcar(mac, "ignorado"))
            lay.addWidget(b_ignorar)
        return cartao

    def _guardar_rascunho_rede(self, mac, texto):
        if texto:
            self._rascunhos_rede[mac] = texto
        else:
            self._rascunhos_rede.pop(mac, None)

    def eventFilter(self, obj, evento):
        # Esc no campo de nome cancela sem salvar (v6.8.2).
        if evento.type() == QEvent.KeyPress \
                and evento.key() == Qt.Key_Escape:
            for mac, campo in list(self._campos_rede.items()):
                if obj is campo:
                    self._cancelar_nome_rede(mac, campo)
                    return True
        return super().eventFilter(obj, evento)

    def _cancelar_nome_rede(self, mac, campo):
        self._rascunhos_rede.pop(mac, None)
        try:
            campo.clear()
            campo.clearFocus()
        except Exception:
            pass
        if self._rede_refresh_pendente:
            self._atualizar_rede(forcar=True)

    def _nomear(self, mac, nome):
        if self.servico is None or not str(nome or "").strip():
            return
        self.servico.registro_rede().nomear(mac, nome)
        self._rascunhos_rede.pop(mac, None)
        self._atualizar_rede(forcar=True)

    def _marcar(self, mac, tipo):
        if self.servico is None:
            return
        registro = self.servico.registro_rede()
        if tipo == "conhecido":
            registro.marcar_conhecido(mac)
        else:
            registro.ignorar(mac)
        self._atualizar_rede()
