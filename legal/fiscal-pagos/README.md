---
resumen: "Módulo de facturación, flujo de pagos e impuestos."
modulo: legal
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: true
---
# Módulo `legal/fiscal-pagos`

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Normas de referencia | Ley del Impuesto sobre la Renta, Ley del Impuesto al Valor Agregado, Ley de Ingresos de la Federación 2026, Resolución Miscelánea Fiscal. Ver `FUENTES.md` |
| Revisado por | Nadie |
| Ámbito territorial | Federal, con notas para Ciudad de México |

Este módulo responde: **¿cómo se mueve el dinero de un pedido, quién factura cada parte y qué impuestos genera?**

## La respuesta corta

1. **Cada uno factura lo suyo.** El negocio factura la comida. Quien reparte factura el reparto.
2. **El canal no debe cobrar el precio de la venta por cuenta de los negocios.** Si lo hace, puede quedar obligado a retener impuestos como plataforma de intermediación. La división del pago en origen busca evitarlo.
3. **La entidad de reparto tributa como una empresa de servicios**, con nómina y sus impuestos asociados.
4. **El reparto local en moto no requiere el complemento de carta porte**, según los criterios consultados.

Todo lo anterior está pendiente de confirmar con un fiscalista.

## Documentos

| Documento | Pregunta que responde |
|---|---|
| [01 Quién factura qué](01-quien-factura-que.md) | ¿Qué comprobantes emite cada participante? |
| [02 Régimen de plataformas](02-regimen-de-plataformas.md) | ¿Cuándo hay que retener impuestos a los negocios, y cómo se evita? |
| [03 Flujo de pagos](03-flujo-de-pagos.md) | ¿Cómo se divide un cobro con tarjeta y cómo se maneja el efectivo? |
| [04 Impuestos de la entidad](04-impuestos-de-la-entidad.md) | ¿Qué paga la entidad de reparto? |
| [05 Preguntas para el fiscalista](05-preguntas-para-el-fiscalista.md) | ¿Qué hay que consultar antes de operar? |
| [Fuentes](FUENTES.md) | Normas y documentos consultados |

Las marcas de certeza están definidas en `legal/README.md`.
