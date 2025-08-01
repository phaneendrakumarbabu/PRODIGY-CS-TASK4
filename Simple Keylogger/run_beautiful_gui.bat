@echo off
REM Beautiful Simple Keylogger GUI - Educational Project
REM Use Ethically and Responsibly

echo.
echo ============================================================
echo              BEAUTIFUL SIMPLE KEYLOGGER GUI
echo              Educational Project - Use Ethically
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

REM Check if tkinter is available
python -c "import tkinter" >nul 2>&1
if errorlevel 1 (
    echo ERROR: tkinter is not available
    echo Please install Python with tkinter support
    pause
    exit /b 1
)

REM Check if requirements are installed
echo Checking dependencies...
python -c "import pynput" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Run the beautiful GUI
echo.
echo Starting Beautiful Simple Keylogger GUI...
echo.
echo IMPORTANT ETHICAL CONSIDERATIONS:
echo - This tool is for EDUCATIONAL PURPOSES ONLY
echo - NEVER use without explicit permission
echo - NEVER use for malicious purposes
echo - RESPECT privacy and legal boundaries
echo.

python beautiful_gui.py

echo.
echo Beautiful GUI closed.
pause 