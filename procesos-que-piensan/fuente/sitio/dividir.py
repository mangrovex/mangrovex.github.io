#!/usr/bin/env python3
"""Divide el libro exportado de Claude Docs en capítulos.  Uso: dividir.py libro.md"""
import re, sys, unicodedata
from pathlib import Path
DEST = Path(__file__).resolve().parent.parent / "libro"
IMG = {"Las siete capas": "capas", "Cómo elegir": "herramienta", "Flujo rediseñado": "facturas", "Laboratorio 8.1": "odoo-bpmn"}
def slug(t):
    t = unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")
lineas = Path(sys.argv[1]).read_text(encoding="utf-8").split("\n")
trozos, codigo = [], False
for l in lineas:
    if l.startswith("```"): codigo = not codigo
    m = None if codigo else re.match(r"(#+) (.*)", l)
    if m:
        n, t = len(m[1]), m[2]
        if n == 1 and (t.startswith("Parte ") or t.startswith("Procesos que piensan")): trozos.append(None); continue
        if n == 1 or (n == 2 and t.startswith("Capítulo ")): trozos.append([t, ["# " + t], n - 1]); continue
        if trozos[-1]: l = "#" * (n - trozos[-1][2]) + " " + t
    if trozos and trozos[-1]: trozos[-1][1].append(l)
trozos = [t for t in trozos if t]
DEST.mkdir(exist_ok=True)
for v in DEST.glob("*.md"): v.unlink()
for i, (t, ls, _) in enumerate(trozos):
    s = "\n".join(ls)
    def figura(m):
        k = next(v for p, v in IMG.items() if p in m[2])
        return f"![{m[1]}](img/{k}.png)\n\n*{m[2]}*\n\n"
    # El exportador deja el texto suelto del dibujo tras el título: es un solo párrafo
    s = re.sub(r"\*Diagram: (.*?) \(([^()]*)\)\*\n\n.*?\n\n", figura, s, flags=re.S)
    assert "Diagram:" not in s
    corto = re.sub(r"^Capítulo \d+\. ", "", t).split(":")[0]
    (DEST / f"{i:02d}-{slug(corto)}.md").write_text(s.strip() + "\n", encoding="utf-8")
    print(i, t)
