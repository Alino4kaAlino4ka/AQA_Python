from rest_framework import serializers
from authorization.models import Role, UserRole, BusinessElement, AccessRoleRule


class RoleSerializer(serializers.ModelSerializer):
    """Сериализатор для роли"""
    class Meta:
        model = Role
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')


class BusinessElementSerializer(serializers.ModelSerializer):
    """Сериализатор для бизнес-элемента"""
    class Meta:
        model = BusinessElement
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')


class AccessRoleRuleSerializer(serializers.ModelSerializer):
    """Сериализатор для правил доступа"""
    role_name = serializers.CharField(source='role.name', read_only=True)
    element_name = serializers.CharField(source='element.name', read_only=True)
    
    class Meta:
        model = AccessRoleRule
        fields = (
            'id', 'role', 'role_name', 'element', 'element_name',
            'read_permission', 'read_all_permission',
            'create_permission',
            'update_permission', 'update_all_permission',
            'delete_permission', 'delete_all_permission',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')


class AccessRoleRuleCreateUpdateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания/обновления правил доступа"""
    class Meta:
        model = AccessRoleRule
        fields = (
            'role', 'element',
            'read_permission', 'read_all_permission',
            'create_permission',
            'update_permission', 'update_all_permission',
            'delete_permission', 'delete_all_permission'
        )


class UserRoleSerializer(serializers.ModelSerializer):
    """Сериализатор для связи пользователя с ролью"""
    role_name = serializers.CharField(source='role.name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = UserRole
        fields = ('id', 'user', 'user_email', 'role', 'role_name', 'assigned_at')
        read_only_fields = ('id', 'assigned_at')

