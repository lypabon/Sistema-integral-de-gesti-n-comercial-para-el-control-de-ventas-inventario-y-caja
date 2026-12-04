from django import forms


class ClienteForm(forms.Form):
    documento = forms.CharField(max_length=20, label="Cédula o NIT")
    nombre = forms.CharField(max_length=120)
    telefono = forms.CharField(max_length=20, required=False, label="Teléfono")
    correo = forms.EmailField(required=False)
    direccion = forms.CharField(max_length=150, required=False, label="Dirección")


class ClienteEditarForm(forms.Form):
    nombre = forms.CharField(max_length=120)
    telefono = forms.CharField(max_length=20, required=False, label="Teléfono")
    correo = forms.EmailField(required=False)
    direccion = forms.CharField(max_length=150, required=False, label="Dirección")
    activo = forms.BooleanField(required=False, initial=True)
