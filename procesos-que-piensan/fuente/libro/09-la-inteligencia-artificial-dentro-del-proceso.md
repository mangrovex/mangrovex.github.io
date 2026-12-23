# Capítulo 9. La inteligencia artificial dentro del proceso

La inteligencia artificial aporta valor en un proceso cuando resuelve un paso concreto que hoy obliga a una persona a leer, clasificar, buscar o estimar. Fuera de un paso concreto, es una demostración.

## Cuatro familias, cuatro trabajos

| Familia | Qué hace bien | Ejemplo en un proceso | Riesgo principal |
| --- | --- | --- | --- |
| Reglas | Decidir igual siempre | Nivel de aprobación por monto | Quedan desactualizadas |
| Aprendizaje automático | Estimar una probabilidad | Riesgo de atraso en una entrega | Aprende los sesgos del pasado |
| Lectura de documentos | Extraer campos | Datos de una factura en PDF | Lee mal con total seguridad |
| IA generativa | Interpretar y redactar | Resumir un reclamo de tres páginas | Inventa con buena redacción |

La familia más antigua sigue siendo la más barata y la más fácil de explicar. Si una decisión cabe en una tabla, use la tabla.

## Qué usar en cada paso

Para cada paso del proceso, hágase las preguntas en este orden. La primera respuesta afirmativa define la herramienta.

1. **¿La regla se puede escribir completa?** Use una tabla de decisión.
2. **¿Hay historia suficiente y la respuesta es un número o una categoría?** Use aprendizaje automático.
3. **¿La entrada es texto, imagen o voz?** Use IA generativa o lectura de documentos, con validación.
4. **¿Hacen falta varios pasos que no se conocen de antemano?** Evalúe un agente, con límites.
5. **¿El error es grave o irreversible?** Decide una persona, con la ayuda de todo lo anterior.

La quinta pregunta tiene derecho a veto. Aunque una regla resuelva el paso, si el daño posible es serio, alguien debe firmar.

![La herramienta más simple que resuelve el paso es la correcta](img/herramienta.png)

*Cómo elegir la herramienta de cada paso*

## Validar la salida

Un modelo generativo responde con la misma fluidez cuando acierta y cuando se equivoca. Por eso su respuesta entra al proceso como *propuesta* y se comprueba antes de convertirse en *dato*. Hay cuatro comprobaciones baratas:

- **De forma.** La fecha es una fecha y el identificador tributario tiene el largo correcto.
- **De aritmética.** Subtotal más impuestos es igual al total.
- **De contraste.** El proveedor existe en el ERP y la orden de compra también.
- **De límite.** Un monto fuera de lo habitual va a revisión humana.

Ninguna usa inteligencia artificial. Justo por eso funcionan: el control no comparte los errores de lo controlado.

## La confianza se mide

«Funciona muy bien» no es una medición. Prepare un conjunto de prueba con casos reales, incluidos los difíciles, y con la respuesta correcta anotada por alguien que conoce el tema. Mida antes de salir a producción y cada vez que cambie el modelo, la instrucción o el formato de los documentos.

Dos números cuentan historias distintas:

| Medida | Pregunta | Ejemplo con 100 facturas |
| --- | --- | --- |
| Cobertura | ¿Cuántas resolvió sin ayuda? | Resolvió 80 y envió 20 a revisión |
| Exactitud en lo resuelto | De esas, ¿cuántas quedaron bien? | 78 de 80, es decir, 97,5 % |

Subir la cobertura es fácil: basta aceptar más errores. La discusión útil con el dueño del proceso es cuánto cuesta cada error y cuánto cuesta cada revisión.

## La persona en el circuito, de verdad

Poner a alguien a aprobar trescientas sugerencias diarias no es supervisión. Al tercer día aprobará todo. Una supervisión real cumple tres condiciones: la persona ve la evidencia junto a la propuesta, tiene tiempo para dudar y puede rechazar sin dar más explicaciones que quien acepta. Mida cada tanto cuántas propuestas se rechazan. Si son cero, el modelo es perfecto o nadie está mirando.

## Para llevar a su empresa

- [ ] Marque los pasos de su proceso donde alguien lee, clasifica o busca.
- [ ] Pase cada uno por las cinco preguntas.
- [ ] Reúna 50 casos reales con su respuesta correcta. Ese será su examen de ingreso para cualquier proveedor.
