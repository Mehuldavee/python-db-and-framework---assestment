from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request,'dashboard.html',{'tasks':tasks})

@login_required
def add_task(request):
    if request.method=="POST":
        Task.objects.create(
            title=request.POST['title'],
            description=request.POST['desc'],
            priority=request.POST['priority'],
            due_date=request.POST['due'],
            assigned_to=request.user
        )
        return redirect('dashboard')
    return render(request,'add_task.html')
