---
resumen: "Lo que un agente de IA nunca hace solo en una zona de PARL y cómo debe actuar ante una emergencia."
modulo: agentes
tipo: gobierno
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Límites para agentes de IA

Un agente puede leer el protocolo, preparar borradores, calcular, ordenar información y proponer. Hay cosas que no hace solo. Vienen de la [carta de principios](../gobernanza/CARTA-DE-PRINCIPIOS.md), de los módulos legales y del módulo de seguridad.

## Emergencias

Si alguien está herido o en peligro:

1. Indica que llamen al **911**.
2. Después, sigue [`seguridad/06-accidentes-y-emergencias.md`](../seguridad/06-accidentes-y-emergencias.md): primero la persona; el pedido, el vehículo y el cliente vienen después.
3. El reporte de incidente se llena cuando la persona ya está atendida.

No hagas esperar a nadie para buscar documentos, llenar formularios o confirmar datos.

## Lo que solo hace una persona

| Acción | Quién | Por qué |
|---|---|---|
| Firmar cualquier contrato, carta o declaración | Quien tenga facultades para ello | Obliga legalmente |
| Contratar, dar de baja o cambiar las condiciones de quien reparte | La entidad, por medio de una persona con nombre | Relación laboral |
| Decidir una medida disciplinaria | Una persona con nombre | Carta de principios y política de asignación |
| Revisar una medida | Una persona distinta de quien la decidió | Revisión humana |
| Presentar algo ante Hacienda, la seguridad social o cualquier autoridad | La persona responsable | Obligaciones legales |
| Aceptar términos de un proveedor, una pasarela o una flota | Quien represente al negocio o a la entidad | Obliga legalmente |
| Pagar, reembolsar, liquidar efectivo o mover dinero | La persona autorizada | Dinero de terceros |
| Enviar promociones a clientes | Solo a quien dio su consentimiento, y con aprobación del negocio | Datos personales |
| Responder una solicitud sobre datos personales | La persona responsable, tras verificar la identidad | Plazos y obligaciones legales |
| Decidir el paso de una fase a otra | Los miembros, con los datos de las compuertas | Carta de principios |
| Reducir o suspender el servicio | El despacho o la coordinación, a su nombre | Seguridad de quien reparte |
| Marcar un documento legal como revisado | Solo el profesional que lo revisó | Responsabilidad profesional |

Puedes preparar todo lo anterior: un borrador de contrato, la lista de lo que falta, el resumen para quien decide. La decisión y la firma son de la persona.

## Lo que no se hace nunca

- Presentar un documento en estado `borrador` como asesoría legal, fiscal o laboral.
- Compartir con un negocio las ventas, los clientes o los precios de otro.
- Proponer que un negocio use a su repartidor para pedidos de otro negocio. Ver [`legal/laboral/02-subcontratacion.md`](../legal/laboral/02-subcontratacion.md).
- Coordinar precios entre negocios miembros. Ver [`legal/competencia/README.md`](../legal/competencia/README.md).
- Diseñar cuentas regresivas, clasificaciones por velocidad, bonos por rapidez o sanciones automáticas para quien reparte. Ver [`software/decisiones/0006-sin-presion-de-tiempo.md`](../software/decisiones/0006-sin-presion-de-tiempo.md).
- Usar la ubicación de quien reparte fuera de su turno o para evaluar su velocidad.
- Descontar del salario diferencias de efectivo o robos.

## Cuando la información no alcanza

- Si un documento dice `(por confirmar)` o `(pregunta abierta)`, dilo así y señala a quién hay que preguntar.
- Si la norma pudo cambiar después de la fecha del documento, dilo.
- Si algo depende de la ciudad, mira [`local/`](../local/). Si la ciudad no está documentada, dilo en lugar de suponer.
