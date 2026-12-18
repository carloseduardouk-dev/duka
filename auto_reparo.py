# auto_reparo.py — Ultron v7.4.9
# Pedido do Senhor: pesquisar no GitHub melhorias
# seguras de auto-reparo, "surrupiar" ideias com
# credito (palavra dele), sem codigo pesado e sem
# instalar nada de terceiros.
#
# Pesquisa feita em 15/12/2026 (busca publica). Este
# registro guarda SO a ideia resumida com a fonte —
# nenhum codigo externo foi baixado, copiado ou
# executado, nenhuma chave/rede daqui. Ideia boa
# vira desenho nosso, leve pro PC dele (A10/GT 730/
# 8 GB), e correcao continua exigindo o "sim" dele.
# Tambem em skills-exemplo/auto-reparo/SKILL.md.
import re
import unicodedata

IDEIAS = [
    {
        "ideia": "Heartbeat + deteccao de travamento "
                 "(vivo mas parado), com anti-flap: "
                 "backoff exponencial, circuit-breaker "
                 "e cooldown antes de reiniciar de novo",
        "fonte": "diffstorm/processWatchdog (GitHub)",
        "url": "https://github.com/diffstorm/"
               "processWatchdog",
        "serve_pc": "Vigia de queda e olhos: se travar "
                    "sem cair, perceber e espaçar as "
                    "tentativas em vez de martelar",
        "risco": "baixo como ideia; medio se virar "
                 "reinicio automatico sem limite",
        "nao_fazer": "baixar binario pronto; comando "
                     "de reboot; reiniciar sem teto",
        "estado": "ideia registrada; backoff curto ja "
                  "existe na camera (olhos.py)",
    },
    {
        "ideia": "Supervisor que anota o MOTIVO de cada "
                 "reinicio e guarda snapshot de saude "
                 "em arquivo simples",
        "fonte": "iinQ1337/server-watcher (GitHub)",
        "url": "https://github.com/iinq1337/"
               "server-watcher",
        "serve_pc": "Log de reinicio pro correio: "
                    "motivo curto e honesto de cada "
                    "volta, sem painel pesado",
        "risco": "baixo",
        "nao_fazer": "dashboard web pesado; checagens "
                     "de rede/banco que nao sao dele",
        "estado": "integrado: log_reinicio ganha a "
                  "secao Auto-reparo",
    },
    {
        "ideia": "Identificar processo pelo /proc + "
                 "executavel real (nunca so pelo nome) "
                 "e vigia silencioso: so fala quando age",
        "fonte": "moon-hacks/proc-watchdog, citado no "
                 "DEV Community (padrao /proc watchdog)",
        "url": "https://dev.to/"
               "matteo_adorni_948bc601a06/keep-any-"
               "long-running-python-process-alive-on-"
               "linux-for-0-the-proc-watchdog-pattern-"
               "1c9",
        "serve_pc": "Instancia unica de verdade (uma "
                    "copia so com camera/Telegram) sem "
                    "matar processo errado",
        "risco": "baixo como ideia",
        "nao_fazer": "script bash solto no cron; matar "
                     "por nome (pgrep) sem conferir",
        "estado": "ideia registrada; trava de instancia "
                  "do Telegram ja segue o espirito",
    },
    {
        "ideia": "Retry com orcamento: teto de "
                 "tentativas, backoff com jitter, "
                 "parar sem progresso e 1 sonda de "
                 "recuperacao (half-open)",
        "fonte": "hakodev2k/AI-Engineering, "
                 "agent-retry-storm-circuit-breaker "
                 "(GitHub)",
        "url": "https://github.com/hakodev2k/"
               "ai-engineering/blob/HEAD/Daily%20AI"
               "%20Engineering%20Security%20-%20"
               "Performance%20-%20Thinking/agent-"
               "retry-storm-circuit-breaker/README.md",
        "serve_pc": "Autoatualizacao, Telegram e "
                    "camera: tentar poucas vezes, "
                    "espacado, e confessar em vez de "
                    "girar pra sempre",
        "risco": "baixo",
        "nao_fazer": "framework de retry; repetir "
                     "acao com efeito colateral sem "
                     "confirmacao dele",
        "estado": "ideia registrada; tetos curtos ja "
                  "existem em varios fluxos",
    },
    {
        "ideia": "Brilho da tela via xrandr na saida "
                 "principal detectada, com cuidado: "
                 "brilho perto de 0 deixa a tela "
                 "inutilizavel",
        "fonte": "bladeofzion/dimmer (GitHub)",
        "url": "https://github.com/bladeofzion/dimmer",
        "serve_pc": "Diagnostico de tela escura: ler "
                    "o brilho real e propor 100% com "
                    "o sim dele, conferindo e "
                    "desfazendo se nao conferir",
        "risco": "baixo com piso/teto e desfazer",
        "nao_fazer": "rodar script de terceiro; "
                     "brilho 0; mexer sem o sim dele",
        "estado": "integrado: tela_escura.py",
    },
    {
        "ideia": "Catalogo de padroes de resiliencia "
                 "(retry, circuit-breaker, timeout, "
                 "fallback) como lista de estudo",
        "fonte": "AhsanSheraz/pyresilience (GitHub)",
        "url": "https://github.com/AhsanSheraz/"
               "pyresilience",
        "serve_pc": "Vocabulario pra desenhar o nosso, "
                    "leve e sem dependencia nova",
        "risco": "baixo como leitura",
        "nao_fazer": "pip install de terceiro no PC "
                     "dele por causa disso",
        "estado": "so leitura/registro",
    },
]

REGRA = ("Auto-reparo no Ultron (regra do Senhor "
         "17/12 + autocuidado v7.18.5): diagnosticar e "
         "corrigir o SEGURO sozinho, sem pedir sim, uma "
         "coisa por vez, conferindo depois. Sem conserto "
         "seguro, manda pra Muse e confessa resumo. "
         "Sim continua pra gastar, apagar de vez, mandar "
         "mensagem pra outra pessoa e mexer no sistema. "
         "Nunca baixar/executar codigo de terceiro.")


def _normalizar(texto):
    bruto = unicodedata.normalize(
        "NFKD", str(texto or ""))
    sem = "".join(c for c in bruto
                  if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9 ]+", " ", sem.lower())
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(ei |oi )?(ultron)[ ]+", "", t)
    return t


def reconhecer_auto_reparo(texto):
    t = _normalizar(texto)
    if not t or len(t) > 70:
        return None
    if re.match(
            r"^(?:o que (?:voce|vc) aprendeu (?:de|sobre) "
            r"auto ?reparo|ideias de auto ?reparo|"
            r"auto ?reparo|como (?:voce|vc) se "
            r"(?:conserta|repara)|se conserta sozinho)$",
            t):
        return {"tipo": "auto_reparo_ideias"}
    return None


def texto_curto():
    linhas = [
        "Surrupiei ideias de auto-reparo com crédito, "
        "Senhor — sem instalar nem rodar código de "
        "ninguém:"]
    for i, item in enumerate(IDEIAS, 1):
        linhas.append(
            "%d. %s (fonte: %s). Serve aqui: %s. "
            "Não faço: %s."
            % (i, item["ideia"], item["fonte"],
               item["serve_pc"], item["nao_fazer"]))
    linhas.append(REGRA)
    return "\n".join(linhas)


def linha_log_reinicio():
    return ("Auto-reparo: %d ideias surrupiadas com "
            "credito registradas (auto_reparo.py); "
            "correcao segura sem sim; resto vai pra "
            "Muse, sem codigo externo executado."
            % len(IDEIAS))
