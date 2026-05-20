from django.contrib import admin
from .models import Socio

# Register your models here.

# Un decorador @ es como una "etiqueta inteligente" o un envoltorio que le añade
# superpoderes a una clase o función sin tener que modificar su código interno


@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    # 'list_display' define las columnas que verás en el listado
    list_display = ('cedula_socio', 'nombre_socio', 'apellido_socio',
                    'email_socio', 'telefono_socio', 'fecha_registro')

    # 'list_filter' añade un panel lateral para filtrar por fecha (Muy útil)
    list_filter = ('fecha_registro',)

    # 'search_fields' añade una barra de búsqueda por nombre o apellido
    search_fields = ('nombre_socio', 'apellido_socio')
