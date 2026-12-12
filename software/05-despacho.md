---
resumen: "Reglas de asignación y agrupación de entregas y lo que ve cada quien."
modulo: software
tipo: especificacion
fases: [1, 2]
estado: borrador
revision_profesional: false
---
# 05. Despacho

Cómo se asignan las entregas. Este documento convierte en reglas de software la política de `legal/laboral/plantillas/politica-de-asignacion.md` y el capítulo `seguridad/04-operacion-segura.md`.

## Principio

El sistema propone y registra. Una persona del despacho puede cambiar cualquier propuesta, y el cambio queda a su nombre. La asignación no es una herramienta de premio ni de castigo.

## Datos que usa la asignación

| Usa | No usa |
|---|---|
| Ubicación de las personas en turno | Historial de rechazos |
| Entregas que ya lleva cada persona | Velocidad histórica de la persona |
| Hora en que estará listo el pedido | Reclamaciones recibidas |
| Distancia y ruta | Antigüedad, edad, sexo o cualquier dato personal |
| Tipo de vehículo | Propinas recibidas |
| Tiempo desde la última pausa | Afiliación sindical o cualquier otra condición |
| Efectivo que lleva | |

La columna de la derecha no es una preferencia. Esos datos no están disponibles para el módulo de asignación.

## Regla de asignación, versión 1

Una regla sencilla, explicable en una frase a quien reparte:

> La entrega se propone a la persona en turno que puede llegar antes al negocio cuando el pedido esté listo, sin pasar sus límites.

Pasos:

1. Descartar a quien está en pausa, ha alcanzado el límite de carga, el tope de efectivo o el fin de su jornada.
2. Descartar a quien lleva una entrega cuyo destino quedaría retrasado más de lo permitido.
3. Entre el resto, elegir a quien llegaría al negocio más cerca de la hora en que el pedido estará listo.
4. En caso de empate, a quien lleva más tiempo sin entrega.

No se optimiza de forma global en la primera versión. Con seis personas en turno, una regla clara vale más que un algoritmo que nadie pueda explicar.

## Agrupación

Dos o más entregas pueden ir en un mismo viaje si se cumplen todas las condiciones:

| Condición | Valor inicial | Configurable |
|---|---|---|
| Entregas por viaje | Máximo 2 | Sí |
| Retraso añadido a la primera entrega | Menos de 5 minutos | Sí |
| Orígenes | A menos de 400 metros entre sí | Sí |
| Destinos | En la misma dirección de salida | Sí |
| Tiempo total del pedido | Dentro del prometido | No |

Los dos primeros valores son los de la política de asignación (regla 1.5). Cambiarlos en la configuración exige cambiar antes la política y comunicarla.

La agrupación es lo que acerca la productividad al umbral de 2.66 entregas por hora pagada, la variable de la que depende el modelo económico. Si los datos de una zona muestran que estos límites impiden alcanzarlo, la decisión de ampliarlos corresponde a la entidad, con el módulo de seguridad delante.

## Límites

| Límite | Valor inicial | Qué pasa al alcanzarlo |
|---|---|---|
| Entregas simultáneas | 2 | No se asigna más |
| Tiempo continuo sin pausa | Según la política de la zona | El sistema propone pausa y deja de asignar |
| Jornada | La del contrato | No se asigna nada que termine después |
| Efectivo en mano | Tope de la zona | Solo entregas ya pagadas hasta liquidar |
| Distancia de una entrega | Límite de la zona | Se ofrece a la flota externa o no se acepta el pedido |

## Rechazo

Quien reparte puede rechazar una entrega con un motivo de la lista: seguridad, clima, avería, límite de carga, fin de turno u otro.

- La entrega vuelve a `solicitada` y se propone a otra persona.
- El rechazo se registra para mejorar la operación, y el módulo de asignación no puede leerlo.
- No hay tasa de aceptación individual en ninguna pantalla.

## Desbordamiento a la flota externa

Cuando nadie de la flota propia puede tomar una entrega dentro del tiempo prometido:

1. El sistema lo propone al despacho, con el costo de la flota externa.
2. El despacho decide: enviar a la flota externa, esperar o avisar al cliente.
3. La zona puede configurar que el paso 2 sea automático en horas pico.

En fase 0 todo el reparto va a la flota externa y este módulo solo hace el paso 3.

## Estimación de tiempos

El tiempo que se promete al cliente se calcula con holgura y no se muestra a quien reparte como cuenta atrás.

| Componente | Origen |
|---|---|
| Preparación | Declarada por el negocio y corregida con su historial |
| Llegada al negocio | Ruta estimada |
| Ruta al cliente | Ruta estimada, con margen |
| Margen por estado del servicio | Minutos adicionales del estado `reducido` |

Se promete una franja, no un minuto exacto. Es preferible prometer 40 a 50 minutos y cumplir que prometer 30 y presionar.

## Avisos a quien reparte

La aplicación no envía avisos ni pide interacción mientras la persona está en movimiento. Una asignación nueva o un mensaje del despacho esperan a que se detenga. La única excepción es la suspensión del servicio por riesgo.

## Lo que ve cada quien

| Pantalla | Muestra | No muestra |
|---|---|---|
| Reparto | Negocio, destino, orden de las entregas, contacto enmascarado, importe a cobrar | Cuenta atrás, comparación con otras personas, puntuación |
| Despacho | Mapa, cola, estado de cada entrega, esperas en negocio, alertas de retraso | Clasificación de personas |
| Negocio | Estado de sus pedidos, llegada estimada de quien recoge | Quién más está repartiendo, pedidos de otros |
| Cliente | Estado, franja prometida, posición en camino, nombre de pila | Teléfono personal de quien reparte |

## Transparencia

- La regla de asignación vigente se publica en la zona en lenguaje llano.
- Un cambio de regla es un cambio de configuración registrado, con fecha y autor.
- Cualquier persona que reparte puede pedir la explicación de una asignación concreta: el sistema guarda qué alternativas había y por qué se eligió una.

## Evolución

Mejoras posibles, en orden, y solo si los datos de la zona las justifican:

1. Aprender los tiempos reales de preparación por negocio y por hora.
2. Proponer turnos a partir de la demanda histórica.
3. Optimizar varios viajes a la vez.

Ninguna mejora puede introducir los datos de la columna "No usa".
