---
name: Detecção de movimento de pessoa
description: Movimento localizado sustentado confirma pessoa sem nome em luz baixa; ideias surrupiadas com crédito de projetos MIT de frame differencing, sem baixar/instalar/copiar código de terceiros
author: Ultron (pesquisa 15/12/2026)
version: 1.1
gatilhos: tem movimento aí, detectou movimento, tá se mexendo alguém, faz ele detectar movimento
---

# Detecção de movimento de pessoa — ideias surrupiadas com crédito (v7.6.1)

Pedido do Senhor: "Faz ele detectar movimento" + pesquisar no GitHub
ideias leves e **surrupiar** a ideia com crédito (palavra dele).
Nenhum código de terceiros foi copiado; o que entrou é conceito
clássico reimplementado leve em `presenca_fraca.py` (160×120, só
numpy, thread dos olhos, PC fraco A10/8GB).

## O que foi aproveitado (conceito, não código)
- **Frame differencing + blur antes do limiar + área mínima de
  contorno/blob**: diferença absoluta entre quadros em cinza,
  borrada pra matar ruído, blob agrupado com área mínima/máxima
  plausível. Fontes consultadas:
  - FedeHide/python-motion-detector (MIT) —
    https://github.com/FedeHide/python-motion-detector
    (cinza + Gaussian blur + diferença + limiar de área de contorno)
  - holydynamited/CameraSecuritySystem (MIT) —
    https://github.com/holydynamited/CameraSecuritySystem
    (frame differencing leve pra hardware velho, zonas de gatilho
    pra ignorar cortina, MIN_AREA contra flicker, cooldown anti-spam)
- **Zonas de gatilho**: movimento dentro de área ensinada
  (cama/porta/PC/mesa/janela) vale mais e diz onde; fora, limiar
  maior. Mesma fonte acima + o ensino de áreas que o Ultron já tinha.
- **Cooldown/histerese temporal**: confirmar só com movimento em
  várias leituras (3 em 5) e 1 aviso por episódio — espírito do
  COOLDOWN anti-spam da fonte acima, com a histerese que já existia.
- **MOG2/background subtraction**: já existia no Ultron
  (`rosto.py` FundoMovimento); a pesquisa só confirmou que é o
  caminho leve padrão (ex.: Intel/motion-detection, MOG2 + caixas —
  https://huggingface.co/Intel/motion-detection). O problema dele
  aqui é absorver quem já estava deitado imóvel como fundo; por
  isso o frame differencing localizado entrou como sinal a mais,
  sem tirar o MOG2.

## O que NÃO foi usado e por quê
- **Optical flow esparso Lucas-Kanade** (ex.:
  https://github.com/cryu854/OpticalFlow/blob/main/LucasKanade.py,
  baseado no tutorial do OpenCV): precisa de cantos Shi-Tomasi bons
  e segue pontos; em luz baixa/cobertor os cantos somem e o custo
  por leitura é maior que o diff em 160×120 no A10. Fica como ideia
  registrada, não entrou.
- **Optical flow denso (Farneback)**: vetor por pixel, pesado demais
  pro PC dele e desnecessário pra saber "tem gente mexendo".
- **YOLO/deep learning** (ex.: kshitiz-arc/Vision-Fusion, MIT —
  https://github.com/kshitiz-arc/Vision-Fusion): peso/modelo/
  download incompatíveis com "nada pesado" e com o PC fraco.
- **Código de qualquer repo**: nenhum copiado. As fontes MIT acima
  permitiriam com crédito, mas reimplementar o conceito no desenho
  que já existia (fusão de sinais fracos) ficou mais leve e sem
  dependência nova (sem imutils, sem OpenCV novo — só numpy).

## Regras que o Ultron mantém por cima da ideia
Movimento confirma **pessoa sem nome**, nunca nome; flicker de
TV/luz global, ruído no escuro, 1 frame isolado e objeto repetitivo
de caixa estável fora das áreas de pessoa são rejeitados; olhos
sempre ligados, só "dorme" fecha.

## v7.6.2 — sensível até mosca, sem falso positivo pessoa
Pedido do Senhor depois de deitar com as **duas mãos levantadas** em
luz baixa e eu não ver: "Sensível até mosca, mas sem falso positivo
pessoa." Causa reproduzida: o limiar era 3,5× a mediana do diff
absoluto borrado — o piso de ruído da câmera no escuro virava limiar
alto demais e mão de delta pequeno nunca passava; braço fino diluía
no blur; mãos paradas não geram diff; sem área ensinada, mãos no
mesmo lugar viravam "objeto repetitivo".

Dois níveis, conceitos clássicos reimplementados leves (nenhum
código de terceiros, nada baixado):
- **Movimento bruto/pequeno** (mosca, dedo): gamma só pra análise,
  diff **com sinal** borrado ao longo de cada eixo (braço fino
  vertical mexendo de lado não dilui), limiar pelo **ruído real do
  quadro** (MAD — desvio absoluto mediano, estimador robusto
  clássico), células 4×4 e blob mínimo minúsculo. Só responde
  quando ele pergunta (/movimento, legenda honesta curta); nunca
  manda aviso sozinho, nunca vira pessoa nem nome.
- **Pessoa**: blob plausível (alongado de braço/cabeça/perna ou área
  com preenchimento; duas mãos somam; dedo sozinho não), score
  temporal com decaimento (2 hits fortes ou 3 fracos; intermitente
  acumula; consistência espacial contra ruído em lugar aleatório),
  silhueta levantada estática (desvio do fundo local acima da cama)
  só como apoio/incerteza — confirma combinada, nunca sozinha.
  Flicker de TV/luz global, ruído espalhado, escuro total, objeto
  parado e repetitivo fora de área continuam rejeitados.
- Leitura intermediária leve só de movimento (160×120, sem Haar) em
  luz baixa entre leituras cheias; PC pesado degrada ela primeiro,
  olhos nunca fecham por performance (só "dorme").

MediaPipe/UniFace/pose continuam só ideia registrada: peso e
licença por modelo precisam de números e do "sim" do Senhor antes
de qualquer download.
