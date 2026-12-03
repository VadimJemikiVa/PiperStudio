@echo off
chcp 65001 >nul
rem Ярлык «Piper Studio» на рабочий стол и в меню Пуск — для запуска без сборки exe (из исходника).
cd /d "%~dp0"
set "PYW="
if exist "C:\piper\Scripts\pythonw.exe" set "PYW=C:\piper\Scripts\pythonw.exe"
if exist "C:\piper\venv\Scripts\pythonw.exe" set "PYW=C:\piper\venv\Scripts\pythonw.exe"
if exist "C:\piper\.venv\Scripts\pythonw.exe" set "PYW=C:\piper\.venv\Scripts\pythonw.exe"
if "%PYW%"=="" for /f "delims=" %%i in ('where pythonw 2^>nul') do if not defined PYW set "PYW=%%i"
if "%PYW%"=="" (echo pythonw.exe не найден & pause & exit /b 1)
set "DIR=%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$w=New-Object -ComObject WScript.Shell; $dir=$env:DIR;" ^
  "foreach($f in @([Environment]::GetFolderPath('Desktop'), [Environment]::GetFolderPath('Programs'))){" ^
  " $s=$w.CreateShortcut((Join-Path $f 'Piper Studio.lnk')); $s.TargetPath=$env:PYW;" ^
  " $s.Arguments=[char]34+(Join-Path $dir 'app.py')+[char]34; $s.WorkingDirectory=$dir;" ^
  " $s.IconLocation=(Join-Path $dir 'PiperStudio.ico')+',0'; $s.Description='Piper Studio'; $s.Save() }"
if errorlevel 1 (echo Не удалось создать ярлыки & pause & exit /b 1)
echo Ярлыки созданы: рабочий стол и меню Пуск.
timeout /t 3 >nul
