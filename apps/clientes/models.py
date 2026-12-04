"""Capa de persistencia del módulo Gestión de Clientes (CL-01 y CL-02)."""
from django.db import models


class Cliente(models.Model):
    """CL-01: persona o empresa a la que se le vende. No se borra: se inactiva."""

    documento = models.CharField(max_length=20, unique=True, help_text="Cédula o NIT.")
    nombre = models.CharField(max_length=120)
    telefono = models.CharField(max_length=20, blank=True)
    correo = models.EmailField(blank=True)
    direccion = models.CharField(max_length=150, blank=True)
    activo = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.documento} - {self.nombre}"
