from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path("", views.listar, name="listar"),
    path("detalle/<int:pk>", views.detalle, name="detalle"),
    path("comentario/", views.comentar, name="comentar"),
    
    # URLs para CRUD de Comentarios
    path('comentario/borrar/<int:pk>/', views.borrar_comentario, name='borrar_comentario'),
    path('comentario/editar/<int:pk>/', views.editar_comentario, name='editar_comentario'),

    # URLs para CRUD de Posts (Colaboradores)
    path('crear/', views.crear_post, name='crear_post'),
    path('editar/<int:pk>/', views.editar_post, name='editar_post'),
    path('eliminar/<int:pk>/', views.eliminar_post, name='eliminar_post'),

    # Contacto
    path('contacto/', views.contacto, name='contacto'),
]
