from django.db import models


class CategoriaMenu(models.Model):
    nombre = models.CharField(max_length=100)
    icono = models.CharField(max_length=10, blank=True)
    orden = models.PositiveIntegerField(default=0)
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return self.nombre


class Plato(models.Model):
    categoria = models.ForeignKey(
        CategoriaMenu,
        on_delete=models.CASCADE,
        related_name='platos',
    )
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to='platos/', blank=True, null=True)
    disponible = models.BooleanField(default=True)
    es_vegano = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'


class InfoRestaurante(models.Model):
    nombre_fantasia = models.CharField(max_length=150)
    direccion = models.CharField(max_length=255)
    telefono_reservas = models.CharField(max_length=30)
    horario_atencion = models.CharField(max_length=150)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    abierto_ahora = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_fantasia