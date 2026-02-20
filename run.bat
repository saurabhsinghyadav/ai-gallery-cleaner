@echo off
setlocal

set "PROJECT_PATH=%~dp0"

echo ==============================================
echo Starting your application. Please wait .....
echo ==============================================

:: Make sure venv exists
if not exist "%PROJECT_PATH%.venv" (
    echo ❌ Virtual environment not found!
    echo Please run bootstrap.bat first.
    pause
    exit /b 1
)

:: Activate virtual environment
call "%PROJECT_PATH%.venv\Scripts\activate.bat"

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
