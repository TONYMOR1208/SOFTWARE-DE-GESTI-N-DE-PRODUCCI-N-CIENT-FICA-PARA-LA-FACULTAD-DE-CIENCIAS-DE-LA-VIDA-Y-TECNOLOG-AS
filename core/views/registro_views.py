from rest_framework import generics, status
from rest_framework.response import Response
from ..models import Usuario
from ..Serializers.registro_serializer import SerializUsuarioRegistro


class ViewUsuarioRegistro(generics.CreateAPIView):
    queryset = Usuario.objects.all()
    serializer_class = SerializUsuarioRegistro

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        usuario = serializer.save()

        return Response(
            {
                "mensaje": "Usuario registrado exitosamente",
                "usuario": {
                    "id": usuario.id,
                    "nombres": usuario.nombres,
                    "apellidos": usuario.apellidos,
                    "email": usuario.email,
                },
            },
            status=status.HTTP_201_CREATED,
        )
