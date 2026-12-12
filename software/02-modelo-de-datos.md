---
resumen: "Tablas, reglas de acceso por papel y plazos de conservación de datos."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 02. Modelo de datos

## Entidades principales

```mermaid
erDiagram
    NEGOCIO ||--o{ PRODUCTO : ofrece
    NEGOCIO ||--o{ PEDIDO : recibe
    CLIENTE ||--o{ PEDIDO : hace
    CLIENTE ||--o{ CONSENTIMIENTO : otorga
    NEGOCIO ||--o{ CONSENTIMIENTO : recibe
    PEDIDO ||--|{ LINEA_PEDIDO : contiene
    PEDIDO ||--o| ENTREGA : genera
    PEDIDO ||--o{ PAGO : se_cobra_con
    PAGO ||--|{ REPARTO_PAGO : se_divide_en
    ENTREGA }o--o| PERSONA_REPARTO : asignada_a
    ENTREGA ||--o{ EVENTO_ENTREGA : registra
    ENTREGA }o--o| VIAJE : agrupada_en
    PERSONA_REPARTO ||--o{ TURNO : trabaja
    TURNO ||--o{ PAUSA : incluye
    PERSONA_REPARTO ||--o{ DOCUMENTO : tiene
    PERSONA_REPARTO ||--o{ LIQUIDACION_EFECTIVO : entrega
    PEDIDO ||--o{ INCIDENCIA : puede_tener
    PERSONA_REPARTO ||--o{ REPORTE_INCIDENTE : sufre
```

## Tablas

### Catálogo

| Tabla | Campos principales | Notas |
|---|---|---|
| `negocio` | id, nombre comercial, razón social, registro de contribuyentes, domicilio, ubicación, horario, estado, identificador en la pasarela | El identificador de la pasarela es la cuenta donde se abona su venta |
| `producto` | id, negocio, nombre, descripción, precio con impuestos, disponible, alérgenos declarados, es alcohol | El precio se guarda con impuestos: es lo que ve el cliente |
| `zona` | polígono de entrega, tarifas de envío por distancia, horario, estado del servicio | Una fila por instalación |

### Clientes y consentimiento

| Tabla | Campos principales | Notas |
|---|---|---|
| `cliente` | id, nombre, teléfono, correo opcional | Cuenta común del canal |
| `direccion` | cliente, texto, referencias, ubicación | |
| `consentimiento` | cliente, negocio o canal, finalidad, medio, otorgado en, retirado en, evidencia | Una fila por aceptación. Nunca se borra: se marca la retirada |

### Pedidos

| Tabla | Campos principales | Notas |
|---|---|---|
| `pedido` | id, número legible, negocio, cliente, dirección, estado, subtotal, envío, propina, total, forma de pago, hora prometida, creado en | El total se calcula en la cotización y no cambia |
| `linea_pedido` | pedido, producto, cantidad, precio unitario, notas | Copia el precio en el momento del pedido |
| `cotizacion` | id, contenido del carrito, envío, total, válida hasta | Lo que se mostró al cliente antes de confirmar. Se conserva como prueba |

### Entregas

| Tabla | Campos principales | Notas |
|---|---|---|
| `entrega` | id, pedido opcional, solicitante, origen, destino, proveedor (propio o externo), persona asignada, viaje, estado, tarifa, lista para recoger a las, prueba de entrega | El pedido es opcional: en fase 2 un comercio pide una entrega sin pedido del canal |
| `evento_entrega` | entrega, tipo, momento, ubicación opcional, autor | Historial inmutable |
| `viaje` | id, persona, entregas en orden | Agrupa entregas de un mismo recorrido |

### Flota

| Tabla | Campos principales | Notas |
|---|---|---|
| `persona_reparto` | id, nombre, teléfono, tipo de relación, vehículo, alta en seguridad social (fecha), estado | Sin alta registrada no se puede abrir un turno |
| `documento` | persona, tipo, vence el, verificado por, verificado en | Licencia, tarjeta de circulación, póliza. Un documento vencido bloquea el turno |
| `turno` | persona, inicio previsto, fin previsto, inicio real, fin real, tipo | |
| `pausa` | turno, inicio, fin, motivo | |
| `ubicacion` | persona, turno, momento, punto | Solo existe dentro de un turno abierto. Se elimina a los 30 días |

### Dinero

| Tabla | Campos principales | Notas |
|---|---|---|
| `pago` | id, pedido, forma, estado, referencia en la pasarela, total | El sistema guarda la referencia, no el dinero |
| `reparto_pago` | pago, beneficiario, concepto (venta, envío, propina), importe | Cómo se dividió el cobro |
| `reembolso` | pago, importe, motivo, a cargo de, referencia | |
| `liquidacion_efectivo` | persona, negocio, importe, entregas incluidas, recibida por, momento | El recibo de la entrega de efectivo |
| `factura_reparto` | negocio, periodo, entregas, importe | Lo que la entidad cobra al negocio |

### Incidencias y seguridad

| Tabla | Campos principales | Notas |
|---|---|---|
| `incidencia` | pedido, tipo, descripción, responsable, compensación, costo, a cargo de, resuelta | Incidencias de servicio |
| `reporte_incidente` | persona, tipo, gravedad, momento, lugar, contexto, acciones, revisión | Accidentes, asaltos, casi accidentes. Acceso restringido |
| `suspension_servicio` | motivo, alcance, inicio, fin, decidida por | Lluvia, inseguridad |
| `medida` | persona, tipo, conducta, regla, decidida por, comunicada en, revisión solicitada, revisada por, resultado | Toda medida disciplinaria la registra una persona con nombre |

### Sistema

| Tabla | Campos principales | Notas |
|---|---|---|
| `usuario` | id, teléfono, papel, negocio o persona vinculada, segundo factor, otorgado por, retirado en | Un permiso por fila. Los clientes no tienen fila aquí |
| `codigo_de_acceso` | teléfono, resumen del código, caduca en, intentos | Se guarda el resumen, nunca el código. Caduca en minutos |
| `sesion` | id, usuario o cliente, papel, caduca en, cerrada en | Permite cerrar y revocar sesiones |
| `clave_integracion` | negocio, nombre, resumen de la clave, último uso, revocada en | La clave solo se muestra al crearla |
| `destino_de_avisos` | negocio, dirección, eventos, secreto, último fallo | |
| `clave_de_idempotencia` | clave, operación, autor, respuesta, caduca en | Evita duplicados al reintentar |
| `auditoria` | autor, acción, recurso, momento, detalles | Quién vio o cambió qué. No admite cambios |
| `evento_saliente` | tipo, contenido, destino, estado, intentos | Avisos a sistemas externos y flujo en tiempo real |
| `aviso_entrante` | proveedor, identificador del proveedor, recibido en, procesado | Para descartar avisos repetidos |

### Operación y gobierno

| Tabla | Campos principales | Notas |
|---|---|---|
| `regla_de_asignacion` | versión, texto, parámetros, vigente desde, aprobada por, cambiada por | Una fila por versión. La vigente es la última |
| `asignacion_explicada` | entrega, versión de la regla, candidaturas, decidida por, motivo del cambio | Qué alternativas había en cada asignación |
| `turno_planificado` | persona, inicio, fin, tipo, publicado en | El cuadrante |
| `solicitud_de_cambio_de_turno` | turno planificado, motivo, propuesta, estado, resuelta por | |
| `linea_base` | negocio, fecha del dato, campos de la plantilla | Privada del negocio |
| `valoracion` | pedido, puntuación, comentario | Del pedido, no de una persona |
| `solicitud_de_derechos` | tipo, contacto, estado, recibida en, responder antes de, respuesta | Controla el plazo legal |
| `contracargo` | pago, importe, motivo, estado, responde, responder antes de | |
| `conciliacion` | fecha, estado, diferencias | Una por día |
| `informe_publicado` | año, trimestre, contenido, publicado en | Lo que la zona hace público |
| `exportacion` | solicitante, alcance, estado, enlace, caduca en | Copias de datos de un negocio o de una persona |

## Reglas de acceso

El acceso se impone en la base de datos, con seguridad por fila, además de en la API. Un error en una consulta no debe poder mostrar a un negocio los datos de otro.

| Papel | Ve | No ve |
|---|---|---|
| Cliente | Sus pedidos y sus datos | Nada de otros |
| Negocio | Sus productos, sus pedidos, sus clientes, sus incidencias, sus facturas | Pedidos, clientes y cifras de cualquier otro negocio |
| Reparto | Las entregas que tiene asignadas, mientras están en curso; sus turnos; sus datos | El teléfono del cliente sin enmascarar; entregas cerradas; datos de otras personas |
| Despacho | Entregas, turnos, personas en turno, incidencias | Ventas por negocio; reportes de incidente cerrados |
| Coordinación | Todo lo operativo y los indicadores | Datos de pago más allá de las referencias |
| Vigilancia | Cuentas, indicadores, medidas, reportes de incidente | Datos de clientes |

## Conservación

| Dato | Plazo | Qué pasa después |
|---|---|---|
| Ubicaciones de reparto | 30 días | Se eliminan |
| Datos de entrega visibles para quien reparte | Hasta cerrar la entrega | Dejan de estar accesibles |
| Cuenta de cliente sin pedidos | 24 meses | Se anonimiza |
| Pedidos y pagos | El plazo fiscal que se confirme | Se anonimiza el cliente y se conserva el resto |
| Consentimientos | Vigencia más el plazo de prueba | Se conservan como evidencia |
| Auditoría | 24 meses | Se elimina |

Los plazos son los propuestos en `legal/consumidor-datos/03-datos-personales.md` y deben confirmarse.

## Identificadores

- Identificadores internos opacos (UUID).
- Número de pedido legible y corto para hablar con el cliente.
- Ningún identificador expone cuántos pedidos tiene un negocio.

## Importes

- Enteros en centavos, nunca decimales de coma flotante.
- Moneda en la configuración de la zona.
- Precios al cliente con impuestos; importes entre empresas sin impuestos y con el impuesto aparte.
