---
resumen: "Principios de la API común, papeles, autenticación, recursos y convenciones."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 03. API

La especificación formal está en [`api/openapi.yaml`](api/openapi.yaml). Este documento explica sus principios y cómo leerla.

## Principios

1. **Una sola API.** Canal de pedidos, despacho y aplicación de reparto usan la misma. No hay puertas traseras.
2. **El contrato antes que el código.** Un cambio de comportamiento empieza por un cambio en la especificación, revisado en una solicitud de cambios.
3. **Los permisos son parte del contrato.** Cada operación declara qué papeles pueden llamarla en el campo `x-papeles`.
4. **Lo ajeno no existe.** Un negocio que pide un recurso de otro recibe 404, no 403. La API no confirma que el recurso existe.
5. **Precio cerrado.** Un pedido solo se crea desde una cotización vigente. El total no puede cambiar entre lo mostrado y lo cobrado.
6. **Historial inmutable.** Los estados cambian mediante transiciones y eventos que se añaden y no se corrigen.

## Papeles

| Papel | Quién |
|---|---|
| `publico` | Cualquier persona sin sesión: ver menús, cotizar, pedir, seguir un pedido, reclamar |
| `cliente` | Persona con cuenta en el canal |
| `negocio` | Personal de un negocio, limitado a ese negocio |
| `reparto` | Persona que reparte |
| `despacho` | Quien coordina el reparto en un turno |
| `coordinacion` | Responsable de la operación de la zona |
| `vigilancia` | Órgano de vigilancia de la entidad |
| `proveedor` | Un servicio externo que envía avisos firmados. No tiene sesión |

Los papeles de una persona se otorgan y se retiran con las operaciones de `/usuarios`, y cada cambio queda en la auditoría. Los clientes no necesitan permiso: su papel sale de iniciar sesión con su teléfono.

## Autenticación

| Mecanismo | Para | Operaciones |
|---|---|---|
| Código de un solo uso al teléfono | Personas. Sin contraseñas | `POST /sesiones/codigos`, `POST /sesiones` |
| Segundo factor | Obligatorio para coordinación y vigilancia | `/sesiones/actual/segundo-factor` |
| Clave de integración | El punto de venta o el sitio de un negocio. Limitada a ese negocio y revocable | `/negocios/{id}/claves`, cabecera `X-PARL-Clave` |
| Enlace de seguimiento | El cliente sin cuenta: seguir, reclamar y valorar su pedido | `/seguimiento/{token}` |
| Firma | Avisos entrantes de la pasarela, las flotas externas y la mensajería | `/avisos/...`, cabecera `X-PARL-Firma` |

Pedir un código responde siempre lo mismo: no revela si el teléfono tiene cuenta ni qué papeles tiene.

## Recursos

| Grupo | Operaciones | Qué cubre |
|---|---|---|
| Sesiones y usuarios | 9 | Acceso, segundo factor, permisos por papel |
| Zona | 6 | Datos públicos, estado del servicio y su historial, regla de asignación y sus versiones |
| Catálogo | 19 | Alta y datos de negocios, horario, productos, alta en la pasarela, claves, avisos, línea base, clientes del negocio |
| Clientes | 11 | Cuenta, direcciones, consentimientos, copia de los datos, solicitudes de derechos |
| Pedidos | 10 | Cotizar, crear, consultar, transiciones, pedido manual, seguimiento, reclamación y valoración |
| Entregas | 12 | Cotizar, solicitar, asignar, cancelar, eventos, propuesta y explicación de la asignación, viajes |
| Flota | 19 | Personas, documentos, turnos, cuadrante, cambios de turno, ubicaciones |
| Pagos | 9 | Pago y su división, reembolsos, efectivo, resúmenes para facturar, contracargos, conciliación |
| Incidencias | 7 | Incidencias de servicio y reportes de seguridad, con su revisión |
| Personas | 6 | Consentimientos, medidas y su revisión por otra persona |
| Datos | 8 | Indicadores, tablero de compuertas, informes publicados, auditoría, exportación, tiempo real |
| Avisos entrantes | 3 | Pasarela, flota externa, mensajería |

La versión 0.2.0 tiene 87 rutas, 119 operaciones y 97 esquemas.

## La operación central

`POST /entregas` es el servicio de reparto. Recibe origen, destino, contacto y hora en que estará listo; devuelve una entrega con su tarifa. Quien la pide no sabe ni elige quién la lleva.

La usan por igual:

- el canal de pedidos, cuando un negocio acepta un pedido;
- el punto de venta de un negocio, para un pedido recibido por teléfono;
- un comercio no socio, en fase 2.

Que sea la misma operación para todos es lo que hace del reparto un servicio especializado con objeto propio, y no personal puesto a disposición de cada negocio.

## Convenciones

| Tema | Regla |
|---|---|
| Formato | JSON |
| Importes | Enteros en centavos |
| Fechas | ISO 8601 con zona horaria |
| Errores | Objeto con `codigo` estable, `mensaje` legible y `detalles` |
| Idempotencia | Las operaciones que crean aceptan la cabecera `Idempotency-Key`. Repetir la llamada devuelve el resultado de la primera |
| Paginación | Parámetros `cursor` y `limite` (50 por defecto, 200 como máximo). La respuesta trae la cabecera `X-PARL-Cursor-Siguiente`. El catálogo se devuelve entero |
| Límite de uso | Respuesta 429 con `Retry-After` en el acceso por código |
| Versiones | Prefijo `/api/v1`. Los cambios incompatibles abren `/v2` y conviven un periodo |
| Idioma | Nombres de campos en español, sin acentos |

## Tiempo real

`GET /eventos` es un flujo de eventos del servidor. Cada sesión recibe solo los eventos de lo que puede ver. Admite `Last-Event-ID` para reanudar tras un corte sin perder eventos.

| Evento | Lo recibe |
|---|---|
| `pedido.creado`, `pedido.cambio` | El negocio del pedido, despacho |
| `entrega.asignada`, `entrega.cambio` | Quien la tiene asignada, el negocio que la pidió, despacho |
| `entrega.posicion` | Despacho |
| `turno.cambio` | La propia persona, despacho |
| `servicio.cambio` | Todos |
| `incidencia.registrada` | El negocio del pedido, despacho, coordinación |
| `alerta.retraso`, `alerta.proveedor` | Despacho y coordinación. Nunca quien reparte |

El cliente sin cuenta sigue su pedido por `GET /seguimiento/{token}/eventos`.

## Avisos

**Salientes.** El sistema avisa de los cambios de pedidos y entregas a la dirección que configure cada negocio en `/negocios/{id}/avisos`. Sirve para que su punto de venta se entere sin consultar. Cada aviso va firmado con el secreto del negocio y se reintenta si falla.

**Entrantes.** La pasarela, las flotas externas y la mensajería avisan por `/avisos/...`. Sin firma válida no se procesa nada, y un aviso repetido no tiene efecto. El estado de un pago solo cambia por esta vía.

## Lo que la API no ofrece, a propósito

| No existe | Motivo |
|---|---|
| Una lista de pedidos de todos los negocios para un negocio | Separación de datos |
| Ventas agregadas por negocio para el despacho | El despacho no las necesita |
| Una clasificación de personas por velocidad | Seguridad vial |
| Un campo de tiempo restante en las entregas de quien reparte | Seguridad vial |
| Una operación que cree medidas sin autor | Revisión humana |
| Una operación que cambie el total de un pedido | Precio cerrado |
| Una operación para que un negocio elija repartidor | Mando único del prestador |
| La lista de clientes de un negocio para la coordinación o el despacho | Los clientes son del negocio |
| Una valoración de la persona que reparte | La valoración es del pedido y no interviene en la asignación |
| Parámetros de la regla de asignación sobre rechazos o velocidad | Sin represalias y sin presión de tiempo |
| Una operación para marcar un pago como confirmado | Solo lo hace el aviso firmado de la pasarela |
| Borrado o cambio de la auditoría | Inmutable |

## Validación

La especificación se valida con `openapi-spec-validator`. Cuando haya código, las pruebas comprobarán que el servidor responde conforme a ella.

```
pip install openapi-spec-validator
openapi-spec-validator software/api/openapi.yaml
```
