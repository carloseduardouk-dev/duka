// config.exemplo.h — Ultron v7.2.2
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
