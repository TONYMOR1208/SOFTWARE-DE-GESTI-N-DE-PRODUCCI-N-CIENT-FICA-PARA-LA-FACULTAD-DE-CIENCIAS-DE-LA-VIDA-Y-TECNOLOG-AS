from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from core.views.registro_views import ViewUsuarioRegistro

from core.views.usuario_views import (

    ViewUsuarioLogin,
 
)

urlpatterns = [
    # Autenticación

    path("login/", ViewUsuarioLogin.as_view(), name="usuario-login"),
    path("refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("register/", ViewUsuarioRegistro.as_view(), name="usuario-register"),

   
]
