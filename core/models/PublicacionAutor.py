from django.db import models

class PublicacionAutor(models.Model):
    TIPO_PARTICIPACION = [
        ('Autor', 'Autor'),
        ('Coautor', 'Coautor'),
    ]
    publicacion = models.ForeignKey(
        "Publicacion",
        on_delete=models.CASCADE,
        related_name="participaciones"
    )
    autor = models.ForeignKey(
        "Autor",
        on_delete=models.CASCADE,
        related_name="participaciones"
    )
    tipo_participacion = models.CharField(max_length=20, choices=TIPO_PARTICIPACION)

    class Meta:
        db_table = "Publicaciones_Autores"
        unique_together = ("publicacion", "autor")

    def __str__(self):
        return f"{self.autor} - {self.tipo_participacion} en {self.publicacion}"
