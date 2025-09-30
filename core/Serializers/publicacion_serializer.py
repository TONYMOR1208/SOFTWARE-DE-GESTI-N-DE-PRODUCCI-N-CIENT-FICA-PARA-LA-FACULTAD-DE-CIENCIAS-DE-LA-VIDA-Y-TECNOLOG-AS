from rest_framework import serializers
from ..models import Publicacion, TipoPublicacion, Carrera

class PublicacionSerializer(serializers.ModelSerializer):
    # Mostrar nombre en lugar de solo el ID
    id_tipo_nombre = serializers.CharField(source="id_tipo.nombre", read_only=True)
    carrera_nombre = serializers.CharField(source="id_carrera.nombre", read_only=True)

    class Meta:
        model = Publicacion
        fields = [
            "id",
            "id_tipo",
            "id_tipo_nombre",
            "numero",
            "facultad",
            "proyecto",
            "fecha_publicacion",
            "area_conocimiento",
            "subarea_conocimiento",
            "subarea_especifica",
            "extension",
            "id_carrera",
            "carrera_nombre",
        ]
