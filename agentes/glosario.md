---
resumen: "Significado de los términos del protocolo: zona, entidad, fase, compuerta, despacho, papeles, marcas de certeza."
modulo: agentes
tipo: referencia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Glosario

Términos del protocolo, en el sentido en que los usa este repositorio.

## Organización

| Término | Significado |
|---|---|
| **Zona** | Área de dos a tres kilómetros donde un grupo de negocios comparte canal y reparto. También se le llama nodo. Cada zona es autónoma |
| **Negocio miembro** | Restaurante o comercio que participa en la zona |
| **Canal de pedidos** | Página web y flujo por mensajería donde los clientes piden a los negocios de la zona |
| **Entidad** | Persona jurídica de los negocios que presta el servicio de reparto y contrata a quienes reparten, desde la fase 1 |
| **Flota externa** | Proveedor que reparte por entrega. Se usa en la fase 0 y para los picos |
| **Fase 0, 1 y 2** | Canal propio con reparto externo; entidad con repartidores propios; servicio a comercios no socios |
| **Compuerta** | Condición medible que debe cumplirse antes de pasar de fase: A antes de la fase 0, B antes de la fase 1, C antes de la fase 2 |
| **Carta de principios** | Reglas que toda zona debe cumplir para usar el nombre PARL |
| **Declaración de conformidad** | Documento público con el que una zona dice que cumple la carta |
| **Custodio** | Quien mantiene el repositorio, el nombre y la carta. No opera zonas |

## Operación

| Término | Significado |
|---|---|
| **Despacho** | Quien coordina el reparto durante un turno: asigna entregas y vigila tiempos |
| **Coordinación** | Responsable de la operación de la zona |
| **Vigilancia** | Órgano de la entidad que revisa cuentas, medidas y reportes |
| **Entregas por hora pagada** | Variable de la que depende el modelo: entregas hechas entre horas pagadas a quienes reparten |
| **Factor de carga** | Lo que cuesta un trabajador por encima de su sueldo base: seguridad social, prestaciones e impuestos |
| **Agrupación** | Llevar dos pedidos en un mismo viaje, con los límites de la política de asignación |
| **Estado del servicio** | Normal, reducido o suspendido. Lo cambia el despacho por lluvia, inseguridad u otra causa |
| **Incidencia** | Problema con un pedido: falta un producto, llegó tarde, no llegó |
| **Reporte de incidente** | Registro de un accidente, casi accidente, asalto o agresión que afecta a quien reparte |
| **Medida** | Medida disciplinaria. Siempre la decide una persona y puede revisarla otra |
| **Línea base** | Situación de un negocio antes de entrar: pedidos, comisiones, ticket promedio |
| **Liquidación de efectivo** | Entrega al negocio del efectivo cobrado por quien reparte |

## Dinero

| Término | Significado |
|---|---|
| **Pago dividido en origen** | La pasarela reparte el cobro al momento: la venta al negocio, el envío y la propina a quien reparte. El canal nunca guarda el dinero |
| **Tarifa por entrega** | Lo que la entidad cobra al negocio por cada entrega. Depende de la distancia, no del valor del pedido |
| **Cuota** | Pago fijo de cada negocio para sostener el canal. Sustituye a la comisión sobre la venta |
| **Importe** | En el software, siempre en centavos y como número entero |

## Software

| Término | Significado |
|---|---|
| **Papel** | Lo que una persona puede hacer en el sistema: público, cliente, negocio, reparto, despacho, coordinación, vigilancia. Los avisos de proveedores usan el papel proveedor |
| **`x-papeles`** | Campo de cada operación de la API que dice qué papeles pueden llamarla |
| **Requisito negativo** | Algo que el sistema no debe hacer, con una prueba que lo comprueba. Numerados de N1 a N10 |
| **Núcleo** | Servidor de una zona, en `software/nucleo/` |

## Marcas de certeza en los documentos legales

| Marca | Significado |
|---|---|
| **(norma)** | Tomado del texto de una norma citada en las fuentes del documento |
| **(criterio)** | Interpretación de una autoridad o práctica extendida, con su fuente |
| **(por confirmar)** | Conocimiento general que nadie ha contrastado con el texto vigente |
| **(pregunta abierta)** | Sin respuesta clara: hay que llevarlo a un profesional |

## Siglas

| Sigla | Significado |
|---|---|
| **LFT** | Ley Federal del Trabajo |
| **IMSS** | Instituto Mexicano del Seguro Social |
| **REPSE** | Registro de prestadoras de servicios especializados u obras especializadas |
| **CFCRL** | Centro Federal de Conciliación y Registro Laboral |
| **PTU** | Participación de los trabajadores en las utilidades |
| **UMA** | Unidad de medida y actualización, referencia para multas y montos |
| **SAT** | Servicio de Administración Tributaria |
| **Semovi** | Secretaría de Movilidad de la Ciudad de México |
