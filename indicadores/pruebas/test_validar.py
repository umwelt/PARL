# SPDX-License-Identifier: AGPL-3.0-or-later
"""Pruebas del validador de indicadores. Desde la raíz del repositorio:

    python3 -m unittest discover -s indicadores/pruebas -v
"""

import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

import validar as v  # noqa: E402

PLANTILLA = RAIZ / "plantilla-trimestral.csv"


def ejemplo() -> dict:
    datos, errores = v.convertir(v.leer(str(PLANTILLA))[0])
    assert errores == []
    return datos


class Plantilla(unittest.TestCase):
    def test_la_plantilla_es_valida(self):
        errores, avisos = v.comprobar(ejemplo())
        self.assertEqual(errores, [])
        self.assertEqual(avisos, [])

    def test_tiene_todas_las_columnas(self):
        fila = v.leer(str(PLANTILLA))[0]
        self.assertEqual(set(fila), set(v.CAMPOS))

    def test_derivados_calculados_a_mano(self):
        der = v.derivados(ejemplo())
        self.assertAlmostEqual(der["entregas_diarias_medias"], 168.0, places=6)
        self.assertAlmostEqual(der["entregas_por_hora_pagada"], 15288 / 6552, places=9)
        self.assertAlmostEqual(der["costo_por_entrega"], 835744 / 15288, places=9)
        self.assertAlmostEqual(der["paga_el_negocio"], 835744 / 15288 - 25 + 11, places=9)
        self.assertAlmostEqual(der["parte_subcontratada_pct"], 0.0, places=9)
        self.assertAlmostEqual(der["accidentes_por_100000_entregas"], 3 * 100000 / 15288, places=9)

    def test_el_ejemplo_coincide_con_el_modelo(self):
        # El ejemplo reproduce la zona piloto: 168 entregas diarias y 72 horas pagadas al día.
        der = v.derivados(ejemplo())
        self.assertAlmostEqual(der["entregas_por_hora_pagada"], 168 / 72, places=6)
        self.assertAlmostEqual(der["costo_por_entrega"], 54.67, places=2)


class Carta(unittest.TestCase):
    def test_persona_sin_seguridad_social_es_error(self):
        d = ejemplo()
        d["personas_con_seguridad_social"] = 13
        errores, _ = v.comprobar(d)
        self.assertTrue(any("Carta 1.1" in e for e in errores))

    def test_sueldo_bajo_el_minimo_es_error(self):
        d = ejemplo()
        d["sueldo_base_tiempo_completo"] = 9000
        errores, _ = v.comprobar(d)
        self.assertTrue(any("salario mínimo" in e for e in errores))

    def test_jornada_superada_es_error(self):
        d = ejemplo()
        d["horas_semanales_maximas"] = 52
        errores, _ = v.comprobar(d)
        self.assertTrue(any("jornada máxima" in e for e in errores))

    def test_cuentas_incompletas_es_aviso(self):
        d = ejemplo()
        d["meses_con_cuentas"] = 2
        errores, avisos = v.comprobar(d)
        self.assertEqual(errores, [])
        self.assertTrue(any("Carta 5.1" in a for a in avisos))


class Coherencia(unittest.TestCase):
    def test_mas_entregas_propias_que_totales(self):
        d = ejemplo()
        d["entregas_personal_propio"] = d["entregas"] + 1
        errores, _ = v.comprobar(d)
        self.assertTrue(any("superan las entregas totales" in e for e in errores))

    def test_fase_1_sin_personas(self):
        d = ejemplo()
        d["personas_reparto"] = 0
        d["personas_con_seguridad_social"] = 0
        errores, _ = v.comprobar(d)
        self.assertTrue(any("sin personas" in e for e in errores))

    def test_fase_0_sin_personal_es_valida(self):
        d = ejemplo()
        d.update(fase=0, personas_reparto=0, personas_con_seguridad_social=0,
                 entregas_personal_propio=0, horas_pagadas_reparto=0.0)
        errores, _ = v.comprobar(d)
        self.assertEqual(errores, [])
        self.assertAlmostEqual(v.derivados(d)["parte_subcontratada_pct"], 100.0)
        self.assertIsNone(v.derivados(d)["entregas_por_hora_pagada"])

    def test_negativos(self):
        d = ejemplo()
        d["entregas"] = -1
        errores, _ = v.comprobar(d)
        self.assertTrue(any("negativo" in e for e in errores))

    def test_trimestre_invalido(self):
        d = ejemplo()
        d["trimestre"] = 5
        errores, _ = v.comprobar(d)
        self.assertTrue(any("trimestre" in e for e in errores))


class Avisos(unittest.TestCase):
    def test_fallecimiento_genera_aviso(self):
        d = ejemplo()
        d["fallecimientos"] = 1
        _, avisos = v.comprobar(d)
        self.assertTrue(any("fallecimientos" in a for a in avisos))

    def test_plantilla_pequena_genera_aviso(self):
        d = ejemplo()
        d["personas_reparto"] = 3
        d["personas_con_seguridad_social"] = 3
        _, avisos = v.comprobar(d)
        self.assertTrue(any("sin desgloses" in a for a in avisos))

    def test_accidentes_sin_casi_accidentes(self):
        d = ejemplo()
        d["casi_accidentes"] = 0
        _, avisos = v.comprobar(d)
        self.assertTrue(any("casi accidente" in a for a in avisos))


class Formato(unittest.TestCase):
    def test_texto_en_campo_numerico(self):
        fila = v.leer(str(PLANTILLA))[0]
        fila["entregas"] = "muchas"
        _, errores = v.convertir(fila)
        self.assertTrue(any("entregas" in e for e in errores))

    def test_campo_vacio_no_es_error(self):
        fila = v.leer(str(PLANTILLA))[0]
        fila["asaltos"] = ""
        datos, errores = v.convertir(fila)
        self.assertEqual(errores, [])
        self.assertIsNone(datos["asaltos"])

    def test_informe_de_la_plantilla(self):
        texto, con_errores = v.informe(str(PLANTILLA))
        self.assertEqual(con_errores, 0)
        self.assertIn("Sin errores ni avisos.", texto)


if __name__ == "__main__":
    unittest.main()
