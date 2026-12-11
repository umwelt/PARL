# Núcleo

Servidor de una zona de PARL. Expone la API definida en [`../api/openapi.yaml`](../api/openapi.yaml).

> **Estado:** hito H0, primera parte. El servidor arranca, registra todas las rutas del contrato y aplica sus permisos. Solo dos operaciones hacen algo; el resto responde 501. No hay base de datos todavía.

## Qué hay

| Pieza | Archivo | Qué hace |
|---|---|---|
| Contrato | `parl/contrato.py` | Lee la especificación y lista operaciones y papeles |
| Aplicación | `parl/app.py` | Registra una ruta por cada operación del contrato. Lo no implementado responde 501 |
| Sesiones | `parl/identidad.py` | Tokens firmados con papel y vínculo. Los permisos salen del campo `x-papeles` |
| Errores | `parl/errores.py` | Todas las respuestas de error usan el esquema `Problema` |
| Configuración | `parl/config.py` | Datos de la zona desde TOML; secretos desde el entorno |
| Zona | `parl/zona.py` | `GET /zona` y `PUT /zona/servicio` |
| Auditoría | `parl/auditoria.py` | Quién cambió qué. En memoria por ahora |
| Adaptadores | `parl/adaptadores/` | Interfaces de pasarela, flota y mensajería, con simuladores |

## Operaciones

| Estado | Cantidad | Cuáles |
|---|---|---|
| Implementadas | 2 | `obtenerZona`, `cambiarEstadoServicio` |
| Con permisos aplicados y respuesta 501 | 29 | El resto del contrato |

## Uso

Requiere Python 3.12 o posterior.

```
cd software/nucleo
pip install -e ".[pruebas]"

export PARL_SECRETO_DE_SESION="$(python3 -c 'import secrets; print(secrets.token_urlsafe(48))')"
python3 -m uvicorn --factory parl.app:crear_app

curl localhost:8000/api/v1/zona
```

Una sesión para desarrollo:

```
python3 -m parl.identidad --papel despacho
python3 -m parl.identidad --papel negocio --negocio-id 00000000-0000-4000-8000-000000000001
```

| Variable | Uso | Por defecto |
|---|---|---|
| `PARL_SECRETO_DE_SESION` | Firma de las sesiones. Mínimo 32 caracteres | Ninguno. Sin él, el servidor no arranca |
| `PARL_ZONA` | Ruta del archivo de configuración de la zona | `software/zona.ejemplo.toml` |
| `PARL_CONTRATO` | Ruta de la especificación | `software/api/openapi.yaml` |
| `PARL_MINUTOS_DE_SESION` | Duración de una sesión | 60 |

## Pruebas

```
cd software/nucleo
python3 -m unittest discover -s pruebas -t .
```

| Archivo | Comprueba |
|---|---|
| `test_contrato.py` | La especificación es válida. Cada operación del contrato está en el servidor y el servidor no expone nada más bajo `/api/v1` |
| `test_permisos.py` | Cada papel entra solo donde el contrato lo permite, en las 31 operaciones. Sesiones caducadas, falsificadas o sin vínculo no entran |
| `test_zona.py` | Respuestas conformes a los esquemas, registro de auditoría, validación de datos, configuración |
| `test_adaptadores.py` | Interfaces y simuladores. Incluye los requisitos negativos N3 (el canal no recibe la venta) y N8 (sin consentimiento no sale una promoción) |

## Cómo añadir una operación

1. Si cambia el comportamiento, cambiar primero `../api/openapi.yaml`.
2. Escribir la función en el módulo que corresponda y devolverla por su `operationId`, como hace `parl/zona.py`.
3. Añadir el módulo en `crear_app`.
4. Probar la respuesta contra el esquema del contrato.

No hay que declarar la ruta ni los permisos: salen del contrato. Una operación que no esté en el contrato impide arrancar el servidor.

## Límites conocidos

| Límite | Cuándo se resuelve |
|---|---|
| Sin base de datos: el estado del servicio y la auditoría se pierden al reiniciar | Segunda parte de H0 |
| Sin separación por negocio en datos, porque aún no hay datos | Segunda parte de H0, con seguridad por fila |
| Sin acceso por código al teléfono: las sesiones se emiten por línea de comandos | Requiere añadir las operaciones al contrato (API 0.2) |
| Las claves de integración (`X-PARL-Clave`) no se aceptan todavía | H9 |
| Sin límites de uso por dirección | Antes de exponer el servidor a internet |
| Sin revocación de sesiones | Con la base de datos |

No debe exponerse a internet en este estado.
