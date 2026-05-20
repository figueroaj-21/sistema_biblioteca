from django import forms
from .models import Libro


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = '__all__'
        widgets = {
            'anio_publicacion': forms.NumberInput(attrs={  # para añadir atributos de HTML a las etiquetas
                'placeholder': 'Ej: 1987',
                'min': 1450,
                'max': 2026
            }),
        }
        help_texts = {
            'autor': 'Para múltiples autores, separar con comas. Ejemplo: "Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides"',
            'anio_publicacion': 'Ingrese solo el año de publicación. Ejemplo: 1999',
            'isbn': 'Código único de 10 o 13 dígitos',
            'copias_disponibles': 'Número de ejemplares disponibles para préstamo',
        }
        error_messages = {
            'isbn': {
                'unique': 'Ya existe un libro con este ISBN.',
            },
            'copias_disponibles': {
                'min_value': 'No puede tener copias negativas.',
            },
        }
