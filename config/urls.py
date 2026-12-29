
from django.contrib import admin
from django.urls import path, include

# Importamos el router de Django REST Framework
from rest_framework.routers import DefaultRouter

# Importamos los ViewSets de nuestros módulos
from customers.views import CustomerViewSet
from devices.views import DeviceViewSet


# Creamos un router central para nuestra API
router = DefaultRouter()

# Registramos el módulo de clientes
router.register(
    r'customers',
    CustomerViewSet,
    basename='customer'
)

# Registramos el módulo de equipos
router.register(
    r'devices',
    DeviceViewSet,
    basename='device'
)


urlpatterns = [

    # Panel administrativo de Django
    path('admin/', admin.site.urls),

    # Centralizamos todos los endpoints bajo /api/
    path('api/', include(router.urls)),
]
