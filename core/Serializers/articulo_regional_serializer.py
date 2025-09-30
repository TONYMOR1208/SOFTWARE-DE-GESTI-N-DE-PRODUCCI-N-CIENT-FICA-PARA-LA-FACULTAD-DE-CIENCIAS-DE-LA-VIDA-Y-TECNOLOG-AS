from rest_framework import serializers
from ..models import ArticuloRegional

class ArticuloRegionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArticuloRegional
        fields = "__all__"
