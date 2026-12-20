# ferramentas_leves.py — Ultron v7.20.3
# Ordem do Senhor (18/12 08:12, os tres): ferramentas
# leves de voz/visao/automacao, catalogo seguro (ele
# escolhe, baixa da fonte oficial apt/GitHub ja existente
# no instalador.py, confere depois) e limpeza automatica
# que nao pesa o PC. Limpeza NUNCA desinstala pacote do
# sistema nem apaga arquivo do Senhor: so temporario/cache
# regeneravel DELE e app proprio sem uso vai pra
# quarentena reversivel de 30 dias. Estado fora do zip.
import json
import os
import re
import shutil
import time
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ESTADO = "ferramentas_leves_estado.json"
DIAS_SEM_USO = 60
DIAS_QUARENTENA = 30

# Catalogo fechado leve: pacote (instalador.CATALOGO) ->
# categoria e pra que. So entra o que ajuda de verdade no
# A10/GT730; pesado (OBS/Etcher) fica fora daqui.
CATALOGO = {
    "espeak-ng": ("voz", "voz reserva leve, sem internet"),
    "speech-dispatcher": ("voz", "ponte de voz do sistema"),
    "tesseract-ocr": ("visao", "ler texto de foto/print (OCR)"),
    "imagemagick": ("visao", "converter e ajustar imagem"),
    "scrot": ("visao", "capturar a tela quando pedir"),
    "ffmpeg": ("visao", "converter e cortar video/audio"),
    "xdotool": ("automacao", "janela em foco e ditado"),
    "wmctrl": ("automacao", "ler janelas abertas"),
    "playerctl": ("automacao", "controlar musica/video"),
    "brightnessctl": ("automacao", "brilho da tela"),
    "inotify-tools": ("automacao", "vigiar pasta sem gastar CPU"),
    "jq": ("automacao", "ler JSON sem cerebro"),
    "ripgrep": ("automacao", "buscar texto rapido nos arquivos dele"),
    "fd-find": ("automacao", "achar arquivo rapido"),
    "ncdu": ("automacao", "ver o que ocupa disco"),
    "htop": ("automacao", "ver processos e uso do PC"),
    "mpv": ("automacao", "tocar video e musica leve"),
    "curl": ("automacao", "baixar arquivo e testar endereco"),
    "unzip": ("automacao", "descompactar .zip"),
    "git": ("automacao", "baixar e versionar codigo"),
    "ollama": ("voz", "cerebro local pequeno, sem internet"),
}
CATEGORIAS = ("voz", "visao", "automacao")


def _norm(texto):
    bruto = unicodedata.normalize("NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)


def reconhecer(texto):
    """Comandos de ferramentas leves ou None. Negacao nao
    executa; conversa comum nao e roubada."""
    t = _norm(texto)
    if not t or len(t) > 90:
        return None
    if re.search(r"\b(nao|nunca|para de|deixa de)\b", t):
        return None
    if re.fullmatch(
            r"(catalogo (de )?ferramentas( leves)?|"
            r"quais ferramentas (voce|vc) (tem|usa|precisa)|"
            r"ferramentas leves|o que (voce|vc) pode instalar "
            r"(sozinho|pra (voce|vc))|programas? pra te ajudar)",
            t):
        return {"tipo": "ferramentas_catalogo"}
    m = re.fullmatch(
        r"instala (as )?ferramentas( leves)?( de "
        r"(voz|visao|automacao))?( que faltam| que voce "
        r"precisa| pra voce| pra vc)?( agora)?", t)
    if m:
        return {"tipo": "ferramentas_instalar",
                "categoria": m.group(4) or ""}
    if re.fullmatch(
            r"(limpa|limpar) (as )?(ferramentas|o que (voce|vc) "
            r"nao usa|seu cache|teu cache)( agora)?|"
            r"limpeza (automatica|das ferramentas|do ultron)|"
            r"tira o que (voce|vc) nao usa", t):
        return {"tipo": "ferramentas_limpeza"}
    if re.fullmatch(
            r"(como (ta|esta)|status) (das |de )?"
            r"ferramentas( leves)?", t):
        return {"tipo": "ferramentas_status"}
    return None


def _caminho_estado(pasta_dados=None):
    return os.path.join(pasta_dados or PASTA_ULTRON,
                        ARQUIVO_ESTADO)


def carregar_estado(pasta_dados=None):
    try:
        with open(_caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, dict):
            dados.setdefault("uso", {})
            dados.setdefault("quarentena", [])
            dados.setdefault("ultima_limpeza", "")
            return dados
    except Exception:
        pass
    return {"uso": {}, "quarentena": [],
            "ultima_limpeza": ""}


def _salvar_estado(estado, pasta_dados=None):
    caminho = _caminho_estado(pasta_dados)
    try:
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        os.replace(tmp, caminho)
        return True
    except Exception:
        return False


def registrar_uso(pacote, agora=None, pasta_dados=None):
    """Marca uso real: limpeza so mexe no que ficou
    parado de verdade, nunca no que ele usa."""
    if pacote not in CATALOGO:
        return False
    agora = agora or datetime.now()
    estado = carregar_estado(pasta_dados)
    estado["uso"][pacote] = agora.strftime("%Y-%m-%d %H:%M")
    return _salvar_estado(estado, pasta_dados)


def _instalador():
    import instalador
    return instalador


def inventario(categoria="", conferidor=None):
    """[(pacote, categoria, para, instalado)] so do
    catalogo leve, conferido de verdade."""
    inst = _instalador()
    conferidor = conferidor or (
        lambda p: inst.esta_instalado(p)[0])
    itens = []
    for pacote, (cat, para) in sorted(CATALOGO.items()):
        if categoria and cat != categoria:
            continue
        try:
            instalado = bool(conferidor(pacote))
        except Exception:
            instalado = False
        itens.append((pacote, cat, para, instalado))
    return itens


def texto_catalogo(categoria="", conferidor=None):
    itens = inventario(categoria, conferidor)
    linhas = ["Meu catálogo leve, Senhor — só fonte "
              "oficial (apt do Mint ou GitHub do projeto), "
              "confiro depois de instalar:"]
    for cat in CATEGORIAS:
        do_cat = [i for i in itens if i[1] == cat]
        if not do_cat:
            continue
        linhas.append("• %s: %s" % (
            {"voz": "Voz", "visao": "Visão",
             "automacao": "Automação"}[cat],
            ", ".join("%s%s" % (p, " ✓" if ok else "")
                      for p, _c, _para, ok in do_cat)))
    faltam = [p for p, _c, _para, ok in itens if not ok]
    linhas.append(
        "Faltam %d. Diz 'instala as ferramentas que "
        "faltam' que eu instalo uma a uma e confiro — "
        "senha só na janela do sistema ou na guardada."
        % len(faltam) if faltam else
        "Tá tudo instalado e conferido, Senhor.")
    return "\n".join(linhas)


def instalar_faltantes(categoria="", instalador_fn=None,
                       conferidor=None, progresso=None,
                       pasta_dados=None):
    """Instala so o que falta do catalogo leve, um a um,
    pelo instalador seguro de sempre. Fora do catalogo
    nunca entra aqui."""
    inst = _instalador()
    instalador_fn = instalador_fn or inst.instalar
    faltam = [p for p, _c, _para, ok in inventario(
        categoria, conferidor) if not ok]
    if not faltam:
        return {"ok": True, "instalados": [],
                "texto": ("Já tenho todas as ferramentas "
                          "leves%s, Senhor — conferi e "
                          "não mexi em nada."
                          % (" de %s" % categoria
                             if categoria else ""))}
    instalados, falhas = [], []
    for pacote in faltam:
        try:
            r = instalador_fn(pacote, progresso=progresso) \
                or {}
        except Exception:
            r = {"estado": "falhou"}
        if r.get("estado") in ("instalado", "ja_instalado"):
            instalados.append(pacote)
            registrar_uso(pacote, pasta_dados=pasta_dados)
        elif r.get("estado") == "cancelado":
            falhas.append("%s (senha cancelada, não "
                          "insisto)" % pacote)
            break
        else:
            falhas.append(pacote)
    partes = []
    if instalados:
        partes.append("Instalei e conferi: %s."
                      % ", ".join(instalados))
    if falhas:
        partes.append("Não entrou: %s — confesso, não "
                      "forcei." % ", ".join(falhas))
    return {"ok": not falhas, "instalados": instalados,
            "falhas": falhas,
            "texto": " ".join(partes) + " Senhor."}


def _tamanho(caminho):
    total = 0
    for raiz, _dirs, arquivos in os.walk(caminho):
        for nome in arquivos:
            try:
                total += os.path.getsize(
                    os.path.join(raiz, nome))
            except OSError:
                pass
    return total


def limpeza(pasta=None, pasta_dados=None, home=None,
            agora=None, dias_sem_uso=DIAS_SEM_USO):
    """Limpeza automatica segura: temporario/cache DELE
    velho some; app proprio (GitHub) sem uso ha 60+ dias
    vai pra quarentena reversivel de 30 dias. Pacote do
    sistema e arquivo do Senhor nunca sao tocados."""
    pasta = pasta or PASTA_ULTRON
    home = home or os.path.expanduser("~")
    agora = agora or datetime.now()
    agora_ts = agora.timestamp()
    estado = carregar_estado(pasta_dados)
    liberado = 0
    feitos = []
    # 1) Temporario meu velho (>1h) na minha pasta.
    try:
        for nome in os.listdir(pasta):
            if not nome.endswith(".tmp"):
                continue
            caminho = os.path.join(pasta, nome)
            try:
                if os.path.isfile(caminho) and not \
                        os.path.islink(caminho) and \
                        agora_ts - os.path.getmtime(
                            caminho) > 3600:
                    liberado += os.path.getsize(caminho)
                    os.remove(caminho)
                    feitos.append("temporário meu (%s)"
                                  % nome)
            except OSError:
                pass
    except OSError:
        pass
    # 2) Cache regeneravel meu velho (>7 dias), so pastas
    # conhecidas dentro da minha casa de dados.
    for rel in (os.path.join(".cache", "ultron"),):
        alvo = os.path.join(home, rel)
        try:
            if os.path.isdir(alvo) and not \
                    os.path.islink(alvo):
                for nome in os.listdir(alvo):
                    caminho = os.path.join(alvo, nome)
                    try:
                        if agora_ts - os.path.getmtime(
                                caminho) > 7 * 86400:
                            liberado += _tamanho(caminho) \
                                if os.path.isdir(caminho) \
                                else os.path.getsize(caminho)
                            if os.path.isdir(caminho) and \
                                    not os.path.islink(caminho):
                                shutil.rmtree(caminho)
                            else:
                                os.remove(caminho)
                            feitos.append(
                                "cache meu velho (%s)" % nome)
                    except OSError:
                        pass
        except OSError:
            pass
    # 3) App proprio sem uso -> quarentena reversivel.
    # So pasta minha ~/.local/share/ultron/apps/<app> de
    # ferramenta do catalogo; apt/sistema nunca.
    apps = os.path.join(home, ".local", "share",
                        "ultron", "apps")
    quarentena = os.path.join(home, ".local", "share",
                              "ultron", "quarentena")
    uso = estado.get("uso") or {}
    for pacote in CATALOGO:
        origem = os.path.join(apps, pacote)
        if not os.path.isdir(origem) or \
                os.path.islink(origem):
            continue
        ultimo = uso.get(pacote) or ""
        try:
            dias = (agora - datetime.strptime(
                ultimo, "%Y-%m-%d %H:%M")).days \
                if ultimo else None
        except ValueError:
            dias = None
        if dias is None:
            # Sem registro de uso: registra hoje e so
            # quarentena numa limpeza futura, sem chute.
            uso[pacote] = agora.strftime("%Y-%m-%d %H:%M")
            continue
        if dias < dias_sem_uso:
            continue
        destino = os.path.join(
            quarentena, "%s-%s" % (
                pacote, agora.strftime("%Y%m%d")))
        try:
            os.makedirs(quarentena, exist_ok=True)
            if os.path.exists(destino):
                continue
            shutil.move(origem, destino)
            estado.setdefault("quarentena", []).append({
                "pacote": pacote, "origem": origem,
                "destino": destino,
                "quando": agora.strftime("%Y-%m-%d"),
                "apagar_apos_dias": DIAS_QUARENTENA})
            feitos.append(
                "%s sem uso há %d dias foi pra quarentena "
                "(volta se pedir, apago só depois de %d "
                "dias)" % (pacote, dias, DIAS_QUARENTENA))
        except OSError:
            pass
    # 4) Quarentena vencida (>30 dias) apaga de vez: so o
    # que EU pus la, com registro.
    restantes = []
    for item in estado.get("quarentena") or []:
        try:
            idade = (agora - datetime.strptime(
                item.get("quando") or "",
                "%Y-%m-%d")).days
        except ValueError:
            idade = 0
        destino = item.get("destino") or ""
        if idade > DIAS_QUARENTENA and destino and \
                os.path.isdir(destino) and \
                quarentena in os.path.abspath(destino):
            liberado += _tamanho(destino)
            shutil.rmtree(destino, ignore_errors=True)
            feitos.append("quarentena vencida do %s "
                          "apagada" % item.get("pacote"))
        else:
            restantes.append(item)
    estado["uso"] = uso
    estado["quarentena"] = restantes
    estado["ultima_limpeza"] = agora.strftime(
        "%Y-%m-%d %H:%M")
    _salvar_estado(estado, pasta_dados)
    if feitos:
        texto = ("Limpeza feita, Senhor: %s. Liberei "
                 "cerca de %.1f MB. Pacote do sistema e "
                 "arquivo seu, nenhum tocado."
                 % ("; ".join(feitos),
                    liberado / 1048576.0))
    else:
        texto = ("Limpeza conferida, Senhor: nada velho "
                 "meu pra tirar e nenhuma ferramenta "
                 "parada — PC leve do jeito que tá.")
    return {"ok": True, "texto": texto, "feitos": feitos,
            "liberado": liberado}


def texto_status(conferidor=None, pasta_dados=None):
    itens = inventario("", conferidor)
    prontas = sum(1 for i in itens if i[3])
    estado = carregar_estado(pasta_dados)
    return ("Ferramentas leves: %d de %d instaladas e "
            "conferidas, Senhor. Última limpeza: %s. "
            "Quarentena: %d item(ns) reversível(is)."
            % (prontas, len(itens),
               estado.get("ultima_limpeza") or "ainda não",
               len(estado.get("quarentena") or [])))
