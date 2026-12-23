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
