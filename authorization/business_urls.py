from django.urls import path
from authorization import business_views

urlpatterns = [
    path('users/', business_views.mock_users_list, name='mock_users_list'),
    path('users/<int:pk>/', business_views.mock_user_detail, name='mock_user_detail'),
    path('products/', business_views.mock_products_list, name='mock_products_list'),
    path('products/<int:pk>/', business_views.mock_product_detail, name='mock_product_detail'),
    path('orders/', business_views.mock_orders_list, name='mock_orders_list'),
    path('orders/<int:pk>/', business_views.mock_order_detail, name='mock_order_detail'),
    path('shops/', business_views.mock_shops_list, name='mock_shops_list'),
    path('shops/<int:pk>/', business_views.mock_shop_detail, name='mock_shop_detail'),
]

