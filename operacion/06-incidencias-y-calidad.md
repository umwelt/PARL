---
resumen: "Cómo se resuelven las incidencias de pedidos, quién responde y qué compensación se da."
modulo: operacion
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 06. Incidencias y calidad

En un servicio compartido, las incidencias mal resueltas rompen la confianza entre miembros antes que la relación con los clientes. Este capítulo fija de antemano quién responde por qué.

## Tipos de incidencia y responsable

| Incidencia | Responsable habitual | Quién asume el costo |
|---|---|---|
| Producto equivocado o incompleto | Negocio | Negocio |
| Pedido que sale tarde de la cocina | Negocio | Negocio |
| Retraso en el trayecto | Reparto | Reparto |
| Producto dañado en el trayecto, con empaque correcto | Reparto | Reparto |
| Producto dañado por mal empaque | Negocio | Negocio |
| Bolsa abierta o manipulada | Reparto | Reparto |
| Dirección equivocada dada por el cliente | Cliente | Se cobra un segundo envío si el cliente lo acepta |
| Cliente ausente | Cliente | El pedido se cobra; se documenta el intento |
| Fallo del canal o del cobro | Canal | Fondo común |
| Diferencia de efectivo | Quien tenía el efectivo | Según el cuadre |
| Accidente del repartidor | Quien lo emplea | Seguridad social y seguros, según el módulo `seguridad` |

Cuando no esté claro, decide la coordinación con la información del registro. Si un miembro no está de acuerdo, lo revisa la reunión semanal.

## Cómo se atiende

1. **El cliente siempre recibe respuesta en minutos**, de un solo contacto. No se le pide que hable con el negocio y con el repartidor por separado.
2. **Primero se resuelve, después se asigna la responsabilidad.** La compensación al cliente no espera a saber de quién fue la culpa.
3. **Todo se registra** el mismo día en `plantillas/registro-de-incidencias.csv`.
4. **La compensación sigue una tabla fija**, para que dos clientes con el mismo problema reciban lo mismo.

### Compensación al cliente

Valores iniciales que cada zona ajusta.

| Caso | Compensación |
|---|---|
| Retraso de más de 20 minutos sobre la hora prometida | Envío gratis en el siguiente pedido |
| Producto faltante | Reembolso del producto o reposición, a elección del cliente |
| Producto equivocado o dañado | Reposición sin costo, o reembolso |
| Pedido que no llega | Reembolso total |

Las reglas de devolución y reclamación deben figurar en los términos que el cliente acepta **(revisar)**.

## Accidente o emergencia

1. La persona primero: atención médica y aviso a su contacto de emergencia.
2. Aviso inmediato al despacho, que reasigna los pedidos en curso.
3. Aviso a los clientes afectados.
4. Registro del hecho con hora y lugar.
5. Trámite de seguridad social y seguros según el módulo `seguridad`.

Nunca se pide a un repartidor que termine una entrega después de un accidente.

## Calidad

### Señales que hay que vigilar

| Señal | Umbral de alerta | Acción |
|---|---|---|
| Un negocio con más de 5% de pedidos con incidencia | Dos semanas seguidas | Conversación con el negocio y plan de mejora |
| Un repartidor con incidencias repetidas | Tres en un mes | Revisión con la persona; formación antes que sanción |
| Tiempo medio por encima del objetivo | Una semana | Revisar turnos, radio y agrupación |
| Valoración media a la baja | Tres semanas | Leer los comentarios y buscar la causa común |
| Aceptación lenta de un negocio | Media superior a 4 minutos | Revisar cómo recibe los avisos |

### Si un negocio no cumple

1. Aviso con datos del tablero.
2. Plan de mejora acordado, con plazo.
3. Si no mejora, suspensión temporal del canal decidida por los miembros según la carta de adhesión.

La suspensión se basa en indicadores de servicio definidos de antemano, iguales para todos. No puede usarse para excluir a un competidor.

## Punto de control

- [ ] Tabla de responsabilidades aceptada por los negocios y por quien reparte.
- [ ] Tabla de compensaciones publicada para los clientes.
- [ ] Registro de incidencias en uso desde el primer pedido.
- [ ] Protocolo de accidente conocido por todos los repartidores.
