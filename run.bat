@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
 echo Jalankan setup.bat terlebih dahulu.
 pause
 exit /b 1
)
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
if errorlevel 1 pause
