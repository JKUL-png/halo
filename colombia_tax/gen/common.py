# -*- coding: utf-8 -*-
"""Utilidades comunes: UVT, redondeo del art. 868, construccion y validacion de ejemplos.

Regla clave: NINGUNA cifra derivada se escribe a mano. Toda conversion UVT->pesos
pasa por uvt(), y todo porcentaje por pct(). El texto del ejemplo interpola el
resultado, de modo que el numero de la respuesta y el numero calculado no puedan
divergir.
"""
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import respuesta_final  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTES = os.path.join(ROOT, "fuentes", "articulos_publicable.jsonl")

with open(FUENTES, encoding="utf-8") as _f:
    SRC = {r["id"]: r for r in (json.loads(l) for l in _f if l.strip())}

# Valor de la UVT por ano (Resoluciones DIAN 000187/2023, 000193/2024, 000238/2025)
UVT = {2024: 47065, 2025: 49799, 2026: 52374}

META = {
    "generator_model": "deepseek-v4.1-flash-fast",
    "provider": "refuseless",
    "date": "2026-12-02",
}
NOTA = "Para su caso concreto, consulte a un contador."


def money(v):
    """Formato colombiano de miles con punto: 1571220000 -> '1.571.220.000'."""
    return f"{int(round(v)):,}".replace(",", ".")


def r868(v):
    """Aproximacion del art. 868 del ET.

    El tramo se escoge por el valor EN PESOS ya calculado, no por la cifra en UVT:
      a) $100 o menos  -> entero mas proximo
      b) $100 a $10.000 -> multiplo de 100 mas cercano
      c) mas de $10.000 -> multiplo de 1.000 mas cercano

    Se redondea la mitad hacia arriba (no "half to even" de Python), que es la
    lectura natural de "el multiplo mas cercano" cuando el valor cae justo en medio.
    """
    v = float(v)
    if v <= 100:
        return int(Decimal(str(v)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    if v <= 10000:
        q = Decimal(str(v)) / Decimal(100)
        return int(q.quantize(Decimal("1"), rounding=ROUND_HALF_UP)) * 100
    q = Decimal(str(v)) / Decimal(1000)
    return int(q.quantize(Decimal("1"), rounding=ROUND_HALF_UP)) * 1000


class UVTVal:
    """Resultado de convertir UVT a pesos, con el valor crudo y el aproximado."""

    __slots__ = ("n", "year", "unit", "raw", "pesos", "s")

    def __init__(self, n, year, unit, raw):
        self.n = n
        self.year = year
        self.unit = unit
        self.raw = int(round(raw))
        self.pesos = r868(self.raw)
        self.s = money(self.pesos)

    def __str__(self):
        return self.s


def uvt(n, year):
    """Convierte n UVT del ano dado a pesos, aplicando el art. 868.

    >>> str(uvt(350, 2026))
    '18.331.000'
    >>> str(uvt(1, 2026))
    '52.000'
    """
    if year not in UVT:
        raise ValueError(f"no hay UVT cargada para {year}")
    return UVTVal(n, year, UVT[year], n * UVT[year])


def pct(base, rate):
    """Porcentaje de una base, redondeado al peso.

    >>> pct(2500000, 19)
    475000
    """
    return int(round(base * rate / 100.0))


def conv(n, year=2026):
    """Linea de conversion UVT -> pesos, con el paso intermedio a la vista.

    >>> conv(350)
    '350 UVT de 2026 × $52.374 = $18.330.900 → **$18.331.000**'
    """
    v = uvt(n, year)
    return f"{n} UVT de {year} × ${money(v.unit)} = ${money(v.raw)} → **${v.s}**"


def ret_dividendos(monto, year=2026, umbral=1090, tarifa=15):
    """Retencion sobre dividendos del paragrafo del art. 242, calculada en UVT.

    La tabla opera en UVT: se toma el numero entero de UVT del dividendo, se
    resta el umbral y se aplica la tarifa marginal sobre el exceso, convertido
    de nuevo a pesos. Sin aproximaciones intermedias.

    Devuelve (retencion_exacta, uvt_enteras, exceso_uvt, exceso_pesos).

    >>> ret_dividendos(100_000_000)[0]
    6434146
    """
    unit = UVT[year]
    n_uvt = int(Decimal(monto) / Decimal(unit))       # UVT enteras (truncadas)
    exceso = max(0, n_uvt - umbral)
    exceso_pesos = Decimal(exceso) * Decimal(unit)
    bruto = exceso_pesos * Decimal(tarifa) / Decimal(100)
    exacta = int(bruto.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    return exacta, n_uvt, exceso, int(exceso_pesos)


def ex(q, a, ids, year, art=None, computos=()):
    """Construye una fila del dataset.

    ids      : id o lista de ids de fuente (deben existir en articulos_publicable.jsonl)
    computos : cifras derivadas que aparecen en la respuesta (para el validador)
    """
    if isinstance(ids, str):
        ids = [ids]
    first = SRC[ids[0]]
    a = a.strip()
    # Regla 6 del handoff: el modelo explica la norma, no asesora.
    # Se cierra siempre con la misma nota, salvo que la respuesta ya la traiga.
    if "consulte a un contador" not in a:
        a = a + "\n\n" + NOTA
    # La evaluación pide cerrar con "Respuesta final: ..."; el valor sale del propio ejemplo (respuesta_final.py).
    a = respuesta_final.agregar(q, a)
    if art is None:
        if all(i.startswith("ET-") for i in ids):
            arts = [SRC[i]["articulo"] for i in ids]
            art = f"ET art. {arts[0]}" if len(arts) == 1 else "ET arts. " + " y ".join(arts)
        else:
            art = f"{first['fuente']}, art. {first['articulo']}"
    expandidos = []
    for c in computos:
        if isinstance(c, UVTVal):
            expandidos += [c.raw, c.pesos]
        else:
            expandidos.append(int(c))
    return {
        "messages": [
            {"role": "user", "content": q.strip()},
            {"role": "assistant", "content": a},
        ],
        "source_article": art,
        "source_url": first["url"],
        "year": year,
        "meta": dict(META),
        "_ids": ids,
        "_computos": expandidos,
    }


# --------------------------------------------------------------------------
# Validacion
# --------------------------------------------------------------------------
_NUM = re.compile(r"\d{1,3}(?:\.\d{3})+|\d{3,}")

# Referencias normativas: sus numeros no son cifras tributarias
_CITA = re.compile(
    r"(?:arts?\.?|artículos?)[\s*]+\d[\d\-–,\sya*]*"
    r"|numeral(?:es)?\s*\d+"
    r"|literal\s+[a-z]\)"
    r"|(?:Ley|Decreto|Resoluci[oó]n)\s+[A-Za-z]*\s*\d+"
    r"|\b(?:19|20)\d{2}\b",
    re.IGNORECASE,
)


def _nums(text, quitar_citas=False):
    """Extrae numeros >= 100 comparables (quita puntos de miles)."""
    if quitar_citas:
        text = _CITA.sub(" ", text)
    out = set()
    for m in _NUM.findall(text):
        try:
            out.add(int(m.replace(".", "")))
        except ValueError:
            pass
    return out


_UVT_COUNT = re.compile(r"(\d{1,3}(?:\.\d{3})*|\d+)\s*\)?\s*(?:UVT|Unidades de Valor Tributario)", re.IGNORECASE)


def uvt_counts():
    """Todas las cifras expresadas en UVT que aparecen en el corpus entregado.

    Se usan para validar referencias cruzadas: un ejemplo sobre el art. 336 puede
    mencionar el tope de 790 UVT del art. 206, que si esta en el material.
    """
    out = set()
    for r in SRC.values():
        for m in _UVT_COUNT.finditer(r.get("texto", "") + " " + r.get("titulo", "")):
            try:
                out.add(int(m.group(1).replace(".", "")))
            except ValueError:
                pass
    return out


def source_numbers(ids):
    """Todos los numeros que aparecen literalmente en las fuentes citadas."""
    out = set()
    for i in ids:
        r = SRC[i]
        out |= _nums(r.get("texto", ""))
        out |= _nums(r.get("titulo", ""))
        if "valor_uvt_pesos" in r:
            out.add(int(r["valor_uvt_pesos"]))
        if "anio_uvt" in r:
            out.add(int(r["anio_uvt"]))
    return out


def validate(rows, strict_numbers=True):
    """Devuelve (errores, avisos). Errores = la fila no se puede entregar."""
    errores, avisos = [], []
    vistos = {}

    for n, r in enumerate(rows, 1):
        ids = r.pop("_ids", None)
        computos = r.pop("_computos", [])
        tag = f"fila {n}"

        # esquema exacto
        if set(r) != {"messages", "source_article", "source_url", "year", "meta"}:
            errores.append(f"{tag}: campos {sorted(r)}")
            continue
        msgs = r["messages"]
        if [m["role"] for m in msgs] != ["user", "assistant"]:
            errores.append(f"{tag}: roles {[m['role'] for m in msgs]}")
        if set(r["meta"]) != {"generator_model", "provider", "date"}:
            errores.append(f"{tag}: meta {sorted(r['meta'])}")
        if r["meta"] != META:
            errores.append(f"{tag}: meta distinto de la firma")
        if r["year"] not in (2024, 2025, 2026):
            errores.append(f"{tag}: year {r['year']}")
        if not r["source_url"].startswith("http"):
            errores.append(f"{tag}: url")
        if not ids:
            errores.append(f"{tag}: sin ids de fuente")
            continue

        q, a = msgs[0]["content"], msgs[1]["content"]

        # largo
        if len(a) > 6000:
            errores.append(f"{tag}: respuesta de {len(a)} caracteres")
        if len(q) > 400:
            avisos.append(f"{tag}: pregunta larga ({len(q)} car.)")
        if len(a) < 200:
            avisos.append(f"{tag}: respuesta muy corta ({len(a)} car.)")

        # cita
        if "art." not in a and "artículo" not in a.lower():
            errores.append(f"{tag}: sin cita de articulo")

        # si se convierte la UVT a pesos, hay que decir de que ano es
        for anio, valor in UVT.items():
            if money(valor) in a and not re.search(r"\b%d\b" % anio, a):
                errores.append(f"{tag}: usa la UVT de {anio} sin decir el ano")

        # duplicados de pregunta
        key = re.sub(r"\W+", " ", q.lower()).strip()
        if key in vistos:
            errores.append(f"{tag}: pregunta repetida de la fila {vistos[key]}")
        vistos[key] = n

        # nada de placeholders sin renderizar (bug detectado en verificacion externa)
        RESTOS = (
            "${", "{uvt(", "{conv(", "{money(", "{pct(", "{f(",
            ".raw)", ".s}", ".pesos}", ".unit}", "{n}", "{year}",
        )
        for msg in msgs:
            for resto in RESTOS:
                if resto in msg["content"]:
                    errores.append(
                        f"{tag}: placeholder sin renderizar {resto!r} en el texto"
                    )
                    break

        # numeros inventados: solo se exige justificar las cifras NO redondas
        # (las redondas son datos del escenario hipotetico, no afirmaciones legales)
        if strict_numbers:
            permitidos = source_numbers(ids) | set(computos) | {2024, 2025, 2026}
            permitidos |= set(UVT.values())
            # cifras en UVT citadas de otros articulos del mismo corpus
            permitidos |= uvt_counts()
            raros = {
                x for x in _nums(a, quitar_citas=True) - permitidos
                if x > 100 and x % 1000 != 0
            }
            if raros:
                errores.append(
                    f"{tag}: cifras que no estan en la fuente ni en computos: "
                    + ", ".join(money(x) for x in sorted(raros))
                )
    return errores, avisos
