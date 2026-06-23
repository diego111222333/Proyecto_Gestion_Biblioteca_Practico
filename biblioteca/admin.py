from django.contrib import admin
from .models import UsuarioBiblioteca, Autor, Libro, Prestamo

@admin.register(UsuarioBiblioteca)
class UsuarioBibliotecaAdmin(admin.ModelAdmin):
    list_display = ("user", "tipo_usuario", "estado")
    list_filter = ("tipo_usuario", "estado")
    search_fields = ("user__username", "user__email")
    ordering = ("user__username",)


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "nacionalidad", "fecha_nacimiento")
    search_fields = ("nombre", "apellido", "nacionalidad")
    ordering = ("apellido",)


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "anio_publicacion", "genero", "isbn", "estado")
    list_filter = ("estado", "genero", "anio_publicacion")
    search_fields = ("titulo", "isbn", "autor__nombre", "autor__apellido")
    ordering = ("titulo",)



@admin.register(Prestamo)
class PrestamoAdmin(admin.ModelAdmin):
    list_display = ("libro", "usuario", "fecha_prestamo", "fecha_devolucion", "estado")
    list_filter = ("estado", "fecha_prestamo", "fecha_devolucion")
    search_fields = ("libro__titulo", "usuario__user__username")
    ordering = ("-fecha_prestamo",)
