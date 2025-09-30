from rest_framework import serializers
from ..models import Autor

class AutorSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.SerializerMethodField()

    class Meta:
        model = Autor
        fields = [
            "id",
            "identificacion",
            "nombre",
            "apellido",
            "correo",
            "nombre_completo",
        ]

    def get_nombre_completo(self, obj):
        return f"{obj.nombre} {obj.apellido}"
