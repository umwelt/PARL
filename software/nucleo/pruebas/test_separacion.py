# SPDX-License-Identifier: AGPL-3.0-or-later
"""Separación entre negocios en la base de datos (requisito negativo N1).

Estas pruebas hablan directamente con la base de datos, sin pasar por la API,
para comprobar que la separación no depende de que cada consulta lleve su filtro.
"""

import unittest

from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from parl.bd import ejemplo
from parl.identidad import ANONIMA, PAPELES, Sesion

from .comun import COORDINACION, nueva_bd, vaciar


class Separacion(unittest.TestCase):
    def setUp(self):
        self.bd = nueva_bd()
        vaciar(self.bd)
        self.a, self.b = ejemplo.sembrar(self.bd)
        self.negocio_a = Sesion("persona-a", "negocio", negocio_id=self.a)

    def tearDown(self):
        self.bd.cerrar()

    def contar(self, sesion, consulta, **parametros) -> int:
        with self.bd.transaccion(sesion) as con:
            return con.execute(text(consulta), parametros).scalar_one()

    def test_un_negocio_solo_ve_sus_datos_privados(self):
        with self.bd.transaccion(self.negocio_a) as con:
            filas = con.execute(text("SELECT negocio_id FROM negocio_privado")).all()
        self.assertEqual([str(f.negocio_id) for f in filas], [self.a])

    def test_pedir_los_datos_privados_de_otro_no_devuelve_nada(self):
        n = self.contar(self.negocio_a,
                        "SELECT count(*) FROM negocio_privado WHERE negocio_id = :b", b=self.b)
        self.assertEqual(n, 0)

    def test_solo_el_negocio_y_la_coordinacion_ven_datos_privados(self):
        for papel in sorted(PAPELES | {"publico"}):
            sesion = ANONIMA if papel == "publico" else Sesion("x", papel, negocio_id=None)
            n = self.contar(sesion, "SELECT count(*) FROM negocio_privado")
            self.assertEqual(n, 2 if papel == "coordinacion" else 0, papel)

    def test_un_papel_sin_negocio_no_ve_datos_privados(self):
        """Una sesión de negocio sin vínculo no debe ver nada, ni siquiera por error."""
        n = self.contar(Sesion("x", "negocio"), "SELECT count(*) FROM negocio_privado")
        self.assertEqual(n, 0)

    def test_un_negocio_no_puede_cambiar_los_productos_de_otro(self):
        with self.bd.transaccion(self.negocio_a) as con:
            ajenos = con.execute(text("UPDATE producto SET precio = 1 WHERE negocio_id = :b"),
                                 {"b": self.b}).rowcount
            propios = con.execute(text("UPDATE producto SET precio = precio WHERE negocio_id = :a"),
                                  {"a": self.a}).rowcount
            borrados = con.execute(text("DELETE FROM producto WHERE negocio_id = :b"),
                                   {"b": self.b}).rowcount
        self.assertEqual((ajenos, propios, borrados), (0, 3, 0))
        n = self.contar(COORDINACION,
                        "SELECT count(*) FROM producto WHERE negocio_id = :b AND precio > 1", b=self.b)
        self.assertEqual(n, 3)

    def test_un_negocio_no_puede_crear_productos_a_nombre_de_otro(self):
        with self.assertRaises(DBAPIError):
            with self.bd.transaccion(self.negocio_a) as con:
                con.execute(text("INSERT INTO producto (negocio_id, nombre, precio)"
                                 " VALUES (:b, 'Intruso', 100)"), {"b": self.b})

    def test_un_negocio_no_puede_pasar_un_producto_suyo_a_otro(self):
        with self.assertRaises(DBAPIError):
            with self.bd.transaccion(self.negocio_a) as con:
                con.execute(text("UPDATE producto SET negocio_id = :b WHERE negocio_id = :a"),
                            {"a": self.a, "b": self.b})

    def test_un_negocio_no_puede_cambiar_ni_borrar_a_otro(self):
        with self.bd.transaccion(self.negocio_a) as con:
            cambiados = con.execute(text("UPDATE negocio SET abierto = false WHERE id = :b"),
                                    {"b": self.b}).rowcount
            borrados = con.execute(text("DELETE FROM negocio")).rowcount
        self.assertEqual((cambiados, borrados), (0, 0))

    def test_el_publico_no_puede_escribir_en_el_catalogo(self):
        with self.bd.transaccion(ANONIMA) as con:
            n = con.execute(text("UPDATE producto SET precio = 0")).rowcount
        self.assertEqual(n, 0)
        with self.assertRaises(DBAPIError):
            with self.bd.transaccion(ANONIMA) as con:
                con.execute(text("INSERT INTO negocio (nombre_comercial, titular, direccion)"
                                 " VALUES ('x', 'x', 'x')"))

    def test_la_sesion_no_se_filtra_entre_transacciones(self):
        """El papel declarado dura lo que dura la transacción."""
        self.contar(COORDINACION, "SELECT count(*) FROM negocio_privado")
        with self.bd.motor.begin() as con:
            con.execute(text("SET LOCAL ROLE parl_app"))
            papel = con.execute(text("SELECT parl_papel()")).scalar_one()
            n = con.execute(text("SELECT count(*) FROM negocio_privado")).scalar_one()
        self.assertEqual((papel, n), ("publico", 0))

    def test_la_seguridad_por_fila_esta_forzada_en_todas_las_tablas(self):
        with self.bd.motor.begin() as con:
            filas = con.execute(text(
                "SELECT relname, relrowsecurity, relforcerowsecurity FROM pg_class"
                " WHERE relnamespace = 'public'::regnamespace AND relkind = 'r'"
                " AND relname <> 'parl_migraciones'")).all()
        self.assertGreaterEqual(len(filas), 5)
        for fila in filas:
            self.assertTrue(fila.relrowsecurity and fila.relforcerowsecurity, fila.relname)

    def test_el_papel_del_servidor_no_puede_saltarse_las_reglas(self):
        with self.bd.motor.begin() as con:
            fila = con.execute(text("SELECT rolsuper, rolbypassrls, rolcreaterole, rolcreatedb"
                                    " FROM pg_roles WHERE rolname = 'parl_app'")).one()
        self.assertEqual(tuple(fila), (False, False, False, False))
        with self.assertRaises(DBAPIError):
            with self.bd.transaccion(COORDINACION) as con:
                con.execute(text("ALTER TABLE negocio_privado DISABLE ROW LEVEL SECURITY"))


class AuditoriaInmutable(unittest.TestCase):
    def setUp(self):
        self.bd = nueva_bd()
        from parl import auditoria
        with self.bd.transaccion(COORDINACION) as con:
            auditoria.anotar(con, COORDINACION, "prueba", "ninguno", dato="á")

    def tearDown(self):
        self.bd.cerrar()

    def test_no_se_puede_cambiar_ni_borrar_ni_vaciar(self):
        for sentencia in ("UPDATE auditoria SET autor = 'otro'", "DELETE FROM auditoria",
                          "TRUNCATE auditoria"):
            with self.assertRaises(DBAPIError, msg=sentencia):
                with self.bd.transaccion(COORDINACION) as con:
                    con.execute(text(sentencia))

    def test_tampoco_el_propietario_de_la_tabla(self):
        for sentencia in ("UPDATE auditoria SET autor = 'otro'", "DELETE FROM auditoria",
                          "TRUNCATE auditoria"):
            with self.assertRaises(DBAPIError, msg=sentencia):
                with self.bd.motor.begin() as con:
                    con.execute(text("SELECT set_config('parl.papel', 'coordinacion', true)"))
                    con.execute(text(sentencia))

    def test_solo_la_leen_vigilancia_y_coordinacion(self):
        for papel in sorted(PAPELES | {"publico"}):
            sesion = ANONIMA if papel == "publico" else Sesion("x", papel)
            with self.bd.transaccion(sesion) as con:
                n = con.execute(text("SELECT count(*) FROM auditoria")).scalar_one()
            if papel in ("vigilancia", "coordinacion"):
                self.assertGreater(n, 0, papel)
            else:
                self.assertEqual(n, 0, papel)

    def test_un_cambio_fallido_no_deja_rastro_ni_cambio(self):
        from parl import auditoria
        with self.bd.transaccion(COORDINACION) as con:
            antes = con.execute(text("SELECT count(*) FROM auditoria")).scalar_one()
        with self.assertRaises(ZeroDivisionError):
            with self.bd.transaccion(COORDINACION) as con:
                auditoria.anotar(con, COORDINACION, "a_medias", "ninguno")
                1 / 0
        with self.bd.transaccion(COORDINACION) as con:
            despues = con.execute(text("SELECT count(*) FROM auditoria")).scalar_one()
        self.assertEqual(antes, despues)


class Migraciones(unittest.TestCase):
    def test_bajar_y_volver_a_subir(self):
        from parl import bd as modulo_bd
        from .comun import url_de_pruebas
        url = url_de_pruebas()
        modulo_bd.migrar(url, "base")
        motor = nueva_bd()
        try:
            with motor.motor.begin() as con:
                n = con.execute(text("SELECT count(*) FROM pg_class WHERE relkind = 'r'"
                                     " AND relnamespace = 'public'::regnamespace"
                                     " AND relname <> 'parl_migraciones'")).scalar_one()
            self.assertEqual(n, 0)
        finally:
            motor.cerrar()
        modulo_bd.migrar(url)


if __name__ == "__main__":
    unittest.main()
