from django.shortcuts import render
from .models import Tarea

def lista_tareas(request):
    mis_tareas = Tarea.objects.all()
    return render(request, 'tareas/index.html', {'tareas': mis_tareas})