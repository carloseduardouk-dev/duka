---
name: Ditado pro navegador
description: 'Fale no navegador com a Muse oi' digita o texto exato ditado no campo focado e aperta Enter direto, comando local sem cérebro/key, só do Senhor
author: Ultron (pedido do Senhor, v7.9.4)
version: 1.0
gatilhos: fale no navegador, escreve no navegador, digita no navegador, fala com a musa
---

# Ditado pro navegador — local, sem cérebro (v7.9.4)

Bug real: no Telegram, **"Fale no navegador com
musa oi"** caiu no cérebro/chave recusada. Agora é
**comando local**: não chama cérebro nem key.

- **Reconhece** fale/escreva/digita/diga/manda
  **no navegador** (com a **Muse/musa** = Muse) e
  paráfrases/typos ("fala com a musa oi", "digita
  aí no navegador ..."). O texto ditado é o que vem
  depois do alvo, **exato** — nada inventado nem
  acrescentado. Conversa comum não é roubada;
  negação é respeitada.
- **Escreve e envia direto**: digita no campo focado
  e aperta **Enter sem confirmar** (correção do
  Senhor). Só comando dele: Conversa do PC ou
  Telegram do dono pareado. Aprovado barrado,
  estranho em silêncio, grupo nunca.
- **Ferramenta da máquina, descoberta antes**:
  `xdotool type`; senão `ydotool`; senão clipboard
  (`xclip`/`xsel`/`wl-copy`) + colar, restaurando o
  clipboard anterior. Ambiente gráfico recuperado
  sem inventar DISPLAY.
- **Foco conferido quando dá**: janela ativa fora do
  navegador = não digita e confessa (Enter no lugar
  errado é perigoso). Sem como conferir, escreve e
  confessa que não conferiu — nunca finge.
- **Ferramenta ausente**: guio instalar o `xdotool`
  do apt oficial pelo fluxo existente, **com sim
  dele** e conferindo depois. Instalar pede sim;
  escrever+Enter, não.
- **Diário só metadado**: escreveu N caracteres, sem
  o texto ditado. Frases curtas, chamando de Senhor.
