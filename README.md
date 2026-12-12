---
resumen: "Qué es PARL, sus principios, sus módulos y su estado; punto de entrada para personas."
modulo: raiz
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# PARL: Protocolo Abierto de Reparto Local

PARL es un marco abierto para que los restaurantes y comercios de una zona operen su propio servicio de reparto, de forma legal y replicable. Incluye el software, las plantillas legales, el modelo económico y la guía de operación.

Cada zona que lo adopta crea su propia entidad, independiente de las demás. Lo que se comparte es este repositorio.

> **Estado:** en construcción. Todos los módulos existen en primera versión o en borrador. El módulo `software` tiene diseño, especificación de la API y un primer esqueleto del servidor, que todavía no gestiona pedidos. Ninguna plantilla legal ha sido revisada por abogados, no se ha hecho trabajo de campo y ninguna zona opera todavía.

## El problema

Las aplicaciones de reparto cobran al restaurante un porcentaje de cada pedido y se quedan con la relación con el cliente. Un restaurante independiente no puede negociar solo, y un grupo de restaurantes no puede simplemente compartir a sus repartidores: en México, prestar trabajadores propios a otro negocio es subcontratación de personal, que está prohibida.

PARL propone una vía que cumple la ley: una entidad local de reparto, propiedad de los negocios de la zona o de los propios repartidores, que emplea formalmente a quienes reparten y vende entregas como servicio.

## Qué es y qué no es

| Es | No es |
|---|---|
| Un conjunto de módulos que una zona puede adoptar por partes | Una empresa ni una aplicación de alcance nacional |
| Un modelo con repartidores empleados y con seguridad social | Una plataforma de trabajo por encargo sin relación laboral |
| Plantillas legales como punto de partida | Asesoría legal |
| Un servicio de reparto a costo para sus miembros | Un mercado que cobra comisión sobre la venta |

## Principios

1. **Legalidad primero.** Ningún módulo propone un esquema que dependa de eludir obligaciones laborales, fiscales o de consumo.
2. **Local e independiente.** Cada zona es dueña de su entidad, sus datos y sus decisiones.
3. **Replicable.** Todo lo que una zona necesita para empezar está aquí, con los valores locales separados en archivos de configuración.
4. **El cliente es del comercio.** Los datos de los clientes pertenecen a cada negocio, no a un intermediario.
5. **Costo transparente.** La tarifa de reparto se calcula con un modelo público que cualquiera puede auditar.
6. **Lo mejorado se comparte.** Las mejoras al software y a las plantillas vuelven al repositorio.

## Composición modular

Los módulos son independientes. Una zona puede empezar con tres o cuatro y añadir el resto después.

| Módulo | Contenido | Estado |
|---|---|---|
| `gobernanza/` | Carta de principios, condiciones de uso del nombre PARL, declaración de conformidad, papel del custodio, proceso de decisiones | Primera versión |
| `legal/societario/` | Formas jurídicas, diseño de estatutos, estatutos modelo de una sociedad de los negocios, cooperativa de repartidores, fase 0 sin entidad y pasos de constitución | Borrador sin revisión |
| `legal/laboral/` | Mapa de obligaciones, subcontratación, capítulo de plataformas digitales, variantes de organización, jornada y turnos, preguntas para el abogado y plantillas | Borrador sin revisión |
| `legal/comercial/` | Mapa de contratos, contrato modelo de servicio de reparto, niveles de servicio, contratación de flotas externas y servicio a terceros | Borrador sin revisión |
| `legal/fiscal-pagos/` | Quién factura qué, régimen fiscal de plataformas, flujo de pagos con división en origen, impuestos de la entidad y preguntas para el fiscalista | Borrador sin revisión |
| `legal/consumidor-datos/` | Obligaciones frente al cliente, términos modelo del canal, tratamiento de datos personales y aviso de privacidad modelo | Borrador sin revisión |
| `legal/competencia/` | Qué pueden acordar los miembros entre sí (el servicio común) y qué no (precios de menú, boicots coordinados), con reglas para reuniones y datos | Borrador sin revisión |
| `software/` | Arquitectura, modelo de datos, especificación de la API común (OpenAPI), reglas de despacho, pagos, integraciones y trazabilidad de requisitos | Diseño completo. Esqueleto del servidor en `software/nucleo/` |
| `software/` canal de pedidos | Pedidos por web y WhatsApp; panel de cada negocio | Diseñado. Por construir |
| `software/` despacho | Asignación de entregas, agrupación, tarifas por distancia y API para solicitar reparto | Diseñado. Por construir |
| `software/` aplicación de reparto | Turnos, entregas, prueba de entrega, efectivo | Diseñado. Por construir |
| `software/` integraciones | Flotas externas para la fase inicial, pasarelas de pago, mensajería y puntos de venta | Diseñado. Por construir |
| `modelo/` | Hoja de costos por entrega, umbrales de viabilidad y análisis de sensibilidad | Primera versión para Ciudad de México |
| `operacion/` | Guía de lanzamiento: captar los primeros negocios, mover clientes al canal propio, planear turnos de pico, calidad y atención de incidencias | Primera versión |
| `seguridad/` | Panorama de riesgos, vehículo y documentos, equipo, operación segura, capacitación, protocolo de accidentes, seguros y seguridad personal | Primera versión |
| `local/` | Adaptaciones por estado y municipio: salarios mínimos, impuestos locales, licencias, reglas de tránsito. Incluye una plantilla | Primera versión para Ciudad de México |
| `indicadores/` | Definición de cada indicador, reglas de publicación, formato del informe trimestral y un validador | Primera versión |
| `agentes/` | Capa para agentes de IA: `AGENTS.md`, `llms.txt`, índice de tareas, límites, glosario, fichas de cada documento y un buscador | Primera versión |

### Estructura del repositorio

```
PARL/
├── README.md
├── LICENSE                 (software: AGPL-3.0)
├── LICENSE-docs            (documentos: CC BY-SA 4.0)
├── gobernanza/
├── legal/
│   ├── societario/
│   ├── laboral/
│   ├── comercial/
│   ├── fiscal-pagos/
│   ├── consumidor-datos/
│   └── competencia/
├── software/
│   ├── api/                (especificación OpenAPI)
│   ├── nucleo/             (servidor en Python)
│   └── decisiones/         (registro de decisiones de arquitectura)
├── modelo/
├── operacion/
├── seguridad/
├── local/
│   └── cdmx/
├── indicadores/
├── agentes/                (índice de tareas, límites, glosario, buscador)
├── AGENTS.md               (instrucciones para agentes de IA)
└── llms.txt                (documentos con su resumen, generado)
```

## Fases de adopción en una zona

| Fase | Qué se hace | Módulos necesarios |
|---|---|---|
| **0. Canal compartido** | Los negocios abren un canal de pedidos propio. El reparto se compra por entrega a una flota externa, y cada negocio sigue usando a sus repartidores solo para sus propios pedidos | `software` (canal de pedidos e integraciones), `legal/comercial`, `legal/consumidor-datos`, `modelo` |
| **1. Entidad de reparto** | Se constituye la entidad local, que contrata a los repartidores y cubre las horas de pico | `legal/societario`, `legal/laboral`, `legal/fiscal-pagos`, `software` (despacho y aplicación de reparto), `seguridad` |
| **2. Servicio abierto** | La entidad vende entregas a otros comercios de la zona (farmacias, tiendas) para ocupar las horas valle | `indicadores`, ampliación de `legal/comercial` |

No se pasa a la fase 1 por calendario, sino cuando la zona alcanza los umbrales del modelo.

## Umbrales de referencia

Valores del primer ensayo para Ciudad de México con supuestos de 2027. Son ilustrativos: cada zona debe recalcularlos con sus datos en `modelo/`.

| Indicador | Referencia |
|---|---|
| Entregas por hora pagada para ganarle a una comisión de 20% | Cerca de 2 |
| Entregas por hora pagada para ganarle al reparto subcontratado | Cerca de 2.7 |
| Pedidos diarios en la zona para sostener una flota propia | Unos 150 |
| Negocios para arrancar | De 10 a 15, con reparto directo ya existente |
| Radio de la zona | De 2 a 2.5 km |

## Tres formas de organizar a los repartidores

| Variante | Descripción | Recomendación |
|---|---|---|
| Empleados de la entidad | Relación laboral ordinaria, con turnos y seguridad social | Opción por defecto |
| Cooperativa de repartidores | Los repartidores son socios y venden el servicio a los negocios | Válida cuando nace de los propios repartidores y se gobiernan de verdad |
| Red abierta de repartidores | Conexión libre por aplicación, bajo el régimen de plataformas digitales | Fuera del alcance inicial: exige volumen que una zona no tiene |

## Cómo adoptar PARL en tu zona

1. Lee `gobernanza/` y `operacion/`. Si trabajas con un agente de IA, apúntalo a `AGENTS.md`: lo lleva al [índice de tareas](agentes/indice-de-tareas.md).
2. Copia `local/cdmx/` como base y ajusta los valores de tu estado y municipio.
3. Carga tus datos en `modelo/` y revisa si tu zona alcanza los umbrales.
4. Empieza por la fase 0.
5. Antes de firmar cualquier plantilla de `legal/`, hazla revisar por un abogado laboral, un fiscalista y un notario de tu localidad.
6. Publica tus indicadores y comparte lo que aprendas.

## Cómo contribuir

Se aceptan contribuciones de código, plantillas legales, adaptaciones locales y datos de operación. Toda contribución se publica bajo las licencias de este repositorio. Las plantillas legales deben indicar quién las revisó, en qué fecha y contra qué versión de la ley.

## Licencias

El repositorio usa dos licencias, según el tipo de contenido:

| Contenido | Licencia | Efecto |
|---|---|---|
| Software (`software/`) | GNU Affero General Public License v3.0 o posterior (AGPL-3.0-or-later) | Cualquiera puede usarlo y modificarlo. Quien lo ofrezca como servicio en red debe publicar sus cambios |
| Documentos, plantillas legales, modelo y guías (todo lo demás) | Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0) | Cualquiera puede copiarlos y adaptarlos, citando la fuente y manteniendo la misma licencia |

El nombre "PARL" puede usarse para describir una implementación que cumpla la carta de principios de `gobernanza/`. Las licencias anteriores no conceden derechos sobre el nombre.

## Aviso legal

PARL no es asesoría legal, fiscal ni laboral. Las plantillas son puntos de partida y pueden quedar desactualizadas cuando cambie la ley. Las reglas mexicanas sobre trabajo en plataformas digitales y su seguridad social están en evolución. Cada entidad que adopte PARL es responsable de su propio cumplimiento.
