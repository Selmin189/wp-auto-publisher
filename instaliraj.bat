@echo off
cd /d "%~dp0"
echo === Provera Python-a ===
python --version
if errorlevel 1 (
    echo GRESKA: Python nije instaliran ili nije dodat u PATH!
    echo Preuzmite Python 3.12+ sa https://www.python.org/downloads/ i obavezno stiklirajte "Add python.exe to PATH".
    pause
    exit /b 1
)

echo === Kreiranje virtuelnog okruzenja (.venv) ===
python -m venv .venv
if errorlevel 1 (
    echo GRESKA pri kreiranju .venv!
    pause
    exit /b 1
)

echo === Instalacija Python paketa ===
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\pip.exe install -r requirements.txt

echo === Instalacija Chromium browsera za SmarterQueue ===
.\.venv\Scripts\python.exe -m playwright install chromium

if not exist ".env" (
    copy .env.example .env >nul
    echo Kreiran je .env fajl. Otvorite ga u Notepad-u i upisite vas WP_SITE_URL, WP_USERNAME i WP_APP_PASSWORD.
)

echo.
echo === INSTALACIJA ZAVRSENA! ===
echo 1. Otvorite .env fajl i upisite podatke za vas WordPress sajt.
echo 2. Pokrenite pokreni.bat i otvorite http://127.0.0.1:5000
pause
