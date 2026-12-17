# config_voz.py — Ultron v7.8.5 (base v7.8.4)
# v7.8.5 (Senhor: 'varias vozes indisponiveis'
# na pagina 5 de 7 do Catalogo): indisponivel
# ESCONDIDA por padrao. Interruptor discreto
# 28 px 'Mostrar indisponiveis: desligado/
# ligado' no topo do Catalogo + contagem
# honesta ('X vozes prontas/baixaveis · Y
# indisponiveis escondidas'); ligando, elas
# voltam com o motivo de sempre e sem Baixar
# fingindo. Paginacao recalcula no filtro e
# nunca sobra pagina vazia/fantasma ao
# alternar. Escolha persiste em voz/ (fora do
# zip); padrao desligado ate pra estado antigo.
# Instalada/testavel primeiro, baixavel depois.
# v7.8.2: junto do Adicionar voz manualmente,
# botao 28 px "Baixar as 3 vozes pt-BR oficiais"
# (Faber/Cadu/Jeff medium, ~63 MB cada) com
# estado real e 2 cliques mostrando o total que
# falta; ja instaladas sao puladas, progresso na
# barra existente, baixar nao troca a voz atual
# (Testar/Usar na lista, mesma frase curta).
# v7.8.1 (Senhor: "Poe la na aba voz pra eu
# adicionar manualmente e peca os dois arquivos
# ele verifica e ve se pode usar"): botao verde
# 28 px "Adicionar voz manualmente" no TOPO da
# aba Voz (visivel em qualquer subpagina, sem
# cacar). Clique pede os dois arquivos um por
# vez (1/2 .onnx, 2/2 .onnx.json mesmo nome);
# quem verifica/testa falando/salva e o entalho
# + voz_piper. Voz manual aparece em Mordomo/
# Modelos/Catalogo com Testar/Usar/Remover
# (Remover 2 cliques, so manual, em uso protege).
# Modelos ganhou paginacao (manual nao estoura
# a tela; rolagem segue so na Conversa).
# v7.7.5 ("Catalogo voz baixar de verdade" +
# "Testar/Salvar visivel embaixo"): a subpagina
# Catalogo lista as 10 vozes pt-BR que baixam de
# verdade (fonte oficial, tamanho antes, estado,
# genero/motor) com Baixar/Desinstalar/Testar/
# Usar 28 px em cada linha — baixar e desinstalar
# so com o 2o clique confirmando; voz em uso nao
# desinstala (troca antes). Fora do catalogo =
# indisponivel com motivo, sem Baixar fingindo.
# Rodape FIXO da pagina de voz: Testar e Salvar
# sempre visiveis embaixo, em qualquer tamanho
# de painel (catalogo pagina/encolhe, rodape
# fica; rolagem segue so na Conversa). Testar
# fala a frase padrao sem salvar; Salvar grava
# escolha/ajuste pendente e confirma curto; sem
# mudanca, Salvar fica desabilitado e o rotulo
# ao lado diz que nada esta pendente.
# v7.6.9 (ordens do Senhor: 'Voz aba Ultron,
# limpar Configuracoes' + print do teste Edge
# falhando): esta tela mora na aba Ultron, terceira
# pagina 'Voz' (saiu de Configuracoes, que ficou
# com 11 abas em 2 fileiras de rotulos inteiros).
# Testar continua sem trocar motor; falha do Edge
# confessa a causa curta (motores_voz.py).
# v7.6.8 (reel do Jarvis, 'eu queria a voz'; ele
# escolheu testar vozes e escolher): primeira
# subpagina MORDOMO guiada — candidatas grave em
# portugues (Piper primeiro, Edge/Kokoro com peso/
# aviso), Testar fala a MESMA frase sem trocar nem
# salvar, 'Usar esta' so entao salva, ativa e
# ultima testada visiveis. Ajustes tom/velocidade/
# pausa pendentes: Testar ajuste antes de Salvar,
# Voltar ao padrao. Baixar virou 2 cliques com o
# tamanho no botao (sim explicito; sem sim, zero
# download), um por vez. Voz exata do filme nao
# existe: timbre mordomo grave em portugues.
# Aba Voz com subpaginas sem rolagem nova: Voz, Modelos
# (Piper pt-BR), Motores (leve->pesado: Piper, Edge nuvem,
# Kokoro, XTTS indisponivel) e Ouvido (Whisper local pt +
# palmas). So portugues. Cada item: Baixar/Desinstalar ao
# lado, Testar, Usar. Desinstalar confirma em 2 cliques.
# Quem executa e o entalho; aqui so mostra e pede.
# Regras: PyQt5, sem QScrollArea nova, sem QComboBox,
# botoes de 28 px.
import os

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QProgressBar, QStackedWidget,
    QSizePolicy, QFileDialog,
)
from PyQt5.QtCore import Qt

try:
    import voz_piper
except Exception:
    voz_piper = None

_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 8px;")
_ESTILO_BOTAO_ATIVO = (
    "background-color: #263318; color: #a3e635; "
    "border: 1px solid #365314; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; padding: 2px 8px;")
_ESTILO_BOTAO_VERDE = (
    "background-color: #365314; color: #ecfccb; "
    "border: 1px solid #4d7c0f; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; padding: 2px 8px;")
_ESTILO_BOTAO_PERIGO = (
    "background-color: #450a0a; color: #fecaca; "
    "border: 1px solid #7f1d1d; border-radius: 6px; "
    "font-size: 12px; font-weight: bold; padding: 2px 8px;")


def _botao(texto):
    b = QPushButton(texto)
    b.setCursor(Qt.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(_ESTILO_BOTAO)
    return b


def _rotulo(texto, tamanho=12, cor="#f4f4f5", negrito=False):
    lbl = QLabel(texto)
    lbl.setWordWrap(True)
    lbl.setStyleSheet(
        "color: %s; font-size: %dpx;%s"
        % (cor, tamanho,
           " font-weight: bold;" if negrito else ""))
    return lbl


def _limpar_layout(layout):
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        if widget is not None:
            # Esconde e desparenta JA: deleteLater
            # sozinho deixava linha fantasma pintada
            # sobre a lista nova em refresh rapido.
            widget.hide()
            widget.setParent(None)
            widget.deleteLater()
        elif item.layout() is not None:
            _limpar_layout(item.layout())


class TelaVozTab(QWidget):
    """Aba Voz. Uso: TelaVozTab(janela, tamanho)."""

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__()
        self.janela_principal = janela_principal
        try:
            tamanho = int(getattr(
                janela_principal, "tamanho_atual",
                tamanho_padrao) or tamanho_padrao)
        except Exception:
            tamanho = 13
        self.tamanho_atual = tamanho
        self._confirmando = None
        self._ajuste_pendente = None
        self._pag_candidatas = 0
        self._filtro_voz = "todas"
        self._pag_catalogo = 0
        self._pag_modelos = 0
        # v7.8.5: interruptor do Catalogo, padrao
        # DESLIGADO (estado antigo sem o campo
        # tambem); escolha guardada em voz/.
        try:
            self._mostrar_indisponiveis = bool(
                voz_piper is not None and
                voz_piper.
                mostrar_indisponiveis_catalogo())
        except Exception:
            self._mostrar_indisponiveis = False
        self.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(6)

        # Titulo + adicionar manual (v7.8.1): botao
        # no topo, visivel em qualquer subpagina.
        linha_titulo = QHBoxLayout()
        linha_titulo.setSpacing(6)
        titulo_voz = _rotulo(
            "Voz e ouvido (só português)",
            self.tamanho_atual + 2, negrito=True)
        # Sem quebra: titulo em 2 linhas empurrava
        # a lista e as linhas se sobrepunham em
        # painel estreito (visto no screenshot).
        titulo_voz.setWordWrap(False)
        titulo_voz.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Preferred)
        linha_titulo.addWidget(titulo_voz)
        linha_titulo.addStretch()
        self.btn_adicionar_voz_manual = _botao(
            "Adicionar voz manualmente")
        self.btn_adicionar_voz_manual.setObjectName(
            "adicionar-voz-manualmente")
        self.btn_adicionar_voz_manual.setStyleSheet(
            _ESTILO_BOTAO_VERDE)
        self.btn_adicionar_voz_manual.setToolTip(
            "Escolhe os dois arquivos da voz Piper "
            "(.onnx e .onnx.json, mesmo nome). Eu "
            "verifico, testo falando e só salvo se "
            "passar, Senhor.")
        self.btn_adicionar_voz_manual.clicked.connect(
            self._adicionar_voz_manual)
        linha_titulo.addWidget(
            self.btn_adicionar_voz_manual)
        layout.addLayout(linha_titulo)

        # 3 oficiais (v7.8.2): junto do manual, no
        # topo de qualquer subpagina.
        linha_tres = QHBoxLayout()
        linha_tres.setSpacing(6)
        self.btn_baixar_tres_oficiais = _botao(
            "Baixar as 3 vozes pt-BR oficiais")
        self.btn_baixar_tres_oficiais.setObjectName(
            "baixar-3-vozes-oficiais")
        self.btn_baixar_tres_oficiais.setStyleSheet(
            _ESTILO_BOTAO_VERDE)
        self.btn_baixar_tres_oficiais.setToolTip(
            "Faber, Cadu e Jeff medium (~63 MB "
            "cada, fonte oficial). Instalada eu "
            "pulo; baixar não troca a voz atual, "
            "Senhor — Testar/Usar na lista.")
        self.btn_baixar_tres_oficiais.clicked.connect(
            self._baixar_tres_oficiais)
        linha_tres.addWidget(
            self.btn_baixar_tres_oficiais)
        self.lbl_tres_oficiais = _rotulo(
            "", cor="#a1a1aa")
        self.lbl_tres_oficiais.setMinimumWidth(0)
        self.lbl_tres_oficiais.setSizePolicy(
            QSizePolicy.Ignored, QSizePolicy.Preferred)
        linha_tres.addWidget(self.lbl_tres_oficiais, 1)
        layout.addLayout(linha_tres)

        # Subpaginas (sem rolagem nova).
        linha_sub = QHBoxLayout()
        linha_sub.setSpacing(6)
        self.botoes_subpagina = {}
        for indice, nome in enumerate(
                ("Mordomo", "Voz", "Modelos", "Motores",
                 "Ouvido", "Catálogo")):
            b = _botao(nome)
            b.clicked.connect(
                lambda _, i=indice: self._mostrar_subpagina(i))
            linha_sub.addWidget(b)
            self.botoes_subpagina[nome] = b
        linha_sub.addStretch()
        layout.addLayout(linha_sub)

        self.paginas = QStackedWidget()
        # Pagina encolhe em painel estreito; quem
        # nunca sai da tela e o rodape Testar/Salvar.
        self.paginas.setMinimumWidth(0)
        self.paginas.setSizePolicy(
            QSizePolicy.Ignored, QSizePolicy.Expanding)
        self.paginas.addWidget(self._pagina_mordomo())
        self.paginas.addWidget(self._pagina_voz())
        self.paginas.addWidget(self._pagina_modelos())
        self.paginas.addWidget(self._pagina_motores())
        self.paginas.addWidget(self._pagina_ouvido())
        self.paginas.addWidget(self._pagina_catalogo())
        layout.addWidget(self.paginas)

        linha_prog = QHBoxLayout()
        linha_prog.setSpacing(6)
        self.barra_download = QProgressBar()
        self.barra_download.setFixedHeight(14)
        self.barra_download.setRange(0, 100)
        self.barra_download.setValue(0)
        self.barra_download.setStyleSheet(
            "QProgressBar { background-color: #18191d; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "color: #f4f4f5; font-size: 11px; "
            "text-align: center; } "
            "QProgressBar::chunk { background-color: "
            "#4d7c0f; border-radius: 6px; }")
        self.barra_download.setVisible(False)
        linha_prog.addWidget(self.barra_download)
        self.btn_cancelar = _botao("Cancelar")
        self.btn_cancelar.clicked.connect(self._cancelar)
        self.btn_cancelar.setVisible(False)
        linha_prog.addWidget(self.btn_cancelar)
        layout.addLayout(linha_prog)

        self.lbl_resultado = _rotulo(
            "Adicionar voz manualmente: .onnx + "
            ".onnx.json; testo falando antes de "
            "salvar, Senhor.")
        layout.addWidget(self.lbl_resultado)
        # Rodape fixo Testar/Salvar (v7.7.5): fora
        # das subpaginas, sempre visivel embaixo da
        # pagina de voz. O catalogo pagina/encolhe;
        # o rodape nao sai da tela nem depende de
        # rolagem.
        linha_rodape = QHBoxLayout()
        linha_rodape.setSpacing(6)
        self.lbl_rodape = _rotulo(
            "Testar não salva; Salvar grava a escolha.",
            cor="#a1a1aa")
        # Rotulo encolhe/quebra; os botoes do rodape
        # nunca vazam pra fora em painel estreito.
        self.lbl_rodape.setMinimumWidth(0)
        self.lbl_rodape.setSizePolicy(
            QSizePolicy.Ignored, QSizePolicy.Preferred)
        linha_rodape.addWidget(self.lbl_rodape, 1)
        self.btn_testar_rodape = _botao("Testar")
        self.btn_testar_rodape.clicked.connect(
            self._testar_rodape)
        linha_rodape.addWidget(self.btn_testar_rodape)
        self.btn_salvar_rodape = _botao("Salvar")
        self.btn_salvar_rodape.setStyleSheet(
            _ESTILO_BOTAO_VERDE)
        self.btn_salvar_rodape.clicked.connect(
            self._salvar_rodape)
        linha_rodape.addWidget(self.btn_salvar_rodape)
        layout.addLayout(linha_rodape)
        self._mostrar_subpagina(0)
        self.ao_entrar()

    # ------------------------------------------------ paginas --
    def _pagina_mordomo(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 4, 0, 0)
        layout.setSpacing(5)
        layout.addWidget(_rotulo(
            "Testa cada voz com a mesma frase e escolhe. "
            "Testar não troca nada; Salvar (embaixo) "
            "grava. Piper pt-BR oficial só tem "
            "masculinas; femininas são Edge (nuvem) "
            "e Kokoro Dora.",
            cor="#a1a1aa"))
        self.lbl_mordomo_estado = _rotulo(
            "", cor="#a3e635", negrito=True)
        layout.addWidget(self.lbl_mordomo_estado)
        linha_filtro = QHBoxLayout()
        linha_filtro.setSpacing(6)
        linha_filtro.addWidget(_rotulo("Vozes:"))
        self.botoes_filtro_voz = {}
        for rotulo, valor in (("Todas", "todas"),
                              ("Masculinas", "masculina"),
                              ("Femininas", "feminina")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor:
                self._filtrar_vozes(v))
            linha_filtro.addWidget(b)
            self.botoes_filtro_voz[valor] = b
        linha_filtro.addStretch()
        layout.addLayout(linha_filtro)
        self.lista_candidatas = QVBoxLayout()
        self.lista_candidatas.setSpacing(4)
        layout.addLayout(self.lista_candidatas)
        # Paginacao: 10 vozes pt-BR sem
        # rolagem nova, 4 por pagina.
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_cand_anterior = _botao("Anterior")
        self.btn_cand_anterior.clicked.connect(
            lambda: self._mudar_pagina_candidatas(-1))
        linha_pag.addWidget(self.btn_cand_anterior)
        self.lbl_cand_pagina = _rotulo("", cor="#a1a1aa")
        linha_pag.addWidget(self.lbl_cand_pagina)
        self.btn_cand_proxima = _botao("Próxima")
        self.btn_cand_proxima.clicked.connect(
            lambda: self._mudar_pagina_candidatas(1))
        linha_pag.addWidget(self.btn_cand_proxima)
        linha_pag.addStretch()
        layout.addLayout(linha_pag)
        # Ajustes finos pendentes: testar antes de
        # salvar (nada muda sozinho).
        linha_tom = QHBoxLayout()
        linha_tom.setSpacing(6)
        linha_tom.addWidget(_rotulo("Tom:"))
        self.botoes_tom = {}
        for rotulo, valor in (("Normal", "normal"),
                              ("Grave", "grave"),
                              ("Mordomo", "mordomo")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor: self._ajuste_pendente_set(
                    tom=v))
            linha_tom.addWidget(b)
            self.botoes_tom[valor] = b
        linha_tom.addWidget(_rotulo("Pausa:"))
        self.botoes_pausa = {}
        for rotulo, valor in (("Curta", "curta"),
                              ("Mordomo", "mordomo"),
                              ("Longa", "longa")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor: self._ajuste_pendente_set(
                    pausa=v))
            linha_tom.addWidget(b)
            self.botoes_pausa[valor] = b
        linha_tom.addStretch()
        layout.addLayout(linha_tom)
        linha_vel = QHBoxLayout()
        linha_vel.setSpacing(6)
        linha_vel.addWidget(_rotulo("Velocidade:"))
        self.botoes_vel_mordomo = {}
        for rotulo, valor in (("Mordomo", "mordomo"),
                              ("Devagar", "devagar"),
                              ("Normal", "normal"),
                              ("Rápido", "rapido")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor: self._ajuste_pendente_set(
                    velocidade=v))
            linha_vel.addWidget(b)
            self.botoes_vel_mordomo[valor] = b
        self.btn_testar_ajuste = _botao("Testar ajuste")
        self.btn_testar_ajuste.setStyleSheet(
            _ESTILO_BOTAO_VERDE)
        self.btn_testar_ajuste.clicked.connect(
            self._testar_ajuste)
        linha_vel.addWidget(self.btn_testar_ajuste)
        self.btn_salvar_ajuste = _botao("Salvar ajuste")
        self.btn_salvar_ajuste.clicked.connect(
            self._salvar_ajuste)
        linha_vel.addWidget(self.btn_salvar_ajuste)
        self.btn_padrao_voz = _botao("Voltar ao padrão")
        self.btn_padrao_voz.clicked.connect(
            self._voltar_padrao)
        linha_vel.addWidget(self.btn_padrao_voz)
        linha_vel.addStretch()
        layout.addLayout(linha_vel)
        self.lbl_ajuste = _rotulo("", cor="#fbbf24")
        layout.addWidget(self.lbl_ajuste)
        layout.addStretch()
        return pagina

    def _pagina_voz(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 4, 0, 0)
        layout.setSpacing(7)
        layout.addWidget(_rotulo(
            "Voz grave e calma em português, frases "
            "curtas. Senha eu nunca falo. Piper é o "
            "padrão leve e a reserva de todos.",
            cor="#a1a1aa"))
        self.lbl_estado = _rotulo(
            "", cor="#a3e635", negrito=True)
        layout.addWidget(self.lbl_estado)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        linha.addWidget(_rotulo("Voz:"))
        self.btn_ligada = _botao("Ligada")
        self.btn_ligada.clicked.connect(
            lambda: self._aplicar(ligada=True))
        linha.addWidget(self.btn_ligada)
        self.btn_desligada = _botao("Desligada")
        self.btn_desligada.clicked.connect(
            lambda: self._aplicar(ligada=False))
        linha.addWidget(self.btn_desligada)
        self.btn_testar = _botao("Testar voz")
        self.btn_testar.setStyleSheet(_ESTILO_BOTAO_VERDE)
        self.btn_testar.clicked.connect(self._testar)
        linha.addWidget(self.btn_testar)
        linha.addStretch()
        layout.addLayout(linha)
        linha2 = QHBoxLayout()
        linha2.setSpacing(6)
        linha2.addWidget(_rotulo("Volume:"))
        self.botoes_volume = {}
        for rotulo, valor in (("Baixo", 50), ("Médio", 75),
                              ("Alto", 100)):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor: self._aplicar(volume=v))
            linha2.addWidget(b)
            self.botoes_volume[valor] = b
        linha2.addWidget(_rotulo("Velocidade:"))
        self.botoes_velocidade = {}
        for rotulo, valor in (("Mordomo", "mordomo"),
                              ("Devagar", "devagar"),
                              ("Normal", "normal"),
                              ("Rápido", "rapido")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor: self._aplicar(
                    velocidade=v))
            linha2.addWidget(b)
            self.botoes_velocidade[valor] = b
        linha2.addStretch()
        layout.addLayout(linha2)
        layout.addWidget(_rotulo(
            "Se já tem Piper e voz em português no PC, "
            "eu acho e uso. Se faltar, baixo só o que "
            "falta (fonte oficial, sem senha).",
            cor="#a1a1aa"))
        linha3 = QHBoxLayout()
        linha3.setSpacing(6)
        self.btn_baixar = _botao("Baixar Piper + voz pt-BR")
        self.btn_baixar.setStyleSheet(_ESTILO_BOTAO_VERDE)
        self.btn_baixar.clicked.connect(self._baixar)
        linha3.addWidget(self.btn_baixar)
        linha3.addStretch()
        layout.addLayout(linha3)
        layout.addStretch()
        return pagina

    def _pagina_modelos(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 4, 0, 0)
        layout.setSpacing(6)
        layout.addWidget(_rotulo(
            "Modelos Piper pt-BR da fonte oficial "
            "(Hugging Face rhasspy/piper-voices), "
            "~63 MB cada, checksum conferido ao "
            "baixar. Voz manual sua vem primeiro, "
            "com Testar/Usar/Remover. Baixar não "
            "troca a voz sozinho; em uso não "
            "desinstala nem remove.",
            cor="#a1a1aa"))
        self.lista_modelos = QVBoxLayout()
        self.lista_modelos.setSpacing(6)
        layout.addLayout(self.lista_modelos)
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_mod_anterior = _botao("Anterior")
        self.btn_mod_anterior.clicked.connect(
            lambda: self._mudar_pagina_modelos(-1))
        linha_pag.addWidget(self.btn_mod_anterior)
        self.lbl_mod_pagina = _rotulo("", cor="#a1a1aa")
        linha_pag.addWidget(self.lbl_mod_pagina)
        self.btn_mod_proxima = _botao("Próxima")
        self.btn_mod_proxima.clicked.connect(
            lambda: self._mudar_pagina_modelos(1))
        linha_pag.addWidget(self.btn_mod_proxima)
        linha_pag.addStretch()
        layout.addLayout(linha_pag)
        layout.addStretch()
        return pagina

    def _pagina_motores(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 4, 0, 0)
        layout.setSpacing(6)
        layout.addWidget(_rotulo(
            "Motores do leve ao pesado, só português. "
            "Nada baixa sozinho. Edge é nuvem: o texto "
            "sai do PC. Testar não troca nada; se "
            "falhar, eu confesso a causa.",
            cor="#a1a1aa"))
        self.lista_motores = QVBoxLayout()
        self.lista_motores.setSpacing(6)
        layout.addLayout(self.lista_motores)
        layout.addStretch()
        return pagina

    def _pagina_ouvido(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 4, 0, 0)
        layout.setSpacing(6)
        layout.addWidget(_rotulo(
            "Whisper local opcional, em português. Sem "
            "nuvem e sem escuta contínua: só grava "
            "poucos segundos quando você clica em "
            "Testar ouvido, e apaga o áudio.",
            cor="#a1a1aa"))
        self.lista_whisper = QVBoxLayout()
        self.lista_whisper.setSpacing(6)
        layout.addLayout(self.lista_whisper)
        layout.addWidget(_rotulo(
            "Acordar com duas palmas: desligado por "
            "padrão, nada é gravado.", cor="#a1a1aa"))
        self.lbl_mic_palmas = _rotulo(
            "", cor="#fbbf24", negrito=True)
        layout.addWidget(self.lbl_mic_palmas)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_palmas_ligar = _botao("Ligar palmas")
        self.btn_palmas_ligar.clicked.connect(
            lambda: self._aplicar_palmas(ligado=True))
        linha.addWidget(self.btn_palmas_ligar)
        self.btn_palmas_desligar = _botao("Desligar")
        self.btn_palmas_desligar.clicked.connect(
            lambda: self._aplicar_palmas(ligado=False))
        linha.addWidget(self.btn_palmas_desligar)
        self.botoes_sensibilidade = {}
        for rotulo, valor in (("Sens. baixa", "baixa"),
                              ("Sens. média", "media"),
                              ("Sens. alta", "alta")):
            b = _botao(rotulo)
            b.clicked.connect(
                lambda _, v=valor: self._aplicar_palmas(
                    sensibilidade=v))
            linha.addWidget(b)
            self.botoes_sensibilidade[valor] = b
        linha.addStretch()
        layout.addLayout(linha)
        layout.addStretch()
        return pagina

    def _filtrar_vozes(self, filtro):
        self._filtro_voz = filtro
        self._pag_candidatas = 0
        self._atualizar_candidatas()

    def _mudar_pagina_candidatas(self, delta):
        self._pag_candidatas = max(
            0, self._pag_candidatas + int(delta))
        self._atualizar_candidatas()

    def _mudar_pagina_catalogo(self, delta):
        self._pag_catalogo = max(
            0, self._pag_catalogo + int(delta))
        self._atualizar_catalogo()

    def _mudar_pagina_modelos(self, delta):
        self._pag_modelos = max(
            0, self._pag_modelos + int(delta))
        self._atualizar_modelos()

    def _pagina_catalogo(self):
        # Catalogo (v7.7.5): vozes pt-BR que baixam
        # de verdade da fonte oficial, com tamanho/
        # estado/genero/motor e Baixar/Desinstalar/
        # Testar/Usar. Depois, fora do catalogo:
        # indisponivel com motivo, sem Baixar.
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(0, 4, 0, 0)
        layout.setSpacing(6)
        layout.addWidget(_rotulo(
            "Catálogo de vozes pt-BR, Senhor: baixa "
            "de verdade da fonte oficial, com o "
            "tamanho antes e o seu sim (2 cliques). "
            "Voz manual sua vem primeiro, com "
            "Testar/Usar/Remover. Edge é nuvem: o "
            "texto sai do PC. Indisponível nasce "
            "escondida e não tem botão Baixar.",
            cor="#a1a1aa"))
        # Interruptor discreto (v7.8.5) + contagem
        # honesta, 28 px, sem rolagem nova.
        linha_indisp = QHBoxLayout()
        linha_indisp.setSpacing(6)
        self.btn_mostrar_indisponiveis = _botao(
            "Mostrar indisponíveis: desligado")
        self.btn_mostrar_indisponiveis.setObjectName(
            "mostrar-indisponiveis-catalogo")
        self.btn_mostrar_indisponiveis.setToolTip(
            "Desligado: só voz instalada/testável e "
            "baixável de verdade, Senhor. Ligado: "
            "as indisponíveis aparecem no fim, com "
            "o motivo e sem botão Baixar.")
        self.btn_mostrar_indisponiveis.clicked.connect(
            self._alternar_indisponiveis)
        linha_indisp.addWidget(
            self.btn_mostrar_indisponiveis)
        self.lbl_cat_contagem = _rotulo(
            "", cor="#a1a1aa")
        self.lbl_cat_contagem.setMinimumWidth(0)
        self.lbl_cat_contagem.setSizePolicy(
            QSizePolicy.Ignored, QSizePolicy.Preferred)
        linha_indisp.addWidget(self.lbl_cat_contagem, 1)
        layout.addLayout(linha_indisp)
        self.lista_catalogo = QVBoxLayout()
        self.lista_catalogo.setSpacing(6)
        layout.addLayout(self.lista_catalogo)
        linha_pag = QHBoxLayout()
        linha_pag.setSpacing(6)
        self.btn_cat_anterior = _botao("Anterior")
        self.btn_cat_anterior.clicked.connect(
            lambda: self._mudar_pagina_catalogo(-1))
        linha_pag.addWidget(self.btn_cat_anterior)
        self.lbl_cat_pagina = _rotulo("", cor="#a1a1aa")
        self.lbl_cat_pagina.setWordWrap(False)
        linha_pag.addWidget(self.lbl_cat_pagina)
        self.btn_cat_proxima = _botao("Próxima")
        self.btn_cat_proxima.clicked.connect(
            lambda: self._mudar_pagina_catalogo(1))
        linha_pag.addWidget(self.btn_cat_proxima)
        linha_pag.addStretch()
        layout.addLayout(linha_pag)
        layout.addStretch()
        return pagina

    # ----- indisponiveis do Catalogo (v7.8.5) --
    def _atualizar_interruptor_indisponiveis(self):
        if not hasattr(
                self, "btn_mostrar_indisponiveis"):
            return
        ligado = bool(getattr(
            self, "_mostrar_indisponiveis", False))
        self.btn_mostrar_indisponiveis.setText(
            "Mostrar indisponíveis: %s"
            % ("ligado" if ligado else "desligado"))
        self.btn_mostrar_indisponiveis.setStyleSheet(
            _ESTILO_BOTAO_ATIVO if ligado
            else _ESTILO_BOTAO)

    def definir_mostrar_indisponiveis(
            self, mostrar, persistir=True):
        """Liga/desliga o interruptor (clique ou
        comando 'mostra/esconde vozes
        indisponiveis'). Persiste fora do zip;
        paginacao recalcula sem pagina fantasma
        (quem clampa e o _atualizar_catalogo)."""
        self._mostrar_indisponiveis = bool(mostrar)
        salvo = True
        if persistir and voz_piper is not None:
            try:
                salvo = bool(voz_piper.
                    salvar_mostrar_indisponiveis_catalogo(
                        self._mostrar_indisponiveis))
            except Exception:
                salvo = False
        self._atualizar_interruptor_indisponiveis()
        self._atualizar_catalogo()
        if not salvo:
            self.lbl_resultado.setText(
                "Vale só agora, Senhor: não consegui "
                "guardar a escolha no PC.")
        elif self._mostrar_indisponiveis:
            self.lbl_resultado.setText(
                "Mostrando as indisponíveis no fim "
                "do Catálogo, Senhor, com o motivo "
                "e sem Baixar fingindo.")
        else:
            self.lbl_resultado.setText(
                "Indisponíveis escondidas, Senhor. "
                "Só pronta/baixável no Catálogo.")
        return salvo

    def _alternar_indisponiveis(self):
        self.definir_mostrar_indisponiveis(
            not bool(getattr(
                self, "_mostrar_indisponiveis",
                False)))

    def _botoes_voz(self, chave_confirmar, tamanho_mb,
                    instalado, ativo, externo,
                    acao_baixar, acao_desinstalar,
                    acao_testar, acao_usar,
                    pode_desinstalar=True):
        """Os 4 botoes de sempre, 28 px: Baixar
        (2 cliques com tamanho), Desinstalar
        (2 cliques; em uso/externo desabilitado),
        Testar (sem salvar), Usar (salva)."""
        botoes = []
        if instalado:
            b_baixar = _botao("Baixar")
            b_baixar.setEnabled(False)
            botoes.append(b_baixar)
        else:
            botoes.append(self._botao_baixar_confirmando(
                chave_confirmar, tamanho_mb, acao_baixar))
        if instalado and not ativo and not externo \
                and pode_desinstalar:
            botoes.append(self._botao_desinstalar(
                chave_confirmar, acao_desinstalar))
        else:
            b_des = _botao("Desinstalar")
            b_des.setEnabled(False)
            botoes.append(b_des)
        b_testar = _botao("Testar")
        b_testar.setEnabled(bool(instalado))
        b_testar.clicked.connect(
            lambda _: acao_testar())
        botoes.append(b_testar)
        b_usar = _botao("Em uso" if ativo else "Usar")
        b_usar.setEnabled(bool(instalado) and not ativo)
        if ativo:
            b_usar.setStyleSheet(_ESTILO_BOTAO_ATIVO)
        b_usar.clicked.connect(lambda _: acao_usar())
        botoes.append(b_usar)
        return botoes

    def _botoes_voz_manual(self, nome, ativo):
        """Voz manual (v7.8.1): Testar (sem salvar),
        Usar (salva a escolha) e Remover (2 cliques;
        so manual, em uso desabilitado). 28 px."""
        botoes = []
        b_testar = _botao("Testar")
        b_testar.clicked.connect(
            lambda _: self._chamar(
                "testar_modelo_voz", nome))
        botoes.append(b_testar)
        b_usar = _botao("Em uso" if ativo else "Usar")
        b_usar.setEnabled(not ativo)
        if ativo:
            b_usar.setStyleSheet(_ESTILO_BOTAO_ATIVO)
        b_usar.clicked.connect(
            lambda _: self._chamar(
                "usar_modelo_voz", nome))
        botoes.append(b_usar)
        botoes.append(self._botao_remover_manual(
            nome, ativo))
        return botoes

    def _botao_remover_manual(self, nome, ativo):
        chave = "manual:" + str(nome)
        confirmando = self._confirmando == chave
        b = _botao("Confirmar?" if confirmando
                   else "Remover")
        b.setObjectName("remover-manual-" + str(nome))
        if confirmando:
            b.setStyleSheet(_ESTILO_BOTAO_PERIGO)
        b.setEnabled(not ativo)
        if ativo:
            b.setToolTip(
                "Em uso, Senhor: troca de voz antes "
                "de remover.")
        def _clicar():
            if self._confirmando == chave:
                self._confirmando = None
                self._chamar("remover_voz_manual", nome)
            else:
                self._confirmando = chave
                self.lbl_resultado.setText(
                    "Remover essa voz manual, Senhor? "
                    "Clica de novo pra confirmar — só "
                    "ela sai.")
                self.atualizar_listas()
        b.clicked.connect(_clicar)
        return b

    def _por_pagina(self):
        """4 por pagina como sempre; painel baixo
        usa 3 pra lista nao comprimir/sobrepor
        linha (visto no screenshot v7.8.1)."""
        try:
            return 4 if self.height() >= 640 else 3
        except Exception:
            return 4

    def _atualizar_catalogo(self):
        if not hasattr(self, "lista_catalogo"):
            return
        _limpar_layout(self.lista_catalogo)
        try:
            todos = voz_piper.catalogo_vozes() \
                if voz_piper is not None else []
        except Exception:
            todos = []
        mostrar = bool(getattr(
            self, "_mostrar_indisponiveis", False))
        self._atualizar_interruptor_indisponiveis()
        # Filtro/contagem/paginacao puros (v7.8.5):
        # instalada/testavel primeiro, baixavel
        # depois, indisponivel so com o interruptor
        # ligado; pagina clampa, sem fantasma.
        if voz_piper is not None:
            itens, contagem = \
                voz_piper.filtrar_catalogo_vozes(
                    todos, mostrar)
            fatia, self._pag_catalogo, \
                total_paginas = \
                voz_piper.paginar_catalogo(
                    itens, self._pag_catalogo,
                    self._por_pagina())
            texto_contagem = \
                voz_piper.texto_contagem_catalogo(
                    contagem, mostrar)
        else:
            itens, fatia = [], []
            self._pag_catalogo = 0
            total_paginas = 1
            texto_contagem = (
                "Módulo da voz não carregou, Senhor.")
        if hasattr(self, "lbl_cat_contagem"):
            self.lbl_cat_contagem.setText(
                texto_contagem)
        self.lbl_cat_pagina.setText(
            "Página %d de %d (%d itens)" % (
                self._pag_catalogo + 1, total_paginas,
                len(itens)))
        self.btn_cat_anterior.setEnabled(
            self._pag_catalogo > 0)
        self.btn_cat_proxima.setEnabled(
            self._pag_catalogo < total_paginas - 1)
        if not fatia:
            self.lista_catalogo.addWidget(_rotulo(
                "Nenhuma voz pronta/baixável agora, "
                "Senhor.", cor="#fbbf24"))
        for item in fatia:
            if not item.get("disponivel"):
                texto = (
                    "%s — %s, pt-BR: %s, ~%d MB, %s, "
                    "%s. Indisponível: %s. Fonte: %s."
                    % (item["rotulo"], item["motor"],
                       item["pt_br"],
                       item["tamanho_mb"],
                       item["licenca"], item["peso"],
                       item["motivo"], item["fonte"]))
                b = _botao("Indisponível")
                b.setEnabled(False)
                self.lista_catalogo.addLayout(
                    self._linha_item(texto, [b]))
                continue
            estado = ("em uso" if item["ativo"] else
                      "instalada" if item["instalado"]
                      else "não instalada")
            if item["externo"]:
                estado += " (já no PC)"
            if item.get("manual"):
                # Voz manual (v7.8.1): fonte e o
                # arquivo dele, botoes proprios.
                if item["ativo"]:
                    estado += "; troca antes pra remover"
                texto = (
                    "%s — %s, motor %s, ~%d MB, %s. "
                    "Fonte: arquivos seus (manual)."
                    % (item["rotulo"],
                       item.get("descricao", "manual"),
                       item["motor"],
                       item["tamanho_mb"], estado))
                self.lista_catalogo.addLayout(
                    self._linha_item(
                        texto, self._botoes_voz_manual(
                            item["id"], item["ativo"])))
                continue
            if item["ativo"]:
                estado += "; troca antes pra desinstalar"
            texto = (
                "%s — %s, motor %s, ~%d MB, %s. %s. "
                "Fonte oficial: %s."
                % (item["rotulo"], item["genero"],
                   item["motor"], item["tamanho_mb"],
                   estado,
                   item.get("nota_baixar", ""),
                   item.get("fonte", "")))
            chave = item["chave"]
            botoes = self._botoes_voz(
                "catalogo:" + chave,
                item["tamanho_mb"], item["instalado"],
                item["ativo"], item["externo"],
                lambda chave=chave: self._chamar(
                    "baixar_candidata_voz", chave),
                lambda chave=chave:
                    self._desinstalar_candidata(chave),
                lambda chave=chave: self._chamar(
                    "testar_candidata_voz", chave),
                lambda chave=chave: self._chamar(
                    "usar_candidata_voz", chave))
            self.lista_catalogo.addLayout(
                self._linha_item(texto, botoes))

    def _desinstalar_candidata(self, chave):
        tipo, _, ident = str(chave or "").partition(":")
        if tipo == "modelo":
            self._chamar("desinstalar_modelo_voz", ident)
        elif tipo == "motor":
            self._chamar("desinstalar_motor",
                         ident.partition(":")[0])

    def _mostrar_subpagina(self, indice):
        self.paginas.setCurrentIndex(indice)
        nomes = ("Mordomo", "Voz", "Modelos", "Motores",
                 "Ouvido", "Catálogo")
        for nome, b in self.botoes_subpagina.items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO
                if nomes[indice] == nome else _ESTILO_BOTAO)
        self.atualizar_listas()

    # ------------------------------------------------ listas --
    def _linha_item(self, texto, botoes):
        linha = QHBoxLayout()
        linha.setSpacing(6)
        lbl = _rotulo(texto)
        lbl.setMinimumWidth(0)
        lbl.setSizePolicy(QSizePolicy.Ignored,
                          QSizePolicy.Preferred)
        linha.addWidget(lbl, 1)
        for b in botoes:
            linha.addWidget(b)
        return linha

    def _botao_desinstalar(self, chave, acao):
        confirmando = self._confirmando == chave
        b = _botao("Confirmar?" if confirmando
                   else "Desinstalar")
        if confirmando:
            b.setStyleSheet(_ESTILO_BOTAO_PERIGO)
        def _clicar():
            if self._confirmando == chave:
                self._confirmando = None
                acao()
            else:
                self._confirmando = chave
                self.lbl_resultado.setText(
                    "Clica de novo pra desinstalar, Senhor.")
                self.atualizar_listas()
        b.clicked.connect(_clicar)
        return b

    def _botao_baixar_confirmando(self, chave,
                                  tamanho_mb, acao):
        """Baixar so com sim explicito (v7.6.8): 1o
        clique mostra o tamanho e pede confirmacao;
        sem o 2o clique, zero download."""
        confirmando = self._confirmando == chave
        b = _botao("Confirmar? ~%d MB" % tamanho_mb
                   if confirmando else "Baixar")
        b.setStyleSheet(_ESTILO_BOTAO_VERDE)
        def _clicar():
            if self._confirmando == chave:
                self._confirmando = None
                acao()
            else:
                self._confirmando = chave
                self.lbl_resultado.setText(
                    "Baixar ~%d MB da fonte oficial, "
                    "Senhor? Clica de novo pra "
                    "confirmar — sem isso não baixo "
                    "nada." % tamanho_mb)
                self.atualizar_listas()
        b.clicked.connect(_clicar)
        return b

    def _atualizar_candidatas(self):
        if not hasattr(self, "lista_candidatas"):
            return
        _limpar_layout(self.lista_candidatas)
        if voz_piper is None:
            self.lista_candidatas.addWidget(_rotulo(
                "Módulo da voz não carregou, Senhor."))
            return
        todas = voz_piper.candidatas_mordomo()
        self._candidatas_cache = todas
        filtro = getattr(self, "_filtro_voz", "todas")
        candidatas = [c for c in todas
                      if filtro == "todas"
                      or c.get("genero") == filtro]
        for valor, b in getattr(
                self, "botoes_filtro_voz", {}).items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO if valor == filtro
                else _ESTILO_BOTAO)
        ativa = next((c for c in todas
                      if c["ativo"]), None)
        ultima = next((c for c in todas
                       if c["ultima_testada"]), None)
        self.lbl_mordomo_estado.setText(
            "Ativa: %s. Última testada: %s." % (
                ativa["rotulo"] if ativa
                else "nenhuma pronta",
                ultima["rotulo"] if ultima
                else "nenhuma ainda"))
        por_pagina = self._por_pagina()
        total_paginas = max(
            1, (len(candidatas) + por_pagina - 1)
            // por_pagina)
        self._pag_candidatas = max(
            0, min(self._pag_candidatas,
                   total_paginas - 1))
        inicio = self._pag_candidatas * por_pagina
        if hasattr(self, "lbl_cand_pagina"):
            self.lbl_cand_pagina.setText(
                "Página %d de %d (%d vozes)"
                % (self._pag_candidatas + 1,
                   total_paginas, len(candidatas)))
            self.btn_cand_anterior.setEnabled(
                self._pag_candidatas > 0)
            self.btn_cand_proxima.setEnabled(
                self._pag_candidatas
                < total_paginas - 1)
        for item in candidatas[inicio:inicio + por_pagina]:
            estado = ("ativa" if item["ativo"] else
                      "instalada" if item["instalado"]
                      else "não instalada")
            if item["externo"]:
                estado += " (já no PC)"
            if item["ultima_testada"] \
                    and not item["ativo"]:
                estado += ", última testada"
            texto = "%s — %s, motor %s, ~%d MB. %s." % (
                item["rotulo"], item["descricao"],
                item.get("motor", ""),
                item["tamanho_mb"], estado)
            if item.get("manual"):
                self.lista_candidatas.addLayout(
                    self._linha_item(
                        texto, self._botoes_voz_manual(
                            item["id"], item["ativo"])))
                continue
            chave = item["chave"]
            botoes = self._botoes_voz(
                "candidata:" + chave,
                item["tamanho_mb"], item["instalado"],
                item["ativo"], item["externo"],
                lambda chave=chave: self._chamar(
                    "baixar_candidata_voz", chave),
                lambda chave=chave:
                    self._desinstalar_candidata(chave),
                lambda chave=chave: self._chamar(
                    "testar_candidata_voz", chave),
                lambda chave=chave: self._chamar(
                    "usar_candidata_voz", chave))
            self.lista_candidatas.addLayout(
                self._linha_item(texto, botoes))

    def _atualizar_tres_oficiais(self):
        if not hasattr(self, "btn_baixar_tres_oficiais"):
            return
        if voz_piper is None:
            self.btn_baixar_tres_oficiais.setEnabled(
                False)
            self.lbl_tres_oficiais.setText(
                "Módulo da voz não carregou, Senhor.")
            return
        try:
            est = voz_piper.estado_tres_oficiais()
        except Exception:
            est = {"instaladas": 0, "faltando": [1],
                   "total_mb_faltando": 189}
        janela = self._janela()
        baixando = bool(getattr(
            janela, "_baixando_voz", False))
        if not est["faltando"]:
            self.btn_baixar_tres_oficiais.setText(
                "3 vozes oficiais prontas")
            self.btn_baixar_tres_oficiais.setEnabled(
                False)
            self.lbl_tres_oficiais.setText(
                "Faber, Cadu e Jeff no PC, Senhor. "
                "Testa cada uma na lista — mesma "
                "frase curta.")
        elif self._confirmando == "tres_oficiais":
            self.btn_baixar_tres_oficiais.setText(
                "Confirmar? ~%d MB"
                % est["total_mb_faltando"])
            self.btn_baixar_tres_oficiais.setEnabled(
                not baixando)
            self.lbl_tres_oficiais.setText(
                "Clica de novo pra baixar as que "
                "faltam, Senhor.")
        else:
            self.btn_baixar_tres_oficiais.setText(
                "Baixar as 3 vozes pt-BR oficiais")
            self.btn_baixar_tres_oficiais.setEnabled(
                not baixando)
            self.lbl_tres_oficiais.setText(
                "%d de 3 no PC; faltam ~%d MB. "
                "Baixar não troca a voz atual."
                % (est["instaladas"],
                   est["total_mb_faltando"]))

    def _baixar_tres_oficiais(self):
        # 2 cliques com o total (sim explicito);
        # sem o 2o, zero download.
        if voz_piper is None:
            return
        est = voz_piper.estado_tres_oficiais()
        if not est["faltando"]:
            self.lbl_resultado.setText(
                "As 3 já estão no PC, Senhor. "
                "Testa na lista.")
            self._atualizar_tres_oficiais()
            return
        if self._confirmando != "tres_oficiais":
            self._confirmando = "tres_oficiais"
            nomes = ", ".join(
                i["rotulo"] for i in est["faltando"])
            self.lbl_resultado.setText(
                "Baixar %s (~%d MB no total, fonte "
                "oficial), Senhor? Instalada eu "
                "pulo e a voz atual não troco. "
                "Clica de novo pra confirmar."
                % (nomes, est["total_mb_faltando"]))
            self._atualizar_tres_oficiais()
            return
        self._confirmando = None
        self._chamar("baixar_tres_vozes_oficiais")

    def atualizar_listas(self):
        if not hasattr(self, "lista_modelos"):
            return
        self._atualizar_tres_oficiais()
        self._atualizar_candidatas()
        self._atualizar_catalogo()
        self._atualizar_modelos()
        self._atualizar_motores()
        self._atualizar_whisper()
        self._atualizar_rodape()

    def _atualizar_modelos(self):
        _limpar_layout(self.lista_modelos)
        if voz_piper is None:
            self.lista_modelos.addWidget(_rotulo(
                "Módulo da voz não carregou, Senhor."))
            return
        itens = voz_piper.listar_modelos()
        # Paginacao (v7.8.1): manual + catalogo sem
        # estourar a tela nem criar rolagem nova.
        por_pagina = self._por_pagina()
        total_paginas = max(
            1, (len(itens) + por_pagina - 1)
            // por_pagina)
        self._pag_modelos = max(
            0, min(self._pag_modelos,
                   total_paginas - 1))
        inicio = self._pag_modelos * por_pagina
        if hasattr(self, "lbl_mod_pagina"):
            self.lbl_mod_pagina.setText(
                "Página %d de %d (%d modelos)" % (
                    self._pag_modelos + 1,
                    total_paginas, len(itens)))
            self.btn_mod_anterior.setEnabled(
                self._pag_modelos > 0)
            self.btn_mod_proxima.setEnabled(
                self._pag_modelos < total_paginas - 1)
        for item in itens[inicio:inicio + por_pagina]:
            estado = ("ativa" if item["ativo"] else
                      "instalado" if item["instalado"]
                      else "não instalado")
            if item["externo"]:
                estado += " (fora da minha pasta)"
            if voz_piper.ultima_testada().get(
                    "chave") == "modelo:" + item["id"] \
                    and not item["ativo"]:
                estado += ", última testada"
            if item.get("manual"):
                texto = (
                    "%s — %s, motor Piper, ~%d MB%s. "
                    "%s.") % (
                    item["rotulo"],
                    item.get("descricao",
                             "voz manual sua"),
                    item["tamanho_mb"],
                    ", pesada" if item["pesado"]
                    else "", estado)
                self.lista_modelos.addLayout(
                    self._linha_item(
                        texto, self._botoes_voz_manual(
                            item["id"], item["ativo"])))
                continue
            texto = ("%s — masculina, motor Piper, "
                     "~%d MB%s. %s.") % (
                item["rotulo"], item["tamanho_mb"],
                ", pesada" if item["pesado"] else "",
                estado)
            nome = item["id"]
            botoes = self._botoes_voz(
                "modelo:" + nome, item["tamanho_mb"],
                item["instalado"], item["ativo"],
                item["externo"],
                lambda nome=nome: self._chamar(
                    "baixar_modelo_voz", nome),
                lambda nome=nome: self._chamar(
                    "desinstalar_modelo_voz", nome),
                lambda nome=nome: self._chamar(
                    "testar_modelo_voz", nome),
                lambda nome=nome: self._chamar(
                    "usar_modelo_voz", nome))
            self.lista_modelos.addLayout(
                self._linha_item(texto, botoes))

    def _atualizar_motores(self):
        _limpar_layout(self.lista_motores)
        try:
            import motores_voz as _motores
            itens = _motores.listar()
        except Exception:
            itens = []
        for item in itens:
            if not item["disponivel"]:
                texto = ("%s — pt-BR, ~%d MB. "
                         "Indisponível: %s Fonte: %s."
                         % (item["rotulo"],
                            item["tamanho_mb"],
                            item["motivo"],
                            item.get("fonte", "")))
                b = _botao("Indisponível")
                b.setEnabled(False)
                self.lista_motores.addLayout(
                    self._linha_item(texto, [b]))
                continue
            estado = ("em uso" if item["ativo"] else
                      "instalado" if item["instalado"]
                      else "não instalado")
            texto = "%s — %s, ~%d MB, %s. %s." % (
                item["rotulo"], item["voz"],
                item["tamanho_mb"], item["impacto"], estado)
            nome = item["id"]
            botoes = self._botoes_voz(
                "motor:" + nome, item["tamanho_mb"],
                item["instalado"], item["ativo"], False,
                lambda nome=nome: self._chamar(
                    "baixar_motor", nome),
                lambda nome=nome: self._chamar(
                    "desinstalar_motor", nome),
                lambda nome=nome: self._chamar(
                    "testar_motor", nome),
                lambda nome=nome: self._chamar(
                    "usar_motor", nome),
                pode_desinstalar=(nome != "piper"))
            self.lista_motores.addLayout(
                self._linha_item(texto, botoes))

    def _atualizar_whisper(self):
        _limpar_layout(self.lista_whisper)
        try:
            import ouvido_whisper as _ouvido
            itens = _ouvido.listar()
        except Exception:
            itens = []
        for item in itens:
            estado = ("ativo" if item["ativo"] else
                      "instalado" if item["instalado"]
                      else "não instalado")
            if item["externo"]:
                estado += " (fora da minha pasta)"
            texto = "%s — português, ~%d MB, %s. %s." % (
                item["rotulo"], item["tamanho_mb"],
                item["nota"], estado)
            botoes = []
            if item["modelo_instalado"]:
                botoes.append(self._botao_desinstalar(
                    "whisper:" + item["id"],
                    lambda nome=item["id"]:
                    self._chamar("desinstalar_whisper",
                                 nome)))
            if item["instalado"]:
                b_testar = _botao("Testar ouvido")
                b_testar.clicked.connect(
                    lambda _, nome=item["id"]:
                    self._chamar("testar_whisper", nome))
                botoes.append(b_testar)
                b_usar = _botao(
                    "Desativar" if item["ativo"] else "Ativar")
                b_usar.clicked.connect(
                    lambda _, nome=item["id"],
                    ativo=item["ativo"]:
                    self._chamar("usar_whisper", nome,
                                 not ativo))
                botoes.append(b_usar)
            else:
                b_baixar = _botao("Baixar")
                b_baixar.setStyleSheet(_ESTILO_BOTAO_VERDE)
                b_baixar.clicked.connect(
                    lambda _, nome=item["id"]:
                    self._chamar("baixar_whisper", nome))
                botoes.append(b_baixar)
            self.lista_whisper.addLayout(
                self._linha_item(texto, botoes))

    # ------------------------------------------------ estado --
    def _janela(self):
        return self.janela_principal

    def _chamar(self, nome, *args):
        janela = self._janela()
        metodo = getattr(janela, nome, None)
        if callable(metodo):
            mensagem = metodo(*args)
            if mensagem:
                self.lbl_resultado.setText(str(mensagem))
        self.ao_entrar()

    # ---------- voz manual (v7.8.1) ----------
    def mostrar_guia_manual(self):
        """Comando 'adicionar voz manualmente' abre
        a aba e aponta o botao; escolher arquivo
        continua sendo clique dele."""
        self.lbl_resultado.setText(
            "Aqui, Senhor: clica em Adicionar voz "
            "manualmente (verde, no topo).")

    def _adicionar_voz_manual(self):
        """Pede os DOIS arquivos, um por vez, e
        entrega pro entalho verificar/testar/
        salvar. Cancelar diz o que faltou; nada
        e salvo pela metade."""
        casa = os.path.expanduser("~")
        onnx, _filtro = QFileDialog.getOpenFileName(
            self,
            "1 de 2: escolhe o modelo da voz (.onnx)",
            casa,
            "Voz Piper (*.onnx);;"
            "Todos os arquivos (*)")
        if not onnx:
            self.lbl_resultado.setText(
                "Cancelado, Senhor. Faltou o arquivo "
                ".onnx da voz; nada salvei.")
            return
        pasta = os.path.dirname(onnx) or casa
        companheiro, _filtro = \
            QFileDialog.getOpenFileName(
                self,
                "2 de 2: escolhe o companheiro "
                "(.onnx.json), mesmo nome da voz",
                pasta,
                "Companheiro da voz (*.onnx.json);;"
                "Todos os arquivos (*)")
        if not companheiro:
            self.lbl_resultado.setText(
                "Faltou o companheiro .onnx.json, "
                "Senhor. Nada salvei; clica de novo "
                "e escolhe os dois arquivos.")
            return
        self.lbl_resultado.setText(
            "Verificando os dois arquivos e "
            "testando a voz falando, Senhor. Só "
            "salvo se ela passar.")
        self._chamar("adicionar_voz_manual",
                     onnx, companheiro)

    def _cancelar(self):
        self._chamar("cancelar_download_voz")

    # ---------- ajustes pendentes (v7.6.8) ----------
    def _ajustes_salvos(self):
        janela = self._janela()
        return {
            "tom": getattr(janela, "voz_tom", "normal"),
            "pausa": getattr(janela, "voz_pausa",
                             "curta"),
            "velocidade": getattr(
                janela, "voz_velocidade", "mordomo"),
        }

    def _ajuste_pendente_set(self, tom=None, pausa=None,
                             velocidade=None):
        if self._ajuste_pendente is None:
            self._ajuste_pendente = self._ajustes_salvos()
        if tom is not None:
            self._ajuste_pendente["tom"] = tom
        if pausa is not None:
            self._ajuste_pendente["pausa"] = pausa
        if velocidade is not None:
            self._ajuste_pendente["velocidade"] = \
                velocidade
        self._atualizar_ajustes_ui()

    def _atualizar_ajustes_ui(self):
        if not hasattr(self, "botoes_tom"):
            return
        pendente = self._ajuste_pendente \
            or self._ajustes_salvos()
        for valor, b in self.botoes_tom.items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO
                if pendente["tom"] == valor
                else _ESTILO_BOTAO)
        for valor, b in self.botoes_pausa.items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO
                if pendente["pausa"] == valor
                else _ESTILO_BOTAO)
        for valor, b in self.botoes_vel_mordomo.items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO
                if pendente["velocidade"] == valor
                else _ESTILO_BOTAO)
        sujo = self._ajuste_pendente is not None and \
            self._ajuste_pendente != self._ajustes_salvos()
        self.lbl_ajuste.setText(
            "Ajuste não salvo, Senhor: testa e só "
            "depois salva." if sujo else
            "Ajuste salvo é o que está marcado.")
        self._atualizar_rodape()

    # ---------- rodape fixo Testar/Salvar (v7.7.5) --
    def _ajuste_sujo(self):
        return self._ajuste_pendente is not None and \
            self._ajuste_pendente != self._ajustes_salvos()

    def _escolha_pendente(self):
        """Ultima testada instalada e fora de uso =
        escolha esperando o Salvar do rodape."""
        for c in getattr(self, "_candidatas_cache", []):
            if c.get("ultima_testada") \
                    and c.get("instalado") \
                    and not c.get("ativo"):
                return c
        return None

    def _atualizar_rodape(self):
        if not hasattr(self, "btn_salvar_rodape"):
            return
        escolha = self._escolha_pendente()
        sujo = self._ajuste_sujo()
        self.btn_salvar_rodape.setEnabled(
            bool(escolha) or sujo)
        if escolha and sujo:
            texto = ("Pendente: %s + ajuste. Salvar "
                     "grava os dois." % escolha["rotulo"])
        elif escolha:
            texto = ("Pendente: usar %s. Salvar grava; "
                     "Testar não salva."
                     % escolha["rotulo"])
        elif sujo:
            texto = ("Ajuste pendente. Salvar grava; "
                     "Testar não salva.")
        else:
            texto = ("Nada pendente, Senhor. Testar "
                     "fala a frase padrão sem salvar.")
        self.lbl_rodape.setText(texto)

    def _testar_rodape(self):
        # Frase padrao, sem salvar nada: ajuste
        # pendente testa o ajuste; senao a ultima
        # testada/voz em uso (quem decide e o
        # entalho, sem trocar a escolha salva).
        if self._ajuste_sujo():
            self._testar_ajuste()
            return
        self._chamar("testar_rodape_voz")
        self._atualizar_rodape()

    def _salvar_rodape(self):
        janela = self._janela()
        salvar = getattr(janela, "salvar_rodape_voz", None)
        if not callable(salvar):
            self.lbl_resultado.setText(
                "Nada mudou, Senhor.")
            return
        pendente = dict(self._ajuste_pendente) \
            if self._ajuste_sujo() else None
        mensagem = salvar(pendente)
        self._ajuste_pendente = None
        if mensagem:
            self.lbl_resultado.setText(str(mensagem))
        self.ao_entrar()

    def _testar_ajuste(self):
        pendente = self._ajuste_pendente \
            or self._ajustes_salvos()
        self._chamar("testar_ajustes_voz",
                     pendente["tom"], pendente["pausa"],
                     pendente["velocidade"])

    def _salvar_ajuste(self):
        pendente = self._ajuste_pendente \
            or self._ajustes_salvos()
        self._chamar("salvar_ajustes_voz",
                     pendente["tom"], pendente["pausa"],
                     pendente["velocidade"])
        self._ajuste_pendente = None
        self._atualizar_ajustes_ui()

    def _voltar_padrao(self):
        self._chamar("voltar_padrao_voz")
        self._ajuste_pendente = None
        self._atualizar_ajustes_ui()

    def ao_entrar(self):
        janela = self._janela()
        ligada = bool(getattr(janela, "voz_ligada", False))
        volume = getattr(janela, "voz_volume", 90)
        velocidade = getattr(janela, "voz_velocidade",
                             "mordomo")
        self.btn_ligada.setStyleSheet(
            _ESTILO_BOTAO_ATIVO if ligada else _ESTILO_BOTAO)
        self.btn_desligada.setStyleSheet(
            _ESTILO_BOTAO if ligada else _ESTILO_BOTAO_ATIVO)
        for valor, b in self.botoes_volume.items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO
                if int(volume or 0) == valor
                else _ESTILO_BOTAO)
        for valor, b in self.botoes_velocidade.items():
            b.setStyleSheet(
                _ESTILO_BOTAO_ATIVO
                if velocidade == valor else _ESTILO_BOTAO)
        self.atualizar_palmas()
        self.atualizar_listas()
        self._atualizar_ajustes_ui()
        if voz_piper is None:
            self.lbl_estado.setText(
                "Módulo da voz não carregou, Senhor.")
            self.btn_baixar.setEnabled(False)
            return
        est = voz_piper.estado()
        if est["pronto"]:
            self.lbl_estado.setText(
                "Voz pronta, Senhor. "
                + ("Falando frases curtas." if ligada
                   else "Desligada por você."))
            self.btn_baixar.setText("Piper já pronto")
            self.btn_baixar.setEnabled(False)
        else:
            self.lbl_estado.setText(
                voz_piper.texto_falta(est=est))
            self.btn_baixar.setText(
                "Baixar só a voz pt-BR"
                if est.get("falta") == ["voz"] else
                "Baixar só o Piper"
                if est.get("falta") == ["piper"] else
                "Baixar Piper + voz pt-BR")
            self.btn_baixar.setEnabled(
                not bool(getattr(janela, "_baixando_voz",
                                 False)))

    def atualizar_palmas(self):
        try:
            import palmas as _palmas
            estado = _palmas.carregar_estado()
            janela = self._janela()
            ouvindo = bool(getattr(
                janela, "palmas_ouvindo", False))
            erro = str(getattr(
                janela, "palmas_erro", "") or "")
            self.lbl_mic_palmas.setText(
                _palmas.texto_estado(estado, ouvindo, erro))
            self.btn_palmas_ligar.setStyleSheet(
                _ESTILO_BOTAO_ATIVO if estado["ligado"]
                else _ESTILO_BOTAO)
            self.btn_palmas_desligar.setStyleSheet(
                _ESTILO_BOTAO if estado["ligado"]
                else _ESTILO_BOTAO_ATIVO)
            for valor, b in self.botoes_sensibilidade.items():
                b.setStyleSheet(
                    _ESTILO_BOTAO_ATIVO
                    if estado["sensibilidade"] == valor
                    else _ESTILO_BOTAO)
        except Exception:
            pass

    def _aplicar_palmas(self, ligado=None,
                        sensibilidade=None):
        janela = self._janela()
        aplicar = getattr(janela, "aplicar_palmas", None)
        if callable(aplicar):
            mensagem = aplicar(
                ligado=ligado,
                sensibilidade=sensibilidade)
            if mensagem:
                self.lbl_resultado.setText(mensagem)
        self.atualizar_palmas()

    def _aplicar(self, ligada=None, volume=None,
                 velocidade=None):
        janela = self._janela()
        aplicar = getattr(janela, "aplicar_voz", None)
        if callable(aplicar):
            mensagem = aplicar(ligada=ligada, volume=volume,
                               velocidade=velocidade)
            if mensagem:
                self.lbl_resultado.setText(mensagem)
        self.ao_entrar()

    def _testar(self):
        janela = self._janela()
        testar = getattr(janela, "testar_voz", None)
        if callable(testar):
            mensagem = testar()
            if mensagem:
                self.lbl_resultado.setText(mensagem)
        self.ao_entrar()

    def _baixar(self):
        # Sim explicito (v7.6.8): 1o clique pede
        # confirmacao com o tamanho; sem o 2o, zero
        # download. Piper/voz ja no PC nem chega aqui
        # (botao desabilitado quando pronto).
        if self._confirmando != "piper_voz":
            self._confirmando = "piper_voz"
            self.lbl_resultado.setText(
                "Baixar o que falta (~90 MB no total), "
                "Senhor? Clica de novo pra confirmar "
                "— sem isso não baixo nada.")
            self.btn_baixar.setText("Confirmar baixar?")
            return
        self._confirmando = None
        janela = self._janela()
        baixar = getattr(janela, "baixar_voz", None)
        if callable(baixar):
            mensagem = baixar()
            if mensagem:
                self.lbl_resultado.setText(mensagem)
        self.ao_entrar()

    # -- progresso vindo do entalho (thread -> sinal) --
    def atualizar_progresso_download(self, pct, rotulo=""):
        self.barra_download.setVisible(True)
        self.btn_cancelar.setVisible(True)
        try:
            self.barra_download.setValue(
                max(0, min(100, int(pct))))
        except Exception:
            pass
        if rotulo:
            self.lbl_resultado.setText(
                "%s %d%%" % (rotulo, int(pct or 0)))
        self.btn_baixar.setEnabled(False)
        if hasattr(self, "btn_baixar_tres_oficiais"):
            self.btn_baixar_tres_oficiais.setEnabled(
                False)

    def download_terminou(self, ok, mensagem=""):
        self.barra_download.setVisible(False)
        self.btn_cancelar.setVisible(False)
        if mensagem:
            self.lbl_resultado.setText(mensagem)
        self.ao_entrar()
