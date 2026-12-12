---
resumen: "Decisión: servidor en Python con FastAPI y PostgreSQL."
modulo: software
tipo: decision
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 0002. Python, FastAPI y PostgreSQL

**Estado:** aceptada. **Fecha:** 2026-12-11.

## Contexto

El repositorio ya tiene herramientas en Python (`modelo`, `indicadores`). El proyecto necesita contribuidores en México y un sistema que un equipo pequeño pueda mantener. El mantenedor eligió Python para el servidor.

## Decisión

Servidor en Python 3.12 o posterior con FastAPI. Base de datos PostgreSQL con PostGIS. Migraciones con Alembic.

## Alternativas

| Alternativa | Por qué no |
|---|---|
| TypeScript en servidor y cliente | Un solo lenguaje, pero rompe la continuidad con las herramientas existentes |
| Una base de datos sin esquema | Los datos son relacionales y hay dinero de por medio |
| SQLite | No ofrece seguridad por fila ni concurrencia suficiente |

## Consecuencias

- La seguridad por fila de PostgreSQL sostiene la separación entre negocios.
- PostGIS resuelve el polígono de la zona y las distancias.
- Las aplicaciones web se escriben en otra tecnología, por decidir. La API las desacopla.
