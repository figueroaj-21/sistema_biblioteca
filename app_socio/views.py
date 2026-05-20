from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Socio
from .forms import SocioForm

# Create your views here.


def socio_list(request):
    socios = Socio.objects.all()
    return render(request, 'app_socio/socio_list.html', {'socios': socios})


def socio_create(request):
    if request.method == 'POST':
        form = SocioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Socio registrado correctamente.')
            return redirect('app_socio:socio_list')
        else:
            messages.error(
                request, 'Por favor corrija los errores del formulario.')
    else:
        form = SocioForm()
    return render(request, 'app_socio/socio_form.html', {'form': form})


def socio_edit(request, pk):
    # Busca al socio que se quiere actualizar, sino existe muestra mensaje de error pero no paraliza el sistema
    socio = get_object_or_404(Socio, pk=pk)
    if request.method == 'POST':
        # Vincula datos nuevos con el socio que se quiere actualizar
        form = SocioForm(request.POST, instance=socio)
        if form.is_valid():
            form.save()  # Hace un UPDATE en la base de datos
            messages.success(request, 'Socio actualizado correctamente.')
            return redirect('app_socio:socio_list')
        else:
            messages.error(
                request, 'Por favor corrija los errores del formulario.')
    else:
        form = SocioForm(instance=socio)
    return render(request, 'app_socio/socio_form.html', {'form': form})


def socio_delete(request, pk):
    socio = get_object_or_404(Socio, pk=pk)
    if request.method == 'POST':
        nombre = str(socio)
        socio.delete()
        messages.success(
            request, f'Socio "{nombre}" eliminado correctamente.')
        return redirect('app_socio:socio_list')
    return render(request, 'app_socio/socio_confirm_delete.html', {'socio': socio})
