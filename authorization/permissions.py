from rest_framework import permissions
from rest_framework.exceptions import PermissionDenied
from authorization.models import Role, UserRole, BusinessElement, AccessRoleRule


class IsAuthenticated(permissions.BasePermission):
    """
    Проверяет, что пользователь аутентифицирован.
    Возвращает 401, если пользователь не определен.
    """
    
    def has_permission(self, request, view):
        # Проверяем, что пользователь установлен и не является None
        # В нашем middleware request.user будет None, если токен невалиден или отсутствует
        if not request.user or (hasattr(request.user, 'is_authenticated') and not request.user.is_authenticated):
            from rest_framework.exceptions import AuthenticationFailed
            raise AuthenticationFailed(
                detail="Требуется аутентификация. Пожалуйста, войдите в систему.",
                code=401
            )
        return True


def check_permission(user, element_name, action, resource_owner_id=None):
    """
    Проверяет, имеет ли пользователь право на выполнение действия с ресурсом.
    
    Args:
        user: Объект пользователя
        element_name: Название бизнес-элемента (например, 'users', 'products')
        action: Действие ('read', 'create', 'update', 'delete')
        resource_owner_id: ID владельца ресурса (для проверки прав на свои объекты)
    
    Returns:
        bool: True, если пользователь имеет право, False - иначе
    
    Raises:
        PermissionDenied: Если пользователь не имеет права (403)
    """
    # Суперпользователь имеет все права
    if user.is_superuser:
        return True
    
    # Получаем роли пользователя
    user_roles = UserRole.objects.filter(user=user).select_related('role')
    if not user_roles.exists():
        raise PermissionDenied(
            detail=f"У вас нет прав на выполнение действия '{action}' с ресурсом '{element_name}'",
            code=403
        )
    
    # Получаем бизнес-элемент
    try:
        element = BusinessElement.objects.get(name=element_name)
    except BusinessElement.DoesNotExist:
        raise PermissionDenied(
            detail=f"Бизнес-элемент '{element_name}' не найден",
            code=403
        )
    
    # Получаем все правила доступа для ролей пользователя и данного элемента
    role_ids = [ur.role.id for ur in user_roles]
    rules = AccessRoleRule.objects.filter(
        role_id__in=role_ids,
        element=element
    )
    
    if not rules.exists():
        raise PermissionDenied(
            detail=f"У вас нет прав на выполнение действия '{action}' с ресурсом '{element_name}'",
            code=403
        )
    
    # Проверяем права в зависимости от действия
    is_owner = resource_owner_id is not None and user.id == resource_owner_id
    
    for rule in rules:
        if action == 'read':
            if rule.read_all_permission:
                return True
            if rule.read_permission and is_owner:
                return True
        
        elif action == 'create':
            if rule.create_permission:
                return True
        
        elif action == 'update':
            if rule.update_all_permission:
                return True
            if rule.update_permission and is_owner:
                return True
        
        elif action == 'delete':
            if rule.delete_all_permission:
                return True
            if rule.delete_permission and is_owner:
                return True
    
    raise PermissionDenied(
        detail=f"У вас нет прав на выполнение действия '{action}' с ресурсом '{element_name}'",
        code=403
    )


class HasPermission(permissions.BasePermission):
    """
    Permission класс для проверки прав доступа к ресурсу.
    Используется в views для автоматической проверки прав.
    """
    
    def __init__(self, element_name, action):
        self.element_name = element_name
        self.action = action
    
    def has_permission(self, request, view):
        if not request.user or (hasattr(request.user, 'is_authenticated') and not request.user.is_authenticated):
            from rest_framework.exceptions import AuthenticationFailed
            raise AuthenticationFailed(
                detail="Требуется аутентификация. Пожалуйста, войдите в систему.",
                code=401
            )
        
        # Для действий чтения списка и создания owner_id не нужен
        resource_owner_id = None
        
        # Для действий с конкретным объектом нужно получить owner_id
        if self.action in ['update', 'delete', 'read']:
            # Попытаемся получить owner_id из view или request
            if hasattr(view, 'get_resource_owner_id'):
                resource_owner_id = view.get_resource_owner_id()
        
        try:
            check_permission(request.user, self.element_name, self.action, resource_owner_id)
            return True
        except PermissionDenied:
            raise

