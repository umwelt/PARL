---
resumen: "Capa para agentes de IA: qué archivos la forman, cómo se generan y cómo se comprueban."
modulo: agentes
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Módulo `agentes`

Capa para que un agente de IA, el de una persona o el de una zona, entienda el protocolo y encuentre rápido qué hacer.

> **Estado:** primera versión. Incluye el mapa, las fichas de los documentos y un buscador. Faltan los procedimientos empaquetados como skills y un servidor de herramientas para agentes.

## Qué la forma

| Archivo | Para qué |
|---|---|
| [`../AGENTS.md`](../AGENTS.md) | Lo primero que lee un agente: cómo orientarse, reglas y mapa |
| [`../CLAUDE.md`](../CLAUDE.md) | Remite a `AGENTS.md` para Claude Code |
| [`../llms.txt`](../llms.txt) | Lista de documentos con su resumen, para agentes que leen desde la web. Se genera |
| [`indice-de-tareas.md`](indice-de-tareas.md) | De la tarea a los documentos, plantillas, herramientas y pasos con persona. Se genera |
| [`tareas.toml`](tareas.toml) | Fuente del índice de tareas |
| [`limites.md`](limites.md) | Lo que un agente nunca hace solo |
| [`glosario.md`](glosario.md) | Términos del protocolo |
| [`evaluacion.toml`](evaluacion.toml) | Preguntas reales con el documento que se debería encontrar |
| [`parl_agentes.py`](parl_agentes.py) | Valida, genera, busca y evalúa |

## Fichas

Todo archivo `.md` del repositorio empieza con una ficha:

```yaml
---
resumen: "Cómo planificar turnos para cubrir los picos de comida y cena sin pagar horas vacías."
modulo: operacion
tipo: guia
fases: [1, 2]
estado: borrador
revision_profesional: false
---
```

| Campo | Valores |
|---|---|
| `resumen` | Una frase, de 200 caracteres como máximo |
| `modulo` | Carpeta de primer nivel, o `raiz` |
| `tipo` | `guia`, `plantilla`, `analisis`, `referencia`, `indice`, `fuentes`, `preguntas`, `decision`, `especificacion`, `gobierno` o `resultado` |
| `fases` | Fases en que aplica, de 0 a 2 |
| `estado` | `borrador`, `revisado`, `desactualizado`, `retirado` o `generado` |
| `revision_profesional` | `true` si debe revisarlo un abogado, contador, notario o aseguradora antes de usarlo |

Hoy todos los documentos están en `borrador`, salvo los generados. En los documentos legales, el estado de la ficha debe coincidir con el de la tabla de revisión que ya tenían: el validador lo comprueba.

El formato es un YAML mínimo, legible con la biblioteca estándar: cadenas entre comillas, palabras sueltas, `true` o `false`, y listas de números.

## Comandos

```
python3 agentes/parl_agentes.py validar            # fichas, índice, enlaces y archivos generados
python3 agentes/parl_agentes.py generar            # regenera llms.txt y el índice de tareas
python3 agentes/parl_agentes.py generar --completo # además, llms-full.txt con todo el texto (no se guarda en el repositorio)
python3 agentes/parl_agentes.py buscar "llueve, ¿qué hago?"
python3 agentes/parl_agentes.py evaluar            # aciertos del buscador sobre evaluacion.toml
```

## Evaluación

`evaluar` comprueba, para cada pregunta de `evaluacion.toml`, si el documento esperado aparece entre los tres primeros resultados del buscador incluido. Es una medida mínima: un agente con un modelo de lenguaje debería hacerlo mejor. Si el buscador falla una pregunta razonable, casi siempre es que el resumen de la ficha no describe bien el documento.

## Pendiente

| Pieza | Qué hará |
|---|---|
| Skills | Procedimientos paso a paso para las tareas más frecuentes, con los pasos que necesitan a una persona marcados |
| Servidor de herramientas para agentes | Exponer el modelo, el validador, la búsqueda y, más adelante, la API de una zona como herramientas, limitadas por papel |
