# Capítulo 13. Caso completo: las facturas de Importadora La Ría

*Empresa y cifras inventadas con fines didácticos.*

Importadora La Ría recibe 1.200 facturas de proveedores al mes. Llegan por correo, algunas en papel. Una persona digita, otra compara con la orden de compra y una tercera persigue aprobaciones por chat. Cada factura consume en promedio 18 minutos de trabajo.

## Lo que encontró el equipo

El pedido inicial de la gerencia fue «un agente que registre facturas». Antes de comprar nada, el equipo revisó tres meses de datos y conversó con quienes hacen el trabajo. Encontró tres cosas:

- La digitación era molesta, pero lo que más demoraba era **la espera por aprobaciones que ya se habían dado** en la orden de compra.
- Muchas diferencias nacían de **órdenes de compra creadas después** de recibir la factura.
- Los proveedores preguntaban por sus pagos y esas llamadas interrumpían a la misma persona que digitaba.

## El rediseño, en orden

**Eliminar.** Si la factura coincide con una orden aprobada y con lo recibido, no se aprueba de nuevo.

**Simplificar.** Un solo buzón de recepción para todos los proveedores.

**Estandarizar.** Sin orden de compra no hay recepción en bodega, salvo una lista corta de servicios.

**Automatizar.** Recién entonces entran las tecnologías, cada una en su paso.

| Paso | Quién lo hace | Tecnología | Control |
| --- | --- | --- | --- |
| Recibir | Sistema | Buzón conectado al ERP | Acuse automático al proveedor |
| Leer | IA | Extracción de campos | Comprobaciones de forma y suma |
| Comparar | Sistema | Regla de tres vías | Tolerancia del 2 % o 10 USD, la menor |
| Decidir | Sistema | Tabla de decisión | Lo que no calza va a una persona |
| Resolver excepción | Persona | Actividad en el ERP con evidencia | Motivo obligatorio |
| Programar pago | Persona | ERP | Doble firma si la cuenta es nueva |

![La IA lee, la regla decide y la persona paga](img/facturas.png)

*Flujo rediseñado de facturas de proveedores*

La inteligencia artificial participa en un solo paso, la lectura. Las decisiones las toma una tabla. El pago lo autoriza una persona.

## La cuenta

El equipo proyectó tres grupos de facturas y agregó una auditoría por muestreo.

| Concepto | Facturas | Minutos c/u | Horas al mes |
| --- | --- | --- | --- |
| **Antes: todas a mano** | 1.200 | 18 | **360,0** |
| Sin intervención (70 %) | 840 | 0 | 0,0 |
| Con validación (25 %) | 300 | 6 | 30,0 |
| Excepciones (5 %) | 60 | 25 | 25,0 |
| Muestra del 5 % de las automáticas | 42 | 5 | 3,5 |
| **Después: total** |  |  | **58,5** |

Se liberan 301,5 horas al mes. Con un costo laboral supuesto de 7 USD por hora, equivalen a 2.110,50 USD. Se restan 1.100 USD mensuales de plataforma, consumo y soporte, y quedan 1.010,50 USD. Con una inversión inicial de 15.000 USD, la recuperación toma unos 15 meses.

## ¿Y si sale peor?

Un caso de negocio serio muestra también el escenario incómodo.

| Escenario | Horas liberadas | Ahorro neto mensual (USD) | Recuperación |
| --- | --- | --- | --- |
| Base: 70 % sin intervención, 7 USD/h | 301,5 | 1.010,50 | 15 meses |
| Solo 50 % sin intervención, 7 USD/h | 278,5 | 849,50 | 18 meses |
| 70 % sin intervención, 5 USD/h | 301,5 | 407,50 | 37 meses |

*En el segundo escenario, 45 % pasa por validación y 5 % son excepciones.*

La tabla enseña algo contraintuitivo. Que la IA acierte menos retrasa la recuperación tres meses. Que el costo laboral sea menor la retrasa casi dos años. **En economías con salarios bajos, el ahorro de horas rara vez justifica por sí solo una automatización.** El valor suele estar en otra parte: descuentos por pronto pago, pagos duplicados que se evitan, cierres contables a tiempo y proveedores que confían. Mídalos también.

## La gente

Las tres personas supieron desde el primer día qué se buscaba. La que digitaba conocía mejor que nadie las mañas de cada proveedor y terminó como responsable de las excepciones y del conjunto de prueba. Sin su conocimiento, el sistema habría aprendido de un manual que nadie seguía.

## Para llevar a su empresa

- [ ] Repita la tabla de horas con sus propios números.
- [ ] Agregue el escenario incómodo antes de que lo pida Finanzas.
- [ ] Escriba qué hará cada persona con el tiempo liberado.
