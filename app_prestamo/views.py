# loans/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Prestamo
from .forms import PrestamoForm
from app_libro.models import Libro

def prestamo_list(request):
    # Separar préstamos activos y devueltos
    prestamos_activos = Prestamo.objects.filter(fecha_entrega__isnull=True)
    prestamos_devueltos = Prestamo.objects.filter(fecha_entrega__isnull=False)
    
    context = {
        'prestamos_activos': prestamos_activos,
        'prestamos_devueltos': prestamos_devueltos,
    }
    return render(request, 'app_prestamo/prestamo_list.html', context)

def prestamo_create(request):
    if request.method == 'POST':
        form = PrestamoForm(request.POST)
        if form.is_valid():
            libro = form.cleaned_data['libro']
            socio = form.cleaned_data['socio']
            
            # Validar que el socio no tenga un préstamo activo (opcional, pero recomendado)
            prestamo_activo = Prestamo.objects.filter(
                socio=socio, 
                fecha_entrega__isnull=True
            ).exists()
            
            if prestamo_activo:
                messages.error(request, f'❌ El socio {socio.nombre_socio} {socio.apellido_socio} ya tiene un préstamo activo.')
                return render(request, 'app_prestamo/prestamo_form.html', {'form': form})
            
            # Validar copias disponibles
            if libro.copias_disponibles <= 0:
                messages.error(request, f'❌ No hay copias disponibles de "{libro.titulo}".')
                return render(request, 'app_prestamo/prestamo_form.html', {'form': form})
            
            prestamo = Prestamo(
                libro=libro,
                socio=socio
            )
            prestamo.save()
            
            libro.copias_disponibles -= 1
            libro.save()
            
            messages.success(
                request,
                f'✅ Préstamo registrado.\n'
                f'📖 Libro: {libro.titulo}\n'
                f'👤 Socio: {socio.nombre_socio} {socio.apellido_socio}\n'
                f'📅 Devolver antes del: {prestamo.fecha_limite.strftime("%d/%m/%Y %H:%M")}'
            )
            return redirect('app_prestamo:prestamo_list')
        else:
            messages.error(request, '❌ Por favor corrija los errores del formulario.')
    else:
        form = PrestamoForm()
    
    return render(request, 'app_prestamo/prestamo_form.html', {'form': form})

def prestamo_return(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)
    
    # 🔥 VALIDACIÓN CRÍTICA: Ya fue devuelto?
    if prestamo.fecha_entrega is not None:
        messages.warning(request, '⚠️ Este préstamo ya fue devuelto anteriormente.')
        return redirect('prestamo_list')
    
    # Registrar devolución
    prestamo.fecha_entrega = timezone.now()
    prestamo.save()
    
    # Aumentar copias disponibles
    libro = prestamo.libro
    libro.copias_disponibles += 1
    libro.save()
    
    messages.success(
        request,
        f'✅ Devolución registrada.\n'
        f'📖 Libro: {libro.titulo}\n'
        f'👤 Socio: {prestamo.socio.nombre_socio} {prestamo.socio.apellido_socio}'
    )
    
    return redirect('app_prestamo:prestamo_list')
