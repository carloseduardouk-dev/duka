#!/bin/bash
# Força a atualização do ícone robozinho do Ultron no
# Linux Mint (v7.3.4). Rode dentro de ~/jarvis:
#   bash atualizar-icone.sh
# O ícone escolhido é o icone-ultron.png (robozinho
# verde); se você escolheu outra cor no Ultron, a
# variante icone-ultron-<cor>.png gerada por ele é a
# que vale. Nada de ícone antigo por cima.
set -e
cd ~/jarvis

ICONE="$HOME/jarvis/icone-ultron.png"
if [ -f memoria_ultron.json ]; then
  COR=$(grep -o '"cor_tema"[^,]*' memoria_ultron.json | head -1 | grep -o 'verde\|rosa\|roxo\|azul\|vermelho\|dourado' | head -1 || true)
  if [ -n "$COR" ] && [ "$COR" != "verde" ] && [ -f icone-ultron-"$COR".png ]; then
    ICONE="$HOME/jarvis/icone-ultron-$COR.png"
  fi
fi
ls -lh "$ICONE"

# 1) Aponta os lançadores existentes pro robozinho
#    (só a linha Icon= dos ultron.desktop dele).
for arquivo in ~/"Área de Trabalho"/ultron.desktop ~/Desktop/ultron.desktop \
               ~/.local/share/applications/ultron.desktop \
               ~/.config/autostart/ultron.desktop; do
  if [ -f "$arquivo" ]; then
    sed -i "s|^Icon=.*|Icon=$ICONE|" "$arquivo"
    grep -H Icon "$arquivo" || true
  fi
done
chmod +x ~/"Área de Trabalho"/ultron.desktop 2>/dev/null || true
gio set ~/"Área de Trabalho"/ultron.desktop metadata::trusted true 2>/dev/null || true

# 2) Limpa o cache de ícones do Mint (é ele que segura
#    o ícone antigo na área de trabalho).
rm -rf ~/.cache/thumbnails/* ~/.cache/icons/* 2>/dev/null || true
update-desktop-database ~/.local/share/applications 2>/dev/null || true

# 3) Reinicia a área de trabalho para ela redesenhar.
nemo-desktop -q 2>/dev/null || true
sleep 1
(nemo-desktop >/dev/null 2>&1 &)
echo "Pronto! Se ainda mostrar o antigo, fecha a sessão e entra de novo."
