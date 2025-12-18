from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Comentario, Usuario

class RegistroForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = ['username', 'first_name', 'last_name', 'email']

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['contenido']
        widgets = {
            'contenido': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Escribe tu opinión aquí...'
            }),
        }
        labels = {
            'contenido': '' # Para quitar la etiqueta visual si prefieres solo placeholder
        }
        