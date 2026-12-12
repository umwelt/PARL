---
resumen: "Cómo planificar turnos para cubrir los picos de comida y cena sin pagar horas vacías."
modulo: operacion
tipo: guia
fases: [1, 2]
estado: borrador
revision_profesional: false
---
# 04. Turnos y cobertura de picos

Este capítulo aplica a la fase 1, cuando la entidad ya emplea repartidores. El objetivo es cubrir los picos sin pagar horas vacías.

## El problema

La demanda de comida a domicilio se concentra en dos picos. En el ensayo, 80% de los pedidos cae en seis horas (comida y cena) y el 20% restante se reparte en el resto del horario. Un turno continuo de ocho horas atraviesa siempre una parte vacía.

La productividad media del día decide el costo. En el ensayo:

| Productividad (entregas por hora pagada) | Resultado |
|---|---|
| Menos de 1.95 | La flota propia cuesta más que la comisión de la app |
| De 1.95 a 2.66 | Mejor que la app, peor que el reparto subcontratado |
| Más de 2.66 | La flota propia es la opción más barata |

## Cómo armar el plan

### Paso 1. Medir la curva real

Con los datos de la fase 0, cuenta los pedidos por hora de cada día de la semana durante al menos cuatro semanas. No uses la media: usa un día alto típico (por ejemplo, el tercero más alto de cada cuatro semanas) para dimensionar los picos.

### Paso 2. Calcular repartidores por franja

```
repartidores_necesarios = pedidos_por_hora_de_la_franja / entregas_por_hora_sostenibles
```

Usa 2.5 como productividad sostenible en pico sin agrupar y hasta 3 con agrupación. Redondea hacia arriba.

### Paso 3. Combinar tipos de turno

| Tipo | Uso | Ventaja | Límite |
|---|---|---|---|
| Tiempo completo | Base estable que cubre todo el día | Conoce la zona, da continuidad | Horas vacías en el valle |
| Medio turno de comida | Refuerzo del pico de mediodía | Solo se paga el pico | Hay que encontrar a quien le convenga ese horario |
| Medio turno de cena | Refuerzo del pico nocturno | Igual | Igual |
| Fin de semana | Días de mayor demanda | Ajusta la semana | Coordinación |

El plan del ensayo para 168 pedidos diarios:

| Franja | Pedidos por hora | Tiempo completo | Medio turno | En turno | Entregas por repartidor y hora |
|---|---|---|---|---|---|
| Comida | 25.2 | 4 | 6 | 10 | 2.52 |
| Valle | 8.4 | 4 | 0 | 4 | 2.10 |
| Cena | 19.6 | 4 | 4 | 8 | 2.45 |

Son 72 horas pagadas y 2.33 entregas por hora: por debajo del umbral frente al subcontratado. Para superarlo hay tres palancas.

### Paso 4. Subir la productividad

1. **Agrupar pedidos.** Un repartidor sale con dos pedidos de negocios cercanos hacia destinos cercanos. Regla práctica: solo si el segundo pedido añade menos de cinco minutos al primero.
2. **Acortar el radio.** Pasar de 2.5 a 2 km reduce cada trayecto. Los pedidos más lejanos pueden ir por flota externa.
3. **Vender el valle.** Entregas para farmacias, tiendas y otros comercios entre las 16:00 y las 19:00. Es la fase 2 y es lo que más mejora la media.
4. **Subcontratar el excedente.** Dimensionar la flota propia por debajo del pico y enviar el resto a una flota externa.

## Reglas laborales que condicionan el plan

Todo este apartado debe confirmarse con un abogado laboral **(revisar)**.

- **Jornada.** En 2027 la jornada semanal máxima baja a 46 horas. El plan debe caber ahí sin horas extra habituales.
- **Descanso semanal.** Al menos un día de descanso por cada seis trabajados.
- **Domingos y festivos.** Tienen primas y pagos adicionales. Hay que presupuestarlos.
- **Medio turno.** La jornada reducida se paga de forma proporcional y lleva seguridad social. No es un esquema por pieza.
- **Turno partido.** Un turno de comida y otro de cena con una pausa larga en medio tiene reglas propias sobre si la pausa cuenta como tiempo de trabajo.
- **Pago por entrega.** Un incentivo por productividad se puede sumar al sueldo, pero no sustituirlo, y no debe empujar a conducir de forma peligrosa.
- **Régimen de plataformas digitales.** Si la asignación de pedidos se hace por aplicación, hay que confirmar qué formalidades de ese capítulo de la ley aplican además del contrato ordinario.

## Días atípicos

| Situación | Qué hacer |
|---|---|
| Lluvia | La demanda sube y la velocidad baja. Tener personal de guardia localizable y un tope de pedidos por hora que el canal muestre como tiempo de espera mayor |
| Quincena y fin de semana | Reforzar con turnos de fin de semana |
| Partido o evento | Reforzar cena y avisar a los negocios |
| Ausencia de repartidores | Lista de sustitutos y desvío del excedente a flota externa |
| Caída de la demanda | No se acortan turnos ya pactados. Se ajusta el plan de la semana siguiente |

## Punto de control

- [ ] Curva de pedidos por hora medida con cuatro semanas de datos.
- [ ] Plan de turnos que cubre el día alto típico.
- [ ] Productividad esperada del plan por encima del umbral del modelo.
- [ ] Plan revisado por un abogado laboral.
- [ ] Acuerdo con una flota externa para el excedente.
