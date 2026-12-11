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
| `publico` | Cualquier persona sin sesión: ver menús, cotizar, pedir, seguir un pedido |
| `cliente` | Persona con cuenta en el canal |
| `negocio` | Personal de un negocio, limitado a ese negocio |
| `reparto` | Persona que reparte |
| `despacho` | Quien coordina el reparto en un turno |
| `coordinacion` | Responsable de la operación de la zona |
| `vigilancia` | Órgano de vigilancia de la entidad |

## Autenticación

| Mecanismo | Para |
|---|---|
| Sesión con token | Personas. Acceso con código enviado al teléfono; sin contraseñas en la primera versión |
| Clave de integración | El punto de venta o el sitio de un negocio. Limitada a ese negocio y revocable |
| Enlace de seguimiento | El cliente sin cuenta. Caduca al cerrarse el pedido |
| Firma de avisos | Los avisos entrantes de la pasarela y de la flota externa se verifican por firma |

## Recursos

| Grupo | Operaciones | Usado por |
|---|---|---|
| Zona | Datos públicos, estado del servicio | Todos |
| Catálogo | Negocios, productos | Canal |
| Pedidos | Cotizar, crear, consultar, transiciones, seguimiento | Canal, panel del negocio |
| Entregas | Cotizar, solicitar, asignar, eventos | Canal, despacho, reparto, comercios de fase 2 |
| Flota | Personas, documentos, turnos y pausas | Reparto, despacho, coordinación |
| Pagos | Reembolsos, liquidaciones de efectivo | Negocio, despacho |
| Incidencias | Incidencias de servicio, reportes de seguridad | Negocio, despacho, reparto |
| Personas | Consentimientos, medidas y revisión | Canal, coordinación, reparto |
| Datos | Indicadores trimestrales, exportación de un negocio | Coordinación, vigilancia, negocio |

La versión 0.1 tiene 28 rutas y 31 operaciones.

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
| Idempotencia | Las operaciones que crean aceptan la cabecera `Idempotency-Key`. Repetir la llamada no duplica |
| Paginación | Por cursor, en las listas |
| Tiempo real | `GET /eventos` como flujo de eventos del servidor, filtrado por papel. Se especificará en la versión 0.2 |
| Versiones | Prefijo `/api/v1`. Los cambios incompatibles abren `/v2` y conviven un periodo |
| Idioma | Nombres de campos en español, sin acentos |

## Avisos salientes

El sistema avisa de los cambios de estado de pedidos y entregas a la dirección que registre cada negocio. Sirve para que su punto de venta se entere sin consultar. Cada aviso va firmado y se reintenta si falla.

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

## Validación

La especificación se valida con `openapi-spec-validator`. Cuando haya código, las pruebas comprobarán que el servidor responde conforme a ella.

```
pip install openapi-spec-validator
openapi-spec-validator software/api/openapi.yaml
```
