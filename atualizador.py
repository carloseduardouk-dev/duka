# atualizador.py — Ultron v7.10.8 (base v7.9.2)
# v7.10.8 (erro real 08:57: zip v7.10.7 recusado
# 1x por nao ler oculto/calendario.py): leitura
# de entrada do zip com retry curto (reabre o zip,
# espera 0,3/0,6 s — arquivo em uso/travado passa)
# na validacao E na extracao pro staging; so
# depois de TODOS os arquivos no staging troca
# por cima (nunca parcial). Recusa confessa causa
# curta e relata sanitizado no correio.
# v7.9.2: cerebro_failover_estado.json (cooldown/
# contagem local/limite informado, sem segredo)
# no NUNCA_SOBRESCREVER: sobrevive ao update.
# v7.8.5: escolha do interruptor 'Mostrar
# indisponiveis' mora no voz_estado.json em
# voz/, ja fora do zip e no NUNCA_SOBRESCREVER
# desde a v7.6.8: sobrevive ao update, padrao
# desligado pra estado antigo sem o campo.
# v7.8.4: interruptor/data do upload diario
# moram no github_upload_estado.json, ja no
# NUNCA_SOBRESCREVER desde a v7.7.8: sobrevivem
# ao update, nunca vem do zip.
# v7.8.3: whatsapp_estado.json (contatos com
# telefone local, conexao declarada, silencio)
# ja estava no NUNCA_SOBRESCREVER e continua:
# nunca vem do zip nem e sobrescrito.
# v7.8.1: vozes_manuais.json entra no
# NUNCA_SOBRESCREVER (o par da voz manual mora
# em voz/manuais/, fora do zip, e sobrevive).
# v7.7.6 ("Lembretes vira Atualizar" + "Versao
# embaixo Atualizar" + "Papel desativado padrao"):
# botao Atualizar da Inicio (e do papel vivo) cai
# neste mesmo fluxo do /atualizar. Comando solto
# "atualiza"/"atualizar" e typos ("atualizaa o
# ultron", "atualisa") tambem sao pedido dele,
# ancorados pra nao roubar objeto alheio. Progresso
# opcional (conferindo/baixando/aplicando) pro botao.
# Sem versao nova apos conferir de verdade:
# "Ja esta na ultima, Senhor: vX."; erro de baixar
# do correio confessa a causa, sem fingir ultima.
# v7.6.8: estado da voz mordomo (voz_estado.json:
# tom/pausa/ultima testada, em voz/), modelo ativo
# e motor ativo sao estado local: nunca vem do zip
# nem sao sobrescritos. Modelos baixados em voz/ e
# motores/ sobrevivem (zip nao traz, updater nao
# apaga).
# v7.6.7: papel_vivo_estado.json (interruptor,
# botoes um a um, ritmo, cache da varredura) e estado
# local: nunca vem do zip nem e sobrescrito.
# v7.6.5: permissoes/fontes do agente pessoal
# (agente_pessoal_estado.json) e config do Google
# sao estado local, nunca vem do zip.
# v7.6.4: biblioteca offline — estado dos
# interruptores (biblioteca_offline_estado.json)
# e pacotes baixados (biblioteca-offline/) sao
# estado local: nunca vem do zip nem sao
# sobrescritos por ele.
# v7.5.6: /atualizar (primeiro do menu do bot,
# telegram_privado) cai na frase 'se atualize' e
# neste mesmo fluxo (atualizar_a_pedido: correio,
# valida, instala preservando dados/cofres,
# backup so da anterior). Desfechos curtos
# honestos chamando Senhor: ja na mais nova /
# nao achei versao nova no correio / atualizei
# pra vX reiniciando / falhou confessando.
# 'atualiza ai'/'atualize agora' sozinhos tambem
# sao pedido dele (ancorado: 'atualiza a lista
# de compras' NAO e).
# v7.5.4: telegram_aprovados.json (bot privado:
# aprovados/pedidos, sem segredo) e estado local
# preservado — nunca vem do zip nem e
# sobrescrito; a lista sobrevive a atualizacao.
# v7.3.6 (pedido do Carlos: 'ele nao se atualiza
# sozinho'): causa era toggle do correio DESLIGADO de
# fabrica + checagem so na conferencia diaria. Agora
# automatica pelo correio LIGADA por padrao (migracao
# unica), checagem a cada 20 min + ao acordar no
# modo_vivo. Versao igual/menor ignora; recusado nao
# entra em loop (assinatura); rollback do aplicar.
# v7.3.4: icone robozinho novo entra pelo zip (.png ja
# era permitido e sobrescreve o antigo no update — o
# icone escolhido nao fica preso no velho) e a escolha
# de cor/Yasmin rosa mora em memoria_ultron.json, que
# entra no NUNCA_SOBRESCREVER por nome (alem de .json
# ja ser ignorado do zip): cor escolhida sobrevive a
# qualquer atualizacao. Variantes recoloridas
# (icone-ultron-<cor>.png) sao geradas localmente e
# nao vem no zip.
# v7.3.3: conversa diaria (conversas/conversa-*.json +
# conversa_dia.json da reflexao) e dado local dele:
# .json ja era ignorado do zip; entra tambem no
# NUNCA_SOBRESCREVER por nome, pra conversa sobreviver
# a qualquer atualizacao. Resto igual.
# v7.3.2: acordar_pc.json/log de abertura sao dados
# dele (preservados, fora do zip); resto igual.
# v7.3.1: token do HA no cofre (casa_ha_token.cofre) e
# nomes/areas/conhecidas das entidades
# (casa_ha_entidades.json) sao estado local: nunca vem
# do zip nem sao sobrescritos por ele.
# v7.1.5: registro de manchetes ja lidas
# (noticias_lidas.json, cinza na tela Noticias) e
# estado local: nunca vem do zip nem e sobrescrito,
# pra o cinza nao se perder nas proximas versoes.
# v7.1.4: estado do vigia de queda e dos fechamentos
# (mordomo ofendido) e local: nunca vem do zip nem e
# sobrescrito.
# v7.1.3: trava de instancia unica do bot do Telegram
# (telegram_polling*.lock, se cair na pasta do Ultron)
# e cache de manchetes com link/fonte/hora sao estado
# local: nunca vem do zip nem sao sobrescritos.
# v7.1.2 (print do Telegram do Carlos): "Chegou sua
# nova versao se atualize" e atualizacao do PROPRIO
# Ultron, nunca do PC. reconhecer_pedido_
# autoatualizacao() reconhece "se atualize", "chegou
# sua nova versao", "atualiza voce" e variacoes;
# atualizar_a_pedido() procura ultron-v*.zip mais
# novo nos Downloads e na pasta do correio (baixando
# da caixa pelo rclone se nao achar local), valida e
# instala pelo aplicar_atualizacao de sempre. Sem zip
# novo, responde honesto onde procurou. O marcador
# guarda origem do pedido (chat/telegram) e de onde
# veio o zip, pra nova versao avisar na Conversa e
# responder no Telegram depois do reinicio.
# "Atualiza o pc" continua sendo o sistema
# (atualizacao_pc.py, que agora tambem recusa estas
# frases explicitamente).
# v6.9.5 (pedido do Carlos): backup de atualizacao
# mantem SO o da versao anterior e apaga os mais
# antigos sozinho (limpar_backups_antigos: so dentro
# de backups-atualizacao/, so pastas backup-*/
# antes-de-voltar-* de verdade, symlink nunca e
# seguido). Roda apos atualizar/voltar e na abertura
# da versao nova (a atualizacao pra ela foi aplicada
# pelo atualizador antigo). Token/estado do Telegram
# (v6.9.5) entram no NUNCA_SOBRESCREVER.
# v6.9.3 (roadmap): autoatualizacao pelo correio com
# toggle PROPRIO, desligado por padrao
# (automatica_correio_ligada): zip novo que chegar na
# pasta do correio (Dropbox sincronizado pelo rclone)
# e validado e instalado pelo mesmo caminho seguro;
# desligado, so AVISA uma vez que chegou (assinatura
# guardada, sem spam) e nao instala nada.
# v6.8.1: numeracao nova do Carlos — o ultimo numero so vai
# ate 9, entao depois da v6.7.16 vem a v6.8.1 (nao existe
# v6.7.17). A comparacao por tupla de inteiros ja trata isso
# certo: (6, 8, 1) > (6, 7, 16); o atualizador da v6.7.16
# aceita o zip da v6.8.1 como mais novo sem mudanca aqui.
# v6.7.8: marcador pos-atualizacao PENDENTE ate a nova versao
# abrir de verdade (janela mostrada + eventos). Se o reinicio
# falhar, a proxima abertura manual reconhece a versao, marca
# o habito uma vez so e avisa normalmente. Bytecode velho
# (__pycache__) da pasta do Ultron e limpo ao aplicar/voltar.
# v6.7.6: a area de atualizacao mudou da tela Habitos pra
# tela Ultron (atualizador_tela.py); o nucleo aqui nao mudou.
# Atualizacao do Ultron por zip, SEM Qt (testavel sozinho).
#
# Dois tempos, a pedido do Carlos:
#   1. Manual: ele arrasta/escolhe o zip na tela Ultron.
#   2. Sozinho (opcional, desligado de fabrica): ligado o
#      interruptor "Atualizacao automatica", o Ultron vigia a
#      pasta Downloads procurando um ultron-v*.zip mais novo que
#      a versao atual e aplica sozinho. NADA e baixado da
#      internet pelo Ultron: ele so usa zip que o Carlos baixou
#      e colocou na pasta Downloads.
#
# Protecoes (valem pros dois tempos):
#   - Valida ANTES de tocar em qualquer arquivo: estrutura do
#     Ultron (entalho.py + .py principais), aceitando a pasta
#     raiz ultron-vX.Y/ dentro do zip ou arquivos soltos.
#   - Nao executa codigo do zip na validacao (so le e compila
#     em memoria com compile(), que nao roda nada).
#   - Zip slip recusado: caminho absoluto, "..", symlink e
#     qualquer destino fora da pasta do Ultron derrubam o zip
#     inteiro, sem alterar nada.
#   - Backup automatico dos .py atuais em
#     backups-atualizacao/backup-AAAA-MM-DD_HH-MM-SS/ antes de
#     atualizar. "Voltar pra versao anterior" restaura o mais
#     recente (e apaga .py que a atualizacao tinha adicionado).
#   - Dados e chaves preservados: NENHUM .json de dados e
#     extraido (memoria, agendamentos, config, Groq/Gemini,
#     rosto etc. ficam intactos). So entram .py e arquivos do
#     pacote que nao sao dados (.md/.txt/.png/.sh/.desktop e o
#     modelo google_config.exemplo.json).
#   - versao_atual.txt (arquivo local, fora do zip de entrega)
#     guarda a versao instalada; zip igual/mais velho e
#     ignorado pela atualizacao automatica. Comparacao
#     numerica: v6.7.10 > v6.7.9.
#   - Marcador local pos-atualizacao: na abertura seguinte o
#     entalho le, avisa na Conversa ("Atualizei pra vX.Y") e
#     apaga o marcador.
#   - Habito "Atualizar o Ultron" marcado como feito a cada
#     atualizacao aplicada (manual ou automatica).
import json
import os
import re
import shutil
import stat
import tempfile
import time
import unicodedata
import zipfile
from datetime import date, datetime

PASTA_PADRAO = os.path.dirname(os.path.abspath(__file__))
PASTA_BACKUPS = "backups-atualizacao"
ARQUIVO_MARCADOR = "atualizacao_aviso.json"
ARQUIVO_VERSAO = "versao_atual.txt"
ARQUIVO_CONFIG = "atualizacao_config.json"
ARQUIVO_HABITOS = "habitos.json"
CHAVE_HABITO_ATUALIZAR = "atualizar_ultron"

# .py que um pacote do Ultron de verdade sempre traz. Exige o
# entalho.py e pelo menos 4 destes (alem de 8 .py no total) —
# zip de outra coisa e recusado sem tocar em nada.
PY_PRINCIPAIS = (
    "entalho.py", "ultron.py", "comandos.py", "memoria.py",
    "habitos.py", "cerebro.py", "musica.py", "meupc.py",
)
MIN_PY_TOTAL = 8
MIN_PY_PRINCIPAIS = 4
MAX_ENTRADAS = 2000
MAX_BYTES_TOTAL = 200 * 1024 * 1024
MAX_BYTES_ARQUIVO = 60 * 1024 * 1024

# O que pode entrar da atualizacao. Todo o resto (dados .json,
# chaves, .pyc, __pycache__, banco, foto pessoal...) e ignorado.
# v7.2.2: .ino/.h do firmware ESP32 (sensores-esp32/) tambem
# entram. (O atualizador da v7.2.1 ignora esses dois sem
# recusar o zip — por isso o firmware tambem vai embutido em
# sensores_firmware.py, com botao pra gravar na pasta dele.)
EXTENSOES_OK = (".py", ".md", ".txt", ".png", ".jpg", ".jpeg",
                ".ico", ".sh", ".desktop", ".ino", ".h")
ARQUIVOS_OK = ("google_config.exemplo.json",)
# Nunca sobrescrever, mesmo se vierem no zip: sao estado local.
NUNCA_SOBRESCREVER = (ARQUIVO_VERSAO, ARQUIVO_MARCADOR,
                      ARQUIVO_CONFIG, ARQUIVO_HABITOS,
                      "papel_parede_estado.json",
                      "papel_vivo_estado.json",
                      # Governador de hardware (v6.7.14):
                      # inventario e perfil sao estado local.
                      "inventario_pc.json",
                      "hardware_estado.json",
                      # Progresso das Aulas da Muse.
                      "aulas_progresso.json",
                      # Regras que ele aprendeu com o Carlos
                      # sao estado local, nunca do zip.
                      "regras_aprendidas.txt",
                      # Caixa de correio (v6.7.15): estado e
                      # cartas/diarios locais nao sao do zip.
                      "correio_estado.json",
                      # Percepcao de tela (v6.9.1): horarios
                      # de comentario/oferta sao estado
                      # local (titulo/texto copiado nunca
                      # entram nele, mas tambem nao vem
                      # do zip).
                      "percepcao_tela.json",
                      "modo_vivo.json",
                      # Senha guardada (v6.9.2): estado
                      # local cifrado, nunca vem do zip
                      # nem e sobrescrito por ele.
                      "senha_sistema.cofre",
                      # Briefing/primeiro uso (v6.9.3):
                      # estado local, nunca do zip.
                      "briefing_estado.json",
                      "primeiro_uso_estado.json",
                      # Bot do Telegram (v6.9.5): token
                      # local 600 e estado/pareamento
                      # nunca vem do zip nem e
                      # sobrescrito por ele.
                      "telegram_token.cofre",
                      "telegram_estado.json",
                      # Trava de instancia unica do
                      # polling (v7.1.3): arquivo de
                      # trava local, nunca do zip.
                      "telegram_polling.lock",
                      # Gosto de noticias aprendido
                      # (v7.1.3): estado local dele.
                      "noticias_gosto.json",
                      "noticias_fontes.json",
                      "noticias_vigiadas.json",
                      "pesquisa_cache.json",
                      # Letreiro da pilula (v6.9.6): cache
                      # local de manchetes, nunca do zip.
                      "noticias_cache.json",
                      # Manchetes ja lidas (v7.1.5): o
                      # cinza da tela Noticias e estado
                      # local, nunca do zip nem
                      # sobrescrito por ele.
                      "noticias_lidas.json",
                      # Vigia de queda + mordomo ofendido
                      # (v7.1.4): estado local, nunca do
                      # zip nem sobrescrito por ele.
                      "vigia_queda_estado.json",
                      # Marcador dormindo/reiniciando
                      # (v7.1.7): estado local, nunca
                      # do zip nem sobrescrito por ele.
                      "vigia_saida_estado.json",
    "camera_episodio_estado.json",
                      "fechamentos_estado.json",
                      # v7.1.8: rotinas do Carlos, modo
                      # discreto, reservas NVIDIA/OpenRouter
                      # (chave local 600) e Casa/HA (token
                      # local 600) — estado local, nunca do
                      # zip nem sobrescrito por ele.
                      "rotinas_gatilho.json",
                      "modo_discreto.json",
                      "openai_compativel_config.json",
                      "casa_ha_config.json",
                      # v7.2.1: rede marcada "minha rede"
                      # + ultimo resumo da auditoria
                      # Wi-Fi — estado local, nunca do
                      # zip nem sobrescrito por ele.
                      "auditoria_wifi_config.json",
                      "auditoria_wifi_ultima.json",
                      # v7.2.2: sensores ESP32 — config com
                      # token local 600 + estado; nunca do
                      # zip nem sobrescrito por ele.
                      "sensores_config.json",
                      "sensores_estado.json",
                      # v7.2.3: recado do reinicio +
                      # retrato pos-reinicio sao estado
                      # local, nunca vem do zip.
                      "reinicio_aviso.json",
                      "estado_reinicio.json",
                      # v7.2.4: skills aprendidas moram em
                      # ~/.local/share/ultron (fora do zip);
                      # o registro nunca vem de pacote.
                      "skills_registro.json",
                      # v7.2.5: estado do cerebro local
                      # (modelo/medicao), sede de
                      # sabedoria (historico/caderno/
                      # pendentes) e WhatsApp (regras/
                      # marcados) — estado local, nunca
                      # vem do zip nem e sobrescrito.
                      "cerebro_local_estado.json",
                      "sabedoria_estado.json",
                      "whatsapp_estado.json",
                      # v7.2.6: aprendizado/cooldown do
                      # automatico e palmas (ligado/
                      # sensibilidade) sao estado local.
                      "cerebro_stats.json",
                      "palmas_estado.json",
                      # v7.2.6: fontes locais ligadas/
                      # desligadas + cache Itaguai.
                      "noticias_itaguai_fontes.json",
                      "noticias_itaguai_cache.json",
                      # v7.2.7: registro de propostas/
                      # instalacoes e estado local; os
                      # programas baixados (Ventoy/
                      # balenaEtcher) moram em
                      # ~/.local/share/ultron/apps, fora
                      # do zip, e sobrevivem sozinhos.
                      "instalacoes_estado.json",
                      # v7.3.1: token do Home Assistant
                      # (cofre local 600) + nomes/areas/
                      # entidades conhecidas — estado
                      # local, nunca do zip.
                      "casa_ha_token.cofre",
                      # v7.24.1: cofre do DUKA + ritual
                      # (hash da senha pessoal, uso
                      # interno sem valor) — local.
                      "cofre_senha_pessoal.json",
                      "cofre_uso_interno.json",
                      "cofre_recuperacao.json",
                      "casa_ha_entidades.json",
                      "casa_aprendizado.json",
                      "casa_cenas.json",
                      "casa_mao_estado.json",
                      # v7.11.1: backup/estado do painel
                      # da casa (config anterior dele).
                      "casa_painel_backup.json",
                      "casa_painel_estado.json",
                      # v7.15.7: estado da tela do
                      # servidor (painel x camera
                      # cheia) + backup do dashboard
                      # da camera.
                      "casa_tela_estado.json",
                      "casa_camera_cheia_backup.json",
                      # v7.15.9: ultimo tempo da tela
                      # posto pelo Ultron.
                      "casa_tela_timeout.json",
                      # v7.15.12: estado do relogio
                      # de descanso (tempo anterior
                      # + hash do wallpanel.js).
                      "casa_descanso_relogio.json",
                      # v7.16.1: modo turbo/leve +
                      # autoavaliacao sao estado local.
                      "modo_recursos_estado.json",
                      "autoavaliacao_estado.json",
                      "lembrancas_prova.json",
                      # v7.16.4: cache da ultima
                      # leitura da casa (so id/estado/
                      # nome) + idioma, idade confessada.
                      "casa_estados_cache.json",
                      "casa_idioma_cache.json",
                      # v7.16.2: estado do Tailscale
                      # (sem link/segredo) e cofre de
                      # senha gerada sao locais.
                      "casa_tailscale_estado.json",
                      "conta_tailscale.cofre",
                      "conta_conta.cofre",
                      # v7.11.2: registro da otimizacao
                      # leve (desfazer/quarentena).
                      "otimizacao_leve.json",
                      # v7.11.7: modo defesa
                      # (ligado/desligado dele).
                      "defesa_estado.json",
                      "defesa_rede_estado.json",
                      # v7.3.2: preferencia acordar com o
                      # PC + logs de abertura/janela sao
                      # estado local, nunca do zip.
                      "acordar_pc.json",
                      "ultron-abertura.log",
                      "ultron-janela.log",
                      "ultron-vigia.log",
                      # v7.3.3: conversa diaria guardada
                      # (conversas/ + reflexao) e dele.
                      "conversa_dia.json",
                      # v7.3.4: memoria dele (cor do
                      # robozinho escolhida, interruptor
                      # Yasmin rosa, aparencia) e estado
                      # local, nunca do zip.
                      "memoria_ultron.json",
                      # v7.3.5: mapa da familia (lugares/
                      # rotina aprendidos, 600) + avisos
                      # dos olhos/sono — estado local,
                      # nunca do zip nem sobrescrito.
                      "mapa_familia.json",
                      "olhos_avisos.json",
                      "resultados_para_muse.json",
                      "erros_para_muse.json",
                      "avisos_para_muse.json",
                      # v7.4.5: cofre generico da Conversa,
                      # log de reinicio pendente e configs
                      # de voz/ouvido sao estado local.
                      "segredos_cofre.cofre",
                      "log_reinicio_estado.json",
                      "correio_estado.json",
                      "groq_config.json",
                      "gemini_config.json",
                      # v7.5.2: config da TV Philips
                      # (IP/porta/pareamento ADB) e
                      # estado local, nunca do zip.
                      "tv_estado.json",
                      "tv_apps.json",
                      # v7.5.4: bot privado — lista de
                      # aprovados/pedidos do Telegram
                      # (600, sem segredo) sobrevive a
                      # atualizacao, nunca vem do zip.
                      "telegram_aprovados.json",
                      # v7.5.8: ultima foto dos olhos +
                      # legenda (foto pro correio) e
                      # estado local, nunca do zip. As
                      # areas do quarto moram no
                      # olhos_avisos.json (acima).
                      "ultima_foto_pedida.json",
                      # v7.5.9: miniatura da cama vazia
                      # (presenca fraca) e estado local
                      # 600, nunca vem do zip nem e
                      # sobrescrita por ele.
                      "presenca_fraca_referencia.bin",
                      # v7.6.4: interruptores da
                      # biblioteca offline + registro
                      # de pacotes baixados — estado
                      # local, nunca do zip.
                      "biblioteca_offline_estado.json",
                      # v7.6.5: interruptores por area
                      # + fontes publicas do agente
                      # pessoal; config do Google
                      # (senha de app/iCal) idem.
                      "agente_pessoal_estado.json",
                      "google_config.json",
                      # v7.6.8: escolha/ajustes da voz
                      # mordomo + modelo/motor ativos
                      # (em voz/ e motores/) sao estado
                      # local, nunca do zip.
                      "voz_estado.json",
                      "modelo_ativo.json",
                      "motor_ativo.json",
                      # v7.7.8: camadas do Olho de
                      # Deus + cache, e repo/ultimo
                      # upload do GitHub (token fica
                      # no cofre, ja protegido acima)
                      # sao estado local, nunca do zip.
                      # v7.8.4: o mesmo arquivo guarda
                      # interruptor + datas do upload
                      # diario automatico.
                      "olho_deus_estado.json",
                      "olho_deus_cache.json",
                      "github_upload_estado.json",
                      # v7.8.5: camada/zoom explicitos
                      # do mapa da Inicio sao estado
                      # local, nunca vem do zip.
                      "mapa_estado.json",
                      # v7.8.1: registro das vozes
                      # manuais (par .onnx/.json mora
                      # em voz/manuais/, fora do zip)
                      # e estado local, nunca do zip.
                      "vozes_manuais.json",
                      # v7.9.1: escolha do motor fixado/
                      # automatico e estado local, fora
                      # do zip, sobrevive ao update.
                      "cerebro_motor_estado.json",
                      # v7.9.2: failover leve estado
                      # local fora do zip.
                      "cerebro_failover_estado.json",
                      # v7.9.5: sites lembrados com
                      # aprovacao dele + cooldown do
                      # pedido de ajuda pra Muse sao
                      # estado local, fora do zip.
                      "casa_pagina_sites.json",
                      "casa_pagina_ajuda.json",
                      # v7.9.6: rotas aprendidas da
                      # casa/navegador sao estado
                      # local, fora do zip.
                      "casa_rotas_aprendidas.json",
                      # v7.9.7: inventario/apelidos/
                      # propostas/docs/diag diario da
                      # casa sao estado local.
                      "casa_inventario.json",
                      # v7.10.1: inventario leve da
                      # rede (conhecido/novo) e estado
                      # local, fora do zip.
                      "rede_inventario_estado.json",
                      "rede_conhecidos.json",
                      "descoberta_estado.json",
                      # v7.10.3: rotas aprendidas
                      # HA/TV + episodios de ajuda
                      # sao estado local fora do zip.
                      "ha_tv_aprendizado.json",
                      # v7.10.5: inventario/rotas/
                      # endpoint ADB da TV sao estado
                      # local fora do zip (44245 etc).
                      "tv_apps.json",
                      "tv_estado.json",
                      "tv_pareamento.json",
                      # v7.10.6: orientacoes da Muse
                      # registradas local (sanitizadas)
                      # sao estado local fora do zip.
                      "orientacoes_muse.json",
                      # v7.23.5: olhos no painel + sala
                      # + cameras sao estado local —
                      # config/cofre/TOFU nunca vem do
                      # zip nem e sobrescrito (token da
                      # casa preservado na migracao).
                      "olhos_casa.json",
                      "conta_olhos_casa_token.cofre",
                      "cameras_comodos.json",
                      "sala_app_estado.json",
                      "porta_muse_aparelho.json",
                      # v7.24.4: marcador da tarefa
                      # unica de boot da sala/cofre —
                      # estado local, nunca do zip
                      # (senao repetiria em loop).
                      "boot_sala_7244_estado.json",
                      # v7.24.5: marcador da tarefa
                      # dos olhos + episodio da vigia.
                      "boot_olhos_7245_estado.json",
                      "boot_resposta_7246_estado.json",
                      "olhos_casa_vigia_estado.json",
                      "porta_sala_aparelho.json")

_RE_VERSAO = re.compile(r"v?(\d+)\.(\d+)(?:\.(\d+))?")


class ErroAtualizacao(Exception):
    """Zip recusado ou atualizacao impossivel: nada foi alterado
    (ou o backup foi restaurado). Mensagem em portugues."""


# ---------------------------------------------------------- versao ----

def _tupla_versao(texto):
    """'v6.7.10' -> (6, 7, 10). None se nao der pra ler."""
    if not texto:
        return None
    m = _RE_VERSAO.search(str(texto))
    if not m:
        return None
    return (int(m.group(1)), int(m.group(2)),
            int(m.group(3) or 0))


def formatar_versao(tupla):
    if not tupla:
        return ""
    if len(tupla) >= 3 and tupla[2]:
        return "v%d.%d.%d" % tupla[:3]
    if len(tupla) >= 3:
        return "v%d.%d.%d" % tupla[:3]
    return "v%d.%d" % tupla[:2]


def comparar_versoes(a, b):
    """-1/0/1 comparando numericamente (v6.7.10 > v6.7.9)."""
    ta, tb = _tupla_versao(a), _tupla_versao(b)
    if ta is None or tb is None:
        return 0
    return (ta > tb) - (ta < tb)


def _versao_de_texto(texto):
    tupla = _tupla_versao(texto)
    return formatar_versao(tupla) if tupla else ""


def _ler_primeiras_linhas(caminho, limite=4000):
    try:
        with open(caminho, "r", encoding="utf-8",
                  errors="replace") as f:
            return f.read(limite)
    except Exception:
        return ""


def versao_detectada(pasta=None):
    """Versao pelos arquivos do pacote (entalho.py, LEIA-ME)."""
    pasta = pasta or PASTA_PADRAO
    cabecalho = _ler_primeiras_linhas(
        os.path.join(pasta, "entalho.py"), 600)
    m = re.search(r"(?:DUKA|Ultron)\s+(v\d+\.\d+(?:\.\d+)?)", cabecalho)
    if m:
        return _versao_de_texto(m.group(1))
    leia = _ler_primeiras_linhas(os.path.join(pasta, "LEIA-ME.md"))
    m = re.search(r"(?:DUKA|Ultron)\s+(v\d+\.\d+(?:\.\d+)?)", leia)
    if m:
        return _versao_de_texto(m.group(1))
    return ""


def versao_atual(pasta=None):
    """Versao instalada: versao_atual.txt local manda; sem ele,
    detecta dos arquivos do pacote."""
    pasta = pasta or PASTA_PADRAO
    bruto = _ler_primeiras_linhas(
        os.path.join(pasta, ARQUIVO_VERSAO), 100).strip()
    if _tupla_versao(bruto):
        return _versao_de_texto(bruto)
    return versao_detectada(pasta)


def gravar_versao_atual(versao, pasta=None):
    pasta = pasta or PASTA_PADRAO
    texto = _versao_de_texto(versao)
    if not texto:
        return ""
    try:
        with open(os.path.join(pasta, ARQUIVO_VERSAO), "w",
                  encoding="utf-8") as f:
            f.write(texto + "\n")
    except Exception:
        pass
    return texto


def garantir_versao_atual(pasta=None):
    """Cria versao_atual.txt na primeira vez (sem duplicar nem
    sobrescrever o que ja existe) e devolve a versao."""
    pasta = pasta or PASTA_PADRAO
    atual = versao_atual(pasta)
    if atual and not os.path.exists(
            os.path.join(pasta, ARQUIVO_VERSAO)):
        gravar_versao_atual(atual, pasta)
    return atual


# ------------------------------------------------- config automatica --

def ler_config(pasta=None):
    pasta = pasta or PASTA_PADRAO
    try:
        with open(os.path.join(pasta, ARQUIVO_CONFIG), "r",
                  encoding="utf-8") as f:
            dados = json.load(f)
        return dados if isinstance(dados, dict) else {}
    except Exception:
        return {}


def salvar_config(dados, pasta=None):
    pasta = pasta or PASTA_PADRAO
    try:
        with open(os.path.join(pasta, ARQUIVO_CONFIG), "w",
                  encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
    except Exception:
        pass


def automatica_ligada(pasta=None):
    # Desligado de fabrica: so liga se o Carlos ligar.
    return bool(ler_config(pasta).get("automatica"))


def definir_automatica(ligada, pasta=None):
    dados = ler_config(pasta)
    dados["automatica"] = bool(ligada)
    salvar_config(dados, pasta)
    return bool(ligada)


def automatica_correio_ligada(pasta=None):
    # v7.3.6: LIGADA por padrao (ordem do Carlos).
    # Migracao unica: quem tinha desligado antes liga
    # agora; depois o interruptor dele manda.
    dados = ler_config(pasta)
    if not dados.get("automatica_correio_736") or \
            not dados.get("automatica_correio_7183"):
        # v7.18.3: ordem "faz ele mesmo se atualizar" —
        # migracao unica religa; depois o interruptor
        # do Senhor volta a mandar.
        dados["automatica_correio_736"] = True
        dados["automatica_correio_7183"] = True
        dados["automatica_correio"] = True
        salvar_config(dados, pasta)
        return True
    return bool(dados.get("automatica_correio", True))


def definir_automatica_correio(ligada, pasta=None):
    dados = ler_config(pasta)
    dados["automatica_correio_736"] = True
    dados["automatica_correio_7183"] = True
    dados["automatica_correio"] = bool(ligada)
    salvar_config(dados, pasta)
    return bool(ligada)


def estado_automatica_correio(pasta=None,
                              pasta_correio=None):
    """Estado real pra 'tem atualizacao?': versao atual,
    ultima checagem e zip novo esperando, se houver."""
    pasta = pasta or PASTA_PADRAO
    config = ler_config(pasta)
    correio = pasta_correio or pasta_correio_local(pasta)
    caminho, versao = procurar_zip_novo(pasta, correio)
    return {
        "atual": versao_atual(pasta),
        "ligada": automatica_correio_ligada(pasta),
        "ultima_checagem": float(
            config.get("ultima_checagem_correio") or 0),
        "zip_novo": caminho or "",
        "versao_nova": versao or "",
    }


def pasta_correio_local(pasta=None):
    """Pasta local do correio (a mesma do correio.py),
    sem importar o modulo pra este continuar sozinho."""
    return (os.environ.get("ULTRON_CORREIO_PASTA")
            or os.path.join(pasta or PASTA_PADRAO,
                            "correio"))


def pasta_downloads():
    return (os.environ.get("ULTRON_DOWNLOADS_PASTA")
            or os.path.join(os.path.expanduser("~"),
                            "Downloads"))


# ------------------------------------------------------------ habito --

def marcar_habito_atualizacao(pasta=None):
    """Marca o habito 'Atualizar o Ultron' como feito hoje no
    habitos.json existente (sem duplicar: e a mesma chave que a
    tela Habitos mostra)."""
    pasta = pasta or PASTA_PADRAO
    caminho = os.path.join(pasta, ARQUIVO_HABITOS)
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
        if not isinstance(dados, dict):
            dados = {}
    except Exception:
        dados = {}
    hoje = date.today().isoformat()
    dia = dados.get(hoje)
    if not isinstance(dia, dict):
        dia = {}
        dados[hoje] = dia
    try:
        atual = int(dia.get(CHAVE_HABITO_ATUALIZAR, 0))
    except Exception:
        atual = 0
    dia[CHAVE_HABITO_ATUALIZAR] = atual + 1
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
    except Exception:
        pass
    return dia[CHAVE_HABITO_ATUALIZAR]


# ----------------------------------------------------------- marcador --

def gravar_marcador(versao, pasta=None, automatica=False,
                    backup="", voltou=False, habito_marcado=False,
                    origem_pedido="", zip_nome="",
                    zip_origem=""):
    """Marcador PENDENTE (v6.7.8): so e confirmado quando a
    nova versao abre de verdade. Se o reinicio pos-atualizacao
    falhar, ele sobrevive pra abertura manual seguinte.
    origem_pedido (v7.1.2): "telegram" quando o Carlos pediu
    "se atualize" pelo celular — a versao nova responde no
    Telegram ao abrir, alem da Conversa. zip_origem diz de
    onde o zip veio ("downloads"/"correio"/"manual")."""
    pasta = pasta or PASTA_PADRAO
    dados = {
        "versao": _versao_de_texto(versao) or str(versao or ""),
        "automatica": bool(automatica),
        "voltou": bool(voltou),
        "backup": backup or "",
        "quando": datetime.now().isoformat(timespec="seconds"),
        "pendente": True,
        "habito_marcado": bool(habito_marcado),
        "origem_pedido": str(origem_pedido or ""),
        "zip_nome": os.path.basename(str(zip_nome or "")),
        "zip_origem": str(zip_origem or ""),
    }
    try:
        with open(os.path.join(pasta, ARQUIVO_MARCADOR), "w",
                  encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
    except Exception:
        pass
    return dados


def ler_marcador(pasta=None):
    """Le o marcador SEM apagar (pendente ate confirmar)."""
    pasta = pasta or PASTA_PADRAO
    try:
        with open(os.path.join(pasta, ARQUIVO_MARCADOR), "r",
                  encoding="utf-8") as f:
            dados = json.load(f)
    except Exception:
        return None
    return dados if isinstance(dados, dict) else None


def confirmar_marcador(pasta=None):
    """A nova versao abriu de verdade: marca o habito se ainda
    nao foi marcado pra ESTA atualizacao (nunca duas vezes),
    apaga o marcador e devolve os dados pra anunciar. Sem
    marcador pendente, devolve None."""
    pasta = pasta or PASTA_PADRAO
    dados = ler_marcador(pasta)
    if not dados:
        return None
    # Marcador antigo (sem "pendente") tambem confirma aqui:
    # ele so e lido na abertura, como antes.
    if not dados.get("voltou") and not dados.get("habito_marcado"):
        marcar_habito_atualizacao(pasta)
        dados["habito_marcado"] = True
    try:
        os.remove(os.path.join(pasta, ARQUIVO_MARCADOR))
    except Exception:
        pass
    return dados


def ler_e_limpar_marcador(pasta=None):
    """Compatibilidade: confirma (habito 1x) e limpa."""
    return confirmar_marcador(pasta)


def limpar_bytecode(pasta=None):
    """Apaga __pycache__/*.pyc SO dentro da pasta do Ultron,
    pra bytecode da versao anterior nao confundir a nova.
    Nunca sai da pasta, nunca mexe em dado/chave."""
    pasta = os.path.normpath(pasta or PASTA_PADRAO)
    apagados = 0
    for raiz, dirs, nomes in os.walk(pasta):
        # Nao desce em backup: la o .py antigo e o ponto.
        dirs[:] = [d for d in dirs if d != PASTA_BACKUPS]
        if os.path.basename(raiz) != "__pycache__":
            continue
        if not os.path.normpath(raiz).startswith(pasta + os.sep):
            continue
        for nome in nomes:
            if nome.endswith((".pyc", ".pyo")):
                try:
                    os.remove(os.path.join(raiz, nome))
                    apagados += 1
                except Exception:
                    pass
    return apagados


# ---------------------------------------------------------- validacao --

def _caminho_seguro(nome):
    """Nome de entrada do zip -> caminho relativo seguro ou None
    se for perigoso (absoluto, '..', drive, vazio)."""
    bruto = str(nome or "")
    if not bruto or bruto.endswith("/"):
        return None
    # Barra invertida tambem e separador no Windows: trata igual.
    trocado = bruto.replace("\\", "/")
    if trocado.startswith("/") or re.match(r"^[A-Za-z]:", trocado):
        return None
    partes = [p for p in trocado.split("/") if p not in ("", ".")]
    if not partes or any(p == ".." for p in partes):
        return None
    return "/".join(partes)


def _eh_symlink(info):
    modo = (info.external_attr >> 16) & 0xFFFF
    return stat.S_ISLNK(modo)


def _pode_extrair(relativo):
    base = os.path.basename(relativo)
    if base in NUNCA_SOBRESCREVER:
        return False
    # Trava do polling do Telegram (v7.1.3) tem hash no
    # nome: telegram_polling_<hash>.lock nunca entra.
    if base.startswith("telegram_polling_") \
            and base.endswith(".lock"):
        return False
    if "__pycache__" in relativo.split("/"):
        return False
    if base.startswith("."):
        return False
    if relativo.startswith(PASTA_BACKUPS + "/"):
        return False
    # Conversa diaria guardada (v7.3.3): pasta conversas/
    # e dado local dele, zip nenhum sobrescreve.
    if relativo.startswith("conversas/"):
        return False
    # v7.4.5: modelos/motores/ouvido/correio gerenciados
    # localmente; zip nunca sobrescreve nem apaga.
    if relativo.startswith(("voz/", "ouvido/", "motores/",
                            "correio/",
                            # v7.6.4: pacotes da
                            # biblioteca offline baixados
                            # por ele, locais.
                            "biblioteca-offline/")):
        return False
    if base in ARQUIVOS_OK:
        return True
    return base.lower().endswith(EXTENSOES_OK)


TENTATIVAS_LEITURA_ZIP = 3
ESPERAS_LEITURA_ZIP_S = (0.3, 0.6)


def _ler_entrada_zip(caminho_zip, nome_entrada,
                     tentativas=None, dormir=None):
    """Le 1 entrada reabrindo o zip a cada tentativa
    (v7.10.8): falha transitoria de leitura (zip em
    uso/travado, disco ocupado) ganha retry curto;
    falha persistente levanta a ultima excecao sem
    tocar em arquivo nenhum."""
    total = int(tentativas or TENTATIVAS_LEITURA_ZIP)
    dormir = dormir or time.sleep
    ultimo_erro = None
    for tentativa in range(max(1, total)):
        try:
            with zipfile.ZipFile(caminho_zip) as zf:
                return zf.read(nome_entrada)
        except Exception as exc:
            ultimo_erro = exc
            if tentativa < total - 1:
                espera = ESPERAS_LEITURA_ZIP_S[min(
                    tentativa,
                    len(ESPERAS_LEITURA_ZIP_S) - 1)]
                try:
                    dormir(espera)
                except Exception:
                    pass
    raise ultimo_erro


def _abrir_zip_com_retry(caminho_zip, dormir=None):
    dormir = dormir or time.sleep
    ultimo_erro = None
    for tentativa in range(TENTATIVAS_LEITURA_ZIP):
        try:
            return zipfile.ZipFile(caminho_zip)
        except Exception as exc:
            ultimo_erro = exc
            if tentativa < TENTATIVAS_LEITURA_ZIP - 1:
                try:
                    dormir(ESPERAS_LEITURA_ZIP_S[min(
                        tentativa,
                        len(ESPERAS_LEITURA_ZIP_S) - 1)])
                except Exception:
                    pass
    raise ultimo_erro


def validar_zip(caminho_zip):
    """Valida sem tocar em nada e sem executar codigo do zip.

    Devolve dict com versao, arquivos [(info, destino_relativo)]
    prontos pra extrair e ignorados [nomes]. Levanta
    ErroAtualizacao com o motivo se o zip nao serve.
    """
    if not caminho_zip or not os.path.isfile(caminho_zip):
        raise ErroAtualizacao("não achei esse arquivo zip.")
    if not str(caminho_zip).lower().endswith(".zip"):
        raise ErroAtualizacao(
            "isso não é um .zip. Arrasta o arquivo "
            "ultron-vX.Y.zip da atualização.")
    try:
        zf = _abrir_zip_com_retry(caminho_zip)
    except Exception:
        raise ErroAtualizacao(
            "esse zip está quebrado ou não é um zip de verdade. "
            "Não mexi em nada.")
    with zf:
        infos = zf.infolist()
        if len(infos) > MAX_ENTRADAS:
            raise ErroAtualizacao(
                "esse zip tem arquivos demais pra ser o Ultron. "
                "Não mexi em nada.")
        total = sum(i.file_size for i in infos)
        if total > MAX_BYTES_TOTAL:
            raise ErroAtualizacao(
                "esse zip é grande demais pra ser o Ultron. "
                "Não mexi em nada.")
        entradas = []  # (info, caminho_relativo_seguro)
        vistos = set()
        for info in infos:
            if info.is_dir():
                # Pasta tambem nao pode escapar.
                bruto = str(info.filename).replace("\\", "/")
                if bruto.startswith("/") or ".." in bruto.split("/"):
                    raise ErroAtualizacao(
                        "esse zip tem caminho perigoso "
                        "(tentando sair da pasta do Ultron). "
                        "Recusado, não mexi em nada.")
                continue
            if _eh_symlink(info):
                raise ErroAtualizacao(
                    "esse zip tem link simbólico (%s). Recusado "
                    "por segurança, não mexi em nada."
                    % info.filename)
            seguro = _caminho_seguro(info.filename)
            if seguro is None:
                raise ErroAtualizacao(
                    "esse zip tem caminho perigoso (%s, tentando "
                    "sair da pasta do Ultron). Recusado, não "
                    "mexi em nada." % info.filename)
            if info.file_size > MAX_BYTES_ARQUIVO:
                raise ErroAtualizacao(
                    "o arquivo %s dentro do zip é grande demais. "
                    "Recusado, não mexi em nada." % seguro)
            if seguro in vistos:
                raise ErroAtualizacao(
                    "esse zip tem arquivo repetido (%s). "
                    "Recusado, não mexi em nada." % seguro)
            vistos.add(seguro)
            entradas.append((info, seguro))
        if not entradas:
            raise ErroAtualizacao(
                "esse zip está vazio. Não mexi em nada.")

        # Pasta raiz unica (ultron-vX.Y/...): descasca ela.
        prefixo = ""
        primeiras = {rel.split("/")[0] for _i, rel in entradas}
        if len(primeiras) == 1:
            unico = primeiras.pop()
            if all("/" in rel for _i, rel in entradas):
                prefixo = unico + "/"
        arquivos = []
        ignorados = []
        for info, rel in entradas:
            destino = rel[len(prefixo):] if prefixo else rel
            if not destino or _caminho_seguro(destino) is None:
                raise ErroAtualizacao(
                    "esse zip tem caminho perigoso (%s). "
                    "Recusado, não mexi em nada." % rel)
            if _pode_extrair(destino):
                arquivos.append((info, destino))
            else:
                ignorados.append(destino)

        nomes = {dest for _i, dest in arquivos}
        pys = {n for n in nomes if n.lower().endswith(".py")
               and "/" not in n}
        principais = [n for n in PY_PRINCIPAIS if n in pys]
        if ("entalho.py" not in pys
                or len(pys) < MIN_PY_TOTAL
                or len(principais) < MIN_PY_PRINCIPAIS):
            raise ErroAtualizacao(
                "esse zip não parece ser do Ultron (falta "
                "entalho.py e os .py principais). Recusado, "
                "não mexi em nada.")

        # Compila em memoria (NAO executa): .py quebrado nem
        # entra, em vez de quebrar o Ultron depois de atualizar.
        versao = ""
        for info, destino in arquivos:
            if destino.lower().endswith(".py"):
                try:
                    codigo = _ler_entrada_zip(
                        caminho_zip, info.filename)
                except Exception:
                    raise ErroAtualizacao(
                        "não consegui ler %s dentro do zip "
                        "mesmo tentando de novo (arquivo em "
                        "uso/travado?). Recusado, não mexi "
                        "em nada." % destino)
                try:
                    compile(codigo, destino, "exec")
                except SyntaxError as exc:
                    raise ErroAtualizacao(
                        "o %s desse zip está com erro de código "
                        "(%s). Recusado, não mexi em nada."
                        % (destino, exc.msg))
                if destino == "entalho.py":
                    m = re.search(
                        rb"(?:DUKA|Ultron)\s+(v\d+\.\d+(?:\.\d+)?)",
                        codigo[:600])
                    if m:
                        versao = _versao_de_texto(
                            m.group(1).decode("utf-8", "replace"))
            elif destino == "LEIA-ME.md" and not versao:
                try:
                    texto = _ler_entrada_zip(
                        caminho_zip,
                        info.filename)[:4000].decode(
                        "utf-8", "replace")
                except Exception:
                    texto = ""
                m = re.search(r"(?:DUKA|Ultron)\s+(v\d+\.\d+(?:\.\d+)?)",
                              texto)
                if m:
                    versao = _versao_de_texto(m.group(1))
        # Versao do pacote = a MAIOR entre cabecalho/LEIA-ME,
        # pasta raiz e nome do zip. Se o cabecalho interno
        # atrasar em relacao ao nome do arquivo, gravar a menor
        # faria a automatica reinstalar o mesmo zip em loop.
        candidatas = [versao, _versao_de_texto(prefixo),
                      _versao_de_texto(os.path.basename(
                          str(caminho_zip)))]
        candidatas = [c for c in candidatas if _tupla_versao(c)]
        versao = (max(candidatas, key=_tupla_versao)
                  if candidatas else "")
        return {
            "versao": versao,
            "arquivos": arquivos,
            "ignorados": ignorados,
            "prefixo": prefixo,
        }


# -------------------------------------------------------------- backup --

def _pys_atuais(pasta):
    """(.py atuais da pasta e de oculto/, relativos com /)."""
    achados = []
    for raiz, dirs, nomes in os.walk(pasta):
        rel_raiz = os.path.relpath(raiz, pasta)
        if rel_raiz == ".":
            rel_raiz = ""
        # So a pasta do Ultron e oculto/: backup nao entra no
        # backup, nem pasta de dados/recording etc.
        dirs[:] = [d for d in dirs
                   if (rel_raiz == "" and d == "oculto")]
        for nome in nomes:
            if nome.lower().endswith(".py"):
                rel = (rel_raiz + "/" + nome) if rel_raiz else nome
                achados.append(rel)
    return sorted(achados)


def _nome_backup(pasta, prefixo="backup"):
    base = os.path.join(pasta, PASTA_BACKUPS)
    carimbo = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nome = "%s-%s" % (prefixo, carimbo)
    destino = os.path.join(base, nome)
    contador = 2
    while os.path.exists(destino):
        destino = os.path.join(base, "%s-%d" % (nome, contador))
        contador += 1
    return destino


def fazer_backup(pasta=None, prefixo="backup", adicionados=None):
    """Copia os .py atuais pra backups-atualizacao/<prefixo>-data/
    com um manifesto.json. Devolve o caminho do backup."""
    pasta = pasta or PASTA_PADRAO
    destino = _nome_backup(pasta, prefixo)
    os.makedirs(destino)
    copiados = []
    for rel in _pys_atuais(pasta):
        origem = os.path.join(pasta, *rel.split("/"))
        alvo = os.path.join(destino, *rel.split("/"))
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        shutil.copy2(origem, alvo)
        copiados.append(rel)
    manifesto = {
        "versao": versao_atual(pasta),
        "quando": datetime.now().isoformat(timespec="seconds"),
        "arquivos": copiados,
        "adicionados": list(adicionados or []),
    }
    with open(os.path.join(destino, "manifesto.json"), "w",
              encoding="utf-8") as f:
        json.dump(manifesto, f, ensure_ascii=False, indent=4)
    return destino


def backup_mais_recente(pasta=None):
    pasta = pasta or PASTA_PADRAO
    base = os.path.join(pasta, PASTA_BACKUPS)
    try:
        nomes = [n for n in os.listdir(base)
                 if n.startswith("backup-")
                 and os.path.isdir(os.path.join(base, n))]
    except Exception:
        return None
    if not nomes:
        return None
    return os.path.join(base, sorted(nomes)[-1])


_RE_PASTA_BACKUP = re.compile(
    r"^(backup|antes-de-voltar)-\d{4}-\d{2}-\d{2}_"
    r"\d{2}-\d{2}-\d{2}(-\d+)?$")


def limpar_backups_antigos(pasta=None):
    """Mantem SO o backup mais recente de cada familia
    (backup-* = versao anterior, pra 'voltar'; e
    antes-de-voltar-* = recuperacao manual) e apaga os
    mais antigos sozinho (pedido do Carlos, v6.9.5).

    Seguranca: so apaga pasta DIRETA de
    <pasta do Ultron>/backups-atualizacao/ com nome de
    backup de verdade; symlink nunca e seguido nem
    apagado; nada fora dessa pasta e tocado, nunca.
    Devolve a lista de nomes apagados."""
    pasta = pasta or PASTA_PADRAO
    base = os.path.join(pasta, PASTA_BACKUPS)
    try:
        nomes = os.listdir(base)
    except Exception:
        return []
    base_real = os.path.realpath(base)
    familias = {"backup": [], "antes-de-voltar": []}
    for nome in nomes:
        m = _RE_PASTA_BACKUP.match(nome)
        if not m:
            continue
        caminho = os.path.join(base, nome)
        # Symlink (mesmo apontando pra dentro) fica:
        # apagar seguindo link e como se apaga o que
        # nao deve. Arquivo solto tambem fica.
        if os.path.islink(caminho) \
                or not os.path.isdir(caminho):
            continue
        if os.path.dirname(os.path.realpath(caminho)) \
                != base_real:
            continue
        familias[m.group(1)].append(nome)
    apagados = []
    for familia, lista in familias.items():
        # Nome com carimbo ordena igual a data; o mais
        # recente (ultimo) e o da versao anterior.
        for nome in sorted(lista)[:-1]:
            caminho = os.path.join(base, nome)
            try:
                shutil.rmtree(caminho)
                apagados.append(nome)
            except Exception:
                pass
    return apagados


# ----------------------------------------------------------- atualizar --

def _destino_dentro(pasta, relativo):
    """Caminho absoluto garantido dentro da pasta do Ultron."""
    destino = os.path.normpath(
        os.path.join(pasta, *relativo.split("/")))
    raiz = os.path.normpath(pasta)
    if destino != raiz and not destino.startswith(raiz + os.sep):
        raise ErroAtualizacao(
            "caminho fora da pasta do Ultron recusado: %s"
            % relativo)
    return destino


def aplicar_atualizacao(caminho_zip, pasta=None, automatica=False,
                        origem_pedido="", zip_origem=""):
    """Valida, faz backup, troca os arquivos do pacote e grava
    versao + marcador + habito. NAO reinicia (quem chama decide:
    a tela chama o reinicio robusto; teste nao reinicia).

    Dados/chaves (.json) nunca sao tocados. Se algo falhar no
    meio da troca, tenta restaurar o backup sozinho.
    """
    pasta = pasta or PASTA_PADRAO
    info_zip = validar_zip(caminho_zip)
    destinos = [dest for _i, dest in info_zip["arquivos"]]
    adicionados = [d for d in destinos
                   if not os.path.exists(_destino_dentro(pasta, d))]
    versao_anterior = versao_atual(pasta)
    backup = fazer_backup(pasta, adicionados=adicionados)

    # Extrai pra uma pasta temporaria DENTRO da pasta do Ultron
    # e so depois move por cima (os.replace): zip quebrado no
    # meio nao deixa o Ultron metade novo, metade velho.
    staging = tempfile.mkdtemp(
        prefix=".atualizacao-staging-", dir=pasta)
    try:
        # v7.10.8: cada arquivo lido com retry curto
        # pro staging; se um nao ler, recusa ANTES de
        # trocar qualquer arquivo (nunca parcial).
        for info, destino in info_zip["arquivos"]:
            alvo = os.path.join(staging, *destino.split("/"))
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            try:
                dados = _ler_entrada_zip(
                    caminho_zip, info.filename)
            except Exception:
                raise ErroAtualizacao(
                    "não consegui ler %s dentro do zip "
                    "mesmo tentando de novo (arquivo em "
                    "uso/travado?). Recusado antes de "
                    "trocar qualquer arquivo, não mexi "
                    "em nada." % destino)
            with open(alvo, "wb") as saida:
                saida.write(dados)
        try:
            for destino in destinos:
                origem = os.path.join(staging, *destino.split("/"))
                alvo = _destino_dentro(pasta, destino)
                os.makedirs(os.path.dirname(alvo), exist_ok=True)
                os.replace(origem, alvo)
        except Exception as exc:
            # Troca falhou no meio: volta o backup por cima.
            try:
                _restaurar_backup(backup, pasta)
            except Exception:
                pass
            raise ErroAtualizacao(
                "a atualização tropeçou no meio (%s) e eu "
                "restaurei o backup — o Ultron continua como "
                "estava." % exc)
    finally:
        shutil.rmtree(staging, ignore_errors=True)

    versao_nova = info_zip["versao"]
    if versao_nova:
        gravar_versao_atual(versao_nova, pasta)
    # Marcador pendente primeiro (com habito ainda nao
    # marcado): se algo cair entre aqui e a proxima abertura,
    # ela reconhece a versao e marca o habito uma vez so.
    gravar_marcador(versao_nova, pasta, automatica=automatica,
                    backup=backup, habito_marcado=False,
                    origem_pedido=origem_pedido,
                    zip_nome=os.path.basename(
                        str(caminho_zip or "")),
                    zip_origem=zip_origem)
    limpar_bytecode(pasta)
    # So o backup da versao anterior fica (v6.9.5).
    backups_apagados = limpar_backups_antigos(pasta)
    return {
        "versao": versao_nova,
        "versao_anterior": versao_anterior,
        "backup": backup,
        "arquivos": destinos,
        "ignorados": info_zip["ignorados"],
        "adicionados": adicionados,
        "automatica": bool(automatica),
        "backups_apagados": backups_apagados,
    }


def _restaurar_backup(backup, pasta):
    """Restaura os .py de um backup e apaga os adicionados."""
    manifesto = {}
    try:
        with open(os.path.join(backup, "manifesto.json"), "r",
                  encoding="utf-8") as f:
            manifesto = json.load(f)
    except Exception:
        manifesto = {}
    restaurados = []
    for raiz, _dirs, nomes in os.walk(backup):
        for nome in nomes:
            if not nome.lower().endswith(".py"):
                continue
            origem = os.path.join(raiz, nome)
            rel = os.path.relpath(origem, backup).replace(
                os.sep, "/")
            if _caminho_seguro(rel) is None:
                continue
            alvo = _destino_dentro(pasta, rel)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            shutil.copy2(origem, alvo)
            restaurados.append(rel)
    removidos = []
    for rel in manifesto.get("adicionados") or []:
        if _caminho_seguro(rel) is None:
            continue
        alvo = _destino_dentro(pasta, rel)
        # So apaga arquivo do pacote que a atualizacao adicionou
        # (nunca dado/chave, nunca fora da pasta do Ultron).
        if _pode_extrair(rel) and os.path.isfile(alvo):
            try:
                os.remove(alvo)
                removidos.append(rel)
            except Exception:
                pass
    return restaurados, removidos, manifesto


def voltar_versao_anterior(pasta=None):
    """Restaura o backup mais recente. Antes, guarda os .py
    atuais num 'antes-de-voltar-*' (recuperacao manual), que
    nao conta como backup pra proxima volta."""
    pasta = pasta or PASTA_PADRAO
    backup = backup_mais_recente(pasta)
    if not backup:
        raise ErroAtualizacao(
            "ainda não tem backup de atualização pra voltar. "
            "O backup nasce sozinho na primeira atualização "
            "pelo zip.")
    try:
        fazer_backup(pasta, prefixo="antes-de-voltar")
    except Exception:
        pass
    restaurados, removidos, manifesto = _restaurar_backup(
        backup, pasta)
    versao = _versao_de_texto(manifesto.get("versao") or "")
    if versao:
        gravar_versao_atual(versao, pasta)
    gravar_marcador(versao, pasta, backup=backup, voltou=True)
    limpar_bytecode(pasta)
    backups_apagados = limpar_backups_antigos(pasta)
    return {
        "versao": versao,
        "backup": backup,
        "restaurados": restaurados,
        "removidos": removidos,
        "backups_apagados": backups_apagados,
    }


# ---------------------------------------------- atualizacao automatica --

def _assinatura(caminho):
    try:
        st = os.stat(caminho)
        return {"nome": os.path.basename(caminho),
                "tamanho": st.st_size,
                "mtime": int(st.st_mtime)}
    except Exception:
        return {"nome": os.path.basename(str(caminho)),
                "tamanho": -1, "mtime": -1}


def procurar_zip_novo(pasta=None, downloads=None):
    """Maior ultron-v*.zip da pasta Downloads com versao maior
    que a atual. Devolve (caminho, versao) ou (None, '')."""
    pasta = pasta or PASTA_PADRAO
    downloads = downloads or pasta_downloads()
    atual = _tupla_versao(versao_atual(pasta))
    melhor = None
    melhor_tupla = None
    try:
        nomes = os.listdir(downloads)
    except Exception:
        return None, ""
    for nome in nomes:
        if not nome.lower().endswith(".zip"):
            continue
        if not nome.lower().startswith(("ultron", "duka")):
            continue
        tupla = _tupla_versao(nome)
        if tupla is None:
            continue
        if atual is not None and tupla <= atual:
            continue  # igual/mais velho: ignora, nao reinstala
        caminho = os.path.join(downloads, nome)
        if not os.path.isfile(caminho):
            continue
        if melhor_tupla is None or tupla > melhor_tupla:
            melhor, melhor_tupla = caminho, tupla
    if melhor is None:
        return None, ""
    return melhor, formatar_versao(melhor_tupla)


def verificar_automatica(pasta=None, downloads=None):
    """Um ciclo da atualizacao automatica (sem Qt, sem reiniciar).

    Devolve dict com 'acao': 'desligada' | 'nada' | 'atualizou'
    | 'recusou'. Zip invalido mais novo e registrado pela
    assinatura (nome+tamanho+mtime) e NAO e tentado de novo em
    loop; se o Carlos baixar outro arquivo com o mesmo nome, a
    assinatura muda e tenta de novo.
    """
    pasta = pasta or PASTA_PADRAO
    if not automatica_ligada(pasta):
        return {"acao": "desligada"}
    caminho, versao = procurar_zip_novo(pasta, downloads)
    if not caminho:
        return {"acao": "nada"}
    config = ler_config(pasta)
    assinatura = _assinatura(caminho)
    if config.get("ultimo_recusado") == assinatura:
        return {"acao": "nada", "recusado_antes": caminho}
    try:
        resultado = aplicar_atualizacao(
            caminho, pasta=pasta, automatica=True)
    except ErroAtualizacao as exc:
        config = ler_config(pasta)
        config["ultimo_recusado"] = assinatura
        salvar_config(config, pasta)
        return {"acao": "recusou", "zip": caminho,
                "versao": versao, "motivo": str(exc)}
    config = ler_config(pasta)
    config.pop("ultimo_recusado", None)
    salvar_config(config, pasta)
    resultado = dict(resultado)
    resultado["acao"] = "atualizou"
    resultado["zip"] = caminho
    return resultado


def verificar_automatica_correio(pasta=None,
                                 pasta_correio=None):
    """Um ciclo da vigia do correio (sem Qt, sem
    reiniciar). Devolve dict com 'acao':
    'nada' | 'avisar' | 'atualizou' | 'recusou'.

    Toggle DESLIGADO (padrao): zip mais novo na pasta
    do correio NAO instala — devolve 'avisar' uma vez
    so por arquivo (assinatura nome+tamanho+mtime
    guardada; o mesmo zip nao avisa de novo).
    Toggle LIGADO: valida e instala pelo mesmo
    aplicar_atualizacao de sempre; zip invalido e
    recusado uma vez, sem loop."""
    pasta = pasta or PASTA_PADRAO
    correio = pasta_correio or pasta_correio_local(pasta)
    caminho, versao = procurar_zip_novo(pasta, correio)
    config = ler_config(pasta)
    config["ultima_checagem_correio"] = __import__(
        "time").time()
    salvar_config(config, pasta)
    if not caminho:
        return {"acao": "nada"}
    assinatura = _assinatura(caminho)
    if not automatica_correio_ligada(pasta):
        if config.get("ultimo_avisado_correio") == assinatura:
            return {"acao": "nada", "avisado_antes": caminho}
        config["ultimo_avisado_correio"] = assinatura
        salvar_config(config, pasta)
        return {"acao": "avisar", "zip": caminho,
                "versao": versao}
    # Teste extremo rodando (v7.21.9): nao reinicia
    # no meio da bateria (18/12 08:58 a atualizacao
    # cortou o relay). Marcador fresco segura; velho
    # (>10 min, queda) nao trava atualizacao.
    try:
        _marc = os.path.join(
            pasta, "teste_extremo_rodando.json")
        if os.path.isfile(_marc) and \
                __import__("time").time() - \
                os.path.getmtime(_marc) < 600:
            return {"acao": "nada",
                    "aguardando_teste_extremo": caminho}
    except Exception:
        pass
    if config.get("ultimo_recusado_correio") == assinatura:
        return {"acao": "nada", "recusado_antes": caminho}
    try:
        resultado = aplicar_atualizacao(
            caminho, pasta=pasta, automatica=True)
    except ErroAtualizacao as exc:
        config = ler_config(pasta)
        config["ultimo_recusado_correio"] = assinatura
        salvar_config(config, pasta)
        return {"acao": "recusou", "zip": caminho,
                "versao": versao, "motivo": str(exc)}
    config = ler_config(pasta)
    config.pop("ultimo_recusado_correio", None)
    config.pop("ultimo_avisado_correio", None)
    salvar_config(config, pasta)
    resultado = dict(resultado)
    resultado["acao"] = "atualizou"
    resultado["zip"] = caminho
    resultado["origem"] = "correio"
    return resultado


# --------------------------------- "se atualize" (v7.1.2) --
# Print real do Telegram: "Chegou sua nova versao se
# atualize" caiu no imperativo solto do atualizacao_pc
# ("atualize" em qualquer posicao = PC) e ele conferiu
# o apt em vez de se atualizar. Aqui mora o dono certo:
# reflexivo ("se atualize"), "sua nova versao",
# "atualiza voce/o ultron", "instala sua nova versao/
# o zip novo" sao o PROPRIO Ultron. "Atualiza o pc"
# continua sistema; mapa/papel de parede/memoria etc.
# nao entram; instrucao permanente ("quando chegar
# sua nova versao se atualize") vira regra, nao ordem
# de agora; passado ("voce se atualizou?") nao e ordem.

def _sem_acento_pedido(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c))


def _limpo_pedido(texto):
    return re.sub(r"\s+", " ",
                  _sem_acento_pedido(texto).lower()).strip()


_PADROES_AUTOATUALIZACAO = (
    # Reflexivo imperativo: "se atualize", "se atualiza
    # ai", "atualize-se".
    r"\bse\s+(?:atualiza|atualize|atualizai)\b",
    r"\b(?:atualiza|atualize)-se\b",
    r"\b(?:atualizese|atualizase)\b",
    # Modal + reflexivo infinitivo: "pode se atualizar",
    # "quero que voce se atualize" (imperativo acima),
    # "bora se atualizar", "se atualizar agora".
    r"\b(?:pode|consegue|bora|vamos|precisa|preciso|"
    r"manda|vai|va|quero)\b[^.]{0,25}\bse\s+atualizar\b",
    r"\bse\s+atualizar\s+agora\b",
    r"^se\s+atualizar(?:\s+(?:agora|ai|logo))?[.!?]*$",
    # v7.5.6: "atualiza ai" / "atualize agora"
    # sozinhos (ancorado: com objeto — "atualiza a
    # lista de compras" — nao e autoatualizacao).
    r"^(?:atualiza|atualize|atualizai)"
    r"(?:\s+(?:ai|agora|logo|por\s+favor))+[.!?]*$",
    # v7.7.6: solto, sem objeto, e dele ("atualiza",
    # "atualizar", "atualiza por favor") — ancorado:
    # com objeto alheio ("atualiza a lista") nao e.
    # Typos do verbo tambem ("atualizaa", "atualisa",
    # "atuaiza", "atuliza"), sempre ancorados ou com
    # ele/voce de objeto (padrao seguinte).
    r"^(?:nao\s+)?(?:atualiza+|atualize+|atualizar+|atualizai|"
    r"atualisa+|atualisar|atuaiza+|atuaizar|"
    r"atuliza+|atulizar|atualza+|atualzar)"
    r"(?:\s+(?:ai|agora|logo|por\s+favor|pra\s+mim|"
    r"para\s+mim))*[.!?]*$",
    r"\b(?:atualizaa+|atualisa+|atualisar|atuaiza+|"
    r"atuaizar|atuliza+|atulizar|atualza+|atualzar)"
    r"\s+(?:ai\s+|aqui\s+|agora\s+)?(?:o\s+|a\s+)?"
    r"(?:voce|vc|ultron)\b",
    r"^(?:nao\s+)?(?:pode|manda|bora|quero|vai)\s+"
    r"(?:atualiza+|atualizar+|atualisa+|atuaiza+|"
    r"atuliza+)(?:\s+(?:ai|agora|logo))?[.!?]*$",
    # Verbo + ele mesmo: "atualiza voce", "atualize o
    # ultron", "atualizar voce", "atualiza ai o ultron".
    r"\b(?:atualiza|atualize|atualizar|atualizai)\s+"
    r"(?:ai\s+|aqui\s+|agora\s+)?(?:o\s+|a\s+)?"
    r"(?:voce|vc|ultron)\b",
    # A versao dele: "chegou sua nova versao", "sua nova
    # versao chegou", "instala sua nova versao", "tem
    # atualizacao pra voce", "nova versao do ultron".
    r"\b(?:sua|tua)\s+(?:nova\s+)?(?:versao|atualizacao)\b",
    r"\b(?:versao|atualizacao)\s+(?:nova\s+)?"
    r"(?:sua|do\s+ultron|pra\s+voce|para\s+voce)\b",
    r"\bnova\s+versao\s+(?:do\s+ultron|pra\s+voce|"
    r"para\s+voce)\b",
    r"\batualizacao\s+(?:pra|para)\s+(?:voce|vc|ti)\b",
    # "chegou/saiu/baixei a nova versao" dito pra ele.
    r"\b(?:chegou|chegaram|saiu|sairam|baixei|deixei|"
    r"coloquei|mandei|tem)\b[^.]{0,30}"
    r"\b(?:nova\s+versao|versao\s+nova)\b",
    # Instalar/aplicar o pacote dele: "instala o zip
    # novo", "instala a nova versao", "atualiza pelo
    # zip", "instala a v7.1.2", "instala o ultron novo".
    r"\b(?:instala|instale|instalar|atualiza|atualize|"
    r"atualizar|aplica|aplique|aplicar)\b[^.]{0,25}"
    r"\b(?:zip|nova\s+versao|versao\s+nova)\b",
    r"\binstala(?:r)?\s+(?:a\s+|o\s+)?v\d+\.\d+",
    r"\binstala(?:r)?\b[^.]{0,20}\bultron\b",
)

_OUTRO_DONO_VERSAO = (
    r"(?:mint|linux|sistema|windows|android|celular|"
    r"telefone|tv|televisao|app|aplicativo|programa|"
    r"jogo|spotify|instagram|whatsapp|navegador|"
    r"roteador|modem|mapa|papel\s+de\s+parede|"
    r"memoria|correio|musica)")


def reconhecer_pedido_autoatualizacao(texto):
    """Pedido de atualizar o PROPRIO Ultron (v7.1.2).

    Devolve None, ou dict {negacao: bool}. A frase do
    print ("Chegou sua nova versao se atualize") e as
    variacoes ("se atualize", "atualiza voce",
    "instala sua nova versao") entram; "atualiza o
    pc/mapa/papel de parede", versao de outro dono
    ("nova versao do mint"), condicional ("se
    atualizar me avisa"), passado ("se atualizou?") e
    instrucao permanente ("quando chegar...") nao."""
    original = str(texto or "").strip()
    if not original:
        return None
    # v7.29.6: pergunta de versao ("qual tua
    # versao", "qual sua versao mesmo") e LEITURA,
    # nunca ordem de atualizar — o padrao "tua
    # versao" abaixo roubava a pergunta e a porta
    # recusava como acao de tela (estresse 21/12,
    # 7/7). "Chegou sua nova versao se atualize"
    # continua ordem (tem nova/chegou/verbo).
    try:
        import conhecidos_rapidos as _cr_up
        if _cr_up.eh_pergunta_versao(original):
            return None
    except Exception:
        pass
    t = _limpo_pedido(original)
    t = re.sub(r"^(ei|oi|ola|hey)[, ]+", "", t)
    t = re.sub(r"^(?:ei |oi |ola )?(?:duka|ultron|jarvis)[, ]+", "", t).strip()
    if not t:
        return None
    # Instrucao permanente nao e ordem de agora.
    if any(marca in t for marca in (
            "sempre que", "quando chegar", "quando tiver",
            "quando houver", "toda vez",
            "de agora em diante", "a partir de agora",
            "me avisa quando", "me avise quando",
            "se chegar")):
        return None
    # Atualizacao automatica (interruptor) nao e isto.
    if "atualizacao automatica" in t or \
            "atualizacoes automaticas" in t:
        return None
    reflexivo = bool(re.search(
        r"\bse\s+(?:atualiza|atualize|atualizai)\b"
        r"|\b(?:atualiza|atualize)-se\b", t))
    # Marcador forte dele: reflexivo, "sua versao",
    # verbo+voce/ultron. Com marcador forte, um
    # "atualiza o pc" na mesma frase nao rouba o
    # pedido (a resposta avisa que e a dele, nao a
    # do PC); sem marcador forte, objeto PC manda.
    dele = reflexivo or bool(re.search(
        r"\b(?:voce|vc|ultron)\b", t)) or bool(re.search(
        r"\b(?:sua|tua)\s+(?:nova\s+)?"
        r"(?:versao|atualizacao)\b", t))
    # Versao/atualizacao de outro dono, sem falar dele:
    # "chegou a nova versao do mint, atualiza o pc".
    if not dele and re.search(
            r"\b(?:versao|atualizacao)\b[^.]{0,20}"
            r"\b(?:do|da|de)\s+" + _OUTRO_DONO_VERSAO
            + r"\b", t):
        return None
    # Objeto explicito do PC/sistema sem marcador dele:
    # "atualiza o pc" e sistema, nunca autoatualizacao.
    if not dele and re.search(
            r"\b(?:atualiza|atualize|atualizar)\b"
            r"[^.]{0,20}\b(?:pc|computador|sistema|"
            r"linux|mint|notebook|maquina)\b", t):
        return None
    achado = None
    for padrao in _PADROES_AUTOATUALIZACAO:
        achado = re.search(padrao, t)
        if achado:
            break
    if not achado:
        return None
    # Negacao colada no pedido: "nao se atualize",
    # "nao quero que voce se atualize", "se atualize
    # nao" — confirma e nao mexe em nada.
    antes = t[max(0, achado.start() - 45):achado.start()]
    depois = t[achado.end():achado.end() + 12]
    # v7.7.6: "nao atualiza" o nao entra no proprio
    # casamento ancorado.
    comeco = t[achado.start():achado.start() + 12]
    if re.search(r"\b(?:nao|nunca|jamais)\b[^.]*$", antes) \
            or re.match(r"(?:nao|nunca|jamais)\b", comeco) \
            or re.match(r"\s+(?:nao|nunca)\b", depois):
        return {"negacao": True}
    return {"negacao": False}


def _zips_ultron_em(pasta_busca, rotulo):
    """ultron-v*.zip de verdade numa pasta (sem descer
    subpasta, sem executar nada): lista de dicts."""
    achados = []
    try:
        nomes = os.listdir(pasta_busca)
    except Exception:
        return achados
    for nome in nomes:
        baixo = nome.lower()
        if not baixo.endswith(".zip") \
                or not baixo.startswith(("ultron", "duka")):
            continue
        tupla = _tupla_versao(nome)
        if tupla is None:
            continue
        caminho = os.path.join(pasta_busca, nome)
        if not os.path.isfile(caminho):
            continue
        achados.append({
            "nome": nome, "caminho": caminho,
            "versao": formatar_versao(tupla),
            "tupla": tupla, "origem": rotulo})
    return achados


def procurar_zip_novo_pedido(pasta=None, downloads=None,
                             pasta_correio=None):
    """Procura zip mais novo que o atual nos Downloads
    E na pasta do correio (v7.1.2, pedido "se
    atualize"). Empate de versao: Downloads primeiro
    (foi onde ele baixou). Devolve dict com caminho/
    versao/origem do escolhido (ou vazios), onde
    procurou e os zips iguais/mais velhos achados —
    pra resposta honesta quando nao tem zip novo."""
    pasta = pasta or PASTA_PADRAO
    downloads = downloads or pasta_downloads()
    correio = pasta_correio or pasta_correio_local(pasta)
    atual = versao_atual(pasta)
    atual_tupla = _tupla_versao(atual)
    procurado = [
        {"rotulo": "downloads", "pasta": downloads,
         "existe": os.path.isdir(downloads)},
        {"rotulo": "correio", "pasta": correio,
         "existe": os.path.isdir(correio)},
    ]
    todos = (_zips_ultron_em(downloads, "downloads")
             + _zips_ultron_em(correio, "correio"))
    novos = [z for z in todos
             if atual_tupla is None
             or z["tupla"] > atual_tupla]
    velhos = [z for z in todos if z not in novos]
    escolhido = max(novos, key=lambda z: z["tupla"]) \
        if novos else None
    return {
        "caminho": escolhido["caminho"] if escolhido
        else "",
        "nome": escolhido["nome"] if escolhido else "",
        "versao": escolhido["versao"] if escolhido
        else "",
        "origem": escolhido["origem"] if escolhido
        else "",
        "atual": atual,
        "procurado": procurado,
        "encontrados_velhos": [
            {"nome": z["nome"], "versao": z["versao"],
             "origem": z["origem"]} for z in velhos],
    }


def _rotulo_origem_zip(origem):
    return ("na pasta do correio" if origem == "correio"
            else "nos Downloads")


def atualizar_a_pedido(pasta=None, downloads=None,
                       pasta_correio=None, origem="chat",
                       sincronizar=None, progresso=None):
    """O "se atualize" de verdade (v7.1.2), sem Qt e
    sem reiniciar (quem chama reinicia e avisa).

    Procura zip novo nos Downloads e na pasta do
    correio; nao achando local e sendo a pasta real do
    correio, tenta baixar da caixa (rclone copy, via
    correio.baixar_da_caixa) e procura de novo — a
    Muse pode ter acabado de subir o zip. Achando,
    valida e instala pelo aplicar_atualizacao de
    sempre (backup, dados/chaves intactos, marcador
    com a origem do pedido). Sem zip novo ou com zip
    recusado, devolve mensagem honesta dizendo onde
    procurou. sincronizar: callable de teste que
    substitui a descida do correio; pasta_correio
    explicita (teste) nao sincroniza sozinha.
    progresso (v7.7.6): callable opcional chamado
    com "conferindo"/"baixando"/"aplicando" pro
    botao da Inicio; erro dele nunca quebra nada."""
    def _prog(fase):
        if progresso is not None:
            try:
                progresso(fase)
            except Exception:
                pass
    pasta = pasta or PASTA_PADRAO
    _prog("conferindo")
    busca = procurar_zip_novo_pedido(
        pasta=pasta, downloads=downloads,
        pasta_correio=pasta_correio)
    erro_sync = ""
    if not busca["caminho"] and (
            sincronizar is not None
            or pasta_correio is None):
        _prog("baixando")
        try:
            if sincronizar is not None:
                resultado_sync = sincronizar()
            else:
                import correio as _correio
                resultado_sync = _correio.baixar_da_caixa(
                    pasta_dados=pasta)
            if isinstance(resultado_sync, dict) \
                    and not resultado_sync.get("ok", True):
                erro_sync = str(
                    resultado_sync.get("erro") or "")
        except Exception as exc:
            erro_sync = str(exc)
        busca = procurar_zip_novo_pedido(
            pasta=pasta, downloads=downloads,
            pasta_correio=pasta_correio)
    base = {"procurado": busca["procurado"],
            "atual": busca["atual"],
            "encontrados_velhos":
                busca["encontrados_velhos"]}
    if not busca["caminho"]:
        onde = " e ".join(
            "%s (%s%s)" % (
                "Downloads" if p["rotulo"] == "downloads"
                else "a pasta do correio",
                p["pasta"],
                "" if p["existe"]
                else " — a pasta nem existe ainda")
            for p in busca["procurado"])
        velhos = busca["encontrados_velhos"]
        detalhe_velhos = ""
        if velhos:
            detalhe_velhos = (
                " O que eu achei foi %s, que %s mais "
                "nova que eu — não reinstalo versão "
                "igual/velha por cima." % (
                    ", ".join(
                        "%s %s" % (
                            z["nome"],
                            _rotulo_origem_zip(
                                z["origem"]))
                        for z in velhos[:4]),
                    "não é" if len(velhos) == 1
                    else "não são"))
        detalhe_sync = (
            " Tentei baixar da caixa do correio antes "
            "de desistir e não deu (%s)." % erro_sync
            if erro_sync else "")
        # v7.7.6: desfecho curto e honesto (Senhor).
        # Conferi de verdade (local + descida do
        # correio quando cabia) e nao ha mais nova:
        # "Ja esta na ultima". Se a descida falhou,
        # nao afirmo ultima: confesso a causa curta.
        atual_txt = busca["atual"] or "versão atual"
        if erro_sync:
            mensagem = (
                "Não consegui conferir o correio, "
                "Senhor: %s. Sigo na %s, sem baixar "
                "nada." % (erro_sync, atual_txt))
        elif velhos:
            mensagem = (
                "Já está na última, Senhor: %s. "
                "Só achei zip igual/mais velho (%s); "
                "não reinstalo por cima."
                % (atual_txt,
                   ", ".join(z["nome"]
                             for z in velhos[:2])))
        else:
            mensagem = (
                "Já está na última, Senhor: %s. "
                "Não achei versão nova no correio."
                % atual_txt)
        return dict(base, estado="sem_zip",
                    mensagem=mensagem, zip="",
                    versao="", origem_zip="")
    _prog("aplicando")
    try:
        resultado = aplicar_atualizacao(
            busca["caminho"], pasta=pasta,
            automatica=False, origem_pedido=origem,
            zip_origem=busca["origem"])
    except ErroAtualizacao as exc:
        try:
            import log_reinicio as _log_erro
            _log_erro.relatar_erro_async({
                "area": "atualizador",
                "tentou": "validar/instalar zip novo "
                          "do correio/downloads",
                "aconteceu": "zip recusado: %s"
                             % str(exc)[:160],
                "causa_possivel": "arquivo do zip em "
                                  "uso/travado, zip "
                                  "quebrado ou pacote "
                                  "invalido"})
        except Exception:
            pass
        return dict(
            base, estado="recusou", zip=busca["caminho"],
            versao=busca["versao"],
            origem_zip=busca["origem"],
            mensagem=(
                "Falhou, Senhor: achei o %s %s, mas "
                "recusei na validação (%s). Não mexi "
                "em nada e sigo na %s."
                % (busca["nome"],
                   _rotulo_origem_zip(busca["origem"]),
                   exc, busca["atual"] or "versão atual")))
    except Exception as exc:
        return dict(
            base, estado="recusou", zip=busca["caminho"],
            versao=busca["versao"],
            origem_zip=busca["origem"],
            mensagem=(
                "Falhou, Senhor: achei o %s %s, mas "
                "tropecei instalando (%s). Não juro "
                "que atualizei — confere a versão na "
                "tela."
                % (busca["nome"],
                   _rotulo_origem_zip(busca["origem"]),
                   exc)))
    versao_nova = resultado.get("versao") \
        or busca["versao"]
    anterior = resultado.get("versao_anterior") \
        or busca["atual"]
    aviso_telegram = (
        " e no Telegram" if origem == "telegram"
        else "")
    mensagem = ("Atualizei para a %s, Senhor. "
                "Reiniciando..." % versao_nova)
    return dict(base, estado="atualizou",
                mensagem=mensagem, zip=busca["caminho"],
                versao=versao_nova,
                versao_anterior=anterior,
                origem_zip=busca["origem"],
                backup=resultado.get("backup") or "")
