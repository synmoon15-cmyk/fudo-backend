from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from menu.views import CategoriaViewSet, PlatoViewSet, RestauranteView

router = DefaultRouter()
router.register('categorias', CategoriaViewSet, basename='categoria')
router.register('platos', PlatoViewSet, basename='plato')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/restaurante/', RestauranteView.as_view(), name='restaurante'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include(router.urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)