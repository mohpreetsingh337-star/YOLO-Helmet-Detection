```bat
@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo       YOLO Helmet Detection Setup
echo ==========================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...

    py -3.13 -m venv .venv

    if errorlevel 1 (
        echo.
        echo ERROR: Python 3.13 was not found or venv creation failed.
        echo Install Python 3.13 and try again.
        echo.
        pause
        exit /b 1
    )
)

echo.
echo Installing or checking dependencies...
call ".venv\Scripts\python.exe" -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Dependency installation failed.
    echo Check your internet connection and Python compatibility.
    echo.
    pause
    exit /b 1
)

echo.
echo Starting Helmet Detection...

start "Helmet Detection Server" cmd /k ""%~dp0.venv\Scripts\python.exe" "%~dp0app.py""

timeout /t 5 /nobreak >nul

start "" "http://127.0.0.1:5001"

echo.
echo Application launched.
exit /b 0
```