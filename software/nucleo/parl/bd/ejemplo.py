# SPDX-License-Identifier: AGPL-3.0-or-later
"""Datos de ejemplo para desarrollo y demostraciones.

Los negocios son inventados. No usar en una zona real.

    PARL_BD=... python3 -m parl.bd.ejemplo
"""

from __future__ import annotations

import os

from sqlalchemy import text

from ..identidad import Sesion
from . import BaseDeDatos

SESION = Sesion(sujeto="datos-de-ejemplo", papel="coordinacion")

NEGOCIOS = [
    {
        "nombre_comercial": "Fonda de Ejemplo",
        "titular": "Fonda de Ejemplo, S.A. de C.V.",
        "direccion": "Calle Inventada 12, Colonia Ejemplo",
        "referencias": "Entre Primera y Segunda",
        "lat": 19.4195, "lon": -99.1620,
        "productos": [
            ("Sopa de tortilla", "Con aguacate, queso y chile pasilla", 8500, ["lácteos"], False),
            ("Enchiladas verdes", "Tres piezas con pollo", 13500, ["lácteos"], False),
            ("Agua de jamaica", "Medio litro", 3500, [], False),
        ],
    },
    {
        "nombre_comercial": "Taquería de Ejemplo",
        "titular": "Persona Física de Ejemplo",
        "direccion": "Avenida Inventada 345, Colonia Ejemplo",
        "referencias": None,
        "lat": 19.4170, "lon": -99.1655,
        "productos": [
            ("Orden de pastor", "Cinco tacos con piña", 9500, [], False),
            ("Gringa", "Tortilla de harina con queso y pastor", 7500, ["gluten", "lácteos"], False),
            ("Cerveza", "Botella de 355 ml", 4500, ["gluten"], True),
        ],
    },
]


def sembrar(bd: BaseDeDatos) -> list[str]:
    """Inserta los negocios de ejemplo y devuelve sus identificadores."""
    ids = []
    with bd.transaccion(SESION) as con:
        if con.execute(text("SELECT 1 FROM negocio LIMIT 1")).first():
            raise RuntimeError("Ya hay negocios. Los datos de ejemplo solo se cargan en vacío.")
        for n in NEGOCIOS:
            negocio_id = con.execute(
                text("INSERT INTO negocio (nombre_comercial, titular, direccion, referencias,"
                     " lat, lon, abierto) VALUES (:nombre_comercial, :titular, :direccion,"
                     " :referencias, :lat, :lon, true) RETURNING id"),
                {k: v for k, v in n.items() if k != "productos"}).scalar_one()
            con.execute(
                text("INSERT INTO negocio_privado (negocio_id, razon_social)"
                     " VALUES (:id, :razon)"), {"id": negocio_id, "razon": n["titular"]})
            for orden, (nombre, descripcion, precio, alergenos, alcohol) in enumerate(n["productos"]):
                con.execute(
                    text("INSERT INTO producto (negocio_id, nombre, descripcion, precio,"
                         " alergenos, es_alcohol, orden) VALUES (:negocio, :nombre, :descripcion,"
                         " :precio, :alergenos, :alcohol, :orden)"),
                    {"negocio": negocio_id, "nombre": nombre, "descripcion": descripcion,
                     "precio": precio, "alergenos": alergenos, "alcohol": alcohol, "orden": orden})
            ids.append(str(negocio_id))
    return ids


if __name__ == "__main__":
    url = os.environ.get("PARL_BD")
    if not url:
        raise SystemExit("Define PARL_BD.")
    for negocio_id in sembrar(BaseDeDatos(url)):
        print(negocio_id)
