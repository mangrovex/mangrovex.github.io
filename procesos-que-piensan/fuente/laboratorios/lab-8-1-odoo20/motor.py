"""Motor de compras: recibe avisos de Odoo, ejecuta el BPMN y responde a Odoo."""
import hmac
import json
import os
import sqlite3
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from SpiffWorkflow import TaskState
from SpiffWorkflow.bpmn.parser import BpmnParser
from SpiffWorkflow.bpmn.script_engine import PythonScriptEngine, TaskDataEnvironment
from SpiffWorkflow.bpmn.serializer import BpmnWorkflowSerializer
from SpiffWorkflow.bpmn.workflow import BpmnWorkflow
import odoo20

RUTA = "/compras/" + os.environ["MOTOR_SECRETO"]
MAX_INTENTOS = 5
scripts = PythonScriptEngine(TaskDataEnvironment({
    "leer_orden": odoo20.leer_orden,
    "aprobar_orden": odoo20.aprobar_orden,
    "cancelar_orden": odoo20.cancelar_orden,
}))
serializador = BpmnWorkflowSerializer(BpmnWorkflowSerializer.configure())


def base():
    db = sqlite3.connect("motor.db", timeout=10)
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE IF NOT EXISTS casos (
            id INTEGER PRIMARY KEY, orden INTEGER NOT NULL, abierto INTEGER DEFAULT 1,
            flujo TEXT, espera TEXT, decision INTEGER, quien TEXT,
            intentos INTEGER DEFAULT 0, error TEXT);
        CREATE UNIQUE INDEX IF NOT EXISTS un_caso_abierto ON casos(orden) WHERE abierto;
        CREATE TABLE IF NOT EXISTS eventos (
            caso INTEGER, orden INTEGER, actividad TEXT, hora TEXT DEFAULT CURRENT_TIMESTAMP);
    """)
    return db


class Aviso(BaseHTTPRequestHandler):
    """Guarda el aviso y contesta enseguida: Odoo solo espera un segundo."""
    def do_POST(self):
        cuerpo = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if not hmac.compare_digest(self.path, RUTA):
            return self.responder(404)
        try:
            orden = int(json.loads(cuerpo)["_id"])
        except (ValueError, KeyError, TypeError):
            return self.responder(400)
        with base() as db:
            # El índice único descarta el aviso repetido de un caso abierto
            db.execute("INSERT OR IGNORE INTO casos (orden) VALUES (?)", (orden,))
        self.responder(202)

    def responder(self, codigo):
        self.send_response(codigo)
        self.end_headers()

    def log_message(self, *_):
        pass                                     # la ruta lleva el secreto: no se registra


def avanzar(db, caso):
    if caso["flujo"] is None:
        lector = BpmnParser()
        lector.add_bpmn_file("compra_odoo.bpmn")
        flujo = BpmnWorkflow(lector.get_spec("compra_odoo"), script_engine=scripts)
        flujo.get_next_task(state=TaskState.READY).data["orden"] = caso["orden"]
    else:
        flujo = serializador.deserialize_json(caso["flujo"])
        flujo.script_engine = scripts
        tarea = flujo.get_next_task(state=TaskState.READY, manual=True)
        tarea.data.update(aprobado=bool(caso["decision"]), quien=caso["quien"])
        tarea.run()
        anotar(db, caso, tarea.task_spec.bpmn_name)

    flujo.do_engine_steps(did_complete_task=lambda t: (
        anotar(db, caso, t.task_spec.bpmn_name)
        if t.task_spec.bpmn_id in ("leer", "aprobar", "cancelar") else None))
    pendiente = flujo.get_next_task(state=TaskState.READY, manual=True)
    db.execute("""UPDATE casos SET flujo=?, espera=?, abierto=?, decision=NULL,
                  intentos=0, error=NULL WHERE id=?""",
               (serializador.serialize_json(flujo),
                pendiente.task_spec.bpmn_name if pendiente else None,
                int(not flujo.completed), caso["id"]))


def anotar(db, caso, actividad):
    db.execute("INSERT INTO eventos (caso, orden, actividad) VALUES (?,?,?)",
               (caso["id"], caso["orden"], actividad))


def trabajar():
    db = base()
    while True:
        listos = db.execute("""SELECT * FROM casos WHERE abierto AND intentos < ?
                               AND (flujo IS NULL OR decision IS NOT NULL)""",
                            (MAX_INTENTOS,)).fetchall()
        for caso in listos:
            try:
                with db:                         # todo o nada: si falla, no se guarda
                    avanzar(db, caso)
                print(f"caso {caso['id']} (orden {caso['orden']}): avanzó", flush=True)
            except Exception as error:
                with db:
                    db.execute("UPDATE casos SET intentos=intentos+1, error=? WHERE id=?",
                               (str(error)[:300], caso["id"]))
                print(f"caso {caso['id']}: {error}", flush=True)
        time.sleep(2)


def listar():
    for c in base().execute("SELECT * FROM casos ORDER BY id"):
        situacion = "terminado" if not c["abierto"] else c["espera"] or "por iniciar"
        print(f"caso {c['id']}  orden {c['orden']}  {situacion}  {c['error'] or ''}")


def decidir(caso, respuesta, quien):
    with base() as db:
        n = db.execute("""UPDATE casos SET decision=?, quien=?, intentos=0
                          WHERE id=? AND abierto AND espera IS NOT NULL AND decision IS NULL""",
                       (respuesta == "si", quien, caso)).rowcount
    print("Decisión guardada" if n else "Ese caso no espera una decisión")


if __name__ == "__main__":
    if sys.argv[1] == "servir":
        threading.Thread(target=trabajar, daemon=True).start()
        HTTPServer(("127.0.0.1", 8090), Aviso).serve_forever()
    elif sys.argv[1] == "listar":
        listar()
    elif sys.argv[1] == "decidir":
        decidir(int(sys.argv[2]), sys.argv[3], sys.argv[4])
