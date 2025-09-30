from django.db import models


# 6️⃣ ARTÍCULOS REGIONALES
class ArticuloRegional(models.Model):
    articulo = models.OneToOneField(
        "Articulo",
        on_delete=models.CASCADE,
        related_name="regional"
    )
    link_revista = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "Articulos_Regionales"

    def __str__(self):
        return f"Regional - {self.articulo}"
