from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated  # o AllowAny si quieres público
from ..models import Carrera
from ..Serializers.carrera_serializer import CarreraSerializer
class CarreraViewSet(viewsets.ModelViewSet):
    queryset = Carrera.objects.all()
    serializer_class = CarreraSerializer
    permission_classes = [IsAuthenticated]  # Cambiar a AllowAny si no quieres autenticación
