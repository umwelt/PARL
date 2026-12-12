---
resumen: "Cómo instalar, configurar y probar el servidor de una zona, y qué hace hoy."
modulo: software
tipo: guia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Núcleo

Servidor de una zona de PARL. Expone la API definida en [`../api/openapi.yaml`](../api/openapi.yaml).

> **Estado:** hito H0 completo. El servidor registra todas las rutas del contrato, aplica sus permisos y guarda sus datos en PostgreSQL con separación por negocio. Cuatro operaciones hacen algo; el resto responde 501. Todavía no gestiona pedidos.

## Qué hay

| Pieza | Archivo | Qué hace |
|---|---|---|
| Contrato | `parl/contrato.py` | Lee la especificación y lista operaciones y papeles |
| Aplicación | `parl/app.py` | Registra una ruta por cada operación del contrato. Lo no implementado responde 501 |
| Sesiones | `parl/identidad.py` | Tokens firmados con papel y vínculo. Los permisos salen del campo `x-papeles` |
| Errores | `parl/errores.py` | Todas las respuestas de error usan el esquema `Problema` |
| Configuración | `parl/config.py` | Datos de la zona desde TOML; secretos desde el entorno |
| Base de datos | `parl/bd/` | Transacciones en nombre de una sesión, migraciones y datos de ejemplo |
| Migraciones | `migraciones/` | Esquema y políticas de seguridad por fila |
| Zona | `parl/zona.py` | `GET /zona` y `PUT /zona/servicio` |
| Catálogo | `parl/catalogo.py` | `GET /negocios` y `GET /negocios/{id}/productos` |
| Auditoría | `parl/auditoria.py` | Quién cambió qué. Se escribe en la misma transacción que el cambio y no admite modificaciones |
| Adaptadores | `parl/adaptadores/` | Interfaces de pasarela, flota y mensajería, con simuladores |

## Operaciones

| Estado | Cantidad | Cuáles |
|---|---|---|
| Implementadas | 4 | `obtenerZona`, `cambiarEstadoServicio`, `listarNegocios`, `listarProductos` |
| Con permisos aplicados y respuesta 501 | 112 | El resto del contrato |
| Avisos de proveedores, que responden 501 hasta que exista la verificación de firma | 3 | `recibirAvisoDePasarela`, `recibirAvisoDeFlota`, `recibirAvisoDeMensajeria` |

## Uso

Requiere Python 3.12 o posterior y PostgreSQL 16 o posterior.

```
cd software/nucleo
pip install -e ".[pruebas]"

createdb parl
export PARL_BD="postgresql+psycopg://usuario:clave@127.0.0.1:5432/parl"
export PARL_SECRETO_DE_SESION="$(python3 -c 'import secrets; print(secrets.token_urlsafe(48))')"

PARL_BD_MIGRACIONES="$PARL_BD" python3 -m alembic upgrade head
python3 -m parl.bd.ejemplo          # opcional: dos negocios inventados
python3 -m uvicorn --factory parl.app:crear_app

curl localhost:8000/api/v1/negocios
```

Una sesión para desarrollo:

```
python3 -m parl.identidad --papel despacho
python3 -m parl.identidad --papel negocio --negocio-id 00000000-0000-4000-8000-000000000001
```

| Variable | Uso | Por defecto |
|---|---|---|
| `PARL_BD` | Dirección de la base de datos para el servidor | Ninguno. Sin ella, el servidor no arranca |
| `PARL_BD_MIGRACIONES` | Dirección para aplicar migraciones, con el usuario propietario | Ninguno |
| `PARL_SECRETO_DE_SESION` | Firma de las sesiones. Mínimo 32 caracteres | Ninguno. Sin él, el servidor no arranca |
| `PARL_ZONA` | Ruta del archivo de configuración de la zona | `software/zona.ejemplo.toml` |
| `PARL_CONTRATO` | Ruta de la especificación | `software/api/openapi.yaml` |
| `PARL_MINUTOS_DE_SESION` | Duración de una sesión | 60 |

## Separación entre negocios

La separación se impone en la base de datos, no en cada consulta.

| Medida | Detalle |
|---|---|
| Papel sin privilegios | Cada transacción cambia al papel `parl_app`, que no es propietario de las tablas ni puede saltarse las políticas |
| Quién llama | La transacción declara `parl.papel` y `parl.negocio_id`, y las políticas de cada tabla los leen |
| Sin declarar, lo mínimo | Una transacción sin esos valores cuenta como público |
| Forzada | La seguridad por fila se aplica también al propietario de las tablas |
| Datos privados aparte | Lo fiscal de un negocio está en `negocio_privado`, visible solo para él y para la coordinación |

Para producción, el servidor debe conectarse con un usuario propio que solo sea miembro de `parl_app`, distinto del propietario que aplica las migraciones.

## Pruebas

Necesitan un servidor PostgreSQL. Cada ejecución crea una base de datos nueva y la elimina al terminar.

```
cd software/nucleo
export PARL_BD_PRUEBAS="postgresql+psycopg://postgres@127.0.0.1:5432/postgres"
python3 -m unittest discover -s pruebas -t .
```

Sin `PARL_BD_PRUEBAS`, las pruebas que usan la base de datos se omiten. Con `PARL_EXIGIR_BD=1`, como en la integración continua, fallan.

| Archivo | Comprueba |
|---|---|
| `test_contrato.py` | La especificación es válida. Cada operación del contrato está en el servidor y el servidor no expone nada más bajo `/api/v1` |
| `test_permisos.py` | Cada papel entra solo donde el contrato lo permite, en todas las operaciones. Los avisos de proveedores no se procesan sin verificar la firma. Sesiones caducadas, falsificadas o sin vínculo no entran |
| `test_zona.py` | Respuestas conformes a los esquemas, registro de auditoría, estado que sobrevive a un reinicio, validación de datos, configuración |
| `test_catalogo.py` | Negocios y productos conformes a los esquemas, sin datos privados en la respuesta pública |
| `test_separacion.py` | Requisito negativo N1 contra la base de datos: un negocio no ve ni cambia lo de otro. Auditoría inmutable. Migración reversible |
| `test_adaptadores.py` | Interfaces y simuladores. Incluye los requisitos negativos N3 (el canal no recibe la venta) y N8 (sin consentimiento no sale una promoción) |

## Cómo añadir una operación

1. Si cambia el comportamiento, cambiar primero `../api/openapi.yaml`.
2. Escribir la función en el módulo que corresponda y devolverla por su `operationId`, como hace `parl/catalogo.py`. Toda consulta va dentro de `bd.transaccion(sesion)`.
3. Si hay una tabla nueva, añadir una migración con sus políticas de seguridad por fila y una prueba en `test_separacion.py`.
4. Añadir el módulo en `crear_app`.
5. Probar la respuesta contra el esquema del contrato.

No hay que declarar la ruta ni los permisos: salen del contrato. Una operación que no esté en el contrato impide arrancar el servidor.

## Límites conocidos

| Límite | Cuándo se resuelve |
|---|---|
| El alta de negocios y productos está en el contrato pero sin implementar: se cargan por base de datos | H1 |
| El acceso por código al teléfono está en el contrato pero sin implementar: las sesiones se emiten por línea de comandos | H1 |
| Sin PostGIS: la ubicación se guarda como latitud y longitud | Cuando haga falta el polígono de la zona, en H1 |
| El trigger de auditoría impide cambios, pero quien administra la base de datos puede quitarlo | Copia de la auditoría fuera del servidor, en el despliegue |
| Las claves de integración (`X-PARL-Clave`) no se aceptan todavía | H9 |
| Sin límites de uso por dirección | Antes de exponer el servidor a internet |
| Sin revocación de sesiones ni segundo factor | Con el acceso por código |
| Sin paginación ni claves de idempotencia | Con las primeras listas y altas, en H1 |

No debe exponerse a internet en este estado.
