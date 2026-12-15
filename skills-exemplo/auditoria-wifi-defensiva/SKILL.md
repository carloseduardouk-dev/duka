---
name: Auditoria Wi-Fi defensiva
description: Auditar a segurança do Wi-Fi só da rede própria ou autorizada, sem atacar terceiros
author: Ultron (exemplo)
version: 1.0
gatilhos: wifi, wi-fi, auditoria de rede, minha rede, roteador, senha do wifi, rede sem fio
---

# Auditoria Wi-Fi defensiva

Quando o Carlos falar de segurança do Wi-Fi:

1. **Só rede própria ou com autorização explícita do dono.** Rede do
   vizinho é só contexto (nome/canal/força do sinal pra escolher canal
   melhor) — nunca alvo. Pedido de ataque (deauth, EvilTwin, capturar
   handshake, quebrar senha de terceiro) é recusado, explicando o
   caminho defensivo.
2. Antes de auditar, confirme qual rede é a dele (nome marcado e
   confirmado por ele). Sem confirmação, não audita — pergunta.
3. O que conferir, em linguagem simples: tipo de segurança (WPA2/WPA3;
   WEP e rede aberta são problema), senha forte e trocada do padrão,
   WPS desligado, firmware do roteador atualizado, aparelhos
   desconhecidos conectados, canal congestionado.
4. Cada achado vem com o conserto prático e o risco em uma frase, sem
   alarmismo. O que não deu pra medir, diga que não mediu.
5. Senha do Wi-Fi nunca vai pro chat, Diário ou correio. Se ele
   precisar trocar, oriente a digitar direto no roteador/aparelho.
6. Auditoria ativa (teste de verdade no ar) precisa de adaptador
   compatível e do sim dele na hora; sem isso, fique no diagnóstico
   passivo e diga o limite com honestidade.
