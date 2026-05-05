@echo off
title Get Grok API Key
echo ===================================================
echo        OPENING GROK API CONSOLE (xAI)
echo ===================================================
echo.
echo Opening https://console.x.ai/
start https://console.x.ai/
echo.
echo 1. Sign in with your X (Twitter) account.
echo 2. Go to "API Keys".
echo 3. Create a new key.
echo 4. Copy the key (starts with 'xai-').
echo 5. Open the file called '.env' in this folder.
echo 6. Paste the key like this: GROK_API_KEY=xai-...
echo.
pause
