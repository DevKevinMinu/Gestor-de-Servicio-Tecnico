from django.db import transaction
from django.utils import timezone

from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

# Importamos nuestros modelos
from .models import ServiceOrder, ServiceOrderHistory

# Importamos nuestro serializer
from .serializers import ServiceOrderSerializer


class ServiceOrderViewSet(viewsets.ModelViewSet):

    # Consultamos las órdenes y sus equipos y clientes relacionados
    # select_related reduce consultas adicionales a PostgreSQL
    queryset = ServiceOrder.objects.select_related(
        'device',
        'device__customer'
    ).prefetch_related('status_history')

    # Indicamos el serializer que utilizará la API
    serializer_class = ServiceOrderSerializer

    # Configuramos filtros, búsquedas y ordenamiento
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    # Filtros exactos disponibles
    filterset_fields = [
        'status',
        'device',
        'device__customer',
    ]

    # Campos que permiten buscar información
    search_fields = [
        'problem_description',
        'diagnosis',
        'repair_description',
        'device__brand',
        'device__model',
        'device__serial_number',
        'device__customer__first_name',
        'device__customer__last_name',
    ]

    # Campos disponibles para ordenar resultados
    ordering_fields = [
        'received_at',
        'updated_at',
        'estimated_cost',
        'final_cost',
    ]

    # Orden predeterminado
    ordering = ['-received_at']

    # Deshabilitamos DELETE para proteger el historial de reparaciones
    # Las órdenes se cancelarán cambiando su estado a CANCELLED
    http_method_names = [
        'get',
        'post',
        'put',
        'patch',
        'head',
        'options',
    ]

    @transaction.atomic
    def perform_create(self, serializer):

        # Guardamos la nueva orden en PostgreSQL
        order = serializer.save()

        # Registramos automáticamente su primer estado
        ServiceOrderHistory.objects.create(
            order=order,
            status=order.status,
            comment='Orden de servicio creada.'
        )

    @transaction.atomic
    def perform_update(self, serializer):

        # Recuperamos el estado anterior antes de actualizar
        old_status = serializer.instance.status

        # Consultamos el nuevo estado enviado en la petición
        new_status = serializer.validated_data.get(
            'status',
            old_status
        )

        # Si la orden cambia a ENTREGADO, registramos la fecha
        if (
            new_status == ServiceOrder.Status.DELIVERED
            and old_status != ServiceOrder.Status.DELIVERED
        ):

            # Guardamos los cambios y la fecha de entrega
            order = serializer.save(
                delivered_at=timezone.now()
            )

        else:

            # Guardamos normalmente los demás cambios
            order = serializer.save()

        # Comparamos los estados para detectar un cambio
        if old_status != new_status:

            # Creamos un evento en el historial
            ServiceOrderHistory.objects.create(
                order=order,
                status=new_status,
                comment='Estado actualizado mediante la API.'
            )