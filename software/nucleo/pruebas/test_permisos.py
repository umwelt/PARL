# SPDX-License-Identifier: AGPL-3.0-or-later
"""Los permisos de cada operación son los que declara el contrato."""

import time
import unittest

import jwt

from parl import contrato, identidad

from .comun import SECRETO, cabecera, cliente, nueva_app, url


class Permisos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app = nueva_app()
        cls.addClassCleanup(app.state.bd.cerrar)
        cls.c = cliente(app)
        cls.operaciones = contrato.operaciones()

    def test_sin_sesion_solo_entra_lo_publico(self):
        for op in self.operaciones:
            if op.con_firma:
                continue
            r = self.c.request(op.metodo, url(op))
            if op.publica:
                self.assertNotIn(r.status_code, (401, 403), op.id)
            else:
                self.assertEqual(r.status_code, 401, op.id)
                self.assertEqual(r.json()["codigo"], "sin_sesion")

    def test_cada_papel_entra_solo_donde_el_contrato_lo_permite(self):
        comprobaciones = 0
        for op in self.operaciones:
            if op.publica or op.con_firma:
                continue
            for papel in sorted(identidad.PAPELES):
                r = self.c.request(op.metodo, url(op), headers=cabecera(papel))
                if papel in op.papeles:
                    self.assertNotIn(r.status_code, (401, 403), f"{op.id} con {papel}")
                else:
                    self.assertEqual(r.status_code, 403, f"{op.id} con {papel}")
                comprobaciones += 1
        self.assertGreater(comprobaciones, 400)

    def test_un_aviso_de_proveedor_no_se_procesa_sin_verificar_la_firma(self):
        avisos = [op for op in self.operaciones if op.con_firma]
        self.assertEqual(len(avisos), 3)
        for op in avisos:
            for cabeceras in ({}, {"X-PARL-Firma": "inventada"}, cabecera("coordinacion")):
                r = self.c.request(op.metodo, url(op), headers=cabeceras, json={"pago": "confirmado"})
                self.assertEqual(r.status_code, 501, op.id)

    def test_una_sesion_caducada_no_entra(self):
        token = jwt.encode({"sub": "x", "papel": "despacho", "exp": int(time.time()) - 10},
                           SECRETO, algorithm="HS256")
        r = self.c.put("/api/v1/zona/servicio", headers={"Authorization": f"Bearer {token}"},
                       json={"estado": "suspendido", "motivo": "lluvia"})
        self.assertEqual(r.status_code, 401)
        self.assertEqual(r.json()["codigo"], "sesion_caducada")

    def test_una_sesion_firmada_con_otro_secreto_no_entra(self):
        token = identidad.emitir("otro-secreto-distinto-0123456789abcdef", "x", "coordinacion")
        r = self.c.get("/api/v1/personas-reparto", headers={"Authorization": f"Bearer {token}"})
        self.assertEqual(r.status_code, 401)

    def test_una_sesion_sin_algoritmo_no_entra(self):
        token = jwt.encode({"sub": "x", "papel": "coordinacion", "exp": int(time.time()) + 60},
                           None, algorithm="none")
        r = self.c.get("/api/v1/personas-reparto", headers={"Authorization": f"Bearer {token}"})
        self.assertEqual(r.status_code, 401)

    def test_un_papel_inventado_no_entra(self):
        token = jwt.encode({"sub": "x", "papel": "administrador", "exp": int(time.time()) + 60},
                           SECRETO, algorithm="HS256")
        r = self.c.get("/api/v1/personas-reparto", headers={"Authorization": f"Bearer {token}"})
        self.assertEqual(r.status_code, 401)

    def test_negocio_y_reparto_exigen_vinculo(self):
        with self.assertRaises(ValueError):
            identidad.emitir(SECRETO, "x", "negocio")
        with self.assertRaises(ValueError):
            identidad.emitir(SECRETO, "x", "reparto")
        token = jwt.encode({"sub": "x", "papel": "negocio", "exp": int(time.time()) + 60},
                           SECRETO, algorithm="HS256")
        r = self.c.get("/api/v1/pedidos", headers={"Authorization": f"Bearer {token}"})
        self.assertEqual(r.status_code, 401)

    def test_no_se_emiten_sesiones_publicas(self):
        with self.assertRaises(ValueError):
            identidad.emitir(SECRETO, "x", "publico")


if __name__ == "__main__":
    unittest.main()
