---
resumen: "Tratamiento de datos personales: responsables, consentimiento, conservación y derechos de las personas."
modulo: legal
tipo: analisis
fases: [0, 1, 2]
estado: borrador
revision_profesional: true
---
# 03. Datos personales

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Norma de referencia | Ley Federal de Protección de Datos Personales en Posesión de los Particulares, publicada el 20 de marzo de 2025 y en vigor desde el 21 de marzo de 2025 |
| Revisado por | Nadie |

## Marco

- México tiene una ley nueva de protección de datos en posesión de particulares desde marzo de 2025, que sustituyó a la de 2010. (norma)
- La autoridad es la Secretaría Anticorrupción y Buen Gobierno, que asumió las funciones del instituto que antes las ejercía. (norma)
- La ley mantiene la estructura conocida: principios, aviso de privacidad, consentimiento, derechos de acceso, rectificación, cancelación y oposición, transferencias y sanciones. (criterio)
- El consentimiento puede ser expreso o tácito, según el caso. (criterio)
- La ley tuvo una reforma publicada el 14 de noviembre de 2025. (por confirmar su contenido)

El detalle de plazos, requisitos del aviso y casos de consentimiento expreso está por confirmar con el texto vigente.

## Qué datos hay

| De quién | Qué datos | Sensibilidad |
|---|---|---|
| Clientes | Nombre, teléfono, dirección, referencias de entrega, historial de pedidos, medio de pago tokenizado, correo si lo dan | La dirección y el historial revelan hábitos. Un historial de pedidos puede revelar salud o religión por lo que se come |
| Repartidores | Datos laborales, ubicación durante el turno, evaluaciones, datos de salud en caso de accidente | Alta: ubicación y salud |
| Titulares de negocios | Datos de contacto y fiscales | Baja |

## Quién decide sobre los datos de los clientes

La ley distingue entre el **responsable**, que decide para qué y cómo se tratan los datos, y el **encargado**, que los trata por cuenta del responsable. (criterio)

Propuesta de PARL:

| Participante | Papel | Qué puede hacer |
|---|---|---|
| Negocio | Responsable de los datos de sus clientes | Atender pedidos, facturar, y enviar promociones a quien lo aceptó |
| Operador del canal | Encargado de cada negocio. Responsable de los datos de la cuenta del cliente en el canal, si existe una cuenta común | Operar el canal, cobrar, atender reclamaciones |
| Entidad de reparto o flota externa | Encargada | Entregar ese pedido. Nada más |
| Pasarela de pagos | Responsable de los datos de pago, según sus propios términos | Procesar el cobro |

**Punto delicado.** Si un cliente pide a varios negocios desde una misma cuenta del canal, sus datos de cuenta son comunes y su historial con cada negocio es de ese negocio. El operador ve todo. Hay que definir con claridad qué ve cada negocio (solo sus propios pedidos) y cómo se describe en el aviso de privacidad. (pregunta abierta)

## Reglas

### 1. Mínimos

Se piden solo los datos necesarios para entregar. No se pide fecha de nacimiento, ni identificación, salvo para verificar la mayoría de edad en la entrega de alcohol, y entonces se comprueba y no se guarda.

### 2. Finalidad

| Finalidad | Necesaria para el servicio | Requiere aceptación aparte |
|---|---|---|
| Preparar y entregar el pedido | Sí | No |
| Cobrar y, en su caso, facturar | Sí | No |
| Atender reclamaciones | Sí | No |
| Prevenir fraudes | Sí | No |
| Enviar promociones del negocio al que se compró | No | Sí |
| Enviar promociones de otros negocios del canal | No | Sí, de forma específica |
| Estadísticas agregadas de la zona | No, si son anónimas | No |
| Ceder o vender datos a terceros | No se hace | No se hace |

### 3. Separación entre negocios

- Cada negocio ve solo a sus clientes y sus pedidos.
- El operador no cruza datos entre negocios para promocionar.
- Los informes comunes son agregados.

Esta separación cumple a la vez la carta de principios, la ley de datos y las reglas de competencia.

### 4. Reparto

- Quien reparte recibe solo lo necesario para esa entrega: nombre, dirección, referencias, teléfono y forma de pago.
- El teléfono del cliente se oculta o se enmascara cuando la herramienta lo permite.
- Al cerrar la entrega, quien reparte deja de tener acceso a esos datos.
- Si reparte una flota externa, el contrato debe prohibirle usar los datos para sus propios fines. Ver `legal/comercial/04-contratar-una-flota-externa.md`.

### 5. Conservación

| Dato | Plazo propuesto |
|---|---|
| Pedidos y comprobantes | El que exijan las obligaciones fiscales (por confirmar) |
| Datos de entrega de un pedido cerrado | Accesibles al reparto solo durante la entrega |
| Cuenta inactiva | Eliminación o anonimización tras [24] meses sin pedidos |
| Registro de consentimiento para promociones | Mientras esté vigente y un tiempo después de la baja, para acreditarlo |
| Ubicación de repartidores | [30] días, salvo incidente |

### 6. Seguridad

- Acceso por persona, con contraseña propia.
- Los datos de tarjeta nunca se almacenan en el canal: los gestiona la pasarela.
- Copias de seguridad cifradas.
- Registro de quién accede a qué.
- Procedimiento ante una vulneración: contención, evaluación, aviso a los afectados cuando proceda, registro. (por confirmar las obligaciones de notificación)

### 7. Derechos de las personas

Toda persona puede pedir acceso a sus datos, corregirlos, cancelarlos u oponerse a un uso. El canal debe:

- Publicar un medio sencillo para pedirlo.
- Responder en el plazo legal. (por confirmar)
- Coordinar la respuesta entre el operador y el negocio, sin trasladar esa coordinación al cliente.

### 8. Salida de un negocio

Al dejar el canal, el negocio recibe los datos de sus clientes y de sus pedidos en un formato reutilizable. El operador elimina su copia, salvo lo que deba conservar por ley. Es el punto 7.2 de la carta.

## Mensajes promocionales

1. Aceptación previa, clara y separada de la compra.
2. Registro de cuándo y cómo se aceptó.
3. Baja en cada mensaje, efectiva de inmediato.
4. Sin mensajes por un medio distinto del aceptado.
5. Las plataformas de mensajería tienen además sus propias políticas sobre mensajes comerciales. (por confirmar)

Existe un registro público para no recibir publicidad por teléfono. Hay que confirmar su alcance respecto de la mensajería. (por confirmar)

## Datos de quienes reparten

Se tratan en `legal/laboral`. Lo esencial:

- La ubicación se registra solo durante el turno.
- Las evaluaciones se pueden consultar y corregir.
- Los datos de salud por accidente se tratan con la máxima reserva.
- Hay un aviso de privacidad específico para trabajadores.

## Lo que no se hace

- Copiar datos de clientes desde una app de reparto para usarlos como lista de contactos.
- Compartir entre negocios listas de clientes.
- Guardar copias de identificaciones.
- Usar la dirección o el historial para algo distinto de entregar y atender.
- Publicar datos de un cliente al responder una reseña.
