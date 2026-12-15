from django.contrib import admin

from .models import CategoriaMenu, InfoRestaurante, Plato


@admin.register(CategoriaMenu)
class CategoriaMenuAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'icono', 'orden', 'activa')


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'precio', 'categoria', 'disponible')


@admin.register(InfoRestaurante)
class InfoRestauranteAdmin(admin.ModelAdmin):
    list_display = ('nombre_fantasia', 'horario_atencion', 'abierto_ahora')