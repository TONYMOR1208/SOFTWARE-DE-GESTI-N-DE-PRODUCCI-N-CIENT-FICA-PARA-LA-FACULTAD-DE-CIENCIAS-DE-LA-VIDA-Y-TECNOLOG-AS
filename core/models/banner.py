import os
from django.db import models

# Obtener la raíz del proyecto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def banner_upload_path(instance, filename):
    # Carpeta project_root/banners/
    upload_folder = os.path.join(BASE_DIR, "banners")
    os.makedirs(upload_folder, exist_ok=True)
    return os.path.join("banners", filename)

class Banner(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to=banner_upload_path)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title or f"Banner {self.id}"

    def delete(self, *args, **kwargs):
        # Borra la imagen física antes de eliminar el registro
        if self.image and os.path.isfile(self.image.path):
            os.remove(self.image.path)
        super().delete(*args, **kwargs)
