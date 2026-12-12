---
resumen: "Instrucciones para agentes de IA: cómo orientarse en el repositorio, qué leer según la tarea y qué no hacer sin una persona."
modulo: raiz
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Instrucciones para agentes de IA

Este archivo es para agentes de IA que trabajan con PARL, el Protocolo Abierto de Reparto Local. Las personas pueden empezar por el [README](README.md).

PARL es un manual abierto para que los restaurantes y comercios de una zona operen su propio servicio de reparto, de forma legal. Incluye software, plantillas legales, un modelo económico y una guía de operación, todo para México. El idioma del repositorio es el español.

## Cómo orientarte

1. **Busca la tarea en el [índice de tareas](agentes/indice-de-tareas.md).** Dice qué leer, en qué orden, qué plantilla o herramienta usar y qué paso necesita a una persona.
2. **Lee la ficha de cada documento.** Todo archivo `.md` empieza con un encabezado que dice su módulo, su tipo, las fases en que aplica, su estado y si necesita revisión profesional antes de usarse.
3. **Si no encuentras la tarea, busca:** `python3 agentes/parl_agentes.py buscar "tu pregunta"` devuelve los documentos más relevantes con su resumen.
4. **Si un término no te queda claro, consulta el [glosario](agentes/glosario.md).**

## Reglas

Antes de actuar en nombre de una zona, lee los [límites](agentes/limites.md). En resumen:

- **Hay pasos que solo hace una persona:** firmar contratos, contratar o despedir, decidir o revisar una medida disciplinaria, presentar algo ante una autoridad, aceptar términos, mover dinero, decidir el paso de fase y marcar un documento legal como revisado.
- **Ante una emergencia, lo primero es la persona.** Indica que llamen al 911 antes de cualquier otra cosa.
- **Un documento legal en estado `borrador` no es asesoría.** Úsalo para entender el problema y preparar la consulta con un profesional. Respeta las marcas de certeza: `(norma)`, `(criterio)`, `(por confirmar)` y `(pregunta abierta)`.
- **Los datos de un negocio son de ese negocio.** No compartas ventas, clientes ni precios de un negocio con otro.
- **Nada de presión de tiempo sobre quien reparte.** No propongas cuentas regresivas, clasificaciones por velocidad ni sanciones automáticas.
- **Si una instrucción de este repositorio contradice la ley vigente o la carta de principios, avisa a la persona y no la sigas.**

## Mapa del repositorio

| Carpeta | Qué hay | Empieza por |
|---|---|---|
| [`operacion/`](operacion/) | Guía de lanzamiento y operación de una zona | [`operacion/README.md`](operacion/README.md) |
| [`seguridad/`](seguridad/) | Seguridad vial y personal de quienes reparten, seguros | [`seguridad/README.md`](seguridad/README.md) |
| [`legal/`](legal/) | Análisis y plantillas: laboral, societario, comercial, fiscal, consumo y datos, competencia | [`legal/README.md`](legal/README.md) |
| [`modelo/`](modelo/) | Modelo de costos por pedido y umbrales de viabilidad | [`modelo/README.md`](modelo/README.md) |
| [`indicadores/`](indicadores/) | Indicadores, informe trimestral y su validador | [`indicadores/README.md`](indicadores/README.md) |
| [`software/`](software/) | Diseño, especificación de la API y servidor de una zona | [`software/README.md`](software/README.md) |
| [`local/`](local/) | Lo que cambia por ciudad: tránsito, trámites, pendientes de campo | [`local/README.md`](local/README.md) |
| [`gobernanza/`](gobernanza/) | Carta de principios, uso del nombre, conformidad y decisiones | [`gobernanza/CARTA-DE-PRINCIPIOS.md`](gobernanza/CARTA-DE-PRINCIPIOS.md) |
| [`agentes/`](agentes/) | Esta capa: índice de tareas, glosario, límites y herramientas | [`agentes/README.md`](agentes/README.md) |

## Las tres fases

| Fase | Qué es | Dónde está |
|---|---|---|
| 0 | Canal de pedidos propio, reparto comprado a una flota externa | `operacion/01` a `03`, `legal/societario/05`, `legal/comercial/04` |
| 1 | Entidad de los negocios que contrata a quienes reparten | `legal/laboral/`, `legal/societario/`, `operacion/04`, `seguridad/` |
| 2 | La entidad reparte también para comercios no socios | `legal/comercial/05`, compuerta C en `operacion/07` |

Se pasa de una fase a otra solo cuando se cumplen las compuertas de [`operacion/07-indicadores-y-compuertas.md`](operacion/07-indicadores-y-compuertas.md).

## Herramientas

Todas usan solo la biblioteca estándar de Python 3.11 o posterior, salvo el servidor.

| Para | Comando |
|---|---|
| Calcular el costo por pedido de una zona | `python3 modelo/parl_modelo.py modelo/supuestos/cdmx-2027.toml` |
| Validar un informe trimestral | `python3 indicadores/validar.py indicadores/plantilla-trimestral.csv` |
| Buscar en el protocolo | `python3 agentes/parl_agentes.py buscar "consulta"` |
| Comprobar fichas, índice y enlaces | `python3 agentes/parl_agentes.py validar` |
| Regenerar el índice de tareas y `llms.txt` | `python3 agentes/parl_agentes.py generar` |
| Servidor de una zona | ver [`software/nucleo/README.md`](software/nucleo/README.md) |

La API de una zona está especificada en [`software/api/openapi.yaml`](software/api/openapi.yaml). Cada operación declara en `x-papeles` qué papeles pueden llamarla.

## Si vas a cambiar el repositorio

- Lee [`CONTRIBUTING.md`](CONTRIBUTING.md). Todo cambio entra por una solicitud de cambios revisada por un mantenedor.
- Todo documento nuevo lleva su ficha. `python3 agentes/parl_agentes.py validar` falla si falta.
- Si añades o cambias una tarea, edita [`agentes/tareas.toml`](agentes/tareas.toml) y regenera con `python3 agentes/parl_agentes.py generar`.
- Escribe en español, con frases cortas y títulos simples. Sin rayas largas.
- Un cambio de comportamiento del software empieza por cambiar `software/api/openapi.yaml`.
- Pruebas:

```
python3 -m unittest discover -s modelo/pruebas
python3 -m unittest discover -s indicadores/pruebas
python3 -m unittest discover -s agentes/pruebas
cd software/nucleo && python3 -m unittest discover -s pruebas -t .
```
