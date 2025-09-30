from rest_framework import serializers
from ..models import PublicacionAutor

class PublicacionAutorSerializer(serializers.ModelSerializer):
    # Campos extra legibles
    publicacion_info = serializers.CharField(source="publicacion.numero", read_only=True)
    autor_nombre = serializers.CharField(source="autor.nombre", read_only=True)
    autor_apellido = serializers.CharField(source="autor.apellido", read_only=True)

    class Meta:
        model = PublicacionAutor
        fields = [
            "id",
            "publicacion",
            "publicacion_info",
            "autor",
            "autor_nombre",
            "autor_apellido",
            "tipo_participacion",
        ]
