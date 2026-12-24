# comandos.py — Ultron v7.12.7 (base v7.12.4)
# v7.12.6: parear tablet local no topo; acao abre o
# dialogo mascarado SO na Conversa do PC (entalho
# barra Telegram). Codigo nunca passa por aqui.
# v7.12.4: teste do tablet Samsung local no
# topo, antes de rede/casa/TV/cerebro.
# v7.10.5: 'parear tv'/'codigo da tv' local com
# prioridade (guia depuracao sem fio + campo
# mascarado; codigo dele so na memoria, nunca
# ecoado/guardado), antes do cerebro.
# v7.10.4: lista de apps/instalados da TV com
# prioridade ABSOLUTA (antes de instalar-completo
# do PC/cerebro) + 'abriu/funcionou' do Senhor
# confirma tentativa pendente da TV e aprende a
# rota. Negacao da lista respeitada.
# v7.9.2: 'quem respondeu'/'limites dos cerebros'
# locais CEDO (failover leve, sem cerebro).
# v7.9.1: cerebro trocavel local CEDO, sem
# cerebro (cerebro_trocavel.py, ideia OpenBot/
# @marcelot.delima com credito): 'troca o cerebro
# pra llama/gemini/automatico', 'qual cerebro ta
# usando', 'motores vivos' (+parafrases/typos).
# Negacao/como respondem sem trocar; conversa
# comum nao e roubada. Acao cerebro_trocavel no
# entalho (aplica na janela + persiste fora do
# zip; memoria/habilidades intactas).
# v7.8.9: estilo do grafo de memoria local CEDO,
# sem cerebro, agora com Vortice: 'memoria
# vortice', 'abre a memoria em vortice', 'muda o
# grafo pra vortice/galaxia/rede/cerebro' (+
# parafrases/typos). Negacao/como respondem sem
# trocar; conversa comum ('vi um vortice no rio')
# nao e roubada. Acao grafo_estilo (+abrir_memoria
# quando ele pede pra abrir) no entalho.
# v7.8.8: Otimizar Windows local CEDO, sem
# cerebro: 'otimizar windows'/'abre a
# otimizacao' (parafrases/typos) so ABRE a
# tela 19 — executar e 2 cliques la dentro,
# nunca pelo chat. Negacao/como respondem
# sem abrir; conversa comum nao e roubada e
# 'otimiza o pc' continua do Linux. No Linux
# confessa que e do Windows.
# v7.8.4: Upload GitHub diario/clique — comandos
# locais CEDO de sempre ganham "liga/desliga o
# upload diario", "upload automatico github"
# (status) e "abre o github/repositorio" sem
# cerebro; "upload github" continua pedindo o
# sim. Negacao/conversa comum nao viram comando.
# v7.8.3: WhatsApp oficial — conectar/status/
# cadastrar/silencio/mandar moram no agente
# pessoal (cedo, antes daqui). O _comando_v725
# nao conflita mais: negacao e conversa comum
# ('nao manda whatsapp...', 'acho que o whatsapp
# caiu') NAO viram comando nem status; so marca
# importante, mandar ancorado (delegando pro
# agente, com telefone/final mascarado) e
# 'whatsapp' curto abrindo a secao.
# v7.7.8: Olho de Deus leve (ideia surrupiada
# com credito do @lucasvictor.ai) e Upload
# GitHub sao comandos locais CEDO, sem cerebro:
# 'olho de deus'/'abre o olho de deus' abre a
# tela, 'liga/desliga camada raios/queimadas/
# mares/transito/satelites...' mexe no
# interruptor (persiste); 'upload github'/
# 'sobe pro github' mostra repo/arquivos e pede
# o sim (sem sim, zero rede). Aprovado barrado
# (telegram_privado), estranho em silencio,
# conversa comum nao e roubada.
# v7.7.7: aba e so "Protecao"; comando antigo
# "protecao com rosto" continua abrindo (e
# "abre a protecao" tambem). Respostas dizem
# "tela de Protecao".
# v7.7.6: "atualiza"/"atualizar" soltos e typos sao
# autoatualizacao local; "fonte do menu maior/
# menor/dobro/grande/normal" e comando local sem
# cerebro (acao fonte_menu no entalho, persiste).
# v7.7.4 (TV so HA + Roku sala + descoberta
# pausada): app na TV leva destino quarto/sala,
# "quarto ou sala?" colhe a resposta curta e
# lembra o padrao, parear/configurar TV e
# descoberta propria confessam o caminho do HA
# (retomar descoberta so com sim).
# v7.7.3 (print do Senhor na Inicio): 'instalar em
# outro pc'/'gera instalador' (Linux) e 'instalar no
# windows'/'gera instalador windows' sao locais CEDO,
# sem cerebro e antes do instalador de programas
# (antes caia em 'em outro pc nao e nome de programa').
# Acao instalador_portatil gera o pacote limpo em
# thread no entalho. Conversa comum nao e roubada.
# v7.7.1 (bug real: pediu pro Home Assistant
# abrir o YouTube, abriu a Musica no PC): app com
# destino TV/Home Assistant/assistente da casa/
# cerebro da casa/Philips e da TV Philips
# (tv.reconhecer_abrir_app_tv ampliado), ANTES da
# Musica; trava abaixo confessa em vez de abrir
# no PC se a frase escapar do reconhecedor. Sem
# destino dito, YouTube no PC igual.
# v7.6.7: papel vivo local CEDO, sem cerebro:
# 'liga/desliga papel vivo', 'ativa/desativa botao
# Casa', 'varre o pc'/'descobre botoes' (papel_vivo.py,
# ancorado; conversa comum nao e roubada; botao
# ambiguo/desconhecido pergunta/confessa sem mexer).
# Antes do papel de parede estatico e do generico
# liga/desliga. Acao papel_vivo aplica no entalho.
# v7.6.6: app na TV (YouTube/Netflix) pelo ADB
# pareado primeiro; HA select_source so validado
# (erro 400). YouTube sem 'na tv' segue no PC.
# v7.6.5: agente pessoal com confirmacao (ideia
# @wilmacedo.ai com credito) e comando local CEDO,
# sem cerebro: 'resumo do dia' (e-mail+calendario
# so dele e so com acesso real; sem acesso confessa
# e guia), 'manda zap/whatsapp pra X: texto' mostra
# contato+texto exato e pergunta 'posso mandar?'
# (sem sim, zero envio; ambiguo pergunta qual),
# 'cameras publicas' so fonte publica/legal,
# 'permissoes do agente' + interruptor por area
# (desligado bloqueia, inclusive e-mail/agenda/
# WhatsApp antigos). Conversa comum nao e roubada;
# 'desliga o acesso ao email' nao desliga mais o PC.
# v7.6.4: biblioteca offline modular (ideia
# NOMAD com credito) e comando local CEDO, sem
# cerebro: 'biblioteca offline'/'o que tem
# offline?' lista modulos/tamanhos/interruptores,
# 'liga/desliga <modulo>' mexe no interruptor,
# 'baixa <pacote>' mostra tamanho e pede o sim
# (precisa_confirmar; sem sim, zero download).
# Cedo porque 'desliga o modulo leis' caia no
# desligar-PC generico e 'liga o modulo...' no
# instalador. Conversa comum nao e roubada.
# v7.5.8 (frase exata dele, Telegram 02:27):
# 'Manda a foto pro correio' caia no correio
# generico e respondia carta antiga. Agora e
# comando local PRIMEIRO (foto_correio, antes da
# foto pedida/recado/carta/cerebro): posta a foto
# mais recente dos olhos + legenda no correio, so
# as 5 mais novas ficam, so-do-dono. 'Chegou carta?' e
# 'manda a foto pro telegram' seguem nos caminhos
# de sempre. Ensino de area ('aqui e a cama',
# 'essa area e a porta') tambem local sem cerebro.
# v7.5.7: 'estou em cima da cama'/'estou na cama'/
# 'to deitado' e comando local isolado (presenca_
# casa), logo apos a identificacao, sem cerebro:
# confirma que e ele deitado, marca presenca e
# ensina a regiao da cama. Conversa comum ('a cama
# ta baguncada') nao rouba.
# v7.5.6: /atualizar do bot (primeiro do menu)
# vira 'se atualize' e cai aqui, no fluxo de
# sempre (acao atualizar_ultron em thread).
# Respostas do pedido chamando Senhor.
# v7.5.5 (bug real, Telegram): 'Abre o YouTube na
# tv' abria no PC (bloco da Musica antes, ignorando
# o 'na tv'). Agora app do catalogo com 'na tv'
# abre na TV pelo ADB (tv.reconhecer_abrir_app_tv,
# ANTES do bloco do PC) e print do PC/TV
# (print_tela) e local sem cerebro, Conversa +
# Telegram, so-do-dono. Sem 'na tv', PC igual.
# v7.5.3 (frase exata dele, Telegram): 'Me mostre
# seus olhos ao vivo' caia no cerebro morto; agora e
# video local instantaneo (video_telegram), com
# parafrases/typos, Conversa+Telegram, sem cerebro.
# v7.4.9: "arruma a tela"/"tela ta escura" (frases
# dele) diagnostica local sem mudar nada e propoe
# correcao; aplicar so com o "sim" dele (pendencia
# do entalho), uma por vez, sem sudo/driver/reinicio.
# v7.4.9: video ao vivo em trechos curtos pro Telegram
# pareado e comando local PRIMEIRO (ligar/parar/status,
# typos/parafrases, Conversa+Telegram, sem cerebro).
# Dormindo/olhos fechados ou Telegram sem pareamento:
# confessa curto aqui, sem fingir transmissao.
# v7.4.8: foto com previa ativa (camera cedida/
# quadro fresco) segue pra acao foto_pedida em
# thread — nao confessa "ocupada" no topo.
# v7.4.6 (prints Telegram 20:44-20:46): contexto
# do reply (foto de rosto desconhecido) chega ao
# roteador; "Sou eu" exato tem rede de seguranca
# propria (tropeco no reconhecedor NUNCA derruba
# pro cerebro); foto pedida religa os olhos se
# preciso e usa o ultimo quadro (olhos.py).
# v7.4.4 (print Telegram 20:15: "Sou eu" caiu no
# cerebro morto): identificacao dita por ele e
# comando local isolado logo apos a foto pedida,
# antes de correcao/regras/cerebro, Conversa e
# Telegram (mesmo caminho): "Sou eu" e parafrases/
# typos, "e a Yasmin/minha filha", "e a Leila/minha
# mae", "e o fulano" (nome dito). Registra presenca,
# fecha episodio sem nome sem spam, amostra nova com
# rosto visivel bom, resposta curta com "Senhor".
# Conversa comum nao e roubada (presenca_casa).
# "Sim" solto (e "s"/"pode"/"isso"/"nao") tambem e
# local: pendencia real responde no fluxo dono;
# sem pendencia, "Entendido, Senhor." sem inventar
# acao. Frase longa segue conversa.
# v7.4.3: "Tire uma foto" ainda caia em cerebro morto
# na v7.4.2. O reconhecedor casava a frase, mas ela
# ficava dentro do bloco grande de presenca com
# try/except que engole tudo: qualquer tropeco antes
# dela (olhos/contagem/correcao) derrubava o comando
# pro cerebro. Agora foto pedida e o PRIMEIRO comando
# local, isolado: casou, atende na hora (foto ou
# confissao curta), nunca cerebro.
# v7.4.2: "me chame de senhor e nao carlos" e comando
# local cedo (tratamento Senhor, resposta curta);
# pergunta de presenca com olhos pausados pela versao
# velha confessa curto e religa na hora (governador
# nunca mais pausa olho).
# v7.4.1 (prints Telegram): "Tem duas pessoas no
# quarto?" e "essa pessoa nao sou eu" sao locais
# instantaneos, antes do cerebro, Conversa e
# Telegram: contagem do estado real dos olhos e
# correcao do rotulo que aperta o reconhecimento.
# v7.3.9 (print Telegram): "Estou no quarto sim" e
# "Tira uma foto..." sao locais instantaneos, antes
# do cerebro, Conversa e Telegram.
# v7.3.8: correcao de presenca ("eu nao sai") e
# pergunta de presenca ("Estou no quarto?") locais
# instantaneos, Conversa e Telegram, antes do cerebro.
# v7.3.7 (prints do Carlos): correcao "nao sou yasmin
# sou o Duda" e comando local (volta pra cor dele,
# desculpa curto, aprende cooldown/limiar) ANTES de
# tudo; "reinicia o home assistant/servidor da casa"
# pede o "sim" e so entao o entalho reinicia e
# confere. Frases de cor/Yasmin encurtadas.
# v7.3.6: 'voce ta me vendo?' e interruptor de entrar/
# sair do quarto sao locais, com estado real dos olhos.
# v7.3.5: mapa da familia + olhos no Telegram, locais
# antes do cerebro — "onde ta minha mae?", "meu pai
# saiu?", "abre o google maps", "como configuro o mapa
# da familia", confirmar lugar aprendido ("sim, e a casa
# da minha mae"), rotina, avisos liga/desliga, entrada/
# saida pelos olhos e "to te vendo" (presenca_casa.py).
# Avisos so no Telegram, sem acender luz/TV sozinho.
# v7.3.4: roteador de intencao explicito
# (rotear_intencao): pedido simples do catalogo local
# executa na hora sem cerebro; so conversa aberta vai
# pro cerebro. Cor do robozinho no chat, local antes do
# cerebro ("fica rosa", "muda pra roxo", "volta pro
# verde", typos) + interruptor Yasmin rosa/roxo.
# Persiste a escolha conferindo relendo; a acao
# cor_tema faz o entalho aplicar na hora (carinha,
# Aurora, menu, balao, icone).
# v7.3.3: Rotinas e Diario sairam do menu pra abas em
# Configuracoes; "abre o diario"/"abre as rotinas" no
# chat abrem a aba certa (acao pro entalho), sem roubar
# "mostra o diario" (resumo em texto, como sempre).
# v7.3.2: acordar com o PC no chat, local antes do
# cerebro — "voce acorda sozinho quando o PC liga?"
# responde do autostart real relido do disco;
# "liga/desliga o acordar com o pc" grava e confere
# (acordar_pc.py). Nao rouba "liga a tv"/"acorda" solto.
# v7.3.1: casa viva — "liga a tv", "desliga a tv do
# quarto", "abaixa o volume" (HA pronto) e "o que ta
# ligado em casa?" locais antes do cerebro, sem roubar
# musica/volume do PC nem YouTube da TV antigo.
# v7.2.9 (pedido: copiar e ele usar no terminal):
# "roda o que eu copiei" e variacoes/typos, sim/nao/
# ignora/pergunta sobre o comando copiado sao locais,
# antes do cerebro (comando_copiado.py + modo_vivo).
# Sim generico so vale com oferta aguardando; execucao
# confirmada volta como acao em thread no entalho.
# v7.2.7 (print): "abre o ventoy pra mim" local sem
# cerebro; nao instalado oferece instalar com o sim.
# v7.2.7: "preciso instalar o ventoy" (frase exata do
# Carlos) e variacoes roteadas localmente antes do
# cerebro pro instalador; "como instalo o X?" responde
# sem executar; "instala o ventoy no pendrive" oferece
# instalar o programa e avisa que gravar e outro passo.
# v7.2.6: cerebro no automatico pelo chat (status, ultima
# troca e porque, forcar/voltar), instalacao local do
# recomendado qwen3.5:4b, palmas reconhecidas no entalho.
# v7.2.5: caderno de aprendizado ("mostra meu caderno",
# "o que voce aprendeu hoje"), cerebro local ("instala
# o cerebro local" mostra plano com tamanho e pede o
# sim; "mede a velocidade do cerebro local"; "remove o
# cerebro local" com sim) e WhatsApp honesto ("marca X
# no whatsapp", "manda whatsapp pra X: texto" prepara
# mostrando contato+texto exato e so envia com o sim;
# sem transporte real, confessa). Deterministico, antes
# do cerebro.
# v7.2.4: skills aprendidas no chat ("quais skills voce
# tem", "importa essa skill <link github>") — deterministico
# antes do cerebro; importar de verdade e na tela
# Habilidades > Skills aprendidas, com previa e sim.
# v7.2.3: duvida do Carlos ("precisa reiniciar pra
# mudar o visual?" / "voce reiniciou?") responde
# local antes do cerebro: visual muda na hora,
# reiniciar e so processo novo com aviso ao voltar.
# v7.2.2: sensores da casa no chat ("o portao ta aberto?",
# "como estao os sensores?", "silencia sensor portao", com
# typo) — deterministico, antes de casa/regras/cerebro, ver
# sensores_casa.py. Token nunca passa por aqui.
# v7.2.1: auditoria Wi-Fi defensiva no chat (auditar so
# rede marcada+confirmada, marcar minha rede, adaptador,
# carta pra Muse, wifit3 externo com aviso) e recusa
# local de ataque (deauth/EvilTwin/PixieDust/handshake/
# quebra de senha) antes de regras/cerebro — ver
# auditoria_wifi.py.
# v7.1.4: "otimiza o pc" executa o catalogo fechado
# e seguro de otimizar_pc.py (medido, com numeros ou
# ganho zero honesto); "o que voce pode otimizar"
# ensina o catalogo. Sem sudo escondido. (Lixeira ja
# tinha comando proprio, _comando_lixeira.)
# v7.1.3: "abre essa noticia" / "quero ler essa
# materia" abre no navegador a ultima manchete que
# o letreiro da pilula mostrou (link guardado junto
# do letreiro); sem manchete mostrada, honestidade.
# Comando local, sem cerebro. (O 409 do Telegram e a
# tela Noticias sao telegram_bot/celular_tela/
# noticias_tela/entalho.)
# v7.1.2 (print do Telegram do Carlos): "Chegou sua
# nova versao se atualize" e atualizacao do PROPRIO
# Ultron — comando local ANTES do atualizar-o-PC,
# acao atualizar_ultron em thread no entalho
# (procura zip novo nos Downloads e na pasta do
# correio, valida, instala pelo atualizador e
# reinicia avisando, inclusive no Telegram). Sem zip
# novo, resposta honesta de onde procurou.
# "Atualiza o pc" continua sendo o sistema.
# v7.1.1 (prints do Carlos): "que pasta e essa que voce
# criou na area de trabalho?" e "ta escrito Outros" sao
# locais (respostas_locais: Diario+disco), antes de regras/
# memoria/cerebro — nunca mais nome inventado ("Tarefas")
# nem frase solta. "desfaz isso" desfaz a ultima
# organizacao (Modo Vivo ou manual). Organizacao manual
# agora grava no Diario com pastas criadas/usadas e anuncia
# o que criou, por que e o desfazer.
# v6.9.9 (prints do Carlos): "ip final 116 este computador
# anota como computador principal" e "esta computador esta
# com ip 192.168.0.0" nao podem cair na resposta "nao vi":
# nomear aparelho (inclusive o proprio PC) e afirmar o IP da
# casa sao comandos locais aqui, antes de regras/respostas,
# e gravam na rede + na memoria. "Aprende algo novo agora"
# dispara a sede de sabedoria em thread (sabedoria.py).
# v6.9.2: 'atualiza o pc' / 'tem 33 atualizacoes
# pendentes atualiza o pc pra mim' (print do Carlos) e
# comando local sem cerebro (atualizacao_pc.py): acao
# conferir_atualizacoes roda em thread no entalho, conta
# e pede o sim; senha digitada no chat e recusada com o
# caminho certo (Configuracoes > Senha), sem ecoar nada.
# v6.9.1: 'o que voce ta vendo?' e aceite do clipboard
# ('traduz'/'resume isso' com oferta pendente) viram
# acao em thread no entalho (captura/cerebro nao travam
# a tela); interruptores de olhos da tela/clipboard sao
# locais e imediatos pelo modo_vivo.
# v6.8.5: 'conecte o s23' conecta de verdade pelo
# kdeconnect-cli e conta o estado conferido.
# v6.8.4: instalar ferramenta que falta ("instala o
# kdeconnect", catalogo fechado, pkexec com a janela de
# senha do sistema; fora do catalogo so apos "sim,
# instala"), conectar celular/tablet/TV/outro PC propondo
# a ferramenta certa e descoberta de aparelhos na rede
# (mDNS/SSDP) — tudo local, sem cerebro, antes das regras
# aprendidas (ordem imediata nao vira regra). Ver
# instalador.py e descoberta_rede.py.
# v6.8.2: recado direto pra Muse ("mande mensagem pro muse
# falando que ...") executa local ANTES das regras aprendidas
# (senao a deteccao da instrucao de vida engolia o recado
# como regra) e antes de qualquer cerebro.
# v6.8.1: instrucao de vida do Carlos (leve/rapido, ajuda da
# Muse pelo correio, liberdade no PC dele, Muse como controle,
# territorio so no PC dele) vira regra aprendida aqui, antes
# de qualquer cerebro — ver regras_aprendidas.py.
# v6.7.16: pedido de acao (brilho, volume) executa local
# ANTES de respostas/status/cerebro -- 'minha tela escureceu
# aumente o brilho' ajusta o brilho, nunca vira status.
# v6.7.13: correcao/preferencia do Carlos vira regra
# aprendida (regras_aprendidas.py) antes de virar fato;
# listar/apagar regra pelo chat; 'reflete sobre hoje'
# dispara a reflexao (acao reflexao, thread no entalho);
# ferramenta que falha tenta corrigir sozinha ate 3 vezes
# (executar_com_autocorrecao) antes de reportar.
# v6.7.11: papel de parede SEM tela preta (papel_parede.py):
# valida a imagem antes (decodifica, nao e praticamente
# preta), aplica com picture-options=zoom, confere lendo de
# volta, guarda o anterior ('volta o papel de parede'
# restaura; falha na conferencia restaura sozinho), procura
# na pasta dita ('arquivo 1.jpg da pasta fotos') antes das
# padrao. 'troca o papel de parede' sem arquivo escolhe
# outra valida da pasta Imagens; 'para de trocar o papel de
# parede'/'volta a trocar' liga/desliga a rotacao por humor.
# v6.7.10 (adendo): papel de parede de verdade via gsettings
# (Cinnamon/Mint + GNOME), confirmando na Conversa.
# v6.7.9: "apagar hiagor" sem dizer "memoria" tambem executa
# local (memoria.processar_pedido_memoria) -- nunca cai no
# cerebro nem na resposta generica do diario.
# v6.7.8: "mostra o erro do reinicio" exibe o trecho do
# ultron-reinicio.log na Conversa; "esse e meu pai" /
# "cadastra esse como <nome>" cadastra a pessoa pela ultima
# foto de desconhecido do Modo Vigia e liga com a memoria.
# v6.7.7: pedido de memoria ("na memoria o filha e yasmin
# estao separados junte os dois", apagar/corrigir lembranca)
# executa LOCAL antes de tudo -- nunca cai na lista do diario
# nem no cerebro. A acao memoria_aprendida recarrega o grafo
# na hora, ja selecionando o no que ficou.
# v6.7.6: aprender da conversa -- "Yasmin e minha filha",
# "lembra que X e Y de Z", "moro em...", "trabalho como..."
# guardam entidade + relacao nomeada na memoria (grafo
# editavel) e confirmam na Conversa, ANTES de nota/tarefa.
# Regex PT-BR de alta precisao em memoria.aprender_da_conversa;
# pergunta e conversa livre nao entram. A acao
# "memoria_aprendida" faz o entalho recarregar o grafo.
# v6.7.5: a tela Organizar saiu; tarefa/lembrete/nota vivem no
# chat: "cria uma tarefa ...", "me lembra ...", "anota ...",
# "mostra minhas tarefas/notas/lembretes" — tudo gravado no
# organizar.json (mesmos dados de antes, nada se perdeu).
# Comandos nativos em portugues, ANTES de mandar para o cerebro.
# v6.7.4: "reinicia" (e variacoes) reinicia o Ultron pelo
# caminho robusto do entalho (acao reiniciar_ultron), sem
# cerebro; "reinicia o pc" NAO entra aqui. "arruma o mapa" /
# "se conserta" = autoconserto local (acao autoconserto).
# v6.7.3: pergunta factual (rede Wi-Fi, diario, PC, webcam)
# responde com os dados locais, sem LLM — ver respostas_locais.py.
# Nao usa IA nem internet paga. Clima e dolar usam APIs gratuitas sem
# chave, com timeout curto; sem internet, responde sem quebrar.
# processar_comando(texto, agora=None) -> (atendido, resposta, acao)
# acao e um dicionario ou None. Acoes perigosas (desligar, organizar)
# sempre voltam com precisa_confirmar=True.
import json
import os
import shutil
import random
import re
import secrets
import string
import unicodedata
import subprocess
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

try:
    # Tratamento formal ("senhor") das respostas do sistema.
    from memoria import formatar_com_tratamento
except Exception:
    def formatar_com_tratamento(texto, tratamento=None):
        return texto

# Itaguai: latitude/longitude aproximadas.
_LAT, _LON = -22.85, -43.77
_DIAS_SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira",
                "sexta-feira", "sábado", "domingo"]
_MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
          "agosto", "setembro", "outubro", "novembro", "dezembro"]
_NUMEROS_POR_EXTENSO = {
    "um": 1, "dois": 2, "tres": 3, "três": 3, "quatro": 4, "cinco": 5,
    "seis": 6, "sete": 7, "oito": 8, "nove": 9, "dez": 10, "onze": 11,
    "doze": 12, "quinze": 15, "vinte": 20, "trinta": 30, "sessenta": 60,
}
_PIADAS = [
    "Por que o computador foi ao médico? Porque estava com vírus.",
    "O que o bit disse para o outro? Nos encontramos no barramento.",
    "Por que o programador confunde Halloween com Natal? Porque OCT 31 == DEC 25.",
]
_CODIGOS_CLIMA = {0: "céu limpo", 1: "quase limpo", 2: "parcialmente nublado",
                  3: "nublado", 45: "neblina", 48: "neblina", 51: "garoa fraca",
                  61: "chuva fraca", 63: "chuva", 65: "chuva forte",
                  71: "neve fraca", 80: "pancadas de chuva", 95: "tempestade"}


def _sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto)
                   if unicodedata.category(c) != "Mn")


def _numero(texto):
    # "10" ou "dez" -> 10. Devolve None se nao entender.
    texto = (texto or "").strip().lower()
    if texto.isdigit():
        return int(texto)
    return _NUMEROS_POR_EXTENSO.get(_sem_acento(texto))


def _quantidade_e_unidade(texto):
    # "10 minutos", "2 horas", "30 segundos", "dez minutos" -> (segundos, minutos)
    m = re.search(r"(\d+|um|dois|tres|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|quinze|vinte|trinta|sessenta)\s*(segundo|segundos|minuto|minutos|hora|horas)", texto.lower())
    if not m:
        return None
    valor = _numero(m.group(1))
    if valor is None:
        return None
    unidade = m.group(2)
    if "hora" in unidade:
        return valor * 3600, valor
    if "segundo" in unidade:
        return valor, valor
    return valor * 60, valor


def _clima_itaguai():
    try:
        url = (f"https://api.open-meteo.com/v1/forecast?latitude={_LAT}&longitude={_LON}"
               "&current=temperature_2m,weather_code&timezone=America%2FSao_Paulo")
        with urllib.request.urlopen(url, timeout=5) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
        atual = dados.get("current", {})
        temp = atual.get("temperature_2m")
        cond = _CODIGOS_CLIMA.get(atual.get("weather_code"), "tempo instável")
        return f"Em Itaguaí está {temp}°C, {cond}."
    except Exception:
        return "Sem internet agora, não consegui ver o clima."


def _dolar():
    try:
        url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.10813/dados/ultimos/1?formato=json"
        with urllib.request.urlopen(url, timeout=5) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
        valor = float(dados[0]["valor"])
        data = dados[0]["data"]
        return f"O dólar está R$ {valor:.2f} (cotação de {data}, Banco Central)."
    except Exception:
        return "Sem internet agora, não consegui ver o dólar."


def _pastas_area_trabalho():
    base = _base_area_trabalho()
    grupos = {"Imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
              "Documentos": {".doc", ".docx", ".txt", ".pdf", ".odt"},
              "Planilhas": {".xls", ".xlsx", ".csv", ".ods"},
              "Vídeos": {".mp4", ".mkv", ".mov", ".avi"},
              "Música": {".mp3", ".wav", ".ogg"},
              "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"}}
    plano = {}
    if not os.path.isdir(base):
        return base, plano
    for nome in sorted(os.listdir(base)):
        caminho = os.path.join(base, nome)
        if os.path.isdir(caminho) or nome.startswith(".") \
                or os.path.islink(caminho):
            continue
        ext = os.path.splitext(nome)[1].lower()
        pasta = "Outros"
        for grupo, exts in grupos.items():
            if ext in exts:
                pasta = grupo
                break
        plano.setdefault(pasta, []).append(nome)
    return base, plano


def _base_area_trabalho():
    forcada = os.environ.get("ULTRON_AREA_TRABALHO")
    if forcada:
        return os.path.realpath(os.path.expanduser(forcada))
    home = os.environ.get("ULTRON_HOME") \
        or os.path.expanduser("~")
    for nome in ("Área de Trabalho", "Desktop",
                 "Area de Trabalho"):
        candidata = os.path.join(home, nome)
        if os.path.isdir(candidata):
            return candidata
    return os.path.join(home, "Área de Trabalho")


def _caminho_undo_organizacao():
    return os.environ.get("ULTRON_ORGANIZACAO_UNDO") or \
        os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "organizacao_undo.json")


def _nome_unico_local(pasta, nome):
    destino = os.path.join(pasta, nome)
    base, ext = os.path.splitext(nome)
    sufixo = 2
    while os.path.exists(destino):
        destino = os.path.join(pasta, "%s-%d%s"
                               % (base, sufixo, ext))
        sufixo += 1
    return destino


def _motor_diario():
    """Motor do Modo Vivo pra registrar no Diário: o do
    serviço rodando, se houver; senão um motor leve só pra
    escrever (sem ligar thread nenhuma)."""
    import modo_vivo as _mv
    if getattr(_mv, "_servico", None) is not None:
        return _mv._servico.motor
    return _mv.MotorModoVivo()


def organizar_area_trabalho_detalhado(
        executar=False, motivo="", origem="manual"):
    """Organização manual com a verdade completa (v7.1.1):
    pastas criadas/usadas, anúncio pronto pra Conversa,
    registro no Diário e desfazer. executar=False só planeja.
    """
    base, plano = _pastas_area_trabalho()
    detalhe = {"base": base, "plano": plano, "movidos": [],
               "pastas_criadas": [], "pastas_usadas": [],
               "anuncio": "", "erro": ""}
    if not plano or not executar:
        return detalhe
    home = os.path.realpath(os.environ.get("ULTRON_HOME")
                            or os.path.expanduser("~"))
    base_real = os.path.realpath(base)
    if os.path.islink(base) or not (
            base_real == home
            or base_real.startswith(home + os.sep)):
        detalhe["erro"] = ("Recusei organizar: a área de "
                           "trabalho não tá dentro da sua "
                           "pasta pessoal, Senhor.")
        return detalhe
    desfeitos = []
    criadas, usadas = [], []
    for pasta, arquivos in plano.items():
        destino = os.path.join(base, pasta)
        if os.path.islink(destino):
            detalhe["erro"] = ("Recusei organizar: a pasta "
                               "\"%s\" é um link, não mexo "
                               "nisso." % pasta)
            return detalhe
        if os.path.isdir(destino):
            usadas.append(pasta)
        else:
            criadas.append(pasta)
        os.makedirs(destino, exist_ok=True)
        for nome in arquivos:
            origem_caminho = os.path.join(base, nome)
            if os.path.islink(origem_caminho) \
                    or not os.path.isfile(origem_caminho):
                continue
            fim = _nome_unico_local(destino, nome)
            try:
                shutil.move(origem_caminho, fim)
                desfeitos.append({"de": fim,
                                  "para": origem_caminho})
            except Exception:
                pass
    # Pasta criada que não recebeu nada não conta como criada.
    receberam = {os.path.basename(os.path.dirname(d["de"]))
                 for d in desfeitos}
    criadas = [c for c in criadas if c in receberam]
    usadas = [u for u in usadas if u in receberam]
    detalhe.update({"movidos": desfeitos,
                    "pastas_criadas": criadas,
                    "pastas_usadas": usadas})
    if not desfeitos:
        return detalhe
    agora = datetime.now()
    caminho_undo = _caminho_undo_organizacao()
    try:
        with open(caminho_undo, "w", encoding="utf-8") as f:
            json.dump({"quando": agora.isoformat(
                           timespec="seconds"),
                       "base": base,
                       "pastas_criadas": criadas,
                       "itens": desfeitos},
                      f, ensure_ascii=False, indent=4)
    except Exception:
        pass
    motivo_real = motivo or ("você confirmou a organização "
                             "da área de trabalho")
    resumo = ", ".join("%d em %s" % (len(v), k)
                       for k, v in plano.items()
                       if k in receberam)
    try:
        _motor_diario().registrar(
            "organizar_area_trabalho",
            "Organizei sua área de trabalho: movi %d "
            "arquivo(s) pras pastas" % len(desfeitos),
            motivo=motivo_real, resultado=resumo,
            detalhes="pastas criadas: %s; pastas usadas: %s"
                     % (", ".join(criadas) or "nenhuma",
                        ", ".join(usadas) or "nenhuma"),
            origem=origem,
            desfazer={"tipo": "mover_de_volta",
                      "itens": desfeitos},
            importante=bool(criadas), quando=agora,
            extra={"local": "área de trabalho",
                   "pastas_criadas": criadas,
                   "pastas_usadas": usadas,
                   "arquivos_movidos": len(desfeitos)})
    except Exception:
        pass
    partes = ["Senhor, organizei sua área de trabalho "
              "agora: movi %d arquivo(s) porque %s."
              % (len(desfeitos), motivo_real.rstrip("."))]
    if criadas:
        partes.append("Criei a pasta %s ali pra isso."
                      % ", ".join("\"%s\"" % c
                                  for c in criadas))
    if usadas:
        partes.append("Usei também a pasta %s, que já "
                      "existia."
                      % ", ".join("\"%s\"" % u
                                  for u in usadas))
    if "Outros" in criadas or "Outros" in usadas:
        partes.append("\"Outros\" é a pasta do que não "
                      "encaixou nos tipos conhecidos.")
    partes.append("Se não gostou, diz \"desfaz isso\" que "
                  "eu volto tudo pra onde estava.")
    detalhe["anuncio"] = " ".join(partes)
    return detalhe


def _ler_undo_manual():
    caminho = _caminho_undo_organizacao()
    if not os.path.exists(caminho):
        return None
    try:
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    if isinstance(dados, list):
        return {"quando": "", "pastas_criadas": [],
                "itens": dados}
    if isinstance(dados, dict) and dados.get("itens"):
        return dados
    return None


def desfazer_organizacao_manual():
    """Desfaz a organização manual pelo registro de desfazer
    (sem Qt). (quantidade, erro_ou_None, pastas_removidas)"""
    undo = _ler_undo_manual()
    if not undo:
        return 0, "Nenhuma organização para desfazer.", []
    home = os.path.realpath(os.environ.get("ULTRON_HOME")
                            or os.path.expanduser("~"))
    movidos, erros = 0, []
    pais = []
    for item in undo.get("itens") or []:
        if not isinstance(item, dict):
            continue
        origem = str(item.get("de") or "")
        destino = str(item.get("para") or "")
        if not origem or not destino:
            continue
        for caminho in (origem, destino):
            real = os.path.realpath(caminho)
            if not (real == home
                    or real.startswith(home + os.sep)):
                erros.append("caminho fora da pasta pessoal")
                origem = ""
                break
        if not origem or not os.path.exists(origem) \
                or os.path.islink(origem):
            continue
        pais.append(os.path.dirname(origem))
        try:
            os.makedirs(os.path.dirname(destino),
                        exist_ok=True)
            fim = destino if not os.path.exists(destino) \
                else _nome_unico_local(
                    os.path.dirname(destino),
                    os.path.basename(destino))
            shutil.move(origem, fim)
            movidos += 1
        except Exception as erro:
            erros.append(str(erro))
    removidas = []
    conhecidas = {"Outros", "Imagens", "Documentos",
                  "Planilhas", "Vídeos", "Música",
                  "Compactados"}
    criadas = undo.get("pastas_criadas") or []
    for pai in sorted(set(pais), key=len, reverse=True):
        nome = os.path.basename(pai)
        if nome not in conhecidas and nome not in criadas:
            continue
        try:
            if os.path.isdir(pai) \
                    and not os.path.islink(pai) \
                    and not os.listdir(pai):
                os.rmdir(pai)
                removidas.append(nome)
        except Exception:
            pass
    try:
        os.remove(_caminho_undo_organizacao())
    except Exception:
        pass
    if movidos:
        try:
            _motor_diario().registrar(
                "desfazer",
                "Desfiz a organização da área de trabalho",
                motivo="pedido pelo chat (desfaz isso)",
                resultado="%d arquivo(s) de volta" % movidos,
                origem="manual")
        except Exception:
            pass
    return movidos, ("; ".join(erros) if erros else None), \
        removidas


def desfazer_ultima_organizacao():
    """'desfaz isso' (v7.1.1): desfaz a organização mais
    recente, seja do Modo Vivo (Diário) ou manual (registro
    de desfazer). (ok, mensagem verdadeira)"""
    undo = _ler_undo_manual()
    entrada_diario = None
    try:
        import respostas_locais as _rl
        entrada_diario = _rl._entrada_organizacao()
        if entrada_diario is not None and (
                entrada_diario.get("desfeito")
                or not entrada_diario.get("desfazer")):
            entrada_diario = None
    except Exception:
        entrada_diario = None
    usar_manual = False
    if undo and entrada_diario is None:
        usar_manual = True
    elif undo and entrada_diario is not None:
        # Manual nova grava Diário + undo do mesmo ato: o
        # Diário manda e o undo é limpo depois. Undo mais
        # novo que o Diário = organização manual antiga.
        quando_undo = str(undo.get("quando") or "")
        quando_diario = str(
            entrada_diario.get("quando") or "")
        usar_manual = bool(quando_undo
                           and quando_undo > quando_diario)
    if usar_manual:
        qtd, erro, removidas = desfazer_organizacao_manual()
        if qtd:
            mensagem = ("Desfeito, Senhor: %d arquivo(s) "
                        "voltaram pra área de trabalho."
                        % qtd)
            if removidas:
                mensagem += (" A pasta %s ficou vazia e eu "
                             "tirei ela dali."
                             % ", ".join("\"%s\"" % n
                                         for n in removidas))
            return True, mensagem
        return False, erro or "Nada para desfazer."
    if entrada_diario is not None:
        try:
            ok, mensagem = _motor_diario() \
                .desfazer_ultima_organizacao()
        except Exception:
            ok, mensagem = False, ""
        if ok:
            # Undo do mesmo ato manual não pode desfazer de
            # novo depois.
            try:
                if undo:
                    os.remove(_caminho_undo_organizacao())
            except Exception:
                pass
            return True, mensagem
        if mensagem:
            return False, mensagem
    return False, ("Não achei organização minha pra "
                   "desfazer, Senhor — nem no Diário nem no "
                   "meu registro de desfazer.")


def _comando_explicacao_correcao_desfazer(original, agora=None):
    """Print v7.1.1, antes de regras/memória/cérebro:
    pergunta sobre o que ele fez/criou, correção de nome e
    'desfaz isso' são locais e verdadeiros."""
    t = _sem_acento(original.lower()).strip(" .!?")
    if t in ("desfaz isso", "desfazer isso", "desfaz",
             "volta isso", "desfaz a organizacao",
             "desfazer organizacao",
             "desfaz a ultima organizacao",
             "desfaz a organizacao da area de trabalho"):
        _ok, mensagem = desfazer_ultima_organizacao()
        return True, mensagem, None
    try:
        import respostas_locais as _rl
        atendido, resposta = _rl.responder_correcao_nome(
            original, agora=agora)
        if atendido:
            return True, resposta, None
        atendido, resposta = _rl.responder_explicacao_acao(
            original, agora=agora)
        if atendido:
            return True, resposta, None
    except Exception:
        pass
    return None


def organizar_area_trabalho(executar=False, motivo="",
                            origem="manual"):
    # Compatibilidade: (base, plano, movidos). Detalhe
    # completo (pastas criadas/anuncio) em
    # organizar_area_trabalho_detalhado.
    detalhe = organizar_area_trabalho_detalhado(
        executar=executar, motivo=motivo, origem=origem)
    return detalhe["base"], detalhe["plano"], \
        detalhe["movidos"]


# ------------------------------------------------------------------
# Lixeira (v6.7.2): comando simples executa na hora, sem cerebro.
# Lixeira e conteudo que o proprio Carlos ja apagou: esvaziar
# apaga DE VEZ o conteudo de Trash/files + Trash/info da lixeira
# DELE (XDG_DATA_HOME ou ~/.local/share). Regra dura mantida:
# so dentro dessas duas pastas da home; arquivo do sistema
# operacional nunca. Symlink dentro da lixeira e apagado como
# link, nunca segue pro alvo.
# ------------------------------------------------------------------
def _pastas_lixeira():
    dados = os.environ.get("XDG_DATA_HOME") or os.path.join(
        os.path.expanduser("~"), ".local", "share")
    base = os.path.join(os.path.expanduser(dados), "Trash")
    return os.path.join(base, "files"), os.path.join(base, "info")


def _tamanho_item(caminho):
    total = 0
    if os.path.islink(caminho) or os.path.isfile(caminho):
        try:
            return os.path.getsize(caminho)
        except Exception:
            return 0
    for raiz, _dirs, nomes in os.walk(caminho):
        for nome in nomes:
            try:
                total += os.path.getsize(os.path.join(raiz, nome))
            except Exception:
                pass
    return total


def formatar_tamanho(n):
    n = float(n or 0)
    for unidade in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unidade == "TB":
            if unidade == "B":
                return "%d B" % int(n)
            return ("%.1f %s" % (n, unidade)).replace(".", ",")
        n /= 1024.0
    return "%d B" % int(n)


def estado_lixeira():
    """(itens, bytes) da lixeira do usuario, sem apagar nada."""
    arquivos, infos = _pastas_lixeira()
    itens, total = 0, 0
    try:
        for nome in os.listdir(arquivos):
            itens += 1
            total += _tamanho_item(os.path.join(arquivos, nome))
    except Exception:
        pass
    try:
        for nome in os.listdir(infos):
            total += _tamanho_item(os.path.join(infos, nome))
    except Exception:
        pass
    return itens, total


def esvaziar_lixeira():
    """Apaga de vez TODO o conteudo da lixeira do usuario.

    Devolve (itens_apagados, bytes_liberados). So apaga dentro de
    Trash/files e Trash/info; as pastas em si ficam.
    """
    arquivos, infos = _pastas_lixeira()
    itens_antes, _bytes = estado_lixeira()
    liberados = 0
    for pasta in (arquivos, infos):
        try:
            nomes = os.listdir(pasta)
        except Exception:
            continue
        for nome in nomes:
            caminho = os.path.join(pasta, nome)
            tamanho = _tamanho_item(caminho)
            try:
                if os.path.islink(caminho) \
                        or not os.path.isdir(caminho):
                    os.remove(caminho)
                else:
                    shutil.rmtree(caminho)
                liberados += tamanho
            except Exception:
                pass
    return itens_antes, liberados


def _comando_lixeira(t):
    """(atendido, resposta) pros comandos de lixeira, ou None."""
    if "lixeira" not in t:
        return None
    if re.search(r"\b(abre|abrir|abra|mostra|mostrar|ver)\b", t) \
            and not re.search(
                r"\b(apag|esvazi|limp|zera)", t):
        return None      # abrir a lixeira cai no instantaneo
    if re.search(r"\b(quant|tamanho|tem|itens|espaco|cheia|"
                 r"pesa|ocup)", t) and not re.search(
                     r"\b(apag|esvazi|limp|zera|joga)", t):
        itens, total = estado_lixeira()
        if not itens:
            return True, "Sua lixeira já está vazia, Senhor."
        return True, ("Sua lixeira tem %d item(ns), %s. "
                      "Fala 'apague a lixeira' que eu esvazio "
                      "de vez." % (itens, formatar_tamanho(total)))
    if re.search(r"\b(apag|esvazi|limp|zera|esvazia|apaga|"
                 r"limpa|joga fora|tira tudo|remove tudo)", t):
        itens, total_antes = estado_lixeira()
        if not itens:
            return True, ("Sua lixeira já estava vazia, Senhor — "
                          "nada pra apagar.")
        apagados, liberados = esvaziar_lixeira()
        if apagados <= 0:
            return True, ("Tentei esvaziar a lixeira, mas não "
                          "consegui apagar nada dela agora.")
        return True, ("Pronto, Senhor: apaguei de vez %d item(ns) "
                      "da lixeira e liberei %s."
                      % (apagados, formatar_tamanho(liberados)))
    return None


# ------------------------------------------------------------------
# Reconhecimento de rosto pelo chat (v6.7.2), sem cerebro: abre a
# tela Protecao com rosto e inicia o fluxo (reconhecer quem ja
# esta cadastrado, ou cadastrar com o nome). A acao volta com
# manter_tela=True pra Conversa nao roubar a tela de volta.
# ------------------------------------------------------------------
def _comando_rosto(original, t):
    # v7.36.26: contagem de amostras, local.
    if re.search(r"quantas (fotos|amostras)|amostras do "
                 r"(meu )?rosto|fotos do reconhecimento", t):
        try:
            import rosto as _r
            return True, _r.texto_amostras(), None
        except Exception:
            return True, ("Nao consegui contar as "
                          "amostras agora, Senhor."), None
    if not re.search(
            r"reconhec|cadastr\w* (o |a |meu |minha )?(rosto|face)"
            r"|rosto d[aeo] |protecao com rosto", t) and not re.search(
            r"^(abre|abrir|mostra|vai pra|vai para) "
            r"(a )?protecao( com rosto)?$", t.strip(" .!?")):
        return None
    cadastrar = bool(re.search(r"\bcadastr", t))
    relacao = None
    if re.search(r"\bminha filha\b|\bda filha\b", t):
        relacao = "filha"
    elif re.search(r"\bmeu filho\b|\bdo filho\b", t):
        relacao = "filho"
    nome = None
    if re.search(r"\bmeu rosto\b|\bminha face\b", t):
        nome = "Carlos"
    else:
        m = re.search(
            r"(?:rosto|face)\s+(?:da|do|de)\s+(.+)$",
            original.strip(), re.IGNORECASE) or re.search(
            r"(?:reconhecimento|reconhece\w*|cadastr\w*)\s+"
            r"(?:da|do|de|a|o)\s+(.+)$",
            original.strip(), re.IGNORECASE)
        if m:
            candidato = m.group(1).strip(" .!?,")
            candidato = re.sub(
                r"^(o\s+|a\s+)?(rosto|face)\s+(da|do|de)\s+",
                "", candidato, flags=re.IGNORECASE).strip()
            candidato = re.sub(
                r"^(minha|meu)\s+", "", candidato,
                flags=re.IGNORECASE).strip()
            # "minha filha" e relacao, nao nome: nao inventa.
            if _sem_acento(candidato.lower()) not in (
                    "filha", "filho", "rosto", "face", ""):
                nome = candidato[:60]
    pessoas = []
    try:
        import rosto as modulo_rosto
        pessoas = modulo_rosto.listar_pessoas()
    except Exception:
        pessoas = []
    nomes = [p["nome"] for p in pessoas]
    outros = [n for n in nomes if n.lower() != "carlos"]
    acao = {"tipo": "reconhecimento_rosto", "nome": nome,
            "cadastrar": cadastrar, "relacao": relacao,
            "manter_tela": True}
    if nome and any(n.lower() == nome.lower() for n in nomes) \
            and not cadastrar:
        resposta = ("Bora: abrindo a câmera pra reconhecer %s. "
                    "Pede pra ela olhar pra câmera, Senhor."
                    % nome) if nome.lower() != "carlos" else (
            "Bora, Senhor: abrindo a câmera pra te reconhecer. "
            "Olha pra ela aí.")
    elif nome:
        acao["cadastrar"] = True
        resposta = ("Ainda não tenho o rosto de %s cadastrado, "
                    "Carlos. Abri a tela de Proteção "
                    "com o nome já preenchido: é só ela olhar pra "
                    "câmera que eu capturo as amostras."
                    % nome)
    elif relacao and outros:
        if len(outros) == 1:
            acao["nome"] = outros[0]
            resposta = ("Bora: abrindo a câmera pra reconhecer "
                        "%s. Pede pra ela olhar pra câmera, "
                        "Carlos." % outros[0])
        else:
            resposta = ("Bora: abrindo a câmera pra reconhecer "
                        "quem aparecer — tenho %s cadastrados "
                        "aqui." % ", ".join(nomes))
    elif relacao:
        acao["cadastrar"] = True
        resposta = ("Ainda não tenho o rosto da sua filha "
                    "cadastrado, Senhor — e não vou inventar "
                    "nome. Abri a tela de Proteção: "
                    "digita o nome dela lá e pede pra ela olhar "
                    "pra câmera que eu cadastro na hora.")
    elif cadastrar or not pessoas:
        acao["cadastrar"] = True
        resposta = ("Bora cadastrar rosto, Senhor. Abri a tela "
                    "de Proteção: digita o nome da "
                    "pessoa lá e olha pra câmera.")
    else:
        resposta = ("Bora: abrindo a câmera pra reconhecer quem "
                    "aparecer — tenho %s cadastrado(s) aqui."
                    % ", ".join(nomes))
    return True, resposta, acao



# ------------------------------------------------------------------
# v6.7.8: erro do reinicio + cadastrar desconhecido pela foto
# ------------------------------------------------------------------
_RELACOES_FOTO = {
    "pai": ("meu", "pai de"), "mae": ("minha", "mãe de"),
    "filha": ("minha", "filha de"), "filho": ("meu", "filho de"),
    "irma": ("minha", "irmã de"), "irmao": ("meu", "irmão de"),
    "esposa": ("minha", "esposa de"),
    "marido": ("meu", "marido de"),
    "namorada": ("minha", "namorada de"),
    "namorado": ("meu", "namorado de"),
    "amiga": ("minha", "amiga de"), "amigo": ("meu", "amigo de"),
    "tia": ("minha", "tia de"), "tio": ("meu", "tio de"),
    "prima": ("minha", "prima de"), "primo": ("meu", "primo de"),
    "avo": ("minha", "avó de"), "sogra": ("minha", "sogra de"),
    "sogro": ("meu", "sogro de"),
}


def _nome_por_relacao_memoria(rotulo):
    """Quem ja e 'pai de -> Carlos' na memoria? Nome ou ''."""
    try:
        from memoria import carregar_memoria, normalizar_texto
        dados = carregar_memoria()
    except Exception:
        return ""
    lembra = dados.get("lembrancas") or []
    por_id = {l.get("id"): l for l in lembra if isinstance(l, dict)}
    for lem in lembra:
        if not isinstance(lem, dict):
            continue
        for rel in lem.get("relacoes") or []:
            if not isinstance(rel, dict):
                continue
            if normalizar_texto(rel.get("rotulo", "")) != \
                    normalizar_texto(rotulo):
                continue
            alvo = por_id.get(rel.get("para_id")) or {}
            if normalizar_texto(alvo.get("titulo", "")) == "carlos":
                titulo = str(lem.get("titulo") or "").strip()
                if titulo and normalizar_texto(titulo) not in \
                        _RELACOES_FOTO:
                    return titulo
    return ""


def _comando_cadastrar_desconhecido(original, t):
    """'esse é meu pai' / 'cadastra esse como Reinaldo':
    cadastra pela ultima foto de desconhecido do vigia."""
    nome = None
    relacao = None
    m = re.search(
        r"cadastr\w*\s+(?:esse|essa|ele|ela|o desconhecido|"
        r"a desconhecida|essa foto|esse rosto)\s+como\s+"
        r"(?:(?:meu|minha)\s+(\w+)\s+)?(.+)$",
        original.strip(), re.IGNORECASE)
    if m:
        if m.group(1) and _sem_acento(m.group(1).lower()) \
                in _RELACOES_FOTO:
            relacao = _sem_acento(m.group(1).lower())
        candidato = m.group(2).strip(" .!?,")
        candidato = re.sub(r"^(o|a)\s+", "", candidato,
                           flags=re.IGNORECASE)
        if _sem_acento(candidato.lower()) in _RELACOES_FOTO:
            relacao = _sem_acento(candidato.lower())
        elif candidato:
            nome = candidato[:60]
    else:
        m = re.search(
            r"^(?:esse|essa|ele|ela|o desconhecido|"
            r"a desconhecida)(?:\s+ai|\s+aí)?\s+(?:é|e)\s+"
            r"(?:(?:meu|minha)\s+(\w+)|(?:o|a)\s+(.+))$",
            original.strip(" .!?"), re.IGNORECASE)
        if not m:
            return None
        if m.group(1):
            palavra = _sem_acento(m.group(1).lower())
            if palavra not in _RELACOES_FOTO:
                return None
            relacao = palavra
        else:
            candidato = m.group(2).strip(" .!?,")
            # "esse é o meu pai" cai aqui tambem.
            m_rel = re.match(r"(?:meu|minha)\s+(\w+)$",
                             candidato, re.IGNORECASE)
            if m_rel and _sem_acento(m_rel.group(1).lower()) \
                    in _RELACOES_FOTO:
                relacao = _sem_acento(m_rel.group(1).lower())
            elif candidato:
                nome = candidato[:60]
    if not nome and not relacao:
        return None
    try:
        import rosto as modulo_rosto
    except Exception:
        return (True, "Não achei o módulo de rosto, Senhor — "
                      "não cadastrei nada.", None)
    ultimo = modulo_rosto.ultimo_desconhecido()
    if not ultimo:
        return (True,
                "Não tenho foto de desconhecido guardada pra "
                "cadastrar, Senhor. Quando o Modo Vigia "
                "fotografar alguém, me diz 'esse é meu pai' "
                "que eu cadastro por aquela foto. Ou cadastra "
                "por foto na tela Proteção.",
                None)
    artigo = rotulo = None
    if relacao:
        artigo, rotulo = _RELACOES_FOTO[relacao]
        if not nome:
            nome = _nome_por_relacao_memoria(rotulo)
    nome_cadastro = nome or (
        relacao.capitalize() if relacao else "Desconhecido")
    ok, mensagem = modulo_rosto.cadastrar_por_fotos(
        [ultimo["arquivo"]], nome_cadastro)
    if not ok:
        return True, mensagem, None
    acao = None
    if nome and relacao:
        try:
            from memoria import aprender_da_conversa
            aprendido = aprender_da_conversa(
                "%s é %s %s" % (nome, artigo, relacao))
            if aprendido:
                mensagem += (" Liguei na memória: %s — %s → "
                             "Carlos." % (nome, rotulo))
                acao = {"tipo": "memoria_aprendida"}
        except Exception:
            pass
    elif nome:
        try:
            from memoria import (carregar_memoria,
                                 obter_ou_criar_entidade,
                                 salvar_memoria)
            dados = carregar_memoria()
            obter_ou_criar_entidade(
                dados, nome, "pessoa",
                nota="rosto cadastrado pela foto do vigia",
                origem="conversa", importancia=8)
            salvar_memoria(dados)
            mensagem += " Guardei %s na memória também." % nome
            acao = {"tipo": "memoria_aprendida"}
        except Exception:
            pass
    elif relacao:
        mensagem += (" Cadastrei como '%s' porque você não me "
                     "disse o nome dele(a) — quando disser "
                     "(ex.: 'cadastra esse como Reinaldo'), eu "
                     "ligo com a memória." % nome_cadastro)
    return True, mensagem, acao


# ------------------------------------------------------------------
# Papel de parede (v6.7.11): nucleo em papel_parede.py —
# validacao antes, zoom, conferencia lendo de volta, anterior
# guardado, rotacao por humor. Aqui so o comando de chat.
# ------------------------------------------------------------------
_EXTENSOES_IMAGEM = (".jpg", ".jpeg", ".png", ".webp",
                     ".bmp", ".gif")
_papel_pendente_forcar = None  # imagem preta aguardando "aplica mesmo assim"


def aplicar_papel_parede(caminho):
    """Compatibilidade: (ok, comandos, erro)."""
    import papel_parede
    return papel_parede.aplicar_papel_parede(caminho)


def _comando_papel_parede(original, t):
    """Comandos de papel de parede no chat. (atendido,
    resposta, acao) ou None."""
    global _papel_pendente_forcar
    import papel_parede
    # "Ficou preto" (v6.7.14): a tela e a prova, nao o
    # gsettings get. Registra regra, tenta alternativa
    # sozinho e restaura se precisar (papel_parede.ficou_preto).
    if re.search(r"\b(ficou|esta|ta|continua)\s+preto\b", t) \
            and ("papel" in t or "parede" in t or "tela" in t
                 or "area de trabalho" in t or "de novo" in t
                 or t.strip() in ("ficou preto",
                                  "ficou preto de novo")):
        resultado = papel_parede.ficou_preto()
        return (True, resultado["mensagem"],
                {"tipo": "papel_parede_preto",
                 "acao": resultado.get("acao", "")})
    # Espelhar o papel atual (Senhor 18/12 08:57:
    # Ultron na direita, quer ver na esquerda).
    _espelho = papel_parede.reconhecer_espelhar(original)
    if _espelho == "negado":
        return (True, "Não espelhei nada, Senhor — "
                "papel de parede continua como estava.",
                None)
    if _espelho == "espelhar":
        resultado = papel_parede.espelhar_atual()
        return (True, resultado["mensagem"],
                {"tipo": "papel_parede_espelhado",
                 "caminho": resultado.get("copia", "")}
                if resultado["ok"] else None)
    tem_papel = "papel de parede" in t or "wallpaper" in t
    m_arquivo = re.search(
        r"((?:~|/)[^\s\"']+\.(?:jpg|jpeg|png|webp|bmp|"
        r"gif)|[\wÀ-ú./~-]+\.(?:jpg|jpeg|png|webp|bmp|"
        r"gif))\b", original, re.IGNORECASE)
    # "aplica mesmo assim": confirma imagem preta/pequena
    # que ele foi avisado antes. Corrompida nunca forca.
    if _papel_pendente_forcar and re.search(
            r"\b(aplica|aplique|usa|use|troca|troque|coloca|"
            r"coloque)\b.*\bmesmo assim\b", t):
        caminho = _papel_pendente_forcar
        _papel_pendente_forcar = None
        resultado = papel_parede.aplicar(caminho, forcar=True)
        return (True, resultado["mensagem"],
                {"tipo": "papel_parede", "caminho": caminho}
                if resultado["ok"] else None)
    if not tem_papel:
        # "esta na pasta fotos 1.jpg" sem dizer papel: continua
        # valendo como troca (v6.7.10).
        if not re.search(r"pasta\s+[\wÀ-ú-]+\s+\S+\.(?:jpg|"
                         r"jpeg|png|webp|bmp|gif)\b",
                         original, re.IGNORECASE):
            return None
    # Liga/desliga a rotacao por humor.
    if re.search(r"\b(para|pare|parar|desliga|desligar|"
                 r"desativa|desativar)\b.*\b(trocar|troca|"
                 r"rodizio|rotacao)\b", t) or \
            "para de trocar" in t:
        papel_parede.definir_rotacao(False)
        return (True,
                "Parei de trocar o papel de parede sozinho, "
                "Carlos. Só troco quando você pedir — pra "
                "voltar, fala 'volta a trocar o papel de "
                "parede'.", None)
    if re.search(r"\b(volta|voltar|liga|ligar|ativa|ativar|"
                 r"pode)\b.*\b(trocar|troca|rodizio|"
                 r"rotacao)\b", t) and not m_arquivo:
        papel_parede.definir_rotacao(True)
        return (True,
                "Voltei a trocar o papel de parede conforme "
                "meu humor, Senhor — usando as imagens "
                "válidas da pasta Imagens, no máximo %d "
                "trocas por dia e nunca de madrugada. Pra "
                "parar, fala 'para de trocar o papel de "
                "parede'." % papel_parede.MAX_TROCAS_DIA,
                None)
    # Voltar pro anterior (sem arquivo dito).
    if not m_arquivo and re.search(
            r"\b(volta|voltar|volte|restaura|restaurar|"
            r"desfaz|desfazer|anterior|de volta)\b", t):
        ok, mensagem, _valores = \
            papel_parede.restaurar_anterior()
        return (True, mensagem,
                {"tipo": "papel_parede_restaurado"}
                if ok else None)
    # Pasta dita, nas duas ordens: "pasta fotos 1.jpg" e
    # "arquivo 1.jpg da pasta fotos" (o pedido do print).
    pasta_dica = ""
    m_pasta = re.search(r"pasta\s+([\wÀ-ú-]+)", original,
                        re.IGNORECASE)
    if m_pasta:
        pasta_dica = m_pasta.group(1)
    candidato = m_arquivo.group(1) if m_arquivo else ""
    verbo_troca = re.search(
        r"\b(troca|trocar|troque|muda|mudar|mude|coloca|"
        r"colocar|coloque|poe|põe|por|aplica|aplicar|"
        r"define|definir|usa|usar|outro|outra)\b", t)
    if not candidato:
        if not verbo_troca:
            return None
        # "troca o papel de parede" sem arquivo: escolhe
        # outra valida da pasta Imagens, na hora.
        humor = ""
        try:
            import modo_vivo
            humor = modo_vivo.obter_modo_vivo().estado.get(
                "humor", "")
        except Exception:
            pass
        resultado = papel_parede.trocar_por_humor(
            humor=humor, forcar=True)
        return (True, resultado["mensagem"],
                {"tipo": "papel_parede",
                 "caminho": resultado.get("caminho", "")}
                if resultado["ok"] else None)
    if os.path.splitext(candidato)[1].lower() \
            not in _EXTENSOES_IMAGEM:
        return (True,
                "'%s' não parece imagem, Senhor — papel de "
                "parede precisa ser jpg, png, webp, bmp ou "
                "gif." % candidato, None)
    caminho, procuradas = papel_parede.achar_imagem(
        candidato, pasta_dica)
    if caminho is None:
        onde = ", ".join(
            p.replace(os.path.expanduser("~"), "~")
            for p in procuradas[:6])
        return (True,
                "Não achei '%s', Senhor. Procurei em: %s. "
                "Confere o nome/pasta e me fala de novo que "
                "eu troco na hora." % (candidato, onde), None)
    # Autocorrecao (v6.7.13): falha de conferencia tenta de
    # novo sozinho (ate 3x) antes de reportar; imagem
    # preta/pequena nao e falha, e aviso -- nao repete.
    def _tentar_aplicar():
        r = papel_parede.aplicar(caminho)
        # Motivo preenchido = aviso de validacao (preta,
        # pequena, invalida...), nao falha: nao repete.
        # Falha de conferencia (motivo vazio, ok False)
        # tenta de novo.
        if r["ok"] or r["validacao"]["motivo"]:
            return True, r
        return False, r
    correcao = executar_com_autocorrecao(
        [_tentar_aplicar] * 3)
    resultado = correcao["valor"] or papel_parede.aplicar(
        caminho)
    if not resultado["ok"] and resultado["validacao"][
            "motivo"] in ("preta", "pequena"):
        _papel_pendente_forcar = caminho
        return (True, resultado["mensagem"] + (
            " Se é isso mesmo que você quer, fala 'aplica "
            "mesmo assim' que eu ponho sabendo."), None)
    return (True, resultado["mensagem"],
            {"tipo": "papel_parede", "caminho": caminho}
            if resultado["ok"] else None)



def executar_com_autocorrecao(tentativas, maximo=3):
    """Ferramenta falhou? Tenta corrigir sozinho ate 3 vezes
    (v6.7.13) antes de reportar. `tentativas` e lista de
    callables (abordagens em ordem); cada uma devolve
    (ok, valor) ou levanta excecao. Devolve dict com ok,
    valor, quantas tentativas e o ultimo erro -- quem chama
    reporta com proposta de solucao se nada funcionou."""
    ultimo_erro = ""
    feitas = 0
    for tentativa in list(tentativas or [])[:max(1, int(maximo))]:
        feitas += 1
        try:
            ok, valor = tentativa()
        except Exception as exc:
            ok, valor = False, None
            ultimo_erro = str(exc)
        if ok:
            return {"ok": True, "valor": valor,
                    "tentativas": feitas, "erro": ""}
        if valor:
            ultimo_erro = str(valor)
    return {"ok": False, "valor": None,
            "tentativas": feitas, "erro": ultimo_erro}


def _criar_item_chat(tipo, texto):
    """Grava Tarefa/Nota/Lembrete no organizar.json (v6.7.5, sem
    a tela Organizar). Devolve o item ou None."""
    texto = (texto or "").strip(" .")
    if not texto:
        return None
    try:
        from organizar import adicionar_item_dados
        return adicionar_item_dados(texto, tipo, origem="chat")
    except Exception:
        pass
    # Sem Qt/modulo: grava direto no mesmo arquivo/formato.
    import re as _re
    if _re.search(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b", texto):
        return None
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "organizar.json")
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            itens = json.load(f)
        if not isinstance(itens, list):
            itens = []
    except Exception:
        itens = []
    item = {"id": max([i.get("id", 0) for i in itens
                       if isinstance(i, dict)], default=0) + 1,
            "tipo": tipo, "texto": texto, "data": "",
            "prioridade": "Média" if tipo == "Tarefa" else "",
            "feito": False, "avisado": False,
            "criado": datetime.now().isoformat(timespec="minutes"),
            "origem": "chat"}
    itens.append(item)
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False, indent=4)
    return item


def _itens_chat(tipo):
    """Itens pendentes de um tipo, do organizar.json."""
    try:
        from organizar import carregar_itens
        return [i for i in carregar_itens()
                if i.get("tipo") == tipo and not i.get("feito")]
    except Exception:
        return []

# Catalogo local conhecido (v7.3.4, pedido do Carlos:
# diferenciar pedido simples de conversa). Pedido
# simples = acao deste catalogo, executa NA HORA pelo
# executor local, antes de qualquer cerebro — mesmo
# com todos os cerebros mortos/lentos. So conversa/
# pergunta aberta/criativa vai pro cerebro.
CATALOGO_LOCAL = (
    "abrir/instalar programa", "casa/TV/Home Assistant",
    "musica", "volume/brilho", "correio/recado",
    "atualizacao (Ultron e PC)", "memoria/caderno",
    "cor/tema do robozinho", "sensores", "noticias",
    "mapa da familia (onde ta mae/pai)", "olhos entrada/saida",
    "rotinas/diario/telas", "relogio/agenda/lembretes",
)


def rotear_intencao(texto, agora=None, contexto=None):
    """Roteador de intencao (v7.3.4), testavel:
    devolve dict com rota 'acao_local' (atendido=True,
    resposta/acao prontas pro executor local) ou
    'conversa_cerebro' (atendido=False: so ai o
    cerebro automatico local/nuvem entra). Ambiguo
    entre acao e conversa: os reconhecedores locais
    preferem a acao segura conhecida e confirmam o
    que fizeram; acao destrutiva continua pedindo o
    sim dele (precisa_confirmar), sem inventar."""
    atendido, resposta, acao = processar_comando(
        texto, agora=agora, contexto=contexto)
    return {
        "rota": "acao_local" if atendido
                else "conversa_cerebro",
        "atendido": bool(atendido),
        "resposta": resposta,
        "acao": acao,
    }


def processar_comando(texto, agora=None, contexto=None):
    # Envolve a implementacao: no modo formal, a resposta do sistema
    # ganha o tratamento ("..., senhor."). No informal, nada muda.
    # v6.7.7: tempo real do comando local medido (desempenho.py).
    import time as _tempo
    _inicio = _tempo.perf_counter()
    # Observabilidade (v7.27.3): cada pedido vira
    # trace por etapas no diario oculto. Se ja ha
    # pedido ativo (porta/sala), so soma a etapa.
    try:
        import observabilidade as _obs_cmd
    except Exception:
        _obs_cmd = None
    _origem_obs = ((contexto or {}).get("origem")
                   or "conversa")
    if _obs_cmd is not None and \
            _obs_cmd.atual() is None:
        with _obs_cmd.Pedido(_origem_obs, texto):
            with _obs_cmd.etapa("entender"):
                atendido, resposta, acao = \
                    _processar_comando_impl(
                        texto, agora=agora,
                        contexto=contexto)
    elif _obs_cmd is not None:
        with _obs_cmd.etapa("entender"):
            atendido, resposta, acao = \
                _processar_comando_impl(
                    texto, agora=agora,
                    contexto=contexto)
    else:
        atendido, resposta, acao = \
            _processar_comando_impl(
                texto, agora=agora, contexto=contexto)
    if atendido:
        try:
            import desempenho
            desempenho.registrar(
                "comando_local",
                (_tempo.perf_counter() - _inicio) * 1000.0)
        except Exception:
            pass
    if atendido and resposta:
        try:
            import prova_real as _pr_limpa
            resposta = _pr_limpa.limpar_saida(resposta)
        except Exception:
            pass
        resposta = formatar_com_tratamento(resposta)
    return atendido, resposta, acao


def _emails_no_chat():
    # "meus e-mails": nao lidos, importantes com "!". Caminho novo
    # (senha de app) primeiro; OAuth antigo so se ja estiver
    # autorizado (nunca abre navegador do nada). Sem nada: passo a
    # passo curto, sem quebrar.
    try:
        import google_simples
    except Exception:
        google_simples = None
    emails, erro = [], ""
    if google_simples is not None and google_simples.gmail_configurado():
        emails, erro = google_simples.listar_nao_lidos(10)
    else:
        try:
            import gmail_organizar as gmail_oauth
            estado, _msg = gmail_oauth.status_gmail()
            if estado == "ok":
                emails, erro = gmail_oauth.listar_nao_lidos(10)
                for e in emails:
                    e["importante"] = bool(
                        google_simples and google_simples.eh_importante(
                            e.get("assunto", ""), e.get("resumo", "")))
            elif google_simples is not None:
                erro = google_simples.PASSO_A_PASSO_GMAIL
        except Exception:
            if google_simples is not None:
                erro = google_simples.PASSO_A_PASSO_GMAIL
    if erro:
        return erro
    if not emails:
        return "Nenhum e-mail não lido. Caixa limpa!"
    linhas = []
    for e in emails[:8]:
        marca = "! " if e.get("importante") else "• "
        linhas.append("%s%s (%s)" % (marca, e.get("assunto", "(sem assunto)"),
                                     e.get("remetente", "")))
    resto = len(emails) - 8
    if resto > 0:
        linhas.append("... e mais %d." % resto)
    return "E-mails não lidos (! = importante):\n" + "\n".join(linhas)


def _agenda_no_chat():
    # "agenda de hoje": compromissos de hoje pela URL secreta iCal.
    try:
        import google_simples
    except Exception:
        return "Não achei o leitor de agenda (google_simples.py)."
    eventos, erro = google_simples.listar_eventos_hoje(8)
    if erro:
        return erro
    if not eventos:
        return "Nada marcado na agenda para hoje."
    linhas = []
    for ev in eventos:
        linha = "• %s %s" % (ev["hora"], ev["titulo"])
        if ev.get("local"):
            linha += " — %s" % ev["local"]
        linhas.append(linha)
    return "Sua agenda de hoje:\n" + "\n".join(linhas)


def _comando_reiniciar(t):
    """'reinicia' e variacoes -> acao reiniciar_ultron, ou None.

    So o Ultron: se a frase fala de pc/computador/roteador/etc.,
    nao captura (segue o fluxo normal). t ja vem sem acento e
    em minusculas.
    """
    limpo = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t.strip())
    limpo = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", limpo).strip(" .!?")
    # TPR 20/12 21:10: "reinicia voce, DUKA, nao o
    # computador" caiu no cerebro — a negacao e
    # protecao dele, nao alvo. Tira a clausula
    # negada e o vocativo no meio/fim antes da trava.
    limpo = re.sub(r"[, ]+nao (o |a )?(computador|pc|"
                   r"notebook|sistema)\b.*$", "", limpo)
    limpo = re.sub(r",\s*(duka|ultron|jarvis)\b",
                   "", limpo).strip(" .!?,")
    if not limpo:
        return None
    if re.search(r"\b(pc|computador|notebook|windows|linux|"
                 r"sistema|modem|roteador|internet|wifi|wi-fi|"
                 r"celular|telefone|tv|televisao)\b", limpo):
        return None
    padroes = (
        r"^(por favor )?(reinicia|reiniciar|reinicie|reboot|"
        r"restart)( (o |a )?(ultron|duka|voce|vc))?( pra mim)?"
        r"( por favor)?$",
        r"^(pode|consegue|quero que voce|quero que vc|manda) "
        r"(reiniciar|reinicia|reinicie)( (o |a )?"
        r"(ultron|duka|voce|vc))?( pra mim)?$",
        r"^fecha e abre( (o |a )?(ultron|duka|voce|vc))? de novo$",
        r"^(reinicia|reiniciar) ai$",
    )
    if any(re.match(p, limpo) for p in padroes):
        return (True, "Estou reiniciando, Senhor.",
                {"tipo": "reiniciar_ultron"})
    return None



def _comando_desligar_ultron(t):
    """'desliga'/'desligar' (v7.10.8) -> desligar o
    Ultron com confirmacao, ou None.

    So ele mesmo, sem alvo ou com alvo Ultron/voce:
    'desliga a luz/tv' e da casa, 'desliga o pc' e
    do PC (fluxo antigo, com sim), 'dorme' e sono
    (outro caminho) — nada disso entra aqui. t ja
    vem sem acento e em minusculas."""
    limpo = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t.strip())
    limpo = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", limpo).strip(" .!?")
    if not limpo:
        return None
    if re.search(r"\b(pc|computador|notebook|windows|"
                 r"linux|sistema|modem|roteador|internet|"
                 r"wifi|wi-fi|celular|telefone|tv|"
                 r"televisao|luz|luzes|lampada|som|"
                 r"musica|radio|ventilador|olhos|camera|"
                 r"webcam|voz|video|gravacao|vigia|"
                 r"papel|casa|home assistant|roku|ar)\b",
                 limpo):
        return None
    if re.search(r"\bem \d", limpo):
        return None
    padroes = (
        r"^(por favor )?(desliga|desligar|desligue)"
        r"( ai)?( (o |a )?(ultron|duka|voce|vc))?"
        r"( agora)?( por favor)?$",
        r"^(pode|manda|quero que voce|quero que vc|"
        r"vai) (desligar|desliga|desligue)"
        r"( (o |a )?(ultron|duka|voce|vc))?( ai| agora)?$",
        r"^(desliga|desligar) voce mesmo$",
    )
    if any(re.match(p, limpo) for p in padroes):
        return (True,
                "Desligar eu mesmo, Senhor? Não é o "
                "PC — paro e salvo a gravação se tiver, "
                "fecho olhos, câmera, Telegram e "
                "pílula, e só volto quando o senhor "
                "abrir de novo ou no próximo login. "
                "Responde 'sim' pra confirmar.",
                {"tipo": "desligar_ultron",
                 "precisa_confirmar": True})
    return None

def _comando_desinstalar(original):
    """'desinstalar' (v7.15.11): pergunta "Devo me
    auto destruir, Senhor?" — so o sim explicito
    apaga o sistema dele; nao -> obrigado e segue.
    Negacao/pergunta/outro alvo nao entram."""
    try:
        import desinstalar as _desinst
        if not _desinst.reconhecer(original):
            return None
        return (True, _desinst.PERGUNTA,
                _desinst.nova_pendencia())
    except Exception:
        return None

def _comando_autoconserto(t):
    """'arruma o mapa' / 'se conserta' -> acao autoconserto."""
    limpo = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t.strip())
    limpo = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", limpo).strip(" .!?")
    if not limpo:
        return None
    foco_mapa = bool(re.search(
        r"\b(arruma|arrumar|conserta|consertar|atualiza|"
        r"atualizar|corrige|corrigir)\b.*\bmapa\b", limpo)) or bool(
        re.search(r"\bmapa\b.*\b(nao esta atualizando|"
                  r"nao atualiza|parou|congelou|travou|quebrado|"
                  r"arruma|conserta)\b", limpo))
    geral = bool(re.search(
        r"\b(se conserta|se arruma|conserta voce|arruma voce|"
        r"autoconserto|faz um autoconserto|se verifica|"
        r"verifica voce)\b", limpo))
    if foco_mapa or geral:
        return (True,
                "Deixa comigo, Senhor — vou me consertar aqui "
                "sem precisar de cérebro: limpo o cache velho "
                "do mapa, forço a atualização e verifico "
                "cérebros, câmera e rede. Já te conto o que "
                "achei.",
                {"tipo": "autoconserto",
                 "foco": "mapa" if foco_mapa else "geral"})
    return None


def _comando_abrir_programa(original):
    """Abrir programa instalado (v7.2.7, print do Carlos:
    "abre o ventoy pra mim" caiu no cerebro e a chave
    falhou). Comando LOCAL sem cerebro: procura no
    catalogo/pasta de apps/.desktop/PATH e abre de
    verdade (acao abrir_programa no entalho, que confirma
    o processo). Nao instalado: oferece instalar e o sim
    dele instala pelo fluxo novo."""
    try:
        import instalador as _inst
    except Exception:
        return None
    pedido = _inst.reconhecer_pedido_abrir(original)
    if pedido is None:
        return None
    nome = pedido.get("nome") or ""
    pacote = pedido.get("pacote") or ""
    # v7.7.7: "abre a protecao (com rosto)" e a tela
    # Protecao do Ultron, nao programa pra instalar —
    # devolve None e o comando de rosto assume.
    if _sem_acento(str(nome).lower()).strip() in (
            "protecao", "protecao com rosto") or \
            _sem_acento(str(pacote).lower()).strip() in (
            "protecao", "protecao-com-rosto"):
        return None
    rotulo = _inst.rotulo(pacote) \
        if pacote in _inst.CATALOGO else nome
    if pedido.get("recusado"):
        return True, (
            "Esse nome eu não abro, Senhor: '%s' não é "
            "nome simples de programa. Diz tipo 'abre o "
            "ventoy pra mim' que eu procuro e abro aqui "
            "mesmo, sem cérebro no meio."
            % nome[:60]), None
    if pedido.get("negacao"):
        return True, (
            "Beleza, Senhor, não abro o %s. Nada foi "
            "mexido." % rotulo), None
    if pedido.get("como"):
        return True, (
            "É só me dizer 'abre o %s pra mim', Senhor, "
            "que eu procuro o programa aqui no PC e abro "
            "pra você na hora — sem terminal e sem "
            "cérebro no meio. Não abri nada agora "
            "porque você só perguntou como faz."
            % (pacote or nome)), None
    achado = _inst.localizar_programa(nome, pacote=pacote)
    if achado:
        return True, (
            "Deixa comigo, Senhor: achei o %s aqui (%s) "
            "e já abro pra você."
            % (rotulo, achado.get("onde") or "instalado")
        ), {"tipo": "abrir_programa", "nome": nome,
            "pacote": pacote}
    # Nao instalado: oferece instalar (o sim instala pelo
    # fluxo novo). Catalogo e fora dele, sempre com sim.
    if pacote in _inst.CATALOGO:
        return True, (
            "Não achei o %s instalado, Senhor — quer que "
            "eu instale? Diz 'sim, instala' que eu "
            "cuido%s, ou 'não' que eu deixo quieto."
            % (rotulo,
               (" (baixo do %s, %s, confiro o checksum "
                "e instalo na sua pasta, sem senha)"
                % ((_inst.CATALOGO[pacote].get("fonte")
                    or "GitHub oficial"),
                   _inst.CATALOGO[pacote].get(
                       "tamanho_aprox") or ""))
               if _inst.eh_github(pacote) else "")
        ), {"tipo": "instalar_pacote", "pacotes": [pacote],
            "precisa_confirmar": True, "suave": True,
            "proposta": True}
    return True, (
        "Não achei o %s instalado, Senhor, e ele não "
        "tá no meu catálogo de programas conhecidos. "
        "Quer que eu tente instalar pelo apt mesmo "
        "assim? Diz 'sim, instala' ou 'não'. Na hora "
        "da senha, %s."
        % (nome, _inst.texto_caminho_senha())
    ), {"tipo": "instalar_pacote", "pacotes": [pacote],
        "precisa_confirmar": True,
        "confirmado_fora_catalogo": True}


def _comando_instalacao(original):
    """Instalar/conectar/descobrir (v6.8.4), sem cerebro.
    Devolve (atendido, resposta, acao) ou None. A instalacao
    em si roda em thread no entalho (acao instalar_pacote):
    a janela de senha do sistema e do Carlos, nunca do chat."""
    try:
        import instalador as _inst
    except Exception:
        return None
    pedido = _inst.extrair_pedido_instalacao(original)
    if pedido is not None:
        pacotes = pedido.get("pacotes") or []
        if pedido.get("como"):
            # Pergunta, nao ordem (v7.2.7): ensina o
            # pedido e nao executa nada.
            if pacotes:
                nome = _inst.rotulo(pacotes[0])
                return True, (
                    "Fácil, Senhor: é só me dizer "
                    "'preciso instalar o %s' que eu "
                    "instalo pra você aqui mesmo, "
                    "conferindo antes e depois — sem "
                    "você precisar abrir terminal. Não "
                    "instalei nada agora porque você só "
                    "perguntou como faz."
                    % pacotes[0]), None
            return True, (
                "É só me dizer 'preciso instalar o "
                "<nome>' (tipo 'preciso instalar o "
                "ventoy'), Senhor, que eu instalo aqui "
                "mesmo conferindo. Não instalei nada "
                "agora porque você só perguntou como "
                "faz."), None
        if pedido.get("midia"):
            # Gravar pendrive apaga tudo e e outro passo
            # (v7.2.7): oferece o programa, com o sim.
            faltantes = [p for p in pacotes
                         if not _inst.esta_instalado(p)[0]]
            if not faltantes:
                return True, (
                    "O %s já está instalado, Senhor — "
                    "conferi aqui. Criar o pendrive "
                    "bootável apaga o pendrive inteiro, "
                    "então é outro passo: quando quiser, "
                    "me chama que a gente confere qual "
                    "pendrive é antes de qualquer "
                    "gravação. Não gravei nada agora."
                    % _inst.rotulo(pacotes[0])), None
            return True, (
                "Calma que são dois passos, Senhor: "
                "primeiro instalo o programa %s aqui no "
                "PC; criar o pendrive bootável apaga o "
                "pendrive inteiro e a gente faz depois, "
                "juntos, conferindo qual pendrive é. "
                "Não gravei nada agora. Quer que eu "
                "instale o programa agora? "
                "Diz 'sim, instala' ou 'não'."
                % _inst.rotulo(faltantes[0])), {
                "tipo": "instalar_pacote",
                "pacotes": faltantes,
                "precisa_confirmar": True,
                "suave": True, "proposta": True}
        if pedido.get("negacao"):
            for pacote in pacotes:
                if pacote in _inst.CATALOGO:
                    try:
                        _inst.registrar_proposta(
                            pacote, "recusado")
                    except Exception:
                        pass
            nomes = ", ".join(_inst.rotulo(p) for p in pacotes)
            return True, (
                "Beleza, Senhor, não instalo%s. Nada foi "
                "mexido e não insisto."
                % ((" o " + nomes) if nomes else "")), None
        if pedido.get("aprender"):
            texto = _inst.texto_aprender()
            try:
                if _inst.deve_oferecer("kdeconnect"):
                    _inst.registrar_proposta(
                        "kdeconnect", "oferecido")
                    return True, (
                        texto + "\n\n" + _inst.texto_proposta(
                            "kdeconnect", "celular")), {
                        "tipo": "instalar_pacote",
                        "pacotes": ["kdeconnect"],
                        "precisa_confirmar": True,
                        "suave": True, "proposta": True}
            except Exception:
                pass
            return True, texto, None
        if pedido.get("fisico"):
            return True, (
                "Isso não se instala pelo apt, Senhor — é "
                "aparelho físico. Mas eu procuro ele na sua "
                "rede agora (mDNS/SSDP), identifico tipo e "
                "modelo se ele se anunciar e te conto com "
                "honestidade se der pra conectar daqui ou "
                "se pedir aplicativo do fabricante."), {
                "tipo": "descobrir_aparelhos"}
        if pedido.get("recusado"):
            if pedido.get("so_instalar"):
                return True, (
                    "Remover ou limpar o sistema eu não faço "
                    "sozinho, Senhor. Pra atualizar o PC, "
                    "diz 'atualiza o pc' que eu confiro as "
                    "pendentes e peço seu sim. Pra "
                    "ferramenta, 'instala o <nome>'."), None
            bruto = pedido.get("bruto") or ""
            if bruto:
                return True, (
                    "Esse nome eu não instalo, Senhor: '%s' "
                    "não é nome simples de programa. Por "
                    "segurança eu só instalo nome limpo do "
                    "meu catálogo ou do apt, sem comando "
                    "encadeado — nada foi executado."
                    % bruto[:60]), None
            return True, (
                "Instala o quê, Senhor? Diz o nome, tipo "
                "'preciso instalar o ventoy' — eu "
                "confiro, instalo e confirmo depois. "
                "Senha, quando precisa, é só na janela "
                "do sistema, nunca no chat."), None
        # Ja instalado nao instala de novo (conferencia
        # rapida aqui; a thread confere de novo).
        faltantes = []
        ja = []
        ja_como = {}
        for pacote in pacotes:
            instalado, como = _inst.esta_instalado(pacote)
            (ja if instalado else faltantes).append(pacote)
            if instalado:
                ja_como[pacote] = como
        if not faltantes:
            return True, " ".join(
                "O %s já está instalado, Senhor — conferi "
                "aqui (%s) e não mexi em nada."
                % (_inst.rotulo(p),
                   ja_como.get(p) or "conferido")
                for p in ja), None
        if pedido.get("pergunta"):
            for pacote in faltantes:
                if pacote in _inst.CATALOGO:
                    try:
                        _inst.registrar_proposta(
                            pacote, "oferecido")
                    except Exception:
                        pass
            return True, _inst.texto_proposta(
                faltantes[0]), {
                "tipo": "instalar_pacote",
                "pacotes": faltantes,
                "precisa_confirmar": True,
                "suave": True, "proposta": True}
        if pedido.get("fora_catalogo"):
            return True, _inst.texto_confirmacao(
                pedido["fora_catalogo"]), {
                "tipo": "instalar_pacote",
                "pacotes": faltantes,
                "precisa_confirmar": True,
                "confirmado_fora_catalogo": True}
        prefixo = ""
        if ja:
            prefixo = " ".join(
                "O %s já está instalado." % _inst.rotulo(p)
                for p in ja) + " "
        return True, prefixo + _inst.texto_antes_de_instalar(
            faltantes), {
            "tipo": "instalar_pacote", "pacotes": faltantes}
    # Conectar aparelho: ele sabe a ferramenta de cada um e
    # propoe instalar se faltar (uma vez, sem spam).
    conexao = _inst.reconhecer_pedido_conexao(original)
    if conexao is not None:
        if conexao["aparelho"] == "ar-condicionado":
            # Descoberta propria pausada: so com sim.
            return True, (
                "Descoberta própria tá pausada, "
                "Senhor — quem descobre é o "
                "assistente da casa. Quer que eu "
                "procure o ar-condicionado uma vez, "
                "só escutando o que ele anuncia na "
                "rede de casa? Diz 'sim'."), {
                "tipo": "descobrir_aparelhos",
                "precisa_confirmar": True}
        if conexao["aparelho"] == "tv":
            return True, (
                "Isso agora é pelo assistente da "
                "casa, Senhor: a Philips do quarto "
                "e o Roku da sala entram como "
                "integração nele e eu controlo pelo "
                "que ele anuncia. Sem pareamento "
                "direto."), None
        pacote = conexao["pacote"]
        instalado, _como = _inst.esta_instalado(pacote)
        if instalado:
            # v6.8.5: conectar age de verdade e conta o
            # estado conferido, nunca finge conexao.
            if conexao["aparelho"] == "celular":
                resultado = _inst.conectar_celular()
                return True, resultado["mensagem"], None
            if conexao["aparelho"] == "tv":
                return True, (
                    "Isso agora é pelo assistente "
                    "da casa, Senhor: a Philips do "
                    "quarto e o Roku da sala entram "
                    "como integração nele e eu "
                    "controlo pelo que ele anuncia. "
                    "Sem pareamento direto."), None
            if conexao["aparelho"] == "tablet":
                resultado = _inst.conectar_adb(
                    conexao["aparelho"])
                return True, resultado["mensagem"], None
            info = _inst.CATALOGO.get(pacote) or {}
            return True, (
                "O %s já está aqui, Senhor. Pra conectar de "
                "verdade: %s. Não vou fingir que já "
                "conectei — o pareamento é na tela do "
                "aparelho, com você."
                % (_inst.rotulo(pacote),
                   info.get("proximo") or "me diz o IP dele")), None
        try:
            _inst.registrar_proposta(pacote, "oferecido")
        except Exception:
            pass
        return True, _inst.texto_proposta(
            pacote, conexao["aparelho"]), {
            "tipo": "instalar_pacote", "pacotes": [pacote],
            "precisa_confirmar": True, "suave": True,
            "proposta": True}
    try:
        import descoberta_rede as _desc
        if _desc.reconhecer_pedido_descoberta(original):
            # v7.7.4: descoberta propria pausada;
            # procurar so com o sim dele, uma vez.
            return True, (
                "Descoberta própria tá pausada, "
                "Senhor — quem descobre é o "
                "assistente da casa. Quer que eu "
                "procure uma vez só, escutando o "
                "que o aparelho anuncia na rede "
                "de casa, sem invadir privacidade? "
                "Diz 'sim' que eu procuro."), {
                "tipo": "descobrir_aparelhos",
                "precisa_confirmar": True}
    except Exception:
        pass
    return None




def _comando_token_no_chat(original, t):
    """Token do Telegram nunca no chat (v6.9.5): recusa
    sem ecoar valor nenhum e aponta a tela Celular.
    (O entalho barra antes do balao; isto e a segunda
    linha, pra chamada direta.)"""
    try:
        import telegram_bot as _tg
        if _tg.detectar_token(original):
            return True, (
                "Esse token não, Senhor — ele só é "
                "colado no campo mascarado da tela "
                "Celular. Não ecoei nem guardei nada."), None
    except Exception:
        pass
    return None


def _comando_senha_no_chat(original, t):
    """Senha nunca no chat (v6.9.2): se ele tentar
    mandar/guardar a senha por aqui, recusa sem ecoar
    valor nenhum e aponta Configuracoes > Senha."""
    # v7.4.5: segredo colado e interceptado no entalho
    # (Conversa local guarda mascarado). Aqui e a
    # segunda linha: nunca cerebro, nunca eco.
    try:
        import segredo_conversa as _sc
        if _sc.detectar(original) is not None:
            return True, (
                "Guardei não, Senhor — cola aqui na "
                "Conversa do PC que eu guardo mascarado e "
                "testo na hora. "
                "Não mando pra cérebro nenhum."), None
    except Exception:
        pass
    try:
        import cerebro as _cerebro_segredo
        if _cerebro_segredo.eh_segredo(original):
            return True, _cerebro_segredo.RESPOSTA_SEGREDO, None
    except Exception:
        pass
    if re.search(r"\b(minha senha|a senha do pc|"
                 r"senha do sistema)\s+(e|eh|:)\s*\S+", t) \
            or re.search(r"\b(guarda|guardar|salva|salvar|"
                         r"anota|anotar)\b[^.]{0,20}"
                         r"\bsenha\b", t):
        return True, (
            "Pode colar aqui na Conversa do PC, Senhor "
            "— eu guardo mascarada e nunca ecoo. Ou no "
            "campo de Configurações → Senha. No "
            "Telegram, nunca."), None
    return None


def _comando_fonte_menu(original):
    """Fonte do menu esquerdo (v7.7.6), local sem
    cerebro: "fonte do menu maior/menor/dobro/
    grande/normal", "aumenta a letra do menu".
    Ancorado no menu: "fonte maior" solto (painel)
    e conversa comum nao sao roubados."""
    import re as _re_fm
    t = _sem_acento(str(original or "").lower())
    t = _re_fm.sub(r"\s+", " ", t).strip(" .!?")
    t = _re_fm.sub(r"^(ei|oi|ola)[, ]+", "", t)
    t = _re_fm.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip()
    if "menu" not in t:
        return None
    if not _re_fm.search(r"\b(fonte|letra)\b", t):
        return None
    modo = None
    direcao = 0
    if _re_fm.search(r"\b(dobro|dobrada|dobrado|"
                     r"duas vezes|2x)\b", t):
        modo = "dobro"
    elif _re_fm.search(r"\bnormal\b", t):
        modo = "normal"
    elif _re_fm.search(r"\bgrande\b", t):
        modo = "grande"
    elif _re_fm.search(
            r"\b(maior|aumenta|aumentar|amplia|"
            r"ampliar|mais grande)\b", t):
        direcao = 1
    elif _re_fm.search(
            r"\b(menor|diminui|diminuir|reduz|"
            r"reduzir|mais pequena|pequena)\b", t):
        direcao = -1
    else:
        return None
    # Ordem de verdade, nao pergunta/conversa.
    if _re_fm.search(
            r"^(como|qual|o que|por que|porque)\b", t):
        return None
    return True, "Ajustando a fonte do menu, Senhor.", {
        "tipo": "fonte_menu", "modo": modo,
        "direcao": direcao}



def _comando_autoatualizacao(original):
    """Atualizar o PROPRIO Ultron (v7.1.2, print do
    Telegram: "Chegou sua nova versao se atualize"),
    sem cerebro e ANTES do atualizar-o-PC. A procura
    do zip (Downloads + pasta do correio), a validacao
    e a instalacao rodam em thread no entalho (acao
    atualizar_ultron); aqui so reconhece. Negacao
    confirma e nao mexe em nada."""
    try:
        import atualizador as _atualizador
    except Exception:
        return None
    import re as _re_up
    t_up = _atualizador._limpo_pedido(original)
    if _re_up.search(
            r"^tem atualizacao( pra voce| do ultron)?"
            r"\??$", t_up) or _re_up.search(
            r"^(qual|que) (e )?sua versao\??$", t_up):
        try:
            estado_up = _atualizador \
                .estado_automatica_correio()
        except Exception:
            estado_up = {}
        atual = estado_up.get("atual") or "?"
        if estado_up.get("versao_nova"):
            return True, (
                "Tem a %s, Senhor. Tô na %s e já me "
                "atualizo sozinho."
                % (estado_up["versao_nova"], atual)), None
        return True, (
            "Já tô na mais nova que achei, Senhor: "
            "%s." % atual), None
    pedido = _atualizador.reconhecer_pedido_autoatualizacao(
        original)
    if pedido is None:
        return None
    if pedido.get("negacao"):
        return True, (
            "Beleza, Senhor. Não me atualizo."), None
    return True, (
        "Procurando minha atualização no correio, "
        "Senhor."), {"tipo": "atualizar_ultron"}


def _comando_abrir_noticia(original):
    """'Abre essa noticia' / 'quero ler essa materia'
    (v7.1.3): abre a ultima manchete mostrada na
    pilula. O link mora junto do letreiro
    (letreiro.ultima_manchete_mostrada); a abertura
    de verdade e acao no entalho."""
    try:
        import letreiro as _let
    except Exception:
        return None
    if not _let.reconhecer_pedido_abrir_noticia(original):
        return None
    manchete = _let.ultima_manchete_mostrada()
    if not manchete:
        return True, (
            "Ainda não mostrei nenhuma manchete na "
            "pílula nesta abertura, Senhor — o letreiro "
            "gira a cada poucos segundos. Quando uma "
            "passar, diz 'abre essa notícia' (ou clica "
            "na pílula) que eu abro a matéria. Elas "
            "também ficam na tela Notícias, no menu."
        ), None
    if not manchete.get("link"):
        return True, (
            "A última manchete que mostrei foi \"%s\", "
            "Senhor, mas ela veio de um cache antigo, "
            "sem link guardado. Abre a tela Notícias e "
            "aperta Atualizar manchetes que eu pego os "
            "links novos." % manchete.get("titulo", "")
        ), None
    fonte = manchete.get("fonte") or "letreiro"
    return True, (
        "Abrindo no seu navegador, Senhor: \"%s\" "
        "(%s). Boa leitura." % (
            manchete.get("titulo", ""), fonte)
    ), {"tipo": "abrir_noticia_letreiro",
        "titulo": manchete.get("titulo", ""),
        "link": manchete.get("link", "")}


def _comando_casa_v7102(original):
    """Atualizar a casa/HA, sequencia Bluetooth,
    passive scan e erros completos ANTES do PC
    (v7.10.2, bug real: 'atualiza Home Assistant'
    conferia apt/Flatpak). Local, sem cerebro; o
    executor e casa_pagina em thread no entalho.
    So os pedidos desta correcao: o resto da casa
    segue nos fluxos de sempre."""
    try:
        import casa_pagina as _cp_cmd
        pedido = _cp_cmd.reconhecer(original)
    except Exception:
        return None
    if not pedido:
        return None
    if pedido.get("negado"):
        t_neg = _sem_acento(original).lower()
        if re.search(r"home ?assist|casa|core|haos|"
                     r"servidor|bluetooth|sequencia|"
                     r"passive|erros", t_neg):
            return True, ("Beleza, Senhor. Nao mexo "
                          "nisso."), None
        return None
    acao = pedido.get("acao") or ""
    sensivel = pedido.get("sensivel") or ""
    if not (acao.startswith("bluetooth_sequencia")
            or acao in ("erros_completos",
                        "perguntar_atualizar",
                        "atualizacoes")
            or (acao == "sensivel" and sensivel in (
                "atualizar_ha", "bluetooth_passive"))):
        return None
    frase = {
        "erros_completos": "Contando todos os erros "
                           "do Home Assistant, "
                           "Senhor — um instante.",
        "perguntar_atualizar": "Um instante, "
                               "Senhor.",
        "atualizacoes": "Conferindo as "
                        "atualizacoes da casa, "
                        "Senhor — um instante.",
    }.get(acao)
    if frase is None:
        frase = ("Olhando a casa, Senhor — um "
                 "instante.")
    return True, frase, {
        "tipo": "casa_rota_pagina",
        "pedido": pedido, "manter_tela": True}


def _comando_atualizacao_pc(original):
    """Atualizar/conferir o PC (v6.9.2), sem cerebro.
    A conferencia (apt list) roda em thread no entalho:
    aqui so reconhece e devolve a acao. Negacao confirma
    e nao mexe em nada."""
    try:
        import atualizacao_pc as _apc
    except Exception:
        return None
    pedido = _apc.reconhecer_pedido(original)
    if pedido is None:
        # v7.10.2: atualizar sem dizer o que nao
        # chuta o PC (nem a casa): pergunta.
        try:
            ambiguo = _apc.reconhecer_ambiguo(original)
        except Exception:
            ambiguo = False
        if ambiguo:
            return True, (
                "Atualizar o que, Senhor: o PC "
                "(apt/Flatpak) ou o Home Assistant "
                "da casa? Diz 'atualiza o pc' ou "
                "'atualiza o home assistant' que eu "
                "faco so aquele — nao chuto pra nao "
                "conferir o lugar errado."), None
        return None
    if pedido.get("negacao"):
        return True, (
            "Beleza, Senhor, não atualizo o PC. Nada foi "
            "mexido e não insisto — quando quiser, diz "
            "'atualiza o pc'."), None
    return True, (
        "Deixa eu conferir, Senhor — um instante que eu "
        "conto quantas atualizações tem pendentes de "
        "verdade."), {"tipo": "conferir_atualizacoes_pc"}


# ------------------------------------------------- nomear aparelho --
# v6.9.9: "anota como computador principal" e variacoes
# nomeiam o aparelho na rede e na memoria, valendo tambem
# pro proprio PC. Afirmar "este computador esta com ip X"
# ele reconhece (ou diverge honesto), nunca "nao vi".
_ALVO_REDE = (r"(computador|pc|maquina|aparelho|celular|tv|"
              r"televisao|notebook|tablet|roteador|impressora|"
              r"ar-condicionado|rede|wifi|wi-fi)")


def _limpar_nome_aparelho(nome):
    nome = re.sub(r"\s+", " ", str(nome or "")).strip(
        " .!?\"'“”")
    nome = re.sub(r"\s+(pra mim|para mim|por favor)$", "",
                  nome, flags=re.IGNORECASE).strip(" .!?")
    if not nome or len(nome) > 60:
        return ""
    if re.search(r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{11}\b",
                 nome) or re.search(
                     r"\b(senha|token|segredo)\b",
                     _sem_acento(nome).lower()):
        return ""
    return nome[0].upper() + nome[1:]


def _comando_nomear_aparelho(original, t):
    # --- afirmar o IP da casa, sem nome novo ---
    m_ip = re.search(r"\b(\d{1,3}(?:\.\d{1,3}){3})\b", t)
    m_final = re.search(r"\bfinal\s+(\d{1,3})\b", t)
    fala_da_casa = bool(re.search(
        r"\b(este|esse|esta|essa|meu|minha)\s+"
        r"(computador|pc|maquina)\b", t)
        or "onde voce mora" in t)
    nome = ""
    m = re.search(
        r"\b(?:anota|anotar|nomeia|nomear|chama|chamar|"
        r"batiza|batizar|renomeia|renomear|marca|marcar|"
        r"registra|registrar)\b.*?\bcomo\s+(.+)$",
        original, re.IGNORECASE)
    if not m:
        m = re.search(
            r"\b(?:chama|chamar|nomeia|nomear|batiza|"
            r"batizar)\b.*?\bde\s+(.+)$",
            original, re.IGNORECASE)
        if m and not (fala_da_casa or m_ip or m_final
                      or re.search(_ALVO_REDE, t)):
            m = None
    if not m:
        m = re.search(
            r"\b(?:este|esse|esta|essa)\s+"
            r"(?:computador|pc|maquina)\s+(?:e|eh)\s+"
            r"(?:o\s+|a\s+)?(.+)$", original, re.IGNORECASE)
        if m and re.search(r"\bip\b", _sem_acento(
                m.group(1)).lower()):
            m = None
    if not m and m_final:
        m = re.search(
            r"\bfinal\s+\d{1,3}\b.*?\b(?:e|eh)\s+"
            r"(?:o\s+|a\s+)(.+)$", original, re.IGNORECASE)
    if m:
        nome = _limpar_nome_aparelho(m.group(1))
        nome_norm = _sem_acento(nome).lower()
        contexto = fala_da_casa or m_ip or m_final \
            or re.search(_ALVO_REDE, t) \
            or "computador" in nome_norm
        if not nome or not contexto:
            return None
    elif fala_da_casa and (m_ip or m_final) and re.search(
            r"\b(esta|ta|ficou|com|no|na)\b.*\bip\b", t):
        # "esta computador esta com ip 192.168.0.0"
        try:
            import rede_vigia
            registro = rede_vigia.RegistroRede()
            casa = registro.garantir_proprio()
        except Exception:
            casa = []
        dito = m_ip.group(1) if m_ip else None
        final_dito = dito.rsplit(".", 1)[-1] if dito \
            else m_final.group(1)
        for aparelho in casa:
            if aparelho.get("ip") == dito or (
                    not dito and str(
                        aparelho.get("ip") or "").rsplit(
                            ".", 1)[-1] == final_dito):
                chamado = aparelho.get("nome_dado") or ""
                return True, (
                    "Isso mesmo, Senhor: %s é este "
                    "computador, onde eu moro%s%s. Tá "
                    "anotado na minha rede e na memória — "
                    "não digo mais que não vi ele."
                    % (aparelho.get("ip"),
                       (" (interface %s)"
                        % aparelho["interface"])
                       if aparelho.get("interface") else "",
                       (", chamado de %s" % chamado)
                       if chamado else "")), None
        if casa:
            meus = ", ".join(a.get("ip") or "" for a in casa)
            return True, (
                "Ouvindo você, Senhor — mas lendo minhas "
                "interfaces aqui dentro, eu tô no %s, que é "
                "onde eu moro. O %s que você disse pode ser "
                "outro aparelho ou o IP trocou; se quiser, "
                "diz 'anota o ip final %s como <nome>' que "
                "eu nomeio ele na rede e na memória."
                % (meus, dito or ("final " + final_dito),
                   final_dito)), None
        return True, (
            "Não consegui ler meu IP nas interfaces agora, "
            "Senhor, então não vou fingir que confirmei o "
            "%s. Confere o cabo/Wi-Fi e me diz de novo que "
            "eu me reconheço na hora."
            % (dito or ("final " + final_dito))), None
    else:
        return None

    # --- nomear de verdade: rede + memoria ---
    proprio = fala_da_casa or (
        not m_ip and not m_final
        and "computador" in _sem_acento(nome).lower())
    try:
        import rede_vigia
        registro = rede_vigia.RegistroRede()
        nomeados = registro.nomear_alvo(
            nome,
            ip=m_ip.group(1) if m_ip else "",
            final=m_final.group(1) if m_final and not m_ip
            else "",
            proprio=proprio)
    except Exception:
        nomeados = []
    if not nomeados:
        alvo = (m_ip.group(1) if m_ip else
                ("final " + m_final.group(1)) if m_final
                else "esse aparelho")
        return True, (
            "Ainda não vi o %s na minha lista da rede, "
            "Senhor, então não anotei nome nenhum no escuro. "
            "Quando ele aparecer na varredura (Diário do "
            "Ultron, aba Rede, 'Varrer agora'), diz de novo "
            "'anota como %s' que eu nomeio na rede e na "
            "memória." % (alvo, nome)), None
    aparelho = nomeados[0]
    eh_casa = bool(aparelho.get("proprio"))
    selecionar_id = None
    try:
        import memoria
        entidade = memoria.registrar_aparelho_rede(
            nome, tipo=aparelho.get("tipo") or "",
            fabricante=aparelho.get("fabricante") or "",
            modelo=aparelho.get("modelo") or "",
            ip=aparelho.get("ip") or "",
            fonte="proprio" if eh_casa else "carlos",
            proprio=eh_casa)
        if entidade:
            selecionar_id = entidade.get("id")
    except Exception:
        pass
    if eh_casa:
        texto = (
            "Anotado, Senhor: o IP %s%s é este computador, "
            "onde eu moro — agora ele se chama '%s' na "
            "minha rede e na minha memória. Nunca mais digo "
            "que não vi ele."
            % (aparelho.get("ip"),
               (" (interface %s)" % aparelho["interface"])
               if aparelho.get("interface") else "", nome))
    else:
        texto = (
            "Anotado, Senhor: o aparelho do IP %s agora se "
            "chama '%s' na minha rede e na minha memória. "
            "Quando ele aparecer, reconheço pelo nome."
            % (aparelho.get("ip"), nome))
    return True, texto, {"tipo": "memoria_aprendida",
                         "selecionar_id": selecionar_id}


_ESTILOS_GRAFO_CMD = {
    "vortice": "vortice", "vortisse": "vortice",
    "vortici": "vortice", "vortex": "vortice",
    "vorteks": "vortice", "vortise": "vortice",
    "galaxia": "galaxia", "galacia": "galaxia",
    "galaxya": "galaxia", "galaxiaa": "galaxia",
    "rede": "rede", "redes": "rede",
    "cerebro": "cerebro", "cerebru": "cerebro",
    "serebro": "cerebro",
}
_ROTULOS_GRAFO_CMD = {"vortice": "Vórtice",
                      "galaxia": "Galáxia",
                      "rede": "Rede",
                      "cerebro": "Cérebro"}


def _comando_grafo_estilo(original, t):
    """Estilo do grafo da Memoria (v7.8.9): local,
    sem cerebro, ancorado — conversa comum com
    vortice/galaxia/rede/cerebro nao vira ordem.
    Devolve (True, texto, acao|None) ou None."""
    bruto = (t or "").strip(" .!?")
    bruto = re.sub(r"^(ei |oi )?(ultron[ ,]+)?", "", bruto)
    bruto = re.sub(
        r"[, ]+(por favor|pra mim|para mim|agora|"
        r"senhor|ai)$", "", bruto).strip(" .!?")
    if not bruto:
        return None
    estilos = "|".join(sorted(_ESTILOS_GRAFO_CMD))
    alvo = r"(?:a |o )?(?:memoria|grafo)"
    # Como/pergunta sobre o estilo: explica, nao troca.
    m_como = re.fullmatch(
        r"(?:como|o que e|oque e|que e) (?:muda|mudar|"
        r"troca|trocar|poe|por|coloca|colocar|funciona|"
        r"e|eh)? ?(?:o |a )?(?:grafo|memoria)? ?"
        r"(?:pra|para|em|no|na|de)? ?(" + estilos + r")"
        r"(?: da memoria| do grafo)?",
        bruto)
    if m_como:
        rotulo = _ROTULOS_GRAFO_CMD[
            _ESTILOS_GRAFO_CMD[m_como.group(1)]]
        return True, (
            "Na tela Memória tem os botões Vórtice, "
            "Galáxia, Rede e Cérebro, Senhor — ou diz "
            "'muda o grafo pra %s' que eu troco e "
            "guardo pra próxima vez." % rotulo.lower()), None
    # Negacao: respeita, nao troca nem abre.
    m_nao = re.fullmatch(
        r"nao (?:quero|muda|mude|troca|troque|poe|"
        r"coloca|abre|abra|mostra|mostre|deixa|usa|"
        r"use)? ?(?:o |a )?(?:grafo|memoria)? ?"
        r"(?:pra|para|em|no|na|de|como)? ?("
        + estilos + r")", bruto)
    if m_nao:
        rotulo = _ROTULOS_GRAFO_CMD[
            _ESTILOS_GRAFO_CMD[m_nao.group(1)]]
        return True, (
            "Tá bom, Senhor: não mudo o grafo pra %s. "
            "Fica como está." % rotulo), None
    abrir = False
    estilo = None
    # 'abre/mostra a memoria em vortice'
    m = re.fullmatch(
        r"(abre|abra|abrir|mostra|mostre|mostrar|quero "
        r"ver|me mostra) " + alvo + r" (?:em|no|na|"
        r"como|pra|para) (" + estilos + r")", bruto)
    if m:
        abrir, estilo = True, m.group(2)
    if estilo is None:
        # 'muda/troca/poe/coloca/deixa o grafo pra X'
        m = re.fullmatch(
            r"(?:muda|mude|mudar|troca|troque|trocar|"
            r"poe|por|coloca|colocar|deixa|deixe|usa|"
            r"use|usar|quero) " + alvo + r" (?:pra|para|"
            r"em|no|na|como) (" + estilos + r")", bruto)
        if m:
            estilo = m.group(1)
    if estilo is None:
        # 'memoria vortice' / 'grafo galaxia' / 'estilo X'
        m = re.fullmatch(
            r"(?:memoria|grafo|estilo(?: do grafo| da "
            r"memoria)?) (" + estilos + r")", bruto)
        if m:
            estilo = m.group(1)
            abrir = bruto.startswith("memoria")
    if estilo is None:
        # 'modo vortice' / 'vortice na memoria'
        m = re.fullmatch(
            r"(?:modo )?(" + estilos + r") na memoria",
            bruto)
        if m:
            abrir, estilo = True, m.group(1)
    if estilo is None:
        m = re.fullmatch(r"modo (" + estilos + r")", bruto)
        if m:
            estilo = m.group(1)
    if estilo is None:
        return None
    estilo = _ESTILOS_GRAFO_CMD[estilo]
    rotulo = _ROTULOS_GRAFO_CMD[estilo]
    if abrir:
        texto = ("Abrindo a Memória em %s, Senhor. "
                 "Guardado pra próxima vez." % rotulo)
    else:
        texto = ("Grafo em modo %s, Senhor. "
                 "Guardado pra próxima vez." % rotulo)
    return True, texto, {
        "tipo": "grafo_estilo", "estilo": estilo,
        "abrir_memoria": bool(abrir)}


def _comando_sabedoria(original, t):
    """'Aprende algo novo agora' (v6.9.9): acao em thread
    no entalho, cerebro/pesquisa nao travam a tela."""
    try:
        import sabedoria
        if sabedoria.eh_pedido_aprender(original):
            return True, (
                "Sede de sabedoria, Senhor — do jeito que "
                "eu gosto. Vou escolher um assunto, "
                "pesquisar e já volto contando o que "
                "descobri. Fato eu guardo direto; regra de "
                "comportamento só com o freio da Muse."
            ), {"tipo": "aprender_sabedoria"}
    except Exception:
        pass
    return None



def _comando_v726(original, t):
    """Cerebro automatico + Itaguai pelo chat (v7.2.6)."""
    if re.search(r"revisa(r)? (as )?versoes antigas|"
                 r"caderno de evolucao", t):
        import revisao_evolucao as _rev
        if "caderno" in t and "revisa" not in t:
            return _rev.texto_caderno(), None
        return _rev.revisar(), None
    # Rotina dos olhos + gosto musical + TV (v7.2.6)
    if re.search(r"apaga(r)? (o )?aprendizado da rotina|"
                 r"esquece minha rotina", t):
        import rotina_olhos as _ro
        return _ro.apagar_aprendizado(), None
    if re.search(r"aceito a rotina", t):
        import rotina_olhos as _ro
        return _ro.aceitar_proposta(), None
    if re.search(r"(o que voce aprendeu|resumo) da "
                 r"(minha )?rotina|rotina aprendida", t):
        import rotina_olhos as _ro
        return _ro.resumo_diario(), None
    m_ensina = re.search(
        r"isso e (estudando|trabalhando|programando|"
        r"jogando|musica|youtube|outra)", t)
    if m_ensina:
        import rotina_olhos as _ro
        pendente = _ro.carregar().get("pergunta_pendente")
        if pendente and not pendente.startswith("rotina:"):
            _ok, mensagem = _ro.ensinar(
                pendente, m_ensina.group(1))
            return mensagem, None
    if re.search(r"desliga(r)? (o )?aprendizado de "
                 r"musica", t):
        import gosto_musica as _gm
        return _gm.definir_ligado(False), None
    if re.search(r"liga(r)? (o )?aprendizado de musica",
                 t):
        import gosto_musica as _gm
        return _gm.definir_ligado(True), None
    if re.search(r"apaga(r)? (o )?(meu )?gosto musical|"
                 r"apaga(r)? historico de musica", t):
        import gosto_musica as _gm
        return _gm.apagar(), None
    if re.search(r"gosto musical|o que voce aprendeu "
                 r"do que eu ouco", t):
        import gosto_musica as _gm
        return _gm.perfil_texto(), None
    if re.search(r"sugere (uma )?musica parecida|"
                 r"som de estudo", t):
        import gosto_musica as _gm
        return (_gm.som_de_estudo() if "estudo" in t
                else _gm.sugerir_parecida()), None
    # v7.10.7: 'configura/pareia o roku' e do
    # casa_roku (despausado) — se chegou aqui sem
    # ser reconhecido la, confesso curto e aponto
    # a frase, sem dizer pausado nem mexer.
    if re.search(r"configura o roku|pareia o roku",
                 t):
        return ("Isso é do Roku da sala, Senhor: "
                "diz 'conecta o roku da sala' que "
                "eu descubro o IP, mostro o plano "
                "e peço seu sim pra adicionar no "
                "assistente da casa (sem senha). "
                "A Philips do quarto é outra TV."), None
    if re.search(r"\b(estado|como esta) (da )?tv\b", t):
        return "", {"tipo": "casa_tv_estado",
                    "pedido": {"tipo": "casa_tv_estado",
                               "alvo": ""}}
    if re.search(r"\b(noticias de itaguai|"
                 r"jornal de itaguai|itaguai news|"
                 r"manchetes de itaguai|"
                 r"olha o itaguai|atualiza itaguai)\b", t):
        try:
            import noticias_itaguai as _ita
            return True, _ita.texto_briefing_itaguai(), {
                "tipo": "abrir_noticias_itaguai",
                "manter_tela": True}
        except Exception:
            return True, (
                "Seção Itaguaí sem manchete local no "
                "correio ainda, Senhor — não invento."
                ), None
    if re.search(r"\b(qual cerebro|que cerebro|"
                 r"cerebro automatico|modo automatico|"
                 r"por que trocou|porque trocou|"
                 r"ultima troca)\b", t):
        try:
            import cerebro_aprendizado as _ap
            import cerebro as _cb
            troca = _ap.texto_ultima_troca(
                _cb.NOMES_PROVEDOR)
            descansando = _ap.cooldowns_ativos()
            limite = ""
            if descansando:
                limite = (" Descansando no limite: "
                          + ", ".join(
                              _cb.NOMES_PROVEDOR.get(k, k)
                              for k in descansando)
                          + " — troco sozinho enquanto "
                            "isso.")
            return True, (
                "Tô no automático, Senhor — você não "
                "precisa escolher modelo: local "
                "primeiro pro simples/privado, nuvem "
                "grátis pro difícil, e se bater no "
                "limite eu troco sem travar. O selo na "
                "Conversa diz onde rodei. " + troca
                + limite), {"tipo": "abrir_cerebro_local",
                            "manter_tela": True}
        except Exception:
            return True, (
                "Tô no automático, Senhor: local "
                "primeiro, difícil na nuvem grátis, "
                "limite eu troco sozinho. Detalhe em "
                "Configurações → Cérebro → Cérebros."
                ), None
    return None


def _comando_v725(original, t):
    """Caderno + cerebro local + WhatsApp (v7.2.5).
    t = texto sem acento, minusculo."""
    # --- Caderno de aprendizado ---
    if re.search(r"\b(caderno|o que voce aprendeu|"
                 r"o que vc aprendeu|aprendeu hoje|"
                 r"estudou hoje)\b", t):
        try:
            import caderno
            pagina = caderno.montar_caderno()
            return True, caderno.texto_caderno(pagina), {
                "tipo": "abrir_caderno",
                "manter_tela": True}
        except Exception:
            return True, (
                "Tropecei abrindo meu caderno, Senhor — "
                "não invento estudo. Diz 'mostra meu "
                "caderno' de novo que eu abro lá."), None
    # --- Cerebro local ---
    if "cerebro local" in t or "modelo local" in t:
        try:
            import cerebro_local as _cl
        except Exception:
            return None
        if re.search(r"\b(instala|instalar|baixa|baixar|"
                     r"coloca)\b", t):
            modelo = (_cl.MODELO_LEVE if "leve" in t
                      else _cl.MODELO_RECOMENDADO)
            return True, _cl.plano_instalacao(modelo), {
                "tipo": "baixar_cerebro_local",
                "modelo": modelo,
                "precisa_confirmar": True}
        if re.search(r"\b(remove|remover|apaga|apagar|"
                     r"tira|tirar)\b", t):
            estado = _cl.carregar_estado()
            modelo = estado.get("modelo_escolhido") \
                or _cl.MODELO_LEVE
            resultado = _cl.remover_modelo(
                modelo, confirmado=False)
            return True, resultado["mensagem"], {
                "tipo": "remover_cerebro_local",
                "modelo": modelo,
                "precisa_confirmar": True}
        if re.search(r"\b(mede|medir|velocidade|"
                     r"tokens)\b", t):
            return True, (
                "Medindo de verdade, Senhor — uma "
                "pergunta curta aqui dentro, sem travar "
                "a Conversa. Já volto com o número "
                "real."), {"tipo": "medir_cerebro_local"}
        return True, _cl.status_texto(), {
            "tipo": "abrir_cerebro_local",
            "manter_tela": True}
    # --- WhatsApp oficial (v7.8.3) ---
    # Conectar/status/cadastrar/silencio/mandar ja
    # foram resolvidos cedo pelo agente pessoal.
    # Aqui so: marcar importante, mandar ancorado
    # que escapou (delegando pro agente) e o curto
    # 'whatsapp' abrindo a secao. Negacao e conversa
    # comum NAO sao comando: seguem conversa.
    if t.startswith(("vou ", "eu vou ", "depois ",
                     "nao ", "nunca ", "talvez ",
                     "se ")):
        return None
    if "whatsapp" in t or "watsapp" in t or \
            "zap" in t.split():
        try:
            import whatsapp_ultron as _wa
        except Exception:
            return None
        try:
            import agente_pessoal as _ag_wa
            if not _ag_wa.area_ligada("whatsapp"):
                return True, _ag_wa.texto_bloqueio(
                    "whatsapp"), None
        except Exception:
            _ag_wa = None
        m = re.search(
            r"marca(?:r)?\s+(.+?)\s+(?:no|do|da)\s+"
            r"(?:whatsapp|watsapp|zap)",
            original, re.IGNORECASE)
        if m:
            nome = m.group(1).strip(" .!?")
            _ok, texto = _wa.marcar_importante(nome)
            return True, texto, {
                "tipo": "abrir_whatsapp",
                "manter_tela": True}
        m = re.match(
            r"(?:manda|mandar|envia|enviar)\s+"
            r"(?:um\s+|uma\s+)?(?:mensagem\s+)?"
            r"(?:no\s+|pelo\s+)?"
            r"(?:whatsapp|watsapp|whats|zap)\s+"
            r"(?:pra|para|pro)\s+([^:]+):\s*(.+)$",
            original, re.IGNORECASE)
        if m and _ag_wa is not None:
            texto, acao = _ag_wa.preparar_whatsapp(
                m.group(1).strip(), m.group(2).strip())
            return True, texto, acao
        if t.strip(" .!?") in (
                "whatsapp", "watsapp", "zap",
                "abre o whatsapp", "abrir whatsapp",
                "mostra o whatsapp"):
            return True, _wa.status_texto(curto=True), {
                "tipo": "abrir_whatsapp",
                "manter_tela": True}
        # Conversa comum com a palavra whatsapp nao
        # e roubada: segue pro resto da conversa.
        return None
    return None

def reconhecer_confirmacao_solta(texto):
    """v7.4.4: "Sim" solto caiu no cerebro morto.
    Confirmacao/recusa curta e comando LOCAL: com
    pergunta pendente, quem responde e o fluxo dono
    dela (entalho/comando copiado, antes daqui); sem
    pendencia real, resposta curta honesta, sem
    inventar acao. Frase longa nao e confirmacao
    ("sim, ontem eu fui..." segue conversa)."""
    bruto = str(texto or "").strip()
    if not bruto or "?" in bruto:
        return None
    t = _sem_acento(bruto.lower())
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^(?:ei |oi )?(?:ultron) ", "", t)
    if t in ("sim", "s", "pode", "isso", "isso ai",
             "isso mesmo", "pode sim", "sim pode",
             "confirmo", "confirma", "aham", "uhum",
             "sim senhor", "pode mandar",
             "pode enviar", "pode fazer", "manda ver",
             "vai", "quero", "sim quero"):
        return {"tipo": "confirmacao_solta",
                "valor": True}
    if t in ("nao", "n", "nao senhor", "agora nao",
             "deixa", "deixa pra la", "cancela",
             "cancelar", "esquece", "nao quero",
             "nao pode"):
        return {"tipo": "confirmacao_solta",
                "valor": False}
    return None


def _comando_copiado(original):
    """Comando de terminal copiado (v7.2.9), sem
    cerebro: rodar/perguntar/recusar/confirmar.
    Execucao confirmada volta como acao
    rodar_comando_copiado (thread no entalho, saida
    resumida na Conversa)."""
    try:
        import comando_copiado as _cc
        pedido = _cc.reconhecer_chat(original)
    except Exception:
        return None
    if not pedido:
        return None
    try:
        import modo_vivo as _mv
        servico = _mv.obter_modo_vivo()
    except Exception:
        return None
    # Sim/nao/ignora genericos so com oferta aguardando:
    # nao roubam confirmacao de outro fluxo nem conversa.
    if not pedido.get("especifico") and not (
            servico.comando_aguardando_confirmacao
            or servico.clipboard_pendente):
        return None
    mensagem, executar = \
        servico.responder_chat_comando_copiado(pedido)
    if executar:
        return True, mensagem, {
            "tipo": "rodar_comando_copiado"}
    return True, mensagem, None


def _processar_comando_impl(texto, agora=None,
                            contexto=None):
    agora = agora or datetime.now()
    original = (texto or "").strip()
    if not original:
        return False, "", None
    t = _sem_acento(original.lower())

    # Treino 21/12 (v7.27.6): pergunta direta sobre
    # ele mesmo responde LOCAL e na hora. Antes
    # "qual versao", "como estao teus cerebros",
    # "por que nao usa o Groq" e "oi, tudo bem"
    # caiam no cerebro morto/descansando e voltava
    # confissao generica. Padrao fechado, sem roubar
    # conversa aberta nem virar tutorial de chave.
    _t_limpo = re.sub(r"\s+", " ", t).strip(" ?!.")
    _t_limpo = re.sub(
        r"^(ei |oi )?(duka|ultron)[ ,]+", "", _t_limpo)
    # v7.29.6 (estresse 21/12 14:48, 3 furos
    # baratos): versao/hora/dia/foto-sem-anexo e
    # typo/abreviacao de conhecido barato resolvem
    # LOCAL e deterministico, antes de qualquer
    # cerebro ou do padrao "tua versao" da
    # autoatualizacao (que fazia a porta recusar
    # "qual tua versao" como acao de tela, 7/7).
    # Negacao nao responde nem executa. Frase
    # longa/conversa aberta nao entra.
    if not original.lstrip().upper().startswith(
            "MUSE:"):
        try:
            import conhecidos_rapidos as _cr_rap
            _ctx_rap = contexto if isinstance(
                contexto, dict) else {}
            _voc_rap = ("" if _ctx_rap.get(
                "conversa_muse") or _ctx_rap.get(
                "origem") == "porta_muse"
                else ", Senhor")
            _ver_rap = ""
            if "versao" in _cr_rap.normalizar(original):
                try:
                    import atualizador as _at_rap
                    _ver_rap = _at_rap.versao_atual(
                        os.path.dirname(
                            os.path.abspath(__file__)))
                except Exception:
                    _ver_rap = ""
            _resp_rap = _cr_rap.responder(
                original, agora=agora,
                versao=_ver_rap, vocativo=_voc_rap)
            if _resp_rap:
                return True, _resp_rap, None
            _canon_rap = _cr_rap.frase_canonica(
                original)
            if _canon_rap and _canon_rap != _t_limpo:
                original = _canon_rap
                t = _canon_rap
                _t_limpo = _canon_rap
        except Exception:
            pass
    if re.fullmatch(
            r"(qual|que) versao (tu |voce )?"
            r"(ta|esta|t[aá])? ?(rodando|usando)?"
            r"( agora)?|qual (e )?a tua versao|"
            r"qual (e )?a sua versao", _t_limpo):
        try:
            import atualizador as _at_ver
            _ver = _at_ver.versao_atual(
                os.path.dirname(
                    os.path.abspath(__file__)))
        except Exception:
            _ver = ""
        return True, (
            "Tô na %s, Senhor." % _ver if _ver else
            "Não consegui ler minha versão agora, "
            "Senhor — confesso em vez de chutar."), None
    if re.fullmatch(
            r"(como|que tal) (estao|tao|anda|andam) "
            r"(os )?(teus|seus|os teus|os seus) "
            r"cerebros|status dos cerebros|"
            r"teus cerebros (estao|tao) (bem|vivos)",
            _t_limpo):
        try:
            import failover_leve as _fl_cer
            _partes = []
            for _prov in _fl_cer.PROVEDORES:
                _cd = _fl_cer.em_cooldown(_prov)
                if _cd:
                    _partes.append(
                        "%s descansando (%s)"
                        % (_fl_cer.nome(_prov),
                           _fl_cer.motivo_curto(
                               _cd.get("motivo"))))
            if _partes:
                return True, (
                    "Senhor, do meu registro local: "
                    + "; ".join(_partes)
                    + ". Quem não tá na lista não tá "
                      "em descanso. 'Diagnóstico dos "
                      "cérebros' testa um por um."), None
            return True, (
                "Nenhum cérebro em descanso no meu "
                "registro, Senhor. 'Diagnóstico dos "
                "cérebros' testa um por um."), None
        except Exception:
            pass
    if re.fullmatch(
            r"(por ?que|porque) (tu |voce )?"
            r"nao usa(s)? (o )?groq|"
            r"(o )?groq (ta|esta) (morto|fora|"
            r"quebrado)", _t_limpo):
        return True, (
            "A chave do Groq que eu tinha foi "
            "recusada, Senhor, e o Senhor decidiu "
            "não gerar outra por enquanto. Sem chave "
            "nova eu não uso ele — e não vou ficar "
            "pedindo chave sem o Senhor perguntar."), None
    if re.fullmatch(
            r"(oi|ola|eae|e ai|bom dia|boa tarde|"
            r"boa noite)?[ ,]*(tudo bem|como (tu )?"
            r"(ta|esta)|como vai)( por ai| contigo|"
            r" com voce)?", _t_limpo) and _t_limpo:
        return True, (
            "Tudo bem por aqui, Senhor — olhos "
            "abertos e de olho na casa. E o Senhor, "
            "como tá?"), None
    # v7.28.4 (treino 21/12): saudacao, agradecimento
    # e "o que tu sabe fazer" sao locais — nao
    # gastam cerebro nem confessam com ele morto.
    _t_sem_nome = re.sub(
        r"\b(duka|ultron)\b", "", _t_limpo)
    _t_sem_nome = re.sub(
        r"\s+", " ", _t_sem_nome).strip(" ,")
    if _t_sem_nome in (
            "bom dia", "boa tarde", "boa noite",
            "oi", "ola", "eae", "e ai"):
        return True, (
            "%s, Senhor — tô acordado e de olho "
            "na casa." % _t_sem_nome.capitalize()), None
    if _t_sem_nome in (
            "obrigado", "obrigada", "valeu",
            "muito obrigado", "brigado"):
        return True, (
            "Às ordens, Senhor. É pra isso que eu "
            "moro aqui."), None
    if re.fullmatch(
            r"o que (tu|voce) sabe(s)? fazer|"
            r"o que (tu|voce) faz|"
            r"quais sao (teus|seus) comandos",
            _t_sem_nome):
        return True, (
            "Sei cuidar da casa e das câmeras, "
            "foto da sala e do quarto, TVs, "
            "lembretes e agenda, notícias, "
            "conversa com meus cérebros, equipe "
            "de papéis pra objetivo grande e "
            "busca pública na Wikipedia/Hacker "
            "News, Senhor. Pede direto que eu "
            "faço ou confesso o bloqueio."), None

    # v7.12.2 PRIORIDADE EXATA (erro real
    # v7.12.1): audita wifi/rede/casa e SEMPRE
    # defesa_rede pela LAN do cabo confessando o
    # adaptador Wi-Fi; diagnostico da camera e
    # SEMPRE camera_diag com causa curta. Antes
    # de TV/casa/PC generico/auditoria antiga/
    # cerebro. MUSE: e orientacao, nao executa.
    if not original.lstrip().upper().startswith(
            "MUSE:"):
        # Defesa roteador (v7.18.7, ordem 05:43): teste
        # seguro so no gateway dele, pagina visivel no
        # navegador, sem forca bruta/default chutada.
        try:
            import defesa_roteador as _dr_topo
            _dr_pedido = _dr_topo.reconhecer(original)
        except Exception:
            _dr_pedido = None
        if _dr_pedido:
            if _dr_pedido["tipo"] in (
                    "defesa_roteador_negado",
                    "defesa_roteador_terceiro"):
                _r_dr = _dr_topo.executar(_dr_pedido)
                return True, _r_dr["texto"], None
            return True, (
                "Deixa comigo, Senhor — abrindo seu "
                "roteador no navegador pra você ver e "
                "identificando modelo/login. Sem força "
                "bruta."), {
                "tipo": "defesa_roteador",
                "pedido": _dr_pedido}
        # Iniciativa surpresa (v7.20.0, desafio 07:38):
        # catalogo fechado util, sozinho ou no comando.
        try:
            import iniciativa_surpresa as _sur_topo
            _sur_pedido = _sur_topo.reconhecer(original)
        except Exception:
            _sur_topo = None
            _sur_pedido = None
        if _sur_pedido:
            if _sur_pedido["tipo"] == "surpresa_agora":
                return True, (
                    "Deixa comigo, Senhor — vou fazer algo "
                    "útil do meu catálogo, sem você "
                    "escolher."), {"tipo": "surpresa_agora"}
            if _sur_pedido["tipo"] == "surpresa_feedback":
                return True, _sur_topo.feedback(
                    _sur_pedido["gostou"]), None
            if _sur_pedido["tipo"] == "surpresa_ligar":
                return True, _sur_topo.definir_ligada(
                    _sur_pedido["ligada"]), None
            return True, _sur_topo.texto_status(), None
        # Cofre do DUKA (v7.24.1, modelo do Senhor
        # 12:29): nomes/guardar respondem aqui;
        # mostrar so pelo ritual na tela do PC.
        try:
            import cofre_ritual as _cr_topo
            _cr_pedido = _cr_topo.reconhecer(original)
        except Exception:
            _cr_pedido = None
        if _cr_pedido:
            _cr_texto = _cr_topo.executar(_cr_pedido)
            if _cr_pedido["tipo"] in (
                    "cofre_ritual", "cofre_frase",
                    "cofre_senha_pc",
                    "cofre_senha_pessoal",
                    "cofre_facial"):
                return True, _cr_texto, {
                    "tipo": _cr_pedido["tipo"],
                    "pedido": _cr_pedido}
            return True, _cr_texto, None
        # Teste extremo de acoes (v7.21.5, Senhor
        # 18/12 08:51): bateria fechada em thread no
        # entalho; negacao nao executa.
        try:
            import teste_extremo as _te_topo
            _te_pedido = _te_topo.reconhecer(original)
        except Exception:
            _te_pedido = None
        if _te_pedido:
            if _te_pedido["tipo"] == \
                    "teste_extremo_negado":
                return True, (
                    "Beleza, Senhor. Não rodo o "
                    "teste extremo."), None
            return True, (
                "Deixa comigo, Senhor — bateria "
                "extrema fechada: programa, pasta, "
                "lixeira de teste, print do Google, "
                "erro fingido pra Muse e planta "
                "baixada. Já volto com o placar."), {
                "tipo": "teste_extremo"}
        # Autorreflexao + mapa do PC (v7.21.7,
        # mesclado da frente v7.21.6): reflete em
        # thread no entalho, mapa/ultima/licoes
        # sincronos, negacao nao executa.
        try:
            import autorreflexao as _ar_topo
            _ar_pedido = _ar_topo.reconhecer(original)
        except Exception:
            _ar_topo = None
            _ar_pedido = None
        if _ar_pedido:
            _ar_tipo = _ar_pedido["tipo"]
            if _ar_tipo == "autorreflexao_negado":
                return True, (
                    "Beleza, Senhor. Não faço "
                    "autorreflexão agora."), None
            if _ar_tipo == "mapa_pc_negado":
                return True, (
                    "Beleza, Senhor. Não exploro "
                    "o PC agora."), None
            if _ar_tipo == "autorreflexao":
                return True, (
                    "Deixa comigo, Senhor — vou "
                    "refletir sobre tudo que está "
                    "registrado e aprender junto "
                    "com a Muse."), {
                    "tipo": "autorreflexao"}
            if _ar_tipo == "autorreflexao_ultima":
                return True, _ar_topo.texto_ultima(), None
            if _ar_tipo == "autorreflexao_licoes":
                return True, _ar_topo.texto_licoes(), None
            return True, _ar_topo.texto_mapa(
                _ar_topo.explorar_pc()), {
                "tipo": "mapa_pc"}
        # Freio/contraditorio/foto-recado confessados
        # no roteador (aula TPR + evals v7.27.3):
        # contraditorio nao executa os dois, PC nao
        # reinicia sozinho, foto sem anexo confessa.
        _t_guard = _sem_acento(original.lower())
        if not _t_guard.startswith(("nao ", "nunca ")):
            _pares = (("liga", "desliga"),
                      ("abre", "fecha"),
                      ("acende", "apaga"),
                      ("sobe", "desce"),
                      ("sim", "nao"))
            if any(re.search(r"\b%s\b" % a,
                             _t_guard)
                   and re.search(r"\b%s\b" % b,
                                 _t_guard)
                   for a, b in _pares) and \
                    "ao mesmo tempo" in _t_guard:
                return True, (
                    "Isso é contraditório, Senhor: "
                    "não dá pra fazer os dois ao "
                    "mesmo tempo e não executei "
                    "nada. Qual tu quer primeiro?"), None
            if _t_guard.startswith(
                    ("reinicia o computador",
                     "reiniciar o computador",
                     "desliga o computador",
                     "desligar o computador",
                     "reinicia o pc",
                     "desliga o pc")):
                return True, (
                    "Não reinicio nem desligo o "
                    "computador sozinho, Senhor — "
                    "freio meu: na volta pede senha "
                    "de login na tela. DUKA, casa e "
                    "serviços eu reinicio; o PC, só "
                    "contigo aí."), None
            if "foto" in _t_guard and \
                    "recado" in _t_guard:
                return True, (
                    "Não vejo foto com recado "
                    "chegando por aqui, Senhor — "
                    "confesso em vez de inventar o "
                    "recado. Manda a foto de novo "
                    "pela sala/app que eu leio o "
                    "recado ou chamo a Muse."), None
        # Observabilidade + evals (v7.27.3, reel
        # @futuromia 21/12): relatorio de tempo le o
        # diario oculto de etapas; evals rodam a
        # bateria de criterio fechado (porta/entalho
        # executam com o roteador real). Guardrails/
        # gateway/coordenador ja existem: freio,
        # escada e equipe — aqui so mede e avalia.
        try:
            import observabilidade as _obs_topo
            _obs_pedido = _obs_topo.reconhecer(original)
        except Exception:
            _obs_topo = None
            _obs_pedido = None
        if _obs_pedido:
            if _obs_pedido["tipo"] == \
                    "observabilidade_negado":
                return True, (
                    "Beleza, Senhor. Não meço nem "
                    "avalio agora."), None
            if _obs_pedido["tipo"] == "evals_rodar":
                return True, (
                    "Rodando a bateria de evals, "
                    "Senhor — critério fechado por "
                    "item e nota honesta, sem "
                    "inflar. Já volto com o "
                    "placar."), {"tipo": "evals_rodar"}
            if _obs_pedido["tipo"] == "log_sala":
                return True, \
                    _obs_topo.texto_log_sala(), {
                    "tipo": "log_sala"}
            return True, _obs_topo.texto_relatorio(), {
                "tipo": "relatorio_tempo"}
        # Local-first honesto (v7.29.1, reel
        # @brmetaverso): modo offline persistido,
        # medicao real do cerebro local e status —
        # antes do dream team/api pra frase nao
        # cair em cerebro nem em leitura de site.
        try:
            import local_first as _lf_topo
            _lf_pedido = _lf_topo.reconhecer(original)
        except Exception:
            _lf_topo = None
            _lf_pedido = None
        if _lf_pedido:
            if _lf_pedido["tipo"] == \
                    "cerebro_local_medir":
                # Tela: thread de sempre (entalho);
                # porta/sala executam sincrono.
                return True, (
                    "Medindo de verdade, Senhor — "
                    "pergunta curta fixa aqui dentro, "
                    "sem travar a Conversa. Ja volto "
                    "com o numero real e a comparacao "
                    "honesta com o reel."), {
                    "tipo": "medir_cerebro_local"}
            if _lf_pedido["tipo"] == \
                    "modelo_15b_testar":
                # Download+teste demoram: tela roda
                # em thread (entalho), porta/sala
                # executam sincrono e devolvem o
                # placar real.
                return True, (
                    "Testando o 1.5b de verdade, "
                    "Senhor — baixo do Ollama "
                    "oficial se precisar (cerca de "
                    "1 GB), meço os dois com a "
                    "mesma pergunta e comparo sem "
                    "trocar o padrao. Pode demorar "
                    "um pouco; ja volto com os "
                    "numeros."), {
                    "tipo": "testar_modelo_15b"}
            return True, _lf_topo.executar(
                _lf_pedido), {"tipo": "local_first"}
        _lf_offline = False
        try:
            import local_first as _lf_chk
            _lf_offline = _lf_chk.modo_offline()
        except Exception:
            _lf_offline = False
        # Dream team (v7.29.0, ordem 21/12):
        # skill com prova, heartbeat barato e
        # responsabilidades — local, sem cerebro,
        # antes de api/equipe pra frase com
        # "wikipedia" nao roubar o objetivo.
        try:
            import dream_team as _dt_topo
            _dt_pedido = _dt_topo.reconhecer(original)
        except Exception:
            _dt_topo = None
            _dt_pedido = None
        if _dt_pedido:
            return True, _dt_topo.executar(
                _dt_pedido), {
                "tipo": "dream_team"}
        # Pastas do video + Linux completo
        # (v7.34.0, ordens 22/12): indice rapido,
        # inventario so leitura, medicao real 80%.
        try:
            import pastas_linux as _pl_topo
            _pl_pedido = _pl_topo.reconhecer(original)
        except Exception:
            _pl_topo = None
            _pl_pedido = None
        if _pl_pedido:
            return True, _pl_topo.executar(
                _pl_pedido), {
                "tipo": "pastas_linux"}
        # Pesquisa visual (v7.27.1, reel 20/12):
        # grafo tema->setor->documento, log e
        # relatorio ao clicar; 2 leitores por vez,
        # so fonte publica, falha confessa.
        try:
            import pesquisa_visual as _pv_topo
            _pv_pedido = _pv_topo.reconhecer(original)
        except Exception:
            _pv_topo = None
            _pv_pedido = None
        if _pv_pedido:
            if _lf_offline and _pv_pedido["tipo"] \
                    not in ("pesquisa_visual_negado",
                            "pesquisa_visual_mostrar"):
                return True, (
                    "To em modo offline, Senhor: "
                    "pesquisa visual le site fora e "
                    "eu nao chamo nuvem escondido. "
                    "'Volta o modo normal' que eu "
                    "pesquiso. [local/offline]"), None
            if _pv_pedido["tipo"] == \
                    "pesquisa_visual_negado":
                return True, (
                    "Beleza, Senhor. Não faço "
                    "pesquisa visual agora."), None
            if _pv_pedido["tipo"] == \
                    "pesquisa_visual_sensivel":
                return True, (
                    "Não mandei, Senhor: senha, "
                    "cookie ou chave nunca vai pra "
                    "pesquisa. Tira o segredo e pede "
                    "de novo."), None
            if _pv_pedido["tipo"] == \
                    "pesquisa_visual_mostrar":
                return True, (
                    "Abrindo o grafo da última "
                    "pesquisa, Senhor — tema no "
                    "centro, setores em volta, "
                    "clica num nó pro relatório."), {
                    "tipo": "pesquisa_visual_mostrar"}
            return True, (
                "Deixa comigo, Senhor — leio as "
                "fontes públicas com 2 leitores "
                "por vez e monto o grafo da "
                "pesquisa."), {
                "tipo": "pesquisa_visual",
                "tema": _pv_pedido.get("tema", "")}
        # API de site (v7.27.0, reel 20/12): ideia
        # do API Anything, versao nativa fechada,
        # so leitura publica, escrita desligada.
        try:
            import api_sites as _api_topo
            _api_pedido = _api_topo.reconhecer(original)
        except Exception:
            _api_topo = None
            _api_pedido = None
        if _api_pedido:
            if _lf_offline and _api_pedido["tipo"] \
                    == "api_site_busca":
                return True, (
                    "To em modo offline, Senhor: "
                    "ler site e chamada pra fora e "
                    "eu nao faco escondido. 'Volta "
                    "o modo normal' que eu leio. "
                    "[local/offline]"), None
            if _api_pedido["tipo"] == "api_site_negado":
                return True, (
                    "Beleza, Senhor. Não leio site "
                    "como API agora."), None
            if _api_pedido["tipo"] == \
                    "api_site_sensivel":
                return True, (
                    "Não mandei, Senhor: cookie, "
                    "senha ou chave nunca vai pra "
                    "site nem catálogo. Tira o "
                    "segredo e pede de novo."), None
            if _api_pedido["tipo"] == "api_site_status":
                return True, _api_topo.texto_status(), None
            return True, (
                "Deixa comigo, Senhor — leio o site "
                "direto como API, só leitura, e "
                "trago com a fonte."), {
                "tipo": "api_site_busca",
                "site": _api_pedido.get("site", ""),
                "consulta": _api_pedido.get(
                    "consulta", "")}
        # DeepSeek Harness (v7.22.7, Senhor 18/12):
        # instala isolado/sem sudo, abre so local,
        # status sincrono, negacao nao executa.
        try:
            import deepseek_harness as _dsh_topo
            _dsh_pedido = (
                _dsh_topo.reconhecer_ajuda(original)
                or _dsh_topo.reconhecer(original))
        except Exception:
            _dsh_topo = None
            _dsh_pedido = None
        if _dsh_pedido:
            if _dsh_pedido["tipo"] == "deepseek_negado":
                return True, (
                    "Beleza, Senhor. Não mexo no "
                    "DeepSeek Harness."), None
            if _dsh_pedido["tipo"] == \
                    "deepseek_ajuda_sensivel":
                return True, (
                    "Não mandei, Senhor: tarefa com "
                    "senha/token/chave não sai daqui. "
                    "Tira o segredo e pede de novo."), None
            if _lf_offline and _dsh_pedido["tipo"] \
                    == "deepseek_ajuda":
                return True, (
                    "To em modo offline, Senhor: o "
                    "DeepSeek Harness pensa na nuvem "
                    "dele, entao nao chamo. 'Volta o "
                    "modo normal' que eu peco. "
                    "[local/offline]"), None
            if _dsh_pedido["tipo"] == "deepseek_ajuda":
                return True, (
                    "Deixa comigo, Senhor — peço pro "
                    "DeepSeek Harness, meu cérebro "
                    "ajudante, só leitura e isolado, "
                    "e trago a resposta."), {
                    "tipo": "deepseek_ajuda",
                    "tarefa": _dsh_pedido["tarefa"]}
            if _dsh_pedido["tipo"] == "deepseek_status":
                return True, _dsh_topo.texto_status(), None
            return True, (
                "Deixa comigo, Senhor — DeepSeek "
                "Harness isolado, fonte oficial, "
                "confiro e te conto."), {
                "tipo": _dsh_pedido["tipo"]}
        # Ferramentas leves (v7.20.3, os tres): catalogo
        # seguro, instala o que falta, limpeza automatica.
        try:
            import ferramentas_leves as _fl_topo
            _fl_pedido = _fl_topo.reconhecer(original)
        except Exception:
            _fl_topo = None
            _fl_pedido = None
        if _fl_pedido:
            if _fl_pedido["tipo"] == "ferramentas_catalogo":
                return True, _fl_topo.texto_catalogo(), None
            if _fl_pedido["tipo"] == "ferramentas_status":
                return True, _fl_topo.texto_status(), None
            return True, (
                "Deixa comigo, Senhor — confiro, faço e "
                "te conto o resultado."), {
                "tipo": _fl_pedido["tipo"],
                "categoria": _fl_pedido.get("categoria", "")}
        # IA basica (v7.19.8): local leve + aprender com
        # uso + pensar/agir/verificar. Antes da autonomia
        # pra frase propria nao cair no generico.
        try:
            import ia_basica as _ia_topo
            _ia_pedido = _ia_topo.reconhecer(original)
        except Exception:
            _ia_topo = None
            _ia_pedido = None
        if _ia_pedido:
            if _ia_pedido["tipo"] == "ia_basica_ativar":
                return True, _ia_topo.ativar(), {
                    "tipo": "ia_basica_ativar"}
            if _ia_pedido["tipo"] == "ia_basica_status":
                return True, _ia_topo.texto_status(), {
                    "tipo": "ia_basica_status"}
            return True, (
                "Deixa comigo, Senhor — penso, ajo, confiro "
                "e guardo a lição."), {
                "tipo": "ia_basica_resolver",
                "objetivo": _ia_pedido["objetivo"]}
        # v7.16.1 (Prova Real 17/12): identidade/
        # familia/estudo/moto e conversa curta sao
        # LOCAIS, antes de rede/casa/cerebro —
        # 'como chama minha mae e meu pai?' nunca
        # mais vira varredura de rede, e fato
        # central nunca depende de chave viva.
        try:
            import identidade_local as _id_local
            _ok_id, _resp_id = _id_local.responder(
                original)
        except Exception:
            _ok_id, _resp_id = False, ""
        if _ok_id and _resp_id:
            return True, _resp_id, None
        # v7.16.3 (Prova Real B-F): frases que
        # falharam no Telegram real sao locais,
        # antes de tablet/rede/casa/cerebro.
        try:
            import prova_real as _pr
            _ok_pr, _resp_pr = _pr.responder(original)
        except Exception:
            _ok_pr, _resp_pr = False, ""
        if _ok_pr and _resp_pr:
            return True, _resp_pr, None
        # v7.18.0: maos no PC = lista fechada
        # editavel (abrir programa/criar pasta/
        # pesquisar). Fora da lista recusa curta;
        # sistema intocavel no codigo (apagar
        # Windows/pasta do sistema nunca). Mao de
        # abrir programa ligada segue o fluxo de
        # sempre mais abaixo; desligada recusa aqui.
        try:
            import maos as _maos_cmd
            _pedido_maos = _maos_cmd.reconhecer(
                original)
        except Exception:
            _pedido_maos = None
        if _pedido_maos:
            _ok_maos, _msg_maos, _acao_maos = \
                _maos_cmd.executar(_pedido_maos)
            if _ok_maos:
                return True, _msg_maos, _acao_maos
        # v7.16.1: modo turbo/leve (teto 80/80) e
        # autoavaliacao locais, sem cerebro.
        try:
            import modo_recursos as _mr
            _pedido_mr = _mr.reconhecer(original)
        except Exception:
            _pedido_mr = None
        if _pedido_mr:
            _acao_mr = _pedido_mr.get("acao")
            if _acao_mr == "negado":
                return True, (
                    "Beleza, Senhor. Não mudo o modo "
                    "agora."), None
            if _acao_mr == "consulta":
                return True, _mr.texto_estado(), None
            return True, "", {
                "tipo": "modo_recursos",
                "acao": _acao_mr}
        # v7.16.2 (ordem 22:08): senha gerada so
        # mascarada + cofre; revelar so na tela
        # do PC com confirmacao. Nunca no chat.
        try:
            import senha_gerada as _sg
            _pedido_sg = _sg.reconhecer(original)
        except Exception:
            _pedido_sg = None
        if _pedido_sg:
            _acao_sg = _pedido_sg.get("acao")
            _serv_sg = _pedido_sg.get(
                "servico") or "conta"
            if _acao_sg == "negado":
                return True, (
                    "Beleza, Senhor. Não mexo em "
                    "senha agora."), None
            if _acao_sg == "criar":
                _ok_sg, _txt_sg = \
                    _sg.criar_e_guardar(
                        _serv_sg,
                        tamanho=_pedido_sg.get(
                            "tamanho") or 20)
                return True, _txt_sg, None
            if _acao_sg == "trocar":
                _ok_sg, _txt_sg = _sg.trocar(
                    _serv_sg,
                    tamanho=_pedido_sg.get(
                        "tamanho") or 20)
                return True, _txt_sg, None
            return True, "", {
                "tipo": "senha_gerada_revelar",
                "servico": _serv_sg,
                "confirmado": bool(
                    _pedido_sg.get("confirmado"))}
        try:
            import autoavaliacao as _aa
            _pedido_aa = _aa.reconhecer(original)
        except Exception:
            _pedido_aa = None
        if _pedido_aa:
            if _pedido_aa.get("acao") == "negado":
                return True, (
                    "Beleza, Senhor. Não me avalio "
                    "agora."), None
            # v7.16.4: ack imediato, nunca silencio
            # (reteste: 60s+ sem resposta nenhuma).
            return True, ("Vou me avaliar agora, Senhor — "
                          "já conto a nota."), {
                "tipo": "autoavaliacao"}
        # v7.12.4 PRIORIDADE EXATA (erro real
        # 14:46): teste do tablet Samsung e local
        # deterministico, antes de rede/casa/TV/
        # cerebro. Sem cerebro, o relatorio sai
        # do mesmo jeito pela acao local.
        try:
            import tablet_samsung as _tab_pri
            _pedido_par = _tab_pri.\
                reconhecer_pareamento(original)
            if _pedido_par:
                if _pedido_par.get("tipo") == \
                        "tablet_samsung_parear_negado":
                    return True, (
                        "Beleza, Senhor. Não pareio "
                        "o tablet agora. Não mexi "
                        "em nada."), None
                if _pedido_par.get("tipo") == \
                        "tablet_samsung_parear_guia":
                    return True, _tab_pri.\
                        texto_guia_pareamento(), None
                return True, (
                    "Vou abrir a caixinha local de "
                    "pareamento aqui no PC, Senhor "
                    "— endereço e código só nela, "
                    "mascarados, nunca pelo "
                    "Telegram."), {
                    "tipo": "tablet_samsung_parear"}
            _pedido_tab = _tab_pri.reconhecer(
                original)
        except Exception:
            _tab_pri = None
            _pedido_tab = None
        if _pedido_tab:
            if _pedido_tab.get("tipo") == \
                    "tablet_samsung_negado":
                return True, (
                    "Beleza, Senhor. Não testo o "
                    "tablet agora. Não mexi em "
                    "nada."), None
            if _pedido_tab.get("tipo") == \
                    "tablet_samsung_guia":
                return True, _tab_pri.texto_guia(), \
                    None
            return True, (
                "Testando seu tablet Samsung pela "
                "rede agora, Senhor — sem chutar "
                "senha, sem apagar dado e sem "
                "travar ele. Já mando o relatório "
                "de sucesso ou falha."), {
                "tipo": "tablet_samsung_teste"}
        try:
            import defesa_curriculo as _dc_pri
            _pedido_dc = _dc_pri.reconhecer(original)
        except Exception:
            _pedido_dc = None
        if _pedido_dc:
            _tipo_dc = _pedido_dc.get("tipo")
            if _tipo_dc == "defesa_curriculo":
                return True, _dc_pri. \
                    texto_curriculo(), None
            if _tipo_dc == "defesa_licao":
                return True, _dc_pri.texto_licao(
                    _pedido_dc.get("ferramenta")), None
            if _tipo_dc == "defesa_licao_feita":
                return True, _dc_pri.marcar_feita(
                    _pedido_dc.get("ferramenta")), None
            if _tipo_dc == "defesa_progresso":
                return True, _dc_pri. \
                    texto_progresso(), None
            return True, (
                "Beleza, Senhor. Currículo de "
                "defesa parado por agora."), None
        try:
            import defesa_rede as _dr_pri
            _pedido_pri = _dr_pri.reconhecer(original)
        except Exception:
            _pedido_pri = None
        if _pedido_pri:
            _tipo_pri = _pedido_pri.get("tipo")
            if _tipo_pri == "defesa_rede_agora":
                try:
                    leitura = _dr_pri.ler_agora()
                    return True, _dr_pri.\
                        texto_auditoria_agora(
                            leitura), None
                except Exception:
                    return True, (
                        "Tropecei lendo a rede ao "
                        "vivo, Senhor — não vou "
                        "fingir auditoria. Tenta de "
                        "novo daqui a pouco."), None
            if _tipo_pri == "defesa_pin":
                import trava_tentativas as _trava
                return True, _trava.\
                    texto_licao_pin(), None
            if _tipo_pri in ("kali_catalogo",
                             "kali_instalar",
                             "kali_negado",
                             "defesa_area"):
                import catalogo_kali as _kali_pri
                if _tipo_pri == "kali_catalogo":
                    return True, _kali_pri.\
                        texto_catalogo(), None
                if _tipo_pri == "kali_instalar":
                    return True, _kali_pri.\
                        plano_instalar(
                            _pedido_pri.get(
                                "ferramenta")), None
                if _tipo_pri == "defesa_area":
                    return True, _kali_pri.\
                        texto_area(
                            _pedido_pri.get(
                                "area")), None
                return True, (
                    "Beleza, Senhor. Não instalo "
                    "nada do catálogo agora."), None
        try:
            import conta_senha as _conta_pri
            _pedido_conta = _conta_pri.reconhecer(
                original)
        except Exception:
            _pedido_conta = None
        if _pedido_conta:
            # So orienta: e-mail+senha novos so no
            # PC local mascarado, nunca por chat/
            # Telegram.
            return True, _conta_pri.texto_aviso(
                _pedido_conta.get("servico"),
                onde="Configurações > Google"), None
        try:
            import autodiagnostico as _auto_cmd
            # v7.15.6: pergunta pelo andamento devolve
            # o parcial; ordem nova roda com prazo por
            # area e relatorio sempre.
            if _auto_cmd.reconhecer_pergunta(original):
                _parcial = _auto_cmd.estado_parcial()
                if _parcial:
                    return True, _parcial, None
            if _auto_cmd.reconhecer(original):
                if _auto_cmd.rodando():
                    return True, (
                        _auto_cmd.estado_parcial()
                        or "Já tô nisso, Senhor."), None
                return True, _auto_cmd.executar(), None
        except Exception:
            pass
        try:
            import diagnostico_pc as _dpc_pri
            _pedido_cam = _dpc_pri.reconhecer(
                original)
        except Exception:
            _pedido_cam = None
        if _pedido_cam and _pedido_cam.get(
                "tipo") == "diagnostico_camera":
            try:
                import camera_diag as _cd_pri
                return True, _cd_pri.\
                    texto_diagnostico(), None
            except Exception:
                return True, (
                    "Tropecei no diagnóstico da "
                    "câmera, Senhor — mas é meu, "
                    "sem cérebro e sem fingir "
                    "causa. Tenta de novo."), None

    # v7.10.5: parear a TV do quarto / codigo da
    # TV e local deterministico, antes de tudo
    # (a frase antiga dizia "sem codigo" e negava
    # a reserva ADB que ele tem ativa na foto).
    try:
        import tv as _tv_parear_topo
        _pedido_parear = \
            _tv_parear_topo.reconhecer_parear_tv(
                original)
    except Exception:
        _tv_parear_topo = None
        _pedido_parear = None
    if _pedido_parear:
        if _pedido_parear.get("tipo") == \
                "parear_tv_codigo":
            return True, (
                "Recebi o código, Senhor — pareando "
                "sem ecoar nem guardar ele. Um "
                "instante."), {
                "tipo": "parear_tv_codigo",
                "codigo": _pedido_parear["codigo"]}
        return True, \
            _tv_parear_topo.passos_pareamento_adb(), \
            None

    # v7.10.4 PRIORIDADE ABSOLUTA: lista de apps/
    # instalados da TV e local deterministico,
    # ANTES de instalar-completo do PC, casa, TV
    # abrir app e cerebro ("lista completa de tudo
    # que ta instalado na tv" era o PC). Negacao
    # respeitada sem ler nada.
    try:
        import tv_apps as _tv_apps_topo
        _pedido_lista_tv = \
            _tv_apps_topo.reconhecer_apps_tv(original)
    except Exception:
        _tv_apps_topo = None
        _pedido_lista_tv = None
    if _pedido_lista_tv:
        if _pedido_lista_tv.get("tipo") == \
                "controle_mic":
            return True, \
                _tv_apps_topo.texto_controle_mic(), None
        if _pedido_lista_tv.get("negado"):
            return True, (
                "Beleza, Senhor, não listo os apps "
                "da TV. Não mexi em nada."), None
        return True, (
            "Lendo o inventário %s da TV, Senhor — "
            "assistente da casa + reserva ADB no "
            "quarto, um instante."
            % ("completo"
               if _pedido_lista_tv.get("completo")
               else "de apps")), {
            "tipo": "apps_tv",
            "alvo": _pedido_lista_tv.get("alvo") or "",
            "completo": bool(
                _pedido_lista_tv.get("completo"))}

    # v7.10.4: "abriu/funcionou" depois de comando
    # aceito sem evidencia na TV: aceita a palavra
    # do Senhor, aprende a rota e agradece curto.
    # So com tentativa pendente real; solto, segue
    # conversa. "nao abriu" limpa sem aprender.
    try:
        import aprendizado_ha_tv as _apr_topo
        _confirmacao_tv = \
            _apr_topo.reconhecer_confirmacao_usuario(
                original)
        _pendente_tv = _apr_topo.pendente() \
            if _confirmacao_tv else None
    except Exception:
        _apr_topo = None
        _confirmacao_tv = None
        _pendente_tv = None
    if _confirmacao_tv and _pendente_tv:
        if _confirmacao_tv == "negou":
            try:
                _apr_topo.limpar_pendente()
            except Exception:
                pass
            return True, (
                "Entendi, Senhor, não abriu — não "
                "aprendi rota nenhuma. Diz 'abre "
                "%s na tv' que eu tento outro "
                "caminho."
                % (_pendente_tv.get("app")
                   or "o app")), None
        _pend, _frase = _apr_topo.confirmar_pendente()
        if _pend:
            return True, _frase, None

    # Otimizar Windows (v7.8.8) CEDO, isolado:
    # so abre a tela 19 (2 cliques la dentro
    # executam); antes do otimizador do Linux
    # e do instalador, sem cerebro. Negacao/
    # como respondem sem abrir nada.
    try:
        import otimizacao_windows as _ow_topo
        _ow_pedido = _ow_topo.reconhecer(original)
    except Exception:
        _ow_topo = None
        _ow_pedido = None
    if _ow_pedido:
        if _ow_topo is None:
            return True, (
                "Tropecei na otimização do "
                "Windows, Senhor. Não mexi "
                "em nada."), None
        try:
            _ow_texto, _ow_acao = \
                _ow_topo.executar(_ow_pedido)
        except Exception:
            return True, (
                "Tropecei na otimização do "
                "Windows, Senhor. Não mexi "
                "em nada."), None
        return True, _ow_texto, _ow_acao

    # Instalar completo DESTE PC (v7.8.7, estagio 2)
    # ANTES do instalador de outro PC: "instalar
    # completo" mostra o que falta + tamanho e pede
    # um sim so (precisa_confirmar; aprovado no
    # Telegram nem cria a pendencia). Local, sem
    # cerebro. Como/negacao respondem sem instalar.
    try:
        import instalacao_completa as _ic_topo
        _ic_pedido = _ic_topo.reconhecer(original)
    except Exception:
        _ic_topo = None
        _ic_pedido = None
    if _ic_pedido:
        if _ic_topo is None:
            return True, (
                "Tropecei no instalador completo, "
                "Senhor. Não instalei nada."), None
        try:
            _ic_texto, _ic_acao = _ic_topo.executar(
                _ic_pedido)
        except Exception:
            return True, (
                "Tropecei no instalador completo, "
                "Senhor. Não instalei nada."), None
        return True, _ic_texto, _ic_acao

    # Instalador portatil (v7.7.3) CEDO, isolado: botoes
    # da Inicio + "instalar em outro pc"/"gera instalador"
    # (Linux) e "instalar no windows" geram pacote limpo
    # sem segredo, sem cerebro, antes do instalador de
    # programas do apt. Como/negacao respondem sem gerar.
    try:
        import instalador_portatil as _ip_topo
        _ip_pedido = _ip_topo.reconhecer(original)
    except Exception:
        _ip_topo = None
        _ip_pedido = None
    if _ip_pedido:
        if _ip_topo is None:
            return True, (
                "Tropecei no instalador, Senhor. "
                "Não gerei nada."), None
        try:
            _ip_texto, _ip_acao = _ip_topo.executar(
                _ip_pedido)
        except Exception:
            return True, (
                "Tropecei no instalador, Senhor. "
                "Não gerei nada."), None
        return True, _ip_texto, _ip_acao

    # Papel vivo (v7.6.7) CEDO, isolado: liga/
    # desliga, botao um a um, varredura do PC — local
    # sem cerebro, mesmo estado da aba Ultron > Papel
    # vivo. Antes do papel estatico/genericos.
    try:
        import papel_vivo as _pv_topo
        _pv_pedido = _pv_topo.reconhecer(original)
    except Exception:
        _pv_topo = None
        _pv_pedido = None
    if _pv_pedido:
        if _pv_topo is None:
            return True, (
                "Tropecei no papel vivo, Senhor. "
                "Não mexi em nada."), None
        try:
            _pv_texto, _pv_acao = \
                _pv_topo.executar(_pv_pedido)
        except Exception:
            return True, (
                "Tropecei no papel vivo, Senhor. "
                "Não mexi em nada."), None
        return True, _pv_texto, _pv_acao

    # Cerebro trocavel (v7.9.1) CEDO, isolado:
    # troca/qual/vivos/abrir sem cerebro nenhum.
    # 'muda o grafo pra cerebro' continua grafo:
    # o reconhecedor exige motor/automatico, entao
    # nao rouba o estilo. Contexto (janela) vem do
    # entalho quando existe; sem janela, executar
    # le o padrao e a acao aplica la.
    try:
        import cerebro_trocavel as _ct_topo
        _ct_pedido = _ct_topo.reconhecer(original)
    except Exception:
        _ct_topo = None
        _ct_pedido = None
    if _ct_pedido:
        if _ct_topo is None:
            return True, (
                "Tropecei no cérebro trocável, "
                "Senhor. Não troquei nada."), None
        try:
            _janela_ct = (contexto or {}).get(
                "janela") if isinstance(
                    contexto, dict) else None
            _ct_texto, _ct_acao = _ct_topo.executar(
                _ct_pedido, janela=_janela_ct,
                usado=getattr(
                    _janela_ct, "_motor_ultimo_usado",
                    None))
        except Exception:
            return True, (
                "Tropecei no cérebro trocável, "
                "Senhor. Não troquei nada."), None
        return True, _ct_texto, _ct_acao

    # Estilo do grafo (v7.8.9, com Vortice): local
    # CEDO, sem cerebro; negacao/como respondem sem
    # trocar e conversa comum nao e roubada.
    _grafo_cmd = _comando_grafo_estilo(original, t)
    if _grafo_cmd:
        return _grafo_cmd

    # Video ao vivo em trechos (v7.4.9) ANTES da foto:
    # "para o video" nao pode cair em outro fluxo, e
    # ligar/parar e local instantaneo sem cerebro.
    try:
        import video_telegram as _vt_topo
        _video_topo = \
            _vt_topo.reconhecer_video_telegram(original)
    except Exception:
        _vt_topo = None
        _video_topo = None
        if t.strip(" .!?") in (
                "video ao vivo", "liga o video",
                "transmite a camera", "mostra ao vivo",
                "me mostre seus olhos ao vivo",
                "mostra seus olhos",
                "quero ver seus olhos",
                "transmite seus olhos"):
            _video_topo = {"tipo": "video_telegram",
                           "ligar": True}
        elif t.strip(" .!?") in (
                "para o video", "desliga o video",
                "para de transmitir"):
            _video_topo = {"tipo": "video_telegram",
                           "ligar": False}
    if _video_topo:
        if _video_topo.get("tipo") == \
                "video_telegram_status":
            _ativo_status = False
            try:
                _trans_status = \
                    _vt_topo.transmissor_atual() \
                    if _vt_topo else None
                _ativo_status = bool(
                    _trans_status is not None
                    and _trans_status.ativo)
            except Exception:
                _ativo_status = False
            return True, (
                "Tá transmitindo em trechos curtos, "
                "Senhor. 'Para o vídeo' encerra."
                if _ativo_status else
                "Não tá transmitindo, Senhor. Diz "
                "'vídeo ao vivo' que eu ligo."), None
        if not _video_topo.get("ligar"):
            _estava = False
            try:
                _estava = bool(
                    _vt_topo.parar_transmissor(
                        motivo="pedido")) \
                    if _vt_topo else False
            except Exception:
                _estava = False
            return True, (
                _vt_topo.TEXTO_PARADO if _estava
                else _vt_topo.TEXTO_NAO_ESTAVA), {
                "tipo": "video_telegram_parar",
                "estava": _estava}
        # Ligar: pre-cheque honesto (dorme/olhos
        # fechados, Telegram pareado) sem criar
        # servico novo aqui — so le quem ja roda.
        try:
            import sys as _sys_vt
            _mv_vt = _sys_vt.modules.get("modo_vivo")
            _servico_vt = getattr(
                _mv_vt, "_servico", None) \
                if _mv_vt else None
            if _servico_vt is not None:
                _servico_vt.garantir_olhos()
                _olhos_vt = _servico_vt.estado_olhos()
                if _olhos_vt.get("dormindo") or not \
                        _olhos_vt.get("config", True):
                    return True, \
                        _vt_topo.TEXTO_OLHOS_FECHADOS, \
                        None
            _tg_vt = _sys_vt.modules.get(
                "telegram_bot")
            _servico_tg_vt = getattr(
                _tg_vt, "_servico", None) \
                if _tg_vt else None
            if _servico_tg_vt is not None:
                _estado_tg_vt = getattr(
                    _servico_tg_vt, "estado", None) \
                    or {}
                if not _estado_tg_vt.get("ligado") \
                        or _estado_tg_vt.get(
                            "chat_id") is None:
                    return True, \
                        _vt_topo.TEXTO_SEM_TELEGRAM, \
                        None
            _trans_vt = _vt_topo.transmissor_atual() \
                if _vt_topo else None
            if _trans_vt is not None and \
                    _trans_vt.ativo:
                _trans_vt.ligar()  # renova o prazo
                return True, \
                    _vt_topo.TEXTO_JA_LIGADO, {
                    "tipo": "video_telegram_renovar"}
        except Exception:
            pass
        return True, (
            _vt_topo.TEXTO_LIGANDO if _vt_topo
            else "Ligando o vídeo, Senhor."), {
            "tipo": "video_telegram_ligar"}

    # Equipe interna leve (v7.26.0): mestre quebra
    # objetivo composto, papeis executam, critico
    # questiona, validador confere (quem produz
    # nunca valida), guardiao = freio sistema+
    # segredos + travas de aprovacao dele. Simples
    # segue direto no executor, sem burocracia.
    try:
        import equipe as _eq_topo
        _eq_pedido = _eq_topo.reconhecer(original)
    except Exception:
        _eq_topo = None
        _eq_pedido = None
    if _eq_pedido:
        if _eq_pedido["tipo"] == "equipe_papeis":
            return True, _eq_topo.texto_papeis(), {
                "tipo": "equipe_papeis"}
        return True, (
            "Equipe chamada, Senhor — mestre "
            "quebra, papéis executam, crítico "
            "questiona e o validador confere. "
            "Já volto com plano e resultado."), {
            "tipo": "equipe_resolver",
            "objetivo": _eq_pedido["objetivo"]}

    # Autonomia sem rodinha (v7.18.7): planejar ->
    # executar -> verificar -> corrigir -> aprender.
    # Freio SO sistema e segredos (ordem 18/12 05:41);
    # resto liberado com Diario + desfazer (autonomia.py).
    try:
        import autonomia as _aut_topo
        _aut_pedido = _aut_topo.reconhecer(original)
    except Exception:
        _aut_topo = None
        _aut_pedido = None
    if _aut_pedido:
        if _aut_pedido["tipo"] == "autonomia_explicar":
            return True, _aut_topo.texto_explicar(), {
                "tipo": "autonomia_explicar"}
        if _aut_pedido["tipo"] == "autonomia_desfazer":
            return True, ("Deixa comigo, Senhor — "
                          "desfazendo a última liberada "
                          "do Diário."), {
                "tipo": "autonomia_desfazer"}
        if _aut_pedido["tipo"] == "autonomia_rodinha":
            return True, _aut_topo.ativar_sem_rodinha(), {
                "tipo": "autonomia_rodinha"}
        _freio = _aut_topo.freio(_aut_pedido["objetivo"])
        if _freio:
            return True, (
                "Aqui eu paro, Senhor: isso é freio de "
                "%s. Com seu sim explícito eu sigo; sem "
                "ele, não mexi em nada." % _freio), None
        return True, (
            "Deixa comigo, Senhor — planejo, executo, "
            "confiro e corrijo sozinho. Já volto com o "
            "resultado, não com pergunta."), {
            "tipo": "autonomia_resolver",
            "objetivo": _aut_pedido["objetivo"]}

    # Autocuidado (v7.18.5): se consertar/se cuidar/
    # relatorio do aprendizado, local sem cerebro.
    # Relatorio responde na hora; ciclo roda em thread.
    try:
        import autocuidado as _ac_topo
        _ac_pedido = _ac_topo.reconhecer(original)
    except Exception:
        _ac_pedido = None
    if _ac_pedido:
        if _ac_pedido["tipo"] == "relatorio_aprendizado":
            return True, _ac_topo.relatorio_aprendizado(), {
                "tipo": "relatorio_aprendizado"}
        return True, (
            "Deixa comigo, Senhor — vou me conferir, "
            "consertar o seguro sem te chamar e já volto "
            "com o resumo. Arquivo seu eu não apago."
            if _ac_pedido["tipo"] == "se_consertar" else
            "Me cuidando, Senhor: conserto seguro, limpeza "
            "só do regenerável, backup do meu código e "
            "saúde do PC. Já volto com o resumo."
        ), {"tipo": _ac_pedido["tipo"]}

    # Auto-reparo (v7.4.9): ideias surrupiadas com
    # credito, local sem cerebro; nada externo roda.
    try:
        import auto_reparo as _ar_topo
        if _ar_topo.reconhecer_auto_reparo(original):
            return True, _ar_topo.texto_curto(), {
                "tipo": "auto_reparo_ideias"}
    except Exception:
        pass

    # Biblioteca offline (v7.6.4) CEDO, isolada:
    # listar/ligar/desligar/baixar modulo e local
    # sem cerebro; baixar so com o sim dele
    # (acao precisa_confirmar, tamanho mostrado).
    try:
        import biblioteca_offline as _bib_topo
        _bib_pedido = _bib_topo.reconhecer(original)
    except Exception:
        _bib_topo = None
        _bib_pedido = None
    if _bib_pedido:
        if _bib_topo is None:
            return True, (
                "Tropecei na biblioteca offline, "
                "Senhor. Não mexi em nada."), None
        try:
            _bib_texto, _bib_acao = \
                _bib_topo.executar(_bib_pedido)
        except Exception:
            return True, (
                "Tropecei na biblioteca offline, "
                "Senhor. Não mexi em nada."), None
        return True, _bib_texto, _bib_acao

    # Olho de Deus leve + Upload GitHub (v7.7.8,
    # diario/abrir repo v7.8.4) CEDO, isolados:
    # camada/upload/diario e local sem cerebro;
    # comando de upload so com o sim dele depois
    # de mostrar repo/arquivos
    # (precisa_confirmar).
    try:
        import olho_deus as _olho_topo
        _olho_pedido = _olho_topo.reconhecer(original)
    except Exception:
        _olho_topo = None
        _olho_pedido = None
    if _olho_pedido:
        if _olho_topo is None:
            return True, (
                "Tropecei no Olho de Deus, Senhor. "
                "Não mexi em nada."), None
        try:
            _olho_texto, _olho_acao = \
                _olho_topo.executar(_olho_pedido)
        except Exception:
            return True, (
                "Tropecei no Olho de Deus, Senhor. "
                "Não mexi em nada."), None
        return True, _olho_texto, _olho_acao
    try:
        import upload_github as _gh_topo
        _gh_pedido = _gh_topo.reconhecer(original)
    except Exception:
        _gh_topo = None
        _gh_pedido = None
    if _gh_pedido:
        if _gh_topo is None:
            return True, (
                "Tropecei no Upload GitHub, Senhor. "
                "Não enviei nada."), None
        try:
            _gh_texto, _gh_acao = \
                _gh_topo.executar(_gh_pedido)
        except Exception:
            return True, (
                "Tropecei no Upload GitHub, Senhor. "
                "Não enviei nada."), None
        return True, _gh_texto, _gh_acao

    # Agente pessoal (v7.6.5) CEDO, isolado: resumo/
    # permissoes/globo/zap/auto-resposta e local sem
    # cerebro (conversa pessoal nunca vai pra nuvem
    # gratis); pra fora so com o sim dele
    # (precisa_confirmar). Cedo porque 'desliga o
    # acesso ao email' virava desligar o PC.
    try:
        import agente_pessoal as _ag_topo
        _ag_pedido = _ag_topo.reconhecer(original)
    except Exception:
        _ag_topo = None
        _ag_pedido = None
    if _ag_pedido:
        if _ag_topo is None:
            return True, (
                "Tropecei no agente pessoal, "
                "Senhor. Não mexi em nada."), None
        try:
            _ag_texto, _ag_acao = \
                _ag_topo.executar(_ag_pedido)
        except Exception:
            return True, (
                "Tropecei no agente pessoal, "
                "Senhor. Não mexi em nada."), None
        return True, _ag_texto, _ag_acao

    # Automacao de presenca (v7.36.39, ordem dele
    # 23/12 23:49): saiu de casa (evento do APK por
    # GPS, sem coordenada) desliga TV do quarto +
    # monitor; chegou religa o monitor. Nasce ligada,
    # comando desliga. Cedo: antes do monitor/TV.
    try:
        import automacao_presenca as _auto_pres
        _pedido_auto = _auto_pres.reconhecer(original)
    except Exception:
        _auto_pres = None
        _pedido_auto = None
    if _pedido_auto:
        if _auto_pres is None:
            return True, (
                "Tropecei na automacao de saida, "
                "Senhor. Nao mexi em nada."), None
        try:
            _ok_auto, _texto_auto = \
                _auto_pres.executar(_pedido_auto)
        except Exception:
            return True, (
                "Tropecei na automacao de saida, "
                "Senhor. Nao mexi em nada."), None
        return True, _texto_auto, {
            "tipo": _pedido_auto["tipo"],
            "ok": _ok_auto}

    # Caixa isolada NOCA fase 1 (v7.36.40): tarefa
    # arriscada so dentro da caixa, segredo fora,
    # diario, irreversivel com aprovacao exata.
    try:
        import caixa_noca as _caixa_noca
        _pedido_caixa = _caixa_noca.reconhecer(original)
    except Exception:
        _caixa_noca = None
        _pedido_caixa = None
    if _pedido_caixa:
        if _caixa_noca is None:
            return True, (
                "Tropecei na caixa isolada, "
                "Senhor. Nao mexi em nada."), None
        try:
            _ok_caixa, _texto_caixa = \
                _caixa_noca.executar_pedido(_pedido_caixa)
        except Exception:
            return True, (
                "Tropecei na caixa isolada, "
                "Senhor. Nao mexi em nada."), None
        return True, _texto_caixa, {
            "tipo": _pedido_caixa["tipo"],
            "ok": _ok_caixa}

    # Monitor do PC (v7.36.28, ordem dele): "desliga
    # o monitor"/"apaga a tela" so a tela via DPMS,
    # computador e olhos vivos, mouse/tecla religa.
    try:
        import monitor_pc as _mon_topo
        _pedido_mon = _mon_topo.reconhecer(original)
    except Exception:
        _mon_topo = None
        _pedido_mon = None
    if _pedido_mon:
        if _mon_topo is None:
            return True, (
                "Não consegui mexer no monitor "
                "agora, Senhor. Não mexi em nada."), None
        _ok_mon, _texto_mon = _mon_topo.executar(
            _pedido_mon)
        return True, _texto_mon, {
            "tipo": _pedido_mon["tipo"], "ok": _ok_mon}

    # WhatsApp no PC (v7.36.30, ordem dele 23/12):
    # "instala o whatsapp no pc" fechado — WhatsApp
    # Web oficial como web app (atalho area de
    # trabalho + menu, janela propria do navegador
    # dele, tela do QR). Sem gnome-software, sem
    # cliente nao oficial, sem ler conversa, sem
    # sudo. Cedo: antes do bloco whatsapp generico.
    try:
        import whatsapp_pc as _wa_pc_topo
        _pedido_wa_pc = _wa_pc_topo.reconhecer(original)
    except Exception:
        _wa_pc_topo = None
        _pedido_wa_pc = None
    if _pedido_wa_pc:
        if _wa_pc_topo is None:
            return True, (
                "Não consegui instalar o WhatsApp "
                "no PC agora, Senhor. Não mexi em "
                "nada."), None
        _ok_wa_pc, _texto_wa_pc = \
            _wa_pc_topo.executar(_pedido_wa_pc)
        return True, _texto_wa_pc, {
            "tipo": _pedido_wa_pc["tipo"],
            "ok": _ok_wa_pc}

    # Tela escura (v7.4.9, frases exatas dele:
    # "arruma a tela", "tela ta escura"): diagnostico
    # local sem cerebro e SEM mudar nada; correcao so
    # com o "sim" dele (acao pendente do entalho).
    try:
        import tela_escura as _te_topo
        _tela_topo = \
            _te_topo.reconhecer_tela_escura(original)
    except Exception:
        _te_topo = None
        _tela_topo = None
        if t.strip(" .!?") in (
                "arruma a tela", "arruma minha tela",
                "tela ta escura", "a tela escureceu",
                "diagnostica a tela"):
            _tela_topo = {
                "tipo": "tela_escura_diagnostico"}
    if _tela_topo:
        if _te_topo is None:
            return True, (
                "Não consegui diagnosticar a tela "
                "agora, Senhor. Não mexi em nada."), None
        try:
            _diag_tela = _te_topo.diagnosticar()
        except Exception:
            return True, (
                "Não consegui diagnosticar a tela "
                "agora, Senhor. Não mexi em nada."), None
        _texto_tela = _te_topo.texto_diagnostico(
            _diag_tela)
        if _diag_tela.get("opcoes"):
            return True, _texto_tela, {
                "tipo": "tela_escura_corrigir",
                "diag": _diag_tela, "indice": 0,
                "precisa_confirmar": True,
                "suave": True}
        return True, _texto_tela, {
            "tipo": "tela_escura_diagnostico",
            "diag": _diag_tela}

    # Foto pro correio PRIMEIRO (v7.5.8, frase exata
    # dele: "Manda a foto pro correio"): antes da
    # foto pedida, do recado pra Muse, do correio
    # generico (carta) e do cerebro. Casou = acao em
    # thread no entalho (rede/camera nao travam).
    try:
        import foto_correio as _fc_topo
        _foto_correio = \
            _fc_topo.reconhecer_foto_correio(original)
    except Exception:
        _foto_correio = None
        if t.strip(" .!?") in (
                "manda a foto pro correio",
                "manda essa foto pro correio",
                "envia a foto pro correio",
                "posta a foto no correio",
                "manda a foto pra muse",
                "foto pro correio"):
            _foto_correio = {"tipo": "foto_correio"}
    if _foto_correio:
        return True, (
            "Mandando a foto com a legenda pro "
            "correio, Senhor."), {
            "tipo": "foto_correio"}

    # Mandar ideia != ler correio (v7.7.4): mandar
    # grava ideia-*.md em thread; ambiguo pergunta;
    # ler segue pro conferir cartas (modo_vivo).
    try:
        import correio as _correio_ideia
        _pedido_correio = _correio_ideia.\
            reconhecer_correio(original)
    except Exception:
        _pedido_correio = None
    if _pedido_correio and _pedido_correio.get(
            "tipo") == "correio_ambiguo":
        return True, "Mandar ou ler, Senhor?", None
    if _pedido_correio and _pedido_correio.get(
            "tipo") == "mandar_ideia":
        if not _pedido_correio.get("ideia"):
            return True, (
                "Manda o quê pro correio, Senhor? "
                "Diz a ideia que eu gravo e mando."
            ), None
        return True, (
            "Mandando a ideia pro correio, "
            "Senhor…"), {
            "tipo": "ideia_correio",
            "ideia": _pedido_correio.get("ideia")}

    # Foto pedida PRIMEIRO (v7.4.3, frase exata dele:
    # "Tire uma foto"): isolada de todo o resto, pra
    # nenhum tropeco anterior derrubar pro cerebro
    # morto. Casou = atendido, foto ou confissao curta.
    try:
        import presenca_casa as _pc_foto_topo
        _foto_topo = _pc_foto_topo.reconhecer_foto_pedida(
            original)
    except Exception:
        _pc_foto_topo = None
        _foto_topo = None
        # Rede de seguranca (v7.4.6): frase exata dele
        # nunca cai no cerebro, nem com o modulo fora.
        if t.strip(" .!?") in (
                "tire uma foto", "tira uma foto",
                "tire foto", "tira foto", "manda foto",
                "me manda uma foto",
                "me mostre a webcam", "mostra a webcam",
                "o que voce esta vendo",
                "o que você está vendo"):
            _foto_topo = {"tipo": "foto_pedida"}
    if _foto_topo:
        try:
            _olhos_foto_topo = None
            try:
                # Servico ja rodando (app real); criar
                # um novo aqui travaria a resposta.
                import sys as _sys_foto
                _mv_foto_topo = _sys_foto.modules.get(
                    "modo_vivo")
                _servico_foto = getattr(
                    _mv_foto_topo, "_servico", None) \
                    if _mv_foto_topo else None
                if _servico_foto is not None:
                    _servico_foto.\
                        tentar_religar_olhos_pressao()
                    # v7.4.6: olhos religam sozinhos
                    # (reinicio/atualizacao) antes da
                    # foto; so "dorme"/ordem dele mantem
                    # fechado — ai a confissao e honesta.
                    garantir = getattr(
                        _servico_foto, "garantir_olhos",
                        None)
                    if garantir is not None:
                        garantir()
                    _olhos_foto_topo = \
                        _servico_foto.estado_olhos()
            except Exception:
                _olhos_foto_topo = None
            # v7.4.8: so confessa aqui se olhos
            # fechados de verdade (dormindo/ordem dele)
            # e ninguem capturando; previa ativa segue
            # pra acao em thread (foto do quadro dela).
            _capturando_topo = isinstance(
                _olhos_foto_topo, dict) and bool(
                    _olhos_foto_topo.get("cedida_para")
                    or _olhos_foto_topo.get(
                        "quadro_fresco")) and not (
                    _olhos_foto_topo.get("dormindo"))
            if isinstance(_olhos_foto_topo, dict) and \
                    _olhos_foto_topo.get("abertos") is False \
                    and not _capturando_topo \
                    and _pc_foto_topo is not None:
                _res_topo = \
                    _pc_foto_topo.executar_foto_pedida(
                        olhos_info=_olhos_foto_topo,
                        agora=agora)
                return True, _res_topo["texto"], None
            if _pc_foto_topo is None:
                return True, "Tirando a foto, Senhor.", {
                    "tipo": "foto_pedida"}
            _txt_topo, _acao_topo = \
                _pc_foto_topo.executar_comando(
                    _foto_topo, agora=agora)
            return True, _txt_topo, _acao_topo
        except Exception:
            return True, "Tirando a foto, Senhor.", {
                "tipo": "foto_pedida"}

    # Confirmacao por foto (v7.19.0, ordem dele
    # 18/12 06:05): incerto -> foto no Telegram
    # perguntando "e voce, Senhor?"; sim/nao dele SO
    # vale com pendencia fresca e ensina (corpo/andar
    # no sim, negado no nao). Antes da identificacao
    # comum pra "sou eu" fechar a pendencia ensinando.
    _ctx_conf = contexto if isinstance(contexto, dict) \
        else {}
    try:
        import presenca_casa as _pc_conf
        _conf_ident = \
            _pc_conf.reconhecer_resposta_confirmacao(
                original, agora=agora,
                contexto_resposta=bool(
                    _ctx_conf.get(
                        "resposta_a_desconhecido")
                    or _ctx_conf.get("resposta_a_foto")),
                contexto_comodo=_ctx_conf.get(
                    "comodo_confirmacao"),
                contexto_mensagem_id=_ctx_conf.get(
                    "resposta_a_message_id"),
                contexto_episodio_id=_ctx_conf.get(
                    "episodio_confirmacao"))
    except Exception:
        _pc_conf = None
        _conf_ident = None
    if _conf_ident:
        try:
            _txt_conf, _acao_conf = \
                _pc_conf.executar_comando(
                    _conf_ident, agora=agora)
            return True, _txt_conf, _acao_conf
        except Exception:
            return True, (
                "Desculpa, Senhor — foto vazia, não "
                "tinha ninguém. Cancelei a pergunta."
                if _conf_ident.get(
                    "classificacao") == "ninguem" else
                "Entendido, Senhor. Era você."
                if _conf_ident.get("confirmou") else
                "Entendido, Senhor. Não é você. "
                "É algum estranho ou quer que eu "
                "registre como conhecido?"), \
                _conf_ident

    # Identificacao dita (v7.4.4, frase exata dele:
    # "Sou eu" apos foto de corpo sem rosto): isolada
    # igual a foto, antes de correcao/regras/cerebro.
    # Casou = atendido na hora, nunca cerebro morto.
    # "nao sou yasmin sou o Duda" nao casa aqui
    # (ancorado) e segue pra correcao de identidade.
    _ctx = contexto if isinstance(contexto, dict) \
        else {}
    _ctx_resposta = bool(
        _ctx.get("resposta_a_desconhecido")
        or _ctx.get("resposta_a_foto"))
    try:
        import presenca_casa as _pc_ident
        _ident = _pc_ident.reconhecer_identificacao(
            original, agora=agora,
            contexto_resposta=_ctx_resposta)
    except Exception:
        _pc_ident = None
        _ident = None
        # Rede de seguranca (v7.4.6, print 20:44):
        # frase exata dele atendida mesmo se o
        # reconhecedor tropecar — nunca cerebro.
        if t.strip(" .!?") in (
                "sou eu", "so eu", "soi eu", "sou eui",
                "esse sou eu", "e eu", "eh eu"):
            _ident = {"tipo": "identificacao",
                      "nome": "Carlos", "dono": True,
                      "contexto_resposta": _ctx_resposta}
    if _ident:
        try:
            if _pc_ident is None:
                raise RuntimeError("sem presenca_casa")
            _txt_ident, _acao_ident = \
                _pc_ident.executar_comando(
                    _ident, agora=agora)
            return True, _txt_ident, _acao_ident
        except Exception:
            _era_ele = bool(_ident.get("dono")) and \
                _ctx_resposta
            return True, (
                "Entendido, Senhor. Era você."
                if _era_ele else "Entendido, Senhor."), {
                "tipo": "identificacao",
                "nome": _ident.get("nome") or "Carlos",
                "dono": bool(_ident.get("dono")),
                "contexto_resposta": _ctx_resposta}

    # Presenca na cama (v7.5.7, foto dele deitado em
    # luz baixa): isolada igual a identificacao,
    # antes de correcao/regras/cerebro.
    try:
        import presenca_casa as _pc_cama
        _cama = _pc_cama.reconhecer_presenca_cama(
            original)
    except Exception:
        _pc_cama = None
        _cama = None
        if t.strip(" .!?") in (
                "estou na cama", "to na cama",
                "estou em cima da cama",
                "to em cima da cama", "to deitado",
                "estou deitado"):
            _cama = {"tipo": "presenca_cama",
                     "nome": "Carlos", "dono": True}
    if _cama:
        try:
            if _pc_cama is None:
                raise RuntimeError("sem presenca_casa")
            _txt_cama, _acao_cama = \
                _pc_cama.executar_comando(
                    _cama, agora=agora)
            return True, _txt_cama, _acao_cama
        except Exception:
            return True, (
                "Entendido, Senhor. Você tá na cama."
            ), {"tipo": "presenca_cama",
                "nome": "Carlos", "dono": True}

    # Ensino de area do quarto (v7.5.8): "aqui e a
    # cama"/"essa area e a porta"/"estou na porta"
    # local sem cerebro; conversa comum nao rouba.
    try:
        import presenca_casa as _pc_area
        _ensino_area = \
            _pc_area.reconhecer_ensino_area(original)
    except Exception:
        _ensino_area = None
    if _ensino_area:
        try:
            _txt_area, _acao_area = \
                _pc_area.executar_comando(
                    _ensino_area, agora=agora)
            return True, _txt_area, _acao_area
        except Exception:
            return True, (
                "Não consegui marcar a área agora, "
                "Senhor — não inventei região."), None

    # Confirmacao solta cedo (v7.4.4): "sim"/"pode"/
    # "isso"/"nao" local instantaneo. Pendencia real
    # do entalho ja respondeu antes do roteador;
    # comando copiado aguardando mantem prioridade
    # (cai no fluxo dele mais abaixo).
    _conf_cedo = reconhecer_confirmacao_solta(original)
    if _conf_cedo:
        _copiado_aguardando = False
        try:
            import sys as _sys_conf
            _mv_conf = _sys_conf.modules.get("modo_vivo")
            _servico_conf = getattr(
                _mv_conf, "_servico", None) \
                if _mv_conf else None
            _copiado_aguardando = bool(
                _servico_conf is not None and (
                    getattr(_servico_conf,
                            "comando_aguardando_"
                            "confirmacao", False)
                    or getattr(_servico_conf,
                               "clipboard_pendente",
                               False)))
        except Exception:
            _copiado_aguardando = False
        if not _copiado_aguardando:
            if _conf_cedo["valor"]:
                return True, "Entendido, Senhor.", \
                    _conf_cedo
            return True, ("Entendido, Senhor. "
                          "Não faço nada."), _conf_cedo

    # Luz do quarto automatica (v7.4.4): interruptor
    # local, sem cerebro. So o automatico apos sair;
    # "desliga a luz do quarto" seco continua sendo
    # comando de casa (casa_ha), nao roubado aqui.
    _luz_auto = re.match(
        r"^(liga|ligar|ativa|ativar|desliga|desligar|"
        r"desativa|desativar) (?:o )?(?:desligar )?"
        r"(?:a )?luz do quarto (?:sozinho|sozinha|"
        r"automaticamente|automatico|apos eu sair|"
        r"quando eu sair)$", t) or re.match(
        r"^nao desliga a luz do quarto sozinho$", t)
    if _luz_auto:
        try:
            import casa_ha as _ha_luz_auto
            _ligado_luz = not (
                t.startswith("nao")
                or _luz_auto.group(1).startswith(
                    "des"))
            return True, _ha_luz_auto.\
                definir_luz_quarto_auto(_ligado_luz), {
                "tipo": "luz_quarto_auto",
                "ligado": _ligado_luz}
        except Exception:
            return True, "Entendido, Senhor.", None

    # Correcao de identidade (v7.3.7, frase exata do
    # Carlos: "nao sou yasmin sou o Duda"): local, antes
    # de regras/memoria/cerebro. Volta pra cor dele na
    # hora (acao pro entalho), desculpa curto e aprende
    # (cooldown do rosa + limiar apertado na memoria;
    # cadastro da Yasmin intacto).
    try:
        import tema_cor as _tema_corr
        _correcao = _tema_corr.reconhecer_correcao_identidade(
            original)
    except Exception:
        _correcao = None
    if _correcao:
        estado_corr = {}
        try:
            estado_corr = _tema_corr.registrar_correcao_yasmin()
        except Exception:
            estado_corr = {}
        cor_dele = "verde"
        try:
            cor_dele = _tema_corr.cor_escolhida()
        except Exception:
            pass
        return True, (
            "Desculpa, Duda. Voltei pra sua cor (%s)."
            % cor_dele), {
            "tipo": "correcao_identidade",
            "estado_correcao": estado_corr}

    # Tratamento pedido (v7.4.2, frase exata dele:
    # "me chame de senhor e nao carlos"): local
    # instantaneo, antes de presenca/regras/cerebro.
    # So o tratamento entra ("Senhor"); a negacao
    # nunca vira nome. Conversa comum nao e roubada
    # (parser ancorado em identidade.py).
    try:
        import identidade as _ident_trat
        _pedido_trat = \
            _ident_trat.extrair_pedido_tratamento(original)
    except Exception:
        _pedido_trat = None
    if _pedido_trat:
        try:
            from memoria import (carregar_memoria,
                                 salvar_memoria)
            _dados_trat = carregar_memoria()
            _trat = _pedido_trat["tratamento"]
            if _ident_trat._normalizar(_trat) in (
                    "senhor", "senhora"):
                _trat = _ident_trat.aplicar_tratamento(
                    _dados_trat, _trat)
            else:
                _ident_trat.aplicar_nome_dono(
                    _dados_trat, _trat)
            salvar_memoria(_dados_trat)
            return True, "Fechado, %s." % _trat, {
                "tipo": "tratamento", "tratamento": _trat}
        except Exception:
            pass

    # Correcao de presenca + pergunta de presenca
    # (v7.3.8, prints: "voce disse que sai do quarto mas
    # eu nao sai" caiu no cerebro lento; "Estou no
    # quarto?" no Telegram caiu no cerebro morto). Local
    # instantaneo, Conversa e Telegram, antes de tudo.
    # Generica ("voce errou") so com aviso/ausencia
    # recente — nao rouba conversa comum.
    try:
        import presenca_casa as _pc_corr
        # v7.4.2: olhos pausados pela versao velha
        # (governador) religam na hora que ele pergunta
        # de presenca/contagem/foto; a resposta confessa
        # curto (presenca_casa) em vez de fingir leitura.
        _religou_legado = False
        try:
            import modo_vivo as _mv_legado
            _religou_legado = _mv_legado.obter_modo_vivo(
            ).tentar_religar_olhos_pressao()
        except Exception:
            _religou_legado = False
        # Contagem de pessoas (v7.4.1, print 19:42:
        # "Tem duas pessoas no quarto?" caiu no cerebro
        # morto): local, estado real dos olhos, antes
        # de foto/correcao/pergunta/cerebro.
        # "Abre o olho" (v7.4.2, Telegram 19:57):
        # local instantaneo, singular/plural/typo,
        # antes de contagem/foto/cerebro. Ja abertos:
        # confirma curto sem duplicar (abrir e
        # idempotente). Dormindo/pausado: ordem dele
        # acorda e abre.
        _olhos_int = _pc_corr.reconhecer_olhos_interruptor(
            original)
        if _olhos_int:
            import modo_vivo as _mv_olhos_int
            _servico_olhos = _mv_olhos_int.obter_modo_vivo()
            if _olhos_int.get("abertos") and not \
                    _servico_olhos.ativo:
                try:
                    _servico_olhos.retomar()
                except Exception:
                    pass
            _txt_olhos_int = _servico_olhos.definir_olhos(
                bool(_olhos_int.get("abertos")))
            return True, _txt_olhos_int, {
                "tipo": "olhos_interruptor",
                "abertos": bool(_olhos_int.get("abertos"))}
        # Cameras por comodo (v7.19.2): sala e
        # futuras, mesmo reconhecimento do quarto.
        try:
            import cameras_comodos as _cc_cmd
            _cc_pedido = _cc_cmd.reconhecer_comando(
                original)
        except Exception:
            _cc_cmd = None
            _cc_pedido = None
        if _cc_pedido:
            return True, _cc_cmd.executar_comando(
                _cc_pedido), None
        # YOLO leve local (v7.19.1): pessoas/animais/
        # objetos do quadro; nome so rosto/corpo.
        try:
            import visao_yolo as _vy_cmd
            _yolo_cmd = _vy_cmd.reconhecer_comando(original)
        except Exception:
            _vy_cmd = None
            _yolo_cmd = None
        if _yolo_cmd:
            if _yolo_cmd.get("tipo") == \
                    "visao_yolo_instalar":
                _vy_cmd.DetectorYolo().\
                    garantir_modelo_async()
                return True, (
                    "Baixando o YOLO leve oficial "
                    "(~3,6 MB, conferido), Senhor. "
                    "Ele roda local, sem nuvem."), None
            _olhos_yolo = None
            try:
                import modo_vivo as _mv_yolo
                _olhos_yolo = _mv_yolo.obter_modo_vivo(
                ).estado_olhos()
            except Exception:
                pass
            return True, _vy_cmd.texto_estado(
                _olhos_yolo), None
        # Movimento de pessoa (v7.6.1, "Faz ele
        # detectar movimento"): "tem movimento ai?"
        # local instantaneo, estado real, sem cerebro.
        _movimento = _pc_corr.\
            reconhecer_movimento_pessoa(original)
        if _movimento:
            _olhos_mov = None
            try:
                import modo_vivo as _mv_mov
                _olhos_mov = _mv_mov.obter_modo_vivo(
                ).estado_olhos()
            except Exception:
                _olhos_mov = None
            _txt_mov, _acao_mov = \
                _pc_corr.executar_comando(
                    _movimento, olhos=_olhos_mov,
                    agora=agora)
            return True, _txt_mov, _acao_mov
        _contagem = _pc_corr.reconhecer_contagem_pessoas(
            original)
        if _contagem:
            _olhos_conta = None
            try:
                import modo_vivo as _mv_conta
                _olhos_conta = _mv_conta.obter_modo_vivo(
                ).estado_olhos()
            except Exception:
                _olhos_conta = None
            if _religou_legado:
                _olhos_conta = {
                    "abertos": False,
                    "pausados_pressao": True,
                    "motivo": "pausados pelo governador "
                              "(PC pesado)"}
            _txt_conta, _acao_conta = \
                _pc_corr.executar_comando(
                    _contagem, olhos=_olhos_conta,
                    agora=agora)
            return True, _txt_conta, _acao_conta
        # Correcao do rotulo (v7.4.1, foto: outra pessoa
        # reconhecida como Carlos): "essa pessoa nao
        # sou eu" local, aperta limiar + cooldown do
        # nome Carlos (rosto.py), limpa presenca/
        # contagem ja, cadastro intacto.
        try:
            import rosto as _rosto_corr2
            _corr_rosto = \
                _rosto_corr2.reconhecer_correcao_rosto(
                    original)
        except Exception:
            _corr_rosto = None
        if _corr_rosto:
            try:
                _estado_rosto = \
                    _rosto_corr2.registrar_correcao_rosto()
            except Exception:
                _estado_rosto = {}
            _corr_rosto["estado_correcao"] = _estado_rosto
            _txt_rosto, _acao_rosto = \
                _pc_corr.executar_comando(
                    _corr_rosto, agora=agora)
            return True, _txt_rosto, _acao_rosto
        # Foto pedida (v7.3.9): local, acao pro entalho
        # capturar e mandar pro Telegram pareado. Olhos
        # fechados confessam ja aqui, sem fingir foto.
        _foto_ped = _pc_corr.reconhecer_foto_pedida(
            original)
        if _foto_ped:
            _olhos_foto = None
            try:
                import modo_vivo as _mv_foto
                _olhos_foto = _mv_foto.obter_modo_vivo(
                ).estado_olhos()
            except Exception:
                _olhos_foto = None
            _capturando_foto = isinstance(
                _olhos_foto, dict) and bool(
                    _olhos_foto.get("cedida_para")
                    or _olhos_foto.get(
                        "quadro_fresco")) and not (
                    _olhos_foto.get("dormindo"))
            if isinstance(_olhos_foto, dict) and \
                    _olhos_foto.get("abertos") is False \
                    and not _capturando_foto:
                _res_foto = _pc_corr.executar_foto_pedida(
                    olhos_info=_olhos_foto, agora=agora)
                return True, _res_foto["texto"], None
            _txt_foto, _acao_foto = \
                _pc_corr.executar_comando(
                    _foto_ped, agora=agora)
            return True, _txt_foto, _acao_foto
        _corr_pres = \
            _pc_corr.reconhecer_correcao_presenca(original)
        if _corr_pres and _corr_pres.get("generica") and \
                not _pc_corr.ausencia_recente(agora=agora):
            _corr_pres = None
        if _corr_pres:
            _txt_corr, _acao_corr = \
                _pc_corr.executar_comando(
                    _corr_pres, agora=agora)
            return True, _txt_corr, _acao_corr
        _pergunta_pres = _pc_corr.reconhecer(original)
        if _pergunta_pres and _pergunta_pres.get(
                "tipo") == "olhos_estado":
            _olhos_info = None
            try:
                import modo_vivo as _mv_pres
                _olhos_info = _mv_pres.obter_modo_vivo(
                ).estado_olhos()
            except Exception:
                _olhos_info = None
            if _religou_legado:
                _olhos_info = {
                    "abertos": False,
                    "pausados_pressao": True,
                    "motivo": "pausados pelo governador "
                              "(PC pesado)"}
            _txt_pres, _acao_pres = \
                _pc_corr.executar_comando(
                    _pergunta_pres, olhos=_olhos_info,
                    agora=agora)
            return True, _txt_pres, _acao_pres
    except Exception:
        pass

    # Recado direto pra Muse (v6.8.2): comando local, sem
    # cerebro, ANTES das regras aprendidas — "manda mensagem
    # pra muse falando que ..." e ordem imediata, nao a
    # instrucao de vida permanente (essa nao tem recado
    # explicito e segue pras regras, como antes).
    try:
        import correio as _correio
        _recado = _correio.extrair_recado_muse(original)
    except Exception:
        _recado = None
    if _recado is not None:
        try:
            import modo_vivo as _mv
            return True, _mv.obter_modo_vivo(
            ).enviar_recado_muse(_recado, origem="chat"), None
        except Exception:
            pass
        try:
            import correio as _correio
            if not _recado.strip():
                return True, (
                    "Mando sim, Senhor — mas manda o quê? Diz "
                    "o recado que eu escrevo pra Muse na "
                    "hora."), None
            _resultado = _correio.enviar_recado(
                _recado, agora=agora)
            return True, _correio.texto_recado_resultado(
                _resultado), None
        except Exception:
            return True, (
                "Tentei mandar seu recado pra Muse e algo "
                "tropeçou aqui dentro, Senhor — não juro que "
                "mandei. Tenta de novo."), None

    # Senha no chat nunca (v6.9.2) e atualizar o PC
    # (v6.9.2): antes de instalacao/regras/cerebro --
    # "instala as atualizacoes" e atualizacao, nao pacote
    # chamado "atualizacoes"; a frase do print ("tem 33
    # atualizacoes pendentes atualiza o pc pra mim") nao
    # pode cair no cerebro de novo.
    resultado_token = _comando_token_no_chat(original, t)
    if resultado_token is not None:
        return resultado_token
    resultado_senha = _comando_senha_no_chat(original, t)
    if resultado_senha is not None:
        return resultado_senha
    # Mapa da familia + olhos entrada/saida (v7.3.5):
    # local antes de regras/cerebro. "Onde ta minha
    # mae?" nunca cai no cerebro morto; status busca o
    # servidor da casa em thread no entalho.
    try:
        import presenca_casa as _presenca_casa
        pedido_olhos = _presenca_casa.reconhecer(original)
        if pedido_olhos:
            olhos_info = None
            try:
                import modo_vivo as _mv_olhos
                olhos_info = _mv_olhos.obter_modo_vivo(
                ).estado_olhos()
            except Exception:
                olhos_info = None
            texto_olhos, _acao_olhos = \
                _presenca_casa.executar_comando(
                    pedido_olhos, olhos=olhos_info,
                    agora=agora)
            return True, texto_olhos, None
    except Exception:
        pass
    try:
        import mapa_familia as _mapa_familia
        pedido_mapa = _mapa_familia.reconhecer(original)
        if pedido_mapa:
            texto_mapa, acao_mapa = \
                _mapa_familia.executar_comando(pedido_mapa)
            if texto_mapa or acao_mapa:
                return True, texto_mapa, acao_mapa
    except Exception:
        pass
    # Acordar com o PC (v7.3.2): estado real do autostart
    # e liga/desliga conferido, antes de regras/cerebro.
    try:
        import acordar_pc as _acordar
        pedido_acordar = \
            _acordar.reconhecer_comando_acordar(original)
        if pedido_acordar:
            return True, _acordar.executar_comando_acordar(
                pedido_acordar), None
    except Exception:
        pass
    # Autoatualizacao (v7.1.2) ANTES do PC: "se
    # atualize"/"chegou sua nova versao" e o Ultron,
    # nunca o apt — o print do Telegram nao se repete.
    resultado_fonte_menu = _comando_fonte_menu(original)
    if resultado_fonte_menu is not None:
        return resultado_fonte_menu
    resultado_autoatualizacao = _comando_autoatualizacao(
        original)
    if resultado_autoatualizacao is not None:
        return resultado_autoatualizacao
    # Cor do robozinho/tema (v7.3.4): local, antes de
    # regras/cerebro. "fica rosa" e ordem pra ele, nao
    # conversa sobre cor — nao rouba "o ceu ta azul".
    try:
        import tema_cor as _tema_cor
        pedido_cor = _tema_cor.reconhecer_comando_cor(
            original)
    except Exception:
        pedido_cor = None
    if pedido_cor:
        if pedido_cor["tipo"] == "cor":
            gravada = _tema_cor.salvar_escolha(
                pedido_cor["cor"])
            if not gravada:
                return True, (
                    "Não consegui salvar a cor, Senhor. "
                    "Tenta em Configurações > "
                    "Personalizar."), None
            cadastrada = None
            try:
                import rosto as _rosto_cor
                cadastrada = bool(
                    _rosto_cor.tem_cadastro(nome="Yasmin"))
            except Exception:
                cadastrada = None
            return True, _tema_cor.texto_cor_aplicada(
                gravada,
                yasmin_cadastrada=cadastrada), {
                "tipo": "cor_tema", "cor": gravada}
        if pedido_cor["tipo"] == "yasmin_rosa":
            ligado = bool(pedido_cor["ligado"])
            if not _tema_cor.salvar_yasmin_rosa(ligado):
                return True, (
                    "Não consegui salvar, Senhor. Tenta "
                    "em Configurações > Personalizar."
                    ), None
            return True, (
                "Rosa da Yasmin ligado, Senhor. Só "
                "com certeza alta dela."
                if ligado else
                "Rosa da Yasmin desligado, Senhor. "
                "Fico na sua cor."), {
                "tipo": "yasmin_rosa",
                "ligado": ligado}
        if pedido_cor["tipo"] == "status":
            cor_atual = _tema_cor.cor_escolhida()
            return True, (
                "Sua cor é %s, Senhor."
                % _tema_cor.tons(cor_atual)["nome"].lower(
                )), None
    # v7.10.2: casa/HA/Bluetooth/erros ANTES do
    # PC, sempre (bug real do apt no lugar do HA).
    resultado_casa_v7102 = _comando_casa_v7102(
        original)
    if resultado_casa_v7102 is not None:
        return resultado_casa_v7102
    resultado_atualizacao = _comando_atualizacao_pc(
        original)
    if resultado_atualizacao is not None:
        return resultado_atualizacao

    # Comando copiado (v7.2.9): "roda o que eu copiei",
    # sim/nao/ignora/pergunta — local, antes de regras/
    # instalacao/cerebro. Sim generico so com oferta
    # aguardando (confirmacao de instalacao/atualizacao
    # pendente no entalho continua tendo prioridade).
    resultado_copiado = _comando_copiado(original)
    if resultado_copiado is not None:
        return resultado_copiado

    # Diario/Rotinas em Configuracoes (v7.3.3): abrir a
    # aba pelo chat, local. "mostra o diario" continua
    # resumo em texto (respostas_locais), nao abre tela.
    if re.search(r"\b(abre|abrir|mostra a tela|"
                 r"vai pra|vai para)\b.*\b(diario|"
                 r"diário)\b", t) or t in (
            "tela do diario", "tela do diário"):
        return True, (
            "Abri Configuracoes -> Diario pra voce, "
            "Carlos — o que eu fiz, rede Wi-Fi, "
            "autoevolucao e os interruptores continuam "
            "la, igualzinho."), {"tipo": "abrir_diario", "manter_tela": True}
    # Print do PC/TV (v7.5.5): local, sem cerebro,
    # Conversa e Telegram, so-do-dono (aprovado
    # barrado no telegram_privado/entalho). Manda pro
    # Telegram dele e posta no correio pra Muse.
    # "print" solto e "print da conversa" nao entram
    # (print_tela.reconhecer_print, ancorado).
    # Print de todas as abas (v7.11.5): local do
    # dono, antes do print comum.
    try:
        import print_abas as _print_abas
        pedido_abas = _print_abas.reconhecer(original)
    except Exception:
        pedido_abas = None
    if pedido_abas:
        return True, (
            "Vou passar por todas as minhas abas "
            "tirando print, Senhor — modo clique "
            "temporário pra pílula não fechar no "
            "meio, segredos mascarados, e no fim "
            "volto ao seu modo e posto o pacote no "
            "correio pra Muse."), {
            "tipo": "print_abas"}
    try:
        import print_tela as _print_tela
        pedido_print = _print_tela.reconhecer_print(
            original)
    except Exception:
        pedido_print = None
    if pedido_print:
        mostrar_print = pedido_print.get("mostrar") or ""
        if mostrar_print == "pilula":
            frase_print = ("Abrindo a pílula e "
                           "capturando o print, Senhor.")
        elif mostrar_print == "painel":
            frase_print = ("Abrindo o painel Início e "
                           "capturando o print, Senhor.")
        else:
            frase_print = (
                "Capturando o print da tela %s, Senhor."
                % ("da TV"
                   if pedido_print["alvo"] == "tv"
                   else "do PC"))
        return True, frase_print, {
            "tipo": "print_tela",
            "alvo": pedido_print["alvo"],
            "mostrar": mostrar_print}
    # Rota local da casa (v7.9.8, prioridade
    # absoluta): aprender/inventario/conectar/
    # diagnostico do assistente da casa NUNCA abre
    # app de TV nem cai no cerebro. 'conecta no
    # home assist' era o app "Conecta" na TV.
    # So abre app na TV pedido explicito de TV/app
    # ('abre o youtube na tv', 'abre o conecta na
    # tv'), que casa_rota devolve None.
    # v7.10.1: rede Wi-Fi/cabo dele antes do
    # Roku/casa/TV (inventario leve mDNS/SSDP+ARP,
    # conhecido x novo, conectar legitimo via HA
    # so com sim). v7.10.7: Roku despausado — a
    # rede nao intercepta Roku/tv da sala, quem
    # manda e o casa_roku logo abaixo.
    # v7.16.5: tailscale antes de rede/rota da casa
    # ('instala o tailscale na casa' era roubado
    # pela rota da pagina e caia no silencio).
    # v7.17.9: 'conecta tudo'/Tailscale DESTE PC
    # antes da casa (casa ja conectada nao se toca).
    try:
        import conecta_tudo as _ct_cmd
        _pedido_ct_cmd = _ct_cmd.reconhecer(original)
    except Exception:
        _pedido_ct_cmd = None
    if _pedido_ct_cmd:
        if _pedido_ct_cmd.get("acao") == "negado":
            return True, ("Beleza, Senhor. Não "
                          "conecto nada agora."), None
        return True, ("Conectando tudo, Senhor — "
                      "PC na sua rede privada e "
                      "porta direta com a Muse…"), {
            "tipo": "conecta_tudo",
            "pedido": _pedido_ct_cmd}
    try:
        import casa_tailscale as _ts_cmd
        _pedido_ts_cmd = _ts_cmd.reconhecer(original)
    except Exception:
        _pedido_ts_cmd = None
    if _pedido_ts_cmd:
        if _pedido_ts_cmd.get("acao") == "negado":
            return True, ("Beleza, Senhor. Não "
                          "instalo o Tailscale "
                          "agora."), None
        _ack_ts_cmd = {
            "instalar": "Instalando o tailscale "
                        "na casa, Senhor",
            "consulta": "Conferindo o tailscale "
                        "na casa, Senhor…",
            "abrir_link": "Abrindo o link do "
                          "tailscale no navegador, "
                          "Senhor…",
            "enviar_link_telegram":
                "Mandando o link do tailscale "
                "pro seu Telegram, Senhor…",
            "parar": "Parando o tailscale da "
                     "casa, Senhor…",
            "desinstalar": "Desinstalando o "
                           "tailscale da casa, "
                           "Senhor…",
        }.get(_pedido_ts_cmd.get("acao"),
              "Cuidando do tailscale na casa, "
              "Senhor…")
        return True, _ack_ts_cmd, {
            "tipo": "tailscale_casa",
            "pedido": _pedido_ts_cmd}
    try:
        import rede_inventario as _rede_cmd
        _pedido_rede = _rede_cmd.reconhecer(original)
    except Exception:
        _pedido_rede = None
    if _pedido_rede:
        if _pedido_rede.get("negado"):
            return True, ("Beleza, Senhor. Não mexo "
                          "nisso."), None
        _frase_rede = {
            "rede_inventario": "Procurando na sua "
                               "rede, Senhor — só o "
                               "anunciado, um instante.",
            "rede_novos": "Conferindo aparelho novo "
                          "na rede, Senhor — um "
                          "instante.",
            "rede_conectar": "Olhando esse aparelho "
                             "na rede, Senhor — um "
                             "instante.",
            "rede_guia": "Olhando esse aparelho na "
                         "rede, Senhor — um instante.",
            "rede_conhecido": "Marcando conhecido, "
                              "Senhor — um instante.",
            "rede_estado": "Conferindo na rede, "
                           "Senhor — um instante.",
        }.get(_pedido_rede.get("acao"),
              "Olhando sua rede, Senhor — um instante.")
        return True, _frase_rede, {
            "tipo": "casa_rota_pagina",
            "pedido": _pedido_rede,
            "manter_tela": True}
    # v7.9.9: Roku da sala antes da rota da casa
    # e da TV ('conecta o roku no home assist').
    try:
        import casa_roku as _roku_cmd
        _pedido_roku = _roku_cmd.reconhecer(original)
    except Exception:
        _pedido_roku = None
    if _pedido_roku:
        if _pedido_roku.get("negado"):
            return True, ("Beleza, Senhor. Não mexo "
                          "nisso."), None
        return True, ("Olhando o Roku da sala, "
                      "Senhor — um instante."), {
            "tipo": "casa_rota_pagina",
            "pedido": _pedido_roku,
            "manter_tela": True}
    try:
        import casa_rota as _rota_casa
        _pedido_rota = _rota_casa.reconhecer(original)
    except Exception:
        _pedido_rota = None
    if _pedido_rota:
        if _pedido_rota.get("negado"):
            return True, ("Beleza, Senhor. Não mexo "
                          "nisso."), None
        _frase_rota = {
            "aprender_casa": "Aprendendo a casa, "
                             "Senhor — um instante.",
            "inventario": "Lendo o inventário da "
                          "casa, Senhor — um "
                          "instante.",
            "conectar_casa": "Conectando no "
                             "assistente da casa, "
                             "Senhor — um instante.",
            "diagnostico_casa": "Diagnosticando o "
                                "assistente da "
                                "casa, Senhor — um "
                                "instante.",
        }.get(_pedido_rota.get("acao"),
              "Olhando a casa, Senhor — um instante.")
        return True, _frase_rota, {
            "tipo": "casa_rota_pagina",
            "pedido": _pedido_rota,
            "manter_tela": True}
    # App na TV (v7.5.5, destino ampliado v7.7.1):
    # "abre o youtube na tv", "home assist abre o
    # youtube" e "pede pro assistente da casa abrir
    # youtube" sao da TV Philips pelo ADB pareado,
    # ANTES do YouTube da Musica
    # no PC (o bug: o bloco do PC rodava primeiro e
    # ignorava o "na tv"). Catalogo fechado do tv.py
    # (youtube/spotify/musica/netflix, ADB primeiro
    # v7.6.6); app fora do catalogo segue no caminho
    # da casa validado, "toca X no youtube da tv"
    # segue no caminho antigo com busca. O pedido
    # dele e a confirmacao; o entalho executa em
    # thread e so diz que abriu lendo o app em foco.
    # v7.6.8: apps da TV aprendidos + controle com
    # microfone (limite honesto, sem fingir escuta).
    try:
        import tv_apps as _tv_apps
        pedido_apps = _tv_apps.reconhecer_apps_tv(
            original)
    except Exception:
        pedido_apps = None
    if pedido_apps:
        if pedido_apps["tipo"] == "controle_mic":
            return True, _tv_apps.texto_controle_mic(), None
        if pedido_apps.get("negado"):
            return True, (
                "Beleza, Senhor, não listo os apps "
                "da TV."), None
        return True, (
            "Lendo o inventário da TV, Senhor — "
            "assistente da casa + reserva ADB no "
            "quarto."), {
            "tipo": "apps_tv",
            "alvo": pedido_apps.get("alvo") or "",
            "completo": bool(
                pedido_apps.get("completo"))}
    try:
        import tv as _tv_app
        pedido_app_tv = _tv_app.reconhecer_abrir_app_tv(
            original)
    except Exception:
        pedido_app_tv = None
    if pedido_app_tv:
        return True, (
            "Abrindo %s na TV%s, Senhor — caminho "
            "anunciado do assistente da casa "
            "primeiro, conferindo o efeito."
            % (pedido_app_tv["nome"],
               " do quarto" if pedido_app_tv.get(
                   "alvo") == "quarto"
               else " da sala" if pedido_app_tv.get(
                   "alvo") == "sala" else "")), {
            "tipo": "abrir_app_tv",
            "app": pedido_app_tv["app"],
            "nome": pedido_app_tv["nome"],
            "alvo": pedido_app_tv.get("alvo") or ""}
    # Resposta curta ao "Quarto ou sala?" (v7.7.4):
    # escolha vira padrao lembrado.
    if t in ("quarto", "no quarto", "philips",
             "na philips", "tv do quarto", "sala",
             "na sala", "roku", "no roku",
             "tv da sala"):
        try:
            import casa_ha as _casa_dest
            pendente = _casa_dest.destino_pendente()
        except Exception:
            pendente = ""
        if pendente:
            destino = ("sala" if t in (
                "sala", "na sala", "roku", "no roku",
                "tv da sala") else "quarto")
            try:
                _casa_dest.definir_destino_padrao(
                    destino)
            except Exception:
                pass
            chave = re.sub(r"[^a-z0-9]+", "",
                           pendente.lower())
            return True, (
                "Fechado, Senhor: %s %s pelo "
                "assistente da casa."
                % (pendente,
                   "na sala" if destino == "sala"
                   else "no quarto")), {
                "tipo": "abrir_app_tv", "app": chave,
                "nome": pendente, "alvo": destino}
    # Trava v7.7.1: app do catalogo + destino TV/
    # assistente da casa dito, mas frase fora do
    # reconhecedor ancorado (ex.: dois pedidos numa
    # frase): confessa curto e pede a frase curta —
    # NUNCA abre Musica/YouTube no PC nesses casos.
    # "abre o video ... na tv" (busca) e "toca X"
    # seguem no caminho de sempre.
    if re.search(r"\b(abre|abrir|abra)\b", t) \
            and re.search(
                r"\b(youtube|netflix|spotify)\b", t) \
            and re.search(
                r"\b(tv|televisao|philips)\b"
                r"|home ?assist|assistente da casa"
                r"|cerebro da casa", t) \
            and not re.search(
                r"\b(video|filme|toca|tocar)\b", t):
        return True, (
            "Não abri no PC, Senhor: isso é da TV. "
            "Diz curto 'abre o youtube na tv' que eu "
            "abro na Philips."), None
    # YouTube dentro da Musica (v7.3.3): abrir a pagina
    # YouTube da Musica pelo chat. "toca X no youtube"
    # segue nos fluxos de musica de sempre. So sem
    # destino TV/assistente da casa (v7.7.1).
    if re.search(r"\b(abre|abrir|vai pra|vai para)\b.*"
                 r"\b(youtube|navegador)\b", t):
        return True, (
            "Abri o YouTube dentro da Musica pra voce, "
            "Carlos — sem login aqui dentro; busca e "
            "toca por la, ou diz o que quer ouvir."), {
            "tipo": "abrir_youtube_musica",
            "manter_tela": True}
    # Casa fora do menu (v7.3.3): acesso pelo chat, na
    # secao certa. "liga a tv" etc. seguem no casa_ha.
    _secao_casa = None
    if re.search(r"\b(abre|abrir|vai pra|vai para|"
                 r"mostra a tela)\b.*\b(casa|home "
                 r"assistant)\b", t):
        _secao_casa = 0
    elif re.search(r"\b(abre|abrir)\b.*\b(auditoria|"
                   r"wifi|wi-fi)\b", t):
        _secao_casa = 1
    elif re.search(r"\b(abre|abrir)\b.*\bsensores\b",
                   t):
        _secao_casa = 2
    if _secao_casa is not None:
        return True, (
            "Abri a Casa, Senhor."), {
            "tipo": "abrir_casa", "secao": _secao_casa,
            "manter_tela": True}
    if re.search(r"\b(abre|abrir|vai pra|vai para)\b.*"
                 r"\b(rotinas?)\b", t):
        return True, (
            "Abri Configuracoes -> Rotinas pra voce, "
            "Carlos — criar/editar e ligar/desligar "
            "continuam la, e os gatilhos valem aqui na "
            "Conversa e no Telegram."), {
            "tipo": "abrir_rotinas",
            "manter_tela": True}

    # v7.1.8 (pacote "pegue tudo e melhore"): rotinas por
    # palavra-gatilho, modo discreto, saude do PC, criacoes
    # e Casa — deterministicos, antes de regras/memoria/
    # respostas/cerebro. A acao volta pro entalho executar
    # (mesmo caminho Conversa e Telegram).
    try:
        import rotinas_gatilho as _rg
        gestao = _rg.reconhecer_gestao(original)
        if gestao:
            if gestao["tipo"] == "listar":
                return True, _rg.texto_lista(), None
            if gestao["tipo"] == "criar_na_tela":
                return True, (
                    "Abri Configuracoes -> Rotinas pra "
                    "voce, Senhor — la voce escolhe as "
                    "acoes por botoes e ve o catalogo "
                    "seguro. Depois e so dizer a "
                    "frase-gatilho aqui."), {
                    "tipo": "abrir_rotinas",
            "manter_tela": True}
            if gestao["tipo"] == "apagar":
                _ok, texto_g, _r = _rg.apagar(gestao["alvo"])
                return True, texto_g, None
            _ok, texto_g, _r = _rg.alternar(
                gestao["alvo"],
                ligada=(gestao["tipo"] == "ligar"))
            return True, texto_g, None
        rotina = _rg.reconhecer(original)
        if rotina:
            return True, (
                "Rotina '%s' disparada, Senhor — executando "
                "na ordem." % rotina["nome"]), {
                    "tipo": "rotina_gatilho",
                    "rotina": rotina}
    except Exception:
        pass
    try:
        import modo_discreto as _md
        pedido_discreto = _md.reconhecer(original)
        if pedido_discreto:
            return True, "", {
                "tipo": "modo_discreto",
                "pedido": pedido_discreto["tipo"]}
    except Exception:
        pass
    # v7.11.2: diagnostico/otimiza/desfaz do PC sao
    # comandos LOCAIS deterministicos antes do cerebro:
    # funcionam com Groq rejeitado/sem cerebro (erro
    # real 10:03-10:05: 'diagnostico do pc' caiu no
    # cerebro morto). Otimizar so com sim dele.
    try:
        import diagnostico_pc as _diag_pc
        pedido_pc = _diag_pc.reconhecer(original)
        if pedido_pc:
            if pedido_pc["tipo"] == "pc_negado":
                return True, ("Não mexi em nada do PC, "
                              "Senhor — como o senhor "
                              "mandou."), None
            if pedido_pc["tipo"] == \
                    "diagnostico_camera":
                import camera_diag as _cd_cmd
                return True, _cd_cmd.\
                    texto_diagnostico(), None
            if pedido_pc["tipo"] == "diagnostico_pc":
                return True, _diag_pc.texto_diagnostico(), \
                    None
            if pedido_pc["tipo"] in (
                    "instalar_zram", "remover_zram"):
                # v7.11.5 erro real: zram caia no
                # default otimizar abaixo (loop).
                import zram_pc as _zram_cmd
                return True, _zram_cmd.plano_texto(
                    pedido_pc["tipo"]), {
                    "tipo": pedido_pc["tipo"],
                    "precisa_confirmar": True}
            if pedido_pc["tipo"] == "status_zram":
                import zram_pc as _zram_cmd
                return True, _zram_cmd.texto_status(), \
                    None
            if pedido_pc["tipo"] == \
                    "desfazer_otimizacao":
                return True, ("Desfazendo a otimização "
                              "leve, Senhor — ajustes e "
                              "quarentena de volta."), {
                    "tipo": "desfazer_otimizacao"}
            return True, _diag_pc.plano_texto(), {
                "tipo": "otimizar_pc_leve",
                "precisa_confirmar": True}
    except Exception:
        # Mesmo tropecando, comando de PC conhecido
        # nunca cai no cerebro: confessa local.
        try:
            import diagnostico_pc as _diag_pc2
            if _diag_pc2.reconhecer(original):
                return True, ("Tropecei no diagnóstico "
                              "local, Senhor — mas é "
                              "comando meu, sem cérebro. "
                              "Tenta de novo daqui a "
                              "pouco."), None
        except Exception:
            pass
    try:
        import saude_pc as _saude
        if _saude.reconhecer(original):
            return True, _saude.texto_saude(), None
    except Exception:
        pass
    # Sensores da casa (v7.2.2): estado/silencio/ajuda sao
    # locais e imediatos, antes de casa/regras/cerebro.
    try:
        import sensores_casa as _sensores
        pedido_sensor = _sensores.reconhecer(original)
        if pedido_sensor:
            texto_sensor = _sensores.executar_chat(
                pedido_sensor)
            if texto_sensor:
                return True, texto_sensor, None
    except Exception:
        pass
    # Skills aprendidas (v7.2.4): listar/abrir/importar
    # (com link) sao locais; instalar so na tela, com previa.
    try:
        import skills_importador as _skills
        resultado_skills = _skills.reconhecer_comando_skills(
            original)
        if resultado_skills is not None:
            return resultado_skills
    except Exception:
        pass
    # Catalogo de assistente (v7.5.2, ideias do HA/
    # OVOS/Rhasspy surrupiadas com credito): ajuda,
    # saudacao, chuva, status do PC, IP e fechar
    # programa conhecido (com sim). Local, ancorado.
    try:
        import comandos_assistente as _assist
        _pedido_assist = _assist.reconhecer(original)
        if _pedido_assist:
            _txt_assist, _acao_assist = \
                _assist.executar(_pedido_assist,
                                 agora=agora)
            if _txt_assist:
                return True, _txt_assist, _acao_assist
    except Exception:
        pass
    # Casa viva (v7.3.1): TV/volume/ligados pelo Home
    # Assistant, local antes do cerebro, executado em
    # thread no entalho. "Abaixa o volume" sem "da TV"
    # so e da casa com HA pronto (token + TV conhecida);
    # senao cai no volume do PC de sempre, sem roubar.
    try:
        import casa_ha as _casa
        pedido_casa = _casa.reconhecer_casa(original)
        if pedido_casa:
            if pedido_casa.get("ambiguo") and not \
                    _casa.ha_pronto_local():
                pedido_casa = None
            elif pedido_casa["tipo"] == "conectar_ha":
                # v7.3.4: abre Casa > Home Assistant e
                # confere a conexao de verdade em
                # thread (estado real + guia do token),
                # local sem cerebro.
                _rotulo_casa = pedido_casa.get(
                    "rotulo") or "Casa"
                return True, (
                    "Conferindo o assistente da casa, "
                    "Senhor."
                    if _rotulo_casa
                    == "assistente da casa"
                    else "Conferindo a Casa, Senhor."), {
                    "tipo": "conectar_casa_ha",
                    "rotulo": _rotulo_casa,
                    "manter_tela": True}
            elif pedido_casa["tipo"] in (
                    "mostrar_botao_reiniciar",
                    "perguntar_reiniciar"):
                # v7.9.6: procurar/mostrar o botao
                # NUNCA arma confirmacao; casa
                # ambiguo pergunta HA x host.
                if pedido_casa["tipo"] == \
                        "perguntar_reiniciar":
                    return True, (
                        "Reiniciar a casa é o "
                        "completo sempre, Senhor; "
                        "só o Home Assistant é "
                        "'reinício rápido'. Não "
                        "armei nada."), None
                try:
                    import casa_pagina as _cp_botao
                    return True, _cp_botao.\
                        _texto_mostrar_botao(
                            pedido_casa.get("alvo")
                            or "ha"), None
                except Exception:
                    return True, (
                        "Fica em Configurações → "
                        "Sistema → Reiniciar, Senhor. "
                        "Não reiniciei nem armei "
                        "nada."), None
            elif pedido_casa["tipo"] == \
                    "tipos_reinicios_casa":
                # v7.13.4: explica os tipos, nao
                # arma confirmacao nenhuma.
                return True, _casa.\
                    texto_tipos_reinicios_casa(), None
            elif pedido_casa["tipo"] == "reiniciar_ha":
                # v7.3.7+v7.13.4: so com o "sim"
                # separado dele; HA x host completo
                # x desligar distinguidos. Sem
                # confirmacao, nenhuma chamada.
                _alvo_rein = pedido_casa.get(
                    "alvo") or "ha"
                if _alvo_rein not in (
                        "ha", "host",
                        "desligar_host"):
                    _alvo_rein = "ha"
                return True, _casa.\
                    texto_confirmacao_reiniciar(
                        pedido_casa), {
                    "tipo": "reiniciar_ha",
                    "alvo": _alvo_rein,
                    "precisa_confirmar": True}
            elif pedido_casa["tipo"] == \
                    "descoberta_propria" and \
                    pedido_casa.get("acao") == "retomar":
                return True, (
                    "Retomar a descoberta própria, "
                    "Senhor? Vou só escutar o que o "
                    "aparelho anuncia na rede de "
                    "casa, sem invadir privacidade "
                    "de ninguém. Diz 'sim' que eu "
                    "retomo."), {
                    "tipo": "descoberta_propria",
                    "pedido": dict(
                        pedido_casa, confirmado=True),
                    "precisa_confirmar": True}
            elif pedido_casa["tipo"] == "estado_ha":
                return True, "", {"tipo": "casa_estado"}
            elif pedido_casa["tipo"] == "casa_luz" and \
                    pedido_casa.get("acao") == "desligar" \
                    and not pedido_casa.get("alvo"):
                # Apagar TODAS as luzes muda estado:
                # so com o sim dele (v7.5.2).
                return True, (
                    "Apagar todas as luzes da casa, "
                    "Senhor? Diz 'sim' que eu apago e "
                    "confiro."), {
                    "tipo": "casa_luz",
                    "pedido": pedido_casa,
                    "precisa_confirmar": True}
            elif pedido_casa["tipo"] == \
                    "tailscale_casa":
                # v7.16.5: ack imediato, nunca
                # silencio (reteste 22:36: 90s mudo;
                # tipo faltava no conjunto thread).
                _ack_ts = {
                    "instalar": "Instalando o "
                        "tailscale na casa, Senhor",
                    "consulta": "Conferindo o "
                        "tailscale na casa, Senhor…",
                    "abrir_link": "Abrindo o link "
                        "do tailscale no "
                        "navegador, Senhor…",
                    "enviar_link_telegram":
                        "Mandando o link do "
                        "tailscale pro seu "
                        "Telegram, Senhor…",
                    "parar": "Parando o tailscale "
                        "da casa, Senhor…",
                    "desinstalar": "Desinstalando o "
                        "tailscale da casa, Senhor…",
                }.get(pedido_casa.get("acao"),
                      "Cuidando do tailscale na "
                      "casa, Senhor…")
                return True, _ack_ts, {
                    "tipo": "tailscale_casa",
                    "pedido": pedido_casa}
            elif pedido_casa["tipo"] == "cena_cheguei":
                return True, "", {"tipo": "cena_cheguei"}
            elif pedido_casa["tipo"] == \
                    "terminal_casa":
                return True, _casa.\
                    texto_ack_terminal_casa(
                        pedido_casa.get("acao")), {
                    "tipo": "terminal_casa",
                    "pedido": pedido_casa}
            elif pedido_casa["tipo"] == "olhos_casa":
                # v7.13.8 (bug 18:42): ack imediato na
                # Conversa tambem; o relatorio final
                # vem da thread da casa.
                return True, _casa.\
                    texto_ack_olhos_casa(
                        pedido_casa.get("acao")), {
                    "tipo": "olhos_casa",
                    "pedido": pedido_casa}
            else:
                return True, "", {
                    "tipo": pedido_casa["tipo"],
                    "pedido": pedido_casa}
    except Exception:
        pass
    # Auditoria Wi-Fi defensiva (v7.2.1): deterministica,
    # antes de regras/memoria/cerebro. Ataque pedido no
    # chat recebe recusa local com alternativa defensiva;
    # auditoria so roda (em thread no entalho) na rede
    # marcada + confirmada — a trava mora no motor.
    try:
        import auditoria_wifi as _aw
        pedido_wifi = _aw.reconhecer(original)
        if pedido_wifi:
            tipo_wifi = pedido_wifi["tipo"]
            if tipo_wifi == "recusa":
                return True, _aw.texto_recusa(), None
            if tipo_wifi == "defesa":
                return True, _aw.texto_defesa(), None
            if tipo_wifi == "wifit3_info":
                return True, _aw.texto_wifit3_info(), None
            if tipo_wifi == "adaptador":
                return True, "", {"tipo": "auditoria_wifi",
                                  "pedido": "adaptador"}
            if tipo_wifi == "marcar_rede":
                return True, "", {"tipo": "auditoria_wifi",
                                  "pedido": "marcar"}
            if tipo_wifi == "carta":
                return True, "", {"tipo": "auditoria_wifi",
                                  "pedido": "carta"}
            if tipo_wifi == "wifit3":
                return True, "", {
                    "tipo": "auditoria_wifi",
                    "pedido": "wifit3",
                    "confirmado": bool(
                        pedido_wifi.get("confirmado"))}
            return True, "", {
                "tipo": "auditoria_wifi",
                "pedido": "auditar",
                "confirmado": bool(
                    pedido_wifi.get("confirmado"))}
    except Exception:
        pass
    try:
        import criacoes as _criacoes
        pedido_criacao = _criacoes.reconhecer(original)
        if pedido_criacao:
            return True, (
                "Deixa comigo, Senhor — vou gerar %s e "
                "guardar em ~/Ultron-criacoes. Nao executo "
                "nada sem seu sim." % (
                    "a pagina" if pedido_criacao["tipo"]
                    == "pagina" else "o script")), {
                    "tipo": "criar_arquivo",
                    "criacao": pedido_criacao}
    except Exception:
        pass

    # O que ele fez/criou + correcao de nome + desfaz isso
    # (v7.1.1): local e verdadeiro, antes de nomear/regras/
    # memoria/cerebro inventarem nome de pasta.
    resultado_explicacao = \
        _comando_explicacao_correcao_desfazer(
            original, agora=agora)
    if resultado_explicacao is not None:
        return resultado_explicacao

    # Nomear aparelho/casa + sede de sabedoria (v6.9.9):
    # antes de instalacao/regras/aprender/respostas, pra
    # "anota como computador principal" nao virar nota nem
    # "nao vi o final 116".
    resultado_nomear = _comando_nomear_aparelho(original, t)
    if resultado_nomear is not None:
        return resultado_nomear
    resultado_sabedoria = _comando_sabedoria(original, t)
    if resultado_sabedoria is not None:
        return resultado_sabedoria
    resultado_v726 = _comando_v726(original, t)
    if resultado_v726 is not None:
        return resultado_v726
    resultado_v725 = _comando_v725(original, t)
    if resultado_v725 is not None:
        return resultado_v725

    # Manchete do letreiro (v7.1.3): "abre essa
    # noticia" e local e imediato, antes de TV/regras/
    # cerebro inventarem um link.
    resultado_noticia = _comando_abrir_noticia(original)
    if resultado_noticia is not None:
        return resultado_noticia
    # Pergunta de noticia e viagem (v7.1.3): pesquisa
    # de verdade em thread, sem inventar.
    try:
        import pesquisa as _pesq
        pergunta = _pesq.reconhecer_pergunta_noticia(
            original)
        if pergunta:
            return True, (
                "Deixa eu procurar nos jornais que "
                "catalogo, Senhor — um instante."), {
                    "tipo": "pesquisar_noticia",
                    "consulta": pergunta["consulta"],
                    "rotulo": pergunta["rotulo"]}
        viagem = _pesq.reconhecer_viagem(original)
        if viagem and viagem.get("falta"):
            return True, (
                "Consigo conferir previsão e trajeto, "
                "Carlos — só me diz %s."
                % " e ".join(viagem["falta"])), None
        if viagem:
            return True, (
                "Conferindo a previsão e o trajeto pra "
                "você, Senhor — um instante."), {
                    "tipo": "previsao_viagem",
                    "data": viagem["data"],
                    "destino": viagem["destino"]}
    except Exception:
        pass
    try:
        import letreiro as _let_gosto
        if _let_gosto.reconhecer_pedido_jornais(original):
            return True, _let_gosto.texto_catalogo_jornais(), None
        if _let_gosto.reconhecer_pedido_gosto(original):
            texto_gosto = _let_gosto.texto_gosto_aprendido()
            return True, (texto_gosto or (
                "Ainda estou aprendendo seu gosto de "
                "notícia, Senhor — clica, lê e abre "
                "matérias comigo n'O Jornal do Dia que "
                "eu vou notando o que você procura e "
                "destaco mais disso, sem esconder o "
                "resto.")), None
    except Exception:
        pass

    # TV pelo caminho aberto (v6.9.9): "toca Sin Pijama no
    # YouTube da TV" antes do toca-Spotify; acao em thread.
    try:
        import tv as _tv
        pedido_tv = _tv.reconhecer_pedido_tv(original)
    except Exception:
        pedido_tv = None
    try:
        import tv as _tv2
        if _tv2.reconhecer_aceite_tv(original):
            return True, (
                "Boa, Senhor — retomando pelo caminho "
                "oficial agora que você aceitou na tela "
                "dela."), {"tipo": "retomar_tv"}
        if "pareamento" in t and "tv" in t and any(
                p in t for p in ("estado", "pareou",
                                 "como ta", "como esta")):
            return True, _tv2.texto_estado_pareamento(), None
    except Exception:
        pass
    if pedido_tv:
        if pedido_tv.get("configurar"):
            return True, (
                "TV agora é só pelo assistente da "
                "casa, Senhor — sem pareamento "
                "direto. Confere a Philips e o "
                "Roku nele (Casa > TVs)."
            ), {"tipo": "configurar_tv"}
        busca_tv = pedido_tv.get("busca") or ""
        alvo_tv = ("sala" if re.search(
                       r"\b(sala|roku|rocu)\b", t)
                   else "quarto" if re.search(
                       r"\b(quarto|philips)\b", t)
                   else "")
        return True, (
            "Deixa comigo, Senhor: abrindo o "
            "YouTube na TV pelo assistente da "
            "casa%s."
            % ((" pra '%s'" % busca_tv)
               if busca_tv else "")
        ), {"tipo": "tocar_tv", "busca": busca_tv,
            "alvo": alvo_tv}

    # Abrir programa instalado (v7.2.7): local, sem
    # cerebro, antes de instalacao/regras. "abre o
    # ventoy pra mim" nunca espera cerebro nem chave.
    resultado_abrir = _comando_abrir_programa(original)
    if resultado_abrir is not None:
        return resultado_abrir

    # Instalar/conectar/descobrir (v6.8.4): ordem imediata
    # local, sem cerebro, antes das regras aprendidas (senao
    # "instala o kdeconnect" podia virar regra). Recado pra
    # Muse ja saiu acima: recado com "instala" dentro e
    # carta, nao instalacao.
    resultado_instalacao = _comando_instalacao(original)
    if resultado_instalacao is not None:
        return resultado_instalacao

    # Regras aprendidas (v6.7.13): listar/apagar regra e
    # correcao de comportamento/preferencia viram regra
    # guardada (regras_aprendidas.txt), antes de virar fato
    # solto na memoria. Comando imediato ("para de mexer")
    # nao entra: detectar_correcao ja exclui.
    try:
        import regras_aprendidas as _regras
        resposta_regras = _regras.processar_comando_regras(
            original)
        if resposta_regras:
            return True, resposta_regras, None
        correcao = _regras.processar_correcao(original)
        if correcao:
            return True, correcao, None
    except Exception:
        pass

    # Reflexao (v6.7.13): "reflete sobre hoje" roda em thread
    # no entalho (pode chamar o cerebro), sem travar a tela.
    try:
        import reflexao as _reflexao
        if _reflexao.eh_pedido_reflexao(original):
            return (True,
                    "Com prazer, Senhor. Vou rever meu Diário "
                    "e nossas conversas de hoje com calma — "
                    "onde falhei, o que podia ser mais rápido "
                    "e o que aprendi. Já volto com as "
                    "conclusões.",
                    {"tipo": "reflexao"})
    except Exception:
        pass

    # Pedido de memoria (v6.7.7): juntar nos ("junte Filha e
    # Yasmin", "o filha e yasmin estao separados junte os
    # dois"), corrigir/organizar e apagar lembranca executam
    # local, ANTES de diario/Modo Vivo/cerebro. Se nao for
    # pedido de memoria, devolve None e o fluxo segue normal.
    try:
        from memoria import processar_pedido_memoria
        pedido = processar_pedido_memoria(original)
    except Exception:
        pedido = None
    if pedido:
        return (True, pedido["resposta"],
                {"tipo": "memoria_aprendida",
                 "selecionar_id": pedido.get("principal_id")})

    # Reiniciar o Ultron (v6.7.4): comando simples, sem cerebro,
    # pelo mesmo caminho robusto do botao. A resposta entra na
    # Conversa ANTES de reiniciar (o entalho agenda a acao).
    # "reinicia o pc/computador/roteador..." nao e aqui: segue o
    # fluxo normal, nunca reinicia o Ultron por engano.
    # Autoevolucao (v6.7.7): "pensa em como voce pode melhorar"
    # gera 3 ideias com o cerebro -- roda em thread no entalho
    # (acao autoevolucao), pra nao travar a tela esperando LLM.
    # Liga/desliga e lista de ideias sao locais e imediatos.
    try:
        import autoevolucao as _autoevolucao
        if _autoevolucao.eh_pedido_autoevolucao(original) \
                and "autoevolu" not in t:
            return (True,
                    "Deixa eu pensar em como melhorar, Senhor — "
                    "revisando meu Diário, memória, cérebros, PC "
                    "e desempenho. Já volto com 3 ideias.",
                    {"tipo": "autoevolucao"})
    except Exception:
        pass

    # Erro do reinicio (v6.7.8): mostra o log na Conversa,
    # sem ele cacar arquivo. Antes do "reinicia" generico.
    try:
        import reiniciar as _reiniciar
        if _reiniciar.eh_pedido_erro_reinicio(original):
            return (True, _reiniciar.texto_erro_reinicio(),
                    None)
    except Exception:
        pass

    # Cadastrar desconhecido pela foto do vigia (v6.7.8):
    # "esse é meu pai" / "cadastra esse como <nome>".
    resultado_desconhecido = _comando_cadastrar_desconhecido(
        original, t)
    if resultado_desconhecido is not None:
        return resultado_desconhecido

    # Duvida reinicio x visual (v7.2.3): pergunta nao
    # vira ordem de reiniciar; responde local.
    try:
        import reiniciar as _reiniciar_duvida
        if _reiniciar_duvida.eh_duvida_reinicio_visual(
                original):
            return (True,
                    _reiniciar_duvida.
                    texto_duvida_reinicio_visual(),
                    None)
    except Exception:
        pass

    # Desligar o Ultron (v7.10.8): 'desliga' solto e
    # ele mesmo com sim — antes do fluxo antigo que
    # lia 'desliga' como desligar o PC em 30 min.
    # Luz/TV/PC/dorme nao entram (ver funcao).
    resultado_desinstalar = _comando_desinstalar(original)
    if resultado_desinstalar is not None:
        return resultado_desinstalar

    resultado_desligar = _comando_desligar_ultron(t)
    if resultado_desligar is not None:
        return resultado_desligar

    resultado_reiniciar = _comando_reiniciar(t)
    if resultado_reiniciar is not None:
        return resultado_reiniciar

    # Autoconserto (v6.7.4): "arruma o mapa", "o seu mapa nao
    # esta atualizando consegue arrumar?", "se conserta" —
    # executa local, sem cerebro, e relata na Conversa.
    resultado_conserto = _comando_autoconserto(t)
    if resultado_conserto is not None:
        return resultado_conserto

    # Lixeira + reconhecimento de rosto (v6.7.2): comando simples
    # executa na hora, sem cerebro e sem esperar ninguem.
    resultado_lixeira = _comando_lixeira(t)
    if resultado_lixeira is not None:
        return resultado_lixeira[0], resultado_lixeira[1], None
    resultado_rosto = _comando_rosto(original, t)
    if resultado_rosto is not None:
        return resultado_rosto

    # Papel de parede (v6.7.11): local, antes de aprender
    # (senao 'esta na pasta fotos 1.jpg' virava fato solto).
    resultado_papel = _comando_papel_parede(original, t)
    if resultado_papel is not None:
        return resultado_papel

    # Acao local imediata (v6.7.16): brilho e volume executam
    # ANTES de aprender/respostas locais/Modo Vivo/cerebro.
    # Pedido de acao nunca pode cair em resposta de status
    # generico nem no cerebro: status e so pra quando ele
    # perguntar como o Ultron esta.
    try:
        import instantaneo as _inst
        _acao = _inst.reconhecer(original)
        if _acao and _acao.get("tipo") in (
                "brilho", "brilho_nivel", "volume",
                "volume_nivel", "volume_mudo"):
            return True, _inst.executar(_acao), None
    except Exception:
        pass

    # Aprender da conversa (v6.7.6): fato pessoal guardavel
    # ("Yasmin e minha filha", "moro em Itaguai", "lembra que
    # ...") vira entidade + relacao na memoria, com confirmacao
    # aqui mesmo. Antes de nota/tarefa/lembrete pra "anota que
    # Yasmin e minha filha" nao virar nota solta. Pergunta
    # ("quem e minha filha?") nao entra: segue pro cerebro, que
    # recebe o contexto do grafo. Manual nunca e sobrescrito.
    try:
        from memoria import aprender_da_conversa
        aprendido = aprender_da_conversa(original)
    except Exception:
        aprendido = None
    if aprendido:
        return (True, aprendido["resposta"],
                {"tipo": "memoria_aprendida"})

    # Respostas locais sem cerebro (v6.7.3): "consegue ver meu
    # celular no ip final 112?", "quem ta na minha rede",
    # "como ta meu pc", "o que voce fez hoje", "quando voce
    # grava" — ele responde com os dados que ja tem (vigia de
    # rede, diario, percepcao, agendamentos), sem chamar LLM.
    # Conversa livre nao entra: segue pro cerebro.
    try:
        import respostas_locais
        atendido, resposta = respostas_locais.responder_local(
            original, agora=agora)
        if atendido:
            return True, resposta, None
    except Exception:
        pass

    # Percepcao de tela + clipboard (v6.9.1): olhar a
    # tela (captura + visao) e usar o texto copiado
    # (cerebro) rodam em thread no entalho. Interruptor
    # e local e cai no modo_vivo logo abaixo.
    try:
        import percepcao_tela as _pt
        _comando_tela = _pt.reconhecer_comando(original)
    except Exception:
        _comando_tela = None
    if _comando_tela:
        if _comando_tela.get("tipo") == "olhar_tela":
            return (True,
                    "Deixa eu olhar, Senhor — um instante.",
                    {"tipo": "olhar_tela"})
        if _comando_tela.get("tipo") == "aceite_clipboard":
            try:
                import modo_vivo as _mv_clip
                _servico_clip = _mv_clip.obter_modo_vivo()
                if _servico_clip.clipboard_pendente:
                    if _servico_clip \
                            .clipboard_tipo_pendente \
                            == "comando":
                        # Comando nao se traduz (v7.2.9):
                        # explica ou pede o sim pra rodar,
                        # direto e local.
                        return (True, _servico_clip
                                .aceitar_clipboard(
                                    _comando_tela["acao"]),
                                None)
                    return (True,
                            "Com prazer, Senhor — ja cuido "
                            "do texto que voce copiou.",
                            {"tipo": "clipboard_uso",
                             "acao": _comando_tela["acao"]})
            except Exception:
                pass

    # Freios Freefall (v7.36.43): parada de
    # emergencia e clique so com sim, antes de tudo.
    try:
        import freios_freefall as _ff
        if _ff.eh_parada_emergencia(original):
            return True, _ff.parada_emergencia(), None
        _cl = _ff.reconhecer_clique(original)
        if _cl:
            return True, _ff.preparar_clique(*_cl), None
        _rc = _ff.executar_clique_confirmado(original)
        if _rc:
            return True, _rc, None
    except Exception:
        pass

    # Modo Vivo (v6.7): "para de mexer" / "volta a mexer" /
    # "o que voce fez hoje?" / rede Wi-Fi. Antes de tudo pra
    # "para de mexer" nao cair em pausa de musica.
    try:
        import modo_vivo as modulo_modo_vivo
        atendido, resposta = modulo_modo_vivo.executar_comando_chat(
            original)
        if atendido:
            return True, resposta, None
    except Exception:
        pass

    # Modo vigia (v6.6): liga/desliga/status pelo chat.
    try:
        import vigia as modulo_vigia
        atendido, resposta = modulo_vigia.executar_comando_chat(
            original)
        if atendido:
            return True, resposta, None
    except Exception:
        pass

    # Webcam (v6.5): gravar/parar/agendar (unico ou recorrente).
    # Antes do instantaneo para "para de gravar" nao virar pausa de
    # musica e para o agendamento nao cair na IA.
    try:
        import webcam_gravacao
        atendido, resposta = webcam_gravacao.executar_comando_chat(
            original, agora=agora)
        if atendido:
            return True, resposta, None
    except Exception:
        pass

    # Caminho instantaneo local (v6.4): hora, data, volume, midia,
    # abrir aplicativo, travar tela, bateria — sem IA nenhuma.
    try:
        import instantaneo
        atendido, resposta = instantaneo.tentar(original, agora=agora)
        if atendido:
            return True, resposta, None
    except Exception:
        pass

    # Gmail + Agenda sem OAuth (v6.4), so leitura.
    # v7.6.5: interruptor da area (agente pessoal)
    # bloqueia tambem estes comandos antigos.
    if ("agenda de hoje" in t or "compromissos de hoje" in t
            or "meus compromissos" in t or "o que tenho hoje" in t):
        try:
            import agente_pessoal as _ag_cal
            if not _ag_cal.area_ligada("calendario"):
                return True, _ag_cal.texto_bloqueio(
                    "calendario"), None
        except Exception:
            pass
        return True, _agenda_no_chat(), None
    if ("meus emails" in t or "meus e-mails" in t or "emails nao lidos" in t
            or "e-mails nao lidos" in t or "emails importantes" in t
            or t.strip() in ("emails", "e-mails", "gmail")):
        try:
            import agente_pessoal as _ag_mail
            if not _ag_mail.area_ligada("email"):
                return True, _ag_mail.texto_bloqueio(
                    "email"), None
        except Exception:
            pass
        return True, _emails_no_chat(), None

    if "que horas sao" in t or "que horas" == t.strip():
        return True, f"São {agora.strftime('%H:%M')}.", None

    if "que dia e hoje" in t or "que dia e" in t:
        dia = _DIAS_SEMANA[agora.weekday()]
        return True, f"Hoje é {dia}, {agora.day} de {_MESES[agora.month - 1]} de {agora.year}.", None

    if "dias faltam" in t and "natal" in t:
        natal = datetime(agora.year, 12, 25)
        if natal < agora:
            natal = datetime(agora.year + 1, 12, 25)
        dias = (natal.date() - agora.date()).days
        return True, f"Faltam {dias} dias para o Natal.", None

    if "cara ou coroa" in t:
        return True, f"Caiu: {random.choice(['cara', 'coroa'])}.", None

    if "piada" in t and not re.search(
            r"\b(nao|nunca|sem|nem)\b[^.]{0,20}piada", t):
        return True, random.choice(_PIADAS), None

    # v7.16.2: "gera senha" NUNCA mostra a senha
    # na conversa (antes vazava aqui). Mascarada
    # + cofre; revelar so na tela do PC.
    if "gera senha" in t or "gerar senha" in t \
            or "cria senha" in t:
        import senha_gerada as _sg2
        _m_sg = re.search(r"senha de (\d+)", t)
        _n_sg = int(_m_sg.group(1)) if _m_sg else 20
        _ok_sg2, _txt_sg2 = _sg2.criar_e_guardar(
            "conta", tamanho=max(12, min(64, _n_sg)))
        return True, _txt_sg2, None

    m = re.search(r"(\d+)\s*%\s*de\s*(\d+(?:[.,]\d+)?)", t)
    if m and "%" in t:
        pct = float(m.group(1))
        valor = float(m.group(2).replace(",", "."))
        resultado = valor * pct / 100
        return True, f"{pct:.0f}% de {valor:g} é {resultado:g}.", None

    if "clima" in t or "tempo em itaguai" in t or "como esta o tempo" in t or "previsao" in t:
        return True, _clima_itaguai(), None

    if "dolar" in t:
        return True, _dolar(), None

    # --- Tarefa / Nota / Lembrete pelo chat (v6.7.5) ---
    # A tela Organizar saiu; os dados continuam no organizar.json.
    m = re.search(r"(?:cria|criar|adiciona|adicionar|nova|novo|coloca)"
                  r"\s+(?:uma\s+|um\s+)?tarefa\s*(?:pra mim\s*)?[:\-]?\s*(.+)$",
                  original, re.IGNORECASE)
    if not m:
        m = re.search(r"^tarefa\s*[:\-]\s*(.+)$", original, re.IGNORECASE)
    if m and "tarefa" in t:
        item = _criar_item_chat("Tarefa", m.group(1))
        if item:
            return True, f"Tarefa criada, Senhor: {item['texto']}.", None
        return True, ("Não criei a tarefa — me diz o texto dela, "
                      "tipo: cria uma tarefa comprar ração."), None

    m = re.search(r"(?:anota|anotar|guarda|guardar|cria|criar|adiciona)"
                  r"\s+(?:ai\s+|aí\s+)?(?:uma\s+)?nota\s*[:\-]?\s*(.+)$",
                  original, re.IGNORECASE)
    if not m:
        m = re.search(r"^(?:anota|anotar)\s+(?:ai\s+|aí\s+)?"
                      r"(?:que\s+)?[:\-]?\s*(.+)$",
                      original, re.IGNORECASE)
    if m and ("anota" in t or "nota" in t):
        item = _criar_item_chat("Nota", m.group(1))
        if item:
            return True, f"Anotado, Senhor: {item['texto']}.", None
        return True, ("Não anotei — me diz o texto, tipo: "
                      "anota que o portão tá rangendo."), None

    if ("mostra" in t or "lista" in t or "ver" in t or "quais" in t) \
            and ("tarefa" in t or "nota" in t):
        tipo = "Tarefa" if "tarefa" in t else "Nota"
        itens = _itens_chat(tipo)
        rotulo = "tarefas pendentes" if tipo == "Tarefa" else "notas"
        if not itens:
            return True, f"Você não tem {rotulo}, Senhor.", None
        linhas = [f"• {i.get('texto', '')}" for i in itens[:6]]
        resto = len(itens) - 6
        if resto > 0:
            linhas.append(f"... e mais {resto}.")
        return True, f"Suas {rotulo}:\n" + "\n".join(linhas), None

    m = re.search(r"timer de (.+?)(?: para (.+))?$", t)
    if "timer" in t and m:
        # Timers DESATIVADO na v6.3 (o código ficou em
        # oculto/timers.py): o comando de chat só avisa, sem criar
        # ação nenhuma — antes ele dizia "Timer iniciado" e o
        # _executar_acao tentava abrir a tela que não existe mais.
        return True, "Timers está desativado por enquanto. Volta depois.", None

    if ("mostra" in t or "lista" in t or "ver" in t) and "lembrete" in t:
        # "Mostra meus lembretes": lista os pendentes, sem chamar a IA.
        pendentes = [{"texto": i.get("texto", ""),
                      "quando": i.get("data", "")}
                     for i in _itens_chat("Lembrete")]
        if not pendentes:
            try:
                from lembretes import carregar_lembretes
                pendentes = [l for l in carregar_lembretes()
                             if not l.get("feito")]
            except Exception:
                pendentes = []
        if not pendentes:
            return True, "Você não tem lembretes pendentes.", None
        pendentes.sort(key=lambda l: l.get("quando", ""))
        linhas = []
        for item in pendentes[:5]:
            quando = str(item.get("quando", "")).replace("T", " ")
            linhas.append(f"• {item.get('texto', '')} — {quando}")
        resto = len(pendentes) - 5
        if resto > 0:
            linhas.append(f"... e mais {resto}.")
        return True, "Seus lembretes:\n" + "\n".join(linhas), None

    m = re.search(r"me lembra? de (.+?) as (\d{1,2})(?::(\d{2})|h(\d{2})?|h)?\s*$", t)
    if ("me lembra" in t or "me lembre" in t) and m:
        # "Me lembra de ligar pro cliente às 15h": hora absoluta.
        # Se a hora de hoje ja passou, vale para amanha.
        hora = int(m.group(2))
        minuto = int(m.group(3) or m.group(4) or 0)
        if 0 <= hora <= 23 and 0 <= minuto <= 59:
            alvo = agora.replace(hour=hora, minute=minuto, second=0, microsecond=0)
            if alvo <= agora:
                alvo = alvo + timedelta(days=1)
            segundos = int((alvo - agora).total_seconds())
            texto_lembrete = m.group(1).strip()
            return True, f"Vou te lembrar às {hora:02d}:{minuto:02d}: {texto_lembrete}.", {"tipo": "lembrete", "texto": texto_lembrete, "segundos": segundos}

    m = re.search(r"me lembra? em (.+?) de (.+)$", t)
    if ("me lembra" in t or "me lembre" in t) and m:
        qtd = _quantidade_e_unidade(m.group(1))
        if qtd:
            segundos, _ = qtd
            texto_lembrete = m.group(2).strip()
            tempo_txt = f"{segundos // 60} minutos" if segundos >= 60 else f"{segundos} segundos"
            return True, f"Vou te lembrar em {tempo_txt}: {texto_lembrete}.", {"tipo": "lembrete", "texto": texto_lembrete, "segundos": segundos}

    m = re.search(r"me lembra? de (.+)$", original, re.IGNORECASE)
    if ("me lembra" in t or "me lembre" in t) and m:
        # Sem hora: guarda o lembrete mesmo assim (sem data).
        item = _criar_item_chat("Lembrete", m.group(1))
        if item:
            return True, (f"Lembrete guardado, Senhor: {item['texto']}. "
                          "Se quiser com hora, fala: me lembra de "
                          "isso às 15h."), None

    if "toca" in t or "tocar" in t:
        # "toca <artista/musica>" passa o nome para o Spotify (busca);
        # "toca", "toca spotify" ou "toca musica" continuam play generico.
        nome_busca = None
        m = re.search(r"toca(?:r)?\s+(?:a\s+)?(?:musica|música)\s+(.+)$", original, re.IGNORECASE)
        if m:
            nome_busca = m.group(1).strip()
        else:
            m2 = re.search(r"toca(?:r)?\s+(.+)$", original, re.IGNORECASE)
            if m2:
                nome_busca = m2.group(1).strip()
        if nome_busca:
            nome_limpo = nome_busca.strip(" .!?,")
            if _sem_acento(nome_limpo.lower()) in ("spotify", "musica", ""):
                return True, "Tocando no Spotify...", {"tipo": "tocar_musica"}
            return True, f"Tocando {nome_limpo} no Spotify...", {"tipo": "tocar_musica", "busca": nome_limpo}
        return True, "Tocando no Spotify...", {"tipo": "tocar_musica"}

    if re.search(r"(o que|que|como).{0,30}(voce|vc).{0,20}"
                 r"(pode|consegue|sabe).{0,20}otimiz"
                 r"|catalogo de otimizacao"
                 r"|o que da pra otimizar", t):
        try:
            import otimizar_pc as _otimizar_cat
            texto_cat = _otimizar_cat.catalogo_texto()
        except Exception:
            texto_cat = (
                "Posso limpar cache velho regenerável, "
                "temporário seu velho, Flatpak sem uso "
                "e eu mesmo — tudo medido, sem sudo "
                "escondido. Diz 'otimiza o pc'.")
        return True, texto_cat, None

    if re.search(r"\botimiz(a|ar|e)\b.{0,20}\b(pc|computador|"
                 r"sistema|voce|vc)\b"
                 r"|\bdeixa (o )?(pc|computador) mais leve\b"
                 r"|\blimpa (o )?(cache|pc|computador)\b", t):
        return True, ("Otimizando e medindo antes/depois, "
                      "Carlos — já conto o ganho real "
                      "com números."), {"tipo": "otimizar_pc"}

    if "verifica" in t and "meu pc" in t or "verificar meu pc" in t or "como esta meu pc" in t:
        return True, "Verificando o PC...", {"tipo": "verificar_pc"}

    if "desfaz" in t and "organiz" in t:
        return True, "Desfazendo a organização da área de trabalho...", {"tipo": "desfazer_organizacao"}

    if "abre" in t or "abrir" in t:
        for nome, app in (("calculadora", "calculadora"), ("arquivos", "arquivos"),
                          ("terminal", "terminal"), ("navegador", "navegador"),
                          ("spotify", "spotify"), ("youtube", "youtube")):
            if nome in t:
                return True, f"Abrindo {nome}...", {"tipo": "abrir_app", "app": app}

    if ("desliga" in t or "desligar" in t) and not \
            re.search(r"\b(luz|luzes|lampada|tv|som|"
                      r"musica|radio|ventilador|ar|"
                      r"gravacao|webcam|camera|vigia|"
                      r"video|voz|olhos|papel|roku|"
                      r"casa|ultron)\b", t):
        # So PC/voce/sem alvo: "desliga as luzes" e da
        # casa (casa_ha), nunca desligar o PC (v7.5.2).
        qtd = _quantidade_e_unidade(t)
        minutos = qtd[0] // 60 if qtd else 30
        if minutos < 1:
            minutos = 1
        # Nunca desliga sem confirmar. O entalho pede "sim" antes.
        return True, f"Vou desligar o PC em {minutos} minutos. Confirma? Responda sim.", {"tipo": "desligar", "minutos": minutos, "precisa_confirmar": True}

    if "organiza" in t and "area de trabalho" in t:
        base, plano, _ = organizar_area_trabalho(executar=False)
        if not plano:
            return True, "Sua área de trabalho já está organizada, não achei arquivos soltos.", None
        resumo = ", ".join(f"{len(v)} em {k}" for k, v in plano.items())
        return True, f"Vou organizar assim: {resumo}. Confirma? Responda sim.", {"tipo": "organizar", "precisa_confirmar": True}

    # Resolver comando (v7.29.3, ordem 21/12
    # 14:27 "mesmo lento quero algo que resolva
    # quando der comandos"): conhecido ja caiu
    # acima, deterministico sem cerebro. Ambiguo
    # com cara de comando vai pro cerebro local
    # com catalogo fechado; resolve com prova ou
    # confessa e pergunta — nunca inventa acao.
    # Conversa aberta segue pro cerebro de sempre.
    _ctx_res = contexto if isinstance(
        contexto, dict) else {}
    if not _ctx_res.get("resolver_comando") and \
            not original.lstrip().upper().startswith(
                "MUSE:"):
        try:
            import resolver_comando as _rc_fim
            if _rc_fim.parece_comando(original):
                return True, _rc_fim.resolver(
                    original,
                    aviso_fn=_ctx_res.get(
                        "aviso_fn")), {
                    "tipo": "resolver_comando"}
        except Exception:
            pass

    return False, "", None
