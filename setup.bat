
@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo       SHIPTRACK - AUTOMATIC SETUP
echo ==========================================

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
    goto install
)

if exist "..\.venv\Scripts\python.exe" (
    set "PYTHON=..\.venv\Scripts\python.exe"
    goto install
)

echo Membuat virtual environment Python 3.14...
py -3.14 -m venv .venv || goto fail
set "PYTHON=.venv\Scripts\python.exe"

:install
echo.
echo [1/7] Memeriksa versi Python...
"%PYTHON%" --version || goto fail

echo.
echo [2/7] Memasang dependency...
"%PYTHON%" -m pip install -r requirements.txt || goto fail

echo.
echo [3/7] Konfigurasi environment...
"%PYTHON%" init_env.py || goto fail

echo.
echo [4/7] Migration database...
"%PYTHON%" manage.py migrate || goto fail

echo.
echo [5/7] Memeriksa data demonstrasi...
if exist "db.sqlite3" (
    echo Database tersedia.
)
echo Seed dilewati untuk menjaga data yang sudah ada.
echo Untuk instalasi baru, jalankan seed_demo secara manual.

echo.
echo [6/7] Pemeriksaan sistem Django...
"%PYTHON%" manage.py check || goto fail

echo.
echo [7/7] Pemeriksaan dependency...
"%PYTHON%" -m django --version || goto fail
"%PYTHON%" -m pip check || goto fail

echo.
echo ==========================================
echo        SETUP SHIPTRACK BERHASIL
echo ==========================================
echo Jalankan run.bat untuk membuka website.
pause
exit /b 0

:fail
echo.
echo Setup gagal. Periksa pesan error di atas.
pause
exit /b 1
