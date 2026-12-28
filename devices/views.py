from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

# Importamos nuestro modelo y serializer
from .models import Device
from .serializers import DeviceSerializer


class DeviceViewSet(viewsets.ModelViewSet):

    # Consultamos únicamente los equipos que estén activos
    queryset = Device.objects.filter(
        is_active=True
    ).select_related('customer')

    # Indicamos qué serializer utilizará nuestra API
    serializer_class = DeviceSerializer

    # Configuramos los sistemas de filtrado, búsqueda y ordenamiento
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    # Campos que permiten filtrar resultados exactos
    filterset_fields = [
        'device_type',
        'brand',
        'customer',
    ]

    # Campos que permiten realizar búsquedas parciales
    search_fields = [
        'brand',
        'model',
        'serial_number',
        'customer__first_name',
        'customer__last_name',
        'customer__document_number',
    ]

    # Campos permitidos para ordenar los resultados
    ordering_fields = [
        'brand',
        'model',
        'created_at',
    ]

    # Orden predeterminado: equipos más recientes primero
    ordering = ['-created_at']

    def perform_destroy(self, instance):

        # No eliminamos físicamente el equipo de PostgreSQL
        # Simplemente lo marcamos como inactivo
        instance.is_active = False

        # Guardamos únicamente los campos modificados
        instance.save(
            update_fields=['is_active', 'updated_at']
        )