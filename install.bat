@echo off
title Antigravity Bot Installer
color 0A

echo ===================================================
echo     ANTIGRAVITY TRADING BOT - INSTALLER
echo ===================================================
echo.
echo [1/3] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python 3.10+ from python.org
    pause
    exit /b
)
echo Python found.

echo.
echo [2/3] Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing dependencies.
    pause
    exit /b
)
echo Dependencies installed successfully.

echo.
echo [3/3] Setting up environment...
if not exist .env (
    if exist .env.example (
        copy .env.example .env
        echo Created .env file from template.
        echo PLEASE EDIT .env AND ADD YOUR API KEYS!
    ) else (
        echo Warning: .env.example not found.
    )
) else (
    echo .env file already exists.
)

echo.
echo ===================================================
echo     INSTALLATION COMPLETE!
echo ===================================================
echo.
echo 1. Edit .env file to add your GROK_API_KEY
echo 2. Run start.bat to launch the bot
echo.
pause
