# Roku da sala pelo assistente da casa

Despausado na v7.10.7 pelo Senhor ("vamos conectar
o roku", 2026-12-16).

O Roku é aparelho separado na sala (na Samsung LED43
velha) e ainda não está conectado no Home Assistant —
o HA só viu a Samsung normal/DLNA, que não é o Roku.
A Philips é a TV do quarto, outra coisa.

Comando local determinístico, antes de app de TV e
antes do cérebro. Só o dono executa no Telegram
(aprovado barrado, estranho silêncio, grupo nunca).
"MUSE:" → "ULTRON:" sem Senhor. Token só no cofre.

- "procura o roku na rede" / "o roku tá no home
  assist": leitura — entidades media_player/remote
  Roku x Samsung DLNA x Philips quarto no HA +
  anúncio do Roku na rede local. IP só o descoberto,
  nunca inventado.
- "como adiciono o roku no home assist": guia —
  Configurações → Dispositivos e serviços →
  Adicionar integração → Roku → IP descoberto.
  Integração oficial, manual pelo IP, sem senha.
- "conecta o roku da sala" / "adiciona o roku no
  assistente da casa": mostra o plano e pede "sim"
  pra ESSA adição. Sem sim, zero POST. Com sim, API
  primeiro (fluxo de configuração, só o host/IP);
  se a API não deixar, abre a página com foco
  conferido e guia o clique dele — nunca clica às
  cegas, nunca digita senha/código. Confere a
  entidade que apareceu e guarda o apelido
  "tv da sala" / "roku sala".
- "testa o roku da sala": plano + sim. Ligar,
  volume, abrir YouTube/Netflix só se anunciado
  naquela entidade (source/app), desligar —
  conferindo cada efeito relendo o estado. Serviço/
  feature/app não anunciado não é chamado. App sem
  evidência na releitura: confessa e pede "abriu".
- Erro = causa curta + próximo passo, sem fingir.
  Negação respeitada; "abre o youtube no roku" e
  "liga o roku" seguem no fluxo da TV de sempre.
