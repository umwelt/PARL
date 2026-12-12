---
resumen: "Pago dividido en origen, efectivo, reembolsos, contracargos y conciliación."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 06. Pagos

Requisito de origen: `legal/fiscal-pagos/`. El canal no recibe ni guarda el dinero de las ventas.

## Regla

El sistema da instrucciones a la pasarela y guarda referencias. El dinero va de la tarjeta del cliente a la cuenta de cada beneficiario dentro de la pasarela, sin pasar por una cuenta del canal.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Sistema
    participant P as Pasarela
    participant N as Negocio
    participant E as Entidad de reparto
    C->>S: Confirma el pedido
    S->>P: Crea un cobro dividido (venta, envío, propina)
    P-->>C: Página de pago
    C->>P: Paga
    P-->>S: Aviso firmado: pago confirmado
    P->>N: Abona la venta
    P->>E: Abona el envío y la propina
    S->>N: Muestra el pedido
```

## División de un cobro

| Concepto | Beneficiario | Notas |
|---|---|---|
| Venta | El negocio | Precio de los productos con impuestos |
| Envío | Quien presta el reparto | En fase 0, según el contrato con la flota externa |
| Propina | Quien presta el reparto | Se entrega íntegra a la persona. No es ingreso de la entidad |
| Comisión de la pasarela | La pasarela | A cargo de quien indique la configuración de la zona |

No existe un concepto de comisión del canal sobre la venta. El canal se financia con cuotas de los negocios, facturadas aparte.

## Requisitos para la pasarela

| Requisito | Motivo |
|---|---|
| Cobro dividido entre varios beneficiarios en el momento del pago | Regla fiscal y de confianza |
| Cada negocio con su propia cuenta verificada | El negocio es quien vende y quien factura |
| Avisos firmados | El estado del pago no depende de una persona |
| Reembolsos parciales por beneficiario | Atribuir cada reembolso a quien responde |
| Operación autorizada en México | Cumplimiento |

La pasarela se elige por zona. El sistema define una interfaz y cada pasarela es un adaptador (documento 07). La elección concreta está pendiente: hay que confirmar con cada proveedor que su producto de pagos divididos cumple los cinco requisitos.

## Efectivo

| Paso | Registro |
|---|---|
| El pedido se crea con forma de pago en efectivo | `pago` en estado creado |
| Quien reparte cobra al entregar | Evento de entrega con el importe cobrado |
| El sistema suma el efectivo en mano de cada persona | Campo del turno |
| Al alcanzar el tope, solo se le asignan entregas pagadas | Regla de despacho |
| Quien reparte entrega al negocio la parte de la venta | `liquidacion_efectivo`, confirmada por quien recibe |
| La parte del envío se liquida con la entidad | Al cierre del turno |

Reglas:

- Una diferencia se registra con su importe y no genera descuentos automáticos. Los descuentos de salario tienen límites legales (`legal/laboral`).
- Un robo se registra como reporte de incidente y el importe no se imputa a la persona.
- El tope de efectivo es un parámetro de seguridad de la zona.

## Reembolsos

| Caso | A cargo de | Mecanismo |
|---|---|---|
| Pedido rechazado o no aceptado | Nadie: se anula el cobro completo | Automático |
| Producto faltante o equivocado | Negocio | Parcial, sobre la venta |
| Pedido no entregado por causa del reparto | Entidad de reparto | Total: la entidad compensa al negocio según el contrato |
| Retraso con compensación | Según la tabla de `operacion/06` | Parcial |
| Cobro duplicado | Quien lo recibió | Total del duplicado |

Cada reembolso indica a cargo de quién va. La API no permite reembolsar sin ese dato.

## Contracargos

Un contracargo llega como aviso de la pasarela. El sistema reúne la evidencia: cotización mostrada, aceptación de términos, eventos de la entrega y prueba de entrega. La responde quien recibió el dinero.

## Facturación

| Factura | Emisor | Receptor | Qué hace el sistema |
|---|---|---|---|
| La venta | El negocio | El cliente | Recoge los datos fiscales del cliente y se los pasa al negocio |
| El servicio de reparto | La entidad de reparto | El negocio | Genera el resumen del periodo con las entregas |
| La cuota del canal | El operador del canal | El negocio | Genera el resumen del periodo |

El sistema no emite comprobantes fiscales en la primera versión. Prepara los datos para quien los emite.

## Conciliación

Cada día, una tarea compara los pagos confirmados según la pasarela con los pedidos del sistema, y las liquidaciones de efectivo con las entregas cobradas. Las diferencias se muestran a la coordinación. Ningún importe se corrige solo.

## Datos de pago

El sistema no ve ni almacena números de tarjeta. El cliente los introduce en la página de la pasarela. Se guardan la referencia del cobro, el importe, el estado y los últimos cuatro dígitos si la pasarela los devuelve.
