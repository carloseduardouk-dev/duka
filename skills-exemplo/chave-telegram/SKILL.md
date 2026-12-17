---
name: Chave pelo Telegram do dono
description: Chave colada no Telegram só do dono pareado em chat privado, com deleteMessage imediato, máscara, cofre local e teste uma por vez; 'procura uma key nova' abre a página oficial do provedor e o Senhor gera na conta dele
author: Ultron (pedido do Senhor, v7.9.4)
version: 1.0
gatilhos: procura uma key nova, gera outra chave, chave pelo telegram
---

# Chave pelo Telegram — só do Senhor (v7.9.4)

O Senhor insistiu em aceitar key pelo Telegram.
Aceito **só do dono pareado, em chat privado**, com
a máxima proteção possível:

- **Detecção cedo**: padrões existentes
  (`gsk_`, `org_`, `sk-`, JWT, rotulado) antes de
  eco, balão, histórico, memória, Diário, roteador
  ou cérebro. A mensagem é **apagada na hora**
  (`deleteMessage`) e qualquer exibição é mascarada.
- **Cofre local + teste**: guarda só no cofre local
  existente e testa pelo fluxo de sempre, **uma por
  vez** — já testando uma, peço pra esperar sem
  guardar o valor novo. Serviço desconhecido vai pro
  pendente cifrado e pergunto qual é. Recusada não
  substitui a antiga; sem resposta não finjo OK.
- **Aviso honesto**: a chave passou pela nuvem do
  Telegram; se vazar, trocar. Se o delete falhar,
  aviso pra apagar manualmente e considerar a chave
  exposta (revogar e gerar outra).
- **Quem não entra**: aprovado barrado, estranho em
  silêncio, grupo/canal nunca. Token do próprio bot
  continua exceção: pelo Telegram não guardo nem
  troco (tela Celular ou Conversa do PC).
- **Valor nunca** em resposta, log, Diário, memória,
  relatório de erro ou correio. Memória só aponta
  pro cofre.

## "Procura uma key nova"

Comando local, sem cérebro (Telegram só do dono).
Abro a **página oficial de keys** do provedor no
navegador dele — Groq `console.groq.com/keys`,
Gemini `aistudio.google.com/apikey`, OpenRouter
`openrouter.ai/settings/keys`, NVIDIA
`build.nvidia.com` — só domínios oficiais, nunca
link encurtado/desconhecido — e guio em 1 passo:
ele entra na conta dele, gera a key lá e cola no
Telegram privado ou na Conversa do PC.

**Quem gera é o Senhor, na conta dele.** O Ultron
não cria conta nem key, não burla login, termos ou
captcha, não raspa segredo de lugar nenhum e não
usa key de terceiros. Provedor desconhecido:
confesso e pergunto qual é, sem inventar link.

Enquanto a key está recusada/pendente, o **reserva
da escada assume** (failover) e o selo avisa quem
respondeu. Quando a nova testa OK, sai do cooldown,
**volta ao normal** e confirmo curto.
