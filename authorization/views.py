from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from authorization.models import Role, BusinessElement, AccessRoleRule, UserRole
from authorization.serializers import (
    RoleSerializer,
    BusinessElementSerializer,
    AccessRoleRuleSerializer,
    AccessRoleRuleCreateUpdateSerializer,
    UserRoleSerializer
)
from authorization.permissions import IsAuthenticated, check_permission


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def roles_list_create(request):
    """
    Получение списка ролей или создание новой роли (только для админа)
    GET/POST /api/authorization/roles/
    """
    # Проверяем права администратора
    check_permission(request.user, 'roles', 'read' if request.method == 'GET' else 'create')
    
    if request.method == 'GET':
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def role_detail(request, pk):
    """
    Детали, обновление или удаление роли (только для админа)
    GET/PUT/PATCH/DELETE /api/authorization/roles/<id>/
    """
    try:
        role = Role.objects.get(pk=pk)
    except Role.DoesNotExist:
        return Response(
            {'error': 'Роль не найдена'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'roles', 'read')
        serializer = RoleSerializer(role)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'roles', 'update')
        serializer = RoleSerializer(role, data=request.data, partial=request.method == 'PATCH')
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'roles', 'delete')
        role.delete()
        return Response(
            {'message': 'Роль успешно удалена'},
            status=status.HTTP_200_OK
        )


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def business_elements_list_create(request):
    """
    Получение списка бизнес-элементов или создание нового (только для админа)
    GET/POST /api/authorization/business-elements/
    """
    if request.method == 'GET':
        check_permission(request.user, 'business_elements', 'read')
        elements = BusinessElement.objects.all()
        serializer = BusinessElementSerializer(elements, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        check_permission(request.user, 'business_elements', 'create')
        serializer = BusinessElementSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def business_element_detail(request, pk):
    """
    Детали, обновление или удаление бизнес-элемента (только для админа)
    GET/PUT/PATCH/DELETE /api/authorization/business-elements/<id>/
    """
    try:
        element = BusinessElement.objects.get(pk=pk)
    except BusinessElement.DoesNotExist:
        return Response(
            {'error': 'Бизнес-элемент не найден'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'business_elements', 'read')
        serializer = BusinessElementSerializer(element)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'business_elements', 'update')
        serializer = BusinessElementSerializer(element, data=request.data, partial=request.method == 'PATCH')
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'business_elements', 'delete')
        element.delete()
        return Response(
            {'message': 'Бизнес-элемент успешно удален'},
            status=status.HTTP_200_OK
        )


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def access_rules_list_create(request):
    """
    Получение списка правил доступа или создание нового (только для админа)
    GET/POST /api/authorization/access-rules/
    """
    if request.method == 'GET':
        check_permission(request.user, 'access_rules', 'read')
        rules = AccessRoleRule.objects.select_related('role', 'element').all()
        serializer = AccessRoleRuleSerializer(rules, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        check_permission(request.user, 'access_rules', 'create')
        serializer = AccessRoleRuleCreateUpdateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            # Возвращаем полный объект с дополнительными полями
            rule = AccessRoleRule.objects.get(pk=serializer.instance.pk)
            response_serializer = AccessRoleRuleSerializer(rule)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def access_rule_detail(request, pk):
    """
    Детали, обновление или удаление правила доступа (только для админа)
    GET/PUT/PATCH/DELETE /api/authorization/access-rules/<id>/
    """
    try:
        rule = AccessRoleRule.objects.select_related('role', 'element').get(pk=pk)
    except AccessRoleRule.DoesNotExist:
        return Response(
            {'error': 'Правило доступа не найдено'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'access_rules', 'read')
        serializer = AccessRoleRuleSerializer(rule)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'access_rules', 'update')
        serializer = AccessRoleRuleCreateUpdateSerializer(rule, data=request.data, partial=request.method == 'PATCH')
        if serializer.is_valid():
            serializer.save()
            # Возвращаем полный объект
            rule.refresh_from_db()
            response_serializer = AccessRoleRuleSerializer(rule)
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'access_rules', 'delete')
        rule.delete()
        return Response(
            {'message': 'Правило доступа успешно удалено'},
            status=status.HTTP_200_OK
        )


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def user_roles_list_create(request):
    """
    Получение списка связей пользователь-роль или создание новой (только для админа)
    GET/POST /api/authorization/user-roles/
    """
    if request.method == 'GET':
        check_permission(request.user, 'user_roles', 'read')
        user_roles = UserRole.objects.select_related('user', 'role').all()
        serializer = UserRoleSerializer(user_roles, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        check_permission(request.user, 'user_roles', 'create')
        serializer = UserRoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def user_role_delete(request, pk):
    """
    Удаление связи пользователь-роль (только для админа)
    DELETE /api/authorization/user-roles/<id>/
    """
    try:
        user_role = UserRole.objects.get(pk=pk)
    except UserRole.DoesNotExist:
        return Response(
            {'error': 'Связь пользователь-роль не найдена'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    check_permission(request.user, 'user_roles', 'delete')
    user_role.delete()
    return Response(
        {'message': 'Связь пользователь-роль успешно удалена'},
        status=status.HTTP_200_OK
    )

