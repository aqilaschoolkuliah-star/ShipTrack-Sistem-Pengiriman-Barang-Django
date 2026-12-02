@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3.12 -m venv .venv || goto fail
)
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto fail
.venv\Scripts\python.exe init_env.py || goto fail
.venv\Scripts\python.exe manage.py migrate || goto fail
.venv\Scripts\python.exe manage.py seed_demo || goto fail
.venv\Scripts\python.exe manage.py check || goto fail
echo Setup selesai. Jalankan run.bat
pause
exit /b 0
:fail
echo Setup gagal. Periksa pesan error di atas.
pause
exit /b 1
