#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Valida el informe trimestral de indicadores de una zona PARL.

Uso:
    python3 indicadores/validar.py indicadores/plantilla-trimestral.csv

Comprueba la coherencia de los datos y los puntos de la carta de principios
que se pueden verificar con números, y calcula los indicadores derivados.
Devuelve 1 si hay errores y 0 si no.

Solo usa la biblioteca estándar.
"""

from __future__ import annotations

import csv
import sys

ENTEROS = [
    "anio", "trimestre", "fase", "negocios_activos", "dias_de_operacion",
    "entregas", "entregas_personal_propio", "personas_reparto",
    "personas_con_seguridad_social", "accidentes_sin_incapacidad",
    "accidentes_con_incapacidad", "accidentes_graves", "fallecimientos",
    "asaltos", "casi_accidentes", "miembros_con_voto", "asambleas",
    "meses_con_cuentas",
]
DECIMALES = [
    "horas_pagadas_reparto", "costo_total_reparto", "tarifa_por_entrega",
    "envio_medio_cliente", "costo_medio_cobro", "tiempo_medio_entrega_min",
    "tiempo_p90_entrega_min", "entregas_a_tiempo_pct", "incidencias_pct",
    "sueldo_base_tiempo_completo", "salario_minimo_mensual",
    "horas_semanales_medias", "horas_semanales_maximas", "jornada_maxima_legal",
]
CAMPOS = ["zona"] + ENTEROS + DECIMALES

# Por debajo de este número no se publican desgloses (ver publicacion.md).
MINIMO_PARA_PUBLICAR = 5


def leer(ruta: str) -> list[dict]:
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def convertir(fila: dict) -> tuple[dict, list[str]]:
    """Convierte los textos a números. Devuelve la fila y los errores de formato."""
    errores = []
    datos = {"zona": (fila.get("zona") or "").strip()}
    for campo in CAMPOS:
        if campo not in fila:
            errores.append(f"Falta la columna '{campo}'.")
    for campo, tipo in [(c, int) for c in ENTEROS] + [(c, float) for c in DECIMALES]:
        texto = (fila.get(campo) or "").strip()
        if texto == "":
            datos[campo] = None
            continue
        try:
            datos[campo] = tipo(texto)
        except ValueError:
            errores.append(f"'{campo}' no es un número válido: {texto!r}.")
            datos[campo] = None
    return datos, errores


def derivados(d: dict) -> dict:
    """Indicadores que se calculan a partir del informe."""
    def div(a, b):
        return a / b if a is not None and b else None

    costo = div(d["costo_total_reparto"], d["entregas"])
    paga = None
    if costo is not None and d["envio_medio_cliente"] is not None and d["costo_medio_cobro"] is not None:
        paga = costo - d["envio_medio_cliente"] + d["costo_medio_cobro"]
    accidentes = None
    if None not in (d["accidentes_sin_incapacidad"], d["accidentes_con_incapacidad"], d["accidentes_graves"]):
        accidentes = (d["accidentes_sin_incapacidad"] + d["accidentes_con_incapacidad"]
                      + d["accidentes_graves"])
    tasa = None
    if accidentes is not None and d["entregas_personal_propio"]:
        tasa = accidentes * 100000 / d["entregas_personal_propio"]
    subcontratada = None
    if d["entregas"] and d["entregas_personal_propio"] is not None:
        subcontratada = 100 * (d["entregas"] - d["entregas_personal_propio"]) / d["entregas"]
    return {
        "entregas_diarias_medias": div(d["entregas"], d["dias_de_operacion"]),
        "costo_por_entrega": costo,
        "entregas_por_hora_pagada": div(d["entregas_personal_propio"], d["horas_pagadas_reparto"]),
        "paga_el_negocio": paga,
        "parte_subcontratada_pct": subcontratada,
        "relacion_con_salario_minimo": div(d["sueldo_base_tiempo_completo"], d["salario_minimo_mensual"]),
        "accidentes_por_100000_entregas": tasa,
    }


def comprobar(d: dict) -> tuple[list[str], list[str]]:
    """Devuelve (errores, avisos) de una fila ya convertida."""
    errores, avisos = [], []

    def tiene(*campos):
        return all(d[c] is not None for c in campos)

    if not d["zona"]:
        errores.append("Falta el nombre de la zona.")
    if tiene("trimestre") and d["trimestre"] not in (1, 2, 3, 4):
        errores.append("El trimestre debe ser 1, 2, 3 o 4.")
    if tiene("fase") and d["fase"] not in (0, 1, 2):
        errores.append("La fase debe ser 0, 1 o 2.")

    for campo in ENTEROS + DECIMALES:
        if d[campo] is not None and d[campo] < 0:
            errores.append(f"'{campo}' no puede ser negativo.")
    for campo in ("entregas_a_tiempo_pct", "incidencias_pct"):
        if d[campo] is not None and d[campo] > 100:
            errores.append(f"'{campo}' no puede superar 100.")

    if tiene("entregas", "entregas_personal_propio") and d["entregas_personal_propio"] > d["entregas"]:
        errores.append("Las entregas con personal propio superan las entregas totales.")
    if tiene("tiempo_medio_entrega_min", "tiempo_p90_entrega_min") \
            and d["tiempo_p90_entrega_min"] < d["tiempo_medio_entrega_min"]:
        avisos.append("El percentil 90 del tiempo de entrega es menor que la media: revisar el cálculo.")
    if tiene("meses_con_cuentas") and d["meses_con_cuentas"] > 3:
        errores.append("Un trimestre tiene como máximo 3 meses con cuentas.")

    # Carta, punto 1.1: toda persona que reparte tiene alta en la seguridad social.
    if tiene("personas_reparto", "personas_con_seguridad_social"):
        if d["personas_con_seguridad_social"] > d["personas_reparto"]:
            errores.append("Hay más personas con seguridad social que personas que reparten.")
        elif d["personas_con_seguridad_social"] < d["personas_reparto"]:
            faltan = d["personas_reparto"] - d["personas_con_seguridad_social"]
            errores.append(f"Carta 1.1: {faltan} persona(s) que reparten sin alta en la seguridad social.")

    # Carta, punto 1.3: salario mínimo y jornada legal.
    if tiene("sueldo_base_tiempo_completo", "salario_minimo_mensual") \
            and d["personas_reparto"] and d["sueldo_base_tiempo_completo"] < d["salario_minimo_mensual"]:
        errores.append("Carta 1.3: el sueldo base está por debajo del salario mínimo.")
    if tiene("horas_semanales_maximas", "jornada_maxima_legal") \
            and d["horas_semanales_maximas"] > d["jornada_maxima_legal"]:
        errores.append("Carta 1.3: alguna persona superó la jornada máxima legal.")
    if tiene("horas_semanales_medias", "horas_semanales_maximas") \
            and d["horas_semanales_medias"] > d["horas_semanales_maximas"]:
        errores.append("Las horas semanales medias superan a las máximas.")

    # Coherencia entre fase y plantilla.
    if tiene("fase", "personas_reparto"):
        if d["fase"] == 0 and d["personas_reparto"] > 0:
            avisos.append("Fase 0 con personal de reparto propio: confirmar que existe una entidad que lo emplea.")
        if d["fase"] >= 1 and d["personas_reparto"] == 0:
            errores.append("Fase 1 o 2 sin personas que reparten.")
    if tiene("entregas_personal_propio", "horas_pagadas_reparto") \
            and d["entregas_personal_propio"] > 0 and d["horas_pagadas_reparto"] == 0:
        errores.append("Hay entregas con personal propio y ninguna hora pagada de reparto.")

    # Carta, punto 5.1: cuentas a los miembros.
    if tiene("fase", "meses_con_cuentas") and d["fase"] >= 1 and d["meses_con_cuentas"] < 3:
        avisos.append("Carta 5.1: no se presentaron cuentas a los miembros todos los meses.")

    # Avisos de seguridad y de tamaño.
    if tiene("fallecimientos") and d["fallecimientos"] > 0:
        avisos.append("Hubo fallecimientos: la declaración debe explicar las medidas tomadas.")
    if tiene("accidentes_graves") and d["accidentes_graves"] > 0:
        avisos.append("Hubo accidentes graves: la declaración debe explicar las medidas tomadas.")
    if tiene("casi_accidentes", "accidentes_con_incapacidad") \
            and d["casi_accidentes"] == 0 and d["accidentes_con_incapacidad"] > 0:
        avisos.append("Hay accidentes con incapacidad y ningún casi accidente reportado: es probable que no se estén reportando.")
    if tiene("personas_reparto") and 0 < d["personas_reparto"] < MINIMO_PARA_PUBLICAR:
        avisos.append(f"Menos de {MINIMO_PARA_PUBLICAR} personas: publicar los indicadores de trabajo sin desgloses.")
    if tiene("negocios_activos") and 0 < d["negocios_activos"] < MINIMO_PARA_PUBLICAR:
        avisos.append(f"Menos de {MINIMO_PARA_PUBLICAR} negocios: no publicar datos que permitan identificar a uno.")

    der = derivados(d)
    if der["entregas_por_hora_pagada"] is not None and der["entregas_por_hora_pagada"] > 4:
        avisos.append("Más de 4 entregas por hora pagada: revisar el dato y que no haya presión de tiempo.")
    return errores, avisos


def informe(ruta: str) -> tuple[str, int]:
    """Texto del resultado y número de filas con errores."""
    filas = leer(ruta)
    if not filas:
        return "El archivo no tiene filas.\n", 1
    salida, con_errores = [], 0
    for numero, fila in enumerate(filas, start=1):
        datos, formato = convertir(fila)
        errores, avisos = comprobar(datos)
        errores = formato + errores
        etiqueta = datos["zona"] or f"fila {numero}"
        salida.append(f"## {etiqueta}, {datos['anio']} T{datos['trimestre']}")
        if errores:
            con_errores += 1
            salida += [f"ERROR: {e}" for e in errores]
        salida += [f"Aviso: {a}" for a in avisos]
        if not errores and not avisos:
            salida.append("Sin errores ni avisos.")
        salida.append("Indicadores derivados:")
        for nombre, valor in derivados(datos).items():
            texto = "no disponible" if valor is None else f"{valor:,.2f}"
            salida.append(f"  {nombre}: {texto}")
        salida.append("")
    return "\n".join(salida), con_errores


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    texto, con_errores = informe(argv[1])
    print(texto, end="")
    return 1 if con_errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
