#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Herramientas de la capa para agentes de PARL.

    python3 agentes/parl_agentes.py validar
    python3 agentes/parl_agentes.py generar [--completo]
    python3 agentes/parl_agentes.py buscar "consulta" [-n 5]
    python3 agentes/parl_agentes.py evaluar [-k 3]

Solo usa la biblioteca estándar (Python 3.11 o posterior).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import tomllib
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REPOSITORIO = "https://github.com/umwelt/PARL"
CRUDO = "https://raw.githubusercontent.com/umwelt/PARL/main"

EXCLUIDOS = {".git", ".github", "node_modules", "__pycache__", ".venv"}
SIN_FICHA = {"CLAUDE.md"}  # Claude Code lo lee como instrucciones: se deja tal cual.

TIPOS = {"guia", "plantilla", "analisis", "referencia", "indice", "fuentes", "preguntas",
         "decision", "especificacion", "gobierno", "resultado"}
ESTADOS = {"borrador", "revisado", "desactualizado", "retirado", "generado"}
CAMPOS = ("resumen", "modulo", "tipo", "fases", "estado", "revision_profesional")
GRUPOS = ("operar una zona", "contribuir al proyecto")
MAX_RESUMEN = 200

# Estado de la tabla de revisión de los documentos legales -> estado de la ficha.
ESTADO_DE_TABLA = {
    "borrador sin revisión": "borrador",
    "revisado": "revisado",
    "desactualizado": "desactualizado",
    "retirado": "retirado",
}

INDICE = RAIZ / "agentes" / "indice-de-tareas.md"
LLMS = RAIZ / "llms.txt"
LLMS_COMPLETO = RAIZ / "llms-full.txt"


# --------------------------------------------------------------------------- fichas

class FichaInvalida(ValueError):
    pass


def documentos() -> list[Path]:
    """Archivos Markdown del repositorio, en orden estable."""
    salida = []
    for ruta in sorted(RAIZ.rglob("*.md")):
        relativa = ruta.relative_to(RAIZ)
        if any(parte in EXCLUIDOS for parte in relativa.parts):
            continue
        salida.append(ruta)
    return salida


def relativa(ruta: Path) -> str:
    return ruta.relative_to(RAIZ).as_posix()


def modulo_de(ruta: str) -> str:
    partes = ruta.split("/")
    return partes[0] if len(partes) > 1 else "raiz"


def separar(texto: str) -> tuple[dict | None, str]:
    """Separa la ficha del cuerpo. Devuelve (None, texto) si no hay ficha."""
    if not texto.startswith("---\n"):
        return None, texto
    fin = texto.find("\n---\n", 4)
    if fin < 0:
        raise FichaInvalida("la ficha no se cierra con '---'")
    return leer_ficha(texto[4:fin]), texto[fin + 5:]


def leer_ficha(bloque: str) -> dict:
    """Lee el YAML mínimo de una ficha: clave: valor, un par por línea."""
    datos = {}
    for numero, linea in enumerate(bloque.splitlines(), 1):
        if not linea.strip():
            continue
        clave, separador, valor = linea.partition(":")
        if not separador or not re.fullmatch(r"[a-z_]+", clave):
            raise FichaInvalida(f"línea {numero} de la ficha no es 'clave: valor'")
        valor = valor.strip()
        if valor in ("true", "false"):
            datos[clave] = valor == "true"
        elif valor.startswith(("\"", "[")):
            try:
                datos[clave] = json.loads(valor)
            except json.JSONDecodeError:
                raise FichaInvalida(f"valor no válido en '{clave}'") from None
        elif re.fullmatch(r"[a-z0-9_\-]+", valor):
            datos[clave] = valor
        else:
            raise FichaInvalida(f"'{clave}': un texto libre va entre comillas")
    return datos


def escribir_ficha(datos: dict) -> str:
    lineas = ["---"]
    for clave in CAMPOS:
        valor = datos[clave]
        if isinstance(valor, bool):
            texto = "true" if valor else "false"
        elif isinstance(valor, list):
            texto = "[" + ", ".join(str(v) for v in valor) + "]"
        elif clave == "resumen":
            texto = json.dumps(valor, ensure_ascii=False)
        else:
            texto = valor
        lineas.append(f"{clave}: {texto}")
    lineas.append("---")
    return "\n".join(lineas) + "\n"


def errores_de_ficha(ruta: str, ficha: dict | None, cuerpo: str) -> list[str]:
    if ficha is None:
        return [f"{ruta}: falta la ficha"]
    errores = []
    faltan = [c for c in CAMPOS if c not in ficha]
    sobran = [c for c in ficha if c not in CAMPOS]
    if faltan:
        errores.append(f"{ruta}: faltan campos {faltan}")
    if sobran:
        errores.append(f"{ruta}: campos desconocidos {sobran}")
    if faltan:
        return errores
    resumen = ficha["resumen"]
    if not isinstance(resumen, str) or not resumen.strip():
        errores.append(f"{ruta}: el resumen está vacío")
    elif len(resumen) > MAX_RESUMEN:
        errores.append(f"{ruta}: el resumen pasa de {MAX_RESUMEN} caracteres")
    if ficha["modulo"] != modulo_de(ruta):
        errores.append(f"{ruta}: modulo debe ser '{modulo_de(ruta)}'")
    if ficha["tipo"] not in TIPOS:
        errores.append(f"{ruta}: tipo '{ficha['tipo']}' no válido")
    fases = ficha["fases"]
    if (not isinstance(fases, list) or not fases or fases != sorted(set(fases))
            or any(f not in (0, 1, 2) for f in fases)):
        errores.append(f"{ruta}: fases debe ser una lista ordenada de 0, 1 y 2")
    if ficha["estado"] not in ESTADOS:
        errores.append(f"{ruta}: estado '{ficha['estado']}' no válido")
    if not isinstance(ficha["revision_profesional"], bool):
        errores.append(f"{ruta}: revision_profesional debe ser true o false")
    tabla = re.search(r"^\| Estado \| ([^|]+) \|", "\n".join(cuerpo.splitlines()[:15]), re.M)
    if tabla:
        esperado = ESTADO_DE_TABLA.get(tabla.group(1).strip().lower())
        if esperado and esperado != ficha["estado"]:
            errores.append(f"{ruta}: la ficha dice '{ficha['estado']}' y la tabla de revisión "
                           f"dice '{tabla.group(1).strip()}'")
    return errores


@dataclass
class Documento:
    ruta: str
    titulo: str
    ficha: dict
    encabezados: list[str] = field(default_factory=list)
    cuerpo: str = ""


def cargar_documentos() -> list[Documento]:
    salida = []
    for ruta in documentos():
        r = relativa(ruta)
        if r in SIN_FICHA:
            continue
        ficha, cuerpo = separar(ruta.read_text(encoding="utf-8"))
        if ficha is None:
            continue
        titulo = next((l[2:].strip() for l in cuerpo.splitlines() if l.startswith("# ")), r)
        encabezados = [l.lstrip("#").strip() for l in cuerpo.splitlines()
                       if re.match(r"#{2,4} ", l)]
        salida.append(Documento(r, titulo, ficha, encabezados, cuerpo))
    return salida


# --------------------------------------------------------------------------- tareas

def cargar_tareas() -> list[dict]:
    with open(RAIZ / "agentes" / "tareas.toml", "rb") as f:
        return tomllib.load(f)["tarea"]


def rutas_mencionadas(texto: str) -> list[str]:
    """Rutas del repositorio que aparecen en un elemento de 'usar'."""
    return re.findall(r"(?<![\w/<])((?:[\w\-]+/)+[\w\-.]+\.(?:md|toml|csv|py|yaml))", texto)


def errores_de_tareas(tareas: list[dict], fichas: dict[str, dict]) -> list[str]:
    errores = []
    vistos = set()
    for t in tareas:
        ident = t.get("id", "?")
        for campo in ("id", "grupo", "tarea", "fases", "leer", "usar", "persona"):
            if campo not in t:
                errores.append(f"tarea {ident}: falta '{campo}'")
        if ident in vistos:
            errores.append(f"tarea {ident}: id repetido")
        vistos.add(ident)
        if not re.fullmatch(r"[a-z0-9\-]+", ident):
            errores.append(f"tarea {ident}: el id solo lleva minúsculas, números y guiones")
        if t.get("grupo") not in GRUPOS:
            errores.append(f"tarea {ident}: grupo no válido")
        if any(f not in (0, 1, 2) for f in t.get("fases", [])) or not t.get("fases"):
            errores.append(f"tarea {ident}: fases no válidas")
        if not t.get("leer"):
            errores.append(f"tarea {ident}: 'leer' está vacío")
        for ruta in t.get("leer", []):
            if ruta not in fichas:
                errores.append(f"tarea {ident}: '{ruta}' no es un documento con ficha")
        for elemento in t.get("usar", []):
            for ruta in rutas_mencionadas(elemento):
                if not (RAIZ / ruta).exists():
                    errores.append(f"tarea {ident}: no existe '{ruta}'")
    return errores


def errores_de_evaluacion(fichas: dict[str, dict]) -> list[str]:
    errores = []
    for caso in cargar_casos():
        for ruta in caso["esperado"]:
            if ruta not in fichas:
                errores.append(f"evaluación '{caso['pregunta']}': '{ruta}' no es un documento con ficha")
    return errores


def cargar_casos() -> list[dict]:
    with open(RAIZ / "agentes" / "evaluacion.toml", "rb") as f:
        return tomllib.load(f)["caso"]


ENLACE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def errores_de_enlaces(rutas: list[str]) -> list[str]:
    """Enlaces relativos rotos en los archivos indicados."""
    errores = []
    for r in rutas:
        ruta = RAIZ / r
        for destino in ENLACE.findall(ruta.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", destino):
                continue
            if not (ruta.parent / destino).resolve().exists():
                errores.append(f"{r}: enlace roto a '{destino}'")
    return errores


# --------------------------------------------------------------------------- generar

ORDEN_DE_MODULOS = ["operacion", "seguridad", "legal", "modelo", "indicadores", "software",
                    "local", "gobernanza"]
NOMBRES = {
    "operacion": "Operación de una zona",
    "seguridad": "Seguridad de quienes reparten",
    "legal": "Legal",
    "modelo": "Modelo económico",
    "indicadores": "Indicadores",
    "software": "Software",
    "local": "Localidades",
    "gobernanza": "Gobernanza",
}
PRIMERO = ["AGENTS.md", "agentes/indice-de-tareas.md", "agentes/limites.md",
           "agentes/glosario.md", "README.md"]


def generar_llms(docs: list[Documento]) -> str:
    por_ruta = {d.ruta: d for d in docs}

    def linea(d: Documento) -> str:
        return f"- [{d.titulo}]({CRUDO}/{d.ruta}): {d.ficha['resumen']}"

    partes = [
        "# PARL: Protocolo Abierto de Reparto Local",
        "",
        "> Manual abierto para que los restaurantes y comercios de una zona de México operen "
        "su propio servicio de reparto, de forma legal: software, plantillas legales, modelo "
        "económico y guía de operación. En español.",
        "",
        "Los documentos legales son borradores sin revisión profesional: sirven para entender "
        "y preparar la consulta, no son asesoría. Antes de actuar por una zona, lee los límites "
        f"para agentes. Repositorio: {REPOSITORIO}. Este archivo se genera con "
        "`python3 agentes/parl_agentes.py generar`.",
        "",
        "## Empezar aquí",
        "",
    ]
    partes += [linea(por_ruta[r]) for r in PRIMERO if r in por_ruta]
    opcionales = []
    for modulo in ORDEN_DE_MODULOS:
        del_modulo = [d for d in docs if d.ficha["modulo"] == modulo]
        principales = [d for d in del_modulo if d.ficha["tipo"] not in ("fuentes", "decision")]
        opcionales += [d for d in del_modulo if d.ficha["tipo"] in ("fuentes", "decision")]
        if principales:
            partes += ["", f"## {NOMBRES[modulo]}", ""] + [linea(d) for d in principales]
    otros = [d for d in docs if d.ficha["modulo"] == "raiz" and d.ruta not in PRIMERO]
    otros += [d for d in docs if d.ficha["modulo"] == "agentes" and d.ruta not in PRIMERO]
    if otros:
        partes += ["", "## Proyecto", ""] + [linea(d) for d in otros]
    partes += ["", "## Optional", ""] + [linea(d) for d in opcionales]
    partes += ["", "## Especificación de la API", "",
               f"- [openapi.yaml]({CRUDO}/software/api/openapi.yaml): Especificación OpenAPI 3.1 "
               "de la API de una zona. Cada operación declara sus papeles en `x-papeles`."]
    return "\n".join(partes) + "\n"


def generar_completo(docs: list[Documento]) -> str:
    bloques = [f"# PARL: texto completo\n\nGenerado desde {REPOSITORIO}.\n"]
    for d in docs:
        bloques.append(f"\n\n---\n\nArchivo: {d.ruta}\nResumen: {d.ficha['resumen']}\n"
                       f"Estado: {d.ficha['estado']}\n\n{d.cuerpo.strip()}\n")
    return "".join(bloques)


def generar_indice(tareas: list[dict], docs: list[Documento]) -> str:
    por_ruta = {d.ruta: d for d in docs}

    def enlace(ruta: str) -> str:
        return f"[`{ruta}`](../{ruta})"

    def fases(t: dict) -> str:
        return ", ".join(str(f) for f in t["fases"])

    def con_enlaces(texto: str) -> str:
        for ruta in rutas_mencionadas(texto):
            if (RAIZ / ruta).exists():
                texto = texto.replace(ruta, f"[`{ruta}`](../{ruta})", 1)
        return texto

    ficha = escribir_ficha({
        "resumen": "Tabla de tareas operativas: qué leer, qué plantilla o herramienta usar y "
                   "qué paso necesita a una persona.",
        "modulo": "agentes", "tipo": "indice", "fases": [0, 1, 2],
        "estado": "generado", "revision_profesional": False})
    partes = [ficha.rstrip("\n"), "", "# Índice de tareas", "",
              "De lo que alguien quiere hacer a lo que hay que leer y usar. Archivo generado desde "
              "[`tareas.toml`](tareas.toml) con `python3 agentes/parl_agentes.py generar`: "
              "no lo edites a mano.", "",
              "Antes de actuar por una zona, lee los [límites](limites.md).", ""]
    for grupo in GRUPOS:
        del_grupo = [t for t in tareas if t["grupo"] == grupo]
        partes += [f"## {grupo.capitalize()}", "", "| Tarea | Fases | Empezar por |",
                   "|---|---|---|"]
        for t in del_grupo:
            partes.append(f"| [{t['tarea']}](#{t['id']}) | {fases(t)} | {enlace(t['leer'][0])} |")
        partes.append("")
        for t in del_grupo:
            partes += [f'<a id="{t["id"]}"></a>', f"### {t['tarea']}", "",
                       f"Identificador: `{t['id']}`. Fases: {fases(t)}.", "",
                       "**Leer, en este orden:**", ""]
            for i, ruta in enumerate(t["leer"], 1):
                partes.append(f"{i}. {enlace(ruta)}: {por_ruta[ruta].ficha['resumen']}")
            if t["usar"]:
                partes += ["", "**Usar:**", ""] + [f"- {con_enlaces(u)}" for u in t["usar"]]
            if t["persona"]:
                partes += ["", "**Necesita a una persona:**", ""] + [f"- {p}" for p in t["persona"]]
            partes.append("")
    return "\n".join(partes).rstrip("\n") + "\n"


# --------------------------------------------------------------------------- buscar

VACIAS = set("""a al algo ante antes como con contra cual cuales cuando de del desde donde
el ella ellas ellos en entre era es esa ese eso esta este esto estos estas fue ha hay la
las le les lo los mas me mi mis muy ni no nos o os otra otro para pero por que quien se
ser si sin sobre son su sus tambien te tiene todo tu un una uno unos unas y ya hacer hago
hacemos puedo puede podemos debo debe nuestro nuestra nuestros nuestras mismo cada vez
tengo tenemos quiero queremos hace""".split())

SINONIMOS = {
    "llueve": "lluvia", "lloviendo": "lluvia", "lluvioso": "lluvia", "tormenta": "lluvia",
    "granizo": "lluvia", "inundacion": "lluvia",
    "asaltaron": "asalto", "asaltar": "asalto", "robaron": "asalto", "robo": "asalto",
    "acoso": "asalto",
    "choque": "accidente", "chocaron": "accidente", "atropellaron": "accidente",
    "herido": "accidente", "emergencia": "accidente",
    "sancion": "disciplinaria", "sancionar": "disciplinaria", "sancionamos": "disciplinaria",
    "castigo": "disciplinaria",
    "medida": "disciplinaria",
    "moto": "motocicleta", "motos": "motocicleta",
    "colonia": "zona", "barrio": "zona", "nodo": "zona",
    "horas": "jornada", "descanso": "jornada",
    "borremos": "cancelacion", "borrar": "cancelacion", "eliminar": "cancelacion",
    "conviene": "costo", "cuesta": "costo", "cuanto": "costo", "rentable": "costo",
    "precios": "precio",
    "empresa": "entidad", "sociedad": "entidad",
    "queja": "incidencia", "reclamacion": "incidencia", "falto": "faltante",
    "visito": "visita", "visitar": "visita",
    "invito": "migracion", "invitar": "migracion",
    "taqueria": "negocio", "restaurante": "negocio", "restaurantes": "negocio",
    "fonda": "negocio",
    "casco": "equipo", "chaleco": "equipo",
    "servidor": "instalar", "instalo": "instalar",
    "facturamos": "factura", "facturar": "factura",
    "guadalajara": "localidad", "monterrey": "localidad", "puebla": "localidad",
    "ciudad": "localidad", "estado": "localidad",
}
# Una consulta que describe una emergencia lleva siempre primero a su protocolo,
# aunque otro documento hable más del tema. Claves: raíces de fichas_de().
URGENCIAS = {
    "acciden": "seguridad/06-accidentes-y-emergencias.md",
    "herido": "seguridad/06-accidentes-y-emergencias.md",
    "asalto": "seguridad/08-seguridad-personal.md",
}
BONO_TITULO = 2.5  # por término de la consulta presente en el título o el resumen
BONO_ENCABEZADO = 1.0  # por término presente en algún encabezado


def sin_acentos(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))


def raiz(palabra: str) -> str:
    if len(palabra) > 5 and palabra.endswith("es"):
        palabra = palabra[:-2]
    elif len(palabra) > 4 and palabra.endswith("s"):
        palabra = palabra[:-1]
    return palabra[:7]


def fichas_de(texto: str, expandir: bool = False) -> list[str]:
    salida = []
    for palabra in re.findall(r"[a-z0-9]+", sin_acentos(texto.lower())):
        if palabra in VACIAS or len(palabra) < 2:
            continue
        salida.append(raiz(palabra))
        if expandir and palabra in SINONIMOS:
            salida.append(raiz(SINONIMOS[palabra]))
    return salida


class Buscador:
    """BM25 sobre el cuerpo, más un bono por los términos que aparecen en el título, el
    resumen o los encabezados. La ficha pesa: un buen resumen hace encontrable un documento."""

    def __init__(self, docs: list[Documento]) -> None:
        self.docs = docs
        self.cuerpos = [Counter(fichas_de(d.cuerpo)) for d in docs]
        self.metas = [set(fichas_de(d.titulo + " " + d.ficha["resumen"])) for d in docs]
        self.encabezados = [set(fichas_de(" ".join(d.encabezados))) for d in docs]
        self.longitudes = [sum(c.values()) for c in self.cuerpos]
        self.media = sum(self.longitudes) / max(len(docs), 1)
        apariciones = Counter()
        for c, m, e in zip(self.cuerpos, self.metas, self.encabezados):
            apariciones.update(set(c) | m | e)
        n = len(docs)
        self.idf = {f: math.log(1 + (n - a + 0.5) / (a + 0.5)) for f, a in apariciones.items()}

    def buscar(self, consulta: str, n: int = 5) -> list[tuple[Documento, float]]:
        terminos = set(fichas_de(consulta, expandir=True))
        k1, b = 1.2, 0.75
        puntos = []
        for d, c, meta, enc, largo in zip(self.docs, self.cuerpos, self.metas,
                                          self.encabezados, self.longitudes):
            s = 0.0
            for t in terminos:
                idf = self.idf.get(t)
                if idf is None:
                    continue
                tf = c.get(t, 0)
                if tf:
                    s += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * largo / self.media))
                if t in meta:
                    s += BONO_TITULO * idf
                if t in enc:
                    s += BONO_ENCABEZADO * idf
            if d.ficha["tipo"] in ("fuentes", "resultado"):
                s *= 0.5
            if s > 0:
                puntos.append((d, s))
        puntos.sort(key=lambda par: -par[1])
        urgentes = [URGENCIAS[t] for t in sorted(terminos) if t in URGENCIAS]
        if urgentes:
            orden = {ruta: i for i, ruta in enumerate(dict.fromkeys(urgentes))}
            puntos.sort(key=lambda par: orden.get(par[0].ruta, len(orden)))
        return puntos[:n]


# --------------------------------------------------------------------------- comandos

def validar() -> list[str]:
    errores = []
    fichas = {}
    for ruta in documentos():
        r = relativa(ruta)
        if r in SIN_FICHA:
            continue
        try:
            ficha, cuerpo = separar(ruta.read_text(encoding="utf-8"))
        except FichaInvalida as e:
            errores.append(f"{r}: {e}")
            continue
        errores += errores_de_ficha(r, ficha, cuerpo)
        if ficha is not None:
            fichas[r] = ficha
    tareas = cargar_tareas()
    errores += errores_de_tareas(tareas, fichas)
    errores += errores_de_evaluacion(fichas)
    capa = ["AGENTS.md", "README.md"] + [relativa(p) for p in sorted((RAIZ / "agentes").glob("*.md"))]
    errores += errores_de_enlaces([r for r in capa if (RAIZ / r).exists()])
    if not errores:
        docs = cargar_documentos()
        if not LLMS.exists() or LLMS.read_text(encoding="utf-8") != generar_llms(docs):
            errores.append("llms.txt no está al día: ejecuta 'python3 agentes/parl_agentes.py generar'")
        if not INDICE.exists() or INDICE.read_text(encoding="utf-8") != generar_indice(tareas, docs):
            errores.append("agentes/indice-de-tareas.md no está al día: ejecuta "
                           "'python3 agentes/parl_agentes.py generar'")
    return errores


def generar(completo: bool = False) -> list[Path]:
    # El índice tiene ficha propia: se escribe primero para que entre en llms.txt.
    tareas = cargar_tareas()
    INDICE.write_text(generar_indice(tareas, cargar_documentos()), encoding="utf-8")
    docs = cargar_documentos()
    LLMS.write_text(generar_llms(docs), encoding="utf-8")
    escritos = [INDICE, LLMS]
    if completo:
        LLMS_COMPLETO.write_text(generar_completo(docs), encoding="utf-8")
        escritos.append(LLMS_COMPLETO)
    return escritos


def evaluar(k: int = 3) -> tuple[int, int, list[tuple[str, list[str], list[str]]]]:
    buscador = Buscador(cargar_documentos())
    fallos = []
    aciertos = 0
    casos = cargar_casos()
    for caso in casos:
        encontrados = [d.ruta for d, _ in buscador.buscar(caso["pregunta"], k)]
        if any(e in encontrados for e in caso["esperado"]):
            aciertos += 1
        else:
            fallos.append((caso["pregunta"], caso["esperado"], encontrados))
    return aciertos, len(casos), fallos


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Herramientas de la capa para agentes de PARL.")
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("validar", help="comprueba fichas, tareas, enlaces y archivos generados")
    g = sub.add_parser("generar", help="regenera llms.txt y agentes/indice-de-tareas.md")
    g.add_argument("--completo", action="store_true", help="genera también llms-full.txt")
    b = sub.add_parser("buscar", help="busca documentos por una consulta en lenguaje natural")
    b.add_argument("consulta")
    b.add_argument("-n", type=int, default=5)
    e = sub.add_parser("evaluar", help="mide el buscador con agentes/evaluacion.toml")
    e.add_argument("-k", type=int, default=3)
    a = p.parse_args(argv)

    if a.orden == "validar":
        errores = validar()
        for error in errores:
            print(error)
        print("Sin errores." if not errores else f"{len(errores)} errores.")
        return 1 if errores else 0
    if a.orden == "generar":
        for ruta in generar(a.completo):
            print(f"Escrito {relativa(ruta)}")
        return 0
    if a.orden == "buscar":
        for d, puntos in Buscador(cargar_documentos()).buscar(a.consulta, a.n):
            print(f"{puntos:6.2f}  {d.ruta}\n        {d.ficha['resumen']}")
        return 0
    if a.orden == "evaluar":
        aciertos, total, fallos = evaluar(a.k)
        for pregunta, esperado, encontrados in fallos:
            print(f"Falla: {pregunta}\n  esperado: {esperado}\n  encontrado: {encontrados}")
        print(f"{aciertos} de {total} preguntas con el documento esperado entre los {a.k} primeros.")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
