---
resumen: "Qué contratos hay entre negocios, entidad, flota externa y clientes, y qué riesgos tiene cada uno."
modulo: legal
tipo: analisis
fases: [0, 1, 2]
estado: borrador
revision_profesional: true
---
# 01. Mapa de contratos

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Revisado por | Nadie |

## Quién se relaciona con quién

| N.º | Entre | Qué regula | Fase | Documento |
|---|---|---|---|---|
| 1 | Cliente y negocio | La compra de la comida | Todas | `legal/consumidor-datos` |
| 2 | Cliente y quien opera el canal | Uso del canal, privacidad, reclamaciones | Todas | `legal/consumidor-datos` |
| 3 | Negocio y proveedor del canal de pedidos | Uso del software o del servicio | 0 | Términos del proveedor |
| 4 | Negocio y flota externa | Entregas pagadas por unidad | 0 | Documento 04 |
| 5 | Negocio y pasarela de pagos | Cobro con tarjeta y división del pago | Todas | Términos del proveedor |
| 6 | Negocio y los demás negocios | Compromisos del piloto | 0 | `operacion/plantillas/carta-de-adhesion.md` |
| 7 | Negocio y la entidad, como socio | Estatutos | 1 | `legal/societario` |
| 8 | Negocio y la entidad, como cliente | Servicio de reparto | 1 | Documentos 02 y 03 |
| 9 | Entidad y quienes reparten | Relación laboral o societaria | 1 | `legal/laboral` |
| 10 | Entidad y flota externa | Excedente de los picos | 1 | Documento 04 |
| 11 | Entidad y comercios no socios | Servicio de reparto | 2 | Documento 05 |
| 12 | Entidad y financiadores | Préstamos o subvenciones | 1 | `legal/societario` |

## Por qué el negocio es a la vez socio y cliente

En la fase 1, cada negocio tiene dos relaciones distintas con la entidad:

- **Como socio**, decide en la asamblea y aporta capital. Lo regulan los estatutos.
- **Como cliente**, compra entregas y las paga. Lo regula el contrato de servicio.

Mantenerlas separadas importa:

| Si se mezclan | Problema |
|---|---|
| El socio paga el servicio "con su aportación" | Se confunde capital con ingresos |
| No hay contrato de servicio porque "somos socios" | Falta el contrato escrito que la ley laboral exige para servicios especializados, si aplica |
| Un socio con cargo obtiene mejores condiciones | Conflicto de interés y trato desigual entre competidores |
| Un socio da órdenes a repartidores "porque la empresa es suya" | Apariencia de subcontratación de personal |

## Flujo del dinero en un pedido

### Pago con tarjeta

| Importe | De quién | A quién |
|---|---|---|
| Precio de la comida | Cliente | Negocio |
| Envío | Cliente | Quien reparte: flota externa o entidad |
| Comisión de cobro | Negocio y, en su parte, quien reparte | Pasarela |
| Parte del reparto no cubierta por el envío | Negocio | Quien reparte, por factura periódica |

La pasarela divide el pago en origen. La entidad no recibe el importe de la venta. (pregunta abierta: confirmar que esta división evita que quien opera el canal se considere intermediario obligado a retener impuestos por las ventas de los negocios)

### Pago en efectivo

| Importe | Quién lo cobra | Qué hace |
|---|---|---|
| Precio de la comida y envío | Quien reparte | Entrega al negocio la parte de la comida, contra recibo. Entrega el envío a su empleador |

El anexo de niveles de servicio fija el procedimiento.

## Facturación

| Operación | Quién factura | A quién |
|---|---|---|
| Venta de comida | Negocio | Cliente |
| Envío cobrado al cliente | Quien presta el reparto | Cliente (pregunta abierta: o el negocio, según cómo se estructure) |
| Reparto no cubierto por el envío | Quien presta el reparto | Negocio |
| Uso del canal | Proveedor del canal | Negocio |

El detalle está en el módulo `legal/fiscal-pagos`.

## Lo que cambia entre fases

| | Fase 0 | Fase 1 | Fase 2 |
|---|---|---|---|
| Quién reparte | Flota externa, y repartidores propios en sus propios pedidos | Entidad, con flota externa para el excedente | Igual |
| Contrato de reparto del negocio | Con la flota externa | Con la entidad | Con la entidad |
| Quién responde ante el cliente por el reparto | Lo que digan los términos del canal; el negocio da la cara | La entidad | La entidad |
| Clientes de la entidad | No existe | Socios | Socios y terceros |
