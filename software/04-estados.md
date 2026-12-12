---
resumen: "Ciclo de vida de pedidos, entregas, pagos, turnos y estado del servicio."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 04. Estados

## Pedido

```mermaid
stateDiagram-v2
    [*] --> pendiente_de_pago: tarjeta
    [*] --> pendiente_de_aceptacion: efectivo
    pendiente_de_pago --> pendiente_de_aceptacion: pago confirmado
    pendiente_de_pago --> cancelado: pago fallido o caducado
    pendiente_de_aceptacion --> aceptado: negocio acepta
    pendiente_de_aceptacion --> rechazado: negocio rechaza o no responde
    aceptado --> listo: negocio marca listo
    listo --> en_camino: recogido
    en_camino --> entregado
    en_camino --> no_entregado
    aceptado --> cancelado
    pendiente_de_aceptacion --> cancelado: cliente cancela
```

| Transición | Quién | Efecto |
|---|---|---|
| Pago confirmado | Pasarela (aviso firmado) | El negocio ve el pedido |
| Aceptar | Negocio | Se solicita la entrega. Se fija la hora prometida |
| Rechazar | Negocio, o el sistema a los 5 minutos sin respuesta | Reembolso íntegro automático |
| Marcar listo | Negocio | Empieza a contar la espera del reparto |
| Cancelar antes de aceptar | Cliente | Reembolso íntegro |
| Cancelar después de aceptar | Negocio o despacho, con motivo | Reembolso según la política de `legal/consumidor-datos/02` |
| Entregado | Evento de entrega | Cierra el pedido |
| No entregado | Evento de entrega con motivo | Abre una incidencia |

El plazo de 5 minutos es configurable por zona.

## Entrega

```mermaid
stateDiagram-v2
    [*] --> solicitada
    solicitada --> asignada: despacho o sistema
    asignada --> solicitada: rechazo con motivo
    asignada --> en_el_negocio: llegada
    en_el_negocio --> recogida
    recogida --> entregada: con prueba
    recogida --> no_entregada: con motivo
    solicitada --> cancelada
    asignada --> cancelada
```

| Evento | Quién | Dato obligatorio |
|---|---|---|
| Asignación | Sistema o despacho | Autor. Motivo, si se aparta de la propuesta |
| Rechazo | Reparto | Motivo de la lista cerrada |
| Llegada al negocio | Reparto | Momento |
| Recogida | Reparto | Momento |
| Entregada | Reparto | Prueba de entrega. Efectivo cobrado, si aplica |
| Intento fallido | Reparto | Motivo |
| Interrumpida por riesgo | Reparto o despacho | Motivo. Vuelve a `solicitada` o se cancela |

Tres tiempos se derivan de estos eventos y son los que la operación necesita:

| Tiempo | Cálculo | Para qué |
|---|---|---|
| Espera en el negocio | De la llegada a la recogida | Medir el retraso de cocina, que no se imputa a quien reparte |
| Tiempo de ruta | De la recogida a la entrega | Indicador de servicio agregado, nunca individual |
| Espera sin entrega | Tiempo en turno sin asignación | Cuenta como tiempo de trabajo |

## Pago

```mermaid
stateDiagram-v2
    [*] --> creado
    creado --> confirmado: aviso de la pasarela
    creado --> fallido
    confirmado --> reembolsado_parcial
    confirmado --> reembolsado
    confirmado --> en_disputa: contracargo
    en_disputa --> confirmado
    en_disputa --> reembolsado
```

El estado del pago solo cambia por avisos firmados de la pasarela. Ninguna persona puede marcar un pago como confirmado.

Para el efectivo, el pago se da por confirmado con el evento de entrega y se cierra con la liquidación al negocio.

## Turno

```mermaid
stateDiagram-v2
    [*] --> abierto: revisión diaria completa
    abierto --> en_pausa
    en_pausa --> abierto
    abierto --> cerrado
    en_pausa --> cerrado
```

Condiciones para abrir un turno, comprobadas por el sistema:

1. Alta en la seguridad social registrada.
2. Documentos vigentes: licencia, tarjeta de circulación, póliza.
3. Capacitación inicial completa.
4. Revisión diaria del vehículo y del equipo declarada.
5. No haber alcanzado la jornada máxima.

Si falta alguna, la API devuelve 409 con el motivo. El bloqueo es una condición de seguridad, no una medida disciplinaria, y no se registra como tal.

## Estado del servicio

| Estado | Efecto en el canal | Efecto en el despacho |
|---|---|---|
| Normal | Ninguno | Ninguno |
| Reducido | Añade minutos a las estimaciones y lo avisa antes de pedir | Límite de carga más bajo |
| Suspendido | Solo pedidos para recoger | No se asignan entregas nuevas. Las que están en ruta se terminan o se interrumpen a criterio de quien reparte |
