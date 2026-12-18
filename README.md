# Ultron

Assistente pessoal vivo do Duda: mora no PC, cuida da casa e fala português. Instalação em dois estágios — primeiro o **leve** (só o essencial pra abrir), depois o **completo** pelo botão dentro dele.

## Instalar no Linux (Mint / Ubuntu / Debian)

```bash
git clone https://github.com/carloseduardouk-dev/ultron.git
cd ultron
chmod +x instalar-ultron.sh
./instalar-ultron.sh
```

Responde **sim** quando ele perguntar. Ele instala só o essencial (Python + PyQt5 pelo apt oficial, se faltar), copia pra `~/jarvis`, cria atalho no menu, o comando `ultron` no terminal e acorda junto com o PC. No fim, abre a tela Início sozinho.

Pra abrir depois, é só digitar no terminal:

```bash
ultron
```

## Instalar no Windows

```powershell
git clone https://github.com/carloseduardouk-dev/ultron.git
cd ultron
.\instalar-ultron.bat
```

Ou baixa o ZIP do repositório, extrai e dá **dois cliques** em `instalar-ultron.bat`. Responde **sim** quando ele perguntar. Ele instala só o essencial (Python oficial via winget se faltar, PyQt5 pelo pip), copia pra pasta `Ultron` do seu usuário, cria atalho na Área de Trabalho e o comando `ultron` no terminal, sem precisar de administrador. No fim, abre a Início sozinho.

## Completar a instalação (os dois sistemas)

O leve abre a Início, mas câmera/rosto, voz, áudio e Google entram no segundo estágio: clica no botão **"Instalar completo"** na Início do Ultron e confirma com um sim só. Ele mostra o tamanho antes de baixar qualquer coisa.

> Repositório privado: o `git clone` pede login na conta com acesso. Se já houver um Ultron instalado, o instalador faz backup do código antigo e preserva memória e cofres.

## Desinstalar

Escreve na Conversa do Ultron (ou no Telegram dele):

```text
desinstalar
```

Ele pergunta: **"Devo me auto destruir, Senhor?"**

- Responder **sim** apaga o sistema dele inteiro: a pasta de instalação com memória, cofre e vozes, o início automático, o ícone e o comando `ultron`. Seus outros arquivos, o painel e as câmeras da casa ficam.
- Responder **não** ele diz **"Obrigado, Senhor"** e volta ao normal, sem apagar nada.

A pergunta expira em 2 minutos e qualquer outro comando cancela — nada é apagado sem o sim explícito.

---

# Ultron v7.16.5

## O que muda
- **"Se autoavalia" sem silêncio e sem ack duplicado** (reteste 22:32: ack duas vezes, nota nunca chegou em 90s). Ack uma vez só; a nota volta por sinal na thread da tela com o turno de quem pediu — pelo Telegram, cai no chat certo. Bateria local com prazo de 25s: item lento é cortado, o que faltou conta como falha e ele confessa nota parcial, nunca inventa.
- **"Instala o tailscale na casa" sem silêncio** (reteste 22:36: 90s mudo). Causas: o tipo `tailscale_casa` faltava no conjunto de pedidos da casa (a ação caía no vazio) e a página da casa roubava a frase como "atualizar a casa". Agora: ack imediato "Instalando o tailscale na casa, Senhor", progresso por etapa (lendo aplicativos → loja → instalando → iniciando → esperando autorização), falha confessada na etapa exata. Link de autorização abre só na janelinha da tela do PC; no Telegram vai só "Link na tela do PC, Senhor, aprova lá", sem link.
- **Presença do tablet sem vazar MAC/entity** (reteste 22:32): MAC, entity_id e rótulo cru são ocultados em tudo que vai pro Telegram; nome de aparelho vira humano ("tablet Samsung").

## Teste no PC de verdade
1. `/atualizar` no Telegram e confere **v7.16.5** no Início.
2. "se autoavalia" — um ack só e a nota chega em segundos.
3. "instala o tailscale na casa" — ack na hora, progresso por etapa e link só na tela do PC.
4. "o tablet samsung tá na rede?" — resposta humana, sem MAC nem entity.
