@echo off
setlocal enabledelayedexpansion
title DOCUVANCE AI - Local Web Launcher
cd /d "%~dp0"

echo ========================================================
echo   DOCUVANCE AI - Universal Document Intelligence Platform
echo   Starting local server on http://127.0.0.1:5000
echo ========================================================
echo.

REM 1. Check Python installation
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python 3.10+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

REM 2. Create virtual environment if needed
if not exist "venv\Scripts\python.exe" (
    echo [INFO] Creating Python virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment.
        pause
        exit /b 1
    )
)

REM 3. Install requirements when necessary
venv\Scripts\python.exe -c "import flask, fitz, pytesseract, PIL, pandas, openpyxl, reportlab, pytest" >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Installing required Python packages...
    venv\Scripts\python.exe -m pip install --upgrade pip
    venv\Scripts\python.exe -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Package installation failed. Check your internet connection and retry.
        pause
        exit /b 1
    )
)

REM 4. Initialize SQLite database
echo [INFO] Initializing SQLite database...
venv\Scripts\python.exe -c "from database.db import init_db; init_db(); print('[OK] Database ready.')"
if %errorlevel% neq 0 (
    echo [ERROR] Database initialization failed.
    pause
    exit /b 1
)

REM 5. Open browser after short delay and start Flask bound to localhost
echo [INFO] Opening http://127.0.0.1:5000 in your default browser...
echo [INFO] Press CTRL+C in this window to stop DOCUVANCE AI.
echo.
start "" cmd /c "timeout /t 2 /nobreak >nul & start http://127.0.0.1:5000"

set DOCUVANCE_HOST=127.0.0.1
set DOCUVANCE_PORT=5000
venv\Scripts\python.exe app.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] DOCUVANCE AI exited unexpectedly.
    pause
)
