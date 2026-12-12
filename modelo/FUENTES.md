---
resumen: "Fuentes de los supuestos del modelo económico."
modulo: modelo
tipo: fuentes
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Fuentes de los datos del modelo

Consultadas el 11 de diciembre de 2026. Varias son prensa o despachos que resumen la norma: conviene sustituirlas por la publicación oficial cuando se use el modelo para decidir.

## Datos

| Dato | Valor usado | Fuente |
|---|---|---|
| Salario mínimo general 2027 | 348.12 diarios, 10,588.65 mensuales, vigente desde el 1 de enero de 2027 | Anuncio del Gobierno de México del 7 de diciembre de 2026. Resumen: https://www.elcontribuyente.mx/2026/12/es-oficial-el-salario-minimo-sube-10-5-en-2027-y-5-en-la-frontera/ |
| Salario mínimo en la frontera norte 2027 | 462.91 diarios, 14,080.18 mensuales | Misma fuente |
| Jornada semanal en 2027 | 46 horas | Nota de EFE sobre el anuncio del salario mínimo: https://www.telemundo51.com/noticias/mexico/mexico-aumento-salario-minimo-frontera-2027/2857620/ |
| Impuesto sobre nóminas de Ciudad de México | 4% | Código Fiscal de la Ciudad de México, artículo 158. Resumen: https://siemprealdia.co/mexico/fiscal/reformas-al-codigo-fiscal-de-la-cdmx/ |
| Costo patronal de referencia | 1.35 pesos por cada peso de sueldo mínimo en CDMX | https://praxiumconsultores.com/blog/costo-de-un-empleado-con-salario-minimo-2026-para-el-patron |
| Cuotas patronales para un sueldo de 12,000 | Cerca de 3,090 de IMSS e Infonavit; 3,570 con el impuesto sobre nóminas de CDMX | https://praxiumconsultores.com/blog/cuotas-obrero-patronales-imss-2026-cuanto-paga-el-patron |
| Comisión de las apps de reparto | Entre 15% y 30% por pedido | https://www.mercadopago.com.mx/blog/comparativa-apps-delivery-food-trucks |
| Tarifa de reparto subcontratado | 49 más impuestos hasta 3 km, 5 por kilómetro adicional (precio de 2023) | https://www.uber.com/mx/es/newsroom/uber-direct |
| Régimen laboral de plataformas digitales | Capítulo IX Bis de la Ley Federal del Trabajo | Diario Oficial de la Federación, 24 de diciembre de 2024: https://dof.gob.mx/nota_detalle.php?codigo=5746132&fecha=24/12/2024 |
| Restaurantes con reparto que tienen repartidores propios | 85.1% en Jalisco, mayo de 2024 | Encuesta a restaurantes 2024, IIEG Jalisco: https://iieg.gob.mx/ns/wp-content/uploads/2024/06/Encuesta-a-restaurantes-2024-20240627.pdf |

## Cómo se construyó el factor de carga

| Componente | Valor | Origen |
|---|---|---|
| Seguridad social (IMSS e Infonavit) | 26% | Aproximación a partir del ejemplo de 12,000 de sueldo |
| Impuesto sobre nóminas | 4% | Dato de CDMX |
| Aguinaldo y prima vacacional | 5% | Aproximación a partir del ejemplo de salario mínimo |
| Riesgo adicional | 5% | SUPUESTO: prima de riesgo de trabajo más alta para reparto en moto |
| **Factor total** | **1.40** | |

## Supuestos sin fuente

Son estimaciones del ejercicio y deben sustituirse por datos de la zona: número de negocios, pedidos por negocio, conversión desde apps, ticket promedio, envío que paga el cliente, comisión de tarjeta, sueldo del repartidor, costo del vehículo, gastos fijos, reparto de pedidos por franja, plan de turnos, tope de entregas por hora, reserva y todos los importes de arranque.
