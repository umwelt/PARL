# SPDX-License-Identifier: AGPL-3.0-or-later
"""Entorno de Alembic.

Las migraciones se ejecutan con el usuario propietario de la base de datos,
distinto del papel `parl_app` con el que trabaja el servidor.
"""

import os

from alembic import context
from sqlalchemy import create_engine

url = context.config.get_main_option("sqlalchemy.url") or os.environ.get("PARL_BD_MIGRACIONES")
if not url:
    raise SystemExit("Define PARL_BD_MIGRACIONES con la dirección de la base de datos.")

motor = create_engine(url)
try:
    with motor.connect() as conexion:
        context.configure(connection=conexion, target_metadata=None,
                          version_table="parl_migraciones")
        with context.begin_transaction():
            context.run_migrations()
finally:
    motor.dispose()
