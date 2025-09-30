from rest_framework import serializers
from ..models import Libro

class LibroSerializer(serializers.ModelSerializer):
    # Campo extra legible desde la relación
    publicacion_info = serializers.CharField(source="publicacion.numero", read_only=True)

    class Meta:
        model = Libro
        fields = [
            'id',
            'publicacion',
            'publicacion_info',
            'nombre_libro',
            'codigo_isbn',
            'editorial_compilador',
            'revisor_par_arbitraje',
            'link_libro'
        ]
        read_only_fields = ['id', 'publicacion_info']
