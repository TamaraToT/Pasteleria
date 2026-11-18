from django.contrib import admin
from django.utils.html import format_html
from .models import Linea, Producto, Encargo


@admin.register(Linea)
class LineaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    search_fields = ('nombre',)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre',
        'linea',
        'mostrar_fotografia',
        'mostrar_precio',
        'porciones',
        'apto_celiacos',
        'stock',
        'disponible'
    )

    list_filter = ('linea', 'apto_celiacos', 'disponible')
    search_fields = ('nombre',)

    @admin.display(description='Fotografía')
    def mostrar_fotografia(self, obj):
        if obj.fotografia:
            return format_html(
                '<img src="{}" width="100" height="100" style="object-fit: cover;" />',
                obj.fotografia.url
            )
        return 'Sin fotografía'

    @admin.display(description='Precio')
    def mostrar_precio(self, obj):
        return f"${obj.precio:,}".replace(",", ".")


@admin.register(Encargo)
class EncargoAdmin(admin.ModelAdmin):
    list_display = (
        'codigo',
        'producto',
        'nombre_cliente',
        'cantidad',
        'fecha_retiro'
    )

    list_filter = ('producto', 'fecha_retiro')
    search_fields = ('nombre_cliente', 'correo')
