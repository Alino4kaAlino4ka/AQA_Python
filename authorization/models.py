from django.db import models
from authentication.models import User


class Role(models.Model):
    """Роли пользователей в системе"""
    name = models.CharField(max_length=100, unique=True, db_index=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'roles'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class UserRole(models.Model):
    """Связь пользователя с ролью (многие ко многим)"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='user_roles')
    assigned_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'user_roles'
        unique_together = ['user', 'role']
    
    def __str__(self):
        return f"{self.user.email} - {self.role.name}"


class BusinessElement(models.Model):
    """Бизнес-элементы приложения, к которым может быть ограничен доступ"""
    name = models.CharField(max_length=100, unique=True, db_index=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'business_elements'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class AccessRoleRule(models.Model):
    """
    Правила доступа роли к бизнес-элементам.
    Определяет, какие действия может выполнять роль с объектами.
    """
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='access_rules')
    element = models.ForeignKey(BusinessElement, on_delete=models.CASCADE, related_name='access_rules')
    
    # Права на чтение
    read_permission = models.BooleanField(default=False)  # Чтение своих объектов
    read_all_permission = models.BooleanField(default=False)  # Чтение всех объектов
    
    # Права на создание
    create_permission = models.BooleanField(default=False)  # Создание объектов
    
    # Права на обновление
    update_permission = models.BooleanField(default=False)  # Обновление своих объектов
    update_all_permission = models.BooleanField(default=False)  # Обновление всех объектов
    
    # Права на удаление
    delete_permission = models.BooleanField(default=False)  # Удаление своих объектов
    delete_all_permission = models.BooleanField(default=False)  # Удаление всех объектов
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'access_roles_rules'
        unique_together = ['role', 'element']
        ordering = ['role', 'element']
    
    def __str__(self):
        return f"{self.role.name} -> {self.element.name}"

