---
resumen: "Cómo funciona un día de servicio, quién hace qué y con qué estándares de tiempo."
modulo: operacion
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 05. Operación diaria

Cómo funciona un día normal, quién hace qué y con qué estándares.

## Papeles

| Papel | Responsabilidad | Quién lo ocupa |
|---|---|---|
| Coordinación | Relación con los negocios, indicadores, decisiones semanales | Una persona nombrada por los miembros |
| Despacho | Asignar entregas, vigilar tiempos, resolver incidencias en vivo | En fase 0, la coordinación; en fase 1, una persona por turno |
| Negocio | Aceptar, preparar y empacar a tiempo | Cada miembro |
| Repartidor | Recoger, entregar, cobrar si es en efectivo, reportar | Flota externa o empleados de la entidad |
| Atención al cliente | Responder dudas y reclamaciones | Despacho, con un solo número o chat |

## El recorrido de un pedido

| Paso | Responsable | Estándar |
|---|---|---|
| 1. El cliente pide y paga o elige efectivo | Canal | Precio total visible antes de confirmar |
| 2. El negocio acepta | Negocio | En menos de 2 minutos |
| 3. Se solicita reparto | Despacho o automático | Al aceptar, con hora de recogida |
| 4. El negocio prepara y empaca | Negocio | En el tiempo comprometido, bolsa sellada |
| 5. El repartidor recoge | Repartidor | Espera máxima de 5 minutos |
| 6. Entrega | Repartidor | Dentro de la hora prometida, con prueba de entrega |
| 7. Cierre | Canal | Pedido marcado como entregado y valoración solicitada |

## Estándares de servicio

Valores iniciales. Cada zona los ajusta con sus datos.

| Indicador | Objetivo |
|---|---|
| Tiempo total desde el pedido hasta la entrega | 35 minutos o menos en 90% de los pedidos |
| Aceptación del negocio | Menos de 2 minutos |
| Espera del repartidor en el negocio | 5 minutos o menos |
| Pedidos con incidencia | Menos de 3% |
| Pedidos cancelados | Menos de 2% |
| Respuesta a una reclamación | Menos de 10 minutos en horario de servicio |

## Empaque

- Bolsa cerrada con sello o grapa, con el número de pedido visible.
- Bebidas separadas y en posición vertical.
- Caliente y frío en bolsas distintas.
- El repartidor no abre la bolsa. Si llega abierta al cliente, es incidencia.

## Pagos

### Con tarjeta

El cobro se divide en origen: la parte de la comida va al negocio y la parte del envío a quien reparte. La entidad no recibe ni guarda el dinero de las ventas de los negocios **(revisar)**.

### En efectivo

El efectivo sigue siendo habitual y no se puede ignorar.

- El repartidor entrega al negocio el efectivo de sus pedidos al volver, o al final del turno, contra recibo.
- Tope de efectivo que un repartidor puede llevar encima. Al alcanzarlo, liquida antes de seguir.
- Cuadre diario por repartidor y por negocio.
- Las diferencias se registran como incidencia el mismo día.
- En fase 0, confirmar si la flota externa acepta pedidos en efectivo. Si no, esos pedidos van con el repartidor propio del negocio.

### Facturación

Cada negocio factura su venta. Quien reparte factura el servicio de reparto. El detalle fiscal corresponde al módulo `legal/fiscal-pagos` **(revisar)**.

## Rutina del despacho

**Antes de abrir**
- Confirmar los repartidores del turno y los sustitutos.
- Revisar el pronóstico de lluvia y los eventos del día.
- Comprobar que el canal y los cobros funcionan con un pedido de prueba.

**Durante el servicio**
- Vigilar los pedidos que superan 25 minutos sin salir del negocio.
- Agrupar pedidos cuando cumplan la regla de agrupación.
- Enviar el excedente a la flota externa antes de que se acumule espera.

**Al cerrar**
- Cuadre de efectivo.
- Registro de incidencias del día.
- Tres cifras al tablero: pedidos, tiempo medio, incidencias.

## Reunión semanal

Treinta minutos, con el tablero delante (`plantillas/tablero-semanal.csv`):

1. Pedidos de la semana por negocio y por origen.
2. Tiempos y productividad.
3. Incidencias repetidas y qué se cambia.
4. Posición frente a las compuertas del capítulo 07.
5. Una sola mejora para la semana siguiente.

## Punto de control

- [ ] Papeles asignados con nombre.
- [ ] Estándares de servicio aceptados por todos los negocios.
- [ ] Procedimiento de efectivo probado con pedidos reales.
- [ ] Reunión semanal con fecha fija.
