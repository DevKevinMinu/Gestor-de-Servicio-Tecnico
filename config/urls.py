from django.contrib import admin
from django.urls import path, include


urlpatterns = [

    # Ruta del administrador de Django
    path('admin/', admin.site.urls),

    # Rutas del módulo de clientes
    path('api/', include('customers.urls')),

    # Rutas del módulo de equipos
    path('api/', include('devices.urls')),
]