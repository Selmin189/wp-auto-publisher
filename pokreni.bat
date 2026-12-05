@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Virtuelno okruzenje nije pronadjeno. Prvo pokrenite instaliraj.bat!
    pause
    exit /b 1
)
.\.venv\Scripts\python.exe main.py
pause
