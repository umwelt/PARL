---
resumen: "Cómo elegir la zona: densidad, distancias, número de negocios y entregas por hora."
modulo: operacion
tipo: guia
fases: [0]
estado: borrador
revision_profesional: false
---
# 01. Elección de zona

El modelo depende de una sola variable: cuántas entregas hace un repartidor por hora pagada. Esa cifra sale de la densidad, no del tamaño de la ciudad. Una zona pequeña y densa funciona mejor que una grande y dispersa.

## Qué es una zona

Un área continua donde un repartidor puede ir del negocio al cliente y volver en unos 20 a 25 minutos, espera incluida. En la práctica:

- Radio de 2 a 2.5 km desde el centro de los negocios. En una ciudad muy densa puede bajar a 1.5 km.
- Sin barreras que partan los trayectos: vías rápidas sin cruce, ríos, vías de tren.
- Los negocios concentrados, no repartidos por el borde.

## Criterios de selección

Puntúa cada zona candidata de 0 a 2 en cada criterio.

| Criterio | 0 | 1 | 2 |
|---|---|---|---|
| Negocios independientes con reparto en el radio | Menos de 20 | De 20 a 50 | Más de 50 |
| Negocios que ya reciben pedidos directos | Pocos | La mitad | La mayoría |
| Densidad de vivienda y oficinas | Baja | Media | Alta |
| Distancia típica de los pedidos actuales | Más de 4 km | De 2.5 a 4 km | Menos de 2.5 km |
| Equilibrio entre comida y cena | Un solo pico | Dos picos desiguales | Dos picos parecidos |
| Otros comercios que entregan (farmacias, tiendas) | Ninguno | Algunos | Muchos |
| Organización previa (asociación, grupo de vecinos o de locatarios) | Ninguna | Informal | Formal |
| Cobertura de flotas externas para la fase 0 | Ninguna | Una | Dos o más |

- **12 o más:** buena candidata.
- **De 8 a 11:** posible, con un plan para el criterio más débil.
- **Menos de 8:** buscar otra zona.

Un 0 en cobertura de flotas externas no descarta la zona, pero obliga a arrancar con los repartidores propios de cada negocio, cada uno en sus pedidos.

## Cómo medirlo sin gastar

1. **Recorrido a pie.** Cuenta los negocios con reparto en el radio y anota cuáles tienen repartidor propio.
2. **Las apps como censo.** Abre las tres apps principales con una dirección del centro de la zona y cuenta los negocios independientes listados y sus tiempos de entrega.
3. **Cinco conversaciones.** Pregunta a cinco dueños cuántos pedidos hacen al día, por qué canal, a qué distancia y qué comisión pagan. Usa `plantillas/linea-base-negocios.csv`.
4. **Flotas externas.** Pide cotización a cada flota disponible para una entrega de 2 km dentro de la zona.

## Para Ciudad de México

La ciudad tiene muchas zonas que cumplen la densidad. La elección depende entonces de dos cosas que la densidad no da:

- **Organización previa:** dónde hay ya un grupo de negocios que se conoce y confía entre sí.
- **Mezcla de comida y cena:** las zonas de oficinas concentran la comida y quedan vacías por la noche; las residenciales, al revés. Una zona mixta ocupa mejor a la flota.

Esta guía no recomienda colonias concretas porque no tiene datos de campo. La primera zona debe elegirse con el recorrido y las conversaciones descritas arriba.

## Punto de control

- [ ] Zona delimitada en un mapa, con su radio.
- [ ] Al menos 40 negocios con reparto identificados dentro.
- [ ] Datos de línea base de al menos cinco negocios.
- [ ] Cotización vigente de al menos una flota externa, o decisión explícita de arrancar sin ella.
- [ ] Supuestos de la zona cargados en `modelo/supuestos/`.
