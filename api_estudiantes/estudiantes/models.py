from django.db import models

# Create your models here.

class Estudiante(models.Model):
    Sexo_Select = (
        ('M', 'Masculino'),
        ('F', 'Femenino')
    )

    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    correo = models.EmailField(unique=True)
    sexo = models.CharField(max_length=1, choices=Sexo_Select)

    def __str__(self):
        return self.nombre