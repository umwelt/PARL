# SPDX-License-Identifier: AGPL-3.0-or-later
"""Catálogo: negocios y productos. Lectura pública."""

from __future__ import annotations

import uuid

from fastapi import Request
from sqlalchemy import text

from .bd import BaseDeDatos
from .errores import ErrorDeAPI


def _negocio(fila) -> dict:
    direccion = {"texto": fila.direccion}
    if fila.referencias:
        direccion["referencias"] = fila.referencias
    if fila.lat is not None and fila.lon is not None:
        direccion["punto"] = {"lat": fila.lat, "lon": fila.lon}
    return {
        "id": str(fila.id),
        "nombre_comercial": fila.nombre_comercial,
        "titular": fila.titular,
        "direccion": direccion,
        "abierto": fila.abierto,
        "minutos_de_preparacion": fila.minutos_de_preparacion,
    }


def _producto(fila) -> dict:
    producto = {
        "id": str(fila.id),
        "nombre": fila.nombre,
        "precio": fila.precio,
        "disponible": fila.disponible,
        "alergenos": list(fila.alergenos),
        "es_alcohol": fila.es_alcohol,
    }
    if fila.descripcion:
        producto["descripcion"] = fila.descripcion
    return producto


def operaciones(bd: BaseDeDatos) -> dict:
    def listar_negocios(request: Request) -> list[dict]:
        with bd.transaccion(request.state.sesion) as con:
            filas = con.execute(text(
                "SELECT id, nombre_comercial, titular, direccion, referencias, lat, lon,"
                " abierto, minutos_de_preparacion FROM negocio WHERE activo"
                " ORDER BY nombre_comercial"))
            return [_negocio(f) for f in filas]

    def listar_productos(negocioId: str, request: Request) -> list[dict]:
        try:
            negocio_id = uuid.UUID(negocioId)
        except ValueError:
            raise ErrorDeAPI(404, "no_encontrado",
                             "No existe o no es visible para quien llama.") from None
        with bd.transaccion(request.state.sesion) as con:
            existe = con.execute(text("SELECT 1 FROM negocio WHERE id = :id AND activo"),
                                 {"id": negocio_id}).first()
            if not existe:
                raise ErrorDeAPI(404, "no_encontrado",
                                 "No existe o no es visible para quien llama.")
            filas = con.execute(text(
                "SELECT id, nombre, descripcion, precio, disponible, alergenos, es_alcohol"
                " FROM producto WHERE negocio_id = :id ORDER BY orden, nombre"),
                {"id": negocio_id})
            return [_producto(f) for f in filas]

    return {"listarNegocios": listar_negocios, "listarProductos": listar_productos}
