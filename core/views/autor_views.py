from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import Autor
from ..Serializers.autor_serializer import AutorSerializer

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
    permission_classes = [IsAuthenticated]
