# Diagnóstico local (cérebros e casa)

Comandos locais, sem cérebro/key, só do dono no Telegram:

- "quais erros hoje" — resumo do Diário + relatórios do correio
  com hora e causa; sem erro anotado, confessa. Nunca inventa.
  Com "MUSE:" responde "ULTRON:" sem Senhor, mesmo com todos
  os cérebros mortos.
- "diagnóstico dos cérebros" — Ollama real (modelo, tamanho,
  carregado, tempo medido, modelo leve já instalado), nuvem
  com motivo real (chave recusada, limite, DNS, timeout, sem
  rota, HTTP), teste curto de DNS/TCP no domínio oficial de
  quem falhou, cooldown com hora de volta. "Sem internet" só
  com prova do teste. Todos em cooldown: tenta o de menor
  espera; sucesso limpa.
- "conecta no home assist" / "reconecta a casa" — força
  reconexão no Home Assistant (portas 80 e 8123, guarda a que
  responde), responde conectado + N entidades ou causa curta
  (fora da rede x porta fechada x token recusado). Reconexão
  automática com backoff, aviso 1x por episódio.
- "diagnóstico da casa" — conexão, porta, entidades e aviso
  do Bluetooth interno do servidor (hci0 -112): não é HA
  caído, não quebra Wi-Fi/entidades; resolver SEM desativar
  (atualizar HAOS/Core, reiniciar servidor 2 min, USB bom);
  nada desativado/atualizado/reiniciado sem sim dele.
  Página/mapa/investigação: skill pagina-home-assistant-bluetooth.

Segredo nunca entra em diagnóstico, diário ou relatório.
