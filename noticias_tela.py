# noticias_tela.py — Ultron v7.2.6 (base v7.1.5)
# v7.2.6: secao Itaguai no Jornal do Dia — manchetes
# locais do correio da Muse (noticias_itaguai.py, sem
# raspar Instagram em loop), fontes locais ligaveis/
# desligaveis comecando por @itaguainewsoficial, lida
# cinza persistente igual, clicar mostra resumo +
# opcao abrir original, alerta serio so confirmado
# cruzando outra fonte, sem manchete = honestidade.
# v7.1.5 (Carlos testou a v7.1.4 no PC real e
# Noticias AINDA fechava ao clicar; ele pediu de
# outra maneira, mais simples): a tela foi refeita
# do jeito mais simples e robusto possivel,
# eliminando a classe inteira do problema em vez
# de blindar a tela antiga:
# - SEM showEvent proprio: quem chama ao_entrar e
#   o trocar_tela do entalho, uma vez so. Antes o
#   showEvent + a chamada explicita executavam a
#   entrada duas vezes, e a segunda disparava
#   busca de rede em thread ao abrir.
# - Abrir a tela NAO faz rede, NAO parseia feed,
#   NAO le o gosto aprendido e NAO ordena nada:
#   so le, de forma defensiva, as manchetes que
#   ja estao em memoria (letreiro da pilula) ou
#   no cache local (noticias_cache.json, com teto
#   de tamanho). Atualizar continua em segundo
#   plano como ja era (letreiro) ou pelo botao
#   Atualizar manchetes, que pede a busca em
#   thread ao entalho e nao trava a tela.
# - SEM desenho complexo: nada de colunas,
#   filetes, fonte serifada, papel claro, moldura
#   com hover ou clique customizado. Widgets Qt
#   basicos (QLabel/QPushButton/QVBoxLayout) no
#   tema escuro do resto do app, criados UMA vez
#   na construcao; abrir/paginar so troca texto e
#   visibilidade das 4 linhas fixas — nenhum
#   widget nasce ou morre ao abrir a tela.
# - Texto de fora sempre em PlainText (manchete
#   com HTML nao vira rich text) e com teto de
#   tamanho (titulo gigante de feed nao trava o
#   layout).
# - Qualquer erro vira texto NESTA tela ("Nao
#   consegui mostrar as noticias agora, Carlos."
#   + motivo curto), nunca excecao escapando,
#   nunca fechamento, nunca pulo pra Conversa.
#   Cache estragado, cache ausente e sem internet
#   abrem a tela normalmente, com aviso honesto.
# - Clicar em Comentar continua levando pra
#   Conversa (resumo + "le"/"abre"), protegido
#   com try/except; sem a Conversa, abre o link
#   no navegador (xdg-open, sem shell).
# - Manchete ja lida fica CINZA, meio apagada
#   (pedido do Carlos): clicar marca como lida
#   na hora e apaga visualmente; o registro fica
#   em noticias_lidas.json (so o link/identifi-
#   cador da manchete e quando foi lida, sem dado
#   pessoal), protegido no atualizador pra nao
#   se perder nas proximas versoes, com limpeza
#   automatica (some o que passou de 60 dias;
#   teto de 300 registros, os mais novos ficam).
#   Reabrir a tela ou reiniciar o Ultron mantem
#   o cinza. Arquivo de lidas estragado = nenhuma
#   cinza, tela normal, nunca erro.
# Regras: PyQt5, sem rolagem nova (1 QScrollArea
# no app, so na Conversa), sem QComboBox, botoes
# de 28 px, sem HTML <font> em QPushButton.
import hashlib
import json
import os
import subprocess
import urllib.parse
from datetime import datetime, timedelta

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
    QWidget,
)

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_CACHE = os.path.join(PASTA, "noticias_cache.json")
ARQ_LIDAS = os.path.join(PASTA, "noticias_lidas.json")

POR_PAGINA = 4      # linhas fixas, sem rolagem
MAX_MANCHETES = 24  # teto do que a tela guarda
MAX_CACHE_BYTES = 512 * 1024
MAX_LIDAS_BYTES = 256 * 1024
MAX_LIDAS = 300
DIAS_LIDAS = 60

_COR_TITULO = "#d6c48f"
_COR_TEXTO = "#f4f4f5"
_COR_SUAVE = "#a1a1aa"
# Ja lida: cinza meio apagado, ainda legivel.
_COR_LIDA = "#71717a"
_COR_LIDA_SUAVE = "#52525b"
_ESTILO_BOTAO = (
    "background-color: #18191d; color: #f4f4f5; "
    "border: 1px solid #27272a; border-radius: 6px; "
    "font-size: 12px; padding: 2px 10px;")


def _texto_curto(valor, limite):
    """Texto de fora, seguro pra QLabel: espacos
    normalizados e teto de tamanho. Tipo errado
    (lista/dict/bool vindo de cache estragado)
    vira vazio. Nunca levanta."""
    if isinstance(valor, bool) or not isinstance(
            valor, (str, int, float)):
        return ""
    texto = str(valor)
    texto = " ".join(texto.split())
    if len(texto) > limite:
        texto = texto[:max(1, limite - 1)].rstrip() + "…"
    return texto


def _link_seguro(valor):
    """So http/https com host, sem espaco: link de
    RSS/cache e texto de fora, nunca vira comando."""
    try:
        link = str(valor or "").strip()
    except Exception:
        return ""
    if not link or len(link) > 1000 or any(
            c.isspace() for c in link):
        return ""
    try:
        partes = urllib.parse.urlparse(link)
    except Exception:
        return ""
    if partes.scheme not in ("http", "https") \
            or not partes.netloc:
        return ""
    return link


def _normalizar(brutas):
    """Qualquer coisa (lista, dict, str, lixo) vira
    lista limpa de {titulo, link, fonte, hora},
    sem repetidas e com teto. Nunca levanta."""
    if isinstance(brutas, (str, dict)):
        brutas = [brutas]
    if not isinstance(brutas, (list, tuple)):
        return []
    saida = []
    vistos = set()
    for bruta in brutas:
        try:
            if isinstance(bruta, dict):
                titulo = _texto_curto(
                    bruta.get("titulo"), 300)
                link = _link_seguro(bruta.get("link"))
                fonte = _texto_curto(
                    bruta.get("fonte"), 60)
                hora = _texto_curto(bruta.get("hora"), 20)
                resumo = _texto_curto(
                    bruta.get("resumo"), 500)
                secao = _texto_curto(
                    bruta.get("secao"), 20)
                seria = bool(bruta.get("seria"))
                confirmada = bool(bruta.get("confirmada"))
                alerta = bool(bruta.get("alerta"))
                ligada = bruta.get("ligada", True)
                personalizada = bool(
                    bruta.get("personalizada"))
                nao_confirmado = bool(
                    bruta.get("nao_confirmado"))
            elif isinstance(bruta, str):
                # Cache antigo so com titulo (str).
                titulo = _texto_curto(bruta, 300)
                link = fonte = hora = resumo = secao = ""
                seria = confirmada = alerta = False
                ligada = True
                personalizada = nao_confirmado = False
            else:
                # Numero/None/lista no cache e lixo,
                # nao manchete.
                continue
        except Exception:
            continue
        if not titulo:
            continue
        chave = link or titulo.lower()
        if chave in vistos:
            continue
        vistos.add(chave)
        saida.append({"titulo": titulo, "link": link,
                      "fonte": fonte, "hora": hora})
        if len(saida) >= MAX_MANCHETES:
            break
    return saida


def identificador_manchete(manchete):
    """Identificador estavel da manchete pro registro
    de lidas: o link, quando ha; senao um resumo
    (hash) do titulo — sem guardar texto pessoal."""
    if isinstance(manchete, dict):
        link = _link_seguro(manchete.get("link"))
        if link:
            return link
        titulo = _texto_curto(
            manchete.get("titulo"), 300).lower()
    else:
        titulo = _texto_curto(manchete, 300).lower()
    if not titulo:
        return ""
    resumo = hashlib.sha1(
        titulo.encode("utf-8", "replace")).hexdigest()
    return "titulo:" + resumo[:16]


def _limpar_lidas(lidas, agora=None):
    """Limpeza automatica: fora o que passou de
    DIAS_LIDAS e, se ainda sobrar demais, ficam so
    os MAX_LIDAS mais novos. Nunca levanta."""
    if not isinstance(lidas, dict):
        return {}
    agora = agora or datetime.now()
    limite = agora - timedelta(days=DIAS_LIDAS)
    limpas = {}
    for chave, quando in lidas.items():
        chave = _texto_curto(chave, 1000)
        if not chave:
            continue
        try:
            momento = datetime.fromisoformat(
                str(quando or ""))
        except Exception:
            continue
        if momento < limite:
            continue
        limpas[chave] = momento.isoformat(
            timespec="seconds")
    if len(limpas) > MAX_LIDAS:
        recentes = sorted(
            limpas.items(), key=lambda item: item[1],
            reverse=True)[:MAX_LIDAS]
        limpas = dict(recentes)
    return limpas


def carregar_lidas(caminho=ARQ_LIDAS):
    """{identificador: quando_iso} do arquivo local.
    Ausente/estragado/grande demais = {} (nenhuma
    cinza), nunca excecao."""
    try:
        if os.path.getsize(caminho) > MAX_LIDAS_BYTES:
            return {}
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return {}
    if isinstance(dados, dict):
        dados = dados.get("lidas")
    return _limpar_lidas(dados)


def guardar_lidas(lidas, caminho=ARQ_LIDAS):
    """Grava o registro de lidas (limpo): escreve
    num temporario ao lado e troca. True se
    guardou; nunca levanta."""
    try:
        dados = {"lidas": _limpar_lidas(lidas)}
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.replace(temporario, caminho)
        return True
    except Exception:
        return False


def _botao(texto):
    btn = QPushButton(texto)
    btn.setCursor(Qt.PointingHandCursor)
    btn.setFixedHeight(28)
    btn.setStyleSheet(_ESTILO_BOTAO)
    return btn


def _rotulo(texto, estilo):
    lbl = QLabel(texto)
    # Texto de fora nunca vira rich text/HTML.
    lbl.setTextFormat(Qt.PlainText)
    lbl.setWordWrap(True)
    lbl.setStyleSheet(estilo)
    return lbl


class TelaNoticias(QWidget):
    itaguai_pronto = pyqtSignal(object)
    """Tela Noticias simples. Uso:
    TelaNoticias(janela, tamanho). Construir nao
    le arquivo nem rede; ao_entrar so le memoria/
    cache de forma defensiva."""

    def __init__(self, janela_principal=None,
                 tamanho_padrao=13):
        super().__init__(janela_principal)
        self.janela_principal = janela_principal
        self.tamanho_atual = tamanho_padrao
        self.manchetes = []
        self.pagina = 0
        self.abridor = None  # teste injeta; padrao xdg-open
        self.caminho_cache = ARQ_CACHE
        self.caminho_lidas = ARQ_LIDAS
        self._lidas = {}
        self.secao = "jornal"   # jornal | itaguai
        self.modo_fontes = False
        self.buscador_itaguai = None  # teste injeta
        self._olhando_itaguai = False
        self.pasta_correio_itaguai = None  # teste injeta
        self.itaguai_pronto.connect(
            self._ao_itaguai_pronto)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 12)
        layout.setSpacing(8)

        lbl_nome = _rotulo(
            "Notícias",
            "color: %s; font-size: 20px; "
            "font-weight: bold;" % _COR_TITULO)
        layout.addWidget(lbl_nome)

        lbl_subtitulo = _rotulo(
            "Manchetes guardadas para o senhor, Carlos. "
            "Clique em Comentar que eu leio com você na "
            "Conversa. Cinza é o que você já leu.",
            "color: %s; font-size: 12px;" % _COR_SUAVE)
        layout.addWidget(lbl_subtitulo)

        self.lbl_resultado = _rotulo(
            "", "color: %s; font-size: 12px;" % _COR_SUAVE)
        layout.addWidget(self.lbl_resultado)

        # Secoes do Jornal do Dia (v7.2.6)
        linha_secoes = QHBoxLayout()
        linha_secoes.setSpacing(6)
        self.btn_secao_jornal = _botao("Jornal do Dia")
        self.btn_secao_jornal.clicked.connect(
            lambda: self.trocar_secao("jornal"))
        linha_secoes.addWidget(self.btn_secao_jornal)
        self.btn_secao_itaguai = _botao("Itaguaí")
        self.btn_secao_itaguai.clicked.connect(
            lambda: self.trocar_secao("itaguai"))
        linha_secoes.addWidget(self.btn_secao_itaguai)
        linha_secoes.addStretch()
        layout.addLayout(linha_secoes)
        self.btn_olhar_itaguai = _botao(
            "Olhar perfis públicos")
        self.btn_olhar_itaguai.clicked.connect(
            self._olhar_itaguai)
        linha_secoes.addWidget(self.btn_olhar_itaguai)
        self.btn_fontes_itaguai = _botao("Fontes")
        self.btn_fontes_itaguai.clicked.connect(
            self._alternar_modo_fontes)
        linha_secoes.addWidget(self.btn_fontes_itaguai)
        # Adicionar fonte editavel (so no modo Fontes)
        from PyQt5.QtWidgets import QLineEdit
        linha_add = QHBoxLayout()
        linha_add.setSpacing(6)
        self.input_fonte_itaguai = QLineEdit()
        self.input_fonte_itaguai.setPlaceholderText(
            "@perfil público local pra adicionar")
        self.input_fonte_itaguai.setFixedHeight(28)
        self.input_fonte_itaguai.setStyleSheet(
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; "
            "border-radius: 6px; padding: 4px 8px; "
            "font-size: 12px;")
        linha_add.addWidget(self.input_fonte_itaguai,
                            stretch=1)
        self.btn_adicionar_fonte = _botao("Adicionar fonte")
        self.btn_adicionar_fonte.clicked.connect(
            self._adicionar_fonte_itaguai)
        linha_add.addWidget(self.btn_adicionar_fonte)
        layout.addLayout(linha_add)
        self.botoes_fonte_itaguai = {}
        self._atualizar_botoes_itaguai()

        # Linhas fixas, criadas uma vez so: abrir a
        # tela e paginar so trocam texto/visibilidade.
        self.linhas = []
        for indice in range(POR_PAGINA):
            linha = QWidget(self)
            caixa = QHBoxLayout(linha)
            caixa.setContentsMargins(0, 4, 0, 4)
            caixa.setSpacing(8)
            textos = QVBoxLayout()
            textos.setSpacing(2)
            lbl_meta = _rotulo(
                "", "color: %s; font-size: 11px;"
                % _COR_SUAVE)
            textos.addWidget(lbl_meta)
            lbl_titulo = _rotulo(
                "", "color: %s; font-size: 14px; "
                "font-weight: bold;" % _COR_TEXTO)
            textos.addWidget(lbl_titulo)
            caixa.addLayout(textos, stretch=1)
            btn = _botao("Comentar")
            btn.clicked.connect(
                lambda _checked=False, i=indice:
                self._clicar_linha(i))
            caixa.addWidget(btn)
            btn_original = _botao("Abrir original")
            btn_original.clicked.connect(
                lambda _checked=False, i=indice:
                self._abrir_original_linha(i))
            caixa.addWidget(btn_original)
            layout.addWidget(linha)
            self.linhas.append({
                "widget": linha, "meta": lbl_meta,
                "titulo": lbl_titulo, "botao": btn,
                "botao_original": btn_original,
                "manchete": None})

        layout.addStretch()

        linha_pagina = QHBoxLayout()
        linha_pagina.setSpacing(6)
        self.btn_anterior = _botao("← Anteriores")
        self.btn_anterior.clicked.connect(
            lambda: self._trocar_pagina(-1))
        linha_pagina.addWidget(self.btn_anterior)
        self.lbl_pagina = _rotulo(
            "", "color: %s; font-size: 12px;" % _COR_SUAVE)
        self.lbl_pagina.setAlignment(Qt.AlignCenter)
        linha_pagina.addWidget(self.lbl_pagina, stretch=1)
        self.btn_proxima = _botao("Próximas →")
        self.btn_proxima.clicked.connect(
            lambda: self._trocar_pagina(1))
        linha_pagina.addWidget(self.btn_proxima)
        layout.addLayout(linha_pagina)

        linha_acoes = QHBoxLayout()
        linha_acoes.setSpacing(6)
        self.btn_atualizar = _botao("Atualizar manchetes")
        self.btn_atualizar.clicked.connect(self._atualizar)
        linha_acoes.addWidget(self.btn_atualizar, stretch=1)
        btn_voltar = _botao("← Voltar ao Início")
        btn_voltar.clicked.connect(self._voltar)
        linha_acoes.addWidget(btn_voltar, stretch=1)
        layout.addLayout(linha_acoes)

        self._mostrar_pagina()

    # ----- entrada (sem showEvent proprio) -----
    def ao_entrar(self):
        # Chamado uma vez pelo trocar_tela do entalho.
        # So le memoria/cache; rede, nunca aqui — a
        # atualizacao e em segundo plano (letreiro)
        # ou pelo botao Atualizar. Nunca levanta.
        try:
            self.atualizar_manchetes()
        except Exception as exc:
            self._mostrar_erro(exc)

    # ----- secao Itaguai (v7.2.6) -----
    def trocar_secao(self, secao):
        self.secao = "itaguai" if secao == "itaguai" \
            else "jornal"
        self.pagina = 0
        self.manchetes = []
        self.modo_fontes = False
        self._atualizar_botoes_itaguai()
        self.atualizar_manchetes()

    def _atualizar_botoes_itaguai(self):
        ativo = ("background-color: #263318; "
                 "color: #a3e635; border: 1px solid "
                 "#365314; border-radius: 6px; "
                 "font-size: 12px; font-weight: bold; "
                 "padding: 2px 10px;")
        try:
            self.btn_secao_jornal.setStyleSheet(
                ativo if self.secao == "jornal"
                else _ESTILO_BOTAO)
            self.btn_secao_itaguai.setStyleSheet(
                ativo if self.secao == "itaguai"
                else _ESTILO_BOTAO)
            self.btn_olhar_itaguai.setVisible(
                self.secao == "itaguai")
            self.btn_fontes_itaguai.setVisible(
                self.secao == "itaguai")
            self.btn_fontes_itaguai.setStyleSheet(
                ativo if self.modo_fontes
                else _ESTILO_BOTAO)
            self.input_fonte_itaguai.setVisible(
                self.secao == "itaguai"
                and self.modo_fontes)
            self.btn_adicionar_fonte.setVisible(
                self.secao == "itaguai"
                and self.modo_fontes)
        except Exception:
            pass

    def _alternar_modo_fontes(self):
        self.modo_fontes = not self.modo_fontes
        self.pagina = 0
        self._atualizar_botoes_itaguai()
        self.atualizar_manchetes()

    def _adicionar_fonte_itaguai(self):
        try:
            import noticias_itaguai as _ita
            ok, mensagem = _ita.adicionar_fonte(
                self.input_fonte_itaguai.text())
            self.lbl_resultado.setText(mensagem)
            if ok:
                self.input_fonte_itaguai.clear()
        except Exception:
            self.lbl_resultado.setText(
                "Tropecei adicionando a fonte, Carlos.")
        self.atualizar_manchetes()

    def _olhar_itaguai(self):
        """Olha perfis publicos DIRETO, so a pedido,
        em thread, sem login. Limitou: correio reserva."""
        if self._olhando_itaguai:
            self.lbl_resultado.setText(
                "Já tô olhando os perfis públicos, "
                "Carlos — um instante.")
            return
        self._olhando_itaguai = True
        self.lbl_resultado.setText(
            "Olhando os perfis públicos de Itaguaí, "
            "sem login...")

        def _rodar():
            try:
                import noticias_itaguai as _ita
                resultado = _ita.olhar_perfis_publicos(
                    buscador=self.buscador_itaguai,
                    pasta_correio=getattr(
                        self, "pasta_correio_itaguai",
                        None))
            except Exception:
                resultado = {"manchetes": [],
                             "aviso": "Tropecei olhando "
                                      "os perfis, Carlos "
                                      "— mostro o "
                                      "correio/cache."}
            self.itaguai_pronto.emit(resultado)

        import threading
        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _ao_itaguai_pronto(self, resultado):
        self._olhando_itaguai = False
        resultado = resultado or {}
        manchetes = resultado.get("manchetes") or []
        if manchetes:
            self.manchetes = _normalizar(manchetes)
            self.pagina = 0
            self._lidas = carregar_lidas(
                self.caminho_lidas)
            self._mostrar_pagina()
        if resultado.get("aviso"):
            self.lbl_resultado.setText(
                resultado["aviso"])

    def _alternar_fonte_itaguai(self, fonte_id):
        try:
            import noticias_itaguai as _ita
            fontes = _ita.carregar_fontes()
            _ita.definir_fonte(
                fonte_id, not fontes.get(fonte_id, True))
        except Exception:
            pass
        self.manchetes = []
        self.pagina = 0
        self._atualizar_botoes_itaguai()
        self.atualizar_manchetes()

    def _abrir_original_linha(self, indice):
        try:
            manchete = self.linhas[indice]["manchete"]
        except Exception:
            manchete = None
        if not manchete:
            return
        if manchete.get("secao") == "fonte_itaguai":
            if manchete.get("personalizada"):
                try:
                    import noticias_itaguai as _ita
                    _ok, mensagem = _ita.remover_fonte(
                        manchete["fonte"])
                    self.lbl_resultado.setText(mensagem)
                except Exception:
                    pass
                self.atualizar_manchetes()
                return
            # Abrir pagina publica so a pedido, educado
            try:
                import noticias_itaguai as _ita
                pode, url, motivo = \
                    _ita.pode_abrir_publica(
                        manchete["fonte"])
                if pode and url and self._abrir_link(url):
                    self.lbl_resultado.setText(
                        "Abrindo a página pública: %s"
                        % url)
                else:
                    self.lbl_resultado.setText(
                        motivo or "Sem página pública.")
            except Exception:
                pass
            return
        self._marcar_lida(manchete)
        self._mostrar_pagina()
        link = manchete.get("link") or ""
        if link and self._abrir_link(link):
            self.lbl_resultado.setText(
                "Abrindo o original: %s"
                % _texto_curto(manchete.get("titulo"),
                               120))
            return
        # Sem link da manchete: pagina publica da fonte,
        # so a pedido e com frequencia educada.
        try:
            import noticias_itaguai as _ita
            fid = _ita.fonte_da_manchete(manchete)
            pode, url, motivo = _ita.pode_abrir_publica(fid)
            if pode and url and self._abrir_link(url):
                self.lbl_resultado.setText(
                    "Abrindo a página pública da fonte "
                    "(a seu pedido): %s" % url)
            else:
                self.lbl_resultado.setText(
                    motivo or "Sem link original "
                    "guardado pra essa manchete, Carlos.")
        except Exception:
            self.lbl_resultado.setText(
                "Sem link original guardado, Carlos.")

    # ----- dados (defensivo, sem rede) -----
    def _coletar(self):
        """(manchetes, aviso). Memoria primeiro (o
        letreiro ja buscou em segundo plano); senao
        o cache local. aviso: '' ou o motivo de nao
        ter manchete (sem_cache/cache_estragado/
        cache_vazio), pra mensagem honesta."""
        try:
            brutas = getattr(
                self.janela_principal,
                "_letreiro_manchetes", None)
        except Exception:
            brutas = None
        if getattr(self, "secao", "jornal") == "itaguai" \
                and getattr(self, "modo_fontes", False):
            try:
                import noticias_itaguai as _ita
                ligadas = _ita.carregar_fontes()
                lista = []
                for fonte in _ita.fontes_catalogo():
                    lista.append({
                        "titulo": fonte["nome"],
                        "link": fonte.get("url") or "",
                        "fonte": fonte["id"],
                        "hora": "",
                        "resumo": (
                            "oficial com prioridade"
                            if fonte.get("prioridade")
                            else fonte.get("categoria")
                            or ""),
                        "secao": "fonte_itaguai",
                        "ligada": ligadas.get(
                            fonte["id"], True),
                        "personalizada": bool(
                            fonte.get("personalizada"))})
                return lista, ""
            except Exception:
                return [], "sem_itaguai"
        if getattr(self, "secao", "jornal") == "itaguai":
            try:
                import noticias_itaguai as _ita
                locais = _ita.manchetes_locais(
                    pasta_correio=getattr(
                        self, "pasta_correio_itaguai",
                        None))
                # Gosto dele ordena sem esconder.
                try:
                    import letreiro as _let
                    locais = _let.ordenar_por_gosto(locais)
                except Exception:
                    pass
                lista = _normalizar(locais)
                return lista, ("" if lista
                               else "sem_itaguai")
            except Exception:
                return [], "sem_itaguai"
        lista = _normalizar(brutas)
        if lista:
            return lista, ""
        try:
            tamanho = os.path.getsize(self.caminho_cache)
        except FileNotFoundError:
            return [], "sem_cache"
        except Exception:
            return [], "cache_estragado"
        if tamanho > MAX_CACHE_BYTES:
            return [], "cache_estragado"
        try:
            with open(self.caminho_cache, "r",
                      encoding="utf-8") as f:
                dados = json.load(f)
        except Exception:
            return [], "cache_estragado"
        if isinstance(dados, dict):
            brutas = dados.get("manchetes")
        elif isinstance(dados, list):
            brutas = dados
        else:
            return [], "cache_estragado"
        lista = _normalizar(brutas)
        if lista:
            return lista, ""
        return [], "cache_vazio"

    def atualizar_manchetes(self, manchetes=None):
        # Publico: o entalho chama quando a busca em
        # segundo plano termina. Nunca levanta; erro
        # vira texto nesta tela.
        try:
            if manchetes is not None:
                lista = _normalizar(manchetes)
                aviso = "" if lista else "cache_vazio"
            else:
                lista, aviso = self._coletar()
            if lista:
                self.manchetes = lista
            # Lista nova vazia nao apaga a que ja estava
            # na tela (ex.: busca sem internet).
            total = self._total_paginas()
            if self.pagina >= total:
                self.pagina = max(0, total - 1)
            self._lidas = carregar_lidas(
                self.caminho_lidas)
            self._mostrar_pagina(aviso)
        except Exception as exc:
            self._mostrar_erro(exc)

    def _total_paginas(self):
        if not self.manchetes:
            return 1
        return (len(self.manchetes) + POR_PAGINA - 1) \
            // POR_PAGINA

    # ----- desenho (so texto nas linhas fixas) -----
    def _mostrar_pagina(self, aviso=""):
        try:
            self._mostrar_pagina_impl(aviso)
        except Exception as exc:
            self._mostrar_erro(exc)

    def _mostrar_pagina_impl(self, aviso=""):
        # Botoes de fonte valem so pra pagina visivel.
        self.botoes_fonte_itaguai = {}
        inicio = self.pagina * POR_PAGINA
        pagina = self.manchetes[inicio:inicio + POR_PAGINA]
        for indice, linha in enumerate(self.linhas):
            if indice >= len(pagina):
                linha["manchete"] = None
                linha["widget"].setVisible(False)
                continue
            manchete = pagina[indice]
            linha["manchete"] = manchete
            lida = self._esta_lida(manchete)
            meta = []
            if lida:
                meta.append("já lida")
            if manchete.get("fonte"):
                meta.append(manchete["fonte"])
            if manchete.get("hora"):
                meta.append(manchete["hora"])
            if manchete.get("secao") == "fonte_itaguai":
                meta = [manchete.get("resumo") or "fonte",
                        "ligada" if manchete.get("ligada")
                        else "desligada"]
            elif manchete.get("secao") == "itaguai":
                meta.insert(0, "Itaguaí")
                if manchete.get("nao_confirmado"):
                    meta.append("não confirmado")
                if manchete.get("alerta"):
                    meta.append("alerta confirmado por "
                                "outra fonte")
                elif manchete.get("seria"):
                    meta.append("aguardando confirmação "
                                "de outra fonte")
            if not manchete.get("link"):
                meta.append("sem link guardado")
            linha["meta"].setText(" · ".join(meta))
            linha["meta"].setStyleSheet(
                "color: %s; font-size: 11px;"
                % (_COR_LIDA_SUAVE if lida else _COR_SUAVE))
            linha["titulo"].setText(
                _texto_curto(manchete.get("titulo"), 160))
            linha["titulo"].setStyleSheet(
                "color: %s; font-size: 14px; "
                "font-weight: %s;"
                % (_COR_LIDA if lida else _COR_TEXTO,
                   "normal" if lida else "bold"))
            if manchete.get("secao") == "fonte_itaguai":
                linha["botao"].setText(
                    "Desligar" if manchete.get("ligada")
                    else "Ligar")
                self.botoes_fonte_itaguai[
                    manchete["fonte"]] = linha["botao"]
                if linha.get("botao_original") is not None:
                    linha["botao_original"].setText(
                        "Remover" if manchete.get(
                            "personalizada")
                        else "Abrir pública")
            else:
                linha["botao"].setText(
                    "Comentar de novo" if lida
                    else "Comentar")
                if linha.get("botao_original") is not None:
                    linha["botao_original"].setText(
                        "Abrir original")
            if linha.get("botao_original") is not None:
                linha["botao_original"].setVisible(True)
            linha["widget"].setVisible(True)
        total = self._total_paginas()
        self.lbl_pagina.setText(
            "página %d de %d" % (self.pagina + 1, total)
            if self.manchetes else "")
        self.btn_anterior.setEnabled(self.pagina > 0)
        self.btn_proxima.setEnabled(
            self.pagina < total - 1)
        if self.manchetes:
            texto = (
                "%d manchete(s) guardada(s). "
                "Cinza é o que você já leu."
                % len(self.manchetes))
            if aviso:
                texto += (
                    " Não achei manchete nova agora; "
                    "mostro as guardadas.")
            self.lbl_resultado.setText(texto)
        else:
            self.lbl_resultado.setText(
                self._mensagem_vazio(aviso))

    def _mensagem_vazio(self, aviso):
        if aviso == "sem_itaguai" or getattr(
                self, "secao", "") == "itaguai":
            try:
                import noticias_itaguai as _ita
                return _ita.texto_sem_manchete()
            except Exception:
                return ("Seção Itaguaí: sem manchete "
                        "local no correio ainda, "
                        "Carlos — não invento.")
        if aviso == "cache_estragado":
            return (
                "Não consegui mostrar as notícias agora, "
                "Carlos. O arquivo de manchetes guardadas "
                "está estragado — aperta Atualizar "
                "manchetes que eu busco de novo.")
        if aviso == "sem_cache":
            return (
                "Não consegui mostrar as notícias agora, "
                "Carlos. Ainda não há manchete guardada "
                "aqui — aperta Atualizar manchetes "
                "(precisa de internet) que eu busco.")
        return (
            "Não consegui mostrar as notícias agora, "
            "Carlos. A lista guardada está vazia — "
            "aperta Atualizar manchetes (precisa de "
            "internet) que eu busco.")

    def _mostrar_erro(self, exc):
        # Erro vira texto nesta tela, com motivo curto
        # pra print. Nunca excecao, nunca fechamento.
        try:
            motivo = _texto_curto(
                "%s: %s" % (type(exc).__name__, exc), 120)
            self.lbl_resultado.setText(
                "Não consegui mostrar as notícias agora, "
                "Carlos. (%s) Não fechei, continuo aqui "
                "— tenta Atualizar manchetes."
                % motivo)
        except Exception:
            pass

    # ----- lidas (cinza persistente) -----
    def _esta_lida(self, manchete):
        try:
            return identificador_manchete(manchete) \
                in self._lidas
        except Exception:
            return False

    def _marcar_lida(self, manchete):
        """Marca como lida na hora (memoria + arquivo).
        True se guardou no arquivo. Nunca levanta."""
        try:
            chave = identificador_manchete(manchete)
            if not chave:
                return False
            self._lidas = carregar_lidas(
                self.caminho_lidas)
            self._lidas[chave] = datetime.now().isoformat(
                timespec="seconds")
            self._lidas = _limpar_lidas(self._lidas)
            return guardar_lidas(
                self._lidas, self.caminho_lidas)
        except Exception:
            return False

    # ----- acoes -----
    def _clicar_linha(self, indice):
        try:
            manchete = self.linhas[indice]["manchete"]
        except Exception:
            manchete = None
        if manchete and manchete.get("secao") == \
                "fonte_itaguai":
            self._alternar_fonte_itaguai(
                manchete["fonte"])
            return
        if manchete:
            self._abrir_manchete(manchete)

    def _abrir_manchete(self, manchete):
        try:
            return self._abrir_manchete_impl(manchete)
        except Exception as exc:
            self._mostrar_erro(exc)
            return False

    def _abrir_manchete_impl(self, manchete):
        lista = _normalizar([manchete])
        if not lista:
            self.lbl_resultado.setText(
                "Essa manchete veio vazia, Carlos — "
                "aperta Atualizar manchetes.")
            return False
        item = lista[0]
        # Clicou = leu: marca e apaga (cinza) na hora,
        # antes de qualquer troca de tela.
        guardou = self._marcar_lida(item)
        self._mostrar_pagina()
        recado_guardar = (
            "" if guardou else
            " (não consegui guardar o 'já lida' pra "
            "próxima vez)")
        # "Abre essa noticia" na Conversa continua
        # valendo pra clicada (registro do letreiro).
        try:
            import letreiro as _letreiro
            _letreiro.registrar_manchete_mostrada(item)
        except Exception:
            pass
        if item.get("resumo"):
            self.lbl_resultado.setText(
                "Resumo: %s (Abrir original fica no "
                "botão ao lado.)" % item["resumo"])
        janela = self.janela_principal
        comentar = getattr(
            janela, "comentar_noticia_na_conversa", None)
        if callable(comentar):
            try:
                if comentar(item):
                    self.lbl_resultado.setText(
                        "Comentei na Conversa, Carlos — "
                        "responde 'lê' ou 'abre' lá."
                        + recado_guardar)
                    return True
            except Exception:
                pass
        if not item.get("link"):
            self.lbl_resultado.setText(
                "Essa manchete veio de um cache antigo, "
                "sem link guardado. Aperta Atualizar "
                "manchetes que eu pego os links novos."
                + recado_guardar)
            return False
        if self._abrir_link(item["link"]):
            self.lbl_resultado.setText(
                "Abrindo no navegador: %s%s"
                % (_texto_curto(item["titulo"], 120),
                   recado_guardar))
            return True
        self.lbl_resultado.setText(
            "Não consegui abrir o navegador agora, "
            "Carlos — tenta de novo daqui a pouco."
            + recado_guardar)
        return False

    def _abrir_link(self, link):
        link = _link_seguro(link)
        if not link:
            return False
        if self.abridor is not None:
            try:
                return bool(self.abridor(link))
            except Exception:
                return False
        try:
            subprocess.Popen(
                ["xdg-open", link],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL)
            return True
        except Exception:
            return False

    def _atualizar(self):
        # Pede a busca em segundo plano ao entalho
        # (thread do letreiro); aqui nao ha rede nem
        # espera. Quando terminar, o entalho chama
        # atualizar_manchetes e a tela se refresca.
        try:
            janela = self.janela_principal
            buscar = getattr(
                janela, "_talvez_atualizar_letreiro", None)
            if not callable(buscar):
                self.atualizar_manchetes()
                return
            pediu = False
            try:
                pediu = bool(buscar(forcar=True))
            except TypeError:
                try:
                    buscar()
                    pediu = True
                except Exception:
                    pediu = False
            except Exception:
                pediu = False
            self.lbl_resultado.setText(
                "Buscando manchetes novas…"
                if pediu else
                "Já estou buscando manchetes, Carlos — "
                "um instante.")
        except Exception as exc:
            self._mostrar_erro(exc)

    def _trocar_pagina(self, passo):
        try:
            nova = self.pagina + int(passo)
            if 0 <= nova < self._total_paginas():
                self.pagina = nova
                self._mostrar_pagina()
        except Exception as exc:
            self._mostrar_erro(exc)

    def _voltar(self):
        try:
            janela = self.janela_principal
            if janela is not None and hasattr(
                    janela, "trocar_tela"):
                janela.trocar_tela(1, "Início")
        except Exception:
            pass
