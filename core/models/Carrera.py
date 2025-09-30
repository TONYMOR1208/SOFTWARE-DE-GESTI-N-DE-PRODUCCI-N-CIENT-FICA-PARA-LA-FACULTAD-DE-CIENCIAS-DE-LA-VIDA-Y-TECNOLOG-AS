from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class Carrera(models.Model):
    nombre = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "Carreras"

    def __str__(self):
        return self.nombre
    