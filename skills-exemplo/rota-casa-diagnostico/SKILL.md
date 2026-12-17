# Rota local da casa + diagnóstico do HA fora do ar

Comando local determinístico, antes de app de TV e antes
do cérebro. Só o dono executa no Telegram (aprovado
barrado, estranho silêncio, grupo nunca). "MUSE:" →
"ULTRON:" sem Senhor. Token só no cofre, nunca ecoado.

- "aprende a casa" / "aprende o home assist" / "estuda a
  casa": inventário + aprendizado direto da API.
- "inventário da casa" / "o que tem na casa" / "lista
  entidades": entidades/domínios/serviços anunciados.
- "conecta no home assist" / "conecta na casa" /
  "reconecta o assistente da casa": conecta e confere —
  nunca abre app na TV. Só abre app na TV pedido
  explícito ("abre o youtube na tv", "abre o conecta
  na tv").
- "diagnóstico da casa" / "home assist caiu": IP
  configurado, ping/TCP 80 e 8123, causa distinguida
  (fora da rede x porta fechada x token recusado x
  outro serviço), próximo passo curto e relatório
  sanitizado pro correio. Silêncio é bug: sempre
  responde, mesmo falhando; HA fora nunca inventa
  entidade. Reconexão espaçada, aviso 1x por episódio
  (caiu/voltou com N entidades).
- Negação respeitada; conversa comum não é roubada
  ("a casa tá bonita", "conecta o celular no wifi").
- Conversa usa o modelo Ollama leve já instalado
  (descobrir antes, nunca baixar sem sim), timeout
  curto no orçamento total ~15s, failover confessando
  quem respondeu no selo. Comando local nunca espera
  cérebro.
