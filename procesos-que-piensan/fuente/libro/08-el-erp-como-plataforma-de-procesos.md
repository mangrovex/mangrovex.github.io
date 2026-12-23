# Capítulo 8. El ERP como plataforma de procesos

Para la mayoría de empresas medianas, el mejor punto de partida ya está instalado. El ERP conoce a los clientes, los productos, los precios y los permisos. Antes de sumar otra plataforma conviene agotar lo que esa puede hacer.

## Qué resuelve bien y qué no

| Necesidad | ¿El ERP alcanza? |
| --- | --- |
| Aprobaciones por monto y rol | Casi siempre |
| Actividades, alertas y vencimientos | Sí |
| Trazabilidad de cambios en documentos | Sí, si se activa y se revisa |
| Procesos con muchos sistemas externos | Con ayuda de una capa de integración |
| Casos de meses con reglas cambiantes | Evalúe un motor de procesos aparte |
| Análisis de variantes | Exporte los datos a una herramienta de minería |

## El ejemplo de Odoo 20

Odoo sirve para ver hacia dónde van los ERP. La versión 20 salió en [septiembre de 2026](https://www.cybrosys.com/odoo/odoo-20-features/). Según los resúmenes técnicos consultados, estos cambios importan para la gestión de procesos:

- **Agentes que actúan.** Pueden [crear y actualizar registros](https://ecosire.com/es/blog/whats-new-in-odoo-20), también a partir de un archivo como un PDF.
- **Disparadores.** Una acción automática o programada puede convocar a un agente, y queda una conversación para revisar qué hizo.
- **Habilidades.** Las [«skills»](https://www.cybrosys.com/blog/whats-new-in-odoo-20-ai-key-features-and-updates) reúnen instrucciones y herramientas. Un agente sin habilidades informa, pero no modifica registros.
- **Conexión externa.** Un servidor basado en el protocolo MCP permite que clientes de IA externos trabajen con la base, dentro de los permisos del usuario.
- **Costo variable.** Las funciones de IA consumen créditos y corresponden a la edición Enterprise.

Dos detalles merecen atención antes de activar algo. Primero, la misma fuente advierte que marcar una herramienta como «solo lectura» informa al cliente externo, pero no impide el cambio. El límite real está en los permisos del usuario. Segundo, la versión 20 [reemplaza las reglas de registro](https://ecosire.com/es/blog/whats-new-in-odoo-20) por dominios en los derechos de acceso. Todo módulo propio debe revisar y volver a probar su seguridad.

## Configurar antes que programar

Un proceso a la medida se paga dos veces: al construirlo y en cada actualización. La secuencia razonable es usar el estándar, configurar, extender con un módulo pequeño y, solo si hay una ventaja competitiva clara, desarrollar algo propio. Cuando un usuario pide «que haga lo mismo que el sistema anterior», conviene preguntar qué problema resolvía aquello. A veces el problema ya no existe.

## Laboratorio 8.1. Integrar Odoo 20 con un proceso BPMN

**Objetivo:** que una orden de compra de Odoo inicie un proceso BPMN, espere a la persona correcta y vuelva a Odoo con la decisión. **Tiempo:** unas 2 horas. *Probado de principio a fin con Odoo 20.0 Community y SpiffWorkflow 3.2.0.*

![Odoo avisa, el motor coordina y Odoo conserva el resultado](img/odoo-bpmn.png)

*Laboratorio 8.1 · quién hace qué*

**¿Hace falta un motor para esto?** Si basta un solo nivel de aprobación, no: Odoo ya lo trae. El laboratorio agrega lo que ese control no cubre, dos aprobadores según el monto y un registro de cada paso. Con esa base puede sumar plazos, otras áreas u otros sistemas.

**Paso 1. Prepare Odoo.** Use una base de prueba, nunca la de producción. En Odoo Online, revise antes que su plan [incluya la API externa](https://www.odoo.com/documentation/20.0/es_419/developer/reference/external_api.html).

1. Instale Compras (`purchase`) y Reglas de automatización (`base_automation`).
2. En los ajustes de Compras, active la aprobación de órdenes con un monto mínimo de 500.
3. Cree el usuario «Robot de compras», con permiso de administrador solo en Compras.
4. Entre como ese usuario y, en sus preferencias, cree una clave de API. Póngale vencimiento y guárdela fuera del código.

Dos detalles del paso 2 sorprenden. Una orden de 500 exactos **sí** pide aprobación, porque Odoo solo deja pasar las menores al límite. Y las órdenes que confirma un administrador de Compras no se detienen nunca. Pruebe con un comprador común.

**Paso 2. Cree el aviso.** Con el modo desarrollador activo, vaya a Ajustes, Técnico, Automatización y cree una regla:

| Campo | Valor |
| --- | --- |
| Modelo | Orden de compra |
| Disparador | El estado cambia a «Por aprobar» |
| Acción | Enviar notificación por webhook |
| URL | `http://localhost:8090/compras/` seguido de su secreto |

Los nombres pueden variar según el idioma. El webhook no necesita campos adicionales, porque Odoo siempre envía el modelo y el identificador del registro. El motor leerá lo demás por la API, así que un aviso falso no puede inventar un monto.

**Paso 3. Dibuje el proceso** `compra_odoo.bpmn`, o use el archivo que acompaña al libro. Respete los identificadores:

| Elemento | Identificador | Contenido |
| --- | --- | --- |
| Proceso | `compra_odoo` | Marcado como ejecutable |
| Tarea de script | `leer` | `compra = leer_orden(orden)` |
| Compuerta «¿Más de 5.000?» | `g_monto` | Salida a gerencia: `compra["monto"] > 5000`; por defecto, jefe |
| Tareas de usuario | `jefe` y `gerencia` | «Decide el jefe de área» y «Decide la gerencia» |
| Compuerta «¿Aprobada?» | `g_decision` | Salida sí: `aprobado`; por defecto, no |
| Tarea de script | `aprobar` | `estado = aprobar_orden(orden, quien)` |
| Tarea de script | `cancelar` | `estado = cancelar_orden(orden, quien)` |

Las dos tareas de usuario llegan a `g_decision`. Cada tarea final termina en su propio evento de fin.

**Paso 4. Conecte con Odoo.** La versión 20 usa la API JSON-2: una petición a `/json/2/modelo/método` con la clave en la cabecera. Las vías antiguas, XML-RPC y JSON-RPC, están marcadas para retiro en Odoo 22. Guarde esto como `odoo20.py`:

```python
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
```

La función `exigir` nació de una prueba. Cuando el usuario no tiene permiso, Odoo responde sin error y la orden sigue igual. Quien no comprueba el resultado cree que aprobó.

**Paso 5. Construya el motor.** Guarde esto como `motor.py`, en la misma carpeta:

```python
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
```

Este motor escucha solo en la misma máquina. Si su Odoo corre en Docker, `localhost` es el contenedor y no su computadora: tendrá que ajustar la URL del webhook y la dirección en que escucha el motor.

**Paso 6. Hágalo funcionar.** En una terminal, con el entorno del laboratorio 6.2 activo:

```bash
pip install requests
export ODOO_URL=http://localhost:8069
export ODOO_DB=mi_base_de_prueba
export ODOO_API_KEY=la_clave_del_robot
export MOTOR_SECRETO=una_cadena_larga_al_azar
python motor.py servir
```

Entre a Odoo como comprador y confirme tres órdenes: una de 320, una de 1.800 y una de 9.000. La primera se aprueba sola en Odoo. Las otras dos llegan al motor. En una segunda terminal, con las mismas variables, vea los casos y decida:

```bash
python motor.py listar
python motor.py decidir 1 si "Ana Jefa"
python motor.py decidir 2 no "Luis Gerente"
```

La lista muestra a cada orden con su responsable:

```text
caso 1  orden 19  Decide el jefe de área  
caso 2  orden 20  Decide la gerencia  
```

Unos segundos después, la orden de 1.800 queda aprobada en Odoo, la de 9.000 cancelada y ambas llevan una nota con el nombre de quien decidió.

**Paso 7. Rómpalo a propósito.** Aquí se aprende lo que una demostración no enseña.

| Prueba | Resultado esperado | Por qué |
| --- | --- | --- |
| Envíe dos veces el mismo aviso | Un solo caso abierto | El índice único da idempotencia |
| Use una URL con el secreto equivocado | Respuesta 404 y ningún caso | El motor no confía en desconocidos |
| Apague Odoo, decida y vuelva a encenderlo | El caso se completa solo | La decisión se guarda y se reintenta hasta cinco veces |
| Quite al robot el permiso de administrador | Error visible en `listar` | `exigir` comprueba el estado real |
| Reinicie el motor con un caso abierto | El caso sigue en su lugar | El estado vive en SQLite |

Después de cinco fallas seguidas, unos diez segundos, el motor deja de insistir y conserva el error. Para reintentar habrá que atender la causa y poner en cero la columna `intentos`.

**Paso 8. Cierre el ciclo.** La tabla `eventos` ya tiene caso, actividad y hora. Expórtela y analícela como en el laboratorio 7.1:

```bash
python -c "import sqlite3, pandas; pandas.read_sql('SELECT * FROM eventos', sqlite3.connect('motor.db')).to_csv('eventos.csv', index=False)"
```

Ese comando necesita `pandas`, que se instala junto con PM4Py. El proceso ahora se ejecuta y deja la evidencia para mejorarlo.

**Antes de llevarlo a producción.** El laboratorio deja fuera, a propósito, varias piezas:

- **Identidad.** Cualquiera con acceso a la terminal puede firmar como «Ana Jefa». Hace falta un inicio de sesión real.
- **Separación.** Un administrador de Compras todavía puede aprobar en Odoo sin pasar por el proceso. Limite ese grupo.
- **Transporte.** Use HTTPS y restrinja la red. Odoo escribe la URL completa del webhook en su bitácora, con el secreto incluido.
- **Avisos perdidos.** Odoo envía el webhook una sola vez. Agregue una revisión diaria que busque órdenes por aprobar sin caso abierto.
- **Moneda.** El límite de 5.000 supone una sola moneda.

**¿Y con Operaton?** El módulo `odoo20.py` sirve igual. Cambie las tareas de script por tareas externas, como en el laboratorio 6.1, y llame a `aprobar_orden` desde el trabajador. La base de casos, los reintentos y las pantallas los aporta el motor, y `motor.py` se reduce a recibir el webhook e iniciar el proceso.

## Para llevar a su empresa

- [ ] Liste cinco funciones de su ERP que paga y no usa.
- [ ] Revise quién tiene permisos de administrador y por qué.
- [ ] Cree un usuario propio y limitado para cada automatización. Nunca use el de una persona.
