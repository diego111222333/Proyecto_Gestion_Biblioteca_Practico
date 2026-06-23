from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from django.contrib.auth.models import User
class UsuarioBibliotecaForm(forms.ModelForm):
    class Meta:
        model= UsuarioBiblioteca
        fields= ['tipo_usuario','estado']
    
    
class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'anio_publicacion', 'genero','autor'
                  ,'isbn','estado','contenido']
class AutorForm(forms.ModelForm):
    class Meta:
        model= Autor
        fields='__all__'
class PrestamoForm(forms.ModelForm):
    class Meta:
        model= Prestamo
        fields='__all__'
class CustomUserCreationForm(UserCreationForm):
    
    password1 = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Ingresa tu contraseña"
        }),
    )
    password2 = forms.CharField(
        label="Confirmar contraseña",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Repite tu contraseña"
        }),
        help_text="Repite la misma contraseña."
    )

    class Meta:
        model = User
        fields = ["username",'first_name','last_name','email']  
        widgets = {
            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre de usuario"
            }),
            "first_name":forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Tu nombre"
            }),
            "last_name":forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Tu apellido"
            }),
            "email":forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Tu correo correo@gmail.com"
            }),
        }
