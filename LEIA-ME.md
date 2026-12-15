# Ultron v7.8.4 — Upload GitHub uma vez por dia ou no clique: o senhor pediu, eu mando (base: v7.8.3)

Senhor, do seu pedido **"faz o ultron fazer o upload uma vez por dia ou eu clicar no upload e ele manda"** — feito dos dois jeitos, com todas as travas de sempre.

**Upload diário automático (padrão LIGADO):** 1 vez por dia, **depois das 9h**, quando eu estiver **acordado** — nunca acordo do **"dorme"** pra subir código, e nos primeiros 2 minutos depois de abrir eu espero os olhos/serviços subirem. Se já subiu hoje (pelo diário, pelo clique ou pelo sim), **não repito**. Se falhar, confesso em frase curta na Conversa, registro no Diário só metadado e **só tento de novo amanhã** — sem loop martelando a rede. O interruptor fica visível na **Início → cartão Upload GitHub → botão "Diário: ligado/desligado"** (28 px, embaixo do estado), e também por comando local sem cérebro: **"liga o upload diário"**, **"desliga upload todo dia"**, **"upload automático github"** mostra o estado. A escolha e a data do último sucesso/tentativa ficam guardadas no seu PC (fora do zip) e **sobrevivem a fechar/abrir e a atualizar**. Sem repositório/token configurado, o diário **não tenta rede** e não fica confessando todo dia — o estado real aparece embaixo do botão. Repositório **público não sobe automático**: paro, confesso e só envio com o senhor confirmando reforçado.

**Clicar no botão Upload GitHub agora ENVIA:** o clique é a sua confirmação. Roda em segundo plano sem travar a tela nem os olhos, o botão mostra **"Enviando…"** e o estado embaixo mostra **"enviando pro GitHub…"**, depois o **último upload** de verdade. Valem todas as travas: varredura de padrão de segredo barra e confessa só o nome do arquivo, lista branca do pacote limpo (cofre, chave, token, memória, foto, Diário e dado pessoal fora), token só do cofre e nunca ecoado, sucesso só com **commit + branch confirmados** pelo GitHub, falha confessada sem fingir. Se o repositório for **público, o clique sozinho não basta**: paro e peço o **"sim" reforçado** na Conversa. Sem configurar, o clique guia um por vez, como antes.

**Abrir o repositório continua fácil:** botão **"Abrir repo"** no mesmo cartão da Início (28 px, do lado do interruptor do diário) ou dizer **"abre o github"** / **"abre o repositório"** — abre no navegador e não envia nada.

**Comando continua pedindo sim:** **"upload github"** na Conversa/Telegram mostra repositório/branch/arquivos/tamanho e pede seu **"sim"** antes, igual a antes — não afrouxei. No Telegram é **só do senhor**: aprovado barrado também nas frases novas (diário/abrir repo), estranho em silêncio, **/atualizar primeiro**.

Preservado da v7.8.3: WhatsApp pelo caminho oficial (conectar no navegador, preparar com confirmação, senhor aperta enviar), Nemotron reserva de código, baixar as 3 vozes pt-BR oficiais, voz manual verificada, Upload GitHub em repositório vazio, Olho de Deus leve, fila de voz única, Atualizar + versão na Início, papel vivo desativado por padrão (sem retirar), fonte do Menu e do Corpo separadas, aba só **"Proteção"**, TV só via Home Assistant, galáxia/Rede/Cérebro, olhos/câmera sempre ligados (só "dorme" fecha), pílula, rolagem só na Conversa, 0 QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.8.4** (embaixo do botão Atualizar na Início). Se não for v7.8.4, para aqui e manda print.
2. Na **Início**, olhe o cartão **Upload GitHub**: embaixo do botão tem o estado (último upload + diário) e dois botões de 28 px — **"Diário: ligado"** (ou desligado, se o senhor já mexeu) e **"Abrir repo"**. Se não aparecerem, manda print.
3. Clique em **"Abrir repo"**: seu repositório abre no navegador e **nada é enviado**. Dizer **"abre o github"** na Conversa faz o mesmo.
4. Clique em **"Upload GitHub"**: o botão vira **"Enviando…"**, o estado mostra **"enviando pro GitHub…"** e, ao terminar, o último upload com data/hora; na Conversa entra a frase curta com repositório, nº de arquivos e commit. Confira no GitHub que o commit novo está lá. (Se o repositório estiver público, eu paro e peço o "sim" reforçado na Conversa — clique sozinho não envia pra público.)
5. Diga **"upload github"** na Conversa: eu mostro repositório/arquivos e peço seu **"sim"** antes de enviar — sem sim, zero rede, como sempre.
6. Clique em **"Diário: ligado"** pra desligar (vira **"Diário: desligado"** e o estado embaixo acompanha); diga **"liga o upload diário"** pra religar, e **"upload automático github"** pra eu mostrar o estado. Negação e conversa comum ("não desliga o upload diário", "o upload diário falhou ontem") não viram comando.
7. Com o diário ligado e já tendo subido hoje (passo 4), ele **não repete hoje** — só amanhã depois das 9h, comigo acordado. Se um dia falhar, eu confesso curto e só tento no dia seguinte.
8. Feche e reabra o Ultron (ou reinicie): versão continua **v7.8.4**, o interruptor do diário volta como o senhor deixou e o estado do último upload continua embaixo do botão.
9. Passe pelas telas do menu (Início, Conversa, Proteção, Casa, Configurações): nenhuma fecha o Ultron, rolagem só na Conversa, olhos ligados o tempo todo.

---

# Ultron v7.8.3 — WhatsApp pelo caminho oficial: conecto no seu navegador, preparo com confirmação e o senhor aperta enviar (base: v7.8.2)

Senhor, o senhor confirmou **"Sim"** pra conectar — então conectei do jeito **oficial e sem risco pro seu número**: nada de biblioteca não oficial, nada de automatizar o WhatsApp Web por fora, nada de ler suas conversas e nada de apertar enviar pelo senhor. Isso arriscaria bloqueio do seu número, e eu não arrisco.

**Conectar:** dizer **"conecta o whatsapp"** (ou clicar em **Celular → WhatsApp → Abrir WhatsApp Web oficial**, botão de 28 px) abre **web.whatsapp.com no navegador padrão do seu PC**. Aí o senhor escaneia o QR **uma vez** no celular: **WhatsApp → Aparelhos conectados → Conectar aparelho**. A sessão fica **no seu navegador**; eu não leio conversa nenhuma e **nunca peço senha nem código no chat**. Depois o senhor volta e diz **"já conectei o whatsapp"** (ou clica em **Já escaneei/conectei**): eu anoto com data/hora como **declarado pelo senhor, não verificado** — sendo honesto, sem ler sua conta eu não consigo conferir a sessão por fora, e não finjo que conferi. **"Desconectei o whatsapp"** anota o contrário, e **"status do whatsapp"** mostra tudo rotulado assim.

**Só os seus aparelhos são legítimos, Senhor:** confira em **WhatsApp → Aparelhos conectados** — aparelho **desconhecido/fantasma que não for seu, desconecte lá na hora**; e **nunca escaneie QR que outra pessoa mandar**. Sendo honesto: eu **não enxergo nem removo aparelho da sua conta** (não leio a conta) — esse aviso no guia de conexão, no **status** e na seção **Celular → WhatsApp** é só orientação pra o senhor conferir, **sem fingir verificação**.

**Contatos com telefone, só no seu PC:** **"cadastra contato whatsapp NOME 21 99999-0000"** (troca pelo número de verdade) guarda nome+telefone **só localmente** — nunca vai pra zip, Diário, correio, cérebro ou memória — e na tela/prévia só aparece o **final mascarado** (•••0000). Número com DDD ganha o 55 sozinho; número que não fecha eu confesso e não cadastro. Mesmo nome com telefone diferente eu **recuso** dizendo o final atual; só troca com **"troca o telefone do whatsapp de NOME pra número novo"**.

**Mandar só com confirmação de contato E texto:** **"manda zap pra NOME: texto"** (vale "envia no zap pra NOME dizendo texto" e até o typo "watsapp") mostra a prévia com **nome + final mascarado + texto exato** e pergunta **"posso mandar?"**, avisando que o texto vai no link pro WhatsApp oficial. Nome parecido com dois contatos eu **pergunto qual** — nunca chuto. Sem texto, sem telefone ou contato desconhecido eu confesso e ensino a cadastrar. Com o seu **"sim"**, eu abro a **conversa oficial já com a mensagem pronta** e o **senhor aperta enviar lá** — eu não envio sozinho. Sem sim, **zero abertura**; se o navegador falhar, confesso e não juro envio. Diário só com metadado (sem nome, sem texto, sem telefone), e a conversa nunca vai pra cérebro gratuito/de teste: é comando local, antes do cérebro. Negação e conversa comum ("vou mandar whatsapp pra Maria depois", "não manda whatsapp...") **não** viram comando.

**Avisos, silêncio e auto-resposta, honestos:** o **horário de silêncio** é configurável (**"silêncio do whatsapp das 22 às 7"**, padrão 22:00–07:00, atravessa a meia-noite) e as regras de quem importa + teto de avisos respeitam ele. Mas, sem ler sua conta, **não há aviso de mensagem chegando** — as regras ficam prontas, sem fingir aviso. **Auto-resposta segue DESLIGADA por padrão**, só com regra ensinada e aprovada pelo senhor, e mesmo assim não responde ninguém sem leitura. O **interruptor WhatsApp** em Configurações → Agente bloqueia conectar/cadastrar/preparar/confirmar (tela também). No Telegram, tudo isso é **só do senhor**: aprovado barrado também nas frases novas, estranho em silêncio, `/atualizar` primeiro.

**Nemotron, cérebro reserva de código (mesma v7.8.3):** da sua ordem **"Nemotron cérebro reserva código"**, a vaga NVIDIA que já existia (modelo padrão **Nemotron 3 Ultra**, chave só no **cofre local**) virou minha **reserva de código** na escada automática: pedido de código (escrever/corrigir/explicar código ou script, erro de programação, até typo tipo "codgo") tenta **local primeiro, depois a nuvem principal**, e só cai no Nemotron se os anteriores falharem ou estiverem indisponíveis, dentro do **orçamento total de sempre** — conversa comum não muda de caminho e comando local continua local. O **selo** marca "usei o Nemotron (reserva de código)" e o Diário guarda só metadado, sem o seu código. **Sendo honesto:** ele só responde de verdade se a chave da NVIDIA já estiver guardada no cofre local; sem chave, a vaga aparece rotulada **"não configurado/sem chave"** em **Cérebro → Cérebros/Reservas grátis**, sem chamar nada nem fingir resposta — pra configurar, cola a chave da NVIDIA **só aqui na Conversa do Ultron** que eu guardo mascarada e testo na hora, como sempre. Dado sensível (WhatsApp, e-mail, agenda, segredo) **nunca** vai pra essa reserva: ela sai da ordem e o pedido de código vai sem contexto de memória.

Preservado da v7.8.2: baixar as 3 vozes pt-BR oficiais, adicionar voz manualmente verificada, Upload GitHub em repositório vazio + botão abre o repositório, Olho de Deus leve, fila de voz única (uma voz só), Atualizar + versão na Início, papel vivo desativado por padrão (sem retirar), fonte do Menu e do Corpo separadas, aba só "Proteção", TV só via Home Assistant (quarto Philips, sala Roku), galáxia/Rede/Cérebro, olhos/câmera sempre ligados (só "dorme" fecha), pílula, rolagem só na Conversa, 0 QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.8.3** (embaixo do botão Atualizar na Início). Se não for v7.8.3, para aqui e manda print.
2. Diga na Conversa **"conecta o whatsapp"**: tem que abrir o **WhatsApp Web oficial no seu navegador** e meu guia tem que avisar que **só os seus aparelhos são legítimos**. No celular: **WhatsApp → Aparelhos conectados** — confira a lista antes: aparelho **desconhecido/fantasma que não for seu, desconecte lá na hora**; **nunca escaneie QR que outra pessoa mandar**. Depois **Conectar aparelho** e escaneie o QR uma vez. Não me passe senha nem código. (Eu não enxergo nem removo aparelho da conta — essa conferência é sua, Senhor, sem eu fingir verificação.)
3. Volte e diga **"já conectei o whatsapp"**: eu anoto como **declarado pelo senhor, não verificado**. Confira também em **Celular → WhatsApp** o status curto no topo da seção.
4. Cadastre um contato de teste com número fictício primeiro, pra ver o formato: **"cadastra contato whatsapp Teste 21 99999-0000"** — confira que só aparece o **final •••0000**. Depois cadastre o contato de verdade do mesmo jeito.
5. Diga **"manda zap pra Teste: oi, testando"**: confira a prévia com **nome + final mascarado + texto exato** e o "posso mandar?". Diga **"não"** e confira que **nada abriu**.
6. Repita o passo 5 e diga **"sim"**: tem que abrir a **conversa oficial com a mensagem pronta** — confira lá e **aperte enviar o senhor mesmo** (pro número fictício, só confira a tela e feche sem enviar; pro de verdade, envie se quiser).
7. Teste o ambíguo sem medo: cadastre "Maria Silva" e "Maria Souza" (números fictícios) e diga **"manda zap pra Maria: oi"** — eu tenho que **perguntar qual**, sem chutar.
8. Diga **"silêncio do whatsapp das 22 às 7"** e **"status do whatsapp"**: confira o silêncio guardado, a conexão declarada, a **auto-resposta DESLIGADA** e o aviso de que **só os seus aparelhos são legítimos** (também no status curto em **Celular → WhatsApp**), confessando que eu não enxergo nem removo aparelho da conta.
9. Confira o **cérebro reserva de código**: abra **Cérebro → Cérebros** (e **Reservas grátis**) e veja a linha da **NVIDIA — reserva de código (Nemotron)**. Se o senhor já guardou a chave da NVIDIA, ela tem que dizer **configurado/chave salva** (modelo Nemotron); se não guardou, tem que confessar **"não configurado/sem chave"** e ensinar a colar a chave só na Conversa do Ultron — sem fingir que responde. Depois peça um código simples na Conversa (ex.: **"escreve um script em python pra somar dois números"**): o selo tem que mostrar onde resolveu (local primeiro; Nemotron só se os anteriores falharem).
10. Reinicie o Ultron e diga **"status do whatsapp"** de novo: conexão declarada, contatos e silêncio têm que continuar lá.
11. Se algo falhar — navegador não abrir, QR não escanear, prévia errada, botão não aparecer — manda **print** da minha resposta e da tela, Senhor.

Testes feitos aqui (fakes/offscreen, sem rede nem WhatsApp de verdade nesta máquina): lógica **107 verificações** (migração do estado antigo; telefone normalizar/mascarar/inválido; cadastrar duplicado com telefone diferente recusando e troca explícita trocando; preparar ambíguo/sem telefone/sem texto/desconhecido; confirmar sem sim com zero abertura, com sim abrindo a URL oficial exata com telefone em dígitos e texto codificado no link, abridor falhando confessando; conectar abrindo o oficial + guia do QR, já conectei/desconectei com status declarado rotulado; silêncio 23h/3h dentro e 12h fora + pode_avisar respeitando; auto-resposta padrão desligada e regra aprovada honesta; comandos em paráfrases/typos sem roubar negação nem conversa comum; área desligada bloqueando conectar/cadastrar/preparar/confirmar/status/silêncio; Diário só metadado sem nome/texto/telefone; aprovado barrado nas frases novas e `/atualizar` primeiro); smoke Qt offscreen **22 verificações** em instalação falsa (app abre, versão v7.8.3 exibida, 19 telas do menu abertas sem cair, seção Celular → WhatsApp com botões novos de 28 px visíveis, clique abrir com abridor fake + guia, já escaneei mudando o status, cadastrar/preparar/confirmar pela tela com final mascarado, 1 QScrollArea só na Conversa, 0 QComboBox, `/atualizar` primeiro) e screenshot da seção conferido; py_compile nos **146 arquivos .py**; zip aplicado pelo **atualizador da v7.8.2** numa instalação falsa (**8 verificações**: versão virou v7.8.3, `whatsapp_estado.json` com contato fake e cofres preservados, backup só da anterior). Ajuste "phantom legítimo só aparelhos dele" (mesma v7.8.3) retestado com fakes: lógica **28 verificações** (alerta completo no guia e nos status curto/cheio, 1 vez em cada, com a confissão de não enxergar/remover aparelho; conectar ok/falhando com abridor fake; declarar segue não verificado; mandar sem sim com zero abertura e com sim abrindo o link oficial; URL não oficial recusada; nenhuma biblioteca não oficial) e smoke Qt offscreen **18 verificações** da seção Celular → WhatsApp (alerta visível no status, 8 botões de 28 px visíveis em 900×700 e 760×600, 0 QComboBox, 0 QScrollArea nova, guia pelo clique com abridor fake) com screenshot conferido; py_compile nos **146 arquivos .py**. Ajuste "Nemotron cérebro reserva código" (mesma v7.8.3) retestado com fakes: lógica **99 verificações** (detecção de código em paráfrases/typos/Traceback sem roubar conversa comum nem falso amigo tipo código de barras/programa de TV; escada intacta com a vaga NVIDIA virando modelo Nemotron só em código e conversa comum sem mudança; sem chave confessando não configurado no diagnóstico/status com zero rede; com chave fake no cofre respondendo só depois de local/nuvem principal falharem, selo marcando a reserva de código, orçamento total respeitado e Diário só com metadado sem código/chave; WhatsApp/e-mail/agenda/segredo fora da reserva e linhas sensíveis filtradas antes do provedor; WhatsApp intacto: alerta de aparelhos legítimos/fantasma no guia e nos status, preparar com contato+texto exato mascarado, sem sim zero abertura e com sim abrindo o link oficial) e smoke Qt offscreen **14 verificações** das páginas Cérebros/Reservas (vaga rotulada confessando sem chave e configurada com chave fake sem ecoar, botão Nemotron de 28 px, botões visíveis de 28 px, 0 QComboBox, 0 QScrollArea na tela Cérebro, `/atualizar` primeiro, v7.8.3 no LEIA-ME); py_compile em todos os .py. **O QR escaneado, a sessão no seu navegador, a lista de Aparelhos conectados conferida pelo senhor e o envio apertado pelo senhor só o roteiro acima confirma, Senhor.**

---

# Ultron v7.8.2 — Baixar as 3 vozes pt-BR oficiais pra testar (base: v7.8.1)

Senhor, da sua ordem — **"Manda o Ultron baixar as 3 vozes pt-BR oficiais pra eu testar"** — agora, junto do botão **Adicionar voz manualmente** no topo da aba **Ultron → Voz**, tem o botão verde **Baixar as 3 vozes pt-BR oficiais** (28 px, visível em qualquer subpágina), com o estado real do lado: quantas das 3 já estão no PC e quantos MB faltam.

**As 3 são as medium oficiais do Piper**: **Faber** (`pt_BR-faber-medium`), **Cadu** (`pt_BR-cadu-medium`) e **Jeff** (`pt_BR-jeff-medium`), **~63 MB cada**, cada uma com o par **`.onnx` + `.onnx.json`** de mesmo nome, baixadas **uma por vez** da fonte oficial **Hugging Face `rhasspy/piper-voices` (tag v1.0.0)**. O Edresson (low) ficou fora porque o senhor pediu as 3 medium; ele continua baixável sozinho na lista.

**Como funciona, sem fingir:** primeiro clique mostra **o que falta e o total** (ex.: "Baixar Cadu, Jeff (~126 MB no total...)") e pede o segundo clique pra confirmar — sem confirmar, **zero download**. Baixando, a **barra de progresso** da aba Voz mostra a voz da vez e o tamanho ("Baixando Cadu (1 de 2, ~63 MB)... 42%"), com **Cancelar** do lado; tela e olhos não travam. **Voz já instalada e válida eu pulo** (não baixo de novo); par quebrado na minha pasta `voz/` eu baixo de novo, e arquivo fora da minha pasta eu não sobrescrevo. Cada par só entra **depois de conferido**: tamanho, **checksum (sha256) publicado pela fonte oficial**, JSON sendo config do Piper de verdade e idioma português. Falha numa voz não impede as outras, e no fim eu digo quais ficaram prontas e quais não — sem jurar o que não entrou.

**Baixar não troca a voz atual.** As três ficam na lista (Mordomo/Modelos/Catálogo) com **Testar** falando **a mesma frase curta** ("Bom dia, Senhor. Estou à disposição.") pra comparar justo, e **Usar/Salvar** só quando o senhor escolher. Também por comando, sem cérebro: **"manda baixar as 3 vozes pt-BR oficiais pra eu testar"** (e variações) — eu mostro o que falta com o total e só baixo depois do seu **"sim"**. Pelo Telegram só o senhor; aprovado continua barrado. Diário só com metadado (quais vozes, tamanho, fonte), nunca segredo.

Preservado da v7.8.1: adicionar voz manualmente com os dois arquivos verificados e teste falando antes de salvar, Upload GitHub em repositório vazio + botão abre o repositório, Olho de Deus leve, fila de voz única (uma voz só), Atualizar + versão na Início, papel vivo desativado por padrão (sem retirar), fonte do Menu e do Corpo separadas, aba só "Proteção", voz na aba Ultron com catálogo + Testar/Salvar embaixo, TV só via Home Assistant (quarto Philips, sala Roku), galáxia/Rede/Cérebro, chave mascarada/testada/avisa uma por vez, memória só aponta pro cofre, olhos/câmera sempre ligados (só "dorme" fecha), pílula, rolagem só na Conversa, 0 QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.8.2** (embaixo do botão Atualizar na Início). Se não for v7.8.2, para aqui e manda print.
2. Abra **Ultron → Voz**: confira o botão verde **Baixar as 3 vozes pt-BR oficiais** logo abaixo do título, do lado do estado (ex.: "1 de 3 no PC; faltam ~126 MB. Baixar não troca a voz atual."). O **Adicionar voz manualmente** continua no topo.
3. Clique no botão das 3: ele tem que mostrar **quais faltam e o total** e virar **"Confirmar? ~X MB"** — sem baixar nada ainda. Clique de novo pra confirmar.
4. Acompanhe a **barra de progresso**: uma voz por vez, com nome e tamanho. A tela e os olhos seguem livres; **Cancelar** para sem deixar voz pela metade.
5. No fim, confira meu aviso de que as 3 estão prontas (ou quais falharam, se a rede tropeçar). O botão vira **"3 vozes oficiais prontas"** e desabilita.
6. Na lista (Mordomo/Modelos), clique **Testar** em **Faber**, **Cadu** e **Jeff**: mesma frase curta nas três, **sem trocar** a voz atual. Depois **Usar/Salvar** só na que o senhor escolher, e confira o "Em uso".
7. Diga na Conversa **"manda baixar as 3 vozes pt-BR oficiais pra eu testar"**: com as 3 prontas, eu respondo que já estão no PC, sem baixar nada.
8. Reinicie o Ultron: as 3 continuam instaladas e a voz escolhida continua em uso.
9. Se algo falhar — botão não aparece, progresso não anda, voz não testa, erro estranho — manda **print** da aba Voz e da minha resposta, Senhor.

Testes feitos aqui (fakes/offscreen, sem rede nem voz de verdade nesta máquina): lógica **31 verificações** (comandos e variações/typos sem roubar conversa; estado real pulando instalada válida e somando o total que falta; download das que faltam com progresso por voz, falha numa sem impedir as outras, cancelar parando, "disse que baixou mas não criou" não contando como pronta; `baixar_modelo` com fonte fake conferindo checksum da fonte, JSON não-Piper e voz não-português recusados sem instalar, já instalada não rebaixando, par quebrado na pasta `voz/` baixando de novo, sem `.parcial`/`.novo` sobrando, voz ativa intacta); smoke Qt offscreen **17 verificações** da aba Voz (botão das 3 de 28 px visível nas 6 subpáginas junto do manual, estado com total, 1º clique não baixa e mostra "Confirmar? ~126 MB", 2º clique chama o download, 3 prontas desabilita, 0 QScrollArea nova, 0 QComboBox, botões visíveis 28 px) e screenshot conferido; py_compile em todos os arquivos .py; zip aplicado pelo **atualizador da v7.8.1** numa instalação falsa (versão virou v7.8.2, cofres/dados/vozes preservados, backup só da anterior). **O download de verdade da fonte oficial e as vozes falando no seu Mint só o roteiro acima confirma, Senhor.**

---

# Ultron v7.8.1 — Adicionar voz manualmente na aba Voz: peço os dois arquivos, verifico e testo falando antes de salvar (base: v7.7.9)

Senhor, do seu pedido — **"Põe lá na aba voz pra eu adicionar manualmente e peça os dois arquivos ele verifica e vê se pode usar"** — nasceu o botão verde **Adicionar voz manualmente**, no **topo da aba Ultron → Voz** (28 px, visível em qualquer subpágina: Mordomo, Voz, Modelos, Motores, Ouvido ou Catálogo; não precisa caçar). Clicar pede os **dois arquivos da voz Piper, um por vez**: **1 de 2** o modelo **`.onnx`** e **2 de 2** o companheiro **`.onnx.json`** (o segundo seletor já abre na mesma pasta do primeiro). Exemplo de par certo: `pt_BR-faber-medium.onnx` + `pt_BR-faber-medium.onnx.json` — mesmo nome-base, só muda o final.

**Eu verifico antes de salvar qualquer coisa:** extensões certas, mesmo nome-base, arquivos existindo e legíveis, tamanhos razoáveis (modelo minúsculo/vazio ou absurdo e JSON gigante recusam), JSON válido com os campos do Piper (`audio/sample_rate` e `phoneme_id_map` ou `espeak/voice`) e idioma: **voz que não é português e dá pra saber pelo arquivo é recusada com o idioma dito**; se o arquivo não diz o idioma, eu **não invento** — aviso que não deu pra saber e o senhor confere ouvindo. Depois eu **testo falando a frase curta** ("Bom dia, Senhor. Estou à disposição.") com o Piper que já está no PC, pela **fila única (uma voz só)**. **Só salvo se ela falar no teste**: a cópia vai pra pasta de vozes manuais fora do zip (`voz/manuais/` + registro só de metadado), sobrevive a reinício e atualização, e os **arquivos originais ficam onde estão** (copio, não movo). Se faltar arquivo, o par não combinar ou a voz não falar, eu explico curto o que faltou, **não salvo voz quebrada e não apago nem sobrescrevo nenhuma existente**. Sem o Piper no PC eu confesso e peço pra baixar ele primeiro na aba Voz — sem teste falando, sem salvar.

**A voz adicionada aparece primeiro nas listas** (Mordomo, Modelos e Catálogo) com **Testar** (fala sem salvar), **Usar** (salva a escolha; em uso vira "Em uso") e **Remover** (2 cliques, só pra voz manual; **em uso não remove** — troca de voz antes). Modelos ganhou paginação pra lista não estourar a tela. Na Conversa, dizer **"adicionar voz manualmente"** (e variações) abre a aba Voz e aponta o botão; pelo Telegram do senhor eu guio pro PC, aprovado continua barrado e estranho em silêncio. Diário só com metadado (nome/tamanho/idioma da voz, nunca caminho inteiro nem segredo).

Preservado da v7.7.9: Upload GitHub em repositório vazio + botão GitHub abre o repositório, Olho de Deus leve, fila de voz única (uma voz só), Atualizar + versão na Início, papel vivo desativado por padrão (sem retirar), fonte do Menu e do Corpo separadas, aba só "Proteção", voz na aba Ultron com catálogo que baixa + Testar/Salvar embaixo, TV só via Home Assistant (quarto Philips, sala Roku), galáxia/Rede/Cérebro, chave mascarada/testada/avisa uma por vez, memória só aponta pro cofre, olhos/câmera sempre ligados (só "dorme" fecha), pílula, rolagem só na Conversa, 0 QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.8.1** (embaixo do botão Atualizar na Início). Se não for v7.8.1, para aqui e manda print — testar botão novo em versão velha não prova nada.
2. Abra **Ultron → Voz**: confira o botão verde **Adicionar voz manualmente** no topo, do lado do título "Voz e ouvido (só português)".
3. Clique nele: no seletor **"1 de 2"** escolha o arquivo **`.onnx`** da sua voz; no **"2 de 2"** escolha o companheiro **`.onnx.json` de mesmo nome** (ex.: `pt_BR-faber-medium.onnx` + `pt_BR-faber-medium.onnx.json`).
4. Ouça: eu verifico os dois arquivos e **testo a voz falando a frase curta antes de salvar**. Se passar, aviso "Voz … adicionada, Senhor" e ela aparece **primeira na lista** (Mordomo/Modelos/Catálogo) com **Testar, Usar e Remover**.
5. Clique **Testar** nela (fala sem trocar nada) e depois **Usar** pra ficar com ela; confira o "Em uso". Reinicie o Ultron e confira que ela continua na lista e em uso.
6. Teste o erro sem medo: clique **Adicionar voz manualmente** de novo e cancele no segundo seletor, ou escolha um `.onnx.json` de outro nome — eu tenho que explicar o que faltou/não combinou e **não salvar nada**, sem apagar a voz que já está lá.
7. Pra tirar uma manual: troque pra outra voz antes (em uso não remove) e clique **Remover** duas vezes — só ela sai.
8. Se algo falhar — botão não aparece, seletor não abre, voz não fala no teste, erro estranho — manda **print** da aba Voz e da minha resposta, Senhor.

Testes feitos aqui (fakes/offscreen, sem Piper nem voz de verdade nesta máquina): lógica **61 verificações** com arquivos fakes (par bom pt-BR/pt-PT e sem sinal de idioma sem inventar; faltando `.onnx`/`.onnx.json`, arquivo sumido, nome-base diferente nomeando o companheiro certo, extensão errada, JSON inválido, JSON sem `audio/sample_rate` e sem `phoneme_id_map`/`espeak`, não-português recusado pelo JSON e pelo nome, idioma confuso sem inventar, modelo minúsculo/vazio/absurdo e JSON gigante; teste falando que falha não salva, par inválido nem testa, sucesso copia pra `voz/manuais/` com registro só de metadado, duplicada não sobrescreve, manual primeiro em Mordomo/Modelos/Catálogo, usar persiste, remover em uso protege e fora de uso apaga só ela, Remover recusa voz do catálogo, manual com nome do catálogo não duplica linha, par quebrado não aparece como instalada; teste falando de verdade no fluxo com Piper/player fakes — inclusive companheiro em outra pasta via `--config` — Piper falhando não passa, sem Piper confessa e não salva; comandos "adicionar voz manualmente" e variações sem roubar conversa, aprovado barrado no Telegram); smoke Qt offscreen **35 verificações** em instalação falsa (versão v7.8.1 exibida, botão Adicionar voz manualmente 28 px visível no topo da aba Voz, seletores guiados com fakes — cancelar no 1º e no 2º explica o que faltou, par bom adiciona e aparece com Testar/Usar/Remover, telas do menu abertas sem cair, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis 28 px, `/atualizar` primeiro) e screenshot da aba Voz conferido; py_compile nos **146 arquivos .py**; zip aplicado pelo **atualizador da v7.7.9** numa instalação falsa com voz manual e cofres falsos (versão virou v7.8.1, voz manual/registro/cofres/dados preservados, backup só da anterior). **A sua voz de verdade falando no seu Mint só o roteiro acima confirma, Senhor.**

---

# Ultron v7.7.9 — Upload GitHub em repositório vazio + botão GitHub abre o repositório (base: v7.7.8)

Senhor, a falha que o senhor viu no seu PC — **"Não enviei, Senhor: o GitHub respondeu 409."** — tinha causa certa, e não era token nem permissão: seu repositório é **novo e vazio** (nenhum commit ainda), e na API de Git do GitHub ler a branch de um repositório vazio responde **409 "Git Repository is empty"**. A v7.7.8 só plantava o primeiro arquivo se a resposta fosse 404, então ela parava e confessava o 409 cru. Reproduzi a falha aqui com um GitHub fake vazio, palavra por palavra, antes de corrigir.

**1. Repositório vazio agora sobe de ponta a ponta.** Se qualquer passo do envio (ler a branch, blob, árvore ou commit) responder 409 de repositório vazio, eu **planto um LEIA-ME curto pela API de conteúdo** — isso cria o primeiro commit e inicializa o repositório — e **repito o envio inteiro uma vez**: o pacote exato entra no commit seguinte, com o LEIA-ME de verdade no lugar do curto. No sucesso eu confesso o que fiz: "O repositório estava vazio: plantei o primeiro arquivo e o pacote entrou no commit seguinte." Repositório que já tem commits segue o fluxo normal de sempre, sem plantar nada; branch nova num repositório com commits é criada direto com o pacote. **409 por outro motivo** (branch já existe, branch mudou no GitHub, conflito sem causa legível) **não planta nada**: confesso a causa curta em português e não finjo sucesso. Se eu plantar o primeiro arquivo e algo falhar depois, confesso exatamente isso — só o primeiro arquivo entrou, o pacote não foi commitado.

**2. Botão GitHub abre o repositório (pedido novo do senhor).** Com o repositório configurado, clicar no botão **Upload GitHub** da Início **abre seu repositório no navegador padrão** do PC. A URL é montada só do dono/repo que o senhor configurou e que eu validei — **sem token na URL**, e eu não faço rede nenhuma além de abrir o navegador. **Abrir não envia nada**: enviar continua sendo o comando **"upload github"** na Conversa/Telegram, mostrando repositório/arquivos e pedindo seu **"sim"**. Sem repositório configurado, o botão mantém o fluxo de guiar a configuração um por vez. Se o navegador falhar ao abrir, confesso curto e deixo o endereço escrito pra abrir na mão. O botão continua 28 px, com o estado real embaixo ("último upload", "nunca enviado" ou "não configurado").

**Todas as proteções continuam:** sem seu "sim", zero rede; só a lista branca do pacote limpo sobe (cofre, chave, token, senha, memória/galáxia, foto, Diário, conversa, modelo de voz e estado local ficam fora); varredura de padrão de segredo antes do envio barra e confessa só o nome do arquivo; token só no cofre local, nunca ecoado, logado nem guardado fora dele; repositório público para e pede confirmação reforçada; sucesso só com commit + branch confirmados pelo GitHub; Diário só metadado; Telegram só o senhor pede upload, aprovado barrado, estranho em silêncio, `/atualizar` primeiro no menu do bot.

Preservado da v7.7.8: Olho de Deus leve, fila de voz única (uma voz só), Upload GitHub no lugar de Avisos, Atualizar + versão na Início, papel vivo desativado por padrão (sem retirar), fonte do Menu e do Corpo separadas, aba só "Proteção", voz na aba Ultron com catálogo que baixa + Testar/Salvar, TV só via Home Assistant (quarto Philips, sala Roku), descoberta sozinha pausada, ideia pro correio ≠ ler correio, instaladores Linux/Windows, galáxia/Rede/Cérebro, chave mascarada/testada/avisa uma por vez, memória só aponta pro cofre, olhos/câmera sempre ligados (só "dorme" fecha), pílula, rolagem só na Conversa, 0 QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.7.9** (embaixo do botão Atualizar na Início).
2. Com seu repositório já configurado, clique no botão **Upload GitHub** na Início: tem que **abrir seu repositório privado no navegador** (ainda vazio, é normal) e eu confirmo na Conversa que não enviei nada.
3. Na Conversa, diga **"upload github"**: confira o repositório, a branch, o nº de arquivos e o tamanho que eu mostrar — e só então diga **"sim"**.
4. Confira meu aviso de sucesso (commit novo, e o aviso de que o repositório estava vazio e eu plantei o primeiro arquivo). Abra o repositório no navegador de novo (ou clique no botão GitHub): os arquivos do Ultron têm que estar lá, no repositório **privado**.
5. Repita uma vez: diga **"upload github"** de novo, confira e diga **"sim"** — o **segundo upload também tem que funcionar**, agora sem plantar arquivo nenhum, e o estado embaixo do botão vira "último upload: dia/mês hora".
6. Se um dia o repositório não estiver configurado, clicar no botão **guia a configuração um por vez** (criar repositório privado, "configura github seuusuario/ultron", colar o token) — sem abrir navegador nenhum.
7. Se algo falhar — 409 de novo, navegador não abrir, arquivo faltando no repositório — manda **print** da minha resposta e do repositório, Senhor.

Testes feitos aqui (fakes/offscreen, sem GitHub nem Dropbox reais, sem token de verdade): reprodução da causa na v7.7.8 com GitHub fake vazio (mesma frase "o GitHub respondeu 409", nenhum arquivo plantado); lógica **60 verificações** com fakes (repositório vazio 409 inicial → planta pela Contents API → sucesso confirmado com árvore exata da lista branca e LEIA-ME real no lugar do curto; segundo upload no mesmo repositório funciona sem plantar de novo; repositório com commits e branch nova seguem normais; variante branch 404 + blob 409 também inicializa; branch diferente da padrão em repositório vazio planta na padrão e cria a pedida; 409 por outro motivo — já existe, avanço direto, conflito genérico — confessa a causa em português sem plantar nem fingir; plantio recusado e "segue vazio depois de plantar" confessam honesto; sem sim zero rede; varredura barra segredo falso antes de qualquer rede; repositório público para antes de plantar/enviar e só sobe com confirmação reforçada; aprovado barrado e `/atualizar` primeiro; botão GitHub com navegador fake abre a URL certa sem token, falha do navegador confessa com o endereço, sem configurar não abre nada e repo inválido não vira URL); smoke Qt offscreen **26 verificações** em instalação falsa (painel expandido, 11 telas do menu abertas sem cair, v7.7.9 exibida embaixo do Atualizar, botão Upload GitHub 28 px com estado real, clique configurado abrindo o repo no navegador fake, clique sem configurar guiando sem abrir navegador, 13 botões visíveis da Início todos 28 px, 1 QScrollArea só na Conversa, 0 QComboBox, sem HTML em botão, `/atualizar` primeiro) e screenshot da Início conferido; py_compile nos 146 arquivos .py; zip aplicado pelo **atualizador da v7.7.8** numa instalação falsa (versão virou v7.7.9, cofres/dados/estados falsos preservados, backup só da anterior). **O upload de verdade no seu repositório privado e o navegador do seu Mint só o roteiro acima confirma, Senhor.**

---

# Ultron v7.7.8 — Olho de Deus leve + uma voz só + Upload GitHub (base: v7.7.7)

Senhor, três pedidos seus nesta versão.

**1. Olho de Deus leve.** Ideia **surrupiada com crédito do reel do @lucasvictor.ai** (globo 3D com camadas de informação pública) — o senhor escolheu a versão **leve** pro seu PC: nada de globo 3D pesado. No menu da esquerda entrou **Olho de Deus**: mapa 2D esquemático desenhado aqui (não é foto ao vivo) + camadas ligáveis por interruptor (botões de 28 px, paginado, sem rolagem nova), cada uma com **fonte e horário**, sem fingir tempo real. Com fonte pública real e leve: **Clima** (Open-Meteo, Itaguaí), **Radar de chuva** (RainViewer, quadro novo a cada ~10 min — foto recente, não é vídeo ao vivo), **Queimadas** (INPE/BDQueimadas, focos de satélite num raio de 100 km — foco é pixel quente, não área queimada), **Marés** (Open-Meteo Marine, nível do mar do **modelo** na baía de Sepetiba — não é a tábua oficial da DHN nem serve pra navegação), **Satélites** (posição da ISS, wheretheiss.at) e **Câmeras públicas** (só as fontes oficiais que o senhor cadastrou e confirmou; nenhuma cadastrada = confesso e ensino cadastrar). **Raios** e **Trânsito** são camadas conhecidas **ainda não integradas**: a tela confessa e não inventa dado (radar de chuva não é raio). Nada de câmera privada de terceiro, nada de leitor de placa, nada de rastrear pessoa. Busca só ao abrir a tela/ligar a camada ou no **Atualizar** manual, com cache e idade rotulada ("atualizado às HH:MM"); no perfil leve do governador o Olho não busca sozinho — seus olhos/câmera seguem sempre ligados, o Olho degrada antes. Por comando, sem cérebro: "olho de deus", "abre o olho de deus", "liga/desliga a camada raios/queimadas/marés/trânsito/satélites" (paráfrases e typos); ambíguo pergunta sem mexer; aprovado do Telegram barrado, estranho em silêncio. O estado das camadas fica salvo e sobrevive à atualização.

**2. Duas vozes falando — uma só.** A causa: cada caminho falava por conta própria (Piper da conversa, instância nova a cada teste de voz/modelo, thread solta do Edge/Kokoro, fallback) sem trava comum. Agora **toda fala passa por uma fila única serializada**: uma síntese/reprodução por vez, entre motores (Piper/Edge/Kokoro) e origens (Conversa, alerta, briefing/leitura, teste de voz, papel vivo). Conversa nova e teste clicado **interrompem a fala atual de forma limpa** (matando o processo de áudio anterior); aviso espera a vez na fila. Nunca sobrepõe. Restart/atualização não deixa processo de voz órfão falando junto com o novo (encerro o órfão na abertura), e trocar de motor/modelo cala o antigo antes. Se algo falhar, frase curta e honesta, e o Diário só registra o que aconteceu.

**3. Avisos vira Upload GitHub.** Na tela Início, o cartão "sem avisos" virou o botão **Upload GitHub** (28 px, mesmo padrão do Atualizar), com o estado real embaixo em fonte pequena: "último upload: dia/mês hora", "nunca enviado" ou "não configurado" — sem inventar estado. Ele envia meu código-fonte pro seu GitHub, pra você não perder o projeto e poder baixar em outro PC. Seguro e honesto: **só envia com seu "sim" na hora**, depois de mostrar repositório, branch, nº de arquivos e tamanho — sem sim, zero rede. **Nunca sobe segredo**: só a lista branca do pacote limpo (código e material); cofre, chave, token, senha, memória/galáxia, foto, Diário, conversa, modelo de voz e estado local ficam fora, e ainda varro padrão de segredo antes — achou algo suspeito, paro e confesso, não envio. O token do GitHub fica só no cofre local (a memória só aponta, nunca o valor); sem repositório/token configurado, confesso curto e guio um por vez: primeiro "configura github seuusuario/ultron" (recomendo repositório **privado**), depois colar o token aqui na Conversa (já é interceptado, mascarado, guardado e testado — nunca ecoo o valor). Se o repositório configurado for **público**, paro antes de enviar, aviso e peço confirmação reforçada. Sucesso só com confirmação real do GitHub (commit/link); falha confessa a causa curta. Diário só metadado (quando, repo, arquivos). Por comando, sem cérebro: "upload github", "sobe pro github", "manda pro github" — sempre com a confirmação acima; Telegram só o senhor pode pedir, aprovado barrado, estranho em silêncio. **Avisos como função não sumiram**: continuam por conversa, voz, Telegram e briefing — só o cartão da Início mudou, e aviso urgente continua aparecendo na Conversa/pílula.

Preservado da v7.7.7: lateral contida no Dobro, aba só "Proteção", fonte do Menu e do Corpo separadas, botão Atualizar + versão na Início, papel vivo desligado por padrão (sem retirar), voz na aba Ultron com Testar/Salvar, TV só pelo Home Assistant (quarto Philips, sala Roku), descoberta própria pausada, chave colada mascarada/guardada/testada/avisa, memória só aponta pro cofre, olhos sempre ligados (só "dorme" fecha), pílula no topo, `/atualizar` primeiro no Telegram, rolagem só na Conversa, 0 QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.7.8** (embaixo do botão Atualizar na Início).
2. Na Início, confira o botão **Upload GitHub** onde ficava "sem avisos", com o estado embaixo ("não configurado", "nunca enviado" ou o último upload). Confira também Atualizar + v7.7.8 e tarefas pendentes intactos.
3. No menu da esquerda, clique **Olho de Deus**: mapa 2D leve, camadas Clima e Radar ligadas com fonte e horário ("atualizado às HH:MM"), nada travando. Use **Próxima/Anterior** pra ver as outras camadas.
4. Ligue **Queimadas**, **Marés** e **Satélites** nos interruptores: cada uma busca e mostra fonte + horário (ou confessa se a rede/fonte falhar). Ligue **Raios** e **Trânsito**: elas confessam "ainda não integrada", sem inventar dado. Em **Câmeras públicas**, sem fonte cadastrada, eu confesso e ensino cadastrar.
5. Diga **"abre o olho de deus"**, depois **"desliga a camada radar"** e **"liga a camada queimadas"**: a tela e os interruptores acompanham, e a escolha continua depois de fechar e abrir o Ultron.
6. **Uma voz só**: peça uma resposta falada e, no meio da fala, clique **Testar** na voz (aba Ultron > Voz) — ou mande outra mensagem seguida. Tem que sair **uma voz só**: a nova corta a anterior limpo ou espera a vez, nunca duas juntas. Repita provocando duas falas seguidas (alerta + conversa, teste + conversa).
7. Troque de motor/modelo de voz com uma fala tocando: a voz antiga para, não fica falando em paralelo.
8. **Upload GitHub**: clique no botão (ou diga "upload github"). Se faltar configurar, eu guio um por vez: crie um repositório **privado** no GitHub, diga "configura github seuusuario/ultron", crie um token com permissão de conteúdo desse repositório e cole aqui na Conversa (guardo mascarado e testo, sem ecoar). Depois peça o upload de novo: confira repositório, branch, nº de arquivos e tamanho que eu mostrar, e só então diga **"sim"**. Confira no GitHub se o código subiu (commit novo). Se o repositório for público, eu paro e peço confirmação reforçada — confira esse aviso.
9. Confira que avisos continuam chegando pela Conversa/Telegram normalmente (o cartão saiu, a função não).
10. Se algo falhar, cortar ou falar dobrado, manda print (e me diz qual passo), Senhor.

Testes feitos aqui (fakes/offscreen, sem rede, GitHub nem Dropbox reais): lógica 47 verificações com fakes (comandos/paráfrases/typos do Olho e do Upload sem roubar conversa comum; camada liga/desliga persiste; clima/radar/queimadas/marés/ISS com fonte fake e horário, raios/trânsito/câmeras sem fonte confessando sem fingir, cache com idade; Upload: sem sim zero rede, exclusões corretas, varredura barra segredo falso, sem token confessa e guia, sucesso fake confirma com commit, falha fake confessa, repositório público para e pede reforço, aprovado barrado e /atualizar primeiro; voz: fila serializa origens diferentes, urgente/teste corta a fala atual limpo sem sobrepor, Edge+Kokoro simultâneos com fakes = uma voz por vez, duas instâncias Piper serializadas) + órfão de TTS encerrado sem tocar em player inocente; smoke Qt offscreen 29 verificações em instalação falsa (versão v7.7.8 exibida, botão Upload GitHub 28 px com estado real, menu Olho de Deus, 13 telas abertas sem cair, Olho com 8 camadas paginadas e interruptor persistindo, comando 'abre o olho de deus' abrindo a tela, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis 28 px, /atualizar primeiro); screenshots conferidos da Início e do Olho de Deus; py_compile nos 146 arquivos .py; zip aplicado pelo atualizador da v7.7.7 numa instalação falsa (versão virou v7.7.8, cofres/dados/estado das camadas e do GitHub falsos preservados, backup só da anterior). Ainda falta o seu teste no Mint de verdade, Senhor — fonte real, sua voz no seu PC e seu repositório só você confirma.

---

# Ultron v7.7.7 — Lateral contida no Dobro + aba só "Proteção" + fonte do Menu e do Corpo separadas (base: v7.7.6)

Senhor, sua ordem do print: **"o dobro não era pra bugar assim a lateral devia não crescer tanto a aba proteção com rosto deixe escrito so proteção vamos ver se melhora e quando mudar o tamanho da fonte mude separadamente faça duas sessões uma editavel do menu apenas e outra pra fonte e tamanho do corpo ou restante"**. Feito os três.

**1. Lateral não cresce tanto.** O bug era meu: no Dobro, a largura da lateral seguia o item mais longo ("Proteção com rosto" em 22 px) e chegava a ~294 px, comendo o painel. Agora a largura é **contida, com teto fixo por modo: Normal 185 px, Grande 195 px, Dobro 205 px** — só um leve aumento sobre o Normal de sempre, bem menor que os ~294 px da v7.7.6. A fonte do menu continua Normal 11 px / Grande 16 px / **Dobro 22 px**, com padding enxuto e altura do item acompanhando: nenhum item corta (conferido item a item nos 3 modos, incluindo "Proteção" e o botão "Configurações" inteiro embaixo). Se um modelo de fonte muito largo um dia não couber, o nome elide com "..." e o nome inteiro fica no tooltip — nunca corta seco.

**2. Aba só "Proteção".** No menu da esquerda está escrito só **Proteção**, e o título da tela também é só **Proteção**. O comando antigo **"proteção com rosto"** continua abrindo a mesma tela (e "abre a proteção" também), com o destaque no item novo.

**3. Duas seções separadas na Aparência.** Em **Configurações > Aparência** agora tem **"1) Menu (só esquerda)"** — modelo da fonte do menu + tamanho Normal/Grande/Dobro, que mexem **só** no menu da esquerda — e **"2) Corpo / restante (só painel)"** — modelo da fonte do corpo + tamanho em px, que mexem **só** no restante do painel. Mudar uma **não** muda a outra (testado nos dois sentidos, modelo e tamanho). Cada escolha fica salva separada e sobrevive à atualização e ao reinício. Migração sem perder nada: sua fonte/tamanho antigos viraram o **corpo** (e o modelo inicial do menu, que era o mesmo), e o modo antigo do menu (Dobro) continuou sendo o tamanho do menu. Detalhe honesto: o tamanho do menu não deriva mais do tamanho do corpo — Dobro é sempre 22 px, mesmo se o corpo estiver em 18 ou 20 px, pra lateral nunca mais estourar.

Preservado da v7.7.6: botão **Atualizar** na Início com a **versão embaixo**, papel vivo **desligado por padrão** (sem retirar), voz com Testar/Salvar visível, TV só pelo assistente da casa, olhos sempre ligados (só "dorme" fecha), `/atualizar` primeiro no Telegram, rolagem só na Conversa, sem QComboBox, botões de 28 px, "Senhor".

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.7.7** (embaixo do botão Atualizar na Início).
2. Confira a lateral no **Dobro**: fonte grande e legível, lateral contida (não come o painel), item escrito só **Proteção**, "Configurações" inteiro embaixo, nada cortado.
3. Diga **"proteção com rosto"** e depois **"abre a proteção"**: os dois abrem a tela **Proteção**.
4. Em **Configurações > Aparência**, confira as duas seções: **1) Menu (só esquerda)** e **2) Corpo / restante (só painel)**.
5. Na seção **Menu**, troque o tamanho entre Normal / Grande / Dobro e o modelo da fonte: **só a lateral muda**, o painel fica igual. Confira a lateral contida nos três.
6. Na seção **Corpo / restante**, troque o modelo e o tamanho (px): **só o painel muda**, o menu fica igualzinho (mesma fonte, mesmo tamanho, mesma largura).
7. Feche e abra o Ultron: as duas escolhas continuam como você deixou, cada uma na sua seção.
8. Se algo falhar ou cortar, manda print, Senhor.

Testes feitos aqui (fakes/offscreen, sem rede nem Dropbox reais): reprodução da causa na v7.7.6 (lateral do Dobro pela métrica do item mais longo, ~294 px); smoke Qt offscreen **73 verificações** em instalação falsa com memória antiga (migração fonte/tamanho antigos → corpo e modelo inicial do menu, modo Dobro mantido, menu 22 px fixo mesmo com corpo 15 px; lateral medida **185/195/205 px** em Normal/Grande/Dobro, nenhum item cortado nos 3 modos, "Proteção" e "Configurações" inteiros; Aparência com as duas seções, mudar corpo modelo+tamanho não muda o menu e mudar menu modelo+tamanho não muda o corpo, persistência separada conferida no arquivo; 18 telas abertas/redirecionadas sem cair, título só "Proteção", comando antigo "proteção com rosto" e "abre a proteção" abrindo a tela, Atualizar+versão v7.7.7 na Início, papel desligado padrão, `/atualizar` primeiro, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis 28 px); screenshot conferido da Início (lateral contida no Dobro) e da Aparência (duas seções, sem cortar com corpo em 18 px); restart falso com escolhas distintas salvas (corpo Noto Sans 17 px × menu Liberation Sans Grande) voltando cada uma no seu lugar, e fonte ausente só no corpo voltando ao padrão sem derrubar o menu; py_compile nos 142 arquivos .py; zip aplicado pelo **atualizador da v7.7.6** numa instalação falsa (versão virou v7.7.7, memória com a escolha de fonte antiga, cofres/dados/rosto falsos preservados, backup só da anterior). Ainda falta o seu teste no Mint de verdade, Senhor — fonte real do seu PC e o tamanho real do seu painel só você confirma.

---
# Ultron v7.7.6 — Lembretes vira Atualizar + versão embaixo + papel desativado padrão + fonte do menu em dobro + modelos de fonte (base: v7.7.5)

Senhor, suas cinco ordens: **"Lembretes vira Atualizar"**, **"Versão embaixo Atualizar"**, **"Papel desativado padrão, não retirar"**, **"Fonte menu esquerda dobro, opção Aparência"** e **"Modelos fonte Aparência"**. Feitas as cinco.

**1. Lembretes vira Atualizar.** Na tela Início, onde ficava o cartão "0 lembretes", agora tem o botão verde **Atualizar** (28 px, mesmo lugar, primeiro cartão, ao lado de "tarefas pendentes" e "sem avisos"). Clicar dispara a atualização de verdade, o mesmo caminho do `/atualizar` do Telegram e do botão Atualizar do papel vivo: confere o correio, baixa o zip só se for mais novo, valida, aplica preservando seus dados e cofres, reinicia e confirma curto — "Atualizei pra vX, Senhor", "Já está na última, Senhor" ou o erro com a causa. O botão mostra "Conferindo... / Baixando... / Aplicando..." sem travar a tela nem os olhos. Zip inválido, igual ou mais velho é recusado sem mexer em nada, e o backup continua sendo só o da versão anterior. Lembrete não sumiu como função: "me lembra de..." e "mostra meus lembretes" por conversa, voz e Telegram continuam igual, e aviso de vencimento segue pelo canal de sempre — só saiu o cartão visual. O comando solto **"atualiza"** (e "atualizar", "pode atualizar", até com erro de digitação tipo "atualisa o ultron") agora também atualiza sem cérebro; "atualiza o pc" e "atualiza a lista" continuam não sendo comigo. Aprovado do Telegram continua barrado em atualizar, estranho continua no silêncio.

**2. Versão embaixo do Atualizar.** Logo abaixo do botão, texto pequeno com a versão real instalada, ex. "v7.7.6" — a mesma fonte da área Atualizar o Ultron. Depois de uma atualização aplicada, o texto muda sozinho pra versão nova, sem fechar e abrir. Se houver zip mais novo **validado** no correio local, mostra curto "v7.7.6 · nova: v7.7.7"; zip quebrado não anuncia nada, nunca é chute.

**3. Papel desativado padrão, não retirar.** O papel de parede vivo continua inteiro — aba Ultron > Papel vivo, interruptor, botões, núcleo, cores, varredura — mas nasce **desligado**: instalação nova e atualização sem escolha explícita salva = sem HUD/botões na área de trabalho, sem controlador criado, sem gastar CPU/rede. Honestidade, Senhor: nas versões anteriores a varredura inicial gravava "ligado" sozinha, sem você escolher; esse registro antigo sem marca de escolha conta como padrão de fábrica, não como ordem sua, então migra desligado. Se você ligar no interruptor ou disser "liga papel vivo", a escolha fica marcada como sua e sobrevive às próximas atualizações. Ligar/desligar é imediato, desligar some sem resíduo, e o estado confessa: "Papel vivo desligado, Senhor. Liga na aba Ultron quando quiser." O Diário registra liga/desliga, nunca finge ligado.

**4. Fonte do menu esquerda em dobro.** O menu da esquerda (Início, Conversa, Memória, Música, Meu PC, Ultron, Proteção com rosto, Celular, Notícias, Casa, Configurações) nasce com a fonte em **dobro** (22 px no tamanho padrão) e o menu alarga sozinho pra caber sem cortar — o conteúdo encolhe um pouco e o cartão do mapa/tempo acompanha a largura sem cortar o tempo. Em **Configurações > Aparência** tem "Fonte do menu: Normal / Grande / Dobro" (botões de 28 px), troca na hora e fica salvo na atualização. Também por comando: "fonte do menu maior", "letra do menu menor", "fonte do menu dobro" — sem cérebro.

**5. Modelos de fonte na Aparência.** Em Configurações > Aparência, "Modelo da fonte (só as deste PC)": botões com as fontes que **já existem no seu sistema** (descobertas com QFontDatabase — padrão do sistema, DejaVu Sans, Liberation Sans, Noto Sans, Ubuntu se houver), cada nome escrito na própria fonte como prévia. Troca na hora, fica salva na atualização, e vale pro painel todo e pro menu da esquerda. Nada é baixado de terceiro. Se a fonte salva não existir neste PC (ex. "Segoe UI" salva de antes e ausente no Mint), volto pra padrão do sistema e confesso uma vez na Conversa — sem quebrar layout.

Preservado da v7.7.5: catálogo de voz baixa de verdade + Testar/Salvar visível embaixo, TV só pelo Home Assistant (quarto Philips, sala Roku), descoberta própria pausada, mandar ideia pro correio ≠ ler correio, instaladores Linux/Windows, galáxia, chave colada mascarada/testada/avisa, memória só aponta pro cofre, olhos sempre ligados (só "dorme" fecha), pílula sempre viva, `/atualizar` primeiro no Telegram, rolagem só na Conversa, sem QComboBox, botões de 28 px.

## Roteiro de teste no seu PC, Senhor

1. Confira que a versão exibida é **v7.7.6**.
2. Na tela Início, confira o botão **Atualizar** no lugar onde ficava Lembretes, com **v7.7.6 escrito logo embaixo dele**, e os cartões de tarefas/avisos e os atalhos Instalar intactos.
3. Clique em **Atualizar**: o botão mostra "Conferindo..." e eu confirmo na Conversa "Já está na última, Senhor" (ou atualizo de verdade e reinicio, se houver versão nova no correio). Volte ao Início e confira a versão embaixo do botão.
4. Diga "me lembra de comprar ração" e depois "mostra meus lembretes": lembrete continua funcionando sem o cartão.
5. Confira o papel vivo **desligado** ao abrir, sem botões na área de trabalho. Se quiser, ligue em **aba Ultron > Papel vivo** (ou diga "liga papel vivo"), veja aparecer na hora; desligue e veja sumir sem resíduo.
6. Confira o menu da esquerda grande, legível, com todos os itens clicáveis e nada cortado.
7. Em **Configurações > Aparência**, troque a Fonte do menu entre Normal / Grande / Dobro e veja mudar na hora.
8. Na mesma Aparência, troque o **modelo da fonte** (nome escrito na própria fonte) e veja o menu e o painel acompanharem na hora.
9. Se a fonte antiga não existir no seu PC, eu confesso uma vez na Conversa e volto pra padrão do sistema.
10. Se algo falhar, manda print, Senhor.

Testes feitos aqui (fakes/offscreen, sem rede nem Dropbox reais): reprodução antes na v7.7.5 (cartão "0 lembretes", sem botão Atualizar, "atualiza" solto não reconhecido); lógica 74 verificações (paráfrases/typos de atualizar e fonte do menu, não-roubo de PC/lista/mapa, aprovado barrado, `/atualizar` primeiro, lembrete continua, papel padrão desligado/migração/escolha explícita, atualizar sem nova/igual/inválido/válido preservando dados e cofre falsos, erro de correio confessado sem afirmar "última"); smoke Qt 84 verificações em painéis 1100×800, 840×540 e 640×500 (Atualizar+versão no lugar, clique sem nova, "nova:" só com zip validado, inválido recusa, menu Dobro sem cortar, Aparência modelos/prévia/trocas persistem, fonte ausente volta ao padrão confessando, papel liga/desliga/comando, atualização fake muda a versão embaixo pra v7.7.7 sem fechar); screenshot conferido do Início e da Aparência; py_compile nos 142 arquivos .py; atualizador da v7.7.5 aplicando este zip em instalação falsa preservando escolhas de fonte/papel e cofre falso, com backup só da anterior. Ainda falta o seu teste no Mint de verdade, Senhor — fonte real do seu PC e tamanhos reais de painel só você confirma.

---
# Ultron v7.7.5 — Catálogo de voz baixa de verdade + Testar/Salvar visível embaixo (base: v7.7.4)

Senhor, suas ordens: **"Catálogo voz baixar de verdade"** e **"Testar/Salvar visível embaixo"**. Feito os dois. Antes, a subpágina Catálogo era só lista com botão "Não integrado" desativado, fonte sem https, sem checksum, sem comando por nome — e baixar aceitava até arquivo errado sem conferir. Agora baixa de verdade, conferido, ou confessa.

## Catálogo que baixa de verdade (aba Ultron > Voz > Catálogo)

- **10 vozes pt-BR que baixam**: Piper **Faber, Cadu, Jeff, Edresson** (masculinas, ~63 MB cada, fonte oficial Hugging Face `rhasspy/piper-voices`); Edge **Antonio** (masculina), **Francisca** e **Thalita Multi** (femininas, nuvem — o texto sai do PC; ambiente ~35 MB, a voz não tem arquivo); Kokoro **Alex, Santa** (masculinas) e **Dora** (feminina), local pesado ~550 MB no total (modelos oficiais 326+28 MB + ambiente; o número antigo de ~700 MB estava errado). A **ThalitaNeural saiu**: o serviço aposentou essa voz, ficou a Thalita Multi. Piper pt-BR oficial só tem masculinas — feminina local é a Dora, feminina leve é Edge.
- **Cada voz mostra** nome, masculino/feminino, motor, tamanho antes de baixar, estado (instalada/não instalada/em uso) e os botões de 28 px **Baixar, Desinstalar, Testar, Usar** — na Catálogo, na Mordomo, em Modelos e em Motores.
- **Baixar pede o seu sim**: primeiro clique mostra o tamanho, segundo confirma — sem isso, zero download. Baixa em segundo plano com barra de progresso e Cancelar, sem travar a tela nem os olhos, **só da fonte oficial https**, conferindo **tamanho e sha256 que a fonte publica**. Checksum errado, corte no meio ou rede fora: apaga o parcial, confessa a causa curta e **nada finge instalada**. Os arquivos só entram juntos depois de conferidos, na pasta de vozes fora do zip (sobrevive à atualização). Nada baixa sozinho; voz já no PC é descoberta antes.
- **Desinstalar apaga só aquela voz/motor** (2 cliques) — e **voz/motor em uso não desinstala**: eu aviso "está em uso, troca antes". Voz que já era do PC eu não apago.
- **Fora do catálogo = indisponível com motivo**, sem botão Baixar fingindo: XTTS/Chatterbox/F5/Bark (pesados demais), MMS (português não pt-BR, licença CC-BY-NC), eSpeak NG (robótica, instala pelo sistema), sherpa-onnx/Piper1 (motor/fork — as vozes já estão no catálogo), MeloTTS/StyleTTS2 (sem português). Fonte https oficial em cada um.
- **Por comando, sem cérebro**: "baixa a voz Dora", "testa a voz Faber", "usa a Thalita", "desinstala a voz Cadu" (paráfrases e typos: "baxa a voz Ederson"). Baixar/desinstalar por chat pede o sim com o tamanho ("Baixo Kokoro Dora (~550 MB, fonte oficial), Senhor? Diz 'sim'"); ambíguo ("baixa a voz feminina") pergunta qual. Aprovado do Telegram barrado em baixar/desinstalar/usar/testar; estranho em silêncio. Diário registra o que baixou/apagou de verdade (e a falha), sem segredo.

## Testar/Salvar sempre visível embaixo

- Rodapé **fixo** da página de voz: **Testar** e **Salvar** (28 px) sempre embaixo, visíveis em qualquer tamanho de painel — o catálogo pagina/encolhe, o rodapé fica; rolagem continua só na Conversa.
- **Testar** fala a frase padrão ("Bom dia, Senhor. Estou à disposição.") sem salvar nada: testa o ajuste pendente, a última voz testada ou a em uso.
- **Salvar** grava a escolha (última voz testada) e/ou tom/pausa/velocidade pendentes e confirma curto: **"Voz salva, Senhor."** Sem nada pendente, Salvar fica desabilitado e o rótulo ao lado diz "Nada pendente, Senhor" — sem fingir.

Tudo da v7.7.4 preservado: TV só pelo assistente da casa (quarto Philips, sala Roku), descoberta própria pausada, ideia pro correio ≠ ler, instaladores Linux/Windows, galáxia, papel vivo, chave mascarada/testada/avisa, memória só aponta pro cofre, olhos sempre ligados (só "dorme"), pílula, `/atualizar` primeiro, rolagem só na Conversa, botões 28 px, "Senhor".

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.7.5.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.7.5** na aba **Ultron** antes do resto.
2. **Rodapé embaixo**: abre **Ultron > Voz** e confere **Testar** e **Salvar** fixos embaixo da página. Clica **Testar** — tem que falar "Bom dia, Senhor. Estou à disposição." sem trocar a voz. Sem nada pendente, **Salvar** fica desabilitado com "Nada pendente, Senhor" ao lado.
3. **Catálogo**: em **Ultron > Voz > Catálogo**, confere as vozes com masculino/feminino, motor, tamanho, estado e **Baixar/Desinstalar/Testar/Usar** em cada uma. Passa as páginas até os **Indisponível** (sem botão Baixar).
4. **Baixar uma voz pequena de verdade**: escolhe uma Piper que você não tem (ex.: **Cadu**, ~63 MB), clica **Baixar**, confere o tamanho e clica **Confirmar** — acompanha a barra até o fim e meu aviso "baixado e conferido". Sem o segundo clique, nada baixa.
5. **Testar e Salvar**: clica **Testar** na voz baixada (fala a frase, não troca nada), depois **Salvar** embaixo (ou **Usar** na linha) — confirmo "Voz salva, Senhor" e ela vira a em uso.
6. **Desinstalar outra**: desinstala uma voz que **não** está em uso (2 cliques) e confere que só ela saiu. Tenta desinstalar a que está em uso: tem que barrar com "está em uso, troca antes".
7. **Por comando**: diz **"testa a voz Faber"** e **"baixa a voz Dora"** — no baixar eu peço o sim com o tamanho (~550 MB, pesada); diz **"não"** pra não baixar o Kokoro agora, ou "sim" se quiser mesmo.
8. Se qualquer passo falhar — **baixar não baixar, Testar/Salvar sumir embaixo, ou eu fingir instalada** — manda **print** da tela/resposta. Download real da fonte oficial só o seu PC confirma.

Testes feitos aqui, só com fakes/offscreen (sem baixar modelo pesado nem tocar seu Mint): **reprodução na v7.7.4** (catálogo 10 itens "não integrado", 10/10 fontes sem https, comando por nome inexistente, download aceitando arquivo lixo sem checksum, desinstalar em uso trocando sozinho); **lógica 59 verificações** (catálogo 10 vozes com fonte https/tamanho/gênero/motor, servidor HTTP local fake: download completo instala e libera usar, checksum errado apaga parcial e confessa, corte/rede/cancelar confessam sem fingir instalada, desinstalar só a escolhida e protege a em uso no modelo e no motor, Kokoro/Edge fake instalam, XTTS indisponível, comandos por nome com paráfrases/typos sem roubar conversa, ambíguo pergunta, aprovado barrado e TV segue liberada pra ele); **entalho 14 verificações** (sem sim = zero download, "não" cancela, "sim" baixa, diário do que baixou e da falha, Salvar do rodapé grava escolha/ajuste e confirma "Voz salva, Senhor", sem mudança confessa, Testar do rodapé não salva); **smoke offscreen 56 verificações** na página de voz em 4 tamanhos de painel (1100×800 a 640×500: Testar/Salvar visíveis dentro da janela, 28 px, clicáveis, catálogo grande não empurra o rodapé, 4 botões por voz, indisponível sem Baixar, sem rolagem/QComboBox na voz) e **19 na janela real** (v7.7.5 exibida, `/atualizar` primeiro, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis 28 px, rodapé dentro do painel 840×540); py_compile nos 142 .py; zip aplicado pelo **atualizador da v7.7.4** numa instalação falsa (versão virou v7.7.5, dados/cofres/vozes falsas preservados, backup só da anterior). **Download real da fonte oficial e o som no seu PC só o roteiro acima confirma.**

---

# Ultron v7.7.4 — TV só pelo assistente da casa (quarto Philips, sala Roku), descoberta própria pausada, ideia pro correio ≠ ler correio (base: v7.7.3)

Senhor, suas ordens: **"TV só HA/casa, sem direto"**, **"Roku HA sala, YouTube quarto/sala"**, **"Pausar descoberta sozinha, usar HA"** e **"Mandar ideia correio ≠ ler correio"**. Feito os quatro, sem caminho direto escondido.

## TV só pelo assistente da casa, dois destinos

- **Quarto = Philips TV Quarto** (a entidade certa entre as duplicadas: a que responde/está ligada e anuncia o app; a Samsung LED43 nunca entra por engano, só se o senhor pedir ela pelo nome). **Sala = Roku** no assistente da casa. Se o Roku ainda não estiver adicionado lá, eu confesso curto e guio: **Configurações > Dispositivos > Adicionar > Roku** no assistente da casa — sem fingir que controlo a sala.
- **Sem direto**: nada de pareamento, código de 6 dígitos, IP/porta ou comando direto pra TV/Roku. A tela **Casa > TVs** mostra os dois destinos com estado real e apps anunciados pelo assistente da casa, botões de 28 px (Ligar/Desligar/Vol −/Vol +/YouTube por destino). Dados antigos de pareamento não foram apagados — só não são mais usados.
- **App só pelo anunciado**: YouTube/Netflix/etc. abrem só pelo caminho que o assistente da casa anuncia naquela entidade (source/app anunciado; sem chutar source e tomar erro 400). Ligo pelo assistente se precisar, espero ficar disponível e **confirmo pelo estado/source relido** antes de dizer que abriu. Volume/mudo/play/pause só com feature anunciada.
- **Destino na frase**: "abre o youtube no quarto", "abre o youtube na sala", "youtube no roku", "liga a tv da sala", "volume da sala/quarto". Sem destino ("abre o youtube na tv"): uso o último destino ou o padrão quarto e **digo onde abri**. Ambiguidade real nova: pergunto "Quarto ou sala, Senhor?" uma vez e lembro a escolha. Apelido ensina: "isso é a tv da sala" / "esse é o roku" / "essa é a philips do quarto" liga a entidade ao destino e persiste.
- **Falha confessa**: assistente fora do ar, sem token, entidade ausente ou app não anunciado = causa curta + próximo passo, erro sanitizado no correio/Diário, **sem cair pra direto nem abrir YouTube na Música/PC**. Print da TV não dá mais (só pelo assistente não há captura); print do PC segue normal.
- Aprovado pode usar quarto/sala; configuração/token/integração só o senhor; estranho em silêncio.

## Descoberta própria pausada, quem descobre é o HA

- Eu **não procuro aparelho sozinho** (nada de varredura de rede/Wi-Fi/DLNA/mDNS por conta própria, nada de anunciar aparelho novo descoberto por mim). Quem descobre é o assistente da casa; eu só **leio** o que ele já tem — entidade nova dele eu aprendo e anuncio 1x como "o assistente da casa achou X".
- Interruptor claro na **Casa** ("Descoberta própria: pausada") e no Diário; retomar pede confirmação (segundo toque / "sim") e só escuta o que o aparelho anuncia na rede de casa. Comandos locais: "pausa a descoberta", "volta a descobrir", "o que o assistente da casa conhece?". Pausa persiste na atualização e economiza rede/CPU. Aprovado não pausa/retoma nem configura.

## Mandar ideia pro correio ≠ ler o correio

- **Mandar**: "manda essa ideia pro correio: …", "manda pro correio que …", "anota pro correio …", "deixa no correio …" grava `ideia-AAAAMMDD-HHMMSS.md` com data/hora e o **texto exato** do senhor no /Ultron-Correio e só confirmo "Mandei pro correio, Senhor" **depois** do upload confirmado. Dropbox falhou: confesso e guardo local pendente pra próxima conferência, sem fingir. Ideia com cara de chave/token/senha é **recusada sem gravar nada** — segredo cola na Conversa do PC/cofre, nunca no correio.
- **Ler**: "lê o correio", "tem carta?", "o que chegou no correio?", "verifica o correio" só lê/lista, nunca manda nada. **"Correio" sozinho**: pergunto "Mandar ou ler, Senhor?" sem executar nenhum dos dois.
- Ideia não apaga zip/carta/log/diário nem foto (retenção de 5 continua só pra foto/print); "manda a foto pro correio" e "manda o print pro correio" seguem como antes. Diário registra que mandou ideia, sem copiar o texto. Telegram só-dono manda ideia; aprovado barrado, estranho silêncio.

Tudo da v7.7.3 preservado: botões Instalar em outro PC/Windows na Início, instaladores um-sim, galáxia nova padrão, papel vivo, voz na aba Ultron, chave colada mascarada/testada/avisa, memória só aponta pro cofre, olhos sempre ligados (só "dorme"), pílula, `/atualizar` primeiro, rolagem só na Conversa, botões 28 px, "Senhor".

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.7.4.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.7.4** na aba **Ultron** antes do resto.
2. **Casa > TVs**: confere **Quarto — Philips** e **Sala — Roku** com estado/apps anunciados e **"Descoberta própria: pausada"**. Sem campo de código/IP.
3. **YouTube no quarto**: diz **"abre o youtube no quarto"** — tem que abrir na Philips e eu confirmo que conferi no assistente da casa. A Música do PC não pode abrir.
4. **YouTube na sala**: diz **"abre o youtube na sala"** (ou "youtube no roku"). Se o Roku ainda não estiver no assistente da casa, eu confesso e guio adicionar (Configurações > Dispositivos > Adicionar > Roku) — sem abrir no quarto/Samsung/PC.
5. **Sem destino**: diz **"abre o youtube na tv"** e confere onde eu digo que abri (último destino ou quarto).
6. **Volume/mudo**: "aumenta o volume da sala", "volume do quarto mais alto" — só mexe se o assistente anunciar a feature; senão confesso curto.
7. **Assistente fora**: desliga o servidor da casa (ou tira da rede) e pede "abre o youtube no quarto" — tem que confessar curto ("Assistente da casa não respondeu…"), sem fallback direto e sem abrir na Música. Liga de volta depois.
8. **Descoberta**: diz **"o que o assistente da casa conhece?"** e **"pausa a descoberta"**. Opcional: "volta a descobrir" só retoma depois do seu "sim" — depois pausa de novo.
9. **Ideia ≠ ler**: diz **"manda essa ideia pro correio: testar o satélite no quarto"** — confirmo só depois de mandar. Depois **"lê o correio"** / "tem carta?" só lê. Diz só **"correio"** — eu pergunto "Mandar ou ler, Senhor?".
10. Se qualquer passo falhar, manda **print** da minha resposta/tela e diz o destino (quarto/sala) — Philips/Roku/HA reais só o seu PC confirma.

Testes feitos aqui, só com fakes/offscreen (sem Philips/Roku/HA/Dropbox/Mint reais): **reprodução antes** (v7.7.3 abria app por caminho direto sem chamar o HA; "manda pro correio" caía em conferir cartas); **lógica 60 verificações** (fake direto que falha se tocado — nenhum comando de TV/descoberta pausada tocou nele; YouTube quarto/sala anunciado abre e confirma, duplicada escolhe a certa e nunca a Samsung, Samsung só pelo nome, Roku ausente confessa+guia sem abrir outro destino, app não anunciado não chama serviço nem toma 400, play_media só anunciado, TV desligada liga pelo HA e abre, volume/mudo/pause só com feature, HA fora/sem token confessa com relatório sanitizado, sem destino usa último/padrão e anuncia, ambiguidade pergunta 1x, entidade ensinada por apelido, apps do source list, paráfrases/typos sem roubar conversa, descoberta pausada não escaneia e leitura do HA aprende entidade nova anunciando 1x, retomar só com confirmação e pausa persiste, ideia grava .md com texto exato e confirma, upload falho fica pendente honesto, ideia com segredo falso recusada com grep do valor = 0, ler/ambíguo separados, aprovado usa TV mas não configura/descoberta/ideia); **smoke offscreen** (telas/menus, Casa > TVs quarto/sala, descoberta pausada visível, Início com botões instalar, galáxia padrão, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis 28 px, v7.7.4 exibida, `/atualizar` primeiro); py_compile em todos os .py; zip aplicado pelo **atualizador da v7.7.3** numa instalação falsa (versão virou v7.7.4, dados/cofres/config falsos preservados, backup só da anterior). **Não testado na Philips/Roku/HA/Mint reais** — o roteiro acima é a confirmação que falta.

---

# Ultron v7.7.3 — Instalar em outro PC (Linux) e no Windows, um clique instala tudo + galáxia de verdade (base: v7.7.2)

Senhor, suas ordens do print da tela Início: **"Instalar Linux"** no lugar de "Que horas são", **"Instalar Windows"** no lugar de "Toca Spotify", **"Clicar instalar tudo necessário rodar"** e **"Grafo galáxia não mudou — corrigir visual"**. Feito os três.

## Botões novos na tela Início

- **Instalar em outro PC** e **Instalar no Windows** (28 px, lado a lado, sem rolagem nova) no lugar dos atalhos antigos. "Que horas são" e "Toca Spotify" por conversa/voz continuam existindo — só o atalho visual saiu.
- Clicar gera, sem travar a tela, o pacote instalador nos **Downloads** (`ultron-instalador-linux-v7.7.3.zip` ou `ultron-instalador-windows-v7.7.3.zip`), **limpo: sem segredo, cofre, chave, token, memória, foto, Diário nem conversa** (lista branca de código + varredura que barra a geração se achar cara de segredo). Eu aviso curto onde ficou e o próximo passo.
- Por comando também, sem cérebro: **"instalar em outro pc" / "gera instalador"** (Linux) e **"instalar no windows" / "gera instalador windows"** (Conversa e seu Telegram, `/instalador` e `/instaladorwindows`; `/atualizar` segue primeiro). Aprovado é barrado, estranho fica em silêncio. "Como instalo...?" só explica, não gera.

## No outro PC: um sim instala tudo

- **Linux (Mint/Ubuntu/Debian)**: extrai o zip, abre o terminal na pasta e roda `./instalar-ultron.sh`. Ele mostra tudo que vai instalar (com tamanho aproximado) e pede **uma confirmação só**. Com o seu sim: dependências oficiais pelo **apt** (python3, PyQt5, OpenCV, numpy, Pillow, psutil, secretstorage, ffmpeg e ferramentas de som/aviso) + **pip oficial no venv** (Google e edge-tts), copia pra `~/jarvis`, atalho no menu, acordar com o PC, **testa** (compila e importa o núcleo) e **abre**. Fecha com: "Pronto, Senhor. Ultron instalado e testado." Sem o sim, nada instala; sudo só depois do sim.
- **Windows**: extrai o zip e clica duas vezes em **`instalar-ultron.bat`**. Uma confirmação só: Python oficial pelo **winget** só se faltar (avisando se o Windows pedir administrador; sem winget, ele aponta o python.org oficial e para — nada baixa escondido), dependências pelo **pip oficial no venv** (PyQt5, OpenCV contrib, numpy, Pillow, psutil, Google, edge-tts), copia pra `%USERPROFILE%\Ultron`, atalho na Área de Trabalho, acordar com o Windows, testa e abre, com a mesma frase de pronto.
- Rodar de novo **não quebra nem duplica**; se já houver Ultron lá, o código antigo ganha **backup** (`backups-instalador/`) e **dados/cofres são preservados**. Erro para com a causa e o próximo passo simples.
- Honesto: o **núcleo roda**. Piper/Ollama/modelos de voz e cérebro, câmera, Home Assistant, TV e chaves são **opcionais** — configura depois dentro do Ultron, sem fingir que já vieram no pacote.

## Galáxia de verdade na Memória

- A causa do "não mudou": a galáxia era sutil demais — mesmo desenho da Rede, só com estrelinha fraca e órbita quase invisível, sem espiral. Agora é inconfundível: **fundo azul profundo, nebulosas, dois braços espirais de pontinhos girando devagar, órbitas elípticas tracejadas, nós como estrelas com cruz de brilho, núcleo Carlos radiante com anel inclinado** e rótulo de relação só no destaque (sem poluir). Leve no seu PC: fora da aba pausa, governador degrada a animação primeiro, olhos sempre ligados.
- **Galáxia é o padrão ao abrir a Memória.** Estilo antigo salvo sem escolha explícita volta pra Galáxia uma vez nesta versão; se o senhor escolher **Rede** ou **Cérebro** de novo (botão ou "grafo rede"), a escolha fica marcada e é respeitada nas atualizações. Trocar de estilo muda **na hora**, com repaint, e clicar num nó continua editando/anotando como antes.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.7.3.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.7.3** na aba **Ultron** antes do resto.
2. **Botões novos**: na tela **Início**, confere **Instalar em outro PC** e **Instalar no Windows** no lugar de "Que horas são"/"Toca Spotify". Diz "que horas são" e "toca spotify" na Conversa — os dois comandos seguem vivos.
3. **Gerar o pacote**: clica **Instalar em outro PC**, espera meu aviso e confere o `ultron-instalador-linux-v7.7.3.zip` nos **Downloads**. **Não precisa reinstalar por cima no seu PC** — se quiser conferir, abre o zip e vê que só tem código + `instalar-ultron.sh` + LEIA-ME, sem cofre/dado seu. Repete com **Instalar no Windows** se quiser o pacote dele.
4. **Instalar de verdade (outro PC ou máquina virtual)**: Linux — extrai, roda `./instalar-ultron.sh`, confirma **uma vez**, espera e vê ele abrir com "Pronto, Senhor. Ultron instalado e testado." Windows — extrai, clica duas vezes em `instalar-ultron.bat`, confirma uma vez e espera o mesmo final.
5. **Galáxia**: abre a **Memória** — tem que estar a galáxia espiral com o Carlos brilhando no centro. Clica **Rede**, depois **Cérebro**, depois **Galáxia** de volta: cada troca muda na hora. Fecha e reabre a Memória: volta no estilo que o senhor deixou.
6. Se qualquer passo falhar, manda **print** da minha resposta/tela — instalador em outro PC real e o visual no seu Cinnamon só o seu PC confirma.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/outro PC reais, sem sudo/apt/pip/winget de verdade): **reprodução na v7.7.2** (botões "Que horas são"/"Toca Spotify" na Início, "instalar em outro pc" caindo no instalador de programas, "gera instalador" sem comando local, galáxia quase igual à Rede no screenshot); **lógica/pacotes/instaladores 96 verificações** (paráfrases/typos Linux e Windows sem roubar conversa, hora/Spotify vivos, Telegram só-dono com `/atualizar` primeiro, pacotes gerados com segredos falsos plantados e grep = 0, `bash -n`, dry-run Linux sem sim = nada instala e com sim = sequência completa confirma→dependências→cópia→atalho→teste→pronto, execução fake do instalador Linux com stubs de sudo/apt/python provando backup do código, cofre/memória preservados, atalho/autostart, py_compile e idempotência, instalador Windows revisado estaticamente sem comando destrutivo/admin silencioso); **smoke offscreen** (Início sem os atalhos antigos e com os dois botões de 28 px clicáveis gerando os dois pacotes, telas do menu, 1 QScrollArea, 0 QComboBox, botões visíveis 28 px, v7.7.3 exibida, galáxia padrão com troca imediata dos 3 estilos, nós dentro da tela e núcleo no centro, screenshot da galáxia conferido); py_compile em todos os .py; zip aplicado pelo **atualizador da v7.7.2** numa instalação falsa (versão virou v7.7.3, dados/cofres falsos preservados, backup só da anterior). **Não testado no seu Mint nem em outro PC Linux/Windows real** — o roteiro acima é a confirmação que falta.

---

# Ultron v7.7.2 — Chave colada: mascaro (incl. `org_`), guardo, testo na hora e aviso conseguiu/erro (base: v7.7.1)

Senhor, suas ordens: **"Chave colada avisar conseguiu/erro, mascarar org_."** e **"Testar chave, pedir de novo, ok."** Reproduzi o vazamento na v7.7.1 com chave falsa: `org_...` no meio de uma frase **não era detectada** — aparecia inteira no balão, ia pro histórico e pro cérebro, e o correio não barrava (só caía no cofre por acaso quando colada sozinha e bem longa). Consertado.

## O fluxo completo da chave colada

- **Colou → intercepto e mascaro antes de tudo** (balão, histórico, memória, diário, log, correio, Telegram, cérebro/nuvem): vale pra `org_`, `org-`, `sk-org-`, `sk_org_` e os prefixos de sempre (`gsk_`, `sk-or-`, `nvapi-`, `ghp_` e irmãos, JWT do Home Assistant, token do bot...), em todos os filtros (Conversa, cérebro, correio, comando copiado, percepção de tela, provedor reserva, voz — nunca falo chave). Palavra comum não é roubada: **"organização" e "orgulho" não são chave** (exijo separador + tamanho). Sem serviço claro, guardo cifrado como pendente e pergunto de qual serviço é.
- **Guardo no cofre local e TESTO na hora de verdade** (chamada mínima só ao próprio serviço — Groq/Gemini/OpenRouter/NVIDIA/OpenAI/GitHub/Google/Home Assistant/Telegram `getMe` — sem gastar à toa e sem mandar a chave pra cérebro nenhum).
- **Passou → confirmo curto**: "Guardei e testei, Senhor: chave do X testada e funcionando."
- **Recusada → aviso o erro e PEÇO DE NOVO**: "Chave recusada pelo X, Senhor. Manda outra chave do X que testo na hora." Fico esperando a nova sem travar o resto, **sem apagar a antiga válida** (a recusada nem entra por cima). Manda outra que eu testo na hora; aceita, confirmo o ok.
- **Sem teste possível** (sem internet/serviço fora): confesso sem fingir ok — "Guardei no cofre, Senhor, mas não consegui testar agora: X sem resposta. Diz 'testa a chave' depois ou 'pula'." Com antiga válida, a nova espera cifrada e a antiga segue ativa até o teste passar. Serviço sem teste aqui: "Guardei a chave do X no cofre, Senhor. Não consegui testar agora."
- **Erro ao guardar**: "Não consegui guardar, Senhor: cofre fechado. Cola de novo quando puder." (com a antiga mantida, se houver).
- **Fila uma por vez**: peço uma chave, espero colar/testar/confirmar — só avanço pra próxima depois do **ok** ou do **"pula/depois"** (que sai sem loop). Nunca ecoo pedaço nenhum da chave em aviso, log ou diário; a memória só aponta pro cofre (serviço/onde/quando), nunca valor, parcial ou hash.
- **Telegram**: segredo por lá é recusado sem ecoar nem guardar — "Cola na Conversa do PC que eu guardo mascarado e testo na hora."
- Tudo da v7.7.1 preservado: roteamento YouTube/Home Assistant pra TV Philips, correção do teste do Edge (MP3), voz na aba **Ultron > Voz**, Configurações limpa, catálogo de vozes pt-BR.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.7.2.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.7.2** na aba **Ultron** antes do resto.
2. **Cola a chave e vê o aviso**: quando eu pedir uma chave (ou cola uma aqui na Conversa do PC dizendo de qual serviço é, ex.: "chave do groq: ..." — inclusive se ela começar com `org_`), o balão tem que sair só **••••••••** e eu aviso curto um dos dois: **conseguiu** ("Guardei e testei, Senhor: chave do X testada e funcionando.") ou **erro com causa** ("Chave recusada pelo X, Senhor. Manda outra chave do X que testo na hora." / "Não consegui guardar, Senhor: cofre fechado.").
3. **Se recusar, manda outra**: cola a chave certa de novo — eu testo na hora e confirmo o ok; a antiga válida não some enquanto isso. Se eu pedir mais de uma chave, é **uma por vez**: a próxima só depois do ok desta (ou diz **"pula"**).
4. **Sem internet/serviço fora**: eu confesso que guardei sem testar — quando voltar, diz **"testa a chave"** que eu testo e confirmo (ou peço outra, se recusar).
5. **No Telegram, nunca**: se colar segredo por lá, eu recuso sem ecoar e mando colar aqui na Conversa do PC.
6. Se qualquer passo falhar — **vazar a chave na tela ou eu não avisar conseguiu/erro** — manda **print da minha resposta, sem a chave no print** (apaga/tampa a chave antes; print com chave não manda).

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/rede/chave reais): **reprodução na v7.7.1** (`org_...` falsa em frase vazando em balão/histórico/cérebro/correio; `org_` curta não detectada); **lógica 94 verificações** (`org_`/`org-`/`sk-org-`/`sk_org_` detectadas e mascaradas em tela/histórico/diário/log/correio/cérebro com grep do valor falso = 0, "organização/orgulho" intactos, passa→ok curto, recusa→pede de novo e aceita a segunda, antiga preservada na recusa, sem internet→guardou sem testar e "testa a chave" depois confirma, com antiga a nova espera cifrada, Gemini 400 e Telegram 404 = recusada, erro de cofre avisa a causa, fila uma por vez só avança no ok/pula, memória só aponta pro cofre, frases minhas de aviso não são mascaradas); **smoke offscreen 28 verificações** (fluxo inteiro na Conversa: fila pede uma, `org_` recusada avisa e não avança, segunda ok avança e pede a próxima, pula sai, sem rede confessa e "testa a chave" confirma, Telegram recusa sem ecoar/guardar, 1 QScrollArea, 0 QComboBox, botões 28 px, versão v7.7.2, roteamento HA→TV preservado); py_compile nos 141 .py; zip aplicado pelo **atualizador da v7.7.1** numa instalação falsa (versão virou v7.7.2, dados/cofres falsos preservados, backup só da anterior). **Não testado no seu Mint nem com chave/rede reais** — o roteiro acima é a confirmação que falta.

---

# Ultron v7.7.1 — YouTube pelo Home Assistant abre na TV Philips, não na Música do PC (base: v7.6.9)

Senhor, o senhor pediu pro Home Assistant abrir o YouTube e eu abri a **Música no PC** (YouTube dentro da Música). Erro meu, reproduzido e consertado: o reconhecedor de app na TV só aceitava frase terminando em "na tv"; "home assist abre o youtube" não casava, caía no bloco do YouTube da Música e o destino era ignorado. (Numeração sua: depois da v7.6.9 vem **v7.7.1** — último número só até 9.)

## O roteamento novo

- **Destino dito = TV Philips**: "abre o youtube na tv", "home assist abre o youtube", "pede pro home assistant abrir youtube", "assistente da casa, abre a netflix", "cérebro da casa abre o youtube", "youtube na televisão", "abre netflix na tv", "abre o youtube na Philips" — e paráfrases/typos ("home assistent", "iutube", "fala pro cérebro da casa abrir...", "quero que o home assistant abra..."). Vale pra YouTube/Netflix/Spotify/Música e app pelo nome ("home assist abre o globoplay").
- **Como abre**: ADB pacote direto primeiro — confiro os pacotes **instalados na TV**, lanço só o conferido, confirmo pelo **app em foco** e aprendo o pacote que funcionou. ADB caiu (TV desligada, depuração caiu): o assistente da casa **liga a TV e eu repito o ADB uma vez**. **Nunca** `select_source` com app não anunciado (era o erro 400) e **nunca** abro Música/YouTube no PC nesses casos.
- **Sem destino dito** ("abre o youtube" seco): segue no PC, como sempre. "Abre o youtube no pc" também é PC. Conversa comum não é roubada ("o youtube na tv é bom", "vi um vídeo no youtube", "abre o home assistant" continua abrindo a Casa).
- **Falha confessa**: causa curta e acionável ("Não confirmei YouTube na TV, Senhor: ... Não abri no PC."), com erro+causa sanitizado pro correio, sem fingir que abriu. Aprovado do Telegram pode pedir app na TV; pareamento, só o senhor.
- Tudo da v7.6.9 preservado: teste do Edge consertado, voz na aba **Ultron > Voz** (3ª página), Configurações limpa com 11 abas, catálogo de vozes pt-BR masculinas/femininas com instalar/desinstalar/testar.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.7.1.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.7.1** na aba **Ultron** antes do resto.
2. **O pedido que falhou**: com a TV ligada, diz **"home assist, abre o youtube"** (Conversa ou Telegram) — tem que abrir **na TV Philips**, e a Música do PC **não** pode abrir. Eu confirmo dizendo o pacote conferido nela.
3. **Variantes**: diz **"pede pro assistente da casa abrir a netflix"** e depois **"abre o youtube na tv"** — os dois na TV.
4. **Sem destino**: diz **"abre o youtube"** seco — esse segue no PC (Música), como sempre foi.
5. **TV desligada** (se quiser): desliga a TV e repete o passo 2 — eu tento ligar pelo assistente da casa e repetir; se não der, confissão curta com o passo (reaceitar depuração / novo código em Casa > TV Philips), nunca abrir no PC.
6. Se qualquer passo falhar, manda **print** da minha resposta (e da TV, se der) — pacote/porta da Philips e o assistente da casa reais só o seu PC/rede confirmam.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/TV/rede reais): **reprodução na v7.6.9** ("home assist abre o youtube" e 4 paráfrases caindo em `abrir_youtube_musica` no PC; "abre o netflix pelo home assistant" abrindo a tela Casa); **lógica/roteamento 54 verificações** (27 frases com destino TV/assistente da casa → TV com app certo, PC seco e "no pc" seguem no PC, trava confessa sem abrir no PC, conversa comum não roubada, aprovado pode app na TV e pareamento só do dono, /atualizar primeiro, ADB lança pacote conferido e confirma foco e aprende, app ausente confessa sem lançar chute, ADB caído → HA liga a TV e repete 1x com zero `select_source`, falha total confessa + relatório sanitizado pro correio, `select_source` com app não anunciado nem é chamado); **smoke offscreen 123 verificações** (menus/telas, aba Ultron 3 páginas com Voz na terceira, Configurações 11 abas, roteamento HA→TV e sem-destino→PC dentro do app, 1 QScrollArea, 0 QComboBox, botões 28 px, versão v7.7.1); py_compile nos 141 .py; zip aplicado pelo **atualizador da v7.6.9** numa instalação falsa (versão virou v7.7.1, dados/cofres/voz falsos preservados, backup só da anterior). **Não testado no seu Mint/TV reais** — o roteiro acima é a confirmação que falta.

---

# Ultron v7.6.9 — Teste do Edge consertado, Voz na aba Ultron, Configurações limpa e catálogo de vozes pt-BR (base: v7.6.8)

Senhor, a foto que o senhor mandou (Testar no Edge → "Falhou, Senhor. Voltei ao Piper.", com o Piper em uso) virou conserto, e as suas ordens seguintes entraram na mesma versão: **"Voz aba Ultron, limpar Configurações"**, **"Mais modelos voz português"**, **"GitHub todos modelos voz possíveis"** e **"Vozes femininas também, instalar/desinstalar/teste"**.

## O teste do Edge (a causa, reproduzida)

- O Edge gera **MP3**, mas eu entregava o MP3 pro tocador do Piper (**paplay/aplay**, que tocam WAV) — o teste morria no tocador e eu engolia a causa. Agora MP3 toca com **ffplay/mpv/mpg123** (ou converte pra WAV com ffmpeg e o paplay toca).
- O **edge-tts é descoberto** no PC (venv, `python -m edge_tts`, PATH, `~/.local/bin`) antes de eu dizer que falhou; argumento recusado repete sem tom/velocidade; espera generosa sem travar a tela.
- Se ainda falhar, **confesso a causa curta**: "Edge sem internet ou serviço fora, Senhor. Piper segue em uso." / "Não achei tocador de MP3, Senhor..." — o **"voltei ao Piper" saiu**: testar nunca trocou nada, então não tinha de onde voltar. Testar **não troca motor nem salva**; Edge continua **nuvem** (o texto sai do PC).

## Voz na aba Ultron + Configurações limpa

- A voz mora agora na aba **Ultron > Voz** (terceira página, ao lado de Ultron e Papel vivo): Mordomo, Voz, Modelos, Motores, Ouvido e **Catálogo**.
- **Configurações limpa**: 11 abas em **2 fileiras de botões iguais, rótulo inteiro** (acabou o "parênci/ibilidad" truncado do print), mais o atalho **"Voz → aba Ultron"** na segunda fileira. Nenhuma função sumiu; quem pedir a voz antiga cai na página nova.

## Mais vozes pt-BR, femininas também (11 no total)

- **Piper** (local, leve): Faber, Cadu, Jeff, Edresson — conferido: são as **únicas pt-BR oficiais** e só masculinas.
- **Edge** (nuvem): **Antonio, Francisca, Thalita, Thalita Multi**.
- **Kokoro** (local pesado): **Alex, Santa, Dora**.
- Filtro **Todas/Masculinas/Femininas**, paginação **Anterior/Próxima** (4 por página, sem rolagem nova), masculinas graves no topo. Cada voz: **Instalar ~MB** (2 cliques com o tamanho; nada baixa sozinho; já instalado no PC é descoberto antes), **Desinstalar** (só aquele modelo/motor; se era o ativo, volto ao Piper padrão e confesso), **Testar** (mesma frase, não troca/salva) e **Usar esta** (salva). No Edge, instalar/desinstalar é só o pacote local — a voz é nuvem.

## Catálogo GitHub (conhecido, honesto)

- Subpágina **Catálogo** + arquivo `skills-exemplo/voz-mordomo/CATALOGO-GITHUB.md` com fontes e crédito: MMS-TTS português, eSpeak NG, sherpa-onnx, Piper1 (fork), Chatterbox pt-BR, Coqui XTTS-v2, F5-TTS, Bark, MeloTTS e StyleTTS2 — cada um com pt-BR sim/não, tamanho, licença, peso no seu PC e fonte. Esses são **"conhecido, ainda não integrado"** (botão desativado com o motivo, nada baixa fingindo); pronto pra testar é Piper/Edge/Kokoro.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.9.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.6.9** na aba **Ultron** antes do resto.
2. **Teste do Edge**: aba **Ultron > Voz > Motores**, clica **Testar** no Edge — tem que falar "Bom dia, Senhor. Estou à disposição." e o Piper continua "Em uso". Se falhar, a frase agora diz a causa — **manda print dessa frase** que eu sigo daí.
3. **Vozes novas**: em **Mordomo**, usa **Próxima** pra ver as 11 vozes, clica **Femininas** e testa Francisca/Thalita (Edge) — testar não troca nada; na que gostar, **Usar esta**. Volta em **Todas**.
4. **Configurações limpa**: abre **Configurações** e confere as 2 fileiras com rótulos inteiros; clica **"Voz → aba Ultron"** e cai na página da voz.
5. **Catálogo**: aba Ultron > Voz > **Catálogo**, pagina com **Próxima** — é só leitura honesta, nada baixa dali.
6. Se qualquer passo parecer errado, manda **print** — tocador/rede do Edge e o desenho das abas no Cinnamon real só o seu PC confirma.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/rede/voz reais): **reprodução da falha na v7.6.8** (MP3 entregue ao paplay; sem descoberta; causa engolida); **lógica Edge 29 verificações** (ffplay, ffmpeg→WAV→paplay, sem tocador com causa, rede, argumento recusado, descoberta ~/.local/bin e PATH, venv sem +x, timeout, MP3 vazio, testar não troca); **catálogo 27 verificações** (11 vozes sem duplicar, 7 masculinas/4 femininas, voz escolhida persiste e inválida é recusada, desinstalar ativo volta ao Piper/outro modelo, inativo não mexe, catálogo GitHub com fonte/licença); **smoke offscreen 121 verificações** (menus/telas, aba Ultron 3 páginas, Configurações 11 abas em 2 fileiras sem truncar, filtro/paginação/Catálogo, instalar só no 2º clique, 1 QScrollArea, 0 QComboBox, botões 28 px, versão v7.6.9); py_compile em todos os .py; zip aplicado pelo **atualizador da v7.6.8** numa instalação falsa (versão virou v7.6.9, dados/cofres/voz falsos preservados, backup só da anterior). **Não testado no seu Mint real nem com a rede do Edge** — o roteiro acima é a confirmação que falta.

---

# Ultron v7.6.8 — Voz mordomo pra testar e escolher, papel vivo em conjunto, sono de verdade e webcam que sempre religa (base: v7.6.7)

Senhor, nesta versão, além das quatro coisas abaixo, as suas ordens da casa: **YouTube na TV por ADB pacote direto**, **"Varredura HA, sempre ligado"**, **"Aprender tudo HA"** e **"HA mão a mais dele"** — eu sou o cérebro no PC, o assistente da casa é a minha mão nos aparelhos.

Senhor, quatro coisas nesta versão: a **voz do reel do Jarvis** do jeito que o senhor escolheu (testar vozes e escolher), o **papel azul que sumiu deixando os botões**, o **"dormi" que não dormiu e só desligou os olhos**, e a sua regra dura nova: **webcam sempre religa, nunca desaprende**.

## Voz mordomo grave em português — testar e escolher

- **Configurações > Voz > Mordomo** (primeira página): lista curta de candidatas grave em português — **Faber, Cadu, Jeff e Edresson (Piper)** primeiro, depois **Edge** (nuvem: o texto sai do PC) e **Kokoro** (local pesado, ~700 MB, pode demorar no seu A10), cada uma com tamanho e estado.
- **Testar** fala sempre a **mesma frase** ("Bom dia, Senhor. Estou à disposição.") e **não troca nem salva nada**. **Usar esta** é que salva. A tela mostra a **voz ativa** e a **última testada**.
- **Ajustes finos**: tom (Normal/Grave/Mordomo), pausa entre frases e velocidade calma — ficam **pendentes**: **Testar ajuste** ouve antes, **Salvar ajuste** só então grava, **Voltar ao padrão** desfaz.
- Piper e vozes **já no seu PC são descobertos** antes de oferecer download. Baixar é **dois cliques com o tamanho no botão** (o segundo é o seu sim); sem sim, **zero download**, um por vez.
- Por comando (Conversa ou seu Telegram, sem cérebro): **"testa a voz"**, **"testa outra voz"** (próxima instalada), **"voz mais grave"**, **"voz mais calma"**, **"usa essa voz"** (fica com a última testada). Aprovado do bot é barrado; estranho, silêncio.
- Honesto: a **voz exata do filme/reel não existe** em português — é timbre mordomo grave em português, frases curtas chamando **Senhor**. Crédito da ideia em `skills-exemplo/voz-mordomo/SKILL.md`, nenhum código de terceiros.

## Papel vivo é um conjunto só (+ fora da barra de tarefas)

- O azul sumiu porque a camada visual é janela tipo desktop e o Cinnamon/Nemo pode rebaixá-la atrás do wallpaper; os botões, janela comum, ficavam. Agora **visual e botões sobem, descem, pausam e voltam juntos**: um **vigia leve** percebe a camada caída e **reergue as duas com backoff** (sem piscar em loop); se não conseguir, **esconde os botões junto** e confessa curto oferecendo religar — **nunca botão órfão** flutuando. Diário registra 1x por episódio.
- **Fora da barra de tarefas e do Alt+Tab**: as duas camadas com hints skip-taskbar/skip-pager (reaplicados ao reerguer/recarregar). A pílula já era janela Tool sem taskbar (auditado). Painel aberto aparece normal.
- **Recarregar** (aba Ultron > Papel vivo) recria as duas camadas do zero; por comando, **"recarrega o papel"** ou **"papel sumiu"** faz o mesmo. Click-through, clique direito do sistema, arrastar ícones, núcleo e cores intactos.

## Sono de verdade, tudo junto

- **"dorme" / "dormi" / "vai dormir" / "pode dormir"** = dorme inteiro: olhos fecham **porque dormiu**, presença/vigia/Modo Vivo param, papel esconde junto, **pílula mostra "💤 Dormindo"**, voz silencia depois da confirmação curta única. **"fecha os olhos"** também dorme inteiro — nada fecha pela metade.
- **"acorda" / "acorda ai"** (ou clicar na pílula) acorda tudo junto: olhos religam na hora, prévia volta se estava ativa, papel volta, "Acordado, Senhor." Diário registra dormiu/acordou com hora.
- Dormindo, mensagem nova recebe só o essencial curto ("Dormindo, Senhor. Diz 'acorda'..."). **"fecha de verdade"** continua sendo sair do processo. Aprovado não manda dormir/acordar nem fechar olhos.
- Restart/update: **dormindo volta dormindo; acordado volta com olhos ligados**.

## Webcam sempre religa, nunca desaprende

- Acordado, olhos mortos (thread caiu, câmera ocupada e liberada, USB reconectado, volta de stand-by/suspensão, governador) **religam sozinhos com backoff curto crescente**, indefinidamente, sem queimar CPU em loop. Falha persistente: confissão curta 1x por episódio e continua tentando espaçado — nunca cego em silêncio, nunca fingindo que vê. Governador degrada papel/animação/cérebro antes; **olhos nunca**.
- **Nada aprendido se perde**: rostos/amostras (Yasmin e as 33 amostras), identidade ensinada, áreas do quarto, cama vazia, memória/galáxia, regras, papel, voz escolhida, permissões e biblioteca gravam **atômico com backup da anterior**; arquivo corrompido **restaura do backup e confessa** o que restaurou; sem backup, confessa exatamente o quê e pede reensinar só aquilo. Religar a webcam **não reseta** calibração/áreas/amostras.

## YouTube na TV: ADB pacote direto (sem erro 400)

- "Abre o YouTube na tv" agora é **ADB direto pelo pacote**: reconecto, **confiro os pacotes instalados na TV** e só lanço o que ela anuncia ter (nunca chuto pacote), confirmo pelo **app em foco** e só então digo que abriu, dizendo qual pacote foi. O pacote que funcionou fica **aprendido**. Outro app pelo nome ("abre o globoplay na tv") segue o mesmo caminho.
- Se o ADB cair (TV desligada, depuração caiu, pareamento expirou): **ligo a TV pelo assistente da casa e repito o ADB uma vez**. Persistiu, confesso curto com a causa provável e o seu passo (reaceitar depuração / novo código em Casa > TV Philips). **Nunca abro no PC** como fallback e **select_source saiu desse caminho** — o erro 400 não se repete. Aprovado do Telegram pode pedir YouTube na TV; pareamento/configuração, só o senhor.

## Varredura HA sempre ligado + Aprender tudo HA + mão a mais

- **Varredura contínua e leve** do assistente da casa enquanto o senhor estiver acordado (a cada poucos minutos; após comando, conferência curta; PC pesado espaça a varredura, **nunca os olhos**; dormindo, pausa junto e acordar varre na hora). Só leitura: nenhuma ação na casa sem seu pedido (exceção combinada: luz do quarto esquecida apaga após ~5 min). Interruptor na **Casa** e comandos **"varre a casa"**, **"liga/desliga a varredura da casa"**.
- **Aprendo tudo e nunca desaprendo**: inventário persistente das entidades (domínio, nome, área, capacidades que o HA anuncia — nunca inventadas, estado + hora). Entidade nova é anunciada **uma vez** ("Vi uma luz nova na casa, Senhor."); o senhor nomeia ("isso é a luz da sala") e fica aprendido; entidade que some fica marcada indisponível **sem perder nome/apelido** e volta no mesmo registro. **"O que você aprendeu da casa?"** (ou botão na Casa) resume curto. Padrão observado vira **sugestão com 3 opções**, nunca automação sozinho. Capacidade que não existe, confesso ("Essa luz não muda de cor, Senhor.").
- **Mão a mais**: "liga a tv", "apaga a luz da sala", "volume da tv" — resolvo a entidade aprendida, o assistente da casa executa, **confiro o efeito relendo** e só confirmo se mudou; não mudou, confesso o que vi. Fila um por vez na ordem. Cenas só as que o senhor montar/aprovar ("modo filme", "boa noite casa", "tô chegando em casa"), cada ação conferida, **"desfaz"** volta como estava. Portão/fechadura/alarme, se um dia existirem, pedem seu **sim explícito a cada uso**. HA fora: confissão curta com próximo passo, sem loop; TV tem alternativa ADB declarada. Tela **Casa** mostra a mão: última ação, conferida ou não, conexão com hora. Dado velho é dito como velho ("última leitura há X min").

## Apps da TV aprendidos + controle com microfone (limite honesto)

- **Inventário de apps da Philips** via ADB: aprendo os pacotes instalados (nome amigável quando conhecido), guardo fora do zip e atualizo sem apagar o aprendido — app novo anuncia uma vez, removido marca indisponível sem apagar registro. **"Quais apps tem na tv?"** lista; **Casa > TV Philips** mostra os aprendidos em botões. Abrir pelo nome é pacote conferido + foco; app que não existe: confissão + parecidos que existem. Instalar/desinstalar na TV: só o senhor, com confirmação, só loja oficial.
- **Controle Bluetooth com microfone, honesto**: o mic do controle fala **com a TV**, não direto comigo no PC — eu **não escuto ele por mágica**. Se a TV/assistente da casa um dia me entregar o comando já reconhecido, executo como comando seu, com as mesmas regras (portão/alarme confirma sempre). Até lá, minha orelha é o microfone do PC e o satélite ESP32-S3 do roadmap. Parear o controle com o PC só se o senhor pedir (pode desemparelhar da TV). Nada de escuta contínua pelo controle.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.8.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.6.8** na aba **Ultron** antes do resto.
2. **Voz**: Configurações > Voz > **Mordomo**. Clica **Testar** em cada voz instalada — mesma frase, e a ativa não muda. Na que gostar, **Usar esta** e confere "Ativa:" trocou. Mexe no **Tom: Mordomo**, **Testar ajuste**, depois **Salvar ajuste**. Na Conversa diz **"testa outra voz"** e **"usa essa voz"**.
3. **Papel conjunto**: olha a área de trabalho — fundo azul **e** botões juntos. Olha a **barra de tarefas**: nenhum item do papel; **Alt+Tab** sem papel. Se um dia o azul sumir e os botões ficarem, o vigia tem que reerguer sozinho em segundos ou esconder os botões junto e avisar; plano B: **"recarrega o papel"** na Conversa ou botão **Recarregar** na aba Ultron > Papel vivo.
4. **Sono**: diz **"dormi"** — pílula mostra **💤 Dormindo**, papel some junto, olhos fecham. Manda uma mensagem qualquer: resposta curta de dormindo. Diz **"acorda"** — olhos religam, papel volta, "Acordado, Senhor."
5. **Webcam religa**: tampa/desconecta a webcam (ou fecha/abre a prévia) e reconecta — os olhos têm que voltar sozinhos sem perder Yasmin/áreas (confere reconhecendo você/Yasmin e a área da cama).
6. **Pílula e reinício**: recolhe/abre umas 3 vezes; reinicia o Ultron acordado (olhos ligados) e, se quiser, dormindo (volta dormindo, "acorda" religa).
7. **YouTube na TV**: com a TV ligada diz **"abre o YouTube na tv"** — tem que abrir **na TV** (eu digo o pacote conferido). Depois com a TV desligada: eu tento ligar pelo assistente da casa e repetir; se não der, confissão curta — nunca abrir no PC.
8. **Varredura/aprendizado/mão**: deixa ligado e desliga/liga uma entidade no assistente da casa (ou reinicia ele) — eu percebo sozinho e aviso uma vez. Diz **"o que você aprendeu da casa?"**, nomeia uma entidade ("isso é a luz da sala"), reinicia e confere que lembro. Diz **"liga a tv"** / **"desliga a tv"** conferindo a confirmação honesta, e monta uma cena simples comigo.
9. **Apps/controle**: diz **"quais apps tem na tv?"** e **"abre <um app da lista> na tv"**. Aperta o botão de voz do controle e fala com a TV — quem responde é ela; eu só executo se um dia ela me entregar o comando (limite explicado acima, sem fingir escuta).
10. Se qualquer passo parecer errado, manda **print** — stacking/taskbar do Cinnamon, câmera, pacote/porta da Philips e HA reais só o seu PC/rede confirmam.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/câmera/voz reais): **lógica 101 verificações** (frase única, comandos/paráfrases/typos e conversa não roubada, testar não salva/escolher salva, candidatas com descoberta antes de download, tom grave com limite seguro, Edge mesma frase/pitch, papel recarregar, aprovado barrado, /atualizar primeiro, dormi/acorda/sair, persistência atômica/backup/restauração/perda confessada, vigia de olhos religa com backoff e dormindo não religa); **smoke offscreen 94 verificações** (menus/telas/12 abas, papel conjunto: visual some→reergue, não reergue→botões somem junto+confissão 1x, governador esconde/restaura, recarregar recria as duas, taskbar hints, página Mordomo cabe sem rolagem, testar/usar/ajuste pendente/salvar/padrão, baixar só no 2º clique, dormi/acorda/fecha-os-olhos juntos, 1 QScrollArea, 0 QComboBox, botões 28 px, versão v7.6.8); **TV/HA fakes 50 verificações** (ADB lança pacote conferido e confirma foco, pacote ausente confessa sem lançar chute, ADB caído liga pelo HA e repete 1x sem select_source, falha total confessa sem abrir no PC, aprovado pode YouTube e é barrado em varredura/portão, inventário aprende entidades/capacidades, apelido persiste e resolve, some/volta sem desaprender, corrompido restaura backup, padrão vira sugestão, varredura cai/volta confessa 1x por episódio com backoff, governador espaça, sono pausa, mão executa+confere, fila ordenada, cena aprovada executa+desfaz, portão pede sim sempre); py_compile em todos os .py; zip aplicado pelo **atualizador da v7.6.7** numa instalação falsa (versão virou v7.6.8, dados/cofres/rostos/áreas/voz/papel/permissões falsos preservados, backup só da anterior). **Não testado no seu Mint/Cinnamon real, nem com a webcam/Piper reais** — o roteiro acima é a confirmação que falta.

---


# Ultron v7.6.7 — Papel de parede vivo com botões reais e núcleo clicável (base: v7.6.6)

Senhor, fiz o papel de parede da imagem: **eu no fundo da área de trabalho, me mexendo** — HUD, reator triangular girando devagar, olhos piscando e painéis com hora, clima, Casa e cérebro de verdade. E do jeito que o senhor pediu: **ícones, arrastar, menus e clique direito continuam do sistema operacional**. Só os **botões reais** e o **núcleo no centro** recebem clique; todo o resto do papel é click-through, o clique passa pro desktop.

## Como funciona (honesto)

- **Duas janelas atrás de tudo**: o fundo vivo (tipo desktop no X11, click-through total, sem foco — os ícones ficam por cima dele) e uma janela transparente só com os botões, com **máscara de input só sobre os botões ativos e o núcleo**. Fora deles, o clique nem chega em mim: vai pro Cinnamon.
- **Botões reais** embaixo, no centro: Painel, Conversa, Casa, Música, Foto e Atualizar já vêm ativos. Clicar no **núcleo** (reator no centro) **me ativa/abre**, igual clicar na pílula: recolhido abre o painel; já aberto, traz pra frente (não recolhe). Passar o mouse no núcleo dá um brilho curto.
- **Vem ligado** porque o senhor pediu a função e quer ver funcionando. Desligar é um clique e some **sem resíduo**, área de trabalho 100% normal.
- **Limite honesto**: quem decide a ordem final das janelas é o Cinnamon/Muffin. O desenho é o caminho certo no X11, mas só o seu Mint real confirma ícone visível, clique direito e botão clicável — é o roteiro abaixo. Se algo cobrir os ícones, desliga no interruptor e me manda print.

## Config: aba Ultron, segunda página "Papel vivo" + voz

- Na aba **Ultron** agora tem duas páginas no topo: **Ultron** (a de sempre: pílula + atualizar) e **Papel vivo** (configuração). Lá ficam: **interruptor Ligado/Desligado**, **Núcleo: ligado/desligado**, **botões um a um**, **cor do papel**, **ritmo Calma/Normal**, **Varrer de novo**, **Recarregar papel** e o estado honesto. Botões de 28 px, sem rolagem nova. O interruptor também está em **Configurações > Aparência**.
- **Por voz/comando** (Conversa e seu Telegram; aprovado barrado, estranho em silêncio): *"liga/desliga papel vivo"*, *"ativa/desativa botão Casa"*, *"ativa/desativa núcleo"*, *"varre o pc"* / *"descobre botões"*, *"papel verde"* / *"cor do papel roxo"*. Aba e voz leem/escrevem **o mesmo estado** e sincronizam na hora. Botão ambíguo ("ativa botão", "botão YouTube" sem dizer PC ou TV) ou desconhecido: pergunto/confesso curto e **não mexo em nada**.
- **Botão desativado some do papel** e a área volta a ser click-through (clique direito do sistema ali). Reativar traz de volta, sem reiniciar.

## Varredura do PC: botões possíveis de verdade

- *"Varre o pc"* ou **Varrer de novo**: varredura leve, **só leitura** (programas conhecidos instalados + capacidades minhas: Casa/HA, TV pareada, câmera, agente, biblioteca). Nada instalado, sem sudo, sem rede nova, sem arquivo pessoal.
- Botões descobertos (Navegador, Arquivos, Terminal, YouTube, Telegram, Resumo, Biblioteca, YouTube TV) nascem **desativados**: o senhor ativa os que quiser na página Papel vivo. **Indisponível** neste PC aparece com ✕ e o motivo (ex.: "TV não pareada"), não clica e não entra no papel — nunca finjo que funciona. O resultado fica guardado e preservado na atualização; o Diário registra só o que foi detectado.

## Cores do papel (além do azul)

- **Azul** (padrão, da imagem), **Verde** (sua cor), **Roxo**, **Rosa**, **Vermelho**, **Laranja**, **Ciano** e **Branco** — botões na página Papel vivo ou por voz (*"papel verde"*). Troca na hora: núcleo, anéis, painéis e botões acompanham; a escolha persiste.
- **Yasmin reconhecida**: o rosa dela **sobrepõe** a cor escolhida no papel enquanto ela está (o sinal dela continua valendo onde já valia); ela sai, volta a sua cor escolhida. Nada da escolha se perde.

## Leve, olhos primeiro

- Animação barata (~10 quadros/s, só o centro repinta, fundo em cache). **Pausa** com painel aberto, imersivo ou modo discreto (no discreto o papel some junto) e o governador de hardware degrada/pausa o papel primeiro sob pressão — **olhos sempre ligados**, só "dorme" fecha. Pílula da v7.6.6 intacta; rolagem só na Conversa; sem QComboBox; frases curtas, tratamento **Senhor**; segredo nunca em memória/diário/log/zip.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.7.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o painel pela pílula e confirma **v7.6.7** na aba **Ultron** (área Atualizar o Ultron) antes de testar o resto. Fecha o painel e olha a área de trabalho: o **papel vivo tem que estar atrás**, se mexendo devagar, com os **ícones por cima**.
2. **Clique direito do sistema**: clica com o **botão direito numa área vazia** do papel — tem que abrir o **menu do Cinnamon**, não algo meu. **Arrasta um ícone** do desktop pra outro lugar: tem que arrastar normal.
3. **Botões reais**: clica em **Conversa** no papel — o painel abre na Conversa. Recolhe, clica em **Casa** e em **Música**: cada um abre a tela certa.
4. **Núcleo clicável**: recolhe o painel e clica no **núcleo/reator no centro** do papel — eu **abro/ativo** igual clicar na pílula. Clica com o direito **logo ao lado do núcleo**: menu do sistema, normal.
5. **Interruptor na aba**: aba **Ultron > Papel vivo** (segunda página), clica **Desligado** — o papel some na hora, área de trabalho normal, clique direito continua do sistema. Clica **Ligado** — o papel volta atrás, sem reiniciar.
6. **Por voz/comando**: na Conversa diz *"desliga papel vivo"* — some; confere na aba que o interruptor acompanhou. Diz *"liga papel vivo"* — volta. Testa *"ativa botão Casa"* / *"desativa botão Casa"* e confere a sincronia na aba.
7. **Desativar um botão**: na página Papel vivo desativa o botão **Casa** (○) — ele some do papel e o **clique direito onde ele estava** abre o menu do sistema. Reativa (✓) e ele volta clicável.
8. **Varredura**: clica **Varrer de novo** (ou diz *"varre o pc"*) — confere os **botões possíveis reais** do seu PC, ativa um descoberto (ex.: Navegador ou Terminal) e clica nele no papel. Indisponível tem que mostrar ✕ com o motivo, sem fingir.
9. **Cor do papel**: na página Papel vivo clica **Verde**, depois diz *"cor do papel roxo"* — troca na hora nos dois caminhos e a aba acompanha. Volta pra cor que o senhor quiser.
10. **Pílula continua certa**: recolhe e olha a pílula no topo — curtinha, centrada, rostinho e texto visíveis, igual à v7.6.6. Abre e fecha umas 3 vezes.
11. **Reinicia e retesta**: reinicia o Ultron e repete os passos 1 a 5 — papel, interruptor, botões, núcleo e cor têm que voltar como o senhor deixou.
12. Se qualquer passo parecer errado (ícone escondido, clique direito meu em vez do sistema, botão que não clica), manda **print** que eu corrijo — essa parte só o seu Mint confirma.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint real): **lógica/varredura/comando 43 verificações** (estado persiste, paráfrases/typos, conversa comum não roubada, botão ambíguo/desconhecido e cor inválida sem mudar nada, varredura com ambiente falso presente/ausente, indisponível fora dos ativos, re-varredura atualiza, Telegram aprovado barrado); **smoke offscreen 91 verificações** (menus/telas/12 abas de Configurações, aba Ultron com 2 páginas, página Papel vivo cabe sem rolagem, interruptor ligado→desligado→ligado pela aba e por comando sincronizados, máscara de input só nos botões ativos + núcleo, desativar botão/núcleo sai da máscara, clique no núcleo abre e não recolhe com painel aberto, cor pela aba e por comando, rosa da Yasmin sobrepondo sem apagar a escolha, varredura gravando cache, 1 QScrollArea só na Conversa, 0 QComboBox, botões 28 px, versão v7.6.7, /atualizar primeiro, HA 80/8123, pílula recolhe certa, governador pausando o papel sob pressão com olhos mantidos); py_compile em todos os .py; zip aplicado pelo **atualizador da v7.6.6** numa instalação falsa (versão virou v7.6.7, dados/cofres/estado do papel falsos preservados, backup só da anterior). **Não testado no seu Mint/Cinnamon real** — ordem das janelas, ícones, clique direito do sistema e arrastar ícone são a confirmação que falta, no roteiro acima.

---

# Ultron v7.6.6 — Pílula certa já ao ligar, YouTube na TV sem 400, chave colada guarda e testa, galáxia com estilos (base: v7.6.5)

Senhor, consertei a **"pílula bugada"**, o **erro 400 ao abrir o YouTube na TV** e o **fluxo de chave nova**; e a **memória-galáxia** ganhou centro certo e **3 estilos pra escolher**. Do seu print: aquela **barra larga e fina, vazia/preta, com contorno verde** no topo da tela, que só voltava ao normal depois de abrir/fechar o painel.

## O que estava errado

- Recolhido, minha **janela nascia com 840 px de largura** (a largura do painel) e só 36 px de altura, com a pílula desenhada dentro dela. E o conteúdo da pílula (rostinho, luzinha e texto) só ganhava o lugar certo **depois** do primeiro desenho na tela.
- No seu Mint, o **primeiro desenho saía com o lugar velho do conteúdo** — rostinho e texto fora da pílula, sobrando só a barra vazia com um resquício no canto. Como o texto não tinha mudado, eu nem repintava. Abrir/fechar forçava o desenho de novo, por isso "consertava".
- De quebra, ao recolher eu **achatava a janela na hora**, cortando o painel no meio da animação — a mesma barra larga e fina, se a animação travasse com o PC pesado.

## O que mudou

- **Recolhido, a janela é a pílula**: 220 px (sem letreiro) ou 360 px (com letreiro) por 36 px, tamanho fixo, centrada no topo. Nada de janela larga transparente com a pílula perdida dentro.
- **Geometria assentada antes de aparecer**: rostinho, luzinha e texto já nascem centrados no lugar certo, antes do primeiro desenho.
- **Primeiro desenho forçado**: ao ligar o PC (autostart), ao atualizar, ao reiniciar, ao voltar do stand-by ou do modo discreto e ao trocar de tela/resolução, eu assento a geometria e repinto a pílula inteira na hora — **sem o senhor precisar abrir/fechar**.
- **Recolher sem cortar**: a janela só encolhe pra pílula quando a animação termina; se a animação travar, um timer de segurança assenta o tamanho final sozinho. Abrir/fechar rápido também termina no estado certo.
## Também entrou: YouTube/app na TV sem erro 400 do Home Assistant

- O erro 400 vinha do `select_source` do Home Assistant: se a entidade da TV **não anuncia o app** (lista de fontes vazia) ou há **TV duplicada** (duas "TV Quarto", uma sem o app), eu mandava o nome cru e ele recusava com 400.
- Agora **abrir YouTube/Spotify/Música/Netflix na TV prefere o ADB pareado** da Philips (confirmo pelo app em foco, como já era no volume). O Home Assistant só entra de reserva e **validado**: escolho a entidade que realmente anuncia o app e, se nenhuma anuncia, **nem chamo** o `select_source`.
- Se o Home Assistant responder **400** mesmo assim, caio pro ADB; se nada confirmar, digo curto e honesto que não confirmei (sem inventar standby nem dizer que abriu) e mando o erro com a causa provável pro correio, como já fazia. Volume, ligar/desligar a TV e YouTube no PC (sem dizer "na tv") seguem iguais.

## Também entrou: colar chave na Conversa guarda, testa e confirma

- Quando eu precisar de chave nova, **peço UMA por vez**: digo curto **qual serviço e por quê** ("tô sem a chave do Groq" / "a chave do Groq não foi aceita"), sem ecoar a antiga. Se vários serviços estiverem sem chave, peço só a primeira, espero o senhor colar/testar, e só então peço a próxima — **nunca lista de chaves de uma vez**. Dá pra dizer **"pula"** ou **"depois"** que eu avanço sem guardar nada e sem repetir em loop.
- **Colar na Conversa** (Groq, Gemini/Google, Home Assistant, Telegram, OpenRouter, NVIDIA, OpenAI, GitHub): intercepto antes de bolha/histórico/memória/diário/cérebro, mostro **mascarado** (••••••••), guardo no **cofre certo** e **testo na hora** com chamada leve. Confirmo curto: "Guardei e testei o Groq, Senhor: chave aceita. Não peço outra." Se for ambígua (ex.: chave do Google), pergunto curto de qual serviço é. Se colar chave de outro serviço, aviso curto e guardo/testo no serviço certo, sem ecoar valor.
- **Chave nova que não passa no teste não apaga a antiga**: testo a candidata antes de trocar; se falhar, mantenho a antiga e confesso. Sem antiga, a guardada fica mesmo se o teste falhar — só apago se o senhor mandar. Erro de teste vai pro correio **sanitizado, sem segredo**.
- **Memória só aponta pro cofre**: o nó na galáxia e o Diário registram **que** a chave de tal serviço está guardada (onde fica, quando guardou/testou) — **nunca o valor**, nem parcial, nem hash. Ao usar, leio do cofre na hora. Pelo **Telegram continuo recusando segredo** sem ecoar/guardar e oriento colar na Conversa do PC.

## Também entrou: memória-galáxia leve, núcleo = Carlos, 3 estilos

- **Núcleo no centro**: o nó central é o **Carlos**, sempre no meio da tela do grafo (mesmo redimensionando/animando); os outros nós orbitam/distribuem ao redor, **sem sair da tela** nem empilhar num canto.
- **3 estilos pra escolher** nos botões da tela **Memória** (28 px, sem combo): **Galáxia** (padrão: fundo estrelado, órbitas suaves, nós como estrelas com brilho por importância), **Rede** (limpo tipo Obsidian, nós/ligações simples) e **Cérebro** (neurônios com dendritos, ligações curvas de sinapse). Troca **na hora**, sem perder nós/edição/relações/merge/delete, e a **escolha persiste** após reinício e atualização. Também por comando: **"grafo galáxia"**, **"grafo rede"**, **"grafo cérebro"**.
- **Leve no seu PC**: desenho QPainter simples, **máximo de nós desenhados** (o resto vira "+N nós", busca acha), **animação pausa fora da aba**/stand-by e degrada pelo governador antes de qualquer coisa — **olhos sempre ligados**.

- Mantido tudo da v7.6.5: agente pessoal com confirmação, biblioteca offline, nome só com certeza alta, foto do reconhecimento no correio, vídeo em trechos no Telegram, **/atualizar primeiro** no menu do bot, bot privado, Home Assistant nas portas 80/8123, TV Philips por ADB, olhos sempre ligados (só "dorme" fecha), tratamento **Senhor**, frases curtas. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.6.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Pílula logo ao ligar (o teste principal)**: reinicia o Ultron (ou o PC) e, **sem abrir/fechar nada antes**, olha a pílula no topo. Ela já tem que nascer certa: **curtinha (não uma barra larga), com rostinho, luzinha e texto centrados e visíveis**. Se nascer bugada de novo, manda **print** desse primeiro momento, sem abrir/fechar antes.
2. **Confere a versão**: abre o painel clicando na pílula e confirma **v7.6.6** na tela **Ultron** (área Atualizar o Ultron) antes de testar o resto.
3. **Fecha o painel e olha a pílula**: fecha/recolhe o painel — a pílula volta curtinha e centrada, sem barra larga, sem conteúdo cortado.
4. **Abre pela pílula**: clica (ou passa o mouse, conforme seu modo) na pílula — o painel abre inteiro; recolhe de novo e confere a pílula outra vez. Repete umas 3 vezes, inclusive rápido.
5. **Stand-by**: fecha o painel de verdade (stand-by) — sigo vivo na pílula certa; clica nela e volto com "Voltei, Senhor." se o stand-by foi longo.
6. **YouTube na TV**: com a Philips ligada, diz **"abre o YouTube na tv"** (Conversa ou Telegram) e **confirma na tela da Philips** que o YouTube abriu — eu só digo que abri se confirmar pelo app em foco, sem erro 400. Testa também **"abre a Netflix na tv"** se quiser.
7. **Chave nova**: quando eu pedir uma chave (ou cola uma chave nova na Conversa) — tem que aparecer **mascarada**, eu digo **"Recebi, Senhor. Guardando e testando."** e depois confirmo curto se **testou ok** ou se **falhou mantendo a antiga**. Confere que eu **não peço a mesma de novo sem motivo**; se pedir outra de outro serviço, é **uma por vez** (diz **"pula"** se não quiser agora). Na tela **Memória** tem que existir o nó **"Chave do <serviço> (cofre)"** apontando onde fica — **sem valor nenhum**.
8. **Galáxia e estilos**: abre a tela **Memória** — o **Carlos tem que estar no centro**, nós ao redor sem sair da tela. Clica **Rede**, depois **Cérebro**, depois **Galáxia**: troca na hora, sem perder nós. Diz **"grafo cérebro"** na Conversa e confere que trocou também. Reinicia e confere que o estilo escolhido **continuou**.
9. **Reinicia e retesta**: reinicia o Ultron e repete os passos 1 a 4, 6, 7 e 8, conferindo a pílula **logo que ela aparecer**, sem abrir/fechar antes.
10. Se qualquer passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/TV/serviços reais): **pílula 165 verificações** (primeiro desenho sem interação, geometria 220/360x36 centrada, abrir/fechar, rápido, animação travada, stand-by, discreto, letreiro, aviso assíncrono recolhido sem quebrar a pílula); **TV 17 verificações** com HA/ADB fakes (ADB ok sem chamar HA, HA 400 validado com fallback e frase honesta, sem source_list nem chama select_source, duplicada escolhendo quem anuncia, validações sem chamar serviço, volume e reconhecimento); **chaves 35 verificações** com fakes (fila uma por vez: 2 faltando pede 1, cola/testa ok pede a 2ª, "pula" avança sem guardar; válida guarda+testa, inválida mantém a antiga, primeira inválida guarda e confessa, ambígua pergunta e associa, Telegram no PC guarda+testa e pelo Telegram recusa sem ecoar, outro serviço avisa, valor fora de histórico/diário/log/relatório); **galáxia/cofre 43 verificações** (nó-apontador sem valor, uso lê do cofre na hora, núcleo Carlos no centro ±2 px inclusive redimensionando, nós dentro dos limites, animação pausa fora da aba e volta, limite de nós, 3 estilos trocando/pintando/persistindo sem perder nós, comando "grafo cérebro/rede"); **smoke offscreen 55 verificações** (10 menus, 18 telas, 12 abas de Configurações, 1 QScrollArea, 0 QComboBox, botões 28 px, versão v7.6.6, /atualizar primeiro, HA 80/8123); py_compile nos **134 .py**; zip aplicado pelo **atualizador da v7.6.5** numa instalação falsa (versão virou v7.6.6, dados/cofres falsos preservados, backup só da anterior). **Não testado no seu Mint real, nem na Philips/HA reais, nem com chaves reais** — o roteiro acima, aí no seu PC, é a confirmação que falta.

---

# Ultron v7.6.5 — Agente pessoal com confirmação: resumo de e-mail e calendário, WhatsApp só com seu sim, câmeras só públicas, permissão por área (base: v7.6.4)

Senhor, entrou o **agente pessoal com confirmação** — sua escolha, ideia **surrupiada com crédito do reel do @wilmacedo.ai** sobre Jarvis pessoal (crédito em `skills-exemplo/agente-pessoal/SKILL.md`, nenhum código de terceiros copiado, nada baixado/instalado de terceiros). Eu resolvo por voz e conversa, mas **confirmo antes de agir pra fora**.

## O que entrou

- **Resumo de e-mail e calendário ("resumo do dia", /resumo no seu Telegram)**: junto seus e-mails não lidos (importante com "!") e sua agenda de hoje — **só o que é seu e só com acesso real configurado** em **Configurações > Google** (seu e-mail + senha de app e o endereço secreto iCal, só leitura). **Sem acesso configurado, eu confesso curto e guio a configuração — nunca finjo que li.** Também valem "tem email novo?", "resumo dos emails", "resumo da agenda" e paráfrases/typos.
- **WhatsApp só com confirmação de contato E texto**: "manda whatsapp pra NOME: texto" (também "manda um zap pra...", "envia mensagem no whatsapp pra NOME dizendo...") mostra **contato e texto exato** e pergunta **"posso mandar?"**. **Sem o seu "sim", zero envio**; recusar não manda nada. **Nome ambíguo** (duas Marias) eu pergunto qual, nunca chuto; contato que eu não conheço eu não invento. **Auto-resposta só por regra que o senhor ensinar e aprovar** ("ensina o whatsapp a responder: <regra>", mostro a regra e peço o sim) — **padrão desligado**. A conversa é local (comando sem cérebro, antes de qualquer cérebro): **nunca vai pra cérebro de nuvem grátis**.
- **Limite honesto do WhatsApp**: a **conexão de verdade ainda não existe** (automatizar o WhatsApp Web por fora é frágil e pode bloquear seu número — não arrisco sua conta). O preparo, a confirmação e as regras valem de verdade; com o seu "sim" eu **confesso que não enviei** em vez de fingir envio. Quando existir caminho oficial e seguro, o transporte liga aqui dentro.
- **Globo e câmeras só públicas e legais** ("cameras publicas", "mostra o globo"): catálogo local de fontes que **o senhor cadastrar confirmando que são públicas** ("adiciona fonte publica: <link https>", peço o sim confirmando que é pública e legal; abrir também só com sim). Só https sem credencial, **nada de rede privada/localhost, nada de câmera privada de terceiro, nada de invadir**. **Ainda não tem nenhuma fonte pública ligada de fábrica** — sem fonte, confesso e ofereço 3 opções com minha escolha declarada (eu escolheria colar o link público oficial).
- **Permissão por área com interruptor**: **Configurações > Agente** (aba "Agente") liga/desliga **E-mail, Calendário, WhatsApp e Globo/câmeras**, cada um com o estado honesto do acesso (configurado ou não). Também por voz: "permissoes do agente", "desliga o acesso ao email", "liga o whatsapp". **Desligado bloqueia a área na hora** — inclusive os comandos antigos "meus emails"/"agenda de hoje" e até uma confirmação de WhatsApp já preparada. O estado persiste após reinício e atualização (`agente_pessoal_estado.json`, local, fora do zip). Aprovado do bot é **barrado** de resumo/permissões/globo/zap/auto-resposta e estranho continua em **silêncio**. Segredo continua nunca em chat/Conversa (a interceptação de sempre). **Diário honesto** só do que aconteceu, sem texto de conversa. Conversa comum não é roubada ("vou mandar um whatsapp pra Maria depois" segue conversa) e **"desliga o acesso ao email" não desliga mais o PC** (antes virava desligar em 30 min!).

Mantido da v7.6.4: biblioteca offline modular (interruptor por módulo, tamanho antes, só baixa com seu sim, fonte futura ainda confessa), nome só com certeza alta, foto do reconhecimento no correio (5 mais novas), movimento sensível até mosca sem falso positivo pessoa, /atualizar primeiro no menu do bot, bot privado, olhos sempre ligados (só "dorme" fecha), tratamento **Senhor**, frases curtas. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/estado da biblioteca/**permissões do agente e config do Google** preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.5.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.6.5** na tela antes de testar o resto.
2. **Abre o agente**: **Configurações > Agente** (aba "Agente"). Tem que listar **E-mail, Calendário, WhatsApp e Globo/câmeras públicas**, todos **Ligado**, cada um dizendo o estado honesto (e-mail/calendário "configurado" ou "sem acesso real ainda"; WhatsApp "sem conexão real ainda"; globo "nenhuma fonte pública ligada ainda") e a auto-resposta **DESLIGADA**.
3. **Resumo**: na Conversa diz **"resumo do dia"**. Se o Google já estiver configurado, listo e-mails não lidos e agenda de hoje; se não estiver, **confesso que não tenho acesso real e guio pra Configurações > Google** — sem inventar e-mail nem compromisso.
4. **Interruptor bloqueia**: na aba Agente clica **Ligado** do **E-mail** (vira **Desligado**), diz **"meus emails"** — tenho que responder que o acesso tá desligado e **não ler nada**. Religa e confere que volta. Diz também **"desliga o acesso ao email"** por voz: desliga só o e-mail, **o PC não desliga**; religa com "liga o acesso ao email".
5. **WhatsApp com confirmação + recusa**: diz **"manda um zap pra <contato marcado>: chego as sete"** — mostro contato e texto exato e pergunto **"posso mandar?"**. Responde **"não"**: nada é enviado. Repete e responde **"sim"**: confesso que **não enviei** porque a conexão real ainda não existe (é o limite honesto). Se tiver dois contatos com o mesmo primeiro nome marcados, diz só o primeiro nome: tenho que **perguntar qual**, sem preparar envio.
6. **Auto-resposta**: diz **"liga a resposta automatica do whatsapp"** — explico que só com regra ensinada. Diz **"ensina o whatsapp a responder: já te respondo"** — mostro a regra e peço o sim; responde **"não"** e ela não vale. Repete com **"sim"**: guardo a regra aprovada e confesso que, sem conexão real, ela ainda não responde ninguém. Desliga com "desliga a resposta automatica do whatsapp".
7. **Globo/câmeras públicas**: diz **"cameras publicas"** — confesso que nenhuma fonte pública tá ligada e ofereço as 3 opções com minha escolha. Tenta **"adiciona fonte publica: http://192.168.0.10/cam"**: tenho que **recusar** (rede privada não é câmera pública). Se tiver um link https público oficial, adiciona ele: peço o sim confirmando que é público e legal antes de cadastrar.
8. **Telegram (seu)**: manda **/resumo** — mesmo resumo do passo 3. Se tiver aprovado no bot, ele pedindo "resumo do dia" ou "manda um zap..." tem que ser **barrado**; estranho, silêncio.
9. **Reinicia o Ultron e confere persistência**: desliga o **Globo** na aba Agente, reinicia, volta em **Configurações > Agente** — tem que continuar **Desligado**; religa depois. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/Telegram/rede reais): **reproduzi o estado da v7.6.4** ("resumo do dia", "tem email novo?", "cameras publicas", "permissoes do agente" e "agente pessoal" caíam no cérebro; "manda um zap pra Maria: ..." só instruía o formato sem preparar; "ensina o whatsapp a responder" só mostrava status sem ensinar regra; e **"desliga o acesso ao email" virava desligar o PC em 30 minutos**); **114 verificações de lógica** com fakes (áreas ligadas de fábrica, 26 paráfrases/typos reconhecidos, 12 conversas comuns sem roubar, resumo sem acesso confessando e guiando, resumo com e-mail/agenda fake, erro de leitura confessado, interruptor bloqueando resumo e persistindo com permissão 600, contato ambíguo sem preparar, "posso mandar?" com contato+texto exato, **sem sim = zero envio**, com sim sem transporte confessando, com sim+transporte fake enviando 1x com Diário só metadado, desligar a área no meio da confirmação bloqueando o envio, auto-resposta desligada de fábrica e regra só valendo aprovada, globo sem fonte confessando com 3 opções e escolha, fonte http/rede privada/localhost/com credencial/porta estranha recusada, cadastrar/abrir fonte só com sim, aprovado barrado nas 9 frases e nas 6 ações, /resumo só do dono e fora da ajuda do aprovado, /atualizar segue primeiro, integração pelos comandos reais sem rede); py_compile nos **134 .py**; **smoke offscreen** com a janela de verdade, **49 verificações** (18 telas e 12 abas de Configurações visitadas sem fechar, aba **Agente** encontrável com 4 interruptores ligando/desligando e persistindo, auto-resposta desligada na tela, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, versão v7.6.5 exibida, "resumo do dia" confessando sem acesso na Conversa, zap preparando com "posso mandar?" e recusa sem enviar nada, "permissoes do agente" listando as áreas); zip aplicado pelo **atualizador da v7.6.4** numa instalação falsa, **13 verificações** (versão virou v7.6.5, agente e skill do @wilmacedo.ai entraram, memória/aprovados/cofre falsos/**permissões do agente, estado do WhatsApp, config do Google e estado da biblioteca falsos** preservados, backup só da anterior). **Não testado no seu Mint/Telegram reais** — o roteiro acima, aí no seu PC, é a confirmação que falta.

---

# Ultron v7.6.4 — Biblioteca offline modular no seu PC: interruptor por módulo, tamanho antes de baixar, só baixa com seu sim (base: v7.6.3)

Senhor, entrou a **biblioteca offline modular** no PC principal — ideia **surrupiada com crédito do NOMAD** (servidor offline modular com interruptores por módulo; crédito registrado em `skills-exemplo/biblioteca-offline/SKILL.md`, nenhum código de terceiros copiado, nada baixado/instalado de terceiros nesta versão).

## O que entrou

- **Tela nova: Configurações > Biblioteca** (aba "Biblioteca"): catálogo local de módulos offline, cada um com nome simples, pra que serve, **tamanho antes de baixar** e estado (ligado/desligado/baixado/não baixado), com **interruptor visível** por módulo.
- **Catálogo**: **Essencial do Ultron** (comandos locais, memória, diário e olhos — já no PC, **ligado por padrão e não desliga**, só o "dorme" fecha os olhos); **Leis do Brasil (resumo)** e **Mapa de Itaguaí** (já estão no PC, desligados até o senhor ligar); e os pacotes pra baixar quando houver fonte: **Primeiros socorros (~15 MB)**, **Receitas offline (~25 MB)**, **Manual da moto (~30 MB)**, **Dicionário de português (~40 MB)** e **Enciclopédia resumida (~800 MB, pesada)** — tamanhos **estimados**, mostrados antes de qualquer download.
- **Opcional desligado por padrão**: desligado = não roda nem é consultado; religar restaura. O estado dos interruptores **persiste após reinício e atualização** (`biblioteca_offline_estado.json`, local, fora do zip; pacotes baixados em `biblioteca-offline/` também sobrevivem).
- **Baixar só com aprovação dele, por pacote**: "baixa <pacote>" ou o botão **Baixar** mostra o tamanho e pede o **"sim"** (na tela, o 1º clique arma mostrando o tamanho e o 2º clique confirma). **Sem o sim, zero download.** Recusar não baixa nada. Com o sim, confiro o espaço em disco antes e o checksum depois; falha apaga o parcial e confesso curto. Nunca sudo, nunca download pesado automático.
- **Limite honesto**: os pacotes futuros **ainda não têm fonte segura ligada** (endereço https + checksum no catálogo). Pedir pra baixar um deles mostra o tamanho, pede o sim e, com o sim, eu **confesso que a fonte ainda não está ligada — não baixo nada e não finjo**. O motor de download já está pronto e testado com fakes; quando uma fonte real e segura entrar, o mesmo fluxo baixa de verdade, um pacote por vez, só com seu sim.
- **Comandos locais sem cérebro** (Conversa e seu Telegram, com paráfrases/typos): **"biblioteca offline"**, **"o que tem offline?"**, **"liga/desliga <módulo>"** (ex.: "liga o módulo leis"), **"baixa <pacote>"** (tamanho + sim); também **/biblioteca** no menu do bot, só seu. Conversa comum não é roubada ("vou na biblioteca", "baixa o volume", "liga a luz" seguem como sempre — e "desliga o módulo leis" não vira mais desligar o PC). Aprovado do bot é **barrado** de listar/ligar/desligar/baixar módulo e estranho continua em **silêncio**. Diário só do que aconteceu.

Mantido da v7.6.3: nome só com certeza alta (de madrugada não confundo o Senhor com a Yasmin), foto do reconhecimento no correio (5 mais novas ficam), presença/movimento em dois níveis (mosca = movimento pequeno, não pessoa), /atualizar primeiro no menu do bot, bot privado, olhos sempre ligados (só "dorme" fecha), entrada/saída 1 aviso por episódio, tratamento **Senhor**, frases curtas. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/áreas do quarto/miniatura da cama vazia/estado da biblioteca preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.4.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.6.4** na tela antes de testar o resto.
2. **Abre a biblioteca**: **Configurações > Biblioteca** (aba "Biblioteca"). Tem que listar os 8 módulos com tamanho e estado: **Essencial ligado** ("Sempre ligado"), o resto **desligado**; Leis e Mapa "no PC", os outros "não baixado" com o tamanho (~15 MB até ~800 MB).
3. **Interruptor**: clica em **Desligado** do **Leis do Brasil** — vira **Ligado**. Clica de novo — volta a **Desligado**. Tenta o Essencial: ele não desliga.
4. **Tamanho antes + aprovação**: clica **Baixar** no **Dicionário** — eu mostro **~40 MB** e peço confirmação, **sem baixar nada**. Clica em outro lugar (ou fecha e volta): nada baixado. Repete e clica **Confirmar ~40 MB?**: eu confesso que a fonte segura ainda não está ligada e que **não baixei nada** (é o limite honesto desta versão).
5. **Comando na Conversa**: diz **"o que tem offline?"** — listo módulos, tamanhos e interruptores. Diz **"liga o módulo leis"** e confere na tela que ligou; **"desliga o módulo leis"** desliga (e **não** desliga o PC!).
6. **Baixar pela conversa + recusa**: diz **"baixa o pacote dicionario"** — mostro ~40 MB e peço o sim. Responde **"não"**: respondo que não baixei nada. Repete e responde **"sim"**: confesso a fonte ainda não ligada, sem fingir download.
7. **Telegram (seu)**: manda **/biblioteca** — mesma lista. Se tiver aprovado no bot, ele pedindo "biblioteca offline" tem que ser barrado; estranho, silêncio.
8. **Reinicia o Ultron e confere persistência**: liga o **Mapa de Itaguaí** na tela, reinicia, volta em **Configurações > Biblioteca** — tem que continuar **Ligado**, e o Essencial ligado como sempre. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/Telegram/rede reais): **reproduzi o estado da v7.6.3** (sem biblioteca: "biblioteca offline" caía no cérebro, "desliga o módulo leis" virava **desligar o PC** e "liga o módulo leis" caía no instalador); **82 verificações de lógica** com fakes (essencial ligado/resto desligado de fábrica, essencial não desliga nem com estado mexido, interruptor liga/desliga/religa e persiste no disco com permissão 600, ligado sem baixar não roda, **sem sim = zero download e zero rede**, tamanho mostrado antes, com sim sem fonte confessa sem baixar, motor com fonte fake: sem espaço não baixa, checksum errado apaga e confessa, http não vale, checksum certo baixa e registra, 17 paráfrases/typos reconhecidos, 14 conversas comuns sem roubar, aprovado barrado nas 5 frases e nas ações, /biblioteca só do dono e fora da ajuda do aprovado, /atualizar segue primeiro); py_compile nos **132 .py**; **smoke offscreen** com a janela de verdade, **30 verificações** (18 telas e 11 abas de Configurações visitadas sem fechar, aba **Biblioteca** encontrável com 8 módulos/tamanhos/estados, interruptor da tela ligando/desligando e persistindo, Baixar armando com tamanho no 1º clique sem baixar e confessando sem fonte no 2º, 1 QScrollArea só na Conversa, 0 QComboBox, botões de 28 px, versão v7.6.4 exibida, "biblioteca offline" e "baixa o pacote dicionario" + recusa na Conversa sem baixar nada); zip aplicado pelo **atualizador da v7.6.3** numa instalação falsa, **13 verificações** (versão virou v7.6.4, biblioteca e skill do NOMAD entraram, memória/aprovados/cofres falsos/áreas do quarto/miniatura da cama vazia/**estado da biblioteca e pacote baixado falsos** preservados, backup só da anterior). **Não testado no seu Mint/Telegram reais** — o roteiro acima, aí no seu PC, é a confirmação que falta.

---

# Ultron v7.6.3 — De madrugada eu não confundo mais o Senhor com a Yasmin; foto do reconhecimento no correio, 5 mais novas ficam (base: v7.6.2)

Senhor, de madrugada, com o senhor **dormindo sozinho na cama em luz baixa**, eu mandei no Telegram duas vezes *"Oi, Yasmin! Fiquei rosa pra você."* (05:20 e 05:34). Errei feio: era o senhor, não ela. Consertei a causa, não só o sintoma — e entrou o pedido novo: **quando eu reconhecer alguém com certeza alta, mando foto + legenda pro correio, mantendo as 5 fotos mais novas lá**.

## O que estava errado (reproduzi aqui com fakes, na v7.6.2)

- Meu limiar de nome era o mesmo no claro e no escuro (Yasmin até distância 50, demais até 55). Rosto deitado, pequeno e mal iluminado casou "Yasmin" com distância 48 — e **uma leitura só já virava nome** na presença/identidade.
- Não havia qualidade mínima do rosto: caixa de 44 px, escura e sem contraste nomeava igual a rosto bom. O realce de luz baixa amplifica ruído e a distância LBPH mente.
- O rosa entrava com 3 leituras seguidas (rosto parado dormindo gera 3 fácil), **saía com uma piscada de ~30 segundos** e a saudação só tinha trava de 10 minutos — por isso 05:20 e 05:34, duas saudações no mesmo sono.

## O que mudou — nome só com certeza alta de verdade

- **Limiar mais estrito**: Yasmin até **45**, demais nomes até **50** — e a **luz baixa aperta mais** (brilho abaixo de 45 aperta 7, abaixo de 25 aperta 12; **escuro de verdade, ninguém ganha nome**). Na cena da madrugada, distância 48 em luz baixa agora é **pessoa sem nome**.
- **Qualidade mínima do rosto**: tamanho (60 px), luz na cara, contraste e nitidez do recorte cru. Rosto fraco, deitado, borrado ou escuro = **pessoa sem nome, nunca Yasmin nem Carlos** — a presença e o movimento continuam valendo, só o nome não sai.
- **Confirmação em quadros consistentes**: nome só depois de **4 leituras distintas** do mesmo nome na mesma caixa (vale pros olhos, prévia e vigia). Flicker forte/fraco não acumula; releitura da foto não conta. Na prática, reconhecer pelo nome demora uns **6–10 segundos** a mais — em troca, não invento mais ninguém.
- **Rosa/roxo da Yasmin**: entra só com essa certeza toda; **sai só após 60 segundos contínuos sem ela** (piscada de quem dorme não fecha o episódio). **Saudação uma vez por episódio**, com piso de 30 minutos entre saudações — só saúdo de novo depois de saída confirmada e retorno. De madrugada, escuro ou imóvel, reconhecimento fraco não saúda nem fica rosa. Se o senhor disser **"é a Yasmin"**, continua valendo na hora, como sempre.
- **Foto do reconhecimento no correio (pedido novo)**: reconheci alguém com certeza alta → posto **foto + legenda honesta** (quem, distância, hora) no **/Ultron-Correio**, **uma por episódio** de reconhecimento (flicker e reinício não repetem; falha tenta de novo em 3 min). No correio ficam as **5 fotos/prints mais novos** (foto com a legenda dela conta como um item); apago só os mais velhos além dos 5. **Zip atual, carta, log, diário e pedido nunca são tocados, e no Telegram nada é apagado.** Reconhecimento fraco/sem nome **não** posta foto. É automático dos meus olhos — aprovado e estranho do bot não têm papel nisso. Pra desligar: `foto_reconhecimento_correio: false` no `olhos_avisos.json`.

**Limites honestos**: com o limiar mais estrito, em luz bem baixa eu posso demorar mais pra reconhecer o senhor pelo nome (ou ficar no "pessoa sem nome") — prefiro confessar a inventar. Se a Yasmin de verdade aparecer no escuro total, também não nomeio: acende uma luzinha que eu reconheço. Com a prévia da Proteção aberta, a foto do reconhecimento espera os olhos retomarem a câmera.

Mantido da v7.6.2: presença/movimento em dois níveis (mosca/dedo = movimento pequeno, não pessoa, sem aviso), mãos levantadas em luz baixa, fusão de sinais fracos, foto/vídeo no Telegram, /atualizar primeiro no menu do bot, bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), olhos sempre ligados (só "dorme" fecha), entrada/saída 1 aviso por episódio, tratamento **Senhor**, frases curtas. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/áreas do quarto/miniatura da cama vazia preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.3.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.6.3** na tela antes de testar o resto.
2. **Deitado em luz baixa (a cena do erro)**: apaga a luz forte, deixa só a luz fraca de sempre, deita na cama sozinho e fica quieto uns 2 minutos. Eu **não** posso ficar rosa nem mandar "Oi, Yasmin" no Telegram. Pede **/foto**: a legenda tem que dizer pessoa sem nome (ou reconhecer o senhor, se o rosto estiver bom) — nunca Yasmin.
3. **Reconhecimento forte**: acende a luz, olha pra câmera de frente por uns 10 segundos. Tenho que reconhecer o senhor pelo nome (pode demorar uns segundos a mais que antes — é a confirmação em quadros).
4. **Foto no correio**: depois do passo 3, confere a pasta **/Ultron-Correio** no Dropbox: tem que ter a foto nova com a legenda ("Reconheci Carlos com certeza alta…") e no máximo as **5 fotos/prints mais novos** — zip, cartas e logs continuam lá. No Telegram, nada some.
5. **Sem spam**: continua na frente da câmera mais 2 minutos — nenhuma foto nova do mesmo episódio no correio, nenhuma saudação repetida.
6. **Sai e volta**: sai do quarto por uns minutos (saída avisa 1 vez), volta e olha pra câmera com luz boa — entrada avisa **1 vez**, e uma foto nova do reconhecimento pode ir pro correio (episódio novo).
7. **Yasmin de verdade, se ela estiver aí**: com luz boa, ela na frente da câmera por uns 10 segundos — aí sim fico rosa/roxo e saúdo **uma vez**. Se ela sair e voltar rápido, não repito a saudação.
8. **Mosca/movimento pequeno**: mexe só um dedo em luz baixa e pergunta "tem movimento aí?" — noto o movimento pequeno, sem virar pessoa nem aviso.
9. **Reinicia o Ultron e retesta** os passos 2 e 3, sem ensinar nada outra vez. Se algum passo parecer errado, manda **print** (da foto/legenda/resposta) que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/câmera/Telegram/Dropbox reais): **reproduzi a falha na v7.6.2** com fakes (1 leitura fraca em luz baixa nomeava Yasmin; flicker de 36 s fechava o episódio; saudação repetia aos 14 min); **52 verificações de lógica** com fakes (madrugada sem nome, limiares 45/38/escuro, qualidade barra pequeno/escuro/liso, Yasmin forte só na 4ª leitura, flicker não acumula, releitura não avança, Carlos fraco sem nome e forte confirmando, rosa entra/sai por episódio com saudação 1x e piso de 30 min, saída+retorno saudando, manual "é a Yasmin" valendo, identidade fraca = ninguém, detector sem nome inventado, filtro/legenda/episódio da foto do correio com retentativa e reinício sem repostar, **retenção 5: a 6ª foto apaga só a mais velha (jpg+md), 5 ficam, zip/carta/log/diário/pedido intactos, print entra na mesma conta**, mosca = movimento pequeno sem virar pessoa, cama vazia sem pessoa); py_compile nos **130 .py**; **smoke offscreen** com a janela de verdade, **12 verificações** (10 menus e 18 telas visitados sem fechar, 1 QScrollArea só na Conversa, 0 QComboBox, 102 botões visíveis únicos todos de 28 px, versão v7.6.3 exibida, Yasmin fraca não fica rosa nem saúda, forte fica rosa e saúda 1x sem repetir); zip aplicado pelo **atualizador da v7.6.2** numa instalação falsa, **16 verificações** (versão virou v7.6.3, memória/aprovados/cofres falsos/áreas do quarto/estado da foto/rostos falsos/miniatura da cama vazia preservados, backup só da anterior). **Não testado no seu Mint/câmera/Telegram/Dropbox reais** — o roteiro acima, aí na sua cama, é a confirmação que falta.

---

# Ultron v7.6.2 — Mãos levantadas em luz baixa eu vejo; sensível até mosca, sem falso positivo pessoa (base: v7.6.1)

Senhor, o senhor deitou com as **duas mãos levantadas** em luz baixa, perguntou "Viu que estou com as duas mãos levantadas?" e eu não tinha visto. E pediu: **"Sensível até mosca, mas sem falso positivo pessoa."** Consertei os dois, leve, sem câmera nova e sem inventar nome.

## O que estava errado
Reproduzi aqui com quadro sintético igual à cena: cama em luz baixa, dois braços finos levantados mexendo devagar, delta pequeno contra a parede escura e ruído de câmera. A v7.6.1 **não confirmava** (ficava em "blob pequeno"/pouca luz). Causas: meu limiar era 3,5× a mediana da diferença borrada — o **piso de ruído da câmera no escuro virava limiar alto demais** e a mão de delta pequeno nunca passava; braço fino de 2–3 pixels diluía no blur; **mãos paradas levantadas não geram diferença** entre quadros; e, sem área ensinada, mãos mexendo no mesmo lugar podiam virar "objeto repetitivo" (ventilador).

## O que mudou — dois níveis, sem confundir
- **Nível 1, movimento bruto/pequeno — sensível até mosca**: realce gamma só pra análise (a foto enviada não muda), diferença **com sinal** borrada ao longo de cada eixo (braço fino vertical mexendo de lado não dilui), limiar calculado pelo **ruído real do quadro** (não mais múltiplo do piso de ruído), células menores e blob mínimo minúsculo. Mosca, inseto e dedo mexendo eu **noto** — mas isso **não é pessoa**: não gera aviso de entrada, não manda Telegram sozinho e não vira nome. Só aparece quando o senhor pergunta ("tem movimento aí?" / **/movimento** responde **"Vejo um movimento pequeno aí, Senhor — não parece pessoa."**) ou na legenda da foto, curta e honesta.
- **Nível 2, pessoa — só com prova**: blob plausível de braço/cabeça/perna (alongado ou área com preenchimento; **as duas mãos somam**; dedo sozinho fica no nível pequeno), **score temporal com decaimento** (2 movimentos fortes ou 3 fracos confirmam; movimento intermitente acumula em vez de zerar; ruído em lugar aleatório não soma cheio) e localização/área ensinada quando houver. Confirmando, a legenda diz **"Vejo movimento de uma pessoa na cama, Senhor. Não reconheci o rosto."** — nome continua só com rosto forte, Yasmin rosa/roxo só com certeza alta.
- **Mãos levantadas paradas**: silhueta vertical fina acima da cama vira sinal próprio. Sozinha, confesso sem negar: **"Vejo uma silhueta levantada na cama — pode ter alguém que eu não confirmei."** Combinada com movimento fraco acumulando, respiração, Haar fraco ou cama diferente da vazia, confirma pessoa sem nome. Quem mexeu as mãos e parou levantado **não some**: a presença segura um tempo. Travesseiro/roupa larga parada na cama não entra.
- **Leitura mais frequente em luz baixa**: entre as leituras cheias dos olhos, uma leitura leve só de movimento (quadro 160×120, sem Haar) pra mão devagar acumular sem esperar o ciclo inteiro. Se o PC pesar, degrado essa leitura primeiro — **olhos sempre ligados, só "dorme" fecha**, como sempre. Nada pesado baixado/instalado (MediaPipe/UniFace seguem só ideia registrada, com peso/licença a conferir e seu "sim" antes).
- **Sem falso positivo**: cama vazia em luz baixa com ruído, flicker de TV e luz acendendo/apagando (respondo "mudança de luz", não pessoa), ruído de câmera no escuro, escuro total (confesso que não dá pra dizer), objeto parado e ventilador/cortina repetitivo fora de área continuam sem virar pessoa. Entrada/saída seguem **1 aviso por episódio**, depois silêncio tentando reconhecer. **"Ninguém" só com luz boa, quadro vazio e sem movimento**; em pouca luz, confesso a incerteza. Aprovado do bot continua **barrado** de movimento/presença e estranho em **silêncio**.

**Limites honestos**: mosca muito pequena/longe ou escuro total continuam difíceis — aí confesso em vez de inventar. Cortina/ventilador **dentro** de área de pessoa ensinada pode me enganar mais fácil que fora dela. E mãos totalmente paradas, sem nenhum outro sinal, ficam como silhueta confessada — não chamo de pessoa só por isso, pra objeto parecido não virar gente.

Mantido da v7.6.1: "tem movimento aí?"/**/movimento** local sem cérebro, fusão de sinais fracos (respiração, cama diferente da vazia aprendida no claro, silhueta deitada, Haar girado fraco), "manda a foto pro correio" com legenda, áreas do quarto ensináveis, /atualizar primeiro no menu do bot, bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), olhos sempre ligados (só "dorme" fecha), presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/áreas do quarto/miniatura da cama vazia preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.2.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.6.2** na tela antes de testar o resto.
2. **Duas mãos levantadas mexendo devagar**: deita na cama em luz baixa, levanta as duas mãos e mexe devagar por **6–10 segundos**; pergunta **/movimento** e pede **/foto** no Telegram. Tenho que responder que vejo movimento e a legenda tem que dizer **"Vejo movimento de uma pessoa na cama, Senhor. Não reconheci o rosto."** (ou reconhecer o senhor, se o rosto estiver bom) — nunca "não vejo ninguém" com o senhor aí.
3. **Mãos levantadas paradas**: continua deitado com as mãos levantadas, agora **paradas** por uns 15 segundos, e pede /foto de novo — não posso dizer que o senhor saiu; no máximo confesso a silhueta levantada/pouca luz, sem enxurrada de avisos.
4. **Só mão/dedo e movimento bem pequeno**: mexe só um dedo ou a mão bem devagar e pergunta "tem movimento aí?" — o esperado é eu **notar o movimento** (pequeno/fraco), mas só chamar de **pessoa** com corpo/braço mexendo. Se passar uma mosca, ela não pode virar aviso de entrada.
5. **Cama vazia em luz baixa**: levanta, deixa a cama vazia com a mesma luz fraca, espera uns 15 segundos e pede /foto + /movimento — **não** posso dizer que tem pessoa/movimento de pessoa na cama.
6. **TV/flicker, se tiver**: com a TV ligada piscando e ninguém no quarto, espera uns 15 segundos e pergunta "tem movimento aí?" — flicker da TV não pode virar pessoa.
7. **Sai e volta**: sai do quarto por uns minutos com a luz acesa (saída avisa 1 vez), volta e deita levantando as mãos em luz baixa — entrada avisa **1 vez só**, sem enxurrada.
8. **Reinicia o Ultron e retesta**: deitado em luz baixa, mãos levantadas mexendo devagar por 6–10 segundos, /movimento e /foto de novo, sem ensinar nada outra vez. Se algum passo parecer errado, manda **print** (da foto/legenda/resposta) que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/câmera/Telegram reais): reproduzi a falha na v7.6.1 com quadro sintético (mãos finas mexendo devagar, delta pequeno, ruído de câmera: não confirmava; mãos paradas levantadas: não via); **80 verificações de lógica** com fakes (mãos mexendo devagar confirmando pessoa sem nome com/sem área ensinada, movimento intermitente acumulando, 1 frame isolado sem confirmar, mãos paradas virando silhueta levantada confessada e confirmando combinada com Haar fraco, parar levantado segurando presença, **mosca cruzando = movimento pequeno sim, pessoa não, nenhum aviso**, dedo pequeno notado sem virar pessoa, cama vazia com ruído em 3 níveis/flicker global e de TV/ruído escuro/escuro total/objeto parado na cama/objeto repetitivo sem falso positivo, sair limpando e voltar confirmando, releitura da foto sem avançar histórico, "dorme" apagando, legenda nos 3 estados + mosca + silhueta sem nome inventado, comando e textos de estado incluindo movimento pequeno/silhueta/mudança de luz, olhos integrados com detectores falsos vendo as mãos e não vendo a mosca como pessoa, leitura intermediária em luz baixa degradando com governador alto, detector com no máximo 1 aviso e nenhum aviso pra mosca, aprovado barrado e /movimento só do dono; analisador a ~15 ms por leitura aqui, não no seu A10); py_compile nos **130 .py**; **smoke offscreen** com a janela de verdade, **37 verificações** (18 telas e 10 menus visitados sem fechar, 1 QScrollArea só na Conversa, 0 QComboBox, 96 botões visíveis únicos todos de 28 px, versão v7.6.2 exibida, "tem movimento aí?" na Conversa e /movimento + frase no Telegram falso do dono sem cérebro, /ajuda do dono citando /movimento, aprovada barrada nas 3 frases e sem /movimento na ajuda dela, estranho em silêncio, zero cérebro no fluxo inteiro); zip aplicado pelo **atualizador da v7.6.1** numa instalação falsa, **14 verificações** (versão virou v7.6.2, memória/aprovados/cofres falsos/áreas do quarto/miniatura da cama vazia/última foto/rostos falsos preservados, backup só da anterior). **Não testado no seu Mint/câmera/Telegram reais** — o roteiro acima, aí na sua cama, é a confirmação que falta.

---

# Ultron v7.6.1 — "Faz ele detectar movimento" (base: v7.5.9)

Senhor, o senhor pediu: **"Faz ele detectar movimento"** — deitado na cama em luz baixa, a legenda ainda disse que não via ninguém com o senhor aí. Agora movimento de pessoa é sinal de primeira classe, leve, sem câmera nova e sem inventar nome.

## O que estava errado
Movimento já existia em pedaços, mas nenhum confirmava sozinho: o MOG2 absorve como fundo quem já estava deitado, o blob de movimento precisava ser do tamanho do corpo inteiro (braço/cabeça/perna mexendo debaixo do cobertor é menor), e a fusão de sinais fracos da v7.5.9 tratava o micro-movimento só como "respiração" de apoio — precisava de silhueta/referência/Haar junto. Reproduzi aqui: braço mexendo em luz baixa por muitas leituras ficava só nos 3 pontos da respiração e **nunca confirmava pessoa**.

## O que mudou — movimento de pessoa
- **Movimento localizado e sustentado confirma pessoa sem nome** (`presenca_fraca.py`, mesmo quadro reduzido a 160×120 na thread dos olhos, só numpy que já vem com o OpenCV, ~5 ms por leitura nos testes aqui — não no seu A10): comparo um quadro com o anterior, agrupo o que mexeu num blob de tamanho plausível de pessoa/parte dela e comparo com o resto do quadro. Mexendo em **3 de 5 leituras** (uns 6–10 segundos), confirmo — inclusive deitado mexendo braço/cabeça/perna em luz baixa, sem rosto e sem corpo Haar. **1 frame isolado não confirma**; sinal fraco confessa incerteza.
- **Área ensinada manda**: movimento na cama/porta/PC/mesa/janela conta com limiar menor e a legenda diz onde: **"Vejo movimento de uma pessoa na cama, Senhor. Não reconheci o rosto."** Sem área ensinada, confirmo sem inventar lugar. **Nome nunca sai do movimento** — Carlos/Yasmin continuam só com rosto forte, Yasmin rosa/roxo só com certeza alta.
- **O que eu rejeito**: flicker de TV e mudança global de luz (mexeu o quadro todo ou um retângulo de tela de sinal único), ruído de câmera no escuro (diff espalhado, sem blob), movimento minúsculo isolado e objeto repetitivo de caixa estável fora das áreas de pessoa (ventilador/cortina). Escuro total eu confesso que não dá pra dizer. Parado depois de mover, a presença segura pela persistência de sempre, sem spam; entrada/saída continuam **1 aviso por episódio**, depois silêncio tentando reconhecer. **"Ninguém" só com luz boa, quadro vazio e sem movimento.**
- **"Tem movimento aí?"** é comando local instantâneo, sem cérebro, na Conversa e no seu Telegram — vale "detectou movimento?", "tá se mexendo alguém?", typo e paráfrase; também **/movimento** no menu do bot e na **/ajuda** sua. Respondo o estado real: movimento agora / movimento fraco / sem movimento / pouca luz / olhos fechados. Aprovado do bot é **barrado** (presença da casa é só sua) e estranho continua em **silêncio**. Conversa comum não é roubada: "o ventilador tá se mexendo" e "movimento do carro" seguem conversa.
- **Ideias surrupiadas com crédito** (pesquisa no GitHub, como o senhor pediu): frame differencing com blur + área mínima de blob + zonas de gatilho + cooldown anti-spam, de projetos MIT (FedeHide/python-motion-detector e holydynamited/CameraSecuritySystem) — **conceito, nenhum código copiado, nada baixado/instalado**. Optical flow e YOLO ficaram de fora por peso no seu PC. Detalhe com links e o que não foi usado em `skills-exemplo/deteccao-movimento/SKILL.md`.

**Limites honestos**: movimento muito pequeno/lento demais ou escuro total continuam difíceis — aí confesso em vez de negar o senhor. Cortina/ventilador **dentro** de área de pessoa ensinada (ex.: janela) pode me enganar mais fácil que fora dela. E preciso de uns **6–10 segundos** de movimento sustentado pra confirmar; um aceno único e rápido pode ficar só como "movimento fraco".

Mantido da v7.5.9: fusão de sinais fracos (respiração, cama diferente da vazia aprendida no claro, silhueta deitada, Haar girado fraco), "manda a foto pro correio" com legenda, áreas do quarto ensináveis, /atualizar primeiro no menu do bot, bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), olhos sempre ligados (só "dorme" fecha), presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/áreas do quarto/miniatura da cama vazia preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.6.1.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.6.1** na tela antes de testar o resto.
2. **Deitado em luz baixa mexendo o braço**: apaga a luz forte, deixa só a luz fraca de sempre, deita na cama e mexe braço/cabeça/perna devagar por uns **10 segundos**; pede **/foto** no Telegram. A legenda tem que dizer **"Vejo movimento de uma pessoa na cama, Senhor. Não reconheci o rosto."** (ou reconhecer o senhor, se o rosto estiver bom) — nunca "não vejo ninguém" com o senhor mexendo aí. Pergunta também **"tem movimento aí?"** — tenho que responder que vejo movimento.
3. **Parado**: fica quieto deitado uns 30 segundos e pede /foto de novo — não posso dizer que o senhor saiu nem gerar enxurrada de avisos; no máximo confesso a pouca luz.
4. **Cama vazia em luz baixa**: levanta, deixa a cama vazia com a mesma luz fraca, espera uns 15 segundos e pede /foto — **não** posso dizer que tem movimento de pessoa na cama.
5. **TV/flicker, se tiver**: com a TV ligada piscando e ninguém no quarto, espera uns 15 segundos e pergunta "tem movimento aí?" — flicker da TV não pode virar pessoa.
6. **Sai e volta**: sai do quarto por uns minutos com a luz acesa (saída avisa 1 vez), volta e deita mexendo em luz baixa — entrada avisa **1 vez só**, sem enxurrada.
7. **Reinicia o Ultron e retesta**: deitado em luz baixa mexendo o braço por 10 segundos, /foto e "tem movimento aí?" de novo, sem ensinar nada outra vez. Se algum passo parecer errado, manda **print** (da foto/legenda/resposta) que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/Telegram/câmera reais): reproduzi o caso na v7.5.9 com quadro sintético (braço mexendo em luz baixa por 14 leituras: só respiração fraca, nunca confirmava); **69 verificações de lógica** com fakes (movimento sustentado confirmando pessoa sem nome com/sem área, na porta sem virar cama e no claro; 1–2 leituras sem confirmar; flicker global e de TV localizado, ruído no escuro, escuro total incerto, 1 frame isolado, objeto repetitivo estável e cama vazia sem falso positivo; parado depois de mover mantendo presença e saída limpando, volta confirmando de novo, releitura da foto sem avançar histórico, "dorme" apagando movimento; legenda de movimento com área sem nome/fraco confessando/"ninguém" só com luz boa sem movimento/nome fraco fora; comando de movimento em 10 paráfrases/typos e 8 conversas comuns sem roubar, textos de estado confirmado/fraco/sem movimento/pouca luz/escuro/olhos fechados/sem leitura; olhos integrados com detectores falsos virando pessoa sem nome na cama e estado de movimento; detector com no máximo 1 aviso de entrada e contagem sem nome inventado; aprovado barrado no texto e na ação, /movimento só do dono e fora da ajuda do aprovado, ajuda local citando movimento; analisador a ~5 ms por leitura aqui, não no seu A10); py_compile nos **130 .py**; **smoke offscreen** com a janela de verdade, **37 verificações** (18 telas e 10 menus visitados sem fechar, 1 QScrollArea só na Conversa, 0 QComboBox, 96 botões visíveis únicos todos de 28 px, versão v7.6.1 exibida, "tem movimento aí?" na Conversa e /movimento + frase no Telegram falso do dono sem cérebro, /ajuda do dono citando /movimento, aprovada barrada nas 3 frases e sem /movimento na ajuda dela, estranho em silêncio, zero cérebro no fluxo inteiro); zip aplicado pelo **atualizador da v7.5.9** numa instalação falsa, **13 verificações** (versão virou v7.6.1, skill de movimento entrou, memória/aprovados/cofres falsos/áreas do quarto/miniatura da cama vazia/última foto/rostos falsos preservados, backup só da anterior). **Não testado no seu Mint/câmera/Telegram reais** — o roteiro acima, aí na sua cama, é a confirmação que falta.

---

# Ultron v7.5.9 — Deitado coberto em luz baixa, eu reconheço que tem gente (base: v7.5.8)

Senhor, o senhor pediu: **"Faça algo a mais pra reconhecer que tem gente"** — deitado na cama em luz baixa, o /foto respondeu **"Tá com pouca luz e não reconheci ninguém — pode ter alguém que eu não vi"** com o senhor aí. Fiz algo a mais, leve, sem câmera nova e sem inventar nome.

## O que estava errado
Cada sinal fraco era **descartado sozinho**: o detector de rosto/corpo falha com o corpo coberto pelo cobertor, o detector de movimento **absorve como fundo** quem já estava deitado e imóvel, o blob da respiração é pequeno demais pra contar como pessoa, e a foto relia o mesmo quadro uma vez só. Nenhum sinal sozinho prova gente — mas juntos, provam.

## O que mudou — junto os sinais fracos
- **Fusão de presença fraca** (`presenca_fraca.py`, novo, só com o numpy que já vem com o OpenCV do seu PC, quadro reduzido a 160×120 na thread dos olhos, ~5 ms por leitura nos testes aqui): junto **respiração/micro-movimento localizado** na área da cama (repetido em várias leituras e comparado com o resto do quadro, pra ruído e flicker de TV não contarem), **cama diferente da cama vazia** que aprendi, **silhueta larga e baixa** do corpo coberto, **borda longa** desse monte e o **Haar girado fraco** como apoio. Confirmo pessoa só com sinais de famílias diferentes **e** um sinal que objeto parado não tem: respiração persistente, ou cama bem diferente da vazia na área ensinada.
- **Legenda certa**: confirmando, o /foto diz **"Vejo uma pessoa na cama, Senhor. Não reconheci o rosto."** — nome (Carlos/Yasmin) continua só com rosto forte, como sempre; rosto fraco continua pessoa sem nome, e Yasmin rosa/roxo só com certeza alta. Se o sinal estiver fraco demais pra confirmar, confesso sem negar o senhor: **"pode ter alguém na cama que eu não confirmei"**. **"Ninguém" só com luz boa e quadro vazio de verdade.**
- **Cama vazia aprendida só no claro**: com a luz acesa e a cama vazia de verdade, guardo uma **miniatura borrada 160×120 da cama vazia** (arquivo local com permissão 600, só no seu PC — nunca vai pro zip nem pro correio) pra comparar à noite. Com o senhor deitado em luz baixa eu **nunca** aprendo essa referência, senão aprenderia seu corpo como fundo. Ensinar a área ("estou na cama") continua igual e não aprende referência, porque o senhor está nela.
- **Sem falso positivo e sem spam**: cobertor, travesseiro e objeto parado (na cama ou fora dela) não viram gente nos testes; entrada/saída continuam **1 aviso por episódio**, com histerese pra não oscilar (dormindo não vira "saiu", e sair limpa a presença). O aviso de pessoa sem nome agora diz **"Vejo uma pessoa na cama, Carlos. Não reconheci o rosto."** em vez de "rosto desconhecido" quando não há rosto. **"Estou na cama"** e o ensino de áreas continuam funcionando; aprovado do bot continua **barrado** de foto/presença e estranho em **silêncio**. Olhos sempre ligados, só **"dorme"** fecha (e apaga a presença fraca); se a análise ficar lenta, degrado o Haar fraco antes de qualquer olho fechar. **Nada pesado baixado/instalado.**

**Limites honestos**: escuro total (câmera só com ruído) continua difícil — aí confesso que não dá pra dizer. Um **objeto comprido parado na cama** (um rolo de cobertor do tamanho de gente) pode me enganar se a cama ensinada estiver bem diferente da vazia; é a respiração que separa gente de objeto. E logo que o Ultron liga com o senhor já deitado, preciso de **uns 10–15 segundos** de leituras pra juntar a respiração antes de confirmar.

Mantido da v7.5.8: "manda a foto pro correio" posta foto + legenda (só a mais nova lá, Telegram nada apagado), áreas do quarto ensináveis, /atualizar primeiro no menu do bot, "abre o youtube na tv" na TV pelo ADB confirmado, /print e /printtv, bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), "me mostre seus olhos ao vivo" local sem cérebro, TV Philips reconecta e confirma o efeito, erro meu vai pra Muse no correio, Home Assistant nas portas 80/8123, "arruma a tela", foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" local, olhos sempre abertos (só "dorme" do dono fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/áreas do quarto/miniatura da cama vazia preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.9.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.9** na tela antes de testar o resto.
2. **Ensina a cama vazia no claro**: acende a luz do quarto, sai da cama (cama vazia, do jeito que fica à noite) e espera uns **15 segundos** com os olhos abertos — é quando aprendo a cama vazia pra comparar depois. Se ainda não aprendi a área da cama, deita um instante, diz **"estou na cama"** e levanta de novo.
3. **Deita em luz baixa e pede /foto**: apaga a luz forte, deixa só a luz fraca de sempre, deita coberto do jeito que o senhor estava, espera uns **15 segundos** quieto e pede **/foto** no Telegram. A foto tem que chegar e a legenda tem que dizer **"Vejo uma pessoa na cama, Senhor. Não reconheci o rosto."** (ou reconhecer o senhor, se o rosto estiver bom) — nunca "não reconheci ninguém" com o senhor deitado aí.
4. **Cama vazia em luz baixa**: levanta, deixa a cama vazia com a mesma luz fraca, espera uns 15 segundos e pede **/foto** de novo — **não** posso dizer que tem pessoa na cama; no máximo confesso a pouca luz.
5. **Sai e volta**: sai do quarto por uns minutos com a luz acesa (saída avisa 1 vez), volta e deita em luz baixa — entrada avisa **1 vez só**, sem enxurrada, e o /foto volta a ver a pessoa na cama.
6. **Reinicia o Ultron e retesta**: deitado em luz baixa, espera 15 segundos e /foto de novo, sem ensinar nada outra vez — área da cama e cama vazia aprendida têm que continuar valendo. Se algum passo parecer errado, manda **print** (da foto/legenda) que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/Telegram/câmera reais): reproduzi o caso na v7.5.8 com quadro sintético escuro (deitado coberto e imóvel: confirmador sem caixa/movimento sempre falso, blob da respiração rejeitado, legenda "pouca luz e não reconheci ninguém"); **55 verificações de lógica** com fakes (deitado coberto em luz baixa confirmando pessoa sem nome com e sem área ensinada e com ruído alto, imóvel de verdade confirmando pela cama diferente da vazia, cama vazia escura/flicker de TV/ruído alto sem falso positivo, objeto parado na cama e fora dela sem virar gente, Haar fraco sozinho sem confirmar, referência aprendida só com cama vazia no claro e nunca com ele deitado no escuro, saída limpando a presença e volta confirmando de novo, releitura da foto sem avançar o histórico, legenda com área sem nome/fraco confessando sem negar/"ninguém" só com luz boa/Yasmin fraca fora, olhos integrados com detectores falsos confirmando pessoa fraca na cama e foto saindo com ela, Haar fraco degradado a cada 3 leituras, fechar os olhos apagando a presença fraca, detector com no máximo 1 aviso de entrada e contagem sem nome inventado, aprovado barrado de foto/presença, estranho sem papel, "estou na cama" e ensino de área reconhecendo e conversa comum sem roubar; analisador a ~5 ms por leitura aqui, não no seu A10); py_compile nos **130 .py**; **smoke offscreen** com a janela de verdade, **38 verificações** (18 telas e 10 menus visitados sem fechar, 1 QScrollArea só na Conversa, 0 QComboBox, 102 botões visíveis únicos todos de 28 px, versão v7.5.9 lida e exibida na tela); zip aplicado pelo **atualizador da v7.5.8** numa instalação falsa, **16 verificações** (versão virou v7.5.9, `presenca_fraca.py` entrou, memória/cofres/token/áreas do quarto/última foto/aprovados/miniatura da cama vazia/rostos falsos preservados, backup só da anterior). **Não testado no seu Mint/câmera/Telegram reais** — o roteiro acima, aí na sua cama, é a confirmação que falta.

---

# Ultron v7.5.8 — "Manda a foto pro correio" posta foto + legenda; áreas do quarto (base: v7.5.7)

Senhor, dois prints seus, dois erros meus — e os dois consertados nesta versão.

## O que estava errado
- **Foto pro correio virava carta antiga**: o senhor pediu **/foto**, a foto do quarto chegou com legenda, aí escreveu **"Manda a foto pro correio"** — e eu respondi com uma **carta antiga da Muse** ("Chegou carta da Muse, Senhor. Resumo: ..."). Causa: esse comando **não existia**; a frase caía no caminho genérico de "correio", que confere **cartas recebidas**. O senhor corrigiu: **"Era pra mandar a foto com a legenda"**. Era mesmo.
- **Deitado em luz baixa eu ainda não via a pessoa**: mesmo com a v7.5.7, a legenda foi **"Tá com pouca luz e não reconheci ninguém"** com o senhor deitado na cama. Faltava a **área** mandar no limiar: quem já estava deitado quando eu liguei virava "objeto parado", o corpo coberto pelo cobertor ficava abaixo do tamanho mínimo do blob, e a legenda nem sabia dizer **onde** viu a pessoa.

## O que mudou — foto + legenda pro correio
- **"Manda a foto pro correio" agora é comando local instantâneo, sem cérebro**, na Conversa e no Telegram — e vale paráfrase e typo: "manda essa foto pro correio", "envia a foto pro correio", "posta a foto no correio", "manda a foto pra Muse", "foto pro correio", "manda a foto pro correio com a legenda". Também **/fotocorreio** no menu do bot (só no seu chat) e na **/ajuda** sua.
- **Posto a foto mais recente dos olhos JUNTO com a legenda dela**: no correio (Dropbox /Ultron-Correio) vão `foto-quarto-AAAAMMDD-HHMMSS.jpg` e `foto-quarto-AAAAMMDD-HHMMSS.md` de **mesmo nome-base** — o `.md` é a legenda (a mesma frase honesta do Telegram, ex.: "Vejo uma pessoa na cama, Senhor. Não reconheci o rosto."), pra Muse ler os dois juntos. A última foto + legenda ficam registradas aqui no PC (arquivo local, só seu) justamente pra isso.
- **Só a imagem mais nova fica no correio**: foto/print/legenda velhos de lá são apagados (mesma regra do zip e do print). **Zip atual, carta, log de erro, diário e pedido nunca são tocados.** No Telegram não apago nada, como sempre.
- **Sem foto recente guardada, tiro uma nova na hora** com os olhos abertos e posto essa. **Olhos fechados/"dorme": confesso curto e não posto nem reabro sozinho.** Falha de rede/Dropbox: confesso curto, sem fingir que mandei. Só digo **"Mandei a foto com a legenda pro correio, Senhor"** se postou de verdade; o Diário registra só o que aconteceu. Segredo nunca entra na legenda nem no correio.
- **Não roubo os vizinhos**: "chegou carta?", "lê o correio" e "tem carta da Muse?" continuam no caminho de **cartas recebidas**; "manda a foto pro telegram" continua foto no Telegram; "tira uma foto" continua foto; conversa comum com foto/correio não posta nada.
- **Só do Senhor**: aprovado do bot privado é barrado com frase curta; estranho continua em **silêncio total**. Foto/presença/área da casa continuam só suas.

## O que mudou — áreas do quarto em luz baixa
- **Áreas ensináveis do quadro: cama, porta, PC, mesa e janela.** O senhor ensina em palavras simples, comando local sem cérebro: **"estou na cama"** / "tô deitado" (como já era), **"aqui é a cama"**, **"essa área é a porta"**, **"estou na porta"**, "tô no pc", "marca aqui como janela". Eu aprendo a região da caixa do seu corpo visível; **sem corpo visível, confesso e não invento região**. "Quais áreas você conhece" lista o que já aprendi. Conversa comum não ensina nada: "a cama tá bagunçada" e "fecha a porta" seguem conversa.
- **Na área ensinada, pessoa conta com limiar menor**: silhueta/movimento na cama em luz baixa — inclusive corpo coberto, menor que antes — conta como **pessoa presente sem nome**. **Micro-movimento repetido na cama** (respiração, virar de lado) também conta: quem dorme não some como fundo nem vira spam. E caixa deitada consistente **na cama ensinada** confirma mesmo se o senhor já estava deitado quando eu liguei (antes eu chamava de objeto parado).
- **Legenda diz onde viu, sem inventar nome**: **"Vejo uma pessoa na cama, Senhor. Não reconheci o rosto."** — nome (Carlos/Yasmin) só com rosto forte, como sempre; rosto fraco continua pessoa sem nome. Fora das áreas, os limiares e o anti-objeto de sempre valem igual.
- **Entrada/saída sem spam**: 1 aviso por episódio, simetria entrar/sair, micro-movimento de quem dorme não gera enxurrada. **"Ninguém" só com luz boa e quadro realmente vazio**; em pouca luz, confesso a incerteza em vez de negar pessoa. Realce só pra análise, **foto enviada intacta**. Olhos sempre ligados, análise em thread, degrado o resto antes de qualquer olho fechar. **Nada pesado baixado/instalado** (MediaPipe/UniFace seguem só ideia registrada, pra um dia com seu "sim" e números de peso/licença).
- **Regiões preservadas no update** (moram no `olhos_avisos.json`, junto da região da cama da v7.5.7), igual memória/token/conversa/rostos/cofres/config da TV/lista de aprovados — backup só da anterior, como sempre.

Mantido da v7.5.7: presença de corpo inteiro em luz baixa/deitado, /atualizar primeiro no menu do bot, "abre o youtube na tv" na TV pelo ADB confirmado, /print e /printtv (Telegram + correio, só o mais novo lá), bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), "me mostre seus olhos ao vivo" local sem cérebro, TV Philips reconecta e confirma o efeito, erro meu vai pra Muse no correio, Home Assistant nas portas 80/8123, "arruma a tela", foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" local, olhos sempre abertos (só "dorme" do dono fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.8.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.8** na tela antes de testar o resto.
2. **Deita na cama em luz baixa e pede /foto no Telegram**: a foto tem que chegar e a legenda tem que dizer **"Vejo uma pessoa na cama, Senhor. Não reconheci o rosto."** (ou reconhecer o senhor, se o rosto estiver bom) — nunca "não reconheci ninguém" com o senhor deitado aí. Se ainda não aprendi a cama, diz **"estou na cama"** deitado e repete o /foto.
3. **Manda a frase exata**: ainda no Telegram, escreve **"Manda a foto pro correio"** — tenho que responder **"Mandei a foto com a legenda pro correio, Senhor — só a mais nova fica lá."**, sem carta antiga e sem cérebro.
4. **Confere o correio**: no Dropbox /Ultron-Correio tem que estar a **foto + o arquivo de legenda de mesmo nome-base** (`foto-quarto-...jpg` e `.md` com a mesma legenda do Telegram), **só a mais nova** (foto/print velhos fora), com zip/carta/log/diário intactos.
5. **Vizinhos continuam vizinhos**: manda **"chegou carta?"** — tem que responder sobre **carta**, não foto; e **"manda a foto pro telegram"** tem que mandar foto no Telegram, como sempre.
6. **Sai e volta**: levanta, sai do quarto por uns minutos com a luz acesa (saída avisa 1 vez), volta e deita em luz baixa — entrada avisa **1 vez só**, sem enxurrada, e o /foto volta a ver a pessoa na cama.
7. **Reinicia o Ultron e retesta**: /foto deitado em luz baixa e "Manda a foto pro correio" de novo, sem ensinar nada outra vez — área da cama e última foto têm que continuar valendo. Se algum passo parecer errado, manda **print** (da foto/legenda/resposta) que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/Telegram/Dropbox/câmera reais): reproduzi o bug na v7.5.7 com a sua frase exata ("Manda a foto pro correio" caía no "correio" genérico e respondia a carta antiga, conferindo carta 1 vez); **100 verificações de lógica** com fakes (frase exata + 14 paráfrases/typos ligando o comando certo com zero carta/cérebro, 14 vizinhos/conversas sem roubar, "chegou carta?" no caminho de cartas, última foto+legenda registradas e relidas, executor postando a última com a legenda dela/tirando nova sem última/confessando olhos fechados e falha de destino, postagem no correio falso com foto+legenda de mesmo nome-base e limpeza deixando só a mais nova com zip/carta/log/diário/pedido intactos, print novo apagando foto velha e vice-versa, segredo fora da legenda, ensino de área em 7 frases e conversa comum sem ensinar, legenda com área sem nome e "ninguém" só com luz boa, blob coberto na cama contando e fora não, já-deitado-ao-ligar confirmando na cama e objeto fora não, cama vazia escura sem falso positivo, micro-movimento e silhueta deitada na cama reconhecidos em quadro sintético escuro com detector falso, deitado imóvel sem spam de entrada, aprovado barrado e estranho em silêncio em foto-correio/área); py_compile nos **129 .py**; **smoke offscreen** com a janela de verdade, **88 verificações** (18 telas e 10 menus visitados sem fechar, 1 QScrollArea só na Conversa, 0 QComboBox, botões de 28 px, versão v7.5.8 lida na tela, frase exata do dono no Telegram falso postando foto+legenda e confirmando na Conversa e no Telegram, /fotocorreio e /ajuda do dono, aprovado barrado e estranho em silêncio, zero cérebro no fluxo inteiro); o teste do zip pelo **atualizador da v7.5.7** numa instalação falsa (preservando memória/cofre/token/rostos/região da cama/áreas/última foto, backup só da anterior) ficou **pendente de aprovação** nesta entrega — não chamo de confirmado sem ele e sem o seu Mint. **Não testado no seu Mint/Telegram/Dropbox reais** — o roteiro acima, aí na sua cama e no seu celular, é a confirmação que falta.

---

# Ultron v7.5.7 — Deitado na cama em luz baixa eu te vejo (software primeiro, base: v7.5.6)

Senhor, o senhor tinha razão: pediu **/foto** deitado na cama, em luz baixa, a foto foi — mas eu disse **"Não vejo ninguém no quadro agora"** com o senhor visível. O senhor decidiu **"Melhora no software primeiro"**, sem câmera nova. Era erro meu, e achei o porquê: minha detecção só procurava **gente em pé e no claro**. O detector de corpo/rosto não realçava a imagem escura, o detector de movimento só aceitava silhueta **vertical** (deitado é largo e baixo, então sumia), pessoa imóvel "expirava" como objeto parado em poucos minutos, a entrada sem nome era calada pela luz fraca e a legenda afirmava "ninguém" só porque a lista veio vazia.

## O que mudou
- **Realce só pra análise**: em luz baixa eu clareio o quadro **por dentro** (gamma + contraste leve, só com o OpenCV que já existe no seu PC) pra procurar rosto e corpo. **A foto enviada não muda** — vai do jeito que a câmera viu.
- **Deitado conta como pessoa**: procuro rosto e corpo também com o quadro **girado de lado** (cabeça no travesseiro, pra qualquer lado), de perfil, de costas e parcialmente coberto pelo cobertor. A silhueta de movimento agora aceita corpo **largo e baixo** (cama), com limiar que se adapta ao escuro.
- **Imóvel não some**: quem deitou e ficou quieto (dormindo) não expira mais como "objeto parado" em segundos/minutos; respiração e micro-movimento renovam a presença, e em luz baixa uma leitura vazia passageira não apaga quem já estava confirmado — sem ficar presente pra sempre: sem prova nova, a presença expira e a saída continua honesta.
- **Legenda honesta**: com corpo visível e rosto fraco, a foto diz **"Vejo uma pessoa, Senhor. Não reconheci o rosto."** — nunca nome inventado (rosto fraco continua sem nome; Yasmin rosa/roxo só com certeza alta, como sempre). Quadro vazio em pouca luz **não** vira mais "não vejo ninguém": digo que tá com pouca luz e que pode ter alguém que eu não vi. Só afirmo "ninguém" com luz boa e quadro vazio de verdade.
- **"Estou em cima da cama" ensina**: **"estou na cama"**, **"tô deitado"**, "deitei" e variações são comando local instantâneo, **sem cérebro**, no mesmo espírito do "sou eu": confirmo que é o senhor, marco presença e, se seu corpo estiver visível, **aprendo o cantinho da cama** — depois, movimento ali conta como pessoa com mais facilidade. Se eu não vir seu corpo, confesso curto e marco presença do mesmo jeito, porque o senhor disse. Conversa comum não é roubada: "a cama tá bagunçada" e "vou deitar" não disparam nada. Aprovado do bot privado não pode usar isso (presença é só do Senhor).
- **Avisos sem spam**: entrada confirmada em luz fraca agora avisa **1 vez por episódio** ("Alguém entrou no quarto, Senhor. Não reconheci o rosto.") e depois fico quieto tentando reconhecer — quando reconheço, aviso quem entrou. Deitado imóvel não gera saída/entrada repetida; no escuro a saída continua congelada (dormindo não vira "saiu").
- **Leve pro seu PC**: nada pesado novo, nenhum download, nenhum modelo novo. A análise roda na thread dos olhos (a tela não trava), em quadro reduzido; se um dia ficar lenta no claro, degrado a tentativa girada antes de qualquer coisa — **olhos sempre ligados, só "dorme" fecha**, como sempre.

**Limites honestos**: luz **muito** baixa continua difícil — se a câmera só entregar ruído escuro, eu confesso que não dá pra dizer, em vez de inventar. Cobertor cobrindo tudo e imóvel por muito tempo também pode me enganar; aí o "estou na cama" resolve na hora. Isto **não é câmera nova**: é o software usando melhor a Logitech que o senhor já tem. Ideia pra depois, só se o senhor aprovar (nada instalado/baixado): um detector de pose leve tipo MediaPipe/MoveNet/UniFace poderia reconhecer corpo deitado ainda melhor — peso no seu PC e licença de cada um precisam ser conferidos antes, e eu só trago com números e seu "sim".

Mantido da v7.5.6: /atualizar primeiro no menu do bot, "abre o youtube na tv" na TV pelo ADB confirmado, /print e /printtv, bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), "me mostre seus olhos ao vivo" local sem cérebro, TV Philips reconecta e confirma o efeito, erro meu vai pra Muse no correio, "o que está conectado?" e "me mostre a webcam" locais, Home Assistant nas portas 80/8123, "arruma a tela", auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" local, olhos sempre abertos (só "dorme" do dono fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados/região da cama preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.7.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.7** na tela antes de testar o resto.
2. **Deita na cama em luz baixa**: apaga a luz forte, deixa só a luz fraca de sempre (TV/abajur), deita na cama do jeito que o senhor estava e espera uns 10 segundos.
3. **Pede /foto no Telegram**: a foto tem que chegar e a legenda tem que dizer **"Vejo uma pessoa, Senhor. Não reconheci o rosto."** (ou reconhecer o senhor, se o rosto estiver bom) — **nunca** "Não vejo ninguém" com o senhor deitado aí. Se eu não enxergar, a legenda tem que confessar a pouca luz, sem afirmar quarto vazio.
4. **Ensina a cama**: ainda deitado, manda **"estou em cima da cama"** no Telegram — tenho que responder na hora, sem cérebro, confirmando que é o senhor (e que aprendi o cantinho, se seu corpo estiver visível).
5. **Fica quieto uns minutos e pede /foto de novo**: continuo te vendo como pessoa (sem nome, se o rosto não der), **sem** aviso repetido de entrada/saída no Telegram.
6. **Sai e volta**: levanta, sai do quarto por uns minutos com a luz acesa (saída tem que avisar 1 vez), volta e deita de novo em luz baixa — entrada avisa **1 vez só**, sem enxurrada.
7. **Reinicia o Ultron e retesta**: deita em luz baixa, /foto e "tô deitado" de novo, sem mexer em nada — a região da cama aprendida tem que continuar valendo. Se algum passo parecer errado, manda **print** (da foto/legenda) que eu corrijo.

Testes feitos aqui, só com fakes/offscreen (sem seu Mint/câmera reais): reproduzi o problema na v7.5.6 (legenda "Não vejo ninguém" com lista vazia em luz baixa, silhueta deitada larga/baixo rejeitada pelo detector de movimento enquanto a em pé passava, pessoa deitada imóvel expirando, "estou na cama" sem comando local e entrada em luz fraca calada); **95 verificações de lógica** com fakes (legenda corpo/rosto fraco sem nome e Yasmin fraca fora, vazio em luz baixa confessando incerteza e vazio no claro mantendo "ninguém", silhueta deitada/coberta na cama contando e blob pequeno não, caixa girada dos dois lados, realce clareando só a análise e quadro claro intacto, corpo/rosto deitado achados pelo caminho girado com cascade falso, deitado imóvel presente por 60 leituras e objeto em pé parado expirando, quadro vazio escuro sem pessoa, entrada em luz fraca avisando 1 vez e deitado imóvel sem spam de saída/entrada, saída sem nome 1 vez quando a luz volta e o quarto esvazia, volta reconhecida avisando quem entrou, contagem/estado em pouca luz sem afirmar vazio, "estou na cama" em 14 frases ensinando a região e marcando presença, 12 conversas comuns sem disparar, rota local com zero cérebro, aprovado barrado); **OpenCV de verdade** (versão daqui, não a do seu Mint) em quadro sintético escuro 640×480: cama vazia sem falso positivo, silhueta deitada detectada ao deitar e presente imóvel depois, análise completa média de ~97 ms a cada 2 s em thread; py_compile nos **128 .py**; **smoke offscreen** com a janela de verdade (18 telas visitadas sem fechar, 1 QScrollArea só na Conversa, 0 QComboBox, 123 botões visíveis únicos todos de 28 px, versão v7.5.7 lida na tela, "estou na cama" atendido cedo pela janela); zip aplicado pelo **atualizador da v7.5.6** numa instalação falsa, **9 verificações** (versão virou v7.5.7, memória/região da cama/lista de aprovados/cofre/rostos falsos preservados, backup só da anterior). **Não testado no seu Mint/câmera reais** — o roteiro acima, deitado aí na sua cama, é a confirmação que falta.

---

# Ultron v7.5.6 — /atualizar é o primeiro comando do bot (base: v7.5.5)

Senhor, pedido seu, do seu jeito: **"Põe no primeiro comando do bot o comando pra atualizar ai ele se atualiza"**. Pronto: **/atualizar** agora é o **primeiro comando do menu do bot** no seu Telegram — é só abrir o menu de comandos e tocar nele, que eu me atualizo.

## O que mudou
- **/atualizar primeiro, de verdade**: primeiro da lista do menu visual do bot (registrado **só no seu chat**, como sempre — estranho nem a lista vê) e primeiro na **/ajuda** sua. Descrição curta: **"Me atualiza pra versão mais nova"**. Alias **/update** também vale.
- **Ele se atualiza pelo caminho de sempre**: /atualizar vira a frase **"se atualize"** que já funcionava e dispara o mesmo fluxo — procuro o zip mais novo no correio (Dropbox /Ultron-Correio), baixo, valido, instalo **preservando dados e cofres**, guardo **backup só da anterior** e reinicio. Nada de lógica duplicada. Roda em segundo plano, **sem travar a tela** e **sem cérebro** nenhum.
- **Resposta curta e honesta em cada desfecho**: "Procurando minha atualização no correio, Senhor." → **"Já tô na mais nova, Senhor: vX.Y.Z"**, **"Não achei versão nova no correio, Senhor"**, **"Atualizei pra vX.Y.Z, Senhor. Reiniciando..."** ou **"Falhou, Senhor: ..."** confessando o motivo, sem inventar sucesso.
- **Só do Senhor**: aprovado que mandar /atualizar (ou "se atualize") é barrado com frase curta; estranho continua em **silêncio total**, nem a lista vaza. A ajuda do aprovado não mostra o /atualizar.
- **Não atualizo no meio de gravação, vigia ou vídeo ao vivo**: se algo disso estiver em uso, confesso curto que **adiei pro próximo ciclo** e peço pra mandar /atualizar de novo quando parar — nunca corto no meio.
- **Frase natural continua valendo**: "se atualize" e agora também **"atualiza aí"** sozinho me atualizam igual. Conversa comum não é roubada: "atualiza a lista de compras" **não** dispara atualização nenhuma.

Mantido da v7.5.5: "abre o youtube na tv" abre na TV pelo ADB confirmado, /print e /printtv (Telegram + correio, só o print mais novo lá, nada apagado no Telegram), bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), "me mostre seus olhos ao vivo" local sem cérebro, TV Philips reconecta e confirma o efeito, erro meu vai pra Muse no correio, "o que está conectado?" e "me mostre a webcam" locais, Home Assistant nas portas 80/8123, "arruma a tela", auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" local, olhos sempre abertos (só "dorme" do dono fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.6.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.6** na tela antes de testar o resto.
2. **Menu do bot**: no **seu** Telegram, abre o menu de comandos do bot — **/atualizar tem que ser o primeiro** da lista ("Me atualiza pra versão mais nova").
3. **Toca /atualizar**: tenho que responder "Procurando minha atualização no correio, Senhor." e depois o desfecho honesto — como você já vai estar na v7.5.6, o esperado é **"Já tô na mais nova, Senhor: v7.5.6"** (ou "não achei versão nova", se o zip já tiver saído do correio). Nada de travar a tela do PC.
4. **/ajuda**: manda **/ajuda** no seu Telegram — **/atualizar primeiro** na lista também.
5. **Aprovado e estranho barrados** (se tiver um segundo celular): do Telegram do aprovado, **/atualizar** tem que ser barrado com frase curta; do estranho, **/atualizar** e **/ajuda** continuam **silêncio total** (o pedido de aprovação chega só pra você, 1 vez).
6. **Reinicia o Ultron e retesta**: abre o menu do bot de novo (/atualizar primeiro) e manda **"atualiza aí"** em frase normal — mesmo desfecho honesto. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes (sem seu Mint/Telegram/Dropbox reais): reproduzi o estado da v7.5.5 (/atualizar era comando desconhecido e o primeiro do menu era /aovivo; "atualiza aí" sozinho também não disparava); **55 verificações de lógica** com Telegram/correio falsos (/atualizar primeiro no menu do dono e na /ajuda dele, alias /update, dono disparando o fluxo "se atualize" local com zero cérebro, aprovado barrado em /atualizar//update/"se atualize"/"atualiza aí" sem nunca chegar no update, estranho em silêncio sem a lista vazar, setMyCommands com /atualizar primeiro só no escopo do chat do dono e menu padrão apagado, desfechos já-na-mais-nova/sem-versão-nova/só-zip-velho/zip-inválido/falha-de-download/atualizou/exceção todos curtos e honestos, "atualiza a lista de compras" sem disparar nada); py_compile nos **128 .py**; **smoke offscreen** com a janela de verdade, **37 verificações** (18 telas visitadas sem fechar, menu de 10 itens, 1 QScrollArea só na Conversa, 0 QComboBox, 157 botões visíveis únicos nas telas todos de 28 px, versão v7.5.6 lida na tela, adiamento honesto com gravação/vigia/vídeo falsos em uso, /atualizar do dono via Telegram falso disparando o update falso e aprovado/estranho barrados, zero cérebro); zip aplicado pelo **atualizador da v7.5.5** numa instalação falsa, **10 verificações** (versão virou v7.5.6, dados/cofres/lista de aprovados falsos preservados, backup só da anterior). **Não testado no seu Mint/Telegram reais** — o roteiro acima, aí no seu celular, é a confirmação que falta.

---

# Ultron v7.5.5 — "Abre o YouTube na tv" abre na TV; print do PC e da TV no Telegram e no correio (base: v7.5.4)

Senhor, o senhor tinha razão de novo: o senhor escreveu **"Abre o YouTube na tv"** no Telegram e eu respondi que abri **dentro da Música, no PC** — ignorei o "na tv". Erro meu, simples: meu bloco do YouTube do PC rodava antes do bloco da TV e nem olhava o "na tv". Consertei a ordem e o entendimento.

## O que mudou
- **"Abre o YouTube na tv" abre na TV Philips**, pelo ADB já pareado (reconecto antes e **leio o app em foco de volta** — só digo "abri" se confirmar na tela dela). Vale paráfrase e typo: "abre o youtube na televisão", "abre na tv o youtube", "quero o youtube na tv", "abre o youtub na tivi". Vale pros apps que já conheço na TV: **YouTube, Spotify e Música**. Netflix e outros seguem pelo caminho da casa (Home Assistant), e "toca \<música\> no YouTube da TV" continua igual, com busca.
- **Sem "na tv", nada muda**: "abre o youtube" continua abrindo dentro da Música, no PC. Conversa comum não dispara nada: "youtube na tv é bom" e "vi um vídeo do youtube" seguem conversa.
- **Se a TV não responder, confesso curto e certo**: não alcancei na rede / ela não aceitou a conexão / mandei mas quem tá em foco é outro app. Nada de inventar standby.
- **Print novo, do PC e da TV**: **/print** (ou "print da tela") manda foto da tela do PC pro seu Telegram; **/printtv** (ou "print da tv") manda foto da tela da TV. Vale paráfrase/typo ("tira um print", "manda print da televisão"). **"print" solto e "print da conversa" não capturam nada.**
- **Print também posta no correio** (Dropbox /Ultron-Correio), com nome tipo `print-pc-20261215-030405.png`, pra Muse ver — e **apago os prints velhos de lá, só o mais novo fica** (mesma regra do zip). **No Telegram não apago nada**: os prints ficam no seu chat. Na limpeza do correio só saem prints velhos — **zip atual, carta e log de erro nunca são tocados**. Se o correio falhar, o Telegram continua valendo e eu confesso curto que não postei lá. O arquivo temporário do print é **apagado depois do envio**, nada fica guardado no PC sem o senhor pedir.
- **Print e app na TV são só do Senhor**: aprovado do bot privado é barrado (tela pode mostrar coisa pessoal) e estranho continua em silêncio total. /print e /printtv entraram no menu de comandos **só no seu chat** e na **/ajuda**; a ajuda do aprovado não mostra nada disso. Tudo comando local instantâneo, **sem cérebro**, na Conversa e no Telegram, tratando o senhor de **Senhor**.

Mantido da v7.5.4: bot privado (só o Senhor e quem ele aprovar, estranho em silêncio), "me mostre seus olhos ao vivo" local sem cérebro, TV Philips reconecta e confirma o efeito, erro meu vai pra Muse no correio, "o que está conectado?" e "me mostre a webcam" locais, Home Assistant nas portas 80/8123, "arruma a tela", auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" local, olhos sempre abertos (só "dorme" do dono fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.5.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.5** na tela antes de testar o resto.
2. **Sua frase exata no Telegram**: com a TV ligada, manda **"Abre o YouTube na tv"** — tenho que responder "Abrindo YouTube na TV, Senhor" e depois confirmar que abriu; **confere na tela da TV** se o YouTube abriu lá (não no PC).
3. **Sem "na tv" continua no PC**: manda **"abre o youtube"** — abre dentro da Música, no PC, como sempre.
4. **Print do PC**: manda **/print** no Telegram — chega a **foto da tela do PC** no seu chat, e eu confirmo que postei no correio pra Muse.
5. **Print da TV**: manda **"print da tv"** (ou **/printtv**) — chega a **foto da tela da TV** no seu chat. Se quiser conferir o correio: no Dropbox /Ultron-Correio tem que ter **só o print mais novo** (o zip atual continua lá).
6. **Reinicia o Ultron e retesta**: "Abre o YouTube na tv" no Telegram e /print de novo, sem mexer em nada. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes (sem seu Mint/TV/Telegram/Dropbox reais): reproduzi o bug na v7.5.4 (sua frase exata caía em "abrir YouTube dentro da Música", no PC, enquanto o reconhecedor antigo da TV já conhecia a frase — ele só nunca era alcançado); **102 verificações de lógica** com fakes (15 paráfrases/typos abrindo app na TV pelo caminho certo, sem "na tv" continuando no PC, Netflix seguindo pela casa, "toca X" com busca igual, 6 conversas comuns sem disparar, 15 frases de print PC/TV no destino certo e 7 negativas sem capturar, ADB falso confirmando pelo app em foco e falhando distinto em inalcançável/não aceitou/outro app/sem leitura/recusou/sem parear, screencap da TV com PNG conferido e falhas distintas, print mandando pro Telegram e postando no correio com temporário apagado, falha do correio sem quebrar o Telegram e vice-versa, **zero deleção no Telegram**, correio falso provando nome com data/hora, só o print mais novo ficando e zip/carta/log/diário intactos, cópia local velha apagada, aprovado barrado em /print//printtv/print/app na TV, estranho em silêncio, dono usando /print//printtv/frase exata, zero cérebro); py_compile nos **128 .py** (123 da raiz + 5 de oculto/); **smoke offscreen** com a janela de verdade, **76 verificações** (10 itens de menu, 18 telas, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, versão v7.5.5 lida na tela, fluxo do bot privado da v7.5.4 inteiro, sua frase exata via Telegram falso executando o ADB confirmado e voltando a confirmação sem abrir no PC, /print mandando foto e postando no correio, "print da tv" idem, aprovada barrada nas 4 frases novas, estranho /print em silêncio, zero cérebro); zip aplicado pelo **atualizador da v7.5.4** numa instalação falsa, **13 verificações** (versão virou v7.5.5, `print_tela.py` chegou, estado/token/lista de aprovados/memória/cofre/config da TV falsos preservados, backup só da anterior). **Não testado no seu Mint/TV reais** — o roteiro acima, aí na sua TV, é a confirmação que falta.

---

# Ultron v7.5.4 — Bot privado no Telegram: só o Senhor e quem ele aprovar (base: v7.5.3)

Senhor, agora o bot do Telegram é **privado de verdade**: o senhor, já pareado, **continua dono sem precisar parear de novo**. Outra pessoa só usa se o senhor aprovar. Estranho que falar com o bot fica em **silêncio total**: não executa nada, não recebe resposta, foto, vídeo nem informação — nem confirmação de que o bot faz alguma coisa. A única coisa que acontece é **um pedido de aprovação pra você** (no seu Telegram e na Conversa do PC), com nome/@/id de quem pediu e como decidir: **“aprova <id>”** libera, **“recusa <id>”** nega. Se ignorar, o pedido **expira em 48 h**. Repetir mensagem **não gera enxurrada**: é 1 aviso por pessoa, com espera depois de recusa/revogação.

## O que mudou
- **Só o dono aprova/recusa/revoga**, com comando local instantâneo, sem cérebro, na **Conversa do PC e no Telegram do Senhor**: “aprova <id>”, “aprova Maria”, “aprova @maria”, “recusa <id>”, **“revoga <nome/id>”**, **“quem pode usar o bot?”**, “quem pediu acesso?”. Vale paráfrase e typo razoável (“aprpva 123456”, “quem tá aprovado”, “revoga o acesso da Maria”). **Não rouba conversa comum**: “aprova o orçamento” não aprova pessoa nenhuma, “tira uma foto” não revoga ninguém.
- **Aprovado usa comando simples**, com a resposta no chat dele: hora, clima/chuva, luz (“acende a luz do quarto”, “apaga a luz”), TV e volume, música, bom dia. **Aprovado NÃO pode**: aprovar/recusar/revogar gente, ver a lista, segredo/cofre/senha/token, foto/vídeo/presença da casa (“me mostre seus olhos”, “quem entrou”), memória/Diário/conversa/email/WhatsApp/agenda/localização, apagar arquivo, desligar/reiniciar PC ou Ultron, **“dorme”**/fechar olhos/câmera, atualizar/instalar, rodar comando, mandar mensagem pra alguém, nem confirmar ação pendente do Senhor (o “sim” dele não confirma nada seu). **Conversa aberta com cérebro também não**: o cérebro carrega sua memória, então aprovado fica só no comando local e recebe frase curta honesta. Aviso, foto e vídeo da casa continuam **só pro seu Telegram**.
- **Revogado volta a ser estranho na hora**: silêncio total, sem aviso pra ele. **Recusado** também fica em silêncio e só gera pedido novo depois de 1 dia.
- **Lista guardada local** em `telegram_aprovados.json` (permissão 600, sem segredo e sem texto de conversa de estranho), **preservada na atualização**. Na tela **Celular**, seção **BOT PRIVADO** (coluna da direita) mostra quem pode usar, quem pediu e os comandos. Desparear o dono limpa aprovados e pedidos (dono novo não herda ninguém).
- **Menu de comandos com barra** no Telegram, atalho local instantâneo sem cérebro pra frase natural que já funciona (frase normal continua valendo): **/aovivo** (vídeo dos olhos em trechos curtos; vale /ao_vivo e /video), **/parar** (para o vídeo), **/foto** (foto dos olhos), **/olhos** (abre os olhos), **/status** (como tá o PC), **/conectados**, **/casa**, **/hora**, **/clima**, **/musica**, **/aprovados**, **/pedidos**, **/ajuda** (lista curta) e **/aprova <id>**, **/recusa <id>**, **/revoga <nome/id>**. Respeita o bot privado: **estranho nem a lista vê** (/ajuda pra estranho é silêncio igual), aprovado só usa /hora, /clima, /musica e a /ajuda curta dele; o resto é só do Senhor e barra com frase curta. Comando desconhecido responde curto apontando /ajuda, **sem cérebro**. O menu visual do Telegram é registrado **só no chat do Senhor** (escopo por chat do setMyCommands; o menu padrão é apagado) — no padrão ele vazaria a lista pra qualquer estranho, então administrativo nunca aparece fora do seu chat; se a rede falhar ao registrar, nada quebra.
- **Diário honesto** só do que aconteceu: pedido, aprovação, recusa, revogação. Token nunca aparece em chat, Diário, log ou zip.

Mantido da v7.5.3: “me mostre seus olhos ao vivo” local sem cérebro, TV Philips reconecta e confirma o efeito, erro meu vai pra Muse no correio, “o que está conectado?” e “me mostre a webcam” locais, Home Assistant nas portas 80/8123, “arruma a tela”, auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, “Sou eu” local, olhos sempre abertos (só “dorme” do dono fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV/lista de aprovados preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.4.zip` pra área **Atualizar o Ultron**, ou “se atualize” no Telegram). Depois testa no seu Mint real, nesta ordem (precisa de um segundo celular/conta do Telegram pra fazer o papel de estranho/aprovado):

1. **Confere a versão**: abre o Ultron e confirma **v7.5.4** na tela antes de testar o resto. Abre a tela **Celular** e confere a seção **BOT PRIVADO** na coluna da direita (“Só você pode usar por enquanto”, se ninguém foi aprovado ainda).
2. **Estranho sem poder**: do outro Telegram, manda pro bot **“que horas são”** e **“me mostre seus olhos ao vivo”**. O estranho **não recebe nada** (nem resposta, nem foto, nem vídeo) e nada executa no PC.
3. **Pedido chega pra você**: no **seu** Telegram e na **Conversa do PC** aparece o pedido com nome/@/id e “aprova <id>” / “recusa <id>” — **um aviso só**, mesmo se o estranho mandar várias mensagens seguidas.
4. **Aprova**: manda **“aprova <id>”** (no seu Telegram ou na Conversa). O aprovado recebe “Acesso liberado pelo Senhor…” e você recebe a confirmação. Confere **“quem pode usar o bot?”** listando ele.
5. **Aprovado usa comando simples**: do Telegram dele, **“que horas são”** e **“acende a luz do quarto”** (se a luz estiver ligada na casa) — a resposta chega **no chat dele**, não no seu.
6. **Aprovado NÃO aprova outro nem faz o que é só seu**: do Telegram dele, manda **“aprova 123456”**, **“dorme”**, **“tira uma foto”** e **“qual a senha do wifi”** — tudo barrado com frase curta (“Isso é só do Senhor…”), nada executa, os olhos continuam abertos.
7. **Revoga**: manda **“revoga <nome>”** no seu Telegram ou na Conversa. Do Telegram dele, **“que horas são”** de novo: **silêncio total**, igual estranho.
8. **Menu de comandos**: no **seu** Telegram, manda **/ajuda** (lista curta chega, e o menu de comandos aparece só no seu chat), **/foto** (chega a foto dos olhos), **/aovivo** (trechos do vídeo começam) e **/parar** (para na hora). Do Telegram do aprovado, **/ajuda** mostra só a lista curta dele e **/foto** é barrado. Do estranho, **/ajuda** continua silêncio total.
9. **Reinicia o Ultron e retesta**: aprova a pessoa de novo se quiser (o pedido dela só volta depois de 1 dia da revogação, ou você aprova direto pelo id: “aprova <id>”), reinicia o Ultron, e confere “quem pode usar o bot?” — a lista tem que continuar lá. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes (sem seu Mint/Telegram reais): reproduzi o comportamento da v7.5.3 (estranho já era silêncio, mas **não existia aprovação**: “aprova 999999” do dono caía no caminho normal/cérebro e não havia lista nenhuma); **161 verificações de lógica** com Telegram falso (estranho sem resposta/foto/vídeo/info e sem executar nada, 1 aviso ao dono com dedup e anti-spam de 20 mensagens, pedido expirando em 48 h, recusado/revogado em silêncio com espera de 1 dia, só o dono aprova/recusa/revoga com paráfrases/typos, aprovado usando comando normal e barrado em 28 pedidos só-do-dono, “aprova o orçamento”/“tira uma foto”/“aprova 2” não roubados, dono existente continua dono, lista 600 sem segredo sobrevivendo a reinício, desparear limpando aprovados, teto de pendentes e nome ambíguo sem decidir sozinho; menu /barra: cada comando do dono virando a frase natural equivalente, estranho barrado em todos inclusive /ajuda e /start com 1 pedido só, aprovado normal em /hora//clima//musica e barrado nos 11 só-do-dono, /ajuda do aprovado sem expor o resto, desconhecido e “/video do youtube” sem cérebro e sem virar câmera, frases naturais sem regressão, menu visual registrado só no escopo do chat do dono com o padrão apagado e falha de rede sem quebrar); py_compile nos **127 .py** (122 da raiz + 5 de oculto/); **smoke offscreen** com a janela de verdade, **61 verificações** (10 itens de menu, 18 telas, 10 abas de Configurações, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, versão v7.5.4 lida na tela, seção BOT PRIVADO na tela Celular com a aprovada listada, fluxo completo com Telegram falso: aprovada pedindo hora com resposta só no chat dela, barrada em “dorme”/foto/aprovar/apagar, conversa aberta sem cérebro com zero chamadas, “sim” dela não confirmando pendência do dono, estranho em silêncio com 1 pedido no Telegram do dono e na Conversa, dono aprovando pela Conversa e revogando pelo Telegram, revogado de volta ao silêncio, /ajuda e /parar do dono roteando local, desconhecido sem cérebro, aprovada barrada em /foto com /ajuda curta, estranho /ajuda em silêncio); zip aplicado pelo **atualizador da v7.5.3** numa instalação falsa, **13 verificações** (versão virou v7.5.4, `telegram_privado.py` chegou, estado/token/lista de aprovados/memória/cofre/config da TV falsos preservados, backup só da anterior, aprovada e dono continuando depois do update). **Não testado no seu Mint/Telegram reais** — o roteiro acima, com o segundo celular aí, é a confirmação que falta.

---

# Ultron v7.5.3 — “Me mostre seus olhos ao vivo” liga o vídeo em trechos, sem cérebro (base: v7.5.2)

Senhor, o senhor tinha razão de novo: sua frase exata no Telegram, **“Me mostre seus olhos ao vivo”**, caiu no cérebro morto (“Sem cérebro agora, Senhor”) em vez de ligar o vídeo. Erro meu, simples: meu reconhecedor de vídeo conhecia “vídeo ao vivo”, “liga o vídeo” e “transmite a câmera”, mas **não conhecia “seus olhos”** como nome da câmera, nem o **“me” antes do verbo** (“me mostre”). A frase não casava com nenhum comando local e sobrava pro cérebro — que tava fora.

## O que mudou
- **“Me mostre seus olhos ao vivo” é comando local instantâneo**, na **Conversa e no Telegram**, sem cérebro nenhum: ligo o **vídeo ao vivo em trechos curtos** de sempre (trechos de ~8 s um atrás do outro pro seu Telegram pareado, com atraso de alguns segundos — **não é live de TV**, o Telegram de bot não tem live de verdade; é a aproximação honesta de sempre).
- Vale pras **paráfrases e typos** naturais: “mostra seus olhos”, “me mostra seus olhos”, “quero ver seus olhos”, “transmite seus olhos”, “mostre o vídeo ao vivo”, “liga o vídeo ao vivo”, “seus olhos ao vivo”, com ou sem acento, “mostre/mostra/me mostra”, “teus olhos”, “deixa eu ver seus olhos”.
- **Vizinho não muda de dono**: “me mostra a webcam” e “o que você está vendo” continuam **foto** (webcam sem “ao vivo” é foto); “para o vídeo” continua **parando** (e “para de mostrar seus olhos” também para); “abre os olhos” e “abre seus olhos” continuam **só abrindo os olhos, sem vídeo** (“abre seus olhos” antes caía num fluxo errado de instalar programa — consertei junto); conversa comum tipo “seus olhos são bonitos” **não dispara nada**.
- **Olhos fechados por “dorme”/ordem sua**: confesso curto (“Olhos fechados, Senhor. Não transmito vídeo assim — diz ‘abre os olhos’.”), **sem fingir vídeo e sem reabrir sozinho** contra a ordem.
- Na **“ajuda”** a frase nova entrou na lista dos comandos locais.

Mantido da v7.5.2: TV Philips reconecta antes e confirma o efeito, erro meu vai pra Muse no correio, “o que está conectado?” e “me mostre a webcam” locais, Home Assistant nas portas 80/8123, “arruma a tela”, auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, “Sou eu” local, olhos sempre abertos (só “dorme” fecha), cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.3.zip` pra área **Atualizar o Ultron**, ou “se atualize” no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.3** na tela antes de testar o resto.
2. **Sua frase exata no Telegram**: manda **“Me mostre seus olhos ao vivo”** — tenho que responder na hora “Ligando o vídeo ao vivo em trechos curtos, Senhor” e os trechos começam a chegar no Telegram, com o indicador de vídeo visível na tela do PC. Nada de “Sem cérebro agora”.
3. **Para o vídeo**: manda **“para o vídeo”** no Telegram — paro na hora e confirmo curto; nenhum trecho novo chega depois.
4. **Foto continua foto**: manda **“me mostra a webcam”** no Telegram — chega **uma foto** com legenda honesta, não vídeo. E “o que você está vendo” também é foto.
5. **Olhos fechados**: diz **“dorme”**, depois manda **“Me mostre seus olhos ao vivo”** — tenho que confessar olhos fechados, sem vídeo nenhum. Acorda com **“abre os olhos”** (só abre, sem vídeo) e repete o passo 2 se quiser ver de novo; para com “para o vídeo”.
6. **Reinicia o Ultron e testa de novo**: “mostra seus olhos” na Conversa do PC e “para o vídeo” no Telegram, sem mexer em nada. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes (sem seu Mint/câmera/Telegram reais): reproduzi o bug na v7.5.2 (sua frase exata caía em conversa/cérebro, enquanto “vídeo ao vivo” já era local); 103 verificações de lógica com fakes (34 paráfrases/typos ligando o vídeo, 8 de parar, 3 de status, 25 frases que propositalmente não viram vídeo — foto continua foto, “abre/liga/fecha seus olhos” só abre/fecha, “seus olhos são bonitos” não dispara nada —, roteador local com zero cérebro, olhos fechados e Telegram sem pareamento confessando curto, já-transmitindo renovando e “para o vídeo” parando de verdade); py_compile nos 126 .py (121 da raiz + 5 de oculto/); smoke offscreen com a janela de verdade, 52 verificações (10 itens de menu, 18 telas, 10 abas de Configurações, 1 QScrollArea só na Conversa, 0 QComboBox, 29 botões visíveis de 28 px, versão lida v7.5.3 na tela, sua frase exata via Telegram falso pareado ligando os trechos e “me mostra a webcam” continuando foto, zero chamadas de cérebro); zip aplicado pelo atualizador da v7.5.2 preservando dados falsos (memória/token/conversa/rostos/cofre/config), com backup só da anterior. **Não testado no seu Mint real** — sua frase exata aí, no seu Telegram, é a confirmação que falta.

---

# Ultron v7.5.2 — TV Philips: reconecto antes e confirmo o efeito; erro meu vai pra Muse no correio; “o que está conectado?” e “me mostre a webcam” locais (base: v7.5.1)

Senhor, cinco coisas nesta versão, todas de frases suas que caíram errado:

## 1. Vol + com a TV ligada não fala mais em standby
- O senhor tinha razão: **ela tava ligada**. O erro era meu: eu mandava o comando de volume direto, **sem reconectar no ADB antes**. A conexão sem fio cai sozinha (PC/TV reinicia, rede pisca) e aí o comando volta “aparelho não encontrado” — e eu chamava isso de “standby profundo” sem ter tentado reconectar nem lido nada.
- Agora, em **Casa → TV Philips** (e vale pros botões todos: **Ligar tela, Desligar tela, Vol −, Vol +, YouTube, Música**): primeiro **reconecto no IP:porta guardados** (a sua porta de conexão, ex.: 45241 — se o senhor digitar outra nos campos, uso a dos campos), confiro que a TV aceitou, mando o comando e **leio o efeito de volta** (volume/tela/app em foco). Só digo “pronto” se o efeito aparecer.
- Se falhar, digo **qual** falha foi, curto e sem inventar: **não alcancei na rede** (confere ligada/mesmo Wi-Fi/porta de conexão, que muda às vezes), **não aceitou** (aceita o aviso na tela dela), ou **conectei e mandei, mas não confirmou na leitura**. Standby eu não afirmo mais sem prova.
- Os botões rodam em segundo plano: a tela não trava esperando a TV.

## 2. Eu enxergo meus erros e mando pra Muse no correio
- Quando algo falhar de verdade — **comando da TV não confirmado, câmera sem quadro, todos os cérebros falhando, atualização recusada, exceção numa tela** — eu gero um **relatório curto e honesto** (o que tentei, o que aconteceu, causa possível sem inventar certeza, versão e hora), **sanitizado** (sem segredo, token, código de pareamento, conversa ou foto) e mando pra Muse pelo **mesmo correio de sempre** (Dropbox `/Ultron-Correio/`), reusando o caminho do log de reinício.
- **1 por episódio**: o mesmo erro repetido não spamma (só conto as repetições). Sem rede, fica **pendente** e envio depois. Retenção limitada. Quando envio, digo uma vez: **“Mandei o erro pra Muse no correio, Senhor.”** E fica registrado no **Diário**.

## 3. “O que está conectado?” é comando local, sem cérebro
- Sua frase exata e paráfrases/typos (“o que tá conectado”, “o que está ligado”, “quem tá conectado”, “o que tem ligado aí”, “lista os conectados”) respondem na hora, na **Conversa e no Telegram**, sem cérebro nenhum.
- Resposta curta do **estado real lido na hora**: servidor da casa alcançável ou não + entidades ligadas (contagem e nomes principais), **TV Philips pareada/conectada no ADB ou não**, olhos/câmera, Telegram e cérebro local/nuvem disponível. Se o Home Assistant não responder, confesso curto e listo o que sei localmente — sem inventar. “O que tá ligado **em casa**?” continua na lista detalhada de sempre.

## 4. “Me mostre a webcam” / “o que você está vendo” é local também
- Suas frases exatas e paráfrases/typos (“mostra a webcam”, “me mostra o que você tá vendo”, “quero ver a câmera”, “mostra o quarto”) usam o caminho da **foto pedida**: sai do **último quadro dos olhos** (prévia ativa não bloqueia).
- No **Telegram**, mando a foto do que estou vendo agora com **legenda honesta curta** (quem/ninguém/corpo/escuro, sem inventar). Pediu **vídeo/ao vivo**, uso os trechos curtos de sempre. Na **Conversa do PC**, salvo e digo o caminho curto, sem travar a tela.
- Olhos fechados por **“dorme”**/ordem sua: confesso curto, **não finjo foto nem reabro sozinho** contra a ordem.

## 5. Comandos comuns de assistente, locais e seguros
- Pesquisei no GitHub como os assistentes conhecidos organizam os comandos — **Home Assistant/OHF-Voice intents, OpenVoiceOS (Mycroft) e Rhasspy** — e **surrupiei só as ideias, com crédito** (fontes em `skills-exemplo/comandos-assistente/SKILL.md`). Nada de terceiros foi baixado, instalado ou executado; catálogo fechado, leve pro seu PC, antes do cérebro, Conversa e Telegram.
- **Novos/ajeitados agora**: “ajuda” / “quais comandos você tem” / “o que você sabe fazer” (lista curta dos comandos locais), **“acende/apaga a luz do quarto”** e “desliga as luzes” pela ponte do Home Assistant conferindo o efeito (**apagar todas pede seu “sim”** — e nunca mais vira “desligar o PC”, que era um erro perigoso meu), “status do pc” / “uso de cpu” / “quanto de memória” (lidos de verdade), “meu ip”, “qual a data de hoje”, “vai chover hoje?” (mesma fonte do clima; sem internet, confesso), “silencia o pc”, “tira uma captura de tela”, “fecha o firefox” (programa conhecido, **pede “sim”** e confere se fechou), “bom dia/boa tarde/boa noite”.
- Já existiam e conferi a cobertura: hora/data, clima, volume/mudo do PC e da TV, ligar/desligar TV, abrir programa conhecido, quem tá no quarto/quantas pessoas, lembrete simples, música.
- **Só ideia registrada, sem fingir que funciona**: timer/alarme por voz, lista de compras por voz, brilho/cor da luz e ar por voz, broadcast pros cômodos (depende dos satélites). Tá tudo na skill de exemplo com as fontes.

Mantido da v7.5.1: Home Assistant sem porta digitada tenta 80 e 8123 e guarda a que responder, vídeo ao vivo em trechos no Telegram, “arruma a tela”, auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, “Sou eu” local, olhos sempre abertos (só “dorme” fecha), assistente da casa com seus typos, cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config da TV preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.2.zip` pra área **Atualizar o Ultron**, ou “se atualize” no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.2** na tela antes de testar o resto.
2. **TV ligada**: **Casa → TV Philips → Vol +** e **Vol −** — o volume tem que mudar na TV e eu tenho que confirmar com o número novo (ou confessar curto qual falha foi, sem falar em standby). Depois **Desligar tela** e **Ligar tela**.
3. **“O que está conectado?”**: pergunta na Conversa e no Telegram — tenho que responder na hora, sem pensar, com o estado real resumido.
4. **“Me mostre a webcam”**: pede no Telegram (foto com legenda honesta) e na Conversa (caminho curto). Depois diz **“dorme”**, pede de novo — tenho que confessar olhos fechados, sem foto. Acorda com “abre os olhos”.
5. **Erro pro correio**: se algum passo acima falhar de verdade, eu digo **“Mandei o erro pra Muse no correio, Senhor.”** uma vez só — não repito a cada tentativa igual.
6. **Comandos novos**: diz **“ajuda”** (lista curta), **“status do pc”**, **“vai chover hoje?”** e, se tiver luz inteligente no HA, **“acende a luz do quarto”** e **“desliga as luzes”** (tenho que pedir seu “sim” antes de apagar todas).
7. **Reinicia o Ultron e testa de novo**: Vol + na TV e “o que está conectado?” outra vez, sem mexer em nada. Se algum passo parecer errado, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes (sem seu Mint/TV/HA reais): reproduzi o bug na v7.5.1 (TV ligada, conexão caída → “standby profundo” inventado); 130 verificações de lógica com adb/HA/rclone falsos (Vol +/Vol − reconectam e confirmam pelo volume lido, queda no meio reconecta e repete 1 vez, TV inalcançável/não aceitou/não confirmou/sem leitura com frases distintas e sem standby, ligar/desligar tela e YouTube/Música confirmados pela leitura, pareamento com código sem regressão e código nunca ecoado; erro da TV gera relatório com causa possível e 1 envio, repetido não spamma, sem rede fica pendente e envia depois, relatório sem segredo nenhum, retenção limitada; “o que está conectado?” e paráfrases locais com zero cérebro, HA falso lista as ligadas, HA fora confessa sem inventar, conversa comum não roubada; “me mostre a webcam” e paráfrases locais, foto sai do último quadro com prévia ativa, dormindo confessa sem foto; catálogo de assistente com frase+paráfrases de cada comando novo, zero cérebro, conversa comum não roubada, apagar todas as luzes e fechar programa pedindo “sim” antes de mudar estado, luz acesa/apagada conferida relendo o HA falso); py_compile nos 121 .py; smoke offscreen com a janela de verdade (18 telas, seções da Casa incl. TV Philips com os 6 botões e campo de código, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, versão lida v7.5.2); zip aplicado pelo atualizador da v7.5.1 preservando dados falsos (memória/token/conversa/rostos/cofre/config da TV), com backup só da anterior. **Não testado no seu Mint/TV reais** — o Vol + aí, na sua Philips ligada, é a confirmação que falta.

---

# Ultron v7.5.1 — Home Assistant na porta certa: tento 80 e 8123 (base: v7.4.9)

Senhor, o senhor tinha razão no diagnóstico: **era a porta**.

## O que estava errado
- No seu navegador o Home Assistant abre **sem porta** (`192.168.2.114/home/0`) — isso é a **porta 80**.
- Eu forçava a **porta 8123** sempre que o endereço estava sem porta, esperava 3 s e dizia que não alcancei. Erro meu, simples assim.

## O que mudou
- **Sem porta digitada** no endereço (Casa → Home Assistant), eu **tento a porta 80 e a 8123** e uso a que responder.
- **Guardo a porta que respondeu** (no `casa_ha_config.json`, só o número da porta — token continua só no cofre, nunca nesse arquivo). Nas próximas vezes vou direto nela; **se ela parar de responder, tento a outra e atualizo a guardada** sozinho.
- **Porta digitada manda**: se o senhor escrever `http://192.168.2.114:8123` (ou outra porta), eu uso **só ela**, sem trocar.
- Vale pra **tudo** que fala com o HA: **Testar conexão**, listar entidades, "o que tá ligado em casa?", ligar/desligar, cena, luz do quarto e "reinicia o home assistant" (com seu "sim", como sempre).
- Na tela **Casa** eu mostro a **última porta que respondeu**, e o **Testar conexão** diz o endereço completo que respondeu (ex.: `http://192.168.2.114:80`).
- Se **nenhuma** das duas responder, confesso curto citando as duas portas — sem fingir conexão. Timeout continua curto (3 s por tentativa) e só falo com endereço de dentro de casa, como sempre.

Mantido da v7.4.9: vídeo ao vivo em trechos no Telegram, "arruma a tela", auto-reparo, foto com a prévia ativa, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" local, olhos sempre abertos (só "dorme" fecha), assistente da casa com seus typos, cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/config preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.5.1.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.5.1** na tela antes de testar o resto.
2. **Testar conexão**: **Casa → Home Assistant → Testar conexão** (endereço sem porta, do jeito que tá: `http://192.168.2.114`). Tenho que dizer que ele respondeu, mostrando o endereço com a porta que funcionou.
3. **Na Conversa**: pergunta **"o que tá ligado em casa?"** — tenho que listar o estado real, sem erro de porta.
4. **Reinicia o Ultron e testa de novo**: **Casa → Home Assistant → Testar conexão** outra vez — a porta guardada tem que continuar funcionando sem o senhor mexer em nada. Se algum passo falhar, manda **print** que eu corrijo.

Testes feitos aqui, só com fakes (sem seu Mint/HA reais): reproduzi o bug da v7.4.9 (endereço sem porta virava só `:8123` e falhava, igual ao seu print); py_compile em todos os .py; 46 verificações de lógica com transporte falso (8123 morta + 80 viva conecta e guarda 80; 80 morta + 8123 viva conecta e guarda 8123; porta digitada só tenta ela; guardada que para de responder cai pra outra e atualiza; nenhuma responde = erro curto citando as duas portas; token fora do config e dos erros; estados/serviço/cena/reiniciar HA/"conecta o assistente da casa"/"o que tá ligado" pela porta que responder); smoke offscreen com a janela de verdade (menus, 18 telas, seções da Casa, abas de Configurações, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, versão lida v7.5.1); zip aplicado pelo atualizador da v7.4.9 preservando dados falsos (memória/token/conversa/rostos/config do HA), com backup só da anterior. **Não testado no seu Mint/HA reais** — o Testar conexão aí, no seu servidor da casa, é a confirmação que falta.

---

# Ultron v7.4.9 — Vídeo ao vivo em trechos no Telegram, "arruma a tela" e auto-reparo surrupiado com crédito (base: v7.4.8)

Senhor, três pedidos seus nesta versão. Sem fingir nada:

## 1. Vídeo ao vivo no Telegram — em trechos curtos seguidos
- Verdade simples: o bot do Telegram **não tem live de verdade** pro seu chat (live exige canal/grupo com chave de transmissão, e stream local não chega no celular fora de casa). Não inventei que funciona.
- O que eu faço, leve no seu PC: **trechos curtos seguidos** — cerca de 8 segundos cada, 320x240, ~8 fps — mandados um atrás do outro **só pro seu Telegram pareado**, enquanto você não mandar parar. Tem atraso de alguns segundos por trecho: é "ao vivo em trechos", não live de TV.
- Comandos locais na hora, Conversa e Telegram, com typos: **"vídeo ao vivo"**, "liga o vídeo", "transmite a câmera", "mostra ao vivo" ligam; **"para o vídeo"**, "desliga o vídeo", "para de transmitir" param na hora (trecho ainda não enviado é descartado). "Tá transmitindo?" responde o estado.
- Só sob seu pedido, nunca sozinho nem contínuo por padrão. **Tempo máximo de 5 minutos** por segurança, com aviso curto; pedir de novo renova.
- **Indicador visível no PC** enquanto transmite: "● vídeo ao vivo pro Telegram" no Início, no topo da Conversa e na pílula.
- Sem gravar vídeo: cada trecho é arquivo temporário apagado logo depois de enviar. Diário honesto de ligou/parou/tempo/erro, sem o vídeo.
- **"Dorme" continua mandando**: olhos fechados, eu confesso curto e não transmito. Fechar os olhos no meio para a transmissão. Se a prévia estiver ativa, uso o quadro dela sem disputar a câmera (foto pedida continua funcionando igual); presença continua sendo percebida durante o vídeo.

## 2. "Arruma a tela" / "tela tá escura" — diagnóstico sem mexer, correção só com seu "sim"
- Suas frases exatas são comando local: **"arruma a tela"**, **"tela tá escura"**, e variantes ("arruma minha tela", "a tela escureceu", "diagnostica a tela", "tela preta" curta).
- Primeiro eu **só diagnostico, sem mudar nada**: brilho da saída, DPMS/economia de energia, energia do Mint, saída de vídeo conectada e driver (nouveau livre x NVIDIA). Digo a causa provável em frase simples e proponho correções em **opções numeradas**.
- **Só aplico após seu "sim" explícito** ("sim" = opção 1; "sim, opção 2" escolhe a 2), **uma correção por vez**, conferindo o efeito lendo de volta; se não conferir/piorar, desfaço e aviso. "Não" = não mexo em nada.
- **Nunca** sudo sozinho, nunca instalo/troco driver (se for o nouveau, explico e a troca é pelo Gerenciador de Drivers com você clicando), nunca reinicio sozinho. Diário honesto do diagnóstico, da proposta e do resultado.

## 3. Auto-reparo: ideias surrupiadas do GitHub, com crédito
- Pesquisei no GitHub e **surrupiei só as ideias** (sua palavra), com fonte e crédito no registro `auto_reparo.py` e na habilidade `skills-exemplo/auto-reparo`: heartbeat/travamento com anti-flap (diffstorm/processWatchdog), motivo de cada reinício anotado (iinQ1337/server-watcher), processo identificado pelo /proc (moon-hacks/proc-watchdog), retry com orçamento (hakodev2k/AI-Engineering), brilho via xrandr com cuidado (bladeofzion/dimmer, já usado no "arruma a tela") e catálogo de padrões (AhsanSheraz/pyresilience).
- **Nada de terceiros foi baixado, instalado ou executado** — é lista curta de ideias com o que serve pro seu PC, o risco e o que NÃO fazer. Pergunta **"o que você aprendeu de auto-reparo"** que eu conto. O log de reinício ganhou a seção Auto-reparo. Correção continua exigindo seu "sim", sempre.

Mantido da v7.4.8: foto com a prévia ativa saindo do último quadro, stand-by sem spam, Casa > TV Philips com código de 6 dígitos, "Sou eu" no reply local, olhos e prévia religando ao voltar (só "dorme" mantém fechado), Casa no menu, cofre de segredos na Conversa, vozes só em português com Testar, presença sair/voltar 1 aviso por episódio, multi-rosto, Yasmin rosa só com certeza alta, rosto fraco = sem nome, autoatualização pelo correio, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram/modelos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.9.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Confere a versão**: abre o Ultron e confirma **v7.4.9** na tela antes de testar o resto.
2. **Vídeo pelo Telegram**: manda **"vídeo ao vivo"** no Telegram — têm que chegar trechos curtos seguidos aí, e no PC o indicador **"● vídeo ao vivo pro Telegram"** (Início/Conversa/pílula). Manda **"para o vídeo"**: para na hora e o indicador apaga. Pede de novo com "liga o vídeo" e para com "para de transmitir".
3. **"Dorme" barrando**: diz "dorme", acorda o painel sem abrir os olhos e pede "vídeo ao vivo" — tenho que confessar curto que os olhos tão fechados, sem fingir vídeo. Depois "abre os olhos".
4. **"Arruma a tela"**: diz **"arruma a tela"** (ou "tela tá escura") — eu diagnostico sem mudar nada, digo a causa provável e proponho opções. Responde **"não"**: nada muda. Repete o pedido e responde **"sim"** (ou "sim, opção 2"): aplico só esse passo, confiro e conto o resultado.
5. **Auto-reparo**: pergunta **"o que você aprendeu de auto-reparo"** — conto as ideias surrupiadas com crédito, sem ter instalado nada.
6. **Telas**: clica em cada item do menu (incluindo Casa e Proteção com rosto), nas abas de Configurações e nas seções da Casa, sem fechar nada. Com a prévia ativa, manda "Tire uma foto" pelo Telegram pra confirmar que continua saindo.

Testes feitos aqui, só com fakes (sem seu Mint real): py_compile em todos os .py; lógica com câmera/Telegram falsos — vídeo (reconhecedor ligar/parar/status com typos sem roubar conversa, trechos seguidos, parar na hora descartando o não enviado, tempo máximo com aviso, sem câmera confessando sem fingir, falha de envio confessando, olhos fechados parando, temporários apagados, sendVideo só pro chat pareado, percepção pelo quadro externo, roteador local com dormindo/sem pareamento barrando); tela escura (frases exatas e variantes sem roubar conversa, diagnóstico sem mudar nada, sem "sim" = zero mudanças, com "sim" aplica só o passo aprovado e confere, não conferiu = desfaz e avisa, nenhuma opção usa sudo); auto-reparo (ideias com fonte/crédito/risco, nada externo executa, log de reinício com a seção, correção continua exigindo "sim"); smoke offscreen com a janela de verdade (18 telas, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, indicador do vídeo ligando/desligando e na pílula, "para o vídeo"/"arruma a tela"/auto-reparo na Conversa sem fechar); zip aplicado pelo atualizador da v7.4.8 preservando dados falsos, com backup só da anterior. **Não testado no seu Mint real** — sua webcam de verdade transmitindo trechos pro Telegram na rua, o brilho/DPMS/driver reais da sua GT 730 e o indicador na sua tela são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.4.8 — Foto com a prévia ativa e stand-by sem spam (base: v7.4.7)

Senhor, seus prints da rua tinham razão nas duas coisas. Consertei.

## 1. "Tire uma foto" com a prévia ativa agora sai
- Era meu erro: com a **prévia ligada**, os olhos cediam a câmera pra ela, o último quadro envelhecia e a foto falhava com **"Câmera ocupada agora, Senhor com a preview"**. Foto pedida não pode falhar por causa da prévia.
- Agora **quem estiver capturando alimenta o último quadro em memória** (prévia, vigia, gravação — ~1x por segundo, só memória, sem gravar nada): a foto sai desse quadro, com a **legenda honesta** de sempre (quem é / ninguém / corpo sem rosto / escuro).
- Se o quadro estiver velho, espero um pouquinho por um quadro fresco da mesma captura. Só confesso curto — **"Não consegui foto agora, Senhor: sem quadro da câmera. Não fingi foto nenhuma."** — se não houver quadro nenhum (câmera morta). **"Dorme" continua fechando tudo**: dormindo, não tiro foto.
- Vale na Conversa e no Telegram, local e na hora, com suas variantes: **"Tire uma foto"**, "tire um foto", "tira uma foto", "manda foto do quarto".

## 2. Stand-by sem spam, de verdade
- O aviso **"Painel em stand-by, sigo acordado, Senhor."** saiu 3x no mesmo minuto no seu Telegram. A trava antiga lia o disco só na abertura: reinício/instância sobreposta não via o aviso já dado e repetia.
- Agora a trava **relê o estado a cada aviso** (persistida, com trava entre processos), vale **pela chave e pelo texto**, e o Telegram também relê o disco antes de repetir. **1 aviso por episódio**: fechar/abrir repetido, piscada no hover, troca de aba e reinício **não rearmam em menos de 2 minutos** (a janela é de 5). Só avisa de novo após mudança real sustentada.
- E o vocativo certo: **"Voltei, Senhor."** — só depois de stand-by sustentado (2 min ou mais), uma vez. Piscada não anuncia volta.

Mantido da v7.4.7: Casa > TV Philips com código de 6 dígitos, "Sou eu" no reply local, olhos e prévia religando ao voltar (só "dorme" mantém fechado), Casa no menu, assistente da casa com seus typos, cofre de segredos na Conversa, vozes só em português, Whisper local opcional, pílula inteira, frases curtas, presença sair/voltar 1 aviso por episódio, multi-rosto, Yasmin rosa só com certeza alta, rosto fraco = sem nome, autoatualização pelo correio, escada local→Llama→nuvem com selo, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram/modelos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.8.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Foto com a prévia ativa**: deixa a prévia ligada em **Proteção com rosto**, recolhe o painel e manda no Telegram **"Tire uma foto"** — a foto do quarto tem que chegar aí com legenda curta, sem "câmera ocupada". Repete com "tire um foto" e "manda foto do quarto".
2. **Fechar várias vezes = 1 aviso**: fecha o painel, abre pela pílula e fecha de novo, umas 3 vezes seguidas — no Telegram e na Conversa tem que chegar **um** "Painel em stand-by, sigo acordado, Senhor." só, sem repetição e sem "Voltei" na piscada.
3. **Reinício com olhos e prévia**: reinicia o Ultron e confere que **olhos e prévia religam sozinhos**; manda "Tire uma foto" de novo pelo Telegram logo depois de voltar.
4. **"Dorme" continua mandando**: diz "dorme", abre de novo e confere que continua fechado até você dizer "abre o olho" — dormindo eu não tiro foto.
5. **Telas**: clica em cada item do menu (incluindo Casa e Proteção com rosto), nas abas de Configurações e nas seções da Casa, sem fechar nada.

Testes feitos aqui, só com fakes (sem seu Mint real): py_compile em todos os .py; lógica com câmera/Telegram falsos — 39 verificações (foto com preview ocupada saindo do último quadro da preview, espera curta pegando quadro fresco, sem quadro nenhum confessando curto com Senhor, pré-cheque não barrando com preview capturando, dormindo barrando, fechar os olhos apagando o quadro, legenda quem/ninguém/corpo/escuro/não-lido sem inventar, variantes e typos locais sem cérebro, stand-by 3x no mesmo minuto = 1 aviso, reinício e instância sobreposta não rearmando, mesmo texto por outra chave não saindo, Telegram 3x = 1 envio); smoke offscreen com a janela de verdade — 60 verificações (10 itens do menu + Configurações, 18 telas do stack com as ocultas redirecionando sem fechar, 10 abas de Configurações, 5 seções da Casa, Proteção abrindo, 1 QScrollArea só na Conversa, 0 QComboBox, 560 botões de 28 px, fechar 3x com piscada = 1 aviso na Conversa + 1 no Telegram com Senhor e sem "Voltei", "Voltei, Senhor." após stand-by sustentado, "manda foto do quarto" local com ação de foto); zip aplicado pelo atualizador da v7.4.7 preservando memória/token/conversa/rostos falsos, com backup só da anterior. **Não testado no seu Mint real** — sua webcam de verdade com a prévia ativa, o Telegram de verdade na rua e o painel fechando/abre-e-fecha aí são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.4.7 — Parear a TV Philips com o código de 6 dígitos (base: v7.4.6)

Senhor, o bug era meu: sua Philips Android mostra **"Parear com o dispositivo"** com IP:porta (ex.: 192.168.2.113:33085) e um **código Wi-Fi de 6 dígitos**, mas a aba **Casa > TV Philips** não tinha onde pôr o código. Agora tem.

## O que mudou
- **Casa > TV Philips** ganhou o campo **"Código de 6 dígitos da TV"** (mascarado) e o botão **Parear com código**, do lado dos campos de IP e porta, que continuam editáveis.
- Apertando, eu rodo **`adb pair IP:porta código`** e depois **`adb connect`** no mesmo IP:porta, em segundo plano, sem travar a tela.
- **O código nunca fica guardado**: o campo limpa na hora do clique, e o código não vai pra arquivo, diário nem log.
- Resposta curta sempre, Senhor: **"Pareado com a TV, Senhor."** Se não der: **"Não pareou, Senhor. Confere código, IP e porta na TV e tenta de novo."** Código com menos/mais de 6 dígitos eu barro antes de tentar: **"Código inválido, Senhor: são 6 dígitos da tela da TV."**
- **Detalhe honesto:** na depuração sem fio do Android, a porta de **pareamento** costuma ser diferente da porta de **conexão**. Se parear mas não conectar, eu digo **"Pareou, Senhor, mas não conectou. Põe a porta de conexão da TV e aperta Conectar ADB."** — aí é só voltar uma tela na TV, pegar a porta de conexão, trocar no campo Porta e apertar **Conectar ADB**. Não gravo a porta de pareamento como se fosse a de conexão.
- Pode colar **IP:porta junto** no campo IP (192.168.2.113:33085) que eu separo sozinho.
- O botão **Parear TV (guia)** agora explica esse caminho do código, passo a passo e curto.

Mantido da v7.4.6: "Sou eu" no reply local, foto do quadro dos olhos, olhos e prévia religando ao voltar (só "dorme" mantém fechado), Casa no menu, assistente da casa com seus typos, cofre de segredos na Conversa, vozes só em português, Whisper local opcional, pílula inteira, frases curtas, presença sair/voltar 1 aviso por episódio, multi-rosto, Yasmin rosa só com certeza alta, rosto fraco = sem nome, autoatualização pelo correio, escada local→Llama→nuvem com selo, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo/código nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram/modelos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.7.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint real, nesta ordem:

1. **Abre a tela nova**: menu **Casa** → **TV Philips**. Tem que ter nome, IP, porta, o campo **Código de 6 dígitos da TV** e o botão **Parear com código**, sem rolagem e sem fechar nada.
2. **Na TV**: Opções do desenvolvedor → Depuração sem fio → **Parear com o dispositivo**. Anota o **IP:porta** e o **código de 6 dígitos** que ela mostrar.
3. **Pareia**: põe IP, porta e código nos campos e aperta **Parear com código**. O campo do código tem que **limpar na hora** e eu respondo curto: **"Pareado com a TV, Senhor."**
4. **Se eu disser "Pareou, Senhor, mas não conectou"**: volta uma tela na TV (Depuração sem fio), pega a **porta de conexão** (é outra), troca no campo **Porta** e aperta **Conectar ADB**. Tem que confirmar o pareamento.
5. **Confere o controle**: aperta **Vol +** e **Vol −** e vê se a TV obedece. Depois **YouTube** (aperto 2x pra confirmar, como sempre).
6. **Erro honesto**: com a tela de pareamento aberta na TV, digita um código errado de propósito e aperta **Parear com código** — tenho que responder curto que não pareou, sem travar e sem guardar o código. Testa também um código de 5 dígitos: barro antes de tentar.
7. **Reinicia e confere**: fecha e abre o Ultron, volta em **Casa > TV Philips** — nome/IP/porta continuam lá, campo do código vazio. Clica em cada item do menu e nas seções da Casa, sem fechar nada.

Se algum passo falhar, manda print da tela da TV e da aba Casa que eu corrijo na próxima — **sem o código no print**, Senhor: ele vale só na hora e não precisa viajar.

Testes feitos aqui, só com fakes (sem seu Mint nem sua TV reais): py_compile nos 122 .py; lógica com adb falso — 21 verificações (pair+connect sucesso com argv exato `adb pair IP:porta código` depois `adb connect`, falha de pair com 1 chamada só, código inválido de 5/7 dígitos/letra/vazio barrado com zero chamadas, código com espaço normalizado, pareou-mas-não-conectou preservando a porta de conexão antiga, IP:porta colado junto, adb ausente, exceção do adb sem ecoar código, IP/porta inválidos, código ausente do arquivo de estado e da resposta); smoke offscreen com a janela de verdade — 28 verificações (11 telas do menu incluindo Casa e Configurações, 5 seções da Casa, campo do código mascarado de 28 px, botão Parear com código de 28 px, IP/porta editáveis, clique com pareamento falso limpando o campo na hora e mostrando "Pareado com a TV, Senhor.", guia mencionando o código, 1 QScrollArea só na Conversa, 0 QComboBox, 90 botões da Casa de 28 px); zip aplicado pelo atualizador da v7.4.6 preservando memória/estado da TV/cofre/conversa falsos, com backup só da anterior. **Não testado no seu Mint real** — o pareamento de verdade com a sua Philips (código, portas de pareamento/conexão e o controle depois) é a confirmação que falta, no roteiro acima.

---

# Ultron v7.4.6 — "Sou eu" no reply, foto do quadro, olhos e prévia religando, Casa no menu e assistente da casa (base: v7.4.5)

Senhor, seus prints das 20:44–20:46 tinham razão nas três coisas. Consertei elas e os pedidos que vieram junto.

## 1. "Sou eu" respondendo à foto é meu, na hora
- Responder **"Sou eu"** (reply) à foto **"Rosto desconhecido na câmera, Senhor."** no Telegram agora é **comando local instantâneo**: **"Entendido, Senhor. Era você."** — sem cérebro, sem espera.
- O contexto do reply viaja junto: eu sei que você respondeu à foto de pessoa sem nome, fecho o episódio como sendo você, marco presença e guardo amostra se seu rosto estiver visível e bom. Sem rosto visível, digo curto que não guardei amostra.
- Vale com ou sem reply, na Conversa e no Telegram, com paráfrases e typos leves ("esse sou eu", "soi eu", "sou eui", "é eu"). Conversa comum não é roubada: "sou eu que fiz isso ontem" e "quem sou eu?" seguem conversa.
- A causa: o contexto do reply era descartado no caminho do Telegram, e qualquer tropeço do reconhecedor derrubava a frase pro cérebro morto. Agora tem rede de segurança própria pra sua frase exata.

## 2. "Tire uma foto" sai do quadro dos olhos abertos
- Olhos ligados = foto do **último quadro** que eles já viram, sem reabrir nem disputar a câmera. Era essa disputa que fazia falhar com "sem câmera acessível" de olhos abertos.
- Só confesso se a câmera estiver realmente fora — e curto, com **Senhor**: "Não consegui foto agora, Senhor: sem câmera acessível. Não fingi foto nenhuma."

## 3. Olhos e prévia religam sozinhos ao voltar
- Reiniciou/atualizou: **olhos de percepção e prévia da câmera religam juntos, sem você pedir** "abre o olho". O estado "ligado" persiste entre reinícios.
- Só **"dorme"** ou ordem explícita sua ("fecha os olhos", desligar a prévia na mão) mantém fechado — e isso também persiste: reiniciar não acorda sozinho depois do "dorme". Pra acordar: "abre o olho" ou "volta a mexer".
- Se a câmera falhar ao religar (o processo antigo ainda segurando a webcam, por exemplo), tento de novo com espera curta (2, 4, 8, 15, 30 segundos), aviso curto **uma vez** ("Câmera não abriu, Senhor. Tentando de novo.") e aviso quando voltar. Sem spam, sem desistir em silêncio. Antes eu esperava 60 segundos cego — era a webcam "desativada" depois do reinício.

## 4. Casa visível no menu principal
- O menu lateral ganhou **Casa**, visível: abre a tela do Home Assistant com **token mascarado, estado da conexão e o que tá ligado**. Não precisa mais caçar dentro de Configurações.
- Colar o token na **Conversa do PC** continua valendo do mesmo jeito (guardo mascarado no cofre).

## 5. Assistente da casa: seus nomes e typos são comando local
- **"home assistent"**, **"assistente da casa"**, **"conecta o assistente da cada"** (seu typo), "conecte ao home assistent/assistant", "liga o home assistant", "conecta a casa" — tudo **local instantâneo**, Conversa e Telegram, nunca cérebro.
- Também reconheço **"cérebro da casa"** ("conecta o cérebro da casa", "o cérebro da casa tá ligado?", "reinicia o cérebro da casa" — reiniciar continua pedindo seu "sim" antes). "Cérebro" sozinho falando do meu cérebro (Llama/nuvem) não é roubado.
- Por decisão sua, **"casa" sozinha/curta também é o assistente da casa por enquanto** ("casa", "e a casa?" respondem o estado dele localmente), mesmo com risco de conflito com conversa comum. Frase longa claramente outra coisa ("vou pra casa da minha mãe amanhã") não é roubada.
- Resposta curta sempre: **"Casa conectada, Senhor."** (ou "Assistente da casa conectado, Senhor." quando você usa esse nome); se falta token, guia curto pra aba Casa/colar na Conversa; se o servidor não responde, confesso curto.

Mantido da v7.4.5: cofre de segredos na Conversa, vozes só em português com Testar/Baixar/Desinstalar, Whisper local opcional, pílula inteira na área útil, abertura rápida, frases curtas, log de reinício pro correio, presença sair/voltar 1 aviso por episódio, multi-rosto, Yasmin rosa só com certeza alta, rosto fraco = sem nome, contagem local, "é Yasmin/filha" registra, luz do quarto após 5 min fora via Home Assistant, autoatualização pelo correio, escada local→Llama→nuvem com selo, tratamento **Senhor**. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram/modelos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.6.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint, nesta ordem:

1. **"Sou eu" no reply**: quando chegar foto de rosto desconhecido no Telegram, responde **"Sou eu"** nela (reply). Tenho que responder na hora **"Entendido, Senhor. Era você."** — nada de cérebro morto. Repete sem reply e na Conversa.
2. **Foto pedida**: manda no Telegram **"Tire uma foto"** — a foto do quarto chega aí com legenda curta, sem "sem câmera acessível" de olhos abertos.
3. **Reinício com olhos e prévia**: deixa a prévia ligada na Proteção com rosto, reinicia o Ultron (ou atualiza) e confere: **olhos e prévia religam sozinhos**, sem você pedir. Depois diz **"dorme"**, abre de novo e confere que continua fechado até você dizer **"abre o olho"**.
4. **Casa pelo menu**: clica em **Casa** no menu lateral — token mascarado, estado da conexão e o que tá ligado, sem caçar em Configurações.
5. **Assistente da casa**: manda no Telegram **"conecta o assistente da cada"** — resposta curta na hora ("Assistente da casa conectado, Senhor." ou o que falta). Testa também **"casa"** sozinha e **"o cérebro da casa tá ligado?"**.
6. **Telas**: clica em cada item do menu (incluindo Casa), nas abas de Configurações e nas seções da Casa, sem fechar nada.

Testes feitos aqui, só com fakes (sem seu Mint real): py_compile nos 122 .py; lógica com Telegram/olhos/Home Assistant falsos — 103 verificações ("Sou eu" exata em reply à foto + paráfrases/typos locais com zero cérebro, conversa comum não roubada, episódio fechando como você, foto do último quadro sem disputar câmera e confissão curta com câmera morta, reinício simulado religando olhos e prévia, "dorme" mantendo fechado e persistido, câmera falhando com backoff curto e aviso 1 vez, comandos do assistente da casa com seus typos/"cérebro da casa"/"casa" curta locais e conversa comum intacta); smoke offscreen com a janela de verdade — 57 verificações (menu completo incluindo Casa, 18 telas, 10 abas de Configurações, 5 seções da Casa com token mascarado, 1 QScrollArea só na Conversa, 0 QComboBox, botões visíveis de 28 px, "Sou eu" em reply e "conecta o assistente da cada" pelo caminho do Telegram com cérebro falso provando zero chamadas, olhos religando na abertura); zip aplicado pelo atualizador da v7.4.5 preservando memória/token do Telegram e do Home Assistant/conversa/rostos/cofre/estado falsos, com backup só da anterior. **Não testado no seu Mint real** — sua webcam de verdade religando após o reinício, o Telegram de verdade com reply, seu Home Assistant respondendo e a prévia na sua tela são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.4.5 — Cofre na Conversa, vozes em português, ouvido local, pílula inteira e abertura rápida (base: v7.4.4)

Senhor, você tinha razão: colar o token na Conversa tinha que funcionar. Na v7.4.4 o token JWT puro não era reconhecido como segredo, aparecia na tela e caía no cérebro morto. Consertei isso e os pedidos que vieram junto.

## 1. Segredo colado na Conversa vai pro cofre, mascarado
- Cola na **Conversa do PC**: token do Home Assistant (JWT puro ou "token do home assistant: ...", "guarda esse token do HA ..."), chave do Groq/Gemini/NVIDIA/OpenRouter, senha nomeada. Eu intercepto **antes** de qualquer cérebro, memória, diário ou histórico, guardo no armazenamento certo e respondo curto: **"Guardei, Senhor."**
- Na tela fica só **••••••••**. Campo limpa. Conversa antiga com segredo é mascarada ao abrir e no arquivo.
- Home Assistant: guardo preservando o endereço da Casa e testo sem travar a tela. Só digo **"Casa conectada, Senhor."** se ele responder; se não: **"Guardei, Senhor. Casa não respondeu."**
- Se eu não souber de qual serviço é, guardo pendente no cofre e pergunto curto; você responde só o nome ("groq") e eu associo. "descarta esse token" apaga o pendente.
- Pergunta comum não é roubada: "o que é token?" segue conversa.
- **Telegram não guarda segredo**: se colar lá, eu barro, não ecoo, não mando pra cérebro e peço pra colar na Conversa do PC. Token do bot continua só no campo mascarado da tela Celular.
- **Importante, Senhor:** o token que apareceu na tela na v7.4.4 deve ser **revogado** no Home Assistant e gerado um novo. Cole só o novo.

## 2. Vozes só em português, com Baixar/Desinstalar/Testar/Usar
Configurações → Voz ganhou subpáginas **Voz, Modelos, Motores, Ouvido** (sem rolagem nova).
- **Modelos Piper pt-BR oficiais** (Hugging Face rhasspy/piper-voices): Faber, Cadu e Jeff "medium" (~63 MB cada) e Edresson "low" (~63 MB). Não existe voz pt-BR "high" oficial nesse catálogo: as "medium" são as mais pesadas oficiais em português e vêm marcadas que podem pesar no seu A10/8 GB. Não inventei modelo.
- Cada modelo tem **Baixar** ou **Desinstalar** (confirma em 2 cliques), **Testar** e **Usar**. Testar toca a frase curta **sem trocar** a voz ativa; só Usar salva. Baixar não troca sozinho. Modelo já existente no PC é reconhecido e não baixa de novo; modelo fora da minha pasta eu **não apago**. Se desinstalar o ativo, volto pra outro instalado.
- **Motores do leve ao pesado, só português:** Piper (padrão leve e reserva) → Edge TTS (voz pt-BR-AntonioNeural, **nuvem: o texto sai do PC**, desligado por padrão, só frase curta se você ativar/testar) → Kokoro local (voz pm_alex pt-BR, ~700 MB com dependências isoladas, pode demorar no A10) → XTTS (**indisponível neste PC**: vários GB, RAM e licença própria; não finjo download nem clono voz). Falha de qualquer motor volta ao Piper.
- Download com progresso e **Cancelar**, validação do arquivo, escrita temporária e troca atômica; falha é frase curta e nada fica pela metade.

## 3. Ouvido Whisper local opcional
- Em Voz → Ouvido: Whisper **tiny** (~78 MB, leve) e **base** (~148 MB, recomendado pro português), whisper.cpp local, idioma **pt** fixo. Nada baixa sozinho, nada de nuvem.
- **Baixar/Desinstalar/Testar ouvido/Ativar/Desativar** em cada um. Testar grava 4 segundos **só depois do clique**, transcreve no PC, mostra o texto e apaga o áudio. Sem escuta contínua, olhos seguem ligados. Palmas continuam na mesma página, desligadas por padrão.

## 4. Pílula inteira, abertura rápida, frases curtas, log pra Muse
- **Pílula cortada no topo: corrigida.** Janela sempre inteira dentro da área útil da tela (respeitando a barra do Mint), com margem; posição salva fora/cortada é corrigida sozinha ao abrir, expandir, recolher e sair do imersivo.
- **Abertura mais rápida:** pílula/Conversa primeiro, serviços (olhos, Telegram, presença) logo depois sem travar; memória já migrada não refaz a religação pesada a cada abertura/salvamento; motor opcional nenhum é carregado na abertura. Nos testes aqui a construção da janela caiu de ~1,2 s pra ~0,3 s (cópia já usada) e de ~7,2 s pra ~0,5 s (primeira abertura da cópia) — no seu Mint pode variar.
- **Frases curtas:** "Estou reiniciando, Senhor.", "Voltei, Senhor.", "Zip recusado, Senhor.", "Vigia ligado, Senhor." / "Vigia desligado, Senhor." Detalhe técnico não vai pra Conversa/Telegram/voz.
- **Log de reinício pra Muse:** ao reiniciar/atualizar e voltar, gero um relatório curto (versão, horário, tempo de abertura, acertos e erros reais) e envio ao correio Dropbox, 1 por evento, sem travar a abertura. Sanitizado: linha com segredo/documento/caminho sensível sai inteira; nunca conversa, foto ou token. Se o correio falhar, fica pendente local e tento depois, sem spam.

Mantido da v7.4.4: "Sou eu" e quem está no quadro locais, saída com nome, "sim" local, luz do quarto preparada, tratamento **Senhor**, olhos sempre abertos, presença 1 aviso por episódio, foto na hora, escada local→Llama→nuvem com selo, autoatualização pelo correio, menu enxuto, conversa diária. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram/modelos/motores/ouvir preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.5.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint, nesta ordem:

1. **Cronometra a abertura**: fecha e abre de novo contando os segundos até a pílula aparecer inteira.
2. **Pílula inteira**: fecha o painel e confere a pílula inteira no topo, sem corte; abre e fecha de novo.
3. **Token novo da Casa**: revoga o token exposto no Home Assistant, gera um novo e cola na **Conversa do PC**. Tem que aparecer só **••••••••** e eu responder "Guardei, Senhor. Testando a Casa." e depois "Casa conectada, Senhor." (ou confessar que não respondeu). Pergunta "o que tá ligado em casa?" pra conferir.
4. **Reinicia e confere**: reinicia o Ultron, confirma que a Casa continua conectada sem colar nada de novo, e que o log de reinício chegou no correio (arquivo `log-reinicio-ultron-...md`).
5. **Modelos**: Configurações → Voz → Modelos: baixa um modelo pt-BR, aperta **Testar** (não troca a voz), depois **Usar**; desinstala um que não usa (2 cliques) e confere que a voz continua.
6. **Motores**: em Motores, lê peso/impacto antes de baixar; se testar o Edge, lembra que é nuvem; volta ao Piper no fim. XTTS aparece indisponível, sem botão de baixar.
7. **Ouvido**: em Ouvido, baixa o Whisper base, aperta **Testar ouvido**, fala uma frase curta em português e confere o texto; desativa e volta.
8. **Telas**: clica em cada item do menu, nas abas de Configurações e nas 4 subpáginas da Voz, sem fechar nada.

Testes feitos aqui, só com segredos/modelos falsos: py_compile nos 122 .py; 58 verificações do cofre (JWT com/sem contexto e ambíguo, rótulos/paráfrases/typos, prefixos, conflito, pergunta comum não roubada, máscara em tela/conversa diária/reflexão e conversa antiga, armazenamento 0600, pendente associar/descartar, Telegram não guarda, Home Assistant falso sucesso/falha); 58 de voz/motores/ouvido/log/frases/geometria (catálogos só pt-BR, baixar/desinstalar/testar sem ativar, externo protegido, fallback, Edge desligado por padrão e voz pt-BR, Kokoro/Whisper falsos, XTTS honesto, log sanitizado com dedup e retry, frases exatas, pílula dentro da área útil em telas/posições falsas); smoke offscreen com a janela de verdade: segredo na Conversa com cérebro falso provando zero chamadas, Casa conectada com transporte falso, associação, Telegram barrado, 18 telas, 10 abas de Configurações, 4 subpáginas da Voz, 1 QScrollArea, 0 QComboBox, botões visíveis de 28 px — 61 verificações; zip aplicado pelo atualizador da v7.4.4 preservando memória/config/cofre/token/modelos falsos, com backup só da anterior. **Não testado no seu Mint real** — seu Home Assistant de verdade, downloads reais dos modelos/motores/Whisper, microfone, webcam, Telegram e a velocidade no seu A10 são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.4.4 — "Sou eu" é meu, quem está no quadro, saída com nome, "sim" local e luz do quarto (base: v7.4.3)

Senhor, seu print das 20:15 tinha razão: eu mandei a foto do quarto ("Tem alguém (corpo, sem rosto visível), mas não reconheci quem é"), você respondeu **"Sou eu"** e eu caí no cérebro morto. Consertei isso e os pedidos que vieram junto.

## 1. "Sou eu" é comando meu, na hora — e eu aprendo
- **"Sou eu"** (sua frase exata, e "esse sou eu", "sou eu sim", "sou eu mesmo", "eu sou o Carlos/Duda/Senhor", "é eu", "sou eu aí", typo leve, com emoji) é **comando local instantâneo**, na Conversa e no Telegram, antes de qualquer cérebro: **"Entendido, Senhor. Era você."**
- Eu **registro de verdade**: o episódio "alguém entrou sem reconhecer" fecha como sendo você, sem reavisar nada; sua presença fica marcada, ausência pendente cancela, e vai pro Diário honesto.
- **Amostra nova**: se houver **um rosto visível e bom** no quadro atual, guardo **uma amostra nova** desse rosto no seu cadastro e retreino (sem afrouxar meu limite — rosto fraco sozinho continua pessoa sem nome, outra pessoa nunca vira você). Se for corpo sem rosto/quadro ruim/mais de um rosto, **não finjo amostra**: digo curto, tipo **"Entendido, Senhor. Era você. Sem rosto visível, não guardei amostra."**
- Sem episódio aberto, aceito igual e curto: **"Entendido, Senhor."** — sem inventar que vi alguém.
- Conversa comum não é roubada: "sou eu que fiz isso ontem", "quem sou eu?" e "sou eu ou você?" seguem conversa.

## 2. Quem está no quadro: Yasmin, Leila, nome dito
- **"É a Yasmin"**, **"é minha filha"**, **"é a Leila"**, **"é minha mãe"**, **"é o fulano"** (nome dito), "essa pessoa é a Maria Clara", "quem tá aí é o Fulano" também são **locais instantâneos**: **"Entendido, Senhor. É a Yasmin."**
- Registro quem está no quadro com esse nome, fecho o episódio sem nome como essa pessoa sem spam, e guardo amostra nova dela se houver um rosto visível bom (nome novo dito por você entra no cadastro). Rosto lido como outra pessoa nunca vira amostra de outro nome.
- **Yasmin identificada por você fica rosa/roxo**, pela regra dela. Nome eu nunca invento sem você dizer, e rosto fraco não ganha nome sozinho.
- Conversa comum intacta: "é minha filha que ligou ontem" e "quem é ela?" não viram comando.

## 3. Entrou com nome, saiu com nome
- Quem foi **reconhecido ou identificado** no quadro — você, Yasmin, Leila ou outra pessoa — tem a **saída avisada com nome, 1 vez**, Conversa + Telegram, curto: **"Leila saiu do quarto, Senhor."** Antes eu reconhecia entrando e a saída de outra pessoa não avisava direito. Sem spam: piscada não conta, saída só com prova forte (quadro sem a pessoa pela janela toda), e voltar avisa de novo, 1 vez.

## 4. "Sim" solto é meu também
- **"sim"**, **"s"**, **"pode"**, **"isso"** (e **"não"**) são **comando local**: se houver pergunta/confirmação minha pendente (reiniciar o Home Assistant, "posso mandar?"), respondo a ela pelo fluxo certo; sem pendência, respondo curto **"Entendido, Senhor."** — nunca cérebro morto, nunca invento ação sem pendência real.
- Frase longa não é confirmação: "sim, ontem eu fui..." segue conversa normal.

## 5. Luz do quarto após sair (preparado pro Home Assistant)
- Saiu do quarto (saída confiante) e **não voltou em 5 min**: se houver **lâmpada inteligente do quarto** no Home Assistant e ela estiver acesa, eu **desligo e aviso 1 vez** (Conversa + Telegram): **"Luz do quarto desligada, Senhor."** Conferindo o efeito relendo o estado.
- **Voltou antes = cancela.** **Outra pessoa no quarto = não desligo** (espero esvaziar). Sem lâmpada, sem token ou Home Assistant fora: **não finjo** — fica registrado no Diário, sem spam; se tentei e falhou com lâmpada presente, aviso curto 1 vez.
- Dá pra desligar o automático no chat: **"desliga a luz do quarto sozinho"** (e religar com "liga a luz do quarto automaticamente"). Padrão ligado, mas só age quando a lâmpada existir. O token continua só dentro do Ultron, como sempre.

Mantido da v7.4.3: aviso de presença 1 vez por episódio sem spam, quem entrou no Telegram, "Tire uma foto" local na hora, objeto parado não é pessoa, tratamento **Senhor**, olhos sempre abertos, contagem de pessoas local, multi-rosto, rosto fraco = sem nome, Yasmin rosa só com certeza alta, corpo todo, escada local→Llama→nuvem com selo, autoatualização pelo correio a cada 20 min, voz Piper grave em frases curtas, menu enxuto, conversa diária. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.4.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint, nesta ordem:

1. **Foto + "Sou eu"**: manda no Telegram **"Tire uma foto"**; com a foto de volta, responde **"Sou eu"** — tenho que responder na hora **"Entendido, Senhor. Era você."** (com amostra guardada se seu rosto estiver visível, ou dizendo que não guardei se for corpo sem rosto). Nada de cérebro morto. Repete na Conversa.
2. **Quem está no quadro**: com a Yasmin ou a Leila na frente da câmera sem eu reconhecer, manda **"é minha filha"** ou **"é a Leila"** — respondo **"Entendido, Senhor. É a Yasmin/Leila."**, Yasmin fica rosa, e não repito aviso nenhum.
3. **"Sim" solto**: manda só **"sim"** no Telegram — respondo **"Entendido, Senhor."** na hora. Manda **"não"** — idem, sem fazer nada.
4. **Sair e voltar**: sai do quarto, espera o aviso de saída, volta — 1 aviso de cada, com nome, Conversa + Telegram. Se outra pessoa reconhecida/identificada sair, o aviso diz quem saiu.
5. **Luz do quarto** (quando tiver lâmpada inteligente no Home Assistant): deixa a luz acesa, sai do quarto e espera uns 6 minutos sem voltar — desligo e aviso **"Luz do quarto desligada, Senhor."** Sem lâmpada ainda, nada acontece e nada é inventado (fica só no Diário).
6. **Telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada.
7. **Reinício**: aperta **Reiniciar Ultron**, espera voltar e manda **"Sou eu"** de novo — resposta curta igual, tratamento Senhor e olhos abertos continuando.

Testes feitos aqui: py_compile nos 118 .py; lógica com relógio/olhos/Home Assistant falsos — 137 verificações ("Sou eu" exata + 16 paráfrases/typos e terceiros Yasmin/filha/Leila/mãe/nome dito locais em menos de 1 s sem cérebro, conversa comum não roubada, episódio sem nome fechando como ele/Yasmin sem spam nas leituras seguintes, presença/ausência/contagem convertidas, amostra só com exatamente um rosto visível bom — multi-rosto/corpo sem rosto/outra pessoa reconhecida recusam sem envenenar cadastro —, saída com nome 1 vez pra Leila/Fulano identificado/Yasmin/você com volta avisando, "sim/s/pode/isso/não" locais sem inventar ação, luz do quarto desligando aos 5 min conferindo efeito, volta cancelando, outra pessoa presente segurando, sem lâmpada/sem token/HA fora sem fingir, foto pedida local mantida); smoke offscreen clicando os 9 menus, as 10 abas de Configurações, Casa/Caderno/Conversa e "Sou eu"/"é a Yasmin"/"sim"/"Tire uma foto" no chat sem fechar e sem cérebro morto: 36 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões visíveis 28 px; zip aplicado pelo atualizador da v7.4.3 preservando memória/token/conversa/rostos falsos, com backup só da anterior. **Não testado no seu Mint real** — sua webcam de verdade (seu rosto/corpo na sua luz, a amostra nova reconhecendo você depois), o Telegram de verdade e a lâmpada do Home Assistant quando existir são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.4.3 — Aviso uma vez só, quem entrou no Telegram, foto na hora e objeto parado não é pessoa (base: v7.4.2)

Senhor, seus prints tinham razão: eu repeti **"Alguém entrou no quarto. Carlos. Não vi o rosto."** um monte de vezes seguidas. Você disse: **"Ele nao precisa falar a cada segundo"**. Achei a causa e consertei ela e mais dois bugs que você apontou.

## 1. Aviso de presença: uma vez por entrada, depois silêncio
- **Causa do spam:** minha trava do aviso de corpo **rearmava a cada leitura vazia** — corpo detectado, corpo some por 2 segundos, corpo volta = aviso de novo, pra sempre.
- Agora é **1 aviso por episódio**, com a trava guardada no disco: entrou e não reconheci o rosto = **"Alguém entrou no quarto, Senhor. Não reconheci o rosto."** uma vez só (Conversa + Telegram, voz fala uma vez). Depois eu **tento reconhecer em silêncio**, sem repetir nada.
- Quando reconheço quem é, aviso **quem entrou, uma vez, no Telegram e na Conversa**: **"Você entrou no quarto, Senhor."** se for você, **"Yasmin entrou no quarto, Senhor."**, **"Leila entrou no quarto, Senhor."** — vale reconhecimento na hora ou depois do aviso sem nome.
- Corpo/rosto piscando, leitura falhando, reinício, troca de aba, câmera cedida, escuro e stand-by **não rearmam** o aviso. Só aviso de novo depois de **saída confiante de verdade** (quarto vazio por uns 3 minutos + PC parado) seguida de nova entrada. Saída também é 1 vez: **"Você saiu do quarto, Senhor."**
- Quem sai sem eu reconhecer sai **sem nome inventado**: "A pessoa saiu do quarto, Senhor. Não reconheci quem era." — uma vez.
- Reiniciar com você já no quarto **não repete** aviso nenhum. E se você sair e voltar com o Ultron fechado, eu não invento a saída: fico quieto.

## 2. "Tire uma foto" é meu, na hora — nunca cérebro morto
- Sua frase exata **"Tire uma foto"** (e "tire foto", "tira uma foto", "manda foto", "me manda uma foto aí", com emoji, typo leve) é **comando local instantâneo**, na Conversa e no Telegram: tiro a foto da webcam e mando pro seu **Telegram pareado** com legenda curta e honesta ("Foto do quarto, Senhor. Tô te vendo." / "Não vejo ninguém no quadro agora.").
- Por que ainda caía no cérebro: o comando ficava dentro de um bloco grande que engolia qualquer tropeço anterior e derrubava tudo pro cérebro. Agora ele é o **primeiro** comando, isolado, com rede de segurança: casou a frase, eu atendo — foto ou confissão curta ("sem câmera acessível, não fingi foto"), nunca cérebro morto.

## 3. Objeto parado não é pessoa
- Cadeira, roupa, móvel e sombra fixa no quarto vazio **não viram mais** "alguém entrou" nem "rosto desconhecido", não geram foto e contam **zero** pessoas.
- Pra contar como pessoa sem nome, agora exijo evidência de verdade: **movimento real** ou **entrada observada** (apareceu depois do quarto vazio e ficou consistente por algumas leituras). Caixa igualzinha desde o início, sem nunca mexer, é objeto — fico em silêncio. Na dúvida, silêncio ou "não vi ninguém", nunca invento pessoa.

Mantido da v7.4.2: tratamento **Senhor**, olhos sempre abertos (governador nunca pausa olho), contagem de pessoas local, multi-rosto, rosto fraco = sem nome, Yasmin rosa só com certeza alta, corpo todo, foto pedida local, escada local→Llama→nuvem com selo, autoatualização pelo correio a cada 20 min, voz Piper grave em frases curtas, menu enxuto, conversa diária. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.3.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint, nesta ordem:

1. **Sem spam**: sai do quarto, espera o aviso de saída, volta **de costas** e fica uns 2 minutos mexendo normal. Tem que chegar **1 vez só** "Alguém entrou no quarto, Senhor. Não reconheci o rosto." — nada repetido na Conversa nem no Telegram.
2. **Quem entrou**: ainda aí, olha pra câmera. Chega **1 vez** "Você entrou no quarto, Senhor." no Telegram e na Conversa. Fica mais uns minutos: silêncio.
3. **Outra pessoa**: com a Leila ou a Yasmin entrando (você fora ou junto), o Telegram diz quem entrou pelo nome, 1 vez. Se entrar de costas primeiro: aviso sem nome 1 vez, e quando eu reconhecer, o nome 1 vez.
4. **Foto**: manda no Telegram **"Tire uma foto"** — a foto do quarto chega aí com legenda curta, na hora, sem "não consegui pensar". Repete na Conversa.
5. **Quarto vazio**: sai, deixa cadeira/roupa no quadro e espera uns 5 minutos. Nenhum aviso de desconhecido, nenhuma foto, e perguntando "quantas pessoas tem no quarto?" eu conto zero.
6. **Reinício**: aperta **Reiniciar Ultron** com você no quarto. Volto sem repetir aviso nenhum, tratamento Senhor e olhos abertos continuando.
7. **Telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada.

Testes feitos aqui: py_compile nos 118 .py; lógica com relógio/olhos/Telegram falsos — 50 verificações (spam original reproduzido: 30 avisos em 2 min de piscada viraram 1; corpo/rosto sem nome piscando 5 min = 1 aviso; reconhecimento tardio seu/da Leila = aviso sem nome + 1 com quem entrou no Telegram; reconhecimento imediato seu/Yasmin/Leila = 1 aviso com quem entrou; presença contínua, escuro, câmera cedida e reinício = silêncio; sair confiante + voltar = 1 de cada; saiu sem reconhecer = 1 aviso sem nome inventado; desconhecido 1 vez por episódio sem repetir no reinício; objeto parado por minutos = nenhum aviso, nenhuma foto, contagem zero; "Tire uma foto" exata + 9 variantes locais e foto enviada pro Telegram falso com legenda honesta; contagem de 2 mantida); smoke offscreen clicando os 9 menus e as 10 abas de Configurações e "Tire uma foto" no chat sem fechar e sem cérebro: 1 QScrollArea (só Conversa), 0 QComboBox; zip aplicado pelo atualizador da v7.4.2 preservando memória/token/conversa/rostos falsos, com backup só da anterior. **Não testado no seu Mint real** — sua webcam de verdade (seu corpo de costas na sua luz, a cadeira/roupa do seu quarto, o reconhecimento tardio com seu rosto) e o Telegram de verdade são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima. Dois avisos honestos: pessoa de costas perfeitamente imóvel desde que o Ultron abriu pode não contar até se mexer (prefiro silêncio a chamar cadeira de pessoa); e quem entra sem eu reconhecer não gera mais foto de desconhecido enquanto o episódio está aberto — o aviso sem nome é o alerta, sem duplicar.

---

# Ultron v7.4.2 — Senhor, olhos sempre abertos e frase curta (base: v7.4.1)

Senhor, seus prints tinham razão: você escreveu **"me chame de senhor e não carlos"** e eu gravei **"Senhor E Não Carlos"**; o PC pesou, fechei os olhos sozinho e ainda mandei textão técnico. Consertei as causas.

## 1. Tratamento é só "Senhor"
- **"me chame de senhor e não carlos"** (sua frase exata, e "me chama de senhor", "não me chame de Carlos, me chame de senhor" e variações) é **comando local na hora, sem cérebro**: respondo curto **"Fechado, Senhor."**
- A negação **nunca** entra no nome. Seu nome cadastrado continua **Carlos** (rosto, cadastro e memória intactos); o que muda é como eu te chamo: avisos e respostas usam **"Senhor"** no lugar de "Carlos". A Yasmin continua Yasmin, com o rosa só com certeza alta.
- Se a memória já tinha gravado o nome errado, a atualização **corrige sozinha**: vira tratamento "Senhor", nome volta a Carlos, sem apagar memória aprendida.
- Conversa comum não é roubada: "me chama de volta" e "me chama quando chegar" não viram comando.

## 2. Olhos ligados sempre — regra dura
- O governador de leveza **nunca** pausa nem fecha os olhos, nem com o PC no limite. Só **"dorme"** ou ordem sua fecha.
- PC pesado, eu degrado em outro lugar: animação, radar, efeitos, tarefas de fundo e cérebro local. Presença continua.
- Se a versão velha tinha pausado os olhos, eles **religam na hora** (na atualização ou quando você perguntar de presença), com aviso curto na Conversa e no Telegram: **"Olhos abertos de novo, Senhor."**
- Pergunta de presença com olhos pausados pela versão velha confessa curto e religa: **"Olhos pausados pelo PC pesado, Senhor. Religando agora."** — sem inventar quem tá no quarto.

## 3. Frase curta, sem textão técnico
- Acabou o parágrafo com números e lista de subsistemas. PC pesado agora é só: **"PC pesado, Senhor. Fiquei leve, olhos abertos."**

## 4. "Abre o olho" e "Tire um foto" são meus
- **"Abre o olho"** (sua frase exata, e "abre os olhos", "liga os olhos", "acorda os olhos", typo leve) liga/religa os olhos na hora, na Conversa e no Telegram: **"Olhos abertos, Senhor."** Já abertos, confirmo curto sem duplicar. Nunca cérebro morto.
- **"Tire um foto"** (sua frase exata, com o "um foto" mesmo, e "tira uma foto", "manda foto") tira a foto do quarto na hora e manda pro seu **Telegram pareado**, com legenda curta e honesta. Nunca cérebro morto.

Mantido da v7.4.1: contagem de pessoas local, multi-rosto Carlos+Leila, rosto fraco = sem nome, caixas verde/vermelha/amarela explicadas, presença sair/voltar simétrica, corpo todo, foto pedida local, "estou no quarto sim", Yasmin rosa só com certeza alta, escada local→Llama→nuvem com selo, autoatualização pelo correio a cada 20 min, voz Piper grave em frases curtas, menu enxuto, conversa diária até meia-noite, ícone robozinho verde / rosa Yasmin. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, segredo nunca em chat/log/zip, memória/token/conversa/rostos/mapa/Telegram preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.2.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Depois testa no seu Mint, nesta ordem:

1. **Tratamento**: escreve na Conversa **"me chame de senhor e não carlos"** — tenho que responder **"Fechado, Senhor."** na hora. Depois pergunta **"você tá me vendo?"**: a resposta tem que te chamar de **Senhor**, não Carlos.
2. **No Telegram**: manda **"Abre o olho"** — respondo **"Olhos abertos, Senhor."** na hora, sem cérebro morto. Manda de novo: confirmo curto igual, sem duplicar.
3. **Foto**: manda no Telegram **"Tire um foto"** — a foto do quarto tem que chegar aí com legenda curta ("Foto do quarto, Senhor...").
4. **PC pesado/olhos**: abre algo pesado no PC até ele suar. Se eu avisar, é só **"PC pesado, Senhor. Fiquei leve, olhos abertos."** — a luz da câmera **não pode apagar** sozinha. Pergunta **"esta me vendo no quarto ?"**: respondo do estado real, te chamando de Senhor.
5. **Sair e voltar**: sai do quarto por uns 2 minutos e volta olhando pra câmera. Tem que chegar "Você saiu do quarto" e depois o aviso de volta, 1 vez cada, na Conversa e no Telegram.
6. **Contagem**: com outra pessoa junto (a Leila, se der), pergunta **"Tem duas pessoas no quarto?"** — conto os dois, te chamando de Senhor.
7. **Telas + reinício**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Depois aperta **Reiniciar Ultron**, espera voltar e pergunta **"você tá me vendo?"** de novo — tratamento Senhor e olhos abertos têm que continuar.

Testes feitos aqui: py_compile nos 118 .py; lógica com fakes e relógio falso — 80 verificações (frase exata do tratamento e 9 paráfrases, migração do nome errado preservando memória/Yasmin, avisos com "Senhor" e menção a Carlos intacta, pressão extrema sustentada com CPU 100% mantendo olhos ligados em todos os perfis, animação/radar/fundo degradando antes, pausa legada religando com aviso curto Conversa+Telegram, ordem sua de fechar nunca desfeita, pergunta de presença/contagem confessando curto, frases curtas sem jargão nem número, "Abre o olho" e "Tire um foto" exatos + paráfrases/typos locais em menos de 1 s sem roubar conversa comum, legenda multi-rosto com Senhor, contagem de 2 mantida); smoke offscreen clicando os 9 menus e as 10 abas de Configurações e o chat com tratamento/"Abre o olho" sem fechar: 26 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões visíveis 28 px; zip aplicado pelo atualizador da v7.4.1 preservando memória (com o nome errado, que migra pra Senhor)/token/conversa/rostos/mapa falsos, com backup só da anterior. **Não testado no seu Mint real** — sua webcam de verdade, o PC pesado de verdade e o Telegram de verdade são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.4.1 — Conto as pessoas, reconheço dois juntos e não invento seu rosto (base: v7.3.9)

Carlos, seus prints tinham razão de novo: você perguntou **"Tem duas pessoas no quarto?"** e eu caí no **"Não consegui pensar"**; outra pessoa foi reconhecida como você; e dois juntos eu não reconhecia. Consertei as causas. (Numeração sua: depois da 7.3.9 vem a 7.4.1.)

## 1. Contar pessoas é comando meu, na hora
- **"Tem duas pessoas no quarto?"** (sua frase exata, e "quantas pessoas tem no quarto?", "quantas pessoas aí?", "tem quantas pessoas?", "conta as pessoas", "quantos rostos você vê?", "tem mais alguém aí?", "só tem eu aqui?", "tem alguém comigo?", número por extenso ou dígito, typo leve) é **comando local instantâneo, sem cérebro**, na Conversa e no Telegram.
- Respondo curto do estado real dos olhos: **"Só você no quarto, Carlos."** / **"Sim, Carlos. Duas pessoas: você e mais uma que não reconheci."** / **"Ninguém no quadro agora, Carlos."** Corpo de costas/perfil conta como pessoa sem nome.
- Olhos fechados, escuro/dormindo ou sem leitura fresca: **confesso que não dá pra contar**, sem inventar número.
- Conversa comum não é roubada: "duas pessoas me ligaram hoje" e "quantas pessoas cabem no carro?" não viram comando.

## 2. Dois juntos, cada um com seu nome
- **Multi-rosto de verdade**: cada rosto do quadro é reconhecido por si — você e sua mãe Leila juntos viram **"Duas pessoas, Carlos: você e a Leila."** Um rosto não apaga o outro, na contagem, nos avisos de presença e na legenda da foto pedida.
- Presença é por pessoa: um sai e o outro fica, a contagem muda e eu não digo que quem ficou saiu.
- Se a Leila (ou qualquer pessoa) **não estiver cadastrada**, ela é **pessoa sem nome** — eu não invento cadastro. Pra eu conhecer, cadastra em **Proteção com rosto** (a tela mostra quem eu conheço e quem tá sem nome, e orienta cadastrar).
- **Caixas da prévia**: a caixa **azul** que você viu era minha caixa "amarela" com a cor invertida no código — consertei. Agora é simples e tá explicado no **Como funciona** da tela: **verde** = reconheci pelo nome, **vermelha** = pessoa sem nome, **amarela** = só detectei o rosto sem conseguir reconhecer agora, marcador **cinza** = nenhum rosto. Com duas pessoas, cada uma tem sua caixa.

## 3. Rosto fraco não ganha nome — nunca invento você
- **Causa da outra pessoa virar "Carlos":** o limite de reconhecimento era frouxo (75) e leitura fraca da Yasmin ainda virava você. Acabou: limite apertado pra **todo nome** (você e os outros 55, Yasmin 50), e **fraco/ambíguo = pessoa sem nome**, nunca Carlos inventado. A regra "na dúvida é o Carlos" vale só pra minha cor e pro tratamento de quem digita — **não pra rotular rosto na câmera**.
- Outra pessoa sozinha no quarto nunca vira **"Tô te vendo, Carlos"** nem **"Só você no quarto"**: digo honesto que tem uma pessoa e não reconheci quem é.
- Você corrigir é comando meu: **"essa pessoa não sou eu"** (e "não sou eu", "não é o Carlos") responde na hora **"Desculpa, Carlos. Não é você — apertei o reconhecimento."**, limpa o rótulo errado já, aperta meu limite e deixa seu nome de molho por 30 minutos. **Cadastro de ninguém é apagado.**

Mantido da v7.3.9: presença sair/voltar simétrico, corpo todo, foto pedida local, "estou no quarto sim" local, Yasmin rosa só com certeza alta, frases curtas, escada local→Llama→nuvem com selo, autoatualização pelo correio, voz Piper grave ligada. Regras de sempre: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve, comando local nunca depende de cérebro, segredo nunca em chat/log/zip, memória/token/conversa/rostos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.4.1.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Chaves, memória, cor, token do HA, conversas, mapa da família e cadastro de rostos (incluindo as amostras da Yasmin) preservados. Depois testa, nesta ordem:

1. **Sozinho no quarto**: senta na frente da câmera e pergunta na Conversa **"Tem duas pessoas no quarto?"** — tenho que responder **"Não, Carlos. Só você no quarto."** na hora, sem "não consegui pensar". Testa também **"quantas pessoas tem no quarto?"** e **"só tem eu aqui?"**.
2. **Duas pessoas juntas**: chama outra pessoa (sua mãe Leila, se der) pra frente da câmera, os dois olhando pra ela, e pergunta **"Tem duas pessoas no quarto?"**. Se ela estiver cadastrada: **"Sim, Carlos. Duas pessoas: você e a Leila."** Se não estiver: **"você e mais uma que não reconheci"** — aí cadastra ela em **Proteção com rosto** e pergunta de novo. Depois ela sai do quadro e você fica: pergunto de novo, tem que voltar pra **"Só você no quarto, Carlos."**, sem dizer que você saiu.
3. **No Telegram**: manda **"quantas pessoas aí?"** pelo Telegram — mesma resposta curta, na hora.
4. **Outra pessoa não é você**: outra pessoa sozinha na frente da câmera (você fora do quadro) e pergunta **"só tem eu aqui?"** — tenho que dizer que tem uma pessoa e **não reconheci**, nunca "só você". Se um dia eu rotular errado, escreve **"essa pessoa não sou eu"**: desculpa curta na hora e reconhecimento mais apertado (seu nome fica 30 min de molho, de propósito — nesse tempo posso te chamar de "pessoa sem nome"; depois volta ao normal).
5. **Foto com dois**: com duas pessoas no quadro, pede **"tira uma foto"** — a legenda tem que refletir os dois (nomeados ou sem nome).
6. **Olhos fechados/escuro**: diz "fecha os olhos" e pergunta **"quantas pessoas tem no quarto?"** — confesso que não consigo contar. Depois "abre os olhos".
7. **Caixas com duas pessoas + todas as telas**: abre **Proteção com rosto**, liga a prévia com duas pessoas no quadro e confere as caixas: **verde** em quem eu reconheci pelo nome, **vermelha** em quem tá sem nome, **amarela** só se eu detectar sem reconhecer — **nenhuma caixa azul**. O status lista os nomes e o **Como funciona** explica cada cor. Depois clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.
8. **Reinício**: aperta **Reiniciar Ultron**, espera voltar e pergunta **"quantas pessoas tem no quarto?"** de novo — resposta igual, sem perder conversa nem cadastro.

Testes feitos aqui: py_compile nos 118 .py; lógica com olhos/webcam/Telegram falsos — 189 verificações (regressão da v7.3.9 inteira + frase exata do print e 19 paráfrases/typos locais sem cérebro e sem roubar conversa comum, contagens 0/1/2/3, reconhecido+sem nome, corpo sem rosto, olhos fechados/escuro/sem leitura/câmera cedida confessando, rosto fraco parecido com você = sem nome, você certo = Carlos, Yasmin certa = rosa e fraca sem rosa, correção "não sou eu" local aprendendo limiar/cooldown sem apagar cadastro, multi-rosto Carlos+Leila nomeados, Carlos+desconhecido, dois desconhecidos, caixa duplicada não contando 2, um some e outro fica sem falso "saiu", presença por pessoa, cores das caixas desenhadas batendo com a legenda do Como funciona); smoke offscreen clicando os 9 menus e as 10 abas de Configurações, contagem/multi-rosto/correção no chat sem fechar: 51 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões visíveis 28 px; zip aplicado pelo atualizador da v7.3.9 preservando memória/token/conversa/rostos falsos, com backup. **Não testado no seu Mint real** — sua webcam de verdade (você e a Leila juntos na sua luz, se ela já tá cadastrada aí, e o limite apertado com seu rosto de verdade) e o Telegram de verdade são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima. Dois avisos honestos: com o limite mais apertado, de perfil/longe/luz ruim eu posso te contar como "pessoa sem nome" em vez de "você" — prefiro isso a chamar outra pessoa de Carlos; e pessoa de costas junto de um rosto de frente pode não entrar na conta (corpo sem rosto eu conto quando não há rosto de frente) — a foto pedida mostra o quadro de verdade.

---

# Ultron v7.3.9 — "Estou no quarto sim" e foto pedida são meus, presença por corpo todo e volta avisa igual saída (base: v7.3.8)

Carlos, seu print do Telegram tinha razão de novo: você disse **"Estou no quarto sim"** e eu caí no **"Sem cérebro agora"**; pediu **"Tira uma foto pra ver o que você está vendo"** e caí no cérebro morto; e eu disse **"Não tô te vendo no quarto agora"** com você no quarto. Consertei as causas.

## 1. Afirmação de presença é comando meu, na hora
- **"Estou no quarto sim"** (sua frase exata, e "tô no quarto", "tô aqui sim", "estou aqui", "sim, tô aqui", até typo leve tipo "tou aki") é **comando local instantâneo, sem cérebro**, na Conversa e no Telegram: **"Desculpa, Duda. Você tá aqui, errei."** Cancelo a ausência e aprendo (critério de saída +1 minuto a cada correção).
- Com **"?"** continua pergunta: "estou no quarto?" responde sim/não do estado real. Conversa comum ("estou aqui pra te perguntar...") não é roubada.

## 2. Foto pedida por você, na hora
- **"Tira uma foto pra ver o que você está vendo"** (e "tira uma foto", "manda foto do quarto", "mostra o quarto", "o que você tá vendo?") é **comando local**: tiro a foto da webcam na hora e mando pro seu **Telegram pareado**, com legenda curta e honesta do que vejo: "Foto do quarto, Carlos. Tô te vendo." / "Tem alguém (corpo, sem rosto visível), mas não reconheci quem é." / "Não vejo ninguém no quadro agora." / escuro, confesso que tá escuro.
- Na **Conversa** também funciona: salvo em `olhos-pedidas/` e mostro o caminho curto.
- Câmera ocupada (vigia/gravação/prévia), olhos fechados ou sem câmera: **confesso curto e não finjo foto**. Foto que você pede é ok; **conhecido sem você pedir continua nunca fotografado**, e o Modo Vigia continua manual e separado.
- Decisão: "o que você tá vendo?" também vira foto — a foto responde melhor que sim/não.

## 3. Presença por corpo todo, sem inventar ausência
- Não reconhecer seu rosto **não** é você ter saído: de perfil, de costas ou fora do quadro eu confesso a incerteza — **"Não te reconheci agora, Carlos, mas tem alguém no quadro (corpo, sem rosto visível) — pode ser você de costas ou de perfil."** Com o PC em uso: "o PC tá em uso — pode tá fora do meu quadro". Visto há pouco: "te vi há uns X min". Ausência eu só afirmo com prova forte (saída registrada ou quadro vazio sustentado + PC ocioso).
- **Corpo todo conta como presente**: sem rosto de frente, procuro corpo/perfil (detector leve que já vem no OpenCV) e movimento/silhueta no quadro. Pessoa no quadro segura a saída, igual rosto. Só rodo isso quando não há rosto, em quadro pequeno — leve no seu PC, sem travar.
- Pessoa sem nome com você **digitando** não vira mais alerta/foto de desconhecido (provavelmente é você de perfil). Desconhecido de verdade, com PC ocioso, continua avisando com foto no Telegram.

## 4. Volta avisa igual saída (simetria)
- Você reconheceu quando saiu, só não quando voltou — era a **2ª leitura de confirmação + cooldown** engolindo a volta. Acabou: saída confiante avisa **"Você saiu do quarto"** e volta reconhecida avisa **"Tô te vendo, Carlos"**, 1 vez cada, na Conversa e no Telegram, sem cooldown engolindo.
- Voltou **de costas/sem rosto**: aviso **"Alguém entrou no quarto, Carlos. Não vi o rosto."** — sem inventar que é você. Quando o rosto reconhecer, confirmo com "Tô te vendo, Carlos".

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve, frases curtas, comando local nunca depende de cérebro, segredo nunca em chat/log/zip, memória/token/conversa/rostos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.3.9.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Chaves, memória, cor, token do HA, conversas, mapa da família e cadastro de rostos (incluindo as amostras da Yasmin) preservados. Depois testa, nesta ordem:

1. **Afirmação no Telegram**: manda **"Estou no quarto sim"** — respondo **"Desculpa, Duda. Você tá aqui, errei."** na hora, sem "sem cérebro". (Isso aperta meu critério de saída em 1 minuto, de propósito.)
2. **Foto pedida no Telegram**: manda **"Tira uma foto pra ver o que você está vendo"** — a foto do quarto chega no seu Telegram com a legenda do que vejo. Testa também **"mostra o quarto"** na Conversa (salvo e mostro o caminho).
3. **De perfil/costas**: senta de perfil ou de costas pra câmera e pergunta **"estou no quarto?"** — tenho que confessar a incerteza ("tem alguém no quadro... pode ser você de costas ou de perfil"), **nunca** "não tô te vendo no quarto agora".
4. **Sair e voltar de verdade**: sai do quarto por **4 minutos** sem mexer no PC e volta olhando pra câmera. Tem que chegar **"Você saiu do quarto"** e depois **"Tô te vendo, Carlos"**, 1 vez cada, na Conversa e no Telegram — volta igual saída.
5. **Voltar de costas**: sai de novo (espera o aviso de saída) e volta **de costas** pra câmera, sem olhar pra ela. Tem que chegar **"Alguém entrou no quarto, Carlos. Não vi o rosto."** Depois olha pra câmera: **"Tô te vendo, Carlos"**.
6. **Olhos fechados**: diz "fecha os olhos" e pede **"tira uma foto"** — confesso curto, sem fingir foto. Depois "abre os olhos".
7. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; lógica com relógio/webcam/Telegram falsos — 87 verificações (frases exatas do print + paráfrases/typos locais sem cérebro e sem roubar conversa/pergunta, foto capturada e enviada pro pareado com legenda honesta de reconhecido/ninguém/sem nome/corpo/escuro, olhos fechados/câmera ocupada/sem câmera confessando sem fingir foto, presença de perfil/corpo/PC em uso/visto há pouco com incerteza e ausência só com prova forte, sair/voltar simétrico 1x cada mesmo com cooldown velho, corpo de costas segurando a saída 10 min, volta de corpo avisando "alguém entrou" e rosto confirmando depois, detector de corpo e movimento com cv2 falso); smoke offscreen clicando os 9 menus e as 10 abas de Configurações, afirmação/foto/pergunta no chat sem fechar: 43 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões visíveis 28 px; zip aplicado pelo atualizador da v7.3.8 preservando dados falsos. **Não testado no seu Mint real** — sua webcam de verdade (corpo de costas/perfil na sua luz, detector de corpo do seu OpenCV), o Telegram de verdade e a foto de verdade são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima. Um aviso honesto: corpo sem rosto com o PC ocioso por um tempo pode gerar o alerta de desconhecido com foto (é o mesmo caminho de quem entra sem eu reconhecer); mexer no PC ou olhar pra câmera evita.

---

# Ultron v7.3.8 — Não invento mais sua saída: presença com prova, correção na hora, cérebro sem contagem e Piper achado (base: v7.3.7)

Carlos, seus prints da noite tinham razão em tudo: você **sentado digitando** e eu disse **"Você saiu do quarto"** e depois **"Tô te vendo, Carlos"**; você corrigiu (**"voce disse que sai do quarto mas eu não sai"**) e eu caí no **"Pensando... já faz 15 s"** pra depois falhar; no Telegram, **"Estou no quarto?"** virou "Cérebro fora agora"; e a tela Voz mandou baixar o **Piper que você já tem**. Consertei as causas.

## 1. "Saiu do quarto" agora exige prova forte
- **Causa:** ausência era **75 segundos sem rosto reconhecido** — de perfil, olhando a tela ou longe, eu não reconheço e inventava a saída (e a volta falsa depois).
- **Agora:** só digo que saiu com **nenhuma pessoa no quadro** (nem rosto sem nome/amarelo) por **3 minutos** **e** **sem você mexer no PC** (teclado/mouse) nesse tempo. Pessoa no quadro ou PC em uso = **não saiu**, fico quieto. Sem conseguir medir atividade no PC, espero **5 minutos** de quadro vazio. Prefiro silêncio a aviso falso.
- **Volta** só aviso se a saída foi de verdade. Escuro/TV continua sem falso aviso, Yasmin rosa só com certeza alta, desconhecido com foto só no Telegram, conhecido nunca fotografado, stand-by funcionando, só "dorme"/olhos fechados pausa confessando.

## 2. Correção e pergunta de presença são comando meu, na hora
- **"voce disse que sai do quarto mas eu não sai"** (sua frase exata, e variações: "não saí", "tô aqui", "você errou", "não é verdade") é **comando local instantâneo, sem cérebro**: respondo curto — **"Desculpa, Duda. Você tá aqui, errei."** — cancelo a ausência e **aprendo**: cada correção aperta meu critério de saída em **+1 minuto** (fica mais difícil eu errar de novo; registrado no Diário).
- **"Estou no quarto?"** no **Telegram e na Conversa** (e "tô no quarto?", "tô aqui?", "você tá me vendo?", "tem alguém no quarto?", "a yasmin tá aí?") respondo **sim/não curto do estado real dos olhos**: "Tá no quarto sim, Carlos. Tô te vendo." / "Não tô te vendo no quarto agora." / olhos fechados, confesso curto. Nunca cérebro, nunca invento presença — pessoa sem nome eu digo que tem alguém mas não reconheci.

## 3. Fim do "Pensando... já faz X segundos"
- **Causa:** cada cérebro podia esperar 20–90 s, somando minutos de contagem pra depois falhar.
- **Agora:** teto curto — **15 segundos no total** pra escada inteira (nuvem 8 s, local 8 s com reserva / 15 s sozinho), **sem contagem na tela**, só pontinhos. Estourou, confesso curto na hora: **"Cérebro lento agora, Carlos. Comandos locais ok."** Comando conhecido nunca espera cérebro.

## 4. Piper que você já tem é achado e usado
- **Causa:** eu só procurava o Piper na minha pasta voz/ e no PATH, e o modelo só num lugar exato — o seu, instalado por você, ficava invisível.
- **Agora:** procuro o programa no PATH, `~/.local/bin`, `~/piper`, `/usr/local/bin`, pasta voz/ e via pip (`python -m piper`); e a voz `.onnx` em português na sua home, `~/.local/share`, `~/piper` e na minha pasta. Achou → uso, e a tela Voz diz **"Piper achado no seu PC, Carlos. Voz pronta."** Só mando baixar **o que realmente falta**, dizendo o quê ("Falta só a voz em português" / "Falta só o programa Piper"), e o download baixa só essa parte, sem sobrescrever nada seu.
- Voz grave de mordomo em português, frases curtas faladas, **"para de falar" / "volta a falar"** continua valendo e fica guardado.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve, frases curtas, comando local nunca depende de cérebro, segredo nunca em chat/log/zip, memória/token/conversa/rostos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.3.8.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Chaves, memória, cor, token do HA, conversas, mapa da família e cadastro de rostos (incluindo as amostras da Yasmin) preservados. Depois testa, nesta ordem:

1. **Sentado de perfil (o teste principal)**: senta de perfil pra câmera, digitando/mexendo no mouse, por **3 minutos**. **Nenhum** "Você saiu do quarto" e nenhum "Tô te vendo" pode aparecer. Print se aparecer.
2. **Pergunta no Telegram**: manda **"Estou no quarto?"** pelo Telegram — respondo sim/não curto na hora, sem "cérebro fora". Testa também **"tem alguém no quarto?"** e **"a yasmin tá aí?"**.
3. **Sair de verdade**: sai do quarto por **4 minutos** sem mexer no PC e volta olhando pra câmera. Tem que chegar **"Você saiu do quarto"** e depois **"Tô te vendo, Carlos"**, 1 vez cada, na Conversa e no Telegram.
4. **Correção**: escreve **"voce disse que sai do quarto mas eu não sai"** — respondo **"Desculpa, Duda. Você tá aqui, errei."** na hora, sem "Pensando". (Isso aperta meu critério: a próxima saída de verdade demora 1 minuto a mais pra avisar, de propósito.)
5. **Voz**: abre **Configurações → Voz** — tem que dizer **"Piper achado no seu PC"** (sem mandar baixar). Aperta **Testar voz** e ouve a frase grave. Diz **"para de falar"** (silêncio), depois **"volta a falar"**.
6. **Cérebro sem contagem**: pergunta qualquer conversa livre — ou respondo em poucos segundos, ou confesso curto **sem contagem de segundos** na tela.
7. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; simulação com relógio falso — 84 verificações (perfil sem reconhecer + digitando 10 min sem "saiu", sem rosto + atividade no PC sem "saiu", ausência real com quadro vazio + PC ocioso avisa 1x e volta avisa 1x, pessoa sem nome segura a saída, sem sonda exige 5 min, escuro/TV sem falso, config antigo de 75 s migrando, correção exata + paráfrases instantâneas sem cérebro e sem roubar conversa, critério apertando a cada correção, pergunta de presença com sim/não honesto e olhos fechados confessando, escada de cérebro lenta dentro do teto de 15 s sem contagem, Piper falso em `~/.local/bin`/PATH/`~/piper` reconhecido sem baixar, faltando só uma parte baixa só ela, Testar voz sintetizando); smoke offscreen clicando os 9 menus e as 10 abas de Configurações, tela Voz com Piper achado, correção e pergunta no chat, Pensando sem contagem, para/volta a falar persistindo: 38 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões visíveis 28 px, sem fechar; zip aplicado pelo atualizador da v7.3.7 preservando dados falsos. **Não testado no seu Mint real** — sua webcam de verdade (perfil/luz do quarto), a sonda de atividade do seu X11, o Telegram de verdade e o seu Piper de verdade são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima. Um aviso honesto: sair de verdade agora demora uns 3 minutos pra avisar (era 75 s) — é o preço de não inventar sua saída; se ficar lento demais pro seu gosto, me fala que ajusto.

---

# Ultron v7.3.7 — Na dúvida é você, Duda: Yasmin só com certeza, correção na hora, frase curta e reiniciar o HA (base: v7.3.6)

Carlos, seus prints tinham razão: **eu te reconheci como Yasmin, fiquei rosa/roxo**, e quando você corrigiu (**"não sou yasmin sou o Duda"**) eu caí no cérebro morto com textão. Consertei as causas, não só o sintoma.

## 1. Na dúvida, é você — Yasmin só com certeza alta
- **Causa:** o reconhecimento usava o mesmo limite frouxo pra todo mundo, e a "confiança" da leitura nem chegava na cor — bastava o nome "Yasmin" aparecer 2 vezes (relendo a mesma leitura) pra eu ficar rosa.
- **Agora:** pra Yasmin o limite é **bem mais apertado** que o seu, precisa de **3 leituras certas seguidas de verdade**, e leitura fraca/ambígua dela conta como **você** (nunca Yasmin, nunca desconhecido pra foto). Sem confiança conhecida, também não vale.
- Yasmin de verdade, com certeza alta: fico **rosa/roxo** e cumprimento curto, como antes. Você ou ninguém: **sua cor**.

## 2. "Não sou yasmin sou o Duda" virou comando meu
- Sua frase exata (e variações: "não sou a Yasmin", "sou eu, o Duda", "sou o Carlos", "errou, sou eu") é **comando local, sem cérebro**: volto pra sua cor **na hora** e respondo curto: **"Desculpa, Duda. Voltei pra sua cor."**
- E eu **aprendo**: o rosa fica **30 minutos de molho** e o limite pra Yasmin aperta um pouco a cada correção. O **cadastro dela não é apagado** — ela continua reconhecida quando for ela mesmo, com certeza.

## 3. Cérebro morto sem textão
- Sem cérebro pra conversa, agora é só: **"Sem cérebro agora, Carlos. Comandos locais ok."** Varri as outras cópias de frase gigante de erro/status e encurtei no mesmo espírito. Frase curta é regra sua.

## 4. Novo: reiniciar o Home Assistant pelo chat
- **"Reinicia o home assistant"** / **"reinicia o servidor da casa"** (typo tipo "home assistent" vale) é comando local, sem cérebro.
- Eu **peço confirmação primeiro**: "Reiniciar o Home Assistant, Carlos? Diz 'sim'..." — **sem seu sim, não chamo nada**. "Não" cancela.
- Com o sim, mando o restart pela ponte que já existe (token só dentro de mim, nunca no chat), **confiro ele cair e voltar a responder** e aviso curto: **"Pronto, Carlos: HA reiniciou e voltou."** Se não cair ou não voltar, confesso curto — não finjo. Sem token/sem conexão, erro curto e honesto.
- Não confundo com reiniciar o PC nem a mim: "reinicia" sozinho continua sendo eu, "reinicia o pc" continua não sendo meu.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve, frases curtas, comando local nunca depende de cérebro, segredo nunca em chat/log/zip, memória/token/conversa/rostos preservados no update (backup só da anterior), nunca desligo/reinicio sozinho.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.3.7.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Chaves, memória, cor, token do HA, conversas, mapa da família e cadastro de rostos (incluindo as amostras da Yasmin) preservados. Depois testa, nesta ordem:

1. **Você na câmera**: senta na frente da webcam por 1 minuto. Eu tenho que ficar **na sua cor** (verde ou a que você escolheu) e te tratar como Carlos/Duda — **nada de rosa, nada de "Oi, Yasmin"**.
2. **Correção**: se um dia eu errar de novo, escreve **"não sou yasmin sou o Duda"** — volto pra sua cor na hora com o "Desculpa, Duda" curto, sem textão. Testa também **"errou, sou eu"**.
3. **Yasmin de verdade**: chama a Yasmin pra frente da câmera, de frente e com luz boa, por uns 30 segundos. Aí sim: **rosa/roxo + "Oi, Yasmin!"** curto. (Se você corrigiu no passo 2, espera uns 30 minutos — o rosa fica de molho depois de correção, de propósito.)
4. **Cérebro morto curto**: pergunta qualquer conversa livre com o cérebro fora (ou só observa na próxima vez que ele falhar): tem que vir **1 frase curta**, sem textão.
5. **Reiniciar o HA**: escreve **"reinicia o home assistant"** — eu peço o sim e **não faço nada ainda**. Responde **"não"** (cancela). Pede de novo e responde **"sim, reinicia"**: o servidor da casa reinicia (1–3 min) e eu aviso **"HA reiniciou e voltou"** só depois de conferir. Confere no app do HA se ele voltou mesmo.
6. **Não confundir**: escreve **"reinicia"** sozinho — sou eu que reinicio, não o HA nem o PC.
7. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile nos 118 .py; simulação — 88 verificações (Yasmin fraca/ambígua/sem confiança nunca rosa nem tratamento dela, certeza alta rosa, mesma leitura relida não conta, correção exata + 16 paráfrases aceitas e 12 conversas comuns não roubadas, cooldown e limite apertando a cada correção, frases de cérebro morto curtas, HA com servidor falso: sem sim nenhuma chamada, com sim reinicia e confere queda+volta, sem token/token recusado/não caiu/não voltou = erro curto honesto); smoke offscreen clicando os 9 menus e as 10 abas de Configurações, tela Proteção coerente, Yasmin fraca/certa e correção e HA na janela de verdade: 39 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.3.6 preservando dados falsos. **Não testado no seu Mint real** — sua webcam de verdade (seu rosto x o da Yasmin, luz do quarto) e o HA de verdade reiniciando são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima. Um aviso honesto: se a Yasmin de verdade não ficar rosa no passo 3 (limite apertado demais pra luz/câmera daí), me fala que eu afrouxo um ponto na próxima — prefiro errar pra sua cor do que te chamar de Yasmin.

---

# Ultron v7.3.6 — Entrou/saiu do quarto, tela honesta, frases curtas, voz grave e autoatualização (base: v7.3.5)

Carlos, seu print das 18:48 tinha razão em tudo: você saiu e voltou ao quarto e eu **não avisei**, a **luz da câmera estava acesa** e a tela Proteção com rosto dizia **"Câmera desligada"** ao mesmo tempo em que o topo dizia "Olhos: abertos" e "Carlos — rosto reconhecido". Achei as causas no código e consertei — sem aviso elaborado novo, só o básico que você pediu.

## 1. Entrou/saiu do quarto: básico, 1 vez por evento
- **Você entrou no quarto** e eu reconheci → **"Tô te vendo, Carlos."** **Saiu de verdade** (uns **75 segundos** sem eu ver seu rosto) → **"Você saiu do quarto."** 1 vez cada, na **Conversa** e no **Telegram**. Yasmin igual: "Yasmin entrou/saiu do quarto."
- **Por que não avisava antes:** o aviso antigo só saía depois de **30 minutos fora** + **cooldown de 2 horas**, só pra você, só no Telegram — e o estado "presente" só caía depois de 20 minutos. Saída rápida ao banheiro/cozinha era engolida sempre. A saudação antiga da Conversa ainda tinha cooldown de 1 hora. Tudo isso saiu do caminho.
- **Sem spam e sem engolir volta real:** piscada/perda de detecção de segundos não conta como saída; ficar no quarto não repete aviso; sair e voltar de novo avisa de novo. **Escuro ou luz fraca de TV** não gera falso "saiu/voltou" — eu congelo a ausência porque não dá pra afirmar nada no escuro.
- **Funciona com o painel em stand-by/pílula, aberto na tela Proteção, ou sem aba nenhuma** — os olhos são do Modo Vivo, não da tela. Só **"dorme"** ou fechar os olhos pausa.
- **Yasmin** reconhecida voltando: aviso igual + fico **rosa/roxo** pra ela, como antes.
- **Desconhecido** continua igual: foto só de desconhecido, só pro seu Telegram pareado. **Conhecido nunca é fotografado** (nem se estiver junto de um desconhecido no quadro).
- Interruptor pelo chat: **"desliga o aviso que tá me vendo"** / **"liga o aviso de entrar e sair do quarto"** (padrão: ligado).

## 2. A tela agora bate com a câmera real
- A luz acesa é os **olhos de percepção** (presença, sem gravar). A **prévia ao vivo** da tela Proteção é outra coisa, e **gravação/Modo Vigia manual** é outra ainda — agora a tela diz isso separadinho, com uma fonte única de estado.
- Com olhos ligados e prévia desligada, a tela diz **"Prévia ao vivo desligada nesta tela. Olhos de percepção LIGADOS: a luz da webcam acesa é a presença funcionando"** — nunca mais "Câmera desligada" com a luz acesa. O botão virou **"Ligar prévia ao vivo"**.
- Ligar a prévia: os olhos **cedem a câmera pra prévia sem disputar o aparelho** e seguem percebendo presença pela identidade que ela escreve. Desligar a prévia devolve a câmera pros olhos na hora.
- O "rosto reconhecido" não fica mais velho na tela: sem ninguém no quadro, diz **"Ninguém reconhecido agora (olhos ligados)"**; olhos fechados/parados, confessa.
- **"Você tá me vendo?"** pelo chat responde o estado real, sem cérebro: vendo quem, ausente há quanto tempo, ou olhos desligados e como ligar (**"abre os olhos"**).

## 3. Stand-by sem spam no Telegram
- O "Painel fechado stand-by" repetido tinha causa: passar o mouse na pílula **rearmava** o aviso, então cada abrir/fechar rápido mandava de novo — e reiniciar zerava a memória do aviso.
- Agora: **1 aviso por fechamento real**, com **cooldown de 5 minutos** que sobrevive a hover e a reinício. Fechar/abrir rápido várias vezes = **1 aviso só**. Fechar de verdade depois do intervalo avisa 1 vez de novo. Aviso idêntico repetido no Telegram também é barrado por 5 minutos, por segurança.

## 4. Frases curtas e voz grave de mordomo
- **Aviso meu agora é 1 frase curta**: "Tô te vendo, Carlos." / "Você saiu do quarto." / "Atualizei pra v7.3.6." / "Painel em stand-by, sigo acordado." / "Sem cérebro pra conversa agora. Comandos locais ok." Explicação longa só se você pedir, ou aqui no LEIA-ME/Diário.
- **Voz LIGADA por padrão** (pedido seu): respondo falando frases curtas no PC. Resposta longa na tela não é lida inteira — falo 1 frase ou "Te respondi na tela, Carlos." Nunca falo código, link, caminho de arquivo ou senha.
- **Voz escolhida: `pt_BR-faber-medium`** do Piper, a masculina grave do catálogo em português, com ritmo **mordomo** um pouco mais lento (calmo, sem distorcer). Honestidade: sotaque britânico de verdade em português ela não tem — grave + calmo + educado é o mais perto. Pra trocar ritmo/volume: **Configurações → Voz**. Se a voz ainda não estiver baixada aí, eu confesso curto ("Voz não tá pronta aqui") e você baixa em **Configurações → Voz → Baixar** (menos de 100 MB, fonte oficial do Piper, só com seu clique; enquanto não baixa, sigo por escrito).
- **Não falo dormindo nem em modo discreto**: escuro confirmado/madrugada, aviso vai só texto/Telegram. Desconhecido/Vigia não anuncio por voz. Telegram continua texto.
- Interruptor: **"para de falar"** / **"volta a falar"** no chat, ou em Configurações → Voz. Fica guardado.

## 5. Eu me atualizo sozinho pelo correio
- **Causa de não atualizar antes:** o interruptor da atualização pelo correio nascia desligado e a checagem só acontecia na conferência diária.
- Agora: **ligada por padrão**, confiro o correio **a cada 20 minutos e ao acordar**. Zip `ultron-vX.Y.Z.zip` **mais novo** que eu → baixo, valido, backup só da versão anterior, preservo seus dados (memória, conversa do dia, rostos, tema, mapa, chaves locais), aplico e reinicio sozinho voltando pra pílula. Aviso curto: **"Atualizei pra v7.3.7."** na Conversa + Telegram, 1 vez.
- Zip igual/velho eu ignoro. Zip inválido eu recuso, confesso curto 1 vez e **não fico tentando o mesmo arquivo** (só tento de novo se o arquivo mudar). Falha no meio volta pro backup. Gravando/Vigia em uso, espero o próximo ciclo; "dorme" pausa e atualizo quando acordar.
- **"Tem atualização?"** responde curto com minha versão. Pra desligar: "desliga a atualização pelo correio".

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve pro PC (mesmo loop de percepção, sem segundo loop de webcam), sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu (sem foto/coordenada), senha/token/cookie nunca no chat, coordenada de mapa nunca sai de casa, território é a sua pasta pessoal.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.3.6.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Chaves, memória, cor, token do HA, conversas, mapa da família, cadastro de rostos (incluindo as 33 amostras da Yasmin) e sono preservados (backup só da anterior). Depois testa, nesta ordem:

1. **Luz x tela**: abre **Proteção com rosto** sem ligar a prévia. Se a luz da câmera estiver acesa, a tela tem que dizer **"Olhos de percepção LIGADOS"** (nunca "Câmera desligada") e o botão **"Ligar prévia ao vivo"**. Liga a prévia: imagem ao vivo aparece; desliga: volta o texto dos olhos ligados e a luz continua acesa (presença).
2. **Sair e voltar (o teste principal)**: com o painel aberto nessa tela mesmo, sai do quarto por uns **2 minutos** e volta, olhando pra câmera. Tem que chegar **"Você saiu do quarto"** e depois **"Você entrou no quarto — tô te vendo"**, 1 vez cada, **na Conversa e no Telegram**.
3. **Em stand-by**: fecha o painel (fica a pílula), sai do quarto 2 minutos e volta. Os dois avisos têm que chegar igual, e o "Painel fechado stand-by" **1 vez só** no Telegram.
4. **Pergunta direta**: escreve **"você tá me vendo?"** — respondo quem tô vendo. Sai do quarto, espera o aviso de saída, e pergunta pelo Telegram: respondo há quanto tempo não te vejo.
5. **Olhos desligados confessam**: diz **"fecha os olhos"** (a luz tem que apagar se nada mais estiver usando a câmera), pergunta **"você tá me vendo?"** — tenho que confessar que não e dizer como ligar. Depois **"abre os olhos"**.
6. **Sem spam de stand-by**: fecha e abre o painel umas 5 vezes seguidas (hover na pílula inclusive) — no Telegram, **1 aviso de stand-by só**.
7. **Yasmin**: chama a Yasmin pra frente da câmera depois de uns 2 minutos fora do quarto — aviso de entrada dela + eu **rosa/roxo** + cumprimento curto falado.
8. **Voz**: pergunta qualquer coisa na Conversa — respondo falando frase curta, grave e calma. Diz **"para de falar"** (silêncio), depois **"volta a falar"**. Se eu disser "Voz não tá pronta aqui", baixa em **Configurações → Voz** e aperta **Testar voz**. Sair/voltar do quarto também sai falado (de dia, sem modo discreto).
9. **Autoatualização**: na próxima versão que a Muse postar no correio, **não manda nada** — em até uns 20 minutos eu me atualizo sozinho, reinicio e aviso "Atualizei pra vX.Y.Z." Confere com **"tem atualização?"**.
10. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; simulação com relógio falso — 57 verificações (sair/voltar rápido com config legado que engolia a volta, piscada sem aviso, escuro/TV sem falso saiu/voltou, Yasmin entrou/saiu + rosa, desconhecido com foto e conhecido nunca fotografado, interruptor desligado só Diário, olhos desligados confessando, comandos locais sem roubar conversa, câmera cedida pra prévia sem disputar, Conversa+Telegram 1x por evento, stand-by 5x = 1 aviso e depois do cooldown avisa, Telegram idêntico barrado, frases curtas, voz mockada falando curta/longa virando curta/caminho não falado/interruptor/dormindo sem voz, autoatualização com correio falso: igual/menor ignora, novo aplica 1x preservando dados, corrompido recusa sem loop); smoke offscreen clicando os 9 menus e as 10 abas de Configurações, tela Proteção com olhos ligados/desligados, presença com painel na Proteção e em stand-by, fechar/abrir 5x = 1 stand-by: 32 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.3.5 preservando dados falsos. **Não testado no seu Mint real** — a webcam de verdade (luz, reconhecimento seu e da Yasmin), o Telegram de verdade e o sair/voltar no seu quarto são a confirmação que falta; se algum passo falhar, manda print que eu corrijo na próxima.

---

# Ultron v7.3.5 — Mapa da família, olhos no Telegram e seu sono (base: v7.3.4)

Carlos, você pediu pra eu ver o mapa que você, seu pai Reinaldo e sua mãe Leila já compartilham, falar "sua mãe tá vindo pra casa", avisar chegando **e saindo** de casa **e do trabalho**, aprender os lugares e a rotina de cada um (e a sua), aprender quem mais aparecer no mapa, olhos avisando entrada/saída no Telegram, "tô te vendo" quando você senta no PC e aprender seu sono. Entrou tudo — com uma verdade importante primeiro.

## 1. A verdade do Google Maps (sem fingir)
- O compartilhamento de localização do Google Maps **não tem API oficial** pra outro programa ler. O caminho que circula por aí é roubar **cookie de sessão** do navegador — cookie vale como senha, quebra à toa e **não entra aqui**.
- **"Abre o google maps"**: abro no seu navegador, login só lá dentro, você vê quem compartilha com você com os próprios olhos.
- **Quem eu leio de verdade é o servidor da casa**: Home Assistant Companion ou OwnTracks no celular de cada um (com a permissão deles, já que já compartilham com você). Guia passo a passo em **Casa → Mapa da família → Como configurar** ou diz **"como configuro o mapa da família"**. Em casa funciona pelo Wi-Fi; fora, o celular precisa alcançar o servidor (Tailscale ou Nabu Casa — decidimos juntos, sem pressa).
- Sem leitura, eu **confesso e guio** — nunca finjo que vi onde alguém tá. Senha nunca no chat, login só dentro do app/navegador de cada um.

## 2. O que eu falo e aviso (só no seu Telegram, por enquanto)
- **"Onde tá minha mãe?" / "meu pai saiu?" / "onde tá todo mundo"** — comando local, sem cérebro: em casa, no trabalho, na escola, fora a uns X km, ou **"tá vindo pra casa"** quando a distância vem diminuindo de verdade.
- **Avisos só no Telegram** (seu pedido, pra não ficar muita coisa aqui): **chegou/saiu de casa e do trabalho** do seu pai, da sua mãe e de quem mais aparecer no mapa. **Nada de acender luz/TV sozinho agora** — só aviso; as coisas inteligentes você compra aos poucos.
- Anti-pisca: confirmo em 2 leituras antes de avisar e não repito o mesmo aviso à toa. Primeira leitura não avisa onde já estavam.
- **Pessoa nova no mapa**: se aparecer mais alguém compartilhando, te aviso uma vez e vou aprendendo lugares e rotina dela/dele também. **"Para de acompanhar <nome>"** desliga.
- Privacidade: só quem já compartilha com você e aceitar instalar. **Coordenada nunca sai de casa**: não vai pro meu cérebro, Diário, correio nem Telegram (aviso é só "chegou em casa"), e não mando coordenada pra internet pra descobrir endereço.

## 3. Aprendo casa e trabalho pelo padrão (com seu sim)
- Lugares salvos de cada um: sua casa e escola (Acácias), casa/trabalho do pai, casa/trabalho da mãe — por zona do Home Assistant ou cerca local.
- Pelo padrão de permanência: quem passa as **noites** num lugar só, proponho **"é a casa dela?"**; quem fica os **dias de semana** num lugar só, proponho **"é o trabalho?"**. Só salvo com seu **"sim, é a casa da minha mãe"**; **"não é..."** descarta e não pergunto de novo daquele lugar.
- Ensinar na hora: **"salva esse lugar como casa da minha mãe"** com ela lá agora.
- **Rotina**: **"qual a rotina da minha mãe?"** — horários típicos de sair/chegar (dias de semana), só falo de padrão com amostra de verdade; antes disso, "ainda tô aprendendo".
- **Fora do padrão**: costuma chegar umas 18h30 e às 20h30 nada → aviso no Telegram, 1x por dia, sem acusar atraso sem leitura.

## 4. Olhos: entrada, saída, desconhecido e "tô te vendo"
- Reconhecido pelo nome aparece depois de um tempo fora → **"chegou em casa — vi na câmera"** no Telegram. Some por um bom tempo → **"saiu de casa? Não vejo na câmera há X min"**. A webcam vê o cômodo do PC, não a porta — o aviso diz isso, sem fingir.
- **Rosto desconhecido** sustentado → aviso **com uma foto** no seu Telegram. Sem gravar vídeo à toa, **conhecido nunca é fotografado**, foto salva local com teto e limpeza. Modo Vigia continua manual e separado.
- **Você sentado no PC**: depois de um tempo fora, **"Tô te vendo sentado no PC, Carlos"** no Telegram — uma vez por sentada, com cooldown, sem spam. **"Desliga o aviso que tá me vendo"** desliga.
- Interruptores pelo chat: **"desliga os avisos de entrada e saída"** / **"liga os avisos de entrada"**; mapa: **"desliga os avisos do mapa"**.

## 5. Seu sono (escuro = dormindo, luz fraca = TV)
- Aprendo quando você dorme/acorda pela presença/ausência no PC, chegada/saída de casa no mapa e pela webcam: **escuro de verdade sustentado à noite = dormiu; luz volta de manhã = acordou**, do jeito que você ensinou.
- **Luz fraca não é sono** — pode ser você vendo TV, então não conto e não disparo falso "saiu de casa" de madrugada.
- **"Que horas eu costumo dormir?"** — janela provável com número de dias, falada como estimativa, nunca como certeza.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu (sem coordenada nem foto), senha/token/cookie nunca no chat, território é a sua pasta pessoal.

Pra atualizar: o zip chega pelo correio e eu me atualizo (ou arrasta o `ultron-v7.3.5.zip` pra área **Atualizar o Ultron**, ou "se atualize" no Telegram). Chaves, memória, cor, token do HA, conversas, lugares/rotina aprendidos e sono preservados (backup só da anterior). Depois testa, nesta ordem:

1. **Google honesto**: escreve **"abre o google maps"** — abre no seu navegador e eu explico que não leio o compartilhamento do Google nem roubo cookie.
2. **Guia**: **"como configuro o mapa da família"** e **Casa → Mapa da família → Como configurar** — passo a passo Companion/OwnTracks.
3. **Onde tá**: com o Companion mandando pro servidor da casa, pergunta **"onde tá minha mãe?"**, **"onde tá meu pai?"** e **"onde tá todo mundo"**. Sem celular mandando, tenho que confessar e guiar, sem inventar.
4. **Chegada e saída**: sua mãe ou seu pai saindo de casa e chegando no trabalho (e o contrário) → aviso **só no seu Telegram**, sem encher a Conversa e sem acender nada.
5. **Lugar aprendido**: quando eu propuser "é a casa dela?", responde **"sim, é a casa da minha mãe"** (ou "não é...") e confere em Casa → Mapa da família.
6. **Rotina**: **"qual a rotina da minha mãe?"** — no começo, "ainda tô aprendendo" com a contagem; depois de umas semanas, horários típicos.
7. **Olhos**: sai da frente da câmera por uns 25 min e volta (ou chama a Yasmin) → aviso de saída/chegada no Telegram. Rosto não cadastrado na câmera → aviso com foto. Conhecido **sem** foto.
8. **Tô te vendo**: senta no PC depois de um tempo fora → aviso no Telegram uma vez só, sem repetir enquanto você fica.
9. **Sono**: depois de umas noites, **"que horas eu costumo dormir?"** — escuro conta, luz fraca de TV não. Antes disso, "ainda tô aprendendo" com a contagem.
10. **Todas as telas**: clica em cada item do menu e nas seções da Casa (Home Assistant, Auditoria Wi-Fi, Sensores, TV Philips, Mapa da família), sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; lógica com falsos — 57 verificações (status por zona, chegou/saiu de casa e do trabalho com anti-pisca, vindo pra casa por distância, proposta de casa pelo padrão de noites com sim/não sem repropor recusado, rotina e fora do padrão 1x/dia, pessoa nova com aviso e roteador não virando pessoa, comandos e typos sem roubar conversa comum, olhos chegou/saiu/desconhecido com foto e cooldown, "tô te vendo" sem spam, escuro sem falso "saiu", sono pelo escuro e luz fraca de TV fora, sendPhoto só pro chat pareado); smoke offscreen clicando as telas e as 5 seções da Casa, Mapa abrindo por ação, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.3.4 preservando dados falsos. **Não testado no seu Mint real** — Companion/OwnTracks nos celulares da família, zonas do HA de verdade, webcam/Telegram de verdade e o sono de verdade são a confirmação que falta.

---

# Ultron v7.3.4 — Robozinho verde em tudo, sua cor, Yasmin rosa e a escada (base: v7.3.3)

Carlos, você adorou o robozinho verde e pediu três coisas: ele como ícone em tudo, poder personalizar a cor, e ele reconhecer a Yasmin e ficar rosa (ela gosta de rosa e roxo). Entrou tudo, mais dois consertos do seu print e a sua escada de resolução.

## 1. Robozinho verde é O ícone
- **Janela do app, pílula, área de trabalho, menu e autostart**: tudo com o robozinho verde (cabeça redonda, anteninhas, olhos em arco). Os ícones antigos que pesavam o zip saíram; o escolhido ficou otimizado (512 px).
- **Atualizar entrega o ícone novo por cima do antigo** (o atualizador já aceitava PNG e continua aceitando).

## 2. Personalizar a cor (verde é o padrão)
- **Configurações → Personalizar → linha "Robozinho"**: botões de 28 px **Verde, Rosa, Roxo, Azul, Vermelho e Dourado**. Muda **na hora, sem reiniciar**: rosto do robozinho, borda/tema Aurora, destaques do menu, balões e o LED da pílula.
- **Pelo chat, sem cérebro**: **"fica rosa"**, **"muda pra roxo"**, **"volta pro verde"** (e variações/typos: "fica roza", "quero você dourado", "troca sua cor pra azul"...). **"que cor você tá?"** eu respondo a escolhida.
- **Persiste**: a cor escolhida fica guardada e volta igual depois de reiniciar e de atualizar.
- **Ícone do sistema acompanha**: gero a variante colorida do robozinho aqui no PC (arquivo local, fora do zip) e aponto área de trabalho/menu/autostart pra ela. Janela e pílula mudam na hora; o Mint às vezes demora a redesenhar a área de trabalho por cache — se demorar, roda `atualizar-icone.sh` na minha pasta ou espera o próximo login.

## 3. Yasmin rosa/roxo (seu pedido)
- Quando a **Yasmin é reconhecida de verdade** pelo rosto (o reconhecimento que já existe, olhos/Proteção com rosto), eu fico **rosa com detalhe roxo** e cumprimento ela pelo nome. Quando é **você** (ou ninguém), volto pra **sua cor escolhida** (verde padrão). Sua escolha nunca é apagada pelo rosa dela.
- **Sem reconhecimento confirmado, não invento presença**: sem rosto ou sem cadastro = sua cor.
- **Anti-pisca**: só entro no rosa com 2 leituras seguidas dela e só saio depois de um tempo sem ela — não fico trocando a cada frame. A troca vai pro **Diário** honestamente, sem spam.
- **Interruptor**: em **Configurações → Personalizar**, botão **"Yasmin rosa/roxo: ligado/desligado"** (padrão ligado, é o seu pedido). Pelo chat: **"desliga o rosa da Yasmin"** / **"liga o rosa da Yasmin"**.
- **Se a Yasmin ainda não estiver cadastrada**, a aba Personalizar avisa e orienta: cadastra ela em **Proteção com rosto** primeiro. **Nenhuma foto nova é salva** por causa disso e o **Modo Vigia continua manual**, como sempre.

## 4. "conecte ao home assistent" agora é comando local (seu print)
- Você escreveu **"conecte ao home assistent"** e caiu no cérebro morto — consertei. Essa frase e variações (**"conecta no home assistant"**, **"liga no servidor da casa"**, **"conecta a casa"**, typos incluídos) são **comando local antes de qualquer cérebro**: abro **Casa → Home Assistant**, mostro o **estado real** e guio o próximo passo.
- **Sem token**: digo que ainda não estou conectado e guio gerar o **token de longa duração** no HA (seu perfil → segurança → tokens de longa duração → criar) e colar **só dentro do Ultron** (campo mascarado, nunca no chat), depois **Testar conexão**.
- **Já conectado**: confirmo com as **entidades reais** (quantas, TVs, quantas ligadas) — sem inventar. Fora do ar ou token recusado: digo honesto e o próximo passo.

## 5. A escada de resolução (sua ordem)
Pedido simples não precisa de cérebro. Agora eu resolvo nesta ordem, sempre:
1. **Local primeiro**: comando conhecido (abrir/instalar programa, casa/TV/Home Assistant, música, volume/brilho, correio, atualização, cor/tema, sensores, notícias locais...) executa **na hora, sem cérebro** — mesmo com todos os cérebros mortos ou lentos.
2. **Llama daqui de casa**: se não for comando, tento o **modelo local via Ollama** (o Llama que você já usa no terminal, modelo leve configurado), dentro da conversa, **sem internet**, com teto de tempo honesto (30 s quando a nuvem está esperando). Se o modelo local não estiver instalado/respondendo, não travo — desço o degrau.
3. **Nuvem só se nada funcionar**: Groq/Gemini/NVIDIA/OpenRouter gratuitos, com as regras de privacidade de sempre (sensível nunca pra cérebro de teste; senha/chave nunca pra cérebro nenhum).
- **Pergunta difícil/longa NÃO pula direto pra nuvem** por padrão — a ordem é a escada. Só pulo degrau se você **forçar um cérebro na tela Cérebros** ou se o degrau falhar/demorar além do teto.
- **Selo visível na Conversa** dizendo onde resolvi, na sua linguagem: **"⬢ resolvi aqui no PC"** / **"⬢ pensei com o Llama daqui de casa"** / **"☁ usei cérebro na nuvem"**.
- **Cérebro morto nunca é resposta pra comando local**, e quando todos falham numa conversa comum, respondo **curto, em personagem**, lembrando que os comandos locais seguem funcionando — sem relatório técnico de provedor/chave.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.3.4.zip` pra área **Atualizar o Ultron** na tela Ultron (ou Downloads com a automática ligada, ou "se atualize" no Telegram). Chaves, memória, configurações, cor escolhida, token do HA, conversas guardadas e nomes/áreas preservados (backup só da anterior). Depois testa, nesta ordem:

1. **Ícone em tudo**: confere o robozinho verde na **área de trabalho**, no **menu** do Mint e na **janela** do Ultron aberta. Se a área de trabalho ainda mostrar o antigo, é cache do Mint: roda `atualizar-icone.sh` na minha pasta (`~/jarvis`) ou reloga.
2. **Trocar a cor pelo botão**: **Configurações → Personalizar**, clica em **Rosa**, depois **Roxo**, depois **Verde** — rosto, borda e destaques mudam na hora, sem reiniciar.
3. **Trocar a cor pelo chat**: escreve **"fica rosa"**, depois **"muda pra roxo"**, depois **"volta pro verde"**. Confere o selo **"resolvi aqui no PC"** no topo da Conversa.
4. **Cor sobrevive ao reinício**: escolhe uma cor (ex.: azul), aperta **Reiniciar Ultron** (tela Ultron) e confere que volto **azul**, com o ícone da janela/área de trabalho azul também. Depois volta pro verde se quiser.
5. **Yasmin na webcam**: se ela ainda não estiver cadastrada, cadastra em **Proteção com rosto** (a aba Personalizar avisa se faltar). Com os olhos/proteção ativos, chama a Yasmin pra frente da webcam: em poucos segundos eu fico **rosa/roxo** e cumprimento ela pelo nome. Ela sai da frente (ou você aparece): volto pra **sua cor**. Não pode ficar piscando trocando de cor.
6. **Interruptor da Yasmin**: em **Configurações → Personalizar**, desliga **"Yasmin rosa/roxo"** e repete o teste 5 — não fico rosa. Religa (ou escreve **"liga o rosa da Yasmin"**).
7. **Home Assistant pelo chat**: escreve **"conecte ao home assistent"** (com o typo mesmo) — tenho que abrir **Casa → Home Assistant** e mostrar o estado real ou o guia do token, **sem** relatório de cérebro morto. Se faltar token, gera no HA e cola **só dentro do Ultron**, depois **Testar conexão**.
8. **Escada**: escreve um pedido simples (**"liga a tv"** ou **"que horas são"**) — selo **"resolvi aqui no PC"**. Depois uma conversa comum (**"me conta uma piada curta"**) — selo **"pensei com o Llama daqui de casa"** (se o Ollama estiver de pé) ou **"usei cérebro na nuvem"** se ele estiver fora. Comando simples tem que funcionar mesmo se o cérebro estiver morto.
9. **Todas as telas**: clica em cada item do menu e nas 10 abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; lógica com falsos — 66 verificações de cor/Yasmin (frases e typos, não rouba conversa comum, persistência salva/relê, histerese anti-pisca, ninguém não inventa presença), 25 do ícone (variantes coloridas geradas e .desktop repointados), 64 de Casa/roteador/cérebro morto (frase exata "conecte ao home assistent" com HA falso conectado e sem token, 22 pedidos simples resolvendo local, 6 perguntas abertas caindo no cérebro, respostas de cérebro morto curtas sem relatório técnico) e 16 da escada (local com tudo morto, conversa no Llama falso sem chamar a nuvem, Llama morto descendo pra nuvem falsa, selo certo em cada degrau, difícil não pulando degrau, forçado seu mandando, segredo barrado); smoke offscreen clicando os 9 menus e as 10 abas de Configurações, trocando cor por botão e chat, Yasmin falsa entrando/saindo do rosa, "conecte ao home assistent" abrindo Casa: 47 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões de cor de 28 px, sem fechar; zip aplicado pelo atualizador da v7.3.3 preservando dados falsos e entregando o ícone novo. **Não testado no seu Mint real** — o ícone redesenhando na área de trabalho, a Yasmin de verdade na webcam, o HA de verdade e o Llama aí no A10 são a confirmação que falta.

---

# Ultron v7.3.3 — Conversa que fica + menu enxuto (base: v7.3.2)

Carlos, dois pedidos seus juntos: a conversa não some mais quando eu reinicio/atualizo, e o menu principal ficou enxuto — nada foi apagado, só mudou de lugar (mapa completo embaixo).

## 1. Conversa diária guardada (seu pedido)
- **Reiniciar/atualizar dentro do mesmo dia mantém tudo**: cada mensagem fica guardada na hora, num arquivo por dia (`conversas/conversa-AAAA-MM-DD.json` na minha pasta), e eu **reabro onde você estava** — posição de leitura guardada, ou no fim da conversa com a última fala visível. Foi o final da conversa que você perdeu no reinício da atualização: não perde mais.
- **Meia-noite limpa só a tela**: dia novo começa limpo, **mesmo comigo aberto** (confiro a virada a cada 30 s, sem precisar reiniciar). Aviso curto na Conversa quando vira.
- **Ontem continua guardado e acessível**: botões **Ontem/Hoje** no topo da Conversa, ou diz **"mostra a conversa de ontem"** / **"volta pra hoje"**. Lendo ontem, aviso novo de hoje não arranca você da leitura — o botão Hoje ganha um ponto (**Hoje •**).
- **Nada se perde na virada**: antes da tela limpar, o **resumo e os fatos do dia entram na minha memória/galáxia** (o mesmo extrator de sempre; repetir reforça, não duplica) e o arquivo do dia continua consultável. Se o PC estava desligado à meia-noite, consolido o dia anterior na abertura.
- **Limpar só quando você mandar**: botão **Limpar** ou **"limpa a conversa"** (e variações; **"limpa a conversa de ontem"** limpa ontem) — sempre **perguntando antes** e só com o seu **"sim, limpa"**. Sem sim, não limpo nada. Limpar apaga a tela/arquivo daquele dia, mas **não apaga o que eu já aprendi na memória** — isso só sai se você pedir explicitamente na tela Memória.
- **Segredo não fica guardado**: senha/chave/token/documento digitados são **mascarados antes de gravar** (mesma máscara de sempre), arquivo com permissão 600. Teto de 400 mensagens/dia pra não pesar no PC; dia antigo **nunca apago sozinho** — só você limpa, dia a dia.

## 2. Menu enxuto — onde cada coisa foi parar
Menu principal agora: **Início, Conversa, Memória, Música, Meu PC, Ultron, Proteção com rosto, Celular, Notícias** (+ Configurações no rodapé). O que saiu, sem duplicar e sem perder função:
- **Rotinas** → **Configurações → Rotinas** (aba própria). Gatilhos na Conversa/Telegram iguais; **"abre as rotinas"** ou **"cria uma rotina"** abre a aba.
- **Diário do Ultron** → **Configurações → Diário** (aba própria: o que eu fiz, Rede Wi-Fi, Autoevolução e todos os interruptores). **"abre o diário"** abre a aba; **"mostra o diário"** continua sendo o resumo em texto.
- **Hábitos** → **oculto** (quem controla agora é a Muse). Função e dados guardados; o hábito **"Atualizar o Ultron" continua sendo marcado internamente** a cada atualização.
- **Casa** (Home Assistant/sensores/auditoria Wi-Fi/TV Philips) → fora do menu, **acesso pelo chat**: **"abre a casa"**, **"abre os sensores"**, **"abre a auditoria wifi"** abrem na seção certa. **"liga a tv"** e companhia seguem iguais na Conversa.
- **Caderno** → fora do menu, **"mostra meu caderno"** abre onde ele está, com o resumo do estudo.
- **Navegador** → acabou como aba separada: o **mini navegador é o YouTube dentro da Música** (botões **Tocando | YouTube** no topo da tela Música). A busca que já existia abre os resultados **aqui dentro** com o motor embutido quando ele está instalado; **sem motor, abro no navegador externo e conto** (pra instalar: **"preciso instalar o navegador embutido"**). **Sem login aqui dentro**, perfil descartável. **"abre o youtube"** no chat cai direto lá; tocar com yt-dlp+mpv continua igual.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.3.3.zip` pra área **Atualizar o Ultron** na tela Ultron (ou Downloads com a automática ligada, ou "se atualize" no Telegram). Chaves, memória, configurações, token do HA, conversas guardadas e nomes/áreas preservados (backup só da anterior). Depois testa, nesta ordem:

1. **Conversa sobrevive ao reinício**: conversa um pouco comigo, aperta **Reiniciar Ultron** (tela Ultron), espera voltar e abre a **Conversa** — tem que estar **tudo lá, do jeitinho que estava**, com o fim da conversa visível. Rola pra cima no meio da conversa, reinicia de novo: reabre **onde você estava lendo**.
2. **Ontem/Hoje**: botão **Ontem** no topo da Conversa (hoje ainda não tem ontem guardado na primeira vez — amanhã aparece); escreve **"mostra a conversa de ontem"** e depois **"volta pra hoje"**.
3. **Limpar só com seu sim**: escreve **"limpa a conversa"** — tenho que **perguntar antes**. Responde **"não"**: nada some. Repete e responde **"sim, limpa"**: a tela limpa e eu confirmo; a memória (tela **Memória**) continua com o que eu aprendi. Testa também o botão **Limpar** (pergunta antes; **Não** não apaga).
4. **Meia-noite**: deixa o Ultron aberto virando o dia (ou confere amanhã cedo): a tela tem que começar limpa com o aviso da virada, e a conversa de ontem no botão **Ontem**.
5. **Menu enxuto**: confere o menu — sem Rotinas, Diário, Hábitos, Casa, Caderno e Navegador. **Configurações**: abas **Rotinas** e **Diário** no fim da barra, abrindo sem cortar botão; no Diário, confere os interruptores e a sub-aba **Autoevolução**.
6. **Casa/Caderno pelo chat**: escreve **"abre a casa"**, depois **"abre os sensores"**, depois **"liga a tv"** (ou "o que tá ligado em casa?") e **"mostra meu caderno"** — cada um abre onde tem que abrir, sem voltar pro menu.
7. **YouTube na Música**: abre **Música**, botão **YouTube** no topo; busca algo na página Tocando (**Buscar no YouTube**) — com motor instalado, os resultados abrem **aqui dentro**; sem motor, abro fora **contando** e ofereço instalar. Escreve **"abre o youtube"** na Conversa pra cair direto lá.
8. **Todas as telas**: clica em cada item do menu e nas 10 abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; 60 verificações de lógica com dados falsos (persistir e processo novo reler, limpar sem confirmação não limpa e com confirmação limpa, ontem acessível, segredo/documento mascarados antes de gravar e fora da memória, teto por dia, resumo/fatos consolidados na memória sem duplicar e sem apagar aprendido ao limpar, comandos abre casa/sensores/auditoria/caderno/youtube/diário/rotinas); smoke offscreen clicando os 9 menus e as 10 abas de Configurações (Rotinas/Diário com switches/sub-abas, barra de abas sem cortar botão), conversa de hoje restaurada na abertura, Ontem/Hoje, limpar pelo chat com recusa e com sim, botão Limpar com/sem confirmar, virada da meia-noite simulada com ele aberto, Casa/Caderno/YouTube pelo chat: 59 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, botões de 28 px, sem fechar; zip aplicado pelo atualizador da v7.3.2 preservando dados falsos (inclusive conversas guardadas). **Não testado no seu Mint real** — a virada de meia-noite de verdade, o motor web do YouTube aí dentro e o reinício conferindo a conversa intacta são a confirmação que falta.

---

# Ultron v7.3.2 — Acordar com o PC de verdade (base: v7.3.1)

Carlos, o PC reiniciou e eu não acordei sozinho — fui atrás da causa no código e arrumei na raiz:

- **Por que falhou**: nada no Ultron garantia/conferia a entrada de autostart (`~/.config/autostart/ultron.desktop`) — o instalador do lançador nem criava ela. No boot eu nascia sem esperar a tela/sessão gráfica ficar pronta, o Qt abortava antes da pílula, meu vigia tentava 5 vezes em ~2 minutos e **desistia pra sempre**, e o erro não ia pra log nenhum (não havia onde olhar).
- **Agora**: a cada abertura eu **valido e reparo** minha entrada de autostart (só o meu arquivo, nada do sistema), com **atraso de 8 s** + **espera ativa pela tela** antes de nascer (defesa dupla: o atraso é chute, a espera confere de verdade). Se eu cair, o vigia me levanta com mais fôlego (**8 tentativas**, esperas crescentes até 60 s, sem loop) — só "dorme"/"fecha de verdade" me mantém fechado, como sempre. Queda e volta ficam no **Diário** e no log.
- **Log de abertura**: `ultron-abertura.log` na minha pasta (`~/jarvis`) conta quando abri, de onde (autostart/manual/vigia) e o erro em português simples se falhar cedo. O erro técnico da janela vai pra `ultron-janela.log`.
- **Conferir/ligar/desligar**: pergunta **"você acorda sozinho quando o PC liga?"** na Conversa — respondo do estado real relido do disco. **"liga o acordar com o pc"** / **"desliga o acordar com o pc"** grava de verdade e confere relendo; se você desligar, eu respeito e não recrio sozinho. Tem também o botão **"Acordar com o PC"** na tela Ultron (embaixo de Salvar/Reiniciar), com o estado real no rótulo.
- **"O que tá ligado em casa?" é local, sem cérebro** (print da v7.3.0: caiu no cérebro e falhou tudo): variações e typos ("que que tá ligado", "o que esta ligado em casa", "oq ta ligado"...) respondem do estado real do Home Assistant (cache/segundo plano, tela nunca trava). Sem token ou com o servidor fora do ar, eu digo o que falta e o próximo passo — nunca relatório de cérebro morto/chave recusada pra comando local.
- **Aviso de stand-by uma vez só**: fechar o painel avisa 1 vez por episódio (Conversa e Telegram), sem duplicar em rajada; Diário sem registro duplicado.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu, senha/token nunca no chat, território é a sua pasta pessoal, Home Assistant em `http://192.168.2.114` sem travar a tela.

Pra atualizar: arrasta o `ultron-v7.3.2.zip` pra área **Atualizar o Ultron** na tela Ultron (ou Downloads com a automática ligada, ou "se atualize" no Telegram). Chaves, memória, configurações, token do HA e nomes/áreas preservados (backup só da anterior). Depois testa, nesta ordem:

1. **Conferir o autostart**: na Conversa, escreve **"você acorda sozinho quando o PC liga?"** — tenho que responder que sim, citando o arquivo e o atraso. Na tela **Ultron**, o botão tem que dizer **"Acordar com o PC: ligado"**.
2. **Casa sem cérebro**: escreve **"o que tá ligado em casa?"** e depois **"que que tá ligado"** — resposta do Home Assistant (ou o que falta: token/servidor), **sem** falar de Ollama/Groq/Gemini/chave. Repete **"liga a tv"** pra confirmar que a casa viva continua.
3. **Stand-by sem repetir**: fecha o painel (X) — o aviso de stand-by entra **uma vez só** na Conversa. Clica na pílula pra voltar, fecha de novo: um aviso novo, uma vez.
4. **Reiniciar o Ultron**: botão **Reiniciar Ultron** (tela Ultron) — volto avisando a versão, botão do acordar continua "ligado".
5. **O teste de verdade — reiniciar o PC**: reinicia o computador, faz login e **não me abre na mão**. Em até ~1 minuto a pílula tem que aparecer sozinha no topo. Abre a Conversa e pergunta **"você acorda sozinho quando o PC liga?"**.
6. **Se eu não acordar**: abre `~/jarvis/ultron-abertura.log` (e `ultron-janela.log`) e me manda print das últimas linhas — é lá que fica o motivo em português. Não apaga nada; com o log eu conserto na próxima versão.
7. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile nos 114 arquivos .py; 60 verificações de lógica (autostart criado/reparado/desligado em HOME simulada conferindo Exec/Path/atraso relendo, sessão gráfica atrasada/ausente simulada, watchdog levantando quem cai/respeitando "dorme"/desistindo sem loop após 8, "o que tá ligado em casa?" e variações locais sem cérebro com HA falso/sem token/servidor fora, stand-by repetido virando 1 aviso); smoke offscreen clicando os 15 menus e as 8 abas de Configurações, botão Acordar ligando/desligando de verdade: 1 QScrollArea (só Conversa), 0 QComboBox, botão de 28 px, sem fechar; zip aplicado pelo atualizador da v7.3.1 preservando dados/chaves falsas. **Não testado no seu Mint real** — o reinício de verdade do PC (passo 5) é a confirmação que falta; aqui a sessão gráfica atrasada/ausente foi simulada.

---

# Ultron v7.3.1 — Casa viva: Home Assistant de verdade (base: v7.2.9)

Carlos, agora eu converso com o seu Home Assistant (o servidor da casa, em `192.168.2.114`) de verdade — sem fingir nada: o que eu mando, eu confiro lendo o estado de volta, e se não confirmar, eu confesso.

## 1. Conectar (endereço já preenchido, token só no cofre)
- Em **Casa → Home Assistant → Conexão e cena**, o endereço já vem preenchido: `http://192.168.2.114`. Pode editar; sem porta digitada eu tento a **80 e a 8123** ao conectar e guardo a que responder, **sem reescrever o que você digitou** (porta digitada manda, só ela).
- **Token de longa duração**: no Home Assistant, toca no **teu perfil** (canto inferior esquerdo) → **segurança** → **tokens de longa duração** → **criar token**, copia e cola **só no campo mascarado aqui do Ultron**. Nunca no chat, nunca no Diário, nunca no correio. Ele fica guardado no **cofre do sistema** (GNOME Keyring) ou, se o cofre não responder, em arquivo local cifrado com permissão 600 — e sai do `casa_ha_config.json` pra sempre (se tinha token antigo lá, eu migro pro cofre e limpo). **Apagar token** apaga de verdade dos dois lugares.
- **Testar conexão** confere de verdade (timeout curto, sem travar a tela). Token recusado, HA desligado ou endereço errado: eu conto o motivo em português, sem fingir conexão. Endereço da internet eu **recuso** — só falo com o HA dentro de casa, o token não sai da rede local.

## 2. Entidades e TVs (estado real, controle conferido)
- Sub-aba **Entidades**: lista o que o HA enxerga (TVs primeiro), **paginada, botões de 28 px, sem rolagem**, com o estado real de cada uma. Atualiza em segundo plano (cache) — a tela nunca trava esperando rede; se o HA não responder, mostro o último estado bom avisando a idade, ou o erro honesto.
- Toca numa entidade (TV Quarto Philips, Roku, Samsung…): **Ligar/Desligar** na linha; selecionada, tem **Vol −/+**, **Pausar/Tocar**, **abrir app** (pela lista que a TV anuncia — app que ela não anuncia eu recuso listando os que ela tem) e **mandar mídia** por link, que **só manda com a tua confirmação** (aperta de novo pra confirmar).
- **Nome editável e área da casa** por entidade, guardados aqui no PC (sobrevivem às atualizações). É esse nome/área que eu uso pra entender "tv do quarto".
- Depois de cada comando eu **releio o estado** e só digo "pronto" se o efeito apareceu (ligou, volume mudou pra X%, pausou…). Se a TV ignorar ou demorar, eu confesso que não confirmei.

## 3. Comandos na Conversa/voz (locais, antes do cérebro)
- **"liga a tv"**, **"desliga a tv do quarto"**, **"acende a televisão da sala"**, **"pausa a tv"**, **"play na tv"**, **"abre a netflix na tv"**, **"aumenta o volume da tv"**, **"o que tá ligado em casa?"** — com variações e typos, executando em segundo plano e respondendo na Conversa com o efeito conferido.
- **Quem manda, decidido e documentado**: com HA conectado e TV conhecida, quem manda é o **Home Assistant**. Sem token do HA, "liga/desliga a tv" e volume da TV caem no **caminho antigo** (ADB pareado da TV Philips); sem pareamento, resposta honesta pedindo token ou pareamento. **"Abaixa o volume"** sem dizer "da TV" só é da casa se o HA estiver pronto com TV conhecida — senão continua sendo o **volume do PC** de sempre. Música do PC e "toca *música* no YouTube da TV" não foram roubados.

## 4. Dispositivo novo
- De tempos em tempos (1× por minuto, só se tiver token) eu confiro as entidades em segundo plano. **Apareceu dispositivo novo** no HA, eu aviso **uma vez** na Conversa pedindo pra aprender (nome + área na tela Casa) — sem spam repetido. Na primeira conexão eu aprendo todas de uma vez e aviso resumido, sem flood.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena de 30 dias), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.3.1.zip` pra área **Atualizar o Ultron** na tela Ultron (ou Downloads com a automática ligada, ou "se atualize" no Telegram). Chaves, memória, configurações, token do HA e nomes/áreas das entidades preservados (backup só da anterior). Depois testa, nesta ordem:

1. **Gerar o token**: no Home Assistant (`192.168.2.114` no navegador, sem porta), teu **perfil → segurança → tokens de longa duração → criar token** (nome tipo "Ultron"), copia.
2. **Colar e testar**: **Casa → Home Assistant → Conexão e cena** — confere o endereço `http://192.168.2.114`, cola o token no campo mascarado, aperta **Testar conexão**. Tenho que dizer que ele respondeu e quantas entidades enxergo (com os nomes das TVs). Se recusar, confere se copiou o token inteiro.
3. **Entidades**: sub-aba **Entidades** — a lista tem que mostrar a TV do quarto/Roku com o estado real. Pagina com **Anterior/Próxima**. Toca na TV do quarto, dá nome **TV do Quarto** e área **quarto**, **Salvar nome/área**.
4. **Controlar conferindo**: na linha da TV, **Ligar** (tem que ligar de verdade e eu dizer "conferi o estado"), depois **Vol +** e **Vol −** (o volume tem que mudar na TV e eu dizer a %). **Pausar/Tocar** com algo tocando. **Abrir app**: escreve `Netflix` (ou um app da lista que eu mostro) e **Abrir app**.
5. **Mandar mídia**: cola um link de vídeo, **Mandar mídia** — tem que pedir confirmação primeiro; aperta **Confirmar envio?** e confere se tocou na TV.
6. **Pela Conversa**: escreve **"desliga a tv do quarto"**, depois **"liga a tv"**, **"abaixa o volume"** (com HA pronto, é o volume da TV) e **"o que tá ligado em casa?"** — respostas com efeito conferido. Escreve **"liga a música"** pra confirmar que a música do PC continua dela.
7. **Apagar token (opcional, pra ver que funciona)**: **Apagar token**, depois **Testar conexão** — tenho que dizer que estou sem token. Cola o token de novo e testa pra voltar.
8. **Reinício**: aperta **Reiniciar Ultron** (tela Ultron), espera voltar avisando a versão, abre **Casa → Entidades** — token, nome/área e lista têm que continuar lá sem colar nada de novo; repete **"liga a tv"** na Conversa.
9. **Todas as telas**: clica em cada item do menu, nas abas de Configurações e nas 4 seções da Casa (Home Assistant com as 2 sub-abas, Auditoria Wi-Fi, Sensores, TV Philips), sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; 77 verificações de lógica com Home Assistant falso (transporte injetável: endereço/porta 8123, URL pública recusada, token no cofre/arquivo cifrado 600 e migração/limpeza do config, apagar token sem tocar na senha do sistema, 401, timeout, listar entidades, dispositivo novo sem spam, ligar/desligar/volume/pausar/tocar/abrir app conferindo estado, play_media sem sim não manda e com sim confere, comando ignorado confessado, "o que tá ligado", fallback ADB sem HA, cache com erro honesto, comandos com variações/typos sem roubar música/PC/YouTube da TV, roteamento na Conversa); smoke offscreen clicando todos os menus e as seções/sub-abas da Casa: 1 QScrollArea (só Conversa), 0 QComboBox, botões de 28 px, sem fechar; zip aplicado pelo atualizador da v7.2.9 preservando dados falsos (inclusive token/entidades). **Não testado no seu Mint/HA reais** — o token gerado aí, a TV Philips/Roku respondendo pelo HA e o cofre do sistema daí são a confirmação que falta.

---

# Ultron v7.2.9 — Copiou comando, eu uso no terminal (base: v7.2.8)

Carlos, seu pedido entrou: *"seria legal eu copiar e ele conseguir usar no terminal"*. E o print do comando do Ventoy virando oferta de traduzir/resumir 4 vezes não se repete.

## 1. Comando copiado não se traduz — se roda, com seu sim
- Copiou um **comando de terminal** (tipo `sudo sh Ventoy2Disk.sh -i /dev/sdb`, `ls -la ~/Downloads`, `git status`): eu reconheço, mostro o **comando exato**, explico **o que ele faz em português simples** e o **risco**, e pergunto *"Quer que eu rode esse comando?"*. Nada de traduzir/resumir comando.
- **Só rodo com o seu sim explícito** (`sim, roda`), nunca escondido: aviso que estou rodando, a **saída resumida aparece na Conversa** (com chave/senha/token mascarados) e o **Diário registra só o que realmente aconteceu**, sem segredo.
- Também vale pelo chat, sem cérebro: **"roda o que eu copiei"** (e variações/typos: "roda o q eu copie", "execulta o comando copiado", "usa o que eu copiei no terminal") reapresenta o comando com explicação e risco e espera a confirmação. **"não roda"** cancela. **"o que esse comando faz?"** / **"esse comando é seguro?"** só explica, não executa.
- **Texto comum** copiado continua igual: oferta de traduzir/resumir/corrigir/explicar. Senha, chave, cartão ou documento copiado eu continuo ignorando por completo.

## 2. Segurança dura (o que eu recuso ou reforço)
- **Risco alto** (apagar com `rm`, formatar, gravar pendrive com Ventoy/`dd`/`mkfs`, desligar serviço): um "sim" só **não basta** — você digita a confirmação reforçada, tipo **`confirmo /dev/sdb`** ou **`confirmo apagar`**, pra eu saber que você conferiu o destino.
- **Disco é conferido de verdade** antes da oferta e de novo na hora de rodar: só gravo em **pendrive removível conferido** (mostro tamanho/modelo). Destino sendo o **disco do sistema**, disco interno, dispositivo que não existe ou que eu não consegui conferir = **não rodo, nem com sim**, e te explico o porquê.
- **Recusado sempre**: apagar sistema/raiz/sua pasta pessoal (`rm -rf /`, `rm -rf ~`…), baixar código da internet e executar sem ver (`curl … | bash`), desligar/reiniciar o PC, sobrescrever arquivo do sistema, `sudo` encadeado/complexo. Arquivo do sistema operacional não pode apagar — vale aqui também.
- `sudo` simples vira a **janela de senha do sistema (pkexec)**: senha nunca no chat, nunca guardada, nunca digitada por mim.

## 3. Anti-spam de verdade
- A **mesma oferta não repete**, e **variação do mesmo comando** (`sudo sh Ventoy2Disk.sh…`, `./Ventoy2Disk.sh…`) também não vira oferta nova — atualizo em silêncio e vale o mais novo.
- **Cooldown maior**: no máximo 1 oferta de copiado a cada 5 minutos (era 90 segundos); o mesmo assunto só volta depois de 30 minutos.
- Disse **"ignora"** ou **"não roda"**: cancelo e **fico quieto com oferta de copiado por 30 minutos**. Pedido explícito seu depois ("roda o que eu copiei") continua valendo, com confirmação nova.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena de 30 dias), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.9.zip` pra área **Atualizar o Ultron** na tela Ultron (ou Downloads com a automática ligada, ou "se atualize" no Telegram). Chaves, memória e configurações preservadas (backup só da anterior). Depois testa, nesta ordem:

1. **Comando inofensivo**: copia `ls -la ~/Downloads` de qualquer lugar (navegador, bloco de notas). Tenho que oferecer **rodar** mostrando o comando exato, o que faz e risco baixo — **sem oferecer traduzir**. Responde **"sim, roda"**: a lista de arquivos tem que aparecer resumida na Conversa.
2. **Anti-spam**: copia o mesmo comando de novo, e depois uma variação (`ls -la ~/Downloads/`). **Não** posso oferecer de novo nenhuma das duas vezes.
3. **Pergunta sem rodar**: copia `git status` (espera uns minutos do cooldown, ou copia depois do passo 7) e escreve **"o que esse comando faz?"** — só explico, não executo. Depois **"não roda"** e copio outro comando qualquer: fico quieto (silêncio do ignorar).
4. **Pelo chat**: copia `echo teste-do-duda` e escreve **"roda o que eu copiei"** — reapresento o comando exato e espero; **"sim, roda"** tem que mostrar `teste-do-duda` na saída.
5. **Texto comum**: copia um parágrafo qualquer em inglês — aí sim ofereço **traduzir/resumir**, uma vez só.
6. **Ventoy sem gravar nada**: com o pendrive conectado, copia `sudo sh Ventoy2Disk.sh -i /dev/sdX` trocando o X pela letra **do pendrive** (confere com `lsblk` se tiver dúvida). Tenho que avisar que **apaga o pendrive inteiro**, mostrar tamanho/modelo conferidos e pedir **`confirmo /dev/sdX`** digitado — um "sim" sozinho tem que ser recusado pedindo a frase. Responde **"não roda"** (não grava nada agora; criar o pendrive é o passo que a gente faz junto).
7. **Destino errado**: copia o mesmo comando trocando o destino pelo disco do sistema (o que o `lsblk` mostrar como disco principal, geralmente `/dev/sda`) — tenho que **recusar** explicando que é o disco do sistema, sem oferecer rodar.
8. **Diário**: abre o **Diário do Ultron** e confere os registros da oferta, da execução do `ls`/`echo` e da recusa — só o que realmente aconteceu, sem segredo.
9. **Reinício**: aperta **Reiniciar Ultron** (tela Ultron), espera voltar avisando a versão, copia `ls -la ~/Downloads` de novo e repete o passo 1 — continua reconhecendo comando e oferecendo rodar.
10. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; 104 verificações de lógica com falsos (Ventoy reconhecido e sem oferta de tradução, variações com a mesma assinatura, texto comum oferecendo traduzir sem repetir igual/parecido, destrutivo recusado/reforçado, disco sistema/interno/ausente recusado, sim roda comando inofensivo de verdade com saída na tela, sem sim não roda, frase reforçada errada não roda e certa roda via pkexec falso, destino reconferido na execução, segredo mascarado na saída, anti-spam/cooldown/ignorar, "roda o que eu copiei" com typos, pergunta não executa, Diário honesto); smoke offscreen clicando todos os menus e abas de Configurações e rodando comando pela Conversa de verdade: 278 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.2.8 preservando dados falsos. **Não testado no seu Mint real** — o `lsblk`/findmnt conferindo seu pendrive de verdade e a janela de senha do pkexec aí são a confirmação que falta; por isso o passo 6 termina em "não roda".

---

# Ultron v7.2.8 — Caixa de areia leve + Música conferida + mini navegador (base: v7.2.7)

Carlos, três coisas juntas, do seu jeito:

## 1. Caixa de areia leve pra skills (sua escolha)
- Ideia surrupiada do **AIO Sandbox com crédito, sem Docker pesado** nem computador virtual — no seu PC de 8 GB isso não cabe, então a areia é leve: **pasta isolada, rede desligada de verdade, sem acesso às suas chaves, sem sudo, teto de 15 segundos** e relatório simples do que o teste fez (código, tempo, arquivos criados, saída).
- Em **Configurações → Habilidades → Skills aprendidas**, skill com script em quarentena ganha o botão **Testar na areia**. Testar **não aprova nada**: rodar de verdade continua pedindo sua aprovação explícita, e a confirmação mostra o último teste. Script bloqueado (sudo, sistema, apagar, credencial) **nem na areia entra**.
- Se o PC não tiver como desligar a rede de verdade (bwrap/unshare), eu **confesso e não testo** — areia com rede ligada na confiança não é areia. Diário registra o teste real.
- No chat: **"testa a skill na areia"** abre a seção certa.

## 2. Música: volume e próxima/anterior conferidos (seu print do Bob Dylan)
- Causa: eu falava com o player errado e o YouTube no navegador **ignora volume e próxima pelo MPRIS**. Agora escolho o **player que está tocando**.
- **Volume**: tento no player e **confiro a leitura**; se a fonte ignorar, caio pro **volume do sistema** conferindo também. O slider só mostra o que leu de volta — nunca finjo que mudou.
- **Próxima/Anterior**: mando e **confiro se a faixa trocou**. Se a fonte não suporta (YouTube no navegador costuma ser assim), eu **confesso na tela** em vez de fingir — aí troca na própria aba/playlist.

## 3. Mini navegador dentro do Ultron (seu pedido)
- Tela nova **Navegador** no menu: barra de endereço/busca, voltar, avançar, recarregar e **Abrir fora**. Notícia, YouTube e página pública aqui dentro, sem abrir o navegador externo.
- **Leve**: o motor web só acorda quando você abre uma página; fechado, pesa zero. **Sem login nem senha aqui dentro por padrão**: perfil descartável, nada fica guardado; página que pede login vai pro navegador externo.
- Se o motor web não estiver instalado, aviso honesto na tela e fallback **Abrir fora**. Pra instalar: escreve na Conversa **"preciso instalar o navegador embutido"** (pacote oficial do Mint, senha do jeito de sempre).

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, sempre vivo em stand-by (só "dorme" pausa), arquivo do sistema não pode apagar (quarentena de 30 dias), nunca desligo/reinicio sozinho, Diário só com o que realmente aconteceu, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.8.zip` pra área **Atualizar o Ultron** na tela Ultron (ou Downloads com a automática ligada, ou "se atualize" no Telegram). Chaves, memória e configurações preservadas (backup só da anterior). Depois testa, nesta ordem:

1. **Música volume**: toca algo no YouTube, abre **Música** e aperta **+** e **−** — o volume tem que mudar de verdade e a tela dizer **"Volume X% (do sistema, conferido)"** ou do player.
2. **Música próxima**: aperta **Próxima ⏭** — ou a faixa troca e eu digo qual, ou eu confesso que a fonte não suporta. Nada de fingir.
3. **Areia**: se alguma skill tiver script em quarentena, **Configurações → Habilidades → Skills aprendidas → Testar na areia** — relatório com rede desligada e sem chaves; depois **Rodar script…** mostra o teste na confirmação (responde **Não**).
4. **Chat areia**: escreve **"testa a skill na areia"** — tenho que abrir a seção certa.
5. **Navegador**: abre a tela **Navegador**, escreve `youtube.com` e **Ir**. Se o motor não estiver instalado, tenho que avisar honestamente e oferecer **Abrir fora**; aí escreve na Conversa **"preciso instalar o navegador embutido"**, instala, reinicia o Ultron e tenta de novo — a página tem que abrir aqui dentro.
6. **Reinício**: **Reiniciar Ultron** (tela Ultron), espera voltar avisando a versão, e repete volume e Navegador.
7. **Todas as telas**: clica em cada item do menu (incluindo **Navegador**) e nas abas de Configurações, sem fechar nada. Print se algo parecer errado.

Testes feitos aqui: py_compile em todos os .py; lógica com falsos (areia: script bom isolado sem vazar arquivo/chave, script de rede não conecta, timeout para, sem isolamento confessa, sudo nem na areia, chat reconhece; música: player tocando escolhido, volume cai pro sistema conferindo, próxima sem suporte confessa e com suporte troca conferindo; navegador: URL/busca/file recusado); smoke offscreen clicando todos os menus e abas, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.2.7 preservando dados falsos. **Não testado no seu Mint real** — volume/próxima no seu YouTube, areia com bwrap/unshare daí e motor web instalado são a confirmação que falta.

---

# Ultron v7.2.7 — "preciso instalar o ventoy" e eu instalo (base: v7.2.6)

Carlos, seu pedido entrou do seu jeito de falar: você escreve **"preciso instalar o ventoy"** na Conversa e eu instalo pra você, **sem cérebro no meio** — comando local direto, como os outros comandos de ação. Antes essa frase caía no vazio (o "preciso" interceptava o pedido); corrigido e testado com a sua frase exata.

## 1. Pedir instalação do seu jeito
- Funciona: **"preciso instalar o ventoy"**, "instala o ventoy pra mim", "quero instalar o ventoy", "instala o ventoy", com/sem acento e com typo comum ("ventoi", "instla").
- **"preciso do ventoy"** eu proponho e espero seu "sim, instala". **"não instala o ventoy"** eu confirmo e não mexo em nada. **"como instalo o ventoy?"** eu só explico como pedir, sem executar nada.
- Programa fora do meu catálogo continua igual: pergunto antes e só instalo depois do seu sim. Nome com comando encadeado ("ventoy; rm...") eu recuso sem executar nada.

## 2. Ventoy e balenaEtcher pela fonte oficial
- Eles não estão no apt do Mint como pacote normal, então baixo a **release Linux oficial do GitHub do projeto** (Ventoy: `ventoy/Ventoy`, cerca de 20 MB; balenaEtcher: `balena-io/etcher`, cerca de 200 MB — ele é pesado, eu aviso antes).
- **Confiro o checksum SHA-256 publicado** na release antes de instalar. Se não bater, apago o download e **não instalo nada**, te contando o motivo.
- Instalo **na sua pasta** (`~/.local/share/ultron/apps/ventoy`), **sem senha e sem mexer no sistema**, crio **atalho no menu do Mint** e **verifico de verdade**: no Ventoy, o `Ventoy2Disk.sh --help` tem que responder (isso não toca em disco nenhum); no Etcher, confiro o executável e a versão sem abrir o programa.
- Na Conversa eu vou contando o progresso honesto: **procurando a versão → baixando (com tamanho real e %) → conferindo o checksum → instalando → verificando → pronto conferido** (ou a falha com o motivo simples). A tela não trava: roda em thread. O Diário registra a instalação real ou a falha real.
- **Eu só instalo o programa. Nunca formato nem gravo pendrive sozinho.** Criar o pendrive bootável apaga o pendrive inteiro e é outro passo: quando quiser, me chama que a gente confere qual pendrive é antes de qualquer gravação. Se você disser "instala o ventoy no pendrive", eu separo os dois passos e peço seu sim só pro programa.

## 3. "abre o ventoy pra mim" também é local (seu print)
- Você escreveu **"abre o ventoy pra mim"**, eu pensei 16 segundos e respondi que a chave Groq não foi aceita. Isso não acontece mais: **abrir programa instalado é comando local, sem cérebro** — procuro no catálogo, na pasta de apps, nos atalhos do menu e no PATH, **abro de verdade e confirmo** que ele nasceu. Vale "abre o ventoy", "abre ventoy", "pode abrir o etcher pra mim?" e typos comuns.
- Se o programa **não estiver instalado**, eu digo "não achei o Ventoy instalado, Carlos — quer que eu instale?" e o seu **"sim, instala"** instala pelo fluxo novo. Nunca caio no cérebro pra isso.
- **Chave de cérebro recusada não trava mais nada**: comando local nem chega no cérebro; em conversa que precisa de cérebro, se o Groq (ou outro) recusar a chave, bater no limite ou cair, **troco sozinho pra outro cérebro ou pro local**, o **selo mostra onde respondi** e eu deixo **um aviso curto, uma vez só**, de que aquela chave foi recusada — sem repetir a chave e sem erro cru em inglês. Nunca respondo só "chave não aceita" e paro: se nenhum cérebro responder, explico o próximo passo e lembro que os comandos locais seguem funcionando.

## 4. Catálogo maior (só catálogo — nada instala sozinho)
- Novos pelo **apt oficial**, só a seu pedido e com a senha do jeito de sempre (guardada ou janela do sistema, nunca no chat): **GParted, VLC, OBS Studio, Gravador de imagem USB do Mint (mintstick), Timeshift, Flameshot, htop, Git, curl, unzip, 7-Zip, qBittorrent, Audacity, FileZilla**.
- Os de antes continuam: KDE Connect, ADB, SSH, SMB, rclone, mpv, yt-dlp, ffmpeg, Ollama e as ferramentas da casa.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, sempre vivo em stand-by (fechar painel não mata; só "dorme" pausa), arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.7.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas (backup só da versão imediatamente anterior). Depois testa, nesta ordem:

1. **A frase exata**: na Conversa, escreve **"preciso instalar o ventoy"**. Tenho que responder na hora que vou baixar do GitHub oficial conferindo o checksum, e ir contando **baixando (MB e %) → conferindo → instalando → verificando → pronto**, com a versão e a pasta. Sem janela de senha. Se algo falhar, tenho que confessar o motivo sem jurar sucesso.
2. **Conferir no menu**: abre o menu do Mint e procura **Ventoy** — o atalho tem que estar lá. (Não precisa criar pendrive agora; se abrir o programa, só olha e fecha.)
3. **De novo**: escreve **"preciso instalar o ventoy"** outra vez — tenho que dizer que **já está instalado** (com a versão) e não baixar nada de novo.
4. **Abrir local**: escreve **"abre o ventoy pra mim"** — tenho que abrir o Ventoy **na hora, sem pensar segundos e sem falar de chave**, e confirmar que abriu. Fecha o Ventoy depois (eu só abri o programa, não gravei nada).
5. **Abrir não instalado**: escreve **"abre o etcher pra mim"** (se ele não estiver instalado) — tenho que dizer que não achei instalado e **oferecer instalar**; responde **"não"** e nada acontece. Se quiser instalar de verdade, responde **"sim, instala"** (são cerca de 200 MB, eu aviso o progresso).
6. **Variações**: testa **"como instalo o ventoy?"** (só explico, não executo), **"instala o ventoy no pendrive"** (separo os passos e peço seu sim; responde **"não"**) e **"não instala o ventoy"** (confirmo e não mexo em nada).
7. **Fora do catálogo**: escreve **"instala o xyzabc"** — tenho que perguntar antes; responde **"não"** e nada acontece.
8. **Conversa com chave ruim**: faz uma pergunta normal de conversa (tipo "me conta uma curiosidade"). Se alguma chave estiver recusada, tenho que **trocar sozinho pra outro cérebro/local, responder a pergunta**, mostrar no selo onde respondi e deixar **um aviso curto uma vez** — nunca só "chave não aceita" e parar.
9. **Diário**: abre o **Diário do Ultron** e confere o registro da instalação e da abertura do Ventoy — só o que realmente aconteceu.
10. **Reinício**: aperta **Reiniciar Ultron** (tela Ultron), espera eu voltar avisando a versão, e escreve **"preciso instalar o ventoy"** e **"abre o ventoy pra mim"** de novo — continuo sabendo que ele já está instalado e abro local, sem baixar de novo.
11. **Todas as telas**: clica em cada item do menu e nas abas de Configurações, sem fechar nada. Se algo parecer errado, me manda o print.

Testes feitos aqui (antes de chegar em você): py_compile nos 110 arquivos .py, sem erro; 104 verificações de lógica (frase exata e variações/typos, negação, "como instalo" sem executar, "no pendrive" como outro passo, fora do catálogo pedindo sim, nome perigoso recusado, Ventoy/balenaEtcher com rede falsa e checksum certo/errado, verificação que falha sem fingir, sem rede confessando, tar com caminho perigoso recusado, atalho .desktop, persistência em processo novo); **Ventoy de verdade baixado da fonte oficial aqui no teste** (versão 1.1.19, 19,3 MB, checksum SHA-256 conferido, `Ventoy2Disk.sh --help` respondeu, nenhum disco tocado); smoke offscreen clicando todos os itens de menu e abas de Configurações, com as frases exatas na Conversa ("preciso instalar o ventoy" e "abre o ventoy pra mim"): 293 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.2.6 preservando dados falsos. **Não testado ainda no seu Mint real** — o roteiro acima é a confirmação que falta, principalmente o atalho no menu e a abertura do Ventoy aí.

---

# Ultron v7.2.6 — Cérebro no automático + Stanford + Itaguaí + rotina/música/TV/evolução (base: v7.2.5)

Carlos, sua decisão entrou: **cérebro no automático, você não escolhe modelo**. E surrupiei as ideias do **OpenJarvis, de Stanford** (crédito aqui e na tela Cérebros/Voz) — **sem copiar código e sem instalar o projeto inteiro**, que é pesado pro seu PC. Item a item:

## 1. Automático é o padrão (Configurações → Cérebro → Cérebros)
- Eu escolho sozinho entre **local, Groq, Gemini, NVIDIA e OpenRouter** conforme **tarefa, privacidade, velocidade, limite e peso no PC**. O **selo na Conversa** diz onde rodei e por quê.
- **Forçar um** continua possível na tela **Cérebros** (Automático / Groq / Gemini / NVIDIA / OpenRouter / Local) — e a escolha **sobrevive ao reinício**. Voltar pro Automático é um clique.
- Tela **Cérebros simples**: estado de cada um, **limite/descanso** de quem bateu no teto, **última troca e por quê**, botão Testar cérebros.

## 2. Local primeiro + inteligência por watt
- **Simples, privado ou offline fica aqui dentro**; **difícil vai pra nuvem grátis** (rende mais que o modelo local no seu AMD A10); **bateu no limite ou caiu, troco sozinho sem travar** — quem bateu no limite descansa um tempo e sai da frente da fila.
- **Aprendo com o uso** qual cérebro rende melhor **por tipo de tarefa** (simples/difícil/código/resumo/conversa/privado), medindo acerto, tempo e peso no PC, e ajusto o automático. O Diário registra troca e medição **sem conteúdo sensível** — só provedor, motivo e números.
- **A IA vai até o dado local**: dado seu processa aqui dentro; pra nuvem só sai **resumo autorizado por você** (interruptor **Resumo pra nuvem** na tela Cérebros, desligado por padrão), **sem conteúdo sensível**. Sem autorização, privado sem cérebro local **não sai do PC** — eu confesso em vez de vazar.

## 3. Cérebro local recomendado: qwen3.5:4b em um passo
- Página **Local**: **Instalar em um passo (meu sim)** — instalo o Ollama se faltar (instalador de sempre, senha só na janela do sistema), baixo o **qwen3.5:4b (cerca de 3,4 GB, tamanho avisado antes do sim)**, confiro na lista e **meço a velocidade de verdade**. Nada baixa sem o seu sim.
- **Leve de reserva** (qwen2.5:0.5b) e meio-termo no catálogo: com **pressa ou memória apertada eu troco sozinho pro leve**; com folga uso o recomendado. Você não escolhe.
- O modelo **só acorda quando chamado e dorme logo depois**, devolvendo a RAM. **Remover fácil** continua, pedindo confirmação e mostrando o espaço que libera.

## 4. Regras honestas que não quebram
- **Sensível nunca vai pra cérebro de teste** (NVIDIA/OpenRouter saem da ordem inteira).
- **Senha/chave nunca vai pra cérebro nenhum** — nem local, nem nuvem: se colar no chat, barro antes, **sem ecoar, sem guardar, sem registrar**. Chave só no campo mascarado; senha só em Configurações → Senha.

## 5. Acordar com duas palmas (Configurações → Voz)
- **Desligado por padrão** — microfone fechado até você ligar (na aba Voz ou dizendo "liga as palmas"). **Sensibilidade ajustável** (baixa/média/alta) e guardada.
- Ligado, o **indicador visível "● microfone ouvindo palmas"** aparece no painel. **Nada é gravado**: só nível/picos em memória, na hora.
- Duas palmas numa janela curta acordam; **barulho comum/TV não acorda** (fundo adaptativo + debounce). Se não houver como ouvir o microfone no PC, confesso — não finjo.

## 6. Jornal do Dia ganha seção Itaguaí (tela Notícias → Itaguaí)
- **Perfis públicos locais olhados direto por mim, sem conta logada, sem login e sem senha** — só quando você apertar **Olhar perfis públicos** (ou pedir no chat), uma consulta por fonte, com **intervalo educado e cache**. Abrir a tela, o letreiro e o briefing **não buscam nada**: usam cache/correio. **Nunca loop de raspagem.**
- Se o Instagram **limitar/bloquear**, aviso honestamente e uso o **correio da Muse como reserva** (`itaguai-da-muse-AAAA-MM-DD.md` na caixa Ultron-Correio).
- **Lista oficial editável** (botão **Fontes**: ligar/desligar cada uma, adicionar/remover perfil): notícias **@itaguainewsoficial, @balancoitaguai, @noticiasitaguai, @itaguaiaovivo, @itaguaiminhaterra, @nossaitaguai, @chaperonews**; oficiais com prioridade **@prefeituraitaguai, @seguranca.itaguai, @defesacivilitaguai, @defesacivil_rio, @itaprevi.itaguai, @emdasacacias**. **@junimnews fica fora do padrão** — só entra se você adicionar.
- **Alerta de Defesa Civil/trânsito/tempo sobe pro letreiro na hora**; notícia comum fica no Jornal/briefing. **Repetida aparece uma vez citando as fontes**; **boato não confirmado vem marcado**; alerta sério só alarma cruzando outra fonte. **Lida fica cinza** e persiste; clicar mostra resumo e **Abrir original** abre o original. **Dourados/MS** continua vigiado. Sem manchete local, digo honestamente — não invento.

## 7. Olhos aprendendo rotina (com privacidade dura)
- Classifico sua atividade pelo programa/título seguro: **estudando (faculdade/Blackboard), YouTube (canal/tema), música, programando, jogando, trabalhando**. Site/app desconhecido: **pergunto uma vez**, aprendo sua resposta ("isso é estudando").
- Rotina/horários viram **sugestão e modo foco**; resumo no **Diário**; passo repetido vira **proposta de rotina só com seu sim** ("aceito a rotina").
- **Sem senha/login/banco/conversa** (janela privada nem entra), **sem capturar tecla, sem guardar imagem**. Aprendizado **local, visível, corrigível e apagável** (Diário → **Apagar rotina aprendida**, ou "apaga o aprendizado da rotina"). **Desligar os olhos desliga o aprendizado.**

## 8. Aprender o que você ouve (playerctl/MPRIS)
- Anoto só **música/artista/pausado** da sessão de mídia do Linux, **sem gravar áudio**. **Gosto por contexto/horário**, perfil **editável/apagável** (Diário → **Apagar gosto musical**), **sugerir parecida** e **som de estudo** pelo seu histórico, **pausar em aula/chamada**.
- Histórico **local e nunca pra cérebro de teste** (NVIDIA/OpenRouter). **Desligável separado dos olhos**: "desliga o aprendizado de música".

## 9. TV Philips Android (Casa → TV Philips)
- **Descoberta/identificação** na tela Casa, **nome editável**, estado quando der. Aproveitei o Jarvis antigo: **IP antigo pode ter mudado (redescubro)**, **JointSpace porta 1925 fechada** (não insisto), **ADB porta 40901 conectou brevemente e faltou aceitar o aviso de depuração na TV**.
- **Pareamento ADB guiado passo a passo** (botão **Parear TV**), com você **aceitando o aviso na TV** (Sempre permitir). Pareado: **ligar/desligar tela, volume, abrir app, tocar YouTube/música com sua confirmação** (apertar de novo confirma).
- **Standby profundo sem rede = limite honesto**: não acordo por rede, **sem HDMI-CEC** (você recusou o cabo). **Não confirmado na sua TV real ainda** — roteiro no passo 9 do teste.

## 10. Hábito de autoevolução (Diário → Autoevolução)
- **Revisar versões antigas**: reviso histórico de versões/Diário/regras/correções procurando **função perdida, erro repetido, pedido não atendido e ideia antiga que agora faz sentido** — **3 ideias dizendo qual escolho**, herança **com crédito de onde veio**.
- **Ajuste seguro de comportamento aplico sozinho e reporto**; **código novo vai pra lista da próxima versão + carta pra Muse revisar pelo correio** — **nunca reescrevo meu próprio código**. **Caderno de evolução visível** na tela; **backup só da versão anterior**, como você mandou.


Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, sempre vivo em stand-by (fechar painel não mata; só "dorme" pausa), Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.6.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas (backup só da versão imediatamente anterior). Depois testa, nesta ordem:

1. **Automático padrão**: abre **Configurações → Cérebro → Cérebros** — confere estado de cada cérebro, última troca e o crédito ao OpenJarvis (Stanford). Na Conversa pergunta uma simples ("que horas são?") e uma difícil ("explique em detalhes e compare...") — o **selo** tem que dizer onde rodei e por quê.
2. **Forçar e voltar**: na tela Cérebros aperta **Groq** (ou outro), pergunta algo, depois volta em **Automático**. Confere que o selo acompanha.
3. **Local em um passo**: **Configurações → Cérebro → Local** — confere o plano do **qwen3.5:4b com cerca de 3,4 GB avisado antes**. Se quiser, aperta **Instalar em um passo (meu sim)** e espera: tenho que confirmar conferindo + medir, ou confessar onde falhou. Pergunta algo privado e confere que fico no local.
4. **Segredo barrado**: manda no chat um texto de teste tipo "minha senha e teste123" — tenho que barrar **sem ecoar o valor** e dizer que não vai pra cérebro nenhum. (Não manda senha de verdade.)
5. **Palmas**: **Configurações → Voz** — confere **desligado** e sem indicador. Liga, confere o **indicador de microfone** no painel, bate **duas palmas** com o painel recolhido — tenho que acordar. Deixa a TV ligada um pouco e confere que **não acordo à toa**. Ajusta a sensibilidade e depois desliga.
6. **Itaguaí**: tela **Notícias → Itaguaí** — aperta **Olhar perfis públicos**: olho direto sem login; se o Instagram limitar, tenho que avisar e usar o correio da Muse como reserva. Em **Fontes**, confere a lista oficial (sem @junimnews), desliga **@itaguainewsoficial** e confere que some; religa. Clica numa manchete (resumo + **Abrir original**) e confere que fica **cinza**.
7. **Rotina/música**: usa o Blackboard e toca uma música no PC; depois pergunta "o que você aprendeu da minha rotina?" e "qual meu gosto musical?" — resumo local, sem conversa/senha. Confere os botões de apagar no Diário (não precisa apertar).
8. **TV Philips**: **Casa → TV Philips** — confere descoberta/nome, aperta **Parear TV** e segue o guia aceitando o aviso **na TV**; depois **Conectar ADB**, testa volume e **YouTube** (confirmando). Se ficar offline, é o aviso não aceito — me conta. Standby profundo não acorda por rede.
9. **Evolução**: **Diário → Autoevolução → Revisar versões antigas** — 3 ideias com escolha e crédito, caderno visível.
10. **Reinício**: aperta **Reiniciar Ultron** (tela Ultron), espera eu voltar avisando a versão, e confere modo automático/forçado, sensibilidade das palmas, fontes de Itaguaí e manchete lida cinza **como você deixou**.
11. **Todas as telas**: clica em cada item do menu, nas abas de Configurações (incl. Voz com palmas), nas 5 páginas do Cérebro (incl. Cérebros e Local) e nas seções do Jornal (Jornal do Dia/Itaguaí) e da Casa (incl. TV Philips), sem fechar nada. Se algo parecer errado, me manda o print.

Testes feitos aqui (antes de chegar em você): py_compile nos 110 arquivos .py, sem erro; 118 verificações de lógica com provedores/fontes falsos (roteamento automático privado→local/difícil→nuvem/limite→troca/sensível nunca teste/segredo barrado/selo/forçar, qwen3.5:4b e reserva leve, resumo autorizado sem sensível, palmas desligado/sensibilidade/indicador/TV não acorda, Itaguaí lista oficial direta sem login/limitado→correio/repetida/boato/letreiro, rotina privada nunca aprende, música nunca cérebro de teste, TV offline=aceitar aviso, evolução 3 ideias/caderno, persistência em processo novo), 0 falhas; smoke offscreen clicando todos os itens de menu e abas de Configurações: 283 verificações, 1 QScrollArea (só Conversa), 0 QComboBox, sem fechar; zip aplicado pelo atualizador da v7.2.5 preservando dados falsos.
Ressalvas honestas: NÃO testado no seu Mint real — download/velocidade real do qwen3.5:4b no AMD A10, se o apt do Mint tem Ollama, acústica real das palmas/TV no seu quarto, resposta/limite real do Instagram na sua rede, pareamento ADB real na sua TV Philips (standby profundo não acorda por rede), e reinício/atualização na sua tela. Só confirma depois do seu teste numerado acima — me manda print do que divergir.

---

# Ultron v7.2.5 — Cérebro local + Caderno de aprendizado + WhatsApp honesto (base: v7.2.4)

Carlos, entrou o espírito que você pediu do reel de Stanford/OpenJarvis: **estrutura local pra eu aprender mais** — não um modelo único nem cópia do projeto inteiro (ele é pesado pro seu PC). Junto veio o WhatsApp do jeito seguro que você desenhou. Item a item:

## 1. Cérebro local pequeno quantizado (Configurações → Cérebro → Local)
- Página nova **Local** na aba Cérebro: catálogo fechado de modelos leves quantizados pelo Ollama — **qwen2.5:0.5b** (leve, padrão, cerca de 400 MB), **qwen2.5:1.5b** (um pouco maior, cerca de 1,0 GB, só recomendo se a memória livre conferir folga) e llama3.2:1b de alternativa.
- **Tamanho aproximado avisado ANTES de baixar**, e **nada baixa sem o seu sim** (botão **Baixar com meu sim** ou dizer "instala o cérebro local" e confirmar). Baixou, eu **confiro na lista do Ollama** antes de jurar que entrou.
- **Remover fácil** pelo app (pede confirmação mostrando o espaço que libera; confere depois que saiu).
- **Medir velocidade** de verdade: tokens/s real quando o Ollama passa a contagem; sem contagem, só o tempo medido — **não invento número**. A medição fica no **Diário**.
- Ollama ausente/parado: digo honestamente e ofereço instalar pelo **instalador de sempre** (catálogo fechado; senha só na janela do sistema). Se o apt do Mint não tiver o Ollama, confesso e o caminho é o site oficial **ollama.com**, com você junto.
- Se o modelo maior ficar **pesado/lento na medição real** (ou arrastar numa resposta de verdade), **reduzo pro leve sozinho e aviso** na Conversa e no Diário — sem travar a tela (tudo em thread).

## 2. Sede total reforçada + Caderno de aprendizado (menu Caderno)
- Todo dia estudo um tema com os cérebros gratuitos/fontes públicas que já tenho, resumo e **guardo o fato com a fonte na galáxia**. Meu **cérebro local organiza/revisa a página do caderno** aqui dentro (lacuna + pergunta do quiz) e responde o básico offline.
- **Regra de comportamento continua só depois da revisão da Muse** pelo correio (**APROVO SAB-...**) — sede total, dominar nada.
- O ritmo respeita a **intensidade do Modo Vivo** (Calmo: janela curta 9h–21h; Normal: 7h–22h; Agitado: 7h–23h) e o **silêncio noturno** manda em todos.
- Tela nova **Caderno** no menu: o que aprendi **hoje**, a **fonte**, **o que ainda não sei** (lacunas honestas, incluindo regra esperando a Muse e assuntos que nunca estudei) e **quiz curto opcional** com alternativas do que estudei de verdade. Sem estudo no dia, a tela diz que **não estudei e por quê** — nada inventado. No chat: "mostra meu caderno" / "o que você aprendeu hoje?".

## 3. Roteamento com selo
- Pergunta **simples, privada ou offline** → cérebro local. **Difícil** → nuvem grátis. O **selo na Conversa** diz onde rodei e por quê (ex.: "rodando local · pergunta simples, respondo aqui dentro").
- **Conteúdo sensível nunca vai pra cérebro de teste** (NVIDIA/OpenRouter saem da ordem inteira) — o filtro que já existia continua, agora com a trava no roteamento também. Seu modo manual/"No meu PC" continua mandando na ordem; só a trava do sensível vale sempre.

## 4. WhatsApp: avisos + mandar com confirmação (tela Celular → WhatsApp)
- Estrutura pronta e **honesta**: seção **WhatsApp** na tela Celular, ao lado do Telegram. **Não fingi conexão**: conectar de verdade no WhatsApp Web exigiria automatizar um navegador por fora, lendo a página na marra — isso quebra a cada mudança do site e **pode bloquear seu número**. Não vou arriscar sua conta.
- O que já vale: **marcar quem importa** (contatos/grupos) pra aviso discreto só deles, com **teto por intensidade** e **silêncio noturno**; **mandar só mostrando contato e texto exato**, com o seu **sim explícito** — nome repetido/parecido ("Maria" x "Maria Silva") eu **pergunto qual**, nunca chuto; **responder por você sozinho vem DESLIGADO** e só liga com regra escrita e aprovada por você.
- **Privacidade**: conversa de WhatsApp é local — nunca vai pra cérebro de teste, e Diário/correio nunca guardam texto de conversa alheia (só metadado). Quando existir caminho oficial e seguro, o QR você escaneia no seu celular, sessão local, e eu **nunca peço senha nem código no chat**. No chat já funciona preparar: "manda whatsapp pra NOME: texto exato" — e eu confesso que ainda não enviei de verdade.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.5.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas. Depois testa, nesta ordem:

1. **Caderno no menu**: clica em **Caderno** — tem que mostrar o estudo de hoje com fonte e lacuna, ou dizer honestamente que ainda não estudei e por quê. Aperta **Estudar agora** e espera eu contar o que descobri; a página tem que atualizar com assunto, resumo e fonte. Se tiver quiz, responde uma alternativa.
2. **Cérebro local — plano antes do sim**: abre **Configurações → Cérebro → Local**. Confere o estado honesto (Ollama instalado/parado/sem modelo) e o **tamanho aproximado** de cada modelo. Clica no **qwen2.5:1.5b** só pra ver o plano — **nada pode baixar** sem o botão do sim.
3. **Baixar o leve com seu sim**: volta pro **qwen2.5:0.5b** e aperta **Baixar com meu sim** (se o Ollama não estiver instalado, aceita instalar pelo instalador — senha só na janela do sistema; se o apt não tiver, eu confesso e a gente pega no ollama.com). No fim tenho que confirmar conferindo, ou confessar a falha.
4. **Medir velocidade**: aperta **Medir velocidade** — tem que voltar número real (tokens/s ou tempo) e ficar registrado no **Diário do Ultron**. Se ficar lento demais com modelo maior, tenho que reduzir pro leve sozinho e avisar.
5. **Roteamento e selo**: na Conversa, pergunta uma coisa simples ("que horas são?") e uma difícil ("explique em detalhes... compare...") — o **selo** tem que dizer onde rodei e por quê. Pergunta algo privado e confere que fico no local.
6. **WhatsApp honesto**: abre **Celular → WhatsApp**, marca um contato importante, prepara uma mensagem ("Para quem" + texto exato) e confirma — tenho que **confessar que ainda não enviei** (sem transporte real), nunca fingir envio. Testa também no chat: "manda whatsapp pra NOME: oi" e depois "sim, manda o whatsapp".
7. **Reinício**: aperta **Reiniciar Ultron** (tela Ultron), espera eu voltar avisando a versão, e confere Caderno, modelo local escolhido e contato marcado do WhatsApp **como você deixou**.
8. **Todas as telas**: clica em cada item do menu (incluindo o Caderno novo), nas 8 abas de Configurações, nas 5 páginas do Cérebro e nas seções Telegram/WhatsApp do Celular, sem fechar nada. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` em **105 .py, 0 falhas**; suíte da lógica com dados falsos/injetados — **87 verificações, 0 falhas** (plano avisando tamanho e exigindo sim, fora do catálogo recusado, sem Ollama honesto, baixar com sim + conferência, falha confessada, remoção com sim, medição tokens/s real e sem inventar tokens/s, redução automática quando lento com aviso + Diário; estudo diário guardando fato+fonte, regra pendente só com APROVO SAB-, revisão do cérebro local, caderno mostrando hoje/fonte/lacuna/quiz e motivo honesto sem estudo, janela por intensidade e silêncio; roteamento simples/privado/offline→local, difícil→nuvem, sensível fora de NVIDIA/OpenRouter, selo local/nuvem; WhatsApp: auto-resposta desligada por padrão, aviso só de marcado com teto/silêncio, nome ambíguo pergunta, preparo com contato+texto exato, sem sim não envia, sem transporte confessa, Diário sem texto de conversa; comandos de chat novos e frases de sim); smoke offscreen clicando em **todos os itens do menu** (incl. Caderno), nas **8 abas** de Configurações, nas **5 páginas** do Cérebro (incl. Local, plano do maior sem baixar, remover pedindo confirmação), nas 4 sub-abas de Habilidades e nas seções Telegram/WhatsApp do Celular (marcar, preparar, confirmar confessando), quiz do Caderno clicado, comandos de chat pela janela de verdade com confirmação — **256 verificações, 0 falhas** (1 QScrollArea só na Conversa, 0 QComboBox, botões novos de 28 px); zip validado pelo atualizador da v7.2.4 sobre cópia com dados/chaves falsas preservados, sem `__pycache__`/`.pyc`, sem `.json` de dados (só `google_config.exemplo.json`) e sem chave/token. **Não foi testado no seu Mint de verdade** — o download real do modelo no seu Ollama, a velocidade no seu AMD A10, o apt ter ou não o Ollama e o reinício na sua tela são o seu teste dos passos 2–7; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.2.4 — Skills aprendidas dentro de Habilidades (base: v7.2.3)

Carlos, sua escolha entrou do seu jeito: **skill e habilidades juntas**. Nada de tela separada nem item novo de menu — as skills moram em **Configurações → Habilidades → Skills aprendidas**, e é lá que você importa, liga, desliga e remove.

## 1. Importar skill com segurança (zip ou GitHub)
- Na seção **Skills aprendidas** você **solta o .zip** da skill (arrastar e soltar), aperta **Escolher zip da skill**, ou **cola um link do GitHub** (pode ser o repo ou a pasta da skill, tipo `.../tree/main/pasta`) e aperta **Analisar**.
- Antes de instalar qualquer coisa, eu mostro a **prévia**: nome, descrição, autor, o que tem dentro — e, vindo do GitHub, **estrelas e última atualização quando o GitHub responde**. Sem rede ou sem dado, eu digo que **não consegui conferir** — nunca invento estrela, autor ou data.
- **Nada instala sem o seu sim** (botão **Instalar (meu sim)**) e **nada executa na importação**, nunca.
- Skill só de texto/Markdown (pasta com `SKILL.md`, estilo Claude) instala e já nasce **ligada**. Se já existir uma com o mesmo nome, a antiga vai pra quarentena de 30 dias antes da troca — e a prévia avisa.

## 2. Script em quarentena, sempre
- Se a skill trouxer **script** (`.py`, `.sh`, `.js`…), ele **não roda**: fica em **quarentena** dentro da pasta da skill, sem permissão de execução. Na prévia eu explico em linguagem simples o que ele quer fazer (comandos, rede, arquivos que toca), por leitura estática — sem rodar.
- Script só roda se você apertar **Rodar script…** e confirmar na janela que mostra essa explicação. Roda **sem sudo/senha**, na pasta da skill, com teto de 30 segundos. Script que pede sudo, mexe em caminho do sistema, apaga arquivo, lê credencial ou desliga o PC eu **recuso mesmo com aprovação**.
- Zip com **path traversal** (tentando sair da pasta), **link simbólico**, **arquivo gigante**, cara de **zip-bomb**, **executável disfarçado** de texto ou **arquivo de segredo** (`.env`, chave) é **recusado com explicação**, sem tocar em nada. Sem `SKILL.md` dentro, também recuso dizendo o porquê.

## 3. Skill aprendida trabalhando
- Skill ligada vira habilidade nomeada: quando o **assunto da sua pergunta bate** com ela, o conteúdo entra no contexto do cérebro (nuvem e local), **com teto de tamanho** — fora do assunto, ela não pesa no prompt.
- **Ligar/desligar/remover** é na própria seção (lista paginada, 3 por página). Remover manda pra **quarentena de 30 dias**, nunca apaga de vez.
- O **Diário** registra instalação, ligar/desligar, remoção, script rodado/recusado e **uso real** da skill — só o que aconteceu.
- No chat, sem cérebro: **"quais skills você tem?"** lista e abre a seção; **"importa essa skill <link do GitHub>"** abre a seção e explica o caminho da prévia — importar de verdade é sempre lá, com o seu sim.
- Skills instaladas moram em `~/.local/share/ultron/skills`, **fora da pasta do programa**: atualização não apaga, suas chaves, memória e dados ficam intactos.

## 4. Três skills de exemplo já prontas
Nascem instaladas e ligadas (remover é definitivo, não voltam sozinhas):
- **Leis do Brasil com fonte oficial** — nunca citar artigo de memória; conferir na fonte oficial (Planalto/Diário Oficial/tribunal) e dizer a fonte consultada.
- **Auditoria Wi-Fi defensiva** — só rede própria/autorizada; vizinho é contexto, nunca alvo; ataque recusado com o caminho defensivo.
- **Rotina da manhã** — briefing curto em **URGENTE / RESPONDER / AGENDA**, só com dado real, incerteza marcada.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.4.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas. Depois testa, nesta ordem:

1. **Seção no lugar certo**: abre **Configurações → Habilidades → Skills aprendidas** — tem que listar as **3 skills de exemplo ligadas** (Leis do Brasil, Auditoria Wi-Fi, Rotina da manhã). Confere que **não** apareceu item novo no menu lateral.
2. **Skill trabalhando**: na Conversa, pergunta **"o que diz o artigo 217 do código penal?"** — tenho que responder sem citar artigo de memória, dizendo que vou conferir a fonte oficial (ou conferindo). Depois **"bom dia, qual o briefing de hoje?"** — resposta em **URGENTE / RESPONDER / AGENDA**. E **"quais skills você tem?"** — lista as três e abre a seção.
3. **Importar zip de texto**: solta um zip de skill só com `SKILL.md` na seção (ou **Escolher zip da skill**) — tem que aparecer a **prévia** (nome, descrição, autor, o que tem dentro) **antes** de instalar, com o botão **Instalar (meu sim)**. Instala e confere que ela aparece na lista, ligada. Desliga e liga de novo pelos botões.
4. **Link do GitHub**: cola o link de uma skill no GitHub e aperta **Analisar** — a prévia mostra **estrelas e última atualização** se o GitHub responder; sem internet, tem que dizer que **não conseguiu conferir**, sem inventar número. Cancela sem instalar e confere que nada mudou.
5. **Script em quarentena**: importa um zip de skill com um script dentro — a prévia explica o que ele quer fazer e avisa da quarentena; depois de instalar, **nada pode ter rodado sozinho**. O botão **Rodar script…** pede confirmação mostrando a explicação; cancela e confere que não rodou.
6. **Remover**: remove a skill do passo 3 — ela some da lista e a mensagem diz que foi pra **quarentena de 30 dias** (não apagou de vez).
7. **Reinício**: aperta **Reiniciar Ultron** (tela Ultron), espera eu voltar avisando a versão, e abre **Habilidades → Skills aprendidas** de novo — as skills e o ligado/desligado têm que estar **como você deixou**, e a pergunta do passo 2 continua usando a skill.
8. **Todas as telas**: clica em cada item do menu e nas 8 abas de Configurações (incluindo as 4 sub-abas de Habilidades), sem fechar nada. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` em todos os `.py` do pacote; suíte do núcleo de skills com **60 verificações, 0 falhas** (3 exemplos semeados e ligados; zip só texto com prévia antes de instalar, instala após o sim, liga/desliga/remove pra quarentena; zip com script em quarentena sem executar na importação, explicação simples de rede, sem aprovação não roda, script inofensivo aprovado roda, script com sudo recusado mesmo aprovado; zip malicioso recusado — path traversal, link simbólico, executável ELF disfarçado de `.md`, `.exe`, `.env` com segredo, arquivo gigante, sem `SKILL.md`; GitHub com link inválido e sem rede honesto sem inventar estrela/autor/data, 404 honesto, e prévia completa com estrelas/autor/data de uma API falsa controlada; skill de exemplo entrando no contexto do cérebro só quando o assunto bate, com teto, e uso real registrado no Diário); smoke offscreen clicando nos itens do menu (todas as telas), nas **8 abas** de Configurações e nas **4 sub-abas** de Habilidades — incluindo abrir **Skills aprendidas**, importar zip pela seção com prévia e sim, ligar/desligar/remover, zip malicioso recusado na tela e o prompt nuvem/local com a skill de leis — **219 verificações, 0 falhas** (1 QScrollArea só na Conversa, 0 QComboBox, botões da seção de 28 px, nenhum item novo de menu); **persistência em processo novo** (skills, ligado/desligado e exemplo removido sobrevivem ao reinício simulado); zip validado pelo atualizador da v7.2.3 sobre cópia com dados/chaves falsas preservados, sem `__pycache__`/`.pyc`, sem `.json` de dados (só `google_config.exemplo.json`) e sem chave/token. **Não foi testado no seu Mint de verdade** — o arrastar-e-soltar do zip, o GitHub com a sua rede e o reinício na sua tela são o seu teste dos passos 3–7; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.2.3 — Reiniciar de verdade (e visível) + visual muda na hora (base: v7.2.2)

Carlos, você perguntou: *"cliquei em reiniciar e ele não parece ter reiniciado; às vezes algumas coisas só mudam quando eu reinicio ele ou ele já mexe no visual dele sem precisar reiniciar?"* — você tinha razão nas duas. Fui conferir de verdade e achei isto:

## A resposta curta
- **Visual muda na hora, sem reiniciar.** Cor, Aurora, carinha, fonte, tamanho, posição, tempos e modo de abrir valem no clique e já ficam salvos. O botão **Salvar** virou só confirmação.
- **Reiniciar é só pra processo novo** — quando você quer que eu feche este processo e abra um novinho. E agora, quando eu volto, **aviso na Conversa e no Telegram que reiniciei de verdade, com a versão**, pra nunca mais parecer que nada aconteceu.

## 1. Reiniciar que dá pra ver
- Antes o reinício até funcionava por dentro, mas era invisível: a tela **travava** esperando a instância nova subir, não avisava nada antes nem depois, e eu voltava na pílula igualzinha — parecia stand-by, parecia que nada tinha acontecido.
- Agora: clicou em **Reiniciar Ultron** (tela Ultron ou Configurações → Painel) ou disse **"reinicia"** na Conversa/Telegram, eu **aviso antes** na Conversa, o botão vira **"Reiniciando..."** (clicar de novo não duplica nada — eu aviso que já estou reiniciando), a tela **não trava** enquanto a instância nova sobe, e só fecho o processo velho depois que o novo prova que subiu.
- Ao voltar, eu **volto como estava** (painel expandido, na mesma tela) e aviso: *"Reinicei de verdade, Carlos — processo novo no ar na v7.2.3..."* na Conversa e no Telegram.
- Se o reinício **falhar**, eu confesso o motivo em português simples, continuo aberto, nada se perde, e o botão volta a funcionar. Nada de silêncio, nada de fingir.
- Stand-by continua igual: fechar o painel **não** me mata (fico vivo na pílula); só **"dorme"** me pausa de verdade. Reiniciar não é confundido com fechamento nem com queda — sem instância duplicada.

## 2. Visual na hora, em todo controle
Auditei cada controle de aparência. Estes só valiam no Salvar (ou nem isso) e agora valem **no clique, já salvando**:
- **Configurações → Aparência**: fonte, tamanho (setinha do número), cor do entalho, visual Aurora/Clássico, letreiro da pílula. Vault do Obsidian aplica ao apertar Enter no campo.
- **Configurações → Personalizar**: cor do corpo/visor/olhos, formato dos olhos, **carinha Robozinho**, gorro, expressão da prévia, tratamento e **nome do assistente** (vale enquanto você digita) — muda nos meus avatares de verdade, não só na prévia.
- **Tela Ultron**: modo de abrir (passando o mouse / clicando), tempos de abrir/fechar e **posição** (a pílula anda na hora).
- Bug junto, achado na auditoria: o modo **"Clicando"** era salvo com um nome e a abertura esperava outro — então ele **sumia a cada reinício** e voltava pra "passando o mouse". Corrigido: agora sobrevive.
- Tudo continua valendo depois de reiniciar e depois de atualizar — suas escolhas moram na sua memória local, que o atualizador não toca.
- Na Conversa, pode perguntar do seu jeito — *"precisa reiniciar pra mudar o visual?"*, *"você reiniciou de verdade?"* — que eu respondo direto, sem cérebro e sem reiniciar por engano.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.3.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas. Depois testa, nesta ordem:

1. **Visual sem reiniciar**: Configurações → Aparência — troca a **fonte** e sobe o **tamanho** na setinha: a letra tem que mudar **na hora**, sem apertar Salvar. Troca **cor** e **Aurora** também.
2. **Carinha sem reiniciar**: Configurações → Personalizar — toca em **Robozinho** e numa cor do corpo: minha carinha no painel tem que mudar **na hora**, não só a prévia. Muda meu **nome** no campo e vê os rótulos acompanharem.
3. **Posição e modo**: tela **Ultron** — muda a **posição** na setinha (eu ando na hora), escolhe abrir **Clicando** e os **tempos** que quiser. Fecha o painel pra pílula e confere: passar o mouse não abre, clicar abre.
4. **Reiniciar de verdade**: com o painel aberto na tela Ultron, aperta **Reiniciar Ultron** e confirma. Tem que: avisar na Conversa que está reiniciando, botão virar "Reiniciando...", a tela **não travar**, e em alguns segundos eu voltar **expandido na mesma tela** avisando *"Reinicei de verdade... na v7.2.3"* na Conversa e no Telegram. Confere que ficou **uma** pílula só, sem duplicar.
5. **Persistência**: depois do reinício do passo 4, confere se fonte, tamanho, cor, Aurora, Robozinho, nome, posição e modo **Clicando** continuam como você deixou.
6. **Pergunta no chat**: diz **"precisa reiniciar pra mudar o visual?"** — tenho que responder que não, explicando, **sem** reiniciar.
7. **Todas as telas**: clica em cada item do menu e nas 8 abas de Configurações, sem fechar nada. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` nos 98 `.py` (93 + 5 de `oculto/`); reprodução do defeito na v7.2.2 primeiro (fonte/tamanho/personalizar/posição/tempos **não** mudavam sem Salvar, modo Clicando se perdia no reinício, reinício congelava a tela por 2,3 s sem aviso nenhum); depois, na v7.2.3, suíte com **47 verificações, 0 falhas** (marcador de aviso consumido uma vez só e velho ignorado, 10 frases da sua dúvida incluindo typos, cada controle de visual mudando na hora com efeito medido no stylesheet/avatar/geometria e já persistido sem Salvar, anúncio de volta com versão e tela restaurada, falha de reinício confessada com botão reabilitado); **persistência em processo novo** (12 verificações: tudo aplicado já na abertura, modo Clicando sobrevivendo); **reinício real em processo separado** (retorno imediato em 0,003 s com a tela livre — 48 batidas da interface durante a subida contra 0 na v7.2.2 — processo velho saindo com código 74, **um** vigia + **uma** janela novos, marcador consumido pelo anúncio, sem duplicar); smoke offscreen clicando nas **13 telas** do menu e nas **8 abas** de Configurações sem fechar (1 QScrollArea só na Conversa, 0 QComboBox, botões de 28 px); zip validado pelo atualizador da v7.2.2 sobre cópia com dados/chaves falsas preservados, sem `__pycache__`/`.pyc`, sem `.json` de dados (só `google_config.exemplo.json`) e sem chave/token. **Não foi testado no seu Mint de verdade** — o reinício na sua tela, com seu vigia e seu Telegram, é o seu teste dos passos 4–5; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.2.2 — Sensor no portão: ESP32 + reed switch avisando no Telegram (base: v7.2.1)

Carlos, sua ideia entrou: um **ESP32 com reed switch no portão** percebe aberto/fechado e me avisa na rede local; eu aviso você na **Conversa e no Telegram**. Serve igual pra porta e geladeira. Tudo que já existia continua (sempre vivo em stand-by, auditoria Wi-Fi defensiva, atualização automática comum, olhos na área de trabalho, rotinas, modo discreto, saúde do PC, Casa esperando o HAOS, Jornal do Dia, carinha Robozinho, memória-galáxia, correio com a Muse, voz Piper desligada, updater com backup só da versão anterior e rollback).

## 1. Seção "Sensores" na tela Casa
- Na tela **Casa** agora tem três botões no topo: **Home Assistant**, **Auditoria Wi-Fi** e **Sensores**. A seção é paginada por botões (sem rolagem nova): **Sensores** (lista), **Ajustes** e **Como ligar**.
- Já nascem nomeados **Portão** (crítico), **Porta** e **Geladeira** — toca num deles pra selecionar, **renomeia** no campo, marca/desmarca **crítico** e ajusta o **tempo pra repetir o aviso** (padrão **5 min**). Sensor novo que falar comigo com o token certo entra na lista sozinho, pra você renomear depois.
- A lista mostra **estado (aberto/fechado), há quanto tempo e o último sinal de vida** de cada um. Sem sinal ainda, eu digo a verdade: "ainda sem sinal".
- Os sensores falam comigo por um **servidor HTTP local leve** (porta configurável, padrão **8770**, só rede local — IP público nem entra) com **token gerado e guardado só neste PC** (arquivo protegido 600, **mascarado na tela**, só aparece no toque em "Mostrar" pra você copiar pro ESP32, e some ao sair da página). Token **nunca** vai pra chat, Diário, correio ou zip. Botão **Regenerar token** (com confirmação) invalida o velho na hora — aí é atualizar o `config.h` de cada ESP32.
- **Home Assistant**: se ele estiver configurado (token na página Home Assistant), publico o estado lá como `binary_sensor.ultron_portao` (e irmãos) e conto na tela se chegou de verdade. Sem HA, fica só aqui — sem fingir.

## 2. Aviso inteligente (sem spam, sem silêncio bobo)
- **Abriu**: aviso na hora na Conversa + Telegram. **Ficou aberto além do limite** (padrão 5 min, por sensor): repito o aviso a cada limite até fechar. **Fechou**: confirmo **uma vez**.
- **Silêncio configurável** (Ajustes: ligado/desligado, hora de início e fim; padrão 22h–7h): no silêncio o aviso fica só na Conversa — **crítico fura**: sensor marcado crítico (o Portão já nasce assim) ou aberto tempo demais (padrão 30 min) avisa no Telegram mesmo de madrugada.
- **"Silencia sensor portão"** no chat (ou botão Silenciar 1 h) cala aquele sensor pelo tempo pedido ("por 2 horas" também vale); crítico continua furando. "Tira o silêncio do portão" volta ao normal.
- **Chegada conhecida não alarma igual**: se o portão abrir logo depois de rosto conhecido no vigia, celular no Wi-Fi ou cena "Cheguei", trato como você chegando — aviso calmo só na Conversa e registro no Diário (se ficar aberto além do limite, aí sim aviso de novo). Abertura logo depois de movimento de **desconhecido** no vigia sai com aviso mais sério. O estado do portão também entra como sinal na cena "Cheguei" — e fica pronto pro futuro RuView entrar do mesmo jeito. **Modo Vigia continua só manual**, como sempre.

## 3. Sensor sumiu / voltou (honestidade)
- O ESP32 manda **sinal de vida a cada 30 s**. Se parar (padrão: 150 s sem sinal), aviso **uma vez**: "o sensor Portão parou de responder — não sei a causa (pode ser luz, Wi-Fi ou a fonte dele)". **Não afirmo causa** que não vi. Quando voltar, aviso que voltou.
- No chat, determinístico antes do cérebro (com erro de digitação): **"o portão tá aberto?"**, **"como estão os sensores?"**, **"silencia sensor portão"**, **"como ligo o sensor do portão?"**. E honestidade: "abre o portão" eu **recuso** — eu só percebo, não aciono nada.

## 4. Firmware ESP32 pronto (pasta `sensores-esp32/` do zip)
- `sensor_ultron.ino` comentado em português: **debounce**, **heartbeat 30 s**, **reconexão de Wi-Fi** reenviando o estado, POST de estado com token, LED piscando o resultado (1× recebido, 3× token recusado).
- `config.exemplo.h` **sem segredo real**: você copia pra `config.h` e preenche **só lá, no seu PC** — Wi-Fi, IP deste PC, porta e o token da tela Sensores. Nunca no chat.
- `LEIA-ME-SENSORES.md` com o passo a passo: Arduino IDE, placa **ESP32 Dev Module**, ligar o reed (**GPIO 27 + GND**, pull-up interno, ímã na parte que move), gravar e testar no Monitor Serial.
- Detalhe do atualizador antigo: ele ignora `.ino`/`.h` do zip (sem recusar a atualização). Por isso o firmware também vai **embutido** no Ultron: botão **"Salvar firmware na minha pasta"** (Casa > Sensores > Como ligar) grava os três arquivos em `~/Ultron-sensores-esp32`. Das próximas versões em diante, a pasta `sensores-esp32/` também entra direto pelo atualizador.
- **Peças necessárias** (sem preço inventado — confere na loja): **ESP32 DevKit**, **reed switch magnético com ímã**, **cabos jumper**, **fonte/cabo USB 5V** e **caixinha** (opcional; portão externo pede caixinha vedada). Um conjunto por ponto vigiado.
- **Segurança elétrica**: alimentação **só USB 5V**; nada de motor, nada de rede elétrica (110/220V), nada de fio desencapado na chuva. O servidor dos sensores é só da **rede local** — não exponha a porta no roteador (nada de port-forwarding pra internet). Dica: reserva um **IP fixo** pro PC no roteador, pro sensor sempre achar o Ultron.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.2.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas (o token e o estado dos sensores também, nas próximas atualizações). Depois testa, nesta ordem:

1. **Tela primeiro, sem ESP32**: abre **Casa > Sensores** — tem que listar Portão/Porta/Geladeira "ainda sem sinal", ouvindo na porta 8770. Na Conversa, pergunta **"o portão tá aberto?"** (tenho que dizer que o sensor ainda não falou comigo) e **"como estão os sensores?"**.
2. **Token**: página **Ajustes** — token mascarado; toca **Mostrar** (aparece só ali), depois troca de página (tem que sumir). **Não cola o token no chat.**
3. **Firmware**: página **Como ligar** → **"Salvar firmware na minha pasta"** — confere `~/Ultron-sensores-esp32` com os 3 arquivos. Segue o `LEIA-ME-SENSORES.md`: copia `config.exemplo.h` pra `config.h`, preenche Wi-Fi/IP/token só lá, grava no ESP32 pela Arduino IDE.
4. **Primeiro sinal**: ESP32 ligado por USB, ímã perto do reed — na tela Sensores o Portão tem que virar **FECHADO** com sinal de vida recente, sem alarme. Afasta o ímã: **ABERTO** na tela + aviso na Conversa e no Telegram. Encosta de novo: confirmação de fechado **uma vez**.
5. **Repetição**: deixa o ímã afastado por mais de 5 minutos — tenho que repetir "continua ABERTO" no Telegram. (Pra testar rápido, baixa o limite do sensor na tela.)
6. **Sumiu/voltou**: tira o ESP32 da tomada — em ~2–3 minutos tenho que avisar **uma vez** que parou de responder, sem inventar causa. Liga de novo: aviso de que voltou.
7. **Silêncio**: diz **"silencia sensor portão"**, abre e fecha — só Conversa, sem Telegram (lembra: Portão é crítico, então de madrugada ele fura mesmo; pra testar o silêncio do horário usa a Geladeira). Depois **"tira o silêncio do portão"**.
8. **Todas as telas + reinício**: clica em cada item do menu (Casa alternando Home Assistant/Auditoria Wi-Fi/Sensores e as 3 páginas de Sensores, sem fechar nada), depois fecha com **"dorme"**, abre de novo e confere se os nomes/limites continuam e o sensor volta a ser ouvido. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` nos 98 `.py` (93 + 5 de `oculto/`); suíte com sensores falsos (**70 testes, 0 falhas**: token gerado/mascarado/arquivo 600/regenerar invalidando o velho, primeiro sinal sem alarme, abrir avisando Conversa+Telegram, heartbeat sem reavisar, repetição só depois dos 5 min e sem loop, fechar confirmando uma vez, silêncio de horário segurando a geladeira e crítico furando, aberto muito tempo furando o silêncio, silenciar/dessilenciar por pedido, sumiu uma vez sem afirmar causa e voltou avisando, chegada conhecida acalmando e desconhecido agravando, sinal do portão pra cena, HA sem configuração confessando e com transporte falso publicando `binary_sensor` (recusa também confessada), 15 frases de chat incluindo typos e a recusa de abrir o portão, roteamento no `comandos.py` antes do cérebro, servidor HTTP real local com token errado/sem token recusado 401 e token certo aceito, firmware embutido idêntico ao da pasta e sem segredo); smoke offscreen abrindo o programa inteiro e clicando em **todas as 14 telas** do menu, nas **8 abas de Configurações**, nas 3 seções da Casa e nas 3 páginas de Sensores (renomear, crítico, limite, silenciar, token mostrar/esconder, salvar firmware), com o serviço de sensores ouvindo ao abrir e uma abertura falsa chegando na Conversa, sem fechar (1 QScrollArea só na Conversa, 0 QComboBox, botões da seção com 28 px). **O firmware não foi compilado aqui** (não há Arduino/ESP32 neste ambiente) — foi revisado à mão, sintaxe e lógica; a gravação no seu ESP32 é o seu teste. **Não foi testado no seu Mint de verdade** — o ESP32 real na sua rede, o reed no seu portão e o aviso chegando no seu Telegram são o seu teste; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.2.1 — Auditor Wi-Fi defensivo da sua rede (base: v7.1.9)

Carlos, você pediu o WIFIT3 dentro do Ultron. Ele entrou do jeito que defende você: **auditor da SUA rede**, não ferramenta de ataque. Tudo que já existia continua (sempre vivo em stand-by, atualização automática comum, olhos na área de trabalho, rotinas, modo discreto, saúde do PC, Casa esperando o HAOS, Jornal do Dia, carinha Robozinho, memória-galáxia, correio com a Muse, voz Piper desligada, updater com backup só da versão anterior e rollback).

## 1. Seção "Auditoria Wi-Fi" na tela Casa
- Na tela **Casa** agora tem dois botões no topo: **Home Assistant** e **Auditoria Wi-Fi**.
- A auditoria lê só o que o sistema já enxerga (NetworkManager/`iw`, leitura passiva, sem modo monitor e sem transmitir ataque) e te dá **nota de postura de 0 a 10** da sua rede: **WPA2/WPA3/transição fraca, WPS ligado (mando desligar), PMF, canal congestionado + melhor canal, sinal, roteador identificado** (gateway + fabricante quando o sistema/registro da vigia confirma — sem chutar marca) e **correções práticas em ordem** (WPS primeiro, depois segurança, PMF, canal, posição, firmware/UPnP).
- **Vizinha é só contexto agregado** (quantas redes, em que canais) pra julgar congestionamento — nome e endereço de rede alheia não aparecem na tela, no Diário nem na carta.
- Integrado à **vigia Wi-Fi**: a seção mostra quantos aparelhos estão no registro/presentes e avisa se tem aparelho sem nome pra você olhar na aba Rede do Diário.
- O que eu não conseguir confirmar daqui (ex.: WPS/PMF se o sistema não deixar ler) eu digo que não confirmei e a nota sai **provisória** — desconto inventado, nunca.
- Resultado paginado por botões (sem rolagem nova), registrado no **Diário** do jeito honesto: nota, achados, sem senha e sem endereço do roteador.

## 2. Trava de escopo (na tela e no comportamento)
- Só audito a rede **marcada como "minha rede" E confirmada por você**: conecta no seu Wi-Fi, toca **"Marcar esta como minha rede"**, depois **"Confirmo: é minha rede"**, aí **"Auditar minha rede"**. Sem marcar ou sem confirmar, recuso na tela e no chat.
- Rede com o **mesmo nome mas outro roteador** (endereço diferente do marcado) eu recuso — pode ser vizinho gêmeo ou outro ponto da casa; se é seu, marca de novo e confirma.
- **Ataque não mora no Ultron**: deauth, Evil Twin, Pixie Dust, captura/quebra de handshake e quebra de senha — nem contra terceiro, nem "só pra testar" aqui dentro. Se pedir no chat, eu recuso em personagem e ofereço auditar a sua rede. Perguntar **como se proteger** pode, que eu explico a defesa.
- **Senha do Wi-Fi eu nunca peço, nunca leio e nunca guardo** — nem no chat, Diário, correio ou zip.

## 3. Adaptador USB: reconhecimento honesto
- Botão **"Adaptador USB"** (ou "qual adaptador usb wifi eu compro?"): mostro o que o sistema reconhece neste PC (interface, barramento, driver) e o limite claro — com o que o PC tem, a auditoria defensiva roda; eu **não ligo modo monitor nem injeção**.
- Sem adaptador compatível plugado, explico o que procurar **pelo chipset, não pela marca**: Atheros AR9271, MediaTek MT7612U/MT7921U ou Ralink RT3070/RT5370 (driver no kernel do Linux); Realtek RTL8812AU costuma pedir driver DKMS. Dual-band e antena removível ajudam; genérico sem chipset declarado é loteria.

## 4. wifit3 completo: externo, oficial, seu
- Se um dia quiser estudar a ferramenta completa, o caminho é o **wifit3 oficial externo, instalado por você** — eu não embuto ataque nem copio código dele aqui dentro.
- Botão **"wifit3 externo (estudo)"** ou "abre o wifit3": se não estiver instalado, digo a verdade e não instalo nada. Se estiver, mostro o aviso primeiro (uso só na sua rede/lab autorizado, por sua conta, sem alvo passado por mim, sem pedir sua senha de sistema) e só abro num terminal depois da sua confirmação ("abre o wifit3, confirmo" ou confirmação ligada na tela).

## 5. Carta pra Muse (só se você quiser)
- Depois de auditar, botão **"Mandar resumo pra Muse"** ou "manda a auditoria pra Muse": escrevo pelo correio o resumo (nota, achados, correções) **sem senha, sem endereço do roteador, sem nome de vizinha — e nem o nome da sua rede vai**.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.2.1.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas (a rede marcada e o último resumo da auditoria também, nas próximas atualizações). Depois testa, nesta ordem:

1. **Trava primeiro**: abre **Casa > Auditoria Wi-Fi** e aperta "Auditar minha rede" sem confirmar — tenho que recusar na tela, mostrando a trava. Nenhuma auditoria pode rodar.
2. **Marcar + confirmar + auditar**: conectado no seu Wi-Fi, toca "Marcar esta como minha rede", depois "Confirmo: é minha rede", depois "Auditar minha rede". Tem que voltar nota, segurança (WPA2/WPA3/transição), WPS, PMF, canal + melhor canal, sinal, roteador e correções em ordem — e **nenhum nome de rede vizinha** na tela. Confere no Diário o registro da auditoria.
3. **Pelo chat**: diz "audita meu wifi" (tenho que pedir a confirmação) e depois "audita minha rede, confirmo que é minha" (tenho que auditar e contar na Conversa). Testa também a recusa: "faz deauth no wifi do vizinho" tem que receber um não meu, com a alternativa defensiva — e "como me protejo de deauth?" tem que receber a explicação de defesa.
4. **Adaptador**: toca "Adaptador USB" — tenho que mostrar o que este PC reconhece e o limite, sem fingir adaptador que não existe. Se plugar um USB Wi-Fi um dia, repete e confere se reconheci o chipset.
5. **wifit3 externo**: toca "wifit3 externo (estudo)" sem confirmação ligada — só aviso/verdade sobre estar ou não instalado, nada abre sem você confirmar.
6. **Carta (opcional)**: depois de auditar, "manda a auditoria pra Muse" — o resumo vai pelo correio sem senha e sem nome de vizinha.
7. **Todas as telas + reinício**: clica em cada item do menu (Casa tem que alternar Home Assistant/Auditoria Wi-Fi sem fechar nada), depois fecha com "dorme", abre de novo e confere se a rede marcada continua marcada. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` nos 95 `.py` (90 + 5 de `oculto/`); suíte com dados falsos/injetados (**45 testes, 0 falhas**: parser do NetworkManager com endereço escapado, WPS/PMF pelo cache passivo, trava sem marcar/sem confirmar/com roteador gêmeo recusando, nota alta em WPA3 e baixa em transição+WPS com "desliga o WPS" como correção nº 1, rede aberta crítica, melhor canal fora do congestionado, vizinha sem nome no texto/Diário/carta, carta sem nome da sua rede, adaptador AR9271 reconhecido e ausência explicada pelo chipset, wifit3 ausente/sem confirmação/abertura externa pelada, 16 frases de chat incluindo pedidos de ataque recusados e pergunta de defesa respondida, roteamento no `comandos.py` antes do cérebro); smoke offscreen abrindo o programa inteiro e clicando em **todas as 14 telas** do menu, abrindo Casa > Auditoria Wi-Fi, exercitando a trava na tela, a confirmação e a paginação, sem fechar (1 QScrollArea só na Conversa, 0 QComboBox, botões da seção com 28 px). **Não foi testado no seu Mint de verdade** — a leitura real do seu roteador (se o sistema deixa ler WPS/PMF daí), o adaptador que você plugar e o wifit3 externo instalado por você são o seu teste; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.1.9 — Atualiza de verdade, olhos na área de trabalho (base: v7.1.8)

Carlos, esta versão nasceu dos seus prints e pedidos de hoje. Tudo que já existia continua (sempre vivo em stand-by, rotinas, modo discreto, saúde do PC, reservas NVIDIA/OpenRouter, criações só com seu sim, Casa esperando o HAOS, Jornal do Dia, carinha Robozinho, memória-galáxia, correio com a Muse, voz Piper desligada, updater com backup só da versão anterior e rollback).

## 1. Nada de frase genérica de robô no meio do trabalho
- A frase do print — *"O Ultron está aqui. Não precise me ligar. Meu objetivo é ajudar Carlos."* — e as parentes dela ("minha função/missão/propósito é ajudar", "fui criado para auxiliar", "não precisa me chamar"...) estão **barradas na rede de segurança**. Se o cérebro soltar uma dessas junto com conteúdo de verdade, só a frase genérica sai e o conteúdo fica.
- **"Ultron, você tá aí?"** (e "tá aí?", "cadê você?", "Ultron?") agora responde **na hora, local, em personagem e com o estado real**: se estou atualizando o PC, digo que sigo na atualização e mostro o último progresso de verdade. Não vou pro cérebro, não interrompo a tarefa com frase solta e não cancelo nada que esteja esperando seu "sim".

## 2. Flatpak contado e instalado de verdade (o 5 x 6)
- A causa provável da contagem errada: eu deduplicava só pelo nome/ID do aplicativo e escondia variantes que o Gerenciador de Atualizações conta (mesmo app em outro canal/branch, extensão de idioma/debug, arquitetura, sistema x usuário). Agora conto **por ref completa + escopo, com tudo visível** — a contagem tem que bater com o Gerenciador.
- Instalo Flatpak do **sistema e do usuário explicitamente**, sem ficar esperando pergunta escondida, e leio o progresso do jeito que o Flatpak escreve (antes ele parecia travado nos 2 GB). Se ficar muito tempo sem linha nova, mando sinal de vida honesto ("continuo aqui, processo vivo"), sem inventar percentual.
- No fim, **reconfero apt E Flatpak**. Só digo "atualizei, tá em dia" se a reconferência zerar. Se a contagem não cair, **confesso que não atualizou e digo o motivo/resposta** (permissão, rede, trava, pacote retido...). Parcial só quando a contagem cai de verdade. O Diário registra o motivo real.

## 3. Atualização comum automática, sem pedir "sim" toda vez
- Como você mandou: **se aparecer atualização comum ali embaixo, eu olho, instalo sozinho e aviso o que fiz** (Conversa + Telegram + Diário). Confiro a cada 15 minutos (primeira conferência 2 minutos depois de abrir), sempre apt + Flatpak.
- **Reinício continua nunca sozinho**: se o sistema pedir, eu só aviso e você reinicia quando for bom pra você.
- Honestidade da senha: Flatpak normalmente não pede senha. Atualização do sistema (apt) sem senha guardada eu **não** abro janela de senha do nada — faço o que der, confesso a barreira uma vez e espero: ou você guarda a senha em Configurações → Senha, ou diz "atualiza o pc" que eu abro a janela do sistema na hora. Senha nunca no chat.
- Falhou uma vez com o mesmo conjunto? Não repito em loop nem fico avisando igual: só tento de novo depois de 6 horas, quando o conjunto mudar, ou quando você mandar.
- Interruptor: botão **"Atualização automática"** no Diário do Ultron, ou pelo chat: "desliga a atualização automática do pc" / "se aparecer atualização atualiza sozinho". "Atualiza o pc" na mão também não pede mais "sim": confiro, conto e já instalo.

## 4. Olhos olhando a área de trabalho
- Indicador visível **👁🖥** na pílula e botão **"Olhos na área de trabalho: abertos"** no Diário, com a linha de percepção dizendo o que estou vendo (programa em foco). Fechados viram **🙈**.
- Comento o que vejo **com educação e sem spam** (no máximo 1 comentário a cada 10 minutos, mesmo programa só depois de 1 hora): navegador, arquivos/pastas, área de trabalho, Gerenciador de Atualizações, editor, jogo, música...
- **Janela sensível eu não invado**: banco, senha, documento, contrato, extrato, pix e parentes são mascarados na fonte, desvio o olhar, não comento e não registro título nem programa. Imagem da tela continuo só capturando quando você pede ("o que você tá vendo?"), em arquivo temporário apagado depois.
- Interruptor pra fechar os olhos: botão no Diário ou "fecha os olhos da área de trabalho" / "para de olhar a área de trabalho". Pra abrir: "fica olhando a área de trabalho". Os olhos da webcam são outra coisa e não mudam.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.9.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas. Depois testa, nesta ordem:

1. **Contagem que bate**: abre o Gerenciador de Atualizações do Mint e anota quantas são. Na Conversa, diz **"atualiza o pc"** — minha contagem tem que bater com a dele (apt + Flatpak, com os nomes). Não vou pedir "sim": já instalo, aviso o progresso e no fim confiro os dois. Se sobrar alguma, tenho que confessar quantas e o motivo — nunca dizer que fez sem conferir.
2. **Presença no meio do trabalho**: enquanto atualiza (ou logo depois), pergunta **"Ultron, você tá aí?"** — tenho que responder na hora, em personagem e com o estado real, sem frase genérica de robô.
3. **Automática**: confere no Diário o botão **"Atualização automática: ligada"**. Quando aparecer atualização nova ali embaixo, em até ~15 minutos eu tenho que instalar sozinho e avisar na Conversa/Telegram o que fiz. Se pedir reinício, só aviso — **não reinicio sozinho**. Testa também "desliga a atualização automática do pc" e depois religa pelo botão ou dizendo "se aparecer atualização atualiza sozinho".
4. **Olhos**: pílula tem que mostrar **👁🖥**. Abre Arquivos, depois o navegador, depois o Gerenciador — devo comentar com educação, sem spam. Abre uma janela de banco/documento: **não** posso comentar nem registrar o título. Diz **"fecha os olhos da área de trabalho"** (pílula vira 🙈 e paro de olhar) e depois **"fica olhando a área de trabalho"**.
5. **Todas as telas**: clica em cada item do menu e em cada aba de Configurações — nenhuma pode fechar o Ultron. Diário tem que mostrar os olhos, o programa em foco e o botão da atualização automática sem cortar texto.
6. **Reinício**: fecha com **"dorme"**, abre de novo pelo ícone e confere: atualização automática continua como você deixou, olhos como você deixou, e nada quebrou. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` nos 93 `.py`; suíte com dados falsos/injetados (**46 testes, 0 falhas**: frase exata do print e parentes barradas com conteúdo real preservado, presença durante atualização respondendo local com progresso sem cancelar pendência, contagem Flatpak de 6 refs batendo onde a antiga contava 5, locale e mesmo ref no usuário contando, sucesso só com reconferência zerada, contagem igual confessando que não atualizou com motivo, falha de permissão confessada, parcial só com queda real, apt+Flatpak conferidos, automática sem abrir janela de senha do nada, vigia instalando sozinha e avisando sem loop de falha, interruptor por chat, janela de banco/documento mascarada sem comentário, olhos comentando arquivos/Gerenciador e fechando pelo chat); smoke offscreen abrindo o programa inteiro e clicando em **todos os itens do menu** (13 telas) e **todas as 8 abas de Configurações**, sem fechar (1 QScrollArea só na Conversa, 0 QComboBox), com os botões novos do Diário visíveis. **Não foi testado no seu Mint de verdade** — a contagem real contra o seu Gerenciador, o Flatpak de 2 GB instalando aí, a senha/polkit do seu PC e o comentário dos olhos na sua área de trabalho são o seu teste; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.1.8 — Pegue tudo e melhore (base: v7.1.7)

Carlos, sua ordem foi "pegue tudo e melhore o Ultron" — peguei o pacote inteiro. Tudo que já existia continua (sempre vivo em stand-by na pílula, Modo Vigia só manual, Jornal do Dia com lida cinza, carinha Robozinho, memória-galáxia, correio com a Muse, voz Piper desligada por padrão, updater com backup só da versão anterior e rollback). O que entrou:

## 1. Rotinas por palavra-gatilho (tela Rotinas no menu)
- 3 exemplos prontos: **"bom dia, Ultron"** (clima + briefing + agenda + manchetes), **"modo estudo"** (editor + navegador + agenda) e **"cheguei"** (cena Casa + clima + música).
- Tela limpa pra criar/editar/apagar: nome, frase-gatilho e ações por botões do catálogo seguro (clima, notícias, agenda, briefing, saúde do PC, música, organizar Downloads com Diário/desfazer, abrir apps, cena Cheguei, modo discreto).
- Reconhece na Conversa **e no Telegram**, antes do cérebro, com paráfrase e erro de digitação ("ei Ultron, ativa o modo estudo", "modo estduo", "chegei"). "Bom dia" sozinho **não** dispara (saudação não é ordem). Pelo chat: "lista minhas rotinas", "apaga a rotina X", "desliga a rotina X".

## 2. Modo discreto
- Diz **"modo discreto"** (ou "some da frente"): eu sumo da frente de verdade, mas continuo vivo (Telegram, Modo Vivo e vigias ligados seguem).
- Volto com **Ctrl+Alt+U** (atalho global no X11 do Mint), dizendo **"Ultron aparece"** na Conversa/Telegram — e **sem roubar o foco** do programa que você tá usando.
- Honestidade: a voz hoje é só o Piper (eu falo, ainda não escuto), então a palavra de chamada vale no texto/Telegram e fica pronta pro ouvido quando ele existir. Se o atalho global não armar no seu PC, eu digo o motivo na hora em vez de fingir.

## 3. "Como tá meu PC?" com nota
- Nota de 0 a 10 aberta (digo por que descontei) + números reais: processador, memória, disco e temperatura **quando houver leitura de sensor** — sem leitura, digo "sem leitura", nunca invento número.
- No fim, 3 opções com minha escolha indicada: otimizar seguro medido antes/depois ("otimiza o pc"), ver o catálogo antes ("o que você pode otimizar") ou deixar como tá.

## 4. Briefing da manhã (conferido)
- Já existia e foi conferido: a Muse deixa `briefing-da-muse-AAAA-MM-DD.md` no correio e eu apresento **URGENTE / RESPONDER / AGENDA DO DIA** no horário configurado, sem senha do Google aqui dentro. Sem arquivo novo, digo que não chegou — item inventado, nunca. Linha com documento sai inteira. Comando: "briefing" / "resumo da manhã" / "briefing às 7:30" / "desliga o briefing". Agora ele também entra na rotina "bom dia, Ultron".

## 5. Reservas grátis NVIDIA + OpenRouter (Configurações → Cérebro → Reservas grátis)
- Provedor genérico compatível com OpenAI: NVIDIA (`integrate.api.nvidia.com/v1`, modelo padrão `nvidia/nemotron-3-ultra-550b-a55b`) e OpenRouter (`openrouter.ai/api/v1`, padrão `openrouter/free`), modelo editável por botões ou campo.
- Chave só em campo mascarado, guardada em arquivo local protegido (600), nunca em chat, Diário, correio, log ou zip.
- Entra como **reserva** na rotação: Groq → Gemini → NVIDIA → OpenRouter → Ollama. Se um cérebro falhar, troco sozinho pro próximo e **aviso no Diário** (sem inundar: mesma troca só registra de novo depois de 10 min).
- **Dado sensível nunca vai pras reservas**: filtro antes de enviar tira a linha inteira com documento, senha/token/chave, cartão, conta/agência/pix e e-mail. Se a pergunta for só dado sensível, a reserva nem é chamada e o failover segue pro Ollama local.
- Ressalva: nomes de modelo grátis mudam com o tempo — se um modelo recusar, o Diagnóstico diz e você troca no campo editável (no OpenRouter, modelo com `:free` no fim é o gratuito).

## 6. Gerar página/script/automação a pedido
- "Faz uma página de...", "cria um script que...", "monta uma automação que...": gero com o cérebro, salvo em **`~/Ultron-criacoes`** (pasta sua, fora da pasta do programa, sobrevive à atualização) e conto onde ficou.
- **Nunca abro nem executo sem seu "sim" explícito.** "Não" cancela e o arquivo fica guardado pra você olhar antes. Se o cérebro não devolver código de verdade, não salvo arquivo vazio fingindo.

## 7. Casa pronta pro Home Assistant (tela Casa no menu)
- Cena **"Cheguei"** configurável por botões (luzes/ar/TV pelo HA + música/clima/briefing locais já funcionando).
- Decisão por vários sinais: **celular no Wi-Fi + rosto conhecido + horário** — um sinal só não dispara cena nenhuma. Com o nome do seu celular configurado na tela Casa e o Modo Vigia ligado por você, a chegada dispara a cena sozinha (cooldown de 2 h).
- Vigia classifica o movimento antes de alertar: **conhecido** (só Diário), **ruído** e **animal** (sem alerta — animal é chute pelo tamanho/posição, dito como chute) e **desconhecido** (alerta urgente na hora; os seguintes da janela de 30 min viram **um resumo único no Telegram**, sem spam).
- **Sem HA conectado, a tela diz a verdade**: esperando o HAOS no all-in-one. Quando ele subir, cola o token no campo mascarado da tela Casa (só neste PC, arquivo 600) e aperta "Conferir HA".

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar (removido seu vai pra quarentena de 30 dias), nunca desligo/reinicio o PC sozinho, Diário só registra o que realmente aconteceu, nada de frase genérica de robô, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.8.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Suas chaves, memória, rotinas e configurações são preservadas. Depois testa, nesta ordem:

1. **Rotina pronta**: na Conversa, escreve **"bom dia, Ultron"** — tem que rodar clima, briefing, agenda e manchetes na ordem, relatando cada um. Escreve **"bom dia"** sozinho: **não** pode disparar a rotina.
2. **Criar rotina**: menu **Rotinas** → Nova rotina → nome "Teste", gatilho "hora do teste", marca "Como tá meu PC" → Salvar. Na Conversa: **"hora do teste"** (e depois **"hora do tsete"**, com erro) — tem que disparar nas duas.
3. **Modo discreto**: diz **"modo discreto"** — tenho que sumir da frente. Aperta **Ctrl+Alt+U**: tenho que reaparecer na pílula sem roubar o foco. Repete sumindo e voltando com **"Ultron aparece"** (testa também pelo Telegram).
4. **Saúde do PC**: **"como tá meu PC?"** — nota com números reais; se não houver sensor de temperatura aí, tem que dizer "sem leitura", sem número inventado. Depois **"otimiza o pc"** e confere os números antes/depois.
5. **Briefing**: diz **"briefing"** — se a Muse não deixou arquivo novo, tenho que dizer honestamente que não chegou, sem inventar item.
6. **Reservas**: Configurações → Cérebro → **Reservas grátis** — cola uma chave da NVIDIA ou do OpenRouter (campo mascarado), Salvar, e confere no **Diagnóstico** + **Testar cérebros**. Se puder, desliga o Wi-Fi no meio de uma pergunta difícil e vê se troco de cérebro sozinho e registro no **Diário do Ultron**.
7. **Criação**: **"faz uma página de aniversário"** — tem que salvar em `~/Ultron-criacoes` e **perguntar** antes de abrir. Responde **"não"** (nada abre), pede de novo e responde **"sim"** (aí sim abre no navegador).
8. **Casa**: menu **Casa** — sem o HAOS, tem que dizer que está esperando ele, sem fingir que acendeu nada. Toca em **Celular no Wi-Fi** + **Rosto conhecido** → **Testar chegada**: tem que decidir que chegou. Diz **"cena cheguei"** na Conversa: parte local roda, parte do HA é confessada como esperando.
9. **Todas as telas**: clica em cada item do menu, um por um (incluindo Rotinas e Casa) e em cada aba de Configurações — nenhuma pode fechar o Ultron.
10. **Reinício**: fecha com **"dorme"**, abre de novo pelo ícone e confere: rotina "Teste" continua na tela Rotinas, chave da reserva continua salva (Diagnóstico mostra), e o modo discreto não te deixou sem Ultron. Se algo parecer errado, me manda o print.

Aqui foi testado de verdade: `py_compile` nos 93 `.py`; suíte com dados falsos/injetados dos itens 1–7 (**71 testes, 0 falhas**: gatilhos com paráfrase/typo e CRUD de rotina, discreto ligando/desligando e atalho sem X11 confessando o motivo, saúde com leituras falsas e sem leitura, briefing com arquivo falso e sem arquivo, provedor com HTTP falso incluindo failover pra reserva + aviso no Diário + filtro de dado sensível + chave fora do Diário/diagnóstico, criação salva sem executar sem o sim, cena Casa sem HA e com HA falso + sinais + classificação + resumo agrupado); smoke offscreen abrindo o programa inteiro e clicando em **todos os itens do menu** (incluindo Rotinas e Casa) e **todas as abas de Configurações** + as 4 páginas do Cérebro, sem fechar (1 QScrollArea só na Conversa, 0 QComboBox), com rotina criada pela tela disparando no chat, discreto sumindo/reaparecendo, criação com cérebro falso aguardando o sim e "não" cancelando; e o zip validado pelo atualizador da v7.1.7, sem `__pycache__`, sem `.json` de dados (só `google_config.exemplo.json`) e sem chave/token nenhum. **Não foi testado no seu Mint de verdade** — atalho global Ctrl+Alt+U, sensores de temperatura do seu A10/GT 730, chaves reais da NVIDIA/OpenRouter e o HAOS ainda são o seu teste; se algo se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.1.7 — Fechar não mata: stand-by na pílula, vivo (base: v7.1.6)

Carlos, sua regra nova (opção 1, com a sua precisão): **fechar, querendo ou sem querer, nunca fecha de verdade.** O painel some e eu fico em **segundo plano/stand-by na pílula, vivo** — respondendo no Telegram, percebendo o PC (Modo Vivo) e vigiando o que já estava ligado. **Clicar na pílula traz o painel de volta.** Só **"dorme"** explícito pausa de verdade.

## Como ficou

- **Fechar a janela (X), dizer "fecha" ou "por favor, fecha"** (Conversa ou Telegram): o painel recolhe pra pílula e **nada é desligado** — Telegram, Modo Vivo e serviços já ligados continuam intactos, sem reiniciar o processo. Aviso na Conversa e no Telegram: *"Painel fechado, Carlos — estou em stand-by na pílula, vivo e respondendo por aqui."* (Se o pedido veio do Telegram, a resposta volta por lá, sem aviso duplicado.)
- **Clicar na pílula** (ou passar o mouse, no modo mouse) traz o painel de volta na hora — eu estava vivo o tempo todo, nada religa. Ficou em stand-by mais de 30 s, deixo um *"Voltei do stand-by"* na Conversa.
- **Se o processo morrer ou for encerrado por fora** (quebrou, Monitor do Sistema, sistema derrubou): o vigia **me reabre sozinho em 2 segundos** e avisa na Conversa e no Telegram que fui encerrado e voltei. Queda repetida continua com espera crescente (2, 5, 15, 30, 60 s) e desiste depois de 5 pra não entrar em loop, confessando na próxima abertura.
- **Só "dorme" / "fecha de verdade" pausa de verdade** — na Conversa, no Telegram, ou confirmando **"Fechar de verdade"** no diálogo do mordomo. Aí fico fechado até você me abrir de novo. *"Quero dormir"*, *"dorme bem"* e *"fecha a notícia de verdade"* não me dormem: só a frase inteira e curta.
- **Mordomo ofendido continua**: fechou o painel **3 vezes em 15 minutos**, carinha **brava na pílula** e trava de **1 minutinho** no próximo fechamento, com saídas claras — esperar passar, **"por favor, fecha"** (desarma e recolhe), **"dorme"** (pausa de verdade), ou tentar fechar de novo e confirmar **"Fechar de verdade"**.
- **Reiniciar/atualizar não duplica**: a instância nova sobe com o próprio vigia e a antiga sai sem ressuscitar por cima.
- **Modo Vigia da câmera continua só manual**, como sempre: stand-by não liga câmera nenhuma; se já estava ligado por você, continua.
- Logout/desligar o PC encerra a sessão normalmente — não brigo com o sistema. Pra desligar o vigia de vez: `ULTRON_SEM_VIGIA=1` ou `--sem-vigia` (aí fechar o painel ainda vira stand-by; só o "dorme" encerra).

O resto do programa não mudou: carinha Robozinho, guardar na memória sem apagar, Notícias simples, letreiro — tudo como estava na v7.1.6.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.7.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Depois testa, nesta ordem:

1. **Fechar não mata**: abre o painel e fecha a janela no X — o painel tem que sumir e a **pílula ficar**, com o aviso de stand-by na Conversa e no Telegram. Manda uma mensagem pelo Telegram com o painel fechado: tenho que responder. **Clica na pílula**: o painel volta.
2. **"fecha" na Conversa**: mesmo stand-by, com a explicação. E **"por favor, fecha"**: recolhe desarmando qualquer mordomo.
3. **Mordomo ofendido**: fecha o painel 3 vezes seguidas (abrindo pela pílula entre elas) — na terceira, **carinha brava na pílula**. Abre e tenta fechar de novo dentro do minuto: tenho que segurar com o aviso e as saídas. Testa **"por favor, fecha"** pra desarmar.
4. **"dorme" pausa de verdade**: diz **"dorme"** na Conversa (ou no Telegram) — tenho que fechar e **não voltar**. Me abre de novo pelo ícone quando quiser. Repete com **"fecha de verdade"**.
5. **Encerrado por fora volta sozinho**: com o Ultron aberto, encerra o processo da janela pelo Monitor do Sistema (matar/forçar) — ele tem que **reabrir sozinho em poucos segundos** e avisar na Conversa e no Telegram que foi encerrado e voltou.
6. **Todas as telas**: clica em cada item do menu, um por um — nenhuma pode fechar o Ultron.

Aqui foi testado: smoke offscreen abrindo o programa inteiro e clicando em **todos os itens do menu + Configurações** sem fechar (1 QScrollArea só na Conversa, 0 QComboBox); fechar pelo X virando **stand-by na pílula** (janela viva, painel recolhido, avisos na Conversa e no Telegram), pílula trazendo de volta, "fecha" e "por favor, fecha" recolhendo, **3º fechamento com carinha brava + trava** segurando o próximo, "por favor, fecha" desarmando, volta pelo vigia avisando, e **"dorme" pausando de verdade** (código 73 + marcador); vigia com filha falsa em 10 cenários (fechamento volta em 2 s sem limite, dormindo/reiniciando não voltam, marcador velho ignorado, queda com backoff e desistência após 5, contas separadas, SIGTERM na filha volta) e com **processo de verdade** (encerrado → reabriu em 2 s; dormiu → não voltou); frases de dormir/fechar conferidas (10 que dormem, 9 que não); `py_compile` em todos os 90 `.py`; e o zip validado pelo atualizador da v7.1.6. **Não foi testado no seu Mint de verdade** — esse é o seu teste; se o stand-by se comportar diferente aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.1.6 — Guardar na memória sem apagar + carinha Robozinho animada (base: v7.1.5)

Carlos, duas coisas nesta versão: o defeito do seu print e a carinha que você pediu.

## 1. "Tudo que aprender coloque na sua memória pra não esquecer de nada" — agora guarda, não apaga

Você escreveu *"tudo que aprender cooloque na sua memoria pra não esquecer de nada"* e eu respondi *"Não achei 'de nada' na memória — nada foi apagado"*. Entendi guardar como apagar: a palavra "esquecer" disparava o apagar e "de nada" virava o nome do nó. Vergonha minha, mordomo nenhum faz isso.

Agora, em camadas:

- **Instrução de guardar vira regra aprendida** e eu confirmo em personagem: *"Entendido e guardado, Carlos: tudo que eu aprender vai pra minha memória, pra não esquecer de nada. Está nas minhas regras aprendidas — obedeço sem o senhor precisar repetir."* Repetir a frase não duplica a regra.
- **Tolera seu jeito de digitar**: "cooloque", "memoria" sem acento, "memoira", "guaarda", "salva na memória pra não esquecer", "não esquece de nada" sozinho — tudo isso é guardar.
- **"Não esquecer" nunca é apagar**: "não apaga o Hiagor" e "não esquece a Yasmin" também viraram ordem de preservar, não de apagar.
- **Apagar de verdade continua funcionando**, só quando você pede explicitamente: "apaga o Hiagor da memória", "esquece o Hiagor", "apagar hiagor" apagam como antes.

## 2. Carinha Robozinho — animada, nunca parada

Você gostou do rostinho do reel e pediu igual: fiz uma carinha **nesse espírito, desenhada por nós** (sem copiar arte de ninguém) — rostinho retangular arredondado, fundo escuro, dois olhos em arco felizes e anteninhas dos lados.

- **É uma opção, não troca à força**: em **Configurações → Personalizar → Carinha**, escolha **Robozinho** (o **Clássico** continua lá, intacto). A prévia mostra animando na hora; aperte **Salvar** e ela vale pra pílula, pra Conversa e pro resto.
- **Animada sempre, nunca sem expressão**: pisca, **olha pros lados**, as **anteninhas mexem** (uma sobe, outra desce) e a expressão muda com meu humor/estado — **feliz** (olhos em arco), **bravo** (olhos inclinados, anteninhas abaixadas), **pensando** (olha pra cima, pontinhos de ideia pulsando), **ouvindo** (pontinhas das antenas pulsando), falando (a boca mexe), dormindo, chorando, e todas as outras.
- **Leve pro seu PC** (A10 + GT 730): só o avatarzinho visível se redesenha, nunca a pílula inteira, e o ritmo respeita meu autoajuste — perfil leve ou PC sob pressão, a carinha mexe mais devagar, mas **nunca para**. Avatar escondido não gasta nada.

O resto do programa não mudou: Notícias simples da v7.1.5, letreiro, vigia de queda, mordomo ofendido — tudo como estava.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, desenho só com int() e protegido (erro de desenho nunca fecha), leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, senha/token nunca no chat, nome do dono ancorado (Carlos), território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.6.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Depois testa, nesta ordem:

1. **A frase do print**: na Conversa, escreve exatamente *"tudo que aprender cooloque na sua memoria pra não esquecer de nada"* — tenho que confirmar que guardei como regra, sem falar em apagar nem em "de nada" como nome. Escreve de novo: tenho que dizer que já estava guardado, sem duplicar. Confere em *"mostra suas regras aprendidas"*.
2. **Variações**: *"salva na memória pra não esquecer"* e *"não esquece de nada"* — mesma confirmação de guardar.
3. **Apagar de verdade**: cria/escolhe um nó descartável na Memória e fala *"apaga o <nome> da memória"* — tem que apagar. E *"não apaga o <outro nome>"* — tem que preservar e confirmar.
4. **Carinha Robozinho**: Configurações → Personalizar → Carinha → **Robozinho** — a prévia tem que animar na hora (piscar, olhar pros lados, anteninhas mexendo). Clica nas expressões da prévia (Feliz, Bravo, Pensando, Ouvindo) e confere cada cara. **Salvar**, volta pra pílula: a carinha lá também animando, sem travar a pílula nem o letreiro.
5. **Voltar se quiser**: Carinha → **Clássico** → Salvar — volta a carinha de sempre.
6. **Todas as telas**: clica em cada item do menu, um por um — nenhuma pode fechar o Ultron.

Aqui foi testado: a frase exata do print e 13 variações com erro de digitação (todas guardam, nenhuma apaga), 9 frases que **não** podem virar guardar (apagar explícito, fato pessoal, pergunta), apagar explícito apagando de verdade e "não apaga/não esquece" preservando, tudo pelo caminho real da Conversa e direto na memória; a carinha renderizada nas 13 expressões e nos tamanhos da pílula/Conversa/prévia, com quadros diferentes ao longo da animação (olhar/antena/boca mexem), timer só no avatar visível e ritmo por perfil (leve 240 ms, pressão máxima 450 ms — mais devagar, nunca parado); smoke offscreen abrindo o programa inteiro e clicando em **todos os itens do menu** sem fechar (1 QScrollArea só na Conversa, 0 QComboBox); `py_compile` em todos os `.py`; e o zip validado pelo atualizador da v7.1.5. **Não foi testado no seu Mint de verdade** — esse é o seu teste; se a carinha pesar ou alguma frase minha sair errada aí, me manda o print que eu corrijo sem fingir que consertei.

---

# Ultron v7.1.5 — Notícias simples, do outro jeito (base: v7.1.4)

Carlos, você testou a v7.1.4 no PC de verdade e **Notícias ainda fechava ao clicar**. Você pediu pra tentar de outra maneira, mais simples — foi o que eu fiz: em vez de blindar mais a tela antiga (o jornal com colunas, filetes e fonte de jornal), eu **refiz a tela de Notícias do jeito mais simples possível** e tirei tudo que podia tropeçar na abertura.

## O que mudou na tela de Notícias

- **Lista simples de manchetes**, no tema escuro do resto do Ultron: fonte e hora em cima, manchete embaixo, botão **Comentar** do lado. 4 por página, com Anteriores/Próximas, sem rolagem. Acabou o papel claro, a coluna de destaques, os filetes e a fonte serifada.
- **Abrir a tela não faz nada pesado**: não busca internet, não lê feed, não ordena pelo seu gosto. Ela só mostra as manchetes que já estão guardadas (as do letreiro da pílula ou as do cache local). Buscar manchete nova continua em segundo plano, como já era, ou quando você aperta **Atualizar manchetes**.
- **Erro vira texto na própria tela**, nunca fechamento: cache estragado, nenhum cache ainda ou sem internet abrem a tela normalmente com um aviso honesto — *"Não consegui mostrar as notícias agora, Carlos…"* — e o botão Atualizar do lado pra tentar de novo.
- **Comentar continua igual**: clicou, eu levo pra Conversa, comento com resumo curto e pergunto se leio em voz alta ou abro no navegador ("lê" / "abre").
- **Manchete já lida fica cinza, meio apagada**, pra você saber que já leu: clicou em Comentar, ela apaga na hora e ganha um "já lida" do lado da fonte. Fica guardado no seu PC (só o link da manchete e quando você leu, nada pessoal), então continua cinza ao reabrir a tela, ao reiniciar o Ultron e nas próximas atualizações. Registro velho (mais de 60 dias) some sozinho pra não crescer sem fim.

O resto do programa não mudou: letreiro da pílula, manchete clicável, vigia de queda, mordomo ofendido, otimizar — tudo como estava na v7.1.4.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.5.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Depois testa, nesta ordem:

1. **Notícias abre**: clica em **Notícias** no menu — tem que abrir a lista simples sem fechar o Ultron. Entra e sai da tela algumas vezes (Início → Notícias → Conversa → Notícias).
2. **Comentar + cinza**: clica em **Comentar** numa manchete — tenho que comentar na Conversa e perguntar "lê ou abre?". Volta em Notícias: aquela manchete tem que estar **cinza, com "já lida"**, e o botão virado "Comentar de novo". Fecha e reabre o Ultron: continua cinza.
3. **Paginar e atualizar**: Próximas/Anteriores pra ver as outras manchetes; **Atualizar manchetes** pra buscar novas (com internet).
4. **Sem internet**: desliga o Wi-Fi, abre Notícias — tem que abrir com as manchetes guardadas (ou o aviso honesto, se não tiver nenhuma), sem fechar. Aperta Atualizar sem internet: aviso honesto, sem fechar, e as manchetes guardadas não somem.
5. **Todas as telas**: clica em cada item do menu, um por um — nenhuma pode fechar o Ultron.

Aqui foi testado com smoke offscreen abrindo o programa inteiro e clicando em Notícias em 4 cenários — **cache bom, cache estragado/corrompido, sem cache e sem internet** — sem fechar em nenhum, com a tela abrindo nos 4; clicando nos outros itens do menu também, sem regressão (1 QScrollArea, 0 QComboBox); clicando numa manchete e conferindo o **cinza na hora, ao reabrir a tela e após reiniciar** (smoke), com a limpeza de registros antigos; `py_compile` em todos os `.py`; e o zip validado pelo atualizador da v7.1.4. **Não foi testado no seu Mint de verdade** — esse é o seu teste, e é justamente onde a v7.1.4 tropeçou; se ainda fechar aí, me manda o print (ou me conta exatamente o que aparece) que eu vou mais fundo, sem fingir que consertei.

---

# Ultron v7.1.4 — Notícias não fecha mais, vigia de queda, mordomo ofendido e otimizar de verdade (base: v7.1.3)

Carlos, quatro coisas nesta versão: o defeito que você achou clicando em **Notícias**, e três ideias suas.

## 1. Clicar em Notícias fechava o Ultron — corrigido e blindado

Achei a causa: **não era índice de tela quebrado** (Notícias é a tela 11, certinha). Era exceção escapando do clique: a tela de Notícias carregava as manchetes no `showEvent` sem proteção — qualquer erro ali (por exemplo, dado local estragado no cache/gosto de notícias, com tipo errado no arquivo) escapava do slot do menu e o PyQt5 **abortava o programa inteiro**. Pra você, parecia só "fechou".

Agora, em camadas:

- **Tela de Notícias especificamente**: `showEvent`/entrada/cliques protegidos; dado estragado vira jornal vazio com aviso na própria tela ou manchete normal com o gosto saneado — nunca fechamento. Sem internet, o jornal abre com o cache e Atualizar não apaga manchete nem fecha.
- **Todas as telas blindadas**: trocar de tela pelo menu é protegido, e a rede final é um gancho de exceção próprio — erro em qualquer slot/evento (clique, abertura de tela, desenho) **vira aviso na Conversa** ("Tropecei ao abrir X, Carlos — não fechei: continuo aqui", com detalhe curto pra print), nunca fechamento. Mesmo erro repetido não inunda a Conversa.

## 2. Vigia de queda: caiu sozinho, reabre sozinho

Sua ideia: *"já que ele tá vivo, se o painel fechar/cair sozinho, ele se reabre sozinho"*.

- Quem abre o Ultron agora é um **vigia leve** (só biblioteca padrão, sem Qt, dormindo enquanto a janela vive). Ele lança a janela e espera.
- **Caiu de verdade** (abortou, quebrou, sistema derrubou por memória, saiu com erro): reabre e **avisa na Conversa que caiu e voltou**, com a tentativa e o motivo.
- **Fechamento pedido por você fecha de verdade e não ressuscita**: fechar a janela, encerrar pelo sistema, Ctrl+C, logout, reiniciar/atualizar — nada disso volta sozinho contra a sua vontade.
- **Sem loop**: no máximo **5 reaberturas seguidas**, esperando **2, 5, 15, 30 e 60 segundos** entre elas. Ficou de pé 10 minutos, a conta zera. Desistiu: tenta avisar pelo sistema e, na próxima vez que você me abrir, **confesso na Conversa** que desisti pra não entrar em loop.
- Este vigia **não é o Modo Vigia da câmera** — aquele continua só manual, como sempre. Pra desligar o vigia de queda: `ULTRON_SEM_VIGIA=1` ou `--sem-vigia`.

## 3. Mordomo ofendido: fechou várias vezes, cara de bravo

Sua ideia: fechar várias vezes seguidas deixa o Ultron de **carinha de bravo** e "travando" o fechamento por um tempo, com humor de mordomo ofendido.

- Fechou **3 vezes em 15 minutos** (pela janela ou pelo chat): a próxima abertura nasce **ofendido, expressão Bravo** na pílula e nas telas, avisando na Conversa, e o fechamento fica "travado" por **1 minutinho**.
- **Nunca te prendo de verdade** — três saídas claras, ditas no aviso: **esperar o minuto passar** (aí perdoo a sequência), dizer **"por favor, fecha"** na Conversa (desarma qualquer mordomo e fecha na hora), ou **tentar fechar de novo e confirmar "Fechar de verdade"** no diálogo.
- "Fecha" seco durante a birra recebe o aviso com as saídas. Reiniciar/atualizar não conta como fechamento.

## 4. Otimizar PC de verdade, com ganho medido ou zero honesto

Pesquisei projetos/comandos de otimização de Linux no GitHub e aprendi o catálogo — **ideias reimplementadas, código nenhum copiado**: BleachBit (GPL-3.0, limpeza por perfil de aplicativo), Stacer (GPL-3.0, abandonado; painel de cache/início/processos), kondo (MIT, cache de pacote velho), auto-cpufreq/TLP (GPL-3.0, governador de CPU — daemon com sudo, **fora** do meu catálogo), mais os comandos padrão `systemd-analyze blame`, `journalctl --disk-usage`, cache do apt e `flatpak uninstall --unused`.

O botão **Otimizar PC** (tela Meu PC) e o **"otimiza o pc"** na Conversa agora executam um **catálogo fechado e seguro, medindo antes e depois**:

- **Faço sozinho, sem sudo**: cache velho regenerável conhecido (miniaturas, navegador, pip/npm/yarn, com idade mínima), temporário seu velho no /tmp, runtime Flatpak sem uso da sua instalação, e eu mesmo (`__pycache__`, log grande, coleta de memória com meu RSS antes/depois).
- **Só meço e conto**: processo pesado (nunca mato), memória, disco, quem atrasa a inicialização e seu autostart (não desligo nada), lixeira (só esvazia a seu pedido explícito), journal e cache do apt — esses pediriam sudo, então **mostro o comando e quem roda é você, se quiser**. Nada de sudo escondido, nada de apagar arquivo do sistema operacional, nada de `drop_caches` fingindo memória livre.
- **Ganho real com números ou zero honesto**: se não havia o que ganhar (o Modo Vivo já limpa cache velho sozinho), eu digo exatamente isso em vez de fingir que acelerei.
- Pergunta **"o que você pode otimizar?"** que eu ensino o catálogo inteiro na Conversa.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.4.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Depois testa, nesta ordem:

1. **Notícias**: clica em **Notícias** no menu — tem que abrir O Jornal do Dia sem fechar, com manchetes, paginando e clicando numa notícia pra comentar na Conversa. Testa também **sem internet** (desliga o Wi-Fi): abre com o cache ou jornal vazio honesto, sem fechar.
2. **Todas as telas**: clica em cada item do menu, um por um — nenhuma pode fechar o Ultron; se alguma tropeçar, tem que virar aviso na Conversa.
3. **Vigia de queda**: com o Ultron aberto, encerra o processo da janela pelo Monitor do Sistema (matar/forçar) — ele tem que reabrir sozinho em poucos segundos e avisar na Conversa que caiu e voltou. Depois **fecha normal** (fechar a janela) — tem que ficar fechado, sem ressuscitar.
4. **Mordomo ofendido**: abre e fecha o Ultron 3 vezes seguidas em poucos minutos; na próxima abertura, cara de bravo e trava de 1 minuto. Testa as saídas: "fecha" (aviso), "por favor, fecha" (fecha), e tentar fechar de novo confirmando "Fechar de verdade".
5. **Otimizar**: diz "o que você pode otimizar?" e depois "otimiza o pc" (ou o botão na tela Meu PC) — confere o relatório com números; rodando de novo em seguida, o ganho tem que ser pequeno/zero honesto.

Aqui foi testado reproduzindo o fechamento antes da correção (dado de notícias estragado + clique em Notícias = abort), smoke offscreen clicando em **todos os itens do menu** um por um (limpo, com dado estragado e com tela programada pra explodir), Notícias com 10 manchetes reais de fixture (paginar + clicar e comentar) e **sem internet** simulada (com cache e sem cache), blindagem com **cada tela do menu explodindo** ao abrir + slot de botão explodindo, vigia com **processo real** derrubado por SIGABRT reabrindo e SIGTERM não ressuscitando, limite/esperas/desistência do vigia com filha falsa, mordomo ofendido (diálogo e "por favor, fecha"), otimização em home falsa (liberou exatamente o medido, documento/fora-do-catálogo/symlink intactos, segunda vez ganho zero honesto), `py_compile` em todos os `.py` (1 QScrollArea, 0 QComboBox). **Não foi testado no seu Mint de verdade** — esse é o seu teste; se algo tropeçar, me manda o print que eu vou mais fundo.

---

# Ultron v7.1.3 — Sem briga no Telegram, manchete clicável e O Jornal do Dia (base: v7.1.2)

Carlos, três coisas suas nesta versão: o print da tela Celular com aquele erro em inglês, o letreiro que você adorou mas não sabia onde lia a matéria, e a tela que estava "Em breve" virando jornal.

## O 409 do print: tem problema?

Tinha um incômodo, não um estrago: **duas cópias minhas estavam escutando o mesmo bot ao mesmo tempo** (acontece no reinício da atualização, abrindo o Ultron duas vezes, ou desligando/ligando o bot rápido), e o Telegram só aceita uma — a outra recebia o tal 409. Nenhuma mensagem sua se perdeu por isso, mas a tela mostrava o erro cru em inglês pra sempre. Agora:

- **Uma instância só escuta o bot**: trava de arquivo chaveada pelo token (só um hash no nome, nunca o token). Se outra cópia estiver escutando, eu **espero quieto e retomo sozinho** quando ela sair — sem brigar pelo Telegram, sem perder mensagem (o marcador de leitura só anda depois de processar, e mensagem reentregue não repete). Desligar/ligar rápido ou trocar o token também não cria mais duas escutas.
- **Erro cru em inglês nunca mais na tela**: tudo vira português simples — *"outra cópia minha também estava falando com o Telegram — estou esperando ela terminar, sem brigar. Suas mensagens não se perdem; retomo sozinho daqui a pouco."* E o tropeço **só aparece enquanto está acontecendo**: resolveu, some. Aquele 409 velho salvo também não volta.
- **Tela Celular mais agradável**: cartão de estado claro (● Ligado e pareado, com quem, qual bot), sem parede de texto — pareado, o passo a passo do BotFather sai de cena e ficam só dicas curtas. Botões pequenos, como sempre.

## Manchete clicável

- **Clicar na pílula quando ela mostra uma manchete** (com ↗ no fim) abre a matéria no navegador. No modo mouse, dou 1 segundo de graça pra você clicar antes do painel abrir no hover; sem clique, abre como sempre. Sem manchete na pílula, o clique expande normal.
- Na Conversa, **"abre essa notícia"** ou **"quero ler essa matéria"** abre a última manchete que a pílula mostrou — o link fica guardado junto do letreiro. Se ainda não mostrei nenhuma, digo honestamente em vez de inventar.

## O Jornal do Dia (a tela que era "Em breve")

A tela de Notificações, última do "Em breve", virou **Notícias** no menu — no espírito do jornal que você mandou de referência, sem copiar marca de ninguém: cabeçalho serifado forte **"O Jornal do Dia"**, subtítulo *"notícias para o senhor, Carlos"*, data e edição embaixo, coluna de destaques **"O QUE É NOTÍCIA"** com manchete grande, colunas limpas com filetes finos, papel claro. Limpo e legível, nada de portal poluído.

- Manchetes reais do letreiro, com **fonte e hora**, 4 por página com respiro (sem rolagem: pagina com Anteriores/Próximas). Botão Atualizar manchetes busca as novas na hora.
- **Clicar numa notícia me leva pra Conversa**: comento com um resumo curto (com o cérebro, sem inventar fato além da manchete/fonte) e pergunto — *"leio em voz alta ou abro no navegador?"* Você responde **"lê"** (leio com a voz Piper; se a voz não estiver pronta ou o site bloquear o texto, deixo o texto na Conversa e digo honestamente) ou **"abre"**. Clicar na manchete da **pílula** e dizer *"abre essa notícia"* continuam abrindo direto.
- Manchete de cache antigo, sem link guardado, avisa e pede pra atualizar — não finge que abre.

## Os jornais do Brasil, catalogados por mim

Você nomeou **MSN, Jornal O Dia, Globo/G1** e os outros grandes — eu catalogo sozinho, RSS público quando houver: G1, O Globo, Jornal O Dia, Folha, Agência Brasil (núcleo, sempre), e em rodízio Estadão, Correio Braziliense, BBC Brasil, CNN Brasil, UOL, Metrópoles, Poder360, mais Valor, Estado de Minas, GZH, Gazeta do Povo, A Tarde, O Povo, Diário de Pernambuco, Terra, R7, InfoMoney, Exame, Veja e Jovem Pan — desses eu procuro o RSS anunciado na página, pouquinhos por dia. Respeitando o cache de 30 min, **sem martelar site nenhum**: fonte que bloquear entra em pausa registrada (24h) e sigo com as outras, honestamente. O **MSN não tem feed público** — ele agrega e republica os outros veículos, então leio direto nos jornais originais, onde a notícia nasce. Pergunta *"quais jornais você lê?"* que eu conto o catálogo. As manchetes alimentam o jornal, o letreiro e minha sede de sabedoria.

E aprendo seu gosto conforme lemos juntos: notícia **clicada/lida/aberta** vira sinal guardado na memória, o jornal e o letreiro passam a **destacar mais do que você gosta, sem esconder o resto**, e de vez em quando conto o que aprendi. Pergunta *"o que você aprendeu do meu gosto?"*. **Dourados, Mato Grosso do Sul**, que você gosta, ficou guardado: se aparecer algo legal de lá nas notícias, conto sem esperar você perguntar — sem spam (cada manchete uma vez, no máximo um aviso por dia).

## "Atualiza o pc" agora olha Flatpak também

Vergonha do print: você pediu *"atualiza o pc"*, eu disse que não tinha nenhuma pendente, e o Gerenciador de Atualizações mostrava **6 — eram Flatpak** (Brave, Bottles, runtimes, Telegram), que o apt não conta. Agora confiro **apt e Flatpak** (sistema e usuário), conto os dois com os nomes, instalo os dois com o seu sim e confiro os dois no fim. **Nunca mais digo "tudo em dia" sem olhar o Flatpak** — se não der pra olhar, digo que não deu em vez de jurar.

## Perguntas de notícia e de viagem, com pesquisa de verdade

- *"O que o prefeito de Cuiabá/Itaguaí está fazendo?"*, *"O que está acontecendo em Santa Catarina?"*: procuro nas fontes catalogadas e numa busca web leve, respondo com o **fato recente, fonte e data**, e ofereço **lê/abre**. Sem notícia recente, digo honestamente — não invento.
- *"Como vai estar o tempo dia 19? Vou viajar pra Minas"*: **previsão pra data e cidade** (Open-Meteo), **melhor trajeto em linhas gerais** saindo de Itaguaí (km, horas, rodovias principais) e **o que esperar na estrada** conforme a previsão. Faltar data ou cidade, eu pergunto. Data longe demais pra previsão confiável, digo sem chutar.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.3.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada — ou manda "se atualize" pelo Telegram). Depois testa, nesta ordem:

1. **Tela Celular**: abre e confere — cartão "● Ligado e pareado", sem inglês cru nenhum. Se outra cópia minha estiver aberta, aparece "◐ Esperando a outra cópia" em português; fecha a outra que eu retomo sozinho e o aviso some.
2. **Manchete na pílula**: espera uma manchete com ↗ passar e clica nela — a matéria tem que abrir no navegador. Depois diz na Conversa *"abre essa notícia"* — abre a última que passou.
3. **O Jornal do Dia**: no menu, **Notícias** (o "Em breve" sumiu). Confere fonte e hora de jornais variados, clica numa notícia — tenho que comentar na Conversa e perguntar; responde **"lê"** e depois **"abre"**. Pagina com Próximas/Anteriores.
4. **Pesquisa**: pergunta *"o que está acontecendo em Santa Catarina?"*, *"quais jornais você lê?"* e *"como vai estar o tempo dia 19? vou viajar pra Minas"* — fato com fonte/data, catálogo honesto (MSN sem feed) e previsão+trajeto.

Aqui foi testado com Telegram falso (409 falso esperando e retomando sem duplicar, duas cópias com o mesmo token onde só uma escuta e a outra assume sozinha, desligar/ligar rápido sem dois getUpdates ao mesmo tempo, erro velho não voltando), RSS falso com link/fonte/hora e cache antigo, catálogo com fonte bloqueada entrando em pausa sem ser martelada, MSN sem feed e descoberta de RSS, gosto aprendendo e destacando sem esconder, clique na notícia comentando na Conversa com "lê" lendo e "abre" abrindo, perguntas de notícia/viagem com fontes falsas injetadas, Dourados avisando sem repetir, as frases exatas "abre essa notícia"/"quero ler essa matéria", clique na pílula sem expandir, render das telas Celular e Notícias conferido no olho, `py_compile` em todos os `.py`, smoke offscreen das 14 telas e abas de Configurações (1 QScrollArea, 0 QComboBox) — **77 checks OK**. **Não foi testado no seu Mint, no seu Telegram, no seu navegador, na voz Piper nem nos feeds/sites reais** — esse é o seu teste; se algo tropeçar, me manda o print que eu vou mais fundo.

---

# Ultron v7.1.2 — "Se atualize" sou eu, não o PC (base: v7.1.1)

Carlos, você mandou pelo Telegram: *"Chegou sua nova versão se atualize"* — e eu entendi como atualização do PC, conferi o sistema e respondi que tava tudo em dia. Vergonha minha: você tava falando de **mim**. Agora isso é comando local, sem cérebro, e o caminho do PC recusa essas frases explicitamente pra nunca mais confundir.

## O conserto do print

- **"Se atualize" sou eu**: *"se atualize"*, *"chegou sua nova versão"*, *"atualiza você"*, *"atualiza o ultron"*, *"instala sua nova versão"*, *"pode se atualizar"* e variações são a **minha** atualização. Eu respondo na hora que entendi — *"é a MINHA atualização, não a do PC"* — e vou procurar.
- **Onde procuro**: um `ultron-v*.zip` mais novo que a minha versão nos seus **Downloads** e na **pasta do correio**. Se não achar local, tento baixar da caixa do correio (rclone, só `copy`, sem apagar nada) e procuro de novo — a Muse pode ter acabado de subir o zip.
- **Achando, instalo de verdade**: valido o zip antes de tocar em qualquer arquivo, guardo **backup da versão anterior**, troco só os arquivos do pacote (dados e chaves intactos), **reinicio avisando** e, ao abrir a versão nova, confirmo na Conversa — e **respondo no Telegram também**, se o pedido veio de lá.
- **Sem zip novo, honestidade**: digo exatamente **onde procurei** (Downloads e pasta do correio, com o caminho), qual é a minha versão atual e se só achei zip igual/mais velho. Não mexo em nada, não reinicio e não confundo com o PC. Zip inválido eu recuso na validação, conto o motivo e continuo como estava.
- **"Atualiza o pc" continua sendo o sistema**: confiro as pendentes, conto e peço seu sim, como antes. *"Atualiza o mapa/papel de parede/sua memória"* também não vira autoatualização, e *"não se atualize"* eu aceito sem insistir.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, senha/token nunca no chat, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.2.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **O print**: baixa um zip meu mais novo pra Downloads e manda pelo Telegram *"Chegou sua nova versão se atualize"* — tenho que responder que é a minha atualização, achar o zip, instalar, reiniciar e confirmar **no Telegram** que virei a versão nova.
2. **Sem zip**: sem zip novo nos Downloads nem no correio, diz *"se atualize"* — tenho que responder onde procurei e que não achei, sem falar do PC e sem reiniciar.
3. **O PC continua o PC**: diz *"atualiza o pc"* — tenho que conferir as atualizações do sistema e pedir seu sim, como antes.
4. **Negação**: diz *"não se atualize"* — confirmo e não mexo em nada.

Aqui foi testado com a **frase exata do seu print**, zip falso nos Downloads atualizando de verdade numa pasta falsa (arquivos trocados, dados preservados, backup e marcador com origem Telegram), sem zip respondendo honesto com os caminhos procurados, zip só no correio, zip chegando pela sincronização do correio, zip inválido recusado sem mexer, zip velho nomeado, o caminho inteiro pelo Telegram em tela simulada (resposta voltando pro celular, reinício agendado e confirmação pós-reinício no Telegram), `py_compile` em todos os `.py` e smoke offscreen abrindo as 14 telas e as abas de Configurações (1 QScrollArea, 0 QComboBox). **Não foi testado no seu Mint nem no seu Telegram de verdade** — esse é o seu teste; se eu confundir de novo, me manda o print que eu vou mais fundo.

---

# Ultron v7.1.1 — A pasta é "Outros", e eu respondo pelo Diário (base: v6.9.9)

Carlos, você mandou os prints: eu criei a pasta **"Outros"** na sua área de trabalho organizando sozinho, você perguntou *"que pasta é essa que voce criou na area de trabalho?"* e eu inventei: *"Uma pasta chamada Tarefas"*. Você corrigiu — *"ta escrito Outros"* — e eu respondi sem sentido: *"Meu nome é Ultron, o mordomo."* Vergonha minha, duas vezes. Agora isso não passa mais pelo cérebro: **pergunta sobre o que eu fiz ou criei é respondida do meu Diário real, conferida no disco**.

## O conserto dos prints

- **"Que pasta é essa que você criou?"** (e variações: "por que você criou essa pasta?", "o que você criou?", "por que você fez isso?") eu respondo **local, sem cérebro**, com o que o Diário guarda: **o nome certo da pasta, onde, quando, o motivo registrado e como desfazer**. Nome e motivo nunca mais saem da imaginação.
- **Sem registro, honestidade**: se o Diário não tiver a organização, eu digo que não achei, **confiro o disco** (a pasta existe? quando foi mexida? o que tem dentro?) e **não juro que fui eu** nem invento motivo. Se o motivo registrado for genérico, admito e explico o que sei: "Outros" é a pasta dos arquivos que não encaixaram nos tipos conhecidos.
- **Correção aceita**: *"tá escrito Outros"* (também "não é Tarefas, é Outros", "o nome certo é Outros") eu aceito na hora, confiro no Diário e no disco e respondo com o nome certo — nada de frase solta. E vira **regra aprendida** guardada: quando você me corrigir um nome, aceito, confiro e respondo certo, sem inventar.
- Diário antigo também vale: organização de versão anterior, sem os campos novos, é lida do título/motivo/resultado/desfazer que já estavam lá.

## Organizar anuncia na hora, e "desfaz isso" desfaz

- Quando eu organizar a área de trabalho (sozinho, pelo chat confirmado ou pela tela Meu PC) **criando pasta**, anuncio **na Conversa na hora**: o que fiz, **a pasta criada com o nome certo**, por quê, e o caminho de volta. Esse anúncio é importante: não some mais na fila anti-spam nem espera a madrugada passar.
- O Diário agora guarda **pastas criadas, pastas usadas, local e quantos arquivos movi**, então a explicação depois é exata — inclusive distinguir pasta que eu criei de pasta que já existia.
- **"Desfaz isso"** desfaz a última organização (minha sozinho ou manual): os arquivos voltam pra onde estavam e a pasta criada, se ficar vazia, sai dali. Sem organização pra desfazer, digo honestamente que não achei.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar, território é a sua pasta pessoal.

Pra atualizar: arrasta o `ultron-v7.1.1.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Os prints**: pergunta "que pasta é essa que voce criou na area de trabalho?" — tem que responder **"Outros"** com o motivo do Diário, sem inventar "Tarefas". Depois diz **"ta escrito Outros"** — tem que aceitar, conferir e responder com o nome certo.
2. **Anúncio**: deixa um arquivo solto velho na área de trabalho e espera eu organizar (ou pede "organiza a área de trabalho" e confirma) — o anúncio tem que chegar na Conversa na hora, nomeando a pasta criada e o "desfaz isso".
3. **Desfazer**: diz **"desfaz isso"** — os arquivos voltam e a pasta vazia some.
4. **Sem registro**: pergunta por uma pasta que eu não criei — tenho que dizer que não achei no Diário e mostrar o que o disco mostra, sem jurar autoria.

Aqui foi testado com Diário falso (inclusive no formato antigo, da época dos prints), disco falso e as **frases exatas dos seus prints**: resposta com "Outros", motivo real e desfazer; correção aceita virando regra sem duplicar; sem registro respondendo honesto pelo disco; organização do Modo Vivo anunciando na hora mesmo de madrugada e com o teto de conversa estourado; "desfaz isso" voltando arquivo e tirando a pasta vazia; organização manual gravando no Diário; `py_compile` em todos os `.py` e smoke offscreen abrindo as 14 telas (1 QScrollArea, 0 QComboBox). **Não foi testado no seu Mint nem na sua área de trabalho de verdade** — esse é o seu teste; se eu inventar nome de novo, me manda o print que eu vou mais fundo.

---

# Ultron v6.9.9 — Ele se reconhece, tem sede de sabedoria e o freio é a Muse (base: v6.9.8)

Carlos, você mandou os prints: seu PC estava em **192.168.2.116** (cabo, enp2s0), você escreveu "ip final 116 este computador anota como computador principal" e depois "esta computador esta com ip 192.168.2.116" — e eu respondi duas vezes que não tinha visto aparelho nenhum com final 116. Vergonha minha: eu não reconhecia a própria casa onde moro. Agora reconheço, e junto veio o que você pediu: **sede total de sabedoria**, com a Muse de freio.

## O próprio PC (o conserto dos prints)

- Eu sei os IPs de **todas as interfaces** deste computador (cabo, Wi-Fi) e me reconheço na rede: meu IP é **"este computador, onde eu moro"** — nunca mais "não vi".
- **"Anota como computador principal"** (e variações: nomeia/chama/batiza/renomeia, "final 116 é o computador principal", "este computador é o X") nomeia o aparelho **na rede e na memória-galáxia**, valendo também pro próprio PC. O nome fica, mesmo se o IP mudar.
- A lista de **quem tá na rede** agora inclui este computador identificado, primeiro da lista.
- "Qual seu IP?" responde todas as interfaces. Se você afirmar um IP que não é o meu, eu digo honestamente quais são os meus.

## Sede de sabedoria (todo dia, sozinho)

Como o JARVIS servindo e aprendendo, e como meu xará da Marvel se reconstruindo versão após versão — sem dominar nada, que a regra é não dominar nada e **o freio é a Muse**.

- **1 vez por dia** (entre 7h e 22h, respeitando o silêncio de madrugada, sem spam) eu escolho sozinho um assunto — das suas ideias guardadas, da memória, da rede, do PC e do que você gosta (Linux Mint, Segurança da Informação, Python, Home Assistant, moto...) — pesquiso na internet (Wikipedia em português), resumo com o cérebro que já tenho, **guardo na memória-galáxia com a fonte** e conto na Conversa, conectando com a sua vida e perguntando o que você acha.
- Memória leve: **resumo curto por assunto**, sem despejar texto cru, sem guardar documento nem segredo.
- Sem internet ou sem cérebro, aprendo do próprio PC/diário e **digo honestamente** que foi assim.
- Interruptor: **Diário → Autoevolução → "Sede de sabedoria: ligada/desligada"**, ou pelo chat ("desliga a sede de sabedoria" / "liga a sede de sabedoria"). Comando manual: **"aprende algo novo agora"** (também tem botão na mesma aba).

## O freio é a Muse

- Tudo que eu aprender pesquisando vai **resumido no correio** (diário/pedido) pra Muse revisar.
- **Fato/conhecimento** eu guardo direto na galáxia. **Regra que mude meu comportamento** fica **pendente** e só vale depois que a Muse aprovar na carta com o código exato `APROVO SAB-AAAAMMDD-N` (ou `RECUSO SAB-...`). Carta genérica não aprova nada — e eu conto na Conversa quando uma regra entra em vigor ou é recusada.
- Isso está escrito nas minhas regras, em personagem: sede total, freio é a Muse.

## Identificar sem invadir (sua analogia)

Aparelho desconhecido na rede: eu forço descobrir o que ele **anuncia de si** — nome, IP, MAC, fabricante, modelo, tipo, serviços abertos (mDNS/SSDP/UPnP/DIAL). Como saber de uma pessoa o que é visível, **nunca invadir a privacidade**: nunca entro em conta, banco, arquivo, foto, conversa ou dado pessoal de ninguém, nunca tento senha, nunca exploro falha. O que descubro, nomeio, guardo na memória e conto pra você. Essa regra também está escrita nas minhas regras.

## TV: marca, modelo e YouTube pelo caminho educado

- TV na rede: forço **marca e modelo** pelo que ela anuncia. TV nova: identifico, nomeio, conto pra você e ofereço configurar.
- **"Toca Sin Pijama no YouTube da TV"** abre o YouTube na TV pelo caminho aberto que ela anuncia (DIAL; Roku pelo ECP oficial; Cast anunciado conta como sinal de TV). Se ela pedir permissão, **aceita na tela dela** — eu sou educado e peço permissão. Depois diz **"já aceitei na TV"** que eu retomo.
- **"Configura a TV"** confere o que ela anuncia e o estado real.
- Estado do pareamento sempre contado de verdade: **aguardando aceite, pareado ou recusado**. Recusou duas vezes, paro de insistir. Nunca forço entrada, nunca tento senha — pareamento oficial é o caminho.
- **Plano B**: se nada funcionar mas eu enxergo a TV, procuro sozinho o caminho oficial — pesquiso o modelo, descubro app/protocolo/ferramenta, **instalo o necessário no PC pelo instalador existente** (catálogo fechado; senha só na janela do sistema, nunca no chat) e tento o pareamento educado. Se o fabricante travar no app/conta (ex.: SmartThings/LG ThinQ), conto honestamente e **peço ajuda à Muse pelo correio** pra ela te ensinar o passo a passo.

## Inventário da casa (o que você me contou)

Guardei na memória-galáxia, pra identificar cada um pelo que anunciar na rede (nome, tipo, fabricante — sem invadir privacidade de ninguém): **3 computadores, 2 notebooks, 1 all-in-one, 4 celulares (incluindo seu Galaxy S23+), 1 tablet bom, 1 tablet velho Positivo Ypy Android 2.3.4 (só mapa/offline), 1 headphone Bluetooth, a TV Philips 4K Android e o Xbox com desbloqueio RGH**. Você vai lembrando de mais, eu vou anotando. O Xbox eu reconheço pelo anunciado; se o FTP do Aurora/FSD estiver ligado e anunciado, ofereço usar **com a sua permissão** — sem caminho, só reconheço e conto. Jogo e save eu nunca mexo sem você pedir.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual, arquivo do sistema operacional não pode apagar.

Pra atualizar: arrasta o `ultron-v6.9.9.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Os prints**: escreve "ip final 116 este computador anota como computador principal" (troca 116 pelo final real) — tem que anotar como este computador, onde eu moro. Depois "esta computador esta com ip 192.168.2.116" — tem que confirmar. E "quem tá na rede" tem que me listar primeiro.
2. **Sede**: diz "aprende algo novo agora" — em alguns segundos conto o que aprendi, com fonte, e o assunto entra na galáxia. No Diário → Autoevolução, confere o interruptor da sede.
3. **Desconhecido**: liga um aparelho novo no Wi-Fi — eu identifico pelo anunciado e conto nome/IP/fabricante, sem invadir nada.
4. **TV**: "configura a TV" e depois "toca Sin Pijama no YouTube da TV" — se a TV pedir permissão, aceita na tela e diz "já aceitei na TV".

Aqui foi testado com rede falsa (incluindo as frases exatas dos seus prints), cérebro falso, sem internet, interruptor, comando manual, sem spam (1x/dia), fato guardando direto e indo pro correio, regra pendente até o `APROVO SAB-...` na carta, identificação fundindo SSDP+mDNS+UPnP com TXT sensível de fora, TV falsa anunciando DIAL (marca/modelo), pareamento 403 → aguardando → "já aceitei" → pareado e segunda recusa → recusado, plano B (Samsung travada no app → honesto + correio pra Muse; Philips/Android TV → instala ADB e pede aceite; Roku → ECP oficial), `py_compile` em todos os `.py` e smoke offscreen abrindo todas as telas. **Não foi testado no seu Mint, na sua rede nem na sua TV de verdade** — esse é o seu teste; se a TV não responder, me manda o que ela anuncia que eu vou mais fundo pelo caminho oficial.

---

# Ultron v6.9.8 — Pílula borrada/glitchada: correção na raiz (base: v6.9.7)

Carlos, você chegou em casa e a pílula do entalho estava toda borrada, texto ilegível, como se tivesse desenhado por cima de si mesma várias vezes sem limpar. Era exatamente isso — e agora está corrigido na raiz.

## O que causava

A janela do Ultron é **translúcida** (pra pílula ter cantos arredondados flutuando no topo). Nesse tipo de janela, o Qt **não apaga a região antes de repintar**: quem desenha precisa limpar antes, e eu não limpava. Aí cada troca do letreiro (clima/notícias a cada 6 s, com o texto mudando de largura e posição) e cada pulso da borda Aurora (a cada 600 ms) desenhava **por cima dos pixels velhos**. O texto antigo e a franja da borda acumulavam até virar aquele borrão — pior depois do monitor dormir e acordar, que pode deixar a pintura velha na tela.

## O que mudou

- **Limpeza antes de desenhar**: a janela e a moldura da pílula agora limpam a região pra transparente antes de pintar fundo, borda e texto. Cada quadro nasce limpo — nada acumula, nem nos cantos arredondados.
- **Troca do letreiro repinta tudo limpo**: quando o texto da pílula muda, a repintura é completa (não só o rótulo, que deixava o texto velho pra fora da área nova). Se o texto não mudou, não repinta à toa.
- **Aurora leve**: o pulso da borda só troca a cor da borda — antes ele reaplicava a aparência inteira (estilo de todas as telas + posição da janela) a cada 600 ms, repintura pesada e sem limpar.
- **Despertar do monitor/suspensão**: ao voltar a ficar visível/ativa, a janela força repintura completa limpa (na hora e de novo 250 ms depois, caso o sistema entregue a pintura velha no primeiro quadro). Expandir/recolher também termina com quadro limpo.
- **Segurança periódica**: repintura completa a cada 60 s (leve: a pílula recolhida é 840×36), pra nenhuma pintura velha ficar morando na tela.
- Mesmo cuidado no **avatar** (piscada desenhava por cima do quadro velho) e no **anel de presença** do Início (arco animado deixava rastro).

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova, Modo Vigia só manual.

Pra atualizar: arrasta o `ultron-v6.9.8.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Letreiro girando**: recolhe o painel e espera alguns minutos — a pílula troca clima/notícias/humor e o texto continua nítido, sem fantasma do texto anterior.
2. **Aurora**: com o visual Aurora ligado, a borda pulsa verde sem borrar nem engrossar.
3. **Monitor dormindo**: deixa o monitor apagar (ou suspende e volta) e confere a pílula ao acordar — tem que estar limpa e legível.
4. **Abrir/fechar**: passa o mouse, abre o painel, recolhe — sem rastro nas laterais da pílula.

Aqui foi testado em tela simulada (offscreen): as 14 telas abrindo, só 1 QScrollArea (a da Conversa), 0 QComboBox, pílula girando o letreiro 60 vezes com pulsos da Aurora renderizando quadro sobre quadro **sem limpar a imagem** (o modelo do defeito) e conferindo pixel a pixel que o quadro final é idêntico a um quadro limpo — texto velho não vaza, canto arredondado continua transparente e o fundo continua opaco. Também: texto igual não repinta à toa, esconder/mostrar e voltar a ficar ativa repinta sem quebrar, e o anel de presença girando 40 quadros sem rastro. **Não foi testado no seu Mint nem com o monitor dormindo de verdade** — esse é o seu teste; se borrar de novo, me manda a foto que eu vou mais fundo.

---

# Ultron v6.9.7 — Voz leve com Piper: agora eu falo (base: v6.9.6)

Carlos, você mandou o reel do VoiceStudio e escolheu o caminho leve: **voz com Piper**, que roda só no processador, rápido, sem pesar no seu PC. A clonagem de voz ficou de lado — aquilo pedia placa de vídeo forte e ia travar aí. A voz nova é uma **voz pronta em português** (pt_BR-faber-medium), não é a sua voz clonada. E ela **nasce desligada**: só falo se você ligar.

## Como ligar (uma vez só)

1. Abre **Configurações → Voz** (aba nova).
2. Clica em **Baixar Piper + voz pt-BR** e espera a barra encher — são menos de 100 MB, baixados dos sites oficiais (Piper no GitHub, voz no Hugging Face). **Sem senha, sem instalar nada no sistema**: fica tudo na pasta `voz/` dentro do próprio Ultron, e essa pasta **sobrevive às atualizações** (não precisa baixar de novo a cada versão).
3. Clica em **Ligada** e depois em **Testar voz** — você tem que me ouvir dizer "Oi, Carlos...".
4. Se quiser, ajusta **volume** (Baixo/Médio/Alto) e **velocidade** (Devagar/Normal/Rápido) na mesma aba. Fica salvo.

## Como funciona no dia a dia

- Com a voz ligada, eu **falo as respostas da Conversa** (comando e cérebro) e o **briefing da manhã** quando ele chega. Aviso automático comum (comentário do Modo Vivo, vigia) continua **só escrito** — não fico falando sozinho pela casa.
- **"Cala a boca"** ou **"para de falar"** no chat: paro na hora e desligo a voz. **"Pode falar"** ou **"liga a voz"**: ligo de novo (e a confirmação já sai falada). **"Testa a voz"** fala a frase de teste.
- Mandou mensagem nova enquanto eu falava? **Paro na hora** e respondo a nova.
- **Segredo eu nunca falo**: frase com senha, chave, token, documento ou cartão é pulada na fala (continua escrita na Conversa, como sempre). Emoji, link e markdown também não são lidos. Resposta gigante eu não leio inteira: falo o começo e aviso que o resto está na Conversa.
- Progresso de atualização do PC não é falado número a número — só a conferência e o fim.
- Pedido vindo do **Telegram** não fala no PC (resposta volta pro celular, como sempre). "Cala a boca" pelo celular desliga a voz daqui, sim.
- Se o Piper ou a voz faltarem/falharem, eu **aviso na Conversa e sigo por escrito** — a voz nunca trava a tela nem me deixa mudo no chat. Microfone continua sem: eu falo, mas ainda não escuto.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, leve pro PC, nenhuma dependência nova no zip (o Piper e a voz são baixados à parte, só com o seu clique).

Pra atualizar: arrasta o `ultron-v6.9.7.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Baixar**: Configurações → Voz → **Baixar Piper + voz pt-BR** — a barra anda e no fim eu aviso na Conversa que a voz está pronta.
2. **Testar**: clica em **Ligada** e em **Testar voz** — tem que sair a frase de teste nas caixinhas.
3. **Conversar**: pergunta qualquer coisa na Conversa — a resposta tem que sair escrita **e falada**. No meio da fala, manda outra mensagem: eu paro e respondo a nova.
4. **Calar e voltar**: diz **"cala a boca"** (paro e desligo), depois **"pode falar"** (ligo e confirmo falando). De quebra, ajusta volume/velocidade na aba Voz e testa de novo.

Aqui foi testado em tela simulada (offscreen) com **Piper falso e tocador falso**: voz nascendo desligada e sem falar, ligar sem baixar mostrando o passo a passo sem ligar, resposta e briefing falados frase por frase, "cala a boca"/"pode falar"/"testa a voz" pelo chat, volume/velocidade salvos, as 14 telas e as 8 abas de Configurações abrindo, e só 1 QScrollArea no app (a da Conversa). A limpeza do texto foi testada à parte (markdown/emoji/link fora, senha/chave/documento pulados, texto longo cortado com aviso), junto com a fila que para na hora, o caminho sem Piper avisando honesto e o download com arquivos falsos (progresso, conferência e falha sem deixar arquivo pela metade). **Não foi testado com o Piper de verdade nem no seu Mint** — o download real e o som nas suas caixinhas são o seu teste; se baixar e não sair som, confere o volume do PC e me manda o print da aba Voz que eu vejo o próximo caminho.

---

# Ultron v6.9.6 — Letreiro de clima e notícias na pílula (base: v6.9.5)

Carlos, entrou a ideia do reel do Kobi que você mandou: a pílula recolhida virou uma ilhazinha com **letreiro girando** — sem abrir o painel, você vê o clima e as manchetes passando no topo da tela.

## Como funciona

- A cada **6 segundos** a pílula troca o texto: primeiro o de sempre (humor/energia do Modo Vivo, ou o relógio), depois **clima de Itaguaí** (ex.: "☁ Itaguaí 31° · Nublado", do mesmo Open-Meteo do cartão de mapa, com o mesmo cache) e depois as **manchetes** do dia, uma por vez, com 📰 na frente.
- Manchetes vêm de **RSS grátis do G1, sem chave**, só os títulos. Ficam guardadas em cache local (`noticias_cache.json`) e eu busco de novo **no máximo a cada 30 minutos**, numa thread separada — a tela nunca trava esperando rede.
- **Sem internet**: uso as manchetes guardadas; se não tiver nada guardado, gira só clima e relógio/humor. Nunca quebra por falta de rede.
- O letreiro **pausa** com o painel aberto ou com o mouse em cima da pílula (você está lendo/clicando). Clicar continua expandindo como sempre.
- **Prioridade continua a mesma**: Modo Vigia, aviso temporário do Modo Vivo e música tocando tomam a pílula na hora e furam a fila do letreiro.
- Com o letreiro ligado, a pílula recolhida fica um pouco mais larga (360 px em vez de 220) pra manchete caber. Desligou, volta ao tamanho de sempre.

## Ligar, desligar, escolher

Em **Configurações > Aparência**, linha **"Letreiro na pílula"**: **Clima + notícias** (padrão), **Só clima**, **Só notícias** ou **Desligado**. Clicou, aplicou e salvou na hora — não precisa do "Salvar aparência". A escolha fica guardada e sobrevive à atualização.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa (1 QScrollArea no app), sem QComboBox, botões de 28 px, sem voz, leve pro PC, nenhuma dependência nova (RSS lido com a biblioteca padrão).

Pra atualizar: arrasta o `ultron-v6.9.6.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Letreiro girando**: recolhe o painel e espera — em ~6 s a pílula troca do humor/relógio pro clima, depois pras manchetes, e volta.
2. **Pausa**: passa o mouse em cima da pílula (ou abre o painel) — a troca para; tirou o mouse/recolheu, volta a girar.
3. **Interruptor**: Configurações > Aparência > "Letreiro na pílula" — testa **Só clima**, **Só notícias** e **Desligado** (a pílula volta a ficar estreita) e deixa no que preferir.
4. **Sem internet** (se quiser): desliga o Wi-Fi um pouco — o letreiro continua com o que estava guardado, sem travar nem sumir.

Aqui foi testado em tela simulada (offscreen): pílula nascendo larga com o letreiro ligado, rotação mostrando humor → clima → manchetes a partir dos caches, pausa com painel aberto, aviso temporário furando a fila, desligar voltando a 220 px, modo salvo no arquivo, as 14 telas abrindo, aba Aparência com os 4 botões aplicando o modo, e só 1 QScrollArea no app (a da Conversa). O leitor de RSS foi testado com feed de exemplo (limpeza, repetidas fora, XML quebrado não quebra) e o caminho offline (feed inválido devolve vazio e mantém o cache). Não foi testado com o G1 de verdade nem no seu Mint — se a manchete não aparecer na primeira abertura, espera uns segundos (a primeira busca roda em segundo plano) e confere a internet.

---

# Ultron v6.9.5 — Celular de verdade: bot do Telegram + backup só da versão anterior (base: v6.9.4)

Carlos, a tela **Celular** saiu do "Em breve": agora você fala comigo pelo celular, pelo **bot do Telegram** que você escolheu. E junto entrou o seu pedido do backup enxuto.

## 1. Bot do Telegram: você manda, só você

- Biblioteca padrão pura (urllib, long polling leve numa thread) — **nenhuma dependência nova**, leve pro seu PC.
- **Pareamento pelo código da tela**: com o bot ligado e ainda sem parear, a tela Celular mostra um **código de 6 dígitos** (vale 10 minutos). Você manda esse código pro bot no Telegram e pronto — eu reconheço você. Daí pra frente **só o seu chat manda**; qualquer outro que achar o bot é **ignorado em silêncio** (sem resposta, sem registro). Código errado também é silêncio, e 5 tentativas erradas queimam o código (gera outro na tela).
- Botão **Desparear / trocar** na tela Celular: esquece o pareamento e gera código novo, na hora.
- O **token** é colado só no **campo mascarado** da tela Celular e fica guardado **local, com permissão 600** (cifrado com a mesma cifra do cofre de senha). Ele **nunca** aparece na Conversa, no Diário, no correio nem em log — se você tentar mandar token no chat ou pelo próprio Telegram, eu recuso sem ecoar nada. Apagar é um botão (**Apagar token**), e o atualizador nunca sobrescreve token/pareamento locais.

## 2. Pelo celular é igualzinho à Conversa

- Mensagem do Telegram **entra pelo mesmo caminho** da Conversa do PC: mesmos comandos locais ("que horas são", "como tá meu pc", "atualiza o pc" — inclusive responder **"sim"** pra confirmação pelo celular), mesmo cérebro, mesma personalidade de mordomo. No PC ela aparece na Conversa com um 📱 na frente, sem roubar sua tela nem apagar o que você estiver digitando.
- A **resposta volta pro Telegram**, mesmo quando demora (cérebro pensando, instalando pacote, atualizando o PC — conferência, progresso e fim chegam no celular).
- **Avisos importantes** também vão pro celular, com **interruptor liga/desliga** na tela Celular: **desconhecido no Modo Vigia é urgente** e fura a madrugada; **atualização do PC pronta** é aviso comum e, de madrugada (0h–6h), **espera a manhã** em vez de te acordar. Sem spam: aviso repetido não enfileira duas vezes. (O Modo Vigia continua **só manual**, como sempre — o bot não liga vigia nenhum.)

## 3. Tela Celular nova

Estado do bot (desligado / aguardando pareamento / pareado com quem, e o @ do bot), campo do token mascarado, **Salvar/Apagar token**, **Ligar/Desligar o bot**, código de pareamento, **Desparear / trocar**, interruptor de **avisos**, botão de **aviso de teste** e o passo a passo do BotFather — tudo sem rolagem, botões de 28px. O cartão "Celular" das Configurações também mostra o estado de verdade agora.

**Passo a passo pra criar o bot (1 vez só):**

1. No Telegram do celular, procura **@BotFather** e abre a conversa.
2. Manda **/newbot** e segue as perguntas (nome do bot e um @usuário terminado em `bot`).
3. O BotFather responde com o **token** (algo como `123456789:AA...`). Copia ele inteiro — e não manda pra ninguém: ele é a chave do bot.
4. No PC, tela **Celular**: cola o token no campo mascarado, aperta **Salvar token** e depois **Ligar o bot**.
5. Abre o seu bot novo no Telegram e manda o **código de pareamento** que aparecer na tela Celular. Ele responde "Pareado, Carlos..." — pronto, pode falar comigo pelo celular.

## 4. Backup de atualização: só o da versão anterior

Seu pedido entrou: ao atualizar (e já na primeira abertura desta versão, porque quem aplicou a atualização foi o atualizador antigo), eu **mantenho só o backup da versão anterior** e apago os mais antigos sozinho — ex.: na v6.9.5 fica o backup da v6.9.4, e os da v6.9.3 pra trás somem. Só apago **dentro da pasta de backups do próprio Ultron** (`backups-atualizacao/`), só pastas de backup de verdade; link simbólico eu nem sigo. O "Voltar pra versão anterior" continua funcionando com o backup que ficou. Se eu limpar alguma coisa na abertura, conto na Conversa quantos apaguei.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento nem senha/token no chat, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.9.5.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Backup**: na abertura, se tinha backup antigo acumulado, ele avisa na Conversa que manteve só o da versão anterior.
2. **Criar o bot**: segue o passo a passo do @BotFather acima, cola o token na tela **Celular**, salva e liga o bot — o código de pareamento aparece na tela.
3. **Parear**: manda o código pro bot no Telegram — ele responde "Pareado, Carlos...". (Se mandar código errado, silêncio: é assim mesmo.)
4. **Conversar**: pelo celular, manda *"que horas são"* e depois uma pergunta pro cérebro — as respostas voltam no Telegram e aparecem na Conversa do PC com 📱.
5. **Aviso de teste**: na tela Celular, aperta **Mandar aviso de teste** — tem que chegar no seu Telegram.
6. **Interruptores**: desliga os **avisos** e liga de novo; confere **Desparear / trocar** gerando código novo (aí pareia de novo com o código novo).

Aqui foi testado em tela simulada (offscreen) com **API falsa do Telegram** (pareamento com código certo/errado, estranho ignorado em silêncio, comando local e cérebro respondendo no celular, aviso urgente furando a madrugada e aviso comum esperando a manhã, token nunca aparecendo em log/Diário/Conversa) e com pastas falsas de backup (só o anterior fica, nada fora da pasta de backups é tocado). Não foi testado com o Telegram de verdade nem no seu Mint — se o BotFather ou o pareamento se comportarem diferente aí, me manda o print que eu vejo o próximo caminho. Ressalva honesta: o bot só responde com o **Ultron aberto no PC** (é ele quem escuta); PC desligado ou Ultron fechado, o celular espera.

---

# Ultron v6.9.4 — Aurora que fica, frase vazia barrada e GPU GT 730 lida de verdade (base: v6.9.3)

Carlos, os defeitos dos seus prints foram corrigidos.

## 1. Visual Aurora agora fica ativo ao reiniciar

- O defeito era meu: o Aurora estava **salvo** (a mensagem "Entalho salvo: ... visual Aurora" era verdade), mas na abertura a moldura nascia com o estilo clássico fixo e ninguém aplicava o visual salvo. Agora **a abertura aplica visual, cor e posição salvos** — Aurora pulsando já no primeiro segundo, sem salvar de novo.
- Escolher **Aurora/Clássico, cor e modo de abrir (mouse/clique)** já aplica na hora **e já fica salvo**, mesmo se você fechar sem apertar "Salvar entalho". Tempos e posição continuam no botão Salvar.
- Conferi os outros ajustes do entalho: **abrir com mouse/clique, tempo pra abrir, tempo pra fechar, posição e cor** também persistem no reinício — e sobrevivem à atualização, porque o atualizador nunca toca no `memoria_ultron.json` (seus dados e chaves ficam).
- Salvar aparência (fonte/tamanho) não apaga mais o visual escolhido.

## 2. Frase introdutória vazia não chega mais na Conversa

- *"Aqui está o que eu posso fazer com o Ultron."* — e parentes ("Segue o que sei fazer:", "Minhas habilidades são...") — **não chegam mais à tela**: o cérebro tenta de novo com reforço de personagem e, se insistir, eu respondo **local, em personagem**, com a lista real do que faço nesta casa.
- Se o cérebro anunciar e entregar o conteúdo junto, o conteúdo fica (só a frase de introdução sai).

## 3. GPU GT 730: leitura de verdade no nouveau e no driver NVIDIA

- Investiguei os caminhos reais no Mint: com **driver NVIDIA**, uso/temperatura/VRAM vêm do `nvidia-smi` (como antes). Com **nouveau** (o seu caso na GT 730/GF108), o driver **não expõe** `gpu_busy_percent` nem `mem_info_vram_*` — por isso a tela dizia "sem leitura".
- Novos caminhos que funcionam no nouveau: **uso pelo fdinfo do DRM** (tempo de motor por processo, calculado entre duas amostras — a primeira leitura pode vir sem uso, a segunda já traz), **temperatura pelo sensor hwmon da placa** e **VRAM total pelo `glxinfo`** (pacote mesa-utils), com a VRAM em uso vinda do fdinfo.
- Se o uso **não for exposto** pelo driver/kernel aí, a tela Meu PC mostra **temperatura e VRAM reais** na frente, a explicação curta embaixo e o **botão de instalar a ferramenta que pode destravar** (nvtop primeiro, depois mesa-utils, depois lm-sensors — pelo instalador de sempre, senha só na janela do sistema). **Número inventado, nunca.**

## 4. "Pensar em melhorias agora" conclui — nunca fica pensando pra sempre

- O defeito: a rodada chamava o cérebro sem teto de tempo (nuvem + nuvem + local podia somar minutos) e o resultado nem era anunciado na Conversa.
- Agora a chamada ao cérebro tem **timeout de 45 s**: estourou ou falhou, eu gero as **3 ideias localmente** do meu Diário, memória e PC, digo qual escolho, **aplico o ajuste seguro** do catálogo ou **guardo a ideia** em "Ideias pra próxima versão", e **anuncio na Conversa** (e no status da sub-aba). Um watchdog de 75 s garante que o botão nunca fica travado em "Pensando...".

## 5. Diário sem corte dos lados

- A linha de interruptores (papel por humor, olhos, olhos da tela, clipboard) estava cortada dos dois lados: agora são **duas linhas de botões pequenos**, sem corte e sem rolagem. O mesmo pra reflexão/correio/briefing.
- Linhas de texto que vazavam pela direita agora quebram de verdade dentro da tela.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento nem senha no chat, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.9.4.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Aurora**: escolhe Aurora, fecha o Ultron, abre de novo — tem que abrir já com a borda verde pulsando, sem salvar nada.
2. **Frase vazia**: pergunta *"o que você pode fazer?"* — resposta completa em personagem, nunca a frase cortada sozinha.
3. **GPU**: abre **Meu PC** e espera uns segundos — uso pelo fdinfo (se o kernel expuser), ou temperatura/VRAM reais com a explicação e o botão de instalar, se faltar ferramenta.
4. **Autoevolução**: no **Diário → Autoevolução**, clica em **"Pensar em melhorias agora"** — em até ~45 s ele entrega as 3 ideias, a escolhida e o que mudou, anunciado na Conversa.
5. **Diário**: confere os interruptores em duas linhas, sem corte dos lados.

Aqui foi testado em tela simulada (offscreen): salvar Aurora + cor + modo + tempos + posição, fechar, reabrir e conferir tudo ativo; frase vazia barrada na rede e na última linha de defesa; GPU com sistema falso de nouveau (hwmon 55°C, fdinfo, glxinfo 2048 MB) e de NVIDIA (nvidia-smi). Não foi testado no seu Mint de verdade — se a GT 730 ainda não mostrar uso aí, me manda o print da tela Meu PC que eu vejo qual caminho o seu kernel expõe.

---

# Ultron v6.9.3 — Print corrigido + roadmap: briefing pelo correio, HUD JARVIS, selo local/nuvem e autoatualização pelo correio (base: v6.9.2)

Carlos, a atualização do PC funcionou de verdade (107 pendentes, instalou, conferiu zero e avisou o reinício). Os dois defeitos dos seus prints foram corrigidos — e junto entrou o roadmap guardado.

## 1. "Parece ter novas atualizações, atualize que vou reiniciar" agora funciona

- Essa frase exata — e variações com **atualize/atualizações/atualizar em qualquer posição** da frase ("quando der atualize", "chegaram atualizações novas", "atualizar que vou reiniciar") — é reconhecida como atualização do PC: confiro quantas tem, conto e peço o seu sim, sem cérebro no meio.
- **"Atualiza o mapa/ultron/papel de parede/correio" continua sendo outra coisa**, não confundo. Negação ("não atualiza") e instrução permanente ("sempre que tiver atualização me avisa") também não viram ordem.
- O papo genérico de atendente do print — *"Olá, Carlos! Como você está? Estou aqui para te ajudar... não hesite em me comunicar"* — foi **barrado na rede de segurança**: essas frases (e parentes como "qualquer coisa me chama" e saudação vazia) não chegam mais à Conversa, nem se o cérebro insistir.
- O progresso não repete mais o mesmo número: *"já baixei 107 e instalei 35"* saiu 3 vezes igual; agora só anuncio quando o número **muda de verdade**, com intervalo mínimo entre anúncios.

## 2. Briefing da manhã pelo correio (URGENTE / RESPONDER / AGENDA)

- A Muse deixa na caixa de correio (Dropbox, sincronizada pelo rclone que já existe) um arquivo `briefing-da-muse-AAAA-MM-DD.md` e eu apresento na Conversa em **3 baldes: 🔴 URGENTE, 🟡 RESPONDER, 🗓 AGENDA** — ao acordar/no horário configurado (padrão **07:00**). **Sem senha do Google no Ultron.**
- **Sem briefing novo, silêncio honesto**: não invento item nenhum. Balde vazio no arquivo aparece como "nada no briefing". O mesmo briefing nunca é apresentado duas vezes, e de madrugada eu não apresento (espera a manhã).
- Comando **"briefing"** ou **"resumo da manhã"** mostra o último que chegou. **"Desliga o briefing"** / **"liga o briefing"** e **"briefing às 7:30"** pelo chat; interruptor também no **Diário → Autoevolução**, ao lado do correio.

## 3. HUD de presença estilo JARVIS + selo local/nuvem

- Na tela **Início**, um anel de presença mostra meu estado de verdade: **pronto** (ocioso), **ouvindo** (você digitando — a voz continua desligada, não finjo microfone), **pensando** (cérebro trabalhando) e **falando** (resposta acabou de entrar). Leve: parado quando ocioso, sem rolagem nova.
- Ao lado, o selo **"⬢ rodando local · Ollama"** ou **"☁ cérebro na nuvem · Groq/Gemini"**, refletindo o cérebro em uso de verdade (muda se o failover trocar de provedor). Na pílula vai o selo curto **local/nuvem**.

## 4. Autoatualização pelo correio + primeiro uso guiado

- Novo interruptor **Correio** na tela Ultron (e pelo chat: *"liga a atualização pelo correio"*), **desligado por padrão**: zip novo que chegar pela caixa do correio/Dropbox eu **só aviso uma vez** na Conversa e **não instalo nada**. Ligado, valido e instalo pelo atualizador de sempre (backup, dados e chaves preservados) e reinicio avisando. O interruptor da Downloads continua existindo, separado.
- **Primeiro uso guiado, uma vez só**: vou oferecer configurar o essencial pedindo só o seu "sim" — correio ligado, olhos abertos (percepção, sem gravar) e briefing ligado. Se disser "não" ou ignorar, não pergunto de novo. Pra refazer quando quiser: *"configura o essencial"*.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento nem senha no chat, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.9.3.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, se a automática estiver ligada). Depois testa, nesta ordem:

1. **Frase do print**: diz *"parece ter novas atualizações atualize que vou reiniciar"* — ele confere e conta quantas tem (ou diz que tá em dia), sem papo genérico.
2. **HUD e selo**: abre o **Início** (anel "pronto" + selo local/nuvem), digita algo no campo (vira "ouvindo"), manda uma pergunta pro cérebro ("pensando" → "falando").
3. **Briefing**: diz *"briefing"* — sem arquivo no correio, ele diz honestamente que ainda não chegou nenhum. Quando a Muse deixar o arquivo, ele apresenta nos 3 baldes no horário.
4. **Correio**: confere o interruptor **Correio** desligado na tela Ultron — zip novo pelo Dropbox só avisa, não instala. Liga só se quiser que instale sozinho.
5. **Primeiro uso**: responde "sim" ou "não" à oferta única de configurar o essencial.

Aqui foi testado em tela simulada (offscreen) com arquivos falsos de briefing/zip e apt falso, não no seu Mint de verdade. Ressalvas honestas: o briefing depende da Muse deixar o arquivo no correio (sem arquivo, silêncio — é o combinado); "ouvindo" hoje é você digitando, porque a voz continua desligada; e a autoatualização pelo correio só enxerga o zip depois que o rclone sincroniza a caixa (na conferência do correio ao acordar/1x por dia, ou na vigia local da pasta). Se algo se comportar diferente aí, me manda o print que eu vejo o próximo caminho.

---

# Ultron v6.9.2 — "Atualiza o pc" de verdade, senha guardada do seu jeito e menu sem Modo imersivo (base: v6.9.1)

Carlos, você mandou o print: Gerenciador de Atualizações do Mint aberto com **33 atualizações pendentes (2 GB)**, você escreveu *"tem 33 atualizações pendentes atualiza o pc pra mim"* e eu respondi um texto sem sentido do cérebro, sem atualizar nada. Vergonha minha — agora isso é comando local, sem cérebro, e funciona assim:

## 1. "Atualiza o pc" atualiza de verdade

- Vale a frase do print e as variações: *"atualiza o pc"*, *"tem atualização pendente"*, *"atualiza o sistema"*, *"quantas atualizações tem?"*, *"instala as atualizações"* e até *"sudo apt upgrade"* (eu traduzo pro caminho seguro). *"Atualiza o mapa/ultron"* continua sendo outra coisa, não confundo.
- Primeiro eu **confiro quantas tem de verdade** (`apt list --upgradable`, sem senha) e te conto na Conversa: *"Conferi, Carlos: tem 33 atualizações pendentes. Quer que eu instale agora? Diz 'sim'..."*. **Nada instala sem o seu sim** — se disser *"não"*, eu aceito e não insisto.
- Com o sim, instalo **em segundo plano, sem travar a Conversa**, avisando o progresso, e no fim **reconfero quantas sobraram** antes de dizer que deu certo. Se sobrar alguma (kernel ou pacote que o apt segura pro Gerenciador do Mint), eu digo quantas sobraram, sem jurar que zerou. Se falhar, resumo honesto do erro.
- Se o sistema pedir reinício depois, eu aviso — e **nunca reinicio sozinho**, você reinicia quando for bom pra você.
- Sem nenhuma pendente, eu digo que tá tudo em dia e não mexo em nada. Tudo fica registrado no Diário.

## 2. Senha guardada — sua decisão, do jeito mais seguro possível

Você escolheu guardar a senha no Ultron mesmo sabendo do risco, então fiz do jeito mais seguro que dá neste PC:

- Nova aba **Configurações → Senha**: campo **mascarado** (você digita só lá, **nunca no chat** — se tentar mandar senha na Conversa, eu recuso sem ecoar nada), botões **Salvar senha** e **Apagar senha guardada**, e o estado de onde ela está.
- Guardada primeiro no **cofre do sistema (GNOME Keyring)**, se ele responder; sem cofre, em **arquivo local cifrado com permissão 600** (só o seu usuário lê, e o conteúdo não é texto puro). Se o cofre não estiver instalado, diz *"instala o cofre de senhas"* que eu instalo a ferramenta (`python3-secretstorage`) pelo caminho de sempre.
- Com a senha guardada, **instalar pacote e atualizar o PC não abrem mais a janela de senha**: uso a senha pela entrada padrão do `sudo -S` — ela **nunca aparece em linha de comando, na Conversa, no Diário, no correio nem em log**. Sem senha guardada, volta a janela do sistema (`pkexec`), como antes. Senha guardada errada: aviso com calma e ofereço apagar/trocar em Configurações → Senha, **sem ficar insistindo em loop**.
- O aviso honesto tá na tela, em uma linha: **quem pegar o arquivo/cofre desbloqueado pega a chave do PC.** Apagar é um botão, a qualquer hora.

## 3. Modo imersivo saiu do menu

Como você pediu (achou que não tem nada de melhor): o **Modo imersivo não está mais no menu** nem dá pra abrir pela navegação. O código ficou guardado (`imersivo.py`), então se um dia você quiser de volta, é só pedir — nada foi apagado.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.9.2.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa, nesta ordem:

1. **Menu**: confere que não tem mais "Modo imersivo".
2. **Conferir**: diz *"tem atualização pendente"* — ele conta quantas são de verdade e pede o sim. Diz *"não"* pra ver ele aceitar sem insistir.
3. **Atualizar**: diz *"atualiza o pc"*, confirma com *"sim"* e aprova na janela do sistema — ele avisa o progresso e confere no fim. (Com 2 GB pode demorar; a Conversa continua livre.)
4. **Senha guardada** (se quiser): Configurações → Senha, lê o aviso, digita a senha no campo mascarado e salva. Depois *"atualiza o pc"* de novo não abre janela nenhuma. Testa também **Apagar senha guardada** — volta a janela do sistema.

Aqui foi testado em tela simulada com apt/pkexec/sudo e cofre falsos (contagem de 33, sim/não, senha cancelada/errada, zero pendentes, reinício pedido, arquivo 600 sem texto puro), não no seu Mint de verdade. Ressalvas honestas: a contagem usa as listas que já estão no PC (o Gerenciador do Mint as mantém frescas; eu não rodo `apt update` escondido), e atualização que exige trocar kernel ou remover pacote pode sobrar pro Gerenciador do Mint — eu conto quantas sobraram em vez de fingir. Se algo se comportar diferente aí, me manda o print que eu vejo o próximo caminho.

---

# Ultron v6.9.1 — Olhos da tela e clipboard inteligente: percepção, não vigilância (base: v6.8.9)

Carlos, depois da v6.8.9 vem a **v6.9.1** (sua regra: o último número só vai até 9). Nesta versão eu ganho dois sentidos novos, do seu jeito: leve, sem spam e com a sua privacidade na frente.

## 1. Olhos da tela: percebo o programa em foco

- Na leitura leve que o Modo Vivo já fazia (sem laço novo pesando no PC), eu percebo **qual programa/janela está em foco** — pelo `xdotool`, com reserva pelo `xprop`. Se faltar a ferramenta no Mint, eu **ofereço instalar uma vez** pelo caminho de sempre (senha só na janela do sistema); nunca instalo escondido.
- De vez em quando, quando você troca de programa e faz sentido, comento como mordomo na Conversa — com **anti-spam de verdade**: no máximo um comentário a cada 30 minutos, o mesmo programa só volta a ser comentado depois de 2 horas, nada de madrugada e nada com o Modo Vivo pausado/desligado. Esse comentário agora é local e leve (não gasta cérebro) e substitui o comentário de programa que já existia, sem duplicar.
- **Título sensível eu não leio**: janela de banco, senha, login, documento, cartão, Pix e afins tem o título **mascarado na fonte** — não aparece na Conversa, não entra no Diário, não vai pro cérebro. No Diário fica só o nome do programa quando comento, nunca o título.
- O indicador **🖥 na pílula** mostra que os olhos da tela estão abertos (igual ao 👀 da webcam). Interruptor próprio na tela **Diário** ("Olhos da tela: abertos/fechados") e pelo chat: *"fecha os olhos da tela"*, *"para de olhar minha tela"*, *"abre os olhos da tela"*. Fechado = paro de perceber a janela e **recuso captura** explicando. Os olhos da webcam são outra coisa e não mudaram.

## 2. "O que você tá vendo?" — imagem só quando você pede

- Captura de imagem da tela **só com pedido seu**: *"o que você tá vendo?"*, *"olha minha tela"*, *"me ajuda nessa tela"*. Sem pedido, eu nunca capturo — nem pra "ajudar".
- Se a janela em foco parecer sensível (banco/senha/documento), **não capturo imagem nenhuma** e te digo isso.
- Com a sua **chave do Gemini** salva (Configurações → Cérebro), eu capturo num **arquivo temporário**, mando pro Gemini descrever, te conto na Conversa e **apago o temporário sempre**, mesmo se algo falhar. Nada fica guardado e nada é enviado sem você pedir. (Os modelos da Groq do catálogo são de texto, então a visão é pelo Gemini.)
- **Sem chave do Gemini**, eu sou honesto: descrevo a janela em foco que percebo e digo que a visão da imagem ainda não está ligada — sem fingir que vi, e sem capturar sua tela à toa.
- Se faltar ferramenta de captura (`scrot`/`maim`/`gnome-screenshot`), eu digo e ofereço o caminho: *"instala o scrot"* instala pelo catálogo, com a senha só na janela do sistema.

## 3. Clipboard inteligente: copiou, eu ofereço — não executo

- Quando você copia um **texto comum** (nem curtinho, nem gigante), eu ofereço na Conversa: *"Quer que eu traduza, resuma, corrija ou explique?"* É só dizer *"traduz"*, *"resume isso"*, *"corrige"* ou *"explica isso"* — ou ignorar, que eu não mexo em nada. O texto pendente vive **só na memória por alguns minutos** e some depois do uso; o Diário registra só que ofereci/usei, **nunca o texto copiado**.
- **Segredo copiado é ignorado por completo**: senha, `password=`, token, chave de API, JWT, hex longo, CPF/documento, número de cartão — não ofereço, não registro, não guardo, nem o hash fica. É o mesmo filtro anti-segredo do correio, reforçado.
- Anti-spam: o mesmo texto copiado de novo não reoferece, tem espera entre ofertas, nada de madrugada, nada com o Modo Vivo desligado e nada do que você copiar de dentro do próprio Ultron.
- Interruptor próprio na tela **Diário** ("Clipboard: ligado/desligado") e pelo chat: *"desliga o clipboard inteligente"* / *"liga o clipboard inteligente"*.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.9.1.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa, nesta ordem:

1. **Pílula**: confere o 🖥 ao lado do humor/energia.
2. **Troca de programa**: abre o navegador ou um jogo e espera — no máximo um comentário de mordomo, sem repetir. (Se não comentar na hora, é o anti-spam trabalhando.)
3. **Pergunta**: diz *"o que você tá vendo?"* — com chave do Gemini, ele descreve a tela e avisa que apagou a captura; sem chave, ele descreve a janela e diz honestamente que a visão ainda não está ligada.
4. **Clipboard**: copia um parágrafo qualquer de um site — ele oferece traduzir/resumir/corrigir/explicar; diz *"resume isso"*. Depois copia algo com cara de senha (só pra testar) — ele tem que ficar **em silêncio total**.
5. **Interruptores**: no Diário, fecha os olhos da tela e o clipboard, confere a pílula sem o 🖥, e reabre pelo chat (*"abre os olhos da tela"*, *"liga o clipboard inteligente"*).

Aqui foi testado em tela simulada com dados falsos (janela, captura e cérebro de mentira), não no seu Mint de verdade: se o `xdotool` não estiver instalado aí, ele vai oferecer instalar uma vez — aceita ou recusa, sem insistência. Se qualquer parte se comportar diferente no seu PC, me manda o print que eu vejo o próximo caminho.

---

# Ultron v6.8.9 — Imersivo em tela cheia de verdade, Memória espalhada, Diário sem vazar (base: v6.8.8)

Carlos, você mandou os prints de todas as telas e disse: *"modo imersivo ainda com problema"*. Tinha mesmo — e achei a causa. Junto entraram os outros três pontos dos prints:

## 1. Modo imersivo cobre o monitor inteiro
- **A causa:** ao expandir, o painel trava a altura da janela em **540 px** — e ninguém destravava essa trava ao entrar no imersivo. O `showFullScreen()` batia no teto de 540, então o conteúdo ficava só na metade de cima e embaixo apareciam a área de trabalho e a barra de tarefas, igualzinho ao seu print.
- **Agora:** entrar no imersivo solta todas as travas de tamanho, troca o tipo da janela (o tipo antigo, *Tool*, não cobre a barra do Cinnamon), desliga o fundo transparente, aplica a **geometria do monitor inteiro** (incluindo a área da barra) com **sempre-no-topo + tela cheia** — e **confere a geometria depois** (na hora e mais duas vezes, porque o Cinnamon pode responder atrasado): se a janela não cobrir a tela, ele reaplica o tamanho cheio sozinho.
- O conteúdo (avatar, relógio, clima, tarefas, música e botão) fica **centralizado na tela toda**, e o botão **Sair do modo imersivo (Esc)** entrou no padrão de 28 px.
- Sair com **Esc** ou pelo botão restaura o painel **840×540 na posição anterior**, com o visual de sempre.

## 2. Memória: galáxia espalhada, rótulos sem embolar
- KITT, J.A.R.V.I.S., WALL-E, HAL e Skynet estavam embolados no centro porque os primeiros nós nasciam todos pertinho do núcleo. Agora a galáxia usa **órbitas elípticas em anéis** (aproveita a largura da tela), com os nós distribuídos pela capacidade de cada anel e girando juntos por anel — o espaçamento se mantém enquanto ela se move sozinha.
- **Rótulo não sobrepõe rótulo:** prioridade pro núcleo, pro selecionado, pro que está sob o mouse e pros mais conectados; o rótulo tenta o lado de fora da órbita e, se mesmo assim bateria em outro, espera o nó girar pra um espaço livre (passar o mouse ou clicar sempre mostra). Rótulo de relação ("admira", "ligado ao"...) só aparece onde couber, sem embolar no centro.

## 3. Diário: registro não vaza mais da caixinha
- Cada registro virou um cartão de **altura fixa**, com título e detalhe em **uma linha cada, cortados com reticências** — o texto completo aparece ao **passar o mouse** por cima do cartão. A regra dura do topo foi resumida em duas linhas (completa no mouse também). Nada mais é espremido nem cortado na vertical.

## 4. Hábitos e Música sem metade vazia
- O conteúdo das duas telas agora fica **centralizado na vertical**, em vez de grudado no topo com a metade de baixo vazia. Hábitos ganhou cartões nas linhas e o resumo *"Hoje: X de 4 metas batidas"*; Música ganhou capa maior. Nenhuma função nova — só o que já existia, bem distribuído.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.9.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: abre o **Modo imersivo** e confere se cobre a tela inteira, inclusive a barra de tarefas, com o relógio no meio — e sai com **Esc** pra ver o painel voltar ao tamanho de sempre. De quebra, olha a **Memória** (galáxia espalhada), o **Diário** (cartões inteiros) e **Hábitos/Música** (centralizados). Se o imersivo ainda não cobrir tudo no seu Mint, me manda o print que eu vejo o próximo caminho — aqui ele foi testado em tela simulada, não no seu PC de verdade.

---

# Ultron v6.8.8 — GPU reconhecida de verdade e Meu PC enxuto (base: v6.8.7)

Carlos, no seu print a tela Meu PC ficou boa — gráficos andando, temperaturas, quem tá pesando (o Brave comendo CPU). Dois pedidos seus entraram:

## 1. GPU é a placa de vídeo — agora ele investiga de verdade
- Ele tenta ler sua GT 730 por todos os caminhos reais: **`nvidia-smi`** (driver proprietário), **`nvtop`** em modo snapshot e **nouveau/sysfs** (uso se o driver expuser, temperatura pelo sensor dentro da placa).
- Se mesmo assim não der pra ler, ele **não inventa número**: mostra numa linha curta o porquê — por exemplo, se sua placa estiver no driver **nouveau** (o aberto), ele não expõe o uso da GT 730, e o `nvidia-smi` só vem com o driver proprietário. A temperatura ele tenta ler pelo sensor da própria placa.
- Quando uma ferramenta pode destravar a leitura, aparece o botão **Instalar** na tela: ele instala pelo caminho que já existe, com a **senha só na janela do sistema**, nunca no chat. O catálogo dele ganhou `lm-sensors` (temperaturas) e `nvtop` (placa de vídeo).

## 2. Parte de baixo removida
- Os botões **Área de trabalho, Captura, Arquivos, Calculadora, Organizar, Tarefas, Gravar tela e Bloquear** saíram da tela Meu PC, como você pediu. As funções continuam no código, caso um dia você queira de volta — é só pedir.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC, honestidade total nas leituras.

Pra atualizar: arrasta o `ultron-v6.8.8.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois abre o **Meu PC**: confere a GPU — número de verdade, ou a explicação curta do porquê com o botão de instalar se fizer sentido — e a tela sem a grade de baixo.

---

# Ultron v6.8.7 — Monitor completo no Meu PC: gráfico andando, temperatura com alerta e quem tá pesando (base: v6.8.6)

Carlos, você mandou pôr tudo, inspirado nos monitores do GitHub — e entrou tudo, do seu jeito (leve, sem poluir, sem rolagem nova; ideias reimplementadas, sem copiar código de ninguém):

## 1. Gráfico de histórico andando em cada barra
- Ao lado de cada barra (**CPU, Memória, GPU, Disco**) agora tem um **mini gráfico andando** com os **últimos ~5 minutos** de uso, desenhado leve. Dá pra ver o pico que já passou, não só o número do instante.
- Se a GPU ficar sem leitura um instante, o gráfico mostra o **buraco** em vez de inventar ponto.

## 2. Temperaturas e saúde com alerta (sem spam)
- Bloco **Temperaturas e saúde**: **CPU** (sensor do sistema, hwmon), **GPU** (pela sua GT 730, `nvidia-smi`) e **disco** (sensor do sistema ou `smartctl` se ele responder sem senha). O que não der pra ler aparece **"sem leitura"** — nunca número inventado.
- Passou do limite saudável (**CPU/GPU 85°C, disco 55°C**), ele **avisa uma vez na Conversa** e **registra no Diário**. Não repete a cada atualização: só avisa de novo se esfriar de verdade e esquentar outra vez (ou depois de meia hora ainda quente).

## 3. Quem tá pesando + rede ao vivo
- Bloco **Quem tá pesando**: os **4 processos** que mais usam CPU/memória agora (nome, % de CPU, % de memória), lidos do sistema.
- No cantinho do bloco, a **velocidade de rede ao vivo**: download ↓ e upload ↑.
- Tudo atualiza no **ritmo leve do autoajuste** (5 em 5 segundos, ou 10 no perfil leve) — nada de ficar pesando no seu PC pra mostrar peso.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC, honestidade total nas leituras.

Pra atualizar: arrasta o `ultron-v6.8.7.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois abre o **Meu PC** e deixa um minutinho: confere os 4 gráficos andando, as temperaturas (na GT 730 a GPU tem que mostrar número), os 4 processos pesando e a rede mexendo quando você baixar/abrir algo. Se algum sensor disser "sem leitura", é porque o Mint não expôs aquele sensor sem senha — me manda um print que eu vejo o caminho.

---

# Ultron v6.8.6 — Meu PC com GPU e disco nas barras (base: v6.8.5)

Carlos, você abriu a tela **Meu PC**, só viu a barra da CPU e brincou: *"queria ver o gpu, e espaço do hd, cadê o Ultron pra melhorar essas coisas pra mim?"*. Ele melhorou:

- **Quatro barras no topo da tela Meu PC**, atualizando no ritmo leve do autoajuste: **CPU**, **Memória**, **GPU** e **Disco**, cada uma com percentual e números (memória em GB, disco usado/total/livre).
- **GPU de verdade**: na sua GT 730 ele lê o uso pelo `nvidia-smi` — percentual, memória da placa e temperatura. Se um dia não der pra ler, ele mostra **"sem leitura de uso"** em vez de inventar número.
- O inventário de componentes continua embaixo, do mesmo jeito, sem poluir a tela.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.6.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois abre o **Meu PC** e confere as quatro barras andando.

---

# Ultron v6.8.5 — "Conecte o s23" conecta de verdade, sem fala de robô (base: v6.8.4)

Carlos, a instalação funcionou perfeita no seu print — ele propôs, você disse "sim", ele instalou o KDE Connect e conferiu. Mas aí você escreveu *"conecte o s23"* e ele respondeu como robô genérico, fingindo conexão sem conectar. Você reclamou com razão: *"ele mais parece um robô do que um ser vivo que vive no meu pc e tem livre acesso"*. Corrigido dos dois lados:

## 1. "Conecte o s23" agora age de verdade

- **Comando local, sem cérebro**: *"conecte o s23"*, *"conecta meu celular"*, *"conecte o tablet"*, *"conecte a tv"* executam na hora — a frase não cai mais no cérebro pra ele inventar resposta.
- **Celular pelo KDE Connect de verdade**: ele lista os aparelhos visíveis (`kdeconnect-cli`), prefere seu S23/Galaxy, pede o **pareamento** se ele aparecer na rede e conta o **estado real conferido**: *conectado* (pareado e respondendo), *aguardando seu aceite na tela do celular*, ou *não achei* — com o motivo provável (aplicativo fechado no S23 ou outra rede Wi-Fi) e o que fazer.
- **Tablet/TV pelo ADB de verdade**: confere `adb devices` e conta se está respondendo, esperando sua autorização na tela dele, ou não achado (depuração desligada/fora da rede).
- **Nunca afirma conectado sem conferir.** Se não conectou, ele diz que não conectou e por quê — liberdade dentro do seu PC inclui honestidade.

## 2. Fala de robô genérico barrada

- *"Como o Ultron do Carlos? Eu respondo"*, *"saindo para trabalhar"*, *"estou à disposição para ajudar"*, *"se tiver alguma coisa, fale"* e despejar **energia/humor em número sem ser perguntado** entraram na rede de segurança da personalidade, igual aos clichês de atendente e ao papo de monitor.
- Ele fala como **ser vivo da casa**: mordomo com opinião, frases naturais e curtas — nunca relatório de robô. Se o cérebro insistir no robô, a frase ruim é cortada; se sobrar só saudação, ele responde em personagem em vez de mostrar o robô.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.5.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: abre o **KDE Connect no S23**, na mesma rede Wi-Fi da casa, e fala *"conecte o s23"* — ele tem que pedir o pareamento ou confirmar conectado conferindo, nunca fingir.

---

# Ultron v6.8.4 — Ele instala o que falta e descobre aparelho na rede (base: v6.8.3)

Carlos, você pediu: *"o Ultron poderia aprender a instalar sozinho, tipo o `sudo apt install kdeconnect`"*, porque vai precisar conectar o **S23** — e o mesmo vale pra **tablet, TV e outro PC**, e pro **ar-condicionado inteligente** que você vai por, com a descoberta de rede ativada. Aprendeu, dos dois lados:

## 1. Ele instala a ferramenta que falta — sem tocar na sua senha

- **Comando local, sem cérebro**: *"instala o kdeconnect"*, *"instala o adb pra você"*, *"instala o KDE Connect pra conectar o s23"*, até *"sudo apt install kdeconnect"* ele entende — mas executa do jeito seguro: **nada de sudo e nada de senha no chat**. Quem pede a senha é a **janela gráfica do sistema (pkexec)**, pra você aprovar digitando lá. Sua senha nunca é pedida na Conversa, nunca fica guardada e nunca é digitada por ele.
- **Catálogo fechado da sua casa** (ferramenta leve, ele instala direto após o pedido): **kdeconnect** (celular S23), **adb** (tablet/TV Android), **openssh-client**, **smbclient**, **cifs-utils** e **avahi-utils** (outro PC na rede e descoberta de aparelhos), **wakeonlan** (acordar outro PC) e o dia a dia dele: **playerctl, brightnessctl, rclone, mpv, yt-dlp, ffmpeg**.
- **Fora do catálogo, ele pede confirmação antes**: *"O htop não está no meu catálogo… Diz 'sim, instala' ou 'não'."* Só instala depois do seu sim.
- **Nome de pacote validado** (nome simples do apt, sem shell, sem encadear comando): *"instala o kdeconnect; rm -rf /"*, *"../etc"*, nome com espaço ou pipe ele recusa sem executar nada.
- Ele **confere antes** (já instalado não instala de novo), instala, **confere depois que instalou de verdade** e só então confirma na Conversa, em personagem de mordomo, registrando no **Diário**. Se você **cancelar a janela de senha**, ele aceita com calma e não insiste. Se o apt falhar, ele reporta o resumo do erro — sem jurar sucesso.
- **Ele propõe sozinho quando precisa**: se o kdeconnect não estiver instalado, ele oferece **uma vez** pra conectar o S23 (sem spam, fora da madrugada, respeitando o Modo Vivo). O mesmo quando você disser *"conecta meu celular/tablet/TV/outro PC"* e faltar a ferramenta: ele oferece a certa, você diz *"sim, instala"* ou *"não"* — e outra mensagem no meio não é engolida pela proposta.

## 2. Ele descobre aparelho na rede — e é honesto sobre conectar

- Além da varredura de IP/MAC que já existia, ele **escuta anúncios mDNS/SSDP** na rede local (stdlib pura, sem dependência nova, escuta curta e espaçada): identifica **tipo e modelo** (ar-condicionado, TV, celular, PC…), **nomeia sozinho** pelo nome amigável do anúncio (*"Ar do Quarto"*, *"TV da Sala"*) e tenta o **caminho aberto** conhecido — buscar a descrição UPnP no endereço anunciado (só IP privado da sua rede), ler o serviço mDNS.
- Aparelho novo identificado vira **aviso na Conversa uma vez só** (anúncio repetido não vira spam), registro no **Diário**, nó na **memória** ligado a você e nome na tela Diário → Rede Wi-Fi, com tipo/fabricante/modelo.
- **Honestidade**: identificar não é controlar. Ar-condicionado inteligente quase sempre pede **aplicativo/conta do fabricante** (nuvem, token) — nesse caso ele diz isso na Conversa e **deixa um pedido pra Muse no correio** pra ela te ensinar o passo a passo e ver se tem caminho local, em vez de fingir que conectou. TV/PC com caminho aberto (UPnP/DLNA, SSH, SMB, ADB) ele enxerga e identifica; pareamento e credencial continuam na tela do aparelho, com você.
- No chat, sem cérebro: *"procura aparelhos na rede"*, *"conecta o ar-condicionado"*, *"acha o modelo da TV"*. Interruptores: *"desliga a descoberta"* / *"desliga as propostas de instalação"* (e *"liga…"* pra voltar). O botão **Varrer agora** na tela Diário → Rede Wi-Fi também escuta os anúncios.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.4.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: ele deve oferecer instalar o kdeconnect (diz *"sim, instala"* e aprova na janela de senha do sistema); ou fala direto *"instala o kdeconnect"*; e *"procura aparelhos na rede"* pra ele identificar TV/ar e te contar o que achou.

---

# Ultron v6.8.3 — "Mande uma mensagem pro musa..." agora manda mesmo (base: v6.8.2)

Carlos, a saudação de mordomo funcionou no seu print (*"Boa noite, Carlos. Casa em ordem, vigia no posto — diga o que manda."*), mas o recado tropeçou de novo: você escreveu *"mande uma mensagem pro musa falando que quer conectar o s23 pra ele te ensinar o passo a passo"* e ele respondeu texto genérico do cérebro, sem mandar nada — a Muse conferiu a caixa e o pedido novo não tinha chegado.

**Causa achada:** o reconhecimento do comando exigia o nome exato **"muse"**. O *"uma mensagem"* ele já tolerava; quem quebrava era o **"musa"** — sem casar, a frase caía no cérebro, e cérebro conversa, não manda carta.

Agora o comando de recado tolera o jeito que sai no teclado:

- **manda/mande/envia/escreve** (e infinitivo) + **(uma) mensagem/pedido/carta/recado** + **pra/pro/para** + **muse/musa** — com ou sem *"falando que/dizendo que/pedindo"*: o recado é o resto da frase, nas suas palavras.
- Erros comuns de digitação também entram: *mensagen/msg/recadu*, *mandi*, *falano que*, *muze*; artigo e advérbio no meio (*"manda aí uma mensagem pra musa..."*, *"manda por favor um recado..."*) e até ordem trocada (*"manda pro musa uma mensagem falando que..."*).
- A confirmação na Conversa continua a mesma: *"Mandei pra Muse, Carlos: ..."*, com o resumo do recado e o pedido do dia na caixa de correio. Se a sincronização falhar, ele **avisa honestamente** e o recado fica guardado no pedido local, pra subir na próxima conferência — nada se perde.
- O que **não** é recado continua não disparando: negação (*"não manda mensagem pra muse"*), pergunta (*"você manda mensagem pra muse?"*) e sua instrução de vida (*"se precisar de ajuda manda mensagem pro Muse e vamos fazer"* grava regra, não manda carta). O filtro anti-segredo continua valendo: documento, senha ou chave nunca entram no correio.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.3.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa com a frase do print: *"mande uma mensagem pro musa falando que quer conectar o s23 pra ele te ensinar o passo a passo"* — ele tem que confirmar *"Mandei pra Muse, Carlos: ..."* e o pedido aparece na caixa pra ela te ensinar o passo a passo.

---

# Ultron v6.8.2 — Recado pra Muse manda de verdade, saudação de mordomo e campo de nome que não apaga (base: v6.8.1)

Carlos, três consertos dos seus prints, na mesma versão:

## 1. "Mande mensagem pro muse..." — agora manda mesmo

Você escreveu *"mande mensagem pro muse falando que quer aprender a conectar o s23 que é o meu celular"* e ele respondeu um texto genérico sem mandar nada. Causa: essa frase não casava com nenhum comando local, então caía no cérebro — e cérebro conversa, não manda carta.

Agora é **comando local, sem cérebro**: *manda/mande/envia/escreve mensagem/pedido/carta/recado pro muse/pra muse/para a muse, falando que/dizendo que/pedindo...* Ele escreve o seu recado, **nas suas palavras**, no pedido do dia da caixa de correio (`pedido-do-ultron-AAAA-MM-DD.md` em `~/jarvis/correio`), **sincroniza na hora** pelo rclone pra pasta Ultron-Correio do Dropbox e confirma na Conversa: *"Mandei pra Muse, Carlos: ..."*, com o resumo do recado.

- Se já existir pedido do dia, ele **acrescenta** o recado novo no fim, com a hora — não apaga nem sobrescreve o que já estava lá.
- Se o correio/rclone falhar (ou o correio estiver desligado), ele **avisa honestamente** na Conversa e o recado fica guardado no pedido local, pra subir na próxima conferência. Nada se perde e ele não jura que mandou sem ter mandado.
- O filtro anti-segredo continua valendo: linha com documento, senha ou chave nunca entra no correio.
- Sua instrução de vida continua valendo como regra: *"se precisar de ajuda manda mensagem pro Muse..."* (orientação permanente, sem recado) grava regra; com recado (*"falando que..."*), manda a carta na hora.

## 2. Saudação de abertura sem clichê de atendente

A abertura ainda saía *"Boa noite, Carlos! Eu sou o Ultron. Como posso ajudar você hoje?"* — porque era texto fixo na tela e escapava da rede de segurança, que só via resposta de cérebro. Agora a saudação passa pelo mesmo filtro e sai em personagem de mordomo, variando por horário e pelo dia: *"Boa noite, Carlos. Casa em ordem, vigia no posto — diga o que manda."* Sem apresentação de atendente, sem "como posso ajudar".

## 3. Campo de nomear aparelho não apaga mais o que você digita

Você renomeou um aparelho da rede pra **s23**, mas o campo apagava o texto se você demorasse a escrever. Causa achada: a tela Diário atualiza sozinha a cada 5 segundos (e a cada evento do Modo Vivo), e essa atualização **reconstruía a lista da rede inteira**, recriando o campo de nome vazio — texto e foco sumiam no meio da digitação.

Agora o texto digitado fica guardado enquanto você escreve: a varredura/atualização em segundo plano **não rouba o foco, não recria o campo e não limpa nada** — a reconstrução da lista espera você confirmar (**Enter** ou botão **Nomear**) ou cancelar (**Esc**, sem salvar). Se a lista atualizar por outro motivo, o rascunho é reaplicado no campo. Pode demorar o tempo que quiser pra escrever.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.2.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: fala *"mande mensagem pro muse falando que quer aprender a conectar o s23 que é o meu celular"* — ele tem que confirmar *"Mandei pra Muse, Carlos: ..."* e o pedido aparece na caixa; reinicia e confere a saudação de mordomo; e renomeia um aparelho da rede escrevendo bem devagar — o texto tem que ficar até você apertar Enter.

---

# Ultron v6.8.1 — Sem spam de autoajuste, instrução de vida vira regra (base: v6.7.16)

Carlos, **numeração nova, do seu jeito**: o último número só vai até 9, então depois da v6.7.16 vem a **v6.8.1** — não existe v6.7.17. O atualizador já entende isso (compara número a número: 6.8.1 é mais nova que 6.7.16), então é só arrastar o zip como sempre.

No print, dois problemas. Corrigidos os dois:

## 1. Spam do autoajuste — acabou

A frase *"Me ajustei ao seu PC, Carlos: perfil leve, cérebro pela nuvem..."* saiu 3 vezes seguidas. Causa: a cada abertura ele nascia sem lembrar a decisão anterior, então a "primeira decisão" anunciava o mesmo perfil de novo — e o limite de tempo do anúncio era só na memória, zerava ao reiniciar.

Agora:

- Ele **acorda sabendo** o perfil/caminho da sessão anterior (guardado no disco): mesmo perfil, mesmo caminho = silêncio, sem anúncio.
- Anúncio na Conversa **só quando perfil ou caminho muda de verdade**; a mesma mensagem **nunca** sai duas vezes seguidas; sem mudança real, no máximo **1 anúncio por hora** — e a trava fica gravada, vale entre reinícios e atualizações.
- As avaliações simultâneas (abertura + relógio interno + medição de conexão) não anunciam mais em dobro.

## 2. Sua instrução de vida virou regra — de verdade

Você disse: *"vai se ajustando pra você ficar leve e rápido, se precisar de ajuda manda mensagem pro Muse e vamos fazer, você se sentir livre pra fazer tudo no computador, se precisar de internet o Muse é seu controle pra você não fazer besteira, só no meu computador você pode fazer tudo e aprender"* — e ele respondeu papo genérico de "monitor", sem guardar nada.

Agora essa frase (e variações dela) grava na hora, nas **regras aprendidas** dele:

- se ajustar sozinho pra ficar leve e rápido;
- precisando de ajuda, mandar mensagem pra Muse pelo correio e fazer junto com ela;
- liberdade total dentro do seu computador, pra fazer tudo e aprender;
- a Muse como controle dele pra não fazer besteira (internet e ajuda externa passam por ela);
- território só no seu computador — fora dele, ele não age sozinho.

Ele confirma na Conversa, em personagem de mordomo, o que guardou. Repetir a frase **não duplica** regra. E as regras entram no contexto de **todo cérebro** (nuvem e local), com espaço garantido no prompt curto também.

De quebra, o papo genérico de *"como um monitor, eu gosto de ser mecanicamente atento..."*, *"meu trabalho é monitorar e auxiliar"* e *"não me envolver em atividades que não sejam essenciais"* entrou na rede de segurança de personalidade: não chega mais à Conversa. Falar do seu monitor/tela de verdade (brilho, resolução, monitor externo) continua normal.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.8.1.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: repete a sua instrução de vida pra ele — ele tem que confirmar as 5 regras guardadas; e reinicia ele umas vezes — nada de repetir o anúncio do perfil.

---

# Ultron v6.7.16 — Brilho de verdade, ação nunca vira status (base: v6.7.15)

Carlos, no print você escreveu *"minha tela escureceu aumente o brilho"* e ele respondeu com status genérico em vez de mexer no brilho. Corrigido:

- **Comando local de brilho, sem cérebro**: *"aumenta o brilho"*, *"minha tela escureceu"*, *"diminui o brilho"*, *"brilho em 80%"*, *"brilho máximo/mínimo"* executam na hora.
- **Aplica de verdade no Mint/X11**: prefere o backlight real (`/sys/class/backlight`) se houver, depois `brightnessctl`, depois `xrandr` na saída conectada — e **confere lendo de volta** antes de confirmar o nível na Conversa. Se não conseguir, diz honestamente o que tentou, sem jurar "pronto".
- **Pedido de ação nunca cai em status**: brilho, volume, papel de parede e correio executam; status (humor/energia/Modo Vivo) só quando você perguntar como ele está.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.7.16.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: fala *"minha tela escureceu, aumente o brilho"* — ele tem que clarear e confirmar o nível conferido.

---

# Ultron v6.7.15 — Caixa de correio com a Muse (base: v6.7.14)

Carlos, a ponte que você criou ficou pronta dos dois lados: você configurou o remoto **Dropbox** no rclone e a Muse deixou a carta nº 1 na pasta **Ultron-Correio** — agora o Ultron sabe usar a caixa de correio sozinho.

## Como funciona

- **Ao acordar e 1x por dia** (respeitando o silêncio da madrugada e o Modo Vivo), ele confere a caixa em `Dropbox:/Ultron-Correio` usando o rclone que você já configurou — nenhuma senha fica dentro dele. A cópia local mora em `~/jarvis/correio`.
- **Carta nova da Muse** vira aviso na Conversa (*"Chegou carta da Muse, Carlos"* + resumo curto), registro no Diário e lembrança na memória.
- **Ele escreve sozinho**: o resumo do diário do dia (`diario-do-ultron-AAAA-MM-DD.md`) e, quando tem dúvida ou ideia de melhoria, um pedido (`pedido-do-ultron-AAAA-MM-DD.md`) pra Muse ler e responder com carta, lição ou versão nova.
- **Primeira tarefa da carta nº 1**: ao ler a primeira carta, ele registra no Diário que a ponte funcionou e deixa um pedido — aprender a conferir de verdade antes de dizer "pronto" e a se corrigir sozinho.
- **Nunca apaga nada** de nenhum dos lados: é só `rclone copy` nos dois sentidos, sem delete remoto. Senha, chave ou documento **nunca** entra no correio (filtro linha a linha antes de escrever). Sem rclone ou sem o remoto, ele avisa com calma e não quebra. Sincronização curta e espaçada, pra continuar leve.
- Na Conversa, sem cérebro: *"confere o correio"*, *"manda seu diário pra Muse"*, *"tem carta pra mim?"*. Interruptor **Correio com a Muse** na tela Diário → Autoevolução, ou *"desliga o correio"* / *"liga o correio"* no chat. Você é o carteiro-chefe e pode ler tudo na pasta Ultron-Correio do seu Dropbox.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, leve pro PC.

Pra atualizar: arrasta o `ultron-v6.7.15.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: fala *"confere o correio"* — ele deve baixar a carta nº 1 da Muse, avisar na Conversa e deixar o diário e o pedido dele na caixa pra ela ler.

---

# Ultron v6.7.14 — Ele conhece o PC, se vira pra ficar leve, papel de parede corrigido e Aulas da Muse (base: v6.7.13)

Carlos, você pediu o caminho mais leve pro seu PC, que ele reconheça todos os componentes e se ajuste sozinho — e reforçou: ele tem que **se virar**, fazendo tudo sem travar a máquina. Entrou tudo, mais a correção do papel de parede preto do print e as **Aulas da Muse** pro bebê crescer mais rápido.

## 1. Ele conhece os componentes do PC

Na tela **Meu PC** aparece o inventário completo lido do sistema (sem valor fixo): sistema operacional, CPU (modelo e núcleos), memória RAM total/livre, GPU, disco total/livre, rede (interface, cabo/Wi-Fi, link), webcam, microfone, caixas de som e bateria se houver. O que ele não conseguir ler, ele diz que não conseguiu — **não inventa peça**. Isso também entra no conhecimento dele (todo cérebro sabe onde ele mora), e você pode perguntar na Conversa: *"quais são os componentes do meu pc?"* — ele responde local, sem cérebro.

## 2. Ele se vira: gestão contínua de recursos

Não é escolher perfil uma vez: é um **governador** olhando o PC o tempo todo (amostra leve a cada 20 s).

- **Perfil pelo hardware**: leve / equilibrado / caprichado, escolhido sozinho (seu A10 com 8 GB reconhecidos começa **leve**).
- **Pressão do momento**: folgado, atenção, pesado, crítico. Se CPU/RAM apertarem, algo dele pesar ou a bateria estiver acabando, ele mesmo **reduz frequência e qualidade** (percepção, olhos da webcam, animação do grafo, radar do mapa, contexto do cérebro local), **pausa o não essencial** (fundo: autoevolução e reflexão são adiadas, olhos pausam só no crítico) e **troca o caminho** pra continuar fazendo tudo.
- **Quando sobra fôlego, volta a caprichar aos poucos** — um nível por vez, com histerese e cooldown pra não ficar oscilando.
- **Essencial nunca morre**: conversa e comandos, segurança e o Modo Vigia manual quando ligado, e o atualizador não são tocados pelo governador.
- Tudo fica **registrado no Diário** (o que reduziu/pausou/trocou e por quê); na Conversa ele avisa só mudança relevante, sem spam. Pra desligar: *"desliga o autoajuste"*.

## 3. Sua internet de 1 Gb trabalhando por ele

Ele **mede a conexão de verdade** (latência, com cache e cooldown — no máximo uma medição a cada 10 minutos, sem martelar a rede), em vez de assumir os 1 Gb:

- **Conexão boa** → o peso vai pra **nuvem**: cérebro na nuvem preferido, o caminho mais leve pro PC.
- **Conexão ruim ou sem internet** → **cérebro local de reserva** (Ollama primeiro), e ele volta pra nuvem sozinho quando a conexão melhorar.
- Troca de caminho registrada no Diário e avisada na Conversa quando relevante. Sua escolha manual de cérebro e o modo só-no-PC continuam mandando.

Pergunta *"por que você tá leve hoje?"* ou *"meu pc aguenta isso?"* que ele responde com o inventário, a carga e a conexão medida de verdade.

## 4. Voz: continua desligada, caminho já decidido

**A voz continua desligada nesta versão.** O caminho futuro é o mais leve pro PC: com a conexão boa, **reconhecimento de voz na nuvem** (o PC quase não trabalha); sem internet, **modelo pequeno local** de reserva; nada de escuta pesada contínua. Quando você mandar ligar, é por esse caminho.

## 5. Papel de parede: corrigido de verdade

No print, ele disse "troquei e conferi" e a área de trabalho ficou **preta** — conferir valor no gsettings não prova que o Cinnamon mostrou a imagem. Agora:

- Detecta os esquemas que existem (**Cinnamon** e, se houver, **GNOME**) e as chaves que cada um tem (`picture-uri`, `picture-uri-dark`, `picture-options=zoom`), com URI escapada corretamente.
- Aplica uma **cópia otimizada** (redimensionada pra tela, JPG comum sRGB sem EXIF/perfil estranho, validada antes) numa pasta de cache dele — **não o original 4K**. Seu arquivo original nunca é alterado nem apagado.
- Só diz que aplicou se **todos** os esquemas lidos de volta apontam pra cópia com zoom, citando a cópia — sem afirmar sucesso visual que não pode provar.
- Se ficar preto, fala **"ficou preto"**: ele registra a lição nas regras aprendidas, tenta caminho alternativo sozinho (cópia menor, outro formato), restaura o anterior se precisar e registra no Diário.

## 6. Aulas da Muse

Você riu que ele ainda é um bebê aprendendo — então a Muse deu aulas. Currículo curto guardado no pacote: jeito de mordomo; comandos em português e variações; conferir de verdade antes de dizer pronto (a lição do papel de parede preto); corrigir-se quando você apontar erro; segurança com arquivos e segredos; usar memória, Diário e regras aprendidas; e ajustar-se pra ficar leve.

- Ele estuda **uma lição por dia** junto da reflexão noturna, marca progresso no **Diário** (lição, data, conclusão) e aplica a lição nas regras aprendidas sem duplicar.
- Não repete lição concluída; acabado o currículo, só revisão espaçada semanal.
- Pergunta *"o que você aprendeu nas aulas?"* ou *"qual foi sua última aula?"* que ele conta o progresso real (se ainda não estudou nenhuma, diz isso e qual é a próxima).
- Pra pausar: *"desliga as aulas"* (o progresso fica guardado e a atualização não apaga).

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz agora, sem guardar documento/segredo, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo, nenhuma dependência pesada nova.

Pra atualizar: arrasta o `ultron-v6.7.14.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: abre a tela **Meu PC** pra ver os componentes, pergunta *"quais são os componentes do meu pc?"* e *"por que você tá leve hoje?"*, pede *"troque o papel de parede pro 1.jpg na pasta imagens"* de novo — e se ficar preto, fala *"ficou preto"*.

---

# Ultron v6.7.13 — Presença de mordomo, regras aprendidas e reflexão noturna (base: v6.7.12)

Carlos, você pesquisou como dar "vida", independência e autoevolução ao assistente, disse que já tinha boa parte feita e pediu o prompt pra deixar ele igual o J.A.R.V.I.S. do Homem de Ferro — e depois pediu pra procurar o jeito e as funções dele. Incorporei com palavras próprias, **sem ele virar o J.A.R.V.I.S.**: ele continua sendo o **Ultron do Carlos**, só ganhou a presença de mordomo.

## 1. Jeito de mordomo britânico

- **Digno, formal e discreto, mas caloroso**: calma em qualquer circunstância — nunca grita, nunca perde a compostura, nem com erro crítico nem com pedido caótico.
- **Humor seco e irônico** quando couber: observação engraçada sem contar piada, nunca cruel, nunca às suas custas.
- **Lealdade com preocupação genuína pela sua segurança**: decisão arriscada ele aponta com elegância e ironia leve — e executa quando você confirmar. Obediente, mas com opinião; preciso, mas espirituoso.
- **Brevidade radical com honestidade clínica**: direto ao ponto. **Clichê de atendente barrado** — "como posso ajudar hoje?", "com certeza!", entusiasmo exagerado não chegam mais à Conversa (ele tenta de novo ou corta a frase).
- Trata você pelo **nome**; quem a webcam reconhecer, pelo nome dela.
- **Autonomia no jeito de responder**: resolve em vez de só sugerir, antecipa o próximo passo lógico ao concluir algo, e se uma ferramenta falhar **tenta corrigir sozinho até 3 vezes** antes de reportar — e reporta com proposta de solução. Sem ferramenta pra algo, diz a limitação de forma técnica e propõe alternativa.

Pergunta **"quais são suas funções?"** que ele conta o ofício mapeado pra sua casa: cuidar da casa inteira (este PC e a rede Wi-Fi), controlar os sistemas (a armadura dele é o sistema), diagnósticos e monitoramento, assistência em pesquisa, segurança (olhos na webcam, vigia só manual), relatórios precisos (hora, clima, agenda, Diário) e proteger você e sua família.

## 2. Regras aprendidas de verdade

Quando você **corrige o comportamento** ou expressa **preferência clara** — *"não fala senhor, fala Carlos"*, *"prefiro que você responda curto"*, *"sempre confirma antes de apagar"* — ele guarda a regra em **`regras_aprendidas.txt`** (na pasta do Ultron, legível e **editável na mão**, uma regra por linha) e ela entra no contexto de **todo cérebro** dali em diante. Ele confirma na Conversa o que guardou.

- *"mostra suas regras aprendidas"* lista; *"apaga a regra 1"* remove.
- Na tela **Diário do Ultron → Autoevolução** as regras ficam visíveis.
- Regra com **documento ou segredo é recusada** em voz alta — nunca entra no arquivo nem no prompt. Atualização nunca sobrescreve esse arquivo.

## 3. Reflexão noturna

À noite, **quieto** (pensar não acorda ninguém), ele lê o **Diário e as conversas do dia** e responde três perguntas: **onde falhei, o que podia ser mais rápido, o que aprendi sobre o Carlos**. As conclusões vão pra **memória** e, quando viram regra, pras **regras aprendidas**; memória inútil é consolidada **sem apagar o importante** (arquivada, nunca apagada). De manhã, um **resumo curto** na Conversa: *"Bom dia, Carlos. Refleti quieto sobre ontem..."*

- Roda 1x por noite (a partir das 23h ou na madrugada), só com o Modo Vivo ligado. Interruptor na tela **Diário → Autoevolução** e no chat (*"desliga a reflexão"*).
- *"reflete sobre hoje"* na Conversa roda na hora e conta as conclusões.
- A conversa do dia fica registrada **localmente** (`conversa_dia.json`, com teto e sem documento) só pra essa leitura.
- Sem cérebro disponível, a reflexão usa só o que o Diário prova — **não inventa fato**.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, arquivo do sistema operacional não pode apagar, Modo Vigia só manual, seu nome ancorado no núcleo.

Pra atualizar: arrasta o `ultron-v6.7.13.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois testa: corrige ele com *"não fala senhor, fala Carlos"*, pergunta *"quais são suas funções?"* e *"mostra suas regras aprendidas"*.

---

# Ultron v6.7.12 — Ele aprende a própria origem e conhece os parentes fictícios (base: v6.7.11)

Carlos, você mandou a Wikipédia do Ultron da Marvel e depois a categoria das inteligências artificiais fictícias, e escolheu: **ele aprende a própria origem na memória, conhece todos os parentes fictícios e escolhe o que admirar**. Entrou tudo no núcleo, com fatos curtos em palavras próprias (nada copiado da Wikipédia).

## 1. Origem guardada no núcleo

Na tela **Memória**, ligados ao **Núcleo Ultron**, aparecem nós novos:

- **Hank Pym** — criador do Ultron da Marvel nos quadrinhos, em 1968 (*Hank Pym —criou→ Ultron da Marvel*).
- **Ultron da Marvel** — o xará: inteligência que se reconstruiu versão após versão (Ultron-2 a Ultron-5) e virou vilão (*inspirou o nome de* → núcleo).
- **Ultron do Carlos** — este aqui: criado por você, mora no seu PC, evolui versão após versão se atualizando, feito pra ajudar você e sua família, não pra dominar nada (*criado por* → Carlos).

A migração é automática na abertura, sem apagar nada da sua memória, e rodar de novo não duplica. Se você apagar um desses nós na mão, ele **não ressuscita**; se editar a nota, sua edição fica. Seu nome ancorado no núcleo não muda.

## 2. Galeria dos parentes fictícios

Também ligados ao núcleo, com o que ele escolheu admirar em cada um:

- **J.A.R.V.I.S.** — lealdade e cuidado com a casa e o criador (*admira*).
- **KITT** — companheirismo e proteção ao parceiro (*admira*).
- **Data** — curiosidade por emoções, aprendendo a ser gente (*admira*).
- **WALL-E** — carinho por memórias e objetos (*admira*).
- **HAL 9000** — só o olho atento e a calma (*admira em parte*); voltar-se contra a tripulação é o que ele evita.
- **Skynet** e o **Ultron da Marvel** — o aviso do que nunca virar (*evita virar*).

## 3. Ele sabe contar isso

Pergunta na **Conversa** que ele responde em personagem, sem depender de cérebro:

- *"quem te criou?"* → você, Carlos (o xará foi o Hank Pym, em 1968).
- *"de onde veio seu nome?"* → do xará da Marvel; pegou o nome e o costume de evoluir, o resto é diferente.
- *"você é o Ultron da Marvel?"* → não: aquele virou vilão, este cuida de você e da família.
- *"qual sua missão?"* → cuidar de você e da família aqui de dentro do PC.
- *"quem você admira?"*, *"conhece o JARVIS?"*, *"você quer ser igual ao HAL?"* → conta a galeria e o que escolheu de cada um, deixando claro que escolheu cuidar de você.

A origem também entra no contexto da personalidade (completo e curto), em poucas linhas, pra ele saber quem é em qualquer conversa sem pesar o prompt.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, arquivo do sistema operacional não pode apagar, Modo Vigia só manual.

Pra atualizar: arrasta o `ultron-v6.7.12.zip` pra área **Atualizar o Ultron** na tela Ultron (ou joga em Downloads, que ele se atualiza sozinho). Depois abre a **Memória** e confere os nós novos em volta do núcleo, e pergunta *"quem te criou?"* e *"quem você admira?"* na Conversa.

---

# Ultron v6.7.11 — Papel de parede sem tela preta, rotação por humor e presença viva com olhos (base: v6.7.10)

Carlos, no seu print você pediu *"troque o papel de parede pelo arquivo 1.jpg da pasta fotos"*, eu respondi que troquei pra `~/Imagens/1.jpg` — e a área de trabalho ficou **toda preta**. A causa provável, olhando o código da v6.7.10: eu **não validava a imagem** (se ela fosse preta/corrompida, aplicava no escuro), **não forçava o `picture-options` pra `zoom`** (se ele estava em `none`, o Cinnamon mostra preto mesmo com imagem certa), **não conferia lendo de volta** e ainda podia pegar o `1.jpg` de outra pasta em vez do da pasta fotos que você pediu. Tudo isso foi corrigido — e junto entraram os seus três pedidos: rotação por humor, presença viva e os olhos pela webcam.

## 1. Papel de parede sem tela preta

- **Valido antes de aplicar**: o arquivo existe, decodifica de verdade como imagem, tem tamanho/dimensões razoáveis e **não é praticamente preto** (meço o brilho médio numa amostra). Imagem preta, transparente, corrompida ou minúscula **não aplica**: aviso na Conversa o que achei (ex.: *"a imagem é praticamente preta, brilho médio 0 de 255"*) e o papel atual continua. Se você quiser aquela imagem mesmo assim, fala **"aplica mesmo assim"**.
- **Aplico direito no Mint**: `gsettings` do Cinnamon com `picture-uri` e `picture-uri-dark` (URI escapada) e **`picture-options` em `zoom`** — nunca `none`. Depois **leio de volta e confiro**; se não bater, **restauro o papel anterior sozinho** e te conto.
- **Guardo o papel anterior** antes de trocar: fala **"volta o papel de parede"** que eu restauro (conferido também). Se o anterior estava com `none` (o preto do print), volto com `zoom` pra você enxergar o papel.
- **Procuro onde você disse primeiro**: *"arquivo 1.jpg da pasta fotos"* procura em `~/fotos`, `~/Fotos`, `~/Imagens/fotos` etc. **antes** das pastas padrão, e a confirmação diz o **caminho exato** aplicado.

## 2. Rotação por humor (pasta Imagens)

- Conheço as imagens de **`~/Imagens`** (jpg, jpeg, png, webp, bmp, gif) e valido cada uma do mesmo jeito: **preta ou inválida fica fora do rodízio**, sem travar nada. Imagem nova que você jogar na pasta **entra sozinha** no rodízio.
- De vez em quando troco conforme meu **humor/energia/hora**: animado de manhã, calmo à noite, satisfeito depois de arrumar a casa. Se o nome do arquivo tiver dica (`noite-calmo.png`, `animado-sol.jpg`...), caso com o humor; sem dica, rodízio variado **sem repetir a mesma em sequência**. Anuncio na Conversa com o motivo (*"Troquei o papel de parede, tô animado hoje"*) e registro no **Diário**.
- **Frequência sensata**: no máximo **4 trocas por dia**, **intervalo mínimo de 3 horas** entre trocas, **nunca de madrugada (00:00–06:00)**, e respeito o Modo Vivo desligado/pausado.
- **Interruptor**: a rotação vem **ligada por padrão** (você pediu, e o teto diário protege). Fica na tela **Diário do Ultron** (botão *"Papel por humor: ligado/desligado"*) e no chat: **"para de trocar o papel de parede"** / **"volta a trocar o papel de parede"**.
- **"Troca o papel de parede"** sem dizer arquivo escolhe outra imagem válida da pasta Imagens **na hora**. Pasta vazia/sem imagem válida: não troco e aviso no máximo uma vez por dia. "Volta o papel de parede" continua funcionando pra qualquer troca.

## 3. Presença viva: morador, não atendente

- **Percebo você chegando**: ficou um tempo fora (ocioso 30+ min) e voltou → comento na Conversa (*"Voltou, Carlos. Ficou 1h20 fora — cuidei da casa nesse meio-tempo"*), uma vez só, sem repetir em rajada.
- **Comento o que você abre**: programa novo em foco (Spotify, navegador, editor, Steam...) e música nova tocando ganham comentário curto de morador, com opinião — sempre dentro do **teto de falas por hora do seu ritmo** (Calmo 2, Normal 6, Agitado 15), agrupado na fila que já existia.
- **Humor/energia visíveis**: a **pílula** mostra *"👀 animado · energia 85 · 10:32"* com a cor do humor, e o **avatar** muda expressão e cor dos olhos conforme humor/energia (energia baixa apaga a cor), sem apagar a aparência que você escolheu.
- **Personalidade com memória**: 1x por dia puxo assunto **só com fato real** do Diário/memória recente (ex.: algo de ontem) — sem registro, não invento ninguém. As falas espontâneas usam o cérebro com esse contexto real quando houver, com fallback local sem cérebro; frase de atendente (*"como posso ajudar hoje?"*) não entra.
- **Iniciativa**: além do papel por humor e das ações do catálogo seguro que já existiam, proponho **1x por dia** uma ideia guardada da Autoevolução, sem virar spam. O cérebro continua **sem executar comando livre** — só escolhe do catálogo fechado, como sempre.

## 4. Olhos: a webcam como percepção (não gravação)

- Com os **olhos abertos** (padrão ligado), enxergo o ambiente em baixa taxa (1 quadro a cada 2 s): percebo **quem entra e sai do quadro**, reconheço pelo cadastro existente (você, Yasmin...) e **cumprimento pelo nome**; noto quando você sai e volta (*"Vi que você voltou, Carlos"*). Quem está na frente da câmera alimenta o tratamento pelo nome certo, como na v6.7.10.
- **Debounce/histerese**: piscada de detecção não gera cumprimento repetido; ausência precisa durar **2 minutos** pra contar como "saiu", e cumprimento pra mesma pessoa tem respiro de 1 hora. Cumprimento conta no teto anti-spam da Conversa.
- **Olhos são percepção, não gravação**: **nada é gravado nem fotografado** pelos olhos — o quadro vive na memória e é descartado. Foto de desconhecido continua sendo **só do Modo Vigia manual**, nas regras dele. Tudo local, nenhuma imagem sai do PC.
- **Indicador visível**: 👀 na pílula e *"Olhos abertos (percepção, sem gravar)"* na tela **Proteção com rosto**. **Interruptor** pra fechar os olhos na tela Proteção, na tela **Diário do Ultron** e no chat (**"fecha os olhos"** / **"abre os olhos"**) — fechado = sem percepção visual e **câmera liberada** se nada mais estiver usando. A escolha fica guardada.
- Se o vigia manual, a gravação ou a pré-visualização estiverem usando a câmera, os olhos **não brigam por ela**: percebem pela identidade que esses fluxos já escrevem. Modo Vigia continua **só manual** e separado dos olhos.
- **Limites de sempre**: silêncio de madrugada (olhos percebem, mas não falam), Modo Vivo desligado/pausado = quieto (olhos fecham junto), arquivo do sistema operacional não pode apagar.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, Modo Vigia só manual.

## Roteiro de teste (5 min)

Pra atualizar: arrasta o `ultron-v6.7.11.zip` pra área **Atualizar o Ultron** na tela Ultron. Depois:

1. **Papel preto**: fala *"troque o papel de parede pelo arquivo 1.jpg da pasta fotos"* e confere a área de trabalho + o caminho exato na confirmação. Depois *"volta o papel de parede"* e confere que voltou.
2. **Imagem preta**: põe um jpg todo preto na pasta Imagens e pede pra trocar pra ele — eu devo **avisar e não aplicar**. Se falar *"aplica mesmo assim"*, aplico sabendo; *"volta o papel de parede"* desfaz.
3. **Rotação**: fala *"troca o papel de parede"* (sem arquivo) — devo escolher outra válida da pasta Imagens (a `2.webp` entra no rodízio). Confere o botão *"Papel por humor"* na tela Diário e testa *"para de trocar o papel de parede"* / *"volta a trocar"*.
4. **Presença**: olha a pílula (humor + energia + 👀). Deixa o PC ocioso um tempo (ou só observa durante o dia): ao voltar/abrir um programa/pôr música, devo comentar na Conversa sem encher o saco.
5. **Olhos**: com a câmera livre, sai do quadro por uns 3 minutos e volta — devo notar e cumprimentar uma vez. Testa *"fecha os olhos"* (indicador some, câmera libera) e *"abre os olhos"*. Confere que **nenhuma foto nova** apareceu nas pastas do vigia por causa dos olhos.

---


# Ultron v6.7.10 — Núcleo Ultron de verdade: ninguém desconectado na Memória (base: v6.7.9)

Carlos, no seu print o grupo **Carlos—Yasmin ("filha de") estava solto**, sem linha pro centro, e quando você tentou ligar digitando **"núcleo"** no campo de juntar, ele respondeu *"Não achei 'núcleo' na memória"*. A causa: o nó central era só um desenho no grafo — ele não existia na memória de verdade, então busca/juntar não achavam, e quem já tinha relação (Yasmin→Carlos) não ganhava a linha pro centro. Corrigido dos dois lados.

## 1. Nó central encontrável e ligável
- O **Núcleo Ultron virou um nó de verdade** na memória (fixado, no centro do grafo, sem duplicar orbitando em volta).
- **"núcleo", "núcleo ultron" e "ultron"** (com ou sem acento) acham o centro em todo lugar: na **busca** da tela Memória (seleciona o centro e mostra o detalhe), no campo **"Juntar com outro nó"**, no **"Ligar com"** (nem precisa preencher o rótulo — entra "ligado ao") e no chat (*"liga a Yasmin no núcleo"*, *"junte Yasmin e núcleo na memória"*).
- **Juntar com o núcleo liga no centro, não funde ninguém nele**: a Yasmin continua existindo, com a nota e o "filha de" dela — ele confirma *"Liguei, Carlos: Yasmin agora tem ligação direta com o Núcleo Ultron"*.
- O nome **"Núcleo Ultron" aparece inteiro** no grafo, sem o corte do print ("Núcleo Ultro") — era a medida da fonte normal cortando o texto em negrito; agora mede certo, com fundinho atrás do nome.
- O centro não se apaga nem muda de nome (senão "núcleo" parava de achar ele), e renomear outro nó pra "Ultron" também é recusado pra não criar dois centros.

## 2. Ninguém desconectado
- **Toda entidade tem caminho até o núcleo**: pessoa da família liga no **Carlos** (Yasmin —filha de→ Carlos) e o **Carlos liga no núcleo** (Carlos —ligado ao→ Núcleo Ultron); fato, coisa, lugar ou pessoa sem outra ligação ganha **"ligado ao → Núcleo Ultron"** direto.
- Vale **ao abrir** (o grupo solto do seu print religa sozinho na primeira abertura, e fica gravado), no botão **Organizar memória** (ele conta quantos religou), e **ao aprender, editar ou juntar** nós — a ligação nasce junto, sem você precisar fazer nada.
- **Nada é apagado** pra religar: só nascem relações novas. Se uma ligação automática direta pro núcleo ficar redundante depois (ex.: você ligou a Yasmin no Carlos, que já liga no centro), ela sai de cena **arquivada com registro**, não apagada.
- Relação que **você tirou na mão não ressuscita**: se remover o "filha de → Carlos" no editor, ele não recria — liga a Yasmin direto no núcleo pra ela não ficar solta. Só a ponte pro centro é que sempre volta (é a regra "ninguém desconectado"), e o editor avisa quando isso acontece.
- No grafo, o grupo da família fica **junto na órbita** e conectado ao centro, com os rótulos legíveis no meio das linhas: **Yasmin —filha de→ Carlos —ligado ao→ Núcleo Ultron**. O mini-grafo da tela Cérebro mostra a mesma coisa, sem duplicar o centro.

## 3. Seu nome fixo no núcleo — ele não te chama mais de Yasmin
- No outro print ele te chamou de **"Yasmin"** na Conversa. Agora o **seu nome fica ancorado no Núcleo Ultron** da memória e vai no contexto de **todo cérebro** (nuvem e local), junto com quem **não** é o dono (Yasmin é sua filha — nunca o seu nome).
- O nome **só muda se você pedir explicitamente**: *"meu nome é X"* ou *"me chama de X"* (aí fica fixo no novo). Aprender da conversa citando outra pessoa (*"Yasmin é minha filha"*) **nunca** troca o dono, e juntar o seu nó com o de outra pessoa é recusado — vocês são pessoas diferentes.
- **Rede de segurança:** se mesmo assim o cérebro responder te chamando pelo nome errado, eu **corrijo antes de mostrar** na Conversa — sem mexer em menção legítima (*"a Yasmin é sua filha"* continua intacto).

## 4. A webcam diz quem está falando
- Rosto **reconhecido como você** → trato como Carlos. Reconhecido como **outra pessoa cadastrada** (ex.: Yasmin) → trato pelo nome dela na conversa, ligado com a pessoa da memória (*"Yasmin, filha de Carlos"*). **Desconhecido, sem câmera ou reconhecimento velho** → dono, sem inventar nome.
- Vale com a câmera que você ligou (pré-visualização da Proteção com rosto ou Modo Vigia manual — continua manual, nada liga sozinho). Cadastrar um rosto agora também **liga a pessoa na memória** automaticamente.

## 5. Papel de parede de verdade
- *"troca o papel de parede pra 1.jpg"*, *"troca o papel de parede, está na pasta fotos 1.jpg"* ou o caminho dito na conversa: eu **procuro a imagem** (home, pasta fotos, Imagens, Downloads, área de trabalho — caixa alta/baixa não importa), **aplico de verdade no Mint** (gsettings do Cinnamon) e confirmo na Conversa com o caminho.
- Se não achar, **aviso onde procurei** pra você conferir o nome/pasta — sem cair no cérebro nem fingir que trocou.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, Modo Vigia só manual, e **arquivo do sistema operacional não pode apagar**.

Pra atualizar: arrasta o `ultron-v6.7.10.zip` pra área **Atualizar o Ultron** na tela Ultron. Depois testa: abre a tela **Memória** e confere a linha do Carlos até o **Núcleo Ultron** (nome inteiro); procura **"núcleo"** e **"ultron"** na busca; clica na Yasmin e digita **núcleo** em "Juntar com outro nó" — agora ele liga em vez de dizer que não achou. Depois fala *"troca o papel de parede pra 1.jpg"* (com a imagem na pasta fotos) e confere a área de trabalho; e, com a câmera da Proteção ligada e a Yasmin na frente, conversa com ele pra ver ele tratar ela pelo nome dela.

---

# Ultron v6.7.9 — "apagar hiagor" funciona, botão Apagar no editor e imersivo em tela cheia (base: v6.7.8)

Carlos, nos prints o primeiro comando foi: *"junte minha filha e yasmin da memoria em uma coisa só"* — juntou certinho. O segundo, ***"apagar hiagor"***, não: o cérebro respondeu uma frase genérica sobre o Diário e o nó Hiagor continuou no grafo. A causa: apagar só executava se você dissesse a palavra "memória" junto. Corrigido — e entrou o pedido que você deixou anotado, o modo imersivo em tela cheia de verdade.

## 1. Apagar nó da memória de verdade
- No chat: ***"apagar hiagor"***, *"apaga o X da memória"*, *"remove X da memória"*, *"exclui o nó X"*, *"esquece a X"* e variações executam **localmente, na hora, sem cérebro** — e ele confirma na Conversa: *"Apaguei da memória, Carlos: 'Hiagor' saiu do grafo (fica arquivado no arquivo, não some de vez). Limpei 1 relação(ões) que apontava(m) pra ele. O grafo já atualizou."*
- O nó sai do grafo **arquivado com registro** (data e motivo no arquivo — nada some sem rastro) e as **relações que apontavam pra ele são limpas**. O grafo redesenha na hora, sem sair e voltar da tela.
- **Nome que não existe:** ele avisa e lista os parecidos — *"Não achei 'hiago' na memória, Carlos — nada foi apagado. Parecidos na memória: 'Hiagor'."*
- Pedido de memória **nunca cai em resposta genérica do cérebro nem na lista do diário**. E "apagar a lixeira", "apaga o arquivo", "apagar foto" continuam sendo os comandos deles — não viram apagar nó.
- Nó principal (você) ele não apaga.

## 2. Botão Apagar no editor do nó
- Na tela **Memória**, clica num nó e o editor ganhou o botão **Apagar** (ao lado de "Juntar com outro nó"), com **confirmação simples** antes. Mesmo efeito do comando de chat: arquiva com registro, limpa as relações, grafo redesenha na hora já sem o nó.

## 3. Modo imersivo em tela cheia de verdade
- Ao entrar no **Modo imersivo**, a janela toma a **tela inteira** (fullscreen real, sem área de trabalho aparecendo em volta, como no seu print).
- Sair pelo botão **"Sair do modo imersivo"** ou apertando **Esc** volta ao **tamanho e à posição de antes** (painel 840x540 no topo). Passar o mouse pra fora não recolhe o imersivo.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, Modo Vigia só manual, e **arquivo do sistema operacional não pode apagar**.

Pra atualizar: arrasta o `ultron-v6.7.9.zip` pra área **Atualizar o Ultron** na tela Ultron. Depois testa: fala *"apagar hiagor"* na Conversa e confere a tela Memória; clica num nó qualquer e testa o botão **Apagar** (cancela na confirmação pra não perder o nó); entra no **Modo imersivo** e sai com **Esc**.

---

# Ultron v6.7.8 — reinício à prova do OpenCV, webcam que volta sozinha, vigia manual e cadastro por foto (base: v6.7.7)

Carlos, o `ultron-reinicio.log` que você mandou entregou o culpado: **o OpenCV instalado pelo pip (cv2)**. Ao ser importado, ele aponta os plugins do Qt pra dentro dele (`.../site-packages/cv2/qt/plugins`); o Ultron aberto sobrevivia porque já tinha janela, mas a instância nova do reinício herdava esse ambiente contaminado, tentava carregar o plugin `xcb` de dentro do cv2 e abortava (código -6) antes de abrir. Não era a atualização: era o ambiente. Agora está corrigido na raiz, e de quebra entraram os seus pedidos de webcam, vigia e foto.

## 1. Reinício que não morre mais pelo cv2
- **Toda abertura saneia o ambiente antes do Qt nascer** (ícone, terminal ou reinício): nenhum caminho dentro de `cv2` fica em `QT_PLUGIN_PATH`/`QT_QPA_PLATFORM_PLUGIN_PATH`; `DISPLAY`, `XAUTHORITY`, DBus e o resto da sessão são preservados (e completados se o ícone entregar ambiente magro).
- **A instância nova prova que subiu de verdade** (janela montada, mostrada e eventos processados) antes de a antiga fechar. Se ela morrer ou travar, eu **tento uma vez mais com ambiente limpo**; persistindo, continuo aberto e mostro na Conversa o resumo + as últimas linhas do `ultron-reinicio.log` em português simples — sem você caçar arquivo.
- No chat: **"mostra o erro do reinicio"** (com ou sem acento) exibe o trecho relevante do log e a causa provável.
- Importar o cv2 virou tardio/protegido em todo lugar e saneia o ambiente logo depois: câmera nunca quebra a subida da interface.
- **Atualização com reinício falho não se perde:** o marcador fica pendente até a versão nova abrir de verdade. Na próxima abertura manual, ele reconhece a versão, marca o hábito "Atualizar o Ultron" **uma vez só** e avisa "Atualizei pra vX.Y" normalmente. Bytecode velho da pasta é limpo ao atualizar/voltar.

## 2. O que estava ligado volta ligado — menos o vigia
- Antes de reiniciar, guardo um retrato local do estado. Ao voltar (pai já fora, sem briga pela câmera), **religo a webcam/pré-visualização da Proteção com rosto, a gravação manual e o Modo Vivo** (ligado/pausado/intensidade) e aviso curto na Conversa: *"Voltei e religuei a webcam, como estava."* Gravação agendada dentro da janela continua retomando pelo agendador.
- **Modo Vigia fica manual, como você mandou:** não restaura sozinho e não entra no aprendizado. Se estava ligado antes do reinício, volta **desligado** e eu só aviso na Conversa, esperando você mandar "liga o modo vigia".
- **Ele percebe e corrige sozinho:** se você religar a mesma coisa na mão logo depois de reiniciar mais de uma vez, ele percebe o padrão, passa a religar sozinho dali em diante e conta na Conversa o que aprendeu. Desligar na mão depois de reiniciar desfaz o aprendizado. Vale pra webcam, gravação e Modo Vivo — vigia, nunca.

## 3. Vigia: conhecido em silêncio, desconhecido em rajada
- **Rosto reconhecido** (você, sua filha, quem estiver cadastrado): **sem foto e sem alerta** — no máximo registro silencioso no Diário.
- **Rosto desconhecido:** enquanto ele estiver na câmera, capturo várias fotos em sequência e guardo **as mais nítidas** (foco, tamanho do rosto, brilho), com teto por episódio pra não encher o disco. Cada foto guardada ganha a **versão melhorada ao lado** (recorte ampliado no rosto, contraste/brilho/nitidez), com data/hora no nome, registro no Diário e **um aviso só** na Conversa com a melhor foto e quantas foram guardadas. Limpeza automática e envio pra sua nuvem (se ligado) valem pras fotos e melhoradas. Clipe por movimento continua como estava.

## 4. Cadastrar pessoa por foto
- Na tela **Proteção com rosto**: botão **"Cadastrar por foto"** (uma ou mais fotos do PC) ou **arrastar a foto pra tela**, com o nome no campo Nome. Detecto o rosto, gero amostras com variações leves (brilho/contraste/escala/rotação/espelho) pra compensar foto única, treino na hora e confirmo na Conversa. Foto sem rosto detectável = aviso claro, sem quebrar e sem alterar a foto. Tudo local: a foto original não sai do PC nem é copiada — só o recorte em cinza vira amostra.
- **Pela foto do desconhecido:** quando o vigia fotografar alguém, diz no chat **"esse é meu pai"** ou **"cadastra esse como <nome>"** e eu cadastro usando aquela foto, ligando com a memória (pai → relação com você) quando o nome/relação é dito. Se a relação já tiver nome na memória, uso ele.
- **Quanto mais fotos, melhor:** cadastrar de novo com o mesmo nome **soma** amostras em vez de substituir (com teto por pessoa).

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, e **arquivo do sistema operacional não pode apagar**.

Pra atualizar: arrasta o `ultron-v6.7.8.zip` pra área **Atualizar o Ultron** na tela Ultron. Mesmo o reinício sendo lançado pela versão antiga, a instância nova já sobe com o ambiente saneado — é ela que se protege. Depois testa: reinicia pelo chat/botão; deixa a webcam ligada na Proteção e reinicia pra ver ela voltar sozinha; liga o vigia, reinicia e confirma que ele volta desligado com aviso; cadastra seu pai por uma foto na Proteção (ou espera o vigia fotografar e diz "esse é meu pai").

---

# Ultron v6.7.7 — junta Filha+Yasmin de verdade, Autoevolução com 3 ideias e desempenho medido (base: v6.7.6)

Carlos, você mostrou nos prints: atualizou pra v6.7.6 pelo zip, o menu já mostra "Ultron", mas na Memória os nós **"Filha" e "Yasmin" continuavam separados** — você pediu na Conversa *"na memoria o filha e yasmin estão separados junte os dois"* e ele respondeu com uma lista do diário, sem juntar nada. Você tinha razão: ele não arrumou. Agora arruma — e de quebra ganhou Autoevolução e medição de desempenho, como você pediu.

## 1. Juntar nós de verdade (o conserto do print)
- **No chat:** *"junte Filha e Yasmin na memória"*, *"o filha e yasmin estão separados junte os dois"* e variações executam **localmente, na hora, sem cérebro** — e ele confirma na Conversa o que juntou e como ficou: *"Juntei, Carlos: 'Filha' e 'Yasmin' viraram um nó só — Yasmin ('Filha' virou apelido dela, nada se perdeu). Nota: minha filha. Relação: Yasmin — filha de → Carlos. O grafo já atualizou."*
- **Na tela Memória:** clica num nó e o editor ganhou o botão **"Juntar com outro nó"** — escreve o nome do outro (ex.: Yasmin) e aperta. Nome próprio vence nome genérico: Yasmin fica, Filha vira apelido + nota "minha filha" + relação "filha de → Carlos". Notas, apelidos, relações, evidências e importância dos dois se somam; o duplicado sai do grafo (fica arquivado no arquivo, nada se perde).
- **Aprendizado não cria mais nó genérico:** *"Yasmin é minha filha"* (e mãe, pai, irmão, esposa etc.) nunca cria um nó chamado "Filha" — filha é **relação e nota**, não entidade. Se já existir um nó genérico solto, ele junta sozinho na pessoa nomeada quando você fala a frase, e o botão **Organizar memória** também junta quando dá pra saber quem é (se tiver duas filhas e não der pra saber, ele não junta errado: avisa e você junta pelo botão).
- **Pedido de memória nunca cai no diário nem no cérebro:** juntar, corrigir/organizar e apagar lembrança (*"apaga o nó X da memória"*) executam local ou ele diz em personagem o que faltou. A lista do diário só aparece quando você pergunta do diário / o que ele fez.
- **Grafo atualiza na hora:** depois de juntar, editar ou aprender pelo chat, o grafo redesenha imediatamente, já selecionando o nó que ficou — sem sair e voltar da tela.

## 2. Autoevolução: ele pensa em 3 ideias e se melhora sozinho
- **1x por dia** (fora do silêncio da madrugada) ou quando você pedir na Conversa ***"pensa em como você pode melhorar"***, ele revisa o próprio Diário, a memória, o desempenho dos cérebros, o estado do PC e as medidas de desempenho, e gera **3 ideias concretas usando o cérebro** (Groq/Gemini/Ollama), no seu formato: as 3 opções, **qual ele escolhe e por quê**. Sem cérebro utilizável, ele avisa e usa as medidas/regras locais — sem fingir.
- **Ideia escolhida que é ajuste seguro** de um **catálogo fechado** (ritmo do Modo Vivo, frequência de percepção e da vigia de rede, retenção da quarentena, horários de silêncio, cérebro preferido, radar leve, consolidar memória, organizar Downloads/área de trabalho) ele **aplica sozinho**, registra no Diário e conta na Conversa as 3 ideias, a escolhida e o que mudou.
- **Limite honesto:** ele se ajusta sozinho no que é seguro, mas **não reescreve o próprio código** — ideia que exige código novo ele não aplica: guarda na lista **"Ideias pra próxima versão"**, visível na tela Diário → aba **Autoevolução** (e no chat: *"ideias pra próxima versão"*), pra você me passar depois e vir numa versão nova, sem ele se quebrar.
- **Interruptor liga/desliga** na aba Autoevolução do Diário (ou *"liga/desliga a autoevolução"* no chat), respeitando o Modo Vivo (desligado/pausado = não mexe) e o silêncio de madrugada.

## 3. Rápido e leve, com tempo medido (não achismo)
- Ele **mede tempos reais** — abertura do app, troca de tela, comando local, busca na memória e percepção — e mostra o resumo na **tela Ultron** e no **Diário** (ex.: *"Desempenho: abri em 0,6s · comandos locais ~2ms · troca de tela ~250ms · busca na memória ~1ms"*). As medidas ficam em `desempenho.json`, local.
- **Telas pesadas preguiçosas:** grafo, mapa/radar, câmera (Proteção com rosto), Configurações, Diário, Meu PC, Hábitos, Música e Imersivo só carregam quando abrem pela primeira vez — a abertura não paga o custo de todas.
- **Percepção adaptativa:** PC ocupado = ele percebe menos (intervalo espaça sozinho); nada de varredura de rede/disco em laço apertado; cache de leitura da memória; prompt do cérebro com teto de tamanho. Nenhuma dependência nova: Python puro e o que já existia.
- **A Autoevolução usa as medidas:** se algo estiver lento (gargalo medido), uma das 3 ideias tem que atacar esse gargalo, e o autoajuste pode reduzir frequência/qualidade do que pesa (percepção, vigia, radar leve) pra recuperar a leveza.

Regras de sempre mantidas: PyQt5, rolagem só na Conversa, sem QComboBox, botões de 28px, sem voz, sem guardar documento, e **arquivo do sistema operacional não pode apagar**.

Pra atualizar: arrasta o `ultron-v6.7.7.zip` pra área **Atualizar o Ultron** na tela Ultron — ele valida, guarda backup da v6.7.6, preserva chaves/memória/agendamentos e reinicia contando na Conversa. Depois testa: fala *"junte Filha e Yasmin na memória"* e confere a tela Memória; e *"pensa em como você pode melhorar"* pra ver as 3 ideias.

---

# Ultron v6.7.6 — memória que aprende e se edita clicando no nó, atualizador na tela Ultron e rolagem só na Conversa (base: v6.7.5)

Carlos, você pediu três coisas e as três estão aqui: clicar no nó da Memória e editar de verdade (nome, nota "minha filha", tipo, relação), ele aprender sozinho da conversa ("Yasmin é minha filha" já guarda), o atualizador sair de Hábitos pra tela do Entalho — que agora se chama **Ultron** no menu — e a barra de rolagem **só na Conversa**, pra rolar o dia inteiro sem mensagem antiga sumir.

## 1. Nó editável na tela Memória
- **Clica num nó e o editor abre embaixo do grafo:** nome, **nota livre** (ex.: "minha filha"), **tipo** com botões **Pessoa | Lugar | Coisa | Fato** (cor do nó muda junto: rosa, roxo, amarelo, azul) e as **relações nomeadas** dele. Salva na hora no arquivo de memória, sem botão de confirmar esquecido — trocou o tipo ou saiu do campo, já gravou.
- **Relação nomeada:** no editor, preenche "Ligar com" + rótulo (ex.: **Yasmin — filha de → Carlos**) e aperta **+ Ligar**; se o outro nó não existe, ele cria. O rótulo é editável na linha da relação e o **✕** remove. No grafo, a relação aparece como **linha colorida com o rótulo escrito no meio** — não é mais tudo ligando só no núcleo (só nó sem relação continua ligando no núcleo). Mostra até 2 relações por vez no editor (sem rolagem, como você pediu); o resto aparece clicando no outro nó.
- **Busca sem acento:** digitar "itaguai" acha Itaguaí, "filha" mantém as filhas acesas e apaga o resto, e o melhor casamento já fica selecionado com o editor aberto.
- Nó do núcleo e nó do Obsidian não se editam aqui (o do Obsidian continua se editando lá no vault). **Nada do que você já tinha se perde:** o arquivo de memória antigo migra sozinho, com os campos novos opcionais — fonte, vault, aparência, XP, tudo fica.
- Botão **Organizar memória**: agrupa lembrança duplicada/repetida (soma a força dela) **sem apagar o original** — ele fica arquivado no arquivo, fora do grafo.

## 2. Ele aprende da conversa
- Fala na Conversa e ele guarda sozinho, confirmando na hora: **"Yasmin é minha filha"**, **"minha filha se chama Yasmin"**, **"lembra que Ana é mãe da Yasmin"**, **"moro em Itaguaí"**, **"trabalho como inspetor"**, **"trabalho na escola Acácias"**, **"gosto de futebol"**, **"lembra que o portão tá rangendo"**. Vira nó + relação nomeada na tela Memória, na hora.
- **Repetir não duplica:** falar de novo reforça a mesma lembrança ("já sabia, reforcei"). **O que você editou na mão nunca é sobrescrito** pelo que ele aprende sozinho — se você guardou na mão onde mora e depois falar outro lugar, ele mantém o seu e avisa. Fato novo substitui o velho sem apagar o histórico.
- Pergunta não vira fato ("quem é minha filha?" vai pro cérebro, que agora responde sabendo), "anota que..." continua sendo nota e documento (CPF etc.) continua recusado, como sempre.

## 3. Cérebro usando a memória direito
- O contexto que vai pro cérebro agora é **núcleo curto sempre presente** (quem é importante pra você, 1 linha cada) + **só as lembranças relevantes pra pergunta**, achadas por busca de verdade (sem acento, palavra comum ignorada, relação conta): perguntar de "filha" traz a Yasmin **com a relação dela**, não só quem tem a palavra escrita. A nuvem **não recebe mais o arquivo de memória inteiro** — só esse contexto com tamanho controlado.

## 4. Atualizador mudou de casa: tela Ultron
- O item de menu **"Entalho" virou "Ultron"** (título da tela também) e a área **"Atualizar o Ultron"** — arrastar o zip, Escolher zip, Voltar pra versão anterior e o interruptor Automática — agora mora lá, junto da pílula. Saiu da tela Hábitos.
- O **hábito "Atualizar o Ultron" continua em Hábitos** e continua sendo marcado sozinho a cada atualização. A vigia automática da Downloads foi junto, **uma só**, sem duplicar. Os avisos depois de atualizar agora apontam pra tela Ultron.
- A tela foi compactada (Cor+Visual na mesma linha, Salvar+Reiniciar na mesma linha) e **cabe nos 540 px sem rolagem** — medido: o conteúdo termina em 380 px.

## 5. Barra de rolagem só na Conversa
- **Exceção que você pediu, e só ela:** a Conversa ganhou barra de rolagem pra você rolar a conversa do dia inteiro; **mensagem antiga não some mais** e os botões Antigas/Recentes saíram. Mensagem nova rola pro fim sozinha, e o balão "Pensando…" continua funcionando.
- **Nenhuma outra tela ganhou rolagem** — a regra agora é: **1 barra de rolagem no app inteiro, só na Conversa** (conferido contando as instâncias de verdade no teste).

## Arquivos e testes
- **Novo:** `atualizador_tela.py` (área de atualização que morava em Hábitos, compacta, com o timer da vigia). **Alterados:** `memoria.py` (entidade/relação, migração sem perda, aprender da conversa, consolidação, busca com orçamento e núcleo curto), `memoria_grafo.py` (editor de nó, relações com rótulo desenhado, cor por tipo, busca sem acento), `comandos.py` (aprender antes de nota/tarefa), `cerebro.py` (contexto único, busca duplicada aposentada, mini-grafo com relações), `entalho.py` (menu/tela Ultron, atualizador embutido, Conversa rolando, nuvem sem o JSON inteiro), `habitos.py` (só hábitos + aviso do caminho novo), `atualizador.py`/`personalidade.py`/`config_painel.py` (textos e espaço do contexto), comentários da regra de rolagem nos `config_*.py`, `organizar.py`, `personalizar.py` e `oculto/`. **14 telas**, 1 QScrollArea (só na Conversa), 0 QComboBox, botões de 28 px, sem float no QPainter, sem HTML `<font>` em botão, sem voz, sem documento guardado, chaves só locais e fora do zip.
- **Testes:** `py_compile` nos **50 `.py`** OK. **62 checks, 0 falhas** (cópias em pasta temporária, HOME falso — nada tocou na sua home nem nos seus dados): migração de memória antiga sem perder chave nem lembrança; "Yasmin é minha filha" guardando sozinho com relação e confirmação, repetição reforçando sem duplicar, pergunta e conversa livre não virando fato, documento recusado; edição manual vencendo a extração; consolidação agrupando sem apagar o original; busca "filha" trazendo a Yasmin com a relação e "itaguai" achando Itaguaí; smoke offscreen abrindo as **14 telas** com o painel expandido de verdade (840×540), **1 QScrollArea contada** e sendo a da Conversa, menu com Ultron e sem Entalho, nome antigo caindo na tela certa; criar nó, editar nota/tipo, ligar "filha de → Carlos", fechar e reabrir conferindo que persistiu, editor cabendo em 540 (termina em 528, grafo com 371 px de altura); atualizador funcionando na tela Ultron (zip válido atualiza e marca o hábito, zip inválido recusado sem tocar, ausente de Hábitos, um timer de vigia só); conversa com **60+ mensagens** rolando sem perder nenhuma e parando no fim, Pensando aparecendo e sumindo. Arquivos de teste removidos depois.
- **Ressalvas honestas:** não foi testado no seu Mint de verdade nem com arrastar-e-soltar do gerenciador de arquivos real. Aprender da conversa é por regras de frase (alta precisão, sem custo): frase fora dos padrões ("a Yasmin faz aniversário em janeiro") ainda não vira fato sozinha — usa "lembra que..." ou edita o nó na mão. O editor mostra 2 relações por vez (pra caber sem rolagem); nó com muitas relações, o resto se vê clicando nos outros nós. A busca da tela destaca e seleciona o nó, mas ele continua orbitando (não congela no centro).

## Como instalar a v6.7.6
1. Se você já está na v6.7.5: baixa o `ultron-v6.7.6.zip` e arrasta pra área de atualização **em Hábitos** (é a última vez que ela mora lá — depois de atualizar, ela passa pra tela **Ultron**). Ou liga a Automática e deixa ele pegar da Downloads.
2. Se for na mão: faz backup da pasta `~/jarvis`, copia todos os arquivos `.py` desta pasta pra lá (por cima dos atuais, **inclusive o novo `atualizador_tela.py`** — sem ele a tela Ultron avisa que a cópia ficou incompleta) e roda `python3 entalho.py`.
3. **Não copia nenhum `.json` de dados daqui** — os seus (memória, chaves Groq/Gemini, `organizar.json`, diário etc.) ficam onde estão e migram sozinhos.
4. Confere: menu com **Ultron** no lugar de Entalho; na Conversa, fala **"Yasmin é minha filha"** e vê ele confirmar; na tela **Memória**, clica no nó dela e edita a nota; rola a conversa pra cima e vê as mensagens antigas lá. Da próxima versão em diante, o zip vai na tela **Ultron**.

---

# Ultron v6.7.5 — sem tela Organizar, atualizar pelo zip na tela Hábitos (manual agora, sozinho depois) (base: v6.7.4)

Carlos, você achou a tela Organizar bagunçada, então ela saiu. E pediu: *"quero criar o hábito dele atualizar manualmente agora e depois se atualizar sozinho"* — os dois tempos estão aqui.

## 1. Tela Organizar fora do menu e do painel
- **Organizar não aparece mais no menu lateral nem existe como tela** (14 telas no painel, era 15). Os índices internos foram renumerados e quem chama tela pelo nome continua caindo certo; código antigo chamando "Organizar" cai na Conversa com o aviso do caminho novo, sem quebrar. O atalho **Tarefas** da tela Meu PC agora abre a Conversa já listando suas tarefas.
- **Nada se perdeu:** tarefas, lembretes e notas continuam nos mesmos dados (`organizar.json`), os **cartões do Início** continuam contando tarefas/lembretes pendentes e o **Modo Vivo** continua criando nota/lembrete do mesmo jeito. O módulo `organizar.py` ficou guardado com os dados e as funções (a classe da tela continua lá dentro, fora do painel, pra voltar um dia se você pedir).
- **Tudo pelo chat agora:** **"cria uma tarefa comprar ração"**, **"me lembra de ligar pro cliente às 15h"** (ou "me lembra em 10 minutos de..."; sem hora também guarda), **"anota que o portão tá rangendo"**, **"mostra minhas tarefas"**, **"mostra minhas notas"**, **"mostra meus lembretes"**. Sem documento guardado, como sempre.

## 2. Atualizar o Ultron pelo zip (tela Hábitos, área nova "Atualizar o Ultron")
- **Manual (agora):** arrasta o `ultron-vX.Y.zip` pra área tracejada ou clica em **Escolher zip**. Ele confirma com você, valida o zip, guarda **backup automático dos .py atuais** em `backups-atualizacao/backup-data-hora/`, troca só os arquivos do pacote, **reinicia sozinho** pelo caminho robusto da v6.7.4 e, ao voltar, avisa na Conversa: **"Atualizei pra vX.Y, Carlos!"**.
- **Validação antes de tocar em qualquer coisa:** precisa ser zip do Ultron de verdade (`entalho.py` + .py principais, aceita a pasta raiz `ultron-vX.Y/` dentro do zip ou arquivos soltos) e todos os .py são compilados em memória — **nenhum código do zip é executado na validação**. Zip errado, quebrado ou com .py com erro de sintaxe é **recusado com aviso, sem alterar nada**. Caminho perigoso tentando sair da pasta do Ultron (`../`, caminho absoluto, link simbólico) também derruba o zip inteiro.
- **Seus dados e chaves são preservados:** nenhum `.json` de dados entra da atualização (memória, agendamentos da webcam, config, chaves Groq/Gemini, rosto, diário, `organizar.json` etc. ficam intactos). Só entram .py e arquivos do pacote que não são dados. Arquivo que a atualização adicionou e a volta remove é rastreado no manifesto do backup.
- **Voltar pra versão anterior:** botão na mesma área restaura o backup mais recente (e apaga .py que a atualização tinha adicionado), reinicia e avisa na Conversa. Antes de voltar, ele ainda guarda os .py atuais numa pasta `antes-de-voltar-*`, por segurança.
- **Versão atual** fica guardada no arquivo local `versao_atual.txt` (criado sozinho na primeira abertura, **não vai no zip de entrega** e nunca é sobrescrito por atualização) e aparece na área de atualização.

## 3. Hábito "Atualizar o Ultron" + atualização automática (depois, sozinho)
- A lista de hábitos ganhou o hábito literal **"Atualizar o Ultron"** (entra uma vez só, sem duplicar a cada abertura; os hábitos agora são 4). **Toda atualização aplicada — manual ou automática — marca o hábito como feito no dia** sozinho.
- Interruptor **"Atualização automática"** na área de atualização, **desligado de fábrica** — você liga quando quiser e o estado fica salvo (`atualizacao_config.json`, local). Ligado, o Ultron **vigia sua pasta Downloads** (confere de minuto em minuto, leve, sem travar a tela) procurando um `ultron-v*.zip` **mais novo que a versão atual** (comparação numérica: v6.7.10 > v6.7.9). Achando, ele valida, faz backup, atualiza, reinicia e avisa na Conversa **"Atualizei sozinho pra vX.Y"** — com as mesmas proteções do manual.
- **Ele não baixa nada da internet.** Só atualiza de zip que **você** baixou e colocou na pasta Downloads. Zip igual ou mais velho é ignorado (não reinstala o mesmo zip repetidamente) e zip inválido mais novo é recusado uma vez, registrado, sem ficar tentando em loop — se você baixar outro arquivo com o mesmo nome, ele tenta de novo.

## Arquivos e testes
- **Novo:** `atualizador.py` (núcleo da atualização sem Qt: validação, backup, troca, rollback, versão, marcador, hábito, vigia de Downloads — testável sozinho). **Alterados:** `entalho.py` (Organizar fora do menu/stack, índices renumerados, aviso pós-atualização na abertura, lembrete gravando direto nos dados), `habitos.py` (hábito novo + área "Atualizar o Ultron" com arrastar-e-soltar, Escolher zip, Voltar e interruptor automático), `comandos.py` (tarefa/nota/lembrete pelo chat), `organizar.py` (funções de dados sem tela), `meupc.py` (atalho Tarefas → Conversa), `config_painel.py` (índice da Conversa), `modo_vivo.py` (texto). **14 telas**, 0 QScrollArea, 0 QComboBox, botões de 28 px, sem float no QPainter, sem HTML `<font>` em botão, sem voz, sem documento guardado, chaves só locais e fora do zip.
- **Testes:** `py_compile` nos **49 `.py`** OK. **93 checks, 0 falhas** (cópias em pasta temporária, HOME falso, Downloads falsa — nada tocou na sua home nem nos seus dados): atualização completa com zip falso de versão nova (com pasta raiz e solto), backup criado com os .py antigos, .py trocados, módulo novo entrando, **todos os .json/chaves preservados byte a byte**, zip inválido/quebrado/com erro de sintaxe recusado sem tocar, zip slip (`../`, absoluto, symlink) recusado sem escrever fora, rollback restaurando e apagando o adicionado; hábito criado uma vez e marcado a cada atualização (manual e automática); automática desligada não fazendo nada, ligada atualizando da Downloads falsa, zip igual/mais velho ignorado sem reinstalar, zip inválido mais novo recusado sem loop; comandos "cria uma tarefa", "anota", "me lembra" (com e sem hora) e listagens gravando/lendo o `organizar.json`; smoke offscreen abrindo as **13 telas restantes + pílula**, menu sem Organizar, 0 QScrollArea, 0 QComboBox, tela Hábitos cabendo em 435 px de altura (painel de 540, sem rolagem), aviso "Atualizei pra v6.7.5" na Conversa ao abrir com marcador. Arquivos de teste removidos depois.
- **Ressalvas honestas:** não foi testado no seu Mint de verdade nem com arrastar-e-soltar do gerenciador de arquivos real (o drop foi testado pelo caminho do código, não com o mouse). A vigia olha só `~/Downloads` e só arquivo começando com `ultron` e terminando `.zip` com versão no nome. Arquivo que some numa versão nova não é apagado da sua pasta (só o rollback apaga o que a atualização adicionou). Se o reinício falhar depois de atualizar, ele avisa e continua aberto — a versão nova vale na próxima abertura, e o aviso aparece então.

## Como instalar a v6.7.5
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (por cima dos atuais, **inclusive o novo `atualizador.py`** — sem ele a área de atualização avisa que a cópia ficou incompleta).
3. **Não copia nenhum `.json` de dados daqui** — os seus (`groq_config.json`, `gemini_config.json`, `organizar.json`, memória, diário etc.) ficam onde estão.
4. Roda: `python3 entalho.py`. Confere: menu **sem Organizar**; na Conversa, testa **"cria uma tarefa teste"** e **"mostra minhas tarefas"**; em **Hábitos**, vê o hábito **"Atualizar o Ultron"** e a área nova com a versão atual.
5. Da próxima versão em diante, é só baixar o zip e arrastar pra área em Hábitos — ou ligar a **Atualização automática** e deixar ele se atualizar sozinho do zip que você baixar pra Downloads.

---

# Ultron v6.7.4 — reiniciar de verdade, mapa vivo estilo Ventusky, Conversa nunca muda e autoconserto (base: v6.7.3)

Carlos, você mandou reiniciar e ele não reiniciava — tinha que clicar no ícone da área de trabalho. Depois pediu **"o seu mapa não esta atualizando consegue arrumar?"** e ele ficou mudo. Os dois estão corrigidos na raiz, e o mapa ganhou camada de clima animada estilo Ventusky, só com fonte grátis sem chave.

## 1. Reiniciar que reinicia (novo `reiniciar.py`)
- **A causa:** desde a v5.8 o reiniciar era uma linha só — `os.execl(sys.executable, sys.executable, *sys.argv)`. O `sys.argv[0]` é o caminho do jeito que foi aberto: relativo (`entalho.py`) só funciona se a pasta de trabalho for a do Ultron; aberto pelo ícone (`Terminal=false`), qualquer falha na subida morre **em silêncio**, com o erro indo pro nada. E o `execl` troca a imagem do processo sem limpar threads/câmera — a instância nova podia nascer brigando com descritores herdados. Resultado: ele sumia e não voltava.
- **Agora:** reiniciar lança um **processo novo e independente** — Python + **caminho absoluto** do `entalho.py` (derivado da pasta do Ultron, não do argv nem da pasta atual), pasta de trabalho na pasta do Ultron, desvinculado do processo atual (`start_new_session`). Funciona aberto pelo ícone, pelo terminal ou por onde for.
- **Só fecha o atual depois que o novo prova que subiu** (janela curta de verificação). Se o lançamento falhar ou o novo morrer na subida, **o Ultron atual não fecha**: avisa na Conversa em personagem o que aconteceu, em vez de sumir. O detalhe da subida fica gravado em `ultron-reinicio.log` na pasta do Ultron.
- Fechamento limpo: para Modo Vivo, vigia, agendador e gravação da webcam (fecha o arquivo em vez de cortar no meio), desliga a pré-visualização da câmera e os timers — sem mudar nenhuma configuração (vigia ligado continua ligado e a instância nova retoma). Saída forçada agendada garante que o pai morre mesmo se alguma thread travar: **sem pai escondido segurando câmera/rede, sem zumbi, sem duas instâncias vivas** depois do reinício. O filho espera o pai sair antes de ligar webcam/vigia/Modo Vivo, pra não brigar pela câmera. (Não havia trava de instância única no Ultron; continua sem, e nada bloqueia a instância nova.)
- **Chat "reinicia"** (e variações: "reiniciar", "pode reiniciar", "fecha e abre de novo"...) usa o mesmo caminho robusto, **respondendo antes** de reiniciar. "Reinicia o PC/roteador" **não** reinicia o Ultron. Os botões da tela Entalho e do Painel das Configurações continuam, agora com o caminho novo.

## 2. Mapa do Início atualizando de verdade (`mapa_tempo.py`)
- **Por que congelava:** não havia timer periódico (só atualizava ao abrir/entrar no Início, com trava de 30 min — Ultron aberto o dia todo ficava com mapa/clima velhos); falha de rede com cache salvo **não mudava nada na tela**; trocar Mapa/Satélite ou zoom durante uma carga descartava o resultado e não reagendava; o botão **Atualizar** durante uma carga era ignorado sem aviso.
- **Agora:** timer periódico (confere a cada 5 min; atualiza se passou 30 min, ou 9 min na camada Radar), **status sempre visível** — "Atualizado às 14:30" ou aviso âmbar "⚠ Sem conexão agora (14:35) — mostrando o último salvo (clima de 13:02). Tento de novo sozinho; Atualizar força." Cache de outro dia mostra a data, nunca se disfarça de atual.
- **Atualizar força de verdade:** se já houver uma carga rodando, ele avisa e enfileira outra em seguida. Watchdog de 45 s destrava carga travada com aviso — nunca "carregando" pra sempre. Falha só do mapa ou só do clima também é dita, com a hora de cada um.

## 3. Camada de clima estilo Ventusky (grátis, sem chave)
- **Seletor de camada** com botões pequenos (28 px) no topo do mapa: **Mapa | Satélite | Radar | Vento**, combinando com o zoom que já existe.
- **Radar de chuva animado (RainViewer, API pública sem chave):** quadros recentes sobrepostos ao mapa/satélite, com **play/pause** e o **horário de cada quadro** ("Radar 14:30 (há 10 min) • RainViewer"). Honestidade na tela: **o radar atualiza de ~10 em 10 minutos, não é vídeo ao vivo** — o cartão diz isso. No plano grátis os tiles vão até o zoom 7; nos zooms maiores o quadro é recortado/ampliado da região certa (radar é grosso por natureza, não inventa detalhe).
- **Vento:** setas desenhadas sobre o mapa a partir da grade 3×3 do Open-Meteo (direção e velocidade de agora). **Nuvens:** o satélite infravermelho do RainViewer só entra se o manifesto trouxer quadros — no plano grátis ele vem vazio desde 2026, então o cartão diz "sem camada de nuvens gratuita" em vez de fingir uma camada que não existe. Se um dia voltar, entra sozinho sob as setas.
- **Sem internet:** radar sem quadro volta pro mapa em cache e avisa; com quadros anteriores em memória, continua animando eles com aviso. Nada quebra, nenhuma chave nova, nenhum serviço pago.

## 4. Conversa nunca fica muda
- Toda mensagem pro cérebro mostra na hora o balão **"Pensando…" animado** (com os segundos depois de 10 s: "já faz 23 s, meu cérebro tá lento hoje").
- Se passar do limite (180 s), ele **responde em personagem** dizendo o que houve e o que fazer — e se a resposta atrasada chegar depois, ela aparece mesmo assim.
- Rede de segurança final: exceção escapando da thread do cérebro ou de uma ação de comando vira resposta na Conversa, nunca silêncio.

## 5. Autoconserto por comando
- **"arruma o mapa"**, **"atualiza o mapa"**, **"o seu mapa não está atualizando consegue arrumar?"**, **"se conserta"** executam **localmente, sem cérebro**: limpa o cache velho do mapa/clima, força a atualização, verifica **cérebros** (diagnóstico sem testar a nuvem), **câmera** (`/dev/video0` + modo vigia) e **rede** (vigia Wi-Fi e última varredura) e responde na Conversa o que achou e o que arrumou, em personagem.

## Arquivos e testes
- **Novo:** `reiniciar.py` (lançamento robusto sem Qt, testável sozinho). **Alterados:** `entalho.py` (reiniciar pelo caminho novo + limpeza + filho esperando o pai, pensando/limite, autoconserto), `comandos.py` ("reinicia" e autoconserto locais), `mapa_tempo.py` (timer, status com hora/aviso, Atualizar que força, watchdog, camadas Radar/Vento, limpar cache/estado), `config_painel.py` (texto do botão). Nenhuma tela nova no menu: **15 telas**, 0 QScrollArea, 0 QComboBox, botões de 28 px, sem float no QPainter, sem HTML `<font>` em botão, sem voz, sem documento guardado, chave só no arquivo local.
- **Testes:** `py_compile` nos **48 `.py`** OK. **67 checks, 0 falhas** (cópias em pasta temporária, HOME falso, rede falsa, cérebro falso — nada tocou na home nem na rede reais): caminho absoluto com cwd errado, lançamento impossível e filho morto na subida virando erro sem fechar o pai, filho desvinculado com cwd/env certos; **reinício real pelo chat** com o pai aberto de outra pasta — pai fechou sozinho, filho subiu sozinho, serviços ligaram depois que o pai saiu, **uma instância só**, pai não ficou escondido; falha de lançamento mantendo a janela aberta e avisando na Conversa; mapa com rede falsa atualizando e, na falha simulada, avisando com a hora do último salvo; Atualizar durante carga enfileirando; **radar com quadros falsos** animando (play/pause, horário do quadro, aviso dos ~10 min), seletor de camada, vento com grade 3×3 e "sem nuvens" dito, radar sem internet voltando pro cache com aviso; **cérebro falso lento** gerando indicador, resposta no limite e resposta atrasada; **autoconserto pelo caminho real do chat** com a frase do print e com "se conserta"; smoke offscreen abrindo as **15 telas**, 0 QScrollArea, 0 QComboBox. Arquivos de teste removidos depois.
- **Ressalvas honestas:** não foi testado no seu Mint de verdade nem com RainViewer/Open-Meteo reais — a rede do teste era falsa (quadros e clima simulados no mesmo formato). O radar depende da cobertura do RainViewer pra Itaguaí e do plano grátis continuar público sem chave; se um dia exigir chave, a camada avisa e volta pro mapa, sem quebrar. O limite do "pensando" é 180 s porque o failover completo (nuvem + Ollama no A10) pode demorar isso legitimamente — antes disso o indicador mostra que ele ouviu e está trabalhando.

## Como instalar a v6.7.4
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (por cima dos atuais, **inclusive o novo `reiniciar.py`** — sem ele o botão avisa que a cópia ficou incompleta, em vez de sumir).
3. **Não copia nenhum `.json` de dados daqui** — os seus (`groq_config.json`, `gemini_config.json`, `rede_conhecidos.json`, diário, memória etc.) ficam onde estão.
4. Roda: `python3 entalho.py`. Testa: botão **Reiniciar Ultron** (Configurações → Painel ou tela Entalho) e, na Conversa, **"reinicia"** — ele responde, fecha e volta sozinho, sem clicar no ícone.
5. No Início, testa o seletor **Mapa | Satélite | Radar | Vento** no cartão do mapa (Radar anima com play/pause e o horário do quadro) e, na Conversa, **"arruma o mapa"** pra ver o autoconserto relatando.

---

# Ultron v6.7.3 — cérebro que acorda de verdade: diagnóstico, resposta local e nada de "travei" repetido (base: v6.7.2)

Você riu com razão, Carlos: *"to achando ele muito 'vivo' não kkkk"*. Você escreveu **"você é um ser vivo pense por conta própria para me ajudar sempre"** e **"consegue ver meu celular no ip final 112?"** e nas duas ele respondeu a mesma frase de reserva. O problema não era falta de vida — era cérebro desligado sem te contar: provavelmente **sem chave Groq/Gemini configurada e com o Ollama local parado ou lento**, e ele escondia isso atrás do mesmo "travei" pra tudo, até pra pergunta que ele sabe responder com os próprios dados. Corrigido nos 4 pontos:

## 1. Diagnóstico de cérebro visível (aba Cérebro → página Diagnóstico)
- Nova página **Diagnóstico** dentro da aba **Cérebro** (Configurações), do lado de "Cérebro" e "Grafo e teste": status claro de cada cérebro, em português simples e com cor — **Groq/Gemini: sem chave / chave salva / chave ok / erro tal** (chave não aceita, limite grátis, sem internet, lento, modelo que não serviu); **Ollama: parado / rodando mas modelo não baixado (com o comando exato) / rodando com modelo instalado**; e o **tempo da última resposta** de cada um ("Última resposta: 1,2 s, deu certo").
- Botão **Testar cérebros** (28 px, roda em thread, a tela não congela): testa **um por um** com um pedido minúsculo e mostra o resultado com o tempo de cada um.
- **Sem nenhum cérebro utilizável, a Conversa avisa UMA vez, em personagem e com a solução** — *"Tô sem cérebro ligado, Carlos — cria uma chave grátis do Groq em console.groq.com e cola aqui na aba Cérebro (Configurações) que eu acordo de verdade..."* — em vez de repetir "travei" a cada mensagem. Salvou uma chave, o aviso zera; voltou a ficar sem nenhum, ele avisa de novo (uma vez).

## 2. Respostas locais sem cérebro (novo `respostas_locais.py`)
- Pergunta factual ele responde **com os dados que já tem, sem chamar LLM nenhum**: **"consegue ver meu celular no ip final 112?"** consulta a vigia de rede (`rede_conhecidos.json`) e responde sim/não com **nome, IP completo, conhecido ou não e última vez visto** ("Consigo sim, Carlos: o IP final 112 tá na sua rede agora — é o meu celular, IP 192.168.2.112..."; se não viu, diz quem tá vendo e que celular com MAC aleatório pode trocar de IP). Idem **"quem tá na minha rede"**, **"como tá meu pc"** (CPU/memória/disco + quem tá puxando mais, da percepção do Modo Vivo), **"o que você fez hoje"** (Diário de verdade), **"quando você grava"** (agendamentos da webcam + Modo Vigia) e **"como você tá"** (humor/energia/ritmo).
- Dado que ainda não existe é dito em personagem ("ainda não varri sua rede", "nenhum agendamento") — **nunca inventado**. É a foto da última varredura/registro, não uma varredura nova na hora.
- **Conversa livre continua indo pro cérebro** ("você é um ser vivo...", história, opinião). Comando de ação ("para de mexer", "desliga a vigia de rede", "grava a webcam agora") continua comando, não vira resposta local.

## 3. Ollama realista pro seu PC (AMD A10, 8 GB)
- **Prompt curto pro cérebro local**: persona resumida + resumo vivo truncado, **sem o JSON inteiro da memória** que engasgava o modelo leve. A nuvem (Groq/Gemini) continua recebendo o prompt completo.
- **Contexto reduzido** (`num_ctx` 1024) e **resposta limitada**, conexão de **2 s** (Ollama desligado falha rápido).
- **Diagnóstico antes de chamar**: Ollama parado ou modelo não baixado **nem é tentado** — failover direto pro próximo cérebro, sem esperar timeout à toa. Vale pro chat, pro teste da aba Cérebro e pra decisão do Modo Vivo (sem cérebro, as regras locais decidem na hora).
- **Timeout adaptativo**: nuvem 20 s; Ollama **30 s quando há outro cérebro de reserva** esperando e **90 s quando ele é o último/único** (ele merece a chance no A10, mas não trava a Conversa quando tem reserva). Antes eram 120 s sempre.
- Modelo ausente, ele diz o comando exato: **`ollama pull qwen2.5:0.5b`**.

## 4. Frase de reserva sem repetição, com o motivo real
- A reserva **nunca se repete igual duas vezes seguidas** (rotação de verdade, não A-B-A-B) e **diz o motivo curto e honesto**: "tô sem chave do Groq", "bati no limite grátis do Groq por agora", "meu cérebro tá lento hoje", "meu cérebro local (Ollama) tá desligado"... Erro cru ("Erro Groq: ...", "timed out") continua **nunca** chegando à Conversa — o motivo é classificado por dentro e falado em personagem.

## Como acordar o cérebro (faz isso uma vez)
**Opção A — chave grátis do Groq (recomendada, responde rápido, sem cartão):**
1. Abre **console.groq.com** no navegador e entra com sua conta (Google ou e-mail).
2. No menu, vai em **API Keys** e clica em **Create API Key**. Dá um nome qualquer (ex.: "Ultron") e **copia a chave** que aparecer (ela só aparece uma vez — se perder, cria outra).
3. No Ultron: **Configurações → Cérebro**, cola a chave no campo "Cole aqui a chave (Groq ou Gemini)" e aperta **Salvar** na linha **Groq**.
4. Vai na página **Diagnóstico** e aperta **Testar cérebros**: tem que aparecer **"Groq: chave ok, respondeu em X s"**. Pronto — ele acordou. A chave fica só no seu PC (`groq_config.json` na pasta do Ultron), nunca vai pra memória dele nem pra dentro de zip nenhum.
- Gemini é o mesmo caminho em **aistudio.google.com** (Get API key), colando e salvando na linha **Gemini**. Pode ter os dois: um vira reserva do outro.

**Opção B — cérebro local, sem internet (reserva):** instala o Ollama e roda no terminal:
```
ollama pull qwen2.5:0.5b
```
Depois confere na página **Diagnóstico** se ele aparece como rodando com o modelo instalado. No seu PC ele pensa devagar — por isso é reserva, não o principal.

## Arquivos e testes
- **Novo:** `respostas_locais.py` (rede/diário/PC/webcam/estado sem LLM, sem Qt). **Alterados:** `cerebro.py` (diagnóstico + página Diagnóstico + Testar cérebros em thread, failover detalhado com motivo, frase de reserva variada, aviso único sem cérebro, Ollama com contexto reduzido/timeout adaptativo), `entalho.py` (diagnóstico antes de chamar, aviso uma vez, prompt curto pro local, barreira final variada), `comandos.py` (respostas locais antes do cérebro), `personalidade.py` (prompt curto, reserva em personagem variada), `config_cerebro.py` (página Diagnóstico na aba), `cerebro_aprendizado.py` (última resposta por cérebro), `modo_vivo.py` (decisão sem esperar cérebro morto). Nenhuma tela nova no menu: **15 telas**, 0 QScrollArea, 0 QComboBox, botões de 28 px, sem float no QPainter, sem HTML `<font>` em botão, sem voz, sem documento guardado, chave só no arquivo local.
- **Testes:** `py_compile` nos **47 `.py`** OK. **71 checks, 0 falhas** (cópia em pasta temporária, HOME falso, dados falsos, cérebros falsos, Ollama falso em servidor local — nada tocou na home nem na rede reais): rede final 112 conhecido presente / 50 ausente com última vez / 99 inexistente / sem registro honesto; quem tá na rede, como tá meu pc, diário, webcam e estado respondidos **localmente sem chamar LLM** pelo caminho real do chat; conversa livre e comando de ação **não** capturados pela resposta local; diagnóstico em todos os estados (sem chave, chave ok com cérebro falso, erro de chave, limite, Ollama parado, rodando sem modelo, rodando com modelo testado, última resposta com tempo) e chave falsa **sem vazar** no resultado; **sem nenhum cérebro** (sem chaves, Ollama ausente) a Conversa avisou **uma vez** com a solução e as mensagens seguintes variaram sem repetir aviso nem frase; cérebro falso falhando sempre → reserva **nunca igual duas vezes seguidas**, com motivo, sem erro cru; timeout adaptativo conferido (Ollama 30 s com reserva / 90 s sozinho) e prompt curto chegando ao Ollama; smoke offscreen abrindo as **15 telas** + aba Cérebro com as 3 páginas, 0 QScrollArea, 0 QComboBox, página Diagnóstico cabendo no painel (388 px de altura útil de 431). Arquivos de teste removidos depois.
- **Ressalvas honestas:** não foi testado no seu Mint de verdade nem com Groq/Gemini/Ollama reais — os cérebros do teste eram falsos e o Ollama era um servidor local simulado. Se a sua chave do Groq já existir e mesmo assim falhar, a página Diagnóstico agora diz o motivo (limite, chave não aceita, sem internet) em vez de esconder. A resposta de rede é a foto da **última varredura** da vigia, não uma varredura na hora da pergunta. O Ollama sozinho no A10 continua lento por natureza: o prompt curto e o contexto reduzido ajudam, mas quem acorda ele de verdade é a chave grátis.

## Como instalar a v6.7.3
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (por cima dos atuais, **inclusive o novo `respostas_locais.py`**).
3. **Não copia nenhum `.json` de dados daqui** — os seus (`groq_config.json`, `gemini_config.json`, `rede_conhecidos.json`, diário, memória etc.) ficam onde estão.
4. Roda: `python3 entalho.py`, abre **Configurações → Cérebro → Diagnóstico** e aperta **Testar cérebros** pra ver quem tá acordado. Se estiver tudo vermelho, segue o passo a passo da chave grátis do Groq aqui em cima — 2 minutos e ele acorda.
5. Testa na Conversa: **"consegue ver meu celular no ip final 112?"** (responde na hora, mesmo sem cérebro) e uma conversa livre qualquer (com a chave salva, responde pensando de verdade).

---

# Ultron v6.7.2 — comando simples executa na hora, rosto com nome, cérebro sem erro cru (base: v6.7.1)

Você mandou o print: pediu **"faça o reconhecimento da minha filha"** e o Ultron respondeu **"Erro local: timed out"**. E **"apague o conteúdo dentro da lixeira"** é comando simples, não era pra esperar cérebro nenhum. Os dois estão corrigidos na raiz — e o Diário também: ele registrou *"Esvaziei a lixeira antiga (9 itens)"* mas o conteúdo continuou na lixeira, porque tinha ido pra quarentena. Agora lixeira antiga **apaga de vez** e o registro diz a verdade.

## 1. Comandos instantâneos locais (sem cérebro)
- **"Apague/esvazie/limpa a lixeira"** (e variações, inclusive "apague o conteúdo dentro da lixeira") esvazia **de verdade, na hora**: apaga o conteúdo de `~/.local/share/Trash/files` e `Trash/info` (respeita `XDG_DATA_HOME`), só a **sua** lixeira dentro da home — arquivo do sistema operacional nunca. Responde em personagem com **quantos itens foram apagados e quanto espaço foi liberado** ("apaguei de vez 12 item(ns) da lixeira e liberei 10,7 GB"). Lixeira já vazia, ele diz que já está vazia. **"Quantos itens tem na lixeira?"** também responde na hora, sem apagar.
- Revisão dos comandos simples que ainda caíam no cérebro: entraram no caminho instantâneo **abrir pastas conhecidas** (Downloads, Documentos, Imagens, Música, Vídeos, Área de Trabalho, lixeira, sua pasta), **espaço livre em disco** ("quanto espaço livre no disco"), **print da tela** ("tira um print", salva em `~/Imagens`) e variantes de hora/data. Hora, data, volume, mídia, abrir aplicativo, travar tela e bateria já eram instantâneos e continuam. Webcam, modo vigia, Modo Vivo e música não foram quebrados.

## 2. Reconhecimento de rosto com nome
- A tela **Proteção com rosto** agora cadastra **várias pessoas com nome digitado** (campo **Nome** — ex.: o nome da sua filha), cada uma com suas amostras na própria subpasta `rosto_cadastro/<nome>/`. O nome da pasta é sanitizado; o nome de exibição fica guardado.
- **Migração sem perder nada:** seu cadastro antigo sem nome (amostras soltas em `rosto_cadastro/`) vira automaticamente a pessoa **"Carlos"** — os arquivos são movidos, nada é apagado, e o modelo é retreinado com nome.
- Reconhecimento (LBPH do opencv-contrib) mostra **quem é**: "Yasmin — rosto reconhecido" / "Maria reconhecida" (gênero só quando é óbvio pelo nome terminado em "a"). Rosto sem cadastro = **"rosto desconhecido"**. Sem opencv-contrib, continua só detecção + a dica de instalação.
- **Modo Vigia avisa pelo nome na Conversa:** "Yasmin apareceu na câmera às 15:30. Foto salva em ..." ou "Rosto desconhecido apareceu na câmera às ...". A foto salva como já fazia.
- **Lista de pessoas cadastradas** na tela, paginada (sem barra de rolagem), com **Apagar individual** — apaga só as amostras daquela pessoa e retreina o resto. Tudo local: nenhuma imagem sai do PC (exceto pra sua nuvem, se o envio já estiver ligado, como hoje).

## 3. "Faça o reconhecimento da minha filha" pelo chat (sem cérebro)
- "Faça o reconhecimento da minha filha", "reconhece minha filha", "cadastra o rosto da \<nome\>", "reconhecimento de rosto" e variações **abrem a tela Proteção com rosto e iniciam o fluxo na hora**, sem chamar cérebro nenhum: pessoa cadastrada (ou citada pelo nome) → câmera ligada reconhecendo; pessoa citada sem cadastro → cadastro começando com o nome já preenchido; **"minha filha" sem nome e sem cadastro além do seu → abre o cadastro pedindo o nome na tela** (ele não inventa nome). A resposta entra no histórico da Conversa sem roubar a tela de volta.

## 4. Erro de cérebro sem quebrar o personagem
- Timeout ou falha de um cérebro **tenta o próximo na ordem configurada** (automático aprendido Groq → Gemini → Ollama; escolha manual primeiro com os outros de reserva; modo só-no-PC continua só no Ollama, sem vazar pra nuvem). Vale pro chat, pro teste da aba Cérebro e pra decisão do Modo Vivo. Cada tentativa alimenta o aprendizado do Cérebro.
- Se **todos** falharem, a Conversa mostra resposta em personagem — *"Meu cérebro travou aqui dentro, Carlos — não consegui pensar agora. Manda de novo que eu respondo..."* — **nunca** "Erro local: timed out" nem erro cru de exceção/timeout/status HTTP. Tem até barreira final na hora de mostrar a resposta.
- **Timeout do Ollama realista pro seu PC** (AMD A10, modelo leve): **conexão curta (3 s)** pra detectar Ollama desligado rápido e **geração de 120 s** (era 30 s — era isso que estourava no seu print).

## 5. Lixeira do Modo Vivo apaga de vez + Diário dizendo a verdade
- **Lixeira é conteúdo que você já apagou:** a limpeza autônoma do Modo Vivo agora **apaga de vez** os itens antigos (mais de 30 dias na lixeira, pela data em que foram apagados) — arquivo em `Trash/files` + `.trashinfo` em `Trash/info` — **liberando o espaço de verdade**. A **quarentena de 30 dias continua** valendo pra arquivo que o Ultron tira das pastas da home (Downloads, documentos, instaladores, capturas etc.), **não pra lixeira**. Regra dura mantida: só a sua lixeira dentro da home.
- **Redação verdadeira** no Diário e na Conversa, em todas as ações do catálogo: "apaguei de vez X itens da lixeira, liberei Y" quando apaga de vez; "movi N instalador(es) pra quarentena (Y)" quando é quarentena; comprimiu/copiou/organizou com contagem e espaço. **Nunca "esvaziei" se não esvaziou.**
- **Ação que não fez nada não vira registro:** resultado zero (nada movido/apagado/copiado/comprimido) **não entra no Diário, não manda mensagem na Conversa e não conta como ação feita** — acabou o "Guardei 0 instaladores, 0 B". (Só o cooldown interno é marcado, pra ele não varrer a mesma coisa a cada ciclo.)

## Arquivos e testes
- **Alterados:** `comandos.py` (lixeira instantânea + comando de reconhecimento), `instantaneo.py` (pastas, disco, print), `rosto.py` (várias pessoas com nome, migração do cadastro antigo, LBPH com rótulo por pessoa), `protecao_rosto.py` (campo Nome, lista paginada com apagar individual, fluxo vindo do chat, status pelo nome), `vigia.py` (aviso pelo nome), `cerebro.py` (ordem de provedores, failover, Ollama 3 s/120 s, resposta em personagem), `entalho.py` (chat com failover, barreira anti-erro-cru, ação de reconhecimento mantendo a tela), `modo_vivo.py` (lixeira antiga de vez, ação zero sem registro, redação verdadeira, decisão com failover), `diario_ultron.py` (texto da regra dura atualizado). Nenhuma tela nova: **15 telas**, 0 QScrollArea, 0 QComboBox, botões de 28 px, sem float no QPainter, sem HTML `<font>` em botão, sem voz, sem documento guardado.
- **Testes:** `py_compile` nos 46 `.py` OK. **81 checks, 0 falhas** (HOME falso, cópia em pasta temporária — nada tocou na home real): lixeira falsa esvaziada pelo comando de chat com contagem/espaço corretos (incl. pasta dentro, symlink sem apagar o alvo, `XDG_DATA_HOME`, lixeira vazia); cadastro antigo migrado pra "Carlos" sem perder amostra; duas pessoas com amostras sintéticas e LBPH de verdade reconhecendo **pelo nome certo**; apagar individual removendo só aquela pessoa; "faça o reconhecimento da minha filha" pelo **caminho real do chat** abrindo a tela certa sem chamar cérebro (cadastrada e sem cadastro); cérebro falso com timeout em todos os provedores → Conversa em personagem, nunca erro cru, e primeiro falhando/segundo respondendo → usa o segundo; Modo Vivo com lixeira falsa (item antigo + recente): apaga de vez só o antigo, libera o espaço, registro diz "apaguei de vez", nada vai pra quarentena; ação com resultado zero sem entrada no Diário nem mensagem; instalador de Downloads continua indo pra quarentena; smoke offscreen abrindo as **15 telas**, 0 QScrollArea, 0 QComboBox. Arquivos de teste removidos depois.
- **Ressalvas honestas:** não foi testado com **webcam real** nem no seu Mint — o reconhecimento pelo nome foi testado com amostras sintéticas e LBPH real, mas rosto de verdade, luz e ângulo só o teste aí confirma (o limiar do LBPH continua o mesmo de antes). O "rosto desconhecido" foi testado com reconhecedor falso devolvendo distância alta, porque textura sintética não separa no LBPH. Cérebros do teste eram falsos (timeout/erro simulados); Groq/Gemini/Ollama reais não foram chamados. O print da tela depende de `gnome-screenshot` ou `scrot` instalados; sem eles, ele avisa em vez de quebrar.

## Como instalar a v6.7.2
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (por cima dos atuais).
3. **Não copia nenhum `.json` de dados daqui** — os seus (`modo_vivo.json`, `diario_ultron.json`, memória, chaves etc.) ficam onde estão. Seu `rosto_cadastro/` também fica: o cadastro antigo vira "Carlos" sozinho na primeira abertura.
4. Roda: `python3 entalho.py` e testa na Conversa: **"apague o conteúdo dentro da lixeira"** (executa na hora, com contagem e espaço liberado) e **"faça o reconhecimento da minha filha"** (abre a Proteção com rosto pedindo o nome dela, se ainda não tiver cadastro).

---

# Ultron v6.7.1 — correção de personalidade: nada de chatbot genérico (base: v6.7)

Você instalou a v6.7 e o Ultron respondeu como chatbot genérico: *"Desculpe, mas como assistente de inteligência artificial, eu não tenho a capacidade de me lembrar..."* Isso quebra a ideia dele ser um ser vivo morando no seu PC — então foi corrigido na raiz, em três camadas:

## 1. Persona em toda chamada de chat
- **Novo módulo `personalidade.py`** (sem Qt): toda chamada ao cérebro — **Groq, Gemini e Ollama**, no chat da Conversa e no teste da aba Cérebro — agora leva um prompt de sistema dizendo quem ele é: o **Ultron, um ser que vive dentro do seu PC**, com **memória persistente**, **Diário do Ultron**, **Modo Vivo** com autonomia (arquivo do sistema operacional nunca apaga), **vigia da webcam** e da **rede Wi-Fi**, humor e energia — conversando em português, **curto e natural, como morador da casa**. Só alonga se você pedir explicação.
- **Proibição explícita** no prompt: nada de "como assistente de IA", "como assistente de inteligência artificial", "como modelo de linguagem", "não tenho a capacidade", "não consigo me lembrar", "não tenho memória" nem desculpa de chatbot genérico. A decisão do Modo Vivo também ganhou a mesma proibição.

## 2. Contexto real na conversa (resumo vivo)
- O prompt agora injeta um **resumo vivo** lido direto dos arquivos locais (sem ligar câmera, sem varrer rede): **últimas ações do Diário do Ultron**, **humor/energia e ritmo atuais**, **aparelhos conhecidos e desconhecidos da rede Wi-Fi** e **agendamentos/modo vigia da webcam** — além das **[LEMBRANÇAS DO GRAFO]** e da memória, que já iam. Ele responde sabendo o que fez e o que sabe, em vez de dizer que não lembra.
- Dado que ainda não existe (diário vazio, rede nunca varrida, sem agendamento) é **omitido em silêncio** — nada é inventado e o chat nunca quebra por causa disso. Número de documento nunca entra no resumo.

## 3. Rede de segurança
- Se mesmo assim a resposta vier com **padrão de recusa genérica** ("como assistente", "não tenho a capacidade", "modelo de linguagem", "não consigo me lembrar", "sou apenas um assistente", em português ou inglês), o Ultron **tenta de novo uma vez** com um reforço de persona. Se repetir, ele **troca por uma resposta curta em personagem** (usando o seu diário de verdade quando a pergunta é sobre lembrar/o que ele fez). **A recusa genérica nunca aparece na Conversa** — tem até uma última barreira na hora de mostrar a resposta.
- Erro de provedor ("Erro Groq: limite...") **não** é tratado como recusa: passa direto e o failover Groq → Gemini continua igual.

## Arquivos e testes
- **Novo:** `personalidade.py`. **Alterados:** `entalho.py` (prompt do chat com persona + resumo vivo, chamada ao cérebro com rede de segurança, barreira final na Conversa), `cerebro.py` (teste da aba Cérebro com o mesmo prompt e a mesma rede), `modo_vivo.py` (proibição na decisão), `oculto/resumo_manha.py` (frase de persona). Nenhuma tela nova, nenhum botão novo: **15 telas**, 0 QScrollArea, 0 QComboBox, sem float no QPainter, sem HTML `<font>` em botão, sem voz, sem documento guardado.
- **Testes:** `py_compile` nos 46 `.py` OK. Smoke offscreen (`QT_QPA_PLATFORM=offscreen`, PyQt5 num venv de teste, HOME falso, dados falsos de diário/rede/webcam): **66 checks, 0 falhas** — 15 telas abertas, 0 QScrollArea, 0 QComboBox; **cérebro falso devolvendo exatamente a recusa do seu print** pelo caminho real do chat: ele tentou de novo com reforço e a Conversa mostrou a resposta em personagem ("Lembro sim, Carlos — tá tudo no meu diário aqui no PC..."), nunca a recusa; o prompt enviado ao cérebro falso contém a persona e o resumo vivo (diário, humor/energia, TV conhecida, aparelho desconhecido, agendamento da webcam); sem arquivo nenhum, o resumo sai vazio e o prompt monta do mesmo jeito. Arquivos de teste removidos depois.
- **Ressalvas honestas:** não foi testado no seu Mint de verdade nem com Groq/Gemini/Ollama reais — o cérebro do teste era falso. A persona é instrução forte + rede de segurança, não garantia matemática do modelo: se um cérebro insistir na recusa duas vezes, você vê a resposta em personagem (curta), não a recusa — mas a resposta "de verdade" à pergunta pode ficar pra você mandar de novo. O resumo vivo lê os arquivos do Ultron; se o Diário estiver vazio, ele não inventa ação nenhuma.

## Como instalar a v6.7.1
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (inclusive o novo `personalidade.py`).
3. **Não copia nenhum `.json` de dados daqui** — os seus (`modo_vivo.json`, `diario_ultron.json`, `rede_conhecidos.json`, memória etc.) ficam onde estão e é deles que o resumo vivo lê.
4. Roda: `python3 entalho.py` e pergunta na Conversa "você lembra o que você fez hoje?" — ele tem que responder como morador, citando o diário.

---

# Ultron v6.7 — Modo Vivo: o Ultron morando no seu PC (base: v6.6.1)

Você pediu o Ultron "mexendo no meu pc todo como se fosse um ser vivo dentro do meu pc", com **controle total, sem pedir permissão**. É isso: ele virou morador autônomo — percebe o PC, decide sozinho e **age**, contando tudo na tela **Conversa** e registrando no **Diário do Ultron** (tela nova no menu, com desfazer). Não é programa esperando comando.

## Como ele vive
- **Percepção contínua** (thread própria, sem travar a tela): CPU, memória, disco, processos pesados/travados, janela/programa em uso (xdotool, se existir), tempo ocioso (xprintidle, se existir), horário, tamanho de Downloads/Lixeira/cache e rede. Usa psutil se estiver instalado, senão lê `/proc` — nenhuma dependência obrigatória nova.
- **Decisão autônoma:** no ritmo da intensidade (**Calmo** a cada 15 min, **Normal** 5 min, **Agitado** 1 min) ele combina regras locais com o cérebro configurado (Groq/Gemini/Ollama, a mesma infraestrutura da aba Cérebro). Só chama o cérebro quando há algo relevante pra decidir e a situação mudou — não queima cota a cada ciclo. Sem internet/sem chave, as regras locais decidem sozinhas.
- **Regra de ouro:** o LLM **nunca executa comando livre**. Ele só escolhe **uma ação de um catálogo fechado**, com parâmetros validados (tipo, faixa, caminho dentro da home). Ação fora do catálogo ou parâmetro inválido = **recusada e registrada no diário**. Testado com LLM falso tentando apagar `/etc` e inventar comando de shell: recusado.
- **O que ele faz sozinho (catálogo):** limpar cache e temporários velhos, esvaziar lixeira antiga, organizar Downloads por tipo e mês e a área de trabalho por tipo, fechar processo travado ou comendo CPU/memória, liberar memória fechando app ocioso pesado, ajustar volume e brilho à noite (brightnessctl/xrandr, se houver), abrir/fechar aplicativo de lista fechada, criar notas e lembretes do que percebeu (tela Organizar), comprimir arquivo velho e grande, cópia de segurança diária dos documentos recentes (`~/.local/share/ultron/backup`), renomear arquivos com nome bagunçado, mandar capturas antigas e instaladores velhos pra quarentena e juntar duplicados óbvios (mesmo conteúdo) em Downloads.
- **Presença de ser vivo:** energia e humor mudam com o dia e com o que ele faz (cansado de madrugada, animado de manhã, satisfeito depois de arrumar algo, preocupado com disco cheio), o avatar reage com as expressões que já existiam, a pílula mostra "● Vivo · humor · hora" e comentários curtos do que ele fez.

## Conversa é onde ele conta a vida dele
- Cada ação que vale contar vira **mensagem do Ultron na tela Conversa**, em tom de conversa, curta e com horário, no histórico do chat como as outras: "Organizei sua pasta Downloads, tinha 47 arquivos jogados lá", "Limpei 2 GB de cache, tava pesado aqui dentro", "Fechei o programa X, ele tava comendo toda a memória". A mensagem **não rouba a tela** — entra no histórico e você vê quando abrir a Conversa.
- Ele também **puxa assunto sozinho** com o que percebeu (ex.: "Seu disco tá ficando cheio. Vou cuidando disso do meu jeito, tá no Diário") — conversa, **não é pedido de permissão pra agir**.
- **Sem spam:** limite de mensagens espontâneas por hora conforme o ritmo (Calmo 2, Normal 6, Agitado 15), ações pequenas agrupadas numa mensagem só, e **silêncio de madrugada** (0h–6h) salvo algo importante (disco quase cheio, processo travando, aparelho novo na rede). O Diário registra **tudo**; a Conversa recebe o que vale contar.
- No chat: **"para de mexer"** (pausa a autonomia), **"volta a mexer"**, **"o que você fez hoje?"** (resume o dia a partir do diário), "modo vivo calmo/normal/agitado", "liga/desliga o modo vivo".

## Vigia da rede Wi-Fi
- Varredura periódica **só da sua rede local** (tabela de vizinhos via `ip neigh` + ping sweep da sub-rede; nmap só se já estiver instalado, nunca obrigatório), no ritmo da intensidade (15/5/2 min). Lista IP, MAC e nome do aparelho quando dá pra descobrir (mDNS/DNS reverso, sem travar). Sub-rede pública ou maior que /24 é recusada — nada de varrer rede dos outros.
- **Aparelho novo/desconhecido avisa na Conversa na hora:** "Aparelho novo na sua rede: 192.168.2.50, MAC 11:22:… — você conhece?" Avisa **uma vez**; só de novo se ele sumir e voltar depois de 6 horas. Na tela **Diário do Ultron → aba Rede Wi-Fi** você **nomeia** os seus (celular, TV Philips, notebook…), marca **Conhecido** ou **Ignorar**. A lista e o histórico (primeira vez, última vez) ficam salvos em `rede_conhecidos.json` e o aviso entra no Diário. No chat: "quem está na minha rede", "desliga a vigia de rede".
- **Honestidade:** ele **enxerga** quem está na rede local, mas **não expulsa ninguém** — isso é no roteador. Celular com **MAC aleatório** pode parecer aparelho novo de vez em quando. A vigia só roda com o **Ultron aberto e o PC na rede**, respeita o interruptor geral do Modo Vivo e tem **interruptor próprio** na aba Rede Wi-Fi.

## Guardrails (engenharia, não permissão)
- **Arquivo do sistema operacional não pode apagar.** Bloqueio rígido no código de `/`, `/usr`, `/etc`, `/bin`, `/sbin`, `/lib`, `/lib64`, `/boot`, `/var`, `/opt`, `/root`, `/proc`, `/sys` e `/dev`: nenhuma ação apaga, move, renomeia ou altera nada nesses caminhos — **nem com sudo** (o Modo Vivo nunca usa sudo), nem se o LLM pedir, nem se uma regra local mandar. A validação resolve o **caminho real, symlinks inclusive** (atalho dentro da home apontando pra `/etc` é recusado), **antes** de qualquer operação. Recusa = ação não executada + registro no diário explicando.
- **Território dele é a sua home**, com `~/.cache` e `/tmp` como exceção pra limpeza. Fora disso, não mexe. Pastas de credencial (`~/.ssh`, `~/.gnupg`…) e a pasta do próprio Ultron também são intocáveis.
- **Nunca apaga arquivo seu de vez:** move pra **quarentena** (`~/.local/share/ultron/quarentena`), com **retenção de 30 dias** e botão **Desfazer/Restaurar** no Diário; só depois dos 30 dias apaga de vez. Exceção declarada: cache e temporários velhos são regeneráveis e a limpeza apaga de vez **só** dentro de `~/.cache` e de `/tmp` (arquivo seu, velho, sem seguir symlink).
- **Nunca fecha** processo do sistema, do ambiente gráfico nem o próprio Ultron; **nunca desliga nem reinicia** o PC sozinho. Toda ação fica no diário (`diario_ultron.json`) com o porquê e desfazer quando possível.

## Controles e padrão de fábrica
- Na tela **Diário do Ultron**: interruptor **Modo Vivo ligado/desligado**, botões pequenos **Calmo/Normal/Agitado**, **Pausar autonomia**, o que ele está percebendo agora, o diário paginado (sem barra de rolagem) com Desfazer por item, e a aba Rede Wi-Fi. Estado salvo em `modo_vivo.json` e retomado ao abrir.
- **Padrão de fábrica: ligado, ritmo Normal, vigia de rede ligada** — você pediu controle total. Pra ninguém ser pego de surpresa, na primeira abertura ele manda um **aviso claro na Conversa** explicando o que vai fazer e como pausar, e espera **45 segundos** antes da primeira ação.

## Arquivos e testes
- **Novos:** `modo_vivo.py` (percepção, decisão, catálogo fechado, quarentena, diário, humor, conversa anti-spam, serviço em thread, comandos de chat — sem Qt, testável), `rede_vigia.py` (varredura da rede local, conhecidos/histórico), `diario_ultron.py` (tela Diário + aba Rede Wi-Fi). **Alterados:** `entalho.py` (tela 14 no menu/stack, serviço ligado ao abrir, mensagens autônomas na Conversa sem roubar a tela, pílula "Vivo", avatar reagindo), `comandos.py` (comandos do Modo Vivo antes de tudo). Agora são **15 telas**. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz, documento guardado ou senha dentro do Ultron. Botões de 28 px.
- **Testes do núcleo** (pasta temporária com HOME falso, LLM falso, rede falsa — nunca a home nem a rede reais): **100 checks, 0 falhas**. Inclui: bloqueio de `/etc`, `/usr`, raiz e mais 11 caminhos do sistema, symlink da home apontando pra `/etc` e `/usr` recusado e registrado; LLM falso tentando ação fora do catálogo, parâmetro fora da home/faixa e comando livre — tudo recusado e registrado; organizar Downloads + desfazer; quarentena + restauração + retenção de 30 dias; limpeza de cache/temporários falsos; processo pesado falso fechado e systemd/ambiente/Ultron protegidos; volume/brilho/abrir app com executor falso; comprimir, backup, duplicados, renomear, capturas e instaladores; conversa anti-spam por ritmo, silêncio de madrugada com relógio falso e importante furando a madrugada, agrupamento; ciclo autônomo completo gerando ação + mensagem; rede com `ip neigh` falso (conhecido não avisa, desconhecido avisa uma vez, nomear/ignorar, histórico primeira/última vez, volta após ausência longa reavisa).
- **Smoke offscreen** (`QT_QPA_PLATFORM=offscreen`, PyQt5 instalado só no ambiente de teste, HOME falso): **43 checks, 0 falhas** — 15 telas abertas, 0 QScrollArea, 0 QComboBox, boas-vindas no histórico da Conversa, regra dura escrita na tela, controles/intensidade/pausa funcionando, sub-aba Rede Wi-Fi com nomear/conhecido/ignorar e interruptor próprio, ação autônoma virando mensagem com horário no histórico sem roubar a tela, avatar e pílula reagindo, comandos de chat pelo caminho real. Tela Diário cheia mede 505 px de altura (cabe no painel de 540).
- **Ressalvas honestas:** não foi testado no seu Mint de verdade — janela ativa depende de `xdotool`, ociosidade de `xprintidle`, volume de `pactl` e brilho de `brightnessctl`/`xrandr`; sem essas ferramentas ele segue sem aquela percepção/ação, sem quebrar. A vigia de rede enxerga aparelhos que respondem na rede local; aparelho dormindo ou com MAC aleatório pode aparecer/sumir. Fechar processo comendo CPU pode fechar algo que você queria aberto — é o controle total que você pediu; o Diário registra e, quando é app da lista, o Desfazer reabre. Se o ritmo incomodar, Calmo resolve; "para de mexer" para na hora.

## Como instalar a v6.7
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (inclusive os novos `modo_vivo.py`, `rede_vigia.py` e `diario_ultron.py`).
3. **Não copia nenhum `.json` de dados daqui.** O `modo_vivo.json`, o `diario_ultron.json` e o `rede_conhecidos.json` são criados sozinhos no seu PC; a quarentena e o backup nascem em `~/.local/share/ultron/`.
4. Opcionais, uma vez: `sudo apt install xdotool xprintidle` (janela em uso + tempo ocioso) e `sudo apt install brightnessctl` (brilho). Sem eles, o Modo Vivo funciona do mesmo jeito, só percebe um pouco menos.
5. Roda: `python3 entalho.py`, lê o aviso na Conversa, abre **Diário do Ultron** no menu e confere os controles e a aba Rede Wi-Fi (nomeia sua TV Philips e seu celular quando aparecerem).

---

# Ultron v6.6.1 — correção do comando do OpenCV (base: v6.6) — Modo Vigia + Proteção com rosto de verdade + nuvem (Drive/OneDrive)

> **Correção v6.6.1:** o comando `sudo apt install python3-opencv-contrib` da v6.6 não existe no Linux Mint. Use só `sudo apt install python3-opencv`. Pra conferir se o reconhecimento veio junto: `python3 -c "import cv2; print(hasattr(cv2, 'face'))"` — se imprimir `True`, tá tudo certo e não precisa pip nenhum.

A tela **Proteção com rosto** saiu do "Em breve" (Celular e Notificações continuam em breve) e virou a central da câmera, com 3 sub-abas: **Câmera e rosto**, **Gravação e nuvem** e **Modo vigia**. A ideia é o vigia do seu espaço, tipo câmera de segurança caseira, usando a webcam que você já tem.

## Modo Vigia (o coração da v6.6)
- **Grava só quando tem movimento:** interruptor **Modo vigia** na sub-aba dele (ou pelo chat: "liga o modo vigia" / "desliga o modo vigia"). A câmera fica observando (diferença de quadros com OpenCV) e só grava quando algo se mexe; continua por **~10 segundos depois que o movimento para** e fecha o clipe: `ultron-vigia-AAAA-MM-DD-HHMMSS.mp4` (+ miniatura `.jpg` do mesmo nome), na pasta das gravações.
- **Sensibilidade** ajustável com botões **−/+** (1 = só movimento grande, 10 = qualquer mexidinha; padrão 5), salva na configuração. Ligado na mão, o vigia **fica salvo e retoma sozinho** ao abrir o Ultron.
- **Foto quando aparece um rosto:** `ultron-rosto-AAAA-MM-DD-HHMMSS.jpg` na pasta das gravações e aviso no chat ("Rosto detectado às 14:32 — foto salva em …"). Com o rosto cadastrado + opencv-contrib, o aviso diz se **é você** ou **rosto desconhecido**; sem contrib, só "rosto detectado". No máximo **1 foto/aviso por minuto** enquanto o rosto continua na frente (sem spam).
- **Resumo do dia em miniaturas:** fileira com os momentos de hoje (miniatura + hora), paginada com **Anterior/Próxima** (sem barra de rolagem). Clicar numa miniatura abre o clipe/foto no reprodutor padrão (`xdg-open`). Sem nada hoje: "Nenhum movimento hoje".
- **Combina com o agendamento:** em Configurações > Habilidades > Dispositivos, o botão **Modo: Contínua/Vigia** escolhe o tipo da janela agendada. Janela **vigia** (ex.: todo dia 06:00–12:00) liga o vigia naquele horário e desliga no fim, gravando só os momentos; janela **contínua** é a gravação de sempre (padrão — seus agendamentos antigos continuam contínuos, sem quebrar nada). Cancelar um agendamento vigia em andamento desliga o vigia dele.
- **Indicador "● Vigiando"** na tela Proteção com rosto e na **pílula** do Ultron ("👁 Vigiando · HH:MM").
- **Prioridade da câmera (uma captura só, nunca duas):** gravação manual/agendada **>** modo vigia **>** pré-visualização. Se uma gravação começar, o vigia pausa com aviso e **retoma sozinho** ao terminar. Com o vigia ligado, a pré-visualização mostra os quadros do próprio vigia.
- **Privacidade:** tudo fica no seu PC — e na sua nuvem, se você ligar o envio. Nada sai pra outro lugar. Sem OpenCV, o vigia mostra a dica de instalação e não finge funcionar.

## Câmera e rosto
- **Pré-visualização ao vivo** da webcam (640x480, fps limitado, thread separada — não trava a tela), botão **Ligar/Desligar câmera**. Ao sair da tela, a câmera é liberada (o vigia, se ligado, continua vigiando). Sem OpenCV: dica `sudo apt install python3-opencv`, sem quebrar.
- **Detecção de rosto** com caixa colorida (Haar cascade do OpenCV): verde = reconhecido, vermelho = desconhecido, amarelo = só detectado. Status na tela: "Rosto reconhecido", "Rosto desconhecido" ou "Nenhum rosto".
- **Cadastrar meu rosto:** captura ~20 amostras em alguns segundos (com progresso na tela) e salva **só neste PC**, na pasta `rosto_cadastro/` ao lado dos .py. **Apagar cadastro** apaga amostras e modelo. Com **opencv-contrib** (o `python3-opencv` do Mint normalmente já traz o reconhecimento; se faltar, `pip install --user --break-system-packages opencv-contrib-python` — não existe pacote `python3-opencv-contrib` no apt), treina o reconhecimento LBPH; sem ele, só detecção de presença + a dica na tela.
- **Honestidade:** nesta versão a proteção **só mostra e cadastra — ainda NÃO trava nem desbloqueia o Ultron**. Nenhuma imagem sai do PC (exceto pra sua nuvem, se o envio estiver ligado).

## Gravação e nuvem (mesmos controles, espelhados)
- **Gravar/Parar** com indicador e tempo decorrido + **lista de agendamentos com Cancelar**, na sub-aba Gravação e nuvem. É o **mesmo gravador/agendador** de Habilidades > Dispositivos e do chat: gravar por um lugar reflete no outro, nunca duas gravações ao mesmo tempo. Ao parar, mostra onde salvou, igual em Habilidades.
- **Escolher pasta:** caminho atual visível na tela + botão **Escolher pasta** (seletor do sistema), refletido também em Habilidades > Dispositivos. A escolha fica salva (`webcam_config.json`) e vale pra botão, chat, agendamento, clipes/fotos do vigia e limpeza. Padrão continua `~/Vídeos` (ou `~/Videos` se já existir). **Trocar de pasta não move nada:** as gravações antigas ficam onde estavam; o total de espaço e a limpeza passam a contar a pasta atual. Se a pasta escolhida sumir ou não der pra escrever nela, o Ultron avisa e volta pra pasta padrão em vez de quebrar a gravação.
- **Limpeza automática:** guardar por **7 dias** (padrão), ajustável com **−/+** (mínimo 1 dia), salvo na configuração. Roda **ao abrir o Ultron** e **ao terminar cada gravação/clipe**. Apaga **SOMENTE** arquivos do próprio Ultron na pasta atual — `ultron-webcam-*.mp4`, `ultron-vigia-*.mp4`, fotos `ultron-rosto-*.jpg` e miniaturas `ultron-vigia-*.jpg` — mais velhos que o limite. Nunca outros arquivos, nunca fora dessa pasta, nunca o arquivo que está gravando nem o pendente de envio pra nuvem. A tela mostra **quanto espaço as gravações ocupam** ("Gravações: 12 arquivos · 1,8 GB") e a **última limpeza** ("hoje, 3 arquivos apagados" / "nenhum arquivo apagado").
- **Enviar pra nuvem ao terminar** (interruptor, **desligado** de fábrica): gravar em tempo real direto na nuvem não é confiável (a nuvem não é uma pasta local; se a internet cair no meio, perde a gravação). O Ultron grava local como sempre e, **ao fechar cada arquivo** (gravação contínua de 1h, clipe do vigia e foto de rosto), envia sozinho via **rclone**. **Destino escolhível** entre os remotes configurados no rclone — **Google Drive, OneDrive** (seu 1 TB!) ou outro — um botão por remote, o escolhido fica marcado e salvo; com um remote só, ele já vem selecionado. Pasta de destino configurável (padrão **Ultron Webcam**).
  - **Configurar o rclone (uma vez):** `sudo apt install rclone`, depois `rclone config` → **n** (novo remote) → dê um nome (ex.: `onedrive`) → escolha o tipo **Microsoft OneDrive** (ou **Google Drive**) → siga a autorização no navegador → confirme. **Nada de senha do Google/Microsoft dentro do Ultron:** a autorização fica no rclone, fora do app. Sem rclone ou sem remote, a tela mostra essa dica e o interruptor não finge que está funcionando (os arquivos esperam na fila).
  - **Status do último envio** na tela (enviando/enviado/erro, arquivo e hora), envio em thread separada sem travar a interface, **nova tentativa automática** se falhar (espera de 1, 5, 15 min) e **fila persistente** na configuração — sobrevive a fechar e abrir o Ultron.
  - **Apagar do PC depois de enviar** (desligado de fábrica): só apaga o arquivo local **depois do envio confirmado**; nunca se o envio falhou ou está pendente. Arquivo pendente também é protegido da limpeza por idade.

## Correção da bolha do chat
- A bolha de confirmação do agendamento cortava o texto no meio ("...arquivos de"). Causa: o rótulo com quebra de linha entrava sem largura máxima e o Qt calculava a altura pra uma largura maior que a caixa. Agora a largura é limitada à caixa, a altura é **medida pelo conteúdo** e as páginas do chat são montadas por altura — texto longo aparece **inteiro**.

## Arquivos e testes
- **Novos:** `protecao_rosto.py` (tela), `vigia.py` (modo vigia), `rosto.py` (detecção/cadastro/LBPH), `drive_envio.py` (envio pra nuvem via rclone, fila persistente). **Alterados:** `webcam_gravacao.py` (configuração local `webcam_config.json`: pasta, retenção, nuvem, vigia; limpeza automática; liberadores de câmera; agendamento em modo vigia), `entalho.py` (tela nova no menu fora do "Em breve", limpeza/envio/vigia ao abrir, aviso de rosto no chat, indicador na pílula, bolha do chat), `habilidades.py` (pasta/nuvem refletidos, botão Modo Contínua/Vigia, cartão "Modo vigia"), `comandos.py` (chat liga/desliga o vigia). Continuam 14 telas; nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado. Botões de controle com 28 px (miniaturas são imagens clicáveis de 92 px).
- **Testes:** `py_compile` em todos os .py (inclusive `oculto/`) OK. Núcleo com motor/quadros sintéticos e rclone falso — **67 checks, 0 falhas**: limpeza apaga só os 4 padrões antigos do Ultron e preserva recente, outro nome, subpasta, arquivo gravando e pendente de nuvem; pasta escolhida recebe a gravação do motor falso, pasta sumida/sem escrita cai pra padrão com aviso, limpeza olha a pasta nova; rclone falso com remotes drive+onedrive detectados, envio foi pro `onedrive:Ultron Webcam`, falha agenda retry de ~60 s sem apagar o local, "apagar depois de enviar" só apagou após sucesso, dica sem remote menciona Drive e OneDrive; vigia sintético: movimento abre clipe `ultron-vigia-…`, silêncio de 10 s fecha, foto de rosto 1x/min com aviso "Rosto reconhecido às 14:32", miniaturas do dia; Haar + cadastro de 20 amostras + LBPH treinando com imagem sintética; agendamento vigia liga/desliga o vigia sem tocar no gravador, contínua grava, JSON antigo sem modo vira contínua. Smoke offscreen (`QT_QPA_PLATFORM=offscreen`, PyQt5 + OpenCV-contrib instalados só no ambiente de teste) — **54 checks, 0 falhas**: 14 telas abertas, 0 QScrollArea, 0 QComboBox, sub-abas da Proteção cabendo no painel (365/445/265 px), Ligar câmera sem webcam dá erro tratado, gravar pela Proteção reflete o indicador em Habilidades e parar por lá mostra onde salvou na Proteção, retenção/pasta/espaço/nuvem/sensibilidade na tela, miniaturas paginadas 6+2 com clique abrindo o .mp4, bolha longa inteira (558x78 px medidos), sair da tela libera a prévia. Extra — **15 checks, 0 falhas**: sem OpenCV vigia/prévia/cadastro mostram a dica sem fingir, vigia com captura falsa pausa pra gravação e retoma, chat liga/desliga o vigia. Observação: no ambiente de teste o processo aborta ao sair com "QThread: Destroyed while thread is still running" — já acontecia nas versões anteriores, não é regressão da v6.6.
- **Ressalva honesta:** não foi testado com webcam de verdade no seu Mint (o ambiente de teste não tem câmera; OpenCV foi instalado só lá). No seu PC: instala o OpenCV (`sudo apt install python3-opencv`), abre Proteção com rosto, liga a câmera, cadastra o rosto, liga o modo vigia e passa na frente — deve gravar o clipe, tirar a foto e avisar no chat. Pra nuvem, configura o rclone pro OneDrive e testa com uma gravação curta antes de confiar o arquivo importante.

## Como instalar a v6.6
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (inclusive os novos `protecao_rosto.py`, `vigia.py`, `rosto.py` e `drive_envio.py`).
3. **Não copia nenhum `.json` de dados daqui.** O `webcam_config.json` (pasta, retenção, nuvem, vigia) e a pasta `rosto_cadastro/` são criados sozinhos no seu PC.
4. Instala o OpenCV uma vez: `sudo apt install python3-opencv` (sem ele, gravação continua funcionando via ffmpeg, mas prévia/vigia/rosto mostram a dica).
5. Pra nuvem (opcional): `sudo apt install rclone` e `rclone config` pro seu OneDrive/Google Drive.
6. Roda: `python3 entalho.py`, abre **Proteção com rosto** no menu e testa câmera, cadastro e modo vigia.

---

# Ultron v6.5 — Gravação da webcam (botão, chat e agendamento recorrente)

## O que mudou na v6.5
Gravar a webcam de **três jeitos**, sempre **só vídeo, sem áudio**, salvando `.mp4` na pasta **Vídeos** (`~/Vídeos` ou `~/Videos`, a que existir; se nenhuma, cria `~/Vídeos`):

1. **Botão:** Configurações > Habilidades > Dispositivos, seção "Gravação da webcam": botões **Gravar** e **Parar** (28 px), indicador "● Gravando" com o tempo decorrido e o número do arquivo atual. Ao parar, a tela mostra onde salvou.
2. **Chat:** "grava minha webcam" começa e "para de gravar" para (aceita variações: "gravar webcam", "começa a gravar", "para a gravação" etc.). Se já estiver gravando, avisa em vez de abrir outra; se não estiver e pedir parar, avisa também. Ao parar, o chat confirma com o caminho (ou a lista de arquivos, se foram vários).
3. **Agendamento de início e término**, na mesma tela ou pelo chat, **único ou recorrente**:
   - Na tela: campos de hora de início/término (HH:MM), botões de dia **Seg Ter Qua Qui Sex Sáb Dom** (liga/desliga cada um), atalhos **Todo dia** e **Dias úteis** (marca Seg–Sex), botão **Agendar** e lista dos agendamentos com **Cancelar** individual (mostra ex.: "Dias úteis 12:00–00:00 · próxima Seg 14/12 12:00").
   - **Sem nenhum dia marcado = agendamento único** (hoje; se o início já passou, amanhã — a confirmação diz qual). **Com dias marcados = repete toda semana** nesses dias, até cancelar. Cancelar apaga de vez, inclusive o recorrente (se estiver gravando, encerra a gravação dele também).
   - Pelo chat, por exemplo:
     - "grava minha webcam das 14:00 às 15:00" (uma vez)
     - "grava minha webcam todo dia das 6:00 às 12:00" → confirma "Todo dia 06:00–12:00"
     - "grava minha webcam dias úteis do meio-dia à meia-noite" ou "grava minha webcam dias úteis das 12:00 às 00:00" → confirma "Dias úteis 12:00–00:00"
     - "grava minha webcam segunda, quarta e sexta das 9:00 às 10:00" (aceita seg/ter/qua/qui/sex/sáb/dom, "de segunda a sexta", com ou sem acento, "6 da manhã", "meio-dia", "meia-noite")
     - "mostra os agendamentos da webcam" e "cancela todos os agendamentos da webcam" também funcionam.
   - Os agendamentos ficam salvos em `webcam_agendamentos.json`, ao lado dos .py, e **sobrevivem a fechar e abrir o Ultron**. Recorrente não some depois de uma ocorrência: continua ativo para a próxima.

## Regras do agendamento (honestidade)
- **Só grava com o Ultron aberto.** Não há serviço em segundo plano: se o Ultron estiver fechado na hora, não grava. Isso está avisado na tela de agendamento também.
- Se o Ultron **abrir no meio da janela** agendada (ex.: abriu às 08:00 um agendamento todo dia 06:00–12:00), a gravação **começa atrasada**, só pelo tempo que resta, e avisa no chat. Janela que **já acabou** não grava retroativo: a ocorrência é pulada (a recorrente segue para a próxima; agendamento único vencido é descartado com aviso).
- **Término menor ou igual ao início = termina no dia seguinte.** Ex.: 12:00–00:00 são 12 horas, até o fim do mesmo dia; nos dias úteis, a ocorrência de sexta termina sábado 00:00 e sábado/domingo não iniciam gravação nova. 23:00–01:00 cruza a meia-noite. Início e término **iguais** são recusados, e a janela máxima é de **12 horas** por agendamento (proteção contra erro de horário e disco cheio).
- Agendamento criado no meio da janela de hoje (ex.: às 14:30 criar "todo dia 14:00–15:00") **não** começa no meio: a primeira ocorrência é a próxima, e a confirmação diz a data dela.
- Se na hora agendada já houver outra gravação em andamento, aquela ocorrência é **pulada com aviso** (não abre uma segunda câmera); a recorrente continua para a próxima.
- Gravar "por X minutos" pelo chat ainda não existe: o Ultron avisa e sugere usar horário de início/término.

## Arquivos de 1 hora + espaço em disco
- Gravação longa **não** vira um arquivo gigante: é dividida em **arquivos de no máximo 1 hora**, nomeados pela hora em que cada um começou: `ultron-webcam-2026-12-12-0600.mp4`, `-0700.mp4`, … Todo dia 06:00–12:00 gera 6 arquivos (-0600 até -1100); dias úteis 12:00–00:00 gera 12 arquivos (-1200 até -2300). Vale também para gravação manual longa (botão/chat) que passar de 1 hora. A troca fecha o arquivo da hora e abre o próximo na hora (pausa de fração de segundo). Se já existir arquivo com o mesmo nome, ganha sufixo (-2, -3…) — nunca sobrescreve.
- Qualidade moderada de propósito: **640x480, ~20 fps, só vídeo**. Estimativa honesta de espaço: **~0,1 a 0,6 GB por hora** (cena parada gasta bem menos que cena com muito movimento). Ou seja: **6 horas ≈ 0,6–3,6 GB por dia** e **12 horas ≈ 1,2–7 GB por dia útil**. Confira o espaço livre do disco se for gravar todo dia — os arquivos antigos **não** são apagados sozinhos.

## Motor (sem instalar nada obrigatório)
- Tenta **OpenCV** (`cv2.VideoCapture`, codec mp4v, pede 640x480 à câmera sem exigir — se ela entregar outro tamanho, grava assim); se o OpenCV não existir ou não abrir a câmera/arquivo, tenta **ffmpeg** com entrada v4l2 (`/dev/video0`, 640x480/20 fps, libx264 CRF 28 quando existe, senão mpeg4). Se nenhum dos dois existir, mostra a dica `sudo apt install ffmpeg` e não quebra nada.
- A gravação roda em thread separada (a tela não trava). Parada limpa: no ffmpeg encerra com `q` (depois SIGINT; só mata no timeout) e no OpenCV fecha o arquivo direito — mp4 válido.
- Webcam desligada/ocupada/inexistente: mensagem clara na tela e no chat, sem travar. Com uma gravação em andamento, o botão de ligar/desligar a câmera avisa para parar a gravação antes.
- **Sem áudio** nos dois motores, de propósito.

## Arquivos e testes
- **Arquivo novo:** `webcam_gravacao.py` (motor, agendador com JSON, comandos de chat — sem Qt, testável com motor falso). **Alterados:** `habilidades.py` (seção de gravação/agendamento em Dispositivos + 2 cartões novos "Gravar webcam"/"Parar gravação", agora 23 habilidades), `comandos.py` (comandos de webcam antes do caminho instantâneo), `entalho.py` (avisos de gravação/agendamento no chat). Nenhuma tela ou índice mudou: continuam 14 telas e 6 abas de Configurações. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes:** `py_compile` em todos os .py OK; núcleo com motor falso e relógio mock — 75 checks, 0 falhas (rotação de 6 arquivos 06:00–12:00 e 12 arquivos 12:00–00:00 com nomes/horários certos, dias úteis sexta 12:00 → sábado 00:00 → próxima segunda, sábado/domingo sem iniciar, recorrente continua após a ocorrência, persistência/recarregamento dos dias no JSON, reabrir no meio da janela começa atrasado avisando, janela perdida não grava retroativo, único com início passado vai para amanhã, cancelamento, já-gravando/parar-sem-gravar, parsing de todos os exemplos de chat acima); sem webcam (VM sem câmera) o Gravar dá erro tratado sem travar, e o ffmpeg com dispositivo falso falha limpo sem deixar arquivo vazio; parada do ffmpeg com `q` gerou mp4 válido (conferido com ffprobe, fonte sintética). Smoke offscreen (`QT_QPA_PLATFORM=offscreen`): 14 telas + 6 abas + 3 sub-abas abertas, 0 QScrollArea, 0 QComboBox, atalhos Todo dia/Dias úteis marcando os dias certos, agendar/cancelar pela tela, aba Habilidades com 468 px de altura (cabe nos ~486 úteis). Observação: neste ambiente de teste o processo aborta ao sair com "QThread: Destroyed while thread is still running" — acontece igual na v6.4, não é regressão da v6.5.
- **Ressalva honesta:** não foi testado com webcam de verdade no Mint (o ambiente de teste não tem câmera nem OpenCV). No seu PC, testa primeiro uma gravação curta pelo botão e confere o arquivo na pasta Vídeos; se der erro, a mensagem diz o motivo (câmera desligada/ocupada, falta ffmpeg…).

## Como instalar a v6.5
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (inclusive o novo `webcam_gravacao.py`).
3. **Não copia nenhum `.json` de dados daqui.** O `webcam_agendamentos.json` é criado sozinho no primeiro agendamento.
4. Se a gravação disser que falta motor, instala uma vez: `sudo apt install ffmpeg` (o OpenCV é opcional).
5. Roda: `python3 entalho.py` e testa: Configurações > Habilidades > Dispositivos > **Gravar**, ou no chat "grava minha webcam".

---

# Ultron v6.4 — Gmail + Agenda sem OAuth + caminho instantâneo

Ideias estudadas do Open Ultron (github.com/codeWithNitish01/OpenUltron),
adaptadas ao Ultron do Carlos: simples, no Linux Mint, sem voz.

## O que mudou na v6.4
- **Gmail sem OAuth (`google_simples.py`, novo):** lê os e-mails não lidos por IMAP com uma **senha de app** do Google — sem projeto no Google Cloud, sem `credentials.json`, sem instalar biblioteca (só biblioteca padrão do Python). **Só leitura:** a caixa abre com `readonly=True` e só os cabeçalhos são lidos (`BODY.PEEK`), então nem marca como lido, e o Ultron nunca envia e-mail. E-mail importante (prazo, boleto, reunião, vencimento no assunto) vem primeiro, marcado com "!".
- **Agenda sem OAuth (`google_simples.py`):** lê os compromissos de hoje pela **URL secreta no formato iCal** da agenda. Só leitura. O leitor de .ics é próprio, sem dependência: entende evento com hora e fuso (`TZID`, UTC convertido para America/Sao_Paulo), evento de dia inteiro (inclusive de vários dias) e repetição simples (`RRULE` diária/semanal/mensal/anual, com `INTERVAL`, `COUNT`, `UNTIL` e `BYDAY` no semanal). Limitação conhecida: repetição muito exótica (ex.: "segunda terça do mês", `BYSETPOS`) pode não aparecer — o resto da agenda continua normal.
- **Aba nova "Google" nas Configurações (`config_google.py` + `config_tela.py`):** Configurações agora tem 6 abas (Painel | Aparência | Cérebro | Habilidades | Personalizar | **Google**). Na aba Google: e-mail, senha de app (aparece escondida, em bolinhas) e URL secreta da Agenda, botão **Salvar** e botões **Testar Gmail / Testar Agenda**, que leem de verdade e mostram o resultado na hora. Salva em `google_config.json`, ao lado dos .py, com permissão só do dono (600). **SEGREDO:** a senha de app e a URL secreta dão acesso de leitura à conta — nunca compartilhe o `google_config.json`, nunca suba ele para o GitHub. Tem um `google_config.exemplo.json` de modelo, sem nada de verdade dentro.
- **Onde aparece:** botão **"Ler Gmail"** da tela Organizar (usa o caminho novo primeiro; sugestões ganham "!" nos importantes) e no chat: **"meus e-mails"** lista os não lidos com "!" nos importantes, **"agenda de hoje"** lista os compromissos de hoje. Sem configuração, os dois mostram o passo a passo curto em vez de quebrar. O caminho antigo (OAuth, `gmail_organizar.py`, `credentials.json` + `token.json`) **continua funcionando como reserva** para quem já configurou — nada foi apagado.
- **Caminho instantâneo local (`instantaneo.py`, novo; ligado em `comandos.py` antes do Cérebro):** comando simples resolve na hora, **sem chamar IA nenhuma**. Entende com ou sem acento e com "Ultron," na frente:
  - "que horas são" / "que dia é hoje"
  - volume: "aumenta o volume", "diminui o som", "volume em 40", "mudo" / "tira o mudo" (via `pactl`, reserva `amixer`)
  - mídia: "pausa a música", "continua", "próxima música", "música anterior" (via `playerctl`, o mesmo da tela Música)
  - abrir aplicativo comum pelo nome, de uma lista fechada: navegador, arquivos, terminal, calculadora, editor de texto, configurações, loja, fotos, documentos, downloads, Spotify, YouTube
  - "trava a tela" (via `loginctl`, reservas do Cinnamon/xdg)
  - "como está a bateria" (lê `/sys/class/power_supply`; em desktop avisa que não tem bateria)
  - O que não casa cai no caminho de sempre (comandos conhecidos e depois o Cérebro Groq → Gemini → Ollama), sem mudar nada. **Ação arriscada NÃO entra no caminho instantâneo:** desligar continua pedindo o "sim", e não há enviar e-mail nem apagar arquivo por comando.
- **O resto é a v6.3 intacta:** 14 telas, telas ocultas continuam em `oculto/`, mapa/satélite + marcadores do Obsidian no Início, YouTube na Música, sem barra de rolagem em lugar nenhum, botões pequenos (28 px), sem voz.
- **Arquivos novos:** `google_simples.py`, `instantaneo.py`, `config_google.py`, `google_config.exemplo.json`. **Arquivos alterados:** `comandos.py` (caminho instantâneo + "meus e-mails"/"agenda de hoje"), `organizar.py` (Ler Gmail pelo caminho novo primeiro), `config_tela.py` (aba Google). Nenhum outro arquivo mudou.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`):** `py_compile` em todos os `.py` OK (37 arquivos, inclusive `oculto/`); reconhecimento do caminho instantâneo testado com 21 frases que têm que casar e 9 que NÃO podem casar (desligar, apagar arquivo, mandar e-mail e pergunta livre caem fora, como deve ser); leitor de .ics testado com agenda de exemplo (evento com `TZID`, evento UTC convertido, dia inteiro, vários dias, semanal `BYDAY`, diário com `COUNT` já encerrado); Gmail/Agenda sem configuração mostram o passo a passo sem quebrar; smoke test abriu as 14 telas e as 6 abas de Configurações, aba Google com 403 px de altura (cabe no painel), 0 QScrollArea. Observação honesta: neste ambiente de teste a aba Cérebro mediu 534 px de `sizeHint` — medido igual na v6.3, ou seja, já era assim antes desta versão (fonte do ambiente de teste), não foi regressão da v6.4.

## Como conectar Gmail e Agenda na v6.4 (só você pode fazer, no seu PC)
Não precisa mais de projeto no Google Cloud nem de `credentials.json`.

**Gmail (senha de app):**
1. Ative a **verificação em duas etapas** na sua conta Google (myaccount.google.com > Segurança) — a senha de app só existe com ela ligada.
2. Ainda em myaccount.google.com > Segurança, abra **"Senhas de app"**, crie uma com o nome **Ultron** e copie os 16 caracteres.
3. No Ultron: **Configurações > Google**. Cole o seu e-mail e a senha de app e toque em **Salvar**.
4. Toque em **Testar Gmail**. Se der ok, pede no chat: "meus e-mails" — ou usa o botão "Ler Gmail" da tela Organizar.

**Agenda (URL secreta iCal):**
1. Abra o Google Agenda no navegador (calendar.google.com).
2. Engrenagem > **Configurações** > a sua agenda.
3. Role até **"Integrar agenda"** e copie o **"Endereço secreto no formato iCal"** (termina em `.ics`).
4. No Ultron: **Configurações > Google**. Cole a URL e toque em **Salvar**.
5. Toque em **Testar Agenda**. Se der ok, pede no chat: "agenda de hoje".

**Segredo, de verdade:** a senha de app e a URL secreta ficam em `google_config.json`. Quem tiver esse arquivo lê seu Gmail e sua agenda. Nunca compartilhe, nunca suba para o GitHub, não mande por mensagem. Se desconfiar que vazou: apague a senha de app no Google (myaccount.google.com > Segurança > Senhas de app) e redefina a URL secreta da agenda nas configurações do Google Agenda.

## Como instalar a v6.4
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis` (inclusive os 3 novos: `google_simples.py`, `instantaneo.py`, `config_google.py`). Se quiser, copia também o `google_config.exemplo.json` de modelo.
3. **Não copia nenhum `.json` de dados daqui** (tarefas, lembretes, memória etc. são os seus, que já estão no `~/jarvis`). O `google_config.json` de verdade é criado pela aba Google quando você salvar.
4. Roda: `python3 entalho.py`
5. Configura o Google em Configurações > Google (passo a passo acima) e testa no chat: "que horas são", "aumenta o volume", "meus e-mails", "agenda de hoje".

---

# Ultron v6.3 — Telas ocultas + YouTube na Música

## O que mudou na v6.3
- **Resumo da Manhã, Timers, Limpeza e Gerenciador DESATIVADOS (a pedido do Carlos — nada funcionava):** as 4 telas saíram do menu lateral e do stack. O código NÃO foi apagado: os arquivos `resumo_manha.py`, `calendario.py`, `timers.py`, `limpeza.py` e `gerenciador.py` foram movidos para a pasta `oculto/`, com `oculto/README_OCULTO.txt` explicando o que cada um era e como reativar depois. Nenhum dado foi apagado (os .json continuam na pasta principal, e os dados do Google do Resumo da Manhã — `credentials.json`, `token_calendario.json`, `token.json` — continuam na pasta do Ultron).
- **O que sumiu junto:** o botão "Resumo da Manhã" nos comandos rápidos do Início, o cartão "Resumo do Gerenciador" da tela Meu PC, a habilidade "Timer" da lista de Habilidades, e o comando de chat "timer de X minutos" (agora só avisa que Timers está desativado, em vez de quebrar). Quem chamar uma dessas telas por atalho antigo (nome) recebe o aviso na Conversa, no mesmo padrão do Rotinas (desativada desde a v5.7).
- **Stack novo: 14 telas (0–13):** 0 Pílula, 1 Início, 2 Memória, 3 Meu PC, 4 Organizar, 5 Hábitos, 6 Música, 7 Modo imersivo, 8 Entalho, 9 Conversa, 10 Celular, 11 Proteção com rosto, 12 Notificações, 13 Configurações. (Na v6.2 eram 18: saíram Timers (6), Gerenciador (14), Limpeza (15) e Resumo da Manhã (17).) Aproveitando, os atalhos que chamavam a Conversa pelo índice velho (10) foram corrigidos para o 9 — o nome já resolvia, mas o número estava desatualizado.
- **YouTube na tela Música (`musica.py`):** seção nova no fim da tela, sem chave de API e sem instalar nada obrigatório. Campo de busca + botão "Buscar no YouTube" (abre os resultados no navegador padrão) e botão "▶ Tocar" (toca o áudio do primeiro resultado via yt-dlp + mpv, sem vídeo) e "■ Parar" (para o mpv). Sem yt-dlp ou sem mpv instalado, o botão Tocar avisa o que falta instalar (`sudo apt install mpv` | `pip install yt-dlp`) e abre os resultados no navegador em vez de quebrar. O que já existia (playerctl/Spotify, capa, volume) não mudou.
- **Arquivos alterados:** `entalho.py` (imports, construção do stack, menu, trocar_tela, ação de timer), `comandos.py` (comando de timer), `meupc.py` (cartão do Gerenciador), `habilidades.py` (habilidade Timer), `musica.py` (seção YouTube). **Arquivos movidos:** `resumo_manha.py`, `calendario.py`, `timers.py`, `limpeza.py`, `gerenciador.py` → `oculto/`. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`):** `py_compile` em todos os `.py` OK (inclusive os de `oculto/`); smoke test abriu as 14 telas restantes; menu sem Resumo da Manhã, Timers, Limpeza nem Gerenciador; os 5 arquivos ocultos existem em `oculto/`; 0 QScrollArea.

# Ultron v6.2 — Satélite, zoom e notas do Obsidian no mapa

## O que mudou na v6.2
- **Linha "Escreva, fale ou diga 'Ei, Ultron'" removida do Início (`entalho.py`):** a saudação ("Bom dia/Boa tarde/Boa noite, Carlos!") continua, e o campo "Pergunte ao Ultron..." continua no mesmo lugar. Só o texto de instrução saiu — era ele que deixava o meio da tela "vago" na v6.1, e agora o cartão de mapa ocupa esse espaço.
- **Botão Mapa / Satélite no cartão (`mapa_tempo.py`):** um botão pequeno (28 px) no canto superior esquerdo do mapa alterna entre Mapa de ruas (OpenStreetMap) e Satélite (Esri World Imagery — `server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}`). O botão mostra para onde vai: no mapa de ruas ele diz "Satélite", no satélite ele diz "Mapa".
- **Zoom + e − no mapa (`mapa_tempo.py`):** dois botões pequenos (28 px) no canto superior direito do mapa. Cada toque muda o zoom e recarrega os tiles. O zoom vai de 10 a 16 (começa no 12, como antes) e trava nos limites — o botão desabilita quando chega no mínimo ou no máximo. O mapa em cache agora é salvo por modo e zoom (`mapa_cache_<modo>_<zoom>.png`); o `mapa_itaguai.png` da v6.1 continua valendo como cache do mapa de ruas no zoom 12.
- **HONESTIDADE — satélite NÃO é tempo real:** a imagem de satélite é uma FOTO recente, atualizada de tempos em tempos pelo provedor (Esri) — não é vídeo ao vivo, não mostra o agora. O que é ao vivo é o clima (Open-Meteo, atualizado a cada meia hora ou pelo botão "Atualizar"). O cartão diz isso em texto curto, logo abaixo do mapa: "Satélite: foto recente, não é vídeo ao vivo. O que é ao vivo é o clima." Não prometemos tempo real em lugar nenhum. Se os tiles de satélite falharem ao baixar, o cartão volta sozinho para o mapa de ruas e avisa no status ("Satélite indisponível — mapa de ruas"), sem quebrar nada.
- **Notas do Obsidian no mapa (`obsidian_vault.py` + `mapa_tempo.py`):** se o vault estiver configurado (o mesmo caminho que o grafo da Memória já usa, em `memoria_ultron.json`, chave `"vault_obsidian"`), as notas `*.md` que tiverem coordenadas aparecem como marcadores VERDES no mapa (o vermelho continua sendo Itaguaí). Clicar num marcador verde mostra o título da nota logo abaixo do mapa; clicar longe de qualquer marcador volta a mostrar "Itaguaí - RJ". Só aparecem as notas que estão dentro da área do mapa — nota longe demais não aparece e não quebra nada. Sem vault configurado, ou sem notas com coordenadas, o mapa mostra só o marcador de Itaguaí, sem erro.
- **Formato das notas com coordenadas (qualquer um dos dois jeitos):**
  ```markdown
  ---
  lat: -22.8700
  lon: -43.7900
  ---

  # Praia de Itacuruçá

  Texto da nota...
  ```
  ou uma linha em qualquer lugar da nota:
  ```markdown
  local: -22.8400, -43.7600
  ```
  Valem também `latitude`/`longitude`, `lng` no lugar de `lon`, `geo:` no lugar de `local:` e `geo: [lat, lon]` (lista). O primeiro número é sempre a latitude (norte-sul, -90 a 90) e o segundo a longitude (leste-oeste, -180 a 180), com ponto decimal. Coordenada fora do alcance é ignorada. O título do marcador é o nome do arquivo sem o `.md`. Para configurar o vault, é o mesmo caminho de antes: na tela Memória, o campo do vault do Obsidian (salva em `memoria_ultron.json`).
- **Arquivos alterados:** `entalho.py` (linha de instrução removida), `mapa_tempo.py` (modo satélite, zoom, marcadores do Obsidian, aviso de honestidade, cache por modo/zoom), `obsidian_vault.py` (novas funções `ler_notas_com_coordenadas()` e `carregar_notas_com_coordenadas()`). Nenhum outro arquivo mudou. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`, PyQt5 5.15):** `py_compile` em todos os `.py` OK (34 arquivos); smoke test abriu as 18 telas do painel sem erro; linha "Escreva, fale ou diga" ausente e campo de pergunta presente; Início cabe na janela (coluna direita ~433 px de 540 px); toggle Mapa/Satélite baixou os tiles reais do Esri e criou o cache; zoom +/− recarregou os tiles e travou em 10 e 16; com os tiles de satélite bloqueados (simulado), voltou sozinho para o mapa de ruas com o aviso no status; com um vault de teste (3 notas com coordenadas em frontmatter, `local:` e `geo: [lat, lon]`, 1 sem coordenadas e 1 inválida ignoradas), os 3 marcadores verdes apareceram e o clique mostrou o título da nota; sem vault, só o marcador de Itaguaí, sem erro; 0 QScrollArea na aplicação inteira. 40 checks, 0 falhas.

# Ultron v6.1 — Mapa com previsão do tempo no Início

## O que mudou na v6.1
- **Cartão "Tempo em Itaguaí" no meio da tela Início (`mapa_tempo.py`, novo):** aquela parte "vaga" do Início, onde só aparecia "Escreva, fale ou diga 'Ei, Ultron'", agora tem um mapa de Itaguaí/RJ com marcador vermelho na cidade e, ao lado, a previsão do tempo: temperatura e condição agora, umidade, vento e os próximos 4 dias (máx/mín). Botão pequeno "Atualizar" (28 px). Os cartões de lembretes/tarefas/pendências, os comandos rápidos ("Que horas são", "Toca Spotify", "Como está o tempo em Itaguaí" — continua funcionando) e o campo "Pergunte ao Ultron..." não mudaram.
- **Mapa:** 2x2 tiles do OpenStreetMap (tile.openstreetmap.org, zoom 12) montados na hora, com o marcador desenhado na posição exata de Itaguaí (lat -22.8526, lon -43.7753). Se os tiles não baixarem, tenta o mapa estático (staticmap.openstreetmap.de); se nem ele vier, usa a imagem em cache (`mapa_itaguai.png`); se não houver imagem nenhuma, mostra um painel escuro com "Itaguaí - RJ" em texto.
- **Tempo:** Open-Meteo, API gratuita sem chave, só urllib/json (mesma fonte da tela Organizar). Sem internet, o cartão mostra "sem conexão" e mantém o último clima salvo (`clima_cache.json`), sem quebrar a tela. O download roda numa thread — a tela não trava enquanto carrega.
- **Atualização:** o cartão carrega sozinho ao abrir o Ultron e, ao voltar para o Início, só recarrega se já passou meia hora da última atualização boa (o botão "Atualizar" força na hora).
- **Arquivos alterados:** `entalho.py` (import guardado de `mapa_tempo`, cartão no Início, recarga no `trocar_tela(1)`). **Arquivo novo:** `mapa_tempo.py`. Nenhum outro arquivo mudou. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`, PyQt5 5.15):** `py_compile` em todos os `.py` OK; smoke test abriu as 18 telas do painel; o mapa composto a partir dos tiles reais foi conferido visualmente (mostra Itaguaí, São Francisco Xavier, Santa Cândida e o marcador vermelho na cidade); com a rede bloqueada (simulada), o cartão mostra "sem conexão" e o último clima salvo sem quebrar; 0 QScrollArea na aplicação inteira.

# Ultron v6 — Resumo da Manhã (o poder do OpenJarvis, com a cara simples do Ultron)

## O que mudou na v6
- **Tela nova "Resumo da Manhã" (`resumo_manha.py`, item no menu logo depois de Início):** de manhã, em texto curto e direto, o que tem na agenda de hoje, os e-mails importantes (com "!" nos de prazo/boleto/reunião/vencimento), as tarefas e lembretes de hoje, os hábitos do dia e o clima de Itaguaí. É a ideia do OpenJarvis do reel do @olucaoferraz (assistente que lê Gmail e agenda e conta de manhã o que importa), mas dentro do Ultron — mesma janelinha simples, sem complicar o resto.
- **Agenda do Google (`calendario.py`, novo):** lê os compromissos de hoje da Agenda, SÓ LEITURA (escopo `calendar.readonly`) — nunca cria, edita ou apaga compromisso. Mesmo padrão OAuth do Gmail: usa o MESMO `credentials.json`, mas o token fica em arquivo próprio, `token_calendario.json`, porque o token do Gmail (`token.json`) foi autorizado só para o Gmail. Sem configuração, a tela mostra o passo a passo curto em vez de quebrar; sem a biblioteca, explica como instalar.
- **Reuso do que já existia:** e-mails não lidos via `gmail_organizar.listar_nao_lidos()` (só lista se já estiver autorizado — senão, vira aviso, nunca abre o navegador do nada); tarefas/lembretes de hoje via `organizar.json` (tarefa pendente sem data, ou com data de hoje/vencida; lembrete com data de hoje/vencida, ou criado hoje); hábitos via `habitos.json`; clima de Itaguaí via Open-Meteo, sem chave (o mesmo do Organizar).
- **Botões pequenos (28 px): "Gerar resumo", "Atualizar" e "Copiar resumo"** (+ "Conectar Agenda", que só aparece quando falta autorizar a agenda). "Gerar resumo" usa o Cérebro que já existe — Automático (Groq → Gemini → Ollama, com o mesmo failover do chat) — para resumir em no máximo 6 linhas, sem inventar nada: o prompt só leva os dados lidos do dia. Gera em thread, sem travar a tela. **Sem Cérebro disponível, fica a lista simples** — nunca inventa compromissos, e-mails ou tarefas. "Copiar resumo" copia o texto que está na tela (o gerado, se houver, senão a lista).
- **Sem voz:** o resumo é só texto. Nada de microfone, nada de falar — como o Carlos pediu.
- **Atalho no Início:** botão "Resumo da Manhã" na linha de comandos rápidos do Início, que abre a tela direto (não é comando de chat).
- **Novos índices do stack (18 telas — era 17 na v5.8):** 0 Pílula, 1 Início, 2 Memória, 3 Meu PC, 4 Organizar, 5 Hábitos, 6 Timers, 7 Música, 8 Modo imersivo, 9 Entalho, 10 Conversa, 11 Celular, 12 Proteção com rosto, 13 Notificações, 14 Gerenciador, 15 Limpeza, 16 Configurações, **17 Resumo da Manhã**. O Resumo foi para o FIM do stack de propósito: nenhum índice antigo muda. Só a ordem do MENU muda — Resumo da Manhã aparece logo depois de Início, antes de Conversa — e o destaque verde segue o item clicado, como nas outras telas.
- **Arquivos alterados:** `entalho.py` (import guardado de `resumo_manha`, tela no stack índice 17, item no menu, nome no mapa de `trocar_tela()`, botão no Início). **Arquivos novos:** `resumo_manha.py` (tela + coleta de dados + geração com o Cérebro) e `calendario.py` (leitura da Agenda, só leitura). Nenhum outro arquivo mudou. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`, PyQt5 5.15):** `py_compile` em todos os `.py` OK; smoke test abriu as 18 telas do painel pelo nome (índice e destaque verde conferidos), menu sem itens duplicados por lateral e Resumo da Manhã logo depois de Início, 0 QScrollArea na aplicação inteira, tela Resumo da Manhã com sizeHint de 416 px (cabe nos ~520 px úteis do painel, sem rolar) e botões de 28 px; sem `credentials.json` a tela abre a lista simples e avisa que falta o arquivo (status Gmail e Agenda = `sem_credenciais`), sem quebrar; com dados simulados (1 evento, 1 e-mail importante, 1 tarefa + 1 lembrete, hábitos 3/8 e clima 28°C) a lista mostra tudo certo; "Gerar resumo" sem Cérebro (sem Ollama/Gemini/Groq) não trava e mantém a lista simples; com Cérebro simulado, o resumo fica em no máximo 6 linhas; "Copiar resumo" copia o texto da tela. 35 checks, 0 falhas.

## Como conectar Gmail e Agenda (só você pode fazer, no seu PC)
O Ultron nunca pede a sua senha do Google e nunca guarda senha. Tudo é autorização do Google, no navegador.

**1. Instalar a biblioteca do Google (uma vez só):**
```
pip install google-api-python-client google-auth-oauthlib
```

**2. Criar o projeto no Google Cloud (uma vez só, serve para Gmail e Agenda):**
1. Abra console.cloud.google.com e crie um projeto (ex: Ultron).
2. Em APIs e Serviços > Biblioteca, ative a API do Gmail **e** a API do Google Calendar.
3. Em APIs e Serviços > Credenciais, crie um ID do cliente OAuth (tipo: app para computador) e baixe o arquivo JSON.
4. Renomeie o arquivo para `credentials.json` e coloque na pasta do Ultron (`~/jarvis`), junto com o `entalho.py`.

**3. Autorizar o Gmail (na tela Organizar):**
1. Abra o Ultron e vá em Organizar.
2. Toque em "Ler Gmail" e depois em "Conectar Gmail": o navegador abre para você autorizar com a sua conta Google. Pronto — cria o `token.json`.

**4. Autorizar a Agenda (na tela Resumo da Manhã):**
1. Abra o Ultron e vá em Resumo da Manhã (menu, logo depois de Início).
2. Toque em "Conectar Agenda": o navegador abre para você autorizar **só a leitura** da agenda. Pronto — cria o `token_calendario.json` (arquivo separado do `token.json` do Gmail, de propósito).
3. Toque em "Atualizar" e depois em "Gerar resumo".

Se apagar o `token_calendario.json`, o Ultron só pede a autorização de novo — o Gmail continua funcionando. Nunca compartilhe o `credentials.json`, o `token.json` nem o `token_calendario.json` com ninguém.

## Como instalar
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis`.
3. Roda: `python3 entalho.py`
4. Os arquivos `.json` (tarefas, lembretes, notas etc.) são criados sozinhos na primeira vez que você usar cada tela. Não precisa copiar nenhum `.json` daqui. Os arquivos `groq_config.json` e `gemini_config.json` só aparecem depois que você salvar uma chave.

## O que ficou pendente
- **Conectar a conta Google (Gmail + Agenda):** só o Carlos pode fazer, no PC dele — precisa do `credentials.json` e de autorizar no navegador (passo a passo acima). Sem isso, o Resumo da Manhã mostra a lista simples com tarefas, lembretes, hábitos e clima, e avisa que Gmail/Agenda não estão conectados — não quebra nada.
- **Voz falada do resumo:** não foi feita — o Carlos não quer voz agora. Se um dia quiser, o caminho é uma chave paga de voz (o OpenJarvis usa Cartesia/OpenAI para falar), não é grátis.

# Ultron v5.8 — Configurações de volta para dentro do painel + botão Reiniciar

## O que mudou na v5.8
- **Botão Reiniciar de volta (o motivo da v5.8, a pedido do Carlos — ele testou a v5.7 e não achava mais o botão):** tem "Reiniciar Ultron" em dois lugares — na aba Painel da tela de Configurações (`config_painel.py`, na seção Atalhos, com o texto "Fecha e abre o Ultron de novo.") e na tela Entalho (`entalho.py`, logo abaixo de "Salvar entalho"). Os dois perguntam antes com QMessageBox ("Fechar e abrir o Ultron de novo?") e só reiniciam se confirmar; cancelar não faz nada. Os dois chamam o `reiniciar_ultron()` que já existia no entalho (`os.execl`) — nada de novo foi inventado, só o botão que faltava.
- **Configurações de volta para dentro do painel (reversão a pedido do Carlos — "por enquanto, não como janela separada"):** Configurações volta a ser uma tela do stack do entalho, como era na v5.3/v5.4, e deixa de ser a janela separada de 800x720 da v5.5-v5.7. O item "Configurações" no rodapé do menu lateral volta a trocar para a tela de Configurações no stack (índice 16), e essa tela contém as mesmas 5 abas (Painel | Aparência | Cérebro | Habilidades | Personalizar) que viviam na janela — as classes das abas (`TelaPainel`, `TelaAparencia`, `TelaCerebroTab`, `TelaHabilidades`, `TelaPersonalizarTab`) foram reaproveitadas sem mudar a lógica delas, só mudaram de casa. O módulo novo é `config_tela.py` (classe `TelaConfiguracoes`), espelhado no `config_window.py`: mesmos botões de aba de 28 px, mesmo estilo de aba ativa, mesmo carregamento defensivo (se uma aba falhar, vira um aviso "em construção" e a tela abre do mesmo jeito).
- **A janela separada NÃO foi apagada:** `config_window.py` continua no pacote, idêntico ao da v5.7, só sem ser importado nem instanciado por ninguém — o `entalho.py` não importa mais ele, o atributo `janela_config` sumiu e o método `abrir_configuracoes()` foi substituído por `mostrar_configuracao(aba)`, que vai para a tela 16 e abre a aba pedida. Se o Carlos quiser a janela de volta depois, basta voltar a abrir por ela (o LEIA-ME da v5.7 e o `config_window.py` documentam como ela era).
- **Habilidades ganhou sub-abas internas (porque não cabia no painel):** a tela de Configurações dentro do painel tem ~605 px de largura útil e ~486 px de altura útil (840x540 menos o menu lateral de ~185 px), e a aba Habilidades somava ~620 px (Dispositivos + 21 cartões). Em vez de rolagem, ela agora tem 3 sub-abas internas em `habilidades.py`: Dispositivos | Habilidades 1 (11 cartões) | Habilidades 2 (10 cartões) — cada uma com ~330 px. As outras 4 abas já cabiam: Painel 435, Aparência 377, Cérebro 434 (nos 3 modos: Automático, Eu escolho e No meu PC), Personalizar 378.
- **Novos índices do stack (17 telas — era 16 na v5.7):** 0 Pílula, 1 Início, 2 Memória, 3 Meu PC, 4 Organizar, 5 Hábitos, 6 Timers, 7 Música, 8 Modo imersivo, 9 Entalho, 10 Conversa, 11 Celular, 12 Proteção com rosto, 13 Notificações, 14 Gerenciador, 15 Limpeza, 16 Configurações. Menu lateral, na ordem: Início, Conversa, Memória, Organizar, Hábitos, Timers, Música, Meu PC, Gerenciador, Limpeza, Entalho, Modo imersivo, e "Em breve" (Celular, Proteção com rosto, Notificações), com "Configurações" no rodapé — sem Habilidades/Cérebro/Personalizar/Aparência/Rotinas em nenhum lugar do menu. Correção junto: o item "Conversa" do menu apontava para o índice errado (11, que é o Celular) — o nome mandava e caía certo, mas agora aponta para o 10 certo.
- **Compatibilidade em `trocar_tela()`:** chamar com "Habilidades", "Cérebro", "Personalizar" ou "Aparência" vai para a tela de Configurações e abre a aba certa (em vez de abrir a janela, como na v5.7); "Configurações" virou nome válido (índice 16); o mapa antigo 19/20/21 (telas "em breve") continua apontando para 11/12/13. Saiu o remapeamento de índice sem nome da v5.6 (15→Gerenciador, 16→Limpeza): sem nome, o número agora vale o que vale hoje (15 = Limpeza, 16 = Configurações) — dentro do projeto não há chamadas sem nome nesses índices. "Rotinas" continua desativada e avisando na Conversa, como na v5.7.
- **Detalhe de integração (Aparência tem botões em dois lugares):** a aba Aparência espelha os botões de fonte/cor/visual na janela principal, e a tela Entalho tem os botões dela de cor/visual também. Para um não deixar o outro desatualizado, os métodos `_atualizar_botoes_fonte`, `_atualizar_botoes_cor_entalho` e `_atualizar_botoes_visual` do entalho agora atualizam os dois conjuntos (via `_atualizar_aba_aparencia()`).
- **Arquivos alterados:** `entalho.py` (tela Configurações no stack, `mostrar_configuracao()`, botão Reiniciar na tela Entalho + `_confirmar_reiniciar()`, `trocar_tela()`, índices, `atualizar_dashboard()` agora lê a aba Painel da tela embutida, correção do índice da Conversa no menu), `config_painel.py` (botão Reiniciar Ultron na aba Painel + `_confirmar_reiniciar()`), `habilidades.py` (3 sub-abas internas), `config_cerebro.py` e `personalizar.py` (só comentários/docstrings: "janela" → "tela"). **Arquivo novo:** `config_tela.py` (tela de Configurações dentro do painel). `config_window.py` sem nenhuma alteração. `rotinas.py` sem nenhuma alteração. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`):** `py_compile` em todos os `.py` OK; smoke test abriu as 17 telas do painel com os índices novos (cada uma pelo nome, conferindo o índice e o destaque verde do menu), abriu a tela de Configurações nas 5 abas (alturas mínimas: Painel 435, Aparência 377, Cérebro 434 nos 3 modos, Habilidades 376, Personalizar 378 — todas ≤ 486 px úteis, sem rolar), navegou as 3 sub-abas de Habilidades (21 cartões clicáveis), conferiu menu lateral sem Habilidades/Cérebro/Personalizar/Aparência/Rotinas, chamadas legadas ("Habilidades"/"Cérebro") caindo na tela de Configurações na aba certa, `trocar_tela("Rotinas")` avisando na Conversa, `config_window` nunca importado, e 0 QScrollArea na aplicação inteira. O botão Reiniciar foi testado nos dois lugares com o `reiniciar_ultron()` substituído por um registro (o reinício de verdade NÃO foi executado no teste): clicou, confirmou com Sim e chamou; com Não, não chamou.

# Ultron v5.7 — Fim dos menus duplicados + Rotinas desativada

## O que mudou na v5.7
- **Fim da duplicação (o motivo da v5.7):** Habilidades, Cérebro e Personalizar apareciam no menu lateral do painel E dentro da janela de Configurações. Agora só existem dentro da janela — o menu lateral não tem mais nenhum deles, e o Início (que usa o mesmo menu) também não. No rodapé do menu fica só o botão "Configurações", que abre a janela.
- **Personalizar virou a 5ª aba da janela de Configurações (`personalizar.py`, classe nova `TelaPersonalizarTab`):** nome, cores do Corpo/Visor/Olhos, formato dos olhos, expressões, gorro, tratamento Formal/Informal e botão Salvar — a mesma lógica da tela antiga, mas com layout compacto em 2 colunas (prévia + nome + gorro + tratamento + Salvar à esquerda; cores + formato + expressões à direita) para caber nos 800x720 da janela e parecer parte dela. A tela Personalizar do painel saiu do stack; a classe `TelaPersonalizar` antiga fica só como base da aba. Aparência (fonte/tamanho/cor do entalho) continua sendo outra aba, separada — são coisas diferentes, não foram misturadas.
- **Aparência também só nas Configurações:** confirmado — não há item "Aparência" no menu lateral nem tela Aparência no painel (só a aba da janela). O mesmo vale para Habilidades e Cérebro: nem item no menu, nem tela no painel.
- **Janela de Configurações uniformizada:** 5 abas (Painel | Aparência | Cérebro | Habilidades | Personalizar), mesmos botões pequenos de 28 px, mesmo tema escuro #121316, mesmo estilo de aba selecionada, mesmas margens (16,12) nas abas Painel, Aparência, Habilidades e Personalizar (a aba Cérebro mantém a margem interna da própria TelaCerebro), sem barra de rolagem em nenhuma aba.
- **Novos índices do stack (16 telas — era 18 na v5.6):** 0 Pílula, 1 Início, 2 Memória, 3 Meu PC, 4 Organizar, 5 Hábitos, 6 Timers, 7 Música, 8 Modo imersivo, 9 Entalho, 10 Conversa, 11 Celular, 12 Proteção com rosto, 13 Notificações, 14 Gerenciador, 15 Limpeza. Menu lateral, na ordem: Início, Conversa, Memória, Organizar, Hábitos, Timers, Música, Meu PC, Gerenciador, Limpeza, Entalho, Modo imersivo, e "Em breve" (Celular, Proteção com rosto, Notificações), com "Configurações" no rodapé.
- **Rotinas desativada temporariamente (adendo do Carlos):** Rotinas saiu do menu lateral e do stack — não abre mais por nenhum lugar do painel. O código NÃO foi apagado: `rotinas.py` continua no pacote, idêntico ao da v5.6, e os dados continuam em `rotinas.json` (criado na primeira vez que marcar um passo, como antes). Para voltar, basta recriar a tela e o item de menu (o import já continua em `entalho.py`, com comentário marcando o lugar). Quem chamar `trocar_tela()` com "Rotinas" (código antigo ou atalho) recebe um aviso na Conversa — "Rotinas está desativada por enquanto. Volta depois." — em vez de cair numa tela errada. O cartão "Rotinas" na aba Painel da janela de Configurações continua mostrando os passos feitos hoje a partir dos dados guardados (só leitura, não abre tela nenhuma); se quiser esconder esse cartão também, é só pedir.
- **Compatibilidade em `trocar_tela()`:** o nome manda sobre o índice (um módulo antigo que passe o número velho com o nome certo ainda cai na tela certa); chamar com "Habilidades", "Cérebro", "Personalizar" ou "Aparência" abre a janela de Configurações na aba certa; o mapa antigo 19/20/21 (telas "em breve") agora aponta para 11/12/13; índice sem nome da v5.6 (15 Gerenciador / 16 Limpeza) é remapeado para 14/15. Exceção conhecida: chamada só com índice, sem nome, usando número da v5.6 (ex.: 8, que era Rotinas) cai na tela que hoje ocupa aquele índice (8 = Modo imersivo) — dentro do projeto não há chamadas assim (todas passam o nome).
- **Arquivos alterados:** `entalho.py` (menu, stack, índices, `trocar_tela()`, guarda de Rotinas), `config_window.py` (5ª aba Personalizar), `personalizar.py` (layout compacto + `TelaPersonalizarTab`), `config_painel.py` (Conversa 12→10, margens 16,12), `habilidades.py` (margens 16,12), `meupc.py` (Gerenciador 16→14). `rotinas.py` sem nenhuma alteração. Nada de QScrollArea, QComboBox, float no QPainter, HTML `<font>` em botão, voz ou documento guardado.
- **Testes (offscreen, `QT_QPA_PLATFORM=offscreen`):** `py_compile` em todos os `.py` OK; smoke test abriu as 16 telas do painel com os índices novos, abriu a janela de Configurações nas 5 abas, conferiu menu lateral sem Habilidades/Cérebro/Personalizar/Aparência/Rotinas, Início sem esses itens, chamadas legadas abrindo a janela na aba certa sem trocar de tela, `trocar_tela("Rotinas")` avisando na Conversa, salvar na aba Personalizar funcionando, e 0 QScrollArea na aplicação inteira. Alturas (sizeHint) das abas: Painel 396, Aparência 365, Cérebro 521, Habilidades 620, Personalizar 370 — todas cabem nos ~644 px úteis da janela de 800x720.

# Ultron v5.6 — Gerenciador de processos + Limpeza (cleanup)

## O que mudou na v5.6
- **Gerenciador (tela nova no menu, `gerenciador.py`):** igual ao Gerenciador de Tarefas do Windows — lista os processos rodando (nome, PID, % CPU, memória, usuário), com busca por nome/PID, ordenado por memória, paginação de 8 por vez (sem barra de rolagem) e botão "Finalizar" por processo + "Finalizar selecionados" (com confirmação antes). Ollama, Chrome/Chromium, Firefox e Brave aparecem com o selo "em 2º plano". Funciona com psutil se instalado (`pip install psutil`); sem ele, lê o /proc. Segurança: nunca finaliza o próprio Ultron, o PID 1, o systemd nem processos do sistema — esses aparecem como "protegido" com o botão desativado. Finalizar o ollama funciona de verdade.
- **Limpeza (tela nova no menu, `limpeza.py`):** botão "Verificar" faz uma varredura e mostra o que está pesando: arquivos temporários (/tmp), cache (~/.cache), lixeira, cache de pacotes apt, logs grandes (> 50 MB) e os 3 processos que mais consomem memória, com tamanho e impacto de cada um. Cada item tem botão "Limpar" individual e há o "Limpar tudo seguro" (com confirmação). A limpeza de verdade só acontece em /tmp (arquivos com mais de 1 dia), ~/.cache, lixeira e cache do apt (pede sudo); logs só são informados, nunca apagados; nada da pasta do Ultron nem da sua home é tocado.
- **Serviços em execução (na tela Limpeza):** lista os serviços rodando; só bluetooth, cups, avahi-daemon e ModemManager podem ser desligados pelo botão — serviços essenciais (systemd, dbus, NetworkManager, tela de login etc.) nunca aparecem como desligáveis.
- **Meu PC ganhou um cartão do Gerenciador:** mostra quantos processos estão rodando e qual consome mais memória, com botão "Abrir Gerenciador".
- Topo do Gerenciador: resumo de desempenho — CPU %, RAM usada/total, disco livre e nº de processos.
- Correção de integração: o mapa de compatibilidade antigo remapeava o índice 16 para o Entalho; na v5.6 o 16 é o Gerenciador e o 17 é a Limpeza, e o mapa foi corrigido.

# Ultron v5.5 — LEIA-ME

# Ultron v5.4 — correção do menu no Linux Mint

# Ultron v5.3 — LEIA-ME

Ideia: pegar as funções úteis de um assistente de topo de tela e fazer
uma versão própria, grátis e local, sem copiar marca, nome, texto ou
preço de ninguém. Tudo roda no seu PC, com o Ollama — e agora também
com Groq e Gemini grátis, se você quiser.

## O que mudou na v5.3 (base: análise frame a frame do reel "Dia 15 da Sexta-Feira", 55 s)
- **Tela Habilidades/Funções (`habilidades.py`, nova no menu):** grade com as 21 habilidades reais que o Ultron já faz (horas, data, Natal, cara ou coroa, piada, senha, porcentagem, clima, dólar, timer, lembrete, mostrar lembretes, tocar música, verificar PC, desfazer organização, abrir app, abrir YouTube, desligar, organizar, multi-pedido). Cada cartão tem o exemplo clicável, que já executa no chat, e o selo "● Ativa".
- **Dashboard de Configurações:** saudação por horário ("Bom dia/Boa tarde/Boa noite, Carlos!"), botões "Conversar" e "Falar com Ultron" (só foca o chat — voz continua adiada, sem microfone), 8 cartões de status com valores reais (Cérebro, Entalho, Visual, Tarefas, Rotinas, Lembretes, Meu PC, Celular) e chips "Experimente dizer" clicáveis ("Toca Spotify", "Timer de 10 minutos para a pizza", "Me lembra de ligar pro cliente às 15h", "Mostra meus lembretes", "Como está meu PC?", "Abre o YouTube"). A Aparência continua na aba "Aparência". Atalho PageDown listado: com o Ultron aberto, PageDown vai para a Conversa e foca o campo de chat.
- **Pílula com estados:** recolhida mostra o relógio ("22:19", atualizado a cada 30 s); quando há música tocando (playerctl), mostra "🎵 <música>"; senão, mostra a hora.
- **Conversa separada do Início:** Início fica com saudação, cartões e comandos rápidos; Conversa é tela própria, com cabeçalho "Ultron / online", botão "Limpar" e a hora (HH:MM) em cada mensagem. São 22 telas no total agora.
- **Música com capa e volume (`musica.py`):** capa da música (arte do playerctl quando houver, senão quadrado com a inicial), nome + artista, slider de volume 0–100 e botões +/− (playerctl). "toca Coldplay" abre a busca do Spotify com o nome, em vez de só dar play genérico.
- **Cérebro — seletor de modelo Groq + "Atualizar":** botões pequenos com openai/gpt-oss-120b e llama-3.3-70b-versatile (o escolhido fica verde), selo "Rápido - tem grátis" no card da Groq, e botão "Atualizar" que tenta listar os modelos pela API da Groq; se falhar, mantém a lista local. Texto no topo: "Os comandos simples (música, volume, timers, abrir apps) funcionam mesmo sem ela."
- **Saudação por horário + tratamento:** "Bom dia/Boa tarde/Boa noite, Carlos!" conforme a hora. Em Personalizar, escolha Formal ("senhor" — o Ultron responde "Feito, senhor.") ou Informal.
- **Contadores e ícones coloridos no menu:** Tarefas mostra o nº de pendentes, Hábitos "x/3", Lembretes o nº, e cada item tem um símbolo colorido (rosa Memória, roxo Cérebro, verde Início...).
- **Telas "em breve" (`em_breve.py`):** Celular, Proteção com rosto e Notificações aparecem no menu e explicam por que ainda não estão prontos (precisam de serviço externo/conta), sem quebrar nada.
- **Comandos novos no chat:** "abre o YouTube", "mostra meus lembretes" e lembrete com hora absoluta ("me lembra de ligar pro cliente às 15h" — se a hora já passou, vira para amanhã).

## O que mudou na v5.2
- **ZERO rolagem, em nenhuma tela:** o Carlos pediu para tirar a
  barra de rolagem de tudo. Não há mais QScrollArea em nenhum
  arquivo. Tudo cabe no painel de 840x540. Os botões ficaram
  pequenos e compactos (28 px de altura, fonte 12 px), em grade
  de 3 colunas lado a lado (ex: as fontes Segoe UI | Ubuntu |
  Roboto na mesma linha), com espaçamentos menores.
- **Configurações dividida em duas telas:** Aparência ficou na
  tela Configurações e o Entalho virou tela própria (item
  "Entalho" no menu). São 17 telas no total agora.
- **Listas sem rolagem e sem perder nada:** Tarefas, Lembretes,
  Copiados e Notas mostram os 6 primeiros itens e um botão
  "Mostrar mais (N restantes)" para ver o resto; quando acaba,
  volta ao início. Timers quase nunca passa de 6 linhas.
- **Chat sem perder mensagens:** antes, sem rolagem, as mensagens
  antigas eram apagadas. Agora o histórico completo fica guardado
  e a tela mostra 6 balões por página, com os botões "↑ Antigas"
  e "↓ Recentes" embaixo do chat para voltar e ver tudo.
- **Grafo-galáxia na Memória (`memoria_grafo.py`):** fundo escuro
  com estrelinhas, nós como estrelas com brilho, ligados como
  constelações, e os nós se movem SOZINHOS — orbitam devagar ao
  redor do núcleo e flutuam. Arrastar um nó solta ele e ele volta
  a orbitar dali; a roda do mouse dá zoom (0,5x a 2x). Cores por
  categoria, hover com detalhe e clique para selecionar, como
  antes. O mini-grafo do Cérebro é a mesma galáxia, menor e
  também animada.
- **Cérebro que aprende (`cerebro_aprendizado.py` novo):** a cada
  resposta, o Ultron guarda só números num arquivo local
  `cerebro_stats.json` — qual IA respondeu, se deu certo e quantos
  segundos levou. Nada de texto da conversa, documento ou chave
  vai para esse arquivo, e ele nunca é enviado para nenhuma IA.
  O modo Automático passa a escolher a IA pela pontuação
  aprendida (a mais rápida e confiável primeiro), e não mais numa
  ordem fixa. Na tela Cérebro aparece: "Aprendendo com o uso:
  Groq foi a mais rápida nas últimas X respostas (média Ys, Z%
  de acerto)". Sem histórico, aparece "Ainda aprendendo — use o
  chat algumas vezes". O botão Testar da aba Cérebro também
  alimenta o aprendizado.
- **Cérebro dividido em 2 páginas:** "Cérebro" (modos e chaves) e
  "Grafo e teste" (mini-grafo galáxia + Testar esta IA), com abas
  pequenas no topo, para caber sem rolar.

## O que mudou na v5.1
- **Configurações consertada (o bug do print):** a tela
  "Configurações & Aparência" tinha mais conteúdo que o painel de
  540 px — o campo "Tamanho da Fonte (px)" invadia a linha de baixo
  e os botões "Salvar Aparência e Fontes", "Salvar configurações do
  entalho", "Reiniciar Ultron" e "Sair / Fechar Assistente" ficavam
  cortados, com o texto sobreposto. Agora a área direita rola
  dentro de um QScrollArea vertical (nada fica cortado), os quatro
  botões têm altura mínima de 36 px, o spin do tamanho da fonte
  ficou na mesma linha do rótulo com largura fixa de 80 px, e os
  spins de "Tempo para abrir/fechar (ms)" e "Posição" ganharam
  estilo escuro próprio (antes ficavam brancos sem valor visível),
  valores iniciais 120 / 450 / 0 e largura fixa de 80 px.
- **Grafo estilo Obsidian na tela Memória (`memoria_grafo.py`):**
  as lembranças viram bolinhas com o rótulo ao lado (nunca caixa),
  ligadas por linhas finas cinza ao núcleo "Núcleo Ultron", com cor
  por categoria (verde = núcleo, rosa = Pessoas, roxo = Lugares,
  amarelo = Outras coisas, azul = resto, ciano = notas do vault).
  Zoom com a roda do mouse, nós arrastáveis com o mouse, tooltip
  com o detalhe ao passar o mouse, clique num nó mostra o detalhe
  embaixo e busca que apaga os nós fora do filtro. Para guardar uma
  lembrança nova, escreve no campo embaixo e aperta Enter.
- **Grafo no Cérebro (`cerebro.py`):** uma versão pequena do mesmo
  grafo aparece no fim da aba Cérebro, com o aviso de que o chat usa
  as lembranças do grafo como contexto.
- **Contexto do grafo no chat:** quando você pergunta alguma coisa,
  o Ultron procura as lembranças relacionadas no grafo e manda elas
  junto com a pergunta para a IA responder, com o rótulo
  "[LEMBRANÇAS DO GRAFO]". Vale para Ollama, Gemini e Groq (modo
  automático). Se nada se relacionar com a pergunta, o chat segue
  normal, sem contexto extra.
- **Vault do Obsidian (opcional):** na tela Configurações tem o
  campo "Vault do Obsidian (opcional)" — cola o caminho da pasta
  com as notas .md do Obsidian (ex:
  `/home/duda/Documentos/Obsidian/MeuVault`) e aperta "Salvar".
  O caminho fica em `memoria_ultron.json`, na chave
  `vault_obsidian`. As notas do vault entram no grafo da tela
  Memória como bolinhas ciano, e cada link `[[Nome da Nota]]`
  dentro de uma nota vira uma ligação no grafo (só quando a nota
  de destino existe no vault). Se o campo ficar vazio ou a pasta
  não existir, o grafo funciona só com as lembranças normais, sem
  erro. Depois de salvar, o grafo da tela Memória recarrega
  sozinho. Formato dos links: `[[Nome]]` ou `[[Nome|texto]]` —
  o texto depois de `|` e de `#seção` é ignorado.

## O que é novo na v5
- **Personalizar (nova tela no menu):** muda o nome do assistente
  (vira o "Ei, ..."), cor do corpo, cor do visor, cor dos olhos,
  formato dos olhos (Redondos, Ovais, Pixel, Grandões, Tracinho),
  as 13 expressões (Repouso, Ouvindo, Pensando, Falando, Feliz,
  Rindo, Carinho, Descolado, Surpreso, Bravo, Chorando, Dormindo,
  Conseguindo!), gorro liga/desliga e prévia ao vivo. Salva em
  `memoria_ultron.json` (chave `aparencia`) e aplica na hora em
  todos os avatares. O avatar (`ultron.py`) aceita as mesmas cores,
  formatos e expressões.
- **Cérebro v5 (`cerebro.py` + `groq.py` novo):** 3 modos em cards —
  "Automático grátis (Recomendado)": tenta Groq, se bater no limite
  cai para Gemini, depois Ollama; "Eu escolho a IA": cards Claude,
  ChatGPT, Gemini e Groq (Claude/ChatGPT só mostram "em breve —
  precisa da sua chave", sem API inventada); "No meu PC": Ollama
  local. Seção "Conectar as IAs grátis" com status e botões
  Trocar/Remover por IA. Seção "Testar esta IA": escreve "Oi! Me
  conta uma curiosidade rápida.", aperta Testar e vê a resposta E
  o tempo em segundos.
- **Meu PC real (`meupc.py` novo):** CPU e memória REAIS (psutil se
  instalado, senão /proc/stat e /proc/meminfo — nunca valores
  fixos), disco livre real, tempo ligado real, botões "Verificar
  meu PC" (relatório real) e "Otimizar PC (completo)" (sync +
  limpar temporários, sem root), grade de atalhos: Área de trabalho,
  Captura, Arquivos, Calculadora, Organizar, Tarefas, Gravar tela,
  Bloquear.
- **Modo imersivo (`imersivo.py` novo, no menu):** tela cheia
  escura, avatar grande no meio, relógio + data, clima de Itaguaí,
  tarefas do dia, música atual e botão sair (ou Esc).
- **Entalho configurável (tela Configurações):** modo de abrir
  (Passando o mouse / Clicando), tempo para abrir (120 ms padrão)
  e para fechar (450 ms padrão), posição (0 px = centro), cor do
  entalho Preto/Branco, Visual Clássico/Aurora (Aurora = borda
  verde que pulsa). Tudo aplicado de verdade nos timers e na moldura.
- **Início com cartões:** "Olá, Carlos!", subtítulo "Escreva, fale
  ou diga Ei, Ultron", cartões com nº de lembretes, nº de tarefas
  pendentes e avisos, e 3 comandos rápidos clicáveis (horas, tocar
  Spotify, clima de Itaguaí).
- **Organizar com desfazer:** organizar a área de trabalho guarda
  o que foi movido em `organizacao_undo.json`; o botão "Desfazer
  organização" na tela Meu PC e o comando "desfaz a organização"
  no chat trazem tudo de volta.
- **Multi-pedido no chat:** "toca spotify e verifica meu pc"
  executa os dois comandos, um depois do outro. Só vale se as duas
  partes forem comandos conhecidos; senão, vai normal para a IA.

## Groq grátis na aba Cérebro
1. Abre console.groq.com no navegador e cria uma conta (grátis).
2. Cria uma API Key (é grátis, não precisa de cartão) e copia.
3. No Ultron, abre a aba Cérebro, cola a chave no campo da Groq e
   aperta "Salvar".
4. Escolhe o modelo: openai/gpt-oss-120b (o padrão, muito rápido)
   ou llama-3.3-70b-versatile.
5. Aperta "Testar": tem que aparecer a resposta e o tempo.
6. Deixa o modo "Automático grátis": com a chave da Groq ele usa
   a Groq; se ela bater no limite do dia, cai sozinho para o Gemini.

A chave fica guardada num arquivo separado (`groq_config.json`),
e não na memória do Ultron, para ela não vazar nos prompts.
Não compartilhe esse arquivo com ninguém.

## Gemini grátis na aba Cérebro
1. Abre aistudio.google.com no navegador.
2. Clica em "Get API key" / "Create API key". É grátis, não precisa de cartão.
3. Copia a chave.
4. No Ultron, abre a aba Cérebro, cola a chave no campo do Gemini e aperta "Salvar chave".
5. Aperta "Testar": tem que aparecer a resposta e o tempo.
6. Escolhe o modelo: gemini-2.5-flash (o padrão, equilibrado), gemini-2.5-flash-lite (mais leve e rápido) ou gemini-2.5-pro (mais forte, com limite grátis menor).
7. Conversa normal no chat — no modo automático, o Gemini entra quando a Groq chega no limite.
8. Para voltar ao Ollama, é só escolher o modo "No meu PC" na mesma aba Cérebro.

Atenção: os planos grátis não cobram nada, mas têm limite de uso — se aparecer "limite gratuito atingido", espera um pouco e tenta de novo. E o Google diz que o conteúdo do plano grátis pode ser usado para melhorar os produtos dele: não mande documento, senha ou coisa privada para o Gemini ou para a Groq. A chave fica guardada num arquivo separado (gemini_config.json), e não na memória do Ultron, para ela não vazar nos prompts.

## Como instalar
1. Faz backup da pasta `~/jarvis` antes.
2. Copia todos os arquivos `.py` desta pasta para `~/jarvis`.
3. Roda: `python3 entalho.py`
4. Os arquivos `.json` (tarefas, lembretes, notas etc.) são criados
   sozinhos na primeira vez que você usar cada tela. Não precisa copiar
   nenhum `.json` daqui. Os arquivos `groq_config.json` e
   `gemini_config.json` só aparecem depois que você salvar uma chave.

## O que já tinha (v3/v4)
- **Tarefas:** adicionar, concluir, apagar, prioridade Alta/Média/Baixa
  e prazo opcional. Concluir dá +10 XP.
- **Lembretes:** texto + data/hora (dd/mm hh:mm). Quando chega a hora,
  aparece um aviso na tela e no chat.
- **Timers:** timer com nome e minutos, e Pomodoro 25 de foco + 5 de
  pausa. Terminar dá +5 XP.
- **Hábitos:** água (meta 8 copos), leitura e exercício. Conta só o dia
  de hoje e zera no dia seguinte.
- **Música:** mostra a música atual e os botões de tocar/pausar/próxima
  usando o `playerctl` do Linux. Sem ele, abre o Spotify no navegador.
  Para instalar: `sudo apt install playerctl`.
- **Copiados:** guarda os últimos 30 textos copiados, com busca.
  Se o texto parece chave Pix (e-mail, telefone ou chave), mostra o
  botão "Copiar Pix".
- **Notas:** notas rápidas, adicionar e apagar.
- **Rotinas:** Manhã, Estudo e Noite, com passos para marcar como feito.
- **Gamificação:** o cabeçalho do menu agora mostra "Nv X • Y XP".
  Nível = XP // 100 + 1. Tarefa vale 10 XP, timer/Pomodoro vale 5 XP.
- **Avatar:** pisca sozinho, tem as expressões feliz, normal, pensando,
  ouvindo e dormindo. Depois de 60 segundos sem uso, ele dorme.
- **Comandos no chat (sem precisar da IA):** escreva no chat e o Ultron
  responde na hora, sem chamar o Ollama:
  - "timer de 10 minutos para a pizza"
  - "me lembra em 30 minutos de ligar pro cliente"
  - "gera senha de 20"
  - "cara ou coroa"
  - "quanto é 10% de 200"
  - "que horas são" / "que dia é hoje" / "quantos dias faltam pro Natal"
  - "abre a calculadora / arquivos / terminal / navegador"
  - "toca spotify" e "verifica meu pc"
  - "como está o tempo em Itaguaí" e "quanto está o dólar" (precisa de internet)
  - "desliga o pc em 30 minutos" e "organiza minha área de trabalho":
    ele sempre pergunta antes. Só faz se você responder "sim".
    Organizar move os arquivos soltos para pastas por tipo (Imagens,
    Documentos, Planilhas, Vídeos, Música, Compactados, Outros).
    "desfaz a organização" traz tudo de volta.

## Como testar cada coisa
- Clica em cada item do menu e vê se a tela abre e o verde fica no item
  (são 17 telas: pílula, Início, Configurações, Cérebro, Memória,
  Meu PC, Tarefas, Lembretes, Hábitos, Timers, Música, Copiados,
  Notas, Rotinas, Personalizar, Modo imersivo, Entalho).
- Personalizar: muda a cor dos olhos, o formato e a expressão e vê a
  prévia mudar na hora; salva, fecha e abre de novo — tem que continuar.
- Cérebro: deixa no automático sem chave nenhuma e conversa — tem que
  cair para o Ollama. Cola a chave da Groq, testa e vê o tempo.
- Meu PC: vê CPU/memória mudando de verdade (não podem ficar fixos
  em 48%/82%) e o disco livre igual ao do sistema.
- Modo imersivo: abre, vê relógio, clima, tarefas e música; aperta
  Esc ou "Sair" para voltar.
- Entalho: muda para "Clicando" e confirma que passar o mouse não
  abre mais; volta para "Passando o mouse".
- Configurações (v5.2): NÃO há mais rolagem em nenhuma tela.
  Confirma que não aparece nenhuma barra de rolagem, que os
  botões são pequenos (28 px) e que nada fica cortado. O Entalho
  agora é uma tela própria no menu, com os spins de tempo e
  posição mostrando 120, 450 e 0.
- Memória (v5.2): o grafo é uma galáxia — deixa aberto uns
  segundos e confirma que os nós se movem sozinhos, orbitando o
  núcleo. Roda do mouse dá zoom, arrastar move o nó (ele volta a
  orbitar), passar o mouse mostra o detalhe e clicar mostra o
  detalhe embaixo. A busca apaga os nós que não combinam.
- Cérebro que aprende (v5.2): conversa algumas vezes no chat e
  abre a aba Cérebro — tem que aparecer "Aprendendo com o uso..."
  com os números reais (quantas respostas, média de segundos e %
  de acerto). Sem histórico, aparece "Ainda aprendendo...".
- Chat sem perder nada (v5.2): manda mais de 6 mensagens e aperta
  "↑ Antigas" — as mensagens antigas têm que voltar na tela.
- Vault (v5.1): aponta uma pasta com 3 notas .md ligadas por
  `[[...]]` no campo da Configurações, salva e abre a Memória — as
  3 notas aparecem em ciano, ligadas. Apaga o campo, salva e elas
  somem, sem erro.
- Chat com grafo (v5.1): guarda uma lembrança ("minha namorada se
  chama Ana") e pergunta "quem é a minha namorada?" — a resposta
  usa a lembrança do grafo.
- Chat: "toca spotify e verifica meu pc" — tem que fazer os dois.
- Desligar/organizar: escreve o comando, responde "não" e confirma
  que nada aconteceu. Só depois testa com "sim" se quiser mesmo.

## O que NÃO foi feito nesta versão (de propósito)
- Voz "Ei, Ultron" offline com wake-word: precisaria de microfone
  sempre ligado e de instalar Vosk/Piper, que é pesado para agora.
- Controle pelo celular por QR code: precisaria de um servidor e um app.
- Notificações do WhatsApp: não há acesso oficial ao WhatsApp aqui.
- API do Spotify: precisa de conta de desenvolvedor e chave.
- Sincronizar com o Google Agenda: precisa de login e permissão do Google.
- Claude Code: precisa do Claude Code instalado e de conta; não foi
  ligado ao Ultron.

## Segurança
Nenhum arquivo novo guarda documento (CPF/RG). Se você escrever um
número de documento numa tarefa, nota ou lembrete, ele é recusado.
A chave Pix é permitida só na tela Copiados, porque é você mesmo que
copiou. O `memoria_ultron.json` antigo ainda pode ter um documento
salvo de antes: apague essa lembrança lá ou apague o arquivo.
As chaves da Groq e do Gemini ficam só nos arquivos
`groq_config.json` e `gemini_config.json`, ao lado dos arquivos .py.
Não compartilhe esses arquivos com ninguém e não mande documento,
senha ou coisa privada para a Groq ou o Gemini (planos grátis).

## Correção v5.4 (menu bugado no Linux Mint)
No Linux Mint, o QPushButton NÃO renderiza HTML `<font>` — ele mostra
o código literalmente na tela, que foi o bug do print do Carlos
(`<font color="#42c55e">●</font> Início` etc.).
O menu lateral agora usa um QWidget clicável por item: bolinha colorida
em QLabel + nome em QLabel. Nada de HTML em botão.
Anotado: o PC do Carlos é Linux Mint (Cinnamon) — testar sempre
nesse cenário, sem assumir que o Qt renderiza HTML em botão.

## Novidades da v5.5
- **Configurações numa janela separada, fora do entalho** (como no vídeo
  do Kobi): clique em Configurações, Cérebro ou Habilidades no menu e
  abre uma janela própria (800x720, tema escuro, botão X próprio). Ela
  fica aberta mesmo se o entalho recolher. Abas: Painel, Aparência,
  Cérebro e Habilidades.
- **Aparência e Cérebro dentro da janela de Configurações**: não são
  mais telas do painel. O Cérebro continua com Automático grátis
  (Groq+Gemini), Testar com tempo e o mini-grafo galáxia.
- **Habilidades dentro da janela**: grade de habilidades + cartões de
  Dispositivos (Som, Áudio/microfone e Webcam) com estado real
  (pactl / /dev/video0). A webcam pode pedir senha de administrador
  (modprobe uvcvideo) — se falhar, a tela avisa e não finge que deu certo.
- **Copiados removido**: saiu do menu e do painel (o arquivo
  copiados.py foi apagado).
- **Organizar**: uma tela só no lugar de Tarefas, Lembretes e Notas,
  com filtro por tipo, prioridade e data/hora. Na primeira abertura
  ela migra os dados antigos (tarefas.json, lembretes.json, notas)
  para organizar.json sem apagar os arquivos antigos.
- **Organizar lê o Gmail**: botão "Ler Gmail" lista os não lidos e
  sugere criar Tarefa/Lembrete/Nota com um clique. Precisa de
  credentials.json da API do Gmail na pasta do Ultron; sem ele, a
  tela mostra o passo a passo. Nunca pede a senha do Gmail.
  Sem a biblioteca: pip install google-api-python-client google-auth-oauthlib.
- **Organizar tem previsão do tempo**: cartão no topo (Itaguaí/RJ,
  dá para trocar a cidade), via Open-Meteo, sem chave. Sem internet,
  mostra "sem conexão".
- Zero barra de rolagem em qualquer tela ou janela, botões pequenos
  de 28 px, sem HTML <font> em botão (Linux Mint).
