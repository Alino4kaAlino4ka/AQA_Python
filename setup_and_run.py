#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Скрипт для настройки и запуска проекта.
Выполняет все необходимые шаги для запуска приложения.
"""
import os
import sys
import django
from django.core.management import execute_from_command_line
from django.conf import settings

# Настройка кодировки для Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')
    django.setup()
    
    print("=" * 60)
    print("Настройка и запуск системы аутентификации и авторизации")
    print("=" * 60)
    
    # Шаг 1: Проверка подключения к БД
    print("\n[1/6] Проверка подключения к базе данных...")
    try:
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        print("✓ Подключение к базе данных успешно!")
    except Exception as e:
        print(f"✗ Ошибка подключения к базе данных: {e}")
        print("\nУбедитесь, что:")
        print("1. PostgreSQL запущен")
        print("2. База данных 'auth_system' создана")
        print("3. Настройки в файле .env корректны")
        sys.exit(1)
    
    # Шаг 2: Выполнение миграций
    print("\n[2/6] Выполнение миграций...")
    try:
        execute_from_command_line(['manage.py', 'migrate', '--noinput'])
        print("✓ Миграции выполнены успешно!")
    except Exception as e:
        print(f"✗ Ошибка при выполнении миграций: {e}")
        sys.exit(1)
    
    # Шаг 3: Создание суперпользователя (если не существует)
    print("\n[3/6] Проверка суперпользователя...")
    try:
        from authentication.models import User
        superuser_exists = User.objects.filter(is_superuser=True).exists()
        if not superuser_exists:
            print("Суперпользователь не найден. Создайте его вручную:")
            print("  python manage.py createsuperuser")
            print("Или используйте скрипт:")
            print("  python create_superuser.py admin@example.com admin123")
        else:
            print("✓ Суперпользователь уже существует!")
    except Exception as e:
        print(f"⚠ Предупреждение: {e}")
    
    # Шаг 4: Загрузка тестовых данных
    print("\n[4/6] Загрузка тестовых данных...")
    try:
        execute_from_command_line(['manage.py', 'init_test_data'])
        print("✓ Тестовые данные загружены успешно!")
    except Exception as e:
        print(f"⚠ Предупреждение при загрузке тестовых данных: {e}")
    
    # Шаг 5: Информация о запуске
    print("\n[5/6] Настройка завершена!")
    print("\n" + "=" * 60)
    print("Следующие шаги:")
    print("=" * 60)
    print("1. Создайте суперпользователя (если еще не создан):")
    print("   python manage.py createsuperuser")
    print("\n2. Запустите сервер:")
    print("   python manage.py runserver")
    print("\n3. Откройте в браузере:")
    print("   http://localhost:8000")
    print("\n4. API документация:")
    print("   http://localhost:8000/api/auth/")
    print("=" * 60)
    
    # Шаг 6: Запуск сервера (опционально)
    import sys
    if '--runserver' in sys.argv:
        print("\n[6/6] Запуск сервера разработки...")
        print("Сервер будет доступен по адресу: http://localhost:8000")
        print("Нажмите Ctrl+C для остановки сервера\n")
        execute_from_command_line(['manage.py', 'runserver'])
    else:
        print("\n[6/6] Для запуска сервера выполните:")
        print("   python setup_and_run.py --runserver")
        print("\nИли:")
        print("   python manage.py runserver")

