# atualizador_tela.py — Ultron v7.5.2 (base v6.9.3)
# v7.5.2: atualizacao recusada/falha ao aplicar vira
# relatorio pra Muse no correio (log_reinicio, 1 por
# episodio, sanitizado, sem caminho do zip).
# v6.9.3: interruptor proprio "Correio" (desligado de
# fabrica) pra autoatualizacao pelo correio/Dropbox:
# desligado, zip novo na pasta do correio so avisa uma
# vez na Conversa; ligado, valida/instala/reinicia
# pelo mesmo caminho seguro. A vigia e o mesmo timer
# leve de 60 s, so listando a pasta local.
# Area "Atualizar o Ultron", que na v6.7.6 mudou de casa: saiu
# da tela Habitos e foi pra tela Ultron (a antiga Entalho, que
# ganhou o nome Ultron no menu). O habito "Atualizar o Ultron"
# continua na tela Habitos e continua sendo marcado a cada
# atualizacao aplicada (atualizador.py grava no habitos.json).
#
#   - Manual: arrastar o zip pra area tracejada ou botao
#     "Escolher zip". Valida, faz backup, troca so os arquivos
#     do pacote (dados/chaves preservados), reinicia pelo
#     caminho robusto e avisa na Conversa ao voltar.
#   - "Voltar pra versao anterior": restaura o backup mais
#     recente (criado sozinho antes de cada atualizacao).
#   - Interruptor "Automatica" (desligado de fabrica): ligado,
#     vigia a pasta Downloads procurando ultron-v*.zip mais
#     novo que a versao atual e aplica sozinho, com as mesmas
#     protecoes. NADA e baixado da internet pelo Ultron: so zip
#     que o Carlos baixou. O timer da vigia (60 s) vive AQUI,
#     uma instancia so -- a tela Habitos nao vigia mais nada.
# O nucleo (validacao/backup/troca/rollback) vive em
# atualizador.py, sem Qt. Aqui e so a tela, compacta pra caber
# na tela Ultron sem rolagem (regra: 1 QScrollArea, so na
# Conversa). Botoes de 28 px, sem QComboBox.
import os

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QFrame,
                             QFileDialog, QMessageBox)
from PyQt5.QtCore import Qt, QTimer

try:
    import atualizador
except Exception:
    atualizador = None

# De quanto em quanto tempo confere a pasta Downloads quando a
# atualizacao automatica esta ligada (leve: so lista a pasta).
INTERVALO_AUTO_MS = 60000


class AreaSoltarZip(QFrame):
    """Area tracejada de arrastar-e-soltar o zip da atualizacao."""

    def __init__(self, ao_soltar, parent=None):
        super().__init__(parent)
        self._ao_soltar = ao_soltar
        self.setAcceptDrops(True)
        self.setFixedHeight(34)
        self._estilo(False)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(8, 2, 8, 2)
        self.lbl = QLabel(
            "Arraste o zip da atualização pra cá (ultron-vX.Y.zip)")
        self.lbl.setAlignment(Qt.AlignCenter)
        self.lbl.setWordWrap(True)
        self.lbl.setStyleSheet("color: #a1a1aa; font-size: 12px;")
        lay.addWidget(self.lbl)

    def _estilo(self, destacado):
        cor = "#a3e635" if destacado else "#3f3f46"
        fundo = "#1a2e05" if destacado else "#18191d"
        self.setStyleSheet(
            "QFrame { background-color: %s; border: 2px dashed %s;"
            " border-radius: 10px; }" % (fundo, cor))

    def _zip_do_evento(self, event):
        dados = event.mimeData()
        if not dados.hasUrls():
            return None
        for url in dados.urls():
            caminho = url.toLocalFile()
            if caminho and caminho.lower().endswith(".zip"):
                return caminho
        return None

    def dragEnterEvent(self, event):
        if self._zip_do_evento(event):
            self._estilo(True)
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self, event):
        self._estilo(False)

    def dropEvent(self, event):
        self._estilo(False)
        caminho = self._zip_do_evento(event)
        if caminho:
            event.acceptProposedAction()
            self._ao_soltar(caminho)
        else:
            event.ignore()


class AreaAtualizarUltron(QWidget):
    """Area de atualizacao embutida na tela Ultron.

    janela_principal: quem sabe reiniciar (reiniciar_ultron).
    ao_mudar_habitos: callback pra tela Habitos reler o
    habitos.json depois que o habito e marcado.
    """

    def __init__(self, parent=None, tamanho_padrao=13,
                 janela_principal=None, ao_mudar_habitos=None):
        super().__init__(parent)
        self.tamanho_atual = tamanho_padrao
        self.janela_principal = janela_principal or parent
        self.ao_mudar_habitos = ao_mudar_habitos
        self._atualizando = False
        # Testes podem desligar o reinicio de verdade.
        self.reiniciar_apos_atualizar = True
        # Pasta vigiada pela atualizacao automatica (testes
        # apontam pra uma Downloads falsa).
        self.pasta_downloads = None

        caixa = QVBoxLayout(self)
        caixa.setContentsMargins(0, 0, 0, 0)
        caixa.setSpacing(4)
        titulo = QLabel("Atualizar o Ultron")
        titulo.setStyleSheet(
            f"font-size: {self.tamanho_atual + 2}px; "
            "font-weight: bold;")
        caixa.addWidget(titulo)

        self.area_zip = AreaSoltarZip(self.atualizar_com_zip)
        caixa.addWidget(self.area_zip)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.btn_escolher_zip = QPushButton("Escolher zip")
        self.btn_escolher_zip.setFixedHeight(28)
        self.btn_escolher_zip.setCursor(Qt.PointingHandCursor)
        self.btn_escolher_zip.clicked.connect(self._escolher_zip)
        linha.addWidget(self.btn_escolher_zip)
        self.btn_voltar = QPushButton("Voltar pra versão anterior")
        self.btn_voltar.setFixedHeight(28)
        self.btn_voltar.setCursor(Qt.PointingHandCursor)
        self.btn_voltar.clicked.connect(
            lambda: self.voltar_versao_anterior())
        linha.addWidget(self.btn_voltar)
        self.btn_auto = QPushButton("")
        self.btn_auto.setFixedHeight(28)
        self.btn_auto.setCheckable(True)
        self.btn_auto.setCursor(Qt.PointingHandCursor)
        self.btn_auto.setToolTip(
            "Atualização automática: ligado, vigio sua pasta "
            "Downloads e aplico sozinho um ultron-v*.zip mais "
            "novo que você baixar. Eu não baixo nada da internet.")
        self.btn_auto.clicked.connect(self._alternar_automatica)
        linha.addWidget(self.btn_auto)
        linha.addStretch()
        caixa.addLayout(linha)

        # Autoatualizacao pelo correio (v6.9.3): toggle
        # proprio, desligado de fabrica.
        linha_correio = QHBoxLayout()
        linha_correio.setSpacing(6)
        self.btn_auto_correio = QPushButton("")
        self.btn_auto_correio.setFixedHeight(28)
        self.btn_auto_correio.setCheckable(True)
        self.btn_auto_correio.setCursor(
            Qt.PointingHandCursor)
        self.btn_auto_correio.setToolTip(
            "Atualização pelo correio: ligado, zip novo "
            "do Ultron que chegar na caixa do correio "
            "(Dropbox) eu valido, instalo com backup e "
            "reinicio avisando. Desligado, só aviso que "
            "chegou — não instalo nada sozinho.")
        self.btn_auto_correio.clicked.connect(
            self._alternar_automatica_correio)
        linha_correio.addWidget(self.btn_auto_correio)
        linha_correio.addStretch()
        caixa.addLayout(linha_correio)
        # Pasta do correio vigiada (testes apontam pra
        # uma pasta falsa).
        self.pasta_correio = None

        self.lbl_atualizar = QLabel("")
        self.lbl_atualizar.setWordWrap(True)
        self.lbl_atualizar.setStyleSheet(
            "color: #a1a1aa; font-size: 11px;")
        caixa.addWidget(self.lbl_atualizar)

        self._atualizar_area_atualizar()

        # Vigia da atualizacao automatica: timer leve, so age se
        # o interruptor estiver ligado (desligado de fabrica).
        # Uma instancia so, aqui na tela Ultron (v6.7.6).
        self._timer_auto = QTimer(self)
        self._timer_auto.timeout.connect(
            self.verificar_atualizacao_automatica)
        self._timer_auto.timeout.connect(
            self.verificar_atualizacao_correio)
        self._timer_auto.start(INTERVALO_AUTO_MS)

    def _versao_atual(self):
        if atualizador is None:
            return ""
        try:
            return atualizador.garantir_versao_atual()
        except Exception:
            return ""

    def _atualizar_area_atualizar(self, mensagem=None):
        if atualizador is None:
            self.lbl_atualizar.setText(
                "O arquivo atualizador.py não está na pasta do "
                "Ultron (cópia incompleta) — atualizar pelo zip "
                "não funciona sem ele.")
            self.btn_escolher_zip.setEnabled(False)
            self.btn_voltar.setEnabled(False)
            self.btn_auto.setEnabled(False)
            self.btn_auto.setText("Automática: —")
            self.btn_auto_correio.setEnabled(False)
            self.btn_auto_correio.setText("Correio: —")
            return
        versao = self._versao_atual() or "?"
        ligada = False
        ligada_correio = False
        tem_backup = False
        try:
            ligada = atualizador.automatica_ligada()
            ligada_correio = \
                atualizador.automatica_correio_ligada()
            tem_backup = bool(atualizador.backup_mais_recente())
        except Exception:
            pass
        self.btn_auto_correio.setChecked(ligada_correio)
        self.btn_auto_correio.setText(
            "Correio: %s" % ("ligada" if ligada_correio
                             else "desligada"))
        self.btn_auto_correio.setStyleSheet(
            "background-color: #263318; color: #a3e635; "
            "border: 1px solid #365314; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; padding: 2px 8px;"
            if ligada_correio else
            "background-color: #18191d; color: #a1a1aa; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "font-size: 12px; padding: 2px 8px;")
        self.btn_auto.setChecked(ligada)
        self.btn_auto.setText(
            "Automática: %s" % ("ligada" if ligada else "desligada"))
        self.btn_auto.setStyleSheet(
            "background-color: #263318; color: #a3e635; "
            "border: 1px solid #365314; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; padding: 2px 8px;"
            if ligada else
            "background-color: #18191d; color: #a1a1aa; "
            "border: 1px solid #27272a; border-radius: 6px; "
            "font-size: 12px; padding: 2px 8px;")
        self.btn_voltar.setEnabled(
            tem_backup and not self._atualizando)
        if mensagem:
            self.lbl_atualizar.setText(mensagem)
        else:
            self.lbl_atualizar.setText(
                "Versão atual: %s. Backup dos .py antes, dados e "
                "chaves preservados. Automática ligada: vigio a "
                "Downloads e aplico sozinho o zip mais novo que "
                "você baixar — não baixo nada da internet."
                % versao)

    def _escolher_zip(self):
        caminho, _ = QFileDialog.getOpenFileName(
            self, "Escolher o zip da atualização do Ultron",
            os.path.expanduser("~/Downloads"),
            "Zip do Ultron (*.zip)")
        if caminho:
            self.atualizar_com_zip(caminho)

    def _confirmar(self, titulo, texto):
        resposta = QMessageBox.question(
            self, titulo, texto,
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        return resposta == QMessageBox.Yes

    def _reiniciar(self):
        if not self.reiniciar_apos_atualizar:
            return False
        pai = self.janela_principal
        reiniciar = getattr(pai, "reiniciar_ultron", None)
        if callable(reiniciar):
            return bool(reiniciar(origem="atualizacao"))
        return False

    def _avisar_habitos(self):
        # O habito e marcado quando a nova versao abre de
        # verdade (v6.7.8); aqui so pede pra tela Habitos reler
        # quando ela aparecer.
        if callable(self.ao_mudar_habitos):
            try:
                self.ao_mudar_habitos()
            except Exception:
                pass


    def _relatar_erro_atualizacao(self, etapa, exc):
        try:
            import log_reinicio as _log_erro
            _log_erro.relatar_erro_async({
                "area": "atualizacao",
                "tentou": etapa,
                "aconteceu": "%s: %s" % (
                    type(exc).__name__,
                    str(exc).replace("\n", " ")[:160]),
                "causa_possivel": "zip invalido/incompleto "
                                  "ou arquivo travado no PC"})
        except Exception:
            pass

    def atualizar_com_zip(self, caminho, confirmar=True):
        """Atualizacao manual pelo zip. Devolve o resultado do
        atualizador ou None se recusado/cancelado."""
        if atualizador is None or self._atualizando:
            return None
        try:
            info = atualizador.validar_zip(caminho)
        except Exception as exc:
            self._ultimo_erro_zip = str(exc)
            self._relatar_erro_atualizacao(
                "validar o zip de atualizacao", exc)
            self._atualizar_area_atualizar(
                "Zip recusado, Senhor — registrei o "
                "erro pra Muse no correio.")
            return None
        versao = info.get("versao") or "nova"
        if confirmar and not self._confirmar(
                "Atualizar o Ultron",
                "Atualizar pra %s?\n\nGuardo backup dos .py "
                "atuais antes, preservo seus dados e chaves, "
                "reinicio sozinho e aviso na Conversa. Se der "
                "ruim, dá pra voltar aqui na tela Ultron."
                % versao):
            self._atualizar_area_atualizar(
                "Atualização cancelada — não mexi em nada.")
            return None
        self._atualizando = True
        try:
            resultado = atualizador.aplicar_atualizacao(caminho)
        except Exception as exc:
            self._atualizando = False
            self._ultimo_erro_zip = str(exc)
            self._relatar_erro_atualizacao(
                "aplicar a atualizacao", exc)
            self._atualizar_area_atualizar(
                "Zip recusado, Senhor — registrei o "
                "erro pra Muse no correio.")
            return None
        self._atualizando = False
        self._avisar_habitos()
        self._atualizar_area_atualizar(
            "Atualizei, Senhor. Estou reiniciando.")
        if not self._reiniciar():
            self._atualizar_area_atualizar(
                "Atualizei pra %s, mas o reinício não foi. "
                "Fecha e abre o Ultron de novo: na abertura ele "
                "reconhece a versão, marca o hábito e avisa na "
                "Conversa."
                % (resultado.get("versao") or versao))
        return resultado

    def voltar_versao_anterior(self, confirmar=True):
        if atualizador is None or self._atualizando:
            return None
        if confirmar and not self._confirmar(
                "Voltar pra versão anterior",
                "Restaurar o backup da última atualização? "
                "Seus dados e chaves não são tocados. Depois "
                "eu reinicio sozinho."):
            return None
        self._atualizando = True
        try:
            resultado = atualizador.voltar_versao_anterior()
        except Exception as exc:
            self._atualizando = False
            self._atualizar_area_atualizar(
                "Não voltei, Senhor: %s" % exc)
            return None
        self._atualizando = False
        self._atualizar_area_atualizar(
            "Voltei pra %s. Reiniciando..."
            % (resultado.get("versao") or "versão anterior"))
        if not self._reiniciar():
            self._atualizar_area_atualizar(
                "Voltei pra %s. Fecha e abre o Ultron de novo "
                "pra valer." % (resultado.get("versao")
                                 or "versão anterior"))
        return resultado

    def _alternar_automatica(self):
        if atualizador is None:
            return
        ligada = self.btn_auto.isChecked()
        try:
            atualizador.definir_automatica(ligada)
        except Exception:
            pass
        if ligada:
            self._atualizar_area_atualizar(
                "Atualização automática ligada: vou vigiar sua "
                "pasta Downloads e, achando um ultron-v*.zip "
                "mais novo que você baixou, atualizo, reinicio "
                "e aviso na Conversa — tudo sozinho. Eu não "
                "baixo nada da internet.")
            QTimer.singleShot(
                300, self.verificar_atualizacao_automatica)
        else:
            self._atualizar_area_atualizar(
                "Atualização automática desligada. Atualizar "
                "continua manual, arrastando o zip aqui na "
                "tela Ultron.")

    def _alternar_automatica_correio(self):
        if atualizador is None:
            return
        ligada = self.btn_auto_correio.isChecked()
        try:
            atualizador.definir_automatica_correio(ligada)
        except Exception:
            pass
        if ligada:
            self._atualizar_area_atualizar(
                "Atualização pelo correio ligada: zip "
                "novo do Ultron que chegar na caixa do "
                "correio (Dropbox) eu valido, instalo "
                "com backup, reinicio e aviso na "
                "Conversa — tudo sozinho.")
            QTimer.singleShot(
                300, self.verificar_atualizacao_correio)
        else:
            self._atualizar_area_atualizar(
                "Atualização pelo correio desligada: "
                "zip novo que chegar pelo Dropbox eu "
                "só aviso na Conversa, não instalo "
                "nada sozinho.")

    def verificar_atualizacao_correio(self):
        """Um ciclo da vigia da pasta do correio.
        Desligada com zip novo: avisa uma vez na
        Conversa, sem instalar. Ligada: atualiza e
        reinicia. Sem zip novo: silencio."""
        if atualizador is None or self._atualizando:
            return {"acao": "ocupado"}
        try:
            resultado = \
                atualizador.verificar_automatica_correio(
                    pasta_correio=self.pasta_correio)
        except Exception as exc:
            return {"acao": "erro", "motivo": str(exc)}
        acao = resultado.get("acao")
        pai = self.janela_principal
        avisar = getattr(pai, "adicionar_mensagem_ultron",
                         None)
        if acao == "avisar":
            versao = resultado.get("versao") or "nova"
            texto = ("Chegou o Ultron %s pelo correio, "
                     "Senhor! A atualização automática "
                     "pelo correio tá desligada, então "
                     "não instalei nada. Pra instalar: "
                     "arrasta o zip aqui na tela Ultron, "
                     "ou liga o interruptor Correio."
                     % versao)
            self._atualizar_area_atualizar(texto)
            if callable(avisar):
                try:
                    avisar(texto)
                except Exception:
                    pass
        elif acao == "atualizou":
            self._avisar_habitos()
            self._atualizar_area_atualizar(
                "Achei %s no correio e atualizei sozinho "
                "pra %s. Reiniciando..."
                % (os.path.basename(resultado.get("zip")
                                    or ""),
                   resultado.get("versao")
                   or "versão nova"))
            self._reiniciar()
        elif acao == "recusou":
            self._atualizar_area_atualizar(
                "Achei %s no correio, mas recusei: %s "
                "Não mexi em nada e não vou ficar "
                "tentando esse mesmo arquivo."
                % (os.path.basename(resultado.get("zip")
                                    or ""),
                   resultado.get("motivo")
                   or "zip inválido"))
        return resultado

    def verificar_atualizacao_automatica(self):
        """Um ciclo da vigia de Downloads. Desligada, nao faz
        nada. Ligada com zip mais novo valido: atualiza,
        reinicia e o aviso sai na Conversa ao voltar."""
        if atualizador is None or self._atualizando:
            return {"acao": "ocupado"}
        try:
            resultado = atualizador.verificar_automatica(
                downloads=self.pasta_downloads)
        except Exception as exc:
            return {"acao": "erro", "motivo": str(exc)}
        acao = resultado.get("acao")
        if acao == "atualizou":
            self._avisar_habitos()
            self._atualizar_area_atualizar(
                "Achei %s na Downloads e atualizei sozinho "
                "pra %s. Reiniciando..."
                % (os.path.basename(resultado.get("zip") or ""),
                   resultado.get("versao") or "versão nova"))
            self._reiniciar()
        elif acao == "recusou":
            self._atualizar_area_atualizar(
                "Achei %s na Downloads, mas recusei: %s "
                "Não mexi em nada e não vou ficar tentando "
                "esse mesmo arquivo."
                % (os.path.basename(resultado.get("zip") or ""),
                   resultado.get("motivo") or "zip inválido"))
        return resultado
