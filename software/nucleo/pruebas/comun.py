# SPDX-License-Identifier: AGPL-3.0-or-later
"""Utilidades compartidas por las pruebas."""

import re
import uuid

from fastapi.testclient import TestClient

from parl import config, identidad
from parl.app import crear_app

SECRETO = "secreto-solo-para-pruebas-0123456789abcdef"


def nueva_app():
    return crear_app(config.cargar(secreto=SECRETO))


def cliente(app=None) -> TestClient:
    return TestClient(app or nueva_app())


def cabecera(papel: str, **vinculos) -> dict:
    campo = identidad.VINCULO_OBLIGATORIO.get(papel)
    if campo and campo not in vinculos:
        vinculos[campo] = str(uuid.uuid4())
    token = identidad.emitir(SECRETO, "persona-de-prueba", papel, **vinculos)
    return {"Authorization": f"Bearer {token}"}


def url(operacion) -> str:
    """Ruta de una operación con valores de ejemplo en sus parámetros."""
    ruta = re.sub(r"\{[^}]+\}", "00000000-0000-4000-8000-000000000000", operacion.ruta)
    return "/api/v1" + ruta
