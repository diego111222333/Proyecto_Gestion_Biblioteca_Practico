from django.contrib import admin
from django.urls import path
from . import views
app_name='biblioteca'
urlpatterns = [
    path('login/',views.login_view,name='login'),
    path('register/',views.register_view,name='register'),
    path('logout/',views.Cerrarsesion,name='logout'),
    
    path('',views.lista_libros,name='inicio'),
    path('libros/nuevo/',views.crear_libro,name='crear_libro'),
    path('libro/editar/<int:libro_id>',views.editar_libro,name='editar_libro'),
    path('libros/<slug:slug>/',views.detalle_libro,name="ver_libro"),
    path('libro/eliminar/<int:libro_id>',views.eliminar_libro,name='eliminar_libro'),
    #Autores
    path('autores/',views.lista_autores,name='autores'),
    path('autores/nuevo/',views.crear_autor,name='crear_autor'),
    path('autores/editar/<int:autor_id>/',views.editar_autor,name='editar_autor'),
    path('autores/eliminar/<int:autor_id>/',views.eliminar_autor,name='eliminar_autor'),
    #Prestamos
    path('prestamos/',views.lista_prestamos,name='prestamos'),
    path('prestamos/nuevo/',views.crear_prestamo,name='crear_prestamo'),
    path('prestamos/editar/<int:prestamo_id>/',views.editar_prestamo,name='editar_prestamo'),
    path('prestamos/eliminar/<int:prestamo_id>/',views.eliminar_prestamo,name='eliminar_prestamo'),
    #Usuarios
    path('usuarios/',views.lista_usuarios,name='usuarios'),
    path('usuarios/nuevo/',views.crear_usuario,name='crear_usuario'),
    path('usuarios/editar/<int:usuario_id>/',views.editar_usuario,name='editar_usuario'),
    path('usuarios/eliminar/<int:usuario_id>/',views.eliminar_usuario,name='eliminar_usuario'),
    
]
