# rotina_olhos.py — Ultron v7.2.6
# Olhos aprendendo rotina (pedido do Carlos, se couber
# com seguranca — coube assim):
# - Classifica a atividade pelo programa + titulo SEGURO
#   da janela (estudando faculdade/Blackboard, YouTube
#   canal/tema, musica, programando, jogando,
#   trabalhando). Site/app desconhecido: pergunta UMA
#   vez, aprende a resposta dele.
# - Rotina/horarios viram sugestao e modo foco; resumo
#   no Diario; passo repetido vira PROPOSTA de rotina,
#   so vale com o sim dele.
# PRIVACIDADE DURA: sem senha/login/banco/conversa
# (titulo sensivel nem entra), sem capturar tecla, sem
# guardar imagem, aprendizado LOCAL visivel/corrigivel/
# apagavel. Desligar os olhos desliga o aprendizado.
import json
import os
import re
import unicodedata
from datetime import datetime

PASTA_ULTRON = os.path.dirname(os.path.abspath(__file__))
ARQ_ESTADO = "rotina_olhos.json"

ATIVIDADES = ("estudando", "youtube", "musica",
              "programando", "jogando", "trabalhando",
              "outra")
_ROTULOS = {
    "estudando": "estudando (faculdade/Blackboard)",
    "youtube": "YouTube", "musica": "música",
    "programando": "programando", "jogando": "jogando",
    "trabalhando": "trabalhando", "outra": "outra coisa",
}
# Palavras que NUNCA aprendem: conversa/banco/login.
_NUNCA = ("whatsapp", "telegram", "messenger",
          "instagram direct", "banco", "bank", "login",
          "senha", "password", "gmail", "outlook",
          "caixa de entrada", "inbox")
_REGRAS = (
    ("estudando", ("blackboard", "cruzeiro do sul",
                   "area do aluno", "faculdade",
                   "disciplina", "ava", "moodle")),
    ("youtube", ("youtube",)),
    ("musica", ("spotify", "deezer", "tidal",
                "soundcloud", "playerctl")),
    ("programando", ("visual studio code", "vscode",
                     "codium", "pycharm", "terminal",
                     "konsole", ".py", "github")),
    ("jogando", ("steam", "retroarch", "lutris",
                 "heroic", "minecraft", "game")),
    ("trabalhando", ("libreoffice", "soffice",
                     "planilha", "documento",
                     "google docs", "google sheets",
                     "acacias", "escola")),
)


def _sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c)).lower()


def caminho_estado(pasta_dados=None):
    return (os.environ.get("ULTRON_ROTINA_OLHOS_ESTADO")
            or os.path.join(pasta_dados or PASTA_ULTRON,
                            ARQ_ESTADO))


def _padrao():
    return {"aprendido": {}, "perguntados": [],
            "minutos": {}, "horarios": {},
            "passos": {}, "propostas_aceitas": [],
            "propostas_oferecidas": [],
            "sugestao_pendente": "",
            "ultima_atividade": "", "pergunta_pendente": ""}


def carregar(pasta_dados=None):
    estado = _padrao()
    try:
        with open(caminho_estado(pasta_dados),
                  encoding="utf-8") as f:
            bruto = json.load(f)
        if isinstance(bruto, dict):
            for chave in estado:
                if chave in bruto:
                    estado[chave] = bruto[chave]
    except Exception:
        pass
    return estado


def salvar(estado, pasta_dados=None):
    try:
        caminho = caminho_estado(pasta_dados)
        os.makedirs(os.path.dirname(caminho) or ".",
                    exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False,
                      indent=2)
        return True
    except Exception:
        return False


def chave_do(programa, titulo):
    """Chave aprendivel: dominio/programa, nunca titulo
    inteiro de conversa/documento."""
    texto = _sem_acento("%s %s" % (programa, titulo))
    m = re.search(r"([a-z0-9-]+\.[a-z]{2,}(?:\.[a-z]{2})?)",
                  texto)
    if m:
        return m.group(1)
    prog = _sem_acento(programa).strip()
    return prog.split()[0] if prog else ""


def eh_privado(programa, titulo):
    texto = _sem_acento("%s %s" % (programa, titulo))
    if any(p in texto for p in _NUNCA):
        return True
    try:
        import percepcao_tela as _pt
        return _pt.titulo_sensivel(titulo, programa)
    except Exception:
        return False


def classificar(programa, titulo, aprendido=None):
    """{atividade, detalhe, chave} ou None se privado."""
    if eh_privado(programa, titulo):
        return None
    chave = chave_do(programa, titulo)
    aprendido = aprendido or {}
    if chave and chave in aprendido:
        return {"atividade": aprendido[chave],
                "detalhe": chave, "chave": chave}
    texto = _sem_acento("%s %s" % (programa, titulo))
    for atividade, palavras in _REGRAS:
        if any(p in texto for p in palavras):
            detalhe = ""
            if atividade == "youtube":
                # "Titulo - Canal - YouTube" / tema curto
                partes = [p.strip() for p in
                          str(titulo or "").split(" - ")]
                if len(partes) >= 3:
                    detalhe = "canal %s" % partes[-2][:40]
                elif partes:
                    detalhe = partes[0][:60]
            return {"atividade": atividade,
                    "detalhe": detalhe, "chave": chave}
    return {"atividade": "outra", "detalhe": "",
            "chave": chave}


def observar(programa, titulo, agora=None,
             olhos_abertos=True, minutos=1,
             pasta_dados=None, ocioso_s=None):
    """Registra 1 observacao espaçada. Devolve
    {atividade, pergunta, sugestao} — pergunta so uma
    vez por site/app desconhecido. Olhos fechados ou
    janela privada: nao aprende nada."""
    if not olhos_abertos:
        return {"atividade": "", "pergunta": "",
                "sugestao": ""}
    estado = carregar(pasta_dados)
    resultado = classificar(programa, titulo,
                            estado["aprendido"])
    if resultado is None:
        return {"atividade": "", "pergunta": "",
                "sugestao": ""}
    agora = agora or datetime.now()
    atividade = resultado["atividade"]
    estado["ultima_atividade"] = atividade
    minutos = max(0, min(int(minutos or 1), 15))
    estado["minutos"][atividade] = int(
        estado["minutos"].get(atividade) or 0) + minutos
    faixa = "%02d" % agora.hour
    horarios = estado["horarios"].setdefault(atividade, {})
    horarios[faixa] = int(horarios.get(faixa) or 0) + minutos
    # Passo repetido: mesma atividade na mesma hora em
    # dias diferentes vira proposta (so com o sim).
    passo = "%s@%s" % (atividade, faixa)
    dias = estado["passos"].setdefault(passo, [])
    hoje = agora.date().isoformat()
    if hoje not in dias:
        dias.append(hoje)
    pergunta = ""
    chave = resultado["chave"]
    if atividade == "outra" and chave and \
            chave not in estado["perguntados"]:
        estado["perguntados"].append(chave)
        estado["pergunta_pendente"] = chave
        pergunta = (
            "Senhor, vi você usando %s e ainda não sei o "
            "que é pra você: estudando, trabalhando, "
            "programando, jogando ou outra coisa? "
            "Responde uma vez que eu aprendo — sem "
            "senha, sem conversa, só o nome do site/app."
            % chave)
    sugestao = ""
    if atividade == "estudando" and estado["minutos"][
            atividade] >= 25 and \
            estado["minutos"][atividade] % 25 < minutos:
        sugestao = ("Você tá estudando faz um tempo, "
                    "Carlos — quer modo foco? Eu seguro "
                    "as interrupções e só aviso o "
                    "importante. Diz 'modo foco' que eu "
                    "ligo; sem seu sim, não mexo.")
    if len(dias) >= 3 and passo not in \
            estado["propostas_aceitas"] and passo not in \
            estado.get("propostas_oferecidas", []):
        sugestao = (sugestao + " " if sugestao else "") + (
            "Notei um passo repetido: %s por volta das "
            "%sh em %d dias. Quer que vire rotina minha "
            "(eu preparo o ambiente nessa hora)? Só com "
            "seu sim — diz 'aceito a rotina'."
            % (_ROTULOS.get(atividade, atividade),
               faixa, len(dias)))
        estado["pergunta_pendente"] = "rotina:" + passo
        estado.setdefault(
            "propostas_oferecidas", []).append(passo)
    # v7.13.2: sugestao de rotina NUNCA intercepta
    # comando/resposta. Com o Senhor ativo no PC
    # (ocioso baixo), ela espera guardada e so sai
    # em momento ocioso de verdade (>= 5 min).
    if sugestao:
        try:
            ocioso = float(ocioso_s) \
                if ocioso_s is not None else None
        except Exception:
            ocioso = None
        if ocioso is None or ocioso < 300:
            # v7.13.3: ocioso desconhecido (ex.: logo
            # apos atualizar) conta como ativo.
            estado["sugestao_pendente"] = sugestao
            sugestao = ""
        else:
            estado["sugestao_pendente"] = ""
    elif estado.get("sugestao_pendente"):
        try:
            ocioso = float(ocioso_s) \
                if ocioso_s is not None else None
        except Exception:
            ocioso = None
        if ocioso is not None and ocioso >= 300:
            sugestao = estado["sugestao_pendente"]
            estado["sugestao_pendente"] = ""
    salvar(estado, pasta_dados)
    return {"atividade": atividade, "pergunta": pergunta,
            "sugestao": sugestao,
            "detalhe": resultado["detalhe"]}


def ensinar(chave, atividade, pasta_dados=None):
    atividade = _sem_acento(atividade).strip()
    if atividade not in ATIVIDADES:
        return False, ("Não conheço essa atividade, "
                       "Carlos: estudando, youtube, "
                       "música, programando, jogando, "
                       "trabalhando ou outra.")
    estado = carregar(pasta_dados)
    estado["aprendido"][chave] = atividade
    if estado["pergunta_pendente"] == chave:
        estado["pergunta_pendente"] = ""
    salvar(estado, pasta_dados)
    return True, ("Aprendi: %s pra você é %s. Dá pra "
                  "corrigir ou apagar quando quiser."
                  % (chave, _ROTULOS[atividade]))


def corrigir(chave, atividade, pasta_dados=None):
    return ensinar(chave, atividade, pasta_dados)


def apagar_aprendizado(pasta_dados=None):
    estado = _padrao()
    salvar(estado, pasta_dados)
    return ("Apaguei tudo que aprendi da sua rotina, "
            "Carlos — sites/apps, horários e passos. "
            "Começo do zero, se os olhos estiverem "
            "abertos.")


def aceitar_proposta(pasta_dados=None):
    estado = carregar(pasta_dados)
    pendente = estado.get("pergunta_pendente") or ""
    if not pendente.startswith("rotina:"):
        return "Nenhuma proposta de rotina esperando seu sim agora, Senhor."
    passo = pendente.split(":", 1)[1]
    if passo not in estado["propostas_aceitas"]:
        estado["propostas_aceitas"].append(passo)
    estado["pergunta_pendente"] = ""
    salvar(estado, pasta_dados)
    atividade, faixa = passo.split("@", 1)
    return ("Fechado, Senhor: %s por volta das %sh virou "
            "rotina combinada. Se não servir mais, diz "
            "'apaga o aprendizado da rotina'."
            % (_ROTULOS.get(atividade, atividade), faixa))


def resumo_diario(pasta_dados=None):
    estado = carregar(pasta_dados)
    minutos = estado.get("minutos") or {}
    if not minutos:
        return ("Rotina: ainda não aprendi nada (olhos "
                "fechados ou pouco uso). Nada de tecla, "
                "imagem, senha ou conversa — só programa/"
                "site e horário, aqui neste PC.")
    partes = []
    for atividade, total in sorted(
            minutos.items(), key=lambda i: -i[1])[:4]:
        horarios = estado["horarios"].get(atividade) or {}
        hora = max(horarios, key=horarios.get) \
            if horarios else "?"
        partes.append("%s ~%d min (mais às %sh)"
                      % (_ROTULOS.get(atividade, atividade),
                         int(total), hora))
    aprendidos = estado.get("aprendido") or {}
    extra = ""
    if aprendidos:
        extra = " Sites/apps que você me ensinou: %s." % (
            ", ".join("%s=%s" % (k, v)
                      for k, v in list(
                          aprendidos.items())[:6]))
    return "Rotina aprendida (local, apagável): " + \
        "; ".join(partes) + "." + extra
