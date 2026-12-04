# ADR-004. Venta, inventario y caja en una sola transacción

**Estado:** Aceptada · **Fecha:** 20/11/2026 · **Funcionalidades:** VE-01, VE-04, IN-02, CJ-02 · **Proceso:** PN-04

## Contexto

Una venta toca tres módulos: crea la venta, descuenta el stock de cada producto y suma el cobro a la caja abierta. Si una de las tres partes falla y las otras no, aparecen justo los problemas que el sistema busca resolver: stock que no coincide con lo vendido o caja descuadrada.

## Decisión

`ventas.servicios.registrar_venta` ejecuta las tres partes dentro de `transaction.atomic`. Si falta stock de un solo producto (`StockInsuficiente`) se deshace todo. El stock se lee con `select_for_update` para que dos ventas al mismo tiempo no vendan la misma unidad. Lo mismo se aplica a las compras (`compras.servicios.registrar_compra`).

## Consecuencias positivas

- Nunca queda una venta sin su salida de inventario ni sin su cobro en caja.
- Comprobado con pruebas: `test_ve01_sin_stock_no_se_registra_nada` (Ventas) y `test_cp02_costo_invalido_no_guarda_nada` (Compras).

## Desventajas (trade-off)

- Mientras se confirma una venta, las filas de existencias de esos productos quedan bloqueadas; otra venta del mismo producto espera unos milisegundos.
- La venta es todo o nada: si un producto no tiene stock, el vendedor debe quitarlo y volver a confirmar; no se puede vender "lo que haya".

## Alternativas descartadas

- **Guardar cada parte por separado y corregir después:** más simple de programar, pero deja descuadres que alguien tendría que encontrar a mano.
