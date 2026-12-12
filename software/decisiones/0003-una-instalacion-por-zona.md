---
resumen: "Decisión: cada zona instala y opera su propia copia, sin servidor central."
modulo: software
tipo: decision
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 0003. Una instalación por zona

**Estado:** aceptada. **Fecha:** 2026-12-11.

## Contexto

PARL es un modelo replicable, no una empresa. La carta de principios establece que cada zona es autónoma y que el proyecto no opera datos.

## Decisión

Cada zona instala y opera su propia copia: su servidor, su base de datos, su dominio. No existe un servicio central.

## Alternativas

| Alternativa | Por qué no |
|---|---|
| Una plataforma central con varias zonas | Crea un intermediario con los datos de todos, que es lo que el proyecto quiere evitar. Además, quien la operara podría quedar sujeto al régimen fiscal de plataformas |
| Federación entre zonas | Complejidad sin necesidad actual |

## Consecuencias

- Cada zona asume el costo y la responsabilidad de operar su instalación o de contratar a quien lo haga.
- No hay cuenta única de cliente entre zonas.
- Las mejoras se comparten por el repositorio. La licencia AGPL obliga a publicarlas.
- La guía de instalación es un entregable de primer orden.
