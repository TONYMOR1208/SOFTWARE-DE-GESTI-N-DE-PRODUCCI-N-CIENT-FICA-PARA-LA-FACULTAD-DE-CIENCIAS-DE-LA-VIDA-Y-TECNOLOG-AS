from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import Libro
from ..Serializers.libro_serializer import LibroSerializer

class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
    permission_classes = [IsAuthenticated]  # Cambiar a AllowAny si quieres acceso público
