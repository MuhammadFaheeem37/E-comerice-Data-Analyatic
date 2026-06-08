@echo off
REM Setup script for Data Analytics Dashboard

echo.
echo ========================================
echo Data Analytics Dashboard - Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Python found. Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/4] Dependencies installed successfully!
echo.
echo [3/4] Running data analysis...
python data_analysis.py
if %errorlevel% neq 0 (
    echo Error: Data analysis failed
    pause
    exit /b 1
)

echo.
echo [4/4] Setup complete!
echo.
echo ========================================
echo Starting Dashboard Server...
echo ========================================
echo.
echo Dashboard will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
