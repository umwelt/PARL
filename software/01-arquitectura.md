---
resumen: "Arquitectura del sistema: componentes, tecnología, despliegue por zona y modo degradado."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 01. Arquitectura

## Vista general

```mermaid
flowchart LR
    C[Cliente] -->|web o mensajería| CP[Canal de pedidos]
    N[Negocio] -->|panel o punto de venta| CP
    CP --> API((API de PARL))
    D[Despacho] --> API
    R[App de reparto] --> API
    API --> BD[(PostgreSQL)]
    API --> PAS[Pasarela de pagos]
    API --> FE[Flota externa]
    API --> MSG[Mensajería]
    PAS -->|abona la venta| N
    PAS -->|abona el envío| Q[Quien reparte]
```

Todo pasa por la API. Los componentes de cara a las personas no acceden a la base de datos ni hablan entre sí por otra vía.

## Componentes

### Núcleo

Un solo servicio en Python que expone la API y contiene las reglas del dominio: pedidos, entregas, turnos, pagos, incidencias e indicadores. Se organiza por módulos internos con límites claros, no por microservicios. Una zona tiene decenas de negocios y pocos cientos de pedidos al día: no necesita más.

| Módulo interno | Responsabilidad |
|---|---|
| `catalogo` | Negocios, menús, horarios, zona de entrega |
| `pedidos` | Carrito, cotización, pedido y su ciclo de vida |
| `entregas` | Solicitud de reparto, asignación, seguimiento, prueba de entrega |
| `flota` | Personas que reparten, turnos, pausas, vehículos, documentos |
| `pagos` | Intenciones de pago divididas, reembolsos, efectivo, propinas |
| `incidencias` | Registro, responsabilidad, compensación |
| `seguridad_vial` | Reportes de incidente, suspensión del servicio por clima |
| `consentimientos` | Aceptaciones de promociones y de avisos |
| `indicadores` | Cálculo y exportación |
| `auditoria` | Registro de accesos y de decisiones |
| `identidad` | Cuentas, papeles y permisos |

### Canal de pedidos

- **Web:** una aplicación ligera que funciona en un teléfono básico, sin instalar nada. Una página por negocio y una portada de la zona.
- **Mensajería:** un flujo de pedido por WhatsApp que termina en un enlace de confirmación y pago. El pedido se registra en el mismo sistema.
- **Panel del negocio:** aceptar pedidos, marcar listo, ver sus datos, exportarlos.

### Despacho

Una aplicación web para quien coordina: mapa de la zona, cola de entregas, personas en turno, alertas, registro de incidencias y botón de suspensión del servicio.

### Aplicación de reparto

Aplicación web instalable en el teléfono. Se elige web antes que nativa para no depender de tiendas de aplicaciones y porque cada zona la sirve desde su propia instalación. Funciona con conexión intermitente: guarda en el teléfono las entregas en curso y sincroniza al recuperar señal.

### Integraciones

Adaptadores con una interfaz fija cada uno. Cambiar de proveedor es escribir otro adaptador, sin tocar el núcleo. Ver documento 07.

## Tecnología

| Capa | Elección | Motivo |
|---|---|---|
| Lenguaje del servidor | Python 3.12 o posterior | Decisión del mantenedor; coherente con el modelo y el validador ya escritos |
| Marco web | FastAPI | Genera y valida contra OpenAPI; tipado |
| Base de datos | PostgreSQL con PostGIS | Datos relacionales, geografía de la zona, seguridad por fila |
| Migraciones | Alembic | Estándar con SQLAlchemy |
| Tareas en segundo plano | Cola en PostgreSQL al inicio | Evita un servicio más. Se cambia si el volumen lo pide |
| Tiempo real | Eventos enviados por el servidor (SSE) | Suficiente para seguimiento y despacho; más simple que un canal bidireccional |
| Aplicaciones web | Por decidir al construir | La API no las condiciona |
| Mapas | OpenStreetMap | Sin costo por uso ni dependencia de un proveedor |
| Despliegue | Contenedores, un solo servidor por zona | Barato y reproducible |

## Despliegue

Una instalación por zona.

```mermaid
flowchart TB
    subgraph Zona A
      A1[Núcleo] --- A2[(Base de datos)]
    end
    subgraph Zona B
      B1[Núcleo] --- B2[(Base de datos)]
    end
    REPO[Repositorio PARL] -.->|mismo código| A1
    REPO -.->|mismo código| B1
```

- Cada zona tiene su servidor, su base de datos y su dominio.
- No existe un servidor central de PARL. El proyecto publica código, no opera datos.
- La configuración local va en un archivo (`zona.ejemplo.toml`) y en variables de entorno para los secretos.
- Requisitos orientativos: un servidor pequeño, copias de seguridad diarias cifradas fuera del servidor y un dominio con certificado.

Una zona que no quiera administrar un servidor puede contratar el alojamiento. Quien lo aloje es un encargado del tratamiento de datos y firma el contrato correspondiente.

## Disponibilidad y modo degradado

El servicio opera en horas de comida. Si el sistema falla en un pico, los negocios pierden ventas.

| Fallo | Respuesta |
|---|---|
| Caída de la pasarela | El canal ofrece solo efectivo y lo dice antes de pedir |
| Caída de la flota externa | Aviso al despacho; el canal alarga tiempos o detiene pedidos nuevos |
| Caída de la mensajería | El pedido por web sigue funcionando |
| Caída del núcleo | Procedimiento manual: pedidos por teléfono y registro posterior. Documentado en `operacion` |
| Sin señal en el teléfono de reparto | La aplicación sigue con los datos guardados y sincroniza después |

## Lo que queda fuera

- Una aplicación nativa para clientes.
- Recomendaciones personalizadas y publicidad entre negocios.
- Clasificaciones de repartidores.
- Precios dinámicos por demanda.
- Un mercado de varias zonas.

Algunas son decisiones de alcance. Otras, de principio: están en el documento 09.
