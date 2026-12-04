"""Capa de presentación del módulo Gestión de Clientes."""
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render

from apps.usuarios.permisos import permiso_requerido

from . import servicios
from .forms import ClienteEditarForm, ClienteForm
from .models import Cliente


@permiso_requerido("clientes.gestionar")
def lista(request):
    q = request.GET.get("q", "")
    return render(request, "clientes/lista.html", {"clientes": servicios.buscar(q), "q": q})


@permiso_requerido("clientes.gestionar")
def crear(request):
    form = ClienteForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            servicios.registrar_cliente(**form.cleaned_data)
            messages.success(request, "Cliente registrado.")
            return redirect("clientes:lista")
        except ValidationError as e:
            form.add_error(None, e)
    return render(request, "formulario.html", {"form": form, "titulo": "Nuevo cliente"})


@permiso_requerido("clientes.gestionar")
def editar(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    inicial = {"nombre": cliente.nombre, "telefono": cliente.telefono, "correo": cliente.correo,
               "direccion": cliente.direccion, "activo": cliente.activo}
    form = ClienteEditarForm(request.POST or None, initial=inicial)
    if request.method == "POST" and form.is_valid():
        try:
            servicios.actualizar_cliente(cliente, **form.cleaned_data)
            messages.success(request, "Cliente actualizado.")
            return redirect("clientes:historial", pk=cliente.pk)
        except ValidationError as e:
            form.add_error(None, e)
    return render(request, "formulario.html", {"form": form, "titulo": f"Editar cliente {cliente.documento}"})


@permiso_requerido("clientes.gestionar")
def historial(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    ventas, totales = servicios.historial_de_compras(cliente)
    return render(request, "clientes/historial.html", {"cliente": cliente, "ventas": ventas, "totales": totales})
