"""Capa de persistencia del módulo Compras y Proveedores (CP-01 y CP-02)."""
from django.conf import settings
from django.db import models

from apps.productos.models import Producto


class Proveedor(models.Model):
    """CP-01: empresa o persona que le vende mercancía al negocio."""

    nit = models.CharField(max_length=20, unique=True, verbose_name="NIT")
    nombre = models.CharField(max_length=120)
    telefono = models.CharField(max_length=20, blank=True)
    correo = models.EmailField(blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nombre"]
        verbose_name_plural = "proveedores"

    def __str__(self):
        return f"{self.nit} - {self.nombre}"


class Compra(models.Model):
    """CP-02: mercancía recibida de un proveedor. Cada línea entra al inventario."""

    numero = models.CharField(max_length=20, unique=True)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT, related_name="compras")
    factura_proveedor = models.CharField(max_length=40, blank=True, help_text="Número de la factura del proveedor.")
    fecha = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="compras")
    total = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        ordering = ["-fecha", "-id"]

    def __str__(self):
        return f"{self.numero} · {self.proveedor.nombre}"


class DetalleCompra(models.Model):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name="detalles")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    costo_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre}"
