---
resumen: "Módulo de software: componentes, decisiones y documentos de diseño."
modulo: software
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Módulo `software`

Diseño del software de PARL: arquitectura, modelo de datos y la API común que conecta sus componentes.

> **Estado:** diseño completo y primer código. El servidor ([`nucleo/`](nucleo/)) arranca, registra las 119 operaciones del contrato y aplica sus permisos; 4 están implementadas, sobre PostgreSQL con separación por negocio. Todavía no gestiona pedidos. Las aplicaciones de pedidos, despacho y reparto no existen todavía.

## Qué es

Un sistema que cada zona instala y opera por su cuenta, con cuatro componentes que hablan entre sí por una sola API:

| Componente | Para quién | Qué hace | Fase |
|---|---|---|---|
| **Canal de pedidos** | Clientes y negocios | Menú, pedido, pago y seguimiento, por web y por mensajería | 0 |
| **Despacho** | Quien coordina el reparto | Asigna entregas, agrupa pedidos, vigila tiempos, gestiona turnos e incidencias | 1 |
| **Aplicación de reparto** | Quien reparte | Turno, entregas asignadas, prueba de entrega, efectivo | 1 |
| **Integraciones** | El sistema | Pasarela de pagos, flotas externas, mensajería, puntos de venta | 0 |

La API es lo primero que se define, porque permite construir los componentes por separado y sustituir cualquiera de ellos.

## Decisiones tomadas

| Decisión | Detalle | Registro |
|---|---|---|
| API primero | La especificación de la API se escribe y se acuerda antes que el código | [`decisiones/0001`](decisiones/0001-api-primero.md) |
| Python en el servidor | FastAPI y PostgreSQL | [`decisiones/0002`](decisiones/0002-python-fastapi-postgresql.md) |
| Una instalación por zona | Sin plataforma central ni datos compartidos entre zonas | [`decisiones/0003`](decisiones/0003-una-instalacion-por-zona.md) |
| El sistema nunca guarda dinero de las ventas | El pago se divide en la pasarela | [`decisiones/0004`](decisiones/0004-pago-dividido-en-origen.md) |
| El reparto es una interfaz | Flota propia y flota externa se usan igual | [`decisiones/0005`](decisiones/0005-reparto-como-interfaz.md) |
| Sin presión de tiempo por diseño | Lo que el sistema no debe hacer es parte de la especificación | [`decisiones/0006`](decisiones/0006-sin-presion-de-tiempo.md) |

## Documentos

| Documento | Contenido |
|---|---|
| [01 Arquitectura](01-arquitectura.md) | Componentes, límites, despliegue y tecnología |
| [02 Modelo de datos](02-modelo-de-datos.md) | Entidades, relaciones y reglas de acceso |
| [03 API](03-api.md) | Principios, autenticación, recursos y convenciones |
| [`api/openapi.yaml`](api/openapi.yaml) | Especificación completa de la API en formato OpenAPI 3.1 (versión 0.2.0) |
| [04 Estados](04-estados.md) | Ciclo de vida de un pedido, una entrega y un pago |
| [05 Despacho](05-despacho.md) | Reglas de asignación y agrupación |
| [06 Pagos](06-pagos.md) | División del pago, efectivo, propinas y reembolsos |
| [07 Integraciones](07-integraciones.md) | Adaptadores de pasarela, flota externa, mensajería y punto de venta |
| [08 Privacidad y seguridad](08-privacidad-y-seguridad.md) | Permisos, conservación, auditoría |
| [09 Requisitos de origen](09-requisitos-de-origen.md) | De cada regla de la carta y de los módulos legales a un requisito de software |
| [10 Plan de construcción](10-plan-de-construccion.md) | Hitos, del primer pedido a la fase 2 |
| [`zona.ejemplo.toml`](zona.ejemplo.toml) | Configuración de una zona |
| [`nucleo/`](nucleo/) | Código del servidor |

## Lo que distingue a este diseño

Casi todo lo que hace una aplicación de reparto es conocido. Lo particular de PARL son las restricciones, y vienen de los demás módulos:

1. **No intermedia el dinero.** Requisito fiscal y de confianza.
2. **Cada negocio ve solo lo suyo.** Requisito de la carta, de datos personales y de competencia.
3. **No empuja a correr.** Requisito de seguridad y de la política de asignación.
4. **No decide sanciones.** Toda medida sobre una persona la toma y la firma alguien.
5. **Registra lo que la ley pide demostrar:** turnos, esperas, consentimientos, pruebas de entrega.
6. **Publica sus indicadores** en el formato del módulo `indicadores`.

El documento 09 traza cada una de estas restricciones hasta su origen.

## Licencia

El código de este módulo se publicará bajo AGPL-3.0-or-later. Quien opere una versión modificada como servicio debe publicar sus cambios.
