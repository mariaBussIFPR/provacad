from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render



def login_usuario(request):
    if request.method == "POST":
        usuario = request.POST.get("usuario")
        senha = request.POST.get("senha")

        user = authenticate(username=usuario, password=senha)

        if user is not None:
            login(request, user)
            return redirect('bemvindo')
        else:
            messages.error(request, "Usuário ou senha incorretos!")

    return render(request, 'usuarios/login.html')



def registrar_usuario(request):
    if request.method == "POST":
        usuario = request.POST.get("usuario")
        email = request.POST.get("email")
        senha = request.POST.get("senha")

        if User.objects.filter(username=usuario).exists():
            messages.error(request, "Usuário já existe!")
        else:
            User.objects.create_user(username=usuario, email=email, password=senha)
            messages.success(request, "Usuário registrado com sucesso!")
            return redirect("login")

    return render(request, "usuarios/registrar.html")


def bemvindo(request):
    return render(request, "usuarios/bemvindo.html")
