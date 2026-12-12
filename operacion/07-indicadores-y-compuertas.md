---
resumen: "Indicadores semanales y compuertas A, B y C que deciden el paso de fase."
modulo: operacion
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 07. Indicadores y compuertas

Una compuerta es una condición medible que debe cumplirse antes de pasar de fase. Sirve para que las decisiones caras, sobre todo contratar personal, se tomen con datos.

## Indicadores

### De demanda

| Indicador | Cómo se calcula | Frecuencia |
|---|---|---|
| Pedidos diarios del canal propio | Media de la semana | Semanal |
| Pedidos por negocio | Pedidos del canal entre negocios activos | Semanal |
| Conversión desde apps | Pedidos convertidos entre pedidos de app de la línea base | Semanal |
| Repetición | Clientes con dos o más pedidos entre clientes totales | Mensual |
| Ticket promedio | Ventas entre pedidos | Semanal |

### De servicio

| Indicador | Cómo se calcula | Frecuencia |
|---|---|---|
| Tiempo total de entrega | Desde el pedido hasta la entrega; media y percentil 90 | Semanal |
| Pedidos a tiempo | Entregados dentro de la hora prometida entre el total | Semanal |
| Incidencias | Pedidos con incidencia entre el total | Semanal |
| Valoración | Media de las valoraciones recibidas | Semanal |

### De costo

| Indicador | Cómo se calcula | Frecuencia |
|---|---|---|
| Costo por entrega | Costo total de reparto entre entregas | Semanal |
| Entregas por hora pagada | Entregas entre horas pagadas de reparto (fase 1) | Semanal |
| Lo que paga el negocio por pedido | Costo por entrega, menos envío del cliente, más cobro | Mensual |
| Ahorro frente a la app | Diferencia con la comisión de la línea base | Mensual |

### De trabajo

| Indicador | Cómo se calcula | Frecuencia |
|---|---|---|
| Repartidores con alta en seguridad social | Sobre el total de la flota propia | Mensual, debe ser 100% |
| Horas por persona | Horas pagadas por semana, contra el máximo legal | Semanal |
| Accidentes | Número y gravedad | Mensual |
| Rotación | Bajas entre plantilla media | Trimestral |

Los indicadores de costo y de trabajo se publican para todos los miembros. PARL pide además que cada zona comparta un resumen en el módulo `indicadores`.

## Compuertas

Los valores son los del ensayo para Ciudad de México. Cada zona los sustituye por los de su modelo.

### Compuerta A: de la fase previa a la fase 0

- [ ] Al menos 10 negocios con carta de adhesión.
- [ ] Línea base de todos ellos.
- [ ] Canal de pedidos probado de extremo a extremo.
- [ ] Reparto resuelto: flota externa contratada o repartidores propios de cada negocio.
- [ ] Términos para clientes y aviso de privacidad publicados **(revisar)**.

### Compuerta B: de la fase 0 a la fase 1

Deben cumplirse todas durante ocho semanas seguidas:

- [ ] Media de 150 pedidos diarios o más en el canal propio.
- [ ] La productividad que da el plan de turnos supera el umbral del modelo frente al reparto subcontratado (2.66 en el ensayo).
- [ ] Capital de trabajo disponible para dos meses de operación.
- [ ] Entidad constituida y con registro patronal **(revisar)**.
- [ ] Plan de turnos revisado por un abogado laboral.
- [ ] Mayoría de los miembros a favor.

Si se cumple el volumen pero no la productividad, la opción es el híbrido: pocos repartidores propios y excedente subcontratado.

### Compuerta C: de la fase 1 a la fase 2

- [ ] Tres meses de fase 1 con los estándares de servicio cumplidos.
- [ ] Horas valle con productividad por debajo de 1.5 entregas por hora.
- [ ] Contrato de servicio para comercios no miembros disponible **(revisar)**.
- [ ] Al menos tres comercios interesados.

## Reglas para esperar o parar

| Situación | Decisión |
|---|---|
| Menos de 10 firmas tras 40 visitas | Revisar la zona o la propuesta antes de seguir |
| Conversión por debajo de 10% en la semana 8 | No avanzar. Sumar negocios o abrir a otros comercios |
| Menos de 60 pedidos diarios en la semana 12 | Reunión de miembros para decidir si se continúa |
| Fase 1 con productividad por debajo del umbral frente a la app durante seis semanas | Reducir la flota propia y pasar al híbrido |
| Fondo de reserva por debajo de un mes de nómina | Congelar contrataciones y revisar la tarifa |
| Cualquier repartidor sin alta en seguridad social | Se detiene su actividad ese mismo día |

Parar a tiempo no es un fracaso del proyecto. La fase 0 puede sostenerse de forma indefinida y ya mejora la situación de partida.

## Punto de control

- [ ] Tablero semanal en uso.
- [ ] Compuertas con los valores de la zona, aprobadas por los miembros.
- [ ] Reglas de parada aceptadas por escrito.
