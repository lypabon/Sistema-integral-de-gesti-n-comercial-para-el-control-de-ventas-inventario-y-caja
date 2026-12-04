"""Capa de presentación del módulo Reportes."""
from django.shortcuts import render

from apps.usuarios.permisos import permiso_requerido

from . import servicios
from .forms import PeriodoForm


def _periodo(request):
    desde, hasta = servicios.periodo_por_defecto()
    form = PeriodoForm(request.GET or None, initial={"desde": desde, "hasta": hasta})
    if request.GET and form.is_valid():
        desde, hasta = form.cleaned_data["desde"], form.cleaned_data["hasta"]
    elif not request.GET:
        form = PeriodoForm(initial={"desde": desde, "hasta": hasta})
    return form, desde, hasta


@permiso_requerido("reportes.consultar")
def indice(request):
    return render(request, "reportes/indice.html")


@permiso_requerido("reportes.consultar")
def ventas(request):
    form, desde, hasta = _periodo(request)
    datos = servicios.reporte_ventas(desde, hasta)
    return render(request, "reportes/ventas.html", {"form": form, "desde": desde, "hasta": hasta, "r": datos})


@permiso_requerido("reportes.consultar")
def inventario(request):
    return render(request, "reportes/inventario.html", {"r": servicios.reporte_inventario()})


@permiso_requerido("reportes.consultar")
def caja(request):
    form, desde, hasta = _periodo(request)
    datos = servicios.reporte_caja(desde, hasta)
    return render(request, "reportes/caja.html", {"form": form, "desde": desde, "hasta": hasta, "r": datos})
