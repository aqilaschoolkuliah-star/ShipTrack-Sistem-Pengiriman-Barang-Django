
@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo         SHIPTRACK - RUN SERVER
echo ==========================================

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
    goto run
)

if exist "..\.venv\Scripts\python.exe" (
    set "PYTHON=..\.venv\Scripts\python.exe"
    goto run
)

echo Virtual environment tidak ditemukan.
echo Jalankan setup.bat terlebih dahulu.
pause
exit /b 1

:run
echo.
echo Python:
"%PYTHON%" --version || goto fail

echo Django:
"%PYTHON%" -m django --version || goto fail

echo.
echo Memeriksa sistem Django...
"%PYTHON%" manage.py check || goto fail

echo.
echo Website ShipTrack:
echo http://127.0.0.1:8000/
echo.
echo Tekan Ctrl+C untuk menghentikan server.
echo ==========================================

"%PYTHON%" manage.py runserver 127.0.0.1:8000
exit /b %errorlevel%

:fail
echo Gagal menjalankan ShipTrack.
pause
exit /b 1
