---
resumen: "Cómo contribuir: tipos de aportación, flujo de solicitudes de cambio y convenciones."
modulo: raiz
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Cómo contribuir a PARL

Gracias por tu interés. PARL acepta código, plantillas legales, adaptaciones locales y datos de operación.

## Regla general

La rama `main` está protegida. Todo cambio entra por solicitud de incorporación (pull request):

1. Haz una bifurcación (fork) del repositorio o crea una rama.
2. Haz tus cambios en esa rama.
3. Abre una solicitud de incorporación hacia `main` y describe qué cambia y por qué.
4. Una persona mantenedora la revisa. Hace falta al menos una aprobación para fusionar.

Nadie que no sea mantenedor puede escribir directamente en `main`.

## Qué pedimos según el tipo de contribución

| Tipo | Requisito |
|---|---|
| Código (`software/`) | Que compile, con pruebas cuando aplique, y una descripción clara del cambio |
| Plantillas legales (`legal/`) | Indicar quién la revisó, en qué fecha y contra qué versión de la ley. Si nadie la ha revisado, decirlo de forma visible |
| Adaptaciones locales (`local/`) | Citar la fuente oficial de cada valor (salarios, impuestos, reglamentos) y su fecha |
| Modelo y datos (`modelo/`, `indicadores/`) | Separar datos reales de supuestos |
| Cualquier documento `.md` | Una ficha al principio, con resumen, módulo, tipo, fases, estado y si necesita revisión profesional. Ver [`agentes/README.md`](agentes/README.md). `python3 agentes/parl_agentes.py validar` lo comprueba |
| Tareas operativas | Se editan en `agentes/tareas.toml` y se regenera el índice con `python3 agentes/parl_agentes.py generar` |

## Licencia de las contribuciones

Al contribuir aceptas que tu aportación se publique bajo las licencias del repositorio: AGPL-3.0-or-later para el software y CC BY-SA 4.0 para todo lo demás.

## Cómo llegar a ser mantenedor

Consulta `MAINTAINERS.md`.
