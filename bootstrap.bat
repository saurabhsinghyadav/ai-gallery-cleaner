@echo off
setlocal EnableExtensions EnableDelayedExpansion

:: --------- CONFIGURATION ---------
set "PROJECT_PATH=%~dp0"
set "UV_INSTALL_DIR=%PROJECT_PATH%"

echo ==========================================
echo Installing using uv in: %PROJECT_PATH%
echo ==========================================

:: Install uv if missing
if not exist "%PROJECT_PATH%uv.exe" (
    echo Installing uv into project folder...

    powershell -ExecutionPolicy Bypass -NoProfile ^
      -Command "$env:UV_INSTALL_DIR='%PROJECT_PATH%'; $env:UV_NO_UPDATE_NOTIFICATIONS='1'; irm https://astral.sh/uv/install.ps1 | iex"
) else (
    echo uv.exe already exists. Skipping install.
)

:: ---- CLEANUP (SAFE PLACE, outside IF block) ----
echo Cleaning up extra uv binaries (uvx, uvw)...

if exist "%PROJECT_PATH%uvx.exe" del /f /q "%PROJECT_PATH%uvx.exe"
if exist "%PROJECT_PATH%uvw.exe" del /f /q "%PROJECT_PATH%uvw.exe"

:: Verify uv exists before proceeding
if not exist "%PROJECT_PATH%uv.exe" (
    echo.
    echo ERROR: uv.exe was not installed!
    echo Please check your internet connection and try again.
    pause
    exit /b 1
)

:: Create venv if missing
if not exist "%PROJECT_PATH%.venv" (
    echo Creating virtual environment...
    "%PROJECT_PATH%uv.exe" venv --python 3.13
) else (
    echo Virtual environment already exists. Skipping creation.
)

:: Activate venv
echo Activating virtual environment...
call "%PROJECT_PATH%.venv\Scripts\activate.bat"

:: Install dependencies
echo Installing project dependencies...
"%PROJECT_PATH%uv.exe" sync

echo.
echo ===================================================================
echo Loading your application. Please wait as this may take a while.....
echo ===================================================================

echo Using Python:
"%PROJECT_PATH%.venv\Scripts\python.exe" --version

:: Run your app using the venv Python (reliable)
"%PROJECT_PATH%.venv\Scripts\python.exe" -m app.service

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ❌ App exited with error code %ERRORLEVEL%
    pause
)

endlocal
