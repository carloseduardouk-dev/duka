---
name: Agente pessoal com confirmação
description: Agente pessoal que resolve por voz e conversa e confirma antes de agir pra fora — resumo de e-mail/calendário só do Senhor, WhatsApp só com contato e texto confirmados, câmeras só públicas e legais, permissão por área com interruptor; ideia surrupiada com crédito do @wilmacedo.ai, sem baixar/instalar nada de terceiros
author: Ultron (pedido do Senhor, v7.6.5)
version: 1.0
gatilhos: resumo do dia, manda whatsapp pra, manda zap pra, cameras publicas, permissoes do agente, ensina o whatsapp a responder
---

# Agente pessoal com confirmação — ideia surrupiada com crédito (v7.6.5)

Pedido do Senhor, escolha dele: **"Agente pessoal com confirmação"** —
um agente que resolve por voz e conversa, mas **confirma antes de agir
pra fora**.

## Crédito — @wilmacedo.ai

A ideia é **surrupiada com crédito do reel do @wilmacedo.ai** sobre um
Jarvis pessoal (palavra do Senhor: "surrupiar", nunca "roubar"): um
assistente pessoal que lê e-mail e calendário, manda mensagem por voz e
mostra câmeras num globo. O que entrou aqui é esse **conceito**,
reimplementado leve e com as regras da casa do Ultron
(`agente_pessoal.py` + `agente_pessoal_tela.py`, só biblioteca padrão do
Python, PC fraco A10/8GB). **Nenhum código de terceiros foi copiado e
nada de terceiros foi baixado ou instalado nesta versão.**

## O que foi aproveitado (conceito, não código)

- **Resumo de e-mail e calendário**: "resumo do dia" junta os e-mails
  não lidos e a agenda de hoje — **só os do Senhor e só com acesso real
  configurado** (Configurações > Google: senha de app + endereço secreto
  iCal, só leitura). Sem acesso, o Ultron **confessa curto e guia a
  configuração** — nunca finge que leu.
- **WhatsApp com confirmação**: "manda whatsapp pra NOME: texto" mostra
  **contato e texto exato** e pergunta **"posso mandar?"**; sem o "sim"
  dele, **zero envio**. Nome ambíguo pergunta qual, nunca chuta.
  Auto-resposta só por **regra ensinada e aprovada por ele** (padrão
  desligado). Conversa é local: comando determinístico antes do cérebro,
  **nunca vai pra cérebro de nuvem grátis**.
- **Globo e câmeras só públicas e legais**: catálogo local de fontes que
  o Senhor cadastrar confirmando que são públicas (https, sem
  credencial, nada de rede privada/localhost). **Câmera privada de
  terceiro nunca entra, nada de invadir.** Sem fonte ligada, confessa e
  oferece 3 opções com a escolha declarada.
- **Permissão por área com interruptor**: e-mail, calendário, WhatsApp e
  globo/câmeras ligam/desligam em **Configurações > Agente** (ou por
  voz). Desligado bloqueia a área na hora — inclusive no meio de uma
  confirmação pendente e nos comandos antigos de e-mail/agenda.

## Limites honestos desta versão

- **WhatsApp ainda não tem transporte real**: automatizar o WhatsApp Web
  por fora é frágil e pode bloquear o número do Senhor. O preparo, a
  confirmação e as regras valem de verdade; com o "sim", o Ultron
  **confessa que não enviou** em vez de fingir envio.
- **E-mail/calendário dependem da configuração dele** em
  Configurações > Google; sem ela, o resumo confessa e guia.
- **Globo começa sem fonte**: nenhuma câmera pública vem ligada de
  fábrica; a primeira entra quando ele colar um link público oficial e
  confirmar que é público e legal.

## Regras do Ultron por cima da ideia

Comando local sem cérebro na Conversa e no Telegram do dono (paráfrases
e typos); aprovado do bot barrado de resumo/permissões/globo/zap e
estranho em silêncio; conversa comum não é roubada ("vou mandar um
whatsapp pra Maria depois" segue conversa); segredo nunca em
chat/Conversa (interceptação existente continua); Diário honesto só do
que aconteceu, sem texto de conversa; frases curtas chamando "Senhor";
olhos sempre ligados, só "dorme" fecha.
