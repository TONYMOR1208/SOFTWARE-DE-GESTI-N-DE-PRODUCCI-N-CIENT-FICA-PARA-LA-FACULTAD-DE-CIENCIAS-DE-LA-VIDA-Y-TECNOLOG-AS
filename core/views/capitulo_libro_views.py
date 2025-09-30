from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import CapituloLibro
from ..Serializers.capitulo_libro_serializer import CapituloLibroSerializer

class CapituloLibroViewSet(viewsets.ModelViewSet):
    queryset = CapituloLibro.objects.all()
    serializer_class = CapituloLibroSerializer
    permission_classes = [IsAuthenticated]  # Cambiar a AllowAny si quieres acceso público
