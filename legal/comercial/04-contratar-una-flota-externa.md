---
resumen: "Qué revisar y negociar al comprar el reparto a una flota externa por entrega."
modulo: legal
tipo: analisis
fases: [0, 1]
estado: borrador
revision_profesional: true
---
# 04. Contratar una flota externa

| Campo | Valor |
|---|---|
| Estado | Borrador sin revisión |
| Elaborado | 11 de diciembre de 2026 |
| Revisado por | Nadie |

En la fase 0, y para el excedente de la fase 1, el reparto se compra a un proveedor externo. Los proveedores grandes ofrecen términos que no se negocian. Este documento es una lista de lo que hay que leer antes de aceptarlos.

## Preguntas previas

| Pregunta | Por qué importa |
|---|---|
| ¿Cubre toda la zona, y a qué horas? | Sin cobertura en los picos no sirve |
| ¿Acepta pedidos pagados en efectivo? | Si no, esos pedidos necesitan otra vía |
| ¿Cuál es el precio hoy, y cómo cambia con la demanda, la lluvia y la distancia? | El modelo depende de este dato |
| ¿Hay integración con el canal de pedidos, o hay que solicitar a mano? | Costo operativo |
| ¿Quién contrata: cada negocio o un grupo? | Organización de la fase 0 |
| ¿Factura a cada negocio? | Deducibilidad y control |

## Qué revisar en los términos

### Precio

- [ ] Tarifa base y por distancia.
- [ ] Recargos por demanda, lluvia, espera o cancelación.
- [ ] Quién fija los cambios de precio y con qué aviso.
- [ ] Si hay consumo mínimo o cuota mensual.

### Servicio

- [ ] Tiempo de asignación y de recogida comprometido, si lo hay.
- [ ] Qué pasa si no hay repartidor disponible.
- [ ] Seguimiento en tiempo real y prueba de entrega.
- [ ] Atención a incidencias y sus plazos.

### Responsabilidad

- [ ] Quién responde por pedidos dañados, perdidos o tardíos, y con qué límite.
- [ ] Cómo se reclama y en qué plazo.
- [ ] Seguro de la mercancía y de daños a terceros.

### Relación con quienes reparten

- [ ] El proveedor declara que cumple sus obligaciones laborales y de seguridad social con quienes reparten.
- [ ] El negocio no dirige a los repartidores del proveedor.
- [ ] Si el proveedor está inscrito en el registro de servicios especializados, o por qué no lo necesita. (pregunta abierta)

La ley dice que los usuarios de una plataforma digital no son patrones ni responsables solidarios de sus trabajadores. Falta confirmar que un negocio que compra entregas es "usuario" en ese sentido. Ver `legal/laboral/03-plataformas-digitales.md`.

### Datos

- [ ] Qué datos del cliente recibe el proveedor: lo mínimo es nombre, dirección y teléfono.
- [ ] Para qué puede usarlos. Debe ser solo para esa entrega.
- [ ] Si puede contactar al cliente para sus propios fines. No debería.
- [ ] Cuánto tiempo los conserva.

Este punto es el más delicado cuando el proveedor de reparto es, a la vez, la aplicación de la que se quiere independizar a los clientes.

### Exclusividad y competencia

- [ ] Que no impida usar otros proveedores.
- [ ] Que no impida operar una flota propia.
- [ ] Que no condicione el precio a mantener la presencia en su aplicación de pedidos.

### Salida

- [ ] Plazo y forma de terminación.
- [ ] Qué pasa con los datos al terminar.

## Recomendaciones

1. **Dos proveedores.** Uno principal y uno de respaldo, para no depender de los precios ni de la disponibilidad de uno.
2. **Cotización por escrito**, con fecha, para cargarla en el modelo.
3. **Un mes de prueba** midiendo tiempos e incidencias reales antes de migrar clientes.
4. **Revisar los datos** que realmente recibe el proveedor en cada entrega.
5. **Proveedores locales.** Una empresa de mensajería de la zona, con empleados formales, puede ofrecer condiciones negociables y es coherente con el proyecto. Hay que verificar su cumplimiento laboral.

## Qué pedir a un proveedor local

Con un proveedor pequeño sí se puede negociar. Pedir:

- Contrato escrito, con tarifa fija por un periodo.
- Constancia de alta de su personal en la seguridad social y de estar al corriente.
- Su inscripción en el registro de servicios especializados, si aplica.
- Niveles de servicio como los del documento 03.
- Cláusula de datos como la del contrato modelo.
