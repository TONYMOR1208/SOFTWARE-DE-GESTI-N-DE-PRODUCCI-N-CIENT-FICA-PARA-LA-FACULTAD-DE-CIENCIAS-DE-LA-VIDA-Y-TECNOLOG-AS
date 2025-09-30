from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import ArticuloRegional
from ..Serializers.articulo_regional_serializer import ArticuloRegionalSerializer

class ArticuloRegionalViewSet(viewsets.ModelViewSet):
    queryset = ArticuloRegional.objects.all()
    serializer_class = ArticuloRegionalSerializer
    permission_classes = [IsAuthenticated]
