from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from apps.caja import servicios as caja_srv
from apps.caja.models import MedioPago
from apps.inventario import servicios as inv_srv
from apps.productos.models import Categoria, Producto
from apps.usuarios.models import Rol, Usuario
from apps.ventas import servicios as ventas_srv

from . import servicios

D = Decimal


class ClientesTest(TestCase):
    def setUp(self):
        self.cliente = servicios.registrar_cliente(documento="1098765432", nombre="Ana Gómez", telefono="3001234567")

    def test_cl01_registrar_cliente(self):
        self.assertEqual(self.cliente.nombre, "Ana Gómez")
        self.assertTrue(self.cliente.activo)

    def test_cl01_documento_no_se_repite(self):
        with self.assertRaises(ValidationError):
            servicios.registrar_cliente(documento="1098765432", nombre="Otra persona")

    def test_cl01_nombre_obligatorio(self):
        with self.assertRaises(ValidationError):
            servicios.registrar_cliente(documento="123", nombre="  ")

    def test_cl01_actualizar_e_inactivar(self):
        servicios.actualizar_cliente(self.cliente, nombre="Ana María Gómez", activo=False)
        self.cliente.refresh_from_db()
        self.assertEqual(self.cliente.nombre, "Ana María Gómez")
        self.assertFalse(self.cliente.activo)

    def test_cl01_buscar_por_nombre_o_documento(self):
        servicios.registrar_cliente(documento="900123", nombre="Papelería El Centro")
        self.assertEqual(servicios.buscar("ana").count(), 1)
        self.assertEqual(servicios.buscar("900").count(), 1)

    def test_cl02_historial_de_compras(self):
        cat = Categoria.objects.create(nombre="Papelería")
        prod = Producto.objects.create(codigo="C1", nombre="Cuaderno", categoria=cat, precio_venta=D("1000"))
        inv_srv.registrar_entrada(prod, 10, motivo="Compra")
        vend = Usuario.objects.create_user("vend", password="x", rol=Rol.VENDEDOR)
        caja_srv.abrir_caja(vend, D("0"))
        ventas_srv.registrar_venta(vend, [(prod, 2)], medio_pago=MedioPago.TARJETA, cliente=self.cliente)
        ventas_srv.registrar_venta(vend, [(prod, 1)], medio_pago=MedioPago.TARJETA)
        ventas, totales = servicios.historial_de_compras(self.cliente)
        self.assertEqual(totales["cantidad"], 1)
        self.assertEqual(totales["total"], D("2380"))

    def test_cl_bodega_no_gestiona_clientes(self):
        Usuario.objects.create_user("bod", password="x", rol=Rol.BODEGA)
        self.client.login(username="bod", password="x")
        self.assertEqual(self.client.get(reverse("clientes:lista")).status_code, 403)

    def test_cl_vendedor_ve_la_lista(self):
        Usuario.objects.create_user("v2", password="x", rol=Rol.VENDEDOR)
        self.client.login(username="v2", password="x")
        r = self.client.get(reverse("clientes:lista"))
        self.assertContains(r, "Ana Gómez")
