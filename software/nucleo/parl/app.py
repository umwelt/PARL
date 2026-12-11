# SPDX-License-Identifier: AGPL-3.0-or-later
"""Aplicación del núcleo.

Las rutas se registran a partir del contrato. Una operación del contrato que
todavía no tiene implementación responde 501, con los permisos ya aplicados.
El servidor no puede exponer bajo `/api/v1` nada que el contrato no declare.
"""

from __future__ import annotations

from fastapi import Depends, FastAPI, Request
from fastapi.responses import FileResponse

from . import __version__, catalogo, contrato, errores, identidad, zona
from .bd import BaseDeDatos
from .config import Configuracion, cargar


def _pendiente(operacion: contrato.Operacion):
    async def manejador(request: Request):
        return errores.problema(
            501, "no_implementado",
            "Esta operación está en el contrato y todavía no está implementada.",
            {"operacion": operacion.id},
        )

    return manejador


def crear_app(configuracion: Configuracion | None = None) -> FastAPI:
    cfg = configuracion or cargar()
    app = FastAPI(
        title="Núcleo de PARL",
        version=__version__,
        openapi_url=None,  # El contrato es el archivo, no lo que genere el código.
        docs_url=None,
        redoc_url=None,
    )
    errores.registrar(app)

    app.state.configuracion = cfg
    app.state.bd = bd = BaseDeDatos(cfg.bd)

    implementadas = {}
    implementadas.update(zona.operaciones(cfg.zona, bd))
    implementadas.update(catalogo.operaciones(bd))

    declaradas = contrato.operaciones()
    desconocidas = set(implementadas) - {op.id for op in declaradas}
    if desconocidas:
        raise RuntimeError(f"Operaciones implementadas que no están en el contrato: {desconocidas}")

    for op in declaradas:
        app.add_api_route(
            contrato.PREFIJO + op.ruta,
            implementadas.get(op.id) or _pendiente(op),
            methods=[op.metodo],
            name=op.id,
            dependencies=[Depends(identidad.autorizar(op, cfg.secreto_de_sesion))],
        )
    app.state.operaciones_implementadas = frozenset(implementadas)

    @app.get("/salud", include_in_schema=False)
    def salud():
        try:
            with bd.transaccion(identidad.ANONIMA) as con:
                con.exec_driver_sql("SELECT 1")
        except Exception:
            return errores.problema(503, "sin_base_de_datos", "La base de datos no responde.")
        return {"estado": "ok", "version": __version__, "zona": cfg.zona.nombre}

    @app.get("/contrato/openapi.yaml", include_in_schema=False)
    async def ver_contrato():
        return FileResponse(contrato.ruta_del_contrato(), media_type="application/yaml")

    return app
