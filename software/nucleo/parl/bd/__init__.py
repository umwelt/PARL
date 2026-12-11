# SPDX-License-Identifier: AGPL-3.0-or-later
"""Acceso a la base de datos.

Toda consulta pasa por `BaseDeDatos.transaccion(sesion)`, que hace dos cosas al
abrir la transacción:

1. Cambia al papel `parl_app`, que no es propietario de las tablas.
2. Declara quién llama (`parl.papel`, `parl.negocio_id`), que es lo que leen
   las políticas de seguridad por fila.

Así, un error en una consulta no puede devolver a un negocio datos de otro: la
base de datos no entrega esas filas.
"""

from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path

from sqlalchemy import Connection, create_engine, text

from ..identidad import Sesion

RAIZ = Path(__file__).resolve().parents[2]


class BaseDeDatos:
    def __init__(self, url: str) -> None:
        self.motor = create_engine(url, pool_pre_ping=True)

    @contextmanager
    def transaccion(self, sesion: Sesion):
        """Abre una transacción en nombre de `sesion`. Confirma al salir sin error."""
        with self.motor.begin() as conexion:
            conexion.execute(text("SET LOCAL ROLE parl_app"))
            conexion.execute(
                text("SELECT set_config('parl.papel', :papel, true),"
                     " set_config('parl.negocio_id', :negocio, true)"),
                {"papel": sesion.papel, "negocio": sesion.negocio_id or ""},
            )
            yield conexion

    def cerrar(self) -> None:
        self.motor.dispose()


def migrar(url: str, revision: str = "head") -> None:
    """Aplica las migraciones. `url` debe ser la del propietario de la base de datos."""
    from alembic import command
    from alembic.config import Config

    configuracion = Config(str(RAIZ / "alembic.ini"))
    configuracion.set_main_option("script_location", str(RAIZ / "migraciones"))
    configuracion.set_main_option("sqlalchemy.url", url.replace("%", "%%"))
    if revision == "base":
        command.downgrade(configuracion, "base")
    else:
        command.upgrade(configuracion, revision)


__all__ = ["BaseDeDatos", "Connection", "migrar"]
