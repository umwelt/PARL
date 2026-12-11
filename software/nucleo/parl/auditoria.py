# SPDX-License-Identifier: AGPL-3.0-or-later
"""Registro de auditoría: quién hizo qué y cuándo.

En este hito el registro vive en memoria. La interfaz es la que usará la versión
con base de datos, donde quien administra el sistema no podrá borrar entradas.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(frozen=True)
class Entrada:
    momento: datetime
    autor: str
    accion: str
    recurso: str
    detalles: dict = field(default_factory=dict)


class Auditoria:
    def __init__(self) -> None:
        self._entradas: list[Entrada] = []

    def anotar(self, autor: str, accion: str, recurso: str, **detalles) -> Entrada:
        entrada = Entrada(datetime.now(timezone.utc), autor, accion, recurso, detalles)
        self._entradas.append(entrada)
        return entrada

    def entradas(self) -> tuple[Entrada, ...]:
        return tuple(self._entradas)
