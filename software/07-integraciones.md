---
resumen: "Interfaces con pasarela, flotas, mensajería, puntos de venta y mapas."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 07. Integraciones

Cada servicio externo se usa a través de una interfaz fija. El núcleo conoce la interfaz, no al proveedor.

## Interfaces

### Pasarela de pagos

| Operación | Entrada | Salida |
|---|---|---|
| `crear_cobro` | Pedido, reparto del importe por beneficiario | Referencia, enlace de pago |
| `consultar_cobro` | Referencia | Estado |
| `reembolsar` | Referencia, importe, beneficiario a cargo | Referencia del reembolso |
| `alta_beneficiario` | Datos del negocio | Enlace para que el negocio complete su verificación |
| `verificar_aviso` | Cabeceras y cuerpo | Evento validado o rechazo |

### Flota de reparto

La misma interfaz sirve para la flota propia y para una flota externa.

| Operación | Entrada | Salida |
|---|---|---|
| `cotizar` | Origen, destino, hora | Tarifa, tiempo estimado |
| `solicitar` | Entrega | Referencia |
| `cancelar` | Referencia | Confirmación, costo si lo hay |
| `estado` | Referencia | Estado normalizado, posición si existe |
| `verificar_aviso` | Cabeceras y cuerpo | Evento validado |

| Adaptador | Fase | Descripción |
|---|---|---|
| `propia` | 1 y 2 | Envía la entrega al módulo de despacho |
| `externa_api` | 0 y picos | Servicio de reparto de un tercero con API |
| `manual` | 0 | El negocio avisa a su propio repartidor; el sistema solo registra. Solo para los pedidos de ese negocio |

El adaptador `manual` existe porque en fase 0 un negocio puede repartir con su propio empleado. No permite asignar ese repartidor a pedidos de otro negocio: sería poner personal a disposición de un tercero.

Los estados de cada proveedor se traducen a los del documento 04. Lo que no tenga equivalente se guarda como nota y no cambia el estado.

### Mensajería

| Operación | Uso |
|---|---|
| `enviar_plantilla` | Confirmación, pedido en camino, entregado, incidencia |
| `recibir_mensaje` | Inicio de un pedido por mensajería, respuestas |
| `enviar_codigo` | Código de acceso para iniciar sesión |

Reglas:

- Los mensajes sobre un pedido no requieren consentimiento de promociones. Las promociones sí, y el adaptador lo comprueba antes de enviar.
- Toda promoción incluye cómo dejar de recibirla, y la baja tiene efecto inmediato.
- El número desde el que se escribe pertenece al canal de la zona. La lista de clientes de cada negocio sigue siendo de ese negocio.

### Punto de venta

| Dirección | Contenido |
|---|---|
| Del sistema al negocio | Aviso de pedido nuevo y de cambios de estado |
| Del negocio al sistema | Aceptar, marcar listo, solicitar una entrega para un pedido telefónico, actualizar disponibilidad de productos |

La mayoría de los negocios pequeños no tiene un punto de venta con integración. Para ellos basta el panel del negocio en una tableta o un teléfono, y una impresora de tickets opcional.

### Mapas y rutas

| Operación | Uso |
|---|---|
| `geocodificar` | Convertir una dirección en un punto |
| `ruta` | Distancia y tiempo entre dos puntos según el vehículo |
| `dentro_de_zona` | Comprobar si un destino está en el polígono |

Datos de OpenStreetMap y un motor de rutas que la zona pueda alojar. Las direcciones en México son irregulares: el campo de referencias y la confirmación del punto en el mapa por el cliente son obligatorios en el diseño del canal.

## Reglas comunes

| Regla | Detalle |
|---|---|
| Un adaptador por archivo | Con sus pruebas y un simulador para desarrollo |
| Sin lógica de negocio | El adaptador traduce. Las decisiones están en el núcleo |
| Secretos fuera del repositorio | En variables de entorno |
| Tiempos de espera y reintentos | Definidos por interfaz, con retroceso |
| Fallo visible | Si un proveedor no responde, el despacho lo ve. No hay fallos silenciosos |
| Datos mínimos | A cada proveedor se le envía solo lo necesario para su función |
| Contrato de encargo | Todo proveedor que recibe datos personales firma el contrato de `legal/consumidor-datos` |

## Simuladores

Cada interfaz tiene un adaptador simulado que no llama a nadie. Permite desarrollar y probar el sistema completo sin cuentas de proveedores, y montar una demostración para captar negocios.

## Lo que no se integra

- Las aplicaciones de reparto de las que los negocios quieren salir. El sistema no importa sus pedidos ni sus clientes.
- Redes de publicidad y herramientas de seguimiento de terceros en el canal de pedidos.
