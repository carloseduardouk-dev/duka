# TV do quarto + loop de aprendizado HA/TV

"abre o YouTube na TV do quarto" (Netflix, Spotify
e apps conhecidos/inventariados valem; paráfrases
e typos também) é comando local, antes do cérebro,
nunca abre no PC/Música. Quarto = Philips Android
TV; sala/Roku (despausado na v7.10.7) é outro
aparelho, nunca recebe o ADB da Philips.

Ordem, só caminho oficial anunciado pelo Home
Assistant (entidade media_player E remote do
destino, inventário com source_list, app_list,
activity_list/current_activity, app_id/app_name,
media_title):

1. `media_player.select_source` só com o app na
   `source_list` + feature anunciada.
2. `media_player.play_media` de app anunciado
   (id/deep link + feature).
3. `remote.turn_on` com activity da
   `activity_list`.
4. `media_player.play_media` conhecido Android TV
   (`media_content_type: app` + pacote/deep link
   de app conhecido, feature anunciada).
5. `remote.send_command` só com serviço anunciado
   + comando/deep link suportado.

Serviço fora da lista anunciada não é chamado.
Cada tentativa confere o efeito relendo
source/app_id/app_name/current_activity/
media_title/state. Sem evidência, tenta o próximo
e nunca diz que abriu. ADB já pareado é só reserva
do quarto (pacote conferido via `pm list`, foco
via `dumpsys window/activity`), confessando
"foi reserva ADB, não foi o assistente da casa".

Loop de aprendizado: falha final avisa o Telegram
do dono começando exatamente "MUSE: preciso de
ajuda" + resumo sanitizado sem segredo, 1x por
episódio/cooldown, e posta relatório sanitizado
no correio Dropbox pra Muse resolver em nova
versão. Orientação "MUSE: usa X pra abrir Y no
quarto" ou sucesso conferido (inclusive depois de
nova versão) registra a rota aprendida local fora
do zip (tarefa → caminho, fonte/data/confiança) e
reutiliza primeiro entre os caminhos HA
anunciados. Sucesso só com efeito conferido.

## v7.10.4 — lista completa, Prime e os 11 da foto

"lista completa de tudo que tá instalado na tv"
(e paráfrases: "quais apps tem na tv", "o que tem
instalado na tv do quarto", "apps instalados tv")
é comando local com prioridade absoluta, antes de
instalar-completo do PC/cérebro; negação
respeitada. Inventário completo = união HA
(media_player+remote anunciados) + reserva ADB
pareada (`pm list packages -3/-s`), contagem
total, grupos apps/sistema, sem cortar (blocos
pro Telegram), fonte/cobertura confessadas,
inventário aprendido local fora do zip. Package
desconhecido mostra o package; app da foto que
não aparecer é confessado com a fonte.

Os 11 da foto da TV do quarto abrem pelo nome
(Crunchyroll, Netflix, YouTube, Prime Video,
YouTube Music, MultiMediaPlayer, Live TV,
Wi-Fi Display Sink, Mercado Play, Pluto TV,
Paramount+; aliases "prime", "paramount mais",
"tv ao vivo", "mídia player", "espelhar tela",
"música do youtube"...). Package candidato é só
candidato: inventário real manda e a rota
aprendida guarda o package real. Prime: caminhos
HA anunciados primeiro; reserva ADB resolve a
activity leanback, sem activity fixa chutada.

Porta ADB velha não alcança: redescobrir via
mDNS (`_adb-tls-connect._tcp`, `_adb._tcp`;
`_androidtvremote2` só confirma o IP) no IP
conhecido, sem varredura agressiva; endpoint
novo conectado fica guardado. Pediu
pareamento/código na tela: parar e guiar o
Senhor, nunca digitar código por ele.

Comando aceito sem evidência na tela: dizer
"mandei abrir, não consegui confirmar na tela",
nunca negar abertura que ele viu; "abriu/
funcionou" dele aceita, aprende a rota
(`usuario_confirmou`) e agradece curto.

## v7.10.5 — 44245 conhecida, descoberta no IP autorizado, sem candidato errado

Foto do Senhor (16/12/2026 madrugada): depuração
Wi-Fi ATIVADA na Philips do quarto,
`192.168.2.113:44245`, já com dispositivo
pareado. **44245 é a porta candidata conhecida:
primeira a tentar**, antes de qualquer
sondagem. A velha **45241 está aposentada** —
não é principal, não insistir nela; quando
conectar, o endpoint guardado vira o novo.

Se 44245 não responder, descoberta **só no IP
autorizado do dono** (guardado / anunciado no
HA / `_androidtvremote2` só pro IP), nesta
ordem: porta guardada (aposentada fora) →
`adb mdns services` → anúncio mDNS
(`_adb-tls-connect`/`_adb._tcp`;
`_adb-tls-pairing` é a tela de pareamento, não
a conexão) → sondagem leve das portas efêmeras
da depuração sem fio **nesse IP** (TCP connect
curto + handshake ADB CNXN/AUTH, concorrência
limitada, prazo). Nunca outro IP/rede, nunca
senha/código na força bruta. Achou porta ADB:
`adb connect IP:porta`, confere `get-state` e
guarda o endpoint.

Pediu pareamento/código: parar e guiar —
Depuração sem fio ativada, tela "Parear com o
dispositivo" mostra IP:porta de pareamento +
código de 6 dígitos; ele põe no campo
mascarado **Casa > TVs > Parear ADB** ou diz
**"código da tv" + 6 dígitos** na Conversa do
PC (interceptado antes de balão/histórico).
Código nunca ecoado/guardado/logado, nunca
digitar por ele. **"parear tv"** mostra o
roteiro. Porta de pareamento ≠ porta de
conexão: depois do `adb pair`, descobrir a de
conexão (44245 primeiro) e conectar.

HA anuncia só o launcher: **package candidato/
deep-link conhecido sem inventário não é mais
tentado pelo HA** (era o package errado de
Netflix/Prime — "a TV não tem o app"). Só
caminho anunciado (source/activity/app
anunciado) ou **package real do inventário**
(`pm list packages -3/-s` da reserva ADB).
Os 11 da foto abrem pelo package real
(leanback resolvido → `am start`; fallback
monkey LEANBACK→LAUNCHER), evidência
antes/depois (foco dumpsys / app_id). Aceito
sem evidência: "mandei abrir, se abriu diz
'abriu'" — nunca negar; "abriu" grava a rota.
Telegram: dono tudo; aprovado pode abrir app,
não pareia nem lista completa; estranho
silêncio. Falha final: "MUSE: preciso de
ajuda" 1x/episódio + correio sanitizado.

## v7.10.6 — packages reais + orientação MUSE: não executa

Inventário real da Philips dele: **Paramount+ =
`com.cbs.ca`**, **YouTube Music =
`com.google.android.youtube.tvmusic`** — os dois
eram dados como faltando; agora o mapa reconhece
pelo package real (nome certo mesmo com rótulo
velho gravado). **Live TV** e **Wi-Fi Display
Sink** são procurados também nos **apps de
sistema** (`pm list packages -s`, namespace
Philips/MediaTek), e contam como app da foto no
inventário. Objetivo: achar os **11 da foto**
(Crunchyroll, Netflix, YouTube, Prime Video,
YouTube Music, MultiMediaPlayer, Live TV,
Wi-Fi Display Sink, Mercado Play, Pluto TV,
Paramount+) pelo package real; quem não aparecer
é confessado com a fonte consultada.

Orientação longa "MUSE: ..." que menciona abrir
Netflix/Prime ou chave/token é **aprendizado**,
nunca comando: não abre app/TV, não pede nem coleta
chave e **não rebaixa rota confirmada** (ex.:
YouTube que o Senhor confirmou que abriu) nem por
falha de leitura posterior. Só saudação e comando
curto de leitura (inventário/aprende a casa/conta
erros) executam com o prefixo.
