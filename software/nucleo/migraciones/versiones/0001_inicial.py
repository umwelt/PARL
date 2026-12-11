# SPDX-License-Identifier: AGPL-3.0-or-later
"""Esquema inicial: catálogo, estado del servicio y auditoría, con seguridad por fila.

Revisión: 0001
Anterior: ninguna

Reglas de acceso (ver `software/02-modelo-de-datos.md` y `08-privacidad-y-seguridad.md`):

- El servidor trabaja con el papel `parl_app`, que no es propietario de las tablas.
- Cada transacción declara quién llama con `parl.papel` y `parl.negocio_id`.
- Sin esos valores, las políticas solo dejan ver lo público.
- La seguridad por fila se fuerza también para el propietario de las tablas.
"""

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

TABLAS = ("negocio", "negocio_privado", "producto", "suspension_servicio", "auditoria")


def upgrade() -> None:
    op.execute("""
    DO $$ BEGIN
        IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'parl_app') THEN
            CREATE ROLE parl_app NOLOGIN;
        END IF;
    END $$;
    """)

    # Quién llama, según lo que declara la transacción. Cadena vacía equivale a nadie.
    op.execute("""
    CREATE FUNCTION parl_papel() RETURNS text LANGUAGE sql STABLE AS
    $$ SELECT coalesce(nullif(current_setting('parl.papel', true), ''), 'publico') $$;
    """)
    op.execute("""
    CREATE FUNCTION parl_negocio() RETURNS uuid LANGUAGE sql STABLE AS
    $$ SELECT nullif(current_setting('parl.negocio_id', true), '')::uuid $$;
    """)

    op.execute("""
    CREATE TABLE negocio (
        id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
        nombre_comercial text NOT NULL CHECK (length(nombre_comercial) BETWEEN 1 AND 120),
        titular text NOT NULL,
        direccion text NOT NULL,
        referencias text,
        lat double precision CHECK (lat BETWEEN -90 AND 90),
        lon double precision CHECK (lon BETWEEN -180 AND 180),
        abierto boolean NOT NULL DEFAULT false,
        minutos_de_preparacion integer NOT NULL DEFAULT 20
            CHECK (minutos_de_preparacion BETWEEN 0 AND 240),
        activo boolean NOT NULL DEFAULT true,
        creado_en timestamptz NOT NULL DEFAULT now()
    );
    COMMENT ON TABLE negocio IS 'Datos públicos de un negocio. Lo fiscal va en negocio_privado.';
    """)

    op.execute("""
    CREATE TABLE negocio_privado (
        negocio_id uuid PRIMARY KEY REFERENCES negocio(id) ON DELETE CASCADE,
        razon_social text NOT NULL,
        registro_de_contribuyentes text,
        beneficiario_en_pasarela text,
        telefono_de_contacto text,
        actualizado_en timestamptz NOT NULL DEFAULT now()
    );
    COMMENT ON TABLE negocio_privado IS 'Solo visible para el propio negocio y la coordinación.';
    """)

    op.execute("""
    CREATE TABLE producto (
        id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
        negocio_id uuid NOT NULL REFERENCES negocio(id) ON DELETE CASCADE,
        nombre text NOT NULL CHECK (length(nombre) BETWEEN 1 AND 120),
        descripcion text,
        precio integer NOT NULL CHECK (precio >= 0),
        disponible boolean NOT NULL DEFAULT true,
        alergenos text[] NOT NULL DEFAULT '{}',
        es_alcohol boolean NOT NULL DEFAULT false,
        orden integer NOT NULL DEFAULT 0,
        creado_en timestamptz NOT NULL DEFAULT now()
    );
    COMMENT ON COLUMN producto.precio IS 'Centavos, con impuestos.';
    CREATE INDEX producto_por_negocio ON producto (negocio_id, orden, nombre);
    """)

    op.execute("""
    CREATE TABLE suspension_servicio (
        id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        estado text NOT NULL CHECK (estado IN ('normal', 'reducido', 'suspendido')),
        motivo text CHECK (motivo IN ('lluvia', 'inundacion', 'inseguridad', 'evento',
                                      'falta_de_personal', 'falla_tecnica', 'otro')),
        nota text,
        minutos_adicionales integer NOT NULL DEFAULT 0 CHECK (minutos_adicionales BETWEEN 0 AND 240),
        decidida_por text NOT NULL,
        desde timestamptz NOT NULL DEFAULT now(),
        CHECK (estado = 'normal' OR motivo IS NOT NULL)
    );
    COMMENT ON TABLE suspension_servicio IS
        'Historial de cambios del estado del servicio. El estado actual es la última fila.';
    """)

    op.execute("""
    CREATE TABLE auditoria (
        id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        momento timestamptz NOT NULL DEFAULT now(),
        autor text NOT NULL,
        accion text NOT NULL,
        recurso text NOT NULL,
        detalles jsonb NOT NULL DEFAULT '{}'
    );
    CREATE INDEX auditoria_por_momento ON auditoria (momento);

    CREATE FUNCTION auditoria_inmutable() RETURNS trigger LANGUAGE plpgsql AS
    $$ BEGIN RAISE EXCEPTION 'La auditoría no se modifica ni se borra'; END $$;

    CREATE TRIGGER auditoria_sin_cambios BEFORE UPDATE OR DELETE ON auditoria
        FOR EACH ROW EXECUTE FUNCTION auditoria_inmutable();
    CREATE TRIGGER auditoria_sin_vaciado BEFORE TRUNCATE ON auditoria
        FOR EACH STATEMENT EXECUTE FUNCTION auditoria_inmutable();
    """)

    for tabla in TABLAS:
        op.execute(f"ALTER TABLE {tabla} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")

    op.execute("""
    -- negocio: lo ve cualquiera si está activo. Lo gestiona la coordinación;
    -- el propio negocio puede actualizar su fila.
    CREATE POLICY negocio_ver ON negocio FOR SELECT
        USING (activo OR parl_papel() IN ('coordinacion', 'vigilancia') OR id = parl_negocio());
    CREATE POLICY negocio_crear ON negocio FOR INSERT
        WITH CHECK (parl_papel() = 'coordinacion');
    CREATE POLICY negocio_cambiar ON negocio FOR UPDATE
        USING (parl_papel() = 'coordinacion' OR (parl_papel() = 'negocio' AND id = parl_negocio()))
        WITH CHECK (parl_papel() = 'coordinacion' OR (parl_papel() = 'negocio' AND id = parl_negocio()));
    CREATE POLICY negocio_borrar ON negocio FOR DELETE
        USING (parl_papel() = 'coordinacion');

    -- negocio_privado: solo el propio negocio y la coordinación.
    CREATE POLICY negocio_privado_todo ON negocio_privado FOR ALL
        USING (parl_papel() = 'coordinacion'
               OR (parl_papel() = 'negocio' AND negocio_id = parl_negocio()))
        WITH CHECK (parl_papel() = 'coordinacion'
                    OR (parl_papel() = 'negocio' AND negocio_id = parl_negocio()));

    -- producto: el menú es público. Lo cambia su negocio o la coordinación.
    CREATE POLICY producto_ver ON producto FOR SELECT USING (true);
    CREATE POLICY producto_crear ON producto FOR INSERT
        WITH CHECK (parl_papel() = 'coordinacion'
                    OR (parl_papel() = 'negocio' AND negocio_id = parl_negocio()));
    CREATE POLICY producto_cambiar ON producto FOR UPDATE
        USING (parl_papel() = 'coordinacion'
               OR (parl_papel() = 'negocio' AND negocio_id = parl_negocio()))
        WITH CHECK (parl_papel() = 'coordinacion'
                    OR (parl_papel() = 'negocio' AND negocio_id = parl_negocio()));
    CREATE POLICY producto_borrar ON producto FOR DELETE
        USING (parl_papel() = 'coordinacion'
               OR (parl_papel() = 'negocio' AND negocio_id = parl_negocio()));

    -- estado del servicio: público. Lo cambian despacho y coordinación.
    CREATE POLICY servicio_ver ON suspension_servicio FOR SELECT USING (true);
    CREATE POLICY servicio_cambiar ON suspension_servicio FOR INSERT
        WITH CHECK (parl_papel() IN ('despacho', 'coordinacion'));

    -- auditoría: cualquiera anota. La leen vigilancia y coordinación.
    CREATE POLICY auditoria_anotar ON auditoria FOR INSERT WITH CHECK (true);
    CREATE POLICY auditoria_leer ON auditoria FOR SELECT
        USING (parl_papel() IN ('vigilancia', 'coordinacion'));
    """)

    op.execute("""
    GRANT SELECT, INSERT, UPDATE, DELETE ON negocio, negocio_privado, producto TO parl_app;
    GRANT SELECT, INSERT ON suspension_servicio, auditoria TO parl_app;
    GRANT EXECUTE ON FUNCTION parl_papel(), parl_negocio() TO parl_app;
    """)


def downgrade() -> None:
    for tabla in reversed(TABLAS):
        op.execute(f"DROP TABLE {tabla} CASCADE")
    op.execute("DROP FUNCTION auditoria_inmutable()")
    op.execute("DROP FUNCTION parl_negocio()")
    op.execute("DROP FUNCTION parl_papel()")
    # El papel parl_app no se elimina: puede estar en uso en otra base de datos.
