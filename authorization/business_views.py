"""
Mock-views для демонстрации работы системы авторизации.
Эти views имитируют работу с бизнес-объектами и проверяют права доступа.
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from authorization.permissions import IsAuthenticated, check_permission

# Mock данные для демонстрации
MOCK_USERS = [
    {'id': 1, 'email': 'user1@example.com', 'name': 'Иван Иванов', 'owner_id': 1},
    {'id': 2, 'email': 'user2@example.com', 'name': 'Петр Петров', 'owner_id': 2},
    {'id': 3, 'email': 'user3@example.com', 'name': 'Сидор Сидоров', 'owner_id': 3},
]

MOCK_PRODUCTS = [
    {'id': 1, 'name': 'Товар 1', 'price': 1000, 'owner_id': 1},
    {'id': 2, 'name': 'Товар 2', 'price': 2000, 'owner_id': 2},
    {'id': 3, 'name': 'Товар 3', 'price': 3000, 'owner_id': 1},
]

MOCK_ORDERS = [
    {'id': 1, 'number': 'ORD-001', 'total': 1000, 'owner_id': 1},
    {'id': 2, 'number': 'ORD-002', 'total': 2000, 'owner_id': 2},
    {'id': 3, 'number': 'ORD-003', 'total': 3000, 'owner_id': 3},
]

MOCK_SHOPS = [
    {'id': 1, 'name': 'Магазин 1', 'address': 'Адрес 1', 'owner_id': 1},
    {'id': 2, 'name': 'Магазин 2', 'address': 'Адрес 2', 'owner_id': 2},
    {'id': 3, 'name': 'Магазин 3', 'address': 'Адрес 3', 'owner_id': 3},
]


def get_mock_resource(resource_type, pk=None):
    """Получает mock ресурс по типу и ID"""
    resources = {
        'users': MOCK_USERS,
        'products': MOCK_PRODUCTS,
        'orders': MOCK_ORDERS,
        'shops': MOCK_SHOPS,
    }
    
    resource_list = resources.get(resource_type, [])
    
    if pk:
        for item in resource_list:
            if item['id'] == pk:
                return item
        return None
    return resource_list


def filter_resources_by_permission(user, resources, element_name):
    """
    Фильтрует ресурсы в зависимости от прав пользователя.
    Если у пользователя есть read_all_permission - возвращает все ресурсы.
    Если только read_permission - возвращает только свои ресурсы.
    """
    from authorization.models import UserRole, BusinessElement, AccessRoleRule
    
    # Суперпользователь видит все
    if user.is_superuser:
        return resources
    
    # Получаем роли пользователя
    user_roles = UserRole.objects.filter(user=user).select_related('role')
    if not user_roles.exists():
        return []
    
    # Получаем бизнес-элемент
    try:
        element = BusinessElement.objects.get(name=element_name)
    except BusinessElement.DoesNotExist:
        return []
    
    # Получаем правила доступа
    role_ids = [ur.role.id for ur in user_roles]
    rules = AccessRoleRule.objects.filter(
        role_id__in=role_ids,
        element=element
    )
    
    # Проверяем, есть ли право read_all
    has_read_all = any(rule.read_all_permission for rule in rules)
    has_read_own = any(rule.read_permission for rule in rules)
    
    if has_read_all:
        return resources
    elif has_read_own:
        # Возвращаем только свои ресурсы
        return [r for r in resources if r.get('owner_id') == user.id]
    else:
        return []


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mock_users_list(request):
    """
    Список пользователей или создание нового
    GET/POST /api/business/users/
    """
    if request.method == 'GET':
        # Проверяем право на чтение
        check_permission(request.user, 'users', 'read')
        
        users = get_mock_resource('users')
        
        # Фильтруем в зависимости от прав доступа
        filtered_users = filter_resources_by_permission(request.user, users, 'users')
        
        return Response({
            'message': 'Список пользователей (mock)',
            'data': filtered_users
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        # Проверяем право на создание
        check_permission(request.user, 'users', 'create')
        
        return Response({
            'message': 'Пользователь создан (mock)',
            'data': request.data
        }, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def mock_user_detail(request, pk):
    """
    Детали, обновление или удаление пользователя
    GET/PUT/PATCH/DELETE /api/business/users/<id>/
    """
    user = get_mock_resource('users', pk)
    
    if not user:
        return Response(
            {'error': 'Пользователь не найден'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'users', 'read', user.get('owner_id'))
        return Response({
            'message': 'Детали пользователя (mock)',
            'data': user
        }, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'users', 'update', user.get('owner_id'))
        return Response({
            'message': 'Пользователь обновлен (mock)',
            'data': {**user, **request.data}
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'users', 'delete', user.get('owner_id'))
        return Response({
            'message': 'Пользователь удален (mock)'
        }, status=status.HTTP_200_OK)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mock_products_list(request):
    """
    Список товаров или создание нового
    GET/POST /api/business/products/
    """
    if request.method == 'GET':
        check_permission(request.user, 'products', 'read')
        products = get_mock_resource('products')
        
        # Фильтруем в зависимости от прав доступа
        filtered_products = filter_resources_by_permission(request.user, products, 'products')
        
        return Response({
            'message': 'Список товаров (mock)',
            'data': filtered_products
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        check_permission(request.user, 'products', 'create')
        return Response({
            'message': 'Товар создан (mock)',
            'data': request.data
        }, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def mock_product_detail(request, pk):
    """
    Детали, обновление или удаление товара
    GET/PUT/PATCH/DELETE /api/business/products/<id>/
    """
    product = get_mock_resource('products', pk)
    
    if not product:
        return Response(
            {'error': 'Товар не найден'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'products', 'read', product.get('owner_id'))
        return Response({
            'message': 'Детали товара (mock)',
            'data': product
        }, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'products', 'update', product.get('owner_id'))
        return Response({
            'message': 'Товар обновлен (mock)',
            'data': {**product, **request.data}
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'products', 'delete', product.get('owner_id'))
        return Response({
            'message': 'Товар удален (mock)'
        }, status=status.HTTP_200_OK)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mock_orders_list(request):
    """
    Список заказов или создание нового
    GET/POST /api/business/orders/
    """
    if request.method == 'GET':
        check_permission(request.user, 'orders', 'read')
        orders = get_mock_resource('orders')
        
        # Фильтруем в зависимости от прав доступа
        filtered_orders = filter_resources_by_permission(request.user, orders, 'orders')
        
        return Response({
            'message': 'Список заказов (mock)',
            'data': filtered_orders
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        check_permission(request.user, 'orders', 'create')
        return Response({
            'message': 'Заказ создан (mock)',
            'data': request.data
        }, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def mock_order_detail(request, pk):
    """
    Детали, обновление или удаление заказа
    GET/PUT/PATCH/DELETE /api/business/orders/<id>/
    """
    order = get_mock_resource('orders', pk)
    
    if not order:
        return Response(
            {'error': 'Заказ не найден'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'orders', 'read', order.get('owner_id'))
        return Response({
            'message': 'Детали заказа (mock)',
            'data': order
        }, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'orders', 'update', order.get('owner_id'))
        return Response({
            'message': 'Заказ обновлен (mock)',
            'data': {**order, **request.data}
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'orders', 'delete', order.get('owner_id'))
        return Response({
            'message': 'Заказ удален (mock)'
        }, status=status.HTTP_200_OK)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mock_shops_list(request):
    """
    Список магазинов или создание нового
    GET/POST /api/business/shops/
    """
    if request.method == 'GET':
        check_permission(request.user, 'shops', 'read')
        shops = get_mock_resource('shops')
        
        # Фильтруем в зависимости от прав доступа
        filtered_shops = filter_resources_by_permission(request.user, shops, 'shops')
        
        return Response({
            'message': 'Список магазинов (mock)',
            'data': filtered_shops
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        check_permission(request.user, 'shops', 'create')
        return Response({
            'message': 'Магазин создан (mock)',
            'data': request.data
        }, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def mock_shop_detail(request, pk):
    """
    Детали, обновление или удаление магазина
    GET/PUT/PATCH/DELETE /api/business/shops/<id>/
    """
    shop = get_mock_resource('shops', pk)
    
    if not shop:
        return Response(
            {'error': 'Магазин не найден'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        check_permission(request.user, 'shops', 'read', shop.get('owner_id'))
        return Response({
            'message': 'Детали магазина (mock)',
            'data': shop
        }, status=status.HTTP_200_OK)
    
    elif request.method in ['PUT', 'PATCH']:
        check_permission(request.user, 'shops', 'update', shop.get('owner_id'))
        return Response({
            'message': 'Магазин обновлен (mock)',
            'data': {**shop, **request.data}
        }, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        check_permission(request.user, 'shops', 'delete', shop.get('owner_id'))
        return Response({
            'message': 'Магазин удален (mock)'
        }, status=status.HTTP_200_OK)

