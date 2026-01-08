# Быстрый старт

## 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

## 2. Настройка базы данных

Создайте базу данных PostgreSQL и файл `.env`:

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
DB_NAME=auth_system
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

## 3. Миграции и создание суперпользователя

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py init_test_data
```

## 4. Запуск сервера

```bash
python manage.py runserver
```

## 5. Тестирование API

### Регистрация пользователя

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123",
    "password_confirm": "password123",
    "first_name": "Тест",
    "last_name": "Тестов"
  }'
```

### Вход в систему

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

Сохраните полученный токен из ответа.

### Получение профиля

```bash
curl -X GET http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### Получение списка товаров (требует прав)

```bash
curl -X GET http://localhost:8000/api/business/products/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## Примечания

- По умолчанию создаются роли: `admin`, `manager`, `user`
- Суперпользователь автоматически получает роль `admin`
- Для назначения ролей другим пользователям используйте Django admin или API endpoints для управления user-roles

