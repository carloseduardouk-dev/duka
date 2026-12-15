#!/bin/bash
# Instala o lançador do Ultron no Linux Mint com o ícone
# robozinho (v7.3.4: na área de trabalho, no menu e no
# autostart — o mesmo ícone em tudo).
# Rode dentro da pasta onde está o icone-ultron.png,
# ou já dentro de ~/jarvis — os dois jeitos funcionam:
#   bash instalar-lancador.sh
set -e
cd "$(dirname "$0")"

copiar() {
  # Copia só se origem e destino não forem o mesmo arquivo.
  local origem="$1" destino="$2"
  if [ "$(realpath "$origem")" != "$(realpath "$destino" 2>/dev/null || echo "$destino")" ]; then
    cp "$origem" "$destino"
  fi
}

mkdir -p ~/jarvis ~/.local/share/applications ~/.config/autostart
copiar icone-ultron.png ~/jarvis/icone-ultron.png

# Ícone na cor escolhida, se a variante já foi gerada
# pelo Ultron (icone-ultron-rosa.png etc.); senão, o
# robozinho verde original. Ao abrir, o Ultron reaponta
# os lançadores pra cor atual sozinho.
ICONE="$HOME/jarvis/icone-ultron.png"
if [ -f ~/jarvis/memoria_ultron.json ]; then
  COR=$(grep -o '"cor_tema"[^,]*' ~/jarvis/memoria_ultron.json | head -1 | grep -o 'verde\|rosa\|roxo\|azul\|vermelho\|dourado' | head -1 || true)
  if [ -n "$COR" ] && [ "$COR" != "verde" ] && [ -f ~/jarvis/icone-ultron-"$COR".png ]; then
    ICONE="$HOME/jarvis/icone-ultron-$COR.png"
  fi
fi

# Lançador gerado com o SEU $HOME (nada de caminho de
# outra pessoa): menu + área de trabalho.
gerar_desktop() {
  cat > "$1" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Ultron
GenericName=Assistente Pessoal Inteligente
Comment=Assistente Pessoal Inteligente — mora no topo da tela
Exec=/usr/bin/python3 $HOME/jarvis/entalho.py
Path=$HOME/jarvis
Icon=$ICONE
Terminal=false
Categories=Utility;Office;
Keywords=assistente;ia;jarvis;ultron;robô;
StartupNotify=false
EOF
}
gerar_desktop ~/jarvis/ultron.desktop
gerar_desktop ~/.local/share/applications/ultron.desktop
# Área de Trabalho (com T maiúsculo, como no Mint em
# português); se não existir, tenta Desktop.
if [ -d ~/"Área de Trabalho" ]; then
  gerar_desktop ~/"Área de Trabalho"/ultron.desktop
  chmod +x ~/"Área de Trabalho"/ultron.desktop
  gio set ~/"Área de Trabalho"/ultron.desktop metadata::trusted true 2>/dev/null || true
elif [ -d ~/Desktop ]; then
  gerar_desktop ~/Desktop/ultron.desktop
  chmod +x ~/Desktop/ultron.desktop
  gio set ~/Desktop/ultron.desktop metadata::trusted true 2>/dev/null || true
fi
chmod +x ~/.local/share/applications/ultron.desktop

# Acordar com o PC: autostart com atraso de 8 s e
# --autostart (o próprio Ultron valida/repara a cada
# abertura, mantendo o ícone robozinho).
cat > ~/.config/autostart/ultron.desktop <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Ultron
GenericName=Assistente Pessoal Inteligente
Comment=Acorda com o PC e mora no topo da tela
Exec=/usr/bin/python3 $HOME/jarvis/entalho.py --autostart
Path=$HOME/jarvis
Icon=$ICONE
Terminal=false
Categories=Utility;Office;
Keywords=assistente;ia;jarvis;ultron;
StartupNotify=false
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=8
EOF
echo "Pronto! O Ultron agora aparece no menu e na Área de Trabalho com o robozinho, e acorda sozinho quando o PC liga."
echo "Se o ícone antigo (Sexta-Feira) ainda estiver na área de trabalho, pode apagar o sexta-feira.desktop."
