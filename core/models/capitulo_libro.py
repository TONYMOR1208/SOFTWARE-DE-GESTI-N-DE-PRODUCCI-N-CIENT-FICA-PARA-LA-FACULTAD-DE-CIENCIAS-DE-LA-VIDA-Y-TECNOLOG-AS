from django.db import models

# 9️⃣ CAPÍTULOS DE LIBROS
class CapituloLibro(models.Model):
    publicacion = models.ForeignKey(
        "Publicacion",
        on_delete=models.CASCADE,
        related_name="capitulos"
    )
    nombre_capitulo = models.TextField()
    nombre_libro = models.TextField()
    codigo_isbn = models.CharField(max_length=100, null=True, blank=True)
    editor_compilador = models.TextField(null=True, blank=True)
    revisor_par_arbitraje = models.CharField(max_length=255, null=True, blank=True)
    link_capitulo = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "Capitulos_Libros"

    def __str__(self):
        return self.nombre_capitulo
