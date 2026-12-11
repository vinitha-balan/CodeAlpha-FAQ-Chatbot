@echo off
title HelpDesk AI - FAQ Chatbot
cd /d "%~dp0"
echo ==========================================
echo       HELPDESK AI - FAQ CHATBOT
echo ==========================================
where py >nul 2>nul
if %errorlevel%==0 (set PYTHON=py) else (set PYTHON=python)
if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Creating virtual environment...
  %PYTHON% -m venv .venv
  if errorlevel 1 goto error
)
echo [2/3] Installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error
echo [3/3] Starting chatbot...
echo Open http://127.0.0.1:5000 in your browser.
start "" http://127.0.0.1:5000
".venv\Scripts\python.exe" app.py
pause
exit /b 0
:error
echo.
echo Setup failed. Check your internet connection and Python installation.
pause
exit /b 1
