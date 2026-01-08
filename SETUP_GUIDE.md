# Инструкция по настройке проекта

## ⚠️ Важная проблема с кодировкой

Из-за кириллицы в пути "Effective Mobile" может возникнуть проблема с подключением к PostgreSQL через psycopg2 в Git Bash.

## Решения проблемы

### Вариант 1: Использовать CMD или PowerShell (РЕКОМЕНДУЕТСЯ)

Откройте **CMD** или **PowerShell** (не Git Bash) и выполните команды:

```cmd
cd "C:\Users\Admin\Documents\Effective Mobile\AQA_Python"
venv\Scripts\activate
python manage.py migrate
python manage.py createsuperuser
python manage.py init_test_data
python manage.py runserver
```

### Вариант 2: Переименовать папку проекта

Переименуйте папку "Effective Mobile" в путь без кириллицы, например:
- `C:\Users\Admin\Documents\Projects\AQA_Python`

### Вариант 3: Использовать SQLite для тестирования

Временно измените настройки базы данных в `auth_system/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

**Примечание:** Задание требует PostgreSQL, но SQLite можно использовать для тестирования функционала.

## Пошаговая инструкция

### Шаг 1: Создайте базу данных PostgreSQL

Выполните в psql или через pgAdmin:

```sql
CREATE DATABASE auth_system;
```

Или используйте SQL скрипт:
```bash
psql -U postgres -f setup_database.sql
```

### Шаг 2: Проверьте файл .env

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

### Шаг 3: Выполните миграции

**В CMD или PowerShell:**
```cmd
cd "C:\Users\Admin\Documents\Effective Mobile\AQA_Python"
venv\Scripts\activate
python manage.py migrate
```

**В Git Bash (может не работать из-за кодировки):**
```bash
cd "/c/Users/Admin/Documents/Effective Mobile/AQA_Python"
venv/Scripts/python.exe manage.py migrate
```

### Шаг 4: Создайте суперпользователя

**Интерактивно:**
```cmd
python manage.py createsuperuser
```

**Через скрипт:**
```cmd
python create_superuser.py admin@example.com admin123
```

### Шаг 5: Загрузите тестовые данные

```cmd
python manage.py init_test_data
```

Эта команда создаст:
- Роли (admin, manager, user)
- Бизнес-элементы
- Правила доступа
- Назначит роль admin суперпользователю

### Шаг 6: Запустите сервер

```cmd
python manage.py runserver
```

Сервер будет доступен по адресу: **http://localhost:8000**

## Проверка работы

### 1. Регистрация пользователя

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"test@example.com\", \"password\": \"password123\", \"password_confirm\": \"password123\", \"first_name\": \"Test\", \"last_name\": \"User\"}"
```

### 2. Вход в систему

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"test@example.com\", \"password\": \"password123\"}"
```

Сохраните токен из ответа.

### 3. Получение профиля

```bash
curl -X GET http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 4. Получение списка товаров

```bash
curl -X GET http://localhost:8000/api/business/products/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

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

## Если что-то не работает

1. **Проверьте, что PostgreSQL запущен**
2. **Проверьте настройки в `.env`**
3. **Убедитесь, что база данных `auth_system` создана**
4. **Попробуйте использовать CMD вместо Git Bash**
5. **Временно используйте SQLite для тестирования**

