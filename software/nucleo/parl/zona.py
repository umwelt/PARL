# SPDX-License-Identifier: AGPL-3.0-or-later
"""Operaciones de zona: datos públicos y estado del servicio."""

from __future__ import annotations

from enum import Enum

from fastapi import Request
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Connection, text

from . import auditoria
from .bd import BaseDeDatos
from .config import Zona


class Estado(str, Enum):
    normal = "normal"
    reducido = "reducido"
    suspendido = "suspendido"


class Motivo(str, Enum):
    lluvia = "lluvia"
    inundacion = "inundacion"
    inseguridad = "inseguridad"
    evento = "evento"
    falta_de_personal = "falta_de_personal"
    falla_tecnica = "falla_tecnica"
    otro = "otro"


class CambioServicio(BaseModel):
    model_config = ConfigDict(extra="forbid")

    estado: Estado
    motivo: Motivo
    nota: str | None = Field(default=None, max_length=500)
    minutos_adicionales: int = Field(default=0, ge=0, le=240)


NORMAL = {"estado": "normal", "motivo": None, "minutos_adicionales": 0}


def estado_del_servicio(conexion: Connection) -> dict:
    """Estado actual: la última fila del historial. Sin historial, servicio normal."""
    fila = conexion.execute(text(
        "SELECT estado, motivo, minutos_adicionales, desde FROM suspension_servicio"
        " ORDER BY id DESC LIMIT 1")).first()
    if fila is None:
        return dict(NORMAL)
    return {"estado": fila.estado, "motivo": fila.motivo,
            "desde": fila.desde.isoformat(), "minutos_adicionales": fila.minutos_adicionales}


def operaciones(zona: Zona, bd: BaseDeDatos) -> dict:
    """Devuelve las operaciones implementadas, por `operationId` del contrato."""

    def obtener_zona(request: Request) -> dict:
        with bd.transaccion(request.state.sesion) as con:
            servicio = estado_del_servicio(con)
        return {
            "nombre": zona.nombre,
            "moneda": zona.moneda,
            "horario": zona.horario,
            "servicio": servicio,
            "operador_del_canal": zona.operador_del_canal,
            "prestador_del_reparto": zona.prestador_del_reparto,
            "enlace_terminos": f"https://{zona.dominio}/terminos",
            "enlace_privacidad": f"https://{zona.dominio}/privacidad",
        }

    def cambiar_estado_servicio(cambio: CambioServicio, request: Request) -> dict:
        sesion = request.state.sesion
        normal = cambio.estado is Estado.normal
        with bd.transaccion(sesion) as con:
            anterior = estado_del_servicio(con)["estado"]
            con.execute(
                text("INSERT INTO suspension_servicio"
                     " (estado, motivo, nota, minutos_adicionales, decidida_por)"
                     " VALUES (:estado, :motivo, :nota, :minutos, :autor)"),
                {"estado": cambio.estado.value,
                 "motivo": None if normal else cambio.motivo.value,
                 "nota": cambio.nota,
                 "minutos": 0 if normal else cambio.minutos_adicionales,
                 "autor": sesion.autor},
            )
            auditoria.anotar(con, sesion, "cambiar_estado_servicio", "zona/servicio",
                             de=anterior, a=cambio.estado.value,
                             motivo=cambio.motivo.value, nota=cambio.nota)
            return estado_del_servicio(con)

    return {
        "obtenerZona": obtener_zona,
        "cambiarEstadoServicio": cambiar_estado_servicio,
    }
