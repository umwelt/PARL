# SPDX-License-Identifier: AGPL-3.0-or-later
"""Interfaces de los adaptadores y sus simuladores."""

import unittest

from parl import adaptadores, config
from parl.adaptadores import base, simulados
from parl.adaptadores.base import Concepto, Finalidad, Parte, Punto

ZOCALO = Punto(19.4326, -99.1332)
BELLAS_ARTES = Punto(19.4352, -99.1412)
COYOACAN = Punto(19.3467, -99.1617)


class Pasarela(unittest.TestCase):
    def setUp(self):
        self.p = simulados.PasarelaSimulada(beneficiario_del_canal="canal")
        self.partes = [Parte("negocio_1", Concepto.venta, 25000),
                       Parte("reparto", Concepto.envio, 2500),
                       Parte("reparto", Concepto.propina, 2000)]

    def test_cumple_la_interfaz(self):
        self.assertIsInstance(self.p, base.Pasarela)

    def test_el_cobro_suma_sus_partes(self):
        cobro = self.p.crear_cobro("pedido_1", self.partes)
        self.assertEqual(cobro.total, 29500)
        self.assertEqual(cobro.estado, "creado")

    def test_el_canal_no_puede_recibir_la_venta(self):
        """Requisito N3."""
        with self.assertRaises(ValueError):
            self.p.crear_cobro("pedido_1", [Parte("canal", Concepto.venta, 25000)])

    def test_los_importes_son_enteros(self):
        with self.assertRaises(TypeError):
            self.p.crear_cobro("pedido_1", [Parte("negocio_1", Concepto.venta, 250.0)])

    def test_un_cobro_sin_venta_no_es_valido(self):
        with self.assertRaises(ValueError):
            self.p.crear_cobro("pedido_1", [Parte("reparto", Concepto.envio, 2500)])

    def test_reembolsos_parcial_y_total(self):
        ref = self.p.crear_cobro("pedido_1", self.partes).referencia
        with self.assertRaises(ValueError):
            self.p.reembolsar(ref, 1000, "negocio")
        self.p.confirmar(ref)
        self.p.reembolsar(ref, 5000, "negocio")
        self.assertEqual(self.p.consultar_cobro(ref).estado, "reembolsado_parcial")
        with self.assertRaises(ValueError):
            self.p.reembolsar(ref, 25000, "negocio")
        with self.assertRaises(ValueError):
            self.p.reembolsar(ref, 1000, "")
        self.p.reembolsar(ref, 24500, "reparto")
        self.assertEqual(self.p.consultar_cobro(ref).estado, "reembolsado")


class Flota(unittest.TestCase):
    def setUp(self):
        self.f = simulados.FlotaSimulada()

    def test_cumple_la_interfaz(self):
        self.assertIsInstance(self.f, base.Flota)

    def test_la_tarifa_depende_de_la_distancia(self):
        cerca = self.f.cotizar(ZOCALO, BELLAS_ARTES)
        lejos = self.f.cotizar(ZOCALO, COYOACAN)
        self.assertEqual(cerca.tarifa, 4900)
        self.assertLess(cerca.distancia_metros, 1500)
        self.assertGreater(lejos.tarifa, cerca.tarifa)
        self.assertIsInstance(lejos.tarifa, int)

    def test_ciclo_de_una_entrega(self):
        ref = self.f.solicitar("entrega_1", ZOCALO, BELLAS_ARTES)
        self.assertEqual(self.f.estado(ref).estado, "asignada")
        self.f.avanzar(ref, "recogida")
        self.assertEqual(self.f.cancelar(ref), 4900)
        self.assertEqual(self.f.estado(ref).estado, "cancelada")

    def test_cancelar_antes_de_recoger_no_cuesta(self):
        ref = self.f.solicitar("entrega_1", ZOCALO, BELLAS_ARTES)
        self.assertEqual(self.f.cancelar(ref), 0)


class Mensajeria(unittest.TestCase):
    def setUp(self):
        self.m = simulados.MensajeriaSimulada()

    def test_cumple_la_interfaz(self):
        self.assertIsInstance(self.m, base.Mensajeria)

    def test_un_mensaje_de_servicio_no_necesita_consentimiento(self):
        self.m.enviar("+525500000000", "pedido_en_camino", {}, Finalidad.servicio)
        self.assertEqual(len(self.m.enviados), 1)

    def test_una_promocion_sin_consentimiento_no_sale(self):
        """Requisito N8."""
        with self.assertRaises(base.SinConsentimiento):
            self.m.enviar("+525500000000", "promo", {}, Finalidad.promocion)
        self.assertEqual(self.m.enviados, [])
        self.m.enviar("+525500000000", "promo", {}, Finalidad.promocion, consentimiento_vigente=True)
        self.assertEqual(len(self.m.enviados), 1)


class Registro(unittest.TestCase):
    def test_la_zona_de_ejemplo_usa_simuladores(self):
        zona = config.cargar_zona()
        self.assertIsInstance(adaptadores.crear("pasarela", zona), simulados.PasarelaSimulada)
        self.assertIsInstance(adaptadores.crear("flota_externa", zona), simulados.FlotaSimulada)
        self.assertIsInstance(adaptadores.crear("mensajeria", zona), simulados.MensajeriaSimulada)

    def test_un_adaptador_desconocido_falla_con_mensaje_claro(self):
        with self.assertRaises(ValueError) as e:
            adaptadores.crear("mapas", config.cargar_zona())
        self.assertIn("no disponible", str(e.exception))


if __name__ == "__main__":
    unittest.main()
