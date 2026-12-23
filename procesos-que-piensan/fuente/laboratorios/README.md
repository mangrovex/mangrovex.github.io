# Laboratorios de «Procesos que piensan»

| Carpeta | Capítulo | Necesita |
| --- | --- | --- |
| lab-6-1-operaton | 6 | Docker, Python 3.12 o superior |
| lab-6-2-spiffworkflow | 6 | Python |
| lab-7-pm4py | 7 | Python, Graphviz (solo para el mapa) |
| lab-8-1-odoo20 | 8 | Odoo 20 con Compras y Reglas de automatización, Python |

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Probado en diciembre de 2026: los laboratorios 6.2, 7.1, 7.2, 7.3 y 8.1 se
ejecutaron de principio a fin; el 7.3 y el 8.1, contra Odoo 20.0 Community con
datos de demostración. En el 6.1 se validó el diagrama contra el esquema BPMN
de Operaton y el trabajador contra un simulador de su API REST. Falta
ejecutarlo contra un servidor Operaton real.

PM4Py usa la licencia AGPL-3.0. Son ejemplos didácticos, no código de producción.

© 2026 Manuel Vega Ulloa. Licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es).
