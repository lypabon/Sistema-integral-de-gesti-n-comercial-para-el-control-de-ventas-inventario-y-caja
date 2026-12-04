from django import forms

from apps.productos.models import Producto

from .models import Proveedor


class ProveedorForm(forms.Form):
    nit = forms.CharField(max_length=20, label="NIT")
    nombre = forms.CharField(max_length=120)
    telefono = forms.CharField(max_length=20, required=False, label="Teléfono")
    correo = forms.EmailField(required=False)


class ProveedorEditarForm(forms.Form):
    nombre = forms.CharField(max_length=120)
    telefono = forms.CharField(max_length=20, required=False, label="Teléfono")
    correo = forms.EmailField(required=False)
    activo = forms.BooleanField(required=False, initial=True)


class CompraForm(forms.Form):
    proveedor = forms.ModelChoiceField(queryset=Proveedor.objects.filter(activo=True))
    factura_proveedor = forms.CharField(max_length=40, required=False, label="Factura del proveedor")


class LineaCompraForm(forms.Form):
    producto = forms.ModelChoiceField(queryset=Producto.objects.filter(activo=True), required=False)
    cantidad = forms.IntegerField(min_value=1, required=False)
    costo_unitario = forms.DecimalField(max_digits=12, decimal_places=2, min_value=0.01, required=False, label="Costo unitario")


LineaCompraFormSet = forms.formset_factory(LineaCompraForm, extra=5)
