from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('stock/', views.stock, name='stock'),
    path('car/<int:pk>/', views.car_detail, name='car_detail'),
    path('manage/', views.admin_dashboard, name='admin_dashboard'),
    path('manage/add/', views.car_add, name='car_add'),
    path('manage/edit/<int:pk>/', views.car_edit, name='car_edit'),
    path('manage/delete/<int:pk>/', views.car_delete, name='car_delete'),
]
