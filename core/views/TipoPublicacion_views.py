from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import TipoPublicacion
from ..Serializers.TipoPublicacion_serializer import TipoPublicacionSerializer

class TipoPublicacionViewSet(viewsets.ModelViewSet):
    queryset = TipoPublicacion.objects.all()
    serializer_class = TipoPublicacionSerializer
    permission_classes = [IsAuthenticated]
