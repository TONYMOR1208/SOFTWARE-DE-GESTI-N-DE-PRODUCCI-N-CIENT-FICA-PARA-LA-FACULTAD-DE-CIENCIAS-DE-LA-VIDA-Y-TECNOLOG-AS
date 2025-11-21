from django.db import models, transaction
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone
import uuid
import os


from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone

class UsuarioManager(BaseUserManager):
    def create_user(self, email, nombres, apellidos, password=None, **extra_fields):
        if not email:
            raise ValueError("El usuario debe tener un correo electrónico")
        email = self.normalize_email(email)
        usuario = self.model(email=email, nombres=nombres, apellidos=apellidos, **extra_fields)
        usuario.set_password(password)
        usuario.is_active = True  # 🔹 ACTIVACIÓN AUTOMÁTICA
        usuario.save(using=self._db)
        return usuario

    def create_superuser(self, email, nombres, apellidos, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("rol", "administrador")
        return self.create_user(email, nombres, apellidos, password, **extra_fields)


class Usuario(AbstractBaseUser, PermissionsMixin):
    ROLES = [
        ("profesor", "Profesor"),
        ("administrador", "Administrador"),
    ]

    email = models.EmailField(unique=True, max_length=150)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    identificacion = models.CharField(max_length=20, unique=True, null=True, blank=True)
    carrera = models.ForeignKey("Carrera", on_delete=models.SET_NULL, null=True, blank=True, related_name="usuarios")
    rol = models.CharField(max_length=20, choices=ROLES, default="profesor")
    fecha_registro = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)  # 🔹 todos activos por defecto
    is_staff = models.BooleanField(default=False)
    avatar = models.ImageField(upload_to="usuarios/avatar/", null=True, blank=True)

    objects = UsuarioManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["nombres", "apellidos"]

    class Meta:
        db_table = "usuarios"
        ordering = ["apellidos", "nombres"]

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.rol})"

# ======================================================
# 2️⃣ CARRERAS Y PROYECTOS
# ======================================================
class Carrera(models.Model):
    nombre = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "carreras"
        verbose_name = "Carrera"
        verbose_name_plural = "Carreras"

    def __str__(self):
        return self.nombre


class Proyecto(models.Model):
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField(blank=True, null=True)
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE, related_name="proyectos")
    estado = models.BooleanField(default=True)  # activo/inactivo
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        db_table = "proyectos"
        unique_together = ("nombre", "carrera")
        ordering = ["nombre"]

    def __str__(self):
        estado = "Activo" if self.estado else "Inactivo"
        return f"{self.nombre} ({self.carrera}) - {estado}"


# ======================================================
# 3️⃣ ÁREAS DE CONOCIMIENTO Y TIPOS DE PUBLICACIÓN
# ======================================================
class AreaConocimiento(models.Model):
    nombre = models.CharField(max_length=150, unique=True)

    class Meta:
        db_table = "areas_conocimiento"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Subarea(models.Model):
    nombre = models.CharField(max_length=150)
    area = models.ForeignKey(AreaConocimiento, on_delete=models.CASCADE, related_name="subareas")

    class Meta:
        db_table = "subareas_conocimiento"
        unique_together = ("nombre", "area")
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.area})"


class TipoPublicacion(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = "tipos_publicacion"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


# ======================================================
# 4️⃣ PUBLICACIONES BASE
# ======================================================
class Publicacion(models.Model):
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name="publicaciones")
    tipo = models.ForeignKey(TipoPublicacion, on_delete=models.CASCADE, related_name="publicaciones")
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="publicaciones")
    numero = models.IntegerField(blank=True, null=True)
    fecha_publicacion = models.DateField(null=True, blank=True)
    area = models.ForeignKey(AreaConocimiento, on_delete=models.SET_NULL, null=True, blank=True)
    subarea = models.ForeignKey(Subarea, on_delete=models.SET_NULL, null=True, blank=True)
    extension = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = "publicaciones"
        ordering = ['tipo', 'numero']
        constraints = [
            models.UniqueConstraint(fields=['tipo', 'numero'], name='unique_numero_por_tipo')
        ]

    def save(self, *args, **kwargs):
        if self.numero is None:
            with transaction.atomic():
                last = Publicacion.objects.select_for_update().filter(tipo=self.tipo).order_by('-numero').first()
                self.numero = 1 if not last else last.numero + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.proyecto} - {self.tipo} #{self.numero}"


# ======================================================
# 5️⃣ AUTORES
# ======================================================
class Autor(models.Model):
    identificacion = models.CharField(max_length=50, unique=True, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150, unique=True)

    publicaciones = models.ManyToManyField(
        Publicacion,
        related_name="autores",
        through="PublicacionAutor",
        blank=True
    )

    class Meta:
        db_table = "autores"
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class PublicacionAutor(models.Model):
    TIPO_PARTICIPACION = [('Autor', 'Autor'), ('Coautor', 'Coautor')]

    publicacion = models.ForeignKey(Publicacion, on_delete=models.CASCADE, related_name="participaciones")
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="participaciones")
    tipo_participacion = models.CharField(max_length=20, choices=TIPO_PARTICIPACION)

    class Meta:
        db_table = "publicaciones_autores"
        unique_together = ("publicacion", "autor")

    def __str__(self):
        return f"{self.autor} - {self.tipo_participacion} en {self.publicacion}"


# ======================================================
# 6️⃣ LOCALIZACIÓN (PAÍSES Y CIUDADES)
# ======================================================
class Pais(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = "paises"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Ciudad(models.Model):
    nombre = models.CharField(max_length=100)
    pais = models.ForeignKey(Pais, on_delete=models.CASCADE, related_name="ciudades")

    class Meta:
        db_table = "ciudades"
        unique_together = ("nombre", "pais")
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.pais})"


# ======================================================
# 7️⃣ PONENCIAS
# ======================================================
class Ponencia(models.Model):
    publicacion = models.ForeignKey(Publicacion, on_delete=models.CASCADE, related_name="ponencias")
    numero = models.IntegerField(blank=True, null=True)
    nombre_evento = models.TextField()
    nombre_ponencia = models.TextField()
    pais = models.ForeignKey(Pais, on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudad, on_delete=models.PROTECT)
    codigo_issn_isbn = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = "ponencias"
        constraints = [
            models.UniqueConstraint(fields=['publicacion', 'nombre_ponencia'], name='unique_ponencia_por_publicacion')
        ]

    def save(self, *args, **kwargs):
        if self.numero is None:
            with transaction.atomic():
                last = Ponencia.objects.select_for_update().filter(publicacion=self.publicacion).order_by('-numero').first()
                self.numero = 1 if not last else last.numero + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Ponencia {self.numero} - {self.nombre_ponencia}"


# ======================================================
# 8️⃣ ARTÍCULOS
# ======================================================
class Articulo(models.Model):
    publicacion = models.ForeignKey(Publicacion, on_delete=models.CASCADE, related_name="articulos")
    nombre_articulo = models.TextField()
    base_datos_indexada = models.CharField(max_length=100)
    codigo_doi = models.CharField(max_length=255, null=True, blank=True)
    codigo_issn = models.CharField(max_length=50, null=True, blank=True)
    nombre_revista = models.CharField(max_length=255, null=True, blank=True)
    numero_revista = models.CharField(max_length=100, null=True, blank=True)
    link_publicacion = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "articulos"

    def __str__(self):
        return self.nombre_articulo


class ArticuloAltoImpacto(models.Model):
    articulo = models.OneToOneField(Articulo, on_delete=models.CASCADE, related_name="alto_impacto")
    factor_impacto = models.CharField(max_length=50, null=True, blank=True)
    cuartil = models.CharField(max_length=10, null=True, blank=True)
    sjr = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = "articulos_alto_impacto"

    def __str__(self):
        return f"Alto Impacto - {self.articulo}"


class ArticuloRegional(models.Model):
    articulo = models.OneToOneField(Articulo, on_delete=models.CASCADE, related_name="regional")
    link_revista = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "articulos_regionales"

    def __str__(self):
        return f"Regional - {self.articulo}"


# ======================================================
# 9️⃣ LIBROS Y CAPÍTULOS
# ======================================================
class Libro(models.Model):
    publicacion = models.ForeignKey(Publicacion, on_delete=models.CASCADE, related_name="libros")
    nombre_libro = models.TextField()
    codigo_isbn = models.CharField(max_length=100, null=True, blank=True)
    editorial_compilador = models.TextField(null=True, blank=True)
    revisor_par_arbitraje = models.CharField(max_length=255, null=True, blank=True)
    link_libro = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "libros"

    def __str__(self):
        return self.nombre_libro


class CapituloLibro(models.Model):
    publicacion = models.ForeignKey(Publicacion, on_delete=models.CASCADE, related_name="capitulos")
    nombre_capitulo = models.TextField()
    nombre_libro = models.TextField()
    codigo_isbn = models.CharField(max_length=100, null=True, blank=True)
    editor_compilador = models.TextField(null=True, blank=True)
    revisor_par_arbitraje = models.CharField(max_length=255, null=True, blank=True)
    link_capitulo = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "capitulos_libros"

    def __str__(self):
        return self.nombre_capitulo


# ======================================================
# 🔟 BANNERS
# ======================================================
def banner_upload_path(instance, filename):
    return os.path.join("banners", filename)


class Banner(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to=banner_upload_path)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "banners"
        ordering = ['-created_at']

    def __str__(self):
        return self.title or f"Banner {self.id}"

    def delete(self, *args, **kwargs):
        if self.image and os.path.isfile(self.image.path):
            os.remove(self.image.path)
        super().delete(*args, **kwargs)
