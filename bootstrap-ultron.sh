#!/usr/bin/env bash
# Bootstrap do Ultron LEVE no Linux: UM comando no
# terminal, nada instalado antes (sem git). Baixa o
# pacote e roda o instalador leve: so a pilula/Inicio.
# O resto so depois, pelo botao "Instalar completo"
# dentro dele. Python/PyQt5 faltando: o instalador pede
# um sim e usa o apt oficial (sudo so se faltar).
set -u
ZIP_URL="${ULTRON_ZIP_URL:-https://codeload.github.com/carloseduardouk-dev/ultron/zip/refs/heads/main}"
DRY=0
[ "${1:-}" = "--dry-run" ] && DRY=1
[ "${ULTRON_BOOTSTRAP_DRY_RUN:-}" = "1" ] && DRY=1

parar() { echo "Parei, Senhor: $1"; echo "Proximo passo: $2"; exit 1; }

echo "Ultron LEVE, Senhor: um comando, so a pilula."
echo "O completo entra depois, clicando dentro dele."
if [ "$DRY" = "1" ]; then
  echo "  + baixar $ZIP_URL"
  echo "  + extrair e rodar instalar-ultron.sh (leve, pilula)"
  exit 0
fi

TMP="$(mktemp -d)" || parar "nao criei pasta temporaria." "confere espaco e roda de novo."
trap 'rm -rf "$TMP"' EXIT
ZIP="$TMP/ultron.zip"
if [ -n "${ULTRON_ZIP_LOCAL:-}" ]; then
  cp "$ULTRON_ZIP_LOCAL" "$ZIP" || parar "nao achei o zip local." "confere o caminho em ULTRON_ZIP_LOCAL."
elif command -v curl >/dev/null 2>&1; then
  echo "Baixando o Ultron..."
  curl -fsSL "$ZIP_URL" -o "$ZIP" || parar "nao consegui baixar o pacote (repositorio privado pede login)." "no navegador logado no GitHub: Code > Download ZIP, extrai e roda ./instalar-ultron.sh. Ou aponta ULTRON_ZIP_URL pra um zip acessivel."
elif command -v wget >/dev/null 2>&1; then
  echo "Baixando o Ultron..."
  wget -q "$ZIP_URL" -O "$ZIP" || parar "nao consegui baixar o pacote (repositorio privado pede login)." "no navegador logado no GitHub: Code > Download ZIP, extrai e roda ./instalar-ultron.sh."
else
  parar "sem curl nem wget neste PC." "instala um dos dois (sudo apt install curl) e roda de novo."
fi

cd "$TMP" || parar "nao entrei na pasta temporaria." "roda de novo."
if command -v unzip >/dev/null 2>&1; then
  unzip -q "$ZIP" || parar "o zip nao abriu." "baixa de novo; pode ter vindo cortado."
elif command -v python3 >/dev/null 2>&1; then
  python3 -m zipfile -e "$ZIP" "$TMP" || parar "o zip nao abriu." "baixa de novo; pode ter vindo cortado."
else
  parar "sem unzip nem python3 pra abrir o pacote." "sudo apt install unzip e roda de novo."
fi

INSTALADOR="$(find "$TMP" -name instalar-ultron.sh | head -n 1)"
[ -n "$INSTALADOR" ] || parar "o zip nao trouxe o instalador leve." "confere se baixou o zip do repositorio inteiro."
chmod +x "$INSTALADOR"
exec bash "$INSTALADOR"
