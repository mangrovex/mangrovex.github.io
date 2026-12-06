#!/usr/bin/env python3
"""Genera assets/fonts/mangrovex-brand.woff2 a partir del logotipo compacto.

Toma las letras de la palabra "mangrovex" dibujadas en assets/mangrovex-compact.svg
y las empaqueta como una fuente web con solo esas nueve letras (minúsculas y
mayúsculas apuntan al mismo glifo). Uso: python3 scripts/build_brand_font.py
"""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "mangrovex-compact.svg"
OUT = ROOT / "assets" / "fonts" / "mangrovex-brand.woff2"
LETTERS = "mangrovex"
UPM = 1000
X_ADVANCE = 595  # la "x" es la última letra: se le da un ancho propio

ns = {"s": "http://www.w3.org/2000/svg"}
root = ET.parse(SRC).getroot()
paths = [p for p in root.findall("s:path", ns) if "translate(" in p.get("transform", "")]
if len(paths) != len(LETTERS):
    raise SystemExit(f"Se esperaban {len(LETTERS)} letras en el logo y hay {len(paths)}")

origins = [float(re.search(r"translate\(([\d.]+)", p.get("transform")).group(1)) for p in paths]
scale = float(re.search(r"scale\(([\d.]+)", paths[0].get("transform")).group(1))

glyphs, advances = {".notdef": TTGlyphPen(None).glyph()}, {".notdef": (500, 0)}
for i, (ch, p) in enumerate(zip(LETTERS, paths)):
    pen = TTGlyphPen(None)
    parse_path(p.get("d"), Cu2QuPen(pen, 1.0, reverse_direction=False))
    glyph = pen.glyph()
    adv = round((origins[i + 1] - origins[i]) / scale) if i + 1 < len(paths) else X_ADVANCE
    glyphs[ch] = glyph
    advances[ch] = (adv, 0)

glyphs["space"], advances["space"] = TTGlyphPen(None).glyph(), (260, 0)
order = [".notdef", "space", *LETTERS]
cmap = {32: "space"}
for ch in LETTERS:
    cmap[ord(ch)] = ch
    cmap[ord(ch.upper())] = ch

fb = FontBuilder(UPM, isTTF=True)
fb.setupGlyphOrder(order)
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics({g: (advances[g][0], 0) for g in order})
fb.setupHorizontalHeader(ascent=800, descent=-200)
fb.setupNameTable({"familyName": "mangrovex brand", "styleName": "Bold"})
fb.setupOS2(sTypoAscender=800, sTypoDescender=-200, usWinAscent=800, usWinDescent=200, usWeightClass=700)
fb.setupPost()
for name in order:  # métricas laterales desde el contorno real
    g = fb.font["glyf"][name]
    g.recalcBounds(fb.font["glyf"])
    fb.font["hmtx"][name] = (advances[name][0], getattr(g, "xMin", 0) or 0)
OUT.parent.mkdir(parents=True, exist_ok=True)
fb.font.flavor = "woff2"
fb.save(OUT)
print(f"Fuente generada: {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")
