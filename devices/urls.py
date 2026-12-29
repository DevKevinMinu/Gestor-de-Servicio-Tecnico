from rest_framework.routers import DefaultRouter

# Importamos nuestro ViewSet
from .views import DeviceViewSet


# Creamos el enrutador automático de Django REST Framework
router = DefaultRouter()

# Registramos el ViewSet y definimos el prefijo de nuestra API
router.register(
    r'devices',
    DeviceViewSet,
    basename='device'
)

# Generamos las rutas automáticamente
urlpatterns = router.urls