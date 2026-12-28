from rest_framework import serializers
from .models import Customer


class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        # Indicamos que este serializer trabaja con el modelo Customer
        model = Customer

        # Campos que estarán disponibles en nuestra API
        fields = [
            'id',
            'first_name',
            'last_name',
            'document_type',
            'document_number',
            'phone',
            'email',
            'address',
            'is_active',
            'created_at',
            'updated_at',
        ]

        # Estos campos los administra automáticamente Django
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def validate(self, attrs):
        # Obtenemos los valores enviados o, si es una actualización
        # parcial, conservamos los valores que ya tiene el cliente.
        document_type = attrs.get(
            'document_type',
            getattr(self.instance, 'document_type', None)
        )

        document_number = attrs.get(
            'document_number',
            getattr(self.instance, 'document_number', None)
        )

        # Buscamos si ya existe un cliente con el mismo documento
        existing_customer = Customer.objects.filter(
            document_type=document_type,
            document_number=document_number
        )

        # En una actualización excluimos al propio cliente
        # para permitir que conserve su documento actual.
        if self.instance:
            existing_customer = existing_customer.exclude(
                pk=self.instance.pk
            )

        # Si encontramos otro cliente, rechazamos la operación
        if existing_customer.exists():
            raise serializers.ValidationError({
                'document_number': (
                    'Ya existe un cliente registrado con este documento.'
                )
            })

        # Si no hay duplicados, devolvemos los datos validados
        return attrs