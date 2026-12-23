<p align="center"><img src="libro/img/portada.png" alt="Portada de Procesos que piensan, de Manuel Vega" width="420"></p>

# Procesos que piensan

**BPM 5.0 y las tecnologías detrás de los procesos inteligentes**

Manuel Vega Ulloa · diciembre de 2026

**[Leer el libro en su sitio web](https://mangrovex.github.io/procesos-que-piensan/)** o [descargarlo en PDF](../procesos-que-piensan.pdf).

## Qué hay aquí

- [`libro`](libro): los capítulos en Markdown y sus ilustraciones.
- [`laboratorios`](laboratorios): el código y los diagramas BPMN de los seis laboratorios. Su [README](laboratorios/README.md) dice qué se probó y qué falta probar.
- [`sitio`](sitio): el generador del sitio web y el original de la portada.

## Regenerar el sitio

    python3 sitio/construir.py /tmp/procesos-que-piensan

La carpeta de salida se borra y se vuelve a crear. No use como salida la carpeta publicada, porque contiene estas fuentes. Genere en otro lugar y copie el resultado.

## Derechos

© 2026 Manuel Vega Ulloa. El libro (en PDF y por capítulos), sus ilustraciones y los laboratorios se publican bajo la licencia [Creative Commons Atribución-NoComercial-CompartirIgual 4.0 Internacional](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es) (CC BY-NC-SA 4.0). Puede copiarlos y adaptarlos si cita al autor, enlaza la licencia, indica los cambios, no los usa con fines comerciales y comparte su versión con la misma licencia. El texto legal está en [`LICENSE`](LICENSE).

La licencia GPL de la raíz de este repositorio **no** se aplica a la carpeta `procesos-que-piensan`.

Las tipografías Poppins y Literata se distribuyen con la licencia SIL Open Font License, incluida en `sitio/fuentes`. Las obras citadas, las marcas y los nombres de productos pertenecen a sus titulares.
