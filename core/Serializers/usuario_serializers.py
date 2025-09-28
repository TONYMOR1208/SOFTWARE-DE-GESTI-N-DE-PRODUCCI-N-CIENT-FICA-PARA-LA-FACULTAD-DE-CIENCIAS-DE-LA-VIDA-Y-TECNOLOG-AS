from rest_framework import serializers
from ..models import Usuario


# ===============================
# Serializador para Visualización de Usuario
# ===============================
class SerializUsuario(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'nombres', 'apellidos', 'email']




