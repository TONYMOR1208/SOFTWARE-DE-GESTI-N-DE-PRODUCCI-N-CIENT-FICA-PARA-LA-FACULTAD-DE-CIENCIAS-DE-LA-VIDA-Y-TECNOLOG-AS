from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class TipoPublicacion(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = "Tipos_Publicacion"

    def __str__(self):
        return self.nombre