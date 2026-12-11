# SPDX-License-Identifier: AGPL-3.0-or-later
"""Configuración de una zona.

Los datos de la zona se leen de un archivo TOML (ver `software/zona.ejemplo.toml`).
Los secretos se leen de variables de entorno y nunca del archivo.
"""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

EJEMPLO = Path(__file__).resolve().parents[2] / "zona.ejemplo.toml"
LONGITUD_MINIMA_DEL_SECRETO = 32


class ConfiguracionInvalida(ValueError):
    pass


@dataclass(frozen=True)
class Zona:
    nombre: str
    dominio: str
    moneda: str
    zona_horaria: str
    fase: int
    horario: str
    operador_del_canal: str
    prestador_del_reparto: str
    contacto_de_atencion: str
    adaptadores: dict[str, str] = field(default_factory=dict)
    despacho: dict = field(default_factory=dict)
    seguridad: dict = field(default_factory=dict)
    privacidad: dict = field(default_factory=dict)
    tarifas: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Configuracion:
    zona: Zona
    secreto_de_sesion: str
    bd: str
    minutos_de_sesion: int = 60


def cargar_zona(ruta: str | os.PathLike | None = None) -> Zona:
    ruta = Path(ruta or os.environ.get("PARL_ZONA", EJEMPLO))
    with open(ruta, "rb") as f:
        datos = tomllib.load(f)
    try:
        z, ent = datos["zona"], datos["entidades"]
        zona = Zona(
            nombre=z["nombre"],
            dominio=z["dominio"],
            moneda=z["moneda"],
            zona_horaria=z["zona_horaria"],
            fase=int(z["fase"]),
            horario=datos["servicio"]["horario"],
            operador_del_canal=ent["operador_del_canal"],
            prestador_del_reparto=ent["prestador_del_reparto"],
            contacto_de_atencion=ent["contacto_de_atencion"],
            adaptadores=datos.get("adaptadores", {}),
            despacho=datos.get("despacho", {}),
            seguridad=datos.get("seguridad", {}),
            privacidad=datos.get("privacidad", {}),
            tarifas=datos.get("tarifas", {}),
        )
    except KeyError as falta:
        raise ConfiguracionInvalida(f"Falta el campo {falta} en {ruta}") from None
    if zona.fase not in (0, 1, 2):
        raise ConfiguracionInvalida("La fase debe ser 0, 1 o 2")
    return zona


def cargar(ruta_zona: str | os.PathLike | None = None, secreto: str | None = None,
           bd: str | None = None) -> Configuracion:
    secreto = secreto if secreto is not None else os.environ.get("PARL_SECRETO_DE_SESION", "")
    if len(secreto) < LONGITUD_MINIMA_DEL_SECRETO:
        raise ConfiguracionInvalida(
            "PARL_SECRETO_DE_SESION debe tener al menos "
            f"{LONGITUD_MINIMA_DEL_SECRETO} caracteres. No hay valor por defecto."
        )
    bd = bd if bd is not None else os.environ.get("PARL_BD", "")
    if not bd:
        raise ConfiguracionInvalida("Define PARL_BD con la dirección de la base de datos.")
    return Configuracion(
        zona=cargar_zona(ruta_zona),
        secreto_de_sesion=secreto,
        bd=bd,
        minutos_de_sesion=int(os.environ.get("PARL_MINUTOS_DE_SESION", "60")),
    )
