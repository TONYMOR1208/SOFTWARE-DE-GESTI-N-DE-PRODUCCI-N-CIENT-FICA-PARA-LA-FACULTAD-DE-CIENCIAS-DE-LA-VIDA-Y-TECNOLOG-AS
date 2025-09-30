from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import PublicacionAutor
from ..Serializers.publicacion_autor_serializer import PublicacionAutorSerializer

class PublicacionAutorViewSet(viewsets.ModelViewSet):
    queryset = PublicacionAutor.objects.all()
    serializer_class = PublicacionAutorSerializer
    permission_classes = [IsAuthenticated]
