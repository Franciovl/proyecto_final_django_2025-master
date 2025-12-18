from django.contrib import admin
from .models import Articulo, Comentario

# Configuración para listar Artículos
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'categoria', 'fecha_publicacion')
    list_filter = ('categoria', 'fecha_publicacion')
    search_fields = ('titulo', 'contenido')
    # Opcional: autocompletar el slug si usaras uno

# Configuración para Moderar Comentarios
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ('autor', 'articulo', 'contenido_corto', 'fecha_creacion')
    list_filter = ('fecha_creacion',)
    search_fields = ('contenido', 'autor__username')

    def contenido_corto(self, obj):
        return obj.contenido[:50] + "..." # Muestra solo los primeros 50 caracteres

admin.site.register(Articulo, ArticuloAdmin)
admin.site.register(Comentario, ComentarioAdmin)