from django.contrib import admin
from django.urls import path
from tareas.views import lista_tareas

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lista_tareas, name='inicio'),
]