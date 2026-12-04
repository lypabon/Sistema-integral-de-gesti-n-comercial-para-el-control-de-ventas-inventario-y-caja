from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from apps.inventario import servicios as inv_srv
from apps.inventario.models import MovimientoInventario
from apps.productos.models import Categoria, Producto
from apps.usuarios.models import Rol, Usuario

from . import servicios
from .models import Compra

D = Decimal


class ComprasTest(TestCase):
    def setUp(self):
        cat = Categoria.objects.create(nombre="Papelería")
        self.cuaderno = Producto.objects.create(codigo="C1", nombre="Cuaderno", categoria=cat, precio_venta=D("3000"))
        self.lapiz = Producto.objects.create(codigo="L1", nombre="Lápiz", categoria=cat, precio_venta=D("1000"))
        self.bodega = Usuario.objects.create_user("bod", password="x", rol=Rol.BODEGA)
        self.prov = servicios.registrar_proveedor(nit="900123456-1", nombre="Distribuidora Andina")

    def test_cp01_nit_no_se_repite(self):
        with self.assertRaises(ValidationError):
            servicios.registrar_proveedor(nit="900123456-1", nombre="Otro")

    def test_cp01_actualizar_proveedor(self):
        servicios.actualizar_proveedor(self.prov, nombre="Distribuidora Andina SAS", activo=False)
        self.prov.refresh_from_db()
        self.assertFalse(self.prov.activo)

    def test_cp02_compra_suma_inventario(self):
        compra = servicios.registrar_compra(self.bodega, self.prov, [(self.cuaderno, 10, D("1800")), (self.lapiz, 20, D("400"))])
        self.assertEqual(compra.numero, "C-000001")
        self.assertEqual(compra.total, D("26000"))
        self.assertEqual(inv_srv.stock_de(self.cuaderno), 10)
        self.assertEqual(inv_srv.stock_de(self.lapiz), 20)
        mov = MovimientoInventario.objects.filter(referencia="C-000001")
        self.assertEqual(mov.count(), 2)

    def test_cp02_lineas_repetidas_se_unen(self):
        compra = servicios.registrar_compra(self.bodega, self.prov, [(self.cuaderno, 2, D("1800")), (self.cuaderno, 3, D("1800"))])
        self.assertEqual(compra.detalles.count(), 1)
        self.assertEqual(inv_srv.stock_de(self.cuaderno), 5)

    def test_cp02_costo_invalido_no_guarda_nada(self):
        with self.assertRaises(ValidationError):
            servicios.registrar_compra(self.bodega, self.prov, [(self.cuaderno, 5, D("1800")), (self.lapiz, 5, D("0"))])
        self.assertEqual(Compra.objects.count(), 0)
        self.assertEqual(inv_srv.stock_de(self.cuaderno), 0)

    def test_cp02_proveedor_inactivo_se_rechaza(self):
        servicios.actualizar_proveedor(self.prov, nombre=self.prov.nombre, activo=False)
        with self.assertRaises(ValidationError):
            servicios.registrar_compra(self.bodega, self.prov, [(self.cuaderno, 1, D("1800"))])

    def test_cp02_compra_desde_la_pantalla(self):
        self.client.login(username="bod", password="x")
        datos = {"proveedor": self.prov.pk, "factura_proveedor": "FE-77",
                 "l-TOTAL_FORMS": "2", "l-INITIAL_FORMS": "0", "l-MIN_NUM_FORMS": "0", "l-MAX_NUM_FORMS": "1000",
                 "l-0-producto": self.cuaderno.pk, "l-0-cantidad": "4", "l-0-costo_unitario": "1800",
                 "l-1-producto": "", "l-1-cantidad": "", "l-1-costo_unitario": ""}
        r = self.client.post(reverse("compras:nueva"), datos)
        self.assertEqual(r.status_code, 302)
        self.assertEqual(inv_srv.stock_de(self.cuaderno), 4)

    def test_cp_vendedor_no_registra_compras(self):
        Usuario.objects.create_user("vend", password="x", rol=Rol.VENDEDOR)
        self.client.login(username="vend", password="x")
        self.assertEqual(self.client.get(reverse("compras:nueva")).status_code, 403)
