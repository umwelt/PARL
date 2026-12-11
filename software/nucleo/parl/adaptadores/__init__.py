# SPDX-License-Identifier: AGPL-3.0-or-later
"""Interfaces con servicios externos y sus simuladores.

El núcleo conoce las interfaces de `base`, no a los proveedores. Cada proveedor
real será un módulo más, elegido en la configuración de la zona.
"""

from __future__ import annotations

from ..config import Zona
from . import base, simulados

REGISTRO: dict[str, dict[str, type]] = {
    "pasarela": {"simulada": simulados.PasarelaSimulada},
    "flota_externa": {"simulada": simulados.FlotaSimulada},
    "mensajeria": {"simulada": simulados.MensajeriaSimulada},
}


def crear(tipo: str, zona: Zona):
    """Crea el adaptador que la zona tiene configurado para `tipo`."""
    nombre = zona.adaptadores.get(tipo)
    try:
        return REGISTRO[tipo][nombre]()
    except KeyError:
        disponibles = ", ".join(sorted(REGISTRO.get(tipo, {}))) or "ninguno"
        raise ValueError(
            f"Adaptador '{nombre}' no disponible para '{tipo}'. Disponibles: {disponibles}"
        ) from None


__all__ = ["base", "simulados", "crear", "REGISTRO"]
