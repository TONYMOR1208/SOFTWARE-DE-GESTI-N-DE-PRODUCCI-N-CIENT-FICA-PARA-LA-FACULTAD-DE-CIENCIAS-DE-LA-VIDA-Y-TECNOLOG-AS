# core/backends.py
from django.contrib.auth.backends import ModelBackend
from core.models import Usuario

class EmailBackend(ModelBackend):
    """
    Permite autenticar usuarios usando su correo electrónico.
    """
    def authenticate(self, request, email=None, password=None, **kwargs):
        if email is None or password is None:
            return None
        try:
            user = Usuario.objects.get(email=email)
        except Usuario.DoesNotExist:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
