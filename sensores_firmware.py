# sensores_firmware.py — Ultron v7.2.2
# Firmware do ESP32 (reed switch no portao/porta/geladeira)
# embutido aqui dentro pra chegar no PC do Carlos mesmo se o
# atualizador antigo ignorar .ino/.h do zip: o botao "Salvar
# firmware" (Casa > Sensores) grava os arquivos em
# ~/Ultron-sensores-esp32. Os mesmos arquivos vao na pasta
# sensores-esp32/ do zip (gerados destes textos).
#
# NENHUM segredo aqui: Wi-Fi e token sao preenchidos pelo
# Carlos so no config.h local dele, nunca no chat.
import os

PASTA_DESTINO = "Ultron-sensores-esp32"

SKETCH = r'''// sensor_ultron.ino — Ultron v7.2.2
// Sensor de aberto/fechado pro Ultron: ESP32 + reed switch
// (interruptor magnetico) no portao, porta ou geladeira.
//
// Como funciona:
// - O ima vai na parte que MOVE; o reed switch na parte FIXA.
//   Perto = fechado, longe = aberto (ajustavel no config.h).
// - Dois fios so: um no GPIO escolhido, outro no GND. O
//   pull-up interno do ESP32 cuida do resto (sem resistor).
// - Alimentacao SO por USB 5V. Nada de motor, nada de rede
//   eletrica (110/220V) — este nozinho so PERCEBE.
// - Ele avisa o Ultron na rede local (HTTP + token) quando
//   muda de estado e manda sinal de vida a cada 30 s.
//
// Antes de gravar: copie config.exemplo.h para config.h
// (na mesma pasta) e preencha Wi-Fi, IP do PC, porta e o
// token da tela Casa > Sensores do Ultron. Token e senha do
// Wi-Fi so nesse arquivo local — nunca no chat.

#include <WiFi.h>
#include <HTTPClient.h>
#include "config.h"

// Estado atual ja com debounce aplicado.
static bool estadoAberto = false;
static bool estadoConhecido = false;
static int leituraBrutaAnterior = -1;
static unsigned long leituraDesdeMs = 0;
static unsigned long ultimoHeartbeatMs = 0;
static unsigned long ultimaTentativaWifiMs = 0;

static const unsigned long DEBOUNCE_MS = 80;
static const unsigned long HEARTBEAT_MS = 30000;
static const unsigned long RETENTAR_WIFI_MS = 10000;

// Le o reed: com INPUT_PULLUP, fio encostado no GND le LOW.
// FECHADO_EM_LOW=1 (padrao): ima perto fecha o reed pro GND
// -> LOW = fechado, HIGH = aberto. Se o seu reed for do tipo
// contrario (NF), troque pra 0 no config.h.
static bool lerAberto() {
  int leitura = digitalRead(PINO_REED);
#if FECHADO_EM_LOW
  return leitura == HIGH;
#else
  return leitura == LOW;
#endif
}

static void piscar(int vezes) {
  for (int i = 0; i < vezes; i++) {
    digitalWrite(PINO_LED, HIGH);
    delay(90);
    digitalWrite(PINO_LED, LOW);
    delay(90);
  }
}

// POST pro Ultron: /sensor/estado ou /sensor/heartbeat, com
// o token no cabecalho. Devolve true se o Ultron respondeu
// 200. Sem imprimir token/senha no Serial, nunca.
static bool avisarUltron(const char* caminho, bool aberto) {
  if (WiFi.status() != WL_CONNECTED) {
    return false;
  }
  HTTPClient http;
  String url = String("http://") + ULTRON_IP + ":" +
               String(ULTRON_PORTA) + caminho;
  http.setTimeout(4000);
  if (!http.begin(url)) {
    return false;
  }
  http.addHeader("Content-Type", "application/json");
  http.addHeader("X-Ultron-Token", ULTRON_TOKEN);
  String corpo = String("{\"id\":\"") + SENSOR_ID +
                 "\",\"nome\":\"" + SENSOR_NOME +
                 "\",\"estado\":\"" +
                 (aberto ? "aberto" : "fechado") + "\"}";
  int codigo = http.POST(corpo);
  http.end();
  if (codigo == 200) {
    piscar(1);  // 1 piscada: Ultron recebeu
    return true;
  }
  if (codigo == 401) {
    // Token recusado: confere o token no config.h com o da
    // tela Casa > Sensores. Nao mostro o token aqui.
    Serial.println("Ultron recusou (401): token diferente?");
    piscar(3);
  } else {
    Serial.print("Ultron nao respondeu, codigo ");
    Serial.println(codigo);
    piscar(2);
  }
  return false;
}

static void conectarWifi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_SENHA);
  Serial.print("Conectando no Wi-Fi");
  unsigned long inicio = millis();
  while (WiFi.status() != WL_CONNECTED &&
         millis() - inicio < 20000) {
    delay(400);
    Serial.print(".");
  }
  Serial.println();
  if (WiFi.status() == WL_CONNECTED) {
    Serial.print("Wi-Fi ok, IP deste sensor: ");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("Wi-Fi nao conectou — tento de novo "
                   "sozinho em alguns segundos.");
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_REED, INPUT_PULLUP);
  pinMode(PINO_LED, OUTPUT);
  digitalWrite(PINO_LED, LOW);
  conectarWifi();
  // Estado inicial: avisa logo que ligar (o Ultron registra
  // sem alarmar na primeira vez).
  estadoAberto = lerAberto();
  estadoConhecido = true;
  leituraBrutaAnterior = digitalRead(PINO_REED);
  leituraDesdeMs = millis();
  avisarUltron("/sensor/estado", estadoAberto);
  ultimoHeartbeatMs = millis();
}

void loop() {
  unsigned long agora = millis();

  // Reconexao do Wi-Fi sem travar o sensor.
  if (WiFi.status() != WL_CONNECTED &&
      agora - ultimaTentativaWifiMs >= RETENTAR_WIFI_MS) {
    ultimaTentativaWifiMs = agora;
    conectarWifi();
    if (WiFi.status() == WL_CONNECTED) {
      // Voltou: conta o estado atual de novo.
      avisarUltron("/sensor/estado", estadoAberto);
      ultimoHeartbeatMs = agora;
    }
  }

  // Debounce: so aceita a mudanca se a leitura ficar estavel.
  int leitura = digitalRead(PINO_REED);
  if (leitura != leituraBrutaAnterior) {
    leituraBrutaAnterior = leitura;
    leituraDesdeMs = agora;
  } else if (agora - leituraDesdeMs >= DEBOUNCE_MS) {
    bool aberto = lerAberto();
    if (!estadoConhecido || aberto != estadoAberto) {
      estadoAberto = aberto;
      estadoConhecido = true;
      Serial.println(aberto ? "ABERTO" : "FECHADO");
      avisarUltron("/sensor/estado", estadoAberto);
      ultimoHeartbeatMs = agora;
    }
  }

  // Sinal de vida: o Ultron percebe se o no sumir.
  if (agora - ultimoHeartbeatMs >= HEARTBEAT_MS) {
    ultimoHeartbeatMs = agora;
    avisarUltron("/sensor/heartbeat", estadoAberto);
  }

  delay(20);
}
'''

CONFIG_EXEMPLO = r'''// config.exemplo.h — Ultron v7.2.2
// COPIE este arquivo para config.h (na mesma pasta do
// sensor_ultron.ino) e preencha os valores DE VERDADE so
// no config.h, no seu PC. Senha do Wi-Fi e token nunca vao
// pro chat, pro Diario nem pra zip nenhum.
#pragma once

// --- Seu Wi-Fi de casa ---
#define WIFI_SSID  "PREENCHA_O_NOME_DO_WIFI"
#define WIFI_SENHA "PREENCHA_A_SENHA_DO_WIFI"

// --- Onde o Ultron esta ouvindo ---
// IP do PC do Ultron na rede local (veja no roteador ou nas
// configuracoes de rede do Mint) e a porta da tela
// Casa > Sensores (padrao 8770). IP fixo/reservado no
// roteador ajuda o sensor a sempre achar o PC.
#define ULTRON_IP    "192.168.0.100"
#define ULTRON_PORTA 8770

// Token da tela Casa > Sensores (botao Mostrar). Se voce
// regenerar o token la, atualize aqui e grave de novo.
#define ULTRON_TOKEN "PREENCHA_O_TOKEN_DA_TELA_SENSORES"

// --- Este sensor ---
// id sem acento/espaco: portao, porta, geladeira...
// nome e como ele aparece no Ultron (pode renomear na tela).
#define SENSOR_ID   "portao"
#define SENSOR_NOME "Portao"

// Pino do reed switch (o outro fio vai no GND). GPIO 27 e
// seguro na maioria dos DevKit. Evite pinos de boot
// (0, 2, 12, 15) pra nao atrapalhar a ligacao.
#define PINO_REED 27

// LED da placa (2 na maioria dos DevKit).
#define PINO_LED 2

// 1 = ima perto (fechado) le LOW (reed comum NA ligando pro
// GND). Se o seu marcar invertido, troque pra 0.
#define FECHADO_EM_LOW 1
'''

LEIA_ME_SENSORES = r'''# Sensores ESP32 do Ultron (v7.2.2)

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
'''

ARQUIVOS = {
    "sensor_ultron.ino": SKETCH,
    "config.exemplo.h": CONFIG_EXEMPLO,
    "LEIA-ME-SENSORES.md": LEIA_ME_SENSORES,
}


def salvar_firmware(pasta_destino=None):
    """Grava o firmware em ~/Ultron-sensores-esp32 (ou na pasta
    dada). Nao sobrescreve config.h do Carlos (nem cria um:
    segredo so ele preenche). Devolve (ok, texto)."""
    destino = pasta_destino or os.path.join(
        os.path.expanduser("~"), PASTA_DESTINO)
    try:
        os.makedirs(destino, exist_ok=True)
        for nome, conteudo in ARQUIVOS.items():
            with open(os.path.join(destino, nome), "w",
                      encoding="utf-8") as f:
                f.write(conteudo)
    except Exception:
        return False, ("Tropecei gravando o firmware em %s, "
                       "Carlos — confere a pasta e tenta de "
                       "novo." % destino)
    return True, ("Firmware gravado em %s, Carlos: "
                  "sensor_ultron.ino, config.exemplo.h e "
                  "LEIA-ME-SENSORES.md. Copia o exemplo pra "
                  "config.h e preenche Wi-Fi + token só lá."
                  % destino)
