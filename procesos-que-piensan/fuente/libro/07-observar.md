# Capítulo 7. Observar: la minería de procesos

La minería de procesos reconstruye lo que ocurrió a partir de las huellas que dejan los sistemas. Reemplaza el «yo creo que» por «en estos casos pasó esto». Para una empresa con ERP, los datos suelen estar ya guardados y falta mirarlos.

## Tres columnas bastan para empezar

Cada fila del registro de eventos necesita tres datos: qué caso, qué actividad y cuándo. Todo lo demás enriquece el análisis.

| Caso | Actividad | Fecha y hora | Usuario |
| --- | --- | --- | --- |
| P-03 | Solicitar | 2026-11-03 09:12 | Compras 1 |
| P-03 | Ordenar | 2026-11-03 11:40 | Compras 1 |
| P-03 | Aprobar | 2026-11-06 16:05 | Jefe de área |
| P-03 | Recibir | 2026-11-09 10:20 | Bodega |
| P-03 | Pagar | 2026-11-11 09:12 | Tesorería |

## Un ejemplo que cabe en la mano

Estos son cinco pedidos inventados. El modelo oficial dice: Solicitar → Aprobar → Ordenar → Recibir → Pagar.

| Caso | Recorrido real | Días |
| --- | --- | --- |
| P-01 | Solicitar → Aprobar → Ordenar → Recibir → Pagar | 9 |
| P-02 | Solicitar → Aprobar → Ordenar → Recibir → Pagar | 11 |
| P-03 | Solicitar → **Ordenar → Aprobar** → Recibir → Pagar | 8 |
| P-04 | Solicitar → **Devolver → Corregir** → Aprobar → Ordenar → Recibir → Pagar | 19 |
| P-05 | Solicitar → Aprobar → Ordenar → Recibir → Pagar | 10 |

Con esa tabla ya se puede decir bastante:

- **Hay tres variantes.** La oficial cubre tres de cinco casos, un 60 %.
- **El promedio engaña.** Es de 11,4 días, pero la mediana es de 10. Un solo caso con devolución explica la diferencia.
- **El caso más rápido es el que rompió la regla.** P-03 compró primero y pidió permiso después. Si solo se premia la velocidad, se premia el incumplimiento.
- **El retraso nace al inicio.** P-04 no necesitaba aprobadores más veloces. Necesitaba una solicitud bien hecha.

Ese es el valor de la técnica: velocidad y cumplimiento se ven en el mismo lugar.

## Los tres usos clásicos

1. **Descubrir** el proceso real a partir del registro.
2. **Comprobar la conformidad**, es decir, comparar lo ocurrido con lo diseñado.
3. **Mejorar**, al sumar tiempos, costos y responsables sobre el modelo.

## De un caso a muchos objetos

La minería clásica obliga a elegir un solo identificador. La realidad es menos ordenada: un pedido genera dos entregas, y esas entregas se juntan en una factura con otras tres. ¿Cuál es «el caso»?

La minería centrada en objetos evita la elección forzada. Un evento puede tocar a la vez un pedido, una entrega y una factura. El estándar [OCEL 2.0](https://arxiv.org/abs/2403.01975), publicado en 2024, define cómo guardar esos registros en SQLite, XML o JSON. Para el formato tradicional existe XES, normado como IEEE 1849.

Para experimentar sin comprar una plataforma existe [PM4Py](https://github.com/process-intelligence-solutions/pm4py), una biblioteca de minería de procesos en Python. Su edición abierta usa la licencia AGPL-3.0, que obliga a compartir el código en ciertos usos. Revísela antes de incluirla en un producto comercial; el proyecto ofrece otra licencia para código cerrado.

## Tres cuidados

**La hora del registro no siempre es la hora del trabajo.** Quien recibe mercadería el lunes y la registra el jueves crea una demora que no existió.

**Lo que no pasa por el sistema no aparece.** La llamada, el favor y el papel quedan fuera. La minería indica dónde mirar, y después hay que ir a mirar.

**Se analiza el proceso, no a la persona.** El campo «usuario» es un dato personal. Usarlo para vigilar individuos destruye la confianza y puede traer problemas legales. Agrupe por rol siempre que sea posible.

## Preparar los laboratorios de minería

Los tres usan el mismo entorno. *Probados con PM4Py 2.7.23.18.*

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pm4py==2.7.23.18 requests
```

El mapa del laboratorio 7.2 necesita además el programa [Graphviz](https://graphviz.org/download/).

## Laboratorio 7.1. Variantes y conformidad de cinco pedidos

**Objetivo:** comprobar con código lo que este capítulo calculó a mano. **Tiempo:** unos 20 minutos.

Guarde esto como `variantes.py`:

```python
"""Laboratorio 7.1: los cinco pedidos del capítulo, analizados con PM4Py."""
import pandas as pd
import pm4py

OFICIAL = ["Solicitar", "Aprobar", "Ordenar", "Recibir", "Pagar"]
CASOS = {
    "P-01": (OFICIAL, 9),
    "P-02": (OFICIAL, 11),
    "P-03": (["Solicitar", "Ordenar", "Aprobar", "Recibir", "Pagar"], 8),
    "P-04": (["Solicitar", "Devolver", "Corregir"] + OFICIAL[1:], 19),
    "P-05": (OFICIAL, 10),
}
filas = []
for caso, (pasos, dias) in CASOS.items():
    inicio = pd.Timestamp("2026-11-03 09:00", tz="UTC")
    for i, paso in enumerate(pasos):
        hora = inicio + pd.Timedelta(days=dias) * i / (len(pasos) - 1)
        filas.append({"caso": caso, "actividad": paso, "hora": hora})
registro = pm4py.format_dataframe(pd.DataFrame(filas), case_id="caso",
                                  activity_key="actividad", timestamp_key="hora")

print("VARIANTES")
for variante, cantidad in sorted(pm4py.get_variants(registro).items(), key=lambda v: -v[1]):
    print(f"  {cantidad} caso(s): {' > '.join(variante)}")

duracion = pd.Series(pm4py.get_all_case_durations(registro)) / 86400
print(f"DURACIÓN  promedio {duracion.mean():.1f} días, mediana {duracion.median():.1f}")

# Conformidad: el modelo oficial se aprende solo de los casos correctos
buenos = registro[registro["caso"].isin(["P-01", "P-02", "P-05"])]
red = pm4py.discover_petri_net_inductive(buenos)
print("CONFORMIDAD")
for caso, r in zip(CASOS, pm4py.conformance_diagnostics_alignments(registro, *red)):
    desvios = [paso for paso in r["alignment"] if ">>" in paso and paso[1] is not None]
    print(f"  {caso}: aptitud {r['fitness']:.2f}  desvíos {desvios}")

pm4py.write_bpmn(pm4py.discover_bpmn_inductive(registro), "descubierto.bpmn")
print("Modelo guardado en descubierto.bpmn")
```

Al ejecutar `python variantes.py` debe ver:

```text
VARIANTES
  3 caso(s): Solicitar > Aprobar > Ordenar > Recibir > Pagar
  1 caso(s): Solicitar > Ordenar > Aprobar > Recibir > Pagar
  1 caso(s): Solicitar > Devolver > Corregir > Aprobar > Ordenar > Recibir > Pagar
DURACIÓN  promedio 11.4 días, mediana 10.0
CONFORMIDAD
  P-01: aptitud 1.00  desvíos []
  P-02: aptitud 1.00  desvíos []
  P-03: aptitud 0.80  desvíos [('>>', 'Aprobar'), ('Aprobar', '>>')]
  P-04: aptitud 0.83  desvíos [('Devolver', '>>'), ('Corregir', '>>')]
  P-05: aptitud 1.00  desvíos []
Modelo guardado en descubierto.bpmn
```

**Cómo leer los desvíos.** `('>>', 'Aprobar')` significa que el modelo esperaba una aprobación y no ocurrió en ese momento. `('Aprobar', '>>')` significa que ocurrió cuando el modelo ya no la esperaba. Juntos cuentan la historia de P-03: el permiso llegó tarde.

Abra `descubierto.bpmn` en un modelador. La herramienta dibujó el proceso real, con atajos y devoluciones incluidos.

## Laboratorio 7.2. Encontrar el cuello de botella

**Objetivo:** ubicar la espera más larga en 300 compras simuladas y descubrir a quién afecta. **Tiempo:** unos 30 minutos.

Guarde esto como `cuello.py`:

```python
"""Laboratorio 7.2: encontrar la espera más larga en 300 compras simuladas."""
import random
import pandas as pd
import pm4py

random.seed(2026)
# Espera típica en horas antes de cada actividad (datos inventados)
ESPERA = {"Aprobar": 40, "Ordenar": 6, "Recibir": 72, "Pagar": 30}
filas = []
for n in range(300):
    monto = random.choice([200, 900, 3000, 8000])
    hora = pd.Timestamp("2026-07-01 08:00", tz="UTC") + pd.Timedelta(hours=random.uniform(0, 2000))
    filas.append((f"C{n:03}", "Solicitar", hora, monto))
    for paso, tipica in ESPERA.items():
        if paso == "Aprobar" and monto == 8000:
            tipica = 130                      # la gerencia aprueba una vez por semana
        hora += pd.Timedelta(hours=random.expovariate(1 / tipica))
        filas.append((f"C{n:03}", paso, hora, monto))
        if paso == "Aprobar" and random.random() < 0.15:
            hora += pd.Timedelta(hours=random.expovariate(1 / 24))
            filas.append((f"C{n:03}", "Corregir", hora, monto))
tabla = pd.DataFrame(filas, columns=["caso", "actividad", "hora", "monto"])
tabla.to_csv("eventos.csv", index=False)

registro = pm4py.format_dataframe(tabla, case_id="caso", activity_key="actividad",
                                  timestamp_key="hora")
registro = registro.sort_values(["caso", "hora"])
registro["espera_h"] = registro.groupby("caso")["hora"].diff().dt.total_seconds() / 3600
registro["desde"] = registro.groupby("caso")["actividad"].shift()

tramos = registro.dropna().groupby(["desde", "actividad"])["espera_h"]
print(tramos.agg(casos="count", mediana="median", p90=lambda s: s.quantile(.9))
      .round(1).sort_values("mediana", ascending=False).to_string())

print("\nEspera por aprobación según el monto (mediana, horas)")
aprobar = registro[registro["actividad"] == "Aprobar"]
print(aprobar.groupby("monto")["espera_h"].median().round(1).to_string())

mapa = pm4py.discover_performance_dfg(registro)
pm4py.save_vis_performance_dfg(*mapa, "mapa.svg", aggregation_measure="median")
```

El programa imprime estos tiempos, en horas:

| Desde | Hasta | Casos | Mediana | Percentil 90 |
| --- | --- | --- | --- | --- |
| Ordenar | Recibir | 300 | 48,5 | 190,9 |
| Solicitar | Aprobar | 300 | 38,0 | 141,2 |
| Recibir | Pagar | 300 | 20,1 | 64,2 |
| Aprobar | Corregir | 41 | 15,1 | 58,4 |
| Corregir | Ordenar | 41 | 6,2 | 12,5 |
| Aprobar | Ordenar | 259 | 3,6 | 14,5 |

El tramo más lento es la entrega del proveedor, que la empresa controla solo en parte. El segundo es la aprobación, que depende por completo de ella. El corte por monto muestra dónde está el problema: la mediana va de 25 a 36 horas en las compras de hasta 3.000 USD y sube a 101 en las de 8.000.

Pedir a todos los jefes que aprueben más rápido sería injusto e inútil. La demora está en un solo grupo. En su empresa habría que preguntar por qué antes de proponer una solución.

**Reto:** calcule cuánto baja la mediana total del proceso si la gerencia aprueba como los demás.

## Laboratorio 7.3. Los eventos de su propio Odoo 20

**Objetivo:** construir un registro de eventos con las compras de una base real. **Tiempo:** unos 30 minutos. *Probado con Odoo 20.0 Community y datos de demostración.*

Necesita una clave de API de un usuario que pueda leer compras y facturas. El laboratorio 8.1 explica cómo crearla. Aquí basta una clave de solo lectura.

```bash
export ODOO_URL=http://localhost:8069
export ODOO_DB=mi_base_de_prueba
export ODOO_API_KEY=su_clave
```

Guarde esto como `desde_odoo.py`:

```python
"""Laboratorio 7.3: arma un registro de eventos con las compras de Odoo 20."""
import os
import pandas as pd
import pm4py
import requests


def buscar(modelo, dominio, campos):
    r = requests.post(
        f"{os.environ['ODOO_URL']}/json/2/{modelo}/search_read",
        headers={"Authorization": f"bearer {os.environ['ODOO_API_KEY']}",
                 "X-Odoo-Database": os.environ["ODOO_DB"]},
        json={"domain": dominio, "fields": campos, "limit": 5000, "order": "id desc"},
        timeout=60)
    r.raise_for_status()
    return r.json()


ordenes = buscar("purchase.order", [["state", "!=", "cancel"]],
                 ["name", "create_date", "date_approve"])
facturas = buscar("account.move", [["move_type", "=", "in_invoice"],
                                   ["invoice_origin", "!=", False]],
                  ["invoice_origin", "create_date"])
filas = []
for o in ordenes:
    filas.append((o["name"], "Crear orden", o["create_date"]))
    if o["date_approve"]:
        filas.append((o["name"], "Aprobar orden", o["date_approve"]))
numeros = {o["name"] for o in ordenes}
for f in facturas:
    for origen in f["invoice_origin"].split(", "):
        if origen in numeros:
            filas.append((origen, "Registrar factura", f["create_date"]))

tabla = pd.DataFrame(filas, columns=["caso", "actividad", "hora"])
tabla["hora"] = pd.to_datetime(tabla["hora"], utc=True)
tabla.to_csv("eventos_odoo.csv", index=False)
registro = pm4py.format_dataframe(tabla, case_id="caso", activity_key="actividad",
                                  timestamp_key="hora")
print(f"{len(ordenes)} órdenes, {len(tabla)} eventos")
for variante, cantidad in sorted(pm4py.get_variants(registro).items(), key=lambda v: -v[1]):
    print(f"  {cantidad:4}  {' > '.join(variante)}")
```

En la base de demostración usada para la prueba, el resultado fue este. El suyo será distinto:

```text
16 órdenes, 25 eventos
     9  Crear orden
     5  Crear orden > Aprobar orden
     2  Crear orden > Aprobar orden > Registrar factura
```

Busque una variante en particular: «Registrar factura» antes de «Aprobar orden». Es la compra que se regularizó cuando la factura ya había llegado, el mismo hallazgo de La Ría en el capítulo 13.

**Límite del ejercicio.** El programa usa fechas guardadas en cada documento, que solo muestran la última aprobación. Una orden aprobada, devuelta y aprobada otra vez parecerá limpia. Para verla completa hace falta un registro de cada cambio, como el que lleva el motor del laboratorio 8.1.

## Para llevar a su empresa

- [ ] Exporte cien casos con las tres columnas básicas.
- [ ] Cuente las variantes. Si pasan de diez, revise primero la calidad del dato.
- [ ] Busque el equivalente a P-03: el caso rápido que se saltó un control.
