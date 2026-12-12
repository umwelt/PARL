---
resumen: "Decisión: flota propia y flota externa se usan a través de la misma interfaz."
modulo: software
tipo: decision
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 0005. El reparto como interfaz

**Estado:** aceptada. **Fecha:** 2026-12-11.

## Contexto

El modelo tiene tres fases. En la fase 0 reparte un tercero; en la 1, personal propio; en los picos, ambos. El modelo económico muestra que el esquema híbrido es el de menor costo.

## Decisión

El núcleo solicita entregas a una interfaz. La flota propia, una flota externa y el modo manual son adaptadores de esa interfaz.

## Alternativas

| Alternativa | Por qué no |
|---|---|
| Construir solo para flota propia | Retrasa el lanzamiento hasta tener entidad y personal |
| Construir solo sobre una flota externa | Ata el modelo a un proveedor |

## Consecuencias

- Una zona puede lanzar la fase 0 sin el módulo de despacho.
- Pasar de fase es cambiar la configuración, no el sistema.
- Los estados de cada proveedor deben traducirse a los comunes.
- Las reglas de protección de quien reparte solo se pueden garantizar en la flota propia. Con una flota externa dependen del contrato (`legal/comercial/04`).
