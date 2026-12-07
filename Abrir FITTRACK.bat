@echo off
chcp 65001 >nul
title FITTRACK
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" goto instalar
echo Preparando o ambiente pela primeira vez (so acontece uma vez)...
py -3 --version >nul 2>&1 && (py -3 -m venv .venv) && goto instalar
python --version >nul 2>&1 && (python -m venv .venv) && goto instalar
echo.
echo [ERRO] Python nao encontrado. Instale pelo site python.org e marque "Add python.exe to PATH".
pause
exit /b 1

:instalar
".venv\Scripts\python.exe" -c "import flask" >nul 2>&1 && goto abrir
echo Instalando o Flask...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERRO] Nao foi possivel instalar. Veja a mensagem acima.
    pause
    exit /b 1
)

:abrir
".venv\Scripts\python.exe" app.py
pause
