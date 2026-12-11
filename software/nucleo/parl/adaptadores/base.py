# SPDX-License-Identifier: AGPL-3.0-or-later
"""Interfaces de los adaptadores. Ver `software/07-integraciones.md`.

Todos los importes son enteros en centavos.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Protocol, runtime_checkable


class Concepto(str, Enum):
    venta = "venta"
    envio = "envio"
    propina = "propina"


@dataclass(frozen=True)
class Parte:
    """Parte de un cobro que va a un beneficiario."""

    beneficiario: str  # identificador del beneficiario en la pasarela
    concepto: Concepto
    importe: int


@dataclass(frozen=True)
class Cobro:
    referencia: str
    estado: str  # creado, confirmado, fallido, reembolsado_parcial, reembolsado
    total: int
    enlace_de_pago: str | None = None


@runtime_checkable
class Pasarela(Protocol):
    """Cobra dividiendo el importe en origen. El canal nunca es beneficiario de la venta."""

    def crear_cobro(self, pedido_id: str, partes: list[Parte]) -> Cobro: ...
    def consultar_cobro(self, referencia: str) -> Cobro: ...
    def reembolsar(self, referencia: str, importe: int, a_cargo_de: str) -> str: ...


@dataclass(frozen=True)
class Punto:
    lat: float
    lon: float


@dataclass(frozen=True)
class CotizacionDeEntrega:
    tarifa: int
    minutos_estimados: int
    distancia_metros: int


@dataclass(frozen=True)
class EstadoDeEntrega:
    referencia: str
    estado: str  # los de `EstadoEntrega` en el contrato
    posicion: Punto | None = None


@runtime_checkable
class Flota(Protocol):
    """Servicio de reparto. La flota propia y una externa cumplen la misma interfaz."""

    def cotizar(self, origen: Punto, destino: Punto) -> CotizacionDeEntrega: ...
    def solicitar(self, entrega_id: str, origen: Punto, destino: Punto) -> str: ...
    def cancelar(self, referencia: str) -> int: ...
    def estado(self, referencia: str) -> EstadoDeEntrega: ...


class Finalidad(str, Enum):
    servicio = "servicio"  # mensajes sobre un pedido: no requieren consentimiento
    promocion = "promocion"  # requieren consentimiento vigente


class SinConsentimiento(Exception):
    """Se intentó enviar una promoción sin consentimiento vigente."""


@runtime_checkable
class Mensajeria(Protocol):
    def enviar(self, telefono: str, plantilla: str, datos: dict, finalidad: Finalidad,
               consentimiento_vigente: bool = False) -> str: ...


def validar_partes(partes: list[Parte], beneficiario_del_canal: str | None = None) -> int:
    """Comprueba el reparto de un cobro y devuelve el total.

    Requisito N3: el canal no puede ser beneficiario de la venta.
    """
    if not partes:
        raise ValueError("Un cobro necesita al menos una parte")
    for parte in partes:
        if isinstance(parte.importe, bool) or not isinstance(parte.importe, int):
            raise TypeError("Los importes son enteros en centavos")
        if parte.importe < 0:
            raise ValueError("Un importe no puede ser negativo")
        if parte.concepto is Concepto.venta and parte.beneficiario == beneficiario_del_canal:
            raise ValueError("El canal no puede ser beneficiario de la venta")
    if not any(p.concepto is Concepto.venta for p in partes):
        raise ValueError("Un cobro necesita una parte de venta")
    return sum(p.importe for p in partes)
