@echo off
title Antigravity Trading Bot
color 0B

echo ===================================================
echo     STARTING ANTIGRAVITY BOT...
echo ===================================================
echo.

if not exist .env (
    echo Error: .env file not found!
    echo Please run install.bat first.
    pause
    exit /b
)

echo Checking dependencies...
python -c "import requests; import yaml; import dotenv" >nul 2>&1
if %errorlevel% neq 0 (
    echo Dependencies missing. Installing...
    call install.bat
)

echo.
echo Launching bot...
python -m src.main
if %errorlevel% neq 0 (
    echo.
    echo Bot crashed with error code %errorlevel%
    pause
)
pause
