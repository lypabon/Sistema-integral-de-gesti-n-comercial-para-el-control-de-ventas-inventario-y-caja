# Indicadores del proceso

Registro de los 10 indicadores del Punto 7 del Parcial 3. Se recalculan cada viernes antes de la reunión de revisión (plan de revisión del Punto 8).

**Responsable de la medición:** Jannin · **Fuentes:** `git log`, pestañas Pull requests, Issues y Actions de GitHub, `coverage report`.

## Medición

| # | Indicador | Fórmula | 20/11/2026 | 03/12/2026 | Meta | ¿Cumple? |
|---|---|---|---|---|---|---|
| I-01 | Concentración del aporte | Commits de la integrante con más commits ÷ total de commits × 100 | 9 ÷ 9 = 100 % | 13 ÷ 13 = 100 % | ≤ 50 % | No |
| I-02 | Cambios revisados | Pull requests aprobados por otra integrante ÷ cambios integrados a main × 100 | 0 ÷ 9 = 0 % | 0 ÷ 13 = 0 % | 100 % | No |
| I-03 | Commits con convención | Commits con formato `tipo(alcance):` ÷ total de commits × 100 | 4 ÷ 9 = 44,4 % | 8 ÷ 13 = 61,5 % | ≥ 90 % | No |
| I-04 | Trazabilidad de tareas | Actividades del plan registradas como issue ÷ actividades del plan × 100 | 0 ÷ 18 = 0 % | 18 ÷ 18 = 100 % | 100 % | Sí |
| I-05 | Cumplimiento del roadmap | Actividades terminadas ÷ actividades que debían terminar a la fecha × 100 | 4 ÷ 4 = 100 % | 14 ÷ 15 = 93,3 % | ≥ 90 % | Sí |
| I-06 | Frecuencia de integración | Días con al menos un commit ÷ días del periodo × 100 | 2 ÷ 8 = 25 % | 4 ÷ 21 = 19,0 % | ≥ 60 % | No |
| I-07 | Pruebas aprobadas | Pruebas exitosas ÷ pruebas ejecutadas × 100 | 43 ÷ 43 = 100 % | 68 ÷ 68 = 100 % | 100 % | Sí |
| I-08 | Cobertura de pruebas | Sentencias ejecutadas ÷ sentencias totales × 100 (sin migraciones) | 905 ÷ 1.066 = 84,9 % | 1.421 ÷ 1.646 = 86,3 % | ≥ 90 % | No |
| I-09 | Avance funcional | Funcionalidades con código y prueba ÷ 24 × 100 | 17 ÷ 24 = 70,8 % | 24 ÷ 24 = 100 % | ≥ 87,5 % | Sí |
| I-10 | Retrabajo | Commits que deshacen o corrigen uno anterior ÷ total de commits × 100 | 1 ÷ 9 = 11,1 % | 2 ÷ 13 = 15,4 % | ≤ 5 % | No |

**Resultado del 03/12/2026:** 4 de 10 metas cumplidas (I-04, I-05, I-07 e I-09); el 20/11 eran 2 de 10.

## Cómo se calculó cada valor del 03/12/2026

- **I-01, I-03, I-06 e I-10:** `git log --format='%h|%an|%ad|%s' --date=short` sobre `main`: 13 commits, todos de lypabon, en 4 días distintos entre el 13/11 y el 03/12 (21 días). Commits con convención: b9647c1, 5532d70, 4f7e1df, 44a68a0, f16811e, 8b7b03c, fb0478a y f7588be. Retrabajo: 6618a34 (borra un archivo subido por error) y 8b7b03c (corrige el redondeo de caja).
- **I-02:** ningún cambio de `main` fue aprobado por otra integrante. El pull request #1 lo fusionó la misma autora.
- **I-04:** issues #3 a #20, una por cada actividad de `PLAN_DE_TRABAJO.md`.
- **I-05:** 14 de las 15 actividades de `ROADMAP.md`; falta la revisión cruzada.
- **I-07 e I-08:** `coverage run --source=apps manage.py test` y `coverage report --omit="*/migrations/*"`.
- **I-09:** los 8 módulos de `SISTEMA.md` funcionando con pruebas.

## Qué no se cumple y qué se hace (ciclo PHVA)

| Indicador | Causa | Acción | Responsable | Fecha |
|---|---|---|---|---|
| I-01 e I-06 | Liseth y Jannin no tenían acceso de escritura hasta el 03/12 | Cada una abre al menos un pull request con su cuenta | Liseth y Jannin | 05/12/2026 |
| I-02 | `main` sin proteger | Proteger `main`: pull request con 1 aprobación y pruebas en verde | Leidy | 03/12/2026 |
| I-03 | El formulario web propone "Add files via upload" | Escribir el mensaje con la convención antes de confirmar el commit | Todas | Siguiente commit |
| I-08 | Pantallas sin pruebas | Pruebas de las vistas de Productos e Inventario | Jannin | 11/12/2026 |
| I-10 | Errores llegaban a main sin revisión | Se ataca con I-02: la revisión y las pruebas automáticas frenan el error antes | Todas | Continuo |
