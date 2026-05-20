from django.urls import path
from . import views

app_name = 'app_libro'

urlpatterns = [
    path('', views.libro_list, name='libro_list'),
    path('crear/', views.libro_create, name='libro_create'),
    path('editar/<int:pk>/', views.libro_edit, name='libro_edit'),
    path('eliminar/<int:pk>/', views.libro_delete, name='libro_delete'),
]
