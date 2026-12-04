"""Capa de presentación del módulo Compras y Proveedores."""
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render

from apps.usuarios.permisos import permiso_requerido

from . import servicios
from .forms import CompraForm, LineaCompraFormSet, ProveedorEditarForm, ProveedorForm
from .models import Compra, Proveedor


@permiso_requerido("compras.gestionar")
def proveedores(request):
    return render(request, "compras/proveedores.html", {"proveedores": Proveedor.objects.all()})


@permiso_requerido("compras.gestionar")
def crear_proveedor(request):
    form = ProveedorForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            servicios.registrar_proveedor(**form.cleaned_data)
            messages.success(request, "Proveedor registrado.")
            return redirect("compras:proveedores")
        except ValidationError as e:
            form.add_error(None, e)
    return render(request, "formulario.html", {"form": form, "titulo": "Nuevo proveedor"})


@permiso_requerido("compras.gestionar")
def editar_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    inicial = {"nombre": proveedor.nombre, "telefono": proveedor.telefono, "correo": proveedor.correo, "activo": proveedor.activo}
    form = ProveedorEditarForm(request.POST or None, initial=inicial)
    if request.method == "POST" and form.is_valid():
        try:
            servicios.actualizar_proveedor(proveedor, **form.cleaned_data)
            messages.success(request, "Proveedor actualizado.")
            return redirect("compras:proveedores")
        except ValidationError as e:
            form.add_error(None, e)
    return render(request, "formulario.html", {"form": form, "titulo": f"Editar proveedor {proveedor.nit}"})


@permiso_requerido("compras.gestionar")
def lista(request):
    return render(request, "compras/lista.html", {"compras": Compra.objects.select_related("proveedor", "usuario")[:100]})


@permiso_requerido("compras.gestionar")
def nueva(request):
    form = CompraForm(request.POST or None)
    lineas_fs = LineaCompraFormSet(request.POST or None, prefix="l")
    if request.method == "POST" and form.is_valid() and lineas_fs.is_valid():
        lineas = [(f.cleaned_data["producto"], f.cleaned_data["cantidad"], f.cleaned_data["costo_unitario"])
                  for f in lineas_fs if f.cleaned_data.get("producto") and f.cleaned_data.get("cantidad")]
        try:
            compra = servicios.registrar_compra(request.user, form.cleaned_data["proveedor"], lineas,
                                                factura_proveedor=form.cleaned_data["factura_proveedor"])
            messages.success(request, f"Compra {compra.numero} registrada y sumada al inventario.")
            return redirect("compras:detalle", pk=compra.pk)
        except ValidationError as e:
            form.add_error(None, e)
    return render(request, "compras/nueva.html", {"form": form, "lineas": lineas_fs})


@permiso_requerido("compras.gestionar")
def detalle(request, pk):
    compra = get_object_or_404(Compra.objects.select_related("proveedor", "usuario"), pk=pk)
    return render(request, "compras/detalle.html", {"compra": compra, "detalles": compra.detalles.select_related("producto")})
