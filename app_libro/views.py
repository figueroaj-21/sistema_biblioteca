from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Libro
from .forms import LibroForm
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied


@login_required
def libro_list(request):
    libros = Libro.objects.all()
    return render(request, 'app_libro/libro_list.html', {'libros': libros})


@login_required
@permission_required('app_libro.add_libro', raise_exception=True)
def libro_create(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():  # Comprueba si cada campo cumple con las reglas definidas (tipo de dato, requerido, longitud, etc.), devolviendo True si todo es correcto o False si hay errores
            form.save()
            messages.success(request, 'Libro registrado correctamente.')
            return redirect('app_libro:libro_list')
        else:
            messages.error(
                request, 'Por favor corrija los errores del formulario.')
    else:
        form = LibroForm()
    return render(request, 'app_libro/libro_form.html', {'form': form})

@login_required
@permission_required('app_libro.change_libro', raise_exception=True)
def libro_edit(request, pk):
    # Busca al libro que se quiere actualizar, sino existe muestra mensaje de error pero no paraliza el sistema
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        # Vincula datos nuevos con el libro que se quiere actualizar
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()  # Hace un UPDATE en la base de datos
            messages.success(request, 'Libro actualizado correctamente.')
            return redirect('app_libro:libro_list')
        else:
            messages.error(
                request, 'Por favor corrija los errores del formulario.')
    else:
        form = LibroForm(instance=libro)
    return render(request, 'app_libro/libro_form.html', {'form': form})

@login_required
@permission_required('app_libro.delete_libro', raise_exception=True)
def libro_delete(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        titulo = libro.titulo
        libro.delete()
        messages.success(
            request, f'Libro "{titulo}" eliminado correctamente.')
        return redirect('app_libro:libro_list')
    return render(request, 'app_libro/libro_confirm_delete.html', {'libro': libro})
