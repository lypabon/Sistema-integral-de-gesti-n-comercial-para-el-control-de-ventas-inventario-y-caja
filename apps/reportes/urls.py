from django.urls import path

from . import views

app_name = "reportes"

urlpatterns = [
    path("", views.indice, name="indice"),
    path("ventas/", views.ventas, name="ventas"),
    path("inventario/", views.inventario, name="inventario"),
    path("caja/", views.caja, name="caja"),
]
