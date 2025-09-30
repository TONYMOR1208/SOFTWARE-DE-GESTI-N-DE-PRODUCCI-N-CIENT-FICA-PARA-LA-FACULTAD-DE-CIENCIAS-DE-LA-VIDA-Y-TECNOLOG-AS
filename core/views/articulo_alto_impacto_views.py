from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import ArticuloAltoImpacto
from ..Serializers.articulo_alto_impacto_serializer import ArticuloAltoImpactoSerializer

class ArticuloAltoImpactoViewSet(viewsets.ModelViewSet):
    queryset = ArticuloAltoImpacto.objects.all()
    serializer_class = ArticuloAltoImpactoSerializer
    permission_classes = [IsAuthenticated]
