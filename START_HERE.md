# 🚀 Быстрый старт проекта

## ⚠️ Важное замечание о кодировке

Из-за кириллицы в имени папки "Тестовое_задание_AQA_Python" может возникнуть проблема с подключением к PostgreSQL через psycopg2.

### Решение проблемы (выберите один вариант):

#### Вариант 1: Переименовать папку (РЕКОМЕНДУЕТСЯ)
Переименуйте папку проекта в путь без кириллицы:
- `test_auth_system`
- `auth_system_project`  
- `auth_test`

#### Вариант 2: Использовать короткий путь
Создайте символическую ссылку или используйте короткий путь к проекту.

#### Вариант 3: Использовать CMD вместо Git Bash
Попробуйте выполнить команды в обычной командной строке Windows (CMD), а не в Git Bash.

---

## ✅ Выполненные шаги

1. ✅ Виртуальное окружение создано (`venv/`)
2. ✅ Зависимости установлены
3. ✅ Файл `.env` создан
4. ✅ Файлы миграций созданы

## 📋 Оставшиеся шаги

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

Убедитесь, что файл `.env` существует и содержит правильные настройки:
- `DB_PASSWORD` - ваш пароль PostgreSQL

### Шаг 3: Выполните миграции

**Если проблема с кодировкой решена:**

```bash
# Активируйте виртуальное окружение
source venv/Scripts/activate  # Git Bash
# или
venv\Scripts\activate  # CMD

# Выполните миграции
python manage.py migrate
```

**Если проблема с кодировкой НЕ решена:**

Используйте альтернативный подход - временно переключитесь на SQLite:

1. Откройте `auth_system/settings.py`
2. Найдите секцию `DATABASES` и замените на:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

3. Выполните миграции:
```bash
python manage.py migrate
```

**Примечание:** Задание требует PostgreSQL, но SQLite можно использовать для тестирования функционала.

### Шаг 4: Создайте суперпользователя

**Вариант A: Интерактивно**
```bash
python manage.py createsuperuser
```

**Вариант B: Через скрипт**
```bash
python create_superuser.py admin@example.com admin123
```

### Шаг 5: Загрузите тестовые данные

```bash
python manage.py init_test_data
```

Эта команда создаст:
- Роли (admin, manager, user)
- Бизнес-элементы
- Правила доступа
- Назначит роль admin суперпользователю

### Шаг 6: Запустите сервер

```bash
python manage.py runserver
```

Сервер будет доступен по адресу: **http://localhost:8000**

---

## 🧪 Тестирование API

### 1. Регистрация пользователя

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

### 2. Вход в систему

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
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

---

## 📚 Дополнительная информация

- **Подробная документация:** `README.md`
- **Инструкции по настройке:** `SETUP_INSTRUCTIONS.md`
- **Быстрый старт:** `QUICKSTART.md`

## 🔧 Полезные команды

```bash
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

---

## ❓ Если что-то не работает

1. Проверьте, что PostgreSQL запущен
2. Проверьте настройки в `.env`
3. Убедитесь, что база данных `auth_system` создана
4. Попробуйте переименовать папку проекта (убрать кириллицу)
5. Используйте CMD вместо Git Bash
6. Временно используйте SQLite для тестирования

---

**Удачи! 🎉**

