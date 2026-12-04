# ADR-001. Arquitectura en tres capas con un módulo por aplicación

**Estado:** Aceptada · **Fecha:** 14/11/2026 · **Funcionalidades:** las 24

## Contexto

El sistema tiene 8 módulos (Productos, Inventario, Ventas, Clientes, Compras, Caja, Reportes y Usuarios) que repartimos entre tres integrantes. Necesitábamos que cada una pudiera trabajar en su módulo sin pisar el código de las otras y que las reglas de negocio (cálculo de IVA, cuadre de caja, descuento de stock) no quedaran mezcladas con las pantallas.

## Decisión

Tres capas dentro de cada módulo:

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Presentación | `views.py`, `forms.py`, `templates/` | Recibir datos y mostrar resultados |
| Lógica de negocio | `servicios.py`, `permisos.py` | Reglas y validaciones |
| Persistencia | `models.py` | Tablas y relaciones |

Cada módulo es una aplicación de Django dentro de `apps/`. Un módulo usa a otro solo a través de su `servicios.py` (por ejemplo, Ventas llama a `inventario.servicios.registrar_salida` y a `caja.servicios.registrar_cobro_de_venta`).

## Consecuencias positivas

- Las reglas se prueban sin abrir el navegador: 68 pruebas llaman directamente a los servicios.
- Cada integrante es dueña de una carpeta; los cambios de una no tocan los archivos de otra.
- Cambiar una pantalla no cambia una regla de negocio.

## Desventajas (trade-off)

- Más archivos por módulo (al menos 6) que una aplicación de un solo archivo.
- Hay que respetar la regla de llamar solo a `servicios.py`; nada en Django lo impide, así que se revisa en el pull request.

## Alternativas descartadas

- **Todo en un solo módulo:** más rápido al inicio, pero imposible de repartir entre tres personas.
- **Microservicios:** demasiada infraestructura para un comercio pequeño y un equipo de tres.
