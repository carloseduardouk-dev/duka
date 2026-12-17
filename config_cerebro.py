# config_cerebro.py — Ultron v7.9.2 (base v7.9.1)
# v7.9.2: aba Cerebro mostra limites/custo honestos
# + contagem local/cooldown (failover leve).
# v7.2.6: automatico padrao, tela Cerebros simples
# (estado/limite/ultima troca/forcar), local recomendado
# qwen3.5:4b em um passo.
# v6.7.3: a aba ganha a pagina Diagnostico da TelaCerebro
# (estado de cada cerebro + Testar cerebros); atualizar()
# tambem refresca o diagnostico.
# Aba "Cérebro" da janela de Configurações (config_window.py).
#
# Reutiliza TelaCerebro de cerebro.py, sem duplicar lógica: os 3 modos
# (Automático / Eu escolho / No meu PC), Groq/Gemini com chave, seletor
# de modelo, Testar com tempo, aprendizado (cerebro_stats.json) e o
# mini-grafo galáxia são os mesmos da tela Cérebro. Tudo continua
# salvando no mesmo lugar de antes (gemini_config.json,
# groq_config.json, memoria_ultron.json, cerebro_stats.json) e o chat
# da janela principal continua usando resolver_provedor() sem mudar
# nada — esta aba só mexe nos mesmos atributos da janela principal
# (modo_cerebro, cerebro_ativo, chave_groq, chave_gemini, modelo_*).
#
# Regras seguidas (as mesmas da v5.3/v5.4):
# - PyQt5, 1 QScrollArea no app, so na Conversa (v6.7.6), sem QComboBox
# - sem float no QPainter (isso vive em memoria_grafo.py, int() + try/except)
# - sem HTML <font> em QPushButton (no Mint mostra o código literal)
# - botões pequenos de 28 px em grade, sem guardar documento,
#   sem copiar marca/texto de ninguém, sem ativar voz.
from types import SimpleNamespace

from PyQt5.QtWidgets import QWidget, QVBoxLayout

try:
    from cerebro import (
        TelaCerebro,
        carregar_gemini_config,
        carregar_groq_config,
        MODELO_PADRAO_GROQ,
        MODELO_PADRAO_GEMINI,
    )
except Exception:  # pragma: no cover - só se cerebro.py faltar
    TelaCerebro = None
    carregar_gemini_config = carregar_groq_config = None
    MODELO_PADRAO_GROQ = MODELO_PADRAO_GEMINI = ""


class TelaCerebroTab(QWidget):
    """Aba Cérebro da tela de Configurações.

    Uso: TelaCerebroTab(janela_principal) — a janela principal é a
    mesma do entalho (dona do chat, do modo_cerebro e das chaves).
    A aba embute a TelaCerebro inteira: página 0 "Cérebro" (modos,
    provedores, modelos, chaves) e página 1 "Grafo e teste"
    (mini-grafo galáxia 500x220 + Testar esta IA).
    """

    def __init__(self, janela_principal=None, tamanho_padrao=13):
        super().__init__()
        if janela_principal is None:
            # Só para teste isolado: um dono mínimo com os atributos
            # que TelaCerebro e resolver_provedor() esperam.
            janela_principal = SimpleNamespace(
                tamanho_atual=tamanho_padrao,
                nome_assistente="Ultron",
                modo_cerebro="auto",
                cerebro_ativo="ollama",
                modelo_ativo="qwen3.5:4b",
                chave_groq="",
                chave_gemini="",
                modelo_groq="",
                modelo_gemini="",
            )
        self.janela_principal = janela_principal
        tamanho = int(
            getattr(janela_principal, "tamanho_atual", tamanho_padrao)
            or tamanho_padrao
        )
        self.tamanho_atual = tamanho
        nome = getattr(janela_principal, "nome_assistente", "Ultron") or "Ultron"

        self.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        if TelaCerebro is None:
            raise RuntimeError("cerebro.py não encontrado: TelaCerebro indisponível.")
        # Garante os atributos que o chat usa na janela principal
        # (o mesmo que TelaCerebro faz no __init__ dela), para o caso
        # de a janela ainda não tê-los quando a aba é criada.
        try:
            self._garantir_atributos_janela(janela_principal)
        except Exception:
            pass
        # Pai Qt da TelaCerebro: a janela principal, quando ela é um
        # QWidget (o caso real, EntalhoAssistente); senão, esta aba —
        # QWidget.__init__ só aceita QWidget como pai, e um stub de
        # teste não é um. Ao entrar neste layout o Qt reparenteia o
        # widget para esta aba de qualquer jeito; o que importa é que
        # tela.janela_principal continue apontando para a janela real.
        pai_qt = janela_principal if isinstance(janela_principal, QWidget) else self
        self.tela = TelaCerebro(pai_qt, tamanho, nome)
        self.tela.janela_principal = janela_principal
        layout.addWidget(self.tela)

        # Atalhos para o teste e para a tela de Configurações.
        self.mini_grafo = getattr(self.tela, "mini_grafo", None)
        self.botoes_modo = getattr(self.tela, "botoes_modo", {})
        self.botoes_provedor = getattr(self.tela, "botoes_provedor", {})
        self.lbl_modo_atual = getattr(self.tela, "lbl_modo_atual", None)
        self.lbl_aprendizado = getattr(self.tela, "lbl_aprendizado", None)
        self.lbl_diag = getattr(self.tela, "lbl_diag", {})
        self.btn_testar_cerebros = getattr(
            self.tela, "btn_testar_cerebros", None)
        self.lbl_limites = getattr(
            self.tela, "lbl_limites", None)
        self.lbl_motores_vivos = getattr(
            self.tela, "lbl_motores_vivos", None)

    def _garantir_atributos_janela(self, janela):
        # Espelha o início de TelaCerebro.__init__: valores padrão
        # (lidos dos arquivos de config quando houver) nos atributos
        # que o chat e resolver_provedor() leem da janela principal.
        if not hasattr(janela, "modo_cerebro"):
            janela.modo_cerebro = "auto"
        if not hasattr(janela, "modelo_ativo"):
            janela.modelo_ativo = "qwen3.5:4b"
        if not hasattr(janela, "cerebro_ativo"):
            janela.cerebro_ativo = "ollama"
        cfg_groq = carregar_groq_config() if carregar_groq_config else {}
        cfg_gemini = carregar_gemini_config() if carregar_gemini_config else {}
        if not hasattr(janela, "chave_groq"):
            janela.chave_groq = (cfg_groq or {}).get("chave", "")
        if not hasattr(janela, "chave_gemini"):
            janela.chave_gemini = (cfg_gemini or {}).get("chave", "")
        if not hasattr(janela, "modelo_groq"):
            janela.modelo_groq = (cfg_groq or {}).get("modelo") or MODELO_PADRAO_GROQ
        if not hasattr(janela, "modelo_gemini"):
            janela.modelo_gemini = (cfg_gemini or {}).get("modelo") or MODELO_PADRAO_GEMINI

    # --- navegação interna (as 2 páginas da TelaCerebro) ---
    def mostrar_config(self):
        """Vai para a página 0: modos, provedores, modelos e chaves."""
        self.tela.trocar_pagina(0)

    def mostrar_grafo(self):
        """Vai para a página 1: mini-grafo galáxia + Testar esta IA."""
        self.tela.trocar_pagina(1)

    def mostrar_reservas(self):
        """Vai para a página 3: reservas NVIDIA/OpenRouter."""
        self.tela.trocar_pagina(3)

    def mostrar_local(self):
        """Vai para a página 4: cérebro local (v7.2.5)."""
        self.tela.trocar_pagina(4)

    def mostrar_diagnostico(self):
        """Vai para a página 2: Cérebros (estado, limite,
        última troca, forçar) + Testar cérebros."""
        self.tela.trocar_pagina(2)

    mostrar_cerebros = mostrar_diagnostico

    # --- atualização ---
    def atualizar(self):
        """Recarrega mini-grafo, aprendizado e status das chaves."""
        try:
            self.tela._atualizar_mini_grafo()
        except Exception:
            pass
        try:
            self.tela._atualizar_lbl_aprendizado()
        except Exception:
            pass
        try:
            self.tela._atualizar_status_chaves()
        except Exception:
            pass
        try:
            self.tela.atualizar_estilo_botoes()
        except Exception:
            pass
        try:
            # Diagnostico fresco ao abrir a aba (thread, sem
            # testar a nuvem — so estado atual).
            self.tela.atualizar_diagnostico_async(testar=False)
        except Exception:
            pass

    def showEvent(self, event):
        super().showEvent(event)
        self.atualizar()
