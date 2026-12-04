# ADR-002. Python y Django como tecnología del sistema

**Estado:** Aceptada · **Fecha:** 14/11/2026

## Contexto

Teníamos tres semanas para construir 24 funcionalidades con inicio de sesión, roles, formularios y base de datos. Las tres integrantes conocemos Python de otras materias.

## Decisión

Usar Python 3 con Django 5: el ORM para la persistencia, el sistema de usuarios para US-01 y US-02, las plantillas para la presentación y el `TestCase` de Django para las pruebas.

## Consecuencias positivas

- Inicio de sesión, contraseñas cifradas, panel de administración y migraciones vienen incluidos; no se programaron desde cero.
- `transaction.atomic` y `select_for_update` permiten la decisión ADR-004 sin librerías extra.
- Las pruebas corren con un solo comando: `python manage.py test`.

## Desventajas (trade-off)

- Las pantallas se recargan completas en cada acción; no es tan ágil como una aplicación con un framework de interfaz (React, Vue).
- Quedamos atadas a las convenciones de Django: cambiar de framework después implicaría reescribir la presentación y la persistencia.

## Alternativas descartadas

- **Node.js con Express:** más trabajo para autenticación y menos experiencia en el equipo.
- **Java con Spring Boot:** más robusto, pero más lento de configurar para el tiempo disponible.
