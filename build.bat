@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "PY="
if exist "C:\piper\Scripts\python.exe" set "PY=C:\piper\Scripts\python.exe"
if exist "C:\piper\venv\Scripts\python.exe" set "PY=C:\piper\venv\Scripts\python.exe"
if exist "C:\piper\.venv\Scripts\python.exe" set "PY=C:\piper\.venv\Scripts\python.exe"
if "%PY%"=="" set "PY=python"
echo Python: %PY%
"%PY%" -m pip install -U pyinstaller pywebview
set "EXTRA="
"%PY%" -c "import piper_phonemize" 2>nul && set "EXTRA=--collect-all piper_phonemize"
"%PY%" -m PyInstaller --noconfirm --clean --windowed --name PiperStudio ^
  --icon "PiperStudio.ico" --hidden-import effects ^
  --add-data "web;web" --add-data "voices.json;." --add-data "LICENSE;." --add-data "PiperStudio.ico;." ^
  --collect-all piper --collect-all onnxruntime %EXTRA% app.py
if errorlevel 1 (echo. & echo СБОРКА НЕ УДАЛАСЬ & pause & exit /b 1)
echo.
echo Готово: dist\PiperStudio\PiperStudio.exe

rem --- установщик (если установлен Inno Setup 6) ---
set "ISCC="
if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if exist "%LocalAppData%\Programs\Inno Setup 6\ISCC.exe" set "ISCC=%LocalAppData%\Programs\Inno Setup 6\ISCC.exe"
if "%ISCC%"=="" (
  echo Inno Setup 6 не найден — установщик не собран. Можно открыть installer.iss вручную.
) else (
  "%ISCC%" installer.iss && echo Установщик: installer\PiperStudio_Setup.exe
)
pause
