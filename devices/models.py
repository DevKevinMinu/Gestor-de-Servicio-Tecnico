from django.db import models

# Importamos el modelo Customer para establecer la relación
from customers.models import Customer


class Device(models.Model):

    # Definimos los tipos de equipos que puede recibir Minusoft
    class DeviceType(models.TextChoices):
        DESKTOP = 'DESKTOP', 'Computador de escritorio'
        LAPTOP = 'LAPTOP', 'Portátil'
        CONSOLE = 'CONSOLE', 'Consola'
        ALL_IN_ONE = 'ALL_IN_ONE', 'Todo en uno'
        OTHER = 'OTHER', 'Otro'

    # Relacionamos cada equipo con un cliente
    # PROTECT evita eliminar un cliente que tenga equipos registrados
    # related_name permite consultar los equipos desde un cliente
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name='devices'
    )

    # Tipo de equipo, limitado a las opciones definidas anteriormente
    device_type = models.CharField(
        max_length=20,
        choices=DeviceType.choices
    )

    # Marca comercial del equipo
    brand = models.CharField(max_length=100)

    # Modelo específico del equipo
    model = models.CharField(max_length=100)

    # Número de serie, opcional porque algunos equipos no lo tienen
    serial_number = models.CharField(
        max_length=100,
        blank=True
    )

    # Descripción adicional: características, accesorios o condiciones
    description = models.TextField(blank=True)

    # Permite desactivar un equipo sin eliminar su historial
    is_active = models.BooleanField(default=True)

    # Fecha automática de creación del registro
    created_at = models.DateTimeField(auto_now_add=True)

    # Fecha que se actualiza cuando modificamos el registro
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Nombre de la tabla en PostgreSQL
        db_table = 'devices'

        # Ordenamos los equipos del más reciente al más antiguo
        ordering = ['-created_at']

    def __str__(self):
        # Representación legible del equipo en Django Admin
        return f"{self.brand} {self.model} - {self.customer}"