---
name: Cérebro trocável, memória local
description: Habilidades e memória são arquivos locais do Senhor; o cérebro é motor trocável em segundos (automático local → Llama/Ollama → nuvem grátis, Nemotron de reserva), com failover, selo de quem respondeu e rascunho revisado antes de enviar; ideia surrupiada com crédito do OpenBot (reel do @marcelot.delima)
author: Ultron (pedido do Senhor, v7.9.1)
version: 1.0
gatilhos: troca o cérebro pra llama, troca o cérebro pra gemini, troca o cérebro pra automático, qual cérebro tá usando, motores vivos, abre a tela cérebro
---

# Cérebro trocável, memória local — ideia surrupiada com crédito (v7.9.1)

O Senhor escolheu **"Cérebro trocável, memória local"** do **OpenBot**
(reel do **@marcelot.delima**). O que entrou é o **conceito** —
habilidades/memória locais, modelo como motor trocável —
reimplementado sobre a escada que o Ultron já tinha
(`cerebro.py` + `cerebro_trocavel.py`). **Nenhum código de
terceiros foi copiado.**

- **Local dele, sempre**: habilidades (skills) e memória são
  arquivos no PC do Senhor; trocar de motor nunca reconstrói
  nem perde nada disso. Chaves só no cofre local, nunca ecoadas;
  a memória só aponta pro cofre.
- **Escada automática**: comando local determinístico → Llama/
  Ollama local → nuvem grátis (Groq/Gemini), com **Nemotron
  (NVIDIA) de reserva** de código/raciocínio. Orçamento total
  de tempo respeitado.
- **Failover de verdade**: motor que para/falha/timeout/chave
  inválida no meio, outro assume com o mesmo contexto local
  (conversa do dia, memória, tarefa); todos mortos = frase
  curta honesta. Selo na Conversa nomeia quem respondeu.
- **Sensível protegido**: WhatsApp, e-mail, agenda, segredos e
  dados pessoais nunca vão pra cérebro de teste/grátis
  (NVIDIA/OpenRouter), nem fixado.
- **Troca manual opcional**: tela Cérebro mostra motores
  vivos/mortos por sonda real (chave salva sem teste =
  "não testado", sem fingir), qual está em uso, e botões pra
  fixar um motor ou voltar ao Automático. A escolha persiste
  fora do zip e sobrevive a restart/update; fixado que morre
  cai pro próximo confessando.
- **Rascunho antes de enviar**: mensagem, post, e-mail ou
  upload gerado por cérebro só sai depois da revisão e do
  "sim" do Senhor. Nunca envia sozinho.
- **Comandos locais, sem cérebro**: "troca o cérebro pra
  llama/gemini/automático", "qual cérebro tá usando",
  "motores vivos" (+ paráfrases/typos; negação respeitada;
  conversa comum não roubada). No Telegram, só do Senhor.
