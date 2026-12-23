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
