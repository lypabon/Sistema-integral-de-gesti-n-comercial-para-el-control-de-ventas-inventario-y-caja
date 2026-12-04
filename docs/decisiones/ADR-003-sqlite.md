# ADR-003. SQLite como base de datos en desarrollo

**Estado:** Aceptada · **Fecha:** 14/11/2026

## Contexto

Cada integrante necesita ejecutar el sistema en su computador sin instalar ni configurar un servidor de base de datos.

## Decisión

Usar SQLite (un archivo `db.sqlite3` que no se sube al repositorio) durante el desarrollo y las pruebas. Toda consulta se hace con el ORM de Django, sin SQL escrito a mano, para poder cambiar a PostgreSQL en producción solo modificando `settings.py`.

## Consecuencias positivas

- Instalación en 4 comandos (ver `SISTEMA.md`), sin servidor aparte.
- Las pruebas crean y destruyen su propia base de datos en segundos.

## Desventajas (trade-off)

- SQLite no maneja bien muchos usuarios escribiendo al mismo tiempo; para varias cajas simultáneas en producción habría que pasar a PostgreSQL.
- SQLite devuelve las sumas con más decimales de la cuenta. Eso causó el defecto del resumen de caja (`14018,2000000000`), corregido el 03/12/2026 redondeando en `caja/servicios.py` y con la prueba `test_cj02_resumen_redondeado_a_centavos`.

## Alternativas descartadas

- **PostgreSQL desde el inicio:** más fiel a producción, pero obliga a cada integrante a instalar y configurar un servidor.
