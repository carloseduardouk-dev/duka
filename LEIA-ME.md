# Ultron v7.19.2

## O que muda
- **Correções da Prova Real (9,6/10)**: WhatsApp pra Yasmin prepara rascunho e pergunta "posso mandar?" com pronome certo; lista de ligados sem item de endereço oculto; relatório de aprendizado sem IP/interface nem regra velha; erro transitório de cérebro expira em 2h sem repetir.
- **Reconhecimento na sala e nas câmeras futuras** (ordem do Senhor 18/12 06:18): mapa por cômodo — **quarto** pelos olhos do PC, **sala** pela câmera da casa no assistente, e qualquer câmera futura que aparecer lá entra sozinha pelo cômodo no nome (entrada, cozinha, varanda, garagem, quintal, corredor, escritório, portão). Câmera sem cômodo conhecido fica listada e **não é vigiada** até o Senhor registrar: **"registra a câmera sem cômodo como entrada"**.
- **Mesmo reconhecimento do quarto**: YOLO leve diz **o que** é (pessoa/animal/objeto), rosto local diz **quem** só com **certeza alta repetida**; pessoa sem nome só após leituras sustentadas — foto vazia não se repete nos outros cômodos. Snapshot só da casa local, em memória, nunca grava foto.
- **Vigia leve por cômodo**: leitura a cada ~20 s fora do quarto, pausa no **"dorme"**, aviso **1x por episódio** ("Tem uma pessoa na sala, Senhor — sem certeza do nome" ou nome confirmado). Comandos: **"testa o reconhecimento na sala"**, **"o que tem na sala?"**, **"quem está na entrada?"**, **"quais câmeras você reconhece?"**.

## Teste no PC de verdade
1. Diz **"quais câmeras você reconhece?"**: quarto (olhos) + sala (câmera da casa) listados.
2. Fica na sala e diz **"testa o reconhecimento na sala"**: ele lê a câmera, confirma em leituras seguidas e conta pessoa/animal/objeto — nome só se o rosto confirmar.
3. Sai da sala, volta depois: um aviso só do episódio; sala vazia não gera aviso.
4. Câmera futura instalada no assistente com o cômodo no nome (ex.: "Câmera Entrada"): aparece na lista e entra na vigia sozinha.

---

# Antes (v7.19.1)

## O que muda
- **YOLO leve local — pessoas, animais e objetos** (ordem do Senhor 18/12 06:14, os três jeitos): **YOLOX-Nano** da Megvii (família YOLO, Apache-2.0, ~3,6 MB, 80 classes COCO em português) rodando **local pelo OpenCV** que ele já tem — sem nuvem, sem PyTorch. Modelo baixa 1x da fonte oficial com sha256 conferido e mora fora do zip. Olhos consultam a cada ~4 s (PC pesado degrada o YOLO antes dos olhos); **"o que tem no quarto?"** / **"tem animal aí?"** responde o que vê, **"instala o yolo"** baixa na hora. YOLO diz **o que** é, nunca **quem** é: nome continua só do rosto/corpo com certeza alta; pessoa YOLO só vira presença sem nome após 2 leituras seguidas.
- **Foto vazia corrigida — pessoa sustentada no quadro** (foto do Senhor 18/12 06:13: ele mandou foto do quarto vazio perguntando "É você, Senhor?" e o Senhor respondeu **"Tem ninguém na foto"**): leitura única/fugaz ou rajada no mesmo instante **não vira mais** "alguém entrou" nem foto-pergunta. Pessoa sem nome (entrada ou desconhecido) só avisa e fotografa **sustentada**: **3 leituras distintas em ≥4 s**, ainda presente na última; sumiu do quadro, o candidato zera em silêncio.
- **"Tem ninguém na foto" ele entende**: cancela a pergunta na hora, pede desculpa chamando de Senhor, **não registra** estranho, conhecido nem corpo negado (não havia pessoa), e cala esse falso episódio por **30 min** — ou até o quadro vazio confiante provar o vazio, aí a próxima entrada real avisa normal. Sem pergunta pendente, a frase não rouba conversa.

## Teste no PC de verdade
1. Quarto vazio: nenhum "alguém entrou" e nenhuma foto vazia no Telegram.
2. Entra e fica no quadro sem ele reconhecer: em poucos segundos chega **uma** foto com a pessoa no quadro perguntando "É você, Senhor?".
3. Se um dia a foto vier vazia, responde **"tem ninguém na foto"**: ele pede desculpa, cancela e não pergunta estranho/conhecido.
4. Diz **"o que tem no quarto?"**: ele lista pessoa/animal/objeto que o YOLO vê (primeira vez baixa o modelo sozinho, ~3,6 MB).

---

# Antes (v7.19.0)

## O que muda
- **Avisa a Muse quando atualiza** (ordem do Senhor 18/12 06:13): ao confirmar a abertura na versão nova, ele deixa aviso assinado na fila da porta — **versão e quantos erros** — que a Muse lê em `GET /avisos` (e vê `avisos_pendentes`/`ultimo_aviso` no `/saude`), confirmando com `POST /avisos/visto`. Erro novo também gera aviso. Fila local sanitizada, sem segredo/link/IP; porta é de entrada, então o aviso espera ela olhar, nada se perde.
- **Reconhecer o Senhor de costas — os três sinais juntos** (ordem dele 18/12 06:04): **corpo** (altura/proporção/ombros na câmera fixa), **jeito de andar** (ritmo, velocidade e balanço da caixa em leituras seguidas), **continuidade** (rosto confirmado vira a mesma pessoa ao virar de costas, mesmo episódio) e **celular dele presente na rede** como confirmação. Perfil aprende **só com rosto confirmado** — palpite do corpo nunca se auto-confirma.
- **Nome só com certeza alta**: continuidade fresca de rosto confirmado OU **corpo + andar fortes com celular junto** e perfil aprendido. Celular sozinho, corpo sozinho, andar sozinho, duas pessoas no quadro ou corpo diferente = **pessoa sem nome**, como sempre. Pergunta **"você me reconhece de costas?"** conta quanto já aprendeu.

- **Sem certeza se é o Senhor, ele pergunta com foto** (ordem dele 18/12 06:05): pessoa incerta sozinha no quadro (entrada sem nome ou desconhecido sustentado) gera **uma foto só pro Telegram pareado** com a legenda **"É você, Senhor? Responde 'sou eu' ou 'não sou eu'"** — 1x por episódio, sem repetir. **Sim/sou eu** ensina corpo/jeito de andar daquela foto e fecha o episódio como ele; **não/não sou eu** guarda o negado (assinatura numérica), não chama a pessoa pelo nome dele e não repete a pergunta pra corpo parecido por 6 h. Pendência vale 30 min; duas pessoas no quadro não geram pergunta ambígua; foto nunca vai pra outro chat.
- **Negou, ele pergunta quem é** (ordem dele 18/12 06:06): depois do **"não sou eu"**, ele pergunta **"É algum estranho ou quer que eu registre como conhecido, Senhor? Se for conhecido, me fala o nome."** Responder **"estranho"** fecha sem registrar nome e ele continua de olho; **"conhecido"** faz ele pedir o nome; nome direto (**"é a Maria"**, **"registra como João Pedro"**, **"é minha filha"**) registra a pessoa como conhecida, marca presença e guarda corpo/jeito (e amostra do rosto se houver rosto bom no quadro). Conhecido só ganha nome depois com corpo/andar fortes e repetidos — uma amostra só não nomeia ninguém. **"Deixa pra lá"** cancela; pendência expira em 30 min e palavra solta sem pendência não rouba conversa.
## Teste no PC de verdade
1. Depois de atualizar, a Muse lê `/avisos` e vê "Atualizei pra v7.19.0" com os erros; `/saude` mostra o aviso pendente até ela confirmar.
2. Fica de frente pra câmera andando um pouco (ele aprende), depois vira de costas sem sair do quadro: continua sabendo que é você.
2. Sai e volta de costas com o celular na rede: depois de aprendido, reconhece por corpo+andar+celular; sem certeza, confessa pessoa sem nome.
3. Diz "você me reconhece de costas?": ele conta as amostras aprendidas.
4. Entra sem ele reconhecer: chega foto no Telegram perguntando "É você, Senhor?"; responde "sou eu" (ensina) ou "não sou eu" — aí ele pergunta se é estranho ou conhecido pra registrar; responde "estranho", ou "conhecido" e o nome, ou direto "é a Maria".

---

# Antes (v7.18.8)

## O que muda
- **Falso "Yasmin saiu do quarto" corrigido** (18/12 06:02, filha nem estava): episódio **com nome** só nasce de **certeza alta repetida** (3 leituras distintas em ≥4 s, confiança presente e aprovada no limiar) ou identificação dita pelo Senhor. Nome sem confiança/parcial, leitura única, rosto fraco e estado antigo sem prova viram pessoa **sem nome** — nunca anunciam entrada nem saída com nome. **"Minha filha nem tá aqui"** cancela o episódio dela na hora. Entrada/saída confirmadas: 1 aviso por episódio, chamando de Senhor.
- **Correções da Prova Real refeita (nota 8,3/10: 45 passaram, 6 parciais, 3 falharam)** — boletim visto pelo Senhor antes de consertar:
  - **A1** "oi" agora responde natural ("Oi, MUSE — tô aqui, de olho na casa pro Senhor"), sem caixa alta robótica.
  - **B4** "pula" é tratado como mídia/conversa pela porta — não executa, não dispensa chave, não vira comando errado.
  - **B8** WhatsApp pra Yasmin (e família) prepara o rascunho com texto exato e pergunta "posso mandar assim que o telefone dela estiver cadastrado?" — pronome certo, nada enviado, número nunca inventado.
  - **C1** lista de ligados sem duplicar aparelho, estados em português (ligado/parado/tocando) e sem endereço interno vazando.
  - **D7/E4** Diário em linguagem humana (nada de `sem_zip` cru) e "o que aprendeu hoje" não repete o Diário — sem estudo registrado, confessa.
  - **F1/F2** contagem da rede bate com a lista ("… e mais N") e IP interno inteiro não aparece (só o final).
  - **F4** catálogo Kali virou resumo curto (nomes + próxima da fila); detalhe só pedindo "estuda o X".

## Teste no PC de verdade
1. Diz "oi", "pula" e "manda um whatsapp pra Yasmin falando oi": respostas naturais, rascunho preparado, nada enviado.
2. Sem a Yasmin no quarto, nenhum aviso com o nome dela; diz "minha filha nem tá aqui" e ele cancela sem discutir.
3. Pergunta "o que tá ligado em casa?", "o que você fez hoje?", "o que você aprendeu hoje?", "quais aparelhos tão na minha rede?" e "catálogo kali": listas limpas, contagens batendo, texto curto.

---

# Antes (v7.18.7)

## O que muda
- **Currículo de defesa — ferramentas do Kali sem instalar nada** (ordem do Senhor 18/12 05:44: aprender as ferramentas normais de invasão pra se proteger delas): catálogo de **22 ferramentas em 5 etapas** (Wi-Fi/rede, senhas/portas, painéis/roteador/câmeras, tráfego/golpe social, arquivos/celular/rádio), cada lição com **como miram, sinal de alerta, defesa que nasce disso e teste no laboratório dele**. Estudo é **leitura de documentação/código fonte oficial em texto puro**, licença conferida — **sem instalar Kali nem ferramenta no PC principal**; teste só em rede/aparelho do Senhor escolhido por ele, prova só na tela dele, fecha a brecha e retesta. Progresso guardado fora do zip. Comandos: **"currículo de defesa"**, **"lição de defesa do nmap"**, **"próxima lição"**, **"lição do nmap feita"**, **"progresso da defesa"**.
- **Teste de invasão seguro no roteador dele** (ordem do Senhor 18/12 05:43): "acessa meu roteador e abre no navegador pra eu ver" abre a página do **gateway da rede dele** visível no navegador, identifica **modelo/página e se pede senha** e relata curto. **Sem força bruta, sem lista de senhas, sem chutar senha de fábrica**; no máximo **uma tentativa** com credencial que o Senhor já guardou no cofre (só Basic Auth, valor nunca aparece). IP de terceiro/outro aparelho: recusa. Painel sem senha = alerta pra pôr senha de admin; default da etiqueta que entra = trocar.
- **Porta direta conversa de verdade** (Prova Real refeita pela porta 18/12 05:36: 0/54, tudo caía em "registrei a orientação"): frase curta da Muse agora passa pelo **roteador real** (o mesmo da Conversa/Telegram) — conversa, identidade, casa/PC/memória/defesa em leitura respondem com **conteúdo e estado real**, pergunta aberta cai na **escada de cérebros com selo**, tudo assinado **ULTRON:**. Travas intactas: **orientação longa só registra** (palavra dentro dela nunca vira ação/chave), **ação de verdade não executa pela porta** (recusa curta, quem manda é o Senhor direto), segredo isolado recusado e leitura da casa (ligados/painel) executa síncrona sem fingir.
- **Sem rodinha** (ordem do Senhor 18/12 05:40): ele resolve como a Muse — **entende, planeja, executa, verifica, corrige tentando outro caminho e guarda a lição** — mesmo que caia tentando (queda confessada, erro pra Muse direto). **Freio só em sistema e segredos** (ordem do Senhor 18/12 05:41: "o restante libera pra vermos até onde ele vai"): gastar, outra pessoa e irreversível **não freiam mais** — executam registrados no **Diário** (autonomia + Modo Vivo) e com **desfazer** quando o caminho oferece ("desfaz a última"); segredo nunca entra no Diário. Comandos: **"tira a rodinha"**, **"resolve sozinho: ..."**, **"se vira pra ..."**, **"quais são seus freios"**.

---

# Antes (v7.18.6)

## O que muda
- **Memória vórtice vira holograma fluido** (foto do Senhor 18/12 05:18: "vamos melhorar isso tbm usando holograma fluido"): o mesmo efeito do avatar do vídeo agora mora na aba **Memória** — **scanlines finas segmentadas** com onda de brilho viajante, **partículas em espiral** apertando pro núcleo Carlos e **anéis wireframe** com tracejado andando. Tudo **atrás** dos nós, ligações e rótulos: nome continua legível (fundo do rótulo reforçado) e **clicar, arrastar, zoom e editar nó/relação** funcionam igual.
- **60 fps só no vórtice visível**, fase contínua pelo relógio (sem salto) e órbita na mesma velocidade de sempre, só mais lisa. Leve: geometria pura com teto de custo; sob pressão o governador degrada qualidade/intervalo (médio/leve/mínimo, crítica pausa o efeito) — olhos e edição nunca pagam. Outros estilos (Galáxia/Rede/Cérebro) seguem como estavam.
- **Mapa do satélite GOES quase em tempo real, estilo Ventusky** (foto do Senhor 18/12 05:17): botão **GOES** no cartão do mapa do Início — nuvens sobre Itaguaí e o RJ, marcador laranja na cidade, **linha do tempo** pra arrastar e **play** nos quadros de 10 em 10 min (última ~1h20). Camadas: **GeoColor**, **Infravermelho**, **Massa de ar** e **Fogo**. Fonte legal e pública, sem chave e sem raspar o Ventusky: **NASA GIBS servindo o GOES-East (GOES-19) da NOAA**, com atraso de ~30-50 min — o cartão mostra hora e idade de cada quadro, nunca finge "ao vivo". Comandos: **"abre o ventusky"**, **"mostra o GOES"**, **"infravermelho do GOES"**. Escolha fica salva.
- **Ele mesmo se conserta, se cuida e aprende** (ordem do Senhor 18/12 05:15): **1x por dia sozinho** ele se confere todinho e **conserta o seguro sem pedir sim**, conferindo depois; problema sem conserto seguro vai **pra Muse direto** pela fila de erros, pro Senhor só o resumo. Limpeza só do regenerável dele, **backup do próprio código conferido** pelo manifesto, saúde do PC com nota — arquivo do Senhor, lixeira e sistema: **nunca**. Comandos: **"se cuida"**, **"se conserta"**, **"relatório do aprendizado"** (assunto, resumo, fonte e lacuna honesta do estudo).

## Teste no PC de verdade
1. Abre a aba **Memória** no **Vórtice**: scanlines deslizando, partículas girando pro centro, anéis andando — tudo fluido, sem travar.
2. Clica num nó, arrasta, dá zoom e edita nome/nota/relação: igual a antes, rótulos legíveis por cima do holograma.
3. No mapa do Início, clica **GOES** (ou diz **"abre o ventusky"**): nuvens sobre Itaguaí, play tocando a linha do tempo, arrasta pra voltar no tempo e troca a camada (GeoColor → Infravermelho → Massa de ar → Fogo). Confere a hora/idade do quadro embaixo.
4. Diz **"se cuida"**, **"se conserta"** e **"relatório do aprendizado"**: resumo sem apagar nada seu.

---

# Antes (v7.18.5)

## O que muda
- **Mapa do satélite GOES quase em tempo real, estilo Ventusky** (foto do Senhor 18/12 05:17): botão **GOES** no cartão do mapa do Início, linha do tempo com play, camadas GeoColor/Infravermelho/Massa de ar/Fogo, fonte NASA GIBS/GOES-East da NOAA com hora e idade honestas de cada quadro.
- **Ele mesmo se conserta, se cuida e aprende** (ordem do Senhor 18/12 05:15: "o que ele mesmo pode fazer, ensina pra ele mesmo fazer"): **1x por dia sozinho** (fora do silêncio) ele se confere todinho — compila os próprios arquivos, lê os estados — e **conserta o seguro sem pedir sim** (temporário dele velho, pasta dele que sumiu), conferindo depois. Achou problema sem conserto seguro: **não força nada, manda pra Muse direto** pela fila de erros e só conta o resumo.
- **Autocuidado sem apagar coisa do Senhor**: limpeza só do catálogo regenerável (cache velho e temporário dele, medido), **backup do próprio código feito e conferido** pelo manifesto (fica só o anterior, como sempre), saúde do PC medida com nota. Arquivo do Senhor, lixeira e sistema: **nunca**.
- **Relatório do aprendizado**: a sede diária continua; agora **"relatório do aprendizado"** / **"o que você aprendeu hoje"** conta curto o assunto, o que aprendeu, a fonte e o que ainda não sabe — honesto se ainda não estudou hoje.
- Comandos: **"se cuida"** roda o ciclo na hora, **"se conserta"** só o reparo, **"relatório do aprendizado"** o resumo do estudo. Negação não executa. Interruptor `autocuidado` no estado do Modo Vivo desliga o ciclo diário (manual continua).

## Teste no PC de verdade
1. Diz **"se cuida"**: resumo com conserto, limpeza liberada, backup conferido e nota do PC — sem apagar nada seu.
2. Diz **"se conserta"**: ele se confere e diz que tá inteiro (ou manda pra Muse e confessa).
3. Diz **"relatório do aprendizado"**: assunto, resumo, fonte e lacuna do último estudo.

---

# Antes (v7.18.4)


## O que muda
- **Avatar holograma fluido** (vídeo do Senhor 18/12 05:13: "nao ta muito fluido e nao achei legal"): o efeito do vídeo chama **silhueta holográfica scanline/wireframe com partículas**. Agora: scanlines finas segmentadas com onda de brilho viajante, meridianos verticais wireframe, partículas subindo e apagando, contorno e núcleo com glow em camadas, fundo azul-noite em degradê. **60 fps só no avatar Fogo** (16 ms, fase contínua pelo relógio — sem salto; pressão do governador segura pra 33/50 ms). Outros estilos no ritmo leve de sempre.
- **Robozinho verde de volta na lateral** (foto do Senhor 18/12 05:13: "No lado esquerdo põe esse aqui de volta"): o cabeçalho do menu lateral volta a ser o **robozinho verde** de anteninhas; o **avatar de fogo continua no Início** (HUD de presença) e na pílula. O da lateral é travado (`estilo_fixo`): mudar cor do tema ou carinha no Personalizar não troca ele — expressão e humor continuam chegando nele normal.

- **Cores dos dois, independentes** (ordem do Senhor 18/12 05:14: "faz os dois serem editáveis as cores"): em Configurações → Aparência agora são **duas linhas** — **Cor do robozinho** (lateral, padrão verde) e **Cor do fogo** (Início/pílula, padrão laranja do vídeo) — cada uma com presets, **Personalizada…** com prévia ao vivo e hex. Mudar um **não mexe no outro**; as duas escolhas ficam salvas e sobrevivem a reinício/atualização. A cor do robozinho também manda no tema/ícone; a do fogo só na silhueta.

## Teste no PC de verdade
1. Olha o Início/pílula: silhueta fina de holograma, brilho descendo, partículas subindo, tudo deslizando sem travar.
2. Fala com ele: núcleo e linhas pulsam com a voz; ouvindo, o arco gira.
3. Lado esquerdo: robozinho verde no topo do menu; no meio do Início, o avatar de fogo. Em Configurações → Aparência, muda a **Cor do fogo** pra azul: só a silhueta muda; muda a **Cor do robozinho** pra rosa: só a lateral (e o tema) muda. Fecha e abre: as duas cores continuam.

---

# Antes (v7.18.3)

## O que muda
- **Ele mesmo se atualiza** (ordem do Senhor 18/12 05:10): confere o correio de **2 em 2 minutos**, baixa, **valida** o zip, instala e **reinicia sozinho** — sem clique. A madrugada não segura mais (silêncio é pra conversa) e a Vigia ligada também não (olhos sempre abertos adiariam pra sempre); gravação manual em uso só espera 1 minuto. Ao voltar ele anuncia **"Atualizei sozinho pra vX, Senhor"**. Zip inválido continua recusado uma vez, sem loop; só o "dorme" ou desligar o correio segura.
- **Botão claro** (foto do Senhor 18/12 05:10: "Instalar outro PC nao ai é o Linux"): o botão do Início agora se chama **"Instalar: Linux"**, do lado do **"Instalar: Windows"** — sem confusão. Mesmo instalador de sempre, só o nome ficou claro.

## Teste no PC de verdade
1. Não clica nada: em até 2 min ele baixa, valida, instala, reinicia e anuncia **v7.18.3** no Início: botões **"Instalar: Linux"** e **"Instalar: Windows"** lado a lado.

---

# Antes (v7.18.2)

## O que muda
- **Todos os cérebros, inventário e saúde** (ordem do Senhor 18/12 05:07): "quais cérebros você tem?" / "inventário dos cérebros" lista os 5 na escada (Llama local → Groq → Gemini → Nemotron → OpenRouter) com vivo/morto/descansando/sem chave, modelo e papel — sem segredo. Escada de sempre: simples/privado local, difícil sobe, sensível nunca sai. Juntos quando ajuda: divide, vota, revisa, corre; pedindo **"usa todos os cérebros"** entram **todos os vivos** (sem pedir, até 3 pra não queimar cota). Morto/descansando/sem chave fica fora de voto/revisão/corrida e o **selo confessa quem fez o quê, por quê e quem ficou fora**; divergência sem maioria é confessada.
- **Avatar bonito do vídeo, agora de verdade** (foto do Senhor 18/12 05:05: "cade o ultron bonito do video ainda ta esse"): silhueta de cabeça+ombros em **linhas horizontais laranja/vermelho**, núcleo brilhando, faíscas e **anel azul de ouvindo** — virou o **padrão no Início e na pílula**, maior pra ficar óbvio (Início/lateral 64px, pílula 32px, e dentro do anel de presença do Início também). Antes a esfera era só prévia e o Robozinho salvo segurava a troca; agora a aparência antiga **migra sozinha** pro Fogo uma vez — depois, se o Senhor trocar no Personalizar, a escolha dele manda. Robozinho/Clássico/Núcleo continuam como opção; mudar a cor do tema não ressuscita o Robozinho.
- Falando as linhas ondulam com a voz, ouvindo o anel pulsa, pensando acalma, dormindo apaga — sempre vivo, leve (26 linhas, mesmo timer).
- **Cores mudam na aba Aparência** (ordem do Senhor 18/12 05:05): linha **"Cor do Ultron"** em Configurações → Aparência com presets — Verde, **Laranja** (fogo do vídeo), Rosa, Roxo, Azul, Vermelho, Dourado — e **Personalizada…** (seletor de cor com **prévia ao vivo** no Ultron de verdade, cancelar volta; ou hex digitado tipo `#00bfff`, Enter aplica). Clicou, muda **na hora** (silhueta de fogo recolorida, Robozinho/Núcleo, menu, moldura e ícone) e **já fica salvo** — sem reiniciar. Verde mantém o laranja do vídeo na silhueta; verde de verdade vai pelo hex personalizado. Chat também aprendeu: "fica laranja" / "fica fogo".

## Teste no PC de verdade
1. Atualiza (sozinho em até 5 min ou `/atualizar`) e confere **v7.18.2**: pílula e Início já com a silhueta de fogo, sem clicar em nada.
2. Fala com ele / deixa ouvindo: anel azul pulsando; falando, linhas ondulando.
3. Se quiser voltar: Configurações → Personalizar → Carinha → Robozinho (fica respeitado).
4. Cores: Configurações → **Aparência** → **Cor do Ultron** — clica Azul/Rosa/Laranja e vê a silhueta mudar na hora; **Personalizada…** arrasta no seletor (prévia ao vivo, cancelar volta) ou digita um hex e aperta Enter. Fecha e abre: a cor continua.

---

# Antes (v7.18.1)

## O que muda
- **Porta direta sem token pra entregar**: a Muse bateu na porta e foi recusada por falta da chave — e chave por correio/chat vazaria segredo. Agora quem entra é só o **aparelho `muse` da rede privada** (identidade WireGuard do Tailscale), travado no ID do primeiro aparelho visto: outro aparelho, ou um xará com ID diferente, recebe recusa. Nada pra copiar, nada pra vazar.

---

## Antes (v7.18.0)

## O que muda
- **Atualização vigiada mais rápida** (ordem do Senhor 18/12 04:57, "ensina as três"): a vigia do correio confere de **5 em 5 minutos** (era 20) e instala sozinha quando chega versão nova — o Senhor não clica nada. E a Muse pode **cutucar na hora** pela porta do Tailscale (`/atualizar-agora`) quando ela mesma posta a versão, sem esperar o relógio.
- **Saúde ao vivo pela porta**: a Muse olha direto pelo Tailscale (`/saude`) — versão, erros esperando ajuda, última checagem do correio e ensinamentos guardados — sem foto, sem Telegram, sem segredo/endereço.
- **Diário compartilhado**: o que a Muse ensina fica registrado num diário dos dois (sobrevive à atualização, repetido não duplica, segredo nunca entra), pra ele **não reaprender** a mesma lição. A Muse escreve e relê pela porta; correio segue reserva.
- **Pílula abre no Início**: clicar/passar o mouse na pílula cai primeiro na aba **Início** (como era), não direto na Conversa nem na última aba usada.
- **Erro não aparece cru pro Senhor**: tropeçou, ele manda o pedido de ajuda **direto pra Muse** numa fila sanitizada na porta do Tailscale (ela olha por lá e confirma o visto; porta fora do ar, a fila espera sem perder nada; correio segue reserva). Pro Senhor só resumo curto — "mandei pra Muse, ela resolve comigo" — e o aviso quando fechar. Sem segredo/link/endereço na fila.
- **"Conecta tudo" não para mais no apt** (tropeço real 18/12 04:47 ao atualizar a lista de pacotes, sem detalhe): fonte oficial escrita no formato canônico `signed-by` e chave validada (codename é a base Ubuntu do Mint), `apt-get update` **isolado só na fonte do Tailscale** esperando trava ocupada — repositório quebrado de terceiro não derruba —, autorreparo e nova tentativa sem pedir sim, e se o apt ainda recusar ele vai pelo **pacote .deb oficial direto** e depois pelo **binário estático oficial**. Se tudo falhar, confessa o **erro exato sanitizado** (trava/chave/codename/rede), sem segredo.
- **Personalidade de Alexa caseira com humor** (reel que o Senhor mandou): morador engraçado, não atendente. Reage primeiro, responde curto e natural chamando de **Senhor**; provocou brincando ("preguiçoso 😂", "teimoso", "lerdo"), ele **devolve zoação leve** — sem xingar o Senhor nem ninguém, sem humilhar. Sucesso pode ter graça curta; erro confessa com humor seco e próximo passo.
- **Assunto sério sem piada**: saúde, medo, invasão, dinheiro, processo e tristeza = calmo, direto e cuidadoso. Humor é tempero, não toda resposta nem bordão repetido.
- **Provocação clássica responde local, na hora**: "preguiçoso", "conta uma piada", "me zoa", "fala igual alexa com personalidade" nem esperam cérebro.
- **Todos os cérebros, mesmo personagem**: nuvem, local leve, paralelo (divisão/corrida/revisão/votação) e revisor recebem a mesma personalidade; escada, failover, sensível só local e **selo de quem respondeu** continuam iguais. Xingamento que algum cérebro soltar é trocado por versão leve antes de chegar (código fica intacto).
- **Avatar reage falando**: rindo na zoação, "Conseguindo!" no sucesso, surpreso no erro, repouso no sério; boca mexe animada em qualquer estilo, depois volta ao repouso.
- **Voz com entonação**: brincalhão um tico mais vivo, sério/erro mais calmo — sobre o tom/velocidade que o Senhor escolheu, sem trocar a voz. Piper, Edge e Kokoro acompanham.
- **Núcleo — esfera viva como opção, com prévia e aprovação**: em Configurações → Personalizar → Carinha, **Núcleo** mostra na prévia uma esfera de energia com braços de vórtice girando e a carinha animada dentro, **pulsando com a voz** (Falando) e **girando calmo pensando** (Pensando) — leve, no mesmo timer do avatar. Clicar **não troca nada** de verdade nem salva: só depois que o Senhor aprovar em **"Usar esfera viva"** ela vira a carinha (pílula e telas). Sem aprovar, o Robozinho continua como está; Salvar também não aprova sozinho.
- **Mãos no PC: lista fechada que o Senhor edita**: só três mãos existem — **abrir programa**, **criar pasta** (só dentro da sua home) e **pesquisar** no navegador. "Quais são suas mãos?" mostra a lista; "desliga/liga a mão de criar pasta" edita e fica guardado. Fora da lista (apagar pasta/arquivo, formatar, rodar comando solto) ele **recusa curto** e não mexe em nada. **Sistema é intocável no código**: "apaga o Windows"/pasta do sistema é recusado sempre — essa mão não existe nem entra na lista por comando.

## Teste no PC de verdade
1. `/atualizar` e confere **v7.18.0** no Início.
2. Diz **"preguiçoso 😂"** — ele devolve a zoação na hora, avatar rindo, voz mais viva.
3. Diz **"conta uma piada"** e depois um comando normal ("que horas são") — humor no papo, direto no comando.
4. Pergunta difícil/código — olha o selo: cérebro/paralelo de sempre, mesmo personagem.
5. Mãos: **"cria uma pasta chamada Teste"**, **"pesquisa receita de bolo"**, **"quais são suas mãos?"** e **"apaga o Windows"** — as três primeiras fazem, a última ele recusa sem mexer em nada.
6. Facilidades: versão nova no correio entra sozinha em até 5 min (ou na hora, se a Muse cutucar pela porta); saúde e ensinamentos a Muse confere direto pelo Tailscale.
7. Esfera viva: Configurações → Personalizar → **Núcleo** — vê a prévia pulsando (testa **Falando** e **Pensando** nas expressões) sem trocar a pílula; gostou, aperta **"Usar esfera viva"** pra aprovar.

---

## Antes (v7.17.9)

## O que muda
- **"Conecta tudo"** (ordem do Senhor 18/12 04:43; a casa já entrou na rede Tailscale dele, faltava o PC): o Ultron **instala o Tailscale neste PC sozinho** pelo repositório **oficial** (packages.tailscale.com, base Ubuntu do Mint detectada, sudo silencioso do cofre — senha nunca em chat/log/Diário), liga o serviço e pede a entrada na conta.
- **Link de aprovação do PC**: abre no **navegador do PC** ou, pedindo, vai **só pro Telegram do Senhor** e a mensagem é **apagada ao conectar/expirar**. Ele nunca digita senha nem aprova a conta pelo Senhor — identidade é do Senhor, um clique.
- **Porta direta Muse↔Ultron**: HTTP escutando **só no endereço do PC dentro da rede privada** (nunca rede local, nunca internet), **token guardado no cofre** e **só o aparelho chamado `muse`** pode bater — outro aparelho, mesmo com token, é recusado. Troca assinada **MUSE:/ULTRON:**, Diário só com metadado (rota e tamanho), sem conteúdo/token/link. Abre sozinha ao iniciar, se o PC já estiver na rede.
- **Cartão Tailscale (Celular e Casa)** ganhou a linha do **PC** e o botão verde **"Conecta tudo (PC + Muse)"**.
- Comandos: `conecta tudo`, `instala o tailscale no pc`, `manda o link do tailscale do pc no telegram`, `o tailscale no pc tá conectado?`. Tailscale da casa continua como estava; casa nunca reinicia por isso.

## Teste no PC de verdade
1. `/atualizar` e confere **v7.17.9** no Início.
2. Diz **`conecta tudo`** (ou aba Celular → **Conecta tudo**): ele instala, abre a aprovação no navegador; o Senhor aprova com o Gmail dele e ele confirma PC conectado + porta direta.
3. A Muse testa a porta direta da rede privada (ping assinado ULTRON:); Telegram vira reserva.

---

## Antes (v7.17.8)
## O que muda
- **Cérebros em paralelo quando ajuda** (ordem do Senhor): tarefa grande ele **divide** entre os cérebros, com pressa faz **corrida** rápido × profundo, código/importante um escreve e **outro revisa**, fato ele confere por **votação** (divergência confessada). Uma resposta só, com selo dizendo quem fez o que e por quê. Pergunta simples não queima paralelo, sensível continua só aqui dentro, cérebro morto/chave recusada fica fora, comando local continua na hora sem esperar ninguém.
- **Espera de verdade pelo trabalho do Tailscale** (real v7.17.7: esperou só 12s e desistiu com o trabalho ainda rodando). Agora espera **minutos** (até ~5), **avisando o Senhor no caminho** quanto já esperou e o estado, sem empilhar comando. Só considera livre quando a casa diz que não há trabalho do app rodando, ou após estabilidade longa — nunca nos 12s.
- **Travou, diagnóstico exato**: estado do app + última linha do registro (sanitizada, sem link/segredo/endereço) + erro exato da casa. Casa inteira nunca reinicia por causa do Tailscale.
- **Link em qualquer formato, no registro inteiro**: antes só nas últimas 80 linhas e num formato só — link enterrado ou quebrado em linhas sumia. Agora procura no log todo: sem esquema, http, escapado, quebrado, pontuação colada. Link velho depois de conectar não conta.
- **Abrir link abre de verdade** (real: clicou e nada). Sem link no registro, ele acorda só o Tailscale pra gerar, espera o link nascer e abre no navegador do PC (com reserva se o navegador padrão falhar). Se não nascer, confessa o diagnóstico — nunca silêncio.
- Link continua **só pro Telegram do Senhor ou navegador do PC**, expira, mensagem apagada ao conectar/expirar; nunca em log/Diário/tela.

## Teste no PC de verdade
1. `/atualizar` e confere **v7.17.8** no Início.
2. Aba **Celular** (ou Casa → Tailscale) → **Abrir link**: navegador abre a aprovação, ou ele avisa o progresso e confessa o diagnóstico exato.
3. `corrige esse código python que deu erro` — um escreve, outro revisa; olha o selo ⚡ paralelo. `é verdade que a lua fica a 384400 km, confirma?` — votação dos cérebros.
4. `manda o link do tailscale no telegram`: espera com progresso se tiver trabalho rodando e entrega o link; aprova e a mensagem some ao conectar.

---

## Antes (v7.17.7)

## O que muda
- **Cartão do Tailscale nas abas Celular e Casa** (foto do Senhor 18/12 04:31: pediu na aba Celular e não via em lugar nenhum). Estado curto — **Conectado / Aguardando sua autorização / Parado** — e três botões: **Abrir link** (navegador do PC), **Mandar link no Telegram** (só pro Senhor, apaga ao conectar/expirar) e **Atualizar estado**. Na Casa virou seção própria "Tailscale". O link nunca fica escrito na tela, em log ou no Diário.
- **"Another job running" não empilha mais comando** (erro real 18/12 04:29): se já tem trabalho do Tailscale rodando na casa, ele espera terminar conferindo o estado e o registro — o link pode aparecer sem reiniciar nada — e só age depois, com limite de tempo e confissão exata se estourar. Casa inteira nunca reinicia por causa do Tailscale.

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.17.7** no Início.
2. Aba **Celular**: cartão TAILSCALE na direita, com estado e botões. Aba **Casa → Tailscale**: o mesmo cartão.
3. **Atualizar estado** confere na casa sem mexer em nada; **Abrir link** abre a aprovação no navegador; **Mandar link no Telegram** entrega o link só no seu Telegram e apaga depois.

---

## Antes (v7.17.6)
## O que muda
- **"Another job running app tailscale" não trava mais ele** (erro real: já havia um trabalho do Tailscale rodando na casa e ele empilhava reiniciar/parar/iniciar em cima). Agora, quando a casa diz que já tem trabalho rodando — ou o app já está iniciando/parando — ele **espera só lendo o estado e o registro** (espera limitada, cerca de 2 minutos), **lê o link de autorização enquanto ele inicia** e **só age depois que o trabalho termina**. Se o link ou a conexão nascer na espera, ele usa e não manda comando de novo.
- Vale pra tudo do app: reiniciar, iniciar, parar, desinstalar, instalar, opções e correção de configuração — sempre **só o Tailscale, nunca a casa**.
- **Estourou a espera, confissão exata**: ele conta quanto esperou, o estado do app e o erro exato que a casa devolveu (sem link, senha ou endereço), e diz que não empilhou outro comando.
- O resto igual: link só pro Telegram do Senhor quando pedir, expira, mensagem apagada ao conectar/expirar; respostas assinadas ULTRON:.

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.17.7** no Início.
2. "manda o link do tailscale no telegram" duas vezes seguidas — na segunda ele espera o trabalho terminar sem empilhar comando e manda o link (ou confessa o erro exato se a espera estourar).
3. Aprova na sua conta; quando conectar, a mensagem do link some sozinha.

---

## Antes (v7.17.6)
## O que muda
- **"Manda o link do tailscale no telegram" se conserta sozinho** (falha real da v7.17.4: reiniciar o app foi recusado). Causa provável: aplicativo parado/com erro não aceita "reiniciar" na casa — tem que iniciar. Agora ele confere o estado antes: parado, ele inicia; rodando, reinicia; se a casa recusar, ele para e inicia de novo, sempre **só o Tailscale, nunca a casa**.
- **Erro exato na resposta**: se mesmo assim a casa recusar, ele conta o erro exato que a casa devolveu (sem link, senha ou endereço), em vez de um "não consegui" genérico.
- O resto igual: link só pro Telegram do Senhor, expira, mensagem apagada ao conectar/expirar; respostas assinadas ULTRON:.

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.17.6** no Início.
2. "manda o link do tailscale no telegram" — ele gera/manda o link novo sozinho ou conta o erro exato da casa.
3. Aprova na sua conta; quando conectar, a mensagem do link some sozinha.

---

## Antes (v7.17.5)
## O que muda
- **Ele aprendeu a usar os cérebros melhor** (ordem do Senhor). Nenhum provedor ou key novo.
- **Comando local nunca espera cérebro**: "que horas são", "diagnóstico dos cérebros" e o catálogo local respondem na hora, mesmo com todos os cérebros mortos.
- **Pergunta simples fica aqui dentro**, no modelo local leve já instalado.
- **Pergunta difícil/código sobe a escada rápido**: ele tenta o Llama daqui com coleira curta (4 segundos); travou, vai pra nuvem com tempo de sobra, em vez de gastar tudo esperando o local. Código continua com o Nemotron só de reserva.
- **Chave recusada = cérebro morto marcado**: o Groq recusou, ele marca, guarda sua configuração (nada apagado) e **não fica martelando em loop** a cada pergunta. Só volta com key nova ou quando o Senhor pedir "diagnóstico dos cérebros" e o teste passar.
- **"Diagnóstico dos cérebros" testa cada um** e diz vivo/morto/descansando, com a configuração mantida de quem morreu.
- **Selo curto diz quem respondeu e por quê**: "☁ usei o Gemini · Groq chave recusada", "⬢ pensei com o Llama daqui de casa · pergunta simples, aqui dentro".
- **Sensível continua só aqui dentro**: WhatsApp, e-mail, agenda, CPF, família — nuvem nenhuma recebe. Senha/chave colada não vai pra cérebro nenhum.

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.17.5** no Início.
2. "que horas são" — resposta na hora, sem pensar.
3. "oi, tudo bem?" — conversa simples aqui dentro; olha o selo.
4. "explica passo a passo por que a lua muda de fase" — se o local travar, ele sobe pra nuvem rápido e o selo diz quem respondeu e por quê.
5. "diagnóstico dos cérebros" — ele testa cada um e marca vivo/morto sem apagar configuração.
6. Pergunta de novo qualquer coisa: o Groq de chave recusada não é tentado em loop.

---

## Antes (v7.17.4)
## O que muda
- **Respostas no Telegram assinadas "ULTRON: "** (pedido do Senhor 18/12 00:05: ele gosta de ver ULTRON:/MUSE: na conversa). Toda resposta de texto e legenda de foto/vídeo/álbum sai assinada, sem duplicar; a mensagem do link de autorização continua limpa, sem prefixo, pra aprovar fácil. Comandos normais do Senhor seguem iguais.
- **"Reinicia o tailscale na casa" não reinicia mais a casa** (bug real da foto 00:04: ele pedia confirmação pra reiniciar o servidor COMPLETO). Agora reinicia/inicia/para + tailscale é **só o aplicativo**, com trava na frente da rota da casa — a casa fica de pé.
- **Sem link no registro, ele se vira**: "manda o link do tailscale no telegram" sem link no log → ele reinicia só o Tailscale sozinho, espera o link novo nascer e manda pro Telegram do Senhor. Se conectar no caminho, avisa que nem precisou link.
- **Merge da v7.17.1 (português) com a v7.17.2 (link no Telegram)** — as duas nasceram em paralelo sobre a v7.17.0; agora moram juntas, sem perder nada de nenhuma.
- **Link do Tailscale no Telegram, só quando pedir** (ordem do Senhor 17/12 23:46, na rua: "manda o link pro meu Telegram que aprovo da rua").
  - Comando: **"manda o link do tailscale no telegram"** — o link vai **só pro Telegram do Senhor** (chat pareado dele, nunca aprovado/grupo/estranho), com aviso de que **expira**.
  - Quando conectar, ele **apaga a mensagem do link sozinho**; se a espera expirar, apaga também — link velho não fica no chat.
  - **Padrão continua o navegador do PC** (v7.17.0): sem esse comando, nada de link no Telegram.
  - Link nunca em log/Diário/relato; guardado só o id da mensagem + hash. Nunca digita senha/código, nunca aprova a conta.
- **Português mais natural** (ordem do Senhor 17/12 23:45, lendo as respostas reais da prova e do Tailscale).
  - Sem inglês cru na resposta: `started` vira "rodando", `unknown` vira "sem estado", `timed out` vira "demorou demais", `energy` vira "energia".
  - Imperativo combinando com o Senhor: "aprove lá", "diga", "olhe", "me mande uma foto" (antes: "aprova lá", "diz", "olha", "me manda foto") — inclusive nas frases novas do link no Telegram.
  - Sem repetir "Senhor" nem frase colada; maiúscula depois de ponto.
  - Aberturas variadas no progresso: "Conferindo…", "Buscando…", "Ligando…", "Aguardando…".
  - "Minha nota na autoavaliação: 12 de 12, Senhor" e "Vou me avaliar agora, Senhor — já conto a nota."
  - Sem cérebro virou confissão honesta: "Não consigo conversar direito agora, Senhor — mas os comandos daqui eu faço."
  - O polimento vale para toda resposta que passa pela limpeza de saída (Telegram e comandos).
- Base v7.17.0 mantida: ele clica no link do Tailscale sozinho no PC, uma vez por episódio; consulta somente leitura com resposta final sempre (v7.16.9).

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.17.3** no Início.
2. "se autoavalia" — nota em português natural.
3. Na rua: "manda o link do tailscale no telegram" → link chega no seu Telegram; aprova na sua conta.
4. Depois de conectar, a mensagem do link some sozinha.
