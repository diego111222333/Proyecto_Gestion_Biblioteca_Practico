from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User

class UsuarioBiblioteca(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='usuario',
        verbose_name='usuario de la biblioteca'
    )
    tipo_usuario = models.CharField(
        max_length=100,
        choices=[("estudiante","Estudiante"),("docente","Docente"),("publico","Publico General"),
                 ('investigador','Investigador')],
        default='publico'
    )
    estado = models.CharField(
        max_length=50,
        choices=[("activo","Activo"),("inactivo","Inactivo")],
        default="activo"
    )

    def __str__(self):
        return f"{self.user.username} - {self.tipo_usuario} ({self.estado})"


class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    anio_publicacion = models.PositiveIntegerField()
    genero = models.CharField(max_length=50)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="libros")
    isbn = models.CharField(max_length=20, unique=True)
    estado = models.CharField(
        max_length=20,
        choices=[("disponible", "Disponible"), ("prestado", "Prestado"), ("reservado", "Reservado")],
        default="disponible"
    )
    slug=models.SlugField(unique=True,blank=True)
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)
    usuarios = models.ManyToManyField(
        UsuarioBiblioteca,
        through="Prestamo",
        related_name="libros"
    )
    contenido = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.titulo} - {self.autor}"


class Prestamo(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name="prestamos")
    usuario = models.ForeignKey(UsuarioBiblioteca, on_delete=models.CASCADE, related_name="prestamos")
    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_devolucion = models.DateField(blank=True, null=True)
    estado = models.CharField(
        max_length=20,
        choices=[("activo", "Activo"), ("devuelto", "Devuelto"), ("retrasado", "Retrasado")],
        default="activo"
    )
    class Meta:
        unique_together = ('usuario', 'libro')
    def __str__(self):
        return f"{self.usuario.user.username} tomo prestado el libro: {self.libro.titulo}"
