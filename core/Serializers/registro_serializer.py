from rest_framework import serializers
from ..models import Usuario


class SerializUsuarioRegistro(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = ["id", "nombres", "apellidos", "email", "password"]

    def create(self, validated_data):
        # Usamos el manager para que se cree con set_password automáticamente
        return Usuario.objects.create_user(
            email=validated_data["email"],
            nombres=validated_data["nombres"],
            apellidos=validated_data["apellidos"],
            password=validated_data["password"]
        )
