# Capítulo 6. Ejecutar: motores, poco código, robots e integración

Ejecutar un proceso es lograr que cada caso avance sin que alguien tenga que perseguirlo. Hay varias formas de hacerlo y la mejor depende de dónde viven los datos y cuánto cambia la regla.

| Tecnología | Conviene cuando | Evítela cuando |
| --- | --- | --- |
| Flujo dentro del ERP | Los datos y usuarios ya están ahí | El proceso cruza muchos sistemas externos |
| Motor de procesos (BPMN) | Casos largos, varias áreas y sistemas | El flujo tiene tres pasos |
| Plataforma de poco código | Formularios y aprobaciones que cambian seguido | Hay lógica pesada o alto volumen |
| Integración (API, eventos) | Ambos sistemas ofrecen conexión | Un sistema antiguo no la tiene |
| Robot de software (RPA) | No existe otra forma de conectarse | La pantalla cambia con frecuencia |

## El orden de preferencia

Para conectar dos sistemas, recorra esta lista y deténgase en la primera opción viable:

1. **Una función nativa** que ya existe y nadie había activado.
2. **Una API**, con autenticación, reintentos y registro de errores.
3. **Un evento o webhook**, para que un sistema avise a otro cuando algo ocurre.
4. **Un intercambio de archivos** programado, simple y vigilado.
5. **Un robot** que imita a la persona en la pantalla.

El robot va al final porque hereda la fragilidad de la pantalla. Es un puente muy útil hacia sistemas cerrados, y como todo puente provisional, debe tener fecha de revisión.

## Cuatro propiedades que separan un piloto de una operación

**Estado persistente.** Si el servidor se reinicia, el caso sigue donde estaba.

**Idempotencia.** Procesar dos veces el mismo mensaje produce un solo pago. En la práctica significa que cada operación lleva un identificador único y el sistema reconoce los repetidos.

**Compensación.** Cuando falla el paso cuatro, el proceso sabe deshacer los tres anteriores o avisar a quien puede hacerlo.

**Observabilidad.** Alguien puede responder en un minuto dónde está el caso 4.812 y por qué no avanza.

Estas propiedades no lucen en una demostración. Pregunte por ellas de todos modos, porque son las que sostienen la operación el día que algo sale mal.

## Motores BPMN de código abierto

Una empresa puede ejecutar BPMN sin pagar licencia de software. Estas son opciones representativas, con datos consultados en diciembre de 2026:

| Proyecto | Estándares | Lenguaje | Licencia | Conviene cuando |
| --- | --- | --- | --- | --- |
| [Flowable](https://www.flowable.com/open-source) | BPMN, CMMN, DMN | Java | Apache 2.0 | Hay procesos y también casos sin secuencia fija |
| [Operaton](https://github.com/operaton/operaton) | BPMN, DMN | Java | Apache 2.0 | Se viene de Camunda 7 y se busca un proyecto sin edición comercial |
| [CIB seven](https://github.com/cibseven/cibseven) | BPMN, DMN | Java | Apache 2.0 | Se viene de Camunda 7 y se quiere soporte pagado de un fabricante |
| [Apache KIE: jBPM y Kogito](https://kie.apache.org/blog/kie_10_2_0_release) | BPMN, DMN | Java | Apache 2.0 | Las reglas de negocio pesan tanto como el flujo |
| [SpiffWorkflow](https://pypi.org/project/spiffworkflow) | BPMN, DMN | Python | LGPL | El equipo trabaja en Python y quiere un motor embebido |

Apache KIE sigue en la incubadora de la Fundación Apache. Su versión 10.2.0, de abril de 2026, renovó el editor de BPMN.

**El caso Camunda.** Muchos tutoriales todavía recomiendan Camunda como opción libre, y conviene actualizar ese dato. La edición comunitaria de Camunda 7 [terminó su ciclo en octubre de 2025](https://dev.to/orqueio/camunda-7-eol-what-comes-next-2de9), con la versión 7.24. Operaton y CIB seven son bifurcaciones que continúan ese código. Camunda 8 publica su código fuente, pero [exige una licencia de pago](https://docs.camunda.io/docs/reference/licenses/) para usarlo en producción. Código visible no equivale a código abierto.

**Código abierto no es costo cero.** Se ahorra la licencia y se asumen el alojamiento, las actualizaciones, la seguridad y el conocimiento interno. Antes de elegir, haga cuatro preguntas:

1. ¿Cuándo fue la última versión y quién la publica?
2. ¿Qué funciones quedan solo en la edición de pago?
3. ¿Quién en su equipo puede leer un error del motor?
4. ¿La licencia permite el uso previsto, sobre todo si va a revender la solución?

**Cómo convive con el ERP.** El motor coordina el recorrido y el ERP conserva los datos. El motor pide por API que se cree una orden o se registre una factura, y el ERP avisa por webhook cuando algo cambió. Si todo el proceso vive dentro del ERP, un motor aparte agrega más mantenimiento que valor.

## Poco código no es poca responsabilidad

Las plataformas visuales permiten que un analista de negocio construya lo que antes esperaba meses en la cola de sistemas. También permiten que nazcan cien aplicaciones sin dueño. Un acuerdo mínimo lo previene: todo flujo tiene responsable, ambiente de prueba, control de versiones y una ficha que explica qué hace.

## Laboratorio 6.1. Aprobar una compra con Operaton

**Objetivo:** ejecutar un diagrama BPMN en un motor con pantallas propias y conectarle un programa externo. **Tiempo:** unos 60 minutos.

*Estado de la prueba: el diagrama se validó contra el esquema BPMN de Operaton y el trabajador, contra un simulador de su API. Falta ejecutar el conjunto en un servidor Operaton real.*

El proceso es corto. Un programa valida al proveedor. Si la compra llega hasta 500 USD y el proveedor está calificado, se aprueba sola. Si no, decide una persona.

**Paso 1. Encienda el motor.** Operaton publica una [imagen de Docker](https://awesome.ecosyste.ms/projects/github.com%2Foperaton%2Foperaton-docker) lista para practicar:

```bash
docker run -d --name operaton -p 127.0.0.1:8080:8080 operaton/operaton:latest
```

Abra `http://localhost:8080/operaton-welcome/index.html` y entre con usuario `demo` y clave `demo`. La API REST de esta imagen viene sin autenticación. Por eso el comando la publica solo en su propia máquina.

**Paso 2. Guarde el proceso** como `compra.bpmn`. El motor no necesita las coordenadas del dibujo. Si quiere verlo en un modelador, use el archivo que acompaña al libro.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xmlns:operaton="http://operaton.org/schema/1.0/bpmn"
    id="defs" targetNamespace="http://laboratorio.bpm">
  <process id="compra" name="Aprobar compra" isExecutable="true" operaton:historyTimeToLive="P30D">
    <startEvent id="inicio" name="Solicitud recibida"/>
    <serviceTask id="validar" name="Validar proveedor"
        operaton:type="external" operaton:topic="validar-proveedor"/>
    <exclusiveGateway id="g_monto" name="¿Hasta 500 y calificado?" default="f_revisar"/>
    <userTask id="aprobar" name="Aprobar compra" operaton:assignee="demo"/>
    <exclusiveGateway id="g_decision" name="¿Aprobada?" default="f_no"/>
    <endEvent id="aprobada" name="Compra aprobada"/>
    <endEvent id="rechazada" name="Compra rechazada"/>
    <sequenceFlow id="f1" sourceRef="inicio" targetRef="validar"/>
    <sequenceFlow id="f2" sourceRef="validar" targetRef="g_monto"/>
    <sequenceFlow id="f_auto" sourceRef="g_monto" targetRef="aprobada">
      <conditionExpression xsi:type="tFormalExpression">${monto &lt;= 500 &amp;&amp; calificado}</conditionExpression>
    </sequenceFlow>
    <sequenceFlow id="f_revisar" sourceRef="g_monto" targetRef="aprobar"/>
    <sequenceFlow id="f3" sourceRef="aprobar" targetRef="g_decision"/>
    <sequenceFlow id="f_si" sourceRef="g_decision" targetRef="aprobada">
      <conditionExpression xsi:type="tFormalExpression">${aprobado}</conditionExpression>
    </sequenceFlow>
    <sequenceFlow id="f_no" sourceRef="g_decision" targetRef="rechazada"/>
  </process>
</definitions>
```

**Paso 3. Despliegue e inicie un caso** de 1.800 USD:

```bash
curl -F "deployment-name=compras" -F "compra.bpmn=@compra.bpmn" \
  http://localhost:8080/engine-rest/deployment/create

curl -H "Content-Type: application/json" -d '{
  "businessKey": "C-02",
  "variables": {
    "proveedor": {"value": "Tecno Puerto", "type": "String"},
    "monto": {"value": 1800, "type": "Double"}}}' \
  http://localhost:8080/engine-rest/process-definition/key/compra/start
```

En Cockpit verá el caso detenido en «Validar proveedor». El motor espera a que alguien tome esa tarea.

**Paso 4. Ejecute el trabajador.** Guárdelo como `trabajador.py`, instale `requests` y córralo:

```python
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
```

El trabajador pide tareas y las reserva por 30 segundos. Si se cae a mitad de camino, la reserva vence y otro puede tomarlas. Es el patrón más útil del laboratorio: el motor no necesita conocer su código ni alcanzar su red.

**Paso 5. Decida como persona.** Busque la tarea y complétela, cambiando `ID_TAREA` por el `id` que recibió:

```bash
curl "http://localhost:8080/engine-rest/task?processInstanceBusinessKey=C-02"

curl -H "Content-Type: application/json" \
  -d '{"variables": {"aprobado": {"value": true, "type": "Boolean"}}}' \
  http://localhost:8080/engine-rest/task/ID_TAREA/complete
```

También aparece en Tasklist. Allí tendría que agregar la variable `aprobado` a mano, porque este proceso no trae formulario.

**Compruebe:**

- [ ] Una compra de 320 USD a «Papelera Andina» termina sin intervención.
- [ ] Una de 90 USD a «Proveedor Nuevo» espera a una persona.
- [ ] Con el trabajador apagado, el caso espera y no se pierde.

**Reto:** cree un formulario para la decisión y mueva el límite de 500 a una tabla DMN.

## Laboratorio 6.2. El mismo proceso dentro de Python, con SpiffWorkflow

**Objetivo:** ejecutar BPMN sin servidor, como una biblioteca dentro de su propio programa. **Tiempo:** unos 40 minutos. *Probado con SpiffWorkflow 3.2.0.*

**Paso 1. Prepare el entorno:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install SpiffWorkflow==3.2.0
```

**Paso 2. Adapte el diagrama.** Copie `compra.bpmn` a otra carpeta y cambie tres cosas:

| En Operaton | En SpiffWorkflow |
| --- | --- |
| `<serviceTask id="validar" … operaton:topic="validar-proveedor"/>` | `<scriptTask id="validar" name="Validar proveedor"><script>calificado = validar_proveedor(proveedor)</script></scriptTask>` |
| `${monto &lt;= 500 &amp;&amp; calificado}` | `monto &lt;= 500 and calificado` |
| `${aprobado}` | `aprobado` |

La tabla deja una lección sobre portabilidad. El dibujo pasa intacto de un motor a otro. Las expresiones y la forma de llamar al código, no.

**Paso 3. Guarde el programa** como `compra.py`:

```python
"""Ejecuta compra.bpmn dentro de un programa Python y conserva el estado en disco."""
import sys
from pathlib import Path
from SpiffWorkflow import TaskState
from SpiffWorkflow.bpmn.parser import BpmnParser
from SpiffWorkflow.bpmn.script_engine import PythonScriptEngine, TaskDataEnvironment
from SpiffWorkflow.bpmn.serializer import BpmnWorkflowSerializer
from SpiffWorkflow.bpmn.workflow import BpmnWorkflow

CALIFICADOS = {"Papelera Andina", "Tecno Puerto"}
motor = PythonScriptEngine(TaskDataEnvironment({
    "validar_proveedor": lambda nombre: nombre in CALIFICADOS,
}))
serializador = BpmnWorkflowSerializer(BpmnWorkflowSerializer.configure())


def iniciar(caso, proveedor, monto):
    lector = BpmnParser()
    lector.add_bpmn_file("compra.bpmn")
    flujo = BpmnWorkflow(lector.get_spec("compra"), script_engine=motor)
    flujo.get_next_task(state=TaskState.READY).data.update(proveedor=proveedor, monto=monto)
    avanzar(caso, flujo)


def decidir(caso, aprobado):
    flujo = serializador.deserialize_json(Path(f"{caso}.json").read_text())
    flujo.script_engine = motor
    tarea = flujo.get_next_task(state=TaskState.READY, manual=True)
    if tarea is None:
        sys.exit(f"{caso}: no hay nada pendiente")
    tarea.data["aprobado"] = aprobado
    tarea.run()
    avanzar(caso, flujo)


def avanzar(caso, flujo):
    flujo.do_engine_steps()
    Path(f"{caso}.json").write_text(serializador.serialize_json(flujo))
    pendiente = flujo.get_next_task(state=TaskState.READY, manual=True)
    if pendiente:
        print(f"{caso}: espera a una persona en «{pendiente.task_spec.bpmn_name}»")
    else:
        finales = [t.task_spec.bpmn_name for t in flujo.get_tasks(state=TaskState.COMPLETED)
                   if t.task_spec.bpmn_id in ("aprobada", "rechazada")]
        print(f"{caso}: {finales[0]}")


if __name__ == "__main__":
    accion, caso, *resto = sys.argv[1:]
    if accion == "iniciar":
        iniciar(caso, resto[0], float(resto[1]))
    else:
        decidir(caso, resto[0] == "si")
```

**Paso 4. Pruebe tres casos:**

```bash
python compra.py iniciar C-01 "Papelera Andina" 320
python compra.py iniciar C-02 "Tecno Puerto" 1800
python compra.py iniciar C-03 "Proveedor Nuevo" 90
python compra.py decidir C-02 si
python compra.py decidir C-03 no
```

El resultado debe ser este:

```text
C-01: Compra aprobada
C-02: espera a una persona en «Aprobar compra»
C-03: espera a una persona en «Aprobar compra»
C-02: Compra aprobada
C-03: Compra rechazada
```

Entre un comando y otro el programa se cierra. El caso sobrevive en `C-02.json`: eso es el estado persistente del que habla este capítulo.

**Precaución:** el diagrama contiene código Python que se ejecuta de verdad. Cargue solo archivos BPMN escritos o revisados por su equipo.

**¿Cuál elegir?** Operaton entrega pantallas, historial, reintentos y varios trabajadores a cambio de administrar un servidor Java. SpiffWorkflow cabe dentro de su aplicación, pero las pantallas, la base de datos y la vigilancia las construye usted.

## Para llevar a su empresa

- [ ] Liste las integraciones de su proceso y clasifíquelas del 1 al 5.
- [ ] Pregunte qué pasa si el mismo mensaje llega dos veces.
- [ ] Cuente las automatizaciones que no tienen dueño conocido.
