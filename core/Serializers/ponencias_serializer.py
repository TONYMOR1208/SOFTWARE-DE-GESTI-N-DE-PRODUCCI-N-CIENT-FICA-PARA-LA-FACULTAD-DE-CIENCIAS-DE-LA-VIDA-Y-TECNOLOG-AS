from rest_framework import serializers
from ..models import Ponencia, PublicacionAutor, Autor, Publicacion

class PublicacionAutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = PublicacionAutor
        fields = ["autor", "tipo_participacion"]

class PonenciaSerializer(serializers.ModelSerializer):
    participaciones = PublicacionAutorSerializer(many=True, write_only=True)

    class Meta:
        model = Ponencia
        fields = [
            "publicacion",
            "nombre_evento",
            "nombre_ponencia",
            "codigo_issn_isbn",
            "pais",
            "ciudad",
            "participaciones",
        ]

    def create(self, validated_data):
        participaciones_data = validated_data.pop("participaciones", [])
        ponencia = Ponencia.objects.create(**validated_data)
        
        # Crear las relaciones con autores
        for participacion in participaciones_data:
            PublicacionAutor.objects.create(
                publicacion=validated_data["publicacion"],
                autor=participacion["autor"],
                tipo_participacion=participacion["tipo_participacion"]
            )
        return ponencia
