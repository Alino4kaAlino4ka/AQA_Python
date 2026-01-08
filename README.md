# Система аутентификации и авторизации

Backend-приложение на Django REST Framework с собственной системой аутентификации и авторизации.

## Описание

Приложение реализует полноценную систему управления доступом к ресурсам с использованием JWT токенов для аутентификации и гибкой системы ролей и правил для авторизации.

## Основные возможности

### 1. Аутентификация
- Регистрация пользователей с валидацией паролей
- Вход в систему по email и паролю
- Выход из системы
- Обновление профиля пользователя
- Мягкое удаление аккаунта (деактивация)

### 2. Авторизация
- Система ролей (admin, manager, user)
- Бизнес-элементы (ресурсы приложения)
- Правила доступа с детальными правами:
  - Чтение своих объектов / всех объектов
  - Создание объектов
  - Обновление своих объектов / всех объектов
  - Удаление своих объектов / всех объектов
- Автоматическая проверка прав при обращении к ресурсам
- Возврат корректных HTTP статусов (401 для неаутентифицированных, 403 для недостаточных прав)

### 3. Mock бизнес-объекты
- Пользователи (users)
- Товары (products)
- Заказы (orders)
- Магазины (shops)

## Схема базы данных

### Таблица `users`
Хранит информацию о пользователях системы.

| Поле | Тип | Описание |
|------|-----|----------|
| id | BigAutoField | Первичный ключ |
| email | EmailField (unique) | Email пользователя (используется для входа) |
| password | CharField | Хешированный пароль (bcrypt) |
| first_name | CharField | Имя |
| last_name | CharField | Фамилия |
| middle_name | CharField | Отчество |
| is_active | BooleanField | Активен ли аккаунт (для мягкого удаления) |
| is_staff | BooleanField | Является ли сотрудником |
| is_superuser | BooleanField | Является ли суперпользователем |
| date_joined | DateTimeField | Дата регистрации |
| last_login | DateTimeField | Дата последнего входа |

**Особенности:**
- Пароли хешируются с помощью bcrypt
- При удалении аккаунта устанавливается `is_active=False`
- Email используется как уникальный идентификатор для входа

### Таблица `roles`
Хранит роли пользователей в системе.

| Поле | Тип | Описание |
|------|-----|----------|
| id | BigAutoField | Первичный ключ |
| name | CharField (unique) | Название роли (admin, manager, user) |
| description | TextField | Описание роли |
| created_at | DateTimeField | Дата создания |

**Предустановленные роли:**
- `admin` - Администратор системы (полный доступ)
- `manager` - Менеджер (управление товарами, заказами, магазинами)
- `user` - Обычный пользователь (работа только со своими объектами)

### Таблица `user_roles`
Связывает пользователей с ролями (многие ко многим).

| Поле | Тип | Описание |
|------|-----|----------|
| id | BigAutoField | Первичный ключ |
| user_id | ForeignKey -> users | Пользователь |
| role_id | ForeignKey -> roles | Роль |
| assigned_at | DateTimeField | Дата назначения роли |

**Особенности:**
- Один пользователь может иметь несколько ролей
- Уникальная комбинация (user, role)

### Таблица `business_elements`
Хранит бизнес-элементы (ресурсы) приложения, к которым может быть ограничен доступ.

| Поле | Тип | Описание |
|------|-----|----------|
| id | BigAutoField | Первичный ключ |
| name | CharField (unique) | Название элемента (users, products, orders, shops, roles, etc.) |
| description | TextField | Описание элемента |
| created_at | DateTimeField | Дата создания |

**Предустановленные элементы:**
- `users` - Пользователи системы
- `products` - Товары
- `orders` - Заказы
- `shops` - Магазины
- `roles` - Роли
- `business_elements` - Бизнес-элементы
- `access_rules` - Правила доступа
- `user_roles` - Связи пользователь-роль

### Таблица `access_roles_rules`
Хранит правила доступа ролей к бизнес-элементам.

| Поле | Тип | Описание |
|------|-----|----------|
| id | BigAutoField | Первичный ключ |
| role_id | ForeignKey -> roles | Роль |
| element_id | ForeignKey -> business_elements | Бизнес-элемент |
| read_permission | BooleanField | Чтение своих объектов |
| read_all_permission | BooleanField | Чтение всех объектов |
| create_permission | BooleanField | Создание объектов |
| update_permission | BooleanField | Обновление своих объектов |
| update_all_permission | BooleanField | Обновление всех объектов |
| delete_permission | BooleanField | Удаление своих объектов |
| delete_all_permission | BooleanField | Удаление всех объектов |
| created_at | DateTimeField | Дата создания |
| updated_at | DateTimeField | Дата обновления |

**Особенности:**
- Уникальная комбинация (role, element)
- Логика проверки прав:
  - Если `read_all_permission = True` → можно читать все объекты
  - Если `read_permission = True` и пользователь является владельцем → можно читать свой объект
  - Аналогично для update и delete
  - `create_permission` не зависит от владельца

**Примеры правил:**

1. **Администратор на все ресурсы:**
   - Все права = True

2. **Менеджер на товары:**
   - `read_all_permission = True`
   - `create_permission = True`
   - `update_all_permission = True`
   - `delete_all_permission = True`

3. **Обычный пользователь на товары:**
   - `read_permission = True` (только свои)
   - `create_permission = True`
   - `update_permission = True` (только свои)
   - `delete_permission = True` (только свои)

## Архитектура системы

### Аутентификация

1. **Регистрация:**
   - Пользователь отправляет email, пароль, повтор пароля, ФИО
   - Пароль хешируется с помощью bcrypt
   - Создается JWT токен и возвращается пользователю

2. **Вход:**
   - Пользователь отправляет email и пароль
   - Проверяется существование пользователя и активность аккаунта
   - Проверяется пароль с помощью bcrypt
   - Генерируется JWT токен и возвращается пользователю

3. **Идентификация пользователя:**
   - JWT токен передается в заголовке `Authorization: Bearer <token>`
   - Middleware `JWTAuthenticationMiddleware` автоматически:
     - Извлекает токен из заголовка
     - Декодирует токен
     - Устанавливает `request.user` перед обработкой запроса

### Авторизация

1. **Проверка прав:**
   - Функция `check_permission(user, element_name, action, resource_owner_id)` проверяет права
   - Получает все роли пользователя
   - Находит правила доступа для этих ролей и запрашиваемого элемента
   - Проверяет наличие необходимого права в зависимости от действия и владельца ресурса

2. **HTTP статусы:**
   - `401 Unauthorized` - пользователь не аутентифицирован (нет токена или неверный токен)
   - `403 Forbidden` - пользователь аутентифицирован, но не имеет необходимых прав

3. **Суперпользователь:**
   - Суперпользователи (`is_superuser=True`) имеют полный доступ ко всем ресурсам без проверки правил

## Установка и запуск

### Требования
- Python 3.8+
- PostgreSQL 12+

### Шаги установки

1. **Клонируйте репозиторий и перейдите в директорию проекта**

2. **Создайте виртуальное окружение:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

3. **Установите зависимости:**
```bash
pip install -r requirements.txt
```

4. **Настройте базу данных PostgreSQL:**
   - Создайте базу данных
   - Создайте файл `.env` в корне проекта:
```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
DB_NAME=auth_system
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

5. **Выполните миграции:**
```bash
python manage.py migrate
```

6. **Создайте суперпользователя:**
```bash
python manage.py createsuperuser
```

7. **Загрузите тестовые данные:**
```bash
python manage.py init_test_data
```

8. **Запустите сервер:**
```bash
python manage.py runserver
```

## API Endpoints

### Аутентификация

#### Регистрация
```
POST /api/auth/register/
Body: {
    "email": "user@example.com",
    "password": "password123",
    "password_confirm": "password123",
    "first_name": "Иван",
    "last_name": "Иванов",
    "middle_name": "Иванович"
}
Response: {
    "message": "Пользователь успешно зарегистрирован",
    "token": "jwt_token_here",
    "user": {...}
}
```

#### Вход
```
POST /api/auth/login/
Body: {
    "email": "user@example.com",
    "password": "password123"
}
Response: {
    "message": "Успешный вход в систему",
    "token": "jwt_token_here",
    "user": {...}
}
```

#### Выход
```
POST /api/auth/logout/
Headers: Authorization: Bearer <token>
Response: {
    "message": "Успешный выход из системы"
}
```

#### Получение профиля
```
GET /api/auth/profile/
Headers: Authorization: Bearer <token>
Response: {
    "id": 1,
    "email": "user@example.com",
    "first_name": "Иван",
    ...
}
```

#### Обновление профиля
```
PUT/PATCH /api/auth/profile/update/
Headers: Authorization: Bearer <token>
Body: {
    "first_name": "Новое имя",
    "last_name": "Новая фамилия"
}
```

#### Удаление аккаунта
```
DELETE /api/auth/delete-account/
Headers: Authorization: Bearer <token>
Response: {
    "message": "Аккаунт успешно удален (деактивирован)"
}
```

### Управление авторизацией (только для администраторов)

#### Роли
- `GET /api/authorization/roles/` - список ролей
- `POST /api/authorization/roles/` - создание роли
- `GET /api/authorization/roles/<id>/` - детали роли
- `PUT/PATCH /api/authorization/roles/<id>/` - обновление роли
- `DELETE /api/authorization/roles/<id>/` - удаление роли

#### Бизнес-элементы
- `GET /api/authorization/business-elements/` - список элементов
- `POST /api/authorization/business-elements/` - создание элемента
- `GET /api/authorization/business-elements/<id>/` - детали элемента
- `PUT/PATCH /api/authorization/business-elements/<id>/` - обновление элемента
- `DELETE /api/authorization/business-elements/<id>/` - удаление элемента

#### Правила доступа
- `GET /api/authorization/access-rules/` - список правил
- `POST /api/authorization/access-rules/` - создание правила
- `GET /api/authorization/access-rules/<id>/` - детали правила
- `PUT/PATCH /api/authorization/access-rules/<id>/` - обновление правила
- `DELETE /api/authorization/access-rules/<id>/` - удаление правила

Пример создания правила:
```json
{
    "role": 1,
    "element": 2,
    "read_permission": true,
    "read_all_permission": false,
    "create_permission": true,
    "update_permission": true,
    "update_all_permission": false,
    "delete_permission": true,
    "delete_all_permission": false
}
```

#### Связи пользователь-роль
- `GET /api/authorization/user-roles/` - список связей
- `POST /api/authorization/user-roles/` - назначение роли пользователю
- `DELETE /api/authorization/user-roles/<id>/` - удаление связи

### Mock бизнес-объекты

#### Пользователи
- `GET /api/business/users/` - список пользователей
- `POST /api/business/users/` - создание пользователя
- `GET /api/business/users/<id>/` - детали пользователя
- `PUT/PATCH /api/business/users/<id>/` - обновление пользователя
- `DELETE /api/business/users/<id>/` - удаление пользователя

#### Товары
- `GET /api/business/products/` - список товаров
- `POST /api/business/products/` - создание товара
- `GET /api/business/products/<id>/` - детали товара
- `PUT/PATCH /api/business/products/<id>/` - обновление товара
- `DELETE /api/business/products/<id>/` - удаление товара

#### Заказы
- `GET /api/business/orders/` - список заказов
- `POST /api/business/orders/` - создание заказа
- `GET /api/business/orders/<id>/` - детали заказа
- `PUT/PATCH /api/business/orders/<id>/` - обновление заказа
- `DELETE /api/business/orders/<id>/` - удаление заказа

#### Магазины
- `GET /api/business/shops/` - список магазинов
- `POST /api/business/shops/` - создание магазина
- `GET /api/business/shops/<id>/` - детали магазина
- `PUT/PATCH /api/business/shops/<id>/` - обновление магазина
- `DELETE /api/business/shops/<id>/` - удаление магазина

## Примеры использования

### 1. Регистрация и вход

```bash
# Регистрация
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "password_confirm": "password123",
    "first_name": "Иван",
    "last_name": "Иванов"
  }'

# Вход
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

### 2. Получение списка товаров (требует аутентификации)

```bash
curl -X GET http://localhost:8000/api/business/products/ \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### 3. Создание правила доступа (только для администратора)

```bash
curl -X POST http://localhost:8000/api/authorization/access-rules/ \
  -H "Authorization: Bearer ADMIN_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "role": 3,
    "element": 2,
    "read_permission": true,
    "create_permission": true,
    "update_permission": true,
    "delete_permission": true
  }'
```

## Технологии

- **Django 4.2** - веб-фреймворк
- **Django REST Framework** - для создания API
- **PostgreSQL** - база данных
- **JWT (PyJWT)** - для токенов аутентификации
- **bcrypt** - для хеширования паролей

## Структура проекта

```
auth_system/
├── auth_system/          # Основные настройки проекта
│   ├── settings.py       # Настройки Django
│   ├── urls.py          # Главный URL конфиг
│   └── wsgi.py          # WSGI конфигурация
├── authentication/      # Модуль аутентификации
│   ├── models.py        # Модель User
│   ├── views.py         # API endpoints для аутентификации
│   ├── serializers.py   # Сериализаторы
│   ├── middleware.py    # JWT Authentication Middleware
│   └── utils.py         # Утилиты для работы с JWT
├── authorization/       # Модуль авторизации
│   ├── models.py        # Модели Role, BusinessElement, AccessRoleRule
│   ├── views.py         # API endpoints для управления авторизацией
│   ├── business_views.py # Mock views для бизнес-объектов
│   ├── permissions.py   # Система проверки прав доступа
│   └── serializers.py   # Сериализаторы
├── manage.py            # Django management script
├── requirements.txt     # Зависимости проекта
└── README.md           # Документация
```

## Важные замечания

1. **Безопасность:**
   - Никогда не коммитьте файл `.env` в репозиторий
   - Используйте сильные секретные ключи в production
   - JWT токены имеют срок действия (по умолчанию 24 часа)

2. **Мягкое удаление:**
   - При удалении аккаунта пользователь не может войти в систему
   - Данные остаются в базе для возможного восстановления

3. **Права доступа:**
   - Суперпользователи имеют полный доступ автоматически
   - Проверка прав выполняется для каждого запроса
   - Если пользователь имеет несколько ролей, проверяются права всех ролей

4. **Mock объекты:**
   - Бизнес-объекты (users, products, orders, shops) являются mock-данными
   - Они используются только для демонстрации работы системы авторизации
   - В реальном приложении эти объекты должны быть полноценными моделями с таблицами в БД

## Разработка

Для разработки рекомендуется:

1. Использовать виртуальное окружение
2. Настроить `.env` файл с локальными настройками
3. Использовать Django admin для управления данными: `http://localhost:8000/admin/`
4. Проверять права доступа через API endpoints

## Лицензия

Этот проект создан в рамках тестового задания.

