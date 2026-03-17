@echo off
title EDGE AI RETAIL BOT - COMPLETE SETUP
color 0A

echo ========================================
echo    EDGE AI RETAIL BOT - SETUP
echo ========================================
echo.

echo Step 1: Checking Python...
python --version
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8+
    echo Download from: https://python.org
    pause
    exit /b
)
echo ✅ Python found

echo.
echo Step 2: Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

echo.
echo Step 3: Activating virtual environment...
call venv\Scripts\activate.bat
echo ✅ Virtual environment activated

echo.
echo Step 4: Installing required packages...
echo Installing core packages...
pip install -q numpy pandas scikit-learn
echo Installing web packages...
pip install -q streamlit requests
echo Installing system packages...
pip install -q psutil
echo ✅ All packages installed

echo.
echo Step 5: Checking Ollama...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Ollama not found!
    echo.
    echo Please install Ollama from: https://ollama.com
    echo This is required for AI features
    echo.
    echo After installing, run this setup again
    pause
    exit /b
) else (
    echo ✅ Ollama found
)

echo.
echo Step 6: Checking for local model...
ollama list | find "llama3.2:3b" > nul
if errorlevel 1 (
    echo.
    echo ⚠️  Model 'llama3.2:3b' not found locally!
    echo.
    echo You need to download it once (requires internet):
    echo   ollama pull llama3.2:3b
    echo.
    echo After download, it works 100%% offline forever!
    echo.
    choice /c YN /m "Download now? (Y/N)"
    if errorlevel 2 goto :skip_download
    echo Downloading model (this may take a few minutes)...
    ollama pull llama3.2:3b
    if errorlevel 1 (
        echo ❌ Download failed. Please try manually: ollama pull llama3.2:3b
    ) else (
        echo ✅ Model downloaded successfully
    )
) else (
    echo ✅ Model 'llama3.2:3b' already available locally
)

:skip_download
echo.
echo Step 7: Checking bot files...
set MISSING_FILES=0

if not exist edge_retail_bot.py (
    echo ❌ Missing: edge_retail_bot.py
    set MISSING_FILES=1
)
if not exist retail_bot_launcher.py (
    echo ❌ Missing: retail_bot_launcher.py
    set MISSING_FILES=1
)
if not exist streamlit_app.py (
    echo ❌ Missing: streamlit_app.py
    set MISSING_FILES=1
)
if not exist knowledge_base.json (
    echo ⚠️  Missing: knowledge_base.json (will be created on first run)
) else (
    echo ✅ knowledge_base.json found
)

if %MISSING_FILES%==1 (
    echo.
    echo ⚠️  Some bot files are missing!
    echo Please make sure all Python files are in this directory
) else (
    echo ✅ All bot files present
)

echo.
echo ========================================
echo ✅ SETUP COMPLETE!
echo ========================================
echo.
echo 📁 Project Location: %CD%
echo.
echo 🚀 How to run the bot:
echo ----------------------------------------
echo Option 1 - Terminal only:
echo   python edge_retail_bot.py
echo.
echo Option 2 - GUI interface:
echo   python edge_retail_bot.py --gui
echo.
echo Option 3 - Menu with all interfaces:
echo   python retail_bot_launcher.py
echo.
echo Option 4 - Web interface directly:
echo   streamlit run streamlit_app.py
echo.
echo ========================================
echo.
echo 💡 Quick start:
echo   1. Make sure Ollama is running: ollama serve
echo   2. Run: python retail_bot_launcher.py
echo.
echo ========================================
pause