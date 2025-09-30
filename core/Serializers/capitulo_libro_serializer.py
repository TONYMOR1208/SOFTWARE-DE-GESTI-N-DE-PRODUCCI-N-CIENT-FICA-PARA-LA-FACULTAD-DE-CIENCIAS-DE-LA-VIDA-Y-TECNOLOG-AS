from rest_framework import serializers
from ..models import CapituloLibro

class CapituloLibroSerializer(serializers.ModelSerializer):
    # Campo extra legible desde la relación
    publicacion_info = serializers.CharField(source="publicacion.numero", read_only=True)

    class Meta:
        model = CapituloLibro
        fields = [
            'id',
            'publicacion',
            'publicacion_info',
            'nombre_capitulo',
            'nombre_libro',
            'codigo_isbn',
            'editor_compilador',
            'revisor_par_arbitraje',
            'link_capitulo'
        ]
        read_only_fields = ['id', 'publicacion_info']
