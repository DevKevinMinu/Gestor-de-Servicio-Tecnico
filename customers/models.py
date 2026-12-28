from django.db import models


class Customer(models.Model):

    class DocumentType(models.TextChoices):
        CC = 'CC', 'Cédula de ciudadanía'
        CE = 'CE', 'Cédula de extranjería'
        NIT = 'NIT', 'NIT'
        PASSPORT = 'PASSPORT', 'Pasaporte'

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    document_type = models.CharField(
        max_length=10,
        choices=DocumentType.choices
    )

    document_number = models.CharField(max_length=30)

    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'customers'
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['document_type', 'document_number'],
                name='unique_customer_document'
            )
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.document_number}"