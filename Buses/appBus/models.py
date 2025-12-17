from django.db import models

class UserProfile(models.Model):
    # Campos existentes
    usuario = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='Nombre de Usuario'
    )
    nombre_completo = models.CharField(
        max_length=100,
        verbose_name='Nombre Completo'
    )
    edad = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='Edad'
    )