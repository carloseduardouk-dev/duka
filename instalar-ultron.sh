#!/usr/bin/env bash
# Instalar o DUKA LEVE no Linux (Mint/Ubuntu/Debian).
# Estagio 1 de 2: um sim instala so o essencial pra
# abrir a Inicio (Python + PyQt5, fonte oficial apt),
# copia, cria atalho + comando `ultron`, testa e ABRE
# a Inicio. O resto (camera/rosto, voz Piper, audio,
# Google...) entra depois, pelo botao "Instalar
# completo" dentro do DUKA, com um sim so.
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
# Zip/clone do GitHub: codigo ao lado do script.
# Pacote dos botoes: codigo em ultron/. Os dois servem.
if [ -f "$AQUI/entalho.py" ]; then ORIGEM="$AQUI";
else ORIGEM="$AQUI/ultron"; fi
DESTINO="${ULTRON_DESTINO:-$HOME/DUKA}"
DRY=0; ABRIR=1
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY=1 ;;
    --nao-abrir) ABRIR=0 ;;
  esac
done
[ "${ULTRON_INSTALADOR_DRY_RUN:-}" = "1" ] && DRY=1

parar() { echo "Parei, Senhor: $1"; echo "Proximo passo: $2"; exit 1; }
rodar() {
  echo "  + $*"
  [ "$DRY" = "1" ] && return 0
  "$@" || parar "o comando acima falhou." "confere a internet e roda ./instalar-ultron.sh de novo (nao quebra o que ja fez)."
}

echo "DUKA LEVE no Linux, Senhor (estagio 1 de 2)."
echo "Um sim instala so o essencial pra abrir a Inicio:"
echo "  apt oficial: python3 python3-venv python3-pyqt5"
echo "  (se ja tiver, nem baixo; sudo so se faltar)"
echo "Depois: copio pra $DESTINO, atalho no menu, comando"
echo "ultron no terminal (~/.local/bin, sem sudo), acordar"
echo "com o PC, testo e abro a Inicio."
echo "O completo (camera/rosto, voz Piper, audio, Google)"
echo "entra depois pelo botao 'Instalar completo' na"
echo "Inicio do DUKA, com um sim so e tamanho na tela."
echo "Se ja houver Ultron em $DESTINO, faco backup do"
echo "codigo e preservo dados/cofres."
printf "Instalar o leve agora? [s/N] "
read -r RESPOSTA || RESPOSTA=""
case "$RESPOSTA" in
  s|S|sim|SIM|Sim) ;;
  *) echo "Sem o seu sim nao instalo nada, Senhor."; exit 0 ;;
esac

echo "[1/5] Conferindo o sistema..."
[ -f "$ORIGEM/entalho.py" ] || parar "nao achei o codigo do DUKA junto do script." "extrai o zip/clone inteiro e roda de dentro da pasta."
command -v apt-get >/dev/null 2>&1 || parar "nao achei o apt (so Mint/Ubuntu/Debian)." "usa um PC Mint/Ubuntu/Debian ou me pede outro caminho."

echo "[2/5] Essencial leve (Python + PyQt5; so se faltar)..."
if [ "$DRY" = "0" ] && command -v python3 >/dev/null 2>&1 \
    && python3 -c "import PyQt5" >/dev/null 2>&1 \
    && python3 -m venv --help >/dev/null 2>&1; then
  echo "  Python + PyQt5 ja estao no PC; nao baixo nada."
else
  if [ "$(id -u)" = "0" ]; then SUDO=""; else SUDO="sudo"; fi
  echo "  (apt oficial; sudo so agora, com o seu sim)"
  rodar $SUDO apt-get update
  rodar $SUDO apt-get install -y --no-install-recommends python3 python3-venv python3-pyqt5
fi

echo "[3/5] Copiando o DUKA pra $DESTINO..."
if [ "$DRY" = "1" ]; then
  echo "  + mkdir -p $DESTINO && cp -a $ORIGEM/. $DESTINO/"
else
  mkdir -p "$DESTINO" || parar "nao consegui criar $DESTINO." "confere espaco/permissao e roda de novo."
  if [ -f "$DESTINO/entalho.py" ]; then
    BACKUP="$DESTINO/backups-instalador/backup-$(date +%Y-%m-%d_%H-%M-%S)"
    mkdir -p "$BACKUP" || parar "nao consegui criar o backup." "confere espaco e roda de novo."
    for f in "$DESTINO"/*.py; do [ -e "$f" ] && cp -a "$f" "$BACKUP/"; done
    echo "  backup do codigo antigo em $BACKUP (dados/cofres preservados)"
  fi
  if [ "$ORIGEM" = "$DESTINO" ]; then
    echo "  ja estou na pasta destino; sem copia."
  else
    (cd "$ORIGEM" && tar --exclude=./venv --exclude=./backups-instalador --exclude=./__pycache__ -cf - .) | (cd "$DESTINO" && tar -xf -) || parar "a copia falhou." "confere espaco e roda de novo."
  fi
fi

echo "[4/5] Ambiente proprio (venv leve, sem baixar o resto) + teste..."
if [ "$DRY" = "1" ]; then
  echo "  + python3 -m venv --system-site-packages $DESTINO/venv"
  echo "  + $DESTINO/venv/bin/python -m py_compile $DESTINO/entalho.py"
  echo "  + $DESTINO/venv/bin/python -c 'import PyQt5'"
else
  [ -x "$DESTINO/venv/bin/python" ] || python3 -m venv --system-site-packages "$DESTINO/venv" || parar "nao consegui criar o venv." "confere o python3-venv e roda de novo."
  "$DESTINO/venv/bin/python" -m py_compile "$DESTINO/entalho.py" || parar "o codigo nao compilou." "manda print desta tela pro DUKA/Muse."
  "$DESTINO/venv/bin/python" -c "import PyQt5" || parar "o PyQt5 nao importou." "roda de novo; se repetir, manda print."
fi
PY="$DESTINO/venv/bin/python"
[ "$DRY" = "1" ] || [ -x "$PY" ] || PY="/usr/bin/python3"

echo "[5/5] Atalho no menu + comando ultron + acordar com o PC..."
if [ "$DRY" = "1" ]; then
  echo "  + atalho ~/.local/share/applications/duka.desktop (abre a Inicio)"
  echo "  + autostart ~/.config/autostart/duka.desktop"
  echo "  + comando ~/.local/bin/ultron (sem sudo; abre a Inicio, instancia unica)"
else
  mkdir -p "$HOME/.local/share/applications" "$HOME/.config/autostart" "$HOME/.local/bin" || parar "nao consegui criar as pastas de atalho." "confere permissao na sua pasta e roda de novo."
  for ALVO in "$HOME/.local/share/applications/duka.desktop" "$HOME/.config/autostart/duka.desktop"; do
    EXTRA=" --inicio"; [ "$ALVO" = "$HOME/.config/autostart/duka.desktop" ] && EXTRA=" --autostart"
    cat > "$ALVO" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=DUKA
Comment=Assistente Pessoal Inteligente
Exec=$PY $DESTINO/entalho.py$EXTRA
Path=$DESTINO
Icon=$DESTINO/icone-ultron.png
Terminal=false
Categories=Utility;Office;
Keywords=assistente;ia;duka;jarvis;ultron;
StartupNotify=false
EOF
    chmod +x "$ALVO"
  done
  cat > "$HOME/.local/bin/ultron" <<EOF
#!/usr/bin/env bash
# Comando ultron: abre a Inicio do DUKA. Se ele ja
# estiver de pe (pilula/painel), acorda a janela que
# existe em vez de abrir segunda copia.
exec "$PY" "$DESTINO/entalho.py" --inicio "\$@"
EOF
  chmod +x "$HOME/.local/bin/ultron"
  cp "$HOME/.local/bin/ultron" "$HOME/.local/bin/duka"
  chmod +x "$HOME/.local/bin/duka"
  case ":$PATH:" in
    *":$HOME/.local/bin:"*)
      echo "  comando ultron pronto: e so digitar ultron no terminal." ;;
    *)
      echo "  comando criado em ~/.local/bin/ultron."
      echo "  Neste terminal ele ainda nao esta no PATH:"
      echo "  fecha e abre o terminal (ou loga de novo) e digita ultron."
      if [ -f "$HOME/.profile" ] && ! grep -q "ultron: ~/.local/bin" "$HOME/.profile" 2>/dev/null; then
        printf '\n# ultron: ~/.local/bin no PATH\nexport PATH="$HOME/.local/bin:$PATH"\n' >> "$HOME/.profile"
        echo "  deixei o PATH arrumado no ~/.profile pros proximos terminais."
      fi ;;
  esac
fi

echo "Pronto, Senhor. DUKA leve instalado e testado."
echo "Pra o resto: botao 'Instalar completo' na Inicio (um sim so)."
if [ "$ABRIR" = "0" ]; then
  echo "Nao abri porque voce pediu --nao-abrir. Digita ultron quando quiser."
  exit 0
fi
if [ "$DRY" = "1" ]; then
  echo "  + abrir a Inicio: $PY $DESTINO/entalho.py --inicio"
  exit 0
fi
if [ -z "${DISPLAY:-}" ] && [ -z "${WAYLAND_DISPLAY:-}" ] && [ -z "${ULTRON_ABRIDOR:-}" ]; then
  echo "Confesso, Senhor: sem tela grafica aqui nao consigo abrir a Inicio agora."
  echo "Quando estiver na area de trabalho, digita ultron no terminal."
  exit 0
fi
echo "Abrindo a Inicio do DUKA..."
if [ -n "${ULTRON_ABRIDOR:-}" ]; then
  "$ULTRON_ABRIDOR" "$PY" "$DESTINO/entalho.py" --inicio >/dev/null 2>&1 &
else
  nohup "$PY" "$DESTINO/entalho.py" --inicio >/dev/null 2>&1 &
fi
# Confere de verdade: a janela de pe responde (instancia
# unica). Nao respondeu, confesso — nao finjo sucesso.
ESPERA="${ULTRON_ABRIR_ESPERA_S:-15}"
TENTATIVAS=$((ESPERA * 2)); [ "$TENTATIVAS" -lt 1 ] && TENTATIVAS=1
I=0
while [ "$I" -lt "$TENTATIVAS" ]; do
  if ULTRON_PASTA_CHECK="$DESTINO" python3 -c 'import os,sys; sys.path.insert(0, os.environ["ULTRON_PASTA_CHECK"]); import instancia_unica; sys.exit(0 if instancia_unica.existente_vivo() else 1)' >/dev/null 2>&1; then
    echo "Abri a Inicio, Senhor. Da proxima, e so digitar ultron."
    exit 0
  fi
  I=$((I + 1)); sleep 0.5
done
echo "Confesso, Senhor: instalei o leve, mas nao consegui confirmar a Inicio aberta."
echo "Proximo passo: digita ultron no terminal; se nao abrir, manda print desta tela."
exit 1
