from django.db import models

# Importamos el modelo Device para relacionar la orden con un equipo
from devices.models import Device


class ServiceOrder(models.Model):

    # Definimos los estados posibles de una orden de servicio
    class Status(models.TextChoices):

        RECEIVED = 'RECEIVED', 'Recibido'

        DIAGNOSING = 'DIAGNOSING', 'En diagnóstico'

        WAITING_APPROVAL = (
            'WAITING_APPROVAL',
            'Esperando aprobación'
        )

        IN_REPAIR = 'IN_REPAIR', 'En reparación'

        READY = 'READY', 'Listo para entregar'

        DELIVERED = 'DELIVERED', 'Entregado'

        CANCELLED = 'CANCELLED', 'Cancelado'

    # Relacionamos la orden con el equipo correspondiente
    # PROTECT evita eliminar un equipo que tenga órdenes registradas
    # related_name permite consultar las órdenes desde el equipo
    device = models.ForeignKey(
        Device,
        on_delete=models.PROTECT,
        related_name='service_orders'
    )

    # Descripción del problema reportado por el cliente
    problem_description = models.TextField()

    # Diagnóstico realizado por el técnico
    diagnosis = models.TextField(blank=True)

    # Descripción del trabajo realizado durante la reparación
    repair_description = models.TextField(blank=True)

    # Costo estimado del servicio
    # DecimalField permite trabajar con valores monetarios
    estimated_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    # Costo final del servicio
    final_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    # Estado actual de la orden
    # Por defecto, toda orden comienza como RECIBIDO
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.RECEIVED
    )

    # Fecha y hora en la que se crea la orden
    received_at = models.DateTimeField(auto_now_add=True)

    # Fecha y hora de entrega del equipo
    # Puede permanecer vacía mientras la orden esté abierta
    delivered_at = models.DateTimeField(
        null=True,
        blank=True
    )

    # Fecha de última modificación
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        # Nombre de la tabla en PostgreSQL
        db_table = 'service_orders'

        # Ordenamos las órdenes más recientes primero
        ordering = ['-received_at']

    def __str__(self):

        # Mostramos el número de orden y el equipo asociado
        return f"Orden #{self.id} - {self.device}"


class ServiceOrderHistory(models.Model):

    # Relacionamos cada registro del historial con una orden
    # CASCADE significa que el historial se elimina si se elimina la orden
    order = models.ForeignKey(
        ServiceOrder,
        on_delete=models.CASCADE,
        related_name='status_history'
    )

    # Estado que se registró en este evento
    # Reutilizamos las opciones de estado de ServiceOrder
    status = models.CharField(
        max_length=20,
        choices=ServiceOrder.Status.choices
    )

    # Observación opcional sobre el cambio de estado
    comment = models.TextField(blank=True)

    # Fecha y hora en que se registró el evento
    changed_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        # Nombre de la tabla en PostgreSQL
        db_table = 'service_order_history'

        # Mostramos primero los eventos más recientes
        ordering = ['-changed_at']

    def __str__(self):

        # Representación legible del registro
        return f"Orden #{self.order_id} - {self.get_status_display()}"