// sensor_ultron.ino — Ultron v7.2.2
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
