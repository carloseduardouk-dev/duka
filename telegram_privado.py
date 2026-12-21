# telegram_privado.py — Ultron v7.9.4 (base v7.9.3)
# v7.9.4: chave pelo Telegram so do dono e
# 'procura uma key nova' (pagina oficial, ele
# gera na conta dele) so do dono: aprovado
# barrado, estranho em silencio, /atualizar
# primeiro.
# v7.9.2: quem respondeu/limites dos cerebros so
# do dono (aprovado barrado, /atualizar primeiro).
# v7.8.5: 'mostra/esconde vozes indisponiveis'
# (interruptor do Catalogo de Voz) e so do
# dono: aprovado barrado, estranho em
# silencio, /atualizar primeiro.
# v7.8.4: Upload GitHub diario/abrir repo so do
# dono tambem nas frases novas (liga/desliga
# upload diario/automatico/todo dia, abre o
# github/repositorio): aprovado barrado,
# estranho em silencio, /atualizar primeiro.
# v7.8.3: WhatsApp oficial so do dono tambem nas
# frases novas (conecta/ja conectei/escaneei o
# qr/desconectei/status/cadastra contato/troca
# telefone/silencio, typos watsapp/whats):
# aprovado barrado, estranho em silencio,
# /atualizar primeiro intacto.
# v7.8.2: baixar as 3 vozes oficiais e so do
# dono (regra baixar+voz ja barra aprovado).
# v7.8.1: "adicionar voz manualmente" e so-do-dono
# (aprovado barrado, estranho em silencio); dono
# pelo Telegram recebe o guia pro PC, sem seletor
# de arquivo remoto.
# v7.7.8: Olho de Deus e Upload GitHub sao so do dono
# (aprovado barrado, estranho em silencio); /olho e
# /github no menu do dono, /atualizar segue primeiro.
# v7.7.6: "atualiza"/"atualizar" soltos e typos
# ("atualizaa o ultron") sao so-do-dono: aprovado
# barrado, estranho em silencio. /atualizar segue
# primeiro.
# v7.7.5: voz por nome (baixa/testa/usa/
# desinstala a voz X) e so-do-dono: aprovado
# barrado em baixar/desinstalar/usar/testar,
# estranho em silencio.
# v7.7.3: instalador portatil so-do-dono (/instalador
# Linux, /instaladorwindows; /atualizar segue primeiro).
# Aprovado barrado, estranho em silencio.
# v7.6.8: aprovado PODE pedir app na TV (YouTube,
# comando simples; pareamento/config so dono);
# varredura/aprendizado/cena/portao da casa sao
# so-do-dono.
# v7.6.8: voz mordomo so-do-dono (testa a voz/outra
# voz, voz mais grave/calma, usa essa voz, voz
# padrao, liga/desliga a voz) + /voz no menu do
# dono (/atualizar segue primeiro). Aprovado
# barrado, estranho em silencio.
# v7.6.5: agente pessoal so-do-dono (resumo do
# dia, permissoes, globo/cameras publicas, zap,
# auto-resposta) + /resumo no menu do dono.
# v7.6.4: biblioteca offline so-do-dono
# (/biblioteca no menu/ajuda dele; aprovado
# barrado de listar/ligar/desligar/baixar modulo,
# acoes fora da lista segura; estranho silencio).
# v7.5.8: /fotocorreio (foto+legenda pro correio)
# so-do-dono no menu/ajuda dele; aprovado barrado
# (foto/correio/area ja caiam na lista so-do-dono,
# acao foto_correio fora da lista segura).
# v7.5.6 (pedido do Senhor: 'poe no primeiro
# comando do bot o comando pra atualizar ai ele
# se atualiza'): /atualizar e o PRIMEIRO do menu
# do dono (setMyCommands so no chat dele) e da
# /ajuda dele; alias /update. Vira a frase 'se
# atualize' de sempre (atualizador.atualizar_a_
# pedido em thread no entalho, zero cerebro).
# So-do-dono: aprovado barrado, estranho em
# silencio e nem a lista vaza (ajuda do aprovado
# nao mostra). 'se atualiza ai'/'atualiza ai'
# tambem sao so-do-dono pro aprovado.
# v7.5.5: print do PC/TV e abrir app na TV pelo
# ADB sao so-do-dono (tela pode mostrar coisa
# pessoal): /print e /printtv no menu so do dono,
# aprovado barrado no texto e na acao (tipos
# print_tela/abrir_app_tv fora da lista segura),
# estranho em silencio como sempre. No Telegram
# nada e apagado nunca; limpeza de print velho e
# so no correio (correio.postar_print).
# Bot PRIVADO no Telegram (pedido do Senhor):
# - Dono pareado continua dono, sem reaproveitar nada.
# - Estranho nao executa nada e nao recebe resposta,
#   foto, video nem informacao: silencio total. A
#   unica coisa que acontece e um pedido de aprovacao
#   pro dono (1 aviso por pessoa, com dedup/cooldown).
# - So o dono aprova/recusa/revoga, com comando local
#   sem cerebro ("aprova <id>", "recusa <id>",
#   "revoga <nome/id>", "quem pode usar o bot?").
#   Aprovado NAO aprova ninguem.
# - Aprovado usa comando local normal (hora, clima,
#   luz, TV, volume, musica). NAO pode: aprovar/
#   revogar gente, segredo/cofre/senha/token, foto/
#   video/presenca da casa, memoria/diario/conversa/
#   email/WhatsApp/agenda/localizacao, apagar arquivo,
#   desligar/reiniciar PC ou Ultron, "dorme", fechar
#   olhos/camera, atualizar/instalar, rodar comando,
#   confirmar acao pendente do dono, nem conversa com
#   cerebro (que carrega a memoria do Senhor).
# - Lista local leve em telegram_aprovados.json
#   (permissao 600, sem segredo dentro), preservada
#   na atualizacao (atualizador.py). Pedido pendente
#   expira em 48 h; recusado so volta a gerar pedido
#   depois de 24 h; teto de pendentes/aprovados.
# Sem Qt e sem rede aqui: testavel sozinho, com fakes.
import json
import os
import re
import time
import unicodedata

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_APROVADOS = "telegram_aprovados.json"

COOLDOWN_PEDIDO_S = 6 * 3600     # 1 aviso por pessoa/6 h
COOLDOWN_RECUSA_S = 24 * 3600    # recusado espera 1 dia
VALIDADE_PEDIDO_S = 48 * 3600    # pedido pendente expira
MAX_PENDENTES = 20
MAX_APROVADOS = 20

FRASE_SO_DONO = ("Isso é só do Senhor, não faço por "
                 "aqui. Posso ajudar com hora, clima, "
                 "luz, TV, volume e música.")
FRASE_SEM_CEREBRO = ("Conversa aberta é só com o "
                     "Senhor. Comigo, por aqui, vale "
                     "comando simples: hora, clima, "
                     "luz, TV, volume, música.")


def normalizar(texto):
    """Minuscula, sem acento, pontuacao vira espaco
    (o @ do username fica)."""
    t = unicodedata.normalize("NFKD", str(texto or ""))
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9@ ]+", " ", t.lower())
    return re.sub(r"\s+", " ", t).strip()


def _limpar_campo(valor, limite=60):
    # Nome/username vindos do Telegram: so texto curto,
    # sem quebra de linha nem caractere de controle.
    texto = re.sub(r"[\x00-\x1f\x7f]+", " ",
                   str(valor or "")).strip()
    return texto[:limite]


def rotulo_pessoa(pessoa):
    """'Maria (@maria, id 123)' — so o que existe,
    sem inventar nome/username."""
    pessoa = pessoa or {}
    nome = _limpar_campo(pessoa.get("nome"))
    username = _limpar_campo(pessoa.get("username"))
    chat_id = pessoa.get("chat_id")
    partes = []
    if nome:
        partes.append(nome)
    if username:
        partes.append("@" + username.lstrip("@"))
    if chat_id is not None:
        partes.append("id %s" % chat_id)
    return " ".join(partes) if partes else "sem nome"


def _escrever_600(caminho, conteudo_bytes):
    temporario = caminho + ".tmp"
    fd = os.open(temporario,
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.fchmod(fd, 0o600)
        os.write(fd, conteudo_bytes)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(temporario, caminho)
    os.chmod(caminho, 0o600)


class ListaPrivada(object):
    """Aprovados + pedidos pendentes, guardados local.

    Estrutura do arquivo (sem segredo nenhum):
    {"aprovados": [{chat_id, nome, username, desde}],
     "pendentes": [{chat_id, nome, username,
                    pedido_em, expira_em}],
     "ultimo_aviso": {"<chat_id>": quando},
     "recusado_ate": {"<chat_id>": quando}}
    O texto da mensagem do estranho NUNCA entra aqui.
    """

    def __init__(self, pasta=None, relogio=None):
        self.pasta = pasta or PASTA_ULTRON
        self._relogio = relogio or time.time
        self.dados = self._carregar()

    @property
    def caminho(self):
        return os.path.join(self.pasta, ARQUIVO_APROVADOS)

    def _carregar(self):
        padrao = {"aprovados": [], "pendentes": [],
                  "ultimo_aviso": {}, "recusado_ate": {}}
        try:
            with open(self.caminho, "r",
                      encoding="utf-8") as f:
                bruto = json.load(f)
        except Exception:
            return padrao
        if not isinstance(bruto, dict):
            return padrao
        for chave in ("aprovados", "pendentes"):
            lista = bruto.get(chave)
            if isinstance(lista, list):
                padrao[chave] = [
                    item for item in lista
                    if isinstance(item, dict)
                    and item.get("chat_id") is not None]
        for chave in ("ultimo_aviso", "recusado_ate"):
            mapa = bruto.get(chave)
            if isinstance(mapa, dict):
                padrao[chave] = dict(mapa)
        return padrao

    def _salvar(self):
        try:
            _escrever_600(
                self.caminho,
                json.dumps(self.dados,
                           ensure_ascii=False).encode(
                               "utf-8"))
        except Exception:
            pass

    def _agora(self):
        return float(self._relogio())

    def _podar(self):
        """Pedido expirado sai; cooldown velho sai.
        Devolve True se mexeu (pra salvar 1 vez so)."""
        agora = self._agora()
        mexeu = False
        pendentes = [p for p in self.dados["pendentes"]
                     if float(p.get("expira_em") or 0)
                     > agora]
        if len(pendentes) != len(self.dados["pendentes"]):
            self.dados["pendentes"] = pendentes
            mexeu = True
        for chave in ("ultimo_aviso", "recusado_ate"):
            mapa = self.dados[chave]
            limpo = {k: v for k, v in mapa.items()
                     if float(v or 0) > agora - 7 * 86400}
            if len(limpo) != len(mapa):
                self.dados[chave] = limpo
                mexeu = True
        return mexeu

    # ----- leitura -----
    def aprovados(self):
        if self._podar():
            self._salvar()
        return list(self.dados["aprovados"])

    def pendentes(self):
        if self._podar():
            self._salvar()
        return list(self.dados["pendentes"])

    def eh_aprovado(self, chat_id):
        try:
            chat_id = int(chat_id)
        except Exception:
            return False
        return any(int(p.get("chat_id")) == chat_id
                   for p in self.dados["aprovados"])

    def papel(self, chat_id, dono_id):
        """'dono', 'aprovado' ou 'estranho'. O dono
        pareado e dono sempre, sem estar na lista."""
        try:
            chat_id = int(chat_id)
        except Exception:
            return "estranho"
        if dono_id is not None:
            try:
                if chat_id == int(dono_id):
                    return "dono"
            except Exception:
                pass
        return "aprovado" if self.eh_aprovado(chat_id) \
            else "estranho"

    def pessoa_aprovada(self, chat_id):
        try:
            chat_id = int(chat_id)
        except Exception:
            return None
        for pessoa in self.dados["aprovados"]:
            if int(pessoa.get("chat_id")) == chat_id:
                return pessoa
        return None

    # ----- pedido de estranho (anti-spam) -----
    def registrar_pedido(self, chat_id, nome="",
                         username="", dono_id=None):
        """Estranho falou: registra pedido SEM guardar
        o texto. Devolve dict com 'resultado':
        'novo' (avisar o dono 1 vez), 'ja_pendente',
        'cooldown' (recusado/aviso recente: silencio),
        'lotado' (teto de pendentes: silencio),
        'ja_aprovado' ou 'dono'. Nos 3 do meio, nenhum
        aviso novo sai pro dono — sem enxurrada."""
        try:
            chat_id = int(chat_id)
        except Exception:
            return {"resultado": "cooldown", "pedido": None}
        papel = self.papel(chat_id, dono_id)
        if papel != "estranho":
            return {"resultado": papel if papel == "dono"
                    else "ja_aprovado", "pedido": None}
        agora = self._agora()
        self._podar()
        chave = str(chat_id)
        if float(self.dados["recusado_ate"].get(chave)
                 or 0) > agora:
            self._salvar()
            return {"resultado": "cooldown", "pedido": None}
        for pedido in self.dados["pendentes"]:
            if int(pedido.get("chat_id")) == chat_id:
                # Ja pediu: atualiza nome/username se
                # vieram, mas NAO avisa o dono de novo.
                if nome:
                    pedido["nome"] = _limpar_campo(nome)
                if username:
                    pedido["username"] = _limpar_campo(
                        username).lstrip("@")
                self._salvar()
                return {"resultado": "ja_pendente",
                        "pedido": pedido}
        ultimo = float(self.dados["ultimo_aviso"].get(
            chave) or 0)
        if ultimo > 0 and \
                0 <= agora - ultimo < COOLDOWN_PEDIDO_S:
            self._salvar()
            return {"resultado": "cooldown", "pedido": None}
        if len(self.dados["pendentes"]) >= MAX_PENDENTES:
            self._salvar()
            return {"resultado": "lotado", "pedido": None}
        pedido = {
            "chat_id": chat_id,
            "nome": _limpar_campo(nome),
            "username": _limpar_campo(username).lstrip("@"),
            "pedido_em": agora,
            "expira_em": agora + VALIDADE_PEDIDO_S,
        }
        self.dados["pendentes"].append(pedido)
        self.dados["ultimo_aviso"][chave] = agora
        self._salvar()
        return {"resultado": "novo", "pedido": pedido}

    # ----- resolver alvo (id, @username ou nome) -----
    def _resolver(self, alvo, colecao):
        """(pessoa, ambiguos). Alvo: id numerico,
        @username ou nome (exato normalizado, ou
        comeco unico). Ambiguo nunca decide sozinho."""
        alvo_norm = normalizar(alvo)
        if not alvo_norm:
            return None, []
        if alvo_norm.isdigit():
            for pessoa in colecao:
                if int(pessoa.get("chat_id")) == \
                        int(alvo_norm):
                    return pessoa, []
            return None, []
        if alvo_norm.startswith("@"):
            procurado = alvo_norm[1:]
            achados = [p for p in colecao
                       if normalizar(p.get("username"))
                       == procurado]
        else:
            achados = [p for p in colecao
                       if normalizar(p.get("nome"))
                       == alvo_norm]
            if not achados:
                achados = [
                    p for p in colecao
                    if normalizar(p.get("nome")).startswith(
                        alvo_norm + " ")]
            if not achados:
                achados = [p for p in colecao
                           if normalizar(p.get("username"))
                           == alvo_norm]
        if len(achados) == 1:
            return achados[0], []
        return None, achados

    def _texto_ambiguo(self, ambiguos):
        nomes = "; ".join(rotulo_pessoa(p)
                          for p in ambiguos[:5])
        return ("Tem mais de um com esse nome, Senhor: "
                "%s. Manda com o id, tipo 'aprova %s'."
                % (nomes, ambiguos[0].get("chat_id")))

    # ----- decisoes do dono (so ele chama isto) -----
    def aprovar(self, alvo, dono_id=None):
        """(ok, resposta, pessoa). Id numerico que o
        dono digitou aprova mesmo sem pedido pendente
        (ele viu o id no aviso); nome/@ so aprova quem
        pediu, pra nao aprovar a pessoa errada."""
        self._podar()
        alvo_norm = normalizar(alvo)
        if dono_id is not None and alvo_norm.isdigit() \
                and int(alvo_norm) == int(dono_id):
            return False, ("Esse já é o Senhor, dono do "
                           "bot. Nada pra aprovar."), None
        pessoa, ambiguos = self._resolver(
            alvo, self.dados["aprovados"])
        if pessoa is not None:
            return False, ("%s já pode usar o bot, "
                           "Senhor." % rotulo_pessoa(
                               pessoa)), pessoa
        if ambiguos:
            return False, self._texto_ambiguo(ambiguos), None
        pedido, ambiguos = self._resolver(
            alvo, self.dados["pendentes"])
        if ambiguos:
            return False, self._texto_ambiguo(ambiguos), None
        if pedido is None:
            if not alvo_norm.isdigit():
                return False, (
                    "Não achei pedido de '%s', Senhor. "
                    "Manda 'quem pediu acesso?' que eu "
                    "listo, ou 'aprova <id>' com o id "
                    "do aviso." % str(alvo).strip()), None
            pedido = {"chat_id": int(alvo_norm), "nome": "",
                      "username": ""}
        if len(self.dados["aprovados"]) >= MAX_APROVADOS:
            return False, (
                "Já tem %d aprovados, Senhor — é o teto. "
                "Revoga alguém antes ('quem pode usar "
                "o bot?')." % MAX_APROVADOS), None
        pessoa = {
            "chat_id": int(pedido["chat_id"]),
            "nome": _limpar_campo(pedido.get("nome")),
            "username": _limpar_campo(
                pedido.get("username")).lstrip("@"),
            "desde": self._agora(),
        }
        self.dados["aprovados"].append(pessoa)
        self.dados["pendentes"] = [
            p for p in self.dados["pendentes"]
            if int(p.get("chat_id")) != pessoa["chat_id"]]
        chave = str(pessoa["chat_id"])
        self.dados["recusado_ate"].pop(chave, None)
        self.dados["ultimo_aviso"].pop(chave, None)
        self._salvar()
        return True, ("Aprovado, Senhor: %s já pode "
                      "usar o bot (comando simples; o "
                      "que é só seu continua só seu)."
                      % rotulo_pessoa(pessoa)), pessoa

    def recusar(self, alvo, dono_id=None):
        """(ok, resposta, pessoa). Recusado fica em
        silencio e so gera pedido novo depois de 24 h.
        Quem recusou nao recebe aviso nenhum."""
        self._podar()
        alvo_norm = normalizar(alvo)
        if dono_id is not None and alvo_norm.isdigit() \
                and int(alvo_norm) == int(dono_id):
            return False, ("O Senhor eu não recuso, "
                           "Senhor."), None
        pessoa, _amb = self._resolver(
            alvo, self.dados["aprovados"])
        if pessoa is not None:
            return False, (
                "%s já está aprovado, Senhor. Pra "
                "tirar, manda 'revoga %s'."
                % (rotulo_pessoa(pessoa),
                   pessoa.get("chat_id"))), None
        pedido, ambiguos = self._resolver(
            alvo, self.dados["pendentes"])
        if ambiguos:
            return False, self._texto_ambiguo(ambiguos), None
        if pedido is None:
            if not alvo_norm.isdigit():
                return False, (
                    "Não achei pedido de '%s', Senhor — "
                    "não recusei ninguém."
                    % str(alvo).strip()), None
            pedido = {"chat_id": int(alvo_norm), "nome": "",
                      "username": ""}
        chat_id = int(pedido["chat_id"])
        self.dados["pendentes"] = [
            p for p in self.dados["pendentes"]
            if int(p.get("chat_id")) != chat_id]
        self.dados["recusado_ate"][str(chat_id)] = (
            self._agora() + COOLDOWN_RECUSA_S)
        self._salvar()
        return True, ("Recusado, Senhor: %s continua sem "
                      "acesso e sem resposta. Se falar "
                      "de novo, só volta a te avisar "
                      "depois de 1 dia."
                      % rotulo_pessoa(pedido)), pedido

    def revogar(self, alvo, dono_id=None):
        """(ok, resposta, pessoa). Revogado volta a
        ser estranho na hora (silencio total)."""
        self._podar()
        alvo_norm = normalizar(alvo)
        if dono_id is not None and alvo_norm.isdigit() \
                and int(alvo_norm) == int(dono_id):
            return False, ("O Senhor é o dono, não dá "
                           "pra revogar o dono."), None
        pessoa, ambiguos = self._resolver(
            alvo, self.dados["aprovados"])
        if ambiguos:
            return False, self._texto_ambiguo(ambiguos), None
        if pessoa is None:
            pedido, _amb = self._resolver(
                alvo, self.dados["pendentes"])
            if pedido is not None:
                return False, (
                    "%s ainda não foi aprovado, Senhor "
                    "— é pedido pendente. Pra negar, "
                    "manda 'recusa %s'."
                    % (rotulo_pessoa(pedido),
                       pedido.get("chat_id"))), None
            return False, (
                "Não achei '%s' entre os aprovados, "
                "Senhor — não revoguei ninguém. "
                "'Quem pode usar o bot?' lista."
                % str(alvo).strip()), None
        chat_id = int(pessoa["chat_id"])
        self.dados["aprovados"] = [
            p for p in self.dados["aprovados"]
            if int(p.get("chat_id")) != chat_id]
        # Revogado nao gera pedido novo na mesma hora:
        # mesmo silencio de recusado por 1 dia.
        self.dados["recusado_ate"][str(chat_id)] = (
            self._agora() + COOLDOWN_RECUSA_S)
        self._salvar()
        return True, ("Revogado, Senhor: %s perdeu o "
                      "acesso agora e volta ao silencio "
                      "total." % rotulo_pessoa(pessoa)), \
            pessoa

    def limpar_tudo(self):
        """Desparear o dono limpa aprovados e pedidos:
        dono novo nao herda acesso de ninguem."""
        self.dados = {"aprovados": [], "pendentes": [],
                      "ultimo_aviso": {},
                      "recusado_ate": {}}
        self._salvar()

    # ----- textos pro dono -----
    def texto_lista(self):
        aprovados = self.aprovados()
        pendentes = self.pendentes()
        if not aprovados:
            texto = ("Só o Senhor pode usar o bot por "
                     "enquanto.")
        else:
            linhas = ["Podem usar o bot, Senhor:"]
            linhas += ["• " + rotulo_pessoa(p)
                       for p in aprovados]
            texto = "\n".join(linhas)
        if pendentes:
            texto += ("\nEsperando sua decisão: "
                      + "; ".join(rotulo_pessoa(p)
                                  for p in pendentes)
                      + ". 'aprova <id>' ou 'recusa <id>'.")
        return texto

    def texto_pendentes(self):
        pendentes = self.pendentes()
        if not pendentes:
            return ("Ninguém pediu acesso, Senhor — "
                    "nenhum pedido esperando.")
        linhas = ["Pedidos esperando, Senhor:"]
        linhas += ["• %s — 'aprova %s' ou 'recusa %s'"
                   % (rotulo_pessoa(p), p.get("chat_id"),
                      p.get("chat_id"))
                   for p in pendentes]
        return "\n".join(linhas)

    def texto_aviso_pedido(self, pedido):
        return ("Senhor, %s falou com o bot e pediu "
                "acesso. Não respondi nada e não "
                "executei nada. Pra liberar: 'aprova "
                "%s'. Pra negar: 'recusa %s'. Se "
                "ignorar, o pedido expira em 48 h."
                % (rotulo_pessoa(pedido),
                   pedido.get("chat_id"),
                   pedido.get("chat_id")))


# ------------------------------------------------- comandos do dono --

_VERBOS = {
    "aprovar": ("aprova", "aprove", "aprovar", "autoriza",
                "autorize", "autorizar", "libera",
                "libere", "liberar"),
    "recusar": ("recusa", "recuse", "recusar", "nega",
                "negue", "negar", "rejeita", "rejeite",
                "rejeitar"),
    "revogar": ("revoga", "revogue", "revogar", "remove",
                "remover", "tira", "tirar", "bloqueia",
                "bloquear"),
}
_VERBOS_FORTES = ("aprova", "aprove", "autoriza",
                  "libera", "recusa", "recuse", "nega",
                  "rejeita", "revoga", "revogue")
_RE_LISTA = re.compile(
    r"^(quem (pode|consegue) (usar|falar com voce|"
    r"mandar)( no| o)? (bot|bto|telegram)|"
    r"quem (ta|esta) aprovado|quem tem acesso"
    r"( ao| no)? (bot|bto|telegram)|"
    r"(lista|mostra|me mostra) (os |as |de )?"
    r"aprovados( do bot)?|aprovados do bot|"
    r"quem sao os aprovados)$")
_RE_PENDENTES = re.compile(
    r"^(quem pediu acesso|pedidos pendentes|"
    r"quem (ta|esta) esperando( aprovacao)?|"
    r"(lista|mostra) (os )?pedidos( de acesso)?|"
    r"tem pedido( de acesso)?( pendente)?)$")


def _distancia(a, b):
    """Levenshtein pequeno (typo de 1 letra no verbo)."""
    if abs(len(a) - len(b)) > 1:
        return 2
    anterior = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        atual = [i]
        for j, cb in enumerate(b, 1):
            atual.append(min(
                anterior[j] + 1, atual[j - 1] + 1,
                anterior[j - 1] + (0 if ca == cb else 1)))
        anterior = atual
    return anterior[-1]


def _verbo_de(token):
    for acao, verbos in _VERBOS.items():
        if token in verbos:
            return acao
    if len(token) >= 5:
        for acao in ("aprovar", "recusar", "revogar"):
            for verbo in _VERBOS[acao]:
                if len(verbo) >= 5 and \
                        _distancia(token, verbo) <= 1:
                    return acao
    return None


def reconhecer_comando_dono(texto, lista=None,
                            dono_id=None):
    """Comando de aprovacao do dono, ou None.

    Nao rouba conversa comum: 'aprova o orcamento'
    nao aprova pessoa nenhuma. So reconhece com alvo
    claro — id numerico, @username, nome que resolve
    num pedido/aprovado, 'pedido/acesso de <nome>',
    ou pronome com um unico pendente/aprovado."""
    t = normalizar(texto)
    t = re.sub(r"^(ei |oi )?((duka|ultron|jarvis) )+", "", t)
    t = re.sub(r"\s+(por favor|pfv|viu)$", "", t)
    if not t:
        return None
    if _RE_LISTA.match(t):
        return {"acao": "listar", "alvo": ""}
    if _RE_PENDENTES.match(t):
        return {"acao": "pendentes", "alvo": ""}
    partes = t.split(" ", 1)
    if len(partes) != 2:
        return None
    verbo, resto = partes[0], partes[1].strip()
    acao = _verbo_de(verbo)
    if acao is None or not resto:
        return None
    explicito = False
    m = re.match(
        r"^(o |a )?(pedido|acesso) (de|do|da) (.+)$",
        resto)
    if m:
        explicito = True
        resto = m.group(4).strip()
    resto = re.sub(r"^(o|a|os|as) ", "", resto)
    resto = re.sub(
        r"\s+(no bot|do bot|no telegram|pra usar o bot)$",
        "", resto).strip()
    if not resto or len(resto.split()) > 4:
        return None
    # Pronome so vale com um unico candidato.
    if resto in ("ele", "ela", "esse", "essa", "este",
                 "esta"):
        if lista is None:
            return None
        colecao = lista.aprovados() if acao == "revogar" \
            else lista.pendentes()
        if len(colecao) == 1:
            return {"acao": acao,
                    "alvo": str(colecao[0]["chat_id"])}
        return None
    if resto.isdigit():
        # Id de verdade tem 5+ digitos; id curto so se
        # resolver num pedido/aprovado ('aprova 2' de
        # opcao de conversa nao vira aprovacao).
        if len(resto) >= 5:
            return {"acao": acao, "alvo": resto}
        if lista is not None:
            for colecao in (lista.pendentes(),
                            lista.aprovados()):
                pessoa, _amb = lista._resolver(resto,
                                               colecao)
                if pessoa is not None:
                    return {"acao": acao, "alvo": resto}
        return None
    if resto.startswith("@"):
        return {"acao": acao, "alvo": resto}
    if explicito:
        return {"acao": acao, "alvo": resto}
    if lista is not None:
        colecoes = (lista.aprovados(),) \
            if acao == "revogar" else \
            (lista.pendentes(), lista.aprovados())
        for colecao in colecoes:
            pessoa, ambiguos = lista._resolver(resto,
                                                colecao)
            if pessoa is not None or ambiguos:
                return {"acao": acao, "alvo": resto}
    # Verbo generico (tira/remove/bloqueia) sem alvo
    # que resolve: conversa comum, nao comando.
    return None


def executar_comando_dono(texto, lista, dono_id=None):
    """(resposta, evento) ou None se nao e comando.
    Evento pro Diario honesto: so o que aconteceu,
    sem texto de conversa de estranho."""
    comando = reconhecer_comando_dono(
        texto, lista=lista, dono_id=dono_id)
    if comando is None:
        return None
    acao, alvo = comando["acao"], comando["alvo"]
    if acao == "listar":
        return lista.texto_lista(), {
            "tipo": "lista_aprovados"}
    if acao == "pendentes":
        return lista.texto_pendentes(), {
            "tipo": "lista_pendentes"}
    if acao == "aprovar":
        ok, resposta, pessoa = lista.aprovar(
            alvo, dono_id=dono_id)
        tipo = "aprovou" if ok else "aprovacao_recusada"
    elif acao == "recusar":
        ok, resposta, pessoa = lista.recusar(
            alvo, dono_id=dono_id)
        tipo = "recusou" if ok else "recusa_sem_efeito"
    else:
        ok, resposta, pessoa = lista.revogar(
            alvo, dono_id=dono_id)
        tipo = "revogou" if ok else "revogacao_sem_efeito"
    evento = {"tipo": tipo, "ok": bool(ok),
              "pessoa": rotulo_pessoa(pessoa)
              if pessoa else "",
              "chat_id": (pessoa or {}).get("chat_id")}
    return resposta, evento


# ------------------------------------------- limites do aprovado --

# Acao do roteador que aprovado pode executar. Fora
# daqui, nao executa (segunda trava, alem do texto).
ACOES_APROVADO_OK = frozenset((
    "casa_luz", "casa_controle", "abrir_app_tv",
    "assistente_saudacao", "assistente_chuva",
    "tocar_musica", "midia",
    "volume", "volume_nivel", "volume_mudo",
))


def acao_permitida_aprovado(acao):
    if not acao:
        return True
    if acao.get("precisa_confirmar"):
        # Confirmar e so do dono; aprovado nem cria
        # pendencia esperando o sim de alguem.
        return False
    return str(acao.get("tipo") or "") in ACOES_APROVADO_OK


_RE_SO_DONO = (
    # v7.16.1: modo turbo/leve e autoavaliacao
    # mexem no PC dele: so do dono.
    (r"\bmodo (turbo|leve)\b|\bvolta(r)? ao leve\b|"
     r"\busa(r)? mais (memoria|processador)\b|"
     r"\bse autoavalia\b|\bautoavaliacao\b",
     "modo de recurso"),
    # administrar o bot / gente
    (r"\b(aprova|aprove|autoriza|libera|recusa|"
     r"recuse|nega|rejeita|revoga|revogue)\b.*"
     r"(\d{5,}|@|acesso|pedido)", "administrar o bot"),
    (r"quem (pode usar|ta aprovado|esta aprovado|"
     r"tem acesso)|lista.*aprovados|quem pediu acesso",
     "administrar o bot"),
    # segredo/cofre
    (r"\b(senha|senhas|token|cofre|segredo|segredos|"
     r"credencial|credenciais|api key|chave de api|"
     r"chave do|login)\b", "segredo"),
    # v7.9.4: chave pelo Telegram e procurar key
    # nova (pagina oficial) sao so do dono;
    # aprovado barrado, estranho em silencio.
    (r"\b(procura|procurar|proucura|gera|gerar|"
     r"cria|criar|pega|pegar|busca|buscar|arruma|"
     r"arrumar|quero|preciso)\b.*\b(key|keys|"
     r"chave|token)\b.*\b(nova|novo|outra|outro)\b|"
     r"\b(key|chave) (nova|do groq|do gemini|do "
     r"openrouter|da nvidia)\b|\btesta a chave\b",
     "chave/key nova"),
    # v7.9.4: ditado pro navegador (escrever no PC
    # + Enter) e so do dono; aprovado barrado.
    (r"\b(fale|fala|escreva|escreve|digita|digite|"
     r"diga|diz|manda|envia)\b.*\b(navegador|muse|"
     r"musa)\b", "ditado navegador"),
    # v7.9.4: canal Muse<->Ultron ('MUSE: ...') e
    # so do dono; aprovado nao ganha o canal.
    (r"^muse\s*:", "conversa muse"),
    # v7.9.4: erros de hoje/diagnostico (cerebros
    # e casa) e conectar no HA sao so do dono.
    (r"\b(erros? (de )?hoje|o que deu errado|"
     r"diagnostico (d[oa]s? )?(cerebros?|casa|"
     r"servidor|home)|conect\w* (no|na|o|a)? ?"
     r"(home assist\w*|assistente da casa|casa)|"
     r"reconect\w* (a )?casa|bluetooth do "
     r"servidor)\b", "diagnostico/conectar casa"),
    # foto/video/presenca/olhos da casa + print (v7.5.5:
    # tela pode mostrar coisa pessoal, so do dono)
    (r"\b(print|printe|prnt|screenshot|captura de "
     r"tela|foto da tela)\b", "print da tela"),
    # v7.6.8: abrir app na TV aprovado PODE (comando
    # simples); pareamento/configuracao da TV segue
    # so do dono (regra de sistema abaixo).
    (r"\b(pareia|parear|pareamento|configura|"
     r"configurar|conecta|conectar|reconecta)\b.*"
     r"\b(tv|televisao|adb|philips)\b|"
     r"\bcodigo (da|de|do) (tv|televisao|philips|"
     r"adb)\b",
     "configurar TV"),
    # v7.9.9: Roku da sala conectar/adicionar/
    # testar/procurar e so do dono (aprovado pode
    # ligar/abrir app na TV, nao configurar).
    (r"\b(conect\w*|adicion\w*|configur\w*|"
     r"instal\w*|testa|testar|procura|procurar|"
     r"descobre|descobrir|pareia|parear|"
     r"integr\w*)\b.*\b(roku|rocu|rokku|"
     r"tv da sala)\b|\b(roku|rocu)\b.*"
     r"\b(home assist\w*|assistente da casa)\b",
     "roku da sala"),
    # v7.10.1: inventario da rede/conectar aparelho
    # e so do dono (nome/IP/MAC da casa dele);
    # aprovado barrado, estranho em silencio.
    (r"\b(procura|procurar|proucura|acha|achar|"
     r"descobre|descobrir|lista|listar|inventario|"
     r"quem ta|o que tem|conecta|conectar|coneta|"
     r"adiciona|adicionar|configura|configurar|"
     r"pareia|parear|marca|marcar)\b.*"
     r"\b(rede|wifi|wi fi|cabo|aparelhos?|"
     r"dispositivos?)\b|\baparelhos? novos?\b|"
     r"\binventario da rede\b",
     "rede local"),
    # varredura/aprendizado/cena/portao (v7.6.8):
    # so do dono; aprovado luz/TV/volume/musica.
    (r"varredura da casa|varre a casa|o que (voce )?"
     r"aprendeu da casa|isso e a (luz|tomada)|"
     r"\b(boa noite casa|modo filme|desfaz)\b|"
     r"\b(portao|fechadura|alarme)\b",
     "casa avancada"),
    (r"\b(foto|webcam|camera|video|transmit\w*|"
     r"seus olhos|olhos ao vivo|print da tela|"
     r"quem entrou|quem saiu|tem alguem|presenca|"
     r"tem movimento|detectou movimento|"
     r"se mexendo|movimento ai|movimento no quarto|"
     r"movimento na cama|"
     r"vigia|reconhec\w* (o )?rosto|cadastra.*rosto|"
     r"sou eu|e a yasmin|e o carlos|estou na cama|"
     r"to na cama|em cima da cama|to deitado|"
     r"estou deitado|aqui e a cama|essa area e|"
     r"areas do quarto)\b",
     "foto/presenca da casa"),
    (r"\b(fecha|feche|desliga|desligue|abre|abra|"
     r"liga|ligue) (os |seus )?olhos\b",
     "olhos/camera"),
    # dados pessoais do Senhor
    (r"\b(memoria|diario|conversa de ontem|"
     r"limpa a conversa|email|e mail|gmail|whatsapp|"
     r"agenda|calendario|compromisso|localizacao|"
     r"mapa da familia|onde (ta|esta) (o carlos|"
     r"a yasmin|a familia)|minhas tarefas|"
     r"meus lembretes|o que voce sabe sobre|"
     r"o que esta conectado|o que ta ligado|"
     r"estado da casa|status do pc|como ta meu pc|"
     r"como esta o pc|saude do pc|quem ta na rede|"
     r"auditoria)\b", "dado pessoal"),
    (r"\b(me lembra|cria (uma )?tarefa|anota|"
     r"lembra que|lembra de|guarda isso|aprende|"
     r"meu nome e|volta pra hoje|mostra a conversa)\b",
     "dado pessoal"),
    (r"^(fecha|por favor fecha|fecha por favor)$",
     "sistema"),
    # destrutivo / arquivo
    (r"\b(apaga|apagar|deleta|deletar|exclui|excluir|"
     r"remove|remover) (o |a |os |as |esse |essa |"
     r"este |esta )?(arquivo|pasta|conversa|memoria|"
     r"foto|video|tudo|documento)", "apagar"),
    (r"\b(formatar|formata|esvazia a lixeira|"
     r"quarentena)\b", "apagar"),
    # sistema / Ultron / PC
    (r"^(dorme|dormir|fecha de verdade|"
     r"fecha o ultron|desliga o ultron|"
     r"reinicia o ultron|se atualize|se atualiza|"
     r"atualiza voce|atualiza ai|atualize ai|"
     r"atualiza agora|"
     r"atualiza o ultron|atualiza o pc|"
     r"desliga o pc|desliga o computador|"
     r"reinicia o pc|reinicia o computador|"
     r"shutdown|cala a boca|pode falar|testa a voz|"
     r"dorme|dormi|acorda|fecha os olhos|"
     r"testa outra voz|testa as vozes|proxima voz|"
     r"voz mais grave|voz mais calma|voz mais grossa|"
     r"usa essa voz|fica com essa voz|voz padrao|"
     r"liga a voz|desliga a voz|qual voz)\b",
     "sistema"),
    (r"\b(desligar|desliga|reiniciar|reinicia|"
     r"atualizar|atualiza) (o |a )?"
     r"(pc|computador|ultron|programa|pacote|"
     r"sistema|casa|home assistant)\b", "sistema"),
    # v7.10.8: 'desliga'/'desligar'/'reinicia' soltos
    # sao o Ultron ele mesmo (com sim no desligar):
    # so do dono. 'desliga a luz/tv' nao casa (alvo
    # da casa continua normal pro aprovado).
    (r"^(desliga|desligar|desligue|reinicia|"
     r"reiniciar|reinicie)( ai| agora)?"
     r"( (o |a )?(ultron|voce|vc))?[.!?]*$",
     "sistema"),
    (r"^(pode|manda) (desligar|desliga|reiniciar|"
     r"reinicia)( (o |a )?(ultron|voce|vc))?[.!?]*$",
     "sistema"),
    # v7.7.6: atualizar solto/typos (o comando novo
    # da Inicio) tambem e so do dono pro aprovado.
    (r"^(atualiza+|atualize+|atualizar+|atualizai|"
     r"atualisa+|atualisar|atuaiza+|atuaizar|"
     r"atuliza+|atulizar|atualza+|atualzar)"
     r"( (ai|agora|logo|por favor|o ultron|ultron|"
     r"voce|vc))?[.!?]*$", "sistema"),
    (r"\b(atualizaa+|atualisa+|atualisar|atuaiza+|"
     r"atuaizar|atuliza+|atulizar|atualza+|atualzar)"
     r" (o |a )?(ultron|voce|vc)\b", "sistema"),
    (r"^(pode|manda|bora|quero|vai) "
     r"(atualiza+|atualizar+|atualisa+|atuaiza+|"
     r"atuliza+)( (ai|agora|logo))?[.!?]*$",
     "sistema"),
    # v7.11.1: criar/editar painel/pagina inicial
    # do HA e configuracao: so do dono.
    # v7.15.7: editar cartao, camera na tela do
    # servidor e voltar casa tambem so do dono.
    (r"\b(painel|pagina inicial|dashboard)\b.*"
     r"\b(casa|home|assistente)\b|"
     r"\b(cria|monta|mexe|edita|atualiza|sobrescreve|"
     r"coloca|adiciona|tira|remove|desfaz|lista|"
     r"muda)\b.*\b(painel|pagina inicial|"
     r"dashboard)\b|"
     r"\b(camera|olhos|webcam)\b.*\bna tela\b|"
     r"^(volta|voltar) casa\b|"
     # v7.15.8: configurar o Assist da casa em
     # portugues tambem e so do dono.
     r"\b(configura|arruma|ajeita|corrige|deixa|"
     r"muda|troca|poe|coloca|passa)\b.*"
     r"\b(assistente|assist)\b.*\bportugues\b|"
     r"\bidioma\b.*\b(assistente|assist)\b|"
     # v7.15.9: tempo da tela do servidor tambem
     # so do dono.
     r"\b(tela|monitor)\b.*\b(desligar|escurecer|"
     r"apagar|dormir)\b.*\b(minutos?|segundos?|"
     r"horas?)\b|"
     r"\b(escurece|apaga)\b.*\b(tela|monitor)\b.*"
     r"\b(minutos?|segundos?|horas?)\b|"
     r"\b(tela|monitor)\b.*\bsempre\b.*"
     r"\b(ligada|ligado|acesa|aceso)\b|"
     r"\bquanto tempo\b.*\b(tela|monitor)\b|"
     # v7.15.12: relogio de descanso tambem
     # so do dono.
     r"\b(relogio|descanso|screensaver)\b.*"
     r"\b(tela|monitor|painel)\b|"
     r"\b(coloca|configura|tira|remove|desativa)"
     r"\b.*\b(relogio|descanso)\b|"
     # v7.15.13: previsao no descanso so-dono.
     r"\bprevisao\b.*\b(descanso|relogio|tela)\b|"
     r"\b(coloca|tira|remove)\b.*\bprevisao\b|"
     r"\bfundo\b.*\b(descanso|relogio)\b|"
     # v7.15.17: fundos antigos/fotos descanso.
     r"\b(fundo|fundos|foto|fotos)\b.*"
     r"\b(descanso|relogio)\b|"
     r"\b(descanso|relogio)\b.*"
     r"\b(fundo|fundos|foto|fotos)\b|"
     # v7.15.14: reiniciar o aplicativo da tela
     # tambem so do dono.
     r"\b(reinicia|reiniciar|restart)\b.*"
     r"\b(aplicativo|app|quiosque|kiosk)\b|"
     r"\b(aplicativo|app|quiosque)\b.*"
     r"\b(tela|rodando)\b|"
     # v7.15.17: relogio maior/centralizar.
     r"\b(aumenta|aumente|maior|centraliza|"
     r"centralize)\b.*\b(relogio|descanso|"
     r"tudo)\b|"
     r"\b(relogio|descanso)\b.*\bmaior\b|"
     # v7.16.2: Tailscale/acesso remoto e senha
     # gerada so do dono; link/senha nunca aqui.
     r"\btailscale\b|\bacesso remoto\b|"
     r"\b(cria|gera|troca|mostra)\b.*\bsenha\b",
     "painel da casa"),
    # v7.11.2: diagnostico/otimiza/desfaz do PC e
    # so do dono (mexe no PC dele).
    (r"\bdiagnost\w*\b|\bonde\b.{0,15}\btravando\b|"
     r"\botimiz\w*\b|\bdesfaz\b.{0,25}\botimizacao\b",
     "diagnostico/otimizar pc"),
    # instalador portatil (v7.7.3): gerar pacote pra
    # outro PC e so do dono; aprovado barrado.
    (r"instalador|instala(r)? (em outro|no windows|"
     r"no linux)|gera(r)? (o )?instalador",
     "instalador portatil"),
    (r"\b(instala|instalar|desinstala|desinstalar|"
     r"baixar e instalar)\b", "sistema"),
    # v7.7.5: catalogo de voz por nome e so do
    # dono (baixar/desinstalar/usar/testar).
    (r"\b(baixa|baixar|baxa|testa|testar|usa|usar|"
     r"desinstala|desinstalar|desintala|remove|"
     r"remover|apaga|apagar)\b.*\b(voz|faber|cadu|"
     r"jeff|edresson|antonio|francisca|thalita|"
     r"talita|alex|santa|dora|piper|edge|kokoro)\b",
     "voz do catalogo"),
    # v7.8.1: adicionar voz manualmente (arquivo
    # do PC) e so do dono.
    (r"\b(adiciona|adicionar|adisiona|coloca|"
     r"colocar|poe|bota|botar)\b.*\bvoz\b",
     "voz manual"),
    # v7.8.5: interruptor das indisponiveis do
    # Catalogo de Voz e so do dono (mostrar/
    # esconder + vozes indisponiveis, com typos
    # e negacao: aprovado nao mexe nem negando).
    (r"\b(mostra|mostrar|mostre|exibe|exibir|"
     r"exiba|esconde|esconder|esconda|oculta|"
     r"ocultar|oculte|liga|ligar|desliga|"
     r"desligar|ativa|ativar|desativa|desativar|"
     r"quero ver|nao quero ver)\b.*"
     r"\b(vozes|voz|vos)\b.*"
     r"\b(indisponiveis|indisponivel|"
     r"indispoviveis)\b|"
     r"\b(indisponiveis|indisponivel)\b.*"
     r"\b(catalogo)\b.*\b(voz|vozes)\b",
     "catalogo de voz"),
    # v7.8.5: camada/zoom do mapa da Inicio e so
    # do dono (mexe na tela/config dele).
    (r"\b(mapa)\b.*\b(satelite|sateliti|radar|"
     r"vento|ruas|zoom|zum)\b|"
     r"\b(satelite|sateliti|radar|vento)\b.*"
     r"\bmapa\b|\b(aproxima|afasta)\b.*\bmapa\b|"
     r"\b(zoom|zum)\b.*\bmapa\b",
     "mapa da inicio"),
    # papel vivo (v7.6.7): configurar a tela do PC
    # dele (interruptor, botoes, varredura) e so do
    # dono; aprovado barrado, estranho em silencio.
    (r"\b(fonte|letra) do menu\b|"
     r"\b(aumenta|diminui) a (fonte|letra) do menu\b",
     "aparencia"),
    (r"papel (de parede )?vivo|fundo vivo|"
     r"papel (azul )?sumiu|recarrega o papel|"
     r"\b(liga|desliga|ativa|desativa)\b.*"
     r"\bbotao\b|varre o pc|descobre (os )?botoes|"
     r"varredura (de botoes|do pc)",
     "papel vivo"),
    # Olho de Deus + Upload GitHub (v7.7.8; diario
    # e abrir repo v7.8.4): so do dono (camada,
    # tela, enviar codigo, interruptor diario).
    (r"olho de deus|\b(liga|ligar|desliga|desligar|"
     r"ativa|desativa)\b.*\bcamada\b|"
     r"upload (pro |para o |no )?github|"
     r"\b(sobe|subir|manda|mandar|envia|enviar|"
     r"salva|salvar)\b.*\bgithub\b|"
     r"configura(r)? (o )?(repositorio )?(do )?"
     r"github|repositorio github|"
     r"\b(liga|ligar|desliga|desligar|ativa|"
     r"desativa|para|cancela)\b.*\bupload\b.*"
     r"\b(diario|automatico|todo dia)\b|"
     r"\bupload (diario|automatico|todo dia)\b|"
     r"\b(abre|abrir|abra|mostra|mostrar)\b.*"
     r"\b(github|repositorio)\b",
     "olho de deus/upload github"),
    # v7.8.9: estilo do grafo da Memoria (vortice/
    # galaxia/rede/cerebro) e so do dono; 'memoria'
    # ja caia em dado pessoal, 'grafo' nao.
    (r"\b(grafo|vortice|vortex)\b.*"
     r"\b(vortice|vortex|galaxia|rede|cerebro|"
     r"memoria)\b|\bmodo (vortice|vortex|galaxia|"
     r"rede|cerebro)\b|\b(muda|troca|poe|coloca|"
     r"abre|mostra)\b.*\b(grafo|vortice|vortex)\b",
     "grafo da memoria"),
    # v7.9.1: cerebro trocavel (fixar motor,
    # automatico, qual/motores vivos, tela) e so
    # do dono; aprovado barrado, estranho silencio.
    (r"\b(troca|troque|muda|mude|fixa|fixar|poe|"
     r"coloca|usa|use|volta|voltar)\b.*"
     r"\b(cerebro|cerebo|motor|llama|lama|ollama|"
     r"gemini|groq|nemotron|nvidia|openrouter|"
     r"automatico)\b|\bqual (cerebro|motor)\b|"
     r"\bmotores vivos\b|\bcerebros vivos\b|"
     r"\bquem respondeu\b|"
     r"\blimites? (dos|das|de) (cerebros|motores)\b|"
     r"\btela (do )?cerebro\b|"
     r"\bcerebro (automatico|llama|gemini|groq|"
     r"nemotron)\b",
     "cerebro trocavel"),
    # biblioteca offline (v7.6.4): listar/ligar/
    # desligar/baixar modulo e so do dono.
    (r"biblioteca( offline| do ultron)?|"
     r"o que tem( de)? offline|modulos offline|"
     r"pacotes offline|"
     r"\b(liga|ligar|desliga|desligar|baixa|"
     r"baixar)\b.*\b(modulo|pacote|offline|"
     r"biblioteca|primeiros socorros|dicionario|"
     r"enciclopedia|manual da moto|"
     r"mapa de itaguai|leis do brasil)\b",
     "biblioteca offline"),
    (r"\b(terminal|roda (o |esse )?comando|"
     r"executa (o |esse )?comando|abre (o |a )?"
     r"(programa|navegador|firefox|chrome|spotify|"
     r"terminal|arquivos)|fecha (o |a )?"
     r"(programa|navegador|firefox|chrome|spotify|"
     r"terminal))\b", "sistema"),
    # v7.7.4: descoberta propria e inventario do
    # HA sao so do dono; usar TV quarto/sala segue
    # normal pro aprovado.
    (r"\b(descoberta|descobrir|varrer a rede|"
     r"varre a rede|o que o assistente da casa "
     r"(conhece|sabe|enxerga)|home assist|"
     r"assistente da casa conhece)\b",
     "descoberta/HA"),
    (r"\b(configura|configuracao|parear|desparear|"
     r"desliga o bot|liga o bot|avisos do bot|"
     r"arruma a tela|brilho da tela|palmas|"
     r"modo discreto|autoevolucao|se conserta|"
     r"recado pra muse|correio)\b", "sistema"),
    # mandar mensagem / publicar / dinheiro / porta
    (r"\b(manda|envia|enviar) (uma )?"
     r"(mensagem|whatsapp|email) (pra|para|pro)\b",
     "enviar mensagem"),
    # agente pessoal (v7.6.5): resumo/permissoes/
    # globo/zap/auto-resposta sao so do dono.
    (r"resumo (do dia|de hoje|completo|da manha|"
     r"dos emails|do email|da agenda|do calendario)|"
     r"me resume|tem email|chegou email|"
     r"permissoes|agente pessoal|status do agente|"
     r"o que voce pode acessar|o que vc pode acessar|"
     r"o que voce resolve por mim|"
     r"\b(globo|cameras publicas|camera publica|"
     r"fontes publicas|fonte publica)\b|"
     r"\b(manda|envia|passa) (um |uma )?(mensagem )?"
     r"(no |pelo )?(zap|whatsapp)\b|"
     r"\b(zap|whatsapp) (pra|para|pro)\b|"
     r"resposta automatica|ensina o whatsapp|"
     r"conecta(r)? (o )?(whatsapp|watsapp|whats|zap)|"
     r"(ja )?(conectei|escaneei)|desconectei|"
     r"status (do )?(whatsapp|watsapp|whats|zap)|"
     r"(whatsapp|watsapp|whats|zap) (ta|esta) conectado|"
     r"cadastra(r)? contato|contato (whatsapp|zap)|"
     r"telefone (do )?(whatsapp|watsapp|zap)|"
     r"troca(r)? o telefone|"
     r"silencio (do )?(whatsapp|watsapp|zap)|"
     r"\b(watsapp|whats)\b|"
     r"\b(liga|desliga) (o |a )?(acesso (ao|a) )?"
     r"(email|gmail|calendario|agenda|whatsapp|zap|"
     r"globo)\b",
     "agente pessoal"),
    (r"\b(posta|publica) (no|na) (instagram|facebook)|"
     r"\b(compra|comprar|paga|pagar|pix|transfere|"
     r"transferir)\b", "dinheiro/publicacao"),
    (r"\b(tranca|destranca|abre|fecha) (a |o )?"
     r"(porta|portao|fechadura)\b|\balarme\b",
     "seguranca da casa"),
    # v7.9.5: pagina do HA/Bluetooth/atualizacoes/
    # investigacao no navegador/mapa/ajuda pra
    # Muse sao so do dono; aprovado barrado.
    # 'bluetooth do celular' comum nao entra aqui
    # (sem verbo de comando do servidor).
    (r"\b(?:olha|olhar|ve|ver|abre|abrir|mostra|"
     r"confere|procura|investiga|le|ler|resolve|"
     r"arruma|explica|diagnostico|da um jeito|"
     r"desativa|atualiza)\b.*\b(?:home ?assist|"
     r"assistente da casa|bluetooth|mapa do "
     r"bluetooth|atualizacoes da casa|"
     r"atualizacoes do home)\b|"
     r"\b(?:procura|investiga|mexe|le|olha|ve)"
     r"\b.*\b(?:erros?|avisos?|logs?)\b.*\b"
     r"(?:navegador|pagina)\b|"
     r"\bpede ajuda (?:pra|para|a) (?:muse|musa)"
     r"\b|\bexplica esse mapa\b",
     "pagina ha/bluetooth"),
    # v7.9.6: navegacao no navegador do PC, catalogo
    # HA direto, rotas aprendidas e procurar botao
    # de reiniciar sao so do dono; aprovado barrado.
    (r"\b(?:rola|rolar|desce|sobe|volta|avanca|"
     r"recarrega|foca|troca|fecha|abre|cria|clica|"
     r"clicar|digita|digite|escreve)\b.*\b(?:"
     r"navegador|pagina|aba|botao)\b|"
     r"\b(?:nova aba|print da pagina|entidades do|"
     r"entidades ligadas|rotas aprendidas|"
     r"aprendeu da casa|aprendeu do navegador|"
     r"botao de reiniciar|reiniciar sem reiniciar|"
     r"sem reiniciar)\b|"
     r"\b(?:liga|desliga|acende|apaga)\b.*\b(?:"
     r"entidade|no home assist|pelo home assist)\b",
     "navegador/casa direto"),
    # v7.9.7: inventario/aprendizado HA, automacoes/
    # cenas, historico/logs, backup, apelidos, diag
    # diario, carta e docs oficiais sao so do dono.
    (r"\b(?:inventario|automac\w*|cenas?|historico|"
     r"backup|apelido|diagnostico diario|docs? "
     r"oficiais|presenca|logs? de erro)\b.*\b(?:casa|"
     r"home|assistente|entidade|tv|luz)\b|"
     r"\b(?:cria|criar|apaga|apagar|restaura|"
     r"restaurar)\b.*\b(?:automac\w*|cena|backup)\b|"
     r"\bcarta\b.*\b(?:casa|aprendizado|muse)\b",
     "inventario/aprendizado casa"),
    # v7.10.2: atualizar casa/Core/OS/servidor,
    # sequencia/passive Bluetooth e erros completos
    # do HA sao so do dono.
    (r"\b(?:atualiza|atualizar|atualize|instala|"
     r"instalar)\b.*\b(?:home ?assist\w*|casa|"
     r"core|haos|servidor|assistente da casa)\b|"
     r"\bsequencia\b.*\bbluetooth\b|"
     r"\b(?:passive scan|scan passivo)\b|"
     r"\b(?:conta|contar|quantos)\b.*\berros?\b"
     r".*\b(?:home ?assist\w*|casa)\b",
     "casa atualizar/bluetooth/erros"),
    # v7.10.4: inventario/lista completa de apps
    # da TV e confirmacao 'abriu' da tentativa
    # pendente sao so do dono (aprovado pode abrir
    # app na TV, nao listar o inventario nem
    # confirmar rota do dono).
    (r"\b(lista|listar|quais|o que tem|"
     r"inventario)\b.*\b(apps?|aplicativos?|"
     r"instalad\w*)\b.*\b(tv|televisao|philips|"
     r"quarto)\b|\bapps? instalados? (na |da )?"
     r"(tv|televisao)\b|"
     r"\blista completa\b.*\b(tv|televisao)\b",
     "inventario da TV"),
    (r"^(abriu|funcionou|deu certo|ta aberto|"
     r"esta aberto|nao abriu|nao funcionou)$",
     "confirmar abertura na TV"),
    # confirmacao solta: nao confirma acao do dono
    (r"^(sim|nao|pode|confirma|confirmo|sim pode|"
     r"sim,? (instala|atualiza|apaga|limpa|reinicia|desliga|"
     r"roda)|pode (instalar|atualizar|apagar|"
     r"reiniciar))$", "confirmar acao do dono"),
)


def motivo_so_dono(texto):
    """Categoria se o pedido e so do dono, senao ''.
    'Apaga a luz' e 'desliga a TV' continuam normais:
    so o objeto perigoso barra."""
    # v7.9.4: canal Muse<->Ultron so do dono
    # (normalizar tiraria os dois-pontos).
    if re.match(r"\s*muse\s*:", str(texto or ""),
                re.IGNORECASE):
        return "conversa muse"
    t = normalizar(texto)
    t = re.sub(r"^(ei |oi )?((duka|ultron|jarvis) )+", "", t)
    if not t:
        return ""
    for padrao, categoria in _RE_SO_DONO:
        if re.search(padrao, t):
            return categoria
    # Apagar generico sem objeto seguro (luz/lampada):
    if re.match(r"^(apaga|apagar|deleta|exclui) "
                r"(tudo|isso|esse|essa|o|a)\b", t) and \
            not re.search(r"\b(luz|luzes|lampada)\b", t):
        return "apagar"
    return ""


def eh_so_dono(texto):
    return bool(motivo_so_dono(texto))


# ------------------------------------- menu de comandos /barra --
# Atalho local instantaneo, sem cerebro: cada /comando
# vira a frase natural que ja funciona e segue o mesmo
# caminho. Estranho nao ve lista nenhuma (silencio de
# sempre); aprovado so usa os normais; o resto e so
# do dono. Menu visual no Telegram: registrado SO no
# escopo do chat do dono (setMyCommands com scope de
# chat, em telegram_bot) — nunca no padrao, que
# mostraria a lista pra qualquer estranho.

_COMANDOS_BARRA = {
    # comando: (frase equivalente, so_dono, descricao)
    # v7.5.6: /atualizar PRIMEIRO (pedido do Senhor)
    # — a ordem daqui e a do menu do dono e a da
    # /ajuda dele. Alias /update abaixo.
    "atualizar": ("se atualize", True,
                  "Me atualiza pra versão mais nova"),
    "aovivo": ("me mostre seus olhos ao vivo", True,
               "Vídeo dos olhos em trechos curtos"),
    "parar": ("para o vídeo", True, "Para o vídeo"),
    "foto": ("me mostra a webcam", True,
             "Foto dos olhos"),
    "movimento": ("tem movimento aí?", True,
                  "Movimento de pessoa no quarto"),
    "fotocorreio": ("manda a foto pro correio", True,
                    "Foto com legenda pro correio"),
    "print": ("print da tela do pc", True,
              "Print da tela do PC"),
    "printtv": ("print da tv", True,
                "Print da TV (confessa: só HA)"),
    "olhos": ("abre os olhos", True, "Abre os olhos"),
    "status": ("como tá meu pc", True, "Como tá o PC"),
    "conectados": ("o que está conectado?", True,
                   "O que está conectado"),
    "casa": ("estado da casa", True, "Estado da casa"),
    "olho": ("abre o olho de deus", True,
             "Olho de Deus leve: camadas públicas"),
    "github": ("upload github", True,
               "Upload do código pro GitHub (pede sim)"),
    "biblioteca": ("biblioteca offline", True,
                   "Biblioteca offline: módulos, "
                   "tamanhos e interruptores"),
    "resumo": ("resumo do dia", True,
               "Resumo do dia: e-mail + calendário"),
    "voz": ("testa a voz", True,
            "Testa a voz mordomo no PC"),
    "instalador": ("gera instalador", True,
                   "Instalador pra outro PC Linux"),
    "instaladorwindows": ("gera instalador windows",
                          True,
                          "Instalador pra PC Windows"),
    "hora": ("que horas são", False, "Que horas são"),
    "clima": ("como tá o clima", False,
              "Como tá o clima"),
    "musica": ("toca uma música", False,
               "Toca uma música"),
    "aprovados": ("quem pode usar o bot?", True,
                  "Quem pode usar o bot"),
    "pedidos": ("quem pediu acesso?", True,
                "Quem pediu acesso"),
    "ajuda": ("", False, "Lista de comandos"),
}
_ALIASES_BARRA = {
    "update": "atualizar",
    "ao_vivo": "aovivo", "video": "aovivo",
    "pararvideo": "parar", "para": "parar",
    "help": "ajuda", "start": "ajuda",
    "pc": "status", "conectado": "conectados",
    "horas": "hora", "tempo": "clima",
    "print_pc": "print", "printpc": "print",
    "print_tv": "printtv",
    "foto_correio": "fotocorreio",
}
# Administrativos com argumento: /aprova <id> etc.
_COMANDOS_BARRA_ARG = {
    "aprova": "aprova", "aprovar": "aprova",
    "recusa": "recusa", "recusar": "recusa",
    "revoga": "revoga", "revogar": "revoga",
}
# Menu visual do dono (escopo do chat dele, so).
MENU_DONO = [(nome, dados[2]) for nome, dados in
             _COMANDOS_BARRA.items()]


def reconhecer_comando_barra(texto):
    """'/foto' -> dict do comando; '/xyz' -> dict com
    'desconhecido'; sem barra -> None (frase natural
    segue o caminho de sempre). Argumento extra so
    vale nos administrativos (/aprova <id>) ou como
    enfeite curto ('/parar por favor'); '/video do
    youtube' nao vira camera."""
    bruto = str(texto or "").strip()
    m = re.match(r"^/([a-zA-Z0-9_]+)(?:@\w+)?"
                 r"(?:\s+(.*?))?\s*$", bruto)
    if not m:
        return None
    nome = m.group(1).lower()
    resto = (m.group(2) or "").strip()
    if nome in _COMANDOS_BARRA_ARG:
        verbo = _COMANDOS_BARRA_ARG[nome]
        return {"comando": verbo,
                "frase": (verbo + " " + resto).strip(),
                "so_dono": True, "argumento": resto}
    canonico = _ALIASES_BARRA.get(nome, nome)
    if canonico not in _COMANDOS_BARRA:
        return {"comando": nome, "desconhecido": True,
                "frase": "", "so_dono": False}
    if resto and normalizar(resto) not in (
            "por favor", "agora", "ai", "pfv"):
        return {"comando": nome, "desconhecido": True,
                "frase": "", "so_dono": False}
    frase, so_dono, descricao = _COMANDOS_BARRA[canonico]
    return {"comando": canonico, "frase": frase,
            "so_dono": so_dono, "descricao": descricao}


def texto_ajuda_barra(papel):
    """Lista curta: dono ve tudo; aprovado so os
    normais (a lista dele nao expoe o resto)."""
    if papel == "dono":
        linhas = ["Às ordens, Senhor. Comandos do bot:"]
        for nome, (_frase, _dono, descricao) in \
                _COMANDOS_BARRA.items():
            linhas.append("/%s — %s" % (nome, descricao))
        linhas.append(
            "Aprovar gente: /aprova <id>, /recusa <id>, "
            "/revoga <nome/id>. Frase normal também "
            "vale, do mesmo jeito.")
        return "\n".join(linhas)
    linhas = ["Olá. Acesso a comando simples — "
              "comandos por aqui:"]
    for nome, (_frase, so_dono, descricao) in \
            _COMANDOS_BARRA.items():
        if not so_dono:
            linhas.append("/%s — %s" % (nome, descricao))
    linhas.append(
        "E frase simples: 'acende a luz do quarto', "
        "'aumenta o volume da TV'. O resto é só do "
        "Senhor.")
    return "\n".join(linhas)
