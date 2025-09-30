from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import Articulo
from ..Serializers.articulo_serializer import ArticuloSerializer

class ArticuloViewSet(viewsets.ModelViewSet):
    queryset = Articulo.objects.all()
    serializer_class = ArticuloSerializer
    permission_classes = [IsAuthenticated]  # Cambiar a AllowAny si quieres acceso público
