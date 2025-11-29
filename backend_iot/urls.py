from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

# Importamos las vistas que creamos en el paso anterior
from api.views import (
    DepartamentoViewSet, 
    UsuarioViewSet, 
    SensorViewSet, 
    HistorialViewSet, 
    info_view
)

# Importamos las vistas de JWT para el Login (Pauta y PPT S3)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# --- 1. Configuración del Router Automático ---
# Esto genera las URLs como /api/sensores/, /api/usuarios/, etc.
router = routers.DefaultRouter()
router.register(r'departamentos', DepartamentoViewSet)
router.register(r'usuarios', UsuarioViewSet)
router.register(r'sensores', SensorViewSet)
router.register(r'historial', HistorialViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # --- 2. Endpoint Requerido: Info del Proyecto ---
    path('api/info/', info_view, name='api_info'),

    # --- 3. Rutas de la API (CRUDs) ---
    # Incluimos las rutas generadas por el router
    path('api/', include(router.urls)),

    # --- 4. Autenticación JWT (Login) ---
    # POST a /api/login/ con usuario y contraseña devuelve el token
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    
    # POST a /api/login/refresh/ refresca el token si caducó
    path('api/login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]