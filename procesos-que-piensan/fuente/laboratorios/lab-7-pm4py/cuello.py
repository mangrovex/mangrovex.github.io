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
