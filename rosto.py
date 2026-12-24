# rosto.py — Ultron v7.6.3 (base v7.6.2)
# v7.6.3 (madrugada: Carlos dormindo sozinho em luz
# baixa virou "Yasmin" 2x no Telegram): nome so com
# certeza ALTA de verdade — limiar LBPH mais estrito
# (Yasmin 45, demais 50; era 50/55), penalidade em luz
# baixa (brilho<45 aperta 7, <25 aperta 12, escuro<12
# ninguem ganha nome), qualidade minima do rosto
# (tamanho/brilho/contraste/nitidez do recorte cru,
# antes do equalizeHist que amplifica ruido no escuro)
# e confirmacao em quadros distintos consistentes
# (ConfirmadorNome: 4 leituras do mesmo nome/caixa)
# antes de qualquer nome sair daqui. Fraco/deitado/
# escuro = pessoa sem nome, nunca Yasmin nem Carlos.
# v7.5.9 ("Faca algo a mais pra reconhecer que tem
# gente", deitado coberto em luz baixa): Haar girado
# FRACO (detectar_fraco_deitado, vizinhos=2) vira so
# um sinal de apoio da fusao de presenca fraca
# (presenca_fraca.py) — sozinho nao confirma pessoa
# nem nome; nome continua so com certeza alta.
# v7.5.8 (ele deitado em luz baixa de novo, /foto
# sem ver pessoa): faltava a AREA mandar no
# limiar. Agora regioes ensinadas (cama/porta/PC/
# mesa/janela) baixam o limiar do blob (corpo
# coberto na cama conta menor), micro-movimento
# repetido na cama (respiracao/virar) conta como
# pessoa sem nome, e caixa deitada consistente NA
# cama ensinada confirma mesmo sem quadro vazio
# antes (ele ja estava deitado quando liguei —
# antes virava 'objeto parado'). Fora das areas,
# limiares e anti-objeto de sempre. Sem nome.
# v7.5.7 (foto dele deitado na cama, luz baixa:
# 'Nao vejo ninguem' com ele visivel): causa era
# deteccao so de gente EM PE e no claro — Haar de
# corpo/rosto sem realce, blob de movimento so
# vertical (h>=35% da altura) e pessoa imovel
# expirando como objeto. Agora, leve e so com o
# OpenCV que ja existe: realce gamma/CLAHE SO pra
# analise em luz baixa (foto enviada nao muda),
# Haar de rosto/corpo tambem girado 90 graus
# (deitado, cabeca pra qualquer lado), blob largo
# e baixo conta (cama/cobertor), limiar de
# movimento adaptativo ao escuro, regiao da cama
# ensinavel ('estou na cama') e pessoa deitada/
# imovel nao expira em segundos. Nome continua so
# com certeza alta: corpo/rosto fraco = sem nome.
# v7.4.4: identificacao dita por ele ("Sou eu"/"e a
# Yasmin"/"e o fulano") guarda UMA amostra nova do
# quadro atual SO com exatamente um rosto visivel e
# bom e nenhum corpo/outra pessoa junto; rosto lido
# como outra pessoa nunca vira amostra de outro nome.
# Limiar intacto: aprender amostra nao afrouxa nada,
# rosto fraco sozinho continua sem nome.
# v7.4.3: objeto parado (cadeira/roupa/movel/sombra
# fixa) nao e pessoa. Haar de corpo/perfil e blob de
# movimento parados desde o inicio, sem transicao nem
# movimento de verdade, nao viram "alguem entrou" nem
# "rosto desconhecido" nem contagem: ConfirmadorSemNome
# exige entrada observada (apareceu depois de quadro
# vazio, consistente por leituras) ou movimento real;
# blob estatico repetido e absorvido pelo fundo. Na
# duvida, silencio.
# v7.4.1 (foto do Carlos: OUTRA pessoa reconhecida
# como Carlos): limiar apertado pra TODO nome, nao so
# Yasmin. Rosto na camera so ganha nome com certeza
# alta; fraco/ambiguo = pessoa SEM NOME, nunca Carlos
# inventado. A regra "na duvida e o Carlos" vale so
# pra cor/tema e tratamento de quem digita — NAO pra
# rotular rosto. Correcao dele ("essa pessoa nao sou
# eu") aperta o limiar e poe o nome Carlos de molho
# (cooldown), cadastro intacto.
# v7.3.9 (pedido do Carlos: reconhecer corpo todo):
# pessoa no quadro sem rosto de frente — costas,
# perfil, corpo — conta como presente. Detector leve
# que ja vem no OpenCV (Haar upperbody/fullbody +
# profileface, metade do tamanho, so quando nao ha
# rosto) + movimento/silhueta (MOG2 pequeno) pra
# entrada. Sem modelo novo, sem travar o PC dele.
# v7.3.7 (print do Carlos: ele na camera, Ultron ficou
# rosa/roxo chamando de Yasmin): limiar unico de 75 era
# frouxo pra ela. Yasmin so com certeza alta (distancia
# LBPH <= LIMIAR_YASMIN_LBPH, bem mais estrito que o do
# Carlos); leitura fraca/ambigua dela vira Carlos (na
# duvida e o dono, nunca Yasmin nem desconhecido pra
# foto). A confianca agora viaja junto na identidade
# atual, pra tema/identidade conferirem de novo.
# v6.7.10 (adendo): reconhecimento grava quem esta na
# frente da webcam (identidade_atual.json, validade
# curta) pra conversa tratar pelo nome certo; desconhecido
# grava reconhecido=False (volta pro dono, sem inventar).
# v6.7.8: cadastrar pessoa POR FOTO (uma ou varias fotos do PC
# ou a foto que o Modo Vigia tirou do desconhecido): detecta o
# rosto, gera amostras com variacoes leves (brilho/contraste/
# escala/rotacao/espelho) pra compensar foto unica, SOMA as
# amostras se a pessoa ja existir (nunca substitui) e treina
# na hora. Foto original nao sai do PC e nao e copiada: so o
# recorte em cinza vira amostra, como no cadastro pela camera.
# cv2 sempre via ambiente_qt.importar_cv2 (saneia o ambiente
# Qt contaminado pelo pip depois de importar).
# Detecao e cadastro de rosto COM NOME, sem Qt, compartilhado pela
# tela Protecao com rosto (pre-visualizacao + cadastro) e pelo modo
# vigia (foto quando aparece um rosto).
#
# v6.7.2: varias pessoas cadastradas, cada uma com nome digitado e
# amostras na propria subpasta:
#   rosto_cadastro/<slug>/amostra_XX.png + nome.txt (nome exibido)
#   rosto_cadastro/modelo_lbph.yml + rotulos.json (rotulo -> pessoa)
# Cadastro antigo (v6.6/v6.7: amostras soltas em rosto_cadastro/,
# sem nome) e migrado pra pessoa "Carlos" sem apagar nada: os
# arquivos sao MOVIDOS pra rosto_cadastro/carlos/.
#
# Honestidade: isto e o COMECO da protecao — mostra e cadastra,
# NAO trava o Ultron nem desbloqueia nada nesta versao.
# - Deteccao: Haar cascade que ja vem com o OpenCV
#   (cv2.data.haarcascades). Sem OpenCV, nada disso funciona e a
#   tela mostra a dica de instalacao.
# - Reconhecimento: LBPH do opencv-contrib (cv2.face), se existir,
#   treinado com TODAS as pessoas (um rotulo por pessoa). Sem
#   contrib, so deteccao de presenca + dica de instalacao.
# - Amostras e modelo ficam em rosto_cadastro/ ao lado dos .py,
#   no PC do Carlos. Nenhuma imagem sai do PC (o envio pro Drive,
#   se ligado, e das gravacoes/fotos do vigia pro Drive DELE).
import json
import os
import re
import shutil
import time
import unicodedata

PASTA_CADASTRO = "rosto_cadastro"
TOTAL_AMOSTRAS = 40  # v7.36.26: cadastro novo captura 40 (angulos/luz)
TAMANHO_AMOSTRA = 200          # amostras 200x200 em cinza
# v7.4.1: limiar apertado pra TODO nome (era 75 frouxo
# e outra pessoa virou "Carlos" na foto dele).
# v7.6.3: apertou de novo (Carlos dormindo em luz
# baixa casou Yasmin com distancia ~48 < 50) e a luz
# baixa penaliza: o mesmo limiar no claro e no escuro
# era a causa raiz. Distancia LBPH menor = mais
# parecido. Acima do limiar do nome, o rosto e pessoa
# SEM NOME — nunca Carlos/Yasmin inventado. Cada
# correcao dele aperta 5 (piso 32; Yasmin piso 28,
# correcoes dela proprias).
LIMIAR_LBPH = 50               # Carlos e demais nomes
LIMIAR_YASMIN_LBPH = 45        # Yasmin: ainda mais estrito
LIMIAR_PISO_LBPH = 32.0
LIMIAR_YASMIN_PISO_LBPH = 28.0
# Penalidade de luz baixa sobre o limiar (brilho medio
# do quadro 0-255): luz fraca aperta, escuro de
# verdade nao nomeia ninguem (presenca sem nome
# continua valendo — nome e que nao sai).
BRILHO_SEM_NOME = 12.0


def penalidade_luz_baixa(brilho):
    """Quanto o limiar aperta conforme a luz. None =
    brilho desconhecido: sem penalidade (quem chama
    com quadro de verdade sempre passa o brilho)."""
    if brilho is None:
        return 0.0
    try:
        b = float(brilho)
    except Exception:
        return 0.0
    if b < 25.0:
        return 12.0
    if b < 45.0:
        return 7.0
    if b < 70.0:
        return 3.0
    return 0.0
_APERTO_POR_CORRECAO_ROSTO = 5.0
COOLDOWN_CORRECAO_ROSTO_S = 1800.0   # 30 min sem rotular Carlos
NOME_DONO_ROSTO = "Carlos"
NOME_YASMIN_ROSTO = "Yasmin"


def _nome_chave(nome):
    texto = unicodedata.normalize(
        "NFKD", str(nome or "").strip().lower())
    return "".join(c for c in texto
                   if not unicodedata.combining(c))


# ---- correcao "essa pessoa nao sou eu" (v7.4.1) ----
# Estado na memoria (preservada no update, igual ao
# da Yasmin): {rosto_correcoes, rosto_cooldown_ate}.
# Cadastro/amostras nunca sao tocados.
_estado_rosto_cache = {"quando": 0.0, "estado": None}


def _caminho_memoria_rosto():
    return os.environ.get("ULTRON_MEMORIA") or \
        os.path.join(os.path.dirname(
            os.path.abspath(__file__)),
            "memoria_ultron.json")


def _ler_memoria_direto():
    """So as chaves da correcao, direto do JSON:
    carregar_memoria migra/consolida tudo e demora —
    correcao dele e instantanea. None = arquivo
    ilegivel (nunca sobrescrever memoria as cegas)."""
    caminho = _caminho_memoria_rosto()
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else None
    except FileNotFoundError:
        return {}
    except Exception:
        return None


def _gravar_chaves_memoria(chaves):
    caminho = _caminho_memoria_rosto()
    dados = _ler_memoria_direto()
    if dados is None:
        return False
    dados.update(chaves)
    try:
        tmp = caminho + ".tmp-rosto"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
        os.chmod(tmp, 0o600)
        os.replace(tmp, caminho)
        os.chmod(caminho, 0o600)
        return True
    except Exception:
        return False


def estado_correcao_rosto(dados=None):
    """{correcoes, cooldown_ate, limiar} do rosto em
    geral (Carlos e demais nomes; Yasmin tem o dela)."""
    _da_memoria = dados is None
    if _da_memoria:
        agora = time.time()
        cache = _estado_rosto_cache
        if cache["estado"] is not None and \
                agora - cache["quando"] < 5.0:
            return dict(cache["estado"])
        dados = _ler_memoria_direto() or {}
    dados = dados or {}
    try:
        correcoes = max(0, int(
            dados.get("rosto_correcoes") or 0))
    except Exception:
        correcoes = 0
    try:
        cooldown_ate = float(
            dados.get("rosto_cooldown_ate") or 0)
    except Exception:
        cooldown_ate = 0.0
    try:
        correcoes_yasmin = max(0, int(
            dados.get("yasmin_correcoes") or 0))
    except Exception:
        correcoes_yasmin = 0
    estado = {
        "correcoes": correcoes,
        "cooldown_ate": cooldown_ate,
        "correcoes_yasmin": correcoes_yasmin,
        "limiar": max(LIMIAR_PISO_LBPH,
                      LIMIAR_LBPH
                      - _APERTO_POR_CORRECAO_ROSTO
                      * correcoes),
    }
    if _da_memoria:
        _estado_rosto_cache.update(
            quando=time.time(), estado=dict(estado))
    return estado


def registrar_correcao_rosto(agora=None):
    """Ele corrigiu o rotulo ("nao sou eu"): aperta o
    limiar, poe o nome Carlos de molho 30 min e guarda
    na memoria. Cadastro intacto. Devolve o estado."""
    agora = time.time() if agora is None else float(agora)
    dados = _ler_memoria_direto() or {}
    estado = estado_correcao_rosto(dados)
    estado["correcoes"] += 1
    estado["cooldown_ate"] = \
        agora + COOLDOWN_CORRECAO_ROSTO_S
    estado["limiar"] = max(
        LIMIAR_PISO_LBPH,
        LIMIAR_LBPH - _APERTO_POR_CORRECAO_ROSTO
        * estado["correcoes"])
    _gravar_chaves_memoria({
        "rosto_correcoes": estado["correcoes"],
        "rosto_cooldown_ate": estado["cooldown_ate"],
    })
    _estado_rosto_cache.update(
        quando=time.time(), estado=dict(estado))
    return estado


def limiar_para(nome, estado=None, brilho=None):
    """Distancia maxima pra aceitar esse nome, ja com
    o aperto aprendido das correcoes dele e a
    penalidade da luz baixa (v7.6.3). Escuro de
    verdade (brilho<12): -1, ninguem ganha nome."""
    if brilho is not None:
        try:
            if float(brilho) < BRILHO_SEM_NOME:
                return -1.0
        except Exception:
            pass
    if estado is None:
        estado = estado_correcao_rosto()
    if _nome_chave(nome) == _nome_chave(NOME_YASMIN_ROSTO):
        base = max(LIMIAR_YASMIN_PISO_LBPH,
                   LIMIAR_YASMIN_LBPH
                   - _APERTO_POR_CORRECAO_ROSTO
                   * int(estado.get("correcoes_yasmin")
                         or 0))
    else:
        base = float(estado.get("limiar") or LIMIAR_LBPH)
    return base - penalidade_luz_baixa(brilho)


def nome_barrado(nome, confianca, agora=None,
                 estado=None, brilho=None,
                 qualidade_boa=None):
    """True se esse nome NAO pode rotular o rosto:
    confianca fraca/ausente, Senhor em cooldown pos-
    correcao, escuro/luz baixa demais pra distancia,
    ou qualidade do rosto insuficiente (v7.6.3).
    Rosto barrado = pessoa sem nome."""
    if qualidade_boa is False:
        return True
    if estado is None:
        estado = estado_correcao_rosto()
    agora = time.time() if agora is None else float(agora)
    if _nome_chave(nome) == _nome_chave(NOME_DONO_ROSTO) \
            and agora < float(estado.get("cooldown_ate")
                              or 0):
        return True
    try:
        conf = float(confianca)
    except Exception:
        return True    # sem confianca = ambiguo
    return conf > limiar_para(nome, estado=estado,
                              brilho=brilho)


def reconhecer_correcao_rosto(texto):
    """Correcao local "essa pessoa nao sou eu" (frase
    dele + parafrases/typos), ou None. Nao rouba
    conversa: "nao sou eu que fiz isso", "nao e o
    Carlos que ligou", "quem sou eu" = None."""
    t = _sem_acento_rosto(texto)
    if not t or len(t) > 80:
        return None
    dono = r"(?:o\s+)?(?:carlos|duda)"
    padroes = (
        r"^nao sou eu(?: nao)?$",
        r"^(?:essa|esse|aquele|aquela)(?: pessoa| ai)? "
        r"nao sou eu(?: nao)?$",
        r"^eu nao sou (?:essa|esse) pessoa(?: ai)?$",
        r"^nao sou (?:essa|esse) pessoa(?: ai)?$",
        r"^(?:esse|essa)(?: rosto)? nao e meu$",
        r"^nao e " + dono + r"(?: nao)?$",
        r"^(?:essa|esse|aquele|aquela)(?: pessoa| ai)? "
        r"nao e " + dono + r"(?: nao)?$",
        r"^(?:voce |vc )?(?:me )?confundiu"
        r"(?: a pessoa| com outra pessoa| de novo)?$",
        r"^(?:voce |vc )?reconheceu errado$",
        r"^(?:voce |vc )?errou o rosto$",
        r"^(?:para|pare) de dizer que sou eu$",
        r"^nao sou eu[, ]+e outra pessoa$",
        r"^(?:essa|esse) nao sou eu[, ]+"
        r"e outra pessoa$",
    )
    if any(re.match(p, t) for p in padroes):
        return {"tipo": "correcao_rosto"}
    return None


def _sem_acento_rosto(texto):
    t = _nome_chave(texto)
    t = re.sub(r"[!?.…,]+$", "", t).strip()
    t = re.sub(r"\s+", " ", t.replace(",", ", "))
    t = re.sub(r"^(?:ei |oi )?ultron[, ]+", "", t)
    return t.strip()
NOME_CADASTRO_ANTIGO = "Carlos"
ARQUIVO_MODELO = "modelo_lbph.yml"
ARQUIVO_ROTULOS = "rotulos.json"
ARQUIVO_NOME = "nome.txt"
ARQUIVO_ULTIMO_DESCONHECIDO = "ultimo_desconhecido.json"
ARQUIVO_IDENTIDADE_ATUAL = "identidade_atual.json"
MAX_AMOSTRAS_POR_PESSOA = 120
DICA_OPENCV = ("Pra câmera ao vivo e detecção de rosto, instale o "
               "OpenCV uma vez: sudo apt install python3-opencv")
DICA_CONTRIB = ("Pra reconhecer rostos pelo nome (não só "
                "detectar), o python3-opencv do Mint normalmente "
                "já traz o reconhecimento. Se ainda faltar: pip "
                "install --user --break-system-packages "
                "opencv-contrib-python")


def registrar_identidade_atual(nome, reconhecido, base=None,
                               quando=None, confianca=None,
                               brilho=None,
                               qualidade_boa=None):
    """Grava quem a webcam reconheceu agora (ou que e
    desconhecido), COM a distancia LBPH da leitura e
    (v7.6.3) o brilho/qualidade do rosto. identidade/
    tema leem com validade curta e conferem tudo
    (Yasmin fraca/escura nao vale)."""
    import time as _time
    pasta = pasta_cadastro(base)
    try:
        os.makedirs(pasta, exist_ok=True)
        try:
            conf = float(confianca) \
                if confianca is not None else None
        except Exception:
            conf = None
        try:
            brilho_f = float(brilho) \
                if brilho is not None else None
        except Exception:
            brilho_f = None
        estado = {
            "nome": limpar_nome(nome) if reconhecido else "",
            "reconhecido": bool(reconhecido and nome),
            "confianca": conf,
            "brilho": brilho_f,
            "qualidade_boa": (None if qualidade_boa
                              is None
                              else bool(qualidade_boa)),
            "quando": float(quando if quando is not None
                            else _time.time()),
        }
        caminho = os.path.join(pasta, ARQUIVO_IDENTIDADE_ATUAL)
        temporario = caminho + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False)
        os.replace(temporario, caminho)
        return estado
    except Exception:
        return None


def obter_identidade_atual(base=None, max_idade_s=180,
                           agora=None):
    """Estado fresco do rosto, ou None (velho/desconhecido)."""
    import time as _time
    caminho = os.path.join(pasta_cadastro(base),
                           ARQUIVO_IDENTIDADE_ATUAL)
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        return None
    if not isinstance(estado, dict) \
            or estado.get("reconhecido") is not True \
            or not str(estado.get("nome") or "").strip():
        return None
    agora = _time.time() if agora is None else float(agora)
    try:
        quando = float(estado.get("quando") or 0)
    except Exception:
        return None
    if quando <= 0 or agora - quando > float(max_idade_s):
        return None
    return estado


def pasta_cadastro(base=None):
    base = base or os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, PASTA_CADASTRO)


def importar_cv2():
    """cv2 tardio e protegido (v6.7.8): importar o OpenCV do
    pip contamina QT_PLUGIN_PATH; ambiente_qt saneia logo
    depois, pra proxima janela nao abortar. Levanta se faltar."""
    try:
        import ambiente_qt
        return ambiente_qt.importar_cv2()
    except ImportError:
        import cv2
        return cv2


def tem_opencv():
    try:
        importar_cv2()
        return True
    except Exception:
        return False


def tem_contrib(cv2=None):
    try:
        if cv2 is None:
            cv2 = importar_cv2()
        return hasattr(cv2, "face") and hasattr(
            cv2.face, "LBPHFaceRecognizer_create")
    except Exception:
        return False


# ------------------------------------------------------------------
# Nomes de pessoa / pastas
# ------------------------------------------------------------------
def limpar_nome(nome):
    """Nome de exibicao limpo (espacos colapsados, sem controle)."""
    texto = re.sub(r"\s+", " ", str(nome or "")).strip()
    texto = "".join(c for c in texto if c.isprintable())
    return texto[:60].strip()


def slug_nome(nome):
    """Nome -> nome de pasta seguro: 'Maria Clara' -> 'maria-clara'.

    Sem acento, minuscula, so [a-z0-9-]; nunca '.', '..' nem
    separador de caminho — nao sai de rosto_cadastro/ de jeito
    nenhum.
    """
    texto = unicodedata.normalize("NFD", limpar_nome(nome).lower())
    texto = "".join(c for c in texto
                    if unicodedata.category(c) != "Mn")
    texto = re.sub(r"[^a-z0-9]+", "-", texto).strip("-")
    return texto[:40].strip("-") or "pessoa"


def texto_reconhecido(nome):
    """'Yasmin reconhecida' / 'Carlos — rosto reconhecido'.

    Genero so quando e obvio pelo nome terminado em 'a'; senao
    forma neutra, sem chutar.
    """
    nome = limpar_nome(nome)
    if not nome:
        return "Rosto reconhecido"
    primeiro = nome.split()[0].lower()
    if primeiro.endswith("a"):
        return "%s reconhecida" % nome
    return "%s — rosto reconhecido" % nome


def _amostras_em(pasta):
    try:
        return sorted(
            os.path.join(pasta, nome) for nome in os.listdir(pasta)
            if nome.startswith("amostra_") and nome.endswith(".png")
            and os.path.isfile(os.path.join(pasta, nome)))
    except Exception:
        return []


def _migrar_cadastro_antigo(base=None):
    """Amostras soltas (sem nome) viram a pessoa 'Carlos'.

    Move (nao apaga) amostra_*.png de rosto_cadastro/ pra
    rosto_cadastro/carlos/ e grava o nome.txt. Idempotente: sem
    amostras soltas, nao faz nada. Se ja existir carlos/ com
    amostras, as soltas entram com nome livre (nada e perdido).
    """
    pasta = pasta_cadastro(base)
    soltas = _amostras_em(pasta)
    if not soltas:
        return
    destino = os.path.join(pasta, slug_nome(NOME_CADASTRO_ANTIGO))
    try:
        os.makedirs(destino, exist_ok=True)
        for origem in soltas:
            alvo = os.path.join(destino, os.path.basename(origem))
            sufixo = 2
            while os.path.exists(alvo):
                raiz, ext = os.path.splitext(
                    os.path.basename(origem))
                alvo = os.path.join(
                    destino, "%s-%d%s" % (raiz, sufixo, ext))
                sufixo += 1
            shutil.move(origem, alvo)
        caminho_nome = os.path.join(destino, ARQUIVO_NOME)
        if not os.path.isfile(caminho_nome):
            with open(caminho_nome, "w", encoding="utf-8") as f:
                f.write(NOME_CADASTRO_ANTIGO + "\n")
    except Exception:
        # Migracao falhou no meio: o que ja moveu fica, o resto
        # continua solto e a proxima chamada tenta de novo.
        pass


def listar_pessoas(base=None):
    """[{'nome', 'slug', 'pasta', 'amostras': n}, ...] por nome.

    Migra o cadastro antigo sem nome pra 'Carlos' antes de listar.
    Pasta sem amostra nenhuma nao conta como pessoa cadastrada.
    """
    _migrar_cadastro_antigo(base)
    pasta = pasta_cadastro(base)
    pessoas = []
    try:
        nomes = sorted(os.listdir(pasta))
    except Exception:
        return pessoas
    for slug in nomes:
        subpasta = os.path.join(pasta, slug)
        if not os.path.isdir(subpasta):
            continue
        amostras = _amostras_em(subpasta)
        if not amostras:
            continue
        nome = ""
        try:
            with open(os.path.join(subpasta, ARQUIVO_NOME),
                      encoding="utf-8") as f:
                nome = limpar_nome(f.read())
        except Exception:
            nome = ""
        if not nome:
            nome = slug.replace("-", " ").title()
        pessoas.append({"nome": nome, "slug": slug,
                        "pasta": subpasta,
                        "amostras": len(amostras)})
    pessoas.sort(key=lambda p: p["nome"].lower())
    return pessoas


def pessoa_por_nome(nome, base=None):
    """Pessoa cadastrada com esse nome (ou slug), ou None."""
    alvo_nome = limpar_nome(nome).lower()
    alvo_slug = slug_nome(nome)
    if not alvo_nome:
        return None
    for pessoa in listar_pessoas(base):
        if pessoa["nome"].lower() == alvo_nome \
                or pessoa["slug"] == alvo_slug:
            return pessoa
    return None


def amostras_salvas(base=None, nome=None):
    """Caminhos das amostras. Sem nome: de todas as pessoas."""
    if nome:
        pessoa = pessoa_por_nome(nome, base)
        if pessoa is None:
            return []
        return _amostras_em(pessoa["pasta"])
    todas = []
    for pessoa in listar_pessoas(base):
        todas.extend(_amostras_em(pessoa["pasta"]))
    return sorted(todas)


def tem_cadastro(base=None, nome=None):
    if nome:
        return pessoa_por_nome(nome, base) is not None
    return len(listar_pessoas(base)) > 0


# ------------------------------------------------------------------
# Deteccao (Haar) e recorte
# ------------------------------------------------------------------
_cascade = None
_cascade_erro = ""


def obter_cascade(cv2):
    """Haar cascade frontal, carregado uma vez. None se faltar."""
    global _cascade, _cascade_erro
    if _cascade is not None:
        return _cascade
    try:
        caminho = os.path.join(
            cv2.data.haarcascades,
            "haarcascade_frontalface_default.xml")
        cascade = cv2.CascadeClassifier(caminho)
        if cascade.empty():
            _cascade_erro = ("Não achei o arquivo de detecção de "
                             "rosto do OpenCV (%s)." % caminho)
            return None
        _cascade = cascade
        return cascade
    except Exception as exc:
        _cascade_erro = "Detecção de rosto indisponível: %s" % exc
        return None


def detectar_rostos(cv2, quadro_bgr,
                    tentar_deitado=True):
    """[(x, y, w, h), ...] do maior pro menor. [] sem
    rosto/erro. v7.5.7: em luz baixa analisa o quadro
    realcado (gamma/CLAHE, so analise) e, sem rosto
    em pe, tenta o quadro girado 90 graus dos dois
    lados — cabeca deitada no travesseiro tambem e
    rosto no quadro. Rosto deitado reconhecido fraco
    continua sem nome (limiar intacto)."""
    cascade = obter_cascade(cv2)
    if cascade is None or quadro_bgr is None:
        return []
    try:
        cinza = cv2.cvtColor(quadro_bgr, cv2.COLOR_BGR2GRAY)
        brilho = brilho_medio(cinza)
        analise = realcar_luz_baixa(cv2, cinza, brilho)
        altura, largura = cinza.shape[:2]
        caixas = _detectar_cascade(
            cv2, analise, cascade, 40, 40,
            min_neighbors=5)
        if not caixas and tentar_deitado and \
                hasattr(cv2, "rotate"):
            for sentido in ("horario", "antihorario"):
                try:
                    girado = _girar(cv2, analise, sentido)
                    achados = _detectar_cascade(
                        cv2, girado, cascade, 40, 40,
                        min_neighbors=5)
                    caixas += [
                        _caixa_do_girado(
                            c, largura, altura, sentido)
                        for c in achados]
                except Exception:
                    pass
                if caixas:
                    break
        caixas.sort(key=lambda c: c[2] * c[3],
                    reverse=True)
        return _sem_caixas_duplicadas(caixas)
    except Exception:
        return []


def _sem_caixas_duplicadas(caixas):
    """v7.4.1 multi-rosto: caixa sobreposta da MESMA
    cara (Haar as vezes duplica) nao vira 2 pessoas;
    rostos separados ficam todos."""
    unicas = []
    for caixa in caixas or []:
        x, y, w, h = [int(v) for v in caixa]
        duplicada = False
        for (ux, uy, uw, uh) in unicas:
            ix = max(0, min(x + w, ux + uw) - max(x, ux))
            iy = max(0, min(y + h, uy + uh) - max(y, uy))
            inter = ix * iy
            menor = min(w * h, uw * uh) or 1
            if inter / float(menor) > 0.4:
                duplicada = True
                break
        if not duplicada:
            unicas.append((x, y, w, h))
    return unicas


# ---------------- luz baixa / deitado (v7.5.7) ----------------
# Brilho medio do quadro (0-255): abaixo de 70 o Haar
# cru perde rosto/corpo; abaixo de 45 e luz fraca
# (TV/abajur); abaixo de 12, escuro de verdade.
BRILHO_ANALISE_REALCE = 70.0
BRILHO_LUZ_FRACA = 45.0
BRILHO_ESCURO = 12.0
_luts_gamma = {}
_clahe = None


def brilho_medio(imagem):
    """Brilho medio 0-255 ou None. Aceita quadro BGR
    ou cinza (numpy)."""
    try:
        return float(imagem.mean())
    except Exception:
        return None


def _lut_gamma(cv2, gamma):
    if gamma in _luts_gamma:
        return _luts_gamma[gamma]
    lut = None
    try:
        import numpy as _np
        valores = [min(255, int(round(
            255.0 * ((i / 255.0) ** gamma))))
            for i in range(256)]
        lut = _np.array(valores, dtype="uint8")
    except Exception:
        lut = None
    _luts_gamma[gamma] = lut
    return lut


def realcar_luz_baixa(cv2, cinza, brilho=None):
    """Realce SO pra analise (a foto enviada nao e
    alterada): gamma conforme o escuro + CLAHE leve
    quando o OpenCV traz. Quadro claro volta igual,
    sem custo. Falha = cinza original, nunca quebra
    a deteccao."""
    if cinza is None:
        return cinza
    if brilho is None:
        brilho = brilho_medio(cinza)
    if brilho is None or brilho >= BRILHO_ANALISE_REALCE:
        return cinza
    gamma = (0.45 if brilho < 20 else
             0.55 if brilho < BRILHO_LUZ_FRACA else 0.7)
    try:
        global _clahe
        imagem = cinza
        try:
            if _clahe is None and hasattr(
                    cv2, "createCLAHE"):
                _clahe = cv2.createCLAHE(
                    clipLimit=2.0, tileGridSize=(8, 8))
            if _clahe is not None:
                imagem = _clahe.apply(imagem)
        except Exception:
            imagem = cinza
        lut = _lut_gamma(cv2, gamma)
        if lut is not None and hasattr(cv2, "LUT"):
            return cv2.LUT(imagem, lut)
        return imagem
    except Exception:
        return cinza


def caixa_deitada(caixa):
    """Caixa larga e baixa = corpo deitado/coberto,
    nao gente em pe."""
    try:
        _x, _y, w, h = [float(v) for v in caixa]
        return w >= 1.3 * max(1.0, h)
    except Exception:
        return False


def _caixa_do_girado(caixa, largura, altura, sentido):
    """Caixa achada na imagem girada 90 graus volta
    pras coordenadas do quadro original.
    sentido: 'horario' (cabeca pra esquerda vira em
    pe) ou 'antihorario' (cabeca pra direita)."""
    x, y, w, h = [int(v) for v in caixa]
    if sentido == "horario":
        return (y, altura - x - w, h, w)
    return (largura - y - h, x, h, w)


def _girar(cv2, cinza, sentido):
    codigo = (cv2.ROTATE_90_CLOCKWISE
              if sentido == "horario"
              else cv2.ROTATE_90_COUNTERCLOCKWISE)
    return cv2.rotate(cinza, codigo)


_cascades_extra = {}


def _obter_cascade_nome(cv2, nome_arquivo):
    if nome_arquivo in _cascades_extra:
        return _cascades_extra[nome_arquivo]
    cascade = None
    try:
        caminho = os.path.join(cv2.data.haarcascades,
                               nome_arquivo)
        if os.path.isfile(caminho):
            bruto = cv2.CascadeClassifier(caminho)
            if not bruto.empty():
                cascade = bruto
    except Exception:
        cascade = None
    _cascades_extra[nome_arquivo] = cascade
    return cascade


def _detectar_cascade(cv2, cinza, cascade, min_w,
                      min_h, min_neighbors=4):
    altura, largura = cinza.shape[:2]
    escala = 0.5 if largura > 400 else 1.0
    pequeno = cv2.resize(
        cinza, (int(largura * escala),
                int(altura * escala))) \
        if escala != 1.0 else cinza
    achados = cascade.detectMultiScale(
        pequeno, scaleFactor=1.1,
        minNeighbors=int(min_neighbors),
        minSize=(int(min_w * escala),
                 int(min_h * escala)))
    return [(int(x / escala), int(y / escala),
             int(w / escala), int(h / escala))
            for (x, y, w, h) in achados]


def detectar_corpo(cv2, quadro_bgr):
    """Pessoa sem rosto de frente: corpo (upperbody/
    fullbody Haar) ou rosto de perfil (profileface, os
    dois lados). [(x,y,w,h)] ou []. Leve: metade do
    tamanho, so chamado quando nao ha rosto frontal.
    v7.5.7: analise realcada em luz baixa, limiar um
    pouco mais solto no escuro (o ConfirmadorSemNome
    segura objeto parado) e, sem corpo em pe, corpo
    girado 90 graus — deitado na cama, de perfil ou
    parcialmente coberto conta como pessoa."""
    if quadro_bgr is None:
        return []
    try:
        cinza = cv2.cvtColor(quadro_bgr,
                             cv2.COLOR_BGR2GRAY)
    except Exception:
        return []
    brilho = brilho_medio(cinza)
    analise = realcar_luz_baixa(cv2, cinza, brilho)
    vizinhos = 3 if (brilho is not None
                     and brilho < BRILHO_LUZ_FRACA) else 4
    altura, largura = cinza.shape[:2]
    caixas = []
    for nome in ("haarcascade_upperbody.xml",
                 "haarcascade_fullbody.xml"):
        cascade = _obter_cascade_nome(cv2, nome)
        if cascade is not None:
            try:
                caixas += _detectar_cascade(
                    cv2, analise, cascade, 60, 90,
                    min_neighbors=vizinhos)
            except Exception:
                pass
            if caixas:
                break
    if not caixas and hasattr(cv2, "rotate"):
        # Deitado: upperbody girado dos dois lados.
        cascade = _obter_cascade_nome(
            cv2, "haarcascade_upperbody.xml")
        if cascade is not None:
            for sentido in ("horario", "antihorario"):
                try:
                    girado = _girar(cv2, analise, sentido)
                    achados = _detectar_cascade(
                        cv2, girado, cascade, 60, 90,
                        min_neighbors=vizinhos)
                    caixas += [
                        _caixa_do_girado(
                            c, largura, altura, sentido)
                        for c in achados]
                except Exception:
                    pass
                if caixas:
                    break
    cascade = _obter_cascade_nome(
        cv2, "haarcascade_profileface.xml")
    if cascade is not None:
        for imagem, espelhado in ((analise, False),
                                  (None, True)):
            try:
                if espelhado:
                    imagem = cv2.flip(analise, 1)
                achados = _detectar_cascade(
                    cv2, imagem, cascade, 40, 40,
                    min_neighbors=vizinhos)
                for (x, y, w, h) in achados:
                    if espelhado:
                        x = largura - x - w
                    caixas.append((x, y, w, h))
            except Exception:
                pass
    caixas = _sem_caixas_duplicadas(caixas)
    caixas.sort(key=lambda c: c[2] * c[3], reverse=True)
    return caixas[:4]


def detectar_fraco_deitado(cv2, quadro_bgr):
    """Haar girado com limiar solto (vizinhos=2):
    caixa deitada possivel em luz baixa/coberto.
    v7.5.9: e so SINAL FRACO pra fusao de presenca
    (presenca_fraca.py) — sozinho nao confirma
    pessoa, nunca da nome. Chamador degrada (a cada
    poucas leituras, so em luz baixa sem deteccao
    forte) pra nao pesar no PC dele."""
    if quadro_bgr is None or not hasattr(cv2, "rotate"):
        return []
    try:
        cinza = cv2.cvtColor(quadro_bgr,
                             cv2.COLOR_BGR2GRAY)
    except Exception:
        return []
    brilho = brilho_medio(cinza)
    analise = realcar_luz_baixa(cv2, cinza, brilho)
    altura, largura = cinza.shape[:2]
    for nome, min_w, min_h in (
            ("haarcascade_upperbody.xml", 60, 90),
            ("haarcascade_frontalface_default.xml",
             40, 40)):
        cascade = _obter_cascade_nome(cv2, nome)
        if cascade is None:
            continue
        caixas = []
        for sentido in ("horario", "antihorario"):
            try:
                girado = _girar(cv2, analise, sentido)
                achados = _detectar_cascade(
                    cv2, girado, cascade, min_w, min_h,
                    min_neighbors=2)
                caixas += [
                    _caixa_do_girado(
                        c, largura, altura, sentido)
                    for c in achados]
            except Exception:
                pass
            if caixas:
                break
        if caixas:
            return _sem_caixas_duplicadas(caixas)[:2]
    return []


def _iou(a, b):
    try:
        ax, ay, aw, ah = [float(v) for v in a]
        bx, by, bw, bh = [float(v) for v in b]
    except Exception:
        return 0.0
    ix = max(0.0, min(ax + aw, bx + bw) - max(ax, bx))
    iy = max(0.0, min(ay + ah, by + bh) - max(ay, by))
    inter = ix * iy
    uniao = aw * ah + bw * bh - inter
    return inter / uniao if uniao > 0 else 0.0


class ConfirmadorSemNome(object):
    """Evidencia de pessoa SEM nome (corpo de costas,
    perfil, rosto nao reconhecido) sem transformar
    objeto parado em pessoa (v7.4.3).

    Confirma so com: movimento real, OU caixa que
    APARECEU depois de quadro vazio observado e fica
    consistente por 3 leituras (entrada de verdade).
    Caixa igual desde o inicio da sessao, sem nunca
    mexer = cadeira/roupa/movel: suprime ate sumir ou
    mexer de verdade. Confirmado que fica perfeitamente
    estatico por muito tempo (objeto que ficou depois
    que a pessoa saiu) tambem vira fundo. Na duvida,
    False: silencio, contagem zero, sem foto."""

    LEITURAS_CONFIRMA = 3
    ESTATICO_CONFIRMADO_MAX = 150  # ~5 min a cada 2 s
    # v7.5.7: deitado dormindo fica imovel muito
    # mais que 5 min — caixa larga nao expira como
    # objeto em pe (~1 h a cada 2 s; micro-
    # movimento/respiracao zera a conta antes).
    ESTATICO_DEITADO_MAX = 1800
    VAZIO_PARA_FECHAR = 3

    def __init__(self):
        self._vazio_visto = False
        self._candidato = None
        self._candidato_leituras = 0
        self._candidato_identicas = 0
        self._confirmado = False
        self._ultima_caixa = None
        self._estatico = 0
        self._suprimido = None
        self._vazio_seguidas = 0

    def observar(self, caixas, movimento=False,
                 luz_baixa=False, na_cama=False):
        caixas = [tuple(int(v) for v in c)
                  for c in (caixas or []) if c]
        caixa = max(caixas, key=lambda c: c[2] * c[3]) \
            if caixas else None
        if movimento:
            # Mexeu de verdade: pessoa, mesmo sem caixa.
            self._confirmado = True
            self._suprimido = None
            self._estatico = 0
            self._vazio_seguidas = 0
            if caixa is not None:
                self._ultima_caixa = caixa
            return True
        if caixa is None:
            self._vazio_seguidas += 1
            self._vazio_visto = True
            self._candidato = None
            self._candidato_leituras = 0
            self._candidato_identicas = 0
            if self._vazio_seguidas >= \
                    self.VAZIO_PARA_FECHAR:
                self._confirmado = False
                self._suprimido = None
                self._estatico = 0
                self._ultima_caixa = None
            # Piscada curta de quem ja confirmou nao
            # apaga a pessoa na hora.
            return bool(self._confirmado)
        self._vazio_seguidas = 0
        if self._suprimido is not None and \
                _iou(caixa, self._suprimido) > 0.8 and \
                not (na_cama and luz_baixa
                     and caixa_deitada(caixa)):
            return False
        if self._confirmado:
            if self._ultima_caixa is not None and \
                    _iou(caixa, self._ultima_caixa) > 0.92:
                self._estatico += 1
                teto = (self.ESTATICO_DEITADO_MAX
                        if caixa_deitada(caixa)
                        or luz_baixa
                        else self.ESTATICO_CONFIRMADO_MAX)
                if self._estatico >= teto:
                    # Ficou so o objeto: vira fundo.
                    self._confirmado = False
                    self._suprimido = caixa
                    self._estatico = 0
                    return False
            else:
                self._estatico = 0
            self._ultima_caixa = caixa
            return True
        if self._candidato is not None and \
                _iou(caixa, self._candidato) > 0.5:
            self._candidato_leituras += 1
            # Pessoa viva nao e pixel-perfeita: caixa
            # EXATAMENTE igual leitura apos leitura, sem
            # movimento, e objeto — nao confirma.
            if caixa == self._ultima_caixa:
                self._candidato_identicas += 1
            else:
                self._candidato_identicas = 0
            self._candidato = caixa
        else:
            self._candidato = caixa
            self._candidato_leituras = 1
            self._candidato_identicas = 0
        self._ultima_caixa = caixa
        if self._candidato_leituras >= \
                self.LEITURAS_CONFIRMA and \
                (self._vazio_visto or na_cama) and \
                (caixa_deitada(caixa) or luz_baixa):
            # v7.5.7: entrou (quadro vazio antes) e
            # deitou — caixa larga identica em luz
            # baixa e pessoa imovel, nao objeto.
            self._confirmado = True
            self._estatico = 0
            return True
        if self._candidato_identicas >= 10:
            self._suprimido = caixa
            self._candidato = None
            self._candidato_leituras = 0
            self._candidato_identicas = 0
            return False
        if self._candidato_leituras >= \
                self.LEITURAS_CONFIRMA and \
                self._candidato_identicas < \
                self.LEITURAS_CONFIRMA - 1:
            if self._vazio_visto:
                self._confirmado = True
                self._estatico = 0
                return True
            # Igual desde o inicio, sem entrada
            # observada nem movimento: objeto parado.
            self._suprimido = caixa
            self._candidato = None
            self._candidato_leituras = 0
            return False
        return False


def _sobrepoe_regiao(caixa, largura, altura, regiao):
    """Fracao da caixa dentro da regiao normalizada
    (x0,y0,x1,y1 em 0-1) da cama ensinada."""
    if not regiao or not largura or not altura:
        return 0.0
    try:
        x, y, w, h = [float(v) for v in caixa]
        rx0, ry0, rx1, ry1 = [float(v) for v in regiao]
        ix = max(0.0, min(x + w, rx1 * largura)
                 - max(x, rx0 * largura))
        iy = max(0.0, min(y + h, ry1 * altura)
                 - max(y, ry0 * altura))
        return (ix * iy) / max(1.0, w * h)
    except Exception:
        return 0.0


def blob_e_pessoa(caixa, area, largura, altura,
                  escuro=False, regiao_cama=None,
                  regioes=None):
    """Blob de movimento do tamanho de pessoa — em pe
    OU deitado (largo e baixo, cama/cobertor).
    v7.5.7: antes so vertical (h>=35% da altura) e
    quem deitava sumia. Na regiao da cama ensinada o
    limiar e um pouco menor (corpo coberto)."""
    try:
        x, y, w, h = [float(v) for v in caixa]
        largura = float(largura)
        altura = float(altura)
        area_frac = float(area) / max(
            1.0, largura * altura)
    except Exception:
        return False
    na_cama = _sobrepoe_regiao(
        caixa, largura, altura, regiao_cama) >= 0.5
    # v7.5.8: qualquer area ensinada baixa o limiar;
    # na cama em luz baixa, corpo coberto conta menor
    # ainda (era o blob que sumia debaixo do cobertor).
    em_area = na_cama or any(
        _sobrepoe_regiao(caixa, largura, altura,
                         regiao) >= 0.5
        for regiao in (regioes or {}).values())
    if na_cama and escuro:
        area_min = 0.012
    elif escuro or em_area:
        area_min = 0.025
    else:
        area_min = 0.03
    if area_frac < area_min:
        return False
    em_pe = h >= (0.28 if em_area else 0.35) * altura
    deitado = (w >= 0.32 * largura
               and h >= 0.11 * altura)
    na_cama_deitado = (na_cama
                       and w >= (0.18 if escuro
                                 else 0.25) * largura
                       and h >= (0.07 if escuro
                                 else 0.10) * altura)
    return bool(em_pe or deitado or na_cama_deitado)


class FundoMovimento(object):
    """Movimento+silhueta leve (MOG2 em quadro pequeno):
    blob do tamanho de pessoa = alguem no quadro mesmo
    de costas/sem rosto. Complementa o Haar de corpo
    (que pega parado); aqui pega quem entrou/mexeu.
    Aquecimento: primeiras leituras nao contam (fundo
    ainda aprendendo). Subtrator injetavel pros testes.
    v7.5.7: blob deitado (largo/baixo) conta, analise
    realcada em luz baixa com limiar adaptativo ao
    escuro, regiao da cama ensinavel e pessoa deitada
    imovel nao e absorvida em 30 s (respiracao/micro-
    movimento zera a conta de parado)."""

    AQUECIMENTO = 8

    # Blob com a mesma caixa por muitas leituras =
    # objeto parado/fantasma de quem saiu, nao pessoa.
    ESTATICO_MAX = 15
    # Deitado/dormindo: ~30 min a cada 2 s.
    ESTATICO_DEITADO_MAX = 900

    def __init__(self, subtrator=None):
        self._subtrator = subtrator
        self._injetado = subtrator is not None
        self._leituras = 0
        self._ultima_caixa = None
        self._ultima_area = 0.0
        self._estatico = 0
        self._escuro = None
        self.regiao_cama = None
        # v7.5.8: areas ensinadas + micro-movimento
        self.regioes = {}
        self.ultima_area = ""
        self._micro_cama_seguidas = 0
        # Ultimo blob nas coordenadas do quadro
        # original (pra caixa/ensino da cama).
        self.ultima_caixa_quadro = None
        self.ultimo_deitado = False

    def definir_regiao_cama(self, regiao):
        """Regiao normalizada (x0,y0,x1,y1) ensinada
        pelo 'estou na cama', ou None pra apagar."""
        try:
            if regiao is None:
                self.regiao_cama = None
                return None
            valores = [float(v) for v in regiao]
            if len(valores) != 4:
                return self.regiao_cama
            x0, y0, x1, y1 = valores
            x0, x1 = sorted((max(0.0, min(1.0, x0)),
                             max(0.0, min(1.0, x1))))
            y0, y1 = sorted((max(0.0, min(1.0, y0)),
                             max(0.0, min(1.0, y1))))
            if x1 - x0 < 0.05 or y1 - y0 < 0.05:
                return self.regiao_cama
            self.regiao_cama = (x0, y0, x1, y1)
        except Exception:
            pass
        return self.regiao_cama

    def definir_regioes(self, regioes):
        """Areas ensinadas {nome: [x0,y0,x1,y1]}
        (v7.5.8). A cama tambem vira regiao_cama."""
        limpas = {}
        for nome, regiao in (regioes or {}).items():
            try:
                valores = [float(v) for v in regiao]
            except Exception:
                continue
            if len(valores) != 4:
                continue
            x0, y0, x1, y1 = valores
            x0, x1 = sorted((max(0.0, min(1.0, x0)),
                             max(0.0, min(1.0, x1))))
            y0, y1 = sorted((max(0.0, min(1.0, y0)),
                             max(0.0, min(1.0, y1))))
            if x1 - x0 >= 0.05 and y1 - y0 >= 0.05:
                limpas[str(nome)] = (x0, y0, x1, y1)
        self.regioes = limpas
        if "cama" in limpas:
            self.regiao_cama = limpas["cama"]
        return self.regioes

    def _area_do_blob(self, caixa, largura, altura):
        melhor, frac_melhor = "", 0.0
        for nome, regiao in (self.regioes or {}).items():
            frac = _sobrepoe_regiao(
                caixa, largura, altura, regiao)
            if frac > frac_melhor:
                melhor, frac_melhor = nome, frac
        if frac_melhor >= 0.5:
            return melhor
        if self.regiao_cama and _sobrepoe_regiao(
                caixa, largura, altura,
                self.regiao_cama) >= 0.5:
            return "cama"
        return ""

    def _novo_subtrator(self, cv2, escuro):
        return cv2.createBackgroundSubtractorMOG2(
            history=60,
            varThreshold=16 if escuro else 32,
            detectShadows=False)

    def pessoa_no_quadro(self, cv2, quadro_bgr):
        if quadro_bgr is None:
            return False
        try:
            cinza = cv2.cvtColor(quadro_bgr,
                                 cv2.COLOR_BGR2GRAY)
            brilho = brilho_medio(cinza)
            escuro = bool(brilho is not None
                          and brilho < BRILHO_LUZ_FRACA)
            if self._subtrator is None:
                self._subtrator = self._novo_subtrator(
                    cv2, escuro)
                self._escuro = escuro
            elif not self._injetado and \
                    self._escuro is not None and \
                    escuro != self._escuro and \
                    self._leituras > self.AQUECIMENTO:
                # Luz acendeu/apagou: fundo aprendido no
                # outro regime vira blob falso em tudo.
                # Reaprende (Haar segura a presenca).
                self._subtrator = self._novo_subtrator(
                    cv2, escuro)
                self._escuro = escuro
                self._leituras = 0
                self._estatico = 0
                self._ultima_caixa = None
            altura_q, largura_q = cinza.shape[:2]
            escala = 320.0 / largura_q if largura_q > 320 \
                else 1.0
            pequeno = cinza
            if escala != 1.0:
                pequeno = cv2.resize(
                    cinza, (int(largura_q * escala),
                            int(altura_q * escala)))
            # Realce so pra analise: no escuro o MOG2
            # cru nao ve o corpo deitado/coberto.
            pequeno = realcar_luz_baixa(
                cv2, pequeno, brilho)
            pequeno = cv2.GaussianBlur(pequeno, (5, 5), 0)
            teto = (self.ESTATICO_DEITADO_MAX
                    if self.ultimo_deitado or escuro
                    else self.ESTATICO_MAX)
            # Blob parado repetido: fundo aprende mais
            # rapido pra absorver o objeto (v7.4.3);
            # deitado confirmado aprende bem devagar
            # pra nao absorver quem dorme (v7.5.7).
            if self._estatico >= teto:
                taxa = 0.05
            elif self.ultimo_deitado:
                taxa = 0.001
            else:
                taxa = 0.005
            mascara = self._subtrator.apply(
                pequeno, learningRate=taxa)
            self._leituras += 1
            if self._leituras <= self.AQUECIMENTO:
                return False
            mascara = cv2.morphologyEx(
                mascara, cv2.MORPH_OPEN,
                cv2.getStructuringElement(
                    cv2.MORPH_ELLIPSE, (5, 5)))
            contornos = cv2.findContours(
                mascara, cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE)
            contornos = contornos[0] if isinstance(
                contornos, tuple) else contornos
            alt_p, larg_p = pequeno.shape[:2]
            maior = None
            micro_cama = None
            for contorno in contornos or []:
                area = cv2.contourArea(contorno)
                caixa = cv2.boundingRect(contorno)
                if blob_e_pessoa(
                        caixa, area, larg_p, alt_p,
                        escuro=escuro,
                        regiao_cama=self.regiao_cama,
                        regioes=self.regioes) \
                        and (maior is None
                             or area > maior[0]):
                    maior = (area, caixa)
                # v7.5.8 micro-movimento na cama
                # ensinada (respiracao, virar de lado):
                # blob pequeno ali, repetido, e pessoa
                # dormindo — nao some como fundo.
                elif self.regiao_cama and \
                        _sobrepoe_regiao(
                            caixa, larg_p, alt_p,
                            self.regiao_cama) >= 0.5 \
                        and area >= 0.004 * larg_p * alt_p \
                        and caixa[2] >= 0.08 * larg_p \
                        and (micro_cama is None
                             or area > micro_cama[0]):
                    micro_cama = (area, caixa)
            if maior is None and micro_cama is not None:
                self._micro_cama_seguidas += 1
                if self._micro_cama_seguidas >= 2:
                    _area_m, caixa_m = micro_cama
                    self.ultima_area = "cama"
                    self.ultimo_deitado = True
                    if escala != 1.0:
                        self.ultima_caixa_quadro = tuple(
                            int(round(v / escala))
                            for v in caixa_m)
                    else:
                        self.ultima_caixa_quadro = tuple(
                            int(v) for v in caixa_m)
                    return True
                return False
            self._micro_cama_seguidas = 0
            if maior is None:
                self._ultima_caixa = None
                self._ultima_area = 0.0
                self._estatico = 0
                self.ultima_caixa_quadro = None
                self.ultimo_deitado = False
                self.ultima_area = ""
                return False
            area, caixa = maior
            self.ultima_area = self._area_do_blob(
                caixa, larg_p, alt_p)
            # Micro-movimento (respiracao, virar de
            # lado): caixa/area/centro mexendo zera a
            # conta de parado.
            mexeu = True
            if self._ultima_caixa is not None:
                cx = caixa[0] + caixa[2] / 2.0
                cy = caixa[1] + caixa[3] / 2.0
                ux = (self._ultima_caixa[0]
                      + self._ultima_caixa[2] / 2.0)
                uy = (self._ultima_caixa[1]
                      + self._ultima_caixa[3] / 2.0)
                mexeu = bool(
                    _iou(caixa, self._ultima_caixa) <= 0.9
                    or abs(cx - ux) > 3
                    or abs(cy - uy) > 3
                    or (self._ultima_area
                        and abs(area - self._ultima_area)
                        > 0.05 * self._ultima_area))
            if mexeu:
                self._estatico = 0
            else:
                self._estatico += 1
            self._ultima_caixa = caixa
            self._ultima_area = float(area)
            self.ultimo_deitado = caixa_deitada(caixa)
            if escala != 1.0:
                self.ultima_caixa_quadro = tuple(
                    int(round(v / escala))
                    for v in caixa)
            else:
                self.ultima_caixa_quadro = tuple(
                    int(v) for v in caixa)
            teto = (self.ESTATICO_DEITADO_MAX
                    if self.ultimo_deitado or escuro
                    else self.ESTATICO_MAX)
            # Parado igual por muito tempo = objeto/
            # sombra fixa, nao pessoa (v7.4.3) — teto
            # bem maior deitado/dormindo (v7.5.7).
            return self._estatico < teto
        except Exception:
            return False


def recorte_cinza(cv2, quadro_bgr, caixa):
    """Recorte do rosto em cinza 200x200 (amostra/LBPH) ou None."""
    try:
        x, y, w, h = [int(v) for v in caixa]
        altura, largura = quadro_bgr.shape[:2]
        x = max(0, min(x, largura - 1))
        y = max(0, min(y, altura - 1))
        w = max(1, min(w, largura - x))
        h = max(1, min(h, altura - y))
        recorte = quadro_bgr[y:y + h, x:x + w]
        cinza = cv2.cvtColor(recorte, cv2.COLOR_BGR2GRAY)
        cinza = cv2.equalizeHist(cinza)
        return cv2.resize(cinza, (TAMANHO_AMOSTRA, TAMANHO_AMOSTRA))
    except Exception:
        return None


# ------------------------------------------------------------------
# Cadastro / treino LBPH (todas as pessoas, um rotulo por pessoa)
# ------------------------------------------------------------------
def salvar_amostras(cv2, amostras, base=None, nome=None):
    """Grava as amostras da pessoa `nome` (padrao: Carlos).

    Substitui so as amostras DESSA pessoa; as outras ficam.
    Retreina o LBPH com todo mundo. Devolve (ok, mensagem).
    """
    nome = limpar_nome(nome) or NOME_CADASTRO_ANTIGO
    slug = slug_nome(nome)
    _migrar_cadastro_antigo(base)
    subpasta = os.path.join(pasta_cadastro(base), slug)
    try:
        os.makedirs(subpasta, exist_ok=True)
        for antiga in _amostras_em(subpasta):
            try:
                os.remove(antiga)
            except Exception:
                pass
        for i, amostra in enumerate(amostras):
            cv2.imwrite(os.path.join(
                subpasta, "amostra_%02d.png" % (i + 1)), amostra)
        with open(os.path.join(subpasta, ARQUIVO_NOME), "w",
                  encoding="utf-8") as f:
            f.write(nome + "\n")
    except Exception as exc:
        return False, "Não consegui salvar o cadastro: %s" % exc
    if tem_contrib(cv2):
        ok, erro = treinar_lbph(cv2, base=base)
        if not ok:
            return True, ("%s: rosto cadastrado (%d amostras), "
                          "mas o reconhecimento não treinou: %s"
                          % (nome, len(amostras), erro))
        return True, ("%s: rosto cadastrado e reconhecimento "
                      "treinado (%d amostras, só neste PC)."
                      % (nome, len(amostras)))
    return True, ("%s: rosto cadastrado (%d amostras, só neste "
                  "PC). Sem o opencv-contrib ainda não reconheço "
                  "pelo nome — só detecto a presença. %s"
                  % (nome, len(amostras), DICA_CONTRIB))


def _proximo_numero_amostra(subpasta):
    maior = 0
    for caminho in _amostras_em(subpasta):
        m = re.search(r"amostra_(\d+)", os.path.basename(caminho))
        if m:
            maior = max(maior, int(m.group(1)))
    return maior + 1


def adicionar_amostras(cv2, amostras, base=None, nome=None):
    """SOMA amostras a pessoa (v6.7.8): cadastrar de novo com
    o mesmo nome acumula, nunca substitui. Teto por pessoa pra
    nao encher o disco; retreina com todo mundo. (ok, msg)."""
    nome = limpar_nome(nome) or NOME_CADASTRO_ANTIGO
    slug = slug_nome(nome)
    _migrar_cadastro_antigo(base)
    subpasta = os.path.join(pasta_cadastro(base), slug)
    amostras = [a for a in (amostras or []) if a is not None]
    if not amostras:
        return False, "Nenhuma amostra de rosto pra guardar."
    try:
        os.makedirs(subpasta, exist_ok=True)
        existentes = len(_amostras_em(subpasta))
        espaco = max(0, MAX_AMOSTRAS_POR_PESSOA - existentes)
        amostras = amostras[:espaco]
        if not amostras:
            return True, ("%s já tem %d amostras guardadas "
                          "(teto) — não somei mais nenhuma."
                          % (nome, existentes))
        numero = _proximo_numero_amostra(subpasta)
        gravadas = 0
        for amostra in amostras:
            caminho = os.path.join(
                subpasta, "amostra_%02d.png" % numero)
            numero += 1
            if cv2.imwrite(caminho, amostra):
                gravadas += 1
        with open(os.path.join(subpasta, ARQUIVO_NOME), "w",
                  encoding="utf-8") as f:
            f.write(nome + "\n")
    except Exception as exc:
        return False, "Não consegui salvar o cadastro: %s" % exc
    total = existentes + gravadas
    if tem_contrib(cv2):
        ok, erro = treinar_lbph(cv2, base=base)
        if not ok:
            return True, ("%s: somei %d amostra(s) (total %d), "
                          "mas o reconhecimento não treinou: %s"
                          % (nome, gravadas, total, erro))
        return True, ("%s cadastrado e reconhecimento treinado "
                      "(+%d amostra(s), total %d, só neste PC)."
                      % (nome, gravadas, total))
    return True, ("%s: somei %d amostra(s) (total %d, só neste "
                  "PC). Sem o opencv-contrib ainda não reconheço "
                  "pelo nome. %s" % (nome, gravadas, total,
                                     DICA_CONTRIB))


def variacoes_amostra(cv2, recorte):
    """Variacoes leves de um recorte 200x200: brilho, contraste,
    escala, rotacao pequena e espelho. Compensa foto unica sem
    inventar rosto: tudo derivado da mesma foto."""
    if recorte is None:
        return []
    variacoes = [recorte]
    try:
        import numpy
        for alfa, beta in ((1.15, 12), (0.88, -10), (1.0, 22),
                           (1.0, -22)):
            variacoes.append(cv2.convertScaleAbs(
                recorte, alpha=alfa, beta=beta))
        variacoes.append(cv2.flip(recorte, 1))
        altura, largura = recorte.shape[:2]
        for angulo in (-6, 6):
            matriz = cv2.getRotationMatrix2D(
                (largura / 2.0, altura / 2.0), angulo, 1.0)
            variacoes.append(cv2.warpAffine(
                recorte, matriz, (largura, altura),
                borderMode=cv2.BORDER_REPLICATE))
        for escala in (0.92, 1.08):
            novo = max(10, int(largura * escala))
            redimensionado = cv2.resize(recorte, (novo, novo))
            if escala < 1.0:
                margem = (largura - novo) // 2
                tela = numpy.full((altura, largura), 127,
                                  dtype=recorte.dtype)
                tela[margem:margem + novo,
                     margem:margem + novo] = redimensionado
                variacoes.append(tela)
            else:
                inicio = (novo - largura) // 2
                variacoes.append(redimensionado[
                    inicio:inicio + altura,
                    inicio:inicio + largura])
        # v7.36.26: gamma claro/escuro + desfoque leve
        # (camera da casa x webcam, luz mudando).
        try:
            import numpy as _np2
            for gamma in (0.75, 1.35):
                lut = _np2.array(
                    [min(255, int((i / 255.0) ** gamma * 255))
                     for i in range(256)],
                    dtype=_np2.uint8)
                variacoes.append(cv2.LUT(recorte, lut))
            variacoes.append(cv2.GaussianBlur(
                recorte, (3, 3), 0))
        except Exception:
            pass
        # Nitidez leve.
        kernel = numpy.array([[0, -1, 0], [-1, 5, -1],
                              [0, -1, 0]], dtype=numpy.float32)
        variacoes.append(cv2.filter2D(recorte, -1, kernel))
    except Exception:
        pass
    return [v for v in variacoes if v is not None]


def amostras_de_foto(cv2, caminho_foto):
    """(amostras, erro): detecta o maior rosto da foto e gera
    as variacoes. Foto sem rosto = erro claro, sem quebrar."""
    if not caminho_foto or not os.path.isfile(caminho_foto):
        return [], "não achei a foto %s" % caminho_foto
    try:
        imagem = cv2.imread(caminho_foto)
    except Exception:
        imagem = None
    if imagem is None:
        return [], ("não consegui abrir %s como imagem"
                    % os.path.basename(str(caminho_foto)))
    caixas = detectar_rostos(cv2, imagem)
    if not caixas:
        # Foto ja e um recorte de rosto? Tenta a imagem inteira
        # como amostra se ela for mais ou menos quadrada.
        try:
            altura, largura = imagem.shape[:2]
            if 0.7 <= largura / float(altura) <= 1.4 \
                    and min(largura, altura) >= 80:
                recorte = recorte_cinza(
                    cv2, imagem, (0, 0, largura, altura))
                if recorte is not None:
                    return variacoes_amostra(cv2, recorte), ""
        except Exception:
            pass
        return [], ("não detectei rosto em %s — tenta uma foto "
                    "de frente, com o rosto maior e bem "
                    "iluminado" % os.path.basename(
                        str(caminho_foto)))
    recorte = recorte_cinza(cv2, imagem, caixas[0])
    if recorte is None:
        return [], "achei o rosto, mas não consegui recortar"
    return variacoes_amostra(cv2, recorte), ""


def cadastrar_por_fotos(caminhos, nome, base=None, cv2=None):
    """Cadastra (ou soma) a pessoa a partir de foto(s) do PC.

    Devolve (ok, mensagem). Tudo local: a foto original fica
    onde esta; so recortes em cinza viram amostras.
    """
    nome = limpar_nome(nome)
    if not nome:
        return False, ("Primeiro me diz o nome da pessoa, "
                       "Carlos — é assim que eu reconheço ela "
                       "depois.")
    if isinstance(caminhos, (str, os.PathLike)):
        caminhos = [caminhos]
    caminhos = [str(c) for c in (caminhos or []) if c]
    if not caminhos:
        return False, "Nenhuma foto escolhida."
    if cv2 is None:
        try:
            cv2 = importar_cv2()
        except Exception:
            return False, DICA_OPENCV
    amostras, erros, usadas = [], [], 0
    for caminho in caminhos:
        novas, erro = amostras_de_foto(cv2, caminho)
        if novas:
            amostras.extend(novas)
            usadas += 1
        elif erro:
            erros.append(erro)
    if not amostras:
        return False, ("Não cadastrei %s, Senhor: %s. Nenhuma "
                       "foto foi alterada." % (
                           nome, "; ".join(erros) or
                           "nenhum rosto detectável"))
    ok, mensagem = adicionar_amostras(cv2, amostras, base=base,
                                      nome=nome)
    if ok:
        mensagem = ("Cadastrei %s pela foto (%d foto(s) "
                    "usada(s)). %s" % (nome, usadas, mensagem))
        if erros:
            mensagem += " Não usei: %s." % "; ".join(erros)
    return ok, mensagem


# ------------------------------------------------ ultimo desconhecido --
def registrar_ultimo_desconhecido(arquivo, melhorada="",
                                  quantidade=1, quando=None,
                                  base=None):
    """Guarda qual foi a ultima foto de desconhecido do vigia,
    pra o Carlos poder dizer 'esse é meu pai' no chat."""
    from datetime import datetime
    dados = {
        "arquivo": str(arquivo or ""),
        "melhorada": str(melhorada or ""),
        "quantidade": int(quantidade or 1),
        "quando": quando or datetime.now().isoformat(
            timespec="seconds"),
    }
    try:
        pasta = pasta_cadastro(base)
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(
                pasta, ARQUIVO_ULTIMO_DESCONHECIDO), "w",
                encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return dados


def ultimo_desconhecido(base=None):
    try:
        with open(os.path.join(
                pasta_cadastro(base),
                ARQUIVO_ULTIMO_DESCONHECIDO),
                encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    if not isinstance(dados, dict):
        return None
    arquivo = dados.get("arquivo") or ""
    if not arquivo or not os.path.isfile(arquivo):
        return None
    return dados


def treinar_lbph(cv2, base=None):
    """Treina o LBPH com as amostras de TODAS as pessoas.

    Grava modelo_lbph.yml + rotulos.json (rotulo -> nome/slug).
    Sem pessoa nenhuma, apaga modelo/rotulos velhos. (ok, erro).
    """
    pessoas = listar_pessoas(base)
    pasta = pasta_cadastro(base)
    if not pessoas:
        for arquivo in (ARQUIVO_MODELO, ARQUIVO_ROTULOS):
            try:
                os.remove(os.path.join(pasta, arquivo))
            except Exception:
                pass
        return False, "nenhuma pessoa cadastrada."
    if not tem_contrib(cv2):
        return False, "opencv-contrib não instalado."
    try:
        import numpy
        imagens, rotulos, mapa = [], [], {}
        for indice, pessoa in enumerate(pessoas):
            rotulo = indice + 1
            mapa[str(rotulo)] = {"nome": pessoa["nome"],
                                 "slug": pessoa["slug"]}
            for caminho in _amostras_em(pessoa["pasta"]):
                img = cv2.imread(caminho, cv2.IMREAD_GRAYSCALE)
                if img is None:
                    continue
                if img.shape != (TAMANHO_AMOSTRA, TAMANHO_AMOSTRA):
                    img = cv2.resize(
                        img, (TAMANHO_AMOSTRA, TAMANHO_AMOSTRA))
                imagens.append(img)
                rotulos.append(rotulo)
        if len(imagens) < 3:
            return False, "amostras de menos pra treinar."
        reconhecedor = cv2.face.LBPHFaceRecognizer_create()
        reconhecedor.train(imagens, numpy.array(rotulos))
        os.makedirs(pasta, exist_ok=True)
        reconhecedor.write(os.path.join(pasta, ARQUIVO_MODELO))
        with open(os.path.join(pasta, ARQUIVO_ROTULOS), "w",
                  encoding="utf-8") as f:
            json.dump(mapa, f, ensure_ascii=False, indent=2)
        _rotulos_cache["mtime"] = None   # forca reler
        return True, ""
    except Exception as exc:
        return False, str(exc)


def migrar_variacoes_cadastro_antigo(cv2, base=None):
    """v7.36.37: cadastro antigo (20 amostras, sem as
    variacoes novas) ganha variacoes derivadas das
    proprias amostras ate 40/pessoa, uma vez (marcador),
    e retreina. Limiar NAO afrouxa: desconhecido segue
    sem nome. Devolve {nome: total} ou {}."""
    pasta = pasta_cadastro(base)
    marcador = os.path.join(pasta, "variacoes_v73637.txt")
    if os.path.isfile(marcador):
        return {}
    pessoas = listar_pessoas(base)
    if not pessoas:
        return {}
    resultado = {}
    try:
        for pessoa in pessoas:
            existentes = _amostras_em(pessoa["pasta"])
            if len(existentes) >= TOTAL_AMOSTRAS:
                resultado[pessoa["nome"]] = len(existentes)
                continue
            numero = _proximo_numero_amostra(pessoa["pasta"])
            total = len(existentes)
            for caminho in existentes:
                if total >= TOTAL_AMOSTRAS:
                    break
                img = cv2.imread(caminho, cv2.IMREAD_GRAYSCALE)
                if img is None:
                    continue
                if img.shape != (TAMANHO_AMOSTRA, TAMANHO_AMOSTRA):
                    img = cv2.resize(img, (TAMANHO_AMOSTRA,
                                           TAMANHO_AMOSTRA))
                # variacoes[0] e a original; usa as novas
                for var in variacoes_amostra(cv2, img)[1:]:
                    if total >= TOTAL_AMOSTRAS:
                        break
                    destino = os.path.join(
                        pessoa["pasta"],
                        "amostra_%02d.png" % numero)
                    numero += 1
                    if cv2.imwrite(destino, var):
                        total += 1
            resultado[pessoa["nome"]] = total
        os.makedirs(pasta, exist_ok=True)
        with open(marcador, "w", encoding="utf-8") as f:
            f.write("variacoes derivadas ate %d/pessoa\n"
                    % TOTAL_AMOSTRAS)
        if tem_contrib(cv2):
            treinar_lbph(cv2, base=base)
    except Exception:
        return resultado
    return resultado


def carregar_reconhecedor(cv2, base=None):
    """Reconhecedor LBPH treinado ou None (sem contrib/modelo)."""
    if not tem_contrib(cv2):
        return None
    _migrar_cadastro_antigo(base)
    try:
        migrar_variacoes_cadastro_antigo(cv2, base=base)
    except Exception:
        pass
    caminho = os.path.join(pasta_cadastro(base), ARQUIVO_MODELO)
    if not os.path.isfile(caminho):
        # Cadastro existe mas o modelo e do formato antigo (sem
        # rotulos) ou nunca treinou: treina agora com todo mundo.
        if listar_pessoas(base):
            ok, _erro = treinar_lbph(cv2, base=base)
            if not ok:
                return None
        else:
            return None
    elif not os.path.isfile(os.path.join(pasta_cadastro(base),
                                         ARQUIVO_ROTULOS)):
        # Modelo antigo (so "meu rosto", rotulo unico sem nome):
        # retreina pra ganhar nome, sem apagar amostra nenhuma.
        if listar_pessoas(base):
            ok, _erro = treinar_lbph(cv2, base=base)
            if not ok:
                return None
    try:
        reconhecedor = cv2.face.LBPHFaceRecognizer_create()
        reconhecedor.read(caminho)
        return reconhecedor
    except Exception:
        return None


_rotulos_cache = {"caminho": None, "mtime": None, "mapa": {}}


def carregar_rotulos(base=None):
    """{rotulo_int: {'nome':..., 'slug':...}} do rotulos.json."""
    caminho = os.path.join(pasta_cadastro(base), ARQUIVO_ROTULOS)
    try:
        mtime = os.path.getmtime(caminho)
    except Exception:
        return {}
    if _rotulos_cache["caminho"] == caminho \
            and _rotulos_cache["mtime"] == mtime:
        return dict(_rotulos_cache["mapa"])
    mapa = {}
    try:
        with open(caminho, encoding="utf-8") as f:
            bruto = json.load(f)
        for chave, valor in (bruto or {}).items():
            if isinstance(valor, dict) and valor.get("nome"):
                mapa[int(chave)] = {
                    "nome": limpar_nome(valor["nome"]),
                    "slug": str(valor.get("slug") or "")}
    except Exception:
        mapa = {}
    _rotulos_cache.update({"caminho": caminho, "mtime": mtime,
                           "mapa": mapa})
    return dict(mapa)


# ---- qualidade minima do rosto (v7.6.3) ----
# Nome so com rosto de verdade: caixa grande o
# bastante, luz minima NA CARA, contraste e nitidez
# do recorte CRU (antes do equalizeHist, que no
# escuro amplifica ruido e faz distancia LBPH
# mentirosa). Qualidade ruim nao apaga a pessoa:
# vira pessoa sem nome, presenca continua.
QUALIDADE_TAMANHO_MIN = 60       # px, menor lado
QUALIDADE_BRILHO_ROSTO_MIN = 15.0
QUALIDADE_CONTRASTE_MIN = 10.0   # desvio-padrao
QUALIDADE_NITIDEZ_MIN = 1.2      # gradiente medio


def qualidade_rosto(quadro, caixa):
    """{boa, motivo, tamanho, brilho_rosto, contraste,
    nitidez} do recorte cru. Sem numpy/quadro: boa
    None (desconhecida — limiar/confirmacao mandam,
    nao invento qualidade). Leve: recorte pequeno,
    so numpy que ja vem com o OpenCV."""
    resultado = {"boa": None, "motivo": "sem_quadro",
                 "tamanho": 0, "brilho_rosto": None,
                 "contraste": None, "nitidez": None}
    if quadro is None or not caixa:
        return resultado
    try:
        import numpy as _np
        x, y, w, h = [int(v) for v in caixa]
        altura, largura = quadro.shape[:2]
        x = max(0, min(x, largura - 1))
        y = max(0, min(y, altura - 1))
        w = max(1, min(w, largura - x))
        h = max(1, min(h, altura - y))
        resultado["tamanho"] = int(min(w, h))
        if min(w, h) < QUALIDADE_TAMANHO_MIN:
            resultado.update(boa=False,
                             motivo="rosto_pequeno")
            return resultado
        if not 0.6 <= w / float(h) <= 1.6:
            resultado.update(boa=False,
                             motivo="caixa_estranha")
            return resultado
        recorte = quadro[y:y + h, x:x + w]
        if recorte.ndim == 3:
            cinza = recorte.mean(axis=2)
        else:
            cinza = recorte.astype(float)
        brilho = float(cinza.mean())
        contraste = float(cinza.std())
        # Nitidez com blur 2x2 antes do gradiente:
        # ruido de camera no escuro nao finge nitidez.
        alt2, larg2 = (cinza.shape[0] // 2 * 2,
                       cinza.shape[1] // 2 * 2)
        pequeno = cinza[:alt2, :larg2].reshape(
            alt2 // 2, 2, larg2 // 2, 2).mean(axis=(1, 3))
        grad_x = _np.abs(_np.diff(pequeno, axis=1)).mean() \
            if pequeno.shape[1] > 1 else 0.0
        grad_y = _np.abs(_np.diff(pequeno, axis=0)).mean() \
            if pequeno.shape[0] > 1 else 0.0
        nitidez = float(grad_x + grad_y)
        resultado.update(brilho_rosto=brilho,
                         contraste=contraste,
                         nitidez=nitidez)
        if brilho < QUALIDADE_BRILHO_ROSTO_MIN:
            resultado.update(boa=False,
                             motivo="rosto_escuro")
        elif contraste < QUALIDADE_CONTRASTE_MIN:
            resultado.update(boa=False,
                             motivo="sem_contraste")
        elif nitidez < QUALIDADE_NITIDEZ_MIN:
            resultado.update(boa=False,
                             motivo="borrado")
        else:
            resultado.update(boa=True, motivo="ok")
        return resultado
    except Exception:
        return resultado


class ConfirmadorNome(object):
    """v7.6.3: nome so apos leituras DISTINTAS e
    consistentes do mesmo nome na mesma caixa (4
    leituras, >=1 s entre contadas, buraco maximo
    20 s). Antes disso a pessoa existe SEM nome
    ("confirmando"). Leitura fraca/sem nome na mesma
    caixa zera a contagem daquele nome — flicker
    Yasmin-fraca/Yasmin-forte nao acumula. Confirmado
    segura enquanto as leituras seguem (buraco >20 s
    pede confirmar de novo: saiu e voltou)."""

    LEITURAS_CONFIRMA = 4
    INTERVALO_MIN_S = 1.0
    BURACO_MAX_S = 20.0

    def __init__(self):
        self._trilhas = []   # {nome, caixa, conta, ultima}

    def _achar(self, nome, caixa):
        chave = _nome_chave(nome)
        for trilha in self._trilhas:
            if _nome_chave(trilha["nome"]) != chave:
                continue
            if caixa and trilha["caixa"] and \
                    _iou(caixa, trilha["caixa"]) < 0.2:
                # Mesmo nome longe: outra pessoa/erro.
                cx = caixa[0] + caixa[2] / 2.0
                cy = caixa[1] + caixa[3] / 2.0
                ux = trilha["caixa"][0] \
                    + trilha["caixa"][2] / 2.0
                uy = trilha["caixa"][1] \
                    + trilha["caixa"][3] / 2.0
                if abs(cx - ux) > caixa[2] or \
                        abs(cy - uy) > caixa[3]:
                    continue
            return trilha
        return None

    def observar(self, nome, caixa, agora):
        """True se o nome esta confirmado NESTA leitura
        (conta esta leitura). nome vazio = leitura sem
        nome: zera trilhas daquela caixa."""
        agora = float(agora)
        self._trilhas = [
            t for t in self._trilhas
            if agora - t["ultima"] <= self.BURACO_MAX_S]
        if not nome:
            if caixa:
                self._trilhas = [
                    t for t in self._trilhas
                    if not t["caixa"]
                    or _iou(caixa, t["caixa"]) < 0.2]
            return False
        trilha = self._achar(nome, caixa)
        if trilha is None:
            trilha = {"nome": nome,
                      "caixa": tuple(caixa) if caixa
                      else None,
                      "conta": 0, "ultima": 0.0}
            self._trilhas.append(trilha)
        if agora - trilha["ultima"] \
                >= self.INTERVALO_MIN_S:
            trilha["conta"] += 1
            trilha["ultima"] = agora
            if caixa:
                trilha["caixa"] = tuple(caixa)
        return trilha["conta"] >= self.LEITURAS_CONFIRMA

    def confirmado(self, nome, caixa, agora):
        """Ja confirmado e fresco, sem contar leitura
        nova (releitura da foto nao avanca nem perde)."""
        agora = float(agora)
        trilha = self._achar(nome, caixa)
        return bool(trilha
                    and trilha["conta"]
                    >= self.LEITURAS_CONFIRMA
                    and agora - trilha["ultima"]
                    <= self.BURACO_MAX_S)

    def esquecer(self):
        self._trilhas = []


_confirmador_nome = ConfirmadorNome()


def confirmador_nome():
    return _confirmador_nome


def reconhecer(cv2, reconhecedor, recorte):
    """(reconhecido, confianca). Sem reconhecedor: (None, None).

    Compatibilidade com o formato antigo (so sim/nao). Pra nome,
    use reconhecer_pessoa().
    """
    if reconhecedor is None or recorte is None:
        return None, None
    try:
        _rotulo, confianca = reconhecedor.predict(recorte)
        return bool(confianca <= LIMIAR_LBPH), float(confianca)
    except Exception:
        return None, None


def reconhecer_pessoa_detalhe(cv2, reconhecedor, recorte,
                              base=None, rotulos=None,
                              brilho=None,
                              qualidade_boa=None):
    """{nome, candidato, confianca, reconhecido} de UMA
    leitura. nome so sai com certeza alta (limiar do
    nome com penalidade de luz + qualidade, v7.6.3);
    candidato = quem o LBPH achou mais perto, mesmo
    barrado (uso interno: zerar confirmacao, nunca
    exibir). reconhecido None = sem reconhecedor."""
    vazio = {"nome": None, "candidato": "",
             "confianca": None, "reconhecido": None}
    if reconhecedor is None or recorte is None:
        return vazio
    try:
        rotulo, confianca = reconhecedor.predict(recorte)
        confianca = float(confianca)
    except Exception:
        return vazio
    mapa = rotulos if rotulos is not None \
        else carregar_rotulos(base)
    pessoa = (mapa or {}).get(int(rotulo)) or {}
    nome = limpar_nome(pessoa.get("nome")
                       if isinstance(pessoa, dict)
                       else pessoa)
    if not nome:
        # Modelo velho sem mapa de nomes: nao sabe quem.
        # So "reconhecido sem nome" com certeza alta;
        # fraco e desconhecido. Nunca inventa nome.
        forte = confianca <= limiar_para(
            NOME_DONO_ROSTO, brilho=brilho) \
            and qualidade_boa is not False
        return {"nome": None, "candidato": "",
                "confianca": confianca,
                "reconhecido": bool(forte)}
    if nome_barrado(nome, confianca, brilho=brilho,
                    qualidade_boa=qualidade_boa):
        # Leitura fraca/ambigua/escura de QUALQUER nome
        # (Carlos, Yasmin, outro) = pessoa SEM NOME.
        return {"nome": None, "candidato": nome,
                "confianca": confianca,
                "reconhecido": False}
    return {"nome": nome, "candidato": nome,
            "confianca": confianca, "reconhecido": True}


def reconhecer_pessoa(cv2, reconhecedor, recorte, base=None,
                      rotulos=None, brilho=None,
                      qualidade_boa=None):
    """(nome|None, confianca|None, estado). estado True
    = reconhecida com certeza alta; False = rosto sem
    nome; None = sem reconhecedor/recorte."""
    detalhe = reconhecer_pessoa_detalhe(
        cv2, reconhecedor, recorte, base=base,
        rotulos=rotulos, brilho=brilho,
        qualidade_boa=qualidade_boa)
    return (detalhe["nome"], detalhe["confianca"],
            detalhe["reconhecido"])


def reconhecer_todos(cv2, reconhecedor, quadro,
                     caixas=None, rotulos=None,
                     brilho=None, avancar=True,
                     agora=None, confirmador=None):
    """Multi-rosto: CADA rosto com seu nome (certeza
    alta) ou sem nome. v7.6.3: qualidade minima do
    recorte cru + limiar com penalidade de luz +
    confirmacao em quadros distintos (ConfirmadorNome)
    antes do nome sair — vale pra olhos, previa e
    vigia, que passam todos por aqui. avancar=False
    (releitura da foto) nao conta leitura nova: so
    mantem nome ja confirmado e fresco. Devolve
    [{nome, reconhecido, confianca, rosto, caixa,
      qualidade_boa, brilho_rosto, confirmando}]."""
    if caixas is None:
        caixas = detectar_rostos(cv2, quadro)
    if brilho is None:
        brilho = brilho_medio(quadro)
    agora = time.time() if agora is None else float(agora)
    confirmador = confirmador or _confirmador_nome
    pessoas = []
    for caixa in _sem_caixas_duplicadas(caixas)[:6]:
        caixa = tuple(int(v) for v in caixa)
        qualidade = qualidade_rosto(quadro, caixa)
        # Luz que manda no limiar e a da CARA quando
        # medida; senao a do quadro.
        brilho_nome = qualidade.get("brilho_rosto")
        if brilho_nome is None:
            brilho_nome = brilho
        recorte = recorte_cinza(cv2, quadro, caixa)
        detalhe = reconhecer_pessoa_detalhe(
            cv2, reconhecedor, recorte, rotulos=rotulos,
            brilho=brilho_nome,
            qualidade_boa=qualidade.get("boa"))
        nome = detalhe["nome"] or ""
        confirmado = False
        if nome:
            if avancar:
                confirmado = confirmador.observar(
                    nome, caixa, agora)
            else:
                confirmado = confirmador.confirmado(
                    nome, caixa, agora)
        elif avancar:
            # Leitura fraca/sem nome nesta caixa zera a
            # contagem: flicker nao acumula certeza.
            confirmador.observar("", caixa, agora)
        if nome and confirmado and avancar:
            # v7.36.26: aumenta as fotos sozinho SO de
            # leitura confirmada com certeza alta e
            # qualidade boa, 1x/6h por pessoa, teto
            # vale. Desconhecido/fraco nunca aprende.
            try:
                aprender_amostra_confirmada(
                    cv2, recorte, nome,
                    detalhe["confianca"],
                    qualidade.get("boa"),
                    brilho=brilho_nome, agora=agora)
            except Exception:
                pass
        pessoas.append({
            "nome": nome if confirmado else "",
            "reconhecido": bool(nome and confirmado),
            "confirmando": bool(nome and not confirmado),
            "confianca": detalhe["confianca"],
            "rosto": True,
            "caixa": caixa,
            "qualidade_boa": qualidade.get("boa"),
            "qualidade_motivo": qualidade.get("motivo"),
            "brilho_rosto": qualidade.get(
                "brilho_rosto"),
            "brilho": brilho,
        })
    return pessoas


# ---- v7.36.26: aumentar fotos com qualidade ----
_APRENDIZADO_ARQUIVO = "aprendizado.json"
APRENDER_INTERVALO_S = 6 * 3600.0
APRENDER_MARGEM = 12.0  # distancia bem abaixo do limiar


def aprender_amostra_confirmada(cv2, recorte, nome,
                                confianca,
                                qualidade_boa,
                                brilho=None, base=None,
                                agora=None):
    """Guarda 1 amostra real (+espelho) SO se: nome
    confirmado por quem chama, qualidade boa de
    verdade, distancia <= limiar-12 (certeza alta,
    nunca perto da fronteira), 6h desde a ultima
    dessa pessoa, abaixo do teto. Retreina em
    thread. {aprendida, motivo, total}."""
    agora = time.time() if agora is None else float(agora)
    nome = limpar_nome(nome)
    if not nome or recorte is None:
        return {"aprendida": False, "motivo": "sem_nome"}
    if qualidade_boa is not True:
        return {"aprendida": False, "motivo": "qualidade"}
    try:
        conf = float(confianca)
    except Exception:
        return {"aprendida": False, "motivo": "sem_distancia"}
    if conf > limiar_para(nome, brilho=brilho) \
            - APRENDER_MARGEM:
        return {"aprendida": False, "motivo": "perto_do_limiar"}
    pasta = pasta_cadastro(base)
    caminho = os.path.join(pasta, _APRENDIZADO_ARQUIVO)
    estado = {}
    try:
        with open(caminho, encoding="utf-8") as f:
            estado = json.load(f) or {}
    except Exception:
        estado = {}
    chave = _nome_chave(nome)
    if chave in estado and agora \
            - float(estado.get(chave) or 0) \
            < APRENDER_INTERVALO_S:
        return {"aprendida": False, "motivo": "intervalo"}
    total_antes = len(amostras_salvas(base=base, nome=nome))
    if total_antes >= MAX_AMOSTRAS_POR_PESSOA:
        return {"aprendida": False, "motivo": "teto",
                "total": total_antes}
    amostras = [recorte]
    try:
        amostras.append(cv2.flip(recorte, 1))
    except Exception:
        pass
    def _gravar():
        try:
            adicionar_amostras(cv2, amostras,
                               base=base, nome=nome)
        except Exception:
            pass
    try:
        import threading
        threading.Thread(target=_gravar, daemon=True,
                         name="duka-aprender-rosto").start()
    except Exception:
        _gravar()
    estado[chave] = agora
    try:
        os.makedirs(pasta, exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f)
    except Exception:
        pass
    return {"aprendida": True, "motivo": "ok",
            "total": total_antes + len(amostras)}


def texto_amostras(base=None):
    """Contagem honesta por pessoa (comando local)."""
    pessoas = listar_pessoas(base)
    if not pessoas:
        return ("Nenhum rosto cadastrado ainda, Senhor.")
    partes = []
    for p in pessoas:
        partes.append("%s: %d amostras" % (
            p["nome"],
            len(amostras_salvas(base=base, nome=p["nome"]))))
    return ("Fotos guardadas pra reconhecimento, "
            "Senhor — " + "; ".join(partes) +
            ". Cadastro novo captura %d; leitura "
            "confirmada com certeza alta soma amostra "
            "nova no maximo 1x a cada 6h por pessoa, "
            "teto %d. Desconhecido nunca vira "
            "amostra." % (TOTAL_AMOSTRAS,
                          MAX_AMOSTRAS_POR_PESSOA))


_NOMES_FEMININOS = {"yasmin", "leila", "lorena",
                    "riana", "maria"}


def nome_com_artigo(nome):
    """'a Leila' / 'o Sandro' / 'Yasmin' sem chutar
    genero quando nao e obvio."""
    nome = limpar_nome(nome)
    if not nome:
        return nome
    primeiro = _nome_chave(nome).split()[0]
    if primeiro in _NOMES_FEMININOS or \
            primeiro.endswith("a"):
        return "a " + nome
    if primeiro.endswith("o"):
        return "o " + nome
    return nome


def validar_amostra_identificacao(rostos, nome,
                                  brilho=None):
    """(ok, motivo): amostra da identificacao dita por
    ele so com exatamente UM rosto visivel e bom.
    Multi-rosto, corpo sem rosto, camera cedida
    (parcial), escuro, rosto pequeno ou rosto lido
    como OUTRA pessoa = nao guarda (nunca envenena o
    cadastro de um nome com a cara de outro)."""
    alvo = _nome_chave(nome)
    if brilho is not None:
        try:
            if float(brilho) < 12:
                return False, "escuro"
        except Exception:
            pass
    rostos_visiveis = []
    for lido in rostos or []:
        if not isinstance(lido, dict):
            continue
        if lido.get("parcial"):
            return False, "parcial"
        if lido.get("rosto") and lido.get("caixa"):
            rostos_visiveis.append(lido)
        elif lido.get("corpo") or lido.get("pessoa"):
            return False, "corpo_sem_rosto"
    if not rostos_visiveis:
        return False, "sem_rosto"
    if len(rostos_visiveis) > 1:
        return False, "multiplos_rostos"
    lido = rostos_visiveis[0]
    if lido.get("reconhecido") and lido.get("nome") \
            and _nome_chave(lido["nome"]) != alvo:
        return False, "outra_pessoa"
    try:
        _x, _y, w, h = [int(v) for v in lido["caixa"]]
    except Exception:
        return False, "sem_rosto"
    if w < 50 or h < 50:
        return False, "rosto_pequeno"
    return True, "ok"


def aprender_amostra_identificacao(cv2, quadro, rostos,
                                   nome="Carlos",
                                   base=None):
    """Guarda UMA amostra real do quadro atual no nome
    dito por ele e retreina (adicionar_amostras soma,
    nunca substitui; teto por pessoa vale). Devolve
    {aprendida, amostras, motivo}. Quem chama roda em
    thread: retreino nao trava a resposta curta."""
    nome = limpar_nome(nome) or NOME_CADASTRO_ANTIGO
    ok, motivo = validar_amostra_identificacao(
        rostos, nome)
    if not ok:
        return {"aprendida": False, "amostras": 0,
                "motivo": motivo}
    caixa = [r["caixa"] for r in rostos
             if isinstance(r, dict)
             and r.get("rosto") and r.get("caixa")][0]
    recorte = recorte_cinza(cv2, quadro, caixa)
    if recorte is None:
        return {"aprendida": False, "amostras": 0,
                "motivo": "falhou"}
    antes = len(amostras_salvas(base=base, nome=nome))
    gravou, _msg = adicionar_amostras(
        cv2, [recorte], base=base, nome=nome)
    depois = len(amostras_salvas(base=base, nome=nome))
    if not gravou or depois <= antes:
        return {"aprendida": False, "amostras": 0,
                "motivo": "falhou"}
    return {"aprendida": True,
            "amostras": depois - antes,
            "total": depois, "motivo": "ok"}


def apagar_pessoa(nome, base=None, cv2=None):
    """Apaga SO o cadastro dessa pessoa e retreina o resto.

    (ok, mensagem). As outras pessoas nao sao tocadas.
    """
    pessoa = pessoa_por_nome(nome, base)
    if pessoa is None:
        return True, "Não achei cadastro de %s pra apagar." % (
            limpar_nome(nome) or "essa pessoa")
    apagados = 0
    try:
        for arquivo in _amostras_em(pessoa["pasta"]):
            try:
                os.remove(arquivo)
                apagados += 1
            except Exception:
                pass
        caminho_nome = os.path.join(pessoa["pasta"], ARQUIVO_NOME)
        if os.path.isfile(caminho_nome):
            os.remove(caminho_nome)
        try:
            os.rmdir(pessoa["pasta"])   # so se ficou vazia
        except Exception:
            pass
    except Exception as exc:
        return False, "Não consegui apagar o cadastro: %s" % exc
    # Retreina sem ela (ou apaga o modelo, se nao sobrou ninguem).
    if cv2 is None:
        try:
            cv2 = importar_cv2()
        except Exception:
            cv2 = None
    if cv2 is not None and tem_contrib(cv2):
        treinar_lbph(cv2, base=base)
    elif not listar_pessoas(base):
        for arquivo in (ARQUIVO_MODELO, ARQUIVO_ROTULOS):
            try:
                os.remove(os.path.join(pasta_cadastro(base),
                                       arquivo))
            except Exception:
                pass
    return True, ("Cadastro de %s apagado (%d amostra(s)). "
                  "Os outros cadastros ficaram."
                  % (pessoa["nome"], apagados))


def apagar_cadastro(base=None, nome=None):
    """Compatibilidade: com nome apaga so essa pessoa; sem nome,
    apaga todos os cadastros (amostras, modelo e rotulos).
    So mexe dentro de rosto_cadastro/. (ok, mensagem).
    """
    if nome:
        return apagar_pessoa(nome, base=base)
    _migrar_cadastro_antigo(base)
    pasta = pasta_cadastro(base)
    apagados = 0
    for pessoa in listar_pessoas(base):
        for arquivo in _amostras_em(pessoa["pasta"]):
            try:
                os.remove(arquivo)
                apagados += 1
            except Exception:
                pass
        caminho_nome = os.path.join(pessoa["pasta"], ARQUIVO_NOME)
        try:
            if os.path.isfile(caminho_nome):
                os.remove(caminho_nome)
            os.rmdir(pessoa["pasta"])
        except Exception:
            pass
    for arquivo in (ARQUIVO_MODELO, ARQUIVO_ROTULOS):
        try:
            os.remove(os.path.join(pasta, arquivo))
            apagados += 1
        except Exception:
            pass
    if apagados:
        return True, ("Cadastros de rosto apagados (%d "
                      "arquivo(s))." % apagados)
    return True, "Não havia cadastro de rosto pra apagar."
