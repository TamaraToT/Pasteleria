
from rest_framework import serializers
from .models import Linea, Producto, Encargo


class LineaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Linea
        fields = '__all__'


class ProductoSerializer(serializers.ModelSerializer):
    linea_nombre = serializers.CharField(
        source='linea.nombre',
        read_only=True
    )

    class Meta:
        model = Producto
        fields = '__all__'


class EncargoSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(
        source='producto.nombre',
        read_only=True
    )

    class Meta:
        model = Encargo
        fields = [
            'id',
            'producto',
            'producto_nombre',
            'nombre_cliente',
            'correo',
            'fecha_retiro',
            'cantidad',
            'fecha_encargo',
            'codigo',
        ]
        read_only_fields = [
            'id',
            'nombre_cliente',
            'correo',
            'fecha_encargo',
            'codigo',
        ]
