from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

from .models import Customer
from .serializers import CustomerSerializer


class CustomerViewSet(viewsets.ModelViewSet):

    queryset = Customer.objects.filter(is_active=True)

    serializer_class = CustomerSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        'document_type',
    ]

    search_fields = [
        'first_name',
        'last_name',
        'document_number',
        'phone',
        'email',
    ]

    ordering_fields = [
        'first_name',
        'created_at',
    ]

    ordering = ['-created_at']

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=['is_active', 'updated_at'])