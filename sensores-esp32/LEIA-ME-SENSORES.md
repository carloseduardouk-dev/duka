# Sensores ESP32 do Ultron (v7.2.2)

Carlos, este é o nozinho que percebe o **portão aberto/fechado**
(e serve igual pra porta e geladeira) e avisa o Ultron na rede
local. O Ultron avisa você na Conversa e no Telegram quando
abre, repete se ficar aberto além do limite (padrão 5 min),
confirma quando fecha e avisa se o sensor parar de responder.

**Ele só percebe.** Nada de motor, nada de abrir portão, nada de
rede elétrica (110/220V). Alimentação só por **USB 5V**.

## Peças necessárias (sem preço — confere na loja)

- 1× **ESP32 DevKit** (placa de desenvolvimento comum, com USB)
- 1× **reed switch magnético com ímã** (o de porta/janela, com
  fio ou bornes)
- **Cabos jumper** (2 fios bastam: GPIO + GND)
- **Fonte/cabo USB 5V** (carregador de celular serve)
- **Caixinha** plástica (opcional, protege da chuva/poeira —
  portão externo pede caixinha vedada e cabo protegido)

Um conjunto desses por ponto que você quiser vigiar
(portão, porta, geladeira...).

## Ligação (2 fios)

1. Um fio do reed switch no **GPIO 27** do ESP32.
2. O outro fio do reed no **GND** do ESP32.
3. Sem resistor: o firmware usa o pull-up interno.
4. Ímã na parte que **move** (folha do portão), reed na parte
   **fixa**, alinhados e pertinhos quando fechado.
5. ESP32 alimentado por USB 5V, longe de água. Se for área
   externa, caixinha vedada e nada de fio desencapado.

## Gravar o firmware (Arduino IDE)

1. Instala a **Arduino IDE** no Mint.
2. Em *Arquivo → Preferências → URLs adicionais de placas*,
   adiciona a URL oficial do ESP32 (a do pacote
   `esp32` da Espressif, que a própria IDE sugere ao buscar
   "esp32" no Gerenciador de Placas).
3. *Ferramentas → Placa → Gerenciador de Placas*: instala
   **esp32 by Espressif Systems**.
4. *Ferramentas → Placa*: escolhe **ESP32 Dev Module**.
   *Ferramentas → Porta*: a porta USB do ESP32
   (algo como `/dev/ttyUSB0` — se não aparecer, troca o cabo:
   tem cabo que só carrega).
5. Copia `config.exemplo.h` para **`config.h`** (mesma pasta
   do `sensor_ultron.ino`) e preenche **só no config.h**:
   nome e senha do Wi-Fi, IP do PC do Ultron, porta (padrão
   8770) e o **token** da tela **Casa > Sensores** do Ultron
   (botão *Mostrar*). Senha e token nunca vão pro chat.
6. Abre `sensor_ultron.ino`, aperta **Carregar** (seta).
   Se travar em "Connecting...", segura o botão **BOOT** da
   placa por 2 segundos no começo do envio.
7. Abre o *Monitor Serial* (115200): tem que conectar no
   Wi-Fi e, ao afastar o ímã, imprimir `ABERTO` — e o Ultron
   avisa na Conversa/Telegram. LED pisca 1× quando o Ultron
   recebe; 3× é token recusado (confere o config.h).

## Dicas honestas

- **IP do PC**: reserva um IP fixo pro PC no roteador, senão o
  sensor pode perder o Ultron quando o IP mudar. O sensor
  reconecta sozinho no Wi-Fi e reenvia o estado ao voltar.
- **Marcou invertido** (aberto quando tá fechado)? Troca
  `FECHADO_EM_LOW` pra `0` no config.h e grava de novo.
- **Regenerou o token** na tela Sensores? Atualiza o config.h
  de cada ESP32 e grava de novo — o token velho para de valer.
- Sem luz ou sem Wi-Fi o sensor some: o Ultron avisa "parou de
  responder" **sem afirmar a causa**, e avisa quando voltar.
- O servidor do Ultron só aceita pedidos da **rede local** com
  o token certo. Não exponha a porta no roteador (nada de
  port-forwarding pra internet).
