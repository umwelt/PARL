# SPDX-License-Identifier: AGPL-3.0-or-later
"""Registro de auditoría: quién hizo qué y cuándo.

Las entradas se escriben en la misma transacción que el cambio que registran:
o quedan las dos cosas o ninguna. La tabla no admite cambios ni borrados.
"""

from __future__ import annotations

import json

from sqlalchemy import Connection, text

from .identidad import Sesion


def anotar(conexion: Connection, sesion: Sesion, accion: str, recurso: str, **detalles) -> None:
    conexion.execute(
        text("INSERT INTO auditoria (autor, accion, recurso, detalles)"
             " VALUES (:autor, :accion, :recurso, cast(:detalles AS jsonb))"),
        {"autor": sesion.autor, "accion": accion, "recurso": recurso,
         "detalles": json.dumps(detalles, ensure_ascii=False)},
    )


def leer(conexion: Connection, limite: int = 100) -> list[dict]:
    """Devuelve las últimas entradas. Solo las ven vigilancia y coordinación."""
    filas = conexion.execute(
        text("SELECT momento, autor, accion, recurso, detalles FROM auditoria"
             " ORDER BY id DESC LIMIT :limite"), {"limite": limite})
    return [dict(f._mapping) for f in filas]
