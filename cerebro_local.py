# cerebro_local.py — Ultron v7.2.6 (base v7.2.5)
# v7.2.6 (decisao do Carlos + ideia do OpenJarvis de
# Stanford, com credito e sem copiar codigo/instalar o
# projeto): cerebro local RECOMENDADO qwen3.5:4b
# (~3,4 GB via Ollama) pro PC de 8 GB dele, com leve de
# reserva; o automatico troca sozinho conforme RAM livre
# e pressa (escolher_automatico), o modelo so acorda
# quando chamado (keep_alive curto, nada morando na RAM)
# e a instalacao e um passo guiado com tamanho avisado
# antes do sim. Local primeiro: a IA vai ate o dado
# local; nuvem so recebe resumo autorizado (cerebro.py).
# Cerebro local pequeno quantizado, do jeito do Carlos
# (espirito Stanford/OpenJarvis: estrutura local pra
# aprender mais, nao modelo unico nem copia de projeto).
#
# O que este modulo faz, sem Qt e sem baixar nada sozinho:
# - catalogo fechado de modelos leves quantizados (Ollama)
#   com tamanho APROXIMADO avisado ANTES de baixar;
# - instalacao guiada: plano em portugues + exigencia do
#   sim explicito dele (confirmado=True) pra baixar;
# - remocao facil pelo app (ollama rm), tambem com sim;
# - medicao honesta de velocidade: tokens/s real quando o
#   Ollama devolve eval_count/eval_duration; sem esses
#   numeros, so o tempo de resposta medido — nunca inventa
#   tokens/s. Medicao registrada no Diario (so o que
#   aconteceu, sem prompt nem segredo);
# - se o modelo escolhido ficar pesado/lento na medicao
#   real, reduz pro leve automaticamente e avisa (texto
#   pra Conversa + Diario), sem travar a interface (quem
#   chama roda em thread);
# - Ollama ausente/parado: diz honestamente e oferece o
#   instalador existente (catalogo fechado do
#   instalador.py, senha so na janela do sistema).
#
# Estado local: cerebro_local_estado.json (modelo
# escolhido, ultima medicao). Nunca vem do zip.
import json
import os
import re
import shutil
import subprocess
import time
import urllib.request
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "cerebro_local_estado.json"

# Catalogo fechado: modelo Ollama quantizado -> rotulo,
# tamanho aproximado do download (MB, ordem de grandeza
# do registro do Ollama; o aviso diz "aproximado") e pra
# quem serve no PC do Carlos (AMD A10, 8 GB).
# O leve e o padrao; o maior so se couber (RAM livre
# conferida antes de oferecer como recomendado).
MODELO_RECOMENDADO = "qwen3.5:4b"
MODELO_LEVE = "qwen2.5:0.5b"
MODELO_MAIOR = "qwen2.5:1.5b"
CATALOGO_MODELOS = {
    MODELO_RECOMENDADO: {
        "rotulo": "Qwen 3.5 4b (recomendado, quantizado)",
        "tamanho_mb": 3400,
        "ram_mb": 4600,
        "peso": 4.0,
        "para": "ser o cérebro local de verdade: "
                "português bom, organizar o aprendizado "
                "e responder o privado/offline aqui "
                "dentro (no AMD A10 ele pensa devagar — "
                "é pra tarefa de fundo e pergunta "
                "privada, não pra conversa rápida)",
    },
    "llama3.2:3b": {
        "rotulo": "Llama 3.2 3b (meio-termo, quantizado)",
        "tamanho_mb": 2000,
        "ram_mb": 2900,
        "peso": 2.6,
        "para": "responder local um pouco mais rápido "
                "que o recomendado, com português um "
                "degrau abaixo",
    },
    MODELO_LEVE: {
        "rotulo": "Qwen 2.5 0.5b (leve, quantizado)",
        "tamanho_mb": 400,
        "ram_mb": 700,
        "peso": 0.8,
        "para": "reserva leve: responder o simples e o "
                "privado aqui "
                "dentro, organizar o caderno e revisar "
                "o estudo offline",
    },
    MODELO_MAIOR: {
        "rotulo": "Qwen 2.5 1.5b (um pouco maior, "
                  "quantizado)",
        "tamanho_mb": 1000,
        "ram_mb": 1600,
        "peso": 1.4,
        "para": "responder um pouco melhor aqui dentro, "
                "se o PC aguentar sem engasgar",
    },
    "llama3.2:1b": {
        "rotulo": "Llama 3.2 1b (leve, quantizado)",
        "tamanho_mb": 1300,
        "ram_mb": 1500,
        "peso": 1.2,
        "para": "alternativa leve, se o Qwen nao agradar",
    },
}

# Abaixo disso, na medicao real, o modelo e pesado pro PC:
# reduz pro leve sozinho (e avisa). 3 tokens/s num teste
# curto ja e conversa arrastada no A10.
LIMITE_TOKENS_S = 3.0
# Teste curto demorando mais que isso tambem e lento,
# mesmo sem tokens/s do Ollama.
LIMITE_TESTE_S = 45.0

_RE_MODELO = re.compile(r"^[a-z0-9][a-z0-9._-]{0,40}"
                        r"(:[a-z0-9._-]{1,20})?$")


def _caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_CEREBRO_LOCAL_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQUIVO_ESTADO))


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("modelo_escolhido",
                             MODELO_RECOMENDADO)
            dados.setdefault("ultima_medicao", None)
            dados.setdefault("reduzido_por_lentidao", False)
            return dados
    except Exception:
        pass
    return {"modelo_escolhido": MODELO_RECOMENDADO,
            "ultima_medicao": None,
            "reduzido_por_lentidao": False}


def _salvar_estado(estado, pasta_dados=None):
    try:
        caminho = _caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


def modelo_valido(modelo):
    """So modelo do catalogo fechado (ou nome simples no
    mesmo formato, pra remover um que ele ja tenha). Nada
    de comando encadeado: sem espaco, sem ;, sem barra."""
    modelo = str(modelo or "").strip()
    return bool(_RE_MODELO.match(modelo))


def tamanho_texto(modelo):
    info = CATALOGO_MODELOS.get(modelo) or {}
    mb = info.get("tamanho_mb")
    if not mb:
        return "tamanho que eu não sei de cor"
    if mb >= 1000:
        return "cerca de %.1f GB" % (mb / 1000.0)
    return "cerca de %d MB" % mb


def ram_livre_mb(leitor=None):
    """RAM livre real (/proc/meminfo MemAvailable).
    None se nao der pra ler — nao inventa numero."""
    try:
        if leitor is not None:
            texto = leitor()
        else:
            with open("/proc/meminfo", encoding="utf-8") as f:
                texto = f.read()
        m = re.search(r"MemAvailable:\s+(\d+)\s+kB", texto)
        if m:
            return int(m.group(1)) // 1024
    except Exception:
        pass
    return None


def cabe(modelo, ram_mb=None):
    """O modelo cabe na RAM livre real, com folga pro
    resto do PC respirar? None = nao consegui ler."""
    if ram_mb is None:
        ram_mb = ram_livre_mb()
    if ram_mb is None:
        return None
    info = CATALOGO_MODELOS.get(modelo) or {}
    precisa = info.get("ram_mb") or 1500
    return ram_mb >= precisa + 1200


def peso_modelo(modelo):
    """Peso no PC pro rendimento por watt (aprendizado)."""
    return float((CATALOGO_MODELOS.get(modelo) or {})
                 .get("peso") or 3.0)


def escolher_automatico(instalados=None, ram_mb=None,
                        pressa=False, estado=None):
    """Qual modelo local usar AGORA, sem o Carlos
    escolher: recomendado se instalado e couber; com
    pressa ou RAM apertada, o leve de reserva; no meio,
    o meio-termo instalado. Nada instalado: devolve o
    recomendado como alvo da instalacao em um passo.
    Devolve {modelo, disponivel, motivo}."""
    instalados = list(instalados or [])
    disponiveis = [m for m in CATALOGO_MODELOS
                   if modelo_instalado(m, instalados)]
    if not disponiveis:
        return {"modelo": MODELO_RECOMENDADO,
                "disponivel": False,
                "motivo": "nenhum modelo local baixado "
                          "ainda; o recomendado é o %s"
                          % MODELO_RECOMENDADO}
    if ram_mb is None:
        ram_mb = ram_livre_mb()
    leve = MODELO_LEVE if MODELO_LEVE in disponiveis \
        else min(disponiveis,
                 key=lambda m: CATALOGO_MODELOS[m]["ram_mb"])
    if pressa:
        return {"modelo": leve, "disponivel": True,
                "motivo": "pressa: fui pro leve de reserva "
                          "(%s), que acorda rápido" % leve}
    if ram_mb is not None and ram_mb < 2600:
        return {"modelo": leve, "disponivel": True,
                "motivo": "memória livre apertada agora "
                          "(%d MB): leve de reserva (%s) "
                          "pra não engasgar o PC"
                          % (ram_mb, leve)}
    if MODELO_RECOMENDADO in disponiveis and (
            ram_mb is None or cabe(MODELO_RECOMENDADO,
                                   ram_mb)):
        return {"modelo": MODELO_RECOMENDADO,
                "disponivel": True,
                "motivo": "recomendado (%s) instalado e "
                          "cabendo na memória"
                          % MODELO_RECOMENDADO}
    # Meio-termo: o maior instalado que cabe (sem o
    # recomendado apertado).
    candidatos = [m for m in disponiveis
                  if m != MODELO_RECOMENDADO]
    if candidatos:
        escolha = max(
            candidatos,
            key=lambda m: CATALOGO_MODELOS[m]["ram_mb"])
        return {"modelo": escolha, "disponivel": True,
                "motivo": "o recomendado não tá baixado ou "
                          "não cabe agora; uso o %s "
                          "instalado" % escolha}
    return {"modelo": MODELO_RECOMENDADO,
            "disponivel": True,
            "motivo": "só o recomendado tá instalado; "
                      "uso ele mesmo com a memória "
                      "apertada, sem travar a tela"}


# v7.9.8: conversa usa o modelo LEVE ja instalado
# (descobrir antes, nunca baixar sem o sim dele).
# Ordem do mais leve pro mais pesado no A10/8GB.
ORDEM_LEVES = (MODELO_LEVE, "llama3.2:1b",
               MODELO_MAIOR, "llama3.2:3b",
               MODELO_RECOMENDADO)


def modelos_leves_instalados(instalados=None):
    """Leves do catalogo que ja estao baixados, do
    mais leve pro mais pesado. So descoberta."""
    instalados = list(instalados or [])
    return [m for m in ORDEM_LEVES
            if modelo_instalado(m, instalados)]


def escolher_leve_instalado(instalados=None,
                            configurado="", estado=None):
    """Modelo pra conversa: o leve ja instalado.
    Configurado leve e instalado fica; configurado
    pesado (qwen3.5:4b) com leve instalado cede pro
    leve (o pesado segue pra tarefa de fundo);
    configurado nao instalado com leve instalado
    usa o leve; so pesado instalado usa ele; nada
    instalado devolve o configurado sem baixar
    nada. Devolve (modelo, motivo)."""
    leves = modelos_leves_instalados(instalados)
    configurado = str(configurado or "").strip()
    # v7.29.2: escolha explicita do Senhor ("usa o
    # modelo local 1.5b") vale na conversa se o
    # modelo esta instalado; sem ela, conversa
    # continua no leve (v7.27.7).
    if estado is None:
        try:
            estado = carregar_estado()
        except Exception:
            estado = {}
    # v7.36.20: escolha explicita dele foi 1.5b, nao
    # o pesado 4b — pesado configurado com leve
    # instalado cede pro leve (4b vazio em 5,9s 23/12).
    if (estado or {}).get("escolha_explicita") and \
            configurado in ORDEM_LEVES[:-1] and \
            modelo_instalado(configurado, instalados):
        return (configurado,
                "escolha explicita do Senhor (%s)"
                % configurado)
    if not leves:
        return (configurado or MODELO_RECOMENDADO,
                "nenhum modelo leve instalado "
                "descoberto; nao baixo nada sem sim")
    # v7.27.7 (treino 21/12): llama3.2:3b estava na
    # lista de leves e o configurado nunca cedia —
    # conversa demorava 8s+ ate pra "ok" no A10 e
    # todo cerebro entrava em descanso. Conversa
    # fica nos dois mais leves; 1.5b/3b/recomendado
    # seguem pra tarefa de fundo/dificil.
    if configurado in (MODELO_LEVE,
                       "llama3.2:1b") and \
            configurado in leves:
        return (configurado,
                "configurado leve ja instalado (%s)"
                % configurado)
    leve = leves[0]
    if leve == configurado:
        return (leve, "leve instalado (%s)" % leve)
    return (leve,
            "conversa no leve ja instalado (%s); "
            "%s fica pra tarefa de fundo"
            % (leve, configurado or "pesado"))


def maior_cabe(ram_mb=None):
    """O modelo um pouco maior cabe? RAM livre real com
    folga (o resto do PC continua respirando). Sem
    leitura, nao recomenda: diz que nao sabe."""
    if ram_mb is None:
        ram_mb = ram_livre_mb()
    if ram_mb is None:
        return None
    precisa = CATALOGO_MODELOS[MODELO_MAIOR]["ram_mb"]
    return ram_mb >= precisa + 1500


def detectar_ollama(which=None, listador=None):
    """Estado honesto do Ollama: {binario, rodando,
    modelos}. listador injetavel pro teste (devolve
    (rodando, [modelos], motivo) como cerebro.py)."""
    which = which or shutil.which
    binario = which("ollama")
    rodando, modelos = False, []
    try:
        if listador is not None:
            rodando, modelos, _motivo = listador()
        else:
            import cerebro
            rodando, modelos, _motivo = \
                cerebro.listar_modelos_ollama()
    except Exception:
        rodando, modelos = False, []
    return {"binario": binario or "",
            "instalado": bool(binario) or bool(rodando),
            "rodando": bool(rodando),
            "modelos": list(modelos or [])}


def modelo_instalado(modelo, instalados):
    modelo = str(modelo or "").strip()
    instalados = [str(m).strip() for m in (instalados or [])]
    if modelo in instalados:
        return True
    return ":" not in modelo and \
        (modelo + ":latest") in instalados


def plano_instalacao(modelo=MODELO_RECOMENDADO, deteccao=None,
                     ram_mb=None):
    """Texto do plano ANTES de baixar: o que e, tamanho
    aproximado, o que falta (Ollama/modelo) e o pedido do
    sim. Nada baixa aqui."""
    modelo = modelo if modelo in CATALOGO_MODELOS \
        else MODELO_RECOMENDADO
    info = CATALOGO_MODELOS[modelo]
    deteccao = deteccao if deteccao is not None \
        else detectar_ollama()
    linhas = [
        "Cérebro local, Senhor: o %s mora aqui no seu PC "
        "pelo Ollama — responde o simples e o privado sem "
        "internet e organiza meu caderno de aprendizado."
        % info["rotulo"],
        "Download de %s (aproximado), uma vez só. Serve "
        "pra %s." % (tamanho_texto(modelo), info["para"]),
    ]
    if modelo == MODELO_RECOMENDADO:
        linhas.append(
            "É o recomendado pro seu PC de 8 GB: ele só "
            "acorda quando eu chamo e dorme logo depois "
            "(não mora na memória o dia todo). Com "
            "pressa ou memória apertada eu troco sozinho "
            "pro leve de reserva (%s) — você não precisa "
            "escolher modelo." % MODELO_LEVE)
    if modelo in (MODELO_MAIOR, MODELO_RECOMENDADO):
        coube = cabe(modelo, ram_mb)
        if coube is True:
            linhas.append(
                "Conferi a memória livre agora e ele cabe "
                "com folga.")
        elif coube is False:
            linhas.append(
                "Sendo honesto: a memória livre agora tá "
                "apertada pra ele — o leve (%s) é o seguro "
                "pro seu PC." % MODELO_LEVE)
        else:
            linhas.append(
                "Não consegui ler a memória livre agora, "
                "então não juro que ele cabe folgado — o "
                "leve (%s) é o seguro." % MODELO_LEVE)
    if not deteccao.get("instalado"):
        linhas.append(
            "O Ollama ainda não tá instalado aqui. Posso "
            "tentar pelo meu instalador (catálogo fechado; "
            "na hora da senha abre a janela do sistema — "
            "senha nunca no chat). Se o apt do Mint não "
            "tiver o Ollama, eu confesso e o caminho é o "
            "site oficial ollama.com, com você junto.")
        linhas.append(
            "Quer que eu instale o Ollama e depois baixe "
            "o modelo? Diz 'sim, instala o cérebro local' "
            "— sem o seu sim eu não baixo nada.")
    elif not deteccao.get("rodando"):
        linhas.append(
            "O Ollama tá instalado, mas parado agora. "
            "Liga ele (ou reinicia o PC) e me diz 'sim, "
            "baixa o cérebro local' que eu baixo o modelo "
            "— sem o seu sim eu não baixo nada.")
    elif modelo_instalado(modelo, deteccao.get("modelos")):
        linhas.append(
            "Boa notícia: esse modelo já tá baixado aqui. "
            "Posso medir a velocidade dele de verdade e "
            "registrar no Diário — é só apertar Medir "
            "velocidade.")
    else:
        linhas.append(
            "O Ollama tá rodando e falta só o modelo. "
            "Diz 'sim, baixa o cérebro local' (ou aperta "
            "Instalar em um passo (meu sim)) que eu baixo — sem o seu "
            "sim eu não baixo nada.")
    return "\n".join(linhas)


def _rodar(argv, timeout=1800):
    """argv sem shell, sempre. (codigo, stdout, stderr)."""
    try:
        proc = subprocess.run(list(argv), capture_output=True,
                              text=True, timeout=timeout,
                              shell=False)
        return proc.returncode, proc.stdout or "", \
            proc.stderr or ""
    except subprocess.TimeoutExpired:
        return None, "", "tempo esgotado"
    except Exception as exc:
        return None, "", str(exc)


def _registrar_diario(acao, titulo, motivo="", resultado="",
                      detalhes="", registrador=None):
    """Diario so com o que aconteceu. registrador
    injetavel pro teste; padrao = motor do Modo Vivo
    (mesmo caminho do cerebro.py). Nunca prompt/segredo."""
    try:
        if registrador is not None:
            registrador(acao, titulo, motivo=motivo,
                        resultado=resultado,
                        detalhes=detalhes, origem="cerebro_local")
            return True
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        motor = servico.motor if servico is not None \
            else _mv.MotorModoVivo()
        motor.registrar(acao, titulo, motivo=motivo,
                        resultado=resultado,
                        detalhes=detalhes,
                        origem="cerebro_local")
        return True
    except Exception:
        return False


def baixar_modelo(modelo=MODELO_RECOMENDADO, confirmado=False,
                  runner=None, which=None, deteccao=None,
                  pasta_dados=None, registrador=None,
                  escolher=True):
    """Baixa o modelo pelo Ollama (ollama pull), SO com o
    sim dele (confirmado=True) e so modelo do catalogo.
    Confere depois se entrou de verdade. Devolve dict
    {ok, estado, mensagem}. Rodar em thread."""
    modelo = str(modelo or "").strip()
    resultado = {"ok": False, "modelo": modelo,
                 "estado": "falhou", "mensagem": ""}
    if modelo not in CATALOGO_MODELOS:
        resultado["estado"] = "recusado"
        resultado["mensagem"] = (
            "Esse modelo eu não baixo, Senhor: só trabalho "
            "com o meu catálogo fechado de modelos leves "
            "(%s). Nada foi baixado."
            % ", ".join(sorted(CATALOGO_MODELOS)))
        return resultado
    if not confirmado:
        resultado["estado"] = "precisa_confirmar"
        resultado["mensagem"] = plano_instalacao(
            modelo, deteccao=deteccao)
        return resultado
    deteccao = deteccao if deteccao is not None \
        else detectar_ollama(which=which)
    if not deteccao.get("instalado"):
        resultado["estado"] = "sem_ollama"
        resultado["mensagem"] = (
            "Não baixei nada, Senhor: o Ollama não tá "
            "instalado aqui. Posso tentar instalar pelo "
            "meu instalador (catálogo fechado, senha só "
            "na janela do sistema) — diz 'instala o "
            "ollama'. Se o apt do Mint não tiver, eu "
            "confesso e a gente pega no site oficial "
            "ollama.com, com você junto.")
        return resultado
    if modelo_instalado(modelo, deteccao.get("modelos")):
        resultado["ok"] = True
        resultado["estado"] = "ja_instalado"
        resultado["mensagem"] = (
            "O %s já tá baixado aqui, Senhor — conferi e "
            "não baixei de novo." % modelo)
        if escolher:
            _escolher_modelo(modelo, pasta_dados)
        return resultado
    binario = deteccao.get("binario") or \
        (which or shutil.which)("ollama") or "ollama"
    runner = runner or _rodar
    codigo, _saida, erro = runner([binario, "pull", modelo])
    if codigo != 0:
        resultado["mensagem"] = (
            "Não consegui baixar o %s, Senhor — não juro "
            "sucesso. %sConfere a internet e tenta de "
            "novo; nada ficou pela metade no meu "
            "controle."
            % (modelo,
               ("O Ollama respondeu: %s. "
                % re.sub(r"\s+", " ", erro).strip()[:200])
               if str(erro or "").strip() else ""))
        _registrar_diario(
            "cerebro_local_baixar_falhou",
            "Tentei baixar o cérebro local %s e não deu"
            % modelo,
            motivo="download pedido pelo Carlos",
            resultado="não baixou; confessei na Conversa",
            registrador=registrador)
        return resultado
    # Confere de verdade: modelo aparece na lista?
    depois = detectar_ollama(which=which)
    if not modelo_instalado(modelo, depois.get("modelos")):
        resultado["mensagem"] = (
            "O download terminou sem erro, Senhor, mas "
            "conferi depois e o %s não aparece instalado "
            "— então não vou jurar que deu certo. Tenta "
            "de novo que eu confiro outra vez." % modelo)
        return resultado
    if escolher:
        _escolher_modelo(modelo, pasta_dados)
    resultado["ok"] = True
    resultado["estado"] = "baixado"
    resultado["mensagem"] = (
        "Pronto, Senhor: baixei o %s (%s) e conferi — "
        "tá aqui no PC de verdade. Agora ele responde o "
        "simples e o privado sem sair daqui. Quer que eu "
        "meça a velocidade dele? Aperta Medir velocidade "
        "em Configurações → Cérebro → Local."
        % (modelo, tamanho_texto(modelo)))
    _registrar_diario(
        "cerebro_local_baixado",
        "Baixei o cérebro local %s" % modelo,
        motivo="sim do Carlos; download de %s"
               % tamanho_texto(modelo),
        resultado="modelo conferido na lista do Ollama",
        registrador=registrador)
    return resultado


def _escolher_modelo(modelo, pasta_dados=None):
    estado = carregar_estado(pasta_dados)
    estado["modelo_escolhido"] = modelo
    if modelo != MODELO_LEVE:
        estado["reduzido_por_lentidao"] = False
    _salvar_estado(estado, pasta_dados)
    return estado


def remover_modelo(modelo, confirmado=False, runner=None,
                   which=None, deteccao=None,
                   pasta_dados=None, registrador=None):
    """Remove o modelo pelo Ollama (ollama rm), so com o
    sim dele. O modelo e download dele, nao arquivo do
    sistema; remover libera o espaco. Confere depois."""
    modelo = str(modelo or "").strip()
    resultado = {"ok": False, "modelo": modelo,
                 "estado": "falhou", "mensagem": ""}
    if not modelo_valido(modelo):
        resultado["estado"] = "recusado"
        resultado["mensagem"] = (
            "Esse nome eu não removo, Senhor: '%s' não é "
            "nome simples de modelo. Nada foi removido."
            % modelo[:60])
        return resultado
    if not confirmado:
        resultado["estado"] = "precisa_confirmar"
        resultado["mensagem"] = (
            "Remover o %s libera %s do disco, Senhor, e "
            "ele para de responder aqui dentro (dá pra "
            "baixar de novo depois, com o seu sim). "
            "Confirma? Diz 'sim, remove o cérebro local'."
            % (modelo, tamanho_texto(modelo)))
        return resultado
    deteccao = deteccao if deteccao is not None \
        else detectar_ollama(which=which)
    if not deteccao.get("instalado"):
        resultado["estado"] = "sem_ollama"
        resultado["mensagem"] = (
            "Não removi nada, Senhor: o Ollama não tá "
            "instalado aqui, então não tem modelo meu pra "
            "remover por esse caminho.")
        return resultado
    if deteccao.get("rodando") and not modelo_instalado(
            modelo, deteccao.get("modelos")):
        resultado["ok"] = True
        resultado["estado"] = "ja_ausente"
        resultado["mensagem"] = (
            "O %s já não tá aqui, Senhor — conferi na "
            "lista do Ollama e não mexi em nada." % modelo)
        return resultado
    binario = deteccao.get("binario") or \
        (which or shutil.which)("ollama") or "ollama"
    runner = runner or _rodar
    codigo, _saida, erro = runner([binario, "rm", modelo],
                                  timeout=300)
    if codigo != 0:
        resultado["mensagem"] = (
            "Não consegui remover o %s, Senhor — não juro "
            "que saiu. %s"
            % (modelo,
               ("O Ollama respondeu: %s."
                % re.sub(r"\s+", " ", erro).strip()[:200])
               if str(erro or "").strip() else ""))
        return resultado
    depois = detectar_ollama(which=which)
    if depois.get("rodando") and modelo_instalado(
            modelo, depois.get("modelos")):
        resultado["mensagem"] = (
            "O Ollama terminou sem erro, Senhor, mas "
            "conferi e o %s continua na lista — não vou "
            "jurar que removeu." % modelo)
        return resultado
    estado = carregar_estado(pasta_dados)
    if estado.get("modelo_escolhido") == modelo:
        estado["modelo_escolhido"] = MODELO_RECOMENDADO
        _salvar_estado(estado, pasta_dados)
    resultado["ok"] = True
    resultado["estado"] = "removido"
    resultado["mensagem"] = (
        "Removi o %s, Senhor, e conferi: saiu da lista "
        "do Ollama e o espaço voltou. Se quiser de "
        "volta um dia, baixo de novo com o seu sim."
        % modelo)
    _registrar_diario(
        "cerebro_local_removido",
        "Removi o cérebro local %s" % modelo,
        motivo="sim do Carlos",
        resultado="conferido fora da lista do Ollama",
        registrador=registrador)
    return resultado


# ---------------------------------------------------- medicao --
def gerar_local(prompt, modelo, url=None, timeout=90,
                num_predict=60, abridor=None):
    """Uma geracao curta no Ollama com os numeros reais
    dele. Devolve dict {texto, segundos, tokens,
    tokens_s} — tokens/tokens_s so quando o Ollama
    devolve eval_count/eval_duration; senao None (nao
    inventa). Levanta excecao em falha."""
    url = url or os.environ.get("ULTRON_OLLAMA_GERAR_URL") \
        or "http://localhost:11434/api/generate"
    corpo = json.dumps({
        "model": modelo, "prompt": prompt, "stream": False,
        # So acorda quando chamado: dorme 90 s depois da
        # resposta e devolve a RAM pro PC (v7.2.6).
        "keep_alive": "90s",
        "options": {"num_ctx": 1024,
                    "num_predict": int(num_predict),
                    "temperature": 0.2},
    }).encode("utf-8")
    req = urllib.request.Request(
        url, data=corpo,
        headers={"Content-Type": "application/json"},
        method="POST")
    abrir = abridor or urllib.request.urlopen
    inicio = time.time()
    with abrir(req, timeout=timeout) as resp:
        dados = json.loads(resp.read().decode("utf-8"))
    segundos = time.time() - inicio
    tokens = dados.get("eval_count")
    duracao_ns = dados.get("eval_duration")
    tokens_s = None
    if isinstance(tokens, (int, float)) and tokens > 0 \
            and isinstance(duracao_ns, (int, float)) \
            and duracao_ns > 0:
        tokens_s = float(tokens) / (float(duracao_ns) / 1e9)
    else:
        tokens = None
    return {"texto": (dados.get("response") or "").strip(),
            "segundos": segundos,
            "tokens": int(tokens) if tokens else None,
            "tokens_s": tokens_s}


def texto_medicao(medicao):
    if not medicao:
        return "Ainda não medi a velocidade do cérebro " \
               "local, Senhor."
    def _n(valor):
        return ("%.1f" % float(valor or 0)).replace(".", ",")
    if medicao.get("tokens_s"):
        return ("Medi de verdade, Senhor: o %s gerou %d "
                "tokens a %s tokens/s (resposta do "
                "teste em %s s), aqui no seu PC."
                % (medicao.get("modelo", ""),
                   medicao.get("tokens") or 0,
                   _n(medicao["tokens_s"]),
                   _n(medicao.get("segundos"))))
    return ("Medi de verdade, Senhor: o %s respondeu o "
            "teste em %s s aqui no seu PC. O Ollama não "
            "me passou a contagem de tokens, então não "
            "invento tokens/s."
            % (medicao.get("modelo", ""),
               _n(medicao.get("segundos"))))


def avaliar_lentidao(medicao, modelo_atual=None,
                     pasta_dados=None, registrador=None):
    """Medicao real lenta + modelo maior que o leve =
    reduz pro leve sozinho e avisa. Devolve dict
    {reduziu, aviso}. Modelo ja leve: nao reduz (nao tem
    pra onde), so avisa que ta lento se for o caso."""
    medicao = medicao or {}
    modelo = modelo_atual or medicao.get("modelo") \
        or MODELO_LEVE
    tokens_s = medicao.get("tokens_s")
    segundos = medicao.get("segundos") or 0
    lento = (tokens_s is not None
             and tokens_s < LIMITE_TOKENS_S) \
        or segundos > LIMITE_TESTE_S
    if not lento:
        return {"reduziu": False, "lento": False,
                "aviso": ""}
    if modelo == MODELO_LEVE:
        return {"reduziu": False, "lento": True,
                "aviso": (
                    "Sendo honesto, Senhor: até o modelo "
                    "leve tá lento aqui (%s). Não tem "
                    "modelo menor no meu catálogo — o "
                    "difícil continua indo pra nuvem "
                    "grátis e o local fica pro simples e "
                    "privado, sem travar a tela."
                    % (("%.1f tokens/s" % tokens_s)
                       if tokens_s else
                       ("%.0f s no teste" % segundos)))}
    # Ordem do Senhor 22/12: sem pegar leve e sem
    # trocar o modelo que ele escolheu sozinho.
    # Confessa a lentidao com numero e espera ordem.
    aviso = (
        "O %s mediu %s aqui, Senhor — lento, "
        "confesso com numero. Nao reduzi sozinho "
        "nem troquei teu modelo: normal/completo, "
        "turbo ate 80%% de RAM/CPU/GPU. Se quiser "
        "outro modelo, tu manda."
        % (modelo,
           ("%.1f tokens/s" % tokens_s) if tokens_s
           else ("%.0f s no teste curto" % segundos)))
    _registrar_diario(
        "cerebro_local_lento_confessado",
        "Cerebro local lento confessado, sem reduzir",
        motivo="medição real lenta do %s" % modelo,
        resultado="modelo mantido por ordem do Senhor",
        registrador=registrador)
    return {"reduziu": False, "lento": True,
            "aviso": aviso}


def medir_velocidade(modelo=None, gerador=None,
                     pasta_dados=None, registrador=None,
                     agora=None):
    """Mede, registra no estado + Diario e avalia
    lentidao (reduz se precisar). gerador injetavel pro
    teste: gerador(prompt, modelo) -> dict de
    gerar_local. Devolve {ok, medicao, texto, reducao}.
    Rodar em thread: nunca trava a interface."""
    estado = carregar_estado(pasta_dados)
    modelo = modelo or estado.get("modelo_escolhido") \
        or MODELO_LEVE
    try:
        if gerador is not None:
            bruto = gerador(
                "Responda em uma frase curta: o que é um "
                "backup?", modelo)
        else:
            bruto = gerar_local(
                "Responda em uma frase curta: o que é um "
                "backup?", modelo)
    except Exception:
        return {"ok": False, "medicao": None,
                "reducao": {"reduziu": False, "aviso": ""},
                "texto": (
                    "Não consegui medir, Senhor: meu "
                    "cérebro local não respondeu agora "
                    "(Ollama parado ou modelo não "
                    "baixado). Não invento número — "
                    "confere em Configurações → Cérebro "
                    "→ Local.")}
    agora = agora or datetime.now()
    medicao = {
        "modelo": modelo,
        "segundos": round(float(bruto.get("segundos")
                                or 0), 2),
        "tokens": bruto.get("tokens"),
        "tokens_s": (round(float(bruto["tokens_s"]), 2)
                     if bruto.get("tokens_s") else None),
        "quando": agora.isoformat(timespec="seconds"),
    }
    estado = carregar_estado(pasta_dados)
    estado["ultima_medicao"] = medicao
    _salvar_estado(estado, pasta_dados)
    _registrar_diario(
        "cerebro_local_medicao",
        "Medi a velocidade do cérebro local %s" % modelo,
        motivo="medição real pedida/ao instalar",
        resultado=texto_medicao(medicao)[:300],
        registrador=registrador)
    reducao = avaliar_lentidao(medicao, modelo,
                               pasta_dados=pasta_dados,
                               registrador=registrador)
    texto = texto_medicao(medicao)
    if reducao.get("aviso"):
        texto += "\n" + reducao["aviso"]
    return {"ok": True, "medicao": medicao,
            "reducao": reducao, "texto": texto}


def chamar_local_curto(prompt, modelo=None,
                       pasta_dados=None, timeout=60):
    """Texto curto pelo cerebro local (organizar caderno,
    revisar estudo, basico offline). None se nao der —
    quem chama segue sem ele, honestamente."""
    estado = carregar_estado(pasta_dados)
    modelo = modelo or estado.get("modelo_escolhido") \
        or MODELO_LEVE
    try:
        bruto = gerar_local(prompt, modelo, timeout=timeout,
                            num_predict=220)
        texto = (bruto.get("texto") or "").strip()
        return texto or None
    except Exception:
        return None


def status_texto(deteccao=None, pasta_dados=None):
    """Resumo honesto pra tela/chat, sem inventar."""
    deteccao = deteccao if deteccao is not None \
        else detectar_ollama()
    estado = carregar_estado(pasta_dados)
    escolhido = estado.get("modelo_escolhido") \
        or MODELO_RECOMENDADO
    if not deteccao.get("instalado"):
        base = ("Cérebro local: Ollama não instalado "
                "aqui ainda, Senhor. Posso tentar pelo "
                "instalador (catálogo fechado, senha só "
                "na janela do sistema) — diz 'instala o "
                "cérebro local' que eu mostro o plano "
                "com o tamanho antes de baixar qualquer "
                "coisa.")
    elif not deteccao.get("rodando"):
        base = ("Cérebro local: Ollama instalado, mas "
                "parado agora, Senhor. Liga ele que o "
                "modelo escolhido (%s) volta a responder "
                "aqui dentro." % escolhido)
    elif modelo_instalado(escolhido,
                          deteccao.get("modelos")):
        automatico = escolher_automatico(
            deteccao.get("modelos"))
        base = ("Cérebro local de pé, Senhor: %s "
                "baixado; no automático eu uso o %s "
                "(%s). Ele só acorda quando chamo e "
                "dorme depois."
                % (escolhido, automatico["modelo"],
                   automatico["motivo"]))
    else:
        base = ("Cérebro local: Ollama rodando, mas o "
                "modelo %s ainda não foi baixado (%s). "
                "Diz 'instala o cérebro local' que eu "
                "mostro o plano — nada baixa sem o seu "
                "sim." % (escolhido,
                          tamanho_texto(escolhido)))
    medicao = estado.get("ultima_medicao")
    if medicao:
        base += "\n" + texto_medicao(medicao)
    if estado.get("reduzido_por_lentidao"):
        base += ("\n(O modelo maior ficou pesado na "
                 "medição real e eu reduzi pro leve "
                 "sozinho — tá no Diário.)")
    return base
