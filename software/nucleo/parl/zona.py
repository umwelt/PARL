# SPDX-License-Identifier: AGPL-3.0-or-later
"""Operaciones de zona: datos públicos y estado del servicio."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum

from fastapi import Request
from pydantic import BaseModel, ConfigDict, Field

from .auditoria import Auditoria
from .config import Zona
from .identidad import Sesion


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


class EstadoDelServicio:
    """Estado actual del servicio de la zona. En memoria en este hito."""

    def __init__(self) -> None:
        self.estado = Estado.normal
        self.motivo: Motivo | None = None
        self.desde = datetime.now(timezone.utc)
        self.minutos_adicionales = 0

    def cambiar(self, cambio: CambioServicio) -> None:
        self.estado = cambio.estado
        self.motivo = None if cambio.estado is Estado.normal else cambio.motivo
        self.minutos_adicionales = (
            0 if cambio.estado is Estado.normal else cambio.minutos_adicionales
        )
        self.desde = datetime.now(timezone.utc)

    def como_respuesta(self) -> dict:
        return {
            "estado": self.estado.value,
            "motivo": self.motivo.value if self.motivo else None,
            "desde": self.desde.isoformat(),
            "minutos_adicionales": self.minutos_adicionales,
        }


def operaciones(zona: Zona, servicio: EstadoDelServicio, auditoria: Auditoria) -> dict:
    """Devuelve las operaciones implementadas, por `operationId` del contrato."""

    async def obtener_zona() -> dict:
        return {
            "nombre": zona.nombre,
            "moneda": zona.moneda,
            "horario": zona.horario,
            "servicio": servicio.como_respuesta(),
            "operador_del_canal": zona.operador_del_canal,
            "prestador_del_reparto": zona.prestador_del_reparto,
            "enlace_terminos": f"https://{zona.dominio}/terminos",
            "enlace_privacidad": f"https://{zona.dominio}/privacidad",
        }

    async def cambiar_estado_servicio(cambio: CambioServicio, request: Request) -> dict:
        sesion: Sesion = request.state.sesion
        anterior = servicio.estado.value
        servicio.cambiar(cambio)
        auditoria.anotar(
            sesion.autor, "cambiar_estado_servicio", "zona/servicio",
            de=anterior, a=cambio.estado.value, motivo=cambio.motivo.value, nota=cambio.nota,
        )
        return servicio.como_respuesta()

    return {
        "obtenerZona": obtener_zona,
        "cambiarEstadoServicio": cambiar_estado_servicio,
    }
