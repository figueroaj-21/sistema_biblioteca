from django import forms
from .models import Socio


class SocioForm(forms.ModelForm):
    class Meta:
        model = Socio
        fields = ['cedula_socio', 'nombre_socio',
                  'apellido_socio', 'email_socio', 'telefono_socio']
        help_texts = {
            'cedula_socio': 'Número de cédula sin puntos ni espacios. Ejemplo: 12345678',
            'email_socio': 'Correo electrónico válido. Será único en el sistema.',
            'telefono_socio': 'Incluir código de área si es necesario.',
        }
        error_messages = {
            'cedula_socio': {
                'unique': 'Ya existe un socio con esta cédula.',
            },
            'email_socio': {
                'unique': 'Ya existe un socio con este correo electrónico.',
            },
        }
