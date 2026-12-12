---
resumen: "Cómo se mueve el dinero de un pedido con pago dividido en origen, efectivo y reembolsos."
modulo: legal
tipo: analisis
fases: [0, 1, 2]
estado: borrador
revision_profesional: true
---
# 03. Flujo de pagos

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Revisado por | Nadie |

## Principios

1. **El dinero de una venta va directo a quien vendió.** Ni el canal ni la entidad lo guardan.
2. **Un tercero regulado mueve el dinero.** La división la hace una pasarela de pagos, no una cuenta común.
3. **Lo que se debe por el reparto se factura y se paga aparte.** No se compensa con ventas salvo acuerdo escrito.
4. **Todo movimiento deja rastro** que permite conciliar pedido por pedido.

## Pago con tarjeta, paso a paso

Ejemplo con la estructura A del documento 01: pedido de 250 de comida y 25 de envío, con el reparto a cargo de la entidad.

| Paso | Qué ocurre | Importe |
|---|---|---|
| 1 | El cliente ve el total antes de confirmar | 275 |
| 2 | La pasarela cobra al cliente | 275 |
| 3 | La pasarela abona al negocio, menos su comisión | 250 menos comisión |
| 4 | La pasarela abona a la entidad, menos su comisión | 25 menos comisión |
| 5 | La entidad factura al negocio, al cierre de la semana, la parte del reparto no cubierta por el envío | Tarifa menos 25 |
| 6 | El negocio paga esa factura | |

Los importes son ilustrativos y no incluyen impuestos.

## Requisitos de la pasarela

| Requisito | Por qué |
|---|---|
| División del pago entre varios beneficiarios | Es la base de la estructura |
| Cuenta de comercio por cada negocio | Cada uno cobra a su nombre |
| Liquidación en plazo corto | El flujo de efectivo de los negocios |
| Reembolsos parciales | Para compensar incidencias sin anular todo el pedido |
| Reportes por pedido | Conciliación |
| Entidad regulada o que opera con una regulada | Seguridad del dinero y cumplimiento |

Hay que confirmar con cada proveedor que ofrece división de pagos en México y en qué condiciones. (por confirmar)

## Quién paga la comisión de cobro

| Opción | Efecto |
|---|---|
| Cada beneficiario paga la comisión de su parte | Lo más neutro. Es la que usa el modelo económico para el negocio |
| El negocio paga toda | Simplifica, pero el negocio financia el cobro del envío |
| Se traslada al cliente como cargo | Desaconsejado: encarece, y hay que confirmar si está permitido (por confirmar) |

## Reembolsos y compensaciones

| Caso | Quién reembolsa | Cómo |
|---|---|---|
| Producto faltante o equivocado | Negocio | Reembolso parcial desde su cuenta de comercio |
| Pedido dañado en trayecto | Quien reparte | Reembolso del envío y pago al negocio del valor del producto, según el anexo de niveles de servicio |
| Pedido no entregado | Quien responda | Reembolso total; liquidación posterior entre las partes |
| Envío gratis por retraso | Quien responda del retraso | Cupón para el siguiente pedido |

El cliente recibe el reembolso sin esperar a que las partes se pongan de acuerdo.

## Contracargos

Un contracargo es la devolución forzosa de un cobro que el titular de la tarjeta desconoce.

- Lo recibe quien cobró: el negocio por la comida, quien reparte por el envío.
- La prueba de entrega es la defensa principal. Por eso el sistema de despacho debe guardarla.
- El anexo de niveles de servicio debería decir quién asume un contracargo cuando la entrega no se puede acreditar.

## Pago en efectivo

| Paso | Qué ocurre |
|---|---|
| 1 | El cliente elige efectivo y ve el total |
| 2 | Quien reparte cobra el total al entregar |
| 3 | Entrega al negocio la parte de la venta, contra recibo, al volver o al cierre del turno |
| 4 | Entrega a su empleador la parte del envío |
| 5 | Cuadre diario por repartidor y por negocio |

Controles:

- Tope de efectivo por persona.
- Recibo por cada liquidación.
- Diferencias registradas el mismo día.
- Ningún descuento al salario fuera de lo que la ley permite. Ver `legal/laboral`.

Riesgos propios del efectivo: seguridad de quien lo lleva, faltantes y billetes falsos. El tope de efectivo es sobre todo una medida de seguridad.

## Propinas

- Son íntegras de quien reparte.
- En tarjeta, la pasarela debe poder separarlas y abonarlas a quien corresponda: a la entidad, que las entrega completas a la persona, o a la flota externa según sus reglas.
- No se usan para completar el salario.
- Su tratamiento fiscal y de seguridad social hay que confirmarlo. (pregunta abierta)

## Conciliación

Cada semana, por cada negocio:

| Dato | Fuente |
|---|---|
| Pedidos entregados | Sistema de despacho |
| Cobros con tarjeta abonados | Pasarela |
| Efectivo liquidado | Recibos |
| Reembolsos y compensaciones | Registro de incidencias |
| Factura del reparto | Entidad o flota externa |

Las diferencias se resuelven antes de emitir la factura siguiente.

## Lo que no se debe hacer

- Cobrar todo en una cuenta del coordinador o de un negocio y repartir después.
- Guardar saldos de los negocios.
- Pagar a repartidores en efectivo tomado de las ventas.
- Compensar ventas con facturas del reparto sin acuerdo escrito.
- Operar con un negocio que no puede cobrar a su nombre.
