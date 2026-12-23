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
