#!/usr/bin/env python
"""
Скрипт для выполнения миграций с обходом проблемы кодировки пути
"""
import os
import sys
import django

# Установка переменных окружения перед импортом Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')

# Настройка Django
django.setup()

from django.core.management import execute_from_command_line

if __name__ == '__main__':
    # Выполнение миграций
    execute_from_command_line(['manage.py', 'migrate'])

