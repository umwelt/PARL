---
resumen: "Separación entre negocios, datos mínimos por papel, auditoría y seguridad técnica."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 08. Privacidad y seguridad

Requisitos de origen: `legal/consumidor-datos/03-datos-personales.md`, `legal/competencia/` y la carta de principios.

## Separación entre negocios

Es la propiedad más importante del sistema. Los negocios socios son competidores entre sí. Si uno pudiera ver las ventas o los clientes de otro, habría un problema de confianza y uno de competencia.

| Capa | Medida |
|---|---|
| Base de datos | Seguridad por fila en las tablas con columna de negocio. La sesión de base de datos lleva el negocio de quien llama |
| API | Toda consulta se filtra por el negocio de la sesión. Lo ajeno devuelve 404 |
| Pruebas | Un conjunto de pruebas intenta leer datos de otro negocio por cada operación. Deben fallar todas |
| Agregados | El despacho y la coordinación ven totales de la zona, no por negocio, salvo las cuentas de cada uno con él mismo |
| Informes | Los indicadores publicados son de la zona. No se publican cifras de un negocio |
| Personal | Quien administra el sistema firma confidencialidad, y sus accesos quedan en la auditoría |

## Datos mínimos por papel

| Dato | Negocio | Reparto | Despacho | Flota externa |
|---|---|---|---|---|
| Nombre del cliente | Sí | Nombre de pila | Sí | Nombre de pila |
| Teléfono del cliente | Sí | Enmascarado | Sí | Enmascarado |
| Dirección | Sí | Durante la entrega | Sí | Durante la entrega |
| Contenido del pedido | Sí | Número de bolsas | No | No |
| Importe | Sí | Solo si cobra en efectivo | No | Solo si cobra |
| Historial del cliente | El propio | No | No | No |

El enmascaramiento de teléfono depende de que el proveedor de mensajería o telefonía lo ofrezca. Si la zona no lo tiene, quien reparte ve el teléfono solo durante la entrega.

## Ubicación de quien reparte

| Regla | Detalle |
|---|---|
| Solo en turno | La aplicación no envía ubicación con el turno cerrado o en pausa |
| Finalidad | Asignar entregas, informar al cliente y atender una emergencia |
| Usos excluidos | Evaluar velocidad individual, vigilar pausas, sancionar |
| Conservación | 30 días |
| Acceso | Despacho en tiempo real. El histórico, solo con motivo registrado |
| Transparencia | La persona puede ver qué ubicaciones suyas se conservan |

## Consentimientos

- Una fila por aceptación, con finalidad, medio, momento y evidencia.
- Las casillas del canal no vienen marcadas.
- Retirar el consentimiento tiene efecto inmediato en el adaptador de mensajería.
- La exportación de clientes de un negocio incluye, para cada uno, si aceptó sus promociones.

## Derechos de las personas

| Derecho | Cómo lo atiende el sistema |
|---|---|
| Acceso | Exportación de los datos de una persona |
| Rectificación | Edición por la persona o por atención |
| Cancelación | Anonimización, conservando lo que la ley obligue |
| Oposición | Retirada de consentimientos y bloqueo de promociones |

Cada solicitud se registra con su fecha, para controlar el plazo de respuesta.

## Auditoría

Se registra quién y cuándo:

- consulta datos personales fuera de una entrega en curso;
- exporta datos;
- cambia una asignación, una regla de despacho o el estado del servicio;
- registra o revisa una medida;
- accede a un reporte de incidente;
- cambia permisos.

La auditoría la lee el órgano de vigilancia. Quien administra el sistema no puede borrarla.

## Seguridad técnica

| Tema | Medida |
|---|---|
| Transporte | Cifrado en todas las conexiones |
| Reposo | Disco y copias cifrados |
| Acceso de personas | Código de un solo uso al teléfono. Segundo factor para coordinación y administración |
| Sesiones | Caducidad corta en dispositivos compartidos del negocio |
| Claves de integración | Por negocio, revocables, con alcance limitado |
| Avisos entrantes | Verificación de firma. Sin firma válida se descartan |
| Secretos | Fuera del repositorio |
| Dependencias | Revisión automática de vulnerabilidades |
| Copias | Diarias, cifradas, fuera del servidor. Restauración probada cada trimestre |
| Límites de uso | Por dirección y por cuenta, contra el abuso del canal |
| Datos de tarjeta | No se reciben ni se almacenan |

## Incidentes de seguridad

1. Contener y registrar qué pasó, cuándo y qué datos están afectados.
2. Avisar a la coordinación y al órgano de vigilancia.
3. Avisar a las personas afectadas cuando la vulneración afecte de forma significativa a sus derechos, según la ley de datos.
4. Publicar un resumen sin datos personales, conforme al principio de transparencia.

Los plazos y el contenido del aviso deben confirmarse con asesoría (`legal/consumidor-datos`).

## Reporte de vulnerabilidades

Las vulnerabilidades del código se comunican en privado a los mantenedores (ver `MAINTAINERS.md`), no en una incidencia pública. Se añadirá un archivo `SECURITY.md` en la raíz cuando exista código.

## Lo que el sistema no recoge

- Documentos de identidad de clientes.
- Datos de salud de clientes. Los alérgenos los declara el negocio sobre sus productos.
- Contactos, fotos u otros datos del teléfono de quien reparte.
- Perfiles de consumo para terceros.
