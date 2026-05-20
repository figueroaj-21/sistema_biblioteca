from django import forms
from .models import Prestamo
from app_libro.models import Libro
from app_socio.models import Socio


class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = ['libro', 'socio']
        help_texts = {
            'libro': 'Seleccione el libro a prestar. Solo se muestran libros disponibles.',
            'socio': 'Seleccione el socio que recibe el préstamo.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # self.fields['libro']: Accede específicamente al campo llamado libro dentro del formulario.
        # .queryset: Es la lista de opciones que aparecerán en el menú desplegable (select) del formulario.
        # Libro.objects.filter(...): Le ordena a Django buscar en la base de datos solo los libros que cumplan
        # una condición -> copias_disponibles__gt=0:
        # copias_disponibles es el nombre del campo en el modelo.
        # __gt significa "Greater Than" (Mayor que).
        # Resultado -> Solo muestra los libros donde la cantidad de copias sea mayor a cero
        self.fields['libro'].queryset = Libro.objects.filter(
            copias_disponibles__gt=0)
        # Muestra socios activos (ordenados)
        self.fields['socio'].queryset = Socio.objects.all().order_by(
            'apellido_socio', 'nombre_socio')

    # def clean(self):
    # Es un método especial de Django que se ejecuta automáticamente para comprobar si los datos enviados son válidos.
    # cleaned_data = super().clean()
    # Llama a la validación básica de Django (revisar que los números sean números, que los campos obligatorios
    # no estén vacíos, etc.) y guarda esos datos ya "limpios" en un diccionario.
    # libro = cleaned_data.get('libro') y socio = cleaned_data.get('socio')
    # Extrae los objetos específicos que el usuario seleccionó en el formulario.
    # Se usa .get() por seguridad: si el campo está vacío, no hará que el programa "explote", sino que devolverá
    # un valor nulo.
    # return cleaned_data
    # Crucial: Devuelve el diccionario de datos. Si no lo devuelves, Django pensará que el formulario está vacío y no guardará nada.

    def clean(self):
        cleaned_data = super().clean()
        libro = cleaned_data.get('libro')
        socio = cleaned_data.get('socio')

        if libro and libro.copias_disponibles <= 0:
            raise forms.ValidationError(
                f'No hay copias disponibles de "{libro.titulo}".'
            )

        # Validación pendiente (comentada por ahora)
        # if socio and Prestamo.objects.filter(socio=socio, fecha_devolucion_real__isnull=True).exists():
        #     raise forms.ValidationError(
        #         f'El socio {socio.nombre_socio} {socio.apellido_socio} ya tiene un préstamo activo.'
        #     )

        return cleaned_data
