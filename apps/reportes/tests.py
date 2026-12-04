from datetime import timedelta
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.caja import servicios as caja_srv
from apps.caja.models import MedioPago
from apps.inventario import servicios as inv_srv
from apps.productos.models import Categoria, Producto
from apps.usuarios.models import Rol, Usuario
from apps.ventas import servicios as ventas_srv

from . import servicios

D = Decimal


@override_settings(VENTAS_IVA="0.19", VENTAS_DESCUENTO_MAX="10")
class ReportesTest(TestCase):
    def setUp(self):
        cat = Categoria.objects.create(nombre="Papelería")
        self.cuaderno = Producto.objects.create(codigo="C1", nombre="Cuaderno", categoria=cat, precio_venta=D("3000"), stock_minimo=5)
        self.lapiz = Producto.objects.create(codigo="L1", nombre="Lápiz", categoria=cat, precio_venta=D("1000"), stock_minimo=2)
        inv_srv.registrar_entrada(self.cuaderno, 10, motivo="Compra")
        inv_srv.registrar_entrada(self.lapiz, 10, motivo="Compra")
        self.vend = Usuario.objects.create_user("vend", password="x", rol=Rol.VENDEDOR)
        self.admin = Usuario.objects.create_user("admin", password="x", rol=Rol.ADMINISTRADOR)
        self.caja = caja_srv.abrir_caja(self.vend, D("50000"))
        ventas_srv.registrar_venta(self.vend, [(self.cuaderno, 2)], medio_pago=MedioPago.EFECTIVO, monto_recibido=D("10000"))
        ventas_srv.registrar_venta(self.vend, [(self.lapiz, 5), (self.cuaderno, 1)], medio_pago=MedioPago.TARJETA)
        self.hoy = timezone.localdate()

    def test_re01_totales_del_periodo(self):
        r = servicios.reporte_ventas(self.hoy, self.hoy)
        # 6.000 + 19 % = 7.140 ; 8.000 + 19 % = 9.520
        self.assertEqual(r["cantidad"], 2)
        self.assertEqual(r["total"], D("16660.00"))
        self.assertEqual(r["por_medio"]["Efectivo"], D("7140.00"))
        self.assertEqual(r["por_medio"]["Tarjeta"], D("9520.00"))
        self.assertEqual(r["por_medio"]["Transferencia"], D("0.00"))

    def test_re01_mas_vendidos_y_por_vendedor(self):
        r = servicios.reporte_ventas(self.hoy, self.hoy)
        self.assertEqual(r["mas_vendidos"][0]["producto__nombre"], "Lápiz")
        self.assertEqual(r["mas_vendidos"][0]["unidades"], 5)
        self.assertEqual(r["por_vendedor"][0]["vendedor"], "vend")
        self.assertEqual(len(r["por_dia"]), 1)

    def test_re01_periodo_sin_ventas(self):
        ayer = self.hoy - timedelta(days=1)
        r = servicios.reporte_ventas(ayer, ayer)
        self.assertEqual((r["cantidad"], r["total"]), (0, D("0.00")))

    def test_re01_periodo_invertido_se_rechaza(self):
        with self.assertRaises(ValidationError):
            servicios.reporte_ventas(self.hoy, self.hoy - timedelta(days=1))

    def test_re02_inventario_valorizado_y_bajo_stock(self):
        r = servicios.reporte_inventario()
        # cuaderno: 7 x 3.000 = 21.000 ; lápiz: 5 x 1.000 = 5.000
        self.assertEqual(r["unidades"], 12)
        self.assertEqual(r["valor_total"], D("26000.00"))
        self.assertEqual([p.codigo for p in r["bajo_stock"]], [])
        inv_srv.registrar_salida(self.cuaderno, 3, motivo="Daño")
        self.assertEqual([p.codigo for p in servicios.reporte_inventario()["bajo_stock"]], ["C1"])

    def test_re03_cierres_con_descuadre(self):
        caja_srv.cerrar_caja(self.caja, D("57000"), observacion="Faltó sencillo")
        r = servicios.reporte_caja(self.hoy, self.hoy)
        # esperado 50.000 + 7.140 = 57.140 → faltan 140
        self.assertEqual(r["cantidad"], 1)
        self.assertEqual(r["con_descuadre"], 1)
        self.assertEqual(r["faltantes"], D("-140.00"))
        self.assertEqual(r["neto"], D("-140.00"))

    def test_re_pantallas_para_administrador(self):
        self.client.login(username="admin", password="x")
        for nombre in ("indice", "ventas", "inventario", "caja"):
            self.assertEqual(self.client.get(reverse(f"reportes:{nombre}")).status_code, 200, nombre)
        r = self.client.get(reverse("reportes:ventas"), {"desde": self.hoy.isoformat(), "hasta": self.hoy.isoformat()})
        self.assertContains(r, "16660,00")

    def test_re_vendedor_no_ve_reportes(self):
        self.client.login(username="vend", password="x")
        self.assertEqual(self.client.get(reverse("reportes:ventas")).status_code, 403)
