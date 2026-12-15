# Pasta oculto/ — telas desativadas na v6.3 (nada apagado)

O Carlos pediu na v6.3 para RETIRAR do menu e do painel as telas
Resumo da Manhã, Timers, Limpeza e Gerenciador, porque nada
funcionava — mas deixar o código guardado aqui para ver depois.
Nenhum arquivo foi apagado e nenhum dado foi apagado: os .json de
dados (memoria_ultron.json, organizar.json) continuam na pasta
principal, e os dados do Google do Resumo da Manhã
(credentials.json, token_calendario.json e token.json, na pasta
do Ultron ~/jarvis) também NÃO foram apagados.

## O que tem aqui

- resumo_manha.py (+ calendario.py, que só ele usa)
  Tela "Resumo da Manhã" (v6): bom dia, data, compromissos da
  Agenda, Gmail importante, tarefas do dia, hábitos e tempo.
  Era o índice 17 do stack e o 2º item do menu (depois de Início),
  e tinha um botão "Resumo da Manhã" nos comandos rápidos do Início.
- timers.py
  Tela "Timers" (v3): timer e pomodoro. Era o índice 6 do stack.
  O comando de chat "timer de X minutos" (comandos.py) e a ação
  "timer" (entalho.py, _executar_acao) hoje só avisam que Timers
  está desativado — para reativar, tem que restaurar esses dois
  trechos também, e a linha ("Timer", "Timer de 10 minutos") da
  lista HABILIDADES em habilidades.py.
- gerenciador.py
  Tela "Gerenciador" (v5.6): processos em 2º plano, CPU/memória,
  finalizar processo. Era o índice 14 do stack. A tela Meu PC
  também tinha um cartão "Resumo do Gerenciador" com botão
  "Abrir Gerenciador" — foi retirado junto (meupc.py).
- limpeza.py
  Tela "Limpeza" (v5.6): varredura de desempenho e cleanup
  (/tmp, cache, lixeira, cache do apt, serviços). Era o índice
  15 do stack.

## Como reativar uma tela depois (sem renumerar nada)

A v6.3 tem 14 telas no stack (0–13). Para reativar sem bagunçar
os índices de novo, ponha a tela reativada NO FIM do stack
(depois de Configurações, que é o 13) — foi o que a v6 fez com
o Resumo da Manhã. Passos:

1. Mova o arquivo de volta para a pasta principal:
   mv oculto/<arquivo>.py .
   (o Resumo da Manhã precisa dos DOIS: resumo_manha.py E
   calendario.py.)
2. Em entalho.py, volte o import (perto dos outros imports, no
   começo do arquivo), crie a tela com _criar_tela_simples() ou
   direto (Timers), faça o container com _tela_com_sidebar(),
   ponha o container no stack com addWidget() no FIM e anote o
   índice novo no comentário dos índices.
3. Ponha o item de volta em itens_menu (em _criar_barra_lateral),
   com o índice novo.
4. Ponha o nome de volta em _INDICE_POR_NOME (em trocar_tela)
   e, se for o caso, no elif de menu_ativo_texto.
5. Só para o Timers: restaure o comando "timer de X" em
   comandos.py (hoje devolve só o aviso de desativado), a ação
   "timer" em entalho.py (_executar_acao) e a linha do Timer em
   habilidades.py.
   Só para o Gerenciador: restaure o cartão na tela Meu PC
   (meupc.py) se quiser o atalho de volta.
6. Rode: python3 -m py_compile *.py
   e teste com: QT_QPA_PLATFORM=offscreen python3 entalho.py
   (ou o smoke test de costume) antes de usar de verdade.
