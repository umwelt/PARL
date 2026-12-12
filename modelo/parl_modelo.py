#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Modelo económico de PARL.

Calcula el costo por entrega de una entidad local de reparto y lo compara
con la comisión de una app y con el reparto subcontratado.

Uso:
    python3 modelo/parl_modelo.py modelo/supuestos/cdmx-2027.toml
    python3 modelo/parl_modelo.py modelo/supuestos/cdmx-2027.toml --json

Solo usa la biblioteca estándar (Python 3.11 o posterior).
"""

from __future__ import annotations

import json
import math
import sys
import tomllib
from pathlib import Path


# --------------------------------------------------------------------------
# Carga y validación
# --------------------------------------------------------------------------

def cargar(ruta: str | Path) -> dict:
    """Lee un archivo de supuestos en formato TOML."""
    with open(ruta, "rb") as archivo:
        return tomllib.load(archivo)


def avisos(s: dict) -> list[str]:
    """Devuelve advertencias sobre supuestos incoherentes o fuera de norma."""
    lista = []
    partes = sum(f["parte"] for f in s["franjas"].values())
    if abs(partes - 1) > 1e-9:
        lista.append(f"Las partes de las franjas suman {partes:.2f} y deben sumar 1.")
    lab = s["laboral"]
    if lab["sueldo_mensual"] < lab["salario_minimo_mensual"]:
        lista.append("El sueldo mensual está por debajo del salario mínimo.")
    if not 0 <= s["demanda"]["conversion_final"] <= 1:
        lista.append("La conversión final debe estar entre 0 y 1.")
    return lista


# --------------------------------------------------------------------------
# Cálculos básicos
# --------------------------------------------------------------------------

def factor_carga(s: dict) -> float:
    """Costo patronal total por cada peso de sueldo."""
    return 1 + sum(s["laboral"]["carga"].values())


def costo_hora(s: dict, sueldo: float | None = None) -> float:
    """Costo de una hora pagada de repartidor, con vehículo."""
    lab = s["laboral"]
    sueldo = lab["sueldo_mensual"] if sueldo is None else sueldo
    mensual = sueldo * factor_carga(s) + s["flota"]["costo_vehiculo_mes"]
    return mensual / lab["horas_pagadas_mes"]


def rampa(s: dict) -> list[dict]:
    """Pedidos diarios del canal propio en cada semana de medición."""
    d = s["demanda"]
    final = max(d["semanas_rampa"])
    directos = d["negocios"] * d["pedidos_directos_por_negocio_dia"]
    filas = []
    for semana in d["semanas_rampa"]:
        convertidos = (
            d["negocios"] * d["pedidos_app_por_negocio_dia"]
            * d["conversion_final"] * semana / final
        )
        filas.append({
            "semana": semana,
            "directos": directos,
            "convertidos": convertidos,
            "total": directos + convertidos,
        })
    return filas


def pedidos_dia(s: dict) -> float:
    """Pedidos diarios al final de la rampa."""
    return rampa(s)[-1]["total"]


def horas_pagadas_dia(s: dict) -> float:
    f = s["flota"]
    return (
        f["tiempo_completo"] * f["horas_turno_completo"]
        + (f["medio_turno_comida"] + f["medio_turno_cena"]) * f["horas_medio_turno"]
    )


def fijos_dia(s: dict) -> float:
    return s["entidad"]["gastos_fijos_mes"] / s["demanda"]["dias_operacion_mes"]


def paga_negocio(costo_entrega: float, s: dict) -> float:
    """Lo que paga el negocio por pedido: costo, menos el envío del cliente, más el cobro."""
    c = s["comparacion"]
    return costo_entrega - c["envio_cliente"] + c["comision_tarjeta"]


def paga_con_app(s: dict) -> float:
    return s["demanda"]["ticket_promedio"] * s["comparacion"]["comision_app"]


def paga_propia_teorica(s: dict, pedidos: float, entregas_hora: float,
                        sueldo: float | None = None) -> float:
    """Lo que paga el negocio con flota propia para un volumen y una productividad dados."""
    costo = costo_hora(s, sueldo) / entregas_hora + (
        s["entidad"]["gastos_fijos_mes"] / (pedidos * s["demanda"]["dias_operacion_mes"])
    )
    return paga_negocio(costo, s)


# --------------------------------------------------------------------------
# Escenarios
# --------------------------------------------------------------------------

def escenario_propia(s: dict) -> dict:
    """Flota propia con el plan de turnos de los supuestos."""
    n = pedidos_dia(s)
    horas = horas_pagadas_dia(s)
    ch = costo_hora(s)
    flota = horas * ch
    costo = (flota + fijos_dia(s)) / n
    return {
        "pedidos_dia": n,
        "horas_pagadas_dia": horas,
        "entregas_por_hora": n / horas,
        "costo_hora": ch,
        "costo_flota_dia": flota,
        "fijos_dia": fijos_dia(s),
        "costo_por_entrega": costo,
        "paga_negocio": paga_negocio(costo, s),
    }


def escenario_subcontratado(s: dict, tarifa: float | None = None) -> dict:
    """Todo el reparto se compra por entrega a una flota externa."""
    tarifa = s["comparacion"]["tarifa_subcontratado"] if tarifa is None else tarifa
    return {"costo_por_entrega": tarifa, "paga_negocio": paga_negocio(tarifa, s)}


def escenario_hibrido(s: dict) -> dict:
    """Repartidores de tiempo completo propios; el excedente de cada franja se subcontrata."""
    n = pedidos_dia(s)
    f = s["flota"]
    propias = 0.0
    externas = 0.0
    for franja in s["franjas"].values():
        pedidos = n * franja["parte"]
        capacidad = f["tiempo_completo"] * f["entregas_hora_maximas"] * franja["horas"]
        propias += min(pedidos, capacidad)
        externas += max(0.0, pedidos - capacidad)
    horas = f["tiempo_completo"] * f["horas_turno_completo"]
    # Las franjas pueden sumar más horas que un turno: la flota propia no puede
    # entregar más de lo que permiten sus horas pagadas al tope de productividad.
    tope = horas * f["entregas_hora_maximas"]
    if propias > tope:
        externas += propias - tope
        propias = tope
    costo_total = (
        horas * costo_hora(s) + fijos_dia(s)
        + externas * s["comparacion"]["tarifa_subcontratado"]
    )
    costo = costo_total / n
    return {
        "entregas_propias_dia": propias,
        "entregas_externas_dia": externas,
        "horas_pagadas_dia": horas,
        "entregas_por_hora_propias": propias / horas,
        "costo_por_entrega": costo,
        "paga_negocio": paga_negocio(costo, s),
    }


# --------------------------------------------------------------------------
# Umbrales
# --------------------------------------------------------------------------

def productividad_para_igualar(s: dict, objetivo_paga: float, pedidos: float | None = None,
                               sueldo: float | None = None) -> float | None:
    """Entregas por hora pagada con las que la flota propia iguala un pago objetivo."""
    c = s["comparacion"]
    n = pedidos_dia(s) if pedidos is None else pedidos
    fijo = s["entidad"]["gastos_fijos_mes"] / (n * s["demanda"]["dias_operacion_mes"])
    margen = objetivo_paga + c["envio_cliente"] - c["comision_tarjeta"] - fijo
    if margen <= 0:
        return None
    return costo_hora(s, sueldo) / margen


def pedidos_para_igualar(s: dict, objetivo_paga: float, entregas_hora: float) -> float | None:
    """Pedidos diarios con los que la flota propia iguala un pago objetivo a una productividad dada."""
    c = s["comparacion"]
    margen = (
        objetivo_paga + c["envio_cliente"] - c["comision_tarjeta"]
        - costo_hora(s) / entregas_hora
    )
    if margen <= 0:
        return None
    return s["entidad"]["gastos_fijos_mes"] / (s["demanda"]["dias_operacion_mes"] * margen)


def umbrales(s: dict) -> dict:
    app = paga_con_app(s)
    sub = escenario_subcontratado(s)["paga_negocio"]
    por_productividad = {}
    for r in s["sensibilidad"]["entregas_hora"]:
        por_productividad[r] = {
            "pedidos_para_igualar_app": pedidos_para_igualar(s, app, r),
            "pedidos_para_igualar_subcontratado": pedidos_para_igualar(s, sub, r),
        }
    return {
        "entregas_hora_para_igualar_app": productividad_para_igualar(s, app),
        "entregas_hora_para_igualar_subcontratado": productividad_para_igualar(s, sub),
        "por_productividad": por_productividad,
    }


# --------------------------------------------------------------------------
# Cobertura de franjas
# --------------------------------------------------------------------------

def cobertura(s: dict) -> list[dict]:
    n = pedidos_dia(s)
    f = s["flota"]
    filas = []
    for nombre, franja in s["franjas"].items():
        en_turno = f["tiempo_completo"]
        if nombre == "comida":
            en_turno += f["medio_turno_comida"]
        elif nombre == "cena":
            en_turno += f["medio_turno_cena"]
        pedidos = n * franja["parte"]
        por_hora = pedidos / franja["horas"]
        necesarias = por_hora / en_turno if en_turno else math.inf
        filas.append({
            "franja": nombre,
            "pedidos": pedidos,
            "pedidos_por_hora": por_hora,
            "repartidores_en_turno": en_turno,
            "entregas_por_repartidor_hora": necesarias,
            "repartidores_minimos": math.ceil(por_hora / f["entregas_hora_maximas"] - 1e-9),
            "dentro_del_tope": necesarias <= f["entregas_hora_maximas"] + 1e-9,
        })
    return filas


# --------------------------------------------------------------------------
# Finanzas de la entidad
# --------------------------------------------------------------------------

def finanzas(s: dict) -> dict:
    propia = escenario_propia(s)
    d = s["demanda"]
    e = s["entidad"]
    a = e["arranque"]
    f = s["flota"]
    pedidos_mes = propia["pedidos_dia"] * d["dias_operacion_mes"]
    costo_mes = propia["costo_por_entrega"] * pedidos_mes
    tarifa_total = propia["costo_por_entrega"] * (1 + e["reserva"])
    tarifa_negocio = tarifa_total - s["comparacion"]["envio_cliente"]
    personas = f["tiempo_completo"] + f["medio_turno_comida"] + f["medio_turno_cena"]
    inversion = (
        a["constitucion_y_legal"] + a["equipo_por_repartidor"] * personas
        + a["software_e_integraciones"]
    )
    capital_trabajo = a["meses_capital_trabajo"] * costo_mes
    aportaciones = d["negocios"] * a["aportacion_por_negocio"]
    return {
        "pedidos_mes": pedidos_mes,
        "costo_mes": costo_mes,
        "ingreso_mes": tarifa_total * pedidos_mes,
        "reserva_mes": (tarifa_total - propia["costo_por_entrega"]) * pedidos_mes,
        "tarifa_por_entrega": tarifa_total,
        "tarifa_al_negocio": tarifa_negocio,
        "personas": personas,
        "inversion_inicial": inversion,
        "capital_de_trabajo": capital_trabajo,
        "necesidad_total": inversion + capital_trabajo,
        "aportaciones": aportaciones,
        "brecha_de_financiacion": inversion + capital_trabajo - aportaciones,
    }


def ahorro_anual_por_negocio(s: dict) -> dict:
    """Ahorro anual de un negocio promedio frente a la app, por escenario."""
    por_negocio = pedidos_dia(s) / s["demanda"]["negocios"]
    app = paga_con_app(s)
    pagos = {
        "flota_propia": escenario_propia(s)["paga_negocio"],
        "subcontratado": escenario_subcontratado(s)["paga_negocio"],
        "hibrido": escenario_hibrido(s)["paga_negocio"],
    }
    return {
        "pedidos_por_negocio_dia": por_negocio,
        "ahorro": {k: (app - v) * por_negocio * 365 for k, v in pagos.items()},
    }


# --------------------------------------------------------------------------
# Sensibilidad
# --------------------------------------------------------------------------

def sensibilidad(s: dict) -> dict:
    sen = s["sensibilidad"]
    volumen = [
        {"pedidos_dia": n,
         "paga": {r: paga_propia_teorica(s, n, r) for r in sen["entregas_hora"]}}
        for n in sen["pedidos_dia"]
    ]
    app = paga_con_app(s)
    sueldos = [
        {"sueldo": w,
         "costo_hora": costo_hora(s, w),
         "entregas_hora_para_igualar_app": productividad_para_igualar(s, app, sueldo=w)}
        for w in sen["sueldos"]
    ]
    tarifas = []
    for t in s["comparacion"]["tarifas_subcontratado_sensibilidad"]:
        paga = escenario_subcontratado(s, t)["paga_negocio"]
        tarifas.append({
            "tarifa": t,
            "paga_negocio": paga,
            "entregas_hora_para_igualar": productividad_para_igualar(s, paga),
        })
    return {"volumen": volumen, "sueldos": sueldos, "tarifas_subcontratado": tarifas}


# --------------------------------------------------------------------------
# Resultado completo
# --------------------------------------------------------------------------

def calcular(s: dict) -> dict:
    propia = escenario_propia(s)
    sub = escenario_subcontratado(s)
    hib = escenario_hibrido(s)
    app = paga_con_app(s)
    opciones = {
        "App": app,
        "Flota propia": propia["paga_negocio"],
        "Reparto subcontratado": sub["paga_negocio"],
        "Híbrido": hib["paga_negocio"],
    }
    return {
        "zona": s["zona"],
        "avisos": avisos(s),
        "factor_carga": factor_carga(s),
        "rampa": rampa(s),
        "paga_con_app": app,
        "flota_propia": propia,
        "subcontratado": sub,
        "hibrido": hib,
        "opcion_mas_barata": min(opciones, key=opciones.get),
        "umbrales": umbrales(s),
        "cobertura": cobertura(s),
        "finanzas": finanzas(s),
        "ahorro_anual": ahorro_anual_por_negocio(s),
        "sensibilidad": sensibilidad(s),
    }


# --------------------------------------------------------------------------
# Informe en Markdown
# --------------------------------------------------------------------------

def _n(x: float | None, dec: int = 2) -> str:
    if x is None:
        return "no se alcanza"
    return f"{x:,.{dec}f}"


def _tabla(encabezados: list[str], filas: list[list[str]]) -> str:
    lineas = ["| " + " | ".join(encabezados) + " |",
              "|" + "|".join(["---"] * len(encabezados)) + "|"]
    lineas += ["| " + " | ".join(f) + " |" for f in filas]
    return "\n".join(lineas)


def informe(s: dict, origen: str = "") -> str:
    r = calcular(s)
    z = r["zona"]
    p, sub, hib, fin = r["flota_propia"], r["subcontratado"], r["hibrido"], r["finanzas"]
    u = r["umbrales"]
    resumen = json.dumps(f"Resultados generados del modelo económico: {z['nombre']}, {z['anio']}.",
                         ensure_ascii=False)
    # Ficha para la capa de agentes (ver agentes/README.md).
    out = ["---", f"resumen: {resumen}", "modulo: modelo", "tipo: resultado", "fases: [0, 1, 2]",
           "estado: generado", "revision_profesional: false", "---",
           f"# Resultados del modelo: {z['nombre']} ({z['anio']})", ""]
    out.append("Archivo generado por `modelo/parl_modelo.py`. No lo edites a mano: "
               "cambia los supuestos y vuelve a generarlo.")
    if origen:
        out.append(f"\nSupuestos: `{origen}`. Importes en {z['moneda']}.")
    if r["avisos"]:
        out += ["", "## Avisos", ""] + [f"- {a}" for a in r["avisos"]]

    out += ["", "## Resumen", "", _tabla(
        ["Opción", "Lo que paga el negocio por pedido"],
        [["App con comisión", _n(r["paga_con_app"])],
         ["Flota propia (plan de turnos de los supuestos)", _n(p["paga_negocio"])],
         ["Reparto subcontratado", _n(sub["paga_negocio"])],
         ["Híbrido (tiempo completo propio y excedente subcontratado)", _n(hib["paga_negocio"])]]),
        "", f"Opción más barata con estos supuestos: **{r['opcion_mas_barata']}**."]

    out += ["", "## Rampa de pedidos", "", _tabla(
        ["Semana", "Pedidos directos agrupados", "Convertidos desde apps", "Total al día"],
        [[str(f["semana"]), _n(f["directos"], 0), _n(f["convertidos"], 0), _n(f["total"], 0)]
         for f in r["rampa"]])]

    out += ["", "## Costo por entrega con flota propia", "", _tabla(
        ["Concepto", "Valor"],
        [["Pedidos al día", _n(p["pedidos_dia"], 0)],
         ["Horas pagadas de reparto al día", _n(p["horas_pagadas_dia"], 0)],
         ["Entregas por hora pagada", _n(p["entregas_por_hora"])],
         ["Factor de carga patronal", _n(r["factor_carga"])],
         ["Costo por hora de repartidor", _n(p["costo_hora"])],
         ["Costo de repartidores al día", _n(p["costo_flota_dia"])],
         ["Gastos fijos al día", _n(p["fijos_dia"])],
         ["Costo por entrega", _n(p["costo_por_entrega"])],
         ["Lo que paga el negocio", _n(p["paga_negocio"])]])]

    out += ["", "## Escenario híbrido", "", _tabla(
        ["Concepto", "Valor"],
        [["Entregas propias al día", _n(hib["entregas_propias_dia"], 1)],
         ["Entregas subcontratadas al día", _n(hib["entregas_externas_dia"], 1)],
         ["Horas pagadas al día", _n(hib["horas_pagadas_dia"], 0)],
         ["Entregas por hora pagada de la flota propia", _n(hib["entregas_por_hora_propias"])],
         ["Costo por entrega", _n(hib["costo_por_entrega"])],
         ["Lo que paga el negocio", _n(hib["paga_negocio"])]])]

    out += ["", "## Umbrales", "", _tabla(
        ["Umbral", "Valor"],
        [["Entregas por hora pagada para igualar a la app",
          _n(u["entregas_hora_para_igualar_app"])],
         ["Entregas por hora pagada para igualar al subcontratado",
          _n(u["entregas_hora_para_igualar_subcontratado"])]]),
        "", _tabla(
        ["Entregas por hora", "Pedidos diarios para igualar a la app",
         "Pedidos diarios para igualar al subcontratado"],
        [[_n(k, 1), _n(v["pedidos_para_igualar_app"], 0),
          _n(v["pedidos_para_igualar_subcontratado"], 0)]
         for k, v in u["por_productividad"].items()])]

    out += ["", "## Cobertura por franja", "", _tabla(
        ["Franja", "Pedidos", "Pedidos por hora", "Repartidores en turno",
         "Entregas por repartidor y hora", "Repartidores mínimos", "Dentro del tope"],
        [[f["franja"], _n(f["pedidos"], 0), _n(f["pedidos_por_hora"], 1),
          str(f["repartidores_en_turno"]), _n(f["entregas_por_repartidor_hora"]),
          str(f["repartidores_minimos"]), "sí" if f["dentro_del_tope"] else "NO"]
         for f in r["cobertura"]])]

    out += ["", "## Finanzas de la entidad con flota propia", "", _tabla(
        ["Concepto", "Valor"],
        [["Pedidos al mes", _n(fin["pedidos_mes"], 0)],
         ["Costo mensual", _n(fin["costo_mes"], 0)],
         ["Tarifa por entrega con reserva", _n(fin["tarifa_por_entrega"])],
         ["Parte de la tarifa que paga el negocio", _n(fin["tarifa_al_negocio"])],
         ["Ingreso mensual", _n(fin["ingreso_mes"], 0)],
         ["Aportación mensual al fondo de reserva", _n(fin["reserva_mes"], 0)],
         ["Personas en la flota", str(fin["personas"])],
         ["Inversión inicial", _n(fin["inversion_inicial"], 0)],
         ["Capital de trabajo", _n(fin["capital_de_trabajo"], 0)],
         ["Necesidad total de arranque", _n(fin["necesidad_total"], 0)],
         ["Aportaciones de los negocios", _n(fin["aportaciones"], 0)],
         ["Brecha de financiación", _n(fin["brecha_de_financiacion"], 0)]])]

    ah = r["ahorro_anual"]
    out += ["", "## Ahorro anual por negocio frente a la app", "",
            f"Negocio promedio con {_n(ah['pedidos_por_negocio_dia'], 0)} pedidos diarios en el canal propio.",
            "", _tabla(["Escenario", "Ahorro anual"],
                       [["Flota propia", _n(ah["ahorro"]["flota_propia"], 0)],
                        ["Reparto subcontratado", _n(ah["ahorro"]["subcontratado"], 0)],
                        ["Híbrido", _n(ah["ahorro"]["hibrido"], 0)]])]

    sen = r["sensibilidad"]
    productividades = list(sen["volumen"][0]["paga"].keys())
    out += ["", "## Sensibilidad", "",
            "### Lo que paga el negocio con flota propia, según volumen y productividad", "",
            _tabla(["Pedidos al día"] + [f"A {_n(x, 1)} entregas por hora" for x in productividades],
                   [[_n(f["pedidos_dia"], 0)] + [_n(f["paga"][x]) for x in productividades]
                    for f in sen["volumen"]]),
            "", "### Según el sueldo del repartidor", "",
            _tabla(["Sueldo mensual", "Costo por hora", "Entregas por hora para igualar a la app"],
                   [[_n(f["sueldo"], 0), _n(f["costo_hora"]),
                     _n(f["entregas_hora_para_igualar_app"])] for f in sen["sueldos"]]),
            "", "### Según la tarifa del reparto subcontratado", "",
            _tabla(["Tarifa por entrega", "Lo que paga el negocio",
                    "Entregas por hora para que la flota propia lo iguale"],
                   [[_n(f["tarifa"], 0), _n(f["paga_negocio"]),
                     _n(f["entregas_hora_para_igualar"])] for f in sen["tarifas_subcontratado"]])]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    s = cargar(argv[1])
    if "--json" in argv:
        print(json.dumps(calcular(s), ensure_ascii=False, indent=2, default=str))
    else:
        print(informe(s, argv[1]), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
