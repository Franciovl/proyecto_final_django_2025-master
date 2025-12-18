from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Categoria, Comentario
from .forms import PostForm, ComentarioForm, ContactoForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import HttpResponseForbidden

# Create your views here.
def listar(request):
    context = {}

    id_categoria = request.GET.get('id', None)
    orden = request.GET.get('orden', None)
    region = request.GET.get('region', None)

    posts = Post.objects.all()

    if id_categoria:
        posts = posts.filter(categoria_post=id_categoria)
    if region in ['RES','COR','GEN']:
        posts = posts.filter(region=region)

    if orden == 'antiguedad_asc':
        posts = posts.order_by('fecha')
    elif orden == 'antiguedad_desc':
        posts = posts.order_by('-fecha')
    elif orden == 'alfabetico_asc':
        posts = posts.order_by('titulo')
    elif orden == 'alfabetico_desc':
        posts = posts.order_by('-titulo')
    else:
        posts = posts.order_by('-fecha')

    context['posts'] = posts

    cat = Categoria.objects.all().order_by('nombre')
    context['categoria'] = cat
    
    # Formulario de contacto (para mostrar en la misma página)
    context['contacto_form'] = ContactoForm()
    return render(request, 'posts/listar.html', context)

def detalle(request, pk):
    context = {}

    n = Post.objects.get(pk = pk)
    context['post'] = n

    c = Comentario.objects.filter(post = n).order_by('-fecha_publicacion')
    context['comentarios'] = c

    return render(request, 'posts/detalle.html', context)

@login_required
def comentar(request):
    comentario_content = request.POST.get('comentario', None)
    user = request.user
    id_post = request.POST.get('id_post', None)
    noti = Post.objects.get(pk = id_post)
    Comentario.objects.create(usuario=user, post=noti, texto=comentario_content)

    return redirect(reverse_lazy('posts:detalle', kwargs={'pk': id_post}))

# Vistas para CRUD de Comentarios

@login_required
def borrar_comentario(request, pk):
    comentario = get_object_or_404(Comentario, pk=pk)
    # Verificar que el usuario sea el dueño del comentario
    if comentario.usuario == request.user:
        post_pk = comentario.post.pk
        comentario.delete()
        messages.success(request, 'Comentario eliminado correctamente.')
        return redirect('posts:detalle', pk=post_pk)
    else:
        messages.error(request, 'No tienes permiso para eliminar este comentario.')
        return redirect('posts:detalle', pk=comentario.post.pk)

@login_required
def editar_comentario(request, pk):
    comentario = get_object_or_404(Comentario, pk=pk)
    
    if comentario.usuario != request.user:
        messages.error(request, 'No tienes permiso para editar este comentario.')
        return redirect('posts:detalle', pk=comentario.post.pk)
        
    if request.method == 'POST':
        form = ComentarioForm(request.POST, instance=comentario)
        if form.is_valid():
            form.save()
            messages.success(request, 'Comentario actualizado correctamente.')
            return redirect('posts:detalle', pk=comentario.post.pk)
    else:
        form = ComentarioForm(instance=comentario)
        
    return render(request, 'posts/editar_comentario.html', {'form': form, 'comentario': comentario})

# Vistas para CRUD de Posts (Colaboradores)

@login_required
def crear_post(request):
    # Opcional: Verificar permisos de colaborador aquí
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            messages.success(request, 'Artículo creado exitosamente.')
            return redirect('posts:listar')
    else:
        form = PostForm()
    
    return render(request, 'posts/crear_post.html', {'form': form, 'titulo_pagina': 'Crear Nuevo Artículo'})

@login_required
def editar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # Verificar que el usuario sea el autor o superuser
    if post.autor != request.user and not request.user.is_superuser:
        return HttpResponseForbidden("No tienes permiso para editar este artículo.")
        
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artículo actualizado exitosamente.')
            return redirect('posts:detalle', pk=post.pk)
    else:
        form = PostForm(instance=post)
        
    return render(request, 'posts/crear_post.html', {'form': form, 'titulo_pagina': 'Editar Artículo'})

@login_required
def eliminar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # Verificar que el usuario sea el autor o superuser
    if post.autor != request.user and not request.user.is_superuser:
        messages.error(request, "No tienes permiso para eliminar este artículo.")
        return redirect('posts:listar')
        
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Artículo eliminado exitosamente.')
        return redirect('posts:listar')
        
    return render(request, 'posts/eliminar_post.html', {'post': post})

# Formulario de Contacto
def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Gracias por escribirnos! Te responderemos a la brevedad.')
        else:
            messages.error(request, 'Por favor, revisa los datos del formulario.')
        return redirect('posts:listar')
    return redirect('posts:listar')
