---
resumen: "Decisión: la especificación de la API se acuerda antes que el código."
modulo: software
tipo: decision
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 0001. API primero

**Estado:** aceptada. **Fecha:** 2026-12-11.

## Contexto

El sistema tiene cuatro componentes que pueden escribir personas distintas en momentos distintos. Las zonas pueden querer sustituir alguno. Las restricciones legales del proyecto se expresan mejor en un contrato revisable que en código.

## Decisión

La especificación OpenAPI (`api/openapi.yaml`) se escribe y se acuerda antes que el código. El servidor se prueba contra ella. Un cambio de comportamiento empieza por un cambio en la especificación.

## Alternativas

| Alternativa | Por qué no |
|---|---|
| Generar la especificación a partir del código | El contrato quedaría subordinado a la implementación y no se revisaría antes |
| Sin API común, una aplicación única | Impide sustituir componentes y construir en paralelo |

## Consecuencias

- Canal, despacho y aplicación de reparto pueden avanzar a la vez contra un simulador.
- Los permisos por papel quedan a la vista de quien revisa.
- Hay que mantener la especificación y el código sincronizados: lo hacen las pruebas de contrato.
