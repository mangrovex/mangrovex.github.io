# Capítulo 3. El ciclo de vida, con la tecnología en su lugar

La tecnología es útil cuando responde a la pregunta de la fase en la que uno está. Comprar una plataforma de ejecución antes de entender el proceso es llegar con la respuesta antes que la pregunta.

La literatura de BPM describe un ciclo de seis fases, con variaciones de nombre según el autor. La tabla las cruza con la tecnología que hoy ayuda en cada una.

| Fase | Pregunta | Tecnología que ayuda | Entregable |
| --- | --- | --- | --- |
| Identificar | ¿Qué procesos importan más? | Tableros, repositorio de procesos | Mapa y prioridades |
| Descubrir (AS-IS) | ¿Cómo se trabaja hoy? | Minería de procesos, transcripción de entrevistas | Modelo actual con datos |
| Analizar | ¿Por qué falla? | Analítica, simulación | Causas y costo del problema |
| Rediseñar (TO-BE) | ¿Cómo debería ser? | Modelado BPMN y DMN, IA como asistente | Modelo futuro y reglas |
| Implementar | ¿Quién o qué ejecuta cada paso? | ERP, motor de flujo, RPA, agentes | Proceso en operación |
| Vigilar | ¿Cumple lo prometido? | Indicadores, alertas, conformidad | Decisión de ajustar o seguir |

## El puente con PHVA

Quien viene de calidad reconocerá el ciclo de Deming. Identificar, descubrir, analizar y rediseñar es *Planificar*. Implementar es *Hacer*. Vigilar es *Verificar*, y la decisión que sale de ahí es *Actuar*. No hacen falta dos sistemas de mejora en la misma empresa. Hace falta uno, con un calendario que se cumpla.

## Cuatro preguntas antes de automatizar

Michael Hammer lo dijo hace décadas en un artículo cuyo título ya era la tesis: no automatice, elimine. El orden sigue siendo el mejor filtro contra el gasto inútil.

1. **¿Se puede eliminar?** Una aprobación que nunca rechaza nada no controla: demora.
2. **¿Se puede simplificar?** Tres formularios que piden el mismo dato son uno.
3. **¿Se puede estandarizar?** Si cada sucursal lo hace a su manera, acuerde primero una sola.
4. **¿Se puede automatizar?** Recién aquí se habla de herramientas.

## Los indicadores mínimos

Cuatro medidas bastan para comenzar. Conviene calcularlas antes del cambio, porque después ya no se puede reconstruir el punto de partida.

| Indicador | Cómo se calcula | Qué revela |
| --- | --- | --- |
| Tiempo de ciclo | Fin menos inicio de cada caso | Lo que vive el cliente |
| Tiempo de trabajo | Suma de minutos con manos en la tarea | El costo real de operar |
| Bien a la primera | Casos sin corrección ÷ casos totales | La calidad de origen |
| Sin intervención | Casos que nadie tocó ÷ casos totales | El alcance de la automatización |

La eficiencia del ciclo compara los dos primeros:

```latex
\text{Eficiencia del ciclo} = \frac{\text{Tiempo de trabajo}}{\text{Tiempo de ciclo}}
```

Suponga una compra que requiere 2 horas de trabajo y tarda 10 días laborables de 8 horas. La eficiencia es 2 ÷ 80, es decir, 2,5 %. El otro 97,5 % es espera. Hacer la tarea dos veces más rápido ahorra una hora. Quitar una sola espera puede ahorrar días.

## Para llevar a su empresa

- [ ] Pase su proceso por las cuatro preguntas, en orden.
- [ ] Calcule la eficiencia del ciclo con diez casos reales.
- [ ] Identifique la espera más larga y pregunte qué se está esperando.
