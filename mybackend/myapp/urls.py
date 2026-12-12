from django.urls import path
from . import views

urlpatterns = [
    path('csrf/', views.csrf_token),
    path('auth/register/', views.register),
    path('auth/login/', views.login_customer),
    path('auth/me/', views.current_user),
    path('auth/logout/', views.logout_customer),
    path('materials/', views.materials_catalog),
    path('customers/', views.customer_list),
    path('contact/', views.contact_message),
    path('orders/', views.orders),
]
