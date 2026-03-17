@echo off
title Edge AI Retail Bot Launcher
color 0A

echo ========================================
echo    EDGE AI RETAIL BOT - LAUNCHER
echo    3 Interfaces: Terminal ^| GUI ^| Web
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8+
    pause
    exit /b
)

REM Check if virtual environment exists
if not exist venv (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements
echo 📦 Installing requirements...
pip install -q streamlit requests psutil numpy pandas scikit-learn

REM Check if knowledge_base.json exists
if not exist knowledge_base.json (
    echo 📄 Creating knowledge_base.json...
    copy nul knowledge_base.json >nul
    echo ✅ Created knowledge_base.json - Please add your FAQs
)

REM Check if edge_retail_bot.py exists
if not exist edge_retail_bot.py (
    echo ❌ edge_retail_bot.py not found!
    echo Please ensure all bot files are in this directory
    pause
    exit /b
)

REM Check Ollama
ollama --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Ollama not found in PATH
    echo    Please install from: https://ollama.com
    echo    This is required for AI features
) else (
    echo ✅ Ollama found

    REM Check if model exists
    ollama list | find "llama3.2:3b" > nul
    if errorlevel 1 (
        echo.
        echo ⚠️  Model 'llama3.2:3b' not found locally!
        echo    Run: ollama pull llama3.2:3b
        echo    (One-time download, then works offline)
    ) else (
        echo ✅ Model 'llama3.2:3b' is available locally
    )
)

echo.
echo ========================================
echo ✅ Ready to launch!
echo ========================================
echo.
echo Available commands:
echo   python edge_retail_bot.py        - Terminal interface
echo   python edge_retail_bot.py --gui  - GUI interface
echo   python retail_bot_launcher.py    - Menu with all 3 interfaces
echo   streamlit run streamlit_app.py   - Web interface directly
echo.
echo ========================================
echo.

python retail_bot_launcher.py

pause