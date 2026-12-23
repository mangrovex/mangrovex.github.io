"""Cliente mínimo de la API JSON-2 de Odoo 20 y las tres acciones del proceso."""
import os
import requests

URL = os.environ["ODOO_URL"]            # http://localhost:8069
CABECERAS = {
    "Authorization": f"bearer {os.environ['ODOO_API_KEY']}",
    "X-Odoo-Database": os.environ["ODOO_DB"],
}


def llamar(modelo, metodo, **parametros):
    try:
        r = requests.post(f"{URL}/json/2/{modelo}/{metodo}", headers=CABECERAS,
                          json=parametros, timeout=15)
    except requests.RequestException as error:
        raise RuntimeError(f"Odoo no responde ({type(error).__name__})") from error
    if not r.ok:
        raise RuntimeError(f"Odoo {r.status_code}: {r.json().get('message', r.text[:200])}")
    return r.json()


def leer_orden(orden):
    datos = llamar("purchase.order", "read", ids=[orden],
                   fields=["name", "state", "amount_total", "partner_id"], load=None)
    if not datos:
        raise RuntimeError(f"La orden {orden} no existe")
    o = datos[0]
    return {"numero": o["name"], "monto": o["amount_total"], "estado": o["state"],
            "proveedor": o["partner_id"]}


def aprobar_orden(orden, quien):
    if leer_orden(orden)["estado"] == "to approve":
        llamar("purchase.order", "button_approve", ids=[orden])
        anotar(orden, f"Aprobada por {quien} en el proceso de compras.")
    return exigir(orden, "purchase")


def cancelar_orden(orden, quien):
    if leer_orden(orden)["estado"] == "to approve":
        llamar("purchase.order", "button_cancel", ids=[orden])
        anotar(orden, f"Rechazada por {quien} en el proceso de compras.")
    return exigir(orden, "cancel")


def exigir(orden, esperado):
    # Odoo ignora en silencio una aprobación sin permiso: siempre se comprueba
    estado = leer_orden(orden)["estado"]
    if estado != esperado:
        raise RuntimeError(f"La orden {orden} quedó en «{estado}», se esperaba «{esperado}»")
    return estado


def anotar(orden, texto):
    llamar("purchase.order", "message_post", ids=[orden], body=texto)
