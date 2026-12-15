---
name: Comandos comuns de assistente
description: Catálogo fechado e determinístico de comandos locais (casa/PC/dia a dia) antes do cérebro; ideias surrupiadas com crédito do Home Assistant, OpenVoiceOS e Rhasspy, sem baixar/instalar/executar código de terceiros
author: Ultron (pesquisa 15/12/2026)
version: 1.0
gatilhos: ajuda, quais comandos você tem, o que você sabe fazer, o que está conectado, me mostre a webcam, acende a luz do quarto, status do pc, vai chover hoje
---

# Comandos comuns de assistente

Regra de ouro: comando comum é **local e determinístico**, roteado
antes do cérebro, na Conversa e no Telegram, com paráfrases/typos
em português e sem roubar conversa comum (frase ancorada/curta).
Leitura é direta; **mudar estado pede o "sim" do Senhor** (apagar
todas as luzes, fechar programa, desligar o PC). Frases curtas,
tratamento "Senhor", efeito conferido lendo de volta.

## Fontes consultadas (só as ideias, nenhum código)

1. **Home Assistant / OHF-Voice intents** — intents de voz do
   Assist (HassTurnOn/HassTurnOff, HassGetState, luzes, media
   player, clima, hora/data, timers, listas):
   https://github.com/ohf-voice/intents/blob/HEAD/docs/templates.md
   e https://www.home-assistant.io/voice_control/builtin_sentences
   Surrupiado: ligar/desligar luzes e TV por nome/área, "o que
   está ligado/conectado", clima e hora/data como comando local.
2. **OpenVoiceOS (sucessor do Mycroft)** — skills oficiais de
   data/hora, clima, volume, alertas/lembretes, câmera:
   https://github.com/orgs/OpenVoiceOS/repositories?language=&q=skill&sort=&type=all
   e https://openvoiceos.github.io/ovos-technical-manual/54-skill-examples/
   Surrupiado: catálogo de skills comuns (date-time, weather,
   volume/mute, alerts), "o que você sabe fazer" listando o
   catálogo, status/IP do aparelho.
3. **Rhasspy** — intents locais por frases-modelo (GetTime,
   GetDate, GetWeather, ChangeLightState, SetTimer):
   https://community.rhasspy.org/t/minimum-confidence-in-kaldi/2647/
   e https://rhasspy.readthedocs.io/en/v2.4.20/reference/
   Surrupiado: frases-modelo fechadas com alternativas/typos,
   reconhecimento local sem nuvem, slot de área nas luzes.

Nada foi baixado, instalado ou executado dessas fontes. Sem
código pesado pro PC do Senhor (A10/8 GB): só regex ancorada +
o que o Ultron já tem (Home Assistant, ADB da TV, olhos, /proc).

## Ativado no Ultron (v7.5.3)

- Casa: "o que está conectado?", "o que tá ligado em casa?",
  "liga/desliga a tv", "acende/apaga a luz do quarto",
  "apaga as luzes" (pede sim), "volume da tv mais alto".
- Olhos: "me mostre a webcam" (foto), "o que você está
  vendo", "quem tá no quarto?", "quantas pessoas tem no
  quarto?", "me mostre seus olhos ao vivo" / "mostra
  seus olhos" / "quero ver seus olhos" (vídeo em
  trechos curtos), "para o vídeo".
- PC: "status do pc", "uso de cpu", "quanto de memória",
  "espaço no disco", "meu ip", "print da tela",
  "abre o firefox", "fecha o firefox" (pede sim).
- Som: "aumenta/abaixa o volume", "silencia o pc",
  "pausa/continua a música".
- Dia a dia: "que horas são", "que dia é hoje",
  "qual a data de hoje", "como tá o clima",
  "vai chover hoje?", "me lembra de...", "ajuda" /
  "quais comandos você tem" / "o que você sabe fazer",
  "bom dia/boa tarde/boa noite".

## Ideias registradas (NÃO funcionam ainda — não fingir)

- Timer/alarme por voz ("timer de 5 minutos", "alarme pras 7"):
  timers estão desativados no Ultron; volta quando ele pedir.
- Lista de compras por voz (HassListAddItem): sem caminho local
  hoje; a lista dele mora no papel/WhatsApp.
- Brilho/cor da luz e temperatura do ar por voz (HassLightSet/
  HassSetClimate): depende de entidade no HA que aceite; ativar
  só quando houver luz/ar de verdade no servidor da casa.
- Broadcast pros cômodos e satélites de voz: depende dos
  satélites ESP32-S3 (1 de teste primeiro, com aprovação dele).
- Tradução/dicionário/Wikipedia por voz (OVOS): isso é cérebro,
  não comando local; não entra no catálogo fechado.
