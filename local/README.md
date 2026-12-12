---
resumen: "Qué cambia de una ciudad a otra y cómo se documenta una localidad nueva."
modulo: local
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Módulo `local`

Lo que cambia de un lugar a otro. PARL separa lo general, que vive en los demás módulos, de lo que depende del estado o del municipio, que vive aquí.

## Localidades

| Localidad | Estado | Última revisión |
|---|---|---|
| [Ciudad de México](cdmx/) | Primera versión, con datos de 2026 y 2027 | 11 de diciembre de 2026 |

## Qué cambia entre localidades

| Tema | Por qué cambia | Módulo general relacionado |
|---|---|---|
| Salario mínimo | Hay una zona general y una de la frontera norte | `modelo`, `legal/laboral` |
| Impuesto sobre nóminas | Lo fija cada entidad federativa | `modelo`, `legal/fiscal-pagos` |
| Reglamento de tránsito | Licencias, casco, seguro, reglas para motos y bicicletas | `seguridad` |
| Regulación del reparto | Algunas ciudades regulan o preparan reglas específicas | `seguridad`, `legal/laboral` |
| Licencias y avisos de funcionamiento | Municipales o de alcaldía | `legal/societario` |
| Venta y entrega de alcohol | Horarios y permisos locales | `legal/consumidor-datos` |
| Asociaciones civiles y cooperativas | Códigos civiles y registros locales | `legal/societario` |
| Mercado | Ticket, densidad, flotas externas disponibles, comisiones | `modelo`, `operacion` |
| Clima | Temporada de lluvias, calor | `seguridad`, `operacion` |

## Cómo añadir una localidad

1. Copia `PLANTILLA.md` a una carpeta nueva con el nombre de la localidad, en minúsculas y sin acentos: `local/guadalajara/README.md`.
2. Complétala. Cada valor lleva su fuente oficial y la fecha en que se consultó.
3. Si hay una regulación local del reparto, descríbela en un archivo aparte.
4. Crea el archivo de supuestos de la zona en `modelo/supuestos/` con esos valores.
5. Abre una solicitud de incorporación. Los datos locales son un cambio ordinario; las interpretaciones legales, uno sensible.

## Reglas

- **Fuente y fecha en cada dato.** Un valor sin fuente se marca como supuesto.
- **Los valores caducan.** Salario mínimo e impuestos cambian cada año. La ficha indica cuándo toca revisarla.
- **Lo local no contradice la carta.** Si una práctica local es menos exigente que la carta de principios, prevalece la carta.
