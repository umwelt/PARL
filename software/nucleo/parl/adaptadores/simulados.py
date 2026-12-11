# SPDX-License-Identifier: AGPL-3.0-or-later
"""Adaptadores simulados. No llaman a ningún servicio externo.

Sirven para desarrollar, para las pruebas y para una demostración.
"""

from __future__ import annotations

import itertools
import math

from .base import (
    Cobro, CotizacionDeEntrega, EstadoDeEntrega, Finalidad, Parte, Punto,
    SinConsentimiento, validar_partes,
)


class PasarelaSimulada:
    def __init__(self, beneficiario_del_canal: str | None = None) -> None:
        self._contador = itertools.count(1)
        self._canal = beneficiario_del_canal
        self.cobros: dict[str, Cobro] = {}
        self.partes: dict[str, list[Parte]] = {}
        self.reembolsos: list[tuple[str, int, str]] = []

    def crear_cobro(self, pedido_id: str, partes: list[Parte]) -> Cobro:
        total = validar_partes(partes, self._canal)
        referencia = f"sim_cobro_{next(self._contador)}"
        cobro = Cobro(referencia, "creado", total, f"https://pasarela.simulada.invalid/{referencia}")
        self.cobros[referencia] = cobro
        self.partes[referencia] = list(partes)
        return cobro

    def confirmar(self, referencia: str) -> Cobro:
        """Solo en el simulador: equivale al aviso firmado de una pasarela real."""
        anterior = self.cobros[referencia]
        self.cobros[referencia] = Cobro(referencia, "confirmado", anterior.total, anterior.enlace_de_pago)
        return self.cobros[referencia]

    def consultar_cobro(self, referencia: str) -> Cobro:
        return self.cobros[referencia]

    def reembolsar(self, referencia: str, importe: int, a_cargo_de: str) -> str:
        cobro = self.cobros[referencia]
        if cobro.estado not in ("confirmado", "reembolsado_parcial"):
            raise ValueError("Solo se reembolsa un cobro confirmado")
        ya = sum(i for r, i, _ in self.reembolsos if r == referencia)
        if importe <= 0 or ya + importe > cobro.total:
            raise ValueError("Importe de reembolso fuera de rango")
        if not a_cargo_de:
            raise ValueError("Todo reembolso indica a cargo de quién va")
        self.reembolsos.append((referencia, importe, a_cargo_de))
        estado = "reembolsado" if ya + importe == cobro.total else "reembolsado_parcial"
        self.cobros[referencia] = Cobro(referencia, estado, cobro.total, cobro.enlace_de_pago)
        return f"sim_reembolso_{len(self.reembolsos)}"


def distancia_metros(a: Punto, b: Punto) -> int:
    """Distancia en línea recta (haversine). Un motor de rutas real dará más."""
    r = 6_371_000
    f1, f2 = math.radians(a.lat), math.radians(b.lat)
    df, dl = f2 - f1, math.radians(b.lon - a.lon)
    h = math.sin(df / 2) ** 2 + math.cos(f1) * math.cos(f2) * math.sin(dl / 2) ** 2
    return round(2 * r * math.asin(math.sqrt(h)))


class FlotaSimulada:
    """Flota externa de mentira, con una tarifa base y un precio por kilómetro adicional."""

    def __init__(self, tarifa_base: int = 4900, metros_incluidos: int = 3000,
                 por_km_adicional: int = 500) -> None:
        self._contador = itertools.count(1)
        self._base, self._incluidos, self._por_km = tarifa_base, metros_incluidos, por_km_adicional
        self.entregas: dict[str, str] = {}

    def cotizar(self, origen: Punto, destino: Punto) -> CotizacionDeEntrega:
        metros = distancia_metros(origen, destino)
        km_extra = max(0, math.ceil((metros - self._incluidos) / 1000))
        return CotizacionDeEntrega(
            tarifa=self._base + km_extra * self._por_km,
            minutos_estimados=15 + round(metros / 250),
            distancia_metros=metros,
        )

    def solicitar(self, entrega_id: str, origen: Punto, destino: Punto) -> str:
        referencia = f"sim_entrega_{next(self._contador)}"
        self.entregas[referencia] = "asignada"
        return referencia

    def avanzar(self, referencia: str, estado: str) -> None:
        """Solo en el simulador: equivale a un aviso del proveedor."""
        self.entregas[referencia] = estado

    def cancelar(self, referencia: str) -> int:
        costo = 0 if self.entregas[referencia] in ("solicitada", "asignada") else self._base
        self.entregas[referencia] = "cancelada"
        return costo

    def estado(self, referencia: str) -> EstadoDeEntrega:
        return EstadoDeEntrega(referencia, self.entregas[referencia])


class MensajeriaSimulada:
    def __init__(self) -> None:
        self.enviados: list[dict] = []

    def enviar(self, telefono: str, plantilla: str, datos: dict, finalidad: Finalidad,
               consentimiento_vigente: bool = False) -> str:
        # Requisito N8: sin consentimiento vigente no sale ninguna promoción.
        if finalidad is Finalidad.promocion and not consentimiento_vigente:
            raise SinConsentimiento(plantilla)
        self.enviados.append({"telefono": telefono, "plantilla": plantilla,
                              "datos": datos, "finalidad": finalidad.value})
        return f"sim_mensaje_{len(self.enviados)}"
