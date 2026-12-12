---
resumen: "Lo que solo se puede saber en la calle en Ciudad de México y aún no se ha comprobado."
modulo: local
tipo: referencia
fases: [0, 1, 2]
estado: borrador
revision_profesional: false
---
# Ciudad de México: pendientes de campo

Todo lo que hay en el repositorio sobre la ciudad se escribió desde fuentes públicas, sin pisar la calle. Esta es la lista de lo que solo se puede saber sobre el terreno, en orden de prioridad.

## 1. Elegir la zona

Aplicar `operacion/01-eleccion-de-zona.md` a dos o tres candidatas.

- [ ] Delimitar cada candidata en un mapa, con radio de 2 a 2.5 km.
- [ ] Contar negocios independientes con reparto.
- [ ] Anotar cuántos tienen repartidor propio.
- [ ] Puntuar con la tabla de criterios.
- [ ] Identificar si hay una asociación de comerciantes o un grupo previo.

## 2. Línea base de cinco negocios

Con `operacion/plantillas/linea-base-negocios.csv` y `operacion/plantillas/guion-de-visita.md`.

- [ ] Pedidos diarios por canal.
- [ ] Comisión que pagan.
- [ ] Sobreprecio que aplican en las apps.
- [ ] Ticket promedio.
- [ ] Parte de pagos en efectivo.
- [ ] Distancia típica.
- [ ] Reparto entre comida y cena.
- [ ] Qué les molesta más de las apps.
- [ ] Si conservan contacto con sus clientes habituales.

## 3. Cotizaciones

- [ ] Reparto subcontratado: precio vigente, recargos por demanda y lluvia, si acepta efectivo, cobertura de la zona. Es el dato que más mueve el modelo.
- [ ] Un segundo proveedor, si existe.
- [ ] Una empresa local de mensajería con empleados formales.
- [ ] Pasarela de pagos con división entre beneficiarios.
- [ ] Seguros, con las preguntas de `seguridad/07-seguros.md`.
- [ ] Notario o corredor, para la constitución.

## 4. Conversaciones con repartidores

- [ ] Hablar con al menos cinco personas que repartan en la zona.
- [ ] Cuánto ganan por hora, cuántas horas trabajan, qué gastos tienen.
- [ ] Qué calles y horas evitan.
- [ ] Qué les parecería un empleo con sueldo fijo y turnos, y qué sueldo lo haría atractivo. El modelo supone 13,000 al mes: hay que comprobar que ese sueldo compite.
- [ ] Si hay un grupo organizado interesado en una cooperativa.

## 5. Consultas profesionales

- [ ] Abogado laboral: las 24 preguntas de `legal/laboral/06-preguntas-para-el-abogado.md`, empezando por las que bloquean.
- [ ] Fiscalista: las de `legal/fiscal-pagos/05-preguntas-para-el-fiscalista.md`.
- [ ] Notario: las de `legal/societario/07-preguntas-para-el-notario.md`.
- [ ] Texto vigente del reglamento de tránsito sobre carga en motocicleta.

## 6. Autoridades y organizaciones

- [ ] Estado de las mesas de trabajo sobre la regulación del reparto.
- [ ] Programas de capacitación para motociclistas.
- [ ] Programas de fomento cooperativo y de financiación.
- [ ] Colectivos de repartidores.
- [ ] Asociaciones de restaurantes, y qué pasó con sus iniciativas anteriores de reparto propio.

## Con qué se vuelve

Cada punto termina en un cambio en el repositorio:

| Averiguación | Dónde se registra |
|---|---|
| Zona y línea base | `modelo/supuestos/`, con un archivo nuevo para la zona |
| Cotizaciones | El mismo archivo de supuestos y `FUENTES.md` |
| Sueldo de referencia | Supuestos del modelo |
| Respuestas legales | El documento legal que corresponda, con su ficha actualizada |
| Reglas de tránsito | `transito-y-reparto.md` |
| Organizaciones | `README.md` de esta carpeta |
