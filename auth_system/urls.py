"""
URL configuration for auth_system project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
    path('api/authorization/', include('authorization.urls')),
    path('api/business/', include('authorization.business_urls')),
]

