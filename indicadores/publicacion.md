---
resumen: "Qué se publica, qué no se comparte entre negocios y cómo se valida el informe."
modulo: indicadores
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Publicación de indicadores

## Qué se publica y a quién

| Indicador | Negocio, sobre sus datos | Miembros | Público |
|---|---|---|---|
| Sus entregas, tiempos e incidencias | Sí | No | No |
| Entregas totales de la zona | | Sí | Sí |
| Tiempos e incidencias de la zona | | Sí | Sí |
| Costo por entrega y tarifa | | Sí | Sí |
| Entregas por hora pagada | | Sí | Sí |
| Cuentas de la entidad | | Sí | Resumen |
| Personas, alta en seguridad social, sueldo base, horas | | Sí | Sí |
| Accidentes, por gravedad | | Sí | Sí |
| Asaltos | | Sí | Número |
| Ventas o volúmenes por negocio | Solo las propias | No | No |
| Datos de una persona repartidora | Solo la propia persona | No | No |

## Por qué algunos datos no se comparten

**Entre negocios.** Los miembros compiten entre sí. Compartir ventas, volúmenes o clientes de cada uno es un intercambio de información entre competidores, que la ley de competencia trata con severidad. Ver `legal/competencia`.

**Sobre personas.** Los datos individuales de quienes reparten son datos personales. Un accidente publicado con fecha y lugar en una zona pequeña identifica a la persona.

## Reglas de agregación

1. **Mínimo de cinco.** No se publica un dato calculado sobre menos de cinco negocios o cinco personas. Se indica "no disponible por tamaño".
2. **Sin fechas exactas de accidentes.** Se publica el trimestre.
3. **Sin clasificaciones de negocios por ventas.** Las de servicio, solo dentro de la zona y con datos de servicio.
4. **Una zona con menos de cinco repartidores** publica los indicadores de trabajo como totales, sin desgloses.

## Frecuencia y forma

| Qué | Cuándo | Dónde |
|---|---|---|
| Tablero operativo | Cada semana | Reunión de coordinación |
| Informe a miembros | Cada mes | Reunión o envío a todos los miembros |
| Informe público | Cada trimestre, dentro del mes siguiente | En la declaración de conformidad de la zona o en un enlace desde ella |
| Informe anual | Una vez al año | Con la renovación de la declaración |

El informe público usa `plantilla-trimestral.csv`, una fila por trimestre, y se valida con `validar.py` antes de publicarse.

## Honestidad en los datos

- **Se publican también los malos trimestres.** Un informe que solo aparece cuando va bien no sirve.
- **Los cambios de método se anotan.** Si cambia cómo se cuenta algo, se dice y no se comparan series distintas.
- **Los datos faltantes se dejan vacíos**, no se estiman.
- **Un error del validador no se "arregla" cambiando el dato.** Se corrige la situación o se explica en la declaración.

## Quién responde

La coordinación de la zona prepara el informe. El órgano de vigilancia, o quien cumpla esa función, lo revisa antes de publicarlo. La representación de quienes reparten puede añadir un comentario propio.

## Qué hace el proyecto con los informes

El custodio de PARL puede reunir los informes públicos de las zonas en una vista común. No recibe datos que no sean públicos.
