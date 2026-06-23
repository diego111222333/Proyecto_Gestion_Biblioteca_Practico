from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import LibroForm,AutorForm,PrestamoForm,CustomUserCreationForm,UsuarioBibliotecaForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login,logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
# Create your views here.
#Libros
def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, "libros/index.html", {"libros": libros})
def detalle_libro(request,slug):
    libro=get_object_or_404(Libro,slug=slug)
    return render(request, 'libros/detalle_libro.html',{'libro':libro})
@login_required
def crear_libro(request):
    if request.method == "POST":
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:inicio")
    else:
        form = LibroForm()
    return render(request, "libros/formulario_libros.html", {"form": form})
@login_required
def editar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.instance.slug='' # Para forzar la actualizacion al slug
            form.save()
            return redirect("biblioteca:ver_libro", libro.slug)
    else:
        form=LibroForm(instance=libro)
    return render(request, "libros/formulario_libros.html", {"form": form})
@staff_member_required
def eliminar_libro(request,libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    libro.delete()
    return redirect("biblioteca:inicio")
#Autores
def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, "autores/index.html", {"autores": autores})
@login_required
def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:autores")
    else:
        form = AutorForm()
    return render(request, "autores/formulario_autores.html", {"form": form})
@login_required
def editar_autor(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:autores")
    else:
        form=AutorForm(instance=autor)
    return render(request, "autores/formulario_autores.html", {"form": form})
@staff_member_required
def eliminar_autor(request,autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    autor.delete()
    return redirect("biblioteca:autores")
#Prestamos
def lista_prestamos(request):
    prestamos = Prestamo.objects.all()
    return render(request, "prestamos/index.html", {"prestamos": prestamos})
@login_required
def crear_prestamo(request):
    if request.method == "POST":
        form = PrestamoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:prestamos")
    else:
        form = PrestamoForm()
    return render(request, "prestamos/formulario_prestamos.html", {"form": form})
@login_required
def editar_prestamo(request, prestamo_id):
    prestamo = get_object_or_404(Prestamo, id=prestamo_id)
    if request.method == 'POST':
        form = PrestamoForm(request.POST, instance=prestamo)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:prestamos")
    else:
        form=PrestamoForm(instance=prestamo)
    return render(request, "prestamos/formulario_prestamos.html", {"form": form})
@staff_member_required
def eliminar_prestamo(request,prestamo_id):
    prestamo = get_object_or_404(Prestamo, id=prestamo_id)
    prestamo.delete()
    return redirect("biblioteca:prestamos")

#Usuarios
@staff_member_required
def lista_usuarios(request):
    usuarios=User.objects.all()
    return render(request,'usuarios/index.html',{'usuarios':usuarios})
@staff_member_required
def crear_usuario(request):
    if request.method == "POST":
        form = UsuarioBibliotecaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:usuarios")
    else:
        form = UsuarioBibliotecaForm()
    return render(request, "usuarios/formulario_usuarios.html", {"form": form})
@staff_member_required
def editar_usuario(request, usuario_id):
    usuario = get_object_or_404(UsuarioBiblioteca, id=usuario_id)
    if request.method == 'POST':
        form = UsuarioBibliotecaForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect("biblioteca:usuarios")
    else:
        form=UsuarioBibliotecaForm(instance=usuario)
    return render(request, "usuarios/formulario_usuarios.html", {"form": form})
@staff_member_required
def eliminar_usuario(request,usuario_id):
    usuario = get_object_or_404(User, id=usuario_id)
    usuario.delete()
    return redirect("biblioteca:usuarios")
#Parte de la autenticacion   
def login_view(request):
    if request.user.is_authenticated:
        return redirect(to='biblioteca:inicio')
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Login exitoso. Bienvenido {request.user}! ")
            return redirect("biblioteca:inicio")
        else:
            messages.error(request, "Credenciales inválidas.")
    else:
        form = AuthenticationForm()
    return render(request, "biblioteca/login.html", {"form": form})
def register_view(request):
    if request.user.is_authenticated:
        return redirect(to='biblioteca:inicio')
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Creamos el usuario biblioteca una vez que se crea al user
            usuario_biblioteca = UsuarioBiblioteca.objects.create(
                user=user,
                tipo_usuario="publico",   
                estado="activo"
            )
            login(request, user)  # opcional: loguear automáticamente después de registrarse
            messages.success(request, "Registro exitoso. Bienvenido!")
            return redirect("biblioteca:inicio")
        else:
            messages.error(request, "Corrige los errores del formulario.")
    else:
        form = CustomUserCreationForm()
    return render(request, "biblioteca/register.html", {"form": form})
@login_required  
def Cerrarsesion(request):
    logout(request)
    return redirect('biblioteca:inicio')