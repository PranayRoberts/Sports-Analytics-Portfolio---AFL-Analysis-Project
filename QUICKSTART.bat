@echo off
REM Quick Start Guide - Sports Analytics Portfolio (Windows)

echo.
echo ==================================================
echo Sports Analytics Portfolio - Quick Start (Windows)
echo ==================================================
echo.

REM Step 1: Check Python
echo Step 1: Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo Error: Python is not installed. Please install Python 3.8+
    pause
    exit /b 1
)
echo (checkmark) Python is installed
echo.

REM Step 2: Install dependencies
echo Step 2: Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo (checkmark) Dependencies installed successfully
echo.

REM Step 3: Run all projects
echo Step 3: Running all three analytics projects...
echo This may take 1-2 minutes...
echo.
python run_all_projects.py
if %errorlevel% neq 0 (
    echo Error: Some projects failed. Check messages above.
    pause
    exit /b 1
)

echo.
echo ==================================================
echo Setup complete!
echo ==================================================
echo.
echo Generated outputs:
echo   (chart) afl-match-analysis/charts/
echo   (chart) player-performance-dashboard/
echo   (chart) opposition-analysis-report/
echo.
echo Next steps:
echo   1. Check README.md for detailed documentation
echo   2. Review generated PNG files in each folder
echo   3. Customize with your own data
echo.
pause
