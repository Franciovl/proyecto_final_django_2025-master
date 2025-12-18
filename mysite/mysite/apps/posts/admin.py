from django.contrib import admin

# Register your models here.
from .models import Categoria, Post, Comentario, ContactoMensaje

admin.site.register(Categoria)
admin.site.register(Post)
admin.site.register(Comentario)
admin.site.register(ContactoMensaje)
