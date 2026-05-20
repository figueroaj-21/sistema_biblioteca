from django.db import models
from app_libro.models import Libro
from app_socio.models import Socio
from datetime import timedelta
from django.utils import timezone

# Modelo Prestamo


class Prestamo(models.Model):
    libro = models.ForeignKey(
        Libro, on_delete=models.CASCADE, verbose_name="Libro")
    socio = models.ForeignKey(
        Socio, on_delete=models.CASCADE, related_name="historial_prestamos", verbose_name="Socio")
    fecha_prestamo = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Prestamo")
    fecha_limite = models.DateTimeField(verbose_name="Fecha Limite de Entrega")
    fecha_entrega = models.DateTimeField(
        null=True, blank=True, verbose_name="Fecha de Entrega")

    # save "atrapa" el momento justo antes de que los datos se guarden en la base de datos para añadir información automática
    def save(self, *args, **kwargs):
        if not self.fecha_limite:  # Verifica si el campo fecha_limite está vacío. Esto evita que se sobrescriba una fecha si el bibliotecario ya puso una manualmente
            # Si no hay fecha, el sistema toma la fecha y hora actual (timezone.now()) y le suma 7 días. Es el plazo de préstamo
            self.fecha_limite = timezone.now() + timedelta(days=7)
        super().save(*args, **kwargs)  # Llama al método de guardado original

    # función de ayuda (helper) para consultar si el préstamo esta vigente
    def es_activo(self):
        # Si no hay una fecha de entrega registrada, significa que el socio todavía tiene el libro.
        return self.fecha_entrega is None
    

    def __str__(self):
        return f"{self.socio.nombre_socio} - {self.libro.titulo}"

    # configura como se nombra al modelo en el panel de administración de Django.
    class Meta:
        verbose_name = "Préstamo"
        verbose_name_plural = "Préstamos"
