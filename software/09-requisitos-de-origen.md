---
resumen: "De qué regla legal o de la carta viene cada restricción del software, y los requisitos negativos."
modulo: software
tipo: especificacion
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# 09. Requisitos de origen

Cada restricción del software viene de otro módulo de PARL. Esta tabla las traza, para que quien cambie el código sepa qué regla está tocando y a quién preguntar.

Un cambio que debilite un requisito de esta tabla no es una decisión técnica. Requiere cambiar primero el documento de origen.

## Carta de principios

| Principio | Requisito de software | Dónde |
|---|---|---|
| Los datos de los clientes de un negocio son de ese negocio | Separación por negocio en base de datos y API | 02, 08 |
| Derecho de salida con sus datos | `POST /negocios/{id}/exportacion` | API |
| Sin comisión sobre la venta | No existe el concepto en el reparto del pago | 06 |
| Precio final sin cargos ocultos | Cotización obligatoria; `otros_cargos` visible antes de confirmar | API, 04 |
| Transparencia | Indicadores exportables en el formato común | API |
| Seguridad social desde el primer día | Sin alta registrada no se abre turno | 04 |
| Decisiones sobre personas tomadas por personas | `POST /medidas` exige autor; no hay medidas automáticas | API |
| Código abierto | AGPL-3.0-or-later | README |

## Laboral

Origen: `legal/laboral/`.

| Regla | Requisito de software |
|---|---|
| El reparto es un servicio de la entidad, con mando propio | El negocio solicita una entrega y no elige ni dirige a la persona |
| No poner personal a disposición de terceros | El adaptador `manual` solo sirve a los pedidos del propio negocio |
| Jornada máxima y descansos | Registro de turnos y pausas; bloqueo al alcanzar la jornada |
| El tiempo de espera es tiempo de trabajo | `minutos_de_espera` se calcula y cuenta en el turno |
| Política de asignación publicada | Regla configurable, versionada y explicable |
| Revisión humana de medidas | `POST /medidas/{id}/revision`, por persona distinta |
| Sin represalias por rechazar con motivo | El módulo de asignación no puede leer los rechazos |
| Límites a los descuentos de salario | Las diferencias de efectivo se registran y no descuentan |
| Prueba de cumplimiento ante una inspección | Turnos, altas y documentos exportables |

## Seguridad vial y personal

Origen: `seguridad/`.

| Regla | Requisito de software |
|---|---|
| Sin incentivos a la velocidad | Sin cuenta atrás, sin clasificaciones, sin bonos por tiempo |
| El retraso de cocina no se imputa a quien reparte | Se mide la espera entre llegada y recogida |
| Límite de carga | Máximo de entregas simultáneas en la asignación |
| Suspensión por lluvia o riesgo | `PUT /zona/servicio` y su efecto en canal y despacho |
| Derecho a interrumpir por riesgo | Evento `interrumpida_por_riesgo`, sin consecuencia |
| Documentos y vehículo en regla | Documento vencido bloquea el turno |
| Revisión diaria | Declaración obligatoria al abrir turno |
| Tope de efectivo | Campo del turno y regla de asignación |
| Registro de accidentes y casi accidentes | `POST /reportes-incidente` |
| No usar el teléfono en marcha | La aplicación no pide interacción entre recogida y llegada |

## Fiscal y pagos

Origen: `legal/fiscal-pagos/`.

| Regla | Requisito de software |
|---|---|
| El canal no cobra por cuenta del negocio | Pago dividido en la pasarela; el sistema guarda referencias |
| Cada quien factura lo suyo | Tres resúmenes separados: venta, reparto, cuota |
| La propina es de quien reparte | Concepto propio en el reparto del pago |
| Trazabilidad | Conciliación diaria y registro de cada reembolso con su responsable |

## Consumidor y datos personales

Origen: `legal/consumidor-datos/`.

| Regla | Requisito de software |
|---|---|
| Identificar a quien vende | Campo `titular` del negocio, visible en el canal |
| Términos aceptados de forma expresa | `acepta_terminos` obligatorio; se guarda la versión aceptada |
| Promociones solo con consentimiento | Tabla de consentimientos y comprobación en el adaptador de mensajería |
| Datos mínimos | Vistas distintas por papel |
| Conservación limitada | Tareas de eliminación y anonimización |
| Derechos de acceso, rectificación, cancelación y oposición | Exportación y anonimización por persona |
| Encargados con contrato | Lista de proveedores configurada por zona |

## Competencia

Origen: `legal/competencia/`.

| Regla | Requisito de software |
|---|---|
| Sin intercambio de información sensible entre competidores | Ningún negocio ve precios pactados, ventas ni clientes de otro |
| Sin coordinación de precios | Cada negocio fija sus precios. El sistema no sugiere precios a partir de los de otros |
| Agregados sin identificar a un negocio | Informes de zona con un mínimo de negocios por cifra |
| Acceso no discriminatorio | La tarifa de reparto se calcula con la misma regla para todos |

## Comercial

Origen: `legal/comercial/`.

| Regla | Requisito de software |
|---|---|
| Tarifa por entrega | La tarifa depende de la distancia y no del valor del pedido |
| Niveles de servicio medibles | Tiempos derivados de los eventos de entrega |
| Responsabilidad por incidencia | Campo `responsable` obligatorio |
| Flota externa como subcontratista | Misma interfaz, con contrato de encargo |
| Servicio a terceros en fase 2 | `POST /entregas` con clave de integración, sin pedido del canal |

## Operación e indicadores

Origen: `operacion/`, `indicadores/`.

| Regla | Requisito de software |
|---|---|
| Compuertas de fase | Tablero con los indicadores de `operacion/07` |
| Línea base de cada negocio | Importación de la plantilla de línea base |
| Informe trimestral | `GET /indicadores/trimestrales`, validable con `indicadores/validar.py` |
| Procedimiento manual ante caída | Registro posterior de pedidos tomados por teléfono |

## Requisitos negativos

Lo que el sistema no debe hacer. Cada uno tendrá una prueba automática cuando haya código.

| N.º | El sistema no debe | Prueba prevista |
|---|---|---|
| N1 | Devolver a un negocio datos de otro | Intento de lectura cruzada en cada operación |
| N2 | Cambiar el total después de la cotización | El pedido conserva el total de su cotización |
| N3 | Registrar dinero de ventas en una cuenta del canal | Ningún reparto de pago tiene al canal como beneficiario de la venta |
| N4 | Mostrar a quien reparte una cuenta atrás | La respuesta para el papel `reparto` no incluye hora prometida |
| N5 | Usar rechazos o velocidad individual al asignar | El módulo de asignación no tiene acceso a esas tablas |
| N6 | Crear una medida sin persona autora | La API rechaza la medida sin `decidida_por` |
| N7 | Abrir turno sin alta en seguridad social | La API devuelve 409 |
| N8 | Enviar promociones sin consentimiento vigente | El adaptador de mensajería lo comprueba |
| N9 | Conservar ubicaciones más de 30 días | Tarea de eliminación verificada |
| N10 | Asignar al repartidor de un negocio un pedido de otro en modo manual | La API lo rechaza |
