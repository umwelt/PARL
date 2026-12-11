# SPDX-License-Identifier: AGPL-3.0-or-later
"""Errores de la API con el formato `Problema` del contrato."""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as HTTPExceptionBase


class ErrorDeAPI(Exception):
    """Error con código estable, para responder con el esquema `Problema`."""

    def __init__(self, estado: int, codigo: str, mensaje: str, detalles: dict | None = None):
        super().__init__(mensaje)
        self.estado = estado
        self.codigo = codigo
        self.mensaje = mensaje
        self.detalles = detalles or {}


def problema(estado: int, codigo: str, mensaje: str, detalles: dict | None = None) -> JSONResponse:
    cuerpo = {"codigo": codigo, "mensaje": mensaje}
    if detalles:
        cuerpo["detalles"] = detalles
    return JSONResponse(status_code=estado, content=cuerpo)


CODIGOS_HTTP = {
    401: ("sin_sesion", "Hace falta una sesión válida."),
    403: ("sin_permiso", "El papel de quien llama no permite esta operación."),
    404: ("no_encontrado", "No existe o no es visible para quien llama."),
    405: ("metodo_no_permitido", "Método no permitido."),
}


def registrar(app: FastAPI) -> None:
    @app.exception_handler(ErrorDeAPI)
    async def _error_de_api(_: Request, exc: ErrorDeAPI):
        return problema(exc.estado, exc.codigo, exc.mensaje, exc.detalles)

    @app.exception_handler(RequestValidationError)
    async def _validacion(_: Request, exc: RequestValidationError):
        campos = [
            {"campo": ".".join(str(p) for p in e["loc"] if p != "body"), "motivo": e["msg"]}
            for e in exc.errors()
        ]
        return problema(422, "datos_no_validos", "Los datos no son válidos.", {"campos": campos})

    @app.exception_handler(HTTPExceptionBase)
    async def _http(_: Request, exc: HTTPExceptionBase):
        codigo, mensaje = CODIGOS_HTTP.get(exc.status_code, ("error", str(exc.detail)))
        return problema(exc.status_code, codigo, mensaje)
