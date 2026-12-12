---
resumen: "Qué factura cada parte en un pedido: venta, envío, cuota del canal y propina."
modulo: legal
tipo: analisis
fases: [0, 1, 2]
estado: borrador
revision_profesional: true
---
# 01. Quién factura qué

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Revisado por | Nadie |

## Las operaciones de un pedido

En un pedido hay hasta cuatro operaciones distintas. Conviene no mezclarlas.

| N.º | Operación | Quién vende | Quién compra |
|---|---|---|---|
| 1 | Venta de la comida | Negocio | Cliente |
| 2 | Envío que paga el cliente | Quien reparte | Cliente, o el negocio que lo repercute |
| 3 | Reparto no cubierto por el envío | Quien reparte | Negocio |
| 4 | Uso del canal de pedidos | Proveedor del canal | Negocio |

## Comprobantes

| Operación | Comprobante | Emisor | Receptor | Certeza |
|---|---|---|---|---|
| Venta de la comida | Comprobante fiscal de ingreso; al público en general si el cliente no pide factura | Negocio | Cliente o público en general | (por confirmar) |
| Envío | Comprobante de ingreso | Ver las dos estructuras de abajo | | (pregunta abierta) |
| Reparto al negocio | Comprobante de ingreso, por periodo | Entidad o flota externa | Negocio | (por confirmar) |
| Uso del canal | Comprobante de ingreso | Proveedor | Negocio | (por confirmar) |
| Sueldos de repartidores | Comprobante de nómina | Entidad | Cada persona | (por confirmar) |
| Traslado de la mercancía | Sin complemento de carta porte en reparto local | | | (criterio) Ver documento 04 |

## Dos estructuras para el envío

El envío que paga el cliente se puede tratar de dos maneras. La elección tiene consecuencias fiscales y de consumo.

### Estructura A: el envío es un servicio de quien reparte al cliente

- El cliente compra dos cosas a dos proveedores: comida al negocio y reparto a la entidad.
- La pasarela abona el envío directamente a quien reparte.
- Quien reparte factura el envío al cliente, o lo incluye en su factura global al público.

Ventaja: el dinero del envío nunca pasa por el negocio. Refuerza que la entidad es un proveedor con clientes propios.

Inconveniente: el cliente tiene dos proveedores en una compra, y hay que explicarlo en los términos.

### Estructura B: el negocio vende la comida entregada

- El cliente compra al negocio comida puesta en su domicilio, con un cargo de envío.
- El negocio cobra todo y factura todo.
- Quien reparte factura al negocio el servicio completo, sin descontar el envío.

Ventaja: un solo vendedor frente al cliente. Es lo más simple de explicar y de reclamar.

Inconveniente: el negocio adelanta el impuesto del envío y el flujo pasa por él.

### Cuál usar

| Criterio | A | B |
|---|---|---|
| Claridad para el cliente | Menor | Mayor |
| Simplicidad contable del negocio | Mayor | Menor |
| Refuerzo del análisis laboral | Mayor | Igual |
| Encaje con el modelo económico | El modelo resta el envío del costo del negocio; equivale a A | Requiere presentar el envío como ingreso del negocio |

El contrato modelo de `legal/comercial` deja abierta esta elección en su cláusula decimoprimera. **Hay que decidirla con el fiscalista antes de configurar la pasarela.**

## Impuesto al valor agregado

| Concepto | Tratamiento | Certeza |
|---|---|---|
| Alimentos preparados para consumo, también para llevar o entregar a domicilio | Gravados a la tasa general | (por confirmar) |
| Servicio de reparto | Gravado a la tasa general | (por confirmar) |
| Acreditamiento por el negocio del impuesto del reparto | Sí, con comprobante válido y pago efectivamente realizado | (por confirmar) |
| Propinas | Son de quien reparte. Su tratamiento fiscal hay que confirmarlo | (pregunta abierta) |

El módulo `modelo` trabaja con importes sin impuesto.

## Lo que cada negocio debe tener en orden

Para entrar al canal, cada negocio necesita:

- Estar inscrito en el registro federal de contribuyentes, con una actividad acorde.
- Poder emitir comprobantes fiscales.
- Una cuenta bancaria a su nombre para recibir los cobros.

Un negocio informal no puede recibir pagos con tarjeta divididos en origen ni deducir el costo del reparto. El piloto puede ser para algunos el motivo para regularizarse, y hay regímenes simplificados pensados para negocios pequeños. (por confirmar cuál aplica a cada caso)
