from django.db import models

# 7️⃣ PONENCIAS
class Ponencia(models.Model):
    publicacion = models.ForeignKey(
        "Publicacion",
        on_delete=models.CASCADE,
        related_name="ponencias"
    )
    nombre_evento = models.TextField()
    nombre_ponencia = models.TextField()
    codigo_issn_isbn = models.CharField(max_length=100, null=True, blank=True)
    pais = models.CharField(max_length=100, null=True, blank=True)
    ciudad = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = "Ponencias"

    def __str__(self):
        return self.nombre_ponencia