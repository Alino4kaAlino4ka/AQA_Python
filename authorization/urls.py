from django.urls import path
from authorization import views

urlpatterns = [
    path('roles/', views.roles_list_create, name='roles_list_create'),
    path('roles/<int:pk>/', views.role_detail, name='role_detail'),
    path('business-elements/', views.business_elements_list_create, name='business_elements_list_create'),
    path('business-elements/<int:pk>/', views.business_element_detail, name='business_element_detail'),
    path('access-rules/', views.access_rules_list_create, name='access_rules_list_create'),
    path('access-rules/<int:pk>/', views.access_rule_detail, name='access_rule_detail'),
    path('user-roles/', views.user_roles_list_create, name='user_roles_list_create'),
    path('user-roles/<int:pk>/', views.user_role_delete, name='user_role_delete'),
]

