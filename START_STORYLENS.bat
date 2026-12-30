@echo off
cd /d "%~dp0"
echo StoryLens connects to the Pocket FM Madeye service.
echo Connect to the company VPN if required.
echo Do not share your API key or save it in this file.
set /p "MADEYE_BASE_URL=Enter the Madeye API base URL: "
set /p "MADEYE_API_KEY=Enter your NEW Madeye API key: "
set /p "MADEYE_KEY=Enter your Madeye account name: "
set /p "MADEYE_EMAIL=Enter your account email: "
echo.
echo Open http://127.0.0.1:8000 in your browser.
echo Keep this window open while using StoryLens.
python evaluator.py
pause
