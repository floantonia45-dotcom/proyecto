from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Receta, Articulo


# =========================
# PÁGINA PRINCIPAL
# =========================
def index1(request):
    return render(request, 'index1.html')


# =========================
# LOGIN
# =========================
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # Buscar usuario por email
            user_obj = User.objects.get(email=email)
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect('index5')  # login exitoso
        except User.DoesNotExist:
            pass

        # Login fallido
        return render(request, 'login.html', {
            'error': 'Credenciales incorrectas'
        })

    return render(request, 'login.html')


# =========================
# REGISTRO
# =========================
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Validaciones básicas
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'El usuario ya existe'
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {
                'error': 'El email ya está registrado'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')  # después de registrarse → login

    return render(request, 'register.html')


# =========================
# LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect('index1')


# =========================
# PÁGINAS GENERALES
# =========================
def index3(request):
    return render(request, 'index3.html')  # historia


def index4(request):
    recetas = Receta.objects.all()
    comidas = recetas.filter(tipo='comida')
    batidos = recetas.filter(tipo='batido')
    return render(request, 'index4.html', {
        'comidas': comidas,
        'batidos': batidos
    })


# =========================
# RECETAS DEL USUARIO
# =========================
@login_required
def index5(request):
    recetas_usuario = Receta.objects.filter(usuario=request.user)
    return render(request, 'index5.html', {
        'recetas': recetas_usuario
    })


# =========================
# PÁGINAS PROTEGIDAS
# =========================
@login_required
def index6(request):
    return render(request, 'index6.html')


@login_required
def index7(request):
    return render(request, 'index7.html')


@login_required(login_url='register')
def index8(request, id=None):
    receta = None

    # Si viene id (edición)
    if id:
        receta = get_object_or_404(Receta, id=id, usuario=request.user)

    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        imagen_url = request.POST.get('imagenUrl')
        ingredientes = request.POST.get('ingredientes')
        preparacion = request.POST.get('preparacion')

        if receta:
            # Editar receta existente
            receta.titulo = nombre
            receta.imagen_url = imagen_url
            receta.ingredientes = ingredientes
            receta.preparacion = preparacion
            receta.save()
        else:
            # Crear receta nueva
            Receta.objects.create(
                titulo=nombre,
                tipo='batido',
                imagen_url=imagen_url,
                ingredientes=ingredientes,
                preparacion=preparacion,
                usuario=request.user
            )

        return redirect('index5')

    return render(request, 'editar_receta.html', {
        'receta': receta
    })



@login_required
def index9(request):
    return render(request, 'index9.html')


# =========================
# CRUD RECETAS
# =========================

@login_required
def confirmar_eliminar(request, id):
    receta = get_object_or_404(Receta, id=id, usuario=request.user)
    return render(request, "index9.html", {
        "receta": receta
    })


@login_required
def eliminar_receta(request, id):
    receta = get_object_or_404(Receta, id=id, usuario=request.user)

    if request.method == "POST":
        receta.delete()

    return redirect('index5')


# =========================
# ROUTER CREAR
# =========================
def crear_router(request):
    if request.user.is_authenticated:
        # Usuario autenticado → redirige a la página para crear receta
        return redirect('index5')  # o la url que uses para crear receta
    else:
        # Usuario NO autenticado → redirige a la página de registro
        return redirect('register')
