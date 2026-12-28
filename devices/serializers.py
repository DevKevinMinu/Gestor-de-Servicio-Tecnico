from rest_framework import serializers

# Importamos los modelos necesarios
from .models import Device
from customers.models import Customer


class DeviceSerializer(serializers.ModelSerializer):

    # Permitimos seleccionar únicamente clientes activos.
    # El valor enviado por la API será el ID del cliente.
    customer = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.filter(is_active=True)
    )

    class Meta:

        # Indicamos el modelo que utilizará el serializer
        model = Device

        # Definimos los campos que estarán disponibles en la API
        fields = [
            'id',
            'customer',
            'device_type',
            'brand',
            'model',
            'serial_number',
            'description',
            'is_active',
            'created_at',
            'updated_at',
        ]

        # Estos campos son administrados automáticamente por Django
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def validate_serial_number(self, value):

        # Si el número de serie está vacío, permitimos continuar
        if not value:
            return value

        # Buscamos si otro equipo ya tiene el mismo número de serie
        existing_device = Device.objects.filter(
            serial_number__iexact=value
        )

        # Si estamos actualizando, excluimos el equipo actual
        if self.instance:
            existing_device = existing_device.exclude(
                pk=self.instance.pk
            )

        # Rechazamos el registro si encontramos otro equipo
        if existing_device.exists():
            raise serializers.ValidationError(
                'Ya existe un equipo registrado con este número de serie.'
            )

        # Si no hay duplicados, devolvemos el valor validado
        return value