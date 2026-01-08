@echo off
chcp 65001 >nul
echo ============================================================
echo Настройка и запуск системы аутентификации и авторизации
echo ============================================================
echo.

cd /d "%~dp0"

echo [1/6] Активация виртуального окружения...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo Ошибка: Не удалось активировать виртуальное окружение
    pause
    exit /b 1
)
echo OK
echo.

echo [2/6] Проверка файла .env...
if not exist .env (
    echo Создание файла .env...
    (
        echo # Django Settings
        echo SECRET_KEY=django-insecure-change-this-in-production-please-use-strong-secret-key
        echo JWT_SECRET_KEY=django-insecure-change-this-in-production-please-use-strong-secret-key
        echo.
        echo # PostgreSQL Database Settings
        echo DB_NAME=auth_system
        echo DB_USER=postgres
        echo DB_PASSWORD=postgres
        echo DB_HOST=localhost
        echo DB_PORT=5432
    ) > .env
    echo Файл .env создан. Пожалуйста, проверьте настройки!
    echo.
)
echo OK
echo.

echo [3/6] Выполнение миграций...
python manage.py migrate
if errorlevel 1 (
    echo.
    echo ОШИБКА: Не удалось выполнить миграции
    echo.
    echo Убедитесь, что:
    echo 1. PostgreSQL запущен
    echo 2. База данных 'auth_system' создана
    echo 3. Настройки в файле .env корректны
    echo.
    pause
    exit /b 1
)
echo OK
echo.

echo [4/6] Проверка суперпользователя...
python -c "import django; django.setup(); from authentication.models import User; print('Суперпользователь существует!' if User.objects.filter(is_superuser=True).exists() else 'Суперпользователь не найден. Создайте его: python manage.py createsuperuser')" 2>nul
echo.

echo [5/6] Загрузка тестовых данных...
python manage.py init_test_data
if errorlevel 1 (
    echo Предупреждение: Не удалось загрузить тестовые данные
    echo Вы можете загрузить их позже: python manage.py init_test_data
    echo.
) else (
    echo OK
    echo.
)

echo [6/6] Настройка завершена!
echo.
echo ============================================================
echo Следующие шаги:
echo ============================================================
echo.
echo 1. Создайте суперпользователя (если еще не создан):
echo    python manage.py createsuperuser
echo.
echo 2. Запустите сервер:
echo    python manage.py runserver
echo.
echo 3. Откройте в браузере:
echo    http://localhost:8000
echo.
echo ============================================================
echo.
pause

