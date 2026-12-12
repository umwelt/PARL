---
resumen: "Decisión: el cobro se divide en la pasarela y el sistema nunca guarda dinero de ventas."
modulo: software
tipo: decision
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 0004. Pago dividido en origen

**Estado:** aceptada, pendiente de verificar con pasarelas. **Fecha:** 2026-12-11.

## Contexto

Según `legal/fiscal-pagos/`, si el canal cobrara el precio por cuenta de los negocios podría quedar obligado a retener impuestos como plataforma. Además, un canal que guarda el dinero de sus miembros repite el problema que se quiere resolver.

## Decisión

El cobro se divide en la pasarela en el momento del pago: la venta a la cuenta del negocio, el envío y la propina a quien reparte. El sistema solo guarda referencias.

## Alternativas

| Alternativa | Por qué no |
|---|---|
| Cobrar todo en una cuenta del canal y liquidar después | Riesgo fiscal, riesgo de custodia y dependencia del canal |
| Que cada negocio use su propia pasarela sin relación con el envío | El cliente tendría que pagar dos veces |

## Consecuencias

- La elección de pasarela queda limitada a las que ofrecen pago dividido entre cuentas verificadas.
- Cada negocio debe completar su alta en la pasarela antes de vender.
- Si ninguna pasarela disponible cumple, esta decisión y el módulo fiscal deben revisarse antes de programar los pagos.

## Por verificar

Qué pasarelas que operan en México ofrecen esta función a negocios pequeños, con qué comisiones y plazos de abono.
