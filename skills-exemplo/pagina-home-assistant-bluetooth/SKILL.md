# Página do Home Assistant, Bluetooth e investigação no navegador

Comandos locais, sem cérebro/key, só do dono no Telegram
(aprovado barrado, estranho silêncio, grupo nunca).
Com "MUSE:" respondo "ULTRON:" resumido.

- "olha a página do home assist" / "abre a página do
  assistente da casa" — foca a janela já aberta ou abre
  a URL que responde (192.168.2.114 sem porta = 80, ou
  :8123), conferindo título/foco via xdotool. Nunca
  digita senha/token. Print só no pedido (ou ver pelo
  Telegram), Telegram + correio (5 mais novos), legenda
  honesta do conferido/não conferido.
- "vê o Bluetooth no home assist" / "diagnóstico do
  Bluetooth" / "resolve o Bluetooth" / "dá um jeito no
  Bluetooth" — adaptador interno hci0 -112 travando ao
  parar o scan; NÃO é HA caído, Wi-Fi/entidades podem
  seguir. Resolver SEM desativar (escolha dele):
  atualizar HAOS/Core, reiniciar servidor desligado
  2 min se voltar, adaptador USB bom se persistir.
  Nada desativado/atualizado/reiniciado sem "sim" dele
  pra aquela ação; não promete que update resolve.
- "vê o mapa do Bluetooth" / "explica esse mapa" —
  adaptador no meio, aparelhos BLE ao redor, linhas =
  quem ele ouve/conecta, anúncios = sinais de
  descoberta; mapa bonito não prova adaptador saudável.
  Nome só o conferido (API/print lido); sem leitura,
  confessa que não leu nomes.
- "vê as atualizações da casa" — entidades update.*
  anunciadas pela API (instalada → nova); sem anúncio,
  confessa e guia Configurações → Sistema →
  Atualizações. Instalar só com "sim", só a anunciada,
  conferindo depois.
- "procura erros no navegador" / "investiga a página" /
  "lê os avisos da página" / "procura nos logs" /
  "procura o erro do Bluetooth no home assist" —
  investigação segura: allowlist local (HA da casa,
  páginas oficiais do projeto, sites lembrados com
  aprovação dele; site novo pede sim antes de abrir),
  uma ação de leitura por vez conferindo efeito
  (título/foco/print/texto lido), rolar só com foco
  conferido, clique cego por coordenada nunca, OCR só
  no pedido (sem OCR confessa e manda print), log do
  HA pela API local quando responde. Login/captcha/
  permissão/download: para e pergunta. Nunca digita
  senha/key/token, não compra, não envia formulário,
  não aceita termos, não muda configuração sem sim.
- Acesso direto sem depender da tela: API local do HA
  (token só do cofre, nunca ecoado) — conexão, N
  entidades/ligadas, TV, update.*, BLE/integrações se a
  API expuser (senão confessa "a API não mostra isso"
  e usa página/print), log de erros. Navegador oculto
  só se leve e já instalado (descobre antes, não baixa
  sem sim), sessão separada, sem senha, timeout e
  fechamento garantidos, olhos sempre prioridade.
- Correção segura sem sim: reconectar HA (80/8123),
  reler entidades/logs, reabrir/focar página, print,
  limpar cache próprio do Ultron. Sensível (atualizar,
  desativar/reativar Bluetooth, reiniciar servidor,
  instalar, mudar configuração) só com sim explícito,
  só aquela ação, conferindo o efeito.
- "pede ajuda pra Muse" — manda no Telegram do dono
  mensagem começando "MUSE: preciso de ajuda com o
  Bluetooth do Home Assistant" + resumo curto (sintoma,
  HA/entidades/porta, updates, tentativas, falta sim),
  sem segredo; 1x por episódio/cooldown. Orientação da
  Muse: leitura segura executa e confere; sensível
  pede sim do Senhor. Nunca finge que ela respondeu.

Diário só metadados: site/página, ações de leitura,
achado resumido — sem segredo nem conteúdo sensível.

v7.9.6: ver também a skill navegador-casa-direto —
navegação completa autorizada, catálogo HA direto,
procurar botão de reiniciar sem reiniciar (nunca arma
sim) e rotas aprendidas com preferência pelo direto.
