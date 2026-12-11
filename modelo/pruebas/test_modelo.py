# SPDX-License-Identifier: AGPL-3.0-or-later
"""Pruebas del modelo económico. Ejecutar desde la raíz del repositorio:

    python3 -m unittest discover -s modelo/pruebas -v
"""

import copy
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

import parl_modelo as m  # noqa: E402

SUPUESTOS = RAIZ / "supuestos" / "cdmx-2027.toml"


class ModeloCDMX(unittest.TestCase):
    def setUp(self):
        self.s = m.cargar(SUPUESTOS)
        self.r = m.calcular(self.s)

    def test_sin_avisos(self):
        self.assertEqual(self.r["avisos"], [])

    def test_factor_de_carga(self):
        self.assertAlmostEqual(self.r["factor_carga"], 1.40, places=9)

    def test_rampa(self):
        totales = [f["total"] for f in self.r["rampa"]]
        self.assertEqual([round(t) for t in totales], [120, 144, 168])

    def test_costo_por_hora_calculado_a_mano(self):
        # (13000 x 1.40 + 3500) / 199
        self.assertAlmostEqual(self.r["flota_propia"]["costo_hora"], 21700 / 199, places=9)

    def test_costo_por_entrega_calculado_a_mano(self):
        esperado = (72 * 21700 / 199 + 40000 / 30) / 168
        self.assertAlmostEqual(self.r["flota_propia"]["costo_por_entrega"], esperado, places=9)
        self.assertAlmostEqual(self.r["flota_propia"]["costo_por_entrega"], 54.67, places=2)

    def test_pagos_por_opcion(self):
        self.assertAlmostEqual(self.r["paga_con_app"], 50.00, places=2)
        self.assertAlmostEqual(self.r["flota_propia"]["paga_negocio"], 40.67, places=2)
        self.assertAlmostEqual(self.r["subcontratado"]["paga_negocio"], 35.00, places=2)

    def test_umbrales(self):
        u = self.r["umbrales"]
        self.assertAlmostEqual(u["entregas_hora_para_igualar_app"], 1.945, places=3)
        self.assertAlmostEqual(u["entregas_hora_para_igualar_subcontratado"], 2.656, places=3)

    def test_umbral_es_punto_de_equilibrio(self):
        # A la productividad umbral, la flota propia paga lo mismo que la app.
        r = self.r["umbrales"]["entregas_hora_para_igualar_app"]
        paga = m.paga_propia_teorica(self.s, m.pedidos_dia(self.s), r)
        self.assertAlmostEqual(paga, self.r["paga_con_app"], places=9)

    def test_pedidos_umbral_es_punto_de_equilibrio(self):
        n = m.pedidos_para_igualar(self.s, self.r["paga_con_app"], 2.5)
        self.assertAlmostEqual(m.paga_propia_teorica(self.s, n, 2.5), self.r["paga_con_app"], places=9)

    def test_hibrido_respeta_el_tope_de_productividad(self):
        h = self.r["hibrido"]
        tope = self.s["flota"]["entregas_hora_maximas"]
        self.assertLessEqual(h["entregas_por_hora_propias"], tope + 1e-9)
        total = h["entregas_propias_dia"] + h["entregas_externas_dia"]
        self.assertAlmostEqual(total, m.pedidos_dia(self.s), places=9)

    def test_cobertura_suma_los_pedidos(self):
        self.assertAlmostEqual(sum(f["pedidos"] for f in self.r["cobertura"]), 168, places=9)

    def test_finanzas(self):
        f = self.r["finanzas"]
        self.assertEqual(f["personas"], 14)
        self.assertAlmostEqual(f["reserva_mes"], f["ingreso_mes"] - f["costo_mes"], places=6)
        self.assertAlmostEqual(
            f["brecha_de_financiacion"], f["necesidad_total"] - f["aportaciones"], places=6)

    def test_mas_volumen_abarata(self):
        self.assertLess(m.paga_propia_teorica(self.s, 300, 2.5),
                        m.paga_propia_teorica(self.s, 100, 2.5))

    def test_mas_productividad_abarata(self):
        self.assertLess(m.paga_propia_teorica(self.s, 150, 3.0),
                        m.paga_propia_teorica(self.s, 150, 2.0))


class Avisos(unittest.TestCase):
    def setUp(self):
        self.s = m.cargar(SUPUESTOS)

    def test_sueldo_bajo_el_minimo(self):
        s = copy.deepcopy(self.s)
        s["laboral"]["sueldo_mensual"] = 9000
        self.assertTrue(any("salario mínimo" in a for a in m.avisos(s)))

    def test_franjas_que_no_suman_uno(self):
        s = copy.deepcopy(self.s)
        s["franjas"]["valle"]["parte"] = 0.5
        self.assertTrue(any("franjas" in a for a in m.avisos(s)))


class Plantilla(unittest.TestCase):
    def test_la_plantilla_se_puede_calcular(self):
        s = m.cargar(RAIZ / "supuestos" / "PLANTILLA.toml")
        self.assertIn("Resultados del modelo", m.informe(s))


class InformeAlDia(unittest.TestCase):
    def test_el_informe_guardado_coincide_con_el_modelo(self):
        origen = "modelo/supuestos/cdmx-2027.toml"
        guardado = (RAIZ / "resultados" / "cdmx-2027.md").read_text(encoding="utf-8")
        self.assertEqual(guardado, m.informe(m.cargar(SUPUESTOS), origen))


if __name__ == "__main__":
    unittest.main()
