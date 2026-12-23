# Capítulo 11. Gobierno, riesgo y ley

Gobernar un proceso inteligente es poder responder tres preguntas ante un cliente, un auditor o un juez: qué se decidió, con qué información y quién responde.

## Roles mínimos

| Rol | Responde por | No puede delegar |
| --- | --- | --- |
| Dueño del proceso | El resultado de punta a punta | Aprobar cambios de reglas y de autonomía |
| Responsable técnico | Disponibilidad, seguridad, versiones | El mecanismo de parada |
| Responsable de datos | Calidad y uso legítimo | Decidir qué datos entran al modelo |
| Control o auditoría | Verificar con independencia | Elegir la muestra |
| Usuario del proceso | Ejecutar y avisar de fallas | Rechazar una propuesta dudosa |

En una empresa pequeña, una persona ocupa varios roles. La única combinación que debe evitarse es que quien configura el agente sea también quien lo audita.

## Clasificar antes de controlar

Controlar todo con el mismo rigor agota a la gente y protege poco. Cruce dos preguntas: cuánto daño causa un error y qué tan fácil es deshacerlo.

|  | Fácil de deshacer | Difícil de deshacer |
| --- | --- | --- |
| **Daño bajo** | Automatice y muestree | Automatice con aviso previo |
| **Daño alto** | Aprobación de una persona | Doble aprobación humana; la IA solo informa |

Etiquetar un correo está arriba a la izquierda. Pagar a una cuenta bancaria nueva, abajo a la derecha.

## El registro que hay que guardar

Por cada decisión asistida, conserve: fecha y hora, caso, versión del modelo y de la instrucción, datos de entrada, propuesta, comprobaciones realizadas, decisión final y quién la tomó. Defina también cuánto tiempo se guarda y quién puede verlo. Un registro con datos personales es, a su vez, un riesgo que se debe cuidar.

## El marco ecuatoriano

Tres piezas interesan a cualquier empresa que automatice decisiones sobre personas en Ecuador:

**La ley.** El artículo 20 de la Ley Orgánica de Protección de Datos Personales reconoce el derecho a no ser sometido a una decisión basada [«única o parcialmente»](https://www.lexis.com.ec/noticias/superintendencia-de-proteccion-de-datos-personales-expide-norma-general-para-la-proteccion-de-datos-personales-en-el-uso-de-inteligencia-artificial) en valoraciones automatizadas. La palabra *parcialmente* importa: que una persona apriete el botón final no elimina la obligación por sí solo.

**La norma sobre IA.** La Superintendencia de Protección de Datos Personales expidió en febrero de 2026 la [Resolución SPDP-SPD-2026-0009-R](https://www.fielweb.com/App_Themes/InformacionInteres/Resoluci_n_N_SPDP_SPD_2026_0009_R_1771459633.pdf). Alcanza a quienes desarrollan, implementan o proveen sistemas de IA que tratan datos personales de titulares ecuatorianos, sin importar dónde esté el proveedor.

**Las obligaciones prácticas.** De esa resolución se desprende esta lista de trabajo:

- Informar a la persona que se usa IA, con qué fin y que el tratamiento es automatizado.
- Evaluar impacto y riesgos antes del desarrollo, cuando corresponda.
- Inscribir el tratamiento en el registro de actividades, junto con las decisiones automatizadas que afecten derechos.
- Aplicar medidas de seguridad y auditar según el nivel de riesgo.

Selección de personal, crédito y evaluación de desempeño son los casos donde más conviene detenerse. Si su empresa opera en otro país, busque el equivalente local antes de copiar esta lista.

## Preguntas para el proveedor

1. ¿Dónde se procesan y almacenan los datos?
2. ¿Se usan para entrenar modelos? ¿Cómo se desactiva?
3. ¿Qué subcontratistas intervienen?
4. ¿Cómo se exporta el registro de decisiones?
5. ¿Qué pasa con el proceso si el servicio se interrumpe?
6. ¿Con cuánta anticipación avisan un cambio de modelo?

## Para llevar a su empresa

- [ ] Ubique cada decisión de su proceso en el cuadro de daño y reversibilidad.
- [ ] Liste las que afectan a personas y revíselas con su asesor legal.
- [ ] Pruebe el mecanismo de parada. Cronométrelo.
