"""Capa de lógica de negocio del módulo Compras y Proveedores.

Una compra se registra completa o no se registra: la compra, sus líneas y la
entrada al inventario de cada producto quedan en una sola transacción.
"""
from collections import OrderedDict
from decimal import ROUND_HALF_UP, Decimal

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.inventario import servicios as inv_srv

from .models import Compra, DetalleCompra, Proveedor

CENTAVO = Decimal("0.01")


def _redondear(valor):
    return Decimal(valor).quantize(CENTAVO, rounding=ROUND_HALF_UP)


# CP-01 Registrar proveedor
def registrar_proveedor(*, nit, nombre, telefono="", correo=""):
    nit = (nit or "").strip()
    nombre = (nombre or "").strip()
    if not nit or not nombre:
        raise ValidationError("El NIT y el nombre del proveedor son obligatorios.")
    if Proveedor.objects.filter(nit=nit).exists():
        raise ValidationError(f"Ya existe un proveedor con el NIT {nit}.")
    return Proveedor.objects.create(nit=nit, nombre=nombre, telefono=telefono, correo=correo)


def actualizar_proveedor(proveedor, *, nombre, telefono="", correo="", activo=True):
    nombre = (nombre or "").strip()
    if not nombre:
        raise ValidationError("El nombre del proveedor es obligatorio.")
    proveedor.nombre, proveedor.telefono, proveedor.correo, proveedor.activo = nombre, telefono, correo, activo
    proveedor.save()
    return proveedor


def _agrupar(lineas):
    """lineas: lista de (producto, cantidad, costo_unitario)."""
    agrupadas = OrderedDict()
    for producto, cantidad, costo in lineas:
        if cantidad is None or int(cantidad) <= 0:
            raise ValidationError("Cada producto debe tener una cantidad mayor que cero.")
        if costo is None or Decimal(costo) <= 0:
            raise ValidationError(f"El costo de {producto.nombre} debe ser mayor que cero.")
        if producto in agrupadas and agrupadas[producto][1] != Decimal(costo):
            raise ValidationError(f"{producto.nombre} aparece dos veces con costos distintos.")
        cant = agrupadas.get(producto, (0, None))[0] + int(cantidad)
        agrupadas[producto] = (cant, Decimal(costo))
    if not agrupadas:
        raise ValidationError("La compra debe tener al menos un producto.")
    return [(p, c, costo) for p, (c, costo) in agrupadas.items()]


def _siguiente_numero():
    ultima = Compra.objects.select_for_update().order_by("-id").first()
    siguiente = (int(ultima.numero.split("-")[1]) + 1) if ultima else 1
    return f"C-{siguiente:06d}"


# CP-02 Registrar compra (entrada de mercancía)
@transaction.atomic
def registrar_compra(usuario, proveedor, lineas, *, factura_proveedor=""):
    if proveedor is None or not proveedor.activo:
        raise ValidationError("Debe elegir un proveedor activo.")
    lineas = _agrupar(lineas)
    total = _redondear(sum((c * costo for _, c, costo in lineas), Decimal("0")))
    numero = _siguiente_numero()
    compra = Compra.objects.create(
        numero=numero, proveedor=proveedor, factura_proveedor=(factura_proveedor or "").strip(),
        usuario=usuario, total=total,
    )
    for producto, cantidad, costo in lineas:
        DetalleCompra.objects.create(
            compra=compra, producto=producto, cantidad=cantidad,
            costo_unitario=_redondear(costo), subtotal=_redondear(costo * cantidad),
        )
        inv_srv.registrar_entrada(producto, cantidad, motivo=f"Compra a {proveedor.nombre}", usuario=usuario, referencia=numero)
    return compra
