@echo off
title Antigravity Calibration
color 0E

echo ===================================================
echo     ANTIGRAVITY BOT - CALIBRATION WIZARD
echo ===================================================
echo.
echo This tool will help you locate the buttons on your screen.
echo.

python -m src.calibrate
if %errorlevel% neq 0 (
    echo.
    echo Calibration failed or cancelled.
    pause
    exit /b
)

echo.
echo Calibration saved! Now you can run start.bat
pause
