from django.contrib import admin

# Importamos nuestro modelo de órdenes
from .models import ServiceOrder


# Registramos ServiceOrder en Django Admin
@admin.register(ServiceOrder)
class ServiceOrderAdmin(admin.ModelAdmin):

    # Columnas que aparecerán en el listado
    list_display = (
        'id',
        'device',
        'status',
        'estimated_cost',
        'final_cost',
        'received_at',
        'delivered_at',
    )

    # Campos que permitirán buscar órdenes
    list_filter = (
        'status',
        'received_at',
    )

    # Campos disponibles para búsqueda
    search_fields = (
        'device__brand',
        'device__model',
        'device__serial_number',
        'device__customer__first_name',
        'device__customer__last_name',
        'device__customer__document_number',
    )

    # Campos que no deben modificarse manualmente
    readonly_fields = (
        'received_at',
        'updated_at',
    )