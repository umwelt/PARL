# SPDX-License-Identifier: AGPL-3.0-or-later
"""Catálogo: negocios y productos."""

import unittest

from jsonschema import Draft202012Validator
from sqlalchemy import text

from parl import contrato
from parl.bd import ejemplo

from .comun import COORDINACION, cabecera, cliente, nueva_app, vaciar


class Catalogo(unittest.TestCase):
    def setUp(self):
        self.app = nueva_app()
        self.bd = self.app.state.bd
        vaciar(self.bd)
        self.ids = ejemplo.sembrar(self.bd)
        self.c = cliente(self.app)

    def tearDown(self):
        self.bd.cerrar()

    def test_los_negocios_cumplen_el_esquema(self):
        r = self.c.get("/api/v1/negocios")
        self.assertEqual(r.status_code, 200)
        validador = Draft202012Validator(contrato.esquema("Negocio"))
        self.assertEqual(len(r.json()), 2)
        for negocio in r.json():
            validador.validate(negocio)
        self.assertEqual([n["nombre_comercial"] for n in r.json()],
                         ["Fonda de Ejemplo", "Taquería de Ejemplo"])

    def test_la_respuesta_publica_no_lleva_datos_privados(self):
        cuerpo = self.c.get("/api/v1/negocios").text
        for campo in ("razon_social", "registro_de_contribuyentes", "beneficiario_en_pasarela"):
            self.assertNotIn(campo, cuerpo)

    def test_los_productos_cumplen_el_esquema_y_el_precio_es_entero(self):
        r = self.c.get(f"/api/v1/negocios/{self.ids[0]}/productos")
        self.assertEqual(r.status_code, 200)
        validador = Draft202012Validator(contrato.esquema("Producto"))
        self.assertEqual(len(r.json()), 3)
        for producto in r.json():
            validador.validate(producto)
            self.assertIsInstance(producto["precio"], int)
        self.assertEqual(r.json()[0]["nombre"], "Sopa de tortilla")
        self.assertEqual(r.json()[0]["precio"], 8500)

    def test_un_negocio_inexistente_o_mal_escrito_responde_404(self):
        for negocio_id in ("00000000-0000-4000-8000-000000000000", "no-es-un-uuid",
                           "1 OR 1=1"):
            r = self.c.get(f"/api/v1/negocios/{negocio_id}/productos")
            self.assertEqual(r.status_code, 404, negocio_id)
            self.assertEqual(r.json()["codigo"], "no_encontrado")

    def test_un_negocio_inactivo_no_aparece(self):
        with self.bd.transaccion(COORDINACION) as con:
            con.execute(text("UPDATE negocio SET activo = false WHERE id = :id"),
                        {"id": self.ids[0]})
        self.assertEqual(len(self.c.get("/api/v1/negocios").json()), 1)
        r = self.c.get(f"/api/v1/negocios/{self.ids[0]}/productos")
        self.assertEqual(r.status_code, 404)

    def test_el_catalogo_se_ve_igual_con_sesion(self):
        r = self.c.get("/api/v1/negocios", headers=cabecera("reparto"))
        self.assertEqual(len(r.json()), 2)

    def test_los_datos_de_ejemplo_no_se_cargan_dos_veces(self):
        with self.assertRaises(RuntimeError):
            ejemplo.sembrar(self.bd)


if __name__ == "__main__":
    unittest.main()
