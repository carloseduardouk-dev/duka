# otimizacao_windows_tela.py — Ultron v7.8.8
# Tela "Otimizar Windows" (indice 19,
# preguicosa): catalogo fechado de acoes
# oficiais do Windows, paginado (5 por
# pagina, sem rolagem nova), cada acao com
# confirmacao de 2 cliques — o 1o arma
# mostrando o que faz, se pede admin/UAC e
# se pede reiniciar (e, nas que mexem, o
# interruptor do ponto de restauracao
# antes); o 2o executa em thread, com
# progresso por etapa em frases curtas, sem
# travar tela nem olhos. Sucesso so com
# codigo de saida conferido
# (otimizacao_windows.py). No Linux a tela
# abre e confessa: nada executa.
# Regras: PyQt5, botoes 28 px, sem
# QComboBox, rolagem so na Conversa.
import threading

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton,
    QVBoxLayout, QWidget,
)

try:
    import otimizacao_windows as _ow
except Exception:  # pragma: no cover
    _ow = None

_POR_PAGINA = 5
_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; "
    "border-radius: 6px; font-size: 11px; "
    "padding: 2px 8px;")
_ESTILO_ARMADO = (
    "background-color: #3a2a10; color: #fbbf24; "
    "border: 1px solid #92400e; "
    "border-radius: 6px; font-size: 11px; "
    "font-weight: bold; padding: 2px 8px;")
_ESTILO_PONTO_LIGADO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; "
    "border-radius: 6px; font-size: 11px; "
    "padding: 2px 8px;")
_ESTILO_PONTO_DESLIGADO = (
    "background-color: #18191d; color: #a1a1aa; "
    "border: 1px solid #27272a; "
    "border-radius: 6px; font-size: 11px; "
    "padding: 2px 8px;")


class TelaOtimizarWindows(QWidget):
    """Otimizar Windows: 2 cliques por acao.

    Uso: TelaOtimizarWindows(janela,
    tamanho). plataforma/kwargs_execucao sao
    injecao pra teste (fakes, sem comando
    real)."""

    _progresso = pyqtSignal(str)
    _terminou = pyqtSignal(dict)

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13,
                 plataforma=None,
                 kwargs_execucao=None):
        super().__init__()
        self.janela_principal = janela_principal
        self._plataforma = plataforma
        self._kwargs = dict(kwargs_execucao or {})
        self._pagina = 0
        self._armado = None
        self._ponto_antes = True
        self._sem_ponto = False
        self._rodando = False
        self._acoes = _ow.catalogo() if _ow \
            else []
        self.setStyleSheet(
            "background-color: #121316; "
            "color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(5)

        titulo = QLabel(
            "Otimizar Windows, Senhor")
        titulo.setStyleSheet(
            "font-size: 14px; font-weight: bold;")
        layout.addWidget(titulo)

        self.lbl_sub = QLabel()
        self.lbl_sub.setWordWrap(True)
        self.lbl_sub.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        layout.addWidget(self.lbl_sub)

        self._linhas = []
        for _i in range(_POR_PAGINA):
            linha = QHBoxLayout()
            linha.setContentsMargins(0, 0, 0, 0)
            linha.setSpacing(6)
            texto = QLabel()
            texto.setWordWrap(True)
            texto.setStyleSheet(
                "font-size: 11px;")
            linha.addWidget(texto, stretch=1)
            botao = QPushButton("Executar")
            botao.setFixedHeight(28)
            botao.setCursor(
                Qt.PointingHandCursor)
            botao.setStyleSheet(_ESTILO_BOTAO)
            linha.addWidget(botao)
            layout.addLayout(linha)
            self._linhas.append((texto, botao))

        # Ponto de restauracao antes (so nas
        # acoes que mexem, quando armado).
        self.btn_ponto = QPushButton()
        self.btn_ponto.setFixedHeight(28)
        self.btn_ponto.setCursor(
            Qt.PointingHandCursor)
        self.btn_ponto.clicked.connect(
            self._alternar_ponto)
        layout.addWidget(self.btn_ponto)

        self.lbl_status = QLabel()
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setAlignment(
            Qt.AlignTop | Qt.AlignLeft)
        self.lbl_status.setMinimumHeight(72)
        self.lbl_status.setStyleSheet(
            "color: #d4d4d8; font-size: 11px;")
        layout.addWidget(self.lbl_status)

        rodape = QHBoxLayout()
        rodape.setContentsMargins(0, 0, 0, 0)
        rodape.setSpacing(6)
        self.btn_anterior = QPushButton(
            "◀ Anterior")
        self.btn_anterior.setFixedHeight(28)
        self.btn_anterior.setCursor(
            Qt.PointingHandCursor)
        self.btn_anterior.setStyleSheet(
            _ESTILO_BOTAO)
        self.btn_anterior.clicked.connect(
            lambda: self._mudar_pagina(-1))
        rodape.addWidget(self.btn_anterior)
        self.lbl_pagina = QLabel()
        self.lbl_pagina.setAlignment(
            Qt.AlignCenter)
        self.lbl_pagina.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        rodape.addWidget(self.lbl_pagina,
                         stretch=1)
        self.btn_proxima = QPushButton(
            "Próxima ▶")
        self.btn_proxima.setFixedHeight(28)
        self.btn_proxima.setCursor(
            Qt.PointingHandCursor)
        self.btn_proxima.setStyleSheet(
            _ESTILO_BOTAO)
        self.btn_proxima.clicked.connect(
            lambda: self._mudar_pagina(1))
        rodape.addWidget(self.btn_proxima)
        layout.addLayout(rodape)
        layout.addStretch()

        self._progresso.connect(
            self._mostrar_progresso)
        self._terminou.connect(
            self._mostrar_resultado)
        self._refrescar()

    # ---------- estado ----------
    def _eh_windows(self):
        return bool(_ow) and _ow.eh_windows(
            self._plataforma)

    def _paginas(self):
        total = len(self._acoes)
        return max(1, (total + _POR_PAGINA - 1)
                   // _POR_PAGINA)

    def _mudar_pagina(self, delta):
        if self._rodando:
            return
        nova = self._pagina + delta
        nova = max(0, min(nova,
                          self._paginas() - 1))
        if nova != self._pagina:
            self._pagina = nova
            self._armado = None
            self._sem_ponto = False
            self._refrescar()

    def _alternar_ponto(self):
        if self._rodando:
            return
        self._ponto_antes = not self._ponto_antes
        self._refrescar()

    def _selos(self, item):
        selos = []
        if item.get("admin"):
            selos.append("admin")
        if item.get("reiniciar"):
            selos.append("pode reiniciar")
        if item.get("longo"):
            selos.append("demora")
        if not selos:
            selos.append("sem admin")
        return " · ".join(selos)

    def _refrescar(self):
        if _ow is None:
            self.lbl_sub.setText(
                "Tropecei ao carregar a "
                "otimização, Senhor — "
                "otimizacao_windows.py não "
                "veio nesta instalação.")
        elif not self._eh_windows():
            self.lbl_sub.setText(_ow.TEXTO_LINUX)
        else:
            self.lbl_sub.setText(
                "Ações oficiais do Windows, "
                "Senhor. 1º clique mostra o "
                "que faz; 2º clique executa. "
                "Nada roda sozinho, serviço "
                "e inicialização são só "
                "listar.")
        inicio = self._pagina * _POR_PAGINA
        visiveis = self._acoes[
            inicio:inicio + _POR_PAGINA]
        for indice, (texto, botao) in \
                enumerate(self._linhas):
            if indice >= len(visiveis):
                texto.setText("")
                botao.setVisible(False)
                continue
            item = visiveis[indice]
            texto.setText(
                "<b>%s</b> <span style='color:"
                "#a1a1aa'>(%s)</span>"
                % (item["titulo"],
                   self._selos(item)))
            botao.setVisible(True)
            try:
                botao.clicked.disconnect()
            except Exception:
                pass
            botao.clicked.connect(
                lambda _c=False,
                aid=item["id"]:
                self._clicar(aid))
            if self._armado == item["id"]:
                botao.setStyleSheet(
                    _ESTILO_ARMADO)
                if self._sem_ponto:
                    botao.setText(
                        "Continuar sem ponto")
                elif item.get("reforcada"):
                    botao.setText(
                        "Sim, agendar /f")
                else:
                    botao.setText(
                        "Confirmar: executar")
            else:
                botao.setStyleSheet(_ESTILO_BOTAO)
                botao.setText("Executar")
            botao.setEnabled(not self._rodando)
        item_armado = _ow.acao(self._armado) \
            if (_ow and self._armado) else None
        mostrar_ponto = bool(
            item_armado and
            item_armado.get("mexe") and
            self._eh_windows() and
            not self._sem_ponto)
        self.btn_ponto.setVisible(mostrar_ponto)
        if mostrar_ponto:
            self.btn_ponto.setText(
                "Ponto de restauração antes: "
                + ("ligado" if self._ponto_antes
                   else "desligado"))
            self.btn_ponto.setStyleSheet(
                _ESTILO_PONTO_LIGADO
                if self._ponto_antes
                else _ESTILO_PONTO_DESLIGADO)
            self.btn_ponto.setEnabled(
                not self._rodando)
        self.lbl_pagina.setText(
            "Página %d de %d · %d ações"
            % (self._pagina + 1,
               self._paginas(),
               len(self._acoes)))
        self.btn_anterior.setEnabled(
            self._pagina > 0
            and not self._rodando)
        self.btn_proxima.setEnabled(
            self._pagina < self._paginas() - 1
            and not self._rodando)

    # ---------- 2 cliques ----------
    def _clicar(self, acao_id):
        if _ow is None or self._rodando:
            return
        if self._armado != acao_id:
            # 1o clique: arma e mostra o que
            # faz/admin/reiniciar. Zero execucao.
            self._armado = acao_id
            self._sem_ponto = False
            self._ponto_antes = True
            self.lbl_status.setText(
                _ow.texto_armar(
                    acao_id, self._plataforma))
            self._refrescar()
            return
        # 2o clique: executa em thread.
        item = _ow.acao(acao_id) or {}
        kwargs = dict(self._kwargs)
        kwargs.update({
            "confirmado": True,
            "reforco": bool(
                item.get("reforcada")),
            "criar_ponto_antes": bool(
                item.get("mexe")
                and self._ponto_antes
                and not self._sem_ponto),
            "sem_ponto_confirmado": bool(
                self._sem_ponto),
            "plataforma": self._plataforma,
            "progresso": self._progresso.emit,
        })
        self._rodando = True
        self.lbl_status.setText(
            "Trabalhando, Senhor…")
        self._refrescar()

        def _rodar():
            try:
                resultado = _ow.executar_acao(
                    acao_id, **kwargs)
            except Exception as exc:
                resultado = {
                    "ok": False,
                    "estado": "falhou",
                    "mensagem":
                        "Tropecei aqui, Senhor "
                        "(%s). Nada ficou "
                        "rodando escondido."
                        % type(exc).__name__,
                    "detalhes": []}
            self._terminou.emit(resultado)

        threading.Thread(
            target=_rodar, daemon=True).start()

    def _mostrar_progresso(self, frase):
        if self._rodando:
            self.lbl_status.setText(str(frase))

    def _mostrar_resultado(self, resultado):
        self._rodando = False
        resultado = resultado or {}
        linhas = [str(resultado.get(
            "mensagem") or "")]
        linhas.extend(
            str(d) for d in
            resultado.get("detalhes") or [])
        self.lbl_status.setText(
            "\n".join(l for l in linhas if l))
        if resultado.get("estado") == \
                "ponto_falhou":
            # Pergunta se continua sem ponto:
            # continua armado, proximo clique
            # e o sim dele sem ponto.
            self._sem_ponto = True
        else:
            self._armado = None
            self._sem_ponto = False
        self._refrescar()
