from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from app_libro.models import Libro
from app_socio.models import Socio
from app_prestamo.models import Prestamo

def run():
    # Crear grupos
    admin_group, _ = Group.objects.get_or_create(name='Administrador')
    bibliotecario_group, _ = Group.objects.get_or_create(name='Bibliotecario')
    asistente_group, _ = Group.objects.get_or_create(name='Asistente')
    
    # Permisos sobre Libro
    libro_ct = ContentType.objects.get_for_model(Libro)
    permisos_libro = Permission.objects.filter(content_type=libro_ct)
    
    # Administrador tiene todos los permisos
    admin_group.permissions.set(permisos_libro)
    
    # Bibliotecario puede ver, añadir, cambiar (no eliminar)
    bibliotecario_group.permissions.set(
        Permission.objects.filter(
            content_type=libro_ct,
            codename__in=['view_libro', 'add_libro', 'change_libro']
        )
    )
    
    # Asistente solo puede ver libros
    asistente_group.permissions.set(
        Permission.objects.filter(
            content_type=libro_ct,
            codename__in=['view_libro']
        )
    )
    
    print("Grupos y permisos creados exitosamente.")
    
run()