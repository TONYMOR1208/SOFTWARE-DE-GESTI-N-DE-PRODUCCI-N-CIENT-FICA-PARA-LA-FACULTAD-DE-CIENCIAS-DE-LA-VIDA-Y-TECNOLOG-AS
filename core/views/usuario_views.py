from rest_framework import generics, status, serializers
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from ..models import Usuario


class SerializUsuarioLogin(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)

    def validate_email(self, value):
        email = value.lower().strip()
        if not email.endswith("@uleam.edu.ec"):
            raise serializers.ValidationError(
                "Solo se permiten correos institucionales (@uleam.edu.ec)."
            )
        return email


class ViewUsuarioLogin(generics.GenericAPIView):
    serializer_class = SerializUsuarioLogin

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"].lower().strip()
        password = serializer.validated_data["password"]

        user = authenticate(request, email=email, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                    "usuario": {
                        "id": user.id,
                        "nombres": user.nombres,
                        "apellidos": user.apellidos,
                        "email": user.email,
                        "rol": user.rol,  # ✅ Ahora se incluye el rol
                    },
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            {"error": "Credenciales inválidas"},
            status=status.HTTP_401_UNAUTHORIZED,
        )
