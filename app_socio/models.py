from django.db import models

# Modelo Socio


class Socio(models.Model):
    cedula_socio = models.CharField(
        max_length=20, unique=True, verbose_name="Cédula")
    nombre_socio = models.CharField(
        max_length=100, verbose_name="Nombre del Socio")
    apellido_socio = models.CharField(
        max_length=100, verbose_name="Apellido del Socio")
    email_socio = models.EmailField(unique=True, verbose_name="Email")
    telefono_socio = models.CharField(max_length=20, verbose_name="Teléfono")
    fecha_registro = models.DateField(
        auto_now_add=True, verbose_name="Socio desde")

    def __str__(self):
        return f"{self.nombre_socio} {self.apellido_socio}"

    class Meta:
        verbose_name = "Socio"
        verbose_name_plural = "Socios"
