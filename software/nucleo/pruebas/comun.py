# SPDX-License-Identifier: AGPL-3.0-or-later
"""Utilidades compartidas por las pruebas.

Las pruebas necesitan un servidor PostgreSQL. `PARL_BD_PRUEBAS` es la dirección
de una base de datos de mantenimiento con un usuario que pueda crear bases de
datos, por ejemplo:

    postgresql+psycopg://postgres@127.0.0.1:5432/postgres

Cada ejecución crea una base de datos nueva y la elimina al terminar. Sin esa
variable las pruebas se omiten, salvo que `PARL_EXIGIR_BD=1` (como en la
integración continua), que las hace fallar.
"""

import atexit
import os
import re
import unittest
import uuid

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, make_url, text

from parl import bd as modulo_bd
from parl import config, identidad
from parl.app import crear_app
from parl.identidad import Sesion

SECRETO = "secreto-solo-para-pruebas-0123456789abcdef"
COORDINACION = Sesion("pruebas", "coordinacion")
_URL = None


def url_de_pruebas() -> str:
    """Crea, una vez por ejecución, una base de datos migrada y devuelve su dirección."""
    global _URL
    if _URL:
        return _URL
    mantenimiento = os.environ.get("PARL_BD_PRUEBAS")
    if not mantenimiento:
        if os.environ.get("PARL_EXIGIR_BD") == "1":
            raise RuntimeError("PARL_EXIGIR_BD=1 y falta PARL_BD_PRUEBAS")
        raise unittest.SkipTest("Define PARL_BD_PRUEBAS para ejecutar las pruebas con base de datos")
    nombre = f"parl_prueba_{uuid.uuid4().hex[:12]}"
    motor = create_engine(mantenimiento, isolation_level="AUTOCOMMIT")
    with motor.connect() as con:
        con.execute(text(f'CREATE DATABASE "{nombre}"'))

    def eliminar():
        with motor.connect() as con:
            con.execute(text(f'DROP DATABASE IF EXISTS "{nombre}" WITH (FORCE)'))
        motor.dispose()

    atexit.register(eliminar)
    _URL = make_url(mantenimiento).set(database=nombre).render_as_string(hide_password=False)
    modulo_bd.migrar(_URL)
    return _URL


def nueva_bd() -> modulo_bd.BaseDeDatos:
    return modulo_bd.BaseDeDatos(url_de_pruebas())


def nueva_app():
    return crear_app(config.cargar(secreto=SECRETO, bd=url_de_pruebas()))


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


def vaciar(bd) -> None:
    """Deja el catálogo vacío y el servicio en estado normal."""
    with bd.transaccion(COORDINACION) as con:
        con.execute(text("DELETE FROM negocio"))
        con.execute(text("INSERT INTO suspension_servicio (estado, decidida_por)"
                         " VALUES ('normal', 'pruebas')"))


def entradas_de_auditoria(bd) -> list[dict]:
    from parl import auditoria
    with bd.transaccion(Sesion("pruebas", "vigilancia")) as con:
        return auditoria.leer(con, limite=1000)
