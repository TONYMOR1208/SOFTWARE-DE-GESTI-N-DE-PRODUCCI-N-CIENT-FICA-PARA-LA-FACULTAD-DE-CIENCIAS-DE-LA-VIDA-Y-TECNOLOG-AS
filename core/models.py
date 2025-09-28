from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class UsuarioManager(BaseUserManager):
    def create_user(self, email, nombres, apellidos, password=None, **extra_fields):
        if not email:
            raise ValueError("El usuario debe tener un correo electrónico")

        email = self.normalize_email(email)
        user = self.model(email=email, nombres=nombres, apellidos=apellidos, **extra_fields)
        user.set_password(password)  # 🔑 Hashea la contraseña
        user.save(using=self._db)
        return user

    def create_superuser(self, email, nombres, apellidos, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        return self.create_user(email, nombres, apellidos, password, **extra_fields)


class Usuario(AbstractBaseUser, PermissionsMixin):
    nombres = models.CharField(max_length=150)
    apellidos = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    # campos de control
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UsuarioManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["nombres", "apellidos"]

    class Meta:
        db_table = "usuarios"

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.email})"
from django.db import models

# 1️⃣ TABLAS DE CATÁLOGOS
class TipoPublicacion(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = "Tipos_Publicacion"

    def __str__(self):
        return self.nombre


class Carrera(models.Model):
    nombre = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "Carreras"

    def __str__(self):
        return self.nombre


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


# 3️⃣ AUTORES
class Autor(models.Model):
    identificacion = models.CharField(max_length=50, unique=True, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150)

    class Meta:
        db_table = "Autores"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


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


# 4️⃣ TABLA BASE PARA ARTÍCULOS
class Articulo(models.Model):
    publicacion = models.ForeignKey(
        "Publicacion",
        on_delete=models.CASCADE,
        related_name="articulos"
    )
    nombre_articulo = models.TextField()
    base_datos_indexada = models.CharField(max_length=100)
    codigo_doi = models.CharField(max_length=255, null=True, blank=True)
    codigo_issn = models.CharField(max_length=50, null=True, blank=True)
    nombre_revista = models.CharField(max_length=255, null=True, blank=True)
    numero_revista = models.CharField(max_length=100, null=True, blank=True)
    link_publicacion = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "Articulos"

    def __str__(self):
        return self.nombre_articulo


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
