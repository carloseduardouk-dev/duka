@echo off
rem Instalar o Ultron LEVE no Windows: dois cliques, um sim.
rem Abre a pilula/Inicio ao terminar; o completo entra
rem depois pelo botao "Instalar completo" na Inicio.
setlocal
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalar-ultron.ps1" %*
set CODIGO=%ERRORLEVEL%
if not "%CODIGO%"=="0" (
  echo.
  echo Parei, Senhor: algo falhou acima. Le a ultima linha e roda de novo.
  pause
)
exit /b %CODIGO%
