# Ultron v7.16.5

## O que muda
- **"Se autoavalia" sem silêncio e sem ack duplicado** (reteste 22:32: ack duas vezes, nota nunca chegou em 90s). Ack uma vez só; a nota volta por sinal na thread da tela com o turno de quem pediu — pelo Telegram, cai no chat certo. Bateria local com prazo de 25s: item lento é cortado, o que faltou conta como falha e ele confessa nota parcial, nunca inventa.
- **"Instala o tailscale na casa" sem silêncio** (reteste 22:36: 90s mudo). Causas: o tipo `tailscale_casa` faltava no conjunto de pedidos da casa (a ação caía no vazio) e a página da casa roubava a frase como "atualizar a casa". Agora: ack imediato "Instalando o tailscale na casa, Senhor", progresso por etapa (lendo aplicativos → loja → instalando → iniciando → esperando autorização), falha confessada na etapa exata. Link de autorização abre só na janelinha da tela do PC; no Telegram vai só "Link na tela do PC, Senhor, aprova lá", sem link.
- **Presença do tablet sem vazar MAC/entity** (reteste 22:32): MAC, entity_id e rótulo cru são ocultados em tudo que vai pro Telegram; nome de aparelho vira humano ("tablet Samsung").

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.16.5** no Início.
2. "se autoavalia" — um ack só e a nota chega em segundos.
3. "instala o tailscale na casa" — ack na hora, progresso por etapa e link só na tela do PC.
4. "o tablet samsung tá na rede?" — resposta humana, sem MAC nem entity.
