#!/usr/bin/env python
"""
Скрипт для создания суперпользователя
Использование: python create_superuser.py email password
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')
django.setup()

from authentication.models import User

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Использование: python create_superuser.py <email> <password>")
        print("Пример: python create_superuser.py admin@example.com admin123")
        sys.exit(1)
    
    email = sys.argv[1]
    password = sys.argv[2]
    
    if User.objects.filter(email=email).exists():
        print(f"Пользователь с email {email} уже существует!")
        sys.exit(1)
    
    user = User.objects.create_superuser(email=email, password=password)
    print(f"Суперпользователь {email} успешно создан!")

