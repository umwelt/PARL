---
resumen: "Modelo de costos por pedido: cómo usarlo, qué supuestos tiene y cómo leer los umbrales de viabilidad."
modulo: modelo
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Módulo `modelo`: modelo económico de PARL

Este módulo responde una pregunta: **¿cuánto le cuesta a un negocio cada pedido entregado, según cómo se organice el reparto?** Compara cuatro opciones:

1. Vender por una app que cobra comisión.
2. Una entidad local de reparto con flota propia y repartidores empleados.
3. Canal propio con reparto subcontratado, pagado por entrega.
4. Híbrido: repartidores propios de tiempo completo y el excedente de los picos subcontratado.

También calcula los umbrales a partir de los cuales conviene pasar de una fase a otra, y cuánto capital necesita la entidad para arrancar.

> **Estado:** primera versión, con supuestos para una zona piloto genérica de Ciudad de México en 2027. Los valores marcados como SUPUESTO no son datos de campo.

## Contenido

| Archivo | Qué es |
|---|---|
| `parl_modelo.py` | La calculadora. Solo usa la biblioteca estándar de Python 3.11 o posterior |
| `supuestos/cdmx-2027.toml` | Supuestos de la zona piloto de Ciudad de México |
| `supuestos/PLANTILLA.toml` | Plantilla para otra zona |
| `resultados/cdmx-2027.md` | Informe generado a partir de los supuestos |
| `pruebas/test_modelo.py` | Pruebas automáticas |
| `FUENTES.md` | Origen y fecha de cada dato |

## Uso

Desde la raíz del repositorio:

```bash
# Informe en Markdown
python3 modelo/parl_modelo.py modelo/supuestos/cdmx-2027.toml

# Guardar el informe
python3 modelo/parl_modelo.py modelo/supuestos/cdmx-2027.toml > modelo/resultados/cdmx-2027.md

# Resultados en JSON, para otros programas
python3 modelo/parl_modelo.py modelo/supuestos/cdmx-2027.toml --json

# Pruebas
python3 -m unittest discover -s modelo/pruebas -v
```

### Adaptarlo a otra zona

1. Copia `supuestos/PLANTILLA.toml` con el nombre de tu zona y año, por ejemplo `supuestos/oaxaca-2027.toml`.
2. Sustituye cada valor. Empieza por los que más mueven el resultado: pedidos por negocio, ticket, sueldo, tarifa del reparto subcontratado.
3. Revisa los valores que cambian por estado: impuesto sobre nóminas y salario mínimo (la frontera norte tiene uno distinto).
4. Genera el informe y guárdalo en `resultados/`.
5. Anota en `FUENTES.md` de dónde sale cada dato.

## Cómo calcula

### Demanda

El canal propio recibe dos tipos de pedidos:

- **Directos agrupados:** los que cada negocio ya recibe por teléfono o WhatsApp. Existen desde el primer día.
- **Convertidos:** clientes de apps que pasan al canal propio. Crecen de forma lineal hasta la conversión final.

```
pedidos_día = negocios × directos_por_negocio
            + negocios × pedidos_app_por_negocio × conversión_final × (semana / semana_final)
```

### Costo de la flota propia

```
factor_carga        = 1 + seguridad_social + impuesto_nóminas + aguinaldo_y_prima + riesgo_adicional
costo_hora          = (sueldo × factor_carga + costo_vehículo) / horas_pagadas_mes
horas_pagadas_día   = tiempo_completo × horas_turno + (medio_turno_comida + medio_turno_cena) × horas_medio_turno
costo_por_entrega   = (horas_pagadas_día × costo_hora + gastos_fijos_mes / días_mes) / pedidos_día
entregas_por_hora   = pedidos_día / horas_pagadas_día
```

### Lo que paga el negocio

El cliente paga un envío, que reduce el costo del negocio. El cobro con tarjeta lo aumenta.

```
paga_negocio = costo_por_entrega − envío_cliente + comisión_tarjeta
paga_con_app = ticket_promedio × comisión_app
```

### Umbrales

La productividad (entregas por hora pagada) es la variable que decide. El modelo despeja:

```
entregas_hora_para_igualar(objetivo) = costo_hora / (objetivo + envío_cliente − comisión_tarjeta − fijos_por_pedido)
pedidos_día_para_igualar(objetivo, r) = gastos_fijos_mes / (días_mes × (objetivo + envío_cliente − comisión_tarjeta − costo_hora / r))
```

Si el denominador es cero o negativo, el umbral no se alcanza con ningún volumen.

### Escenario híbrido

Los repartidores de tiempo completo atienden cada franja hasta su capacidad (`entregas_hora_maximas`). Lo que excede se subcontrata. La flota propia nunca entrega más de lo que permiten sus horas pagadas a ese tope.

### Finanzas de la entidad

```
tarifa_por_entrega = costo_por_entrega × (1 + reserva)
tarifa_al_negocio  = tarifa_por_entrega − envío_cliente
necesidad_arranque = constitución + equipo × personas + software + meses_capital_trabajo × costo_mensual
brecha             = necesidad_arranque − negocios × aportación_por_negocio
```

## Resultados de la zona piloto

El informe completo está en `resultados/cdmx-2027.md`. Lo esencial:

| Opción | Lo que paga el negocio por pedido (MXN) |
|---|---|
| App con comisión de 20% | 50.00 |
| Flota propia, con 168 pedidos diarios y 2.33 entregas por hora | 40.67 |
| Híbrido | 35.71 |
| Reparto subcontratado a 49 por entrega | 35.00 |

### Lectura

- **La flota propia le gana a la app** desde 1.95 entregas por hora pagada.
- **Para ganarle al subcontratado necesita 2.66**, y el plan de turnos del ensayo llega a 2.33. Por eso la fase 0 (canal propio con reparto subcontratado) es el punto de partida.
- **El híbrido no mejora al subcontratado** con estos supuestos: queda a 0.71 por pedido.
- **La tarifa subcontratada es el dato más frágil.** Es de 2023. Si hoy fuera 59, la flota propia la igualaría con 2.14 entregas por hora y sería la mejor opción.
- **El capital de arranque es el obstáculo real de la fase 1.** La entidad necesita cerca de 686,000 para empezar, y las aportaciones de 12 negocios a 5,000 cubren 60,000. La brecha, unos 626,000, es sobre todo capital de trabajo: dos meses de nómina antes de cobrar con regularidad.

### Reglas de decisión que se derivan

| Situación de la zona | Decisión |
|---|---|
| Menos de 100 pedidos diarios en el canal propio | Seguir en fase 0 |
| Más de 150 pedidos diarios y productividad alcanzable por encima del umbral frente al subcontratado | Evaluar la fase 1 |
| La cotización vigente del subcontratado sube | Recalcular: el umbral baja y la fase 1 se adelanta |
| No hay financiación para el capital de trabajo | Seguir en fase 0 o empezar con el híbrido |

## Limitaciones

- **No programa descansos.** Las franjas suman más horas que un turno; el plan de turnos real se arma en el módulo `operacion`.
- **La rampa es lineal.** La adopción real suele ser irregular.
- **Demanda uniforme entre días.** No distingue fines de semana, quincenas ni lluvia.
- **Un solo sueldo.** No modela antigüedad, incentivos ni rotación.
- **Mismo costo por hora para medio turno y tiempo completo.** En la práctica el vehículo y la cuota fija de seguridad social pesan más en el medio turno.
- **Sin IVA.** Los importes van sin IVA; el negocio suele poder acreditarlo.
- **Tarifa subcontratada fija.** Las flotas externas aplican precios dinámicos en picos y con lluvia.
- **Sin efectivo.** No modela el costo de manejar pagos en efectivo ni las mermas.
- **Sin ingresos de terceros.** La fase 2 (vender entregas a otros comercios en horas valle) no está modelada todavía.

## Pendientes

- Sustituir los supuestos de demanda por datos de una zona concreta.
- Cotización vigente de al menos dos flotas externas.
- Desglose exacto de cuotas patronales con la clase de riesgo que corresponda a la actividad.
- Modelar la fase 2 y los incentivos por productividad.

## Aviso

Este modelo es una herramienta de análisis. No es asesoría financiera, fiscal ni laboral.
