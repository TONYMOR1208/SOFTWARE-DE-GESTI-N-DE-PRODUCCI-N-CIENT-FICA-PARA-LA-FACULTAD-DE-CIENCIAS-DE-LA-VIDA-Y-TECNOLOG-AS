
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


# 4️⃣ TABLA BASE PARA ARTÍCULOS
class Articulo(models.Model):
    publicacion = models.ForeignKey(
        "Publicacion",
        on_delete=models.CASCADE,
        related_name="articulos"
    )
    nombre_articulo = models.TextField()
    base_datos_indexada = models.CharField(max_length=100)
    codigo_doi = models.CharField(max_length=255, null=True, blank=True)
    codigo_issn = models.CharField(max_length=50, null=True, blank=True)
    nombre_revista = models.CharField(max_length=255, null=True, blank=True)
    numero_revista = models.CharField(max_length=100, null=True, blank=True)
    link_publicacion = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "Articulos"

    def __str__(self):
        return self.nombre_articulo

