from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import exceptions
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime, timedelta

class CookieJWTAuthentication(JWTAuthentication):
    """
    ✅ Autenticación JWT leyendo el token desde las cookies HttpOnly.
    No usa localStorage ni headers de Authorization.
    """

    def authenticate(self, request):
        # Leer el access token desde la cookie
        access_token = request.COOKIES.get('access_token')
        if not access_token:
            return None  # No hay token → usuario no autenticado

        try:
            validated_token = self.get_validated_token(access_token)
            user = self.get_user(validated_token)
        except Exception:
            raise exceptions.AuthenticationFailed('Token inválido o expirado')

        return (user, validated_token)


# =========================================================
#  Funciones auxiliares para manejo de cookies JWT
# =========================================================

def set_jwt_cookies(response: Response, user):
    """
    ✅ Crea cookies HttpOnly para Access y Refresh tokens.
    """
    refresh = RefreshToken.for_user(user)

    access_token = str(refresh.access_token)
    refresh_token = str(refresh)

    # Configurar las cookies seguras
    cookie_options = {
        'httponly': True,
        'secure': False,  # ⚠️ Cambiar a True en producción con HTTPS
        'samesite': 'Lax',  # 'None' si frontend y backend están en dominios distintos
        'max_age': 60 * 60 * 2,  # 2 horas
    }

    response.set_cookie('access_token', access_token, **cookie_options)
    response.set_cookie('refresh_token', refresh_token, **cookie_options)

    return response


def clear_jwt_cookies(response: Response):
    """
    ❌ Elimina las cookies JWT (cerrar sesión).
    """
    response.delete_cookie('access_token')
    response.delete_cookie('refresh_token')
    return response


def refresh_jwt_cookies(request):
    """
    🔄 Refresca el access token usando el refresh token almacenado en cookie.
    Retorna una respuesta con las cookies actualizadas o None si no se puede.
    """
    refresh_token = request.COOKIES.get('refresh_token')
    if not refresh_token:
        return None

    try:
        refresh = RefreshToken(refresh_token)
        new_access_token = str(refresh.access_token)
        response = Response({'message': 'Token actualizado correctamente'})
        cookie_options = {
            'httponly': True,
            'secure': False,  # ⚠️ Cambiar a True en producción
            'samesite': 'Lax',
            'max_age': 60 * 60 * 2,
        }
        response.set_cookie('access_token', new_access_token, **cookie_options)
        return response
    except Exception:
        return None
