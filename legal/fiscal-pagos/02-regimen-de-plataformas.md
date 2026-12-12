---
resumen: "Régimen fiscal de plataformas tecnológicas y por qué el canal no debe cobrar por cuenta de los negocios."
modulo: legal
tipo: analisis
fases: [0, 1, 2]
estado: borrador
revision_profesional: true
---
# 02. Régimen fiscal de plataformas

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Revisado por | Nadie |

Desde 2020 existe un régimen fiscal para quienes venden o prestan servicios a través de plataformas tecnológicas, y obligaciones para las plataformas que intermedian. Este documento analiza si el canal de pedidos de una zona PARL queda dentro.

No hay que confundirlo con el régimen laboral de plataformas (capítulo IX Bis de la Ley Federal del Trabajo). Son normas distintas: la reforma laboral no modificó las leyes fiscales. (criterio)

## Qué establece

| Regla | Detalle | Certeza |
|---|---|---|
| Dónde está | Artículos 113-A a 113-D de la Ley del Impuesto sobre la Renta y artículo 18-J de la Ley del Impuesto al Valor Agregado | (criterio) |
| A quién retiene la plataforma | A personas físicas con actividad empresarial y, desde el 1 de enero de 2026, también a personas morales | (criterio) |
| Retención de impuesto sobre la renta | 2.1% en transporte de pasajeros y entrega de bienes; 4% en hospedaje; para venta de bienes y prestación de servicios, las fuentes dan 2.5% para 2026 por la Ley de Ingresos | (criterio; las fuentes no coinciden del todo) |
| Si el oferente no da su registro de contribuyentes | La retención de renta sube a 20% | (criterio) |
| Retención de impuesto al valor agregado | 50% del impuesto cobrado si el oferente dio su registro; 100% si no | (criterio) |
| Otras obligaciones de la plataforma | Entregar comprobante de retención, enterar lo retenido e informar a la autoridad de las operaciones | (criterio) |
| Condición de la retención de 2026 para personas morales | Que se trate de servicios digitales de intermediación y que la plataforma cobre efectivamente el precio y el impuesto por cuenta del oferente | (criterio) |

## Las tres situaciones posibles

### Situación 1: el negocio vende por una app de reparto

Es la situación de partida. La app cobra al cliente, retiene los impuestos y liquida al negocio. No depende de PARL.

### Situación 2: el canal de la zona cobra todo y luego liquida a cada negocio

El operador del canal recibe el pago completo del cliente y transfiere después a cada negocio su parte.

- El canal intermedia entre oferentes y clientes y cobra el precio por cuenta de los negocios.
- Encaja en la descripción de una plataforma de intermediación con obligación de retener. (pregunta abierta, con probabilidad alta)
- Además, quien recibe y guarda dinero ajeno puede entrar en la regulación de servicios de pago. (por confirmar)

**PARL no recomienda esta estructura.**

### Situación 3: el pago se divide en origen

Una pasarela de pagos regulada cobra al cliente y abona directamente a cada negocio su venta y a quien reparte su envío. El operador del canal solo recibe, en su caso, su cuota por el uso del software.

- El operador del canal no cobra el precio ni el impuesto por cuenta de nadie.
- El argumento es que no se cumple la condición de cobro por cuenta del oferente. (pregunta abierta)
- La pasarela tiene sus propias obligaciones, que no son las del canal.

**Es la estructura que PARL propone.** Falta que un fiscalista confirme que la división en origen basta para quedar fuera del supuesto de retención.

## Por qué importa

| Si el canal resulta ser plataforma de intermediación | Consecuencia |
|---|---|
| Debe retener renta e impuesto al valor agregado a cada negocio | Carga administrativa mensual y responsabilidad por lo no retenido |
| Debe informar a la autoridad de las operaciones de cada negocio | Sistemas y controles |
| Los negocios reciben menos en cada cobro y lo recuperan en sus declaraciones | Empeora su flujo de efectivo, que es una de las quejas contra las apps |
| En fase 0 no hay entidad que asuma esas obligaciones | No se podría operar sin constituir algo |

## Cómo diseñar el canal para la situación 3

1. Cada negocio tiene su propia cuenta de comercio en la pasarela, a su nombre y con su registro de contribuyentes.
2. El cobro al cliente se registra desde el inicio como dos cargos con dos beneficiarios, o como un cargo dividido por la pasarela.
3. El operador del canal nunca tiene saldo de ventas de los negocios.
4. La cuota por usar el canal se cobra al negocio con su propia factura, no se descuenta de las ventas.
5. Los términos para el cliente dicen quién le vende la comida y quién le presta el reparto.
6. El comprobante que recibe el cliente lo emite el negocio.

## El efectivo

En un pago en efectivo no hay pasarela. Quien reparte cobra y entrega al negocio su parte.

- Si reparte un empleado de la entidad, la entidad tiene durante unas horas dinero de los negocios. Hay que confirmar que cobrar contra entrega y liquidar el mismo día no la convierte en intermediaria en el sentido fiscal. (pregunta abierta)
- La liquidación diaria contra recibo, sin compensar con facturas del reparto, es la forma más limpia de documentarlo.

## Quienes reparten

El régimen fiscal de plataformas se diseñó pensando en repartidores independientes. En la variante por defecto de PARL son empleados: la entidad les retiene el impuesto por sueldos y no aplica el esquema de retención de plataformas. (por confirmar)
