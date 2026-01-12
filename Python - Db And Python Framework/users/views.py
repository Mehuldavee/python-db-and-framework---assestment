from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def login_view(request):
    if request.method == "POST":
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(username=u,password=p)
        if user:
            login(request,user)
            return redirect('dashboard')
    return render(request,'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')
