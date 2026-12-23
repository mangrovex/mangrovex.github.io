# Capítulo 5. Modelar: el idioma común entre negocio y tecnología

Un modelo sirve si dos personas que no se conocen lo leen y entienden lo mismo. Para eso existen notaciones estándar. Tres de ellas, publicadas por el Object Management Group (OMG), cubren casi todo lo que una empresa necesita.

| Notación | Para qué | Versión publicada |
| --- | --- | --- |
| [BPMN](https://www.omg.org/spec/BPMN/) | El flujo: pasos, responsables, eventos | 2.0.2, enero de 2014 |
| [DMN](https://www.omg.org/spec/category/business-modeling/) | La decisión: reglas y datos que la alimentan | [1.5, agosto de 2024](https://www.omg.org/spec/company/pna-group/); ya circulan la 1.6 y una beta de la 1.7 |
| [CMMN](https://www.omg.org/spec/category/business-modeling/) | El caso: trabajo sin secuencia fija | 1.1, diciembre de 2016 |

BPMN 2.0.2 también se publicó como norma internacional [ISO/IEC 19510:2013](https://www.omg.org/intro/Business_Process_Modeling.pdf). Que lleve más de una década estable es una virtud: lo que modele hoy se podrá leer mañana.

## BPMN con diez símbolos

La especificación completa es extensa. Para conversar con el negocio basta un subconjunto pequeño.

| Elemento | Se dibuja como | Significa |
| --- | --- | --- |
| Evento de inicio | Círculo de línea fina | Algo dispara el proceso |
| Evento de fin | Círculo de línea gruesa | El caso terminó, bien o mal |
| Evento de tiempo | Círculo con reloj | Hay que esperar o venció un plazo |
| Evento de mensaje | Círculo con sobre | Llegó o salió una comunicación |
| Tarea de usuario | Rectángulo con figura de persona | La hace una persona en el sistema |
| Tarea de servicio | Rectángulo con engranajes | La hace un sistema |
| Tarea de regla | Rectángulo con tabla | Se consulta una decisión |
| Compuerta exclusiva | Rombo con X | Se toma un solo camino |
| Compuerta paralela | Rombo con + | Se toman todos los caminos |
| Carril | Banda horizontal | Quién es responsable |

Tres hábitos hacen legible cualquier diagrama. Nombre las tareas con verbo y objeto («Validar factura»). Escriba las compuertas como pregunta («¿Monto mayor a 5.000?»). Dibuje primero el resultado normal y luego, con el mismo cuidado, qué pasa cuando no se cumple.

## DMN: sacar las reglas del diagrama

Un diagrama con ocho rombos seguidos esconde una tabla. DMN la saca a la luz. El flujo pregunta «¿quién aprueba?» y la tabla responde. Cuando cambia la política, se edita la tabla y el proceso no se toca.

Este ejemplo decide el nivel de aprobación de una compra. Se lee de arriba hacia abajo y gana la primera fila que coincide:

| # | Monto (USD) | ¿Proveedor calificado? | ¿Está en presupuesto? | Resultado |
| --- | --- | --- | --- | --- |
| 1 | Cualquiera | No | Cualquiera | Calificar al proveedor primero |
| 2 | Hasta 500 | Sí | Sí | Aprobación automática |
| 3 | Hasta 5.000 | Sí | Sí | Jefe de área |
| 4 | Más de 5.000 | Sí | Sí | Gerencia |
| 5 | Cualquiera | Sí | No | Gerencia y Finanzas |

Haga la prueba del hueco: busque una combinación que no caiga en ninguna fila. Aquí todas caen. Una compra de 500 dólares exactos entra en la fila 2, porque «hasta» incluye el límite. Estas precisiones parecen menores hasta que alguien audita.

## CMMN: cuando no hay una secuencia

Un reclamo complejo, un siniestro o una investigación interna no siguen un camino fijo. El responsable decide qué hacer según lo que va encontrando. CMMN modela qué actividades son posibles y qué hitos deben cumplirse, sin imponer el orden.

La notación se usa mucho menos que BPMN y pocas herramientas la soportan bien. La idea, en cambio, vale oro para diseñar agentes: definir el objetivo, las acciones permitidas y los hitos obligatorios, en lugar de dictar cada paso.

## Dibujar sin pagar licencia

[bpmn.io](https://bpmn.io/license/) ofrece editores web de BPMN y DMN que también se pueden integrar en una aplicación propia. Su licencia permite usar, modificar y vender el software, con una condición: la marca de agua de bpmn.io debe quedar visible. Los motores que ejecutan esos diagramas se comparan en el capítulo 6.

## El modelo asistido por IA

Hoy un asistente puede redactar un primer borrador de diagrama a partir de una entrevista transcrita. Es una buena ayuda con una trampa: el resultado se ve terminado. Trate ese borrador como el de un practicante entusiasta. Revíselo con quienes hacen el trabajo y pregunte por lo que falta, sobre todo por las excepciones que nadie mencionó en la entrevista.

## Para llevar a su empresa

- [ ] Dibuje su proceso con no más de diez símbolos y quince tareas.
- [ ] Extraiga una decisión y conviértala en tabla.
- [ ] Pida a alguien ajeno al área que le cuente el proceso con solo mirar el dibujo.
