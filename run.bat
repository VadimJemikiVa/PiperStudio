@echo off
chcp 65001 >nul
cd /d "%~dp0"
rem --- ищем Python с установленным Piper ---
set "PY="
if exist "C:\piper\Scripts\python.exe" set "PY=C:\piper\Scripts\python.exe"
if exist "C:\piper\venv\Scripts\python.exe" set "PY=C:\piper\venv\Scripts\python.exe"
if exist "C:\piper\.venv\Scripts\python.exe" set "PY=C:\piper\.venv\Scripts\python.exe"
if "%PY%"=="" set "PY=python"
echo Python: %PY%
"%PY%" -c "import webview" 2>nul || "%PY%" -m pip install pywebview
"%PY%" -c "import piper" 2>nul || "%PY%" -m pip install piper-tts
"%PY%" app.py
if errorlevel 1 pause
