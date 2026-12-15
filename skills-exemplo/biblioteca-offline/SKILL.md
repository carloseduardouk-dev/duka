---
name: Biblioteca offline modular
description: Módulos/pacotes offline no PC principal com interruptor por módulo, tamanho antes de baixar e aprovação do Senhor por pacote; ideia surrupiada com crédito do NOMAD, sem baixar/instalar nada de terceiros
author: Ultron (pedido do Senhor, v7.6.4)
version: 1.0
gatilhos: biblioteca offline, o que tem offline, liga o módulo, desliga o módulo, baixa o pacote
---

# Biblioteca offline modular — ideia surrupiada com crédito (v7.6.4)

Pedido do Senhor: biblioteca offline modular no PC principal, com
interruptores (liga/desliga por módulo), mostrar o tamanho antes de
baixar, aprovação dele por pacote antes de qualquer download,
essencial ligado por padrão e o resto desligado.

## Crédito — NOMAD

A ideia é **surrupiada com crédito do NOMAD** (palavra do Senhor:
"surrupiar", nunca "roubar"): um servidor offline modular, em que
cada módulo de conhecimento/serviço local tem seu próprio
interruptor, o essencial fica ligado e o opcional só entra quando o
dono quer — pensado pra funcionar sem internet, no hardware que a
pessoa já tem. O que entrou aqui é esse **conceito**, reimplementado
leve no desenho do Ultron (`biblioteca_offline.py` +
`biblioteca_offline_tela.py`, só biblioteca padrão do Python, PC
fraco A10/8GB). **Nenhum código do NOMAD foi copiado e nada de
terceiros foi baixado ou instalado nesta versão.**

## O que foi aproveitado (conceito, não código)

- **Modular com interruptor por módulo**: catálogo local
  (essencial, leis, mapa de Itaguaí, primeiros socorros,
  dicionário, receitas, manual da moto, enciclopédia resumida),
  cada um com nome simples, pra que serve, tamanho e estado
  (ligado/desligado/baixado/não baixado) em
  **Configurações > Biblioteca**.
- **Essencial ligado, resto desligado**: de fábrica só o núcleo
  (comandos locais, memória, diário, olhos) está ligado — e ele
  não desliga, só o "dorme" fecha os olhos. Opcional desligado
  não roda nem é consultado; religar restaura. O estado persiste
  após reinício e atualização (`biblioteca_offline_estado.json`,
  local, fora do zip).
- **Tamanho antes, aprovação por pacote**: "baixa <pacote>" (ou o
  botão Baixar) mostra o tamanho e pede o "sim" dele; sem o sim,
  zero download. Com o sim, espaço em disco é conferido antes e
  o checksum (sha256) depois; falha apaga o parcial e confessa
  curto. Nunca sudo, nunca download pesado automático.

## Limite honesto desta versão

Os pacotes opcionais futuros ainda **não têm fonte segura ligada**
(url https + sha256 no catálogo). Pedir pra baixar um deles mostra
o tamanho estimado, pede o sim e, com o sim, confessa que a fonte
ainda não está ligada — **não baixa nada e não finge**. O motor de
download (https, espaço, checksum, arquivo parcial que só vira
pacote se conferir) já está pronto e testado com fakes; quando uma
fonte real e segura entrar no catálogo, o mesmo fluxo baixa de
verdade, sempre um pacote por vez e só com o sim dele.

## Regras do Ultron por cima da ideia

Comando local sem cérebro na Conversa e no Telegram do dono
("biblioteca offline", "o que tem offline?", "liga/desliga
<módulo>", "baixa <pacote>", com paráfrases/typos); aprovado do bot
barrado de ligar/desligar/baixar, estranho em silêncio; conversa
comum não é roubada ("vou na biblioteca", "baixa o volume", "liga
a luz" seguem conversa/comando de sempre); segredo nunca em
chat/log/zip; Diário só do que aconteceu.
