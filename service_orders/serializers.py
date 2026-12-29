from rest_framework import serializers

# Importamos los modelos de órdenes
from .models import ServiceOrder, ServiceOrderHistory

# Importamos Device para validar el equipo relacionado
from devices.models import Device


class ServiceOrderHistorySerializer(serializers.ModelSerializer):

    class Meta:

        # Modelo que representa el historial
        model = ServiceOrderHistory

        # Información que devolveremos en el historial
        fields = [
            'id',
            'status',
            'comment',
            'changed_at',
        ]

        # El identificador y la fecha se generan automáticamente
        read_only_fields = [
            'id',
            'changed_at',
        ]


class ServiceOrderSerializer(serializers.ModelSerializer):

    # Mostramos el historial completo dentro de cada orden
    # Es de solo lectura: los eventos se crean desde la lógica del ViewSet
    status_history = ServiceOrderHistorySerializer(
        many=True,
        read_only=True
    )

    # Permitimos seleccionar un equipo existente y activo
    device = serializers.PrimaryKeyRelatedField(
        queryset=Device.objects.filter(is_active=True)
    )

    class Meta:

        # Modelo principal de nuestro serializer
        model = ServiceOrder

        # Campos disponibles en la API
        fields = [
            'id',
            'device',
            'problem_description',
            'diagnosis',
            'repair_description',
            'estimated_cost',
            'final_cost',
            'status',
            'received_at',
            'delivered_at',
            'updated_at',
            'status_history',
        ]

        # Campos que administra automáticamente Django
        read_only_fields = [
            'id',
            'received_at',
            'updated_at',
            'delivered_at',
            'status_history',
        ]

    def validate_estimated_cost(self, value):

        # El costo estimado no puede ser negativo
        if value is not None and value < 0:
            raise serializers.ValidationError(
                'El costo estimado no puede ser negativo.'
            )

        return value

    def validate_final_cost(self, value):

        # El costo final tampoco puede ser negativo
        if value is not None and value < 0:
            raise serializers.ValidationError(
                'El costo final no puede ser negativo.'
            )

        return value