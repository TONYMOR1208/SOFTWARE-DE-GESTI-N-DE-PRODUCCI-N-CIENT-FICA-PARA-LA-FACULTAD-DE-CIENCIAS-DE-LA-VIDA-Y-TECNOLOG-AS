from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import Ponencia
from ..Serializers.ponencias_serializer import PonenciaSerializer

class PonenciaViewSet(viewsets.ModelViewSet):
    queryset = Ponencia.objects.all()
    serializer_class = PonenciaSerializer
    permission_classes = [IsAuthenticated]
