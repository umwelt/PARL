---
resumen: "Guía de lanzamiento de una zona, de la elección al paso a la fase 1."
modulo: operacion
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Módulo `operacion`: guía de lanzamiento de una zona

Esta guía describe cómo poner en marcha PARL en una zona, desde elegirla hasta decidir si conviene constituir la entidad de reparto. Está escrita para quien coordina el lanzamiento: un grupo de negocios, una asociación local o un colectivo de repartidores.

> **Estado:** primera versión, basada en un ensayo en papel para Ciudad de México. Ninguna zona la ha aplicado todavía. Las cifras son las del módulo `modelo` y deben recalcularse con datos locales.

## Cómo leerla

Los capítulos siguen el orden del lanzamiento. Cada uno termina con un punto de control: una condición medible que hay que cumplir antes de pasar al siguiente.

| Capítulo | Pregunta que responde | Fase |
|---|---|---|
| [01 Elección de zona](01-eleccion-de-zona.md) | ¿Dónde tiene sentido empezar? | Previa |
| [02 Captación de negocios](02-captacion-de-negocios.md) | ¿Cómo se suman los primeros 10 a 15? | Previa |
| [03 Migración de clientes](03-migracion-de-clientes.md) | ¿De dónde salen los pedidos? | 0 |
| [04 Turnos y cobertura](04-turnos-y-cobertura.md) | ¿Cuántos repartidores, y cuándo? | 1 |
| [05 Operación diaria](05-operacion-diaria.md) | ¿Cómo funciona un día normal? | 0 y 1 |
| [06 Incidencias y calidad](06-incidencias-y-calidad.md) | ¿Qué pasa cuando algo sale mal? | 0 y 1 |
| [07 Indicadores y compuertas](07-indicadores-y-compuertas.md) | ¿Cómo se decide avanzar, esperar o parar? | Todas |
| [08 Riesgos](08-riesgos.md) | ¿Qué puede fallar y cómo se previene? | Todas |
| [09 Calendario de lanzamiento](09-calendario-de-lanzamiento.md) | ¿Qué se hace cada semana? | Todas |

Las [plantillas](plantillas/) contienen los formatos de trabajo: recogida de datos, carta de adhesión, guion de visita, mensajes para clientes, tablero semanal y registro de incidencias.

## Las fases, en una página

| Fase | Qué opera | Quién reparte | Condición para pasar a la siguiente |
|---|---|---|---|
| **Previa** | Nada todavía | Cada negocio como hasta ahora | 10 negocios con carta de adhesión firmada |
| **0. Canal compartido** | Canal de pedidos propio | Flota externa pagada por entrega, y los repartidores de cada negocio solo para sus propios pedidos | Unos 150 pedidos diarios sostenidos, productividad alcanzable por encima del umbral y capital de trabajo disponible |
| **1. Entidad de reparto** | Canal y despacho propios | Repartidores empleados por la entidad local | Horas valle con capacidad ociosa |
| **2. Servicio abierto** | Lo anterior, abierto a otros comercios | La misma flota | No hay siguiente fase |

## Tres reglas que no se negocian

1. **Nadie reparte para otro negocio sin una entidad que lo emplee.** Que el repartidor de un negocio lleve pedidos de otro es prestar personal, y eso está prohibido. Hasta que exista la entidad, cada repartidor trabaja solo para su empleador.
2. **No se contrata flota antes de tener pedidos.** La fase 1 se decide con datos de la fase 0, no con expectativas.
3. **Los datos de los clientes son de cada negocio.** El canal compartido no los usa para promocionar a otros miembros sin permiso del cliente.

## Qué no cubre esta guía

- La constitución de la entidad y los contratos: módulos `legal/`.
- El software: módulos `software/`.
- Seguros y seguridad vial en detalle: módulo `seguridad/`.

Esta guía no es asesoría legal. Los puntos marcados con **(revisar)** deben confirmarse con un abogado local antes de aplicarse.
