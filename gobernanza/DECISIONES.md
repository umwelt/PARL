---
resumen: "Cómo se toman y registran las decisiones del proyecto."
modulo: gobernanza
tipo: gobierno
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Cómo se toman las decisiones

## Principio general

Las decisiones se toman en público, por escrito y en el repositorio. Se busca el acuerdo antes que la votación.

## Tres tipos de cambio

| Tipo | Ejemplos | Proceso |
|---|---|---|
| **Ordinario** | Código, guías, adaptaciones locales, correcciones, datos del modelo | Solicitud de incorporación con una aprobación de un mantenedor del área |
| **Sensible** | Plantillas legales, modelo económico, indicadores mínimos, reglas de contribución | Solicitud de incorporación abierta al menos 7 días, con una aprobación y sin objeciones sin resolver |
| **Reforzado** | Carta de principios, política de uso del nombre, licencias, este documento | Propuesta abierta al menos 30 días, aviso a las zonas registradas, y aprobación de dos tercios de los mantenedores |

Mientras haya un solo mantenedor, los cambios reforzados se mantienen abiertos los 30 días igualmente, para dar tiempo a que cualquiera comente.

## Propuestas

Un cambio sensible o reforzado empieza con una incidencia titulada "Propuesta: [tema]", que explica:

1. Qué problema resuelve.
2. Qué cambia exactamente.
3. A quién afecta.
4. Qué alternativas se descartaron.

## Objeciones

Una objeción debe ser concreta y proponer una alternativa. Los mantenedores responden a cada una. Si no hay acuerdo, deciden por mayoría y dejan escrito el motivo.

## Versiones

- **La carta** lleva número de versión. Un cambio que añade o endurece un requisito sube el primer número; una aclaración, el segundo.
- **Las plantillas legales** llevan una ficha de revisión con su estado, quién las revisó, cuándo y contra qué versión de la ley. Los estados están definidos en `legal/README.md`.
- **El modelo** guarda los supuestos por zona y año, para que los resultados anteriores se puedan reproducir.

## Voz de las zonas

Las zonas registradas son consultadas en los cambios reforzados. Cuando exista una organización custodia, las zonas deberían tener voto en ella. Hasta entonces su opinión es consultiva, y los mantenedores deben explicar por escrito cuándo se apartan de ella.

## Registro de decisiones

Las decisiones reforzadas se anotan al final de este archivo, con fecha y enlace a la propuesta.

| Fecha | Decisión | Enlace |
|---|---|---|
| 2026-12-11 | Publicación de la carta de principios, versión 0.1, como borrador | Solicitud de incorporación de este módulo |
