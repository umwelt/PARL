---
resumen: "Tabla de tareas operativas: qué leer, qué plantilla o herramienta usar y qué paso necesita a una persona."
modulo: agentes
tipo: indice
fases: [0, 1, 2]
estado: generado
revision_profesional: false
---

# Índice de tareas

De lo que alguien quiere hacer a lo que hay que leer y usar. Archivo generado desde [`tareas.toml`](tareas.toml) con `python3 agentes/parl_agentes.py generar`: no lo edites a mano.

Antes de actuar por una zona, lee los [límites](limites.md).

## Operar una zona

| Tarea | Fases | Empezar por |
|---|---|---|
| [Saber si conviene montar un reparto propio en una zona](#evaluar-viabilidad) | 0 | [`modelo/README.md`](../modelo/README.md) |
| [Elegir la zona y su perímetro](#elegir-zona) | 0 | [`operacion/01-eleccion-de-zona.md`](../operacion/01-eleccion-de-zona.md) |
| [Reunir a los primeros 10 a 15 negocios](#captar-negocios) | 0 | [`operacion/02-captacion-de-negocios.md`](../operacion/02-captacion-de-negocios.md) |
| [Abrir el canal de pedidos propio con reparto externo (fase 0)](#lanzar-canal) | 0 | [`operacion/09-calendario-de-lanzamiento.md`](../operacion/09-calendario-de-lanzamiento.md) |
| [Dar de alta un negocio en el canal](#alta-negocio) | 0, 1, 2 | [`software/03-api.md`](../software/03-api.md) |
| [Llevar a los clientes de las aplicaciones al canal propio](#migrar-clientes) | 0, 1 | [`operacion/03-migracion-de-clientes.md`](../operacion/03-migracion-de-clientes.md) |
| [Llevar un día de servicio](#operacion-diaria) | 0, 1, 2 | [`operacion/05-operacion-diaria.md`](../operacion/05-operacion-diaria.md) |
| [Reducir o suspender el servicio por lluvia, inundación o inseguridad](#suspender-servicio) | 0, 1, 2 | [`seguridad/04-operacion-segura.md`](../seguridad/04-operacion-segura.md) |
| [Atender un accidente o una emergencia de quien reparte](#accidente) | 0, 1, 2 | [`agentes/limites.md`](../agentes/limites.md) |
| [Responder a un asalto, acoso o agresión](#asalto-o-acoso) | 0, 1, 2 | [`agentes/limites.md`](../agentes/limites.md) |
| [Resolver una queja o un problema con un pedido](#incidencia-de-pedido) | 0, 1, 2 | [`operacion/06-incidencias-y-calidad.md`](../operacion/06-incidencias-y-calidad.md) |
| [Hacer la revisión semanal y comprobar las compuertas](#revision-semanal) | 0, 1, 2 | [`operacion/07-indicadores-y-compuertas.md`](../operacion/07-indicadores-y-compuertas.md) |
| [Constituir la entidad de reparto de los negocios](#constituir-entidad) | 1 | [`legal/societario/01-formas-juridicas.md`](../legal/societario/01-formas-juridicas.md) |
| [Contratar a quienes reparten](#contratar-repartidores) | 1, 2 | [`legal/laboral/02-subcontratacion.md`](../legal/laboral/02-subcontratacion.md) |
| [Planificar los turnos de la semana](#planificar-turnos) | 1, 2 | [`operacion/04-turnos-y-cobertura.md`](../operacion/04-turnos-y-cobertura.md) |
| [Tratar una falta de quien reparte](#medida-disciplinaria) | 1, 2 | [`legal/laboral/plantillas/politica-de-asignacion.md`](../legal/laboral/plantillas/politica-de-asignacion.md) |
| [Entender cómo se cobra, quién factura y cómo se liquida el efectivo](#pagos-y-facturacion) | 0, 1, 2 | [`legal/fiscal-pagos/01-quien-factura-que.md`](../legal/fiscal-pagos/01-quien-factura-que.md) |
| [Atender una solicitud de acceso, rectificación, cancelación u oposición sobre datos personales](#derechos-de-datos) | 0, 1, 2 | [`legal/consumidor-datos/03-datos-personales.md`](../legal/consumidor-datos/03-datos-personales.md) |
| [Preparar y publicar el informe trimestral](#informe-trimestral) | 0, 1, 2 | [`indicadores/README.md`](../indicadores/README.md) |
| [Repartir para comercios que no son socios (fase 2)](#servicio-a-terceros) | 2 | [`operacion/07-indicadores-y-compuertas.md`](../operacion/07-indicadores-y-compuertas.md) |
| [Revisar los riesgos conocidos y su respuesta](#riesgos) | 0, 1, 2 | [`operacion/08-riesgos.md`](../operacion/08-riesgos.md) |
| [Presentar una zona como implementación de PARL](#usar-el-nombre) | 0, 1, 2 | [`gobernanza/CARTA-DE-PRINCIPIOS.md`](../gobernanza/CARTA-DE-PRINCIPIOS.md) |

<a id="evaluar-viabilidad"></a>
### Saber si conviene montar un reparto propio en una zona

Identificador: `evaluar-viabilidad`. Fases: 0.

**Leer, en este orden:**

1. [`modelo/README.md`](../modelo/README.md): Modelo de costos por pedido: cómo usarlo, qué supuestos tiene y cómo leer los umbrales de viabilidad.
2. [`operacion/01-eleccion-de-zona.md`](../operacion/01-eleccion-de-zona.md): Cómo elegir la zona: densidad, distancias, número de negocios y entregas por hora.
3. [`modelo/resultados/cdmx-2027.md`](../modelo/resultados/cdmx-2027.md): Resultados generados del modelo económico: Ciudad de México, zona piloto, 2027.

**Usar:**

- [`modelo/supuestos/PLANTILLA.toml`](../modelo/supuestos/PLANTILLA.toml)
- python3 [`modelo/parl_modelo.py`](../modelo/parl_modelo.py) <supuestos.toml>

**Necesita a una persona:**

- Decidir si se sigue adelante: lo deciden los negocios con sus números

<a id="elegir-zona"></a>
### Elegir la zona y su perímetro

Identificador: `elegir-zona`. Fases: 0.

**Leer, en este orden:**

1. [`operacion/01-eleccion-de-zona.md`](../operacion/01-eleccion-de-zona.md): Cómo elegir la zona: densidad, distancias, número de negocios y entregas por hora.
2. [`local/README.md`](../local/README.md): Qué cambia de una ciudad a otra y cómo se documenta una localidad nueva.
3. [`local/cdmx/pendientes-de-campo.md`](../local/cdmx/pendientes-de-campo.md): Lo que solo se puede saber en la calle en Ciudad de México y aún no se ha comprobado.

**Usar:**

- [`software/zona.ejemplo.toml`](../software/zona.ejemplo.toml)

**Necesita a una persona:**

- Recorrer la zona y confirmar distancias y accesos en la calle

<a id="captar-negocios"></a>
### Reunir a los primeros 10 a 15 negocios

Identificador: `captar-negocios`. Fases: 0.

**Leer, en este orden:**

1. [`operacion/02-captacion-de-negocios.md`](../operacion/02-captacion-de-negocios.md): Cómo reunir a los primeros 10 a 15 negocios y comprometerlos.
2. [`legal/competencia/README.md`](../legal/competencia/README.md): Límites de la colaboración entre negocios competidores: precios, información y acuerdos prohibidos.

**Usar:**

- [`operacion/plantillas/guion-de-visita.md`](../operacion/plantillas/guion-de-visita.md)
- [`operacion/plantillas/carta-de-adhesion.md`](../operacion/plantillas/carta-de-adhesion.md)
- [`operacion/plantillas/linea-base-negocios.csv`](../operacion/plantillas/linea-base-negocios.csv)

**Necesita a una persona:**

- Visitar a cada negocio
- Firma de la carta de adhesión por quien decide en cada negocio

<a id="lanzar-canal"></a>
### Abrir el canal de pedidos propio con reparto externo (fase 0)

Identificador: `lanzar-canal`. Fases: 0.

**Leer, en este orden:**

1. [`operacion/09-calendario-de-lanzamiento.md`](../operacion/09-calendario-de-lanzamiento.md): Calendario orientativo de 24 semanas para lanzar una zona, con puntos de control.
2. [`legal/societario/05-fase-0-sin-entidad.md`](../legal/societario/05-fase-0-sin-entidad.md): Si hace falta constituir una persona jurídica para compartir solo el canal de pedidos en la fase 0.
3. [`legal/comercial/04-contratar-una-flota-externa.md`](../legal/comercial/04-contratar-una-flota-externa.md): Qué revisar y negociar al comprar el reparto a una flota externa por entrega.
4. [`legal/consumidor-datos/01-obligaciones-frente-al-cliente.md`](../legal/consumidor-datos/01-obligaciones-frente-al-cliente.md): Qué se debe informar al cliente, quién responde y cómo se atienden las reclamaciones.
5. [`software/nucleo/README.md`](../software/nucleo/README.md): Cómo instalar, configurar y probar el servidor de una zona, y qué hace hoy.

**Usar:**

- [`legal/consumidor-datos/02-terminos-del-canal.md`](../legal/consumidor-datos/02-terminos-del-canal.md)
- [`legal/consumidor-datos/04-aviso-de-privacidad-modelo.md`](../legal/consumidor-datos/04-aviso-de-privacidad-modelo.md)
- [`software/zona.ejemplo.toml`](../software/zona.ejemplo.toml)

**Necesita a una persona:**

- Contratar la flota externa y la pasarela de pagos
- Publicar términos y aviso de privacidad revisados por un abogado

<a id="alta-negocio"></a>
### Dar de alta un negocio en el canal

Identificador: `alta-negocio`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`software/03-api.md`](../software/03-api.md): Principios de la API común, papeles, autenticación, recursos y convenciones.
2. [`software/06-pagos.md`](../software/06-pagos.md): Pago dividido en origen, efectivo, reembolsos, contracargos y conciliación.
3. [`legal/fiscal-pagos/01-quien-factura-que.md`](../legal/fiscal-pagos/01-quien-factura-que.md): Qué factura cada parte en un pedido: venta, envío, cuota del canal y propina.

**Usar:**

- Operaciones darDeAltaNegocio, cambiarDatosPrivados, iniciarAltaEnPasarela y crearProducto de [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- El negocio completa su verificación en la pasarela
- En fase 1, firma del contrato de servicio de reparto

<a id="migrar-clientes"></a>
### Llevar a los clientes de las aplicaciones al canal propio

Identificador: `migrar-clientes`. Fases: 0, 1.

**Leer, en este orden:**

1. [`operacion/03-migracion-de-clientes.md`](../operacion/03-migracion-de-clientes.md): Cómo llevar a los clientes de las aplicaciones al canal propio.
2. [`legal/consumidor-datos/03-datos-personales.md`](../legal/consumidor-datos/03-datos-personales.md): Tratamiento de datos personales: responsables, consentimiento, conservación y derechos de las personas.

**Usar:**

- [`operacion/plantillas/mensajes-para-clientes.md`](../operacion/plantillas/mensajes-para-clientes.md)

**Necesita a una persona:**

- Enviar promociones solo a quien haya dado su consentimiento

<a id="operacion-diaria"></a>
### Llevar un día de servicio

Identificador: `operacion-diaria`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`operacion/05-operacion-diaria.md`](../operacion/05-operacion-diaria.md): Cómo funciona un día de servicio, quién hace qué y con qué estándares de tiempo.
2. [`seguridad/04-operacion-segura.md`](../seguridad/04-operacion-segura.md): Reglas de operación segura para el sistema, el despacho y quien reparte, incluida la suspensión por lluvia.
3. [`software/04-estados.md`](../software/04-estados.md): Ciclo de vida de pedidos, entregas, pagos, turnos y estado del servicio.

**Usar:**

- [`seguridad/plantillas/revision-diaria.md`](../seguridad/plantillas/revision-diaria.md)

**Necesita a una persona:**

- El despacho confirma o cambia cada asignación

<a id="suspender-servicio"></a>
### Reducir o suspender el servicio por lluvia, inundación o inseguridad

Identificador: `suspender-servicio`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`seguridad/04-operacion-segura.md`](../seguridad/04-operacion-segura.md): Reglas de operación segura para el sistema, el despacho y quien reparte, incluida la suspensión por lluvia.
2. [`software/04-estados.md`](../software/04-estados.md): Ciclo de vida de pedidos, entregas, pagos, turnos y estado del servicio.

**Usar:**

- Operación cambiarEstadoServicio de [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- La decisión la toma el despacho o la coordinación, y queda a su nombre

<a id="accidente"></a>
### Atender un accidente o una emergencia de quien reparte

Identificador: `accidente`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`agentes/limites.md`](../agentes/limites.md): Lo que un agente de IA nunca hace solo en una zona de PARL y cómo debe actuar ante una emergencia.
2. [`seguridad/06-accidentes-y-emergencias.md`](../seguridad/06-accidentes-y-emergencias.md): Qué hacer si quien reparte tiene un accidente o una emergencia: primero la persona, llamar a emergencias, avisar al despacho y reportar.
3. [`seguridad/07-seguros.md`](../seguridad/07-seguros.md): Qué seguros cubren cada riesgo y qué preguntar a la aseguradora.

**Usar:**

- [`seguridad/plantillas/reporte-de-incidente.md`](../seguridad/plantillas/reporte-de-incidente.md)

**Necesita a una persona:**

- Llamar al 911 y atender a la persona
- Revisar el caso y decidir qué cambiar

<a id="asalto-o-acoso"></a>
### Responder a un asalto, acoso o agresión

Identificador: `asalto-o-acoso`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`agentes/limites.md`](../agentes/limites.md): Lo que un agente de IA nunca hace solo en una zona de PARL y cómo debe actuar ante una emergencia.
2. [`seguridad/08-seguridad-personal.md`](../seguridad/08-seguridad-personal.md): Prevención y respuesta ante asaltos, acoso y violencia.

**Usar:**

- [`seguridad/plantillas/reporte-de-incidente.md`](../seguridad/plantillas/reporte-de-incidente.md)

**Necesita a una persona:**

- Atender a la persona y decidir si se denuncia: lo decide ella

<a id="incidencia-de-pedido"></a>
### Resolver una queja o un problema con un pedido

Identificador: `incidencia-de-pedido`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`operacion/06-incidencias-y-calidad.md`](../operacion/06-incidencias-y-calidad.md): Cómo se resuelven las incidencias de pedidos, quién responde y qué compensación se da.
2. [`legal/consumidor-datos/01-obligaciones-frente-al-cliente.md`](../legal/consumidor-datos/01-obligaciones-frente-al-cliente.md): Qué se debe informar al cliente, quién responde y cómo se atienden las reclamaciones.

**Usar:**

- [`operacion/plantillas/registro-de-incidencias.csv`](../operacion/plantillas/registro-de-incidencias.csv)

**Necesita a una persona:**

- Fijar responsable y compensación cuando hay duda

<a id="revision-semanal"></a>
### Hacer la revisión semanal y comprobar las compuertas

Identificador: `revision-semanal`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`operacion/07-indicadores-y-compuertas.md`](../operacion/07-indicadores-y-compuertas.md): Indicadores semanales y compuertas A, B y C que deciden el paso de fase.
2. [`indicadores/definiciones.md`](../indicadores/definiciones.md): Definición y cálculo de cada indicador del informe trimestral.

**Usar:**

- [`operacion/plantillas/tablero-semanal.csv`](../operacion/plantillas/tablero-semanal.csv)

**Necesita a una persona:**

- Decidir el paso de fase: lo aprueban los miembros

<a id="constituir-entidad"></a>
### Constituir la entidad de reparto de los negocios

Identificador: `constituir-entidad`. Fases: 1.

**Leer, en este orden:**

1. [`legal/societario/01-formas-juridicas.md`](../legal/societario/01-formas-juridicas.md): Formas jurídicas posibles para la entidad de reparto y cuál cumple mejor la carta.
2. [`legal/societario/02-diseno-de-estatutos.md`](../legal/societario/02-diseno-de-estatutos.md): Cómo se traduce cada principio de la carta en cláusulas de los estatutos.
3. [`legal/societario/06-pasos-de-constitucion.md`](../legal/societario/06-pasos-de-constitucion.md): Secuencia orientativa para constituir la entidad ante notario, Hacienda y seguridad social.
4. [`legal/societario/07-preguntas-para-el-notario.md`](../legal/societario/07-preguntas-para-el-notario.md): Preguntas para el notario, el corredor público y el fiscalista.

**Usar:**

- [`legal/societario/03-estatutos-modelo-srl.md`](../legal/societario/03-estatutos-modelo-srl.md)

**Necesita a una persona:**

- Revisión de abogado y notario
- Firma de los socios ante notario

<a id="contratar-repartidores"></a>
### Contratar a quienes reparten

Identificador: `contratar-repartidores`. Fases: 1, 2.

**Leer, en este orden:**

1. [`legal/laboral/02-subcontratacion.md`](../legal/laboral/02-subcontratacion.md): Por qué el repartidor de un negocio no puede llevar pedidos de otro: la ley prohíbe compartir personal y regula los servicios especializados.
2. [`legal/laboral/01-mapa-de-obligaciones.md`](../legal/laboral/01-mapa-de-obligaciones.md): Obligaciones de la entidad como empleadora de quienes reparten: contrato, seguridad social, salario, jornada.
3. [`legal/laboral/04-variantes.md`](../legal/laboral/04-variantes.md): Tres formas de organizar a quienes reparten: empleo, red abierta o cooperativa, comparadas.
4. [`legal/laboral/06-preguntas-para-el-abogado.md`](../legal/laboral/06-preguntas-para-el-abogado.md): Preguntas laborales que bloquean la fase 1 y cómo registrar las respuestas.
5. [`seguridad/02-vehiculo-y-documentos.md`](../seguridad/02-vehiculo-y-documentos.md): Licencia, placas, seguro y documentos que necesita cada vehículo de reparto.
6. [`seguridad/05-capacitacion.md`](../seguridad/05-capacitacion.md): Capacitación inicial y continua de quienes reparten.

**Usar:**

- [`legal/laboral/plantillas/contrato-individual-de-trabajo.md`](../legal/laboral/plantillas/contrato-individual-de-trabajo.md)
- [`legal/laboral/plantillas/lista-de-cumplimiento.md`](../legal/laboral/plantillas/lista-de-cumplimiento.md)
- [`legal/laboral/plantillas/politica-de-asignacion.md`](../legal/laboral/plantillas/politica-de-asignacion.md)

**Necesita a una persona:**

- Revisión de un abogado laboral
- Firma del contrato y alta en la seguridad social

<a id="planificar-turnos"></a>
### Planificar los turnos de la semana

Identificador: `planificar-turnos`. Fases: 1, 2.

**Leer, en este orden:**

1. [`operacion/04-turnos-y-cobertura.md`](../operacion/04-turnos-y-cobertura.md): Cómo planificar turnos para cubrir los picos de comida y cena sin pagar horas vacías.
2. [`legal/laboral/05-jornada-y-turnos.md`](../legal/laboral/05-jornada-y-turnos.md): Límites legales de jornada, descansos y horas extra que deben respetar los turnos.
3. [`software/05-despacho.md`](../software/05-despacho.md): Reglas de asignación y agrupación de entregas y lo que ve cada quien.

**Usar:**

- Operaciones planificarTurno y listarTurnosPlanificados de [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- La coordinación publica el cuadrante y resuelve los cambios de turno

<a id="medida-disciplinaria"></a>
### Tratar una falta de quien reparte

Identificador: `medida-disciplinaria`. Fases: 1, 2.

**Leer, en este orden:**

1. [`legal/laboral/plantillas/politica-de-asignacion.md`](../legal/laboral/plantillas/politica-de-asignacion.md): Política de asignación de pedidos, evaluación y medidas disciplinarias, con revisión humana.
2. [`agentes/limites.md`](../agentes/limites.md): Lo que un agente de IA nunca hace solo en una zona de PARL y cómo debe actuar ante una emergencia.
3. [`software/09-requisitos-de-origen.md`](../software/09-requisitos-de-origen.md): De qué regla legal o de la carta viene cada restricción del software, y los requisitos negativos.

**Usar:**

- Operaciones registrarMedida y solicitarRevision de [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- Toda medida la decide y firma una persona; la revisión, otra distinta

<a id="pagos-y-facturacion"></a>
### Entender cómo se cobra, quién factura y cómo se liquida el efectivo

Identificador: `pagos-y-facturacion`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`legal/fiscal-pagos/01-quien-factura-que.md`](../legal/fiscal-pagos/01-quien-factura-que.md): Qué factura cada parte en un pedido: venta, envío, cuota del canal y propina.
2. [`legal/fiscal-pagos/03-flujo-de-pagos.md`](../legal/fiscal-pagos/03-flujo-de-pagos.md): Cómo se mueve el dinero de un pedido con pago dividido en origen, efectivo y reembolsos.
3. [`software/06-pagos.md`](../software/06-pagos.md): Pago dividido en origen, efectivo, reembolsos, contracargos y conciliación.
4. [`legal/fiscal-pagos/05-preguntas-para-el-fiscalista.md`](../legal/fiscal-pagos/05-preguntas-para-el-fiscalista.md): Preguntas abiertas para llevar a un fiscalista.

**Necesita a una persona:**

- Confirmar el régimen fiscal con un contador
- Emitir las facturas

<a id="derechos-de-datos"></a>
### Atender una solicitud de acceso, rectificación, cancelación u oposición sobre datos personales

Identificador: `derechos-de-datos`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`legal/consumidor-datos/03-datos-personales.md`](../legal/consumidor-datos/03-datos-personales.md): Tratamiento de datos personales: responsables, consentimiento, conservación y derechos de las personas.
2. [`software/08-privacidad-y-seguridad.md`](../software/08-privacidad-y-seguridad.md): Separación entre negocios, datos mínimos por papel, auditoría y seguridad técnica.

**Usar:**

- Operaciones presentarSolicitudDeDerechos y resolverSolicitudDeDerechos de [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- Verificar la identidad de quien pide y responder dentro del plazo legal

<a id="informe-trimestral"></a>
### Preparar y publicar el informe trimestral

Identificador: `informe-trimestral`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`indicadores/README.md`](../indicadores/README.md): Qué mide una zona, cómo lo calcula y cómo publica su informe trimestral.
2. [`indicadores/definiciones.md`](../indicadores/definiciones.md): Definición y cálculo de cada indicador del informe trimestral.
3. [`indicadores/publicacion.md`](../indicadores/publicacion.md): Qué se publica, qué no se comparte entre negocios y cómo se valida el informe.

**Usar:**

- [`indicadores/plantilla-trimestral.csv`](../indicadores/plantilla-trimestral.csv)
- python3 [`indicadores/validar.py`](../indicadores/validar.py) <informe.csv>

**Necesita a una persona:**

- Aprobar la publicación

<a id="servicio-a-terceros"></a>
### Repartir para comercios que no son socios (fase 2)

Identificador: `servicio-a-terceros`. Fases: 2.

**Leer, en este orden:**

1. [`operacion/07-indicadores-y-compuertas.md`](../operacion/07-indicadores-y-compuertas.md): Indicadores semanales y compuertas A, B y C que deciden el paso de fase.
2. [`legal/comercial/05-servicio-a-terceros.md`](../legal/comercial/05-servicio-a-terceros.md): Qué cambia al vender entregas a comercios que no son socios en la fase 2.

**Usar:**

- Operación crearClave de [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- Firmar el contrato con cada comercio

<a id="riesgos"></a>
### Revisar los riesgos conocidos y su respuesta

Identificador: `riesgos`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`operacion/08-riesgos.md`](../operacion/08-riesgos.md): Registro de riesgos conocidos con prevención y respuesta prevista.
2. [`seguridad/01-panorama-de-riesgos.md`](../seguridad/01-panorama-de-riesgos.md): Riesgos de quienes reparten: accidentes viales, asaltos, clima y presión de tiempo.

<a id="usar-el-nombre"></a>
### Presentar una zona como implementación de PARL

Identificador: `usar-el-nombre`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`gobernanza/CARTA-DE-PRINCIPIOS.md`](../gobernanza/CARTA-DE-PRINCIPIOS.md): Principios que debe cumplir toda zona: propiedad, voto, datos, trabajo, transparencia y salida.
2. [`gobernanza/CONFORMIDAD.md`](../gobernanza/CONFORMIDAD.md): Cómo una zona declara que cumple la carta y puede presentarse como implementación de PARL.
3. [`gobernanza/USO-DEL-NOMBRE.md`](../gobernanza/USO-DEL-NOMBRE.md): Cuándo se puede usar el nombre PARL y cuándo no.

**Usar:**

- [`gobernanza/zonas/README.md`](../gobernanza/zonas/README.md)

**Necesita a una persona:**

- Firmar la declaración de conformidad

## Contribuir al proyecto

| Tarea | Fases | Empezar por |
|---|---|---|
| [Adaptar PARL a otra ciudad o estado](#adaptar-localidad) | 0, 1, 2 | [`local/README.md`](../local/README.md) |
| [Instalar y probar el servidor de una zona](#instalar-servidor) | 0, 1, 2 | [`software/nucleo/README.md`](../software/nucleo/README.md) |
| [Implementar una operación de la API](#contribuir-software) | 0, 1, 2 | [`CONTRIBUTING.md`](../CONTRIBUTING.md) |
| [Corregir o mejorar un documento legal](#proponer-cambio-legal) | 0, 1, 2 | [`legal/README.md`](../legal/README.md) |

<a id="adaptar-localidad"></a>
### Adaptar PARL a otra ciudad o estado

Identificador: `adaptar-localidad`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`local/README.md`](../local/README.md): Qué cambia de una ciudad a otra y cómo se documenta una localidad nueva.
2. [`local/cdmx/README.md`](../local/cdmx/README.md): Ciudad de México: datos locales y enlaces a tránsito, trámites y pendientes de campo.

**Usar:**

- [`local/PLANTILLA.md`](../local/PLANTILLA.md)
- [`modelo/supuestos/PLANTILLA.toml`](../modelo/supuestos/PLANTILLA.toml)

**Necesita a una persona:**

- Confirmar las reglas locales con fuentes oficiales o un gestor

<a id="instalar-servidor"></a>
### Instalar y probar el servidor de una zona

Identificador: `instalar-servidor`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`software/nucleo/README.md`](../software/nucleo/README.md): Cómo instalar, configurar y probar el servidor de una zona, y qué hace hoy.
2. [`software/01-arquitectura.md`](../software/01-arquitectura.md): Arquitectura del sistema: componentes, tecnología, despliegue por zona y modo degradado.

**Usar:**

- [`software/zona.ejemplo.toml`](../software/zona.ejemplo.toml)
- python3 -m unittest discover -s pruebas -t .

<a id="contribuir-software"></a>
### Implementar una operación de la API

Identificador: `contribuir-software`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`CONTRIBUTING.md`](../CONTRIBUTING.md): Cómo contribuir: tipos de aportación, flujo de solicitudes de cambio y convenciones.
2. [`software/03-api.md`](../software/03-api.md): Principios de la API común, papeles, autenticación, recursos y convenciones.
3. [`software/09-requisitos-de-origen.md`](../software/09-requisitos-de-origen.md): De qué regla legal o de la carta viene cada restricción del software, y los requisitos negativos.
4. [`software/nucleo/README.md`](../software/nucleo/README.md): Cómo instalar, configurar y probar el servidor de una zona, y qué hace hoy.

**Usar:**

- [`software/api/openapi.yaml`](../software/api/openapi.yaml)

**Necesita a una persona:**

- Revisión y fusión por un mantenedor

<a id="proponer-cambio-legal"></a>
### Corregir o mejorar un documento legal

Identificador: `proponer-cambio-legal`. Fases: 0, 1, 2.

**Leer, en este orden:**

1. [`legal/README.md`](../legal/README.md): Módulos legales: estados de revisión, ficha de cada documento y marcas de certeza.
2. [`CONTRIBUTING.md`](../CONTRIBUTING.md): Cómo contribuir: tipos de aportación, flujo de solicitudes de cambio y convenciones.
3. [`gobernanza/DECISIONES.md`](../gobernanza/DECISIONES.md): Cómo se toman y registran las decisiones del proyecto.

**Necesita a una persona:**

- Marcar un documento como revisado solo lo hace el profesional que lo revisó
