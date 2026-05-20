from django.urls import path
from . import views

app_name = 'app_prestamo'

urlpatterns = [
    path('', views.prestamo_list, name='prestamo_list'),
    path('crear/', views.prestamo_create, name='prestamo_create'),
    path('devolver/<int:pk>/', views.prestamo_return, name='prestamo_return'),
]
