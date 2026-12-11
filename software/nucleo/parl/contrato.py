# SPDX-License-Identifier: AGPL-3.0-or-later
"""Lectura de la especificación de la API.

El contrato (`software/api/openapi.yaml`) es la fuente de verdad. De él salen
las rutas que el servidor registra y los papeles que pueden llamar a cada una.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import yaml

METODOS = ("get", "post", "put", "patch", "delete")
PREFIJO = "/api/v1"
RUTA_POR_DEFECTO = Path(__file__).resolve().parents[2] / "api" / "openapi.yaml"


@dataclass(frozen=True)
class Operacion:
    """Una operación del contrato."""

    id: str
    metodo: str
    ruta: str
    papeles: frozenset[str]
    publica: bool
    admite_clave: bool
    con_firma: bool
    resumen: str


def ruta_del_contrato() -> Path:
    return Path(os.environ.get("PARL_CONTRATO", RUTA_POR_DEFECTO))


@lru_cache(maxsize=4)
def cargar(ruta: str | None = None) -> dict:
    """Devuelve la especificación como diccionario."""
    with open(ruta or ruta_del_contrato(), encoding="utf-8") as f:
        return yaml.safe_load(f)


def operaciones(especificacion: dict | None = None) -> list[Operacion]:
    """Lista las operaciones del contrato."""
    esp = especificacion or cargar()
    seguridad_global = esp.get("security", [])
    resultado = []
    for ruta, elemento in esp["paths"].items():
        for metodo in METODOS:
            if metodo not in elemento:
                continue
            op = elemento[metodo]
            seguridad = op.get("security", seguridad_global)
            papeles = frozenset(op.get("x-papeles", ()))
            if not papeles:
                raise ValueError(f"{metodo.upper()} {ruta} no declara x-papeles")
            publica = seguridad == []
            if publica != ("publico" in papeles):
                raise ValueError(
                    f"{metodo.upper()} {ruta}: 'publico' y 'security: []' deben ir juntos"
                )
            # Avisos de proveedores: no hay sesión, se autentican por firma.
            con_firma = bool(seguridad) and all(set(s) == {"firma"} for s in seguridad)
            if con_firma != (papeles == {"proveedor"}):
                raise ValueError(
                    f"{metodo.upper()} {ruta}: 'proveedor' y la seguridad por firma deben ir juntos"
                )
            resultado.append(
                Operacion(
                    id=op["operationId"],
                    metodo=metodo.upper(),
                    ruta=ruta,
                    papeles=papeles,
                    publica=publica,
                    admite_clave=any("clave" in s for s in seguridad),
                    con_firma=con_firma,
                    resumen=op.get("summary", ""),
                )
            )
    return resultado


def esquema(nombre: str, especificacion: dict | None = None) -> dict:
    """Devuelve un esquema de `components.schemas` con las referencias resueltas."""
    esp = especificacion or cargar()

    def resolver(nodo):
        if isinstance(nodo, dict):
            if "$ref" in nodo:
                destino = nodo["$ref"].removeprefix("#/components/schemas/")
                return resolver(esp["components"]["schemas"][destino])
            return {k: resolver(v) for k, v in nodo.items()}
        if isinstance(nodo, list):
            return [resolver(v) for v in nodo]
        return nodo

    return resolver(esp["components"]["schemas"][nombre])
