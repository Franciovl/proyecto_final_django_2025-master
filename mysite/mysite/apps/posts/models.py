from django.db import models

from mysite.apps.usuarios.models import Usuario

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre

class Post(models.Model):
    titulo = models.CharField(max_length=150)
    cuerpo = models.TextField()
    categoria_post = models.ForeignKey(Categoria, on_delete= models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    imagen = models.ImageField(upload_to='post')
    autor = models.ForeignKey(Usuario, on_delete=models.CASCADE, null=True, blank=True)
    REGIONES = [
        ('RES', 'Resistencia'),
        ('COR', 'Corrientes'),
        ('GEN', 'General'),
    ]
    region = models.CharField(max_length=3, choices=REGIONES, default='GEN')

    def __str__(self):
        return f"{self.titulo} {self.fecha}"

class Comentario(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete= models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    texto = models.TextField(max_length=1500)
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.post} -> {self.texto}"

class ContactoMensaje(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField()
    asunto = models.CharField(max_length=200, blank=True)
    mensaje = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.asunto or 'Sin asunto'}"
