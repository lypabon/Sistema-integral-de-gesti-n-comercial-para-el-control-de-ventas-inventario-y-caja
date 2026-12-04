"""Capa de lógica de negocio del módulo Reportes.

Todas las consultas reciben un período [desde, hasta] en fechas locales;
"hasta" incluye el día completo.
"""
from datetime import timedelta
from decimal import ROUND_HALF_UP, Decimal

from django.core.exceptions import ValidationError
from django.db.models import Count, F, Sum
from django.db.models.functions import TruncDate
from django.utils import timezone

from apps.caja.models import Caja, MedioPago
from apps.inventario.servicios import productos_bajo_stock
from apps.productos.models import Producto
from apps.ventas.models import DetalleVenta, Venta

CERO = Decimal("0.00")


def _dinero(valor):
    return Decimal(valor or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def periodo_por_defecto():
    hoy = timezone.localdate()
    return hoy.replace(day=1), hoy


def _rango(desde, hasta):
    if desde is None or hasta is None:
        raise ValidationError("Debe indicar las dos fechas del período.")
    if desde > hasta:
        raise ValidationError("La fecha inicial no puede ser mayor que la final.")
    return desde, hasta + timedelta(days=1)


# RE-01 Reporte de ventas por período
def reporte_ventas(desde, hasta):
    inicio, fin = _rango(desde, hasta)
    ventas = Venta.objects.filter(fecha__date__gte=inicio, fecha__date__lt=fin)
    resumen = ventas.aggregate(cantidad=Count("id"), total=Sum("total"), descuentos=Sum("descuento"), iva=Sum("impuesto"))
    por_medio = {m.label: CERO for m in MedioPago}
    for fila in ventas.values("medio_pago").annotate(t=Sum("total")):
        por_medio[MedioPago(fila["medio_pago"]).label] = _dinero(fila["t"])
    por_dia = [
        {"dia": f["dia"], "cantidad": f["cantidad"], "total": _dinero(f["total"])}
        for f in ventas.annotate(dia=TruncDate("fecha")).values("dia").annotate(cantidad=Count("id"), total=Sum("total")).order_by("dia")
    ]
    por_vendedor = [
        {"vendedor": f["vendedor__username"], "cantidad": f["cantidad"], "total": _dinero(f["total"])}
        for f in ventas.values("vendedor__username").annotate(cantidad=Count("id"), total=Sum("total")).order_by("-total")
    ]
    mas_vendidos = [
        {**f, "total": _dinero(f["total"])}
        for f in DetalleVenta.objects.filter(venta__in=ventas)
        .values("producto__codigo", "producto__nombre")
        .annotate(unidades=Sum("cantidad"), total=Sum("subtotal"))
        .order_by("-unidades", "producto__nombre")[:10]
    ]
    return {
        "cantidad": resumen["cantidad"] or 0,
        "total": _dinero(resumen["total"]),
        "descuentos": _dinero(resumen["descuentos"]),
        "iva": _dinero(resumen["iva"]),
        "por_medio": por_medio,
        "por_dia": por_dia,
        "por_vendedor": por_vendedor,
        "mas_vendidos": mas_vendidos,
    }


# RE-02 Reporte de inventario
def reporte_inventario():
    productos = (
        Producto.objects.filter(activo=True).select_related("categoria", "existencia")
        .annotate(stock=F("existencia__cantidad")).order_by("categoria__nombre", "nombre")
    )
    filas, valor_total, unidades = [], CERO, 0
    for p in productos:
        stock = p.stock or 0
        valor = _dinero(stock * p.precio_venta)
        filas.append({"producto": p, "stock": stock, "valor": valor, "bajo": stock <= p.stock_minimo})
        valor_total += valor
        unidades += stock
    return {"filas": filas, "unidades": unidades, "valor_total": _dinero(valor_total),
            "bajo_stock": list(productos_bajo_stock())}


# RE-03 Reporte de cierres de caja
def reporte_caja(desde, hasta):
    inicio, fin = _rango(desde, hasta)
    cajas = (Caja.objects.filter(estado=Caja.Estado.CERRADA, cerrada_en__date__gte=inicio, cerrada_en__date__lt=fin)
             .select_related("responsable").order_by("cerrada_en"))
    faltantes = sobrantes = CERO
    for c in cajas:
        if c.diferencia < 0:
            faltantes += c.diferencia
        elif c.diferencia > 0:
            sobrantes += c.diferencia
    return {
        "cajas": cajas,
        "cantidad": cajas.count(),
        "con_descuadre": cajas.exclude(diferencia=0).count(),
        "faltantes": _dinero(faltantes),
        "sobrantes": _dinero(sobrantes),
        "neto": _dinero(faltantes + sobrantes),
    }
