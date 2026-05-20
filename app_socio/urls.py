from django.urls import path
from . import views

app_name = 'app_socio'

urlpatterns = [
    path('', views.socio_list, name='socio_list'),
    path('crear/', views.socio_create, name='socio_create'),
    path('editar/<int:pk>/', views.socio_edit, name='socio_edit'),
    path('eliminar/<int:pk>/', views.socio_delete, name='socio_delete'),
]
