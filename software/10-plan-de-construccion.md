---
resumen: "Hitos de construcción del software y su avance."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 10. Plan de construcción

Orden propuesto para pasar del diseño al código. Cada hito termina en algo que una zona puede usar o probar.

## Hitos

| Hito | Contenido | Sirve para | Fase |
|---|---|---|---|
| H0 | Esqueleto del núcleo, migraciones, autenticación, simuladores, pruebas de contrato contra la especificación | Que varias personas programen en paralelo | |
| H1 | Acceso por código, alta de negocios y productos, cotización, pedido, panel del negocio, pago simulado | Demostración para captar negocios | 0 |
| H2 | Adaptador de una pasarela real con pago dividido; reembolsos | Cobrar el primer pedido real | 0 |
| H3 | Solicitud de entrega con adaptadores `manual` y `externa_api`; seguimiento para el cliente | Operar la fase 0 | 0 |
| H4 | Pedido por mensajería; consentimientos; exportación de datos de un negocio | Migrar clientes | 0 |
| H5 | Flota: personas, documentos, turnos; aplicación de reparto; despacho con asignación manual | Primeros turnos con personal propio | 1 |
| H6 | Asignación propuesta por el sistema, agrupación, efectivo y liquidaciones | Alcanzar la productividad del modelo | 1 |
| H7 | Incidencias, reportes de incidente, medidas y revisión, auditoría | Cumplimiento completo | 1 |
| H8 | Indicadores trimestrales y tablero de compuertas | Decidir el paso de fase con datos | 1 |
| H9 | Claves de integración y entregas para comercios no socios | Fase 2 | 2 |

H1 a H4 bastan para lanzar la fase 0 del calendario de `operacion/09`.

## Avance

| Hito | Estado |
|---|---|
| H0, primera parte: esqueleto, contrato, permisos, simuladores, pruebas | Hecho |
| H0, segunda parte: base de datos, migraciones, seguridad por fila, auditoría persistente | Hecho |
| H1, adelanto: lectura del catálogo | Hecho |
| H1 (resto) a H9 | Pendientes |

## Qué necesita cada hito antes de empezar

| Hito | Decisión o dato pendiente |
|---|---|
| H2 | Elegir la pasarela y confirmar que divide el pago como exige el documento 06 |
| H3 | Elegir la flota externa de la zona y obtener acceso a su API |
| H4 | Proveedor de mensajería y plantillas aprobadas |
| H5 | Respuesta de asesoría a las dos preguntas laborales abiertas (`legal/laboral/06`) |
| H6 | Política de asignación aprobada por la entidad |
| H9 | Contrato de servicio a terceros revisado |

## Estructura prevista del código

```
software/
  api/openapi.yaml          contrato
  nucleo/                   servicio en Python
    parl/
      catalogo/ pedidos/ entregas/ flota/ pagos/
      incidencias/ seguridad_vial/ consentimientos/
      indicadores/ auditoria/ identidad/
      adaptadores/
        pasarela/ flota/ mensajeria/ mapas/
    migraciones/
    pruebas/
      contrato/             el servidor cumple la especificación
      requisitos_negativos/ N1 a N10 del documento 09
  canal/                    web de pedidos y panel del negocio
  despacho/                 aplicación de despacho
  reparto/                  aplicación de reparto
  despliegue/               contenedores y guía de instalación
```

## Criterios de calidad

| Criterio | Regla |
|---|---|
| Contrato | Ninguna operación en el servidor que no esté en la especificación, ni al revés |
| Requisitos negativos | Las pruebas N1 a N10 son obligatorias para fusionar |
| Importes | Enteros. Una prueba recorre el código en busca de decimales de coma flotante en importes |
| Migraciones | Reversibles y probadas con datos |
| Accesibilidad | El canal funciona con lector de pantalla y en teléfonos de gama baja |
| Idioma | Interfaz en español. Textos separados del código para poder adaptarlos |
| Documentación | Una zona debe poder instalar el sistema con la guía, sin ayuda de quien lo escribió |

## Riesgos del desarrollo

| Riesgo | Respuesta |
|---|---|
| Ninguna pasarela divide el pago como se necesita | Es una condición del modelo fiscal. Sin ella hay que revisar `legal/fiscal-pagos` antes de programar H2 |
| La flota externa no ofrece API a negocios pequeños | Empezar con el adaptador `manual` y un acuerdo comercial conjunto |
| Querer reproducir una aplicación grande | El alcance está en el documento 01. Lo que no está ahí, no se construye |
| Un solo mantenedor | H0 debe dejar el proyecto en condiciones de recibir contribuciones |
| Código escrito con asistentes automáticos sin revisión | Las pruebas de contrato y de requisitos negativos se ejecutan en cada solicitud de cambios |

## Qué queda por diseñar

La especificación de la API (versión 0.2.0) cubre las fases 0 a 2. Lo que sigue fuera:

| Tema | Cuándo |
|---|---|
| Facturación electrónica: el sistema prepara los datos, no emite comprobantes | Posterior, si una zona lo pide |
| Interfaces de las tres aplicaciones (canal, despacho, reparto) | Al empezar cada una |
| Guía de instalación y despliegue | Con H3 |
| Pruebas de carga | Al terminar H3 |
| Cuenta única de cliente entre zonas | Fuera de alcance (decisión 0003) |

La especificación cambiará al implementarla. Cada cambio pasa por una solicitud que modifica primero `api/openapi.yaml`.
