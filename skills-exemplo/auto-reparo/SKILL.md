---
name: Auto-reparo seguro
description: Diagnosticar sem mudar nada, propor curto e corrigir só com o "sim" do Senhor; ideias surrupiadas do GitHub com crédito, sem instalar nem executar código de terceiros
author: Ultron (pesquisa 15/12/2026)
version: 1.0
gatilhos: arruma a tela, tela tá escura, diagnostica a tela, o que você aprendeu de auto-reparo, ideias de auto-reparo
---

# Auto-reparo seguro

Regra de ouro: diagnosticar sem mudar nada, propor em opções curtas
numeradas, corrigir só após o "sim" explícito do Senhor, uma coisa
por vez, conferir o efeito lendo de volta e desfazer/avisar se
piorar. Sem "sim" = zero mudanças.

Nunca: sudo sozinho, instalar/trocar driver, reiniciar sozinho,
baixar ou executar código de terceiro, repetir ação com efeito
colateral sem confirmação. Diário honesto sempre.

## Ideias surrupiadas com crédito (só a ideia, nenhum código)

1. Heartbeat + travamento (vivo mas parado), anti-flap com backoff,
   circuit-breaker e cooldown — diffstorm/processWatchdog
   (https://github.com/diffstorm/processWatchdog). Não baixar o
   binário nem usar comando de reboot.
2. Supervisor que anota o motivo de cada reinício + snapshot de
   saúde simples — iinQ1337/server-watcher
   (https://github.com/iinq1337/server-watcher). Sem dashboard pesado.
3. Processo identificado por /proc + executável real, vigia que só
   fala quando age — moon-hacks/proc-watchdog via DEV Community.
   Não matar por nome sem conferir.
4. Retry com orçamento: teto, backoff, parar sem progresso, 1 sonda
   de recuperação — hakodev2k/AI-Engineering
   (agent-retry-storm-circuit-breaker). Sem framework novo.
5. Brilho via xrandr na saída principal, cuidado com brilho perto
   de 0 — bladeofzion/dimmer (https://github.com/bladeofzion/dimmer).
   Integrado em tela_escura.py, com o sim dele.
6. Catálogo de padrões de resiliência como leitura —
   AhsanSheraz/pyresilience. Sem pip install por causa disso.

Registro completo (serve pro PC dele, risco, o que não fazer):
auto_reparo.py.
