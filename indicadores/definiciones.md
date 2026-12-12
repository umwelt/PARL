---
resumen: "Definición y cálculo de cada indicador del informe trimestral."
modulo: indicadores
tipo: referencia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Definiciones de los indicadores

Cada indicador tiene una definición única. Si una zona calcula algo de otra forma, lo dice.

## Convenciones

- **Periodo:** el trimestre natural, salvo que se indique otro.
- **Entrega:** un pedido entregado al cliente. Un viaje con dos pedidos son dos entregas.
- **Hora pagada de reparto:** hora por la que se paga a una persona repartidora, esté entregando o esperando. No incluye despacho ni administración.
- **Canal propio:** los pedidos que entran por el canal de la zona, por cualquier medio.
- **Importes:** en pesos, sin impuestos, salvo que se indique.

## Demanda

| Indicador | Fórmula | Fuente |
|---|---|---|
| Entregas del periodo | Número de entregas completadas | Sistema de despacho |
| Entregas diarias medias | Entregas del periodo entre días de operación | Sistema de despacho |
| Negocios activos | Negocios con al menos una entrega en el último mes del periodo | Sistema de despacho |
| Entregas por negocio y día | Entregas diarias medias entre negocios activos | Derivado |
| Conversión desde apps | Entregas a clientes que antes pedían por app, entre pedidos de app de la línea base | Tablero semanal y línea base |
| Repetición | Clientes con dos o más entregas en el periodo entre clientes con al menos una | Canal |
| Parte de recogida en tienda | Pedidos para recoger entre pedidos totales del canal | Canal |

## Servicio

| Indicador | Fórmula | Fuente |
|---|---|---|
| Tiempo medio de entrega | Media de los minutos entre la confirmación del pedido y la entrega | Sistema de despacho |
| Tiempo de entrega, percentil 90 | Minutos por debajo de los cuales está 90% de las entregas | Sistema de despacho |
| Entregas a tiempo | Entregas dentro de la hora prometida entre entregas totales | Sistema de despacho |
| Incidencias | Entregas con al menos una incidencia registrada entre entregas totales | Registro de incidencias |
| Cancelaciones | Pedidos cancelados después de aceptados entre pedidos aceptados | Canal |
| Valoración media | Media de las valoraciones recibidas, con el número de valoraciones | Canal |

## Costo

| Indicador | Fórmula | Fuente |
|---|---|---|
| Costo total de reparto | Sueldos y cargas del personal de reparto, vehículos, reparto subcontratado y gastos fijos de la entidad | Contabilidad |
| Costo por entrega | Costo total de reparto entre entregas | Derivado |
| Entregas por hora pagada | Entregas hechas por personal propio entre horas pagadas de reparto | Despacho y nómina |
| Tarifa por entrega | Lo que la entidad cobra por una entrega tipo, antes de restar el envío del cliente | Acuerdo de asamblea |
| Lo que paga el negocio | Costo por entrega, menos el envío pagado por el cliente, más el costo de cobro | Derivado |
| Ahorro frente a la app | Comisión media de la línea base sobre el ticket medio, menos lo que paga el negocio | Derivado |
| Parte subcontratada | Entregas hechas por una flota externa entre entregas totales | Sistema de despacho |

El costo por entrega y las entregas por hora pagada son los dos indicadores que deciden las compuertas.

## Trabajo

| Indicador | Fórmula | Fuente |
|---|---|---|
| Personas que reparten | Personas con relación laboral o societaria vigente al cierre del periodo | Nómina |
| Con alta en la seguridad social | Personas de la fila anterior con alta vigente | Nómina. Debe ser igual a la fila anterior |
| Sueldo base de tiempo completo | Sueldo fijo mensual de una persona a jornada completa, sin incentivos | Nómina |
| Relación con el salario mínimo | Sueldo base entre salario mínimo mensual vigente | Derivado. Debe ser al menos 1 |
| Horas semanales medias | Horas pagadas del periodo entre personas y semanas | Nómina |
| Horas semanales máximas | La semana más larga de cualquier persona | Nómina. No debe superar la jornada legal |
| Parte de la plantilla a jornada reducida | Personas a jornada reducida entre el total | Nómina |
| Rotación | Bajas del periodo entre plantilla media | Nómina |
| Mujeres en la plantilla de reparto | Mujeres entre el total | Nómina, con consentimiento |

## Seguridad

| Indicador | Fórmula | Fuente |
|---|---|---|
| Accidentes sin incapacidad | Número en el periodo | Reportes de incidente |
| Accidentes con incapacidad | Número en el periodo | Reportes de incidente |
| Accidentes graves | Con hospitalización o secuelas | Reportes de incidente |
| Fallecimientos | Número en el periodo | Reportes de incidente |
| Accidentes por cada 100,000 entregas | Suma de los tres primeros, por 100,000, entre entregas con personal propio | Derivado |
| Días de incapacidad | Suma del periodo | Nómina |
| Asaltos y robos | Número en el periodo | Reportes de incidente |
| Casi accidentes reportados | Número en el periodo | Reportes de incidente. Un número alto es buena señal: se reporta |

La tasa por 100,000 entregas permite comparar zonas de distinto tamaño. Con pocos accidentes y pocas entregas, la tasa varía mucho de un trimestre a otro: hay que leerla junto con los números absolutos.

## Gobierno

| Indicador | Definición | Fuente |
|---|---|---|
| Fase | 0, 1 o 2 | Declaración |
| Forma jurídica | La de la entidad | Declaración |
| Miembros con voto | Número | Libro de socios |
| Asambleas celebradas | Número en el periodo | Actas |
| Cuentas presentadas a los miembros | Meses del periodo en que se entregaron | Actas |
| Reserva | Importe del fondo al cierre, y meses de gasto que cubre | Contabilidad |

## Lo que no se mide

- **Entregas por persona.** No se publican clasificaciones individuales.
- **Velocidad de trayecto.** Medirla invita a premiarla.
- **Ventas de cada negocio.** Son de cada negocio y no se comparten.
