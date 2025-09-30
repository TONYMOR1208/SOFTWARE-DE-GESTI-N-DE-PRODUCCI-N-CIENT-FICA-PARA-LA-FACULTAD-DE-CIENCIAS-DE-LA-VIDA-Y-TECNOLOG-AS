from rest_framework import serializers
from ..models import Articulo

class ArticuloSerializer(serializers.ModelSerializer):
    # Campo extra legible desde la relación
    publicacion_info = serializers.CharField(source="publicacion.numero", read_only=True)

    class Meta:
        model = Articulo
        fields = [
            'id',
            'publicacion',
            'publicacion_info',
            'nombre_articulo',
            'base_datos_indexada',
            'codigo_doi',
            'codigo_issn',
            'nombre_revista',
            'numero_revista',
            'link_publicacion'
        ]
        read_only_fields = ['id', 'publicacion_info']
