#!/usr/bin/env python3
"""Genera el sitio web del libro a partir de libro/ y laboratorios/.

Uso:  python3 sitio/construir.py carpeta_de_salida
Necesita pandoc, beautifulsoup4 y pillow.
"""
import hashlib, re, shutil, subprocess, sys, zipfile
from html import escape
from pathlib import Path
from bs4 import BeautifulSoup
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
SAL = Path(sys.argv[1]).resolve()
URL = "https://mangrovex.github.io/procesos-que-piensan/"
REPO = "https://github.com/mangrovex/mangrovex.github.io/tree/main/procesos-que-piensan/fuente"
TIT = "Procesos que piensan"
CC = "https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es"
PDF = "procesos-que-piensan.pdf"
PDF_ORIGEN = next(p for p in (RAIZ / PDF, RAIZ.parent / PDF) if p.exists())
VER = hashlib.sha1(b"".join((RAIZ / "sitio" / f).read_bytes() for f in ("estilo.css", "sitio.js"))).hexdigest()[:8]
PARTES = [
    ("Fundamentos", "Qué es un proceso y qué se quiere decir con «5.0».", range(1, 4)),
    ("El ecosistema tecnológico", "Modelar, ejecutar y observar, con herramientas que existen hoy.", range(4, 9)),
    ("Inteligencia con límites", "Dónde ayuda la IA, cuánto puede hacer sola y quién responde.", range(9, 12)),
    ("Llevarlo a la práctica", "Elegir, calcular y empezar.", range(12, 15)),
]
RESUMEN = {
    1: "Los cinco dolores que ninguna plataforma cura por sí sola.",
    2: "Una definición de trabajo para una etiqueta que no es norma.",
    3: "Seis fases, cuatro preguntas antes de automatizar y los indicadores mínimos.",
    4: "La inteligencia aconseja, la orquestación manda y el sistema de registro conserva la verdad.",
    5: "BPMN con diez símbolos y las reglas fuera del diagrama.",
    6: "Motores de código abierto y dos laboratorios: Operaton y SpiffWorkflow.",
    7: "Ver lo que ocurrió de verdad. Tres laboratorios con PM4Py.",
    8: "Qué resuelve el ERP y un laboratorio que une Odoo 20 con un proceso BPMN.",
    9: "Qué usar en cada paso, empezando por lo más simple.",
    10: "Una escalera de autonomía y la cuenta de los errores que se acumulan.",
    11: "Qué se decidió, con qué información y quién responde. Con el marco ecuatoriano.",
    12: "Una matriz con pesos y una prueba de dos semanas.",
    13: "1.200 facturas al mes, con números y con el escenario incómodo.",
    14: "Cuatro etapas, cada una con una compuerta para avanzar.",
}
LABS = [("6.1", "Operaton", "60 min"), ("6.2", "SpiffWorkflow", "40 min"), ("7.1", "PM4Py", "20 min"),
        ("7.2", "PM4Py", "30 min"), ("7.3", "PM4Py y Odoo 20", "30 min"), ("8.1", "Odoo 20 y SpiffWorkflow", "2 horas")]
PAG = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", PDF_ORIGEN], capture_output=True, text=True, check=True).stdout)[1])

def pagina(titulo, desc, ruta, cuerpo, base, cap="", tipo="article"):
    canon = URL + ruta
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="Manuel Vega Ulloa">
<meta name="theme-color" content="#0e2240">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{base}icono.svg" type="image/svg+xml">
<link rel="license" href="{CC}">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="es_EC">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}compartir.png">
<meta property="og:image:alt" content="Portada del libro {TIT}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{base}fuentes/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}estilo.css?v={VER}">
<script src="{base}sitio.js?v={VER}" defer></script>
</head>
<body{f' data-cap="{cap}"' if cap else ''}>
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="barra oscuro">
<a class="marca" href="{base}">{TIT}</a>
<a href="{base}#capitulos">Capítulos</a>
<a href="{base}#laboratorios">Laboratorios</a>
<a class="opc" href="{base}{PDF}">PDF</a>
<a class="opc" href="{REPO}">GitHub</a>
</header>
{cuerpo}
<footer class="pie oscuro">
<p>© 2026 Manuel Vega Ulloa. Libro, ilustraciones y laboratorios bajo licencia <a href="{CC}">CC BY-NC-SA 4.0</a>: puede copiarlos y adaptarlos si cita al autor, no los vende y comparte con la misma licencia. <a href="{base}libro/{FUENTES}.html">Fuentes y licencia</a>.</p>
<p>Importadora La Ría y sus cifras son inventadas. Lo legal es orientación general, no asesoría. <a href="https://mangrovex.github.io/">Más proyectos de mangrovex</a>.</p>
</footer>
</body>
</html>
'''

if SAL.exists(): shutil.rmtree(SAL)
(SAL / "libro").mkdir(parents=True)
shutil.copytree(RAIZ / "libro/img", SAL / "libro/img")
shutil.copytree(RAIZ / "sitio/fuentes", SAL / "fuentes")
for f in ("estilo.css", "sitio.js", "icono.svg", "compartir.png"): shutil.copy(RAIZ / "sitio" / f, SAL / f)
shutil.copy(PDF_ORIGEN, SAL)
with zipfile.ZipFile(SAL / "laboratorios.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((RAIZ / "laboratorios").rglob("*")):
        if f.is_file(): z.write(f, "laboratorios/" + str(f.relative_to(RAIZ / "laboratorios")))
    z.write(RAIZ / "LICENSE", "laboratorios/LICENSE")

caps, enlaces = [], {}
for md in sorted((RAIZ / "libro").glob("*.md")):
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"], input=md.read_text(encoding="utf-8"), capture_output=True, text=True, check=True).stdout
    caps.append((md.stem, BeautifulSoup(html, "html.parser")))
titulos = [s.h1.get_text() for _, s in caps]
FUENTES = caps[-1][0]

def formula(tex):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--mathml"], input=f"$${tex}$$", capture_output=True, text=True, check=True).stdout

for i, (stem, s) in enumerate(caps):
    n = int(stem[:2]); es_cap = 1 <= n <= 14
    h1, completo = s.h1, titulos[i]
    if es_cap:
        a, b = completo.split(". ", 1); h1.clear()
        sp = s.new_tag("span"); sp.string = a; h1.append(sp); h1.append(b)
    for p in s.find_all("p"):
        im = p.find("img")
        if not im: continue
        im["width"], im["height"] = Image.open(RAIZ / "libro" / im["src"]).size; im["loading"] = "lazy"
        pie = p.find_next_sibling("p"); fc = s.new_tag("figcaption"); fc.string = pie.get_text(); pie.extract()
        fig = s.new_tag("figure"); p.insert_before(fig); im.extract(); p.extract()
        d = s.new_tag("div", attrs={"class": "diagrama", "tabindex": "0", "role": "group", "aria-label": im["alt"]})
        d.append(im); fig.append(d); fig.append(fc)
    for t in s.find_all("table"):
        t.attrs = {}
        for c in t.find_all("colgroup"): c.decompose()
        t.wrap(s.new_tag("div", attrs={"class": "tabla"}))
        for th in t.find_all("th"): th.attrs = {"scope": "col"}
    for pre in s.find_all("pre"):
        clases = " ".join(pre.get("class", []) + (pre.code.get("class", []) if pre.code else []))
        if "latex" in clases:
            caja = pre.find_parent("div", class_="sourceCode") or pre
            caja.replace_with(BeautifulSoup(f'<div class="formula">{formula(pre.get_text())}</div>', "html.parser")); continue
        caja = pre.find_parent("div", class_="sourceCode") or pre
        env = caja.wrap(s.new_tag("div", attrs={"class": "codigo"})); pre["tabindex"] = "0"
        if not re.search(r"\btext\b", clases):
            env["class"] = "codigo con"
            b = s.new_tag("button", type="button"); b.string = "Copiar"; env.append(b)
    for inp in s.find_all("input", type="checkbox"):
        if inp.has_attr("disabled"): del inp["disabled"]
        inp.find_parent("ul")["class"] = "tareas"
        if not inp.find_parent("label"):
            li = inp.find_parent("li"); lb = s.new_tag("label")
            for x in list(li.contents): lb.append(x.extract())
            li.append(lb)
    for h2 in s.find_all("h2"):
        if not h2.get_text().startswith("Laboratorio "): continue
        num, nom = re.match(r"Laboratorio (\d\.\d)\. (.*)", h2.get_text()).groups()
        enlaces[num] = (nom, f"libro/{stem}.html#{h2['id']}")
        sec = s.new_tag("section", attrs={"class": "lab"}); x = h2.next_sibling; h2.insert_before(sec); sec.append(h2.extract())
        while x is not None and getattr(x, "name", None) != "h2":
            y = x.next_sibling; sec.append(x.extract()); x = y
    ids = [(h["id"], h.get_text()) for h in s.find_all("h2")]
    lis = "".join(f'<li><a href="#{a}">{escape(b)}</a></li>' for a, b in ids)
    lado = f'<nav class="indice" aria-label="En esta página"><p>En esta página</p><ol>{lis}</ol></nav>' if ids else ""
    movil = f'<details class="indice"><summary>En esta página</summary><ol>{lis}</ol></details>' if ids else ""
    nav = '<nav class="paso" aria-label="Capítulo anterior y siguiente">'
    if i: nav += f'<a class="ant" href="{caps[i-1][0]}.html"><small>Anterior</small>{escape(titulos[i-1])}</a>'
    if i + 1 < len(caps): nav += f'<a class="sig" href="{caps[i+1][0]}.html"><small>Siguiente</small>{escape(titulos[i+1])}</a>'
    nav += "</nav>"
    p1 = next((p.get_text() for p in s.find_all("p") if len(p.get_text()) > 60), completo)
    desc = RESUMEN.get(n) or (p1 if len(p1) < 150 else p1[:150].rsplit(" ", 1)[0] + "…")
    cuerpo = f'<main class="lectura" id="contenido">{lado}<article class="capitulo">{str(s).replace("</h1>", "</h1>" + movil, 1)}{nav}</article></main>'
    (SAL / f"libro/{stem}.html").write_text(pagina(f"{completo} | {TIT}", desc, f"libro/{stem}.html", cuerpo, "../", f"{n:02d}" if es_cap else ""), encoding="utf-8")

assert sorted(enlaces) == [l[0] for l in LABS], enlaces
partes = ""
for nom, sub, rango in PARTES:
    lis = "".join(f'<li data-cap="{k:02d}"><a href="libro/{caps[k][0]}.html"><span class="num">{k}</span><h3>{escape(titulos[k].split(". ", 1)[1])}</h3><span class="leido">Leído</span><p>{escape(RESUMEN[k])}</p></a></li>' for k in rango)
    partes += f'<div class="parte"><h2>{nom}</h2><p>{sub}</p><ol>{lis}</ol></div>'
tl = "".join(f'<tr><td><a href="{enlaces[n][1]}">{n} {escape(enlaces[n][0])}</a></td><td>{h}</td><td>{t}</td></tr>' for n, h, t in LABS)
cap5 = f"libro/{caps[5][0]}.html"
desc = "Libro gratuito en español sobre BPM 5.0: procesos, reglas, IA y agentes con límites. Con seis laboratorios de BPMN, minería de procesos y Odoo 20. Por Manuel Vega Ulloa."
home = f'''<main id="contenido">
<section class="portada oscuro">
<div class="texto"><h1>Procesos <span>que piensan</span></h1>
<p class="entrada">Un proceso no piensa. Piensan las personas que lo diseñan y las que lo ejecutan. Este libro de Manuel Vega Ulloa trata de cuánto de ese pensamiento delegar a una máquina, a cuál y con qué límites.</p>
<div class="acciones"><a class="boton" id="seguir" href="libro/{caps[0][0]}.html">Empezar a leer</a><a class="boton hueco" href="{PDF}">Descargar PDF ({PAG} páginas)</a></div></div>
<div class="figura" aria-hidden="true"><svg viewBox="0 0 400 520"><path class="guion" d="M190 -400V38" stroke="#7f95b8" stroke-width="4" stroke-dasharray="13 9"/><path d="M190 180H900" stroke="#e0ad3e" stroke-width="34"/><path d="M190 180H30" stroke="#e0ad3e" stroke-width="34"/><circle cx="6" cy="180" r="32" fill="#0e2240" stroke="#f6f1e4" stroke-width="14"/><rect x="103" y="93" width="174" height="174" rx="17" transform="rotate(45 190 180)" fill="#e0ad3e"/><g fill="#0e2240"><circle cx="190" cy="163" r="52"/><path d="M64 540V352c0-72 57-124 126-124s126 52 126 124v188z"/></g><g fill="#f6f1e4"><circle cx="190" cy="163" r="43"/><path d="M73 540V352c0-67 52-115 117-115s117 48 117 115v188z"/></g></svg></div>
</section>
<section class="recorrido oscuro" id="capitulos" aria-label="Capítulos">
<div class="flujo"><div class="evento"><p><a href="libro/{caps[0][0]}.html" style="color:inherit">Prólogo</a></p></div>{partes}
<div class="evento fin"><div><p id="cuenta"></p><button id="olvidar" type="button" hidden>Borrar mi avance</button></div></div></div>
</section>
<section class="banda" id="regla">
<h2>¿Quién decide esta compra?</h2>
<p class="intro">Antes de pensar en inteligencia artificial, pruebe si la decisión cabe en una tabla. Mueva el monto y vea qué fila gana. La tabla se lee de arriba hacia abajo y es la del <a href="{cap5}">capítulo 5</a>.</p>
<div class="compra">
<form id="compra"><fieldset aria-describedby="resultado"><div class="monto"><label for="monto">Monto de la compra</label><output for="monto">1.800 USD</output><input id="monto" name="monto" type="range" min="0" max="13" step="1" value="6"></div>
<div><label class="marca2"><input type="checkbox" name="calificado" checked>El proveedor está calificado</label><label class="marca2"><input type="checkbox" name="presupuesto" checked>Está en presupuesto</label></div>
<p class="resultado" id="resultado" aria-live="polite"></p></fieldset></form>
<div class="tabla"><table class="reglas"><thead><tr><th scope="col">Monto (USD)</th><th scope="col">Calificado</th><th scope="col">En presupuesto</th><th scope="col">Resultado</th></tr></thead><tbody>
<tr><td>Cualquiera</td><td>No</td><td>Cualquiera</td><td>Calificar al proveedor primero</td></tr><tr><td>Hasta 500</td><td>Sí</td><td>Sí</td><td>Aprobación automática</td></tr><tr><td>Hasta 5.000</td><td>Sí</td><td>Sí</td><td>Jefe de área</td></tr><tr><td>Más de 5.000</td><td>Sí</td><td>Sí</td><td>Gerencia</td></tr><tr><td>Cualquiera</td><td>Sí</td><td>No</td><td>Gerencia y Finanzas</td></tr></tbody></table></div>
</div>
</section>
<section class="banda labs" id="laboratorios">
<h2>Seis laboratorios con código</h2>
<p class="intro">Del primer diagrama ejecutable a una orden de compra de Odoo 20 que espera la decisión de una persona. Cinco se ejecutaron completos; en el 6.1 falta la prueba en un servidor Operaton real, y el texto lo advierte.</p>
<div class="tabla"><table><thead><tr><th scope="col">Laboratorio</th><th scope="col">Herramienta</th><th scope="col">Tiempo</th></tr></thead><tbody>{tl}</tbody></table></div>
<div class="acciones"><a class="boton" href="laboratorios.zip">Descargar código y diagramas (ZIP)</a></div>
</section>
<section class="banda libro">
<img src="libro/img/portada.png" width="1600" height="2200" loading="lazy" alt="Portada de Procesos que piensan: una línea de proceso punteada llega a una persona situada en el punto de decisión">
<div><h2>Para usar mañana</h2>
<p class="intro">El libro termina con fichas para describir un proceso y un agente, una lista de salida a producción y una autoevaluación de diez preguntas.</p>
<ul><li><a href="libro/{caps[17][0]}.html">Plantillas</a></li><li><a href="libro/{caps[18][0]}.html">Autoevaluación</a></li><li><a href="libro/{caps[16][0]}.html">Glosario</a></li><li><a href="libro/{caps[15][0]}.html">Epílogo</a></li><li><a href="{REPO}">Textos y código en GitHub</a></li></ul></div>
</section>
</main>'''
(SAL / "index.html").write_text(pagina(f"{TIT}: libro de BPM 5.0 con laboratorios de BPMN y Odoo 20", desc, "", home, "", tipo="book"), encoding="utf-8")
rutas = [""] + [f"libro/{st}.html" for st, _ in caps]
(SAL / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}{r}</loc></url>" for r in rutas) + "</urlset>\n")
print("Sitio listo en", SAL, "·", len(rutas), "páginas")
