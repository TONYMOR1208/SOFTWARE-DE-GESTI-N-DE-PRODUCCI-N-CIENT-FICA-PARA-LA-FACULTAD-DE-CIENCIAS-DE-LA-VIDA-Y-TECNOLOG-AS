
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


class Autor(models.Model):
    identificacion = models.CharField(max_length=50, unique=True, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150)

    class Meta:
        db_table = "Autores"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


