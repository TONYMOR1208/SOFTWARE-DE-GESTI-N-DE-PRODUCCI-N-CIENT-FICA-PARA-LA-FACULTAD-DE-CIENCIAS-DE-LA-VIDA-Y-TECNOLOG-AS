from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from core.views.registro_views import ViewUsuarioRegistro
from core.views.banner_views import BannerListCreateView, BannerDetailView
from core.views.ponencia_views import PonenciaViewSet
from rest_framework.routers import DefaultRouter
from .views.autor_views import AutorViewSet
from .views.publicacion_autor_views import PublicacionAutorViewSet
from core.views.publicacion_views import PublicacionViewSet
from core.views.usuario_views import (
    ViewUsuarioLogin,
)

# Router para ViewSets
router = DefaultRouter()
router.register(r'autores', AutorViewSet, basename="autores")
router.register(r'publicaciones-autores', PublicacionAutorViewSet, basename="publicaciones-autores")
router.register(r'ponencias', PonenciaViewSet, basename="ponencias")
router.register(r'publicaciones', PublicacionViewSet, basename="publicaciones")

urlpatterns = [
    # Autenticación
    path("login/", ViewUsuarioLogin.as_view(), name="usuario-login"),
    path("refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("register/", ViewUsuarioRegistro.as_view(), name="usuario-register"),

    # Banners
    path('banners/', BannerListCreateView.as_view(), name='banner-list-create'),
    path('banners/<int:pk>/', BannerDetailView.as_view(), name='banner-detail'),
] + router.urls
