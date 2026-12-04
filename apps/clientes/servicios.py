"""Capa de lógica de negocio del módulo Gestión de Clientes."""
from django.core.exceptions import ValidationError
from django.db.models import Count, Sum

from .models import Cliente


def _limpiar(documento, nombre):
    documento = (documento or "").strip()
    nombre = (nombre or "").strip()
    if not documento:
        raise ValidationError("El documento del cliente es obligatorio.")
    if not nombre:
        raise ValidationError("El nombre del cliente es obligatorio.")
    return documento, nombre


# CL-01 Registrar cliente
def registrar_cliente(*, documento, nombre, telefono="", correo="", direccion=""):
    documento, nombre = _limpiar(documento, nombre)
    if Cliente.objects.filter(documento=documento).exists():
        raise ValidationError(f"Ya existe un cliente con el documento {documento}.")
    return Cliente.objects.create(
        documento=documento, nombre=nombre, telefono=telefono, correo=correo, direccion=direccion
    )


# CL-01 Actualizar cliente (el documento no cambia)
def actualizar_cliente(cliente, *, nombre, telefono="", correo="", direccion="", activo=True):
    _, nombre = _limpiar(cliente.documento, nombre)
    cliente.nombre = nombre
    cliente.telefono = telefono
    cliente.correo = correo
    cliente.direccion = direccion
    cliente.activo = activo
    cliente.save()
    return cliente


def buscar(q=""):
    clientes = Cliente.objects.all()
    q = (q or "").strip()
    if q:
        clientes = clientes.filter(nombre__icontains=q) | clientes.filter(documento__icontains=q)
    return clientes


# CL-02 Consultar historial de compras del cliente
def historial_de_compras(cliente):
    ventas = cliente.ventas.select_related("vendedor").order_by("-fecha", "-id")
    totales = ventas.aggregate(cantidad=Count("id"), total=Sum("total"))
    return ventas, {"cantidad": totales["cantidad"] or 0, "total": totales["total"] or 0}
