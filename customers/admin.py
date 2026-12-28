from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'document_type',
        'document_number',
        'phone',
        'is_active',
    )

    search_fields = (
        'first_name',
        'last_name',
        'document_number',
        'phone',
    )

    list_filter = (
        'document_type',
        'is_active',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )