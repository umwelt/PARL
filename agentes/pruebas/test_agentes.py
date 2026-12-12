# SPDX-License-Identifier: AGPL-3.0-or-later
"""Pruebas de la capa para agentes."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import parl_agentes as pa  # noqa: E402

FICHA = {"resumen": "Un documento de prueba.", "modulo": "operacion", "tipo": "guia",
         "fases": [0, 1], "estado": "borrador", "revision_profesional": False}


class Repositorio(unittest.TestCase):
    def test_el_repositorio_pasa_la_validacion(self):
        self.assertEqual(pa.validar(), [])

    def test_todos_los_documentos_con_ficha_estan_en_llms(self):
        llms = pa.LLMS.read_text(encoding="utf-8")
        for d in pa.cargar_documentos():
            self.assertIn(f"/{d.ruta})", llms, d.ruta)

    def test_la_generacion_es_estable(self):
        docs = pa.cargar_documentos()
        self.assertEqual(pa.generar_llms(docs), pa.generar_llms(docs))
        tareas = pa.cargar_tareas()
        self.assertEqual(pa.generar_indice(tareas, docs), pa.generar_indice(tareas, docs))

    def test_las_tareas_de_emergencia_empiezan_por_los_limites(self):
        tareas = {t["id"]: t for t in pa.cargar_tareas()}
        for ident in ("accidente", "asalto-o-acoso"):
            self.assertEqual(tareas[ident]["leer"][0], "agentes/limites.md")
        self.assertTrue(any("911" in p for p in tareas["accidente"]["persona"]))

    def test_sin_rayas_largas_en_la_capa_de_agentes(self):
        archivos = [pa.RAIZ / "AGENTS.md", pa.LLMS] + list((pa.RAIZ / "agentes").glob("*.md"))
        for ruta in archivos:
            self.assertNotIn("—", ruta.read_text(encoding="utf-8"), ruta.name)


class Fichas(unittest.TestCase):
    def test_ida_y_vuelta(self):
        texto = pa.escribir_ficha(FICHA)
        ficha, cuerpo = pa.separar(texto + "# Título\n")
        self.assertEqual(ficha, FICHA)
        self.assertEqual(cuerpo, "# Título\n")

    def test_comillas_y_acentos_en_el_resumen(self):
        datos = dict(FICHA, resumen='Qué hacer: "primero la persona".')
        ficha, _ = pa.separar(pa.escribir_ficha(datos))
        self.assertEqual(ficha["resumen"], datos["resumen"])

    def test_sin_ficha(self):
        self.assertEqual(pa.separar("# Título\n"), (None, "# Título\n"))
        self.assertEqual(pa.errores_de_ficha("x.md", None, ""), ["x.md: falta la ficha"])

    def test_ficha_sin_cerrar(self):
        with self.assertRaises(pa.FichaInvalida):
            pa.separar("---\nresumen: \"x\"\n# Título\n")

    def test_texto_libre_sin_comillas(self):
        with self.assertRaises(pa.FichaInvalida):
            pa.leer_ficha("resumen: un texto con espacios")

    def test_errores_detectados(self):
        casos = {
            "modulo": dict(FICHA, modulo="legal"),
            "tipo": dict(FICHA, tipo="novela"),
            "fases": dict(FICHA, fases=[1, 0]),
            "estado": dict(FICHA, estado="listo"),
            "revision_profesional": dict(FICHA, revision_profesional="no"),
            "resumen": dict(FICHA, resumen="x" * (pa.MAX_RESUMEN + 1)),
        }
        for campo, ficha in casos.items():
            errores = pa.errores_de_ficha("operacion/x.md", ficha, "")
            self.assertTrue(errores, campo)
        self.assertTrue(pa.errores_de_ficha("operacion/x.md", {"resumen": "x"}, ""))
        self.assertEqual(pa.errores_de_ficha("operacion/x.md", FICHA, ""), [])

    def test_el_estado_debe_coincidir_con_la_tabla_de_revision(self):
        cuerpo = "# T\n\n| Campo | Valor |\n|---|---|\n| Estado | Revisado |\n"
        errores = pa.errores_de_ficha("operacion/x.md", FICHA, cuerpo)
        self.assertEqual(len(errores), 1)
        self.assertIn("Revisado", errores[0])
        self.assertEqual(pa.errores_de_ficha("operacion/x.md", dict(FICHA, estado="revisado"),
                                             cuerpo), [])

    def test_modulo_de_la_raiz(self):
        self.assertEqual(pa.modulo_de("README.md"), "raiz")
        self.assertEqual(pa.modulo_de("legal/laboral/README.md"), "legal")


class Tareas(unittest.TestCase):
    def test_rutas_en_comandos(self):
        self.assertEqual(pa.rutas_mencionadas("python3 modelo/parl_modelo.py <supuestos.toml>"),
                         ["modelo/parl_modelo.py"])
        self.assertEqual(pa.rutas_mencionadas("Operación crearClave de software/api/openapi.yaml"),
                         ["software/api/openapi.yaml"])

    def test_errores_de_tareas(self):
        fichas = {"operacion/x.md": FICHA}
        buena = {"id": "una-tarea", "grupo": "operar una zona", "tarea": "x", "fases": [0],
                 "leer": ["operacion/x.md"], "usar": [], "persona": []}
        self.assertEqual(pa.errores_de_tareas([buena], fichas), [])
        malas = [dict(buena, id="Con Espacios"), dict(buena, grupo="otro"),
                 dict(buena, leer=["no/existe.md"]), dict(buena, usar=["no/existe.csv"]),
                 dict(buena, fases=[3])]
        for mala in malas:
            self.assertTrue(pa.errores_de_tareas([mala], fichas), mala)
        self.assertTrue(pa.errores_de_tareas([buena, buena], fichas))


class Busqueda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.buscador = pa.Buscador(pa.cargar_documentos())

    def primero(self, consulta):
        return self.buscador.buscar(consulta, 1)[0][0].ruta

    def test_emergencias_primero(self):
        self.assertEqual(self.primero("Un repartidor tuvo un accidente en la moto"),
                         "seguridad/06-accidentes-y-emergencias.md")
        self.assertEqual(self.primero("asaltaron a una repartidora"),
                         "seguridad/08-seguridad-personal.md")

    def test_sin_acentos_da_lo_mismo(self):
        self.assertEqual(self.primero("¿Qué forma jurídica debe tener la empresa?"),
                         self.primero("que forma juridica debe tener la empresa"))

    def test_consulta_vacia(self):
        self.assertEqual(self.buscador.buscar("¿y?"), [])

    def test_evaluacion_minima(self):
        aciertos, total, fallos = pa.evaluar(3)
        self.assertGreaterEqual(aciertos / total, 0.9, fallos)


if __name__ == "__main__":
    unittest.main()
