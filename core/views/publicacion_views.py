from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import Publicacion
from ..Serializers.publicacion_serializer import PublicacionSerializer

class PublicacionViewSet(viewsets.ModelViewSet):
    queryset = Publicacion.objects.all()
    serializer_class = PublicacionSerializer
    permission_classes = [IsAuthenticated]
