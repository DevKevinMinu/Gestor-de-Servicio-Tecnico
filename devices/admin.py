from django.contrib import admin

# Importamos nuestro modelo Device
from .models import Device


# Registramos el modelo en el administrador de Django
@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):

    # Columnas que aparecerán en el listado
    list_display = (
        'id',
        'customer',
        'device_type',
        'brand',
        'model',
        'serial_number',
        'is_active',
    )

    # Campos por los que podremos buscar equipos
    search_fields = (
        'brand',
        'model',
        'serial_number',
        'customer__first_name',
        'customer__last_name',
    )

    # Filtros disponibles en el panel administrativo
    list_filter = (
        'device_type',
        'is_active',
        'brand',
    )

    # Campos que no podrán modificarse manualmente
    readonly_fields = (
        'created_at',
        'updated_at',
    )