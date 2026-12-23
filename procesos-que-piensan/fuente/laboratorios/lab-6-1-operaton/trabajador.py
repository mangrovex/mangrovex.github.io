"""Trabajador externo: Operaton publica la tarea y este programa la resuelve."""
import requests

MOTOR = "http://localhost:8080/engine-rest"
YO = "trabajador-1"
CALIFICADOS = {"Papelera Andina", "Tecno Puerto"}

while True:
    tareas = requests.post(f"{MOTOR}/external-task/fetchAndLock", json={
        "workerId": YO, "maxTasks": 5, "asyncResponseTimeout": 20000,
        "topics": [{"topicName": "validar-proveedor", "lockDuration": 30000}],
    }, timeout=30).json()
    for t in tareas:
        proveedor = t["variables"]["proveedor"]["value"]
        try:
            ok = proveedor in CALIFICADOS
            requests.post(f"{MOTOR}/external-task/{t['id']}/complete", json={
                "workerId": YO,
                "variables": {"calificado": {"value": ok, "type": "Boolean"}},
            }, timeout=30).raise_for_status()
            print(f"{t['businessKey']}: {proveedor} calificado={ok}")
        except Exception as error:
            quedan = (t["retries"] or 3) - 1
            requests.post(f"{MOTOR}/external-task/{t['id']}/failure", json={
                "workerId": YO, "errorMessage": str(error)[:200],
                "retries": quedan, "retryTimeout": 10000,
            }, timeout=30)
