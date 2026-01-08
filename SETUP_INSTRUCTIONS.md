# Инструкция по настройке проекта

## Проблема с кодировкой пути

Из-за кириллицы в имени папки "Тестовое_задание_AQA_Python" может возникнуть проблема с подключением к PostgreSQL. 

## Решение 1: Переименовать папку (рекомендуется)

Переименуйте папку проекта в путь без кириллицы, например:
- `test_auth_system`
- `auth_system_project`

## Решение 2: Использовать короткий путь

Создайте символическую ссылку или используйте короткий путь к проекту.

## Шаги настройки

### 1. Создание базы данных PostgreSQL

Выполните один из вариантов:

**Вариант A: Через psql**
```bash
psql -U postgres
CREATE DATABASE auth_system;
\q
```

**Вариант B: Через pgAdmin**
- Откройте pgAdmin
- Создайте новую базу данных с именем `auth_system`

**Вариант C: Используйте SQL скрипт**
```bash
psql -U postgres -f setup_database.sql
```

### 2. Настройка .env файла

Убедитесь, что файл `.env` существует в корне проекта со следующим содержимым:

```env
SECRET_KEY=django-insecure-dev-key-change-in-production-12345
JWT_SECRET_KEY=jwt-secret-key-dev-change-in-production-12345
DB_NAME=auth_system
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

Измените `DB_PASSWORD` на ваш пароль PostgreSQL, если он отличается.

### 3. Выполнение миграций

После создания базы данных выполните:

```bash
# Активируйте виртуальное окружение
source venv/Scripts/activate  # Git Bash
# или
venv\Scripts\activate  # CMD

# Выполните миграции
python manage.py migrate
```

### 4. Создание суперпользователя

```bash
python manage.py createsuperuser
```

Введите email, пароль и другие данные при запросе.

### 5. Загрузка тестовых данных

```bash
python manage.py init_test_data
```

Эта команда создаст:
- Роли (admin, manager, user)
- Бизнес-элементы (users, products, orders, shops, etc.)
- Правила доступа для ролей
- Назначит роль admin суперпользователю

### 6. Запуск сервера

```bash
python manage.py runserver
```

Сервер будет доступен по адресу: http://localhost:8000

## Альтернативное решение: Использование SQLite для тестирования

Если у вас проблемы с PostgreSQL, можно временно использовать SQLite для тестирования:

1. В `auth_system/settings.py` замените настройки базы данных на:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

2. Выполните миграции:
```bash
python manage.py migrate
```

**Примечание:** Задание требует PostgreSQL, поэтому это только для тестирования функционала.

## Проверка работы

После запуска сервера проверьте:

1. **Админ-панель:** http://localhost:8000/admin/
2. **API регистрации:** http://localhost:8000/api/auth/register/
3. **API входа:** http://localhost:8000/api/auth/login/

## Полезные команды

```bash
# Создать нового пользователя через Django shell
python manage.py shell
>>> from authentication.models import User
>>> user = User.objects.create_user('test@example.com', 'password123')
>>> user.save()

# Просмотр всех ролей
python manage.py shell
>>> from authorization.models import Role
>>> Role.objects.all()

# Назначить роль пользователю
python manage.py shell
>>> from authentication.models import User
>>> from authorization.models import Role, UserRole
>>> user = User.objects.get(email='test@example.com')
>>> role = Role.objects.get(name='user')
>>> UserRole.objects.create(user=user, role=role)
```

