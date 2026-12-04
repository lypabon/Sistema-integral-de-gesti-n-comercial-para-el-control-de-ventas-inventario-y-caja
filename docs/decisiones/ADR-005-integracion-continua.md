# ADR-005. Pruebas automáticas y revisión por pull request antes de integrar

**Estado:** Aceptada · **Fecha:** 03/12/2026 · **Origen:** problemas 1, 2 y 6 del Punto 4; mejoras M2 y M3 del Punto 8

## Contexto

Hasta el 20/11/2026 todos los cambios se subían directo a `main`, sin revisión y sin ejecutar las pruebas: 0 pull requests y 2 errores publicados en 9 commits (22,2 %).

## Decisión

- `.github/workflows/pruebas.yml` ejecuta `manage.py check`, las 68 pruebas y la cobertura (mínimo 85 %) en cada push y pull request a `main`.
- `main` queda protegida: todo cambio entra por pull request, con 1 aprobación de otra integrante y la ejecución de pruebas en verde.
- La plantilla `.github/pull_request_template.md` obliga a indicar requisito, pruebas y revisora.

## Consecuencias positivas

- Un error se detecta en los 3 a 4 minutos que tarda la ejecución (la primera tardó 3 min 23 s), no días después.
- Queda evidencia de quién revisó cada cambio (indicador I-02).

## Desventajas (trade-off)

- Cada cambio tarda más en llegar a `main`: hay que esperar la ejecución y a que otra integrante revise.
- Si la revisora no está disponible, el cambio se queda esperando; por eso la rotación de revisoras está en `CONTRIBUTING.md`.

## Alternativas descartadas

- **Probar a mano antes de subir:** depende de que cada persona se acuerde; fue lo que falló hasta el 20/11.
