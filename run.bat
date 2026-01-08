@echo off
chcp 65001 >nul
cd /d "%~dp0"
call venv\Scripts\activate.bat
echo Запуск сервера разработки...
echo Сервер будет доступен по адресу: http://localhost:8000
echo Нажмите Ctrl+C для остановки сервера
echo.
python manage.py runserver

