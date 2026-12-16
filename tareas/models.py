from django.db import models

class Tarea(models.Model):
    materia = models.CharField(max_length=50)
    descripcion = models.TextField()
    entregada = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.materia}: {self.descripcion}"