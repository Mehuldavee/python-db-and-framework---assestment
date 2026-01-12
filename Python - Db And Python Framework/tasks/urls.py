from django.urls import path
from .views import dashboard, add_task

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('add/', add_task, name='add'),
]
