from django.contrib import admin

from .models import Compra, DetalleCompra, Proveedor


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ("nit", "nombre", "telefono", "activo")
    search_fields = ("nit", "nombre")


class DetalleInline(admin.TabularInline):
    model = DetalleCompra
    extra = 0
    readonly_fields = ("producto", "cantidad", "costo_unitario", "subtotal")
    can_delete = False


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):
    list_display = ("numero", "proveedor", "fecha", "usuario", "total")
    inlines = [DetalleInline]
