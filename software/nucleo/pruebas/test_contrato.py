# SPDX-License-Identifier: AGPL-3.0-or-later
"""El servidor y el contrato dicen lo mismo."""

import unittest

from jsonschema import Draft202012Validator
from openapi_spec_validator import validate

from parl import contrato, identidad

from .comun import cabecera, cliente, nueva_app, url


class Contrato(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = nueva_app()
        cls.addClassCleanup(cls.app.state.bd.cerrar)
        cls.operaciones = contrato.operaciones()

    def test_la_especificacion_es_valida(self):
        validate(contrato.cargar())

    def test_cada_operacion_del_contrato_esta_en_el_servidor(self):
        registradas = {(m, r.path) for r in self.app.routes for m in getattr(r, "methods", ())}
        for op in self.operaciones:
            self.assertIn((op.metodo, contrato.PREFIJO + op.ruta), registradas, op.id)

    def test_el_servidor_no_expone_nada_fuera_del_contrato(self):
        declaradas = {(op.metodo, contrato.PREFIJO + op.ruta) for op in self.operaciones}
        for ruta in self.app.routes:
            if not ruta.path.startswith(contrato.PREFIJO):
                continue
            for metodo in ruta.methods - {"HEAD", "OPTIONS"}:
                self.assertIn((metodo, ruta.path), declaradas)

    def test_los_identificadores_son_unicos(self):
        ids = [op.id for op in self.operaciones]
        self.assertEqual(len(ids), len(set(ids)))

    def test_los_papeles_del_contrato_existen(self):
        conocidos = identidad.PAPELES | {"publico", "proveedor"}
        for op in self.operaciones:
            self.assertLessEqual(op.papeles, conocidos, op.id)

    def test_lo_pendiente_responde_501_con_el_formato_de_problema(self):
        c = cliente(self.app)
        validador = Draft202012Validator(contrato.esquema("Problema"))
        pendientes = [op for op in self.operaciones
                      if op.id not in self.app.state.operaciones_implementadas]
        self.assertTrue(pendientes)
        for op in pendientes:
            papel = next(iter(sorted(op.papeles - {"publico", "proveedor"})), None)
            r = c.request(op.metodo, url(op), headers=cabecera(papel) if papel else {})
            self.assertEqual(r.status_code, 501, op.id)
            validador.validate(r.json())
            self.assertEqual(r.json()["detalles"]["operacion"], op.id)

    def test_el_contrato_se_puede_descargar(self):
        r = cliente(self.app).get("/contrato/openapi.yaml")
        self.assertEqual(r.status_code, 200)
        self.assertIn("openapi: 3.1.0", r.text)


if __name__ == "__main__":
    unittest.main()
