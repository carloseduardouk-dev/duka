---
name: Olho de Deus leve
description: Mapa 2D leve com camadas públicas ligáveis (clima, radar, queimadas, marés, câmeras públicas cadastradas, ISS), fonte e horário em cada camada, sem fingir dado; ideia surrupiada com crédito do @lucasvictor.ai
author: Ultron (pedido do Senhor, v7.7.8)
version: 1.0
gatilhos: olho de deus, abre o olho de deus, liga a camada, desliga a camada
---

# Olho de Deus leve — ideia surrupiada com crédito (v7.7.8)

Pedido do Senhor: a versão **leve** do globo com camadas de
informação pública, pro PC dele (AMD A10 + GT 730, 8 GB).

## Crédito — @lucasvictor.ai

A ideia é **surrupiada com crédito do reel do @lucasvictor.ai**
(https://www.instagram.com/reel/DfN-EM7zyJy/ — globo 3D com
camadas de informação pública; palavra do Senhor: "surrupiar",
nunca "roubar"). O que entrou aqui é esse **conceito**,
reimplementado leve no desenho do Ultron (`olho_deus.py` +
`olho_deus_tela.py`, mapa 2D esquemático desenhado com QPainter,
só biblioteca padrão). **Nenhum código de terceiros foi copiado.**

## O que foi aproveitado (conceito, não código)

- **Camadas ligáveis por interruptor**, cada uma com fonte e
  horário, sem fingir tempo real: clima (Open-Meteo), radar de
  chuva (RainViewer, quadro de ~10 min), queimadas
  (INPE/BDQueimadas), marés (Open-Meteo Marine, modelo — não é
  tábua da DHN), satélites (ISS, wheretheiss.at) e câmeras só
  públicas cadastradas e confirmadas pelo Senhor.
- **Camada sem fonte confessa**: raios e trânsito são conhecidas,
  ainda não integradas — a tela diz isso e não inventa dado.
- **Leve**: busca só ao abrir a tela/camada ou no Atualizar
  manual, timeout curto, cache com idade rotulada; no perfil
  leve do governador o Olho não busca sozinho (os olhos/câmera
  do Ultron nunca pausam por causa dele).

## Regras do Ultron por cima da ideia

Só fonte pública e legal. Nada de câmera privada de terceiro,
nada de leitor de placa, nada de rastrear pessoa. Comando local
sem cérebro na Conversa e no Telegram do dono ("olho de deus",
"liga/desliga a camada X", com paráfrases/typos); aprovado
barrado, estranho em silêncio; conversa comum não é roubada;
estado das camadas persiste local; Diário só do que aconteceu.
