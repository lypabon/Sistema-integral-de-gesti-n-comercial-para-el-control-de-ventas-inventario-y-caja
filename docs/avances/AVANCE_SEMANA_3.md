# Avance Semana 3 — PHVA, mejora continua y sistema completo

**Responsables:** Leidy Pabón, Liseth Martínez, Jannin Méndez

## Qué se entregó

| Entregable | Responsable | Estado |
|---|---|---|
| Punto 6. Ciclo PHVA aplicado a los problemas del diagnóstico | Liseth | Completo |
| Punto 8. Propuesta de mejora continua y decisiones de arquitectura | Leidy | Completo |
| Documento final del parcial (8 apartados) | Leidy | Completo |
| Módulo Gestión de Clientes (CL-01, CL-02) | Liseth | Funcionando |
| Módulo Compras y Proveedores (CP-01, CP-02) | Liseth | Funcionando |
| Módulo Reportes (RE-01 a RE-03) | Leidy | Funcionando |
| Pruebas automáticas en GitHub Actions y plantilla de pull request | Jannin | Configurado |
| Corrección del redondeo en el resumen de caja (CJ-02) | Leidy | Corregido con prueba |

## Estado del sistema

| Medida | Semana 1 | Semana 2 | Semana 3 |
|---|---|---|---|
| Módulos funcionando | 2 de 8 | 5 de 8 | 8 de 8 |
| Funcionalidades con código y prueba | 6 de 24 (25 %) | 17 de 24 (70,8 %) | 24 de 24 (100 %) |
| Pruebas automáticas aprobadas | 14 de 14 | 43 de 43 | 68 de 68 |
| Cobertura de pruebas | 82,6 % | 84,9 % | 86,3 % |
| Pruebas en integración continua | No | No | Sí |

## Qué hace cada módulo nuevo

- **Clientes:** registro con cédula o NIT sin repetir, edición e inactivación, búsqueda y el historial de compras de cada cliente. En la pantalla de venta se puede elegir el cliente (es opcional).
- **Compras:** registro de proveedores y de compras con varias líneas. Al guardar la compra, cada producto entra al inventario con la referencia de la compra. Si una línea está mal, no se guarda nada.
- **Reportes:** ventas por período (totales, por medio de pago, por día, por vendedor y productos más vendidos), inventario valorizado con los productos en bajo stock, y cierres de caja con faltantes y sobrantes. Solo los ve el administrador.

## Pendiente

- Revisión cruzada por pull request: cada cambio nuevo entra por una rama y lo aprueba una integrante distinta a la autora.
