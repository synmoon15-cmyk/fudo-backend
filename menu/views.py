from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CategoriaMenu, InfoRestaurante, Plato
from .serializers import (
    CategoriaMenuSerializer,
    InfoRestauranteSerializer,
    PlatoSerializer,
)


class CategoriaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CategoriaMenu.objects.filter(activa=True)
    serializer_class = CategoriaMenuSerializer


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.select_related('categoria').order_by('id')
    serializer_class = PlatoSerializer


class RestauranteView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        info = InfoRestaurante.objects.first()
        if info is None:
            return Response(
                {'detail': 'Aún no hay información del restaurante.'},
                status=404,
            )
        serializer = InfoRestauranteSerializer(
            info, context={'request': request}
        )
        return Response(serializer.data)