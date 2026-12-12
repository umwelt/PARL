---
resumen: "Decisión: sin cuentas regresivas, clasificaciones ni sanciones automáticas, con pruebas."
modulo: software
tipo: decision
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 0006. Sin presión de tiempo por diseño

**Estado:** aceptada. **Fecha:** 2026-12-11.

## Contexto

El módulo `seguridad` establece que quien reparte no puede ser más prudente de lo que el sistema le permite. Las cuentas atrás, las clasificaciones y los incentivos por velocidad son causas conocidas de riesgo vial en el reparto.

## Decisión

Las restricciones de seguridad forman parte de la especificación como requisitos negativos, con pruebas automáticas:

- La respuesta para el papel de reparto no incluye la hora prometida.
- El módulo de asignación no tiene acceso a rechazos ni a velocidades individuales.
- No existen clasificaciones de personas.
- El sistema no genera medidas disciplinarias.

## Alternativas

| Alternativa | Por qué no |
|---|---|
| Dejarlo a la configuración de cada zona | Una zona bajo presión económica lo activaría |
| Dejarlo a la política interna | Una política no impide lo que el software permite |

## Consecuencias

- Menos información para optimizar. Se acepta.
- La puntualidad se gestiona con márgenes, agrupación y cobertura de turnos, no presionando a la persona.
- Una zona que modifique el código para quitar estas restricciones deja de cumplir la conformidad de `gobernanza/CONFORMIDAD.md`.
