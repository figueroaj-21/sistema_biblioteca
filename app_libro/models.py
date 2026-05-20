from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import date

# Modelo libro


class Libro(models.Model):
    titulo = models.CharField(max_length=100, verbose_name="Título")
    autor = models.CharField(max_length=300, verbose_name="Autor(es)",
                             help_text="Para múltiples autores, separar con comas. Ejemplo: 'Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides'")
    isbn = models.CharField(max_length=100, verbose_name="ISBN", unique=True)
    anio_publicacion = models.PositiveSmallIntegerField(
        verbose_name="Año de Publicación",
        validators=[
            MinValueValidator(
                1450, message="El año debe ser mayor o igual a 1450 (invención de la imprenta)"),
            MaxValueValidator(
                date.today().year, message=f"El año no puede ser mayor a {date.today().year}")
        ],
        help_text="Ingrese solo el año. Ejemplo: 1987"
    )
    copias_disponibles = models.PositiveIntegerField(
        default=1, verbose_name="Copias Disponibles")

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
