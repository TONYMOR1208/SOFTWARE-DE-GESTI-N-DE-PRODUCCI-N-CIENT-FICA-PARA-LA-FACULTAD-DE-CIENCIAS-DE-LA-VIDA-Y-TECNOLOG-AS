from django.db import models


# 5️⃣ ARTÍCULOS DE ALTO IMPACTO
class ArticuloAltoImpacto(models.Model):
    articulo = models.OneToOneField(
        "Articulo",
        on_delete=models.CASCADE,
        related_name="alto_impacto"
    )
    factor_impacto = models.CharField(max_length=50, null=True, blank=True)
    cuartil = models.CharField(max_length=10, null=True, blank=True)
    sjr = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = "Articulos_Alto_Impacto"

    def __str__(self):
        return f"Alto Impacto - {self.articulo}"
