---
resumen: "Qué mide una zona, cómo lo calcula y cómo publica su informe trimestral."
modulo: indicadores
tipo: indice
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Módulo `indicadores`

Qué mide una zona, cómo lo calcula y cómo lo publica. La carta de principios exige transparencia; este módulo la hace comparable entre zonas.

> **Estado:** primera versión. Ninguna zona publica todavía. Las definiciones pueden cambiar cuando haya datos reales.

## Para qué sirven

1. **Para decidir.** Las compuertas de la guía de operación se evalúan con estos números.
2. **Para rendir cuentas.** Los miembros, quienes reparten y el público pueden comprobar si la zona cumple lo que declara.
3. **Para aprender.** Con las mismas definiciones, lo que funciona en una zona se puede comparar con otra.

## Contenido

| Archivo | Qué es |
|---|---|
| [`definiciones.md`](definiciones.md) | Cada indicador, con su fórmula y su fuente de datos |
| [`publicacion.md`](publicacion.md) | Qué se publica, cada cuánto, y qué se reserva |
| [`plantilla-trimestral.csv`](plantilla-trimestral.csv) | Formato del informe trimestral de una zona |
| [`validar.py`](validar.py) | Comprueba un informe y calcula los indicadores derivados |
| [`pruebas/`](pruebas/) | Pruebas del validador |

## Uso

```bash
# Validar un informe y ver los indicadores derivados
python3 indicadores/validar.py indicadores/plantilla-trimestral.csv

# Pruebas
python3 -m unittest discover -s indicadores/pruebas -v
```

El validador distingue dos niveles:

- **Error:** el informe incumple un punto de la carta que no admite plazo, o los datos son incoherentes. Por ejemplo, repartidores sin alta en la seguridad social.
- **Aviso:** algo que conviene revisar. Por ejemplo, una productividad baja.

## Tres niveles de indicadores

| Nivel | Quién lo ve | Frecuencia |
|---|---|---|
| Operativos | La coordinación y cada negocio, sobre sus propios datos | Semanal |
| De miembros | Todos los miembros de la zona | Mensual |
| Públicos | Cualquiera | Trimestral |

Los indicadores públicos son los mínimos de `gobernanza/CONFORMIDAD.md`.
