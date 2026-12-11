# SPDX-License-Identifier: AGPL-3.0-or-later
"""Datos de la zona y estado del servicio."""

import unittest

from jsonschema import Draft202012Validator, FormatChecker

from parl import config, contrato

from .comun import cabecera, cliente, entradas_de_auditoria, nueva_app, vaciar


def validar(nombre, datos):
    Draft202012Validator(contrato.esquema(nombre), format_checker=FormatChecker()).validate(datos)


class Zona(unittest.TestCase):
    def setUp(self):
        self.app = nueva_app()
        self.bd = self.app.state.bd
        vaciar(self.bd)
        self.c = cliente(self.app)

    def tearDown(self):
        self.bd.cerrar()

    def test_la_zona_cumple_el_esquema(self):
        r = self.c.get("/api/v1/zona")
        self.assertEqual(r.status_code, 200)
        validar("Zona", r.json())
        self.assertEqual(r.json()["servicio"]["estado"], "normal")
        self.assertEqual(r.json()["moneda"], "MXN")

    def test_el_despacho_suspende_y_queda_registrado(self):
        antes = len(entradas_de_auditoria(self.bd))
        r = self.c.put("/api/v1/zona/servicio", headers=cabecera("despacho"),
                       json={"estado": "suspendido", "motivo": "lluvia", "nota": "Granizo"})
        self.assertEqual(r.status_code, 200)
        validar("EstadoServicio", r.json())
        self.assertEqual(self.c.get("/api/v1/zona").json()["servicio"]["estado"], "suspendido")
        entradas = entradas_de_auditoria(self.bd)
        self.assertEqual(len(entradas), antes + 1)
        self.assertEqual(entradas[0]["accion"], "cambiar_estado_servicio")
        self.assertTrue(entradas[0]["autor"].startswith("despacho:"))
        self.assertEqual(entradas[0]["detalles"]["de"], "normal")
        self.assertEqual(entradas[0]["detalles"]["nota"], "Granizo")

    def test_el_estado_sobrevive_a_un_reinicio(self):
        self.c.put("/api/v1/zona/servicio", headers=cabecera("despacho"),
                   json={"estado": "reducido", "motivo": "evento", "minutos_adicionales": 20})
        otra = nueva_app()
        try:
            servicio = cliente(otra).get("/api/v1/zona").json()["servicio"]
        finally:
            otra.state.bd.cerrar()
        self.assertEqual(servicio["estado"], "reducido")
        self.assertEqual(servicio["minutos_adicionales"], 20)

    def test_reducir_anade_minutos_y_reanudar_los_quita(self):
        h = cabecera("coordinacion")
        r = self.c.put("/api/v1/zona/servicio", headers=h,
                       json={"estado": "reducido", "motivo": "lluvia", "minutos_adicionales": 15})
        self.assertEqual(r.json()["minutos_adicionales"], 15)
        r = self.c.put("/api/v1/zona/servicio", headers=h,
                       json={"estado": "normal", "motivo": "lluvia", "minutos_adicionales": 15})
        self.assertEqual(r.json()["minutos_adicionales"], 0)
        self.assertIsNone(r.json()["motivo"])

    def test_un_negocio_no_puede_suspender_el_servicio(self):
        antes = len(entradas_de_auditoria(self.bd))
        r = self.c.put("/api/v1/zona/servicio", headers=cabecera("negocio"),
                       json={"estado": "suspendido", "motivo": "lluvia"})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(len(entradas_de_auditoria(self.bd)), antes)
        self.assertEqual(self.c.get("/api/v1/zona").json()["servicio"]["estado"], "normal")

    def test_datos_no_validos_responden_422_con_formato_de_problema(self):
        for cuerpo in ({"estado": "cerrado", "motivo": "lluvia"},
                       {"estado": "suspendido"},
                       {"estado": "suspendido", "motivo": "lluvia", "minutos_adicionales": -5},
                       {"estado": "suspendido", "motivo": "lluvia", "inventado": 1}):
            r = self.c.put("/api/v1/zona/servicio", headers=cabecera("despacho"), json=cuerpo)
            self.assertEqual(r.status_code, 422, cuerpo)
            validar("Problema", r.json())
            self.assertEqual(r.json()["codigo"], "datos_no_validos")

    def test_una_ruta_inexistente_responde_404_con_formato_de_problema(self):
        r = self.c.get("/api/v1/no-existe")
        self.assertEqual(r.status_code, 404)
        validar("Problema", r.json())

    def test_salud(self):
        self.assertEqual(self.c.get("/salud").json()["estado"], "ok")


class Configuracion(unittest.TestCase):
    def test_sin_secreto_no_arranca(self):
        with self.assertRaises(config.ConfiguracionInvalida):
            config.cargar(secreto="", bd="postgresql+psycopg://x/y")

    def test_un_secreto_corto_no_arranca(self):
        with self.assertRaises(config.ConfiguracionInvalida):
            config.cargar(secreto="corto", bd="postgresql+psycopg://x/y")

    def test_sin_base_de_datos_no_arranca(self):
        with self.assertRaises(config.ConfiguracionInvalida):
            config.cargar(secreto="s" * 40, bd="")

    def test_el_ejemplo_de_zona_se_carga(self):
        zona = config.cargar_zona()
        self.assertEqual(zona.fase, 0)
        self.assertEqual(zona.despacho["entregas_simultaneas_maximas"], 2)


if __name__ == "__main__":
    unittest.main()
