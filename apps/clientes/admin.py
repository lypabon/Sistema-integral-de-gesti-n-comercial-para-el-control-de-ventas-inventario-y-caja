from django.contrib import admin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("documento", "nombre", "telefono", "correo", "activo")
    search_fields = ("documento", "nombre")
    list_filter = ("activo",)
