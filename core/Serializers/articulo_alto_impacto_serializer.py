from rest_framework import serializers
from ..models import ArticuloAltoImpacto

class ArticuloAltoImpactoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArticuloAltoImpacto
        fields = "__all__"
