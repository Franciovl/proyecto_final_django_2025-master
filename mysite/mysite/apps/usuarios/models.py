from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class Usuario(AbstractUser):
    pass

class Articulo(models.Model):
    # Opciones para las categorías
    CATEGORIAS = [
        ('RES', 'Resistencia'),
        ('COR', 'Corrientes'),
        ('GEN', 'General'),
    ]

    titulo = models.CharField(max_length=200, verbose_name="Título")
    bajada = models.CharField(max_length=255, help_text="Breve descripción para la portada", verbose_name="Bajada/Resumen")
    contenido = models.TextField(verbose_name="Contenido del Artículo")
    
    # Imagen: Requiere configurar MEDIA_URL y MEDIA_ROOT en settings.py
    imagen = models.ImageField(upload_to='blog_imagenes/', verbose_name="Imagen Destacada")
    
    # Relación con el Usuario (Colaborador)
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='articulos_creados')
    
    categoria = models.CharField(max_length=3, choices=CATEGORIAS, default='GEN')
    
    fecha_publicacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Publicación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última Actualización")

    class Meta:
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"
        ordering = ['-fecha_publicacion'] # Ordenar por el más nuevo primero

    def __str__(self):
        return f"{self.titulo} ({self.get_categoria_display()})"


class Comentario(models.Model):
    articulo = models.ForeignKey(Articulo, on_delete=models.CASCADE, related_name='comentarios')
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comentarios_realizados')
    contenido = models.TextField(verbose_name="Comentario")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"Comentario de {self.autor.username} en {self.articulo.titulo}"