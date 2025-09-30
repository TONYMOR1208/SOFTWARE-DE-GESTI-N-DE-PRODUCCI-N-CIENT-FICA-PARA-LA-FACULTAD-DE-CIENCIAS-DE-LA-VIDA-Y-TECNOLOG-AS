from django.db import models

# 8️⃣ LIBROS
class Libro(models.Model):
    publicacion = models.ForeignKey(
        "Publicacion",
        on_delete=models.CASCADE,
        related_name="libros"
    )
    nombre_libro = models.TextField()
    codigo_isbn = models.CharField(max_length=100, null=True, blank=True)
    editorial_compilador = models.TextField(null=True, blank=True)
    revisor_par_arbitraje = models.CharField(max_length=255, null=True, blank=True)
    link_libro = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "Libros"

    def __str__(self):
        return self.nombre_libro