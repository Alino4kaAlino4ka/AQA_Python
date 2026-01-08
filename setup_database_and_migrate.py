#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Скрипт для создания базы данных и выполнения миграций.
Обходит проблему с кодировкой пути в psycopg2.
"""
import os
import sys

# Настройка кодировки для Windows
if sys.platform == 'win32':
    import codecs
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Установка переменных окружения перед импортом Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')

import django
django.setup()

from django.conf import settings
from django.core.management import execute_from_command_line
from django.db import connection
import psycopg2
from psycopg2 import sql

def create_database_if_not_exists():
    """Создает базу данных, если она не существует"""
    db_settings = settings.DATABASES['default']
    
    # Подключаемся к базе данных postgres для создания новой БД
    try:
        conn = psycopg2.connect(
            dbname='postgres',
            user=db_settings['USER'],
            password=db_settings['PASSWORD'],
            host=db_settings['HOST'],
            port=db_settings['PORT']
        )
        conn.autocommit = True
        cur = conn.cursor()
        
        # Проверяем, существует ли база данных
        cur.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s",
            (db_settings['NAME'],)
        )
        exists = cur.fetchone()
        
        if not exists:
            print(f"Создание базы данных '{db_settings['NAME']}'...")
            cur.execute(
                sql.SQL("CREATE DATABASE {}").format(
                    sql.Identifier(db_settings['NAME'])
                )
            )
            print(f"✓ База данных '{db_settings['NAME']}' создана успешно!")
        else:
            print(f"✓ База данных '{db_settings['NAME']}' уже существует")
        
        cur.close()
        conn.close()
        return True
        
    except psycopg2.OperationalError as e:
        print(f"✗ Ошибка подключения к PostgreSQL: {e}")
        print("\nУбедитесь, что:")
        print("1. PostgreSQL запущен")
        print("2. Настройки в файле .env корректны")
        return False
    except Exception as e:
        print(f"✗ Ошибка: {e}")
        return False

def run_migrations():
    """Выполняет миграции"""
    try:
        print("\nВыполнение миграций...")
        execute_from_command_line(['manage.py', 'migrate', '--noinput'])
        print("✓ Миграции выполнены успешно!")
        return True
    except Exception as e:
        print(f"✗ Ошибка при выполнении миграций: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("Настройка базы данных и выполнение миграций")
    print("=" * 60)
    print()
    
    # Создаем базу данных
    if not create_database_if_not_exists():
        sys.exit(1)
    
    # Выполняем миграции
    if not run_migrations():
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Настройка завершена успешно!")
    print("=" * 60)
    print("\nСледующие шаги:")
    print("1. Создайте суперпользователя: python manage.py createsuperuser")
    print("2. Загрузите тестовые данные: python manage.py init_test_data")
    print("3. Запустите сервер: python manage.py runserver")

