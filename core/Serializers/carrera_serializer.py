from rest_framework import serializers
from ..models import Carrera

class CarreraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Carrera
        fields = ['id', 'nombre']  # Incluye id y nombre
        read_only_fields = ['id']
