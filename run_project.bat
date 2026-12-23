@echo off
setlocal enabledelayedexpansion
title AeroWeather AI - Launcher

echo ========================================================
echo         AeroWeather AI Launcher (Windows 11)
echo ========================================================
echo.

cd /d "%~dp0"

REM Check for Conda or virtual environment python
if exist "%~dp0venv\Scripts\python.exe" (
    echo [INFO] Found local virtualenv. Activating...
    set "PYTHON_EXE=%~dp0venv\Scripts\python.exe"
) else if exist "C:\Users\%USERNAME%\miniconda3\python.exe" (
    echo [INFO] Using Miniconda Python 3.13...
    set "PYTHON_EXE=C:\Users\%USERNAME%\miniconda3\python.exe"
) else (
    where python >nul 2>nul
    if %errorlevel% equ 0 (
        set "PYTHON_EXE=python"
    ) else (
        echo [ERROR] No working Python installation found!
        echo Please ensure Python or Miniconda is installed.
        pause
        exit /b 1
    )
)

echo [INFO] Starting AeroWeather AI on http://127.0.0.1:5000 ...
"%PYTHON_EXE%" app.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application failed to start or stopped unexpectedly.
    pause
)
