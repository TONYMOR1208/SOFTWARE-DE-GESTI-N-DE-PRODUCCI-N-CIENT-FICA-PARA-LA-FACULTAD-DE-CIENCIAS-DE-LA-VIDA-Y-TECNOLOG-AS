from django.contrib.auth.backends import ModelBackend
from core.models import Usuario

class EmailBackend(ModelBackend):
    """
    Permite autenticación usando el email en lugar del username.
    Compatible con Django y SimpleJWT.
    """
    def authenticate(self, request, username=None, password=None, **kwargs):
        # Django envía "username" incluso si es un email
        email = username or kwargs.get('email')
        if email is None or password is None:
            return None

        try:
            user = Usuario.objects.get(email=email)
        except Usuario.DoesNotExist:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
