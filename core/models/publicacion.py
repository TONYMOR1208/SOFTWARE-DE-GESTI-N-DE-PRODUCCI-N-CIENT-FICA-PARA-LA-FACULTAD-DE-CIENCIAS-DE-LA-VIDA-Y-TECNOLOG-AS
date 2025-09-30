
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

# 2️⃣ TABLA PRINCIPAL (Publicaciones)
class Publicacion(models.Model):
    id_tipo = models.ForeignKey(
        "TipoPublicacion",
        on_delete=models.CASCADE,
        related_name="publicaciones"
    )
    numero = models.IntegerField()
    facultad = models.CharField(
        max_length=255,
        default="Ciencias de la Vida y Tecnología"
    )
    proyecto = models.CharField(max_length=255, null=True, blank=True)
    fecha_publicacion = models.DateField(null=True, blank=True)
    area_conocimiento = models.CharField(max_length=255, null=True, blank=True)
    subarea_conocimiento = models.CharField(max_length=255, null=True, blank=True)
    subarea_especifica = models.CharField(max_length=255, null=True, blank=True)
    extension = models.CharField(max_length=100, null=True, blank=True)
    id_carrera = models.ForeignKey(
        "Carrera",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="publicaciones"
    )

    class Meta:
        db_table = "Publicaciones"

    def __str__(self):
        return f"{self.id_tipo} - {self.numero}"
