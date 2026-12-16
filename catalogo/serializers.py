
from rest_framework import serializers
from django.utils import timezone
from django.db import transaction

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

    def validate_fecha_retiro(self, fecha):
        if fecha < timezone.localdate():
            raise serializers.ValidationError(
                'La fecha de retiro no puede ser anterior a hoy.'
            )

        return fecha

    def validate_cantidad(self, cantidad):
        if cantidad < 1 or cantidad > 3:
            raise serializers.ValidationError(
                'La cantidad debe estar entre 1 y 3.'
            )

        return cantidad

    def validate(self, attrs):
        producto = attrs.get('producto')

        if producto and not producto.disponible:
            raise serializers.ValidationError({
                'producto': 'Este producto no está disponible.'
            })

        if producto and attrs.get('cantidad', 0) > producto.stock:
            raise serializers.ValidationError({
                'cantidad': f'Solo quedan {producto.stock} unidades disponibles.'
            })

        return attrs

    def create(self, validated_data):
        usuario = self.context['request'].user

        with transaction.atomic():
            producto = Producto.objects.select_for_update().get(
                pk=validated_data['producto'].pk
            )

            cantidad = validated_data['cantidad']

            if not producto.disponible:
                raise serializers.ValidationError({
                    'producto': 'Este producto no está disponible.'
                })

            if cantidad > producto.stock:
                raise serializers.ValidationError({
                    'cantidad': f'Solo quedan {producto.stock} unidades disponibles.'
                })

            producto.stock -= cantidad
            producto.save(update_fields=['stock'])

            encargo = Encargo.objects.create(
                usuario=usuario,
                producto=producto,
                nombre_cliente=usuario.first_name or usuario.username,
                correo=usuario.email,
                fecha_retiro=validated_data['fecha_retiro'],
                cantidad=cantidad
            )

        return encargo

class ProductoActualizarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['precio', 'stock', 'disponible']