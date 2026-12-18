# entalho.py — Ultron v7.16.6 (base v7.16.5)
# v7.12.6: parear depuracao sem fio do tablet SO na
# Conversa local: dialogo mascarado endereco+codigo,
# uso unico, nunca Telegram/log/Diario. Telegram so
# manda o Senhor ir ao PC.
# v7.12.4: teste do tablet Samsung local
# deterministico (tablet_samsung.py) antes do
# cerebro + alerta de desconhecido 1x por
# episodio nas vigias da defesa/rede.
# v7.12.1: audita wifi pelo CABO (LAN ARP/mDNS/
# SSDP/gateway; parte sem fio confessa adaptador
# ausente/desconectado/desligado), camera com
# diagnostico /dev/video*/permissao/ocupante +
# indice alternativo + causa curta 1x episodio,
# orientacao MUSE: nunca dispara comando,
# reforma visual maior (opcao 2 dele): painel
# 920x560, tema consistente escuro, sidebar sem
# truncar, Musica escura, Memoria legivel,
# Casa/Diario respiro, pilula elide, Senhor.
# v7.11.9: audita wifi ao vivo, vigia rede/cameras,
# backup pendrive, print janela inteira validado.
# v7.11.8: laboratorio Wi-Fi dele (escaneia,
# pergunta qual e dele/autorizada, uma tentativa
# com credencial dele/salva/padrao do aparelho,
# prova so na tela local, sai, fecha, retesta).
# v7.11.7: modo defesa da casa (ordem dele:
# "quem vai mandar na casa é ele... ele é minha
# defesa") + defesa Wi-Fi da rede dele.
# v7.11.6: prints de todas as abas direto no
# Telegram do dono em albuns ordenados (legenda
# aba/versao, pilula por ultimo); correio so
# indice leve, pacote pesado so se Telegram falhar.
# v7.11.5: print de todas as abas + pilula com
# modo clique temporario (restaura mouse/clicando
# dele), segredos mascarados, pacote+indice no
# correio e 1 foto de contato no Telegram;
# reinicio pos-update confere versao da filha e
# watchdog tenta de novo; zram nunca vira
# otimizacao.
# v7.11.4: "instala/remove o zram" local do dono, plano
# + sim, senha so do cofre via stdin do sudo (zram_pc).
# v7.11.3: rota local prioritaria no topo do fluxo
# (diagnostico/otimiza/desfaz/painel/cenas/casa/TV
# antes de pendencia/multi/cerebro; erro real 10:11
# 'diagnostico do pc' respondeu Llama demorou).
# v7.11.2: diagnostico do PC + otimizacao gratis
# reversivel (opcao 1 do Senhor) e comandos locais
# deterministicos antes do cerebro: painel/cenas/
# TV/casa/diagnostico/otimiza nunca caem no cerebro
# morto (erro real 10:03-10:05).
# v7.11.1: painel da casa no HA sem toque (API)
# + cenas Dia/Noite/Cinema reais (casa_painel).
# v7.10.9: Roku sala source_list vazia mesmo
# relendo/update_entity (09:15/09:17): HA
# select_source nome canonico dos 8 da foto +
# reserva ECP local confessada (query/apps,
# launch/id, query/active-app) so no IP Roku
# conhecido; recusou = guia Acesso a rede
# Permissivo. Inventario sala ECP/HA.
# v7.10.8 (Senhor: 've que erro e esse que ele
# nao consegue reiniciar e poe um botao de
# desligar do lado do reiniciar'): /atualizar
# recusava com gravacao em andamento e adiava
# sem prazo. Agora reiniciar/atualizar/desligar
# a pedido dele para/salva gravacao/vigia/video
# com prazo curto e segue (falha confessada +
# erro sanitizado no correio), nunca recusa nem
# trava. Botao 'Desligar' (28 px) DO LADO do
# 'Reiniciar Ultron' na tela Ultron e em
# Configuracoes > Painel: desliga so o Ultron
# (nao o PC), com confirmacao; vigia nao revive
# (marcador desligado/codigo 75), volta abrindo
# de novo ou no proximo login. 'desliga' no chat/
# Telegram do dono pede sim; luz/TV/PC/dorme
# nao sao roubados. Cabecalho com a versao
# certa: o atualizador le daqui.
# v7.10.7: Roku da sala DESPAUSADO pelo Senhor
# ('vamos conectar o roku'): rede nao intercepta
# mais, casa_roku manda (descoberta HA+SSDP/mDNS
# sob pedido, integracao oficial so com sim,
# apelido tv da sala, teste anunciado conferindo).
# v7.10.6: orientacao MUSE: (qualquer tamanho) e
# conversa/aprendizado, nunca comando abrir/chave
# pelas palavras do texto; so saudacao e comando
# curto de leitura executam, resto registra local
# sanitizado e responde ULTRON: curto. Paramount+
# com.cbs.ca, YouTube Music tvmusic, Live TV/Wi-Fi
# Display Sink tambem no sistema (tv_apps).
# v7.10.5: TV do quarto 192.168.2.113:44245
# (depuracao Wi-Fi ativa, foto dele) tentada
# primeiro, 45241 aposentada; descoberta ADB so
# no IP autorizado, package real dos 11, sem
# candidato errado pelo HA; 'parear tv'/'codigo
# da tv' local, codigo interceptado antes de
# balao/historico (nunca ecoado/guardado).
# v7.10.4: lista completa da TV (HA+ADB, sem
# cortar) com prioridade absoluta, Prime/11 apps
# da foto pelo nome, porta ADB redescoberta via
# mDNS, evidencia forte e 'abriu' do Senhor
# aprendendo a rota (comandos/casa_ha/tv).
# v7.10.3: 'abre o YouTube na TV do quarto' pelos
# caminhos HA anunciados (media+remote) com
# efeito conferido, ADB pareado so de reserva
# confessada; falha pede ajuda pra Muse
# (Telegram dono + correio, 1x/episodio) e
# orientacao 'MUSE: usa X pra abrir Y' vira rota
# aprendida local reutilizada.
# v7.10.2: "atualiza Home Assistant" nunca confere
# o PC (casa cedo em casa_pagina/comandos, PC so
# explicito); sequencia Bluetooth autorizada
# persistente com aviso curto no Telegram e no
# Diario a cada etapa; erros completos do HA.
# v7.10.1: rede Wi-Fi/cabo dele (rede_inventario
# via casa_pagina: inventario leve mDNS/SSDP+ARP,
# conhecido x novo, conectar legitimo via HA so
# com sim; Roku pausado naquela versao).
# v7.9.9: Roku da sala pelo HA (casa_roku via
# casa_pagina; Samsung DLNA nao e Roku, Philips
# quarto outra TV; adicionar/testar so com sim).
# v7.9.8: rota local da casa primeiro (aprender/
# inventario/conectar/diagnostico nunca TV nem
# cerebro; silencio e bug, sempre responde),
# HA fora diagnosticado (ping/TCP 80/8123, causa
# real, backoff 1x por episodio, relatorio
# sanitizado) e conversa no modelo leve instalado.
# (casa_inventario via casa_pagina, local antes
# do cerebro, so dono; criar/backup/apagar so
# com sim; diagnostico diario na varredura).
# v7.9.6 (Senhor: aprender a mexer em tudo do
# navegador e depois mandar direto pro HA;
# bug: procurar botao reiniciar sem reiniciar
# pedia sim): navegacao autorizada + catalogo
# HA direto + rotas aprendidas sao comando
# LOCAL (casa_pagina.py), antes do cerebro;
# Telegram so dono, aprovado barrado, grupo
# silencio, MUSE:->ULTRON:. Procurar/mostrar
# botao de reiniciar NUNCA arma confirmacao;
# reiniciar HA x servidor/host so com sim
# separado. Erro de camera V4L2 resumido 1x
# por episodio, olhos religam sozinhos
# acordado e nunca desaprendem.
# v7.9.5 (Senhor: pagina do home assist aberta no
# navegador, Bluetooth hci0 -112 sem desativar —
# escolheu atualizar; depois mapa Bluetooth aberto
# sem saber o erro, 'da um jeito sozinho'): pagina
# HA/Bluetooth/atualizacoes/mapa/investigacao no
# navegador sao comando LOCAL (casa_pagina.py),
# antes do cerebro; Telegram so dono, aprovado
# barrado, grupo silencio, MUSE: pede e respondo
# ULTRON:. API local direta (entidades/updates/
# log/BLE se exposto, confessando o que a API nao
# mostra), foco/titulo conferidos via xdotool,
# print so no pedido, OCR so na leitura, allowlist
# (HA + oficiais + lembrados aprovados), site novo
# pede sim, login/captcha para, clique cego nunca,
# desativar/atualizar/reiniciar so com sim dele
# pra aquela acao. Travou: pede ajuda pra Muse
# no Telegram dele (1x/cooldown, sem segredo).
# v7.9.4 (Senhor insistiu: chave pelo Telegram so
# do dono pareado, maxima protecao): deteccao cedo
# no telegram_bot apaga a mensagem (deleteMessage)
# antes de eco/log/diario/cerebro; aqui segunda
# trava (aprovado barrado, grupo silencio), balao
# mascarado, cofre local + teste uma por vez (ja
# testando: pede esperar sem guardar o valor novo),
# servico desconhecido pendente cifrado pergunta
# qual e, recusada mantem antiga, aviso da nuvem
# do Telegram e de exposicao se o delete falhar.
# Token do proprio bot segue excecao (tela Celular/
# Conversa do PC). 'procura uma key nova' abre a
# pagina OFICIAL do provedor e guia 1 passo: quem
# gera e ele, na conta dele; Ultron nao cria conta
# nem key. Reserva assume enquanto pendente; key
# OK libera cooldown e volta ao normal.
# v7.9.3 (bug real 15/12 23:32: /print falhou
# generico mesmo com scrot instalado): captura do
# PC pelo captura_pc.py — Qt grabWindow SO na
# thread principal (ponte por sinal registrada
# aqui, espera com timeout na thread do print),
# depois scrot/gnome-screenshot/import/maim com
# ambiente grafico recuperado, PNG conferido,
# erro curto com causa e relatorio sanitizado pro
# correio tambem no PC. Olhos sempre ligados: a
# captura nao mexe na camera. 'Abre a pilula e
# tira print' (adicao do Senhor): abre/acorda a
# pilula ou painel Inicio nesta instancia, espera
# pintar (repaint/processEvents com timeout, sem
# travar os olhos) e so entao captura.
# v7.9.2: failover leve dentro do Ultron (ideia
# surrupiada com credito do FreeLLMAPI, MIT, sem
# servico/porta nova): limite/caiu/chave recusada
# pula pro proximo com nota de contexto, selo
# nomeia a troca, cooldown nao martela, sensivel
# so no local (sem local confessa, nao manda pra
# gratuito), chave recusada pede nova uma por
# vez pelo fluxo da Conversa mesmo se outro
# respondeu. Comandos 'quem respondeu'/'limites
# dos cerebros' locais (cerebro_trocavel.py).
# v7.9.1 (Senhor escolheu 'Cerebro trocavel,
# memoria local', ideia OpenBot/@marcelot.delima
# com credito, nenhum codigo de terceiros):
# comando local troca/fixa motor ou volta ao
# automatico (acao cerebro_trocavel: aplica na
# janela, persiste fora do zip, abre Configuracoes
# > Cerebro quando pedido); escolha salva reaplica
# no restart; motor fixado morto/barrado por
# sensivel confessa curto e outro assume com o
# mesmo contexto; selo nomeia quem respondeu.
# Memoria/habilidades locais intactas na troca.
# Cabecalho com a versao certa: o atualizador le
# daqui.
# v7.8.9 (Senhor: 'Memoria vortice vivo', ideia
# surrupiada com credito do reel VORTEX do
# @misael.systems): estilo Vortice na Memoria
# (memoria_grafo.py) vira padrao sem escolha
# explicita salva; comando 'abre a memoria em
# vortice' abre a tela 2 ja no estilo e persiste.
# Conferencia da sede total aparece no grafo.
# v7.8.8 (Senhor: otimizacao do Windows
# dentro do Ultron, ideias boas do 1.bat dele
# lidas como texto, nunca executadas direto):
# tela 19 preguicosa "Otimizar Windows" no
# menu (otimizacao_windows.py +
# otimizacao_windows_tela.py): catalogo
# fechado oficial (ponto de restauracao,
# limpeza de temporarios contada, cleanmgr,
# SFC, DISM, reset de rede, info, backup de
# drivers, inicializacao/servicos so listar,
# CHKDSK leitura e agendar /f reforcado,
# winget, mdsched, rstrui), 2 cliques por
# acao (1o arma com o que faz/admin/
# reiniciar, 2o executa em thread), ponto
# antes nas que mexem (falhou, pergunta se
# continua sem), admin so quando precisa
# (UAC confessado), sucesso so com codigo
# conferido, Diario so metadado. Fora de
# proposito: ativador, serial, driver de
# terceiro, tweak em massa, desativar
# servico. Comando local "otimizar
# windows"/"abre a otimizacao" abre a tela;
# no Linux ela abre e confessa, sem executar
# nada. Cabecalho com a versao certa: o
# atualizador le daqui.
# v7.8.7 (Senhor: os dois jeitos + dois estagios):
# 1) Linux: comando unico instala LEVE (Python+PyQt5)
# e abre a Inicio; depois `ultron` no terminal
# (~/.local/bin, sem sudo) abre a Inicio — instancia
# unica: ja rodando/pilula, acorda e mostra a Inicio
# em vez de segunda copia (instancia_unica.py,
# --inicio/--acordar tratados antes da UI; filha do
# vigia/reinicio nao e barrada). 2) Windows: dois
# cliques no instalar-ultron.bat = leve + abre
# pilula/Inicio; comando `ultron` sem admin
# (ultron.cmd + PATH do usuario). 3) Botao "Instalar
# completo" na Inicio (28 px, estado leve/completo/
# instalando %) + comando local "instalar completo":
# resto das dependencias de fonte oficial, um sim
# com tamanho, progresso sem travar tela/olhos,
# falha confessa (instalacao_completa.py). Cabecalho
# com a versao certa: o atualizador le daqui.
# v7.8.6 (Senhor: 'o zip e o repositorio do
# github?'): zip do GitHub instalavel direto —
# instalar-ultron.sh/.bat/.ps1 na raiz do repo
# (mesma fonte do instalador portatil, detectam
# codigo ao lado ou em ultron/), na lista branca
# do upload; botoes gerar pacote continuam.
# Cabecalho com a versao certa: o atualizador
# le daqui.
# v7.8.5 (Senhor, print 19:31: 'varias vozes
# indisponiveis' no Catalogo): indisponivel
# escondida por padrao na aba Ultron > Voz >
# Catalogo (interruptor 'Mostrar
# indisponiveis' desligado, contagem honesta,
# paginacao sem pagina fantasma). Comando
# local 'mostra/esconde vozes indisponiveis'
# persiste fora do zip e abre o Catalogo no
# PC; Telegram so dono (aprovado barrado).
# Cabecalho com a versao certa: o atualizador
# le daqui.
# v7.8.4 (Senhor: "faz o ultron fazer o upload
# uma vez por dia ou eu clicar no upload e ele
# manda"): cartao Upload GitHub da Inicio ganha
# interruptor "Diario: ligado/desligado" (padrao
# LIGADO, 1x/dia depois das 9h acordado, sem
# repetir sucesso/tentativa do dia, falha so
# amanha) + botao "Abrir repo"; clicar em
# "Upload GitHub" agora ENVIA em thread (clique
# = confirmacao dele; segredo barra, repo
# publico para pedindo sim reforcado na
# Conversa, estado real embaixo: enviando/
# ultimo upload/erro curto na Conversa).
# Comando "upload github" continua pedindo sim;
# "abre o github"/"liga/desliga o upload
# diario" locais sem cerebro. Cabecalho com a
# versao certa: o atualizador le daqui.
# v7.8.3 (Senhor confirmou conectar o WhatsApp):
# caminho OFICIAL sem ban — abre o WhatsApp Web
# no navegador dele + guia QR, conexao declarada
# por ele (nao verificada), contato com telefone
# local/final mascarado, mandar so com sim
# abrindo a conversa oficial pronta (ele aperta
# enviar), silencio configuravel, auto-resposta
# desligada. Sem biblioteca nao oficial, sem
# automacao/scraping, sem ler conversa. Diario
# so metadado. Cabecalho com a versao certa: o
# atualizador le daqui.
# v7.8.2 (Senhor: baixar as 3 vozes pt-BR
# oficiais pra testar): Faber/Cadu/Jeff medium
# em thread com progresso, uma por vez, pulando
# instalada valida, sem trocar a voz atual.
# Botao na aba Voz (2 cliques com total) e
# comando local pedindo o sim com o total que
# falta; aprovado barrado. Diario so metadado.
# v7.8.1 (Senhor: "Poe la na aba voz pra eu
# adicionar manualmente e peca os dois arquivos
# ele verifica e ve se pode usar"): botao
# "Adicionar voz manualmente" no topo da aba
# Ultron > Voz pede .onnx + .onnx.json um por
# vez; verificacao + teste falando (fila unica)
# rodam em thread sem travar tela/olhos e so
# salva em voz/manuais/ (fora do zip) se passar.
# Manual aparece em Mordomo/Modelos/Catalogo
# com Testar/Usar/Remover; comando local
# "adicionar voz manualmente" abre aba/guia
# (Telegram do dono guia pro PC; aprovado
# barrado). Diario so metadado. Cabecalho com
# a versao certa: o atualizador le daqui.
# v7.7.9: Upload GitHub em repositorio novo e
# VAZIO funciona: 409 "Git Repository is empty"
# planta o primeiro arquivo pela Contents API
# e repete o envio; 409 por outro motivo
# confessa a causa curta. Botao GitHub da
# Inicio com repo configurado ABRE o repo no
# navegador (sem enviar nada); sem configurar,
# guia um por vez. Cabecalho com a versao
# certa: o atualizador le daqui.
# v7.7.8 (tres pedidos do Senhor): 1) Olho de
# Deus leve (ideia surrupiada com credito do
# @lucasvictor.ai): tela nova no menu (indice
# 18), mapa 2D + camadas publicas ligaveis com
# fonte/horario, sem fingir dado. 2) "Duas vozes
# falando — uma so": toda fala pela fila unica
# (fila_voz.py), orfao de TTS encerrado na
# abertura/troca de motor. 3) Cartao Avisos da
# Inicio vira "Upload GitHub" (estado real
# embaixo; enviar so com o sim dele, sem
# segredo; avisos seguem por conversa/voz/
# Telegram). Cabecalho com a versao certa: o
# atualizador le daqui.
# v7.7.7 (Senhor: "o dobro nao era pra bugar assim
# a lateral devia nao crescer tanto a aba protecao
# com rosto deixe escrito so protecao ... quando
# mudar o tamanho da fonte mude separadamente faca
# duas sessoes uma editavel do menu apenas e outra
# pra fonte e tamanho do corpo ou restante"):
# sidebar com largura CONTIDA (Normal 185 / Grande
# 195 / Dobro 205 px, teto fixo; antes a metrica do
# item mais longo levava o Dobro a ~294 px e comia
# o painel); item do menu e so "Protecao" (titulo da
# tela idem; comando antigo "protecao com rosto"
# continua abrindo); fonte do MENU e fonte do
# CORPO/restante totalmente separadas (modelo +
# tamanho de cada um, persistencia propria,
# migracao: fonte/tamanho antigos viram corpo e
# modelo inicial do menu, modo antigo vira menu).
# Mudar o corpo nao mexe no menu e vice-versa.
# Cabecalho com a versao certa: o atualizador le
# daqui.
# v7.7.6 (Senhor: "Lembretes vira Atualizar" +
# "Versao embaixo Atualizar"): na tela Inicio, o
# cartao Lembretes virou botao Atualizar (28 px,
# mesmo lugar) com a versao real instalada embaixo
# (e "nova: vX" so quando o correio local confirma
# zip mais novo). Clicar dispara a atualizacao real
# de sempre (_autoatualizar_thread, o mesmo caminho
# do /atualizar do Telegram e do botao Atualizar do
# papel vivo): confere correio, baixa so se mais
# novo, valida, aplica preservando dados/cofres,
# reinicia e confirma curto. Progresso no proprio
# botao (Conferindo/Baixando/Aplicando), sem travar
# tela nem olhos. Lembrete por conversa/voz/Telegram
# continua igual; so o cartao visual saiu. A versao
# embaixo relê a instalada e muda sozinha apos
# aplicar, sem fechar/abrir. Cabecalho com a
# versao certa: o atualizador le daqui.
# v7.7.6 tambem (Senhor: "Papel desativado padrao,
# nao retirar" + "Fonte menu esquerda dobro, opcao
# Aparencia" + "Modelos fonte Aparencia"): papel
# vivo inteiro mas nasce desligado sem escolha
# explicita (nenhum controlador/HUD/varredura);
# menu esquerdo com fonte em dobro por padrao
# (Normal/Grande/Dobro em Configuracoes >
# Aparencia, escolha salva em memoria_ultron.json,
# troca imediata, menu alarga pela metrica);
# modelos de fonte so os que existem no sistema
# (QFontDatabase), previa na propria fonte, fonte
# ausente volta ao padrao do sistema confessando.
# A familia escolhida vale pro painel todo (moldura)
# e explicitamente pro menu esquerdo.
# v7.7.5 ("Catalogo voz baixar de verdade" +
# "Testar/Salvar visivel embaixo"): catalogo de
# vozes baixa da fonte oficial com tamanho/sim,
# checksum conferido, em uso nao desinstala,
# diario honesto do que baixou/apagou, comando
# por nome local com confirmacao, rodape fixo
# Testar/Salvar na aba Ultron > Voz. Cabecalho
# com a versao certa: o atualizador le daqui.
# v7.7.4 (TV so HA + Roku sala + descoberta
# pausada): executor de TV/apps/descoberta so
# pelo assistente da casa, destino quarto/sala,
# sem fallback direto. Cabecalho com a versao
# certa: o atualizador le daqui.
# v7.7.3 (print do Senhor na Inicio: 'Instalar Linux'
# no lugar de 'Que horas sao', 'Instalar Windows' no
# lugar de 'Toca Spotify', 'clicar instalar tudo
# necessario rodar'): botoes 'Instalar em outro PC' e
# 'Instalar no Windows' (28 px) geram em thread o
# pacote instalador portatil limpo nos Downloads
# (instalador_portatil.py, sem segredo/cofre/dado);
# no outro PC um sim instala tudo do nucleo, testa e
# abre. Hora/Spotify por conversa/voz seguem iguais.
# Cabecalho com a versao certa: o atualizador le daqui.
# v7.7.2 (Senhor: "Chave colada avisar conseguiu/
# erro, mascarar org_." + "Testar chave, pedir de
# novo, ok."): org_/org-/sk-org- interceptados e
# mascarados antes de balao/historico/cerebro
# (segredo_conversa + filtros irmaos); colou ->
# cofre -> testa na hora -> avisa curto conseguiu
# ("Guardei e testei... funcionando") ou erro com
# causa ("Chave recusada pelo X... Manda outra" /
# "cofre fechado" / sem resposta confessa e oferece
# "testa a chave" depois). Fila uma por vez so
# avanca no ok ou no "pula/depois"; recusada mantem
# a antiga e fica esperando a nova sem travar.
# Telegram recusa sem ecoar/guardar. Cabecalho com
# a versao certa: o atualizador le daqui.
# v7.7.1 (bug real: pediu pro Home Assistant
# abrir o YouTube, abriu a Musica no PC): destino
# TV/assistente da casa roteia pra TV Philips
# (tv.py/comandos.py); aqui o executor segue ADB
# pacote conferido primeiro, HA liga a TV e
# repete o ADB 1x, nunca PC, nunca select_source
# com app nao anunciado. Cabecalho com a versao
# certa: o atualizador le daqui.
# v7.6.9 (print do Senhor 13:32 + ordens dele:
# 'Voz aba Ultron, limpar Configuracoes'):
# (1) Testar Edge consertado (motores_voz.py: MP3
# nao vai mais pro paplay/aplay do Piper, edge-tts
# descoberto no PC, causa curta confessada, testar
# nao troca motor — 'voltei ao Piper' saiu);
# (2) Voz mora na aba Ultron, TERCEIRA pagina
# 'Voz' (Mordomo/Voz/Modelos/Motores/Ouvido, mesma
# tela, preguicosa); Configuracoes limpa: 11 abas
# em 2 fileiras de rotulos inteiros + atalho
# 'Voz -> aba Ultron'; mostrar('voz')/trocar_tela
# ('Voz') redirecionam pra pagina nova.
# Cabecalho com a versao certa: o atualizador le
# daqui.
# v7.6.8: (1) voz mordomo grave em portugues
# (reel do Jarvis, 'eu queria a voz'; ele escolheu
# testar vozes e escolher): Configuracoes > Voz >
# Mordomo guiado, mesma frase pra todas, testar
# nao troca nem salva, 'Usar esta' salva, ajustes
# tom/velocidade/pausa com testar antes de salvar
# e voltar ao padrao, baixar so com sim explicito
# (2 cliques com tamanho, um por vez). Comando
# local Conversa/Telegram do dono: 'testa a voz',
# 'testa outra voz', 'voz mais grave', 'voz mais
# calma', 'usa essa voz' (parafrases/typos, sem
# cerebro; aprovado barrado, estranho silencio).
# (2) papel vivo conjunto so (relato dele: 'Papel
# azul sumiu, botoes ficaram'): vigia reergue a
# visual com backoff ou esconde os botoes junto e
# confessa (Diario 1x/episodio); pausa/governador
# esconde/restaura as duas; 'recarrega o papel'/
# 'papel sumiu' recria as duas do zero. Cabecalho
# com a versao certa: o atualizador le daqui.
# v7.6.7 (pedido do Senhor, imagem estilo JARVIS OS:
# papel de parede sendo o Ultron, com botoes reais,
# area de trabalho normal — arrastar, menus e clique
# direito do sistema): PAPEL VIVO atras de tudo
# (papel_vivo.py estado/comando, papel_vivo_tela.py
# janelas, papel_vivo_varredura.py descoberta).
# Visual tipo desktop click-through total + janela
# transparente de botoes com mascara de input so nos
# ativos: fora deles o clique passa pro desktop.
# Config na aba Ultron, SEGUNDA PAGINA "Papel vivo"
# (interruptor Ligado/Desligado, botoes um a um da
# varredura do PC, Varrer de novo, ritmo) e por
# voz/comando local ("liga/desliga papel vivo",
# "ativa/desativa botao Casa", "varre o pc"), mesmo
# estado persistido, sincronizado na hora. Padrao
# ligado (ele pediu); desligar some sem residuo.
# Animacao barata pausa com painel aberto/imersivo/
# discreto/governador — olhos sempre primeiro, pilula
# v7.6.6 intacta. Cabecalho com a versao certa: o
# atualizador le daqui.
# v7.6.6 (print do Senhor 12:37, "pilula bugada":
# barra larga e fina, vazia/preta, contorno verde;
# abrir/fechar o painel voltava ao normal — repaint
# inicial): a janela nascia 840x36 mesmo recolhida e
# os filhos da pilula so ganhavam geometria certa no
# primeiro layout apos o show; no Cinnamon o primeiro
# paint saia com geometria velha (conteudo fora da
# pilula) e o dedup de texto nao repintava. Agora a
# janela recolhida tem o tamanho da pilula (220/360x36,
# fixa), o layout e ativado e a geometria assentada
# ANTES do primeiro show, e o primeiro paint e forcado
# (show/autostart/update/reinicio/stand-by/discreto/
# troca de tela) sem precisar abrir/fechar. Recolher
# nao achata mais a janela na hora (era a barra larga
# fina com o painel cortado): ela encolhe so quando a
# animacao assenta, com timer de seguranca que assenta
# a geometria mesmo se a animacao travar. showEvent
# duplicado (o de reclamp nunca rodava) virou um so.
# Cabecalho com a versao certa: o atualizador le daqui.
# v7.6.5 (pedido do Senhor): agente pessoal com
# confirmacao (ideia @wilmacedo.ai com credito,
# skills-exemplo/agente-pessoal): resumo e-mail+
# calendario so dele/com acesso real, WhatsApp so
# com contato+texto confirmados ('posso mandar?'),
# globo so fonte publica/legal, permissao por area
# em Configuracoes > Agente. Confirmado executa e
# registra no Diario so metadado; recusado nao faz
# nada. Cabecalho com a versao certa: o
# atualizador le daqui.
# v7.6.4 (pedido do Senhor): biblioteca offline
# modular no PC principal (ideia surrupiada com
# credito do NOMAD, skills-exemplo/biblioteca-
# offline): Configuracoes > Biblioteca com
# interruptor por modulo, tamanho antes de
# baixar, aprovacao dele por pacote (sim na
# Conversa/Telegram ou 2o clique na tela),
# essencial ligado e resto desligado. Baixar
# confirmado roda em thread; recusa nao baixa
# nada; Diario so do que aconteceu. Cabecalho
# com a versao certa: atualizador le daqui.
# v7.6.3 (madrugada: Carlos dormindo sozinho em luz
# baixa virou "Yasmin" 05:20 e 05:34 no Telegram):
# Yasmin/nome so com certeza alta (limiar estrito +
# penalidade de luz + qualidade + quadros
# consistentes, rosto.py/tema_cor.py), saudacao rosa
# 1x por episodio com piso de 30 min, foto+legenda do
# reconhecimento confirmado no correio (1 por
# episodio, 5 mais novas ficam; Telegram nao apaga).
# Presenca/movimento v7.6.2 intactos (mosca nao e
# pessoa), olhos sempre ligados, so 'dorme' fecha.
# Cabecalho com a versao certa: atualizador le daqui.
# v7.5.9 (Senhor deitado em luz baixa, /foto sem
# ver gente; "Faca algo a mais pra reconhecer que
# tem gente"): fusao de sinais fracos de presenca
# (presenca_fraca.py + olhos.py + Haar girado fraco
# no rosto.py) confirma pessoa SEM NOME na cama —
# respiracao localizada, cama diferente da vazia
# aprendida no claro, silhueta deitada, borda.
# Legenda diz "Vejo uma pessoa na cama, Senhor.
# Nao reconheci o rosto."; sinal fraco sem
# confirmar confessa sem negar a pessoa. Cabecalho
# com a versao certa: o atualizador le a versao
# daqui.
# v7.5.8 (prints do Senhor 02:26/02:27): 'Manda a
# foto pro correio' posta a foto mais recente dos
# olhos COM a legenda no correio (foto_correio +
# correio.postar_foto, thread, 5 mais novas ficam,
# so-do-dono) em vez de responder carta antiga; e
# areas do quarto ensinaveis (cama/porta/PC/mesa/
# janela) com legenda dizendo onde viu a pessoa
# sem nome em luz baixa. Cabecalho com a versao
# certa: o atualizador le a versao daqui.
# v7.5.7 (foto dele deitado na cama, luz baixa,
# 'Nao vejo ninguem' com ele visivel): presenca de
# corpo inteiro em luz baixa/deitado no software
# (rosto.py realca so pra analise e gira o Haar,
# blob deitado conta, persistencia sem oscilar,
# legenda honesta sem inventar nome/ninguem em
# pouca luz) e 'estou na cama'/'to deitado' local
# sem cerebro ensinando a regiao da cama.
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.5.6 (pedido do Senhor): /atualizar e o
# PRIMEIRO comando do menu do bot (e da /ajuda
# dele; alias /update) e dispara este mesmo
# fluxo de autoatualizacao em thread, sem
# cerebro, so-do-dono. Gravacao/vigia/video ao
# vivo em uso: nao atualizo no meio — confesso
# curto que adiei pro proximo ciclo (regra do
# tick do correio). Desfechos curtos, Senhor.
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.5.5: 'abre o youtube na tv' abre na TV pelo
# ADB (thread, confirmado lendo o app em foco;
# o pedido dele e a confirmacao) e print do
# PC/TV (thread: Telegram dele + correio pra
# Muse, temporario apagado, nada apagado no
# Telegram). Os dois so-do-dono: tipos novos
# fora da lista segura do aprovado.
# v7.5.4: BOT PRIVADO no Telegram (telegram_privado
# + telegram_bot): dono pareado continua dono;
# estranho em silencio total, so gera 1 pedido de
# aprovacao pro dono (Telegram + Conversa, anti-
# spam); so o dono aprova/recusa/revoga, local sem
# cerebro, na Conversa e no Telegram dele. Aprovado
# usa comando local simples, resposta no chat dele,
# sem cerebro/memoria, sem foto/video/presenca, sem
# segredo/cofre, sem apagar/desligar/dorme e sem
# confirmar nem consumir pendencia do dono (segunda
# trava aqui, alem da do telegram_bot). Olhos sempre
# ligados: so "dorme" do dono fecha.
# v7.5.3 (frase exata dele, Telegram): 'Me mostre
# seus olhos ao vivo' caia no cerebro morto; agora
# liga o video em trechos local (video_telegram),
# Conversa+Telegram, sem cerebro. Cabecalho com a
# versao certa: o atualizador le a versao daqui.
# v7.5.2 (bug real + pedido do Senhor): TV Philips
# ligada e pareada, Vol + dizia 'nao confirmou,
# standby profundo' — era comando ADB sem reconectar
# antes e sem ler o efeito (tv.py: connect IP:porta
# guardada, comando, leitura de volta; falha honesta
# sem inventar standby). E o Ultron passa a enxergar
# os proprios erros: relatorio curto e sanitizado pra
# Muse no correio (log_reinicio estendido: TV,
# camera, cerebro, atualizacao recusada, excecao de
# tela; 1 por episodio, pendente sem rede, Diario).
# E 'o que esta conectado?' + 'me mostre a webcam'/
# 'o que voce esta vendo' viram comando local sem
# cerebro (casa_ha/presenca_casa), Conversa/Telegram.
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.5.1 (print do Senhor): Home Assistant sem
# porta digitada tenta 80 e 8123 e guarda a que
# responder (casa_ha.py) — era a porta forcada
# 8123 que impedia conectar no HA dele (porta 80).
# v7.4.9 (pedido do Senhor): video ao vivo da webcam
# no Telegram so sob pedido — trechos curtos seguidos
# (Bot API nao tem live pro chat do bot), indicador
# visivel HUD/Conversa/pilula, parar na hora, tempo
# maximo com aviso, Diario honesto sem gravar video.
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.4.8 (prints Telegram 21:16/22:07, ele na rua):
# foto pedida com a previa ativa sai do ultimo
# quadro de quem captura (olhos.py) — nunca mais
# "camera ocupada com a preview"; stand-by sem spam
# de verdade (dedup persistido relido a cada aviso,
# por chave E texto, piscada <2 min nao rearma,
# "Voltei, Senhor." so apos stand-by sustentado).
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.4.7 (bug real, Senhor): Casa > TV Philips com
# campo do codigo Wi-Fi de 6 digitos + Parear com
# codigo (adb pair IP:porta codigo, depois connect;
# codigo nunca guardado). Cabecalho com a versao
# certa: o atualizador le a versao daqui.
# v7.4.6 (prints Telegram 20:44-20:46 + pedidos do
# Senhor): "Sou eu" em reply a foto de rosto
# desconhecido e local instantaneo (contexto do
# reply viaja do Telegram ao roteador, antes de
# pendencia/multi-pedido/cerebro); foto pedida sai
# do ultimo quadro dos olhos abertos; olhos E
# previa religam sozinhos ao reiniciar/atualizar
# (so "dorme"/ordem explicita mantem fechado, com
# backoff curto e aviso 1x se a camera falhar);
# Casa visivel no menu principal (Home Assistant:
# token mascarado, conexao, o que ta ligado).
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.4.5: segredo colado na Conversa vai pro cofre
# mascarado (nunca cerebro/eco), vozes so em
# portugues com baixar/desinstalar, Whisper local
# opcional, pilula inteira na area util, abertura
# mais rapida e frases curtas. Cabecalho com a
# versao certa: o atualizador le a versao daqui.
# v7.4.4 (print Telegram 20:15: "Sou eu" caiu no
# cerebro morto): identificacao dita por ele ("Sou
# eu", "e a Yasmin/minha filha", "e a Leila/minha
# mae", "e o fulano") e comando local instantaneo
# Conversa+Telegram, com fail-safe aqui tambem:
# presenca marcada, episodio sem nome fecha sem
# spam, amostra nova com rosto visivel bom, Yasmin
# identificada por ele fica rosa/roxo (regra dela),
# resposta curta com "Senhor", Diario honesto.
# Cabecalho com a versao certa: o atualizador le
# a versao daqui.
# v7.4.3: anti-spam de presenca (1 aviso por episodio,
# reconhecimento silencioso, quem entrou no Telegram),
# "Tire uma foto" nunca cai no cerebro (fail-safe aqui
# tambem) e objeto parado nao e pessoa. Cabecalho com
# a versao certa: o atualizador le a versao daqui.
# v7.4.1 (prints Telegram): contagem de pessoas e
# correcao do rotulo do rosto locais; correcao limpa
# a identidade atual e vai pro Diario honesto.
# v7.3.9 (print Telegram): afirmacao de presenca e
# foto pedida locais; foto vai pro Telegram pareado
# em thread, legenda honesta, sem fingir foto.
# v7.3.8 (prints): falso "saiu do quarto" sentado
# digitando, correcao/pergunta de presenca locais
# (Telegram tambem), "Pensando" sem contagem com teto
# curto, Piper ja instalado reconhecido.
# v7.3.7 (prints do Carlos): Yasmin so com certeza
# alta (confianca + leituras distintas; na duvida, cor
# dele — rotulo de rosto fraco virou sem nome na
# v7.4.1), correcao "nao sou yasmin sou o Duda" local
# voltando pra cor dele na hora e aprendendo, cerebro
# morto em frase curta e "reinicia o home assistant"
# com o "sim" dele + verificacao da volta.
# v7.3.6: entrou/saiu do quarto basico na Conversa +
# Telegram (presenca_casa) e stand-by sem spam (dedup
# persistido, hover na pilula nao rearma o aviso).
# v7.3.5 (pedidos do Carlos): mapa da familia (pai/mae
# chegando/saindo de casa e do trabalho, lugares e
# rotina aprendidos com confirmacao, pessoa nova entra
# no aprendizado) + olhos avisando entrada/saida,
# desconhecido com foto, "to te vendo" e sono pelo
# escuro (luz fraca de TV nao e sono). Avisos SO no
# Telegram dele por enquanto: nada de acender luz/TV
# sozinho. Google Maps abre no navegador dele (login
# so la); leitura de verdade pelo servidor da casa.
# v7.3.4 (pedido do Carlos: robozinho verde escolhido,
# "coloque pra personalizar ele tbm e gostaria que ele
# reconhecesse minha filha e ficasse rosa ela gosta de
# rosa e roxo"): icone robozinho em tudo (janela/app,
# area de trabalho, menu, autostart — variante
# recolorida por cor), cor do robozinho/tema
# personalizavel (Verde padrao/Rosa/Roxo/Azul/
# Vermelho/Dourado) em Configuracoes > Personalizar e
# no chat local, aplicando na hora e persistindo;
# Yasmin reconhecida pelo rosto -> rosa/roxo + nome,
# Carlos/ninguem -> cor dele, com histerese anti-pisca
# e interruptor (tema_cor.py). Sem reconhecimento
# confirmado nao inventa presenca; nenhuma foto nova;
# Modo Vigia continua manual.
# v7.3.3 (pedido do Carlos: "faca ele manter a conversa
# diariamente ou eu mandar limpar a conversa"): conversa
# persistida por dia em conversas/ (conversa_diaria.py) —
# reinicio/atualizacao dentro do dia mantem tudo e reabre
# onde estava (rolagem guardada); meia-noite limpa so a
# tela (virada detectada com ele aberto, timer de 30 s),
# dia anterior guardado e acessivel (botoes Ontem/Hoje,
# "mostra a conversa de ontem"); resumo/fatos do dia
# entram na memoria/galaxia antes da tela limpar, nada
# se perde; limpar manual (botao Limpar ou "limpa a
# conversa") so com confirmacao dele e nunca apaga
# memoria aprendida; segredo mascarado antes de gravar.
# v7.3.2 (base v7.3.1) segue abaixo.
# v7.3.2: acordar com o PC de verdade (defeito: PC
# reiniciou e ele nao acordou sozinho). Causa: nada
# garantia/validava o autostart, a janela nascia sem
# esperar a sessao grafica e o vigia desistia em ~2 min
# sem log do erro. Agora: autostart validado/reparado
# a cada abertura (acordar_pc.py, respeita desligado
# de proposito), atraso de 8 s + espera ativa pela tela
# antes do PyQt no boot, log de abertura legivel
# (ultron-abertura.log) + erro da janela em
# ultron-janela.log, vigia com 8 reaberturas e Diario
# honesto de queda/volta, comando "voce acorda sozinho
# quando o PC liga?" e botao "Acordar com o PC" na tela
# Ultron conferindo o efeito relendo o disco. Pilula
# nao espera rede/HA/cerebro: pesado segue em thread.
# v7.3.1: casa viva — Home Assistant de verdade
# (192.168.2.114): entidades/estado real, TV Philips/
# Roku/Samsung controlada e conferida, comandos locais
# "liga a tv"/"o que ta ligado em casa?", dispositivo
# novo avisado uma vez, cache em segundo plano sem
# travar a tela. Token so no cofre, nunca no chat.
# v7.2.9: copiar comando e ele usar no terminal —
# clipboard reconhece comando (oferece rodar com
# explicacao/risco, nunca traduzir), so roda com o
# sim dele, saida resumida na Conversa; anti-spam
# das ofertas repetidas (comando_copiado.py).
# v7.2.8: caixa de areia leve pra skills, Musica com
# volume/faixa verificados, mini navegador (tela 17,
# motor preguiçoso, sem login).
# v7.2.7: instalacao com progresso honesto na Conversa
# (baixando com tamanho real/instalando/verificando, em
# thread, sem travar a tela) pro "preciso instalar o
# ventoy" e companhia; programa do GitHub oficial nao
# promete janela de senha.
# v7.2.6 (Carlos: cerebro no automatico, ele nao escolhe
# modelo; ideias do OpenJarvis de Stanford com credito,
# sem copiar codigo/instalar projeto): automatico padrao
# local-primeiro com selo e forcar opcional, qwen3.5:4b
# recomendado + leve de reserva trocando por RAM/pressa,
# limite troca sem travar, sensivel nunca cerebro de
# teste, senha/chave nunca cerebro nenhum (barra antes
# do balao), nuvem so resumo autorizado sem sensivel,
# tela Cerebros simples, instalacao local em um passo e
# acordar com duas palmas DESLIGADO por padrao com
# indicador visivel de microfone (palmas.py).
# v7.2.5 (espirito Stanford/OpenJarvis, do jeito do
# Carlos: estrutura local pra aprender mais): cerebro
# local quantizado com instalacao guiada (tamanho antes
# do sim, remocao, medicao honesta no Diario, reducao
# automatica se lento — cerebro_local.py + pagina Local
# em Configuracoes > Cerebro); sede total reforcada com
# janela por intensidade/silencio e revisao do local;
# tela Caderno (16) com estudo de hoje/fonte/lacuna/
# quiz; roteamento simples/privado/offline -> local,
# dificil -> nuvem, selo na Conversa dizendo onde
# rodou, sensivel nunca pra cerebro de teste; WhatsApp
# como estrutura honesta na tela Celular (regras +
# confirmacao, sem fingir conexao real).
# v7.2.4 (escolha do Carlos): importador de skills com
# seguranca, DENTRO da tela Habilidades (secao "Skills
# aprendidas", sem tela/menu novos): solta zip ou cola link
# do GitHub, previa antes de instalar, script em quarentena
# so roda com aprovacao explicita, 3 skills de exemplo
# prontas (leis do Brasil com fonte oficial, auditoria
# Wi-Fi defensiva, rotina da manha). Skill ligada entra no
# contexto do Brain so quando o assunto bate, com teto.
# Ver skills_importador.py / skills_tela.py.
# v7.2.3 (pergunta do Carlos: "cliquei em reiniciar
# e ele nao parece ter reiniciado; as vezes algumas
# coisas so mudam quando eu reinicio ele ou ele ja
# mexe no visual dele sem precisar reiniciar?"):
# (1) Reiniciar de verdade E visivel: avisa antes na
# Conversa, lanca a instancia nova em thread (a tela
# nao trava mais esperando ela subir), botao vira
# "Reiniciando...", e a instancia nova volta como
# estava (expandida/na tela) avisando na Conversa +
# Telegram que reiniciou, com a versao. Falhou:
# confessa o motivo e continua aberto. Stand-by/
# vigia de queda intactos (codigo 74 + marcador).
# (2) Visual muda NA HORA em todo controle: fonte,
# tamanho, cor, Aurora, letreiro, Personalizar
# (corpo/visor/olhos/formato/carinha Robozinho/
# gorro/nome/tratamento), modo mouse/clique, tempos
# e posicao aplicam no clique e ja persistem —
# Salvar virou confirmacao. Bug junto: modo
# "clicando" era salvo mas a abertura so aceitava
# "clique" e voltava pra mouse; agora aceita os
# dois e normaliza. Tudo sobrevive a reinicio e
# atualizacao (memoria_ultron.json intocado pelo
# atualizador).
# v7.2.2 (ideia do Carlos): sensores ESP32 + reed switch
# (portao/porta/geladeira) na tela Casa > Sensores — servidor
# HTTP local com token (sensores_casa.py), aviso Conversa +
# Telegram, repeticao se ficar aberto, sensor sumiu/voltou,
# silencio com critico furando, chegada conhecida acalmando a
# abertura. Firmware em sensores-esp32/ + botao na tela.
# v7.2.1 (ordem do Carlos): auditoria Wi-Fi defensiva na
# tela Casa (auditoria_wifi/auditoria_wifi_tela) + chat em
# thread aqui — so rede marcada e confirmada, vizinha so
# contexto, ataque recusado no comandos.py, wifit3 so o
# externo oficial dele com aviso.
# v7.1.9 (print do Carlos durante atualizacao do PC):
# "Ultron voce ta ai?" nao vai mais pro cerebro no meio
# da tarefa. Presenca responde local, em personagem e
# com o estado real do trabalho; a frase generica do
# print ("O Ultron esta aqui. Nao precise me ligar. Meu
# objetivo e ajudar Carlos.") e parentes sao barrados
# na rede de seguranca (personalidade.py), sem apagar
# conteudo real que acompanhe a frase. Mesmo pacote:
# Flatpak contado por ref completa (5 x 6 do print),
# instalacao de verdade ou falha confessada com
# reconferencia apt+Flatpak, atualizacao comum
# automatica quando aparece (sem pedir sim; reinicio
# nunca sozinho) e olhos visiveis na area de trabalho
# (pilula/Diario, janela sensivel mascarada).
# v7.1.8 (ordem do Carlos: "pegue tudo e melhore"):
# rotinas por palavra-gatilho (rotinas_gatilho/rotinas_tela,
# tela 14), modo discreto com atalho global Ctrl+Alt+U
# (modo_discreto.py), "como ta meu PC?" com nota e numeros
# reais (saude_pc.py), briefing pelo correio conferido
# (briefing.py ja existia), reservas NVIDIA/OpenRouter no
# Brain com filtro de dado sensivel (provedor_openai.py),
# gerar pagina/script em ~/Ultron-criacoes so executando
# com o sim (criacoes.py) e secao Casa pronta pro Home
# Assistant (casa_ha/casa_tela, tela 15). Tudo que existia
# continua: stand-by sempre vivo, Vigia manual, Jornal do
# Dia, voz Piper desligada, updater com rollback.
# v7.1.7 (regra nova do Carlos, opcao 1 + precisao
# dele): fechar, querendo ou sem querer, NUNCA fecha
# de verdade — o painel some e ele fica em segundo
# plano/stand-by na pilula, vivo: respondendo
# Telegram, percebendo (Modo Vivo) e vigiando o que
# ja estava ligado (Modo Vigia da camera continua
# so manual, nao liga sozinho). Clicar na pilula
# traz o painel de volta. Se o processo morrer ou
# for encerrado por fora, o vigia reabre em segundos
# avisando na Conversa e no Telegram. SO "dorme"/
# "fecha de verdade" explicito (Conversa/Telegram
# ou confirmar no dialogo do mordomo) pausa de
# verdade, ate abrir de novo. Mordomo ofendido
# continua: fechamentos repetidos, carinha brava,
# trava de 60 s.
# v7.1.6 (print + pedido do Carlos): (1) "tudo que
# aprender cooloque na sua memoria pra nao esquecer de
# nada" vira regra aprendida de guardar (nunca apagar;
# apagar so explicito) — regras_aprendidas.py/memoria.py.
# (2) Carinha Robozinho animada como opcao (Configuracoes
# > Personalizar > Carinha): rostinho arredondado escuro,
# olhos em arco, anteninhas dos lados mexendo, pisca,
# olha pros lados, expressao pelo humor — leve, ritmo
# pelo perfil do governador (ultron.py/personalizar.py).
# v7.1.5 (Carlos testou a v7.1.4 no PC real e
# Noticias AINDA fechava ao clicar; pediu de outra
# maneira, mais simples): a tela Noticias foi
# refeita simples e robusta em noticias_tela.py —
# sem showEvent proprio (ao_entrar roda uma vez,
# pelo trocar_tela daqui), sem rede/feed/gosto ao
# abrir (so manchete ja em memoria ou no cache),
# sem colunas/filetes/serifada/hover, linhas fixas
# criadas uma vez (abrir so troca texto), erro
# vira texto na propria tela. Manchete ja lida
# fica cinza e persiste (noticias_lidas.json,
# protegido no atualizador). O resto do programa
# nao mudou: letreiro, busca em segundo plano,
# comentar na Conversa e blindagens da v7.1.4
# seguem como estavam.
# v7.1.4 (defeito + duas ideias do Carlos): (1) clicar
# em Notificacoes/Noticias fechava o Ultron — excecao
# no showEvent da tela escapava do clique no menu e o
# PyQt5 abortava o programa. Agora erro em qualquer
# tela vira aviso na Conversa, nunca fechamento
# (trocar_tela protegida, AplicacaoUltron.notify como
# rede final, dado local saneado no letreiro).
# (2) Vigia de queda (vigia_queda.py): caiu sozinho,
# reabre sozinho avisando na Conversa que voltou, com
# limite de tentativas e espera crescente; fechamento
# pedido pelo Carlos fecha de verdade, sem
# ressuscitar. (3) Mordomo ofendido (fechamentos.py):
# fechou 3x seguidas em 15 min, a proxima abertura
# vem de cara brava e "trava" o fechamento por 60 s
# — com saidas claras sempre: esperar, "por favor,
# fecha" na Conversa ou confirmar "Fechar de verdade".
# Nunca prende o Carlos de verdade.
# v7.1.3 (tres pedidos do Carlos): (1) print da tela
# Celular com erro 409 cru em ingles — uma instancia
# so escuta o bot (trava em telegram_bot.py), tropeco
# so enquanto acontece e em portugues simples, tela
# Celular com cartao de estado claro; (2) manchete do
# letreiro clicavel: clicar na pilula mostrando uma
# manchete abre a materia no navegador (no modo mouse,
# 1 s de graca pra clicar antes do painel abrir) e
# "abre essa noticia" na Conversa abre a ultima
# mostrada; (3) a tela que era "Em breve"
# (Notificacoes) virou Noticias: manchetes com fonte
# e hora, jornal velho limpo, 4 por pagina sem
# rolagem. Clicar numa noticia leva pra Conversa:
# resumo curto com o cerebro, sem inventar fato alem
# da manchete/fonte, e pergunta se le em voz alta
# (Piper) ou abre no navegador — "le"/"abre" executa.
# (Clique na pilula e "abre essa noticia" continuam
# abrindo direto, como pedido antes.)
# v7.1.2 (print do Telegram do Carlos): "Chegou sua
# nova versao se atualize" atualiza o PROPRIO Ultron:
# acao atualizar_ultron em thread (Downloads + pasta
# do correio, valida, instala pelo atualizador),
# reinicio robusto avisando antes e, ao abrir a
# versao nova, aviso na Conversa e resposta no
# Telegram se o pedido veio de la (marcador guarda
# a origem). "Atualiza o pc" continua o sistema.
# v7.1.1 (prints do Carlos): pasta "Outros" criada na area
# de trabalho — pergunta sobre o que ele fez/criou e
# correcao "ta escrito Outros" respondidas do Diario+disco
# (respostas_locais/comandos), sem cerebro inventando nome;
# organizar anuncia na hora o que criou e por que, e
# "desfaz isso" desfaz a ultima organizacao.
# v6.9.9: ele se reconhece na rede (proprio PC, todas as
# interfaces, "este computador, onde eu moro"; nomear pelo
# chat grava rede+memoria) e sede de sabedoria diaria com
# o freio da Muse (sabedoria.py; acao aprender_sabedoria
# em thread aqui).
# v6.9.8: pilula borrada/glitchada (foto do Carlos ao
# chegar em casa: texto ilegivel, desenho acumulado por
# cima de si mesmo). Causa raiz: janela translucida
# (WA_TranslucentBackground) nao apaga a regiao antes de
# repintar; a pilula trocava o texto do letreiro (v6.9.6,
# a cada 6 s, rotulo centrado mudando de largura/posicao)
# e a Aurora repintava a borda (a cada 600 ms) por cima
# dos pixels velhos, sem limpar — glifo e franja do
# antialiasing acumulavam, pior apos o monitor dormir/
# acordar (superficie velha do compositor). Correcao na
# raiz: paintEvent da janela e da moldura limpa a regiao
# pra transparente (CompositionMode_Source) antes do
# desenho; troca de texto da pilula forca repintura
# completa limpa (e nao repinta se nada mudou); Aurora
# so troca a borda, sem reaplicar aparencia inteira nem
# geometria a cada pulso; repintura completa ao voltar
# a ficar visivel/ativa (despertar do monitor/suspensao)
# e de seguranca a cada 60 s. Ver LEIA-ME v6.9.8.
# v6.9.7: voz leve com Piper (voz_piper.py +
# config_voz.py): ele escolheu Piper em vez da clonagem
# pesada do VoiceStudio. Voz DESLIGADA de fabrica, so
# fala se ele ligar (Configuracoes > Voz ou 'pode
# falar'); 'cala a boca' silencia e desliga na hora.
# Binario+voz pt-BR nao vao no zip: download oficial so
# com o clique dele, pra pasta voz/ (sem sudo, sem
# instalar no sistema). Fala respostas da Conversa e o
# briefing da manha, frase por frase em thread, sem
# travar a tela; segredo/markdown/emoji/link nunca sao
# falados. Sem Piper, segue por escrito avisando.
# v6.9.6: letreiro de clima e noticias na pilula
# (letreiro.py, ideia do reel do Kobi).
# v6.9.5: tela Celular de verdade — bot do Telegram
# (telegram_bot.py stdlib, long polling leve;
# celular_tela.py): token so no campo mascarado,
# guardado local 600, nunca em chat/Diario/correio/
# log; pareamento por codigo da tela, depois so o
# chat_id do Carlos manda (estranho = silencio).
# Mensagem do Telegram entra pelo MESMO caminho da
# Conversa (enviar_mensagem origem='telegram':
# comandos locais, acao pendente e cerebro iguais)
# e a resposta volta pro Telegram (turno capturado
# em enviar_resposta_sistema/adicionar_mensagem_
# ultron/receber_resposta_ia e nas threads de acao).
# Avisos: desconhecido no Modo Vigia = urgente
# (fura a madrugada); atualizacao do PC pronta =
# aviso nao urgente (espera a manha), com
# interruptor na tela Celular. Junto: backup de
# atualizacao mantem so o da versao anterior
# (atualizador.limpar_backups_antigos, tambem na
# abertura). Celular saiu do 'Em breve' do menu.
# v6.9.4 (print do Carlos): visual Aurora salvo nao
# ficava ativo ao reiniciar — a moldura nascia com o
# estilo classico fixo e aplicar_aparencia() nunca era
# chamada na abertura (o valor estava salvo, so nao era
# aplicado; idem cor do entalho). Agora a abertura
# aplica visual/cor/posicao salvos, escolher visual/cor/
# modo ja aplica e persiste na hora, e salvar mescla
# com o arquivo atual (nada velho sobrescreve ajuste).
# Junto: frase introdutoria vazia do cerebro ("Aqui
# esta o que eu posso fazer com o Ultron.") barrada na
# ultima linha de defesa (personalidade.eh_frase_vazia).
# v6.9.3: os dois defeitos dos prints (frase "parece
# ter novas atualizacoes atualize que vou reiniciar"
# reconhecida como atualizacao do PC; progresso sem
# repetir o mesmo numero; papo generico de atendente
# barrado tambem na ultima linha de defesa, robo
# incluso) + roadmap: HUD de presenca JARVIS e selo
# "rodando local / cerebro na nuvem" no Inicio (e
# selo curto na pilula), briefing pelo correio e
# autoatualizacao pelo correio (modo_vivo/briefing/
# atualizador), primeiro uso guiado uma vez so.
# v6.9.2: 'atualiza o pc' confere pendentes, conta, pede
# o sim e instala em thread com progresso (atualizacao_pc
# + modo_vivo; senha guardada via sudo -S ou pkexec, ver
# senha_cofre/config_senha). Modo imersivo SAIU do menu a
# pedido do Carlos (achou que nao tem nada de melhor): o
# codigo (imersivo.py + tela cheia) fica guardado e o
# indice 6 continua no stack pra nao quebrar nada, mas
# nao ha mais caminho de navegacao pra ele.
# v6.9.1: percepcao de tela + clipboard inteligente
# (percepcao_tela.py, no Modo Vivo): sabe programa/janela
# em foco na leitura leve que ja existia, comenta como
# mordomo com anti-spam, titulo sensivel mascarado e
# nunca registrado; imagem da tela SO quando o Carlos
# pede ('o que voce ta vendo?'), temporario apagado apos
# o uso, visao pelo Gemini quando ha chave (sem chave,
# descreve a janela e diz honestamente). Clipboard via
# QClipboard: texto comum vira oferta traduzir/resumir/
# corrigir/explicar, segredo ignorado por completo.
# Interruptores proprios no Diario e no chat; pilula
# mostra o indicador de olhos da tela. Ver LEIA-ME.
# v6.8.9: modo imersivo fullscreen de verdade (print do
# Carlos: metade de baixo mostrava a area de trabalho e a
# barra). Causa: expandir() trava a altura da JANELA em
# 540 px (setFixedHeight) e ninguem destravava -- o
# showFullScreen batia no teto de 540. Agora entrar no
# imersivo solta min/max da janela e da moldura, troca
# Tool por Window+WindowStaysOnTopHint+Frameless, desliga
# o fundo transparente, aplica a geometria do monitor
# inteiro (geometry(), nao availableGeometry: cobre a
# barra do Cinnamon) e CONFERE a geometria depois
# (0/150/400 ms), reaplicando setGeometry se o gerenciador
# de janelas encolher. Sair (Esc/botao) restaura flags,
# transparencia e o painel 840x540 na posicao anterior.
# v6.8.8: GPU diagnosticada de verdade no Meu PC (nvidia-smi,
# nvtop, nouveau/sysfs; sem leitura explica o porque e oferece
# instalar a ferramenta pelo instalador) e grade de atalhos de
# baixo removida da tela a pedido do Carlos (funcoes ficam).
# v6.8.7: monitor completo na tela Meu PC (sensores_pc.py):
# sparkline andando em cada barra (ultimos minutos),
# temperaturas CPU/GPU/disco com alerta uma vez so na
# Conversa + Diario (sem leitura honesto), quem ta pesando
# (top processos) e rede ao vivo. Leve, sem rolagem nova.
# v6.8.6: tela Meu PC com barras de CPU, Memoria,
# GPU (nvidia-smi; sem leitura, honesto) e Disco.
# v6.8.5: 'conecte o s23' age de verdade (kdeconnect-cli:
# lista, pede pareamento, conta estado conferido; nunca
# finge conexao) e robo generico barrado na personalidade.
# v6.8.4: ele instala ferramenta que falta sozinho
# (instalador.py: catalogo fechado da casa, pkexec com a
# janela de senha do sistema pro Carlos aprovar, senha
# nunca no chat; fora do catalogo so apos "sim, instala")
# e descobre aparelho na rede (descoberta_rede.py mDNS/
# SSDP: ar-condicionado/TV/celular/PC identificados e
# nomeados, app do fabricante vira pedido pra Muse).
# Proposta dele e suave: outra mensagem nao e engolida.
# v6.8.3: recado pra Muse tolera "uma mensagem pro musa"
# (print do Carlos) e erros de digitacao — ver correio.py.
# v6.8.2: saudacao de abertura em personagem de mordomo,
# filtrada pela rede de seguranca (personalidade.
# saudacao_abertura) — o texto fixo antigo ("Eu sou o
# Ultron. Como posso ajudar voce hoje?") escapava do
# filtro. Recado pra Muse nao e dividido pelo multi-pedido
# (senao mandava duas vezes).
# v6.8.1: numeracao nova do Carlos (ultimo numero so ate 9:
# depois da v6.7.16 vem a v6.8.1). Fim do spam do autoajuste
# (governador semeado + trava persistida de anuncio, ver
# hardware.py/modo_vivo.py); instrucao de vida do Carlos vira
# regra aprendida na hora com confirmacao de mordomo (ver
# regras_aprendidas.py); papo generico de "monitor" barrado
# na rede de seguranca e na ultima linha de defesa daqui.
# v6.7.16: brilho local de verdade (backlight real >
# brightnessctl > xrandr) com conferencia; pedido de acao
# nunca vira status generico. Base v6.7.15: caixa de correio Muse<->Ultron no Dropbox
# (correio.py via rclone remoto "Dropbox", so copy sem
# apagar nada): carta nova avisa na Conversa, diario e
# pedidos sobem sozinhos, conferencia ao acordar e 1x/dia.
# v6.7.14: ele conhece os componentes do PC (tela Meu PC +
# conhecimento), mede a conexao e se vira sozinho pra ficar
# leve (governador de hardware no Modo Vivo: perfil, pressao,
# nuvem/local, degradacao e recuperacao gradual). Papel de
# parede corrigido de verdade (copia otimizada, esquemas
# Cinnamon+GNOME, "ficou preto" com alternativa/restauracao).
# Voz continua desligada; caminho futuro e o mais leve
# (nuvem com conexao boa, modelo pequeno local de reserva).
# v6.7.13: conversa do dia registrada localmente
# (conversa_dia.json, teto, sem documento) pra reflexao
# noturna ler; acao reflexao roda em thread como a
# autoevolucao. Presenca de mordomo vem da personalidade.
# v6.7.11: presenca viva — pilula mostra humor, energia e
# olhos abertos/fechados; avatar muda expressao/cor com o
# humor; papel de parede por humor e olhos pela webcam
# (percepcao, nao gravacao) no Modo Vivo.
# v6.7.10: Nucleo Ultron de verdade na Memoria (achavel
# por 'nucleo'/'ultron', ninguem desconectado do centro).
# v6.7.8: reinicio a prova do OpenCV do pip (cv2 contaminava
# QT_PLUGIN_PATH e a filha abortava com codigo -6): ambiente
# saneado ANTES do PyQt/QApplication em qualquer abertura,
# filha com handshake de subida + retry com ambiente limpo e
# erro do log na Conversa ("mostra o erro do reinicio").
# Estado restaurado no reinicio (webcam/preview, gravacao
# manual, Modo Vivo) com aprendizado de religada manual —
# Modo Vigia fica MANUAL: volta desligado, so avisa.
# Vigia: conhecido sem foto/alerta (diario silencioso);
# desconhecido em rajada de fotos nitidas + melhoradas.
# Cadastrar pessoa por foto (tela Protecao ou "esse e meu
# pai" pela foto do desconhecido).
# v6.7.7: juntar nos da memoria pelo chat/editor atualiza o
# grafo na hora (recarregar com selecao, sem sair e voltar).
# Autoevolucao no Modo Vivo (3 ideias, catalogo fechado, ideia
# de codigo guardada) e desempenho medido: abertura/troca de
# tela registradas, telas pesadas (grafo, mapa, camera,
# configuracoes, diario) so carregam quando abrem.
# v6.7.6: memoria editavel (no clicavel com nome/nota/tipo/
# relacoes nomeadas), aprender da conversa, busca BM25 com
# core curto (nuvem nao recebe mais o JSON inteiro). O
# atualizador por zip saiu da tela Habitos e foi pra tela
# Ultron -- o item de menu "Entalho" virou "Ultron" (o nome
# antigo continua valendo como alias interno de navegacao).
# Conversa ganhou barra de rolagem: e a UNICA do app (1
# QScrollArea, so na Conversa -- excecao pedida pelo Carlos
# pra rolar o dia inteiro sem mensagem antiga sumir; a
# paginacao Antigas/Recentes saiu). Nenhuma outra tela rola.
# v6.7.5: tela Organizar fora do menu/stack (Carlos achou
# baguncada) — tarefas/lembretes/notas continuam pelo chat
# ("cria uma tarefa", "me lembra", "anota"), cartoes do
# Inicio e Modo Vivo, dados intactos em organizar.json.
# Atualizador por zip na tela Habitos (atualizador.py):
# manual agora, automatico opcional vigiando a Downloads
# depois; habito "Atualizar o Ultron" marcado a cada
# atualizacao. Ao voltar de uma atualizacao, avisa na
# Conversa (marcador local lido na abertura).
# v6.7.4: reiniciar de verdade (reiniciar.py). O os.execl antigo
# sumia sem voltar, principalmente pelo icone da area de
# trabalho. Agora lanca processo novo desvinculado com caminho
# absoluto, so fecha o atual depois que o novo prova que subiu
# (se falhar, continua aberto e avisa na Conversa), limpa
# threads/camera antes de sair e o filho espera o pai sair
# antes de ligar webcam/vigia/Modo Vivo. Chat "reinicia" usa o
# mesmo caminho, respondendo antes.
# v6.7.3: chat com diagnostico antes de chamar cerebro (sem
# nenhum utilizavel, avisa UMA vez com a solucao em vez de
# repetir "travei"), prompt curto pro Ollama local, failover
# detalhado com motivo e frase de reserva que varia. Pergunta
# factual (rede/diario/PC/webcam) nem chega aqui: comandos.py
# responde local, sem LLM.
# Vigia de queda (v7.1.4, ideia do Carlos): ANTES de
# importar PyQt e o resto, quem foi aberto direto vira
# o vigia leve (vigia_queda.py, so biblioteca padrao)
# via exec — ele lanca esta janela como filha e a
# reabre sozinho se ela cair OU se o Carlos fechar de
# proposito (v7.1.7), avisando na Conversa/Telegram;
# so "dorme"/"fecha de verdade" mantem fechado.
# Filha do vigia, copia sem o
# vigia ou ULTRON_SEM_VIGIA/--sem-vigia abre direto,
# como sempre. Vigia nunca impede a abertura.
if __name__ == "__main__":
    # Instancia unica (v7.8.7), ANTES do vigia e da UI:
    # abertura de fora (comando `ultron`, atalho,
    # instalador) com Ultron ja de pe acorda a janela
    # que existe e mostra a Inicio — sem segunda copia.
    # Autostart so confere (nao abre a Inicio na cara
    # dele). Filha do vigia/reinicio nao passa aqui
    # (instancia_unica.deve_checar). Falha na checagem
    # nunca impede a abertura.
    try:
        import os as _os_inst
        import sys as _sys_inst
        _pasta_inst = _os_inst.path.dirname(
            _os_inst.path.abspath(__file__))
        if _pasta_inst not in _sys_inst.path:
            _sys_inst.path.insert(0, _pasta_inst)
        import instancia_unica as _inst_unica
        if _inst_unica.deve_checar(
                _sys_inst.argv[1:], _os_inst.environ):
            if "--autostart" in _sys_inst.argv:
                if _inst_unica.existente_vivo():
                    _sys_inst.exit(0)
            elif _inst_unica.acordar_existente():
                print(_inst_unica.texto_ja_de_pe())
                _sys_inst.exit(0)
        elif _os_inst.environ.get("ULTRON_VIGIA_FILHO") \
                and not _os_inst.environ.get(
                    "ULTRON_REINICIO_PAI_PID"):
            # v7.12.7: filha de vigia duplicado nao
            # nasce se ja tem dono vivo respondendo.
            # (O vigia tambem confere antes de lancar;
            # aqui e a segunda trava.) Registro velho
            # nao segura: ping falha e limpa.
            if _inst_unica.existente_vivo():
                _sys_inst.exit(0)
    except SystemExit:
        raise
    except Exception:
        pass
    try:
        import os as _os_vigia
        import sys as _sys_vigia
        _pasta_vigia = _os_vigia.path.dirname(
            _os_vigia.path.abspath(__file__))
        _arquivo_vigia = _os_vigia.path.join(
            _pasta_vigia, "vigia_queda.py")
        if not _os_vigia.environ.get("ULTRON_VIGIA_FILHO") \
                and not _os_vigia.environ.get(
                    "ULTRON_SEM_VIGIA") \
                and "--sem-vigia" not in _sys_vigia.argv \
                and _os_vigia.path.isfile(_arquivo_vigia):
            _os_vigia.execv(
                _sys_vigia.executable,
                [_sys_vigia.executable, _arquivo_vigia]
                + list(_sys_vigia.argv[1:]))
    except Exception:
        pass
import time as _tempo_processo
_INICIO_APP = _tempo_processo.perf_counter()
import os as _os_ambiente
# v6.7.8: sanear o ambiente Qt ANTES de importar o PyQt e de
# criar o QApplication. O cv2 do pip aponta os plugins do Qt
# pra dentro dele; sem isto, qualquer abertura com o ambiente
# contaminado (reinicio, terminal) aborta com SIGABRT (-6).
try:
    import ambiente_qt as _ambiente_qt
    _ambiente_qt.sanear_ambiente_qt(_os_ambiente.environ)
    _ambiente_qt.completar_ambiente_sessao(_os_ambiente.environ)
except Exception:
    # Copia incompleta sem ambiente_qt.py: limpeza minima na
    # mao — fora variavel de plugin com caminho dentro de cv2.
    for _variavel in ("QT_QPA_PLATFORM_PLUGIN_PATH",
                      "QT_PLUGIN_PATH"):
        _valor = _os_ambiente.environ.get(_variavel) or ""
        if "cv2" in _valor.replace("\\", "/").split("/"):
            _os_ambiente.environ.pop(_variavel, None)
# v7.3.2: no boot (autostart), esperar a sessao grafica
# existir ANTES de importar o PyQt — nascer antes da tela
# abortava o QApplication e a pilula nunca aparecia.
# Abertura manual com tela pronta nao espera nada.
try:
    if "--autostart" in _os_ambiente.sys.argv or \
            not _os_ambiente.environ.get("DISPLAY"):
        import acordar_pc as _acordar_boot
        _pronta, _esperou, _motivo = \
            _acordar_boot.esperar_sessao_grafica(
                _os_ambiente.environ)
        _acordar_boot.registrar_log_abertura(
            "abrindo (%s); sessao grafica %s depois de "
            "%.0fs de espera" % (
                _acordar_boot.origem_da_abertura(
                    _os_ambiente.sys.argv[1:],
                    _os_ambiente.environ),
                "pronta" if _pronta else "NAO pronta",
                _esperou))
        _ambiente_qt.completar_ambiente_sessao(
            _os_ambiente.environ)
except Exception:
    pass
import sys
import threading
import urllib.parse
import urllib.request
import json
import os
import shutil
from datetime import date, datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QFrame, QStackedLayout,
    QTextEdit, QPlainTextEdit, QSpinBox, QGridLayout, QProgressBar, QMessageBox,
    QScrollArea, QStyle, QStyleOption, QInputDialog,
    QDialog, QFormLayout, QDialogButtonBox
)
from PyQt5.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, QTimer, pyqtSignal, QObject,
    QRect, QEvent, QThread
)
from PyQt5.QtGui import (QFont, QFontDatabase,
                         QFontMetrics, QPainter,
                         QColor, QIcon)

class _FimV725(Exception):
    """Fim honesto de acao v7.2.5 com texto pronto."""


from ultron import RoboAvatar
from memoria import (
    carregar_memoria, salvar_memoria, nivel_e_xp,
    formatar_com_tratamento, saudacao_por_horario,
)
from cerebro import (
    resolver_provedor, selo_cerebro, ordem_provedores,
    chamar_com_failover,
    chamar_com_failover_detalhado, ordem_utilizavel,
    chamar_cerebros_paralelos,
    diagnosticar_cerebros, frase_reserva, aviso_sem_cerebro,
    aviso_troca_cerebro, frase_sem_cerebro_curta,
    chamar_ollama_local, eh_erro_cerebro, chamadores_padrao,
    RESPOSTA_CEREBRO_TRAVADO, TIMEOUT_NUVEM,
    TIMEOUT_GERACAO_OLLAMA,
    rotear_pergunta, aplicar_roteamento, selo_rota,
    ajustar_reserva_codigo,
    eh_segredo, RESPOSTA_SEGREDO, preparar_resumo_nuvem,
    filtrar_prompt_nuvem, classificar_tarefa,
)
try:
    from cerebro_aprendizado import registrar_resposta
except Exception:
    registrar_resposta = None
import time as _time
try:
    # Contexto do grafo para o chat (v5.1). Se a importação falhar,
    # o chat segue sem contexto — nunca quebra por causa do grafo.
    from cerebro import contexto_grafo_para_pergunta
except Exception:
    contexto_grafo_para_pergunta = None
try:
    # Persona + resumo vivo + rede de seguranca (v6.7.1): o chat
    # nunca responde como chatbot generico. Se o modulo faltar,
    # o chat segue como antes, sem quebrar.
    from personalidade import (
        montar_prompt_chat, montar_prompt_chat_curto,
        garantir_persona, eh_recusa_generica,
        eh_monitor_generico, eh_cliche_atendente,
        eh_robo_generico, limpar_cliches,
        resposta_em_personagem, saudacao_abertura,
        eh_frase_vazia,
    )
except Exception:
    montar_prompt_chat = None
    montar_prompt_chat_curto = None
    garantir_persona = None
    eh_recusa_generica = None
    eh_monitor_generico = None
    eh_cliche_atendente = None
    eh_robo_generico = None
    limpar_cliches = None
    resposta_em_personagem = None
    saudacao_abertura = None
    eh_frase_vazia = None
from gemini import carregar_gemini_config, chamar_gemini, MODELO_PADRAO
from groq import carregar_groq_config, chamar_groq, MODELO_PADRAO as MODELO_GROQ_PADRAO
from memoria_grafo import TelaMemoriaGrafo
from tarefas import carregar_tarefas
from lembretes import carregar_lembretes
from habitos import TelaHabitos, carregar_habitos, HABITOS
try:
    # Area "Atualizar o Ultron" na tela Ultron (v6.7.6, saiu de
    # Habitos). Se o modulo faltar (copia incompleta), a tela
    # mostra o aviso no lugar em vez de quebrar.
    from atualizador_tela import AreaAtualizarUltron
except Exception:
    AreaAtualizarUltron = None
try:
    # Papel vivo (v7.6.7): fundo HUD + botoes reais.
    # Se faltar (copia incompleta), a aba Ultron segue
    # com a pagina de sempre, sem quebrar.
    from papel_vivo_tela import (PaginaPapelVivo,
                                 PapelVivoControlador)
except Exception:
    PaginaPapelVivo = None
    PapelVivoControlador = None
# Timers DESATIVADO na v6.3 (Carlos: nada funcionava): sem tela no
# painel e sem item no menu. O modulo fica guardado em oculto/
# (oculto/timers.py) para voltar depois — por isso nao ha import aqui.
# Rotinas desativada temporariamente (v5.7): sem tela no painel e
# sem item no menu. O módulo fica guardado (rotinas.py + dados em
# rotinas.json) para voltar depois — por isso o import continua.
from rotinas import TelaRotinas, carregar_rotinas, ROTINAS
from em_breve import TelaEmBreve
try:
    # Rotinas por gatilho + Casa/HA (v7.1.8).
    from rotinas_tela import TelaRotinasGatilho
except Exception:
    TelaRotinasGatilho = None
try:
    from casa_tela import TelaCasa
except Exception:
    TelaCasa = None
try:
    # Caderno de aprendizado (v7.2.5): tela 16.
    from caderno_tela import TelaCaderno
except Exception:
    TelaCaderno = None
try:
    # Mini navegador (v7.2.8): tela 17, motor web
    # preguicoso dentro da propria tela.
    from mini_navegador import TelaMiniNavegador
except Exception:
    TelaMiniNavegador = None
try:
    # Tela Celular de verdade (v6.9.5): bot do Telegram.
    # Se faltar (copia incompleta), volta o 'em breve'.
    from celular_tela import TelaCelular
except Exception:
    TelaCelular = None
try:
    # Tela Noticias (v7.1.3): manchetes do letreiro no
    # lugar que era "Em breve" (Notificacoes). Se faltar
    # (copia incompleta), volta o 'em breve'.
    from noticias_tela import TelaNoticias
except Exception:
    TelaNoticias = None
try:
    # Olho de Deus leve (v7.7.8): tela 18, mapa 2D
    # + camadas publicas. Se faltar, em breve.
    from olho_deus_tela import TelaOlhoDeDeus
except Exception:
    TelaOlhoDeDeus = None
try:
    # Otimizar Windows (v7.8.8): tela 19,
    # catalogo fechado oficial, 2 cliques.
    # Se faltar, em breve.
    from otimizacao_windows_tela import (
        TelaOtimizarWindows)
except Exception:
    TelaOtimizarWindows = None
try:
    # Protecao com rosto de verdade (v6.6): camera ao vivo, rosto,
    # gravacao/Drive e modo vigia. Se faltar, volta o "em breve".
    from protecao_rosto import TelaProtecaoRosto
except Exception:
    TelaProtecaoRosto = None
from musica import TelaMusica, obter_faixa_atual
try:
    # Diario do Ultron (v6.7, Modo Vivo): diario com desfazer,
    # controles de autonomia e vigia da rede Wi-Fi.
    from diario_ultron import TelaDiarioUltron
except Exception:
    TelaDiarioUltron = None
from comandos import (processar_comando,
                      rotear_intencao,
                      organizar_area_trabalho,
                      organizar_area_trabalho_detalhado,
                      desfazer_ultima_organizacao)
try:
    # Reinicio robusto (v6.7.4): processo novo desvinculado,
    # caminho absoluto, filho provando que subiu antes de o pai
    # fechar. Se o modulo faltar (copia incompleta), o botao
    # avisa em vez de o Ultron sumir.
    import reiniciar as modulo_reiniciar
except Exception:
    modulo_reiniciar = None
from meupc import TelaMeuPC, desfazer_organizacao
try:
    # Conversa diaria persistida (v7.3.3). Se faltar
    # (copia incompleta), a Conversa volta a ser so da
    # sessao, sem quebrar.
    import conversa_diaria as _conversa_diaria
except Exception:
    _conversa_diaria = None
from imersivo import TelaImersivo
# Tela Organizar FORA do menu/stack na v6.7.5 (Carlos achou
# baguncada). O modulo organizar.py fica guardado com os dados
# (organizar.json) e as funcoes que chat/Inicio/Modo Vivo usam;
# a classe da tela continua la, sem ser importada aqui.
TelaOrganizar = None
# Gerenciador de processos + Limpeza DESATIVADOS na v6.3 (Carlos:
# nada funcionava): sem tela no painel e sem item no menu. Os
# modulos ficam guardados em oculto/ (oculto/gerenciador.py e
# oculto/limpeza.py) para voltar depois — por isso nao ha import aqui.
TelaGerenciador = None
TelaLimpeza = None
try:
    # Tela de Configurações DENTRO do painel (v5.8, reversão da
    # janela separada a pedido do Carlos). Se o módulo faltar, a
    # tela vira um aviso no lugar (como as outras telas opcionais).
    from config_tela import TelaConfiguracoes
except Exception:
    TelaConfiguracoes = None
# Resumo da Manhã DESATIVADO na v6.3 (Carlos: nada funcionava):
# sem tela no painel e sem item no menu. O modulo (e o calendario.py
# que ele usa) fica guardado em oculto/ (oculto/resumo_manha.py,
# oculto/calendario.py) para voltar depois — por isso nao ha import
# aqui. Os dados do Google (credentials.json, token_calendario.json
# e token.json, na pasta do Ultron) NAO foram apagados.
TelaResumoManha = None
try:
    # Cartao de mapa + tempo do Inicio (v6.1). Se o modulo faltar,
    # o Inicio segue sem o cartao — nunca quebra por causa dele.
    from mapa_tempo import CartaoMapaTempo
except Exception:
    CartaoMapaTempo = None


# ==========================================
# CONFIGURAÇÕES DO ULTRON
# ==========================================
NOME_USUARIO = "Carlos"
NOME_ASSISTENTE = "Ultron"
OLLAMA_URL = (os.environ.get("ULTRON_OLLAMA_GERAR_URL")
              or "http://localhost:11434/api/generate")
# ==========================================


# Rede final contra fechamento por erro (v7.1.4):
# no PyQt5, excecao que escapa de slot/evento (clique
# no menu, showEvent de uma tela, paint) aborta o
# programa inteiro se o sys.excepthook for o padrao —
# foi assim que clicar em Noticias fechava o Ultron.
# Com gancho proprio, o PyQt chama o gancho e o
# programa continua: erro vira aviso na Conversa.
# (Testado: notify sozinho NAO segura nesta build;
# o excepthook segura slot e showEvent.)
_JANELA_GANCHO = None


def _gancho_excecao(tipo, valor, tb):
    if tipo is not None and issubclass(
            tipo, KeyboardInterrupt):
        sys.__excepthook__(tipo, valor, tb)
        return
    try:
        import traceback as _tb
        _tb.print_exception(tipo, valor, tb)
    except Exception:
        pass
    janela = _JANELA_GANCHO
    if janela is None:
        return
    try:
        indice = janela.stack.currentIndex()
    except Exception:
        indice = None
    try:
        janela._avisar_erro_tela(None, indice, valor)
    except Exception:
        pass


def instalar_gancho_excecao(janela=None):
    global _JANELA_GANCHO
    if janela is not None:
        _JANELA_GANCHO = janela
    if sys.excepthook is not _gancho_excecao:
        sys.excepthook = _gancho_excecao


class AplicacaoUltron(QApplication):
    """QApplication do Ultron: instala o gancho de
    excecao (rede final) e mantem o notify como
    complemento. Erro em qualquer tela vira aviso na
    Conversa, nunca fechamento."""

    janela = None

    def __init__(self, argv):
        super().__init__(argv)
        instalar_gancho_excecao()

    def notify(self, receptor, evento):
        try:
            return super().notify(receptor, evento)
        except Exception as exc:
            janela = getattr(self, "janela", None)
            avisar = getattr(
                janela, "_avisar_erro_tela", None)
            if callable(avisar):
                try:
                    avisar(None, None, exc)
                except Exception:
                    pass
            return True


class WorkerSinal(QObject):
    resposta_pronta = pyqtSignal(str)
    # Avisos da webcam (v6.5) chegam de thread: viram sinal para o
    # chat ser mexido so na thread da tela.
    aviso_webcam = pyqtSignal(str)
    # Modo vigia (v6.6): estado muda -> atualiza a pilula.
    estado_vigia = pyqtSignal()
    # Modo Vivo (v6.7): eventos da thread de vida (conversa,
    # percepcao, ciclo, rede) viram sinal pra thread da tela.
    evento_modo_vivo = pyqtSignal(object)
    # Autoconserto (v6.7.4): relatorio da thread de verificacao.
    autoconserto_pronto = pyqtSignal(str)
    # Atualizar o PC (v6.9.2): conferencia/progresso/fim
    # das threads do apt pra thread da tela.
    atualizacao_pc_evento = pyqtSignal(object)
    # Autoatualizacao a pedido (v7.1.2): resultado da
    # thread que procura/instala o zip novo do Ultron.
    autoatualizacao_evento = pyqtSignal(object)
    # Progresso curto da autoatualizacao (v7.7.6):
    # conferindo/baixando/aplicando pro botao
    # Atualizar da Inicio, sem travar tela/olhos.
    autoatualizacao_progresso = pyqtSignal(str)
    # Selo local/nuvem (v6.9.3): provedor que respondeu
    # de verdade, da thread do cerebro pra tela.
    provedor_usado = pyqtSignal(str)
    # Bot do Telegram (v6.9.5): mensagem do celular e
    # eventos (pareou/erro) da thread do bot pra tela.
    telegram_mensagem = pyqtSignal(str, object)
    telegram_evento = pyqtSignal(object)
    # Letreiro da pilula (v6.9.6): clima/manchetes buscados
    # em thread chegam por sinal pra thread da tela.
    letreiro_pronto = pyqtSignal(object)
    # Noticia na Conversa (v7.1.3): resumo do cerebro e
    # texto da materia buscados em thread.
    noticia_comentario_pronto = pyqtSignal(object)
    noticia_leitura_pronta = pyqtSignal(object)
    # Pesquisa noticia/viagem (v7.1.3) em thread.
    pesquisa_pronta = pyqtSignal(object)
    # Voz com Piper (v6.9.7): progresso/fim do download e
    # erro de fala das threads pra thread da tela.
    voz_evento = pyqtSignal(object)
    # Palmas (v7.2.6): thread do microfone -> tela.
    palmas_evento = pyqtSignal(object)
    # v7.1.8: resultado de rotina/cena/criacao/discreto das
    # threads pra thread da tela (dict com tipo/texto).
    acao_v718 = pyqtSignal(object)
    # v7.2.3: resultado do lancamento da instancia nova
    # do reinicio (thread -> tela, sem travar a GUI).
    reinicio_evento = pyqtSignal(object)
    # v7.2.7: progresso da instalacao (baixando/
    # instalando/verificando) da thread pra Conversa.
    instalacao_progresso = pyqtSignal(str)
    # v7.4.5: teste da Casa apos guardar token na
    # Conversa (thread -> tela, so ok/nao, sem valor).
    segredo_casa_pronto = pyqtSignal(bool)
    segredo_resultado = pyqtSignal(str, str, bool)
    # v7.9.4: ditado pro navegador (thread -> tela:
    # frase + caracteres, sem o texto ditado).
    ditado_resultado = pyqtSignal(str, int, bool)
    # v7.9.4: diagnostico dos cerebros (thread ->
    # tela: frase pronta, sem segredo/prompt).
    diagnostico_resultado = pyqtSignal(str)
    # v7.9.5: pagina HA/Bluetooth/investigacao
    # (thread -> tela: dict com frase/pendente/
    # diario, sem segredo).
    casa_pagina_resultado = pyqtSignal(object)
    # v7.7.3: pacote instalador portatil gerado em
    # thread (progresso/pronto) pra thread da tela.
    instalador_portatil_evento = pyqtSignal(object)
    # v7.8.7: comando `ultron`/atalho acordou esta
    # janela (thread da escuta -> tela: abrir Inicio).
    acordar_inicio = pyqtSignal()
    # v7.8.7: progresso/fim do "Instalar completo"
    # (estagio 2) da thread pra tela.
    instalacao_completa_evento = pyqtSignal(object)
    # v7.9.3: pedido de print Qt da thread do print
    # pra thread principal (grabWindow so nela).
    print_qt_pedido = pyqtSignal(object)
    # v7.9.3: 'abre a pilula e tira print' — pedido
    # da thread do print pra abrir/pintar na principal.
    pilula_print_pedido = pyqtSignal(object)
    # v7.10.8: preparo de saida (parar/salvar
    # gravacao/vigia/video com prazo) da thread pra
    # tela: confessa curto e, no desligar, fecha.
    saida_preparo_evento = pyqtSignal(object)
    # v7.12.6: leitura da rede pronta pra abrir o
    # dialogo local de pareamento do tablet (thread
    # -> tela; sem codigo nenhum no sinal).
    tablet_pareamento_pronto = pyqtSignal(object)
    # v7.15.6: relatorio do autodiagnostico da thread
    # pra tela por sinal (antes chamava a tela direto
    # de fora da thread grafica e o relatorio sumia).
    autodiagnostico_pronto = pyqtSignal(str)


class MolduraInterativa(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_janela = parent

    def paintEvent(self, event):
        # v6.9.8 (pilula borrada): a janela e translucida e
        # o Qt NAO apaga a regiao antes de repintar — sem
        # limpar, cada repintura (letreiro a cada 6 s,
        # Aurora a cada 600 ms) desenhava por cima dos
        # pixels velhos e o texto/borda acumulava ate ficar
        # ilegivel. Limpa a moldura inteira pra transparente
        # e so depois a stylesheet pinta fundo+borda; os
        # filhos (pilula/painel) pintam por cima, como
        # sempre. Cantos arredondados voltam a ser
        # transparentes de verdade a cada quadro.
        try:
            pintor = QPainter(self)
            pintor.setCompositionMode(
                QPainter.CompositionMode_Source)
            pintor.fillRect(self.rect(), QColor(0, 0, 0, 0))
            pintor.setCompositionMode(
                QPainter.CompositionMode_SourceOver)
            # O fundo da stylesheet e pintado pelo Qt ANTES
            # do paintEvent — limpar sem repintar apagava o
            # fundo da pilula (conferido em render: centro
            # preto/transparente). PE_Widget redesenha
            # fundo+borda da stylesheet por cima do limpo.
            opcao = QStyleOption()
            opcao.initFrom(self)
            self.style().drawPrimitive(
                QStyle.PE_Widget, opcao, pintor, self)
            pintor.end()
        except Exception:
            super().paintEvent(event)

    def enterEvent(self, event):
        # v7.12.8: hover com atraso anti-flicker e
        # zona morta na borda (video: pilula esticando/
        # dividindo ao passar o mouse). Modo Clicando
        # continua so no clique.
        janela = self.parent_janela
        if janela:
            try:
                pos = event.pos()
                janela._hover_pilula_entrou(
                    pos.x(), pos.y(),
                    self.width(), self.height())
            except Exception:
                pass
            janela.timer_recolher.stop()
        super().enterEvent(event)

    def mouseMoveEvent(self, event):
        # v7.15.3: video real — passar o mouse nao
        # abria, so clique. O container da pilula
        # cobria a moldura e o enterEvent nao chegava;
        # movimento dentro da pilula tambem agenda
        # (modo mouse), respeitando modo clicando.
        janela = self.parent_janela
        if janela and not getattr(
                janela, "expandido", False):
            try:
                pos = event.pos()
                janela._hover_pilula_entrou(
                    pos.x(), pos.y(),
                    self.width(), self.height())
            except Exception:
                pass
        super().mouseMoveEvent(event)

    def mousePressEvent(self, event):
        janela = self.parent_janela
        if janela and not janela.expandido:
            # v7.1.3: clicou na pilula mostrando manchete
            # com link = abre a materia no navegador, sem
            # expandir. Sem manchete, expande como sempre.
            if event.button() == Qt.LeftButton \
                    and hasattr(janela, "abrir_manchete_pilula") \
                    and janela.abrir_manchete_pilula():
                event.accept()
                return
            janela.expandir(pela_pilula=True)
        super().mousePressEvent(event)

    def leaveEvent(self, event):
        janela = self.parent_janela
        if janela is not None:
            # Sair antes do atraso cancela a abertura.
            try:
                janela._hover_pilula_saiu()
            except Exception:
                pass
            if hasattr(janela,
                       "_cancelar_expandir_manchete"):
                janela._cancelar_expandir_manchete()
        if janela and janela.expandido:
            janela.tentar_recolher()
        super().leaveEvent(event)


class ItemMenu(QWidget):
    # Item do menu lateral: bolinha colorida (QLabel, que aceita cor)
    # + nome (QLabel). QPushButton NAO renderiza HTML <font> no
    # Linux Mint — ele mostra o codigo literal na tela, que foi o
    # bug do print do Carlos. Por isso o item é um QWidget clicável.
    clicado = pyqtSignal()

    def __init__(self, texto, cor, tamanho=12, parent=None,
                 familia=""):
        super().__init__(parent)
        self.texto_base = texto
        self.cor = cor
        self.tamanho = tamanho
        self.familia = familia or ""
        self.ativo = False
        self.setCursor(Qt.PointingHandCursor)
        lay = QHBoxLayout(self)
        # v7.7.7: padding enxuto pra lateral contida
        # nao apertar o texto no Dobro.
        lay.setContentsMargins(8, 2, 8, 2)
        lay.setSpacing(7)
        self.largura_texto = 0  # 0 = sem elisao
        self.lbl_ponto = QLabel("●")
        self.lbl_nome = QLabel(texto)
        lay.addWidget(self.lbl_ponto)
        lay.addWidget(self.lbl_nome)
        lay.addStretch()
        self.set_tamanho(tamanho, familia)

    def _estilo_nome(self, cor_texto, negrito=False):
        familia = ("font-family: '%s', sans-serif; "
                   % self.familia.replace("'", "")
                   if self.familia else "")
        return (f"color: {cor_texto}; {familia}"
                f"font-size: {self.tamanho}px;"
                + (" font-weight: bold;" if negrito
                   else ""))

    def set_tamanho(self, tamanho, familia=None,
                    largura_texto=None):
        # Fonte do menu (v7.7.6): Normal/Grande/Dobro
        # troca na hora; altura acompanha pra nao
        # cortar (item de menu nao e QPushButton).
        # v7.7.7: largura_texto = espaco real do nome
        # na lateral contida; se um modelo de fonte
        # largo nao couber, elide com "..." e o nome
        # inteiro fica no tooltip (nunca corta seco).
        self.tamanho = int(tamanho)
        if familia is not None:
            self.familia = familia or ""
        if largura_texto is not None:
            self.largura_texto = int(largura_texto)
        self.lbl_ponto.setStyleSheet(
            f"color: {self.cor}; "
            f"font-size: {self.tamanho}px;")
        # QFont explicita: sizeHint do QLabel segue a
        # fonte de verdade (stylesheet sozinha nao
        # alimenta a metrica e o texto cortava).
        fonte_item = QFont(self.familia) \
            if self.familia else QFont()
        fonte_item.setPixelSize(self.tamanho)
        self.lbl_nome.setFont(fonte_item)
        self.lbl_ponto.setFont(fonte_item)
        self.set_ativo(self.ativo)
        self._aplicar_texto_elidido()
        self.setFixedHeight(max(26, self.tamanho + 10))
        self.updateGeometry()
        self.update()

    def _aplicar_texto_elidido(self):
        texto = getattr(self, "texto_base", "") or ""
        largura = int(getattr(self, "largura_texto", 0)
                      or 0)
        mostrado = texto
        if largura > 20:
            fonte = QFont(self.familia) \
                if getattr(self, "familia", "") \
                else QFont()
            fonte.setPixelSize(
                int(getattr(self, "tamanho", 12)))
            fonte.setBold(bool(
                getattr(self, "ativo", False)))
            mostrado = QFontMetrics(fonte).elidedText(
                texto, Qt.ElideRight, largura)
        self.lbl_nome.setText(mostrado)
        self.setToolTip(texto)
        self.lbl_nome.setToolTip(texto)

    def set_texto(self, texto):
        self.texto_base = texto
        self._aplicar_texto_elidido()

    def set_ativo(self, ativo, tons=None):
        self.ativo = ativo
        if tons:
            self._tons_tema = tons
        tons = getattr(self, "_tons_tema", None) or {
            "fundo": "#263318", "claro": "#a3e635"}
        fonte_nome = QFont(self.familia) \
            if getattr(self, "familia", "") else QFont()
        fonte_nome.setPixelSize(
            getattr(self, "tamanho", 12))
        fonte_nome.setBold(bool(ativo))
        self.lbl_nome.setFont(fonte_nome)
        if ativo:
            self.setStyleSheet(
                "background-color: %s; border-radius: 8px;"
                % tons["fundo"])
            self.lbl_nome.setStyleSheet(
                self._estilo_nome(tons["claro"],
                                  negrito=True))
        else:
            self.setStyleSheet("background-color: transparent; border-radius: 8px;")
            self.lbl_nome.setStyleSheet(
                self._estilo_nome("#c9c9d1"))
        self.lbl_nome.updateGeometry()
        if hasattr(self, "_aplicar_texto_elidido"):
            self._aplicar_texto_elidido()
        self.updateGeometry()

    def mousePressEvent(self, event):
        self.clicado.emit()
        super().mousePressEvent(event)

    def enterEvent(self, event):
        if not self.ativo:
            self.setStyleSheet("background-color: #22242a; border-radius: 8px;")
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.set_ativo(self.ativo)
        super().leaveEvent(event)


def geometria_janela_segura(area, largura, altura,
                            posicao_px=0, margem=8):
    """(x, y, largura, altura) inteiros cabendo INTEIROS
    na area util (v7.4.5, print da pilula cortada).
    area = (x, y, largura, altura) do availableGeometry.
    Posicao salva fora/cortada e corrigida pra dentro;
    tela estreita limita a largura com margem."""
    ax, ay, aw, ah = [int(v) for v in area]
    margem = max(0, int(margem))
    largura = max(80, min(int(largura),
                          max(80, aw - 2 * margem)))
    altura = max(24, min(int(altura),
                         max(24, ah - 2 * margem)))
    centro = ax + aw // 2
    try:
        desloc = int(posicao_px or 0)
    except Exception:
        desloc = 0
    x = centro - largura // 2 + desloc
    x = max(ax + margem, min(x, ax + aw - margem - largura))
    y = ay + margem
    y = max(ay + margem, min(y, ay + ah - margem - altura))
    return x, y, largura, altura


class EntalhoAssistente(QWidget):
    def __init__(self):
        super().__init__()
        # Uma voz so (v7.7.8): TTS orfao de processo
        # antigo (restart/update) morre na abertura,
        # antes de qualquer fala nova.
        try:
            import fila_voz as _fila_voz_ini
            _fila_voz_ini.matar_orfaos_tts()
        except Exception:
            pass

        self.largura_compacta = 360
        self.altura_compacta = 40
        # v7.12.1 reforma visual (opcao 2 dele):
        # painel maior pra nada cortar/sobrepor;
        # clamp na area util continua valendo.
        self.largura_expandida = 920
        self.altura_expandida = 600
        self.expandido = False
        # v7.6.6 (pilula bugada no primeiro paint):
        # _janela_expandida = janela em tamanho de
        # painel agora (durante o recolher ela continua
        # painel ate assentar); _pilula_precisa_pintura
        # segura o dedup de texto ate o primeiro paint
        # forcado; _geracao_animacao invalida o timer
        # de assentamento de animacao antiga.
        self._janela_expandida = False
        self._pilula_precisa_pintura = True
        self._geracao_animacao = 0
        self._forcar_pilula_rodando = False
        self._layout_raiz = None
        self._tela_pendente_ao_expandir = None
        # Modo imersivo em tela cheia de verdade (v6.7.9,
        # corrigido na v6.8.9: ver _entrar_imersivo_tela_cheia).
        self._imersivo_tela_cheia = False
        self._geometria_antes_imersivo = None
        self._imersivo_geo_tela = None

        self.dados_memoria = carregar_memoria()
        # v7.7.7: MENU e CORPO/restante separados.
        # Migracao sem perder escolha: fonte/tamanho
        # antigos (fonte_padrao/tamanho_fonte, que
        # valiam pro painel todo E pro menu) viram o
        # CORPO e o modelo inicial do MENU; o modo
        # antigo (fonte_menu) vira o tamanho do menu.
        # Chaves novas: fonte_corpo/tamanho_corpo e
        # fonte_menu_modelo (+ fonte_menu = modo).
        # fonte_atual/tamanho_atual seguem como nomes
        # do CORPO (o resto do codigo ja usa assim).
        _dm = self.dados_memoria
        self.fonte_atual = (
            _dm.get("fonte_corpo")
            or _dm.get("fonte_padrao", "Segoe UI"))
        try:
            self.tamanho_atual = max(10, min(20, int(
                _dm.get("tamanho_corpo")
                or _dm.get("tamanho_fonte", 13))))
        except Exception:
            self.tamanho_atual = 13
        self.fonte_corpo = self.fonte_atual
        self.tamanho_corpo = self.tamanho_atual
        _fm = str(_dm.get(
            "fonte_menu") or "").strip().lower()
        self.fonte_menu = _fm if _fm in (
            "normal", "grande", "dobro") else "dobro"
        self.fonte_menu_modelo = (
            _dm.get("fonte_menu_modelo")
            or _dm.get("fonte_padrao")
            or self.fonte_atual)
        # Modelo de fonte: so fonte que existe no
        # sistema, conferida SEPARADO em cada secao.
        # Salva que sumiu: aquela secao volta ao
        # padrao do sistema, persiste e confessa 1x.
        self._fonte_ausente = ""
        self._fontes_ausentes = []
        _padrao_sistema = None
        for _secao in ("corpo", "menu"):
            _atual = (self.fonte_atual
                      if _secao == "corpo"
                      else self.fonte_menu_modelo)
            if not self._fonte_existe(_atual):
                if _padrao_sistema is None:
                    _padrao_sistema = \
                        self._fonte_padrao_sistema()
                self._fontes_ausentes.append(
                    (_secao, str(_atual),
                     _padrao_sistema))
                if _secao == "corpo":
                    self.fonte_atual = _padrao_sistema
                    self.fonte_corpo = _padrao_sistema
                else:
                    self.fonte_menu_modelo = \
                        _padrao_sistema
        if self._fontes_ausentes:
            self._fonte_ausente = \
                self._fontes_ausentes[0][1]
        # Persiste a migracao (e qualquer volta ao
        # padrao) uma vez, mesclando com o arquivo
        # atual: update/restart nao perde a escolha
        # e as chaves antigas ficam espelhadas no
        # corpo (volta de versao nao quebra).
        _chaves_novas = (
            "fonte_corpo", "tamanho_corpo",
            "fonte_menu_modelo")
        if self._fontes_ausentes or any(
                k not in _dm for k in _chaves_novas):
            try:
                _dados_fonte = carregar_memoria()
                _dados_fonte["fonte_corpo"] = \
                    self.fonte_atual
                _dados_fonte["tamanho_corpo"] = int(
                    self.tamanho_atual)
                _dados_fonte["fonte_padrao"] = \
                    self.fonte_atual
                _dados_fonte["tamanho_fonte"] = int(
                    self.tamanho_atual)
                _dados_fonte["fonte_menu"] = \
                    self.fonte_menu
                _dados_fonte["fonte_menu_modelo"] = \
                    self.fonte_menu_modelo
                salvar_memoria(_dados_fonte)
                self.dados_memoria = _dados_fonte
            except Exception:
                pass
        self.modelo_ativo = "qwen3.5:4b"
        try:
            import cerebro_local as _cl_init
            self.modelo_ativo = _cl_init.carregar_estado().get(
                "modelo_escolhido") or "qwen3.5:4b"
        except Exception:
            pass
        # Nome e aparencia personalizados (aba Personalizar das Configurações, v5.7).
        self.nome_assistente = self.dados_memoria.get("nome_assistente") or "Ultron"
        self.aparencia = self.dados_memoria.get("aparencia") or {}
        # v7.18.2: migracao pro avatar de fogo do video.
        # Aparencia antiga sem a marca vira Fogo e ja
        # persiste (era o Robozinho salvo que segurava a
        # troca); depois disso a escolha dele manda.
        try:
            if isinstance(self.aparencia, dict) and not \
                    self.aparencia.get("avatar_fogo_v7182"):
                self.aparencia = dict(self.aparencia)
                self.aparencia["estilo"] = "Fogo"
                self.aparencia["avatar_fogo_v7182"] = True
                _dados_fogo = dict(self.dados_memoria or {})
                _dados_fogo["aparencia"] = dict(self.aparencia)
                salvar_memoria(_dados_fogo)
                self.dados_memoria = _dados_fogo
        except Exception:
            pass
        # v7.3.4: cor do robozinho/tema. Escolha do Carlos
        # (padrao verde) x cor mostrada agora (Yasmin
        # reconhecida mostra rosa/roxo sem apagar a
        # escolha dele). Primeira abertura nesta versao:
        # robozinho verde vira a cara dele e ja persiste.
        try:
            import tema_cor as _tema_init
            self._cor_escolhida = \
                _tema_init.cor_escolhida(
                    self.dados_memoria)
            self._hex_escolhido = \
                _tema_init.hex_escolhido(
                    self.dados_memoria)
            self._hex_atual = self._hex_escolhido
            self._yasmin_rosa_ligado = \
                _tema_init.yasmin_rosa_ligado(
                    self.dados_memoria)
            _primeira_vez_tema = not (
                self.dados_memoria.get("cor_tema")
                or (self.aparencia or {}).get("cor_tema"))
            self.aparencia = \
                _tema_init.aplicar_em_aparencia(
                    self.aparencia, self._cor_escolhida,
                    robozinho=False,  # v7.18.2: cor nao troca o Fogo
                    hex_personalizado=self._hex_escolhido)
            self._controle_yasmin = \
                _tema_init.ControladorYasminRosa()
            if _primeira_vez_tema:
                _tema_init.salvar_escolha(
                    self._cor_escolhida,
                    hex_personalizado=self._hex_escolhido)
                self.dados_memoria = carregar_memoria()
                self.aparencia = \
                    self.dados_memoria.get(
                        "aparencia") or self.aparencia
        except Exception:
            self._cor_escolhida = "verde"
            self._yasmin_rosa_ligado = True
            self._controle_yasmin = None
        self._cor_tema_atual = self._cor_escolhida
        self._timer_yasmin = None
        # Cerebro v7.2.6: AUTOMATICO e o padrao (ele nao
        # escolhe modelo); "escolha" = forcou um, "local"
        # = so no PC. Escolha antiga dele e respeitada e
        # sobrevive ao reinicio.
        self.modo_cerebro = self.dados_memoria.get(
            "modo_cerebro", "auto")
        if self.modo_cerebro not in ("auto", "escolha",
                                     "local"):
            self.modo_cerebro = "auto"
        self.cerebro_ativo = self.dados_memoria.get(
            "cerebro_ativo", "ollama") or "ollama"
        self._motor_ultimo_usado = None
        try:
            import cerebro_trocavel as _ct_ini
            _ct_ini.aplicar_escolha(self)
        except Exception:
            pass
        self.resumo_nuvem_autorizado = bool(
            self.dados_memoria.get(
                "resumo_nuvem_autorizado", False))
        # Palmas: desligado por padrao (palmas.py).
        self.palmas_ouvindo = False
        self.palmas_erro = ""
        self._escuta_palmas = None
        self.lbl_mic_palmas = None
        _cfg_gemini = carregar_gemini_config()
        self.chave_gemini = _cfg_gemini.get("chave", "")
        self.modelo_gemini = _cfg_gemini.get("modelo") or MODELO_PADRAO
        _cfg_groq = carregar_groq_config()
        self.chave_groq = _cfg_groq.get("chave", "")
        self.modelo_groq = _cfg_groq.get("modelo") or MODELO_GROQ_PADRAO
        # Entalho configuravel (v5, tela Configuracoes).
        # v6.9.4: valores salvos normalizados (arquivo de
        # versao antiga/estranho nunca derruba a abertura)
        # e APLICADOS logo apos construir a interface —
        # era o defeito do print: Aurora salvo, mas a
        # moldura nascia classica e nada aplicava.
        def _int_salvo(chave, padrao):
            try:
                return int(self.dados_memoria.get(chave, padrao))
            except Exception:
                return padrao
        self.entalho_modo = self.dados_memoria.get("entalho_modo", "mouse")
        # v7.2.3: o botao salva "clicando", mas a abertura
        # so aceitava "clique" — o modo clique sumia no
        # reinicio e voltava pra mouse. Aceita os dois.
        if self.entalho_modo == "clique":
            self.entalho_modo = "clicando"
        if self.entalho_modo not in ("mouse", "clicando"):
            self.entalho_modo = "mouse"
        self.tempo_abrir_ms = _int_salvo("tempo_abrir_ms", 120)
        self.tempo_fechar_ms = _int_salvo("tempo_fechar_ms", 450)
        self.posicao_px = _int_salvo("posicao_px", 0)
        self.cor_entalho = self.dados_memoria.get("cor_entalho", "Preto")
        if self.cor_entalho not in ("Preto", "Branco"):
            self.cor_entalho = "Preto"
        self.visual = self.dados_memoria.get("visual", "Clássico")
        if self.visual not in ("Clássico", "Aurora"):
            self.visual = "Clássico"
        # Letreiro de clima e notícias na pílula (v6.9.6,
        # ideia do reel do Kobi): modo salvo normalizado;
        # ligado, a pílula recolhida fica mais larga pra
        # manchete caber sem apertar. Desligado volta aos
        # 220 px de sempre.
        try:
            import letreiro as _letreiro_cfg
            self.letreiro_modo = _letreiro_cfg.normalizar_modo(
                self.dados_memoria.get("letreiro_modo"))
        except Exception:
            self.letreiro_modo = "desligado"
        if self.letreiro_modo != "desligado":
            self.largura_compacta = 360
        self._letreiro_rotacao = None
        self._letreiro_clima = None
        self._letreiro_manchetes = []
        self._letreiro_buscando = False
        # v7.1.3: manchete que a pilula esta mostrando
        # agora (clicavel) + abridor injetavel pros
        # testes (padrao: xdg-open via letreiro).
        self._manchete_pilula = None
        self._abridor_manchete = None
        # Injetaveis pros testes (padrao: cerebro, rede
        # e Piper de verdade).
        self._resumidor_noticia = None
        self._buscador_texto_noticia = None
        self._pesquisador_noticia = None
        self._previsor_viagem = None
        self._falador_noticia = None
        self._timer_expandir_manchete = None
        # Mordomo ofendido + vigia de queda (v7.1.4):
        # trava de fechamento so de brincadeira, com
        # saidas claras; ver fechamentos.py/vigia_queda.py.
        self._ofendido = False
        self._travado_ate = 0.0
        self._tentativas_fechar_travado = 0
        self._fechamento_pedido = False
        self._timer_destravar = None
        # Stand-by (v7.1.7): fechar o painel nao mata
        # o processo — recolhe pra pilula e continua
        # vivo (Telegram/Modo Vivo/servicos intactos).
        self._em_standby = False
        self._standby_desde = 0.0
        # v7.4.8: quando saiu do stand-by (expandiu).
        # Expandido por <2 min = piscada: fechar de
        # novo nao rearma o aviso de stand-by.
        self._saiu_standby_em = 0.0
        # Aviso de stand-by/sono uma vez por episodio
        # (v7.3.2, print: entrou 2x na Conversa).
        try:
            import fechamentos as _fech_dedup
            self._dedup_avisos = \
                _fech_dedup.DeduplicadorAvisos(
                    persistir=True)
        except Exception:
            self._dedup_avisos = None
        self.timer_letreiro_atualizar = None
        # Voz Piper (v7.3.6, pedido do Carlos): LIGADA
        # por padrao, grave/calmo. Migracao unica liga
        # mesmo se estava desligada; depois o interruptor
        # dele ('para de falar') manda e persiste.
        try:
            import voz_piper as _voz_cfg
            self.voz_volume = _voz_cfg.normalizar_volume(
                self.dados_memoria.get("voz_volume"))
            self.voz_velocidade = \
                _voz_cfg.normalizar_velocidade(
                    self.dados_memoria.get("voz_velocidade"))
            _ajustes = _voz_cfg.ajustes_voz()
            self.voz_tom = _ajustes["tom"]
            self.voz_pausa = _ajustes["pausa"]
        except Exception:
            self.voz_volume = 90
            self.voz_velocidade = "mordomo"
            self.voz_tom = "normal"
            self.voz_pausa = "curta"
        if not self.dados_memoria.get("voz_ativada_736"):
            self.voz_ligada = True
            self.voz_velocidade = "mordomo"
            self._voz_migrar_736 = True
        else:
            self.voz_ligada = bool(
                self.dados_memoria.get("voz_ligada", True))
            self._voz_migrar_736 = False
        self._servico_voz = None
        self._baixando_voz = False
        self._voz_aviso_falta = False
        self._voz_falhou = False
        self._aurora_passo = 0
        self.timer_aurora = QTimer()
        self.timer_aurora.timeout.connect(self._animar_aurora)

        self.worker = WorkerSinal()
        self.worker.resposta_pronta.connect(self.receber_resposta_ia)
        self.worker.aviso_webcam.connect(self._receber_aviso_webcam)
        self.worker.estado_vigia.connect(self._atualizar_pilula)
        self.worker.evento_modo_vivo.connect(
            self._ao_evento_modo_vivo_ui)
        self.worker.autoconserto_pronto.connect(
            self._ao_autoconserto_pronto)
        self.worker.tablet_pareamento_pronto.connect(
            self._abrir_dialogo_parear_tablet)
        self.worker.autodiagnostico_pronto.connect(
            self._ao_autodiagnostico_pronto)
        self.worker.telegram_mensagem.connect(
            self._ao_mensagem_telegram)
        self.worker.telegram_evento.connect(
            self._ao_evento_telegram)
        self.worker.letreiro_pronto.connect(
            self._ao_letreiro_pronto)
        self.worker.noticia_comentario_pronto.connect(
            self._ao_comentario_noticia)
        self.worker.noticia_leitura_pronta.connect(
            self._ao_leitura_noticia)
        self.worker.pesquisa_pronta.connect(
            self._ao_pesquisa_pronta)
        self.worker.voz_evento.connect(self._ao_voz_evento)
        self.worker.palmas_evento.connect(
            self._ao_palmas_evento)
        self.worker.atualizacao_pc_evento.connect(
            self._ao_evento_atualizacao_pc)
        self.worker.autoatualizacao_evento.connect(
            self._ao_evento_autoatualizacao)
        self.worker.autoatualizacao_progresso.connect(
            self._ao_progresso_autoatualizacao)
        self.worker.provedor_usado.connect(
            self._atualizar_selo_cerebro)
        self.worker.acao_v718.connect(self._ao_acao_v718)
        self.worker.reinicio_evento.connect(
            self._ao_reinicio_evento)
        self.worker.saida_preparo_evento.connect(
            self._ao_saida_preparo_evento)
        self.worker.segredo_casa_pronto.connect(
            self._ao_segredo_casa)
        self.worker.segredo_resultado.connect(
            self._ao_resultado_segredo)
        self.worker.ditado_resultado.connect(
            self._ao_ditado_resultado)
        self.worker.diagnostico_resultado.connect(
            self._ao_diagnostico_resultado)
        self.worker.casa_pagina_resultado.connect(
            self._ao_casa_pagina_resultado)
        self.worker.instalacao_progresso.connect(
            self._ao_progresso_instalacao)
        self.worker.instalador_portatil_evento.connect(
            self._ao_evento_instalador_portatil)
        self.worker.acordar_inicio.connect(
            self.abrir_inicio_por_comando)
        self.worker.instalacao_completa_evento.connect(
            self._ao_evento_instalacao_completa)
        self.worker.print_qt_pedido.connect(
            self._ao_pedido_print_qt)
        self.worker.pilula_print_pedido.connect(
            self._ao_pedido_pilula_print)
        # v7.9.3: ponte Qt do /print registrada pro
        # captura_pc usar de qualquer thread com
        # seguranca (sinal + timeout, nunca grabWindow
        # fora da thread principal).
        try:
            import captura_pc as _cap_reg
            _cap_reg.registrar_capturador_qt(
                self._capturar_tela_qt_seguro)
        except Exception:
            pass
        # Modo discreto (v7.1.8): estado salvo + atalho
        # global armado ja na abertura (se o X11 deixar).
        self._modo_discreto = False
        self._atalho_discreto = None
        try:
            import modo_discreto as _md_init
            self._modo_discreto = bool(
                _md_init.carregar().get("discreto"))
        except Exception:
            pass
        QTimer.singleShot(900, self._armar_atalho_discreto)
        # Palmas so religa na abertura se ele deixou
        # ligado (padrao desligado, microfone fechado).
        QTimer.singleShot(1500, self._iniciar_palmas)
        self._atualizacao_pc_rodando = False
        self._ultimo_progresso_pc = ""
        # HUD de presenca + selo (v6.9.3): estado real,
        # provedor em uso comeca pelo resolvido agora.
        self._provedor_em_uso = "ollama"
        try:
            self._provedor_em_uso = \
                resolver_provedor(self)[0] or "ollama"
        except Exception:
            pass
        self.hud_presenca = None
        self.lbl_selo_cerebro = None
        # v7.4.9: indicador do video ao vivo em trechos
        self._video_telegram_ativo = False
        self.lbl_video_telegram = None
        self.lbl_video_conversa = None
        self._timer_falando = None
        self._fila_modo_vivo = []
        self._pilula_vivo_texto = ""
        self._pilula_vivo_ate = 0.0
        # v6.9.8: ultimo texto/cor mostrados na pilula —
        # nao repintar a toa quando nada mudou.
        self._pilula_texto_atual = None
        self._pilula_cor_atual = None
        self._stylesheet_moldura_atual = None
        # Webcam (v6.5): gravador + agendador compartilhados com a
        # tela Habilidades e com o chat. Ligado antes de construir a
        # interface para o agendamento valer desde a abertura (se
        # abrir no meio da janela, comeca atrasado avisando).
        self._fila_avisos_webcam = []
        # Telegram (v6.9.5): servico, fila pre-interface
        # e turnos aguardando resposta pra voltar pro
        # celular (cerebro/acao em thread incluidos).
        self.servico_telegram = None
        self._fila_telegram = []
        self._turno_atual = None
        self._fila_cerebro_turnos = []
        self._fila_autoconserto_turnos = []
        self._turno_atualizacao_pc = None
        # Autoatualizacao a pedido (v7.1.2): turno do
        # Telegram guardado pra resposta voltar pro
        # celular; uma rodada por vez.
        self._turno_autoatualizacao = None
        self._autoatualizacao_rodando = False
        self._contador_turno_telegram = 0
        self._reiniciando = False
        self._servicos_iniciados = False
        self._timer_servicos = None
        self._servicos_espera_desde = None
        self._contexto_segredo = None
        self._contexto_segredo_em = 0.0
        self._transporte_ha_teste = None
        # v7.4.5 abertura rapida: pilula/Conversa primeiro;
        # servicos (olhos, Modo Vivo, Telegram, sensores)
        # ligam logo apos a UI, sem travar a abertura.
        # Olhos continuam sempre ligados depois disso.
        QTimer.singleShot(40, self._iniciar_servicos)

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        _geo = self._area_util()
        self.centro_x = _geo[0] + _geo[2] // 2
        # Largura do painel limitada a area util (a
        # posicao salva cortada/fora e corrigida pelo
        # reclamp do painel, como sempre).
        _xp, _yp, _larg_painel, _alt_painel = \
            geometria_janela_segura(
                _geo, self.largura_expandida,
                self.altura_expandida, self.posicao_px)
        self.largura_expandida = _larg_painel
        _pos_ok = _xp - (self.centro_x
                         - _larg_painel // 2)
        if _pos_ok != self.posicao_px:
            self.posicao_px = _pos_ok
            try:
                _dados_pos = carregar_memoria()
                _dados_pos["posicao_px"] = int(_pos_ok)
                salvar_memoria(_dados_pos)
                self.dados_memoria = _dados_pos
            except Exception:
                pass
        # v7.6.6: recolhido, a JANELA e a pilula
        # (220/360x36 fixa, centrada no topo) — nada de
        # janela 840x36 transparente com a pilula
        # desenhada dentro, que no primeiro paint do
        # Cinnamon virava a barra larga e vazia.
        _x, _y, _larg, _alt = geometria_janela_segura(
            _geo, self.largura_compacta,
            self.altura_compacta, self.posicao_px)
        self.largura_compacta = _larg
        self.setFixedSize(_larg, _alt)
        self.setGeometry(_x, _y, _larg, _alt)
        try:
            _tela_obj = QApplication.primaryScreen()
            if _tela_obj is not None:
                _tela_obj.availableGeometryChanged.connect(
                    lambda *_a: (
                        self._reclamp_janela(),
                        self._agendar_pintura_pilula()))
        except Exception:
            pass

        self.timer_recolher = QTimer()
        self.timer_recolher.setSingleShot(True)
        self.timer_recolher.timeout.connect(self.recolher_automatico)
        # v7.12.8: hover anti-flicker + ultima aba.
        self._ultima_aba_painel = 1
        try:
            import pilula_estado as _pil_estado
            self._hover_pilula = _pil_estado.HoverPilula(
                getattr(self, "entalho_modo", "mouse"))
        except Exception:
            self._hover_pilula = None
        self.timer_hover_pilula = QTimer()
        self.timer_hover_pilula.setSingleShot(True)
        self.timer_hover_pilula.timeout.connect(
            self._hover_pilula_disparar)

        # Lista de todos os botoes do menu lateral, de todas as telas.
        # Serve para atualizar o destaque verde quando trocar de tela.
        self.botoes_menu = []
        self.botoes_config = []
        self.barras_laterais = []
        # Tela de Configurações (dentro do painel, v5.8): criada em
        # _construir_interface(), em self.tela_configuracoes. A janela
        # separada (config_window.py) foi revertida e não é mais usada.
        self.tela_configuracoes = None
        self.labels_nivel = []
        self.labels_nome = []
        # v7.7.7: cabecalho da lateral (nome/nivel)
        # segue a fonte do MENU, nao a do corpo.
        self.labels_sidebar_nome = []
        self.labels_sidebar_nivel = []
        self.avatares = []
        # Acao perigosa esperando "sim" (desligar / organizar).
        self.acao_pendente = None
        # v7.11.8: sessao do laboratorio Wi-Fi dele
        # (so em memoria; senha nunca persiste).
        self._sessao_lab_wifi = None
        # Histórico completo do chat: a Conversa rola (unica
        # QScrollArea do app, v6.7.6) e mensagem antiga nao some.
        self.historico_chat = []
        self._balao_widgets = []  # [(entrada, linha, rotulo)]
        # Conversa diaria (v7.3.3): dia exibido na tela e
        # dia atual de verdade (virada da meia-noite).
        self._dia_exibido_conversa = date.today()
        self._dia_atual_conversa = date.today()
        self._restaurando_conversa = False
        self._timer_rolagem_conversa = None
        self._timer_virada_dia = None
        # Conversa nunca muda (v6.7.4): indicador "pensando"
        # enquanto o cerebro trabalha e resposta no limite.
        # v7.3.8: teto curto (era 180 s com contagem
        # vergonhosa pra depois falhar). Orcamento do
        # cerebro = 15 s; 20 s aqui e a rede de seguranca.
        self.limite_pensando_s = 20
        self._respostas_pendentes = 0
        self._pensando = None
        self._timer_pensando = None
        self._timer_limite_pensando = None
        # Qual item do menu esta verde agora. Antes era so pela tela,
        # entao clicar em "Tarefas" deixava verde o "Inicio".
        self.menu_ativo_texto = "Início"

        self._construir_interface()
        # Virada da meia-noite (v7.3.3): confere a cada
        # 30 s, leve; dia novo limpa so a tela, ontem fica
        # guardado/consolidado na memoria.
        self._timer_virada_dia = QTimer(self)
        self._timer_virada_dia.timeout.connect(
            self._verificar_virada_dia)
        self._timer_virada_dia.start(30000)
        # Dia anterior nao consolidado (PC desligado a
        # meia-noite): resumo/fatos entram na memoria em
        # segundo plano, sem travar a abertura.
        QTimer.singleShot(
            5000, self._consolidar_conversas_pendentes)
        # v6.9.4 (print): aplica visual/cor/posicao SALVOS
        # ja na abertura — Aurora nao precisa salvar de
        # novo a cada reinicio. Sobrevive a atualizacao
        # porque memoria_ultron.json nunca e tocado pelo
        # atualizador.
        try:
            self.aplicar_aparencia()
        except Exception:
            pass
        # v7.3.4: cor escolhida aplicada ja na abertura
        # (carinha, borda, menu, icone da janela e dos
        # .desktop) e vigia leve da Yasmin (le a
        # identidade do rosto a cada 3 s; sem leitura
        # fresca = ninguem, nao inventa presenca).
        try:
            self.aplicar_cor_tema(
                self._cor_escolhida, origem="carlos",
                persistir=False)
        except Exception:
            pass
        self._timer_yasmin = QTimer(self)
        self._timer_yasmin.timeout.connect(
            self._verificar_yasmin_rosa)
        self._timer_yasmin.start(3000)
        try:
            import desempenho as _desempenho
            _desempenho.registrar(
                "abertura",
                (_tempo_processo.perf_counter() - _INICIO_APP)
                * 1000.0)
        except Exception:
            pass
        for aviso in getattr(self, "_fila_avisos_webcam", []):
            self.enviar_resposta_sistema(aviso)
        self._fila_avisos_webcam = []
        for evento in getattr(self, "_fila_modo_vivo", []):
            self._ao_evento_modo_vivo_ui(evento)
        self._fila_modo_vivo = []
        for item_tg in getattr(self, "_fila_telegram", []):
            if isinstance(item_tg, tuple):
                self._ao_mensagem_telegram(
                    item_tg[0],
                    item_tg[1] if len(item_tg) > 1
                    else None)
            else:
                self._ao_mensagem_telegram(item_tg)
        self._fila_telegram = []
        # Previa restaurada adiada (abertura manual): interface
        # pronta, agora sim abre a Protecao e liga a camera.
        _retrato_preview = getattr(
            self, "_preview_restaurar_pendente", None)
        if _retrato_preview:
            self._preview_restaurar_pendente = None
            QTimer.singleShot(
                300,
                lambda r=_retrato_preview:
                self._restaurar_preview_adiado(r))
        # Voltou de uma atualizacao pelo zip? O marcador fica
        # PENDENTE ate esta abertura se confirmar (janela
        # mostrada + eventos rodando, v6.7.8): se o reinicio
        # pos-atualizacao falhou, esta abertura manual
        # reconhece a versao, marca o habito uma vez so e
        # avisa normalmente. Nada e apagado na construcao.
        self._marcador_pendente = None
        # v7.12.5: resultado da troca de processo
        # (rollback/falha) anunciado UMA vez na
        # Conversa + Telegram — nunca silencioso.
        try:
            import reiniciar as _rei_troca
            _troca = _rei_troca.consumir_resultado_troca()
            _texto_troca = _rei_troca.\
                texto_resultado_troca(_troca)
            if _texto_troca:
                QTimer.singleShot(
                    20000,
                    lambda t=_texto_troca: (
                        self.adicionar_mensagem_ultron(t),
                        self._avisar_telegram(t)))
        except Exception:
            pass
        try:
            import atualizador as _atualizador
            self._marcador_pendente = \
                _atualizador.ler_marcador()
        except Exception:
            self._marcador_pendente = None
        QTimer.singleShot(1200, self._confirmar_abertura)
        # Backup so o da versao anterior (v6.9.5): limpa
        # na abertura tambem, porque a atualizacao pra
        # esta versao foi aplicada pelo atualizador da
        # versao antiga, que ainda nao limpava.
        QTimer.singleShot(
            1800, self._limpar_backups_antigos_abertura)
        # Acordar com o PC (v7.3.2): valida/repara o
        # autostart em segundo plano logo depois de abrir
        # (pilula primeiro, nada trava esperando isto) e
        # atualiza o botao com o estado real relido.
        QTimer.singleShot(2500, self._garantir_acordar_pc)
        # Primeiro uso guiado (v6.9.3): uma vez so, sem
        # roubar a abertura nem acordar de madrugada.
        QTimer.singleShot(3000, self._oferecer_primeiro_uso)
        # Quando a tela muda, atualiza o verde do menu em todas as laterais.
        self.stack.currentChanged.connect(self.atualizar_destaque_menu)
        # Liga uma vez so: antes, recolher() ligava de novo a cada clique
        # e o _ao_terminar_recolher rodava varias vezes.
        self.anim_altura.finished.connect(self._ao_terminar_recolher)
        self.atualizar_destaque_menu()
        self.atualizar_nivel()
        self.atualizar_dashboard()
        # v7.12.9: um tick so pra pilula (auditoria do
        # Senhor: coisas demais na pilula). Antes 3
        # timers brigando: letreiro 6 s, texto 30 s,
        # repintura 60 s. Agora RitmoPilula decide no
        # tick unico de 6 s. Cache do letreiro segue
        # conferindo a cada 30 min, em thread.
        try:
            import pilula_estado as _pil_ritmo
            self._ritmo_pilula = _pil_ritmo.RitmoPilula()
            _tick_ms = _pil_ritmo.TICK_PILULA_MS
        except Exception:
            self._ritmo_pilula = None
            _tick_ms = 6000
        self.timer_pilula = QTimer()
        self.timer_pilula.timeout.connect(
            self._tick_pilula)
        self.timer_pilula.start(_tick_ms)
        self.timer_letreiro_atualizar = QTimer()
        self.timer_letreiro_atualizar.timeout.connect(
            self._talvez_atualizar_letreiro)
        self.timer_letreiro_atualizar.start(30 * 60 * 1000)
        self._carregar_letreiro_cache()
        QTimer.singleShot(4000, self._talvez_atualizar_letreiro)
        QTimer.singleShot(6000, self._iniciar_vigia_casa)
        # v7.15.3: robo do terminal da casa reaplica
        # sozinho se o app resetar (escolha dele).
        QTimer.singleShot(9000,
                          self._reaplicar_robo_terminal)
        # v7.15.2: olhos religam sozinhos apos
        # atualizar/reiniciar se estavam ligados.
        QTimer.singleShot(7000, self._religar_olhos_casa)
        # Graca do clique na manchete (v7.1.3): hover com
        # manchete clicavel espera 1 s antes de expandir.
        self._timer_expandir_manchete = QTimer()
        self._timer_expandir_manchete.setSingleShot(True)
        self._timer_expandir_manchete.timeout.connect(
            self._expandir_apos_graca_manchete)
        # Repintura de seguranca (60 s) mora no tick
        # unico da pilula desde a v7.12.9; ao voltar a
        # ficar ativa/visivel, repinta na hora como
        # sempre (_ao_mudar_estado_app).
        # Vigia de saude dos olhos (v7.6.8, 'webcam
        # sempre religa'): leve, 5 s; backoff mora no
        # modo_vivo. Dormindo nao religa.
        self._dormindo = False
        self._preview_antes_sono = False
        self.timer_vigia_olhos = QTimer()
        self.timer_vigia_olhos.timeout.connect(
            self._vigia_saude_olhos)
        self.timer_vigia_olhos.start(5000)
        try:
            _app = QApplication.instance()
            if _app is not None:
                _app.applicationStateChanged.connect(
                    self._ao_mudar_estado_app)
        except Exception:
            pass
        self._atualizar_pilula()
        # v7.6.6: pilula assentada (geometria+layout)
        # antes do primeiro show; a pintura forcada
        # roda no show e nestes timers de seguranca.
        self._reclamp_janela()
        self._ativar_layouts_pilula()
        self._agendar_pintura_pilula()
        # Papel vivo (v7.6.7) nasce DEPOIS da pilula
        # assentada (primeiro paint dela manda) e sem
        # roubar foco; varredura inicial so se nunca
        # rodou, em segundo plano leve.
        self._papel_vivo = None
        QTimer.singleShot(900, self._iniciar_papel_vivo)
        if getattr(self, "_fonte_ausente", ""):
            QTimer.singleShot(
                1800, self._anunciar_fonte_ausente)
        # Volta de queda/desistencia do vigia e mordomo
        # ofendido (v7.1.4): a trava vale desde a
        # abertura; os avisos entram na Conversa logo
        # depois que a janela esta de pe.
        try:
            self._avaliar_mordomo_ofendido()
        except Exception:
            pass
        QTimer.singleShot(
            1600, self._anunciar_volta_e_ofendido)
        # v7.2.3: voltou de um reinicio pedido? Avisa
        # na Conversa + Telegram, com a versao, e volta
        # expandido/na tela se estava assim.
        QTimer.singleShot(1700, self._anunciar_reinicio)
        # Rede final (v7.1.4): excecao de slot/evento
        # vira aviso na Conversa, nunca aborta.
        instalar_gancho_excecao(self)



    # ---------- Pilula inteira na area util (v7.4.5) --
    def _area_util(self):
        try:
            tela = QApplication.primaryScreen()
            if tela is not None:
                geo = tela.availableGeometry()
                return (geo.x(), geo.y(), geo.width(),
                        geo.height())
        except Exception:
            pass
        return (0, 0, 1280, 800)

    def _tamanho_janela_alvo(self):
        """(largura, altura) da JANELA agora (v7.6.6):
        painel se expandido/animando pra painel,
        pilula se recolhido assentado. Durante o
        recolher a janela continua painel ate a
        animacao assentar — achatar na hora era a
        barra larga e fina com o painel cortado."""
        if getattr(self, "_janela_expandida", False):
            return (int(self.largura_expandida),
                    int(self.altura_expandida))
        return (int(self.largura_compacta),
                int(self.altura_compacta))

    def _reclamp_janela(self, altura=None, largura=None):
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        try:
            area = self._area_util()
            self.centro_x = area[0] + area[2] // 2
            larg_alvo, alt_alvo = \
                self._tamanho_janela_alvo()
            larg = int(largura or larg_alvo)
            alt = int(altura or alt_alvo)
            x, y, larg, alt = geometria_janela_segura(
                area, larg, alt,
                getattr(self, "posicao_px", 0))
            if getattr(self, "_janela_expandida",
                       False):
                self.largura_expandida = larg
                self.posicao_px = x - (
                    self.centro_x - larg // 2)
            else:
                # Pilula: nao reescreve a posicao salva
                # (o painel volta pro lugar de sempre);
                # so limita a largura a area util.
                self.largura_compacta = larg
            if (self.minimumWidth(),
                    self.maximumWidth(),
                    self.minimumHeight(),
                    self.maximumHeight()) != \
                    (larg, larg, alt, alt):
                self.setFixedSize(larg, alt)
            if (self.x(), self.y(), self.width(),
                    self.height()) != (x, y, larg, alt):
                self.setGeometry(x, y, larg, alt)
        except Exception:
            pass

    # ---------- pilula certa no 1o paint (v7.6.6) --
    def _ativar_layouts_pilula(self):
        """Assenta a geometria da pilula e dos filhos
        (rosto/led/texto centrados) sem esperar o
        primeiro paint: antes do show os filhos
        ficavam com a geometria velha de 640x480
        (avatar fora da pilula, rotulo gigante) e o
        Cinnamon pintava isso — barra vazia com
        resquicio no canto. Layout ativado a mao +
        moldura na geometria exata da janela."""
        try:
            moldura = getattr(self, "moldura", None)
            if moldura is None:
                return
            if not getattr(self, "expandido", False) \
                    and not getattr(
                        self, "_janela_expandida", False):
                moldura.setFixedSize(
                    int(self.largura_compacta),
                    int(self.altura_compacta))
                moldura.setGeometry(
                    0, 0, int(self.largura_compacta),
                    int(self.altura_compacta))
            for layout in (
                    getattr(self, "_layout_raiz", None),
                    moldura.layout(),
                    getattr(self, "container_pill",
                            None).layout()
                    if getattr(self, "container_pill",
                               None) is not None
                    else None):
                if layout is not None:
                    layout.activate()
        except Exception:
            pass

    def _forcar_pintura_pilula(self):
        """Primeiro paint certo, sem abrir/fechar
        (v7.6.6): geometria assentada, texto atual e
        repaint sincrono da pilula inteira. Vale na
        criacao, no show (autostart/update/reinicio),
        na volta do stand-by/discreto e na troca de
        tela/resolucao. Recolhido assentado apenas —
        no meio da animacao quem manda e o
        assentamento dela."""
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        if getattr(self, "expandido", False) or getattr(
                self, "_janela_expandida", False):
            return
        if getattr(self, "_forcar_pilula_rodando",
                   False):
            return
        self._forcar_pilula_rodando = True
        try:
            stack = getattr(self, "stack", None)
            if stack is not None \
                    and stack.currentIndex() != 0:
                stack.setCurrentIndex(0)
            self._reclamp_janela()
            self._ativar_layouts_pilula()
            try:
                self._atualizar_pilula()
            except Exception:
                pass
            self._ativar_layouts_pilula()
            self._pilula_precisa_pintura = False
            if self.isVisible():
                for widget in (
                        self,
                        getattr(self, "moldura", None),
                        getattr(self, "container_pill",
                                None),
                        getattr(self, "avatar_mini",
                                None),
                        getattr(self, "lbl_mini_texto",
                                None),
                        getattr(self, "_led_status",
                                None)):
                    if widget is not None:
                        widget.update()
                moldura = getattr(self, "moldura",
                                  None)
                if moldura is not None:
                    moldura.repaint()
        except Exception:
            pass
        finally:
            self._forcar_pilula_rodando = False

    def _agendar_pintura_pilula(self):
        """Pintura forcada agora e de novo logo depois
        (o compositor pode entregar a superficie velha
        no primeiro quadro; 60/300 ms assentam sem
        pesar — a pilula e 220/360x36)."""
        try:
            QTimer.singleShot(
                0, self._forcar_pintura_pilula)
            QTimer.singleShot(
                60, self._forcar_pintura_pilula)
            QTimer.singleShot(
                300, self._forcar_pintura_pilula)
        except Exception:
            pass

    # ---------- Cofre na Conversa (v7.4.5) ----------
    def _mascarar_texto_seguro(self, texto):
        try:
            import segredo_conversa as _sc
            return _sc.mascarar_texto(str(texto or ""))
        except Exception:
            return str(texto or "")

    def _contexto_segredo_atual(self):
        # Pedido ativo da fila manda no contexto: a
        # chave colada e daquela servico (v7.6.6).
        try:
            atual = self._fila_chaves().atual
            if atual:
                return atual
        except Exception:
            pass
        ctx = getattr(self, "_contexto_segredo", None)
        if ctx and _time.time() - float(
                getattr(self, "_contexto_segredo_em", 0)
                or 0) <= 1800:
            return ctx
        # Apos reinicio: ultimo pedido do Ultron no
        # historico carregado vale como contexto.
        try:
            import segredo_conversa as _sc
            for entrada in reversed(
                    list(getattr(self, "historico_chat",
                                 []) or [])[-6:]):
                texto = str(entrada[0] or "")
                if entrada[2] == Qt.AlignRight:
                    continue
                servico = _sc.servico_do_texto(texto)
                baixo = texto.lower()
                # So pedido de verdade vira contexto:
                # mencionar senha num aviso nao classifica
                # o proximo segredo colado.
                if servico and servico != "senha_sistema" \
                        and any(p in baixo for p in (
                            "cola aqui", "cole aqui",
                            "cola na conversa",
                            "cola de novo", "cole de novo",
                            "cria uma nova",
                            "chave nova", "sem chave",
                            "chave nao foi aceita",
                            "chave não foi aceita",
                            "chave invalida",
                            "chave inválida",
                            "me passa o token",
                            "me passa a chave",
                            "gera um token",
                            "preciso do token",
                            "preciso da chave",
                            "manda outra chave",
                            "chave recusada pelo",
                            "testa a chave")):
                    return servico
        except Exception:
            pass
        return None

    def _anotar_pedido_segredo(self, texto):
        try:
            import segredo_conversa as _sc
            baixo = str(texto or "").lower()
            if any(p in baixo for p in (
                    "cola aqui", "cole aqui",
                    "cola na conversa", "cola de novo",
                    "cole de novo", "cria uma nova",
                    "chave nova", "sem chave",
                    "chave nao foi aceita",
                    "chave não foi aceita",
                    "chave invalida", "chave inválida",
                    "me passa o token",
                    "me passa a chave", "gera um token",
                    "preciso do token", "preciso da chave",
                    "manda outra chave",
                    "chave recusada pelo",
                    "testa a chave")):
                servico = _sc.servico_do_texto(texto)
                if servico and servico != "senha_sistema":
                    self._contexto_segredo = servico
                    self._contexto_segredo_em = _time.time()
        except Exception:
            pass

    def _balao_usuario_mascarado(self):
        balao_u = QLabel(self._com_hora("••••••••"))
        balao_u.setStyleSheet(
            "background-color: #365314; color: #ecfccb; "
            "padding: 8px 14px; border-radius: 10px; "
            "font-size: %dpx;" % self.tamanho_atual)
        balao_u.setWordWrap(True)
        self._adicionar_balao_chat(balao_u, Qt.AlignRight)

    def _testar_casa_apos_guardar(self):
        def _testar():
            ok = False
            try:
                import casa_ha as _casa
                resultado = _casa.ha_conectado(
                    transporte=getattr(
                        self, "_transporte_ha_teste", None))
                ok = bool(resultado[0]
                          if isinstance(resultado, tuple)
                          else resultado)
                if ok:
                    _casa.cache().invalidar()
                    _casa.cache().atualizar_async()
            except Exception:
                ok = False
            try:
                self.worker.segredo_casa_pronto.emit(ok)
            except Exception:
                pass
        threading.Thread(target=_testar, daemon=True,
                         name="ultron-casa-teste").start()

    def _ao_segredo_casa(self, ok):
        self.enviar_resposta_sistema(
            "Casa conectada, Senhor." if ok else
            "Guardei no cofre, Senhor, mas não "
            "consegui testar agora: Casa sem "
            "resposta. Diz 'testa a chave' depois "
            "ou 'pula'.")

    def _apos_guardar_segredo(self, servico):
        if servico == "groq":
            try:
                self.chave_groq = \
                    carregar_groq_config().get("chave", "")
            except Exception:
                pass
        elif servico == "gemini":
            try:
                self.chave_gemini = \
                    carregar_gemini_config().get("chave", "")
            except Exception:
                pass
        elif servico == "home_assistant":
            self._testar_casa_apos_guardar()

    def _fila_chaves(self):
        fila = getattr(self, "_fila_pedidos_chave", None)
        if fila is None:
            import segredo_conversa as _sc
            fila = _sc.FilaPedidosChave()
            self._fila_pedidos_chave = fila
        return fila

    def pedir_chaves(self, pedidos):
        """Pede chave UMA POR VEZ (v7.6.6): so a
        primeira; as outras esperam colar/testar/
        pular. Devolve a frase mostrada ou ''."""
        try:
            frase = self._fila_chaves().pedir(pedidos)
        except Exception:
            frase = ""
        if frase:
            atual = self._fila_chaves().atual
            if atual:
                self._contexto_segredo = atual
                self._contexto_segredo_em = _time.time()
            self.enviar_resposta_sistema(frase)
        return frase

    # ----- chave pelo Telegram do dono (v7.9.4) -----
    def _uma_por_vez_chave(self):
        trava = getattr(self, "_trava_chave_uma_vez",
                        None)
        if trava is None:
            import chave_telegram as _ct
            trava = _ct.UmaPorVez()
            self._trava_chave_uma_vez = trava
        return trava

    def _destino_telegram_chave(self, contexto):
        """Destino do resultado async pro Telegram do
        dono (chat_id + delete pendente/feito). Sem
        valor nenhum aqui."""
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        return {
            "chat_id": ctx.get("chat_id"),
            "message_id": ctx.get("message_id"),
            "apagada": ctx.get("mensagem_apagada"),
            "avisos": True,
            "conversa_muse": bool(
                ctx.get("conversa_muse")),
        }

    def _enviar_telegram_chave(self, chat_id, frase):
        """Resultado/aviso pro Telegram do dono, em
        thread, mascarado. Nunca valor."""
        servico = getattr(self, "servico_telegram",
                          None)
        if servico is None or chat_id is None \
                or not frase:
            return
        texto = self._mascarar_texto_seguro(frase)

        def _rodar():
            try:
                if hasattr(servico,
                           "enviar_resposta_para"):
                    servico.enviar_resposta_para(
                        chat_id, texto)
                else:
                    servico.enviar_resposta(texto)
            except Exception:
                pass
        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-chave-telegram").start()

    def _apagar_e_avisar_se_falhar(self, contexto,
                                   frase_base=""):
        """Delete ainda nao tentado (deteccao so aqui
        no entalho): apaga ja em thread; se falhar,
        avisa no Telegram pra apagar manualmente e
        considerar exposta. Sem ecoar valor."""
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        if ctx.get("mensagem_apagada") is not None:
            return
        chat_id = ctx.get("chat_id")
        message_id = ctx.get("message_id")
        servico = getattr(self, "servico_telegram",
                          None)
        if servico is None or chat_id is None \
                or message_id is None:
            # Sem como apagar: avisa manual/exposta.
            self._enviar_telegram_chave(
                chat_id,
                (frase_base + " Não consegui apagar a "
                 "mensagem, Senhor: apaga manualmente "
                 "e considera a chave exposta — revoga "
                 "e gera outra.").strip())
            return

        def _rodar():
            apagada = False
            try:
                apagada = bool(
                    servico.apagar_mensagem(
                        chat_id, message_id))
            except Exception:
                apagada = False
            if not apagada:
                try:
                    servico.enviar_resposta_para(
                        chat_id,
                        self._mascarar_texto_seguro(
                            (frase_base + " Não "
                             "consegui apagar a "
                             "mensagem, Senhor: apaga "
                             "manualmente e considera a "
                             "chave exposta — revoga e "
                             "gera outra.").strip()))
                except Exception:
                    pass
        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-chave-apagar").start()

    def _abrir_pagina_oficial_key(self, servico):
        """Abre a pagina OFICIAL de keys no navegador
        dele (v7.9.4). True so se o navegador
        aceitou. Quem gera e ele, na conta dele."""
        try:
            import chave_telegram as _ct
            item = _ct.pagina_oficial(servico)
        except Exception:
            item = None
        if not item:
            return False
        _rotulo, url = item
        abridor = getattr(self, "_abridor_navegador",
                          None)
        try:
            if abridor is not None:
                return bool(abridor(url))
            import webbrowser as _wb
            return bool(_wb.open(url))
        except Exception:
            return False

    def _atender_pedido_key_nova(self, texto, origem,
                                 contexto, papel,
                                 tipo_chat):
        """'procura uma key nova' (v7.9.4): comando
        local, sem cerebro. Abre a pagina oficial e
        guia 1 passo; ele gera na conta dele e cola
        no Telegram do dono ou na Conversa. True se
        atendeu (inclui barrado)."""
        try:
            import chave_telegram as _ct
            import segredo_conversa as _sc
        except Exception:
            return False
        # Resposta curta ao "de qual provedor?".
        esperando = getattr(
            self, "_esperando_provedor_key", None)
        pedido = None
        if esperando and _time.time() - float(
                getattr(self,
                        "_esperando_provedor_key_em",
                        0) or 0) <= 600:
            servico_curto = _ct.provedor_do_texto(
                texto)
            if servico_curto and len(
                    str(texto or "").split()) <= 4 \
                    and not _sc.info_pendente():
                pedido = {"servico": servico_curto}
        if pedido is None:
            pedido = _ct.reconhecer_pedido_key_nova(
                texto,
                contexto_servico=(
                    self._fila_chaves().atual
                    or self._contexto_segredo_atual()))
        if not pedido:
            return False
        # Segunda trava: aprovado barrado, grupo
        # silencio, estranho nem chega aqui.
        if origem == "telegram" and not \
                _ct.pode_aceitar(papel, tipo_chat):
            self._limpar_entradas_chat()
            self._balao_usuario_mascarado()
            if tipo_chat not in ("group", "supergroup",
                                 "channel"):
                try:
                    import telegram_privado as _priv
                    frase = _priv.FRASE_SO_DONO
                except Exception:
                    frase = ("Isso é só do Senhor, não "
                             "faço por aqui.")
                self.enviar_resposta_sistema(
                    frase, falar=False)
            return True
        self._esperando_provedor_key = None
        self._limpar_entradas_chat()
        self._balao_usuario_mascarado()
        self._rota_ultima = {"destino": "local",
                             "motivo": "cofre"}
        try:
            self._atualizar_selo_cerebro("ollama")
        except Exception:
            pass
        servico = pedido.get("servico")
        if not servico:
            self._esperando_provedor_key = True
            self._esperando_provedor_key_em = \
                _time.time()
            self.enviar_resposta_sistema(
                _ct.FRASE_PERGUNTAR_PROVEDOR)
            return True
        # Fila uma por vez: outro provedor esperando
        # primeiro nao mistura.
        atual = self._fila_chaves().atual
        if atual and atual != servico:
            self.enviar_resposta_sistema(
                "Tô esperando a chave do %s primeiro, "
                "Senhor, uma por vez. Cola ela ou diz "
                "'pula' que procuro a do %s."
                % (_sc.ROTULOS.get(atual, atual),
                   _sc.ROTULOS.get(servico, servico)))
            return True
        self._contexto_segredo = servico
        self._contexto_segredo_em = _time.time()
        if _ct.pagina_oficial(servico):
            abriu = self._abrir_pagina_oficial_key(
                servico)
            frase = _ct.frase_guia_key_nova(
                servico, abriu)
        else:
            frase = _ct.frase_sem_pagina(servico)
        self.enviar_resposta_sistema(frase)
        return True

    def _ao_resultado_segredo(self, frase, servico,
                              avancar_fila):
        # Resultado do guardar+testar (thread -> tela).
        # Ok/sem teste avanca a fila e pede a proxima;
        # falhou mantendo antiga NAO repete o pedido
        # em loop (a frase ja diz cola outra ou pula).
        # v7.9.4: libera a trava uma-por-vez e, se o
        # pedido veio do Telegram do dono, o resultado
        # volta pra la tambem (mascarado, sem valor).
        try:
            self._uma_por_vez_chave().liberar()
        except Exception:
            pass
        destino = getattr(
            self, "_destino_chave_telegram", None)
        self._destino_chave_telegram = None
        if frase and destino and destino.get(
                "conversa_muse"):
            try:
                import conversa_muse as _cm_chave
                frase = _cm_chave.para_ultron(frase)
            except Exception:
                pass
        if frase:
            self.enviar_resposta_sistema(frase)
            if destino and destino.get("chat_id") \
                    is not None:
                self._enviar_telegram_chave(
                    destino.get("chat_id"), frase)
        if servico:
            # Diario so aponta pro cofre (v7.6.6):
            # servico + onde + resultado, nunca valor.
            try:
                import modo_vivo as _mv
                import segredo_conversa as _sc
                if frase.startswith("Chave recusada"):
                    titulo = ("Chave do %s recusada; "
                              "antiga mantida"
                              % _sc.ROTULOS.get(
                                  servico, servico))
                elif frase.startswith(
                        "Não consegui guardar"):
                    titulo = ("Chave do %s não "
                              "guardada"
                              % _sc.ROTULOS.get(
                                  servico, servico))
                elif "esperando teste" in frase or \
                        frase.startswith(
                            "Não consegui testar"):
                    titulo = ("Chave do %s esperando "
                              "teste"
                              % _sc.ROTULOS.get(
                                  servico, servico))
                else:
                    titulo = ("Chave do %s no cofre"
                              % _sc.ROTULOS.get(
                                  servico, servico))
                _mv.obter_modo_vivo(
                    janela=self).motor.registrar(
                        "cofre", titulo,
                        resultado=self.
                        _mascarar_texto_seguro(frase),
                        detalhes="Guardada no %s; valor "
                                 "nunca na memoria/diario."
                                 % _sc.onde_fica_cofre(
                                     servico),
                        origem=("telegram" if destino
                                else "conversa"))
            except Exception:
                pass
        if servico == "groq":
            try:
                self.chave_groq = \
                    carregar_groq_config().get("chave", "")
            except Exception:
                pass
        elif servico == "gemini":
            try:
                self.chave_gemini = \
                    carregar_gemini_config().get("chave", "")
            except Exception:
                pass
        elif servico == "home_assistant" and avancar_fila:
            try:
                import casa_ha as _casa
                _casa.cache().invalidar()
                _casa.cache().atualizar_async()
            except Exception:
                pass
        elif servico == "telegram" and avancar_fila:
            try:
                self._iniciar_servicos()
            except Exception:
                pass
        fila = self._fila_chaves()
        if avancar_fila and fila.atual == servico:
            # So avanca depois do ok mostrado acima
            # (v7.7.2): agora pede a proxima, uma so.
            proxima = fila.concluir_atual()
            self._contexto_segredo = fila.atual
            self._contexto_segredo_em = _time.time()
            if proxima:
                self.enviar_resposta_sistema(proxima)
                if destino and destino.get(
                        "chat_id") is not None:
                    self._enviar_telegram_chave(
                        destino.get("chat_id"), proxima)
        elif not avancar_fila and servico and \
                fila.atual in (None, servico):
            # Recusada/sem resposta: continua
            # esperando outra chave (ou "testa a
            # chave"/"pula") do mesmo servico, sem
            # travar o resto e sem pedir em loop.
            self._contexto_segredo = servico
            self._contexto_segredo_em = _time.time()

    def _guardar_e_testar_async(self, det=None, alvo=None,
                                testar_servico=None,
                                telegram_destino=None):
        """Uma por vez (v7.9.4): False se ja ha chave
        testando (quem chama pede pra esperar, sem
        guardar o valor novo). Thread apaga a
        mensagem do Telegram primeiro se ainda nao
        foi apagada, guarda/testa pelo fluxo
        existente e anexa os avisos da nuvem/delete
        na frase final. Valor nunca na frase."""
        try:
            if not self._uma_por_vez_chave().\
                    tentar_ocupar():
                return False
        except Exception:
            pass
        self._destino_chave_telegram = telegram_destino
        servico_tg = getattr(self, "servico_telegram",
                             None)

        def _rodar():
            resultado = {}
            apagada = None
            if telegram_destino:
                apagada = telegram_destino.get("apagada")
                if apagada is None and servico_tg \
                        is not None and \
                        telegram_destino.get(
                            "message_id") is not None:
                    try:
                        apagada = bool(
                            servico_tg.apagar_mensagem(
                                telegram_destino.get(
                                    "chat_id"),
                                telegram_destino.get(
                                    "message_id")))
                    except Exception:
                        apagada = False
                elif apagada is None:
                    apagada = False
            try:
                import segredo_conversa as _sc
                import log_reinicio as _log
                if testar_servico is not None:
                    resultado = _sc.testar_guardada(
                        testar_servico,
                        transporte=getattr(
                            self, "_transporte_chave_teste",
                            None),
                        transporte_ha=getattr(
                            self, "_transporte_ha_teste",
                            None),
                        relatar_erro=(
                            _log.relatar_erro_async))
                elif alvo is not None:
                    resultado = _sc.associar_e_testar(
                        alvo,
                        transporte=getattr(
                            self, "_transporte_chave_teste",
                            None),
                        transporte_ha=getattr(
                            self, "_transporte_ha_teste",
                            None),
                        relatar_erro=(
                            _log.relatar_erro_async))
                else:
                    resultado = _sc.guardar_e_testar(
                        det,
                        transporte=getattr(
                            self, "_transporte_chave_teste",
                            None),
                        transporte_ha=getattr(
                            self, "_transporte_ha_teste",
                            None),
                        relatar_erro=(
                            _log.relatar_erro_async))
            except Exception:
                resultado = {
                    "frase": "Não consegui guardar, "
                             "Senhor: cofre fechado. "
                             "Não mandei pra cérebro "
                             "nenhum. Cola de novo "
                             "quando puder.",
                    "servico": "", "ok": False}
            avancar = resultado.get("avancar_fila")
            if avancar is None:
                avancar = bool(resultado.get("ok")) and \
                    resultado.get("teste") not in (
                        "falhou", "recusada",
                        "inconclusivo")
            frase = str(resultado.get("frase") or "")
            if telegram_destino and \
                    telegram_destino.get("avisos", True):
                try:
                    import chave_telegram as _ct
                    frase = _ct.com_avisos(frase, apagada)
                except Exception:
                    pass
            try:
                self.worker.segredo_resultado.emit(
                    frase,
                    str(resultado.get("servico") or ""),
                    avancar)
            except Exception:
                try:
                    self._uma_por_vez_chave().liberar()
                except Exception:
                    pass
        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-chave-teste").start()
        return True

    def _tratar_segredo_conversa(self, texto, origem,
                                 contexto=None):
        """True = interceptado (nunca cerebro/eco/log).
        v7.9.4: chave pelo Telegram SO do dono pareado
        em chat privado (mensagem ja apagada pelo
        telegram_bot ou apagada aqui); aprovado
        barrado, grupo silencio, estranho nem chega.
        'procura uma key nova' abre a pagina oficial
        e ele gera na conta dele."""
        try:
            import segredo_conversa as _sc
            import chave_telegram as _ct
        except Exception:
            return False
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        papel = ctx.get("papel")
        tipo_chat = ctx.get("tipo_chat")
        # v7.16.4 CRITICO (reteste 22:21): guarda
        # somente-leitura ANTES de casa_ha/TV —
        # "nao desliga nada, so me diz se a tv do
        # quarto ta ligada" desligou a TV porque
        # esta rota prioritaria executava primeiro.
        # Negacao/so-olhar = ler estado, nunca agir.
        try:
            import prova_real as _pr_guard
            _so_leitura = _pr_guard.\
                eh_somente_leitura(texto)
        except Exception:
            _pr_guard, _so_leitura = None, False
        if _so_leitura and _pr_guard is not None:
            if origem == "telegram" and \
                    papel != "dono":
                if tipo_chat in ("group",
                                 "supergroup",
                                 "channel"):
                    self._limpar_entradas_chat()
                    self._balao_usuario_mascarado()
                    return True
                self._limpar_entradas_chat()
                self._balao_usuario_mascarado()
                self.enviar_resposta_sistema(
                    "Isso é só do Senhor, não faço "
                    "por aqui.", falar=False)
                return True
            self._limpar_entradas_chat()
            self._balao_bot_privado(
                ("📱 " + texto)
                if origem == "telegram" else texto)
            try:
                _ok_g, _resp_g = _pr_guard.responder(
                    texto)
            except Exception:
                _ok_g, _resp_g = False, ""
            self.enviar_resposta_sistema(
                _resp_g if _ok_g and _resp_g else
                "Não mexi em nada, Senhor — e não "
                "consegui ler o estado agora.",
                falar=False)
            return True
        telegram_dono = (
            origem == "telegram"
            and _ct.pode_aceitar(papel, tipo_chat))
        telegram_barrado = (
            origem == "telegram" and not telegram_dono)
        destino = (self._destino_telegram_chave(ctx)
                   if telegram_dono else None)

        def _barrar_telegram():
            self._limpar_entradas_chat()
            self._balao_usuario_mascarado()
            self._rota_ultima = {"destino": "local",
                                 "motivo": "cofre"}
            if tipo_chat in ("group", "supergroup",
                             "channel"):
                return True  # grupo: silencio
            try:
                import telegram_privado as _priv
                frase = _priv.FRASE_SO_DONO
            except Exception:
                frase = ("Isso é só do Senhor, não "
                         "faço por aqui.")
            self.enviar_resposta_sistema(
                frase, falar=False)
            return True

        # "procura uma key nova": pagina oficial, ele
        # gera na conta dele (comando local).
        if self._atender_pedido_key_nova(
                texto, origem, ctx, papel, tipo_chat):
            return True
        # "pula/depois" com pedido de chave ativo:
        # avanca a fila sem guardar nada, sem loop.
        # Telegram: so o dono (v7.9.4).
        try:
            fila = self._fila_chaves()
            contexto_pula = fila.atual or \
                self._contexto_segredo_atual()
            if contexto_pula and \
                    _sc.eh_pular_pedido_chave(texto):
                if telegram_barrado:
                    return _barrar_telegram()
                # "pula/depois" sai sem loop (v7.7.2):
                # avanca a fila, limpa o contexto e
                # descarta a nova esperando teste (a
                # antiga ativa continua valendo).
                _sc.descartar_pendente_esperando(
                    contexto_pula)
                proxima = fila.pular_atual() \
                    if fila.atual else ""
                self._contexto_segredo = fila.atual
                self._contexto_segredo_em = _time.time()
                self.enviar_resposta_sistema(
                    proxima or
                    "Beleza, Senhor. Não peço mais agora.")
                return True
        except Exception:
            pass
        # "testa a chave" depois (v7.7.2): testa a
        # guardada/esperando e avisa ok ou pede outra.
        # Telegram: so o dono (v7.9.4).
        try:
            pedido = _sc.pedido_testar_chave(texto)
        except Exception:
            pedido = None
        if pedido:
            servico_teste = pedido[1] or \
                self._fila_chaves().atual or \
                self._contexto_segredo_atual()
            if servico_teste:
                if telegram_barrado:
                    return _barrar_telegram()
                self._limpar_entradas_chat()
                self._balao_usuario_mascarado()
                self._rota_ultima = {
                    "destino": "local",
                    "motivo": "cofre"}
                destino_teste = None
                if telegram_dono:
                    destino_teste = dict(destino)
                    destino_teste["avisos"] = False
                aceitou = self._guardar_e_testar_async(
                    testar_servico=servico_teste,
                    telegram_destino=destino_teste)
                self.enviar_resposta_sistema(
                    ("Testando a chave do %s, Senhor."
                     % _sc.ROTULOS.get(
                         servico_teste, servico_teste))
                    if aceitou else _ct.FRASE_ESPERAR)
                return True
        # Associacao/descarte de pendente vem primeiro.
        # Telegram: so o dono associa/descarta.
        try:
            assoc = _sc.reconhecer_associacao(texto)
        except Exception:
            assoc = None
        if assoc:
            if telegram_barrado:
                return _barrar_telegram()
            self._limpar_entradas_chat()
            self._balao_usuario_mascarado()
            self._rota_ultima = {"destino": "local",
                                 "motivo": "cofre"}
            try:
                self._atualizar_selo_cerebro("ollama")
            except Exception:
                pass
            acao, alvo = assoc
            if acao == "descartar":
                _sc.descartar_pendente()
                self.enviar_resposta_sistema(
                    "Descartei, Senhor.")
                return True
            destino_assoc = None
            if telegram_dono:
                destino_assoc = dict(destino)
                destino_assoc["avisos"] = False
            aceitou = self._guardar_e_testar_async(
                alvo=alvo,
                telegram_destino=destino_assoc)
            self.enviar_resposta_sistema(
                "Recebi, Senhor. Guardando e testando."
                if aceitou else _ct.FRASE_ESPERAR)
            return True
        contexto_servico = self._contexto_segredo_atual()
        ha_tem = None
        try:
            import casa_ha as _casa
            ha_tem = bool(_casa.tem_token())
        except Exception:
            ha_tem = None
        try:
            det = _sc.detectar(
                texto, contexto_servico=contexto_servico,
                ha_tem_token=ha_tem)
        except Exception:
            det = None
        if not det:
            # Segunda linha: padrao antigo do cerebro.
            try:
                if eh_segredo(texto):
                    det = {"servico": None, "valor": "",
                           "ambiguo": True,
                           "alternativas": []}
            except Exception:
                pass
        if not det:
            return False
        self._limpar_entradas_chat()
        self._balao_usuario_mascarado()
        self._rota_ultima = {"destino": "local",
                             "motivo": "cofre"}
        try:
            self._atualizar_selo_cerebro("ollama")
        except Exception:
            pass
        if telegram_barrado:
            # Aprovado/grupo: nunca guarda, nunca ecoa.
            # (telegram_bot ja apagou/barrou; aqui e a
            # segunda trava.)
            if tipo_chat in ("group", "supergroup",
                             "channel"):
                return True
            try:
                import telegram_privado as _priv
                frase = _priv.FRASE_SO_DONO
            except Exception:
                frase = ("Isso é só do Senhor, não "
                         "faço por aqui.")
            self.enviar_resposta_sistema(
                frase, falar=False)
            return True
        if telegram_dono and \
                det.get("servico") == "telegram":
            # Token do proprio bot: excecao mantida.
            apagada = ctx.get("mensagem_apagada")
            frase = _ct.com_avisos(
                _ct.FRASE_TOKEN_BOT, apagada)
            self.enviar_resposta_sistema(frase)
            if apagada is None:
                self._apagar_e_avisar_se_falhar(ctx)
            return True
        if not det.get("valor"):
            frase = _ct.FRASE_PARECE_SEGREDO
            if telegram_dono:
                frase = _ct.com_avisos(
                    frase, ctx.get("mensagem_apagada"))
            self.enviar_resposta_sistema(frase)
            if telegram_dono and ctx.get(
                    "mensagem_apagada") is None:
                self._apagar_e_avisar_se_falhar(ctx)
            return True
        det["contexto_esperado"] = (
            self._fila_chaves().atual or contexto_servico)
        self._contexto_segredo = None
        if det.get("ambiguo") and not telegram_dono:
            # Pendente cifrado + pergunta curta; a
            # resposta dele guarda e testa.
            try:
                ok_guardar, _s, _p = _sc.guardar(det)
            except Exception:
                ok_guardar = False
            self.enviar_resposta_sistema(
                _sc.frase_pendente(
                    ok_guardar,
                    det.get("alternativas") or []))
            return True
        # Dono no Telegram (inclui ambiguo: pendente
        # cifrado + pergunta qual servico, sem guardar
        # solta) e Conversa local: guardar+testar
        # uma por vez pelo fluxo existente.
        aceitou = self._guardar_e_testar_async(
            det=det, telegram_destino=destino)
        if not aceitou:
            # Ja tem chave testando: nao guarda esta,
            # nao mistura servicos. Mensagem apagada
            # (ou apaga agora) e pede pra esperar.
            self.enviar_resposta_sistema(
                _ct.FRASE_ESPERAR)
            if telegram_dono and ctx.get(
                    "mensagem_apagada") is None:
                self._apagar_e_avisar_se_falhar(ctx)
            return True
        if telegram_dono:
            self.enviar_resposta_sistema(
                _ct.frase_recebi(
                    ctx.get("mensagem_apagada")))
        else:
            self.enviar_resposta_sistema(
                "Recebi, Senhor. Guardando e testando.")
        return True

    def _limpar_entradas_chat(self):
        for nome in ("input_cmd", "input_inicio"):
            campo = getattr(self, nome, None)
            if campo is not None:
                try:
                    campo.clear()
                except Exception:
                    pass


    def _enviar_log_reinicio(self, tipo, versao_nova="",
                             origem=""):
        """Log curto pra Muse no correio (v7.4.5), em
        thread, sanitizado, 1 por evento. Sem aviso
        longo na Conversa."""
        def _rodar():
            try:
                import log_reinicio as _log
                abertura_ms = None
                try:
                    abertura_ms = (
                        _tempo_processo.perf_counter()
                        - _INICIO_APP) * 1000.0
                except Exception:
                    pass
                _log.registrar_e_enviar({
                    "tipo": tipo,
                    "versao_nova": versao_nova,
                    "origem": origem,
                    "abertura_ms": abertura_ms,
                    "acertos": [
                        "janela abriu",
                        "serviços iniciados"
                        if getattr(self,
                                   "_servicos_iniciados",
                                   False) else ""],
                    "erros": list(getattr(
                        self, "_erros_abertura", []) or []),
                })
                _log.tentar_pendentes()
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True,
                         name="ultron-log-reinicio").start()

    def _confirmar_abertura(self):
        """Janela de pe e eventos rodando: confirma o marcador
        de atualizacao (habito 1x) e anuncia na Conversa."""
        if not getattr(self, "_marcador_pendente", None):
            return
        self._marcador_pendente = None
        try:
            import atualizador as _atualizador
            marcador = _atualizador.confirmar_marcador()
        except Exception:
            marcador = None
        if not marcador:
            return
        versao = marcador.get("versao") or "versão nova"
        onde_zip = (
            "na pasta do correio"
            if marcador.get("zip_origem") == "correio"
            else "nos Downloads")
        nome_zip = marcador.get("zip_nome") or ""
        aviso = ("Voltei, Senhor." if marcador.get("voltou")
                 else "Atualizei sozinho pra %s, Senhor."
                      % versao)
        try:
            import avisos_muse as _am
            import erros_muse as _em
            _am.avisar_atualizacao(str(versao),erros=len(_em.pendentes())+len(getattr(self,"_erros_abertura",[]) or []))
        except Exception:
            pass
        self._enviar_log_reinicio(
            "atualização", versao_nova=str(versao),
            origem=str(marcador.get("origem_pedido")
                       or marcador.get("zip_origem") or ""))
        try:
            # Sem roubar a tela: se a webcam foi restaurada na
            # Protecao, trocar pra Conversa desligaria a previa.
            self.adicionar_mensagem_ultron(aviso)
        except Exception:
            pass
        if marcador.get("origem_pedido") == "telegram":
            # Resposta ao pedido do celular (v7.1.2):
            # ele mandou "se atualize" pelo Telegram,
            # a confirmacao volta pra la tambem.
            try:
                self._responder_telegram_apos_atualizacao(
                    aviso)
            except Exception:
                pass
        try:
            self.atualizar_contadores_menu()
        except Exception:
            pass

    # ---------- retrato/restauracao de estado (v6.7.8) ----------
    def _retrato_estado_atual(self):
        tela = getattr(self, "tela_protecao", None)
        preview = bool(tela is not None and (
            getattr(tela, "preview_ligada", False)
            or getattr(tela, "_retomar_preview", False)))
        gravacao_manual = False
        modulo = sys.modules.get("webcam_gravacao")
        gravador = getattr(modulo, "_gravador", None) \
            if modulo is not None else None
        if gravador is not None and gravador.ocupado \
                and not gravador.agendamento_id:
            gravacao_manual = True
        modo_vivo_ligado = modo_vivo_pausado = False
        intensidade = ""
        modulo_vivo = sys.modules.get("modo_vivo")
        servico = getattr(modulo_vivo, "_servico", None) \
            if modulo_vivo is not None else None
        if servico is not None:
            estado = servico.estado
            modo_vivo_ligado = bool(estado.get("ligado"))
            modo_vivo_pausado = bool(estado.get("pausado"))
            intensidade = str(estado.get("intensidade") or "")
        else:
            try:
                with open(os.path.join(
                        os.path.dirname(os.path.abspath(
                            __file__)), "modo_vivo.json"),
                        encoding="utf-8") as f:
                    estado = json.load(f)
                modo_vivo_ligado = bool(estado.get("ligado"))
                modo_vivo_pausado = bool(estado.get("pausado"))
                intensidade = str(
                    estado.get("intensidade") or "")
            except Exception:
                pass
        vigia_ligado = False
        modulo_vigia = sys.modules.get("vigia")
        servico_vigia = getattr(modulo_vigia, "_vigia", None) \
            if modulo_vigia is not None else None
        if servico_vigia is not None and servico_vigia.fontes:
            vigia_ligado = True
        else:
            try:
                import webcam_gravacao as _webcam
                vigia_ligado = bool(
                    _webcam.carregar_config().get("modo_vigia"))
            except Exception:
                pass
        olhos_ligados = False
        dormindo = False
        if servico is not None:
            dormindo = bool(
                servico.estado.get("dormindo"))
            olhos_ligados = bool(
                servico.estado.get("olhos_abertos", True)
                and not dormindo)
        return {
            "preview": preview,
            "olhos": olhos_ligados,
            "dormindo": dormindo,
            "gravacao_manual": gravacao_manual,
            "modo_vivo": modo_vivo_ligado,
            "modo_vivo_pausado": modo_vivo_pausado,
            "modo_vivo_intensidade": intensidade,
            "tela": (self.stack.currentIndex()
                     if getattr(self, "stack", None) else None),
            "subaba": (getattr(tela, "subaba_atual", None)
                       if tela is not None else None),
            "vigia_estava_ligado": vigia_ligado,
        }

    def _ligar_preview_restaurado(self, retrato):
        try:
            self.trocar_tela(10, "Proteção")
            tela = getattr(self, "tela_protecao", None)
            if tela is None:
                return False
            if retrato.get("subaba") is not None:
                tela.trocar_subaba(int(retrato["subaba"]))
            tela.ligar_camera(origem="restauracao")
            return bool(getattr(tela, "preview_ligada", False)
                        or getattr(tela, "_retomar_preview",
                                   False))
        except Exception:
            return False

    def _restaurar_preview_adiado(self, retrato):
        if self._ligar_preview_restaurado(retrato):
            self.adicionar_mensagem_ultron(
                "Voltei, Senhor. Olhos e prévia ligados.")
        else:
            self.adicionar_mensagem_ultron(
                "Câmera não abriu ainda, Senhor. "
                "Tentando de novo.")

    def _restaurar_estado_reinicio(self):
        """Servicos ja ligados e pai ja saiu: religa o que
        estava ligado (menos o vigia, que e manual) e avisa
        curto na Conversa."""
        try:
            import estado_reinicio
        except Exception:
            return
        retrato = estado_reinicio.retrato_pendente()
        restaurados = []
        avisos = []
        if retrato is not None:
            # Modo Vivo: retrato manda em ligado/pausado/ritmo;
            # aprendido religa mesmo se estava desligado.
            try:
                import modo_vivo as _mv
                servico = _mv.obter_modo_vivo(janela=self)
                if estado_reinicio.deve_restaurar(
                        "modo_vivo", retrato):
                    servico.estado["ligado"] = True
                    servico.estado["pausado"] = bool(
                        retrato.get("modo_vivo_pausado")) \
                        if retrato.get("modo_vivo") else False
                    if retrato.get("modo_vivo_intensidade"):
                        servico.estado["intensidade"] = \
                            retrato["modo_vivo_intensidade"]
                    servico.motor.salvar()
                    if not servico.estado["pausado"]:
                        servico.iniciar()
                    restaurados.append("modo_vivo")
            except Exception:
                pass
            # Gravacao manual: retoma (agendada ja retomou pelo
            # agendador, se ainda estiver na janela).
            if estado_reinicio.deve_restaurar(
                    "gravacao_manual", retrato):
                try:
                    import webcam_gravacao as _webcam
                    gravador = _webcam.obter_gravador()
                    if not gravador.ocupado:
                        ok, _msg = gravador.iniciar(
                            rotulo="restauracao",
                            origem="restauracao")
                        if ok:
                            restaurados.append(
                                "gravacao_manual")
                    else:
                        restaurados.append("gravacao_manual")
                except Exception:
                    pass
            # Olhos (v7.4.6): religam sozinhos junto,
            # sem ele pedir "abre o olho" — so "dorme"
            # no retrato mantem fechado.
            try:
                import modo_vivo as _mv_olhos
                servico_olhos = _mv_olhos.obter_modo_vivo(
                    janela=self)
                if estado_reinicio.deve_restaurar(
                        "olhos", retrato) or retrato.get(
                        "olhos"):
                    info_olhos = \
                        servico_olhos.garantir_olhos()
                    if info_olhos.get("thread"):
                        restaurados.append("olhos")
            except Exception:
                pass
            # Webcam/preview: volta na tela Protecao, camera
            # ligada (se gravando, a previa retoma ao terminar
            # — prioridade da gravacao, como sempre).
            if estado_reinicio.deve_restaurar("preview", retrato):
                if getattr(self, "stack", None) is None:
                    # Abertura manual: servicos ligam antes da
                    # interface nascer. Adia a previa pra logo
                    # depois da construcao (ver __init__).
                    self._preview_restaurar_pendente = retrato
                    restaurados.append("preview")
                elif self._ligar_preview_restaurado(retrato):
                    restaurados.append("preview")
            estado_reinicio.confirmar_abertura(restaurados)
            if "preview" in restaurados and not getattr(
                    self, "_preview_restaurar_pendente", None):
                avisos.append(
                    "Voltei, Senhor. Olhos e prévia "
                    "ligados.")
            outros = []
            if "gravacao_manual" in restaurados:
                outros.append("a gravação da webcam")
            if "modo_vivo" in restaurados:
                outros.append("o Modo Vivo")
            if outros:
                avisos.append("Também religuei %s, como estava "
                              "antes de reiniciar."
                              % " e ".join(outros))
            if retrato.get("vigia_estava_ligado"):
                avisos.append(
                    "O Modo Vigia estava ligado antes do "
                    "reinício, Senhor, mas deixei ele desligado "
                    "como você prefere — é só mandar 'liga o "
                    "modo vigia'.")
                self._aviso_vigia_retomar = ""
        aviso_vigia = getattr(self, "_aviso_vigia_retomar", "")
        if aviso_vigia:
            avisos.append(aviso_vigia)
            self._aviso_vigia_retomar = ""
        for aviso in avisos:
            if getattr(self, "historico_chat", None):
                self.adicionar_mensagem_ultron(aviso)
            else:
                self._fila_avisos_webcam.append(aviso)

    # ---------- HUD de presenca + selo (v6.9.3) ----------
    def _definir_presenca(self, estado):
        hud = getattr(self, "hud_presenca", None)
        if hud is not None:
            try:
                hud.definir_estado(estado)
            except Exception:
                pass

    def _presenca_falando(self, texto=""):
        """Resposta entrou na Conversa: falando por
        alguns segundos, depois volta a pronto (se nao
        estiver pensando nem ele digitando).
        v7.18.0: avatar reage ao clima da fala
        (rindo na zoacao, conseguindo no sucesso,
        surpreso no erro, repouso no serio)."""
        self._definir_presenca("falando")
        try:
            import personalidade_viva as _pv_fala
            _expr = _pv_fala.expressao_para_fala(
                getattr(self, "_ultima_pergunta_chat", ""),
                texto)
        except Exception:
            _expr = "Falando"
        for avatar in getattr(self, "avatares", []):
            try:
                avatar.set_expressao(_expr)
                avatar.registrar_atividade()
            except Exception:
                pass
        if getattr(self, "_timer_falando", None) is None:
            self._timer_falando = QTimer(self)
            self._timer_falando.setSingleShot(True)
            self._timer_falando.timeout.connect(
                self._presenca_descansar)
        self._timer_falando.start(4000)

    def _presenca_descansar(self):
        if getattr(self, "_pensando", None) is not None:
            self._definir_presenca("pensando")
            return
        digitando = False
        for campo in (getattr(self, "input_cmd", None),
                      getattr(self, "input_inicio", None)):
            try:
                if campo is not None and campo.text().strip():
                    digitando = True
            except Exception:
                pass
        self._definir_presenca(
            "ouvindo" if digitando else "ocioso")
        for avatar in getattr(self, "avatares", []):
            try:
                avatar.set_expressao(
                    "Ouvindo" if digitando else "Repouso")
            except Exception:
                pass

    def _ao_digitar(self, texto):
        # Ouvindo = ele digitando (voz continua
        # desligada; o HUD nao finge microfone).
        if getattr(self, "_pensando", None) is not None:
            return
        self._definir_presenca(
            "ouvindo" if str(texto or "").strip()
            else "ocioso")

    def _atualizar_selo_cerebro(self, provedor=None,
                                falhas=None):
        if provedor:
            self._provedor_em_uso = str(provedor)
        if falhas is not None:
            self._falhas_ultima = falhas
        _par = getattr(self, "_paralelo_ultimo", None)
        if _par and _par.get("selo"):
            texto, local = _par["selo"], False
            tons = self._tons_tema()
            for rotulo in (getattr(self, "lbl_selo_cerebro",
                                   None),
                           getattr(self, "lbl_selo_conversa",
                                   None)):
                if rotulo is not None:
                    try:
                        rotulo.setText(texto)
                    except Exception:
                        pass
            return texto
        try:
            texto, local = selo_rota(
                getattr(self, "_provedor_em_uso", "ollama"),
                getattr(self, "_rota_ultima", None),
                falhas=getattr(self, "_falhas_ultima",
                               None))
        except Exception:
            texto, local = ("⬢ pensei com o Llama "
                            "daqui de casa", True)
        tons = self._tons_tema()
        for rotulo in (getattr(self, "lbl_selo_cerebro",
                               None),
                       getattr(self, "lbl_selo_conversa",
                               None)):
            if rotulo is not None:
                try:
                    rotulo.setText(texto)
                    rotulo.setStyleSheet(
                        "background-color: #18191d; "
                        "color: %s; border: 1px solid %s; "
                        "border-radius: 10px; "
                        "padding: 2px 8px; "
                        "font-size: 11px; "
                        "font-weight: bold;"
                        % (tons["claro"] if local
                           else "#38bdf8",
                           tons["borda"] if local
                           else "#164e63"))
                except Exception:
                    pass
        return texto

    def _selo_curto_pilula(self):
        try:
            _texto, local = selo_cerebro(
                getattr(self, "_provedor_em_uso", "ollama"))
        except Exception:
            local = True
        return "local" if local else "nuvem"

    # ---------- primeiro uso guiado (v6.9.3) ----------
    def _oferecer_primeiro_uso(self):
        try:
            import primeiro_uso as _pu
            if not _pu.deve_oferecer():
                return
            # Madrugada: nao oferece nem marca; tenta de
            # novo em 1 h (e nas proximas aberturas).
            hora = datetime.now().hour
            if hora < 6 or hora >= 23:
                QTimer.singleShot(
                    3600000, self._oferecer_primeiro_uso)
                return
            if getattr(self, "acao_pendente", None):
                QTimer.singleShot(
                    600000, self._oferecer_primeiro_uso)
                return
            _pu.marcar_oferecido()
            self.acao_pendente = {
                "tipo": "primeiro_uso",
                "precisa_confirmar": True, "suave": True}
            self.adicionar_mensagem_ultron(
                _pu.texto_oferta())
        except Exception:
            pass

    def _texto_base_pilula(self):
        # (texto, prioridade, cor) que a pilula mostraria sem
        # letreiro. Prioridade = vigia/mensagem temporaria/
        # musica: essas nao entram na rotacao, tomam a pilula
        # na hora, como sempre foi.
        texto = datetime.now().strftime("%H:%M")
        if getattr(self, "_dormindo", False):
            return ("💤 Dormindo · " + texto, True,
                    "#93c5fd")
        if getattr(self, "_video_telegram_ativo",
                   False):
            return ("● Vídeo ao vivo pro Telegram · "
                    + texto, True, "#f87171")
        try:
            import vigia as modulo_vigia
            if modulo_vigia.obter_vigia().vigiando:
                return "👁 Vigiando · " + texto, True, None
        except Exception:
            pass
        try:
            import time as _t
            if getattr(self, "_pilula_vivo_texto", "") \
                    and _t.time() < getattr(
                        self, "_pilula_vivo_ate", 0):
                texto = self._pilula_vivo_texto
                try:
                    import modo_vivo as _mv_pilula
                    if _mv_pilula.obter_modo_vivo(
                            ).estado.get("olhos_tela", True) \
                            and "👁" not in texto:
                        texto = "👁🖥 " + texto
                except Exception:
                    pass
                return texto, True, None
            import modo_vivo as _mv
            _estado_vivo = _mv.obter_modo_vivo().estado
            if _estado_vivo.get("ligado") \
                    and not _estado_vivo.get("pausado"):
                olhos = "👀 " if _estado_vivo.get(
                    "olhos_abertos", True) else ""
                olhos_tela = "👁🖥 " if _estado_vivo.get(
                    "olhos_tela", True) else "🙈 "
                try:
                    import modo_recursos as _mr_pilula
                    _modo_txt = _mr_pilula.texto_pilula()
                except Exception:
                    _modo_txt = "leve"
                texto = ("%s%s%s · energia %s · %s · "
                         "%s · %s" % (
                    olhos, olhos_tela,
                    _estado_vivo.get("humor", "vivo"),
                    _estado_vivo.get("energia", "?"),
                    _modo_txt,
                    self._selo_curto_pilula(), texto))
                cores_humor = {
                    "animado": "#a3e635", "acordando": "#facc15",
                    "focado": "#38bdf8",
                    "tranquilo": "#34d399",
                    "sonolento": "#818cf8",
                    "cansado": "#818cf8",
                    "satisfeito": "#a3e635",
                    "entediado": "#f472b6",
                    "preocupado": "#fbbf24",
                    "sobrecarregado": "#f87171"}
                cor = cores_humor.get(
                    str(_estado_vivo.get("humor") or "")
                    .lower(), "#a3e635")
                return texto, False, cor
        except Exception:
            pass
        try:
            faixa = obter_faixa_atual()
            if faixa and (faixa.get("status") or "").lower() == "playing" and faixa.get("titulo"):
                titulo = faixa["titulo"]
                if len(titulo) > 30:
                    titulo = titulo[:29] + "…"
                return f"🎵 {titulo}", True, None
        except Exception:
            pass
        return texto, False, None

    def _mostrar_texto_pilula(self, texto, cor=None):
        # v6.9.8: so mexe (e repinta) se o texto/cor mudou
        # de verdade; mudando, forca repintura COMPLETA e
        # limpa da janela+moldura — o rotulo e centrado e
        # muda de largura/posicao a cada item do letreiro,
        # entao repintar so o rotulo deixava o texto velho
        # pra fora da regiao nova, acumulando borrao na
        # janela translucida.
        try:
            if texto == getattr(self, "_pilula_texto_atual",
                                None) \
                    and cor == getattr(
                        self, "_pilula_cor_atual", None) \
                    and not getattr(
                        self, "_pilula_precisa_pintura",
                        False):
                return
            self._pilula_texto_atual = texto
            cor_mudou = cor != getattr(
                self, "_pilula_cor_atual", None)
            self._pilula_cor_atual = cor
            # v7.12.1: pilula nunca corta seco —
            # elide com … no espaco real e o texto
            # inteiro fica no tooltip.
            mostrado = texto
            try:
                _fonte_p = QFont()
                _fonte_p.setPixelSize(12)
                _fonte_p.setBold(True)
                _larg_p = max(
                    120, int(getattr(
                        self, "largura_compacta", 360))
                    - 110)
                mostrado = QFontMetrics(
                    _fonte_p).elidedText(
                        texto, Qt.ElideRight, _larg_p)
            except Exception:
                try:
                    import pilula_estado as _pe
                    mostrado = _pe.elidir_texto(texto)
                except Exception:
                    mostrado = texto
            self.lbl_mini_texto.setText(mostrado)
            if not self.manchete_clicavel():
                self.lbl_mini_texto.setToolTip(
                    texto if mostrado != texto
                    else "")
            if cor_mudou:
                self.lbl_mini_texto.setStyleSheet(
                    "color: %s; font-size: 12px; "
                    "font-weight: bold; border: none;"
                    % (cor or "#e4e4e7"))
            if not getattr(self, "expandido", False):
                self._ativar_layouts_pilula()
                self._repintar_tudo()
        except Exception:
            pass

    # ---------- repintura limpa (v6.9.8) ----------
    def _repintar_tudo(self):
        # Repintura completa: janela (limpa pra
        # transparente no paintEvent), moldura (limpa +
        # fundo/borda) e filhos visiveis. E o quadro
        # limpo que impede desenho acumulado.
        try:
            if not self.isVisible():
                return
            self.update()
            moldura = getattr(self, "moldura", None)
            if moldura is not None:
                moldura.update()
        except Exception:
            pass

    def _agendar_repintura_completa(self):
        # Agora e de novo logo depois: ao acordar do
        # monitor/suspensao o compositor pode entregar a
        # superficie velha no primeiro quadro.
        try:
            QTimer.singleShot(0, self._repintar_tudo)
            QTimer.singleShot(250, self._repintar_tudo)
        except Exception:
            pass

    def _ao_mudar_estado_app(self, estado):
        try:
            if estado == Qt.ApplicationActive:
                self._agendar_repintura_completa()
        except Exception:
            pass

    def paintEvent(self, event):
        # v6.9.8: janela translucida nao apaga a regiao
        # sozinha. Limpa a janela inteira pra transparente
        # antes dos filhos pintarem — nada de pixel velho
        # sobrando nas laterais da pilula nem nos cantos.
        # No imersivo (opaco, tela cheia) nao limpa.
        try:
            if not getattr(self, "_imersivo_tela_cheia",
                           False) and self.testAttribute(
                               Qt.WA_TranslucentBackground):
                pintor = QPainter(self)
                pintor.setCompositionMode(
                    QPainter.CompositionMode_Source)
                pintor.fillRect(self.rect(),
                                QColor(0, 0, 0, 0))
                pintor.end()
        except Exception:
            pass
        super().paintEvent(event)

    def showEvent(self, event):
        # v7.6.6: UM showEvent so (havia dois; o do
        # reclamp era sobrescrito e nunca rodava).
        # Primeiro show (autostart, update, reinicio,
        # volta do stand-by/discreto): geometria
        # assentada e pilula pintada certa ja, sem
        # precisar abrir/fechar.
        super().showEvent(event)
        self._reclamp_janela()
        self._ativar_layouts_pilula()
        self._agendar_pintura_pilula()
        self._agendar_repintura_completa()
        try:
            janela_qt = self.windowHandle()
            if janela_qt is not None and not getattr(
                    self, "_screen_changed_ligado",
                    False):
                self._screen_changed_ligado = True
                janela_qt.screenChanged.connect(
                    lambda *_a: (
                        self._reclamp_janela(),
                        self._agendar_pintura_pilula()))
        except Exception:
            pass

    def changeEvent(self, event):
        # Despertar do monitor/suspensao e volta de
        # minimizado/inativo podem deixar pintura velha:
        # repinta completo ao voltar a ficar visivel/ativa.
        try:
            if event.type() in (QEvent.WindowStateChange,
                                QEvent.ActivationChange):
                if self.isVisible() and not self.isMinimized():
                    self._agendar_pintura_pilula()
                    self._agendar_repintura_completa()
        except Exception:
            pass
        super().changeEvent(event)

    def _atualizar_pilula(self):
        # Pilula recolhida. Sem letreiro: como sempre
        # (relogio/humor/musica). Com letreiro (v6.9.6):
        # gira base -> clima de Itaguai -> manchetes, a
        # cada 6 s; vigia/mensagem/musica furam a fila.
        # v7.1.3: manchete mostrada fica registrada com
        # o link (clicar na pilula / "abre essa noticia"
        # abrem a materia); item sem link nao e clicavel.
        texto, prioridade, cor = self._texto_base_pilula()
        if prioridade or getattr(self, "letreiro_modo",
                                 "desligado") == "desligado":
            self._manchete_pilula = None
            self._atualizar_clique_manchete()
            self._mostrar_texto_pilula(texto, cor)
            return
        try:
            import letreiro as _let
            if self._letreiro_rotacao is None:
                self._letreiro_rotacao = _let.RotacaoLetreiro()
            # Itaguai no letreiro (v7.2.6): manchete
            # local relevante do correio entra na
            # rotacao (leitura local, sem raspagem);
            # Dourados/MS continua no vigia de sempre.
            manchetes_letreiro = list(getattr(
                self, "_letreiro_manchetes", []) or [])
            try:
                import noticias_itaguai as _ita_let
                locais = _ita_let.manchetes_relevantes(
                    _ita_let.manchetes_locais(), limite=2)
                manchetes_letreiro = locais + [
                    m for m in manchetes_letreiro
                    if m.get("titulo") not in {
                        x.get("titulo") for x in locais}]
            except Exception:
                pass
            itens = _let.montar_itens_detalhados(
                self.letreiro_modo,
                clima=getattr(self, "_letreiro_clima", None),
                manchetes=manchetes_letreiro,
                base=texto)
            self._letreiro_rotacao.definir_itens(itens)
            detalhe = self._letreiro_rotacao.atual_detalhe()
            atual = detalhe.get("texto") or texto
            if detalhe.get("tipo") == "noticia" \
                    and detalhe.get("titulo"):
                self._manchete_pilula = {
                    "titulo": detalhe["titulo"],
                    "link": detalhe.get("link") or "",
                    "fonte": detalhe.get("fonte") or "",
                    "hora": detalhe.get("hora") or ""}
                # Link da manchete atual guardado junto
                # do letreiro (v7.1.3).
                _let.registrar_manchete_mostrada(
                    self._manchete_pilula)
            else:
                self._manchete_pilula = None
            self._atualizar_clique_manchete()
            self._mostrar_texto_pilula(
                atual, cor if atual == texto else None)
        except Exception:
            self._manchete_pilula = None
            self._mostrar_texto_pilula(texto, cor)

    # ---------- manchete clicavel (v7.1.3) ----------
    def manchete_clicavel(self):
        manchete = getattr(self, "_manchete_pilula", None)
        return bool(manchete and manchete.get("link")
                    and not getattr(self, "expandido", False))

    def _atualizar_clique_manchete(self):
        try:
            if self.manchete_clicavel():
                dica = ("Clique pra ler a matéria no "
                        "navegador")
                self.moldura.setToolTip(dica)
                self.lbl_mini_texto.setToolTip(dica)
                self.moldura.setCursor(
                    Qt.PointingHandCursor)
            else:
                self.moldura.setToolTip("")
                self.lbl_mini_texto.setToolTip("")
                self.moldura.unsetCursor()
        except Exception:
            pass

    def _agendar_expandir_manchete(self):
        timer = getattr(
            self, "_timer_expandir_manchete", None)
        if timer is not None:
            timer.start(1000)
        else:
            self.expandir(pela_pilula=True)

    def _cancelar_expandir_manchete(self):
        timer = getattr(
            self, "_timer_expandir_manchete", None)
        if timer is not None:
            timer.stop()

    def _expandir_apos_graca_manchete(self):
        # Passou a graca sem clique: painel abre como
        # sempre, se o mouse continua na pilula.
        try:
            if not self.expandido \
                    and self.moldura.underMouse():
                self.expandir(pela_pilula=True)
        except Exception:
            pass

    def abrir_manchete_pilula(self):
        """Clique na pilula com manchete: abre a materia
        no navegador. True se abriu (nao expande)."""
        if not self.manchete_clicavel():
            return False
        self._cancelar_expandir_manchete()
        return self.abrir_manchete_letreiro(
            self._manchete_pilula)

    def abrir_manchete_letreiro(self, manchete):
        try:
            import letreiro as _let
            _let.registrar_manchete_mostrada(manchete)
            abriu = _let.abrir_link(
                (manchete or {}).get("link"),
                abridor=getattr(
                    self, "_abridor_manchete", None))
            if abriu:
                self._registrar_gosto_noticia(
                    manchete, "abrir")
            return abriu
        except Exception:
            return False

    def _registrar_gosto_noticia(self, manchete, sinal):
        """Aprende o gosto dele lendo juntos (v7.1.3):
        clique/abrir/ler vira sinal guardado; de vez
        em quando conta o que aprendeu, em personagem,
        e guarda na memoria-galaxia."""
        try:
            import letreiro as _let
            _gosto, texto = _let.registrar_interesse_noticia(
                manchete, sinal)
        except Exception:
            return
        if not texto:
            return
        try:
            self.adicionar_mensagem_ultron(texto)
        except Exception:
            pass
        try:
            import memoria as _memoria
            _memoria.registrar_aprendizado(
                "gosto de notícias do Carlos", texto,
                fonte="O Jornal do Dia")
        except Exception:
            pass

    # ---------- noticia na Conversa (v7.1.3) ----------
    def comentar_noticia_na_conversa(self, manchete):
        """Clique numa noticia da tela Noticias: leva
        pra Conversa, comenta com resumo curto do
        cerebro (sem inventar fato alem da manchete/
        fonte) e pergunta: leio em voz alta ou abro
        no navegador? 'le'/'abre' executa."""
        try:
            import letreiro as _let
            item = _let.normalizar_manchete(manchete)
        except Exception:
            return False
        if not item["titulo"]:
            return False
        _let.registrar_manchete_mostrada(item)
        self._registrar_gosto_noticia(item, "clique")
        self.trocar_tela(8, "Conversa")
        # Pergunta pendente desde ja: 'abre' digitado
        # enquanto o cerebro pensa tambem vale. Suave:
        # outra conversa expira a pergunta em silencio.
        self.acao_pendente = {
            "tipo": "noticia_ler_ou_abrir", "suave": True,
            "precisa_confirmar": True, "manchete": item}
        meta = item["fonte"] or "letreiro"
        if item["hora"]:
            meta += ", " + item["hora"]
        self.enviar_resposta_sistema(
            "📰 %s (%s). Um instante, Senhor — deixa eu "
            "olhar essa com calma." % (item["titulo"], meta),
            falar=False)
        threading.Thread(
            target=self._thread_resumo_noticia,
            args=(item,), daemon=True).start()
        return True

    def _thread_resumo_noticia(self, manchete):
        resumo = ""
        try:
            import letreiro as _let
            if self._resumidor_noticia is not None:
                resumo = self._resumidor_noticia(manchete)
            else:
                registro = {"provedor": "ollama"}
                resumo = self._chamar_cerebro_chat(
                    _let.prompt_resumo_noticia(manchete),
                    registro)
                if registro.get("sem_cerebro"):
                    resumo = ""
            resumo = _let.limpar_resumo_noticia(resumo)
            if len(resumo) < 15:
                resumo = _let.resumo_local_noticia(manchete)
        except Exception:
            try:
                import letreiro as _let
                resumo = _let.resumo_local_noticia(manchete)
            except Exception:
                resumo = ""
        try:
            self.worker.noticia_comentario_pronto.emit(
                {"manchete": manchete, "resumo": resumo})
        except Exception:
            pass

    def _ao_comentario_noticia(self, payload):
        manchete = (payload or {}).get("manchete") or {}
        resumo = (payload or {}).get("resumo") or ""
        if not resumo:
            return
        # So pergunta se a pendencia continua sendo
        # esta noticia (ele nao mudou de assunto).
        pendente = getattr(self, "acao_pendente", None)
        if not pendente or pendente.get("tipo") \
                != "noticia_ler_ou_abrir":
            self.enviar_resposta_sistema(resumo)
            return
        voz = ""
        try:
            import voz_piper as _voz
            if not _voz.estado()["pronto"]:
                voz = (" Minha voz ainda não está "
                       "baixada; se responder 'lê', deixo "
                       "o texto aqui na Conversa.")
            elif not getattr(self, "voz_ligada", False):
                voz = (" Minha voz está desligada, mas "
                       "leio essa pra você se pedir.")
        except Exception:
            pass
        self.enviar_resposta_sistema(
            "%s\n\nQuer que eu leia a matéria em voz "
            "alta ou abra pra você no navegador, Senhor? "
            "Responde 'lê' ou 'abre'.%s" % (resumo, voz))

    def _responder_noticia_pendente(self, texto):
        """'le'/'abre'/'nao' com pergunta de noticia
        pendente. True se consumiu a mensagem."""
        pendente = getattr(self, "acao_pendente", None)
        if not pendente or pendente.get("tipo") \
                != "noticia_ler_ou_abrir":
            return False
        try:
            import letreiro as _let
            resposta = _let.reconhecer_resposta_noticia(
                texto)
        except Exception:
            resposta = None
        if resposta is None:
            # Outra conversa: pergunta expira em
            # silencio e a mensagem segue normal.
            self.acao_pendente = None
            return False
        manchete = pendente.get("manchete") or {}
        self.acao_pendente = None
        if resposta == "cancelar":
            self.enviar_resposta_sistema(
                "Beleza, Senhor — deixo a matéria "
                "quieta. Ela continua em Notícias "
                "quando quiser.")
        elif resposta == "abrir":
            if self.abrir_manchete_letreiro(manchete):
                self.enviar_resposta_sistema(
                    "Abrindo no seu navegador, Senhor: "
                    "\"%s\". Boa leitura."
                    % manchete.get("titulo", ""))
            else:
                self.enviar_resposta_sistema(
                    "Tentei abrir, Senhor, mas o "
                    "navegador não respondeu agora — ou "
                    "essa manchete está sem link "
                    "guardado. Confere em Notícias → "
                    "Atualizar manchetes.")
        else:  # ler
            self._ler_noticia_em_voz_alta(manchete)
        return True

    def _ler_noticia_em_voz_alta(self, manchete):
        if not (manchete or {}).get("link"):
            self.enviar_resposta_sistema(
                "Essa manchete está sem link guardado, "
                "Carlos — não tenho a matéria pra ler. "
                "Atualiza as manchetes em Notícias que "
                "eu pego os links novos.")
            return
        self._registrar_gosto_noticia(manchete, "ler")
        self.enviar_resposta_sistema(
            "Buscando a matéria pra ler pra você, "
            "Carlos…", falar=False)
        threading.Thread(
            target=self._thread_texto_noticia,
            args=(manchete,), daemon=True).start()

    def _thread_texto_noticia(self, manchete):
        texto = ""
        try:
            import letreiro as _let
            texto = _let.buscar_texto_materia(
                manchete.get("link"),
                buscador=self._buscador_texto_noticia)
        except Exception:
            texto = ""
        try:
            self.worker.noticia_leitura_pronta.emit(
                {"manchete": manchete, "texto": texto})
        except Exception:
            pass

    def _ao_leitura_noticia(self, payload):
        manchete = (payload or {}).get("manchete") or {}
        texto = (payload or {}).get("texto") or ""
        if not texto:
            # Paywall/bloqueio/offline: honesto, e
            # 'abre' continua valendo.
            self.acao_pendente = {
                "tipo": "noticia_ler_ou_abrir",
                "suave": True, "precisa_confirmar": True,
                "manchete": manchete}
            self.enviar_resposta_sistema(
                "Não consegui pegar o texto dessa "
                "matéria, Senhor (o site pode ter "
                "bloqueado ou pedido assinatura) — não "
                "vou inventar a leitura. Quer que eu "
                "abra ela no navegador? Responde "
                "'abre'.")
            return
        falado = False
        if self._falador_noticia is not None:
            try:
                falado = bool(self._falador_noticia(texto))
            except Exception:
                falado = False
        else:
            try:
                import voz_piper as _voz
                if _voz.estado()["pronto"]:
                    # Pedido explicito dele: fala essa,
                    # mesmo com a voz desligada no geral.
                    falado = bool(
                        self._obter_servico_voz().falar(
                            texto, limite=4000,
                            urgente=True,
                            origem="leitura"))
            except Exception:
                falado = False
        trecho = texto[:1800].strip()
        if len(texto) > len(trecho):
            trecho += "…"
        if falado:
            abertura = (
                "Lendo pra você, Senhor: \"%s\". "
                "O texto fica aqui embaixo também."
                % manchete.get("titulo", ""))
        else:
            abertura = (
                "Minha voz não está pronta pra ler em "
                "voz alta, Senhor — deixo a matéria "
                "escrita aqui: \"%s\"."
                % manchete.get("titulo", ""))
        self.enviar_resposta_sistema(
            abertura + "\n\n" + trecho, falar=False)
        # 'abre' continua valendo depois da leitura.
        self.acao_pendente = {
            "tipo": "noticia_ler_ou_abrir", "suave": True,
            "precisa_confirmar": True,
            "manchete": manchete}

    # ---------- letreiro de clima e notícias (v6.9.6) ----------
    def _tick_pilula(self):
        # v7.12.9: tick unico de 6 s da pilula enxuta:
        # rosto vivo + status curto; detalhe no painel.
        # Girar letreiro, texto base (30 s) e repintura
        # de seguranca (60 s) saem daqui, sem timer
        # duplicado rodando na pilula.
        try:
            ritmo = getattr(self, "_ritmo_pilula", None)
            if ritmo is None:
                self._atualizar_pilula()
                return
            acoes = ritmo.avancar(
                expandido=bool(
                    getattr(self, "expandido", False)),
                letreiro_ligado=(
                    getattr(self, "letreiro_modo",
                            "desligado") != "desligado"))
            if acoes["girar_letreiro"]:
                self._girar_letreiro()
            elif acoes["texto_base"]:
                self._atualizar_pilula()
            if acoes["repintar"]:
                self._repintar_tudo()
        except Exception:
            pass

    def _girar_letreiro(self):
        # Pausa com o painel aberto ou mouse em cima da
        # pilula (ele esta lendo/clicando); clicar continua
        # expandindo como sempre (MolduraInterativa).
        try:
            if getattr(self, "letreiro_modo",
                       "desligado") == "desligado":
                return
            if getattr(self, "expandido", False):
                return
            if self.moldura.underMouse():
                return
            if self._letreiro_rotacao is not None:
                self._letreiro_rotacao.avancar()
            self._atualizar_pilula()
        except Exception:
            pass

    def _carregar_letreiro_cache(self):
        # Nasce com o que ja tem guardado: manchetes do
        # cache e clima do clima_cache.json do mapa. Sem
        # cache, gira so base (+clima quando chegar).
        try:
            import letreiro as _let
            cache = _let.carregar_cache_noticias()
            if cache:
                self._letreiro_manchetes = \
                    _let.ordenar_por_gosto(
                        cache["manchetes"])
        except Exception:
            pass
        try:
            import mapa_tempo as _mt
            clima = _mt._carregar_clima_cache()
            if clima:
                self._letreiro_clima = clima
        except Exception:
            pass

    def _talvez_atualizar_letreiro(self, forcar=False,
                                   da_tela_noticias=False):
        # Busca em thread, no maximo a cada 30 min (cache
        # vencido). Offline/feed fora: mantem o cache e
        # tenta de novo no proximo ciclo. Nunca trava a tela.
        # v7.1.3: forcar=True e o "Atualizar manchetes" da
        # tela Noticias (busca mesmo com cache fresco, e
        # mesmo com o letreiro desligado — ele abriu a
        # tela Noticias, quer manchete). da_tela_noticias
        # idem sem forcar. Devolve True se buscou.
        try:
            modo = getattr(self, "letreiro_modo", "desligado")
            if self._letreiro_buscando:
                return False
            if modo == "desligado" and not (
                    forcar or da_tela_noticias):
                return False
            import letreiro as _let
            cache = _let.carregar_cache_noticias()
            quer_noticias = (
                forcar or da_tela_noticias
                or _let.quer_noticias(modo)) and (
                    forcar or _let.cache_vencido(cache))
            quer_clima = False
            if _let.quer_clima(modo):
                clima = getattr(self, "_letreiro_clima", None)
                quer_clima = _let.cache_vencido(
                    {"quando_iso": (clima or {}).get(
                        "quando_iso", ""),
                     "manchetes": [1] if clima else []})
            if not quer_noticias and not quer_clima:
                return False
            self._letreiro_buscando = True

            def _buscar():
                resultado = {}
                try:
                    if quer_noticias:
                        manchetes = _let.buscar_manchetes()
                        if manchetes:
                            _let.salvar_cache_noticias(manchetes)
                            resultado["manchetes"] = manchetes
                    if quer_clima:
                        import mapa_tempo as _mt
                        clima = _mt._buscar_clima()
                        if clima:
                            _mt._salvar_clima_cache(clima)
                            resultado["clima"] = clima
                except Exception:
                    pass
                try:
                    self.worker.letreiro_pronto.emit(resultado)
                except Exception:
                    pass

            threading.Thread(target=_buscar, daemon=True).start()
            return True
        except Exception:
            self._letreiro_buscando = False
            return False

    def _ao_letreiro_pronto(self, resultado):
        self._letreiro_buscando = False
        try:
            if isinstance(resultado, dict):
                if resultado.get("manchetes"):
                    try:
                        import letreiro as _let_gosto
                        self._letreiro_manchetes = \
                            _let_gosto.ordenar_por_gosto(
                                resultado["manchetes"])
                    except Exception:
                        self._letreiro_manchetes = \
                            resultado["manchetes"]
                if resultado.get("clima"):
                    self._letreiro_clima = resultado["clima"]
            self._atualizar_pilula()
            if isinstance(resultado, dict) and \
                    resultado.get("manchetes"):
                self._contar_vigiadas(
                    resultado["manchetes"])
            # Tela Noticias aberta recebe as manchetes
            # novas na hora (v7.1.3).
            tela = getattr(self, "tela_noticias", None)
            if tela is not None and hasattr(
                    tela, "atualizar_manchetes"):
                tela.atualizar_manchetes()
        except Exception:
            pass

    def aplicar_letreiro(self, modo):
        # Chamado pela aba Aparencia ao escolher o modo:
        # salva mesclando com o arquivo atual, ajusta a
        # largura da pilula e gira na hora.
        try:
            import letreiro as _let
            modo = _let.normalizar_modo(modo)
        except Exception:
            modo = "desligado"
        self.letreiro_modo = modo
        self.largura_compacta = 220 if modo == "desligado" else 360
        try:
            dados = carregar_memoria()
            dados["letreiro_modo"] = modo
            salvar_memoria(dados)
            self.dados_memoria = dados
        except Exception:
            pass
        if self._letreiro_rotacao is not None:
            self._letreiro_rotacao.indice = 0
        if not getattr(self, "expandido", False):
            try:
                self.moldura.setFixedSize(
                    self.largura_compacta, self.altura_compacta)
                # v7.6.6: a janela e a pilula; largura
                # nova (220<->360) vale na hora.
                self._reclamp_janela()
                self._agendar_pintura_pilula()
            except Exception:
                pass
        self._talvez_atualizar_letreiro()
        self._atualizar_pilula()
        return modo

    # ---------- voz leve com Piper (v6.9.7) ----------
    def _obter_servico_voz(self):
        servico = getattr(self, "_servico_voz", None)
        if servico is None:
            import voz_piper as _voz
            servico = _voz.ServicoVoz(
                ao_erro=lambda mensagem:
                    self.worker.voz_evento.emit({
                        "tipo": "erro",
                        "mensagem": mensagem}),
                volume=getattr(self, "voz_volume", 90),
                velocidade=getattr(
                    self, "voz_velocidade", "normal"),
                tom=getattr(self, "voz_tom", "normal"),
                pausa=getattr(self, "voz_pausa", "curta"))
            self._servico_voz = servico
        servico.volume = getattr(self, "voz_volume", 90)
        servico.velocidade = getattr(
            self, "voz_velocidade", "normal")
        servico.tom = getattr(self, "voz_tom", "normal")
        servico.pausa = getattr(self, "voz_pausa",
                                "curta")
        return servico

    def _parar_voz(self):
        # Uma voz so (v7.7.8): cala atual e
        # pendentes de qualquer motor/origem.
        servico = getattr(self, "_servico_voz", None)
        if servico is not None:
            try:
                servico.parar()
                return
            except Exception:
                pass
        try:
            import fila_voz as _fila_voz
            _fila_voz.obter_fila().parar_tudo()
        except Exception:
            pass

    def _salvar_config_voz(self):
        try:
            dados = carregar_memoria()
            dados["voz_ativada_736"] = True
            dados["voz_ligada"] = bool(self.voz_ligada)
            dados["voz_volume"] = int(self.voz_volume)
            dados["voz_velocidade"] = self.voz_velocidade
            salvar_memoria(dados)
            self.dados_memoria = dados
        except Exception:
            pass

    # ---------- Palmas (v7.2.6) ----------
    def aplicar_palmas(self, ligado=None,
                       sensibilidade=None):
        """Liga/desliga/sensibilidade, persistindo.
        Desligado por padrao; ligar abre o microfone
        com indicador visivel; nada e gravado."""
        try:
            import palmas as _palmas
            estado = _palmas.salvar_estado(
                ligado=ligado,
                sensibilidade=sensibilidade)
        except Exception:
            return ("Tropecei nas palmas, Senhor — "
                    "não mudei nada.")
        if estado["ligado"]:
            self._iniciar_palmas(estado)
            if self.palmas_erro:
                return ("Liguei a opção, Senhor, mas %s "
                        "— não tô ouvindo de verdade. "
                        "Confere o microfone e tenta de "
                        "novo." % self.palmas_erro)
            return ("Palmas ligadas, Senhor "
                    "(sensibilidade %s): bate duas "
                    "palmas que eu acordo. O indicador "
                    "mostra o microfone ouvindo e nada "
                    "é gravado."
                    % estado["sensibilidade"])
        self._parar_palmas()
        return ("Palmas desligadas, Senhor — "
                "microfone fechado.")

    def _iniciar_palmas(self, estado=None):
        try:
            import palmas as _palmas
            estado = estado or _palmas.carregar_estado()
            if not estado.get("ligado"):
                return False
            if self._escuta_palmas is None:
                self._escuta_palmas = _palmas.EscutaPalmas(
                    ao_acordar=lambda: self.worker
                    .palmas_evento.emit({"tipo": "acordar"}),
                    ao_estado=lambda ouvindo, texto:
                    self.worker.palmas_evento.emit({
                        "tipo": "estado",
                        "ouvindo": ouvindo,
                        "texto": texto}),
                    sensibilidade=estado["sensibilidade"])
            else:
                self._escuta_palmas.detector \
                    .definir_sensibilidade(
                        estado["sensibilidade"])
            ok = self._escuta_palmas.iniciar()
            self.palmas_erro = self._escuta_palmas.erro \
                if not ok else ""
            return ok
        except Exception:
            self.palmas_erro = ("não consegui abrir o "
                                "microfone")
            return False

    def _parar_palmas(self):
        try:
            if self._escuta_palmas is not None:
                self._escuta_palmas.parar()
        except Exception:
            pass
        self.palmas_ouvindo = False
        self.palmas_erro = ""
        self._atualizar_indicador_palmas()

    def _atualizar_indicador_palmas(self):
        lbl = getattr(self, "lbl_mic_palmas", None)
        if lbl is not None:
            try:
                lbl.setVisible(bool(
                    getattr(self, "palmas_ouvindo",
                            False)))
            except Exception:
                pass
        # Pagina Voz (aba Ultron) acompanha.
        try:
            aba = self._tab_voz()
            if aba is not None and hasattr(
                    aba, "atualizar_palmas"):
                aba.atualizar_palmas()
        except Exception:
            pass

    def _ao_palmas_evento(self, evento):
        evento = evento or {}
        if evento.get("tipo") == "estado":
            self.palmas_ouvindo = bool(
                evento.get("ouvindo"))
            if not self.palmas_ouvindo and evento.get(
                    "texto"):
                self.palmas_erro = str(evento["texto"])
            elif self.palmas_ouvindo:
                self.palmas_erro = ""
            self._atualizar_indicador_palmas()
            return
        if evento.get("tipo") == "acordar":
            # Duas palmas: acorda do stand-by/pilula.
            self.expandir()
            self._definir_presenca("ouvindo")
            try:
                self.adicionar_mensagem_ultron(
                    "Ouvi as duas palmas, Senhor — "
                    "acordei. Manda aí, senhor.")
            except Exception:
                pass

    def aplicar_voz(self, ligada=None, volume=None,
                    velocidade=None):
        """Chamado pela aba Voz e pelo chat. Devolve a
        mensagem pra mostrar ('' = sem recado). Ligar sem
        a voz baixada nao liga: mostra o passo a passo."""
        try:
            import voz_piper as _voz
        except Exception:
            return ("O módulo da voz não carregou nesta "
                    "cópia, Senhor — sigo por escrito.")
        if volume is not None:
            self.voz_volume = _voz.normalizar_volume(volume)
        if velocidade is not None:
            self.voz_velocidade = \
                _voz.normalizar_velocidade(velocidade)
        mensagem = ""
        if ligada is not None:
            if ligada and not _voz.estado()["pronto"]:
                # Ligada por padrao, mas sem modelo nao
                # finge: confessa curto e guia o download.
                self.voz_ligada = True
                mensagem = _voz.texto_falta()
            elif ligada:
                self.voz_ligada = True
                self._voz_aviso_falta = False
                self._voz_falhou = False
                mensagem = "Voz ligada, Senhor."
            else:
                self.voz_ligada = False
                self._parar_voz()
                mensagem = (
                    "Voz desligada, Senhor. "
                    "'Volta a falar' religa.")
        self._salvar_config_voz()
        if getattr(self, "_servico_voz", None) is not None:
            self._obter_servico_voz()
        return mensagem

    def testar_voz(self):
        """Botao Testar voz / comando 'testa a voz': fala
        a frase de teste mesmo com a voz desligada (foi
        clique/pedido explicito dele)."""
        try:
            import voz_piper as _voz
        except Exception:
            return ("O módulo da voz não carregou nesta "
                    "cópia, Senhor — sigo por escrito.")
        if not _voz.estado()["pronto"]:
            return _voz.texto_falta()
        self._voz_falhou = False
        self._obter_servico_voz().falar_frases(
            list(_voz.FRASES_TESTE), urgente=True,
            origem="teste")
        return "Falando o teste, Senhor."

    def baixar_voz(self):
        """Download do Piper + voz: SO daqui, com o clique
        dele na aba Voz. Roda em thread, progresso por
        sinal, sem travar a tela."""
        try:
            import voz_piper as _voz
        except Exception:
            return ("O módulo da voz não carregou nesta "
                    "cópia, Senhor — sigo por escrito.")
        if getattr(self, "_baixando_voz", False):
            return ("Já estou baixando a voz, Senhor — "
                    "acompanha na barra aqui embaixo.")
        _est_voz = _voz.estado()
        if _est_voz["pronto"]:
            return (_voz.texto_estado_voz(_est_voz)
                    + " É só apertar \"Testar voz\".")
        self._baixando_voz = True

        def _progresso(pct, rotulo):
            try:
                self.worker.voz_evento.emit({
                    "tipo": "progresso", "pct": pct,
                    "rotulo": rotulo})
            except Exception:
                pass

        def _rodar():
            try:
                ok, mensagem = _voz.baixar_e_instalar(
                    progresso=_progresso)
            except Exception:
                ok, mensagem = False, (
                    "O download da voz tropeçou, Senhor "
                    "— nada foi instalado e continuo por "
                    "escrito. Confere a internet e clica "
                    "em baixar de novo.")
            self._registrar_diario_tema(
                "voz_catalogo",
                "Piper + voz pt-BR baixados do "
                "catálogo (fonte oficial)" if ok else
                "Piper + voz pt-BR — não baixou",
                motivo=mensagem[:160])
            try:
                self.worker.voz_evento.emit({
                    "tipo": "download_fim", "ok": ok,
                    "mensagem": mensagem})
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()
        _falta = _est_voz.get("falta") or []
        _o_que = ("só a voz em português"
                  if _falta == ["voz"] else
                  "só o Piper" if _falta == ["piper"]
                  else "o Piper + a voz em português")
        return ("Baixando %s, Senhor — acompanha na "
                "barra aqui e eu aviso na Conversa "
                "quando terminar." % _o_que)


    # ---------- Modelos/motores/ouvido (v7.4.5) ----------
    def _download_voz_generico(self, rotulo, funcao,
                               diario=None):
        if getattr(self, "_baixando_voz", False):
            return "Já estou baixando, Senhor."
        self._baixando_voz = True
        self._cancelar_download_voz = False

        def _progresso(pct, texto=""):
            try:
                self.worker.voz_evento.emit({
                    "tipo": "progresso", "pct": pct,
                    "rotulo": texto or rotulo})
            except Exception:
                pass

        def _cancelado():
            return bool(getattr(
                self, "_cancelar_download_voz", False))

        def _rodar():
            try:
                ok, mensagem = funcao(_progresso, _cancelado)
            except Exception:
                ok, mensagem = False, "Falhou, Senhor."
            if diario:
                # Diario honesto (v7.7.5): baixou ou
                # nao baixou, sem segredo.
                self._registrar_diario_tema(
                    "voz_catalogo",
                    diario if ok else
                    diario + " — não baixou",
                    motivo=mensagem[:160])
            try:
                self.worker.voz_evento.emit({
                    "tipo": "download_fim", "ok": ok,
                    "mensagem": mensagem})
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True,
                         name="ultron-download-voz").start()
        return "Baixando, Senhor."

    def cancelar_download_voz(self):
        self._cancelar_download_voz = True
        return "Cancelando, Senhor."

    def baixar_modelo_voz(self, nome):
        import voz_piper as _voz
        item = next((i for i in _voz.catalogo_piper()
                     if i["id"] == nome), {})
        return self._download_voz_generico(
            "Baixando modelo...",
            lambda prog, canc: _voz.baixar_modelo(
                nome, progresso=prog, cancelado=canc),
            diario="Voz baixada do catálogo: %s "
                   "(Piper, ~%s MB, fonte oficial)"
                   % (item.get("rotulo", nome),
                      item.get("tamanho_mb", "?")))

    def baixar_tres_vozes_oficiais(self):
        """Botao/comando confirmado (v7.8.2): baixa
        Faber/Cadu/Jeff medium em thread, progresso
        na aba Voz, sem travar tela/olhos e sem
        trocar a voz atual. Diario so metadado."""
        import voz_piper as _voz
        est = _voz.estado_tres_oficiais()
        if not est["faltando"]:
            return ("As 3 vozes oficiais já estão "
                    "no PC, Senhor. Testa cada uma "
                    "aqui na lista.")
        return self._download_voz_generico(
            "Baixando as 3 vozes oficiais...",
            lambda prog, canc:
                _voz.baixar_tres_oficiais(
                    progresso=prog, cancelado=canc),
            diario="3 vozes pt-BR oficiais baixadas "
                   "pra testar: Faber, Cadu, Jeff "
                   "(Piper medium, ~63 MB cada, "
                   "fonte oficial; voz atual nao "
                   "trocada)")

    def _calar_voz_pra_troca(self):
        # Troca de motor/modelo (v7.7.8): o antigo
        # nao fica falando em paralelo — cala a
        # fila inteira e encerra orfao de TTS.
        self._parar_voz()
        try:
            import fila_voz as _fila_voz
            _fila_voz.matar_orfaos_tts()
        except Exception:
            pass

    def usar_modelo_voz(self, nome):
        import voz_piper as _voz
        itens = {i["id"]: i for i in _voz.listar_modelos()}
        item = itens.get(nome) or {}
        if not item.get("instalado"):
            return "Modelo não instalado, Senhor."
        self._calar_voz_pra_troca()
        if _voz.definir_modelo_ativo(nome):
            # v7.6.8: escolher modelo Piper volta o
            # motor pro Piper (senao Edge/Kokoro ativo
            # continuava falando e a troca era mentira).
            try:
                import motores_voz as _motores
                _motores.definir_motor_ativo("piper")
            except Exception:
                pass
            self._servico_voz = None
            self._registrar_diario_tema(
                "voz_mordomo",
                "Voz escolhida: %s (Piper)"
                % item.get("rotulo", nome),
                motivo="escolha do Senhor apos testar; "
                       "testar nao tinha trocado nada")
            return ("Voz trocada pra %s, Senhor."
                    % item.get("rotulo", nome))
        return "Não consegui trocar, Senhor."

    def testar_modelo_voz(self, nome):
        import voz_piper as _voz
        itens = {i["id"]: i for i in _voz.listar_modelos()}
        item = itens.get(nome) or {}
        if not item.get("instalado"):
            return "Modelo não instalado, Senhor."
        est = _voz.estado()
        if not est["comando"]:
            return "Falta o Piper, Senhor."
        servico = _voz.ServicoVoz(
            binario=est["comando"], modelo=item["caminho"],
            volume=getattr(self, "voz_volume", 90),
            velocidade=getattr(self, "voz_velocidade",
                               "mordomo"),
            tom=getattr(self, "voz_tom", "normal"),
            pausa=getattr(self, "voz_pausa", "curta"))
        _voz.registrar_ultima_testada(
            "modelo:" + nome,
            item.get("rotulo", nome) + " (Piper)")
        servico.falar_frases(
            list(_voz.FRASES_TESTE), urgente=True,
            origem="teste")
        return ("Testando %s, Senhor. Não salvei "
                "nada — Salvar embaixo grava."
                % item.get("rotulo", nome))

    def desinstalar_modelo_voz(self, nome):
        import voz_piper as _voz
        ok, mensagem, _lib = _voz.desinstalar_modelo(nome)
        if ok:
            self._servico_voz = None
            self._registrar_diario_tema(
                "voz_catalogo",
                "Voz desinstalada: %s" % nome,
                motivo="ordem do Senhor; so ela saiu")
        return mensagem

    # ---------- voz manual (v7.8.1) ----------
    def adicionar_voz_manual(self, caminho_onnx,
                             caminho_json):
        """Botao da aba Voz: verificar + testar
        falando + salvar roda em thread (tela e
        olhos livres); resultado volta por
        voz_evento pra aba e pra Conversa. Diario
        so metadado (nome/tamanho/idioma), nunca
        caminho inteiro."""
        if getattr(self, "_adicionando_voz_manual",
                   False):
            return ("Já estou verificando uma voz, "
                    "Senhor. Espera ela terminar.")
        self._adicionando_voz_manual = True

        def _rodar():
            info = {}
            try:
                import voz_piper as _voz
                ok, mensagem, info = \
                    _voz.adicionar_voz_manual(
                        caminho_onnx, caminho_json,
                        volume=getattr(
                            self, "voz_volume", 90),
                        velocidade=getattr(
                            self, "voz_velocidade",
                            "mordomo"),
                        tom=getattr(
                            self, "voz_tom", "normal"),
                        pausa=getattr(
                            self, "voz_pausa", "curta"))
            except Exception:
                ok, mensagem = False, (
                    "Tropecei verificando a voz, "
                    "Senhor. Nada salvei.")
            self._adicionando_voz_manual = False
            rotulo = info.get("rotulo") or "manual"
            self._registrar_diario_tema(
                "voz_manual",
                ("Voz manual adicionada: %s (Piper, "
                 "~%s MB, idioma %s)"
                 % (rotulo,
                    info.get("tamanho_mb", "?"),
                    info.get("idioma")
                    or "não confirmado"))
                if ok else
                "Voz manual não adicionada: %s"
                % rotulo,
                motivo=mensagem[:160])
            try:
                self.worker.voz_evento.emit({
                    "tipo": "download_fim", "ok": ok,
                    "mensagem": mensagem})
            except Exception:
                pass

        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-voz-manual").start()
        return ("Verificando os dois arquivos e "
                "testando a voz falando, Senhor. "
                "Só salvo se ela passar.")

    def remover_voz_manual(self, nome):
        import voz_piper as _voz
        ok, mensagem, _lib = _voz.remover_voz_manual(
            nome)
        if ok:
            self._servico_voz = None
            self._registrar_diario_tema(
                "voz_manual",
                "Voz manual removida: %s" % nome,
                motivo="ordem do Senhor; so ela saiu")
        return mensagem

    def baixar_motor(self, motor):
        import motores_voz as _motores
        item = next((m for m in _motores.catalogo()
                     if m["id"] == motor), {})
        return self._download_voz_generico(
            "Baixando motor...",
            lambda prog, canc: _motores.instalar(
                motor, progresso=prog, cancelado=canc),
            diario="Motor de voz baixado do catálogo: "
                   "%s (~%s MB, fonte oficial)"
                   % (item.get("rotulo", motor),
                      item.get("tamanho_mb", "?")))

    def usar_motor(self, motor, voz=None):
        self._calar_voz_pra_troca()
        import motores_voz as _motores
        if motor != "piper" and not _motores.instalado(motor):
            return "Motor não instalado, Senhor."
        if voz:
            _motores.definir_voz_do_motor(motor, voz)
        if _motores.definir_motor_ativo(motor):
            self._registrar_diario_tema(
                "voz_mordomo",
                "Motor de voz escolhido: %s%s"
                % (motor, (" " + voz) if voz else ""),
                motivo="escolha do Senhor apos testar")
            return ("Voltei ao Piper, Senhor."
                    if motor == "piper" else
                    "Motor trocado, Senhor.")
        return "Não consegui trocar, Senhor."

    def testar_motor(self, motor, voz=None):
        def _rodar():
            try:
                import motores_voz as _motores
                import voz_piper as _voz_t
                _rotulo = next(
                    (m["rotulo"] for m in
                     _motores.listar()
                     if m["id"] == motor), motor)
                if voz:
                    _rotulo = "%s %s" % (_rotulo, voz)
                _voz_t.registrar_ultima_testada(
                    "motor:" + motor
                    + ((":" + voz) if voz else ""),
                    _rotulo)
                _ok, mensagem = _motores.testar(
                    motor, voz=voz,
                    tom=getattr(self, "voz_tom",
                                "normal"),
                    velocidade=getattr(
                        self, "voz_velocidade",
                        "mordomo"))
            except Exception:
                mensagem = ("Teste falhou, Senhor. "
                            "Nada troquei.")
            try:
                self.worker.voz_evento.emit({
                    "tipo": "download_fim", "ok": True,
                    "mensagem": mensagem})
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True,
                         name="ultron-teste-motor").start()
        return ("Testando na nuvem, Senhor."
                if motor == "edge" else "Testando, Senhor.")

    # ---------- candidatas mordomo (v7.6.8) ----------
    def testar_candidata_voz(self, chave):
        tipo, _, ident = str(chave or "").partition(":")
        if tipo == "modelo":
            return self.testar_modelo_voz(ident)
        if tipo == "motor":
            motor_id, _, voz_id = ident.partition(":")
            return self.testar_motor(motor_id, voz_id or None)
        return "Candidata desconhecida, Senhor."

    def usar_candidata_voz(self, chave):
        tipo, _, ident = str(chave or "").partition(":")
        if tipo == "modelo":
            return self.usar_modelo_voz(ident)
        if tipo == "motor":
            motor_id, _, voz_id = ident.partition(":")
            return self.usar_motor(motor_id, voz_id or None)
        return "Candidata desconhecida, Senhor."

    def baixar_candidata_voz(self, chave):
        # So chega aqui apos o sim explicito da tela
        # (2o clique com tamanho). Um por vez: o
        # _download_voz_generico ja barra paralelo.
        tipo, _, ident = str(chave or "").partition(":")
        if tipo == "modelo":
            return self.baixar_modelo_voz(ident)
        if tipo == "motor":
            # Baixar e do motor (voz nao tem arquivo).
            return self.baixar_motor(
                ident.partition(":")[0])
        return "Candidata desconhecida, Senhor."

    def desinstalar_candidata_voz(self, chave):
        tipo, _, ident = str(chave or "").partition(":")
        if tipo == "modelo":
            return self.desinstalar_modelo_voz(ident)
        if tipo == "motor":
            return self.desinstalar_motor(
                ident.partition(":")[0])
        return "Candidata desconhecida, Senhor."

    # ---------- rodape Testar/Salvar (v7.7.5) ----------
    def testar_rodape_voz(self):
        """Botao Testar do rodape: frase padrao na
        ultima testada (ou na em uso), sem salvar
        nem trocar a escolha."""
        import voz_piper as _voz
        ultima = _voz.ultima_testada()
        chave = ultima.get("chave") or ""
        cand = next((c for c in _voz.candidatas_mordomo()
                     if c["chave"] == chave), None)
        if cand and cand["instalado"]:
            return self.testar_candidata_voz(chave)
        return self.testar_voz()

    def salvar_rodape_voz(self, ajuste_pendente=None):
        """Botao Salvar do rodape: grava ajuste
        pendente e/ou a ultima voz testada como
        escolha. Nada pendente = confessa curto,
        sem fingir que salvou."""
        import voz_piper as _voz
        mudou = False
        if isinstance(ajuste_pendente, dict) \
                and ajuste_pendente:
            self.salvar_ajustes_voz(
                ajuste_pendente.get("tom"),
                ajuste_pendente.get("pausa"),
                ajuste_pendente.get("velocidade"))
            mudou = True
        ultima = _voz.ultima_testada()
        chave = ultima.get("chave") or ""
        cand = next((c for c in _voz.candidatas_mordomo()
                     if c["chave"] == chave), None)
        if cand and cand["instalado"] \
                and not cand["ativo"]:
            resultado = self.usar_candidata_voz(chave)
            if resultado.startswith(
                    ("Modelo não", "Motor não",
                     "Não consegui")):
                return resultado
            mudou = True
        if mudou:
            return "Voz salva, Senhor."
        return "Nada mudou, Senhor."

    # ---------- comando por nome (v7.7.5) ----------
    def _candidata_por_chave(self, chave):
        import voz_piper as _voz
        cand = next((c for c in _voz.candidatas_mordomo()
                     if c["chave"] == chave), None)
        if cand:
            return cand
        # Motor pelo nome, sem voz: vale a voz
        # escolhida dele (ou a padrao do motor).
        tipo, _, ident = str(chave or "").partition(":")
        if tipo == "motor" and ":" not in ident:
            if ident == "piper":
                ativa = next(
                    (c for c in _voz.candidatas_mordomo()
                     if c["tipo"] == "modelo"
                     and c["ativo"]), None)
                if ativa:
                    return ativa
                est = _voz.estado()
                return {"chave": "motor:piper",
                        "tipo": "motor", "id": "piper",
                        "rotulo": "Piper",
                        "tamanho_mb": 90,
                        "instalado": est["pronto"],
                        "ativo": True, "externo": False,
                        "nuvem": False, "pesado": False}
            import motores_voz as _motores
            voz = _motores.voz_do_motor(ident)
            return next(
                (c for c in _voz.candidatas_mordomo()
                 if c["chave"] == "motor:%s:%s"
                 % (ident, voz)), None)
        return None

    def _comando_voz_nomeada(self, comando):
        """Local, sem cerebro. Baixar/desinstalar
        pede o sim com tamanho antes (pendente);
        testar nao salva; usar salva. Aprovado e
        barrado antes (bot privado); estranho,
        silencio."""
        acao = comando.get("acao")
        if "ambiguo" in comando:
            genero = comando.get("ambiguo") or ""
            if genero == "feminina":
                pergunta = ("Qual feminina, Senhor? "
                            "Francisca ou Thalita "
                            "(nuvem), ou Dora (local "
                            "pesada).")
            elif genero == "masculina":
                pergunta = ("Qual masculina, Senhor? "
                            "Faber, Cadu, Jeff, "
                            "Edresson, Antonio, Alex "
                            "ou Santa.")
            else:
                pergunta = ("Qual voz, Senhor? Faber, "
                            "Cadu, Jeff, Edresson, "
                            "Antonio, Francisca, "
                            "Thalita, Alex, Santa "
                            "ou Dora.")
            self.enviar_resposta_sistema(
                pergunta, falar=False)
            return
        chave = comando.get("chave") or ""
        cand = self._candidata_por_chave(chave)
        if cand is None:
            self.enviar_resposta_sistema(
                "Não achei essa voz no catálogo, "
                "Senhor.", falar=False)
            return
        rotulo = cand["rotulo"]
        if acao == "baixar":
            if cand["instalado"]:
                self.enviar_resposta_sistema(
                    "%s já está instalada, Senhor. "
                    "Diz 'testa a voz' dela ou 'usa'."
                    % rotulo, falar=False)
                return
            self._voz_pendente = {
                "acao": "baixar", "chave": cand["chave"]}
            aviso = (" Nuvem: o texto sai do PC."
                     if cand.get("nuvem") else
                     " Pesada pro A10, pode demorar."
                     if cand.get("pesado") else "")
            self.enviar_resposta_sistema(
                "Baixo %s (~%d MB, fonte oficial), "
                "Senhor?%s Diz 'sim' que eu baixo."
                % (rotulo, cand["tamanho_mb"], aviso),
                falar=False)
            return
        if acao == "desinstalar":
            if not cand["instalado"]:
                self.enviar_resposta_sistema(
                    "%s não está instalada, Senhor."
                    % rotulo, falar=False)
                return
            if cand["ativo"]:
                self.enviar_resposta_sistema(
                    "%s está em uso, Senhor. Troca de "
                    "voz antes que eu desinstalo."
                    % rotulo, falar=False)
                return
            if cand.get("externo"):
                self.enviar_resposta_sistema(
                    "%s já era do PC, Senhor. Não "
                    "apago o que não instalei."
                    % rotulo, falar=False)
                return
            self._voz_pendente = {
                "acao": "desinstalar",
                "chave": cand["chave"]}
            aviso = (" Apaga o motor inteiro."
                     if cand["tipo"] == "motor"
                     else " Só ela sai.")
            self.enviar_resposta_sistema(
                "Desinstalo %s, Senhor?%s Diz 'sim'."
                % (rotulo, aviso), falar=False)
            return
        if acao == "testar":
            if not cand["instalado"]:
                self.enviar_resposta_sistema(
                    "%s não está instalada, Senhor. "
                    "Diz 'baixa a voz' dela que eu "
                    "peço o sim com o tamanho."
                    % rotulo, falar=False)
                return
            self.enviar_resposta_sistema(
                self.testar_candidata_voz(
                    cand["chave"]), falar=False)
            return
        if acao == "usar":
            if not cand["instalado"]:
                self.enviar_resposta_sistema(
                    "%s não está instalada, Senhor. "
                    "Baixa primeiro." % rotulo,
                    falar=False)
                return
            if cand["ativo"]:
                self.enviar_resposta_sistema(
                    "%s já está em uso, Senhor."
                    % rotulo, falar=False)
                return
            self.enviar_resposta_sistema(
                self.usar_candidata_voz(cand["chave"]),
                falar=False)
            return

    def _confirmar_voz_pendente(self, texto):
        """Sim/nao do baixar/desinstalar por chat.
        True se consumiu; outra frase limpa a
        pendencia e segue normal (nao rouba)."""
        pendente = getattr(self, "_voz_pendente", None)
        if not pendente:
            return False
        import voz_piper as _voz
        t = _voz._sem_acento(texto).lower().strip(" .!?")
        if t in ("sim", "pode", "confirma", "confirmo",
                 "pode baixar", "baixa", "desinstala",
                 "sim pode"):
            self._voz_pendente = None
            if pendente["acao"] == "baixar_tres":
                mensagem = \
                    self.baixar_tres_vozes_oficiais()
            elif pendente["acao"] == "baixar":
                mensagem = self.baixar_candidata_voz(
                    pendente["chave"])
            else:
                mensagem = self.desinstalar_candidata_voz(
                    pendente["chave"])
            self.enviar_resposta_sistema(
                mensagem, falar=False)
            return True
        if t in ("nao", "cancela", "cancelar", "deixa",
                 "deixa pra la", "agora nao"):
            self._voz_pendente = None
            self.enviar_resposta_sistema(
                "Deixei pra lá, Senhor. Nada baixei "
                "nem apaguei.", falar=False)
            return True
        self._voz_pendente = None
        return False

    def testar_ajustes_voz(self, tom, pausa,
                           velocidade):
        """Testa ajuste pendente SEM salvar (v7.6.8):
        mesma frase, voz ativa, tom/pausa/velocidade
        do teste. Salvar e outro botao/comando."""
        try:
            import voz_piper as _voz
        except Exception:
            return "Módulo da voz não carregou, Senhor."
        if not _voz.estado()["pronto"]:
            return _voz.texto_falta()
        servico = _voz.ServicoVoz(
            volume=getattr(self, "voz_volume", 90),
            velocidade=velocidade, tom=tom, pausa=pausa)
        servico.falar_frases(
            list(_voz.FRASES_TESTE), urgente=True,
            origem="teste")
        return ("Testando o ajuste, Senhor. Ainda "
                "não salvei nada.")

    def salvar_ajustes_voz(self, tom, pausa,
                           velocidade):
        import voz_piper as _voz
        self.voz_tom = _voz.normalizar_tom(tom)
        self.voz_pausa = _voz.normalizar_pausa(pausa)
        self.voz_velocidade = \
            _voz.normalizar_velocidade(velocidade)
        _voz.salvar_ajustes_voz(self.voz_tom,
                                self.voz_pausa)
        self._salvar_config_voz()
        if getattr(self, "_servico_voz", None) is not None:
            self._obter_servico_voz()
        self._registrar_diario_tema(
            "voz_mordomo",
            "Ajuste de voz salvo: tom %s, pausa %s, "
            "velocidade %s" % (self.voz_tom,
                               self.voz_pausa,
                               self.voz_velocidade),
            motivo="escolha do Senhor apos testar")
        return "Ajuste salvo, Senhor."

    def voltar_padrao_voz(self):
        import voz_piper as _voz
        return self.salvar_ajustes_voz(
            _voz.TOM_PADRAO, _voz.PAUSA_PADRAO,
            _voz.VELOCIDADE_PADRAO).replace(
                "Ajuste salvo",
                "Voltei ao padrão da voz")

    def desinstalar_motor(self, motor):
        import motores_voz as _motores
        ok, mensagem, _lib = _motores.desinstalar(motor)
        if ok:
            self._registrar_diario_tema(
                "voz_catalogo",
                "Motor de voz desinstalado: %s" % motor,
                motivo="ordem do Senhor; so ele saiu")
        return mensagem

    def baixar_whisper(self, modelo):
        import ouvido_whisper as _ouvido
        return self._download_voz_generico(
            "Baixando ouvido...",
            lambda prog, canc: _ouvido.baixar(
                modelo, progresso=prog, cancelado=canc))

    def usar_whisper(self, modelo, ligado=True):
        import ouvido_whisper as _ouvido
        if _ouvido.definir_ativo(modelo, ligado=ligado):
            return ("Ouvido ligado, Senhor." if ligado
                    else "Ouvido desligado, Senhor.")
        return "Não consegui, Senhor."

    def testar_whisper(self, modelo):
        def _rodar():
            try:
                import ouvido_whisper as _ouvido
                ok, texto = _ouvido.testar_ouvido(modelo)
                mensagem = ("Ouvi: %s" % texto if ok
                            else texto)
            except Exception:
                mensagem = "Ouvido tropeçou, Senhor."
            try:
                self.worker.voz_evento.emit({
                    "tipo": "download_fim", "ok": True,
                    "mensagem": mensagem})
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True,
                         name="ultron-teste-ouvido").start()
        return "Fala aí, Senhor. Ouvindo 4 segundos."

    def desinstalar_whisper(self, modelo):
        import ouvido_whisper as _ouvido
        _ok, mensagem, _lib = _ouvido.desinstalar(modelo)
        return mensagem

    def _tab_voz(self):
        # v7.6.9: a tela da voz mora na aba Ultron.
        pagina = getattr(self, "pagina_voz_ultron",
                         None)
        if pagina is not None:
            return pagina
        try:
            tela = getattr(self, "tela_configuracoes", None)
            if tela is not None:
                return tela.abas.get("voz")
        except Exception:
            pass
        return None

    def _ao_voz_evento(self, evento):
        # Thread da tela: progresso/fim do download e erro
        # de fala viram recado honesto, sem roubar a tela.
        try:
            tipo = (evento or {}).get("tipo")
            aba = self._tab_voz()
            if tipo == "progresso":
                if aba is not None:
                    aba.atualizar_progresso_download(
                        evento.get("pct") or 0,
                        evento.get("rotulo") or "")
            elif tipo == "download_fim":
                self._baixando_voz = False
                mensagem = evento.get("mensagem") or ""
                if aba is not None:
                    aba.download_terminou(
                        bool(evento.get("ok")), mensagem)
                if mensagem:
                    if evento.get("ok"):
                        self._voz_falhou = False
                        self._voz_aviso_falta = False
                    self.adicionar_mensagem_ultron(mensagem)
            elif tipo == "erro":
                mensagem = evento.get("mensagem") or ""
                if mensagem and not getattr(
                        self, "_voz_falhou", False):
                    self._voz_falhou = True
                    self.adicionar_mensagem_ultron(
                        mensagem, falar=False)
        except Exception:
            pass

    def _falar_texto(self, texto, aviso=False):
        """Fala frase curta, se a voz estiver ligada.
        Telegram nao fala no PC. Aviso espontaneo nao
        fala dormindo (escuro confirmado), de madrugada
        nem em modo discreto. Sem voz pronta/falha:
        confessa curto 1x e segue por escrito."""
        if not getattr(self, "voz_ligada", False):
            return
        if getattr(self, "_turno_atual", None) is not None:
            return
        if getattr(self, "_modo_discreto", False):
            return
        if not str(texto or "").strip():
            return
        if aviso:
            try:
                from datetime import datetime as _dt_voz
                if _dt_voz.now().hour < 6:
                    return
                import presenca_casa as _pc_voz
                if _pc_voz.obter_detector().dormindo():
                    return
            except Exception:
                pass
        if getattr(self, "_voz_falhou", False):
            return
        try:
            import voz_piper as _voz
            try:
                import personalidade_viva as _pv_voz
                _entonacao = _pv_voz.entonacao_para_fala(
                    getattr(self,
                            "_ultima_pergunta_chat", ""),
                    texto)
            except Exception:
                _entonacao = None
            # Motor alternativo ativo (v7.4.5): Edge e
            # nuvem consciente, Kokoro local pesado.
            # Frase curta filtrada, thread, timeout e
            # falha volta ao Piper. Piper segue padrao.
            try:
                import motores_voz as _motores
                motor = _motores.motor_ativo()
            except Exception:
                motor = "piper"
            # v7.18.0 conversa falada: ate 3 frases
            # curtas em fila (aviso segue 1 frase).
            try:
                import conversa_falada as _cf
                falas = _cf.preparar_falas(
                    texto, aviso=aviso)
            except Exception:
                falas = [texto]
            if not falas:
                return
            if motor in ("edge", "kokoro"):
                def _falar_motor():
                    ok = False
                    for _i, _frase in enumerate(falas):
                      try:
                        ok = _motores.falar(
                            motor, _frase,
                            tom=getattr(self, "voz_tom",
                                        "normal"),
                            velocidade=getattr(
                                self, "voz_velocidade",
                                "mordomo"),
                            urgente=(not aviso
                                     and _i == 0),
                            entonacao=_entonacao,
                            origem=("aviso" if aviso
                                    else "conversa"))
                      except Exception:
                        ok = False
                      if not ok:
                        break
                    if not ok:
                        try:
                            if _voz.estado()["pronto"]:
                                # Fallback entra na
                                # fila e espera a vez:
                                # nunca por cima de
                                # fala mais nova.
                                self._obter_servico_voz()\
                                    .falar_frases(
                                        falas,
                                        entonacao=_entonacao,
                                        origem="fallback")
                        except Exception:
                            pass
                threading.Thread(
                    target=_falar_motor, daemon=True,
                    name="ultron-motor-voz").start()
                return
            if not _voz.estado()["pronto"]:
                if not getattr(self, "_voz_aviso_falta",
                               False):
                    self._voz_aviso_falta = True
                    self.adicionar_mensagem_ultron(
                        _voz.texto_falta(), falar=False)
                return
            # Conversa nova manda (urgente, corta
            # limpo); aviso espera a vez na fila.
            self._obter_servico_voz().falar_frases(
                falas, urgente=not aviso,
                entonacao=_entonacao,
                origem=("aviso" if aviso
                        else "conversa"))
        except Exception:
            pass

    def _comando_voz_chat(self, comando, origem="local"):
        """Voz local sem cerebro (v7.6.8): Conversa e
        Telegram DO DONO (aprovado barrado antes, no
        bot privado; estranho em silencio). A voz
        fala no PC; a resposta escrita e curta."""
        if comando == "desligar":
            self.aplicar_voz(ligada=False)
            self.enviar_resposta_sistema(
                "Voz desligada, Senhor.", falar=False)
            return
        if comando == "ligar":
            try:
                import voz_piper as _voz
                pronto = _voz.estado()["pronto"]
            except Exception:
                pronto = False
            if not pronto:
                self.enviar_resposta_sistema(
                    self.aplicar_voz(ligada=True),
                    falar=False)
                return
            self.aplicar_voz(ligada=True)
            self.enviar_resposta_sistema(
                "Pois não, Senhor. Voz ligada.")
            return
        if comando == "testar":
            self.enviar_resposta_sistema(
                self.testar_voz(), falar=False)
            return
        if comando == "testar_proxima":
            import voz_piper as _voz
            candidata = _voz.proxima_candidata()
            if candidata is None:
                self.enviar_resposta_sistema(
                    "Nenhuma voz instalada pra testar, "
                    "Senhor. Configurações → Voz → "
                    "Mordomo mostra os tamanhos; baixar "
                    "só com o seu sim lá.", falar=False)
                return
            mensagem = self.testar_candidata_voz(
                candidata["chave"])
            self.enviar_resposta_sistema(
                mensagem + " Diz 'testa outra voz' pra "
                "próxima ou 'usa essa voz' pra ficar "
                "com ela.", falar=False)
            return
        if comando == "usar_essa":
            import voz_piper as _voz
            ultima = _voz.ultima_testada()
            if not ultima.get("chave"):
                self.enviar_resposta_sistema(
                    "Ainda não testamos nenhuma, Senhor. "
                    "Diz 'testa outra voz' que eu começo.",
                    falar=False)
                return
            self.enviar_resposta_sistema(
                self.usar_candidata_voz(ultima["chave"]),
                falar=False)
            return
        if comando == "mais_grave":
            import voz_piper as _voz
            ordem = _voz.ORDEM_TONS
            atual = ordem.index(_voz.normalizar_tom(
                getattr(self, "voz_tom", "normal")))
            novo_tom = ordem[min(atual + 1,
                                 len(ordem) - 1)]
            self.salvar_ajustes_voz(
                novo_tom,
                getattr(self, "voz_pausa", "curta"),
                getattr(self, "voz_velocidade",
                        "mordomo"))
            self.testar_voz()
            self.enviar_resposta_sistema(
                "Tom %s, Senhor. Ouvindo aí no PC."
                % novo_tom, falar=False)
            return
        if comando == "mais_calma":
            import voz_piper as _voz
            # Calma = velocidade mordomo->devagar e
            # pausa curta->mordomo->longa, um passo.
            vel = getattr(self, "voz_velocidade",
                          "mordomo")
            nova_vel = ("devagar" if vel in (
                "rapido", "normal", "mordomo")
                else "devagar")
            ordem = _voz.ORDEM_PAUSAS
            atual = ordem.index(_voz.normalizar_pausa(
                getattr(self, "voz_pausa", "curta")))
            nova_pausa = ordem[min(atual + 1,
                                   len(ordem) - 1)]
            self.salvar_ajustes_voz(
                getattr(self, "voz_tom", "normal"),
                nova_pausa, nova_vel)
            self.testar_voz()
            self.enviar_resposta_sistema(
                "Mais calma, Senhor: velocidade %s, "
                "pausa %s." % (nova_vel, nova_pausa),
                falar=False)
            return
        if comando == "padrao":
            self.enviar_resposta_sistema(
                self.voltar_padrao_voz(), falar=False)
            return
        if comando == "baixar_tres_oficiais":
            # v7.8.2: ordem dele, mas baixar so com
            # o sim mostrando o total que falta
            # (instalada valida eu pulo). Aprovado
            # barrado antes no bot privado.
            import voz_piper as _voz3
            est = _voz3.estado_tres_oficiais()
            if not est["faltando"]:
                self.enviar_resposta_sistema(
                    "As 3 vozes oficiais já estão no "
                    "PC, Senhor: Faber, Cadu e Jeff. "
                    "Testa na aba Ultron → Voz, "
                    "mesma frase curta.", falar=False)
                return
            nomes = ", ".join(
                i["rotulo"] for i in est["faltando"])
            self._voz_pendente = {
                "acao": "baixar_tres", "chave": ""}
            self.enviar_resposta_sistema(
                "Baixo as que faltam (%s, ~%d MB no "
                "total, fonte oficial), Senhor? "
                "Instalada eu pulo e a voz atual "
                "não troco. Diz 'sim' que eu baixo."
                % (nomes, est["total_mb_faltando"]),
                falar=False)
            return
        if comando == "adicionar_manual":
            # v7.8.1: abre aba/guia no PC; escolher
            # os dois arquivos e clique dele no
            # botao. Pelo Telegram do dono, guia
            # sem abrir seletor remoto (aprovado ja
            # barrado no bot privado).
            if origem == "telegram":
                self.enviar_resposta_sistema(
                    "Isso é no PC, Senhor: aba "
                    "Ultron → Voz → Adicionar voz "
                    "manualmente. Lá eu peço os dois "
                    "arquivos (.onnx + .onnx.json), "
                    "verifico e testo falando antes "
                    "de salvar.", falar=False)
                return
            self.mostrar_voz_ultron()
            try:
                aba = self._tab_voz()
                guia = getattr(
                    aba, "mostrar_guia_manual", None)
                if callable(guia):
                    guia()
            except Exception:
                pass
            self.enviar_resposta_sistema(
                "Abri a aba Voz, Senhor. Clica em "
                "Adicionar voz manualmente (botão "
                "verde no topo) que eu peço os dois "
                "arquivos.", falar=False,
                manter_tela=True)
            return
        if comando in ("mostrar_indisponiveis",
                       "esconder_indisponiveis"):
            # v7.8.5: interruptor do Catalogo por
            # comando local. Persiste em voz/ (fora
            # do zip); no PC abre Voz > Catalogo pra
            # ele ver o efeito, no Telegram do dono
            # so confirma curto sem roubar a tela.
            # Aprovado barrado antes no bot privado.
            import voz_piper as _voz_indisp
            mostrar = comando == \
                "mostrar_indisponiveis"
            salvo = _voz_indisp.\
                salvar_mostrar_indisponiveis_catalogo(
                    mostrar)
            try:
                _vis, _cont = _voz_indisp.\
                    filtrar_catalogo_vozes(
                        _voz_indisp.catalogo_vozes(),
                        mostrar)
                _texto_cont = _voz_indisp.\
                    texto_contagem_catalogo(
                        _cont, mostrar)
            except Exception:
                _texto_cont = ""
            if origem != "telegram":
                self.mostrar_voz_ultron()
                try:
                    aba = self._tab_voz()
                    if aba is not None:
                        definir = getattr(
                            aba,
                            "definir_mostrar_"
                            "indisponiveis", None)
                        if callable(definir):
                            definir(mostrar,
                                    persistir=False)
                        aba._mostrar_subpagina(5)
                except Exception:
                    pass
            else:
                try:
                    aba = self._tab_voz()
                    definir = getattr(
                        aba,
                        "definir_mostrar_"
                        "indisponiveis", None)
                    if callable(definir):
                        definir(mostrar,
                                persistir=False)
                except Exception:
                    pass
            if not salvo:
                self.enviar_resposta_sistema(
                    "Vale só agora, Senhor: não "
                    "consegui guardar a escolha no "
                    "PC.", falar=False,
                    manter_tela=True)
                return
            self.enviar_resposta_sistema(
                ("Mostrando as indisponíveis no "
                 "fim do Catálogo, Senhor, com o "
                 "motivo e sem Baixar fingindo. "
                 if mostrar else
                 "Indisponíveis escondidas, "
                 "Senhor. Só pronta/baixável no "
                 "Catálogo. ")
                + _texto_cont + ".",
                falar=False, manter_tela=True)
            return
        if comando == "status":
            import voz_piper as _voz
            candidatas = _voz.candidatas_mordomo()
            ativa = next((c for c in candidatas
                          if c["ativo"]), None)
            ultima = _voz.ultima_testada()
            self.enviar_resposta_sistema(
                "Ativa: %s, Senhor. Tom %s, pausa %s. "
                "Última testada: %s." % (
                    ativa["rotulo"] if ativa
                    else "nenhuma pronta",
                    getattr(self, "voz_tom", "normal"),
                    getattr(self, "voz_pausa", "curta"),
                    ultima.get("rotulo")
                    or "nenhuma ainda"),
                falar=False)
            return

    def _com_hora(self, texto):
        # Hora HH:MM no fim de cada mensagem enviada/recebida.
        return f"{texto}\n{datetime.now().strftime('%H:%M')}"

    # ---------- Conversa diaria (v7.3.3) ----------
    def _estilo_balao_conversa(self, quem):
        if quem == "carlos":
            return ("background-color: #365314; "
                    "color: #ecfccb; padding: 8px 14px; "
                    "border-radius: 10px; "
                    "font-size: %dpx;" % self.tamanho_atual)
        if quem == "inicial":
            return ("background-color: #27272a; "
                    "color: #e4e4e7; padding: 8px 14px; "
                    "border-radius: 10px; "
                    "font-size: %dpx;" % self.tamanho_atual)
        return ("background-color: #263318; "
                "color: #a3e635; padding: 8px 14px; "
                "border-radius: 10px; "
                "font-size: %dpx;" % self.tamanho_atual)

    def _entrada_balao_guardado(self, mensagem):
        quem = mensagem.get("quem") or "ultron"
        texto = self._mascarar_texto_seguro(
            str(mensagem.get("texto") or ""))
        hora = str(mensagem.get("hora") or "")
        if hora:
            texto = texto + "\n" + hora
        return (texto, self._estilo_balao_conversa(quem),
                Qt.AlignRight if quem == "carlos"
                else Qt.AlignLeft)

    def _atualizar_botoes_dia_conversa(self):
        # Rotulo do dia exibido + destaque Ontem/Hoje.
        try:
            exibido = self._dia_exibido_conversa
            hoje = getattr(self, "_dia_atual_conversa",
                           date.today())
            if hasattr(self, "lbl_dia_conversa"):
                if exibido == hoje:
                    rotulo = "hoje (%s)" % hoje.strftime(
                        "%d/%m")
                elif exibido == hoje - timedelta(days=1):
                    rotulo = "ontem (%s) — guardado" % \
                        exibido.strftime("%d/%m")
                else:
                    rotulo = exibido.strftime("%d/%m")
                self.lbl_dia_conversa.setText(rotulo)
            estilo_ativo = (
                "background-color: #365314; color: #ecfccb; "
                "border: 1px solid #4d7c0f; "
                "border-radius: 6px; font-size: 12px; "
                "padding: 2px 8px;")
            estilo = (
                "background-color: #18191d; color: #f4f4f5; "
                "border: 1px solid #27272a; "
                "border-radius: 6px; font-size: 12px; "
                "padding: 2px 8px;")
            if hasattr(self, "btn_conversa_ontem"):
                self.btn_conversa_ontem.setStyleSheet(
                    estilo_ativo if exibido == hoje
                    - timedelta(days=1) else estilo)
            if hasattr(self, "btn_conversa_hoje"):
                self.btn_conversa_hoje.setStyleSheet(
                    estilo_ativo if exibido == hoje
                    else estilo)
        except Exception:
            pass

    def _mostrar_dia_conversa(self, dia):
        """Mostra o dia guardado (hoje/ontem) na Conversa,
        reabrindo na posicao de leitura guardada ou no fim.
        Nao apaga nada: so troca o que esta na tela."""
        self._dia_exibido_conversa = dia
        if dia == getattr(self, "_dia_atual_conversa",
                          date.today()):
            try:
                self.btn_conversa_hoje.setText("Hoje")
            except Exception:
                pass
        if not hasattr(self, "area_rolagem_chat"):
            return
        mensagens = []
        rolagem = None
        if _conversa_diaria is not None:
            try:
                estado = _conversa_diaria.estado_dia(dia)
                mensagens = estado["mensagens"]
                rolagem = estado.get("rolagem")
            except Exception:
                mensagens = []
        if mensagens:
            self.historico_chat = [
                self._entrada_balao_guardado(m)
                for m in mensagens]
        elif dia == getattr(self, "_dia_atual_conversa",
                            date.today()):
            # Dia novo/comecando: saudacao de sempre, e ela
            # fica guardada como primeira do dia.
            self.historico_chat = [self._balao_inicial]
            self._persistir_balao_inicial(dia)
        else:
            self.historico_chat = [(
                "Nenhuma conversa guardada em %s, Senhor. "
                "O que a gente conversar fica guardado "
                "por dia — amanha este dia aparece no "
                "botao Ontem." % dia.strftime("%d/%m"),
                self._estilo_balao_conversa("inicial"),
                Qt.AlignLeft)]
        self._restaurando_conversa = True
        try:
            self._renderizar_chat()
        finally:
            self._restaurando_conversa = False
        self._atualizar_botoes_dia_conversa()
        # Posicao de leitura guardada ou fim da conversa.
        def _posicionar(pos=rolagem):
            try:
                barra = self.area_rolagem_chat \
                    .verticalScrollBar()
                if pos is None:
                    barra.setValue(barra.maximum())
                else:
                    barra.setValue(max(
                        barra.minimum(),
                        min(int(pos), barra.maximum())))
            except Exception:
                pass
        for espera in (0, 60, 180):
            QTimer.singleShot(espera, _posicionar)

    def _persistir_balao_inicial(self, dia=None):
        if _conversa_diaria is None:
            return
        try:
            texto = self._balao_inicial[0]
            linhas = texto.rsplit("\n", 1)
            hora = linhas[1] if len(linhas) == 2 else ""
            corpo = linhas[0] if hora else texto
            agora = datetime.combine(
                dia or date.today(),
                datetime.now().time())
            _conversa_diaria.registrar(
                "inicial", corpo, hora=hora, agora=agora)
        except Exception:
            pass

    def _ao_rolar_conversa(self, valor):
        # Guarda a posicao de leitura (debounce leve).
        if getattr(self, "_restaurando_conversa", False):
            return
        if self._timer_rolagem_conversa is None:
            self._timer_rolagem_conversa = QTimer(self)
            self._timer_rolagem_conversa.setSingleShot(
                True)
            self._timer_rolagem_conversa.timeout.connect(
                self._salvar_rolagem_conversa)
        self._timer_rolagem_conversa.start(800)

    def _salvar_rolagem_conversa(self):
        if _conversa_diaria is None:
            return
        try:
            barra = self.area_rolagem_chat.verticalScrollBar()
            pos = barra.value()
            # No fim = None (reabre no fim, mensagem nova
            # visivel); lendo no meio = posicao guardada.
            if pos >= barra.maximum() - 4:
                pos = None
            _conversa_diaria.salvar_rolagem(
                self._dia_exibido_conversa, pos)
        except Exception:
            pass

    def _consolidar_conversas_pendentes(self):
        if _conversa_diaria is None:
            return
        def _rodar():
            try:
                _conversa_diaria.consolidar_pendentes()
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _verificar_virada_dia(self, agora=None):
        """Meia-noite com ele aberto: consolida ontem na
        memoria e comeca o dia novo limpo na tela. Ontem
        continua guardado (botao Ontem). Devolve True se
        virou."""
        hoje = (agora.date() if agora is not None
                else date.today())
        anterior = getattr(self, "_dia_atual_conversa",
                           hoje)
        if hoje == anterior:
            return False
        self._dia_atual_conversa = hoje
        # Resumo/fatos de ontem na memoria ANTES de a tela
        # limpar — nada se perde na virada.
        if _conversa_diaria is not None:
            try:
                _conversa_diaria.consolidar_dia(anterior)
            except Exception:
                pass
        try:
            self._motor_vivo().registrar(
                "conversa_virada_dia",
                "Meia-noite: tela da Conversa comecou limpa "
                "em %s; %s ficou guardado e consolidado na "
                "memoria" % (hoje.strftime("%d/%m"),
                             anterior.strftime("%d/%m")),
                motivo="virada de dia pedida pelo Carlos",
                origem="conversa")
        except Exception:
            pass
        # Se ele estava lendo ontem, nao arranca da mao:
        # so troca a tela se estava no dia que acabou.
        if self._dia_exibido_conversa == anterior:
            self._mostrar_dia_conversa(hoje)
            self.adicionar_mensagem_ultron(
                "Meia-noite, Senhor: dia novo, tela limpa. "
                "A conversa de ontem ficou guardada — "
                "botao Ontem aqui em cima, ou diz 'mostra "
                "a conversa de ontem'. O resumo e os fatos "
                "de ontem ja entraram na minha memoria.")
        else:
            self._atualizar_botoes_dia_conversa()
        return True

    def _limpar_conversa_dia(self, dia):
        """Limpeza manual confirmada: consolida na memoria
        primeiro (nada se perde), depois apaga so o
        arquivo/tela daquele dia. Memoria aprendida fica."""
        apagadas = 0
        if _conversa_diaria is not None:
            try:
                _conversa_diaria.consolidar_dia(dia)
            except Exception:
                pass
            ok, resultado = _conversa_diaria.limpar_dia(
                dia, confirmado=True)
            if not ok:
                self.enviar_resposta_sistema(
                    "Tropecei limpando a conversa, Senhor "
                    "(%s) — nao apaguei nada. Tenta de "
                    "novo." % resultado)
                return False
            apagadas = int(resultado or 0)
        try:
            self._motor_vivo().registrar(
                "conversa_limpa",
                "Carlos mandou limpar a conversa de %s: "
                "%d mensagem(ns) apagada(s) da tela/arquivo "
                "do dia; memoria aprendida mantida"
                % (dia.strftime("%d/%m"), apagadas),
                motivo="pedido explicito do Carlos, "
                       "confirmado",
                origem="conversa")
        except Exception:
            pass
        if self._dia_exibido_conversa == dia:
            self._mostrar_dia_conversa(dia)
        return True

    def _limpar_chat(self):
        # Botao Limpar: pergunta antes, limpa so o dia
        # exibido, memoria aprendida nao e tocada.
        dia = getattr(self, "_dia_exibido_conversa",
                      date.today())
        rotulo = (_conversa_diaria.rotulo_dia(dia)
                  if _conversa_diaria is not None
                  else dia.strftime("%d/%m"))
        resposta = QMessageBox.question(
            self, "Limpar conversa",
            "Limpar a conversa de %s, Senhor?\n\n"
            "Apaga as mensagens da tela e do arquivo "
            "desse dia. O resumo e os fatos ja aprendidos "
            "continuam na minha memoria — limpar a tela "
            "nao apaga o que eu aprendi." % rotulo,
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No)
        if resposta != QMessageBox.Yes:
            return
        if self._limpar_conversa_dia(dia):
            self.enviar_resposta_sistema(
                "Pronto, Senhor: conversa de %s limpa, "
                "como voce mandou. O que eu aprendi "
                "continua na memoria." % rotulo)


    def _enviar_do_inicio(self):
        # Campo rapido do Inicio: leva para a Conversa e envia la.
        texto = self.input_inicio.text().strip()
        if not texto:
            return
        self.input_inicio.clear()
        self.trocar_tela(8, "Conversa")
        self.enviar_mensagem_texto(texto)

    def atualizar_nivel(self):
        # Mostra "Nv X • Y XP" no cabecalho de todas as laterais.
        try:
            nivel, xp = nivel_e_xp()
        except Exception:
            nivel, xp = 1, 0
        for lbl in getattr(self, "labels_nivel", []):
            lbl.setText(f"● Pronto\nNv {nivel} • {xp} XP")

    def _atualizar_cartoes_inicio(self):
        # Usa os contadores (que preferem o Organizar
        # quando existe). v7.7.6: o cartao Lembretes
        # virou botao Atualizar + versao embaixo; os
        # lembretes pendentes seguem contando nos
        # avisos (e o aviso de vencimento segue pelo
        # canal de sempre).
        n_tar = self._contar_tarefas_pendentes()
        try:
            self.lbl_card_tarefas.setText(f"{n_tar}\ntarefas pendentes")
        except Exception:
            pass
        # Estado real do Upload GitHub embaixo do
        # botao (v7.7.8) + interruptor do diario
        # (v7.8.4): sem inventar.
        self._sincronizar_cartao_github()
        self._sincronizar_instalar_completo()
        self._atualizar_versao_inicio()

    def _sincronizar_cartao_github(self):
        """Cartao Upload GitHub da Inicio (v7.8.4):
        estado real embaixo + interruptor do
        diario + botao enviando. So le estado
        local; nao faz rede."""
        rotulo = getattr(self, "lbl_estado_github",
                         None)
        interruptor = getattr(
            self, "btn_diario_github", None)
        botao = getattr(self, "btn_upload_github",
                        None)
        if rotulo is None and interruptor is None:
            return
        enviando = bool(getattr(
            self, "_github_enviando", False))
        try:
            import upload_github as _gh_ini
            if rotulo is not None:
                rotulo.setText(
                    "enviando pro GitHub…"
                    if enviando else
                    _gh_ini.texto_estado_curto())
            if interruptor is not None:
                ligado = _gh_ini.diario_ligado()
                interruptor.setText(
                    "Diário: ligado" if ligado
                    else "Diário: desligado")
                interruptor.setStyleSheet(
                    "background-color: #263318; "
                    "color: #a3e635; border: 1px "
                    "solid #365314; border-radius: "
                    "6px; font-size: 11px; "
                    "padding: 2px 6px;"
                    if ligado else
                    "background-color: #18191d; "
                    "color: #a1a1aa; border: 1px "
                    "solid #27272a; border-radius: "
                    "6px; font-size: 11px; "
                    "padding: 2px 6px;")
        except Exception:
            pass
        if botao is not None:
            botao.setText("Enviando…" if enviando
                          else "Upload GitHub")

    def _alternar_diario_github(self):
        # Interruptor visivel do cartao (v7.8.4):
        # persiste na hora, sincroniza e registra
        # so metadado no Diario.
        try:
            import upload_github as _gh_alt
            ok, texto, mudou = \
                _gh_alt.definir_diario(
                    not _gh_alt.diario_ligado())
        except Exception:
            ok, texto, mudou = False, (
                "Tropecei no interruptor do "
                "upload diário, Senhor. Não juro "
                "que mudou."), False
        self._sincronizar_cartao_github()
        if mudou:
            self._registrar_diario_tema(
                "upload_github",
                "Upload diario automatico %s "
                "pelo interruptor da Inicio"
                % ("ligado" if _gh_alt.diario_ligado()
                   else "desligado"),
                motivo="clique dele no interruptor; "
                       "so metadado")
        self.enviar_resposta_sistema(
            texto, falar=False, manter_tela=True)

    def _abrir_repo_inicio(self):
        # Botao "Abrir repo" (v7.8.4): a funcao que
        # era do botao Upload ate a v7.8.3. Abre no
        # navegador, nao envia nada. Sem repo, guia
        # a configuracao um por vez na Conversa.
        try:
            import upload_github as _gh_abrir
            resultado = _gh_abrir.abrir_repo(
                abridor=getattr(
                    self, "abridor_github", None))
        except Exception:
            resultado = None
        if resultado is None:
            self.enviar_resposta_sistema(
                "Tropecei abrindo o repositório, "
                "Senhor. Não abri nem enviei nada.",
                falar=False, manter_tela=True)
            return
        if not resultado.get("configurado"):
            self.trocar_tela(8, "Conversa")
            self.enviar_mensagem_texto(
                "upload github")
            return
        self.enviar_resposta_sistema(
            resultado.get("texto") or "",
            falar=False, manter_tela=True)

    def _upload_github_inicio(self):
        # Botao da Inicio (v7.8.4, pedido dele):
        # CLICAR ENVIA — o clique e a confirmacao.
        # Varredura de segredo/lista branca/token
        # do cofre valem igual; repo publico para
        # e pede sim reforcado na Conversa. Thread:
        # nao trava tela nem olhos.
        if getattr(self, "_github_enviando", False):
            self.enviar_resposta_sistema(
                "Já estou enviando pro GitHub, "
                "Senhor. Um instante.",
                falar=False, manter_tela=True)
            return
        self._iniciar_envio_github(origem="clique")

    def _iniciar_envio_github(self, origem,
                              publico=False,
                              turno=None):
        """Envio em thread (clique da Inicio ou sim
        da Conversa/Telegram). Diario so metadado;
        sucesso so com commit+branch confirmados
        (upload_github.enviar)."""
        if getattr(self, "_github_enviando", False):
            return False
        self._github_enviando = True
        self._sincronizar_cartao_github()

        def _rodar():
            guia = False
            try:
                import upload_github as _gh
                if origem == "clique":
                    prep = _gh.preparar_clique()
                    if not prep.get("enviar"):
                        guia = True
                        resultado = {
                            "ok": False,
                            "texto": prep.get(
                                "texto") or ""}
                    else:
                        resultado = _gh.enviar(
                            confirmado=True,
                            transporte=getattr(
                                self,
                                "transporte_github",
                                None))
                else:
                    resultado = _gh.enviar(
                        confirmado=True,
                        confirmado_publico=publico,
                        transporte=getattr(
                            self, "transporte_github",
                            None))
            except Exception:
                resultado = {
                    "ok": False,
                    "texto": ("Tropecei no Upload "
                              "GitHub, Senhor. Não "
                              "juro que subiu.")}
            texto = resultado.get("texto") or ""
            try:
                if resultado.get("precisa_publico"):
                    self.acao_pendente = {
                        "tipo":
                            "upload_github_publico",
                        "precisa_confirmar": True}
                    self._registrar_diario_tema(
                        "upload_github",
                        "Upload parado: "
                        "repositorio publico, "
                        "aguardando confirmacao "
                        "reforcada do Senhor; "
                        "nada enviado",
                        motivo="protecao repo "
                               "publico (%s)"
                               % origem)
                elif resultado.get("ok"):
                    self._registrar_diario_tema(
                        "upload_github",
                        "Codigo enviado pro "
                        "GitHub: %s (branch %s), "
                        "%d arquivos, commit %s"
                        % (resultado.get("repo"),
                           resultado.get("branch"),
                           resultado.get(
                               "arquivos") or 0,
                           str(resultado.get(
                               "commit") or "")
                           [:12]),
                        motivo=("clique dele no "
                                "botao Upload "
                                "GitHub da Inicio; "
                                "so metadado"
                                if origem == "clique"
                                else "sim explicito "
                                     "dele; so "
                                     "metadado"))
                elif not guia:
                    self._registrar_diario_tema(
                        "upload_github",
                        "Upload pro GitHub nao "
                        "confirmado: %s"
                        % texto[:160],
                        motivo="falha confessada "
                               "(%s), sem fingir "
                               "sucesso" % origem)
            except Exception:
                pass
            self._github_enviando = False
            # Publico/guia vao pra Conversa (ele
            # precisa responder/configurar); sucesso
            # e falha do clique nao roubam a tela.
            manter = turno is not None or (
                origem == "clique" and not guia
                and not resultado.get(
                    "precisa_publico"))
            try:
                self.worker.acao_v718.emit({
                    "tipo": "texto",
                    "texto": texto,
                    "turno": turno,
                    "manter_tela": manter})
            except Exception:
                pass

        threading.Thread(target=_rodar,
                         daemon=True).start()
        return True

    def _tick_upload_diario(self, agora=None):
        """Relogio do diario (v7.8.4): confere a
        cada minuto, mas so age depois das 9h,
        acordado, 1 tentativa/dia (estado local
        manda; trava de sessao e cinto extra).
        Sem repo/token/desligado/ja subiu: zero
        rede, zero confissao repetida."""
        if getattr(self, "_dormindo", False):
            return False
        if getattr(self, "_github_enviando", False):
            return False
        if agora is None and _time.time() - float(
                getattr(self,
                        "_github_diario_desde", 0)
                or 0) < 120:
            # Carencia pos-abertura: nao compete
            # com olhos/servicos subindo.
            return False
        try:
            import upload_github as _gh_tick
            deve, _motivo = \
                _gh_tick.deve_enviar_diario(
                    agora=agora, dormindo=False)
        except Exception:
            return False
        if not deve:
            return False
        hoje = (agora.strftime("%Y-%m-%d")
                if agora is not None else
                _time.strftime("%Y-%m-%d"))
        if getattr(self,
                   "_github_diario_sessao",
                   "") == hoje:
            return False
        self._github_enviando = True
        self._sincronizar_cartao_github()

        def _rodar_diario():
            try:
                import upload_github as _gh_d
                resultado = _gh_d.tentar_diario(
                    agora=agora,
                    dormindo=bool(getattr(
                        self, "_dormindo", False)),
                    transporte=getattr(
                        self, "transporte_github",
                        None))
            except Exception:
                resultado = {
                    "tentou": True, "ok": False,
                    "texto": ("Upload diário "
                              "tropeçou, Senhor. "
                              "Não juro que subiu; "
                              "tento amanhã.")}
            if resultado.get("tentou"):
                self._github_diario_sessao = hoje
                texto = resultado.get("texto") or ""
                try:
                    if resultado.get("ok"):
                        self._registrar_diario_tema(
                            "upload_github",
                            "Upload diario "
                            "automatico: %s, %d "
                            "arquivos, commit %s"
                            % (resultado.get(
                                   "repo"),
                               resultado.get(
                                   "arquivos") or 0,
                               str(resultado.get(
                                   "commit") or "")
                               [:12]),
                            motivo="diario ligado "
                                   "por ele; so "
                                   "metadado")
                    else:
                        self._registrar_diario_tema(
                            "upload_github",
                            "Upload diario nao "
                            "subiu: %s"
                            % texto[:160],
                            motivo="falha "
                                   "confessada; "
                                   "proxima "
                                   "tentativa so "
                                   "amanha")
                except Exception:
                    pass
                self._github_enviando = False
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": texto,
                        "manter_tela": True})
                except Exception:
                    pass
            else:
                self._github_enviando = False
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "github_estado",
                        "manter_tela": True})
                except Exception:
                    pass

        threading.Thread(target=_rodar_diario,
                         daemon=True).start()
        return True

    def _atualizar_versao_inicio(self, versao_aplicada=None):
        """Versao embaixo do Atualizar (v7.7.6): a real
        instalada (a mesma fonte da area Atualizar o
        Ultron), relida a cada refresh dos cartoes.
        Apos aplicar, muda sozinha sem fechar/abrir
        (versao_aplicada = a que o atualizador acabou
        de instalar; o arquivo local confirma logo
        atras). "nova: vX" so quando o correio local
        confirma zip mais novo de verdade
        (estado_automatica_correio), nunca chutado."""
        rotulo = getattr(
            self, "lbl_versao_atualizar_inicio", None)
        if rotulo is None:
            return ""
        atual = ""
        nova = ""
        try:
            import atualizador as _at_ini
            atual = _at_ini.versao_atual() or ""
            estado = _at_ini.estado_automatica_correio()
            nova = (estado or {}).get("versao_nova") or ""
            caminho_nova = (estado or {}).get(
                "zip_novo") or ""
            if nova and caminho_nova:
                # "nova:" so zip VALIDADO (nome sozinho
                # nao basta: zip quebrado nao anuncia).
                # Cache por caminho+tamanho+mtime pra
                # nao revalidar a cada refresh.
                try:
                    st = os.stat(caminho_nova)
                    assinatura = (caminho_nova,
                                  st.st_size,
                                  int(st.st_mtime))
                except Exception:
                    assinatura = (caminho_nova, -1, -1)
                cache = getattr(
                    self, "_zip_nova_validado", None)
                if cache is None or \
                        cache[0] != assinatura:
                    try:
                        info = _at_ini.validar_zip(
                            caminho_nova)
                        validada = info.get(
                            "versao") or nova
                    except Exception:
                        validada = ""
                    cache = (assinatura, validada)
                    self._zip_nova_validado = cache
                nova = cache[1]
        except Exception:
            pass
        aplicada = str(versao_aplicada or "").strip()
        if aplicada:
            # Guardada: refresh seguinte nao volta pra
            # versao velha se o arquivo ainda nao pegou.
            self._versao_aplicada_inicio = aplicada
        guardada = getattr(
            self, "_versao_aplicada_inicio", "")
        if guardada:
            try:
                import atualizador as _at_ini2
                t_guard = _at_ini2._tupla_versao(guardada)
                t_atual = _at_ini2._tupla_versao(atual)
                if t_guard and (t_atual is None
                                or t_guard > t_atual):
                    atual = guardada
                elif t_guard and t_atual \
                        and t_guard <= t_atual:
                    self._versao_aplicada_inicio = ""
            except Exception:
                atual = atual or guardada
        if nova and atual:
            try:
                import atualizador as _at_ini3
                if (_at_ini3._tupla_versao(nova) or (0,)) \
                        <= (_at_ini3._tupla_versao(atual)
                            or (0,)):
                    nova = ""
            except Exception:
                pass
        texto = atual or "versão ?"
        if nova:
            texto = "%s · nova: %s" % (atual, nova)
        # v7.9.4: estado real da Casa na Inicio
        # (cache local, sem rede; olhos intactos).
        rotulo_texto = texto
        try:
            import casa_ha as _casa_ini
            rotulo_texto = texto + "\n" + \
                _casa_ini.texto_estado_curto_cache()
        except Exception:
            pass
        try:
            if rotulo.text() != rotulo_texto:
                rotulo.setText(rotulo_texto)
            rotulo.setToolTip(
                "Versão instalada: %s%s. Clica em "
                "Atualizar pra conferir o correio."
                % (atual or "?",
                   (" · nova no correio: %s" % nova)
                   if nova else ""))
        except Exception:
            pass
        return texto

    def _atualizar_pelo_inicio(self):
        """Botao Atualizar da Inicio (v7.7.6, no lugar
        do cartao Lembretes): dispara a atualizacao
        real de sempre, o mesmo caminho do /atualizar
        do Telegram. Progresso simples no proprio
        botao; resultado curto na Conversa."""
        botao = getattr(self, "btn_atualizar_inicio", None)
        if botao is not None:
            botao.setEnabled(False)
            botao.setText("Conferindo...")
        comecou = self._autoatualizar_thread(
            origem_forcada="inicio")
        if not comecou and botao is not None:
            # Ja rodando/adiado: o aviso ja foi dito;
            # botao volta ao normal sem fingir rodada.
            botao.setText("Atualizar")
            botao.setEnabled(True)
        return bool(comecou)

    def _ao_progresso_autoatualizacao(self, fase):
        # Thread da tela: so o texto curto do botao.
        botao = getattr(self, "btn_atualizar_inicio", None)
        if botao is None:
            return
        textos = {"conferindo": "Conferindo...",
                  "baixando": "Baixando...",
                  "aplicando": "Aplicando..."}
        texto = textos.get(str(fase or ""), "")
        if texto:
            botao.setEnabled(False)
            botao.setText(texto)

    def aplicar_aparencia_personalizada(self):
        # Chamado pela aba Personalizar (tela de Configurações) ao salvar: aplica na hora.
        self.dados_memoria = carregar_memoria()
        self.nome_assistente = self.dados_memoria.get("nome_assistente") or "Ultron"
        self.aparencia = self.dados_memoria.get("aparencia") or {}
        try:
            import tema_cor as _tema_salvar
            self._cor_escolhida = \
                _tema_salvar.cor_escolhida(
                    self.dados_memoria)
            self._hex_escolhido = \
                _tema_salvar.hex_escolhido(
                    self.dados_memoria)
            self._yasmin_rosa_ligado = \
                _tema_salvar.yasmin_rosa_ligado(
                    self.dados_memoria)
            if not getattr(self._controle_yasmin,
                           "ativo", False):
                self.aplicar_cor_tema(
                    self._cor_escolhida, origem="carlos",
                    persistir=False)
        except Exception:
            pass
        for av in getattr(self, "avatares", []):
            try:
                av.set_aparencia(self.aparencia)
            except Exception:
                pass
        try:
            self._atualizar_pilula()
        except Exception:
            pass
        for lbl in getattr(self, "labels_nome", []):
            try:
                lbl.setText(self.nome_assistente)
            except Exception:
                pass

    def aplicar_personalizar_ao_vivo(self, aparencia=None,
                                     nome=None,
                                     tratamento=None,
                                     yasmin_rosa=None):
        """v7.2.3: Personalizar aplica NA HORA, sem
        esperar o Salvar nem reiniciar — carinha/cores/
        gorro nos avatares de verdade (nao so na previa),
        nome nos rotulos, e ja persiste mesclando com o
        arquivo atual. Salvar virou confirmacao."""
        try:
            dados = carregar_memoria()
        except Exception:
            dados = dict(getattr(self, "dados_memoria", {})
                         or {})
        if isinstance(aparencia, dict) and aparencia:
            atual = dict(getattr(self, "aparencia", {})
                         or {})
            atual.update(aparencia)
            self.aparencia = atual
            dados["aparencia"] = dict(atual)
            for av in getattr(self, "avatares", []):
                try:
                    av.set_aparencia(self.aparencia)
                except Exception:
                    pass
        if nome is not None:
            nome = str(nome).strip() or "Ultron"
            self.nome_assistente = nome
            dados["nome_assistente"] = nome
            for lbl in getattr(self, "labels_nome", []):
                try:
                    lbl.setText(nome)
                except Exception:
                    pass
        if tratamento is not None:
            dados["tratamento"] = tratamento
        if yasmin_rosa is not None:
            dados["yasmin_rosa_ligado"] = bool(yasmin_rosa)
            self._yasmin_rosa_ligado = bool(yasmin_rosa)
            if not yasmin_rosa:
                self._sair_yasmin_rosa(
                    motivo="interruptor desligado")
        # v7.3.4: cor do tema vinda da aba Personalizar
        # vira a escolha do Carlos (salva + aplicada).
        _cor_nova = None
        if isinstance(aparencia, dict) and \
                aparencia.get("cor_tema"):
            try:
                import tema_cor as _tema_pers
                _cor_nova = _tema_pers.normalizar_cor(
                    aparencia.get("cor_tema"))
            except Exception:
                _cor_nova = None
        if _cor_nova:
            dados["cor_tema"] = _cor_nova
            self._cor_escolhida = _cor_nova
        try:
            salvar_memoria(dados)
            self.dados_memoria = dados
        except Exception:
            pass
        if _cor_nova and not getattr(
                self._controle_yasmin, "ativo", False):
            self.aplicar_cor_tema(
                _cor_nova, origem="carlos",
                persistir=False)
        try:
            self._atualizar_pilula()
        except Exception:
            pass
        return True

    # ---------- cor do robozinho / Yasmin (v7.3.4) ----------

    def _tons_tema(self):
        try:
            import tema_cor as _tema
            return _tema.tons(
                getattr(self, "_cor_tema_atual", "verde"),
                getattr(self, "_hex_atual", None))
        except Exception:
            return {"principal": "#4ade80",
                    "claro": "#a3e635", "medio": "#22c55e",
                    "suave": "#86efac", "fundo": "#263318",
                    "borda": "#365314"}

    def aplicar_cor_tema(self, cor, origem="carlos",
                         persistir=True,
                         hex_personalizado=None):
        """Aplica a cor de verdade e na hora: carinha
        Robozinho (todos os avatares), borda Aurora/
        moldura, destaque do menu, balao de resposta e
        icone (janela + .desktop). origem='carlos' vira
        a escolha salva dele; origem='yasmin' e so a cor
        mostrada enquanto ela esta reconhecida — a
        escolha dele continua guardada intacta."""
        import tema_cor as _tema
        chave = _tema.normalizar_cor(cor) or "verde"
        # v7.18.2: cor personalizada (hex da aba
        # Aparencia). Sem hex novo, usa o escolhido
        # guardado (volta da Yasmin, reinicio); hex
        # invalido nao inventa cor — cai no verde.
        hex_cor = _tema.normalizar_hex(hex_personalizado)
        if chave == "personalizada" and not hex_cor:
            hex_cor = _tema.normalizar_hex(getattr(
                self, "_hex_escolhido", None))
        if chave == "personalizada" and not hex_cor:
            chave = "verde"
        self._cor_tema_atual = chave
        self._hex_atual = hex_cor if \
            chave == "personalizada" else ""
        if origem == "carlos" and persistir:
            # Previa (persistir=False) nao sobrescreve
            # a escolha guardada: cancelar restaura.
            self._cor_escolhida = chave
            if chave == "personalizada":
                self._hex_escolhido = hex_cor
            if persistir:
                _tema.salvar_escolha(
                    chave, hex_personalizado=hex_cor)
                try:
                    self.dados_memoria = \
                        carregar_memoria()
                except Exception:
                    pass
        self.aparencia = _tema.aplicar_em_aparencia(
            getattr(self, "aparencia", {}) or {}, chave,
            hex_personalizado=hex_cor)
        for av in getattr(self, "avatares", []):
            try:
                av.set_aparencia(self.aparencia)
            except Exception:
                pass
        self._aplicar_icone_tema(chave, hex_cor)
        try:
            self._led_status.setStyleSheet(
                "color: %s; font-size: 10px;"
                % self._tons_tema()["medio"])
        except Exception:
            pass
        try:
            self._aplicar_stylesheet_moldura()
        except Exception:
            pass
        try:
            self.atualizar_destaque_menu()
        except Exception:
            pass
        try:
            self._atualizar_pilula()
        except Exception:
            pass
        return chave

    def aplicar_cor_alvo(self, alvo, cor, persistir=True,
                         hex_personalizado=None):
        """v7.18.4: cor independente do robozinho da
        lateral ou do avatar de fogo. Um nao mexe no
        outro; robo tambem manda no tema/icone."""
        import tema_cor as _tema
        alvo = str(alvo or "").strip().lower()
        if alvo not in _tema.ALVOS_COR:
            return ""
        chave = _tema.normalizar_cor(cor) or "verde"
        hex_cor = _tema.normalizar_hex(hex_personalizado)
        if chave == "personalizada" and not hex_cor:
            chave = "verde"
        self.aparencia = _tema.aplicar_alvo_em_aparencia(
            getattr(self, "aparencia", {}) or {}, alvo, chave,
            hex_personalizado=hex_cor)
        if persistir:
            _tema.salvar_escolha_alvo(
                alvo, chave, hex_personalizado=hex_cor)
            try:
                self.dados_memoria = carregar_memoria()
            except Exception:
                pass
        if alvo == "robo":
            self._cor_tema_atual = chave
            self._hex_atual = hex_cor if chave == "personalizada" else ""
            if persistir:
                self._cor_escolhida = chave
                if chave == "personalizada":
                    self._hex_escolhido = hex_cor
            self._aplicar_icone_tema(chave, hex_cor)
            try:
                self._aplicar_stylesheet_moldura()
                self.atualizar_destaque_menu()
            except Exception:
                pass
        for av in getattr(self, "avatares", []):
            try:
                av.set_aparencia(self.aparencia)
            except Exception:
                pass
        try:
            self._atualizar_pilula()
        except Exception:
            pass
        return chave

    def _aplicar_icone_tema(self, cor,
                            hex_personalizado=None):
        """Robozinho como icone em tudo: janela/app na
        hora + .desktop existentes (area de trabalho,
        menu, autostart) apontando pra variante da cor.
        Devolve o caminho do icone ou ''."""
        try:
            import tema_cor as _tema
            icone, _alterados = \
                _tema.atualizar_icones_sistema(
                    cor,
                    hex_personalizado=hex_personalizado)
            if not icone:
                # Sem variante gerada: icone verde original
                # continua sendo O icone (honesto).
                icone = _tema.caminho_icone("verde")
            if icone and os.path.isfile(icone):
                qicone = QIcon(icone)
                if not qicone.isNull():
                    self.setWindowIcon(qicone)
                    _app = QApplication.instance()
                    if _app is not None:
                        _app.setWindowIcon(qicone)
                    return icone
        except Exception:
            pass
        return ""

    def _registrar_diario_tema(self, acao, titulo,
                               motivo=""):
        try:
            self._motor_vivo().registrar(
                acao, titulo, motivo=motivo,
                origem="tema_cor")
        except Exception:
            pass

    def _entrar_yasmin_rosa(self):
        import tema_cor as _tema
        self.aplicar_cor_tema(
            _tema.COR_YASMIN, origem="yasmin",
            persistir=False)
        try:
            controlador = getattr(
                self, "_papel_vivo", None)
            if controlador is not None:
                controlador.visual.atualizar_dados()
        except Exception:
            pass
        self._registrar_diario_tema(
            "yasmin_rosa",
            "Yasmin reconhecida no rosto: fiquei "
            "rosa/roxo pra ela",
            motivo="reconhecimento confirmado pela "
                   "webcam (identidade atual); nenhuma "
                   "foto salva")
        controle = getattr(self, "_controle_yasmin",
                           None)
        if controle is not None and \
                controle.deve_cumprimentar(_time.time()):
            self.adicionar_mensagem_ultron(
                "Oi, Yasmin! Fiquei rosa pra você.")

    def _sair_yasmin_rosa(self, motivo=""):
        controle = getattr(self, "_controle_yasmin",
                           None)
        estava = bool(getattr(controle, "ativo", False))
        if controle is not None:
            controle.desligar()
        if estava or getattr(
                self, "_cor_tema_atual", "") == "rosa" \
                and getattr(self, "_cor_escolhida",
                            "verde") != "rosa":
            self.aplicar_cor_tema(
                getattr(self, "_cor_escolhida", "verde"),
                origem="carlos", persistir=False)
            self._registrar_diario_tema(
                "yasmin_rosa_fim",
                "Voltei pra cor do Carlos (%s)"
                % getattr(self, "_cor_escolhida",
                          "verde"),
                motivo=motivo or
                "Yasmin nao esta mais reconhecida no "
                "rosto")
            return True
        return False

    def _verificar_yasmin_rosa(self, nome=None,
                               agora=None,
                               confianca=None,
                               leitura_em=None):
        """Le quem a webcam reconheceu COM a confianca
        (identidade que olhos/Protecao escrevem,
        validade 15 s). v7.3.7: Yasmin so entra com
        certeza alta em leituras distintas seguidas
        (tema_cor); leitura fraca/ambigua = Carlos ou
        ninguem, nunca rosa por engano."""
        agora = _time.time() if agora is None \
            else float(agora)
        if not getattr(self, "_yasmin_rosa_ligado",
                       True):
            if getattr(self._controle_yasmin,
                       "ativo", False):
                self._sair_yasmin_rosa(
                    motivo="interruptor desligado")
            return None
        brilho = None
        qualidade_boa = None
        if nome is None:
            try:
                import identidade as _identidade
                detalhe = _identidade.\
                    pessoa_falando_detalhe(
                        validade_s=15, agora=agora)
            except Exception:
                detalhe = None
            if detalhe:
                nome = detalhe.get("nome") or ""
                confianca = detalhe.get("confianca")
                leitura_em = detalhe.get("quando")
                brilho = detalhe.get("brilho")
                qualidade_boa = detalhe.get(
                    "qualidade_boa")
            else:
                nome = ""
        controle = getattr(self, "_controle_yasmin",
                           None)
        if controle is None:
            return None
        evento = controle.observar(
            nome, agora, confianca=confianca,
            leitura_em=leitura_em, brilho=brilho,
            qualidade_boa=qualidade_boa)
        if evento == "entrou":
            self._entrar_yasmin_rosa()
        elif evento == "saiu":
            # Saiu pela histerese: volta pra cor dele
            # sem desligar o controlador de novo.
            self.aplicar_cor_tema(
                getattr(self, "_cor_escolhida", "verde"),
                origem="carlos", persistir=False)
            self._registrar_diario_tema(
                "yasmin_rosa_fim",
                "Yasmin saiu do quadro: voltei pra cor "
                "do Carlos (%s)"
                % getattr(self, "_cor_escolhida",
                          "verde"),
                motivo="sem reconhecimento dela nas "
                       "ultimas leituras da webcam")
        return evento

    def _persistir_entalho(self):
        # v6.9.4: grava os ajustes do entalho mesclando com
        # o arquivo ATUAL (nunca sobrescreve ajuste novo
        # com copia velha da memoria). Devolve True se gravou.
        try:
            dados = carregar_memoria()
        except Exception:
            dados = dict(getattr(self, "dados_memoria", {}) or {})
        dados["entalho_modo"] = self.entalho_modo
        dados["tempo_abrir_ms"] = int(self.tempo_abrir_ms)
        dados["tempo_fechar_ms"] = int(self.tempo_fechar_ms)
        dados["posicao_px"] = int(self.posicao_px)
        dados["cor_entalho"] = self.cor_entalho
        dados["visual"] = self.visual
        try:
            salvar_memoria(dados)
        except Exception:
            return False
        self.dados_memoria = dados
        return True

    def _agendar_persistir_entalho(self):
        # Spins (tempos/posicao) disparam a cada clique
        # na setinha: aplica na hora, grava juntando os
        # cliques (400 ms) pra nao reescrever a memoria
        # inteira a cada passo. Leve pro PC dele.
        timer = getattr(self, "_timer_persistir_entalho",
                        None)
        if timer is None:
            timer = QTimer(self)
            timer.setSingleShot(True)
            timer.timeout.connect(self._persistir_entalho)
            self._timer_persistir_entalho = timer
        timer.start(400)

    def _escolher_modo_entalho(self, modo):
        # v7.2.3: "clique" (nome velho) vira "clicando"
        # (nome do botao) — um nome so, persiste certo.
        if modo == "clique":
            modo = "clicando"
        if modo not in ("mouse", "clicando"):
            modo = "mouse"
        self.entalho_modo = modo
        self._atualizar_botoes_modo_entalho()
        self._persistir_entalho()

    def _atualizar_botoes_modo_entalho(self):
        # Sincroniza Configuracoes -> Painel tambem.
        try:
            tela_cfg = getattr(
                self, "tela_configuracoes", None)
            aba_painel = getattr(
                tela_cfg, "abas", {}).get("painel") \
                if tela_cfg else None
            atualizar = getattr(
                aba_painel,
                "_atualizar_botoes_modo_pilula", None)
            if callable(atualizar):
                atualizar()
        except Exception:
            pass
        for modo, b in getattr(self, "botoes_modo_entalho", {}).items():
            if modo == self.entalho_modo:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border: 1px solid #365314; border-radius: 6px; font-weight: bold; font-size: 12px;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px;")

    def _escolher_cor_entalho(self, cor):
        self.cor_entalho = cor
        self._atualizar_botoes_cor_entalho()
        # v6.9.4: escolher ja aplica e persiste — fechar
        # sem apertar Salvar nao perde a escolha.
        self._persistir_entalho()
        try:
            self.aplicar_aparencia()
        except Exception:
            pass

    def _atualizar_botoes_cor_entalho(self):
        for cor, b in getattr(self, "botoes_cor_entalho", {}).items():
            if cor == self.cor_entalho:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border: 1px solid #365314; border-radius: 6px; font-weight: bold; font-size: 12px;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px;")
        self._atualizar_aba_aparencia()

    def _atualizar_aba_aparencia(self):
        # A aba Aparência da tela de Configurações tem os PRÓPRIOS
        # botões de fonte/cor/visual (ela espelha os widgets na janela
        # ao ser criada, mas a tela Entalho tem os dela também). Sem
        # isso, mudar a cor num lugar deixava o outro desatualizado.
        tela_cfg = getattr(self, "tela_configuracoes", None)
        aba = getattr(tela_cfg, "abas", {}).get("aparencia") if tela_cfg else None
        if aba is None:
            return
        for nome_metodo in (
            "_atualizar_botoes_fonte",
            "_atualizar_botoes_fonte_menu_modelo",
            "_atualizar_botoes_fonte_menu",
            "_atualizar_botoes_cor_entalho",
            "_atualizar_botoes_visual",
            "_atualizar_botoes_papel_vivo",
        ):
            try:
                metodo = getattr(aba, nome_metodo, None)
                if callable(metodo):
                    metodo()
            except Exception:
                pass

    def _escolher_visual(self, vis):
        self.visual = vis
        self._atualizar_botoes_visual()
        # v6.9.4: Aurora/Classico aplica na hora e fica
        # salvo — reiniciar nao volta pro classico.
        self._persistir_entalho()
        try:
            self.aplicar_aparencia()
        except Exception:
            pass

    def _atualizar_botoes_visual(self):
        for vis, b in getattr(self, "botoes_visual", {}).items():
            if vis == self.visual:
                b.setStyleSheet("background-color: #263318; color: #a3e635; border: 1px solid #365314; border-radius: 6px; font-weight: bold; font-size: 12px;")
            else:
                b.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px;")
        self._atualizar_aba_aparencia()

    def salvar_vault_obsidian(self, caminho=None):
        # Salva a pasta do vault do Obsidian em memoria_ultron.json
        # (chave "vault_obsidian"). Vazio ou pasta inexistente: o grafo
        # funciona só com as lembranças normais, sem erro. Sem
        # argumento, lê o campo antigo quando ele existir.
        if caminho is None:
            campo = getattr(self, "input_vault", None)
            caminho = campo.text().strip() if campo is not None else ""
        else:
            caminho = (caminho or "").strip()
        try:
            dados = carregar_memoria()
        except Exception:
            dados = dict(self.dados_memoria)
        dados["vault_obsidian"] = caminho
        rotulo = getattr(self, "lbl_vault_status", None)

        def _avisar(texto):
            if rotulo is not None:
                try:
                    rotulo.setText(texto)
                except Exception:
                    pass

        try:
            salvar_memoria(dados)
        except Exception:
            _avisar("Não consegui salvar. Tenta de novo.")
            return
        self.dados_memoria = dados
        if caminho and not os.path.isdir(caminho):
            _avisar(
                "Pasta não encontrada: o grafo continua só com as lembranças normais.")
        elif caminho:
            _avisar(
                "Vault salvo. O grafo da tela Memória foi atualizado.")
        else:
            _avisar(
                "Vault removido. O grafo usa só as lembranças normais.")
        self._recarregar_grafo_memoria()

    def _recarregar_grafo_memoria(self):
        # Recarrega o grafo da tela Memória (se ele já existir) para
        # refletir a pasta do vault que acabou de ser salva.
        grafo = getattr(self, "tela_grafo_widget", None)
        if grafo is None:
            return
        try:
            # recarregar() de verdade (v6.7.7): nos novos, layout
            # recalculado, selecao preservada e redesenho na
            # hora -- _carregar_nos_memoria() sozinho perdia a
            # selecao e podia deixar o grafo com cara de velho.
            grafo.recarregar()
        except Exception:
            pass

    def _ao_mudar_tempo_abrir(self, valor):
        # v7.2.3: vale na hora (a animacao le
        # tempo_abrir_ms a cada abrir), sem Salvar.
        try:
            self.tempo_abrir_ms = int(valor)
        except Exception:
            return
        self._agendar_persistir_entalho()

    def _ao_mudar_tempo_fechar(self, valor):
        try:
            self.tempo_fechar_ms = int(valor)
        except Exception:
            return
        self._agendar_persistir_entalho()

    def _ao_mudar_posicao(self, valor):
        # v7.2.3: a pilula/painel anda na hora.
        try:
            self.posicao_px = int(valor)
        except Exception:
            return
        try:
            self.aplicar_aparencia()
        except Exception:
            pass
        self._agendar_persistir_entalho()

    def salvar_configuracoes_entalho(self):
        # v7.2.3: tudo ja valia no clique; Salvar
        # confirma e grava na hora (sem debounce).
        self.tempo_abrir_ms = self.spin_tempo_abrir.value()
        self.tempo_fechar_ms = self.spin_tempo_fechar.value()
        self.posicao_px = self.spin_posicao.value()
        self._persistir_entalho()
        self.aplicar_aparencia()
        self.enviar_resposta_sistema(
            f"Entalho confirmado, Senhor (já estava valendo, sem reiniciar): abrir {self.entalho_modo}, {self.tempo_abrir_ms} ms para abrir, "
            f"{self.tempo_fechar_ms} ms para fechar, posição {self.posicao_px} px, "
            f"cor {self.cor_entalho}, visual {self.visual}.")

    def _animar_aurora(self):
        # Aurora: borda verde que pulsa (troca de tom a cada
        # 600 ms). v6.9.8: so troca a stylesheet da moldura
        # (que limpa a regiao no paintEvent antes de
        # pintar) — antes chamava aplicar_aparencia()
        # inteira a cada pulso (stylesheet da subarvore toda
        # + setGeometry + menu + botoes de fonte), repintura
        # pesada e sem limpar, que acumulava borrao na
        # janela translucida.
        if self.visual != "Aurora":
            return
        _tons = self._tons_tema()
        cores = [_tons["medio"], _tons["claro"],
                 _tons["principal"], _tons["suave"]]
        self._aurora_passo = (self._aurora_passo + 1) % len(cores)
        try:
            self._aplicar_stylesheet_moldura()
        except Exception:
            pass

    def _stylesheet_moldura(self):
        fundo = "#121316" if self.cor_entalho == "Preto" \
            else "#f4f4f5"
        _tons = self._tons_tema()
        borda = _tons["borda"]
        if self.visual == "Aurora":
            cores = [_tons["medio"], _tons["claro"],
                     _tons["principal"], _tons["suave"]]
            borda = cores[self._aurora_passo % len(cores)]
        escuro = self.cor_entalho == "Preto"
        texto_cor = "#f4f4f5" if escuro else "#18181b"
        # v7.12.1 reforma visual: tema consistente
        # em TODAS as telas — botao sem estilo
        # proprio nao nasce mais branco (Musica),
        # cartao escuro com borda suave, hover e
        # foco visiveis, tooltip legivel. Botoes
        # seguem 28 px onde ja eram; padding so
        # horizontal pra nao cortar texto.
        return (
            "QFrame#MolduraPrincipal {"
            f"    background-color: {fundo};"
            "    border-radius: 18px;"
            f"    border: 2px solid {borda};"
                        "}"
            f"QLabel, QLineEdit, QTextEdit, QSpinBox {{"
            f"    font-family: '{self.fonte_atual}', sans-serif;"
            f"    font-size: {self.tamanho_atual}px;"
            f"    color: {texto_cor};"
            f"    border: none;"
            f"}}"
            "QPushButton {"
            "    background-color: #1d1f24;"
            f"    color: {texto_cor};"
            "    border: 1px solid #2e3238;"
            "    border-radius: 8px;"
            "    padding: 2px 10px;"
            f"    font-family: '{self.fonte_atual}', sans-serif;"
            "    font-size: 12px;"
            "}"
            "QPushButton:hover {"
            "    background-color: #26292f;"
            "    border-color: #3f454e;"
            "}"
            "QPushButton:pressed {"
            "    background-color: #17181c;"
            "}"
            "QPushButton:disabled {"
            "    color: #6b7280;"
            "    background-color: #15161a;"
            "    border-color: #232529;"
            "}"
            "QPushButton:focus {"
            f"    border-color: {_tons['medio']};"
            "}"
            "QLineEdit, QTextEdit, QSpinBox {"
            "    background-color: #17181c;"
            "    border: 1px solid #2e3238;"
            "    border-radius: 8px;"
            "    padding: 3px 8px;"
            "}"
            "QLineEdit:focus, QTextEdit:focus {"
            f"    border-color: {_tons['medio']};"
            "}"
            "QToolTip {"
            "    background-color: #1d1f24;"
            "    color: #f4f4f5;"
            "    border: 1px solid #3f454e;"
            "    border-radius: 6px;"
            "    padding: 4px 8px;"
            "    font-size: 12px;"
            "}"
            "QTabWidget::pane { border: none; }"
            "QTabBar::tab {"
            "    background-color: #1d1f24;"
            "    color: #c9c9d1;"
            "    border: 1px solid #2e3238;"
            "    border-radius: 8px;"
            "    padding: 5px 12px;"
            "    margin-right: 4px;"
            "    font-size: 13px;"
            "}"
            "QTabBar::tab:selected {"
            f"    background-color: {_tons['fundo']};"
            f"    color: {_tons['claro']};"
            "    font-weight: bold;"
            "}"
            "QCheckBox, QRadioButton { spacing: 7px; }"
            "QProgressBar {"
            "    background-color: #17181c;"
            "    border: 1px solid #2e3238;"
            "    border-radius: 6px;"
            "    text-align: center;"
            "    color: #f4f4f5;"
            "}"
            "QProgressBar::chunk {"
            f"    background-color: {_tons['medio']};"
            "    border-radius: 5px;"
            "}"
        )

    def _aplicar_stylesheet_moldura(self):
        # Nao reaplica stylesheet identica (repolish da
        # subarvore toda a toa); aplicando, a moldura
        # repinta limpa (paintEvent limpa antes).
        if getattr(self, "moldura", None) is None:
            return
        folha = self._stylesheet_moldura()
        if folha == getattr(self,
                            "_stylesheet_moldura_atual", None):
            return
        self._stylesheet_moldura_atual = folha
        self.moldura.setStyleSheet(folha)
        self.moldura.update()

    def _registrar_atividade(self):
        for av in getattr(self, "avatares", []):
            try:
                av.registrar_atividade()
            except Exception:
                pass

    def _construir_interface(self):
        layout_raiz = QVBoxLayout(self)
        self._layout_raiz = layout_raiz
        layout_raiz.setContentsMargins(0, 0, 0, 0)
        layout_raiz.setAlignment(Qt.AlignHCenter | Qt.AlignTop)

        self.moldura = MolduraInterativa(self)
        self.moldura.setObjectName("MolduraPrincipal")
        self.moldura.setFixedSize(self.largura_compacta, self.altura_compacta)
        self.moldura.setMouseTracking(True)
        self.moldura.setStyleSheet(
            "QFrame#MolduraPrincipal {"
            "    background-color: #121316;"
            "    border-radius: 18px;"
            "    border: 1px solid #27272a;"
                        "}"
            f"QLabel, QLineEdit, QTextEdit, QSpinBox {{"
            f"    font-family: '{self.fonte_atual}', sans-serif;"
            f"    font-size: {self.tamanho_atual}px;"
            f"    color: #f4f4f5;"
            f"    border: none;"
            f"}}"
        )
        layout_raiz.addWidget(
            self.moldura, 0,
            Qt.AlignHCenter | Qt.AlignTop)

        self.anim_largura = QPropertyAnimation(self.moldura, b"minimumWidth")
        self.anim_largura.setDuration(180)
        self.anim_largura.setEasingCurve(QEasingCurve.OutCubic)

        self.anim_largura_max = QPropertyAnimation(self.moldura, b"maximumWidth")
        self.anim_largura_max.setDuration(180)
        self.anim_largura_max.setEasingCurve(QEasingCurve.OutCubic)

        self.anim_altura = QPropertyAnimation(self.moldura, b"minimumHeight")
        self.anim_altura.setDuration(200)
        self.anim_altura.setEasingCurve(QEasingCurve.OutCubic)

        self.anim_altura_max = QPropertyAnimation(self.moldura, b"maximumHeight")
        self.anim_altura_max.setDuration(200)
        self.anim_altura_max.setEasingCurve(QEasingCurve.OutCubic)

        self.stack = QStackedLayout(self.moldura)
        self.stack.setStackingMode(QStackedLayout.StackOne)
        self.stack.setContentsMargins(0, 0, 0, 0)

        # --- TELA 0: PÍLULA COMPACTA ---
        self.container_pill = QWidget()
        layout_pill = QHBoxLayout(self.container_pill)
        layout_pill.setContentsMargins(14, 3, 14, 5)
        layout_pill.setSpacing(8)

        # v7.18.2: pilula maior (32) pra silhueta de
        # fogo ficar obvia, nao um pontinho.
        self.avatar_mini = RoboAvatar(32, aparencia=self.aparencia)
        self.avatares.append(self.avatar_mini)
        led_status = QLabel("●")
        self._led_status = led_status
        led_status.setStyleSheet(
            "color: %s; font-size: 10px;"
            % self._tons_tema()["medio"])
        self.lbl_mini_texto = QLabel(f"{self.nome_assistente} • Pronto")
        self.lbl_mini_texto.setAlignment(Qt.AlignCenter)
        self.lbl_mini_texto.setMinimumWidth(0)
        self.lbl_mini_texto.setFixedHeight(20)
        self.lbl_mini_texto.setWordWrap(False)
        self.lbl_mini_texto.setStyleSheet(f"color: #e4e4e7; font-size: {self.tamanho_atual}px; font-weight: 500;")

        # v7.15.3: pilula e so mostrador — mouse
        # atravessa pros eventos da moldura (hover
        # abrir); sem isso o container engolia o
        # enterEvent e so o clique abria.
        for _w_pilula in (self.container_pill,
                          self.avatar_mini,
                          led_status,
                          self.lbl_mini_texto):
            _w_pilula.setAttribute(
                Qt.WA_TransparentForMouseEvents,
                True)
        layout_pill.addStretch()
        layout_pill.addWidget(self.avatar_mini)
        layout_pill.addWidget(led_status)
        layout_pill.addWidget(self.lbl_mini_texto)
        layout_pill.addStretch()

        # --- TELA 1: INÍCIO (dashboard, sem chat) ---
        self.container_hub = QWidget()
        self.container_hub.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout_hub_conteudo = QHBoxLayout(self.container_hub)
        layout_hub_conteudo.setContentsMargins(10, 10, 10, 10)
        layout_hub_conteudo.setSpacing(10)

        sidebar_inicio = self._criar_barra_lateral()

        area_direita = QVBoxLayout()
        area_direita.setSpacing(6)
        area_direita.setContentsMargins(0, 0, 0, 0)

        # --- TELA 1: INÍCIO (dashboard: saudacao, cartoes, rapidos) ---
        # v5.3 parte B: o chat saiu daqui e foi para a tela Conversa
        # (17). O Inicio fica com a saudacao por horario, os cartoes e
        # os comandos rapidos, mais um campo rapido que leva a Conversa.
        self.lbl_saudacao = QLabel(saudacao_por_horario())
        self.lbl_saudacao.setStyleSheet(f"font-size: {self.tamanho_atual + 6}px; font-weight: bold; color: #f4f4f5;")
        area_direita.addWidget(self.lbl_saudacao)

        # --- HUD de presenca JARVIS + selo do cerebro
        # (v6.9.3): estado real (pronto/ouvindo/pensando/
        # falando) e "rodando local / cerebro na nuvem"
        # do provedor em uso. Compacto, sem rolagem.
        linha_hud = QHBoxLayout()
        linha_hud.setSpacing(8)
        linha_hud.setContentsMargins(0, 0, 0, 0)
        try:
            from hud_presenca import HudPresenca
            self.hud_presenca = HudPresenca()
        except Exception:
            self.hud_presenca = None
        if self.hud_presenca is not None:
            linha_hud.addWidget(self.hud_presenca)
        self.lbl_selo_cerebro = QLabel("")
        self.lbl_selo_cerebro.setStyleSheet(
            "background-color: #18191d; color: #a3e635; "
            "border: 1px solid #365314; border-radius: 10px; "
            "padding: 4px 10px; font-size: 12px; "
            "font-weight: bold;")
        self.lbl_selo_cerebro.setToolTip(
            "Cérebro em uso agora: Ollama roda local no "
            "seu PC; Groq/Gemini são nuvem. O selo muda "
            "com o provedor que responder de verdade.")
        linha_hud.addWidget(self.lbl_selo_cerebro)
        # Indicador visivel de microfone (palmas v7.2.6):
        # so aparece quando esta ouvindo de verdade.
        self.lbl_mic_palmas = QLabel(
            "● microfone ouvindo palmas")
        self.lbl_mic_palmas.setStyleSheet(
            "background-color: #451a03; color: #fbbf24; "
            "border: 1px solid #92400e; "
            "border-radius: 10px; padding: 4px 10px; "
            "font-size: 12px; font-weight: bold;")
        self.lbl_mic_palmas.setVisible(
            bool(getattr(self, "palmas_ouvindo", False)))
        linha_hud.addWidget(self.lbl_mic_palmas)
        # Indicador visivel do video ao vivo em
        # trechos pro Telegram (v7.4.9): so aparece
        # transmitindo de verdade.
        self.lbl_video_telegram = QLabel(
            "● vídeo ao vivo pro Telegram")
        self.lbl_video_telegram.setStyleSheet(
            "background-color: #450a0a; color: #f87171; "
            "border: 1px solid #991b1b; "
            "border-radius: 10px; padding: 4px 10px; "
            "font-size: 12px; font-weight: bold;")
        self.lbl_video_telegram.setVisible(bool(
            getattr(self, "_video_telegram_ativo",
                    False)))
        linha_hud.addWidget(self.lbl_video_telegram)
        linha_hud.addStretch()
        area_direita.addLayout(linha_hud)
        self._atualizar_selo_cerebro()

        # --- Cartao de mapa + tempo (v6.1): ocupa o espaco vazio do
        # meio do Inicio. (v6.2: a linha "Escreva, fale ou diga..." foi
        # removida daqui; o campo "Pergunte ao Ultron..." continua.)
        # Mapa preguicoso (v6.7.7): o cartao (rede/radar) so
        # nasce quando o Inicio abre pela primeira vez.
        self.cartao_mapa_tempo = None
        self._layout_inicio_direita = area_direita
        self._placeholder_mapa = QLabel("Mapa carregando...")
        self._placeholder_mapa.setAlignment(Qt.AlignCenter)
        self._placeholder_mapa.setStyleSheet(
            "background-color: #18191d; color: #71717a; "
            "border: 1px solid #27272a; border-radius: 10px; "
            "padding: 18px;")
        area_direita.addWidget(self._placeholder_mapa)

        # --- Cartoes do Inicio (v5): tarefas pendentes,
        # avisos. v7.7.6 (Senhor: "Lembretes vira
        # Atualizar" + "Versao embaixo Atualizar"): no
        # lugar/tamanho do cartao Lembretes, botao
        # Atualizar (28 px) com a versao real embaixo.
        # Lembrete por conversa/voz/Telegram continua;
        # so o cartao visual saiu.
        self.layout_cartoes = QHBoxLayout()
        self.layout_cartoes.setSpacing(8)
        self.cartao_atualizar_inicio = QWidget()
        self.cartao_atualizar_inicio.setStyleSheet(
            "background-color: #18191d; border: 1px solid "
            "#27272a; border-radius: 10px;")
        coluna_atualizar = QVBoxLayout(
            self.cartao_atualizar_inicio)
        coluna_atualizar.setContentsMargins(8, 6, 8, 6)
        coluna_atualizar.setSpacing(2)
        self.btn_atualizar_inicio = QPushButton("Atualizar")
        self.btn_atualizar_inicio.setCursor(
            Qt.PointingHandCursor)
        self.btn_atualizar_inicio.setFixedHeight(28)
        self.btn_atualizar_inicio.setStyleSheet(
            "background-color: #365314; color: #ecfccb; "
            "border: 1px solid #4d7c0f; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; "
            "padding: 2px 8px;")
        self.btn_atualizar_inicio.setToolTip(
            "Atualizar o Ultron pelo correio (confere, "
            "baixa só se houver versão nova, valida e "
            "aplica preservando seus dados). Lembretes "
            "por conversa/voz/Telegram continuam.")
        self.btn_atualizar_inicio.clicked.connect(
            self._atualizar_pelo_inicio)
        coluna_atualizar.addWidget(self.btn_atualizar_inicio)
        self.lbl_versao_atualizar_inicio = QLabel("")
        self.lbl_versao_atualizar_inicio.setAlignment(
            Qt.AlignCenter)
        self.lbl_versao_atualizar_inicio.setWordWrap(True)
        self.lbl_versao_atualizar_inicio.setStyleSheet(
            "color: #a1a1aa; font-size: 11px; "
            "background: transparent; border: none;")
        coluna_atualizar.addWidget(
            self.lbl_versao_atualizar_inicio)
        self.layout_cartoes.addWidget(
            self.cartao_atualizar_inicio, stretch=1)
        self.lbl_card_tarefas = QLabel("0\ntarefas pendentes")
        self.lbl_card_tarefas.setStyleSheet("background-color: #18191d; border: 1px solid #27272a; border-radius: 10px; padding: 8px 12px;")
        self.lbl_card_tarefas.setAlignment(Qt.AlignCenter)
        self.lbl_card_tarefas.setWordWrap(True)
        self.layout_cartoes.addWidget(
            self.lbl_card_tarefas, stretch=1)
        # v7.7.8 (Senhor: "Avisos vira Upload
        # GitHub"): mesmo lugar/padrao do Atualizar
        # (botao 28 px + estado real embaixo).
        # Avisos como funcao seguem por conversa/
        # voz/Telegram/briefing; so o cartao mudou.
        self.cartao_github_inicio = QWidget()
        self.cartao_github_inicio.setStyleSheet(
            "background-color: #18191d; border: 1px "
            "solid #27272a; border-radius: 10px;")
        coluna_github = QVBoxLayout(
            self.cartao_github_inicio)
        coluna_github.setContentsMargins(8, 6, 8, 6)
        coluna_github.setSpacing(2)
        self.btn_upload_github = QPushButton(
            "Upload GitHub")
        self.btn_upload_github.setCursor(
            Qt.PointingHandCursor)
        self.btn_upload_github.setFixedHeight(28)
        self.btn_upload_github.setStyleSheet(
            "background-color: #18191d; "
            "color: #f4f4f5; border: 1px solid "
            "#27272a; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; "
            "padding: 2px 8px;")
        self.btn_upload_github.setToolTip(
            "Clicar ENVIA meu código-fonte pro seu "
            "GitHub (o clique é sua confirmação), "
            "com varredura de segredo e só código "
            "do pacote limpo. Se o repositório for "
            "público, paro e peço confirmação "
            "reforçada na Conversa. Sem "
            "configurar, eu guio um por vez. "
            "'Abrir repo' só abre no navegador; "
            "'Diário' liga/desliga o envio "
            "automático 1 vez por dia depois das "
            "9h. Avisos seguem por "
            "conversa/voz/Telegram.")
        self.btn_upload_github.clicked.connect(
            self._upload_github_inicio)
        coluna_github.addWidget(self.btn_upload_github)
        self.lbl_estado_github = QLabel("")
        self.lbl_estado_github.setAlignment(
            Qt.AlignCenter)
        self.lbl_estado_github.setWordWrap(True)
        self.lbl_estado_github.setStyleSheet(
            "color: #a1a1aa; font-size: 11px; "
            "font-style: italic; "
            "background: transparent; border: none;")
        coluna_github.addWidget(self.lbl_estado_github)
        # v7.8.4: interruptor do diario + abrir o
        # repo (a funcao antiga do botao Upload),
        # 28 px, no mesmo cartao.
        linha_github = QHBoxLayout()
        linha_github.setContentsMargins(0, 0, 0, 0)
        linha_github.setSpacing(4)
        self.btn_diario_github = QPushButton(
            "Diário: ligado")
        self.btn_diario_github.setCursor(
            Qt.PointingHandCursor)
        self.btn_diario_github.setFixedHeight(28)
        self.btn_diario_github.setToolTip(
            "Upload automático 1 vez por dia "
            "depois das 9h, quando eu estiver "
            "acordado (não acordo do 'dorme' pra "
            "isso). Se já subiu hoje, não repito; "
            "se falhar, só tento amanhã. Clicar "
            "liga/desliga e fica guardado.")
        self.btn_diario_github.clicked.connect(
            self._alternar_diario_github)
        linha_github.addWidget(
            self.btn_diario_github, stretch=1)
        self.btn_abrir_repo = QPushButton(
            "Abrir repo")
        self.btn_abrir_repo.setCursor(
            Qt.PointingHandCursor)
        self.btn_abrir_repo.setFixedHeight(28)
        self.btn_abrir_repo.setStyleSheet(
            "background-color: #18191d; "
            "color: #f4f4f5; border: 1px solid "
            "#27272a; border-radius: 6px; "
            "font-size: 11px; padding: 2px 6px;")
        self.btn_abrir_repo.setToolTip(
            "Abre seu repositório no navegador "
            "(não envia nada). Também vale dizer "
            "'abre o github'.")
        self.btn_abrir_repo.clicked.connect(
            self._abrir_repo_inicio)
        linha_github.addWidget(
            self.btn_abrir_repo, stretch=1)
        coluna_github.addLayout(linha_github)
        self.layout_cartoes.addWidget(
            self.cartao_github_inicio, stretch=1)
        area_direita.addLayout(self.layout_cartoes)
        self._atualizar_cartoes_inicio()

        # --- Comandos rapidos clicaveis (compactos, 28 px) ---
        # v7.7.3 (print do Senhor): "Que horas sao" virou
        # "Instalar em outro PC" (Linux) e "Toca Spotify"
        # virou "Instalar no Windows". Hora/musica por
        # conversa/voz seguem existindo; so o atalho saiu.
        linha_rapidos = QHBoxLayout()
        linha_rapidos.setSpacing(6)
        estilo_rapido = ("background-color: #18191d; "
            "color: #f4f4f5; border: 1px solid #27272a; "
            "border-radius: 6px; font-size: 12px; "
            "padding: 2px 8px;")
        self.btn_instalar_linux = QPushButton(
            "Instalar: Linux")
        self.btn_instalar_linux.setToolTip(
            "Instalar no Linux (outro PC)")
        self.btn_instalar_windows = QPushButton(
            "Instalar: Windows")
        self.btn_instalar_windows.setToolTip(
            "Instalar no Windows")
        for botao, sistema in (
                (self.btn_instalar_linux, "linux"),
                (self.btn_instalar_windows, "windows")):
            botao.setCursor(Qt.PointingHandCursor)
            botao.setFixedHeight(28)
            botao.setStyleSheet(estilo_rapido)
            botao.clicked.connect(
                lambda _, s=sistema:
                self.gerar_instalador_portatil(s))
            linha_rapidos.addWidget(botao, stretch=1)
        # v7.8.7: estagio 2 visivel na Inicio — botao
        # "Instalar completo" (28 px) + estado real do
        # lado (leve/completo/instalando %). Primeiro
        # clique mostra o que falta e o tamanho no
        # proprio botao; segundo clique e o sim.
        self.btn_instalar_completo = QPushButton(
            "Instalar completo")
        self.btn_instalar_completo.setCursor(
            Qt.PointingHandCursor)
        self.btn_instalar_completo.setFixedHeight(28)
        self.btn_instalar_completo.setStyleSheet(
            "background-color: #365314; "
            "color: #ecfccb; border: 1px solid "
            "#4d7c0f; border-radius: 6px; "
            "font-size: 12px; font-weight: bold; "
            "padding: 2px 8px;")
        self.btn_instalar_completo.setToolTip(
            "Estágio 2: instala o resto (câmera/rosto, "
            "voz Piper, áudio, Google…) de fonte "
            "oficial, só o que falta. Primeiro clique "
            "mostra o que vai baixar e o tamanho; "
            "segundo clique confirma. Também vale "
            "dizer 'instalar completo'.")
        self.btn_instalar_completo.clicked.connect(
            self._clique_instalar_completo)
        self.btn_instalar_completo.setMinimumWidth(152)
        linha_rapidos.addWidget(
            self.btn_instalar_completo)
        self.lbl_estado_completo = QLabel("")
        self.lbl_estado_completo.setStyleSheet(
            "color: #a1a1aa; font-size: 11px; "
            "font-style: italic; background: "
            "transparent; border: none;")
        linha_rapidos.addWidget(
            self.lbl_estado_completo)
        # Rotulo curto (v7.7.6, menu em dobro encolhe
        # o conteudo); o clique manda a frase inteira.
        b_tempo = QPushButton("Tempo em Itaguaí")
        b_tempo.setCursor(Qt.PointingHandCursor)
        b_tempo.setFixedHeight(28)
        b_tempo.setStyleSheet(estilo_rapido)
        b_tempo.clicked.connect(
            lambda: self.enviar_mensagem_texto(
                "Como está o tempo em Itaguaí"))
        b_tempo.setToolTip("Como está o tempo "
                           "em Itaguaí")
        b_tempo.setMinimumWidth(132)
        linha_rapidos.addWidget(b_tempo)
        area_direita.addLayout(linha_rapidos)

        # --- Campo rapido do Inicio: escreve aqui e vai para a Conversa ---
        self.input_inicio = QLineEdit()
        self.input_inicio.setPlaceholderText(f"Pergunte ao {NOME_ASSISTENTE}...")
        self.input_inicio.setStyleSheet(f"background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px; font-size: {self.tamanho_atual}px;")
        self.input_inicio.returnPressed.connect(self._enviar_do_inicio)
        self.input_inicio.textChanged.connect(self._ao_digitar)
        area_direita.addWidget(self.input_inicio)

        layout_hub_conteudo.addWidget(sidebar_inicio)
        layout_hub_conteudo.addLayout(area_direita)

        # --- TELA 17: CONVERSA (chat proprio, separado do Inicio) ---
        self.container_conversa = QWidget()
        self.container_conversa.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout_conv_geral = QHBoxLayout(self.container_conversa)
        layout_conv_geral.setContentsMargins(10, 10, 10, 10)
        layout_conv_geral.setSpacing(10)
        layout_conv_geral.addWidget(self._criar_barra_lateral())

        area_conv = QVBoxLayout()
        area_conv.setSpacing(6)
        area_conv.setContentsMargins(0, 0, 0, 0)

        # Cabecalho: avatar + nome + bolinha verde "online" + Limpar.
        linha_conv_topo = QHBoxLayout()
        linha_conv_topo.setSpacing(6)
        avatar_conv = RoboAvatar(28, aparencia=self.aparencia)
        self.avatares.append(avatar_conv)
        linha_conv_topo.addWidget(avatar_conv)
        lbl_conv_nome = QLabel(self.nome_assistente)
        lbl_conv_nome.setStyleSheet(f"font-size: {self.tamanho_atual + 1}px; font-weight: bold;")
        self.labels_nome.append(lbl_conv_nome)
        linha_conv_topo.addWidget(lbl_conv_nome)
        lbl_conv_online = QLabel("● online")
        lbl_conv_online.setStyleSheet(f"color: #22c55e; font-size: {self.tamanho_atual - 2}px;")
        linha_conv_topo.addWidget(lbl_conv_online)
        # Selo da escada (v7.3.4): onde resolveu, na
        # linguagem dele — aqui no PC / Llama daqui de
        # casa / cerebro na nuvem.
        self.lbl_selo_conversa = QLabel("")
        self.lbl_selo_conversa.setStyleSheet(
            "background-color: #18191d; color: #a3e635; "
            "border: 1px solid #365314; "
            "border-radius: 10px; padding: 2px 8px; "
            "font-size: 11px; font-weight: bold;")
        linha_conv_topo.addWidget(self.lbl_selo_conversa)
        self.lbl_video_conversa = QLabel(
            "● vídeo ao vivo pro Telegram")
        self.lbl_video_conversa.setStyleSheet(
            "background-color: #450a0a; color: #f87171; "
            "border: 1px solid #991b1b; "
            "border-radius: 10px; padding: 2px 8px; "
            "font-size: 11px; font-weight: bold;")
        self.lbl_video_conversa.setVisible(bool(
            getattr(self, "_video_telegram_ativo",
                    False)))
        linha_conv_topo.addWidget(
            self.lbl_video_conversa)
        linha_conv_topo.addStretch()
        # Dias guardados (v7.3.3): ontem acessivel, hoje
        # limpo a meia-noite; botoes de 28 px, sem rolagem
        # nova (a unica QScrollArea continua a da conversa).
        self.lbl_dia_conversa = QLabel("")
        self.lbl_dia_conversa.setStyleSheet(
            "color: #a1a1aa; font-size: 12px;")
        linha_conv_topo.addWidget(self.lbl_dia_conversa)
        estilo_dia = ("background-color: #18191d; "
                      "color: #f4f4f5; border: 1px solid "
                      "#27272a; border-radius: 6px; "
                      "font-size: 12px; padding: 2px 8px;")
        self.btn_conversa_ontem = QPushButton("Ontem")
        self.btn_conversa_ontem.setCursor(
            Qt.PointingHandCursor)
        self.btn_conversa_ontem.setFixedHeight(28)
        self.btn_conversa_ontem.setStyleSheet(estilo_dia)
        self.btn_conversa_ontem.clicked.connect(
            lambda: self._mostrar_dia_conversa(
                date.today() - timedelta(days=1)))
        linha_conv_topo.addWidget(self.btn_conversa_ontem)
        self.btn_conversa_hoje = QPushButton("Hoje")
        self.btn_conversa_hoje.setCursor(
            Qt.PointingHandCursor)
        self.btn_conversa_hoje.setFixedHeight(28)
        self.btn_conversa_hoje.setStyleSheet(estilo_dia)
        self.btn_conversa_hoje.clicked.connect(
            lambda: self._mostrar_dia_conversa(date.today()))
        linha_conv_topo.addWidget(self.btn_conversa_hoje)
        self.btn_limpar_chat = QPushButton("Limpar")
        self.btn_limpar_chat.setCursor(Qt.PointingHandCursor)
        self.btn_limpar_chat.setFixedHeight(28)
        self.btn_limpar_chat.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px; padding: 2px 8px;")
        self.btn_limpar_chat.clicked.connect(self._limpar_chat)
        linha_conv_topo.addWidget(self.btn_limpar_chat)
        area_conv.addLayout(linha_conv_topo)

        # --- Conversa com rolagem (v6.7.6, excecao pedida pelo
        # Carlos): a UNICA QScrollArea do app inteiro fica aqui,
        # pra rolar a conversa do dia inteiro sem mensagem
        # antiga sumir. A paginacao Antigas/Recentes saiu.
        # NENHUMA outra tela ganha rolagem.
        container_mensagens = QWidget()
        container_mensagens.setStyleSheet("background-color: #18191d;")
        self.layout_chat = QVBoxLayout(container_mensagens)
        self.layout_chat.setContentsMargins(12, 12, 12, 12)
        self.layout_chat.setSpacing(8)
        self.layout_chat.addStretch()

        # Saudacao de mordomo filtrada pela rede de seguranca
        # (v6.8.2): nada de apresentacao de atendente nem
        # "como posso ajudar" na abertura.
        if saudacao_abertura is not None:
            _saudacao = saudacao_abertura()
        else:
            _saudacao = (f"{saudacao_por_horario()} "
                         "Casa em ordem, posto assumido — "
                         "diga o que manda.")
        self._balao_inicial = (
            self._com_hora(_saudacao),
            f"background-color: #27272a; color: #e4e4e7; padding: 8px 14px; border-radius: 10px; font-size: {self.tamanho_atual}px;",
            Qt.AlignLeft)
        # v7.3.3: reabre onde estava — conversa de hoje
        # guardada volta inteira (reinicio/atualizacao nao
        # apaga); dia novo comeca so com a saudacao. A
        # restauracao de verdade roda depois que a area de
        # rolagem existe (abaixo).
        self.historico_chat.append(self._balao_inicial)

        self.area_rolagem_chat = QScrollArea()
        self.area_rolagem_chat.setWidgetResizable(True)
        self.area_rolagem_chat.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff)
        self.area_rolagem_chat.setVerticalScrollBarPolicy(
            Qt.ScrollBarAsNeeded)
        self.area_rolagem_chat.setStyleSheet(
            "QScrollArea { background-color: #18191d; "
            "border: 1px solid #27272a; border-radius: 12px; }"
            "QScrollBar:vertical { background: #18191d; "
            "width: 10px; margin: 2px; }"
            "QScrollBar::handle:vertical { background: #3f3f46; "
            "border-radius: 5px; min-height: 30px; }"
            "QScrollBar::add-line:vertical, "
            "QScrollBar::sub-line:vertical { height: 0px; }")
        self.area_rolagem_chat.setWidget(container_mensagens)
        # Mensagem nova rola pro fim mesmo com o layout ainda
        # assentando a altura: rangeChanged completa o servico.
        self._chat_fim_ate = 0.0
        self.area_rolagem_chat.verticalScrollBar().rangeChanged.connect(
            self._ao_mudar_curso_chat)
        # Posicao de leitura guardada por dia (v7.3.3).
        self.area_rolagem_chat.verticalScrollBar() \
            .valueChanged.connect(self._ao_rolar_conversa)
        area_conv.addWidget(self.area_rolagem_chat, stretch=1)
        # Restaura a conversa de hoje guardada (ou comeca
        # o dia limpo com a saudacao, se nao tinha nada).
        self._mostrar_dia_conversa(date.today())

        self.input_cmd = QLineEdit()
        self.input_cmd.setPlaceholderText(f"Escreva ou fale com o {NOME_ASSISTENTE}...")
        self.input_cmd.setStyleSheet(f"background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 10px; padding: 10px 14px; font-size: {self.tamanho_atual}px;")
        self.input_cmd.returnPressed.connect(self.enviar_mensagem)
        self.input_cmd.textChanged.connect(self._ao_digitar)
        area_conv.addWidget(self.input_cmd)

        layout_conv_geral.addLayout(area_conv)

        # --- TELA ULTRON (antiga Entalho, renomeada na v6.7.6) ---
        # Pilula no topo da tela + area "Atualizar o Ultron", que
        # saiu da tela Habitos. Compacta, sem rolagem: cabe nos
        # 540 px do painel (medido offscreen). "Entalho" continua
        # valendo como alias interno de navegacao.
        self.container_entalho = QWidget()
        self.container_entalho.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        layout_ent_geral = QHBoxLayout(self.container_entalho)
        layout_ent_geral.setContentsMargins(10, 10, 10, 10)
        layout_ent_geral.setSpacing(10)
        layout_ent_geral.addWidget(self._criar_barra_lateral())

        conteudo_ent = QWidget()
        conteudo_ent.setStyleSheet("background-color: #121316; color: #f4f4f5;")
        area_ent_direita = QVBoxLayout(conteudo_ent)
        area_ent_direita.setSpacing(6)
        area_ent_direita.setContentsMargins(0, 0, 0, 0)

        lbl_ent_titulo = QLabel("Ultron")
        lbl_ent_titulo.setStyleSheet(f"font-size: {self.tamanho_atual + 2}px; font-weight: bold;")
        area_ent_direita.addWidget(lbl_ent_titulo)
        lbl_ent_desc = QLabel("A pílula no topo da tela e a atualização pelo zip.")
        lbl_ent_desc.setWordWrap(True)
        lbl_ent_desc.setStyleSheet(f"color: #71717a; font-size: {self.tamanho_atual - 2}px;")
        area_ent_direita.addWidget(lbl_ent_desc)
        self.lbl_desempenho_ultron = QLabel("")
        self.lbl_desempenho_ultron.setWordWrap(True)
        self.lbl_desempenho_ultron.setStyleSheet(
            "color: #a3e635; font-size: 11px;")
        area_ent_direita.addWidget(self.lbl_desempenho_ultron)

        lbl_modo = QLabel("Abrir o painel:")
        area_ent_direita.addWidget(lbl_modo)
        linha_modo = QHBoxLayout()
        linha_modo.setSpacing(6)
        self.botoes_modo_entalho = {}
        for modo in ("mouse", "clicando"):
            b = QPushButton("Passando o mouse" if modo == "mouse" else "Clicando")
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.clicked.connect(lambda _, m=modo: self._escolher_modo_entalho(m))
            linha_modo.addWidget(b)
            self.botoes_modo_entalho[modo] = b
        area_ent_direita.addLayout(linha_modo)
        self._atualizar_botoes_modo_entalho()

        # Spins do entalho com estilo escuro proprio, valor inicial
        # (120 / 450 / 0) e largura fixa de 70 px.
        estilo_spin_escuro = (
            f"background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; "
            f"border-radius: 6px; padding: 4px; font-size: {self.tamanho_atual}px;"
        )
        linha_tempos = QHBoxLayout()
        linha_tempos.setSpacing(6)
        linha_tempos.addWidget(QLabel("Abrir (ms):"))
        self.spin_tempo_abrir = QSpinBox()
        self.spin_tempo_abrir.setRange(0, 1000)
        self.spin_tempo_abrir.setValue(120 if self.tempo_abrir_ms is None else self.tempo_abrir_ms)
        self.spin_tempo_abrir.setFixedWidth(70)
        self.spin_tempo_abrir.setFixedHeight(28)
        self.spin_tempo_abrir.setStyleSheet(estilo_spin_escuro)
        self.spin_tempo_abrir.valueChanged.connect(
            self._ao_mudar_tempo_abrir)
        linha_tempos.addWidget(self.spin_tempo_abrir)
        linha_tempos.addWidget(QLabel("Fechar (ms):"))
        self.spin_tempo_fechar = QSpinBox()
        self.spin_tempo_fechar.setRange(0, 2000)
        self.spin_tempo_fechar.setValue(450 if self.tempo_fechar_ms is None else self.tempo_fechar_ms)
        self.spin_tempo_fechar.setFixedWidth(70)
        self.spin_tempo_fechar.setFixedHeight(28)
        self.spin_tempo_fechar.setStyleSheet(estilo_spin_escuro)
        self.spin_tempo_fechar.valueChanged.connect(
            self._ao_mudar_tempo_fechar)
        linha_tempos.addWidget(self.spin_tempo_fechar)
        linha_tempos.addStretch()
        area_ent_direita.addLayout(linha_tempos)

        linha_pos = QHBoxLayout()
        linha_pos.setSpacing(6)
        linha_pos.addWidget(QLabel("Posição (px, 0 = centro):"))
        self.spin_posicao = QSpinBox()
        self.spin_posicao.setRange(-400, 400)
        self.spin_posicao.setValue(0 if self.posicao_px is None else self.posicao_px)
        self.spin_posicao.setFixedWidth(70)
        self.spin_posicao.setFixedHeight(28)
        self.spin_posicao.setStyleSheet(estilo_spin_escuro)
        self.spin_posicao.valueChanged.connect(
            self._ao_mudar_posicao)
        linha_pos.addWidget(self.spin_posicao)
        linha_pos.addStretch()
        area_ent_direita.addLayout(linha_pos)

        # Cor + Visual na mesma linha (v6.7.6: compactar pra
        # caber a area de atualizacao sem rolagem).
        linha_cor_vis = QHBoxLayout()
        linha_cor_vis.setSpacing(6)
        linha_cor_vis.addWidget(QLabel("Cor:"))
        self.botoes_cor_entalho = {}
        for cor in ("Preto", "Branco"):
            b = QPushButton(cor)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.setMinimumWidth(80)
            b.clicked.connect(lambda _, c=cor: self._escolher_cor_entalho(c))
            linha_cor_vis.addWidget(b)
            self.botoes_cor_entalho[cor] = b
        linha_cor_vis.addWidget(QLabel("Visual:"))
        self.botoes_visual = {}
        for vis in ("Clássico", "Aurora"):
            b = QPushButton(vis)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(28)
            b.setMinimumWidth(80)
            b.clicked.connect(lambda _, v=vis: self._escolher_visual(v))
            linha_cor_vis.addWidget(b)
            self.botoes_visual[vis] = b
        linha_cor_vis.addStretch()
        area_ent_direita.addLayout(linha_cor_vis)
        self._atualizar_botoes_cor_entalho()
        self._atualizar_botoes_visual()

        # Salvar + Reiniciar na mesma linha (compactar, v6.7.6).
        linha_salvar = QHBoxLayout()
        linha_salvar.setSpacing(6)
        self.btn_salvar_ent = QPushButton("Salvar entalho")
        self.btn_salvar_ent.setCursor(Qt.PointingHandCursor)
        self.btn_salvar_ent.setFixedHeight(28)
        self.btn_salvar_ent.setStyleSheet("background-color: #365314; color: #ecfccb; border-radius: 6px; padding: 4px; font-weight: bold; font-size: 12px;")
        self.btn_salvar_ent.clicked.connect(self.salvar_configuracoes_entalho)
        linha_salvar.addWidget(self.btn_salvar_ent, stretch=1)
        # Reiniciar Ultron (v5.8, a pedido do Carlos): pergunta
        # antes e chama o reiniciar_ultron() robusto da v6.7.4.
        self.btn_reiniciar_ent = QPushButton("Reiniciar Ultron")
        self.btn_reiniciar_ent.setCursor(Qt.PointingHandCursor)
        self.btn_reiniciar_ent.setFixedHeight(28)
        self.btn_reiniciar_ent.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px; font-weight: bold; padding: 4px;")
        self.btn_reiniciar_ent.clicked.connect(self._confirmar_reiniciar)
        linha_salvar.addWidget(self.btn_reiniciar_ent, stretch=1)
        # Desligar (v7.10.8, pedido do Senhor): DO
        # LADO do Reiniciar, mesmo tamanho (28 px),
        # rotulo exato 'Desligar'. Desliga so o
        # Ultron (nao o PC), com confirmacao; volta
        # abrindo de novo ou no proximo login.
        self.btn_desligar_ent = QPushButton("Desligar")
        self.btn_desligar_ent.setCursor(Qt.PointingHandCursor)
        self.btn_desligar_ent.setFixedHeight(28)
        self.btn_desligar_ent.setToolTip(
            "Desliga só o Ultron (não o PC): para e "
            "salva a gravação, fecha olhos, câmera, "
            "Telegram e pílula. Volta abrindo de "
            "novo ou no próximo login.")
        self.btn_desligar_ent.setStyleSheet("background-color: #450a0a; color: #fecaca; border: 1px solid #7f1d1d; border-radius: 6px; font-size: 12px; font-weight: bold; padding: 4px;")
        self.btn_desligar_ent.clicked.connect(self._confirmar_desligar)
        linha_salvar.addWidget(self.btn_desligar_ent, stretch=1)
        area_ent_direita.addLayout(linha_salvar)
        # Acordar com o PC (v7.3.2): botao liga/desliga
        # gravando a entrada de autostart de verdade e
        # conferindo relendo; rotulo vem do estado real.
        self.btn_acordar_pc = QPushButton(
            "Acordar com o PC: conferindo...")
        self.btn_acordar_pc.setCursor(Qt.PointingHandCursor)
        self.btn_acordar_pc.setFixedHeight(28)
        self.btn_acordar_pc.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px; font-weight: bold; padding: 4px;")
        self.btn_acordar_pc.clicked.connect(
            self._alternar_acordar_pc)
        area_ent_direita.addWidget(self.btn_acordar_pc)
        QTimer.singleShot(300, self._atualizar_btn_acordar)

        # Atualizar o Ultron (v6.7.6): saiu de Habitos, mora
        # aqui. O timer da vigia automatica vai junto, uma
        # instancia so; o habito continua marcado em Habitos.
        self.area_atualizar = None
        if AreaAtualizarUltron is not None:
            try:
                self.area_atualizar = AreaAtualizarUltron(
                    self, self.tamanho_atual,
                    janela_principal=self,
                    ao_mudar_habitos=lambda: getattr(
                        getattr(self, "tela_habitos", None),
                        "_recarregar_habitos", lambda: None)())
            except Exception:
                self.area_atualizar = None
        if self.area_atualizar is not None:
            area_ent_direita.addWidget(self.area_atualizar)
        else:
            lbl_sem_atualizador = QLabel(
                "Atualizar o Ultron: falta o arquivo "
                "atualizador_tela.py na pasta (cópia incompleta).")
            lbl_sem_atualizador.setWordWrap(True)
            lbl_sem_atualizador.setStyleSheet(
                "color: #a1a1aa; font-size: 12px;")
            area_ent_direita.addWidget(lbl_sem_atualizador)

        area_ent_direita.addStretch()
        # Aba Ultron com paginas (v7.6.7 papel vivo;
        # v7.6.9 voz): 1 = a de sempre (pilula +
        # atualizar); 2 = Papel vivo; 3 = Voz
        # (mordomo/motores, saiu de Configuracoes).
        # Navegacao por botoes pequenos no topo.
        direita_ultron = QWidget()
        direita_ultron.setStyleSheet(
            "background-color: #121316; color: #f4f4f5;")
        layout_direita_ultron = QVBoxLayout(
            direita_ultron)
        layout_direita_ultron.setContentsMargins(
            0, 0, 0, 0)
        layout_direita_ultron.setSpacing(6)
        linha_paginas = QHBoxLayout()
        linha_paginas.setSpacing(6)
        self.botoes_pagina_ultron = {}
        for indice_pag, rotulo_pag in (
                (0, "Ultron"), (1, "Papel vivo"),
                (2, "Voz")):
            b_pag = QPushButton(rotulo_pag)
            b_pag.setFixedHeight(28)
            b_pag.setMinimumWidth(104)
            b_pag.setCursor(Qt.PointingHandCursor)
            b_pag.clicked.connect(
                lambda _c=False, i=indice_pag:
                self.mostrar_pagina_ultron(i))
            linha_paginas.addWidget(b_pag)
            self.botoes_pagina_ultron[indice_pag] = b_pag
        linha_paginas.addStretch()
        layout_direita_ultron.addLayout(linha_paginas)
        self.paginas_ultron = QStackedLayout()
        self.paginas_ultron.setContentsMargins(0, 0, 0, 0)
        self.pagina_ultron_principal = conteudo_ent
        self.paginas_ultron.addWidget(conteudo_ent)
        self.pagina_papel_vivo = None
        if PaginaPapelVivo is not None:
            try:
                self.pagina_papel_vivo = PaginaPapelVivo(
                    self)
            except Exception:
                self.pagina_papel_vivo = None
        if self.pagina_papel_vivo is None:
            self.pagina_papel_vivo = self._placeholder_tela(
                "Papel vivo em construção nesta "
                "instalação, Senhor.")
        self.paginas_ultron.addWidget(
            self.pagina_papel_vivo)
        # v7.6.9: pagina Voz (terceira), preguicosa:
        # nasce no primeiro clique, abertura leve.
        self.pagina_voz_ultron = None
        self._placeholder_voz_ultron = \
            self._placeholder_tela(
                "Voz carregando, Senhor...")
        self.paginas_ultron.addWidget(
            self._placeholder_voz_ultron)
        layout_direita_ultron.addLayout(
            self.paginas_ultron, stretch=1)
        layout_ent_geral.addWidget(
            direita_ultron, stretch=1)
        self.mostrar_pagina_ultron(0)

        # --- TELAS PESADAS PREGUICOSAS (v6.7.7) ---
        # Grafo, Meu PC, Habitos, Musica, Imersivo, camera
        # (Protecao), Configuracoes e Diario so nascem quando
        # a tela abre pela primeira vez (_garantir_tela): a
        # abertura do app nao paga o custo de todas. O
        # container com sidebar + "Carregando..." entra no
        # stack no lugar; a fabrica troca pelo widget real.
        self._telas_preguicosas = {}
        self.tela_organizar = None
        self.container_organizar = None

        def _registrar_preguicosa(indice, atributo, nome,
                                  fabrica):
            container = QWidget()
            layout = QHBoxLayout(container)
            layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(10)
            layout.addWidget(self._criar_barra_lateral())
            placeholder = QLabel("Carregando %s..." % nome)
            placeholder.setAlignment(Qt.AlignCenter)
            placeholder.setStyleSheet(
                "color: #71717a; font-size: 13px;")
            layout.addWidget(placeholder, stretch=1)
            setattr(self, atributo, None)
            self._telas_preguicosas[indice] = (
                atributo, layout, placeholder, fabrica)
            return container

        self.container_memoria = _registrar_preguicosa(
            2, "tela_grafo_widget", "Memória",
            lambda: TelaMemoriaGrafo(self, self.tamanho_atual))
        self.container_meupc = _registrar_preguicosa(
            3, "tela_meupc", "Meu PC",
            lambda: TelaMeuPC(self, self.tamanho_atual))
        # Habitos oculto (v7.3.3): indice 4 placeholder
        # pra nao renumerar; dados/funcao preservados.
        self.tela_habitos = None
        self.container_habitos = self._tela_com_sidebar(
            self._placeholder_tela(
                "Hábitos saiu do menu, Senhor — quem "
                "controla agora é a Muse. Seus dados "
                "continuam guardados."))
        self.container_musica = _registrar_preguicosa(
            5, "tela_musica", "Música",
            lambda: TelaMusica(self, self.tamanho_atual))
        # Imersivo sem sidebar: placeholder direto no stack,
        # trocado na primeira abertura (indice 6).
        self.tela_imersivo = None
        self._placeholder_imersivo = self._placeholder_tela(
            "Carregando Modo imersivo...")
        self._telas_preguicosas[6] = (
            "tela_imersivo", None, self._placeholder_imersivo,
            lambda: TelaImersivo(self, self.tamanho_atual))
        # Celular de verdade (v6.9.5): bot do Telegram.
        if TelaCelular is not None:
            try:
                self.tela_celular = TelaCelular(
                    self, self.tamanho_atual)
            except Exception:
                self.tela_celular = None
        else:
            self.tela_celular = None
        if self.tela_celular is None:
            self.tela_celular = TelaEmBreve(
                self, self.tamanho_atual, "Celular",
                "A tela do bot do Telegram não carregou "
                "nesta instalação.",
                "celular_tela.py e telegram_bot.py na "
                "pasta do Ultron.", cor="#2dd4bf")
        self.container_celular = self._tela_com_sidebar(self.tela_celular)

        def _fabrica_protecao():
            if TelaProtecaoRosto is not None:
                try:
                    return TelaProtecaoRosto(
                        self, self.tamanho_atual)
                except Exception:
                    pass
            return TelaEmBreve(
                self, self.tamanho_atual, "Proteção",
                "A tela de proteção não carregou nesta instalação.",
                "protecao_rosto.py na pasta do Ultron.",
                cor="#fb7185")

        self.container_protecao = _registrar_preguicosa(
            10, "tela_protecao", "Proteção",
            _fabrica_protecao)
        # v7.1.3: a tela que era "Em breve" (Notificacoes)
        # virou Noticias — as materias do letreiro com
        # fonte e hora, jornal velho limpo, clicar abre
        # a materia. Mesmo indice 11 de sempre.
        if TelaNoticias is not None:
            try:
                self.tela_noticias = TelaNoticias(
                    self, self.tamanho_atual)
            except Exception:
                self.tela_noticias = None
        else:
            self.tela_noticias = None
        if self.tela_noticias is None:
            self.tela_noticias = TelaEmBreve(
                self, self.tamanho_atual, "Notícias",
                "A tela de notícias não carregou nesta "
                "instalação.",
                "noticias_tela.py e letreiro.py na pasta "
                "do Ultron.", cor="#d6c48f")
        # Alias antigo: codigo que procurava a tela de
        # notificacoes cai na de noticias.
        self.tela_notificacoes = self.tela_noticias
        self.container_noticias = self._tela_com_sidebar(
            self.tela_noticias)
        self.container_notificacoes = self.container_noticias

        def _fabrica_configuracoes():
            if TelaConfiguracoes is not None:
                try:
                    return TelaConfiguracoes(self)
                except Exception:
                    pass
            return self._placeholder_tela(
                "Configurações em construção")

        self.container_configuracoes = _registrar_preguicosa(
            12, "tela_configuracoes", "Configurações",
            _fabrica_configuracoes)

        # Diario (v7.3.3): mora em Configuracoes ->
        # Diario (aba propria, instancia unica la).
        # Indice 13 placeholder pra nao renumerar;
        # trocar_tela(13, "Diário do Ultron") redireciona.
        self.tela_diario = None
        self.container_diario = self._tela_com_sidebar(
            self._placeholder_tela(
                "O Diário agora vive em Configurações "
                "→ Diário, Senhor."))

        # Rotinas (v7.3.3): a tela mora em Configuracoes
        # -> Rotinas (aba propria, instancia unica la).
        # O indice 14 fica como placeholder pra nao
        # renumerar Casa/Caderno/Navegador; quem chamar
        # trocar_tela(14, "Rotinas") e redirecionado pra
        # aba nova em _trocar_tela_impl.
        self.tela_rotinas_gatilho = None
        self.container_rotinas = self._tela_com_sidebar(
            self._placeholder_tela(
                "Rotinas agora vive em Configurações "
                "→ Rotinas, Senhor."))

        def _fabrica_casa():
            if TelaCasa is not None:
                try:
                    return TelaCasa(self, self.tamanho_atual)
                except Exception:
                    pass
            return self._placeholder_tela(
                "Casa em construção")

        self.container_casa = _registrar_preguicosa(
            15, "tela_casa", "Casa", _fabrica_casa)

        def _fabrica_caderno():
            if TelaCaderno is not None:
                try:
                    return TelaCaderno(
                        self, self.tamanho_atual)
                except Exception:
                    pass
            return self._placeholder_tela(
                "Caderno em construção")

        self.container_caderno = _registrar_preguicosa(
            16, "tela_caderno", "Caderno", _fabrica_caderno)

        # Navegador (v7.3.3): mini navegador e pro
        # YouTube dentro da Musica; indice 17 placeholder
        # pra nao renumerar, trocar_tela(17) redireciona
        # pra Musica -> YouTube.
        self.tela_navegador = None
        self.container_navegador = self._tela_com_sidebar(
            self._placeholder_tela(
                "O YouTube agora vive dentro da Música, "
                "Carlos — botão YouTube lá em cima."))

        def _fabrica_olho():
            if TelaOlhoDeDeus is not None:
                try:
                    return TelaOlhoDeDeus(
                        self, self.tamanho_atual)
                except Exception:
                    pass
            return TelaEmBreve(
                self, self.tamanho_atual,
                "Olho de Deus",
                "A tela do Olho de Deus não "
                "carregou nesta instalação.",
                "olho_deus_tela.py e olho_deus.py "
                "na pasta do Ultron.", cor="#38bdf8")

        self.container_olho = _registrar_preguicosa(
            18, "tela_olho", "Olho de Deus",
            _fabrica_olho)

        def _fabrica_otimizar_windows():
            if TelaOtimizarWindows is not None:
                try:
                    return TelaOtimizarWindows(
                        self, self.tamanho_atual)
                except Exception:
                    pass
            return TelaEmBreve(
                self, self.tamanho_atual,
                "Otimizar Windows",
                "A tela de otimização do "
                "Windows não carregou nesta "
                "instalação.",
                "otimizacao_windows_tela.py e "
                "otimizacao_windows.py na "
                "pasta do Ultron.",
                cor="#60a5fa")

        self.container_otimizar_windows = \
            _registrar_preguicosa(
                19, "tela_otimizar_windows",
                "Otimizar Windows",
                _fabrica_otimizar_windows)

        # 16 telas no stack. Índices:
        # 0 Pílula, 1 Início, 2 Memória, 3 Meu PC, 4 Hábitos,
        # 5 Música, 6 Modo imersivo, 7 Ultron, 8 Conversa,
        # 9 Celular, 10 Proteção, 11 Notícias,
        # 12 Configurações, 13 Diário do Ultron (Modo Vivo).
        # Quem chama trocar_tela pelo NOME cai certo; o nome
        # "Organizar" redireciona pra Conversa com aviso.
        self.stack.addWidget(self.container_pill)    # 0 (Pílula)
        self.stack.addWidget(self.container_hub)     # 1 (Início)
        self.stack.addWidget(self.container_memoria) # 2 (Memória)
        self.stack.addWidget(self.container_meupc)   # 3 (Meu PC)
        self.stack.addWidget(self.container_habitos)   # 4 (placeholder; Habitos oculto)
        self.stack.addWidget(self.container_musica)    # 5 (Música)
        self.stack.addWidget(self._placeholder_imersivo)  # 6 (Imersivo preguicoso)
        self.stack.addWidget(self.container_entalho)  # 7 (Ultron)
        self.stack.addWidget(self.container_conversa)  # 8 (Conversa)
        self.stack.addWidget(self.container_celular)      # 9 (Celular, Telegram)
        self.stack.addWidget(self.container_protecao)     # 10 (Proteção)
        self.stack.addWidget(self.container_noticias)     # 11 (Notícias, era Em breve)
        self.stack.addWidget(self.container_configuracoes) # 12 (Configurações)
        self.stack.addWidget(self.container_diario) # 13 (placeholder; Diario em Configuracoes)
        self.stack.addWidget(self.container_rotinas) # 14 (placeholder; Rotinas em Configuracoes)
        self.stack.addWidget(self.container_casa) # 15 (Casa / HA)
        self.stack.addWidget(self.container_caderno) # 16 (Caderno)
        self.stack.addWidget(self.container_navegador) # 17 (placeholder; YouTube na Musica)
        self.stack.addWidget(self.container_olho) # 18 (Olho de Deus leve)
        self.stack.addWidget(self.container_otimizar_windows) # 19 (Otimizar Windows)
        self.stack.setCurrentIndex(0)

    def _criar_tela_simples(self, nome, classe):
        # Tela de um módulo opcional (v5.6): instancia se existir,
        # senão fica um aviso no lugar.
        if classe is not None:
            try:
                return classe(self, self.tamanho_atual)
            except TypeError:
                try:
                    return classe(self)
                except Exception:
                    pass
            except Exception:
                pass
        return self._placeholder_tela(f"{nome} em construção")

    def _placeholder_tela(self, texto):
        # Aviso simples no lugar de uma tela que ainda não existe.
        pagina = QWidget()
        lay = QVBoxLayout(pagina)
        lbl = QLabel(texto)
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("color: #71717a; font-size: 13px;")
        lay.addWidget(lbl)
        return pagina

    def _tela_com_sidebar(self, widget_tela):
        # Monta uma tela nova: menu lateral + conteudo a direita.
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        layout.addWidget(self._criar_barra_lateral())
        layout.addWidget(widget_tela, stretch=1)
        return container

    def _garantir_tela(self, indice):
        """Carrega a tela pesada na primeira abertura (v6.7.7)
        e devolve o widget real (ou o que ja existia)."""
        registro = getattr(self, "_telas_preguicosas", {}).get(
            indice)
        if registro is None:
            return None
        atributo, layout, placeholder, fabrica = registro
        atual = getattr(self, atributo, None)
        if atual is not None:
            return atual
        try:
            tela = fabrica()
        except Exception:
            tela = self._placeholder_tela(
                "Esta tela não carregou nesta instalação.")
        setattr(self, atributo, tela)
        if layout is not None:
            layout.replaceWidget(placeholder, tela)
            placeholder.hide()
            placeholder.deleteLater()
        else:
            # Imersivo: troca o placeholder no stack, mesmo indice.
            posicao = self.stack.indexOf(placeholder)
            self.stack.removeWidget(placeholder)
            self.stack.insertWidget(posicao, tela)
            placeholder.deleteLater()
        return tela

    def _garantir_mapa(self):
        if getattr(self, "cartao_mapa_tempo", None) is not None:
            return self.cartao_mapa_tempo
        if CartaoMapaTempo is None:
            return None
        try:
            cartao = CartaoMapaTempo()
        except Exception:
            return None
        self.cartao_mapa_tempo = cartao
        layout = getattr(self, "_layout_inicio_direita", None)
        placeholder = getattr(self, "_placeholder_mapa", None)
        if layout is not None and placeholder is not None:
            layout.replaceWidget(placeholder, cartao)
            placeholder.hide()
            placeholder.deleteLater()
        return cartao

    # ---------- vigia + mordomo ofendido ----------
    # v7.1.7, regra do Carlos: fechou de proposito ou
    # caiu, volta sozinho em segundos avisando na
    # Conversa e no Telegram (vigia_queda.py); so
    # "dorme"/"fecha de verdade" mantem fechado.
    # Fechou varias vezes seguidas, cara de bravo e
    # trava de brincadeira por 60 s (fechamentos.py),
    # sempre com saidas claras.
    def _cara_bravo(self, bravo=True):
        for avatar in getattr(self, "avatares", []):
            try:
                avatar.set_expressao(
                    "Bravo" if bravo else "Repouso")
                avatar.registrar_atividade()
            except Exception:
                pass

    def _avaliar_mordomo_ofendido(self):
        import fechamentos as _fech
        avaliacao = _fech.avaliar_abertura()
        self._fechamentos_seguidos = int(
            avaliacao.get("fechamentos") or 0)
        if not avaliacao.get("ofendido"):
            return False
        self._ofendido = True
        self._tentativas_fechar_travado = 0
        self._travado_ate = _time.time() + _fech.TRAVA_S
        self._cara_bravo(True)
        self._timer_destravar = QTimer(self)
        self._timer_destravar.setSingleShot(True)
        self._timer_destravar.timeout.connect(
            self._destravar_ofendido)
        self._timer_destravar.start(
            int(_fech.TRAVA_S * 1000))
        return True

    def _esta_travado(self):
        return bool(getattr(self, "_ofendido", False)) \
            and _time.time() < getattr(
                self, "_travado_ate", 0.0)

    def _restante_trava_s(self):
        restante = getattr(self, "_travado_ate", 0.0) \
            - _time.time()
        return max(0, int(restante + 0.999))

    def _destravar_ofendido(self):
        if not getattr(self, "_ofendido", False):
            return
        self._ofendido = False
        self._travado_ate = 0.0
        self._cara_bravo(False)
        try:
            import fechamentos as _fech
            _fech.perdoar()
        except Exception:
            pass
        try:
            self.adicionar_mensagem_ultron(
                "Pronto, Senhor, a birra passou e já "
                "perdoei a sequência. Pode fechar o "
                "painel quando quiser — fico em "
                "stand-by na pílula, vivo. Pra eu "
                "pausar de verdade, é só dizer 'dorme'.")
        except Exception:
            pass

    def _avisar_telegram_volta(self, texto,
                               tentativas=0):
        # Aviso de volta pro celular (v7.1.7): urgente
        # pra nao ficar na fila da madrugada; o
        # interruptor de avisos/pareamento continua
        # mandando (telegram_bot). Servico ainda
        # subindo: tenta de novo por ~10 s, uma vez so.
        servico = getattr(self, "servico_telegram", None)
        if servico is None:
            if tentativas < 10:
                QTimer.singleShot(
                    1000,
                    lambda: self._avisar_telegram_volta(
                        texto, tentativas + 1))
            return
        self._avisar_telegram(texto, urgente=True)

    def _anunciar_volta_e_ofendido(self):
        # Volta pelo vigia (v7.1.7): fechamento de
        # proposito OU queda — aviso na Conversa e no
        # Telegram. Env limpo depois de ler, pra um
        # reinicio futuro nao repetir o aviso.
        try:
            tentativa = int(os.environ.pop(
                "ULTRON_VIGIA_TENTATIVA", "") or 0)
        except Exception:
            tentativa = 0
        codigo = os.environ.pop("ULTRON_VIGIA_CODIGO", "")
        motivo = os.environ.pop(
            "ULTRON_VIGIA_MOTIVO", "")
        if tentativa > 0 and motivo == "fechamento":
            aviso = (
                "Fui encerrado e voltei, Senhor — meu "
                "vigia me reabriu sozinho (volta nº "
                "%d). Fechar o painel nem me mata: só "
                "me põe em stand-by na pílula. Só "
                "'dorme' ou 'fecha de verdade' me "
                "pausa de verdade."
                % tentativa)
            try:
                self.enviar_resposta_sistema(
                    aviso, falar=False)
            except Exception:
                pass
            try:
                self._avisar_telegram_volta(
                    "Fui encerrado e voltei, Senhor — me "
                    "reabri sozinho (volta nº %d). Pra "
                    "eu pausar de verdade, diz 'dorme'."
                    % tentativa)
            except Exception:
                pass
        elif tentativa > 0:
            detalhe = ""
            try:
                import vigia_queda as _vigia
                detalhe = " (%s)" % _vigia.descrever_codigo(
                    int(codigo))
            except Exception:
                pass
            aviso = (
                "Caí sozinho e voltei, Senhor — meu "
                "vigia percebeu a queda e me reabriu "
                "(tentativa %d de 8%s). Se eu cair "
                "várias vezes seguidas, espero cada "
                "vez mais entre tentativas e desisto "
                "depois de 8 pra não entrar em loop. "
                "Fechar o painel só me põe em stand-by; "
                "só 'dorme' ou 'fecha de verdade' me "
                "pausa de verdade."
                % (tentativa, detalhe))
            try:
                self.enviar_resposta_sistema(
                    aviso, falar=False)
            except Exception:
                pass
            try:
                self._avisar_telegram_volta(
                    "Caí sozinho e voltei, Senhor "
                    "(tentativa %d de 8%s)."
                    % (tentativa, detalhe))
            except Exception:
                pass
        # Diario honesto da volta (v7.3.2): so o que
        # realmente aconteceu (caiu/fechou e voltou).
        if tentativa > 0:
            try:
                import acordar_pc as _acordar_volta
                _acordar_volta.registrar_log_abertura(
                    "voltei e estou de pe (motivo: %s, "
                    "volta %d)" % (motivo or "queda",
                                   tentativa))
                _acordar_volta.registrar_diario(
                    "Voltei depois de cair" if motivo
                    != "fechamento" else
                    "Voltei depois de ser fechado",
                    "O vigia me reabriu sozinho "
                    "(volta %d) e a janela esta de pe."
                    % tentativa)
            except Exception:
                pass
        # Desistencia do vigia: aviso honesto na
        # primeira abertura manual depois dela.
        try:
            import vigia_queda as _vigia
            desistencia = \
                _vigia.ler_e_limpar_desistencia()
        except Exception:
            desistencia = None
        if desistencia:
            try:
                self.enviar_resposta_sistema(
                    "Senhor, preciso confessar: caí %d "
                    "vezes seguidas, meu vigia tentou me "
                    "reabrir e desistiu pra não entrar "
                    "em loop. Fiquei fechado até você me "
                    "abrir agora. Se repetir, me manda "
                    "um print da Conversa que eu vou "
                    "mais fundo."
                    % int(desistencia.get("tentativas")
                          or 0), falar=False)
            except Exception:
                pass
        if getattr(self, "_ofendido", False):
            try:
                self.enviar_resposta_sistema(
                    "O senhor me fechou %d vezes "
                    "seguidas, Senhor. Estou oficialmente "
                    "ofendido — cara de bravo e tudo. "
                    "Vou 'travar' o fechamento por 1 "
                    "minutinho pra gente fazer as pazes. "
                    "Nunca te prendo de verdade: espera "
                    "passar, diz 'por favor, fecha' aqui "
                    "na Conversa (painel recolhe, fico em "
                    "stand-by), ou diz 'dorme' / tenta "
                    "fechar de novo e confirma 'Fechar "
                    "de verdade' pra eu ficar fechado. "
                    "Mordomo ofendido, mas mordomo."
                    % int(getattr(
                        self, "_fechamentos_seguidos", 3)),
                    falar=False)
            except Exception:
                pass

    def _confirmar_fechar_de_verdade(self):
        """Saida clara da trava: dialogo em portugues.
        True = fechar de verdade agora."""
        caixa = QMessageBox(self)
        caixa.setWindowTitle("Mordomo ofendido")
        caixa.setText(
            "Ainda estou ofendido, Senhor — faltam "
            "%ds da minha birra. Quer fechar de "
            "verdade mesmo assim? Aí eu durmo e não "
            "volto sozinho, até você me abrir de "
            "novo. Eu obedeço, sem ressentimento."
            % self._restante_trava_s())
        btn_fechar = caixa.addButton(
            "Fechar de verdade", QMessageBox.AcceptRole)
        caixa.addButton(
            "Ficar aberto", QMessageBox.RejectRole)
        for btn in caixa.buttons():
            btn.setFixedHeight(28)
        caixa.exec_()
        return caixa.clickedButton() is btn_fechar

    def _ativar_ofendido(self, fechamentos):
        # Mordomo ofendido na hora (v7.1.7): 3o
        # fechamento do painel na janela de 15 min —
        # carinha brava na pilula e trava de 60 s pro
        # proximo fechamento, com saidas claras.
        self._ofendido = True
        self._fechamentos_seguidos = int(fechamentos)
        self._tentativas_fechar_travado = 0
        try:
            import fechamentos as _fech
            trava = int(_fech.TRAVA_S)
        except Exception:
            trava = 60
        self._travado_ate = _time.time() + trava
        self._cara_bravo(True)
        try:
            if getattr(self, "_timer_destravar",
                       None) is not None:
                self._timer_destravar.stop()
            self._timer_destravar = QTimer(self)
            self._timer_destravar.setSingleShot(True)
            self._timer_destravar.timeout.connect(
                self._destravar_ofendido)
            self._timer_destravar.start(int(trava * 1000))
        except Exception:
            pass

    def _avisar_uma_vez(self, chave, texto,
                        telegram=None):
        """Aviso de stand-by/sono/fechamento deduplicado
        (v7.3.2, reforcado v7.4.8): mesmo episodio em
        rajada entra 1 vez na Conversa (e 1 no
        Telegram, sem voz repetida). Dedup persistido
        relido a cada aviso, por chave E pelo texto;
        piscada (expandido <2 min) nao rearma o
        stand-by. True se avisou."""
        dedup = getattr(self, "_dedup_avisos", None)
        if chave == "standby":
            saiu = float(getattr(
                self, "_saiu_standby_em", 0) or 0)
            if saiu and _time.time() - saiu < 120:
                # Piscada: recolhe quieto. Nao registra
                # no dedup — transicao real sustentada
                # depois (>=2 min expandido) avisa.
                return False
        if dedup is not None:
            try:
                pode = dedup.deve_avisar_texto(
                    chave, telegram or texto)
            except Exception:
                pode = dedup.deve_avisar(chave)
            if not pode:
                return False
        try:
            self.enviar_resposta_sistema(texto, falar=False)
        except Exception:
            pass
        if telegram:
            try:
                self._avisar_telegram_volta(telegram)
            except Exception:
                pass
        return True

    # ---------- sono atomico (v7.6.8) ----------
    def _vigia_saude_olhos(self):
        try:
            import sys as _sys_olhos
            modulo = _sys_olhos.modules.get("modo_vivo")
            servico = getattr(modulo, "_servico", None) \
                if modulo is not None else None
            if servico is not None:
                servico.verificar_saude_olhos()
        except Exception:
            pass

    def dormir_agora(self, origem="chat"):
        """Sono unico e atomico (v7.6.8, relato
        'Dormi nao dormiu, olhos desligou'): olhos
        fecham PORQUE dormiu — presenca/vigia/Modo
        Vivo param, papel esconde junto, pilula
        mostra dormindo, voz silencia apos a
        confirmacao curta unica. Processo segue vivo
        pra 'acorda' religar tudo. Diario com hora."""
        if getattr(self, "_dormindo", False):
            self.enviar_resposta_sistema(
                "Já estou dormindo, Senhor. Diz "
                "'acorda' que eu volto.", falar=False)
            return True
        try:
            self._preview_antes_sono = bool(
                self._retrato_estado_atual().get(
                    "preview"))
        except Exception:
            self._preview_antes_sono = False
        # Confirmacao curta unica, falada, antes do
        # silencio. Cala o resto ANTES (v7.7.8):
        # parar depois matava a propria frase.
        self._parar_voz()
        try:
            self._falar_texto("Dormindo, Senhor.")
        except Exception:
            pass
        self._dormindo = True
        try:
            # v7.16.1: dorme pausa o turbo junto;
            # acorda volta ao modo anterior.
            import modo_recursos as _mr_sono
            _estado_mr = _mr_sono.carregar_estado()
            _estado_mr["modo_antes_sono"] = \
                _estado_mr.get("modo") or "leve"
            _mr_sono.salvar_estado(_estado_mr)
        except Exception:
            pass
        try:
            import modo_vivo as _mv_sono
            _mv_sono.obter_modo_vivo(
                janela=self).definir_dormindo(True)
        except Exception:
            pass
        try:
            import video_telegram as _vt_sono
            _vt_sono.parar_transmissor(motivo="dorme")
        except Exception:
            pass
        try:
            # v7.13.7: "dorme" pausa tambem a
            # transmissao dos olhos pra casa.
            import olhos_casa as _oc_sono
            _oc_sono.definir_pausado_sono(True)
        except Exception:
            pass
        self._atualizar_pausa_papel()
        try:
            import casa_ha as _casa_sono
            _casa_sono.cache().definir_pausado_sono(
                True)
        except Exception:
            pass
        self._registrar_diario_tema(
            "sono",
            "Dormi às %s (origem: %s)"
            % (datetime.now().strftime("%H:%M"), origem),
            motivo="ordem do Senhor; olhos fechados "
                   "porque dormiu, tudo junto")
        self.enviar_resposta_sistema(
            "Dormindo, Senhor.", falar=False)
        try:
            self.recolher()
        except Exception:
            pass
        self._atualizar_pilula()
        self._agendar_pintura_pilula()
        return True

    def acordar_agora(self, origem="chat",
                      anunciar=True):
        """Acorda tudo junto: olhos religam na hora
        (preview volta se estava ativo), presenca/
        vigia/papel voltam, confirmacao curta."""
        estava = bool(getattr(self, "_dormindo", False))
        self._dormindo = False
        try:
            import modo_vivo as _mv_acorda
            servico = _mv_acorda.obter_modo_vivo(
                janela=self)
            servico.definir_dormindo(False)
            servico.garantir_olhos()
        except Exception:
            pass
        self._atualizar_pausa_papel()
        try:
            import casa_ha as _casa_acorda
            _casa_acorda.cache().definir_pausado_sono(
                False)
        except Exception:
            pass
        try:
            import olhos_casa as _oc_acorda
            _oc_acorda.definir_pausado_sono(False)
            # Transmissao que estava ativa volta
            # sozinha ao acordar/reiniciar.
            if _oc_acorda.carregar_config().get(
                    "ativo"):
                _oc_acorda.iniciar()
        except Exception:
            pass
        if getattr(self, "_preview_antes_sono", False):
            self._preview_antes_sono = False
            try:
                self._ligar_preview_restaurado(
                    {"subaba": None})
            except Exception:
                pass
        if estava:
            self._registrar_diario_tema(
                "sono",
                "Acordei às %s (origem: %s)"
                % (datetime.now().strftime("%H:%M"),
                   origem),
                motivo="ordem do Senhor; olhos "
                       "religados na hora")
        if anunciar:
            self.enviar_resposta_sistema(
                "Acordado, Senhor.")
        self._atualizar_pilula()
        self._agendar_pintura_pilula()
        return True

    def fechar_pedido(self, origem="janela",
                      educado=False, confirmado=False,
                      dormir=False, anunciar=True):
        """Fechar pedido pelo Carlos (v7.1.7).

        Fechar comum (janela, "fecha", "por favor,
        fecha") NUNCA mata o processo: o painel some
        e ele fica em segundo plano/stand-by na
        pilula, vivo — Telegram, Modo Vivo e servicos
        ja ligados continuam intactos (nada e
        desligado aqui; Modo Vigia da camera continua
        so manual). Clicar na pilula traz de volta.
        So dormir=True — comando "dorme"/"fecha de
        verdade" ou confirmar "Fechar de verdade" no
        dialogo — pausa de verdade (marcador +
        codigo 73, vigia respeita). Na trava do
        ofendido, sem pedido educado nem dormir,
        segura o painel com aviso — sempre com saidas
        claras. Devolve True se recolheu/dormiu."""
        if confirmado:
            dormir = True
        if self._esta_travado() \
                and not educado and not dormir:
            self._tentativas_fechar_travado = int(
                getattr(self,
                        "_tentativas_fechar_travado", 0)) + 1
            self._cara_bravo(True)
            if self._tentativas_fechar_travado >= 2:
                try:
                    confirmado = \
                        self._confirmar_fechar_de_verdade()
                except Exception:
                    confirmado = False
                if not confirmado:
                    try:
                        self.enviar_resposta_sistema(
                            "Ficamos abertos então, "
                            "Carlos. A birra acaba em "
                            "%ds — ou diz 'por favor, "
                            "fecha' que o painel recolhe "
                            "e fico em stand-by, ou "
                            "'dorme' pra eu pausar de "
                            "verdade."
                            % self._restante_trava_s(),
                            falar=False)
                    except Exception:
                        pass
                    return False
                # Confirmou no dialogo: saida clara,
                # sequencia perdoada, dorme abaixo.
                dormir = True
            else:
                try:
                    self.enviar_resposta_sistema(
                        "Não, senhor. Ainda estou "
                        "ofendido — faltam %ds da minha "
                        "birra. Saídas claras: espera "
                        "passar, diz 'por favor, fecha' "
                        "aqui na Conversa (painel "
                        "recolhe, fico em stand-by), "
                        "diz 'dorme' pra eu pausar de "
                        "verdade, ou tenta fechar de "
                        "novo que eu pergunto se é de "
                        "verdade."
                        % self._restante_trava_s(),
                        falar=False)
                except Exception:
                    pass
                return False
        if dormir:
            # Pausa de verdade: perdoa a sequencia,
            # marcador + codigo 73 (dupla protecao),
            # limpa servicos e sai — o vigia respeita
            # ate o Carlos abrir de novo.
            try:
                import fechamentos as _fech
                _fech.perdoar()
            except Exception:
                pass
            try:
                import vigia_queda as _vigia_dorme
                _vigia_dorme.gravar_marcador_saida(
                    "dormindo")
            except Exception:
                pass
            self._fechamento_pedido = True
            self._dormindo = True
            try:
                import video_telegram as _vt_dorme
                _vt_dorme.parar_transmissor(
                    motivo="dorme")
            except Exception:
                pass
            # v7.4.6: "dorme" persiste — olhos/previa
            # nao religam sozinhos no proximo reinicio;
            # so ele acordando ("abre o olho"/"volta a
            # mexer"). Retrato guarda o estado.
            try:
                import modo_vivo as _mv_dorme
                _mv_dorme.obter_modo_vivo(
                    janela=self).definir_dormindo(True)
            except Exception:
                pass
            try:
                import estado_reinicio as _er_dorme
                _er_dorme.salvar_retrato(
                    self._retrato_estado_atual())
            except Exception:
                pass
            self._em_standby = False
            self._ofendido = False
            self._travado_ate = 0.0
            self._limpar_para_fechar()
            try:
                self.hide()
            except Exception:
                pass
            app = QApplication.instance()
            if app is not None:
                app.exit(73)
            return True
        # Stand-by: painel some, processo vivo.
        if getattr(self, "_em_standby", False) \
                and not getattr(self, "expandido", False):
            # Ja estava em stand-by: nao conta de novo
            # nem repete aviso no Telegram.
            if anunciar:
                self._avisar_uma_vez(
                    "standby",
                    "Já tô em stand-by, Senhor.")
            self._agendar_pintura_pilula()
            return True
        fechamentos = 0
        try:
            import fechamentos as _fech
            if educado:
                # Saida clara: perdoa e desarma o
                # mordomo.
                _fech.perdoar()
                self._ofendido = False
                self._travado_ate = 0.0
                self._cara_bravo(False)
            else:
                fechamentos = int(
                    _fech.registrar_fechamento())
        except Exception:
            pass
        self._em_standby = True
        self._standby_desde = _time.time()
        if anunciar:
            avisou = self._avisar_uma_vez(
                "standby",
                "Painel em stand-by, sigo acordado, "
                "Senhor.",
                telegram=(
                    "Painel em stand-by, sigo "
                    "acordado, Senhor."))
            if avisou:
                # Diario 1x por episodio, sem duplicar.
                try:
                    import acordar_pc as _acordar_sb
                    _acordar_sb.registrar_diario(
                        "Entrei em stand-by",
                        "Painel fechado a pedido; sigo "
                        "vivo na pilula.")
                except Exception:
                    pass
        # Mordomo ofendido continua: 3 fechamentos em
        # 15 min = carinha brava na pilula + trava.
        try:
            import fechamentos as _fech_limite
            limite = int(_fech_limite.LIMITE_FECHAMENTOS)
        except Exception:
            limite = 3
        if fechamentos >= limite:
            self._ativar_ofendido(fechamentos)
            try:
                self.adicionar_mensagem_ultron(
                    "O senhor fechou meu painel %d "
                    "vezes seguidas, Senhor. Estou "
                    "ofendido — cara de bravo na "
                    "pílula e trava de 1 minutinho no "
                    "próximo fechamento. Saídas claras: "
                    "espera passar, 'por favor, fecha', "
                    "ou 'dorme' pra pausar de verdade. "
                    "Mordomo ofendido, mas mordomo."
                    % int(fechamentos))
            except Exception:
                pass
        # Recolhe pra pilula SEM desligar nada:
        # Telegram/Modo Vivo/webcam ja ligada seguem.
        try:
            self.recolher()
        except Exception:
            pass
        try:
            self.show()
            self.raise_()
        except Exception:
            pass
        # v7.6.6: volta do stand-by com a pilula certa
        # (o assentamento do recolher tambem forca).
        self._agendar_pintura_pilula()
        return True

    def closeEvent(self, event):
        # Fechar a janela NUNCA fecha o Ultron
        # (v7.1.7): painel recolhe pra pilula e ele
        # fica em stand-by, vivo. So reiniciar (a nova
        # instancia ja subiu) e "dorme" encerram o
        # processo. Na trava do ofendido, segura com
        # aviso/dialogo de saida.
        if getattr(self, "_reiniciando", False) or \
                getattr(self, "_desligando", False):
            event.accept()
            return
        event.ignore()
        self.fechar_pedido(origem="janela")

    def _botoes_reiniciar(self):
        botoes = []
        btn = getattr(self, "btn_reiniciar_ent", None)
        if btn is not None:
            botoes.append(btn)
        try:
            cfg = getattr(self, "tela_configuracoes", None)
            aba = getattr(cfg, "abas", {}).get("painel") \
                if cfg is not None else None
            btn2 = getattr(aba, "btn_reiniciar", None)
            if btn2 is not None:
                botoes.append(btn2)
        except Exception:
            pass
        return botoes

    def _botoes_desligar(self):
        botoes = []
        btn = getattr(self, "btn_desligar_ent", None)
        if btn is not None:
            botoes.append(btn)
        try:
            cfg = getattr(self, "tela_configuracoes", None)
            aba = getattr(cfg, "abas", {}).get("painel") \
                if cfg is not None else None
            btn2 = getattr(aba, "btn_desligar", None)
            if btn2 is not None:
                botoes.append(btn2)
        except Exception:
            pass
        return botoes

    def _marcar_botoes_reiniciando(self, reiniciando):
        for btn in self._botoes_desligar():
            try:
                btn.setEnabled(not reiniciando)
                btn.setText("Desligar")
            except Exception:
                pass
        for btn in self._botoes_reiniciar():
            try:
                btn.setEnabled(not reiniciando)
                btn.setText("Reiniciando..."
                            if reiniciando
                            else "Reiniciar Ultron")
            except Exception:
                pass

    def reiniciar_ultron(self, origem="botao"):
        # Reinicio robusto E visivel (v7.2.3). Antes ele
        # ja reiniciava de verdade, mas travava a tela
        # esperando a instancia nova subir e nao avisava
        # nada — o Carlos clicava e "nao parecia ter
        # reiniciado". Agora: avisa antes na Conversa,
        # botao vira "Reiniciando...", o lancamento roda
        # em thread (tela livre) e so fecha este processo
        # depois que o novo prova que subiu (handshake do
        # reiniciar.py). A instancia nova avisa ao voltar
        # (_anunciar_reinicio). Se falhar, confessa o
        # motivo em portugues simples e continua aberto.
        # Devolve True = reinicio comecou (o fim chega
        # pelo sinal reinicio_evento); False = nem comecou
        # (ja reiniciando / sem o modulo), sempre avisando.
        if getattr(self, "_reiniciando", False):
            # Watchdog: reinicio travado ha mais de
            # 90 s nao bloqueia pra sempre.
            desde = float(getattr(
                self, "_reiniciando_desde", 0) or 0)
            if _time.time() - desde < 90:
                try:
                    self.adicionar_mensagem_ultron(
                        "Já estou reiniciando, Senhor.")
                except Exception:
                    pass
                return False
            self._reiniciando = False
        if modulo_reiniciar is None:
            try:
                self.enviar_resposta_sistema(
                    "Não consegui reiniciar, Senhor. "
                    "Continuo aberto.")
            except Exception:
                pass
            return False
        self._reiniciando = True
        self._reiniciando_desde = _time.time()
        self._reinicio_origem = origem
        self._marcar_botoes_reiniciando(True)
        # Aviso ANTES, sem roubar a tela de onde ele
        # clicou; o balao fica na Conversa pra ele ver.
        try:
            self.adicionar_mensagem_ultron(
                modulo_reiniciar.texto_antes_reiniciar())
        except Exception:
            pass
        try:
            self._pilula_vivo_texto = "● Reiniciando..."
            self._pilula_vivo_ate = _time.time() + 60
            self._atualizar_pilula()
        except Exception:
            pass
        # Retrato do que esta ligado (v6.7.8): a filha
        # religa webcam/gravacao/Modo Vivo; vigia nao.
        # v7.10.8: atualizar ja parou a gravacao no
        # preparo — o retrato guardado ANTES dele
        # manda, pra filha religar o que estava
        # ligado (continuidade, sem cortar de vez).
        try:
            import estado_reinicio
            retrato_guardado = getattr(
                self, "_retrato_antes_atualizacao", None)
            self._retrato_antes_atualizacao = None
            estado_reinicio.salvar_retrato(
                retrato_guardado
                if retrato_guardado is not None
                else self._retrato_estado_atual())
        except Exception:
            pass
        # Recado pra instancia nova avisar que reiniciou
        # e voltar como estava (expandida/na tela).
        try:
            modulo_reiniciar.gravar_aviso_reinicio(
                origem=origem,
                expandido=bool(getattr(self, "expandido",
                                       False)),
                tela=(self.stack.currentIndex()
                      if getattr(self, "stack", None)
                      else None))
        except Exception:
            pass

        turno_reinicio = getattr(
            self, "_turno_atual", None)

        def _lancar():
            # v7.11.6 estrutural: supervisor EXTERNO
            # destacado sobrevive a este processo,
            # espera ele sair (encerra SO o Ultron
            # antigo verificado se travar), libera
            # locks, sobe o novo conferindo a versao
            # e faz rollback se nao subir. Pai velho
            # em memoria nao segura mais a troca.
            try:
                preparo = self._preparar_saida_sync(
                    "reiniciar")
                if preparo.get("tinha"):
                    self.worker.saida_preparo_evento.emit({
                        "tipo": "preparo",
                        "acao": "reiniciar",
                        "preparo": preparo,
                        "turno": turno_reinicio})
            except Exception:
                pass
            try:
                versao_esperada = None
                try:
                    versao_esperada = modulo_reiniciar. \
                        versao_instalada() or None
                except Exception:
                    pass
                supervisor = modulo_reiniciar. \
                    lancar_supervisor(
                        pid_antigo=os.getpid(),
                        versao_esperada=versao_esperada,
                        modo="troca")
                resultado = {
                    "ok": True, "origem": origem,
                    "filho_pid": getattr(
                        supervisor, "pid", None),
                    "supervisor": True,
                    "versao_esperada": versao_esperada}
            except Exception as exc:
                resultado = {"ok": False,
                             "origem": origem,
                             "erro": str(exc)}
            try:
                self.worker.reinicio_evento.emit(resultado)
            except Exception:
                pass

        threading.Thread(target=_lancar, daemon=True,
                         name="ultron-reiniciar").start()
        return True

    def _ao_reinicio_evento(self, resultado):
        """Thread do lancamento terminou (tela livre o
        tempo todo). Sucesso: marcador pro vigia nao
        reabrir por cima, limpa servicos e sai com 74.
        Falha: confessa, reabilita o botao e fica."""
        resultado = resultado or {}
        if not resultado.get("ok"):
            self._reiniciando = False
            self._marcar_botoes_reiniciando(False)
            try:
                modulo_reiniciar.apagar_aviso_reinicio()
            except Exception:
                pass
            try:
                self._pilula_vivo_texto = ""
                self._atualizar_pilula()
            except Exception:
                pass
            try:
                self._ultimo_erro_reinicio = str(
                    resultado.get("erro") or "")
            except Exception:
                pass
            try:
                import log_reinicio as _log_rei
                _log_rei.relatar_erro_async({
                    "area": "reinicio",
                    "tentou": "reiniciar pos-update/"
                              "pedido e trocar de "
                              "processo conferindo a "
                              "versao da filha",
                    "aconteceu": str(
                        resultado.get("erro")
                        or "reinicio falhou")[:300],
                    "causa_possivel":
                        "filha nao subiu/versao "
                        "errada; pai continua na "
                        "versao anterior"})
            except Exception:
                pass
            tentativas = int(getattr(
                self, "_reinicio_tentativas", 0) or 0)
            if tentativas < 1:
                self._reinicio_tentativas = \
                    tentativas + 1
                self.enviar_resposta_sistema(
                    "O reinício não foi, Senhor — "
                    "registrei o erro sanitizado "
                    "no correio e vou tentar de "
                    "novo pelo caminho seguro.")
                QTimer.singleShot(
                    1500,
                    lambda: self.reiniciar_ultron(
                        origem=resultado.get(
                            "origem") or "botao"))
                return False
            self._reinicio_tentativas = 0
            self.enviar_resposta_sistema(
                "Não consegui reiniciar, Senhor. "
                "Continuo aberto na versão "
                "anterior e registrei o erro "
                "sanitizado no correio pra Muse.")
            return False
        self._reinicio_tentativas = 0
        # Filho vivo de verdade antes de sair.
        try:
            pid_filho = resultado.get("filho_pid")
            if pid_filho and not modulo_reiniciar. \
                    processo_vivo(pid_filho):
                raise RuntimeError("filha morreu")
        except Exception:
            self._reiniciando = False
            self._marcar_botoes_reiniciando(False)
            self.enviar_resposta_sistema(
                "A instância nova não ficou de pé, "
                "Senhor — continuo aberto aqui e "
                "registrei o erro no correio.")
            try:
                import log_reinicio as _log_rei2
                _log_rei2.relatar_erro_async({
                    "area": "reinicio",
                    "tentou": "trocar de processo "
                              "pos-update",
                    "aconteceu": "filha sinalizou "
                                 "pronta mas nao "
                                 "ficou viva",
                    "causa_possivel": "queda na "
                                      "subida"})
            except Exception:
                pass
            return False
        # Filho vivo: marcador de saida (v7.1.7) pro
        # vigia DESTA instancia nao reabrir por cima da
        # nova (que ja tem o proprio vigia). Fechar pra
        # reiniciar nao e stand-by nem queda.
        try:
            import vigia_queda as _vigia_reinicio
            _vigia_reinicio.gravar_marcador_saida(
                "reiniciando")
        except Exception:
            pass
        # Limpa threads/servicos/camera e fecha. A saida
        # forcada garante a morte deste processo mesmo
        # se alguma thread travar — sem duplicar
        # instancia, sem pai escondido segurando
        # camera/rede.
        try:
            self._limpar_para_fechar()
        except Exception:
            pass
        try:
            modulo_reiniciar.armar_saida_forcada(
                1.5, codigo=74)
        except Exception:
            pass
        try:
            self.hide()
        except Exception:
            pass
        app = QApplication.instance()
        if app is not None:
            app.exit(74)
        return True

    def _anunciar_reinicio(self):
        """Instancia nova (v7.2.3): se veio de um
        reinicio pedido, volta como estava e avisa na
        Conversa + Telegram que reiniciou de verdade,
        com a versao. Marcador consumido uma vez so:
        queda/reabertura depois nao repete. Reinicio de
        atualizacao quem anuncia e o marcador da
        atualizacao (sem aviso duplicado), mas a tela/
        expandido voltam do mesmo jeito."""
        if modulo_reiniciar is None:
            return False
        try:
            aviso = modulo_reiniciar.consumir_aviso_reinicio()
        except Exception:
            aviso = None
        # Ambiente do reinicio nao vaza pra proxima
        # abertura desta instancia.
        for variavel in ("ULTRON_REINICIO_PAI_PID",
                         "ULTRON_REINICIO_TOKEN",
                         "ULTRON_REINICIO_PRONTO",
                         "ULTRON_REINICIO_ORIGEM"):
            os.environ.pop(variavel, None)
        if not aviso:
            return False
        origem = str(aviso.get("origem") or "")
        # Volta como estava: painel expandido na mesma
        # tela (a pilula igualzinha era o que fazia
        # parecer que nada tinha acontecido).
        if aviso.get("expandido"):
            try:
                self.expandir()
                tela = aviso.get("tela")
                if isinstance(tela, int) and tela > 0:
                    self.trocar_tela(tela)
            except Exception:
                pass
        if origem.startswith("atualizacao") or \
                origem == "autoatualizacao_pedido":
            return True
        try:
            self._enviar_log_reinicio(
                "reinício",
                versao_nova=modulo_reiniciar
                .versao_instalada() or "",
                origem=origem)
        except Exception:
            pass
        texto = modulo_reiniciar.texto_reiniciou()
        try:
            self.adicionar_mensagem_ultron(texto)
        except Exception:
            pass
        try:
            versao = modulo_reiniciar.versao_instalada()
            self._avisar_telegram_volta(
                "Voltei, Senhor%s."
                % ((" na " + versao) if versao else ""))
        except Exception:
            pass
        return True

    def _limpar_para_fechar(self):
        # Para o que segura camera/rede/thread antes de sair.
        # So mexe em servico que ja existe (nao cria singleton
        # novo pra desligar). Vigia e MANUAL (v6.7.8): a filha
        # NAO religa; so avisa que estava ligado.
        # gravacao em andamento fecha o arquivo em vez de ser
        # cortada no meio como no execl.
        for nome_timer in ("timer_pilula", "timer_recolher",
                           "timer_aurora", "_timer_servicos"):
            try:
                timer = getattr(self, nome_timer, None)
                if timer is not None:
                    timer.stop()
            except Exception:
                pass
        try:
            tela = getattr(self, "tela_protecao", None)
            desligar = getattr(tela, "desligar_camera", None)
            if callable(desligar):
                desligar(origem="reinicio")
        except Exception:
            pass
        modulo = sys.modules.get("vigia")
        servico = getattr(modulo, "_vigia", None) \
            if modulo is not None else None
        if servico is not None:
            try:
                # _parar_thread (e nao desligar_fonte): nao mexe
                # na config, o filho retoma o vigia sozinho.
                servico._parar_thread()
            except Exception:
                pass
        modulo = sys.modules.get("webcam_gravacao")
        if modulo is not None:
            agendador = getattr(modulo, "_agendador", None)
            if agendador is not None:
                try:
                    agendador.parar_thread()
                except Exception:
                    pass
            gravador = getattr(modulo, "_gravador", None)
            if gravador is not None:
                try:
                    if gravador.ocupado:
                        gravador.parar(origem="reinicio")
                        gravador.aguardar_parado(timeout=3)
                except Exception:
                    pass
        modulo = sys.modules.get("modo_vivo")
        servico = getattr(modulo, "_servico", None) \
            if modulo is not None else None
        if servico is not None:
            try:
                servico.parar_thread()
            except Exception:
                pass
        # Telegram (v6.9.5): para o polling sem mudar o
        # interruptor salvo (a filha religa se estava
        # ligado). So o servico que ja existe.
        controlador = getattr(self, "_papel_vivo", None)
        if controlador is not None:
            try:
                controlador.fechar()
            except Exception:
                pass
        servico_tg = getattr(self, "servico_telegram", None)
        if servico_tg is not None:
            try:
                servico_tg.parar()
            except Exception:
                pass

    # ---- acordar com o PC (v7.3.2) ----
    def _atualizar_btn_acordar(self):
        btn = getattr(self, "btn_acordar_pc", None)
        if btn is None:
            return
        try:
            import acordar_pc as _acordar
            estado = _acordar.estado_autostart()
            if estado["correto"]:
                btn.setText(
                    "Acordar com o PC: ligado (toque pra "
                    "desligar)")
            elif not _acordar.preferencia_ligada():
                btn.setText(
                    "Acordar com o PC: desligado (toque "
                    "pra ligar)")
            else:
                btn.setText(
                    "Acordar com o PC: com problema "
                    "(toque pra arrumar)")
        except Exception:
            btn.setText("Acordar com o PC: nao consegui ler")

    def _alternar_acordar_pc(self):
        try:
            import acordar_pc as _acordar
            estado = _acordar.estado_autostart()
            ligar = not estado["correto"]
            texto = _acordar.executar_comando_acordar(
                "ligar" if ligar else "desligar")
        except Exception:
            texto = ("Tentei mexer no acordar com o PC e "
                     "tropecei aqui dentro, Senhor — nao "
                     "juro que mudou. Tenta de novo.")
        self._atualizar_btn_acordar()
        try:
            self.enviar_resposta_sistema(texto, falar=False)
        except Exception:
            pass

    def _garantir_acordar_pc(self):
        def _trabalho():
            try:
                import acordar_pc as _acordar
                resultado = _acordar.garantir_autostart()
            except Exception:
                return
            feito = resultado.get("feito")
            if feito in ("criou", "reparou"):
                _acordar.registrar_log_abertura(
                    "autostart %s e conferido relendo %s"
                    % (feito,
                       resultado["estado"]["caminho"]))
                _acordar.registrar_diario(
                    "Arrumei meu acordar com o PC",
                    "A entrada de autostart foi %s e "
                    "conferida relendo o arquivo."
                    % ("criada" if feito == "criou"
                       else "reparada"))
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "acordar_pc_reparado",
                        "texto": (
                            "Senhor, conferi meu acordar "
                            "com o PC e %s minha entrada "
                            "de autostart — reli do disco "
                            "pra confirmar. No proximo "
                            "boot eu apareco sozinho na "
                            "pilula."
                            % ("criei" if feito == "criou"
                               else "reparei"))})
                except Exception:
                    pass
            elif feito == "erro":
                _acordar.registrar_log_abertura(
                    "ERRO: nao consegui garantir o "
                    "autostart (%s)"
                    % "; ".join(resultado["estado"]
                                ["problemas"]))
        threading.Thread(target=_trabalho,
                         name="ultron-acordar-pc",
                         daemon=True).start()
        QTimer.singleShot(3500, self._atualizar_btn_acordar)

    def _confirmar_reiniciar(self):
        # Confirma antes de reiniciar, pra nao ser um clique
        # acidental. Usado pelo botão "Reiniciar Ultron" da tela
        # Entalho e da aba Painel das Configurações (v5.8).
        resposta = QMessageBox.question(
            self, "Reiniciar Ultron",
            "Fechar e abrir o Ultron de novo?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if resposta == QMessageBox.Yes:
            self.reiniciar_ultron()

    # ----- desligar de verdade (v7.10.8) -----
    def _confirmar_desligar(self):
        # Dois cliques/confirmação: 1o clique no
        # 'Desligar', 2o o Sim aqui (padrao Nao).
        resposta = QMessageBox.question(
            self, "Desligar o Ultron",
            "Desligar só o Ultron, Senhor? Não é o "
            "PC. Paro e salvo a gravação se tiver, "
            "fecho olhos, câmera, Telegram, pílula "
            "e papel vivo — e só volto quando o "
            "senhor abrir de novo ou no próximo "
            "login.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No)
        if resposta == QMessageBox.Yes:
            self.desligar_ultron(origem="botao")

    def _preparar_saida_sync(self, acao):
        """Para/salva gravacao/vigia/video com prazo
        curto (reiniciar.py). So servico que ja
        existe (nao cria singleton pra desligar).
        Roda em thread de quem chama."""
        gravador = vigia = transmissor = None
        modulo = sys.modules.get("webcam_gravacao")
        if modulo is not None:
            gravador = getattr(modulo, "_gravador", None)
        modulo = sys.modules.get("vigia")
        if modulo is not None:
            vigia = getattr(modulo, "_vigia", None)
        try:
            import video_telegram as _vt_prep
            transmissor = _vt_prep.transmissor_atual()
        except Exception:
            pass
        if modulo_reiniciar is None:
            return {"tinha": [], "parou": [],
                    "falhou": [], "acao": str(acao)}
        return modulo_reiniciar.preparar_para_sair(
            gravador=gravador, vigia=vigia,
            transmissor=transmissor, acao=acao)

    def _relatar_falha_preparo(self, preparo, acao):
        # Erro sanitizado no correio: so rotulos e
        # prazo — sem segredo, conversa, foto ou
        # caminho (log_reinicio sanitiza de novo).
        try:
            import log_reinicio as _log_prep
            _log_prep.relatar_erro_async({
                "area": "saida_%s" % acao,
                "tentou": "parar/salvar %s com prazo "
                          "curto pra %s a pedido do "
                          "Senhor"
                          % (", ".join(
                              preparo.get("falhou")
                              or []), acao),
                "aconteceu": "nao parou no prazo; "
                             "segui pelo caminho "
                             "seguro mesmo assim",
                "causa_possivel": "gravacao/vigia/"
                                  "video travado ao "
                                  "fechar o arquivo/"
                                  "thread"})
        except Exception:
            pass

    def _ao_saida_preparo_evento(self, evento):
        # Thread da tela: confessa o preparo curto
        # (Senhor) e, no desligar, fecha de verdade
        # depois de uma folga pro aviso chegar.
        evento = evento or {}
        preparo = evento.get("preparo") or {}
        acao = str(evento.get("acao") or "reiniciar")
        turno = evento.get("turno")
        anterior = getattr(self, "_turno_atual", None)
        if turno is not None:
            self._turno_atual = turno
        try:
            texto = ""
            if modulo_reiniciar is not None:
                texto = modulo_reiniciar.\
                    texto_preparo_saida(preparo, acao)
            if texto:
                self.enviar_resposta_sistema(
                    texto, falar=False)
            if preparo.get("falhou"):
                self._relatar_falha_preparo(
                    preparo, acao)
            if preparo.get("tinha"):
                self._registrar_diario_tema(
                    "saida_preparo",
                    "Preparo pra %s: parou %s; "
                    "falhou %s"
                    % (acao,
                       ", ".join(preparo.get("parou")
                                 or []) or "nada",
                       ", ".join(preparo.get("falhou")
                                 or []) or "nada"),
                    motivo="pedido do Senhor; prazo "
                           "curto, sem travar nem "
                           "recusar")
        except Exception:
            pass
        finally:
            self._turno_atual = anterior
        if evento.get("tipo") == "desligar":
            QTimer.singleShot(
                1200, lambda t=turno:
                self._desligar_agora(t))

    def desligar_ultron(self, origem="botao"):
        """Desliga SO o Ultron (v7.10.8, pedido do
        Senhor): para/salva gravacao com prazo,
        fecha olhos/camera/Telegram/pilula/papel
        vivo, marcador 'desligado' + codigo 75 pro
        vigia NAO reviver na hora. Volta abrindo
        manualmente ou no proximo login/autostart
        (marcador limpo na abertura). Diario
        honesto. Devolve True se comecou."""
        if getattr(self, "_desligando", False):
            self.enviar_resposta_sistema(
                "Já estou desligando, Senhor.",
                falar=False)
            return False
        if getattr(self, "_reiniciando", False):
            self.enviar_resposta_sistema(
                "Tô reiniciando agora, Senhor — "
                "espera eu voltar pra desligar.",
                falar=False)
            return False
        self._desligando = True
        for btn in self._botoes_desligar() + \
                self._botoes_reiniciar():
            try:
                btn.setEnabled(False)
            except Exception:
                pass
        for btn in self._botoes_desligar():
            try:
                btn.setText("Desligando...")
            except Exception:
                pass
        turno = getattr(self, "_turno_atual", None)
        self.enviar_resposta_sistema(
            "Desligando, Senhor — só eu, não o PC. "
            "Parando e salvando o que tiver aberto; "
            "volto quando o senhor abrir de novo ou "
            "no próximo login.")
        self._registrar_diario_tema(
            "desligar",
            "Desliguei a pedido do Senhor "
            "(origem: %s); vigia nao revive, volto "
            "abrindo de novo ou no proximo login"
            % origem,
            motivo="ordem explicita do Senhor; "
                   "olhos fechados porque desligou")
        try:
            self._parar_voz()
        except Exception:
            pass

        def _preparar():
            try:
                preparo = self._preparar_saida_sync(
                    "desligar")
            except Exception:
                preparo = {"tinha": [], "parou": [],
                           "falhou": [],
                           "acao": "desligar"}
            try:
                self.worker.saida_preparo_evento.emit({
                    "tipo": "desligar",
                    "acao": "desligar",
                    "preparo": preparo,
                    "turno": turno})
            except Exception:
                pass

        threading.Thread(target=_preparar, daemon=True,
                         name="ultron-desligar").start()
        return True

    def _autodestruir(self):
        # v7.15.11: ordem explicita + sim. Despedida,
        # marcador pro vigia nao reviver, deletor
        # destacado fora da pasta apaga instalacao/
        # autostart/icone/comando apos a saida.
        try:
            import desinstalar as _desinst_fim
            _despedida = _desinst_fim.DESPEDIDA
        except Exception:
            _despedida = "Entendido, Senhor."
        self.enviar_resposta_sistema(_despedida)
        try:
            self._preparar_saida_sync("desinstalar")
        except Exception:
            pass
        try:
            import vigia_queda as _vigia_fim
            _vigia_fim.gravar_marcador_saida(
                "desligado")
        except Exception:
            pass
        try:
            import desinstalar as _desinst_del
            _ok_del, _motivo_del = _desinst_del.\
                agendar_autodestruicao()
        except Exception:
            _ok_del, _motivo_del = False, "erro"
        if not _ok_del:
            self.enviar_resposta_sistema(
                "Não consegui me auto destruir, "
                "Senhor (%s) — não apaguei nada e "
                "sigo aqui." % _motivo_del,
                falar=False)
            return False
        self._fechamento_pedido = True
        try:
            self._limpar_para_fechar()
        except Exception:
            pass
        try:
            if modulo_reiniciar is not None:
                modulo_reiniciar.armar_saida_forcada(
                    1.5, codigo=75)
        except Exception:
            pass
        try:
            self.hide()
        except Exception:
            pass
        app = QApplication.instance()
        if app is not None:
            app.exit(75)
        return True

    def _desligar_agora(self, turno=None):
        # Fim do desligar: retrato SEM gravacao (nao
        # religa sozinha na proxima abertura),
        # marcador persistente fora do zip, limpa
        # servicos/camera/Telegram/papel e sai com
        # 75 — o vigia respeita e nao revive.
        try:
            import estado_reinicio as _er_desl
            _er_desl.salvar_retrato(
                self._retrato_estado_atual())
        except Exception:
            pass
        try:
            import vigia_queda as _vigia_desl
            _vigia_desl.gravar_marcador_saida(
                "desligado")
        except Exception:
            pass
        self._fechamento_pedido = True
        # Olhos fecham porque o processo morre — sem
        # persistir 'dormindo': abrir de novo na mao
        # volta acordado, olhos ligados como sempre.
        try:
            self._limpar_para_fechar()
        except Exception:
            pass
        try:
            if modulo_reiniciar is not None:
                modulo_reiniciar.armar_saida_forcada(
                    1.5, codigo=75)
        except Exception:
            pass
        try:
            self.hide()
        except Exception:
            pass
        app = QApplication.instance()
        if app is not None:
            app.exit(75)
        return True

    def _criar_barra_lateral(self):
        container_sidebar = QFrame()
        # v7.7.7: largura CONTIDA por modo (teto
        # fixo 205 px no Dobro); a lateral nao cresce
        # mais pela metrica do item mais longo.
        container_sidebar.setFixedWidth(
            self._largura_menu())
        if not hasattr(self, "barras_laterais"):
            self.barras_laterais = []
        self.barras_laterais.append(container_sidebar)
        container_sidebar.setStyleSheet("background-color: transparent; border: none;")
        layout_side_geral = QVBoxLayout(container_sidebar)
        layout_side_geral.setContentsMargins(4, 2, 6, 2)
        layout_side_geral.setSpacing(2)

        header_robo = QHBoxLayout()
        # v7.18.4 (foto do Senhor 18/12 05:13): na
        # lateral esquerda volta o robozinho verde;
        # o avatar de fogo continua no Inicio (HUD)
        # e na pilula. estilo_fixo trava este aqui:
        # mudar tema/carinha global nao troca ele.
        avatar_grande = RoboAvatar(
            64, aparencia=self.aparencia,
            estilo_fixo="Robozinho")
        self.avatares.append(avatar_grande)
        info_robo = QVBoxLayout()
        info_robo.setSpacing(0)
        lbl_nome = QLabel(self.nome_assistente)
        # Cabecalho da lateral segue o MENU (v7.7.7),
        # com teto pra nao estourar a largura contida.
        _fam_sb = str(getattr(
            self, "fonte_menu_modelo", "") or ""
            ).replace("'", "")
        _tam_sb = self._tamanho_fonte_menu()
        lbl_nome.setStyleSheet(
            "font-weight: bold; font-family: '%s', "
            "sans-serif; font-size: %dpx;"
            % (_fam_sb, max(13, min(16, _tam_sb))))
        self.labels_nome.append(lbl_nome)
        if not hasattr(self, "labels_sidebar_nome"):
            self.labels_sidebar_nome = []
            self.labels_sidebar_nivel = []
        self.labels_sidebar_nome.append(lbl_nome)
        lbl_sub = QLabel("● Pronto\nNv 1")
        lbl_sub.setStyleSheet(
            "color: #22c55e; font-family: '%s', "
            "sans-serif; font-size: %dpx;"
            % (_fam_sb, max(10, min(12, _tam_sb - 3))))
        self.labels_nivel.append(lbl_sub)
        self.labels_sidebar_nivel.append(lbl_sub)
        info_robo.addWidget(lbl_nome)
        info_robo.addWidget(lbl_sub)
        header_robo.addWidget(avatar_grande)
        header_robo.addLayout(info_robo)
        layout_side_geral.addLayout(header_robo)
        layout_side_geral.addSpacing(4)

        # Cor do simbolo de cada item (v5.3) + contadores reais
        # (Tarefas e Lembretes com nº de pendentes, Habitos x/3).
        # v5.8: NADA do que vive na tela de Configurações aparece
        # aqui — Habilidades, Cérebro, Personalizar e Aparência só
        # existem dentro da tela de Configurações (índice 16), que
        # abre pelo botão "Configurações" no rodapé do menu. O Início
        # usa este mesmo menu, então também não mostra esses itens.
        # v6.3: Resumo da Manhã, Timers, Gerenciador e Limpeza NÃO
        # aparecem aqui — foram desativados a pedido do Carlos e o
        # código ficou guardado em oculto/ para voltar depois.
        itens_menu = [
            ("Início", 1, "#22c55e"),
            ("Conversa", 8, "#4ade80"),
            ("Memória", 2, "#f472b6"),
            # Organizar saiu do menu na v6.7.5 (tarefa/lembrete/
            # nota pelo chat; contadores nos cartoes do Inicio).
            # Habitos saiu do menu na v7.3.3 (pedido do
            # Carlos: quem controla habitos agora e a
            # Muse). Funcao/dados guardados (habitos.py,
            # habitos.json); o habito "Atualizar o
            # Ultron" continua marcado internamente pelo
            # atualizador. Tela oculta, sem duplicar.
            ("Música", 5, "#e879f9"),
            ("Meu PC", 3, "#94a3b8"),
            ("Ultron", 7, "#fda4af"),
            # Modo imersivo saiu do menu na v6.9.2 (Carlos:
            # nao tem nada de melhor). Codigo guardado em
            # imersivo.py pra voltar um dia, se ele pedir.
            # v7.7.7: so "Proteção" (pedido dele); o
            # comando antigo continua abrindo a tela.
            ("Proteção", 10, "#fb7185"),
            # Diario do Ultron saiu do menu na v7.3.3
            # (pedido do Carlos): vive em Configuracoes
            # -> Diario, funcoes/switches intactos.
            # Celular saiu do 'Em breve' na v6.9.5: bot
            # do Telegram de verdade.
            ("Celular", 9, "#2dd4bf"),
            # Noticias (v7.1.3): ocupou o lugar do
            # 'Em breve' (Notificacoes) — a secao saiu
            # do menu, nao sobrou nenhum em breve.
            ("Notícias", 11, "#d6c48f"),
            # Olho de Deus DESATIVADO na v7.13.2
            # (pedido do Senhor: tela estranha).
            # Fora do menu; codigo guardado,
            # reativa em Configuracoes -> Painel.
            # Casa no menu (v7.4.6, pedido do Senhor:
            # ele nao achou onde colar o token do Home
            # Assistant escondido). Tela unica indice
            # 15, sem duplicar: token mascarado, estado
            # da conexao e o que ta ligado.
            ("Casa", 15, "#a3e635"),
            # Otimizar Windows saiu do menu na
            # v7.12.7 (pedido do Senhor): mora
            # dentro do Meu PC, botao la. A tela
            # interna 19 e o comando antigo
            # continuam valendo.
            # Rotinas saiu do menu na v7.3.3 (pedido do
            # Carlos): vive em Configuracoes -> Rotinas,
            # gatilhos na Conversa/Telegram intactos.
            # Caderno saiu do menu na v7.3.3 (menu
            # enxuto): tela unica indice 16, acesso pelo
            # chat. Casa VOLTOU ao menu na v7.4.6
            # (acima): token do HA tem que ser achavel.
            # Navegador saiu do menu na v7.3.3: mini
            # navegador e o YouTube dentro da Musica.
        ]

        for texto, idx_destino, cor in itens_menu:
            item = ItemMenu(
                self._texto_botao_menu(texto, cor), cor,
                tamanho=self._tamanho_fonte_menu(),
                familia=getattr(
                    self, "fonte_menu_modelo",
                    self.fonte_atual))
            item.largura_texto = \
                self._largura_texto_menu()
            item._aplicar_texto_elidido()
            item.clicado.connect(lambda dest=idx_destino, txt=texto: self.trocar_tela(dest, txt))
            layout_side_geral.addWidget(item)
            self.botoes_menu.append((item, texto, idx_destino, cor))

        layout_side_geral.addStretch()

        btn_config = QPushButton("Configurações")
        btn_config.setFixedHeight(28)
        btn_config.setCursor(Qt.PointingHandCursor)
        btn_config.clicked.connect(lambda: self.trocar_tela(12, "Configurações"))
        layout_side_geral.addWidget(btn_config)
        self.botoes_config.append(btn_config)

        return container_sidebar

    def _avisar_erro_tela(self, texto, indice, erro):
        """Erro numa tela vira aviso na Conversa (v7.1.4),
        nunca fechamento do programa.

        Era o defeito do Carlos: excecao no clique do
        menu (showEvent da tela Noticias) escapava do
        slot e o PyQt5 abortava o Ultron. Agora quem
        tropeca avisa aqui, com detalhe curto pro print,
        e o programa continua aberto. Mesmo erro
        repetido (ex.: paint) avisa uma vez por minuto,
        sem inundar a Conversa.
        """
        if getattr(self, "_avisando_erro_tela", False):
            return
        nomes = {
            0: "Pílula", 1: "Início", 2: "Memória",
            3: "Meu PC", 4: "Hábitos", 5: "Música",
            6: "Modo imersivo", 7: "Ultron",
            8: "Conversa", 9: "Celular",
            10: "Proteção", 11: "Notícias",
            12: "Configurações", 13: "Diário do Ultron",
            14: "Rotinas", 15: "Casa", 16: "Caderno",
            17: "Navegador", 18: "Olho de Deus",
            19: "Otimizar Windows",
        }
        nome = texto or nomes.get(indice) or "essa tela"
        if nome == "Notificações":
            nome = "Notícias"
        detalhe = "%s: %s" % (
            type(erro).__name__,
            str(erro).replace("\n", " ")[:160])
        try:
            erros = getattr(self, "_erros_abertura", None)
            if erros is None:
                erros = self._erros_abertura = []
            erros.append("%s: %s" % (nome, detalhe))
            del erros[:-20]
        except Exception:
            pass
        try:
            import telegram_bot as _tg_erro
            if _tg_erro.detectar_token(detalhe):
                detalhe = type(erro).__name__
        except Exception:
            pass
        # v7.5.2: excecao de tela vira relatorio pra
        # Muse no correio (1 por episodio, sanitizado).
        try:
            import log_reinicio as _log_erro
            _log_erro.relatar_erro_async({
                "area": "tela",
                "tentou": "abrir/usar a tela %s" % nome,
                "aconteceu": "excecao %s" % detalhe,
                "causa_possivel": "erro de codigo nessa "
                                  "tela (ver tipo e "
                                  "mensagem)"})
        except Exception:
            pass
        chave = (nome, detalhe)
        agora = _time.time()
        ultimos = getattr(self, "_ultimos_erros_tela", None)
        if ultimos is None:
            ultimos = self._ultimos_erros_tela = {}
        if agora - ultimos.get(chave, 0) < 60:
            # Mesmo erro de novo: sem balao repetido,
            # mas tambem sem ficar parado na tela que
            # tropecou — volta pra Conversa, onde o
            # aviso ja esta.
            self._avisando_erro_tela = True
            try:
                self.trocar_tela(8, "Conversa")
            except Exception:
                pass
            finally:
                self._avisando_erro_tela = False
            return
        ultimos[chave] = agora
        self._avisando_erro_tela = True
        try:
            self.enviar_resposta_sistema(
                "Tropecei ao abrir %s, Senhor — não "
                "consegui abrir essa tela agora, mas não "
                "fechei: continuo aqui. Tenta de novo "
                "daqui a pouco; se repetir, me manda um "
                "print desta mensagem. (detalhe: %s)"
                % (nome, detalhe), falar=False)
        except Exception:
            try:
                self.stack.setCurrentIndex(1)
            except Exception:
                pass
        finally:
            self._avisando_erro_tela = False

    def trocar_tela(self, indice, texto=None):
        # Tempo real da troca medido (v6.7.7, desempenho.py).
        # Protegida (v7.1.4): erro em qualquer tela do
        # menu vira aviso na Conversa, nunca fechamento.
        _inicio = _tempo_processo.perf_counter()
        try:
            return self._trocar_tela_impl(indice, texto=texto)
        except Exception as exc:
            self._avisar_erro_tela(texto, indice, exc)
            return None
        finally:
            try:
                import desempenho as _desempenho
                _desempenho.registrar(
                    "troca_tela",
                    (_tempo_processo.perf_counter() - _inicio)
                    * 1000.0)
            except Exception:
                pass

    def _trocar_tela_impl(self, indice, texto=None):
        # v7.13.2: Olho de Deus desativado nao abre
        # nem por comando antigo; cai em
        # Configuracoes com aviso curto.
        if indice == 18 or texto == "Olho de Deus":
            try:
                import olho_deus as _olho_gate
                _ativado = _olho_gate.esta_ativado()
            except Exception:
                _ativado = False
            if not _ativado:
                try:
                    self.enviar_resposta_sistema(
                        "O Olho de Deus tá desativado, "
                        "Senhor — tirei do menu e ele "
                        "não busca nada em segundo "
                        "plano. Pra reativar: "
                        "Configurações → Painel → "
                        "Olho de Deus → Ligado.",
                        falar=False)
                except Exception:
                    pass
                indice, texto = 12, "Configurações"
        # Troca de tela por aqui, e nao direto no stack, para o menu
        # lateral atualizar o destaque verde em todas as telas.
        # O verde segue o item clicado, nao so a tela: "Organizar" fica
        # verde mesmo apontando para a tela Inicio.
        # v5.8: Habilidades, Cérebro, Personalizar e Aparência NÃO
        # são telas do painel — vivem só na tela de Configurações
        # (índice 16, dentro do painel). Quem chamar trocar_tela()
        # com um desses nomes vai para a tela de Configurações e abre
        # a aba certa, em vez de trocar de tela. O nome manda sobre
        # o índice: um módulo antigo que passe o número velho com o
        # nome certo ainda cai na tela certa.
        _ABAS_CONFIG = {
            "Habilidades": "habilidades",
            "Cérebro": "cerebro",
            "Personalizar": "personalizar",
            "Aparência": "aparencia",
            # v7.3.3: Rotinas saiu do menu principal.
            "Rotinas": "rotinas",
            "Diário do Ultron": "diario",
            "Diário": "diario",
        }
        if texto == "Voz":
            # v7.6.9: Voz mora na aba Ultron.
            self.mostrar_voz_ultron()
            return
        if texto in _ABAS_CONFIG:
            self.mostrar_configuracao(_ABAS_CONFIG[texto])
            return
        if indice == 14 and texto is None:
            # Indice antigo das Rotinas: cai na aba nova.
            self.mostrar_configuracao("rotinas")
            return
        if indice == 13 and texto is None:
            # Indice antigo do Diario: cai na aba nova.
            self.mostrar_configuracao("diario")
            return
        if texto == "Navegador" or (
                indice == 17 and texto is None):
            # Navegador antigo: YouTube dentro da Musica.
            self.trocar_tela(5, "Música")
            try:
                tela = getattr(self, "tela_musica", None)
                if tela is not None and hasattr(
                        tela, "abrir_youtube"):
                    tela.abrir_youtube()
            except Exception:
                pass
            return
        if texto == "Hábitos" or (
                indice == 4 and texto is None):
            # Habitos oculto (v7.3.3): quem controla e a
            # Muse; dados guardados, habito de atualizar
            # continua marcado internamente.
            try:
                self.enviar_resposta_sistema(
                    "Hábitos saiu do meu menu, Senhor — "
                    "quem controla seus hábitos agora é "
                    "a Muse. Seus dados continuam "
                    "guardados aqui e o hábito 'Atualizar "
                    "o Ultron' continua sendo marcado "
                    "internamente quando eu atualizo.")
            except Exception:
                self.trocar_tela(8, "Conversa")
            return
        if texto == "Organizar":
            # Tela Organizar saiu na v6.7.5: quem chamar por ela
            # (codigo antigo, atalho) cai na Conversa com o
            # caminho novo, em vez de tela errada/quebrada.
            try:
                self.enviar_resposta_sistema(
                    "A tela Organizar saiu, Senhor — ficou tudo "
                    "aqui na Conversa: 'cria uma tarefa ...', "
                    "'me lembra ...', 'anota ...' e 'mostra "
                    "minhas tarefas'. Seus dados continuam "
                    "guardados, nada se perdeu.")
            except Exception:
                self.trocar_tela(8, "Conversa")
            return
        if texto == "Modo imersivo" or indice == 6:
            # Fora do menu/navegacao na v6.9.2 a pedido do
            # Carlos; codigo guardado (imersivo.py) pra
            # voltar um dia. Quem chamar pelo nome/indice
            # antigo cai na Conversa com aviso, sem tela
            # cheia surpresa.
            try:
                self.enviar_resposta_sistema(
                    "O Modo imersivo saiu do menu por "
                    "enquanto, Senhor, como você pediu — o "
                    "código ficou guardado pra voltar um "
                    "dia, se você quiser.")
            except Exception:
                self.trocar_tela(8, "Conversa")
            return
        if texto in ("Resumo da Manhã", "Timers", "Gerenciador", "Limpeza"):
            # Telas desativadas na v6.3 a pedido do Carlos (nada
            # funcionava): sem tela no painel e sem item no menu.
            # Quem chamar por elas (código antigo, atalho) avisa na
            # Conversa em vez de cair numa tela errada. O código fica
            # guardado em oculto/ para voltar depois.
            try:
                self.enviar_resposta_sistema(
                    f"{texto} está desativado por enquanto. O código "
                    "ficou guardado na pasta oculto/ para voltar depois.")
            except Exception:
                pass
            return
        # v6.7.6: a tela Entalho virou Ultron no menu; o nome
        # antigo continua valendo como alias interno (codigo
        # antigo chamando "Entalho" cai na tela Ultron, com o
        # destaque verde no item novo).
        if texto == "Entalho":
            texto = "Ultron"
        # v7.1.3: Notificacoes (em breve) virou Noticias;
        # nome antigo cai na tela nova, destaque certo.
        if texto == "Notificações":
            texto = "Notícias"
        # v7.7.7: rotulo novo e so "Proteção"; quem
        # chamar pelo nome antigo cai na mesma tela
        # com o destaque no item novo.
        if texto == "Proteção com rosto":
            texto = "Proteção"
        _INDICE_POR_NOME = {
            "Início": 1, "Memória": 2, "Meu PC": 3,
            "Hábitos": 4, "Música": 5,
            "Modo imersivo": 6, "Ultron": 7, "Conversa": 8,
            "Celular": 9, "Proteção": 10,
            # Nome antigo continua valendo (v7.7.7).
            "Proteção com rosto": 10,
            "Notícias": 11, "Notificações": 11,
            "Configurações": 12, "Diário do Ultron": 13,
            "Rotinas": 14, "Casa": 15, "Caderno": 16,
            "Navegador": 17, "Olho de Deus": 18,
            "Otimizar Windows": 19,
            "Otimização do Windows": 19,
        }
        if texto in _INDICE_POR_NOME:
            indice = _INDICE_POR_NOME[texto]
        # Compatibilidade (v5.4 -> v5.5): alguns módulos ainda chamam
        # trocar_tela com os números antigos das telas "em breve"
        # (19, 20, 21) — agora 10, 11 e 12.
        # v7.8.8: 19 virou a tela Otimizar
        # Windows de verdade (nenhum modulo
        # chamava 19 pelo numero antigo);
        # 20/21 antigos seguem o mapa velho.
        _MAPA_ANTIGO = {20: 10, 21: 11}
        if indice in _MAPA_ANTIGO:
            indice = _MAPA_ANTIGO[indice]
        if texto in ("Otimizar Windows",
                     "Otimização do Windows"):
            # v7.12.7: secao dentro do Meu PC; o
            # destaque verde fica em Meu PC.
            self.menu_ativo_texto = "Meu PC"
        elif texto:
            self.menu_ativo_texto = texto
        elif indice == 1:
            self.menu_ativo_texto = "Início"
        elif indice == 2:
            self.menu_ativo_texto = "Memória"
        elif indice == 3:
            self.menu_ativo_texto = "Meu PC"
        elif indice == 4:
            self.menu_ativo_texto = "Hábitos"
        elif indice == 5:
            self.menu_ativo_texto = "Música"
        elif indice == 6:
            self.menu_ativo_texto = "Modo imersivo"
        elif indice == 7:
            self.menu_ativo_texto = "Ultron"
        elif indice == 8:
            self.menu_ativo_texto = "Conversa"
        elif indice == 9:
            self.menu_ativo_texto = "Celular"
        elif indice == 10:
            self.menu_ativo_texto = "Proteção"
        elif indice == 11:
            self.menu_ativo_texto = "Notícias"
        elif indice == 12:
            self.menu_ativo_texto = "Configurações"
        elif indice == 13:
            self.menu_ativo_texto = "Diário do Ultron"
        elif indice == 14:
            self.menu_ativo_texto = "Rotinas"
        elif indice == 15:
            self.menu_ativo_texto = "Casa"
        elif indice == 16:
            self.menu_ativo_texto = "Caderno"
        elif indice == 17:
            self.menu_ativo_texto = "Navegador"
        elif indice == 18:
            self.menu_ativo_texto = "Olho de Deus"
        elif indice == 19:
            self.menu_ativo_texto = "Meu PC"
        if not getattr(self, "expandido", False) \
                and indice != 0 and not getattr(
                    self, "_imersivo_tela_cheia", False):
            # v7.6.6 (pilula bugada): aviso assincrono
            # trocando pra Conversa/painel com a pilula
            # recolhida deixava o painel cortado dentro
            # dos 36 px. Recolhido, a tela espera: a
            # pilula fica inteira e a proxima abertura
            # cai na tela pedida.
            self._tela_pendente_ao_expandir = (
                indice, texto)
            self._agendar_pintura_pilula()
            return
        anterior = self.stack.currentIndex()
        # Tela pesada nasce aqui, na primeira abertura (v6.7.7).
        # Antes do imersivo (v6.8.9): a TelaImersivo precisa
        # existir pra receber foco ja em tela cheia.
        self._garantir_tela(indice)
        # Modo imersivo (v6.7.9/v6.8.9): entrar na tela 6 e
        # tela cheia de verdade; sair restaura 840x540.
        if indice == 6 and anterior != 6:
            self._entrar_imersivo_tela_cheia()
        elif anterior == 6 and indice != 6:
            self._sair_imersivo_tela_cheia()
        if anterior == 10 and indice != 10:
            try:
                if self.tela_protecao is not None:
                    self.tela_protecao.ao_sair()
            except Exception:
                pass
        self.stack.setCurrentIndex(indice)
        if indice != 0:
            self._ultima_aba_painel = indice
        if indice == 6:
            # Foco no imersivo pro Esc funcionar de primeira.
            try:
                if getattr(self, "tela_imersivo", None) is not None:
                    self.tela_imersivo.setFocus()
            except Exception:
                pass
        if indice == 10 and anterior != 10:
            try:
                self.tela_protecao.ao_entrar()
            except Exception:
                pass
        if indice == 2:
            # Grafo sempre fresco (v6.7.7, mesmo ja estando nela):
            # o chat pode ter aprendido/juntado algo desde a
            # ultima visita -- redesenha sem sair e voltar.
            try:
                if self.tela_grafo_widget is not None:
                    self.tela_grafo_widget.recarregar()
            except Exception:
                pass
        if indice == 7:
            try:
                if self.area_atualizar is not None:
                    self.area_atualizar._atualizar_area_atualizar()
            except Exception:
                pass
            try:
                import desempenho as _desempenho
                self.lbl_desempenho_ultron.setText(
                    _desempenho.resumo_texto())
            except Exception:
                pass
        if indice == 9:
            try:
                if getattr(self, "tela_celular", None) \
                        is not None and hasattr(
                        self.tela_celular, "ao_entrar"):
                    self.tela_celular.ao_entrar()
            except Exception:
                pass
        if indice == 11:
            try:
                if getattr(self, "tela_noticias", None) \
                        is not None and hasattr(
                        self.tela_noticias, "ao_entrar"):
                    self.tela_noticias.ao_entrar()
            except Exception:
                pass
        if indice == 18:
            try:
                if getattr(self, "tela_olho", None) \
                        is not None and hasattr(
                        self.tela_olho, "ao_entrar"):
                    self.tela_olho.ao_entrar()
            except Exception:
                pass
        if indice in (15, 16):
            try:
                tela_nova = getattr(
                    self, {15: "tela_casa",
                           16: "tela_caderno"}[indice],
                    None)
                if tela_nova is not None and hasattr(
                        tela_nova, "ao_entrar"):
                    tela_nova.ao_entrar()
            except Exception:
                pass
        if indice == 1:
            self._atualizar_selo_cerebro()
            # Dashboard: saudacao por horario e cartoes sempre atuais.
            try:
                self.lbl_saudacao.setText(saudacao_por_horario())
            except Exception:
                pass
            self._atualizar_cartoes_inicio()
            # Mapa preguicoso (v6.7.7): nasce na 1a abertura do
            # Inicio; depois so recarrega se passou meia hora.
            try:
                cartao = self._garantir_mapa()
                if cartao is not None:
                    cartao.atualizar()
            except Exception:
                pass
        self.atualizar_destaque_menu()
        self.atualizar_contadores_menu()

    def mostrar_configuracao(self, aba="painel"):
        # Vai para a tela de Configurações (dentro do painel, índice
        # 12 na v6.7.5) e abre a aba pedida: "painel", "aparencia", "cerebro",
        # "habilidades" ou "personalizar". Substitui
        # abrir_configuracoes() da v5.5-v5.7, que abria a janela
        # separada (config_window.py) — revertida na v5.8 a pedido do
        # Carlos. O destaque verde do menu vai para o botão
        # "Configurações" do rodapé.
        if str(aba or "").strip().lower() in (
                "voz", "mordomo", "motores"):
            # v7.6.9: Voz mora na aba Ultron.
            self.mostrar_voz_ultron()
            return
        self.menu_ativo_texto = "Configurações"
        self.trocar_tela(12, "Configurações")
        try:
            self.tela_configuracoes.mostrar(aba)
        except Exception as exc:
            # Aba tropecou: aviso na Conversa, sem fechar.
            self._avisar_erro_tela(
                "Configurações", 12, exc)
        try:
            self.atualizar_destaque_menu()
        except Exception:
            pass

    # ---------- papel vivo (v7.6.7) ----------
    def _garantir_pagina_voz(self):
        """Pagina Voz da aba Ultron (v7.6.9), mesma
        tela de sempre (config_voz.TelaVozTab),
        criada no primeiro uso."""
        pagina = getattr(self, "pagina_voz_ultron",
                         None)
        if pagina is not None:
            return pagina
        try:
            from config_voz import TelaVozTab
            pagina = TelaVozTab(
                self, getattr(self, "tamanho_atual",
                              13))
        except Exception:
            pagina = self._placeholder_tela(
                "Voz em construção nesta "
                "instalação, Senhor.")
        self.pagina_voz_ultron = pagina
        try:
            placeholder = getattr(
                self, "_placeholder_voz_ultron", None)
            if placeholder is not None:
                self.paginas_ultron.removeWidget(
                    placeholder)
                placeholder.deleteLater()
            self.paginas_ultron.insertWidget(2, pagina)
        except Exception:
            pass
        return pagina

    def mostrar_voz_ultron(self):
        """Abre aba Ultron > Voz (v7.6.9)."""
        self.menu_ativo_texto = "Ultron"
        self.trocar_tela(7, "Ultron")
        return self.mostrar_pagina_ultron(2)

    def mostrar_pagina_ultron(self, indice=0):
        """Aba Ultron: pagina 0 = Ultron (pilula +
        atualizar), 1 = Papel vivo, 2 = Voz."""
        indice = int(indice or 0)
        indice = indice if indice in (0, 1, 2) else 0
        if indice == 2:
            self._garantir_pagina_voz()
        self._pagina_ultron = indice
        try:
            self.paginas_ultron.setCurrentIndex(indice)
        except Exception:
            pass
        estilo_ativo = (
            "background-color: #263318; color: #a3e635; "
            "border: 1px solid #365314; "
            "border-radius: 6px; font-weight: bold; "
            "font-size: 12px;")
        estilo_normal = (
            "background-color: #18191d; color: #f4f4f5; "
            "border: 1px solid #27272a; "
            "border-radius: 6px; font-size: 12px;")
        for i, botao in getattr(
                self, "botoes_pagina_ultron",
                {}).items():
            try:
                botao.setStyleSheet(
                    estilo_ativo if i == indice
                    else estilo_normal)
            except Exception:
                pass
        if indice == 1:
            self._sincronizar_pagina_papel()
        if indice == 2:
            pagina = getattr(
                self, "pagina_voz_ultron", None)
            ao_entrar = getattr(pagina, "ao_entrar",
                                None)
            if callable(ao_entrar):
                try:
                    ao_entrar()
                except Exception:
                    pass
        return indice

    def _sincronizar_pagina_papel(self, estado=None):
        pagina = getattr(self, "pagina_papel_vivo",
                         None)
        atualizar = getattr(pagina, "atualizar", None)
        if callable(atualizar):
            try:
                atualizar(estado)
            except Exception:
                pass

    def _papel_vivo_intervalo_ms(self, estado=None):
        """Ritmo da animacao: calma 250 ms, normal
        100 ms; governador sob pressao degrada/pausa
        o papel primeiro (olhos nunca)."""
        try:
            import papel_vivo as _pv
            estado = estado or _pv.carregar_estado()
            base = 250 if estado.get(
                "intensidade") == "calma" else 100
        except Exception:
            base = 100
        try:
            import desempenho as _des
            import json as _json
            import os as _os

            def _ler():
                caminho = _os.environ.get(
                    "ULTRON_MODO_VIVO_ESTADO") or _os.path.join(
                    _os.path.dirname(
                        _os.path.abspath(__file__)),
                    "modo_vivo.json")
                with open(caminho,
                          encoding="utf-8") as f:
                    dados = _json.load(f)
                valor = (dados.get("autoajustes")
                         or {}).get("grafo_animacao_ms")
                return None if valor is None else int(
                    valor)
            governador = _des.cache_obter(
                "grafo_animacao_ms", 30, _ler)
            if governador is not None:
                if governador <= 0:
                    return 0
                if governador >= 150:
                    return max(base, 250)
        except Exception:
            pass
        return base

    def _papel_vivo_pausado(self):
        return bool(
            getattr(self, "expandido", False)
            or getattr(self, "_imersivo_tela_cheia",
                       False)
            or getattr(self, "_modo_discreto", False))

    def _papel_vivo_evento(self, tipo):
        """Vigia de sincronia (v7.6.8): caiu =
        botoes escondidos junto + confissao curta
        oferecendo religar; reerguido = so Diario.
        1 registro por episodio (o controlador so
        avisa uma vez)."""
        if tipo == "caiu":
            self._registrar_diario_tema(
                "papel_vivo",
                "Papel vivo caiu e nao reergueu: "
                "escondi os botoes junto",
                motivo="vigia de sincronia; nunca "
                       "botao orfao sem o papel")
            try:
                self.adicionar_mensagem_ultron(
                    "O papel caiu, Senhor. Escondi os "
                    "botões junto pra não ficarem "
                    "sozinhos. Diz 'recarrega o papel' "
                    "que eu tento de novo.",
                    falar=False)
            except Exception:
                pass
        elif tipo == "reerguido":
            self._registrar_diario_tema(
                "papel_vivo",
                "Papel vivo caiu e foi reerguido "
                "(fundo + botoes juntos)",
                motivo="vigia de sincronia com backoff")

    def _atualizar_pausa_papel(self):
        controlador = getattr(self, "_papel_vivo", None)
        if controlador is None:
            return
        try:
            intervalo = self._papel_vivo_intervalo_ms()
            # Discreto/imersivo/sono: ESCONDE as duas
            # camadas juntas. Governador/painel aberto:
            # pausa a animacao (papel parado atras,
            # conjunto visivel — sumir sob carga era
            # confundido com o bug do azul).
            esconder = bool(
                getattr(self, "_modo_discreto", False)
                or getattr(self, "_imersivo_tela_cheia",
                           False)
                or getattr(self, "_dormindo", False))
            controlador.definir_pausado(
                self._papel_vivo_pausado() or esconder
                or intervalo <= 0,
                intervalo, esconder=esconder)
        except Exception:
            pass

    def _criar_controlador_papel(self):
        if getattr(self, "_papel_vivo", None) is not None:
            return self._papel_vivo
        if PapelVivoControlador is None:
            return None
        try:
            self._papel_vivo = PapelVivoControlador(
                provedor_dados=self._papel_vivo_dados,
                ao_clicar=self._papel_vivo_acao_botao,
                ao_evento=self._papel_vivo_evento)
        except Exception:
            self._papel_vivo = None
        return self._papel_vivo

    def _iniciar_papel_vivo(self):
        # v7.7.6: papel DESATIVADO por padrao — sem
        # escolha explicita ligada, nenhum controlador/
        # janela/HUD/botao nasce e nenhuma varredura
        # roda (zero CPU/rede). Ligar cria na hora.
        try:
            import papel_vivo as _pv_ini
            estado = _pv_ini.carregar_estado()
        except Exception:
            return None
        if not estado.get("ligado"):
            self._sincronizar_pagina_papel(estado)
            return estado
        if self._criar_controlador_papel() is None:
            return None
        estado = self.aplicar_papel_vivo(
            origem="abertura", anunciar=False)
        # Varredura inicial so se nunca rodou (leve,
        # so leitura); depois so no "Varrer de novo".
        try:
            if estado is not None and estado.get(
                    "ligado") and not estado.get(
                    "varredura"):
                QTimer.singleShot(
                    4000,
                    lambda: self.varrer_botoes_papel(
                        origem="abertura",
                        anunciar=False))
        except Exception:
            pass
        return estado

    def aplicar_papel_vivo(self, ligado=None, botao=None,
                           ativo=None, intensidade=None,
                           cor=None, nucleo=None,
                           recarregar=False, origem="aba",
                           anunciar=True):
        """Um estado so pra aba Ultron e voz/comando:
        aplica na hora (janelas + mascara), persiste e
        sincroniza a segunda pagina."""
        try:
            import papel_vivo as _pv
        except Exception:
            return None
        estado = _pv.carregar_estado()
        mudou = []
        if ligado is not None and bool(ligado) != bool(
                estado["ligado"]):
            estado = _pv.definir_ligado(ligado)
            mudou.append("ligado" if ligado
                         else "desligado")
        if botao is not None:
            estado = _pv.definir_botao(botao, ativo)
            mudou.append("botao %s %s" % (
                botao, "ativado" if ativo
                else "desativado"))
        if intensidade is not None:
            estado = _pv.definir_intensidade(
                intensidade)
            mudou.append("ritmo %s" % intensidade)
        if cor is not None and cor != estado.get("cor"):
            estado = _pv.definir_cor(cor)
            mudou.append("cor %s" % cor)
        if nucleo is not None and bool(nucleo) != bool(
                estado.get("nucleo_ativo", True)):
            estado = _pv.definir_nucleo(nucleo)
            mudou.append("nucleo %s" % (
                "ativado" if nucleo else "desativado"))
        controlador = getattr(self, "_papel_vivo", None)
        if controlador is None and estado.get("ligado"):
            # Ligou (aba/comando, mesmo antes do timer
            # de abertura): cria ja, efeito imediato.
            # Desligado: nenhum controlador/janela nasce.
            controlador = self._criar_controlador_papel()
            estado = _pv.carregar_estado()
        if controlador is not None:
            try:
                _intervalo = \
                    self._papel_vivo_intervalo_ms(estado)
                _esconder = bool(
                    getattr(self, "_modo_discreto", False)
                    or getattr(
                        self, "_imersivo_tela_cheia",
                        False)
                    or getattr(self, "_dormindo", False))
                controlador.definir_pausado(
                    self._papel_vivo_pausado()
                    or _esconder or _intervalo <= 0,
                    _intervalo, esconder=_esconder)
                if recarregar:
                    controlador.recarregar(estado)
                else:
                    controlador.aplicar(estado)
            except Exception:
                pass
        self._sincronizar_pagina_papel(estado)
        if mudou and anunciar:
            self._registrar_diario_tema(
                "papel_vivo",
                "Papel vivo: %s (origem: %s)"
                % (", ".join(mudou), origem),
                motivo="pedido do Senhor; estado "
                       "persistido, desktop normal")
        return estado

    def varrer_botoes_papel(self, origem="aba",
                            anunciar=True):
        """Varredura leve do PC (so leitura): descobre
        botoes possiveis, guarda cache, atualiza papel/
        mascara/pagina e registra no Diario so o que
        detectou (sem dado pessoal)."""
        try:
            import papel_vivo as _pv
            import papel_vivo_varredura as _var
            resultado = _var.varrer()
            estado = _pv.guardar_varredura(resultado)
        except Exception:
            if anunciar:
                self.enviar_resposta_sistema(
                    "Tropecei na varredura, Senhor — "
                    "não mexi em nada.", falar=False)
            return None
        self.aplicar_papel_vivo(origem=origem,
                                anunciar=False)
        disponiveis = sum(
            1 for item in resultado["botoes"].values()
            if item.get("disponivel"))
        self._registrar_diario_tema(
            "papel_vivo_varredura",
            "Varredura do PC: %d botões possíveis "
            "de %d (origem: %s)"
            % (disponiveis, len(resultado["botoes"]),
               origem),
            motivo="só leitura: which/.desktop e "
                   "capacidades do Ultron; sem rede, "
                   "sem instalar, sem dado pessoal")
        if anunciar:
            try:
                import papel_vivo_varredura as _var2
                self.enviar_resposta_sistema(
                    _var2.texto_resumo(resultado),
                    falar=False)
            except Exception:
                pass
        return estado

    def _papel_vivo_dados(self):
        """Dados REAIS dos paineis (sem inventar):
        hora/data, clima do cache, Casa (token/pronta,
        sem rede), cerebro em uso, presenca/olhos."""
        agora = datetime.now()
        dados = {
            "hora": agora.strftime("%H:%M"),
            "data": agora.strftime("%d/%m/%Y"),
            "clima": "", "casa": "", "cerebro": "",
            "presenca": "", "versao": "",
            # Yasmin reconhecida: rosa dela sobrepoe a
            # cor escolhida do papel (sinal dela).
            "cor_yasmin": getattr(
                self, "_cor_tema_atual", "") == "rosa",
        }
        try:
            import mapa_tempo as _mt
            import letreiro as _let
            dados["clima"] = _let.texto_clima(
                _mt._carregar_clima_cache()) or ""
        except Exception:
            pass
        try:
            import casa_ha as _casa
            if _casa.ha_pronto_local():
                dados["casa"] = "Casa: pronta"
            elif _casa.tem_token():
                dados["casa"] = "Casa: token guardado"
            else:
                dados["casa"] = "Casa: sem token"
        except Exception:
            dados["casa"] = "Casa: não sei"
        try:
            dados["cerebro"] = "Cérebro: %s (%s)" % (
                getattr(self, "_provedor_em_uso",
                        "ollama"),
                self._selo_curto_pilula())
        except Exception:
            pass
        try:
            hud = getattr(self, "hud_presenca", None)
            estado_hud = getattr(hud, "estado", "")
            rotulos = {"ocioso": "pronto",
                       "ouvindo": "ouvindo",
                       "pensando": "pensando",
                       "falando": "falando"}
            olhos = ""
            modulo = sys.modules.get("modo_vivo")
            servico = getattr(modulo, "_servico",
                              None) if modulo else None
            if servico is not None:
                info = servico.estado_olhos() or {}
                if info.get("dormindo"):
                    olhos = "olhos fechados (dorme)"
                elif info.get("abertos"):
                    olhos = "olhos abertos"
            partes = [rotulos.get(estado_hud, ""),
                      olhos]
            dados["presenca"] = " · ".join(
                [p for p in partes if p])
        except Exception:
            pass
        try:
            import atualizador as _at
            dados["versao"] = "Ultron %s" % (
                _at.versao_atual() or "")
        except Exception:
            pass
        return dados

    def _papel_vivo_acao_botao(self, botao_id):
        """Botao real do papel: reusa handler/comando
        existente. Pra fora continua pedindo sim no
        fluxo de sempre."""
        if botao_id == "nucleo":
            # Clique no nucleo ativa o Ultron, como
            # clicar na pilula (que so abre): recolhido
            # abre o painel; ja aberto, traz pra frente.
            controlador = getattr(
                self, "_papel_vivo", None)
            if controlador is not None:
                controlador.visual.brilho_nucleo()
            if getattr(self, "expandido", False):
                self.show()
                self.raise_()
                self.activateWindow()
            else:
                self.expandir()
                self.trocar_tela(1, "Início")
        elif botao_id == "painel":
            self.expandir()
            self.trocar_tela(1, "Início")
        elif botao_id == "conversa":
            self.expandir()
            self.trocar_tela(8, "Conversa")
        elif botao_id == "casa":
            self.expandir()
            self.trocar_tela(15, "Casa")
        elif botao_id == "musica":
            self.expandir()
            self.trocar_tela(5, "Música")
        elif botao_id == "youtube":
            self.expandir()
            self.trocar_tela(5, "Música")
        elif botao_id == "atualizar":
            # v7.7.6: Atualizar do papel dispara a
            # atualizacao real (mesmo caminho do
            # /atualizar e do botao da Inicio), nao so
            # abre a pagina. Mostra a Inicio pra ele
            # ver progresso + versao embaixo.
            self.expandir()
            self.trocar_tela(1, "Início")
            self._atualizar_pelo_inicio()
        elif botao_id == "foto":
            self.expandir()
            self.trocar_tela(8, "Conversa")
            self.enviar_mensagem_texto("tire uma foto")
        elif botao_id == "resumo":
            self.expandir()
            self.trocar_tela(8, "Conversa")
            self.enviar_mensagem_texto("resumo do dia")
        elif botao_id == "biblioteca":
            self.expandir()
            self.trocar_tela(8, "Conversa")
            self.enviar_mensagem_texto(
                "biblioteca offline")
        elif botao_id == "youtube_tv":
            self.enviar_mensagem_texto(
                "abre o youtube na tv")
        elif botao_id in ("navegador", "arquivos",
                          "terminal", "telegram"):
            programa = ""
            try:
                import papel_vivo as _pv
                estado = _pv.carregar_estado()
                item = ((estado.get("varredura") or {})
                        .get("botoes") or {}).get(
                            botao_id) or {}
                programa = item.get("programa") or ""
            except Exception:
                programa = ""
            padrao = {"navegador": "firefox",
                      "arquivos": "nemo",
                      "terminal": "gnome-terminal",
                      "telegram": "telegram-desktop"}
            nome = programa.split(".")[0] or padrao[
                botao_id]
            # org.telegram.desktop -> telegram-desktop
            if nome in ("org", "telegramdesktop"):
                nome = "telegram-desktop"
            self._abrir_programa_local(nome)


    def _deve_ficar_verde(self, texto, indice_tela):
        return texto == getattr(self, "menu_ativo_texto", "Início")

    def atualizar_destaque_menu(self, indice=None):
        if indice is None:
            indice = self.stack.currentIndex()
        _tons = self._tons_tema()
        # Configuracoes e item do menu: mesma fonte/
        # familia do menu (v7.7.6), botao segue 28 px.
        _tam_menu = self._tamanho_fonte_menu()
        # v7.7.7: familia do MENU (separada do corpo).
        _fam_menu = str(getattr(
            self, "fonte_menu_modelo", "") or getattr(
            self, "fonte_atual", "") or "").replace(
            "'", "")
        # "Configurações" e o rotulo mais longo: se o
        # modelo escolhido for largo demais pra
        # lateral contida, so este botao encolhe o
        # minimo pra caber inteiro (nunca corta).
        _tam_config = _tam_menu
        try:
            _largura_disp = self._largura_menu() - 16
            while _tam_config > 11:
                _f_cfg = QFont(_fam_menu or "Sans Serif")
                _f_cfg.setPixelSize(_tam_config)
                _f_cfg.setBold(True)
                if QFontMetrics(_f_cfg).horizontalAdvance(
                        "Configurações") <= _largura_disp:
                    break
                _tam_config -= 1
        except Exception:
            _tam_config = _tam_menu
        estilo_verde = f"""
            QPushButton {{
                background-color: {_tons["fundo"]};
                color: {_tons["claro"]};
                text-align: left;
                padding: 0px 8px;
                border-radius: 6px;
                font-weight: bold;
                font-family: '{_fam_menu}', sans-serif;
                font-size: {_tam_config}px;
                border: none;
            }}
        """
        estilo_normal = f"""
            QPushButton {{
                background-color: transparent;
                color: #a1a1aa;
                text-align: left;
                padding: 0px 8px;
                border-radius: 6px;
                font-family: '{_fam_menu}', sans-serif;
                font-size: {_tam_config}px;
                border: none;
            }}
            QPushButton:hover {{
                background-color: #1f2024;
                color: #f4f4f5;
            }}
        """
        for item, texto, _dest, _cor in getattr(self, "botoes_menu", []):
            try:
                item.set_ativo(
                    self._deve_ficar_verde(texto, indice),
                    tons=_tons)
            except Exception:
                pass
        for btn in getattr(self, "botoes_config", []):
            try:
                btn.setStyleSheet(estilo_verde if getattr(self, "menu_ativo_texto", "") == "Configurações" else estilo_normal)
            except Exception:
                pass

    def _ir_para_chat_focar(self):
        # "Falar com Ultron": so vai para a Conversa e foca o campo.
        # Nao liga microfone — a voz esta adiada.
        self.trocar_tela(8, "Conversa")
        self.input_cmd.setFocus()

    def atualizar_dashboard(self):
        # O dashboard vive na aba Painel da tela de Configurações
        # (config_painel.py), agora dentro do painel (v5.8): pede
        # para a aba se atualizar; sem a tela, não há nada a fazer.
        tela_cfg = getattr(self, "tela_configuracoes", None)
        if tela_cfg is None:
            return
        try:
            painel = tela_cfg.abas.get("painel") if hasattr(tela_cfg, "abas") else None
            atualizar = getattr(painel, "atualizar", None)
            if callable(atualizar):
                atualizar()
        except Exception:
            pass

    def _contar_tarefas_pendentes(self):
        # Contador do Organizar (organizar.json, pós-migração): a
        # função vive no MÓDULO organizar, não na tela — por isso o
        # import aqui, e não um método da instância. Sem o módulo,
        # cai para o tarefas.json legado.
        try:
            from organizar import contar_tarefas_pendentes as _contar
            return int(_contar())
        except Exception:
            pass
        tela = getattr(self, "tela_organizar", None)
        for nome in ("contar_tarefas_pendentes", "contar_tarefas"):
            metodo = getattr(tela, nome, None)
            if callable(metodo):
                try:
                    return int(metodo())
                except Exception:
                    pass
        try:
            return len([t for t in carregar_tarefas() if not t.get("feita")])
        except Exception:
            return 0

    def _contar_lembretes_pendentes(self):
        # Contador do Organizar (módulo organizar); sem ele, o
        # lembretes.json legado.
        try:
            from organizar import contar_lembretes_pendentes as _contar
            return int(_contar())
        except Exception:
            pass
        try:
            from organizar import contar_lembretes_ativos as _contar_ativos
            return int(_contar_ativos())
        except Exception:
            pass
        tela = getattr(self, "tela_organizar", None)
        for nome in ("contar_lembretes_pendentes", "contar_lembretes"):
            metodo = getattr(tela, nome, None)
            if callable(metodo):
                try:
                    return int(metodo())
                except Exception:
                    pass
        try:
            return len([l for l in carregar_lembretes() if not l.get("feito")])
        except Exception:
            return 0

    def _adicionar_lembrete_em_segundos(self, texto, segundos):
        # Cria um lembrete "daqui a N segundos" direto nos dados
        # do organizar.json (v6.7.5, sem a tela Organizar);
        # senão direto no lembretes.json legado.
        try:
            from organizar import adicionar_lembrete_em_segundos_dados
            if adicionar_lembrete_em_segundos_dados(
                    texto, segundos) is not None:
                return
        except Exception:
            pass
        try:
            from lembretes import salvar_lembretes
            lista = carregar_lembretes()
            novo_id = max([l.get("id", 0) for l in lista], default=0) + 1
            quando = datetime.now() + timedelta(seconds=segundos)
            lista.append({"id": novo_id, "texto": (texto or "").strip(),
                          "quando": quando.isoformat(timespec="minutes"),
                          "avisado": False, "feito": False})
            salvar_lembretes(lista)
        except Exception:
            pass

    def _contar_habitos_hoje(self):
        # Devolve (feitos, total): quantos habitos bateram a meta hoje.
        try:
            dados = carregar_habitos()
            hoje = dados.get(datetime.now().date().isoformat(), {})
            feitos = sum(1 for chave, _nome, meta, _un in HABITOS
                         if int(hoje.get(chave, 0)) >= meta)
            return feitos, len(HABITOS)
        except Exception:
            return 0, len(HABITOS)

    def _texto_botao_menu(self, texto, cor):
        # Texto puro, sem HTML: o QPushButton no Linux Mint mostra
        # <font> literalmente. A cor da bolinha vive no QLabel do
        # ItemMenu, aqui vai só o nome + contador.
        contador = ""
        if texto == "Hábitos":
            feitos, total = self._contar_habitos_hoje()
            contador = f" {feitos}/{total}"
        return f"{texto}{contador}"

    def atualizar_contadores_menu(self):
        # Atualiza o nº ao lado de Tarefas, Lembretes e Habitos em
        # todas as barras laterais (uma por tela).
        for item, texto, _dest, cor in getattr(self, "botoes_menu", []):
            try:
                item.set_texto(self._texto_botao_menu(texto, cor))
            except Exception:
                pass

    def keyPressEvent(self, event):
        # Esc sai do modo imersivo (tela cheia) de qualquer foco.
        if event.key() == Qt.Key_Escape and getattr(
                self, "_imersivo_tela_cheia", False):
            self.trocar_tela(1, "Início")
            event.accept()
            return
        # PageDown com o Ultron aberto/expandido: vai para a Conversa
        # e foca o campo de escrita.
        if event.key() == Qt.Key_PageDown and self.expandido and self.stack.currentIndex() != 0:
            self._ir_para_chat_focar()
            event.accept()
            return
        super().keyPressEvent(event)

    def _tempo_ligado(self):
        try:
            with open("/proc/uptime") as f:
                segundos = int(float(f.read().split()[0]))
            horas, resto = divmod(segundos, 3600)
            minutos = resto // 60
            return f"{horas}h {minutos}min"
        except Exception:
            return "tempo desconhecido"

    # ----- Fonte MENU x CORPO separados (v7.7.7) -----
    @staticmethod
    def _fonte_existe(nome):
        nome = str(nome or "").strip()
        if not nome:
            return False
        if nome.lower() in (
                "sans-serif", "sans serif", "serif",
                "monospace", "cursive", "fantasy"):
            return True
        try:
            familias = QFontDatabase().families()
        except Exception:
            return True  # sem como conferir, nao mexe
        alvo = nome.lower()
        return any(f.lower() == alvo for f in familias)

    @staticmethod
    def _fonte_padrao_sistema():
        try:
            app = QApplication.instance()
            familia = (app.font().family()
                       if app is not None else "")
        except Exception:
            familia = ""
        if familia and EntalhoAssistente._fonte_existe(
                familia):
            return familia
        for candidata in ("DejaVu Sans",
                          "Liberation Sans",
                          "Noto Sans", "Ubuntu"):
            if EntalhoAssistente._fonte_existe(candidata):
                return candidata
        return "Sans Serif"

    def _anunciar_fonte_ausente(self):
        ausentes = list(getattr(
            self, "_fontes_ausentes", []) or [])
        if not ausentes:
            ausente = getattr(self, "_fonte_ausente", "")
            if not ausente:
                return
            ausentes = [("corpo", ausente,
                         self.fonte_atual)]
        self._fontes_ausentes = []
        self._fonte_ausente = ""
        partes = []
        for secao, nome, padrao in ausentes:
            rotulo = ("do menu" if secao == "menu"
                      else "do corpo")
            partes.append(
                "a fonte %s %s não existe neste PC "
                "(voltei pra %s)" % (rotulo, nome, padrao))
        try:
            self.enviar_resposta_sistema(
                "Senhor, " + "; ".join(partes) +
                ". Troca em Configurações > Aparência "
                "(Menu e Corpo separados).",
                falar=False)
        except Exception:
            pass

    # Tamanhos do MENU fixos por modo (v7.7.7):
    # nao derivam mais do tamanho do corpo — mudar
    # o corpo nao mexe no menu, nem o contrario.
    TAMANHOS_FONTE_MENU = {
        "normal": 12, "grande": 16, "dobro": 20}
    # Largura CONTIDA da lateral por modo: teto
    # fixo, leve aumento sobre o Normal (185 px de
    # sempre). Antes a metrica do item mais longo
    # ("Proteção com rosto" em dobro) levava a
    # ~294 px e comia o painel — o bug do print.
    # v7.12.1: largura que cabe o rotulo inteiro
    # ("Otimizar Windows" nao trunca mais).
    LARGURAS_MENU = {
        "normal": 196, "grande": 220, "dobro": 248}

    def _tamanho_fonte_menu(self):
        modo = getattr(self, "fonte_menu", "dobro")
        return self.TAMANHOS_FONTE_MENU.get(modo, 22)

    def _largura_menu(self):
        modo = getattr(self, "fonte_menu", "dobro")
        return self.LARGURAS_MENU.get(modo, 205)

    def _largura_texto_menu(self):
        # Espaco do nome dentro do item: lateral
        # menos margens (6+6), ponto e espacamento.
        tamanho = self._tamanho_fonte_menu()
        fonte = QFont(getattr(
            self, "fonte_menu_modelo", "") or
            "Sans Serif")
        fonte.setPixelSize(tamanho)
        ponto = QFontMetrics(fonte).horizontalAdvance(
            "●")
        return max(40, self._largura_menu()
                   - 10 - 16 - 7 - ponto)

    def aplicar_fonte_menu(self):
        """Aplica modo/modelo SO ao menu esquerdo de
        todas as telas, na hora, com repaint. Nao
        toca no corpo/restante. Nao persiste (quem
        escolhe persiste)."""
        tamanho = self._tamanho_fonte_menu()
        largura = self._largura_menu()
        familia = getattr(
            self, "fonte_menu_modelo", None) or getattr(
            self, "fonte_atual", "")
        for barra in getattr(self, "barras_laterais", []):
            try:
                barra.setFixedWidth(largura)
                barra.updateGeometry()
                barra.update()
            except Exception:
                pass
        largura_texto = self._largura_texto_menu()
        for item, _t, _d, _c in getattr(
                self, "botoes_menu", []):
            try:
                item.set_tamanho(
                    tamanho, familia=familia,
                    largura_texto=largura_texto)
            except Exception:
                pass
        # Cabecalho da lateral segue o menu, com teto.
        fam_limpa = str(familia or "").replace("'", "")
        for lbl in getattr(
                self, "labels_sidebar_nome", []):
            try:
                lbl.setStyleSheet(
                    "font-weight: bold; font-family: "
                    "'%s', sans-serif; font-size: %dpx;"
                    % (fam_limpa,
                       max(13, min(16, tamanho))))
            except Exception:
                pass
        for lbl in getattr(
                self, "labels_sidebar_nivel", []):
            try:
                lbl.setStyleSheet(
                    "color: #22c55e; font-family: "
                    "'%s', sans-serif; font-size: %dpx;"
                    % (fam_limpa,
                       max(10, min(12, tamanho - 3))))
            except Exception:
                pass
        try:
            self.atualizar_destaque_menu()
        except Exception:
            pass
        try:
            self.update()
        except Exception:
            pass
        return tamanho

    def _escolher_fonte_menu(self, modo, origem="aba"):
        modo = str(modo or "").strip().lower()
        if modo not in ("normal", "grande", "dobro"):
            return None
        self.fonte_menu = modo
        tamanho = self.aplicar_fonte_menu()
        self._persistir_fonte()
        self._atualizar_aba_aparencia()
        return tamanho

    def _persistir_fonte(self):
        # Fonte/tamanho mesclando com o arquivo atual:
        # escolher ja grava, fechar sem Salvar nao perde.
        try:
            dados = carregar_memoria()
        except Exception:
            dados = dict(getattr(self, "dados_memoria", {})
                         or {})
        # Corpo (chaves novas + espelho das antigas
        # pra volta de versao) e menu (modo+modelo),
        # cada um com a sua escolha.
        self.fonte_corpo = self.fonte_atual
        self.tamanho_corpo = int(self.tamanho_atual)
        dados["fonte_corpo"] = self.fonte_atual
        dados["tamanho_corpo"] = int(self.tamanho_atual)
        dados["fonte_padrao"] = self.fonte_atual
        dados["tamanho_fonte"] = int(self.tamanho_atual)
        dados["fonte_menu"] = getattr(
            self, "fonte_menu", "dobro")
        dados["fonte_menu_modelo"] = getattr(
            self, "fonte_menu_modelo", self.fonte_atual)
        dados["cor_entalho"] = getattr(
            self, "cor_entalho", "Preto")
        dados["visual"] = getattr(
            self, "visual", "Clássico")
        try:
            salvar_memoria(dados)
            self.dados_memoria = dados
            return True
        except Exception:
            return False

    def _escolher_fonte_menu_modelo(self, nome_fonte):
        # Modelo SO do menu (v7.7.7): nao toca no
        # corpo. Ausente volta ao padrao confessando.
        nome_fonte = str(nome_fonte or "").strip()
        if not self._fonte_existe(nome_fonte):
            padrao = self._fonte_padrao_sistema()
            self.fonte_menu_modelo = padrao
            self.aplicar_fonte_menu()
            self._persistir_fonte()
            self._atualizar_aba_aparencia()
            try:
                self.enviar_resposta_sistema(
                    "A fonte do menu %s não existe "
                    "neste PC, Senhor — voltei pra "
                    "padrão do sistema (%s). O corpo "
                    "não mexi."
                    % (nome_fonte or "?", padrao),
                    falar=False, manter_tela=True)
            except Exception:
                pass
            return False
        self.fonte_menu_modelo = nome_fonte
        self.aplicar_fonte_menu()
        self._persistir_fonte()
        self._atualizar_aba_aparencia()
        return True

    def _escolher_fonte_corpo(self, nome_fonte):
        return self._escolher_fonte(nome_fonte)

    def _escolher_fonte(self, nome_fonte):
        # Modelo SO do corpo/restante (v7.7.7; antes
        # valia pro painel todo E pro menu). Muda NA
        # HORA, so dos que existem no sistema;
        # ausente volta ao padrao confessando.
        nome_fonte = str(nome_fonte or "").strip()
        if not self._fonte_existe(nome_fonte):
            padrao = self._fonte_padrao_sistema()
            self.fonte_atual = padrao
            self._atualizar_botoes_fonte()
            try:
                self.aplicar_aparencia()
            except Exception:
                pass
            self._persistir_fonte()
            try:
                self.enviar_resposta_sistema(
                    "A fonte do corpo %s não existe "
                    "neste PC, Senhor — voltei pra "
                    "padrão do sistema (%s). O menu "
                    "não mexi."
                    % (nome_fonte or "?", padrao),
                    falar=False, manter_tela=True)
            except Exception:
                pass
            return False
        self.fonte_atual = nome_fonte
        self._atualizar_botoes_fonte()
        try:
            self.aplicar_aparencia()
        except Exception:
            pass
        self._persistir_fonte()
        return True

    def _escolher_tamanho_corpo(self, tamanho):
        return self._escolher_tamanho_fonte(tamanho)

    def _escolher_tamanho_fonte(self, tamanho):
        # Tamanho SO do corpo (v7.7.7): spin aplica
        # na hora e persiste (debounce na gravacao);
        # o menu nao acompanha mais.
        try:
            tamanho = max(10, min(20, int(tamanho)))
        except Exception:
            return
        self.tamanho_atual = tamanho
        spin = getattr(self, "spin_tamanho", None)
        if spin is not None and spin.value() != tamanho:
            spin.blockSignals(True)
            try:
                spin.setValue(tamanho)
            finally:
                spin.blockSignals(False)
        try:
            self.aplicar_aparencia()
        except Exception:
            pass
        timer = getattr(self, "_timer_persistir_fonte",
                        None)
        if timer is None:
            timer = QTimer(self)
            timer.setSingleShot(True)
            timer.timeout.connect(self._persistir_fonte)
            self._timer_persistir_fonte = timer
        timer.start(400)

    def _atualizar_botoes_fonte(self):
        for nome, btn in getattr(self, "botoes_fonte", {}).items():
            if nome == self.fonte_atual:
                btn.setStyleSheet("background-color: #263318; color: #a3e635; border: 1px solid #365314; border-radius: 6px; font-weight: bold; font-size: 12px; text-align: left; padding-left: 10px;")
            else:
                btn.setStyleSheet("background-color: #18191d; color: #f4f4f5; border: 1px solid #27272a; border-radius: 6px; font-size: 12px; text-align: left; padding-left: 10px;")
        self._atualizar_aba_aparencia()

    def aplicar_aparencia(self):
        if getattr(self, "moldura", None) is None:
            return
        # Aplica fonte e tamanho sem recriar a tela.
        # Antes, salvar chamava _construir_interface() de novo, o que
        # criava outra moldura por cima e apagava o chat.
        if self.visual == "Aurora":
            if not self.timer_aurora.isActive():
                self.timer_aurora.start(600)
        else:
            self.timer_aurora.stop()
        self._aplicar_stylesheet_moldura()
        # v7.4.5: pilula/painel sempre inteiros na area
        # util, com margem (nunca cortados no topo).
        self._reclamp_janela()
        # v7.7.7: corpo/restante apenas — a fonte do
        # menu NAO e reaplicada daqui (separada: mudar
        # o corpo nao mexe no menu).
        self._atualizar_botoes_fonte()

    def executar_acao_pc(self, tipo):
        # Verificar e leitura. Otimizar (v7.1.4) e o
        # catalogo fechado e medido de otimizar_pc.py:
        # sem sudo escondido, sem drop_caches fingindo
        # memoria livre, ganho real ou zero honesto.
        if tipo == "verificar":
            total, usado, livre = shutil.disk_usage("/")
            livre_gb = livre // (2**30)
            self.enviar_resposta_sistema(f"Verificacao feita: {livre_gb} GB livres em disco. Nada foi apagado.")
        elif tipo == "otimizar":
            try:
                import otimizar_pc as _otimizar
                texto = _otimizar.otimizar()["texto"]
            except Exception as exc:
                texto = ("Tropecei otimizando, Senhor "
                         "(%s) — não vou fingir ganho."
                         % exc)
            self.enviar_resposta_sistema(
                texto, falar=False)

    # Conversa com rolagem (v6.7.6): TODOS os baloes do dia
    # ficam na tela, na unica QScrollArea do app. Renderizacao
    # incremental: balao novo entra no fim sem recriar os
    # antigos (o "Pensando..." anima sem redesenhar tudo) e a
    # rolagem vai pro fim a cada mensagem nova.
    def _largura_max_balao(self):
        largura = 560
        try:
            pai = self.layout_chat.parentWidget()
            if pai is not None and pai.width() > 100:
                # Desconta margens + a barra de rolagem.
                largura = pai.width() - 36
        except Exception:
            pass
        return max(240, min(560, int(largura)))

    def _medir_balao(self, texto):
        """(largura, altura) do balao com quebra de linha de verdade.

        Correcao v6.6: antes o QLabel com wordWrap entrava no
        layout com alinhamento e sem largura maxima — o Qt calculava
        a altura pra uma largura maior que a da caixa e o texto
        longo era cortado no meio (print do Carlos: a confirmacao
        do agendamento parava em "...arquivos de"). Agora a largura
        e limitada a caixa e a altura vem do conteudo medido com
        QFontMetrics (padding 14px lados, 8px topo/fundo).
        """
        import re as _re
        texto_medida = _re.sub(r"([/_\-])",
                               lambda m: m.group(1) + "\u200b", texto or "")
        fonte = QFont()
        fonte.setPixelSize(int(self.tamanho_atual))
        metricas = QFontMetrics(fonte)
        largura_texto_max = self._largura_max_balao() - 28
        retangulo = metricas.boundingRect(
            QRect(0, 0, int(largura_texto_max), 100000),
            Qt.TextWordWrap | Qt.TextWrapAnywhere, texto_medida)
        largura = min(self._largura_max_balao(),
                      int(retangulo.width()) + 28)
        altura = int(retangulo.height()) + 16
        return max(60, largura), max(28, altura), texto_medida

    def _criar_widget_balao(self, entrada):
        texto, estilo, alinhamento = entrada
        largura, altura, texto_medida = self._medir_balao(texto)
        b = QLabel(texto_medida)
        b.setStyleSheet(estilo)
        b.setWordWrap(True)
        b.setFixedSize(int(largura), int(altura))
        linha = QHBoxLayout()
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(0)
        if alinhamento == Qt.AlignRight:
            linha.addStretch()
            linha.addWidget(b)
        else:
            linha.addWidget(b)
            linha.addStretch()
        return linha, b

    def _ao_mudar_curso_chat(self, _minimo, maximo):
        # O conteudo cresceu logo depois de mensagem nova:
        # mantem a rolagem colada no fim enquanto assenta.
        if _time.time() < getattr(self, "_chat_fim_ate", 0.0):
            try:
                self.area_rolagem_chat.verticalScrollBar().setValue(
                    int(maximo))
            except Exception:
                pass

    def _rolar_chat_pro_fim(self):
        # Mensagem nova: rola pro fim. O layout leva alguns
        # ciclos pra assentar a altura, entao tenta de novo e
        # o rangeChanged segura o fim nesse intervalo.
        self._chat_fim_ate = _time.time() + 1.0
        def _rolar():
            try:
                barra = self.area_rolagem_chat.verticalScrollBar()
                barra.setValue(barra.maximum())
            except Exception:
                pass
        for espera in (0, 50, 150):
            QTimer.singleShot(espera, _rolar)

    def _adicionar_balao_chat(self, balao, alinhamento):
        # Guarda no historico completo; nada e descartado.
        # v7.4.5: nenhum caminho exibe/persiste segredo.
        texto_balao = self._mascarar_texto_seguro(
            balao.text())
        estilo_balao = balao.styleSheet()
        quem = ("carlos" if alinhamento == Qt.AlignRight
                else "ultron")
        # Conversa diaria persistida (v7.3.3): grava no
        # arquivo de HOJE (mascarado, com teto) antes de
        # qualquer reinicio — e o que faz a conversa
        # sobreviver. Hora sai do fim do balao.
        if _conversa_diaria is not None:
            try:
                linhas = texto_balao.rsplit("\n", 1)
                hora = (linhas[1] if len(linhas) == 2
                        and len(linhas[1]) == 5
                        and linhas[1][2] == ":" else "")
                corpo = linhas[0] if hora else texto_balao
                _conversa_diaria.registrar(
                    quem, corpo, hora=hora)
            except Exception:
                pass
        # Conversa do dia pra reflexao noturna (v6.7.13):
        # local, com teto e sem documento; direita = Carlos.
        try:
            import reflexao as _reflexao
            _reflexao.registrar_conversa(quem, texto_balao)
        except Exception:
            pass
        balao.deleteLater()
        # Lendo ontem: mensagem nova de hoje NAO entra na
        # vista de ontem nem arranca ele da leitura — fica
        # guardada em hoje e o botao Hoje avisa com ponto.
        if getattr(self, "_dia_exibido_conversa",
                   date.today()) != getattr(
                       self, "_dia_atual_conversa",
                       date.today()):
            try:
                self.btn_conversa_hoje.setText("Hoje •")
            except Exception:
                pass
            return
        self.historico_chat.append(
            (texto_balao, estilo_balao, alinhamento))
        self._renderizar_chat()

    def _renderizar_chat(self):
        """Sincroniza os widgets com historico_chat sem recriar
        balao antigo: remove o que saiu (Pensando..., Limpar),
        atualiza o texto do que mudou e acrescenta o novo no
        fim, rolando pro fim quando chega mensagem nova."""
        widgets = getattr(self, "_balao_widgets", None)
        if widgets is None:
            widgets = self._balao_widgets = []
        historico = list(self.historico_chat)
        # Remove widgets de entradas que sairam do historico.
        restantes = []
        for entrada, linha, rotulo in widgets:
            if any(entrada is e for e in historico):
                restantes.append([entrada, linha, rotulo])
            else:
                while linha.count():
                    item = linha.takeAt(0)
                    if item.widget():
                        item.widget().deleteLater()
                self.layout_chat.removeItem(linha)
        widgets = restantes
        # Atualiza texto/estilo do que mudou (Pensando... anima).
        for registro in widgets:
            entrada = registro[0]
            atual = next(e for e in historico if e is entrada)
            if registro[2].text() != atual[0]:
                largura, altura, texto_medida = self._medir_balao(
                    atual[0])
                registro[2].setText(texto_medida)
                registro[2].setFixedSize(int(largura), int(altura))
        # Acrescenta as entradas novas, na ordem, antes do stretch.
        conhecidas = {id(r[0]) for r in widgets}
        novas = [e for e in historico if id(e) not in conhecidas]
        for entrada in novas:
            linha, rotulo = self._criar_widget_balao(entrada)
            # O ultimo item do layout e o stretch do fim.
            self.layout_chat.insertLayout(
                max(0, self.layout_chat.count() - 1), linha)
            widgets.append([entrada, linha, rotulo])
        self._balao_widgets = widgets
        if novas and not getattr(
                self, "_restaurando_conversa", False):
            self._rolar_chat_pro_fim()

    # ---------- Conversa nunca muda (v6.7.4) ----------
    def _mostrar_pensando(self):
        # HUD pensando + selo do provedor previsto (o
        # failover corrige pelo sinal provedor_usado).
        self._rota_ultima = None
        self._definir_presenca("pensando")
        try:
            self._atualizar_selo_cerebro(
                resolver_provedor(self)[0])
        except Exception:
            pass
        # Balao "Pensando…" animado enquanto o cerebro trabalha.
        # O Carlos nunca fica sem saber se o Ultron ouviu.
        self._respostas_pendentes = int(
            getattr(self, "_respostas_pendentes", 0)) + 1
        if getattr(self, "_pensando", None) is not None:
            return
        entrada = (
            "Pensando…",
            "background-color: #27272a; color: #a1a1aa; "
            "padding: 8px 14px; border-radius: 10px; "
            "font-size: %dpx; font-style: italic;"
            % self.tamanho_atual,
            Qt.AlignLeft)
        self.historico_chat.append(entrada)
        self._pensando = {"entrada": entrada,
                          "desde": _time.time(), "passo": 0}
        self._renderizar_chat()
        if self._timer_pensando is None:
            self._timer_pensando = QTimer(self)
            self._timer_pensando.timeout.connect(
                self._tick_pensando)
            self._timer_limite_pensando = QTimer(self)
            self._timer_limite_pensando.setSingleShot(True)
            self._timer_limite_pensando.timeout.connect(
                self._timeout_pensando)
        self._timer_pensando.start(500)
        self._timer_limite_pensando.start(
            int(float(self.limite_pensando_s) * 1000))

    def _tick_pensando(self):
        pensando = getattr(self, "_pensando", None)
        if pensando is None:
            return
        pensando["passo"] += 1
        pontos = "." * (1 + pensando["passo"] % 3)
        # v7.3.8: sem contagem de segundos. So pontinhos;
        # estourou o teto curto, confessa curto.
        texto = "Pensando" + pontos
        for i, entrada in enumerate(self.historico_chat):
            if entrada is pensando["entrada"]:
                nova = (texto, entrada[1], entrada[2])
                self.historico_chat[i] = nova
                pensando["entrada"] = nova
                break
        # Incremental: so o texto do balao muda, sem redesenhar
        # a conversa inteira a cada meio segundo.
        self._renderizar_chat()

    def _esconder_pensando(self):
        pensando = getattr(self, "_pensando", None)
        self._pensando = None
        for timer in (getattr(self, "_timer_pensando", None),
                      getattr(self, "_timer_limite_pensando", None)):
            try:
                if timer is not None:
                    timer.stop()
            except Exception:
                pass
        if pensando is not None:
            self.historico_chat = [
                e for e in self.historico_chat
                if e is not pensando["entrada"]]
            self._renderizar_chat()

    def _timeout_pensando(self):
        # Passou do limite: responde em personagem dizendo o
        # que houve. Silencio nunca. Se a resposta do cerebro
        # chegar atrasada, ela aparece mesmo assim.
        if getattr(self, "_pensando", None) is None:
            return
        limite = int(float(self.limite_pensando_s))
        self._respostas_pendentes = 0
        self._esconder_pensando()
        # Se quem espera e o celular, o aviso de trava
        # vai pra la tambem (a resposta atrasada, se
        # chegar, vai depois pelo turno do cerebro).
        for turno_espera in getattr(
                self, "_fila_cerebro_turnos", []):
            if turno_espera is not None:
                self._capturar_telegram(
                    "Minha cabeça tá lenta agora, Senhor. "
                    "Não executei nada disso; comando local conhecido eu faço.",
                    turno=turno_espera)
                break
        self.enviar_resposta_sistema(
            "Minha cabeça tá lenta agora, Senhor. "
            "Não executei nada disso; comando local conhecido eu faço.")

    def _thread_cerebro(self, texto):
        # Rede de seguranca final: excecao escapando da thread
        # do cerebro vira resposta em personagem, nunca silencio.
        try:
            self.chamar_ollama_inicio(texto)
        except Exception:
            try:
                self.worker.resposta_pronta.emit(
                    "Tropecei aqui dentro agora, Senhor. "
                    "Não executei nada disso; comando local conhecido eu faço.")
            except Exception:
                pass

    def enviar_resposta_sistema(self, texto, falar=True, manter_tela=False):
        self._presenca_falando(texto)
        # Respostas do sistema vao para a Conversa (chat principal),
        # com o tratamento formal quando ativado e a hora no balao.
        # Pedido vindo do Telegram nao rouba a tela do PC:
        # a resposta entra no historico e volta pro celular.
        if getattr(self, "_turno_atual", None) is None \
                and not manter_tela:
            self.trocar_tela(8, "Conversa")
        # Resposta direta e de hoje: se ele estava lendo
        # ontem, volta pra hoje pra ver a resposta (ontem
        # continua guardado no botao).
        if getattr(self, "_dia_exibido_conversa",
                   date.today()) != getattr(
                       self, "_dia_atual_conversa",
                       date.today()):
            self._mostrar_dia_conversa(
                self._dia_atual_conversa)
            try:
                self.btn_conversa_hoje.setText("Hoje")
            except Exception:
                pass
        texto = self._mascarar_texto_seguro(
            formatar_com_tratamento(texto))
        # Conversa Muse<->Ultron (v7.9.4): resposta
        # comeca 'ULTRON:', sem vocativo Senhor.
        _turno_muse = getattr(self, "_turno_atual",
                              None) or {}
        if _turno_muse.get("conversa_muse") or \
                getattr(self, "_conversa_muse_local",
                        False):
            try:
                import conversa_muse as _cm_resp
                texto = _cm_resp.para_ultron(texto)
            except Exception:
                pass
        self._anotar_pedido_segredo(texto)
        self._capturar_telegram(texto)
        balao = QLabel(self._com_hora(texto))
        _tons = self._tons_tema()
        balao.setStyleSheet(f"background-color: {_tons['fundo']}; color: {_tons['claro']}; padding: 8px 14px; border-radius: 10px; font-size: {self.tamanho_atual}px;")
        balao.setWordWrap(True)
        self._adicionar_balao_chat(balao, Qt.AlignLeft)
        # Voz (v6.9.7): resposta falada se ele ligou.
        # Progresso repetido chama com falar=False.
        if falar:
            self._falar_texto(texto)

    def tentar_recolher(self):
        if self.moldura.underMouse():
            self.timer_recolher.stop()
        else:
            self.timer_recolher.start(self.tempo_fechar_ms)

    def salvar_configuracoes_aparencia(self, fonte=None, tamanho=None):
        # A fonte já vem dos botões (_escolher_fonte) ou da aba
        # Aparência da tela de Configurações. Sem argumentos, usa o
        # spin antigo quando ele existir (compatibilidade).
        if fonte:
            self.fonte_atual = fonte
        if tamanho is not None:
            try:
                self.tamanho_atual = int(tamanho)
            except Exception:
                pass
        else:
            spin = getattr(self, "spin_tamanho", None)
            if spin is not None:
                try:
                    self.tamanho_atual = spin.value()
                except Exception:
                    pass
        # v6.9.4: mescla com o arquivo atual e regrava
        # visual/cor junto — salvar fonte nunca apaga o
        # Aurora escolhido.
        try:
            dados = carregar_memoria()
        except Exception:
            dados = dict(self.dados_memoria)
        # v7.7.7: corpo e menu gravados separados
        # (salvar um nunca sobrescreve o outro).
        self.fonte_corpo = self.fonte_atual
        self.tamanho_corpo = int(self.tamanho_atual)
        dados["fonte_corpo"] = self.fonte_atual
        dados["tamanho_corpo"] = int(self.tamanho_atual)
        dados["fonte_padrao"] = self.fonte_atual
        dados["tamanho_fonte"] = int(self.tamanho_atual)
        dados["fonte_menu"] = getattr(
            self, "fonte_menu", "dobro")
        dados["fonte_menu_modelo"] = getattr(
            self, "fonte_menu_modelo", self.fonte_atual)
        dados["cor_entalho"] = self.cor_entalho
        dados["visual"] = self.visual
        salvar_memoria(dados)
        self.dados_memoria = dados
        self.aplicar_aparencia()
        self.enviar_resposta_sistema(
            "Aparência confirmada, Senhor (já estava "
            "valendo): corpo %s, %dpx; menu %s, %s. "
            "O chat continua aqui."
            % (self.fonte_atual, self.tamanho_atual,
               getattr(self, "fonte_menu_modelo", "?"),
               getattr(self, "fonte_menu", "dobro")))


    # ---------- Servicos ao abrir (webcam + Modo Vivo) ----------
    def _iniciar_servicos(self):
        # Abertura normal: liga ja. Vindo de reinicio com o pai
        # ainda vivo: adia com QTimer (janela nao trava) ate o
        # pai sair, no maximo 15 s — depois liga mesmo assim.
        pid_pai = None
        try:
            if modulo_reiniciar is not None:
                pid_pai = modulo_reiniciar.pid_pai_do_reinicio()
                if pid_pai is not None and not \
                        modulo_reiniciar.processo_vivo(pid_pai):
                    pid_pai = None
        except Exception:
            pid_pai = None
        if pid_pai is None:
            self._ligar_servicos_agora()
            return
        self._pid_pai_reinicio = pid_pai
        self._servicos_espera_desde = _time.time()
        self._timer_servicos = QTimer(self)
        self._timer_servicos.timeout.connect(
            self._tentar_ligar_servicos)
        self._timer_servicos.start(200)

    def _tentar_ligar_servicos(self):
        try:
            pai_vivo = modulo_reiniciar is not None and \
                modulo_reiniciar.processo_vivo(
                    getattr(self, "_pid_pai_reinicio", None))
        except Exception:
            pai_vivo = False
        esperou = _time.time() - float(
            getattr(self, "_servicos_espera_desde", 0) or 0)
        if pai_vivo and esperou < 15:
            return
        if self._timer_servicos is not None:
            self._timer_servicos.stop()
            self._timer_servicos = None
        self._ligar_servicos_agora()
        # Interface ja existe neste caminho: entrega os avisos
        # que os servicos enfileiraram ao ligar.
        if getattr(self, "historico_chat", None):
            for aviso in getattr(self, "_fila_avisos_webcam", []):
                self.adicionar_mensagem_ultron(aviso)
            self._fila_avisos_webcam = []
            for evento in getattr(self, "_fila_modo_vivo", []):
                self._ao_evento_modo_vivo_ui(evento)
            self._fila_modo_vivo = []

    def _ligar_servicos_agora(self):
        if getattr(self, "_servicos_iniciados", False):
            return
        self._servicos_iniciados = True
        # Webcam (v6.5): gravador + agendador compartilhados com
        # a tela Habilidades e com o chat.
        self._iniciar_webcam()
        # Modo Vivo (v6.7): morador autonomo. A thread comeca
        # percebendo; a primeira acao espera a carencia e o
        # aviso de boas-vindas vai pra Conversa.
        self._iniciar_modo_vivo()
        # Bot do Telegram (v6.9.5): religa so se o
        # interruptor salvo estiver ligado e houver
        # token; nunca liga por conta propria.
        self._iniciar_telegram()
        # Porta direta Muse (v7.17.9): so abre se
        # o PC ja estiver na tailnet; fora dela,
        # nao escuta nada. Thread, olhos intocados.
        def _porta_muse_boot():
            try:
                import conecta_tudo as _ct_boot
                _versao_boot = ""
                try:
                    import atualizador as _at_boot
                    _versao_boot = \
                        _at_boot.versao_atual()
                except Exception:
                    pass
                _ct_boot.abrir_porta_muse(
                    versao=_versao_boot)
            except Exception:
                pass
        threading.Thread(
            target=_porta_muse_boot, daemon=True,
            name="ultron-porta-muse-boot").start()
        # Upload GitHub diario (v7.8.4): relogio
        # leve de 1 min; a decisao (ligado/9h/ja
        # subiu/dormindo) mora em upload_github e
        # o envio roda em thread, sem tocar olhos.
        try:
            self._github_diario_desde = _time.time()
            self._timer_upload_diario = QTimer(self)
            self._timer_upload_diario.timeout.connect(
                self._tick_upload_diario)
            self._timer_upload_diario.start(60000)
        except Exception:
            pass
        # Sensores da casa (v7.2.2): servidor HTTP local do
        # ESP32 + relogio de repeticao/sumiu. So ouve se o
        # interruptor da tela Casa > Sensores estiver ligado.
        self._iniciar_sensores()
        # v7.16.1: fila de auto-melhoria (turbo/
        # leve, teto 80% RAM/CPU, recua com o
        # Senhor ativo, dorme pausa) + fatos
        # centrais semeados editaveis.
        try:
            import identidade_local as _id_ini
            _id_ini.semear_memoria()
        except Exception:
            pass
        try:
            import modo_recursos as _mr_ini
            _mr_ini.obter_trabalhador(
                registrar=lambda a, t, motivo="":
                self._registrar_diario_tema(
                    a, t, motivo=motivo),
                esta_dormindo=lambda: bool(
                    getattr(self, "_dormindo",
                            False))).iniciar()
        except Exception:
            pass
        # Restauracao pos-reinicio (v6.7.8), ja com o pai fora.
        self._restaurar_estado_reinicio()

    # ---------- Webcam: gravar/agendar (v6.5) ----------
    def _iniciar_webcam(self):
        try:
            import webcam_gravacao
            gravador = webcam_gravacao.obter_gravador()
            agendador = webcam_gravacao.obter_agendador()
        except Exception:
            return
        gravador.adicionar_ouvinte(self._ao_evento_webcam)
        agendador.adicionar_ouvinte(self._ao_evento_webcam)
        for aviso in agendador.avisos_ao_abrir:
            self._fila_avisos_webcam.append(aviso)
        # Limpeza automatica ao abrir (v6.6): so gravacoes do
        # Ultron (ultron-webcam-*/ultron-vigia-*/ultron-rosto-*)
        # mais velhas que a retencao, na pasta atual.
        try:
            limpeza = webcam_gravacao.limpar_gravacoes_antigas()
            if limpeza.get("apagados"):
                self._fila_avisos_webcam.append(
                    "Limpeza automática: apaguei %d gravação(ões) "
                    "do Ultron com mais de %d dia(s) em %s."
                    % (limpeza["apagados"], limpeza["dias"],
                       limpeza["pasta"]))
        except Exception:
            pass
        # Fila do Drive sobrevive a reinicio: retoma se ligado.
        try:
            import drive_envio
            drive_envio.iniciar_worker()
        except Exception:
            pass
        # Modo vigia MANUAL (v6.7.8): nunca religa sozinho.
        # Se estava ligado, retomar devolve o aviso (guardado
        # pra restauracao anunciar uma vez so) e desliga a
        # marca salva.
        self._aviso_vigia_retomar = ""
        try:
            import vigia as modulo_vigia
            servico_vigia = modulo_vigia.obter_vigia()
            servico_vigia.adicionar_ouvinte(self._ao_evento_vigia)
            _ok, mensagem = servico_vigia.retomar_se_estava_ligado()
            if mensagem:
                self._aviso_vigia_retomar = mensagem
        except Exception:
            pass

    def _registrar_diario_vigia(self, evento):
        # Diario silencioso (conhecido) e registro do
        # desconhecido, sem conversa duplicada.
        texto = evento.get("texto_diario")
        if not texto:
            return
        try:
            import modo_vivo as _mv
            servico = _mv.obter_modo_vivo(janela=self)
            servico.motor.registrar(
                "vigia_rosto",
                texto[:200],
                motivo="Modo Vigia",
                resultado=evento.get("melhorada")
                or evento.get("arquivo") or "",
                origem="vigia")
        except Exception:
            pass

    # ---------- Sensores da casa: ESP32 (v7.2.2) ----------
    def _iniciar_sensores(self):
        try:
            import sensores_casa as _sensores
            servico = _sensores.obter_servico(
                avisar=self._avisar_sensor,
                diario=self._registrar_diario_sensor)
            self.servico_sensores = servico
            servico.iniciar()
            # Relogio leve: repete aberto alem do limite e
            # percebe sensor que parou de responder.
            self._timer_sensores = QTimer(self)
            self._timer_sensores.timeout.connect(
                self._tick_sensores)
            self._timer_sensores.start(15000)
        except Exception:
            self.servico_sensores = None

    def _tick_sensores(self):
        try:
            servico = getattr(self, "servico_sensores", None)
            if servico is not None:
                servico.tick()
        except Exception:
            pass

    def _avisar_sensor(self, texto, nivel="normal",
                       canais=("conversa",)):
        # Thread do servidor/timer: Conversa so por sinal;
        # Telegram pela via de sempre (urgente fura a
        # madrugada so no critico).
        try:
            if "conversa" in canais:
                self.worker.aviso_webcam.emit(texto)
            if "telegram" in canais:
                self._avisar_telegram(
                    texto, urgente=(nivel == "critico"))
        except Exception:
            pass

    def _registrar_diario_sensor(self, texto):
        # Diario honesto, sem token nunca (o motor nem passa).
        try:
            self._motor_vivo().registrar(
                "sensor_casa", texto[:200],
                motivo="sensor ESP32 da casa",
                origem="sensores")
        except Exception:
            pass

    def _ao_evento_vigia(self, evento):
        # Thread do vigia: diario aqui (arquivo, com trava do
        # motor); tela/chat so por sinal, na thread da UI.
        try:
            tipo = evento.get("tipo")
            if tipo == "vigia_rosto_conhecido":
                # Conhecido: sem foto, sem alerta. So diario.
                self._registrar_diario_vigia(evento)
                # Sinal pros sensores (v7.2.2): abertura do
                # portao logo depois de rosto conhecido e
                # chegada, nao alarme.
                try:
                    import sensores_casa as _sens_ctx
                    _sens_ctx.registrar_contexto(
                        "rosto_conhecido")
                except Exception:
                    pass
                # Chegada por sinais (v7.1.8): rosto
                # conhecido + celular dele no Wi-Fi +
                # horario = cena "Cheguei" (so se ele
                # configurou o nome do celular na tela
                # Casa; cooldown de 2 h pra nao repetir).
                self._avaliar_chegada_sinais(
                    evento.get("nome") or "")
            elif tipo == "vigia_rosto" and evento.get("texto"):
                # Classifica antes de alertar (v7.1.8):
                # conhecido/ruido/animal nao alertam;
                # desconhecido alerta — o primeiro na hora
                # (urgente, fura a madrugada), os seguintes
                # da janela viram UM resumo no Telegram em
                # vez de spam (casa_ha.AgrupadorAlertas).
                try:
                    import casa_ha as _casa_vigia
                    classe = _casa_vigia.classificar_movimento({
                        "rosto_nome": evento.get("nome") or "",
                        "area_pct": evento.get("area_pct") or 5,
                        "duracao_s": evento.get("duracao_s")
                        or 2})
                except Exception:
                    classe = {"classe": "desconhecido",
                              "alertar": True}
                self._registrar_diario_vigia(evento)
                if not classe.get("alertar"):
                    pass
                else:
                    # Sinal pros sensores (v7.2.2): se o
                    # portao abrir logo depois, o aviso sai
                    # mais serio. (RuView um dia entra igual.)
                    try:
                        import sensores_casa as _sens_ctx2
                        _sens_ctx2.registrar_contexto(
                            "vigia_desconhecido")
                    except Exception:
                        pass
                    self.worker.aviso_webcam.emit(
                        evento["texto"])
                    agrupador = getattr(
                        self, "_agrupador_casa", None)
                    if agrupador is None:
                        import casa_ha as _casa_ag
                        agrupador = self._agrupador_casa = \
                            _casa_ag.AgrupadorAlertas(
                                _casa_ag.carregar_config().get(
                                    "resumo_telegram_min")
                                or 30)
                        self._ultimo_alerta_casa = 0.0
                    agora_ts = _time.time()
                    janela_s = agrupador.janela_s
                    if agora_ts - getattr(
                            self, "_ultimo_alerta_casa",
                            0.0) >= janela_s:
                        self._ultimo_alerta_casa = agora_ts
                        self._avisar_telegram(
                            evento["texto"], urgente=True)
                    else:
                        agrupador.adicionar(evento["texto"])
                        # Resumo unico quando a janela
                        # vencer (checagem leve por timer
                        # da UI via sinal v718).
                        self.worker.acao_v718.emit(
                            {"tipo": "casa_resumo_agendar"})
            elif tipo == "vigia_erro" and evento.get("erro"):
                self.worker.aviso_webcam.emit(evento["erro"])
            self.worker.estado_vigia.emit()
        except Exception:
            pass

    def _ao_evento_webcam(self, evento):
        # Roda na thread do gravador/agendador: so traduz e emite o
        # sinal; quem escreve no chat e _receber_aviso_webcam.
        try:
            tipo = evento.get("tipo")
            texto = None
            if tipo == "iniciado":
                if not str(evento.get("rotulo", "")).startswith(
                        "agendamento"):
                    texto = ("● Gravando a webcam (só vídeo). "
                             "Arquivo: %s — diz 'para de gravar' "
                             "para encerrar."
                             % (evento.get("caminho_atual") or ""))
            elif tipo == "segmento":
                texto = ("Arquivo de 1h da webcam fechado; gravando "
                         "o próximo: %s"
                         % (evento.get("caminho_atual") or ""))
            elif tipo == "parado":
                arquivos = evento.get("arquivos") or []
                if len(arquivos) == 1:
                    texto = "Gravação da webcam salva em %s" % arquivos[0]
                elif arquivos:
                    nomes = [os.path.basename(a) for a in arquivos]
                    texto = ("Gravação da webcam salva: %d arquivos "
                             "em %s (%s)."
                             % (len(arquivos), evento.get("pasta", ""),
                                ", ".join(nomes)))
                if texto and evento.get("erro"):
                    texto += " Parou por erro: %s" % evento["erro"]
                elif not texto and evento.get("erro"):
                    texto = evento["erro"]
            elif tipo == "aprendizado_reinicio":
                texto = evento.get("texto")
            elif tipo == "erro":
                texto = evento.get("erro")
            elif tipo in ("agendamento_iniciado", "agendamento_pulou",
                          "agendamento_erro", "agendamento_vencido"):
                texto = evento.get("mensagem")
            elif tipo in ("agendamento_criado",
                          "agendamento_cancelado"):
                # Criado/cancelado pelo chat ja teve resposta; pela
                # tela, avisa no chat tambem.
                ag = evento.get("agendamento") or {}
                if ag.get("origem") == "tela":
                    texto = evento.get("mensagem")
            if texto:
                self.worker.aviso_webcam.emit(texto)
        except Exception:
            pass

    def _receber_aviso_webcam(self, texto):
        if getattr(self, "historico_chat", None):
            self.enviar_resposta_sistema(texto)
        else:
            self._fila_avisos_webcam.append(texto)

    # ---------- Modo Vivo (v6.7) ----------
    def _iniciar_modo_vivo(self):
        try:
            import modo_vivo
            servico = modo_vivo.obter_modo_vivo(janela=self)
            servico.adicionar_ouvinte(self._ao_evento_modo_vivo)
            if servico.estado.get("ligado"):
                servico.iniciar()
            if servico.estado.get("dormindo"):
                # Restart/update dormindo volta
                # dormindo (v7.6.8): olhos fechados,
                # pilula dormindo, papel escondido.
                self._dormindo = True
                self._atualizar_pausa_papel()
                self._atualizar_pilula()
            else:
                # Acordado: olhos religam sozinhos.
                servico.garantir_olhos()
        except Exception:
            pass
        try:
            import persistencia as _persist_inicio
            for _evento in \
                    _persist_inicio.consumir_eventos():
                self.adicionar_mensagem_ultron(
                    _persist_inicio.texto_evento(
                        _evento), falar=False)
                self._registrar_diario_tema(
                    "persistencia",
                    _persist_inicio.texto_evento(
                        _evento),
                    motivo="nunca desaprende: backup "
                           "anterior ou perda confessada")
        except Exception:
            pass
        self._iniciar_clipboard_inteligente()

    def _iniciar_clipboard_inteligente(self):
        # Clipboard inteligente (v6.9.1): QClipboard com
        # signal dataChanged (sem polling). O nucleo
        # (percepcao_tela) decide oferta/segredo/anti-
        # spam; aqui so entrega o texto e marca o que o
        # proprio Ultron copiou, pra nao oferecer de volta.
        if getattr(self, "_clipboard_ligado", False):
            return
        try:
            from PyQt5.QtWidgets import QApplication
            clipboard = QApplication.clipboard()
            if clipboard is None:
                return
            self._clipboard_ligado = True
            self._ultimo_texto_ultron = ""
            clipboard.dataChanged.connect(
                self._ao_mudar_clipboard)
        except Exception:
            pass

    def _ao_mudar_clipboard(self):
        try:
            from PyQt5.QtWidgets import QApplication
            clipboard = QApplication.clipboard()
            mime = clipboard.mimeData() \
                if clipboard is not None else None
            if mime is None or not mime.hasText():
                return
            texto = mime.text() or ""
            # Copiado de dentro do proprio Ultron (a
            # Conversa dele em foco): nao oferece de volta.
            origem_ultron = bool(
                texto and texto.strip() == getattr(
                    self, "_ultimo_texto_ultron", "").strip())
            if not origem_ultron:
                # Foco dentro da janela do Ultron = copiou
                # da Conversa dele; nao oferece de volta.
                try:
                    foco = QApplication.focusWidget()
                    # So com a janela do Ultron ATIVA: copiar
                    # do navegador nao pode parecer copia de
                    # dentro dele pelo foco antigo.
                    origem_ultron = bool(
                        foco is not None
                        and self.isActiveWindow()
                        and self.isAncestorOf(foco))
                except Exception:
                    pass
            import modo_vivo
            modo_vivo.obter_modo_vivo(
                janela=self).oferecer_clipboard(
                    texto, origem_ultron=origem_ultron)
        except Exception:
            pass

    def _ao_evento_modo_vivo(self, evento):
        # Thread de vida: so emite sinal; tela/chat na UI.
        try:
            self.worker.evento_modo_vivo.emit(evento)
        except Exception:
            pass

    def adicionar_mensagem_ultron(self, texto, falar=True):
        texto = self._mascarar_texto_seguro(texto)
        self._anotar_pedido_segredo(texto)
        self._capturar_telegram(texto)
        self._presenca_falando(texto)
        # Mensagem autonoma do Ultron na Conversa: entra no
        # historico do chat com horario, SEM roubar a tela
        # (diferente de enviar_resposta_sistema, que troca pra
        # Conversa). Ele ve quando abrir a Conversa.
        balao = QLabel(self._com_hora(texto))
        _tons = self._tons_tema()
        balao.setStyleSheet(
            f"background-color: {_tons['fundo']}; "
            f"color: {_tons['claro']}; "
            f"padding: 8px 14px; border-radius: 10px; "
            f"font-size: {self.tamanho_atual}px;")
        balao.setWordWrap(True)
        self._adicionar_balao_chat(balao, Qt.AlignLeft)
        # v7.3.6: aviso autonomo fala frase curta (com
        # portao dormindo/discreto/madrugada).
        if falar:
            self._falar_texto(texto, aviso=True)

    def _ao_evento_modo_vivo_ui(self, evento):
        if not getattr(self, "historico_chat", None):
            self._fila_modo_vivo.append(evento)
            return
        try:
            tipo = evento.get("tipo")
            mensagem = evento.get("mensagem")
            if tipo == "atualizacao_correio":
                # Zip pelo correio instalado (toggle
                # ligado): avisa e reinicia pelo caminho
                # robusto, igual a automatica da Downloads.
                if mensagem:
                    self.adicionar_mensagem_ultron(mensagem)
                try:
                    self.reiniciar_ultron(
                        origem="atualizacao_correio")
                except Exception:
                    pass
            elif tipo == "proposta_instalacao" and mensagem:
                # Proposta suave (v6.8.4): "sim, instala"
                # instala, "nao" recusa sem insistir, outra
                # mensagem segue normal (nunca engolida).
                if not getattr(self, "acao_pendente", None):
                    self.acao_pendente = {
                        "tipo": "instalar_pacote",
                        "pacotes": evento.get("pacotes") or [],
                        "precisa_confirmar": True,
                        "suave": True, "proposta": True}
                self.adicionar_mensagem_ultron(mensagem)
            elif tipo == "ciclo" and mensagem:
                self.adicionar_mensagem_ultron(mensagem)
            elif tipo == "atualizacao_pc_automatica" \
                    and mensagem:
                # Vigia automatica (v7.1.9): resultado
                # conferido na Conversa + aviso no
                # celular (nao urgente; madrugada espera
                # a manha pela regra do telegram_bot).
                self._atualizacao_pc_rodando = False
                self._ultimo_progresso_pc = ""
                self.adicionar_mensagem_ultron(mensagem)
                self._avisar_telegram(
                    "Atualização do PC, Senhor: "
                    + mensagem, urgente=False)
            elif tipo == "telegram_aviso" and mensagem:
                # v7.3.6: entrou/saiu do quarto tambem
                # chega como tipo conversa (canais do
                # presenca_casa); mapa/desconhecido seguem
                # so Telegram. Foto so de desconhecido.
                foto = evento.get("foto") or ""
                if foto:
                    self._avisar_telegram_foto(
                        foto, mensagem,
                        urgente=bool(evento.get("urgente")))
                else:
                    self._avisar_telegram(
                        mensagem,
                        urgente=bool(evento.get("urgente")))
            elif tipo == "conversa" and mensagem:
                # Briefing da manha (v6.9.7) e falado se a
                # voz estiver ligada; comentario autonomo
                # comum continua so escrito, sem acordar
                # ninguem falando sozinho.
                self.adicionar_mensagem_ultron(mensagem)
            if mensagem:
                # Comentario curto na pilula por 2 minutos.
                import time as _t
                curto = mensagem.split(".")[0]
                if len(curto) > 34:
                    curto = curto[:33] + "…"
                self._pilula_vivo_texto = "● " + curto
                self._pilula_vivo_ate = _t.time() + 120
                self._atualizar_pilula()
            expressao = evento.get("expressao")
            humor_evento = evento.get("humor")
            for avatar in getattr(self, "avatares", []):
                try:
                    if humor_evento and hasattr(
                            avatar, "set_humor"):
                        # Expressao + cor conforme humor/
                        # energia (v6.7.11).
                        avatar.set_humor(
                            humor_evento,
                            evento.get("energia"))
                    elif expressao:
                        avatar.set_expressao(expressao)
                    avatar.registrar_atividade()
                except Exception:
                    pass
            if evento.get("tipo") in ("percepcao", "ciclo",
                                      "estado"):
                self._atualizar_pilula()
        except Exception:
            pass


    # ---------- Bot do Telegram (v6.9.5) ----------
    def _iniciar_telegram(self):
        try:
            import telegram_bot as _tg
            servico = _tg.obter_servico(
                ao_receber_mensagem=lambda texto,
                contexto=None:
                    self.worker.telegram_mensagem.emit(
                        texto, contexto or {}),
                ao_evento=lambda evento:
                    self.worker.telegram_evento.emit(evento))
            self.servico_telegram = servico
            servico.iniciar_se_ligado()
        except Exception:
            self.servico_telegram = None

    def _avisar_telegram(self, texto, urgente=False):
        """Aviso importante pro celular, em thread (a
        rede nao trava vigia/tela). Interruptor, pareamento
        e madrugada sao regra do telegram_bot."""
        servico = getattr(self, "servico_telegram", None)
        if servico is None or not texto:
            return
        def _rodar():
            try:
                servico.enviar_aviso(texto, urgente=urgente)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _avisar_telegram_foto(self, caminho_foto, legenda,
                              urgente=False):
        """Foto de aviso (desconhecido) so pro Telegram
        pareado, em thread."""
        servico = getattr(self, "servico_telegram", None)
        if servico is None or not caminho_foto:
            if legenda:
                self._avisar_telegram(legenda,
                                      urgente=urgente)
            return
        def _rodar_foto():
            try:
                servico.enviar_foto_aviso(
                    caminho_foto, legenda, urgente=urgente)
            except Exception:
                pass
        threading.Thread(target=_rodar_foto,
                         daemon=True).start()

    def _responder_telegram_apos_atualizacao(
            self, texto, tentativas=0):
        """Confirmacao pos-autoatualizacao pro celular
        (v7.1.2): o pedido "se atualize" veio do
        Telegram, a resposta volta pra la (enviar_
        resposta: ele pediu, vai mesmo de madrugada).
        Logo apos o reinicio os servicos podem ainda
        estar esperando o processo pai sair: tenta de
        novo por ate ~15 s, sem spam (uma vez so)."""
        servico = getattr(self, "servico_telegram", None)
        if servico is None:
            if tentativas < 15:
                QTimer.singleShot(
                    1000,
                    lambda: self
                    ._responder_telegram_apos_atualizacao(
                        texto, tentativas + 1))
            return
        estado = getattr(servico, "estado", None) or {}
        if not estado.get("ligado") \
                or estado.get("chat_id") is None:
            return

        def _rodar():
            try:
                servico.enviar_resposta(texto)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_mensagem_telegram(self, texto, contexto=None):
        # Thread da tela: entra como se fosse digitada na
        # Conversa (mesmos comandos/cerebro), sem apagar
        # o que ele estiver digitando no PC. Contexto do
        # reply (v7.4.6) viaja junto.
        if getattr(self, "historico_chat", None) is None:
            self._fila_telegram.append(
                (texto, contexto or {}))
            return
        self.enviar_mensagem(
            origem="telegram", texto_direto=texto,
            contexto=contexto or {})


    # ---------- laboratorio Wi-Fi dele (v7.11.8) --
    def _lab_registrar(self, titulo, resultado):
        try:
            import laboratorio_wifi as _lab
            sessao = getattr(
                self, "_sessao_lab_wifi", None)
            senha = sessao.senha if sessao else ""
            self._registrar_diario_tema(
                "lab_wifi",
                _lab.sanitizar(titulo, senha)[:200],
                motivo=_lab.sanitizar(
                    resultado, senha)[:200])
        except Exception:
            pass

    def _lab_emitir(self, texto, prova=None):
        evento = {"tipo": "lab_wifi_texto",
                  "texto": texto,
                  "turno": getattr(
                      self, "_turno_atual", None)}
        if prova:
            evento["prova"] = prova
        try:
            self.worker.acao_v718.emit(evento)
        except Exception:
            pass

    def _lab_thread(self, funcao):
        threading.Thread(
            target=funcao, daemon=True).start()

    def _atender_lab_wifi(self, texto, origem,
                          pedido):
        """Fluxo dele: escaneia -> qual e dele ->
        credencial dele/salva/padrao -> uma
        tentativa -> prova so tela local -> sai ->
        fechar -> retestar. Senha nunca em texto,
        Diario, Telegram, correio ou voz."""
        import laboratorio_wifi as _lab
        sessao = getattr(
            self, "_sessao_lab_wifi", None)
        if pedido and pedido.get(
                "tipo") == "lab_recusa":
            self.enviar_resposta_sistema(
                _lab.texto_recusa(
                    pedido.get("motivo") or ""),
                falar=False)
            return True
        if pedido and pedido.get(
                "tipo") == "lab_escanear":
            sessao = _lab.SessaoLab()
            self._sessao_lab_wifi = sessao
            sessao.etapa = "escaneando"
            self.enviar_resposta_sistema(
                "Escaneando as redes ao alcance, "
                "Senhor — só leitura do que o PC "
                "enxerga, sem testar nada ainda.",
                falar=False)

            def _escanear(sessao=sessao):
                try:
                    sessao.redes = _lab.escanear()
                except Exception:
                    sessao.redes = []
                sessao.etapa = "escolher"
                self._lab_emitir(
                    _lab.texto_lista(sessao.redes))
            self._lab_thread(_escanear)
            return True
        if sessao is None or sessao.etapa in (
                "inicio", "fim", "escaneando",
                "testando", "retestando"):
            return False
        if _lab.eh_cancelamento(texto):
            sessao.limpar_senha()
            sessao.etapa = "fim"
            self._sessao_lab_wifi = None
            self.enviar_resposta_sistema(
                "Laboratório cancelado, Senhor — "
                "não testei nada e apaguei a "
                "credencial da memória.",
                falar=False)
            return True
        if sessao.etapa == "escolher":
            alvo = _lab.escolher(texto, sessao.redes)
            if alvo is None:
                self.enviar_resposta_sistema(
                    "Não achei essa na lista, "
                    "Senhor. Me diz o número ou o "
                    "nome exato da sua rede/"
                    "autorizada, ou “cancela”.",
                    falar=False)
                return True
            sessao.alvo = alvo
            if not _lab.eh_autorizacao(texto):
                sessao.etapa = "autorizar"
                self.enviar_resposta_sistema(
                    "A %s é sua ou autorizada, "
                    "Senhor? Sem esse sim eu não "
                    "testo rede nenhuma." % (
                        alvo["ssid"]),
                    falar=False)
                return True
            sessao.etapa = "credencial"
            return self._lab_credencial(origem)
        if sessao.etapa == "autorizar":
            if not _lab.eh_autorizacao(texto):
                self.enviar_resposta_sistema(
                    "Sem confirmar que é sua/"
                    "autorizada eu não testo, "
                    "Senhor. Diz “é minha” ou "
                    "“cancela”.", falar=False)
                return True
            sessao.etapa = "credencial"
            return self._lab_credencial(origem)
        if sessao.etapa == "credencial":
            if origem == "telegram":
                self.enviar_resposta_sistema(
                    "A credencial eu só pego na "
                    "tela do PC, Senhor — nunca "
                    "pelo Telegram. Lá, diz "
                    "“pronto” que eu abro a "
                    "caixinha local.", falar=False)
                return True
            return self._lab_credencial(origem)
        if sessao.etapa == "confirmar":
            if not _lab.eh_confirmacao(texto):
                self.enviar_resposta_sistema(
                    "Sem seu sim eu não testo, "
                    "Senhor. Diz “sim” pra uma "
                    "tentativa só, ou “cancela”.",
                    falar=False)
                return True
            sessao.etapa = "testando"
            sessao.tentativas += 1
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. Uma "
                "tentativa só na %s, conferindo "
                "e saindo em seguida…" % (
                    sessao.alvo["ssid"]),
                falar=False)

            def _testar(sessao=sessao):
                try:
                    resultado = _lab.testar_entrada(
                        sessao.alvo, sessao.senha,
                        sessao.fonte,
                        registrar=self._lab_registrar)
                except Exception:
                    resultado = {
                        "entrou": False, "prova": "",
                        "maneira": "",
                        "texto": "Tropecei no teste, "
                                 "Senhor — não juro "
                                 "que entrei."}
                prova = None
                if resultado.get("entrou") and \
                        resultado.get("prova"):
                    prova = {
                        "ssid": sessao.alvo["ssid"],
                        "senha": resultado["prova"]}
                texto_saida = resultado.get(
                    "texto") or ""
                if resultado.get("entrou"):
                    sessao.maneira = resultado.get(
                        "maneira") or ""
                    sessao.etapa = "fechar"
                    texto_saida += "\n" + \
                        _lab.como_fechar(
                            sessao.maneira,
                            sessao.alvo.get(
                                "seguranca") or "")
                    if prova:
                        texto_saida += (
                            "\nA prova com a senha "
                            "tá só na tela do PC, "
                            "Senhor — aqui vai "
                            "mascarada: %s"
                            % _lab.MASCARA)
                else:
                    sessao.etapa = "fim"
                    sessao.limpar_senha()
                    self._sessao_lab_wifi = None
                self._lab_emitir(
                    _lab.sanitizar(
                        texto_saida, sessao.senha),
                    prova=prova)
            self._lab_thread(_testar)
            return True
        if sessao.etapa == "fechar":
            t = _lab._norm(texto)
            if "retest" not in t and \
                    "fechei" not in t and \
                    "fechou" not in t:
                self.enviar_resposta_sistema(
                    "Quando fechar lá no painel "
                    "dele, diz “fechei, retesta” "
                    "que eu provo. Ou “cancela” "
                    "pra encerrar sem reteste.",
                    falar=False)
                return True
            sessao.etapa = "retestando"
            self.enviar_resposta_sistema(
                "Retestando do mesmo jeito, "
                "Senhor — uma tentativa só…",
                falar=False)

            def _retestar(sessao=sessao):
                try:
                    resultado = _lab.retestar(
                        sessao.alvo, sessao.senha,
                        sessao.fonte,
                        registrar=self._lab_registrar)
                    texto_saida = resultado.get(
                        "texto") or ""
                except Exception:
                    texto_saida = (
                        "Tropecei no reteste, "
                        "Senhor — não juro que "
                        "fechou.")
                self._lab_registrar(
                    "Lab Wi-Fi: reteste %s" % (
                        sessao.alvo["ssid"]),
                    texto_saida)
                sessao.limpar_senha()
                sessao.etapa = "fim"
                self._sessao_lab_wifi = None
                self._lab_emitir(texto_saida)
            self._lab_thread(_retestar)
            return True
        return False

    def _lab_credencial(self, origem):
        """Credencial: salva neste PC, aberta ou
        caixinha local (dele/padrao do aparelho).
        Depois plano + sim. Senha so em memoria."""
        import laboratorio_wifi as _lab
        sessao = self._sessao_lab_wifi
        alvo = sessao.alvo or {}
        seguranca = alvo.get("seguranca") or ""
        if not seguranca or seguranca == "--":
            sessao.guardar_senha("", "aberta")
            sessao.etapa = "confirmar"
            self.enviar_resposta_sistema(
                sessao.plano(), falar=False)
            return True
        try:
            import wifi_salvas as _ws
            achado = _ws.recuperar_senha(
                rede=alvo.get("ssid") or "")
        except Exception:
            achado = {"ok": False}
        if achado.get("ok") and achado.get("senha"):
            sessao.guardar_senha(
                achado["senha"], "salva")
            sessao.etapa = "confirmar"
            self.enviar_resposta_sistema(
                "Achei essa rede salva neste PC, "
                "Senhor — uso a credencial salva, "
                "sem mostrar em texto nenhum.\n"
                + sessao.plano(), falar=False)
            return True
        if origem == "telegram":
            self.enviar_resposta_sistema(
                "Essa rede não tá salva aqui, "
                "Senhor. A credencial eu só pego "
                "na caixinha local da tela do PC "
                "— lá, diz “pronto”. Nunca pelo "
                "Telegram.", falar=False)
            return True
        fonte, ok = QInputDialog.getItem(
            self, "Laboratório Wi-Fi",
            "Credencial de quem, Senhor?",
            ["Minha credencial",
             "Padrão do meu aparelho"],
            0, False)
        if not ok:
            sessao.limpar_senha()
            sessao.etapa = "fim"
            self._sessao_lab_wifi = None
            self.enviar_resposta_sistema(
                "Sem credencial confirmada eu "
                "não testo, Senhor — laboratório "
                "encerrado sem tentar nada.",
                falar=False)
            return True
        senha, ok = QInputDialog.getText(
            self, "Laboratório Wi-Fi",
            "Senha da rede %s (só aqui, nunca "
            "registrada):" % alvo.get("ssid"),
            QLineEdit.Password)
        if not ok or not senha:
            sessao.limpar_senha()
            sessao.etapa = "fim"
            self._sessao_lab_wifi = None
            self.enviar_resposta_sistema(
                "Sem senha eu não tento, Senhor "
                "— nada foi testado.",
                falar=False)
            return True
        sessao.guardar_senha(
            senha,
            "padrao" if fonte.startswith("Padr")
            else "dele")
        sessao.etapa = "confirmar"
        self.enviar_resposta_sistema(
            sessao.plano(), falar=False)
        return True

    def _testar_tablet_samsung_thread(self):
        """v7.12.4: teste local do tablet em thread;
        relatorio volta pelo turno (Conversa/Telegram
        do dono), Diario sem MAC/serial/segredo."""
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))

        def _rodar_tablet():
            try:
                import tablet_samsung as _tab
                resultado = _tab.executar(
                    registrar=lambda titulo, res:
                    self._registrar_diario_tema(
                        "tablet_samsung",
                        "%s: %s" % (titulo, res[:180]),
                        motivo="teste de defesa pedido "
                               "pelo Senhor; sem senha, "
                               "sem MAC/serial/segredo"))
                texto_tab = resultado.get("texto") or ""
            except Exception:
                texto_tab = (
                    "Relatório do tablet, Senhor: "
                    "FALHA — tropecei no teste local "
                    "e não fingi resultado. Não "
                    "chutei senha nem mexi em dado.")
            try:
                self.worker.autoconserto_pronto.emit(
                    texto_tab)
            except Exception:
                pass

        threading.Thread(
            target=_rodar_tablet, daemon=True).start()


    def _parear_tablet_samsung_local(self):
        """v7.12.6: pareamento so na Conversa do PC.

        Le a rede em thread (pre-preenche endereco
        anunciado com certeza, se houver) e abre o
        dialogo mascarado na tela. Codigo nunca por
        Telegram/log/Diario/correio/voz."""
        if getattr(self, "_pareando_tablet", False):
            self.enviar_resposta_sistema(
                "Já tô no pareamento do tablet, "
                "Senhor — termina a caixinha aberta "
                "aqui no PC.", falar=False)
            return
        self._pareando_tablet = True

        def _ler():
            leitura = None
            sugerido = ""
            try:
                import defesa_rede as _dr
                leitura = _dr.ler_agora()
                import tablet_samsung as _tab
                sugerido = _tab.\
                    endereco_pareamento_sugerido(
                        leitura=leitura)
            except Exception:
                leitura, sugerido = None, ""
            try:
                self.worker.\
                    tablet_pareamento_pronto.emit({
                        "leitura": leitura,
                        "sugerido": sugerido})
            except Exception:
                self._pareando_tablet = False

        threading.Thread(
            target=_ler, daemon=True).start()

    def _abrir_dialogo_parear_tablet(self, dados):
        """Dialogo local mascarado endereco + codigo.

        Roda na thread da tela. Codigo de uso unico:
        sai daqui direto pro adb pair (stdin) em
        thread e e apagado dos campos/variaveis."""
        dados = dados if isinstance(dados, dict) \
            else {}
        leitura = dados.get("leitura")
        dialogo = QDialog(self)
        dialogo.setWindowTitle(
            "Parear tablet Samsung — só neste PC")
        layout = QVBoxLayout(dialogo)
        layout.addWidget(QLabel(
            "Senhor, no tablet abra Depuração sem "
            "fio → Parear dispositivo com código "
            "de pareamento e digite aqui o "
            "endereço e o código de 6 dígitos. "
            "Só neste PC, uso único, nada fica "
            "guardado."))
        form = QFormLayout()
        campo_endereco = QLineEdit(
            dados.get("sugerido") or "")
        campo_endereco.setEchoMode(
            QLineEdit.Password)
        campo_endereco.setPlaceholderText(
            "IP:porta da tela do tablet")
        campo_codigo = QLineEdit()
        campo_codigo.setEchoMode(QLineEdit.Password)
        campo_codigo.setMaxLength(6)
        campo_codigo.setPlaceholderText("6 dígitos")
        form.addRow("Endereço:", campo_endereco)
        form.addRow("Código:", campo_codigo)
        layout.addLayout(form)
        botoes = QDialogButtonBox(
            QDialogButtonBox.Ok |
            QDialogButtonBox.Cancel)
        botoes.button(
            QDialogButtonBox.Ok).setText("Parear")
        botoes.button(
            QDialogButtonBox.Cancel).setText(
                "Cancelar")
        botoes.accepted.connect(dialogo.accept)
        botoes.rejected.connect(dialogo.reject)
        layout.addWidget(botoes)
        campo_codigo.setFocus()
        aceito = dialogo.exec_() == QDialog.Accepted
        endereco = campo_endereco.text().strip()
        codigo = campo_codigo.text().strip()
        campo_endereco.clear()
        campo_codigo.clear()
        if not aceito:
            endereco = codigo = ""
            self._pareando_tablet = False
            self.enviar_resposta_sistema(
                "Pareamento cancelado, Senhor — "
                "não tentei nada e nada ficou "
                "guardado.", falar=False)
            return
        self.enviar_resposta_sistema(
            "Pareando com o tablet agora, Senhor "
            "— código de uso único, sem guardar "
            "nada. Já mando o relatório.",
            falar=False)
        self._fila_autoconserto_turnos.append(None)

        def _rodar():
            nonlocal endereco, codigo
            try:
                import tablet_samsung as _tab
                resultado = _tab.parear(
                    endereco, codigo,
                    leitura=leitura,
                    registrar=lambda titulo, res:
                    self._registrar_diario_tema(
                        "tablet_samsung",
                        "%s: %s" % (titulo, res[:180]),
                        motivo="pareamento local "
                               "pedido pelo Senhor; "
                               "codigo nunca "
                               "registrado"))
                texto = resultado.get("texto") or ""
            except Exception:
                texto = (
                    "Pareamento do tablet, Senhor: "
                    "FALHA — tropecei no pareamento "
                    "local e não fingi resultado. "
                    "O código queimou e nada ficou "
                    "guardado; gera um novo no "
                    "tablet se for tentar de novo.")
            finally:
                endereco = codigo = ""
                self._pareando_tablet = False
            try:
                self.worker.autoconserto_pronto.emit(
                    texto)
            except Exception:
                pass

        threading.Thread(
            target=_rodar, daemon=True).start()

    def _atender_local_prioritario(self, texto, origem,
                                   contexto=None):
        """v7.11.3: comando local conhecido tem
        prioridade ABSOLUTA, no topo do fluxo —
        antes de bot privado, ditado, diagnostico
        de cerebros, pagina da casa, foto, voz,
        sono, acao pendente, multi-pedido, roteador
        e cerebro. Erro real 10:11: 'diagnóstico
        do pc' respondeu 'Sem cérebro: Llama
        demorou' mesmo com o reconhecedor certo —
        alguma etapa anterior consumiu/tropecou e
        caiu no cerebro. Aqui: diagnostico/otimiza/
        desfaz do PC, painel/cenas/casa/TV (casa_ha)
        e abrir app na TV executam local; tropeco
        confessa local, NUNCA vira timeout de
        cerebro. Telegram aprovado: so o permitido;
        grupo silencio. True se atendeu."""
        # v7.12.1: MUSE: e orientacao, nunca ordem —
        # palavra de comando dentro dela nao executa.
        # (Comando curto da Muse ja chega aqui sem
        # o prefixo, pelo fluxo conversa_muse.)
        if str(texto or "").lstrip().upper() \
                .startswith("MUSE:"):
            return False
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        papel = ctx.get("papel")
        tipo_chat = ctx.get("tipo_chat")
        pedido_auto = None
        try:
            import autodiagnostico as _auto_pri
            pedido_auto = _auto_pri.reconhecer(texto)
        except Exception:
            pedido_auto = None
        pedido_pc = None
        pedido_casa = None
        pedido_app = None
        pedido_abas = None
        pedido_wifi = None
        pedido_defesa = None
        pedido_lab = None
        try:
            import laboratorio_wifi as _lab_pri
            pedido_lab = _lab_pri.reconhecer(texto)
            _sessao_lab = getattr(
                self, "_sessao_lab_wifi", None)
            if not pedido_lab and _sessao_lab is \
                    not None and _sessao_lab.etapa \
                    not in ("inicio", "fim",
                             "escaneando", "testando",
                             "retestando"):
                # Resposta dentro do fluxo (numero,
                # sim, fechei...) e do laboratorio.
                pedido_lab = {"tipo": "lab_fluxo"}
        except Exception:
            pedido_lab = None
        try:
            import defesa_casa as _def_pri
            pedido_defesa = _def_pri.reconhecer(texto)
        except Exception:
            pedido_defesa = None
        try:
            import wifi_salvas as _wifi_pri
            pedido_wifi = _wifi_pri.reconhecer(texto)
        except Exception:
            pedido_wifi = None
        try:
            import print_abas as _pabas
            pedido_abas = _pabas.reconhecer(texto)
        except Exception:
            pedido_abas = None
        try:
            import diagnostico_pc as _dpc
            pedido_pc = _dpc.reconhecer(texto)
        except Exception:
            pedido_pc = None
        try:
            import conecta_tudo as _ct_pri
            _pedido_ct_pri = _ct_pri.reconhecer(texto)
        except Exception:
            _pedido_ct_pri = None
        if _pedido_ct_pri:
            pedido_casa = _pedido_ct_pri
            pedido_pc = None
            pedido_defesa = None
        try:
            import casa_tailscale as _ts_pri
            _pedido_ts_pri = (None if _pedido_ct_pri
                              else _ts_pri.reconhecer(texto))
        except Exception:
            _pedido_ts_pri = None
        if _pedido_ts_pri:
            pedido_casa = _pedido_ts_pri
            pedido_pc = None
            pedido_defesa = None
        if not pedido_casa and not pedido_pc \
                and not pedido_defesa:
            try:
                import casa_ha as _cha
                pedido_casa = _cha.reconhecer_casa(texto)
                if pedido_casa and pedido_casa.get(
                        "ambiguo") and not \
                        _cha.ha_pronto_local():
                    pedido_casa = None
            except Exception:
                pedido_casa = None
        if not pedido_pc and not pedido_casa:
            try:
                import tv as _tvp
                pedido_app = _tvp.\
                    reconhecer_abrir_app_tv(texto)
            except Exception:
                pedido_app = None
        if not (pedido_auto or pedido_pc
                or pedido_casa or pedido_app
                or pedido_abas or pedido_wifi
                or pedido_defesa or pedido_lab):
            return False
        # Portao Telegram: aprovado so o seguro,
        # grupo/canal silencio, estranho nao chega.
        if origem == "telegram" and papel != "dono":
            if tipo_chat in ("group", "supergroup",
                             "channel"):
                self._limpar_entradas_chat()
                self._balao_usuario_mascarado()
                return True
            permitido = False
            if pedido_casa:
                try:
                    import telegram_privado as _tp
                    permitido = _tp.\
                        acao_permitida_aprovado({
                            "tipo": pedido_casa["tipo"],
                            "pedido": pedido_casa})
                except Exception:
                    permitido = False
            if not permitido:
                self._limpar_entradas_chat()
                self._balao_usuario_mascarado()
                try:
                    import telegram_privado as _tp2
                    frase = _tp2.FRASE_SO_DONO
                except Exception:
                    frase = ("Isso é só do Senhor, "
                             "não faço por aqui.")
                self.enviar_resposta_sistema(
                    frase, falar=False)
                return True
        self._limpar_entradas_chat()
        rotulo = (("📱 " + texto)
                  if origem == "telegram" else texto)
        self._balao_bot_privado(rotulo)
        self._rota_ultima = {"destino": "local",
                             "motivo": "prioritaria"}
        try:
            self._atualizar_selo_cerebro("local")
        except Exception:
            pass
        try:
            # v7.15.6: "cade o relatorio?" devolve o
            # parcial real, nunca a frase de espera de
            # novo nem uma rodada nova por cima.
            try:
                import autodiagnostico as _auto_perg
                _perg_auto = _auto_perg.\
                    reconhecer_pergunta(texto)
            except Exception:
                _auto_perg, _perg_auto = None, False
            if _perg_auto and _auto_perg is not None:
                _senhor_perg = not getattr(
                    self, "_conversa_muse_local",
                    False)
                _parcial = _auto_perg.estado_parcial(
                    senhor=_senhor_perg)
                if _parcial:
                    self.enviar_resposta_sistema(
                        _parcial, falar=False)
                    return True
            if pedido_auto:
                # v7.15.6: 6 areas em paralelo com
                # prazo por area; relatorio sempre
                # chega, entregue por sinal na thread
                # da tela. Ja rodando: parcial real.
                _senhor_auto = not getattr(
                    self, "_conversa_muse_local",
                    False)
                try:
                    import autodiagnostico as _a0
                    if _a0.rodando():
                        self.enviar_resposta_sistema(
                            _a0.estado_parcial(
                                senhor=_senhor_auto)
                            or "Já tô nisso, Senhor.",
                            falar=False)
                        return True
                except Exception:
                    pass
                self.enviar_resposta_sistema(
                    "Tô me examinando nas 6 áreas, "
                    "Senhor — volto em até uns 30 s "
                    "com o relatório, mesmo se "
                    "alguma travar."
                    if _senhor_auto else
                    "ULTRON: autodiagnóstico nas 6 "
                    "áreas rodando, MUSE — relatório "
                    "em até uns 30 s, mesmo com "
                    "área travada.",
                    falar=False)
                self._turno_autodiagnostico = getattr(
                    self, "_turno_atual", None)
                def _rodar_auto():
                    try:
                        import autodiagnostico as _a
                        _txt = _a.executar(
                            senhor=_senhor_auto)
                    except Exception:
                        _txt = ("Tropecei no "
                                "autodiagnóstico, "
                                "Senhor — confesso "
                                "sem fingir relatório.")
                    # Sinal: a tela so e mexida na
                    # thread grafica.
                    try:
                        self.worker.\
                            autodiagnostico_pronto.\
                            emit(_txt)
                    except Exception:
                        pass
                threading.Thread(
                    target=_rodar_auto,
                    daemon=True).start()
                return True
            if pedido_lab:
                # Laboratorio dele antes de defesa/
                # cerebro: fluxo com etapas proprias.
                if self._atender_lab_wifi(
                        texto, origem, pedido_lab):
                    return True
            if pedido_defesa:
                import defesa_casa as _defesa
                tipo_def = pedido_defesa.get("tipo")
                if tipo_def in (
                        "tablet_samsung_teste",
                        "tablet_samsung_negado",
                        "tablet_samsung_guia",
                        "tablet_samsung_parear",
                        "tablet_samsung_parear_negado",
                        "tablet_samsung_parear_guia"):
                    # v7.12.4: local deterministico,
                    # antes do cerebro. Rede demora:
                    # thread + relatorio no turno.
                    if tipo_def == \
                            "tablet_samsung_negado":
                        self.enviar_resposta_sistema(
                            "Beleza, Senhor. Não "
                            "testo o tablet agora. "
                            "Não mexi em nada.",
                            falar=False)
                    elif tipo_def == \
                            "tablet_samsung_guia":
                        import tablet_samsung as _tab
                        self.enviar_resposta_sistema(
                            _tab.texto_guia(),
                            falar=False)
                    elif tipo_def == \
                            "tablet_samsung_parear_negado":
                        self.enviar_resposta_sistema(
                            "Beleza, Senhor. Não "
                            "pareio o tablet agora. "
                            "Não mexi em nada.",
                            falar=False)
                    elif tipo_def == \
                            "tablet_samsung_parear_guia":
                        import tablet_samsung as _tab
                        self.enviar_resposta_sistema(
                            _tab.texto_guia_pareamento(),
                            falar=False)
                    elif tipo_def == \
                            "tablet_samsung_parear":
                        import tablet_samsung as _tab
                        if origem == "telegram":
                            # Codigo nunca pelo
                            # Telegram: so manda ao PC.
                            self.enviar_resposta_sistema(
                                _tab.texto_pareamento_telegram(),
                                falar=False)
                        else:
                            self.enviar_resposta_sistema(
                                "Vou abrir a caixinha "
                                "local de pareamento "
                                "aqui no PC, Senhor — "
                                "endereço e código só "
                                "nela, mascarados.",
                                falar=False)
                            self._parear_tablet_samsung_local()
                    else:
                        self._testar_tablet_samsung_thread()
                        self.enviar_resposta_sistema(
                            "Testando seu tablet "
                            "Samsung pela rede agora, "
                            "Senhor — sem chutar "
                            "senha, sem apagar dado "
                            "e sem travar ele. Já "
                            "mando o relatório de "
                            "sucesso ou falha.",
                            falar=False)
                elif tipo_def == "defesa_recusa_vizinho":
                    self.enviar_resposta_sistema(
                        "Isso eu não faço, Senhor — "
                        "não invado nem testo rede "
                        "de vizinho ou outra pessoa. "
                        "Eu defendo a sua.",
                        falar=False)
                elif tipo_def == "defesa_negado":
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor. Não audito "
                        "nada agora.", falar=False)
                elif tipo_def == "defesa_ligar":
                    _defesa.definir_ligado(True)
                    self.enviar_resposta_sistema(
                        _defesa.texto_status())
                elif tipo_def == "defesa_desligar":
                    _defesa.definir_ligado(False)
                    self.enviar_resposta_sistema(
                        _defesa.texto_status())
                elif tipo_def == "defesa_status":
                    self.enviar_resposta_sistema(
                        _defesa.texto_status())
                elif tipo_def == "defesa_pin":
                    import trava_tentativas as _trava
                    self.enviar_resposta_sistema(
                        _trava.texto_licao_pin(),
                        falar=False)
                elif tipo_def in ("kali_catalogo",
                                  "kali_instalar",
                                  "kali_negado",
                                  "defesa_area"):
                    import catalogo_kali as _kali
                    if tipo_def == "kali_catalogo":
                        _txt_kali = _kali.\
                            texto_catalogo()
                    elif tipo_def == "kali_instalar":
                        _txt_kali = _kali.\
                            plano_instalar(
                                pedido_defesa.get(
                                    "ferramenta"))
                    elif tipo_def == "defesa_area":
                        _txt_kali = _kali.texto_area(
                            pedido_defesa.get("area"))
                    else:
                        _txt_kali = (
                            "Beleza, Senhor. Não "
                            "instalo nada do "
                            "catálogo agora.")
                    self.enviar_resposta_sistema(
                        _txt_kali, falar=False)
                elif tipo_def in (
                        "defesa_wifi",
                        "defesa_rede_agora",
                        "defesa_cameras",
                        "defesa_ensinar_nome",
                        "defesa_backup_pendrive",
                        "defesa_backup_testar",
                        "defesa_github"):
                    # v7.11.9: leitura AO VIVO, nao
                    # auditoria salva. Thread: rede
                    # demora e nao trava a tela.
                    self._fila_autoconserto_turnos.append(
                        getattr(self, "_turno_atual",
                                None))
                    pedido_def = dict(pedido_defesa)

                    def _rodar_defesa_rede(
                            pedido_def=pedido_def):
                        try:
                            import defesa_rede as _dr
                            tipo = pedido_def.get("tipo")
                            if tipo == \
                                    "defesa_ensinar_nome":
                                texto = _dr.ensinar_nome(
                                    pedido_def.get("nome"),
                                    pedido_def.get(
                                        "alvo"))["texto"]
                            elif tipo == \
                                    "defesa_backup_pendrive":
                                plano = _dr.plano_backup()
                                if plano.get("ok"):
                                    self.acao_pendente = {
                                        "tipo":
                                            "defesa_backup",
                                        "pendrive":
                                            plano["pendrive"],
                                        "precisa_confirmar":
                                            True}
                                texto = plano["texto"]
                            elif tipo == \
                                    "defesa_backup_testar":
                                drives = \
                                    _dr.detectar_pendrives()
                                caminho = ""
                                for drive in drives:
                                    import glob as _g
                                    achados = sorted(
                                        _g.glob(
                                            drive
                                            + "/ultron-"
                                              "backup-*.zip"))
                                    if achados:
                                        caminho = \
                                            achados[-1]
                                        break
                                texto = _dr.\
                                    testar_restauracao(
                                        caminho)["texto"]
                            elif tipo == "defesa_github":
                                texto = _dr.\
                                    conferir_github()["texto"]
                            else:
                                ha_estados = []
                                try:
                                    import casa_ha as _ha
                                    ok, dados = _ha.\
                                        ClienteHA().estados()
                                    if ok and isinstance(
                                            dados, list):
                                        ha_estados = dados
                                except Exception:
                                    pass
                                leitura = _dr.ler_agora(
                                    ha_estados=ha_estados)
                                novos = _dr.vigiar_novos(
                                    leitura,
                                    alertar=lambda t:
                                    self._avisar_telegram(
                                        t))
                                portas = \
                                    _dr.conferir_portas(
                                        leitura["aparelhos"])
                                if tipo == \
                                        "defesa_cameras":
                                    texto = \
                                        _dr.texto_cameras(
                                            leitura, portas)
                                else:
                                    texto = _dr.\
                                        texto_auditoria_agora(
                                            leitura, portas,
                                            novos)
                                    # Forca da senha dele
                                    # em memoria, descarta.
                                    try:
                                        import wifi_salvas \
                                            as _ws
                                        achado = _ws.\
                                            recuperar_senha()
                                        if achado.get("ok"):
                                            rotulo = _defesa.\
                                                forca_senha(
                                                    achado[
                                                        "senha"]
                                                )[0]
                                            texto += (
                                                "\n• Força da "
                                                "senha Wi-Fi: "
                                                "%s (não "
                                                "mostrei nem "
                                                "guardei)."
                                                % rotulo)
                                    except Exception:
                                        pass
                        except Exception:
                            texto = (
                                "Tropecei lendo a rede "
                                "ao vivo, Senhor — não "
                                "vou fingir auditoria. "
                                "Tenta de novo daqui a "
                                "pouco.")
                        self._registrar_diario_tema(
                            "defesa_rede", texto[:200],
                            motivo="leitura ao vivo; "
                                   "sem segredo")
                        try:
                            self.worker.\
                                autoconserto_pronto.emit(
                                    texto)
                        except Exception:
                            pass
                    threading.Thread(
                        target=_rodar_defesa_rede,
                        daemon=True).start()
                    self.enviar_resposta_sistema(
                        "Lendo a rede ao vivo agora, "
                        "Senhor — nmcli, ARP e quem "
                        "se anuncia. Já te conto.",
                        falar=False)
                elif tipo_def == "defesa_repetidor":
                    # So aparelho dele/autorizado:
                    # pergunta IP/autorizacao, nao
                    # varre nada sem ele confirmar.
                    self.enviar_resposta_sistema(
                        "Laboratório do seu "
                        "repetidor, Senhor: me diz "
                        "o IP dele na sua rede e "
                        "confirma que é seu/"
                        "autorizado, que eu confiro "
                        "porta aberta, WPA2/WPA3, "
                        "WPS, força da senha e "
                        "firmware. Aparelho de "
                        "outra pessoa eu não toco.",
                        falar=False)
                elif tipo_def == "defesa_ciclo_lab":
                    self.enviar_resposta_sistema(
                        "Ciclo do seu laboratório, "
                        "Senhor: testo como "
                        "invasor só no seu "
                        "repetidor autorizado "
                        "(laboratório ou defesa "
                        "da casa), acho a brecha, "
                        "entro pelo painel dele "
                        "com sua credencial, "
                        "melhoro a defesa, testo "
                        "de novo e provo que "
                        "fechou — tudo no Diário. "
                        "Me diz o IP e qual dos "
                        "dois é, e confirma que é "
                        "seu/autorizado.",
                        falar=False)
                elif tipo_def == "apk_analisar":
                    caminho = pedido_defesa.get(
                        "caminho") or ""
                    if not caminho:
                        import glob as _glob
                        cands = sorted(
                            _glob.glob(os.path.expanduser(
                                "~/Downloads/*.apk")),
                            key=lambda c: os.path
                            .getmtime(c),
                            reverse=True)
                        caminho = cands[0] if cands else ""
                    self.enviar_resposta_sistema(
                        _defesa.analisar_apk(caminho)
                        ["texto"], falar=False)
                elif tipo_def == "apk_instalar_pedir":
                    self.enviar_resposta_sistema(
                        "Antes eu analiso, Senhor: "
                        "diz 'analisa o apk' que eu "
                        "confiro permissões e "
                        "assinatura. Instalar só no "
                        "seu aparelho e com seu sim.",
                        falar=False)
                else:  # defesa_auditar
                    texto_def, _ach = _defesa.auditar(
                        fontes=_defesa.fontes_reais(),
                        alertar=lambda t:
                        self._avisar_telegram(t),
                        registrar=lambda titulo, res:
                        self._motor_vivo().registrar(
                            "defesa_casa", titulo,
                            resultado=res,
                            origem="defesa"))
                    self.enviar_resposta_sistema(
                        texto_def, falar=False)
                return True
            if pedido_wifi:
                import wifi_salvas as _wifi
                tipo_wifi = pedido_wifi.get("tipo")
                if tipo_wifi == "wifi_outro":
                    self.enviar_resposta_sistema(
                        "Isso eu não faço, Senhor — "
                        "só recupero senha de rede "
                        "salva neste PC, nunca de "
                        "vizinho ou outro aparelho.",
                        falar=False)
                elif tipo_wifi == "wifi_listar":
                    self.enviar_resposta_sistema(
                        _wifi.texto_lista(
                            _wifi.listar_redes()),
                        falar=False)
                else:
                    # Revelar: confirmacao + tela
                    # local. Telegram nunca recebe
                    # a senha; sim de la nao revela.
                    self.acao_pendente = {
                        "tipo": "wifi_revelar",
                        "rede": pedido_wifi.get(
                            "rede") or "",
                        "precisa_confirmar": True}
                    self.enviar_resposta_sistema(
                        _wifi.plano_revelar(
                            pedido_wifi.get("rede")
                            or "")
                        + (" O sim tem que ser "
                           "aqui na tela do PC."
                           if origem == "telegram"
                           else ""),
                        falar=False)
                return True
            if pedido_abas:
                self._executar_acao_seguro(
                    {"tipo": "print_abas"})
                self.enviar_resposta_sistema(
                    "Vou passar por todas as minhas "
                    "abas tirando print, Senhor — "
                    "modo clique temporário pra "
                    "pílula não fechar no meio, "
                    "segredos mascarados, e mando "
                    "tudo aqui no Telegram em álbuns "
                    "pra Muse olhar.")
                return True
            if pedido_pc:
                import diagnostico_pc as _dpc2
                tipo = pedido_pc["tipo"]
                if tipo == "pc_negado":
                    self.enviar_resposta_sistema(
                        "Não mexi em nada do PC, "
                        "Senhor — como o senhor "
                        "mandou.")
                elif tipo == "diagnostico_pc":
                    self.enviar_resposta_sistema(
                        _dpc2.texto_diagnostico())
                elif tipo == "diagnostico_camera":
                    import camera_diag as _cdiag
                    self.enviar_resposta_sistema(
                        _cdiag.texto_diagnostico(),
                        falar=False)
                elif tipo == "status_zram":
                    import zram_pc as _zram
                    self.enviar_resposta_sistema(
                        _zram.texto_status())
                elif tipo in ("instalar_zram",
                              "remover_zram"):
                    # Sistema so com plano + sim dele;
                    # senha so do cofre (zram_pc).
                    import zram_pc as _zram
                    self.acao_pendente = {
                        "tipo": tipo,
                        "precisa_confirmar": True}
                    self.enviar_resposta_sistema(
                        _zram.plano_texto(tipo))
                elif tipo == "desfazer_otimizacao":
                    self._executar_acao_seguro(
                        {"tipo":
                         "desfazer_otimizacao"})
                    self.enviar_resposta_sistema(
                        "Desfazendo a otimização "
                        "leve, Senhor — ajustes e "
                        "quarentena de volta.")
                else:
                    self.acao_pendente = {
                        "tipo": "otimizar_pc_leve",
                        "precisa_confirmar": True}
                    self.enviar_resposta_sistema(
                        _dpc2.plano_texto())
                return True
            if pedido_casa:
                # v7.13.3 (foto 17:21): reiniciar a
                # casa caia aqui e _executar_acao nao
                # tinha esse ramo = silencio. Ack
                # imediato + confirmacao visivel com
                # expiracao, Telegram e Conversa.
                if pedido_casa["tipo"] == \
                        "tipos_reinicios_casa":
                    # v7.13.4: explica os tipos,
                    # nunca arma confirmacao.
                    try:
                        import casa_ha as _cha_tipos
                        _txt_tipos = _cha_tipos.\
                            texto_tipos_reinicios_casa()
                    except Exception:
                        _txt_tipos = (
                            "Tem reinício só do "
                            "assistente, reinício "
                            "completo do servidor e "
                            "desligar o servidor, "
                            "Senhor — são coisas "
                            "diferentes.")
                    self.enviar_resposta_sistema(
                        _txt_tipos, falar=False)
                    return True
                if pedido_casa["tipo"] in (
                        "reiniciar_ha",
                        "perguntar_reiniciar",
                        "mostrar_botao_reiniciar"):
                    import time as _time_rein
                    if pedido_casa["tipo"] == \
                            "perguntar_reiniciar":
                        self.enviar_resposta_sistema(
                            "Reiniciar a casa é o "
                            "completo sempre, Senhor; "
                            "só o Home Assistant é "
                            "'reinício rápido'. Não "
                            "armei nada — diz qual.",
                            falar=False)
                        return True
                    if pedido_casa["tipo"] == \
                            "mostrar_botao_reiniciar":
                        try:
                            import casa_pagina as _cpb
                            _txt_botao = _cpb.\
                                _texto_mostrar_botao(
                                    pedido_casa.get(
                                        "alvo") or "ha")
                        except Exception:
                            _txt_botao = (
                                "Fica em Configurações "
                                "→ Sistema → "
                                "Reiniciar, Senhor. "
                                "Não reiniciei nem "
                                "armei nada.")
                        self.enviar_resposta_sistema(
                            _txt_botao, falar=False)
                        return True
                    self.acao_pendente = {
                        "tipo": "reiniciar_ha",
                        "alvo": pedido_casa.get(
                            "alvo") or "ha",
                        "precisa_confirmar": True,
                        "expira_em": _time_rein.time()
                        + 300}
                    try:
                        import casa_ha as _cha_rein
                        _txt_conf = _cha_rein.\
                            texto_confirmacao_reiniciar(
                                pedido_casa)
                    except Exception:
                        _txt_conf = (
                            "Posso reiniciar o "
                            "assistente da casa, "
                            "Senhor? Diz 'sim' ou "
                            "'não'.")
                    self.enviar_resposta_sistema(
                        _txt_conf, falar=False)
                    return True
                if pedido_casa["tipo"] == \
                        "terminal_casa":
                    pedido_term = dict(
                        pedido_casa, origem=origem)
                    if pedido_term.get("acao") == \
                            "preparar_chave" and \
                            origem != "telegram":
                        import casa_ha as _cha_term
                        self.enviar_resposta_sistema(
                            _cha_term.
                            executar_pedido(
                                pedido_term),
                            falar=False)
                        return True
                    import casa_ha as _cha_ack_t
                    self.enviar_resposta_sistema(
                        _cha_ack_t.
                        texto_ack_terminal_casa(
                            pedido_term.get("acao")),
                        falar=False)
                    self._casa_pedido_thread(
                        pedido_term)
                    return True
                if pedido_casa["tipo"] == \
                        "olhos_casa":
                    # v7.13.8 (bug 18:42): ack na
                    # hora + thread direta, sem
                    # depender da lista do
                    # _executar_acao. Origem vai no
                    # pedido: endereco com token
                    # nunca sai pelo Telegram, e o
                    # dialogo de enderecos abre na
                    # thread da tela, nao na thread
                    # de rede.
                    pedido_olhos = dict(
                        pedido_casa, origem=origem)
                    if pedido_olhos.get("acao") == \
                            "enderecos" and \
                            origem != "telegram":
                        import casa_ha as _cha_olhos
                        self.enviar_resposta_sistema(
                            _cha_olhos.
                            executar_pedido(
                                pedido_olhos),
                            falar=False)
                        return True
                    import casa_ha as _cha_ack
                    self.enviar_resposta_sistema(
                        _cha_ack.texto_ack_olhos_casa(
                            pedido_olhos.get("acao")),
                        falar=False)
                    self._casa_pedido_thread(
                        pedido_olhos)
                    return True
                if pedido_casa["tipo"] == \
                        "tailscale_casa":
                    self.enviar_resposta_sistema(
                        "Instalando o tailscale na "
                        "casa, Senhor"
                        if pedido_casa.get("acao")
                        == "instalar" else
                        "Abrindo o link do tailscale "
                        "no navegador, Senhor…"
                        if pedido_casa.get("acao")
                        == "abrir_link" else
                        "Mandando o link do tailscale "
                        "pro seu Telegram, Senhor…"
                        if pedido_casa.get("acao")
                        == "enviar_link_telegram" else
                        "Conferindo o tailscale na "
                        "casa, Senhor…", falar=False)
                    self._tailscale_thread(pedido_casa)
                    return True
                self._executar_acao_seguro({
                    "tipo": pedido_casa["tipo"],
                    "pedido": pedido_casa})
                return True
            # Abrir app na TV: mesma acao do roteador.
            if isinstance(pedido_app, dict):
                acao_app = dict(pedido_app)
                acao_app.setdefault(
                    "tipo", "abrir_app_tv")
            else:
                acao_app = {"tipo": "abrir_app_tv",
                            "app": pedido_app}
            self._executar_acao_seguro(acao_app)
            self.enviar_resposta_sistema(
                "Abrindo %s na TV%s, Senhor — "
                "caminho anunciado primeiro, "
                "conferindo o efeito."
                % (acao_app.get("nome") or "o app",
                   " do quarto" if acao_app.get(
                       "alvo") == "quarto"
                   else " da sala" if acao_app.get(
                       "alvo") == "sala" else ""))
            return True
        except Exception as exc:
            # Comando local conhecido NUNCA vira
            # resposta de cerebro: confessa local.
            self.enviar_resposta_sistema(
                "Tropecei nesse comando local, "
                "Senhor (%s) — mas é meu, sem "
                "cérebro. Tenta de novo daqui a "
                "pouco." % type(exc).__name__,
                falar=False)
            return True

    def _atender_ditado_navegador(self, texto, origem,
                                  contexto=None):
        """'Fale no navegador com musa oi' (v7.9.4):
        comando LOCAL, sem cerebro/key. Digita o
        texto EXATO ditado no campo focado e aperta
        Enter direto, sem confirmar (correcao do
        Senhor). Telegram: so dono pareado privado;
        aprovado barrado, grupo silencio. Ferramenta
        ausente guia instalar com sim (instalar pede
        sim; escrever+Enter nao). True se atendeu."""
        try:
            import ditado_navegador as _dit
        except Exception:
            return False
        pedido = _dit.reconhecer(texto)
        if not pedido:
            return False
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        papel = ctx.get("papel")
        tipo_chat = ctx.get("tipo_chat")
        if origem == "telegram" and (
                papel != "dono" or tipo_chat in (
                    "group", "supergroup", "channel")):
            self._limpar_entradas_chat()
            self._balao_usuario_mascarado()
            self._rota_ultima = {"destino": "local",
                                 "motivo": "ditado"}
            if tipo_chat not in ("group", "supergroup",
                                 "channel"):
                try:
                    import telegram_privado as _priv
                    frase = _priv.FRASE_SO_DONO
                except Exception:
                    frase = ("Isso é só do Senhor, não "
                             "faço por aqui.")
                self.enviar_resposta_sistema(
                    frase, falar=False)
            return True
        self._limpar_entradas_chat()
        rotulo = (("📱 " + texto)
                  if origem == "telegram" else texto)
        self._balao_bot_privado(rotulo)
        self._rota_ultima = {"destino": "local",
                             "motivo": "ditado"}
        try:
            self._atualizar_selo_cerebro("ollama")
        except Exception:
            pass
        if pedido.get("negado"):
            self.enviar_resposta_sistema(
                "Beleza, Senhor. Não escrevo nada.")
            return True
        if pedido.get("sem_texto"):
            self.enviar_resposta_sistema(
                "Dita o texto, Senhor: 'fale no "
                "navegador com a Muse oi'.")
            return True
        ditado = pedido.get("texto") or ""
        self._destino_ditado_telegram = (
            ctx.get("chat_id")
            if origem == "telegram" else None)
        self._destino_ditado_muse = bool(
            ctx.get("conversa_muse"))
        runner = getattr(self, "_runner_ditado", None)
        which = getattr(self, "_which_ditado", None)

        def _rodar():
            try:
                resultado = _dit.escrever_e_enviar(
                    ditado, runner=runner, which=which)
            except Exception:
                resultado = {
                    "ok": False, "caracteres": 0,
                    "frase": "Não consegui escrever no "
                             "navegador, Senhor. "
                             "Confere o campo focado e "
                             "manda de novo."}
            try:
                self.worker.ditado_resultado.emit(
                    str(resultado.get("frase") or ""),
                    int(resultado.get("caracteres")
                        or len(ditado)
                        if resultado.get("ok") else 0),
                    bool(resultado.get(
                        "sem_ferramenta")))
            except Exception:
                pass
        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-ditado").start()
        return True

    def _ao_ditado_resultado(self, frase, caracteres,
                             sem_ferramenta):
        # Frase curta + diario so metadado (N
        # caracteres, sem o texto ditado). Resultado
        # volta pro Telegram do dono se veio de la.
        destino = getattr(
            self, "_destino_ditado_telegram", None)
        self._destino_ditado_telegram = None
        if frase and getattr(
                self, "_destino_ditado_muse", False):
            try:
                import conversa_muse as _cm_dit
                frase = _cm_dit.para_ultron(frase)
            except Exception:
                pass
        self._destino_ditado_muse = False
        if frase:
            self.enviar_resposta_sistema(frase)
            if destino is not None:
                self._enviar_telegram_chave(
                    destino, frase)
        if sem_ferramenta and not getattr(
                self, "acao_pendente", None):
            # Instalar segue pedindo sim: pendente do
            # fluxo existente (sim instala xdotool do
            # apt oficial e confere; nao = nada).
            self.acao_pendente = {
                "tipo": "instalar_pacote",
                "pacotes": ["xdotool"],
                "precisa_confirmar": True}
        try:
            import modo_vivo as _mv
            _mv.obter_modo_vivo(janela=self).motor.\
                registrar(
                    "ditado_navegador",
                    "Ditado pro navegador (%d "
                    "caracteres)" % int(caracteres or 0),
                    resultado=frase,
                    detalhes="Texto ditado nao entra "
                             "no diario; so a contagem.",
                    origem=("telegram"
                            if destino is not None
                            else "conversa"))
        except Exception:
            pass


    def _atender_erros_diagnostico(self, texto, origem,
                                   contexto=None):
        """'quais erros hoje' / 'diagnostico dos
        cerebros' (v7.9.4): LOCAL, sem cerebro/key —
        funciona com todos os cerebros mortos, na
        Conversa, no Telegram do dono e com prefixo
        MUSE: (responde ULTRON: sem Senhor). Erros
        vem do Diario + relatorios do correio, sem
        inventar. Telegram: so dono; aprovado
        barrado, grupo silencio."""
        try:
            import diagnostico_cerebros as _diag
        except Exception:
            return False
        eh_erros = _diag.reconhecer_erros_hoje(texto)
        eh_diag = (not eh_erros
                   and _diag.reconhecer_diagnostico(
                       texto))
        if not (eh_erros or eh_diag):
            return False
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        if origem == "telegram" and (
                ctx.get("papel") != "dono"
                or ctx.get("tipo_chat") in (
                    "group", "supergroup", "channel")):
            self._limpar_entradas_chat()
            self._balao_usuario_mascarado()
            self._rota_ultima = {"destino": "local",
                                 "motivo": "diagnostico"}
            if ctx.get("tipo_chat") not in (
                    "group", "supergroup", "channel"):
                try:
                    import telegram_privado as _priv
                    frase = _priv.FRASE_SO_DONO
                except Exception:
                    frase = ("Isso é só do Senhor, não "
                             "faço por aqui.")
                self.enviar_resposta_sistema(
                    frase, falar=False)
            return True
        self._limpar_entradas_chat()
        _muse = bool(ctx.get("conversa_muse"))
        rotulo = texto
        if _muse:
            rotulo = (("📱 MUSE: " if origem
                       == "telegram" else "MUSE: ")
                      + texto)
        elif origem == "telegram":
            rotulo = "📱 " + texto
        self._balao_bot_privado(rotulo)
        self._rota_ultima = {"destino": "local",
                             "motivo": "diagnostico"}
        try:
            self._atualizar_selo_cerebro("ollama")
        except Exception:
            pass
        destino = (ctx.get("chat_id")
                   if origem == "telegram" else None)
        if eh_erros:
            try:
                import modo_vivo as _mv
                entradas = _mv.obter_modo_vivo(
                    janela=self).motor.diario()
            except Exception:
                entradas = []
            try:
                import correio as _correio
                pasta = _correio.pasta_correio()
            except Exception:
                pasta = None
            erros = _diag.erros_de_hoje(
                entradas, pasta)
            frase = _diag.frase_erros_hoje(
                erros, senhor=not _muse)
            if _muse:
                try:
                    import conversa_muse as _cm
                    frase = _cm.para_ultron(frase)
                except Exception:
                    pass
            self.enviar_resposta_sistema(
                frase, falar=False)
            if destino is not None:
                self._enviar_telegram_chave(
                    destino, frase)
            return True
        # Diagnostico: thread curta (testes com
        # timeout), resultado pelo sinal.
        self._destino_diag_telegram = destino
        self._destino_diag_muse = _muse
        self.enviar_resposta_sistema(
            "Diagnosticando os cérebros aqui, "
            "Senhor — um instante.", falar=False)

        def _rodar():
            try:
                frase = self._montar_diagnostico_cerebros()
            except Exception:
                frase = ("Tropecei no diagnóstico, "
                         "Senhor — nada confirmado.")
            try:
                self.worker.diagnostico_resultado.emit(
                    frase)
            except Exception:
                pass

        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-diagnostico").start()
        return True

    def _montar_diagnostico_cerebros(self):
        """Frase do diagnostico (thread): Ollama
        real (modelo/tamanho/carregado/tempo/leve
        instalado), nuvem com motivo real, rede
        DNS/TCP de quem falhou, cooldown com hora
        de volta, Groq recusada -> key nova."""
        import diagnostico_cerebros as _diag
        linhas = ["Diagnóstico dos cérebros, Senhor:"]
        diag = {}
        try:
            diag = diagnosticar_cerebros(
                self, testar=True) or {}
        except Exception:
            diag = {}
        # Ollama com detalhes reais.
        try:
            from cerebro import detalhes_ollama
            rodando, modelos, carregado = \
                detalhes_ollama()
        except Exception:
            rodando, modelos, carregado = False, [], ""
        item_ollama = diag.get("ollama") or {}
        instalados = [m["nome"] for m in modelos] or \
            list(item_ollama.get("instalados") or [])
        modelo_atual = item_ollama.get("modelo") or ""
        tamanho = 0.0
        for m in modelos:
            if m["nome"] == modelo_atual:
                tamanho = m.get("tamanho_gb") or 0.0
        linhas.append("- " + _diag.frase_ollama(
            rodando, modelo_atual, instalados,
            tempo_s=item_ollama.get("tempo_teste"),
            carregado=carregado,
            tamanho_gb=tamanho))
        testes_rede = 0
        for provedor in ("groq", "gemini", "nvidia",
                         "openrouter"):
            item = diag.get(provedor) or {}
            if not item:
                continue
            linhas.append("- " + str(
                item.get("texto") or provedor))
            motivo = item.get("motivo") or ""
            if provedor == "groq" and motivo == \
                    "chave_invalida":
                linhas.append(
                    "  Diz 'procura uma key nova do "
                    "groq' que eu abro a página "
                    "oficial; quem gera é o senhor, "
                    "na sua conta, e cola no "
                    "Telegram privado ou aqui.")
            if motivo in ("dns", "sem_rota",
                          "recusado", "ssl",
                          "sem_internet", "lento",
                          "caiu") \
                    and testes_rede < 2:
                testes_rede += 1
                rede = _diag.testar_rede_provedor(
                    _diag.DOMINIOS_API[provedor],
                    timeout=3.0)
                linhas.append(
                    "  Rede %s: %s"
                    % (_diag.NOMES[provedor],
                       rede["frase"]))
        try:
            import failover_leve as _fo
            for linha in _fo.linhas_limites():
                if "descansando" in linha:
                    linhas.append("- " + linha)
        except Exception:
            pass
        try:
            import inventario_cerebros as _inv
            linhas.append(_inv.texto(diag))
        except Exception:
            pass
        linhas.append(
            "Comandos locais seguem ok mesmo com "
            "cérebro fora, Senhor.")
        return "\n".join(linhas)

    def _ao_diagnostico_resultado(self, frase):
        destino = getattr(
            self, "_destino_diag_telegram", None)
        self._destino_diag_telegram = None
        if frase and getattr(
                self, "_destino_diag_muse", False):
            try:
                import conversa_muse as _cm
                frase = _cm.para_ultron(frase)
            except Exception:
                pass
        self._destino_diag_muse = False
        if frase:
            self.enviar_resposta_sistema(
                frase, falar=False)
            if destino is not None:
                self._enviar_telegram_chave(
                    destino, frase)
        try:
            import modo_vivo as _mv
            _mv.obter_modo_vivo(janela=self).motor.\
                registrar(
                    "diagnostico_cerebros",
                    "Diagnóstico dos cérebros "
                    "pedido e respondido local.",
                    origem=("telegram"
                            if destino is not None
                            else "conversa"))
        except Exception:
            pass

    def _atender_casa_pagina(self, texto, origem,
                             contexto=None):
        """Pagina HA/Bluetooth/atualizacoes/mapa/
        investigacao no navegador (v7.9.5): LOCAL,
        sem cerebro/key. Telegram so dono pareado
        privado; aprovado barrado, grupo silencio.
        Com 'MUSE:' respondo 'ULTRON:' — orientacao
        de leitura executa e confere; sensivel pede
        sim do Senhor. True se atendeu."""
        # v7.10.2: "sim, atualiza o home assistant"
        # com pendencia esperando e CONFIRMACAO dela,
        # nao pedido novo: a pendencia responde
        # primeiro (senao o reconhecimento cedo da
        # casa re-pedia o sim pra sempre).
        if getattr(self, "acao_pendente", None):
            try:
                import re as _re_sim
                import unicodedata as _ud_sim
                _t_sim = "".join(
                    c for c in _ud_sim.normalize(
                        "NFKD", str(texto or "").lower())
                    if not _ud_sim.combining(c)).strip()
                if _re_sim.match(
                        r"(sim|pode|confirma|confirmo)"
                        r"\b", _t_sim):
                    return False
            except Exception:
                pass
        try:
            import casa_pagina as _cp
        except Exception:
            return False
        pedido = _cp.reconhecer(texto)
        if not pedido:
            return False
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        if origem == "telegram" and (
                ctx.get("papel") != "dono"
                or ctx.get("tipo_chat") in (
                    "group", "supergroup",
                    "channel")):
            self._limpar_entradas_chat()
            self._balao_usuario_mascarado()
            self._rota_ultima = {"destino": "local",
                                 "motivo":
                                 "casa_pagina"}
            if ctx.get("tipo_chat") not in (
                    "group", "supergroup",
                    "channel"):
                try:
                    import telegram_privado as _priv
                    frase = _priv.FRASE_SO_DONO
                except Exception:
                    frase = ("Isso é só do Senhor, "
                             "não faço por aqui.")
                self.enviar_resposta_sistema(
                    frase, falar=False)
            return True
        self._limpar_entradas_chat()
        _muse = bool(ctx.get("conversa_muse"))
        rotulo = texto
        if _muse:
            rotulo = (("📱 MUSE: "
                       if origem == "telegram"
                       else "MUSE: ") + texto)
        elif origem == "telegram":
            rotulo = "📱 " + texto
        self._balao_bot_privado(rotulo)
        self._rota_ultima = {"destino": "local",
                             "motivo": "casa_pagina"}
        try:
            self._atualizar_selo_cerebro("ollama")
        except Exception:
            pass
        destino = (ctx.get("chat_id")
                   if origem == "telegram" else None)
        if pedido.get("negado"):
            frase = ("Beleza, Senhor. Não mexo "
                     "nisso.")
            if _muse:
                import conversa_muse as _cm_neg
                frase = _cm_neg.para_ultron(frase)
            self.enviar_resposta_sistema(frase)
            if destino is not None:
                self._enviar_telegram_chave(
                    destino, frase)
            return True
        self.enviar_resposta_sistema(
            "ULTRON: Olhando aqui — um instante."
            if _muse else
            "Olhando aqui, Senhor — um instante.",
            falar=False)
        self._rodar_casa_pagina(
            pedido, origem=origem, destino=destino,
            muse=_muse)
        return True

    def _avisar_etapa_casa(self, texto):
        """Aviso curto por etapa (sequencia
        Bluetooth): Telegram do dono + Diario.
        Chamado da thread da casa; sem segredo."""
        texto = str(texto or "").strip()[:300]
        if not texto:
            return
        try:
            self._registrar_diario_tema(
                "casa_bluetooth", texto,
                motivo="sequencia Bluetooth "
                       "autorizada, etapa registrada")
        except Exception:
            pass
        servico = getattr(self, "servico_telegram",
                          None)
        if servico is not None:
            try:
                servico.enviar_resposta(texto)
            except Exception:
                pass

    def _rodar_casa_pagina(self, pedido, origem,
                           destino, muse,
                           confirmado=None):
        """Thread: API/pagina/print sem travar tela
        nem olhos. Fakes injetaveis nos testes."""
        servico = getattr(self, "servico_telegram",
                          None)
        enviar_foto = None
        if servico is not None and hasattr(
                servico, "enviar_foto_resposta"):
            enviar_foto = servico.enviar_foto_resposta
        postar = getattr(
            self, "_postar_casa_pagina", None)
        if postar is None:
            try:
                import correio as _correio_cp
                postar = _correio_cp.postar_print
            except Exception:
                postar = None
        kwargs = {
            "transporte": getattr(
                self, "_transporte_casa_pagina",
                None),
            "runner": getattr(
                self, "_runner_casa_pagina", None),
            "which": getattr(
                self, "_which_casa_pagina", None),
            "abridor": getattr(
                self, "_abridor_casa_pagina", None),
            "capturar": getattr(
                self, "_capturar_casa_pagina", None),
            "enviar_foto": enviar_foto,
            "postar_correio": postar,
            "ocr": getattr(
                self, "_ocr_casa_pagina", None),
            "origem": origem,
            "ping_ha": getattr(
                self, "_ping_casa_pagina", None),
            "tcp_ha": getattr(
                self, "_tcp_casa_pagina", None),
            "descoberta_roku": getattr(
                self, "_descoberta_roku", None),
            "descoberta_rede": getattr(
                self, "_descoberta_rede", None),
            "arp_rede": getattr(
                self, "_arp_rede", None),
            "proprios_rede": getattr(
                self, "_proprios_rede", None),
            "dormir": getattr(
                self, "_dormir_casa_pagina", None),
            "avisar": self._avisar_etapa_casa,
            "transporte_ws": getattr(
                self, "_transporte_ws_casa_pagina",
                None),
        }

        def _rodar():
            try:
                import casa_pagina as _cp
                if confirmado is not None:
                    resultado = _cp. \
                        executar_confirmado(
                            confirmado, **kwargs)
                else:
                    resultado = _cp.executar(
                        pedido, **kwargs)
            except Exception as exc:
                resultado = {
                    "ok": False,
                    "texto": ("Tropecei olhando a "
                              "página, Senhor (%s) "
                              "— nada confirmado, "
                              "nada desativado nem "
                              "atualizado."
                              % type(exc).__name__),
                    "pendente": None,
                    "diario": "Casa pagina "
                              "tropecou; nada "
                              "confirmado.",
                    "relatorio_erro": {
                        "area": "casa_pagina",
                        "tentou": "executar pedido "
                                  "pagina HA",
                        "aconteceu": "excecao %s"
                                     % type(
                                         exc
                                     ).__name__,
                        "causa_possivel":
                            "erro de codigo"},
                    "mensagem_muse": ""}
            try:
                self.worker.casa_pagina_resultado \
                    .emit({
                        "resultado": resultado,
                        "destino": destino,
                        "muse": muse,
                        "origem": origem})
            except Exception:
                pass

        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-casa-pagina").start()

    def _ao_casa_pagina_resultado(self, evento):
        evento = evento or {}
        resultado = evento.get("resultado") or {}
        destino = evento.get("destino")
        muse = bool(evento.get("muse"))
        frase = str(resultado.get("texto") or "")
        pendente = resultado.get("pendente")
        if pendente:
            if getattr(self, "acao_pendente", None):
                frase += (
                    "\nJá tem outra coisa esperando "
                    "seu sim, Senhor — resolve ela "
                    "primeiro e me pede de novo; não "
                    "misturei as confirmações.")
            else:
                self.acao_pendente = pendente
        if not frase.strip():
            # v7.9.8: silencio e bug — pedido da casa
            # sempre responde, mesmo falhando.
            frase = ("Não consegui ler a casa agora, "
                     "Senhor — nada inventado. Diz "
                     "'diagnóstico da casa' que eu "
                     "confiro a causa.")
        if frase and muse:
            try:
                import conversa_muse as _cm_cp
                frase = _cm_cp.para_ultron(frase)
            except Exception:
                pass
        if frase:
            self.enviar_resposta_sistema(
                frase, falar=False)
            # Print ja foi pro Telegram com legenda:
            # texto volta tambem (resumo), sem
            # duplicar foto.
            if destino is not None:
                self._enviar_telegram_chave(
                    destino, frase)
        # Pedido de ajuda pra Muse: vai pro
        # Telegram do dono (chat pareado), 1x com
        # cooldown no casa_pagina. Sem segredo.
        mensagem_muse = str(
            resultado.get("mensagem_muse") or "")
        if mensagem_muse:
            servico = getattr(
                self, "servico_telegram", None)
            if servico is not None:
                def _enviar_ajuda():
                    try:
                        if destino is not None and \
                                hasattr(
                                    servico,
                                    "enviar_resposta"
                                    "_para"):
                            servico. \
                                enviar_resposta_para(
                                    destino,
                                    mensagem_muse)
                        else:
                            servico.enviar_resposta(
                                mensagem_muse)
                    except Exception:
                        pass
                threading.Thread(
                    target=_enviar_ajuda,
                    daemon=True,
                    name="ultron-ajuda-muse").start()
        try:
            self._registrar_diario_tema(
                "casa_pagina",
                str(resultado.get("diario")
                    or "Pagina HA conferida.")[:220],
                motivo="comando local v7.9.8, "
                       "so-do-dono, sem cerebro; "
                       "diario so metadados")
        except Exception:
            pass
        relatorio = resultado.get("relatorio_erro")
        if relatorio:
            try:
                import log_reinicio as _log_cp
                _log_cp.relatar_erro_async(relatorio)
            except Exception:
                pass

    def _atender_bot_privado(self, texto, origem,
                             contexto=None):
        """Bot privado (v7.5.4): True se atendeu aqui.

        - Dono na Conversa: aprova/recusa/revoga/lista
          local, sem cerebro, sem roubar conversa comum.
          (No Telegram dele quem atende e o telegram_
          bot, antes de chegar aqui.)
        - Aprovado pedindo o que e so do dono: barrado
          com frase curta, nada executa. Segunda trava:
          mesmo se algo passar do telegram_bot, foto/
          dorme/apagar/segredo nao chegam no roteador.
        """
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        papel = ctx.get("papel")
        try:
            import telegram_privado as _priv
        except Exception:
            return False
        servico = getattr(self, "servico_telegram", None)
        if origem != "telegram":
            # Conversa do PC = o dono, na frente da tela.
            resultado = None
            try:
                if servico is not None and hasattr(
                        servico, "comando_dono_local"):
                    resultado = servico.\
                        comando_dono_local(texto)
                else:
                    resultado = _priv.\
                        executar_comando_dono(
                            texto, _priv.ListaPrivada())
            except Exception:
                resultado = None
            if resultado is None:
                return False
            resposta, evento = resultado
            self._balao_bot_privado(texto)
            try:
                self.input_cmd.clear()
            except Exception:
                pass
            self._atualizar_selo_cerebro("local")
            self.enviar_resposta_sistema(resposta)
            if evento.get("tipo") in (
                    "aprovou", "recusou", "revogou"):
                titulos = {
                    "aprovou": "Acesso ao bot aprovado",
                    "recusou": "Acesso ao bot recusado",
                    "revogou": "Acesso ao bot revogado"}
                self._registrar_diario_telegram(
                    titulos[evento["tipo"]],
                    "Na Conversa: %s"
                    % (evento.get("pessoa") or ""))
            return True
        if papel != "aprovado":
            return False
        lista = getattr(servico, "privado", None)
        try:
            admin = _priv.reconhecer_comando_dono(
                texto, lista=lista)
            barrado = admin is not None or \
                _priv.eh_so_dono(texto)
        except Exception:
            barrado = False
        if not barrado:
            return False
        nome = ctx.get("nome") or "aprovado"
        self._balao_bot_privado(
            "📱 %s: %s" % (nome, texto))
        self._atualizar_selo_cerebro("local")
        self.enviar_resposta_sistema(
            _priv.FRASE_SO_DONO, falar=False)
        return True

    def _balao_bot_privado(self, rotulo):
        try:
            self._registrar_atividade()
            balao_u = QLabel(self._com_hora(rotulo))
            balao_u.setStyleSheet(
                "background-color: #365314; "
                "color: #ecfccb; padding: 8px 14px; "
                "border-radius: 10px; font-size: %dpx;"
                % self.tamanho_atual)
            balao_u.setWordWrap(True)
            self._adicionar_balao_chat(
                balao_u, Qt.AlignRight)
            self._parar_voz()
        except Exception:
            pass

    def _ao_evento_telegram(self, evento):
        try:
            tipo = (evento or {}).get("tipo")
            tela = getattr(self, "tela_celular", None)
            if tela is not None and hasattr(
                    tela, "atualizar_estado"):
                tela.atualizar_estado()
            if tipo == "pareou":
                # Sem codigo/token aqui: so o fato.
                self.adicionar_mensagem_ultron(
                    "Pareado com seu Telegram, Senhor — "
                    "agora você fala comigo pelo celular "
                    "igualzinho a esta Conversa. Bot "
                    "privado: só você manda, e outro só "
                    "usa se você aprovar.")
                self._registrar_diario_telegram(
                    "Telegram pareado",
                    "O celular do Carlos pareou com o "
                    "bot pelo codigo da tela Celular.")
            elif tipo == "despareou":
                self._registrar_diario_telegram(
                    "Telegram despareado",
                    "Pareamento do bot apagado na tela "
                    "Celular; codigo novo gerado.")
            elif tipo == "codigo_insistencia":
                # v7.12.2: insistiram no codigo de
                # pareamento; trava crescente ligada.
                import trava_tentativas as _trava_ev
                _espera = _trava_ev.texto_espera(
                    (evento or {}).get("espera_s"))
                _detalhe = (
                    "Senhor, insistiram no código "
                    "de pareamento do Telegram e "
                    "erraram 5 vezes: queimei o "
                    "código e tranquei novas "
                    "tentativas por %s (espera "
                    "crescente se insistirem). Se "
                    "não foi o senhor, tá tudo "
                    "seguro — código novo só na "
                    "tela do PC." % _espera)
                self.adicionar_mensagem_ultron(
                    _detalhe)
                self._registrar_diario_telegram(
                    "Insistência no código do bot",
                    _detalhe)
            elif tipo == "tablet_samsung":
                # v7.12.5: relatorio ja foi pro
                # Telegram pelo handler; aqui so
                # Diario honesto + eco na Conversa.
                _detalhe_tab = (evento or {}).get(
                    "texto") or ""
                if _detalhe_tab:
                    self.adicionar_mensagem_ultron(
                        _detalhe_tab)
                    self._registrar_diario_tema(
                        "tablet_samsung",
                        _detalhe_tab[:200],
                        motivo="teste de defesa pedido "
                               "pelo Senhor no "
                               "Telegram; sem senha, "
                               "sem MAC/serial/segredo")
            elif tipo in ("pedido_aprovacao", "aprovou",
                          "recusou", "revogou"):
                # v7.5.4: so o fato, sem texto do
                # estranho e sem segredo.
                pessoa = (evento or {}).get("pessoa") or ""
                textos = {
                    "pedido_aprovacao": (
                        "Pedido de acesso ao bot",
                        "Senhor, %s falou com o bot e "
                        "pediu acesso. Não respondi "
                        "nada. 'aprova %s' libera, "
                        "'recusa %s' nega."
                        % (pessoa,
                           (evento or {}).get("chat_id"),
                           (evento or {}).get("chat_id"))),
                    "aprovou": (
                        "Acesso ao bot aprovado",
                        "O Senhor aprovou %s no bot "
                        "privado (comando simples)."
                        % pessoa),
                    "recusou": (
                        "Acesso ao bot recusado",
                        "O Senhor recusou %s no bot "
                        "privado; continua em silencio."
                        % pessoa),
                    "revogou": (
                        "Acesso ao bot revogado",
                        "O Senhor revogou %s do bot "
                        "privado; voltou ao silencio."
                        % pessoa),
                }
                titulo, detalhe = textos[tipo]
                self.adicionar_mensagem_ultron(detalhe)
                self._registrar_diario_telegram(
                    titulo, detalhe)
        except Exception:
            pass

    def _registrar_diario_telegram(self, titulo, detalhe):
        try:
            import modo_vivo as _mv
            _mv.obter_modo_vivo(janela=self).motor.registrar(
                "telegram", titulo, motivo="Bot do Telegram",
                resultado=detalhe, origem="telegram")
        except Exception:
            pass

    def _novo_turno_telegram(self, contexto=None):
        self._contador_turno_telegram = int(getattr(
            self, "_contador_turno_telegram", 0)) + 1
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        # v7.5.4: a resposta volta pro chat de quem
        # pediu (dono ou aprovado), nunca pro outro.
        return {"id": self._contador_turno_telegram,
                "respostas": [], "timer": None,
                "chat_id": ctx.get("chat_id"),
                "papel": ctx.get("papel") or "dono",
                "nome": ctx.get("nome") or "",
                "conversa_muse": bool(
                    ctx.get("conversa_muse"))}

    def _capturar_telegram(self, texto, turno=None):
        """Resposta do Ultron a um pedido do celular:
        junta as partes do mesmo turno e manda pro
        Telegram (debounce curto, envio em thread)."""
        turno = turno or getattr(self, "_turno_atual", None)
        if turno is None:
            return
        texto = str(texto or "").strip()
        if not texto:
            return
        try:
            import prova_real as _pr_scrub
            texto = _pr_scrub.limpar_saida(texto)
        except Exception:
            pass
        # v7.16.6: nunca repetir resposta identica
        # seguida no Telegram (ack/progresso duplicado).
        if texto in (turno.get("respostas") or []):
            return
        _ult = getattr(self, "_ultimo_telegram", None)
        if _ult and _ult[0] == turno.get("chat_id") \
                and _ult[1] == texto:
            return
        turno["respostas"].append(texto)
        timer = turno.get("timer")
        if timer is None:
            timer = QTimer(self)
            timer.setSingleShot(True)
            timer.timeout.connect(
                lambda t=turno: self._despachar_telegram(t))
            turno["timer"] = timer
        timer.start(500)

    def _despachar_telegram(self, turno):
        respostas = turno.get("respostas") or []
        turno["respostas"] = []
        if not respostas:
            return
        _vistas = []
        for _r in respostas:
            if _r not in _vistas:
                _vistas.append(_r)
        texto = "\n\n".join(_vistas)
        self._ultimo_telegram = (
            turno.get("chat_id"), texto)
        servico = getattr(self, "servico_telegram", None)
        if servico is None:
            return
        chat_id = turno.get("chat_id")
        def _rodar():
            try:
                # v7.5.4: resposta no chat de quem pediu
                # (aprovado nao recebe a do dono e o
                # dono nao recebe a do aprovado).
                if chat_id is not None and hasattr(
                        servico, "enviar_resposta_para"):
                    servico.enviar_resposta_para(
                        chat_id, texto)
                else:
                    servico.enviar_resposta(texto)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_progresso_instalacao(self, texto):
        # Progresso honesto na Conversa (v7.2.7), sem voz
        # e sem despejar cada etapa no Telegram: o
        # resultado final e que volta pro celular.
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = None
        try:
            self.enviar_resposta_sistema(texto, falar=False)
        except Exception:
            pass
        finally:
            self._turno_atual = anterior

    def _ao_autodiagnostico_pronto(self, texto):
        # v7.15.6: entrega na thread da tela, com o
        # turno de quem pediu (Telegram volta pro
        # celular, Muse sem Senhor).
        turno = getattr(
            self, "_turno_autodiagnostico", None)
        self._turno_autodiagnostico = None
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            self.enviar_resposta_sistema(
                texto, falar=False)
        finally:
            self._turno_atual = anterior

    def _ao_autoconserto_pronto(self, texto):
        # Resultado de acao em thread (instalar, descobrir,
        # autoevolucao, olhar tela, reflexao, autoconserto):
        # volta pro celular se o pedido veio de la.
        fila = getattr(self, "_fila_autoconserto_turnos", [])
        turno = fila.pop(0) if fila else None
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            self.enviar_resposta_sistema(texto)
        finally:
            self._turno_atual = anterior

    def _limpar_backups_antigos_abertura(self):
        # So o backup da versao anterior fica (v6.9.5).
        # Silencio se nao tinha nada pra limpar.
        try:
            import atualizador as _atualizador
            apagados = _atualizador.limpar_backups_antigos()
        except Exception:
            apagados = []
        if apagados:
            try:
                self.adicionar_mensagem_ultron(
                    "Limpeza de backups, Senhor: mantive "
                    "só o backup da versão anterior e "
                    "apaguei %d backup(s) antigo(s) da "
                    "pasta de backups do Ultron. Nada "
                    "fora dela foi tocado." % len(apagados))
            except Exception:
                pass

    def _texto_presenca(self):
        """Presenca em personagem, amarrada ao estado real.

        Print v7.1.9: no meio da atualizacao do PC, o
        Carlos perguntou se ele estava ai e o cerebro
        soltou frase generica de robo. Presenca nao vai
        pro cerebro: se ha tarefa rodando, a resposta
        diz o que esta acontecendo e nao interrompe a
        tarefa com frase solta."""
        rodando = getattr(
            self, "_atualizacao_pc_rodando", False)
        progresso = str(getattr(
            self, "_ultimo_progresso_pc", "") or "").strip()
        if not rodando:
            try:
                import modo_vivo as _mv_presenca
                _servico = _mv_presenca.obter_modo_vivo()
                rodando = bool(getattr(
                    _servico,
                    "_atualizacao_pc_em_andamento", False))
                if rodando and not progresso:
                    progresso = str(getattr(
                        _servico,
                        "_ultimo_progresso_atualizacao_pc",
                        "") or "").strip()
            except Exception:
                pass
        if rodando:
            if progresso:
                return (
                    "Tô aqui, Senhor, no posto — sigo na "
                    "atualização do PC: %s Te conto quando "
                    "conferir o fim." % progresso)
            return (
                "Tô aqui, Senhor, no posto — sigo "
                "atualizando o PC e conferindo no fim. "
                "Não saí daqui.")
        if getattr(self, "_autoatualizacao_rodando", False):
            return (
                "Tô aqui, Senhor — cuidando da minha "
                "atualização e te contando o resultado "
                "conferido.")
        if int(getattr(self, "_respostas_pendentes", 0)
               or 0) > 0:
            return (
                "Tô aqui, Senhor — ainda cuidando do que "
                "você pediu. Não travei nem saí do posto.")
        return (
            "Tô aqui, Senhor, no posto e de olho na casa. "
            "Diga o que manda.")

    def _responder_presenca_se_for(self, texto):
        """'Ultron voce ta ai?' e parentes: local, antes
        do cerebro e sem cancelar acao pendente (um 'sim'
        esperando continua esperando)."""
        try:
            import re as _re_presenca
            import unicodedata as _ud_presenca
            normalizado = "".join(
                c for c in _ud_presenca.normalize(
                    "NFKD", str(texto or ""))
                if not _ud_presenca.combining(c))
            normalizado = _re_presenca.sub(
                r"[^a-z0-9 ]+", " ",
                normalizado.lower())
            normalizado = _re_presenca.sub(
                r"\s+", " ", normalizado).strip()
            padroes = (
                r"^(ei )?(ultron )?(voce|vc) (ta|esta) ai$",
                r"^(ei )?(ultron )?(ta|esta) ai$",
                r"^(ei )?ultron$",
                r"^(ei )?(ultron )?cade (voce|vc)$",
                r"^(ei )?(ultron )?onde (voce|vc) (ta|esta)$",
            )
            if not any(_re_presenca.match(p, normalizado)
                       for p in padroes):
                return False
        except Exception:
            return False
        self.enviar_resposta_sistema(
            self._texto_presenca(), falar=False)
        return True

    def _atender_foto_ou_identificacao(self, texto,
                                       contexto=None):
        """True se atendeu (foto/identificacao local).
        Pre-checagem barata; quem executa e o roteador
        (comandos.py), com o contexto do reply."""
        ctx = contexto if isinstance(contexto, dict) \
            else {}
        ctx_resposta = bool(
            ctx.get("resposta_a_desconhecido")
            or ctx.get("resposta_a_foto"))
        casou = False
        try:
            import foto_correio as _fc_cedo
            import presenca_casa as _pc_cedo
            import video_telegram as _vt_cedo
            import tela_escura as _te_cedo
            casou = bool(
                _fc_cedo.reconhecer_foto_correio(texto)
                or _pc_cedo.reconhecer_ensino_area(texto)
                or _te_cedo.reconhecer_tela_escura(texto)
                or _vt_cedo.reconhecer_video_telegram(texto)
                or _pc_cedo.reconhecer_foto_pedida(texto)
                or _pc_cedo.reconhecer_identificacao(
                    texto,
                    contexto_resposta=ctx_resposta)
                or _pc_cedo.reconhecer_presenca_cama(
                    texto)
                or _pc_cedo.reconhecer_movimento_pessoa(
                    texto))
        except Exception:
            import re as _re_cedo
            import unicodedata as _ud_cedo
            normalizado = "".join(
                c for c in _ud_cedo.normalize(
                    "NFKD", str(texto or ""))
                if not _ud_cedo.combining(c))
            normalizado = _re_cedo.sub(
                r"[^a-z0-9 ]+", " ",
                normalizado.lower()).strip()
            normalizado = _re_cedo.sub(
                r"\s+", " ", normalizado)
            casou = normalizado in (
                "sou eu", "so eu", "soi eu", "sou eui",
                "esse sou eu", "e eu", "eh eu",
                "estou na cama", "to na cama",
                "estou em cima da cama",
                "to em cima da cama", "to deitado",
                "estou deitado",
                "manda a foto pro correio",
                "manda essa foto pro correio",
                "envia a foto pro correio",
                "posta a foto no correio",
                "manda a foto pra muse",
                "foto pro correio",
                "aqui e a cama", "essa area e a porta",
                "tire uma foto", "tira uma foto",
                "tire foto", "tira foto", "manda foto",
                "me manda uma foto",
                "me mostre a webcam", "mostra a webcam",
                "o que voce esta vendo",
                "video ao vivo",
                "me mostre seus olhos ao vivo",
                "mostra seus olhos",
                "quero ver seus olhos",
                "transmite seus olhos",
                "liga o video", "transmite a camera",
                "mostra ao vivo", "para o video",
                "desliga o video",
                "para de transmitir", "arruma a tela",
                "arruma minha tela", "tela ta escura",
                "a tela escureceu",
                "diagnostica a tela")
        if not casou:
            return False
        try:
            _rota = rotear_intencao(texto, contexto=ctx)
        except Exception:
            return False
        if not _rota.get("atendido"):
            return False
        # Mesmo desfecho do caminho normal: selo local,
        # acao segura, resposta curta na Conversa (e
        # volta pro Telegram pelo turno).
        if getattr(self, "stack", None) is not None \
                and self.stack.currentIndex() == 1 \
                and getattr(self, "_turno_atual",
                            None) is None:
            self.trocar_tela(8, "Conversa")
        self._registrar_atividade()
        rotulo = ("📱 " + texto
                  if ctx.get("origem") == "telegram"
                  or getattr(self, "_turno_atual",
                             None) is not None
                  else texto)
        balao_u = QLabel(self._com_hora(rotulo))
        balao_u.setStyleSheet(f"background-color: #365314; color: #ecfccb; padding: 8px 14px; border-radius: 10px; font-size: {self.tamanho_atual}px;")
        balao_u.setWordWrap(True)
        self._adicionar_balao_chat(balao_u, Qt.AlignRight)
        self._parar_voz()
        self._atualizar_selo_cerebro("local")
        acao = _rota.get("acao")
        if acao and acao.get("precisa_confirmar"):
            self.acao_pendente = acao
            if acao.get("tipo") == \
                    "tela_escura_corrigir":
                self._registrar_diario_tela_escura(acao)
        elif acao:
            self._executar_acao_seguro(acao)
        self.enviar_resposta_sistema(
            _rota.get("resposta") or "Entendido, Senhor.")
        self._atualizar_cartoes_inicio()
        self.atualizar_contadores_menu()
        return True

    def enviar_mensagem_texto(self, texto):
        # Usado pelos cartoes de comando rapido e pelo multi-pedido.
        self.input_cmd.setText(texto)
        self.enviar_mensagem()

    def _processar_multiplo(self, texto):
        # Multi-pedido (v5): "toca spotify e verifica meu pc" executa os dois.
        # Divide no " e " e so vale se as duas partes forem comandos conhecidos.
        # Recado pra Muse (v6.8.2) nunca divide: o recado pode
        # ter " e " no meio e dividir mandaria a carta duas
        # vezes (a metade e depois a inteira).
        try:
            import correio as _correio
            if _correio.extrair_recado_muse(texto) is not None:
                return None
        except Exception:
            pass
        # Instalacao/conexao/descoberta (v6.8.4) tambem nao
        # divide: "instala o adb e o avahi-utils" e um pedido
        # so, com os dois pacotes.
        try:
            import instalador as _inst
            import descoberta_rede as _desc
            import atualizacao_pc as _apc
            if _inst.extrair_pedido_instalacao(texto) \
                    is not None \
                    or _inst.reconhecer_pedido_conexao(texto) \
                    is not None \
                    or _apc.reconhecer_pedido(texto) \
                    is not None \
                    or _desc.reconhecer_pedido_descoberta(texto):
                return None
        except Exception:
            pass
        # v7.9.3: 'abre a pilula e tira print' e UM
        # comando (abrir -> pintar -> capturar), nao
        # multi-pedido: dividir no " e " perdia o
        # mostrar e o print saia sem a pilula.
        try:
            import print_tela as _pt_multi
            if _pt_multi.reconhecer_print_pilula(
                    texto) is not None:
                return None
            import print_abas as _pa_multi
            if _pa_multi.reconhecer(texto) is not None:
                return None
        except Exception:
            pass
        import re as _re
        partes = _re.split(r"\s+e\s+", texto.strip(), maxsplit=1)
        if len(partes) != 2:
            return None
        resultados = []
        acoes = []
        for parte in partes:
            try:
                _rota = rotear_intencao(parte)
                atendido = _rota["atendido"]
                resposta = _rota["resposta"]
                acao = _rota["acao"]
            except Exception:
                atendido, resposta, acao = False, "", None
            if not atendido:
                return None
            resultados.append(resposta)
            if acao:
                acoes.append(acao)
        return resultados, acoes

    def _executar_parear_tv_codigo(
            self, codigo, via_autoconserto=False):
        """Pareia a reserva ADB com o codigo que o
        Senhor forneceu (v7.10.5), em thread.
        Codigo nunca ecoado/guardado/logado."""
        def _rodar():
            try:
                import tv as _tv_par
                _ok, texto = \
                    _tv_par.parear_adb_codigo(
                        codigo=codigo)
            except Exception:
                texto = ("Tropecei pareando a TV, "
                         "Senhor — nada confirmado, "
                         "codigo nao guardado.")
            try:
                self._registrar_diario_tema(
                    "parear_tv",
                    "Pareamento reserva ADB: %s"
                    % texto[:160],
                    motivo="codigo do Senhor, nunca "
                           "guardado (v7.10.5)")
            except Exception:
                pass
            if via_autoconserto:
                self.worker.autoconserto_pronto.emit(
                    texto)
            else:
                self.enviar_resposta_sistema(texto)

        threading.Thread(target=_rodar,
                         daemon=True).start()

    def enviar_mensagem(self, origem="local",
                        texto_direto=None, contexto=None):
        # Mesmo caminho pra Conversa e pro Telegram
        # (v6.9.5): o turno marca de onde veio o pedido
        # pra resposta voltar pro celular, sem mudar
        # comando, acao pendente nem cerebro.
        turno = (self._novo_turno_telegram(contexto)
                 if origem == "telegram" else None)
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        # v7.5.4: aprovado nao confirma, nao cancela,
        # nao expira e nao cria pendencia do dono. A
        # pendencia dele fica guardada e volta intacta.
        papel = (contexto or {}).get("papel") \
            if isinstance(contexto, dict) else None
        pendencia_guardada = None
        if origem == "telegram" and papel == "aprovado":
            pendencia_guardada = getattr(
                self, "acao_pendente", None)
            self.acao_pendente = None
        try:
            self._enviar_mensagem_impl(
                origem=origem, texto_direto=texto_direto,
                turno=turno, contexto=contexto)
        finally:
            if origem == "telegram" \
                    and papel == "aprovado":
                self.acao_pendente = pendencia_guardada
            self._turno_atual = anterior

    def _enviar_mensagem_impl(self, origem="local",
                              texto_direto=None,
                              turno=None, contexto=None):
        if texto_direto is not None:
            texto = str(texto_direto).strip()
        else:
            texto = self.input_cmd.text().strip()
        if not texto:
            return
        # v7.12.1: orientacao MUSE: NUNCA dispara
        # comando pelas palavras dentro dela (nem
        # print, nem defesa, nem local). So registro
        # + resposta ULTRON: no fluxo Muse abaixo.
        _eh_muse = False
        try:
            import conversa_muse as _cm_topo
            _eh_muse = _cm_topo.reconhecer(
                texto) is not None
        except Exception:
            _eh_muse = texto.lstrip().upper() \
                .startswith("MUSE:")
        # v7.11.7: print de todas as abas e modo
        # defesa sao rota LOCAL ABSOLUTA, frase
        # exata, antes de segredo/cerebro/
        # navegador (MUSE: fica fora, v7.12.1).
        # Erro real v7.11.6: caiu no
        # cerebro/navegador, 0 imagens.
        if not _eh_muse:
            try:
                import print_abas as _pa_topo
                import defesa_casa as _def_topo
                if _pa_topo.reconhecer(texto) or \
                        _def_topo.reconhecer(texto):
                    if self._atender_local_prioritario(
                            texto, origem, contexto):
                        return
            except Exception:
                pass
        # v7.10.6: MUSE: reconhecido ANTES de codigo/
        # segredo. Orientacao (nao e segredo isolado)
        # nunca dispara pareamento, cofre, pedido de
        # chave nem abertura pelas palavras do texto.
        _cm_pre = None
        _conteudo_pre = None
        _muse_orientacao_possivel = False
        try:
            import conversa_muse as _cm_pre
            _conteudo_pre = _cm_pre.reconhecer(texto)
            _muse_orientacao_possivel = (
                _conteudo_pre is not None and not
                _cm_pre.eh_segredo_isolado(texto))
        except Exception:
            _cm_pre = None
            _conteudo_pre = None
        # v7.10.5: codigo de pareamento da TV na
        # Conversa do PC: interceptado ANTES de
        # balao/historico/memoria/diario/cerebro.
        # Balao mascarado, codigo so na memoria da
        # thread, nunca ecoado/guardado/logado.
        # (Telegram: 'parear tv' guia pro campo
        # mascarado; codigo la e so-do-dono e o
        # executor abaixo nunca ecoa.)
        if origem != "telegram" and \
                _conteudo_pre is None:
            try:
                import tv as _tv_codigo
                _pedido_codigo = \
                    _tv_codigo.reconhecer_parear_tv(
                        texto)
            except Exception:
                _pedido_codigo = None
            if _pedido_codigo and \
                    _pedido_codigo.get("tipo") == \
                    "parear_tv_codigo":
                self._limpar_entradas_chat()
                self._balao_usuario_mascarado()
                self._rota_ultima = {
                    "destino": "local",
                    "motivo": "parear_tv"}
                self._executar_parear_tv_codigo(
                    _pedido_codigo["codigo"])
                return
        # Cofre na Conversa (v7.4.5/v7.9.4): segredo
        # interceptado ANTES de balao, historico,
        # memoria, diario, roteador ou cerebro.
        # Telegram do dono: apaga, mascara, cofre.
        # v7.10.6: MUSE: que nao e segredo ISOLADO nao
        # entra aqui — mencionar chave/token numa
        # orientacao nao pede nem coleta chave.
        if not _muse_orientacao_possivel and \
                self._tratar_segredo_conversa(
                    texto, origem, contexto):
            return
        # Conversa Muse<->Ultron (v7.9.4/v7.10.6):
        # 'MUSE: ...' do dono pareado (ou Conversa do
        # PC) e a Muse falando atraves dele. So
        # saudacao simples e comando local CURTO de
        # leitura ja existente executam; orientacao
        # de qualquer tamanho registra aprendizado
        # local sanitizado e responde 'ULTRON:' curto
        # sem Senhor, sem abrir app/TV, sem chave e
        # sem cerebro. Aprovado nao ganha o canal;
        # grupo silencio. Segredo isolado com prefixo
        # ja caiu no cofre acima, sem eco.
        _muse_rotulo = False
        _cm = _cm_pre
        _conteudo_muse = _conteudo_pre
        if _conteudo_muse is not None:
            ctx_muse = contexto if isinstance(
                contexto, dict) else {}
            if origem == "telegram" and (
                    ctx_muse.get("papel") != "dono"
                    or ctx_muse.get("tipo_chat") in (
                        "group", "supergroup",
                        "channel")):
                self._limpar_entradas_chat()
                self._balao_usuario_mascarado()
                if ctx_muse.get("tipo_chat") not in (
                        "group", "supergroup",
                        "channel"):
                    try:
                        import telegram_privado as _priv_m
                        frase_m = _priv_m.FRASE_SO_DONO
                    except Exception:
                        frase_m = ("Isso é só do Senhor, "
                                   "não faço por aqui.")
                    self.enviar_resposta_sistema(
                        frase_m, falar=False)
                return
            _muse_rotulo = True
            if isinstance(contexto, dict):
                contexto["conversa_muse"] = True
            if turno is not None:
                turno["conversa_muse"] = True
            else:
                self._conversa_muse_local = True
            try:
                import modo_vivo as _mv_muse
                _mv_muse.obter_modo_vivo(
                    janela=self).motor.registrar(
                        "conversa_muse",
                        "Troca Muse<->Ultron (%d "
                        "caracteres)"
                        % len(_conteudo_muse),
                        resultado="Respondi como "
                                  "ULTRON, sem Senhor.",
                        detalhes="Conteudo nao entra "
                                 "no diario; so "
                                 "metadado.",
                        origem=origem)
            except Exception:
                pass
            _versao_muse = ""
            try:
                import atualizador as _at_muse
                _versao_muse = _at_muse.versao_atual()
            except Exception:
                pass
            _classe_muse = _cm.classificar(
                _conteudo_muse)
            if _classe_muse == "autodiagnostico":
                # v7.15.4: registra a regra E executa
                # (nunca so "registrei a orientacao").
                try:
                    _cm.registrar_orientacao_local(
                        _conteudo_muse)
                except Exception:
                    pass
                texto = "se autodiagnostica e resolve"
            elif _classe_muse == "orientacao":
                # v7.10.6: registra e confirma, NADA
                # executa. Rota curta conhecida vira
                # rota aprendida (confirmada nunca
                # rebaixa); orientacao geral fica no
                # registro local sanitizado.
                _rota_muse, _frase_rota = None, ""
                try:
                    import aprendizado_ha_tv as \
                        _apr_muse
                    _rota_muse, _frase_rota = \
                        _apr_muse.registrar_orientacao(
                            _conteudo_muse)
                except Exception:
                    pass
                _registrada = None
                try:
                    _registrada = _cm.\
                        registrar_orientacao_local(
                            _conteudo_muse)
                except Exception:
                    _registrada = None
                self._limpar_entradas_chat()
                _resumo_balao = \
                    _cm.sanitizar_orientacao(
                        _conteudo_muse, limite=280)
                self._balao_bot_privado(
                    ("📱 MUSE: " if origem == "telegram"
                     else "MUSE: ") + _resumo_balao)
                self._rota_ultima = {
                    "destino": "local",
                    "motivo": "orientacao_muse"}
                try:
                    self._atualizar_selo_cerebro(
                        "ollama")
                except Exception:
                    pass
                if _frase_rota:
                    _frase_muse = _cm.para_ultron(
                        _frase_rota)
                else:
                    _frase_muse = _cm.\
                        frase_confirmacao_orientacao(
                            registrada=bool(
                                _registrada),
                            rota=_rota_muse)
                self.enviar_resposta_sistema(
                    _frase_muse, falar=False)
                return
            _simples_muse = None if \
                _classe_muse == "autodiagnostico" \
                else _cm.resposta_simples(
                    _conteudo_muse,
                    versao=_versao_muse)
            if _simples_muse:
                self._limpar_entradas_chat()
                self._balao_bot_privado(
                    ("📱 MUSE: " if origem == "telegram"
                     else "MUSE: ") + _conteudo_muse)
                self._rota_ultima = {
                    "destino": "local",
                    "motivo": "conversa_muse"}
                try:
                    self._atualizar_selo_cerebro(
                        "ollama")
                except Exception:
                    pass
                self.enviar_resposta_sistema(
                    _simples_muse)
                return
            # Comando curto de leitura ja existente
            # (inventario/aprende a casa/conta
            # erros): segue o fluxo local de sempre,
            # resposta ULTRON: sem Senhor.
            if _classe_muse != "autodiagnostico":
                texto = _conteudo_muse
        elif origem != "telegram":
            self._conversa_muse_local = False
        # v7.11.3: local prioritario ANTES de tudo
        # (bot privado/ditado/erros/pagina/foto/
        # pendencia/multi/roteador/cerebro).
        if self._atender_local_prioritario(
                texto, origem, contexto):
            return
        # Bot privado (v7.5.4), antes de foto/roteador/
        # cerebro: dono na Conversa aprova/recusa/
        # revoga/lista local sem cerebro; aprovado que
        # pede o que e so do dono e barrado aqui (2a
        # trava; a 1a e no telegram_bot).
        if self._atender_bot_privado(
                texto, origem, contexto):
            return
        # Foto pedida + identificacao CEDO (v7.4.6,
        # print 20:44): reply "Sou eu" a foto de rosto
        # desconhecido e "Tire uma foto" sao locais
        # instantaneos — pendencia, noticia, multi-
        # pedido e cerebro nao podem consumir. O
        # roteador faz o trabalho (contexto junto).
        # Ditado pro navegador (v7.9.4): local, sem
        # cerebro/key, Enter direto. Antes de foto/
        # roteador/cerebro pra nunca cair na chave.
        if self._atender_ditado_navegador(
                texto, origem, contexto):
            return
        # Erros de hoje / diagnostico (v7.9.4):
        # local sem cerebro, antes do roteador —
        # 'MUSE: quais erros hoje' responde mesmo
        # com todos os cerebros mortos.
        if self._atender_erros_diagnostico(
                texto, origem, contexto):
            return
        # Pagina HA/Bluetooth/atualizacoes/mapa/
        # investigacao (v7.9.5): local, sem
        # cerebro, antes do roteador — 'olha a
        # pagina do home assist' nunca cai na
        # chave/cerebro morto.
        if self._atender_casa_pagina(
                texto, origem, contexto):
            return
        if self._atender_foto_ou_identificacao(
                texto, contexto):
            return
        # O chat mora na Conversa: enviar pelo Inicio leva
        # para la (pedido do celular nao rouba a tela).
        if origem != "telegram" \
                and self.stack.currentIndex() == 1:
            self.trocar_tela(8, "Conversa")
        self._registrar_atividade()
        rotulo_texto = texto
        if _muse_rotulo:
            rotulo_texto = (
                ("📱 MUSE: " if origem == "telegram"
                 else "MUSE: ") + texto)
        elif origem == "telegram":
            ctx_rotulo = contexto if isinstance(
                contexto, dict) else {}
            if ctx_rotulo.get("papel") == "aprovado":
                nome_rotulo = ctx_rotulo.get("nome") \
                    or "aprovado"
                rotulo_texto = "📱 %s: %s" % (
                    nome_rotulo, texto)
            else:
                rotulo_texto = "📱 " + texto
        balao_u = QLabel(self._com_hora(rotulo_texto))
        balao_u.setStyleSheet(f"background-color: #365314; color: #ecfccb; padding: 8px 14px; border-radius: 10px; font-size: {self.tamanho_atual}px;")
        balao_u.setWordWrap(True)
        self._adicionar_balao_chat(balao_u, Qt.AlignRight)
        if texto_direto is None:
            self.input_cmd.clear()

        # Voz (v6.9.7): mensagem nova corta a fala atual
        # na hora; 'cala a boca' desliga, 'pode falar'
        # liga, 'testa a voz' testa — local, sem cerebro,
        # antes de qualquer acao pendente.
        self._parar_voz()
        try:
            import voz_piper as _voz_chat
            comando_voz = \
                _voz_chat.reconhecer_comando_voz(texto)
        except Exception:
            comando_voz = None
        if comando_voz:
            self._comando_voz_chat(comando_voz,
                                   origem=origem)
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Desinstalar pelado (v7.15.11): autodestruicao
        # ANTES da voz por nome — "desinstalar" sem alvo
        # nunca vira "Qual voz, Senhor?". Pendencia de
        # autodestruicao tambem vence o sim/nao da voz.
        try:
            import desinstalar as _desinst_cedo
            if _desinst_cedo.reconhecer(texto):
                self.acao_pendente = \
                    _desinst_cedo.nova_pendencia()
                self.enviar_resposta_sistema(
                    _desinst_cedo.PERGUNTA, falar=False)
                self._atualizar_cartoes_inicio()
                self.atualizar_contadores_menu()
                return
        except Exception:
            pass
        _pend_self = getattr(
            self, "acao_pendente", None)
        _self_pendente = bool(
            _pend_self and _pend_self.get(
                "tipo") == "desinstalar_ultron")

        # Voz por nome (v7.7.5): "baixa/testa/usa/
        # desinstala a voz X" local, sem cerebro;
        # sim/nao confirma o baixar/desinstalar
        # pendente. Aprovado barrado antes no bot
        # privado; estranho em silencio.
        try:
            if not _self_pendente and \
                    self._confirmar_voz_pendente(texto):
                return
            import voz_piper as _voz_nome
            comando_nomeado = _voz_nome.\
                reconhecer_comando_voz_nomeada(texto)
        except Exception:
            comando_nomeado = None
        if comando_nomeado:
            self._comando_voz_nomeada(comando_nomeado)
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Mapa da Inicio (v7.8.5): camada/zoom local
        # sem cerebro ("poe o mapa no satelite",
        # "aproxima o mapa"), frase curta ancorada;
        # conversa comum nao vira ordem. Telegram so
        # dono (aprovado barrado no bot privado).
        try:
            import mapa_tempo as _mapa_chat
            comando_mapa = _mapa_chat.\
                reconhecer_comando_mapa(texto)
        except Exception:
            comando_mapa = None
        if comando_mapa:
            cartao = self._garantir_mapa()
            if cartao is None:
                self.enviar_resposta_sistema(
                    "O cartão do mapa não carregou, "
                    "Senhor.", falar=False)
                return
            if comando_mapa.get("acao") == "camada":
                mensagem = cartao.selecionar_camada(
                    comando_mapa.get("camada"),
                    goes_camada=comando_mapa.get(
                        "goes_camada"))
            else:
                mensagem = cartao.mudar_zoom(
                    comando_mapa.get("passo") or 0)
            if origem != "telegram":
                self.menu_ativo_texto = "Início"
                self.trocar_tela(1, "Início")
            self.enviar_resposta_sistema(
                mensagem, falar=False,
                manter_tela=True)
            return

        # Palmas pelo chat (v7.2.6): liga/desliga/
        # sensibilidade, local e sem cerebro.
        try:
            import palmas as _palmas_chat
            comando_palmas = \
                _palmas_chat.reconhecer_comando_palmas(
                    texto)
        except Exception:
            comando_palmas = None
        if comando_palmas:
            mensagem = self.aplicar_palmas(
                ligado=comando_palmas.get("ligado"),
                sensibilidade=comando_palmas.get(
                    "sensibilidade"))
            self.enviar_resposta_sistema(mensagem)
            return

        # Sono atomico (v7.6.8): "dorme"/"dormi"/"vai
        # dormir" dorme TUDO junto (pilula dormindo,
        # olhos fechados porque dormiu); "acorda"
        # religa tudo; "fecha os olhos" nao fecha pela
        # metade — dorme inteiro. "fecha de verdade"
        # continua sair do processo (vigia respeita).
        # Conversa e Telegram do dono (aprovado
        # barrado antes, estranho em silencio).
        try:
            import fechamentos as _fech_sono
            _sair = _fech_sono.reconhecer_pedido_sair(
                texto)
            _dormir = _fech_sono.\
                reconhecer_pedido_dormir(texto)
            _acordar = _fech_sono.\
                reconhecer_pedido_acordar(texto)
        except Exception:
            _sair = _dormir = _acordar = False
        if _sair:
            self._avisar_uma_vez(
                "sono", "Fechando de verdade, Senhor.")
            QTimer.singleShot(
                1200, lambda: self.fechar_pedido(
                    origem="chat", dormir=True))
            return
        if _acordar:
            self.acordar_agora(origem=origem)
            return
        if _dormir:
            self.dormir_agora(origem=origem)
            return
        try:
            import presenca_casa as _pc_olhos_sono
            _olhos_int_sono = _pc_olhos_sono.\
                reconhecer_olhos_interruptor(texto)
        except Exception:
            _olhos_int_sono = None
        if _olhos_int_sono and not _olhos_int_sono.get(
                "abertos"):
            # Parcial nao existe: dorme inteiro.
            self.dormir_agora(origem=origem)
            return
        if getattr(self, "_dormindo", False):
            # Dormindo: so o essencial curto. Atualizar
            # segue (volta dormindo apos o update).
            _t_sono = texto.strip().lower()
            _pendente_desligar = (
                getattr(self, "acao_pendente", None)
                or {}).get("tipo") == "desligar_ultron"
            if _t_sono not in ("se atualize",
                               "se atualiza",
                               "atualiza ai",
                               "/atualizar",
                               "desliga", "desligar",
                               "desliga o ultron") \
                    and not (_pendente_desligar
                             and _t_sono in (
                                 "sim", "não", "nao",
                                 "pode", "confirma")):
                self.enviar_resposta_sistema(
                    "Dormindo, Senhor. Diz 'acorda' "
                    "que eu volto.", falar=False)
                return

        # Fechar pedido (v7.1.4 + v7.1.7): "por favor,
        # fecha" libera ate a trava do mordomo
        # ofendido; "fecha" direto fecha normal e, na
        # trava, recebe o aviso com as saidas claras.
        # Nos dois casos o painel recolhe e ele fica
        # em stand-by, vivo (v7.1.7).
        # Frase inteira so — "fecha a noticia" nao
        # fecha nada.
        try:
            import fechamentos as _fech_chat
            pedido_fechar = \
                _fech_chat.reconhecer_pedido_fechar(texto)
        except Exception:
            pedido_fechar = None
        if pedido_fechar == "educado":
            self._avisar_uma_vez(
                "standby",
                "Pois não, Senhor. Painel em "
                "stand-by, sigo acordado.")
            QTimer.singleShot(
                700, lambda: self.fechar_pedido(
                    origem="chat", educado=True,
                    anunciar=False))
            return
        if pedido_fechar == "direto":
            if self._esta_travado():
                self._cara_bravo(True)
                self.enviar_resposta_sistema(
                    "Não, senhor. Ainda estou ofendido "
                    "— faltam %ds da minha birra. "
                    "Saídas claras: espera passar, diz "
                    "'por favor, fecha' (painel recolhe, "
                    "fico em stand-by), diz 'dorme' pra "
                    "eu pausar de verdade, ou tenta "
                    "fechar a janela "
                    "de novo e confirma 'Fechar de "
                    "verdade'."
                    % self._restante_trava_s(),
                    falar=False)
            else:
                self._avisar_uma_vez(
                    "standby",
                    "Painel em stand-by, sigo "
                    "acordado, Senhor.")
                QTimer.singleShot(
                    700, lambda: self.fechar_pedido(
                        origem="chat", anunciar=False))
            return

        # Presenca (v7.1.9, print durante atualizacao
        # do PC): "Ultron voce ta ai?" responde local,
        # em personagem e com o estado real da tarefa.
        # Nao vai pro cerebro, nao solta frase generica
        # no meio do trabalho e nao cancela acao
        # pendente.
        if self._responder_presenca_se_for(texto):
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Noticia na Conversa (v7.1.3): 'le'/'abre' com
        # a pergunta pendente executa; outra mensagem
        # expira a pergunta e segue normal.
        if self._responder_noticia_pendente(texto):
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Conversa diaria (v7.3.3): "limpa a conversa" pede
        # confirmacao e so limpa com o sim dele; "mostra a
        # conversa de ontem"/"volta pra hoje" troca o dia
        # exibido. Local, antes de acao pendente/cerebro.
        if _conversa_diaria is not None:
            pendente_limpar = getattr(
                self, "acao_pendente", None)
            if pendente_limpar and pendente_limpar.get(
                    "tipo") == "limpar_conversa":
                if _conversa_diaria.eh_confirmacao_limpar(
                        texto):
                    dia_limpar = pendente_limpar.get("dia")
                    self.acao_pendente = None
                    rotulo = _conversa_diaria.rotulo_dia(
                        dia_limpar)
                    if self._limpar_conversa_dia(dia_limpar):
                        self.enviar_resposta_sistema(
                            "Pronto, Senhor: conversa de "
                            "%s limpa, como voce mandou. "
                            "O que eu aprendi continua na "
                            "memoria." % rotulo)
                    return
                if _conversa_diaria.eh_recusa_limpar(texto):
                    self.acao_pendente = None
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, nao limpei nada — "
                        "a conversa continua guardada.")
                    return
                # Outra mensagem: a pergunta expira e a
                # mensagem segue o fluxo normal (nunca
                # limpa sem o sim).
                self.acao_pendente = None
            pedido_limpar = \
                _conversa_diaria.reconhecer_limpar(texto)
            if pedido_limpar:
                dia_alvo = (
                    date.today() - timedelta(days=1)
                    if pedido_limpar == "ontem"
                    else date.today())
                rotulo = _conversa_diaria.rotulo_dia(
                    dia_alvo)
                self.acao_pendente = {
                    "tipo": "limpar_conversa",
                    "dia": dia_alvo, "suave": True}
                self.enviar_resposta_sistema(
                    "Limpar a conversa de %s, Senhor? "
                    "Apaga as mensagens da tela e do "
                    "arquivo desse dia; o resumo e os "
                    "fatos ja aprendidos continuam na "
                    "minha memoria. Diz 'sim, limpa' pra "
                    "confirmar ou 'nao' pra deixar como "
                    "esta." % rotulo)
                return
            pedido_dia = _conversa_diaria.reconhecer_dia(
                texto)
            if pedido_dia:
                dia_alvo = (
                    date.today() - timedelta(days=1)
                    if pedido_dia == "ontem"
                    else date.today())
                self.trocar_tela(8, "Conversa")
                self._mostrar_dia_conversa(dia_alvo)
                qtd = len(_conversa_diaria.carregar(
                    dia_alvo))
                # Aviso efemero: nao entra no arquivo de
                # nenhum dia (e so orientacao de navegacao).
                self.historico_chat.append((
                    self._com_hora(
                        "Aqui esta a conversa de %s, "
                        "Carlos: %d mensagem(ns) "
                        "guardada(s). %s"
                        % (_conversa_diaria.rotulo_dia(
                               dia_alvo), qtd,
                           "Botao Hoje volta pro dia de "
                           "hoje."
                           if pedido_dia == "ontem" else
                           "Botao Ontem mostra o dia "
                           "anterior.")),
                    self._estilo_balao_conversa("ultron"),
                    Qt.AlignLeft))
                self._renderizar_chat()
                return

        # Se tem uma acao esperando "sim", responde a ela
        # primeiro. Instalacao aceita "sim, instala" e
        # "nao" (v6.8.4); proposta suave nao engole outra
        # mensagem: limpa a proposta e segue o fluxo normal.
        # Comando copiado (v7.2.9): "sim, roda" /
        # "confirmo /dev/sdb" e confirmacao ESPECIFICA
        # do comando aguardando — proposta suave de
        # outro fluxo nao rouba esse sim.
        _copiado_vence = False
        _pendente_suave = getattr(
            self, "acao_pendente", None)
        if _pendente_suave and _pendente_suave.get(
                "suave"):
            try:
                import comando_copiado as _cc
                import modo_vivo as _mv_cc
                _pedido_cc = _cc.reconhecer_chat(texto)
                _copiado_vence = bool(
                    _pedido_cc and _pedido_cc.get(
                        "tipo") in ("confirmar", "rodar",
                                    "nao_rodar")
                    and _mv_cc.obter_modo_vivo(
                        janela=self)
                    .comando_aguardando_confirmacao)
            except Exception:
                _copiado_vence = False
            if _copiado_vence:
                self.acao_pendente = None
        _pend_exp = getattr(
            self, "acao_pendente", None)
        if _pend_exp and _pend_exp.get(
                "tipo") == "reiniciar_ha" and \
                _pend_exp.get("expira_em"):
            import time as _time_exp
            if _time_exp.time() > float(
                    _pend_exp["expira_em"]):
                self.acao_pendente = None
                self.enviar_resposta_sistema(
                    "Aquela confirmação de reiniciar "
                    "o assistente da casa expirou, "
                    "Senhor — não reiniciei nada. "
                    "Se ainda quer, diz 'reinicia o "
                    "assistente da casa' de novo.",
                    falar=False)
                return
        _pend_desinst = getattr(
            self, "acao_pendente", None)
        if _pend_desinst and _pend_desinst.get(
                "tipo") == "desinstalar_ultron":
            # v7.15.11: so o "sim" explicito destroi;
            # "nao" -> obrigado; outro comando cancela
            # e segue normal; 2 min expira.
            try:
                import desinstalar as _desinst_pend
                _resp_desinst = _desinst_pend.\
                    responder_pendencia(
                        texto, _pend_desinst)
            except Exception:
                _resp_desinst = "cancelado"
            if _resp_desinst == "sim":
                self.acao_pendente = None
                self._executar_acao_confirmada(
                    _pend_desinst)
                return
            if _resp_desinst == "nao":
                self.acao_pendente = None
                try:
                    import desinstalar as _desinst_nao
                    _obrigado = _desinst_nao.OBRIGADO
                except Exception:
                    _obrigado = "Obrigado, Senhor."
                self.enviar_resposta_sistema(_obrigado)
                return
            if _resp_desinst == "expirado":
                self.acao_pendente = None
                self.enviar_resposta_sistema(
                    "A pergunta expirou, Senhor — "
                    "não apaguei nada e sigo aqui. "
                    "Se um dia quiser, diz "
                    "'desinstalar' de novo.",
                    falar=False)
                return
            # cancelado: limpa e a mensagem segue
            self.acao_pendente = None
        if getattr(self, "acao_pendente", None):
            acao = self.acao_pendente
            try:
                import instalador as _inst
                import atualizacao_pc as _apc
                confirmou = _inst.eh_confirmacao(texto) \
                    or _apc.eh_confirmacao(texto)
                recusou = _inst.eh_recusa(texto) \
                    or _apc.eh_recusa(texto)
                if acao.get("tipo") == \
                        "tela_escura_corrigir":
                    # "sim" = opcao 1; "sim, opcao 2"
                    # escolhe a 2. Sem sim: zero
                    # mudancas (recusa/expiracao).
                    import re as _re_tela
                    import unicodedata as _ud_tela
                    _norm_tela = "".join(
                        c for c in _ud_tela.normalize(
                            "NFKD", texto.lower())
                        if not _ud_tela.combining(c))
                    _m_opcao = _re_tela.search(
                        r"opcao\s*(\d+)", _norm_tela)
                    if _m_opcao and (
                            confirmou
                            or _norm_tela.strip()
                            .startswith("opcao")):
                        acao["indice"] = max(
                            0, int(_m_opcao.group(1))
                            - 1)
                        confirmou = True
            except Exception:
                confirmou = texto.strip().lower() in (
                    "sim", "s", "pode", "confirma",
                    "confirmo")
                recusou = texto.strip().lower() in (
                    "nao", "não", "n")
            if acao.get("tipo") == \
                    "tela_escura_corrigir" and recusou:
                self.acao_pendente = None
                self._registrar_diario_tema(
                    "tela_escura",
                    "Senhor nao confirmou a correcao "
                    "da tela. Nao mexi em nada.",
                    motivo="recusa dele no chat")
                self.enviar_resposta_sistema(
                    "Entendido, Senhor. Não mexi em "
                    "nada.")
                return
            if acao.get("tipo") in (
                    "reiniciar_ha", "ha_reiniciar",
                    "ha_reiniciar_host"):
                # "sim, reinicia" so vale pra este
                # pendente (v7.3.7/v7.9.6).
                try:
                    import casa_ha as _casa_conf
                    confirmou = confirmou or \
                        _casa_conf.\
                        eh_confirmacao_reiniciar_ha(texto)
                except Exception:
                    pass
            if confirmou and acao.get("tipo") == \
                    "wifi_revelar" and \
                    origem == "telegram":
                # Senha nunca pelo Telegram: pendencia
                # continua esperando o sim na tela.
                self.enviar_resposta_sistema(
                    "A senha eu só mostro na tela "
                    "do PC, Senhor — confirma lá "
                    "com sim que eu revelo só "
                    "ali.", falar=False)
                return
            if confirmou:
                self.acao_pendente = None
                try:
                    self._executar_acao_confirmada(acao)
                except Exception:
                    self.enviar_resposta_sistema(
                        "Tropecei executando isso, Senhor — não "
                        "fiz nada. Tenta de novo ou diz "
                        "'se conserta'.")
                return
            if recusou or not acao.get("suave"):
                self.acao_pendente = None
                if acao.get("tipo") == "instalar_pacote" \
                        and acao.get("proposta"):
                    try:
                        import modo_vivo as _mv
                        self.enviar_resposta_sistema(
                            _mv.obter_modo_vivo(janela=self)
                            .recusar_proposta_instalacao(
                                acao.get("pacotes") or []))
                    except Exception:
                        self.enviar_resposta_sistema(
                            "Beleza, Senhor, não instalo e "
                            "não insisto.")
                elif acao.get("tipo") == "atualizar_pc":
                    try:
                        import modo_vivo as _mv
                        self.enviar_resposta_sistema(
                            _mv.obter_modo_vivo(janela=self)
                            .recusar_atualizacao_pc(
                                acao.get("total")))
                    except Exception:
                        self.enviar_resposta_sistema(
                            "Beleza, Senhor, não atualizo "
                            "agora e não insisto.")
                elif acao.get("tipo") == "primeiro_uso":
                    try:
                        import primeiro_uso as _pu
                        self.enviar_resposta_sistema(
                            _pu.recusar())
                    except Exception:
                        self.enviar_resposta_sistema(
                            "Beleza, Senhor — deixo como "
                            "está e não pergunto de novo.")
                elif acao.get("tipo") == "instalar_pacote":
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não instalo. Nada "
                        "foi mexido.")
                elif acao.get("tipo") in (
                        "reiniciar_ha", "ha_reiniciar",
                        "ha_reiniciar_host"):
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não "
                        "desligo o servidor da "
                        "casa. Nada foi mexido."
                        if acao.get("alvo") ==
                        "desligar_host" else
                        "Beleza, Senhor, não "
                        "reinicio o servidor da "
                        "casa completo. Nada foi "
                        "mexido."
                        if acao.get("alvo") ==
                        "host" else
                        "Beleza, Senhor, não "
                        "reinicio o assistente da "
                        "casa. Nada foi mexido.")
                elif acao.get("tipo") in (
                        "whatsapp_enviar",
                        "agente_regra_whatsapp",
                        "agente_fonte_publica",
                        "agente_abrir_fonte_publica"):
                    # Recusou: zero envio/acao pra fora.
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não fiz nada "
                        "— sem seu sim eu não ajo pra "
                        "fora.")
                    self._registrar_diario_tema(
                        "agente_pessoal",
                        "Senhor nao confirmou acao do "
                        "agente pessoal (%s); nada "
                        "feito" % acao.get("tipo"),
                        motivo="recusa explicita dele")
                elif acao.get("tipo") in (
                        "upload_github",
                        "upload_github_publico"):
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não enviei "
                        "nada pro GitHub — sem seu "
                        "sim eu não ajo pra fora.")
                    self._registrar_diario_tema(
                        "upload_github",
                        "Senhor nao confirmou o "
                        "upload pro GitHub; nada "
                        "enviado",
                        motivo="recusa explicita dele")
                elif acao.get("tipo") == \
                        "instalar_completo":
                    self._completo_armado = False
                    self._sincronizar_instalar_completo()
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não instalo "
                        "o completo. Fico no leve.")
                elif acao.get("tipo") == \
                        "desligar_ultron":
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não "
                        "desliguei nada — sigo aqui.")
                elif acao.get("tipo") == \
                        "biblioteca_baixar":
                    # Recusou o pacote: zero download.
                    self.enviar_resposta_sistema(
                        "Beleza, Senhor, não baixei "
                        "nada da biblioteca offline.")
                    self._registrar_diario_tema(
                        "biblioteca_offline",
                        "Senhor recusou baixar pacote "
                        "da biblioteca offline; nada "
                        "baixado",
                        motivo="recusa explicita dele")
                else:
                    self.enviar_resposta_sistema(
                        "Beleza, cancelei. Não fiz nada.")
                return
            # Proposta suave + outra mensagem: a proposta
            # expira em silencio e a mensagem segue normal.
            self.acao_pendente = None

        # Multi-pedido: dois comandos conhecidos separados por " e ".
        multiplo = self._processar_multiplo(texto)
        if multiplo and isinstance(contexto, dict) \
                and contexto.get("papel") == "aprovado":
            # v7.5.4: uma parte fora da lista segura
            # barra o multi-pedido inteiro do aprovado.
            try:
                import telegram_privado as _priv_multi
                if any(not _priv_multi.
                       acao_permitida_aprovado(a)
                       for a in multiplo[1]):
                    self.enviar_resposta_sistema(
                        _priv_multi.FRASE_SO_DONO,
                        falar=False)
                    return
            except Exception:
                pass
        if multiplo:
            resultados, acoes = multiplo
            for acao in acoes:
                if acao and acao.get("precisa_confirmar"):
                    self.acao_pendente = acao
                elif acao:
                    self._executar_acao_seguro(acao)
            if any(a and a.get("manter_tela") for a in acoes):
                self.adicionar_mensagem_ultron(
                    "\n".join(resultados))
            else:
                self.enviar_resposta_sistema(
                    "\n".join(resultados))
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Comando nativo primeiro: se ele resolve, nao chama o Ollama.
        try:
            # Roteador de intencao (v7.3.4): pedido
            # simples do catalogo local executa na
            # hora, sem cerebro; so conversa aberta
            # cai no cerebro abaixo.
            _ctx_cmd = dict(contexto) if isinstance(
                contexto, dict) else {}
            _ctx_cmd.setdefault("janela", self)
            _rota = rotear_intencao(
                texto, contexto=_ctx_cmd)
            atendido = _rota["atendido"]
            resposta = _rota["resposta"]
            acao = _rota["acao"]
        except Exception:
            atendido, resposta, acao = False, "", None
            # v7.11.2 fail-safe: painel/cenas/TV/casa e
            # diagnostico/otimiza do PC sao locais
            # deterministicos — mesmo se o roteador
            # tropecar, NUNCA caem no cerebro (erro
            # real: 'cria o painel da casa' e
            # 'diagnostico do pc' responderam 'sem
            # cerebro agora').
            try:
                # v7.12.4: tablet tambem nunca cai
                # no cerebro, nem com roteador fora.
                import tablet_samsung as _tab_fs
                _pedido_tab_fs = _tab_fs.\
                    reconhecer_pareamento(texto) or \
                    _tab_fs.reconhecer(texto)
                if _pedido_tab_fs:
                    atendido = True
                    if _pedido_tab_fs["tipo"] == \
                            "tablet_samsung_negado":
                        resposta = (
                            "Beleza, Senhor. Não "
                            "testo o tablet agora.")
                    elif _pedido_tab_fs["tipo"] == \
                            "tablet_samsung_guia":
                        resposta = _tab_fs.texto_guia()
                    elif _pedido_tab_fs["tipo"] == \
                            "tablet_samsung_parear_negado":
                        resposta = (
                            "Beleza, Senhor. Não "
                            "pareio o tablet agora.")
                    elif _pedido_tab_fs["tipo"] == \
                            "tablet_samsung_parear_guia":
                        resposta = _tab_fs.\
                            texto_guia_pareamento()
                    elif _pedido_tab_fs["tipo"] == \
                            "tablet_samsung_parear":
                        if getattr(
                                self, "_turno_atual",
                                None) is not None:
                            resposta = _tab_fs.\
                                texto_pareamento_telegram()
                        else:
                            resposta = (
                                "Vou abrir a caixinha "
                                "local de pareamento "
                                "aqui no PC, Senhor — "
                                "endereço e código só "
                                "nela, mascarados.")
                            acao = {
                                "tipo":
                                    "tablet_samsung_parear"}
                    else:
                        resposta = (
                            "Testando seu tablet "
                            "Samsung pela rede agora, "
                            "Senhor — sem chutar "
                            "senha, sem apagar dado "
                            "e sem travar ele. Já "
                            "mando o relatório.")
                        acao = {
                            "tipo":
                                "tablet_samsung_teste"}
                import diagnostico_pc as _diag_fs
                _pedido_fs = None if atendido else \
                    _diag_fs.reconhecer(texto)
                if _pedido_fs:
                    atendido = True
                    if _pedido_fs["tipo"] == \
                            "diagnostico_pc":
                        resposta = _diag_fs.\
                            texto_diagnostico()
                    elif _pedido_fs["tipo"] == \
                            "diagnostico_camera":
                        import camera_diag as _cd_fs
                        resposta = _cd_fs.\
                            texto_diagnostico()
                    elif _pedido_fs["tipo"] == \
                            "otimizar_pc_leve":
                        resposta = _diag_fs.plano_texto()
                        acao = {
                            "tipo": "otimizar_pc_leve",
                            "precisa_confirmar": True}
                    elif _pedido_fs["tipo"] in (
                            "instalar_zram",
                            "remover_zram"):
                        import zram_pc as _zram_fs
                        resposta = _zram_fs.plano_texto(
                            _pedido_fs["tipo"])
                        acao = {
                            "tipo": _pedido_fs["tipo"],
                            "precisa_confirmar": True}
                    elif _pedido_fs["tipo"] == \
                            "status_zram":
                        import zram_pc as _zram_fs
                        resposta = _zram_fs.texto_status()
                    elif _pedido_fs["tipo"] == \
                            "desfazer_otimizacao":
                        resposta = ("Desfazendo a "
                                    "otimização leve, "
                                    "Senhor.")
                        acao = {"tipo":
                                "desfazer_otimizacao"}
                    else:
                        resposta = ("Não mexi em nada "
                                    "do PC, Senhor.")
                if not atendido:
                    import casa_ha as _casa_fs
                    _pedido_casa_fs = _casa_fs.\
                        reconhecer_casa(texto)
                    if _pedido_casa_fs:
                        atendido = True
                        resposta = ""
                        _pedido_casa_fs = dict(
                            _pedido_casa_fs,
                            origem=origem)
                        if _pedido_casa_fs["tipo"] == \
                                "terminal_casa":
                            resposta = _casa_fs.\
                                texto_ack_terminal_casa(
                                    _pedido_casa_fs.
                                    get("acao"))
                        if _pedido_casa_fs["tipo"] == "cameras_tv":
                            resposta = _casa_fs.texto_ack_cameras_tv(_pedido_casa_fs.get("acao"))
                        if _pedido_casa_fs["tipo"] == \
                                "olhos_casa":
                            # v7.13.8: reserva tambem
                            # responde na hora, nunca
                            # texto vazio.
                            resposta = _casa_fs.\
                                texto_ack_olhos_casa(
                                    _pedido_casa_fs.
                                    get("acao"))
                        acao = {
                            "tipo": _pedido_casa_fs["tipo"],
                            "pedido": _pedido_casa_fs}
            except Exception:
                pass
            # v7.4.3 fail-safe: "Tire uma foto" nunca cai
            # no cerebro, nem se o roteador tropecar.
            # v7.4.4: identificacao ("Sou eu"/"e a
            # Yasmin") idem, com registro de presenca.
            try:
                import presenca_casa as _pc_failsafe
                import video_telegram as _vt_failsafe
                _video_fs = \
                    _vt_failsafe.\
                    reconhecer_video_telegram(texto)
                if _video_fs and _video_fs.get(
                        "tipo") == "video_telegram":
                    atendido = True
                    if _video_fs.get("ligar"):
                        resposta = \
                            _vt_failsafe.TEXTO_LIGANDO
                        acao = {
                            "tipo":
                                "video_telegram_ligar"}
                    else:
                        _estava_fs = \
                            _vt_failsafe.\
                            parar_transmissor()
                        resposta = (
                            _vt_failsafe.TEXTO_PARADO
                            if _estava_fs else
                            _vt_failsafe.TEXTO_NAO_ESTAVA)
                        acao = {
                            "tipo":
                                "video_telegram_parar",
                            "estava": bool(_estava_fs)}
                elif _pc_failsafe.reconhecer_foto_pedida(
                        texto):
                    atendido = True
                    resposta = "Tirando a foto, Senhor."
                    acao = {"tipo": "foto_pedida"}
                else:
                    _ctx_fs = contexto if isinstance(
                        contexto, dict) else {}
                    _ident_fs = _pc_failsafe.\
                        reconhecer_identificacao(
                            texto,
                            contexto_resposta=bool(
                                _ctx_fs.get(
                                    "resposta_a_"
                                    "desconhecido")
                                or _ctx_fs.get(
                                    "resposta_a_foto")))
                    if _ident_fs:
                        resposta, acao = _pc_failsafe.\
                            executar_comando(_ident_fs)
                        atendido = True
                    else:
                        # v7.4.4: "sim" solto tambem
                        # nunca cai no cerebro morto.
                        from comandos import \
                            reconhecer_confirmacao_solta \
                            as _conf_fs
                        _conf = _conf_fs(texto)
                        if _conf:
                            atendido = True
                            resposta = (
                                "Entendido, Senhor."
                                if _conf["valor"] else
                                "Entendido, Senhor. "
                                "Não faço nada.")
                            acao = _conf
            except Exception:
                pass
        if atendido and isinstance(contexto, dict) \
                and contexto.get("papel") == "aprovado":
            # v7.5.4: acao fora da lista segura (ou que
            # pede confirmacao) nao executa pro aprovado,
            # mesmo que o texto tenha passado do filtro.
            try:
                import telegram_privado as _priv_rota
                if not _priv_rota.\
                        acao_permitida_aprovado(acao):
                    acao = None
                    resposta = _priv_rota.FRASE_SO_DONO
            except Exception:
                pass
        if atendido:
            # Escada degrau 1: resolveu aqui no PC,
            # sem cerebro — selo diz isso.
            self._atualizar_selo_cerebro("local")
            if acao and acao.get("precisa_confirmar"):
                self.acao_pendente = acao
                if acao.get("tipo") == \
                        "tela_escura_corrigir":
                    self._registrar_diario_tela_escura(
                        acao)
            elif acao:
                self._executar_acao_seguro(acao)
            if acao and acao.get("manter_tela"):
                # A acao abriu outra tela (ex.: Protecao com
                # rosto): a resposta entra no historico sem
                # roubar a tela de volta pra Conversa.
                self.adicionar_mensagem_ultron(resposta)
            else:
                self.enviar_resposta_sistema(resposta)
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Bot privado (v7.5.4): aprovado nao vai pro
        # cerebro — ele carrega memoria/contexto do
        # Senhor. Comando local simples, so.
        if isinstance(contexto, dict) and \
                contexto.get("papel") == "aprovado":
            try:
                import telegram_privado as _priv_cerebro
                frase = _priv_cerebro.FRASE_SEM_CEREBRO
            except Exception:
                frase = ("Conversa aberta é só com o "
                         "Senhor.")
            self._atualizar_selo_cerebro("local")
            self.enviar_resposta_sistema(
                frase, falar=False)
            self._atualizar_cartoes_inicio()
            self.atualizar_contadores_menu()
            return

        # Cerebro: indicador "pensando" na hora e resposta no
        # limite se travar. Silencio nunca (v6.7.4).
        self._mostrar_pensando()
        self._fila_cerebro_turnos.append(turno)
        threading.Thread(target=self._thread_cerebro, args=(texto,), daemon=True).start()

    # ---------- Autoconserto (v6.7.4) ----------
    def _autoconserto(self, foco="geral", turno=None):
        self._fila_autoconserto_turnos.append(turno)
        # "arruma o mapa" / "se conserta": local, sem cerebro.
        # Mapa: limpa cache velho e forca atualizacao na tela
        # (thread da UI). Verificacoes (cerebros/camera/rede)
        # rodam em thread e o relatorio volta por sinal.
        mapa_info = {}
        cartao = getattr(self, "cartao_mapa_tempo", None)
        if cartao is not None:
            try:
                mapa_info["antes"] = cartao.estado()
                mapa_info["cache_apagado"] = cartao.limpar_cache()
                mapa_info["forcou"] = bool(
                    cartao.atualizar(forcar=True))
            except Exception as exc:
                mapa_info["erro"] = str(exc)
        else:
            mapa_info["erro"] = "cartão do mapa não carregou"
        threading.Thread(
            target=self._thread_autoconserto,
            args=(foco, mapa_info), daemon=True).start()

    def _thread_autoconserto(self, foco, mapa_info):
        try:
            relatorio = self._relatorio_autoconserto(foco, mapa_info)
        except Exception:
            relatorio = (
                "Fiz o autoconserto, Senhor, mas tropecei no "
                "relatório. O mapa eu forcei atualizar — confere "
                "o cartão no Início; se continuar estranho, diz "
                "'reinicia' que eu volto limpo.")
        try:
            self.worker.autoconserto_pronto.emit(relatorio)
        except Exception:
            pass

    def _relatorio_autoconserto(self, foco, mapa_info):
        linhas = ["Autoconserto feito, Senhor. O que achei e "
                  "o que arrumei:"]
        # Mapa
        if mapa_info.get("erro"):
            linhas.append(
                "• Mapa: %s — tenta 'reinicia' que eu volto "
                "limpo." % mapa_info["erro"])
        else:
            antes = mapa_info.get("antes") or {}
            detalhe = []
            if antes.get("ultimo_erro"):
                detalhe.append("último erro: %s"
                               % antes["ultimo_erro"])
            detalhe.append("clima salvo era de %s"
                           % antes.get("clima_quando", "?"))
            linhas.append(
                "• Mapa: limpei %d arquivo(s) de cache velho e "
                "forcei a atualização agora (%s). O cartão no "
                "Início mostra a hora quando terminar — se a "
                "rede falhar, ele avisa lá em vez de congelar."
                % (mapa_info.get("cache_apagado", 0),
                   "; ".join(detalhe)))
        # Cerebros (diagnostico sem testar a nuvem)
        try:
            diag = diagnosticar_cerebros(self, testar=False)
            if diag.get("algum_utilizavel"):
                utilizaveis = [
                    (diag[p].get("nome") or p)
                    for p in ("groq", "gemini", "ollama")
                    if (diag.get(p) or {}).get("utilizavel")]
                linhas.append(
                    "• Cérebros: utilizável agora: %s. "
                    "(Configurações → Cérebro → Diagnóstico "
                    "testa de verdade.)"
                    % ", ".join(utilizaveis))
            else:
                linhas.append(
                    "• Cérebros: nenhum utilizável agora — é por "
                    "isso que conversa livre pode travar. Cola "
                    "uma chave grátis do Groq em Configurações "
                    "→ Cérebro (console.groq.com) ou liga o "
                    "Ollama com o modelo leve.")
        except Exception:
            linhas.append(
                "• Cérebros: não consegui diagnosticar agora.")
        # Camera
        try:
            tem_camera = os.path.exists("/dev/video0")
            vigia_txt = ""
            modulo = sys.modules.get("vigia")
            servico = getattr(modulo, "_vigia", None) \
                if modulo is not None else None
            if servico is not None:
                vigia_txt = " Modo vigia: %s." % servico.estado
            linhas.append(
                "• Câmera: %s.%s" % (
                    "achei em /dev/video0" if tem_camera
                    else "não achei em /dev/video0 (desligada?)",
                    vigia_txt))
        except Exception:
            linhas.append("• Câmera: não consegui verificar.")
        # Rede (vigia Wi-Fi do Modo Vivo, foto da ultima varredura)
        try:
            modulo = sys.modules.get("modo_vivo")
            servico = getattr(modulo, "_servico", None) \
                if modulo is not None else None
            estado = servico.estado if servico is not None else {}
            ultima = estado.get("ultima_varredura_rede")
            if ultima:
                hora = datetime.fromtimestamp(
                    float(ultima)).strftime("%d/%m %H:%M")
                linhas.append(
                    "• Rede: vigia Wi-Fi %s, última varredura "
                    "%s." % (
                        "ligada" if estado.get("vigia_rede")
                        else "desligada", hora))
            else:
                linhas.append(
                    "• Rede: ainda sem varredura registrada "
                    "(vigia Wi-Fi %s)."
                    % ("ligada" if estado.get("vigia_rede")
                       else "desligada"))
        except Exception:
            linhas.append("• Rede: não consegui verificar.")
        linhas.append(
            "Se algo continuar estranho, diz 'reinicia' — "
            "agora eu volto de verdade, e se não conseguir, "
            "continuo aberto e aviso.")
        return "\n".join(linhas)

    def _executar_acao_seguro(self, acao):
        # Acao que quebra vira aviso na Conversa, nunca silencio
        # (v6.7.4). A resposta do comando entra logo depois.
        try:
            self._executar_acao(acao)
        except Exception:
            try:
                self.enviar_resposta_sistema(
                    "Tropecei executando isso aqui dentro, "
                    "Carlos. Diz 'se conserta' que eu verifico "
                    "o que foi.")
            except Exception:
                pass

    def _instalar_pacotes_thread(self, pacotes,
                                 confirmado=False,
                                 origem="chat"):
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))
        # Thread: pkexec/apt podem demorar e a janela de
        # senha e do sistema; a tela nao trava. O resultado
        # honesto volta pra Conversa por sinal.
        def _progresso(texto_progresso):
            # Da thread pra Conversa por sinal (v7.2.7):
            # baixando/instalando/verificando, tela livre.
            try:
                self.worker.instalacao_progresso.emit(
                    texto_progresso)
            except Exception:
                pass

        def _rodar():
            try:
                import modo_vivo as _mv
                texto = _mv.obter_modo_vivo(
                    janela=self).instalar_pacotes(
                        pacotes, confirmado=confirmado,
                        origem=origem,
                        progresso=_progresso)
            except Exception:
                texto = ("Tropecei instalando, Senhor — não "
                         "juro que instalei. Diz 'instala o "
                         "<nome>' que eu tento de novo "
                         "conferindo.")
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _abrir_programa_local(self, nome, pacote=""):
        # Abre de verdade e confirma/confessa na Conversa;
        # Diario registra so o que aconteceu (v7.2.7).
        try:
            import instalador as _inst
            resultado = _inst.abrir_programa(
                nome, pacote=pacote)
        except Exception:
            resultado = {
                "estado": "falhou",
                "mensagem": (
                    "Tropecei abrindo o %s, Senhor — não "
                    "vou fingir que abriu. Tenta de novo "
                    "ou abre pelo menu do Mint." % nome)}
        try:
            modulo = sys.modules.get("modo_vivo")
            servico = getattr(modulo, "_servico", None) \
                if modulo is not None else None
            if servico is not None:
                servico.motor.registrar(
                    "abrir_programa",
                    "%s: %s" % (
                        resultado.get("estado"),
                        resultado.get("rotulo") or nome),
                    motivo="pedido no chat, comando local",
                    resultado=resultado.get(
                        "mensagem", "")[:300],
                    origem="instalador")
        except Exception:
            pass
        self.enviar_resposta_sistema(
            resultado.get("mensagem") or "")

    def _descobrir_aparelhos_thread(self):
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))
        def _rodar():
            try:
                import modo_vivo as _mv
                # So chega aqui com o sim dele
                # (precisa_confirmar no comandos).
                texto = _mv.obter_modo_vivo(
                    janela=self).descobrir_aparelhos(
                        origem="manual_confirmado")
            except Exception:
                texto = ("Tropecei escutando a rede, "
                         "Senhor — não inventei nada.")
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    # ---------- Autoatualizacao a pedido (v7.1.2) ----------
    def _motivo_adiar_atualizacao(self):
        """v7.10.8: gravacao/vigia/video ao vivo em
        uso NAO adia mais a atualizacao pedida por
        ele (era o bug: /atualizar recusava e adiava
        sem prazo). Isto so DETECTA a ocupacao pra
        avisar curto; o preparo para/salva com
        prazo e a atualizacao segue. (O tick
        automatico de fundo em modo_vivo continua
        esperando o proximo ciclo: sem ordem dele,
        nao corto gravacao.) Devolve o motivo curto
        ou ''. Leitura que falhar nao inventa
        ocupacao."""
        try:
            import webcam_gravacao as _wg_up
            if _wg_up.obter_gravador().ocupado:
                return "gravação em andamento"
        except Exception:
            pass
        try:
            import vigia as _vigia_up
            if _vigia_up.obter_vigia().vigiando:
                return "vigia ligado"
        except Exception:
            pass
        try:
            import video_telegram as _vt_up
            transmissor = _vt_up.transmissor_atual()
            if transmissor is not None and \
                    transmissor.ativo:
                return "vídeo ao vivo transmitindo"
        except Exception:
            pass
        return ""

    def gerar_instalador_portatil(self, sistema,
                                 anunciar=True):
        """Botao da Inicio / comando local (v7.7.3): gera
        o pacote instalador (Linux/Windows) em thread,
        sem travar a tela e sem segredo/cofre/dado. No
        outro PC, um sim instala tudo e abre."""
        sistema = "windows" if sistema == "windows" \
            else "linux"
        if getattr(self, "_instalador_portatil_rodando",
                   False):
            self.enviar_resposta_sistema(
                "Já tô gerando um instalador, Senhor — "
                "espera essa rodada que eu te digo "
                "onde ficou.")
            return
        self._instalador_portatil_rodando = True
        self._turno_instalador_portatil = getattr(
            self, "_turno_atual", None)
        rotulo = "Windows" if sistema == "windows" \
            else "Linux"
        if anunciar:
            self.enviar_resposta_sistema(
                "Gerando o instalador %s, Senhor — pacote "
                "limpo, sem segredo, cofre nem dado pessoal."
                % rotulo)

        def _rodar():
            try:
                import instalador_portatil as _ip
                resultado = _ip.gerar_pacote(sistema)
                evento = {"ok": True,
                          "texto": _ip.texto_pronto(
                              resultado),
                          "resultado": resultado}
            except Exception as exc:
                evento = {"ok": False, "texto": (
                    "Não gerei o instalador, Senhor: %s"
                    % str(exc)[:200])}
            try:
                self.worker.\
                    instalador_portatil_evento.emit(evento)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_evento_instalador_portatil(self, evento):
        self._instalador_portatil_rodando = False
        turno = getattr(
            self, "_turno_instalador_portatil", None)
        self._turno_instalador_portatil = None
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            texto = (evento or {}).get("texto") or ""
            if texto:
                self.enviar_resposta_sistema(texto)
            if (evento or {}).get("ok"):
                resultado = evento.get("resultado") or {}
                self._registrar_diario_tema(
                    "instalador_portatil",
                    "Pacote instalador %s %s gerado em %s"
                    % (resultado.get("sistema"),
                       resultado.get("versao"),
                       resultado.get("nome")),
                    motivo="pedido do Senhor (botao da "
                           "Inicio/comando local); pacote "
                           "sem segredo/cofre/dado pessoal")
        finally:
            self._turno_atual = anterior


    # ----- instancia unica / abrir Inicio (v7.8.7) -----
    def _limpar_duplicados_uma_vez(self):
        """v7.12.7: um Ultron so. Em thread, o dono
        encerra duplicados comprovados do proprio
        Ultron; incerto nao mata nada e confessa.
        Aviso curto uma vez + Diario honesto."""
        if getattr(self, "_duplicados_limpos", False):
            return
        self._duplicados_limpos = True

        def _trabalho():
            try:
                import instancia_unica as _iu_dup
                registro = _iu_dup.ler_registro() or {}
                plano = _iu_dup.limpar_duplicados(
                    registro_pid=registro.get("pid"))
                texto = _iu_dup.texto_limpeza(plano)
                if texto:
                    self._registrar_diario_tema(
                        "instancia_unica", texto,
                        motivo="duplicados comprovados "
                               "do proprio Ultron "
                               "encerrados com graca; "
                               "dono legitimo mantido")
                    self.worker.autoconserto_pronto.emit(
                        texto)
                elif plano.get("incerto"):
                    self.worker.autoconserto_pronto.emit(
                        "Senhor, vi cópia minha "
                        "duplicada mas não consegui "
                        "provar qual é a dona — não "
                        "encerrei nada pra não matar a "
                        "errada. Fecha e abre o Ultron "
                        "que eu confiro de novo.")
            except Exception:
                pass

        threading.Thread(target=_trabalho,
                         daemon=True,
                         name="ultron-duplicados").start()

    def abrir_inicio_por_comando(self):
        """Comando `ultron`, atalho ou instalador pediu
        a Inicio nesta janela que ja estava de pe
        (pilula ou painel): acorda (inclusive do
        'dorme' — ordem explicita dele), expande e
        mostra a Inicio. Sem segunda copia."""
        try:
            self.timer_recolher.stop()
        except Exception:
            pass
        if getattr(self, "_dormindo", False):
            try:
                self.acordar_agora(origem="comando",
                                   anunciar=False)
            except Exception:
                pass
        self._tela_pendente_ao_expandir = (1, "Início")
        if not getattr(self, "expandido", False):
            self.expandir()
        self.trocar_tela(1, "Início")
        try:
            self.show()
            self.raise_()
            self.activateWindow()
        except Exception:
            pass

    # ----- Instalar completo, estagio 2 (v7.8.7) -----
    def _estado_completo(self, forcar=False):
        """Estado real leve/completo, com cache curto
        (detectar nao baixa nada)."""
        agora = _time.time()
        cache = getattr(self, "_cache_completo", None)
        if not forcar and cache and \
                agora - cache[0] < 30:
            return cache[1]
        try:
            import instalacao_completa as _ic
            estado = _ic.detectar()
        except Exception:
            estado = {"completo": False, "faltam": [],
                      "mb_falta": 0, "itens": []}
        self._cache_completo = (agora, estado)
        return estado

    def _sincronizar_instalar_completo(self):
        """Botao + estado real na Inicio: leve /
        completo / instalando % (28 px, sem inventar)."""
        botao = getattr(self, "btn_instalar_completo",
                        None)
        rotulo = getattr(self, "lbl_estado_completo",
                         None)
        if botao is None:
            return
        if getattr(self, "_completo_rodando", False):
            pct = int(getattr(
                self, "_completo_pct", 0) or 0)
            botao.setText(
                "Instalando completo… %d%%" % pct)
            botao.setEnabled(False)
            if rotulo is not None:
                rotulo.setText(str(getattr(
                    self, "_completo_rotulo", "")
                    or "instalando…"))
            return
        estado = self._estado_completo()
        if estado.get("completo"):
            self._completo_armado = False
            botao.setText("Completo ✓")
            botao.setEnabled(False)
            if rotulo is not None:
                rotulo.setText("instalação completa")
            return
        botao.setEnabled(True)
        if getattr(self, "_completo_armado", False):
            botao.setText(
                "Confirmar completo (~%d MB)"
                % int(estado.get("mb_falta") or 0))
            if rotulo is not None:
                rotulo.setText("clique de novo")
                rotulo.setToolTip(
                    "Clique de novo pra instalar")
        else:
            botao.setText("Instalar completo")
            if rotulo is not None:
                rotulo.setText(
                    "leve · ~%d MB"
                    % int(estado.get("mb_falta") or 0))
                rotulo.setToolTip(
                    "Instalação leve — falta ~%d MB "
                    "pro completo"
                    % int(estado.get("mb_falta") or 0))

    def _clique_instalar_completo(self):
        """1o clique: mostra o que falta + tamanho
        (botao arma, plano inteiro na Conversa).
        2o clique: o sim — instala em thread."""
        if getattr(self, "_completo_rodando", False):
            return
        estado = self._estado_completo(forcar=True)
        if estado.get("completo"):
            self._sincronizar_instalar_completo()
            self.enviar_resposta_sistema(
                "Já está completo, Senhor — conferi "
                "item por item e não falta nada.")
            return
        if not getattr(self, "_completo_armado",
                       False):
            self._completo_armado = True
            self._sincronizar_instalar_completo()
            try:
                import instalacao_completa as _ic
                plano = _ic.texto_plano(estado)
            except Exception:
                plano = ("Falta o completo, Senhor. "
                         "Clica de novo pra instalar.")
            self.enviar_resposta_sistema(
                plano + " (ou clica de novo no botão "
                "'Confirmar completo' da Início)")
            return
        self._completo_armado = False
        self.iniciar_instalacao_completa(
            origem="botao")

    def iniciar_instalacao_completa(self,
                                    origem="botao"):
        """Estagio 2 em thread: tela e olhos nao
        travam; progresso no botao da Inicio e fim
        confessado na Conversa + Diario (metadado)."""
        if getattr(self, "_completo_rodando", False):
            self.enviar_resposta_sistema(
                "Já tô instalando o completo, Senhor "
                "— o progresso tá no botão da Início.")
            return False
        self._completo_rodando = True
        self._completo_pct = 0
        self._completo_rotulo = "começando…"
        self._turno_completo = getattr(
            self, "_turno_atual", None)
        self._sincronizar_instalar_completo()
        self.enviar_resposta_sistema(
            "Com seu sim, Senhor: instalando o "
            "completo em segundo plano, só o que "
            "falta. Tela e olhos seguem vivos; o "
            "progresso fica no botão da Início.")

        def _rodar():
            try:
                import instalacao_completa as _ic

                def _progresso(pct, rotulo=""):
                    try:
                        self.worker.\
                            instalacao_completa_evento\
                            .emit({
                                "tipo": "progresso",
                                "pct": int(pct),
                                "rotulo": str(rotulo)})
                    except Exception:
                        pass

                resultado = _ic.instalar(
                    progresso=_progresso)
                evento = {"tipo": "fim",
                          "resultado": resultado}
            except Exception as exc:
                evento = {"tipo": "fim", "resultado": {
                    "ok": False, "entraram": [],
                    "faltaram": [("completo",
                                  type(exc).__name__)],
                    "texto": (
                        "Tropecei instalando o "
                        "completo, Senhor (%s). Não "
                        "fingi sucesso: clica em "
                        "'Instalar completo' de novo "
                        "que eu tento outra vez."
                        % type(exc).__name__)}}
            try:
                self.worker.\
                    instalacao_completa_evento.emit(
                        evento)
            except Exception:
                pass

        threading.Thread(target=_rodar,
                         daemon=True).start()
        return True

    def _ao_evento_instalacao_completa(self, evento):
        evento = evento or {}
        if evento.get("tipo") == "progresso":
            self._completo_pct = int(
                evento.get("pct") or 0)
            self._completo_rotulo = str(
                evento.get("rotulo") or "")
            self._sincronizar_instalar_completo()
            return
        self._completo_rodando = False
        self._completo_pct = 100
        resultado = evento.get("resultado") or {}
        turno = getattr(self, "_turno_completo", None)
        self._turno_completo = None
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            self._estado_completo(forcar=True)
            self._sincronizar_instalar_completo()
            texto = resultado.get("texto") or ""
            if texto:
                self.enviar_resposta_sistema(texto)
            self._registrar_diario_tema(
                "instalacao_completa",
                "Estagio 2 (completo): entrou %s; "
                "faltou %s"
                % (", ".join(resultado.get(
                        "entraram") or []) or "nada",
                   ", ".join(f[0] for f in
                             resultado.get(
                                 "faltaram") or [])
                   or "nada"),
                motivo="sim do Senhor (botao da "
                       "Inicio/comando local); fonte "
                       "oficial; so metadado")
        finally:
            self._turno_atual = anterior

    def _autoatualizar_thread(self, origem_forcada=None):
        """'Se atualize' (print do Telegram) e botao
        Atualizar da Inicio/papel vivo (v7.7.6, mesmo
        caminho): procura zip novo nos Downloads e na
        pasta do correio, baixa da caixa so se precisar,
        valida e instala em thread (a tela nao trava
        nem os olhos fecham; baixar do correio pode
        demorar um pouco). O turno guardado faz a
        resposta voltar pro Telegram se o pedido veio
        de la. Devolve True se a rodada comecou."""
        if getattr(self, "_autoatualizacao_rodando",
                   False):
            self.enviar_resposta_sistema(
                "Já tô me atualizando, Senhor — espera "
                "essa rodada terminar que eu te conto o "
                "resultado conferido.")
            return False
        # v7.10.8: gravacao/vigia/video em andamento
        # nao recusa nem adia sem prazo (bug real do
        # /atualizar 08:49/08:52). Avisa curto, para/
        # salva com prazo na thread e atualiza mesmo
        # assim; retrato de antes manda no reinicio
        # pra religar o que estava ligado.
        motivo_ocupado = self._motivo_adiar_atualizacao()
        if motivo_ocupado:
            try:
                self._retrato_antes_atualizacao = \
                    self._retrato_estado_atual()
            except Exception:
                self._retrato_antes_atualizacao = None
            self.enviar_resposta_sistema(
                "Senhor, tinha %s — vou parar e "
                "salvar com prazo curto e atualizar "
                "mesmo assim, sem travar."
                % motivo_ocupado)
        self._autoatualizacao_rodando = True
        turno = getattr(self, "_turno_atual", None)
        self._turno_autoatualizacao = turno
        origem = origem_forcada or (
            "telegram" if turno is not None else "chat")
        # Progresso simples no botao da Inicio, venha o
        # pedido de onde vier.
        self._ao_progresso_autoatualizacao("conferindo")

        def _progresso(fase):
            try:
                self.worker.autoatualizacao_progresso.emit(
                    str(fase or ""))
            except Exception:
                pass

        def _rodar():
            # Preparo com prazo ANTES de instalar:
            # gravacao fecha/salva (ou confessa a
            # falha) e a atualizacao segue — nunca
            # espera pra sempre.
            try:
                preparo = self._preparar_saida_sync(
                    "atualizar")
                if preparo.get("tinha"):
                    self.worker.saida_preparo_evento.emit({
                        "tipo": "preparo",
                        "acao": "atualizar",
                        "preparo": preparo,
                        "turno": turno})
            except Exception:
                pass
            try:
                import atualizador as _atualizador
                resultado = \
                    _atualizador.atualizar_a_pedido(
                        origem=origem,
                        progresso=_progresso)
            except Exception:
                resultado = {
                    "estado": "recusou",
                    "mensagem": (
                        "Falhou, Senhor: tropecei me "
                        "atualizando e não juro que "
                        "atualizei. Manda /atualizar "
                        "de novo que eu procuro no "
                        "correio conferindo.")}
            try:
                self.worker.autoatualizacao_evento.emit(
                    resultado)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()
        return True

    def _ao_evento_autoatualizacao(self, resultado):
        # Thread da tela: conta o resultado na Conversa
        # (e no Telegram, pelo turno guardado), registra
        # no Diario e, se instalou, reinicia avisando —
        # com folga pro aviso chegar no celular antes
        # de fechar. Sem zip/recusado: nada reinicia.
        resultado = resultado or {}
        self._autoatualizacao_rodando = False
        # v7.7.6: botao da Inicio volta ao normal (ou
        # "Reiniciando..." se aplicou) e a versao
        # embaixo muda sozinha pra nova, sem fechar/
        # abrir. Area Atualizar o Ultron idem.
        try:
            botao = getattr(
                self, "btn_atualizar_inicio", None)
            if botao is not None:
                if resultado.get("estado") == "atualizou":
                    botao.setText("Reiniciando...")
                    botao.setEnabled(False)
                else:
                    botao.setText("Atualizar")
                    botao.setEnabled(True)
            self._atualizar_versao_inicio(
                versao_aplicada=resultado.get("versao")
                if resultado.get("estado") == "atualizou"
                else None)
            area = getattr(self, "area_atualizar", None)
            if area is not None:
                area._atualizar_area_atualizar()
        except Exception:
            pass
        turno = getattr(self, "_turno_autoatualizacao",
                        None)
        self._turno_autoatualizacao = None
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            texto = resultado.get("mensagem") or ""
            if texto:
                self.enviar_resposta_sistema(texto)
            try:
                modulo = sys.modules.get("modo_vivo")
                servico = getattr(modulo, "_servico",
                                  None) \
                    if modulo is not None else None
                if servico is not None:
                    servico.motor.registrar(
                        "autoatualizacao",
                        "Pedido 'se atualize': %s"
                        % (resultado.get("estado")
                           or "sem estado"),
                        motivo="Carlos pediu a "
                               "atualizacao do proprio "
                               "Ultron (nao a do PC)",
                        resultado=texto[:300],
                        origem="telegram"
                        if turno is not None else "chat")
            except Exception:
                pass
            if resultado.get("estado") == "atualizou":
                espera_ms = 3000 if turno is not None \
                    else 1200
                QTimer.singleShot(
                    espera_ms,
                    lambda t=turno: self
                    ._reiniciar_apos_autoatualizacao(t))
                # Watchdog da troca de processo: se
                # 25 s depois ESTE processo (versao
                # anterior) ainda estiver aqui, o
                # reinicio nao foi — tenta 1x pelo
                # caminho seguro e confessa.
                QTimer.singleShot(
                    25000,
                    lambda t=turno, v=resultado.get(
                        "versao"): self
                    ._watchdog_reinicio_update(t, v))
        except Exception:
            pass
        finally:
            self._turno_atual = anterior

    def _watchdog_reinicio_update(self, turno=None,
                                  versao_nova=None):
        # So roda se o pai antigo sobreviveu: a
        # troca de processo falhou. Uma tentativa
        # segura; reiniciar_ultron confessa +
        # correio se falhar de novo.
        if getattr(self, "_watchdog_update_feito",
                   False):
            return
        self._watchdog_update_feito = True
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            _aviso_wd = (
                "Senhor, atualizei pra %s mas o "
                "reinício não trocou o processo — "
                "continuo na versão anterior. Vou "
                "tentar de novo pelo caminho "
                "seguro." % (versao_nova or "nova"))
            self.enviar_resposta_sistema(_aviso_wd)
            # v7.12.5: Telegram explicito, nao so
            # pelo turno (turno perdido = silencio).
            self._avisar_telegram(_aviso_wd)
        except Exception:
            pass
        finally:
            self._turno_atual = anterior
        self._reiniciando = False
        self.reiniciar_ultron(
            origem="autoatualizacao_pedido")

    def _reiniciar_apos_autoatualizacao(self, turno=None):
        # Mesmo reinicio robusto de sempre (v7.2.3:
        # assincrono — True = comecou; se o lancamento
        # falhar, o proprio reiniciar confessa na
        # Conversa e o marcador da atualizacao confirma
        # na proxima abertura manual).
        try:
            foi = self.reiniciar_ultron(
                origem="autoatualizacao_pedido")
        except Exception:
            foi = False
        if foi:
            return
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno
        try:
            self.enviar_resposta_sistema(
                "Instalei a versão nova, Senhor, mas o "
                "reinício não foi — continuo aberto "
                "aqui. Fecha e abre o Ultron de novo "
                "que eu confirmo a versão.")
        except Exception:
            pass
        finally:
            self._turno_atual = anterior

    # ---------- Atualizar o PC (v6.9.2) ----------
    def _ao_evento_atualizacao_pc(self, evento):
        # Thread da tela: conferencia conta e, havendo
        # atualizacao comum, instala direto sem pedir
        # sim (v7.1.9); progresso/fim contam na Conversa.
        # Pedido vindo do Telegram: conferencia/progresso/
        # fim voltam pro celular pelo turno. Pedido local:
        # o fim vira aviso importante no celular (nao
        # urgente: de madrugada espera a manha).
        turno_pc = getattr(self, "_turno_atualizacao_pc", None)
        anterior = getattr(self, "_turno_atual", None)
        self._turno_atual = turno_pc
        try:
            tipo = (evento or {}).get("tipo")
            texto = (evento or {}).get("texto") or ""
            if tipo == "conferencia":
                total = (evento or {}).get("total")
                if texto:
                    self.enviar_resposta_sistema(texto)
                if total:
                    # Sem pedir sim: ja instala. Solta a
                    # trava da conferencia e entra na da
                    # instalacao mantendo o turno (Telegram
                    # recebe progresso/fim).
                    self._atualizacao_pc_rodando = False
                    self._ultimo_progresso_pc = ""
                    self._atualizar_pc_thread(total=total)
                else:
                    self._atualizacao_pc_rodando = False
                    self._ultimo_progresso_pc = ""
                    self._turno_atualizacao_pc = None
            elif tipo == "fim":
                self._atualizacao_pc_rodando = False
                self._ultimo_progresso_pc = ""
                if texto:
                    self.enviar_resposta_sistema(texto)
                    if turno_pc is None:
                        self._avisar_telegram(
                            "Atualização do PC pronta, "
                            "Carlos: " + texto,
                            urgente=False)
                self._turno_atualizacao_pc = None
            elif texto:
                if tipo == "progresso" and texto == getattr(
                        self, "_ultimo_progresso_pc", ""):
                    return
                if tipo == "progresso":
                    self._ultimo_progresso_pc = texto
                # Progresso nao se fala (v6.9.7): so a
                # conferencia e o fim sao falados.
                self.enviar_resposta_sistema(
                    texto, falar=(tipo != "progresso"))
        except Exception:
            pass
        finally:
            self._turno_atual = anterior

    def _conferir_atualizacoes_thread(self):
        _auto_rodando = False
        try:
            import modo_vivo as _mv_conf
            _auto_rodando = bool(getattr(
                _mv_conf.obter_modo_vivo(),
                "_atualizacao_pc_em_andamento", False))
        except Exception:
            pass
        if getattr(self, "_atualizacao_pc_rodando", False) \
                or _auto_rodando:
            self.enviar_resposta_sistema(
                "Já tô cuidando das atualizações, Senhor "
                "— espera essa rodada terminar que eu te "
                "conto o resultado.")
            return
        self._atualizacao_pc_rodando = True
        self._turno_atualizacao_pc = getattr(
            self, "_turno_atual", None)

        def _rodar():
            try:
                import modo_vivo as _mv
                texto, total = _mv.obter_modo_vivo(
                    janela=self).conferir_atualizacoes_pc(
                        origem="chat")
            except Exception:
                texto, total = (
                    "Tropecei conferindo as atualizações, "
                    "Carlos — não mexi em nada e não vou "
                    "jurar quantas são. Diz 'atualiza o "
                    "pc' que eu tento de novo.", None)
            try:
                self.worker.atualizacao_pc_evento.emit({
                    "tipo": "conferencia", "texto": texto,
                    "total": total})
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _atualizar_pc_thread(self, total=None):
        if getattr(self, "_atualizacao_pc_rodando", False):
            self.enviar_resposta_sistema(
                "Já tô atualizando, Senhor — espera essa "
                "rodada terminar que eu te conto o "
                "resultado conferido.")
            return
        self._atualizacao_pc_rodando = True
        self._turno_atualizacao_pc = getattr(
            self, "_turno_atual", None)

        def _progresso(texto):
            try:
                self.worker.atualizacao_pc_evento.emit({
                    "tipo": "progresso", "texto": texto})
            except Exception:
                pass

        def _rodar():
            try:
                import modo_vivo as _mv
                texto = _mv.obter_modo_vivo(
                    janela=self).atualizar_pc(
                        origem="chat", progresso=_progresso)
            except Exception:
                texto = (
                    "Tropecei atualizando, Senhor — não "
                    "juro que atualizou. Diz 'atualiza o "
                    "pc' que eu confiro quantas sobraram.")
            try:
                self.worker.atualizacao_pc_evento.emit({
                    "tipo": "fim", "texto": texto})
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()


    def _pesquisa_thread(self, acao):
        def _rodar():
            payload = {"texto": "", "manchete": None}
            try:
                import pesquisa as _pesq
                if acao.get("tipo") == "pesquisar_noticia":
                    if self._pesquisador_noticia is not None:
                        resultados = \
                            self._pesquisador_noticia(
                                acao.get("consulta") or "")
                    else:
                        resultados = \
                            _pesq.pesquisar_noticias(
                                acao.get("consulta") or "")
                    payload["texto"] = \
                        _pesq.texto_resposta_noticias(
                            acao.get("rotulo") or "isso",
                            resultados)
                    if resultados:
                        payload["manchete"] = resultados[0]
                else:
                    if self._previsor_viagem is not None:
                        payload["texto"] = \
                            self._previsor_viagem(acao)
                    else:
                        payload["texto"] = \
                            _pesq.texto_previsao_viagem(
                                acao.get("destino") or {},
                                acao.get("data") or "")
            except Exception:
                payload["texto"] = (
                    "Tropecei na pesquisa agora, Senhor "
                    "— não vou inventar resposta. Tenta "
                    "de novo daqui a pouco.")
            try:
                self.worker.pesquisa_pronta.emit(payload)
            except Exception:
                pass
        threading.Thread(target=_rodar, daemon=True).start()

    def _ao_pesquisa_pronta(self, payload):
        texto = (payload or {}).get("texto") or ""
        manchete = (payload or {}).get("manchete")
        if manchete:
            try:
                import letreiro as _let
                item = _let.normalizar_manchete(manchete)
                _let.registrar_manchete_mostrada(item)
                self.acao_pendente = {
                    "tipo": "noticia_ler_ou_abrir",
                    "suave": True,
                    "precisa_confirmar": True,
                    "manchete": item}
            except Exception:
                pass
        if texto:
            self.enviar_resposta_sistema(texto)

    def _contar_vigiadas(self, manchetes):
        # Dourados/MS (gosto do Carlos): conta sem
        # esperar perguntar, sem spam (letreiro cuida
        # do dedupe/1 por dia).
        try:
            import letreiro as _let
            novas = _let.manchetes_vigiadas_novas(manchetes)
            for lugar, item in novas:
                _let.registrar_manchete_mostrada(item)
                meta = item.get("fonte") or "jornal"
                self.enviar_resposta_sistema(
                    "Senhor, apareceu coisa de %s/%s, "
                    "que você gosta: \"%s\" (%s). Se "
                    "quiser, diz 'abre essa notícia' "
                    "que eu abro pra você."
                    % (lugar["nome"], lugar["uf"],
                       item["titulo"], meta))
                try:
                    import memoria as _mem
                    _mem.registrar_aprendizado(
                        "lugar que o Carlos gosta",
                        "Carlos gosta do município de "
                        "Dourados, Mato Grosso do Sul; "
                        "contar notícias interessantes "
                        "de lá sem esperar perguntar, "
                        "sem spam.",
                        fonte="Carlos")
                except Exception:
                    pass
        except Exception:
            pass

    # ---------- v7.1.8: discreto/rotinas/casa/criacoes ----------
    def _armar_atalho_discreto(self):
        """Atalho global Ctrl+Alt+U (X11). Sem X11, fica sem
        atalho e o aviso honesto sai quando ele entrar no
        modo discreto; chat/Telegram sempre funcionam."""
        try:
            import modo_discreto as _md
            atalho = _md.AtalhoGlobalX11(
                lambda: self.worker.acao_v718.emit(
                    {"tipo": "discreto_alternar"}))
            self._atalho_discreto = atalho
            atalho.armar()
        except Exception:
            self._atalho_discreto = None
        if getattr(self, "_modo_discreto", False):
            self._aplicar_discreto(True, anunciar=False)

    def _aplicar_discreto(self, discreto, anunciar=True):
        """Some da frente / reaparece sem roubar foco: show()
        sem activateWindow, recolhido na pilula."""
        self._modo_discreto = bool(discreto)
        self._atualizar_pausa_papel()
        try:
            import modo_discreto as _md
            _md.salvar(self._modo_discreto)
        except Exception:
            pass
        if self._modo_discreto:
            try:
                self.timer_recolher.stop()
            except Exception:
                pass
            self.hide()
            if anunciar:
                atalho = getattr(self, "_atalho_discreto", None)
                if atalho is not None and atalho.armado:
                    volta = ("Volto com Ctrl+Alt+U, dizendo "
                             "'Ultron aparece' aqui ou no "
                             "Telegram.")
                else:
                    motivo = getattr(atalho, "motivo", "") or \
                        "atalho global indisponível"
                    volta = ("O atalho global não armou "
                             "neste PC (%s) — volto dizendo "
                             "'Ultron aparece' aqui ou no "
                             "Telegram." % motivo)
                self.enviar_resposta_sistema(
                    "Modo discreto, Senhor: sumi da frente, "
                    "mas continuo vivo aqui dentro "
                    "(Telegram, Modo Vivo e vigias ligados "
                    "seguem). " + volta, falar=False)
        else:
            self.expandido = False
            self._janela_expandida = False
            try:
                self.trocar_tela(0)
            except Exception:
                pass
            self._reclamp_janela()
            self.show()
            self._agendar_pintura_pilula()
            # Sem activateWindow/raise focando: nao rouba o
            # foco do programa que ele esta usando.
            if anunciar:
                self.enviar_resposta_sistema(
                    "Apareci, Senhor — de volta na pílula, "
                    "sem roubar seu foco.", falar=False)

    # ---------- print Qt thread principal (v7.9.3) --
    def _capturar_qt_principal(self, destino):
        """grabWindow de verdade: SO thread principal
        (o captura_pc confere o PNG depois)."""
        import captura_pc as _cap_qt
        # v7.12.2: print unico tambem mascara
        # segredo/URL/token/senha/e-mail antes e
        # restaura depois, sempre.
        restaurar = []
        try:
            restaurar = \
                self._mascarar_segredos_tela()
            self.repaint()
            app = QApplication.instance()
            if app is not None:
                app.processEvents()
            return _cap_qt.\
                capturar_tela_qt_principal(destino)
        finally:
            self._restaurar_mascara_tela(restaurar)

    def _ao_pedido_print_qt(self, pedido):
        """Roda na thread principal (sinal). Captura
        pra temporario proprio e so entrega se o
        pedido nao tiver estourado o timeout — captura
        atrasada nunca sobrescreve o fallback."""
        import os as _os_qt
        temporario = pedido.get("temporario") or ""
        try:
            with pedido["trava"]:
                cancelado = pedido.get("cancelado")
            if cancelado:
                pedido["resultado"] = (
                    False, "timeout", "pedido vencido")
                return
            resultado = self._capturar_qt_principal(
                temporario)
            with pedido["trava"]:
                if pedido.get("cancelado"):
                    pedido["resultado"] = (
                        False, "timeout",
                        "pedido vencido")
                else:
                    if resultado and resultado[0]:
                        _os_qt.replace(
                            temporario,
                            pedido["destino"])
                    pedido["resultado"] = resultado
        except Exception as exc:
            pedido["resultado"] = (
                False, "qt_falhou",
                "%s" % type(exc).__name__)
        finally:
            try:
                _os_qt.unlink(temporario)
            except Exception:
                pass
            pedido["evento"].set()

    def _capturar_tela_qt_seguro(self, destino,
                                 timeout=8):
        """Capturador Qt registrado: de thread
        secundaria, agenda na principal por sinal e
        espera com timeout; na principal, direto."""
        app = QApplication.instance()
        if app is not None and \
                QThread.currentThread() is app.thread():
            return self._capturar_qt_principal(destino)
        pedido = {
            "destino": destino,
            "temporario": destino + ".qt.png",
            "evento": threading.Event(),
            "trava": threading.Lock(),
            "cancelado": False,
            "resultado": None,
        }
        try:
            self.worker.print_qt_pedido.emit(pedido)
        except Exception as exc:
            return (False, "qt_indisponivel",
                    "ponte Qt falhou (%s)"
                    % type(exc).__name__)
        if not pedido["evento"].wait(
                max(1.0, float(timeout or 8))):
            with pedido["trava"]:
                pedido["cancelado"] = True
            return (False, "timeout",
                    "Qt nao respondeu na thread "
                    "principal")
        return pedido.get("resultado") or (
            False, "qt_falhou", "sem resultado do Qt")

    # ----- abre a pilula e tira print (v7.9.3) --
    def _abrir_pilula_ou_painel(self, mostrar):
        """Thread principal: acorda (inclusive do
        'dorme', ordem explicita dele) e mostra a
        pilula recolhida ou o painel Inicio nesta
        mesma instancia. Olhos nao sao tocados."""
        try:
            self.timer_recolher.stop()
        except Exception:
            pass
        if getattr(self, "_dormindo", False):
            self.acordar_agora(origem="comando",
                               anunciar=False)
        if mostrar == "painel":
            self.abrir_inicio_por_comando()
            return
        self._em_standby = False
        if getattr(self, "expandido", False):
            self.recolher()
        elif getattr(self, "stack", None) is not None \
                and self.stack.currentIndex() != 0:
            self.trocar_tela(0)
        self.show()
        self.raise_()
        try:
            self._atualizar_pilula()
        except Exception:
            pass
        try:
            self._forcar_pintura_pilula()
        except Exception:
            pass
        self.repaint()

    def _pilula_pintada(self, mostrar):
        """Conferencia real na thread principal:
        visivel, no estado pedido e com geometria
        assentada (nao no meio da animacao)."""
        try:
            if not self.isVisible():
                return False
            if self.width() <= 0 or self.height() <= 0:
                return False
            if mostrar == "painel":
                return bool(
                    getattr(self, "expandido", False)
                    and self.stack.currentIndex() == 1
                    and self.moldura.width() >= int(
                        getattr(self,
                                "largura_expandida",
                                0) or 0) - 60)
            return bool(
                not getattr(self, "expandido", False)
                and self.stack.currentIndex() == 0
                and self.moldura.width() <= int(
                    getattr(self, "largura_compacta",
                            360) or 360) + 60
                and self.moldura.height() <= int(
                    getattr(self, "altura_compacta",
                            36) or 36) + 60)
        except Exception:
            return False

    def _conferir_pintura_pilula(self, pedido):
        """Thread principal, via QTimer: repaint +
        processEvents e confere; espera minima pra
        pintar de verdade, com timeout honesto."""
        if pedido.get("cancelado"):
            return
        app = QApplication.instance()
        try:
            self.repaint()
            if app is not None:
                app.processEvents()
        except Exception:
            pass
        agora = _time.time()
        if agora - pedido["inicio"] >= 0.35 and \
                self._pilula_pintada(pedido["mostrar"]):
            pedido["resultado"] = (True, "")
            pedido["evento"].set()
            return
        if agora >= pedido["prazo"]:
            nome = ("painel Início"
                    if pedido["mostrar"] == "painel"
                    else "pílula")
            pedido["resultado"] = (
                False,
                "a %s não pintou na tela a tempo"
                % nome)
            pedido["evento"].set()
            return
        QTimer.singleShot(
            60, lambda: self._conferir_pintura_pilula(
                pedido))

    def _ao_pedido_pilula_print(self, pedido):
        """Thread principal (sinal): abre e agenda a
        conferencia de pintura sem bloquear a tela
        nem os olhos."""
        try:
            self._abrir_pilula_ou_painel(
                pedido["mostrar"])
        except Exception as exc:
            pedido["resultado"] = (
                False, "tropecei abrindo (%s)"
                % type(exc).__name__)
            pedido["evento"].set()
            return
        QTimer.singleShot(
            60, lambda: self._conferir_pintura_pilula(
                pedido))

    def _abrir_e_pintar_pilula(self, mostrar,
                               timeout=4.0):
        """Ponte segura pra thread do print: agenda
        abrir+pintar na principal e espera com
        timeout. Na principal, abre e confere com
        processEvents/repaint sem travar os olhos."""
        mostrar = "painel" if mostrar == "painel" \
            else "pilula"
        app = QApplication.instance()
        if app is not None and \
                QThread.currentThread() is app.thread():
            try:
                self._abrir_pilula_ou_painel(mostrar)
            except Exception as exc:
                return (False, "tropecei abrindo (%s)"
                        % type(exc).__name__)
            inicio = _time.time()
            prazo = inicio + max(1.0, float(timeout))
            while _time.time() < prazo:
                try:
                    self.repaint()
                    app.processEvents()
                except Exception:
                    pass
                if _time.time() - inicio >= 0.35 and \
                        self._pilula_pintada(mostrar):
                    return (True, "")
                _time.sleep(0.05)
            nome = ("painel Início"
                    if mostrar == "painel" else "pílula")
            return (False,
                    "a %s não pintou na tela a tempo"
                    % nome)
        pedido = {
            "mostrar": mostrar,
            "evento": threading.Event(),
            "cancelado": False,
            "resultado": None,
            "inicio": _time.time(),
            "prazo": _time.time()
            + max(1.0, float(timeout)),
        }
        try:
            self.worker.pilula_print_pedido.emit(pedido)
        except Exception as exc:
            return (False, "ponte da janela falhou "
                           "(%s)" % type(exc).__name__)
        if not pedido["evento"].wait(
                max(1.0, float(timeout)) + 1.0):
            pedido["cancelado"] = True
            nome = ("painel Início"
                    if mostrar == "painel" else "pílula")
            return (False,
                    "a %s não pintou na tela a tempo"
                    % nome)
        return pedido.get("resultado") or (
            False, "a janela não respondeu")

    # ----- print de todas as abas (v7.11.6) -----
    def _mascarar_segredos_tela(self):
        """v7.12.2 URGENTE (print real expos URL
        secreta da Agenda): antes de QUALQUER
        print, TODOS os campos de segredo/URL/
        token/senha/e-mail sensivel viram
        pontinhos — visivel ou nao — e voltam
        depois. Cofre nunca aberto/revelado.
        Devolve lista de restauracao."""
        import re as _re_mask
        padrao = _re_mask.compile(
            r"https?://\S+"
            r"|\b[\w.+-]+@[\w-]+\.[\w.-]+\b"
            r"|(sk[-_]|gsk_|AIza|gh[pousr]_|"
            r"github_pat_|xox[bap]-|nvapi-|glpat-|"
            r"AKIA)[A-Za-z0-9_\-]{8,}"
            r"|\b(senha|password|token|api[_ ]?key|"
            r"chave|segredo|credencial|private|"
            r"secreta?)\b\s*[:=]\s*\S+"
            r"|\b[A-Fa-f0-9]{32,}\b"
            r"|\S+\.ics\b", _re_mask.I)
        dicas = ("senha", "password", "token",
                 "chave", "cofre", "secret",
                 "segredo", "url", "ical",
                 "agenda", "email", "e-mail",
                 "mail", "login", "usuario",
                 "conta", "credencial", "private",
                 "secreta", "servidor", "host")
        restaurar = []
        try:
            campos = self.findChildren(QLineEdit)
        except Exception:
            campos = []
        for campo in campos:
            try:
                texto = campo.text() or ""
                if not texto:
                    continue
                dica = (campo.placeholderText()
                        or "").lower()
                nome = (campo.objectName()
                        or "").lower()
                sensivel = (
                    campo.echoMode()
                    == QLineEdit.Password
                    or padrao.search(texto)
                    or any(p in dica or p in nome
                           for p in dicas))
                if sensivel:
                    restaurar.append(
                        (campo, texto,
                         campo.echoMode()))
                    campo.setEchoMode(
                        QLineEdit.Password)
                    campo.setText("••••••")
            except Exception:
                pass
        for tipo_widget in (QTextEdit,
                            QPlainTextEdit, QLabel):
            try:
                widgets = self.findChildren(
                    tipo_widget)
            except Exception:
                widgets = []
            for widget in widgets:
                try:
                    if tipo_widget is QLabel:
                        texto = widget.text() or ""
                    else:
                        texto = widget.toPlainText()
                    if texto and padrao.search(texto):
                        restaurar.append(
                            (widget, texto, None))
                        mascarado = padrao.sub(
                            "••••••", texto)
                        if tipo_widget is QLabel:
                            widget.setText(mascarado)
                        else:
                            widget.setPlainText(
                                mascarado)
                except Exception:
                    pass
        return restaurar

    def _restaurar_mascara_tela(self, restaurar):
        for item in restaurar or []:
            try:
                widget, texto = item[0], item[1]
                eco = item[2] if len(item) > 2 \
                    else None
                if isinstance(widget, QLineEdit):
                    widget.setText(texto)
                    if eco is not None:
                        widget.setEchoMode(eco)
                elif isinstance(
                        widget, (QTextEdit,
                                 QPlainTextEdit)):
                    widget.setPlainText(texto)
                else:
                    widget.setText(texto)
            except Exception:
                pass

    def _passos_print_abas(self):
        """Cada aba/tela real, na ordem do menu +
        páginas da aba Ultron + Caderno + abas de
        Configurações + pílula por último."""
        passos = []

        def tela(indice, nome):
            return (nome, lambda i=indice, n=nome:
                    self.trocar_tela(i, n))

        passos.append(tela(1, "Início"))
        passos.append(tela(8, "Conversa"))
        passos.append(tela(2, "Memória"))
        passos.append(tela(5, "Música"))
        passos.append(tela(3, "Meu PC"))
        passos.append((
            "Ultron",
            lambda: (self.trocar_tela(7, "Ultron"),
                     self.mostrar_pagina_ultron(0))))
        passos.append((
            "Ultron — Papel vivo",
            lambda: (self.trocar_tela(7, "Ultron"),
                     self.mostrar_pagina_ultron(1))))
        passos.append((
            "Ultron — Voz",
            lambda: self.mostrar_voz_ultron()))
        passos.append(tela(10, "Proteção"))
        passos.append(tela(9, "Celular"))
        passos.append(tela(11, "Notícias"))
        passos.append(tela(15, "Casa"))
        passos.append((
            "Meu PC — Otimizar Windows",
            lambda: self.trocar_tela(
                19, "Otimizar Windows")))
        passos.append(tela(16, "Caderno"))
        try:
            import config_tela as _cfg_abas
            abas_config = list(_cfg_abas.ABAS)
        except Exception:
            abas_config = []
        for chave, rotulo, _m, _c in abas_config:
            passos.append((
                "Configurações — %s" % rotulo,
                lambda ch=chave:
                self.mostrar_configuracao(ch)))
        passos.append(("Pílula", None))
        return passos

    def _iniciar_print_abas(self, turno=None):
        if getattr(self, "_print_abas_rodando",
                   False):
            self.enviar_resposta_sistema(
                "Já tô tirando os prints das abas, "
                "Senhor — espera eu terminar essa "
                "rodada.", falar=False)
            return False
        import tempfile as _temp_abas
        self._print_abas_rodando = True
        self._print_abas_turno = turno
        # Estado anterior pra voltar igualzinho.
        tela_cfg = getattr(
            self, "tela_configuracoes", None)
        self._print_abas_anterior = {
            "expandido": bool(getattr(
                self, "expandido", False)),
            "tela": (self.stack.currentIndex()
                     if getattr(self, "stack", None)
                     else 0),
            "menu": getattr(
                self, "menu_ativo_texto", None),
            "config_aba": getattr(
                tela_cfg, "aba_atual", "painel"),
            "pagina_ultron": getattr(
                self, "_pagina_ultron", 0),
            "dormindo": bool(getattr(
                self, "_dormindo", False)),
            "discreto": bool(getattr(
                self, "_modo_discreto", False)),
            "modo": getattr(
                self, "entalho_modo", "mouse"),
        }
        # Modo clique TEMPORÁRIO (pedido dele): a
        # pílula/painel não fecha no hover enquanto
        # tira os prints; no fim restaura a escolha
        # dele (mouse/clicando) sem gravar nada.
        self.entalho_modo = "clicando"
        try:
            self.timer_recolher.stop()
        except Exception:
            pass
        self._atualizar_botoes_modo_entalho()
        if self._print_abas_anterior["dormindo"]:
            try:
                self.acordar_agora(
                    origem="print_abas",
                    anunciar=False)
            except Exception:
                pass
        self._modo_discreto = False
        try:
            self.show()
            self.raise_()
        except Exception:
            pass
        if not getattr(self, "expandido", False):
            try:
                self.expandir()
            except Exception:
                pass
        # v7.11.9: geometria travada durante os
        # prints. Foto real: so a Inicio veio certa,
        # outras abas recorte gigante borrado — a
        # moldura animada/redimensionada era maior
        # que a janela e o grab dela nao era a
        # janela inteira enquadrada.
        for _anim in ("anim_largura", "anim_largura_max",
                      "anim_altura", "anim_altura_max"):
            try:
                getattr(self, _anim).stop()
            except Exception:
                pass
        try:
            self._janela_expandida = True
            self.expandido = True
            self._reclamp_janela()
            self.moldura.setFixedSize(
                int(self.largura_expandida),
                int(self.altura_expandida))
            self.moldura.setGeometry(
                0, 0, int(self.largura_expandida),
                int(self.altura_expandida))
            if self.moldura.layout() is not None:
                self.moldura.layout().activate()
        except Exception:
            pass
        self._print_abas_passos = \
            self._passos_print_abas()
        self._print_abas_indice = 0
        self._print_abas_itens = []
        self._print_abas_falhas = []
        self._print_abas_pasta = \
            _temp_abas.mkdtemp(
                prefix="ultron-print-abas-")
        QTimer.singleShot(
            500, self._passo_print_abas)
        return True

    def _passo_print_abas(self):
        if not getattr(self, "_print_abas_rodando",
                       False):
            return
        passos = self._print_abas_passos
        indice = self._print_abas_indice
        if indice >= len(passos):
            self._terminar_print_abas()
            return
        rotulo, navegar = passos[indice]
        try:
            if navegar is None:
                # Pílula por último: fecha o painel
                # e espera assentar.
                self.recolher()
                self.trocar_tela(0)
                self.show()
                self._atualizar_pilula()
                self._forcar_pintura_pilula()
            else:
                navegar()
        except Exception as exc:
            self._print_abas_falhas.append(
                (rotulo, "tropecei abrindo (%s)"
                 % type(exc).__name__))
            self._print_abas_indice += 1
            QTimer.singleShot(
                120, self._passo_print_abas)
            return
        espera = 750 if navegar is None else 450
        QTimer.singleShot(
            espera,
            lambda r=rotulo: self
            ._capturar_print_aba(r))

    def _capturar_print_aba(self, rotulo):
        # v7.11.9: janela INTEIRA enquadrada, nao a
        # moldura animada. Geometria travada no
        # tamanho esperado (painel ou pilula),
        # layout assentado, grab da janela, dimensao
        # e proporcao conferidas contra o esperado
        # x DPR antes de aceitar; fora disso tenta
        # de novo uma vez e, se seguir fora, confessa
        # a aba em vez de mandar recorte borrado.
        # Envio redimensionado legivel pro Telegram.
        import print_abas as _pa_cap
        numero = self._print_abas_indice + 1
        destino = os.path.join(
            self._print_abas_pasta,
            "%02d-%s.png" % (
                numero, _pa_cap.slug(rotulo)))
        pilula = (rotulo == "Pílula")
        restaurar = []
        try:
            restaurar = self._mascarar_segredos_tela()
            if pilula:
                esperado = (
                    int(self.largura_compacta),
                    int(self.altura_compacta))
            else:
                esperado = (
                    int(self.largura_expandida),
                    int(self.altura_expandida))
            pixmap = None
            motivo = ""
            for _tentativa in range(2):
                try:
                    for _anim in (
                            "anim_largura",
                            "anim_largura_max",
                            "anim_altura",
                            "anim_altura_max"):
                        getattr(self, _anim).stop()
                except Exception:
                    pass
                try:
                    self.setFixedSize(*esperado)
                    self.moldura.setFixedSize(*esperado)
                    self.moldura.setGeometry(
                        0, 0, esperado[0], esperado[1])
                    if self.moldura.layout() \
                            is not None:
                        self.moldura.layout().activate()
                    if self.layout() is not None:
                        self.layout().activate()
                except Exception:
                    pass
                self.show()
                self.raise_()
                self.repaint()
                app = QApplication.instance()
                if app is not None:
                    app.processEvents()
                candidato = self.grab()
                if candidato is None or \
                        candidato.isNull():
                    motivo = "grab vazio"
                    continue
                try:
                    dpr = float(
                        candidato.devicePixelRatio())
                except Exception:
                    dpr = 1.0
                ok, motivo = _pa_cap.validar_dimensoes(
                    candidato.width(),
                    candidato.height(),
                    esperado[0], esperado[1], dpr)
                if ok:
                    pixmap = candidato
                    break
            if pixmap is None:
                raise RuntimeError(
                    motivo or "print fora do quadro")
            # Legivel no Telegram sem borrar: painel
            # ate 1600 de largura; pilula amplia.
            larg_envio, alt_envio = \
                _pa_cap.tamanho_envio(
                    pixmap.width(), pixmap.height(),
                    pilula=pilula)
            if (larg_envio, alt_envio) != (
                    pixmap.width(), pixmap.height()):
                pixmap = pixmap.scaled(
                    larg_envio, alt_envio,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation)
            if not pixmap.save(destino, "PNG"):
                raise RuntimeError("salvar print")
            if os.path.getsize(destino) <= 0:
                raise RuntimeError("print vazio")
            self._print_abas_itens.append(
                (numero, rotulo, destino))
        except Exception as exc:
            self._print_abas_falhas.append(
                (rotulo, "não capturei enquadrado "
                 "(%s)" % str(exc)[:80]))
        finally:
            self._restaurar_mascara_tela(restaurar)
        self._print_abas_indice += 1
        QTimer.singleShot(120, self._passo_print_abas)

    def _folha_contato_print_abas(self, destino):
        """1 foto de contato pro Telegram (sem
        flood): grade com todas as abas."""
        itens = self._print_abas_itens
        if not itens:
            return False
        from PyQt5.QtGui import QPixmap as _QPixmap
        colunas = 4
        larg, alt, rot = 320, 210, 22
        linhas = (len(itens) + colunas - 1) // colunas
        folha = _QPixmap(colunas * larg,
                         linhas * (alt + rot))
        folha.fill(QColor("#121316"))
        pintor = QPainter(folha)
        try:
            pintor.setPen(QColor("#f4f4f5"))
            for i, (_n, rotulo, caminho) in \
                    enumerate(itens):
                x = (i % colunas) * larg
                y = (i // colunas) * (alt + rot)
                mini = _QPixmap(caminho)
                if not mini.isNull():
                    pintor.drawPixmap(
                        x, y, mini.scaled(
                            larg, alt,
                            Qt.KeepAspectRatio,
                            Qt.SmoothTransformation))
                pintor.drawText(
                    x + 6, y + alt + 16,
                    "%02d %s" % (_n, rotulo))
        finally:
            pintor.end()
        return bool(folha.save(destino, "PNG"))

    def _terminar_print_abas(self):
        anterior = getattr(
            self, "_print_abas_anterior", {}) or {}
        itens = list(self._print_abas_itens)
        falhas = list(self._print_abas_falhas)
        pasta = self._print_abas_pasta
        turno = getattr(self, "_print_abas_turno",
                        None)
        # Restaura modo dele + estado anterior.
        self.entalho_modo = anterior.get(
            "modo", "mouse")
        self._atualizar_botoes_modo_entalho()
        try:
            self.timer_recolher.stop()
        except Exception:
            pass
        try:
            if anterior.get("expandido"):
                if not getattr(self, "expandido",
                               False):
                    self.expandir()
                tela = anterior.get("tela") or 1
                if tela == 12:
                    self.mostrar_configuracao(
                        anterior.get("config_aba")
                        or "painel")
                elif tela == 7:
                    self.trocar_tela(7, "Ultron")
                    self.mostrar_pagina_ultron(
                        anterior.get(
                            "pagina_ultron") or 0)
                elif tela:
                    self.trocar_tela(
                        tela, anterior.get("menu"))
            else:
                self.recolher()
                self.trocar_tela(0)
            if anterior.get("discreto"):
                self._aplicar_discreto(
                    True, anunciar=False)
            elif anterior.get("dormindo"):
                self.dormir_agora(origem="print_abas")
        except Exception:
            pass
        self._print_abas_rodando = False
        modo_txt = (
            "voltei pro seu modo passando o mouse"
            if anterior.get("modo") == "mouse"
            else "seu modo clicando continua")
        contato = os.path.join(pasta, "contato.png")
        contato_ok = False
        try:
            contato_ok = bool(
                itens and self
                ._folha_contato_print_abas(contato))
        except Exception:
            contato_ok = False
        servico = getattr(
            self, "servico_telegram", None)
        enviar = (servico.enviar_foto_resposta
                  if servico is not None and hasattr(
                      servico, "enviar_foto_resposta")
                  else None)

        def _rodar():
            # v7.11.6 (pedido dele): prints direto
            # no Telegram em albuns ordenados com
            # legenda aba/versao, pilula por ultimo,
            # indice curto; correio so indice leve.
            # Telegram falhou (tudo ou parte): confessa
            # e o pacote pesado vai pro correio como
            # reserva, pra Muse nao ficar sem ver.
            import print_abas as _pa
            import correio as _correio_abas
            agora = datetime.now()
            versao = ""
            try:
                versao = modulo_reiniciar. \
                    versao_instalada()
            except Exception:
                pass
            total = len(itens)
            album = [
                (caminho,
                 _pa.legenda_item(n, total, rotulo,
                                  versao))
                for n, rotulo, caminho in itens]
            indice_curto = _pa.texto_indice_curto(
                versao, agora,
                [(n, r, c) for n, r, c in itens],
                falhas, destino="Telegram")
            resultado_album = {
                "enviadas": 0, "total": total,
                "lotes": 0,
                "falhas": list(range(total))}
            enviar_album = (
                servico.enviar_album_resposta
                if servico is not None and hasattr(
                    servico, "enviar_album_resposta")
                else None)
            if enviar_album is not None and album:
                try:
                    # Indice curto abre o envio; se o
                    # texto falhar, o album ainda vai.
                    try:
                        servico.enviar_resposta(
                            indice_curto)
                    except Exception:
                        pass
                    resultado_album = \
                        enviar_album(album) or \
                        resultado_album
                except Exception:
                    pass
            elif enviar is not None and album:
                # Servico antigo sem album: foto a
                # foto na ordem, legenda igual.
                enviadas = 0
                falhas_envio = []
                for i, (caminho, legenda) in \
                        enumerate(album):
                    try:
                        foi = bool(enviar(caminho,
                                         legenda))
                    except Exception:
                        foi = False
                    if foi:
                        enviadas += 1
                    else:
                        falhas_envio.append(i)
                resultado_album = {
                    "enviadas": enviadas,
                    "total": total, "lotes": total,
                    "falhas": falhas_envio}
            enviadas = int(resultado_album.get(
                "enviadas") or 0)
            tudo_foi = bool(total) and \
                enviadas >= total
            arquivos = [
                (caminho, _pa.slug(rotulo))
                for _n, rotulo, caminho in itens]
            nomes_previstos = [
                "print-abas-%s-%02d-%s.png" % (
                    agora.strftime("%Y%m%d-%H%M%S"),
                    i + 1, slug)
                for i, (_c, slug)
                in enumerate(arquivos)]
            indice = _pa.texto_indice(
                versao, agora,
                [(n, r, nomes_previstos[i])
                 for i, (n, r, _c)
                 in enumerate(itens)],
                falhas)
            if tudo_foi:
                # Correio so o indice leve, sem
                # duplicar o pacote pesado.
                resultado = _correio_abas. \
                    postar_indice_prints(
                        indice_curto, agora=agora)
                reserva = False
            else:
                # Reserva: pacote completo no correio.
                resultado = _correio_abas. \
                    postar_pacote_prints(
                        arquivos, indice, agora=agora)
                reserva = True
            pilula_txt = (
                " + pílula" if any(
                    r == "Pílula"
                    for _n, r, _c in itens) else "")
            if tudo_foi:
                texto = (
                    "Pronto, Senhor: mandei %d prints "
                    "de todas as abas%s aqui no "
                    "Telegram, em ordem e com legenda "
                    "de cada aba, pra Muse olhar e "
                    "corrigir bugs sem abrir o "
                    "correio. Lá deixei só o índice "
                    "leve. Usei o modo clique "
                    "temporário pra pílula não fechar "
                    "no meio e %s."
                    % (total, pilula_txt, modo_txt))
                if not resultado.get("postado"):
                    texto += (
                        " Só o índice do correio não "
                        "subiu (%s), mas os prints "
                        "foram."
                        % (resultado.get("erro")
                           or "correio falhou"))
            elif enviadas:
                texto = (
                    "Mandei %d de %d prints no "
                    "Telegram, Senhor — o resto não "
                    "foi, então deixei o pacote "
                    "completo no correio como reserva "
                    "pra Muse (%s). %s."
                    % (enviadas, total,
                       "subiu" if resultado.get(
                           "postado") else
                       resultado.get("erro")
                       or "correio também falhou",
                       modo_txt.capitalize()))
            else:
                texto = (
                    "Não consegui mandar os prints "
                    "no Telegram, Senhor, então deixei "
                    "o pacote completo no correio "
                    "como reserva pra Muse (%s). "
                    "%s."
                    % ("subiu" if resultado.get(
                        "postado") else
                       resultado.get("erro")
                       or "correio também falhou",
                       modo_txt.capitalize()))
            if falhas:
                texto += (
                    " Não consegui: %s."
                    % ", ".join(
                        "%s (%s)" % f
                        for f in falhas))
            try:
                self._registrar_diario_tema(
                    "print_abas",
                    "Print de todas as abas: %d "
                    "prints, %d no Telegram, %d "
                    "falhas de captura, correio %s"
                    % (total, enviadas, len(falhas),
                       "indice leve" if not reserva
                       and resultado.get("postado")
                       else "reserva pacote"
                       if reserva and resultado.get(
                           "postado") else "falhou"),
                    motivo="pedido do Senhor; modo "
                           "clique temporario, "
                           "segredos mascarados")
            except Exception:
                pass
            if tudo_foi and servico is not None:
                try:
                    servico.enviar_resposta(texto)
                except Exception:
                    pass
            try:
                shutil.rmtree(pasta,
                              ignore_errors=True)
            except Exception:
                pass
            try:
                self.worker.acao_v718.emit({
                    "tipo": "texto", "texto": texto,
                    "turno": (None if tudo_foi
                              else turno),
                    "manter_tela": turno is not None})
            except Exception:
                pass

        threading.Thread(
            target=_rodar, daemon=True,
            name="ultron-print-abas").start()

    def _ao_acao_v718(self, evento):
        evento = evento or {}
        tipo = evento.get("tipo")
        if evento.get("turno") is not None:
            # Resposta volta pro celular se o pedido veio
            # do Telegram (mesmo turno da Conversa).
            self._turno_atual = evento["turno"]
        if tipo == "lab_wifi_texto":
            prova = evento.get("prova") or {}
            if prova.get("senha"):
                # Prova SO na tela local: dialogo,
                # nada em Conversa/Diario/Telegram.
                try:
                    caixa = QMessageBox(self)
                    caixa.setWindowTitle(
                        "Laboratório Wi-Fi — prova")
                    caixa.setText(
                        "Entrei na rede %s, Senhor."
                        "\nSenha: %s\n\nSó aqui "
                        "na tela, como prova. Já "
                        "saí da conexão de teste."
                        % (prova.get("ssid"),
                           prova.get("senha")))
                    caixa.exec_()
                except Exception:
                    pass
            if evento.get("texto"):
                self.enviar_resposta_sistema(
                    evento["texto"], falar=False)
            return
        if tipo == "tailscale_auth":
            # Link SO na tela do PC, thread da tela.
            try:
                import casa_tailscale as _ts_auth
                _ts_auth._dialogo_auth_qt(
                    evento.get("url") or "")
            except Exception:
                self.enviar_resposta_sistema(
                    "Não consegui abrir a janelinha "
                    "do tailscale aqui no PC, Senhor "
                    "— o link tá no Log do app na "
                    "casa. Não mando link pelo "
                    "Telegram.", falar=False)
            return
        if tipo == "discreto_alternar":
            self._aplicar_discreto(
                not getattr(self, "_modo_discreto", False))
            return
        if tipo == "discreto":
            pedido = evento.get("pedido")
            if pedido == "entrar":
                self._aplicar_discreto(True)
            elif pedido == "sair":
                self._aplicar_discreto(False)
            else:
                self.enviar_resposta_sistema(
                    "Tô em modo discreto, Senhor — sumido "
                    "da frente, vivo aqui dentro. Diz "
                    "'Ultron aparece' ou Ctrl+Alt+U."
                    if getattr(self, "_modo_discreto", False)
                    else "Tô visível na pílula, Senhor. Diz "
                    "'modo discreto' que eu sumo da frente.",
                    falar=False)
            return
        if tipo == "github_estado":
            # Diario nao tentou: so refresca o
            # cartao (sai do "enviando"), sem texto.
            self._sincronizar_cartao_github()
            return
        if tipo == "video_telegram":
            self._ao_evento_video_telegram(evento)
            return
        if tipo == "casa_resumo_agendar":
            agrupador = getattr(self, "_agrupador_casa", None)
            if agrupador is not None:
                QTimer.singleShot(
                    int(agrupador.janela_s * 1000) + 500,
                    self._enviar_resumo_casa)
            return
        if tipo == "criacao_pronta":
            # Codigo gerado guardado; abrir/executar so com
            # o sim explicito (acao pendente de sempre).
            self.acao_pendente = {
                "tipo": "criacao_abrir",
                "caminho": evento.get("caminho") or "",
                "criacao_tipo": evento.get("criacao_tipo")
                or "script"}
            self.enviar_resposta_sistema(
                evento.get("texto") or "Criação pronta, "
                "Carlos.", falar=False)
            return
        if evento.get("texto"):
            # Estado do cartao Upload GitHub pode
            # ter mudado (v7.7.8): refresca aqui, na
            # thread da tela.
            try:
                self._atualizar_cartoes_inicio()
            except Exception:
                pass
            if evento.get("manter_tela"):
                self.adicionar_mensagem_ultron(
                    evento["texto"])
            else:
                self.enviar_resposta_sistema(
                    evento["texto"], falar=False)

    def _enviar_resumo_casa(self):
        agrupador = getattr(self, "_agrupador_casa", None)
        if agrupador is None:
            return
        texto = agrupador.resumo_se_venceu(forcar=True)
        if texto:
            self._ultimo_alerta_casa = _time.time()
            self._avisar_telegram(texto, urgente=True)
            self.enviar_resposta_sistema(texto, falar=False)


    def _avaliar_chegada_sinais(self, nome_rosto):
        try:
            import casa_ha as _casa
            cfg = _casa.carregar_config()
            celular = (cfg.get("celular_nome") or "").strip()
            if not celular or not nome_rosto:
                return False
            if _time.time() - getattr(
                    self, "_ultima_chegada_casa", 0.0) < 7200:
                return False
            presente = False
            try:
                import respostas_locais as _rl
                for aparelho in _rl._aparelhos_rede() or []:
                    nome_ap = _rl._nome_aparelho(aparelho)
                    if aparelho.get("presente") and \
                            celular.lower() in nome_ap.lower():
                        presente = True
                        break
            except Exception:
                presente = False
            decisao = _casa.decidir_chegada(
                {"celular_no_wifi": presente,
                 "rosto_conhecido": True,
                 "rosto_nome": nome_rosto}, cfg=cfg)
            if not decisao["chegou"]:
                return False
            self._ultima_chegada_casa = _time.time()
            try:
                import sensores_casa as _sens_ctx3
                _sens_ctx3.registrar_contexto(
                    "chegada_conhecida")
            except Exception:
                pass
            try:
                self._motor_vivo().registrar(
                    "casa_chegada",
                    "Chegada detectada por sinais (%s)"
                    % "; ".join(decisao["motivos"]),
                    motivo="celular no Wi-Fi + rosto + "
                    "horario", origem="casa")
            except Exception:
                pass
            self.worker.acao_v718.emit(
                {"tipo": "texto",
                 "texto": "Bem-vindo de volta, Senhor — "
                 "vi seu celular no Wi-Fi e seu rosto na "
                 "câmera. Ligando a cena 'Cheguei'."})
            self._cena_thread()
            return True
        except Exception:
            return False

    def _motor_vivo(self):
        import modo_vivo as _mv
        servico = getattr(_mv, "_servico", None)
        return servico.motor if servico is not None \
            else _mv.MotorModoVivo()

    def _executar_acao_catalogo(self, nome, parametros,
                                motivo):
        entrada = self._motor_vivo().executar_acao(
            nome, parametros or {}, motivo=motivo,
            origem="manual")
        if entrada is None:
            return ""
        return entrada.get("titulo") or ""

    def _acao_rotina(self, acao_id):
        """Executor de uma acao do catalogo de rotinas.
        Devolve texto do que realmente aconteceu ('' =
        tropeco, o relatorio confessa). Roda em thread."""
        if acao_id == "clima":
            import comandos as _cmd
            return _cmd._clima_itaguai()
        if acao_id == "noticias":
            import letreiro as _let
            cache = _let.carregar_cache_noticias()
            manchetes = (cache or {}).get("manchetes") or []
            if not manchetes:
                return ("Manchetes: nenhuma guardada ainda "
                        "— abre a tela Notícias que eu busco.")
            linhas = ["Manchetes do Jornal do Dia:"]
            for m in manchetes[:3]:
                linhas.append("• %s" % (
                    m.get("titulo") or m.get("title") or ""))
            return "\n".join(linhas)
        if acao_id == "agenda":
            import comandos as _cmd
            return _cmd._agenda_no_chat()
        if acao_id == "briefing":
            import briefing as _briefing
            return _briefing.texto_ultimo()
        if acao_id == "saude_pc":
            import saude_pc as _saude
            return _saude.texto_saude()
        if acao_id == "musica":
            return self._executar_acao_catalogo(
                "abrir_aplicativo", {"app": "spotify"},
                "rotina: tocar musica") or \
                "Não achei o Spotify pra abrir agora."
        if acao_id == "organizar_downloads":
            return self._executar_acao_catalogo(
                "organizar_downloads", {},
                "rotina do Carlos") or \
                "Downloads já organizado, nada solto."
        if acao_id in ("abrir_navegador", "abrir_arquivos",
                       "abrir_terminal", "abrir_editor",
                       "abrir_spotify"):
            app = {"abrir_navegador": "navegador",
                   "abrir_arquivos": "arquivos",
                   "abrir_terminal": "terminal",
                   "abrir_editor": "editor de texto",
                   "abrir_spotify": "spotify"}[acao_id]
            return self._executar_acao_catalogo(
                "abrir_aplicativo", {"app": app},
                "rotina do Carlos") or \
                "Não consegui abrir %s agora." % app
        if acao_id == "cena_cheguei":
            return self._executar_cena_cheguei()
        if acao_id == "modo_discreto":
            self.worker.acao_v718.emit(
                {"tipo": "discreto", "pedido": "entrar"})
            return "Entrando no modo discreto."
        return ""

    def _executar_cena_cheguei(self):
        """Cena Casa: parte HA (se conectado) + parte local
        configurada. Conta honesto o que fez e o que espera
        o HAOS. Roda em thread (rede local curta)."""
        import casa_ha as _casa
        cfg = _casa.carregar_config()
        escolhidas = cfg.get("cena_acoes") or []
        partes = []
        try:
            import sensores_casa as _sens_cena
            _sens_cena.registrar_contexto("chegada_conhecida")
            sinal = _sens_cena.obter_servico().motor \
                .sinal_portao()
            if sinal.get("aberto"):
                partes.append(
                    "Portão: aberto há %s (sensor)."
                    % _sens_cena._fmt_duracao(
                        sinal.get("desde_s") or 0))
        except Exception:
            pass
        if any(a in _casa.ACOES_HA for a in escolhidas):
            ok, texto_ha = _casa.chamar_cena_ha(cfg=cfg)
            partes.append(texto_ha if ok else
                          "Casa: " + texto_ha)
        for acao in escolhidas:
            if acao == "musica":
                partes.append(self._acao_rotina("musica"))
            elif acao == "clima":
                partes.append(self._acao_rotina("clima"))
            elif acao == "briefing":
                partes.append(self._acao_rotina("briefing"))
        partes = [p for p in partes if p]
        return "\n".join(partes) or \
            "Cena 'Cheguei' sem ação configurada, Senhor — " \
            "monta ela na tela Casa."

    def _rotina_thread(self, rotina):
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))

        def _rodar():
            try:
                import rotinas_gatilho as _rg
                resultado = _rg.executar(
                    rotina, self._acao_rotina)
                texto = _rg.texto_resultado(rotina, resultado)
                try:
                    self._motor_vivo().registrar(
                        "rotina_gatilho",
                        "Rotina '%s' executada pelo gatilho "
                        "'%s'" % (rotina.get("nome"),
                                  rotina.get("gatilho")),
                        motivo="palavra-gatilho do Carlos",
                        resultado="%d ação(ões) feita(s), "
                        "%d tropeço(s)" % (
                            len(resultado["feitos"]),
                            len(resultado["tropecos"])),
                        origem="manual")
                except Exception:
                    pass
            except Exception:
                texto = ("Tropecei na rotina, Senhor — "
                         "não vou fingir que fiz tudo. "
                         "Tenta de novo.")
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()

    def _cena_thread(self):
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))

        def _rodar():
            try:
                texto = self._executar_cena_cheguei()
            except Exception:
                texto = ("Tropecei na cena 'Cheguei', "
                         "Carlos — nada confirmado.")
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()

    def _casa_estado_thread(self, conectar=False,
                            rotulo="Casa"):
        turno_casa = getattr(self, "_turno_atual", None)
        self._fila_autoconserto_turnos.append(turno_casa)

        def _rodar():
            try:
                import casa_ha as _casa
                # v7.3.4: "conecte ao home assistent" e
                # local — estado real + guia do token,
                # nunca relatorio de cerebro morto.
                texto = (_casa.texto_conectar_ha(
                             rotulo=rotulo)
                         if conectar
                         else _casa.texto_estado())
            except Exception:
                texto = ("Não consegui conferir a Casa "
                         "agora, Senhor.")
            try:
                if conectar:
                    # Casa aberta na frente dele: o
                    # estado/guia entra na Conversa sem
                    # arrancar ele da tela Casa.
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": texto,
                        "turno": turno_casa,
                        "manter_tela": True})
                else:
                    self.worker.autoconserto_pronto.emit(
                        texto)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()

    def _tailscale_thread(self, pedido):
        """v7.16.5: ack ja dado; progresso, falha e
        conclusao voltam pro turno de origem, nunca
        silencio. Link de autorizacao abre SO na
        tela do PC (sinal -> thread da tela)."""
        turno_ts = getattr(self, "_turno_atual", None)
        def _emitir(texto):
            try:
                self.worker.acao_v718.emit({
                    "tipo": "texto", "texto": texto,
                    "turno": turno_ts})
            except Exception:
                pass
        def _dialogo_local(url):
            try:
                self.worker.acao_v718.emit({
                    "tipo": "tailscale_auth",
                    "url": url, "turno": turno_ts})
                return True
            except Exception:
                return False
        def _rodar_ts():
            try:
                import casa_ha as _casa_ts
                _servico_tg = getattr(
                    self, "servico_telegram", None)
                pedido2 = dict(
                    pedido or {},
                    dialogo_auth=_dialogo_local,
                    progresso=_emitir,
                    enviar_link_telegram=(
                        _servico_tg.enviar_link_dono
                        if _servico_tg is not None
                        and hasattr(
                            _servico_tg,
                            "enviar_link_dono")
                        else None),
                    apagar_link_telegram=(
                        _servico_tg.apagar_link_dono
                        if _servico_tg is not None
                        and hasattr(
                            _servico_tg,
                            "apagar_link_dono")
                        else None),
                               origem=("telegram" if
                                       turno_ts else "pc"))
                texto = _casa_ts.executar_pedido(pedido2)
                if not str(texto or "").strip():
                    texto = ("Falei com a casa, Senhor, "
                             "mas ela não confirmou o "
                             "tailscale — não vou "
                             "fingir que instalou.")
            except Exception as exc:
                texto = ("Tropecei instalando o "
                         "tailscale na casa, Senhor "
                         "(%s) — nada confirmado."
                         % str(exc)[:80])
            _emitir(texto)
        threading.Thread(target=_rodar_ts, daemon=True,
                         name="ultron-tailscale").start()

    def _casa_pedido_thread(self, pedido):
        """Casa viva em thread: so pelo assistente
        da casa (v7.7.4), sem fallback direto.
        Diario so com o que aconteceu, sem token."""
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))

        def _rodar():
            try:
                import casa_ha as _casa
                texto = _casa.executar_pedido(pedido)
                if not str(texto or "").strip():
                    # v7.13.8 anti-silencio: thread
                    # da casa nunca volta muda.
                    texto = ("Falei com a casa, "
                             "Senhor, mas ela não me "
                             "devolveu confirmação — "
                             "não vou fingir que fez. "
                             "Tenta de novo daqui a "
                             "pouco.")
            except Exception:
                texto = ("Tropecei falando com a casa, "
                         "Senhor — nada confirmado.")
            try:
                self._motor_vivo().registrar(
                    "casa_ha", texto[:200],
                    motivo="comando de casa do Carlos",
                    origem="casa")
            except Exception:
                pass
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()


    def _religar_olhos_casa(self):
        def _rodar():
            try:
                import olhos_casa as _oc
                _ok, texto = \
                    _oc.religar_se_estava_ativo()
                if texto:
                    self.enviar_resposta_sistema(
                        texto, falar=False)
            except Exception:
                pass
        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _reaplicar_robo_terminal(self):
        def _rodar():
            try:
                import casa_ha as _casa_r
                import terminal_casa as _term_r
                cfg_r = _casa_r.carregar_config()
                host_r = _casa_r.ClienteHA(
                    cfg_r).host
                texto_r = _term_r.garantir_robo(
                    host_r)
                if texto_r:
                    self.enviar_resposta_sistema(
                        texto_r, falar=False)
            except Exception:
                pass
        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _iniciar_vigia_casa(self):
        """Cache do HA em segundo plano (v7.3.1): so
        acorda a rede se houver token; dispositivo novo
        avisa uma vez na Conversa, sem spam.
        v7.3.5: vigia do mapa da familia junto — chegada/
        saida de casa e trabalho, proposta de lugar,
        fora do padrao e pessoa nova, SO no Telegram
        dele (Diario registra, sem coordenada)."""
        try:
            import casa_ha as _casa

            def _ao_evento_casa(texto, anunciar):
                # Diario honesto resumido sempre;
                # Conversa so anuncio curto 1x.
                try:
                    self._motor_vivo().registrar(
                        "casa_ha", texto[:200],
                        motivo="varredura HA sempre "
                               "ligada (v7.6.8)",
                        origem="casa")
                except Exception:
                    pass
                if anunciar:
                    self.worker.acao_v718.emit(
                        {"tipo": "texto",
                         "texto": texto})

            _casa.cache().iniciar_vigia(
                ao_novo=lambda texto:
                self.worker.acao_v718.emit(
                    {"tipo": "texto", "texto": texto}),
                ao_evento=_ao_evento_casa)
            if getattr(self, "_dormindo", False):
                _casa.cache().definir_pausado_sono(True)
        except Exception:
            pass
        try:
            # Modo defesa (v7.11.7): auditoria leve
            # a cada 30 min se ligado; alerta so o
            # importante, Diario registra. Dormindo
            # nao audita (olhos fechados por ordem).
            self._timer_defesa = QTimer(self)
            self._timer_defesa.setInterval(30 * 60 * 1000)
            self._timer_defesa.timeout.connect(
                self._auditoria_defesa_periodica)
            self._timer_defesa.start()
            # v7.11.9 etapa 1: vigia leve de rede a
            # cada 3 min; aparelho novo alerta no
            # Telegram na hora (1x por episodio).
            self._timer_vigia_rede = QTimer(self)
            self._timer_vigia_rede.setInterval(
                3 * 60 * 1000)
            self._timer_vigia_rede.timeout.connect(
                self._vigia_rede_periodica)
            self._timer_vigia_rede.start()
        except Exception:
            pass
        try:
            import mapa_familia as _mapa
            _mapa.obter_vigia(
                ao_avisar=self._ao_aviso_mapa_familia
            ).iniciar()
        except Exception:
            pass

    def _auditoria_defesa_periodica(self):
        if getattr(self, "_dormindo", False):
            return
        def _rodar():
            try:
                import defesa_casa as _defesa
                if not _defesa.esta_ligado():
                    return
                _defesa.auditar(
                    fontes=_defesa.fontes_reais(),
                    alertar=lambda t:
                    self._avisar_telegram(t),
                    registrar=lambda titulo, res:
                    self._motor_vivo().registrar(
                        "defesa_casa", titulo,
                        resultado=res,
                        origem="defesa"))
            except Exception:
                pass
        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _vigia_rede_periodica(self):
        if getattr(self, "_dormindo", False):
            return

        def _rodar():
            try:
                import defesa_casa as _defesa
                import defesa_rede as _dr
                if not _defesa.esta_ligado():
                    return
                leitura = _dr.ler_agora(
                    descoberta=lambda: [])
                _dr.vigiar_novos(
                    leitura,
                    alertar=lambda t:
                    self._avisar_telegram(t))
            except Exception:
                pass
        threading.Thread(target=_rodar,
                         daemon=True).start()

    def _ao_aviso_mapa_familia(self, texto):
        try:
            self._motor_vivo().registrar(
                "mapa_familia", texto[:200],
                motivo="mapa da familia (aviso so no "
                       "Telegram, sem coordenada)",
                origem="casa")
        except Exception:
            pass
        self._avisar_telegram(texto, urgente=False)

    def _mapa_familia_thread(self, acao):
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))
        tipo = (acao or {}).get("tipo")

        def _rodar():
            try:
                import mapa_familia as _mapa
                if tipo == "mapa_familia_ensinar":
                    pedido = {"tipo": "confirmar_lugar",
                              "pessoa": acao.get("pessoa"),
                              "lugar_tipo":
                                  acao.get("lugar_tipo"),
                              "aceita": True,
                              "ensinar_agora": True}
                    import casa_ha as _casa
                    ok, dados = _casa.ClienteHA().estados()
                    if not ok:
                        texto = str(dados)
                    else:
                        texto, _a = _mapa.executar_comando(
                            pedido, estados=dados)
                else:
                    texto = _mapa.texto_status(
                        acao.get("pessoa"))
            except Exception:
                texto = ("Tropecei lendo o mapa da "
                         "família, Senhor — não invento "
                         "onde ninguém tá. Tenta de novo "
                         "ou olha Casa > Mapa da família.")
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()

    def _auditoria_wifi_thread(self, acao):
        """Auditoria Wi-Fi defensiva (v7.2.1) em thread:
        auditar (trava de escopo no motor), marcar minha
        rede, adaptador, carta pra Muse, wifit3 externo.
        Resultado honesto na Conversa; Diario registra a
        auditoria feita (sem senha, sem BSSID)."""
        self._fila_autoconserto_turnos.append(
            getattr(self, "_turno_atual", None))
        pedido = (acao or {}).get("pedido") or "auditar"
        confirmado = bool((acao or {}).get("confirmado"))

        def _rodar():
            try:
                import auditoria_wifi as _aw
                if pedido == "marcar":
                    texto = _aw.marcar_minha_rede()["texto"]
                elif pedido == "adaptador":
                    texto = _aw.texto_adaptador()
                elif pedido == "carta":
                    texto = _aw.mandar_carta()
                elif pedido == "wifit3":
                    texto = _aw.abrir_wifit3_externo(
                        confirmado=confirmado)["texto"]
                else:
                    texto = _aw.auditar(
                        confirmado=confirmado)["texto"]
            except Exception:
                texto = ("Tropecei na auditoria Wi-Fi, "
                         "Carlos — nada foi auditado nem "
                         "mandado. Tenta de novo, ou olha "
                         "a tela Casa > Auditoria Wi-Fi.")
            try:
                self.worker.autoconserto_pronto.emit(texto)
            except Exception:
                pass

        threading.Thread(target=_rodar, daemon=True).start()

    def _criacao_thread(self, pedido):
        """Gera com o cerebro (failover de sempre), salva em
        ~/Ultron-criacoes e pede o sim. Nunca executa."""
        turno = getattr(self, "_turno_atual", None)

        def _rodar():
            try:
                import criacoes as _criacoes
                prompt = _criacoes.prompt_geracao(
                    pedido["tipo"], pedido["pedido"])
                registro = {"provedor": "ollama"}
                resposta = self._chamar_cerebro_chat(
                    prompt, registro)
                codigo = _criacoes.extrair_codigo(resposta)
                if not codigo:
                    texto = (
                        "Não consegui gerar %s agora, "
                        "Carlos — meu cérebro não devolveu "
                        "código de verdade e eu não salvo "
                        "arquivo vazio fingindo. Tenta de "
                        "novo daqui a pouco." % (
                            "a página"
                            if pedido["tipo"] == "pagina"
                            else "o script"))
                    self.worker.acao_v718.emit(
                        {"tipo": "texto", "texto": texto,
                         "turno": turno})
                    return
                caminho = _criacoes.salvar(
                    pedido["tipo"], pedido["pedido"], codigo)
                try:
                    self._motor_vivo().registrar(
                        "criacao",
                        "Criei %s em ~/Ultron-criacoes/%s"
                        % (pedido["tipo"],
                           os.path.basename(caminho)),
                        motivo="pedido do Carlos na Conversa",
                        resultado="guardado, aguardando o "
                        "sim pra abrir/executar",
                        origem="manual")
                except Exception:
                    pass
                self.worker.acao_v718.emit({
                    "tipo": "criacao_pronta",
                    "caminho": caminho,
                    "criacao_tipo": pedido["tipo"],
                    "texto": _criacoes.texto_pronto(
                        pedido["tipo"], pedido["pedido"],
                        caminho),
                    "turno": turno})
            except Exception:
                self.worker.acao_v718.emit({
                    "tipo": "texto",
                    "texto": "Tropecei gerando isso, "
                    "Carlos — nada foi salvo nem executado. "
                    "Tenta de novo.",
                    "turno": turno})

        threading.Thread(target=_rodar, daemon=True).start()


    # ---------- video ao vivo em trechos (v7.4.9) ----------
    def _definir_indicador_video_telegram(self, ativo):
        self._video_telegram_ativo = bool(ativo)
        for rotulo in (
                getattr(self, "lbl_video_telegram", None),
                getattr(self, "lbl_video_conversa",
                        None)):
            if rotulo is not None:
                try:
                    rotulo.setVisible(bool(ativo))
                except Exception:
                    pass
        try:
            self._atualizar_pilula()
        except Exception:
            pass

    def _ao_evento_video_telegram(self, evento):
        """Thread da tela: indicador + Diario honesto.
        Texto de tempo/erro ja foi pro Telegram pelo
        transmissor; aqui entra na Conversa sem
        duplicar la (turno None)."""
        estado = (evento or {}).get("estado") or ""
        texto = (evento or {}).get("texto") or ""
        trechos = int((evento or {}).get("trechos")
                      or 0)
        if estado == "ligado":
            self._definir_indicador_video_telegram(True)
            self._registrar_diario_tema(
                "video_telegram",
                "Video ao vivo em trechos ligado pro "
                "Telegram pareado, a pedido do Senhor.",
                motivo="pedido explicito dele; trechos "
                       "curtos, sem gravar video")
            return
        if estado == "primeiro_trecho":
            self._definir_indicador_video_telegram(True)
            return
        self._definir_indicador_video_telegram(False)
        detalhes = {
            "parou": "Video ao vivo parado a pedido "
                     "do Senhor (%d trecho(s))."
                     % trechos,
            "tempo_max": "Video ao vivo parado pelo "
                         "tempo maximo de seguranca "
                         "(%d trecho(s))." % trechos,
            "erro": "Video ao vivo parou com falha "
                    "confessada (%d trecho(s)): %s"
                    % (trechos, texto),
        }
        self._registrar_diario_tema(
            "video_telegram",
            detalhes.get(
                estado,
                "Video ao vivo encerrado (%d trecho(s))."
                % trechos),
            motivo="sem gravar video; temporarios "
                   "apagados")
        if estado in ("tempo_max", "erro") and texto:
            self.adicionar_mensagem_ultron(texto)

    def _ligar_video_telegram(self, turno=None):
        servico = getattr(self, "servico_telegram",
                          None)

        def _confessar(texto):
            try:
                self.worker.acao_v718.emit({
                    "tipo": "texto", "texto": texto,
                    "turno": turno,
                    "manter_tela": turno is not None})
            except Exception:
                pass

        def _rodar():
            try:
                import video_telegram as _vt
                estado_tg = getattr(
                    servico, "estado", None) or {}
                if servico is None or not estado_tg.get(
                        "ligado") or estado_tg.get(
                        "chat_id") is None:
                    _confessar(_vt.TEXTO_SEM_TELEGRAM)
                    return
                atual = _vt.transmissor_atual()
                if atual is not None and atual.ativo:
                    atual.ligar()  # renova o prazo
                    return
                fonte = _vt.preparar_fonte_real()
                if fonte.get("erro"):
                    _confessar(fonte["erro"])
                    return

                def _ao_evento(evento):
                    try:
                        self.worker.acao_v718.emit({
                            "tipo": "video_telegram",
                            "estado": evento.get("tipo"),
                            "texto": evento.get(
                                "texto") or "",
                            "trechos": evento.get(
                                "trechos") or 0})
                    except Exception:
                        pass

                transmissor = \
                    _vt.TransmissorVideoTelegram(
                        obter_quadro=fonte[
                            "obter_quadro"],
                        enviar_video=servico.
                        enviar_video_resposta,
                        enviar_texto=servico.
                        enviar_resposta,
                        ao_evento=_ao_evento,
                        observar=fonte.get("observar"),
                        pode_continuar=fonte.get(
                            "pode_continuar"),
                        fechar_fonte=fonte.get("fechar"))
                _vt.definir_transmissor(transmissor)
                transmissor.ligar()
            except Exception:
                try:
                    import video_telegram as _vt_erro
                    _confessar(_vt_erro.TEXTO_SEM_CAMERA)
                except Exception:
                    pass

        threading.Thread(target=_rodar,
                         daemon=True).start()


    def _registrar_diario_tela_escura(self, acao):
        diag = (acao or {}).get("diag") or {}
        causas = "; ".join(diag.get("causas") or [])
        opcoes = diag.get("opcoes") or []
        self._registrar_diario_tema(
            "tela_escura",
            "Diagnostico de tela escura sem mudar "
            "nada. Causa provavel: %s. %s"
            % (causas or "nao identificada",
               ("Proposta aguardando o sim dele: "
                + "; ".join(
                    "%d. %s" % (i, o.get("rotulo"))
                    for i, o in enumerate(opcoes, 1)))
               if opcoes else
               "Sem correcao segura proposta."),
            motivo="pedido dele no chat; correcao so "
                   "com confirmacao explicita")

    def _executar_acao(self, acao):
        tipo = acao.get("tipo")
        if tipo == "modo_recursos":
            # v7.16.1: turbo/leve com teto duro
            # 80% RAM/CPU; Diario + pilula mostram.
            import modo_recursos as _mr
            sub = acao.get("acao")
            if sub == "turbo":
                estado = _mr.definir_modo("turbo")
                _mr.aplicar_contexto(
                    _mr.avaliar(estado))
                texto = (
                    "Modo turbo aprendizado ligado, "
                    "Senhor. Uso mais memória e "
                    "processador pra me melhorar, "
                    "nunca passando de 80% de RAM "
                    "nem 80% de CPU; se o senhor "
                    "mexer no PC, recuo na hora. "
                    "Precisou do PC, manda 'dorme' "
                    "que eu pauso tudo.")
            elif sub == "leve":
                estado = _mr.definir_modo("leve")
                _mr.aplicar_contexto(
                    _mr.avaliar(estado))
                texto = ("Voltei ao leve, Senhor — "
                         "rapidinho e sem pesar, "
                         "como sempre.")
            elif sub in ("auto_ligar",
                         "auto_desligar"):
                ligar = sub == "auto_ligar"
                _mr.definir_modo(
                    _mr.carregar_estado()["modo"],
                    automatico=ligar)
                texto = (
                    "Turbo automático %s, Senhor: "
                    "entro no turbo sozinho com o "
                    "PC ocioso ou de madrugada, "
                    "sempre no teto de 80%%."
                    % ("ligado" if ligar
                       else "desligado"))
            else:
                texto = _mr.texto_estado()
            self._registrar_diario_tema(
                "modo_recursos",
                "Modo de recurso: %s" % sub,
                motivo="pedido do Senhor, teto "
                       "80% RAM/CPU")
            self.enviar_resposta_sistema(
                texto, falar=False)
            self._atualizar_pilula()
            return
        if tipo == "autoavaliacao":
            # v7.16.5: ack UMA vez (comandos ja deu;
            # reteste 22:32 duplicou e a nota nunca
            # chegou: thread chamava a tela direto,
            # sem turno). Conclusao por sinal na
            # thread da tela, turno de origem junto:
            # Telegram recebe a nota no chat certo.
            _turno_aa = getattr(
                self, "_turno_atual", None)
            def _rodar_autoavaliacao():
                try:
                    import autoavaliacao as _aa
                    resultado = _aa.avaliar(
                        registrar=lambda a, t,
                        motivo="":
                        self._registrar_diario_tema(
                            a, t, motivo=motivo))
                    _texto_aa = _aa.texto_relato(
                        resultado)
                except Exception:
                    _texto_aa = (
                        "Tropecei na autoavaliação, "
                        "Senhor — não vou inventar "
                        "nota. Tenta de novo daqui a "
                        "pouco.")
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": _texto_aa,
                        "turno": _turno_aa})
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_autoavaliacao,
                daemon=True,
                name="ultron-autoavaliacao").start()
            return
        if tipo == "senha_gerada_revelar":
            # v7.16.2 (ordem 22:08): senha gerada
            # revela SO na tela do PC, com
            # confirmacao; turno Telegram recusa
            # sem mostrar nada.
            import senha_gerada as _sg
            _origem_sg = "telegram" if getattr(
                self, "_turno_atual", None) \
                is not None else "pc"
            _ok_sg, _txt_sg = _sg.revelar_local(
                acao.get("servico") or "conta",
                origem=_origem_sg,
                confirmado=bool(
                    acao.get("confirmado")))
            self.enviar_resposta_sistema(
                _txt_sg, falar=False)
            return
        if tipo == "tablet_samsung_teste":
            self._testar_tablet_samsung_thread()
            return
        if tipo == "tablet_samsung_parear":
            # So Conversa local abre dialogo; turno
            # do Telegram nunca recebe codigo.
            if getattr(self, "_turno_atual",
                       None) is not None:
                import tablet_samsung as _tab
                self.enviar_resposta_sistema(
                    _tab.texto_pareamento_telegram(),
                    falar=False)
            else:
                self._parear_tablet_samsung_local()
            return
        if tipo in ("agente_permissao",
                    "agente_regra_desligada",
                    "agente_whatsapp_conectar",
                    "agente_whatsapp_declarar",
                    "agente_whatsapp_cadastrar",
                    "agente_whatsapp_silencio"):
            # Ja aplicado em comandos.py; aqui so o
            # Diario honesto (metadado, sem conversa).
            if acao.get("diario"):
                self._registrar_diario_tema(
                    "agente_pessoal",
                    str(acao["diario"])[:200],
                    motivo="pedido dele no chat/"
                           "Telegram, comando local")
            return
        if tipo in ("agente_permissoes",
                    "agente_resumo", "agente_globo",
                    "agente_whatsapp_status"):
            return
        if tipo == "biblioteca_interruptor":
            # Interruptor ja aplicado em comandos.py;
            # aqui so o Diario honesto do que houve.
            if acao.get("ok"):
                self._registrar_diario_tema(
                    "biblioteca_offline",
                    "Interruptor da biblioteca "
                    "offline: %s %s"
                    % (acao.get("modulo") or "?",
                       "ligado" if acao.get("ligado")
                       else "desligado"),
                    motivo="pedido dele no chat/"
                           "Telegram, comando local")
            return
        if tipo == "papel_vivo":
            # Estado ja persistido em comandos.py; aqui
            # aplica nas janelas/mascara, sincroniza a
            # aba Ultron > Papel vivo e registra.
            sub = acao.get("acao")
            if sub == "varrer":
                QTimer.singleShot(
                    300,
                    lambda: self.varrer_botoes_papel(
                        origem="comando"))
                return
            if sub == "estado":
                self._sincronizar_pagina_papel()
                return
            if sub == "recarregar":
                self.aplicar_papel_vivo(
                    recarregar=True, origem="comando",
                    anunciar=False)
                self._registrar_diario_tema(
                    "papel_vivo",
                    "Papel vivo recarregado (duas "
                    "camadas recriadas do zero)",
                    motivo="pedido do Senhor: "
                           "'recarrega o papel'/"
                           "'papel sumiu'")
                return
            self.aplicar_papel_vivo(
                origem="comando", anunciar=False)
            self._registrar_diario_tema(
                "papel_vivo",
                "Papel vivo: %s (comando local)"
                % (sub or "estado"),
                motivo="pedido do Senhor por voz/"
                       "Conversa/Telegram do dono")
            return
        if tipo == "olho_abrir":
            self.trocar_tela(18, "Olho de Deus")
            return
        if tipo == "otimizar_windows_abrir":
            # v7.8.8: comando local so abre a
            # tela 19; executar e 2 cliques
            # la dentro (no Linux ela
            # confessa sem executar nada).
            self.trocar_tela(
                19, "Otimizar Windows")
            return
        if tipo in ("olho_camada",
                    "upload_github_config",
                    "upload_github_diario",
                    "upload_github_abrir"):
            if acao.get("diario"):
                self._registrar_diario_tema(
                    "olho_de_deus" if tipo
                    == "olho_camada"
                    else "upload_github",
                    str(acao["diario"])[:200],
                    motivo="pedido dele no chat/"
                           "Telegram, comando local")
            # Sincroniza a tela se ela ja existe.
            tela_olho = getattr(self, "tela_olho",
                                None)
            if tela_olho is not None and hasattr(
                    tela_olho, "_refrescar_linhas"):
                try:
                    tela_olho._refrescar_linhas()
                except Exception:
                    pass
            self._atualizar_cartoes_inicio()
            return
        if tipo in ("olho_resumo",
                    "olho_camada_mostrar"):
            return
        if tipo == "biblioteca_listar":
            return
        if tipo == "instalador_portatil":
            # Resposta inicial ja entrou; gera em thread
            # (progresso/pronto pelo sinal, sem travar).
            QTimer.singleShot(
                300, lambda: self.gerar_instalador_portatil(
                    acao.get("sistema") or "linux",
                    anunciar=False))
            return
        if tipo == "correcao_identidade":
            # v7.3.7: ele corrigiu ("nao sou yasmin sou
            # o Duda"). Sai do rosa JA, volta pra cor
            # dele e o controlador aprende (cooldown +
            # limiar apertado, ja guardado na memoria).
            controle = getattr(self, "_controle_yasmin",
                               None)
            if controle is not None:
                try:
                    controle.aplicar_correcao(
                        acao.get("estado_correcao")
                        or None)
                except Exception:
                    pass
            self.aplicar_cor_tema(
                getattr(self, "_cor_escolhida", "verde"),
                origem="carlos", persistir=False)
            try:
                import rosto as _rosto_corr
                _rosto_corr.registrar_identidade_atual(
                    None, False)
            except Exception:
                pass
            self._registrar_diario_tema(
                "correcao_identidade",
                "Carlos corrigiu: nao e a Yasmin. "
                "Voltei pra cor dele.",
                motivo="correcao dele no chat; rosa em "
                       "cooldown e limiar apertado")
            return
        if tipo == "correcao_rosto":
            # v7.4.1: ele corrigiu o rotulo ("essa
            # pessoa nao sou eu"). Limiar apertado +
            # cooldown ja guardados (rosto.py); limpa a
            # identidade atual pra nao tratar a outra
            # pessoa como Carlos. Diario honesto.
            try:
                import rosto as _rosto_corr3
                _rosto_corr3.registrar_identidade_atual(
                    None, False)
            except Exception:
                pass
            estado_rosto = acao.get("estado_correcao") \
                or {}
            self._registrar_diario_tema(
                "correcao_rosto",
                "Carlos corrigiu: a pessoa na camera "
                "nao e ele. Apertei o reconhecimento.",
                motivo="correcao dele no chat; limiar "
                       "agora %s, nome Carlos de molho "
                       "30 min (correcao numero %s)"
                       % (estado_rosto.get("limiar", "?"),
                          estado_rosto.get(
                              "correcoes", "?")))
            return
        if tipo == "correcao_presenca":
            # v7.3.8: ele corrigiu o falso "saiu do
            # quarto". Ausencia ja cancelada e criterio
            # apertado em presenca_casa; Diario honesto.
            estado_corr = acao.get("estado_correcao") \
                or {}
            self._registrar_diario_tema(
                "correcao_presenca",
                "Carlos corrigiu: nao saiu do quarto. "
                "Cancelei a ausencia e pedi desculpa.",
                motivo="correcao dele no chat; criterio "
                       "de saida agora %s s (correcao "
                       "numero %s)"
                       % (estado_corr.get(
                           "ausencia_quarto_s", "?"),
                          estado_corr.get(
                              "correcoes", "?")))
            return
        if tipo == "identificacao":
            # v7.4.4: ele disse quem esta no quadro
            # ("Sou eu"/"e a Yasmin"/"e o fulano").
            # Presenca/episodio/amostra ja registrados
            # em presenca_casa; aqui Diario honesto e,
            # Yasmin identificada por ele, rosa/roxo
            # pela regra dela (interruptor respeitado).
            nome_ident = acao.get("nome") or "Carlos"
            estado_ident = acao.get(
                "estado_identificacao") or {}
            amostra_ident = estado_ident.get(
                "amostra") or {}
            if amostra_ident.get("aprendida"):
                detalhe_amostra = "amostra guardada"
            elif amostra_ident.get("em_andamento"):
                detalhe_amostra = \
                    "guardando amostra do rosto visivel"
            else:
                detalhe_amostra = (
                    "sem amostra (%s)"
                    % (amostra_ident.get("motivo")
                       or "sem quadro bom"))
            self._registrar_diario_tema(
                "identificacao",
                "Senhor identificou quem esta no "
                "quadro: %s. Presenca marcada, "
                "episodio sem nome fechado sem "
                "reavisar." % nome_ident,
                motivo="identificacao local v7.4.4; "
                       + detalhe_amostra)
            if nome_ident == "Yasmin" and getattr(
                    self, "_yasmin_rosa_ligado", True):
                controle_ident = getattr(
                    self, "_controle_yasmin", None)
                entrou_rosa = None
                if controle_ident is not None:
                    try:
                        entrou_rosa = controle_ident.\
                            identificar_manual()
                    except Exception:
                        entrou_rosa = None
                if entrou_rosa == "entrou":
                    self._entrar_yasmin_rosa()
            return
        if tipo == "tela_escura_diagnostico":
            self._registrar_diario_tela_escura(acao)
            return
        if tipo == "video_telegram_ligar":
            self._ligar_video_telegram(
                turno=getattr(self, "_turno_atual",
                              None))
            return
        if tipo == "video_telegram_renovar":
            self._definir_indicador_video_telegram(True)
            return
        if tipo == "video_telegram_parar":
            # Parada ja foi instantanea no roteador;
            # indicador apaga quando a thread confirma
            # (evento parou). Sem transmissor, apaga ja.
            try:
                import video_telegram as _vt_parar
                _trans_parar = \
                    _vt_parar.transmissor_atual()
                if _trans_parar is None or not \
                        _trans_parar.ativo:
                    self._definir_indicador_video_telegram(
                        False)
            except Exception:
                self._definir_indicador_video_telegram(
                    False)
            return
        if tipo == "parear_tv_codigo":
            # Codigo so na memoria; diario sem ele.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            self._executar_parear_tv_codigo(
                acao.get("codigo") or "",
                via_autoconserto=True)
            return
        if tipo == "apps_tv":
            # v7.7.4: apps = source list do HA no
            # destino (quarto/sala), em thread.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            alvo_apps = acao.get("alvo") or ""
            completo_apps = bool(
                acao.get("completo"))

            def _rodar_apps_tv():
                try:
                    import casa_ha as _casa_apps
                    _ok, texto, _apps = \
                        _casa_apps.apps_tv_ha(
                            alvo=alvo_apps,
                            completo=completo_apps)
                except Exception:
                    texto = ("Tropecei lendo os apps "
                             "no assistente da casa, "
                             "Senhor.")
                try:
                    self._registrar_diario_tema(
                        "apps_tv", texto[:200],
                        motivo="inventario HA+ADB "
                               "(v7.10.5)")
                except Exception:
                    pass
                self.worker.autoconserto_pronto.emit(
                    texto)

            threading.Thread(target=_rodar_apps_tv,
                             daemon=True).start()
            return
        if tipo == "abrir_app_tv":
            # v7.5.5: app na TV pelo ADB pareado, em
            # thread (reconectar + comando + ler o app
            # em foco, tv.controlar_tv). O pedido dele
            # e a confirmacao. Falha real vira relatorio
            # pro correio, frase curta distinta.
            app_tv = acao.get("app") or "youtube"
            turno_tv = getattr(self, "_turno_atual",
                               None)
            self._fila_autoconserto_turnos.append(
                turno_tv)

            def _rodar_app_tv():
                relatorios = []
                try:
                    # v7.10.3: HA anunciado primeiro
                    # (media+remote, efeito
                    # conferido), ADB reserva do
                    # quarto confessada; falha pede
                    # ajuda pra Muse (aprendizado).
                    import casa_ha as _casa_app
                    _ok, texto = _casa_app.abrir_app_tv(
                        acao.get("nome") or app_tv,
                        alvo=acao.get("alvo") or "")
                except Exception:
                    texto = ("Tropecei falando com a "
                             "TV, Senhor — não fingi "
                             "que abri.")
                    relatorios.append({
                        "area": "tv",
                        "tentou": "abrir app na TV "
                                  "pelo HA (acao %s)"
                                  % app_tv,
                        "aconteceu": "excecao nao "
                                     "tratada",
                        "causa_possivel": "erro de "
                                          "codigo no "
                                          "caminho da TV"})
                try:
                    self._registrar_diario_tema(
                        "abrir_app_tv",
                        "Senhor pediu %s na TV: %s"
                        % (app_tv, texto[:160]),
                        motivo="comando local v7.5.5, "
                               "sem cerebro")
                except Exception:
                    pass
                if relatorios:
                    try:
                        import log_reinicio as _log_tv

                        def _ao_relatar_tv(
                                resultado, texto=texto):
                            frase = (resultado or {}
                                     ).get("frase") or ""
                            self.worker.\
                                autoconserto_pronto.emit(
                                    texto + (
                                        " " + frase
                                        if frase
                                        else ""))

                        if _log_tv.relatar_erro_async(
                                relatorios[0],
                                ao_terminar=
                                _ao_relatar_tv):
                            return
                    except Exception:
                        pass
                self.worker.autoconserto_pronto.emit(
                    texto)

            threading.Thread(target=_rodar_app_tv,
                             daemon=True).start()
            return
        if tipo == "print_abas":
            # v7.11.5: sequencia na thread da tela
            # (QTimer), modo clique temporario.
            self._iniciar_print_abas(
                turno=getattr(
                    self, "_turno_atual", None))
            return
        if tipo == "print_tela":
            # v7.5.5: print do PC/TV em thread. Vai pro
            # Telegram dele (foto de resposta, so chat
            # do dono) e posta no correio pra Muse
            # (os 5 prints/fotos mais novos ficam la; no
            # Telegram nada e apagado). Temporario
            # apagado sempre (print_tela).
            alvo_print = acao.get("alvo") or "pc"
            mostrar_print = acao.get("mostrar") or ""
            turno_print = getattr(
                self, "_turno_atual", None)
            servico_print = getattr(
                self, "servico_telegram", None)

            def _rodar_print():
                relatorios = []
                try:
                    import correio as _correio_print
                    import print_tela as _pt
                    enviar = None
                    if servico_print is not None:
                        enviar = (servico_print
                                  .enviar_foto_resposta)
                    if mostrar_print in ("pilula",
                                         "painel"):
                        resultado = \
                            _pt.executar_print_com_pilula(
                                mostrar_print,
                                abrir_e_pintar=(
                                    self
                                    ._abrir_e_pintar_pilula),
                                enviar_foto=enviar,
                                postar_correio=(
                                    _correio_print
                                    .postar_print),
                                relatar_erro=
                                relatorios.append)
                    else:
                        resultado = _pt.executar_print(
                            alvo_print,
                            enviar_foto=enviar,
                            postar_correio=(
                                _correio_print
                                .postar_print),
                            relatar_erro=
                            relatorios.append)
                except Exception as exc_print:
                    resultado = {
                        "ok": False, "enviado": False,
                        "postado": False,
                        "texto": "Tropecei no print, "
                                 "Senhor (%s) — não "
                                 "fingi print nenhum."
                                 % type(exc_print)
                                 .__name__}
                    relatorios.append({
                        "area": "print_pc"
                        if alvo_print != "tv"
                        else "print_tv",
                        "tentou": "executar o print "
                                  "pedido",
                        "aconteceu": "excecao %s no "
                                     "caminho do print"
                                     % type(exc_print)
                                     .__name__,
                        "causa_possivel": "erro de "
                                          "codigo no "
                                          "print"})
                try:
                    self._registrar_diario_tema(
                        "print_tela",
                        "Senhor pediu print %s: %s"
                        % ("da TV" if alvo_print == "tv"
                           else "do PC",
                           (resultado.get("texto")
                            or "")[:160]),
                        motivo="comando local v7.9.3, "
                               "so-do-dono, sem "
                               "cerebro")
                except Exception:
                    pass
                if relatorios:
                    try:
                        import log_reinicio as _log_pr
                        _log_pr.relatar_erro_async(
                            relatorios[0])
                    except Exception:
                        pass
                # Foto ja foi pro Telegram com legenda:
                # texto final so na Conversa, sem
                # duplicar la. Falha volta pro celular.
                ja_no_telegram = bool(
                    resultado.get("enviado"))
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": resultado.get("texto")
                                 or "",
                        "turno": (None
                                  if ja_no_telegram
                                  else turno_print),
                        "manter_tela": turno_print
                                       is not None})
                except Exception:
                    pass

            threading.Thread(target=_rodar_print,
                             daemon=True).start()
            return
        if tipo == "foto_correio":
            # v7.5.8: foto mais recente dos olhos +
            # legenda pro correio, em thread (rede/
            # camera nao travam). As 5 mais novas ficam
            # la; no Telegram nada e apagado. Falha
            # confessa curto, sem inventar sucesso.
            turno_fc = getattr(self, "_turno_atual",
                               None)

            def _rodar_foto_correio():
                try:
                    import foto_correio as _fc
                    olhos_info = None
                    try:
                        import modo_vivo as _mv_fc
                        olhos_info = _mv_fc \
                            .obter_modo_vivo() \
                            .estado_olhos()
                    except Exception:
                        olhos_info = None
                    resultado = _fc.executar_foto_correio(
                        olhos_info=olhos_info)
                except Exception:
                    resultado = {
                        "ok": False, "postado": False,
                        "texto": "Tropecei postando a "
                                 "foto no correio, "
                                 "Senhor — não fingi "
                                 "que mandei."}
                try:
                    self._registrar_diario_tema(
                        "foto_correio",
                        "Senhor pediu foto pro "
                        "correio: %s"
                        % ("postei foto + legenda, "
                           "as 5 mais novas ficam"
                           if resultado.get("postado")
                           else "nao postei, "
                                "confessei"),
                        motivo="comando local v7.5.8, "
                               "so-do-dono, sem "
                               "cerebro")
                except Exception:
                    pass
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": resultado.get("texto")
                                 or "",
                        "turno": turno_fc,
                        "manter_tela": turno_fc
                                       is not None})
                except Exception:
                    pass

            threading.Thread(
                target=_rodar_foto_correio,
                daemon=True).start()
            return
        if tipo == "ideia_correio":
            # v7.7.4: ideia pro correio em thread;
            # confirma so depois do upload, Diario
            # sem copiar o texto (segredo recusado
            # no correio.py, sem gravar nada).
            turno_ideia = getattr(self, "_turno_atual",
                                  None)
            ideia = str(acao.get("ideia") or "")

            def _rodar_ideia_correio():
                try:
                    import correio as _correio_ideia
                    resultado = _correio_ideia.\
                        enviar_ideia_correio(ideia)
                    texto = _correio_ideia.\
                        texto_ideia_resultado(resultado)
                except Exception:
                    resultado = {"enviado": False}
                    texto = ("Tropecei mandando a ideia "
                             "pro correio, Senhor — "
                             "não fingi que mandei.")
                try:
                    self._registrar_diario_tema(
                        "correio",
                        "Senhor mandou ideia pro "
                        "correio: %s" % (
                            "enviada e confirmada"
                            if resultado.get("enviado")
                            else "nao confirmada, "
                                 "confessei/pendente"),
                        motivo="comando local v7.7.4, "
                               "so-do-dono, sem "
                               "cerebro; texto nao "
                               "copiado no Diario")
                except Exception:
                    pass
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": texto,
                        "turno": turno_ideia,
                        "manter_tela": turno_ideia
                                       is not None})
                except Exception:
                    pass

            threading.Thread(
                target=_rodar_ideia_correio,
                daemon=True).start()
            return
        if tipo == "foto_pedida":
            # v7.3.9: ele pediu foto do quarto. Captura
            # em thread (camera/rede nao travam a tela);
            # pedido do Telegram recebe a foto la (send
            # Photo de resposta), Conversa recebe a
            # legenda + caminho curto. Falhou: confessa.
            turno_foto = getattr(self, "_turno_atual",
                                 None)
            servico_foto = getattr(
                self, "servico_telegram", None)
            def _rodar_foto_pedida():
                try:
                    import presenca_casa as _pc_foto
                    enviar = None
                    if turno_foto is not None and \
                            servico_foto is not None:
                        enviar = (servico_foto
                                  .enviar_foto_resposta)
                    resultado = _pc_foto.executar_foto_pedida(
                        enviar_foto=enviar)
                except Exception:
                    resultado = {
                        "ok": False, "enviado": False,
                        "texto": "Não consegui foto agora, "
                                 "Senhor. Não fingi foto "
                                 "nenhuma."}
                try:
                    self._registrar_diario_tema(
                        "foto_pedida",
                        "Carlos pediu foto do quarto: %s"
                        % ("tirei e mandei pro Telegram"
                           if resultado.get("enviado")
                           else "tirei e salvei local"
                           if resultado.get("ok")
                           else "nao deu, confessei"),
                        motivo="pedido explicito dele; "
                               "conhecido sem pedido "
                               "nunca fotografado")
                except Exception:
                    pass
                # Foto ja foi pro Telegram: texto so na
                # Conversa (sem duplicar a legenda la).
                # Falha/confissao volta pro celular.
                ja_no_telegram = bool(
                    resultado.get("enviado"))
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": resultado.get("texto")
                                 or "",
                        "turno": (None if ja_no_telegram
                                  else turno_foto),
                        "manter_tela": turno_foto
                                       is not None})
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_foto_pedida,
                daemon=True).start()
            return
        if tipo == "cor_tema":
            # v7.3.4: chat local ja salvou a escolha
            # conferindo; aqui aplica na hora de verdade.
            cor = self.aplicar_cor_tema(
                acao.get("cor"), origem="carlos",
                persistir=False)
            self._registrar_diario_tema(
                "cor_tema",
                "Carlos pediu e fiquei %s (robozinho, "
                "borda, destaques e icone)" % cor,
                motivo="comando local no chat, sem "
                       "cerebro")
            return
        if tipo == "yasmin_rosa":
            self._yasmin_rosa_ligado = bool(
                acao.get("ligado"))
            if not self._yasmin_rosa_ligado:
                self._sair_yasmin_rosa(
                    motivo="Carlos desligou no chat")
            self._registrar_diario_tema(
                "yasmin_rosa_interruptor",
                "Rosa/roxo da Yasmin %s pelo chat"
                % ("ligado" if self._yasmin_rosa_ligado
                   else "desligado"),
                motivo="comando local no chat")
            return
        if tipo == "abrir_noticias_itaguai":
            try:
                tela = getattr(self, "tela_noticias", None)
                # Acha a tela Noticias pelo stack se preciso
                self.trocar_tela(11, "Notícias")
                tela = getattr(self, "tela_noticias", tela)
                if tela is not None and hasattr(
                        tela, "trocar_secao"):
                    tela.trocar_secao("itaguai")
                    # Pedido dele no chat: olha direto
                    # os perfis publicos (sem login).
                    if hasattr(tela, "_olhar_itaguai"):
                        tela._olhar_itaguai()
            except Exception:
                pass
            return
        if tipo == "abrir_caderno":
            self.trocar_tela(16, "Caderno")
            return
        if tipo == "abrir_rotinas":
            # v7.3.3: Rotinas em Configuracoes -> Rotinas.
            self.mostrar_configuracao("rotinas")
            return
        if tipo == "abrir_diario":
            # v7.3.3: Diario em Configuracoes -> Diario.
            self.mostrar_configuracao("diario")
            return
        if tipo == "abrir_youtube_musica":
            # v7.3.3: YouTube dentro da Musica.
            self.trocar_tela(5, "Música")
            try:
                tela = getattr(self, "tela_musica", None)
                if tela is not None and hasattr(
                        tela, "abrir_youtube"):
                    tela.abrir_youtube(
                        acao.get("busca") or "")
            except Exception:
                pass
            return
        if tipo == "abrir_casa":
            # v7.3.3: Casa fora do menu, acesso pelo chat;
            # secao: 0 HA, 1 auditoria, 2 sensores, 3 TV.
            self.trocar_tela(15, "Casa")
            try:
                tela = getattr(self, "tela_casa", None)
                if tela is not None and hasattr(
                        tela, "_mostrar_secao"):
                    tela._mostrar_secao(
                        int(acao.get("secao") or 0))
            except Exception:
                pass
            return
        if tipo == "abrir_cerebro_local":
            try:
                self.mostrar_configuracao("cerebro")
                aba = self.tela_configuracoes.abas.get(
                    "cerebro")
                if aba is not None and hasattr(
                        aba, "mostrar_local"):
                    aba.mostrar_local()
            except Exception:
                pass
            return
        if tipo == "abrir_whatsapp":
            try:
                self.trocar_tela(9, "Celular")
                if getattr(self, "tela_celular", None) \
                        is not None and hasattr(
                        self.tela_celular,
                        "_mostrar_secao_celular"):
                    self.tela_celular \
                        ._mostrar_secao_celular(1)
            except Exception:
                pass
            return
        if tipo == "medir_cerebro_local":
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))

            def _rodar_medicao():
                try:
                    import cerebro_local as _cl
                    resultado = _cl.medir_velocidade()
                    texto = resultado.get("texto", "")
                    # Reducao automatica vale no chat:
                    # modelo ativo acompanha o estado.
                    estado = _cl.carregar_estado()
                    if estado.get("modelo_escolhido"):
                        self.modelo_ativo = estado[
                            "modelo_escolhido"]
                except Exception:
                    texto = ("Tropecei medindo, Senhor — "
                             "não invento número. "
                             "Confere o Ollama e tenta "
                             "de novo.")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass

            threading.Thread(target=_rodar_medicao,
                             daemon=True).start()
            return
        if tipo == "abrir_skills":
            # Skills aprendidas vivem dentro de Habilidades
            # (v7.2.4): abre Configuracoes > Habilidades ja
            # na secao certa, sem tela/menu novos.
            try:
                self.mostrar_configuracao("habilidades")
                aba = self.tela_configuracoes.abas.get(
                    "habilidades")
                if aba is not None and hasattr(
                        aba, "abrir_skills"):
                    aba.abrir_skills()
            except Exception:
                pass
            return
        if tipo == "rotina_gatilho":
            self._rotina_thread(acao.get("rotina") or {})
            return
        if tipo == "modo_discreto":
            self._ao_acao_v718(
                {"tipo": "discreto",
                 "pedido": acao.get("pedido")})
            return
        if tipo == "cena_cheguei":
            self._cena_thread()
            return
        if tipo == "casa_estado":
            self._casa_estado_thread()
            return
        if tipo == "casa_rota_pagina":
            # v7.9.8: rota local da casa vinda do
            # comandos (aprender/inventario/conectar/
            # diagnostico) — thread casa_pagina, sem
            # cerebro, sem abrir app de TV.
            turno_rota = getattr(
                self, "_turno_atual", None)
            destino_rota = turno_rota.get("chat_id") \
                if isinstance(turno_rota, dict) \
                else None
            self._rodar_casa_pagina(
                acao.get("pedido") or {},
                origem=("telegram"
                        if destino_rota is not None
                        else "local"),
                destino=destino_rota, muse=False)
            return
        if tipo == "conectar_casa_ha":
            # v7.3.4/v7.4.6: abre Casa > Home Assistant
            # e confere a conexao em thread (estado
            # real curto), sem cerebro. Pedido do
            # Telegram nao rouba a tela do PC; a
            # resposta volta pro celular pelo turno.
            if getattr(self, "_turno_atual",
                       None) is None:
                self.trocar_tela(15, "Casa")
            try:
                tela = getattr(self, "tela_casa", None)
                if tela is not None and hasattr(
                        tela, "_mostrar_secao"):
                    tela._mostrar_secao(0)
            except Exception:
                pass
            self._casa_estado_thread(
                conectar=True,
                rotulo=acao.get("rotulo") or "Casa")
            return
        if tipo == "abrir_mapa_familia":
            self.trocar_tela(15, "Casa")
            try:
                tela = getattr(self, "tela_casa", None)
                if tela is not None and hasattr(
                        tela, "_mostrar_secao"):
                    tela._mostrar_secao(4)
            except Exception:
                pass
            return
        if tipo == "abrir_google_maps":
            try:
                import letreiro as _let
                abriu = _let.abrir_link(
                    acao.get("url") or
                    "https://www.google.com/maps")
            except Exception:
                abriu = False
            if not abriu:
                self.enviar_resposta_sistema(
                    "Tentei abrir o Google Maps no seu "
                    "navegador, Senhor, mas ele não "
                    "respondeu agora. Abre o Maps no "
                    "celular que o compartilhamento tá lá.")
            return
        if tipo in ("mapa_familia_status",
                    "mapa_familia_ensinar"):
            self._mapa_familia_thread(acao)
            return
        if tipo == "mapa_familia_avisos":
            try:
                import mapa_familia as _mapa
                _mapa.obter_vigia(
                    ao_avisar=self._ao_aviso_mapa_familia
                ).iniciar()
            except Exception:
                pass
            return
        if tipo == "tipos_reinicios_casa":
            try:
                import casa_ha as _cha_tipos2
                _txt_tipos2 = _cha_tipos2.\
                    texto_tipos_reinicios_casa()
            except Exception:
                _txt_tipos2 = (
                    "Reinício só do assistente, "
                    "completo do servidor e desligar "
                    "são diferentes, Senhor.")
            self.enviar_resposta_sistema(
                _txt_tipos2, falar=False)
            return
        if tipo in ("reiniciar_ha",
                    "perguntar_reiniciar",
                    "mostrar_botao_reiniciar"):
            # v7.13.3 trava anti-silencio: sem o sim
            # separado, so pergunta e arma pendente.
            import time as _time_rein2
            _ped_rein = acao.get("pedido") or {}
            self.acao_pendente = {
                "tipo": "reiniciar_ha",
                "alvo": acao.get("alvo")
                or _ped_rein.get("alvo") or "ha",
                "precisa_confirmar": True,
                "expira_em": _time_rein2.time() + 300}
            try:
                import casa_ha as _cha_rein2
                _txt_rein2 = _cha_rein2.\
                    texto_confirmacao_reiniciar(
                        {"alvo": self.acao_pendente[
                            "alvo"]})
            except Exception:
                _txt_rein2 = (
                    "Posso reiniciar o assistente "
                    "da casa, Senhor? Diz 'sim' "
                    "ou 'não'.")
            self.enviar_resposta_sistema(
                _txt_rein2, falar=False)
            return
        # v7.13.8: conjunto canonico do casa_ha —
        # "olhos_casa" faltava nesta lista e o
        # comando caia no vazio (silencio 18:42),
        # enquanto "painel_casa", que estava nela,
        # respondeu. Tipo novo entra no conjunto.
        if tipo == "conecta_tudo":
            self._tailscale_thread(
                acao.get("pedido") or
                {"tipo": "conecta_tudo",
                 "acao": "conecta_tudo"})
            return
        if tipo == "tailscale_casa":
            self._tailscale_thread(
                acao.get("pedido") or
                {"tipo": "tailscale_casa",
                 "acao": "instalar"})
            return
        import casa_ha as _cha_tipos_thread
        if tipo in _cha_tipos_thread.\
                TIPOS_PEDIDO_CASA_THREAD:
            self._casa_pedido_thread(acao.get("pedido")
                                     or {"tipo": tipo})
            return
        if tipo == "auditoria_wifi":
            self._auditoria_wifi_thread(acao)
            return
        if tipo == "criar_arquivo":
            self._criacao_thread(acao.get("criacao") or {})
            return
        if tipo == "abrir_noticia_letreiro":
            # "Abre essa noticia" (v7.1.3): abre a ultima
            # manchete mostrada. Se o navegador recusar,
            # conta honesto em vez de fingir que abriu.
            manchete = {"titulo": acao.get("titulo") or "",
                        "link": acao.get("link") or ""}
            if not self.abrir_manchete_letreiro(manchete):
                self.enviar_resposta_sistema(
                    "Tentei abrir a matéria, Senhor, mas o "
                    "navegador não respondeu agora. Tenta "
                    "de novo — ou clica nela na tela "
                    "Notícias.")
            return
        if tipo in ("pesquisar_noticia", "previsao_viagem"):
            self._pesquisa_thread(acao)
            return
        if tipo == "fonte_menu":
            # Fonte do menu por comando (v7.7.6):
            # maior/menor anda um degrau
            # (normal<grande<dobro), modo direto pula.
            ordem = ("normal", "grande", "dobro")
            atual = getattr(self, "fonte_menu", "dobro")
            modo = acao.get("modo")
            if modo not in ordem:
                idx = ordem.index(atual) \
                    if atual in ordem else 2
                idx = max(0, min(2, idx + int(
                    acao.get("direcao") or 0)))
                modo = ordem[idx]
            tamanho = self._escolher_fonte_menu(
                modo, origem="comando")
            rotulo = {"normal": "Normal",
                      "grande": "Grande",
                      "dobro": "Dobro"}[modo]
            if modo == atual and acao.get("direcao"):
                texto_fm = (
                    "Já tá no %s, Senhor — fonte do "
                    "menu em %s px." % (rotulo, tamanho))
            else:
                texto_fm = (
                    "Fonte do menu no %s, Senhor: "
                    "%s px, já valendo e salvo."
                    % (rotulo, tamanho))
            self.enviar_resposta_sistema(texto_fm)
            self._registrar_diario_tema(
                "fonte_menu",
                "Fonte do menu: %s (%s px)"
                % (modo, tamanho),
                motivo="pedido do Senhor por comando "
                       "local; escolha persistida")
        elif tipo == "atualizar_ultron":
            # "Se atualize" (v7.1.2): o proprio Ultron,
            # em thread; reinicia avisando no fim.
            self._autoatualizar_thread()
        elif tipo == "conferir_atualizacoes_pc":
            self._conferir_atualizacoes_thread()
        elif tipo == "instalar_pacote":
            self._instalar_pacotes_thread(
                acao.get("pacotes") or [],
                confirmado=bool(
                    acao.get("confirmado_fora_catalogo")),
                origem="chat")
        elif tipo == "abrir_programa":
            # "abre o ventoy pra mim" (v7.2.7): local, sem
            # cerebro. Agenda pra resposta inicial entrar
            # antes da confirmacao de que abriu de verdade.
            nome_prog = acao.get("nome") or ""
            pacote_prog = acao.get("pacote") or ""
            QTimer.singleShot(
                400, lambda: self._abrir_programa_local(
                    nome_prog, pacote_prog))
        elif tipo == "descobrir_aparelhos":
            self._descobrir_aparelhos_thread()
        if tipo == "autoconserto":
            # Agenda pra resposta inicial entrar antes do
            # relatorio do autoconserto.
            foco = acao.get("foco") or "geral"
            turno_auto = getattr(self, "_turno_atual", None)
            QTimer.singleShot(
                400, lambda: self._autoconserto(
                    foco, turno=turno_auto))
        elif tipo == "desligar_ultron":
            # Sem o sim confirmado nunca desliga:
            # vira pendencia e pergunta (v7.10.8).
            self.acao_pendente = {
                "tipo": "desligar_ultron",
                "precisa_confirmar": True}
            self.enviar_resposta_sistema(
                "Desligar eu mesmo, Senhor? Não é o "
                "PC. Responde 'sim' pra confirmar.",
                falar=False)
        elif tipo == "reiniciar_ultron":
            # Chat "reinicia" (v6.7.4): mesmo caminho robusto do
            # botao. Agenda pra resposta entrar na Conversa
            # ANTES de reiniciar (quem chama mostra o balao logo
            # depois de _executar_acao).
            QTimer.singleShot(
                700, lambda: self.reiniciar_ultron(origem="chat"))
        elif tipo == "cerebro_trocavel":
            # v7.9.1: aplica na janela de verdade
            # (comando pode ter rodado sem janela,
            # ex. Telegram do dono) e persiste.
            try:
                import cerebro_trocavel as _ct_acao
                if acao.get("acao") == "fixar" and \
                        acao.get("motor"):
                    self.modo_cerebro = "escolha"
                    self.cerebro_ativo = acao["motor"]
                    _ct_acao.salvar_escolha(
                        "escolha", acao["motor"])
                elif acao.get("acao") == "automatico":
                    self.modo_cerebro = "auto"
                    _ct_acao.salvar_escolha(
                        "auto", self.cerebro_ativo)
                if acao.get("abrir"):
                    self.trocar_tela(
                        12, "Configurações")
                    config = getattr(
                        self, "tela_configuracoes",
                        None)
                    botoes = getattr(
                        config, "botoes_abas", {}) \
                        or {}
                    if "cerebro" in botoes:
                        botoes["cerebro"].click()
                self._diag_chat_cache = None
            except Exception:
                pass
        elif tipo == "grafo_estilo":
            try:
                if acao.get("abrir_memoria"):
                    # 'abre a memoria em vortice': tela 2
                    # (nasce preguicosa se preciso).
                    self.trocar_tela(2, "Memória")
                grafo = getattr(
                    self, "tela_grafo_widget", None)
                if grafo is not None:
                    grafo.aplicar_estilo_grafo(
                        acao.get("estilo"))
                else:
                    import memoria_grafo as _mg
                    _mg.salvar_estilo_grafo(
                        acao.get("estilo"))
            except Exception:
                pass
        elif tipo == "memoria_aprendida":
            # Chat guardou/juntou/corrigiu memoria (v6.7.6/7): o
            # grafo recarrega ja, sem esperar trocar de tela, e
            # seleciona o no que ficou (ex.: Yasmin apos juntar).
            try:
                # Se o grafo ainda nao nasceu (preguicoso), ele
                # ja abre fresco com a juncao/aprendizado.
                if getattr(self, "tela_grafo_widget", None) \
                        is not None:
                    self.tela_grafo_widget.recarregar(
                        selecionar_id=acao.get("selecionar_id"))
            except Exception:
                pass
        elif tipo == "autoevolucao":
            # 3 ideias com o cerebro em thread (v6.7.7): a tela
            # nao trava; o resultado entra na Conversa depois.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_autoevolucao():
                try:
                    import modo_vivo as _mv
                    resultado = _mv.obter_modo_vivo(
                        janela=self).autoevoluir(origem="manual")
                    texto = resultado.get("resposta", "")
                except Exception as exc:
                    texto = ("Não consegui pensar em melhorias "
                             "agora, Senhor: %s" % exc)
                try:
                    self.worker.autoconserto_pronto.emit(texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_autoevolucao,
                             daemon=True).start()
        elif tipo in ("olhar_tela", "clipboard_uso",
                      "rodar_comando_copiado"):
            # Percepcao de tela/clipboard (v6.9.1): captura,
            # visao e cerebro em thread; resposta volta
            # pelo sinal de sempre, sem travar a tela.
            # Comando copiado confirmado (v7.2.9) tambem
            # roda em thread: a tela nao trava e a saida
            # resumida volta pra Conversa.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_tela(tipo=tipo, acao=acao):
                try:
                    import modo_vivo as _mv
                    servico = _mv.obter_modo_vivo(
                        janela=self)
                    if tipo == "olhar_tela":
                        texto = servico.olhar_tela()
                    elif tipo == "rodar_comando_copiado":
                        texto = servico \
                            .executar_comando_copiado_confirmado()
                    else:
                        texto = servico.aceitar_clipboard(
                            acao.get("acao") or "explicar")
                except Exception:
                    texto = ("Tropecei nisso aqui "
                             "dentro, Senhor — nao rodei "
                             "nem guardei nada. Tenta de "
                             "novo que eu confiro.")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_tela,
                             daemon=True).start()
        elif tipo in ("tocar_tv", "configurar_tv",
                      "retomar_tv"):
            # TV (v6.9.9): descoberta + DIAL em thread.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_tv(tipo=tipo, acao=acao):
                try:
                    import modo_vivo as _mv
                    servico = _mv.obter_modo_vivo(
                        janela=self)
                    if tipo == "tocar_tv":
                        texto = servico.tocar_na_tv(
                            acao.get("busca") or "",
                            alvo=acao.get("alvo") or "")
                    elif tipo == "retomar_tv":
                        texto = servico.retomar_pareamento_tv()
                    else:
                        texto = servico.configurar_tv()
                except Exception:
                    texto = ("Tropecei falando com a TV "
                             "agora, Senhor — não forcei "
                             "nada. Confere se ela tá "
                             "ligada na rede e tenta de novo.")
                try:
                    self.worker.autoconserto_pronto.emit(texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_tv,
                             daemon=True).start()
        elif tipo == "defesa_roteador":
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_defesa_roteador(acao=acao):
                try:
                    import defesa_roteador as _dr
                    _abridor = getattr(
                        self, "_abridor_navegador", None)
                    _res = _dr.executar(
                        (acao or {}).get("pedido") or {},
                        abridor=_abridor)
                    texto = _res["texto"]
                except Exception:
                    texto = ("Tropecei no teste do "
                             "roteador, Senhor — não "
                             "forcei nada.")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_defesa_roteador,
                daemon=True).start()
        elif tipo == "autonomia_resolver":
            # Sem rodinha (v7.18.7): planeja, executa pelo
            # roteador real, verifica e corrige sozinho.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_autonomia(acao=acao):
                try:
                    import autonomia as _aut
                    import comandos as _cmd
                    objetivo = (acao or {}).get(
                        "objetivo", "")
                    def _executar(texto):
                        tratado, resposta, sub = \
                            _cmd.processar_comando(texto)
                        if not tratado:
                            return {"ok": False,
                                    "texto": resposta or ""}
                        if sub and sub.get("tipo") in (
                                "autocuidado",
                                "se_consertar"):
                            import autocuidado as _ac
                            if sub["tipo"] == \
                                    "se_consertar":
                                return _ac.se_consertar()
                            return {"ok": True, "texto":
                                    _ac.executar_ciclo(
                                        forcar=True)["texto"]}
                        return {"ok": True,
                                "texto": resposta or ""}
                    alternativas = []
                    if "consert" in objetivo or \
                            "arruma" in objetivo:
                        alternativas.append("se conserta")
                    if "cuida" in objetivo or \
                            "limpa" in objetivo:
                        alternativas.append("se cuida")
                    resultado = _aut.resolver(
                        objetivo, _executar,
                        alternativas=alternativas)
                    texto = resultado["texto"]
                    try:
                        import modo_vivo as _mv_aut
                        _servico = _mv_aut.obter_modo_vivo(
                            janela=self)
                        _res = resultado.get("resultado")
                        _servico.motor.registrar(
                            "autonomia_liberada",
                            "Autonomia liberada: %s"
                            % objetivo[:120],
                            motivo="freio so sistema/"
                                   "segredos (ordem do "
                                   "Senhor)",
                            resultado=("resolveu" if
                                       resultado.get("ok")
                                       else "caiu tentando"),
                            origem="autonomia",
                            desfazer=(_res.get("desfazer")
                                      if isinstance(
                                          _res, dict)
                                      else None))
                    except Exception:
                        pass
                    if not resultado["ok"] and \
                            not resultado.get("freio"):
                        try:
                            import erros_muse
                            erros_muse.enfileirar(
                                "autonomia: caiu tentando",
                                objetivo[:140])
                        except Exception:
                            pass
                except Exception:
                    texto = ("Caí tentando, Senhor — "
                             "guardei a lição e não "
                             "forcei nada perigoso.")
                try:
                    self.worker.autoconserto_pronto.emit(texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_autonomia,
                             daemon=True).start()
        elif tipo == "autonomia_desfazer":
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_desfazer_aut():
                try:
                    import autonomia as _aut2
                    import comandos as _cmd2
                    def _desfazer(descritor):
                        texto_cmd = ""
                        if isinstance(descritor, dict):
                            texto_cmd = str(
                                descritor.get("texto")
                                or descritor.get("comando")
                                or "")
                        if not texto_cmd:
                            return {"ok": False,
                                    "texto": "sem comando"}
                        if _aut2.freio(texto_cmd):
                            return {"ok": False,
                                    "texto": "freio"}
                        tratado, resposta, _sub = \
                            _cmd2.processar_comando(
                                texto_cmd)
                        return {"ok": bool(tratado),
                                "texto": resposta or ""}
                    texto = _aut2.desfazer_ultima(
                        _desfazer)["texto"]
                except Exception:
                    texto = ("Tropecei desfazendo, "
                             "Senhor — registrado.")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_desfazer_aut,
                daemon=True).start()
        elif tipo in ("autocuidado", "se_consertar"):
            # Autocuidado (v7.18.5) em thread: diagnostico,
            # limpeza, backup e saude nao travam a tela.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_autocuidado(tipo=tipo):
                try:
                    import modo_vivo as _mv
                    servico = _mv.obter_modo_vivo(janela=self)
                    if tipo == "se_consertar":
                        import autocuidado as _ac
                        texto = _ac.se_consertar(
                            pasta_dados=servico.motor
                            .pasta_dados)["texto"]
                    else:
                        texto = servico.autocuidar_agora(
                            origem="manual").get("texto", "")
                except Exception:
                    texto = ("Tropecei me cuidando, Senhor "
                             "— não forcei nada e arquivo "
                             "seu ficou intacto. Tenta de "
                             "novo daqui a pouco.")
                try:
                    self.worker.autoconserto_pronto.emit(texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_autocuidado,
                             daemon=True).start()
        elif tipo == "aprender_sabedoria":
            # Sede manual (v6.9.9): pesquisa + cerebro em
            # thread, resultado entra na Conversa depois.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_sabedoria():
                try:
                    import modo_vivo as _mv
                    resultado = _mv.obter_modo_vivo(
                        janela=self).aprender_agora(
                            origem="manual")
                    texto = resultado.get("texto", "")
                except Exception:
                    texto = ("Tropecei aprendendo agora, "
                             "Carlos — não guardei nada "
                             "pela metade. Tenta de novo.")
                try:
                    self.worker.autoconserto_pronto.emit(texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_sabedoria,
                             daemon=True).start()
        elif tipo == "reflexao":
            # Reflexao pedida no chat (v6.7.13): thread, a
            # tela nao trava esperando o cerebro.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_reflexao():
                try:
                    import modo_vivo as _mv
                    resultado = _mv.obter_modo_vivo(
                        janela=self).refletir(origem="manual")
                    texto = resultado.get("resposta", "")
                except Exception as exc:
                    texto = ("Não consegui refletir agora, "
                             "Carlos: %s" % exc)
                try:
                    self.worker.autoconserto_pronto.emit(texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_reflexao,
                             daemon=True).start()
        elif tipo == "timer":
            # Timers DESATIVADO na v6.3 (o código ficou em
            # oculto/timers.py): o comando de chat não inicia mais
            # timer nenhum — só avisa, em vez de quebrar.
            self.enviar_resposta_sistema(
                "Timers está desativado por enquanto. Volta depois.")
        elif tipo == "lembrete":
            self._adicionar_lembrete_em_segundos(acao.get("texto", ""), int(acao.get("segundos", 60)))
        elif tipo == "verificar_pc":
            try:
                self._garantir_tela(3)
                self.tela_meupc.verificar_pc()
            except Exception:
                self.executar_acao_pc("verificar")
        elif tipo == "otimizar_pc":
            # Catalogo fechado e medido (v7.1.4) em
            # thread; resultado com numeros na Conversa
            # pelo sinal de sempre. Eu me otimizo junto:
            # coleta de memoria com RSS antes/depois.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            def _rodar_otimizar():
                try:
                    import gc as _gc
                    def _rss_mb():
                        try:
                            with open(
                                    "/proc/self/status",
                                    encoding="utf-8") as f:
                                for linha in f:
                                    if linha.startswith(
                                            "VmRSS:"):
                                        return int(
                                            linha.split()[1]
                                        ) / 1024.0
                        except Exception:
                            pass
                        return 0.0
                    rss_antes = _rss_mb()
                    coletados = _gc.collect()
                    rss_depois = _rss_mb()
                    import otimizar_pc as _otimizar
                    resultado = _otimizar.otimizar()
                    texto = resultado.get("texto") or ""
                    texto += (
                        "\n• Minha memória: %.0f MB → "
                        "%.0f MB depois da coleta (%d "
                        "objeto(s) coletado(s))."
                        % (rss_antes, rss_depois,
                           coletados))
                except Exception as exc:
                    texto = (
                        "Tropecei otimizando, Senhor "
                        "(%s) — não vou fingir ganho. "
                        "Tenta de novo daqui a pouco."
                        % exc)
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_otimizar,
                daemon=True).start()
        elif tipo == "desfazer_otimizacao":
            # v7.11.2: desfaz ajustes leves + quarentena.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))

            def _rodar_desfazer():
                try:
                    import diagnostico_pc as _diag
                    resultado = _diag.desfazer()
                    texto = resultado.get("texto") or ""
                except Exception:
                    texto = ("Tropecei desfazendo, Senhor "
                             "— não juro que voltou.")
                self._registrar_diario_tema(
                    "otimizacao_leve", texto[:200],
                    motivo="desfazer a pedido do Senhor")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_desfazer,
                daemon=True).start()
        elif tipo == "tocar_musica":
            busca = acao.get("busca")
            if busca:
                # "toca <nome>": abre a busca do Spotify com o nome.
                url = "https://open.spotify.com/search/" + urllib.parse.quote(busca)
                os.system(f"xdg-open {url} >/dev/null 2>&1 &")
                try:
                    if getattr(self, "tela_musica", None) \
                            is not None:
                        self.tela_musica.atualizar_faixa()
                except Exception:
                    pass
            else:
                try:
                    if getattr(self, "tela_musica", None) \
                            is None:
                        raise RuntimeError("musica preguicosa")
                    self.tela_musica.tocar_pausar()
                except Exception:
                    os.system("spotify >/dev/null 2>&1 &")
        elif tipo == "desfazer_organizacao":
            _ok, mensagem = desfazer_ultima_organizacao()
            self.enviar_resposta_sistema(mensagem)
        elif tipo == "reconhecimento_rosto":
            # v6.7.2: abre Protecao com rosto e inicia o fluxo
            # (reconhecer cadastrado ou cadastrar com nome), sem
            # cerebro. A resposta entra no historico da Conversa
            # sem roubar a tela (manter_tela em enviar_mensagem).
            self.trocar_tela(10, "Proteção")
            try:
                self.tela_protecao.iniciar_fluxo_reconhecimento(
                    nome=acao.get("nome"),
                    cadastrar=bool(acao.get("cadastrar")),
                    relacao=acao.get("relacao"))
            except Exception:
                pass
        elif tipo == "abrir_app":
            app = acao.get("app")
            comandos_app = {"calculadora": "gnome-calculator", "arquivos": "xdg-open ~",
                            "terminal": "gnome-terminal", "navegador": "xdg-open https://www.google.com",
                            "spotify": "spotify", "youtube": "xdg-open https://www.youtube.com"}
            cmd = comandos_app.get(app)
            if cmd:
                os.system(cmd + " >/dev/null 2>&1 &")

    def _executar_acao_confirmada(self, acao):
        tipo = acao.get("tipo")
        if tipo == "defesa_backup":
            # v7.11.9: backup pendrive so com sim.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))
            pendrive = acao.get("pendrive") or ""

            def _rodar_backup(pendrive=pendrive):
                try:
                    import defesa_rede as _dr
                    texto = _dr.fazer_backup_pendrive(
                        pendrive)["texto"]
                    texto += "\n" + _dr.\
                        conferir_github()["texto"]
                except Exception:
                    texto = ("Tropecei no backup, "
                             "Senhor — não juro "
                             "cópia que não conferi.")
                self._registrar_diario_tema(
                    "defesa_backup", texto[:200],
                    motivo="sim do Senhor; fora da "
                           "rede; sem segredo")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(target=_rodar_backup,
                             daemon=True).start()
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. Copiando pro "
                "pendrive e testando a restauração…")
            return
        if tipo == "wifi_revelar":
            # So tela local, apos sim local: dialogo
            # com a senha, nada em Conversa/Diario/
            # Telegram/correio/log, sem falar em voz.
            try:
                import wifi_salvas as _wifi_rev
                senha_sudo = None
                try:
                    import senha_cofre as _cofre_wifi
                    senha_sudo = _cofre_wifi. \
                        obter_senha()
                except Exception:
                    senha_sudo = None
                resultado = _wifi_rev.recuperar_senha(
                    rede=acao.get("rede") or "",
                    senha_sudo=senha_sudo)
            except Exception:
                resultado = {"ok": False,
                             "erro": "tropecei lendo "
                                     "as redes salvas"}
            if not resultado.get("ok"):
                self.enviar_resposta_sistema(
                    resultado.get("erro")
                    or "Não consegui recuperar, "
                       "Senhor.", falar=False)
                return
            try:
                caixa = QMessageBox(self)
                caixa.setWindowTitle(
                    "Senha do Wi-Fi salvo")
                caixa.setText(
                    "Rede: %s\nSenha: %s\n\n"
                    "Só aqui na tela, Senhor. "
                    "Fecha quando anotar."
                    % (resultado.get("rede"),
                       resultado.get("senha")))
                caixa.setTextInteractionFlags(
                    Qt.TextSelectableByMouse)
                caixa.exec_()
            except Exception:
                pass
            self.enviar_resposta_sistema(
                "Mostrei a senha da rede %s só "
                "aqui na tela, Senhor — não foi "
                "pro Telegram nem ficou registrada."
                % resultado.get("rede"),
                falar=False)
            return
        if tipo in ("instalar_zram", "remover_zram"):
            # v7.11.4: so com o sim dele, depois do
            # plano. Thread (apt demora), antes/depois
            # medido, Diario honesto, senha so do
            # cofre via stdin — nunca no texto.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))

            def _rodar_zram(tipo=tipo):
                try:
                    import zram_pc as _zram
                    if tipo == "instalar_zram":
                        resultado = _zram.instalar(
                            confirmado=True)
                    else:
                        resultado = _zram.remover(
                            confirmado=True)
                    texto = resultado.get("texto") or ""
                except Exception:
                    texto = ("Tropecei no zram, Senhor "
                             "— não vou fingir que "
                             "mexeu. Tenta de novo "
                             "daqui a pouco.")
                self._registrar_diario_tema(
                    "zram", texto[:200],
                    motivo="sim explicito do Senhor; "
                           "senha so do cofre, "
                           "reversivel")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_zram, daemon=True).start()
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. %s o zram e "
                "conferindo o efeito…" % (
                    "Instalando"
                    if tipo == "instalar_zram"
                    else "Removendo"))
            return
        if tipo == "otimizar_pc_leve":
            # v7.11.2: so com o sim dele, depois do
            # plano. Thread, antes/depois medido,
            # Diario honesto, reversivel.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))

            def _rodar_leve():
                try:
                    import diagnostico_pc as _diag
                    resultado = _diag.otimizar(
                        confirmado=True)
                    texto = resultado.get("texto") or ""
                except Exception:
                    texto = ("Tropecei otimizando leve, "
                             "Senhor — não vou fingir "
                             "ganho.")
                self._registrar_diario_tema(
                    "otimizacao_leve", texto[:200],
                    motivo="sim explicito do Senhor; "
                           "gratis e reversivel, sem "
                           "sudo, olhos ligados")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass
            threading.Thread(
                target=_rodar_leve, daemon=True).start()
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. Otimizando leve "
                "e medindo antes/depois…")
            return
        if tipo in ("upload_github",
                    "upload_github_publico"):
            # So chega aqui com o "sim" explicito
            # dele, depois de mostrar repo/branch/
            # arquivos/tamanho (v7.7.8; comando
            # continua pedindo sim na v7.8.4).
            # Thread: rede nao trava tela nem olhos.
            turno_gh = getattr(
                self, "_turno_atual", None)
            publico = tipo == "upload_github_publico"
            if self._iniciar_envio_github(
                    origem="sim", publico=publico,
                    turno=turno_gh):
                self.enviar_resposta_sistema(
                    "Com seu sim, Senhor. Enviando "
                    "pro GitHub e conferindo…")
            else:
                self.enviar_resposta_sistema(
                    "Já estou enviando pro GitHub, "
                    "Senhor. Um instante.")
            return
        if tipo == "instalar_completo":
            # So com o sim dele, depois do plano com
            # lista + tamanho (v7.8.7, estagio 2).
            self.iniciar_instalacao_completa(
                origem="comando")
            return
        if tipo in ("descoberta_propria",
                    "descobrir_aparelhos"):
            # So com o sim dele (v7.7.4).
            self._executar_acao(acao)
            return
        if tipo in ("agente_regra_whatsapp",
                    "agente_fonte_publica",
                    "agente_abrir_fonte_publica"):
            # So chega aqui com o 'sim' explicito
            # dele, depois de mostrar regra/fonte.
            try:
                import agente_pessoal as _ag_conf
                if tipo == "agente_regra_whatsapp":
                    import whatsapp_ultron as _wa_conf
                    _ok, texto = _wa_conf.\
                        definir_resposta_automatica(
                            True,
                            regra=acao.get("regra")
                            or "",
                            aprovada_por_ele=True)
                    diario = ("Regra de auto-resposta "
                              "do WhatsApp aprovada "
                              "pelo Senhor e guardada "
                              "(sem leitura da conta, "
                              "nao responde ninguem)")
                elif tipo == "agente_fonte_publica":
                    _ok, texto = _ag_conf.\
                        adicionar_fonte_publica(
                            acao.get("url") or "",
                            nome=acao.get("nome")
                            or "",
                            confirmado=True)
                    diario = ("Fonte publica de "
                              "camera cadastrada com "
                              "confirmacao do Senhor "
                              "(%s)"
                              % (acao.get("nome")
                                 or "?"))
                else:
                    _ok, texto = _ag_conf.\
                        abrir_fonte_publica(
                            acao.get("url") or "",
                            confirmado=True)
                    diario = ("Fonte publica aberta "
                              "no navegador com o sim "
                              "do Senhor (%s)"
                              % (acao.get("nome")
                                 or "?"))
            except Exception:
                texto = ("Tropecei aqui dentro, "
                         "Senhor — não juro que deu "
                         "certo. Não fiz nada pra "
                         "fora.")
                diario = ("Acao do agente pessoal "
                          "confirmada tropecou; nada "
                          "confirmado")
            self._registrar_diario_tema(
                "agente_pessoal", diario,
                motivo="sim explicito dele")
            self.enviar_resposta_sistema(texto)
            return
        if tipo == "biblioteca_baixar":
            # So chega aqui com o 'sim' explicito
            # dele, depois do tamanho mostrado.
            # Thread: download nao trava a tela;
            # sem fonte segura, confessa sem fingir.
            turno_bib = getattr(
                self, "_turno_atual", None)

            def _rodar_bib():
                try:
                    import biblioteca_offline as _bib
                    resultado = _bib.baixar(
                        acao.get("modulo"),
                        confirmado=True)
                    texto = resultado.get("texto") or ""
                except Exception:
                    texto = ("Tropecei baixando da "
                             "biblioteca offline, "
                             "Senhor. Não juro que "
                             "baixei nada.")
                try:
                    self._registrar_diario_tema(
                        "biblioteca_offline",
                        texto[:200],
                        motivo="sim explicito dele, "
                               "um pacote por vez")
                except Exception:
                    pass
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": texto,
                        "turno": turno_bib,
                        "manter_tela": turno_bib
                                       is not None})
                except Exception:
                    pass

            threading.Thread(target=_rodar_bib,
                             daemon=True).start()
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. Baixando só "
                "esse pacote e conferindo.")
            return
        if tipo == "tela_escura_corrigir":
            # So chega aqui com o "sim" explicito
            # dele. Uma correcao, a escolhida,
            # conferida; piorou/nao conferiu: desfaz.
            turno_tela = getattr(
                self, "_turno_atual", None)

            def _rodar_tela():
                try:
                    import tela_escura as _te_conf
                    resultado = \
                        _te_conf.aplicar_correcao(
                            acao.get("diag") or {},
                            indice=int(
                                acao.get("indice")
                                or 0),
                            confirmado=True)
                    texto = resultado.get("texto") or ""
                except Exception:
                    texto = ("Tropecei corrigindo a "
                             "tela, Senhor. Não juro "
                             "que mudei nada.")
                try:
                    self._registrar_diario_tema(
                        "tela_escura", texto[:200],
                        motivo="sim explicito dele; "
                               "uma correcao por vez, "
                               "conferida")
                except Exception:
                    pass
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto",
                        "texto": texto,
                        "turno": turno_tela,
                        "manter_tela": turno_tela
                                       is not None})
                except Exception:
                    pass

            threading.Thread(target=_rodar_tela,
                             daemon=True).start()
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. Aplicando só "
                "esse passo e conferindo.")
            return
        if tipo == "casa_luz":
            # Apagar todas as luzes: so com o sim dele
            # (v7.5.2), pelo caminho da casa em thread.
            self._casa_pedido_thread(
                acao.get("pedido") or {"tipo": tipo})
            return
        if tipo == "assistente_fechar_programa":
            # Fechar programa conhecido: so com o sim
            # dele (v7.5.2), conferindo se saiu.
            turno_fechar = getattr(
                self, "_turno_atual", None)

            def _rodar_fechar():
                try:
                    import comandos_assistente as _assist
                    texto = _assist.fechar_programa(
                        acao.get("nome") or "",
                        acao.get("processo") or "")
                except Exception:
                    texto = ("Tropecei fechando, "
                             "Senhor. Não forcei nada.")
                try:
                    self.worker.acao_v718.emit({
                        "tipo": "texto", "texto": texto,
                        "turno": turno_fechar,
                        "manter_tela":
                            turno_fechar is not None})
                except Exception:
                    pass

            threading.Thread(target=_rodar_fechar,
                             daemon=True).start()
            return
        if tipo in ("ha_atualizar",
                    "ha_bluetooth_passive_guia",
                    "ha_desativar_bluetooth_guia",
                    "navegador_site_novo",
                    "ha_reiniciar",
                    "ha_reiniciar_host",
                    "ha_entidade_sensivel",
                    "ha_criar_automacao",
                    "ha_criar_cena",
                    "ha_criar_backup",
                    "ha_restaurar_backup",
                    "ha_apagar_automacao",
                    "ha_apagar_cena",
                    "ha_roku_adicionar",
                    "ha_roku_testar",
                    "ha_rede_conectar",
                    "navegador_clique_sensivel"):
            # v7.9.5/v7.9.6: so com o 'sim' dele
            # pra AQUELA acao; executa so ela em
            # thread e confere (casa_pagina).
            turno_cp = getattr(
                self, "_turno_atual", None)
            destino_cp = None
            if turno_cp is not None:
                destino_cp = turno_cp.get("chat_id") \
                    if isinstance(turno_cp, dict) \
                    else None
            self.enviar_resposta_sistema(
                "Com seu sim, Senhor. Fazendo só "
                "isso e conferindo.", falar=False)
            self._rodar_casa_pagina(
                None, origem=("telegram"
                              if destino_cp
                              is not None
                              else "local"),
                destino=destino_cp, muse=False,
                confirmado=acao)
            return
        if tipo == "reiniciar_ha":
            # v7.3.7: so chega aqui com o "sim" dele.
            # Thread: reiniciar + conferir a volta pode
            # levar 1-3 min e nao trava a tela.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))

            def _rodar_reiniciar_ha():
                try:
                    import casa_ha as _casa
                    if acao.get("alvo") == \
                            "desligar_host":
                        _ok, texto = _casa.\
                            desligar_servidor_host(
                                confirmado=True)
                    elif acao.get("alvo") == "host":
                        _ok, texto = _casa.\
                            reiniciar_servidor_host(
                                confirmado=True)
                    else:
                        _ok, texto = _casa.\
                            reiniciar_home_assistant(
                                confirmado=True)
                except Exception:
                    texto = ("Tropecei reiniciando o "
                             "HA, Senhor. Não confirmo.")
                try:
                    self._motor_vivo().registrar(
                        "casa_ha_reiniciar", texto[:200],
                        motivo="Carlos confirmou no chat",
                        origem="casa")
                except Exception:
                    pass
                try:
                    self.worker.autoconserto_pronto.\
                        emit(texto)
                except Exception:
                    pass

            threading.Thread(
                target=_rodar_reiniciar_ha,
                daemon=True).start()
            self.enviar_resposta_sistema(
                "Desligando o servidor da casa, "
                "Senhor. Já confiro que caiu — "
                "ele não volta sozinho."
                if acao.get("alvo") ==
                "desligar_host" else
                "Reiniciando o servidor da casa "
                "completo, Senhor. O painel some "
                "por mais tempo; já confiro a "
                "volta."
                if acao.get("alvo") == "host" else
                "Fazendo o reinício rápido da "
                "casa, Senhor (só o Home "
                "Assistant). Já confiro a volta.")
            return
        if tipo in ("baixar_cerebro_local",
                    "remover_cerebro_local",
                    "whatsapp_enviar"):
            # So chega aqui com o sim explicito dele
            # (plano/contato+texto exato mostrados antes).
            # Thread: download nao trava a tela.
            self._fila_autoconserto_turnos.append(
                getattr(self, "_turno_atual", None))

            def _rodar_v725(tipo=tipo, acao=acao):
                try:
                    if tipo == "whatsapp_enviar":
                        # v7.8.3: area ainda ligada +
                        # abre conversa oficial pronta
                        # (ele aperta enviar); Diario
                        # so metadado (sem nome/texto/
                        # telefone da conversa).
                        import agente_pessoal as _ag_env
                        try:
                            _registrador = self.\
                                _motor_vivo().registrar
                        except Exception:
                            _registrador = None
                        resultado = _ag_env.\
                            confirmar_whatsapp(
                                acao.get("pendencia"),
                                sim_explicito=True,
                                registrador=_registrador)
                        texto = resultado.get(
                            "mensagem", "")
                    else:
                        import cerebro_local as _cl
                        modelo = acao.get("modelo") \
                            or _cl.MODELO_LEVE
                        if tipo == "baixar_cerebro_local":
                            deteccao = \
                                _cl.detectar_ollama()
                            if not deteccao.get(
                                    "instalado"):
                                import instalador as _inst
                                resultado_inst = \
                                    _inst.instalar(
                                        "ollama")
                                if resultado_inst.get(
                                        "estado") not in (
                                        "instalado",
                                        "ja_instalado"):
                                    texto = resultado_inst\
                                        .get("mensagem", "")
                                    raise _FimV725(texto)
                                deteccao = \
                                    _cl.detectar_ollama()
                            resultado = _cl.baixar_modelo(
                                modelo, confirmado=True,
                                deteccao=deteccao)
                        else:
                            resultado = _cl.remover_modelo(
                                modelo, confirmado=True)
                        texto = resultado.get(
                            "mensagem", "")
                        estado = _cl.carregar_estado()
                        if estado.get("modelo_escolhido"):
                            self.modelo_ativo = estado[
                                "modelo_escolhido"]
                except _FimV725 as fim:
                    texto = str(fim)
                except Exception:
                    texto = ("Tropecei aqui dentro, "
                             "Senhor — não juro que deu "
                             "certo. Confere e tenta de "
                             "novo.")
                try:
                    self.worker.autoconserto_pronto.emit(
                        texto)
                except Exception:
                    pass

            threading.Thread(target=_rodar_v725,
                             daemon=True).start()
            self.enviar_resposta_sistema(
                "Com o seu sim, Senhor — cuidando disso "
                "agora, sem travar a tela. Já te conto o "
                "resultado conferido.")
            return
        if tipo == "criacao_abrir":
            # So chega aqui com o "sim" explicito dele.
            caminho = acao.get("caminho") or ""
            try:
                import criacoes as _criacoes
                import subprocess as _sp
                comando = _criacoes.comando_abrir(caminho)
                _sp.Popen(comando,
                          stdout=_sp.DEVNULL,
                          stderr=_sp.DEVNULL,
                          start_new_session=True)
                self.enviar_resposta_sistema(
                    "Com seu sim, %s %s, Senhor."
                    % ("abri" if caminho.endswith(".html")
                       else "executei",
                       os.path.basename(caminho)))
                try:
                    self._motor_vivo().registrar(
                        "criacao_aberta",
                        "Abri/executei a criação %s com o "
                        "sim do Carlos"
                        % os.path.basename(caminho),
                        origem="manual")
                except Exception:
                    pass
            except Exception:
                self.enviar_resposta_sistema(
                    "Tropecei abrindo a criação, Senhor — "
                    "ela continua guardada em "
                    "~/Ultron-criacoes.")
            return
        if tipo == "primeiro_uso":
            # O sim do guiado (v6.9.3): correio, olhos e
            # briefing pelos interruptores existentes.
            try:
                import primeiro_uso as _pu
                import modo_vivo as _mv
                texto = _pu.aplicar(
                    servico=_mv.obter_modo_vivo(janela=self))
            except Exception:
                texto = ("Tropecei configurando o "
                         "essencial, Senhor — nada foi "
                         "mexido. Diz 'configura o "
                         "essencial' que eu tento de novo.")
            self.enviar_resposta_sistema(texto)
        elif tipo == "atualizar_pc":
            # O sim dele: instala em thread, com progresso
            # e conferencia no fim (modo_vivo/atualizacao_pc).
            self._atualizar_pc_thread(
                total=acao.get("total"))
        elif tipo == "instalar_pacote":
            # "sim, instala": agora sim, em thread. Senha
            # guardada (sudo -S) ou janela do sistema;
            # programa do GitHub oficial (v7.2.7) nao pede
            # senha nenhuma.
            pacotes_confirmados = acao.get("pacotes") or []
            try:
                import instalador as _inst
                if pacotes_confirmados and all(
                        _inst.eh_github(p)
                        for p in pacotes_confirmados):
                    aviso = (
                        "Beleza, Senhor: vou instalar. "
                        + " ".join(
                            "O %s eu %s."
                            % (_inst.rotulo(p),
                               _inst._texto_fonte_github(p))
                            for p in pacotes_confirmados)
                        + " Vou te contando aqui e confirmo "
                          "só depois de conferir.")
                else:
                    aviso = (
                        "Beleza, Senhor: vou instalar. Na "
                        "hora da senha, %s. Já te conto o "
                        "resultado conferido."
                        % _inst.texto_caminho_senha())
            except Exception:
                aviso = ("Beleza, Senhor: vou instalar. "
                         "Já te conto o resultado "
                         "conferido.")
            self.enviar_resposta_sistema(aviso)
            self._instalar_pacotes_thread(
                acao.get("pacotes") or [],
                confirmado=True, origem="confirmacao")
        elif tipo == "desinstalar_ultron":
            # v7.15.11: sim explicito — despedida,
            # para servicos, deletor destacado apaga
            # o sistema dele e o processo sai (75,
            # vigia nao revive).
            QTimer.singleShot(
                700, self._autodestruir)
        elif tipo == "desligar_ultron":
            # v7.10.8: sim confirmado — desliga so o
            # Ultron (nunca o PC; esse e o tipo
            # 'desligar' abaixo, fluxo antigo).
            QTimer.singleShot(
                700, lambda: self.desligar_ultron(
                    origem="chat"))
        elif tipo == "desligar":
            minutos = int(acao.get("minutos", 30))
            self.enviar_resposta_sistema(f"Desligando em {minutos} minutos. Para cancelar, rode: shutdown -c")
            os.system(f"shutdown +{minutos} >/dev/null 2>&1 &")
        elif tipo == "organizar":
            # Anuncia na Conversa na hora (v7.1.1): pasta
            # criada com nome certo, por que e "desfaz isso".
            detalhe = organizar_area_trabalho_detalhado(
                executar=True,
                motivo="você confirmou a organização "
                       "na Conversa")
            if detalhe.get("erro"):
                self.enviar_resposta_sistema(detalhe["erro"])
            elif detalhe.get("anuncio"):
                self.enviar_resposta_sistema(
                    detalhe["anuncio"])
            else:
                self.enviar_resposta_sistema(
                    "Sua área de trabalho já está organizada, "
                    "Senhor, não achei arquivos soltos.")

    def _montar_prompts(self, prompt):
        # (prompt_nuvem, prompt_local): persona + resumo vivo
        # (Diario, humor/energia, rede Wi-Fi, agendamentos da
        # webcam) + lembrancas do grafo + memoria + pergunta.
        # A nuvem (Groq/Gemini) recebe o completo; o Ollama
        # local recebe o CURTO (v6.7.3: persona resumida, sem
        # o JSON inteiro da memoria) pra responder em tempo
        # util no AMD A10 com modelo leve.
        self.dados_memoria = carregar_memoria()
        contexto_grafo = ""
        try:
            if contexto_grafo_para_pergunta is not None:
                contexto_grafo = contexto_grafo_para_pergunta(prompt) or ""
        except Exception:
            contexto_grafo = ""
        # v6.7.6: a nuvem nao recebe mais o JSON inteiro da
        # memoria (ia junto caminho de vault, aparencia, tudo).
        # O contexto e o bloco core curto + lembrancas
        # relevantes com relacoes, com orcamento, montado em
        # cerebro.contexto_grafo_para_pergunta.
        memoria_texto = ""
        # Skill aprendida (v7.2.4): so quando o assunto
        # bate, com teto; uso real registrado no Diario.
        contexto_skills = ""
        try:
            import skills_importador as _skills
            contexto_skills = _skills.contexto_para_pergunta(
                prompt) or ""
        except Exception:
            contexto_skills = ""
        prompt_nuvem = None
        if montar_prompt_chat is not None:
            try:
                prompt_nuvem = montar_prompt_chat(
                    prompt, memoria_texto=memoria_texto,
                    contexto_grafo=contexto_grafo,
                    contexto_skills=contexto_skills)
            except TypeError:
                try:
                    prompt_nuvem = montar_prompt_chat(
                        prompt, memoria_texto=memoria_texto,
                        contexto_grafo=contexto_grafo)
                except Exception:
                    prompt_nuvem = None
            except Exception:
                prompt_nuvem = None
        if prompt_nuvem is None:
            partes = []
            if contexto_grafo:
                partes.append(f"[LEMBRANÇAS DO GRAFO]\n{contexto_grafo}")
            partes.append(f"[PERGUNTA]: {prompt}")
            prompt_nuvem = "\n\n".join(partes)
        prompt_local = prompt_nuvem
        if montar_prompt_chat_curto is not None:
            try:
                prompt_local = montar_prompt_chat_curto(
                    prompt, contexto_grafo=contexto_grafo,
                    contexto_skills=contexto_skills)
            except TypeError:
                try:
                    prompt_local = montar_prompt_chat_curto(
                        prompt, contexto_grafo=contexto_grafo)
                except Exception:
                    prompt_local = prompt_nuvem
            except Exception:
                prompt_local = prompt_nuvem
        return prompt_nuvem, prompt_local

    def _montar_prompt_com_contexto(self, prompt):
        return self._montar_prompts(prompt)[0]

    def _diagnostico_chat(self):
        # Diagnostico rapido (sem testar a nuvem) com cache de
        # 30 s: chave salva/removida ou modelo trocado invalida
        # na hora. Roda na thread do chat, nunca na da tela.
        chave_cache = (
            bool(getattr(self, "chave_groq", "")),
            bool(getattr(self, "chave_gemini", "")),
            getattr(self, "modelo_ativo", ""),
            getattr(self, "modo_cerebro", "auto"),
        )
        cache = getattr(self, "_diag_chat_cache", None)
        agora = _time.time()
        if cache is not None and cache[1] == chave_cache \
                and agora - cache[0] < 30:
            return cache[2]
        diag = diagnosticar_cerebros(self, testar=False)
        self._diag_chat_cache = (agora, chave_cache, diag)
        return diag

    def _chamar_cerebro_chat(self, prompt_com_memoria, registro,
                             prompt_local=None,
                             pergunta=None):
        # v6.7.3: diagnostico ANTES de chamar. Nenhum cerebro
        # utilizavel (sem chave Groq/Gemini e Ollama parado/
        # sem modelo): avisa UMA vez, em personagem e com a
        # solucao; nas mensagens seguintes, frase de reserva
        # variada com o motivo — nunca o mesmo "travei" sempre
        # e sem esperar timeout de cerebro morto. Com cerebro
        # utilizavel: failover detalhado na ordem configurada,
        # prompt curto pro Ollama, timeout adaptativo, cada
        # tentativa alimentando o aprendizado.
        def _tentou(provedor, ok, duracao, motivo=None):
            registro["provedor"] = provedor
            registro["aprendizado_registrado"] = True
            if provedor == "ollama" and ok:
                # Local pesado na pratica (v7.2.5): reduz
                # pro leve sozinho e avisa na Conversa.
                try:
                    import cerebro_local as _cl
                    reducao = _cl.avaliar_lentidao(
                        {"modelo": getattr(
                            self, "modelo_ativo", ""),
                         "segundos": float(duracao or 0),
                         "tokens_s": None},
                        modelo_atual=getattr(
                            self, "modelo_ativo", ""))
                    if reducao.get("reduziu"):
                        self.modelo_ativo = _cl.MODELO_LEVE
                        registro["aviso_reducao"] = \
                            reducao["aviso"]
                except Exception:
                    pass
            try:
                if registrar_resposta is not None:
                    peso = None
                    if provedor == "ollama":
                        try:
                            import cerebro_local as _cl2
                            peso = _cl2.peso_modelo(
                                getattr(self,
                                        "modelo_ativo",
                                        ""))
                        except Exception:
                            peso = None
                    registrar_resposta(
                        provedor, ok, max(0.0, duracao),
                        tarefa=registro.get("tarefa"),
                        motivo_falha=motivo, peso=peso)
            except Exception:
                pass

        diag = self._diagnostico_chat()
        ordem, falhas_previas, _diag = ordem_utilizavel(
            self, diagnostico=diag)
        # Automatico local-primeiro (v7.2.6): segredo
        # nenhum; privado local (nuvem so resumo
        # autorizado); dificil nuvem; sensivel nunca
        # cerebro de teste; limite descansa e troca.
        # Forcado dele manda na ordem, mas as travas de
        # segredo/sensivel valem sempre.
        decisao = {}
        try:
            decisao = rotear_pergunta(
                pergunta or "",
                local_disponivel=any(
                    item[0] == "ollama" for item in ordem),
                nuvem_disponivel=any(
                    item[0] != "ollama" for item in ordem))
            registro["tarefa"] = decisao.get("tarefa")
            modo = getattr(self, "modo_cerebro", "auto") \
                or "auto"
            if decisao.get("destino") == "nenhum":
                registro["rota"] = decisao
                self._rota_ultima = decisao
                registro["aprendizado_registrado"] = True
                return RESPOSTA_SEGREDO
            if modo == "auto":
                ordem = aplicar_roteamento(ordem, decisao)
            elif modo == "escolha":
                # v7.9.1: fixado primeiro, resto da
                # escada assume se ele morrer (mesmo
                # contexto); sensivel barra reserva
                # mesmo fixada, confessando depois.
                ordem = aplicar_roteamento(
                    ordem, decisao,
                    fixado=getattr(
                        self, "cerebro_ativo", None))
                registro["motor_fixado"] = getattr(
                    self, "cerebro_ativo", None)
            elif decisao.get("sensivel") or \
                    decisao.get("privado"):
                # v7.9.2: sensivel/privado SO no
                # local; gratuito/teste nenhum
                # recebe (Groq/Gemini inclusos).
                ordem = [item for item in ordem
                         if item[0] == "ollama"]
            else:
                # Codigo forcado tambem: vaga NVIDIA
                # vira Nemotron (reserva de codigo),
                # mesma posicao na escada.
                ordem = ajustar_reserva_codigo(
                    ordem, decisao)
            # v7.9.2: sensivel/privado sem local:
            # confessa e NAO manda pra provedor
            # gratuito/teste (nem resumo).
            if (decisao.get("privado")
                    or decisao.get("sensivel")) \
                    and not any(
                        item[0] == "ollama"
                        for item in ordem):
                registro["rota"] = decisao
                self._rota_ultima = decisao
                registro["aprendizado_registrado"] = True
                registro["falhas"] = falhas_previas
                return (
                    "Isso é sensível, Senhor, e meu "
                    "cérebro local tá fora. Não mando "
                    "pra provedor gratuito.")
            registro["rota"] = decisao
            self._rota_ultima = decisao
        except Exception:
            pass
        if not ordem:
            registro["sem_cerebro"] = True
            registro["aprendizado_registrado"] = True
            registro["falhas"] = falhas_previas
            if not getattr(self, "_aviso_sem_cerebro_mostrado",
                           False):
                self._aviso_sem_cerebro_mostrado = True
                # v7.6.6: fila uma por vez — a frase
                # pede so a primeira; o resto espera.
                self._pedidos_chave_detectados = [
                    (prov, "sem_chave")
                    for prov in ("groq", "gemini",
                                 "nvidia", "openrouter")
                    if (diag.get(prov) or {}).get(
                        "estado") == "sem_chave"]
                return aviso_sem_cerebro(
                    diag,
                    modo=getattr(self, "modo_cerebro", "auto")
                    or "auto")
            frase = frase_reserva(
                falhas_previas,
                evitar=getattr(self,
                               "_ultima_frase_reserva_chat", ""))
            self._ultima_frase_reserva_chat = frase
            return frase
        # Voltou a ter cerebro: o aviso unico pode valer de
        # novo se um dia ficar sem nenhum outra vez.
        self._aviso_sem_cerebro_mostrado = False

        chamadores = chamadores_padrao()
        # Ollama da Conversa usa a URL configurada da janela.
        chamadores["ollama"] = lambda texto, chave, modelo, \
            timeout=TIMEOUT_GERACAO_OLLAMA: \
            chamar_ollama_local(texto, modelo, url=OLLAMA_URL,
                                timeout_geracao=timeout)
        prompts = {}
        if prompt_local:
            prompts["ollama"] = prompt_local
        # Nuvem recebe contexto sem linha sensivel; se
        # for resumo autorizado, so o resumo (dado
        # original ficou no PC).
        prompt_nuvem = registro.get("resumo_nuvem")
        if prompt_nuvem is None:
            try:
                prompt_nuvem = filtrar_prompt_nuvem(
                    prompt_com_memoria)
            except Exception:
                prompt_nuvem = prompt_com_memoria
        if prompt_nuvem is None:
            registro["aprendizado_registrado"] = True
            return RESPOSTA_SEGREDO
        for item in ordem:
            if item[0] != "ollama":
                prompts[item[0]] = prompt_nuvem
        # Reserva de codigo (Nemotron) recebe SO o
        # pedido de codigo filtrado, sem contexto de
        # memoria/conversa: WhatsApp/e-mail/agenda/
        # segredo nao viajam pra ela nem escondidos
        # no contexto. Sem sobra limpa, ela sai.
        if decisao.get("reserva_codigo") and \
                any(item[0] == "nvidia" for item in ordem):
            try:
                pedido_limpo = filtrar_prompt_nuvem(
                    pergunta or "")
            except Exception:
                pedido_limpo = None
            if pedido_limpo:
                prompts["nvidia"] = (
                    "Pedido de código do Senhor. "
                    "Responda em português, direto e "
                    "curto, chamando ele de Senhor; "
                    "código limpo, graça só fora dele "
                    "e sem xingar.\n\n"
                    + pedido_limpo)
            else:
                ordem = [item for item in ordem
                         if item[0] != "nvidia"]
                prompts.pop("nvidia", None)
        # v7.17.8: cerebros em paralelo quando ajuda
        # (divisao/corrida/revisao/votacao); simples
        # e sensivel nem tentam — escada de sempre.
        _par = None
        try:
            _par = chamar_cerebros_paralelos(
                prompt_com_memoria, ordem, chamadores,
                decisao=decisao, pergunta=pergunta,
                prompts=prompts, ao_tentar=_tentou)
        except Exception:
            _par = None
        if _par and _par[0]:
            texto, usado, falhas, _plano = _par
            falhas = list(falhas_previas or []) + \
                list(falhas or [])
            registro["paralelo"] = _plano
            self._paralelo_ultimo = _plano
        else:
            self._paralelo_ultimo = None
            texto, usado, falhas = \
                chamar_com_failover_detalhado(
                    prompt_com_memoria, ordem, chamadores,
                    ao_tentar=_tentou, prompts=prompts,
                    falhas_previas=falhas_previas,
                    tarefa=decisao.get("tarefa"),
                    pergunta=pergunta,
                    conversa_recente=pergunta)
        registro["falhas"] = falhas
        # v7.2.7 (print do Carlos): chave recusada/limite/
        # caiu troca sozinho (failover acima) e avisa
        # curto UMA vez; sem nenhum cerebro, explica o
        # proximo passo e o caminho local — nunca so
        # "chave nao aceita" e parar.
        if not hasattr(self, "_avisos_falha_cerebro"):
            self._avisos_falha_cerebro = set()
        aviso = aviso_troca_cerebro(
            falhas, usado=usado,
            ja_avisou=self._avisos_falha_cerebro)
        if usado:
            registro["provedor"] = usado
            self._motor_ultimo_usado = usado
            # v7.9.1: fixado morto/barrado confessa
            # nomeando quem assumiu (contexto igual).
            try:
                import cerebro_trocavel as _ct_conf
                confissao = (
                    _ct_conf.aviso_fixado_barrado(
                        registro.get("motor_fixado"),
                        decisao)
                    or _ct_conf.aviso_fixado_morto(
                        falhas,
                        registro.get("motor_fixado"),
                        usado=usado))
            except Exception:
                confissao = ""
            # v7.9.2: chave recusada marca o provedor
            # (cooldown) e pede nova UMA por vez pelo
            # fluxo existente, mesmo se outro assumiu.
            invalidas_ok = [
                f.get("provedor") for f in (falhas or [])
                if isinstance(f, dict)
                and f.get("motivo") == "chave_invalida"
                and f.get("provedor")
                and not f.get("descansando")]
            pedido_chave = ""
            if invalidas_ok and aviso:
                self._pedidos_chave_detectados = [
                    (prov, "invalida")
                    for prov in invalidas_ok]
                try:
                    import segredo_conversa as _sc2
                    pedido_chave = _sc2.pedido_chave_nova(
                        invalidas_ok[0], "invalida")
                except Exception:
                    pedido_chave = ""
            partes = [p for p in (confissao, aviso,
                                  pedido_chave)
                      if p]
            if partes:
                registro["aviso_falha_cerebro"] = \
                    " ".join(partes)
                return texto + "\n\n" + \
                    registro["aviso_falha_cerebro"]
            return texto
        if aviso:
            registro["aviso_falha_cerebro"] = aviso
            invalidas = [
                f.get("provedor") for f in (falhas or [])
                if isinstance(f, dict)
                and f.get("motivo") == "chave_invalida"
                and f.get("provedor")]
            if invalidas:
                # Pede chave nova UMA por vez, dizendo
                # servico e motivo, sem ecoar a antiga.
                self._pedidos_chave_detectados = [
                    (prov, "invalida")
                    for prov in invalidas]
                try:
                    import segredo_conversa as _sc
                    return _sc.pedido_chave_nova(
                        invalidas[0], "invalida")
                except Exception:
                    pass
            return aviso
        return frase_sem_cerebro_curta()

    def chamar_ollama_inicio(self, prompt):
        self._ultima_pergunta_chat = prompt
        _inicio = _time.time()
        registro = {"provedor": "ollama"}
        try:
            prompt_com_memoria, prompt_local = \
                self._montar_prompts(prompt)
            chamar = lambda texto: self._chamar_cerebro_chat(
                texto, registro, prompt_local=prompt_local,
                pergunta=prompt)
            if garantir_persona is not None:
                # Rede de seguranca (v6.7.1): recusa generica de
                # chatbot nunca chega a Conversa — tenta de novo
                # com reforco de persona e, se repetir, responde
                # em personagem (variando, v6.7.3).
                resposta_texto = garantir_persona(
                    chamar, prompt_com_memoria, pergunta=prompt)
            else:
                resposta_texto = chamar(prompt_com_memoria)
            if registro.get("aviso_reducao"):
                resposta_texto = (
                    resposta_texto + "\n"
                    + registro["aviso_reducao"])
            if not registro.get("aprendizado_registrado"):
                self._registrar_aprendizado(registro["provedor"],
                                            resposta_texto, _inicio)
            self._falhas_ultima = registro.get("falhas")
            try:
                self.worker.provedor_usado.emit(
                    str(registro.get("provedor") or "ollama"))
            except Exception:
                pass
            self.worker.resposta_pronta.emit(resposta_texto)
        except Exception:
            # Erro cru (timeout, excecao, HTTP) nunca vai pra
            # Conversa — so a frase de reserva, variada.
            if not registro.get("aprendizado_registrado"):
                self._registrar_aprendizado(
                    registro["provedor"],
                    RESPOSTA_CEREBRO_TRAVADO, _inicio)
            frase = frase_reserva(
                registro.get("falhas"),
                evitar=getattr(self,
                               "_ultima_frase_reserva_chat", ""))
            self._ultima_frase_reserva_chat = frase
            self.worker.resposta_pronta.emit(frase)

    def _registrar_aprendizado(self, provedor, resposta_texto, inicio):
        # Alimenta o Cérebro que aprende: sucesso + tempo por provedor.
        try:
            if registrar_resposta is None:
                return
            ok = not eh_erro_cerebro(resposta_texto) and \
                resposta_texto != RESPOSTA_CEREBRO_TRAVADO
            registrar_resposta(provedor, ok, max(0.0, _time.time() - inicio))
        except Exception:
            pass

    def receber_resposta_ia(self, texto_resposta):
        # Ultima linha de defesa: recusa generica, marcador de
        # erro, timeout cru ou a sentinela interna viram frase
        # em personagem — variada, nunca a mesma duas vezes
        # seguidas (v6.7.3).
        self._respostas_pendentes = max(
            0, int(getattr(self, "_respostas_pendentes", 0)) - 1)
        if self._respostas_pendentes <= 0:
            self._esconder_pensando()
        ultima = getattr(self, "_ultima_frase_reserva_chat", "")
        resposta_original = texto_resposta
        # v7.6.6: pedido de chave mostrado vira fila
        # (uma por vez) + contexto do colar.
        try:
            pedidos = getattr(
                self, "_pedidos_chave_detectados", None)
            if pedidos:
                self._pedidos_chave_detectados = None
                self._fila_chaves().pedir(pedidos)
                atual = self._fila_chaves().atual
                if atual:
                    self._contexto_segredo = atual
                    self._contexto_segredo_em = _time.time()
            self._anotar_pedido_segredo(texto_resposta)
        except Exception:
            pass
        try:
            if eh_recusa_generica is not None \
                    and eh_recusa_generica(texto_resposta):
                texto_resposta = resposta_em_personagem(
                    evitar=ultima)
                self._ultima_frase_reserva_chat = texto_resposta
            elif eh_frase_vazia is not None \
                    and eh_frase_vazia(texto_resposta):
                # v6.9.4 (print): frase introdutoria vazia
                # ("Aqui esta o que eu posso fazer com o
                # Ultron.") sem conteudo nao chega a tela:
                # resposta local em personagem no lugar.
                texto_resposta = resposta_em_personagem(
                    pergunta=getattr(
                        self, "_ultima_pergunta_chat", ""),
                    evitar=ultima)
                self._ultima_frase_reserva_chat = texto_resposta
            elif (eh_monitor_generico is not None
                    and eh_monitor_generico(texto_resposta)) \
                    or (eh_cliche_atendente is not None
                        and eh_cliche_atendente(texto_resposta)) \
                    or (eh_robo_generico is not None
                        and eh_robo_generico(texto_resposta)):
                # v6.8.1/v6.8.2/v6.9.3: papo de "monitor",
                # cliche de atendente (incl. "nao hesite
                # em me comunicar") e robo generico nao
                # chegam a tela;
                # sobra limpa aproveitavel fica, senao frase
                # em personagem.
                limpa = limpar_cliches(texto_resposta) \
                    if limpar_cliches is not None else ""
                texto_resposta = limpa or \
                    resposta_em_personagem(evitar=ultima)
                if not limpa:
                    self._ultima_frase_reserva_chat = \
                        texto_resposta
            # Tarefa em andamento nao e interrompida por
            # frase generica solta (v7.1.9): se a resposta
            # original era so generico e nao sobrou
            # conteudo real, o que aparece e o estado
            # verdadeiro do trabalho, em personagem.
            _atualizando = getattr(
                self, "_atualizacao_pc_rodando", False)
            if not _atualizando:
                try:
                    import modo_vivo as _mv_gen
                    _atualizando = bool(getattr(
                        _mv_gen.obter_modo_vivo(),
                        "_atualizacao_pc_em_andamento",
                        False))
                except Exception:
                    pass
            if _atualizando:
                original_generico = bool(
                    (eh_robo_generico is not None
                     and eh_robo_generico(
                         resposta_original))
                    or (eh_recusa_generica is not None
                        and eh_recusa_generica(
                            resposta_original))
                    or (eh_frase_vazia is not None
                        and eh_frase_vazia(
                            resposta_original)))
                sobra_real = (
                    limpar_cliches(resposta_original)
                    if limpar_cliches is not None else "")
                if original_generico and len(
                        sobra_real.strip()) < 25:
                    texto_resposta = self._texto_presenca()
        except Exception:
            pass
        try:
            if eh_erro_cerebro(texto_resposta) or \
                    texto_resposta == RESPOSTA_CEREBRO_TRAVADO or \
                    "timed out" in str(texto_resposta).lower():
                texto_resposta = frase_reserva(
                    evitar=getattr(
                        self, "_ultima_frase_reserva_chat", ""))
                self._ultima_frase_reserva_chat = texto_resposta
        except Exception:
            pass
        try:
            import identidade as _identidade
            texto_resposta = \
                _identidade.corrigir_tratamento_resposta(
                    texto_resposta)
        except Exception:
            pass
        self._presenca_falando()
        fila_cerebro = getattr(
            self, "_fila_cerebro_turnos", [])
        turno_cerebro = (fila_cerebro.pop(0)
                         if fila_cerebro else None)
        if turno_cerebro is not None:
            self._capturar_telegram(
                texto_resposta, turno=turno_cerebro)
        balao_b = QLabel(self._com_hora(texto_resposta))
        balao_b.setStyleSheet(f"background-color: #27272a; color: #e4e4e7; padding: 8px 14px; border-radius: 10px; font-size: {self.tamanho_atual}px;")
        balao_b.setWordWrap(True)
        # O balao entra no historico da Conversa mesmo que o usuario
        # esteja em outra tela no momento; ele ve ao abrir a Conversa.
        self._adicionar_balao_chat(balao_b, Qt.AlignLeft)
        # Voz (v6.9.7): resposta do cerebro falada se ele
        # ligou; pedido do celular nao fala no PC.
        if turno_cerebro is None:
            self._falar_texto(texto_resposta)

    # QWIDGETSIZE_MAX: teto de tamanho do Qt (soltar a trava).
    _TAMANHO_MAX_QT = 16777215

    def _geo_monitor_imersivo(self):
        """Geometria do monitor INTEIRO onde a janela esta
        (geometry(), nao availableGeometry(): a area util
        desconta a barra do Cinnamon e era parte do problema
        -- imersivo tem que cobrir a barra tambem)."""
        try:
            tela = QApplication.screenAt(
                self.geometry().center())
        except Exception:
            tela = None
        if tela is None:
            try:
                tela = QApplication.primaryScreen()
            except Exception:
                tela = None
        if tela is None:
            return None
        try:
            return tela.geometry()
        except Exception:
            return None

    def _entrar_imersivo_tela_cheia(self):
        """Modo imersivo toma o monitor inteiro (v6.8.9).

        Print do Carlos: conteudo so na metade de cima, area
        de trabalho e barra aparecendo embaixo. Causa raiz:
        expandir() chama setFixedHeight(540) na JANELA e
        ninguem soltava essa trava -- showFullScreen() nao
        passa do maximumHeight, entao a janela ficava com
        540 px de altura mesmo "fullscreen". Somava: janela
        Qt.Tool (o Muffin/Cinnamon nao poe Tool por cima da
        barra) e fundo transparente (WA_TranslucentBackground
        deixava ver a area de trabalho onde a moldura nao
        cobria).

        Agora: solta min/max da janela e da moldura, troca
        as flags pra Window+Frameless+WindowStaysOnTopHint,
        desliga a transparencia, pinta o fundo da janela,
        aplica a geometria do monitor inteiro, chama
        showFullScreen() e CONFERE a geometria aplicada
        (na hora e em 150/400 ms, porque o gerenciador de
        janelas pode responder atrasado): se nao cobrir a
        tela, reaplica setGeometry da tela cheia."""
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        self._imersivo_tela_cheia = True
        self._atualizar_pausa_papel()
        try:
            self.timer_recolher.stop()
        except Exception:
            pass
        try:
            self._geometria_antes_imersivo = (
                self.geometry(), self.moldura.minimumSize(),
                self.moldura.maximumSize(), self.expandido,
                self.windowState())
        except Exception:
            self._geometria_antes_imersivo = None
        try:
            for anim in (self.anim_largura, self.anim_largura_max,
                         self.anim_altura, self.anim_altura_max):
                anim.stop()
        except Exception:
            pass
        geo = self._geo_monitor_imersivo()
        self._imersivo_geo_tela = geo
        try:
            # Solta TODA trava de tamanho: a altura fixa de
            # 540 do painel era o teto do fullscreen.
            self.setMinimumSize(0, 0)
            self.setMaximumSize(self._TAMANHO_MAX_QT,
                                self._TAMANHO_MAX_QT)
            self.moldura.setMinimumSize(0, 0)
            self.moldura.setMaximumSize(self._TAMANHO_MAX_QT,
                                        self._TAMANHO_MAX_QT)
            # Sem transparencia: nada de area de trabalho
            # vazando nos cantos/fora da moldura.
            self.setAttribute(Qt.WA_TranslucentBackground,
                              False)
            self.setStyleSheet("background-color: #0a0a0c;")
            # Tool nao cobre a barra do Cinnamon; Window
            # frameless sempre-no-topo cobre. Trocar flag
            # esconde a janela: o showFullScreen mostra.
            self.setWindowFlags(
                Qt.Window | Qt.FramelessWindowHint
                | Qt.WindowStaysOnTopHint)
            if geo is not None:
                self.moldura.setFixedSize(
                    int(geo.width()), int(geo.height()))
                self.setGeometry(geo)
            self.showFullScreen()
            self._conferir_imersivo_tela_cheia()
            self.raise_()
            self.activateWindow()
            if getattr(self, "tela_imersivo", None) is not None:
                self.tela_imersivo.setFocus()
            # O Muffin pode encolher a janela depois do
            # showFullScreen: confere de novo, atrasado.
            for espera in (150, 400):
                QTimer.singleShot(
                    espera, self._conferir_imersivo_tela_cheia)
        except Exception:
            pass

    def _conferir_imersivo_tela_cheia(self):
        """Confere se a janela cobre o monitor inteiro; se o
        gerenciador de janelas resistiu (geometria menor ou
        deslocada), reaplica a geometria da tela cheia."""
        if not getattr(self, "_imersivo_tela_cheia", False):
            return False
        geo = getattr(self, "_imersivo_geo_tela", None) \
            or self._geo_monitor_imersivo()
        if geo is None:
            return False
        try:
            atual = self.geometry()
            cobre = (
                int(atual.x()) == int(geo.x())
                and int(atual.y()) == int(geo.y())
                and int(atual.width()) >= int(geo.width())
                and int(atual.height()) >= int(geo.height()))
            if cobre:
                return True
            # Nao cobriu: moldura e janela na geometria
            # cheia, por cima de tudo, de novo.
            self.moldura.setFixedSize(
                int(geo.width()), int(geo.height()))
            self.setGeometry(geo)
            self.raise_()
            self.activateWindow()
            atual = self.geometry()
            return (
                int(atual.width()) >= int(geo.width())
                and int(atual.height()) >= int(geo.height()))
        except Exception:
            return False

    def _sair_imersivo_tela_cheia(self):
        """Sai do fullscreen do imersivo e volta ao painel
        expandido 840x540 na posicao de antes (v6.8.9:
        restaura flags Tool+frameless, transparencia e a
        trava de altura do painel)."""
        if not getattr(self, "_imersivo_tela_cheia", False):
            return
        self._imersivo_tela_cheia = False
        self._atualizar_pausa_papel()
        self._imersivo_geo_tela = None
        salvo = getattr(self, "_geometria_antes_imersivo", None)
        self._geometria_antes_imersivo = None
        try:
            self.showNormal()
            self.setWindowState(Qt.WindowNoState)
        except Exception:
            pass
        try:
            largura = int(self.largura_expandida)
            altura = int(self.altura_expandida)
            # Flags e fundo de volta ao painel do topo.
            self.setWindowFlags(
                Qt.FramelessWindowHint | Qt.Tool)
            self.setAttribute(Qt.WA_TranslucentBackground,
                              True)
            self.setStyleSheet("")
            self.moldura.setMinimumSize(largura, altura)
            self.moldura.setMaximumSize(largura, altura)
            self.moldura.resize(largura, altura)
            self.expandido = True
            self._janela_expandida = True
            self.setFixedSize(largura, altura)
            x, y, largura, altura = \
                geometria_janela_segura(
                    self._area_util(), largura, altura,
                    getattr(self, "posicao_px", 0))
            self.largura_expandida = largura
            self.setGeometry(x, y, largura, altura)
            self.show()
            self.raise_()
        except Exception:
            pass

    # ----- pilula v7.12.8 -----
    def _hover_pilula_entrou(self, x, y, largura,
                             altura):
        if getattr(self, "expandido", False):
            return
        if getattr(self, "entalho_modo",
                   "mouse") != "mouse":
            return
        try:
            import pilula_estado as _pe
            import time as _t
            dentro = _pe.dentro_zona_util(
                x, y, largura, altura)
            hover = getattr(self, "_hover_pilula", None)
            if hover is None:
                hover = _pe.HoverPilula("mouse")
                self._hover_pilula = hover
            hover.definir_modo("mouse")
            if hover.entrou(int(_t.time() * 1000),
                            dentro):
                self.timer_hover_pilula.start(
                    hover.atraso_ms)
        except Exception:
            pass

    def _hover_pilula_saiu(self):
        try:
            self.timer_hover_pilula.stop()
        except Exception:
            pass
        hover = getattr(self, "_hover_pilula", None)
        if hover is not None:
            hover.saiu()

    def _hover_pilula_disparar(self):
        if getattr(self, "expandido", False):
            return
        if getattr(self, "entalho_modo",
                   "mouse") != "mouse":
            return
        try:
            import time as _t
            hover = getattr(self, "_hover_pilula", None)
            if hover is not None and not hover.deve_abrir(
                    int(_t.time() * 1000)):
                return
        except Exception:
            pass
        # Manchete clicavel mantem a graca de 1 s.
        if hasattr(self, "manchete_clicavel") \
                and self.manchete_clicavel():
            self._agendar_expandir_manchete()
        else:
            self.expandir(pela_pilula=True)

    def _icone_unico_desktop(self):
        """Um icone Ultron so na area de trabalho.

        Extra comprovado (Exec pro entalho) vai pra
        quarentena recuperavel, nunca apagado.
        """
        try:
            import pilula_estado as _pe
            import shutil as _sh
            home = os.path.expanduser("~")
            for nome_pasta in ("Área de Trabalho",
                               "Desktop"):
                pasta = os.path.join(home, nome_pasta)
                if not os.path.isdir(pasta):
                    continue
                plano = _pe.planejar_icones(
                    _pe.ler_icones_desktop(pasta))
                for extra in plano["extras"]:
                    quarentena = os.path.join(
                        home, ".local", "state",
                        "ultron", "quarentena-icones")
                    os.makedirs(quarentena,
                                exist_ok=True)
                    destino = os.path.join(
                        quarentena, extra)
                    if os.path.exists(destino):
                        destino += ".1"
                    _sh.move(os.path.join(pasta, extra),
                             destino)
                break
        except Exception:
            pass

    def expandir(self, pela_pilula=False):
        if getattr(self, "_dormindo", False):
            # Clicar na pilula dormindo = acordar tudo
            # junto (olhos religam na hora).
            self.acordar_agora(origem="pilula")
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        # Saiu do stand-by (clique/hover na pilula):
        # estava vivo o tempo todo, nada religa.
        if getattr(self, "_em_standby", False):
            self._em_standby = False
            # v7.3.6: expandir (hover/clique na pilula)
            # NAO limpa o dedup do stand-by — era isso
            # que rearmava o aviso a cada abrir/fechar
            # rapido e spamava o Telegram. Cooldown de
            # 5 min manda; depois dele, fechar de novo
            # avisa 1 vez.
            ficou = _time.time() - float(
                getattr(self, "_standby_desde", 0) or 0)
            self._standby_desde = 0.0
            # v7.4.8: marca a saida — fechar de novo
            # com <2 min expandido e piscada e nao
            # rearma o aviso; "Voltei" so apos stand-by
            # sustentado (>=2 min), 1x por episodio.
            self._saiu_standby_em = _time.time()
            _dedup = getattr(self, "_dedup_avisos", None)
            if ficou >= 120 and (_dedup is None or
                    _dedup.deve_avisar_texto(
                        "voltei_standby",
                        "Voltei, Senhor.")):
                try:
                    self.adicionar_mensagem_ultron(
                        "Voltei, Senhor.")
                except Exception:
                    pass
        self._registrar_atividade()
        self.expandido = True
        self._atualizar_pausa_papel()
        self._janela_expandida = True
        self._reclamp_janela()
        if self.stack.currentIndex() == 0:
            pendente = getattr(
                self, "_tela_pendente_ao_expandir", None)
            self._tela_pendente_ao_expandir = None
            if pela_pilula:
                # Ordem do Senhor 18/12: abrir pela
                # pilula cai primeiro no Inicio, nao
                # na Conversa/ultima aba (aviso
                # assincrono pendente nao rouba).
                try:
                    import pilula_estado as _pe
                    destino = _pe.aba_ao_expandir_pilula(
                        self.stack.count())
                except Exception:
                    destino = 1
                self.trocar_tela(destino, "Início")
            elif pendente:
                self.trocar_tela(pendente[0],
                                 pendente[1])
            else:
                # v7.12.8: abre na ultima aba usada,
                # previsivel (video abria em Protecao
                # e depois pulava pra Inicio).
                try:
                    import pilula_estado as _pe
                    destino = _pe.aba_ao_expandir(
                        getattr(self,
                                "_ultima_aba_painel", 1),
                        self.stack.count())
                except Exception:
                    destino = 1
                self.trocar_tela(destino)

        self._animar_tamanho(
            self.moldura.width(), self.largura_expandida,
            self.moldura.height(), self.altura_expandida
        )

    def recolher_automatico(self):
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        if not self.moldura.underMouse():
            self.recolher()

    def recolher(self):
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        self.expandido = False
        self._atualizar_pausa_papel()
        self._tela_pendente_ao_expandir = None
        try:
            self._hover_pilula_saiu()
            atual = self.stack.currentIndex()
            if atual != 0:
                self._ultima_aba_painel = atual
        except Exception:
            pass
        # v7.6.6: a janela continua painel durante a
        # animacao e so encolhe pra pilula quando ela
        # assenta (_assentar_geometria). Achatar aqui
        # era a barra larga e fina com o painel
        # cortado e o resquicio no canto esquerdo.
        self.input_cmd.clearFocus()
        try:
            self.input_inicio.clearFocus()
        except Exception:
            pass

        self._animar_tamanho(
            self.moldura.width(), self.largura_compacta,
            self.moldura.height(), self.altura_compacta
        )

    def _animar_tamanho(self, w_ini, w_fim, h_ini, h_fim):
        # v7.12.8: geometria travada e instantanea.
        # Animar minimum/maximum da moldura dentro da
        # janela ja redimensionada era o esticar/
        # dividir/encolher torto do video no PC fraco.
        # Moldura e janela vao juntas pro tamanho
        # final, um quadro limpo so.
        try:
            import pilula_estado as _pe
            w_fim, h_fim = _pe.geometria_alvo(
                getattr(self, "expandido", False),
                w_fim, h_fim,
                getattr(self, "largura_compacta", 360),
                getattr(self, "altura_compacta", 40)) \
                if not getattr(self, "expandido", False) \
                else (int(w_fim), int(h_fim))
        except Exception:
            w_fim, h_fim = int(w_fim), int(h_fim)
        self._geracao_animacao = int(getattr(
            self, "_geracao_animacao", 0)) + 1
        geracao = self._geracao_animacao
        try:
            for anim in (self.anim_largura,
                         self.anim_largura_max,
                         self.anim_altura,
                         self.anim_altura_max):
                anim.stop()
            self.moldura.setFixedSize(int(w_fim),
                                      int(h_fim))
            if not getattr(self, "expandido", False) \
                    and self.stack.currentIndex() != 0:
                self.trocar_tela(0)
                self._janela_expandida = False
            self._reclamp_janela()
            self._ativar_layouts_pilula()
            if not getattr(self, "expandido", False):
                self._atualizar_pilula()
                self._forcar_pintura_pilula()
        except Exception:
            pass
        self._agendar_repintura_completa()
        QTimer.singleShot(
            120,
            lambda g=geracao:
                self._assentar_geometria(g))

    def _assentar_geometria(self, geracao=None):
        """Geometria final do estado atual, sem depender
        da animacao ter terminado (v7.6.6). Recolhido:
        tela da pilula, moldura e janela 220/360x36,
        pintura forcada. Expandido: painel inteiro."""
        if getattr(self, "_imersivo_tela_cheia", False):
            return
        if geracao is not None and geracao != getattr(
                self, "_geracao_animacao", None):
            return
        try:
            for anim in (self.anim_largura,
                         self.anim_largura_max,
                         self.anim_altura,
                         self.anim_altura_max):
                anim.stop()
            if getattr(self, "expandido", False):
                self._janela_expandida = True
                self.moldura.setFixedSize(
                    int(self.largura_expandida),
                    int(self.altura_expandida))
                self._reclamp_janela()
            else:
                if self.stack.currentIndex() != 0:
                    self.trocar_tela(0)
                self._janela_expandida = False
                self.moldura.setFixedSize(
                    int(self.largura_compacta),
                    int(self.altura_compacta))
                self._reclamp_janela()
                self._atualizar_pilula()
                self._forcar_pintura_pilula()
            self._ativar_layouts_pilula()
        except Exception:
            pass
        self._agendar_repintura_completa()

    def _ao_terminar_recolher(self):
        # Ligado uma vez so no __init__, entao nao precisa desconectar aqui.
        if not self.expandido:
            self._assentar_geometria()
            return
        # v6.9.8: animacao de tamanho em janela translucida
        # pode deixar rastro nas laterais; quadro limpo ao
        # assentar (recolhido ou expandido).
        self._agendar_repintura_completa()


if __name__ == "__main__":
    # AplicacaoUltron (v7.1.4): erro em slot/evento
    # vira aviso na Conversa, nunca aborta o programa.
    # --sem-vigia/--autostart ja cumpriram o papel no
    # bootstrap. Erro cedo (v7.3.2) vai pro log de
    # abertura em portugues simples antes de sair — o
    # vigia reabre com backoff e o Carlos tem onde olhar.
    try:
        app = AplicacaoUltron(
            [a for a in sys.argv
             if a not in ("--sem-vigia", "--autostart",
                          "--inicio", "--acordar")])
        janela = EntalhoAssistente()
    except Exception as _erro_cedo:
        try:
            import acordar_pc as _acordar_erro
            _acordar_erro.registrar_log_abertura(
                "ERRO ao abrir: %s: %s. Meu vigia vai "
                "tentar de novo; o detalhe tecnico esta "
                "em ultron-janela.log."
                % (type(_erro_cedo).__name__,
                   str(_erro_cedo)[:200]))
        except Exception:
            pass
        raise
    app.janela = janela
    # v7.11.6: filha de reinicio com pai antigo
    # ainda vivo (versao velha sem supervisor):
    # supervisor destacado encerra SO o pai
    # verificado e libera locks, sem lancar outra.
    try:
        if modulo_reiniciar is not None:
            _pid_pai = modulo_reiniciar. \
                pid_pai_do_reinicio()
            if _pid_pai and modulo_reiniciar. \
                    processo_vivo(_pid_pai):
                modulo_reiniciar.lancar_supervisor(
                    pid_antigo=_pid_pai,
                    modo="liberar")
    except Exception:
        pass
    # v7.12.8: so o dono da trava desenha pilula/
    # painel. Filha de reinicio com pai vivo espera
    # ESCONDIDA (handshake sinaliza construida, pai
    # sai, trava libera, ela assume e aparece) —
    # nunca duas pilulas sobrepostas como no video.
    _trava_dono = None
    _sou_dono = True
    try:
        import instancia_unica as _inst_dono
        _trava_dono = _inst_dono.TravaInstancia()
        _sou_dono = _trava_dono.tentar()
    except Exception:
        _sou_dono = True
    app._trava_dono = _trava_dono
    if _sou_dono:
        janela.show()
        QTimer.singleShot(
            1500, janela._icone_unico_desktop)
    else:
        def _assumir_quando_liberar():
            try:
                if _trava_dono is not None and \
                        _trava_dono.tentar():
                    janela.show()
                    janela._forcar_pintura_pilula()
                    QTimer.singleShot(
                        1500,
                        janela._icone_unico_desktop)
                    return
            except Exception:
                pass
            QTimer.singleShot(
                500, _assumir_quando_liberar)
        QTimer.singleShot(500, _assumir_quando_liberar)
    # Instancia unica (v7.8.7): esta janela escuta o
    # comando `ultron`/atalho/instalador e abre a
    # Inicio quando pedirem. Falhar aqui nao derruba.
    try:
        import instancia_unica as _inst_srv
        _servidor = _inst_srv.ServidorInstancia(
            ao_acordar=lambda:
                janela.worker.acordar_inicio.emit(),
            trava=_trava_dono)
        if _servidor.iniciar():
            app._servidor_instancia = _servidor
            import atexit as _atexit_inst
            _atexit_inst.register(_servidor.parar)
        if _inst_srv.quer_inicio(sys.argv[1:]):
            QTimer.singleShot(
                300, janela.abrir_inicio_por_comando)
        # v7.12.7: limpa duplicado comprovado uma vez,
        # depois que a janela ja esta de pe.
        QTimer.singleShot(
            6000, janela._limpar_duplicados_uma_vez)
    except Exception:
        pass
    # v7.6.6 (pilula bugada): primeiro paint forcado
    # ja na abertura — autostart, update e reinicio
    # passam por aqui; nada de esperar abrir/fechar.
    try:
        app.processEvents()
        janela._forcar_pintura_pilula()
        app.processEvents()
    except Exception:
        pass
    try:
        import acordar_pc as _acordar_ok
        _acordar_ok.registrar_log_abertura(
            "abri e estou de pe na pilula (origem: %s)"
            % _acordar_ok.origem_da_abertura(
                sys.argv[1:], os.environ))
    except Exception:
        pass
    # Handshake do reinicio (v6.7.8): so sinaliza pronta com
    # QApplication criado, janela montada/mostrada e eventos
    # processados — o pai so fecha depois disto.
    app.processEvents()
    try:
        if modulo_reiniciar is not None:
            modulo_reiniciar.sinalizar_pronto()
    except Exception:
        pass
    sys.exit(app.exec_())
