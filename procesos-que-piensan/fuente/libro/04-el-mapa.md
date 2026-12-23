# Capítulo 4. El mapa: siete capas y una sola responsabilidad

Un proceso inteligente no es un producto que se compra. Es un conjunto de capas que cooperan, y cada una responde una pregunta distinta. Cuando un proveedor diga que su herramienta «lo hace todo», pídale que señale en el mapa qué capas cubre bien.

| Capa | Pregunta que responde | Si falta, ocurre esto |
| --- | --- | --- |
| Experiencia | ¿Por dónde entra y sale el trabajo? | La gente vuelve al correo y al chat |
| Orquestación | ¿Qué sigue y quién lo hace? | Los casos se pierden entre áreas |
| Decisión | ¿Con qué regla se decide? | Cada persona decide distinto |
| Inteligencia | ¿Qué dice este documento, qué es probable? | Se digita y se clasifica a mano |
| Ejecución e integración | ¿Dónde se registra y cómo viaja? | Doble digitación |
| Datos y eventos | ¿Qué ocurrió, cuándo y sobre qué? | Se mejora por opinión |
| Gobierno | ¿Quién responde y con qué límites? | Nadie puede explicar una decisión |

## Cómo leer el mapa

![La orquestación manda, la inteligencia aconseja](img/capas.png)

*Las siete capas de un proceso inteligente*

La **orquestación** es el director: sabe en qué punto está cada caso, a quién le toca y qué hacer si alguien no responde. La **decisión** y la **inteligencia** son consejeras: reciben una pregunta y devuelven una respuesta. La **ejecución** mueve el dato en los sistemas de registro. El **gobierno** y los **datos** atraviesan todo.

De ahí sale una regla de diseño que evita muchos dolores: **la inteligencia aconseja, la orquestación manda y el sistema de registro conserva la verdad**. Un modelo de lenguaje no debería ser el lugar donde vive el estado de una compra.

## El mercado converge

Durante años estas capas se vendieron por separado. La consultora Gartner agrupa hoy buena parte de ellas en una categoría llamada [tecnologías de orquestación y automatización de negocio](https://www.gartner.com/reviews/market/business-orchestration-and-automation-technologies), conocida como BOAT por sus siglas en inglés. Entre las funciones obligatorias que enumera, con actualización de septiembre de 2026, están:

- orquestar procesos de larga duración que conservan su estado;
- conectarse por interfaces de programación (API) y por eventos;
- desarrollar con poco código, con negocio y tecnología trabajando juntos;
- construir, coordinar y gobernar agentes de inteligencia artificial;
- interoperar entre agentes mediante protocolos abiertos.

La lista sirve como cuestionario aunque su empresa nunca compre una de esas plataformas.

## Para llevar a su empresa

- [ ] Escriba qué herramienta cubre hoy cada una de las siete capas.
- [ ] Marque las capas donde la respuesta sea «una hoja de cálculo» o «una persona que se acuerda».
- [ ] Identifique cuál de esas ausencias duele más en el proceso que eligió.
