---
name: Failover leve de cérebros
description: Provedor bateu limite (429/quota), caiu (rede/timeout/5xx) ou chave recusada (401/403): pula pro próximo da escada com nota curta de contexto local, selo nomeando a troca, cooldown sem martelar e limite/custo só o informado; ideia surrupiada com crédito do FreeLLMAPI (tashfeenahmed/freellmapi, MIT), sem serviço separado
author: Ultron (pedido do Senhor, v7.9.2)
version: 1.0
gatilhos: quem respondeu, limites dos cérebros, limites dos motores, qual cérebro respondeu
---

# Failover leve — ideia surrupiada com crédito (v7.9.2)

O Senhor escolheu o **failover leve** surrupiado do
**FreeLLMAPI** (`tashfeenahmed/freellmapi`, licença **MIT**).
O que entrou é o **conceito** — pular pro próximo provedor
quando um falha — reimplementado dentro do Ultron
(`failover_leve.py` + `cerebro.py`). **Nenhum código de
terceiros foi copiado, nenhum serviço separado foi
instalado, nenhuma porta nova foi aberta.**

- **Troca automática**: limite (429/quota), queda
  (rede/timeout/5xx) ou chave recusada (401/403) pula pro
  próximo da escada, dentro do orçamento total de tempo,
  levando **nota curta de contexto local** (resumo do
  pedido/conversa recente, sem segredo nem dado sensível).
- **Selo honesto**: nomeia quem respondeu e a troca
  ("Groq bateu limite, respondeu Gemini").
- **Cooldown/backoff**: quem falhou descansa (estado fora
  do zip, sobrevive a restart/update, sem segredo) e não é
  martelado; Retry-After informado pelo provedor manda.
- **Limite/custo sem inventar**: tela Cérebro mostra só o
  que o provedor informou (header/resposta); senão
  "limite: não informado / custo: não informado".
  Contagem de chamadas/falhas do dia é **local** e rotulada.
- **Sensível protegido**: WhatsApp, e-mail, agenda,
  segredo e arquivo pessoal só no cérebro local — nenhum
  provedor gratuito/teste recebe; sem local, confessa e
  não manda. Chave só do cofre local, nunca ecoada; chave
  recusada pede nova uma por vez na Conversa.
- **Todos mortos**: confessa curto em português, nomeando
  o que falhou, sem fingir resposta.
- **Comandos locais, sem cérebro**: "quem respondeu",
  "limites dos cérebros" (+ paráfrases/typos; conversa
  comum não roubada). No Telegram, só do Senhor.
