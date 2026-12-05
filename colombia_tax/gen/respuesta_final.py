# -*- coding: utf-8 -*-
"""Línea "Respuesta final: ..." al final de cada respuesta que abre con un dato concreto.

La evaluación pide terminar con esa línea. Aquí se deriva del propio ejemplo, sin escribir ningún valor a mano.
Las respuestas de gen/ abren con la respuesta directa en negrita ("**35%.**", "**Sí, al 3%**", "**$5.237.000**");
las cifras de esas negritas salen de uvt(), pct() y conv(). La regla:

1. Si la respuesta abre con una frase corta en negrita, esa frase.
2. Si no, si la primera línea tiene una sola negrita corta ("La tarifa es **5%**"), esa negrita.
3. La frase solo cuenta si es un dato: tiene una cifra, o empieza con Sí / No / Es / Son / Está / Están.
   Si no hay dato ("Depende...", "No hay una respuesta única", "No puedo calcularlo", "arrendamientos"), no se agrega la línea.

(Se probó también tomar el último cómputo de la respuesta: en varios ejemplos era un paso intermedio, no la
respuesta a la pregunta, así que se descartó.)
"""
import re

MAX_LARGO = 80
_NEGRITA = re.compile(r"\*\*([^*\n]+?)\*\*")
_SIN_DATO = re.compile(r"^(depende|no hay una respuesta|no est[aá]n? en (el|la)|no aparece|no se puede|no puedo|no es posible|no tengo)", re.I)
_AFIRMACION = re.compile(r"^(s[ií]|no|es|son|est[aá]n?)\b", re.I)


def _dato(frase):
    frase = frase.strip().rstrip(".:;,").strip()
    if not 0 < len(frase) <= MAX_LARGO or _SIN_DATO.match(frase):
        return None
    if re.search(r"\d", frase) or _AFIRMACION.match(frase):
        return frase
    return None


def valor_final(pregunta, respuesta):
    """Devuelve el texto que va después de "Respuesta final: ", o None."""
    inicio = re.match(r"\s*\*\*([^*\n]+?)\*\*", respuesta)
    if inicio:
        return _dato(inicio.group(1))
    negritas = _NEGRITA.findall(respuesta.strip().split("\n")[0])
    if len(negritas) == 1:
        return _dato(negritas[0])
    return None


def agregar(pregunta, respuesta):
    """Agrega la línea como última línea de la respuesta, después de la nota de "consulte a un contador"."""
    v = valor_final(pregunta, respuesta)
    if v is None or re.search(r"respuesta\s+final", respuesta, re.I):
        return respuesta
    return f"{respuesta.rstrip()}\n\nRespuesta final: {v}"
