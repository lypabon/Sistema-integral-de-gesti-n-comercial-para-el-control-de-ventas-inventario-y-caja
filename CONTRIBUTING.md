# Convenciones de trabajo

Estas reglas sirven para trabajar ordenadas y, además, para que el repositorio deje la evidencia que pide el Parcial 3 (Puntos 4 y 7): quién hizo qué, cuándo, cuántos errores hubo y cuánto se tardó en corregirlos.

## Ramas

- `main`: versión estable. No se trabaja directamente en ella.
- Una rama por tarea, con este formato:
  - `docs/p3-procesos` — documentación de un apartado
  - `feat/ventas-registro` — nueva funcionalidad
  - `fix/caja-cierre-descuadre` — corrección de un error

## Commits

Formato: `tipo(alcance): descripción corta en presente`

| Tipo | Uso | Ejemplo |
|---|---|---|
| `docs` | Documentación | `docs(p4): agrega problemas 1 a 5 del diagnóstico` |
| `feat` | Funcionalidad nueva | `feat(VE-01): crea registro de venta` |
| `fix` | Corrección de error | `fix(CJ-02): corrige cálculo de descuadre` |
| `test` | Pruebas | `test(IN-02): prueba descuento de stock por venta` |
| `chore` | Configuración y orden | `chore: agrega estructura de carpetas` |

Usar el código de la funcionalidad (PR-01, VE-03, …) cuando aplique. Así cada cambio queda trazado a la matriz funcional.

## Issues (tareas)

- Cada actividad del [plan de trabajo](docs/PLAN_DE_TRABAJO.md) es un issue.
- Etiquetas sugeridas:
  - Responsable: `leidy`, `liseth`, `jannin`
  - Avance: `avance-1`, `avance-2`, `avance-3`, `avance-4`
  - Tipo: `documentación`, `desarrollo`, `error`
- Al cerrar un issue, dejar un comentario corto con lo que se hizo o el enlace al commit.

## Pull requests

1. Crear una rama, hacer el cambio y abrir el pull request hacia `main`.
2. Llenar la plantilla: qué cambia, requisito o issue (`Closes #número`) y cómo se probó.
3. Asignar como revisora a la siguiente en la rotación:

   | Autora | Revisora |
   |---|---|
   | Leidy (`lypabon`) | Liseth (`lisethmrtnz`) |
   | Liseth (`lisethmrtnz`) | Jannin (`jannin243`) |
   | Jannin (`jannin243`) | Leidy (`lypabon`) |

4. Esperar que la ejecución **Pruebas** de GitHub Actions salga en verde.
5. La revisora aprueba (**Approve**) o pide cambios (**Request changes**).
6. Fusionar solo con la aprobación y las pruebas en verde. `main` está protegida y no deja hacerlo de otra forma.

## Reglas estandarizadas el 03/12/2026

Salieron de la revisión de indicadores ([acta](docs/actas/ACTA_2026-12-03.md)):

- Nadie sube directo a `main`.
- Al subir archivos desde la web, cambiar el mensaje "Add files via upload" por uno con la convención antes de confirmar.
- Cada decisión de arquitectura nueva se registra en [`docs/decisiones/`](docs/decisiones/README.md) con su desventaja.
- Jannin recalcula los indicadores cada viernes en [`docs/indicadores.md`](docs/indicadores.md) y el equipo los revisa en una reunión de 30 minutos que queda en `docs/actas/`.

## Registro de avances

Al cerrar cada avance, crear `docs/avances/AVANCE_0X.md` con lo entregado, responsables, problemas encontrados y fecha.
Revisado por Jannin
