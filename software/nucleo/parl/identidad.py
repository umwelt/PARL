# SPDX-License-Identifier: AGPL-3.0-or-later
"""Sesiones y papeles.

Una sesión es un token firmado con el papel de la persona y, cuando aplica, el
negocio o la persona de reparto a la que está vinculada. Los permisos de cada
operación no se escriben aquí: se leen del contrato (`x-papeles`).
"""

from __future__ import annotations

import argparse
import os
import time
import uuid
from dataclasses import dataclass

import jwt
from fastapi import Request

from .contrato import Operacion
from .errores import ErrorDeAPI

ALGORITMO = "HS256"
PAPELES = frozenset({"cliente", "negocio", "reparto", "despacho", "coordinacion", "vigilancia"})
# Papeles que solo tienen sentido vinculados a un negocio o a una persona.
VINCULO_OBLIGATORIO = {"negocio": "negocio_id", "reparto": "persona_id"}


@dataclass(frozen=True)
class Sesion:
    sujeto: str
    papel: str
    negocio_id: str | None = None
    persona_id: str | None = None

    @property
    def autor(self) -> str:
        return f"{self.papel}:{self.sujeto}"


ANONIMA = Sesion(sujeto="anonimo", papel="publico")


def emitir(secreto: str, sujeto: str, papel: str, *, minutos: int = 60,
           negocio_id: str | None = None, persona_id: str | None = None) -> str:
    if papel not in PAPELES:
        raise ValueError(f"Papel desconocido: {papel}")
    datos = {"sub": sujeto, "papel": papel, "exp": int(time.time()) + minutos * 60}
    if negocio_id:
        datos["negocio_id"] = negocio_id
    if persona_id:
        datos["persona_id"] = persona_id
    campo = VINCULO_OBLIGATORIO.get(papel)
    if campo and campo not in datos:
        raise ValueError(f"El papel {papel} exige {campo}")
    return jwt.encode(datos, secreto, algorithm=ALGORITMO)


def leer(secreto: str, token: str) -> Sesion:
    try:
        datos = jwt.decode(token, secreto, algorithms=[ALGORITMO],
                           options={"require": ["exp", "sub", "papel"]})
    except jwt.ExpiredSignatureError:
        raise ErrorDeAPI(401, "sesion_caducada", "La sesión ha caducado.") from None
    except jwt.InvalidTokenError:
        raise ErrorDeAPI(401, "sesion_no_valida", "La sesión no es válida.") from None
    papel = datos["papel"]
    campo = VINCULO_OBLIGATORIO.get(papel)
    if papel not in PAPELES or (campo and not datos.get(campo)):
        raise ErrorDeAPI(401, "sesion_no_valida", "La sesión no es válida.")
    return Sesion(datos["sub"], papel, datos.get("negocio_id"), datos.get("persona_id"))


def autorizar(operacion: Operacion, secreto: str):
    """Crea la dependencia que aplica los permisos del contrato a una operación."""

    async def dependencia(request: Request) -> Sesion:
        if operacion.con_firma:
            # La verificación de firmas llega con cada adaptador real. Hasta entonces
            # ningún aviso se procesa, lleve la cabecera que lleve.
            raise ErrorDeAPI(501, "no_implementado",
                             "La verificación de firmas de este proveedor no está implementada.",
                             {"operacion": operacion.id})
        cabecera = request.headers.get("authorization", "")
        tipo, _, token = cabecera.partition(" ")
        if tipo.lower() == "bearer" and token:
            sesion = leer(secreto, token)
        elif operacion.publica:
            sesion = ANONIMA
        else:
            raise ErrorDeAPI(401, "sin_sesion", "Hace falta una sesión válida.")
        if not operacion.publica and sesion.papel not in operacion.papeles:
            raise ErrorDeAPI(403, "sin_permiso",
                             "El papel de quien llama no permite esta operación.")
        request.state.sesion = sesion
        return sesion

    return dependencia


def _linea_de_comandos() -> None:
    """Emite una sesión de desarrollo. El acceso por código llegará con la API 0.2."""
    p = argparse.ArgumentParser(description="Emite una sesión de PARL para desarrollo.")
    p.add_argument("--papel", required=True, choices=sorted(PAPELES))
    p.add_argument("--sujeto", default=str(uuid.uuid4()))
    p.add_argument("--negocio-id")
    p.add_argument("--persona-id")
    p.add_argument("--minutos", type=int, default=60)
    a = p.parse_args()
    secreto = os.environ.get("PARL_SECRETO_DE_SESION", "")
    if not secreto:
        raise SystemExit("Define PARL_SECRETO_DE_SESION.")
    print(emitir(secreto, a.sujeto, a.papel, minutos=a.minutos,
                 negocio_id=a.negocio_id, persona_id=a.persona_id))


if __name__ == "__main__":
    _linea_de_comandos()
