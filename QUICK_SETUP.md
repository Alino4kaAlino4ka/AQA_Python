# Быстрая настройка проекта

## ⚠️ Важно: Используйте CMD или PowerShell

Из-за проблемы с кодировкой пути (кириллица в "Effective Mobile") **не используйте Git Bash** для выполнения команд Django.

## Быстрый старт (CMD или PowerShell)

### Вариант 1: Автоматическая настройка (РЕКОМЕНДУЕТСЯ)

1. Откройте **CMD** или **PowerShell**
2. Перейдите в папку проекта:
   ```cmd
   cd "C:\Users\Admin\Documents\Effective Mobile\AQA_Python"
   ```
3. Запустите скрипт настройки:
   ```cmd
   setup.bat
   ```
   
   Скрипт автоматически:
   - Активирует виртуальное окружение
   - Создаст файл .env (если его нет)
   - Выполнит миграции
   - Загрузит тестовые данные

4. Создайте суперпользователя:
   ```cmd
   python manage.py createsuperuser
   ```

5. Запустите сервер:
   ```cmd
   run.bat
   ```
   или
   ```cmd
   python manage.py runserver
   ```

### Вариант 2: Ручная настройка

Откройте **CMD** или **PowerShell** и выполните команды по порядку:

```cmd
cd "C:\Users\Admin\Documents\Effective Mobile\AQA_Python"

REM 1. Активация виртуального окружения
venv\Scripts\activate

REM 2. Создание базы данных (если еще не создана)
REM Выполните в psql или pgAdmin:
REM CREATE DATABASE auth_system;

REM 3. Проверка файла .env
REM Убедитесь, что файл .env существует с правильными настройками

REM 4. Выполнение миграций
python manage.py migrate

REM 5. Создание суперпользователя
python manage.py createsuperuser

REM 6. Загрузка тестовых данных
python manage.py init_test_data

REM 7. Запуск сервера
python manage.py runserver
```

## Создание базы данных PostgreSQL

Если база данных еще не создана, выполните один из вариантов:

### Вариант 1: Через psql
```cmd
psql -U postgres
CREATE DATABASE auth_system;
\q
```

### Вариант 2: Через pgAdmin
1. Откройте pgAdmin
2. Подключитесь к серверу PostgreSQL
3. Правой кнопкой на "Databases" → "Create" → "Database"
4. Имя: `auth_system`
5. Нажмите "Save"

### Вариант 3: Через SQL скрипт
```cmd
psql -U postgres -f setup_database.sql
```

## Настройка файла .env

Убедитесь, что файл `.env` существует в корне проекта и содержит:

```env
SECRET_KEY=django-insecure-change-this-in-production-please-use-strong-secret-key
JWT_SECRET_KEY=django-insecure-change-this-in-production-please-use-strong-secret-key
DB_NAME=auth_system
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

**Важно:** Замените `DB_PASSWORD` на ваш реальный пароль PostgreSQL!

## Проверка работы

После запуска сервера откройте в браузере:
- **http://localhost:8000** - главная страница
- **http://localhost:8000/admin/** - админ-панель Django
- **http://localhost:8000/api/auth/register/** - API регистрации

### Тест API через curl (PowerShell):

```powershell
# Регистрация
$body = @{
    email = "test@example.com"
    password = "password123"
    password_confirm = "password123"
    first_name = "Test"
    last_name = "User"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/auth/register/" -Method Post -Body $body -ContentType "application/json"
```

## Если что-то не работает

1. **Проблема с кодировкой пути:**
   - Используйте CMD или PowerShell вместо Git Bash
   - Или переименуйте папку "Effective Mobile" в путь без кириллицы

2. **Ошибка подключения к БД:**
   - Убедитесь, что PostgreSQL запущен
   - Проверьте настройки в `.env`
   - Убедитесь, что база данных `auth_system` создана

3. **Ошибка миграций:**
   - Убедитесь, что база данных создана
   - Проверьте права доступа пользователя PostgreSQL

## Полезные команды

```cmd
# Просмотр всех пользователей
python manage.py shell
>>> from authentication.models import User
>>> User.objects.all()

# Просмотр всех ролей
>>> from authorization.models import Role
>>> Role.objects.all()

# Назначить роль пользователю
>>> from authorization.models import UserRole
>>> user = User.objects.get(email='test@example.com')
>>> role = Role.objects.get(name='user')
>>> UserRole.objects.create(user=user, role=role)
```

## Дополнительная документация

- **README.md** - полная документация проекта
- **SETUP_GUIDE.md** - подробная инструкция по настройке
- **SCHEMA_DESCRIPTION.md** - описание схемы базы данных

